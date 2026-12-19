---
phase: 92-address-tech-debt-v8-0-carried-findings
reviewed: 2026-12-19T17:10:54Z
depth: standard
files_reviewed: 14
files_reviewed_list:
  - src/hayes_verify/demo6_console.py
  - src/hayes_verify/demo6_console_pages.py
  - src/hayes_verify/demo6_console_records.py
  - src/hayes_verify/demo6_console_server.py
  - src/hayes_verify/demo6_console_views.py
  - tests/test_demo5_read_model.py
  - tests/test_demo6_console_boundary.py
  - tests/test_demo6_console_core.py
  - tests/test_demo6_console_inspection.py
  - tests/test_demo6_console_records.py
  - tests/test_demo6_console_server.py
  - tests/test_demo6_console_views.py
  - tests/test_ems_v2_output_regen.py
  - tests/test_run_service_crash_matrix.py
findings:
  critical: 0
  warning: 2
  info: 5
  total: 7
status: issues_found
---

# Phase 92: Code Review Report (D92-03 single round, AUD80-3)

**Reviewed:** 2026-12-19T17:10:54Z
**Depth:** standard
**Files Reviewed:** 14
**Status:** issues_found

## Summary

Scope: the 91-08 hunk `15f80457d7` in `src/hayes_verify/demo6_console_server.py`
(`post_origin_allowed`, `NULL_ORIGIN`), which had never been reviewed, plus every src and test
change in `dfb6edff31..52a40f8c9e` (92-01 to 92-05). I read the changed hunks and the code they
depend on, and checked two claims by running scratch scripts under `C:/temp/v80-p92/` (no
repository file written, no pytest run).

**The 91-08 null-Origin relaxation (`demo6_console_server.py:249-253`): no defect found.**
- Exactly one `Origin: null` counts as no Origin. The test is the list equality
  `origins == [NULL_ORIGIN]`, so `[null, null]`, `[null, http://host]` and any other two-header
  list still go to `_origin_matches`, which refuses them on `len(origins) != 1`.
  `test_a_null_origin_without_one_same_origin_fetch_site_is_refused` covers `(null, null)` and
  `(null, null, same-origin)`. A case or whitespace variant (`Null`, `null `) is not equal to
  `[NULL_ORIGIN]`, so it goes to `_origin_matches` and is refused: it fails closed.
- `Sec-Fetch-Site` stays a single-value rule: `values == ["same-origin"]`. Two headers, a
  comma-joined value, `same-site`, `cross-site` and `none` are all refused.
- `Referrer-Policy: no-referrer` is unchanged in `SECURITY_HEADERS` (line 109).
- Cross-site form: a page that can make the browser send `Origin: null` (a sandboxed iframe, a
  `data:` document, a cross-origin redirect, or its own no-referrer policy) is an opaque or foreign
  initiator. The browser sets `Sec-Fetch-Site` to `cross-site` (or `same-site` for another
  127.0.0.1 port), and a page cannot forge that header, so `_fetch_site_same_origin` refuses.
  Separately, the cookie is `SameSite=Strict` (line 138), so a cross-site POST has no token and
  is refused 403 before the origin check. I found no way to get a POST admitted through the
  relaxation.

**Phase 92 changes.** The Cs refusal (92-02), the run-id filter in `_held_result_path`, the entry
reach allowlist and its load-bearing test (92-01), the case-insensitive needles and the seven
exemption pairs (92-04), the positional-argument check (which is not vacuous: the call counts
are asserted first), the CAP_BYTES note and the comment-only edits (92-05) are correct as far as
I traced them. I checked the comment claims in 92-05 (CR91-IN-03 `_run_line`, CR90-IN-02
`render_refusal`, CR89-IN-11, and the test names they cite) against the code, and they hold. The
R92-S4 exit-0-after-Ctrl-C behaviour is ruled and is not a finding. On Windows, removing
SO_REUSEADDR does not let a second socket bind the console port: a second socket that sets
SO_REUSEADDR gets WinError 10013, and a plain bind gets 10048.

