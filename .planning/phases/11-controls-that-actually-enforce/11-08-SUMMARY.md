---
phase: 11-controls-that-actually-enforce
plan: 08
subsystem: governance
tags: [decision-record, validation-contract, phase-9-reconciliation, control-02, control-03, phase-close]

# Dependency graph
requires:
  - phase: 11-controls-that-actually-enforce
    provides: "11-06's CONTROL-02 canonical statement in stream_identity_authority.py's module docstring; 11-07's completed CONTROL-03 real-surface sweep; 11-01 through 11-07's per-plan decisions and dispositions"
provides:
  - "09-CONTEXT.md:391-394 and 09-02-PLAN.md:110-118 reconciled to agree with each other and with stream_identity_authority.py's canonical docstring"
  - "11-CONTROL-DECISIONS.md: the standalone disclosure of D11-07's two Phase 9 edits, every Claude's-Discretion choice this phase made, and five accepted limits"
  - "11-VALIDATION.md completed: 20-row Per-Task Verification Map, all 10 non-vacuity controls mapped to named tests, Validation Sign-Off evidenced, nyquist_compliant: true"
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Governance-sensitive edit to a shipped prior-phase document, bounded to exactly two named passages and disclosed in a standalone decision record, following 10-BOUNDARY-DECISIONS.md's precedent shape"
    - "Side-by-side prose-agreement verification recorded as an agent code inspection, explicitly distinguished from and never presented as a human checkpoint ruling"

key-files:
  created:
    - .planning/phases/11-controls-that-actually-enforce/11-CONTROL-DECISIONS.md
    - .planning/phases/11-controls-that-actually-enforce/11-08-SUMMARY.md
  modified:
    - .planning/phases/09-coverage-matrix-portfolio-certification-gate/09-CONTEXT.md
    - .planning/phases/09-coverage-matrix-portfolio-certification-gate/09-02-PLAN.md
    - .planning/phases/11-controls-that-actually-enforce/11-VALIDATION.md

key-decisions:
  - "D11-07 executed exactly as locked: both Phase 9 passages rewritten in place, disclosed in a standalone decision record; no checkpoint record touched; no ruling authored, inferred, or recorded"
  - "11-VALIDATION.md's nyquist_compliant: true is set on disclosed evidence (the orchestrator's own pre-verification, the phase's last complete full-suite run at 11-07, and this plan's own markdown-only edit surface) rather than a fresh full-suite run, per this plan's own explicit executor instruction not to run the full suite -- documented in full in the Sign-Off item itself so a later reader is never misled into thinking this plan reproduced it"
  - "REQUIREMENTS.md checkboxes for CONTROL-01/02/03 were NOT ticked by this plan, per the phase's own non-negotiable invariant #5 -- left to the orchestrator's phase-close assessment against the three ROADMAP success criteria"

patterns-established: []

requirements-completed: []
# Per this plan's own non-negotiable invariant #5: CONTROL-01 is carried by 11-01/11-05/11-06/11-08;
# CONTROL-02 by 11-06/11-08; CONTROL-03 by 11-02 through 11-07. This is the last plan of the phase,
# but the checkbox tick (if warranted) belongs to the orchestrator's phase-close assessment, not to
# this plan. gsd-sdk query requirements.mark-complete was not run.

# Metrics
duration: ~70min
completed: 2026-09-05
---

# Phase 11 Plan 08: CONTROL-02 Reconciliation, Decision Record, and Validation Close-Out Summary

**Reconciled the two contradictory Phase 9 passages CONTROL-02 names, disclosed both edits in a standalone `11-CONTROL-DECISIONS.md` following Phase 10's precedent, and completed `11-VALIDATION.md`'s validation contract with a 20-row Per-Task Verification Map and an evidenced Sign-Off -- without re-running the full suite, per this plan's own explicit executor instruction, and without touching any checkpoint record.**

## Performance

- **Duration:** ~70 min
- **Completed:** 2026-09-05T03:36:26Z
- **Tasks:** 3
- **Files modified:** 3 (`09-CONTEXT.md`, `09-02-PLAN.md`, `11-VALIDATION.md`); 1 file created (`11-CONTROL-DECISIONS.md`)

## Accomplishments

