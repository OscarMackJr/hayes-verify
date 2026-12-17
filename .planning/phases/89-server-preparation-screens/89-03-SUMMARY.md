---
phase: 89-server-preparation-screens
plan: 03
subsystem: demo6-console
tags: [RCSRV-03, RCPREP-01, RCBND-04, D89-07, D89-08, D89-09, D89-10, D89-11, OQ-9]
requires:
  - "89-02: RESULT_CODES 23 (CONSOLE_WORKSPACE_NAME_INVALID), HALF_BUILT_WORKSPACE_DETAIL, shard-6 1841 / unsharded 10245"
  - "89-CHECKPOINT-PLAN-RULINGS.md R89-P1 (html is an expected top)"
  - "89-CONTEXT.md D89-07..D89-11"
provides:
  - "src/hayes_verify/demo6_console_pages.py: pure renderers for New Review, Target and Classification, Review Plan, Authorization, the minimal start result page, coded refusal pages and a continue page; escape (the one escaping home); field_problems (the request shape check); EXPLANATIONS over 31 codes; ADAPTER_CODES (8); STYLESHEET bytes"
  - "tests/test_demo6_console_pages.py: 21 collected structural, escaping and content tests, with the in-memory RED line pages_escape"
  - "tests/test_demo6_console_boundary.py: demo6_console_pages in EXPECTED_MODULES and CLOSURE_PINS"
  - "tests/test_demo1a_profile_boundaries.py: module pin 69 -> 70, demo6_console_pages.py in new_since_phase_23"
  - "tests/suite_shards.json: shard-6 1862, unsharded_collected 10266"
affects: [89, 90, 91]
tech-stack:
  added: []
  patterns:
    - "every interpolation, attribute values and hrefs included, through escape() called by bare module-global name, so an in-memory monkeypatch of pages.escape disarms the whole module"
    - "html.parser structure collector asserting lang, one title, one h1, label for, error-after-field"
key-files:
  created:
    - src/hayes_verify/demo6_console_pages.py
    - tests/test_demo6_console_pages.py
    - .planning/phases/89-server-preparation-screens/89-03-SUMMARY.md
  modified:
    - tests/test_demo6_console_boundary.py
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
key-decisions:
  - "Disclosure 1: module name demo6_console_pages.py, renderers apart from the 89-04 server so the pages module stays under the core's no-network sweep (agent pick (Q8), not a ruling)"
  - "Disclosure 2: the eight adapter codes CONSOLE_HOST_REFUSED, CONSOLE_TOKEN_REFUSED, CONSOLE_ORIGIN_REFUSED, CONSOLE_ROUTE_UNKNOWN, CONSOLE_METHOD_REFUSED, CONSOLE_FORM_INVALID, CONSOLE_BODY_TOO_LARGE, CONSOLE_REQUEST_MALFORMED live in the pages module as ADAPTER_CODES, outside the records result contract (agent pick (Q8), not a ruling)"
  - "Disclosure 3: render_result(review_id, None) says no start result is held in this launch and gives the run-listing pointer; Phase 90's Run Status replaces it (agent pick (Q8), not a ruling)"
  - "Disclosure 4: no run-listing route in Phase 89; the CONSOLE_ENVELOPE_MALFORMED pointer is text (agent pick (Q8), not a ruling)"
  - "Disclosure 5: field names target_repository, commit_sha, corpus, approver; the corpus is a select of records.CORPUS_NAMES (agent pick (Q8), not a ruling)"
  - "Disclosure 6: developer ruling R89-P1, Selection \"Pin {html,http,urllib} (Recommended)\"; this module's only extra top is html; departs from R88-C1/D89-03's two-top wording"
  - "the 11 test names: test_every_page_has_lang_title_one_h1_and_labelled_inputs (11 page ids), test_field_errors_appear_as_text_beside_their_fields, test_every_console_code_renders_a_fixed_explanation, test_the_malformed_envelope_page_shows_the_exit_code_and_points_to_the_run_listing, test_every_renderer_escapes_its_values, test_the_escaping_is_load_bearing, test_the_preparation_screens_show_the_fixture_label_and_notice, test_the_review_plan_lists_the_21_controls_and_the_pin, test_the_target_screen_shows_the_shape_check_and_the_package_kind, test_the_field_shape_check_uses_the_request_patterns, test_the_stylesheet_is_fixed_ascii_bytes (agent pick (Q8), not a ruling)"
requirements-completed: []
requirements-contributed: [RCSRV-03, RCPREP-01, RCBND-04]
duration: 40min
completed: 2026-12-17
---

