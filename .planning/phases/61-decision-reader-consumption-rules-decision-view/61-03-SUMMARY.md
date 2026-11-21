---
phase: 61-decision-reader-consumption-rules-decision-view
plan: 03
subsystem: ems-v2-decision-reader
tags: [eview-01, sc2, sc3, d61-02, d61-03, d61-06, decision-view, tdd]
requires: [61-01 EV61-A (src/hayes_verify/ems_v2_decision_reader.py), 61-02 EV61-B]
provides: [docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md, tests/test_ems_v2_decision_view.py]
affects: [61-04 review (the view is frozen only at the phase end), 61-05]
tech-stack:
  added: []
  patterns: [committed view regenerated and byte-compared by a test, expectations from pre-registered literals and an independent Counter of the copy, in-memory follows-the-inputs legs]
key-files:
  created:
    - docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md
    - tests/test_ems_v2_decision_view.py
  modified:
    - tests/suite_shards.json (one added shard-3 row)
requirements: [EVIEW-01, EREAD-01, EREG-01]
decisions:
  - "Task 1 verify's src/docs clause read tracked paths only (-uno), the orchestrator's sanctioned substitute for the known untracked Wave 2D src paths"
metrics:
  duration: about 35 min
  completed: 2026-11-21
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

# Phase 61 Plan 03: the EMS 2.0.3 decision view Summary

The committed decision view lists all 80 controls, one row each in `control_id` order, each with its
decision state, result, resolution condition, rule and default. It was written only by
`write_decision_view()` through MOD's `render_decision_view`. A committed test regenerates it and
fails on any byte difference. The SC2 figures were measured exactly as pre-registered. MOD was not
edited.

## Commits

- EV61-C `4b01d7bb52de75b8c03364646d09c7d93239a055`: docs(61-03): EVIEW-01 decision view over the 80
  controls, generated from the v2 copy and the Phase 60 record; view tests and SC2 figures; R59-01
  shard-3 row (EVIEW-01, SC2, SC3). Parent = PLAN_BASE `f7a354ca60ca87b54f2c9a8b757a3c0e0837a435`.
  Name-status: A `docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md`, M `tests/suite_shards.json`,
  A `tests/test_ems_v2_decision_view.py`. Manifest diff: 1 insertion, 0 deletions,
  `        "tests/test_ems_v2_decision_view.py",` at line 112, between TP (line 111) and
  `tests/test_ems_v2_pin_copy.py`, not at the end of shard-3. The row script
  (`<SCRATCH>/61-03-shard-row.py`, written with the Write tool on the 61-02 contract) asserted the
  parsed manifest minus the row equals HEAD's and the bytes minus the row line equal HEAD's.
- This SUMMARY is committed alone afterwards.

## RED evidence (Task 1, nothing committed, view absent)

`<SCRATCH>/61-03-t1.txt`, pcount 0: `PYTEST_EXIT=1`; final line `1 failed, 7 passed in 0.37s`. The one
red node was `FAILED tests/test_ems_v2_decision_view.py::test_the_decision_view_is_the_generator_output`,
failing on `FileNotFoundError: ... docs\ems_v2\ems_v2_decision_view_riskmvp_42aa362c.md` (the view did
not exist). The other 7 nodes PASSED, the SC2 figures among them. Task 1 verify printed `TASK1_OK`
(with the substitution below).

## SC2 figures: measured vs pre-registered (61-01 Common)

| Figure | Pre-registered | Measured (view header / read) |
|--------|----------------|-------------------------------|
| controls | 80 | `controls: 80` |
| NOT_YET_DECIDED | 59 | `decision_state_NOT_YET_DECIDED: 59` |
| NO_RULE_WILL_BE_PUBLISHED | 18 | `decision_state_NO_RULE_WILL_BE_PUBLISHED: 18` |
| RULE_PUBLISHED | 3 | `decision_state_RULE_PUBLISHED: 3` |
| APPLICABLE | 21 | `result_APPLICABLE: 21` |
| NOT_APPLICABLE | 0 | `result_NOT_APPLICABLE: 0` |
| APPLICABILITY_UNRESOLVED | 59 | `result_APPLICABILITY_UNRESOLVED: 59` |
| CTRL-030, -039, -052 | APPLICABLE via NOT_ALL_MET | APPLICABLE, `ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET` |
| authority blob | `e8637ed0aa94f616be1edcb96edb65a4d5a6843e` | `authority_blob: e8637ed0aa94f616be1edcb96edb65a4d5a6843e` |

