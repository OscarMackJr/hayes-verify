---
phase: 90-inspection-screens
plan: 90-11
review_kind: gap-closure re-review
diff: 57927244f1..44269a60f9
reviewed: 2026-12-18T14:34:29Z
depth: standard
files_reviewed: 4
files_reviewed_list:
  - src/hayes_verify/demo6_console_server.py
  - src/hayes_verify/demo6_console_views.py
  - tests/test_demo6_console_inspection.py
  - tests/suite_shards.json
findings:
  critical: 0
  warning: 0
  info: 2
  total: 2
status: issues_found
---

# Phase 90: Gap-Closure Code Review Report (plan 90-11)

**Reviewed:** 2026-12-18T14:34:29Z
**Depth:** standard
**Files Reviewed:** 4
**Status:** issues_found (Info only)

## Summary

This review covers only the diff `57927244f1..44269a60f9`, under ruling R90-C4 ("One more round max"). The diff is
commit 830df3f31a (the RED tests) and commit 44269a60f9 (the fix). It changes four files:

- `_get_run_export` now calls `console.report_download` after the results-code refusal. When the report step answers
  `CONSOLE_OK`, the page is the unchanged two-link page. Otherwise the page answers 200 and passes the report code to
  the view. For `CONSOLE_REPORT_MISMATCH` it also passes the mismatch count.
- `render_export` gains the keyword-only parameters `report_code` and `count`. The new withheld view shows
  `REPORT_WITHHELD_TEXT`, the code block and, when there is a count, a "Mismatched claims" definition. It still offers
  the results.json, Run status and Runs links.
- Both module docstrings are corrected. The earlier docstring claim ("never offers a download that would refuse") is
  replaced by text that is now true, apart from the disclosed race (Disclosure 3).
- Two tests are added, and the shard counts move by +2.

The core (`demo6_console.py`) is untouched, so the fix is adapter only, as R90-C2/R90-C6 require.

**Evidence.**

- I ran `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` on `test_demo6_console_inspection.py`,
  `test_demo6_console_views.py`, `test_demo6_console_boundary.py` and `test_demo6_console_server.py`. Result:
  **107 passed**.
- I also ran an in-memory probe from the scratchpad. It wrote nothing to the repo: porcelain was still 266 afterwards,
  the plan's N0.
  - **P1.** `render_export(run_id)` with no keywords is byte-identical to the 90-10 version, which I loaded from
    `git show 57927244f1:...`.
  - **P2.** `report.render_report` was made to raise `RuntimeError("SECRET-DETAIL-XYZ")`. The Export page answered 200
    with `CONSOLE_STAGE_ERROR`, no report link, the results link present and no exception detail.
    `results.json` answered 200.
  - **P3, the Disclosure 3 race.** `run_status` saw the results step as OK, then `report_download`'s own build
    refused. The page answered 200 with that results-level code in place of the report link, and it still offered
    results.json. A follow-up results.json download answered 409. That is exactly the disclosed behaviour: a refused
    download, never a wrong byte. **It is no worse than disclosed.**
  - **P5.** A clean run's Export page still offers report.md.

**Verdict on CR90G-WR-01: CLOSED.**

| Requirement (R90-C2 read through R90-C6, "Per-download") | Observed |
|---|---|
| The Export page stays 200 when only the report step refuses | Yes. Both new tests, and P2 |
| The report.md link is withheld | Yes. `/export/report.md` is absent from the body in both tests and in P2 |
| The refusal code is shown | Yes. The `_coded(...)` assertion covers the code and its explanation |
| The mismatch count is shown, never the lines, for `CONSOLE_REPORT_MISMATCH` | Yes. The definition reads "Mismatched claims", 2, and the loop asserts no line appears |
| results.json is still offered and downloads | Yes. One results href, and the GET answers 200 |
| Adapter only | Yes. The core is untouched; only the server and views changed |
| The false docstring is corrected | Yes. Server lines 64-70 now match the behaviour, and Disclosure 3 names the race |
| D90-12, "A report download is never offered unless every claim re-resolves" | Holds. The link is rendered only when `report_download` answered OK, and that answer includes `claim_mismatches` |

No Critical or Warning finding is new. Two Info items follow. Under R90-C4 they are disclosed and carried, not
gap-planned.

Out of scope and not re-raised: CR90G-WR-02 (accepted, R90-C3), and CR90-IN-01..09 and CR90G-IN-01..03 (carried,
R90-C5).

## Narrative Findings (AI reviewer)

## Info

### CR90G2-IN-01: `render_export` treats any non-None `report_code`, including `CONSOLE_OK`, as a refusal

**File:** `src/hayes_verify/demo6_console_views.py:384-406`

**Issue:** The view uses `report_code is None` as its "offer the report" sentinel, not `report_code ==
CONSOLE_OK`. A caller that passes the core's answer code directly, which is the natural call, would render
`CONSOLE_OK` as a refusal: the link withheld, and "The report is not offered; its refusal code is shown below"
followed by `CONSOLE_OK`. Probe P4 confirmed that `render_export(run_id, report_code=CONSOLE_OK)` withholds the link.
The only caller today (`_get_run_export`, server lines 876-882) branches on OK first, so nothing ships wrong. That is
why this is Info.

**Fix:** In `render_export`, treat `report_code in (None, records.CONSOLE_OK)` as the offering case. Alternatively,
state in the docstring that `CONSOLE_OK` must never be passed. The first is a one-token change and does not alter the
default bytes.

### CR90G2-IN-02: The mismatch-count assertion is loose, and the generic report-step refusal path has no test

**File:** `tests/test_demo6_console_inspection.py` (the new
`test_the_export_page_shows_the_mismatch_count_in_place_of_the_report_link`, the `">2<"` assertions)

**Issue:**
- `assert ">2<" in body` matches any element whose whole text is `2`. It does not tie the 2 to the "Mismatched
  claims" term. Today the withheld Export page has no other definition list, so the assertion holds for the right
  reason, but a future added row could satisfy it.
- Neither new test covers a report-step code that is neither a render refusal nor a mismatch, such as
  `CONSOLE_STAGE_ERROR` from the core's catch-all. Probe P2 shows that path is correct now (200, the code, no detail,
  results.json offered), but no test pins it.

**Fix:** Assert the adjacent pair, `"<dt>Mismatched claims</dt>\n<dd>2</dd>"`. Optionally add a third case that
monkeypatches `report.render_report` to raise and asserts `CONSOLE_STAGE_ERROR`, the absence of the exception text,
and the results link.

---

_Reviewed: 2026-12-18T14:34:29Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
