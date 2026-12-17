---
phase: 89-server-preparation-screens
reviewed: 2026-12-17T21:52:55Z
depth: deep
files_reviewed: 6
files_reviewed_list:
  - src/hayes_verify/demo6_console_server.py
  - src/hayes_verify/demo6_console_pages.py
  - tests/test_demo6_console_server.py
  - tests/test_demo6_console_pages.py
  - tests/test_demo6_console_core.py
  - tests/suite_shards.json
findings:
  critical: 0
  warning: 2
  info: 5
  total: 7
status: issues_found
---

# Phase 89: Gap-Closure Re-Review (plan 89-06)

**Reviewed:** 2026-12-17T21:52:55Z
**Depth:** deep
**Files Reviewed:** 6
**Status:** issues_found

## Summary

Scope: `git diff d6a6aeec84..303131ee28 -- src tests`, read together with the unchanged code it calls:
`run_service_request` patterns, `demo6_console.approve_review` / `pinned_package_kind`,
`demo3_fixture_run.document_kind_of`, `_refuse` / `STATUS_OF`, and the 89-06 threat rows T-89-81..83.

All six CR89 Warnings close as ruled in R89-C1. No Critical was found. Two new Warnings remain:
- The T-89-81 accept rationale overstates what the Origin check protects (WR-01).
- Two plausible mutants of the new Cookie parser survive the new tests (WR-02).

Evidence (all under `C:/temp/v80-p89/`, venv interpreter, no socket bound, no source or test edited):
- `89-rereview-pytest.txt`: server, pages and core test files, **84 passed**, exit 0. The process check printed 0 first.
- `89-rereview-probe.py` / `89-rereview-probe-out.txt`: probes R0-R5. R5 holds the in-memory mutants. They were judged by calling the new test functions directly, not through pytest.
- `89-rereview-noorigin.txt`: a POST without an Origin header but with the cookie.

## Closure of CR89-WR-01..06 (R89-C1)

| Finding | Verdict | Evidence at HEAD |
|---|---|---|
| WR-01 cookie not port-isolated | **Closed (overwrite); residual accepted as T-89-81** | R0: `cookie_name(8080)` = `hv_console_token_8080`. R2: the legacy name `hv_console_token=<token>` gets 403. `test_two_consoles_on_different_ports_keep_separate_cookies` passes. The R5 mutants "portless" and "const 8080" are both killed. See WR-01 below for the rationale of the accept row. |
| WR-02 SimpleCookie drops the token | **Closed** | R1: the three original headers (JSON, space, `path=/` before the pair) now return the token. R2: through the handler, `other={"a": 1}; <pair>` gives **200** (it was 403). |
| WR-03 non-ASCII approver refused | **Closed** | R3: `approver=Jos%C3%A9` gives **303** and stores `José`. `%ED%A0%80` (a surrogate, invalid UTF-8) gives 400 `CONSOLE_FORM_INVALID`. R3b: a Cyrillic target, fullwidth commit digits and `corpus=é` each give 422, because every pattern uses ASCII character classes. |
| WR-04 unreadable kind shown as a claim | **Closed** | R4: with the pinned copy corrupted, Target gives **500** with `CONSOLE_STAGE_ERROR`, and the body has no kind sentence. Another named kind now renders as "of another kind: `<code>`…" (R5 mutant other→none is killed). |
| WR-05 header test misses the 89-05 routes | **Closed by route key** | `test_every_route_response_carries_the_security_headers` asserts `set(CASE_KEYS) == set(server.ROUTES)` and drives each key at least once: 200/303/400/404/409/422/500. Not every status is driven (IN-04). |
| WR-06 two guard mutants survive | **Closed** | `89-06-mutant-type_leg.txt` and `89-06-mutant-kind_guard.txt` each give 1 failed. Each new test also carries an in-memory disarm leg. I did not re-run the reviewer's `89-review-mutants.py` (that would be another pytest pass over the six files). Coverage is by the executor's runs plus the disarm legs. |

The shard-6 pin moved by +9, which equals the 9 new test functions (server 7, core 2). The 1915-versus-pin discrepancy from CR89-IN-13 is carried and was not re-measured.

## Narrative Findings (AI reviewer)

## Warnings

### CR89G-WR-01: The T-89-81 accept rationale claims an Origin check stops cross-port POSTs, but a co-hosted service that receives the cookie gets full console authority

**File:** `.planning/phases/89-server-preparation-screens/89-06-PLAN.md:512` (T-89-81); `src/hayes_verify/demo6_console_server.py:403` (`_origin_allowed` is checked only when Origin is present)

**Issue:** T-89-81 accepts that the browser sends the token cookie to every 127.0.0.1 port. Its rationale says "cross-port POSTs are still stopped by the Origin check". That holds only for requests a browser makes. A loopback service that receives the cookie, which is the threat this row accepts, can replay it directly:
- It sends the right `Host`, the cookie, and no Origin.
- The handler accepts a POST with no Origin (CR89-IN-12, carried).

So the disclosure accepted here is the authority to create, approve and start reviews, not only the disclosure of a secret. The same service can also plant `hv_console_token_<port>=junk`:
- With `Path=/`, it overwrites the console's cookie.
- With `Path=/reviews`, it forces a duplicate pair, which the new parser refuses. Every review route then gives 403.

