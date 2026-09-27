---
phase: 28-w1-diagnosis-blocking-ruling
plan: 06
subsystem: testing
tags: [checkpoint-record, blocking-gate, demo1b, w1-gate, fixture-only, pre-gate-confirmation]

# Dependency graph
requires:
  - phase: 28-w1-diagnosis-blocking-ruling
    provides: "28-05: tests/test_demo1a_w1_gate_record.py (fifteen structural tests), the
      committed packet 28-REVIEW-PACKET.md and the unruled skeleton 28-CHECKPOINT-W1-GATE.md,
      committed together at 14cb7155a4 (the packet commit this plan measures tracking order
      from)"
  - phase: 28-w1-diagnosis-blocking-ruling
    provides: "28-02: the pre-registered prediction docs/demo1b/DEMO_1B_W1_PREDICTION.json/.md,
      committed alone at bb3c009e3a385d1e6a369ffb99964934f5a84704"
provides:
  - ".planning/phases/28-w1-diagnosis-blocking-ruling/28-RED-OBSERVATIONS.md: the Task 1
    pre-gate confirmation ledger -- eight test-file runs (0 failed), the unruled-state verify
    command's output, the tracking-order measurement (K..T count 0), the prediction-unchanged
    diff, and the item list in order (TRANSPORT, CRITERION)"
affects: [28-w1-diagnosis-blocking-ruling (Task 2, still open), 29-live-contracts,
  31-go-no-go-checkpoint-and-the-authorized-run]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "ps -W on this host does not display python.exe's module arguments, so a pytest-substring
      grep against it is a weak completion signal between backgrounded runs; a Scripts-substring
      grep against the same ps -W output, plus each background command's own completion
      notification, was used as the stronger check for this ledger's eight runs."

key-files:
  created:
    - .planning/phases/28-w1-diagnosis-blocking-ruling/28-RED-OBSERVATIONS.md
  modified: []

key-decisions:
  - "requirements-completed left empty for this SUMMARY, even though the plan's own frontmatter
    names DIAG-04: Task 1 only confirms the gate is ready and unruled; DIAG-04 (the developer's
    verbatim ruling) is not satisfied until Task 2's checkpoint is actually performed by the
    orchestrator. Marking it complete here, before any ruling exists, would misstate what this
    task did."

patterns-established: []

requirements-completed: []

# Metrics
duration: ~15min (Task 1 only; Task 2 is a blocking checkpoint this executor does not perform)
completed: 2026-09-27
---

# Phase 28 Plan 06 Task 1: W1 Gate Pre-Gate Confirmation Summary

**Confirmed by measurement -- not by re-reading the skeleton -- that the W1 blocking gate is
ready, entirely unruled, and untouched by any tracking write since its packet commit; no ruling
was asked, inferred or recorded by this task.**

## Performance

- **Duration:** ~15 min (Task 1 only)
- **Tasks:** 1 of 2 completed (Task 2 is `checkpoint:human-verify gate="blocking"`; this executor
  halts at it per its own `<how-to-verify>` and returns)
- **Files modified:** 1 (created)

## Accomplishments

- Confirmed no pytest process was running (H5) before the first background run.
- Ran the eight test files named by Task 1's action text one at a time, each backgrounded with
  its log in the session scratchpad, waiting for each to finish before starting the next. All
  eight passed with 0 failed; `tests/test_demo1a_w1_gate_record.py` read exactly `15 passed`
  (matching the acceptance criterion).
- Ran Task 1's automated verify command over the committed, unruled skeleton: it printed the
  exact expected tuple (`RULING_SECTION_NOT_YET_RULED: 1` and `: 2`, both items unruled, both
  questions `None`) and exited 0.
- Measured tracking order without the forbidden merge verb: `K` (last commit touching
  `28-REVIEW-PACKET.md`) is `14cb7155a4876c8a7b1c0278ee0959a9902d95bd`, the 28-05 packet commit;
  `T` (last commit touching any of `.planning/STATE.md`, `.planning/ROADMAP.md`,
  `.planning/REQUIREMENTS.md`) is `59b8e0913de764a1edefb9d2c8671c0d15903a49`, which predates `K`;
  `git rev-list --count "$K..$T"` printed `0`. No tracking write has landed since the packet
  commit.
- Confirmed the pre-registered prediction is byte-unchanged since its own commit:
  `git diff --quiet bb3c009e3a385d1e6a369ffb99964934f5a84704 HEAD -- docs/demo1b/DEMO_1B_W1_PREDICTION.json docs/demo1b/DEMO_1B_W1_PREDICTION.md`
  exited 0.
- Recorded all of the above, plus the item list in order (TRANSPORT, CRITERION), in the new
  append-only ledger `28-RED-OBSERVATIONS.md`, committed alone with an explicit path.

