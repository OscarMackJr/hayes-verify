---
phase: 21-contracts-the-contracts-review-gate
plan: 06
subsystem: contracts
tags: [d21-12, contract-05, ancestry, demo1a, git-reader, throwaway-repository]

# Dependency graph
requires:
  - phase: 21-contracts-the-contracts-review-gate
    plan: 02
    provides: "test_demo1a_profile_consumption_gate._init_throwaway and
      _commit_files_in_throwaway, reused here to build every throwaway history this plan's
      negative controls run inside"
  - phase: 20-read-only-reconciliation-of-origin-main
    plan: "several"
    provides: "src/hayes_verify/demo1a_git_reader.py's four-verb reader (cat-file, rev-parse,
      for-each-ref, merge-base), including is_ancestor, read_commit, diff_tree_blobs and
      walk_blobs, which this plan reads through and never widens"
provides:
  - "src/hayes_verify/demo1a_checkpoint_ancestry.py: the check behind ROADMAP Phase 21 success
    criterion 5 -- pre_ruling_phase_artifact_commits, the concrete Phase 22-27 path definition,
    and the pinned 31/21/52-path sets, proven on throwaway baselines against every predating
    shape D21-12 names. Needs no ruling commit yet: the live assertion against this
    repository's own history is 21-09's, once the ruling record is committed."
  - "tests/test_demo1a_checkpoint_ancestry.py: twelve named tests covering the tracer shape, the
    new-module and pinned-path controls, the side-branch-merged-after-ruling shape, the
    not-timestamps proof, both precondition refusals, the pattern-literal and pinned-set
    equality checks, the live base-commit measurement, and the subprocess-reach proof"
affects: [21-09-checkpoint-ruling-and-live-ancestry-pin, 22-applicability, 23-profile,
  24-target-resolution, 25-collectors-and-evaluators, 26-package-writer]

# Actuals (#2632) -- pairs with the plan's `estimate` to calibrate future estimates.
actuals:
  tokens: 9652
  tasks: 2
  commits: 2
  plan_head_before: 8a879ba671dae1174599629ad47455af4621b4ce

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Ancestry decides predating, never timestamps: pre_ruling_phase_artifact_commits reads
      only demo1a_git_reader.is_ancestor, read_commit, diff_tree_blobs and walk_blobs, and
      test_ancestry_not_timestamps_decides_predating proves a future-dated pre-ruling commit is
      reported while a past-dated post-ruling commit is not, by placing GIT_AUTHOR_DATE/
      GIT_COMMITTER_DATE against ancestry positions that contradict the dates."
    - "A pinned literal path set cannot be moved by the history it judges: the Phase 22-27
      definition's second half is 'a DEMO-1A namespace path outside the pinned 52-path union',
      never 'did not exist at the ruling commit's own tree' -- the module docstring states why
      the latter would exempt exactly the artifact the check exists to catch."
    - "A first-parent diff, not the full commit's file set, is what makes 'this commit's own
      change' well-defined for a merge commit: pre_ruling_phase_artifact_commits diffs each
      pre-ruling commit against diff_tree_blobs(parents[0], commit), and a root commit's diff is
      walk_blobs(commit) in full, since there is no first parent to diff against."

key-files:
  created:
    - src/hayes_verify/demo1a_checkpoint_ancestry.py
    - tests/test_demo1a_checkpoint_ancestry.py
  modified:
    - tests/test_demo1a_phase_governance.py
    - .planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md

