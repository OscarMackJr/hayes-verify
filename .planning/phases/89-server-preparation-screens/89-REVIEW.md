---
phase: 89-server-preparation-screens
reviewed: 2026-12-17T19:58:19Z
depth: deep
files_reviewed: 12
files_reviewed_list:
  - src/hayes_verify/demo6_console.py
  - src/hayes_verify/demo6_console_pages.py
  - src/hayes_verify/demo6_console_records.py
  - src/hayes_verify/demo6_console_server.py
  - tests/suite_shards.json
  - tests/test_demo1a_profile_boundaries.py
  - tests/test_demo6_console_boundary.py
  - tests/test_demo6_console_core.py
  - tests/test_demo6_console_pages.py
  - tests/test_demo6_console_records.py
  - tests/test_demo6_console_server.py
  - tests/test_demo6_console_workspace.py
findings:
  critical: 0
  warning: 6
  info: 13
  total: 19
status: issues_found
---

# Phase 89: Code Review Report

**Reviewed:** 2026-12-17T19:58:19Z
**Depth:** deep
**Files Reviewed:** 12
**Status:** issues_found

## Summary

Scope: diff `a8aad54710..1f540efcd8` over the four console modules and seven test and pin files, plus the
unchanged code they call (`run_service_entry.paths_overlap`, `run_service_request` patterns,
`demo3_fixture_run.document_kind_of`, `records.review_problem`, and the stdlib `http.server`,
`socketserver` and `http.cookies` paths the handler depends on).

The access layer is mostly sound. Host is checked before routing and exactly. The token is compared
in constant time. Every response goes through the single `end_headers` choke point, including the
stdlib `send_error` paths and HTTP/0.9. Every Location header is rebuilt from a validated route key
and review id, so CRLF injection and open redirects are not possible. The body size is checked
before the body is read. No request value is echoed or logged. Every renderer escapes through
`pages.escape`, and the escaping tests use a `<script>` plant on every renderer. The workspace guard
fails closed on every exception path.

There are no Critical findings. The six Warnings are:
- The token cookie is not isolated by port (WR-01).
- The `SimpleCookie` parser can be made to drop the console's cookie (WR-02).
- A legitimate non-ASCII approver name cannot be submitted (WR-03).
- A failed package-kind read is shown as a negative claim (WR-04).
- Two test gaps against explicit decisions: the D89-07 header test does not cover the review routes (WR-05), and two guard mutants survive the full demo6 test set (WR-06).

Evidence runs (all under `C:/temp/v80-p89/`, venv interpreter, no socket bound, no source or test
file edited):
- `89-review-pytest.txt`: the six demo6 test files, **182 passed** (19 + 24 + 21 + 33 + 30 + 55).
- `89-review-probe.py` / `89-review-probe-out.txt`: socketless reproductions P1-P11, cited below.
- `89-review-mutants.py` with `89-review-mutant-{type_leg,kind_guard,origin}.txt`: in-memory mutants
  applied at session start, with the six demo6 files run against each. `type_leg` gave 182 passed
  (survives), `kind_guard` gave 182 passed (survives), and `origin` gave 1 failed and 181 passed
  (killed; this is the control).
- `89-review-collect.txt`: shard-6 collect-only, 1915 collected (see IN-13).

## Narrative Findings (AI reviewer)

## Warnings

### CR89-WR-01: The token cookie is not isolated by port. It leaks to every 127.0.0.1 service, and a second launch overwrites the first

**File:** `src/hayes_verify/demo6_console_server.py:85`, `:376-378`
**Issue:** The cookie is `hv_console_token=<token>; HttpOnly; SameSite=Strict; Path=/` on host
`127.0.0.1`. Cookies are not isolated by port (RFC 6265 §8.5), and a cookie's identity is its name, host
and path, never its port. This has two consequences:
1. **Leak.** The browser sends the token cookie to every other HTTP service on `127.0.0.1:<any port>`
   that the reviewer's browser visits, such as a dev server or another tool's local UI. Pages on
   `127.0.0.1:<other port>` are also *same-site*, so `SameSite=Strict` does not stop requests from them
   carrying the cookie. Only the Origin check (agent pick 5) stops their POSTs. The access model
   (D89-04) treats the token as the only credential, yet that credential is handed to every
   co-hosted loopback service. No row of the 89-04 threat model names or accepts this.
