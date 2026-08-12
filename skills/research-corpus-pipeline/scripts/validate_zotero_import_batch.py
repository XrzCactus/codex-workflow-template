#!/usr/bin/env python3
"""Validate a frozen Zotero import manifest and optional read-back reconciliation."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

ZOTERO_KEY = re.compile(r"^[A-Z0-9]{8}$")
ACTIONS = {"create", "link-existing", "merge-review", "reject"}
COLLISIONS = {"clear", "resolved", "unresolved"}
OPERATIONS = {"import", "add-to-collection", "tag", "attach-fulltext", "merge", "reject"}
READBACK = {"not-run", "outcome-unknown", "reconciled"}


def validate(payload: object, require_reconciled: bool, require_write_ready: bool, min_count: int) -> list[str]:
    errors: list[str] = []
    if not isinstance(payload, dict):
        return ["manifest must be a JSON object"]
    required = {"schema_version", "batch_id", "created_at", "source_file", "target_collection_key", "expected_count", "records", "preflight", "readback"}
    missing = sorted(required - payload.keys())
    extra = sorted(payload.keys() - required)
    if missing:
        errors.append(f"missing fields: {', '.join(missing)}")
    if extra:
        errors.append(f"unknown fields: {', '.join(extra)}")
    if missing:
        return errors
    if payload["schema_version"] != "1.0":
        errors.append("schema_version must be 1.0")
    for field in ("batch_id", "source_file"):
        if not isinstance(payload[field], str) or not payload[field].strip():
            errors.append(f"{field} must be a non-empty string")
    try:
        datetime.fromisoformat(str(payload["created_at"]).replace("Z", "+00:00"))
    except ValueError:
        errors.append("created_at must be an ISO 8601 date-time")
    if not isinstance(payload["target_collection_key"], str) or not ZOTERO_KEY.fullmatch(payload["target_collection_key"]):
        errors.append("target_collection_key must be an eight-character Zotero key")

    records = payload["records"]
    expected = payload["expected_count"]
    if not isinstance(records, list):
        errors.append("records must be an array")
        records = []
    if not isinstance(expected, int) or isinstance(expected, bool) or not 0 <= expected <= 20:
        errors.append("expected_count must be an integer from 0 to 20")
    elif expected != len(records):
        errors.append(f"expected_count={expected} does not match records={len(records)}")

    seen_ids: set[str] = set()
    seen_canonical: set[str] = set()
    counts: Counter[str] = Counter()
    record_ids: set[str] = set()
    for index, record in enumerate(records):
        label = f"records[{index}]"
        if not isinstance(record, dict):
            errors.append(f"{label} must be an object")
            continue
        fields = {"record_id", "canonical_id", "action", "matched_zotero_item_key", "collision_status", "requested_operations"}
        missing_record = sorted(fields - record.keys())
        extra_record = sorted(record.keys() - fields)
        if missing_record:
            errors.append(f"{label} missing fields: {', '.join(missing_record)}")
            continue
        if extra_record:
            errors.append(f"{label} unknown fields: {', '.join(extra_record)}")
        record_id = str(record["record_id"]).strip()
        canonical = str(record["canonical_id"]).strip().lower()
        if not record_id:
            errors.append(f"{label}: record_id required")
        elif record_id in seen_ids:
            errors.append(f"{label}: duplicate record_id {record_id}")
        seen_ids.add(record_id)
        record_ids.add(record_id)
        if not canonical:
            errors.append(f"{label}: canonical_id required")
        elif canonical in seen_canonical:
            errors.append(f"{label}: duplicate canonical_id {canonical}")
        seen_canonical.add(canonical)
        action = record["action"]
        if action not in ACTIONS:
            errors.append(f"{label}: invalid action {action!r}")
        else:
            counts[action] += 1
        collision = record["collision_status"]
        if collision not in COLLISIONS:
            errors.append(f"{label}: invalid collision_status {collision!r}")
        if collision == "unresolved" and action not in {"merge-review", "reject"}:
            errors.append(f"{label}: unresolved collision cannot be written")
        matched = record["matched_zotero_item_key"]
        if matched is not None and (not isinstance(matched, str) or not ZOTERO_KEY.fullmatch(matched)):
            errors.append(f"{label}: invalid matched_zotero_item_key")
        if action == "link-existing" and matched is None:
            errors.append(f"{label}: link-existing requires matched_zotero_item_key")
        operations = record["requested_operations"]
        if not isinstance(operations, list) or len(operations) != len(set(operations)) or any(op not in OPERATIONS for op in operations):
            errors.append(f"{label}: requested_operations must be unique controlled values")

    if require_write_ready:
        if len(records) < min_count:
            errors.append(f"write-ready requires at least {min_count} records; found {len(records)}")
        for index, record in enumerate(records):
            if not isinstance(record, dict):
                continue
            if record.get("action") not in {"create", "link-existing"}:
                errors.append(f"records[{index}]: write-ready pilot permits only create or link-existing")
            if record.get("collision_status") == "unresolved":
                errors.append(f"records[{index}]: write-ready pilot has unresolved collision")
            if not record.get("requested_operations"):
                errors.append(f"records[{index}]: write-ready pilot requires explicit requested_operations")

    preflight = payload["preflight"]
    preflight_fields = {"creates", "link_existing", "merge_review", "rejected"}
    if not isinstance(preflight, dict) or set(preflight) != preflight_fields:
        errors.append("preflight must contain creates, link_existing, merge_review, rejected")
    else:
        mapped = {"creates": "create", "link_existing": "link-existing", "merge_review": "merge-review", "rejected": "reject"}
        for field, action in mapped.items():
            if not isinstance(preflight[field], int) or isinstance(preflight[field], bool) or preflight[field] < 0:
                errors.append(f"preflight.{field} must be a non-negative integer")
            elif preflight[field] != counts[action]:
                errors.append(f"preflight.{field}={preflight[field]} does not match {action} records={counts[action]}")

    readback = payload["readback"]
    readback_fields = {"status", "created_item_keys", "linked_item_keys", "unresolved_record_ids"}
    if not isinstance(readback, dict) or set(readback) != readback_fields:
        errors.append("readback has invalid fields")
    else:
        status = readback["status"]
        if status not in READBACK:
            errors.append(f"invalid readback.status {status!r}")
        for field in ("created_item_keys", "linked_item_keys"):
            values = readback[field]
            if not isinstance(values, list) or len(values) != len(set(values)) or any(not isinstance(key, str) or not ZOTERO_KEY.fullmatch(key) for key in values):
                errors.append(f"readback.{field} must contain unique Zotero keys")
        unresolved = readback["unresolved_record_ids"]
        if not isinstance(unresolved, list) or len(unresolved) != len(set(unresolved)) or any(item not in record_ids for item in unresolved):
            errors.append("readback.unresolved_record_ids must be unique manifest record IDs")
            unresolved = []
        if status == "reconciled":
            if unresolved:
                errors.append("reconciled readback cannot contain unresolved records")
            if len(readback["created_item_keys"]) != counts["create"]:
                errors.append("created_item_keys count does not match create records")
            if len(readback["linked_item_keys"]) != counts["link-existing"]:
                errors.append("linked_item_keys count does not match link-existing records")
        if require_reconciled and status != "reconciled":
            errors.append("--require-reconciled requires readback.status=reconciled")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--require-reconciled", action="store_true")
    parser.add_argument("--require-write-ready", action="store_true")
    parser.add_argument("--min-count", type=int, default=5)
    args = parser.parse_args()
    if not args.manifest.is_file():
        print(f"ERROR: manifest not found: {args.manifest}", file=sys.stderr)
        return 2
    try:
        payload = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: invalid manifest JSON: {exc}", file=sys.stderr)
        return 2
    if args.min_count < 1:
        print("ERROR: --min-count must be positive", file=sys.stderr)
        return 2
    errors = validate(payload, args.require_reconciled, args.require_write_ready, args.min_count)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"OK: Zotero import batch valid: {args.manifest.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
