---
phase: 68-fetch-command-offline-end-to-end
verified: 2026-12-02T00:00:00Z
status: passed
score: 5/5 must-haves verified
overrides_applied: 0
deferred:
  - truth: "SC5 over the whole governed suite (outcome changes outside the 77-file Phase 68 set)"
    addressed_in: "Phase 69"
    evidence: "Phase 69 SC3: 'The full governed suite has run once more ... A written record compares it with the Phase 65 baseline, and every outcome change is named by a v6.6 plan, covered by a DOUT-01 or DRED-01 ruling, or ruled per test by the developer.' (milestone start ruling Q8: full suite at the end only)"
carried_warnings:
  - id: CR68-WR-01
    summary: "Read-refusal checks in the copied transport are untested and unpinned"
    defeats_sc: false
  - id: CR68-WR-02
    summary: "The fetch transport has no TLS-never-disabled gate, and no redirect test runs through the real opener dispatch"
    defeats_sc: false
  disposition: "Agent pick (not a ruling): carried, with no repair in Phase 68. Both are surfaced verbatim in the Phase 69 go/no-go packet, so the developer weighs them at the blocking checkpoint."
---

# Phase 68: Fetch Command & Offline End to End -- Verification Report

**Phase Goal:** A new fetch command, whose prefix is not `run_service_*`, fetches RiskMVP at `42aa362c` over
read-only GitHub (GET only, an allowlist of that repository and commit, the token read from the developer's
environment) and writes a retained set in the exact form `--retained-set` accepts (Q5). It is built and proven
only against a recorded opener; no test reaches the network. The 2.0.3-pinned run service then consumes that
retained set and produces a sealed terminal record and assessment package offline, end to end, stating its
evidence source as recorded, not live (Q1).
**Verified:** 2026-12-02
**Status:** passed (with two carried review warnings, disclosed below; neither defeats an SC as written)
**Re-verification:** No -- initial verification

