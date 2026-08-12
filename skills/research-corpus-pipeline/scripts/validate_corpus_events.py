#!/usr/bin/env python3
"""Validate append-only corpus status events against the current registry."""

from __future__ import annotations

import argparse
import csv
import sys
from datetime import datetime
from pathlib import Path

EVENT_FIELDS = ["event_id", "record_id", "from_status", "to_status", "occurred_at", "evidence_path", "note"]
REGISTRY_FIELDS = ["record_id", "status"]
FORWARD = ["candidate", "screened-in", "metadata-verified", "zotero-linked", "fulltext-ready", "analyzed", "matrix-ready", "cited"]
EXCEPTIONS = {"screened-out", "blocked", "superseded"}
STATUSES = set(FORWARD) | EXCEPTIONS
RANK = {status: index for index, status in enumerate(FORWARD)}


def validate(events_path: Path, registry_path: Path, root: Path | None) -> list[str]:
    errors: list[str] = []
    registry: dict[str, str] = {}
    with registry_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or any(field not in reader.fieldnames for field in REGISTRY_FIELDS):
            return ["registry must contain record_id and status"]
        for line, row in enumerate(reader, start=2):
            record_id = row["record_id"].strip()
            if record_id in registry:
                errors.append(f"registry line {line}: duplicate record_id {record_id}")
            registry[record_id] = row["status"].strip()

    seen_events: set[str] = set()
    current: dict[str, str] = {}
    last_time: dict[str, datetime] = {}
    with events_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != EVENT_FIELDS:
            return errors + [f"event header must be exactly: {','.join(EVENT_FIELDS)}"]
        for line, row in enumerate(reader, start=2):
            prefix = f"event line {line}"
            event_id = row["event_id"].strip()
            record_id = row["record_id"].strip()
            before = row["from_status"].strip()
            after = row["to_status"].strip()
            if not event_id or event_id in seen_events:
                errors.append(f"{prefix}: event_id required and unique")
            seen_events.add(event_id)
            if record_id not in registry:
                errors.append(f"{prefix}: unknown record_id {record_id}")
            if after not in STATUSES or (before and before not in STATUSES):
                errors.append(f"{prefix}: invalid status transition {before!r} -> {after!r}")
                continue
            expected_before = current.get(record_id, "")
            if before != expected_before:
                errors.append(f"{prefix}: from_status {before!r} does not match prior event state {expected_before!r}")
            if not before and after != "candidate":
                errors.append(f"{prefix}: first transition must enter candidate")
            elif before in RANK and after in RANK and RANK[after] <= RANK[before]:
                errors.append(f"{prefix}: forward status must advance")
            elif before in EXCEPTIONS:
                errors.append(f"{prefix}: terminal status {before} cannot transition")
            if after in EXCEPTIONS and not row["note"].strip():
                errors.append(f"{prefix}: exception transition requires note")
            try:
                occurred = datetime.fromisoformat(row["occurred_at"].strip().replace("Z", "+00:00"))
            except ValueError:
                errors.append(f"{prefix}: occurred_at must be ISO 8601")
                occurred = None
            if occurred is not None and record_id in last_time and occurred < last_time[record_id]:
                errors.append(f"{prefix}: event time precedes the previous record event")
            if occurred is not None:
                last_time[record_id] = occurred
            evidence = row["evidence_path"].strip()
            if after != "candidate" and not evidence:
                errors.append(f"{prefix}: evidence_path required after candidate")
            elif evidence and root is not None:
                path = (root / evidence).resolve()
                try:
                    path.relative_to(root)
                except ValueError:
                    errors.append(f"{prefix}: evidence_path escapes project root")
                else:
                    if not path.exists():
                        errors.append(f"{prefix}: evidence_path not found: {evidence}")
            current[record_id] = after

    for record_id, status in registry.items():
        if current.get(record_id) != status:
            errors.append(f"registry/event mismatch for {record_id}: registry={status!r}, events={current.get(record_id)!r}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("events", type=Path)
    parser.add_argument("--registry", type=Path, required=True)
    parser.add_argument("--project-root", type=Path)
    args = parser.parse_args()
    if not args.events.is_file() or not args.registry.is_file():
        print("ERROR: events or registry file not found", file=sys.stderr)
        return 2
    root = args.project_root.resolve() if args.project_root else None
    if root is not None and not root.is_dir():
        print(f"ERROR: project root not found: {root}", file=sys.stderr)
        return 2
    errors = validate(args.events, args.registry, root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"OK: corpus events valid: {args.events.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
