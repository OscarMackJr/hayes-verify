# Phase 89: Server & Preparation Screens - Research

**Researched:** 2026-12-17 (HEAD 51c38f0985, branch `planning/aa4-d8-milestone`)
**Domain:** stdlib `http.server` adapter over the Phase 88 console core; server-rendered HTML forms; socketless handler tests
**Confidence:** HIGH for the code map and the governance traps (read from source, two measured by a read-only probe). MEDIUM for the page/route designs (proposals, no ruling).

Scope: codebase only (Q6 of the v8.0 start rulings). No network, no run, no test run. Two scratch scripts ran under `./.venv/Scripts/python.exe -I` from the session scratchpad, outside the repo. Porcelain count was 266 before and after (RESEARCH.md itself will make it 267 until the orchestrator commits).

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions (copied from 89-CONTEXT.md `<decisions>`)

Binding rulings on record, not restated as new decisions: Q2 stdlib server, no new dependencies; Q3 all eight screens, fixture runs only; Q5 fixture-only, enforced by test; OQ-1 sandbox root, tested; OQ-4 a separate console record, approve and start are two requests; OQ-9 bump the module-count pin per phase and name each module. Phase 88's D88-01..15 still stand.

**Carried Phase 88 findings (R88-C1, R88-C4, R88-C7, R88-C8)**
- **D89-01: Fix the core items first.** The first plan fixes these, before any adapter code. Each fix is RED-first, and each has a named test.
  - **CR88-WR-02.** A malformed capture still returns the run service's exit code, and the result says that `main` was called. Correct T-88-45's wording ("the start may have run; consult `list_runs`"). The renderer (D89-08) points the reviewer to the run listing for this code.
  - **CR88-WR-03.** Write-once records (the approval and the marker) are created and written in one exclusive handle. A failed write removes the partial file. A test makes the write raise once, then shows that a second approve succeeds.
  - **CR88-WR-04.** One guard, called at the top of `create_review`, `approve_review`, `start_run` and `list_runs`. It checks: the type; that the layout is the one derived from `root`; the marker bytes; `_sandbox_problem`. Tests: a junction-swap leg for `reviews`, and a hand-built foreign-store `Workspace` leg for `start_run`.
  - **CR88-IN-01.** A recorder for environment reads (`os.getenv` and `os.environ` access), or an AST sweep over the core's first-party closure, so that "no environment reads" is enforced.
  - **CR88-IN-02.** `packed-refs` is decoded per line, as bytes. One non-ASCII line no longer breaks `read_commit`.
  - **CR88-IN-03.** An unmarked directory that holds only console layout names gets a distinct coded detail, "half-built workspace", rather than CONSOLE_WORKSPACE_FOREIGN. The adapter can then tell the developer what to remove. Choosing between this detail and a cleanup on failure is a planner pick, and the cleanup must be non-recursive and per-entry.
  - **G2W-01.** A test that reaches `_identity`'s own narrow `except` (for example, a stat that raises `PermissionError`) and proves it fails closed. A mutant that widens or removes the narrowing must turn it red.
  - **G2W-02.** A bare alias-root case: the repository root's own UNC alias is refused by the pure guard, which kills the mutant that drops the "candidate itself" leg.
  - **G2I-01.** A test for the "unidentifiable root counts as overlapping" pick.
  - **G2I-02.** An invalid or over-long workspace name is refused with its own reason, not "overlaps the repository".
- **D89-02: Still carried.** CR88-IN-04 (the shard-6 `seconds` figure) is re-measured at the Phase 91 governed suite. G2I-03 (a false refusal when two cloned volumes share a serial) stays a reasoned, accepted risk, carried to the v8.0 close.
- **D89-03: The RCBND-01 tops pin (R88-C1)** is added in the plan that creates the adapter. It pins the adapter's extra closure tops to exactly `{"http", "urllib"}`, beside the existing core pin in `tests/test_demo6_console_boundary.py`, with a load-bearing leg.

**Access control (RCSRV-02, OQ-8)**
- **D89-04: The token is given once in the URL, then kept in a cookie.** At launch the server prints `http://127.0.0.1:<port>/?token=<token>`. The token comes from `secrets` and is new at each launch. The first request with a valid token sets an `HttpOnly; SameSite=Strict` cookie, then 303-redirects to the same path without the query, so the token leaves the address bar. Every later request, GET or POST, needs the cookie. A missing or wrong token gets a coded refusal page. That page echoes no input. Compare tokens with `hmac.compare_digest`.
- **D89-05: The Host header must equal `127.0.0.1:<bound port>` or `localhost:<bound port>` exactly.** Anything else is refused before routing, which guards against DNS rebinding.
- **D89-06: A `--port` flag, default 0.** The OS picks a free port and the printed URL shows it. The Host check uses the bound port. A pure bind-policy function returns `("127.0.0.1", port)` and refuses any other host. It is tested directly. `main` is never started in tests. The netblock blocks `bind`.

**Pages (RCSRV-03)**
- **D89-07: No JavaScript, and a strict set of security headers.** Pages are plain HTML forms. Every response carries `Content-Security-Policy` with `default-src 'none'`, plus only what the stylesheet route needs (for example `style-src 'self'`; `form-action 'self'`); `X-Frame-Options: DENY`; `Cache-Control: no-store`; `X-Content-Type-Options: nosniff`. A test asserts these headers on every route's response. Escape every record value with `html.escape(..., quote=True)`. The planted `<script>` fixture test (`test_console_escapes_every_record_value`) covers every page that renders a record value.
- **D89-08: Coded refusals render as a page.** Every `ConsoleResult` code from the core renders as a page that shows the code and a fixed, plain explanation. It shows no traceback, path or raw value (C7 form, D88-07). For CONSOLE_ENVELOPE_MALFORMED it also shows the exit code and points to the run listing (D89-01, WR-02).
- **D89-09: Accessibility checks are automated where they are structural.** Tests parse each page with `html.parser` and assert: `<html lang>` and a `<title>`; exactly one `<h1>`; every input has a `<label for>`; field errors appear as text beside the field. Real-browser use, keyboard flow and contrast are judged by the developer at the Phase 91 human checkpoint. No test stands in for that.

**Target/Classification (RCPREP-01, OQ-5)**
- **D89-10: A shape check plus a notice.** Validate the typed target repository and commit against `run_service_request`'s `TARGET_REPOSITORY_PATTERN` and `COMMIT_SHA_PATTERN`. Show the package kind from `demo3_fixture_run.document_kind_of` over the pinned applicability records. Show a prominent notice that the fixture corpus is evaluated whatever target is typed (`run_service_entry.py:32`, "No request-target versus fixture-target check"; the research cites it as `:30-31`). Claim nothing about the target itself. Call no subprocess classifier: `demo0_external_target_criteria` and `demo1a_target_resolution` reach `subprocess`. The fixture-run label "Fixture run: no material was retained from the target" (`demo5_labels.py:91`) appears on every preparation screen.
- **D89-11: The Review Plan is read-only.** It shows the 21 controls of the 2.0.3 approved profile and the pin. There is nothing to choose.

