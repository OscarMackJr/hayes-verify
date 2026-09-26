---
phase: 27-certification-the-closing-review-gate
plan: 09
subsystem: governance
tags: [checkpoint, human-verify, certification, demo1a, demo1b, gate-record]

# Dependency graph
requires:
  - phase: 27-certification-the-closing-review-gate
    provides: "27-01..27-08's gap closures, certification record, certifying measurement, review packet and unruled checkpoint skeleton"
provides:
  - "Task 1's pre-gate confirmation: the gate is measured ready, unruled, and untouched by any tracking write"
affects: [27-09-Task-2, v4.1-opening]

# Tech tracking
tech-stack:
  added: []
  patterns: []

key-files:
  created: []
  modified:
    - ".planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md"

key-decisions:
  - "No design decisions made in Task 1: it is read-only measurement plus one append-only ledger section. Nothing is ruled, inferred, pre-filled or approved."

patterns-established: []

requirements-completed: []  # Task 1 alone does not complete CERTIFY-01/CERTIFY-02; both require Task 2's ruling-record commit, which this executor does not perform.

# Metrics
duration: ~15min (Task 1 only; Task 2 is a blocking human checkpoint performed by the orchestrator, not this executor)
completed: 2026-09-25
---

# Phase 27 Plan 09: Pre-gate confirmation (Task 1 only) Summary

**Task 1 confirmed the closing review gate is measured ready and entirely unruled, with no tracking write following the packet commit, and recorded that state in one append-only ledger section committed alone. Task 2, the blocking human checkpoint, was not performed by this executor.**

## Performance

- **Duration:** ~15 min (Task 1 only)
- **Completed:** 2026-09-25
- **Tasks:** 1 of 2 (Task 2 is `checkpoint:human-verify gate="blocking"`; not performed by an executor)
- **Files modified:** 1 (`27-RED-OBSERVATIONS.md`, append-only)

## Accomplishments

- Confirmed no `.venv` interpreter process was running before and after the measurement run (`ps -W | grep -ci "\.venv"` -> `0` both times).
- Ran the gate-record, certification, Phase 27 governance, replay, two gap-closure (`test_demo1a_demo0_byte_unchanged.py`, `test_demo1a_reconciliation.py`), line-length, run-record-sink and credential-sweep test files in one background process, output written outside the repository, polled to its own `EXIT=` marker: `1 failed, 301 passed in 247.47s`, `EXIT=1`. The single failure is `tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree` (DI-25-03b, `UNFIXED_WITHIN_RULES`), naming exactly `['.claude/hooks/guard.py', '.claude/hooks/sweep.py']` — unchanged from every prior plan's disposition of it.
- Confirmed the gate-record file's own 30 tests are unchanged since 27-08 Task 2's commit (`2cdebf0c93`, `git diff --quiet` -> `EXIT=0`) and, since the combined run's only failure is in the lint file, all 30 are among the 301 passed — the gate-record file reads 30 passed.
- Ran the plan's own unruled-state `<verify>` one-liner: prints the thirteen item ids in the packet's own order (`CERT, TARGET, SHA, OWNER, PROFILE, CLASSES, AUTHZ, SCOPE, P23-5, P23-6A, P23-6B, P23-7, UNFIXED-DI-25-03b`) and `(True, ['RULING_SECTION_NOT_YET_RULED'], ['NOT YET RULED'])`, exiting 0.
- Measured the tracking order: `T=f94e9e076be741dd969f500a0b28f5163114e2fb` (the orchestrator's own last tracking commit), `K=2cdebf0c9315cdc65043d04e282b690159b55508` (27-08's packet commit). `git rev-list --count "$K..$T"` prints `0` — no tracking write (`STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md`) followed the packet commit.
- Confirmed the digested-path diff against the certifying commit `f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc`, over all 25 paths read programmatically from `docs/demo1a/DEMO_1A_CERTIFICATION.json`'s six groups (never retyped): `EXIT=0`. No digested path has changed since certification.
- Recorded the item list, in order, and its derived count (13) in the ledger, matching the packet's own item-list line and the orchestrator's pre-registration exactly.
- Wrote the single ledger section `## 27-09 Task 1 -- the gate is reached and not performed` (125 insertions, 0 deletions — append-only) and committed it alone.

## Task Commits

1. **Task 1: Pre-gate confirmation** — `007bc4ddb5` (docs) — the ledger section alone; `git show --name-status --format= HEAD` lists exactly `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md`.

No further commit is made by this executor. Task 2's ruling-record commit (`27-CHECKPOINT-DEMO1B-GATE.md`) and any tracking write are the orchestrator's own, performed after a genuine developer ruling.

## Files Created/Modified

- `.planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md` — appended one ledger section recording Task 1's measurements; no prior section edited, no line removed.

## Decisions Made

None — Task 1 is read-only measurement plus one append-only ledger entry. No design decision, inference, pre-fill or ruling was made.

## Deviations from Plan

None — plan executed exactly as written for Task 1. The plan's Task 1 `<action>` already anticipates this executor's own scope; no Rule 1/2/3/4 deviation was needed.

## Issues Encountered

None.

## Threat Flags

None. This task reads existing records and writes one append-only ledger section; it introduces no new network endpoint, auth path, file-access pattern, or schema change at a trust boundary. The threats this task's own measurements bear on (T-27-61 through T-27-65, T-27-68) are named in `27-09-PLAN.md`'s own `<threat_model>` and are exercised, not newly introduced, by this task's verify steps.