2. **Overwrite.** Two consoles run at once, for example on two workspaces, set the same cookie name on the
   same host and path. Opening the second launch's URL replaces the first's cookie, and every later
   request to the first console gets `403 CONSOLE_TOKEN_REFUSED` until its URL is pasted again, which
   then breaks the second.

**Reproduction:** Launch console A on port P1, open its URL, then launch console B on P2 and
open its URL. The next GET to A sends B's token, and `token_matches` returns False, giving 403. This
was reasoned from RFC 6265 and the emitted line (P7 prints
`hv_console_token=X; HttpOnly; SameSite=Strict; Path=/`). It was not reproduced in a browser, since no
socket may be bound.
**Fix:** Make the cookie name launch-specific so launches cannot overwrite each other, and
record the remaining leak as an `accept` threat row with its rationale (plain-HTTP loopback cannot
isolate by port):
```python
def cookie_name(port: int) -> str:
    return f"hv_console_token_{port}"
# Set-Cookie: cookie_name(state.port) + "=" + token + _COOKIE_ATTRIBUTES
# cookie_token(values, name=cookie_name(state.port))
```

### CR89-WR-02: A foreign cookie in the same header makes `SimpleCookie` drop the console token, which locks the reviewer out

**File:** `src/hayes_verify/demo6_console_server.py:149-161`
**Issue:** `http.cookies.SimpleCookie.load` stops parsing at the first cookie it cannot tokenize,
and it raises nothing. The `CookieError` guard therefore never fires, and every cookie after the bad
one is lost. Because of WR-01, the browser's Cookie header for `127.0.0.1` holds cookies set by any
loopback service on any port. A JSON-valued cookie, a value with a space, or a cookie named like an
attribute (`path`) placed before `hv_console_token` makes `cookie_token` return None. Every request
then gets 403.
**Reproduction (run, P2/P3):**
- `cookie_token(['other={"a":1}; hv_console_token=TTT'])` returns `None`
- `cookie_token(['other=a b; hv_console_token=TTT'])` returns `None`
- `cookie_token(['path=/; hv_console_token=TTT'])` returns `None`
- Through the handler, `Cookie: other={"a": 1}; hv_console_token=<valid>` gives **403**
  CONSOLE_TOKEN_REFUSED.

**Fix:** Do not use `SimpleCookie` for this one lookup. Split the header yourself and require
exactly one exact-name pair:
```python
def cookie_token(values, name=COOKIE_NAME):
    if values is None or len(values) != 1:
        return None
    found = [v for k, _, v in (p.strip().partition("=") for p in values[0].split(";")) if k == name]
    return found[0] if len(found) == 1 else None
```
Add a test with a foreign JSON cookie before the console cookie.

### CR89-WR-03: A non-ASCII approver name cannot be submitted, and the refusal blames the form

