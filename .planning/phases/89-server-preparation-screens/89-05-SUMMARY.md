---
phase: 89-server-preparation-screens
plan: 05
subsystem: demo6-console
tags: [RCSRV-01, RCSRV-03, RCPREP-01, RCPREP-02, RCBND-01, D89-01, D89-02, D89-06, D89-07, D89-08, D89-10, D89-11, D89-12, D89-13]
requires:
  - "89-04: demo6_console_server.py (match_route, route_path, ConsoleState with results/results_lock/RESULTS_LIMIT, ConsoleHandler._respond/_refuse/_redirect, STATUS_OF, literal ROUTES), the socketless driver in tests/test_demo6_console_server.py, shard-6 1880 / unsharded 10284"
  - "89-03: demo6_console_pages.py (field_problems, render_new_review, render_target, render_plan, render_authorize, render_result, escape, the field errors, NO_RESULT_TEXT, RUN_LISTING_POINTER)"
  - "89-01: demo6_console.py read_review and pinned_package_kind (agent picks in the core)"
provides:
  - "src/hayes_verify/demo6_console_server.py: the review routes POST /reviews, GET /reviews/<id>, GET .../plan, GET .../authorize, POST .../approve, POST .../start, GET .../result; _single_fields form whitelist; launch-held start result under results_lock bounded by RESULTS_LIMIT"
  - "tests/test_demo6_console_server.py: 14 review-route tests (30 in the file)"
  - "tests/test_demo6_console_boundary.py: test_console_journey_through_the_handler_opens_no_connection_and_starts_no_process (19 in the file)"
  - "tests/suite_shards.json: shard-6 1895, unsharded_collected 10299"
affects: [89, 90, 91]
tech-stack:
  added: []
  patterns:
    - "route functions (handler, review_id, form) reaching the workspace only through console.create_review / read_review / pinned_package_kind / approve_review / start_run with real_root=state.real_root"
    - "form whitelist: the parse_qs dict must have exactly the named key set with one value each, else CONSOLE_FORM_INVALID"
key-files:
  created:
    - .planning/phases/89-server-preparation-screens/89-05-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console_server.py
    - tests/test_demo6_console_server.py
    - tests/test_demo6_console_boundary.py
    - tests/suite_shards.json
key-decisions:
  - "Disclosure 1: route shapes POST /reviews, GET /reviews/<id>, GET /reviews/<id>/plan, GET /reviews/<id>/authorize, POST /reviews/<id>/approve, POST /reviews/<id>/start, GET /reviews/<id>/result; ids only through re.fullmatch of records.REVIEW_ID_PATTERN (agent pick (Q8), not a ruling)"
  - "Disclosure 2: forms are whitelisted: POST /reviews exactly target_repository, commit_sha, corpus; approve exactly approver; start the empty form; missing, extra or repeated field is CONSOLE_FORM_INVALID 400 (agent pick (Q8), not a ruling)"
  - "Disclosure 3: statuses: field shape and blank approver 422; CONSOLE_REVIEW_UNKNOWN 404; CONSOLE_STAGE_ERROR 500; any other core refusal 409; a successful POST 303 (agent pick (Q8), not a ruling)"
  - "Disclosure 4: the start route holds (code, exit_code, run_id) in ConsoleState.results under results_lock, at most RESULTS_LIMIT 64, oldest dropped first; nothing on disk; a restart forgets it (agent pick (Q8), not a ruling; research open question 3)"
  - "Disclosure 5: read_review lives in the core (made in 89-01); the routes never read reviews/ themselves (agent pick (Q8), not a ruling; research open question 2)"
  - "Disclosure 6: the run id shown is the envelope's run_id when the envelope is a dict holding a str there, else none (agent pick (Q8), not a ruling)"
  - "the 15 test names (14 server, 1 boundary) (agent pick (Q8), not a ruling)"
requirements-completed: []
requirements-contributed: [RCSRV-01, RCSRV-03, RCPREP-01, RCPREP-02, RCBND-01]
duration: about 35 min
completed: 2026-12-17
---

# Phase 89 Plan 05: Review routes and the handler-level journey Summary

**The console's review routes over the 89-04 access layer: a reviewer creates a review by POST, sees the
Target/Classification screen (shape check, package kind from the sandbox copy, fixture label and corpus notice) and the
read-only 21-control Review Plan, approves in one POST and starts in a second, separate POST that blocks until the run
answers, then sees a launch-held result. Every route reaches the workspace only through the core. A handler-level journey
seals a real fixture run with no connection and no process. SC1 holds.**

## Commits

