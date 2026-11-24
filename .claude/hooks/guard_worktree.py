"""Refuse Edit/Write on files outside the current worktree. Standard library only."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

from _common import project_dir, read_event, refuse


def worktree_root() -> Path:
    """CLAUDE_PROJECT_DIR if set, else `git rev-parse --show-toplevel`, else cwd."""
    if os.environ.get("CLAUDE_PROJECT_DIR"):
        return project_dir()
    proc = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode == 0 and proc.stdout.strip():
        return Path(proc.stdout.strip()).resolve()
    return project_dir()


def inside(path: Path, root: Path) -> bool:
    try:
        common = os.path.commonpath(
            [os.path.normcase(str(path)), os.path.normcase(str(root))]
        )
    except ValueError:  # different drives on Windows
        return False
    return common == os.path.normcase(str(root))


def main() -> None:
    event = read_event()
    raw = (event.get("tool_input") or {}).get("file_path")
    if not raw:
        return
    root = worktree_root()
    target = Path(raw)
    if not target.is_absolute():
        target = Path(event.get("cwd") or root) / target
    target = target.resolve()  # collapses `..` and symlinks, also for new files
    if not inside(target, root):
        refuse(f"guard_worktree: {target} is outside this worktree ({root}). Edit only inside it.")


if __name__ == "__main__":
    main()
