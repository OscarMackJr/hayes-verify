---
phase: 89-server-preparation-screens
plan: 04
subsystem: demo6-console
tags: [RCSRV-01, RCSRV-02, RCSRV-03, RCBND-01, RCBND-04, D89-03, D89-04, D89-05, D89-06, D89-07, R89-P1, R89-P2, OQ-9]
requires:
  - "89-03: demo6_console_pages.py (render_new_review, render_refusal, render_continue, STYLESHEET, escape, the eight adapter codes), module pin 70, shard-6 1862 / unsharded 10266"
  - "89-CHECKPOINT-PLAN-RULINGS.md R89-P1 (extra tops {html,http,urllib}) and R89-P2 (secrets.compare_digest)"
  - "89-CONTEXT.md D89-03..D89-07"
provides:
  - "src/hayes_verify/demo6_console_server.py: bind_address (loopback only), host_allowed, token_matches, cookie_token, query_token, parse_arguments, launch_line, new_token, match_route, route_path, ConsoleState, ConsoleHandler (header choke point, coded send_error, stderr-only status log, Origin rule, body limits, literal ROUTES with New Review and the stylesheet), make_handler, main"
  - "tests/test_demo6_console_server.py: socketless driver (FakeRequest, StubServer, drive_logged, drive, parse_response, request_bytes, bound) and 16 access-control tests with RED lines bind_loopback, host_check, token_check"
  - "tests/test_demo6_console_boundary.py: CORE_MODULES / ADAPTER_MODULES split, CLOSURE_PINS[demo6_console_server], ADAPTER_EXTRA_TOPS {html,http,urllib}, adapter_extra_tops_problems, two adapter tests with RED lines adapter_tops_added, adapter_tops_missing, adapter_tops_hmac"
  - "tests/test_demo1a_profile_boundaries.py: module pin 70 -> 71, demo6_console_server.py in new_since_phase_23"
  - "tests/suite_shards.json: shard-6 1880, unsharded_collected 10284"
affects: [89, 90, 91]
tech-stack:
  added: []
  patterns:
    - "socketless BaseHTTPRequestHandler driver: the handler class is constructed over an in-memory request object and a stub server; no socket is bound and main is never called"
    - "one header choke point: end_headers adds every SECURITY_HEADERS pair; send_error renders a coded page through the same _respond path, forcing HTTP/0.9 to HTTP/1.0 so headers are written"
    - "access helpers called by bare module-global name, so an in-memory monkeypatch disarms the check (load-bearing legs)"
key-files:
  created:
    - src/hayes_verify/demo6_console_server.py
    - tests/test_demo6_console_server.py
    - .planning/phases/89-server-preparation-screens/89-04-SUMMARY.md
  modified:
    - tests/test_demo6_console_boundary.py
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
key-decisions:
  - "Developer ruling R89-P1, Selection \"Pin {html,http,urllib} (Recommended)\": the adapter's extra closure tops are pinned to exactly {html, http, urllib}; this departs from R88-C1/D89-03's two-top wording {http, urllib}"
  - "Developer ruling R89-P2, Selection \"secrets.compare_digest (Recommended)\": tokens are compared with secrets.compare_digest, the same function object as hmac.compare_digest (asserted in test_the_launch_arguments_line_and_token); hmac is not a top"
  - "Pick 1: module name demo6_console_server.py and ThreadingHTTPServer (agent pick (Q8), not a ruling)"
  - "Pick 2: cookie hv_console_token, token secrets.token_urlsafe(32) (43 characters), no Secure flag (agent pick (Q8), not a ruling)"
  - "Pick 3: exact, case-sensitive Host match; duplicate Host refused (agent pick (Q8), not a ruling)"
  - "Pick 4: query token on GET only, as the single token parameter; any other query refused; a POST with a query refused (agent pick (Q8), not a ruling)"
  - "Pick 5: a present POST Origin must be http://127.0.0.1:<port> or http://localhost:<port>; Referrer-Policy no-referrer sent (agent pick (Q8), not a ruling)"
  - "Pick 6: body limits before routing: Transfer-Encoding refused, one numeric Content-Length up to 8192, a non-empty body must be application/x-www-form-urlencoded (agent pick (Q8), not a ruling)"
  - "Pick 7: statuses host 400, token 403, origin 403, route 404, method 405 or 501, form 400, body 413, malformed 400; REVIEW_UNKNOWN 404, STAGE_ERROR 500, other core codes 409 (agent pick (Q8), not a ruling)"
  - "Pick 8: log_request writes 'console <status>' and log_message 'console message' to stderr; nothing from the request is logged (agent pick (Q8), not a ruling)"
  - "Pick 9: main is never called in tests; its composition is checked by AST (agent pick (Q8), not a ruling)"
  - "Pick 10: a launch refusal writes one line to stderr and returns 2; no module-level EXIT_* constant (agent pick (Q8), not a ruling)"
  - "the 16 test names (agent pick (Q8), not a ruling)"
