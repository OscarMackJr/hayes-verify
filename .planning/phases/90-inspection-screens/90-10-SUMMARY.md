---
phase: 90-inspection-screens
plan: 10
subsystem: demo6-console
gap_closure: true
tags: [RCVIEW-01, RCVIEW-02, D90-03, D90-08, D90-10, D90-11, R90-C1, CR90-WR-01, CR90-WR-02, CR90-WR-03]
requires:
  - "90-08: _get_run_status, _refuse_view, the inspection test helpers and STORE_PLANTS"
  - "90-09: _get_run_export, the export routes and their tests"
provides:
  - "src/hayes_verify/demo6_console_server.py: _get_run_export refuses a non-OK results_code; _get_run_status refuses CONSOLE_RUN_NOT_FIXTURE"
  - "src/hayes_verify/demo6_console.py: approve_review checks a recorded approval before the approver"
  - "tests: 4 named tests (inspection 23, core 43, server 48); shard-6 1972, unsharded 10376"
affects: [90, 91]
tech-stack:
  added: []
  patterns:
    - "an adapter screen offers only what the core's results step can serve"
key-files:
  created:
    - .planning/phases/90-inspection-screens/90-10-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console_server.py
    - src/hayes_verify/demo6_console.py
    - tests/test_demo6_console_inspection.py
    - tests/test_demo6_console_core.py
    - tests/test_demo6_console_server.py
    - tests/suite_shards.json
key-decisions:
  - "Disclosures 1-4 of 90-10-PLAN.md, each an agent pick (Q8), not a ruling"
requirements-completed: []
requirements-contributed: [RCVIEW-01, RCVIEW-02]
duration: about 25 min
completed: 2026-12-18
---

# Phase 90 Plan 10: CR90-WR-01..03 gap closure Summary

This plan fixes three problems. The Export page now refuses with the results step's code whenever that code is not
`CONSOLE_OK`. Run Status of a run whose results step answers `CONSOLE_RUN_NOT_FIXTURE` is now the coded-refusal view
(409), with no manifest and no recorded events. And `approve_review` now checks for a recorded approval before it
checks the approver, so a refused approver posted to an approved review answers `CONSOLE_APPROVAL_EXISTS`. Each fix
has a named test that was committed first and failed by assertion on the code at BASE.

BASE = `872f168785e6b1834805a08791cbab3a78e2af30`. The plan sha256
`cc7e948e560bb68aaa1dede40b80b9a97092736385b5d3688a10cf87eecf1410` was confirmed before Task 1, and
`grep -c "def _get_run_export"` on the server printed 1.

## Ruling applied (verbatim)

R90-C1 (90-CHECKPOINT-CLOSE-RULINGS.md), selection: "Gap plan now, all three (Recommended)". The option as presented:
"plan 90-10 fixes WR-01..03, each with a named test written RED first; then re-review and re-verify before closing.
This matches R89-C1."

Scope, verbatim: "This ruling covers CR90-WR-01, CR90-WR-02 and CR90-WR-03 only. It does not dispose of any of
CR90-IN-01..09. Those stay undisposed until the developer rules on them; this ruling does not carry, accept or fold
them into the gap plan."

The re-review, re-verification and close are the orchestrator's next steps. They are not part of this plan.

## Commits

| Commit | Kind | Content |
|---|---|---|
| e365a4d4aa | test (Task 1, RED) | the four tests, the `_install_unmatched_label` helper, a docstring paragraph in the inspection file, and the shard row (1972 / 10376) |
| 07b1f1fac0 | fix (Task 2) | server: the `results_code` refusal in `_get_run_export`, the `CONSOLE_RUN_NOT_FIXTURE` refusal in `_get_run_status`, the amended Disclosure 6 comment, and a docstring paragraph. Core: the existence check moved above `approver_problem`, plus one docstring sentence. |
| (this commit) | docs | 90-10-SUMMARY.md |

`git show --name-status` output:
- e365a4d4aa lists exactly `M tests/suite_shards.json`, `M tests/test_demo6_console_core.py`,
  `M tests/test_demo6_console_inspection.py` and `M tests/test_demo6_console_server.py`.
