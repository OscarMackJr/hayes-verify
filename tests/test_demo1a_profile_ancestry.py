"""PROFILE-02, D23-18 (b): `hayes_verify.demo1a_profile_ancestry` proven on throwaway histories.

The Phase 24-27 ancestry walker composes the unchanged Phase 21 walker. Every throwaway history
here is a repository under `tmp_path`, built with `_init_throwaway`/`_commit_files_in_throwaway`
from `test_demo1a_profile_consumption_gate` (imported by basename), which go through
`_throwaway_git` and its refusal of this repository's own root. No git write verb is spelled
directly in this file.

**The live pin, added by plan 23-08 Task 1.** `PROFILE_RULING_RECORD_COMMIT` is this
repository's own ruling-record commit, measured from `git log` over the record's path, and the
last two items run the real walk over this repository's real history. Those items read the
committed ruling record; they never write it, never re-rule it and never judge whether the
ruling should have been given (CLAUDE.md Section Never re-open a genuinely-performed
checkpoint). What they decide is ancestry, and nothing else.

Tests reach the module's functions through the module object `ancestry`, never a `from` import of
a function, so an in-memory rebinding is observed (override 30).

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_profile_ancestry.py
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

import pytest
from test_demo0_summary import assert_reach_only_sanctioned_subprocess_readers
from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway, _init_throwaway

from hayes_verify import demo1a_checkpoint_ancestry as phase21_ancestry
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_profile_ancestry as ancestry
from hayes_verify import demo1a_profile_approval_gate as approval_gate
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit, ruling_record_problems

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
ANCESTRY_SOURCE: Final[Path] = REPO_ROOT / "src" / "hayes_verify" / "demo1a_profile_ancestry.py"

# The orchestrator's ruling-record commit: the commit in which the developer's seven verbatim
# selections were recorded. Measured by plan 23-08 Task 1 from
# `git log --format=%H -- <the record path>`, which lists exactly two commits; this is the newest.
# Never typed from memory, and never a commit id a document merely quotes:
# `test_the_pinned_profile_ruling_commit_is_the_first_ruled_version_of_the_record` below proves
# the pin is the first ruled version of the record and touches nothing else.
PROFILE_RULING_RECORD_COMMIT: Final[str] = "3c8e899f0cc489028e50396e6c0dd38f7355289a"

_RULING_RECORD_PATH: Final[str] = approval_gate.PHASE_TWENTY_THREE_RULING_RECORD_PATH

SANCTIONED_SUBPROCESS_READERS: Final[frozenset[str]] = frozenset(
    {"hayes_verify.demo1a_git_reader"}
)

_PHASE_TWENTY_FOUR_PATH: Final[str] = ".planning/phases/24-synthetic/a.md"
_NEW_DEMO1A_PATH: Final[str] = "src/hayes_verify/demo1a_synthetic_new.py"
_RULING_PATH: Final[str] = ".planning/phases/23-synthetic/23-CHECKPOINT-PROFILE-REVIEW.md"

# Pre-ruling paths that belong to Phases 22 and 23: two planning directories, and one pinned
# `demo1a_` path from each phase's set.
_PHASE_TWENTY_TWO_AND_THREE_PATHS: Final[tuple[str, ...]] = (
    ".planning/phases/22-synthetic/a.md",
    ".planning/phases/23-synthetic/a.md",
    "src/hayes_verify/demo1a_profile_conditions.py",
    "tests/test_demo1a_phase22_governance.py",
)


def _base_files() -> dict[str, str]:
    """A fresh mapping for a throwaway history's base commit."""
    return {".gitkeep": "placeholder\n"}


def _history(
    tmp_path: Path, *, before: tuple[str, ...], after: tuple[str, ...]
) -> tuple[Path, dict[str, str]]:
    """B -> X -> R -> Y in a throwaway repository: X adds `before` (absent when empty), R adds a
    synthetic ruling record, Y adds `after`. Returns the repository and the named commits."""
    repo = _init_throwaway(tmp_path, "throwaway")
    files = _base_files()
    commits: dict[str, str] = {}
    commits["base"] = _commit_files_in_throwaway(repo, files, tmp_path=tmp_path, message="base")
    previous = commits["base"]
    if before:
        files = dict(files) | {path: f"pre-ruling {path}\n" for path in before}
        commits["before"] = _commit_files_in_throwaway(
            repo, files, tmp_path=tmp_path, parents=(previous,), message="pre-ruling work"
        )
        previous = commits["before"]
    files = dict(files) | {_RULING_PATH: "synthetic ruling, never a developer ruling\n"}
    commits["ruling"] = _commit_files_in_throwaway(
        repo, files, tmp_path=tmp_path, parents=(previous,), message="synthetic ruling"
    )
    previous = commits["ruling"]
    files = dict(files) | {path: f"post-ruling {path}\n" for path in after}
    commits["head"] = _commit_files_in_throwaway(
        repo, files, tmp_path=tmp_path, parents=(previous,), message="post-ruling work"
    )
    return repo, commits