requirements-completed: []
requirements-contributed: [RCSRV-01, RCSRV-02, RCSRV-03, RCBND-01, RCBND-04]
duration: about 45 min
completed: 2026-12-17
---

# Phase 89 Plan 04: Loopback console server and access layer Summary

**A stdlib `http.server` adapter, `python -m hayes_verify.demo6_console_server --workspace <path> [--port N]`, that
binds 127.0.0.1 only, refuses foreign Host headers and missing or wrong per-launch tokens with coded pages that echo
nothing, moves the token from the address into an `HttpOnly; SameSite=Strict` cookie by a 303 built from the matched
route, puts the D89-07 headers on every response including stdlib error paths, logs only a status number to stderr,
and serves the New Review screen and the stylesheet. Its closure is pinned with exactly the three ruled extra tops.**

## Commits

| Task | Commit | Subject |
|---|---|---|
| 1 (RED) | `85959bb0b3` | test(89-04): console server skeleton, 16 RED socketless tests, adapter closure and extra-tops pin {html,http,urllib}, module pin 70 to 71, shard-6 row (RCSRV-01..03, RCBND-01, RCBND-04; D89-03..D89-07; R89-P1, R89-P2) |
| 2 (green) | `b4c2d7d798` | feat(89-04): loopback console server: bind policy, Host and token checks, cookie redirect, security headers on every response, coded refusals, body limits (RCSRV-01..03; D89-04..D89-07; R89-P2) |
| 2 (fix) | `a60ed4f74c` | fix(89-04): review route matched by re.fullmatch over a pattern string, so the server closure carries no compile call and equals its pin (D89-03) |
| SUMMARY | this commit | docs(89-04): summary |

BASE `0536994cf7e87a3f86c115e5593ac4a45ba211ae`. Plan sha256
`a55636df0228eca2093b2a86f946f5433224d04ca853b7de3c6519a48d98b0a8`, confirmed before Task 1.

## Rulings applied, quoted verbatim

**R89-P1** (89-CHECKPOINT-PLAN-RULINGS.md). Selection (verbatim): "Pin {html,http,urllib} (Recommended)". Effect:
"the adapter's extra closure tops are pinned to exactly `{"html","http","urllib"}`. D89-07's `html.escape` stands. The
plan and the SUMMARY disclose that this departs from R88-C1/D89-03's two-top wording. R88-C1 and D89-03 are otherwise
unchanged."

**Disclosure:** the pin `ADAPTER_EXTRA_TOPS = frozenset({"html", "http", "urllib"})` departs from R88-C1/D89-03's
two-top wording `{"http", "urllib"}`. R88-C1 and D89-03 are otherwise unchanged.

**R89-P2** (89-CHECKPOINT-PLAN-RULINGS.md). Selection (verbatim): "secrets.compare_digest (Recommended)". Effect:
"the token comparison uses `secrets.compare_digest`. `hmac` is not a top. The plan discloses the equivalence
(`secrets.compare_digest is hmac.compare_digest`)."

**Disclosure:** `secrets.compare_digest is hmac.compare_digest` is True on this interpreter; the test file asserts it.
D89-04's text names `hmac.compare_digest`; the module calls the same function through `secrets`.

**R88-C1** (88-CHECKPOINT-CLOSE.md): **Ruling: "Accept both (Recommended)".** "RCBND-01 may be ticked as met, with both
narrowings on the record. The {"http", "urllib"} tops pin is a named Phase 89 item."

## Decisions quoted verbatim (89-CONTEXT.md)

- **D89-03: The RCBND-01 tops pin (R88-C1)** is added in the plan that creates the adapter. It pins the adapter's
  extra closure tops to exactly `{"http", "urllib"}`, beside the existing core pin in
  `tests/test_demo6_console_boundary.py`, with a load-bearing leg.