## Task Commits

1. **Task 1: Pre-gate confirmation, read-only except one new ledger** -- `8742e4ac17` (docs) --
   `.planning/phases/28-w1-diagnosis-blocking-ruling/28-RED-OBSERVATIONS.md` (created; no other
   file in the commit).

**Task 2 (blocking checkpoint) is not a commit this executor makes.** Per its own
`<how-to-verify>`, an executor reaching Task 2 does nothing but confirm Task 1's ledger commit
exists and return `## CHECKPOINT REACHED`. No `AskUserQuestion` call was made. No ruling was
authored, pre-filled, inferred, relayed or recorded. `28-CHECKPOINT-W1-GATE.md` was not edited by
this executor.

**Plan metadata:** this SUMMARY's own commit (see Self-Check below). Per this dispatch's explicit
instruction, `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` are not
updated by this executor, and no `gsd-sdk` `state.*`, `roadmap.*`, `phase.*` or
`requirements.mark-complete` helper was called -- a tracking write here would break T-28-44's
ordering check ahead of the still-open ruling.

## Verify Outputs (verbatim)

**Eight backgrounded test-file runs, final summary line each:**

```
tests/test_demo1a_w1_gate_record.py       -> 15 passed in 0.26s
tests/test_demo1a_phase28_governance.py   -> 37 passed in 87.29s (0:01:27)
tests/test_demo1a_w1_diagnosis.py         -> 9 passed in 153.31s (0:02:33)
tests/test_demo1a_profile_records.py      -> 18 passed in 27.38s
tests/test_demo1a_phase_governance.py     -> 8 passed in 0.45s
tests/test_demo1a_profile_ancestry.py     -> 25 passed in 293.29s (0:04:53)
tests/test_demo1a_profile_boundaries.py   -> 23 passed in 2.53s
tests/test_lint_line_length_regression.py -> 8 passed in 1.91s
```

**Task 1 automated verify:**

```
(['RULING_SECTION_NOT_YET_RULED: 1', 'RULING_SECTION_NOT_YET_RULED: 2'], [('CRITERION', None), ('TRANSPORT', None)], [None, None])
EXIT=0
```

**Tracking order:**

```
T=59b8e0913de764a1edefb9d2c8671c0d15903a49
K=14cb7155a4876c8a7b1c0278ee0959a9902d95bd
git rev-list --count "$K..$T" -> 0
```

**Prediction diff:**

```
git diff --quiet bb3c009e3a385d1e6a369ffb99964934f5a84704 HEAD -- docs/demo1b/DEMO_1B_W1_PREDICTION.json docs/demo1b/DEMO_1B_W1_PREDICTION.md
EXIT=0
```

**Post-commit acceptance:**

```
git show --name-status --format= HEAD -> A .planning/phases/28-w1-diagnosis-blocking-ruling/28-RED-OBSERVATIONS.md
```

CR-byte count of `28-RED-OBSERVATIONS.md`: `0`. `git status --porcelain | wc -l`: 266 before
staging (baseline 265 plus the one new untracked file), 265 after commit -- baseline restored
exactly. `git diff --diff-filter=D --name-only HEAD~1 HEAD`: empty (no deletions).

## Files Created/Modified

- `.planning/phases/28-w1-diagnosis-blocking-ruling/28-RED-OBSERVATIONS.md` -- new, append-only
  ledger; one section, `## 28-06 Task 1 -- the gate is reached and not performed`.

## Decisions Made

- **`requirements-completed` left empty in this SUMMARY's frontmatter**, though the plan's own
  frontmatter names `DIAG-04`. Task 1 only confirms the gate is ready and unruled; the
  requirement is satisfied by the developer's actual ruling (Task 2), not by this pre-gate
  confirmation. No `requirements.mark-complete` call was made, per this dispatch's explicit
  instruction.
- **Used a `Scripts`-substring grep against `ps -W`, not a `pytest`-substring grep, as the
  stronger between-run completion signal.** `ps -W` on this host does not display the venv
  `python.exe` process's module arguments (only its executable path), so `grep -ic "py[t]est"`
  against it always reports `0` even while a test is still running under that interpreter --
  confirmed directly during the second backgrounded run, where a live `.venv/Scripts/python`
  process was found via a `Scripts`-substring grep at the same moment the `pytest`-substring grep
  read `0`. No test file's start was gated on the weaker signal alone: each run also waited for
  its own background-task completion notification before the next was started.

## Deviations from Plan

None -- plan executed exactly as Task 1 specifies. No `src/` file touched, no tracking file
touched, no ruling asked, filled or inferred. The one operational adjustment (the `ps -W`
completion-signal note above) is a measurement-methodology observation recorded in the ledger and
here, not a deviation from any task instruction: H5's own check (`ps -W | grep -ic "py[t]est"`
printing `0` before the first run) was performed exactly as written, and its weakness as a
between-run signal is disclosed rather than silently relied on.

