#!/usr/bin/env python3
"""Check or install repo-managed skills into a Codex user directory safely."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

IGNORED = {"__pycache__", ".DS_Store"}


def skill_files(root: Path) -> dict[str, str]:
    result: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file() or any(part in IGNORED for part in path.parts):
            continue
        rel = path.relative_to(root).as_posix()
        result[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def compare(source: Path, target: Path) -> dict[str, object]:
    source_files = skill_files(source)
    target_files = skill_files(target) if target.is_dir() else {}
    added = sorted(set(source_files) - set(target_files))
    missing = sorted(set(target_files) - set(source_files))
    changed = sorted(path for path in source_files.keys() & target_files.keys() if source_files[path] != target_files[path])
    return {
        "source": str(source),
        "target": str(target),
        "status": "identical" if target.is_dir() and not added and not missing and not changed else ("not-installed" if not target.exists() else "different"),
        "source_file_count": len(source_files),
        "target_file_count": len(target_files),
        "added_or_missing_from_target": added,
        "extra_in_target": missing,
        "changed": changed,
    }


def copy_skill(source: Path, target: Path, backup_root: Path, replace: bool) -> str | None:
    backup: str | None = None
    if target.exists():
        state = compare(source, target)
        if state["status"] == "identical":
            return None
        if not replace:
            raise RuntimeError(f"target differs; rerun with --replace after review: {target}")
        backup_root.mkdir(parents=True, exist_ok=True)
        backup_path = backup_root / target.name
        if backup_path.exists():
            raise RuntimeError(f"backup target already exists: {backup_path}")
        shutil.copytree(target, backup_path)
        backup = str(backup_path)
        shutil.rmtree(target)
    shutil.copytree(source, target)
    return backup


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["check", "install"])
    parser.add_argument("skills", nargs="+")
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--codex-home", type=Path, default=Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")))
    parser.add_argument("--replace", action="store_true")
    parser.add_argument("--manifest", type=Path)
    args = parser.parse_args()

    repo_root = args.repo_root.resolve()
    codex_home = args.codex_home.resolve()
    source_root = repo_root / "skills"
    target_root = codex_home / "skills"
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backup_root = codex_home / "backups" / f"skill-sync-{stamp}"

    results: list[dict[str, object]] = []
    for name in args.skills:
        source = source_root / name
        target = target_root / name
        if not (source / "SKILL.md").is_file():
            print(f"ERROR: repo skill not found or invalid: {source}", file=sys.stderr)
            return 2
        if args.mode == "install":
            target_root.mkdir(parents=True, exist_ok=True)
            try:
                backup = copy_skill(source, target, backup_root, args.replace)
            except RuntimeError as exc:
                print(f"ERROR: {exc}", file=sys.stderr)
                return 1
        else:
            backup = None
        state = compare(source, target)
        state["backup"] = backup
        results.append(state)

    payload = {
        "schema_version": "1.0",
        "mode": args.mode,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "repo_root": str(repo_root),
        "codex_home": str(codex_home),
        "results": results,
    }
    rendered = json.dumps(payload, ensure_ascii=False, indent=2)
    if args.manifest:
        args.manifest.parent.mkdir(parents=True, exist_ok=True)
        args.manifest.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0 if all(result["status"] == "identical" for result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