- 07b1f1fac0 lists exactly `M src/hayes_verify/demo6_console.py` and `M src/hayes_verify/demo6_console_server.py`.

## The four tests, each against its finding

| Finding | Test | Proves |
|---|---|---|
| CR90-WR-01 (D90-11) | `tests/test_demo6_console_inspection.py::test_the_export_page_refuses_when_the_results_step_refuses` | The positive control is a clean Export page: 200, with the report.md link. Under the `STORE_PLANTS[1]` plant (`READ_CONTROL_SET_DIFFERS`, proved first by `plant_and_assert`) and under the label plant (`CONSOLE_RUN_NOT_FIXTURE`), each with its `run_status` precondition (OK, sealed, `results_code == code`): `/export` is the 409 coded view, with no download link; both downloads are 409 with the code; and Run Status has no Export link. |
| CR90-WR-02 (D90-08, D90-10) | `tests/test_demo6_console_inspection.py::test_a_non_fixture_run_status_is_refused_without_its_manifest` | The positive control is a clean Run Status: 200, holding all four needles (`<dt>Target repository</dt>`, `<dt>Commit</dt>`, `Recorded events`, the commit sha). Scope leg: `READ_CONTROL_SET_DIFFERS` is still 200 inline, with the manifest. Label leg: 409 coded view of `CONSOLE_RUN_NOT_FIXTURE` with the fixture-run label (D90-10); none of the four needles, the target repository or `unmatched` appears. |
| CR90-WR-03 (D90-03) | `tests/test_demo6_console_core.py::test_a_recorded_approval_wins_over_a_refused_approver` | After a recorded approval, the approvers `""`, `"   "`, `"Ada\x01"` and `"Ada\u200bLovelace"` each answer `CONSOLE_APPROVAL_EXISTS`. The approval bytes are unchanged, and the read-back approver is `Ada Lovelace`. |
| CR90-WR-03 (D90-03) | `tests/test_demo6_console_server.py::test_a_refused_approver_on_an_approved_review_answers_approval_exists` | `approver=`, `approver=%01` and `approver=Ada%E2%80%8BLovelace` on an approved review each answer 409. Each response has the code and its fixed explanation, no `name="approver"` field, no `\x01` and no `\u200b`, and the approval bytes are unchanged. The Authorization page is still 200 with the recorded approver, `Approved at`, and no form. |

## Decisions honoured (from 90-CONTEXT.md, as summarised in the plan)

- **D90-03:** a Cc/Cf approver on an unapproved review is still refused exactly as before. Only the order of the
  two checks changed. `test_an_approver_with_a_control_or_format_character_is_refused`,
  `test_an_approver_with_a_control_or_format_character_shows_a_field_error` and
  `test_a_blank_approver_shows_a_field_error_beside_the_field` pass unchanged.
- **D90-08:** an unsealed run still shows its manifest, its events and the coded notice.
  `test_an_unsealed_run_shows_status_and_refuses_the_rest` passes unchanged.
- **D90-10:** the coded-refusal view keeps the code, the explanation, the fixture-run label and both links. `_coded`
  asserts all of these in the new tests. No view was edited.
- **D90-11:** the Export page offers its two downloads only when the results step answers OK.

## Agent picks (Q8), not rulings

These are Disclosures 1-4 of 90-10-PLAN.md, as implemented:
1. **WR-01 fix site:** the adapter. In `_get_run_export`, after the `sealed` check, a `results_code` other than
   `CONSOLE_OK` goes to `_refuse_view` with that code. An unsealed run keeps `CONSOLE_RUN_NOT_SEALED`.
2. **WR-02 approach:** the reviewer's first approach. `_get_run_status` sends `CONSOLE_RUN_NOT_FIXTURE` to
   `_refuse_view` (409, through `_OTHER_STATUS`). The core's `run_status` answer is unchanged. This amends 90-08
   Disclosure 6 for the label code only.
3. **WR-03 fix site:** the core. The block `path = directory / APPROVAL_FILE_NAME` plus the
   `is_symlink() or exists()` refusal now sits directly after the `_review_problem_for` refusal. Nothing else moved:
   the `FileExistsError` race mapping stays, and `_post_approve` is not edited.
