---
phase: 14-v1-0-debt-triage
plan: 04
subsystem: testing
tags: [pytest, ast-free-set-comparison, totality-assertion, governance, aa4]

# Dependency graph
requires:
  - phase: 14-v1-0-debt-triage
    provides: "14-DEBT-TRIAGE.md's row V1-08 (W7) classification and evidence, from plan 14-01"
provides:
  - "test_every_aa4_module_is_reviewed_or_explicitly_out_of_scope (tests/test_d8_closure_structural_map.py) -- REVIEWED_MODULES totality against the live aa4_*.py population"
  - "test_every_aa4_module_has_an_entry_point_allowlist_or_is_explicitly_out_of_scope (tests/test_aa4_suite_analyser.py) -- MODULE_ENTRY_POINTS totality against the same population"
affects: [14-05, 14-06, 14-07]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Independently-declared out-of-scope allowlist (dict[str, str], filename/stem -> reason), never derived from the set it is compared against -- same shape as W6's _W6_D8_BASENAMES"
    - "Two-sided set-difference totality assertion (forward: unaccounted; reverse: vanished) with a mandatory synthetic non-vacuity control"

key-files:
  created: []
  modified:
    - tests/test_d8_closure_structural_map.py
    - tests/test_aa4_suite_analyser.py

key-decisions:
  - "aa4_evidence_contract.py, aa4_fixture_evidence_provider.py, aa4_git_object_provider.py excluded from both allowlists: none is inside handoff.md:25's four-module D8 approved static-only implementation scope, and each is an earlier phase's (2 or 3) own already-gated impure module, confirmed by reading each module's own docstring rather than assumed"
  - "aa4_run_record_sink.py is IN Task 1's REVIEWED_MODULES allowlist-complement (it is reviewed, not out of scope) but IS in Task 2's out-of-scope allowlist for MODULE_ENTRY_POINTS -- confirmed by direct grep of its own source that it defines no module-owned governed-stop reason-code prefix constant, unlike the four MODULE_REASON_PREFIXES modules"
  - "Equality, not a floor, in both new tests -- stated explicitly in each docstring as the deliberate inverse of W6's >= 52 shape"

patterns-established:
  - "Reason-string-as-structural-requirement: the out-of-scope allowlist's value type is str, asserted >=20 stripped characters per entry, so an empty reason cannot silently pass"

requirements-completed: [DEBT-02]

duration: ~35min
completed: 2026-09-08
---

# Phase 14 Plan 04: REVIEWED_MODULES and MODULE_ENTRY_POINTS totality against the live aa4_*.py population Summary

**Two new pytest functions close V1-08 (W7): a ninth `aa4_*.py` module arriving in `src/hayes_verify/` now fails a test in both directions -- neither hand-maintained set (`REVIEWED_MODULES`, `MODULE_ENTRY_POINTS`) can silently omit it, and neither can silently keep a stale name for a module that has vanished from disk.**

## Performance

- **Duration:** ~35 min
- **Tasks:** 2
- **Files modified:** 2

## Accomplishments

- `tests/test_d8_closure_structural_map.py::test_every_aa4_module_is_reviewed_or_explicitly_out_of_scope` -- the exact enforcing test named by V1-08's own row.
- `tests/test_aa4_suite_analyser.py::test_every_aa4_module_has_an_entry_point_allowlist_or_is_explicitly_out_of_scope` -- the sibling for the second hand-maintained set.
- Both out-of-scope allowlists (`_AA4_MODULES_DELIBERATELY_OUT_OF_D8_REVIEW_SCOPE`, `_AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST`) declared independently as literal `dict[str, str]` mappings, with a reason derived from each named module's own docstring and from `handoff.md:25`'s four-module D8 approved static-only implementation scope -- not from a comprehension over either operand.
- Four RED captures recorded below, all observed directly in this session, none reconstructed.

## Task Commits

1. **Task 1: REVIEWED_MODULES totality against the live module population** - `6a036c49ca` (test)
2. **Task 2: MODULE_ENTRY_POINTS totality against the same population** - `1bccc1a` (test)

_No production file touched in either task; `git diff --quiet -- src/` exited `0` throughout._

## Files Created/Modified

- `tests/test_d8_closure_structural_map.py` - added `REPO_ROOT` to the existing import from `d8_closure_structural_map`, added `_AA4_MODULES_DELIBERATELY_OUT_OF_D8_REVIEW_SCOPE` and `test_every_aa4_module_is_reviewed_or_explicitly_out_of_scope`
- `tests/test_aa4_suite_analyser.py` - added `_AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST` and `test_every_aa4_module_has_an_entry_point_allowlist_or_is_explicitly_out_of_scope`