## Issues Encountered

- `tests/test_demo1a_profile_ancestry.py` was run after `a4fca61c79` (DI-28-03-01) had already
  admitted it to T-23-52; its result (`25 passed`) matches the orchestrator-supplied expectation
  exactly, not the `28-05-SUMMARY.md`-era count. Recorded as a fact in the ledger, not treated as
  a regression.
- No bare `python` was used anywhere (T-1-28). No `--basetemp` was used anywhere. No `git clean`,
  `git reset`, `git stash`, `git checkout --` or `git restore` was used anywhere. No repo-wide
  `ruff check` was run.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- The gate is confirmed ready: `28-CHECKPOINT-W1-GATE.md` still reads `NOT YET ASKED` / `NOT YET
  RULED` for both `TRANSPORT` and `CRITERION`, unchanged since the 28-05 packet commit.
- No tracking write has landed since the packet commit (`K..T` count `0`), so T-28-44's ordering
  invariant holds going into Task 2.
- The pre-registered prediction remains byte-identical to its own commit.
- **Task 2 (`checkpoint:human-verify gate="blocking"`) is not performed by this executor.** It
  requires the orchestrator's own `AskUserQuestion` calls, in the main session, one per item
  (TRANSPORT, then CRITERION, D28-12), never relayed through a subagent and never auto-approved
  regardless of any workflow mode. Until then, `28-CHECKPOINT-W1-GATE.md` correctly records that
  the checkpoint has not been performed.
- No blockers to Task 2 being performed by the orchestrator.

## Threat Flags

None. This task touched only `.planning/phases/28-w1-diagnosis-blocking-ruling/28-RED-OBSERVATIONS.md`,
a new append-only measurement ledger with no network access, no new endpoint, no auth path, no
schema change, and no write to `28-CHECKPOINT-W1-GATE.md` or any other file the plan's
`<threat_model>` names. All eight threat rows in `28-06-PLAN.md`'s STRIDE register (T-28-40
through T-28-47) concern Task 2's checkpoint mechanics and the ruling record itself; none of them
is engaged by Task 1's read-only measurements plus the one new ledger file.

---
*Phase: 28-w1-diagnosis-blocking-ruling*
*Completed: 2026-09-27 (Task 1 only)*

## Self-Check: PASSED

- FOUND: `.planning/phases/28-w1-diagnosis-blocking-ruling/28-RED-OBSERVATIONS.md`
- FOUND: commit `8742e4ac17` (Task 1's ledger commit)

## Task 2 -- Checkpoint Status

*Appended by the orchestrator after the ruling-record commit. The executor's text above covers
Task 1 only and describes no ruling.*

**Performed.** On 2026-09-27 the orchestrator asked both items in the main session, each through
its own `AskUserQuestion` call (TRANSPORT first, then CRITERION). It used the pinned header,
question, labels and descriptions from `tests/test_demo1a_w1_gate_record.py`, `multiSelect`
false, with no recommendation label. No subagent asked, relayed or recorded either item.

**The developer's selections (verbatim):**

| Item | Option selected | Free-text notes |
|------|-----------------|-----------------|
| TRANSPORT | "Proceed to transport" | none |
| CRITERION | "Only as a request to EMS" | none |

**Ruling-record commit:** `68e88ab4f38139dca5d61cc6b36e20ed6d67c1ef`. It touches only
`.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md`. Immediately before
it, `git rev-list --count "$K..$T"` printed `0` (K `14cb7155a4`, T `59b8e0913d`). Over the ruled
record, `tests/test_demo1a_w1_gate_record.py` read `15 passed`, and the record has 0 CR bytes.
`ruling_record_problems` returns `[]`, and `ruled_selection` returns `CRITERION: Only as a request
to EMS` and `TRANSPORT: Proceed to transport`.

**Orchestrator inferences (not rulings):**
- Under the packet's option descriptions, "Proceed to transport" means Phases 29-31 build and
  prove the transport offline. The live run itself still waits for Phase 31's blocking go/no-go
  checkpoint, and the developer starts it with `!` (start ruling Q4). This ruling does not start
  or authorize a run.
- Under the packet's option descriptions, "Only as a request to EMS" means Hayes may draft a
  per-control criterion only as a request row in the EMS authority request register, never as a
  value. It has no effect unless EMS adopts it. The pre-registered prediction is unchanged.
- The orchestrator added one non-tracking commit before this gate: the DI-28-03-01 test-only fix
  `a4fca61c79` and its log `10134215d4`. The developer ruled on it separately ("Test-only Phase 28
  set"), through the orchestrator's own AskUserQuestion on 2026-09-27.
