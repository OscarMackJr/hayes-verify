"""D21-12: "predates the ruling" is a git-ancestry fact, never a timestamp fact.

CONTRACT-05 is the checkpoint's own gate; this module is the check behind ROADMAP Phase 21
success criterion 5 -- no Phase 22+ artifact predates the recorded ruling. A commit is pre-ruling
exactly when the ruling-record commit is **not** its ancestor, decided with
`demo1a_git_reader.is_ancestor` (`merge-base --is-ancestor`) alone. No author date, no committer
date and no wall-clock reading is inspected anywhere in this module: a back-dated commit placed
before the ruling in the commit graph is reported, and a future-dated commit placed after it in
the commit graph is not, because the graph, not the clock, is what decides.

**A Phase 22-27 path is defined concretely, two ways.** (a) Any path whose first three POSIX
segments are `.planning/phases/<dir>` with `<dir>` beginning `22-` through `27-`
(`PHASE_TWENTY_TWO_TO_TWENTY_SEVEN_DIRECTORY_PATTERN`). (b) Any path matching
`DEMO1A_ARTIFACT_PATH_PATTERNS` that is **not** a member of the pinned literal union
`PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS`. The research recommendation "did not exist at the
ruling-record commit" is deliberately not used: a Phase 22 module committed before the ruling
would still exist at the ruling commit's own tree, so a definition keyed to that tree would exempt
exactly the artifact this check exists to catch. The pinned literal set cannot be moved by the
history it judges.

**The base-commit bound, and why it is safe.** `PHASE_TWENTY_ONE_BASE_COMMIT` is Phase 20's own
HEAD. No `.planning/phases/22-*`..`27-*` directory exists there, and the only `demo1a_`-namespace
paths tracked there are Phase 20's 31 (`PHASE_TWENTY_DEMO1A_PATHS`), which
`test_the_phase_twenty_paths_at_the_base_commit_are_the_pinned_measurement` proves against this
repository's own committed objects rather than assuming it. Walking back to that bound, rather
than to the repository's root commit, is therefore safe: nothing on the near side of it can be a
Phase 22-27 artifact by either half of the definition above.

**What this module cannot prove.** Three limits, stated plainly rather than left implicit: (1)
rewritten history -- a force-pushed or rebased commit graph is outside any ancestry check, and
CLAUDE.md's protected-worktree invariant and this milestone's single-branch, no-rewrite discipline
are what keep that a non-issue here, not this module; (2) a pre-ruling edit by later-phase work to
a path that is already a member of the pinned set -- git carries no phase marker on a commit
touching an existing Phase 20/21 path, so such an edit is invisible to a check keyed on path
membership alone; (3) a tracking file such as `ROADMAP.md`, `STATE.md` or `REQUIREMENTS.md`, which
belongs to no single phase and is therefore not a Phase 22-27 path under either half of the
definition above, whatever phase's work touches it.

**Nothing here needs the ruling commit yet.** `pre_ruling_phase_artifact_commits` takes
`ruling_commit` as a caller-supplied parameter; no literal ruling SHA is pinned in this module.
The live check against this repository's own history, once the ruling record is committed, is
21-09's job -- this module and its throwaway-baseline negative controls are what let 21-09 pin it
the moment the ruling lands.

**Reads git only through the existing four-verb reader.** This module imports
`is_ancestor`, `read_commit`, `diff_tree_blobs` and `walk_blobs` from
`hayes_verify.demo1a_git_reader` and calls nothing else. It never imports `subprocess` and never
shells out on its own; `ALLOWED_GIT_VERBS` there stays exactly `{cat-file, rev-parse,
for-each-ref, merge-base}`, unwidened by this module (D20-14, D20-17).

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_checkpoint_ancestry.py
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Final

from hayes_verify.demo1a_git_reader import diff_tree_blobs, is_ancestor, read_commit, walk_blobs

# Phase 20's own HEAD (measured 2026-09-17 with `git ls-files`, pre-registered in `21-06-PLAN.md`).
# No `.planning/phases/22-*`..`27-*` directory exists here, and only Phase 20's 31 `demo1a_`
# namespace paths are tracked here -- both proven live, not assumed, by this module's own tests.
PHASE_TWENTY_ONE_BASE_COMMIT: Final[str] = "6a3ca9bbb5243af17b729bfafe3b8114e0a2cbd2"

# A path's first three POSIX segments name a Phase 22-27 directory. `[^/]+` after the number
# admits any phase-name suffix; the trailing `/` requires at least one path segment beneath it.
PHASE_TWENTY_TWO_TO_TWENTY_SEVEN_DIRECTORY_PATTERN: Final[str] = (
    r"^[.]planning/phases/2[2-7]-[^/]+/"
)
_PHASE_DIRECTORY_RE: Final[re.Pattern[str]] = re.compile(
    PHASE_TWENTY_TWO_TO_TWENTY_SEVEN_DIRECTORY_PATTERN
)

# Every DEMO-1A namespace shape D20-11 and this phase's plans use. Order matches `21-06-PLAN.md`'s
# own listing. The first three are anchored end-to-end; the last four are directory prefixes.
DEMO1A_ARTIFACT_PATH_PATTERNS: Final[tuple[str, ...]] = (
    r"^src/hayes_verify/demo1a_[^/]+[.]py$",
    r"^schemas/demo1a_[^/]+[.]schema[.]json$",
    r"^tests/test_demo1a_[^/]+[.]py$",
    r"^tests/fixtures/demo1a/",
    r"^docs/demo1a/",
    r"^evidence/demo1a_runs/",
    r"^generated/demo1a/",
)
_DEMO1A_ARTIFACT_PATH_RES: Final[tuple[re.Pattern[str], ...]] = tuple(
    re.compile(pattern) for pattern in DEMO1A_ARTIFACT_PATH_PATTERNS
)

# The 31 `demo1a_`-namespace paths Phase 20 committed, measured 2026-09-17 with `git ls-files` at
# `PHASE_TWENTY_ONE_BASE_COMMIT` and pre-registered in `21-06-PLAN.md`'s `<objective>`.
PHASE_TWENTY_DEMO1A_PATHS: Final[frozenset[str]] = frozenset(
    {
        "docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json",
        "docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json",
        "docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md",
        "docs/demo1a/DEMO_1A_POPULATION_GROUPS.json",
        "docs/demo1a/DEMO_1A_RECONCILIATION_NARRATIVE.json",
        "docs/demo1a/judgements/aa4-authority-record-certifications.json",
        "docs/demo1a/judgements/aa4-authority-record-contracts.json",
        "docs/demo1a/judgements/aa4-live-evaluator.json",
        "docs/demo1a/judgements/evaluator-registry-or-family-code.json",
        "docs/demo1a/judgements/evaluator-registry-or-family-registries.json",
        "docs/demo1a/judgements/generated-output.json",
        "docs/demo1a/judgements/onboarding-module.json",
        "docs/demo1a/judgements/onboarding-test-or-schema.json",
        "docs/demo1a/judgements/other.json",
        "docs/demo1a/judgements/script.json",
        "schemas/demo1a_adoption_manifest.schema.json",
        "schemas/demo1a_reconciliation_record.schema.json",
        "src/hayes_verify/demo1a_adoption_manifest.py",
        "src/hayes_verify/demo1a_git_reader.py",
        "src/hayes_verify/demo1a_readonly_proof.py",
        "src/hayes_verify/demo1a_reconciliation.py",
        "tests/test_demo1a_adoption_manifest.py",
        "tests/test_demo1a_capability_figures.py",
        "tests/test_demo1a_demo0_byte_unchanged.py",
        "tests/test_demo1a_git_reader.py",
        "tests/test_demo1a_phase_governance.py",
        "tests/test_demo1a_readonly_proof.py",
        "tests/test_demo1a_reconciliation.py",
        "tests/test_demo1a_reconciliation_markdown.py",
        "tests/test_demo1a_reconciliation_mutation_kills.py",
        "tests/test_demo1a_reconciliation_schema.py",
    }
)
assert len(PHASE_TWENTY_DEMO1A_PATHS) == 31, len(PHASE_TWENTY_DEMO1A_PATHS)

# The 21 paths Phase 21's own plans declare (`21-06-PLAN.md`'s `<objective>`). Some do not yet
# exist on disk at every point in the phase -- this is the phase's own declared final surface, not
# a live measurement -- so membership here is never itself evidence that a file has been written.
PHASE_TWENTY_ONE_DEMO1A_PATHS: Final[frozenset[str]] = frozenset(
    {
        "schemas/demo1a_assessment_package.schema.json",
        "schemas/demo1a_contract_defs.schema.json",
        "schemas/demo1a_supported_control_profile.schema.json",
        "schemas/demo1a_target_contract.schema.json",
        "src/hayes_verify/demo1a_checkpoint_ancestry.py",
        "src/hayes_verify/demo1a_contracts.py",
        "src/hayes_verify/demo1a_profile_consumption_gate.py",
        "tests/fixtures/demo1a/contracts/assessment_package.valid.json",
        "tests/fixtures/demo1a/contracts/supported_control_profile.fixture_approved.json",
        "tests/fixtures/demo1a/contracts/target_contract.valid.json",
        "tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json",
        "tests/test_demo1a_assessment_package_schema.py",
        "tests/test_demo1a_checkpoint_ancestry.py",
        "tests/test_demo1a_checkpoint_record.py",
        "tests/test_demo1a_decision_record.py",
        "tests/test_demo1a_golden_package_sweep_coverage.py",
        "tests/test_demo1a_phase21_governance.py",
        "tests/test_demo1a_profile_consumption_gate.py",
        "tests/test_demo1a_result_rules.py",
        "tests/test_demo1a_supported_control_profile_schema.py",
        "tests/test_demo1a_target_contract_schema.py",
    }
)
assert len(PHASE_TWENTY_ONE_DEMO1A_PATHS) == 21, len(PHASE_TWENTY_ONE_DEMO1A_PATHS)

PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS: Final[frozenset[str]] = (
    PHASE_TWENTY_DEMO1A_PATHS | PHASE_TWENTY_ONE_DEMO1A_PATHS
)
assert len(PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS) == 52, len(
    PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS
)
assert PHASE_TWENTY_DEMO1A_PATHS.isdisjoint(PHASE_TWENTY_ONE_DEMO1A_PATHS), (
    "Phase 20 and Phase 21's pinned path sets must not overlap"
)


class AncestryPreconditionError(ValueError):
    """Raised when the caller-supplied base/ruling/head commits are not in the ancestry order
    `pre_ruling_phase_artifact_commits` requires: base an ancestor of ruling, ruling an ancestor
    of head. Raising here, rather than silently walking the wrong range, is what T-21-53 names."""


def is_demo1a_artifact_path(path: str) -> bool:
    """True when `path` (POSIX, repository-relative) matches any `DEMO1A_ARTIFACT_PATH_PATTERNS`
    entry."""
    return any(pattern.match(path) for pattern in _DEMO1A_ARTIFACT_PATH_RES)


def is_phase_twenty_two_to_twenty_seven_path(
    path: str, *, pinned_paths: frozenset[str] = PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS
) -> bool:
    """True when `path` is a Phase 22-27 path under either half of the concrete definition: a
    Phase 22-27 planning directory, or a DEMO-1A namespace path outside `pinned_paths`."""
    if _PHASE_DIRECTORY_RE.match(path):
        return True
    return is_demo1a_artifact_path(path) and path not in pinned_paths


def demo1a_artifact_paths_at(commit: str, *, repository_root: Path) -> frozenset[str]:
    """Every blob path at `commit` matching `is_demo1a_artifact_path`, read through `walk_blobs`
    alone."""
    blobs = walk_blobs(commit, repository_root=repository_root)
    return frozenset(path for path in blobs if is_demo1a_artifact_path(path))


def pre_ruling_phase_artifact_commits(
    *,
    repository_root: Path,
    base_commit: str,
    ruling_commit: str,
    head_commit: str,
    pinned_paths: frozenset[str] = PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS,
) -> tuple[dict, ...]:
    """Walk from `head_commit` back to `base_commit` through commit parents, reporting every
    commit that is not a descendant of `ruling_commit` and whose first-parent diff touches a
    Phase 22-27 path (`is_phase_twenty_two_to_twenty_seven_path`). No timestamp is read anywhere
    in this function; ancestry, computed by `demo1a_git_reader.is_ancestor`, is the only signal.

    Raises `AncestryPreconditionError` unless `base_commit` is an ancestor of `ruling_commit` and
    `ruling_commit` is an ancestor of `head_commit`.
    """
    if not is_ancestor(base_commit, ruling_commit, repository_root=repository_root):
        raise AncestryPreconditionError(
            f"base commit {base_commit!r} is not an ancestor of the ruling commit "
            f"{ruling_commit!r}"
        )
    if not is_ancestor(ruling_commit, head_commit, repository_root=repository_root):
        raise AncestryPreconditionError(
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
            # At or before the base bound: stop descending, nothing further back can be a Phase
            # 22-27 path under either half of the definition above.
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

        phase_paths = tuple(
            sorted(
                path
                for path in changed_paths
                if is_phase_twenty_two_to_twenty_seven_path(path, pinned_paths=pinned_paths)
            )
        )
        if phase_paths:
            findings[commit] = {"commit": commit, "paths": phase_paths}

        stack.extend(parents)

    return tuple(findings[commit] for commit in sorted(findings))
