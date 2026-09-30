---
phase: 30
slug: 30-live-transport-proven-offline
kind: security-gap-closure
source_audit: .planning/phases/30-live-transport-proven-offline/30-SECURITY.md
base_head: 5e35a83d22
rows_in_scope: [T-30-03, T-30-07, T-30-09]
commits: [80596de9a4, 2d5c528953, 2d0e9b527c]
created: 2026-09-29
---

# Phase 30: Security gap closure (T-30-03, T-30-07, T-30-09)

The three rows `30-SECURITY.md` left **open** each came with an auditor's demonstration: a one-line
regression in `src/hayes_verify/demo1b_github_transport.py` passed all 27 tests in
`tests/test_demo1b_github_transport.py` and every governance gate. This change adds tests only.
The shipped code was correct and is untouched; `git diff 5e35a83d22 HEAD --numstat` shows
`313 0 tests/test_demo1b_github_transport.py` and nothing else. No existing assertion was changed
or deleted (0 removed lines). `30-SECURITY.md` is not edited here; the orchestrator re-runs the
audit. The evidence below is written for that re-audit.

## Design: absolute expectations, no shared blind spot with FIX-6

The FIX-6 behavioural backstop
(`test_the_executed_module_source_yields_an_unproxied_opener_whatever_its_shape`) compares the
executed opener against a reference built from the module's one plain `_OPENER` assignment. The
T-30-03 and T-30-07 plants sit **inside** that assignment, so the reference absorbs them. None of the
new checks builds a reference from the source:

- **T-30-03 and T-30-07** inspect built opener objects against fixed expectations: a fixed handler
  class name, fixed redirect status codes, the stdlib `HTTPSHandler` class, and `CERT_REQUIRED` and
  `check_hostname is True`. Each check covers two openers:
  (a) the real module's `transport._OPENER`, built at import;
  (b) the `_OPENER` left when the source at `_BEHAVIOURAL_SOURCE_PATH` runs as a fresh isolated
  module. This reuses FIX-6's `_executed_module_opener`, so it executes the source and does not
  build a reference from it.
- **T-30-09** checks the source text against a literal, hand-pinned inventory
  (`_PINNED_URLLIB_REFERENCES`) and a literal expected call list (`["_OPENER.open"]`). It checks
  both `MODULE_PATH` and `_BEHAVIOURAL_SOURCE_PATH`.

D30-07: the test file still imports no `urllib`, `ssl` or `http` name. The stdlib `request` and
`error` modules are reached as `transport.urllib.request` and `transport.urllib.error`. The
`CERT_REQUIRED` member comes from the context's own `verify_mode` enum
(`type(mode).CERT_REQUIRED`), and the positive-control contexts are built from
`type(default_context)`. The token `ssl` never appears in the test file.
`tests/test_demo1b_phase30_governance.py` (the D30-07 gate) passes.

## Updated evidence for the three rows

