---
phase: 68-fetch-command-offline-end-to-end
reviewed: 2026-12-02T00:00:00Z
depth: standard
files_reviewed: 4
files_reviewed_list:
  - src/hayes_verify/riskmvp_fetch.py
  - tests/test_riskmvp_fetch.py
  - tests/suite_shards.json
  - tests/test_demo1a_profile_boundaries.py
findings:
  critical: 0
  warning: 2
  info: 8
  total: 10
status: issues_found
---

# Phase 68: Code Review Report

**Reviewed:** 2026-12-02
**Depth:** standard, plus cross-checks against `demo1b_github_transport.py` and its test suite
**Files Reviewed:** 4 (diff `c2ff829173..2404e936d6`, scoped explicitly; no commit-message fallback)
**Status:** issues_found

## Summary

The diff covers the new fetch module (810 lines), its 21-test file, the shard-6 row with its +21 counts, and the 61 -> 62 tripwire bump. I traced each refusal the brief names through the source and the CPython `urllib` handler chain:

- Off-allowlist host, path, scheme or method.
- Redirects.
- A missing, empty or malformed token.
- Error replies and transport exceptions.
- A blob whose size or hash does not match.
- An `--out` that already exists, and its `.partial` sibling.

I found no fail-open path in the shipped code, so there is no Critical. In detail:

- `_require_admitted` runs before the token provider is called and before any `Request` is built.
- The path regexes use `fullmatch` against the whole URL, so the separate host check is redundant.
- `_NoRedirectHandler` returns `None`, so `HTTPDefaultErrorHandler` raises `HTTPError` with the 3xx status, which is then classified `Redirected`.
- `ProxyHandler({})` is dropped by `add_handler`, which also stops the default proxy handler being added.
- No refusal or failure path prints anything server-controlled or token-bearing. `FETCH_FAILED` prints the exception's type name only, read errors are fixed strings, and transport details hold only `method url`.
- An existing `--out` (directory, file or link) is refused before any request. On Windows, `rename` onto an existing path also fails, as a backstop.
- `os.environ` is read exactly once, inside `main()`.
- The module does not import `demo1b_github_transport`.
- A source-level comparison (venv Python, `ast.get_source_segment`) shows every copied transport or read function is either identical to DEMO-1B's or differs only in comments and docstrings.

The defects are in the tests: they do not reach the copied refusal logic.

1. Only one of the copy's roughly eleven read-refusal branches is exercised, and nothing pins the copy to its origin. A one-token mutation of `read_tree`'s truncation check would leave all 21 tests green.
2. The fetch copy did not bring over the Phase 30 audit gates that the DEMO-1B transport carries: TLS is never disabled, and redirects are checked through the opener's real error dispatch. The redirect check in the copy reads the module's own `_OPENER` assignment. Per the comment at `test_demo1b_github_transport.py:985-989`, that is the pattern the Phase 30 audit found blind to plants inside that assignment.

The two small files are correct. `suite_shards.json` gains +21 on both `unsharded_collected` and shard-6 `collected`, which matches the 21 `def test_` functions. The tripwire docstring, the new set entry and `61 -> 62` all match R68-05.

## Warnings

### CR68-WR-01: Most of the copied read-refusal branches are untested and not pinned to their origin, so mutations survive the Phase 68 suite

**File:** `src/hayes_verify/riskmvp_fetch.py:433-516` (`_decode_json_object`, `read_commit`, `read_tree`, `read_blob`), `src/hayes_verify/riskmvp_fetch.py:709-714` (UTF-8 refusal); tests in `tests/test_riskmvp_fetch.py`

**Issue:** The fetch carries its own copies of the DEMO-1B read functions (R68-01). Their refusal branches are the fetch's defence against a bad body. `tests/test_riskmvp_fetch.py` exercises exactly one of them: `TARGET_REF_MOVED: blob content does not hash to its sha` (line 531). None of the following is exercised anywhere in the new file:

