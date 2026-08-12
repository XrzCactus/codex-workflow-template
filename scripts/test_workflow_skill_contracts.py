#!/usr/bin/env python3
"""Run dependency-free regression tests for global workflow skill contracts."""

from __future__ import annotations

import ast
import csv
import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(script: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script), *args],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


def assert_exit(result: subprocess.CompletedProcess[str], expected: int, label: str) -> None:
    if result.returncode != expected:
        raise AssertionError(f"{label}: exit={result.returncode}\nstdout={result.stdout}\nstderr={result.stderr}")


def test_syntax_and_json() -> None:
    for script in ROOT.glob("skills/*/scripts/*.py"):
        ast.parse(script.read_text(encoding="utf-8"), filename=str(script))
    for asset in ROOT.glob("skills/*/assets/*.json"):
        json.loads(asset.read_text(encoding="utf-8"))


def test_zotero_manifest(tmp: Path) -> None:
    script = ROOT / "skills/research-corpus-pipeline/scripts/validate_zotero_import_batch.py"
    manifest = {
        "schema_version": "1.0",
        "batch_id": "ZOTERO-IMPORT-20260812-001",
        "created_at": "2026-08-12T09:00:00Z",
        "source_file": "references/import.bib",
        "target_collection_key": "ABCDEFGH",
        "expected_count": 1,
        "records": [{
            "record_id": "PAPER-0001",
            "canonical_id": "10.0000/example",
            "action": "create",
            "matched_zotero_item_key": None,
            "collision_status": "clear",
            "requested_operations": ["import", "add-to-collection"],
        }],
        "preflight": {"creates": 1, "link_existing": 0, "merge_review": 0, "rejected": 0},
        "readback": {"status": "reconciled", "created_item_keys": ["ZXCVBNML"], "linked_item_keys": [], "unresolved_record_ids": []},
    }
    path = tmp / "batch.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    assert_exit(run(script, str(path), "--require-reconciled"), 0, "reconciled Zotero batch")
    assert_exit(run(script, str(path), "--require-write-ready", "--min-count", "1"), 0, "write-ready Zotero batch")
    manifest["expected_count"] = 2
    path.write_text(json.dumps(manifest), encoding="utf-8")
    assert_exit(run(script, str(path)), 1, "Zotero count mismatch")


def test_corpus_events(tmp: Path) -> None:
    script = ROOT / "skills/research-corpus-pipeline/scripts/validate_corpus_events.py"
    evidence = tmp / "screening.md"
    evidence.write_text("screened against protocol", encoding="utf-8")
    registry = tmp / "registry.csv"
    registry.write_text("record_id,status\nPAPER-0001,screened-in\n", encoding="utf-8")
    events = tmp / "events.csv"
    events.write_text(
        "event_id,record_id,from_status,to_status,occurred_at,evidence_path,note\n"
        "EVT-1,PAPER-0001,,candidate,2026-08-12T09:00:00Z,,registered\n"
        "EVT-2,PAPER-0001,candidate,screened-in,2026-08-12T09:01:00Z,screening.md,included\n",
        encoding="utf-8",
    )
    assert_exit(run(script, str(events), "--registry", str(registry), "--project-root", str(tmp)), 0, "corpus events")
    events.write_text(events.read_text(encoding="utf-8").replace("candidate,screened-in", "metadata-verified,screened-in"), encoding="utf-8")
    assert_exit(run(script, str(events), "--registry", str(registry), "--project-root", str(tmp)), 1, "corpus event chain mismatch")