## RED captures -- verbatim, both tasks, both directions

**All four were observed directly in this session by creating (or temporarily editing) a real artifact, running the targeted test, and copying the failure output below unedited. None is reconstructed or paraphrased.**

### Task 1, forward direction -- synthetic ninth module `src/hayes_verify/aa4_synthetic_w7_probe.py`

Command: `./.venv/Scripts/python.exe -m pytest -q tests/test_d8_closure_structural_map.py -k test_every_aa4_module_is_reviewed_or_explicitly_out_of_scope --basetemp=.pytest-temp`

```
E       AssertionError: module(s) neither reviewed nor explicitly out of scope: ['aa4_synthetic_w7_probe.py'] -- add each to REVIEWED_MODULES with its enforcing gate, or to _AA4_MODULES_DELIBERATELY_OUT_OF_D8_REVIEW_SCOPE with a stated reason
E       assert not {'aa4_synthetic_w7_probe.py'}

tests\test_d8_closure_structural_map.py:718: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_d8_closure_structural_map.py::test_every_aa4_module_is_reviewed_or_explicitly_out_of_scope
1 failed, 17 deselected in 0.48s
```

Probe deleted by explicit path (`rm -f src/hayes_verify/aa4_synthetic_w7_probe.py`). `git status --porcelain src/` immediately after:

```
?? src/hayes_verify/evaluator_families/
?? src/hayes_verify/evaluator_registry.py
```

Both lines are pre-existing untracked Wave 2D content (baseline, unrelated to this plan) -- the probe module itself is absent from this output, confirming it left no trace. Re-run confirmed green: `18 passed in 0.54s`.

### Task 1, reverse direction -- a non-existent filename temporarily added to `_AA4_MODULES_DELIBERATELY_OUT_OF_D8_REVIEW_SCOPE`

Temporary key added: `"aa4_temporary_vanished_probe_for_red_capture.py"`. Command: same targeted `-k` invocation.

```
E       AssertionError: module(s) named in REVIEWED_MODULES or _AA4_MODULES_DELIBERATELY_OUT_OF_D8_REVIEW_SCOPE no longer exist on disk: ['aa4_temporary_vanished_probe_for_red_capture.py']
E       assert not {'aa4_temporary_vanished_probe_for_red_capture.py'}

tests\test_d8_closure_structural_map.py:730: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_d8_closure_structural_map.py::test_every_aa4_module_is_reviewed_or_explicitly_out_of_scope
1 failed, 17 deselected in 0.46s
```

Reverted (`Edit` removing the temporary key) before commit; `git diff --quiet -- tests/test_d8_closure_structural_map.py` at that point showed only the planned addition, no residual temporary key.

### Task 2, forward direction -- synthetic ninth module `src/hayes_verify/aa4_synthetic_w7_probe.py`

Command: `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_analyser.py -k test_every_aa4_module_has_an_entry_point_allowlist_or_is_explicitly_out_of_scope --basetemp=.pytest-temp`

```
E       AssertionError: module(s) with neither a MODULE_ENTRY_POINTS key nor an explicit out-of-scope entry: ['aa4_synthetic_w7_probe'] -- add each as a MODULE_ENTRY_POINTS key, or to _AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST with a stated reason
E       assert not {'aa4_synthetic_w7_probe'}

tests\test_aa4_suite_analyser.py:619: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_aa4_suite_analyser.py::test_every_aa4_module_has_an_entry_point_allowlist_or_is_explicitly_out_of_scope
1 failed, 30 deselected in 0.21s
```

Probe deleted by explicit path. `git status --porcelain src/` immediately after -- identical to Task 1's capture above (same two pre-existing Wave 2D untracked lines, probe absent). Re-run confirmed green: `31 passed in 11.73s`.

### Task 2, reverse direction -- a non-existent stem temporarily added to `_AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST`

Temporary key added: `"aa4_temporary_vanished_probe_for_red_capture"`. Command: same targeted `-k` invocation.

```
E       AssertionError: module stem(s) named in MODULE_ENTRY_POINTS or _AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST no longer exist on disk: ['aa4_temporary_vanished_probe_for_red_capture']
E       assert not {'aa4_temporary_vanished_probe_for_red_capture'}

tests\test_aa4_suite_analyser.py:631: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_aa4_suite_analyser.py::test_every_aa4_module_has_an_entry_point_allowlist_or_is_explicitly_out_of_scope
1 failed, 30 deselected in 0.29s
```

