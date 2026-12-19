---
phase: 92-address-tech-debt-v8-0-carried-findings
plan: 08
subsystem: planning-records
tags: [D92-10, D92-11, AUD80, disposition]
requires: ["92-07"]
provides:
  - "92-DISPOSITION.md: one table disposing the 45 audit-derived ids plus the SECTION-E and RCKEY-02 group rows"
affects: []
key-files:
  created:
    - .planning/phases/92-address-tech-debt-v8-0-carried-findings/92-DISPOSITION.md
  modified: []
decisions:
  - "Agent-written table only; it cites recorded rulings and records no new one"
requirements-completed: []
metrics:
  completed: 2026-12-19
  tasks: 2
---

# Phase 92 Plan 08: AUD80 disposition table Summary

One table in `92-DISPOSITION.md` maps all 47 rows (45 audit-derived ids, SECTION-E, RCKEY-02) to a fix or a ruling.
A named command shows nothing is missing and nothing is extra.

## Commits

| Task | Commit | Subject | Files |
|------|--------|---------|-------|
| 2 | bd08838619 | docs(92-08): disposition table for AUD80-1..6 (D92-10, D92-11) | A 92-DISPOSITION.md |

Task 1 wrote scratch files only, under `C:/temp/v80-p92/`.

## Step 0 (`C:/temp/v80-p92/plan/92-08-start.txt`)

HEAD d0002982c2, N0 266, PROC 0, SUM07 1, RUN_FINDINGS0 1, CHECK91_CLEAN 0, CHANGED_EXTRA empty, `STEP0 OK`.
Every file changed since PLAN_BASE dfb6edff31 is named in some Phase 92 plan's files_modified.

## Check

Command: `./.venv/Scripts/python.exe -I C:/temp/v80-p92/92-disposition-check.py <audit> <92-DISPOSITION.md>`.
Its text is copied from research § "Disposition id derivation and comparison".
CHECK_SHA `539dd6b16e8f0b47976b562a2c61e073b60f096c45fb6728f35f57c5f22f5692`.

- Derivation against an empty table: `IDS 45 MISSING 47`, exit 1.
- Against the committed table: `IDS 45 MISSING 0 [] EXTRA 0 [] COUNTS True`, `EXIT=0`.
- Negative controls on scratch copies: `CR91-WR-01` row removed gives exit 1 and `MISSING 1 ['CR91-WR-01']`
  (NEG_MISSING_FIRES). An extra row `| CR91-IN-99 | x | x |` gives exit 1 and `EXTRA 1 ['CR91-IN-99']`
  (NEG_EXTRA_FIRES).

## Close-time notes for the developer's v8.0 close

These are notes, not rulings (D92-11):
- AUD80-4 (a): Usability R91-W05 on a partial walk.
- AUD80-4 (b): CHECK91 changed after FROZEN1 (R91-E04).
- AUD80-4 (c): the Phase 88 agent picks T-88-78 / T-88-99 (subst, `\\127.0.0.1` / `\\?\UNC` untested).
- AUD80-5: the `requirements-contributed` metadata.
- Console-src provenance: D91-16's "no src difference" holds only up to FROZEN1 641da05b57. Phase 92 changed
  `demo6_console*.py` after the walked commit d3507359ea, and there was no re-walk.
- CR92-WR-01/02 and CR92-IN-01..05 are carried under R86-STOP-01 (CR92-WR-01 bears on the R92-S4 fix).
- R92-E01: the shard-3 frontmatter-test red is an accepted residual.

## Deviations from Plan

- The evidence map `C:/temp/v80-p92/plan/92-08-evidence.txt` (47 lines) holds the table's id rows, extracted from
  the committed table. I gathered the evidence first, from the SUMMARYs and from the `git log PLAN_BASE..HEAD`
  subjects and test `def` lines. I then wrote it straight into the table, not into a separate draft file.
- CHECK91 count: D92-05's "18" expands to 15 ids. This is disclosed in the table notes, and no ruling text is changed.
- No forbidden command was attempted. No src or test file was edited. STATE.md, ROADMAP.md and REQUIREMENTS.md were
  not touched.

## Record-rule re-check

`tests/test_planning_record_frontmatter.py` after the SUMMARY commit gave `EXIT=1`, `1 failed, 14 passed`.
The one failure is `test_new_summaries_carry_a_requirements_completed_list`, with exactly 2 problems. Both are the
92-05-SUMMARY.md frontmatter lines already ruled "Accept" under R92-E01. Neither names 92-08 or 92-DISPOSITION.
92-05-SUMMARY.md is left unedited, because the ruling chose Accept over Fix. No other record needed a fix.

## Self-Check: PASSED

92-DISPOSITION.md exists at bd08838619, and the check exits 0.
