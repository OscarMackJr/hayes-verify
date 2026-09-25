"""D23-18 (b): no Phase 24-27 artifact predates the supported-control profile ruling.

ROADMAP Phase 23 criterion 2 asks for a check that only a developer-approved profile can be
consumed by Phase 24 onward. Half of that check is the standing consumer sweep in
`tests/test_demo1a_profile_boundaries.py`; this module is the other half: every commit that
touches a Phase 24-27 path must descend from the commit that records the developer's profile
ruling. A commit is pre-ruling exactly when the ruling commit is **not** its ancestor.

**Why composition, not a new walker.** The Phase 21 walker,
`demo1a_checkpoint_ancestry.pre_ruling_phase_artifact_commits`, already takes a caller-supplied
`ruling_commit` and `pinned_paths`. Its path predicate (a
`.planning/phases/2[2-7]-*/` directory, or a `demo1a_` path outside `pinned_paths`) is a superset
of the Phase 24-27 predicate below once `pinned_paths` carries the Phase 22 and 23 paths. Calling
it with `PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS` and keeping, in each finding, only the
paths `is_phase_twenty_four_to_twenty_seven_path` accepts (dropping findings left empty) gives
exactly the Phase 24-27 answer. The Phase 21 module is not edited.

**No timestamps.** The property is inherited from the Phase 21 walker: ancestry, decided by
`demo1a_git_reader.is_ancestor` (`merge-base --is-ancestor`), is the only signal. No author date,
committer date or wall-clock reading is inspected here or there.

**A Phase 24-27 path is defined concretely, two ways.** (a) A path under a `.planning/phases/`
directory beginning `24-` through `27-` (`PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DIRECTORY_PATTERN`).
(b) A `demo1a_` namespace path (the Phase 21 module's `is_demo1a_artifact_path`) that is not a
member of the pinned literal union `PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS`. The Phase 22
set is the four paths measured at HEAD; the Phase 23 set is the fifteen paths this phase's plans
declare, some of which do not exist until a later plan writes them.

**Nothing here pins a ruling commit.** No ruling exists yet; plan 23-08 pins the ruling commit
once the orchestrator has committed the record, and runs the live walk. The Phase 21 walker's
three stated limits (rewritten history, a pre-ruling edit to an already-pinned path, and tracking
files that belong to no single phase) apply here unchanged.

**A fourth limit, this module's own (WR-04).** Every one of the seven `is_demo1a_artifact_path`
patterns requires the literal `demo1a`. So a Phase 24-27 **source** artifact named without that
prefix, whose commit does not also touch the phase's planning directory, falls outside both
enumerated shapes and is not seen. Six such shapes were measured against this predicate rather
than imagined: `src/hayes_verify/aa4_result_sink.py`,
`schemas/aa4_assessment_run.schema.json`, `tests/fixtures/aa4/sample.json`,
`registry/controls.json`, `src/hayes_verify/evaluator_families/new_family.py` and
`src/hayes_verify/collectors/repository.py`. Each is outside the predicate today, and each is
inside it once it is passed in a declared set. `tests/test_demo1a_profile_ancestry.py` pins both
halves in
`test_a_later_phase_source_path_outside_both_enumerated_shapes_is_reported_as_a_stated_limit`.

`PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` is the third accepted shape and the home such
a path is declared in, the way Phases 20-23 declare theirs. It shipped empty through 23-13,
pinned at zero by the since-superseded `test_the_phase_24_to_27_declared_path_set_ships_empty`,
because no Phase 24-27 artifact existed yet and naming one would have asserted coverage of a file
nobody had written. Phase 24 populates it with its own thirteen declared paths in the same plan
that widens the walk (D24-05 guard item 1); see
`test_the_phase_24_to_27_declared_path_set_names_the_phase_24_surface`, the test that supersedes
it.

**Declaring a path was necessary and not sufficient -- until Phase 24 widened the walk.** Before
Phase 24, this module did not walk history, it composed: the Phase 21 walker builds
`finding["paths"]` by keeping only the paths `is_phase_twenty_two_to_twenty_seven_path` accepts
(`demo1a_checkpoint_ancestry.py:263-268`), **before** the filter in
`pre_profile_ruling_phase_artifact_commits` below ever runs, and it drops all six of the shapes
above. A downstream filter can only narrow, never widen. So a declared path of one of those
shapes was honoured by the predicate and still not surfaced by the composed walk, until the walk
itself was widened.

**Phase 24 closed this (T-23-105 / AR-4, D24-05 guard item 1).**
`declared_path_artifact_commits` performs its own supplementary first-parent walk over
`PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`, using `read_commit`, `diff_tree_blobs`,
`walk_blobs` and `is_ancestor` imported directly from `demo1a_git_reader` -- the same four-verb
reader, called the same way `demo1a_checkpoint_ancestry.pre_ruling_phase_artifact_commits`
already does. `pre_profile_ruling_phase_artifact_commits` unions its findings with the composed
walk's, so all six measured escaping shapes are now surfaced once declared -- proven by
`tests/test_demo1a_profile_ancestry.py`'s
`test_the_supplementary_walk_surfaces_a_declared_escaping_shape`.
`demo1a_checkpoint_ancestry.py` is not called by the new function and is not edited by this
widening, under override 28.

**Reads git only through the four-verb reader.** This module's first-party imports are the
Phase 21 ancestry module and, since Phase 24, `hayes_verify.demo1a_git_reader` directly for the
four verbs `declared_path_artifact_commits` needs. It never imports `subprocess` and never shells
out on its own.

**The cardinality pins are raises, not asserts (IN-06).** The 4, 15, 71 and 34 pins below go
through `_require_cardinality`, which raises `PathSetCardinalityError`. An `assert` statement is
stripped under an optimised interpreter, and these pins are load-bearing: the Phase 20-23 union
is exactly the set `is_phase_twenty_four_to_twenty_seven_path` subtracts, so a silently short
union would widen the predicate rather than narrow it, and a silently long one would hide a real
later-phase path. `test_the_path_set_cardinality_pins_survive_optimisation` parses this file with
`ast` and
proves no `assert` statement remains anywhere in it;
`test_the_cardinality_pin_fires_on_a_planted_short_set` proves the helper fires in both
directions. `demo1a_checkpoint_ancestry.py` still carries the inherited assert pattern at three
places: that is recorded here as a scope fact, never as a judgement about that file's safety --
it is closed for the whole of Phase 23 by override 28, and its precedent is not followed into an
edit.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_profile_ancestry.py
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Final

from hayes_verify import demo1a_checkpoint_ancestry as phase21_ancestry
from hayes_verify.demo1a_git_reader import diff_tree_blobs, is_ancestor, read_commit, walk_blobs


class PathSetCardinalityError(ValueError):
    """A declared path set whose size does not match its pin: an import-time invariant that does
    not hold, never a caller error."""


def _require_cardinality(name: str, paths: frozenset[str], expected: int) -> None:
    """Raise `PathSetCardinalityError` unless `paths` holds exactly `expected` members.

    A raise rather than an `assert`, because an assert statement is stripped under an optimised
    interpreter and these pins are load-bearing for the predicate's soundness (IN-06). The
    message names the set, the measured length and the expected length, so a failure at import
    says which pin broke and by how much.
    """
    if len(paths) != expected:
        raise PathSetCardinalityError(f"{name} holds {len(paths)} paths, expected {expected}")


# A path's first three POSIX segments name a Phase 24-27 directory.
PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DIRECTORY_PATTERN: Final[str] = (
    r"^[.]planning/phases/2[4-7]-[^/]+/"
)
_PHASE_DIRECTORY_RE: Final[re.Pattern[str]] = re.compile(
    PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DIRECTORY_PATTERN
)

# The four `demo1a_` namespace paths Phase 22 committed (planner measurement 2026-09-19,
# re-measured at HEAD 2abee8478d by 23-06's executor).
PHASE_TWENTY_TWO_DEMO1A_PATHS: Final[frozenset[str]] = frozenset(
    {
        "src/hayes_verify/demo1a_applicability_resolution.py",
        "tests/test_demo1a_applicability_resolution.py",
        "tests/test_demo1a_applicability_working_tree.py",
        "tests/test_demo1a_phase22_governance.py",
    }
)
_require_cardinality("PHASE_TWENTY_TWO_DEMO1A_PATHS", PHASE_TWENTY_TWO_DEMO1A_PATHS, 4)

# The fifteen paths Phase 23's own plans declare: three modules, seven test files and the five
# `docs/demo1a/` records of override 32. Membership is never evidence that a file exists; the
# approved profile is written only on 23-08's approved branch.
PHASE_TWENTY_THREE_DEMO1A_PATHS: Final[frozenset[str]] = frozenset(
    {
        "src/hayes_verify/demo1a_profile_conditions.py",
        "src/hayes_verify/demo1a_profile_approval_gate.py",
        "src/hayes_verify/demo1a_profile_ancestry.py",
        "tests/test_demo1a_phase23_governance.py",
        "tests/test_demo1a_profile_conditions.py",
        "tests/test_demo1a_profile_boundaries.py",
        "tests/test_demo1a_profile_records.py",
        "tests/test_demo1a_profile_approval_gate.py",
        "tests/test_demo1a_profile_ancestry.py",
        "tests/test_demo1a_profile_checkpoint_record.py",
        "docs/demo1a/DEMO_1A_PROFILE_CONDITION_MAP.json",
        "docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json",
        "docs/demo1a/DEMO_1A_PROFILE_DEMO0_CROSSCHECK.md",
        "docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md",
        "docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json",
    }
)
_require_cardinality("PHASE_TWENTY_THREE_DEMO1A_PATHS", PHASE_TWENTY_THREE_DEMO1A_PATHS, 15)

PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS: Final[frozenset[str]] = (
    phase21_ancestry.PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS
    | PHASE_TWENTY_TWO_DEMO1A_PATHS
    | PHASE_TWENTY_THREE_DEMO1A_PATHS
)
_require_cardinality(
    "PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS",
    PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS,
    71,
)

# The home a later phase declares its own artifact paths in, and the predicate's third accepted
# shape. Populated here with the thirteen paths Phase 24's own plan set creates (D24-05 guard item
# 1, second half; supersedes T-23-106's emptiness pin -- see
# test_the_phase_24_to_27_declared_path_set_names_the_phase_24_surface). Three things this
# comment says, and no more than it can support: (1) membership here is the phase's own declared
# surface and is never evidence that a file exists -- some of the thirteen do not exist until a
# later Phase 24 plan writes them, the same discipline `PHASE_TWENTY_TWO_DEMO1A_PATHS` and
# `PHASE_TWENTY_THREE_DEMO1A_PATHS` above state; (2) the set is no longer inert the moment it
# matters, because `declared_path_artifact_commits` above (this same plan) walks it directly,
# rather than relying on the Phase 21 composed walk's filter alone; (3) none of the thirteen
# carries a banned discovery token under D24-01 (24-CONTEXT.md names the closed set; it is
# deliberately not quoted verbatim here -- quoting it as literal text in a tracked
# `src/hayes_verify/*.py` file is itself a grep-discoverable match against
# `demo0_component_discovery`'s own search commands, measured and fixed in this same task).
# Phases 25, 26 and 27 each add their own measured paths here in turn. Plan 25-01 added the two
# collectors-plan paths below (EVALUATE-01): the module and its own test file. Plan 25-02 added the
# two evaluators-plan paths (EVALUATE-02/03): the module and its own test file. Plan 25-03 added
# the composed end-to-end test file below. Plan 26-02 added the two writer-plan paths (PACKAGE-01):
# the module and its own test file. Plan 26-03 added the two entry-point-plan paths (ENTRY-01):
# the module and its own test file. Plan 26-05 added the three golden `package.json` fixtures and
# the phase's own governance test file (PACKAGE-02). Plan 27-03 declared Phase 27's eight new paths
# outside its planning directory, before any exists.
PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS: Final[frozenset[str]] = frozenset(
    {
        "src/hayes_verify/demo1a_target_resolution.py",
        "src/hayes_verify/demo1a_repository_evidence_provider.py",
        "src/hayes_verify/demo1a_platform_evidence_provider.py",
        "src/hayes_verify/demo1a_evidence_acquisition.py",
        "tests/test_demo1a_target_resolution.py",
        "tests/test_demo1a_target_allowlist_pins.py",
        "tests/test_demo1a_repository_evidence_provider.py",
        "tests/test_demo1a_platform_evidence_provider.py",
        "tests/test_demo1a_evidence_acquisition.py",
        "tests/test_demo1a_phase24_governance.py",
        "tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json",
        "tests/fixtures/demo1a/platform/platform_response_ems_ctrl_022.json",
        "tests/fixtures/demo1a/platform/platform_response_ems_ctrl_042.json",
        "src/hayes_verify/demo1a_control_collectors.py",
        "tests/test_demo1a_control_collectors.py",
        "src/hayes_verify/demo1a_control_evaluators.py",
        "tests/test_demo1a_control_evaluators.py",
        "tests/test_demo1a_control_results_end_to_end.py",
        "src/hayes_verify/demo1a_assessment_package_writer.py",
        "tests/test_demo1a_assessment_package_writer.py",
        "src/hayes_verify/demo1a_run_entrypoint.py",
        "tests/test_demo1a_run_entrypoint.py",
        "tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json",
        "tests/fixtures/demo1a/golden/phase26-substituted-repository-run/package.json",
        "tests/fixtures/demo1a/golden/phase26-target-not-registered-refusal/package.json",
        "tests/test_demo1a_phase26_governance.py",
        "docs/demo1a/DEMO_1A_RECONCILIATION_SUPERSESSION.json",
        "tests/test_demo1a_phase27_governance.py",
        "tests/test_demo1a_certification_replay.py",
        "tests/test_demo1a_certification.py",
        "docs/demo1a/DEMO_1A_CERTIFICATION.json",
        "docs/demo1a/DEMO_1A_CERTIFICATION.md",
        "docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json",
        "tests/test_demo1a_certification_gate_record.py",
    }
)
_require_cardinality(
    "PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS",
    PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS,
    34,
)

# Every declared capability control paired with the named test that enforces it
# (CLAUDE.md § Threat models; the `demo1a_git_reader.CAPABILITY_CONTROL_GATES` precedent).
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    (
        "pre_profile_ruling_phase_artifact_commits",
        "test_the_phase_24_to_27_predicate_is_load_bearing",
    ),
    (
        "PHASE_TWENTY_THREE_DEMO1A_PATHS",
        (
            "test_the_declared_phase_twenty_two_and_twenty_three_paths_cover"
            "_the_new_demo1a_paths_at_head"
        ),
    ),
    (
        "PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS",
        (
            "test_a_later_phase_source_path_outside_both_enumerated"
            "_shapes_is_reported_as_a_stated_limit"
        ),
    ),
    (
        "declared_path_artifact_commits",
        "test_the_supplementary_walk_surfaces_a_declared_escaping_shape",
    ),
)


def is_phase_twenty_four_to_twenty_seven_path(
    path: str,
    *,
    pinned_paths: frozenset[str] = PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS,
    declared_paths: frozenset[str] | None = None,
) -> bool:
    """True when `path` is a Phase 24-27 path, three ways: a member of the later phases' declared
    path set, a Phase 24-27 planning directory, or a DEMO-1A namespace path outside
    `pinned_paths`.

    `declared_paths` defaults to `None` and is resolved from
    `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` **at call time**, never through a default
    argument: a default binds at `def` time, so a test that rebound the module constant would
    never be observed here and the constant's leg would prove nothing (the reason plan 23-09
    Task 1 gives for the ruling-record commit pin). `pinned_paths` above carries exactly the
    default shape this must not copy; it is left as it is, outside this plan's scope, and its own
    leg rebinds this function rather than that constant.

    `pre_profile_ruling_phase_artifact_commits` below calls this predicate with **no** keyword
    arguments, so the module globals are what the composed walk reads. That walk cannot surface a
    path the Phase 21 walker has already dropped, which is why declaring a path is necessary and
    not sufficient -- see the module docstring.
    """
    if declared_paths is None:
        declared_paths = PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS
    if path in declared_paths:
        return True
    if _PHASE_DIRECTORY_RE.match(path):
        return True
    return phase21_ancestry.is_demo1a_artifact_path(path) and path not in pinned_paths


def declared_path_artifact_commits(
    *,
    repository_root: Path,
    base_commit: str,
    ruling_commit: str,
    head_commit: str,
    declared_paths: frozenset[str] | None = None,
) -> tuple[dict, ...]:
    """Every commit reached from `head_commit` back to `base_commit` that is not a descendant of
    `ruling_commit` and whose first-parent diff touches a member of the declared Phase 24-27 path
    set, as `({"commit", "paths"}, ...)`, ordered by commit SHA.

    Performs its own first-parent walk rather than composing the Phase 21 walker -- a downstream
    filter can only narrow, never widen (see the module docstring's "Declaring a path was
    necessary and not sufficient" paragraph). Mirrors
    `demo1a_checkpoint_ancestry.pre_ruling_phase_artifact_commits`'s control flow exactly: the same
    two `AncestryPreconditionError` preconditions, a parent stack seeded with `head_commit`, a
    `visited` set, an `at_or_before_base` stop using `is_ancestor`, post-ruling commits walked
    through without being diffed, `diff_tree_blobs(parents[0], commit, ...)` for a commit with a
    first parent and `walk_blobs(commit, ...)` for a root commit. The only difference is the path
    predicate: a changed path is kept if and only if it is a member of `declared_paths`.

    `declared_paths` defaults to `None` and is resolved from the module global
    `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` **at call time**, never through a default
    argument -- the same reason `is_phase_twenty_four_to_twenty_seven_path` states above: a
    default binds at `def` time, so a test's `monkeypatch.setattr` rebinding of the module
    constant would never be observed here.

    Reads git only through `read_commit`, `diff_tree_blobs`, `walk_blobs` and `is_ancestor`,
    imported directly from `hayes_verify.demo1a_git_reader` -- this module's only sanctioned
    subprocess reader. `demo1a_checkpoint_ancestry.py` is neither called nor edited by this
    function, under override 28.

    Raises `demo1a_checkpoint_ancestry.AncestryPreconditionError` unless `base_commit` is an
    ancestor of `ruling_commit` and `ruling_commit` is an ancestor of `head_commit`.
    """
    if declared_paths is None:
        declared_paths = PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS

    if not is_ancestor(base_commit, ruling_commit, repository_root=repository_root):
        raise phase21_ancestry.AncestryPreconditionError(
            f"base commit {base_commit!r} is not an ancestor of the ruling commit "
            f"{ruling_commit!r}"
        )
    if not is_ancestor(ruling_commit, head_commit, repository_root=repository_root):
        raise phase21_ancestry.AncestryPreconditionError(
            f"ruling commit {ruling_commit!r} is not an ancestor of the head commit "
            f"{head_commit!r}"
        )

    findings: dict[str, dict] = {}
    visited: set[str] = set()
    stack: list[str] = [head_commit]
    while stack:
        commit = stack.pop()
        if commit in visited:
            continue
        visited.add(commit)

        at_or_before_base = commit == base_commit or is_ancestor(
            commit, base_commit, repository_root=repository_root
        )
        if at_or_before_base:
            # At or before the base bound: stop descending.
            continue

        record = read_commit(commit, repository_root=repository_root)
        parents = record["parents"]

        if is_ancestor(ruling_commit, commit, repository_root=repository_root):
            # Post-ruling (or the ruling commit itself): never diffed, but still walked through so
            # a pre-ruling commit reachable only via a post-ruling merge is still found.
            stack.extend(parents)
            continue

        if parents:
            changed_paths = frozenset(
                diff_tree_blobs(parents[0], commit, repository_root=repository_root)
            )
        else:
            # A root commit has no first parent to diff against; every path it carries is "added".
            changed_paths = frozenset(walk_blobs(commit, repository_root=repository_root))

        declared_changed = tuple(
            sorted(path for path in changed_paths if path in declared_paths)
        )
        if declared_changed:
            findings[commit] = {"commit": commit, "paths": declared_changed}

        stack.extend(parents)

    return tuple(findings[commit] for commit in sorted(findings))


def pre_profile_ruling_phase_artifact_commits(
    *,
    repository_root: Path,
    base_commit: str,
    ruling_commit: str,
    head_commit: str,
) -> tuple[dict, ...]:
    """Every commit reached from `head_commit` back to `base_commit` that is not a descendant of
    `ruling_commit` and whose first-parent diff touches a Phase 24-27 path, as
    `({"commit", "paths"}, ...)`, ordered by commit SHA.

    Unions two walks. The first is the Phase 21 walker with the widened pinned set, keeping, in
    each finding, only the paths the Phase 24-27 predicate accepts, looked up on this module at
    call time; findings left empty are dropped -- this half alone cannot surface a path of one of
    the six escaping shapes the module docstring names, because the Phase 21 walker's own path
    predicate drops them before this filter ever runs. The second is
    `declared_path_artifact_commits`, called with the same three commits and no `declared_paths`
    keyword, so the module global is what it reads; this half closes exactly that gap (T-23-105 /
    AR-4, D24-05 guard item 1). For each commit present in either result, the reported `paths`
    tuple is the sorted union of both sides' paths.

    Raises the Phase 21 module's `AncestryPreconditionError` unless the base, ruling and head
    commits are in ancestry order -- raised by whichever half's precondition check runs first.
    """
    composed_findings = phase21_ancestry.pre_ruling_phase_artifact_commits(
        repository_root=repository_root,
        base_commit=base_commit,
        ruling_commit=ruling_commit,
        head_commit=head_commit,
        pinned_paths=PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS,
    )
    declared_findings = declared_path_artifact_commits(
        repository_root=repository_root,
        base_commit=base_commit,
        ruling_commit=ruling_commit,
        head_commit=head_commit,
    )

    merged: dict[str, set[str]] = {}
    for finding in composed_findings:
        paths = {
            path for path in finding["paths"] if is_phase_twenty_four_to_twenty_seven_path(path)
        }
        if paths:
            merged.setdefault(finding["commit"], set()).update(paths)
    for finding in declared_findings:
        merged.setdefault(finding["commit"], set()).update(finding["paths"])

    return tuple(
        {"commit": commit, "paths": tuple(sorted(merged[commit]))} for commit in sorted(merged)
    )
