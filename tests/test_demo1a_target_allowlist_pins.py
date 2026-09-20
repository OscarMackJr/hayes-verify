"""TARGET-02: the three pinned legacy allowlists stay byte-unchanged, and the Phase 24 resolver
declares none of its own.

TARGET-02's literal text is two halves. This file is the first: the three pinned legacy
allowlists (`aa4_git_object_provider.py`, `stream_git_object_provider.py`,
`demo0_git_reader.py`) stay byte-unchanged, proven by a named check pinned to a stated revision
rather than a bare `git diff` (override 28's stated rationale -- a bare diff with no revision
argument compares the working tree to the index, which passes vacuously the moment a change to
one of the three is **committed**). The second half -- the Phase 24 target resolver declares no
verb allowlist of its own and reaches subprocess only through `demo1a_git_reader`'s existing
four-verb allowlist (D24-07: the reuse reading is confirmed, not a new declaration) -- belongs to
plan 24-05, named here in this docstring as not yet present at the time this file is written.

**Why the revision, not the working tree or a bare diff.** `PHASE_TWENTY_FOUR_PIN_REVISION` is
this repository's own HEAD, measured at plan-writing time on 2026-09-20, before Phase 24's first
commit. `git diff --quiet <revision> -- <paths>` compares the three paths at that revision against
their current state; a bare `git diff --quiet -- <paths>` (no revision argument) would instead
compare the working tree to the index and would agree with itself the moment a change to one of
the three files was committed -- agreeing with itself is not evidence, and is exactly what
override 28 exists to catch.

**Test code's own latitude for a read-only git call (D20-17/D20-18).** `_git_diff_quiet` and the
helpers alongside it invoke `git` directly through `subprocess.run`, hardened the same way
`demo1a_git_reader._git_env` is: an environment rebuilt from an allowlist rather than inherited
and filtered, `--no-optional-locks` ahead of the verb, and `GIT_OPTIONAL_LOCKS=0` forced in the
child's environment. This file adds no verb to `demo1a_git_reader.ALLOWED_GIT_VERBS` and no
shipped `src/hayes_verify` module reaches `subprocess` from here.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_target_allowlist_pins.py
"""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path
from typing import Final

import pytest

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

# TARGET-02, ROADMAP criterion 2: the three legacy allowlists this phase must prove
# byte-unchanged. None is `demo1a_git_reader.py` -- that module is not one of the three, and is
# reused, not re-pinned (24-CONTEXT.md § canonical_refs).
PINNED_ALLOWLIST_PATHS: Final[tuple[str, ...]] = (
    "src/hayes_verify/aa4_git_object_provider.py",
    "src/hayes_verify/stream_git_object_provider.py",
    "src/hayes_verify/demo0_git_reader.py",
)

# This repository's own HEAD, measured at plan-writing time on 2026-09-20, before Phase 24's
# first commit (24-RESEARCH.md § Pitfall 4, re-measured and re-cited in 24-01-PLAN.md). A bare
# `git diff --quiet -- <paths>` is forbidden here because it passes vacuously the moment a change
# to one of the three is committed (override 28's stated rationale) -- pinning to a revision from
# before this phase started is what makes the comparison mean something.
PHASE_TWENTY_FOUR_PIN_REVISION: Final[str] = "b2abf6084aed39d72a2242fc6c3b806681e5daf5"

_REVISION_PATTERN: Final[str] = r"^[0-9a-f]{40}$"
_REVISION_RE: Final[re.Pattern[str]] = re.compile(_REVISION_PATTERN)

# The child git's entire environment, rebuilt from this allowlist rather than inherited and
# filtered -- mirrors `demo1a_git_reader.ALLOWED_GIT_ENV_NAMES`'s discipline, narrowed to what a
# read-only diff/rev-parse/merge-base call from test code needs.
_GIT_ENV_ALLOWLIST: Final[frozenset[str]] = frozenset({"PATH", "SYSTEMROOT", "HOME", "USERPROFILE"})


def _hardened_git_env() -> dict[str, str]:
    """The child git's environment, rebuilt from `_GIT_ENV_ALLOWLIST` and then forced over with
    `GIT_CONFIG_NOSYSTEM=1`, `GIT_TERMINAL_PROMPT=0`, `GIT_OPTIONAL_LOCKS=0`, `LC_ALL=C` -- the
    same four overrides `demo1a_git_reader._git_env` forces, for the same reasons."""
    env = {name: value for name, value in os.environ.items() if name in _GIT_ENV_ALLOWLIST}
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_OPTIONAL_LOCKS"] = "0"
    env["LC_ALL"] = "C"
    return env


