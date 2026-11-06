# Phase 50 -- pre-registration addendum (the re-plan, 50-07..50-12)

Written by the planner on 2026-11-06 at HEAD `3007882d36`, before any edit of the re-plan, for the
orchestrator to commit with the plan files. It extends `50-PREREGISTRATION.md` and replaces none
of its figures. Each figure is cited to the record it comes from, or was measured by the planner
at `3007882d36` with `./.venv/Scripts/python.exe` and a read-only scratch script (no test run,
no write). This record rules on nothing. A figure that differs is a stop (template rule 14).

## Worktree at `3007882d36`

| Figure | Value | Source |
|---|---|---|
| Porcelain `git status --porcelain \| wc -l` (`N0`) | `268` | planner, measured |
| `sha256sum CLAUDE.md` | `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2` | `50-PREREGISTRATION.md` § Worktree |
| venv python processes | `0` | planner, `ps -W` count |
| `47-DEBT-ALL-CHECK.py.txt` (no argument) | `PROBLEMS 0` | planner, measured |

## A. The rulings the re-plan follows

| Item | Value | Source |
|---|---|---|
| All five clusters kept; all 13 stay expected | `Status: PERFORMED`; selections at `50-CHECKPOINT-XF.md:26`, `:42`, `:58`, `:74`, `:90` | `50-CHECKPOINT-XF.md` |
| R50-06 | `Not asked: no cluster's fix option was selected.` | `50-CHECKPOINT-XF.md:94` |
| Order | D50-04 constant, R50-07 run, D50-15 gate, EMS record #2, Nyquist | R50-11, `50-RULINGS-EXECUTE.md:67`, `:71` |
| No HXF fix plan | none is needed; no DEMO-0 test file is touched, so the gate takes no other `tests/test_demo0_*.py` | D50-15 (`50-CONTEXT.md:223-231`), R50-11 question (`50-RULINGS-EXECUTE.md:63`) |

The verbatim selection lines, measured: `Option selected (verbatim): "Keep as expected
(Recommended)"` on lines 26, 42 and 90 (sha256[:16] `b4fc22d8548d2000`), and `Option selected
(verbatim): "Keep as expected"` on lines 58 and 74 (sha256[:16] `0c2a3673a0f5a7ac`).

## B. Plan 50-07 (the D50-04 constant)

| Figure | Value | Source |
|---|---|---|
| `EXPECTED_FAILED_IDS` | 13, assignment at `scripts/suite_shard_tools.py:260` | planner, measured |
| `union_problems` default | `expected_failed=EXPECTED_FAILED_IDS`, `:398` | planner |
| union-check / measure-record calls | `union_problems(whole, texts)` at `:641` and `:726` | planner |
| record `known_failed_ids` | `sorted(EXPECTED_FAILED_IDS)` at `:536` | planner |
| prior-record re-check | `:835-837`, reads `EXPECTED_FAILED_IDS` | planner |
| tool length | 916 lines | planner |
| six_tools tests | 35 collected, 35 passed | `50-04-SUMMARY.md:88` |
| pinned union-check summary lines | `tests/test_suite_shard_six_tools.py:709`, `:1291-1292` | `50-04-SUMMARY.md:160-161` |
| default-equality assertion | `tests/test_suite_shard_six_tools.py:489-490` (`default == TOOLS["EXPECTED_FAILED_IDS"]`, a tuple comparison) | planner |
| shard-2 floor / recorded / margin | 755 / 1493 / 738 | planner, `floor50.py` method |
| After 50-07 | six_tools 37 collected; shard-2 floor 757, margin 736 | planner (2 new test functions) |

**Predicted red set of 50-07: empty.** The new constant equals `EXPECTED_FAILED_IDS` element by
element and in order (research S1, `50-RESEARCH.md:441`; R50-06 option text,
`50-RULINGS-PLAN.md:73`), so every reader of the defaults keeps its result. Any red is a stop.

Readers of 13 that stay byte-unchanged and green (`50-RESEARCH.md:417-422`):
`tests/test_suite_shard_six_measurement.py`, `tests/test_suite_shard_phase45_measurement.py`,
`tests/test_demo3_debt_suite_measurement.py`, `tests/test_v6_closing_packet.py`,
`tests/test_suite_shard_signed_list.py`. The committed `SUITE-MEASURE-PHASE-39/40/45.json` records
are not regenerated.

