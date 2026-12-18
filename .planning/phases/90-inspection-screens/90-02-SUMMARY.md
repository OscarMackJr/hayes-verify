---
phase: 90-inspection-screens
plan: 02
subsystem: demo6-console
tags: [RCVIEW-01, D90-04, CR89-IN-01, CR89-IN-02, CR89-IN-03, CR89-IN-04, CR89G-IN-05]
requires:
  - "90-01: same-origin POST rule; server collects 42, pages 21; shard-6 1909 / unsharded 10313"
provides:
  - "src/hayes_verify/demo6_console_server.py: HEAD without body, Allow on every 405, --port 80 refused, BIND_FAILED_CODE coded bind failure, Target refusal links onward"
  - "src/hayes_verify/demo6_console_pages.py: RUNS_PATH and render_refusal(..., links=())"
  - "tests: 4 new server tests, the edited launch test, 1 new pages test; shard-6 1914, unsharded 10318"
affects: [90, 91]
tech-stack:
  added: []
  patterns:
    - "refusal pages take fixed (href, text) links rendered by the escaping _link helper"
    - "main is driven in one test with ThreadingHTTPServer replaced in memory by a raiser"
key-files:
  created:
    - .planning/phases/90-inspection-screens/90-02-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console_server.py
    - src/hayes_verify/demo6_console_pages.py
    - tests/test_demo6_console_server.py
    - tests/test_demo6_console_pages.py
    - tests/suite_shards.json
key-decisions:
  - "Disclosures 1-6 of 90-02-PLAN.md, each an agent pick (Q8), not a ruling"
requirements-completed: []
requirements-contributed: [RCVIEW-01]
duration: about 25 min
completed: 2026-12-17
---

# Phase 90 Plan 02: Server edges and the Target refusal links Summary

The console's error edges are fixed. A HEAD request gets its status line and headers but no body. Every 405 carries an
`Allow` header built from `ROUTES`. `--port 80` is refused in any spelling. A bind failure gives one coded stderr line
and exit 2 instead of a traceback. The Target refusal page (pinned copy unreadable) still answers 500
`CONSOLE_STAGE_ERROR` and claims no package kind, and it now links to the review's Plan and Authorization screens and
to `/runs`. Each fix has a named test that ran RED by assertion first.

BASE = `4d2315c100c9b53ac1be494b8e7d9e37f710b9d3`. Plan commit cc2e57f13d, plan sha256
`1b381934f7c75cd28fd5d4180e880ff5acec88a4b37f5a6b7dc339a26bbeec07` (confirmed before Task 1).

## Commits

| Commit | Kind | Content |
|---|---|---|
| ae3de48a09 | test (Task 1, RED) | keyword skeletons (`RUNS_PATH`, `render_refusal(links=)`, `BIND_FAILED_CODE`, `_refuse(links=, extra=)`), 4 new server tests, the edited launch test, 1 pages test, shard row |
| 587d091d5b | fix (Task 2) | HEAD guard in `_respond`, Allow on 405, port-80 refusal, coded bind failure, Target refusal links, docstring picks 7, 9, 10 and new 11 |
| (this commit) | docs | 90-02-SUMMARY.md |

`git show --name-status --format=`: ae3de48a09 lists exactly `M` of the two modules, the two test files and
`tests/suite_shards.json`; 587d091d5b lists exactly `M` of `src/hayes_verify/demo6_console_pages.py` and
`src/hayes_verify/demo6_console_server.py`.

## Decisions honoured (verbatim from 90-CONTEXT.md, the parts this plan owns)

- **CR89G-IN-05.** The Target refusal page (pinned copy unreadable) gets a link back to the review and the runs
  index. It still fails closed.
- **Server edges:**
  - CR89-IN-01: HEAD gets no 501 body;
  - CR89-IN-02: 405 carries an `Allow` header;
  - CR89-IN-03: `--port` refuses a value whose URL no browser request could pass the Host check with (the planner
    names the exact rule);
  - CR89-IN-04: a bind failure gives a coded message and non-zero exit, not a traceback.

The core-record items of D90-04 belong to 90-04; the cookie Info items were done in 90-01.

## Agent picks (Q8), not rulings

1. **`--port` rule (CR89-IN-03).** This is agent pick (Q8), not a ruling. Refuse when the integer value is `80` or
   above `65535`. Port 80 is the only value whose browser URL omits the port from Host, so `host_allowed` could never
   pass. Leading zeros already work because the Host check is built from the integer (`08080` -> 8080 is accepted).
2. **HEAD.** This is agent pick (Q8), not a ruling. `_respond` keeps the status line and every header (including
   `Content-Length`, which RFC 9110 permits) and skips the body when `self.command == "HEAD"`. HEAD is still answered
   501 `CONSOLE_METHOD_REFUSED`.
3. **Bind failure code.** This is agent pick (Q8), not a ruling. `CONSOLE_BIND_FAILED` is the server-local constant
   `BIND_FAILED_CODE`. It is never rendered, so it is not an adapter page code, and `pages.EXPLANATIONS` is unchanged
   (31).
4. **The bind test calls `main`.** This is agent pick (Q8), not a ruling. `server.ThreadingHTTPServer` is replaced in
   memory by a raiser before `main` runs, so nothing binds. This amends Phase 89 agent pick 9; the module docstring
   states the new pick 9.
5. **CR89G-IN-05 links.** This is agent pick (Q8), not a ruling. The links are the review's Plan and Authorization
   screens and `/runs`, because the refused page is the review's landing page. `/runs` is served from plan 90-08;
   until then the link is present and the route answers 404, which this plan's test does not drive.
