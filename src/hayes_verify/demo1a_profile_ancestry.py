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
a path is declared in, the way Phases 20-23 declare theirs. It ships empty, pinned at zero by
`test_the_phase_24_to_27_declared_path_set_ships_empty`, because no Phase 24-27 artifact exists
yet and naming one would assert coverage of a file nobody has written.

**Declaring a path is necessary and not sufficient.** This module does not walk history, it
composes: the Phase 21 walker builds `finding["paths"]` by keeping only the paths
`is_phase_twenty_two_to_twenty_seven_path` accepts (`demo1a_checkpoint_ancestry.py:263-268`),
**before** the filter in `pre_profile_ruling_phase_artifact_commits` below ever runs, and it
drops all six of the shapes above. A downstream filter can only narrow, never widen. So a
declared path of one of those shapes is honoured by the predicate and is still not surfaced by
the composed walk until the walk itself is widened. That widening belongs to Phase 24, the first
phase to create paths of those shapes; nothing here claims the coverage it would give.

**Reads git only through the four-verb reader.** This module's one first-party import is the
Phase 21 ancestry module, which reads git through `hayes_verify.demo1a_git_reader` alone. It never
imports `subprocess` and never shells out on its own.

**The cardinality pins are raises, not asserts (IN-06).** The 4, 15 and 71 pins below go through
`_require_cardinality`, which raises `PathSetCardinalityError`. An `assert` statement is stripped
under an optimised interpreter, and these pins are load-bearing: the Phase 20-23 union is exactly
the set `is_phase_twenty_four_to_twenty_seven_path` subtracts, so a silently short union would
widen the predicate rather than narrow it, and a silently long one would hide a real later-phase
path. `test_the_path_set_cardinality_pins_survive_optimisation` parses this file with `ast` and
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
# shape. It ships **empty**: no Phase 24-27 artifact exists yet, and a speculative entry here
# would assert that a file nobody has written is covered by the walk. Phases 24, 25, 26 and 27
# each add their own measured paths, the way `PHASE_TWENTY_TWO_DEMO1A_PATHS` and
# `PHASE_TWENTY_THREE_DEMO1A_PATHS` above hold theirs. Membership is never evidence that a file
# exists, and -- see the docstring -- is never on its own evidence that the composed walk sees it.
PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS: Final[frozenset[str]] = frozenset()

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


def pre_profile_ruling_phase_artifact_commits(
    *,
    repository_root: Path,
    base_commit: str,
    ruling_commit: str,
    head_commit: str,
) -> tuple[dict, ...]:
    """Every commit reached from `head_commit` back to `base_commit` that is not a descendant of
    `ruling_commit` and whose first-parent diff touches a Phase 24-27 path, as
    `({"commit", "paths"}, ...)` in the Phase 21 walker's order.

    Calls the Phase 21 walker with the widened pinned set, then keeps, in each finding, only the
    paths the Phase 24-27 predicate accepts, looked up on this module at call time; findings left
    empty are dropped. Raises the Phase 21 module's `AncestryPreconditionError` unless the base,
    ruling and head commits are in ancestry order.
    """
    findings = phase21_ancestry.pre_ruling_phase_artifact_commits(
        repository_root=repository_root,
        base_commit=base_commit,
        ruling_commit=ruling_commit,
        head_commit=head_commit,
        pinned_paths=PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS,
    )
    kept: list[dict] = []
    for finding in findings:
        paths = tuple(
            path for path in finding["paths"] if is_phase_twenty_four_to_twenty_seven_path(path)
        )
        if paths:
            kept.append({"commit": finding["commit"], "paths": paths})
    return tuple(kept)
