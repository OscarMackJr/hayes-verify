---
phase: 15-authority-resolution-discovery
plan: 17
subsystem: governance
tags: [gap-closure, disposition-record, checkpoint, full-suite-verification, phase-close]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "15-REVIEW.md's 28 findings, and every named test plans 15-10..15-16 shipped to close them"
provides:
  - "15-REVIEW-DISPOSITIONS.md -- the standalone, AST-resolvable disposition record over all 28 findings"
  - "tests/test_demo0_review_dispositions.py -- coverage, resolvability and immutability gates over the disposition record"
  - "A resolved answer to whether OF-9/OF-10/OF-11's process gaps left any finding open (none did)"
  - "The phase's second and final full-suite verification: 2 failed (RED-2/RED-3, D2 accepted residual), 1509 passed"
affects: [16-authority-matrix-and-eligibility, any-phase-close-verification-of-phase-15]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Five-column disposition table (| ID | Severity | Disposition | Enforcing check or reason | Closing plan |), a variant of 13-REVIEW-DISPOSITIONS.md's three-column shape chosen because 15-REVIEW.md gives each finding its own heading rather than a per-plan threat-register row, so severity has to live on the disposition row"
    - "AST-based citation resolution (ast.parse + module-level FunctionDef lookup), copied from tests/test_portfolio_envelope_boundary_agreement.py's _collected_test_function_names rather than re-derived, per this repository's import-don't-copy discipline applied at the pattern level"
    - "Neutralised-control non-vacuity probe (repository override 7's sanctioned fallback) run as a throwaway, never-committed script to prove a writer's refusal check is not vacuous, without editing any tracked file"

key-files:
  created:
    - tests/test_demo0_review_dispositions.py
    - .planning/phases/15-authority-resolution-discovery/15-REVIEW-DISPOSITIONS.md
  modified:
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "IN-01 (OF-11's flagged gap) closed by adding a neutralised-control probe rather than disposing it as an open gap -- the probe (never committed) shows write_authority_record's real code refuses a schema-invalid record while a validation-stripped re-implementation writes it, proving the committed test's raise is not vacuous"
  - "CR-06's disposition stays closed despite OF-9's RED-quality finding, because the correction (aa7df35db3) already replaced the API-shape REDs with genuine behavioural ones before this plan ran; the row names the correction rather than treating it as unresolved"
  - "All 28 findings dispositioned closed; none required corrected or accept -- every finding this phase's own review raised now has a named, tree-resolvable enforcing check"

requirements-completed: [AUTH-01, AUTH-02, AUTH-03, AUTH-04]

duration: "~2h (Task 1 construction/verification, Task 2 pre-authorised, Task 3's full-suite run 229.55s plus wait time)"
completed: 2026-09-10
---

# Phase 15 Plan 17: Review Disposition Record + Full-Suite Gap-Closure Verification Summary

**Wrote the standalone, AST-resolvable disposition record over all 28 of `15-REVIEW.md`'s findings
(28 `closed`, 0 `corrected`, 0 `accept`), added a neutralised-control probe closing OF-11's IN-01
gap, and ran the phase's developer-authorised second and final full-suite verification: 2 failed
(RED-2/RED-3, the D2 accepted residual) / 1509 passed, reconciled two independent ways.**

## Performance

