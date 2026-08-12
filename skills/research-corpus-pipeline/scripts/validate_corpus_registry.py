#!/usr/bin/env python3
"""Validate the thin cross-system corpus registry without changing it."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from datetime import date
from pathlib import Path

REQUIRED = [
    "record_id", "source_type", "canonical_id", "zotero_item_key",
    "bibtex_key", "attachment_key", "fulltext_asset_id", "card_path", "status", "role",
    "project_tags", "fulltext_sha256", "last_verified", "status_note",
]
SOURCE_TYPES = {"paper", "patent", "standard", "report", "dataset", "other"}
STATUSES = {
    "candidate", "screened-in", "metadata-verified", "zotero-linked",
    "fulltext-ready", "analyzed", "matrix-ready", "cited",
    "screened-out", "blocked", "superseded",
}
EXCEPTION_STATUSES = {"screened-out", "blocked", "superseded"}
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
ZOTERO_KEY = re.compile(r"^[A-Z0-9]{8}$")
SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")
TAG = re.compile(r"^(project|topic|method|role|status|evidence|risk):[^|:]+$")
ROLES = {"method-source", "validation-source", "data-source", "review", "prior-art", "background"}
CONTROLLED_TAGS = {
    "status": {"fulltext-needed", "metadata-review", "ready", "analyzed", "cited"},
    "evidence": {"abstract-only", "fulltext", "page-verified"},
    "risk": {"low", "medium", "high"},
}


def validate(path: Path, project_root: Path | None = None) -> list[str]:
    errors: list[str] = []
    seen_ids: set[str] = set()
    seen_canonical: set[tuple[str, str]] = set()
    seen_zotero: set[str] = set()
    seen_bibtex: set[str] = set()
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != REQUIRED:
            errors.append(f"header must be exactly: {','.join(REQUIRED)}")
            return errors
        for line, row in enumerate(reader, start=2):
            prefix = f"line {line}"
            record_id = row["record_id"].strip()
            if not record_id:
                errors.append(f"{prefix}: record_id is required")
            elif record_id in seen_ids:
                errors.append(f"{prefix}: duplicate record_id {record_id}")
            seen_ids.add(record_id)

            source_type = row["source_type"].strip()
            if source_type not in SOURCE_TYPES:
                errors.append(f"{prefix}: invalid source_type {source_type!r}")
            canonical_id = row["canonical_id"].strip().lower()
            if canonical_id:
                key = (source_type, canonical_id)
                if key in seen_canonical:
                    errors.append(f"{prefix}: duplicate canonical identity {key}")
                seen_canonical.add(key)

            status = row["status"].strip()
            if status not in STATUSES:
                errors.append(f"{prefix}: invalid status {status!r}")
            if status in EXCEPTION_STATUSES and not row["status_note"].strip():
                errors.append(f"{prefix}: {status} requires status_note")

            rank = STATUS_RANK.get(status)
            if rank is not None and rank >= STATUS_RANK["metadata-verified"] and not canonical_id:
                errors.append(f"{prefix}: {status} requires canonical_id")

            for field in ("zotero_item_key", "attachment_key"):
                value = row[field].strip()
                if value and not ZOTERO_KEY.fullmatch(value):
                    errors.append(f"{prefix}: invalid {field} {value!r}")
            zotero_key = row["zotero_item_key"].strip()
            if zotero_key:
                if zotero_key in seen_zotero:
                    errors.append(f"{prefix}: duplicate zotero_item_key {zotero_key}")
                seen_zotero.add(zotero_key)
            bibtex_key = row["bibtex_key"].strip()
            if bibtex_key:
                if bibtex_key in seen_bibtex:
                    errors.append(f"{prefix}: duplicate bibtex_key {bibtex_key}")
                seen_bibtex.add(bibtex_key)
            digest = row["fulltext_sha256"].strip()
            if digest and not SHA256.fullmatch(digest):
                errors.append(f"{prefix}: invalid fulltext_sha256")
            verified = row["last_verified"].strip()
            if verified:
                try:
                    date.fromisoformat(verified)
                except ValueError:
                    errors.append(f"{prefix}: last_verified must be YYYY-MM-DD")
            elif rank is not None and rank >= STATUS_RANK["metadata-verified"]:
                errors.append(f"{prefix}: {status} requires last_verified")
            role = row["role"].strip()
            if role and role not in ROLES:
                errors.append(f"{prefix}: invalid role {role!r}")
            tags = [tag.strip() for tag in row["project_tags"].split("|") if tag.strip()]
            for tag in tags:
                if not TAG.fullmatch(tag):
                    errors.append(f"{prefix}: invalid namespaced tag {tag!r}")
                    continue
                namespace, value = tag.split(":", 1)
                if namespace == "role":
                    errors.append(f"{prefix}: role tag must be derived from registry role, not stored in project_tags")
                elif namespace in CONTROLLED_TAGS and value not in CONTROLLED_TAGS[namespace]:
                    errors.append(f"{prefix}: invalid controlled tag {tag!r}")
            if rank is not None and rank >= STATUS_RANK["zotero-linked"] and not zotero_key:
                errors.append(f"{prefix}: {status} requires zotero_item_key")
            if rank is not None and rank >= STATUS_RANK["fulltext-ready"]:
                if not row["attachment_key"].strip() and not row["fulltext_asset_id"].strip():
                    errors.append(f"{prefix}: {status} requires attachment_key or fulltext_asset_id")
                if not digest:
                    errors.append(f"{prefix}: {status} requires fulltext_sha256")
            if rank is not None and rank >= STATUS_RANK["analyzed"] and not row["card_path"].strip():
                errors.append(f"{prefix}: {status} requires card_path")
            if rank is not None and rank >= STATUS_RANK["analyzed"] and project_root is not None:
                card = (project_root / row["card_path"].strip()).resolve()
                try:
                    card.relative_to(project_root.resolve())
                except ValueError:
                    errors.append(f"{prefix}: card_path escapes project root")
                else:
                    if not card.is_file():
                        errors.append(f"{prefix}: card_path not found: {row['card_path'].strip()}")
            if status == "cited" and not bibtex_key:
                errors.append(f"{prefix}: cited requires bibtex_key")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("registry", type=Path)
    parser.add_argument("--project-root", type=Path)
    parser.add_argument("--require-status", choices=sorted(STATUS_RANK))
    parser.add_argument("--min-count", type=int, default=1)
    args = parser.parse_args()
    if not args.registry.is_file():
        print(f"ERROR: registry not found: {args.registry}", file=sys.stderr)
        return 2
    if args.min_count < 1:
        print("ERROR: --min-count must be positive", file=sys.stderr)
        return 2
    project_root = args.project_root.resolve() if args.project_root else None
    if project_root is not None and not project_root.is_dir():
        print(f"ERROR: project root not found: {project_root}", file=sys.stderr)
        return 2
    errors = validate(args.registry, project_root)
    if not errors and args.require_status:
        count = 0
        with args.registry.open("r", encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                rank = STATUS_RANK.get(row["status"].strip())
                if rank is not None and rank >= STATUS_RANK[args.require_status]:
                    count += 1
        if count < args.min_count:
            errors.append(f"requires at least {args.min_count} records at {args.require_status} or later; found {count}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"OK: corpus registry valid: {args.registry.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