| Task | Commit | Subject |
|---|---|---|
| 1 (RED) | `3c1c51fcc9` | test(89-05): 14 RED review-route tests and the handler-level journey, shard-6 count (RCPREP-01, RCPREP-02, RCSRV-03, RCBND-01; D89-06..D89-13) |
| 2 (green) | `b0db1962f8` | feat(89-05): review routes: create, target, plan, authorize, approve and start as separate POSTs, launch-held start result (RCPREP-01, RCPREP-02, RCSRV-03; D89-10..D89-13) |
| SUMMARY | this commit | docs(89-05): summary |

BASE `ed50ead376fcb5955198cd90e16b2ce910e9fbee`; plan commit `c0bef60488`, plan sha256
`0fb6791a92773e9bcc74ca5167f4089769202f32ddbe3aa64eed6df1dae0cb08`, both confirmed before Task 1.

## Decisions quoted verbatim (89-CONTEXT.md)

- **D89-06: A `--port` flag, default 0.** The OS picks a free port and the printed URL shows it. The Host check uses the
  bound port.
  - A pure bind-policy function returns `("127.0.0.1", port)` and refuses any other host. It is tested directly.
  - `main` is never started in tests. The netblock blocks `bind`.
- **D89-07: No JavaScript, and a strict set of security headers.**
  - Pages are plain HTML forms. Every response carries:
    - `Content-Security-Policy` with `default-src 'none'`, plus only what the stylesheet route needs (for example
      `style-src 'self'`; `form-action 'self'`);
    - `X-Frame-Options: DENY`;
    - `Cache-Control: no-store`;
    - `X-Content-Type-Options: nosniff`.
  - A test asserts these headers on every route's response.
  - Escape every record value with `html.escape(..., quote=True)`. The planted `<script>` fixture test
    (`test_console_escapes_every_record_value`) covers every page that renders a record value.
- **D89-08: Coded refusals render as a page.** Every `ConsoleResult` code from the core renders as a page that shows
  the code and a fixed, plain explanation. It shows no traceback, path or raw value (C7 form, D88-07). For
  CONSOLE_ENVELOPE_MALFORMED it also shows the exit code and points to the run listing (D89-01, WR-02).
- **D89-10: A shape check plus a notice.**
  - Validate the typed target repository and commit against `run_service_request`'s `TARGET_REPOSITORY_PATTERN` and
    `COMMIT_SHA_PATTERN`.
  - Show the package kind from `demo3_fixture_run.document_kind_of` over the pinned applicability records.
  - Show a prominent notice that the fixture corpus is evaluated whatever target is typed (`run_service_entry.py:32`, "No request-target versus fixture-target check"; the
    research cites it as `:30-31`).
  - Claim nothing about the target itself. Call no subprocess classifier: `demo0_external_target_criteria` and
    `demo1a_target_resolution` reach `subprocess`.
  - The fixture-run label "Fixture run: no material was retained from the target" (`demo5_labels.py:91`) appears on
    every preparation screen.
- **D89-11: The Review Plan is read-only.** It shows the 21 controls of the 2.0.3 approved profile and the pin. There
  is nothing to choose.
- **D89-12: Start blocks, then redirects.**
  - `POST` Start calls `start_run` under the core's single-flight lock and waits for the fixture run to seal.
  - It then 303-redirects to a minimal result page that shows the code, the exit code and the run id. Phase 90
    replaces this page with Run Status.
  - A start that arrives while a run is in progress gets the coded busy refusal (D88-06).
  - There is no polling and no background thread.
- **D89-13: Approve and Start are separate POSTs.** Each POST needs the token cookie. A test proves that a start without
  an approval record is refused. GET never changes state.

D89-01 and D89-02 are honoured by scope: the routes call only the 89-01 core functions (`create_review`, `read_review`,
`pinned_package_kind`, `approve_review`, `start_run`), and CR88-IN-04 and CR88-G2I-03 are not touched.

## Disclosures (agent picks under v8.0 Q8, not developer rulings)

1. Route shapes as listed in key-decisions; ids only through `re.fullmatch` of `records.REVIEW_ID_PATTERN` (89-04
   `match_route`).
2. Whitelisted forms (`_single_fields`): exact key set, one value each; else CONSOLE_FORM_INVALID 400. A non-ASCII
   percent-escape is refused by 89-04's `_read_form` before routing.
3. Statuses: 422 field shape and blank approver; 404 CONSOLE_REVIEW_UNKNOWN; 500 CONSOLE_STAGE_ERROR; 409 any other core
   code; 303 a successful POST.