# Phase 89 Plan 03: Console page renderers, escaping home, coded refusal pages, module pin 70 Summary

`src/hayes_verify/demo6_console_pages.py` is a pure module. It does no I/O, and `html` is the only top it adds to
what its first-party imports already bring. It renders the four preparation screens (New Review, Target and
Classification, Review Plan, Authorization), the minimal start result page, a coded refusal page for each of the 31
console codes (23 result codes plus 8 adapter codes) and a continue page. Every interpolated value goes through one
`escape` = `html.escape(str(value), quote=True)`, called by its bare global name. Attribute values, hrefs and the exit
code are included. Disarming that one name in memory makes the planted-`<script>` check fail (RED line
`pages_escape`). The four preparation screens show the imported fixture label and the fixture-corpus notice. The
target screen shows only the request-shape result and the package kind it is given, and it never echoes a kind that
does not match. The Review Plan lists the 21 approved controls in order, with the profile digest and the EMS commit,
and has no form. In the module's own RED commit, the module is named by the module-count pin (69 -> 70), the demo6
module set and its closure pin, and shard-6.

## Commits

BASE (dispatch HEAD) = `97845e87b3cb870c4e6a6d6b0a7a72576b09e1dc`. Plan commit `c0bef60488`; plan sha256 confirmed
`a4f2f63d0afe79eb43e5477e6aebce0c9c6fc0a4325cf4e6b3443e7afcfb5edd` before Task 1.

| Step | Commit | Message |
|---|---|---|
| Task 1 (RED) | `24a9e7cc32` | test(89-03): console pages skeleton, 19 RED page tests, module set and closure pin, module pin 69 to 70, shard-6 row (RCSRV-03, RCPREP-01, RCBND-04; D89-07..D89-11; OQ-9) |
| Task 2 (GREEN) | `59babd3656` | feat(89-03): console page renderers, escaped values, coded refusal pages, label and fixture notice (RCSRV-03, RCPREP-01; D89-07..D89-11) |
| SUMMARY | this commit | docs(89-03): summary |

`git show --name-status --format=`: `24a9e7cc32` exactly `A src/hayes_verify/demo6_console_pages.py`,
`M tests/suite_shards.json`, `M tests/test_demo1a_profile_boundaries.py`, `M tests/test_demo6_console_boundary.py`,
`A tests/test_demo6_console_pages.py`; `59babd3656` exactly `M src/hayes_verify/demo6_console_pages.py`.

## D89-07..D89-11 (verbatim, 89-CONTEXT.md lines 96-131)

> - **D89-07: No JavaScript, and a strict set of security headers.**
>   - Pages are plain HTML forms. Every response carries:
>     - `Content-Security-Policy` with `default-src 'none'`, plus only what the stylesheet route needs (for example
>       `style-src 'self'`; `form-action 'self'`);
>     - `X-Frame-Options: DENY`;
>     - `Cache-Control: no-store`;
>     - `X-Content-Type-Options: nosniff`.
>   - A test asserts these headers on every route's response.
>   - Escape every record value with `html.escape(..., quote=True)`. The planted `<script>` fixture test
>     (`test_console_escapes_every_record_value`) covers every page that renders a record value.
> - **D89-08: Coded refusals render as a page.** Every `ConsoleResult` code from the core renders as a page that shows
>   the code and a fixed, plain explanation. It shows no traceback, path or raw value (C7 form, D88-07). For
>   CONSOLE_ENVELOPE_MALFORMED it also shows the exit code and points to the run listing (D89-01, WR-02).
> - **D89-09: Accessibility checks are automated where they are structural.** Tests parse each page with
>   `html.parser` and assert:
>   - `<html lang>` and a `<title>`;
>   - exactly one `<h1>`;
>   - every input has a `<label for>`;
>   - field errors appear as text beside the field.
>
>   Real-browser use, keyboard flow and contrast are judged by the developer at the Phase 91 human checkpoint. No test
>   stands in for that.
>
> ### Target/Classification (RCPREP-01, OQ-5)
> - **D89-10: A shape check plus a notice.**
>   - Validate the typed target repository and commit against `run_service_request`'s `TARGET_REPOSITORY_PATTERN` and
>     `COMMIT_SHA_PATTERN`.
>   - Show the package kind from `demo3_fixture_run.document_kind_of` over the pinned applicability records.
>   - Show a prominent notice that the fixture corpus is evaluated whatever target is typed (`run_service_entry.py:32`, "No request-target versus fixture-target check"; the
>     research cites it as `:30-31`).
>   - Claim nothing about the target itself. Call no subprocess classifier: `demo0_external_target_criteria` and
>     `demo1a_target_resolution` reach `subprocess`.
>   - The fixture-run label "Fixture run: no material was retained from the target" (`demo5_labels.py:91`) appears on
>     every preparation screen.
> - **D89-11: The Review Plan is read-only.** It shows the 21 controls of the 2.0.3 approved profile and the pin. There
>   is nothing to choose.

