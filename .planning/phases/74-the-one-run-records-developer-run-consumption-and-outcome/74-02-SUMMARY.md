---
phase: 74-the-one-run-records-developer-run-consumption-and-outcome
plan: 02
subsystem: v6.7 one run (the sitting)
tags: [sitting, binding, fetch, run, consumption]
requirements: [RRUN-01]
key-decisions:
  - "D74-02 binding 'Confirm as shown' (first sitting, 74-CHECKPOINT-BINDING.md) -- superseded after fetch attempt 4"
  - "Pause for a fix phase (agent rec.) -- Phase 74.1 inserted (74-CHECKPOINT-FETCH-REPEAT-4.md)"
  - "Fresh D74-02 binding 'Confirm as shown' at HEAD 5912d360be (74-CHECKPOINT-BINDING-2.md, D74.1-04)"
  - "Run confirmation 'Confirmed' (74-CHECKPOINT-RUN.md)"
metrics:
  completed: 2026-12-06
---

# Phase 74 Plan 02: The sitting -- Summary

The developer started the one v6.7 run, and it sealed. It took five fetch attempts and one start of the run. The
orchestrator ran the sitting itself, as the plan requires; no executor agent was used.

## What happened

- **First sitting (74-CHECKPOINT-BINDING.md, c63cfc99df).**
  - Shell probe: Git Bash. The detachment probe passed.
  - D74-02 values bound at HEAD 615079a0c6 ("Confirm as shown").
- **Fetch attempts 1-4** (each `exit_code=3`):

  | Attempt | Refusal | Cause |
  |---|---|---|
  | 1 | FETCH_TOKEN_ABSENT | Claude Code was not started from a terminal holding the token |
  | 2-3 | FETCH_TOKEN_REFUSED | The credential had whitespace or a non-printable character |
  | 4 | FETCH_WORKFLOW_BLOB_COUNT, `2 workflow blobs` | The real tree lists ci.yml and validate.yml |

  The developer ruled "Pause for a fix phase (agent rec.)", recorded in 74-CHECKPOINT-FETCH-REPEAT-1..4.md.
- **Phase 74.1** amended R68-04: ci.yml is selected by exact path. It was verified 4/4 at e5434b1f02 and closed at
  5912d360be.
- **Resumed sitting (D74.1-04).**
  - The three digests matched. `--stage prep` refused as anticipated; `--stage pre-fetch` printed OK. The baselines
    were unchanged.
  - Fresh binding "Confirm as shown" (74-CHECKPOINT-BINDING-2.md): HEAD 5912d360be, window 2026-12-06T23:44:00Z to
    2026-12-07T03:44:00Z, `--now` 2026-12-06T23:54:00Z.
  - The window keys were replaced, and `--stage pre-fetch` printed OK again.
- **Fetch attempt 5** at 2026-12-06T23:51:51Z: exit 0, `retained_set_sha256:
  aca80fe1f0b257fc995e3eee504015dd756c5ad543b25aa8fca691d41b7a3e5d`.
- **Before the run line:** the preflight digest matched, and `--stage pre-run` printed OK.
- **Run start 1** at 2026-12-06T23:52:55Z: exit 0, envelope `terminal_state` SEALED, run_id
  `SVC-51a577381af2d289c0a60e92cab749a20bf829d540f308120c03f9f89a3d3833`.
- **Consumed: yes.**
  - Record sha256: `4f51dab4a0421555fbadd4b68f1a68da37ef6b3b1ef175824f54482976d45477`.
  - The store holds one run and one consumed file.
  - The step-8 digest matched. The package and terminal digests equal the envelope's.
- **Not promoted.**
  - Remote refs and the evidence/generated porcelain were equal to their baselines, and HEAD equalled the bound HEAD.
  - The developer confirmed "Confirmed".
- **Commit:** sitting records d5ad27da02 (BINDING-2 and RUN). The porcelain count afterwards was 267 = B2 + 1, the
  extra line being the untracked consumption record.

## Deviations

- The sitting paused at attempt 4 for Phase 74.1, and was rebound by ruling. The first binding record was not edited.
- The shell form was carried from the first sitting's probe and not re-probed. The fresh binding question said so.
- **Commit split.** 74-CHECKPOINT-BINDING.md and the FETCH-REPEAT records were committed at the pause (c63cfc99df).
  The fresh binding record and the run record were committed after the run (d5ad27da02). Nothing was committed
  between the binding and the run start.

## Self-Check: PASSED

- Records exist: 74-CHECKPOINT-BINDING.md, 74-CHECKPOINT-BINDING-2.md, 74-CHECKPOINT-RUN.md and
  74-CHECKPOINT-FETCH-REPEAT-1..4.md.
- Commits: c63cfc99df, d5ad27da02.