- `MalformedBody: not a JSON object` (both arms)
- `TARGET_REF_MOVED: commit sha drift`
- `MalformedBody: commit tree sha`
- `TARGET_REF_MOVED: tree sha drift`
- `PaginationTruncated: tree truncated`
- `MalformedBody: tree entries`
- `TARGET_REF_MOVED: blob sha drift`
- `MalformedBody: blob encoding`
- `MalformedBody: blob content`
- `MalformedBody: blob size` (the body/size mismatch named in the review brief)
- `MalformedBody: blob is not UTF-8`

The DEMO-1B suite tests these strings (`test_demo1b_github_transport.py:1508,1542,1554`), but against `transport.read_*`, not `riskmvp_fetch.read_*`. Unlike `materialise`, which `test_the_materialise_copy_equals_the_verifier_s` pins by source equality, no test pins these copies to their origin. Two examples show the gap:

- Changing `value.get("truncated") is not False` (line 478) to `is True` lets a tree with no `truncated` key through.
- Deleting the `declared_size` comparison (lines 505-507) removes the size check.

Both mutations leave all 21 tests green. Today the copies are behaviourally identical to DEMO-1B (measured), so this is a gap in what the tests can see, not a live defect. It is still the gap the brief asked about: the refusal's presence is asserted in prose, and no Phase 68 test fails if it goes.

**Fix:** Add a source-equality pin, the same shape as the `materialise` test, over the functions that are already byte-identical apart from docstrings and comments. Then add one end-to-end refusal case per remaining branch, driven through `main`, each asserting the exact detail line and an empty parent:
```python
COPIED_FROM_TRANSPORT = ("_decode_json_object", "read_repository", "read_tree", "read_blob",
                         "classify_response", "_require_admitted", "_path_is_ruled",
                         "_host_is_the_api_host", "_scheme_is_https", "_method_is_allowed")

def test_the_transport_copies_equal_the_demo1b_source() -> None:
    for name in COPIED_FROM_TRANSPORT:
        assert _function_segment(riskmvp_fetch.__file__, name) == \
               _function_segment(transport.__file__, name), name
```
`read_commit`, `github_get` and `_require_valid_token` differ from DEMO-1B only in comments, so compare them with comments stripped (`ast.unparse(ast.parse(segment))`) rather than by bytes. Corpus mutations for the end-to-end cases: drop `truncated`; change `size` by 1; set `encoding` to `"utf-8"`; change the commit's `sha`; serve the repository body as a JSON array.

### CR68-WR-02: The copied transport is missing DEMO-1B's TLS and redirect-dispatch audit gates; the redirect check it has reads the module's own `_OPENER` assignment

**File:** `tests/test_riskmvp_fetch.py:913-927`, `tests/test_riskmvp_fetch.py:493`; `src/hayes_verify/riskmvp_fetch.py:369-405`

**Issue:** The DEMO-1B transport is protected by the Phase 30 security-audit tests (T-30-03/07/09):

- `test_tls_verification_is_never_disabled`: an AST gate over `_create_unverified_context`, `CERT_NONE`, `check_hostname`, `verify_mode` and `context`.
- `_redirect_problems` and `_drive_a_redirect`: absolute checks on `opener.handle_error` for every 3xx status, plus a redirect driven through the opener's real `error("https", ...)` dispatch to a foreign host, recording any follow-up request carrying `Authorization`.

The comment at `test_demo1b_github_transport.py:985-989` says these checks deliberately avoid building their expectation from the module's own `_OPENER` assignment, "the audit's redirect and TLS plants sit inside that very assignment". The fetch module has its own `_OPENER` and `_urllib_open`, and none of those gates was carried over. What the fetch suite has instead:

- `_opener_proxy_arguments()` reads the `_OPENER` assignment itself.
- `len(redirects) == 1` counts only `HTTPRedirectHandler` subclasses.
- `redirect_request(...) is None` is called with one code, 302.
- `test_error_replies_are_refused_and_leave_no_set` checks the 302 case by injecting `RawReply(302)` at the opener seam (line 493). It never reaches `_NoRedirectHandler`, `_urllib_open` or `_reply_from_http_error`.