**Start (RCPREP-02)**
- **D89-12: Start blocks, then redirects.** `POST` Start calls `start_run` under the core's single-flight lock and waits for the fixture run to seal. It then 303-redirects to a minimal result page that shows the code, the exit code and the run id. Phase 90 replaces this page with Run Status. A start that arrives while a run is in progress gets the coded busy refusal (D88-06). There is no polling and no background thread.
- **D89-13: Approve and Start are separate POSTs.** Each POST needs the token cookie. A test proves that a start without an approval record is refused. GET never changes state.

### Claude's Discretion (agent picks under Q8, recorded as picks, not rulings)
- Module names and split (for example `demo6_console_server.py`, optional `demo6_console_pages.py`). Each module named in the plan; the `tests/test_demo1a_profile_boundaries.py` pin (now `== 69`) is bumped in the same plan (OQ-9). No `run_service_`, `demo5_` or `aa4_` prefix, no subpackage.
- The route table and URL shapes. POST-redirect-GET for every state change.
- The stylesheet: one static route that serves fixed bytes.
- The order of plans after the D89-01 fix plan, test file names and shard placement. Each new test file goes in exactly one shard of `tests/suite_shards.json` (RCBND-04).
- The cookie name, the token length (at least 32 bytes from `secrets.token_urlsafe`), and the refusal codes the adapter adds.
- Whether CR88-IN-03 is fixed by a distinct detail or by cleanup on failure (D89-01).
- Where the server's access log goes. `BaseHTTPRequestHandler.log_message` writes to stderr. It must never write to stdout, because `main`'s envelope capture uses a process-global `redirect_stdout` (CR88-WR-02). A test asserts this.

