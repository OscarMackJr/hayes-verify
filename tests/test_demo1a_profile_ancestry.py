"""PROFILE-02, D23-18 (b): `hayes_verify.demo1a_profile_ancestry` proven on throwaway histories.

The Phase 24-27 ancestry walker composes the unchanged Phase 21 walker. Every throwaway history
here is a repository under `tmp_path`, built with `_init_throwaway`/`_commit_files_in_throwaway`
from `test_demo1a_profile_consumption_gate` (imported by basename), which go through
`_throwaway_git` and its refusal of this repository's own root. No git write verb is spelled
directly in this file.

**The live pin, added by plan 23-08 Task 1 and moved into the module by plan 23-09.**
`PROFILE_RULING_RECORD_COMMIT` is this repository's own ruling-record commit. It is bound here
from `demo1a_profile_approval_gate`, where the gate a Phase 24-27 consumer calls is bound by it
too, and the last items run the real walk over this repository's real history. Those items read
the committed ruling record; they never write it, never re-rule it and never judge whether the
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
from collections.abc import Iterable, Mapping, Sequence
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
# selections were recorded. Measured by plan 23-08 Task 1, never typed from memory, and never a
# commit id a document merely quotes.
#
# The pin now lives in `demo1a_profile_approval_gate`, moved there by plan 23-09 so that the gate a
# Phase 24-27 consumer actually calls is bound by it and not only this test tree (CR-01). It is
# bound here rather than restated, so one pin serves both and the two cannot drift; the name stays
# exported because `tests/test_demo1a_profile_checkpoint_record.py` imports it from this module.
#
# This file previously carried a comment asserting that `git log --format=%H -- <the record path>`
# "lists exactly two commits". Nothing checked it -- prose asserting a control (IN-04, and CLAUDE.md
# Section Threat models in miniature) -- and it is replaced by an assertion that does carry the
# weight: `_first_ruled_version_problems` requires the record's blob at HEAD to equal its blob at
# the pinned commit, so no commit after the ruling changed the record. The commit *count* is
# deliberately not asserted instead, for two reasons. The four-verb reader allows only `cat-file`,
# `rev-parse`, `for-each-ref` and `merge-base`, so no history-listing verb is available to this
# file at all. And blob equality is the stronger claim in any case: a count of two is only a proxy
# for "nobody edited the record after the ruling", while blob equality forbids that edit directly,
# and would still hold if a commit touched the path without changing its content.
PROFILE_RULING_RECORD_COMMIT: Final[str] = approval_gate.PROFILE_RULING_RECORD_COMMIT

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


# Phase 28's own `demo1a_`-prefixed test files (DI-28-03-01). Declared here, test-only, by the
# developer's 2026-09-27 ruling "Test-only Phase 28 set": no `src/` change (28-01 H9), and the
# closed, historically scoped `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` is not widened
# (28-RESEARCH.md Pitfall 3).
PHASE_TWENTY_EIGHT_DEMO1A_TEST_PATHS: Final[frozenset[str]] = frozenset(
    {
        "tests/test_demo1a_w1_diagnosis.py",
        "tests/test_demo1a_phase28_governance.py",
        "tests/test_demo1a_w1_gate_record.py",
    }
)


def test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head():
    """T-23-52: the four pinned Phase 22 paths are tracked at HEAD, the Phase 23 set is the
    fifteen declared paths, and every `demo1a_` path at HEAD outside Phases 20-22 is one of them
    or a member of Phase 24's own declared set, read through the four-verb reader alone.

    The Phase 24 allowance was added by 24-01 Task 3: once any Phase 24 plan commits its own
    `demo1a_`-prefixed path (here, `tests/test_demo1a_target_allowlist_pins.py`), the original
    T-23-52 claim -- true for the whole of Phase 23, when nothing beyond it existed yet -- no
    longer holds unwidened. `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` is what the newly
    tracked path must belong to instead, and Task 2 populated it in this same plan.
    """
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
    assert len(PHASE_TWENTY_EIGHT_DEMO1A_TEST_PATHS) == 3
    assert PHASE_TWENTY_EIGHT_DEMO1A_TEST_PATHS <= measured, (
        PHASE_TWENTY_EIGHT_DEMO1A_TEST_PATHS - measured
    )
    through_twenty_three_or_phase_twenty_four_declared = (
        ancestry.PHASE_TWENTY_THREE_DEMO1A_PATHS
        | ancestry.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS
        | PHASE_TWENTY_EIGHT_DEMO1A_TEST_PATHS
    )
    assert later <= through_twenty_three_or_phase_twenty_four_declared, (
        later - through_twenty_three_or_phase_twenty_four_declared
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

    assert len(ancestry.CAPABILITY_CONTROL_GATES) == 4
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
    """T-23-70, IN-04: the pinned commit is the ruling commit itself, not a later edit and not a
    commit that also changed something else.

    Four independent facts, each measured here rather than quoted from any document: at
    `PROFILE_RULING_RECORD_COMMIT` **every** one of the seven items carries a verbatim selection,
    which is what this item's name has always claimed and what it now asserts; at its first parent
    every one of the seven reads `None` and the Phase 21 parser reports seven
    `RULING_SECTION_NOT_YET_RULED` sections, so the parent holds the unruled skeleton; the
    commit's diff against that parent touches exactly the record path; and the record's blob at
    HEAD is the blob it had at the pinned commit, so no commit after the ruling changed it.

    The decision is `_first_ruled_version_problems`, which is pure over these measurements and is
    proved to fire by `::test_the_first_ruled_version_check_fires_on_a_planted_partial_ruling`
    and `::test_the_first_ruled_version_check_is_load_bearing`, so the empty list below is a
    measurement and not a vacuity.

    This item reads the ruling; it does not review it. Whether the developer should have selected
    what the record says is not a question any test can or may ask.
    """
    measured = _measured_first_ruled_version_inputs()
    assert set(measured["ruled_options"]) == set(approval_gate.RULING_ITEM_IDS)
    assert measured["blob_at_the_ruling_commit"] is not None
    assert _first_ruled_version_problems(**measured) == [], measured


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


# ---------------------------------------------------------------------------------------------
# 23-09 Task 2, IN-04: the first-ruled-version claim, asserted rather than named
# ---------------------------------------------------------------------------------------------


# The five ways the claim "the pinned commit is the first ruled version of the record" can fail,
# named so a planted leg can assert exactly which one fired rather than merely that something did.
RULING_COMMIT_NOT_FULLY_RULED: Final[str] = "RULING_COMMIT_NOT_FULLY_RULED"
PARENT_CARRIES_A_SELECTION: Final[str] = "PARENT_CARRIES_A_SELECTION"
PARENT_NOT_THE_UNRULED_SKELETON: Final[str] = "PARENT_NOT_THE_UNRULED_SKELETON"
RULING_COMMIT_TOUCHES_MORE_THAN_THE_RECORD: Final[str] = (
    "RULING_COMMIT_TOUCHES_MORE_THAN_THE_RECORD"
)
RECORD_CHANGED_AFTER_THE_RULING: Final[str] = "RECORD_CHANGED_AFTER_THE_RULING"


def _first_ruled_version_problems(
    *,
    ruled_options: Mapping[str, str | None],
    parent_options: Mapping[str, str | None],
    parent_problems: Sequence[str],
    changed_paths: Iterable[str],
    blob_at_the_ruling_commit: str | None,
    blob_at_head: str | None,
) -> list[str]:
    """Every reason the pinned commit is not the first ruled version of the ruling record, in a
    declared order.

    Pure over its arguments and performing no git access, so a planted input set reaches exactly
    the entry the real item reaches. The ruled-options check is `all`, not `any`: the name of the
    item this serves claims **every** item was ruled at the pinned commit, and this is where that
    claim is made rather than described (IN-04).
    """
    problems: list[str] = []
    expected_items = set(approval_gate.RULING_ITEM_IDS)
    if set(ruled_options) != expected_items or not all(
        label is not None for label in ruled_options.values()
    ):
        problems.append(RULING_COMMIT_NOT_FULLY_RULED)
    if set(parent_options) != expected_items or any(
        label is not None for label in parent_options.values()
    ):
        problems.append(PARENT_CARRIES_A_SELECTION)
    if len(parent_problems) != len(approval_gate.RULING_ITEM_IDS) or not all(
        problem.startswith("RULING_SECTION_NOT_YET_RULED") for problem in parent_problems
    ):
        problems.append(PARENT_NOT_THE_UNRULED_SKELETON)
    if set(changed_paths) != {_RULING_RECORD_PATH}:
        problems.append(RULING_COMMIT_TOUCHES_MORE_THAN_THE_RECORD)
    if blob_at_the_ruling_commit is None or blob_at_head != blob_at_the_ruling_commit:
        problems.append(RECORD_CHANGED_AFTER_THE_RULING)
    return problems


def _measured_first_ruled_version_inputs() -> dict:
    """The five live measurements the first-ruled-version claim rests on, gathered through the
    four-verb reader and the Phase 21 parsers alone.

    Pure measurement: it decides nothing. `approval_gate.ruled_options` is reached through the
    module object at call time, so a rebinding of it is observed by whatever consumes these
    inputs (override 30). The record is read, never written and never re-ruled."""
    ruled_text = _ruling_record_text_at(PROFILE_RULING_RECORD_COMMIT)
    parent = reader.read_commit(PROFILE_RULING_RECORD_COMMIT, repository_root=REPO_ROOT)[
        "parents"
    ][0]
    parent_text = _ruling_record_text_at(parent)
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    return {
        "ruled_options": approval_gate.ruled_options(ruled_text),
        "parent_options": approval_gate.ruled_options(parent_text),
        "parent_problems": ruling_record_problems(parent_text),
        "changed_paths": reader.diff_tree_blobs(
            parent, PROFILE_RULING_RECORD_COMMIT, repository_root=REPO_ROOT
        ),
        "blob_at_the_ruling_commit": blob_at_commit(
            PROFILE_RULING_RECORD_COMMIT, _RULING_RECORD_PATH, repository_root=REPO_ROOT
        ),
        "blob_at_head": blob_at_commit(head, _RULING_RECORD_PATH, repository_root=REPO_ROOT),
    }


def test_the_first_ruled_version_check_fires_on_a_planted_partial_ruling() -> None:
    """IN-04: the real inputs report nothing, and each planted input set reports exactly the one
    problem it plants -- so the empty list above is a measurement and not a vacuity. Every one of
    the five declared problem constants has a leg here that fires it."""
    measured = _measured_first_ruled_version_inputs()
    assert _first_ruled_version_problems(**measured) == []

    partial = {**measured, "ruled_options": {**measured["ruled_options"], "F1": None}}
    assert _first_ruled_version_problems(**partial) == [RULING_COMMIT_NOT_FULLY_RULED]

    selecting_parent = {
        **measured,
        "parent_options": {**measured["parent_options"], "E1": "Approve"},
    }
    assert _first_ruled_version_problems(**selecting_parent) == [PARENT_CARRIES_A_SELECTION]

    reshaped_parent = {
        **measured,
        "parent_problems": [
            *list(measured["parent_problems"])[:-1],
            "SYNTHETIC_PLANTED_PROBLEM: B1",
        ],
    }
    assert _first_ruled_version_problems(**reshaped_parent) == [PARENT_NOT_THE_UNRULED_SKELETON]

    second_path = {
        **measured,
        "changed_paths": [*measured["changed_paths"], "docs/demo1a/SYNTHETIC_PLANTED.json"],
    }
    assert _first_ruled_version_problems(**second_path) == [
        RULING_COMMIT_TOUCHES_MORE_THAN_THE_RECORD
    ]

    later_blob = {**measured, "blob_at_head": "0" * 40}
    assert _first_ruled_version_problems(**later_blob) == [RECORD_CHANGED_AFTER_THE_RULING]


def test_the_first_ruled_version_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """IN-04, override 30: the distinguishing leg between `all(...)` and the `any(...)` this item
    used to carry. With `approval_gate.ruled_options` rebound on the real module to report one
    ruled item and six unruled, the real item's own computation reports the partial-ruling
    problem -- where the old assertion passed, because one label is enough for `any`."""
    assert _first_ruled_version_problems(**_measured_first_ruled_version_inputs()) == []

    def _one_ruled(_text: str) -> dict[str, str | None]:
        first, *rest = approval_gate.RULING_ITEM_IDS
        return {first: "Approve", **dict.fromkeys(rest)}

    monkeypatch.setattr(approval_gate, "ruled_options", _one_ruled, raising=True)
    neutralised = _measured_first_ruled_version_inputs()
    # The old assertion, verbatim in shape: one label is not None, so it still passes.
    assert any(label is not None for label in neutralised["ruled_options"].values())
    problems = _first_ruled_version_problems(**neutralised)
    assert problems, problems
    assert RULING_COMMIT_NOT_FULLY_RULED in problems, problems


# ---------------------------------------------------------------------------------------------
# 23-13 Task 1, WR-04: the fourth stated limit, and the declared home that answers half of it
# ---------------------------------------------------------------------------------------------


# Six shapes a Phase 24-27 artifact could plausibly take, each **measured** against the predicate
# by the planner on 2026-09-19 and re-measured on 2026-09-20, never forecast: none of them is a
# Phase 24-27 path under either enumerated shape, because every `is_demo1a_artifact_path` pattern
# at `demo1a_checkpoint_ancestry.py:80-88` requires the literal `demo1a` and none of these lies
# under a `.planning/phases/2[4-7]-*/` directory. They are examples of the limit, not a
# declaration: declaring one here would assert coverage of a file nobody has written.
_ESCAPING_LATER_PHASE_SHAPES: Final[tuple[str, ...]] = (
    "src/hayes_verify/aa4_result_sink.py",
    "schemas/aa4_assessment_run.schema.json",
    "tests/fixtures/aa4/sample.json",
    "registry/controls.json",
    "src/hayes_verify/evaluator_families/new_family.py",
    "src/hayes_verify/collectors/repository.py",
)


def test_a_later_phase_source_path_outside_both_enumerated_shapes_is_reported_as_a_stated_limit():
    """WR-04, T-23-104: the module docstring's fourth stated limit, made executable.

    Each of the six measured shapes is outside the predicate under the shipped, empty declared
    set, and inside it when the same call is given a declared set holding it. That is the
    predicate half of the remedy, and it is the half this plan can prove.

    It is only half. `pre_profile_ruling_phase_artifact_commits` **composes** the Phase 21
    walker, which filters `finding["paths"]` with its own predicate before the Phase 23 filter
    inside `pre_profile_ruling_phase_artifact_commits` runs, and it drops all six of these
    shapes. A downstream filter can only narrow, never widen. So declaring a path is necessary
    until the walk itself is widened; the module docstring states that, and this item does not
    assert it away.
    """
    assert len(_ESCAPING_LATER_PHASE_SHAPES) == 6
    assert len(set(_ESCAPING_LATER_PHASE_SHAPES)) == 6
    for path in _ESCAPING_LATER_PHASE_SHAPES:
        assert not phase21_ancestry.is_demo1a_artifact_path(path), path
        assert not ancestry.is_phase_twenty_four_to_twenty_seven_path(path), path
    for path in _ESCAPING_LATER_PHASE_SHAPES:
        assert ancestry.is_phase_twenty_four_to_twenty_seven_path(
            path, declared_paths=frozenset({path})
        ), path
    # The two enumerated shapes answer exactly as they did before the third was added.
    assert ancestry.is_phase_twenty_four_to_twenty_seven_path(_PHASE_TWENTY_FOUR_PATH)
    assert ancestry.is_phase_twenty_four_to_twenty_seven_path(_NEW_DEMO1A_PATH)
    assert not ancestry.is_phase_twenty_four_to_twenty_seven_path(
        "src/hayes_verify/demo1a_profile_ancestry.py"
    )


# ---------------------------------------------------------------------------------------------
# 24-01 Task 1, T-23-105 / AR-4, D24-05 guard item 1: the supplementary declared-path walk.
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("shape", _ESCAPING_LATER_PHASE_SHAPES)
def test_the_supplementary_walk_surfaces_a_declared_escaping_shape(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, shape: str
) -> None:
    """T-23-105 / AR-4: each of the six measured escaping shapes is dropped by the composed walk
    alone -- the stated limit, preserved here as a measurement -- and surfaced by the union once
    it is declared. Parametrized over all six members of `_ESCAPING_LATER_PHASE_SHAPES` so every
    measured escaping shape is proven surfaced, not one."""
    repo, commits = _history(tmp_path, before=(shape,), after=())

    composed = phase21_ancestry.pre_ruling_phase_artifact_commits(
        repository_root=repo,
        base_commit=commits["base"],
        ruling_commit=commits["ruling"],
        head_commit=commits["head"],
        pinned_paths=ancestry.PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS,
    )
    assert composed == (), composed

    monkeypatch.setattr(
        ancestry,
        "PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS",
        frozenset({shape}),
        raising=True,
    )
    assert _walk(repo, commits) == ({"commit": commits["before"], "paths": (shape,)},)


def test_the_supplementary_walk_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The union reads `declared_path_artifact_commits` at call time rather than having inlined
    it: with the declared set rebound to surface a pre-ruling escaping-shape commit, the real
    walker reports it; with `declared_path_artifact_commits` itself rebound to report nothing, the
    same union over the same history reports nothing."""
    shape = _ESCAPING_LATER_PHASE_SHAPES[0]
    repo, commits = _history(tmp_path, before=(shape,), after=())
    monkeypatch.setattr(
        ancestry,
        "PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS",
        frozenset({shape}),
        raising=True,
    )
    assert _walk(repo, commits) == ({"commit": commits["before"], "paths": (shape,)},)

    monkeypatch.setattr(
        ancestry, "declared_path_artifact_commits", lambda **_kwargs: (), raising=True
    )
    assert _walk(repo, commits) == ()