**File:** `src/hayes_verify/demo6_console_server.py:330-341`
**Issue:** The page declares `<meta charset="utf-8">`, so a browser sends `approver=Jos%C3%A9`.
`_read_form` decodes the percent-escapes with `encoding="ascii", errors="strict"`, which raises
`UnicodeDecodeError`, and that is returned as `400 CONSOLE_FORM_INVALID` with the text "The form was not one the
console sent". The core contract stores the approver "exactly as given"
(`approve_review` docstring, core `:511`), and `record_bytes` is ASCII-escaped JSON, so the core
accepts the name. Only the adapter refuses it. T-89-70 / `test_a_form_with_unknown_duplicate_or_non_ascii_fields_is_refused`
pins the refusal for `corpus`, where it does no harm, but the same decode applies to the free-text
approver field.
**Reproduction (run, P1/P3):** `POST /reviews/<id>/approve` with body `approver=Jos%C3%A9` gives **400**
and `CONSOLE_FORM_INVALID`. `console.approve_review(ws, id, approver="José")` gives `CONSOLE_OK`.
**Fix:** Decode the form as strict UTF-8, which still refuses invalid bytes. The shape checks
(`field_problems`, `review_problem`) already restrict target, commit and corpus to ASCII patterns:
```python
return parse_qs(raw.decode("ascii"), keep_blank_values=True, strict_parsing=True,
                encoding="utf-8", errors="strict", max_num_fields=8)
```
Keep the existing `corpus=%C3%A9` case: it still fails, as `CONSOLE_FORM_INVALID` through
`_single_fields`, or with a 422 field error from `field_problems`. Update the T-89-70 wording to match.

### CR89-WR-04: A failed package-kind read is shown as the claim "not of the fixture package kind"

**File:** `src/hayes_verify/demo6_console_server.py:494-496`; `src/hayes_verify/demo6_console_pages.py:323-332`
**Issue:** `_get_target` maps every non-OK `pinned_package_kind` result to `None`, and `render_target`
renders `None` as a factual statement: "The pinned package records are not of the fixture package
kind." The page then answers 200. A read failure (`CONSOLE_STAGE_ERROR`, such as a JSON decode error or an
`OSError`, or a guard refusal) is therefore presented as a positive classification. The TEST_ONLY
kind is also collapsed into the same sentence, so the kind is never shown, though D89-10 says "Show
the package kind".
**Reproduction (run, P4):** Overwrite the sandbox copy of the applicability records with `not json`.
`pinned_package_kind` returns `CONSOLE_STAGE_ERROR error workspace: JSONDecodeError`.
`GET /reviews/<id>` returns **200**, and the body contains "not of the fixture package kind".
**Fix:** Pass the result code through and render three cases: the fixture kind, another named kind
(escape and show it), or "The pinned package records could not be read," optionally with a
refusal status:
```python
kind = console.pinned_package_kind(...)
if kind.code != records.CONSOLE_OK:
    handler._refuse(kind.code); return
_html(handler, 200, pages.render_target(review, kind.value))   # render_target shows kind or "no recognised kind"
```

### CR89-WR-05: The D89-07 header test does not cover any review route

**File:** `tests/test_demo6_console_server.py:177-195`, `:380-395`
**Issue:** D89-07 says "A test asserts these headers on every route's response." The only header
assertion (`test_every_response_carries_the_security_headers`) iterates the 11 plan-04 cases in
`_header_cases`. None of the plan-05 responses is checked:
- GET target, plan, authorize and result (200);
- POST `/reviews` 303 and 422;
- approve 303 and 422;
- start 303 and 409/500;
- the `_review_or_refuse` 404.

`grep SECURITY_HEADERS tests/` finds only that one loop. The choke point makes a regression unlikely
today. Still, a mutant in which `_html` or `_redirect` writes its head through
`BaseHTTPRequestHandler.end_headers(handler)` would pass every test.
**Fix:** Extend `_header_cases`, or add a second loop, to drive each review route, using a bound
workspace, a core-created approved review and the `_StubMain` stub. Assert the five headers exactly
once per response.

### CR89-WR-06: Two workspace-guard mutants survive the whole demo6 test set

**File:** `src/hayes_verify/demo6_console.py:274-276`, `:306-307`, `:743-746`; `tests/test_demo6_console_core.py:786-850`
**Issue:** CR88-WR-04 (D89-01) lists the type check as the guard's first leg. Each leg after it
has a load-bearing test (layout, marker, sandbox), but the type leg does not. No test passes a non-`Workspace` or a
`Workspace` subclass. The guard call in `pinned_package_kind` is also untested: the
only test (`test_pinned_package_kind_reads_the_sandbox_copy`) uses a valid workspace. Both mutants
survive:
- `_workspace_type_problem = lambda w: False` gives **182 passed** (run,
  `89-review-mutant-type_leg.txt`). A `Workspace` subclass passes layout and marker; a non-tuple
  falls through to `STAGE_ERROR`, not the coded refusal.
