---
phase: 15-authority-resolution-discovery
plan: 27
subsystem: testing
tags: [gap-closure, full-suite-run, disposition-record, checkpoint, governance]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "gap-closure round 2 (plans 15-18..15-26), verified and ticked at f5a45f2fa3, plus
      15-26's own 15-REVIEW-GAPCLOSURE-DISPOSITIONS.md record this plan appends to"
provides:
  - "15-REVIEW-GAPCLOSURE-DISPOSITIONS.md's `## Round-2 full-suite run` section: the developer's
    genuine Task 1 ruling recorded verbatim, and the reconciled round-2 full-suite evidence
    (2 failed -- RED-2, RED-3 only -- 1552 passed in 322.35s)"
affects: []

tech-stack:
  added: []
  patterns:
    - "Checkpoint-then-record: Task 1 is a blocking human-verify checkpoint the executor never
      rules on; Task 2 acts only on the recorded verbatim reply, mirroring plan 15-17's own
      round-one shape and citing 15-REVIEW-DISPOSITIONS.md's own 'Gap-closure full-suite run'
      section for the recording shape"
    - "Two independent arithmetic reconciliations (whole-suite collected-minus-failures, and a
      separately-measured scoped demo0 collect-only count) rather than trusting either alone"

key-files:
  created: []
  modified:
    - .planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-DISPOSITIONS.md

key-decisions:
  - "Task 1's checkpoint was ruled on by the developer in a genuine turn, through the
    orchestrator's own AskUserQuestion in this session on 2026-09-10, not relayed from a prior
    session -- cited by reference in the new section rather than re-authored or re-ruled by this
    executor, per CLAUDE.md section 'Human checkpoints'"
  - "The reply authorised exactly one run, no retry -- the executor's own dispatch note states
    the budget is spent the moment the run starts; this plan executed that one run and stops"

requirements-completed: [AUTH-01, AUTH-02, AUTH-03, AUTH-04]

# Metrics
duration: "single continuous session; the full-suite run itself took 322.35s (0:05:22)"
completed: 2026-09-10
---

# Phase 15 Plan 27: Round-2 full-suite budget checkpoint and reconciled run Summary

**The developer authorised a new, one-run full-suite budget item for gap-closure round 2 in a genuine turn; the backgrounded run reconciled exactly against the D2 accepted residual (RED-2, RED-3 only), with `1552 passed` verified two independent ways (`1554 - 2` and `1362 + 190`).**

## Performance

- **Duration:** single continuous session; the pytest run itself measured `322.35s (0:05:22)`
- **Completed:** 2026-09-10
- **Tasks:** 2/2 completed
- **Files modified:** 1 (`.planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`)

## Task 1: the checkpoint

Task 1 is `type="checkpoint:human-verify" gate="blocking"` -- the executor never rules on it. It
was performed genuinely, prior to this executor's dispatch, through the orchestrator's own
`AskUserQuestion` in this session, on 2026-09-10, after gap-closure round 2 (plans `15-18`..`15-26`)
was verified and ticked at `f5a45f2fa3`. The plan's own what-built / how-to-verify text was
presented to the developer verbatim. The developer's reply, verbatim:

> authorise round-2 full-suite run

selecting the option text: "Exactly one backgrounded run (8.5-30 min), launched only after two
zero-python-process checks. Acceptance: failed set exactly RED-2 + RED-3; passed = collected - 2;
passed = 1362 + N (N = measured demo0 collect count). Any other failure is recorded verbatim and
reported as a gap, not fixed. No retry is covered."

This executor did not author, infer, or re-rule any part of that reply. It is cited by reference
in `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`'s new `## Round-2 full-suite run` section and recorded
here for the same reason.

## Task 2: carrying out the ruling

Since the reply authorised the run, Task 2's "If authorised" branch was followed exactly:

1. **Process check 1** (before collect-only): `tasklist 2>/dev/null | grep -ic python` -> `0`.
2. **Collect-only** (whole suite): `1554 tests collected in 1.36s`.
3. **Process check 2** (immediately before launch): `tasklist 2>/dev/null | grep -ic python` ->
   `0` again. The run was then launched with the Bash tool's `run_in_background`, the venv
   interpreter, `-m pytest -q -rf --basetemp=.pytest-temp`, output redirected to a log in the
   session scratchpad (never in the repository).
4. **Polled the log** (no foreground sleep) until the background task completed. The verbatim
   final summary line:

   ```
   2 failed, 1552 passed in 322.35s (0:05:22)
   ```

   The failed node IDs, verbatim:

   ```
   FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
   FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
   ```

   This is exactly `{RED-2, RED-3}`, the D2 accepted residual named in the plan's own
   `<interfaces>` block. Neither was re-opened; no other failure appeared.
5. After the process exited, `tasklist` again showed `0`, then `N` was measured:
   `./.venv/Scripts/python.exe -m pytest -q --collect-only tests/test_demo0_*.py
   --basetemp=.pytest-temp` -> `190 tests collected in 0.47s`.
6. **Reconciliation**, two independent paths, both holding:
   - Whole-suite: `passed == collected - 2` -> `1554 - 2 == 1552`.
   - Scoped: `passed == 1362 + N` -> `1362 + 190 == 1552`.
7. Appended `## Round-2 full-suite run` to `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`, carrying the
   developer's reply verbatim, the command (venv interpreter, never bare), both process-check
   outputs, the collected total, the verbatim summary line, the failed node IDs, `N`, both
   arithmetic checks, and the post-run environment measurements below. The append added only new
   content -- the diff against the pre-edit blob shows zero removed content lines (the only `^-`
   line in the diff is the file-header line git always emits); the file carries 0 CR bytes both
   before and after the edit (`core.autocrlf=true` in system config; verified by raw-byte count,
   not `git diff`, per the memory note on this exact hazard).

**Post-run environment checks, all confirmed unchanged from before the run:**

- `tasklist 2>/dev/null | grep -ic python` immediately after the run exited: `0`.
- Protected-worktree baseline: `7` modified tracked / `255` untracked, measured both before and
  after the run -- unchanged.
- Wave 2D fingerprint (the seven named paths, `git diff | git hash-object --stdin`):
  `e3f9c8934335cc865d929552b411ff96fc5b343e` before and after -- unchanged, equal to the
  orchestrator's own stated baseline.
- `../ems/.git/index`: sha256 prefix `49f71b301fef23b9`, `94516` bytes, both before and after --
  unchanged, equal to the orchestrator's own stated baseline. `../ems` was never written; this run
  read it only through the suite's own read-only `../ems`-reading tests.

Neither RED-2 nor RED-3 was re-opened, edited, or re-litigated in this plan.

## Task Commits

1. **Task 2: append the round-2 full-suite section** - `44c7a936be` (docs) --
   `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` gained `## Round-2 full-suite run`, staged and committed
   by explicit path only.

## Files Created/Modified

- `.planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` --
  append-only new section recording the developer's Task 1 ruling and the reconciled round-2
  full-suite run.

## Verification

- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py
  --basetemp=.pytest-temp` (the plan's own Task 2 `<verify>`): `10 passed` -- the appended section
  does not break the 15-row `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` parse.
- Plan `<verification>` (re-run after this SUMMARY's own commit, one process):
  `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py
  tests/test_lint_line_length_regression.py tests/test_portfolio_enforced_claim_gate.py
  --basetemp=.pytest-temp` -- result recorded in the post-SUMMARY self-check below.

## Deviations from Plan

None -- Task 1's checkpoint was genuinely performed and never re-ruled; Task 2 followed the
authorised branch exactly as written, and the reconciliation held on both independent arithmetic
paths with no unexpected failure.

## Known Stubs

None.
