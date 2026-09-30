---
phase: 30
slug: 30-live-transport-proven-offline
status: verified
threats_open: 0
asvs_level: default
created: 2026-09-29
re_audited: 2026-09-29 at HEAD a1b3de47e2
re_audited_2: 2026-09-29 at HEAD 4eec0016c4
re_audited_3: 2026-09-30 at HEAD 81bc41c22c
re_audited_4: 2026-09-30 at HEAD c87bc068a8
---

# Phase 30 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.
>
> Verified against the LAST `<threat_model>` block in each of 30-01-PLAN.md..30-08-PLAN.md at HEAD
> `8b135bcf20`, the code-review cycle (30-REVIEW.md..30-REVIEW-5.md, 30-REVIEW-FIX.md..30-REVIEW-FIX-6.md),
> deferred-items.md (DI-30-R2-01, DI-30-SUITE-01, DI-30-R4-01) and 30-VERIFICATION.md (status `passed`).
> Implementation files were read only. Nothing under `src/`, `schemas/`, `tests/` or the phase's other
> planning docs was modified by this audit; porcelain was `265` before and after every step. No network,
> no live run, no real token: the DEMO-1B single-use authorization is unconsumed.
>
> **Re-audit, HEAD `a1b3de47e2`.** After the test-only gap closure (`80596de9a4`, `2d5c528953`, `2d0e9b527c`;
> report `30-SECURITY-FIX.md`) the three open rows were re-verified. **T-30-07 and T-30-09 are now closed.
> T-30-03 stays open**: its new test enforces the opener half of the row, but a fresh plant (a hand-written
> redirect follow inside `_urllib_open`) passes every test and forwards the Bearer token to a foreign host.
> See § Re-audit (HEAD `a1b3de47e2`). The 77 rows closed at `5e35a83d22` are unaffected. Only this file was
> modified; porcelain was `265` before and `266` after, the one addition being this file.
>
> **Re-audit 2, HEAD `4eec0016c4`.** After the second test-only closure (`4eec0016c4`; report
> `30-SECURITY-FIX.md` § Gap closure 2), T-30-03 was re-verified. **T-30-03 stays open.** The new GT:1632
> kills the re-audit's escape and five other follow forms. A further fresh plant is not killed: a follow
> restricted to `Location`s under `API_BASE_URL`. It passes all 32 GT tests and every GV gate helper. Offline,
> it sends the Bearer request to a path `_require_admitted` refuses, `TRANSPORT_PATH_REFUSED`, and returns
> that path's 200 as the answer. GT:1632 drives only a foreign-host `Location`. GT:1713 closes the T-30-07
> call-time limit. T-30-09 stays closed; no reachable indirection plant survived. See § Re-audit 2. Only this
> file was modified. Porcelain was `265` before and after the probes; the one change is this file's edit.
>
> **Re-audit 3, HEAD `81bc41c22c`.** After the third test-only closure (`81bc41c22c`), T-30-03 was
> re-verified. **T-30-03 stays open.** The new GT:1804 kills the same-host follow and every earlier
> T-30-03 plant still fails. A further fresh plant is not killed, and this time the escape is in the
> test double, not in the choice of `Location`. The guard `"Location" in exc.headers` never fires on
> the stand-in's headers. Those are a `dict` subclass (`_RedirectHeaders`, GT:1560) that lowercases only
> `__getitem__` and `get`. On a real `http.client.HTTPMessage` the same guard does fire. So the
> commonest guarded follow, `if exc.code in (301, …) and "Location" in exc.headers: …`, passes all 33 GT
> tests and every GV gate helper. Driven through the real stdlib opener chain with the shipped
> `_NoRedirectHandler` and a GitHub-shaped 301 (sockets blocked), it follows to a path that
> `_require_admitted` refuses. The Bearer token goes with it, and the answer comes back as a silent 200.
> See § Re-audit 3. Only this file was modified. Porcelain was `265` before and after the probes.
>
> **Re-audit 4, HEAD `c87bc068a8`.** This is the re-audit that DI-30-SEC-01 ("Realistic-3xx test, then
> re-audit (Recommended)") calls for. It follows the test-only commit `c87bc068a8`. **T-30-03 is closed.**
> The new GT:1994 drives the real `_OPENER` and the stdlib error chain. Only `https_open` is canned, and it
> returns GitHub-shaped 3xx replies. GT:1994 kills the re-audit 3 escapes (`in_follow`, `body_url_follow`,
> `items_exact_follow`, `reason_follow`). It also kills 11 of 14 fresh follow forms, and a 12th is killed by
> GT:1632/GT:1804. Every earlier plant still fails.
>
> **Four fresh plants still pass all 34 tests. They are reported as escapes, not hidden:**
>
> - Two fire on every real 3xx through the real stdlib. They gate on `exc.fp` being an
>   `http.client.HTTPResponse` (a type check, or a `hasattr`-guarded `exc.fp.getheader`). The canned
>   `https_open` returns an `addinfourl` instead.
> - Two gate on header values the canned block does not reproduce: `Server == "GitHub.com"` and
>   `X-GitHub-Api-Version-Selected`.
>
> All four are recorded as limits under the standard every pass has applied ("a plausible regression …
> written the ordinary way"), not as the reason for a verdict. DI-30-SEC-01 routes any escape to the
> developer, so they are named here for that decision. See § Re-audit 4. `threats_open: 0` and
> `status: verified`. Only this file was modified: porcelain was `265` before the edit, and this file's edit
> is the one change.

---

## Parse confirmation

Each plan carries exactly one literal `<threat_model>` tag; the block was parsed from the last occurrence
(`rfind`) to its closing tag, and rows were counted by the `| T-30-` row prefix.

| Plan | Rows | IDs | mitigate | accept |
|------|------|-----|----------|--------|
| 30-01 | 16 | T-30-01..T-30-16 | 13 | 3 (T-30-14, -15, -16) |
| 30-02 | 9 | T-30-17..T-30-25 | 8 | 1 (T-30-24) |
| 30-03 | 9 | T-30-26..T-30-34 | 8 | 1 (T-30-33) |
| 30-04 | 11 | T-30-35..T-30-45 | 10 | 1 (T-30-44) |
| 30-05 | 9 | T-30-46..T-30-54 | 8 | 1 (T-30-53) |
| 30-06 | 8 | T-30-55..T-30-62 | 8 | 0 |
| 30-07 | 12 | T-30-63..T-30-74 | 11 | 1 (T-30-73) |
| 30-08 | 6 | T-30-75..T-30-80 | 5 | 1 (T-30-80) |
| **Total** | **80** | T-30-01..T-30-80, contiguous | **71** | **9** |

No `transfer` rows. Every `test_file::function` a row names (110 references, 92 distinct pairs) was resolved by
`ast` against the file at HEAD, outside the threat block: **all exist**. Evidence was never taken from the
threat block itself.

---

## Method

- **Existence.** Every named test located by `ast` (file and line below).
- **Enforcement.** Every named test was read, not just grepped, and checked against the row's claim.
- **Runs.** One pytest process at a time (venv-process count `0` before each), `-p tests.aa4_suite_netblock`,
  no `--basetemp`, output redirected to the scratchpad:
  `tests/test_demo1b_github_transport.py tests/test_demo1b_live_repository_evidence_provider.py
  tests/test_demo1b_live_platform_evidence_provider.py tests/test_demo1b_live_target_resolution.py
  tests/test_demo1b_retained_response_writer.py tests/test_demo1b_retained_response_replay_provider.py
  tests/test_demo1b_evidence_acquisition.py tests/test_demo1b_live_assessment_run.py
  tests/test_demo1b_phase30_governance.py tests/test_demo1a_profile_boundaries.py
  tests/test_demo1a_certification.py tests/test_aa4_suite_offline.py tests/test_demo1a_phase_governance.py
  tests/test_demo1a_adoption_manifest.py` → **`274 passed in 221.59s`, EXIT=0**, at HEAD.
- **Full suite (orchestrator-measured, quoted, not re-run):** at `675f0fb21c`, the post-fix tree,
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests` →
  `6 failed, 4683 passed, 1 skipped in 5158.92s`. The six are exactly DI-26-01/02 and DI-28-SUITE-01's
  four; none is a `tests/test_demo0_*.py`, `tests/test_demo1b_*.py`, certification or aa4 test.
  Independently confirmed: `git diff --stat 675f0fb21c HEAD -- src tests schemas` is empty (the two later
  commits touched only `.planning/`), so that run covers the code at HEAD.
- **Frozen bytes (P30-H9), re-run at HEAD:** `git diff --quiet 40f3ae0819 -- 'schemas/demo1a_*'
  'src/hayes_verify/demo1a_*' tests/fixtures/demo1a docs/demo1a` → `EXIT=0`; `git diff --name-only
  40f3ae0819 -- 'tests/test_demo1a_*'` → exactly `tests/test_demo1a_profile_boundaries.py`; `git diff --quiet
  9674daa5e1 -- schemas/demo1b_live_target_contract.schema.json schemas/demo1b_live_assessment_package.schema.json
  tests/fixtures/demo1b/contracts` → `EXIT=0`; the fourth command (Phase 29 demo1b files plus
  `tests/test_aa4_suite_offline.py tests/aa4_suite_netblock.py`) → `EXIT=0`. Untracked paths in those
  pathspecs: `0`. All four match their pre-registered outputs.
- **Commit hygiene (P30-H8), re-measured, not relied on:** commits are immutable, so the check was re-run
  rather than quoted. Over all 75 commits in `40f3ae0819..HEAD`, the union of `git show --name-only`
  contains no path outside `.planning/`, `src/hayes_verify/demo1b_*`, `tests/test_demo1b_*`,
  `tests/demo1b_recorded_github.py`, `tests/fixtures/demo1b/` and `tests/test_demo1a_profile_boundaries.py`.
  Each plan commit (`4b01ca0e25`, `9ef0ca96a2`, `d7281ce880`, `b13efb62a7`, `f24b6bcb9d`, `0b79c05b39`,
  `8fa6efee4f`) and each of the 30 `fix(30)`/`test(30)` commits names only its task's paths. `git status --porcelain | wc -l`
  → `265`.
- **Mutation probes (scratch only).** For three rows the named check was suspected not to enforce the
  claim. Planted copies of the transport source were run against the whole transport test file through a
  scratch plugin that redirects `MODULE_PATH`/`_BEHAVIOURAL_SOURCE_PATH` and applies the same plant to the
  in-memory module (the FIX-6 technique). Control (no plant): `27 passed`. Results are under T-30-03,
  T-30-07 and T-30-09. Scripts and logs: `<scratchpad>/secure/` (`sec_plant.py`, `probe_t30_03.py`,
  `probe_t30_07.py`, `probe_t30_09.py`, `plant_*.txt`). `hayes_verify` resolved to this repository's
  `src/` (T-1-28 checked).

File abbreviations used below: **GT** `tests/test_demo1b_github_transport.py`, **GV**
`tests/test_demo1b_phase30_governance.py`, **TR** `tests/test_demo1b_live_target_resolution.py`, **RP**
`tests/test_demo1b_live_repository_evidence_provider.py`, **PP**
`tests/test_demo1b_live_platform_evidence_provider.py`, **WR** `tests/test_demo1b_retained_response_writer.py`,
**RY** `tests/test_demo1b_retained_response_replay_provider.py`, **EA** `tests/test_demo1b_evidence_acquisition.py`,
**LR** `tests/test_demo1b_live_assessment_run.py`, **PB** `tests/test_demo1a_profile_boundaries.py`.

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| Hayes process -> api.github.com | The only network-capable boundary in Phase 30; never crossed in a test | GET requests to four ruled URL patterns |
| developer's shell credential -> transport | The token enters only through a zero-argument provider at one call site | Bearer token (secret) |
| GitHub response -> Hayes | Untrusted status, headers and body; classified, never trusted | Repository metadata, commit, tree, blob bodies |
| system interpreter -> this repository | A sibling worktree shadows `hayes_verify` on bare `python` (T-1-28) | Module resolution |
| demo1b source and test files -> network-capable stdlib | Only the transport may cross it (D30-07) | Imports |
| demo1b module -> demo1a / other demo1b modules | Reach is by exact module and attribute only | Function and constant reads |
| run directory -> retained artifacts / package | Writes confined under the run root, exclusive-create | Raw response bodies, provenance, package |
| retained artifacts -> replay | Replay trusts only a bound, contiguous, digest-verified set | Retained bodies and provenance |

---

## Threat Register

| Threat ID | Category | Component | Disposition | Mitigation (verified evidence) | Status |
|-----------|----------|-----------|-------------|------------|--------|
| T-30-01 | Elevation of Privilege | A non-GET request reaches an endpoint (TRANSPORT-03) | mitigate | GT:51 `test_the_http_verb_allowlist_is_pinned_to_exactly_get`: pins `ALLOWED_HTTP_METHODS == {"GET"}`, drives POST/PUT/PATCH/DELETE/HEAD through `github_get`, asserts `TRANSPORT_METHOD_REFUSED` and `opener.requests == []`. Green. Holds for the sanctioned call site; a second call site bypassing `github_get` is T-30-09's (open) concern | closed |
| T-30-02 | Elevation of Privilege | A request reaches another host, scheme, repository or a ref/branch path | mitigate | GT:68, :89, :109, :151, all green. Scheme (http/ftp, token provider never called), five host spoofs (subdomain suffix, port, userinfo, upper case), 13 path refusals (other owner/repo, `/branches`, `/git/refs`, ref commit, short/upper SHA, `..`, fragment, trailing newline), refusal-code tuple derived from `_REQUEST_CHECKS`; URL builders keyword-only, no default, no `ref`/`branch` parameter anywhere | closed |
| T-30-03 | Elevation of Privilege | A redirect silently moves a request off the ruled paths | mitigate | GT:955 `test_redirects_are_never_followed` exists and is green, but it only calls `_NoRedirectHandler.redirect_request` directly and checks that handler is installed. It never asserts the stdlib `HTTPRedirectHandler` is absent (review IN-02, left Info). **Demonstrated gap:** with `_OPENER` built as `build_opener(ProxyHandler({}), _NoRedirectHandler, urllib.request.HTTPRedirectHandler)`, an offline probe shows a 301 to `https://evil.example.invalid/steal` is followed with the `Authorization: Bearer …` header forwarded and `_require_admitted` bypassed, and all 27 GT tests still pass (`plant_redirect.txt`: `27 passed`). The FIX-6 backstop builds its reference from that same assignment, so it cannot see this. The shipped opener is correct (probe: only `_NoRedirectHandler`, the 301 raises `HTTPError`). **Re-audit (HEAD `a1b3de47e2`):** GT:1101 `test_the_built_opener_cannot_follow_a_redirect` (`80596de9a4`) now inspects `transport._OPENER` and the opener the executed source leaves, against fixed expectations (no `HTTPRedirectHandler` but `_NoRedirectHandler`; `handle_error[http][301..308] == ["_NoRedirectHandler"]`), and drives all five 3xx through the opener's own `error("https", …)` dispatch asserting no follow-up and `HTTPError.code == status`. It kills the original `redirect` plant, a custom `BaseHandler` follower, and a `_NoRedirectHandler` that calls `super()`; a hand-follow that builds a new `Request` is killed by GT:1279 and GT:355. **Still open:** a hand-written follow inside `_urllib_open` that reuses the request (`request.full_url = exc.headers['Location']; return _urllib_open(request)`) passes all 30 GT tests and every GV gate, and an offline probe shows the second open goes to `https://evil.example.invalid/steal` carrying `Authorization: Bearer <synthetic>` (`resecure/fresh_manual_follow.txt`, `probe_runtime.txt`). No test drives `_urllib_open` with a 3xx reply. **Re-audit 2 (HEAD `4eec0016c4`):** GT:1632 `test_a_redirect_reaching_the_real_urllib_open_is_returned_never_followed` (`4eec0016c4`) monkeypatches `_OPENER` to `_RedirectingOpener` (GT:1587). For each of 301/302/303/307/308 it runs the real `_urllib_open` and the real `github_get`, asserting exactly one `open` to `repository_url()` and a reply carrying the 3xx. It has a positive control. It kills the re-audit's escape (`resecure2/rs_manual_follow.txt`: `1 failed, 31 passed`, exactly GT:1632) and four fresh forms: a re-issue through `github_get` from the error path, a caller-side retry in `github_get` that rewrites `full_url`, a follow via `getattr(_OPENER, "open")`, and an iterative `for`-loop follow. **Still open:** its only `Location` is foreign (`_FOREIGN_REDIRECT_TARGET`, GT:993). A follow restricted to the API host (`if code in 3xx and loc.startswith(API_BASE_URL + "/"): request.full_url = loc; return _urllib_open(request)`) passes all 32 GT tests and every GV gate helper (`rs2_samehost_follow.txt`, `probe_gv2.txt`). Offline, a 302 to `https://api.github.com/repos/some-other-owner/private-repo/contents/secrets.env` is followed with the Bearer header and returned as a 200. `_require_admitted` refuses that URL (`TRANSPORT_PATH_REFUSED`), so the request left the ruled paths silently (`probe_samehost.txt`). **Re-audit 3 (HEAD `81bc41c22c`):** GT:1804 `test_a_redirect_back_to_the_api_host_is_returned_never_followed` (`81bc41c22c`) drives the real `_urllib_open` and `github_get` over each of the five 3xx. It uses `_LocatedRedirectingOpener` (GT:1760) at two same-host `Location`s (GT:1754): another owner's path, and `repository_url()` itself. It asserts one `open` and the 3xx status, and has a positive control. It kills the same-host follow (`resecure3/rs2_samehost_follow.txt`: `1 failed, 32 passed`, exactly GT:1804). All 10 earlier T-30-03 plants still fail, as does a host-match-any-scheme follow and a 301-only follow. **Still open:** the stand-in's 3xx headers are `_RedirectHeaders` (GT:1560), a `dict` subclass that lowercases only `__getitem__`/`get`. `"Location" in exc.headers` is therefore `False` on the double, but `True` on a real `http.client.HTTPMessage`. The follow `if exc.code in (301, 302, 303, 307, 308) and "Location" in exc.headers: request.full_url = exc.headers["Location"]; return _urllib_open(request)` passes all 33 GT tests and every GV gate helper (`rs3_in_follow.txt`, `probe_gv3.txt`). Through the real stdlib opener (`ProxyHandler({})`, the shipped `_NoRedirectHandler`, the stdlib error chain; only `https_open` canned, sockets blocked), a GitHub-shaped 301 to `https://api.github.com/repositories/99999999` is followed with the Bearer header and returned as a 200. `_require_admitted` refuses that URL, `TRANSPORT_PATH_REFUSED` (`probe_realmsg.txt`). A follow of the 301 body's `url` field escapes the same way, because the stand-in's body is empty. **Re-audit 4 (HEAD `c87bc068a8`):** GT:1994 is `test_a_real_shaped_github_redirect_through_the_real_opener_is_never_followed` (`c87bc068a8`). It installs `_CannedGitHubHttps.https_open` (GT:1937) on the real `_OPENER`'s single `HTTPSHandler` instance, so the shipped `ProxyHandler({})`, `_NoRedirectHandler`, `HTTPErrorProcessor` and default error handler raise the `HTTPError`. It serves GitHub-shaped 301/302/303/307/308 replies at three `Location`s: a moved-repository URL, a same-host off-path URL and a foreign host. Each reply has a header block parsed by the stdlib's own `http.client.parse_headers`, which the test asserts is an `HTTPMessage`. It also has a canonical `Location`, the real reason phrase, and GitHub's JSON body with `url`. The test drives 30 calls through the real `_urllib_open` and `github_get`. Each asserts exactly one open, the Bearer on it, the 3xx status and `Redirected: status=N`. It has a positive control. It kills all four re-audit 3 escapes (`resecure4/rs3_*.txt`) and 11 of 14 fresh forms (`resecure4/rs4_*.txt`). `items_lower_follow` is killed by GT:1632/GT:1804 instead. Every earlier plant still fails. Four fresh forms still pass. Two gate on `exc.fp` being an `http.client.HTTPResponse`, and every real 3xx triggers them (`probe_httpresponse.txt`). The other two gate on `Server`/`X-GitHub-Api-Version-Selected` values. All four are recorded as limits in § Re-audit 4 | **closed** (re-audit 4) |
| T-30-04 | Information Disclosure | The token reaches a response, error string, exception message or repr (TRANSPORT-04) | mitigate | GT:1010 [GT:1323 at `a1b3de47e2`] (both token shapes, seven failure replies, bad-token precondition error, injected-header positive control) and GT:269 (duck `HTTPError` carrying the token in headers, `str`, `repr`; only allowlisted headers survive). Green. Strengthened by WR-01: GT:455 `test_a_response_side_exception_is_a_classified_transport_failure_never_a_raise` plants the token in a raised exception's message and asserts it is absent (`github_get` records `type(exc).__name__` only) | closed |
| T-30-05 | Information Disclosure | The module reads the credential from the environment itself | mitigate | GT:1064 [GT:1377 at `a1b3de47e2`] `test_the_credential_environment_variable_name_is_pinned`: pins `HAYES_DEMO1B_GITHUB_TOKEN`; AST bans any `os` import and any `environ`/`getenv`/`putenv` name or attribute in the transport. Green. GV:668 covers every demo1b source module. (WR-07 later also removed the default `ProxyHandler`, which read proxy variables, not the credential) | closed |
| T-30-06 | Tampering | A test reaches the real network (TRANSPORT-07) | mitigate | GT:1053 [GT:1366 at `a1b3de47e2`] `test_an_unstubbed_fetch_is_refused_by_the_netblock`: asserts `sys._hayes_verify_aa4_netblock_installed is True` before fetching, then observes `URLError: NetworkAccessBlockedError`. Green. Audit check: there is no conftest, so the netblock exists only under `-p`; the only unstubbed-opener fetch in every `tests/test_demo1b_*.py` is this test, which fails closed without the flag (all other fetch sites pass `opener=` or monkeypatch `_OPENER`) | closed |
| T-30-07 | Tampering | TLS verification disabled | mitigate | GT:977 `test_tls_verification_is_never_disabled` exists and is green, but it bans only the names/attributes `_create_unverified_context`, `CERT_NONE`, `check_hostname`, `verify_mode`, `context`. A keyword argument `context=` is an `ast.keyword`, not a Name, so it is invisible. **Demonstrated gap:** planting `urllib.request.HTTPSHandler(context=urllib.request.ssl.SSLContext(urllib.request.ssl.PROTOCOL_TLS))` in the `_OPENER` assignment yields a live HTTPS handler with `verify_mode = CERT_NONE`, `check_hostname = False` (Python 3.12.10); the banned-name set finds nothing, the import allowlist, env/log ban, WR-07 proxy gate and single-call-site AST all pass, and all 27 GT tests pass (`plant_tls.txt`: `27 passed, 16 warnings`; the warnings are deprecation notices, not failures). No `ssl` import is needed (`urllib.request.ssl` is reachable). The shipped opener's HTTPS context is `CERT_REQUIRED` (control run). **Re-audit (HEAD `a1b3de47e2`):** GT:1168 `test_every_https_handler_on_the_built_opener_verifies_certificates` (`2d5c528953`) inspects every HTTPS-capable handler on `transport._OPENER` and on the executed source's opener: exact stdlib `HTTPSHandler` class, every `handle_open["https"]` entry is one of them, and a context with `verify_mode == CERT_REQUIRED` and `check_hostname is True`; the real opener has exactly one such handler; two positive controls (`CERT_NONE`; hostname check off). The original `tls` plant now fails it (`resecure/orig_tls.txt`), as does a default-context-factory swap before the opener is built (`fresh_default_ctx.txt`: fails GT:1168, GT:977 and GT:1279). Ordinary idioms for disabling verification are all caught by GT:1168, GT:977 (banned names) or GT:1279 (pinned `urllib` inventory). Residual limit (recorded, not a gap in the row, see § Re-audit): a call-time rewrite of the handler's private `_context` with a numeric protocol constant passes. **Re-audit 2 (HEAD `4eec0016c4`):** that limit is now enforced. GT:1713 `test_a_call_through_the_real_opener_leaves_every_https_context_verifying` sends one `github_get` through the real `_urllib_open` and real `_OPENER` into the netblock. It then asserts the same context object, still `CERT_REQUIRED` with `check_hostname` on, and has a positive control. The `calltime_ctx` plant now fails exactly GT:1713 (`resecure2/rs_calltime_ctx.txt`: `1 failed, 31 passed`). A narrower residual remains: a swap that restores the context before returning is not seen. It is still private-attribute reflection | closed (re-audit) |
| T-30-08 | Tampering | A failure is retried, or read as success (TRANSPORT-05, transport half) | mitigate | GT:212 (eight statuses 301..500, each `len(opener.requests) == 1`, status returned unchanged) and GT:238 (13 failure classes, all non-`None`, pairwise distinct; 200 → `None`). Green | closed |
| T-30-09 | Tampering | A second urllib call site bypasses the checks | mitigate | GT:355 `test_the_urllib_call_site_is_single_and_catches_http_error_before_url_error` exists and is green, but it counts only `_OPENER.open(...)` calls and `urllib.request.Request(...)` constructions. **Demonstrated gap:** appending `def _second_site(url): return urllib.request.urlopen(url).read()` (or `urllib.request.build_opener().open(url)`) to the transport passes this test, the GV import allowlist (the transport row pins modules, not `urllib` attributes), the env/log ban, the D30-07 gate (`urllib` already sanctioned) and the TLS ban (`probe_t30_09.txt`), and all 27 GT tests pass (`plant_site.txt`). Such a site skips `_require_admitted` (verb/scheme/host/path), the no-proxy opener and the no-redirect handler. No test in `tests/` mentions `urlopen`. The shipped module has no such site. **Re-audit (HEAD `a1b3de47e2`):** GT:1279 `test_the_transport_has_no_second_network_call_site` (`2d0e9b527c`) pins every `urllib`-rooted attribute chain with its count to the literal `_PINNED_URLLIB_REFERENCES` (GT:1200), and requires the network-capable calls (callee names in `_NETWORK_CALL_NAMES`) to be exactly `["_OPENER.open"]` module-wide and inside `_urllib_open`, over both `MODULE_PATH` and `_BEHAVIOURAL_SOURCE_PATH`; positive controls are both audit plants and the `x = urllib` alias. The original `site` plant now fails it (`resecure/orig_site.txt`); so do a second `_OPENER.open`, a new `Request`, and any new `urllib.request.*` / `urllib.request.ssl|http|socket.*` reach. Residual limit (the fixer's stated limit 2, reproduced, see § Re-audit): a second call reached only through indirection (`_SEND = _OPENER.open`, `getattr(_OPENER, "open")`, private `_OPENER._open`) passes. **Re-audit 2 (HEAD `4eec0016c4`):** the three indirection plants still pass, 32/32 (`resecure2/rs_alias.txt`, `rs_private.txt`, `rs_getattr.txt`). Each one sits in an appended function that nothing calls. Two plants put indirection on a reachable path. Both are caught behaviourally, though GT:1279 is statically blind to both (`probe_gv2.txt`). An import-bound `_SEND(url)` inside `github_get`, before admission, fails 11 tests at the netblock (`rs2_alias_reachable.txt`). A `getattr(_OPENER, "open")` follow in the `HTTPError` branch fails GT:1632 (`rs2_getattr_follow.txt`). No plant showed a reachable, uncaught call path. The judgement is kept as recorded | closed (re-audit) |
| T-30-10 | Tampering | The synthetic corpus drifts, or is read as live evidence | mitigate | GT:1122 [GT:1435 at `a1b3de47e2`]: sha256 pin `378770e7…dfdc9`, no CR byte, commit→tree→blob git-blob SHA-1 self-consistency. Green. `tests/fixtures/demo1b/transport/recorded_responses.json:2` carries `"$comment": "Synthetic recorded GitHub REST responses … Never a live capture"`; the corpus lives under `tests/fixtures/`, never `evidence/` | closed |
| T-30-11 | Tampering | An unlisted module lands, or the SEC-23-01 pin is bumped without its module (D30-06) | mitigate | PB:1048 `test_the_module_scope_figures_are_the_measured_set`: at HEAD pins `len(outside) == 43`, the exact eight-name demo1b set as a subset, and `len(outside - set) == 35`. The intermediate 37/38/40/42 pins are superseded by this final pin in the same function; each bump landed in its module's own commit (H8 re-measurement above). Green | closed |
| T-30-12 | Tampering | A demo1a or Phase 29 byte changes | mitigate | The four P30-H9 commands, re-run at HEAD, print exactly their pre-registered outputs (see Method). `tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head` (:608) green in the 274-passed run | closed |
| T-30-13 | Tampering | Unrelated Wave 2D paths swept into a commit (T-1-11) | mitigate | P30-H8 re-measured independently (see Method): `4b01ca0e25` names exactly the six 30-01 paths; porcelain `265` | closed |
| T-30-14 | Spoofing | A command runs against the shadowing sibling worktree (T-1-28) | accept | See § Accepted Risks Log (AR-30-01) | closed |
| T-30-15 | Denial of Service | An unbounded response body exhausts memory during the one live run | accept | See § Accepted Risks Log (AR-30-02) | closed |
| T-30-16 | Information Disclosure | A configured HTTPS proxy sees the request | accept | See § Accepted Risks Log (AR-30-03). Note: WR-07 (`6e1656edb9`) changed the implementation after this row was written; `_OPENER` now carries an explicit `ProxyHandler({})`, so the rationale's "urllib honours proxy environment variables" no longer describes the code | closed |
| T-30-17 | Elevation of Privilege | A second demo1b file gains network capability (D30-07) | mitigate | GV:538 derives the demo1b surface, asserts it non-empty, and requires the offender map to equal exactly `{demo1b_github_transport.py: {urllib}}`, both directions (unsanctioned and stale). GV:565 positive controls: 10 planted sources incl. aliased, dynamic `import_module`/`__import__`, relative, unparseable. Green | closed |
| T-30-18 | Tampering | The gate's surface is derived vacuously or misses a file | mitigate | GV:588: `glob` and `iterdir` derivations equal, non-empty, five named members present, and a planted `demo1b_x.py` in `tmp_path` is seen by both. Green | closed |
| T-30-19 | Elevation of Privilege | A demo1b module reaches into demo1a or a sibling privately (Phase 29 CR-02 class) | mitigate | GV:617 requires rows == landed tuple == on-disk `demo1b_*.py` (minus `demo1b_contracts.py`), and zero problems per module; GV:629 fires on all ten planted reaches (submodule import, alias, private attr, `getattr`, bare, dotted, disallowed module, unparseable, empty, stale). Green. Bound: attribute-level, not capability-level (review IN-03; see T-30-73) | closed |
| T-30-20 | Information Disclosure | A demo1b module reads the credential from the environment, or logs/prints (TRANSPORT-04) | mitigate | GV:668: every demo1b source module free of `os`/`logging` imports, `environ`/`getenv`/`putenv`, `print`; four positive controls. Green. Runtime complement: LR:1613 captures stdout/stderr and log records across six scenarios | closed |
| T-30-21 | Tampering | A demo1b test file runs without the netblock (Pitfall 5) | mitigate | GV:690: every `tests/test_demo1b_*.py` docstring carries the `-p tests.aa4_suite_netblock` reproduction line; two negative controls. Green. The runtime half is T-30-06's fail-closed flag assertion | closed |
| T-30-22 | Tampering | A test file reaches capability transitively through a test helper | mitigate | GV:711: the test-surface set equals the 15-entry pin and each file's sibling `tests/` imports equal its pinned set exactly. Green | closed |
| T-30-23 | Tampering | The aa4 gate is weakened while adding D30-07 | mitigate | P30-H9 fourth command re-run: `EXIT=0` (both aa4 files byte-identical to `40f3ae0819`). `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined` (:559) green in the 274-passed run | closed |
| T-30-24 | Tampering | The first-level gate misses a transitive reach through a `hayes_verify` import | accept | See § Accepted Risks Log (AR-30-04) | closed |
| T-30-25 | Tampering | Unrelated Wave 2D paths swept into a commit (T-1-11) | mitigate | P30-H8 re-measured: `9ef0ca96a2` names exactly `30-RED-OBSERVATIONS.md` and GV; porcelain `265` | closed |
| T-30-26 | Spoofing | A renamed, transferred or recreated repository is read as the contracted one (D30-10) | mitigate | TR:253 drives `full_name` rename, id `1`, `True`, `"999999999"` and a 301, each `TARGET_REPOSITORY_SUBSTITUTED` after exactly one GET. Green. Strengthened by CR-05: TR:262 `test_a_bool_repository_id_is_substituted_even_when_the_registered_id_is_one` (kills mutant R3d) | closed |
| T-30-27 | Spoofing | Evidence read from a commit other than the pinned SHA (D30-05) | mitigate | TR:292 (commit-SHA drift and tree-SHA drift → `TARGET_REF_MOVED`, exact URL sequence) and TR:465 (every URL from every scenario is one of the three pinned URLs; no `/branches`, `/git/ref`). Green | closed |
| T-30-28 | Tampering | A 403 or rate limit read as a missing object, or as a pass (TRANSPORT-05) | mitigate | TR:301: every unavailable reply at each of the three URLs raises `LiveTargetResolutionUnavailableError` with the exact classification, never a refusal. Green | closed |
| T-30-29 | Tampering | The declared refusal codes drift from the enforced chain, or from demo1a's (IN-01 class) | mitigate | TR:310 (codes == chain comprehension, == demo1a's tuple, AST proves a generator over `_LIVE_TARGET_CHECKS`) and TR:351 (disabling each predicate yields exactly that code). Green | closed |
| T-30-30 | Elevation of Privilege | The resolver reaches the transport beyond its three reads, or demo1a privately | mitigate | TR:375 (AST: attributes read ⊆ permitted, called set == `LIVE_TARGET_REACHED_TRANSPORT_READS`, non-vacuous) and GV:617 row `{read_repository, read_commit, read_tree}`. Green | closed |
| T-30-31 | Tampering | A malformed contract or registry treated as a governed refusal | mitigate | TR:408 (missing repository, non-string SHA, `True`/`0` repository id → precondition error). Green. Strengthened by WR-05: TR:438 (tuple, look-alike namedtuple, and three mis-keyed registrations refused before any fetch) | closed |
| T-30-32 | Tampering | The module lands without its SEC-23-01 pin (D30-06) | mitigate | PB:1048 at HEAD (43, name set incl. `demo1b_live_target_resolution.py`); `d7281ce880` carries module and pin together. Green | closed |
| T-30-33 | Spoofing | The real repository id is unknown until Phase 31 | accept | See § Accepted Risks Log (AR-30-05) | closed |
| T-30-34 | Tampering | Unrelated paths swept into a commit (T-1-11) | mitigate | P30-H8 re-measured: `d7281ce880` names exactly its five paths; porcelain `265` | closed |
| T-30-35 | Spoofing | Evidence read at a branch, ref or other commit (TRANSPORT-01) | mitigate | RP:154 (exact commit→tree→blob→blob URL sequence, no ref URL), RP:173 (ref names, short/upper SHA and 12 malformed path shapes refused at construction), RP:308 (commit/tree/blob SHA drift and content-hash drift → `TARGET_REF_MOVED`). Green. Platform half added by CR-03: PP:297 (kills L6a/L6b; refused before any GET) | closed |
| T-30-36 | Tampering | A rate limit, 403, 404 or truncated listing read as absence of evidence (TRANSPORT-05) | mitigate | RP:207, RP:220, RP:238; PP:204, PP:232: every position, records `()`, `missing_paths` `()`, exact read error. Green. Strengthened by CR-04 (RP:254: absent/`"false"`/`null`/`0` `truncated` → read error, kills T5a) and WR-06 (RP:284: a later blob failure keeps no partial records, kills P3b). Residual: IN-05 (listing not bound to tree SHA) disclosed below | closed |
| T-30-37 | Tampering | A failed read is retried | mitigate | RP:398 and PP:254: each failing URL fetched once and is the last URL fetched. Green | closed |
| T-30-38 | Tampering | A GitHub-declared digest trusted as the record digest | mitigate | RP:428: a planted blob's `content_sha256` equals sha256 of the bytes read and differs from the git SHA-1. Green | closed |
| T-30-39 | Tampering | EMS-CTRL-042's record classified as repository evidence (Pitfall 4) | mitigate | PP:135: constant and every record `EMS_PLATFORM_EVIDENCE`. Green (review mutants L7/L7b killed by it) | closed |
| T-30-40 | Elevation of Privilege | The platform provider reaches an endpoint beyond Metadata: read / Contents: read (D30-02/03/04) | mitigate | PP:115 (every URL fullmatches `RULED_URL_PATTERNS`, repository URL once), PP:154 (only direct `.github/workflows/*.yml` blobs), GT:109. Green | closed |
| T-30-41 | Information Disclosure | An exception message (possibly carrying a token) copied into a read_error | mitigate | RP:409 and PP:265: a `github_pat_`-shaped exception message yields exactly `ProviderFailure: RuntimeError`; `TransportRefused` classified. Green (token string built at runtime per DI-30-SUITE-01) | closed |
| T-30-42 | Tampering | A record's shape drifts from the frozen live schema | mitigate | RP:128 and PP:180: records validate against the live package's `$defs/evidence_record` through the registry; a `fixture:` copy is refused (positive control). Green | closed |
| T-30-43 | Tampering | A provider module lands without its pin or its import row (D30-06, D30-07) | mitigate | PB:1048 (43 with both provider names) and GV:617 rows for both; `b13efb62a7` carries both modules, pin and rows. Green | closed |
| T-30-44 | Repudiation | CTRL-022's vulnerability-alerts flag may be absent from the metadata response | accept | See § Accepted Risks Log (AR-30-06). PP:143 pins that the record is still produced; green | closed |
| T-30-45 | Tampering | Unrelated paths swept into a commit (T-1-11) | mitigate | P30-H8 re-measured: `b13efb62a7` names exactly its seven paths; porcelain `265` | closed |
| T-30-46 | Repudiation | A raw response is not retained, or retained without provenance (TRANSPORT-06) | mitigate | WR:44 (provenance fields exact, body bytes and digest), WR:68 (RESP-0001..0005 in call order), WR:202 (retention failure raises, no id recorded). Green. Run level: LR:614 (a provider-side retention failure is exit 13 naming `RetainedWriteRefusedError`). Residual R2-IN-02 (one fetched response unretained after such a failure; fail-loud) disclosed below | closed |
| T-30-47 | Information Disclosure | The request, Authorization header or token is written to a retained artifact (TRANSPORT-04) | mitigate | WR:98: both token shapes, four responses incl. 401/403/404, every retained file free of the token, `Bearer`, `Authorization`; injected-header positive control. Green | closed |
| T-30-48 | Tampering | A write escapes the run root, follows a link or overwrites an artifact | mitigate | WR:144, :159, :177, :192, :215: outside-root, eight malformed segments refused before any `mkdir`, linked component, exclusive-create, `.parents` not prefix. Green | closed |
| T-30-49 | Tampering | An invalid live package is written | mitigate | WR:236 (bad kind and bad counts → `LIVE_PACKAGE_INVALID`, no file) and WR:254 (canonical bytes, no CR). Green | closed |
| T-30-50 | Tampering | A tampered or reordered retained artifact replays as genuine | mitigate | RY:124 (body digest), RY:109 (out of sequence), RY:251 (consumed exactly once). Green. Strengthened by WR-03: RY:189 (escaping `body_file`, another artifact's body, stem mismatch, gap, non-object → `RetainedSetMalformed`) and LR:273 (dropped last artifact → exit 13, not a clean replay). Residual IN-01 (RESP-10000 overflow; fail-loud) disclosed below | closed |
| T-30-51 | Elevation of Privilege | Replay reaches the network | mitigate | RY:77 (AST import roots ⊆ permitted, no `hayes_verify`), RY:92 (flag asserted, replay under the netblock), GV:538 (replay module not in the sanctioned map). Green | closed |
| T-30-52 | Tampering | A module lands without its pin or row (D30-06, D30-07) | mitigate | PB:1048 and GV:617 rows for writer and replay; `f24b6bcb9d` carries both. Green | closed |
| T-30-53 | Tampering | A race replaces a directory with a link between the check and the write | accept | See § Accepted Risks Log (AR-30-07) | closed |
| T-30-54 | Tampering | Unrelated paths swept into a commit (T-1-11) | mitigate | P30-H8 re-measured: `f24b6bcb9d` names exactly its seven paths; porcelain `265` | closed |
| T-30-55 | Spoofing | A fixture-marked or unmarked record enters a live package | mitigate | EA:347 (`fixture:` source and the bare live prefix both `EVIDENCE_RECORD_NOT_LIVE_MARKED`) and EA:337 case `record_not_live_marked`. Green | closed |
| T-30-56 | Tampering | A provider read error handed downstream as "no evidence" (TRANSPORT-05) | mitigate | EA:411: a real repository provider with a rate-limited blob → chain `REFUSED` with `EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE`. Green. Run level is T-30-67 | closed |
| T-30-57 | Tampering | The declared refusal codes drift from the enforced chain (IN-01) | mitigate | EA:178 (codes == chain comprehension, 10 distinct, each constant equals its name) and EA:337 (10 parametrized cases). Green | closed |
| T-30-58 | Tampering | A seam called twice doubles a live request, or a seam exception escapes | mitigate | EA:364 (each seam called exactly once) and EA:382 (raising and non-dict answers on all four seams → the seam's refusal code, never a raise). Green | closed |
| T-30-59 | Tampering | The live result diverges from what the demo1a collectors and evaluators read | mitigate | EA:432 (14 keys, state tokens, source classes and required fields equal demo1a's) and EA:454 (all 21 demo1a collectors consume the live result with no binding problem). Green | closed |
| T-30-60 | Elevation of Privilege | The chain gains capability (imports) | mitigate | GV:617 checks the `demo1b_evidence_acquisition.py` row. The 30-06 row `{__future__, typing}` was widened by 30-07 (T-30-72) to the exact attribute set now pinned; the same test enforces it, with stale-attribute detection. Green | closed |
| T-30-61 | Tampering | The last module lands without its pin (D30-06) | mitigate | PB:1048 at 43 with the eight-name set; `0b79c05b39` carries module and pin. Green | closed |
| T-30-62 | Tampering | Unrelated paths swept into a commit (T-1-11) | mitigate | P30-H8 re-measured: `0b79c05b39` names exactly its five paths; porcelain `265` | closed |
| T-30-63 | Information Disclosure | The token reaches a package, retained artifact, log line, stdout/stderr or repr (TRANSPORT-04) | mitigate | LR:1613: both token shapes × six scenarios; sweeps every file under the run root (literal, `Bearer `, token shape), the result repr, captured stdout/stderr and log records; injected-header positive control. LR:1664 proves the sweep fires on planted tokens. Green | closed |
| T-30-64 | Information Disclosure | The run entry reads or accepts the credential itself | mitigate | LR:1708 (exact eight keyword-only parameters; none contains `token`/`credential`/`secret`/`environ`) and GV:668. Green | closed |
| T-30-65 | Repudiation | A raw response of the run is not retained (TRANSPORT-06) | mitigate | LR:217: `RESP-0001..0010`, each record's URL equals the expected ten-URL sequence, bodies confined under the resolved run root. Green | closed |
| T-30-66 | Repudiation | The package cannot be reproduced from what was retained (Q8) | mitigate | LR:253: netblock flag asserted; replay run exit 0, `package.json` byte-identical, `unconsumed_artifact_ids() == ()`. Green | closed |
| T-30-67 | Tampering | A read failure or refusal becomes silent absence or a crash (TRANSPORT-05) | mitigate | **The named check changed after planning.** Review CR-01 found LR:434 `test_an_acquisition_failure_is_a_governed_stop_never_absence` vacuous (it asserted only no PASS/FAIL, which holds for any input) and the run exiting 0 on an acquisition failure. Fixed in `5e3c8c55cf`: LR:434 now also asserts `exit_code == EXIT_ACQUISITION_REFUSED`, the stage refusal, and a known limitation carrying the code (confirmed by reading it at HEAD). LR:309, LR:417 green. Further closed by WR-01/R2-WR-01/P30R3-WR-02/-WR-06 tests (LR:641, :742, :931, :983, :1349, :1394; exit 13 pinned for six more chain codes). Residuals P30R5-IN-02 and the malformed-finish-instant case assessed below: neither leaves this row unenforced | closed (via CR-01 and later fixes) |
| T-30-68 | Tampering | An invalid contract, bad clock or dirty run directory still writes or fetches | mitigate | LR:1429 (empty contract → exit `EXIT_CONTRACT_INVALID`, nothing written, run root absent), LR:1445 (malformed start instant → exit 10, nothing written, run root absent), LR:1491 (non-empty run root → `RUN_ROOT_NOT_EMPTY`, nothing written, no retained id). Green. Strengthened: LR:1459 (raising start clock, 0 GETs), LR:353 (bad offline inputs, 0 GETs), LR:328 (profile refusal, 0 GETs). The finish-instant branch is untested (see Disclosures) but also writes nothing | closed |
| T-30-69 | Elevation of Privilege | The run assigns or alters an outcome around the Phase 23 fallback (SEC-23-01 routing) | mitigate | **The named check changed after planning.** Review CR-02 showed LR:1510 `test_the_run_assigns_no_outcome_of_its_own` compared the package against an alias of the evaluator's own dicts, so in-place rewrites (mutants E1, E2) survived. Fixed in `b2ef6ac8e4`: the spy now `copy.deepcopy`s the answer (read at HEAD), and LR:1563 `test_the_earning_test_goes_red_on_an_in_place_outcome_rewrite` proves the snapshot comparison goes red on both mutants while the alias sees nothing. PB:1039 pins `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` by set equality at 9. Green | closed (via CR-02) |
| T-30-70 | Repudiation | The routing exemption is edited without a developer ruling | mitigate | `grep -c "^- \*\*D30-11" .planning/phases/30-live-transport-proven-offline/30-CONTEXT.md` re-run: `1`, option "Exempt it, proven (Recommended)" recorded under "Asked through the orchestrator's own AskUserQuestion in the main session on 2026-09-28 … The selection is verbatim." The record landed in `4307145c18` (2026-09-28 22:11) before the edit in `8fa6efee4f` (2026-09-29 01:23). 30-07-SUMMARY.md § D30-11 Citation records the step-0 check. The ruling is not re-adjudicated by this audit | closed |
| T-30-71 | Spoofing | A profile consumed around the Phase 23 gate | mitigate | PB:1014 `test_no_module_at_all_consumes_a_profile_except_through_the_phase_23_gate`, green in the 274-passed run; positive control PB:1022 | closed |
| T-30-72 | Elevation of Privilege | The run composition reaches demo1a privately or beyond its pinned attributes | mitigate | GV:617 row for `demo1b_evidence_acquisition.py` (12 submodules, exact attribute sets, stale detection) and LR:1690 (collector table keys == 21 binding ids, each value `is` the demo1a function). Green | closed |
| T-30-73 | Tampering | The transitive import of `demo1a_git_reader`/`demo1a_run_entrypoint` brings a local git subprocess into the run | accept | See § Accepted Risks Log (AR-30-08) | closed |
| T-30-74 | Tampering | Unrelated paths swept into a commit (T-1-11) | mitigate | P30-H8 re-measured: `8fa6efee4f` names exactly its five paths; porcelain `265` | closed |
| T-30-75 | Tampering | A new module's source text reclassifies a DEMO-0 component (Phase 15 lesson) | mitigate | 30-08-SUMMARY.md records `tests/test_demo0_*.py` → `1119 passed in 3939.34s`, 0 failed, 0 errors. Because the fix rounds edited `src/` afterwards, the current evidence is the orchestrator's post-fix full suite at `675f0fb21c` (code-identical to HEAD): no `test_demo0_*` among its six known failures. Not re-run by this audit (multi-hour) | closed |
| T-30-76 | Tampering | DEMO-1A certification drifts | mitigate | `tests/test_demo1a_certification.py` (incl. :608) green in the 274-passed run; the four P30-H9 commands re-run at HEAD with their pre-registered outputs | closed |
| T-30-77 | Tampering | A new module trips a demo1a pin other than the ruled ones | mitigate | `tests/test_demo1a_phase_governance.py`, `tests/test_demo1a_adoption_manifest.py` and PB:1014, all green in the 274-passed run | closed |
| T-30-78 | Tampering | The aa4 network gate is weakened | mitigate | `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined` green; P30-H9 fourth command `EXIT=0` | closed |
| T-30-79 | Tampering | A Phase 30 test opens a network connection (TRANSPORT-07) | mitigate | All nine Phase 30 files run under `-p tests.aa4_suite_netblock` in the 274-passed run, including GT:1053 [GT:1366 at `a1b3de47e2`] and GV:538; the orchestrator's full suite used the same flag | closed |
| T-30-80 | Denial of Service | The long DEMO-0 run is lost when the executor's turn ends | accept | See § Accepted Risks Log (AR-30-09) | closed |

*Status: open · closed*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Open threats

### At re-audit 4 (HEAD `c87bc068a8`): none open

GT:1994 supplies the missing check that the re-audit 3 entry below describes. That entry is kept as
recorded, together with the entries for earlier passes. The limits that remain on T-30-03 are recorded in
§ Re-audit 4. They are not open threats under the standard this audit applies. Because DI-30-SEC-01 routes
any escape to the developer, they are also named for the developer's decision. This audit does not accept,
narrow or re-rule anything.

### At re-audit 3 (HEAD `81bc41c22c`): one open

*(Re-audit 4: GT:1994 drives the real stdlib chain with a real `HTTPMessage`, GitHub's JSON body and real
reason phrases, and kills `in_follow` and `body_url_follow`. This entry is kept as recorded.)*

The gap is still **in the regression gate, not in the shipped code**. At HEAD, `_urllib_open` returns every
`HTTPError` as a reply carrying its own status and never re-opens. `probe_realmsg.txt` (`none` line)
confirms that the shipped path makes exactly one call against a real `HTTPMessage` 301. This audit does not
narrow, accept or re-rule the row; that is the developer's call.

| Threat ID | Category | What is missing | Files searched / probed |
|-----------|----------|-----------------|-------------------------|
| T-30-03 | Elevation of Privilege | GT:1632 and GT:1804 build the 3xx headers with `_RedirectHeaders` (GT:1560). It is a `dict` subclass holding lowercase keys, and it overrides only `__getitem__` and `get`. `__contains__`, `keys()` and `items()` stay case-sensitive, and the body is always empty (`HTTPError(..., None)`). A real `HTTPError` from the stdlib chain carries an `http.client.HTTPMessage`, where `"Location" in headers` is case-insensitive, plus GitHub's JSON body. So a follow guarded by `"Location" in exc.headers` passes all 33 GT tests, GT:1279's pinned inventory and every GV gate helper. That guard is the commonest way to write "follow only if there is a Location". Against a real-shaped GitHub 301 it follows to `https://api.github.com/repositories/99999999` with the Bearer header and returns a silent 200. `_require_admitted` refuses that URL. A follow of the 301 body's `url` field escapes the same way. What would close it: the redirect drives' 3xx must be what the stdlib itself raises. That means a real `http.client.HTTPMessage` (for example from `http.client.parse_headers`) with a canonical-case `Location`, and GitHub's moved-repository JSON body with `url`. The strongest form produces the `HTTPError` by driving the real stdlib error chain with only `https_open` canned. Each drive must still assert exactly one `open` | GT (whole file, 33 tests), GV helpers on the planted copies, `resecure3/rs_plant3.py`, `run3.sh`, `rs3_in_follow.txt`, `rs3_body_url_follow.txt`, `probe_realmsg.py`/`.txt`, `probe_gv3.txt` |

### At re-audit 2 (HEAD `4eec0016c4`): one open

*(Re-audit 3: the missing drive described below was added as GT:1804 and kills this escape. The row stays
open for the test-double fidelity gap above.)*

The gap is still **in the regression gate, not in the shipped code**. At HEAD, `_urllib_open` returns every
`HTTPError` as a reply carrying its own status and never re-opens. `probe_samehost.txt` confirms the
shipped path makes exactly one call. This audit does not narrow, accept or re-rule the row; that is the
developer's call.

| Threat ID | Category | What is missing | Files searched / probed |
|-----------|----------|-----------------|-------------------------|
| T-30-03 | Elevation of Privilege | GT:1632 `test_a_redirect_reaching_the_real_urllib_open_is_returned_never_followed` enforces "never followed" only for a **foreign-host** `Location`. A follow conditioned on the `Location` being under `API_BASE_URL` is not seen: `request.full_url = loc; return _urllib_open(request)`, guarded by `loc.startswith(API_BASE_URL + "/")`. That is the common "only follow redirects to our own host" pattern. It passes all 32 GT tests, GT:1279's pinned inventory and every GV gate helper. Offline, a 302 to an `api.github.com` path outside the ruled set is followed with the Bearer header and returned as a 200. `_require_admitted` refuses that URL with `TRANSPORT_PATH_REFUSED`. What would close it: the same drive with at least one same-host, unruled-path `Location` alongside the foreign one, still asserting exactly one `open` | GT (whole file, 32 tests), GV helpers on the planted copies, `resecure2/rs_plant2.py`, `rs2_samehost_follow.txt`, `probe_gv2.txt`, `probe_samehost.py`/`.txt` |

### At re-audit (HEAD `a1b3de47e2`): one open

*(Re-audit 2: the missing test described below was added as GT:1632 and kills this escape. The row stays
open for the same-host form above.)*

The gap is **in the regression gate, not in the shipped code**. At HEAD, `_urllib_open` returns every
`HTTPError` as a reply carrying its own status and never re-opens. This audit does not narrow, accept or
re-rule the row; that is the developer's call.

| Threat ID | Category | What is missing | Files searched / probed |
|-----------|----------|-----------------|-------------------------|
| T-30-03 | Elevation of Privilege | The row reads "A redirect silently moves a request off the ruled paths". GT:1101 now enforces this for the **opener**, but nothing enforces it for the **transport's own code**. A test is needed that drives `transport._urllib_open` with `_OPENER` monkeypatched to a fake whose `open` raises `HTTPError` 301/302/303/307/308 with a foreign `Location` (the `_RaisingOpener` pattern at GT:471 already does this for other exceptions). It should assert exactly one `open` call and a reply whose `status` is that 3xx. Demonstrated escape: `request.full_url = exc.headers['Location']; return _urllib_open(request)` in the `HTTPError` branch passes all 30 GT tests, GV's import, allowlist and env/log gates, GT:977, GT:1279 and GT:355. Offline, the second open goes to `https://evil.example.invalid/steal` with the synthetic Bearer header | GT (whole file, 30 tests), GV helpers on the planted copy, `resecure/rs_plant.py`, `fresh_manual_follow.txt`, `probe_gv.txt`, `probe_runtime.py`/`.txt` |

### At first audit (HEAD `5e35a83d22`): three open, kept as recorded

T-30-07 and T-30-09 below are closed at re-audit. T-30-03's first gap, the opener, is closed by GT:1101; the
row stays open for the reason above.

All three are **gaps in the regression gate, not defects in the shipped code**: at HEAD the opener has only
`_NoRedirectHandler` for redirects and a `CERT_REQUIRED` HTTPS context, and the transport has a single
`urllib` call site. Each named test exists and passes, but a plausible one-line regression of exactly the
row's threat passes every test in the transport file and every governance gate. Per CLAUDE.md § Threat
models, a `mitigate` row whose named check does not enforce the claim is not a mitigation. This audit does
not narrow, accept or re-rule them; that is the developer's call.

| Threat ID | Category | What is missing | Files searched / probed |
|-----------|----------|-----------------|-------------------------|
| T-30-03 | Elevation of Privilege | A test that fails when the built `_OPENER` would follow a redirect: e.g. assert no handler in `_OPENER.handlers` (or `handle_error["http"][301..308]`) is a stdlib `HTTPRedirectHandler` other than `_NoRedirectHandler`, or behaviourally drive a 301 through `_OPENER.error(...)` with `open` stubbed and assert it is not followed. Review IN-02 named this in round 1 and it was left Info; the probe shows the escape forwards the Bearer header to a foreign host | GT (whole file, 27 tests), FIX-6 backstop, `probe_t30_03.py`, `plant_redirect.txt` |
| T-30-07 | Tampering | A check that the `_OPENER`'s HTTPS handler(s) carry a verifying context (`verify_mode == CERT_REQUIRED`, `check_hostname`), or an AST ban that also covers `ssl`/`SSLContext`/`HTTPSHandler` and a `context=` keyword, not only bare names | GT:977 and whole file, GV import/env gates, `probe_t30_07.py`, `plant_tls.txt` |
| T-30-09 | Tampering | A check that the transport has no network call other than `_OPENER.open` in `_urllib_open`: e.g. ban `urlopen`, any `build_opener` outside the one `_OPENER` assignment, and any `.open(` whose receiver is not `_OPENER`; or pin the `urllib` attributes the transport may read, as GV already does for `hayes_verify` attributes | GT:355 and whole file, GV:617/:668/:538, `grep urlopen tests/` (0 hits), `probe_t30_09.py`, `plant_site.txt` |

---

## Accepted Risks Log

Each rationale is quoted from its plan's threat register. The acceptances were written by the planner; this
audit records them as planned and neither widens nor re-rules any of them.

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-30-01 | T-30-14 | A command runs against the shadowing sibling worktree (T-1-28). Every command spells `./.venv/Scripts/python.exe` and the guard hook denies bare `python`; no in-repository test scans commands, and adding one is outside the transport's scope | Planner (30-01-PLAN.md) | 2026-09-28 |
| AR-30-02 | T-30-15 | An unbounded response body exhausts memory during the one live run. The run is one read-only acquisition of a single small repository, started by the developer; a body-size cap is not required by any TRANSPORT requirement and no test can exercise the real server | Planner (30-01-PLAN.md) | 2026-09-28 |
| AR-30-03 | T-30-16 | A configured HTTPS proxy sees the request. "urllib honours proxy environment variables in the developer's own shell; the developer controls that environment (CLAUDE.md § Scope amendment, 'Who starts it'), and TLS protects the header end to end." **Audit note:** since WR-07 the opener is built with `ProxyHandler({})` and reads no proxy setting, so the accepted exposure is now narrower than the rationale describes. The FIX-6 backstop's stated limits (shared-state monkeypatching, name-based proxy predicate, no RED for the real-module half) bound that later hardening, not this acceptance. The rationale's "TLS protects the header" depends on T-30-07, which is open. *(Re-audit, `a1b3de47e2`: T-30-07 is now closed by GT:1168, subject to the call-time residual limit recorded in § Re-audit. The acceptance itself is unchanged and not re-ruled.)* *(Re-audit 2, `4eec0016c4`: the call-time residual is now enforced by GT:1713. The acceptance is still unchanged.)* | Planner (30-01-PLAN.md) | 2026-09-28 |
| AR-30-04 | T-30-24 | The first-level gate misses a transitive reach through a `hayes_verify` import. Every non-transport demo1b source module reaches network capability only through `demo1b_github_transport` (pinned by T-30-19's allowlist rows) or local git through `demo1a_git_reader` (30-07, disclosed); the netblock covers every in-process socket regardless of import path | Planner (30-02-PLAN.md) | 2026-09-28 |
| AR-30-05 | T-30-33 | The real repository id is unknown until Phase 31. The registration requires an explicit positive `int`; the fixture's `999999999` is synthetic and marked so; Phase 31 obtains the real id from the developer, since no agent may call the API in this milestone before the go/no-go | Planner (30-03-PLAN.md) | 2026-09-28 |
| AR-30-06 | T-30-44 | CTRL-022's vulnerability-alerts flag may be absent from the metadata response. D30-03 rules the endpoint and records the disclosure; PP:143 pins that the record is still produced, and the control may resolve UNSUPPORTED downstream by design | Planner (30-04-PLAN.md) | 2026-09-28 |
| AR-30-07 | T-30-53 | A race replaces a directory with a link between the check and the write. The run is one process in the developer's own session writing under a directory it created; the exclusive-create open refuses a pre-existing file, and no test can exercise a concurrent attacker in this phase | Planner (30-05-PLAN.md) | 2026-09-28 |
| AR-30-08 | T-30-73 | The transitive import of `demo1a_git_reader`/`demo1a_run_entrypoint` brings a local git subprocess into the run. Local `git` reads of this repository's own history are the Phase 23 gate's and `hayes_commit`'s existing, certified mechanism; they open no network connection; D30-07's gate is first-level by design and the netblock covers every in-process socket. (Review IN-03 is the same bound, Info) | Planner (30-07-PLAN.md) | 2026-09-28 |
| AR-30-09 | T-30-80 | The long DEMO-0 run is lost when the executor's turn ends. P30-H6 procedure (run_in_background, log in the scratchpad, wait for the summary line); no in-repository test can observe the executor's process lifetime | Planner (30-08-PLAN.md) | 2026-09-28 |

*Accepted risks do not resurface in future audit runs.*

---

## Review and fix history, as it bears on the register

- **Checks renamed, moved or changed after planning.** No named check was renamed or moved: all 92 distinct
  file::function pairs resolve at HEAD. Two named checks changed meaning. LR:434 (T-30-67) was vacuous until CR-01, and
  LR:1510 (T-30-69) could not see in-place rewrites until CR-02. Both rows are enforced by the current
  checks; the evidence above is from reading them at HEAD. Every other fix added tests beside the named
  ones; per 30-VERIFICATION.md, `git diff -U0 b550280477 HEAD -- tests` shows 0 removed lines.
- **Fixes that strengthened rows:** CR-03 → T-30-35; CR-04 and WR-06 → T-30-36; CR-05 → T-30-26; WR-01,
  R2-WR-01/-02, P30R3-WR-02/-04/-06 and P30R4-WR-01 → T-30-67; WR-02 → T-30-08 (malformed commit classified);
  WR-03 → T-30-50; WR-04, P30R3-WR-01 and P30R3-IN-01 → T-30-68; WR-05 → T-30-31; WR-07 → T-30-16
  (exposure narrowed).
- **Developer rulings consulted, not re-ruled.** DI-30-R2-01 (raising finish clock → no package; ruling 1
  narrowed by DI-30-R4-01 P30R3-WR-03 to the no-earlier-refusal case), DI-30-SUITE-01 (token-shaped test
  strings built at runtime; credential sweep green in the orchestrator's post-fix suite), DI-30-R4-01 (four
  rulings incl. "Confirm all 9"), D30-11 (T-30-70). None of these is re-adjudicated here.

## Residuals from 30-VERIFICATION.md, checked against the register

| Residual | Rows touched | Leaves a row unenforced? |
|---|---|---|
| P30R5-IN-02: the `except Exception: pass` around the P30R4-WR-01 append (`demo1b_evidence_acquisition.py:1220-1239`, read at HEAD) | T-30-67 | **No.** The fallback only drops the extra stage-code limitation. `classification_failure` is already set, so `_record_late_failure` still empties the results and records `RUN_UNCLASSIFIED_FAILURE`, and the exit code stays non-zero. Failure is never read as absence and never crashes. It is silent about which stage code applied, an unruled developer decision |
| Malformed (non-raising) finish instant → exit 10 overriding an earlier stage's exit code (`:1288-1299`) | T-30-67, T-30-68 | **No.** The branch writes no package and returns a non-zero code, keeping the earlier stage code as `stage_refusal`. The exit-code precedence is outside DI-30-R4-01's wording and is unruled; no row's invariant depends on it. Separately, **no test drives this branch** (the only `RUN_CLOCK_INVALID` test, LR:1445, uses a malformed *start* instant). If the branch were removed, the `None` instant would fail the live schema at write, so "writes nothing" would still hold by the writer (T-30-49). Recorded as a coverage note, not an open row |
| FIX-6 behavioural proxy backstop: its stated limits (misses shared-state plants on `OpenerDirector`/`build_opener`/`ProxyHandler`; no RED for the real-module half; name-based proxy predicate) | T-30-16 (accept); T-30-03, T-30-07 | **Not for the proxy row:** T-30-16 is `accept`, and the backstop is hardening beyond it. **But** the backstop's design, a reference built from the one plain `_OPENER` assignment, is also why it cannot catch T-30-03's and T-30-07's plants: both sit *in* that assignment. It gives no cover to those rows. *(Re-audit: GT:1101 and GT:1168 check against fixed expectations and do not build a reference from the source, so this blind spot no longer bears on T-30-07, or on the opener half of T-30-03. In the `sec_plant.py` "both" shape the FIX-6 backstop still passes both plants.)* |
| IN-01 (RESP-10000 overflow) | T-30-50 | No. Replay exhausts, and the replayed run is refused (exit 13). Unreachable at 10 GETs per run |
| IN-02 (redirect handler absence unpinned) | T-30-03 | **Yes.** Demonstrated above; T-30-03 is open. *(Re-audit: IN-02 itself is now pinned by GT:1101. T-30-03 stays open on the separate code-level follow in `_urllib_open`; see § Open threats)* *(Re-audit 2: GT:1632 now drives `_urllib_open` with a foreign-host 3xx. T-30-03 stays open on the same-host follow form)* |
| IN-03 (import row exact at attribute level, not capability) | T-30-19, T-30-72 | No. Accepted as T-30-73 (AR-30-08) |
| IN-04 / R2-IN-03 (mutant P4 survives, stricter not weaker) | T-30-36 | No |
| IN-05 (`missing_paths` rests on a tree listing not bound to its SHA; undisclosed in the module) | T-30-36 | No for the row's named classes (rate limit, 403, 404, truncation). It is a trust-in-GitHub assumption with no mitigation and no accept entry; a developer may wish to register it |
| R2-IN-02 (retention failure inside a provider coded as provider-unavailable; the platform provider keeps fetching) | T-30-46, T-30-65 | No. Fail-loud: exit 13 names `RetainedWriteRefusedError` (LR:614), and replay refuses the gapped set |
| P30R4-IN-01, P30R4-IN-02, P30R4-IN-04, the non-dict-profile no-package shape, FIX-6 "exec in proxy test" ruling scope, no review round after FIX-6 | none directly | No threat row depends on them. They are operator-diagnosability or test-hygiene items, recorded in 30-VERIFICATION.md as unruled |

## Unregistered Flags

None. Every `## Threat Flags` section in 30-01..30-08-SUMMARY.md reports "None", with its surface mapped to
its own register. The fix rounds added no endpoint, auth path or trust boundary. Each change maps to an
existing row (WR-07 → T-30-16, WR-03 → T-30-50, WR-01 → T-30-04/-67, WR-04/P30R3-WR-01 → T-30-68). IN-05 is
noted above as an unregistered trust assumption, not a new attack surface.

---

## Disclosures

Carried forward as disclosures, not threats. None represents an unmitigated Phase 30 threat row.

- **DI-26-01 / DI-26-02** (`V3_0_ACCEPTED_RESIDUAL`) and **DI-28-SUITE-01**'s four: the six failures in the
  orchestrator's `675f0fb21c` full suite. Pre-existing, unrelated to any Phase 30 file or row.
- **DI-30-SUITE-01**: the credential-sweep failures T-5-45/T-5-49 at `f74d60d44f` are gone at `675f0fb21c`
  after the ruled runtime-built token strings (`67c5f42c30`).
- **Scratch mutation probes.** The three open-row demonstrations ran only in scratch copies and in the
  in-memory module of a single pytest process. `git status --porcelain | wc -l` was `265` before and after,
  and `git diff --stat HEAD -- src tests` was empty. The planted-module runs used `-p tests.aa4_suite_netblock`;
  the redirect probe replaced `opener.open` on the instance, so no request was ever constructed for the
  socket layer.
- **Re-audit probes** (`<scratchpad>/resecure/`) followed the same rules. Plants were written only to
  scratch copies and to the in-memory module of one pytest process. `probe_runtime.py` executed planted
  copies as isolated modules, with `_OPENER` replaced by a recording fake or with `open` shadowed on the
  instance. The token was synthetic and built at runtime. Porcelain was `265` before the probes and after them. The only later change is this file's own edit, which makes `266`.
- **Re-audit 2 probes** (`<scratchpad>/resecure2/`) followed the same rules. Plants went only to scratch
  copies (`rs2_planted_*.py`, and `resecure/rs_planted_*.py` rewritten by `rs_plant.py`) and to the
  in-memory module of one pytest process, always with `-p tests.aa4_suite_netblock`. `probe_samehost.py`
  ran in its own process with `socket.create_connection` and `socket.socket.connect` replaced to raise.
  `_OPENER` was a recording fake, and the token was the synthetic test double. The alias-reachable plant
  hit the netblock, which is what failed its tests. Porcelain was `265` before and after the probes, and
  `git diff --stat HEAD -- src tests schemas` was empty.

---

## Re-audit (HEAD `a1b3de47e2`)

**Scope.** This pass re-verifies T-30-03, T-30-07 and T-30-09 after the test-only gap closure. The three
commits are `80596de9a4`, `2d5c528953` and `2d0e9b527c`; the fixer's report is `30-SECURITY-FIX.md`. For each
row the new named test was read in full, and the auditor's original plants were re-run against HEAD. Fresh
plants were then tried, aimed at what each new test might miss. Artifacts are under
`<scratchpad>/resecure/`: `rs_plant.py`, `run_all.sh`, `probe_gv.py`, `probe_runtime.py` and their
`*.txt` logs.

**The 77 previously-closed rows are unaffected.**

- `git diff 5e35a83d22 HEAD -- src schemas` is empty. `git diff --numstat 5e35a83d22 HEAD` gives
  `313 0 tests/test_demo1b_github_transport.py` and `192 0 30-SECURITY-FIX.md`. Removed test lines: `0`.
- The one hunk is inserted after GT:984 (`@@ -984,0 +985,313 @@`), so GT line cites above :984 shift by
  +313. The five affected cites (T-30-04, -05, -06, -10, -79) are annotated in place with their HEAD line.
  No function was renamed.
- Targeted re-run, one process, same 14 files as the first audit, `-p tests.aa4_suite_netblock`:
  **`277 passed in 224.77s`, EXIT=0** (`resecure/targeted.txt`). The first audit ran 274; the three added tests make 277.

**Original plants, re-run at HEAD** (`sec_plant.py`, "both" scope, whole GT file, 30 tests):

| Plant | Result | Failing tests |
|-------|--------|---------------|
| none (control) | 30 passed | none |
| redirect (`HTTPRedirectHandler` in `_OPENER`) | 2 failed | GT:1101 (T-30-03), GT:1279 (`HTTPRedirectHandler` ×2) |
| tls (`HTTPSHandler(context=SSLContext(PROTOCOL_TLS))`) | 2 failed | GT:1168 (T-30-07), GT:1279 (new `ssl` chains) |
| site (appended `urllib.request.urlopen(url)`) | 1 failed | GT:1279 (T-30-09) |

This matches the orchestrator's independent reproduction.

**Fresh plants** (`rs_plant.py`, "both" scope, whole GT file):

| Row | Plant | Result | Caught by |
|-----|-------|--------|-----------|
| T-30-03 | `_Follow(BaseHandler)` with `http_error_30x` re-opening `Location`, added to `_OPENER` | 3 failed | GT:1101, GT:1279, GT:355 |
| T-30-03 | `_NoRedirectHandler.redirect_request` returns `super().redirect_request(...)` | 2 failed | GT:955, GT:1101 |
| T-30-03 | `_urllib_open` hand-follows a 3xx by building a new `Request(Location, headers=…)` | 2 failed | GT:1279 (`Request` ×3), GT:355 |
| T-30-03 | `_urllib_open` hand-follows a 3xx by reusing the request: `request.full_url = Location; return _urllib_open(request)` | **30 passed** | **nothing** (GV helpers also clean: `probe_gv.txt`) |
| T-30-07 | `urllib.request.ssl._create_default_https_context = …_create_unverified_context` before `_OPENER` is built | 3 failed | GT:1168 (`CERT_NONE`), GT:977, GT:1279 |
| T-30-07 | call-time rewrite in `_urllib_open`: each HTTPS handler's `_context = type(_context)(17)` | **30 passed** | nothing. At rest the context is `CERT_REQUIRED`/`True`; after one call it is `CERT_NONE`/`False` (`probe_runtime.txt`) |
| T-30-09 | `_SEND = _OPENER.open` plus a second function calling `_SEND(url)` | **30 passed** | nothing |
| T-30-09 | second function calling `_OPENER._open(request)` | **30 passed** | nothing |
| T-30-09 | second function calling `getattr(_OPENER, "open")(url)` | **30 passed** | nothing |

The first `calltime_ctx` run failed GT:455 only by accident: the plant touched `.handlers` on that
test's fake opener. The guarded re-run (`fresh2_calltime_ctx.txt`) is the recorded result.

**How the escapes were weighed.** The standard is the one the first audit opened these rows under. A
plausible regression, written the ordinary way, of exactly the row's threat must fail a named test. A form
that gets past a check only by aliasing, reflection, a private attribute or a magic constant is recorded as
a limit of static and at-rest checking. It does not leave the row unenforced, because every ordinary way to
write the same regression is caught. This is the auditor's classification. It does not accept or narrow
any row.

- **T-30-03: OPEN.** The escape uses only public API. `Request.full_url` is a documented settable property,
  and a recursive call to the module's own call site is ordinary code. The escape is exactly the row's
  threat: a redirect silently moves the request off the ruled paths. Offline, it sends the synthetic Bearer
  header to `https://evil.example.invalid/steal`. GT:1101 is sound for the opener but cannot see transport
  code. No test drives `_urllib_open` with a 3xx.
- **T-30-07: CLOSED.** GT:1168 enforces the row against every ordinary idiom tried: `context=`,
  `_create_unverified_context`, a swapped default factory, `check_hostname`/`verify_mode`/`CERT_NONE` (GT:977)
  and any new `urllib.request.ssl.*` reach (GT:1279). The one escape rewrites the private `_context` at call
  time with the numeric constant `17` (`PROTOCOL_TLS_SERVER`). It is recorded as a limit of at-rest
  inspection.
- **T-30-09: CLOSED.** GT:1279 enforces the row against every ordinary idiom: `urlopen`,
  `build_opener().open`, a second `_OPENER.open`, a new `Request`, and any new `urllib` chain, including
  `urllib.request.http`/`socket`/`ssl`. The GV import allowlist blocks new imports. The three escapes are
  all indirection. They are the fixer's stated residual limit 2, reproduced.

**The fixer's three stated residual limits.**

1. *T-30-07 cannot see a changed default context (a `None` `_context`).* **Documented limit, and moot on this
   interpreter.** On Python 3.12.10, `HTTPSHandler.__init__` always stores a concrete context built by
   `http.client._create_https_context`, so a swap before the build is visible to GT:1168; the
   `default_ctx` plant is caught. A swap *after* the build does not reach this opener, which passes its own
   context. It does not leave the row unenforced. The related call-time escape above is a separate limit.
2. *T-30-09 is a pinned inventory plus a callee-name list.* **Documented limit.** It was reproduced with
   three indirection forms. It does not leave the row unenforced under the standard above.
3. *The T-30-03 behavioural drive covers only the dispatch path.* **Documented limit for the opener half.**
   Every 3xx `HTTPErrorProcessor` hands on goes through `error(...)`, and GT:1101 also pins the
   `handle_error` table, so a full `open()` drive would add little. This limit does *not* describe the
   open gap. The code-level follow is outside the opener entirely. That gap, not this limit, keeps T-30-03
   open.

**Prior notes kept.** T-30-16's stale rationale (AR-30-03), the untested exit-10 finish-instant branch, IN-05
and every other first-audit note are kept unchanged. Re-audit additions are marked as such.

---

## Re-audit 2 (HEAD `4eec0016c4`)

**Scope.** This pass covers one row, T-30-03. Two related notes are included: the T-30-07 call-time limit,
and the reachability of the T-30-09 indirection plants. It follows the test-only commit `4eec0016c4`, whose
report is `30-SECURITY-FIX.md` § Gap closure 2. GT:1632 and GT:1713 were read in full, along with the helpers
`_RedirectingOpener` (GT:1587) and `_PLANTED_FOLLOWING_URLLIB_OPEN` (GT:1618). The re-audit's plants were
re-run, and fresh redirect-follow plants were tried. Artifacts are under `<scratchpad>/resecure2/`:
`rs_plant2.py`, `run2.sh`, `probe_samehost.py`, `probe_gv2.py`, `summary.txt` and the `*.txt` logs.

**Nothing else moved.**

- `git diff 683f4f51d3 HEAD -- src schemas` is empty. `git diff --numstat 683f4f51d3 HEAD` gives
  `194 0 tests/test_demo1b_github_transport.py` and `100 0 30-SECURITY-FIX.md`, so no test line was removed.
- The one hunk is `@@ -1552,3 +1552,197 @@`. It is inserted after the last existing test, so no GT cite in
  this document shifts.
- The transport file was run once, plain, with `-p tests.aa4_suite_netblock`: **`32 passed`, EXIT=0**
  (`resecure2/plain.txt`).

**Plants.** Each ran over the whole GT file, in "both" scope: the planted scratch copy as
`MODULE_PATH`/`_BEHAVIOURAL_SOURCE_PATH`, plus the in-memory module.

| Row | Plant | Result | Caught by |
|-----|-------|--------|-----------|
| control | none (`rs_plant.py`; `rs_plant2.py`) | 32 passed; 32 passed | n/a |
| T-30-03 | re-audit's escape: reuse the request, `full_url = Location; return _urllib_open(request)` | 1 failed | GT:1632 (second open to `evil.example.invalid` with Bearer) |
| T-30-03 | **fresh:** `HTTPError` branch re-issues through public `github_get(Location, …)` | 1 failed | GT:1632 (`_require_admitted` raises `TRANSPORT_HOST_REFUSED` out of `_urllib_open`) |
| T-30-03 | **fresh:** `_urllib_open` stashes `Location`; `github_get` retries after rewriting `request.full_url` | 1 failed | GT:1632, at its `github_get` half (GT:1670) |
| T-30-03 | **fresh:** follow via `getattr(_OPENER, "open")(request)` in the `HTTPError` branch | 1 failed | GT:1632 |
| T-30-03 | **fresh:** iterative `for _hop in range(5)` follow, no recursion | 1 failed | GT:1632 |
| T-30-03 | **fresh:** same follow, but only when `Location.startswith(API_BASE_URL + "/")` | **32 passed** | **nothing** (GV helpers and GT:1279 also clean: `probe_gv2.txt`) |
| T-30-07 | call-time `_context = type(_context)(17)` in `_urllib_open` | 1 failed | GT:1713 |
| T-30-09 | appended, uncalled `_SEND = _OPENER.open` / `_OPENER._open` / `getattr(_OPENER, "open")` sites | 32 passed each | nothing (unreachable, as recorded) |
| T-30-09 | **fresh, reachable:** module `_SEND = _OPENER.open`, called in `github_get` before admission | 11 failed | netblock, via GT:51, the scheme/host refusals, GT:1101, GT:1632, GT:1713 and others |

All failures were read, not only counted. Each fails for the planted behaviour: an extra recorded call, a
refusal, a `CERT_NONE` context or a netblocked socket. None is a harness artefact.

**Same-host probe** (`probe_samehost.py`, in-memory, recording fake opener, sockets blocked):

- `_require_admitted("GET", "https://api.github.com/repos/some-other-owner/private-repo/contents/secrets.env")`
  raises `TRANSPORT_PATH_REFUSED`.
- The shipped `_urllib_open`, given a 302 to that URL, makes 1 call and returns status 302.
- The planted `_urllib_open` makes 2 calls, both carrying `Authorization`, and the second goes to that URL.
  `github_get` returns status 200 and body `b"FOLLOWED"`.

**Verdicts.** The standard is unchanged from § Re-audit. A plausible regression of exactly the row's threat,
written the ordinary way, must fail a named test.

- **T-30-03: OPEN.** GT:1632 is sound for what it drives. It kills five follow forms, including the one the
  re-audit named, and the "Location is foreign" case is fully enforced. But the row reads "A redirect
  silently moves a request off the ruled paths", and the ruled paths are narrower than the host. A follow
  limited to the API host is ordinary code that uses only public API and a module constant. It is also a
  common "safe redirect" idiom. It moves the request to a path the transport's own admission refuses. The
  Bearer token goes with it, and the answer comes back as a silent 200 instead of `Redirected: status=…`.
  No test fails. Under CLAUDE.md § Threat models, the named check does not enforce the claim for this case.
  This audit does not narrow the row to foreign hosts; that would be a developer ruling.
- **T-30-07 call-time limit: now enforced by GT:1713.** The `calltime_ctx` plant fails it and nothing else.
  T-30-07 stays CLOSED. A narrower residual remains: a swap that is restored before `_urllib_open` returns.
  It is private-attribute reflection, recorded as a limit only.
- **T-30-09: CLOSED, judgement kept.** The fixer's three indirection plants still pass, and each sits in
  an appended function that nothing calls. Two reachable indirection plants were both caught
  behaviourally. GT:1279 does not see either one statically. No plant showed a reachable, uncaught call
  path.

---

## Re-audit 3 (HEAD `81bc41c22c`)

**Scope.** This pass covers one row, T-30-03. It follows the test-only commit `81bc41c22c`. GT:1804 was read
in full, along with its helpers: `_SAME_HOST_REDIRECT_TARGETS` (GT:1754), `_LocatedRedirectingOpener`
(GT:1760) and `_PLANTED_SAME_HOST_FOLLOW` (GT:1787). So were the helpers it inherits, `_RedirectHeaders`
(GT:1560) and `_RedirectingOpener` (GT:1587). Every earlier T-30-03 plant was re-run, and fresh follow forms
were tried. Artifacts are under `<scratchpad>/resecure3/`: `rs_plant3.py`, `run3.sh`, `probe_realmsg.py`,
`probe_gv3.py`, `summary.txt` and the `*.txt` logs. The earlier harnesses (`secfix/secfix_plant.py`,
`resecure/rs_plant.py`, `resecure2/rs_plant2.py`) were re-run unchanged.

**Nothing else moved.**

- `git diff --quiet 858528e23b HEAD -- src schemas` exits 0.
- `git diff --numstat 858528e23b HEAD` gives `105 0 tests/test_demo1b_github_transport.py`, with zero
  removed lines.
- The one hunk is `@@ -1746,3 +1746,108 @@`. It is appended after the last existing test, so no GT cite in
  this document shifts.
- The transport file was run once, plain, with `-p tests.aa4_suite_netblock`: **`33 passed`, EXIT=0**
  (`resecure3/plain.txt`).

**Earlier plants, re-run at HEAD.** Each ran over the whole GT file, in "both" scope. The three
controls (`sf_none`, `rs_none`, `rs2_none`) each gave 33 passed.

| Plant | Result | Caught by |
|-------|--------|-----------|
| first audit: `HTTPRedirectHandler` on `_OPENER` (`secfix` `redirect`) | 2 failed | GT:1101, GT:1279 |
| re-audit: custom `BaseHandler` follower | 3 failed | GT:355, GT:1101, GT:1279 |
| re-audit: `_NoRedirectHandler` calling `super()` | 2 failed | GT:955, GT:1101 |
| re-audit: `manual_follow` (reuse request, re-enter `_urllib_open`) | 2 failed | GT:1632, GT:1804 |
| re-audit: `manual_follow_newreq` (new `Request`) | 4 failed | GT:355, GT:1279, GT:1632, GT:1804 |
| re-audit 2: `gg_error` (re-issue through `github_get`) | 2 failed | GT:1632, GT:1804 |
| re-audit 2: `caller_retry` (retry in `github_get`) | 2 failed | GT:1632, GT:1804 |
| re-audit 2: `getattr_follow` | 2 failed | GT:1632, GT:1804 |
| re-audit 2: `loop_follow` (iterative) | 2 failed | GT:1632, GT:1804 |
| re-audit 2: `samehost_follow` (`Location` under `API_BASE_URL`) | **1 failed** | **GT:1804 only**: the re-audit 2 escape is closed |

**Fresh plants** (`rs_plant3.py`). Each replaces the `HTTPError` branch of `_urllib_open` with a guarded
follow. Every log shows its `RS3_PLANT=… applied` line, and `rs3_none` gave 33 passed.

| Plant: follow when … | GT result | Real GitHub response triggers it? (`probe_realmsg.txt`) |
|----------------------|-----------|---------------------------------------------------------|
| `exc.code in 3xx and "Location" in exc.headers` (`in_follow`) | **33 passed** | **Yes.** `HTTPMessage.__contains__` is case-insensitive, so this follows whatever the wire case. The stand-in's `dict.__contains__` looks for `"Location"` among lowercase keys and says `False` |
| JSON body `url` of a 3xx (`body_url_follow`) | **33 passed** | **Yes.** GitHub's moved-repository 301 body carries `url`; the stand-in's body is `b""` |
| an exact-case `Location` key in `exc.headers.items()` (`items_exact_follow`) | 33 passed | Only if the wire spells it `Location`. It follows on that probe case, and not on the lowercase-wire case |
| reason phrase is `Moved Permanently`/`Found`/… (`reason_follow`) | 33 passed | Yes over HTTP/1.1. The stand-in's reason is `"Moved"` |
| relative `Location` (`/…`), joined onto `API_BASE_URL` (`relative_follow`) | 33 passed | Only if GitHub sent a relative `Location` |
| `Location` is `http://api.github.com/…` (`http_only_follow`) | 33 passed | Only if GitHub redirected an API call to plain http |
| `exc.code == 300` (`code300_follow`) | 33 passed | Only if GitHub answered 300 |
| a `Content-Location` header (`content_location_follow`) | 33 passed | Only if GitHub sent `Content-Location` on a 3xx |
| `Location`'s host is `api.github.com`, any scheme (`anyscheme_host_follow`) | 1 failed | caught by GT:1804 |
| `exc.code == 301` only (`code301_follow`) | 2 failed | caught by GT:1632 and GT:1804 |

`probe_gv3.txt`: every fresh copy is clean under GV `_offending_targets` (only `urllib`, as shipped),
`_module_import_problems`, the env/log ban, GT:977's banned TLS names and GT:1279's `_second_call_site_problems`.

**Real-shape probe** (`probe_realmsg.py`; no pytest, sockets blocked, nothing sent). The HTTPError is
raised by the stdlib itself. The opener is `build_opener(ProxyHandler({}), transport._NoRedirectHandler,
Canned)`, and `Canned.https_open` returns a canned `addinfourl` carrying a real `http.client.HTTPMessage`.
The 3xx then passes through the stdlib `HTTPErrorProcessor`, the shipped `_NoRedirectHandler` (which
declines) and `HTTPDefaultErrorHandler`. The case is a GitHub-shaped 301 with `Location:
https://api.github.com/repositories/99999999` and GitHub's JSON body carrying `url`:

- The shipped `_urllib_open` makes 1 open and returns 301 (`Redirected: status=301`).
- `in_follow`, `body_url_follow`, `items_exact_follow` and `reason_follow` each make 2 opens. Both carry
  `Authorization`, and the second goes to `/repositories/99999999`. `github_get` returns status 200 and
  body `FOLLOWED`, and `classify_response` is `None`. The redirect is invisible to every caller.
- `_require_admitted("GET", "https://api.github.com/repositories/99999999")` raises
  `TRANSPORT_PATH_REFUSED`.

**Retry above the transport** (same probe). It is bounded, and is not this row's escape. `Location` is not in
`RECORDED_HEADER_NAMES`, which GT:1395 pins, so a provider never sees it. A provider that parsed the
retained 3xx body's `url`, or used any other URL, and re-issued it through `fetch` goes through
`github_get` → `_require_admitted` first. Both the moved URL and the off-path URL were refused
`TRANSPORT_PATH_REFUSED`, with **0 new opens**. That refusal is the scheme/host/path admission enforced by
GT:68/89/109, and T-30-02 is closed. A provider cannot reach a second network path; T-30-09 and the GV
import allowlist cover that. A provider-level follow can therefore only land on a ruled path, which is not
"off the ruled paths".

**Verdicts.** The standard is unchanged from § Re-audit. A plausible regression of exactly the row's threat,
written the ordinary way, must fail a named test.

- **T-30-03: OPEN.** GT:1804 is sound for what it drives. It closes the re-audit 2 escape, and the choice of
  `Location` no longer matters. The open gap is the stand-in's fidelity. GT:1632 and GT:1804 decide "was it
  followed?" over a 3xx that no real server response resembles. The headers are case-sensitive on
  membership and iteration, the body is empty and the reason is `Moved`. A follow gated on the headers'
  ordinary membership test, `"Location" in exc.headers`, never fires under test, but it fires on every
  real 3xx that has a `Location`. That guard is arguably the most common way to write a guarded follow. It
  sits inside `_urllib_open`, the module the row is about. It needs no condition a real GitHub response
  lacks. It moves the Bearer request to a path the transport's own admission refuses, and returns a
  silent 200. No test fails. Under CLAUDE.md § Threat models, the named check does not enforce the claim
  for this case. The `body_url_follow` escape has the same root cause, since GitHub's 301 body does
  carry `url`.
- **Recorded as limits, not as the reason the row is open.** Four fresh plants follow only on conditions
  that, to this auditor's knowledge, the GitHub REST API does not produce for these endpoints: a relative
  `Location`, an `http://` `Location`, a 300, or a `Content-Location`. `items_exact_follow` depends on
  the wire case, and `reason_follow` is gated on reason text; both are contrived idioms. None of this could
  be confirmed against the live API here (no network), so it is stated as knowledge, not evidence. If the
  fidelity gap above is fixed with a real `HTTPMessage`, a canonical `Location` and a real reason phrase,
  `items_exact_follow` and `reason_follow` are caught as well. The other four would still pass. They are
  not the reason this row is open. They would become the row's threat only if GitHub could emit such a
  3xx, which is a developer judgement, not an audit ruling.
- No row is accepted, narrowed or re-ruled here.

---

## Re-audit 4 (HEAD `c87bc068a8`)

**Scope and authority.** This pass covers one row, T-30-03. It is the re-audit named by the developer ruling
in deferred-items.md § DI-30-SEC-01, whose verbatim selection is "Realistic-3xx test, then re-audit
(Recommended)". It follows the test-only commit `c87bc068a8`, recorded in `30-SECURITY-FIX.md` § Gap
closure 3.

Artifacts are under `<scratchpad>/resecure4/`: `rs_plant4.py`, `run4.sh`, `summary.txt`,
`probe_httpresponse.py`/`.txt` and the `*.txt` logs. The earlier harnesses were re-run unchanged:
`secfix/secfix_plant.py`, `resecure/rs_plant.py`, `resecure2/rs_plant2.py` and `resecure3/rs_plant3.py`.
There was no network, no live run and no real token. Sockets were blocked in every run: pytest used
`-p tests.aa4_suite_netblock`, and the probe patched `socket.create_connection` and `socket.socket.connect`.

**Nothing else moved.**

- `git diff --quiet a025e0ba45 HEAD -- src schemas` exits 0.
- `git diff a025e0ba45 HEAD` touches three files: `30-SECURITY-FIX.md` (+105), `deferred-items.md` (+15) and
  `tests/test_demo1b_github_transport.py` (+237, zero removed lines).
- The one test hunk is `@@ -1851,3 +1851,240 @@`. It is appended after the last existing test, so no GT cite
  in this document shifts.
- The transport file was run once, plain, with `-p tests.aa4_suite_netblock`: **`34 passed`, EXIT=0**
  (`resecure4/plain.txt`).

**1. Is GT:1994's 3xx real-shaped, and does it go through the real opener? Yes, for what the ruling
named.** The test was read in full, together with its helpers (GT:1864-1992).

- **Header message type.** The header block is parsed by the stdlib's own `http.client.parse_headers`
  (`_stdlib_parse_headers`, GT:1895). The test asserts that the resulting type is `HTTPMessage`, that
  `"Location" in parsed` holds, and that `_RedirectHeaders` fails the same membership test. It also asserts
  that every canned reply's `header_types` is that class.
- **Canonical `Location`.** `Location` is sent in canonical case (GT:1917). The block also carries GitHub's
  usual REST headers, including `X-GitHub-Request-Id` and the rate-limit headers.
- **Body.** The body is GitHub's JSON: `message`, `url` (the `Location`) and `documentation_url`.
- **Reason phrases.** They are the real ones for 301/302/303/307/308 (GT:1864). They are set as
  `response.msg`, which `HTTPErrorProcessor` passes on as the `HTTPError` reason.
- **Real opener and chain.** The replacement is an instance attribute on the one real `HTTPSHandler` of
  `transport._OPENER`. The test first asserts that there is exactly one such handler, that its type is
  exactly `HTTPSHandler`, that it has no instance `https_open`, and that `_NoRedirectHandler` is installed.
  `OpenerDirector._call_chain` looks the method up at call time. So `ProxyHandler({})`,
  `_NoRedirectHandler`, `HTTPErrorProcessor` and `HTTPDefaultErrorHandler` are the shipped ones, and the
  `HTTPError` that `_urllib_open` catches is raised by the stdlib. `canned.calls == [expected_call]` proves
  that the chain reached the canned method. `monkeypatch.undo()` is followed by a check that the instance
  attribute is gone.
- **Coverage.** There are 30 drives: 3 `Location`s × 5 codes × (`_urllib_open`, `github_get`). Each
  asserts exactly one open, to `repository_url()` with the Bearer and the timeout. Each also asserts the
  full `RawReply`/`TransportResponse` (the 3xx status, GitHub's body, the filtered headers) and
  `Redirected: status=N`.
- **Positive control.** The re-audit 3 `"Location" in exc.headers` follow is exec'd over the same chain. It
  makes a second, Bearer-carrying open to the `Location` for all five codes, and to the foreign host.
- **One fidelity divergence remains.** The canned `https_open` returns a `urllib.response.addinfourl`. The
  real `HTTPSHandler.do_open` returns an `http.client.HTTPResponse`, so `exc.fp` has a different type
  under test than live. `probe_httpresponse.txt` builds a genuine `HTTPResponse` from raw wire bytes over
  the same real `_OPENER`. The resulting real `HTTPError` has `exc.fp` of type `HTTPResponse`,
  `getheader` present, an `HTTPMessage` for the headers, the reason `Moved Permanently`, and `exc.url`
  equal to the request URL. Everything the test canned matches this except `type(exc.fp)` and its
  `HTTPResponse`-only attributes: `getheader`, `getheaders`, `reason` and `version`. The ruling's list
  (a real `HTTPMessage`, a canonical `Location`, a JSON body with `url`, each of the five codes) is met in
  full. The `exc.fp` type was not on that list.

**2. Plants.** Each plant ran over the whole GT file in "both" scope, and every log shows its `…applied`
line. Six controls each gave 34 passed: `plain`, `sf_none`, `rs_none`, `rs2_none`, `rs3_none` and
`rs4_none`.

Earlier plants, re-run at HEAD. Every one still fails, and GT:1994 is among the failing tests in each:

| Plant | Result | GT:1994 fails? |
|-------|--------|----------------|
| `secfix` `redirect` (`HTTPRedirectHandler` on `_OPENER`) | 3 failed | yes |
| `rs` `manual_follow` / `manual_follow_newreq` / `follower` / `noredir_super` | 3 / 5 / 4 / 3 failed | yes, all four |
| `rs2` `gg_error` / `caller_retry` / `getattr_follow` / `loop_follow` / `samehost_follow` | 3 / 3 / 3 / 3 / 2 failed | yes, all five |
| `rs3` `in_follow` / `items_exact_follow` / `body_url_follow` / `reason_follow` (the re-audit 3 escapes) | **1 failed each** | **yes: GT:1994 alone kills them** |
| `rs3` `anyscheme_host_follow` / `code301_follow` | 2 / 3 failed | yes |
| `rs3` `relative_follow` / `http_only_follow` / `code300_follow` / `content_location_follow` | **34 passed** | no; see 3 below |

Fresh plants (`rs_plant4.py`). Each replaces the `HTTPError` branch of `_urllib_open` with a guarded
follow. The last column is taken from `probe_httpresponse.txt`, which uses a genuine `HTTPResponse` over
the real `_OPENER`, the 301 to `/repositories/99999999`, and both wire casings.

| Plant: follow when … | GT result | Real GitHub 3xx triggers it? |
|----------------------|-----------|------------------------------|
| `exc.headers.get_all('Location')` (`get_all_follow`) | 3 failed (GT:1632, GT:1804, GT:1994) | yes: caught |
| body read via `exc.fp.read()`, JSON `message` a reason phrase, follow `url` (`fp_read_json_follow`) | 1 failed (GT:1994) | yes: caught |
| `exc.geturl() == request.full_url` and a `Location` (`exc_url_follow`) | 3 failed | yes: caught |
| `X-GitHub-Request-Id` present and a `Location` (`request_id_follow`) | 3 failed | yes: caught |
| `get_content_type() == 'application/json'` (`content_type_follow`) | 3 failed | yes: caught |
| `300 <= exc.status < 400 and exc.msg` (`status_msg_follow`) | 3 failed | yes: caught |
| `exc.info()['Location']` (`info_follow`) | 3 failed | yes: caught |
| body contains `follow-redirects` (the `documentation_url`) (`doc_url_follow`) | 1 failed (GT:1994) | yes: caught |
| unguarded `exc.fp.getheader('Location')` (`fp_getheader_raw_follow`) | 3 failed (an `AttributeError` on `addinfourl`) | yes: caught |
| exact-case **lowercase** `location` key in `items()` (`items_lower_follow`) | 2 failed (GT:1632, GT:1804; GT:1994 passes) | only if the wire sends lowercase. Caught, because the older stand-in holds lowercase keys and GT:1994 holds canonical ones, so either casing is covered |
| **`hasattr(exc.fp, 'getheader') and exc.fp.getheader('Location')`** (`fp_getheader_follow`) | **34 passed** | **yes, on every real 3xx.** `exc.fp` is always an `HTTPResponse` from the real handler. The probe shows 2 opens, the Bearer on the second, and a 200 `FOLLOWED` |
| **`type(exc.fp).__name__ == 'HTTPResponse'` and a `Location`** (`fp_type_follow`) | **34 passed** | **yes, on every real 3xx**, the same way |
| **`exc.headers.get('Server') == 'GitHub.com'`** and a `Location` (`server_exact_follow`) | **34 passed** | only if GitHub's `Server` value is exactly `GitHub.com`. GT:1994 cans `github.com`. The auditor believes the API sends `GitHub.com`, but that is knowledge, not evidence; it was not checked live |
| **`X-GitHub-Api-Version-Selected` present** and a `Location` (`api_version_selected_follow`) | **34 passed** | only if GitHub sends that header on a 3xx. GT:1994 does not can it. Not checked live |

The probe confirms that the shipped `_urllib_open` makes 1 open and returns the 301 under both wire
casings. `_require_admitted("GET", "https://api.github.com/repositories/99999999")` raises
`TRANSPORT_PATH_REFUSED`, so each escaping follow leaves the ruled paths.

**3. The four re-audit 3 limits, re-stated.** A relative `Location`, an `http://` `Location`, status 300
and `Content-Location` still pass all 34 tests. They stay limits of the row. On this auditor's own evidence
they are **not** shown to be the row's threat for GitHub REST responses. No probe, fixture or document read
in this pass shows the GitHub REST API sending any of them for the four ruled endpoints. Nothing here shows
it cannot, either, because nothing was checked live. Whether GitHub can send such a 3xx is **not an audit
ruling**; it is the developer's judgement.

**4. Verdict.**

- **Standard.** The standard is unchanged from § Re-audit through § Re-audit 3, and it is applied under
  CLAUDE.md § Threat models. A plausible regression of exactly the row's threat, written the ordinary way,
  must fail a named test.
- **T-30-03: CLOSED.** The row is enforced by a named, green test, GT:1994
  `test_a_real_shaped_github_redirect_through_the_real_opener_is_never_followed`, together with GT:955,
  GT:1101, GT:1632 and GT:1804.
  - Every ordinary way of reading a redirect target now fails a named test: `in`, `get`, `[]`, `get_all`,
    `info()`, `items()` in either case, the body's `url` via `exc.read()` or `exc.fp.read()`, the reason,
    the status and the URL.
  - So does every re-audit 3 escape, and every structural follow found in earlier passes.
- **Limits, recorded as escapes for the developer.** Four plants still pass. They are not the ordinary way,
  and none of them is the reason for the verdict:
  - `fp_getheader_follow` and `fp_type_follow` reach past the `HTTPError` into the `HTTPResponse`
    underneath it. Neither needs anything a real GitHub 3xx lacks, and both fire on every real 3xx,
    because the canned `https_open` returns an `addinfourl` where the real handler returns an
    `http.client.HTTPResponse`. If the developer wants that closed, the fix is for the canned
    `https_open` to return a genuine `http.client.HTTPResponse` built over the wire bytes, as
    `probe_httpresponse.py` does. That is a test-only change.
  - `server_exact_follow` and `api_version_selected_follow` gate on incidental header values. Any finite
    fixture leaves some such value out.
  - DI-30-SEC-01 says that if this re-audit "still finds an escape, the orchestrator returns to the
    developer". These are escapes in that literal sense, so they are reported as such. Whether they
    count is the developer's call, not this audit's.
- No row is accepted, narrowed or re-ruled here. The verdict applies the standard every earlier pass used;
  it does not rule on the developer's behalf.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-09-29 | 80 | 77 (mitigate 68/71, accept 9/9) | 3 (T-30-03, T-30-07, T-30-09) | gsd-security-auditor |
| 2026-09-29 (re-audit, HEAD `a1b3de47e2`) | 80 | 79 (mitigate 70/71, accept 9/9) | 1 (T-30-03) | gsd-security-auditor |
| 2026-09-29 (re-audit 2, HEAD `4eec0016c4`) | 80 | 79 (mitigate 70/71, accept 9/9) | 1 (T-30-03, same-host follow) | gsd-security-auditor |
| 2026-09-30 (re-audit 3, HEAD `81bc41c22c`) | 80 | 79 (mitigate 70/71, accept 9/9) | 1 (T-30-03, stand-in fidelity: `"Location" in exc.headers` follow) | gsd-security-auditor |
| 2026-09-30 (re-audit 4, HEAD `c87bc068a8`) | 80 | 80 (mitigate 71/71, accept 9/9) | 0 (T-30-03 closed by GT:1994; 4 contrived escapes recorded as limits for the developer) | gsd-security-auditor |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed (it was 3; at re-audit it is 1; at re-audit 2 it is still 1; at re-audit 3 it is still 1; at re-audit 4 it is 0)
- [x] `status: verified` set in frontmatter (left `draft` through re-audit 3; set at re-audit 4, per the 29-SECURITY.md precedent)

**Approval:** pending. At first audit three `mitigate` rows were open. At re-audit one remains: T-30-03, the
code-level redirect follow. Close it by adding the missing check, or by a developer ruling recorded in the
phase, then re-run the audit.

*(Re-audit 2, HEAD `4eec0016c4`:)* still pending. GT:1632 closes the foreign-host follow. T-30-03 stays open on
a follow restricted to `API_BASE_URL`, which leaves the ruled paths and passes every test (§ Re-audit 2).
`status` stays `draft` and `threats_open` stays `1`. Close the row by adding the missing check, or by a
developer ruling recorded in the phase, then re-run the audit.

*(Re-audit 3, HEAD `81bc41c22c`:)* still pending. GT:1804 closes the same-host follow. T-30-03 stays open on
a follow guarded by `"Location" in exc.headers`, which the redirect drives' `dict`-based header stand-in
cannot trigger but every real 3xx does (§ Re-audit 3). `status` stays `draft` and `threats_open` stays `1`.
Close the row by making the drives' 3xx real-shaped, or by a developer ruling recorded in the phase, then
re-run the audit.

*(Re-audit 4, HEAD `c87bc068a8`:)* all 80 rows are closed. GT:1994 drives the real `_OPENER` and stdlib
chain with GitHub-shaped 3xx replies, and it closes T-30-03 (§ Re-audit 4). `threats_open` is `0` and
`status` is `verified`. Four contrived follow forms still pass. Two of them reach into `exc.fp` as an
`HTTPResponse`, which the canned `addinfourl` is not; two gate on `Server`/`X-GitHub-Api-Version-Selected`
values. They are recorded as limits. Under DI-30-SEC-01 they go to the developer as escapes, and this audit
rules nothing about them.

*(Closure under DI-30-SEC-02, HEAD `85826b746d`, recorded by the orchestrator. It is not a re-audit; the
ruling directs that no further re-audit round is run.)* The developer ruled verbatim "Fix exc.fp type, accept
rest (Recommended)" (deferred-items.md § DI-30-SEC-02, `d516d26caa`).
- **Fix.** Commit `85826b746d` makes GT:1994's canned reply a genuine stdlib `HTTPResponse` parsed from
  GitHub-shaped wire bytes, instead of an `addinfourl`. It replaces 11 lines in place, so GT:1994 does not move.
- **RED, run by the orchestrator** with this audit's `resecure4\rs_plant4.py` harness: control `34 passed`;
  `fp_getheader_follow` `1 failed, 33 passed`, and `fp_type_follow` `1 failed, 33 passed`. Each fails exactly
  `test_a_real_shaped_github_redirect_through_the_real_opener_is_never_followed`.
- **Earlier catches still hold.** The re-audit 3 plants `in_follow`, `items_exact_follow`, `body_url_follow`
  and `reason_follow` each still give `1 failed, 33 passed`.
- **Gates.** demo1b, credential sweep, offline, both lint gates and profile boundaries gave `417 passed`,
  EXIT=0.
- **Accepted by the developer as documented limits of T-30-03**, not by this audit: `server_exact_follow`,
  `api_version_selected_follow`, and the relative-Location, `http://`-Location, status-300 and
  Content-Location follow shapes.

T-30-03 stays CLOSED, and the fp-type escapes are now killed. `threats_open: 0`, `status: verified`.
**Approval:** closed under DI-30-SEC-02.