Each kept id's diagnosis entry (`50-XF-DIAGNOSIS.md`, heading line of `### #<n>`): #1 `:80`, #2
`:96`, #3 `:109`, #4 `:122`, #5 `:137`, #6 `:149`, #7 `:161`, #8 `:177`, #9 `:194`, #10 `:207`,
#11 `:221`, #12 `:233`, #13 `:253`. Ruling line by cluster: #1-#3 `50-CHECKPOINT-XF.md:26`;
#4-#7 `:42`; #8-#9 `:58`; #10-#11 `:74`; #12-#13 `:90`.

## C. Plan 50-08 (the R50-07 extra run)

The file list was measured by `p50-replan-files.py` (planner scratch). It reads every
`tests/...py` path and every bare `test_*.py` file name in the seven `4[0-6]-VALIDATION.md`
files, and every glob. It then removes the D50-15 gate set (§ D).

- **67** distinct named files exist at HEAD (0 missing). **46** are in the gate set. **21** are not:

  | File | Named by |
  |---|---|
  | `tests/test_aa4_launcher_purity.py` | 41 |
  | `tests/test_aa4_one_run_authorization_artifact.py` | 41 |
  | `tests/test_aa4_run_record_sink.py` | 41 |
  | `tests/test_aa4_suite_credential_sweep.py` | 41 |
  | `tests/test_aa4_suite_offline.py` | 41 |
  | `tests/test_d8_closure_records.py` | 41 |
  | `tests/test_demo1a_profile_boundaries.py` | 41, 42, 43, 44, 45 |
  | `tests/test_demo1b_consumption_record.py` | 40, 41, 42, 44 |
  | `tests/test_demo2_layer_confinement.py` | 41 |
  | `tests/test_demo3_debt_closure_allowlist.py` | 46 |
  | `tests/test_demo3_debt_pins.py` | 40 |
  | `tests/test_demo3_debt_seam_and_schema.py` | 41 |
  | `tests/test_demo3_fixture_run_seal.py` | 42 |
  | `tests/test_demo3_run_request_endpoints.py` | 46 |
  | `tests/test_demo3_run_request_gate.py` | 46 |
  | `tests/test_demo3_run_request_hygiene.py` | 46 |
  | `tests/test_demo3_run_request_packet.py` | 46 |
  | `tests/test_demo3_seam_isolation.py` | 41 |
  | `tests/test_lint_line_length_regression.py` | 40, 41, 42, 43, 44, 46 |
  | `tests/test_portfolio_purity.py` | 41 |
  | `tests/test_stream_identity_authority.py` | 41 |

- **Globs.** 41-46 name `tests/test_run_service_*.py` (all in the gate) and
  `tests/test_demo0_*.py`. The demo0 glob matches 31 tracked files. Two of them,
  `tests/test_demo0_summary.py` and `tests/test_demo0_terminal_determinism.py`, are gate files.
  **29** are not. The developer ruled R50-12, "All 50, glob included (Recommended)"
  (`50-RULINGS-EXECUTE.md:87`, sha256[:16] `401a443c33dcf3ce`), so 50-08 runs all 50.
- **Named tests.** 92 distinct `test_<name>` tokens; 3 are not defs (`test_demo0_`,
  `test_run_service_`, `test_demo0_summary`: glob and file-stem fragments). Two names are defined
  in files outside both sets (`tests/test_demo3_criteria_gate.py`,
  `tests/test_demo3_design_gate.py`). The same names are also defined in named files
  (`tests/test_v6_closing_gate.py`, `tests/test_v6_closing_packet.py`,
  `tests/test_demo3_run_request_gate.py`, `tests/test_demo3_run_request_packet.py`), which the
  rows cite, so those two files are not added.