Method: inspection of `src/hayes_verify/riskmvp_fetch.py` (810 lines) and `tests/test_riskmvp_fetch.py` (1075 lines,
21 `def test_`), read-only git (`diff --quiet`, `show`, `log`, `rev-list`), and the 68-04 raw run outputs under
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\968c40f7-8ce9-4e66-89be-8533b18a223e\scratchpad\p68r\68-04-*`.
No pytest was run by the verifier (the 68-04 phase-end run is the execution evidence). HEAD at verification
`1bc9ec564e`; `git diff --name-only ac3220865f HEAD -- . ':!.planning'` is empty, so the 68-04 run (at
`ac3220865f`) ran the code that is at HEAD, and the four phase files have no working-tree changes.

## Goal Achievement

### Observable Truths (ROADMAP § Phase 68 Success Criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Named tests drive the fetch through a recorded opener and assert GET-only, refusal outside the RiskMVP/`42aa362c` allowlist, token read only from the environment; a committed check asserts no phase test opens a socket | VERIFIED | See § SC1 refusal-path trace. `test_the_fetch_issues_only_get_requests_on_the_ruled_paths` asserts the recorded opener saw exactly `("GET", url, "Bearer "+TOKEN)` for the six `SIX_RULED_URLS` (method read from `request.get_method()`, `demo1b_recorded_github.py:133`); `github_get` hard-codes `method="GET"` (`riskmvp_fetch.py:331`). `test_an_off_allowlist_request_is_refused_before_any_request` reaches all five `_REQUEST_CHECKS` refusals (other repo, other commit, unruled path, `http`, other host, POST/PUT/DELETE/PATCH) with token provider, `Request` constructor and opener each proven uncalled, plus a positive control. `test_the_token_is_read_only_in_main_from_the_named_variable` (AST: exactly one `.environ`, inside `main`, `.get(TOKEN_ENV_VAR_NAME)`, no `getenv`/`putenv`/`logging`); `test_a_missing_or_empty_token_is_refused_before_any_opener_call` drives `main`. `test_no_phase_68_test_opens_a_socket` asserts the netblock is installed, the real opener is blocked (`URLError: NetworkAccessBlockedError` through the real `_urllib_open`), and AST checks with planted controls. G04-fetch: `21 passed`, exit 0. |
| 2 | A named test asserts the fetch output is accepted unchanged by `--retained-set` | VERIFIED | `test_the_fetch_output_is_accepted_unchanged_by_the_retained_set_flag` (`:828`): `retained.verify_retained_set` -> `retained_set_sha256 == SET_SHA256`, `retained.acceptance_problem(out, base, VALID_REQUEST) is None`, and all 14 files byte-identical to the stage-1 builder's set. SC4's test additionally passes the same directory through the real entry flag `--retained-set` (`:970`) and gets SEALED. |
| 3 | LIVE-04, run-service no-network gates and the four crash-matrix module lists unchanged: existing named tests pass and `git diff --quiet` over their files | VERIFIED | Verifier's own run: `git diff --quiet c2ff829173 HEAD -- tests/test_run_service_*.py src/hayes_verify/run_service_*.py src/hayes_verify/demo1b_github_transport.py tests/test_demo1b_github_transport.py tests/aa4_suite_netblock.py tests/test_aa4_suite_offline.py tests/demo1b_recorded_github.py tests/run_service_retained_stage1.py pyproject.toml .gitignore docs/run_service docs/ems_v2` -> exit 0; same set HEAD..worktree -> exit 0 (a superset of 68-04's SC3 file list). P0 is an ancestor of HEAD (`rev-list` count 1). Surface since P0 outside `.planning/` is exactly the four phase paths. `68-04-sc3.txt`: 14 LIVE-04 nodes, 9 NO-NETWORK nodes, 4 CRASH-LIST nodes, all PASSED, `SC3_NODES_OK 27` (e.g. `test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport`, `test_the_transport_is_byte_unchanged`, `test_the_tracked_run_service_files_are_pinned`). G01-sc3 exit 0 (237 passed), G03-crash exit 0 (696 passed). |
| 4 | A named end-to-end test feeds the recorded-opener retained set to the 2.0.3-pinned run service and asserts a sealed terminal record and a package whose evidence source reads recorded, not live | VERIFIED (shape per developer ruling R68-02) | `test_the_fetch_output_seals_offline_through_the_run_service` (`:960`): runs `main` over the recorded opener, then the run-service entry with `--retained-set <out>`; asserts exit 0 / `SEALED`, package sha256 `RETAINED_PACKAGE_SHA256`, terminal record sha256 `a5ae4e93...`, `ems_commit == 1544dc19...` (2.0.3), profile digest == `APPROVED_PROFILE_DIGEST`, the chain set sha -> manifest -> terminal `manifest_sha256`, package `fixture_corpus_sha256 == materialised_manifest_sha256`, the three records `fixture:retained/...` / `RETAINED_GITHUB_RESPONSE`, and in both package and terminal record the sentence "It is not a live assessment." with `live` occurring exactly once. Disclosure: the package does not contain the word "recorded"; the plain words are "produced by a fixture run over committed fixtures. It is not a live assessment." This is exactly the shape the developer selected in R68-02 ("Assert the existing chain (Recommended)"), which superseded D68-07. |
| 5 | Any outcome change vs the Phase 65 baseline is named by a Phase 68 plan or put to the developer; any changed golden regenerated by script and ruled under DOUT-01 | VERIFIED (77-file targeted set; whole suite deferred to Phase 69) | `68-04-judge-out.txt`: `SUMMARY 3 failed, 3029 passed in 4244.77s`, `NODES BASE65 2993 RUN 3032 NEW 39 FLIPS 3 DESELECTED 0`, `REAL_OK`, `JUDGE_EXIT=0`; `68-04-diff.txt` has no DIFF lines. The 3 flips are pre-registered in 68-04-PLAN.md (`:236-241`) from R66-C07/C08/C13; the 3 failures are the R66-C01..C03 DEMO-0 reds, FAILED in BASE65 too (`68-04-failures-out.txt`: 3 `LOC` lines, `FAILURES_OK`; G13 and G21 the only red groups). Goldens: `GOLDENS P0..HEAD exit=0 HEAD..worktree exit=0 regen_PASSED_lines=1`, `DOUT01_VACUOUS`. |

**Score:** 5/5 truths verified

### SC1 refusal-path trace (which refusals the 21 tests actually reach)

| Refusal path | Reached by | Through |
|---|---|---|
| `TRANSPORT_METHOD_REFUSED` (POST/PUT/DELETE/PATCH; HEAD) | `test_an_off_allowlist_request_is_refused_before_any_request`, `test_the_fetch_allowlist_only_narrows_the_transport` | `github_get` / `_require_admitted` |
| `TRANSPORT_SCHEME_REFUSED`, `TRANSPORT_HOST_REFUSED`, `TRANSPORT_PATH_REFUSED` | same two tests | same |
| `FETCH_COMMIT_REFUSED` (narrowing) | same, plus `read_commit(..., OTHER_COMMIT)`; load-bearing by in-memory disarm in `test_the_commit_narrowing_is_load_bearing` | same |
| `FETCH_TOKEN_ABSENT` (unset, empty), `FETCH_TOKEN_REFUSED` (whitespace) | `test_a_missing_or_empty_token_is_refused_before_any_opener_call` | `main` |
| Error replies 401/403/403-rate/404/429/500/503/302/timeout, raised exception | `test_error_replies_are_refused_and_leave_no_set` | `main`, reply injected at the opener seam |
| Blob content hash mismatch | `test_a_blob_not_matching_its_sha_is_refused_and_no_set_is_written` | `main` |
| Workflow blob count 0 / 2 | `test_zero_or_several_workflow_blobs_are_refused` | `main` |
| Existing `--out` (dir, file, `.partial`) | `test_an_existing_output_directory_is_refused`; load-bearing disarm test | `main` |
| Argument shape, fixture corpus | `test_the_arguments_are_two_absolute_flags`, `test_the_fixture_directory_must_be_the_expected_corpus` | `main` |
| Real opener blocked from network | `test_no_phase_68_test_opens_a_socket` (b) | real `_urllib_open` -> `URLError` path |
| Redirect not followed by the real opener | `test_the_fetch_allowlist_only_narrows_the_transport` calls `redirect_request(..., 302, ...)` on the single `HTTPRedirectHandler` in `_OPENER` -> `None` | handler unit only, never `_OPENER.error(...)` dispatch (CR68-WR-02) |
| Read refusals other than the blob hash (commit/tree/blob sha drift, `truncated`, malformed JSON, encoding, content, size, non-UTF-8) | **none** | not reached (CR68-WR-01) |
| TLS never disabled | **none** | no gate (CR68-WR-02) |

Every refusal SC1 names (non-GET, outside the repo/commit allowlist, token not from the environment, socket) is
reached and asserted. The unreached refusals are outside SC1's text; see the judgement below.

### Required Artifacts

| Artifact | Expected | Status | Details |
|---|---|---|---|
| `src/hayes_verify/riskmvp_fetch.py` | Fetch command, non-`run_service_*` prefix, own narrowed GET-only transport (R68-01) | VERIFIED | 810 lines; imports only stdlib + `demo3_fixture_run` (R68-06) + `run_service_chain`; no `demo1b_github_transport` import; `__main__` guard `sys.exit(main())`; tripwire bumped 61 -> 62 in the same commit `75e438a280` |
| `tests/test_riskmvp_fetch.py` | 21 named tests | VERIFIED | 21 `def test_`; G04 `21 passed` |
| `tests/suite_shards.json` | shard-6 row, counts +21 | VERIFIED | `9471 -> 9492`, `3432 -> 3453`, row added (commit `1583556607`) |
| `tests/test_demo1a_profile_boundaries.py` | tripwire 61 -> 62 + `riskmvp_fetch.py` | VERIFIED | diff in `75e438a280` matches R68-05 |
| `.planning/v6.6-DISPATCH-RULE.md` § Seam -- Phase 68 | ruled seam | VERIFIED | lines 285-287, commit `d8431ab4fe` alone |

### Key Link Verification

| From | To | Via | Status | Details |
|---|---|---|---|---|
| `main` | env token | `os.environ.get(TOKEN_ENV_VAR_NAME)` once | WIRED | `riskmvp_fetch.py:795`, AST-pinned |
| `main` | recorded opener | `make_fetch` monkeypatched by `recorded_fetch` fixture | WIRED | fixture asserts `main` passes no opener |
| fetch output | `--retained-set` | run-service entry argv | WIRED | `:970`, SEALED |
| `materialise` copy | `run_service_retained.materialise` | source-equality test | WIRED | `test_the_materialise_copy_equals_the_verifier_s` |
| copied read/transport functions | `demo1b_github_transport` originals | none | NOT PINNED | CR68-WR-01 (behaviourally identical today per the review's measurement; no test pins it) |

### Data-Flow Trace (Level 4)

| Artifact | Data | Source | Real data | Status |
|---|---|---|---|---|
| retained set | 6 response bodies | `RecordedOpener` over the Phase 30 synthetic corpus | synthetic recorded corpus (by design; no live capture permitted) | FLOWING |
| sealed package / terminal record | manifest, set sha | run-service entry over the fetched set | asserted by pinned sha256 values | FLOWING |

### Behavioral Spot-Checks

Not run by the verifier (instructed: no pytest). The 68-04 phase-end run is the execution evidence:

| Behavior | Evidence | Result | Status |
|---|---|---|---|
| 21 fetch tests | `68-04-run-G04-fetch.txt` / `-exit.txt` | `21 passed in 10.34s`, `PYTEST_EXIT=0` | PASS |
| SC3 27 named nodes | `68-04-sc3.txt` | `SC3_NODES_OK 27` | PASS |
| Phase compare | `68-04-judge-out.txt` | `REAL_OK`, `JUDGE_EXIT=0` | PASS |
| SC3 / DOUT-01 / surface diffs | `68-04-diff.txt` | `SC3_FILES_SAME`, `DOUT01_VACUOUS`, `PHASE_SURFACE_EXACT`, `PROTECTED_SAME` | PASS |
| SC3 git diff (independent) | verifier's own `git diff --quiet` (above) | exit 0 / 0 | PASS |

### Probe Execution

Step 7c: no `scripts/*/tests/probe-*.sh` is declared by the phase; not applicable.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|---|---|---|---|---|
| DFETCH-01 | 68-01..04 | Non-`run_service_*` fetch command, GET-only, RiskMVP/`42aa362c` allowlist, env token, retained set in `--retained-set` form; recorded opener only; LIVE-04, no-network gates, crash-matrix lists unchanged with named tests | SATISFIED | SC1, SC2, SC3 |
| DE2E-01 | 68-01, 68-03, 68-04 | 2.0.3-pinned run service consumes the fetched set and seals offline in a named test; package states evidence source plainly | SATISFIED (label shape per R68-02) | SC4 |

No orphaned requirement: REQUIREMENTS.md maps only DFETCH-01 and DE2E-01 to Phase 68. The REQUIREMENTS.md
boxes are unticked; this verifier does not tick them.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|---|---|---|---|---|
| `src/hayes_verify/riskmvp_fetch.py`, `tests/test_riskmvp_fetch.py` | -- | TBD/FIXME/XXX/TODO/HACK/PLACEHOLDER | none found | -- |
| `tests/test_riskmvp_fetch.py` | 383-446, 913-927 | refusal logic in copied transport only partly exercised (see trace) | Warning | CR68-WR-01, CR68-WR-02 |

### Code review findings (68-REVIEW.md, commit 1bc9ec564e): disclosure and disposition

**CR68-WR-01** -- Read-refusal checks in the copied transport are untested and unpinned. Of about eleven
read-refusal branches in `read_commit` / `read_tree` / `read_blob` / `_decode_json_object` and the UTF-8 refusal,
only `TARGET_REF_MOVED: blob content does not hash to its sha` is exercised; no test pins the copies to their
DEMO-1B origin. Verifier confirmed by inspection: the only read-refusal string in `tests/test_riskmvp_fetch.py`
is at `:531`.

**CR68-WR-02** -- The fetch transport has no TLS-never-disabled gate, and no redirect test runs through the real
opener dispatch. Verifier confirmed: `grep -n "ssl|CERT_NONE|check_hostname|verify_mode|context="` over the test
file finds nothing; the 302 case in `test_error_replies_are_refused_and_leave_no_set` is injected at the opener
seam and never reaches `_NoRedirectHandler` / `_reply_from_http_error`.

**Disposition**, under developer ruling X66-U1 (`.planning/v6.6-EXECUTION-RULINGS.md`): "Agent pick (not a
ruling): carried, with no repair in Phase 68. Both are surfaced verbatim in the Phase 69 go/no-go packet, so the
developer weighs them at the blocking checkpoint."

Verifier notes on the disposition (not a ruling): (1) As of HEAD the disposition and the carry exist only in this
report and the orchestrator's brief; `CR68-WR-01` appears in no committed `.planning` file other than
68-REVIEW.md, and Phase 69's ROADMAP success criteria do not name it. The carry must be written into the Phase
69 plan/packet or it can be lost. (2) X66-U1 Option 1 says the orchestrator "take[s] the recommended option";
68-REVIEW.md's recommended **Fix** for both warnings is to add tests. "Carry with no repair" is therefore an agent
pick that departs from the review's own fix; that is for the developer to weigh at the Phase 69 checkpoint.

**Info items (all carried, none affects an SC):** CR68-IN-01 (tree/blob paths not narrowed to the ruled commit;
bound in the flow only), CR68-IN-02 (`value.startswith("--")` dead branch, vacuous test case), CR68-IN-03
(unreachable `BINDINGS` slot check; fixture test checks only the first line), CR68-IN-04 (failed cleanup can leave
`<out>.partial`; POSIX rename race), CR68-IN-05 (no protected-directory refusal for `--out`), CR68-IN-06
(`Path.is_junction` needs 3.12 vs declared `>=3.11`), CR68-IN-07 (docstring says checks precede the token read;
`main` reads env first), CR68-IN-08 (shard-6 `seconds` not re-measured).

### Does either warning defeat an SC as written?

- **SC1** names GET-only, refusal of requests outside the RiskMVP/`42aa362c` allowlist, environment-only token, and
  no socket. Every one of those refusals is reached and asserted (trace above). TLS verification is not among
  SC1's properties, so the missing TLS gate (WR-02) does not defeat it. A followed redirect would be an
  off-allowlist request; the shipped `_NoRedirectHandler` returns `None` (reviewer traced it through CPython and
  found no fail-open), and the test asserts that the opener's one `HTTPRedirectHandler` returns `None` for 302.
  That is a weaker proof than DEMO-1B's dispatch-level gate, since a non-`HTTPRedirectHandler` class defining
  `http_error_302` would pass, but it is an assertion on the real mechanism. Judgement: not defeated; WARNING.
- **SC2/SC4** concern acceptance and sealing of a well-formed set. Body-validation refusals (WR-01) are not
  named by any SC. D68-06(d) "body mismatch" is covered by the blob-hash test. Judgement: not defeated; WARNING.
- **SC3/SC5**: unaffected by either warning.

### Human Verification Required

None for the Phase 68 SCs: every SC is settled by fixture test, code inspection or written record. The two
warnings go to the developer at the Phase 69 go/no-go checkpoint under the disposition above. That is not a Phase
68 human check.

### Gaps Summary

No SC gap. The phase goal is achieved within its ruled shape. The fetch module exists outside the
`run_service_*` prefix. It carries its own GET-only transport narrowed to `42aa362c`, reads its token once from
the environment in `main`, and writes a set that the verifier accepts byte-identically. The real run-service
entry seals that set offline with pinned digests and the existing "not a live assessment" sentence. All LIVE-04,
no-network and crash-matrix files are byte-unchanged, and the targeted compare is `REAL_OK`.

Residual risk is in test strength, not behaviour: CR68-WR-01 and CR68-WR-02 mean a future edit to the copied
read-refusal or TLS/redirect code could pass all 21 tests. Two outcome-change gaps remain open. Changes outside
the 77-file set are deferred to the Phase 69 full suite (SC3). The CR68 carry is not yet written into any Phase 69
artifact.

---

_Verified: 2026-12-02_
_Verifier: Claude (gsd-verifier)_

## Superseded disposition (orchestrator note, 2026-12-02)

The carry disposition for CR68-WR-01 and CR68-WR-02 above is superseded by developer ruling R68-14
(68-PLAN-RULINGS.md): "Add the tests now (Recommended)". Gap plan 68-05 adds the tests, and this report is re-run
afterwards. The Info items CR68-IN-01..08 stay carried as disclosed above.
