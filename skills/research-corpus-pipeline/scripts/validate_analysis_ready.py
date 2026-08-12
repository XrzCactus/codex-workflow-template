#!/usr/bin/env python3
"""Cross-check the corpus registry and acquisition ledger for analysis readiness."""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

STATUS_RANK = {
    "candidate": 0,
    "screened-in": 1,
    "metadata-verified": 2,
    "zotero-linked": 3,
    "fulltext-ready": 4,
    "analyzed": 5,
    "matrix-ready": 6,
    "cited": 7,
}


def rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def validate(registry_path: Path, acquisition_path: Path, min_count: int) -> list[str]:
    errors: list[str] = []
    registry_rows = rows(registry_path)
    acquisition_rows = rows(acquisition_path)
    ready = {
        row.get("record_id", "").strip(): row
        for row in registry_rows
        if STATUS_RANK.get(row.get("status", "").strip(), -1) >= STATUS_RANK["fulltext-ready"]
    }
    if len(ready) < min_count:
        errors.append(f"analysis-ready requires at least {min_count} fulltext-ready records; found {len(ready)}")
    primary: dict[str, list[dict[str, str]]] = {}
    for row in acquisition_rows:
        if row.get("material_role", "").strip() == "primary-fulltext":
            primary.setdefault(row.get("record_id", "").strip(), []).append(row)
    for record_id, registry in sorted(ready.items()):
        matches = primary.get(record_id, [])
        if len(matches) != 1:
            errors.append(f"{record_id}: requires exactly one primary-fulltext acquisition row; found {len(matches)}")
            continue
        material = matches[0]
        registry_sha = registry.get("fulltext_sha256", "").strip().lower()
        material_sha = material.get("sha256", "").strip().lower()
        if not registry_sha or registry_sha != material_sha:
            errors.append(f"{record_id}: registry/acquisition full-text SHA-256 mismatch")
        attachment = registry.get("attachment_key", "").strip()
        asset_id = registry.get("fulltext_asset_id", "").strip()
        ledger_attachment = material.get("zotero_attachment_key", "").strip()
        material_id = material.get("material_id", "").strip()
        if attachment:
            if attachment != ledger_attachment:
                errors.append(f"{record_id}: primary Zotero attachment key does not match acquisition ledger")
        elif asset_id:
            if asset_id != material_id:
                errors.append(f"{record_id}: external fulltext_asset_id must match primary material_id")
            if ledger_attachment:
                errors.append(f"{record_id}: external full-text row cannot also declare a Zotero attachment key")
        else:
            errors.append(f"{record_id}: missing primary attachment_key or fulltext_asset_id")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--registry", type=Path, required=True)
    parser.add_argument("--acquisition-ledger", type=Path, required=True)
    parser.add_argument("--min-count", type=int, default=5)
    args = parser.parse_args()
    if not args.registry.is_file() or not args.acquisition_ledger.is_file():
        print("ERROR: registry or acquisition ledger not found", file=sys.stderr)
        return 2
    if args.min_count < 1:
        print("ERROR: --min-count must be positive", file=sys.stderr)
        return 2
    errors = validate(args.registry, args.acquisition_ledger, args.min_count)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"OK: corpus passed analysis-ready cross-check for at least {args.min_count} records")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