- `pinned_package_kind` without its `_workspace_problem` call gives **182 passed** (run,
  `89-review-mutant-kind_guard.txt`). The foreign-store `hand` workspace would read its sandbox
  unguarded.
- The control mutant (`_origin_allowed` returning True) is killed: 1 failed (`origin`).

**Fix:** Add `console.create_review(None, ...)`, a `type("W", (console.Workspace,), {})(*ws)`
subclass case and a `tuple(ws)` case, each asserting `CONSOLE_WORKSPACE_MARKER_INVALID` with detail
`_NOT_A_WORKSPACE_DETAIL`, plus an in-memory disarm leg. Add
`assert console.pinned_package_kind(hand).code == records.CONSOLE_WORKSPACE_MARKER_INVALID` to
`test_a_foreign_store_workspace_is_refused_by_start_run_and_list_runs`.

## Info

### CR89-IN-01: HEAD gets 501 with a body

**File:** `src/hayes_verify/demo6_console_server.py:252-261`
**Issue:** `HEAD /` gives 501 with a 384-byte body (run, P9). A HEAD response must not carry a body (RFC 9110 §9.3.2).
**Fix:** Skip writing `body` in `_respond` when `self.command == "HEAD"`, or answer HEAD with 405 and no body.

### CR89-IN-02: 405 responses carry no `Allow` header

**File:** `src/hayes_verify/demo6_console_server.py:404-406`
**Issue:** `GET /reviews` gives 405 with no `Allow` header (run, P11). RFC 9110 §15.5.6 requires one.
**Fix:** Collect the methods of `ROUTES` for the key and send `Allow`.

### CR89-IN-03: `--port 80` (or `00080`) is accepted, but no browser request can pass the Host check

**File:** `src/hayes_verify/demo6_console_server.py:135-139`, `:175-196`
**Issue:** Browsers omit `:80` from Host, so `host_allowed(["127.0.0.1"], 80)` returns False (run, P10), and every request gets 400.
**Fix:** Refuse port 80 in `parse_arguments`, or accept the port-less form only when `port == 80`.

### CR89-IN-04: A bind failure ends in a traceback, after the workspace was already created

**File:** `src/hayes_verify/demo6_console_server.py:607-613`
**Issue:** `ThreadingHTTPServer(address, ...)` is outside any `try`. An `OSError` (port in use) prints a traceback and exits 1. That contradicts agent pick 10 ("one line to stderr and returns 2"). `open_workspace` has already built the workspace by then.
**Fix:** Wrap the construction. Catch `OSError`, write one fixed line, and return 2.

### CR89-IN-05: `HTTPServer.allow_reuse_address = 1` sets `SO_REUSEADDR` on Windows

**File:** `src/hayes_verify/demo6_console_server.py:613`
**Issue:** The venv's `socketserver.TCPServer.server_bind` sets `SO_REUSEADDR` (confirmed by source inspection). On Windows, that lets another socket of the same user bind the same `127.0.0.1:<port>` and take connections, along with the cookie.
**Fix:** Use a subclass with `allow_reuse_address = False`, and set `SO_EXCLUSIVEADDRUSE` where available. Not reproduced, because no bind is allowed.

### CR89-IN-06: Ctrl-C during a start kills the run thread, and the process exits 0

**File:** `src/hayes_verify/demo6_console_server.py:613-623`
**Issue:** `ThreadingHTTPServer.daemon_threads` is True (confirmed), so `server_close` does not wait. A KeyboardInterrupt while `start_run` holds the lock ends the interpreter mid-run, and `main` still returns 0.
**Fix:** Set `daemon_threads = False` (with `block_on_close`), or refuse shutdown while `_START_LOCK` is held. Return a non-zero code after an interrupt.

