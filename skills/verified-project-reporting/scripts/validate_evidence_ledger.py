#!/usr/bin/env python3
"""Validate an evidence ledger and its local evidence paths."""

from __future__ import annotations

import argparse
import csv
import sys
from datetime import date
from pathlib import Path

REQUIRED = ["item_id", "section", "status", "claim", "evidence_type", "evidence_paths", "evidence_date", "as_of", "authority", "owner", "decision_gate", "waiver_evidence", "limitations"]
STATUSES = {"completed", "active", "blocked", "pending-decision", "recommendation", "unknown"}


def local_path(root: Path, value: str, prefix: str, errors: list[str]) -> Path | None:
    path = (root / value).resolve()
    try:
        path.relative_to(root.resolve())
    except ValueError:
        errors.append(f"{prefix}: evidence path escapes project root: {value}")
        return None
    if not path.exists():
        errors.append(f"{prefix}: evidence path not found: {value}")
    return path


def validate(ledger: Path, root: Path, max_age_days: int | None = None) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    with ledger.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != REQUIRED:
            return [f"header must be exactly: {','.join(REQUIRED)}"]
        for line, row in enumerate(reader, start=2):
            prefix = f"line {line}"
            item_id = row["item_id"].strip()
            if not item_id:
                errors.append(f"{prefix}: item_id required")
            elif item_id in seen:
                errors.append(f"{prefix}: duplicate item_id {item_id}")
            seen.add(item_id)
            status = row["status"].strip()
            if status not in STATUSES:
                errors.append(f"{prefix}: invalid status {status!r}")
            if not row["claim"].strip():
                errors.append(f"{prefix}: claim required")
            evidence = [value.strip() for value in row["evidence_paths"].split("|") if value.strip()]
            if status == "completed" and not evidence:
                errors.append(f"{prefix}: completed requires evidence_paths")
            if status == "completed" and not row["evidence_type"].strip():
                errors.append(f"{prefix}: completed requires evidence_type")
            if status == "completed" and not row["authority"].strip():
                errors.append(f"{prefix}: completed requires authority")
            for value in evidence:
                if value.startswith(("http://", "https://", "zotero://")):
                    continue
                local_path(root, value, prefix, errors)
            waiver = row["waiver_evidence"].strip()
            if waiver and not waiver.startswith(("http://", "https://", "zotero://")):
                local_path(root, waiver, prefix, errors)
            if status in {"blocked", "pending-decision"} and not row["decision_gate"].strip():
                errors.append(f"{prefix}: {status} requires decision_gate")
            as_of = row["as_of"].strip()
            evidence_date = row["evidence_date"].strip()
            parsed_as_of = None
            parsed_evidence = None
            if as_of:
                try:
                    parsed_as_of = date.fromisoformat(as_of)
                except ValueError:
                    errors.append(f"{prefix}: as_of must be YYYY-MM-DD")
            if evidence_date:
                try:
                    parsed_evidence = date.fromisoformat(evidence_date)
                except ValueError:
                    errors.append(f"{prefix}: evidence_date must be YYYY-MM-DD")
            elif status == "completed":
                errors.append(f"{prefix}: completed requires evidence_date")
            if parsed_as_of and parsed_evidence:
                if parsed_evidence > parsed_as_of:
                    errors.append(f"{prefix}: evidence_date cannot be after as_of")
                elif max_age_days is not None and (parsed_as_of - parsed_evidence).days > max_age_days and status == "completed":
                    errors.append(f"{prefix}: completed evidence is older than {max_age_days} days")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--max-evidence-age-days", type=int)
    args = parser.parse_args()
    if not args.ledger.is_file():
        print(f"ERROR: ledger not found: {args.ledger}", file=sys.stderr)
        return 2
    if not args.project_root.is_dir():
        print(f"ERROR: project root not found: {args.project_root}", file=sys.stderr)
        return 2
    if args.max_evidence_age_days is not None and args.max_evidence_age_days < 0:
        print("ERROR: --max-evidence-age-days cannot be negative", file=sys.stderr)
        return 2
    errors = validate(args.ledger, args.project_root, args.max_evidence_age_days)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"OK: evidence ledger valid: {args.ledger.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
