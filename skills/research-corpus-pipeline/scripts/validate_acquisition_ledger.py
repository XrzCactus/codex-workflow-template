#!/usr/bin/env python3
"""Validate full-text provenance, identity, completeness, readability, and hashes."""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import sys
from datetime import date
from pathlib import Path

REQUIRED = ["record_id", "material_id", "material_role", "source_url", "rights_basis", "acquisition_date", "document_version", "local_path", "zotero_attachment_key", "sha256", "identity_status", "completeness_status", "readability_status", "last_verified", "status_note"]
MATERIAL_ROLES = {"primary-fulltext", "accepted-manuscript", "preprint", "conference-version", "supplement", "dataset", "appendix", "other"}
RIGHTS = {"open-access", "institutional-access", "author-shared", "user-supplied", "project-archive", "other-approved"}
SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")
ZOTERO_KEY = re.compile(r"^[A-Z0-9]{8}$")


def digest(path: Path) -> str:
    sha = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            sha.update(chunk)
    return sha.hexdigest()


def validate(path: Path, root: Path) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    primary: set[str] = set()
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != REQUIRED:
            return [f"header must be exactly: {','.join(REQUIRED)}"]
        for line, row in enumerate(reader, start=2):
            prefix = f"line {line}"
            record_id = row["record_id"].strip()
            material_id = row["material_id"].strip()
            key = f"{record_id}:{material_id}"
            if not record_id or not material_id:
                errors.append(f"{prefix}: record_id and material_id are required")
            elif key in seen:
                errors.append(f"{prefix}: duplicate material identity {key}")
            seen.add(key)
            role = row["material_role"].strip()
            if role not in MATERIAL_ROLES:
                errors.append(f"{prefix}: invalid material_role {role!r}")
            if role == "primary-fulltext":
                if record_id in primary:
                    errors.append(f"{prefix}: multiple primary full texts for {record_id}")
                primary.add(record_id)
            if row["rights_basis"].strip() not in RIGHTS:
                errors.append(f"{prefix}: invalid rights_basis")
            for field in ("acquisition_date", "last_verified"):
                try:
                    date.fromisoformat(row[field].strip())
                except ValueError:
                    errors.append(f"{prefix}: {field} must be YYYY-MM-DD")
            if not row["source_url"].strip():
                errors.append(f"{prefix}: source_url is required")
            if not row["document_version"].strip():
                errors.append(f"{prefix}: document_version is required")
            if row["identity_status"].strip() != "verified":
                errors.append(f"{prefix}: identity_status must be verified")
            if row["completeness_status"].strip() != "complete":
                errors.append(f"{prefix}: completeness_status must be complete")
            if row["readability_status"].strip() != "readable":
                errors.append(f"{prefix}: readability_status must be readable")
            attachment = row["zotero_attachment_key"].strip()
            if attachment and not ZOTERO_KEY.fullmatch(attachment):
                errors.append(f"{prefix}: invalid zotero_attachment_key")
            rel = row["local_path"].strip()
            local = (root / rel).resolve()
            try:
                local.relative_to(root.resolve())
            except ValueError:
                errors.append(f"{prefix}: local_path escapes project root")
                continue
            expected = row["sha256"].strip()
            if not local.is_file():
                errors.append(f"{prefix}: local file not found: {rel}")
            elif not SHA256.fullmatch(expected) or digest(local).lower() != expected.lower():
                errors.append(f"{prefix}: sha256 invalid or mismatched")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--project-root", type=Path, required=True)
    args = parser.parse_args()
    if not args.ledger.is_file() or not args.project_root.is_dir():
        print("ERROR: ledger or project root not found", file=sys.stderr)
        return 2
    errors = validate(args.ledger, args.project_root.resolve())
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"OK: acquisition ledger valid: {args.ledger.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
