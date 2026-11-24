"""PreToolUse on Bash: only `git push origin issue-N` (or worktree-issue-N) may run."""

import re, shlex
from _common import read_event, refuse

FORM = "expected form: git push origin issue-N"
BRANCH = re.compile(r"(worktree-)?issue-[0-9]+")


def check_segment(seg: list[str]) -> None:
    for word in seg[1:] if seg and seg[0].endswith(("sh", "powershell")) else []:
        check(word)  # bash -c "git push ..."
    gits = [i for i, w in enumerate(seg) if re.fullmatch(r"(.*/)?git(\.exe)?", w)]
    if not gits:
        return
    j = gits[0] + 1
    while j < len(seg) and seg[j].startswith("-"):  # git -C dir, -c k=v, --no-pager
        j += 2 if seg[j] in ("-C", "-c") else 1
    if seg[j : j + 1] != ["push"]:
        return
    flags = [a for a in seg[gits[0] + 1 :] if a.startswith("-")]
    pos = [a for a in seg[j + 1 :] if not a.startswith("-")]
    if any(f not in ("-u", "--set-upstream") for f in flags):  # --force, -f, --mirror, --delete...
        refuse(f"Refused: git push {' '.join(flags)} is not a plain push; {FORM}")
    if len(pos) != 2:
        refuse(f"Refused: git push must name both the remote and the branch; {FORM}")
    if pos[0] != "origin" or not BRANCH.fullmatch(pos[1]):
        refuse(f"Refused: git push {' '.join(pos)} is not allowed; {FORM}")


def check(command: str) -> None:
    lex = shlex.shlex(command.replace("\n", " ; ").replace("`", " ; "), posix=True, punctuation_chars=True)
    lex.whitespace_split = True
    try:
        tokens = [*lex, ";"]
    except ValueError:  # unbalanced quotes: crude split, the quote then fails the checks
        tokens = [*command.split(), ";"]
    seg: list[str] = []
    for tok in tokens:
        if not re.fullmatch(r"[;&|()<>]+", tok):  # && ; || | and redirects split commands
            seg.append(tok)
            continue
        if seg and seg[-1].isdigit() and tok[0] in "<>":
            seg.pop()  # the 2 of 2>&1
        check_segment(seg)
        seg = []


check(read_event().get("tool_input", {}).get("command", ""))