4. Launch-held result: `(code, exit_code, run_id)` in `ConsoleState.results` under `results_lock`; a re-start of the
   same review replaces its entry as newest; while more than `RESULTS_LIMIT` (64) are held the oldest is dropped. Nothing
   is written to disk; a restart forgets it and the page says so (`NO_RESULT_TEXT` plus `RUN_LISTING_POINTER`).
5. `read_review` in the core (89-01).
6. Run id: the envelope's `run_id` when the envelope is a dict holding a str there, else none (`_run_id_of`).

The 15 test names (agent pick (Q8), not a ruling):
`test_a_review_is_created_by_post_and_shown_on_the_target_screen`,
`test_a_bad_target_or_commit_shows_a_field_error_beside_the_field`,
`test_the_review_plan_is_served_with_the_21_controls_and_no_choice`, `test_approve_and_start_are_separate_posts`,
`test_start_without_an_approval_is_refused_over_http`, `test_no_get_changes_state`,
`test_a_start_during_a_start_renders_the_busy_refusal`, `test_the_malformed_envelope_page_shows_the_exit_code`,
`test_the_result_page_after_a_restart_says_no_result_in_this_launch`, `test_console_escapes_every_record_value`,
`test_a_form_with_unknown_duplicate_or_non_ascii_fields_is_refused`, `test_an_unknown_review_id_is_refused_without_echo`,
`test_get_on_a_post_route_and_post_on_a_get_route_are_refused`,
`test_a_blank_approver_shows_a_field_error_beside_the_field` (server), and
`test_console_journey_through_the_handler_opens_no_connection_and_starts_no_process` (boundary).

## Phase SC trace (ROADMAP Phase 89)

| SC | Requirement | Enforced by |
|---|---|---|
| SC1 | RCSRV-01 | `git diff --quiet 310fc6bf5d..HEAD -- pyproject.toml src/hayes_verify/cli.py` exits `0` (`89-05-sc1.txt`, also 89-04); `tests/test_demo0_execution_path_reconciliation.py::test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1` passed in the 89-05 governance set; `test_the_server_module_defines_main_and_a_main_guard` (89-04) |
| SC2 | RCSRV-02, RCSRV-03 | 89-04: `test_console_binds_loopback_only`, `test_the_bind_policy_is_load_bearing`, `test_console_rejects_a_foreign_host_header`, `test_host_check_is_load_bearing`, `test_console_rejects_a_missing_or_wrong_token`, `test_token_check_is_load_bearing`, `test_every_response_carries_the_security_headers`; 89-03: `test_every_renderer_escapes_its_values`, `test_the_escaping_is_load_bearing`; 89-05: `test_console_escapes_every_record_value` (planted `<script>` over HTTP) |
| SC3 | RCPREP-01 | 89-03: `test_the_preparation_screens_show_the_fixture_label_and_notice`, `test_the_target_screen_shows_the_shape_check_and_the_package_kind`, `test_the_review_plan_lists_the_21_controls_and_the_pin`, `test_the_field_shape_check_uses_the_request_patterns`; 89-01: `test_pinned_package_kind_reads_the_sandbox_copy`, `test_read_review_returns_the_review_and_its_approval`; 89-05: `test_a_review_is_created_by_post_and_shown_on_the_target_screen`, `test_a_bad_target_or_commit_shows_a_field_error_beside_the_field`, `test_the_review_plan_is_served_with_the_21_controls_and_no_choice` |
| SC4 | RCPREP-02 | 88/89-01 core: `test_approval_is_write_once_and_requires_an_approver`, `test_start_without_approval_is_refused`, `test_a_failed_approval_write_leaves_no_file_and_a_second_approve_succeeds`, `test_a_malformed_capture_still_reports_the_exit_code`; 89-05: `test_approve_and_start_are_separate_posts`, `test_start_without_an_approval_is_refused_over_http`, `test_a_start_during_a_start_renders_the_busy_refusal`, `test_a_blank_approver_shows_a_field_error_beside_the_field`, `test_no_get_changes_state` |
| SC5 | RCBND-01 | `tests/test_demo6_console_boundary.py` (19 tests, all passed in the green run and the governance set), including `test_console_journey_opens_no_connection_and_starts_no_process`, `test_console_adapter_closure_is_confined`, `test_console_core_closure_matches_its_pin` and the new `test_console_journey_through_the_handler_opens_no_connection_and_starts_no_process` |

## Pre-registered figures (checked, never measured first)

