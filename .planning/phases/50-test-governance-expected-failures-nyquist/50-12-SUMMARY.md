---
phase: 50-test-governance-expected-failures-nyquist
plan: 12
subsystem: test-governance
tags: [D50-13, HNYQ-01]
requires: [50-11]
provides: [the Nyquist residual record, the Approval lines citing it]
key-files:
  created:
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-CHECKPOINT-NYQ-PACKET.md
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-CHECKPOINT-NYQ-CHECK.py.txt
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-CHECKPOINT-NYQ.md
  modified:
    - .planning/phases/40-six-shard-governed-suite/40-VALIDATION.md
    - .planning/phases/41-run-request-contract-pure-lifecycle-core/41-VALIDATION.md
    - .planning/phases/42-run-store-persistent-lifecycle/42-VALIDATION.md
    - .planning/phases/43-terminal-records-the-run-entry/43-VALIDATION.md
    - .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VALIDATION.md
    - .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-VALIDATION.md
    - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-VALIDATION.md
status: complete -- Tasks 1 and 3 by executors; Task 2 performed by the developer through the orchestrator's own AskUserQuestion
---

# Phase 50 Plan 12: the Nyquist residual checkpoint

Status: COMPLETE. The orchestrator wrote this summary, and it rules on nothing.

## Baseline

P0 = `4b917d1544` (Task 1 start), N0 = 268. Task 3's `BASELINE_COMMIT` =
`6e198f3740b1a28e5a64aaef7230d41c565588db`.

## Commits

- Task 1: `951cc6052d` `docs(50-12): the Nyquist residual question packet and its record check
  (D50-13)`. It adds the packet and the check (two `A` lines). `--self-test` printed `SELF-TEST 6/6`.
  The packet holds 6 questions, matching the orchestrator's pre-registration: Call 1 is NYQ 40, 43, 44
  and 45; Call 2 is NYQ 46 and NYQ cite. No option is marked "(Recommended)".
- Task 2: `6e198f3740` `docs(50-12): record the developer's Nyquist residual rulings, verbatim
  (D50-13)`, committed alone (one `A` line). The orchestrator made two AskUserQuestion calls in the
  main session, with every header, question and option pasted unchanged from the packet. It copied
  the answers from its own results into the session-scratch `p50-12-answers.json`, dated 2026-11-06,
  and wrote the record only with `--render`. Status: `PERFORMED`. The check printed `PROBLEMS 0`.
  No subagent asked or answered.
- Task 3: `057744a2b8` `docs(50-12): cite the Nyquist outcome on each Approval line, as ruled
  (D50-13)`. It changes the seven VALIDATION files and the check (eight `M` lines).

## Per file

| File | gaps | ruling (verbatim) | Approval line now |
|---|---|---|---|
| 40 | 10 | "Accept as ruled residuals" | `**Approval:** residual outcome in 50-CHECKPOINT-NYQ.md (NYQ 40): Accept as ruled residuals` |
| 41 | 0 | none asked | `**Approval:** Nyquist-compliant (50-NYQUIST-MAP.md)` |
| 42 | 0 | none asked | `**Approval:** Nyquist-compliant (50-NYQUIST-MAP.md)` |
| 43 | 2 | "Accept as ruled residuals" | `**Approval:** residual outcome in 50-CHECKPOINT-NYQ.md (NYQ 43): Accept as ruled residuals` |
| 44 | 7 | "Accept as ruled residuals" | `**Approval:** residual outcome in 50-CHECKPOINT-NYQ.md (NYQ 44): Accept as ruled residuals` |
| 45 | 4 | "Accept as ruled residuals" | `**Approval:** residual outcome in 50-CHECKPOINT-NYQ.md (NYQ 45): Accept as ruled residuals` |
| 46 | 10 | "Accept as ruled residuals" | `**Approval:** residual outcome in 50-CHECKPOINT-NYQ.md (NYQ 46): Accept as ruled residuals` |

NYQ cite: "Rewrite the Approval line". All 33 gaps are developer-ruled residuals. None is carried
open to Phase 51. The flags stay as 50-11 left them.

## Checks (re-run by the orchestrator after the Task 3 commit, unpiped)

- `git diff --numstat 6e198f3740 HEAD` shows `1 1` for each of the seven files. Every `-`/`+` line in
  `git diff -U0` is an `**Approval:**` line.
- `50-CHECKPOINT-NYQ-CHECK.py.txt`: `PROBLEMS 0`; `--self-test`: `SELF-TEST 10/10` (a1-a4 in
  memory; nothing on disk was disarmed).
- `50-NYQUIST-CHECK.py.txt`: `PROBLEMS 0`.
- `47-DEBT-ALL-CHECK.py.txt`: `PROBLEMS 0`.
- Each file's LF count is unchanged (110/86/86/109/112/98/90) and its CR count is 0. Porcelain prints
  268 after every commit. S7: CLAUDE.md sha256 `0555b210...3ee2`, and both ` M` lines are present
  and unstaged.

## Deviations

- Task 1 added a `--packet` mode and per-question `- File:` lines. Both are additive.
- During Task 3, between adding the ruled-last-line rule and running `--approve`, the check printed
  `PROBLEMS 7`. That was expected, because the lines still read `pending`. It prints `PROBLEMS 0` now.

Phase 50's planned work ends here. Phase-level verification follows.