There are two warnings. The new non-daemon `_ConsoleServer` lets one idle connection block Ctrl-C
shutdown with no time limit (reproduced). `post_69_tree` cannot admit a second ruled edit of the
same path, although its comment says to add one row per ruled commit (reproduced in memory).

## Warnings

### CR92-WR-01: With `daemon_threads = False` and no handler timeout, one idle connection blocks Ctrl-C shutdown indefinitely

**File:** `src/hayes_verify/demo6_console_server.py:1005-1015` (`_ConsoleServer`), `1041-1044`
(`main`), `491-514` (`_read_form`)
**Issue:** After a Ctrl-C, `main` calls `httpd.server_close()` in `finally`. With
`daemon_threads = False` and `block_on_close = True`, `ThreadingMixIn.server_close` joins every
request thread. `ConsoleHandler` sets no `timeout`, so a request thread whose client has
connected but not finished sending blocks on `rfile.readline()` (or on `rfile.read(size)` in
`_read_form` after a short body) for as long as the client keeps the socket open. Any local
process can hold such a socket, and so can a browser's speculative preconnect. While it does,
the Ctrl-C prints "console stopped" and the process does not exit. Before 92-05, daemon threads
let the process exit at once. The docstring says the change makes `server_close` "join an
in-flight request thread", which is true, but no wait is bounded.
**Reproduction:** `C:/temp/v80-p92/idle_join.py` builds `server._ConsoleServer` with a trivial
handler, opens one TCP connection that sends no bytes, then calls `shutdown()` and
`server_close()`. The output is `server_close still blocked after 5s: True`, and
`blocked: False` only after the client socket is closed. With `timeout = 1` on the handler class
(`C:/temp/v80-p92/idle_join_timeout.py`), the join returns ("Request timed out", then
`blocked after 5s: False`).
**Fix:** Bound each request's socket wait. A start's long in-thread work does no socket I/O, so
the timeout does not cut it short:
```python
class ConsoleHandler(BaseHTTPRequestHandler):
    # CR92-WR-01: StreamRequestHandler.setup applies this to the request socket, so an idle or
    # stalled client cannot hold server_close's join open forever.
    timeout = 30
```
Add a test that opens an idle socket on a `_ConsoleServer` bound to port 0 and asserts that
`server_close` returns within the timeout plus a margin. The `test_the_console_server_class_*`
tests pin only the class attributes, not shutdown behaviour.

### CR92-WR-02: `post_69_tree` cannot admit a second ruled edit of the same path, contrary to "one row per ruled commit"

**File:** `tests/test_ems_v2_output_regen.py:191-196` (comment), `1501-1532` (`post_69_tree`)
**Issue:** The `POST_69_CHAIN` comment says there is "one row per ruled commit", which invites
adding a row for the next ruled crash-matrix edit. But each row is tested against the original
`tree[path]`, never against the running `read[path]`, and the rows are not chained. Take two
ruled edits c1 (Phase 69 bytes to r1) and c2 (r1 to r2). Row c1 never matches (the tree holds
r2), and row c2 rewrites the path to r1, not to the Phase 69 bytes. The result has no row
problem, and the output comparison then names the path as drift. A legitimate second admission
fails whatever order the rows are in, and the problem list points at the bytes, not at the chain.
**Reproduction:** `C:/temp/v80-p92/chain2.py` imports the module and stubs `_blob`, `_git`,
`_is_ruling_heading` and `row_binding_problems` in memory. With
`blobs = {c1: r1, c1~1: p69, c2: r2, c2~1: r1}`, `tree = {P: r2}` and either row order, it prints
`({'P': b'r1'}, [])` both times. The expected result is `{'P': b'p69'}`.
**Fix:** Walk the rows newest first and compare against the running value:
```python
for path, commit, ruling in reversed(rows):
    ...
    if read[path] == _blob(commit, path):
        read[path] = _blob(f"{commit}~1", path)
```
Alternatively, change the comment to say the chain holds at most one row per path, and assert
that in `test_the_post_69_chain_admits_exactly_the_r92_02_edit`. Either way, add a two-row case
to `test_the_post_69_chain_is_load_bearing`.

