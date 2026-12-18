---
phase: 90-inspection-screens
plan: 09
subsystem: demo6-console
tags: [RCVIEW-01, RCVIEW-02, D90-06, D90-07, D90-11, D90-12, D90-13, SC2, RCBND-04]
requires:
  - "90-05: report_download, results_download and review_run_id in the core; CONSOLE_REPORT_MISMATCH"
  - "90-06: the single exempt ledger read in the core (R90-P2)"
  - "90-07: views.render_export and render_coded_refusal(count=)"
  - "90-08: the inspection routes, _RUN_ROUTE_PATTERN, _refuse_view and the inspection test helpers"
provides:
  - "src/hayes_verify/demo6_console_server.py: _redirect_run_id, _run_line, the D90-07 redirect, GET /runs/<run_id>/export, /export/report.md, /export/results.json, _download"
  - "src/hayes_verify/demo6_console_pages.py: RUN_NOT_STARTED_TEXT; run_link and run_note keywords on render_authorize and render_result; the /runs link beside the run-listing sentence"
  - "tests/test_demo6_console_inspection.py: 9 more tests (21 in all); shard-6 1968, unsharded 10372"
affects: [90, 91]
tech-stack:
  added: []
  patterns:
    - "a review's run is read from the store ledger through console.review_run_id on every request; nothing is held in memory"
    - "downloads are the core's bytes served unaltered through handler._respond with fixed filenames"
key-files:
  created:
    - .planning/phases/90-inspection-screens/90-09-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console_server.py
    - src/hayes_verify/demo6_console_pages.py
    - tests/test_demo6_console_inspection.py
    - tests/test_demo6_console_server.py
    - tests/suite_shards.json
key-decisions:
  - "Disclosures 1-7 of 90-09-PLAN.md, each an agent pick (Q8), not a ruling"
requirements-completed: []
requirements-contributed: [RCVIEW-01, RCVIEW-02]
duration: about 35 min
completed: 2026-12-17
---

# Phase 90 Plan 09: Ledger run link, Start redirect and Export downloads Summary

The Authorization and Start result pages now link to the review's run. The run is read from the store ledger entry
through `console.review_run_id` on every request, so the link survives a restart. A Start whose envelope carries a
well-formed run id now gets a 303 to Run Status. The Export page offers `report.md` and `results.json`, both served
unaltered from the core as attachments, with nothing written. A claim mismatch or a REPORT-class refusal refuses only
the report. Nine new socketless handler tests prove this over real fixture runs in `tempfile` workspaces. They also
close SC2's last class, REPORT.

BASE = `8680b1e94f7e0b8fed26a63fed8dfec47d2ccfd1`. The plan commit (cc2e57f13d) and plan sha256
(`c9e78f7adf523d3aefbbb370fa8a1275eb4f6a84a93c238d9b38ddd0c5cfd26c`) were confirmed before Task 1, and
`grep -c "_RUN_ROUTE_PATTERN"` on the server printed 3. Pages import-line count at BASE: 8
(`C:/temp/v80-p90/90-09-base-imports.txt`).

## Commits

| Commit | Kind | Content |
|---|---|---|
| 2a59825941 | test (Task 1, RED) | pages: `RUN_NOT_STARTED_TEXT`. Inspection: 9 tests, `_EnvelopeMain`, the write spy, the REPORT plant helper, and imports `builtins`, `io`, `os`, `sys`, `run_service_entry`, plus `_MalformedMain`, `location` and `post` from the server tests. Server header test: `CASE_KEYS` +3, driven over the absent id (404). Shard row. |
| 6e0e7f7721 | feat (Task 2) | pages: `_run_line`, plus the keywords and the `/runs` link. Server: `_RUN_ROUTE_PATTERN` with the export suffixes; `_RUN_SUFFIXES` / `_RUN_KEY_SUFFIXES`; `_INSPECTION_KEYS` +3; `_redirect_run_id`; `_run_line`; the redirect in `_post_start`; the run line in `_get_authorize` / `_get_result`; `_download` and the three export handlers; `ROUTES` +3; a docstring paragraph. |
| (this commit) | docs | 90-09-SUMMARY.md |