def _git_diff_quiet(revision: str, paths: tuple[str, ...]) -> int:
    """`git diff --quiet <revision> -- <paths>`'s own return code: 0 when every path is unchanged
    against `revision`, non-zero otherwise.

    `revision` is validated against `_REVISION_PATTERN` before it ever reaches argv, so no
    caller-supplied string can become a flag. `paths` come only from `PINNED_ALLOWLIST_PATHS` at
    every call site in this file, never from a caller. The verb is the fixed literal `"diff"`; a
    literal `--` separates the revision from the paths.
    """
    if not _REVISION_RE.fullmatch(revision):
        raise ValueError(f"revision {revision!r} does not match {_REVISION_PATTERN!r}")
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(REPO_ROOT),
            "diff",
            "--quiet",
            revision,
            "--",
            *paths,
        ],
        check=False,
        capture_output=True,
        cwd=REPO_ROOT,
        env=_hardened_git_env(),
    )
    return completed.returncode


def _git_rev_parse_or_none(*args: str) -> str | None:
    """Hardened `git rev-parse`, returning `None` rather than raising when the ref does not
    resolve -- e.g. `<root-commit>^`, which has no parent. Used only to derive the planted
    revision for the load-bearing leg below; the named check itself never calls this."""
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), "rev-parse", *args],
        check=False,
        capture_output=True,
        cwd=REPO_ROOT,
        env=_hardened_git_env(),
        text=True,
    )
    if completed.returncode != 0:
        return None
    return completed.stdout.strip()


def _git_log_commits_touching(path: str) -> tuple[str, ...]:
    """Every commit SHA that touched `path`, most recent first. Used only to derive the planted
    revision for the load-bearing leg below."""
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), "log", "--format=%H", "--", path],
        check=True,
        capture_output=True,
        cwd=REPO_ROOT,
        env=_hardened_git_env(),
        text=True,
    )
    return tuple(line.strip() for line in completed.stdout.splitlines() if line.strip())


# ---------------------------------------------------------------------------------------------
# TARGET-02's named check.
# ---------------------------------------------------------------------------------------------


def test_the_three_pinned_allowlists_are_byte_unchanged() -> None:
    """TARGET-02's named check, cited by every plan in this phase: the three pinned legacy
    allowlists are byte-unchanged against `PHASE_TWENTY_FOUR_PIN_REVISION`."""
    for path in PINNED_ALLOWLIST_PATHS:
        assert (REPO_ROOT / path).is_file(), path
    assert _REVISION_RE.fullmatch(PHASE_TWENTY_FOUR_PIN_REVISION), PHASE_TWENTY_FOUR_PIN_REVISION
    assert _git_diff_quiet(PHASE_TWENTY_FOUR_PIN_REVISION, PINNED_ALLOWLIST_PATHS) == 0


def test_the_byte_unchanged_pin_fires_on_a_planted_revision() -> None:
    """The load-bearing leg: `_git_diff_quiet` reports a real difference rather than always
    returning 0. The revision is derived mechanically, never a second hard-coded literal --
    the parent of the most recent commit touching `demo0_git_reader.py`, resolved to a full SHA
    with `git rev-parse`. If that file's history holds only a root commit, this test skips with an
    explicit reason rather than passing vacuously."""
    target = "src/hayes_verify/demo0_git_reader.py"
    commits = _git_log_commits_touching(target)
    assert commits, f"{target} has no commit history -- this control would be vacuous"
    latest = commits[0]

    parent = _git_rev_parse_or_none(f"{latest}^")
    if parent is None:
        pytest.skip(f"{latest} is a root commit for {target}; no parent revision to plant against")
    assert _REVISION_RE.fullmatch(parent), parent

    assert _git_diff_quiet(parent, (target,)) != 0

    # The clean leg, in the same test: the real pin still reports no difference against the same
    # one path, so the control discriminates rather than refusing everything it is shown.
    assert _git_diff_quiet(PHASE_TWENTY_FOUR_PIN_REVISION, (target,)) == 0


def test_the_pin_revision_is_an_ancestor_of_head() -> None:
    """The pin is a real revision on this branch's history, not a typo that would make the first
    test error rather than assert: `git merge-base --is-ancestor <pin> HEAD` exits 0."""
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(REPO_ROOT),
            "merge-base",
            "--is-ancestor",
            PHASE_TWENTY_FOUR_PIN_REVISION,
            "HEAD",
        ],
        check=False,
        capture_output=True,
        cwd=REPO_ROOT,
        env=_hardened_git_env(),
    )
    assert completed.returncode == 0, completed.returncode
