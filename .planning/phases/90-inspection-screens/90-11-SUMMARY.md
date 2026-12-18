---
phase: 90-inspection-screens
plan: 11
subsystem: demo6-console
gap_closure: true
tags: [RCVIEW-02, D90-10, D90-11, D90-12, D90-13, R90-C2, R90-C6, R90-C4, CR90G-WR-01]
requires:
  - "90-09: _get_run_export, _get_report_download, the export routes and the REPORT and mismatch plants"
  - "90-10: the results-step refusal in _get_run_export and its test"
provides:
  - "src/hayes_verify/demo6_console_server.py: _get_run_export asks console.report_download and passes a refusing report code (and the mismatch count) to views.render_export, page 200"
  - "src/hayes_verify/demo6_console_views.py: render_export(run_id, *, report_code=None, count=None) and REPORT_WITHHELD_TEXT"
  - "tests: 2 named tests (inspection 25); shard-6 1974, unsharded 10378"
affects: [90, 91]
tech-stack:
  added: []
  patterns:
    - "refusal is per download: a refusing step replaces only its own link with its code"
key-files:
  created:
    - .planning/phases/90-inspection-screens/90-11-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console_server.py
    - src/hayes_verify/demo6_console_views.py
    - tests/test_demo6_console_inspection.py
    - tests/suite_shards.json
key-decisions:
  - "Disclosures 1-5 of 90-11-PLAN.md, each an agent pick (Q8), not a ruling"
requirements-completed: []
requirements-contributed: [RCVIEW-02]
duration: about 20 min
completed: 2026-12-18
---

# Phase 90 Plan 11: CR90G-WR-01 gap closure Summary

The Export page now offers report.md only when `console.report_download` answers `CONSOLE_OK`. When only the report
step refuses (`REPORT_VALUE_UNSAFE`, `CONSOLE_REPORT_MISMATCH` or any other report-step code), the page stays 200. The
report link is replaced by the code and its fixed explanation, plus the `Mismatched claims` count for
`CONSOLE_REPORT_MISMATCH` (never a line), and results.json is still offered. A results-step refusal still makes the
whole page the 409 coded view (90-10). The false server docstring clause is gone, and the true two-step invariant is
stated. Both named tests were committed first and failed by assertion at `report link offered` on the code at BASE.

BASE = `57927244f1309930a786b1d9e0b21ccf35db064c` (contains PLANS 57927244f1, R90-C6 c6ade73b6d and the 90-10 SUMMARY
cf8fc872f3; checked with `git rev-list HEAD`). The plan sha256
`cecb6ddfdfa3247ddc4ea5c66a52b0ab67cb39b817d016bc12de5085a4c1ad0c` was recomputed and matched before Task 1. Both
dispatch greps (`def _get_run_export`, `def test_the_export_page_refuses_when_the_results_step_refuses(`) printed 1.

## Rulings applied (verbatim)

R90-C2 (90-CHECKPOINT-CLOSE-RULINGS.md), selection: "Gap plan 90-11 (Recommended)". The option as presented: "A
small fix: the Export page also refuses when the report step refuses, with a test written RED first. The fix is in
the adapter only."

R90-C6 (the reading of R90-C2 for this plan), selection: "Per-download (Recommended)". The option as presented: "The
Export page stays 200. When the report step refuses, the report.md link is replaced by its refusal code (and the
mismatch count for CONSOLE_REPORT_MISMATCH), and results.json is still offered. This matches D90-12 and the
reviewer's fix option 1. It is adapter only, and the docstring at server.py:57-58 is corrected."

R90-C4 (stopping rule), selection: "One more round max (Recommended)". The option as presented: "If 90-11 runs, its
re-review covers only the 90-11 diff. Anything new below Critical is disclosed and carried, not gap-planned, and then
the phase verifies and closes."