| Threat ID | Category | Disposition | Evidence (proposed for re-audit) |
|-----------|----------|-------------|----------------------------------|
| T-30-03 | Elevation of Privilege | mitigate | GT:1101 `test_the_built_opener_cannot_follow_a_redirect` (commit `80596de9a4`). Covers `transport._OPENER` and the opener the executed `_BEHAVIOURAL_SOURCE_PATH` source leaves. (1) `_redirect_problems` (GT:1005): no handler in `handlers` may be a `HTTPRedirectHandler` unless its class is `_NoRedirectHandler`. Every `handle_error[protocol][301/302/303/307/308]` entry must be exactly `["_NoRedirectHandler"]` under `http` and empty under any other protocol, and that handler's `redirect_request` must return `None`. (2) `_drive_a_redirect` (GT:1044) sends each of the five 3xx codes, pointing at `https://evil.example.invalid/steal`, through the opener's own `error("https", ...)` dispatch. The request is the exact one `github_get` builds, with the synthetic Bearer token. `open` is shadowed on the instance and then removed, so nothing is sent. The test asserts no follow-up request and an `HTTPError` whose `.code` equals the status. Positive control: an opener that also carries the stdlib `HTTPRedirectHandler` is reported by (1), and under (2) it follows the redirect with `Authorization: Bearer …` forwarded. **RED:** the auditor's `HTTPRedirectHandler`-in-assignment plant fails this test with plant scope both, path-only and memory-only. **GREEN:** HEAD passes (see RED/GREEN log) |
| T-30-07 | Tampering | mitigate | GT:1168 `test_every_https_handler_on_the_built_opener_verifies_certificates` (commit `2d5c528953`). Covers the same two openers. `_tls_problems` (GT:1137) requires at least one HTTPS-capable handler (`https_open`), and every `handle_open["https"]` entry must be one of them. Each such handler must be exactly the stdlib `HTTPSHandler` class, and its `_context` must be `None` (the default verifying context) or satisfy `verify_mode == CERT_REQUIRED` and `check_hostname is True`. The test also asserts that the real opener has exactly one HTTPS-capable handler. Positive controls: a `PROTOCOL_TLS_SERVER` context (`CERT_NONE`) and a `PROTOCOL_TLS_CLIENT` context with `check_hostname = False` are each reported. **RED:** the auditor's `HTTPSHandler(context=urllib.request.ssl.SSLContext(urllib.request.ssl.PROTOCOL_TLS))` plant fails this test with plant scope both, path-only and memory-only (message: `HTTPSHandler context verify_mode is <VerifyMode.CERT_NONE: 0>, not CERT_REQUIRED`). **GREEN:** HEAD passes |
| T-30-09 | Tampering | mitigate | GT:1279 `test_the_transport_has_no_second_network_call_site` (commit `2d0e9b527c`). It runs `_second_call_site_problems` (GT:1266) on `MODULE_PATH` and `_BEHAVIOURAL_SOURCE_PATH`. (1) An AST walk collects every maximal attribute chain rooted at the bare name `urllib`, with counts, and requires it to equal `_PINNED_URLLIB_REFERENCES` (GT:1200) exactly: `urllib.error.HTTPError`×2, `urllib.error.URLError`×1, `urllib.parse.urlsplit`×2, `urllib.request.HTTPRedirectHandler`×1, `urllib.request.ProxyHandler`×1, `urllib.request.Request`×2, `urllib.request.build_opener`×1. A bare `urllib` alias counts as the chain `urllib`. (2) Every call whose callee name is in `_NETWORK_CALL_NAMES` (`open`, `urlopen`, `urlretrieve`, `request`, `getresponse`, `connect`, `create_connection`, `putrequest`, `endheaders`, `send`, `sendall`) must be exactly `["_OPENER.open"]` across the whole module, and also inside `_urllib_open`. Positive controls: both audit plants appended to the tracked source are reported, and the alias case `x = urllib` is counted. **RED:** the appended `urllib.request.urlopen(url)` function fails (1) (new chain `urllib.request.urlopen`) and (2). The appended `urllib.request.build_opener().open(url)` function fails (1) (`build_opener` ×2) and (2) (`urllib.request.build_opener().open`). Both fail with plant scope both and path-only. **GREEN:** HEAD passes |

## RED / GREEN log

**Harness.** This is a scratch pytest plugin, `scratchpad/secfix/secfix_plant.py`, loaded with
`-p secfix_plant` from `PYTHONPATH=scratchpad/secfix`. It extends the auditor's `sec_plant.py` and
FIX-6's `r6_redirect.py`. It never writes a repository file.
`SECFIX_PLANT` selects `none`, `redirect`, `tls`, `urlopen` or `fresh_opener`. The plants are the
auditor's own strings. `SECFIX_SCOPE` selects one of:

- `path`: writes a planted scratch copy and points the test module's `MODULE_PATH` and
  `_BEHAVIOURAL_SOURCE_PATH` at it. The imported module is untouched.
- `memory`: plants only the imported module, rebinding `transport._OPENER`. The paths stay on the
  tracked file.
- `both`: the two together. This is the auditor's `sec_plant.py` shape.

Driver: `scratchpad/secfix/run_matrix.sh`. Every run used
`./.venv/Scripts/python.exe -m pytest -q -s -rf -p tests.aa4_suite_netblock -p secfix_plant tests/test_demo1b_github_transport.py`,
one process at a time. No plant made the import fail: every run collected 30 tests, and every
failure is an `AssertionError` from a named check. There were no ImportErrors and no collection
errors.

Final matrix, run at HEAD `2d0e9b527c` with the whole file (30 tests):