### Deferred Ideas (OUT OF SCOPE)
- Run Status polling and the inspection screens belong to Phase 90.
- Real-browser, keyboard and contrast checks belong to the Phase 91 human checkpoint.
- CR88-IN-04 is re-measured at the Phase 91 suite, and G2I-03 is carried to the v8.0 close (D89-02).
- A run-service seam to capture the envelope without `sys.stdout` (CR88-WR-02's "better fix") is out of scope under OQ-1. Noted for the developer, not planned.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| RCSRV-01 | New `python -m` module on stdlib `http.server`; `cli.py` and `pyproject.toml` unedited | Section "Findings that change the plan" 1; `git diff --quiet 310fc6bf5d..HEAD -- pyproject.toml src/hayes_verify/cli.py` exits 0 now (measured); `test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1` exists |
| RCSRV-02 | Loopback bind, foreign Host rejected, missing/wrong token rejected, tested with no socket | Socketless recipe (verified); bind-policy pure function; Host/token ordering; header/cookie design |
| RCSRV-03 | Every record value escaped in HTML | `html.escape(quote=True)` in one pages module; planted-`<script>` test over every rendering page; `send_error` override pitfall |
| RCPREP-01 | New Review, Target/Classification, Review Plan render from request shape, 2.0.3 profile, pinned applicability records, with the fixture-corpus notice | Sources and constants located (below); label imported from `demo5_labels`, never retyped |
| RCPREP-02 | Authorization writes a separate approval record; start without it refused; approve and start are two requests | Core already does this (88); adapter wiring, `read_review` gap, in-memory last-result map |
</phase_requirements>

## Summary

The core (`demo6_console.py`, `demo6_console_records.py`) already does everything the preparation screens need except two read paths: it can create, approve, start and list, but it cannot read a review or an approval back for display. The adapter needs a guarded `read_review` (or equivalent) in the core; add it in plan 1 alongside the carried fixes, under the same workspace guard.

Three findings change the plan. (1) The ruled tops pin `{"http","urllib"}` cannot hold as written: D89-07 requires `html.escape`, and `html` is a new top in the adapter closure. Measured core tops contain neither `html`, `hmac`, `argparse` nor `http`. `hmac` is avoidable (`secrets.compare_digest is hmac.compare_digest` is True, measured on 3.12.10) and `argparse` is avoidable (hand-parse `--port`/`--workspace`), but `html` is not. Recommended pin is `{"html","http","urllib"}`, recorded as a disclosure, not a silent edit. (2) A BaseHTTPRequestHandler can be driven with no socket (verified by probe: fake request object with `makefile` and `sendall`, stub server with `server_address`), but `send_error` emits its own page with none of the D89-07 headers, so `send_error` and `end_headers` must be overridden or the "every response" header test will fail on malformed requests. (3) Importing `demo5_labels` for the fixture label constant adds exactly one first-party module (`hayes_verify.demo5_labels`) to the closure and no new tops (measured); retyping the label text would trip the core's own `forbidden_reach_problems` sweep on the substring `retained`.

**Primary recommendation:** Plan 89-01 fixes the carried core items RED-first (no new src module, no pin bump). Then add two src modules (`demo6_console_pages.py` rendering, `demo6_console_server.py` handler/bind/main), bumping the pin 69 to 70 then 71, each named, with the server module's closure pinned and its extra tops pinned to `{"html","http","urllib"}` (disclosed). Use `ThreadingHTTPServer`, token cookie, Host check first, and test everything by driving the handler over in-memory streams.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Loopback bind, Host check, token/cookie | Adapter (server module) | -- | Transport policy; pure functions so tests need no socket |
| Review create/approve/start/list, sandbox, spent ids | Console core (`demo6_console`) | records module | Already built and pinned in Phase 88; adapter calls only these |
| HTML rendering, escaping, fixed refusal text, security headers | Pages module | Server (`end_headers`/`send_error`) | One escaping home makes RCSRV-03 testable; headers applied at one choke point |
| Target shape check | Records/request contract (`run_service_request` patterns) | Pages (field errors) | Patterns are single-sourced; adapter only displays |
| Package kind, 21 controls, pin | Read-only helpers (`demo3_fixture_run.document_kind_of`, profile JSON, `request_contract.APPROVED_*`) | Pages | No subprocess, no network |
| Last start result (code, exit code, run id) | Server in-memory map | Core `list_runs` fallback | Nothing persists a start result; the PRG target needs something to render |
| Real-browser, keyboard, contrast | Developer (Phase 91 checkpoint) | -- | No test settles it (D89-09) |

## Standard Stack

Stdlib only; no package is installed (Q2, RCSRV-01). Python 3.12.10 in `.venv` [VERIFIED: probe run, `sys.version`]. `pytest>=8,<9` is the only test dependency [CITED: 88 research / pyproject].

| Module | Use | Constraint |
|--------|-----|------------|
| `http.server` (`ThreadingHTTPServer`, `BaseHTTPRequestHandler`) | Adapter | top `http`; kept in the adapter module only |
| `urllib.parse` (`urlsplit`, `parse_qs`) | Query and form decoding | top `urllib`; adapter only |
| `http.cookies` | Cookie parse (`SimpleCookie` inside `try`) | covered by top `http` |
| `html` (`escape`) | Escaping | new top `html`; pages module |
| `secrets` | `token_urlsafe(32)` and `compare_digest` | already a core top; use `secrets.compare_digest` (identical object to `hmac.compare_digest`) so `hmac` stays out of the tops [VERIFIED: probe] |
| `sys` | `sys.stderr` log, launch line | already a core top |

**Package Legitimacy Audit:** No external packages are recommended; nothing to slopcheck. Packages removed: none. Flagged: none.

**Do not use** `argparse` (adds a top; hand-parse two flags) or `hmac` directly (adds a top; same function via `secrets`). If the planner prefers `hmac.compare_digest` as D89-04 literally says, the tops pin becomes `{"hmac","html","http","urllib"}`; either is an agent pick to disclose.

## Architecture Patterns

### System architecture (data flow)

```
launch: main(argv) -> parse --workspace/--port (hand parser) -> bind_address("127.0.0.1", port) [pure]
        -> open_workspace(path) [core; refuses, prints coded refusal to stderr, exit 2]
        -> token = secrets.token_urlsafe(32) -> ThreadingHTTPServer(addr, handler_class(state))
        -> print launch URL (stdout, once, before serve) -> serve_forever()

request: socket -> BaseHTTPRequestHandler.parse_request
   |-- malformed -> send_error (overridden: coded page + security headers)
   v
 do_GET / do_POST (all other methods -> coded 405)
   1. Host header == 127.0.0.1:<bound port> | localhost:<bound port>   else coded refusal (no echo)
   2. origin-form path only (starts "/", not "//"), else coded refusal
   3. GET with ?token= valid -> Set-Cookie (HttpOnly; SameSite=Strict; Path=/) + 303 to the same
      route without the query (Location built from the matched route, never from raw input)
   4. cookie token via secrets.compare_digest else coded refusal page (echoes nothing)
   5. route table (dict, exact match / REVIEW_ID_PATTERN fullmatch) -> core call -> pages.render_*
   6. POST: Content-Length cap, urlencoded only, field whitelist, no duplicates; state change then 303 (PRG)
   -> end_headers (overridden) adds CSP / X-Frame-Options / Cache-Control / nosniff on EVERY response
```

### Recommended structure (agent picks; names to be fixed in the plans)

```
src/hayes_verify/
  demo6_console.py          # core: carried fixes + guarded read_review (no new module)
  demo6_console_records.py  # + records codes/consts if CR88-IN-03/G2I-02 add codes
  demo6_console_pages.py    # NEW (69 -> 70): render_* functions, fixed explanations, CSS bytes, escape
  demo6_console_server.py   # NEW (70 -> 71): handler factory, access control, routes, bind_address, main
tests/
  test_demo6_console_pages.py     # structural a11y, escaping, exhaustive code explanations
  test_demo6_console_server.py    # socketless handler: Host, token, cookie, headers, PRG, busy, stderr log
  (+ edits to test_demo6_console_core/workspace/boundary/records for the D89-01 fixes)
```

Placing pages and server in two modules lets the pages module sit under the existing core network-clean test (it needs only `html`), while only the server carries `http`/`urllib`. Both new test files go in shard-6 beside the other four demo6 files (they are sibling files; any shard is allowed but exactly one).

### Route table (proposal, POST-redirect-GET)

| Method path | Screen | Notes |
|---|---|---|
| GET `/` | New Review form | label + fixture notice; no state |
| POST `/reviews` | creates review | `create_review`; on OK 303 to `/reviews/<id>`; on field shape failure re-render form with field errors (200/422), no redirect |
| GET `/reviews/<id>` | Target/Classification | shape-check result, `document_kind_of`, notice, label |
| GET `/reviews/<id>/plan` | Review Plan | 21 controls, 2.0.3 pin, read-only |
| GET `/reviews/<id>/authorize` | Authorization | review record, approval status, two separate forms |
| POST `/reviews/<id>/approve` | approve | 303 back to authorize |
| POST `/reviews/<id>/start` | start | blocks; stores result in memory; 303 to `/reviews/<id>/result` |
| GET `/reviews/<id>/result` | minimal result | code, exit code, run id; falls back to `list_runs` text if none in memory |
| GET `/static/console.css` | stylesheet | fixed bytes, still cookie-gated |

`<id>` is accepted only through `re.fullmatch(records.REVIEW_ID_PATTERN, ...)`. Dispatch is a literal dict of handlers; never `getattr(self, name)` (governance item 5 below).

### Pattern: socketless handler driver (VERIFIED by probe on 3.12.10)

```python
class FakeRequest:                      # stands in for the accepted socket
    def __init__(self, raw: bytes):
        self._raw, self.sent = raw, bytearray()
    def makefile(self, mode, bufsize=-1):
        return io.BytesIO(self._raw)    # rfile
    def sendall(self, data):            # wbufsize == 0 -> _SocketWriter -> sendall
        self.sent += bytes(data)

class StubServer:
    server_address = ("127.0.0.1", 8080); server_name = "127.0.0.1"; server_port = 8080

def drive(handler_class, raw: bytes) -> bytes:
    request = FakeRequest(raw)
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        handler_class(request, ("127.0.0.1", 50000), StubServer())   # __init__ handles one request
    assert buffer.getvalue() == ""      # access log goes to stderr, never stdout (CR88-WR-02)
    return bytes(request.sent)
```

Observed output: `HTTP/1.0 200 OK ... Content-Length: 9 ...`, and the default `log_message` wrote to stderr. The handler class constructor runs `setup/handle/finish`; `protocol_version` defaults to HTTP/1.0, so no keep-alive loop. No `socket.bind` or `connect` is reached, so this runs under `-p tests.aa4_suite_netblock`. `main` itself takes an injectable `server_factory` so the launch line and shutdown can be tested with a stub that has `server_address`, `serve_forever` and `server_close`.

### Anti-patterns
- **Echoing request input in any refusal.** Token/Host/route refusals show a code and fixed text only (D89-04, D89-08).
- **Building a redirect Location from `self.path`.** `//evil.example/` parses as a netloc through `urlsplit`; build Location from the matched route and a validated id.
- **Relying on stdlib error pages.** `send_error` writes its own HTML with no CSP; override it.
- **Adding headers per route.** Do it once in `end_headers`, or one route will miss them.
- **Printing from a handler.** Any stdout write during a start lands in `redirect_stdout`'s buffer and yields CONSOLE_ENVELOPE_MALFORMED (WR-02 scenario). The only `print` allowed is the launch line, before `serve_forever`.
- **Retyping the fixture label.** Import `demo5_labels.RUN_LABEL_FIXTURE`.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---|---|---|---|
| Constant-time token compare | `==` or manual loop | `secrets.compare_digest` | timing; same function as `hmac.compare_digest` |
| Escaping | custom replace chain | `html.escape(s, quote=True)` | D89-07; one home |
| Target/commit shape | new regex | `request_contract.TARGET_REPOSITORY_PATTERN` (+ `TARGET_REPOSITORY_MAX_LENGTH` 200) and `COMMIT_SHA_PATTERN` via `re.fullmatch` | single-sourced; the core's `review_problem` already requires a valid request |
| Package kind | own classifier | `demo3_fixture_run.document_kind_of(records)` (`PACKAGE_KIND = "DEMO3_FIXTURE_RUN_PACKAGE"`) | no subprocess |
| 21 controls and pin | duplicated lists | `request_contract.APPROVED_CONTROL_IDS`, `APPROVED_PROFILE_DIGEST`, `CONFIRMED_EMS_COMMIT`; profile JSON `docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json` for collector/evaluator ids | measured: 21 controls, `ems_pin.ems_commit` 1544dc19... |
| Fixture label | literal | `demo5_labels.RUN_LABEL_FIXTURE` | avoids the `retained` needle sweep; single-sourced |
| Form decoding | split on `&` | `urllib.parse.parse_qs(body, keep_blank_values=True)` | percent-decoding; reject duplicates yourself |
| HTML structure checks | regex | `html.parser.HTMLParser` in tests | D89-09 |

## Findings that change the plan

1. **Tops pin vs `html`.** Core closure tops (measured): `__future__, collections, contextlib, datetime, errno, hashlib, hayes_verify, io, json, jsonschema, os, pathlib, re, referencing, secrets, sys, tempfile, threading, typing`. The adapter needs `html` (D89-07), `http` and `urllib`. Pin the adapter's extra tops (adapter closure tops minus `demo6_console` closure tops) to exactly `{"html","http","urllib"}` and disclose the divergence from R88-C1's `{"http","urllib"}` wording (the ruling accepted a disclosure written before D89-07 chose `html.escape`). This is an agent pick under Q8, not a ruling; flag it in the plan and the SUMMARY.
2. **`demo5_labels` import.** Measured: the labels closure adds only `hayes_verify.demo5_labels` to the core's first-party closure and no tops. `tests/test_run_service_retained_gates.py:219-228` limits importers of `run_service_retained`, not importers of labels. The adapter/pages closure pin must list `hayes_verify.demo5_labels` (core's list is `_RUN_SERVICE_FIRST_PARTY` plus the two demo6 modules; plus pages/server).
3. **Core gaps for the screens.** No core function reads a review or an approval. Add a guarded `read_review(workspace, review_id)` returning `(review, approval_or_None)` in plan 1 (same guard as CR88-WR-04, same C7 stage form: add a stage name to `records.STAGES` only if a new stage is introduced; otherwise reuse `"review"`).
4. **The result page has no stored source.** `start_run` returns the envelope in memory only. Keep a bounded in-memory dict `review_id -> (code, exit_code, run_id)` in the server state; the GET result page renders it, or, if absent (restart), says so and points at `list_runs`. The redirect carries nothing but the validated review id, so no query echo.
5. **Busy is reachable only with threads.** `ThreadingHTTPServer` lets a second start arrive during the first and meet `_START_LOCK`. A plain `HTTPServer` would queue it in the socket backlog and never show CONSOLE_BUSY. Use `ThreadingHTTPServer`; test busy by holding `console._START_LOCK` and driving a POST (the core test `test_start_is_busy_while_the_lock_is_held` is the pattern).
6. **Run service still refuses real-repo starts** (v6.7 close marker). All adapter tests use `tempfile.TemporaryDirectory()` workspaces outside the repo (pytest's own tmp base is inside the repo and D88-01 refuses it). Never pass `--basetemp`.

## Carried Phase 88 fixes: how, and how to prove each (plan 89-01)

Common rule: RED by `AssertionError` (never ImportError at collection), disarm in memory only, `monkeypatch` only as a test parameter (rule (u)), each fix with a `test_<rule>_is_load_bearing` leg where the fix is a check. Pre-register figures before dispatch. Existing test files: `tests/test_demo6_console_{core,workspace,boundary,records}.py` (all shard-6, no shard edit unless a new file is added).

| Item | Fix | Named test (proposed) |
|---|---|---|
| CR88-WR-02 | In `_start_checked`, malformed capture returns `ConsoleResult(CONSOLE_ENVELOPE_MALFORMED, "", {"exit_code": code, "envelope": None})`. Docstring/threat wording: "the start may have run; consult `list_runs`". The branch is currently untested (grep: no test names it). | `test_a_malformed_capture_still_reports_the_exit_code` using a stub `entry.main` that prints two lines and returns 0; asserts code, `value["exit_code"] == 0`, `value["envelope"] is None` |
| CR88-WR-03 | `_write_once(path, data)` opens `"xb"`, writes, on any exception closes and `unlink(missing_ok=True)`, re-raises. Use in `approve_review` and for the marker in `open_workspace`. Seam for the test: a module-level `_open_exclusive(path)` that the test replaces (in memory) with a handle whose `write` raises once. | `test_a_failed_approval_write_leaves_no_file_and_a_second_approve_succeeds`; same for the marker (`open_workspace` retried after a failed marker write) |
| CR88-WR-04 | `_workspace_problem(workspace, real_root)` = type check, `workspace == Workspace(root, root/store, root/sandbox, root/reviews)`, marker (not link, is file, bytes == `MARKER_BYTES`), then `_sandbox_problem`. Call it first in `create_review`, `approve_review`, `start_run`, `list_runs`, and the new `read_review`; a refusal maps to `CONSOLE_WORKSPACE_MARKER_INVALID` / `CONSOLE_SANDBOX_REFUSED` with the fixed detail. Add keyword-only `real_root: Path = _REAL_ROOT` to the three functions lacking it. Existing tests hand-build a `Workspace` only at `test_demo6_console_workspace.py:121` (`_workspace_of`, used with `_sandbox_problem`) so the guard should not break them; confirm by running the four demo6 files. | `test_reviews_junction_swap_is_refused_by_create_and_approve` (junction removed with `os.rmdir`), `test_a_foreign_store_workspace_is_refused_by_start_run` (hand-built `Workspace(root, <other store>, ...)`, stub `main` records zero calls), `test_workspace_guard_is_load_bearing` (swap `_workspace_problem` for a no-op in memory, observe the write, restore) |
| CR88-IN-01 | Prefer the AST sweep: over `first_party_closure(SRC/"demo6_console.py", ...)` (and later the adapter closure) flag any `ast.Name`/`ast.Attribute` whose identifier is `environ`, `getenv` or `environb`. Measured: no hit in the run-service closure today (only docstrings, which an AST name walk ignores). A runtime recorder is optional and weaker (the stdlib reads env inside `tempfile`). | `test_the_core_closure_reads_no_environment`, `test_the_environment_sweep_is_load_bearing` (planted `os.getenv` source, then sweep with the identifier removed from the set) |
| CR88-IN-02 | `_packed_value`: `for raw in packed.read_bytes().splitlines()`, skip empty and `#`/`^` lines as bytes, `value, _, name = raw.partition(b" ")`, compare `name.strip() == ref.encode("ascii")`, decode only the matched value as ASCII. | `test_read_commit_survives_a_non_ascii_packed_ref_line` (one `\xc3\xa9` line plus a matching ASCII ref) |
| CR88-IN-03 | Pick the distinct detail (not cleanup): cleanup of a nested sandbox tree cannot be non-recursive per entry without a walker, and it deletes under the protected-tree rules. In `open_workspace`, an existing unmarked non-empty directory whose entries are a non-empty subset of `{store, sandbox, reviews}` returns `CONSOLE_WORKSPACE_FOREIGN` with a fixed detail `"half-built workspace: remove the directory and open it again"`. Records: the detail constant lives in records beside the other fixed details. Adapter shows the text keyed by that detail. | `test_a_half_built_workspace_gets_its_own_detail`, `test_a_foreign_directory_keeps_the_foreign_detail` |
| G2W-01 | In memory, patch `pathlib.Path.stat` (as a test parameter `monkeypatch`) to raise `PermissionError` for one ancestor of a temp path, so the real `_identity` runs; assert `_workspace_path_problem` returns `CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY` (or the G2I-02 code if it classifies permission errors differently) and `open_workspace` creates nothing. Then point T-88-95 at it. Mutant check: in memory change the narrow `except` to `OSError`; the test must go red. | `test_identity_failure_other_than_not_found_fails_closed`, with a `..._is_load_bearing` leg that swaps `_identity` for a widened copy |
| G2W-02 | Add pure-guard id `unc_repository_root` (path = the alias of the repository root itself) to `ALIAS_REFUSAL_IDS` and `UNC_ALIAS_IDS` in `test_demo6_console_workspace.py`; never call the opener with it. Mutant: forward loop over `candidate.parents` only. | `test_the_repository_roots_own_unc_alias_is_refused` |
| G2I-01 | `console._identity_overlap(Path(tmp)/"x", Path(tmp)/"gone") is True`; mutant `if root_id is None: return False` must turn it red. | `test_an_unidentifiable_root_counts_as_overlapping` |
| G2I-02 | New refusal code `CONSOLE_WORKSPACE_NAME_INVALID`, tested before the resolved-overlap check. Rule on the final path component only (so the UNC alias tests with `::$INDEX_ALLOCATION` mid-path are unaffected): reject characters in `<>:"/\|?*`, control characters, trailing dot or space, and length over a fixed cap. Adding a code changes `len(records.RESULT_CODES) == 22` at `tests/test_demo6_console_records.py:379-381` to 23 and the pages exhaustiveness test must cover it. | `test_an_invalid_or_overlong_workspace_name_is_refused_with_its_own_code`, load-bearing leg |

**Mitigation-rule note (CLAUDE.md):** every threat row in the plans for these fixes must name the test above (and the task that creates it); `accept` rows for G2I-03 and CR88-IN-04 need a rationale and carry to the stated phases.

## Page and access-control details

- **Security headers:** override `end_headers` to add, in this order, `Content-Security-Policy: default-src 'none'; style-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'`, `X-Frame-Options: DENY`, `Cache-Control: no-store`, `X-Content-Type-Options: nosniff`. Override `send_error` to render a coded page through the same path. Override `version_string` to a fixed name. The header test iterates the route table plus the malformed-request, unknown-route, wrong-method, bad-Host and bad-token cases.
- **Cookie:** `Set-Cookie: <name>=<token>; HttpOnly; SameSite=Strict; Path=/` (no `Secure`: plain loopback HTTP). Parse with `http.cookies.SimpleCookie` in `try/except` (a malformed Cookie header is a refusal, not a 500). The query token is honored only on GET and only for the exact parameter; a POST with a query token and no cookie is refused.
- **Origin/CSRF (agent pick):** SameSite=Strict plus the Host check cover loopback CSRF; additionally refusing a POST whose `Origin` header is present and not `http://<allowed host>` is cheap and testable. Record it as a pick.
- **Body limits:** require `Content-Length`, cap (for example 8192), `Content-Type: application/x-www-form-urlencoded`, whitelist field names, reject duplicates, refuse with a coded page. Never echo values.
- **Field errors beside the field:** shape-check target and commit in the pages/server layer with the two request patterns (and the 200-char max) so the form can say which field failed; `create_review` alone returns the single fixed detail `"the review does not make a valid run request"`.
- **Every preparation screen shows:** `<html lang="en">`, a `<title>`, one `<h1>`, the fixture label (imported), and the fixture-corpus notice. Inputs each have `<label for>`; the approver field is a text input (stored exactly as typed, D88-10).
- **Coded refusal page:** a fixed table `code -> explanation` over `records.RESULT_CODES` plus the adapter-added codes; an exhaustiveness test asserts every code has text and none contains a path separator, traceback token or `{`. CONSOLE_ENVELOPE_MALFORMED additionally renders the exit code (an int validated as int, escaped anyway) and a link to the run listing.
- **Adapter-added codes** (kept in the adapter/pages modules, not in the records result contract): host refused, token refused, route unknown, method refused, form invalid, body too large. Do not define module-level `EXIT_*` integers (governance item 6); `main` returns 0 or 2 plainly.

## Governance traps (re-checked against the tree)

| # | Trap | Source | What the phase must do |
|---|---|---|---|
| 1 | Module-count pin `assert len(outside) == 69` and the `new_since_phase_23` set | `tests/test_demo1a_profile_boundaries.py:1579-1590` (measured) | Pages commit: 69 to 70, add `demo6_console_pages.py` to the set and the docstring; server commit: 70 to 71, add `demo6_console_server.py`. The outside-minus-new count stays 35. Name the modules in each plan |
| 2 | Boundary test pins: `EXPECTED_MODULES` (`test_the_demo6_module_set_is_the_expected_one` asserts `sorted(SRC.glob("demo6_*.py")) == sorted(EXPECTED_MODULES)` and `set(CLOSURE_PINS) == set(EXPECTED_MODULES)`) | `tests/test_demo6_console_boundary.py:54,700-702` | Split into core modules (still under `network_reach_problems`, which forbids `http`/`urllib`) and the adapter module (own pin with the tops pin and a load-bearing leg). The module-set test must name all four or all five |
| 3 | `forbidden_reach_problems` needles `retained`, `consumption`, `publish_v67`, `install_network_block` over every identifier and string constant of the demo6 modules | boundary test `:153-158,670-673` | Page text must not contain those substrings (for example the word "consumption" in an explanation of CONSOLE_AUTHORIZATION_SPENT). Extend the sweep to the new modules |
| 4 | Outcome-literal routing: no string constant equal to PASS, FAIL, UNSUPPORTED, HUMAN_REVIEW_REQUIRED, AUTHORITY_GAP, NOT_APPLICABLE | `tests/test_demo1a_profile_boundaries.py:590-604,1093-1109` | Phase 89 shows no outcomes; do not spell them |
| 5 | Profile-consumer sweep | `:765-791,860-919` | Do not spell `DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE`, `DEMO_1A_PROFILE_CANDIDATE`, `R0/R2/R2P/R3/R4` as whole strings |
| 6 | Crash-matrix run-service pins and dynamic-name pins | `tests/test_run_service_crash_matrix.py:4809-4830,5812-5842` | No `run_service_*` module name. No `getattr/setattr/hasattr` with a non-literal name, no `vars()`, `locals()`, `__dict__`. Route dispatch by literal dict. Never name `_seal` |
| 7 | Exit codes disjoint | `tests/test_run_service_entry_gates.py:155,680-688` | No module-level `EXIT_* = int` outside {0,2-14,20-27} |
| 8 | Test-only names in src | `tests/test_demo3_seam_isolation.py:179-203` | Never import the `tests` package or spell a `tests/demo3_*.py` stem. The core already reads `tests/demo3_run_fixtures/<corpus>` as a path, which is allowed |
| 9 | Discovery tokens over `src/**/*.py` | `src/hayes_verify/demo0_component_discovery.py:223-300` | Avoid `applicability_state`, `live_evaluat`, defining `run_evaluation`/`EvaluatorRegistry`/`collect_repository_evidence`. Run `tests/test_demo0_*.py` after adding a module |
| 10 | Line length 100, no new `# noqa`; ruff only on edited files, run the line-length regression gate | `tests/test_lint_line_length_regression.py:555,744` | Wrap inline HTML. The existing `except Exception  # noqa: BLE001` pattern in the core is established; new code should not add more |
| 11 | Shard partition: every new `tests/test_*.py` in exactly one shard, `collected` counts and `unsharded_collected` consistent, 3600 s ceiling | `tests/test_suite_shard_partition.py:338-404`; `tests/suite_shards.json` (unsharded 10213; shard-6 `collected` 1809, `seconds` 1747.43, stale per CR88-IN-04) | Measure each new file's collected count with `--collect-only`, add to shard-6 and to `unsharded_collected` in the same plan. Do not change `seconds` here (re-measured at Phase 91) |
| 12 | Consumption/credential sweeps: rules (a)-(d), (l), (n), (q), (u) | `tests/test_v67_consumption_record.py:584-715`; `tests/test_demo1b_consumption_record.py` | No string containing `v6.7-RISKMVP-CONSUMPTION` or `v6.7-MILESTONE-AUDIT`, no `repository_root=REPO_ROOT` in run/main/replay calls, never bind the name `monkeypatch` other than as a parameter, never bind `inspect`, no dynamic constructs in files naming the demo1b run module. Express the denylist by prefix |
| 13 | `cli.py` byte-pinned to `v2.1`; `pyproject.toml` unedited | `tests/test_demo0_execution_path_reconciliation.py:273` | `-m` module only |
| 14 | In-repo basetemp / credential sweep | `tests/test_aa4_suite_credential_sweep.py` | Workspaces under `tempfile.TemporaryDirectory()`; no `--basetemp`; no `.gitignore` edit |
| 15 | Scratch and stray files | project memory | Scratch outside the repo; compare the full porcelain count (266) after every executor |

## Common Pitfalls

### Pitfall 1: A green header test that misses error responses
**What goes wrong:** Headers are asserted on routes only; a malformed request line or unsupported method returns `send_error`'s stock page without CSP.
**Avoid:** override `send_error`; include malformed-line, oversized-header, unknown-method cases in the header test.

### Pitfall 2: Stdout writes during a start
**What goes wrong:** Any handler thread printing to stdout during the `redirect_stdout` in `_start_checked` corrupts the envelope capture, so a sealed run reports MALFORMED and the next start reports SPENT.
**Avoid:** stderr-only logging (the stdlib default `log_message` already does that; keep it), a test that drives every route under `redirect_stdout` and asserts an empty buffer, and the WR-02 fix so the exit code survives anyway.

### Pitfall 3: Open redirect / header injection in the token redirect
**Avoid:** `urlsplit` treats `//host/path` as a netloc; accept only origin-form paths and build Location from the matched route.

### Pitfall 4: `except OSError` swallowing the netblock
A runtime test that catches `OSError` hides a blocked reach. The boundary journey uses recording stubs (not raising); extend the existing `test_console_journey_opens_no_connection_and_starts_no_process` to drive the same journey through the handler. Do not call `install_network_block()` (refuses nesting under the governed plugin).

### Pitfall 5: Thread-global lock vs the test's stub
The start lock `_START_LOCK` is module-global. A test that leaves it held (assertion before release) poisons later tests. Use `try/finally` around `acquire`/`release`.

### Pitfall 6: Rendering a value that is not a string
Review records are JSON; an approver typed as `<script>` is stored exactly (D88-10). Escape at every interpolation, including attribute values and the exit code. The planted-script test must plant in the approver, target and commit fields and then assert the raw `<script>` never appears while the escaped form does, on the authorize, target and result pages.

### Pitfall 7: Phase 91 will not catch governance reds
Items 1, 2, 6, 7, 9 and 11 of the table above run in shards no per-phase verify set names. Add the named nodes to the verify set of the plan that creates the file (project memory: subset verification hides these).

## Code Examples

### Bind policy (pure; tested directly, never started)
```python
def bind_address(host: str, port: int) -> tuple[str, int]:
    if host != "127.0.0.1" or type(port) is not int or not 0 <= port <= 65535:
        raise ValueError("the console binds 127.0.0.1 only")
    return ("127.0.0.1", port)
```
Test names (proposed): `test_console_binds_loopback_only` (accepts `("127.0.0.1", 0)`, refuses `"0.0.0.0"`, `""`, `"localhost"`, `"::1"`, a LAN address, and a bool port), plus a leg proving `main` calls the factory with the policy's result.

### Host check (pure)
```python
def host_allowed(header: str | None, port: int) -> bool:
    return header in (f"127.0.0.1:{port}", f"localhost:{port}")
```
`test_console_rejects_a_foreign_host_header`: missing Host, `evil.example`, `127.0.0.1` without port, wrong port, `127.0.0.1:<port>.evil.example`, `LOCALHOST:<port>` (case: decide and pin; exact match refuses it), and a duplicate Host header; each returns the coded refusal, with no routing side effect (stub core records zero calls).

## State of the Art
Nothing in this area moved: `http.server` is documented by the stdlib as not production-grade (basic security checks only), which is why the access control above is explicit [CITED: docs.python.org/3/library/http.server.html]. No library research is warranted under Q2.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | Pin the adapter extra tops as `{"html","http","urllib"}` rather than the ruled `{"http","urllib"}` | Findings 1 | Developer may want `html` avoided or the ruling re-asked; low cost, disclosure covers it |
| A2 | `secrets.compare_digest` is acceptable in place of the literal `hmac.compare_digest` of D89-04 | Standard Stack | If the developer wants the literal call, add `hmac` to the tops pin |
| A3 | `ThreadingHTTPServer` rather than serial `HTTPServer` | Findings 5 | A serial server makes the busy refusal unreachable over HTTP |
| A4 | CR88-IN-03 by distinct detail, not cleanup | Fix table | D89-01 left it to the planner |
| A5 | New code `CONSOLE_WORKSPACE_NAME_INVALID` for G2I-02 (22 to 23 codes) | Fix table | Alternative: a distinct detail on an existing code, avoiding the records pin edit |
| A6 | Optional Origin check on POST | Page details | Extra refusal path, extra test; drop if over-scoped |
| A7 | Result page state held in server memory | Findings 4 | Alternative is a validated query string, which echoes input |

## Open Questions (RESOLVED)

1. **Does the developer accept `{"html","http","urllib"}`?** Recommendation: adopt as an agent pick, disclosed in the plan and SUMMARY (Q8 unattended pace; no STOP).
   RESOLVED: the orchestrator asked the developer rather than taking an agent pick, because two rulings conflicted. The developer ruled R89-P1 "Pin {html,http,urllib} (Recommended)" (`89-CHECKPOINT-PLAN-RULINGS.md`, 8445591554). The related R89-P2 ruling was "secrets.compare_digest (Recommended)". Implemented and disclosed in 89-04.
2. **Should `read_review` live in the core?** Recommendation yes, in plan 89-01, under the new guard; otherwise the adapter would read `reviews/` files itself and bypass the guard (the exact CR88-WR-04 failure).
   RESOLVED: agent pick under v8.0 Q8 (not a ruling). `read_review` goes in the core, disclosed in 89-01 § Disclosures.
3. **Result-page source after a server restart.** In-memory only means the page can say "no result in this launch". Accepting that is consistent with D89-12 ("minimal"); Phase 90 replaces it.
   RESOLVED: agent pick under v8.0 Q8 (not a ruling). After a restart the page says no start result is held in this launch, disclosed in 89-03 and 89-05.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12.10 | -- |
| pytest 8.x | tests | yes (per 88 research) | 8.4.2 | -- |
| `tests.aa4_suite_netblock` plugin | governed test command | yes (in tree) | -- | -- |
| Network / browser | -- | not used | -- | real-browser checks go to the Phase 91 checkpoint |

Missing with no fallback: none.

## Validation Architecture

Config: `.planning/config.json` has `workflow.test_command` `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock`; `nyquist_validation` is absent, so this section applies. Use `-rfEs` if reporting skips (`-rs` alone replaces the default `-r fE`). Never a leading `VAR=` assignment, never `--basetemp`, never pipe pytest into `tail` (exit code is tail's).

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest >=8,<9 |
| Config file | `pyproject.toml` (unedited) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -rfEs -p tests.aa4_suite_netblock tests/test_demo6_console_server.py tests/test_demo6_console_pages.py` |
| Phase-wide set | `... tests/test_demo6_console_core.py tests/test_demo6_console_workspace.py tests/test_demo6_console_records.py tests/test_demo6_console_boundary.py tests/test_demo1a_profile_boundaries.py tests/test_suite_shard_partition.py tests/test_demo0_execution_path_reconciliation.py` plus the governance nodes of traps 6, 7, 9, 10, 12 |
| Full suite | Phase 91 only (six governed shards); not a per-phase gate |

### Phase Requirements to Test Map (proposed names; the plans must create them)

| Req ID | Behavior | Test Type | Command | File |
|--------|----------|-----------|---------|------|
| RCSRV-01 | `cli.py` and `pyproject.toml` unchanged since the base | command | `git diff --quiet 310fc6bf5d..HEAD -- pyproject.toml src/hayes_verify/cli.py` exits 0 (planner names the base; v7.2 close is `31bd327fdd`, start rulings `310fc6bf5d`; both exist) | existing |
| RCSRV-01 | v2.1 byte pin | unit | `pytest tests/test_demo0_execution_path_reconciliation.py::test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1` | exists |
| RCSRV-01 | module is `-m`-runnable with a `main`/`__main__` guard | unit | `test_the_server_module_defines_main_and_a_main_guard` (AST) | new |
| RCSRV-02 | loopback-only bind policy | unit | `test_console_binds_loopback_only` | new, server |
| RCSRV-02 | foreign/missing Host refused before routing | handler | `test_console_rejects_a_foreign_host_header` | new, server |
| RCSRV-02 | missing/wrong token refused; no echo; compare is constant-time function | handler | `test_console_rejects_a_missing_or_wrong_token`, `test_the_refusal_page_echoes_no_input` | new, server |
| RCSRV-02 | URL token sets HttpOnly SameSite=Strict cookie and 303s without the query; POST needs the cookie | handler | `test_the_first_valid_token_sets_the_cookie_and_redirects_clean` | new, server |
| RCSRV-02 | access log never reaches stdout; every route under `redirect_stdout` leaves it empty | handler | `test_no_route_writes_to_stdout` | new, server |
| RCSRV-02 | the legs above are load-bearing | in-memory | `test_host_check_is_load_bearing`, `test_token_check_is_load_bearing` | new, server |
| RCSRV-03 | planted `<script>` in approver/target/commit is escaped on every rendering page | handler | `test_console_escapes_every_record_value` | new, pages or server |
| RCSRV-03 | security headers on every route and error path | handler | `test_every_response_carries_the_security_headers` (includes `send_error` paths) | new, server |
| RCSRV-03 | exhaustive code-to-explanation, no raw value | unit | `test_every_console_code_renders_a_fixed_explanation` | new, pages |
| RCSRV-03 | closure/tops pin of the adapter | static | `test_console_adapter_extra_tops_are_pinned`, `test_console_adapter_closure_matches_its_pin`, `..._is_load_bearing` | boundary (edit) |
| RCPREP-01 | New Review, Target, Plan render the label, the fixture notice, `document_kind_of` kind, 21 controls, pin | handler | `test_the_preparation_screens_render_the_fixture_label_and_notice`, `test_the_review_plan_lists_the_21_controls_and_the_pin` | new, server/pages |
| RCPREP-01 | shape check beside the field with the two request patterns | handler | `test_a_bad_target_or_commit_shows_a_field_error_beside_the_field` | new |
| RCPREP-01 | structural accessibility | unit | `test_every_page_has_lang_title_one_h1_and_labelled_inputs` (`html.parser`) | new, pages |
| RCPREP-02 | approve writes the separate record; start without it refused; GET never changes state | handler | `test_start_without_an_approval_is_refused_over_http`, `test_approve_and_start_are_separate_posts`, `test_no_get_changes_state` (listing the workspace tree before and after) | new, server |
| RCPREP-02 | busy refusal renders; malformed capture renders exit code and listing pointer | handler | `test_a_start_during_a_start_renders_the_busy_refusal`, `test_the_malformed_envelope_page_shows_the_exit_code` | new, server |
| RCBND-01 | boundary tests still pass with the adapter present; journey extended through the handler | existing + edit | `tests/test_demo6_console_boundary.py` (all) | edit |
| RCBND-04 | pin 71, shard placement | existing | `tests/test_demo1a_profile_boundaries.py`, `tests/test_suite_shard_partition.py` | edit |
| D89-01 | each carried fix | per fix table | see the fix table | edits |

### Sampling Rate
- Per task commit: the new/edited test file plus its sibling demo6 files.
- Per wave merge: the phase-wide set above.
- Phase gate: that set green, porcelain count 266 plus the plan's own files, then `/gsd-verify-work`.

### Wave 0 Gaps
- [ ] `tests/test_demo6_console_pages.py`, `tests/test_demo6_console_server.py`: new, with the fake-request driver from the pattern section (put the driver in the server test file, not a new helper module, to avoid another shard/governance surface).
- [ ] Shard-6 `collected` and `unsharded_collected` updated per measured `--collect-only` counts.
- [ ] No framework install needed.

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | yes (per-launch token) | `secrets.token_urlsafe(32)`, `secrets.compare_digest` |
| V3 Session Management | yes (cookie) | HttpOnly, SameSite=Strict, Path=/, new token per launch |
| V4 Access Control | yes | Host check then token on every route including static; approve/start separate |
| V5 Input Validation | yes | request patterns via `re.fullmatch`, REVIEW_ID_PATTERN for ids, body cap and field whitelist |
| V6 Cryptography | no hand-rolled | stdlib `secrets` only |
| V7 Error handling/logging | yes | coded pages, no traceback/path; stderr access log; token never logged |
| V14 Configuration | yes | CSP, X-Frame-Options, nosniff, no-store |

### Known Threat Patterns

| Pattern | STRIDE | Mitigation (enforcing check must be named in the plan) |
|---------|--------|--------------------------------------------------------|
| DNS rebinding | Spoofing | `test_console_rejects_a_foreign_host_header` + its load-bearing leg |
| Token guess / absence | Spoofing | `test_console_rejects_a_missing_or_wrong_token`; token length asserted `>= 32` bytes of entropy |
| Token leakage via address bar, log or Referer | Info disclosure | `test_the_first_valid_token_sets_the_cookie_and_redirects_clean`; `test_no_route_writes_the_token_to_the_log`; `Referrer-Policy: no-referrer` header is an optional addition (not in D89-07; agent pick) |
| Stored/reflected XSS | Tampering | `test_console_escapes_every_record_value` |
| Clickjacking / mixed content | Tampering | headers test |
| CSRF from another local origin | Tampering | SameSite=Strict + Host check; optional Origin test |
| Open redirect / header injection | Tampering | `test_redirect_location_is_built_from_the_matched_route` (planted `//evil`, CR/LF in path) |
| Oversized or malformed body | DoS | `test_an_oversized_or_malformed_form_is_refused` |
| Start from GET, or without approval | Elevation | `test_no_get_changes_state`, `test_start_without_an_approval_is_refused_over_http` |
| Network reach / subprocess from the adapter | Elevation | extended `test_console_journey_opens_no_connection_and_starts_no_process`, adapter closure pin |
| Foreign store written via a stale Workspace | Tampering | `test_a_foreign_store_workspace_is_refused_by_start_run` (D89-01) |
| Environment read | Info disclosure | `test_the_core_closure_reads_no_environment` (D89-01) |

## Sources

### Primary (HIGH)
- Source read at HEAD: `src/hayes_verify/demo6_console.py`, `demo6_console_records.py`, `run_service_request.py:52-60`, `demo3_fixture_run.py:264-279`, `demo5_labels.py:85-95`, `run_service_entry.py:20-45`.
- `tests/test_demo6_console_boundary.py`, `tests/test_demo1a_profile_boundaries.py:1530-1600`, `tests/suite_shards.json`, `tests/test_suite_shard_partition.py`.
- Probe (read-only, `./.venv/Scripts/python.exe -I`): handler driven with in-memory streams on Python 3.12.10; measured closures of `demo6_console`, `demo5_labels`, `demo3_fixture_run`, `run_service_request`; `secrets.compare_digest is hmac.compare_digest` is True.
- `.planning/research/v8.0/RESEARCH.md` (sections 0, 5, 6, 7), `88-REVIEW.md`, `88-REVIEW-GAPS2.md`, `88-CHECKPOINT-CLOSE.md`.

### Secondary (MEDIUM)
- Python docs for `http.server` security caveat (not re-fetched this session; training knowledge plus the probe).

### Tertiary (LOW)
- None.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, stdlib only, probed.
- Architecture: MEDIUM, route/page design is a proposal; the testing recipe is verified.
- Pitfalls: HIGH, each traced to a file and line or a measurement.

**Research date:** 2026-12-17
**Valid until:** until the next change to `demo6_console*.py` or the pin tests (about 30 days)