### CR89-IN-07: Two approvals at once give 500 STAGE_ERROR instead of APPROVAL_EXISTS

**File:** `src/hayes_verify/demo6_console.py:527-539`
**Issue:** `exists()` is checked first, then `_write_once`. A concurrent approval that loses the race gets `FileExistsError`, which surfaces as `CONSOLE_STAGE_ERROR error approval: FileExistsError` (run, P5; an approval file was planted between the check and the create). Under `ThreadingHTTPServer`, a double-click on Approve reaches this. The behaviour fails closed but uses the wrong code.
**Fix:** Catch `FileExistsError` around `_write_once` and return `CONSOLE_APPROVAL_EXISTS`.

### CR89-IN-08: `start_run` follows links that `read_review` refuses

**File:** `src/hayes_verify/demo6_console.py:586-588`, `:608-611`
**Issue:**
- `approval_path.is_file()` follows a symlink, but `read_review` refuses a linked approval (`:718-720`).
- `request.json` and `authorization.json` are written with `write_bytes`, which follows a pre-planted link and writes outside the workspace.

Exploiting either needs local write access to the workspace.
**Fix:** Apply the `_is_link` check to the approval and to both output files, and write them with exclusive create, or unlink a planted file first.

### CR89-IN-09: `review.json` is not written once, so a failed write leaves a review directory that never opens

**File:** `src/hayes_verify/demo6_console.py:498-500`
**Issue:** `mkdir` is followed by `write_bytes`. A partial write leaves a directory whose GET answers 500 STAGE_ERROR permanently.
**Fix:** Use `_write_once`, and remove the directory if it fails.

### CR89-IN-10: `read_review` does not check that the stored id matches the requested id

**File:** `src/hayes_verify/demo6_console.py:709-715`
**Issue:** A `review.json` copied into another id's directory is served, and approved, under that path's id. The start's cross-check limits the damage.
**Fix:** Refuse `CONSOLE_REVIEW_INVALID` when `review["review_id"] != review_id`.

### CR89-IN-11: Two dead branches in the pages module

**File:** `src/hayes_verify/demo6_console_pages.py:317-319`, `:465-467`; `src/hayes_verify/demo6_console_server.py:287-290`
**Issue:**
- `render_target`'s field-problem branch cannot be reached from the server, because `read_review` already refuses any review that fails `check_request`.
- The server never passes `exit_code` to `render_refusal`, since the malformed-envelope path goes to the result page. Its `ENVELOPE_MALFORMED` branch is therefore only reachable from tests.

**Fix:** Remove both, or document them as defensive.

### CR89-IN-12: A POST with no Origin header is accepted

**File:** `src/hayes_verify/demo6_console_server.py:343-350`
**Issue:** `POST /reviews` with a valid cookie and no Origin gives 303 (run, P6). CSRF protection then rests on SameSite alone, and WR-01 shows that SameSite does not separate loopback ports.
**Fix:** Also require `Sec-Fetch-Site` to be `same-origin` or absent, or require Origin on POST. Modern browsers always send it on form POSTs.

### CR89-IN-13: The shard-6 `collected` pin does not match a collect-only run today

**File:** `tests/suite_shards.json:378`
**Issue:**
- The pin is 1895, but a collect-only run of the shard-6 file list gives **1915** (run, `89-review-collect.txt`).
- The phase's own delta reconciles exactly, at +86 = core 9 + workspace 21 (base 34 to 55, measured from the base blob) + boundary 5 + pages 21 + server 30.
- No other shard-6 test file changed in the phase, so the extra 20 is not attributable to Phase 89 source from this review. Tests parametrized over planning files are a likely cause.

**Fix:** Re-measure at the Phase 91 governed suite, together with CR88-IN-04.

---

_Reviewed: 2026-12-17T19:58:19Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