## Known Stubs

None. Task 1 produces no UI-facing or data-facing artifact; it writes one ledger section describing measurements already made.

## User Setup Required

None — no external service configuration required.

## Task 2 -- Checkpoint Status

**Not yet performed.** Task 2 is `checkpoint:human-verify gate="blocking"`. This executor performed no step of it beyond confirming Task 1's ledger commit exists and returning `## CHECKPOINT REACHED` to the orchestrator, per the plan's own `<how-to-verify>` for an executor reaching this task. No `AskUserQuestion` call was made. `27-CHECKPOINT-DEMO1B-GATE.md` was not edited. No ruling was written, inferred, pre-filled, suggested or recorded anywhere by this executor. The orchestrator alone performs the seven steps in `27-09-PLAN.md`'s Task 2 `<how-to-verify>` and, if a genuine developer ruling is obtained, appends its own account of that ruling below this section, labelling every orchestrator inference as such.

## Task 2 -- Checkpoint Status (orchestrator, appended after the ruling-record commit)

**Performed.** The blocking checkpoint was asked by the orchestrator's own AskUserQuestion in the
main session on 2026-09-25/26; no subagent asked, relayed or recorded any answer. The ruling
record `27-CHECKPOINT-DEMO1B-GATE.md` was committed alone at
`e92a5c7ad69653a36d3b977fa19e79033edbba5c` (`git show --name-status` lists exactly that file;
`git rev-list --count "$K..$T"` printed `0` immediately before it). The rulings are in that record,
verbatim, and are not restated here beyond the mechanical derivation:

| Item | Disposition (mechanical, `derive_dispositions`) |
|------|--------------------------------------------------|
| CERT | ACCEPTED |
| TARGET | NAMED |
| SHA | NAMED; SHA_SHAPE_MATCH |
| OWNER | NAMED |
| PROFILE | SELECTED: Full profile: 21 controls |
| CLASSES | SELECTED: All six classes |
| AUTHZ | ADOPTED AS DRAFTED (target tuple named, so not INCOMPLETE) |
| SCOPE | ADOPTED AS DRAFTED |
| P23-5 | SELECTED: Send: recipient in Other |
| P23-6A | SELECTED: Ask per row when needed |
| P23-6B | SELECTED: Keep RECORDED_EMS_PIN |
| P23-7 | SELECTED: Accept as listed |
| UNFIXED-DI-25-03b | OTHER (the developer's typed text, in the record) |

No item was rejected, so D27-03's separate milestone-level question does not arise.

**How each answer arrived (facts, recorded in each item's Provenance line).**
- The first TARGET/SHA/OWNER call was declined by the developer to ask what section TARGET states;
  the orchestrator quoted it and re-asked. The re-asked call returned the label `Type it via
  Other` with no value for all three; a follow-up AskUserQuestion returned the three typed values.
  Before the re-ask the developer had also named the repository in a chat message; the recorded
  value is the one the follow-up AskUserQuestion returned, which is identical.
- P23-5 returned the label `Send: recipient in Other` with no recipient. The follow-up asking for
  the recipient was interrupted by the developer before any answer, so **no recipient is
  recorded**. That is an open gap for v4.1; the orchestrator did not infer a recipient.
- UNFIXED-DI-25-03b: the developer interrupted the AskUserQuestion call and typed the answer
  directly in the main session; it is recorded as `Other` with that text verbatim.

**Developer actions outside the phase's file sets (observed by the orchestrator, not agent work).**
Between the Task 1 pre-gate check and the ruling, the developer committed `8e99dd42f6` (reflow of
the two hooks), `95e2d99b2f` (relocation of `.claude/hooks/` to `scripts/claude_hooks/`) and
`074858bff6` (preflight module count 19), and ran a full suite at `074858bff6` whose log is the
untracked `.scratch/certify.log`: `2 failed, 4011 passed, 1 skipped in 7035.64s (1:57:15)`, the two
failures being exactly DI-26-01 and DI-26-02. The orchestrator re-checked the gate's preconditions
after those commits: the certification's 25 digested paths are unchanged since the certifying
commit `f8d913d32d`, and `K..T` still read `0`. The certification and the certifying-measurement
record are not amended by the developer's run (orchestrator observation: they still describe the
run at `f8d913d32d`, which is what they certify).

**Deviation (orchestrator), disclosed.** Step 5's check, run over the ruled record before its
commit, read `2 failed, 28 passed`: two 27-07 tests asserted every item of the committed record
unruled, so they failed by construction once the developer ruled (the plan's "these checks hold
before and after the ruling" was wrong for them). The ruling record was committed unchanged, then
the two tests were generalised to assert what their names say -- exactly the items still unruled
read NOT YET RULED -- in a separate commit `3d976cda7d`, verified over the pre-ruling record (13
unruled) and the ruled record: `30 passed`. This follows the Phase 23 precedent: repair the tests,
never the record.

## Next Phase Readiness

Superseded by the checkpoint status above (orchestrator, 2026-09-26): the gate was performed and all thirteen items ruled. As written by the Task 1 executor: "The gate is reached and not performed. `27-CHECKPOINT-DEMO1B-GATE.md` remains entirely `NOT YET ASKED` / `NOT YET RULED` for all thirteen items."

---
*Phase: 27-certification-the-closing-review-gate*
*Completed: 2026-09-25 (Task 1); Task 2 performed 2026-09-26*
