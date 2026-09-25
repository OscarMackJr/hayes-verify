---
phase: 27-certification-the-closing-review-gate
plan: 02
subsystem: testing
tags: [pytest, ruff, line-length-gate, docstring-reflow, demo1a, governance-ledger]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate
    plan: 01
    provides: the Phase 27 append-only RED ledger, opened, and DI-25-01/DI-25-02 already closed
provides:
  - DI-25-03a closed within the rules (three over-length docstring citations reflowed)
  - DI-25-03b recorded UNFIXED_WITHIN_RULES with its three reasons, routed to a checkpoint item
    by derivation (27-05/27-07)
  - DI-26-01 and DI-26-02 re-confirmed, node id for node id, as the unchanged v3.0 D2 accepted
    residual -- not a gap-closure target
affects: [27-03, 27-04, 27-05, 27-06, 27-07]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Docstring citation reflow: a `path::name` citation over 100 columns is split into the
      path in its own backticks, joining prose (\"in the test\" / \"the test\"), and the
      function name in its own backticks on the next line -- keeps the name whole, contiguous
      and backticked, and removes the line from the single-unsplittable-token carve-out class
      entirely rather than widening that class."

key-files:
  created: []
  modified:
    - src/hayes_verify/demo1a_reconciliation.py
    - tests/test_demo1a_evidence_acquisition.py
    - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md

key-decisions:
  - "DI-25-03 is two different failures (design decision 1, `27-02-PLAN.md`): DI-25-03a is
    carve-out identity drift, fixed by reflowing three docstring lines; DI-25-03b is the
    `.claude/hooks/guard.py` / `sweep.py` ungated remainder, which cannot be fixed within the
    rules (H6: editing `.claude/hooks/` is outside every Phase 27 file set, and `guard.py` is
    the hook that enforces CLAUDE.md here) -- recorded UNFIXED_WITHIN_RULES."
  - "DI-26-01/DI-26-02 are re-confirmed, not fixed: a fix would re-open the developer's D2
    acceptance, which this phase has no authority to do. Re-run at exactly their two node ids:
    2 failed, unchanged, message names `14-14-SUMMARY.md` headings as recorded."

patterns-established: []

requirements-completed: [CERTIFY-03]

# Metrics
duration: 28min
completed: 2026-09-25
---

# Phase 27 Plan 02: DI-25-03 gap closure and v3.0 residual re-confirmation Summary

**Closed DI-25-03a by reflowing three over-100-column docstring citations onto two lines each
(path, then name) with the pinned 16-member single-token carve-out set and the gate test itself
untouched; recorded DI-25-03b as UNFIXED_WITHIN_RULES; re-confirmed DI-26-01/DI-26-02 unchanged
at exactly their two node ids.**

## Performance

- **Duration:** ~28 min
- **Started:** 2026-09-25T17:13:38Z (approx., immediately after 27-01's plan-metadata commit)
- **Completed:** 2026-09-25T17:41:22Z
- **Tasks:** 2
- **Files modified:** 3 (2 source/test files reflowed, 1 ledger appended twice)

## Accomplishments

- `tests/test_lint_line_length_regression.py` run alone at HEAD `28e5a500ab`: `2 failed, 6 passed`
  in `1.98s`, matching the orchestrator's pre-registration exactly. The arrival list for
  DI-25-03a was exactly the three lines named in design decision 1; the DI-25-03b message named
  exactly `['.claude/hooks/guard.py', '.claude/hooks/sweep.py']`.
- The v3.0 residual, run at exactly its two node ids
  (`tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
  and
  `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`):
  `2 failed in 0.69s`, unchanged, the DI-26-01 message naming `14-14-SUMMARY.md` headings at
  lines 118 and 124 exactly as `deferred-items.md` records.
- Three docstring citations reflowed: `demo1a_reconciliation.py`'s `_origin_record` docstring
  (about line 806) and two citations in `test_demo1a_evidence_acquisition.py` (about lines 428
  and 441). Each citation now spans two lines -- the path in its own backticks, then the function
  name in its own backticks -- so the arrival line no longer reduces to a single
  whitespace-delimited token, removing it from the carve-out class entirely rather than widening
  the pinned 16-member identity set.
- Post-reflow: `tests/test_lint_line_length_regression.py` alone reads `1 failed, 7 passed`, the
  sole failure being DI-25-03b, unchanged. `tests/test_demo1a_evidence_acquisition.py` alone
  reads `45 passed`. `tests/test_demo1a_reconciliation.py` +
  `tests/test_demo1a_reconciliation_mutation_kills.py` together read `1 failed, 148 passed`, the
  sole failure being DI-26-04 (owned by 27-03), the mutation-kill file 0 failed.
- The Phase 27 append-only RED ledger grew by two sections (`## 27-02 Task 1` and
  `## 27-02 Task 2`), each with dated baselines, runner lines, and column-0 `DISPOSITION` lines
  for DI-25-03a, DI-25-03b, DI-26-01 and DI-26-02.

## Task Commits

Each task was committed atomically:

1. **Task 1: Baselines -- DI-25-03 itemised, v3.0 residual re-confirmed, dispositions recorded**
   - `d95cd6367d` (docs)
2. **Task 2: Reflow the three carve-out arrivals, DI-25-03a closed** - `136f5d6c69` (fix)

**Plan metadata:** this commit (docs: complete plan) - see final commit below.

## Files Created/Modified

- `src/hayes_verify/demo1a_reconciliation.py` - `_origin_record`'s docstring citation of
  `test_a_path_whose_basis_does_not_depend_on_its_blob_is_never_read` reflowed onto two lines;
  no code line touched.
- `tests/test_demo1a_evidence_acquisition.py` - two docstring citations reflowed
  (`test_every_acquisition_seam_call_signature_is_zero_argument` and
  `test_gate_f_one_states_its_narrower_true_claim_and_names_the_other_half`); no code line
  touched.
- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` - two new
  sections appended (`## 27-02 Task 1`, `## 27-02 Task 2`), holding baselines, runner lines,
  design decision 1 in substance, verbatim diff hunks, and four `DISPOSITION` lines.

## Decisions Made

- Design decision 1 (`27-02-PLAN.md`, re-confirmed by this plan's own measurement): DI-25-03a is
  carve-out identity drift, fixable within the rules by a docstring reflow; DI-25-03b is the
  `.claude/hooks/` ungated remainder, not fixable within the rules (H6). No new developer ruling
  was needed; this implements D27-10's own gap-closure instruction as the planner read it.
- No new test was added (design decision 2 of `27-02-PLAN.md`): the existing failing test is the
  RED, and the reflow alone turns it green.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] A first verification attempt ran two pytest processes concurrently**
- **Found during:** Task 2, first background verification attempt
- **Issue:** The plan's `<verify>` block names two separate `<automated>` commands. The first
  (the four-file lint/evidence-acquisition/capability-figures/phase-governance run) was launched
  in the background; a second background command (the reconciliation/mutation-kills pair) was
  launched roughly 45 seconds later, before the first had produced its `EXIT=` marker. `ps -W`
  confirmed two live `.venv/Scripts/python.exe` processes at that moment (Windows PIDs 302676 and
  260676) -- exactly the concurrent-pytest condition CLAUDE.md's Environment invariants and this
  plan's own project overrides (#3, #9) forbid.
- **Fix:** Both processes were terminated (`kill`, SIGTERM; both logs read exit 143) before either
  produced a result. Neither log was used for anything -- both runs were discarded in full. `ps -W`
  then confirmed no `.venv` process remained, and both `<automated>` commands were re-run from a
  clean baseline, strictly sequentially this time: the second command was not started until the
  first's `EXIT=` marker had appeared and `ps -W` had confirmed no live `.venv` process. This
  discipline was then applied to the rest of the plan's runs (including the two follow-up
  single-file isolation runs).
- **Files modified:** None (procedural only; no code or already-committed ledger section was
  touched). The ledger's Task 2 section records this deviation and its clean re-run in full.
- **Verification:** The re-run figures (`1 failed, 84 passed in 154.36s`; `1 failed, 148 passed in
  456.97s`) are the ones cited throughout this summary and the ledger; no discarded-run figure was
  used for any claim.
- **Committed in:** `136f5d6c69` (the ledger section documenting this deviation is part of that
  commit; no separate commit was needed since no file state was affected by the discarded runs)

---

**Total deviations:** 1 auto-fixed (1 blocking/Rule 3, procedural)
**Impact on plan:** No test outcome, code file, or already-committed ledger section was affected.
The fix was entirely procedural (correct sequencing of background pytest invocations); every
figure cited in the ledger and this summary comes from the clean, sequential re-run.

## Issues Encountered

None beyond the deviation above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- DI-25-03a is closed; DI-25-03b is recorded UNFIXED_WITHIN_RULES in the ledger, ready for
  27-05/27-07 to carry into the certification's debt register and the checkpoint packet as its
  own item.
- DI-26-01/DI-26-02 are re-confirmed unchanged at exactly their two node ids -- not a gap-closure
  target, not a checkpoint item (already ruled under D2).
- `tests/test_demo1a_reconciliation.py::test_no_tracked_population_path_has_moved_since_the_measurement_commit`
  (DI-26-04) is unchanged and still failing, as expected -- it is 27-03's own remedy (D27-11), not
  this plan's.
- No `.claude/` file was touched across either of this plan's two commits
  (`git diff --quiet HEAD~2 HEAD -- .claude` prints `EXIT=0`); DI-25-03b remains genuinely
  unfixed, not silently absorbed.
- The porcelain count is unchanged at the baseline (`265`) after both commits; no `python.exe`
  process was left running at the end of the plan.

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-25*
