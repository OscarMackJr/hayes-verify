---
phase: 50-test-governance-expected-failures-nyquist
plan: 11
subsystem: test-governance
tags: [D50-13, R50-07, HNYQ-01]
requires: [50-10]
provides: [the Nyquist row map, markers, boxes and flags over 40-46 VALIDATION]
key-files:
  created:
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-NYQUIST-CHECK.py.txt
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-NYQUIST-MAP.md
  modified:
    - .planning/phases/41-run-request-contract-pure-lifecycle-core/41-VALIDATION.md
    - .planning/phases/42-run-store-persistent-lifecycle/42-VALIDATION.md
    - .planning/phases/43-terminal-records-the-run-entry/43-VALIDATION.md
    - .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VALIDATION.md
    - .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-VALIDATION.md
    - .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-VALIDATION.md
status: complete -- Task 1 committed in the prior session; Task 2 applied in the prior session, verified and committed by the orchestrator on resume
---

# Phase 50 Plan 11: the Nyquist pass

Status: COMPLETE. The orchestrator wrote this summary, and it rules on nothing. Every gap below
goes to the developer at plan 50-12's checkpoint.

## Baseline

P0 = `8b91da181981830b4eabf397a5efb0d0221fa55f` (the check's `BASELINE_COMMIT`), N0 = 268.

## Commits

- Task 1: `1903577c33` `docs(50-11): the Nyquist row map over 40-46 VALIDATION, record-first
  (D50-13, R50-07, HNYQ-01)`. It adds `50-NYQUIST-CHECK.py.txt` and `50-NYQUIST-MAP.md` (two `A`
  lines), before any VALIDATION edit.
- Task 2: `396772f08e` `docs(50-11): Nyquist markers, boxes and flags in place over 40-46
  VALIDATION, line-neutral (D50-13, HNYQ-01)`.

## Task 2 -- the resume

The prior session ran `--apply` and stopped before committing. On resume the orchestrator found six
VALIDATION files modified and uncommitted, and confirmed them as follows:

1. The check with no argument printed `PROBLEMS 0` (unpiped, exit 0).
2. It backed up the seven files to the session scratchpad with their sha256, and wrote the P0 bytes
   back into each file with `git show P0:<path> > <path>` (no banned git verb). It ran `--apply` once
   (`APPLIED ...` for 41-46). `sha256sum -c` then printed `OK` for all seven files against the
   pre-resume bytes. So a fresh apply reproduces the uncommitted edits byte for byte, and the
   prior-session apply was complete. Before the restore, `--apply` on the edited tree refused with
   `file differs from BASELINE_COMMIT before --apply` and `NOTHING WRITTEN`.
3. The check, re-run, printed `PROBLEMS 0`. `--self-test` printed `SELF-TEST 11/11`.

**Deviation from the acceptance text.** The commit lists six files, not "exactly the seven". The
map's own rows leave `40-VALIDATION.md` unchanged. All 10 of its gaps are no-reference stale-green
rows, ledger row 4 does not set its flags, and every box there is unchanged. So `--apply` writes no
byte to it, and it has nothing to commit. This is the map's outcome, and nothing was edited by hand.

## Per file

| File | rows | mapped | gaps | numstat (+/-) | flags before -> after |
|---|---|---|---|---|---|
| 40 | 24 | 14 | 10 (all stale-green, no test reference: 57, 58, 65-68, 72, 73, 75, 76) | 0/0 | false/false -> unchanged |
| 41 | 7 | 7 | 0 | 3/3 | false/false -> true/true |
| 42 | 6 | 6 | 0 | 9/9 | false/false -> true/true |
| 43 | 27 | 25 | 2 (53 no reference; 73 failing: the four DEMO-0 provenance/determinism nodes) | 31/31 | true/false -> unchanged |
| 44 | 23 | 16 | 7 (56, 58, 59, 60, 62, 63, 65 -- unresolved `-k` selectors) | 23/23 | false/false -> unchanged |
| 45 | 18 | 14 | 4 (45, 59, 60, 61 no reference) | 16/16 | true/false -> unchanged |
| 46 | 14 | 4 | 10 (46-49, 51-55, 57 -- unresolved node names) | 5/5 | true/false -> unchanged |

Totals: rows 119, mapped 86, gaps 33, stale green 10, gaps that exist only because of the R50-13
nodes 0.

## Checks

- `50-NYQUIST-CHECK.py.txt` (no argument): `PROBLEMS 0`. `--self-test`: `SELF-TEST 11/11`.
- `47-DEBT-ALL-CHECK.py.txt`: `IDS expanded=107 record=107 missing=0 extra=0 duplicates=0` and
  `PROBLEMS 0`.
- S15, per file (CR, LF, last line `**Approval:** pending`): 40 `0 110 True`, 41 `0 86 True`,
  42 `0 86 True`, 43 `0 109 True`, 44 `0 112 True`, 45 `0 98 True`, 46 `0 90 True`. Each equals
  addendum § F.
- `git diff -U0 P0 HEAD` shows no hunk at 41:24, 42:33 or 43:27.
- After the Task 2 commit, porcelain printed `268`. S7: `CLAUDE.md` sha256 `0555b210...3ee2`, and
  both ` M` lines (`CLAUDE.md`, `tests/demo3_run_request_draft.py`) are present and unstaged.

Next: plan 50-12, the end-of-phase residual checkpoint, where the developer rules on the 33 gaps.
