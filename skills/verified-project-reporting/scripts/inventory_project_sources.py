#!/usr/bin/env python3
"""Inventory likely project reporting sources without reading or modifying them."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

EXCLUDED = {
    ".git", ".svn", "node_modules", ".venv", "venv", ".envs", "site-packages",
    "dist", "build", "tmp", "__pycache__", ".pytest_cache", ".mypy_cache",
}
REPORT_EXTENSIONS = {".md", ".json", ".csv", ".tsv", ".txt", ".log", ".xml", ".yaml", ".yml"}


def exclude_directory(name: str) -> bool:
    lowered = name.lower()
    return lowered in EXCLUDED or lowered.startswith((".tox", "output_test", "pytest-"))


def classify(rel: str) -> str | None:
    path = Path(rel)
    name = path.name.lower()
    suffix = path.suffix.lower()
    normalized = rel.replace("\\", "/").lower()
    parts = normalized.split("/")
    if name == "agents.md": return "rules"
    if normalized.endswith(".codex-memory/readme.md"): return "current-state"
    if name in {"plan.md", "todo.md"}: return "plan"
    if name == "run_manifest.json": return "run-manifest"
    if "specs" in parts[:-1] or "spec-coding" in parts[:-1] or name.startswith(("spec-", "spec_", "(main)spec")) or "技术规格" in name: return "specification"
    if suffix in REPORT_EXTENSIONS and ("verification" in name or "validation" in name or "验证" in name): return "verification"
    if suffix in REPORT_EXTENSIONS and ("decision" in name or "决策" in name): return "decision"
    if "项目文件与资料总索引" in rel or name in {"file-index.md", "material-index.md"}: return "file-index"
    if normalized.endswith("docs/knowledge/index.md"): return "knowledge-index"
    return None


def inventory(root: Path, max_depth: int) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for current, dirs, files in os.walk(root):
        current_path = Path(current)
        depth = len(current_path.relative_to(root).parts)
        dirs[:] = [] if depth >= max_depth else [d for d in dirs if not exclude_directory(d)]
        for filename in files:
            rel = str((current_path / filename).relative_to(root))
            category = classify(rel)
            if category:
                found.setdefault(category, []).append(rel)
    for paths in found.values():
        paths.sort()
    return dict(sorted(found.items()))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_root", type=Path)
    parser.add_argument("--max-depth", type=int, default=7)
    args = parser.parse_args()
    root = args.project_root.resolve()
    if not root.is_dir():
        print(f"ERROR: project root not found: {root}", file=sys.stderr)
        return 2
    print(json.dumps({"project_root": str(root), "sources": inventory(root, args.max_depth)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