What this plan covers: D89-07's escaping and "plain HTML forms" at the renderer level. The security headers and their
per-route test belong to the 89-04 server. The planted-`<script>` test is named
`test_every_renderer_escapes_its_values` here, as the plan names it. The plan's name replaces the context's example
name `test_console_escapes_every_record_value`. D89-08, D89-09 (structural part), D89-10 (the renderer takes the
package kind as an argument, and 89-04 passes `pinned_package_kind`) and D89-11 are covered in full. The Phase 91
browser checkpoint is not claimed.

## R89-P1 (developer ruling, verbatim, 89-CHECKPOINT-PLAN-RULINGS.md)

> **Selection (verbatim):** "Pin {html,http,urllib} (Recommended)"
>
> **Effect:** the adapter's extra closure tops are pinned to exactly `{"html","http","urllib"}`. D89-07's
> `html.escape` stands. The plan and the SUMMARY disclose that this departs from R88-C1/D89-03's
> two-top wording. R88-C1 and D89-03 are otherwise unchanged.

Disclosure: this pin departs from R88-C1/D89-03's two-top wording (`{"http","urllib"}`). The pages module brings
`html`. The measured pages tops minus the `demo6_console` tops are exactly `["html"]`.

## Disclosures (agent picks under v8.0 Q8, not developer rulings)

1. **Module name and split**: `demo6_console_pages.py` (renderers) is separate from the 89-04 server, so the pages
   module stays under the core's no-network sweep and only the server carries `http`/`urllib`.
2. **Adapter codes live in the pages module**, outside the records result contract: the eight `CONSOLE_*` codes
   above, each `Final[str]` equal to its name, as `ADAPTER_CODES` in that order.
3. **The result page after a restart**: `render_result(review_id, None)` shows `NO_RESULT_TEXT` and
   `RUN_LISTING_POINTER`. Phase 90's Run Status replaces this page (D89-12).
4. **No run-listing route in Phase 89.** The CONSOLE_ENVELOPE_MALFORMED pointer is text.
5. **Field names** `target_repository`, `commit_sha`, `corpus`, `approver`; the corpus is a `select` of
   `records.CORPUS_NAMES`.
6. **R89-P1 (developer ruling)**: see above.

Further agent picks (Q8) made in execution:
- The target screen's two fixed sentences: "The repository address and the commit both match the shape a run request
  requires." and "The pinned package records are not of the fixture package kind."
- A code with no explanation falls back to the fixed text "The console refused this request.". A missing exit code or
  run id shows "No exit code was given." or "No run id was given.". It never shows `None`.
- The page frame: `<!DOCTYPE html>`, `<html lang="en">`, `<meta charset="utf-8">`, the title, and a stylesheet
  link `/static/console.css`. The body starts with the fixture label.

## Pre-registered figures, as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| module-count pin before / after | 69 -> 70; outside-minus-new 35 | `len(outside) == 69` before (line 1590); 70 after; `test_the_module_scope_figures_are_the_measured_set` green in post1 and set (the 35 assertion unchanged) |
| shard-6 / unsharded before / after | 1841 / 10245 -> 1862 / 10266 | `shard-6 1841 10245` before; `shard-6 1862 10266 True 1` after |
| pages file collected | 21 | `21 tests collected` (`89-03-collect.txt`) |
| boundary file collected | 16 | 16 (collect5 149 = 24 core + 55 workspace + 33 records + 16 boundary + 21 pages) |
| Task 1 RED | exit 1, `19 failed, 2 passed` | exit 1, `19 failed, 2 passed in 0.37s`; FAILED 19; non-assertion 0; forbidden grep 0; both named passing tests FAILED count 0 |
| Task 2 green | `21 passed` | exit 0, `21 passed in 0.24s`; `RED pages_escape AssertionError` once |
| pages closure tops | the 15 listed | identical (`89-03-closure.txt` line 1) |
| pages closure first-party | the 17 listed | identical (line 2) |
| pages closure dynamic | `{"hayes_verify.aa4_run_record_sink:open"}` | identical (line 3) |
| pages tops minus demo6_console tops | `["html"]` | `["html"]` (difference of the two pins, both asserted by `test_console_core_closure_matches_its_pin`) |
| `demo3_fixture_run.PACKAGE_KIND` | `DEMO3_FIXTURE_RUN_PACKAGE` | `DEMO3_FIXTURE_RUN_PACKAGE` (line 39) |
| approved controls | 21, EMS-CTRL-009 .. EMS-CTRL-079; digest `7f1d625f...a9c`; EMS commit `1544dc19...265d` | as pre-registered; the profile file has 21 controls, first `EMS-CTRL-009`; set equality asserted by test |
| `len(records.RESULT_CODES)` | 23 | 23 (EXPLANATIONS has 31 keys = 23 + 8, asserted) |
| porcelain N0 | 266 | 266 at dispatch, after each commit |