4. **Test names and helper:** the four names above, plus one module-level helper, `_install_unmatched_label`.
   `_planted_answers` is not edited.

## Not changed by this plan (recorded, not disposed)

These items are neither accepted nor carried. They are recorded here only as not changed by this plan, and they
remain the developer's to rule on.
- **The runs index.** `GET /runs` still lists each run's manifest rows under the page frame's fixture-run label. It
  was not touched.
- **CR90-IN-01..09.** Untouched, including IN-02 (the `render_refusal` branch for `CONSOLE_ENVELOPE_MALFORMED`).
- **A report download that refuses while the results step answers OK** (`CONSOLE_REPORT_MISMATCH` or a report-render
  refusal). In that case the Export page still offers report.md. This was not changed.

## Pre-registered figures as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| dispatch | HEAD 872f168785, plan sha256 cc7e..1410, `def _get_run_export` count 1 | as stated |
| porcelain N0 | 266 at dispatch, after every commit, after execution | 266 at dispatch, after e365a4d4aa, after 07b1f1fac0 |
| inspection / core / server collected | 21 / 42 / 47 -> 23 / 43 / 48 | 21 / 42 / 47 (`90-10-collect0.txt`) -> 23 / 43 / 48 (`90-10-collect1.txt`) |
| pages / views collected | 22 / 13, unchanged | 22 / 13 |
| eight demo6 files collected | 255 -> 259 | 255 -> 259 |
| shard-6 / unsharded | 1968 / 10372 -> 1972 / 10376; files unchanged | `shard-6 1972 10376 65 True` |
| Task 1 RED | `2 failed, 21 passed` / `1 failed, 42 passed` / `1 failed, 47 passed`; exits 1/1/1 | `inspection 1 2 failed, 21 passed in 10.60s`; `core 1 1 failed, 42 passed in 9.27s`; `server 1 1 failed, 47 passed in 1.97s` |
| RED failing nodes | the four new tests | exactly the four |
| non-assertion / forbidden-error grep | 0 / 0 | 0 / 0 |
| post1 | exit 0, `12 passed` | exit 0, `12 passed in 28.88s` |
| Task 2 green | `114 passed` | exit 0, `114 passed in 21.28s` |
| verify set | exit 0, `362 passed` | exit 0, `362 passed in 108.48s`; 0 FAILED/ERROR lines |
| walk | `DANGLING 0` | `DANGLING 0` |
| closure measurement | identical before/after and to `90-09-measure1.txt` | `MEASURE_EQUAL`, `MEASURE_EQUAL_90_09` |
| RESULT_CODES / EXPLANATIONS | 29 / 37 | 29 / 37 |
| module-count pin (`len(outside) == 72`) | 1 | 1 |
| import lines server / core | 15 / 19 | 15 / 19 |
| noqa server / core | 0 / 14 | 0 / 14 |
| `consumption` core; forbidden substrings server | 1; 0 | 1; 0 |
| pages / views / records untouched since BASE | (rule) | `untouched 0` |
| approve_review order (inspect) | existence check before `approver_problem` | `True`, `c.__file__` under `C:\temp\standars\hayes-verify\src` |
| commits | 3 | 3 (RED, fix, this SUMMARY) |

## Evidence lines

- RED (`C:/temp/v80-p90/90-10-red-*.txt`). Each test failed at its designated RED assertion, after its plant
  preconditions had passed:
  - `FAILED tests/test_demo6_console_inspection.py::test_the_export_page_refuses_when_the_results_step_refuses - AssertionError: store`
    (`assert 200 == 409`, at `assert status == 409, plant`)
  - `FAILED tests/test_demo6_console_inspection.py::test_a_non_fixture_run_status_is_refused_without_its_manifest - assert 200 == 409`
  - `FAILED tests/test_demo6_console_core.py::test_a_recorded_approval_wins_over_a_refused_approver - AssertionError: ''`
    (`assert 'CONSOLE_APPROVER_MISSING' == 'CONSOLE_APPROVAL_EXISTS'`)
  - `FAILED tests/test_demo6_console_server.py::test_a_refused_approver_on_an_approved_review_answers_approval_exists - AssertionError: b'approver='`
    (`assert 422 == 409`)