Reverted before commit.

## Out-of-scope reasons -- none absent

Every entry in both allowlists carries a reason derived from the tree (each named module's own docstring, plus `handoff.md:25`'s four-module D8 approved static-only implementation scope, plus for `aa4_run_record_sink` a direct grep of its own source confirming it defines no `MODULE_REASON_PREFIXES`-shaped constant). **No entry in either allowlist required the `"no recorded reason found"` fallback** -- a tree-derived, substantive reason (>=20 stripped characters, asserted by both tests) was found for all seven allowlist entries across the two files. This is stated here prominently per this plan's own `<output>` requirement, precisely because the plan asked it to be surfaced whether or not it occurred.

## Decisions Made

- The three modules excluded from *both* allowlists (`aa4_evidence_contract.py`, `aa4_fixture_evidence_provider.py`, `aa4_git_object_provider.py`) are excluded for the same underlying reason in each: none is inside `handoff.md:25`'s four-module D8 approved scope, and each already carries its own earlier-phase purity/import-closure gate.
- `aa4_run_record_sink.py` is asymmetric between the two allowlists by design, not oversight: it is D8-reviewed (in `REVIEWED_MODULES`, because D4-15's own question needs its import closure visible alongside the four approved modules -- a closed, prior question, not reopened here) but has no `MODULE_ENTRY_POINTS` allowlist, because it owns no governed-stop reason-code prefix for an entry-point allowlist to credit. This asymmetry is stated in the test's own docstring and in the allowlist's own reason string, not left implicit.
- Population comparison uses module *stem* in Task 2 (`MODULE_ENTRY_POINTS` is keyed without `.py`) and filename in Task 1 (`REVIEWED_MODULES` pairs use the full filename) -- both derived from the same `glob("aa4_*.py")` call, never a second hand-written list.

## Deviations from Plan

None - plan executed exactly as written. Both tasks' `<action>` steps were followed in order; both RED captures per task were performed and reverted; neither hand-maintained set (`tests/d8_closure_structural_map.py`, `tests/aa4_suite_coverage_analyser.py`) was edited; no production file changed.

## Issues Encountered

None.

## User Setup Required

None - no external service configuration required.

## Verification (plan-level)

- `./.venv/Scripts/python.exe -m pytest -q tests/test_d8_closure_structural_map.py tests/test_aa4_suite_analyser.py --basetemp=.pytest-temp` -> `49 passed in 13.71s`
- `./.venv/Scripts/python.exe -m ruff check --no-cache tests/test_d8_closure_structural_map.py tests/test_aa4_suite_analyser.py` -> `All checks passed!`
- `git status --porcelain src/` -> only the two pre-existing Wave 2D untracked lines shown above; the plan's own probe left none.
- `git diff --quiet -- tests/d8_closure_structural_map.py tests/aa4_suite_coverage_analyser.py; echo "sets-unchanged-exit=$?"` -> `sets-unchanged-exit=0`
- `git diff --quiet -- .planning/milestones/v1.0-MILESTONE-AUDIT.md; echo "audit-unchanged-exit=$?"` -> `audit-unchanged-exit=0`
- Worktree-baseline command (`14-01-PLAN.md` Task 2's own) -> `untracked: 250 >=245: True`, `wave2d_modified_tracked: 7 ==7: True`
- The Wave 2 governance gate for this phase (`tests/test_governance_coverage_phase_fourteen_checkpoint.py`) re-run after this plan's edits -> `3 passed in 0.09s`, undisturbed.
- No full-suite run was taken in this plan, per its own `<verification>` section and the standing budget note (1307 passed / 0 failed / 214.42s at HEAD, cited unchanged).

## Next Phase Readiness

V1-08 (W7) is now discharged by two named, RED-observed, non-circular tests. Plan 14-05 (or whichever plan next reads `14-DEBT-TRIAGE.md`) can cite both test names above as V1-08's closing evidence. `D4-15` remains unperformed and unreopened, exactly as this plan required.

---
*Phase: 14-v1-0-debt-triage*
*Completed: 2026-09-08*

## Self-Check: PASSED

- FOUND: `.planning/phases/14-v1-0-debt-triage/14-04-SUMMARY.md`
- FOUND: commit `6a036c49ca`
- FOUND: commit `1bccc1a`
