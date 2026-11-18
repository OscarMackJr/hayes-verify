---
phase: 54-nyquist-validation-of-phases-48-51
plan: 08
subsystem: governance-records
tags: [knyq-01, gap-closure, cited-lines, crlf]
requires: [54-07]
provides: [CRLF-safe --cited, 54-CITED-LINES.md, fixed-end final checks]
affects: [55]
key-files:
  created:
    - .planning/phases/54-nyquist-validation-of-phases-48-51/54-CITED-LINES.md
  modified:
    - .planning/phases/54-nyquist-validation-of-phases-48-51/54-NYQUIST-CHECK.py.txt
requirements-completed: [KNYQ-01]
duration: plan by the orchestrator; gsd-executor about 9 min
completed: 2026-11-18
---

# Phase 54 Plan 08 (gap closure): CRLF-safe cited record, and 54-07 Task 2 finished (D54-05) Summary

Plan written and committed by the orchestrator (`efdbc12c1c`) after 54-07 stopped; facts from the executor's report,
re-run by the orchestrator.

- PLAN_BASE `efdbc12c1c`; AP still C7 `2b0eeff5aa`.
- `ce1286fe72` (C9) -- one `M` line: `render_cited` strips one trailing `\r` from the quoted citing line
  (`_strip_cr`) and adds `Citing file line endings: CRLF (the trailing CR of each quoted citing line is not shown).`
  when the citing file is CRLF; the `b"\r"` refusal in `run_cited` is unchanged. Self-test s21 (in memory, with a
  disarmed leg proving the CR appears without the strip). Before/after at C7 differ only in `s21 ok` and
  `SELF-TEST 21/21`.
- `2196f98b9d` (C8) -- one `A` line: `54-CITED-LINES.md` written by `--cited` (CR 0, 10 sections, 53 cited-line rows,
  35 changed / 18 unchanged, one CRLF note in the C10 section).
- Final checks at `--end C8`: map check `ROWS 49 MAPPED 42 GAPS 7` / `PROBLEMS 0`, `SELF-TEST 21/21`; checkpoint check 7
  accept / `PROBLEMS 0`, `SELF-TEST 12/12`; credential sweep `29 passed in 47.33s`; scope exactly the two 54-02 test
  files; `PINNED_UNCHANGED=0`; porcelain 268; `SNAPSHOT=0`.
- Orchestrator re-run at C8: both `PROBLEMS 0`, `SELF-TEST 21/21` and `12/12`; four VALIDATION files true/true at
  84/93/81/108 lines. The reproduction commands are published in 54-VALIDATION.md.

## Deviations

- `render_cited` reads the citing line only at AP (not at P0 as the plan text said), so the strip has one call site.
- Three ruff findings in the executor's first draft (E501, FURB188, unused noqa) were tidied before commit; the check
  still carries pre-existing ruff findings, not addressed (it is a `.py.txt` record check, not linted code).

## Threat Flags

None.