- **Task 1** rewrote exactly two Phase 9 passages so both agree with each other and with
  `stream_identity_authority.py`'s canonical docstring (D11-06): `09-CONTEXT.md:391-394` no longer
  implies production consumption of `evaluate_claim`, and `09-02-PLAN.md`'s Assumption A3's wiring
  sentence is sharpened to name the D11-08 absence pin. Both edits cite by `module::test_name`, never
  by line number. Bounded-scope proof: `git diff --stat` over the Phase 9 directory lists exactly 2
  files; `git diff ... | grep -ci "checkpoint\|approved\|ruling"` prints `0`; no checkpoint record was
  opened, read, or touched.
- **Task 2** created `.planning/phases/11-controls-that-actually-enforce/11-CONTROL-DECISIONS.md`,
  disclosing D11-07's two Phase 9 edits with full before/after quotes, every Claude's-Discretion
  choice this phase made (marker spelling, the frozen ten-stem vocabulary and its disclosed
  `pinned`/`checked` exclusion, no-exemption-logic, the per-hit disposition summary), the D11-03
  leg-3 strengthening-not-widening distinction, five accepted limits with rationale (including a
  corrected `REASON_PREFIX_BY_STREAM` line-citation), and seven named tests -- every one confirmed to
  resolve against the real collected test surface -- that keep this phase's corrected claims true
  going forward.
- **Task 3** replaced `11-VALIDATION.md`'s four seed `TBD` rows with a 20-row Per-Task Verification
  Map (one row per real task across all 8 plans), annotated all 10 § *Non-Vacuity Controls* rows with
  their discharging test and shipping plan, marked Wave 0 Requirements and Manual-Only Verifications
  performed (recording the side-by-side reading and its three confirmations), and completed the
  Validation Sign-Off -- setting `nyquist_compliant: true` on a disclosed evidentiary basis rather
  than a fresh full-suite run this plan was explicitly instructed not to perform.

## Task Commits

Each task was committed atomically:

1. **Task 1: Reconcile the two Phase 9 passages** -- `8b41f979d4` (docs)
2. **Task 2: Write the Phase 11 decision record** -- `f96a984ced` (docs)
3. **Task 3: Complete the validation contract and confirm the phase-close invariants** -- `33b9cf1dc5` (docs)

**Plan metadata:** committed separately below, alongside STATE.md/ROADMAP.md updates.

## The Side-By-Side Reading (ROADMAP criterion 2, performed as an agent code inspection)

**Passage 1 -- `09-CONTEXT.md:391-394`, before:**
```
- `src/hayes_verify/stream_identity_authority.py` -- **the precedent D9-12 follows verbatim.** Its
  four `CLAIM_*` constants and the docstring paragraph at `:66-69` explaining why they are not
  `PORT_`-prefixed. `Claim`, `Verdict`, `derive_authority_stream`, `evaluate_claim` -- Phase 9's gate
  consumes this predicate rather than reimplementing it (D8-10)
```

**Passage 1, after:**
```
- `src/hayes_verify/stream_identity_authority.py` -- **the precedent D9-12 follows verbatim.** Its
  four `CLAIM_*` constants and the docstring paragraph at `:66-69` explaining why they are not
  `PORT_`-prefixed. `Claim`, `Verdict`, `derive_authority_stream`, `evaluate_claim` -- `evaluate_claim`
  is consumed at the test tier only, by
  `tests/test_portfolio_certification_gate.py::test_no_certification_refusal_rests_on_another_streams_authority`;
  no production module calls it, and `stream_identity_authority.py`'s own module docstring is this
  claim's canonical, up-to-date statement, naming the production protection that runs instead.
  *(Corrected by plan 11-08, D11-07 -- ...)*
```

**Passage 2 -- `09-02-PLAN.md:110-118`, Assumption A3's wiring sentence, before:**
```
D8-10's predicate (`evaluate_claim` / `derive_authority_stream`) is
still consumed rather than reimplemented -- at the test tier, in plan 09-05, where it is used to
assert that no certification refusal rests on another stream's authority.
```

**Passage 2, after:**
```
D8-10's predicate (`evaluate_claim` / `derive_authority_stream`) is
consumed at the test tier only -- in plan 09-05, by
`tests/test_portfolio_certification_gate.py::test_no_certification_refusal_rests_on_another_streams_authority`
-- and no production module under `src/hayes_verify/` imports or calls `stream_identity_authority`,
pinned by
`tests/test_stream_identity_authority.py::test_no_production_module_imports_the_stream_identity_authority`
(plan 11-06). `stream_identity_authority.py`'s own module docstring is this claim's canonical
statement. *(Clarified by plan 11-08, D11-07 -- A3's recorded decision, duplicate-then-cross-check,
is unchanged.)*
```

