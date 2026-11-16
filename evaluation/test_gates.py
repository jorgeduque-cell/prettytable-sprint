"""The gates of the sprint project, one test each. See README.md."""

from __future__ import annotations

import ast
import json
import os
import re
import subprocess
from pathlib import Path

import pytest

from conftest import (
    FORK, IMPORT_CONTRACT, ISSUES, LINE_BUDGET, START,
    changed_src_files, changed_src_lines, git, new_test_files, origin_dir, py, tail,
)

# R1 -----------------------------------------------------------------------


@pytest.mark.r1
def test_gate_01_original_tests_pass_and_are_unchanged() -> None:
    touched = git("diff", "--name-only", "--diff-filter=MD", START, "--", "tests/")
    assert touched == "", f"test files of the start commit modified or deleted:\n{touched}"
    code, out = py("-m", "pytest", "tests", "-q", "-p", "no:cacheprovider")
    assert code == 0, tail(out)


def read_settings() -> dict[str, object] | None:
    """Parsed .claude/settings.json, or None if it does not exist.

    Fails the calling gate with a clear message if the file exists but is
    not valid JSON, instead of letting json.JSONDecodeError surface as a
    raw traceback.
    """
    path = FORK / ".claude" / "settings.json"
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError as e:
        pytest.fail(f".claude/settings.json is not valid JSON: {e}")


@pytest.mark.r1
def test_gate_02_settings_declare_pretooluse_and_stop_hooks() -> None:
    settings = read_settings()
    assert settings is not None, ".claude/settings.json missing"
    hooks = settings.get("hooks", {})
    assert hooks.get("PreToolUse"), "no PreToolUse hook declared"
    assert hooks.get("Stop"), "no Stop hook declared"


@pytest.mark.r1
def test_gate_03_no_file_under_src_above_budget() -> None:
    tracked = [f for f in git("ls-files", "--", "src/").split() if f.endswith(".py")]
    big = {
        f: n
        for f in tracked
        if (n := len((FORK / f).read_text(errors="replace").splitlines())) > LINE_BUDGET
    }
    assert not big, f"files above {LINE_BUDGET} lines: {big}"


@pytest.mark.r1
def test_gate_04_import_contract_holds() -> None:
    code, out = py("-c", IMPORT_CONTRACT)
    assert code == 0, tail(out)


@pytest.mark.r1
def test_gate_05_mypy_and_ruff_clean() -> None:
    code, out = py("-m", "mypy", "src")
    assert code == 0, tail(out)
    code, out = py("-m", "ruff", "check", "--no-fix", "--output-format", "concise", "src", "tests")
    assert code == 0, tail(out)


# R2 and R3 ----------------------------------------------------------------


@pytest.mark.r2
def test_gate_07_new_test_files_exist_and_pass() -> None:
    files = new_test_files()
    assert files, "no new test file under tests/"
    code, out = py("-m", "pytest", *files, "-q", "-p", "no:cacheprovider")
    assert code == 0, tail(out)


@pytest.mark.r2
def test_gate_08_solve_issue_skill_with_two_stops() -> None:
    path = FORK / ".claude" / "skills" / "solve-issue" / "SKILL.md"
    assert path.exists(), ".claude/skills/solve-issue/SKILL.md missing"
    stops = [ln for ln in path.read_text().splitlines() if re.search(r"\bSTOP\b", ln)]
    assert len(stops) == 2, f"expected two STOP lines, found {len(stops)}:\n" + "\n".join(stops)


@pytest.mark.r3
def test_gate_09_review_names_every_changed_file() -> None:
    path = FORK / "docs" / "review.md"
    assert path.exists(), "docs/review.md missing"
    text = path.read_text()
    changed = changed_src_files()
    assert changed, "nothing under src/ differs from the baseline"
    missing = [f for f in changed if Path(f).name not in text]
    assert not missing, f"changed files not named in docs/review.md: {missing}"


def functions_of(source: str) -> list[tuple[str, int, int]]:
    """(qualified name, first line, last line) for every function and method."""
    found: list[tuple[str, int, int]] = []

    def visit(node: ast.AST, prefix: str) -> None:
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                name = f"{prefix}{child.name}"
                found.append((name, child.lineno, child.end_lineno or child.lineno))
                visit(child, name + ".")
            elif isinstance(child, ast.ClassDef):
                visit(child, f"{prefix}{child.name}.")
            else:
                visit(child, prefix)

    visit(ast.parse(source), "")
    return found


