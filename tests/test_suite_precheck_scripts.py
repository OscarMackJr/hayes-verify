"""Phase 85 plan 01, CDFIX-01 (D85-12, D85-13): the dangling walk and the shard precheck.

What this proves.
* `scripts/suite_dangling_walk.py`: `dangling_count` is 0 over an empty tree and over a missing
  root, counts a planted dangling link, and its main prints `DANGLING <n>`.
* `scripts/suite_precheck.py`: driven through an injected runner (a dict-backed fake keyed on the
  command's first two words), it stops at the first failure with `PRECHECK_FAIL <what>`: a wrong
  head before any later git call, a foreign venv python (its own launcher pids excluded), a
  missing `ps` (fail closed, no traceback), a porcelain mismatch, a dirty diff, a planted
  conftest and a planted dangling link; a clean fixture tree ends `PRECHECK_OK`.
* Each behaviour is a module-level checker; `test_each_precheck_check_is_load_bearing` runs each
  checker against an in-memory disarmed stand-in passed as an argument and requires an
  AssertionError. Nothing is patched and nothing is disarmed on disk.

No real git command runs and no process is killed: every repository root is a `tmp_path`
fixture tree and every command goes to the fake runner.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_suite_precheck_scripts.py
"""

from __future__ import annotations

import contextlib
import io
import runpy
from collections.abc import Callable
from pathlib import Path
from typing import Final

import pytest

SCRIPTS: Final[Path] = Path(__file__).resolve().parents[1] / "scripts"
WALK: Final = runpy.run_path(str(SCRIPTS / "suite_dangling_walk.py"))
PRECHECK: Final = runpy.run_path(str(SCRIPTS / "suite_precheck.py"))

FROZEN: Final[str] = "a" * 40
OTHER: Final[str] = "b" * 40
N0: Final[int] = 2
OWN_PID: Final[int] = 84004
FOREIGN_PID: Final[int] = 55555
PS_HEADER: Final[str] = "      PID    PPID    PGID     WINPID   TTY         UID    STIME COMMAND"


def _ps_line(winpid: int, command: str) -> str:
    return f"     1234       1    1234 {winpid:>10}  cons0    197609 10:00:00 {command}"


VENV_COMMAND: Final[str] = "/c/temp/repo/.venv/Scripts/python"
OWN_PS: Final[str] = "\n".join(
    [PS_HEADER, _ps_line(OWN_PID, VENV_COMMAND), _ps_line(7, "/usr/bin/bash")]
)
FOREIGN_PS: Final[str] = "\n".join([PS_HEADER, _ps_line(FOREIGN_PID, VENV_COMMAND)])


class FakeRunner:
    """A dict-backed runner keyed on the command's first two words; it records every argv."""

    def __init__(self, answers: dict) -> None:
        self.answers = answers
        self.seen: list[list[str]] = []

    def __call__(self, argv) -> tuple[int, str]:
        self.seen.append(list(argv))
        key = tuple(argv[:2])
        if key not in self.answers:
            raise AssertionError(f"unexpected command {list(argv)}")
        answer = self.answers[key]
        if isinstance(answer, BaseException):
            raise answer
        return answer


ANSWER_KEYS: Final = {
    "head": ("git", "rev-parse"),
    "ps": ("ps", "-W"),
    "porcelain": ("git", "status"),
    "diff": ("git", "diff"),
}


def _answers(**overrides) -> dict:
    answers = {
        ANSWER_KEYS["head"]: (0, FROZEN + "\n"),
        ANSWER_KEYS["ps"]: (0, PS_HEADER + "\n"),
        ANSWER_KEYS["porcelain"]: (0, " M one\n?? two\n"),
        ANSWER_KEYS["diff"]: (0, ""),
    }
    for name, value in overrides.items():
        answers[ANSWER_KEYS[name]] = value
    return answers