def write_csv(path: Path, header: list[str], rows: list[list[object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(header)
        writer.writerows(rows)


def test_corpus_registry_and_acquisition(tmp: Path) -> None:
    root = tmp / "corpus"
    root.mkdir()
    fulltext = root / "fulltext.pdf"
    fulltext.write_bytes(b"verified full text fixture")
    evidence = root / "screening.md"
    evidence.write_text("identity, screening, Zotero read-back, and full-text checks", encoding="utf-8")
    digest = sha(fulltext)
    registry_script = ROOT / "skills/research-corpus-pipeline/scripts/validate_corpus_registry.py"
    acquisition_script = ROOT / "skills/research-corpus-pipeline/scripts/validate_acquisition_ledger.py"
    event_script = ROOT / "skills/research-corpus-pipeline/scripts/validate_corpus_events.py"
    registry = root / "corpus-registry.csv"
    registry_header = [
        "record_id", "source_type", "canonical_id", "zotero_item_key", "bibtex_key",
        "attachment_key", "fulltext_asset_id", "card_path", "status", "role",
        "project_tags", "fulltext_sha256", "last_verified", "status_note",
    ]
    write_csv(registry, registry_header, [[
        "PAPER-0001", "paper", "10.0000/example", "ABCDEFGH", "Example2026",
        "ZXCVBNML", "", "", "fulltext-ready", "method-source",
        "project:fixture|status:ready|evidence:fulltext|risk:low", digest, "2026-08-12", "",
    ]])
    assert_exit(run(registry_script, str(registry), "--project-root", str(root), "--require-status", "fulltext-ready", "--min-count", "1"), 0, "corpus registry")

    acquisition = root / "fulltext-acquisition-ledger.csv"
    acquisition_header = [
        "record_id", "material_id", "material_role", "source_url", "rights_basis",
        "acquisition_date", "document_version", "local_path", "zotero_attachment_key",
        "sha256", "identity_status", "completeness_status", "readability_status",
        "last_verified", "status_note",
    ]
    write_csv(acquisition, acquisition_header, [[
        "PAPER-0001", "MAT-0001", "primary-fulltext", "https://example.invalid/paper.pdf",
        "user-supplied", "2026-08-12", "version-of-record", "fulltext.pdf", "ZXCVBNML",
        digest, "verified", "complete", "readable", "2026-08-12", "",
    ]])
    assert_exit(run(acquisition_script, str(acquisition), "--project-root", str(root)), 0, "acquisition ledger")
    analysis_script = ROOT / "skills/research-corpus-pipeline/scripts/validate_analysis_ready.py"
    assert_exit(run(analysis_script, "--registry", str(registry), "--acquisition-ledger", str(acquisition), "--min-count", "1"), 0, "analysis-ready cross-check")

    events = root / "corpus-events.csv"
    event_header = ["event_id", "record_id", "from_status", "to_status", "occurred_at", "evidence_path", "note"]
    transitions = [
        ("", "candidate"),
        ("candidate", "screened-in"),
        ("screened-in", "metadata-verified"),
        ("metadata-verified", "zotero-linked"),
        ("zotero-linked", "fulltext-ready"),
    ]
    rows = []
    for index, (before, after) in enumerate(transitions, start=1):
        rows.append([f"EVT-{index}", "PAPER-0001", before, after, f"2026-08-12T09:0{index}:00Z", "" if after == "candidate" else "screening.md", "verified"])
    write_csv(events, event_header, rows)
    assert_exit(run(event_script, str(events), "--registry", str(registry), "--project-root", str(root)), 0, "full corpus event chain")

    write_csv(registry, registry_header, [[
        "PAPER-0001", "paper", "10.0000/example", "ABCDEFGH", "Example2026",
        "", "", "", "fulltext-ready", "method-source",
        "project:fixture|status:ready", digest, "2026-08-12", "",
    ]])
    assert_exit(run(registry_script, str(registry), "--project-root", str(root)), 1, "full-text identity missing")
    assert_exit(run(analysis_script, "--registry", str(registry), "--acquisition-ledger", str(acquisition), "--min-count", "1"), 1, "analysis-ready identity mismatch")


def test_validation_acceptance(tmp: Path) -> None:
    module = load(
        "validate_run_bundle",
        ROOT / "skills/scientific-experiment-governance/scripts/validate_run_bundle.py",
    )
    passed_evidence = tmp / "check.txt"
    passed_evidence.write_text("passed", encoding="utf-8")
    waiver_evidence = tmp / "waiver.md"
    waiver_evidence.write_text("approved before execution", encoding="utf-8")
    acceptance = {
        "reviewer": "reviewer-1",
        "authority": "REQ-OWNER",
        "rationale": "Requirement is outside the approved run scope.",
        "evidence_path": "waiver.md",
        "accepted_at": "2026-08-12T08:00:00Z",
    }
    payload = {
        "schema_version": "1.0",
        "run_id": "20260812T090000Z-test",
        "overall_status": "passed",
        "checks": [{
            "id": "CHK-1",
            "requirement_ids": ["REQ-1"],
            "category": "unit",
            "status": "not-applicable",
            "evidence": [],
            "message": "Pre-approved as not applicable.",
            "not_run_reason": "Outside the frozen scope.",
        }],
        "calibration_dataset_ids": [],
        "validation_dataset_ids": [],
        "dataset_overlap_justification": None,
        "limitations": [],
        "acceptance": acceptance,
    }
    report = tmp / "validation.json"
    report.write_text(json.dumps(payload), encoding="utf-8")
    errors: list[str] = []
    module.validate_validation_report(tmp, report, payload["run_id"], "passed", acceptance, False, errors)
    if errors:
        raise AssertionError(f"pre-approved not-applicable check rejected: {errors}")
    payload["acceptance"] = None
    report.write_text(json.dumps(payload), encoding="utf-8")
    errors = []
    module.validate_validation_report(tmp, report, payload["run_id"], "passed", None, False, errors)
    if not any("pre-approved acceptance" in error for error in errors):
        raise AssertionError(f"missing waiver was not rejected: {errors}")


def artifact(path: Path, artifact_id: str, role: str, relative: str) -> dict[str, object]:
    return {"id": artifact_id, "role": role, "path": relative, "sha256": sha(path), "units": None, "media_type": None}


def test_formal_run_bundle(tmp: Path) -> None:
    root = tmp / "formal-run"
    root.mkdir()
    files = {
        "config": root / "config.json",
        "input": root / "input.dat",
        "output": root / "output.csv",
        "figure": root / "figure.png",
        "script": root / "generate_figure.py",
        "stdout": root / "stdout.log",
        "stderr": root / "stderr.log",
        "lock": root / "requirements.lock",
        "check": root / "check.txt",
    }
    for name, path in files.items():
        path.write_bytes(f"fixture:{name}".encode("utf-8"))
    run_id = "20260812T090000Z-test"
    validation = {
        "schema_version": "1.0",
        "run_id": run_id,
        "overall_status": "passed",
        "checks": [{
            "id": "CHK-1", "requirement_ids": ["REQ-1"], "category": "regression",
            "status": "passed", "evidence": ["check.txt"], "message": "passed", "not_run_reason": None,
        }],
        "calibration_dataset_ids": ["CAL-1"],
        "validation_dataset_ids": ["VAL-1"],
        "dataset_overlap_justification": None,
        "limitations": [],
        "acceptance": None,
    }
    validation_path = root / "validation_report.json"
    validation_path.write_text(json.dumps(validation), encoding="utf-8")
    manifest = {
        "schema_version": "1.0",
        "run_id": run_id,
        "run_kind": "formal",
        "lifecycle_status": "verified",
        "created_at": "2026-08-12T09:00:00Z",
        "project_id": "fixture-project",
        "code": {"revision": "abc123", "dirty": False, "source_sha256": "a" * 64, "snapshot": None},
        "model": {"name": "fixture-model", "version": "1.0", "source_ids": ["SRC-1"], "assumptions": []},
        "execution": {
            "command": ["python", "run.py"], "working_directory_role": "run-root",
            "started_at": "2026-08-12T09:00:00Z", "finished_at": "2026-08-12T09:00:01Z",
            "exit_code": 0, "elapsed_seconds": 1,
            "stdout_log": artifact(files["stdout"], "LOG-OUT", "stdout", "stdout.log"),
            "stderr_log": artifact(files["stderr"], "LOG-ERR", "stderr", "stderr.log"),
        },
        "environment": {"platform": "windows", "runtime": "python-3.12", "dependency_lock": "requirements.lock", "dependency_lock_sha256": sha(files["lock"])},
        "randomness": {"deterministic": True, "seeds": [42]},
        "config": artifact(files["config"], "CFG-1", "configuration", "config.json"),
        "inputs": [artifact(files["input"], "INPUT-1", "validation-input", "input.dat")],
        "outputs": [artifact(files["output"], "OUTPUT-1", "primary-output", "output.csv")],
        "figures": [artifact(files["figure"], "FIG-1", "report-figure", "figure.png")],
        "verification": {"report_path": "validation_report.json", "report_sha256": sha(validation_path), "overall_status": "passed", "acceptance": None},
        "baseline": {"run_id": None, "expected_tolerance": None, "comparison_contract": None},
        "claims_supported": ["CLM-1"],
        "limitations": [],
    }
    (root / "run_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    lineage_header = [
        "figure_id", "run_id", "figure_path", "figure_sha256", "source_output_ids",
        "generation_script", "generation_script_sha256", "parameters_json", "claim_ids",
        "caption", "status", "last_verified",
    ]
    write_csv(root / "figure_lineage.csv", lineage_header, [[
        "FIG-1", run_id, "figure.png", sha(files["figure"]), "OUTPUT-1",
        "generate_figure.py", sha(files["script"]), "{}", "CLM-1", "Verified fixture figure.",
        "verified", "2026-08-12",
    ]])
    script = ROOT / "skills/scientific-experiment-governance/scripts/validate_run_bundle.py"
    assert_exit(run(script, str(root)), 0, "formal run bundle")
    manifest["execution"]["exit_code"] = 1
    (root / "run_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    assert_exit(run(script, str(root)), 1, "failed formal execution")


def test_evidence_ledger(tmp: Path) -> None:
    root = tmp / "reporting"
    root.mkdir()
    evidence = root / "verification.log"
    evidence.write_text("verified", encoding="utf-8")
    header = [
        "item_id", "section", "status", "claim", "evidence_type", "evidence_paths",
        "evidence_date", "as_of", "authority", "owner", "decision_gate", "waiver_evidence", "limitations",
    ]
    ledger = root / "status-evidence-ledger.csv"
    write_csv(ledger, header, [[
        "ITEM-1", "implementation", "completed", "Requirement REQ-1 is verified.",
        "validation-log", "verification.log", "2026-08-12", "2026-08-12", "verification-matrix",
        "owner-1", "", "", "",
    ]])
    script = ROOT / "skills/verified-project-reporting/scripts/validate_evidence_ledger.py"
    assert_exit(run(script, str(ledger), "--project-root", str(root), "--max-evidence-age-days", "30"), 0, "evidence ledger")
    write_csv(ledger, header, [[
        "ITEM-1", "implementation", "completed", "Requirement REQ-1 is verified.",
        "", "", "2026-08-12", "2026-08-12", "", "owner-1", "", "", "",
    ]])
    assert_exit(run(script, str(ledger), "--project-root", str(root)), 1, "unsupported completed claim")


def test_reporting_inventory(tmp: Path) -> None:
    module = load(
        "inventory_project_sources",
        ROOT / "skills/verified-project-reporting/scripts/inventory_project_sources.py",
    )
    root = tmp / "inventory"
    root.mkdir()
    (root / "AGENTS.md").write_text("rules", encoding="utf-8")
    (root / "docs/specs").mkdir(parents=True)
    (root / "docs/specs/technical.md").write_text("spec", encoding="utf-8")
    (root / "outputs/RUN-1").mkdir(parents=True)
    (root / "outputs/RUN-1/run_manifest.json").write_text("{}", encoding="utf-8")
    (root / "outputs/RUN-1/verification_report.json").write_text("{}", encoding="utf-8")
    (root / "docs/决策记录.md").write_text("decision", encoding="utf-8")
    (root / ".envs/runtime/Lib/site-packages/packaging").mkdir(parents=True)
    (root / ".envs/runtime/Lib/site-packages/packaging/specifiers.py").write_text("", encoding="utf-8")
    (root / "tmp/run").mkdir(parents=True)
    (root / "tmp/run/run_manifest.json").write_text("{}", encoding="utf-8")
    (root / "output_test_final").mkdir()
    (root / "output_test_final/validation_summary.json").write_text("{}", encoding="utf-8")
    (root / "docs/复投决策闭环.png").write_bytes(b"not a decision record")
    found = module.inventory(root, 7)
    expected = {
        "decision": ["docs\\决策记录.md"],
        "rules": ["AGENTS.md"],
        "run-manifest": ["outputs\\RUN-1\\run_manifest.json"],
        "specification": ["docs\\specs\\technical.md"],
        "verification": ["outputs\\RUN-1\\verification_report.json"],
    }
    if found != expected:
        raise AssertionError(f"report inventory classification mismatch: {found}")


def main() -> int:
    test_syntax_and_json()
    with tempfile.TemporaryDirectory(prefix="codex-workflow-skills-") as directory:
        tmp = Path(directory)
        test_zotero_manifest(tmp)
        test_corpus_events(tmp)
        test_corpus_registry_and_acquisition(tmp)
        test_validation_acceptance(tmp)
        test_formal_run_bundle(tmp)
        test_evidence_ledger(tmp)
        test_reporting_inventory(tmp)
    print("OK: workflow skill contract regression tests passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