`git show --name-status`: 2a59825941 lists exactly `M src/hayes_verify/demo6_console_pages.py`,
`M tests/suite_shards.json`, `M tests/test_demo6_console_inspection.py` and `M tests/test_demo6_console_server.py`.
6e0e7f7721 lists exactly `M src/hayes_verify/demo6_console_pages.py` and `M src/hayes_verify/demo6_console_server.py`.

## Decisions honoured (verbatim from 90-CONTEXT.md)

- **D90-06: A review finds its run from the store ledger.**
  - The review pages read the store's consumed record for the review's `authorization_id`, through the store reader,
    never by a raw path. The record holds the `run_id`, so the review links to Run Status.
  - There is no new console record, and no review-to-run state held in memory. This survives a restart.
  - With no ledger entry, the review shows "not started".
- **D90-07: The Phase 89 result page now redirects.**
  - When the envelope carries a run id, POST Start 303-redirects to `/runs/<run_id>`.
  - Otherwise (a refused start, or CONSOLE_ENVELOPE_MALFORMED), the minimal result page remains. It shows the code,
    the exit code and "consult the run listing", with a link to `/runs`.
  - This is the replacement D89-12 planned for.
- **D90-11: An Export page with two downloads.**
  - `GET /runs/<id>/export` is a page with two links.
  - `GET .../export/report.md` serves the `render_report` bytes unaltered, as `text/markdown; charset=utf-8` with
    `Content-Disposition: attachment`.
  - `GET .../export/results.json` serves the `build_results` output.
  - No file is written. A test spies on file opens for writing during both downloads.
  - The security headers apply to both downloads.
- **D90-12: A claim mismatch refuses only the report.**
  - `claim_mismatches(...)` runs before the report is served. A non-empty result refuses the report download with a
    coded view that shows the mismatch count, not the lines.
  - The results JSON is still offered, because `build_results` checked its own schema.
  - Refusal is per download.
- **D90-13: The results JSON is canonical.** The `build_results` dict is serialized as UTF-8 JSON with sorted keys, in
  the same form as the console's other records, so two downloads of one run are byte-equal. A test pins this.

R90-P2 (developer ruling) holds. The adapter calls `console.review_run_id` and never names the ledger reader. The
case-insensitive grep for `retained|consumption|publish_v67` prints 0 on both the server and pages, and
`consumption` still appears once in `demo6_console.py`.

## Class-to-test map: the REPORT row, with its direct reach

| Class | Code | Plant | Reach at the demo5 function | Route answer (test) |
|---|---|---|---|---|
| REPORT | `REPORT_VALUE_UNSAFE` | package `fixture_statement` plus a backtick, re-serialised by `run_service_chain.record_bytes`, with the terminal's `package_sha256` recomputed (in-memory pass-through on `store.read_sealed_files`) | the real `read_model.build_results` returns a dict; the real `report.render_report` raises `ReportRefused` with `.code == REPORT_VALUE_UNSAFE` | `report.md` 409 coded view, no backtick in the body; `results.json` 200 (`test_a_report_refusal_renders_the_coded_view`) |
| REPORT (console) | `CONSOLE_REPORT_MISMATCH` | injection: `report.claim_mismatches` returns two planted lines | core `_claim_problem` count 2 | `report.md` 409 coded with `>2<`, no planted line; `results.json` 200 (`test_a_claim_mismatch_refuses_only_the_report_download`) |

The direct reach was proved before any route was driven. On the RED commit, `test_a_report_refusal_renders_the_coded_view`
failed at `assert 404 == 409`, which comes after both reach assertions, so the plant met the STOP rule's condition.
This plan's `fixture_statement` is the package's top-level key. The plan text says `run.fixture_statement`, which is
where `build_results` carries it.

## Agent picks (Q8), not rulings