def _captured(call: Callable, *arguments, **keywords) -> tuple[object, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = call(*arguments, **keywords)
    return code, out.getvalue(), err.getvalue()


def _precheck(main: Callable, root: Path, runner: FakeRunner) -> tuple[object, list[str], str]:
    code, out, err = _captured(
        main, [FROZEN, str(N0)], runner=runner, own_pids=frozenset({OWN_PID}), repo_root=root
    )
    return code, out.splitlines(), err


@contextlib.contextmanager
def _dangling_link(link: Path):
    """Plant `link` pointing at a missing target; skip if the OS refuses; always remove it."""
    link.parent.mkdir(parents=True, exist_ok=True)
    try:
        link.symlink_to(link.parent / "missing-target")
    except OSError as exc:
        reason = f"the OS refused to create a symlink: {type(exc).__name__}"
        print(reason)
        pytest.skip(reason)
    try:
        yield link
    finally:
        link.unlink()


# ---------------------------------------------------------------------------------------------
# Checkers: each raises AssertionError on any deviation from its behaviour
# ---------------------------------------------------------------------------------------------


def _check_walk_empty(fn: Callable, root: Path) -> None:
    assert fn(root) == 0


def _check_walk_planted(fn: Callable, root: Path) -> None:
    with _dangling_link(root / "planted"):
        assert fn(root) == 1


def _check_walk_missing_root(fn: Callable, root: Path) -> None:
    assert fn(root / "no-such-root") == 0


def _check_walk_main(fn: Callable, root: Path) -> None:
    with _dangling_link(root / "walked" / "planted"):
        code, out, _ = _captured(fn, [str(root / "walked")])
    assert out == "DANGLING 1\n", out
    assert code == 0


def _check_head(fn: Callable, root: Path) -> None:
    runner = FakeRunner(_answers(head=(0, OTHER + "\n")))
    code, lines, _ = _precheck(fn, root, runner)
    assert lines == [f"CHECK head {OTHER}", "PRECHECK_FAIL head"], lines
    assert code == 1
    assert [argv for argv in runner.seen if argv[:2] == ["git", "status"]] == []


def _check_venv_own(fn: Callable, root: Path) -> None:
    _, lines, _ = _precheck(fn, root, FakeRunner(_answers(ps=(0, OWN_PS))))
    assert "CHECK venv 0" in lines, lines
    assert "PRECHECK_FAIL venv" not in lines, lines


def _check_venv_foreign(fn: Callable, root: Path) -> None:
    code, lines, _ = _precheck(fn, root, FakeRunner(_answers(ps=(0, FOREIGN_PS))))
    assert lines[-2:] == ["CHECK venv 1", "PRECHECK_FAIL venv"], lines
    assert code == 1


def _check_ps_missing(fn: Callable, root: Path) -> None:
    runner = FakeRunner(_answers(ps=FileNotFoundError("ps")))
    code, lines, err = _precheck(fn, root, runner)
    assert lines[-1:] == ["PRECHECK_FAIL venv"], lines
    assert code == 1
    assert "Traceback" not in "\n".join(lines) + err


def _check_porcelain(fn: Callable, root: Path) -> None:
    text = "".join(f" M file{index}\n" for index in range(N0 + 1))
    code, lines, _ = _precheck(fn, root, FakeRunner(_answers(porcelain=(0, text))))
    assert lines[-2:] == [f"CHECK porcelain {N0 + 1}", "PRECHECK_FAIL porcelain"], lines
    assert code == 1


def _check_diff(fn: Callable, root: Path) -> None:
    code, lines, _ = _precheck(fn, root, FakeRunner(_answers(diff=(1, ""))))
    assert lines[-2:] == ["CHECK diff 1", "PRECHECK_FAIL diff"], lines
    assert code == 1


def _check_conftest(fn: Callable, root: Path) -> None:
    planted = root / "tests" / "conftest.py"
    planted.parent.mkdir(parents=True, exist_ok=True)
    planted.write_bytes(b"")
    code, lines, _ = _precheck(fn, root, FakeRunner(_answers()))
    assert lines[-1:] == ["PRECHECK_FAIL conftest"], lines
    assert code == 1


def _check_dangling(fn: Callable, root: Path) -> None:
    with _dangling_link(root / ".pytest-temp" / "planted"):
        code, lines, _ = _precheck(fn, root, FakeRunner(_answers()))
    assert lines[-2:] == ["CHECK dangling DANGLING 1", "PRECHECK_FAIL dangling"], lines
    assert code == 1


def _check_clean(fn: Callable, root: Path) -> None:
    (root / ".pytest-temp").mkdir(parents=True, exist_ok=True)
    code, lines, _ = _precheck(fn, root, FakeRunner(_answers(ps=(0, OWN_PS))))
    assert lines == [
        f"CHECK head {FROZEN}",
        "CHECK venv 0",
        f"CHECK porcelain {N0}",
        "CHECK diff 0",
        "CHECK conftest 0",
        "CHECK dangling DANGLING 0",
        "PRECHECK_OK",
    ], lines
    assert code == 0


# ---------------------------------------------------------------------------------------------
# The thirteen behaviour tests (D85-13)
# ---------------------------------------------------------------------------------------------


def test_dangling_count_is_zero_over_an_empty_tree(tmp_path: Path) -> None:
    _check_walk_empty(WALK["dangling_count"], tmp_path)


def test_dangling_count_counts_a_planted_dangling_link(tmp_path: Path) -> None:
    _check_walk_planted(WALK["dangling_count"], tmp_path)


def test_dangling_count_is_zero_over_a_missing_root(tmp_path: Path) -> None:
    _check_walk_missing_root(WALK["dangling_count"], tmp_path)


def test_the_walk_main_prints_dangling_n(tmp_path: Path) -> None:
    _check_walk_main(WALK["main"], tmp_path)


def test_a_wrong_head_fails_head_before_any_later_git_call(tmp_path: Path) -> None:
    _check_head(PRECHECK["main"], tmp_path)


def test_own_pids_are_excluded_from_the_venv_count(tmp_path: Path) -> None:
    _check_venv_own(PRECHECK["main"], tmp_path)


def test_a_foreign_venv_python_line_fails_venv(tmp_path: Path) -> None:
    _check_venv_foreign(PRECHECK["main"], tmp_path)


def test_a_missing_ps_fails_venv_without_a_traceback(tmp_path: Path) -> None:
    _check_ps_missing(PRECHECK["main"], tmp_path)


def test_a_porcelain_mismatch_fails_porcelain(tmp_path: Path) -> None:
    _check_porcelain(PRECHECK["main"], tmp_path)


def test_a_dirty_diff_fails_diff(tmp_path: Path) -> None:
    _check_diff(PRECHECK["main"], tmp_path)


def test_a_planted_conftest_fails_conftest(tmp_path: Path) -> None:
    _check_conftest(PRECHECK["main"], tmp_path)


def test_a_planted_dangling_link_fails_dangling(tmp_path: Path) -> None:
    _check_dangling(PRECHECK["main"], tmp_path)


def test_a_clean_fixture_tree_ends_precheck_ok(tmp_path: Path) -> None:
    _check_clean(PRECHECK["main"], tmp_path)


# ---------------------------------------------------------------------------------------------
# Negative controls: each checker fails, by AssertionError, on its disarmed stand-in
# ---------------------------------------------------------------------------------------------


def _count_one(root) -> int:
    return 1


def _count_zero(root) -> int:
    return 0


def _walk_main_zero(argv=None) -> int:
    print("DANGLING 0")
    return 0


def _main_without_own_pids(argv=None, **keywords) -> int:
    return PRECHECK["main"](argv, **{**keywords, "own_pids": frozenset()})


def _main_fails_head(argv=None, **keywords) -> int:
    print("PRECHECK_FAIL head")
    return 1


def _main_always_ok(argv=None, **keywords) -> int:
    print("PRECHECK_OK")
    return 0


LOAD_BEARING_CASES: Final = (
    ("walk-empty", _check_walk_empty, WALK["dangling_count"], _count_one),
    ("walk-planted", _check_walk_planted, WALK["dangling_count"], _count_zero),
    ("walk-missing-root", _check_walk_missing_root, WALK["dangling_count"], _count_one),
    ("walk-main", _check_walk_main, WALK["main"], _walk_main_zero),
    ("head", _check_head, PRECHECK["main"], _main_always_ok),
    ("venv-own", _check_venv_own, PRECHECK["main"], _main_without_own_pids),
    ("venv-foreign", _check_venv_foreign, PRECHECK["main"], _main_always_ok),
    ("ps-missing", _check_ps_missing, PRECHECK["main"], _main_always_ok),
    ("porcelain", _check_porcelain, PRECHECK["main"], _main_always_ok),
    ("diff", _check_diff, PRECHECK["main"], _main_always_ok),
    ("conftest", _check_conftest, PRECHECK["main"], _main_always_ok),
    ("dangling", _check_dangling, PRECHECK["main"], _main_always_ok),
    ("clean", _check_clean, PRECHECK["main"], _main_fails_head),
)
_CASES_BY_ID: Final = {row[0]: row for row in LOAD_BEARING_CASES}


@pytest.mark.parametrize("case_id", [row[0] for row in LOAD_BEARING_CASES])
def test_each_precheck_check_is_load_bearing(case_id: str, tmp_path: Path) -> None:
    _, checker, _, disarmed = _CASES_BY_ID[case_id]
    with pytest.raises(AssertionError):
        checker(disarmed, tmp_path)