So no test in the suite would catch any of the following:

- `urllib.request.HTTPSHandler(context=ssl._create_unverified_context())` added to `build_opener(...)`.
- `context=` passed to `_OPENER.open`.
- A non-`HTTPRedirectHandler` class that defines `http_error_302` and follows it.
- `_reply_from_http_error` reporting `status=200`.

The R68-01 ruling says a named test proves the fetch "allows nothing the DEMO-1B allowlist refuses". `test_the_fetch_allowlist_only_narrows_the_transport` proves that for URL admission only, not for these transport properties.

**Fix:** Port the Phase 30 checks to target `riskmvp_fetch`, either by parametrising the existing helpers over both modules or by copying them into `test_riskmvp_fetch.py`:
```python
def test_the_fetch_transport_never_disables_tls() -> None:
    assert _names_and_attrs(_module_tree()) & _FORBIDDEN_TLS_NAMES == set()

def test_the_fetch_opener_never_follows_a_redirect(monkeypatch) -> None:
    assert _redirect_problems(riskmvp_fetch._OPENER) == []
    for code in (301, 302, 303, 307, 308):
        outcome, follow_ups = _drive_a_redirect(riskmvp_fetch._OPENER, _a_built_fetch_request(), code)
        assert follow_ups == [] and isinstance(outcome, urllib.error.HTTPError) and outcome.code == code
```
Also add one case that sends an `HTTPError` through `_reply_from_http_error`, and assert the status, filtered headers and body it records.

## Info

### CR68-IN-01: The tree and blob paths are not narrowed to the ruled commit; the ruled summary text is broader than what is enforced

**File:** `src/hayes_verify/riskmvp_fetch.py:229-243`
**Issue:** R68-01's selected-option text reads "allowing only RiskMVP @ 42aa362c on the four API paths". `_commit_is_pinned` narrows only the commit path. `git/trees/<any sha>` and `git/blobs/<any sha>` are admitted for any 40-hex sha, and `test_the_fetch_allowlist_only_narrows_the_transport:872` pins the narrowing to exactly the commit URL. In the command flow, the tree sha comes from the verified commit body and the blob sha from the verified tree, so the happy path is bound, and `test_the_fetch_issues_only_get_requests_on_the_ruled_paths` asserts the exact six URLs. The module docstring (lines 17-18) describes this accurately; the ruling's summary text does not.
**Fix:** Record in the phase record that the transport-level narrowing is commit-only and that tree and blob are bound in the flow. Alternatively, pass the expected tree sha into `read_tree` from the commit read, as now, and add a refusal test for a commit body whose tree sha differs from the recorded one.

### CR68-IN-02: The `value.startswith("--")` argument check is dead code, and the test case meant for it is vacuous

**File:** `src/hayes_verify/riskmvp_fetch.py:771`; `tests/test_riskmvp_fetch.py:758`
**Issue:** The check runs before the absolute-path test, but no absolute path on Windows (drive or UNC) or POSIX (`/`) can start with `--`, so `not Path(value).is_absolute()` alone already refuses every such value. The `value_starting_with_dashes` case (`["--out", "--fixture-dir", ...]`) is refused by the absolute-path test, so it cannot show the `startswith` branch working.
**Fix:** Delete the branch, or keep it and note that it is belt-and-braces with no test that can isolate it.

### CR68-IN-03: The `BINDINGS` slot check in `load_base_manifest` cannot be reached, and the fixture test does not check the detail