Disclosures 1-7 of 90-09-PLAN.md, as implemented:
1. The run line appears on the Authorization page and the Start result page only.
2. The keywords are `render_authorize(..., run_link=None, run_note=None)` and
   `render_result(review_id, outcome, *, run_link=None, run_note=None)`. The server passes the run id,
   `RUN_NOT_STARTED_TEXT`, or the refusal code. The text is
   `"Not started: no run is recorded for this review in the store."`
3. `_redirect_run_id(envelope)` returns `_run_id_of(envelope)` only when it full-matches `citations.RUN_ID_PATTERN`
   (through the existing `_is_run_id`). It is called by bare global name. The held outcome is stored before the
   redirect.
4. `render_result` adds `_link(RUNS_PATH, "Runs")` wherever it shows `RUN_LISTING_POINTER`.
5. The download headers are `text/markdown; charset=utf-8` with `attachment; filename="report.md"`, and
   `application/json` with `attachment; filename="results.json"`. Both go through `handler._respond(..., extra=...)`.
   A refusal is `_refuse_view`, with `count` only for `CONSOLE_REPORT_MISMATCH`.
6. `_RUN_ROUTE_PATTERN` is `"/runs/(" + RUN_ID_PATTERN + ")(/results|/export|/export/report\\.md|/export/results\\.json)?"`.
   The new keys are `run_export`, `report_download` and `results_download`.
7. The write spy wraps `builtins.open`, `io.open`, `pathlib.Path.open` and `os.open`. It records any mode containing
   `w`, `a`, `x` or `+`, and any `os.open` flags with `O_WRONLY`, `O_RDWR` or `O_CREAT`.

Executor-level picks (Q8), within the plan's contract:
- `match_route` maps the run route's suffix group through one table, `_RUN_SUFFIXES`. `_inspection_path` rebuilds from
  its inverse, `_RUN_KEY_SUFFIXES`. 90-08's `route_shape` leg (pattern loosened to `(/results)?`) still yields only
  table keys.
- `_run_line` in the server also refuses a run id that is not of the right shape (`run_note=CONSOLE_RUN_UNKNOWN`),
  even though the core already refuses one. A link is built only after the server's own full-match.
- The export page uses `console.run_status`. A run that is not sealed is refused with `CONSOLE_RUN_NOT_SEALED`, and
  any non-OK status code with its own code.
- Test 4 starts each stubbed run on a fresh approved review. The `../x` stub is re-installed inside `armed()`,
  because `monkeypatch.undo()` also undoes `entry.main`.
- Test 5 counts `href="/runs/<id>/export/` as exactly 2, and each download href as exactly 1.

## Pre-registered figures as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| dispatch | HEAD 8680b1e94f, plan sha256 c9e7..d26c, `_RUN_ROUTE_PATTERN` count at least 2 | as stated; count 3 |
| porcelain N0 | 266 | 266 at dispatch, after 2a59825941 and after 6e0e7f7721 |
| starting points | shard-6 1959 / 10363; inspection 12, server 47, core 42, boundary 21, records 34, pages 22, views 13; RESULT_CODES 29; EXPLANATIONS 37; server first_party 28, tops 23; module pin 72; `consumption` in core 1; ADAPTER_EXTRA_TOPS {html, http, urllib} | all as stated (`90-09-measure0.txt`; `len(outside) == 72` grep 1) |
| inspection collected | 12 -> 21 | 21 |
| server / pages collected | 47 / 22 | 47 / 22 |
| shard-6 / unsharded | 1968 / 10372 | `shard-6 1968 10372` |
| Task 1 RED | inspection `9 failed, 12 passed`; server `1 failed, 46 passed`; exits 1, 1; pages `22 passed` | exits 1, 1; `9 failed, 12 passed in 8.00s`; `1 failed, 46 passed in 1.76s`; `22 passed in 0.22s` |
| non-assertion / forbidden grep | 0 / 0 | 0 / 0 |
| post1 | exit 0 | exit 0, `12 passed` |
| Task 2 green | `90 passed`; RED line `redirect_shape` once | exit 0, `90 passed in 11.01s`; 1 |
| closure pins, module count, RESULT_CODES, EXPLANATIONS | unchanged | measurement identical to baseline (`90-09-measure1.txt`); 29; 37 |
| server noqa | 0 | 0 |
| store / `import os` / `open(` in server | 0 | 0 |
| pages import lines | equal to BASE (8) | 8 |
| verify set | exit 0 | exit 0, `358 passed in 103.47s`; no FAILED or ERROR line |
| walk | `DANGLING 0` | `DANGLING 0` |