- **Total: 50 files** (21 + 29). AST floor (the partition test's `ast_floor`): 305 + 507 = **812**.
  The collected count is recorded and must be at least 812. It is not otherwise predicted,
  because no collect-only run was made for the re-plan.
- None of the 8 files holding the 13 ids is in this list. **Pre-registered: 0 failed, 0 errors.**
  Any failure or error is a stop, reported verbatim.
- Runtime: all 31 demo0 files took "about 77 min" (`42-VALIDATION.md:33`). Phase 49's gate ran
  1119 demo0 tests inside 6863.76 s (`49-06-SUMMARY.md:54-56`). **Range to quote: 1.5 to 3 hours.**

## D. Plan 50-09 (the D50-15 gate)

Files: every `tests/test_run_service_*.py` (39), every `tests/test_suite_shard_*.py` (7),
`tests/test_demo3_debt_suite_measurement.py`, `tests/test_v6_closing_packet.py`,
`tests/test_v6_closing_gate.py`, and the 8 files of the 13 ids. That is 57 files: 39 run-service,
7 shard, and 11 named (`tests/test_demo3_debt_suite_measurement.py`, the two v6 files and the 8).

| Part | Collected | Source |
|---|---|---|
| run-service, 39 files | 1416 | `50-05-SUMMARY.md:173` (`1416 passed in 972.61s`) |
| shard, 7 files | 89 = 87 at the end of 50-04 + 2 from 50-07 | `50-04-SUMMARY.md:89` (129 over eight files, less demo3_debt's 42) |
| `tests/test_demo3_debt_suite_measurement.py` | 42 | `50-PREREGISTRATION.md` § B |
| v6 packet + gate | 50 + 63 | `49-06-SUMMARY.md:55` |
| the 8 files of the 13 | 64 + 11 + 33 + 134 + 19 + 4 + 14 + 44 = 323 | `50-RESEARCH.md:630-637` (collect-only, measured) |
| **Total** | **1983** | sum |

**Predicted final line: `13 failed, 1970 passed`**, every FAILED node one of the 13, and no
ERROR. The S13 pair (#10, #11) is predicted to fail with `subprocess.TimeoutExpired`, given the
333.37 s timed build against the 180 s bound (`50-XF-DIAGNOSIS.md:65-67`). A collected count
other than 1983 is a stop.

Runtime: run-service 972.61 s; the 13 ids alone 1094.13 s (R50-09, `50-RULINGS-EXECUTE.md:20`);
the eight shard and measurement files 151.47 s (`50-04-SUMMARY.md:89`); the rest of the 8 files
and the v6 files are not measured alone. **Range to quote: 1 to 2.5 hours.**

## E. Plan 50-10 (EMS record #2)

Record #1 printed lines (`50-EMS-RECORD.md:23-25`): `953901077f2a04fb3c7e335dfce392ca89950d3e`,
`feature/ems-aa3-archive-applicability-authority`, `118`. **Predicted for record #2: the same
three lines.** Equality is SC4. A difference is recorded verbatim and is a stop for the developer.

## F. Plans 50-11 and 50-12 (Nyquist)

Measured on raw bytes by `p50-replan-rows.py` (planner scratch). The "map rows" are the table
data rows under each file's `## Per-Task Verification Map` or `## Per-Requirement Verification
Map` heading, without header and separator rows.

| File | LF lines | CR | map rows | rows with no `test_` token (line numbers) | `- [ ]` | `- [x]` | nyquist / wave_0 |
|---|---|---|---|---|---|---|---|
| 40 | 110 | 0 | 24 | 10: 57, 58, 65, 66, 67, 68, 72, 73, 75, 76 | 6 | 5 | false / false |
| 41 | 86 | 0 | 7 | 0 | 8 | 0 | false / false |
| 42 | 86 | 0 | 6 | 0 | 13 | 0 | false / false |
| 43 | 109 | 0 | 27 | 1: 53 | 9 | 5 | true / false |
| 44 | 112 | 0 | 23 | 0 | 14 | 0 | false / false |
| 45 | 98 | 0 | 18 | 4: 45, 59, 60, 61 | 12 | 0 | true / false |
| 46 | 90 | 0 | 14 | 1: 54 | 10 | 0 | true / false |

- 119 map rows in all. The 16 rows with no `test_` token are the predicted lower bound of the
  gap list. The check computes the full list from the run evidence, and that list is not
  otherwise predicted.
- Cited lines that keep their text byte for byte: `41-VALIDATION.md:24`, `42-VALIDATION.md:33`,
  `43-VALIDATION.md:27` (`50-CONTEXT.md:220`).
- `43-VALIDATION.md` stays 109 LF lines with
  `test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate` exactly once, on
  line 65. `47-DEBT-ALL-CHECK.py.txt`'s `post_state` must still hold, and its no-argument run
  prints `PROBLEMS 0`.
- Every file's last line is `**Approval:** pending` (40:110, 41:86, 42:86, 43:109, 44:112, 45:98,
  46:90).
