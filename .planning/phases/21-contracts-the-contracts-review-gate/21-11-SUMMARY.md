---
phase: 21-contracts-the-contracts-review-gate
plan: 11
subsystem: contracts
tags: [cr-02, gap-closure, reachability, git-reader, ruling-record]

# Dependency graph
requires:
  - phase: 21-contracts-the-contracts-review-gate
    plan: 10
    provides: "the committed test module and RED-OBSERVATIONS.md carrier this plan extends (21-10
      was the last plan to touch this phase before the CR-02 gap-closure review)"
provides:
  - "hayes_verify.demo1a_profile_consumption_gate.ruling_commit_is_recorded: the ancestry check
    that decides whether a cited ruling-record commit is part of the recorded history a caller
    names as trusted, not merely present in the local object database (CR-02)"
  - "profile_consumption_refusal / require_consumable_profile: reachable_from, a required
    keyword-only 40-hex commit with no default -- the shape Phase 23's approval gate (PROFILE-02)
    and every later consumer of this module will call"
  - "PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE at REFUSAL_CODES index 5, and
    ProfileConsumptionPreconditionError, mirroring demo1a_checkpoint_ancestry.AncestryPreconditionError"
  - "tests/test_demo1a_profile_consumption_gate.py::test_a_dangling_committed_ruling_record_is_refused
    and its paired ..._is_consumable_once_it_is_reachable -- a control a Phase 22+ regression
    cannot silently bypass"
affects: [23-*]

# Actuals (#2632) -- pairs with the plan's estimate to calibrate future estimates.
actuals:
  tokens: 12730
  tasks: 2
  commits: 2
  plan_head_before: 6ffd7e76bb2f1ffdaa5a4a13f92b1e5ba62c8e1f

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "A caller-supplied trusted head (reachable_from), required and keyword-only with no
      default, mirroring demo1a_checkpoint_ancestry.pre_ruling_phase_artifact_commits's
      head_commit parameter -- the house pattern for 'the caller names what counts as recorded
      history', now used twice in this phase."
    - "ProfileConsumptionPreconditionError raised when the caller's own trusted head does not
      resolve, distinguishing 'my trusted head is wrong' from 'this profile genuinely fails the
      check' -- the structural twin of AncestryPreconditionError."
    - "CAPABILITY_CONTROL_GATES copied in shape from demo1a_git_reader.py: each declared control
      is a real module attribute, each gate a real top-level test def, checked by ast rather than
      substring search, with a mandatory non-vacuity leg per control."
    - "GitReadError from is_ancestor (a well-formed but absent commit, return code 128) is caught
      and reported False -- 'cannot prove this commit is recorded' is the same answer whether the
      commit is unreachable or altogether absent -- while MalformedObjectNameError from the
      reader's own object-name guard is left to propagate, keeping the two failure modes visibly
      distinct."

key-files:
  created: []
  modified:
    - "src/hayes_verify/demo1a_profile_consumption_gate.py"
    - "tests/test_demo1a_profile_consumption_gate.py"
    - ".planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md"

decisions:
  - "The capability-control tuple's middle entry names profile_consumption_refusal itself, not
    the literal string 'reachable_from' -- CAPABILITY_CONTROL_GATES requires every first element
    to be a real module attribute, and a bare parameter name is not one. The function whose
    signature test_the_trusted_head_parameter_has_no_default asserts, and through which
    require_consumable_profile shares the identical required-parameter shape, is the closest real
    attribute representing that control."
  - "Task 1 and Task 2 were executed as two separate atomic commits even though both tasks'
    edits were drafted together during implementation: the test file was rolled back to its
    Task-1-only shape, verified and committed first, then Task 2's AST/precondition controls were
    re-applied, verified and committed second -- preserving the plan's per-task commit boundary
    and RED-OBSERVATIONS.md's own Task 1 / Task 2 section split."

metrics:
  duration: "~68 minutes wall-clock (dominated by two ~26-minute DEMO-0 regressions, one required
    after each task's module/test change per override 6, and one ~11-minute plan-end
    tests/test_demo1a_*.py sweep)"
  completed: "2026-09-17"

status: complete
---