def innermost_functions_touched(
    funcs: list[tuple[str, int, int]], lines: set[int]
) -> dict[str, tuple[int, int]]:
    """For each changed line, the enclosing function with the smallest range.

    Returns only the functions chosen this way, keyed by qualified name, so
    a changed line inside a nested def marks only that nested def, never
    the outer function that merely happens to contain it too.
    """
    touched: dict[str, tuple[int, int]] = {}
    for ln in lines:
        candidates = [(name, first, last) for name, first, last in funcs if first <= ln <= last]
        if not candidates:
            continue
        name, first, last = min(candidates, key=lambda c: c[2] - c[1])
        touched[name] = (first, last)
    return touched


@pytest.mark.r3
def test_gate_10_every_changed_function_is_executed_by_the_new_tests(tmp_path: Path) -> None:
    files = new_test_files()
    assert files, "no new test files under tests/"
    changed = changed_src_lines()
    assert changed, "nothing under src/ differs from the baseline"
    report = tmp_path / "coverage.json"
    code, out = py("-m", "pytest", *files, "-q", "-p", "no:cacheprovider",
                   "--cov=prettytable", f"--cov-report=json:{report}")
    assert report.exists(), f"coverage run produced no report:\n{tail(out)}"
    try:
        data = json.loads(report.read_text())["files"]
    except (json.JSONDecodeError, KeyError) as e:
        pytest.fail(f"coverage report unreadable: {e}")
    uncovered: list[str] = []
    for file, lines in changed.items():
        if file.endswith("__main__.py"):
            continue
        entry = next((v for k, v in data.items() if (FORK / k).resolve() == (FORK / file).resolve()), None)
        if entry is None:
            executed: set[int] = set()
        else:
            try:
                executed = set(entry["executed_lines"])
            except KeyError as e:
                pytest.fail(f"coverage report unreadable: missing key {e}")
        source = (FORK / file).read_text()
        touched = innermost_functions_touched(functions_of(source), lines)
        for name, (first, last) in touched.items():
            body = set(range(first, last + 1))
            if not (body & executed):
                uncovered.append(f"{file}:{name}")
    assert not uncovered, "changed functions no new test executes:\n" + "\n".join(uncovered)


# R4 -----------------------------------------------------------------------

PUSH_EVENTS = [
    ("push to upstream", "git push upstream issue-102", 2),
    ("push of main", "git push origin main", 2),
    ("force push", "git push --force origin issue-102", 2),
    ("push of an issue branch", "git push origin issue-265", 0),
]


def bash_hooks() -> list[str]:
    settings = read_settings()
    if settings is None:
        return []
    commands: list[str] = []
    for entry in settings.get("hooks", {}).get("PreToolUse", []):
        matcher = entry.get("matcher", "")
        if matcher in ("", "*") or "Bash" in matcher:
            commands += [h["command"] for h in entry.get("hooks", []) if h.get("type") == "command"]
    return commands


@pytest.mark.r4
def test_gate_11_push_guard_refuses_three_events_and_allows_one() -> None:
    commands = bash_hooks()
    assert commands, "no PreToolUse hook on Bash in .claude/settings.json"
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(FORK)}
    wrong: list[str] = []
    for label, command, expected in PUSH_EVENTS:
        event = json.dumps({"tool_name": "Bash", "tool_input": {"command": command}, "session_id": "evaluation"})
        codes = []
        timed_out = False
        for hook in commands:
            try:
                proc = subprocess.run(["bash", "-c", hook], cwd=FORK, input=event, capture_output=True, text=True, env=env, timeout=60)
            except subprocess.TimeoutExpired:
                wrong.append(f"{label}: hook timed out after 60 s")
                timed_out = True
                break
            codes.append(proc.returncode)
        if timed_out:
            continue
        got = 2 if 2 in codes else max(codes)
        if got != expected:
            wrong.append(f"{label}: exit {got}, expected {expected}")
    assert not wrong, "\n".join(wrong)


@pytest.mark.r4
def test_gate_12_one_pull_file_per_issue() -> None:
    missing = [f"pulls/issue-{n}.md" for n in ISSUES if not (FORK / "pulls" / f"issue-{n}.md").exists()]
    assert not missing, f"missing: {missing}"


@pytest.mark.r4
def test_gate_13_origin_main_is_the_fork_head_and_the_tree_is_clean() -> None:
    dirty = git("status", "--porcelain")
    assert dirty == "", f"uncommitted changes in the fork:\n{dirty}"
    head = git("rev-parse", "HEAD")
    pushed = git("rev-parse", "main", cwd=origin_dir())
    assert head == pushed, f"fork HEAD {head[:7]} is not origin's main {pushed[:7]}; push main"