def _walk(repo: Path, commits: dict[str, str]) -> tuple[dict, ...]:
    return ancestry.pre_profile_ruling_phase_artifact_commits(
        repository_root=repo,
        base_commit=commits["base"],
        ruling_commit=commits["ruling"],
        head_commit=commits["head"],
    )


# ---------------------------------------------------------------------------------------------
# Throwaway histories
# ---------------------------------------------------------------------------------------------


def test_a_phase_24_directory_commit_before_the_profile_ruling_is_reported(
    tmp_path: Path,
) -> None:
    """B -> X -> R -> Y, X adding a Phase 24 directory path: exactly X is reported, naming that
    one path."""
    repo, commits = _history(tmp_path, before=(_PHASE_TWENTY_FOUR_PATH,), after=())
    assert _walk(repo, commits) == (
        {"commit": commits["before"], "paths": (_PHASE_TWENTY_FOUR_PATH,)},
    )


def test_commits_after_the_profile_ruling_are_not_reported(tmp_path: Path) -> None:
    """B -> R -> Y, Y adding the same Phase 24 path and a new `demo1a_` path after the ruling:
    nothing is reported."""
    repo, commits = _history(
        tmp_path, before=(), after=(_PHASE_TWENTY_FOUR_PATH, _NEW_DEMO1A_PATH)
    )
    assert _walk(repo, commits) == ()


def test_a_new_demo1a_path_before_the_profile_ruling_is_reported(tmp_path: Path) -> None:
    """A pre-ruling commit adding a `demo1a_` module outside the pinned Phase 20-23 set is
    reported."""
    repo, commits = _history(tmp_path, before=(_NEW_DEMO1A_PATH,), after=())
    assert _walk(repo, commits) == ({"commit": commits["before"], "paths": (_NEW_DEMO1A_PATH,)},)


def test_a_phase_22_or_23_path_before_the_profile_ruling_is_not_reported(
    tmp_path: Path,
) -> None:
    """A pre-ruling commit adding Phase 22 and 23 planning paths and pinned Phase 22 and 23
    `demo1a_` paths is not reported, although the Phase 21 walker it composes, given the same
    widened pinned set, does report the two planning directories: the filter is what drops
    them."""
    repo, commits = _history(tmp_path, before=_PHASE_TWENTY_TWO_AND_THREE_PATHS, after=())
    assert _walk(repo, commits) == ()
    composed = phase21_ancestry.pre_ruling_phase_artifact_commits(
        repository_root=repo,
        base_commit=commits["base"],
        ruling_commit=commits["ruling"],
        head_commit=commits["head"],
        pinned_paths=ancestry.PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS,
    )
    assert composed == (
        {
            "commit": commits["before"],
            "paths": (
                ".planning/phases/22-synthetic/a.md",
                ".planning/phases/23-synthetic/a.md",
            ),
        },
    )