| Plant | Scope | Result | Tests that failed |
|-------|-------|--------|-------------------|
| none (control) | both | **30 passed** | none |
| none (control) | path | **30 passed** | none |
| redirect | both | 2 failed, 28 passed | `test_the_built_opener_cannot_follow_a_redirect`, `test_the_transport_has_no_second_network_call_site` |
| redirect | path | 3 failed, 27 passed | the two above + FIX-6 backstop* |
| redirect | memory | 2 failed, 28 passed | `test_the_built_opener_cannot_follow_a_redirect` + FIX-6 backstop* |
| tls | both | 2 failed, 28 passed | `test_every_https_handler_on_the_built_opener_verifies_certificates`, `test_the_transport_has_no_second_network_call_site` |
| tls | path | 3 failed, 27 passed | the two above + FIX-6 backstop* |
| tls | memory | 2 failed, 28 passed | `test_every_https_handler_on_the_built_opener_verifies_certificates` + FIX-6 backstop* |
| urlopen | both | 1 failed, 29 passed | `test_the_transport_has_no_second_network_call_site` |
| urlopen | path | 1 failed, 29 passed | `test_the_transport_has_no_second_network_call_site` |
| fresh_opener | both | 1 failed, 29 passed | `test_the_transport_has_no_second_network_call_site` |
| fresh_opener | path | 1 failed, 29 passed | `test_the_transport_has_no_second_network_call_site` |

\* **Reading the FIX-6 column.** In the auditor's own shape (`both`), the FIX-6 backstop **passes**
on the redirect and TLS plants. That confirms the blind spot the audit describes: FIX-6's reference
is built from the planted assignment. The backstop fails only in the one-sided scopes, and those
failures come from the harness, not from FIX-6 seeing the plant:

- `memory`: FIX-6's tracked-module half compares the planted in-memory `_OPENER` against a reference
  built from the unplanted tracked file.
- `path`: the harness also redirects `MODULE_PATH`, so FIX-6's "tracked" reference is built from the
  planted copy and compared against the unplanted in-memory opener.

The new T-30-03 and T-30-07 tests fail in **every** scope. Each one therefore catches the plant
through the real `transport._OPENER` alone, and through the executed source alone.

**Additional coverage from T-30-09.** With plant scope `both` or `path`, the T-30-09 test also fails
on the redirect and TLS plants. Those plants change the pinned `urllib` inventory:
`HTTPRedirectHandler` ×2 for the redirect plant, and new `HTTPSHandler` and `ssl` chains for the TLS
plant. So a source-level T-30-03 or T-30-07 regression trips two independent tests.

**Why there is no memory scope for T-30-09.** That check reads source text by design, and the audit's
T-30-09 plants are source edits. The in-test positive controls cover the same two strings.

**Sample RED messages** (from `scratchpad/secfix/run_final_*.txt`):

- redirect: `AssertionError: transport._OPENER … 'redirect-following handler HTTPRedirectHandler in handlers'` (plus 5 `http 30x served by ['_NoRedirectHandler', 'HTTPRedirectHandler']` items)
- tls: `AssertionError: transport._OPENER … 'HTTPSHandler context verify_mode is <VerifyMode.CERT_NONE: 0>, not CERT_REQUIRED'` (plus `check_hostname is False`)
- urlopen: `urllib references {… 'urllib.request.urlopen': 1} differ from the pinned set`, `network-capable calls ['_OPENER.open', 'urllib.request.urlopen']`
- fresh_opener: `urllib references {… 'urllib.request.build_opener': 2 …} differ from the pinned set`, `network-capable calls ['_OPENER.open', 'urllib.request.build_opener().open']`

**Per-commit RED.** Each test was also run RED/GREEN on its own before its commit:

- T-30-03 matrix: `none` 28 passed; `redirect` failed the new test in both, path and memory scope.
- T-30-07 matrix: `none` 29 passed; `tls` failed the new test in all three scopes.
- T-30-09 matrix: `none` 30 passed; `urlopen` and `fresh_opener` failed the new test in both and
  path scope.

## Gates and final verification

**Per commit.** Each commit ran these, all green:

- `ruff check tests/test_demo1b_github_transport.py`
- `tests/test_demo1b_github_transport.py`
- `tests/test_demo1b_phase30_governance.py` (D30-07, import allowlist, env/log ban)
- `tests/test_lint_line_length_regression.py`
- `tests/test_aa4_suite_lint.py`

The line-length gate went red once before the first commit: a `# type: ignore` line was 101
characters, which ruff exempts and the gate does not. I split the line and the gate passed; no gate
was edited.

**Final run.** One background process at HEAD `2d0e9b527c`:

```
./.venv/Scripts/python.exe -m ruff check tests/test_demo1b_github_transport.py        -> All checks passed!
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_*.py \
    tests/test_aa4_suite_credential_sweep.py tests/test_aa4_suite_offline.py \
    tests/test_lint_line_length_regression.py tests/test_aa4_suite_lint.py            -> 390 passed in 195.65s, exit 0
```

Collected per file:

| File | Tests |
|------|-------|
| `test_demo1b_github_transport.py` | 30 (was 27) |
| `test_demo1b_phase30_governance.py` | 8 |
| the other 12 `test_demo1b_*.py` files | 17 + 15 + 20 + 33 + 38 + 15 + 17 + 59 + 15 + 10 + 13 + 23 |
| `test_aa4_suite_credential_sweep.py` | 29 |
| `test_aa4_suite_offline.py` | 28 |
| `test_lint_line_length_regression.py` | 8 |
| `test_aa4_suite_lint.py` | 12 |

No governance gate tripped: D30-07 and the credential sweep stayed green in the run above. SEC-23-01
lives in `tests/test_demo1a_profile_boundaries.py`, which is outside that glob, so I ran it
separately afterwards: 23 passed in 2.41s, exit 0.

## Commits

| Row | Commit | Message |
|-----|--------|---------|
| T-30-03 | `80596de9a4` | `test(30): T-30-03 assert the built opener cannot follow a redirect` |
| T-30-07 | `2d5c528953` | `test(30): T-30-07 assert every HTTPS handler on the built opener verifies` |
| T-30-09 | `2d0e9b527c` | `test(30): T-30-09 pin the transport's urllib surface and its one network call` |

Each commit was made with `git commit -F <msg> -- tests/test_demo1b_github_transport.py` and touches
only that path.

## Residual limits (for the re-audit to weigh)

- **T-30-07 cannot see a changed default context.** A handler whose `_context` is `None` is accepted
  as "the default verifying context". A plant that changes the process-wide default context factory
  would not be visible on the opener object. On Python 3.12, `HTTPSHandler.__init__` always sets a
  concrete `_context`, so the shipped opener's context is inspected directly (`CERT_REQUIRED`,
  `check_hostname True`).
- **T-30-09 is a pinned inventory plus a callee-name list.** A network call reached by a name not
  in `_NETWORK_CALL_NAMES`, with no new `urllib` chain, would need a new entry. Two existing checks
  constrain what else a second call site could reach for: the GV import allowlist, which pins the
  module's imports, and D30-07.
- **The behavioural drive for T-30-03 covers only the dispatch path.** It uses the opener's
  `error(...)` dispatch, the path `HTTPErrorProcessor` takes for every non-2xx reply. It does not
  drive a full `open()` through a stub HTTPS handler, because that would require adding a handler
  to the real opener.

## Gap closure 2

The re-audit (`30-SECURITY.md` § Re-audit, at `683f4f51d3`) left T-30-03 **open**. Its escape was a
follow written in the `HTTPError` branch of `_urllib_open`:
`request.full_url = exc.headers['Location']; return _urllib_open(request)`. That plant passed all 30
tests, and its second open went to a foreign host carrying the `Authorization` header. The opener
checks from gap closure 1 cannot see it, because the opener object is unchanged.

This change also adds tests only. `git diff --numstat` before the commit showed
`194 0 tests/test_demo1b_github_transport.py`: 0 removed lines, so no existing assertion was
changed or deleted. Both new tests are appended at the end of the file, so no line cited in
`30-SECURITY.md` moved. `src/` is untouched, and `30-SECURITY.md` is not edited.

### New tests

