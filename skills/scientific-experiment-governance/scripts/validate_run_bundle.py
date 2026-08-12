#!/usr/bin/env python3
"""Validate a scientific run bundle without modifying it."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlparse

SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")
RUN_KINDS = {"exploratory", "formal", "release"}
LIFECYCLE = {"planned", "running", "completed", "verified", "released", "failed", "superseded"}
VERIFICATION = {"passed", "failed", "partial", "not-run"}
CHECK_STATUSES = VERIFICATION | {"not-applicable"}
REQUIRED = {
    "schema_version", "run_id", "run_kind", "lifecycle_status", "created_at",
    "project_id", "code", "model", "execution", "environment", "randomness",
    "config", "inputs", "outputs", "figures", "verification", "baseline",
    "claims_supported", "limitations",
}
LINEAGE_HEADER = [
    "figure_id", "run_id", "figure_path", "figure_sha256", "source_output_ids",
    "generation_script", "generation_script_sha256", "parameters_json",
    "claim_ids", "caption", "status", "last_verified",
]


def digest(path: Path) -> str:
    sha = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            sha.update(chunk)
    return sha.hexdigest()


def is_uri(value: str) -> bool:
    return urlparse(value).scheme in {"http", "https", "s3", "doi", "zotero"}


def local_file(root: Path, rel: str, label: str, errors: list[str]) -> Path | None:
    if not rel:
        errors.append(f"{label}: path is required")
        return None
    path = (root / rel).resolve()
    try:
        path.relative_to(root.resolve())
    except ValueError:
        errors.append(f"{label}: path escapes run directory: {rel}")
        return None
    if not path.is_file():
        errors.append(f"{label}: file not found: {rel}")
        return None
    return path


def check_artifact(
    root: Path,
    artifact: object,
    label: str,
    errors: list[str],
    *,
    allow_uri: bool = False,
) -> tuple[str | None, str | None]:
    if not isinstance(artifact, dict):
        errors.append(f"{label}: must be an object")
        return None, None
    for key in ("id", "role", "sha256"):
        if not artifact.get(key):
            errors.append(f"{label}: missing {key}")
    artifact_id = str(artifact.get("id", "")) or None
    expected = str(artifact.get("sha256", ""))
    if not SHA256.fullmatch(expected):
        errors.append(f"{label}: invalid sha256")
    has_path = bool(artifact.get("path"))
    has_uri = bool(artifact.get("uri"))
    if has_path == has_uri:
        errors.append(f"{label}: specify exactly one of path or uri")
        return artifact_id, None
    if has_uri:
        uri = str(artifact.get("uri"))
        if not allow_uri or not is_uri(uri):
            errors.append(f"{label}: unsupported or forbidden uri: {uri}")
        return artifact_id, uri
    rel = str(artifact.get("path"))
    path = local_file(root, rel, label, errors)
    if path is not None and SHA256.fullmatch(expected) and digest(path).lower() != expected.lower():
        errors.append(f"{label}: sha256 mismatch: {rel}")
    return artifact_id, rel


def parse_datetime(value: object, label: str, errors: list[str]) -> datetime | None:
    if not isinstance(value, str):
        errors.append(f"{label}: date-time string required")
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        errors.append(f"{label}: invalid date-time")
        return None


def validate_validation_report(
    root: Path,
    report: Path,
    run_id: object,
    manifest_status: object,
    manifest_acceptance: object,
    structural_only: bool,
    errors: list[str],
) -> None:
    try:
        payload = json.loads(report.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"invalid validation report: {exc}")
        return
    required = {
        "schema_version", "run_id", "overall_status", "checks",
        "calibration_dataset_ids", "validation_dataset_ids",
        "dataset_overlap_justification", "limitations", "acceptance",
    }
    missing = sorted(required - payload.keys()) if isinstance(payload, dict) else sorted(required)
    if missing:
        errors.append(f"validation report missing fields: {', '.join(missing)}")
        return
    if payload.get("schema_version") != "1.0":
        errors.append("validation report schema_version must be 1.0")
    if payload.get("run_id") != run_id:
        errors.append("validation report run_id does not match manifest")
    overall = payload.get("overall_status")
    if overall not in VERIFICATION:
        errors.append("invalid validation report overall_status")
    if overall != manifest_status:
        errors.append("validation report overall_status does not match manifest")

    checks = payload.get("checks")
    if not isinstance(checks, list) or not checks:
        errors.append("validation report checks must be a non-empty array")
        checks = []
    seen: set[str] = set()
    nonpassing: list[str] = []
    has_waiver = False
    for index, check in enumerate(checks):
        label = f"validation check[{index}]"
        if not isinstance(check, dict):
            errors.append(f"{label}: must be an object")
            continue
        for key in ("id", "requirement_ids", "category", "status", "evidence", "message", "not_run_reason"):
            if key not in check:
                errors.append(f"{label}: missing {key}")
        check_id = str(check.get("id", ""))
        if not check_id:
            errors.append(f"{label}: id required")
        elif check_id in seen:
            errors.append(f"{label}: duplicate id {check_id}")
        seen.add(check_id)
        status = check.get("status")
        if status not in CHECK_STATUSES:
            errors.append(f"{label}: invalid status")
        if status in {"failed", "partial", "not-run"}:
            nonpassing.append(check_id or label)
        if status == "not-applicable":
            has_waiver = True
        reason = check.get("not_run_reason")
        if status in {"not-run", "not-applicable"} and not reason:
            errors.append(f"{label}: {status} requires not_run_reason")
        requirement_ids = check.get("requirement_ids")
        if not isinstance(requirement_ids, list) or not requirement_ids:
            errors.append(f"{label}: requirement_ids must be non-empty")
        evidence = check.get("evidence")
        if not isinstance(evidence, list):
            errors.append(f"{label}: evidence must be an array")
            evidence = []
        if status == "passed" and not evidence:
            errors.append(f"{label}: passed check requires evidence")
        for evidence_path in evidence:
            if not isinstance(evidence_path, str):
                errors.append(f"{label}: evidence entries must be strings")
            elif not is_uri(evidence_path):
                local_file(root, evidence_path, f"{label} evidence", errors)

    acceptance = payload.get("acceptance")
    if acceptance != manifest_acceptance:
        errors.append("validation report acceptance does not match manifest")
    if has_waiver:
        if not isinstance(acceptance, dict):
            errors.append("not-applicable checks require a pre-approved acceptance record")
        else:
            for field in ("reviewer", "authority", "rationale", "evidence_path", "accepted_at"):
                if not isinstance(acceptance.get(field), str) or not acceptance[field].strip():
                    errors.append(f"acceptance.{field} is required")
            evidence_path = acceptance.get("evidence_path")
            if isinstance(evidence_path, str) and evidence_path.strip():
                local_file(root, evidence_path, "acceptance evidence", errors)
            parse_datetime(acceptance.get("accepted_at"), "acceptance.accepted_at", errors)
    elif acceptance is not None:
        errors.append("acceptance must be null when no check is not-applicable")

    calibration = set(payload.get("calibration_dataset_ids") or [])
    validation = set(payload.get("validation_dataset_ids") or [])
    if calibration & validation and not payload.get("dataset_overlap_justification"):
        errors.append("calibration/validation dataset overlap requires justification")
    if not structural_only:
        if overall != "passed":
            errors.append("formal verification gate requires passed validation report")
        if nonpassing:
            errors.append(f"formal verification gate has non-passing checks: {', '.join(nonpassing)}")


def validate_lineage(
    root: Path,
    manifest: dict,
    output_ids: set[str],
    figure_artifacts: dict[str, dict],
    errors: list[str],
) -> None:
    lineage = root / "figure_lineage.csv"
    if figure_artifacts and not lineage.is_file():
        errors.append("manifest figures require figure_lineage.csv")
        return
    if not lineage.is_file():
        return
    seen: set[str] = set()
    lineage_paths: set[str] = set()
    with lineage.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != LINEAGE_HEADER:
            errors.append(f"figure_lineage header must be exactly: {','.join(LINEAGE_HEADER)}")
            return
        for line, row in enumerate(reader, start=2):
            label = f"figure_lineage line {line}"
            figure_id = row["figure_id"].strip()
            if not figure_id or figure_id in seen:
                errors.append(f"{label}: missing or duplicate figure_id")
            seen.add(figure_id)
            if row["run_id"].strip() != manifest.get("run_id"):
                errors.append(f"{label}: run_id mismatch")
            figure_path = row["figure_path"].strip()
            lineage_paths.add(figure_path)
            figure_file = local_file(root, figure_path, f"{label} figure", errors)
            figure_sha = row["figure_sha256"].strip()
            if figure_file is not None and (not SHA256.fullmatch(figure_sha) or digest(figure_file).lower() != figure_sha.lower()):
                errors.append(f"{label}: figure hash invalid or mismatched")
            manifest_artifact = figure_artifacts.get(figure_id)
            if manifest_artifact is None:
                errors.append(f"{label}: figure_id not declared in manifest figures")
            elif manifest_artifact.get("path") != figure_path or str(manifest_artifact.get("sha256", "")).lower() != figure_sha.lower():
                errors.append(f"{label}: figure path/hash does not match manifest")

            source_ids = {value.strip() for value in row["source_output_ids"].split("|") if value.strip()}
            if not source_ids:
                errors.append(f"{label}: source_output_ids required")
            unknown_outputs = sorted(source_ids - output_ids)
            if unknown_outputs:
                errors.append(f"{label}: unknown source outputs: {', '.join(unknown_outputs)}")
            script = local_file(root, row["generation_script"].strip(), f"{label} generation script", errors)
            script_sha = row["generation_script_sha256"].strip()
            if script is not None and (not SHA256.fullmatch(script_sha) or digest(script).lower() != script_sha.lower()):
                errors.append(f"{label}: generation script hash invalid or mismatched")
            try:
                params = json.loads(row["parameters_json"])
                if not isinstance(params, dict):
                    errors.append(f"{label}: parameters_json must be an object")
            except json.JSONDecodeError:
                errors.append(f"{label}: parameters_json invalid")
            claim_ids = {value.strip() for value in row["claim_ids"].split("|") if value.strip()}
            unknown_claims = sorted(claim_ids - set(manifest.get("claims_supported") or []))
            if unknown_claims:
                errors.append(f"{label}: unknown claim IDs: {', '.join(unknown_claims)}")
            if not row["caption"].strip():
                errors.append(f"{label}: caption required")
            if row["status"].strip() not in {"draft", "verified", "released"}:
                errors.append(f"{label}: invalid status")
            try:
                date.fromisoformat(row["last_verified"].strip())
            except ValueError:
                errors.append(f"{label}: last_verified must be YYYY-MM-DD")
    manifest_paths = {str(item.get("path", "")) for item in figure_artifacts.values()}
    if lineage_paths != manifest_paths:
        errors.append("figure_lineage rows do not exactly cover manifest figures")


def validate(root: Path, structural_only: bool = False) -> list[str]:
    errors: list[str] = []
    manifest_path = root / "run_manifest.json"
    if not manifest_path.is_file():
        return ["run_manifest.json not found"]
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"invalid run_manifest.json: {exc}"]
    if not isinstance(manifest, dict):
        return ["run_manifest.json must contain an object"]
    missing = sorted(REQUIRED - manifest.keys())
    if missing:
        errors.append(f"manifest missing fields: {', '.join(missing)}")
    if manifest.get("schema_version") != "1.0":
        errors.append("schema_version must be 1.0")
    if manifest.get("run_kind") not in RUN_KINDS:
        errors.append("invalid run_kind")
    if manifest.get("lifecycle_status") not in LIFECYCLE:
        errors.append("invalid lifecycle_status")
    if not structural_only:
        if manifest.get("run_kind") not in {"formal", "release"}:
            errors.append("formal verification gate requires formal or release run_kind")
        if manifest.get("lifecycle_status") not in {"verified", "released"}:
            errors.append("formal verification gate requires verified or released lifecycle_status")
    parse_datetime(manifest.get("created_at"), "created_at", errors)
    run_id = manifest.get("run_id")

    code = manifest.get("code", {})
    if not isinstance(code, dict):
        errors.append("code must be an object")
    else:
        if not code.get("revision"):
            errors.append("code.revision is required")
        if not isinstance(code.get("dirty"), bool):
            errors.append("code.dirty must be boolean")
        if not SHA256.fullmatch(str(code.get("source_sha256", ""))):
            errors.append("code.source_sha256 must be SHA-256")
        snapshot = code.get("snapshot")
        if code.get("dirty") and snapshot is None:
            errors.append("dirty code requires a source snapshot/patch artifact")
        if snapshot is not None:
            check_artifact(root, snapshot, "code.snapshot", errors)

    execution = manifest.get("execution", {})
    if not isinstance(execution, dict):
        errors.append("execution must be an object")
    else:
        command = execution.get("command")
        if not isinstance(command, list) or not command or not all(isinstance(part, str) and part for part in command):
            errors.append("execution.command must be a non-empty string array")
        for field in ("working_directory_role",):
            if not execution.get(field):
                errors.append(f"execution.{field} is required")
        started = parse_datetime(execution.get("started_at"), "execution.started_at", errors)
        finished = parse_datetime(execution.get("finished_at"), "execution.finished_at", errors)
        if started and finished and finished < started:
            errors.append("execution.finished_at cannot precede started_at")
        if not isinstance(execution.get("elapsed_seconds"), (int, float)) or execution.get("elapsed_seconds", -1) < 0:
            errors.append("execution.elapsed_seconds must be non-negative")
        if not isinstance(execution.get("exit_code"), int):
            errors.append("execution.exit_code must be integer")
        elif not structural_only and execution.get("exit_code") != 0:
            errors.append("formal verification gate requires exit_code 0")
        check_artifact(root, execution.get("stdout_log"), "execution.stdout_log", errors)
        check_artifact(root, execution.get("stderr_log"), "execution.stderr_log", errors)

    environment = manifest.get("environment", {})
    if not isinstance(environment, dict):
        errors.append("environment must be an object")
    else:
        for field in ("platform", "runtime", "dependency_lock"):
            if not environment.get(field):
                errors.append(f"environment.{field} is required")
        lock = local_file(root, str(environment.get("dependency_lock", "")), "environment dependency lock", errors)
        lock_sha = str(environment.get("dependency_lock_sha256", ""))
        if lock is not None and (not SHA256.fullmatch(lock_sha) or digest(lock).lower() != lock_sha.lower()):
            errors.append("environment dependency lock hash invalid or mismatched")

    randomness = manifest.get("randomness", {})
    if not isinstance(randomness, dict) or not isinstance(randomness.get("deterministic"), bool):
        errors.append("randomness.deterministic must be boolean")
    elif not randomness.get("deterministic") and not randomness.get("seeds"):
        errors.append("non-deterministic run must record seeds")

    check_artifact(root, manifest.get("config"), "config", errors)
    artifact_groups: dict[str, dict[str, dict]] = {"inputs": {}, "outputs": {}, "figures": {}}
    for group in artifact_groups:
        items = manifest.get(group)
        if not isinstance(items, list):
            errors.append(f"{group} must be an array")
            continue
        for index, item in enumerate(items):
            artifact_id, _ = check_artifact(root, item, f"{group}[{index}]", errors, allow_uri=(group == "inputs"))
            if artifact_id in artifact_groups[group]:
                errors.append(f"duplicate {group} id: {artifact_id}")
            elif artifact_id and isinstance(item, dict):
                artifact_groups[group][artifact_id] = item

    verification = manifest.get("verification", {})
    if not isinstance(verification, dict):
        errors.append("verification must be an object")
    else:
        overall = verification.get("overall_status")
        if overall not in VERIFICATION:
            errors.append("invalid verification.overall_status")
        if not structural_only and overall != "passed":
            errors.append("formal verification gate requires verification.overall_status=passed")
        report = local_file(root, str(verification.get("report_path", "")), "verification report", errors)
        report_sha = str(verification.get("report_sha256", ""))
        if report is not None:
            if not SHA256.fullmatch(report_sha) or digest(report).lower() != report_sha.lower():
                errors.append("verification report hash invalid or mismatched")
            else:
                validate_validation_report(
                    root,
                    report,
                    run_id,
                    overall,
                    verification.get("acceptance"),
                    structural_only,
                    errors,
                )

    baseline = manifest.get("baseline", {})
    if not isinstance(baseline, dict):
        errors.append("baseline must be an object")
    elif baseline.get("run_id") and (not baseline.get("expected_tolerance") or not baseline.get("comparison_contract")):
        errors.append("baseline run requires expected_tolerance and comparison_contract")

    validate_lineage(root, manifest, set(artifact_groups["outputs"]), artifact_groups["figures"], errors)
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("run_directory", type=Path)
    parser.add_argument("--structural-only", action="store_true")
    args = parser.parse_args()
    root = args.run_directory.resolve()
    if not root.is_dir():
        print(f"ERROR: run directory not found: {root}", file=sys.stderr)
        return 2
    errors = validate(root, structural_only=args.structural_only)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    mode = "structural" if args.structural_only else "formal verification"
    print(f"OK: run bundle passed {mode} gate: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
