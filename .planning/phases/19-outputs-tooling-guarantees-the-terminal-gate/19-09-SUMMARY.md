---
phase: 19-outputs-tooling-guarantees-the-terminal-gate
plan: 09
subsystem: test-tooling
tags: [close-measurements, full-suite-gate, credential-sweep, pytest-temp, demo0, phase-19, d19-36, d19-37, d19-38]

requires:
  - phase: 19-08
    provides: "19-CLOSE-MEASUREMENTS.md SS A-D (the D17-03/D17-02 re-runs, the regeneration comparison, the committed v2.1 node-ID survival baseline) that this plan's SS E-H are appended after"
  - phase: 16-control-support-matrix
    provides: "16-MATRIX-DECISIONS.md § 11's accepted residual -- the exact two node IDs this plan's D19-36 comparison reconciles against"
provides:
  - "19-CLOSE-MEASUREMENTS.md SS E-H: the pre-gate environment record and pre-registered collection prediction (2435), the developer's verbatim removal ruling, the removal and post-removal precondition re-check, and the phase's one qualifying full-suite run with its D19-36 comparison and verdict"
affects: [gsd-ship, HUMAN_DEMO_0_RECONCILIATION_REVIEW]

actuals:
  tokens: 4524
  tasks: 3
  commits: 3
  plan_head_before: 87b4a3377e9c26c2db3b22bb6d3aa72e63edb3b2

tech-stack:
  added: []
  patterns:
    - "Pre-register a collection-count prediction and commit it before the qualifying run, so a fabricated summary line would be exposed by comparison rather than trusted on its own (T-19-58, T-19-61)"
    - "A developer ruling relayed through the orchestrator's own AskUserQuestion into a continuation executor's dispatch prompt is recorded verbatim with its relay path stated explicitly, never re-ruled and never treated as suspect for its absence from this executor's own transcript (CLAUDE.md 'Relayed checkpoint rulings')"
    - "A failure outside an accepted residual is disclosed and investigated with a targeted per-file re-run, never absorbed into the residual and never 'fixed' by widening the enforcing test's own allowlist"

key-files:
  created: []
  modified:
    - .planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md

key-decisions:
  - "The developer's ruling (two AskUserQuestion selections: remove both .pytest-temp-18 and .pytest-temp-19; leave no python process running) is recorded in section F exactly as relayed, with no interpretation added beyond restating the two selections, and committed before either directory was touched."
  - "The single full-suite run (D19-38) surfaced 3 failed / 2432 passed, not the predicted 2 failed / 2433 passed. Two failures match the accepted residual exactly. The third -- tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository -- is a genuine finding, not a defect in the removal ruling or in .pytest-temp-18/.pytest-temp-19 (both were confirmed absent before the run started). It is caused by .pytest-temp-19-full/, the run's own mandatory --basetemp, which this plan's action text requires the run to create and this section to record as left in place, not removed. The credential sweep's own read-accounting assertion (WR-G09, an exact match against _PINNED_UNREADABLE_PATHS) fails because .pytest-temp-19-full/ contains 45 paths that constant does not name -- not because any credential or key material was found (the offenders == {} assertion, shown as already-executed context in the traceback, is not the line that failed). A targeted per-file re-run with --basetemp=.pytest-temp-19 reproduced the identical failure for the identical reason, confirming it is not a full-suite-collection-order artifact."
  - "The D19-36 verdict is recorded UNMET. Per this plan's prohibitions, the third failure is not added to the accepted residual and the credential sweep's allowlist (_PINNED_UNREADABLE_PATHS, in tests/test_aa4_suite_credential_sweep.py, outside this plan's file list) is not widened. The finding is left for a later plan or the human reviewer."
  - "Per this dispatch's explicit binding orchestrator instruction (\"Do not create or append to .planning/WINDOWS.md or any other file\"), the credential-sweep finding is NOT logged to .planning/WINDOWS.md, even though the general SUMMARY-creation guidance would otherwise call for a 'kind: unmet-truth' entry there. This is recorded plainly in this SUMMARY's Next Phase Readiness section instead, so the finding is not lost -- it is simply not present in the cross-phase ledger."

requirements-completed: []