- **D89-04: The token is given once in the URL, then kept in a cookie.**
  - At launch the server prints `http://127.0.0.1:<port>/?token=<token>`. The token comes from `secrets` and is new at
    each launch.
  - The first request with a valid token sets an `HttpOnly; SameSite=Strict` cookie, then 303-redirects to the same
    path without the query, so the token leaves the address bar.
  - Every later request, GET or POST, needs the cookie. A missing or wrong token gets a coded refusal page. That page
    echoes no input.
  - Compare tokens with `hmac.compare_digest`.
- **D89-05: The Host header must equal `127.0.0.1:<bound port>` or `localhost:<bound port>` exactly.** Anything else
  is refused before routing, which guards against DNS rebinding.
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

D89-03 is applied as ruled by R89-P1 (three tops). D89-04 is applied as ruled by R89-P2 (`secrets.compare_digest`).
D89-07's escaping half is 89-03's (`test_every_renderer_escapes_its_values`, carried note); this plan carries the header
half (`test_every_response_carries_the_security_headers`).

## Agent picks (v8.0 Q8), not rulings

Picks 1-10 are listed in key-decisions, each marked "agent pick (Q8), not a ruling". The 16 test names, each an agent
pick (Q8), not a ruling: `test_console_binds_loopback_only`, `test_the_bind_policy_is_load_bearing`,
`test_console_rejects_a_foreign_host_header`, `test_host_check_is_load_bearing`,
`test_console_rejects_a_missing_or_wrong_token`, `test_token_check_is_load_bearing`,
`test_the_refusal_page_echoes_no_input`, `test_the_first_valid_token_sets_the_cookie_and_redirects_clean`,
`test_redirect_location_is_built_from_the_matched_route`, `test_every_response_carries_the_security_headers`,
`test_no_route_writes_to_stdout_or_logs_the_token`, `test_an_oversized_or_malformed_body_is_refused`,
`test_a_post_from_a_foreign_origin_is_refused`, `test_the_new_review_screen_is_served_behind_the_token`,
`test_the_server_module_defines_main_and_a_main_guard`, `test_the_launch_arguments_line_and_token`.

## Pre-registered figures, as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| module-count pin before / after | 70 -> 71; outside-minus-new 35 | `len(outside) == 70` before; 71 after (grep 1); `test_the_module_scope_figures_are_the_measured_set` green in post1 and set (the 35 assertion unchanged) |
| shard-6 / unsharded before / after | 1862 / 10266 -> 1880 / 10284 | 1862 / 10266 before; `shard-6 1880 10284 True 1` after |
| server file collected | 16 | `16 tests collected` (`89-04-collect.txt`) |
| boundary file collected before / after | 16 / 18 | `18 tests collected` (`89-04-collectb.txt`) |
| Task 1 RED | exit 1, `16 failed, 0 passed` | exit 1, `16 failed in 0.64s`; FAILED 16; non-assertion 0; forbidden grep 0 |
| Task 2 green | `16 passed` | exit 0, `16 passed in 0.53s`; RED lines bind_loopback, host_check, token_check once each |
| server closure tops | the 22 listed | identical (`89-04-closure.txt` line 1) |
| server closure first-party | `_RUN_SERVICE_FIRST_PARTY` + 5 (23) | identical, 23 names (line 2) |
| server closure dynamic | `{"hayes_verify.aa4_run_record_sink:open"}` | identical (line 3), after the fix commit `a60ed4f74c` (see Deviation 2) |
| server tops minus demo6_console tops | `["html", "http", "urllib"]` | `['html', 'http', 'urllib']` |
| `secrets.compare_digest is hmac.compare_digest`; `len(secrets.token_urlsafe(32))` | True; 43 | True (asserted in `test_the_launch_arguments_line_and_token`, green); `len(new_token()) >= 43` green |
| stdlib handler socketless behaviour | GARBAGE and HTTP/0.9 shape, PUT 501, `//evil.example/x` to `/evil.example/x`, duplicate Host via `get_all` | as pre-registered: the 11 header cases are green, including GARBAGE 400, `GET /` 400, PUT 501, `//evil.example/` redirect to `/`, duplicate Host 400 |
| SC1 | exit 0 | `0` (`89-04-sc1.txt`) |
| porcelain N0 | 266 | 266 at dispatch, after each commit |

## Evidence