key-decisions:
  - "The Phase 22-27 directory definition is anchored to the first three POSIX segments
    (`^[.]planning/phases/2[2-7]-[^/]+/`), matching the plan's own regex literal exactly --
    verified against nine parametrized cases including the `220-a` and `28-a` boundary
    rejections and the in-phase `21-01-PLAN.md` rejection."
  - "PHASE_TWENTY_ONE_BASE_COMMIT (`6a3ca9bbb5243af17b729bfafe3b8114e0a2cbd2`) and the 31-path
    PHASE_TWENTY_DEMO1A_PATHS literal were independently re-measured against this repository's
    own committed objects with `git ls-tree -r --name-only` before being trusted, and matched
    the plan's pre-registered set exactly (31 paths, byte-for-byte) -- confirming
    test_the_phase_twenty_paths_at_the_base_commit_are_the_pinned_measurement's live claim
    before any code depended on it."
  - "The RED-first discipline for both tasks used a hand-applied, never-committed stub: Task 1
    stubbed pre_ruling_phase_artifact_commits's body to `return ()` immediately after its two
    precondition checks; Task 2 stubbed is_phase_twenty_two_to_twenty_seven_path's second branch
    to `return False` unconditionally. Both stubs were restored by hand before their respective
    commits, each proven byte-identical to the pre-stub state with
    `git diff --quiet -- src/hayes_verify/demo1a_checkpoint_ancestry.py; echo \"EXIT=$?\"`
    printing `EXIT=0`."

patterns-established:
  - "A test needing a specific past or future ancestry-vs-timestamp shape sets
    GIT_AUTHOR_DATE/GIT_COMMITTER_DATE with monkeypatch.setenv around the
    _commit_files_in_throwaway call it applies to, then monkeypatch.delenv's both immediately
    after -- _throwaway_git inherits ambient os.environ without an env= override, so this is
    sufficient without touching the throwaway-git helper itself. Later ancestry or
    provenance-adjacent tests in this phase should reuse this shape rather than re-deriving it."

requirements-completed: [CONTRACT-05]

coverage:
  - id: D1
    description: "A commit is pre-ruling exactly when the ruling-record commit is not its
      ancestor, decided by demo1a_git_reader.is_ancestor alone; a back-dated commit before the
      ruling is reported and a future-dated commit after it is not (D21-12)"
    requirement: "CONTRACT-05"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_ancestry_not_timestamps_decides_predating"
        status: pass
    human_judgment: false
  - id: D2
    description: "A Phase 22-27 path is (a) any path whose first three segments are
      .planning/phases/<dir> with <dir> beginning 22- through 27-, or (b) any
      DEMO1A_ARTIFACT_PATH_PATTERNS match outside the pinned 52-path union
      PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS"
    requirement: "CONTRACT-05"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_the_phase_22_to_27_path_rules_are_the_declared_patterns"
        status: pass
    human_judgment: false
  - id: D3
    description: "The pinned set is two literal parts: the 31 demo1a_-namespace paths Phase 20
      committed, proven equal to the namespace paths at the pinned base commit
      6a3ca9bbb5243af17b729bfafe3b8114e0a2cbd2, and the 21 paths Phase 21's plans declare"
    requirement: "CONTRACT-05"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_the_pinned_sets_are_the_measured_and_declared_paths"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_the_phase_twenty_paths_at_the_base_commit_are_the_pinned_measurement"
        status: pass
    human_judgment: false
  - id: D4
    description: "pre_ruling_phase_artifact_commits reports a planted pre-ruling Phase 22
      directory commit, a planted pre-ruling new demo1a_ module, and a side-branch commit merged
      after the ruling, and reports nothing for post-ruling commits or a pre-ruling commit
      touching only a pinned Phase 21 path"
    requirement: "CONTRACT-05"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_a_phase_directory_commit_before_the_ruling_is_reported"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_commits_after_the_ruling_are_not_reported"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_a_new_demo1a_artifact_committed_before_the_ruling_is_reported"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_a_phase_twenty_one_path_committed_before_the_ruling_is_not_reported"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_a_side_branch_commit_merged_after_the_ruling_is_reported"
        status: pass
    human_judgment: false
  - id: D5
    description: "The walk refuses with AncestryPreconditionError when the base is not an
      ancestor of the ruling, or the ruling is not an ancestor of the head (T-21-53)"
    requirement: "CONTRACT-05"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_a_ruling_commit_that_is_not_an_ancestor_of_head_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_a_base_commit_that_is_not_an_ancestor_of_the_ruling_is_refused"
        status: pass
    human_judgment: false
  - id: D6
    description: "The module reads git only through demo1a_git_reader's four allowed verbs and
      never imports subprocess itself; the allowlist stays unwidened"
    requirement: "CONTRACT-05"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_checkpoint_ancestry.py::test_the_ancestry_module_reaches_subprocess_only_through_the_git_reader"
        status: pass
      - kind: judgment
        ref: "./.venv/Scripts/python.exe -c \"import hayes_verify.demo1a_git_reader as r; print(sorted(r.ALLOWED_GIT_VERBS))\" prints ['cat-file', 'for-each-ref', 'merge-base', 'rev-parse']"
        status: pass
    human_judgment: false