- **Duration:** ~2h wall time (Task 1's construction, RED capture, and two self-corrections; Task
  2 pre-authorised, no wait; Task 3's background run itself 229.55s, plus poll/wait overhead)
- **Tasks:** 3/3 completed (Task 1 auto/TDD, Task 2 a pre-authorised checkpoint, Task 3 auto)
- **Files modified:** 2 created (`tests/test_demo0_review_dispositions.py`,
  `15-REVIEW-DISPOSITIONS.md`), 1 appended (`15-GAP-RED-OBSERVATIONS.md`, append-only)

## Task 2 -- Checkpoint Status

**Task 2 (`checkpoint:human-verify gate="blocking"`) was authorised by the developer, relayed
verbatim by the orchestrator, before this plan began executing.** The developer's response --
obtained in a genuine user turn in the orchestrator's own session on 2026-09-10 -- is quoted in
full in `15-17-REVIEW-DISPOSITIONS.md`'s own "Gap-closure full-suite run" section:

> "authorize the second full-suite run when 15-17 asks"

Provenance: `15-17-budget-authorisation-provenance.md` (session scratchpad) and `.planning/
STATE.md`'s Decisions list (commit `7b8d7045c2`) -- both cited by reference, not restated more
broadly than given. This executor did not ask again, did not infer the ruling, and did not
author any part of it; the checkpoint's own `<verify>` (asserting no `## Gap-closure full-suite
run` section existed until the ruling was in hand) was confirmed true before Task 3 began, then
confirmed false (the section now exists) only after Task 3 completed and committed.

## Accomplishments

- **All 28 findings dispositioned, `closed`, each citing a `tests/<file>.py::<name>` AST-resolved
  by `_defines_test`.** `15-REVIEW-DISPOSITIONS.md` follows `13-REVIEW-DISPOSITIONS.md`'s
  precedent with a five-column table (`| ID | Severity | Disposition | Enforcing check or reason |
  Closing plan |`), a "fact a reader must not have to discover" section stating the six CRITICAL
  findings plainly (including that CR-01's write capability never fired against the real `../ems`
  worktree during gap-closure, per the orchestrator's own unchanged-index stat), an OF-1..OF-11
  leads section, D15-19 referenced by ID only, and the `GC-` re-review-path rule.
- **`tests/test_demo0_review_dispositions.py`'s four tests** (`test_every_review_finding_is_
  dispositioned_exactly_once`, `test_every_closed_disposition_names_a_test_that_exists`,
  `test_the_original_review_is_byte_unchanged_since_its_commit`,
  `test_the_disposition_parser_reports_a_missing_and_an_undeclared_row`) were RED-captured against
  the tree before the document existed, then driven green. **Correction disclosed against the
  plan's own Step B narrative:** only 2 of the 4 tests failed at that point, not 3 --
  `test_the_original_review_is_byte_unchanged_since_its_commit` passes today (as the plan's own
  parenthetical separately states), and `test_the_disposition_parser_reports_a_missing_and_an_
  undeclared_row` is self-contained (synthetic in-test tables only) and was already correct as
  written in Step A, so it never depended on the document's existence. Verbatim RED, and this
  correction, are recorded in `15-GAP-RED-OBSERVATIONS.md` § Plan 15-17.
- **The immutability test's non-vacuity proven in process** (Step C): a one-byte-mutated copy of
  `15-REVIEW.md`, hashed the same way the test does, produces a different blob hash than the
  committed one -- confirming the test would genuinely fail against a mutated file, never
  committed, tracked file untouched throughout.
- **OF-11's IN-01 gap closed with a neutralised-control probe**, per the dispatch's explicit
  either/or instruction. A throwaway, never-committed harness ran a real invalidated authority
  record through both the genuine `write_authority_record` (refuses, writes nothing) and a local
  validation-stripped re-implementation (writes the invalid record to disk) -- proving the
  committed test's `AuthorityRecordInvalidError` raise is not vacuous. Full transcript in
  `15-GAP-RED-OBSERVATIONS.md` § Plan 15-17. `git diff --quiet` on both
  `src/hayes_verify/demo0_authority_record.py` and `tests/test_demo0_authority_record.py` held
  before and after.
- **OF-9 and OF-10 recorded honestly, neither reopening anything.** OF-9 (CR-06's first three REDs
  were API-shape only) is disclosed with its own correction (`aa7df35db3`) already landed before
  this plan ran; CR-06's row stays `closed`. OF-10 (an unstated schema-restore method in plan
  `15-15`) is recorded as a standing process observation with no action required -- no protected
  path was involved and the append-only RED file's prefix was confirmed byte-exact.
- **Task 3: the developer-authorised full-suite run, executed and reconciled.** `tasklist`
  confirmed `0` python processes twice (before collect-only, and immediately before the
  backgrounded launch); collect-only measured `1511 tests collected`; the run itself completed in
  `229.55s` with verbatim final line `2 failed, 1509 passed in 229.55s (0:03:49)`; the two failed
  node IDs are exactly RED-2 and RED-3 (the D2 accepted residual), never re-opened. Reconciled two
  independent ways: `1511 - 2 == 1509` (whole-suite), and `1362 + 147 == 1509` (`147` a separate
  scoped `--collect-only` count of `tests/test_demo0_*.py` alone, run only after the full run had
  fully exited). No failure other than RED-2/RED-3 appeared.
- **Post-run environment unchanged:** `tasklist` `0` after the run exited; protected-worktree
  baseline `7` modified tracked / `255` untracked, unchanged before and after every commit in this
  plan; Wave 2D fingerprint `e3f9c8934335cc865d929552b411ff96fc5b343e`, equal at plan start and
  plan end (and to every prior gap-closure plan in this wave); `../ems/.git/index` `94516` bytes,
  sha256 prefix `49f71b301fef23b9`, `mtime` `2026-08-17 11:25:14.26 -0400`, unchanged.

## Task Commits

1. **Task 1, RED** -- `16528572d0` -- `test(15-17): add failing coverage/resolvability/immutability
   gates over the disposition record`
2. **Task 1, GREEN** -- `94c3c8ac0b` -- `docs(15-17): write the standalone disposition record over
   15-REVIEW.md's 28 findings`
3. **Task 1, self-caught fix** -- `887a868ae5` -- `fix(15-17): remove the disposition record's own
   premature Gap-closure full-suite run heading` (the Step D draft's placeholder text quoted the
   literal heading Task 2's own `<verify>` greps for, tripping its own precondition; reworded, no
   behavioural change to the table)
4. **Task 2** -- no commit (a pre-authorised ruling only; see "Task 2 -- Checkpoint Status" above)
5. **Task 3** -- `3be830fedf` -- `docs(15-17): record Task 2's developer authorisation and Task 3's
   full-suite reconciliation`

**Plan metadata:** this SUMMARY, committed separately below. `STATE.md`/`ROADMAP.md`/
`REQUIREMENTS.md` are orchestrator-owned per repository override 1 and are NOT touched by this
executor.

## Files Created/Modified

- `tests/test_demo0_review_dispositions.py` -- four tests plus `_review_ids`, `_disposition_rows`,
  `_citations`, `_defines_test`, `_id_gap`, `_synthetic_table` helpers; ruff-clean; no line over
  100 columns.
- `.planning/phases/15-authority-resolution-discovery/15-REVIEW-DISPOSITIONS.md` -- created; the
  full 28-row disposition table, the "fact a reader must not have to discover" section, the
  OF-1..OF-11 leads section, D15-19 by reference, the `GC-` re-review rule, and the "Gap-closure
  full-suite run" section (Task 3).
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- appended
  `## Plan 15-17` (Task 1's RED capture and its disclosed correction, the immutability non-vacuity
  probe, and the IN-01 neutralised-control probe); append-only, no other plan's section touched.

## Disposition Tally

**28 findings, all `closed`. 0 `corrected`. 0 `accept`.** Every finding `15-REVIEW.md` raised now
has at least one named, `ast.parse`-resolved test citation in `15-REVIEW-DISPOSITIONS.md`, confirmed
by `tests/test_demo0_review_dispositions.py::test_every_closed_disposition_names_a_test_that_exists`.
Breakdown by severity: 6 CRITICAL (`CR-01`..`CR-06`), 15 WARNING (`WR-01`..`WR-15`), 7 INFO
(`IN-01`..`IN-07`), all `closed`.

## Full-Suite Reconciliation (Task 3)

- **Command:** `./.venv/Scripts/python.exe -m pytest -q -rf --basetemp=.pytest-temp` (venv
  interpreter, backgrounded).
- **Pre-launch process checks (T-15-246):** `tasklist 2>/dev/null | grep -ic python` -> `0`
  (before collect-only) and `0` (immediately before launch).
- **Collect-only total:** `1511 tests collected in 0.77s`.
- **Verbatim final line:** `2 failed, 1509 passed in 229.55s (0:03:49)`.
- **Failed node IDs, verbatim:**
  - `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` (RED-2, D2 accepted residual)
  - `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` (RED-3, D2 accepted residual)
- **Reconciliation:** `1511 - 2 == 1509` (whole-suite); `1362 + 147 == 1509` where `147` is a
  separate, targeted `tests/test_demo0_*.py` collect-only count taken after the full run had
  fully exited (`tasklist` confirmed `0` first). Both hold. No failure other than RED-2/RED-3
  appeared; neither was re-opened.
- **Standing evidence updated:** this run (`2 failed, 1509 passed`) supersedes plan `15-09`'s
  budgeted run (`3 failed, 1446 passed` at `3bf8c96426`) as Phase 15's full-suite evidence. This is
  the phase's only second full-suite run; no third is authorised by this record.

## Decisions Made

See `key-decisions` in the frontmatter above: IN-01 closed via a neutralised-control probe rather
than left open; CR-06 stays closed despite OF-9's process finding because the correction already
landed; all 28 findings dispositioned closed, none corrected/accept.

## Deviations from Plan

### Disclosed, not auto-fixed

**1. [Process correction, self-caught] Step D's placeholder text tripped Task 2's own precondition
check.** The disposition document's original draft (committed in `94c3c8ac0b`) included a
placeholder heading text that literally quoted `## Gap-closure full-suite run` before Task 2 had
run, which is exactly the string Task 2's own `<verify>` command greps for to confirm the section
does not yet exist. Caught before Task 2 began; corrected in `887a868ae5` by rewording the
placeholder without quoting the literal heading. No behavioural change to the 28-row table.

**2. [Disclosed against the plan's own narrative] Step B's RED capture differs from the plan's
literal wording.** The plan's Step B text reads "the three document tests fail because the
document is absent." Only 2 of 4 failed at that point -- see "Accomplishments" above and
`15-GAP-RED-OBSERVATIONS.md` § Plan 15-17 for the full disclosure and the isolated re-run
confirming the fourth test's own non-vacuity was never in question.

No Rule 1/2/3 bug-fixes were required in production code (this plan touches no `src/` file). No
Rule 4 architectural questions arose. No authentication gates were encountered.

## Measured Environment State

- Protected-worktree baseline (`git status --short`): `7` modified tracked / `255` untracked at
  plan start, and after every commit in this plan (confirmed after Task 1's three commits, and
  again after Task 3's commit and the full-suite run).
- Wave 2D fingerprint: `e3f9c8934335cc865d929552b411ff96fc5b343e` at plan start and plan end
  (equal, matching every prior gap-closure plan `15-10`..`15-16`).
- `../ems/.git/index`: `94516` bytes, sha256 prefix `49f71b301fef23b9`,
  `mtime_ns 1786980314260298200` (`2026-08-17 11:25:14.26 -0400`) -- unchanged; never read or
  written directly by this plan, and re-confirmed unchanged after the full-suite run (whose own
  `../ems`-reading tests are all read-only per CR-01's fix, plan `15-10`).
- `git diff --diff-filter=D --name-only` across every commit in this plan: empty; no unexpected
  deletions.

## Threat Flags

None. This plan creates two new files (a governance test and a documentation record) and appends
to an existing append-only tracking document. No new network endpoint, auth path, file-access
pattern, or schema change at a trust boundary was introduced.

## Known Stubs

None -- no placeholder data, hardcoded empty values, or unwired components were introduced.

## Self-Check: PASSED

- `tests/test_demo0_review_dispositions.py` -- FOUND, contains
  `def test_every_review_finding_is_dispositioned_exactly_once`
- `.planning/phases/15-authority-resolution-discovery/15-REVIEW-DISPOSITIONS.md` -- FOUND,
  contains `| CR-01 |` and `## Gap-closure full-suite run`
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND,
  contains `## Plan 15-17`
- Commit `16528572d0` -- present in `git log --oneline`
- Commit `94c3c8ac0b` -- present in `git log --oneline`
- Commit `887a868ae5` -- present in `git log --oneline`
- Commit `3be830fedf` -- present in `git log --oneline`

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- All 28 of Phase 15's own review findings are now dispositioned `closed` with resolvable citations,
  and the phase's full-suite evidence is current (`2 failed, 1509 passed`, both failures the
  pre-existing D2 accepted residual).
- Any further code review of Phase 15's gap-closure surface is directed to
  `15-REVIEW-GAPCLOSURE.md` with a `GC-` prefix; `15-REVIEW.md` itself stays byte-unchanged, proven
  by a standing test rather than an assumption.
- This is the final plan of the gap-closure wave (`15-10`..`15-17`). Phase-level completion
  (STATE.md/ROADMAP.md/REQUIREMENTS.md updates, phase-end `PROJECT.md` amendment for OF-3's
  disclosed carry-forward) is the orchestrator's own next step, not this executor's.

---
*Phase: 15-authority-resolution-discovery*
*Plan: 17*
*Completed: 2026-09-10*
