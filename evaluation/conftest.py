"""Shared paths and helpers for the evaluation suite.

Run from the repository root, prettytable-sprint/, with its virtualenv active:
    pytest evaluation            every review
    pytest evaluation -m r1      one review
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
FORK = HERE.parent
START = "start"
LINE_BUDGET = 600
IMPORT_CONTRACT = "from prettytable.prettytable import _str_block_width, OptionsType"
ISSUES = ("102", "474", "145")


def pytest_configure(config: pytest.Config) -> None:
    for review in ("r1", "r2", "r3", "r4"):
        config.addinivalue_line("markers", f"{review}: gates checked at review {review[1]}")


def pytest_sessionstart(session: pytest.Session) -> None:
    if not (FORK / "pyproject.toml").exists():
        pytest.exit(f"repository not found at {FORK}; evaluation/ must sit in its root", returncode=2)
    if not (FORK / ".git").exists():
        pytest.exit(f"{FORK} is not a git repository; run the Setup block of R1", returncode=2)
    try:
        import prettytable
    except ImportError:
        pytest.exit(
            "prettytable is not installed in this virtualenv; "
            "run pip install -e '.[tests]' in the fork",
            returncode=2,
        )
    module_file = Path(prettytable.__file__).resolve()
    if (FORK / "src").resolve() not in module_file.parents:
        pytest.exit(
            f"the installed prettytable is {module_file}, not the fork at {FORK}; "
            "activate the fork's virtualenv",
            returncode=2,
        )


def run(*args: str, cwd: Path = FORK) -> tuple[int, str]:
    proc = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


def git(*args: str, cwd: Path = FORK) -> str:
    code, out = run("git", "-C", str(cwd), *args)
    assert code == 0, f"git {' '.join(args)} failed:\n{out}"
    return out.strip()


def py(*args: str, cwd: Path = FORK) -> tuple[int, str]:
    return run(sys.executable, *args, cwd=cwd)


def tail(text: str, n: int = 20) -> str:
    return "\n".join(text.rstrip().splitlines()[-n:])


def origin_dir() -> Path:
    """The bare origin, wherever the remote points."""
    code, url = run("git", "-C", str(FORK), "remote", "get-url", "origin")
    if code != 0:
        pytest.fail("no origin remote; run the Setup block of R4")
    return (FORK / url.strip()).resolve()


def new_test_files() -> list[str]:
    out = git("diff", "--name-only", "--diff-filter=A", START, "--", "tests/")
    return [f for f in out.split() if f.endswith(".py")]


def base() -> str:
    """The tag `split` when it exists, the tag `start` before that: R3 and R4
    review what changed since the split, not the split itself."""
    code, _ = run("git", "-C", str(FORK), "rev-parse", "--verify", "--quiet", "refs/tags/split")
    return "split" if code == 0 else START


def changed_src_files() -> list[str]:
    return git("diff", "--name-only", base(), "--", "src/").split()


def changed_src_lines() -> dict[str, set[int]]:
    """Added or changed lines under src/ since the base, by file, new numbering."""
    diff = git("diff", "-U0", "--no-color", base(), "--", "src/")
    result: dict[str, set[int]] = {}
    current: str | None = None
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            current = line[6:]
            result.setdefault(current, set())
        elif line.startswith("@@") and current is not None:
            m = re.search(r"\+(\d+)(?:,(\d+))?", line)
            assert m
            start, count = int(m.group(1)), int(m.group(2) or 1)
            result[current].update(range(start, start + count))
    return {f: lines for f, lines in result.items() if lines}