6. **Refusal links are a keyword.** This is agent pick (Q8), not a ruling. `render_refusal(code, *, exit_code=None,
   links=())` renders each link with the existing `_link` helper (escaped), so the inspection refusal view can reuse
   it.

Executor-level picks (Q8), not rulings:
- the links are appended after the explanation and before any `CONSOLE_ENVELOPE_MALFORMED` exit-code block;
- the 405 branch tests `if allowed:` (the joined method string) in place of the former `any(...)`, so the same
  generator decides both whether the route exists and what `Allow` says;
- the port-80 rule is stated in a new docstring pick 11 (two lines), and pick 10 gains the bind-failure line.

## Pre-registered figures as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| dispatch | HEAD 4d2315c100, plan sha256 1b3819..ec07, `post_origin_allowed` 1 | as pre-registered |
| porcelain N0 | 266 | 266 at dispatch and after each commit |
| process check | 0 | 0 before every run |
| server file collected before / after | 42 / 46 | 42 (collect0) / 46 (collect) |
| pages file collected before / after | 21 / 22 | 21 / 22 |
| shard-6 / unsharded | 1909 / 10313 -> 1914 / 10318 | `shard-6 1914 10318` |
| Task 1 RED, server file | exit 1, `5 failed, 41 passed` | exit 1, `5 failed, 41 passed in 1.79s` |
| Task 1 RED, pages file | exit 1, `1 failed, 21 passed` | exit 1, `1 failed, 21 passed in 0.26s` |
| non-assertion FAILED / forbidden-failure grep | 0 / 0 | 0 / 0 |
| skeleton comments Task 1 / Task 2 | server 2, pages 1 / 0, 0 | 2, 1 / 0, 0 |
| Task 2 green | `68 passed` | exit 0, `68 passed in 1.80s` |
| `port == 80` / HEAD guard / `"Allow"` / `except OSError` / noqa | 1 / 1 / 1 / 1 / 0 | 1 / 1 / 1 / 1 / 0 |
| `pages.EXPLANATIONS` length | 31, unchanged | 31 |
| closure pins | unchanged (no import added) | no import added; the verify set (boundary pins) passed |
| module-count pin | 71, unchanged | the verify set passed |

## Evidence lines

- RED (`C:/temp/v80-p90/90-02-red-server.txt`, `90-02-red-pages.txt`; copied by hand to `90-02-red-evidence.txt`):
  - `FAILED tests/test_demo6_console_server.py::test_the_launch_arguments_line_and_token - AssertionError: ['--workspace', 'a', '--port', '80']`
  - `FAILED tests/test_demo6_console_server.py::test_head_gets_no_body - AssertionError: assert b'<!DOCTYPE h...y>\n</html>\n' == b''`
  - `FAILED tests/test_demo6_console_server.py::test_a_405_carries_an_allow_header - AssertionError: /reviews` (`assert [] == ['POST']`)
  - `FAILED tests/test_demo6_console_server.py::test_a_bind_failure_is_coded_and_non_zero - assert None == 2`
  - `FAILED tests/test_demo6_console_server.py::test_the_target_refusal_page_links_onward - assert (('href="' + '/reviews/REVIEW-.../plan') + '"') in ...`
  - `FAILED tests/test_demo6_console_pages.py::test_a_refusal_page_can_carry_fixed_links - assert 'href="/reviews/R/plan"' in ...`
- post1 (partition, completeness): exit 0, `15 passed in 17.65s`.
- green: exit 0, `68 passed in 1.80s`.
- verify set (13 nodes): exit 0, `298 passed in 68.68s (0:01:08)` (90-01's 293 plus this plan's 5). The only
  `RED`/failure-looking lines are the in-memory `RED ... AssertionError` leg lines of existing load-bearing tests.
- walk: `DANGLING 0`.
- ruff on both modules and both test files: `All checks passed!`; no line over 100 columns.
- interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

## Threat rows (90-02-PLAN.md T-90-09..17)

Every `mitigate` row names a test that exists in the tree at 587d091d5b: `test_head_gets_no_body`,
`test_a_405_carries_an_allow_header`, the edited `test_the_launch_arguments_line_and_token`,
`test_a_bind_failure_is_coded_and_non_zero`, `test_the_target_refusal_page_links_onward`, pages
`test_a_refusal_page_can_carry_fixed_links`, the still-passing `test_the_server_module_defines_main_and_a_main_guard`,
and `tests/test_suite_shard_partition.py`. No new surface outside the threat model was added.

## Deviations from Plan

None. The plan was executed as written.

## TDD Gate Compliance

The RED gate is `test(90-02)` ae3de48a09 (6 failed by assertion across the two files). The GREEN gate is `fix(90-02)`
587d091d5b (68 passed). The TDD-gate tool cannot parse pytest output. The RED evidence is recorded above and in
`C:/temp/v80-p90/90-02-red-evidence.txt`, and the gate was not marked satisfied any other way.

## Known Stubs

None that blocks this plan's goal. The `/runs` link on the Target refusal page answers 404 until plan 90-08 serves the
route (Disclosure 5). The Task 1 skeleton comments were removed in 587d091d5b (count 0).

## Self-Check: PASSED

- The files `src/hayes_verify/demo6_console_server.py`, `src/hayes_verify/demo6_console_pages.py`,
  `tests/test_demo6_console_server.py`, `tests/test_demo6_console_pages.py` and `tests/suite_shards.json` exist and
  were modified.
- The commits ae3de48a09 and 587d091d5b exist on this branch.