def test_the_union_preserves_the_composed_findings(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A pre-ruling commit adding both a Phase 24 planning path (found by the composed half) and
    a declared escaping shape (found only by the supplementary walk): the single finding names
    both paths, sorted, so the union widens without dropping."""
    shape = _ESCAPING_LATER_PHASE_SHAPES[0]
    repo, commits = _history(tmp_path, before=(_PHASE_TWENTY_FOUR_PATH, shape), after=())
    monkeypatch.setattr(
        ancestry,
        "PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS",
        frozenset({shape}),
        raising=True,
    )
    assert _walk(repo, commits) == (
        {"commit": commits["before"], "paths": (_PHASE_TWENTY_FOUR_PATH, shape)},
    )


def test_the_phase_24_to_27_declared_path_set_names_the_phase_24_surface(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """T-23-106's emptiness pin is superseded here, by Phase 24, for the reason D24-05 gives: the
    dedicated guard plan populates the declared set in the same phase that widens the walk, so the
    set is never inert at the moment it first matters. This keeps what still holds from the
    superseded test -- the Phase 20-23 union is still 71, the attribute is still a `frozenset`,
    and the call-time-resolution leg is unchanged -- and drops only the emptiness claim.

    The last block is the leg that proves the constant is live rather than decorative. The
    predicate resolves the module global when it is given no `declared_paths`, so rebinding the
    **constant** alone -- not the function -- changes the answer of the call
    `pre_profile_ruling_phase_artifact_commits` makes, which passes no keyword argument. A
    default argument would have bound at `def` time and this leg would observe nothing.
    """
    assert len(ancestry.PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS) == 71
    assert hasattr(ancestry, "PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS")
    declared = ancestry.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS
    assert isinstance(declared, frozenset), type(declared)
    assert len(declared) == 34
    for path in ancestry.PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS:
        assert path not in declared, path

    planted = _ESCAPING_LATER_PHASE_SHAPES[0]
    assert not ancestry.is_phase_twenty_four_to_twenty_seven_path(planted)
    monkeypatch.setattr(
        ancestry,
        "PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS",
        frozenset({planted}),
        raising=True,
    )
    assert ancestry.is_phase_twenty_four_to_twenty_seven_path(planted)


def test_the_phase_24_declared_paths_carry_no_escaping_shape() -> None:
    """A measurement, not a boast. Because D24-02 keeps every Phase 24 module inside the
    `demo1a_` namespace, this phase creates no path of the six escaping shapes Task 1 planted --
    every one of the thirteen already matches `is_demo1a_artifact_path`, so the supplementary
    walk's value for this phase's own surface is proven by Task 1's planted-shape tests rather
    than by a real Phase 24 path. This does not close the escaping-shape problem for later
    phases: the walk is widened, and Phase 25-27 must still declare their own paths.
    """
    declared = ancestry.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS
    assert len(declared) == 34
    escaping = frozenset(
        path for path in declared if not phase21_ancestry.is_demo1a_artifact_path(path)
    )
    assert escaping == frozenset(), escaping


# ---------------------------------------------------------------------------------------------
# 23-13 Task 2, IN-06: cardinality pins an optimised interpreter cannot strip
# ---------------------------------------------------------------------------------------------


def test_the_path_set_cardinality_pins_survive_optimisation() -> None:
    """IN-06: no `assert` statement remains anywhere in the module, so nothing it relies on at
    import time is stripped by an optimised interpreter.

    Three legs. The module's own source is parsed with `ast` and every node walked: not one
    `Assert`. The three cardinalities the stripped asserts used to claim hold at run time. And
    the same scan over a planted in-memory source carrying a single `assert` reports it, so the
    empty list above is a measurement rather than a vacuity. No file on disk is planted and the
    module on disk is never edited to observe this.
    """
    tree = ast.parse(ANCESTRY_SOURCE.read_text(encoding="utf-8"))
    asserts = [node.lineno for node in ast.walk(tree) if isinstance(node, ast.Assert)]
    assert asserts == [], asserts

    assert len(ancestry.PHASE_TWENTY_TWO_DEMO1A_PATHS) == 4
    assert len(ancestry.PHASE_TWENTY_THREE_DEMO1A_PATHS) == 15
    assert len(ancestry.PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS) == 71
    assert len(ancestry.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS) == 34

    planted_source = "X = frozenset()\nassert len(X) == 0, len(X)\n"
    planted = ast.parse(planted_source)
    planted_asserts = [node.lineno for node in ast.walk(planted) if isinstance(node, ast.Assert)]
    assert planted_asserts == [2], planted_asserts


def test_the_cardinality_pin_fires_on_a_planted_short_set() -> None:
    """IN-06: the helper that replaced the three asserts raises a named error naming the set, the
    measured length and the expected length, and returns quietly for the real sets.

    A `raise` is what an optimised interpreter cannot strip. The error derives from `ValueError`
    and is an import-time invariant, not a caller error. Both directions are planted: a set one
    member short and a set one member too many.
    """
    assert len(ancestry.PHASE_TWENTY_TWO_DEMO1A_PATHS) == 4
    assert issubclass(ancestry.PathSetCardinalityError, ValueError)

    real = (
        ("PHASE_TWENTY_TWO_DEMO1A_PATHS", ancestry.PHASE_TWENTY_TWO_DEMO1A_PATHS, 4),
        ("PHASE_TWENTY_THREE_DEMO1A_PATHS", ancestry.PHASE_TWENTY_THREE_DEMO1A_PATHS, 15),
        (
            "PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS",
            ancestry.PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS,
            71,
        ),
        (
            "PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS",
            ancestry.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS,
            34,
        ),
    )
    for name, paths, expected in real:
        assert ancestry._require_cardinality(name, paths, expected) is None

    short = frozenset(sorted(ancestry.PHASE_TWENTY_TWO_DEMO1A_PATHS)[:3])
    with pytest.raises(ancestry.PathSetCardinalityError) as short_error:
        ancestry._require_cardinality("PHASE_TWENTY_TWO_DEMO1A_PATHS", short, 4)
    assert str(short_error.value) == (
        "PHASE_TWENTY_TWO_DEMO1A_PATHS holds 3 paths, expected 4"
    )

    long = ancestry.PHASE_TWENTY_TWO_DEMO1A_PATHS | frozenset(
        {"src/hayes_verify/demo1a_planted_never_written.py"}
    )
    with pytest.raises(ancestry.PathSetCardinalityError) as long_error:
        ancestry._require_cardinality("PHASE_TWENTY_TWO_DEMO1A_PATHS", long, 4)
    assert str(long_error.value) == (
        "PHASE_TWENTY_TWO_DEMO1A_PATHS holds 5 paths, expected 4"
    )