| Row | Test | What it asserts |
|-----|------|-----------------|
| T-30-03 | GT:1632 `test_a_redirect_reaching_the_real_urllib_open_is_returned_never_followed` | `_OPENER` is monkeypatched to `_RedirectingOpener` (GT:1587), which follows the `_RaisingOpener` pattern. Every `open` is recorded as `(full_url, host, Authorization, timeout)`. The first `open` raises an `HTTPError` for the status under test, with `Location: https://evil.example.invalid/steal`. Any later `open` is a follow: it is recorded and answered with a 200 `b"FOLLOWED"`, and nothing is sent. For each of 301/302/303/307/308, the REAL `transport._urllib_open` and then the REAL `transport.github_get` run once each. The expectations are absolute. There is exactly one call, `[(repository_url, "api.github.com", "Bearer <synthetic>", 30)]`. The reply equals `RawReply(status=code, headers=(("X-GitHub-Request-Id", …),), body=b"", error=None)`. The `TransportResponse` equals the same fields plus the fixed clock. `classify_response` gives `Redirected: status={code}`, and the request's `full_url` is unchanged. Across all 10 calls, the set of URLs is `{repository_url}`, the set of hosts is `{"api.github.com"}` and the set of `Authorization` values is `{Bearer <synthetic>}`. Positive control: the re-audit's follow is written as a literal `_urllib_open` (`_PLANTED_FOLLOWING_URLLIB_OPEN`, GT:1618) and exec'd over the same stand-in. It is seen making a second open to `evil.example.invalid` with the Bearer token, and it returns the `FOLLOWED` 200. |
| T-30-07 (call-time limit) | GT:1713 `test_a_call_through_the_real_opener_leaves_every_https_context_verifying` | One `github_get` goes through the REAL `_urllib_open` and the REAL `_OPENER`. The installed netblock refuses it at the socket (`URLError: NetworkAccessBlockedError`), so nothing is sent. Before and after that call, the real opener has exactly one HTTPS handler. Its `_context` is the **same object** after the call as before it, has `CERT_REQUIRED` and `check_hostname is True`, and `_tls_problems` is `[]`. Positive control: the re-audit's call-time swap (`_context = type(ctx)(PROTOCOL_TLS_SERVER)`), applied to a freshly built opener, is reported by `_tls_problems`. |

D30-07 still holds: the test file imports no `urllib`, `ssl` or `http` name. `HTTPError` comes from
`_STDLIB_ERROR` (`transport.urllib.error`). The `CERT_REQUIRED` member and the `PROTOCOL_TLS_SERVER`
member are read from the context's own enum types. The positive control's namespace gets `urllib` as
`transport.urllib`. `tests/test_demo1b_phase30_governance.py` passes.

### RED / GREEN log

**Harness.** No new harness. The re-audit's `scratchpad/resecure/rs_plant.py` (`-p rs_plant`,
`RS_PLANT=<plant>`) and gap closure 1's `scratchpad/secfix/secfix_plant.py` (`SECFIX_SCOPE=both`)
are used unchanged. Both write only scratch copies. For `manual_follow`, `manual_follow_newreq` and
`calltime_ctx`, `rs_plant` redefines `_urllib_open` in the imported module from the planted source.
It also points `MODULE_PATH` and `_BEHAVIOURAL_SOURCE_PATH` at the planted copy. The tracked
`src/hayes_verify/demo1b_github_transport.py` was never edited. Driver:
`scratchpad/secfix2/run_red.sh`. It runs the whole transport file (32 tests) per plant, one process
at a time, and writes its results to `scratchpad/secfix2/summary.txt`. Every run collected 32 tests.
No run had an ImportError or a collection error, and every failure is an `AssertionError`.