- Green: `90-10-green.txt`. Set: `90-10-set.txt`. Walk: `90-10-walk.txt`. Measure: `90-10-measure0.txt` and
  `90-10-measure1.txt`. post1: `90-10-post1.txt`.
- `ruff check` on the five edited `.py` files: `All checks passed!` (`--fix` was never used).
- `ruff format --check` is clean on the inspection and server test files and on the server module. It reports one
  hunk each in `tests/test_demo6_console_core.py` (line 267) and `src/hayes_verify/demo6_console.py` (line 330,
  `_marker_problem`). Both hunks already exist at BASE (checked on `git show BASE:<path>` copies), and neither touches a
  line this plan edited. See Deviations.
- post2 (`tests/test_planning_record_frontmatter.py`) runs after this commit. Its result goes to the orchestrator.

## Threat rows (90-10-PLAN.md T-90-78..85)

- T-90-78: `test_the_export_page_refuses_when_the_results_step_refuses` failed at RED and passed in green and in the
  set, over the store plant and the label plant.
- T-90-79: `test_a_non_fixture_run_status_is_refused_without_its_manifest` failed at RED and passed in green and in
  the set. Its positive control proved all four needles live.
- T-90-80: the core and server WR-03 tests both failed at RED and passed in green and in the set.
- T-90-81: the new core test asserts unchanged approval bytes after each refused approver.
  `test_approval_is_write_once_and_requires_an_approver` and `test_two_concurrent_approvals_give_approval_exists`
  passed unchanged in green and in the set.
- T-90-82: the server WR-03 test asserts no `\x01` and no `\u200b` in the body.
  `test_an_approver_with_a_control_or_format_character_shows_a_field_error` passed unchanged in the set.
- T-90-83: the scope leg (`READ_CONTROL_SET_DIFFERS` 200 inline) passed. `test_the_export_page_offers_two_downloads`
  and `test_an_unsealed_run_shows_status_and_refuses_the_rest` passed unchanged in green and in the set.
- T-90-84: the RED failing nodes were exactly the four tests, with a non-assertion count of 0 and a forbidden-error
  grep of 0. Each plant was proved by `plant_and_assert` and by the `run_status` preconditions.
- T-90-85: the protected-worktree and pin checks held:
  - porcelain 266 after every commit, with the exact name-status for each commit;
  - commit count 3;
  - shard one-liner `shard-6 1972 10376 65 True`;
  - `MEASURE_EQUAL_90_09`;
  - `c.__file__` under this repository's `src`;
  - the boundary and profile-boundaries files in the set.

## Deviations from Plan

No deviation changes a figure, a contract or a test assertion.
1. **The Edit tool wrote a literal U+200B for `\u200b`.** When I wrote the two WR-03 tests, the Edit tool put a
   literal zero-width space where the `\u200b` escape should be, once in each of the core and server test files. ruff
   flagged both (PLE2515). A one-purpose script, `C:/temp/v80-p90/90-10-zwsp-fix.py`, replaced exactly one literal per
   file with the `\u200b` escape, asserting a count of 1 first. This happened before the RED commit. The committed
   test lines are ASCII; no added line holds a non-ASCII byte.
2. **Two pre-existing `ruff format --check` hunks.** These are the core test file line 267 and
   `src/hayes_verify/demo6_console.py` line 330. They are present at BASE and are outside the lines this plan edited.
   Reformatting them would be out of scope, so they were left alone and are recorded here. The plan's acceptance
   criteria ("the format check reports every file already formatted" / "the format check is clean") therefore read as
   "no new format finding", not "the file is clean".
3. **Helper inlining.** The plan says the store plant is "proved first as above". I wrote that proof inline in both
   inspection tests rather than adding a second helper, so that Disclosure 4's single module-level helper holds.

## Known Stubs

None.

## Self-Check: PASSED

- Files exist: `src/hayes_verify/demo6_console_server.py`, `src/hayes_verify/demo6_console.py`, the three test files,
  `tests/suite_shards.json`, this SUMMARY.
- Commits exist: e365a4d4aa, 07b1f1fac0.