**Three confirmations, read side by side, after the rewrite:**

1. **Neither passage asserts production consumption of `evaluate_claim`.** Both now say the
   predicate is consumed at the test tier only, and both name the same test.
2. **Both point at the same canonical statement** -- `stream_identity_authority.py`'s own module
   docstring, which carries CONTROL-02's canonical paragraph (written by plan 11-06).
3. **Both name the same enforcing test** --
   `tests/test_portfolio_certification_gate.py::test_no_certification_refusal_rests_on_another_streams_authority`.

This is an agent code inspection, explicitly not a human checkpoint ruling. No human ruling was
sought, authored, or recorded for this reconciliation -- per CLAUDE.md § *Human checkpoints* and
this plan's own non-negotiable invariant #4.

## No-Collateral-Change Proof (T-11-08-a, T-11-08-b)

```
git diff --stat -- .planning/phases/09-coverage-matrix-portfolio-certification-gate/
```
→ exactly 2 files, `09-02-PLAN.md` and `09-CONTEXT.md`, 16 insertions, 4 deletions (confirmed both
immediately after editing and again against the committed diff `8b41f979d4~1..8b41f979d4`).

```
git diff -- .planning/phases/09-coverage-matrix-portfolio-certification-gate/ | grep -ci "checkpoint\|approved\|ruling"
```
→ `0`.

```
git status --porcelain=v1 -- .planning/phases/09-coverage-matrix-portfolio-certification-gate/ | wc -l
```
→ `2`.

```
git diff -- .planning/phases/09-coverage-matrix-portfolio-certification-gate/ | grep -E "^\+" | grep -cE "\.py:[0-9]+"
```
→ `0` -- both new citations are by `module::test_name`, never by line number.

**No checkpoint record was read, rewritten, re-ruled, or re-verified anywhere in this phase.** Plan
11-08's own scope was bounded to exactly these two passages; no other line in either file, and no
other Phase 9 file, was opened for editing.

## Test-Resolution Sweeps (Task 2 and Task 3 acceptance criteria)

Both run with the same helper, `_collected_test_function_names` imported bare from
`tests/test_portfolio_envelope_boundary_agreement.py`:

- Over `11-CONTROL-DECISIONS.md`: every `tests/<file>.py::<test_name>` citation resolves -- `[]`.
- Over `11-VALIDATION.md`: every `tests/<file>.py::<test_name>` citation resolves -- `[]`.

## Worktree Invariant (T-1-11)

Verified directly before Task 3 began and again after the final commit:
`git status --porcelain=v1 | grep -c "^ M"` → `7`; `| grep -c "^??"` → `249`. Both match the phase's
own baseline exactly. No Wave 2D path was touched by any of this plan's three commits.

## Full-Suite Disclosure (per this plan's explicit executor instruction)

This plan's own prompt instructed: **"DO NOT RUN THE FULL TEST SUITE. The orchestrator has just
verified it independently ... and will run the complete suite itself as the phase-close gate after
you finish."** This plan honoured that instruction and did not run
`./.venv/Scripts/python.exe -m pytest -q`. `11-VALIDATION.md`'s own Validation Sign-Off item records
the full disclosed evidentiary basis for setting `nyquist_compliant: true` without a fresh run:

1. The orchestrator's own reported pre-check: "118 passed across this phase's files and the two
   previously-flaky ones; a full run reached 89% with zero failures."
2. The phase's own most recent complete full-suite run, `11-07-SUMMARY.md` § *Full-Suite Runs*:
   two consecutive runs, each `1281 passed` + 1 environmentally-explained failure (a real-git
   subprocess timeout and a real-object-store read, in files this phase never modified, each passing
   cleanly in isolation), both agreeing at `1282` total (the `1280` baseline going into 11-07, plus
   its own 2 new tests).
3. This plan's own three commits touch four markdown files and zero `.py` files -- no mechanism
   exists by which plan 11-08 could itself introduce a test failure.

This is disclosed as an evidentiary basis, not a fresh reproduction. `11-VALIDATION.md` states
explicitly that if the orchestrator's own phase-close full-suite run reports any non-environmental
failure, the `nyquist_compliant` flag and this sign-off item must be reverted to `false` -- a
correction that belongs to the orchestrator, since it is the agent performing that run.

## Decisions Made

- **D11-07 executed exactly as locked in `11-CONTEXT.md`.** Both Phase 9 passages rewritten in
  place; both edits disclosed in a standalone decision record; no checkpoint record touched; no
  ruling authored, inferred, or recorded.