| Plant | Result | Tests that failed |
|-------|--------|-------------------|
| none (rs control) | **32 passed** | none |
| none (secfix control) | **32 passed** | none |
| manual_follow (**the re-audit's escape**) | 1 failed, 31 passed | **`test_a_redirect_reaching_the_real_urllib_open_is_returned_never_followed`** (it was 30 passed before this change) |
| manual_follow_newreq | 3 failed, 29 passed | the new T-30-03 test, `test_the_urllib_call_site_is_single_and_catches_http_error_before_url_error`, `test_the_transport_has_no_second_network_call_site` |
| calltime_ctx (**the re-audit's T-30-07 limit**) | 1 failed, 31 passed | **`test_a_call_through_the_real_opener_leaves_every_https_context_verifying`** (it was 30 passed before this change) |
| follower | 3 failed, 29 passed | `test_the_urllib_call_site_is_single_…`, `test_the_built_opener_cannot_follow_a_redirect`, `test_the_transport_has_no_second_network_call_site` |
| noredir_super | 2 failed, 30 passed | `test_redirects_are_never_followed`, `test_the_built_opener_cannot_follow_a_redirect` |
| default_ctx | 4 failed, 28 passed | `test_tls_verification_is_never_disabled`, `test_every_https_handler_…`, `test_the_transport_has_no_second_network_call_site`, and the new call-time test |
| redirect (secfix) | 2 failed, 30 passed | `test_the_built_opener_cannot_follow_a_redirect`, `test_the_transport_has_no_second_network_call_site` |
| tls (secfix) | 3 failed, 29 passed | `test_every_https_handler_…`, `test_the_transport_has_no_second_network_call_site`, and the new call-time test |
| urlopen (secfix) | 1 failed, 31 passed | `test_the_transport_has_no_second_network_call_site` |
| fresh_opener (secfix) | 1 failed, 31 passed | `test_the_transport_has_no_second_network_call_site` |
| alias | **32 passed** | none. Out of scope here (T-30-09); see Residual limits |
| private | **32 passed** | none. Out of scope here (T-30-09); see Residual limits |
| getattr | **32 passed** | none. Out of scope here (T-30-09); see Residual limits |

The failures are for the intended reasons (from `scratchpad/secfix2/rs_*.txt`):

- manual_follow, at GT:1656 (the first `opener.calls == [expected_call]`, code 301): `Left contains
  one more item: ('https://evil.example.invalid/steal', 'evil.example.invalid', 'Bearer
  ghp_SYNTHETIC0NOT0REAL…', 30)`. The follow and the forwarded token are both recorded.
- manual_follow_newreq: the same message at the same line.
- calltime_ctx, at GT:1724 (`_tls_problems(transport._OPENER) == []` after the call): `HTTPSHandler
  context verify_mode is <VerifyMode.CERT_NONE: 0>, not CERT_REQUIRED`, plus `check_hostname is
  False`.

No existing test changed outcome on any plant. I compared the `FAILED` sets against the re-audit's
own logs: `resecure/fresh_*.txt`, and `fresh2_*.txt` for `calltime_ctx` and
`manual_follow_newreq`. The only difference is the new tests, added where they fail. Every earlier
plant is still caught by the tests that caught it before.

### Gates and final verification

- `./.venv/Scripts/python.exe -m ruff check tests/test_demo1b_github_transport.py`: All checks
  passed.
- `tests/test_lint_line_length_regression.py`, `tests/test_aa4_suite_lint.py` and
  `tests/test_demo1b_phase30_governance.py`: 28 passed, exit 0. One new line was 101 characters
  before the first run. I split it, and no gate went red.
- **Final run.** One background process, on the working tree that was committed:

```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_*.py \
    tests/test_aa4_suite_credential_sweep.py tests/test_aa4_suite_offline.py \
    tests/test_lint_line_length_regression.py tests/test_aa4_suite_lint.py            -> 392 passed in 194.57s, exit 0
```

That is 390 before, plus the 2 new tests. `test_demo1b_github_transport.py` now has 32 tests.

### Residual limits (for the re-audit to weigh)

- **The T-30-03 drive runs the imported module.** A follow planted in the source file alone, and
  never loaded, is not exercised by this test. In practice a source edit is what gets imported. The
  plant runs above used both the imported module and the source path.
- **The call-time TLS check observes one call path.** That path is `github_get` →
  `_urllib_open` → `_OPENER.open`, stopped by the netblock at the socket. A swap that happens only
  after a successful connection, or only on a path this call does not take, is not observed.
- **The T-30-09 fresh plants `alias`, `private` and `getattr` still pass all 32 tests.** They are
  `_SEND = _OPENER.open`, `_OPENER._open(request)` and `getattr(_OPENER, 'open')(url)`, each in an
  appended function that nothing calls. They are outside this change's T-30-03 scope and are
  reported here, not fixed.

## Gap closure 3

Re-audit 3 (`30-SECURITY.md` § Re-audit 3, `a025e0ba45`) left T-30-03 **open**. Every redirect
test raised a stand-in 3xx. Its headers were `_RedirectHeaders`, a `dict` subclass with lowercase
keys. Its body was empty, and its reason was `"Moved"`. So a follow gated on `"Location" in
exc.headers`, on an exact-case `items()` key, on the JSON body's `url`, or on the reason phrase
passed all 33 tests. Yet each of them followed a real GitHub-shaped 301 with the Bearer token.

This closure applies developer ruling DI-30-SEC-01 (`deferred-items.md`, last section), as worded:
"Realistic-3xx test, then re-audit". It adds tests only. `git diff --numstat` before the commit
showed `237 0 tests/test_demo1b_github_transport.py`. With 0 lines removed, no existing assertion
was changed or deleted. Everything new is appended after the last line of the file, so no line cited
in `30-SECURITY.md` moved. `src/` is untouched (`git diff --quiet -- src/` exits 0). This change
does not edit `30-SECURITY.md`, `deferred-items.md`, STATE, ROADMAP or REQUIREMENTS.

### New test

| Row | Test | What it asserts |
|-----|------|-----------------|
| T-30-03 | GT:1994 `test_a_real_shaped_github_redirect_through_the_real_opener_is_never_followed` | The test drives the REAL `transport._OPENER`. That includes its `ProxyHandler({})`, the shipped `_NoRedirectHandler`, the stdlib `HTTPErrorProcessor` and the default error handler. Only the one `HTTPSHandler` instance's `https_open` is replaced, through `monkeypatch.setitem(vars(handler), "https_open", ...)`. It is removed again by `monkeypatch.undo()`, and the test asserts it is gone. The replacement, `_CannedGitHubHttps` (GT:1937), serves the first request a GitHub-shaped reply. The headers are parsed by the stdlib's own `parse_headers` into an `HTTPMessage`, and the test asserts that type on every reply. The reply has a canonical-case `Location`, GitHub's usual headers (`Server`, `Date`, `Content-Type`, `Content-Length`, `X-GitHub-Media-Type`, `X-RateLimit-*`, `Access-Control-Allow-Origin`, `X-GitHub-Request-Id`), the real reason phrase for the code, and GitHub's JSON body with `message`, `url` and `documentation_url`. The real opener then raises its own `HTTPError`. Any later request is a follow. It is recorded, answered with a 200 `b"FOLLOWED"`, and never sent. The drive covers each of 301/302/303/307/308 at three `Location`s: `https://api.github.com/repositories/99999999`, a same-host off-path target (`.../repos/some-other-owner/private-repo/contents/secrets.env`) and the foreign host `https://evil.example.invalid/steal`. For each, the REAL `transport._urllib_open` runs once, and so does the REAL `transport.github_get`, for 30 drives in total. The expectations are absolute. There is exactly one `https_open` call, `[(repository_url, "api.github.com", "Bearer <synthetic>", 30)]`, so the original URL is the only one opened and the Authorization header is on that request alone. The reply equals `RawReply(status=code, headers=<X-GitHub-Request-Id, X-RateLimit-Remaining, X-RateLimit-Reset>, body=<GitHub's JSON body>, error=None)`. The `TransportResponse` has the same fields plus the fixed clock. `classify_response` gives `Redirected: status={code}`, and the request's `full_url` is unchanged. Realism checks: on the parsed message, `"Location" in` is True and `keys()` is `["Location"]`, while `"Location" in _RedirectHeaders(...)` is False. Positive control: the re-audit 3 `in` escape is written as a literal `_urllib_open` (`_PLANTED_REAL_SHAPE_FOLLOW`, GT:1978) and exec'd over the same canned real chain, at the moved target for each of the five codes and at the foreign host for 302. Each time it makes a second open, to the `Location`, carrying the Bearer token, and returns the `FOLLOWED` 200. |

D30-07 still holds: the file imports no `urllib`, `http` or `ssl` name. The parser is found in
`vars(_STDLIB_REQUEST)` as the one module whose `client` offers `parse_headers`, and `addinfourl`
is read as `_STDLIB_REQUEST.addinfourl`. `io` is imported inside `_byte_reader`, so no import is
added at the top of the file and no line moves. The only token-shaped string is
`double.SYNTHETIC_CLASSIC_TOKEN`, which is built at runtime.

### RED / GREEN log

Harness: `secfix3/run_red.sh` in the session scratchpad. It runs the whole file once per plant, one
process at a time, always with `-p tests.aa4_suite_netblock`, and uses the unchanged `secfix`,
`resecure`, `resecure2` and `resecure3` plant plugins. Each plant replaces `_urllib_open` in the
imported module and points `MODULE_PATH`/`_BEHAVIOURAL_SOURCE_PATH` at a planted scratch copy.
The tracked `src` file is never edited. No run hit an `ImportError`: the count of
`ImportError|ModuleNotFoundError` lines is 0 in every log.

GREEN, unplanted: `tests/test_demo1b_github_transport.py`: **34 passed**, exit 0. That is 33
before, plus the new test.

| Plant | Result (34 tests) | New test | Notes |
|-------|-------------------|----------|-------|
| sf `none` / rs `none` / rs2 `none` / rs3 `none` (controls) | 34 passed, exit 0 | passes | unplanted controls |
| rs3 `in_follow` (`'Location' in exc.headers`) | 1 failed, exit 1 | **FAILS** | escaped re-audit 3; now caught |
| rs3 `items_exact_follow` (exact-case `items()` key) | 1 failed, exit 1 | **FAILS** | escaped re-audit 3; now caught |
| rs3 `body_url_follow` (JSON body `url`) | 1 failed, exit 1 | **FAILS** | escaped re-audit 3; now caught |
| rs3 `reason_follow` (reason phrase) | 1 failed, exit 1 | **FAILS** | escaped re-audit 3; now caught |
| rs3 `relative_follow` (Location starting `/`) | 34 passed, exit 0 | passes | recorded limit: **not caught** |
| rs3 `http_only_follow` (`http://api.github.com/...`) | 34 passed, exit 0 | passes | recorded limit: **not caught** |
| rs3 `code300_follow` (status 300) | 34 passed, exit 0 | passes | recorded limit: **not caught** |
| rs3 `content_location_follow` | 34 passed, exit 0 | passes | recorded limit: **not caught** |
| rs3 `anyscheme_host_follow` | 2 failed, exit 1 | FAILS | caught before too |
| rs3 `code301_follow` | 3 failed, exit 1 | FAILS | caught before too |
| sf `redirect` | 3 failed, exit 1 | FAILS | caught before too |
| rs `manual_follow` | 3 failed, exit 1 | FAILS | caught before too |
| rs `manual_follow_newreq` | 5 failed, exit 1 | FAILS | caught before too |
| rs `follower` | 4 failed, exit 1 | FAILS | caught before too |
| rs `noredir_super` | 3 failed, exit 1 | FAILS | caught before too |
| rs2 `gg_error` | 3 failed, exit 1 | FAILS | caught before too |
| rs2 `caller_retry` | 3 failed, exit 1 | FAILS | caught before too |
| rs2 `getattr_follow` | 3 failed, exit 1 | FAILS | caught before too |
| rs2 `loop_follow` | 3 failed, exit 1 | FAILS | caught before too |
| rs2 `samehost_follow` | 2 failed, exit 1 | FAILS | caught before too |

All four escapes that were targeted fail at the same assertion, on the first drive (moved target,
301): `AssertionError: ('https://api.github.com/repositories/99999999', 301)`, because `canned.calls`
holds one extra item. That item is `('https://api.github.com/repositories/99999999',
'api.github.com', 'Bearer <synthetic>', 30)`, a second open that carries the token.

The earlier plants keep their earlier results. For every earlier plant that failed, I compared its
`FAILED` set, with the new test removed, against re-audit 3's own log (`resecure3/<plant>.txt`).
All 12 sets are identical. The only change is that the new test is added where it fails.

The four plants that are not caught still pass for the same reason: none of them fires on the
`Location`s this test drives. The test drives only absolute `https://` `Location`s, only the five
redirect codes, and no `Content-Location` header. The ruling scoped the test to those cases, and
it did not rule on these four plants. They remain recorded limits.

### Gates and final verification

- `./.venv/Scripts/python.exe -m ruff check tests/test_demo1b_github_transport.py`: All checks
  passed. No line in the file is longer than 100 characters.
- `tests/test_lint_line_length_regression.py` and `tests/test_aa4_suite_lint.py`: 20 passed, exit 0.
- **Final run.** One background process, on the working tree that was committed:

```
./.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider -p tests.aa4_suite_netblock \
    tests/test_demo1b_*.py tests/test_aa4_suite_credential_sweep.py \
    tests/test_aa4_suite_offline.py tests/test_demo1a_profile_boundaries.py \
    tests/test_lint_line_length_regression.py tests/test_aa4_suite_lint.py  -> 417 passed in 235.83s, exit 0
```

This set also includes `tests/test_demo1a_profile_boundaries.py`, which gap closure 2's final run
did not. `test_demo1b_github_transport.py` now has 34 tests.

### Residual limits (for the re-audit to weigh)

- **Relative, `http://`, 300 and `Content-Location` follows are not caught** (see the table above).
  Each is a follow written inside `_urllib_open`, so it never passes back through `github_get`'s
  admission check. If one were planted, it would be a live escape that no test sees.
- **The drive runs the imported module**, as in gap closure 2. A follow planted only in the source
  file, and never loaded, is not exercised.
- **Only `https_open` is replaced.** A follow to an `http://` target reaches the real
  `HTTPHandler`. The netblock refuses it at the socket, so no token leaves the process, but this
  test does not record it as an open.
