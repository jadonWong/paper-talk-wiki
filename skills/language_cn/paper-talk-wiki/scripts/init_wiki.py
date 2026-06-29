#!/usr/bin/env python3
"""
paper-talk-wiki 初始化辅助脚本。
纯文件系统操作：检测 vault 结构、创建目录、写入模板文件、统计。
不涉及 LLM 调用。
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
    检测 vault 结构。
    返回 (状态, 缺失列表)。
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

    # 检查是否完全空白 vs 有内容但不符合结构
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
    """创建完整 wiki 目录结构并写入初始文件。返回创建的文件列表。"""
    root = Path(vault_path)
    created = []

    for d in EXPECTED_DIRS:
        dir_path = root / d
        dir_path.mkdir(parents=True, exist_ok=True)
        created.append(d + "/")

    # 写入 CLAUDE.md
    claude_path = root / "CLAUDE.md"
    claude_path.write_text(claude_template, encoding="utf-8")
    created.append("CLAUDE.md")

    # 写入 wiki/index.md
    index_path = root / "wiki" / "index.md"
    index_path.write_text(index_content, encoding="utf-8")
    created.append("wiki/index.md")

    # 写入 wiki/log.md
    log_path = root / "wiki" / "log.md"
    log_path.write_text(log_content, encoding="utf-8")
    created.append("wiki/log.md")

    return created


def get_stats(vault_path: str) -> dict[str, int]:
    """统计 vault 中各类型页面的数量（仅计数，不读内容）。"""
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
    """若未初始化 git，则初始化并首次提交。返回是否执行了初始化。"""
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
        ["git", "commit", "-m", "init: paper-talk-wiki 初始化"],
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