coverage:
  - id: D1
    description: "The developer's verbatim ruling on which stray .pytest-temp-* directories may be removed is recorded in section F, with its relay path, before any directory is touched"
    requirement: TEST-03
    verification:
      - kind: other
        ref: "19-CLOSE-MEASUREMENTS.md § F (verbatim question text, offered options, and both selections); commit 3d4f762585 precedes commit deef01b49c (the removal) in history"
        status: pass
    human_judgment: false
  - id: D2
    description: "Only the two developer-named directories (.pytest-temp-18, .pytest-temp-19) are removed, each only after its three per-name checks pass; the post-removal precondition (no stray directory, no python process) is re-verified before the run"
    requirement: TEST-03
    verification:
      - kind: integration
        ref: "19-CLOSE-MEASUREMENTS.md § G (verbatim check commands, rm -rf -- EXIT=0 for each, post-removal listing showing only .pytest-temp/ remains, tasklist showing 0 python processes)"
        status: pass
    human_judgment: false
  - id: D3
    description: "Exactly one full-suite run is taken (D19-38), in the background, output outside the repository, never piped, never re-run; its invocation, output path, final summary line, every FAILED line, and a D19-36 comparison with a computed verdict are recorded with the plan's line-anchored markers"
    requirement: TEST-03
    verification:
      - kind: integration
        ref: "Task 3's own verify one-liner (rerun against the committed record after this plan's commits): RAN True, INVOCATIONS 1, OUTPUT_PATHS 1, TIED True, FILE_EXISTS True, FILE_AGREES True, COUNTED True, VERDICT_CONSISTENT True, CR 0, exit 0"
        status: pass
    human_judgment: false
  - id: D4
    description: "The failure outside the accepted residual (the credential sweep's read-accounting assertion) is disclosed and investigated with a targeted per-file re-run, not absorbed into the residual, not fixed by widening the allowlist; the verdict is left UNMET"
    requirement: TEST-03
    verification:
      - kind: integration
        ref: "19-CLOSE-MEASUREMENTS.md § H 'Finding' and 'Targeted per-file investigation' subsections; Task 3 verify's OUTSIDE_RESIDUAL == ['tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository'], D19_36_VERDICT: UNMET"
        status: pass
    human_judgment: true
    rationale: "Whether _PINNED_UNREADABLE_PATHS should eventually be widened to account for a full-suite run's own mandatory basetemp -- and whether that is a defect in the sweep's own design rather than in this plan's execution -- is an engineering judgement for a human reviewer or a later plan, not something this plan's file list or prohibitions permit it to decide."
  - id: D5
    description: "The human review gate (HUMAN_DEMO_0_RECONCILIATION_REVIEW) is recorded as reached and not performed, with no ruling authored or inferred"
    requirement: OUT-04
    verification:
      - kind: integration
        ref: "19-CLOSE-MEASUREMENTS.md § H closing line: 'NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW is reached and not performed; no outcome of it is recorded here.'; Task 3 verify's GATE True"
        status: pass
    human_judgment: false