# Phase 21 Plan 11: CR-02 Ruling-Record Reachability Check (Gap Closure) Summary

CR-02 closed: `profile_consumption_refusal` and `require_consumable_profile` now take a required,
defaultless, keyword-only `reachable_from` trusted-head commit, and refuse a cited ruling-record
commit with `PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE` unless it is an ancestor of (or identical
to) that commit -- closing the gap between "present in the local object database" and "part of the
repository's recorded history" that let a `hash-object`/`mktree`/`commit-tree`-synthesised,
never-referenced commit pass as a recorded developer ruling.

## What this plan closed

**CR-02** (`21-REVIEW.md`): `blob_at_commit` and `profile_consumption_refusal` proved a cited
ruling-record commit's blob existed at that commit, but never checked the commit was reachable
from any ref. `tests/test_demo1a_profile_consumption_gate.py`'s own test suite proved this by
construction: `test_a_developer_ruling_approval_citing_a_fully_ruled_committed_record_is_consumable`
built its "fully ruled committed record" commit with `hash-object -w`, `mktree` and `commit-tree`
and never attached it to a ref, and `profile_consumption_refusal` returned `None` (consumable) for
it. This is exactly the failure class CLAUDE.md's own "Never re-open a genuinely-performed
checkpoint" / "Human checkpoints" sections exist to prevent: an object that reads like a recorded
governance fact and is not one.

## What was built

**Task 1** (commit `ec28c8cdd0`): the reachability check itself, its refusal code, and the
dangling-commit reproduction.

- `src/hayes_verify/demo1a_profile_consumption_gate.py`: `ProfileConsumptionPreconditionError`;
  `ruling_commit_is_recorded(commit, *, repository_root, reachable_from)` (first `read_commit`s
  `reachable_from`, converting a `GitReadError` there into
  `ProfileConsumptionPreconditionError`; then `is_ancestor(commit, reachable_from, ...)`, catching
  `GitReadError` -- a well-formed but absent commit -- and reporting `False`); `REFUSAL_CODES`
  grown to eight, `PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE` inserted at index 5;
  `CAPABILITY_CONTROL_GATES` declared (two of its three gates arrive with Task 2);
  `reachable_from: str` made required and keyword-only on both `profile_consumption_refusal` and
  `require_consumable_profile`; the module docstring corrected to state what "recorded" means and
  to disclose what ancestry does not prove (a local actor able to write a ref).
- `tests/test_demo1a_profile_consumption_gate.py`: `_build_ruling_repo` gained
  `reference: bool = True` (every existing caller, none of which passes it explicitly, now
  genuinely creates a ref where before none did); `_build_dangling_ruling_repo`;
  `test_a_dangling_committed_ruling_record_is_refused` and
  `test_the_same_dangling_commit_is_consumable_once_it_is_reachable` (CR-02's own reproduction and
  closure); the two deliberate test changes below; `reachable_from` threaded through every
  existing call site.

**Task 2** (commit `4fd83d339a`): the controls proving the check cannot be skipped, omitted or
merely described, and both RED records.

- `test_the_trusted_head_parameter_has_no_default`, `test_the_gate_calls_an_ancestry_check` +
  `test_the_ancestry_wiring_check_fires_on_a_module_without_it` (its mandatory non-vacuity leg,
  applying the identical three `ast` assertions to a synthetic module with the ancestry call
  removed), `test_every_declared_capability_control_names_a_gate_that_exists` +
  `test_the_control_gate_check_fires_on_a_planted_missing_gate` (its non-vacuity leg),
  `test_an_unresolvable_trusted_head_raises_the_precondition_error`,
  `test_a_malformed_trusted_head_raises_the_reader_own_guard`,
  `test_the_early_refusals_make_no_git_call`.
- `.planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md`: two appended
  sections, `## 21-11 Task 1` and `## 21-11 Task 2` (176 lines added, 0 deleted, 0 CR bytes).

## Two deliberate changes to previously-green tests, and why each is the fix

1. **`test_an_approval_citing_a_commit_absent_from_the_repository_is_refused`** previously expected
   `PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT` for a 40-hex commit absent from the object
   database. It now expects `PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE`: a commit that does not
   exist is certainly not reachable, and the new, stronger reason is the one the precedence order
   is designed to report -- reporting the weaker, path-shaped reason for a commit that is not even
   present would tell a reader the wrong thing about what went wrong.
