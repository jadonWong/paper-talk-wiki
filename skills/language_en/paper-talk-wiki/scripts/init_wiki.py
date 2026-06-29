#!/usr/bin/env python3
"""
paper-talk-wiki initialization helper script.
Pure filesystem operations: detect vault structure, create directories, write template files, statistics.
Does NOT involve LLM calls.
"""

import os
from pathlib import Path
from typing import Literal


VaultStatus = Literal["blank", "partial", "valid", "other"]

EXPECTED_DIRS = [
    "raw/articles",
    "raw/codebase",
    "wiki/01_papers",
    "wiki/02_discussions",
    "wiki/03_concepts",
    "wiki/04_connections",
]

CHECK_PATHS = [
    "wiki/01_papers",
    "wiki/03_concepts",
    "wiki/index.md",
]


def check_structure(vault_path: str) -> tuple[VaultStatus, list[str]]:
    """
    Detect vault structure.
    Returns (status, list of missing items).
    """
    root = Path(vault_path)
    if not root.exists():
        return ("blank", EXPECTED_DIRS)

    missing = []
    for p in CHECK_PATHS:
        target = root / p
        if not target.exists():
            missing.append(p)

    if not missing:
        return ("valid", [])

    # Check whether completely blank vs has content but doesn't match structure
    has_any_content = False
    for item in root.iterdir():
        if item.name not in (".git", ".obsidian", ".workbuddy", ".DS_Store"):
            has_any_content = True
            break

    if has_any_content:
        return ("other", missing)
    return ("blank", EXPECTED_DIRS)


def create_structure(vault_path: str, claude_template: str,
                     index_content: str, log_content: str) -> list[str]:
    """Create the full wiki directory structure and write initial files. Returns list of created paths."""
    root = Path(vault_path)
    created = []

    for d in EXPECTED_DIRS:
        dir_path = root / d
        dir_path.mkdir(parents=True, exist_ok=True)
        created.append(d + "/")

    # Write CLAUDE.md
    claude_path = root / "CLAUDE.md"
    claude_path.write_text(claude_template, encoding="utf-8")
    created.append("CLAUDE.md")

    # Write wiki/index.md
    index_path = root / "wiki" / "index.md"
    index_path.write_text(index_content, encoding="utf-8")
    created.append("wiki/index.md")

    # Write wiki/log.md
    log_path = root / "wiki" / "log.md"
    log_path.write_text(log_content, encoding="utf-8")
    created.append("wiki/log.md")

    return created


def get_stats(vault_path: str) -> dict[str, int]:
    """Count page types in the vault (count only, no content reading)."""
    root = Path(vault_path)
    stats = {
        "papers": 0,
        "discussions": 0,
        "concepts": 0,
        "connections": 0,
    }
    mapping = {
        "wiki/01_papers": "papers",
        "wiki/02_discussions": "discussions",
        "wiki/03_concepts": "concepts",
        "wiki/04_connections": "connections",
    }
    for dir_path, key in mapping.items():
        d = root / dir_path
        if d.exists():
            stats[key] = len([f for f in d.glob("*.md")])
    return stats


def init_git(vault_path: str) -> bool:
    """Initialize git and make the first commit if not already initialized. Returns whether init was performed."""
    root = Path(vault_path)
    git_dir = root / ".git"
    if git_dir.exists():
        return False

    import subprocess
    subprocess.run(["git", "init"], cwd=str(root), capture_output=True)
    subprocess.run(
        ["git", "config", "user.email", "paper-talk-wiki@local"],
        cwd=str(root), capture_output=True,
    )
    subprocess.run(
        ["git", "config", "user.name", "paper-talk-wiki"],
        cwd=str(root), capture_output=True,
    )
    subprocess.run(["git", "add", "."], cwd=str(root), capture_output=True)
    subprocess.run(
        ["git", "commit", "-m", "init: paper-talk-wiki"],
        cwd=str(root), capture_output=True,
    )
    return True


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        print("Usage: init_wiki.py <command> <vault_path>")
        print("Commands: check | create | stats")
        sys.exit(1)

    cmd = sys.argv[1]
    vpath = sys.argv[2]

    if cmd == "check":
        status, missing = check_structure(vpath)
        print(f"STATUS={status}")
        if missing:
            print(f"MISSING={','.join(missing)}")

    elif cmd == "stats":
        stats = get_stats(vpath)
        for k, v in stats.items():
            print(f"{k}={v}")

    else:
        print(f"Unknown command: {cmd}")
        sys.exit(1)