## Info

### CR92-IN-01: The server-side held-result "mutants" never run the test they are said to guard

**File:** `tests/test_demo6_console_server.py:733-777` (`test_a_held_result_for_another_run_id_is_not_shown`)
**Issue:** The mutant block calls each inline mutant directly
(`assert mutant(state, unheld) is None`) inside `pytest.raises`. It shows only that the mutant
function returns something other than None. It never puts the mutant in place of
`server._held_result_path`, so it would still pass if the real assertions above it were
deleted. The inspection-side `test_the_held_result_run_filter_is_load_bearing` does substitute
the mutant, so the behaviour is guarded there.
**Fix:** `monkeypatch.setattr(server, "_held_result_path", mutant)` and re-run the four real
assertions under `pytest.raises(AssertionError)`, or drop the block and cite the inspection test.

### CR92-IN-02: The RCKEY-02 deletion sweep pins (kind, key), not the escaping class, though its comment says KeyError

**File:** `tests/test_demo5_read_model.py:2098-2101`, `2230-2243` (`_rckey02_sweep_raw`)
**Issue:** The comment says "135 raw KeyError", but the sweep counts any exception class outside
`_RCKEY02_CODED`. If a partial fix turned one of the sites into a `TypeError` or
`AttributeError`, the set and the count would both stay the same, so the sweep would still pass.
Only the first instance of each `RCKEY02_CARRIED` row pins its class and key.
**Fix:** Record `(kind, key, type(error).__name__)` in the sweep, or say in the comment that the
count is "raw, any uncoded class".

### CR92-IN-03: The truncation-note load-bearing test prints its RED line by hand

**File:** `tests/test_demo6_console_views.py:392-407`
**Issue:** Every other Phase 92 load-bearing test reports through `_red(capsys, label)`. This one
uses `capsys.disabled()` and `print`, so any tooling that collects `_red` labels misses
`truncation_note_literal`.
**Fix:** Use the module's `_red` helper (import it as the other view tests do) with the same label.

### CR92-IN-04: Implicit string concatenation in the `RULING_FILES` entry

**File:** `tests/test_ems_v2_output_regen.py:208-210`
**Issue:** `".planning/phases/92-address-tech-debt-v8-0-carried-findings" "/92-RULINGS.md"` is
two adjacent literals. It is correct, but it is the pattern a dropped comma silently produces
(ruff ISC001 territory), and no other entry is written this way.
**Fix:** Write one literal, wrapped in parentheses as the 65.1 entry is.

### CR92-IN-05: A browser that sends no `Sec-Fetch-Site` cannot POST under the null-Origin rule

**File:** `src/hayes_verify/demo6_console_server.py:249-253`
**Issue:** Under `Referrer-Policy: no-referrer`, a same-origin form POST carries `Origin: null`,
and the relaxation then needs `Sec-Fetch-Site: same-origin`. A browser without Fetch Metadata
(for example Safari before 16.4) sends `Origin: null` and no `Sec-Fetch-Site`, so its legitimate
POSTs are refused with CONSOLE_ORIGIN_REFUSED. This fails closed and is not a security defect,
but neither the module docstring nor the refusal page explains it.
**Fix:** Add one line to the module docstring's pick 5 saying that a browser without
Sec-Fetch-Site cannot POST. As an alternative, a `<meta name="referrer" content="same-origin">`
on the console's own pages would let browsers send the real Origin, but that is a policy change
for a ruling, not for this review.

---

_Reviewed: 2026-12-19T17:10:54Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