2. **`test_a_reachable_commit_missing_the_cited_path_still_reports_the_older_code`** (renamed from
   `test_an_approval_citing_a_path_absent_at_its_commit_is_refused`): its commit is now referenced
   and passed as `reachable_from`, and it still returns `PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT`
   -- proof the new reachability check does not swallow the older one.

## Deliberate divergence from the frozen review packet, stated rather than resolved

`21-REVIEW-PACKET.md` enumerates seven refusal codes and maps each to its control. It is not
updated: it is the record of what was put in front of the developer on 2026-09-17, and the ruling
that closed all twenty checkpoint items ruled on that record as it stood. `REFUSAL_CODES` is now
eight long. Editing the packet to match would corrupt a governance record to make a document tidy;
the divergence is recorded here instead. `21-CHECKPOINT-CONTRACTS-REVIEW.md` and
`21-DECISION-RECORD.md` are likewise untouched (`git diff --quiet` over all three, plus
`02-06-SUMMARY.md`, confirmed `EXIT=0` after both commits); no item was re-opened, re-asked or
re-ruled.

## Verbatim summary lines

**Task 1 RED**, run against the committed (unfixed) module, before `ruling_commit_is_recorded` or
`PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE` existed:

```
1 failed, 1 passed in 1.93s
```

failing on `assert None == 'PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE'` -- the gate returned
`None` (consumable) for a commit no ref points at, while `blob_at_commit` had already been asserted
to still resolve that commit's blob: the object was present, the history was not. Full assertion
text quoted verbatim in `21-RED-OBSERVATIONS.md`'s `## 21-11 Task 1` section.

**Task 1 GREEN** (after the fix, full module):

```
19 passed in 7.19s
```

**Task 1 verify one-liner** (refusal-code length/index, both entry points' `reachable_from`
required/keyword-only/no-default, git-verb allowlist unwidened):

```
8 5 KEYWORD_ONLY True True ['cat-file', 'for-each-ref', 'merge-base', 'rev-parse']
```

`EXIT=0`.