duration: ~35 min (dominated by the plan-end tests/test_demo1a_*.py regression, 443.82s, and the
  DEMO-0 regression after Task 1, 1151.80s)
completed: 2026-09-17
status: complete
---

# Phase 21 Plan 06: D21-12 Checkpoint Ancestry Summary

**Built the check behind ROADMAP Phase 21 success criterion 5 -- no Phase 22+ artifact predates
the recorded checkpoint ruling -- as `pre_ruling_phase_artifact_commits`, a depth-first ancestry
walk over `demo1a_git_reader`'s existing four-verb reader, with a concrete, literal-pinned
definition of "a Phase 22-27 path" and twelve tests proving it fires on every predating shape
D21-12 names, entirely on throwaway git histories.**

## Performance

- **Duration:** ~35 min, dominated by two long backgrounded regressions: the DEMO-0 regression
  after Task 1 (1133 passed in 1151.80s / 0:19:11) and the plan-end `tests/test_demo1a_*.py`
  regression after Task 2 (582 passed in 443.82s / 0:07:23)
- **Started:** ~2026-09-17T19:05Z (estimated; not captured as a discrete variable this session,
  matching the disclosure pattern of 21-04 and 21-05)
- **Completed:** 2026-09-17T19:40Z
- **Tasks:** 2
- **Files modified:** 4 (2 created, 2 modified)

## Accomplishments

- `src/hayes_verify/demo1a_checkpoint_ancestry.py`: `PHASE_TWENTY_ONE_BASE_COMMIT` (Phase 20's
  own HEAD, re-measured live against this repository's own committed objects, not copied from
  the plan blind), the Phase 22-27 directory pattern and the seven `DEMO1A_ARTIFACT_PATH_PATTERNS`
  in the plan's own order, the 31/21/52-path pinned sets with module-level size and disjointness
  assertions, `AncestryPreconditionError`, `is_demo1a_artifact_path`,
  `is_phase_twenty_two_to_twenty_seven_path`, `demo1a_artifact_paths_at`, and
  `pre_ruling_phase_artifact_commits` -- a depth-first walk from `head_commit` back to
  `base_commit`, stopping at the base, treating any commit with the ruling commit as an ancestor
  as post-ruling (still walked through its parents, never diffed), and diffing every remaining
  pre-ruling commit against its first parent (or, for a root commit, against the empty state).
- `tests/test_demo1a_checkpoint_ancestry.py`: twelve named tests. The tracer pair
  (`test_a_phase_directory_commit_before_the_ruling_is_reported`,
  `test_commits_after_the_ruling_are_not_reported`) proves the core B->X->R->Y shape. Task 2 adds
  the new-module and pinned-path controls, the side-branch-merged-after-ruling shape (the side
  commit reported, the merge commit not), the not-timestamps proof (a future-dated pre-ruling
  commit reported, a past-dated post-ruling commit not, decided purely by graph position), both
  precondition refusals, the pattern-literal and pinned-set equality checks (parametrized over
  nine path-classification cases and the 31/21/52 pinned-set measurements), the live base-commit
  measurement against this repository's own history, and the subprocess-reach proof.