- **RED (Task 1)**, `C:/temp/v80-p89/89-04-red-evidence.txt`: 16 FAILED lines, all assertion failures, for example
  `test_console_binds_loopback_only - AssertionError: assert ('', 0) == ('127.0.0.1', 0)`,
  `test_host_check_is_load_bearing - AssertionError: assert 501 == 400`,
  `test_no_route_writes_to_stdout_or_logs_the_token - AssertionError: ('new_review', '127.0.0.1')`,
  `test_the_server_module_defines_main_and_a_main_guard - AssertionError: parse_arguments`. The TDD gate cannot parse
  pytest. This file is the evidence, and the gate is not marked satisfied any other way.
- **post1**, `89-04-post1.txt`: exit 0, `35 passed in 22.95s`; every `failed|error` line is an in-memory
  `RED ... AssertionError` leg line (24 lines); `adapter_tops_added`, `adapter_tops_missing`, `adapter_tops_hmac` 1 each.
- **Green**, `89-04-green.txt`: exit 0, `16 passed in 0.53s`.
- **Closure**, `89-04-closure.txt`: three lines equal to the pin.
- **Governance set** (the 89-03 node list plus `tests/test_demo6_console_server.py`), `89-04-set.txt`: exit 0,
  `395 passed in 144.51s (0:02:24)`; lines matching `failed|error` other than `RED ... AssertionError` legs: 0.
- **collect6**, `89-04-collect6.txt`: `167 tests collected`.
- **Walk**, `89-04-walk.txt`: `DANGLING 0`.
- **SC1**, `89-04-sc1.txt`: `git diff --quiet 310fc6bf5d..HEAD -- pyproject.toml src/hayes_verify/cli.py` printed `0`.
- **Content greps** on the module: skeleton 0; import lines 13; forbidden call/import/noqa 0; `sys.stdout.write(` 1;
  `retained|consumption|publish_v67|install_network_block` 0.
- **ruff check** on the module and the three edited or new test files: `All checks passed!`.
- **Interpreter**: every command used `./.venv/Scripts/python.exe`;
  `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` printed
  `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- No socket was bound and `main` was never called; every run used `-p tests.aa4_suite_netblock`.

## Deviations from Plan

1. **Edits by a replace script instead of the Edit tool.** The boundary-file, module-pin and shard edits were made by
   short `./.venv/Scripts/python.exe` scripts in `$SP` (`89-04-edit_boundary.py`, `89-04-edit_pins.py`) doing
   exact-count string replacements with the content the plan names.
2. **[Rule 1 - Bug] An extra fix commit for the closure pin.** The first implementation compiled the review-route
   pattern with `re.compile`. The import-closure analyser counts a `compile` call as dynamic, so the measured dynamic
   set gained `hayes_verify.demo6_console_server:compile` and no longer matched the pre-registered pin. The closure probe
   found this after the feat commit `b4c2d7d798` and before the governance set ran. The fix is in the module only: the
   route is now matched with `re.fullmatch(_REVIEW_ROUTE_PATTERN, path)` over a pattern string. It was committed alone
   as `a60ed4f74c`. The pin and the pre-registered figure were not edited, and the closure then equalled the pin. As a
   result `HEAD~1` of the SUMMARY commit is this fix commit (`M src/hayes_verify/demo6_console_server.py`, as the
   verify expects); the feat commit is `HEAD~2`.
3. **`ruff format`** was run on the two files this plan creates (the server module and its test file) to wrap long
   lines. The plan allows this.
4. **Test 12's no-Content-Length case is built as raw bytes**, because `request_bytes` adds a Content-Length to every
   POST unless a Content-Length or Transfer-Encoding header is given (the documented helper rule).
5. **Additions beyond the named contract**, all private and needed by the plan's text: `_HTML`, `_CSS`,
   `_COOKIE_ATTRIBUTES`, `_PORT_PATTERN`, `_LENGTH_PATTERN`, `_REVIEW_ROUTE_PATTERN`, `_REVIEW_KEYS`,
   `_REVIEW_SUFFIXES`, `_OTHER_STATUS` (409), and the handler helpers `_read_form` and `_origin_allowed`. On
   `KeyboardInterrupt`, `main` writes `console stopped` to stderr.

No forbidden command was attempted. No tracking file (STATE.md, ROADMAP.md, REQUIREMENTS.md, 89-VALIDATION.md) was edited.

## Known Stubs

None. The `reviews` route key and the review route keys are matched and redirect correctly but have no handler in
`ROUTES` yet (a GET returns `CONSOLE_ROUTE_UNKNOWN` 404). That is intended: 89-05 adds the review routes behind this
access layer.

## Threat Flags

None outside the plan's threat register. The module opens a listening socket only in `main` (T-89-45, T-89-59), and
no test calls `main`.