T-89-82 covers only a *second console* overwriting the cookie. Under CLAUDE.md, an accept row is valid only with a truthful rationale. This one names an enforcing check (`test_a_post_from_a_foreign_origin_is_refused`) that does not enforce what the row says.

**Reproduction (ran):** `89-rereview-noorigin.txt`. Two requests were built with `request_bytes`, carrying the cookie and no Origin header:
- `POST /reviews` gave **303**.
- `POST /reviews/<id>/approve` gave **303**.

The parser half was also run. R1 `dup junk-first` (`<name>=junk; <name>=<token>`) returns `None`, so the request gets 403.

**Fix:** Rewrite T-89-81 so it accepts what is actually exposed: any loopback service the reviewer's browser visits receives a credential with full console authority, and can deny service by planting the cookie. Alternatively, narrow the exposure. Require `Origin` (or `Sec-Fetch-Site: same-origin`) on every POST, which closes IN-12 for browser-mediated requests. Then restate in the row that non-browser replay is accepted. Either choice needs a ruling or an agent pick to be recorded; the current text cannot stand.

### CR89G-WR-02: Two plausible mutants of the hand-written Cookie parser survive the new tests

**File:** `src/hayes_verify/demo6_console_server.py:154-173`; `tests/test_demo6_console_server.py` (`test_exactly_one_exact_name_cookie_pair_counts`)

**Issue:** Two contract points in the docstring have no load-bearing test:
1. **"Exactly one Cookie header."** The only multi-header case is `(pair, pair)`. A mutant that joins all Cookie headers with `"; "` and then parses gets a duplicate pair, which the duplicate rule refuses, so the test still passes. The `len(values) != 1` leg is masked and never tested on its own.
2. **"Name equals `name` exactly."** No case-variant name is tested. A mutant comparing `k.lower() == name.lower()` passes every test. Under that mutant, a planted `HV_CONSOLE_TOKEN_8080=junk` would become a duplicate and lock the reviewer out, or would be read alone as the token.

**Reproduction (ran):** `89-rereview-probe-out.txt` R5. The mutants were applied in memory and the four new cookie tests were called directly:
- `cookie_token casefold` **SURVIVES**
- `cookie_token multi_header_join` **SURVIVES**
- `cookie_token strip_all_ws` survives, but it is near-equivalent.
- `last_wins` is killed (control).

**Fix:** Add `(pair, "theme=dark")` (two headers, one console pair) to the refused tuple in `test_exactly_one_exact_name_cookie_pair_counts`. Also add `(COOKIE_PAIR_NAME.upper() + "=" + TOKEN,)` as refused, and `(COOKIE_PAIR_NAME.upper() + "=junk; " + pair,)` as accepted (200).

## Info

### CR89G-IN-01: The `value == ""` refusal in `cookie_token` is an equivalent mutant

**File:** `src/hayes_verify/demo6_console_server.py:171`
**Issue:** R5 `no_empty_check` survives because `token_matches("", token)` is already False (R1). The branch is defensive only.
**Fix:** Keep it, and note in the docstring that it is defence in depth. Alternatively, assert `server.cookie_token([N + "="], N) is None` at unit level.

### CR89G-IN-02: Strict UTF-8 forms now admit invisible and bidi-control approver names

**File:** `src/hayes_verify/demo6_console_server.py:344-349`; `src/hayes_verify/demo6_console.py:525`
**Issue:** R3 (ran):
- `approver=%E2%80%8B` (zero-width space) gives 303 and stores `'\u200b'`.
- `%E2%80%AE%41` (RLO + "A") gives 303.
- `%01` gives 303. That case predates 89-06.

The `\S` blank check counts format characters as non-blank. The name is escaped on display, so this is not XSS. It does allow an invisible or visually reordered approver of record.
**Fix:** Refuse `unicodedata.category(c)` in `Cc`/`Cf` in the approver check, or record this as an agent pick.

### CR89G-IN-03: A quoted cookie value is refused

**File:** `src/hayes_verify/demo6_console_server.py:166`
**Issue:** R1 `quoted`: `<name>="<token>"` yields the value with its quotes, which then fails to match. RFC 6265 allows a DQUOTE-wrapped cookie-value. The console sets an unquoted `token_urlsafe` value, so browsers will not quote it, and the result fails closed.
**Fix:** None needed. Optionally document it.

### CR89G-IN-04: The header test covers every route key but not every response kind

**File:** `tests/test_demo6_console_server.py` (`test_every_route_response_carries_the_security_headers`)
**Issue:** The test does not drive:
- start 500 (`_StubMain` failure),
- the result page for a malformed envelope,
- a 400 form refusal on approve.

The test name says "every route response". The claim holds by route key, and the single choke point makes a regression unlikely.
**Fix:** Add the start-500 case with a failing stub, or rename the claim to "every route".

### CR89G-IN-05: The Target landing page now gives 500 when the pinned copy is unreadable, while the other screens stay 200

**File:** `src/hayes_verify/demo6_console_server.py:509-513`
**Issue:** R4 (ran): after corruption, `GET /reviews/<id>` gives 500, while plan, authorize and result each give 200. `POST /reviews` redirects to Target, so a new review lands on a refusal page with no link onward. This fails closed and matches the WR-04 fix as ruled. It is noted for UX only.
**Fix:** None required. Optionally render a refusal page that links to the plan screen.

---

_Reviewed: 2026-12-17T21:52:55Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