def test_the_phase_24_to_27_predicate_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The real walker reports the pre-ruling Phase 24 commit; with the module's own predicate
    rebound to reject every path, the same walk over the same history reports nothing."""
    repo, commits = _history(tmp_path, before=(_PHASE_TWENTY_FOUR_PATH,), after=())
    assert _walk(repo, commits) == (
        {"commit": commits["before"], "paths": (_PHASE_TWENTY_FOUR_PATH,)},
    )
    monkeypatch.setattr(
        ancestry,
        "is_phase_twenty_four_to_twenty_seven_path",
        lambda _path, **_kwargs: False,
        raising=True,
    )
    assert _walk(repo, commits) == ()


# ---------------------------------------------------------------------------------------------
# The tree at HEAD, the reach proof and the capability gates
# ---------------------------------------------------------------------------------------------


def test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head():
    """T-23-52: the four pinned Phase 22 paths are tracked at HEAD, the Phase 23 set is the
    fifteen declared paths, and every `demo1a_` path at HEAD outside Phases 20-22 is one of them,
    read through the four-verb reader alone."""
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    measured = phase21_ancestry.demo1a_artifact_paths_at(head, repository_root=REPO_ROOT)
    assert len(ancestry.PHASE_TWENTY_TWO_DEMO1A_PATHS) == 4
    assert ancestry.PHASE_TWENTY_TWO_DEMO1A_PATHS <= measured, (
        ancestry.PHASE_TWENTY_TWO_DEMO1A_PATHS - measured
    )
    assert len(ancestry.PHASE_TWENTY_THREE_DEMO1A_PATHS) == 15
    through_twenty_two = (
        phase21_ancestry.PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS
        | ancestry.PHASE_TWENTY_TWO_DEMO1A_PATHS
    )
    later = measured - through_twenty_two
    assert later <= ancestry.PHASE_TWENTY_THREE_DEMO1A_PATHS, (
        later - ancestry.PHASE_TWENTY_THREE_DEMO1A_PATHS
    )
    assert ancestry.PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS == (
        through_twenty_two | ancestry.PHASE_TWENTY_THREE_DEMO1A_PATHS
    )
    for path in ancestry.PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS:
        assert phase21_ancestry.is_demo1a_artifact_path(path), path


def test_the_profile_ancestry_module_reaches_subprocess_only_through_the_git_reader(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """T-23-54: the module's whole first-party import closure imports no network module and
    reaches `subprocess` only through the four-verb reader."""
    assert_reach_only_sanctioned_subprocess_readers(
        ANCESTRY_SOURCE,
        "hayes_verify.demo1a_profile_ancestry",
        monkeypatch,
        sanctioned=SANCTIONED_SUBPROCESS_READERS,
    )


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    """Every control in `CAPABILITY_CONTROL_GATES` is a real attribute of the module and every
    gate a real top-level `def` in this file, found with `ast`; a planted pair whose gate does not
    exist is reported by the same computation."""
    tree = ast.parse(Path(__file__).resolve().read_text(encoding="utf-8"))
    defined = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}

    def _missing(pairs: tuple[tuple[str, str], ...]) -> list[tuple[str, str]]:
        return [
            (control, name)
            for control, name in pairs
            if not (hasattr(ancestry, control) and name in defined)
        ]

    assert len(ancestry.CAPABILITY_CONTROL_GATES) == 2
    assert _missing(ancestry.CAPABILITY_CONTROL_GATES) == []
    planted = (
        (
            "pre_profile_ruling_phase_artifact_commits",
            "test_a_planted_gate_that_does_not_exist_in_this_file",
        ),
    )
    assert _missing(planted) == list(planted)


# ---------------------------------------------------------------------------------------------
# 23-08 Task 1: the live ruling pin, on this repository's own history (D23-18 (b))
# ---------------------------------------------------------------------------------------------


def _ruling_record_text_at(commit: str) -> str:
    """The Phase 23 ruling record's own text at `commit`, read only through
    `blob_at_commit` and `read_blob_bytes` -- never `git show`, and never the working tree, whose
    content is not what any later phase will be checked against."""
    blob = blob_at_commit(commit, _RULING_RECORD_PATH, repository_root=REPO_ROOT)
    assert blob is not None, commit
    return reader.read_blob_bytes(blob, repository_root=REPO_ROOT).decode("utf-8")


def test_the_pinned_profile_ruling_commit_is_the_first_ruled_version_of_the_record() -> None:
    """T-23-70: the pinned commit is the ruling commit itself, not a later edit and not a commit
    that also changed something else.

    Three independent facts, each measured here rather than quoted from any document: at
    `PROFILE_RULING_RECORD_COMMIT` the record carries at least one verbatim selection; at its
    first parent every one of the seven items reads `None` and the Phase 21 parser reports seven
    `RULING_SECTION_NOT_YET_RULED` sections, so the parent holds the unruled skeleton; and the
    commit's diff against that parent touches exactly the record path.

    This item reads the ruling; it does not review it. Whether the developer should have selected
    what the record says is not a question any test can or may ask.
    """
    ruled_text = _ruling_record_text_at(PROFILE_RULING_RECORD_COMMIT)
    selections = approval_gate.ruled_options(ruled_text)
    assert set(selections) == set(approval_gate.RULING_ITEM_IDS)
    assert any(label is not None for label in selections.values()), selections

    commit_info = reader.read_commit(PROFILE_RULING_RECORD_COMMIT, repository_root=REPO_ROOT)
    parent = commit_info["parents"][0]

    parent_text = _ruling_record_text_at(parent)
    parent_selections = approval_gate.ruled_options(parent_text)
    assert all(label is None for label in parent_selections.values()), parent_selections
    parent_problems = ruling_record_problems(parent_text)
    assert len(parent_problems) == len(approval_gate.RULING_ITEM_IDS), parent_problems
    assert all(
        problem.startswith("RULING_SECTION_NOT_YET_RULED") for problem in parent_problems
    ), parent_problems

    changed = reader.diff_tree_blobs(
        parent, PROFILE_RULING_RECORD_COMMIT, repository_root=REPO_ROOT
    )
    assert set(changed) == {_RULING_RECORD_PATH}, sorted(changed)


def test_no_phase_24_to_27_artifact_predates_the_profile_ruling() -> None:
    """T-23-71, D23-18 (b), ROADMAP criterion 2, live on this repository's own history: no commit
    reachable from HEAD back to `PHASE_TWENTY_ONE_BASE_COMMIT`, and not descended from the ruling
    commit, touches a Phase 24-27 path.

    Ancestry is the only signal; no timestamp is read. Non-vacuity is not claimed from this walk
    returning `()`: the five throwaway histories above drive the same walker over the same code
    and four of them report, so a walker that always answered `()` would fail there first.
    """
    head_commit = reader.resolve_head_commit(repository_root=REPO_ROOT)
    findings = ancestry.pre_profile_ruling_phase_artifact_commits(
        repository_root=REPO_ROOT,
        base_commit=phase21_ancestry.PHASE_TWENTY_ONE_BASE_COMMIT,
        ruling_commit=PROFILE_RULING_RECORD_COMMIT,
        head_commit=head_commit,
    )
    assert findings == (), findings