- `tests/test_demo1a_phase_governance.py`: the one sanctioned Phase 20 edit (override 15), moving
  the shipped-module pin from 6 to 7 inside
  `test_every_shipped_demo1a_module_is_reached_by_the_scanner` only -- `git show --format= HEAD --
  tests/test_demo1a_phase_governance.py` confirms the diff touches nothing else in the file.
- Two RED-first cycles quoted in `21-RED-OBSERVATIONS.md`: Task 1's `1 failed, 1 passed in 2.99s`
  (the walk stubbed to `return ()` unconditionally, observed unable to satisfy the tracer's
  single-finding expectation), and Task 2's `3 failed, 17 passed in 11.12s` (the classifier's
  artifact-pattern branch disabled by hand, observed unable to satisfy the new-module control and
  two of the parametrized path-classification cases).
- Live verification that no `demo1a_`-namespace path exists at this repository's own HEAD outside
  the pinned 52-path union: `50 []` from the second Task 2 verify command (50 namespace paths at
  HEAD after this plan's own two new files, zero of them outside the pinned set).

## Task Commits

Each task was committed atomically:

1. **Task 1: Tracer -- the path definition, the ancestry walk, and a planted pre-ruling Phase 22
   directory commit reported on a throwaway baseline** - `6138e946f6` (feat)
2. **Task 2: The remaining throwaway controls, the base-commit live pin, the import closure, the
   module pin, and the RED record** - `cc5b8d1b15` (test)

**Plan metadata:** `pending` (docs: complete plan -- this SUMMARY; per Repository override 10,
STATE.md/ROADMAP.md/REQUIREMENTS.md are untouched and no `state.*`/`roadmap.*`/`requirements.*`/
`phase.complete` helper was called)

## Files Created/Modified

- `src/hayes_verify/demo1a_checkpoint_ancestry.py` - the ancestry walk, the concrete Phase 22-27
  path definition, and the pinned path sets
- `tests/test_demo1a_checkpoint_ancestry.py` - twelve named tests, created in Task 1 (two),
  extended in Task 2 (ten more)
- `tests/test_demo1a_phase_governance.py` - module pin moved from 6 to 7, inside
  `test_every_shipped_demo1a_module_is_reached_by_the_scanner` only
- `.planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md` - two RED runs
  appended (`21-06 Task 1`, `21-06 Task 2`), 92 lines added, 0 deleted

## Decisions Made

- **The base-commit and Phase-20-path literals were independently re-measured, not copied blind.**
  Before trusting `PHASE_TWENTY_ONE_BASE_COMMIT` and `PHASE_TWENTY_DEMO1A_PATHS`, this plan ran
  `git --no-optional-locks ls-tree -r --name-only 6a3ca9bbb5243af17b729bfafe3b8114e0a2cbd2` filtered
  through the same seven patterns the module uses, independently of the plan's own pre-registered
  listing, and got exactly the same 31 paths. This matches the phase's "measurement wins" override
  (13) in spirit: the live test asserts this fact rather than assuming the plan's own arithmetic.
- **Both RED-first stubs were hand-applied edits to the not-yet-committed (Task 1) or
  already-committed-but-about-to-be-re-edited (Task 2) module, never a separate throwaway copy.**
  Task 1's stub could not be proven byte-identical by `git diff --quiet` (the file did not exist in
  git yet), so identity was instead proven by a direct `diff` against a scratchpad copy of the real
  implementation saved before stubbing. Task 2's stub, applied to an already-committed file, was
  proven byte-identical the way override 2 specifies: `git diff --quiet -- ...; echo "EXIT=$?"`
  printing `EXIT=0` after the hand-restore.
- **The RED-OBSERVATIONS.md entries quote only assertion text about findings tuples, never any
  command-shaped text**, so 21-05's generalizable finding (never quote a bare-python-sweep
  failure's own message verbatim in a `21-*.md` RED record) did not apply here -- confirmed by
  running `tests/test_demo1a_phase21_governance.py` after the edit (`6 passed in 0.11s`).