**Helper byte-identity re-measurement** (planner's pre-registered digests, unchanged):
`_init_throwaway` `1526bdfc65f8148ae5e9eab7f91713f48267bcc0e6f230fec5def1207bd1936f`,
`_commit_files_in_throwaway` `0452f4f576958914fdb5e78e88c03ec679bf85b013366873bff80cff1ec0580f`.
`tests/test_demo1a_checkpoint_ancestry.py tests/test_demo1a_golden_package_sweep_coverage.py`:

```
29 passed in 36.95s
```

**Task 2's two non-vacuity legs**, run together (2026-09-17):

```
2 passed in 0.21s
```

**Full module + `test_demo1a_checkpoint_record.py`** (after Task 2):

```
44 passed in 12.24s
```

27 tests collected in `tests/test_demo1a_profile_consumption_gate.py` alone (19 from Task 1, 8 new
in Task 2).

**Governance sweep** (`tests/test_demo1a_phase21_governance.py`, sweeping this plan's own
`21-11-PLAN.md` and both new RED-OBSERVATIONS sections):

```
6 passed in 0.19s
```

**DEMO-0 regression** (override 6, `tests/test_demo0_*.py` + `tests/test_portfolio_enforced_claim_gate.py`),
run once after each task's change:

```
1133 passed in 1568.04s (0:26:08)     # Task 1
1133 passed in 1577.04s (0:26:17)     # Task 2
```

**Plan-end sweep** over all twenty `tests/test_demo1a_*.py` files:

```
667 passed in 651.61s (0:10:51)
```

This differs from both pre-registered baselines (`620 passed` measured at HEAD before Phase 21's
gap-closure plans; `1 failed, 619 passed` from `21-09`'s own sweep) and from `21-10`'s own observed
`657 passed`, because this plan grows `tests/test_demo1a_profile_consumption_gate.py` from 19 to 27
tests. Zero failures were observed; per override 13 the observed figure is recorded as measured
rather than reconciled to either named baseline.

**Final `<verification>` command** (all five named test files together):

```
114 passed in 38.64s
```

**Lint / line-length regression**, unchanged from the disclosed pre-existing baseline (checked
after both tasks):

```
1 failed, 7 passed
```

naming only `demo1a_reconciliation.py`'s carve-out drift (Phase 20 commit `a73344bc27`, ruled
"Carry as disclosed debt" 2026-09-17) -- not this plan's to fix, re-log or chase, and not touched.

## Two disclosed pre-existing failures, as observed

1. `tests/test_lint_line_length_regression.py`: `1 failed, 7 passed`, matching the disclosed
   baseline exactly. Not chased.
2. `tests/test_demo1a_adoption_manifest.py` order-dependent cross-test-isolation failure
   (`.planning/WINDOWS.md` entry id 3, `status: open`): not independently re-measured by this
   plan, since every `tests/test_demo1a_*.py` sweep this plan ran (the combined final-verification
   run and the full twenty-file plan-end sweep) reported zero failures and this plan ran exactly
   one pytest process at a time throughout.

## Two Warnings deliberately left open (unchanged from 21-10)

- **WR-01** (`NOT YET RULED` bare-substring match, `demo1a_profile_consumption_gate.py`):
  untouched by this plan's tasks; `ruling_record_problems` -- the function it lives in -- was not
  edited; fails closed.
- **WR-02** (`sorted(duplicated)` without `key=repr` in `profile_semantic_problems`,
  `demo1a_contracts.py:208`): untouched; unreachable under the current calling contract.

## Deviations from Plan

### Auto-fixed / resolved issues

**1. [Rule 3 -- resolved plan self-conflict] `CAPABILITY_CONTROL_GATES`'s middle control cannot be
named `reachable_from` and still satisfy its own gating test**
- **Found during:** Task 1, drafting `CAPABILITY_CONTROL_GATES`.
- **Issue:** The plan's action text describes the middle entry as pairing "the required parameter"
  with `test_the_trusted_head_parameter_has_no_default`, but `reachable_from` is a function
  parameter, not a module attribute -- and the plan's own acceptance criterion (and Task 2's
  `test_every_declared_capability_control_names_a_gate_that_exists`) requires every first element
  of the tuple to satisfy `hasattr(g, control)`. A literal `"reachable_from"` string would make
  that test fail on the module's own declaration.
- **Fix:** Named the control `profile_consumption_refusal` -- the function whose signature the
  gate actually asserts, and through which `require_consumable_profile` shares the identical
  required-parameter shape -- with the reasoning recorded in the source comment immediately above
  `CAPABILITY_CONTROL_GATES`.
- **Files modified:** `src/hayes_verify/demo1a_profile_consumption_gate.py`.
- **Commit:** `ec28c8cdd0`.

No other deviations. Every acceptance criterion, must-have and prohibition in `21-11-PLAN.md` was
met as written; no architectural change was needed.

## Known Stubs

None.

## Threat Flags

None. Every new surface this plan introduces (`ruling_commit_is_recorded`,
`ProfileConsumptionPreconditionError`, `CAPABILITY_CONTROL_GATES`, the `reachable_from` parameter)
is already named in `21-11-PLAN.md`'s own `<threat_model>` (T-21-91 through T-21-99).

## Self-Check: PASSED

- `src/hayes_verify/demo1a_profile_consumption_gate.py` contains `ruling_commit_is_recorded`:
  FOUND
- `src/hayes_verify/demo1a_profile_consumption_gate.py` contains
  `PROFILE_APPROVAL_RECORD_COMMIT_UNREACHABLE`: FOUND
- `tests/test_demo1a_profile_consumption_gate.py` contains
  `test_a_dangling_committed_ruling_record_is_refused`: FOUND
- `.planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md` contains
  `## 21-11 Task 1` and `## 21-11 Task 2`: FOUND
- Commit `ec28c8cdd0` (feat, Task 1): FOUND in `git log --oneline --all`
- Commit `4fd83d339a` (test, Task 2): FOUND in `git log --oneline --all`
- `git rev-list --count 6ffd7e76bb..HEAD` = `2`, matching `actuals.commits`
- `git status --porcelain | wc -l` = `265` after both commits, matching the dispatch-time baseline