Scope fences from the same sitting:
- R90-C3, "Accept and disclose (Recommended)", accepts CR90G-WR-02. Not touched by this plan.
- R90-C5, "Carry all to Ph 91 (Recommended)": "This ruling carries CR90-IN-01..09 and CR90G-IN-01..03 to Phase 91.
  None of them is fixed in Phase 90, and none is in 90-11." Not touched, including CR90G-IN-01 (the
  `render_coded_refusal` Run status self-link) and CR90G-IN-02 (`_post_approve`'s `links=()`).

## Commits

| Commit | Kind | Content |
|---|---|---|
| 830df3f31a | test (Task 1, RED) | the two tests, a module-docstring paragraph and a section banner in the inspection file; shard-6 row 1974 / 10378 |
| 44269a60f9 | fix (Task 2) | server: `report_download` asked in `_get_run_export` after the results check; docstring corrected and plan 11 paragraph added. Views: `REPORT_WITHHELD_TEXT`, `render_export` keywords, one module-docstring agent-pick line |
| (this commit) | docs | 90-11-SUMMARY.md |

`git show --name-status`:
- 830df3f31a lists exactly `M tests/suite_shards.json` and `M tests/test_demo6_console_inspection.py`.
- 44269a60f9 lists exactly `M src/hayes_verify/demo6_console_server.py` and `M src/hayes_verify/demo6_console_views.py`.

## The two tests, each against its leg of CR90G-WR-01

| Leg | Test | Proves |
|---|---|---|
| report-render refusal (`REPORT_VALUE_UNSAFE`; D90-11, D90-12) | `tests/test_demo6_console_inspection.py::test_the_export_page_withholds_a_refused_report_link` | Positive control: clean `/export` 200 with the report href once. Plant proved first (`build_results` returns a dict, `render_report` raises `REPORT_VALUE_UNSAFE`), then the core preconditions (`run_status` OK, sealed, `results_code` OK; `report_download` `REPORT_VALUE_UNSAFE`). `/export` is 200, holds no report href and no `/export/report.md`, holds the results href once, passes `_coded` for the code, and holds no backtick. report.md 409 with the code; results.json 200. After `monkeypatch.undo()` the digest listing equals the one taken before, and `/export` again offers the report href once. |
| `CONSOLE_REPORT_MISMATCH` (D90-12) | `tests/test_demo6_console_inspection.py::test_the_export_page_shows_the_mismatch_count_in_place_of_the_report_link` | Positive control as above. Under the in-memory `claim_mismatches` plant, `report_download` answers `CONSOLE_REPORT_MISMATCH` with value 2. `/export` is 200, holds no report href, holds the results href once, passes `_coded`, holds `<dt>Mismatched claims</dt>` and `>2<`, and holds neither mismatch line. report.md 409 with the code, `>2<` and no line; results.json 200. Restoration leg as above. |

## Decisions honoured

- **D90-11:** a clean run's Export page is unchanged byte for byte: the default `render_export` sha256 is
  `8c303aad5605ea61b042f758657b0ac54b32c2319bbb76fa51bf309e8a6f7043` before and after, and
  `test_the_export_page_offers_two_downloads` and the views tests passed unchanged.
- **D90-12:** the Export page shows the mismatch count, never a line, and keeps the results.json link.
- **D90-10:** the code is shown through the existing `_code_block`; the page keeps the fixture-run label frame and
  the Run status and Runs links (asserted by `_coded`).
- **D90-13:** `results_download` and the results.json bytes are untouched.

## Agent picks (Q8), not rulings

Disclosures 1-5 of 90-11-PLAN.md, as implemented:
1. **Fix site (adapter only).** `_get_run_export` calls `console.report_download(state.workspace, subject,
   real_root=state.real_root)` after the 90-10 results-code refusal. `CONSOLE_OK` renders `views.render_export(subject)`
   as before; any other code renders `views.render_export(subject, report_code=code, count=count)` at 200, with
   `count` the answer's value only for `CONSOLE_REPORT_MISMATCH` (the same rule as `_get_report_download`). The core
   is not edited.
2. **View shape.** `render_export(run_id, *, report_code=None, count=None)`. With `report_code is None` the body is
   built from the same pieces in the same order as before. Otherwise: heading, `REPORT_WITHHELD_TEXT`,
   `_code_block(report_code)`, the `Mismatched claims` definition when `count is not None`, then the results.json,
   Run status and Runs links. `REPORT_WITHHELD_TEXT` is the exact Disclosure 2 text, ASCII.
3. **Race between the two reads.** Recorded, not tested: a store change between the two reads may give a non-report
   code (`STORE_*`, `CONSOLE_STAGE_ERROR`), which is shown in place of the report link on a 200 page while the
   results.json download re-checks on its own.
4. **Test names and plants.** The two names above; the REPORT plant from `test_a_report_refusal_renders_the_coded_view`
   and the mismatch plant from `test_a_claim_mismatch_refuses_only_the_report_download`. No helper added, no existing
   test edited.
5. **Docstrings.** Server: the clause ", so it never offers a download that would refuse" removed from the plan 10
   paragraph (reflowed), and a "Phase 90 plan 11 (R90-C2, R90-C6)" paragraph added. Views: one "Agent pick (Q8), not a
   ruling:" line. Inspection: one module-docstring paragraph.

Orchestrator pick, recorded here as dispatched: the executor context stop was set at 85% (the context-monitor hook
starts executors at about 65%), not the 60% rule. It was not reached.

## Not changed by this plan (recorded, not disposed)

- **CR90G-WR-02** (the runs index and Run Status under the fixture label): accepted by R90-C3. Not touched.
- **CR90-IN-01..09 and CR90G-IN-01..03:** carried to Phase 91 by R90-C5. Not touched, including CR90G-IN-01 and
  CR90G-IN-02, which sit in files this plan edits.
- **`demo6_console.py`** (core), `demo6_console_pages.py`, `demo6_console_records.py`: byte-unchanged since BASE.
- **The Run Status and Results pages' Export link:** unchanged; the Export page is still 200 when only the report
  refuses.
- **The pre-existing `ruff format` hunk in views `_code_block`:** not reformatted.

## Pre-registered figures as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| dispatch | BASE 57927244f1, plan sha256 cecb..ad0c, two dispatch greps 1 / 1 | as stated |
| porcelain N0 | 266 at dispatch, after every commit, after execution | 266 at dispatch (`90-11-porc0.txt`), after 830df3f31a, after 44269a60f9 |
| inspection / views / server / core collected | 23 / 13 / 48 / 43 -> 25 / 13 / 48 / 43 | 23 / 13 / 48 / 43 (`90-11-collect0.txt`) -> 25 / 13 / 48 / 43 (`90-11-collect1.txt`) |
| eight demo6 files collected | 259 -> 261 | 259 -> 261 |
| shard-6 / unsharded; files | 1972 / 10376 -> 1974 / 10378; 65 | `shard-6 1972 10376 65 True` -> `shard-6 1974 10378 65 True` |
| Task 1 RED | `2 failed, 23 passed`, exit 1 | `inspection 1 2 failed, 23 passed in 12.06s` |
| RED failing nodes | the two new tests | exactly the two |
| `report link offered` count | 2 | 2 |
| non-assertion / forbidden-error grep | 0 / 0 | 0 / 0 |
| post1 | exit 0, `12 passed` | exit 0, `12 passed in 29.85s` |
| Task 2 green | exit 0, `86 passed` | exit 0, `86 passed in 13.63s` |
| verify set | exit 0, `364 passed` | exit 0, `364 passed in 109.31s (0:01:49)`; 0 FAILED/ERROR lines |
| walk | `DANGLING 0` | `DANGLING 0` |
| closure measurement | identical before/after and to `90-10-measure1.txt` | `90-11-measure0.txt` equal to `90-10-measure1.txt` before the first edit; `MEASURE_EQUAL`, `MEASURE_EQUAL_90_10` after |
| RESULT_CODES / EXPLANATIONS | 29 / 37 | 29 / 37 |
| module-count pin (`len(outside) == 72`) | 1 | 1 |
| import lines server / views | 15 / 11 | 15 / 11 |
| noqa server / views | 0 / 0 | 0 / 0 |
| forbidden substrings server / views | 0 / 5 | 0 / 5 |
| default `render_export` sha256 | `8c303aad...7043` before and after | `8c303aad5605ea61b042f758657b0ac54b32c2319bbb76fa51bf309e8a6f7043` before and after; `v.__file__` under `C:\temp\standars\hayes-verify\src` |
| `ruff format --diff` hunks views / server / inspection | 1 (pre-existing `_code_block`) / 0 / 0, before and after | 1 / 0 / 0 before; 1 / 0 / 0 after; `<p><code>` removed-line grep 1 |
| core, pages, records untouched since BASE | `git diff --quiet` exit 0 | `untouched 0` |
| false clause | 1 -> 0 | 1 -> 0 |
| `clause_ws` (checker W1) | 1 -> 0 | `clause_ws 1` -> `clause_ws 0` |
| `Phase 90 plan 11 (R90-C2, R90-C6)` in server (checker W2) | 0 -> 1 | 0 -> 1 |
| `CR90G-WR-01` in server | at least 1 | 2 |
| anchored `report_answer = console.report_download(` | 1 | 1 |
| moving pins | only the shard-6 row | only the shard-6 row |
| commits | 3 | 3 (RED, fix, this SUMMARY) |

## Evidence lines

- RED (`C:/temp/v80-p90/90-11-red-inspection.txt`), each at its designated assertion after its plant preconditions
  passed:
  - `FAILED tests/test_demo6_console_inspection.py::test_the_export_page_withholds_a_refused_report_link - AssertionError: report link offered`
    (`assert 'href="/runs...t/report.md"' not in '<!DOCTYPE h...'`)
  - `FAILED tests/test_demo6_console_inspection.py::test_the_export_page_shows_the_mismatch_count_in_place_of_the_report_link - AssertionError: report link offered`
- Green: `90-11-green.txt` (86 passed). Set: `90-11-set.txt` (364 passed). Walk: `90-11-walk.txt`. Measure:
  `90-11-measure0.txt`, `90-11-measure1.txt`. post1: `90-11-post1.txt`. Baselines: `90-11-base.txt`,
  `90-11-porc0.txt`, `90-11-base-counts.txt`, `90-11-collect0-eight.txt`.
- `ruff check` on the three edited `.py` files: `All checks passed!` (`--fix` never used; only read-only format
  checks).
- post2 (`tests/test_planning_record_frontmatter.py`) runs after this commit; its result goes to the orchestrator.

## Threat rows (90-11-PLAN.md T-90-86..93)

- T-90-86: both named tests failed at RED at `report link offered` and passed in green and in the set.
- T-90-87: the mismatch test asserts both `MISMATCH_LINES` entries absent from the Export page and from the report.md
  409; the REPORT test asserts no backtick on the page. Both passed.
- T-90-88: both new tests assert `body.count(results_href) == 1`, a 200 results.json and a restoration leg.
  `test_the_export_page_offers_two_downloads`, `test_the_export_view_offers_two_download_links` and
  `test_the_export_page_refuses_when_the_results_step_refuses` passed unchanged in green and in the set; the default
  `render_export` sha256 is unchanged.
- T-90-89: the REPORT test's `_digest_listing(ws)` is equal before and after the page and both downloads;
  `test_no_file_is_written_during_a_download` and `test_no_inspection_get_changes_state` passed in the set.
- T-90-90: false-clause grep 0, `clause_ws 0`, `CR90G-WR-01` count 2, `Phase 90 plan 11 (R90-C2, R90-C6)` count 1.
- T-90-91: failing nodes exactly the two, `report link offered` count 2, non-assertion 0, forbidden-error grep 0;
  each test proves its plant and asserts the `run_status` / `report_download` preconditions.
- T-90-92: `untouched 0`; imports 15 / 11; `MEASURE_EQUAL_90_10`; boundary and profile-boundaries files passed in the
  set.
- T-90-93: porcelain 266 after every commit; exact name-status per commit; commit count 3; shard one-liner
  `shard-6 1974 10378 65 True`; `v.__file__` under this repository's `src`; shard partition and completeness passed in
  the set.

## Deviations from Plan

No deviation changes a figure, a contract or a test assertion.
1. **The server comment is two lines, not one.** The plan's comment text ("CR90G-WR-01 (D90-12, R90-C6): a refusing
   report step replaces only the report link; results.json stays offered.") is over 100 columns at four-space indent,
   so it is wrapped across two comment lines with the text unchanged.
2. **The refusing call goes through a local `page`.** `_html(handler, 200, views.render_export(subject,
   report_code=..., count=count))` would exceed 100 columns; it is written as `page = views.render_export(...)`
   then `_html(handler, 200, page)`. Same call, same keywords.
3. **`REPORT_WITHHELD_TEXT` is a parenthesised two-part literal** to stay within 100 columns; the value is the exact
   Disclosure 2 text.
4. **A self-introduced format hunk was corrected before commit.** The first `render_export` signature was split over
   three lines; `ruff format --diff` showed a second views hunk, so the signature was rejoined onto one 100-column line
   with the Edit tool. The views hunk count then read 1 (the pre-existing `_code_block` hunk). Nothing was committed in
   between.
5. **The BASE ancestry check used `git rev-list HEAD | grep`.** The guard hook denies `git merge-base` (its `merge`
   ban). All three required commits were found.

## Closing note (R90-C4)

Per R90-C4, the re-review that follows covers only the 90-11 diff (830df3f31a and 44269a60f9). Anything new below
Critical is disclosed and carried, not gap-planned; then the phase verifies and closes.

## Known Stubs

None.

## Self-Check: PASSED

- Files exist: `src/hayes_verify/demo6_console_server.py`, `src/hayes_verify/demo6_console_views.py`,
  `tests/test_demo6_console_inspection.py`, `tests/suite_shards.json`, this SUMMARY.
- Commits exist: 830df3f31a, 44269a60f9.