The plan pre-registered no total for the verify set. 358 is 90-08's 345, plus the 9 new inspection tests, plus the 4
tests of `tests/test_suite_shard_completeness.py`, which this plan's set adds and 90-08's did not.

## Evidence lines

- RED (`C:/temp/v80-p90/90-09-red-inspection.txt`, `90-09-red-server.txt`): every FAILED line is an assertion. For
  example, `test_a_start_with_a_run_id_redirects_to_run_status - AssertionError: assert '/reviews/REV...4719AE/result' == '/runs/SVC-c8...'`,
  `test_no_file_is_written_during_a_download - AssertionError: /report.md` (after the spy's positive control passed),
  and `test_every_route_response_carries_the_security_headers - AssertionError: assert {...} == {...}`.
- Green: `90-09-green.txt`. Set: `90-09-set.txt`. Walk: `90-09-walk.txt`. Measure: `90-09-measure0.txt` and
  `90-09-measure1.txt`.
- `ruff check` and `ruff format --check` on every edited `.py` file: clean, with no `--fix`.
- post2 (`tests/test_planning_record_frontmatter.py`) runs after this commit. Its result goes to the orchestrator.

## Threat rows (90-09-PLAN.md T-90-68..77)

Each `mitigate` row names a test that is in the tree at 6e0e7f7721 and passed in green and in the verify set:
- T-90-68: `test_a_start_without_a_run_id_keeps_the_result_page_with_a_runs_link`, RED line `redirect_shape`.
- T-90-69: `test_the_authorize_page_links_to_its_run_from_the_ledger`, `test_a_review_links_to_its_run_after_a_restart`,
  and the boundary file in the set.
- T-90-70: `test_the_downloads_are_served_unaltered_with_attachment_headers`.
- T-90-71: `test_no_file_is_written_during_a_download`, with its positive control.
- T-90-72: `test_a_claim_mismatch_refuses_only_the_report_download`, and the core file in the set.
- T-90-73: the mismatch test (no planted line) and `test_a_report_refusal_renders_the_coded_view` (no backtick).
- T-90-74: the downloads test (each header once) and the edited every-route header test.
- T-90-75: the unchanged Phase 89 start tests, green in RED and in the set.
- T-90-76: non-assertion and forbidden-grep counts 0.
- T-90-77: porcelain 266, exact name-status, shard one-liner.

## Deviations from Plan

None changes a figure or a contract. Three notes on the plan text:
1. Task 2 says "The defaults leave every existing page byte-identical". Disclosure 4 adds a `/runs` link wherever
   the run-listing sentence is shown. That changes the Start result page for the no-result and malformed cases,
   whatever the keywords. Disclosure 4 was followed, because the D90-07 test requires the link. No existing pages or
   server test pins those bytes, and all 22 pages tests and 47 server tests pass.
2. The pages link is built as `RUNS_PATH + "/" + run_link`, the same string as the plan's `"/runs/" + run_link`.
3. The REPORT plant mutates the package's top-level `fixture_statement` (see the class map). No existing POST Start
   test was edited.

## Known Stubs

None.

## Self-Check: PASSED

- Files exist: `src/hayes_verify/demo6_console_server.py`, `src/hayes_verify/demo6_console_pages.py`,
  `tests/test_demo6_console_inspection.py`, this SUMMARY.
- Commits exist: 2a59825941, 6e0e7f7721.