| Figure | Pre-registered | Observed |
|---|---|---|
| server file collected before / after | `16` / `30` | `16` / `30` |
| boundary file collected before / after | `18` / `19` | `18` / `19` |
| shard-6 / unsharded | `1880` / `10284` -> `1895` / `10299` | `shard-6 1880 10284` before; `shard-6 1895 10299 True` after |
| Task 1 RED run | exit `1`, `15 failed, 34 passed` | exit `1`, `15 failed, 34 passed in 10.05s` |
| Task 2 green run | `49 passed` | exit `0`, `49 passed in 10.03s` |
| six demo6 files collected | `182` | `182 tests collected` |
| module pin, closure pins, extra tops | unchanged | unchanged: `89-05-closure.txt` byte-equal to `89-04-closure.txt` (`cmp` silent); no import added (13 import lines) |
| SC1 | exit `0` | `0` |
| porcelain N0 | `266` | `266` before Task 1, after each commit |

## Evidence

- **RED** (`89-05-red.txt`, `89-05-red-evidence.txt`): exit `1`; `15 failed, 34 passed`; `^FAILED ` count 15;
  non-assertion FAILED count 0; forbidden-error grep 0; the journey test among the failures (1). Every failure is the
  404 the 89-04 routes give the new review routes (or, for the unknown-id test, the 404 body lacking
  CONSOLE_REVIEW_UNKNOWN).
- **post1** (`89-05-post1.txt`): exit `0`, `18 passed in 100.94s`.
- **Green** (`89-05-green.txt`): exit `0`, `49 passed in 10.03s`; RED lines `bind_loopback`, `host_check`,
  `token_check`, `adapter_tops_added`, `adapter_tops_missing`, `adapter_tops_hmac` each printed once.
- **SC1** (`89-05-sc1.txt`): `0`.
- **Closure** (`89-05-closure.txt`): three lines equal to the 89-04 pin; dynamic set still
  `['hayes_verify.aa4_run_record_sink:open']`.
- **Governance set** (the 89-04 node list plus `tests/test_planning_record_frontmatter.py`, `89-05-set.txt`): exit `0`,
  `425 passed in 265.17s`; every `failed`/`error` match in the file is a printed `RED <label> AssertionError` line
  (53); the v2.1 byte-pin name grep prints `0` (it passed).
- **collect6** (`89-05-collect6.txt`): `182 tests collected`. **Walk** (`89-05-walk.txt`): `DANGLING 0`.
- **Static greps on the server module**: import lines `13`; forbidden call/import/noqa `0`; core calls `6`;
  forbidden substrings `0`.
- **Ruff**: `ruff check` of the two test files and of the server module: `All checks passed!`; `ruff format --check`
  reports all three already formatted (no `ruff format` was applied; this plan creates no `.py` file).
- **Interpreter**: every Python command ran as `./.venv/Scripts/python.exe`; no bare `python`, `pytest` or `ruff`.

## Deviations from Plan

None that change behaviour or a figure. Notes:

1. **`STATUS_OF` already held both entries.** Task 2 says to extend `STATUS_OF` with `CONSOLE_REVIEW_UNKNOWN: 404` and
   `CONSOLE_STAGE_ERROR: 500` and to make `_refuse` default to 409; 89-04 had already done all three (its Pick 7), so
   this step was a no-op.
2. **Test imports beyond the plan's list.** Besides `json`, `entry` and `TARGET, TARGET_COMMIT`, the server test file
   imports `re` (Location full-match), `sys` (the stubs' `sys.stdout.write`), `urlencode` (added to the existing
   `urllib.parse` import) and `run_service_request as request_contract` (the plan test's control ids, digest and EMS
   commit). The boundary file reaches `urllib.parse.urlencode` through its existing `import urllib.request` and adds
   only the planned `from test_demo6_console_server import ...` line.
3. **Small helpers in the server module** (`_html`, `_run_id_of`, `_REVIEW_FIELDS`, `_APPROVER_FIELDS`, `_HELD_CODES`)
   are not named in the plan; they add no import and no dynamic call, and the closure stayed equal to its pin.
4. **No forbidden command was attempted.** No socket was bound, `main` was never called, every disarm stayed in memory,
   and no tracking file (STATE.md, ROADMAP.md, REQUIREMENTS.md, 89-VALIDATION.md) was edited.

## Known Stubs

None. The result page's "No start result is held in this launch" text is the intended D89-12 behaviour after a
restart; Phase 90 replaces the page with Run Status.

## Self-Check: PASSED

- `src/hayes_verify/demo6_console_server.py`, `tests/test_demo6_console_server.py`,
  `tests/test_demo6_console_boundary.py`, `tests/suite_shards.json` exist and are committed.
- Commits `3c1c51fcc9` and `b0db1962f8` exist on `planning/aa4-d8-milestone`.