The 18 NO_RULE ids and the three compact rules matched the pre-registered literals
(`test_the_pre_registered_figures_hold`). No figure differed. The in-memory flip of one
NOT_YET_DECIDED control moved the rendered counts to 58 / 19 / 3.

## The view

- sha256 `f0b1ec9c09f54521495304d10434fc925dd659eed8f5f83bf306b24cf73f118d`, 113 lines, 80
  `| EMS-CTRL-NNN | ` rows; ASCII, LF only, one final newline (`VIEW_BYTES_OK`).
- Header: `authority_copy: docs/ems_v2/ems_v2_applicability_authority_2_0_3.json`,
  `target_record: docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json`,
  `target_commit: 42aa362c76980a934fbaa470e603b48c7ef4b0b7`, eight `fact_*: KNOWN_TRUE` lines.

## Runs

| Run | pcount | PYTEST_EXIT | final line | FAILED/ERROR/SKIPPED |
|-----|--------|-------------|------------|----------------------|
| Task 1 (TV alone, view absent) | 0 | 1 | `1 failed, 7 passed in 0.37s` | 1 (expected) |
| run (TV + TR + TP + pin copy + target classification + shard partition, row in) | 0 | 0 | `206 passed in 66.23s (0:01:06)` | 0 |
| post (POST_ROW_FILES, 15 files, after EV61-C) | 0 | 0 | `385 passed in 666.95s (0:11:06)` | 0 |

- All eight named TV tests PASSED in the run.
- STOP_NEW_RED_FINDING: the post run has 0 red nodes; `comm -23` against the 59 baseline is empty.
- Dispatch check `59-DISPATCH-CHECK.py.txt --end 4b01d7bb52de...` (`<SCRATCH>/61-03-check.txt`):
  exit 0, `PLANS 26`, `PROBLEMS 0`.

## Deviations from Plan

**1. [Rule 3 - Blocking] Task 1 verify src/docs clause (orchestrator-sanctioned substitution)**
- The literal clause `test -z "$(git status --porcelain -- src docs)"` printed
  `STOP_SRC_OR_DOCS_EDITED`, as the orchestrator forecast: the pre-existing untracked Wave 2D paths
  `src/hayes_verify/evaluator_families/` and `src/hayes_verify/evaluator_registry.py`.
- Substituted exactly `test -z "$(git status --porcelain -uno -- src docs)"`. Also confirmed that
  `git status --porcelain -uall -- src` equals its lines in `61-03-porc-before.txt` and that
  `git status --porcelain -uall -- docs` was empty before the view existed. The rest of the one-liner
  ran unchanged and printed `TASK1_OK`. No other clause was substituted.

**2. Minor (no plan change)**
- One line of TV was 102 columns on the first ruff run (E501) and was wrapped before any test ran.
- TV adds three small helpers beyond the plan's list (`_record`, `_rows_by_id`, `_changed_rows`)
  and in-memory `_with_doc` / `_with_record` mutant builders on the TR pattern. All expectations
  still come from the copy, the record or pre-registered literals.

No forbidden git verb was used or attempted, and no command was denied. There was no STATE.md,
ROADMAP.md or REQUIREMENTS.md edit, and no gsd-sdk `state.*`, `roadmap.*`, `phase.*` or
`requirements.*` call.

## Known Stubs

None.

## Worktree

Before-snapshots were taken at Task 1 start: porcelain 268, `-uall` 292, diff names 9, diff sha256
`d84eeab9...8e62`. The after-snapshots and `cmp` follow this SUMMARY's commit (Task 2 verify).

## Self-Check: PASSED

- FOUND: docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md and tests/test_ems_v2_decision_view.py,
  tracked at EV61-C.
- FOUND: commit 4b01d7bb52de75b8c03364646d09c7d93239a055, parent PLAN_BASE.