duration: ~25min (continuation from Task 2; dominated by the single full-suite run's own measured 776.17s / 12m56s)
completed: 2026-09-15
status: complete
---

# Phase 19 Plan 09: Full-Suite Gate -- Developer-Ruled Removal, One Qualifying Run, D19-36 Verdict UNMET Summary

**The phase's single full-suite run (D19-38) is taken and recorded against the pre-registered D19-36/D19-37 prediction: 2432 passed / 3 failed, two of the three failures matching the accepted residual exactly and the third -- the credential sweep's own read-accounting assertion, tripped by the run's own mandatory `.pytest-temp-19-full` basetemp -- disclosed as a genuine finding rather than absorbed, leaving the recorded verdict `UNMET`.**

## Performance

- **Duration:** ~25 min for this continuation (Task 2's checkpoint-record commit through Task 3's
  removal, single full-suite run, investigation, and record commit). The full-suite run itself
  measured 776.17s (12m56s); Task 1 (pre-gate environment record and prediction) was completed and
  committed by a prior dispatch before this continuation began.
- **Completed:** 2026-09-15T02:48:44Z (approx.)
- **Tasks:** 3 (Task 1 committed by the prior dispatch at `b2bde01115`; Tasks 2 and 3 committed by
  this continuation)
- **Files modified:** 1 (`19-CLOSE-MEASUREMENTS.md`, extended across all three tasks)

## Accomplishments

- **Task 2 -- the developer's verbatim removal ruling.** Section F of `19-CLOSE-MEASUREMENTS.md`
  records the developer's two `AskUserQuestion` selections exactly as relayed from the
  orchestrating session, with the relay path stated explicitly per CLAUDE.md's "Relayed checkpoint
  rulings" guidance: approve removal of both `.pytest-temp-18` and `.pytest-temp-19`; leave no
  python process running. This was committed (`3d4f762585`) before either directory was touched,
  so history shows the ruling precedes the removal.
- **Task 3 -- removal, precondition re-check, and the single qualifying run.** Section G records
  the three per-name checks (pattern, `git ls-files` empty, presence in § E's stray list) for both
  approved names, the `rm -rf --` commands (`EXIT=0` each), and the re-run listing/`tasklist`
  commands confirming only the gitignored `.pytest-temp/` remained and 0 python processes were
  running -- the D19-37 precondition was met, so the run proceeded. Free RAM was measured at
  16.97 GB (above the 8 GB floor) before starting. Section H records the one full-suite run,
  started once in the background with the plan's exact command and a `cygpath -m` output path
  outside the repository, polled for its `EXIT=` line without re-launching. Result: `3 failed,
  2432 passed in 776.17s (0:12:56)`, `EXIT=1`. The derived collected total (passed + failed =
  2435) matches § E's pre-registered `PREGATE_COLLECTED` prediction exactly. Two of the three
  `FAILED` node IDs are exactly the two accepted-residual IDs from `16-MATRIX-DECISIONS.md` § 11.
  The third, `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`,
  is not in the residual -- a genuine finding, investigated with a targeted per-file re-run
  (`--basetemp=.pytest-temp-19`, never re-running the full suite) that reproduced the identical
  failure for the identical reason: the credential sweep's exact-match assertion against
  `_PINNED_UNREADABLE_PATHS` newly found 45 unaccounted-for paths, all under
  `.pytest-temp-19-full/` -- the single run's own mandatory basetemp, which this plan requires to
  be left in place, not removed. No credential or key material was found (`offenders == {}` is not
  the failing assertion). The verdict is recorded `D19_36_VERDICT: UNMET`, with the reason stated
  in full; nothing was added to the residual and nothing was widened. Section H closes with the
  required statement that `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW` is reached and not
  performed, with no outcome recorded.

## Task Commits

Task 1 was committed by a prior dispatch before this continuation began:

1. **Task 1: Pre-gate environment record and the pre-registered prediction** - `b2bde01115` (docs)

This continuation's commits:

2. **Task 2: Developer ruling recorded verbatim (D19-37)** - `3d4f762585` (docs)
3. **Task 3: Removal, precondition re-check, the single full-suite run, D19-36 comparison** -
   `deef01b49c` (docs)

_Note: all three tasks are `type="auto"`/`type="checkpoint:human-verify"` doc-only tasks (this plan
is `type: execute`, not `type: tdd`), so each carries a single `docs` commit rather than a
RED/GREEN split, matching this plan's own instruction to write, check and commit each section in
one pass._

## Files Created/Modified

- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md` --
  extended with § F (developer ruling), § G (removal and post-check), § H (the run, the D19-36
  comparison, and the credential-sweep finding)

## Decisions Made

See `key-decisions` in the frontmatter for the three decisions made during this continuation: the
verbatim ruling record, the credential-sweep finding's cause and disposition, and the explicit
non-write to `.planning/WINDOWS.md` per this dispatch's binding instruction.

## Deviations from Plan

None — plan executed exactly as written. The credential-sweep finding recorded in § H is not a
deviation: this task's own action text explicitly anticipates and instructs exactly this outcome
("Any failure outside the residual is a finding... record what they show, and leave the verdict
UNMET"), and it was handled precisely that way — disclosed, investigated, never absorbed, never
fixed by widening anything.

One departure from the general SUMMARY-creation template is worth naming explicitly, though it is
compliance with a binding instruction rather than a deviation from the plan: this dispatch's
orchestrator notes state "Do not create or append to `.planning/WINDOWS.md` or any other file,"
which is more specific than the general guidance to log every disclosed finding there. Per that
explicit, narrower instruction, the credential-sweep finding is recorded only in
`19-CLOSE-MEASUREMENTS.md` § H and in this SUMMARY, not in `.planning/WINDOWS.md`.

## Issues Encountered

- **The full-suite run's own required `--basetemp=.pytest-temp-19-full` directory tripped the
  credential sweep's exact-match unreadable-path assertion**, producing a third failure beyond the
  two accepted-residual IDs. Resolved by investigating with a targeted per-file re-run (confirming
  the same cause reproduces in isolation), recording the finding in full in § H, and leaving the
  verdict `UNMET` rather than absorbing the failure into the residual or widening
  `_PINNED_UNREADABLE_PATHS` (which is outside this plan's file list and prohibited by this plan's
  own prohibitions in any case).
- None beyond the item above; no auto-fix deviations occurred, and none of Rules 1-3 applied to
  this doc-only plan.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- Sections E-H of `19-CLOSE-MEASUREMENTS.md` all exist, each with its own task-level verify already
  re-run and recorded as passing.
- **The D19-36 verdict is `UNMET`, not `MET`.** `requirements-completed` is left empty in this
  SUMMARY's frontmatter accordingly: this plan's own substantive criterion (passed at least 1305,
  every failure within the two accepted-residual IDs) did not hold on the measured run, because of
  the credential-sweep finding above. `TEST-03` is therefore **not** claimed complete by this
  SUMMARY. No `requirements.mark-complete` call was made (this dispatch's binding instruction
  forbids it in any case).
- **Open, visible finding for a later plan or the human reviewer (not logged to
  `.planning/WINDOWS.md` per this dispatch's explicit binding instruction against writing to any
  file other than `19-CLOSE-MEASUREMENTS.md` and this SUMMARY):**
  `tests/test_aa4_suite_credential_sweep.py`'s `_PINNED_UNREADABLE_PATHS` constant does not account
  for a full-suite run's own mandatory `--basetemp=.pytest-temp-19-full` directory. Any future
  full-suite run that follows this plan's exact command will keep tripping the same read-accounting
  assertion unless that allowlist is deliberately, reasonably widened in a later plan — named here,
  not acted on, since widening it is outside this plan's file list and prohibited by this plan's own
  prohibitions.
- `.pytest-temp-19-full/` (the run's own basetemp) and the gitignored `.pytest-temp/` remain on
  disk, as this plan's action text requires; neither was removed. No directory beyond
  `.pytest-temp-18`/`.pytest-temp-19` was ever removed, and no directory the developer did not name
  was touched.
- No `state.*` helper, `roadmap.*` mutator, `requirements.mark-complete`, or `phase.complete` was
  called; `.planning/STATE.md`, `.planning/ROADMAP.md`, and `.planning/REQUIREMENTS.md` were not
  touched by this plan, per this dispatch's explicit instruction.
- No pytest result was judged from a piped command's exit code; pass/fail came from pytest's own
  summary line, read from the output file, in every case (the full-suite run and the targeted
  per-file investigation alike).
- No `git clean`, `reset`, `stash`, `checkout --`, or `restore` was used at any point. The only
  directories removed were the two the developer named, each only after its three checks passed.
- No checkpoint was auto-approved; Task 2's checkpoint was ruled on by the developer via the
  orchestrator's own `AskUserQuestion`, relayed into this continuation's dispatch prompt and
  recorded verbatim, never re-ruled or authored by this executor.
- No python process and no pytest run was left in flight at the end of this plan's execution
  (confirmed via `tasklist` immediately before writing this SUMMARY).

## Self-Check: PASSED

- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md` FOUND
- Commit `b2bde01115` FOUND in `git log --oneline --all` (Task 1, prior dispatch)
- Commit `3d4f762585` FOUND in `git log --oneline --all` (Task 2, this continuation)
- Commit `deef01b49c` FOUND in `git log --oneline --all` (Task 3, this continuation)
- `git show --name-status --format= HEAD~1` (Task 2) lists exactly
  `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CLOSE-MEASUREMENTS.md`, no
  deletions; `git show --name-status --format= HEAD` (Task 3) lists exactly the same single file,
  no deletions
- `git status --porcelain --untracked-files=no` after both commits differs from the pre-continuation
  snapshot only by the record file — confirmed, both times
- CR bytes confirmed 0 in `19-CLOSE-MEASUREMENTS.md` after both commits (measured with Python
  `read_bytes().count(b'\r')`)
- Task 3's own verify one-liner re-run against the committed record: `RAN True`, `GATE True`,
  `CR 0`, `INVOCATIONS 1`, `OUTPUT_PATHS 1`, `OUTSIDE_REPO True`, `TIED True`, `FILE_EXISTS True`,
  `FILE_AGREES True`, `COUNTED True`, `EXPECTED_VERDICT UNMET`, `VERDICTS ['UNMET']`,
  `VERDICT_CONSISTENT True` — exit 0
- `git rev-list --count 87b4a3377e..HEAD` = 3, matching the three task commits named above
  (`plan_head_before: 87b4a3377e9c26c2db3b22bb6d3aa72e63edb3b2` in this SUMMARY's frontmatter)
- No python process running and no pytest run in flight at completion (`tasklist //FI "IMAGENAME eq
  python.exe" //NH` returned "No tasks are running which match the specified criteria")
- `.planning/STATE.md`, `.planning/ROADMAP.md`, `.planning/REQUIREMENTS.md` unmodified by this plan
  (no `git status --short` entry for any of the three)

---
*Phase: 19-outputs-tooling-guarantees-the-terminal-gate*
*Completed: 2026-09-15*
