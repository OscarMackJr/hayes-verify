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

**Reads git only through the four-verb reader.** This module's one first-party import is the
Phase 21 ancestry module, which reads git through `hayes_verify.demo1a_git_reader` alone. It never
imports `subprocess` and never shells out on its own.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_profile_ancestry.py
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Final

from hayes_verify import demo1a_checkpoint_ancestry as phase21_ancestry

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
assert len(PHASE_TWENTY_TWO_DEMO1A_PATHS) == 4, len(PHASE_TWENTY_TWO_DEMO1A_PATHS)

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
assert len(PHASE_TWENTY_THREE_DEMO1A_PATHS) == 15, len(PHASE_TWENTY_THREE_DEMO1A_PATHS)

PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS: Final[frozenset[str]] = (
    phase21_ancestry.PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS
    | PHASE_TWENTY_TWO_DEMO1A_PATHS
    | PHASE_TWENTY_THREE_DEMO1A_PATHS
)
assert len(PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS) == 71, len(
    PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS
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
)


def is_phase_twenty_four_to_twenty_seven_path(
    path: str, *, pinned_paths: frozenset[str] = PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS
) -> bool:
    """True when `path` is a Phase 24-27 path: a Phase 24-27 planning directory, or a DEMO-1A
    namespace path outside `pinned_paths`."""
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