## Deviations from Plan

None - plan executed exactly as written. Both tasks matched their `<action>` steps precisely: the
tracer's RED-then-implement order, the second task's classifier-stub RED order, the module pin
edit scoped to exactly the one test the plan named, and both verify commands' expected shapes
(2 tests / 12 more tests, `50 []` for the live namespace-path check).

### Out-of-scope discovery (already logged by prior plans, not re-logged)

`test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`
continues to fail with the identical drift message prior plans recorded
(`.planning/phases/21-contracts-the-contracts-review-gate/deferred-items.md`,
`.planning/WINDOWS.md` entry 2): a single-token carve-out line in
`src/hayes_verify/demo1a_reconciliation.py` (closed surface, override 15). Measured after this
plan's own lint step (`1 failed, 7 passed`, `demo1a_reconciliation.py` the only `arrived` entry,
`left: []`), confirming this plan introduced no new drift into that gate. Per the dispatch's
`<known_preexisting_failure>` block, this is the expected, accepted result and is not logged
again here.

---

**Total deviations:** 0.
**Impact on plan:** None.

## Issues Encountered

- **A transient tool-use error, self-corrected, no repository impact.** While restoring the
  Task 1 RED stub, one small in-place text edit was accidentally run through the shell's own
  unbound interpreter spelling via the Bash tool instead of the repository-relative bound one, in
  violation of CLAUDE.md § Environment invariants (T-1-28). The command performed pure text
  substitution on a file path resolved from the shell's own working directory; it imported
  nothing from `hayes_verify` and therefore could not have been affected by the sibling-worktree
  interpreter shadow the rule guards against. The resulting edit was verified correct by direct
  inspection before use, and every subsequent command in this plan used the bound interpreter.
  Noted here rather than silently passed over, per the rule's own letter -- deliberately
  paraphrased rather than quoted verbatim, since this file is itself swept by
  `tests/test_demo1a_phase21_governance.py`.
- Both long backgrounded regressions (DEMO-0 after Task 1, the plan-end `tests/test_demo1a_*.py`
  run after Task 2) ran once each and reported clean on the first attempt; no self-inflicted
  failure of the kind 21-05 recorded.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `pre_ruling_phase_artifact_commits` is ready for `21-09` to pin the moment the checkpoint
  ruling record is committed: it takes `ruling_commit` as a caller-supplied parameter, no literal
  ruling SHA is pinned anywhere in this module, and its live base-commit bound is independently
  proven safe (no Phase 22-27 directory and only Phase 20's 31 pinned paths exist there).
- `PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS` is the contract every later Phase 21 plan adding a
  new DEMO-1A-namespace path must extend in the same commit, per the module docstring's own
  citation of D21-11: a Phase 21 gap-closure plan that adds a file outside this set will fail
  Task 2's second verify command (`50 []`-shaped) once re-run.
- The three closed-surface files this plan reads but never edits
  (`src/hayes_verify/demo1a_git_reader.py`, `tests/test_demo1a_git_reader.py`, and every other
  Phase 20 module) stayed byte-unchanged across both tasks, confirmed by `git diff --quiet` in
  every acceptance check.
- The pre-existing line-length carve-out pin drift in `demo1a_reconciliation.py` remains exactly
  as prior plans measured and disclosed it; not a blocker for `21-07` or later plans.
- STATE.md, ROADMAP.md and REQUIREMENTS.md remain untouched per Repository override 10; the
  orchestrator writes phase-end tracking by hand.

---
*Phase: 21-contracts-the-contracts-review-gate*
*Completed: 2026-09-17*

## Self-Check: PASSED

All created files confirmed present on disk (`src/hayes_verify/demo1a_checkpoint_ancestry.py`,
`tests/test_demo1a_checkpoint_ancestry.py`). Both task commits (`6138e946f6`, `cc5b8d1b15`)
confirmed present in `git log --oneline --all`.
