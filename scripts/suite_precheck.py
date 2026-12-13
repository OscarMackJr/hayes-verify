"""Governed-suite shard pre-launch check (Phase 85, CDFIX-01, D85-12).

Ported from the Phase 83 scratch original `C:/temp/v71-p83/83-precheck.sh`. Usage:

    ./.venv/Scripts/python.exe -B scripts/suite_precheck.py <frozen sha> <N0>

It runs from the repository root (derived from this file's location; no `cd`, no `chdir`) and,
stopping at the first failure, prints the original's six check lines in the original order:

    CHECK head <sha>              git rev-parse HEAD equals the frozen sha
    CHECK venv <n>                no venv python process other than this check's own
    CHECK porcelain <n>           git status --porcelain has N0 lines
    CHECK diff <rc>               the pinned pathspec has no working-tree diff
    CHECK conftest <n>            no conftest.py, tests/conftest.py or tests/__init__.py
    CHECK dangling DANGLING <n>   no dangling link under .pytest-temp

then `PRECHECK_OK` (exit 0); a failure prints `PRECHECK_FAIL <what>` (exit 1).

The frozen sha must be 40 lowercase hex and N0 ASCII digits; otherwise the usage line is printed
and the exit is 2, before any command runs. A git call that exits non-zero, or that cannot be run
at all (OSError, e.g. git missing from PATH), fails its own check (head, porcelain or diff).

The venv count drops `ps -W` lines whose WINPID (fourth column) is this process or its parent:
run through `./.venv/Scripts/python.exe`, the venv launcher is the interpreter's parent and its
own `ps -W` line names the venv python. When `ps` cannot be run the check fails closed.
"""

from __future__ import annotations

import os
import re
import runpy
import subprocess
import sys
from collections.abc import Callable, Iterable, Sequence
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
WALK_PATH = Path(__file__).resolve().with_name("suite_dangling_walk.py")
DIFF_PATHSPEC = (
    "pyproject.toml",
    "src",
    "schemas",
    "contracts",
    ".gitignore",
    ".planning/STATE.md",
)
CONFTEST_PATHS = ("conftest.py", "tests/conftest.py", "tests/__init__.py")
USAGE = "usage: suite_precheck.py <frozen sha> <N0>"
FROZEN_SHA = re.compile(r"[0-9a-f]{40}")
ASCII_DIGITS = re.compile(r"[0-9]+")


def run(argv: Sequence[str]) -> tuple[int, str]:
    """Run one command (argument list, no shell) at the repository root."""
    done = subprocess.run(list(argv), cwd=REPO_ROOT, capture_output=True, text=True, check=False)
    return done.returncode, done.stdout


def venv_python_count(ps_text: str, own_pids: Iterable[int]) -> int:
    """Count `ps -W` lines naming a venv python, skipping the header and our own pids."""
    own = {str(pid) for pid in own_pids}
    count = 0
    for line in ps_text.splitlines()[1:]:
        fields = line.split()
        if len(fields) >= 4 and fields[3] in own:
            continue
        lowered = line.lower()
        if "venv" in lowered and "python" in lowered:
            count += 1
    return count


def _dangling_count() -> Callable[[Path], int]:
    return runpy.run_path(str(WALK_PATH))["dangling_count"]


def _fail(what: str) -> int:
    print("PRECHECK_FAIL", what)
    return 1


def main(
    argv=None,
    *,
    runner: Callable[[Sequence[str]], tuple[int, str]] = run,
    own_pids: Iterable[int] | None = None,
    repo_root: Path = REPO_ROOT,
) -> int:
    arguments = list(sys.argv[1:] if argv is None else argv)
    if (
        len(arguments) != 2
        or not FROZEN_SHA.fullmatch(arguments[0])
        or not ASCII_DIGITS.fullmatch(arguments[1])
    ):
        print(USAGE)
        return 2
    frozen, expected = arguments[0], int(arguments[1])
    pids = {os.getpid(), os.getppid()} if own_pids is None else set(own_pids)
    root = Path(repo_root)

    try:
        head_code, head_text = runner(["git", "rev-parse", "HEAD"])
    except OSError:
        return _fail("head")
    head = head_text.strip()
    print("CHECK head", head)
    if head_code != 0 or head != frozen:
        return _fail("head")

    try:
        ps_code, ps_text = runner(["ps", "-W"])
    except OSError:
        return _fail("venv")
    if ps_code != 0:
        return _fail("venv")
    venv = venv_python_count(ps_text, pids)
    print("CHECK venv", venv)
    if venv != 0:
        return _fail("venv")

    try:
        status_code, porcelain_text = runner(["git", "status", "--porcelain"])
    except OSError:
        return _fail("porcelain")
    if status_code != 0:
        return _fail("porcelain")
    porcelain =len([line for line in porcelain_text.splitlines() if line.strip()])
    print("CHECK porcelain", porcelain)
    if porcelain != expected:
        return _fail("porcelain")

    try:
        diff = runner(["git", "diff", "--quiet", "--", *DIFF_PATHSPEC])[0]
    except OSError:
        return _fail("diff")
    print("CHECK diff", diff)
    if diff != 0:
        return _fail("diff")

    conftest = sum(1 for relative in CONFTEST_PATHS if os.path.lexists(root / relative))
    print("CHECK conftest", conftest)
    if conftest != 0:
        return _fail("conftest")

    dangling = _dangling_count()(root / ".pytest-temp")
    print("CHECK dangling DANGLING", dangling)
    if dangling != 0:
        return _fail("dangling")

    print("PRECHECK_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