**File:** `src/hayes_verify/riskmvp_fetch.py:657-659`; `tests/test_riskmvp_fetch.py:791`
**Issue:** `fixture_corpus_sha256` hashes the canonical serialisation of the whole manifest (`demo3_fixture_run.py:155-157`), and it is pinned to `BASE_FIXTURE_CORPUS_SHA256` first. Any manifest that reaches the slot loop is therefore the pinned corpus, whose slots are correct. The fixture test checks only `lines[:1]`, so it cannot tell "not the expected corpus" apart from "manifest unreadable".
**Fix:** Assert the `detail:` line for each case (`not an absolute directory`, `manifest unreadable`, `not the expected corpus`). Drop the slot loop or comment that it is unreachable.

### CR68-IN-04: A failed cleanup can leave a partial set, and on POSIX the existence check has a race

**File:** `src/hayes_verify/riskmvp_fetch.py:747-749`, `src/hayes_verify/riskmvp_fetch.py:733-744`
**Issue:** `shutil.rmtree(temp, ignore_errors=True)` silently leaves `<out>.partial` behind if removal fails, for example a file held open by antivirus on Windows. That contradicts the module docstring's "no partial set is left". The next run is refused (`FETCH_OUTPUT_REFUSED`), so this fails closed, but no message says why. Separately, `_output_problem` runs before the work and `Path.rename` runs at the end. On POSIX, `rename(dir, existing_empty_dir)` succeeds, so an empty `--out` created in between would be replaced silently. Windows `os.rename` refuses, which is the measured platform.
**Fix:** After the `finally`, if `temp` still exists, report it, for example by raising `FetchRefusedError(FETCH_OUTPUT_REFUSED, detail="temp sibling not removed")` on the failure path. If POSIX matters, use `os.mkdir(out)` plus per-file moves, or `renameat2(RENAME_NOREPLACE)`.

### CR68-IN-05: `--out` has no protected-directory refusal

**File:** `src/hayes_verify/riskmvp_fetch.py:663-672`
**Issue:** `demo3_fixture_run` refuses output roots under `PROTECTED_DIRECTORY_NAMES = ("evidence", "generated")`. The fetch accepts any absolute new path, including under `evidence/` or the committed fixture directory, and CLAUDE.md § Scope forbids evidence promotion. The command cannot run this milestone anyway.
**Fix:** Refuse an `--out` whose path, resolved against the repository root, falls under `evidence/` or `generated/`, or record this as accepted.

### CR68-IN-06: Redundant `out.is_junction()`, which needs 3.12 while the project declares 3.11

**File:** `src/hayes_verify/riskmvp_fetch.py:666`
**Issue:** `os.path.lexists` is already true for a junction, so the `or out.is_junction()` only runs when the path does not exist, and then always returns False. `Path.is_junction` was added in Python 3.12, but `pyproject.toml:10` declares `requires-python = ">=3.11"`. On 3.11, every run with a fresh `--out` would raise `AttributeError` and report `FETCH_FAILED`. The same pattern already exists in `demo3_fixture_run.py:663` and other modules, and the venv is 3.12.10.
**Fix:** Use `if os.path.lexists(out): return FETCH_OUTPUT_EXISTS`.

### CR68-IN-07: The module docstring says the checks run "before the token is read", but `main()` reads the environment first

**File:** `src/hayes_verify/riskmvp_fetch.py:18-19`, `src/hayes_verify/riskmvp_fetch.py:795`
**Issue:** `main()` reads `os.environ` before any URL is checked. The checks precede the token provider call, not the environment read. The behaviour is correct; the wording is not.
**Fix:** "…before any request is built, and before the token provider is called."

### CR68-IN-08: The shard-6 `seconds` value was not re-measured after adding the file

**File:** `tests/suite_shards.json:351`
**Issue:** `collected` rose by 21 (3432 -> 3453), but `seconds` stays at 2923.06 under `"measured": true`, although the new file includes a full offline run-service seal (`test_the_fetch_output_seals_offline_through_the_run_service`).
**Fix:** Re-measure at the next full-suite run, or record that the field is stale.

---

_Reviewed: 2026-12-02_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard (+ cross-module comparison with demo1b_github_transport)_