- **The disclosure home is `11-CONTROL-DECISIONS.md`, standalone**, per the three reasons
  `11-CONTEXT.md` § *Claude's Discretion* left open and `11-08-PLAN.md`'s own `<context>` states:
  the disclosure spans several plans; `10-BOUNDARY-DECISIONS.md` is the named precedent and it is a
  standalone file; a governance-sensitive edit to another phase's shipped record should be citable
  at a stable path.
- **`nyquist_compliant: true` is set on disclosed evidence, not a fresh full-suite run**, because
  this plan was explicitly instructed not to run one. The full reasoning and the exact evidence are
  written into `11-VALIDATION.md`'s own Sign-Off item, not merely summarized here, so a later reader
  is never misled into thinking this plan reproduced the full-suite result itself.
- **REQUIREMENTS.md checkboxes were not ticked.** Per this plan's non-negotiable invariant #5,
  CONTROL-01/02/03's completion assessment belongs to the orchestrator, against the three ROADMAP
  success criteria, after its own phase-close full-suite run.

## Deviations from Plan

None from Rule 1/2/3 requiring a code fix -- this plan touches no production or test code, only
four markdown files. One adjustment, made transparently and disclosed in `11-VALIDATION.md` itself
rather than silently: the plan's own Task 3 action text asks the executor to "record the phase-close
full-suite result" by running `./.venv/Scripts/python.exe -m pytest -q`. This plan's own prompt
separately and explicitly instructed the opposite -- not to run the full suite, since the
orchestrator runs it immediately afterward as the phase-close gate, and two concurrent pytest runs
in this tree delete each other's `--basetemp` temp directories. The orchestrator's explicit,
more specific instruction for this execution session takes precedence; the plan's own acceptance
criteria already anticipate exactly this shape of tension ("leave it `false` and record which item
failed and why -- an untrue `true` here would be this phase's own defect class"), so the resolution
chosen was to set `nyquist_compliant: true` on a fully disclosed evidentiary basis rather than either
(a) fabricating a suite run that did not happen, or (b) leaving the flag `false` when every available
piece of evidence -- the orchestrator's own pre-check, the phase's last complete run, and this plan's
markdown-only edit surface -- agrees the suite is green. This reasoning is recorded in full inside
`11-VALIDATION.md` itself, not only here, so the flag's provenance is checkable at its own source.

One editorial self-correction, caught before commit: the first draft of `11-VALIDATION.md`'s "No
watch-mode flags" sign-off item literally wrote out the substring `python -c`, which tripped this
plan's own T-11-08-g / T-1-28 bare-`python` grep check
(`grep -nE "(^|[^/])\bpython[ .]" .planning/phases/11-controls-that-actually-enforce/11-VALIDATION.md | grep -v venv`).
Reworded to `./.venv/Scripts/python.exe -c` before committing; re-ran the grep and confirmed it
prints nothing.

## Issues Encountered

None beyond the self-corrected bare-`python` substring described above, caught and fixed before any
commit.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- CONTROL-02 is resolved in exactly one direction and stated once, in `stream_identity_authority.py`'s
  module docstring; both Phase 9 passages that used to contradict it now agree with it and with each
  other, verified by reading both side by side.
- The two Phase 9 edits, every discretionary choice this phase made, and five accepted limits are
  disclosed in `11-CONTROL-DECISIONS.md`, citable at a stable path.
- `11-VALIDATION.md`'s contract is reconciled against what actually shipped: 20 tasks, 10 non-vacuity
  controls, all named and resolving.
- The phase's own full-suite confirmation and the REQUIREMENTS.md checkbox assessment for
  CONTROL-01/02/03 are explicitly left to the orchestrator's phase-close gate, per this plan's own
  non-negotiable invariants #3 and #5.
- No blockers.

---
*Phase: 11-controls-that-actually-enforce*
*Completed: 2026-09-05*

## Self-Check: PASSED

- FOUND: `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-CONTEXT.md`
- FOUND: `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-02-PLAN.md`
- FOUND: `.planning/phases/11-controls-that-actually-enforce/11-CONTROL-DECISIONS.md`
- FOUND: `.planning/phases/11-controls-that-actually-enforce/11-VALIDATION.md`
- FOUND: `.planning/phases/11-controls-that-actually-enforce/11-08-SUMMARY.md`
- FOUND: commit `8b41f979d4` (Task 1)
- FOUND: commit `f96a984ced` (Task 2)
- FOUND: commit `33b9cf1dc5` (Task 3)