## Evidence

- **RED (Task 1)**, `C:/temp/v80-p89/89-03-red-evidence.txt`: 19 FAILED lines, all `AssertionError`. Examples:
  the 11 structure ids `AssertionError: assert [] == ['en']`,
  `test_every_console_code_renders_a_fixed_explanation - AssertionError: CONSOLE_OK` (the set, disjointness and
  text checks passed first), `test_the_review_plan_lists_the_21_controls_and_the_pin - AssertionError: assert [] ==
  ['EMS-CTRL-00...TRL-014', ...]`, `test_the_escaping_is_load_bearing - AssertionError: assert '&lt;script&gt;' in
  ''`. The TDD gate cannot parse pytest. This file is the evidence, and the gate is not marked satisfied any other way.
- **post1**, `89-03-post1.txt`: exit 0, `33 passed in 23.33s`; every `failed|error` line is an in-memory
  `RED ... AssertionError` leg line (21 lines).
- **Green**, `89-03-green.txt`: exit 0, `21 passed in 0.24s`; `RED pages_escape AssertionError` count 1.
- **Closure**, `89-03-closure.txt`: three lines equal to the pin.
- **Governance set**, `89-03-set.txt`: exit 0, `377 passed in 140.56s (0:02:20)`; lines matching `failed|error`
  other than `RED ... AssertionError` legs: 0.
- **collect5**, `89-03-collect5.txt`: `149 tests collected`.
- **Walk**, `89-03-walk.txt`: `DANGLING 0`.
- **Content greps** on the module: skeleton 0; import lines 8; `retained|consumption|publish_v67|install_network_block|
  <script|style=|noqa|Fixture run:` (case-insensitive) 0; `print(|open(|eval(|exec(|compile(|getattr(|setattr(|
  hasattr(|vars(|locals(|globals(` 0; lines over 100 columns 0; ASCII, LF, no tab.
- **ruff check** on the module, the new test file and the two edited test files: `All checks passed!`.
- **Interpreter**: every command used `./.venv/Scripts/python.exe`;
  `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` printed
  `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

## Deviations from Plan

1. **Edits by a replace script instead of the Edit tool.** The boundary-file, module-pin and shard edits were made by
   a short `./.venv/Scripts/python.exe` script. The script did exact-count (`== 1`) string replacements, with the
   same content the plan names. No other line changed (`git diff --stat`: boundary +50/-1, pin +7/-2, shards +3/-2).
2. **Wrapped for 100 columns.** `EXPECTED_MODULES` is now a three-line tuple, because the one-line form exceeds 100
   columns. The boundary docstring bullet wraps onto a second line.
3. **`ruff format` on the pages module only** (Task 2), after `ruff check` flagged two E501 lines. The diff against
   `24a9e7cc32` touches only the renderer section, and the Task 1 constants are unchanged. No `--fix` was used, and
   ruff was not run repo-wide.
4. **Private helpers** beyond `_page` and `_notice`: `_heading`, `_described_by`, `_field_error`, `_text_field`,
   `_definitions`, `_link`, `_review_path`, `_sentence`, `_explanation`. No public constant, name or signature from
   Task 1 changed.
5. **Extra test cases, not removals.** `test_the_field_shape_check_uses_the_request_patterns` also covers a `None`
   commit and a list corpus. `test_every_console_code_renders_a_fixed_explanation` also asserts the key count 31.

No forbidden command was attempted. No tracking file (STATE, ROADMAP, REQUIREMENTS, VALIDATION) was edited.

## Known Stubs

None. The result page for a restart (Disclosure 3) is an intended interim page, replaced in Phase 90.

## Self-Check: PASSED

- Files: `src/hayes_verify/demo6_console_pages.py` and `tests/test_demo6_console_pages.py` were added in
  `24a9e7cc32`, and the module was modified in `59babd3656`.
- Commits: `24a9e7cc32`, `59babd3656` present in `git log`.
