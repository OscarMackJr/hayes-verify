---
phase: 89-server-preparation-screens
verified: 2026-12-17T21:05:49Z
status: passed
score: 5/5 roadmap success criteria verified; 42/42 plan must-have truths verified
overrides_applied: 0
deferred:
  - truth: "A real browser loads the console on 127.0.0.1 and the preparation journey is usable and accessible (D89-09 manual-only row)"
    addressed_in: "Phase 91"
    evidence: "Phase 91 goal: 'The developer walks the full browser journey at a blocking checkpoint:human-verify'; 89-VALIDATION.md Manual-Only row: 'Any developer-run local launch is decided in Phase 91.'"
  - truth: "Post-phase governed suite (all six shards) is green with the phase in place"
    addressed_in: "Phase 91"
    evidence: "Phase 91 SC2: one governed six-shard suite at a frozen commit (v8.0 start ruling Q7); 89-VALIDATION.md: 'none in this phase'"
  - truth: "shard-6 collected pin (1895) equals a collect-only measurement (CR89-IN-13 measured 1915)"
    addressed_in: "Phase 91"
    evidence: "CR89-IN-13 fix text: 're-measure at the Phase 91 governed suite, together with CR88-IN-04'"
---

# Phase 89: Server & Preparation Screens Verification Report

**Phase Goal:** A stdlib `http.server` adapter, bound to loopback with Host and per-launch token checks and full
escaping, serves New Review, Target/Classification, Review Plan and Authorization over the Phase 88 core (Q2, Q3,
OQ-4).
**Verified:** 2026-12-17T21:05:49Z
**Status:** passed (no success criterion or must-have falsified; six review warnings disclosed below, none of them a
gap against a written truth)
**Re-verification:** No, initial verification

Phase commits: a8aad54710..db54ce2c3a (21 commits). Tree at verification: HEAD db54ce2c3a, `git status --porcelain`
266 lines before and after (one transient 267 reading mid-verification came from a `.continue-here.md` /
`HANDOFF.json` write at 15:02 local by another process, not from the verifier; it returned to 266).

## Goal Achievement

### Roadmap Success Criteria

| # | Success criterion | Status | Evidence (verifier-run) |
|---|---|---|---|
| 1 | `git diff --quiet <v8.0-open>..HEAD -- pyproject.toml src/hayes_verify/cli.py` exits 0, and the v2.1 byte pin passes (RCSRV-01) | VERIFIED | `git diff --quiet 310fc6bf5d..HEAD -- pyproject.toml src/hayes_verify/cli.py` -> exit 0 (310fc6bf5d = v8.0 start rulings commit). `test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1` passed in the verifier run (257 passed). Console is `python -m hayes_verify.demo6_console_server`; running it with no arguments printed the usage line and exited 2 without binding. |
| 2 | Socketless handler tests prove loopback-only binding, foreign-Host and bad-token rejection, and escaping of a planted `<script>` value (RCSRV-02, RCSRV-03) | VERIFIED | `test_console_binds_loopback_only`, `test_the_bind_policy_is_load_bearing`, `test_console_rejects_a_foreign_host_header`, `test_host_check_is_load_bearing`, `test_console_rejects_a_missing_or_wrong_token`, `test_token_check_is_load_bearing`, `test_console_escapes_every_record_value` (PLANT = `<script>alert(1)</script>"'&`, approver and target paths) all in tests/test_demo6_console_server.py and passing. Driver is `FakeRequest`/`StubServer`, no socket. Direct probe: `bind_address('0.0.0.0',0)` raises ValueError; `host_allowed(['evil.example:8080'],8080)` False; `token_matches('a','b')` False. |
| 3 | Preparation screens render from the request shape, the 2.0.3 profile and the pinned applicability records, and state that the fixture corpus is evaluated whatever target is typed (RCPREP-01) | VERIFIED | `pages.field_problems` uses `run_service_request.TARGET_REPOSITORY_PATTERN`, `TARGET_REPOSITORY_MAX_LENGTH`, `COMMIT_SHA_PATTERN`; `render_plan` lists `request_contract.APPROVED_CONTROL_IDS` (test asserts 21 and set-equality with the 2.0.3 profile file), `APPROVED_PROFILE_DIGEST`, `CONFIRMED_EMS_COMMIT`; `_get_target` passes `console.pinned_package_kind` (sandbox copy of `entry.PINNED_APPLICABILITY_RELATIVE_PATH`, `document_kind_of`) to `render_target`; `FIXTURE_CORPUS_NOTICE` ("The fixture corpus is evaluated whatever target is typed...") is in `_notice()` on New Review, Target, Plan and Authorization; `FIXTURE_LABEL = labels.RUN_LABEL_FIXTURE` on every page. Over HTTP: `test_a_review_is_created_by_post_and_shown_on_the_target_screen`, `test_the_review_plan_is_served_with_the_21_controls_and_no_choice`. See WR-04 for the failure-path wording. |
| 4 | Approval writes a separate console record; a start without one is refused; approve and start are separate requests (RCPREP-02) | VERIFIED | `POST /reviews/<id>/approve` -> `console.approve_review` -> `_write_once(approval)`; `POST /reviews/<id>/start` -> `console.start_run` -> `_start_checked` returns `CONSOLE_APPROVAL_MISSING` when the approval file is absent. Tests `test_approve_and_start_are_separate_posts` (stub main not called after approve; called once after start), `test_start_without_an_approval_is_refused_over_http` (409, CONSOLE_APPROVAL_MISSING, 0 main calls). Verifier spot-check reproduced: start-before-approve 409, approve 303, start 303, 1 stub call. |
| 5 | The Phase 88 boundary tests still pass with the adapter in place (RCBND-01) | VERIFIED | tests/test_demo6_console_boundary.py passed in full in the verifier run. The only removed lines in that file are the `EXPECTED_MODULES` definition and two `for stem in EXPECTED_MODULES` loops in the core closure test, now over `CORE_MODULES` (= the two 88 modules plus pages); the adapter gets its own `test_console_adapter_closure_is_confined` and extra-tops pin. Closure pins for the 88 modules are not loosened. `test_console_journey_opens_no_connection_and_starts_no_process` (88) and the new handler-level journey (real fixture start, `entry.main` not stubbed) both pass under the recorders. |

**Score:** 5/5 success criteria verified.

### Plan must-have truths (42 across 5 plans)

| Plan | Truths | Status | Notes |
|---|---|---|---|
| 89-01 | 7 | 7 VERIFIED | `_workspace_problem` (type, layout, marker, sandbox) is the first statement inside the try of `create_review`, `approve_review`, `_start_checked`, `list_runs`, `read_review`, `pinned_package_kind` (read at :478, :515, :575, :665, :706, :744). `_write_once` over `_open_exclusive` (`FileIO(path,"x")`) is the only writer of the approval (:539) and marker (:382). Malformed capture returns `CONSOLE_ENVELOPE_MALFORMED` with `{'exit_code': code, 'envelope': None}`. RED 9 failed/15 passed and step-0 10 failed/14 passed (ruled) are in C:/temp/v80-p89/89-01-red.txt / -red2.txt, all AssertionError, no Import/Attribute/Name errors. Shard-6 1818 / 10222 at 2ea8780168. noqa count 7 (ruled). See WR-06 for two surviving mutants. |
| 89-02 | 9 | 9 VERIFIED | `_workspace_name_problem(Path(path).name)` at :221 before overlap checks; `HALF_BUILT_WORKSPACE_DETAIL` used at :376; environment sweep loops `for stem in EXPECTED_MODULES`; RESULT_CODES 23. RED 17 failed/87 passed (assertions only). Shard-6 1841 / 10245 at 80152b883c. |
| 89-03 | 7 | 7 VERIFIED | `escape = html.escape(str(value), quote=True)`, 32 call sites; no `<script` or `style=` in the module; `FIXTURE_LABEL = labels.RUN_LABEL_FIXTURE`. Module pin 69 -> 70 named; shard-6 1862 / 10266 at 24a9e7cc32. RED 19 failed/2 passed. |
| 89-04 | 9 | 9 VERIFIED | `bind_address`, `host_allowed` (exact, one value), `token_matches` (`secrets.compare_digest`), `cookie_token`, `query_token`; Host check precedes token and routing in `_handle`; `end_headers` is the single header choke point; `send_error` routes through `_refuse`; `log_request`/`log_message` write status-only to stderr; `ADAPTER_EXTRA_TOPS == {html, http, urllib}` (R89-P1). Module pin 70 -> 71; shard-6 1880 / 10284 at 85959bb0b3. RED 16 failed/0 passed. See deviation below and WR-01/02/05. |
| 89-05 | 10 | 10 VERIFIED | ROUTES reach the workspace only via `console.create_review / read_review / pinned_package_kind / approve_review / start_run` (grep of the server finds no `read_bytes`, `open(`, `write_bytes`, `iterdir`, `.reviews`, `.store`, `.sandbox`). `_post_start` holds `(code, exit_code, run_id)` under `results_lock`, bounded by `RESULTS_LIMIT`; restart shows `NO_RESULT_TEXT` + run-listing pointer. CONSOLE_BUSY over HTTP tested. SC1 diff exit 0 at HEAD. RED 15 failed/34 passed. Shard-6 1895 / 10299 at 3c1c51fcc9. See WR-03/04. |

### Required Artifacts

| Artifact | Status | Details |
|---|---|---|
| `src/hayes_verify/demo6_console.py` | VERIFIED | contains `_workspace_problem`, `_write_once`, `_workspace_name_problem`, `read_review`, `pinned_package_kind`; wired from the server |
| `src/hayes_verify/demo6_console_records.py` | VERIFIED | `HALF_BUILT_WORKSPACE_DETAIL`, `CONSOLE_WORKSPACE_NAME_INVALID` |
| `src/hayes_verify/demo6_console_pages.py` | VERIFIED | 473 lines; `render_refusal`, four screens, result page; imported as `pages` by the server |
| `src/hayes_verify/demo6_console_server.py` | VERIFIED | 627 lines; `bind_address`, `_post_start`, ROUTES, `main` with `__main__` guard |
| `tests/test_demo6_console_core.py`, `_workspace.py`, `_records.py`, `_boundary.py`, `_pages.py`, `_server.py` | VERIFIED | all named tests present and passing; new files placed in shard-6 |
| `tests/test_demo1a_profile_boundaries.py` | VERIFIED | `len(outside) == 71`, both new modules named in `new_since_phase_23` |

### Key Link Verification

| From | To | Status | Details |
|---|---|---|---|
| six core entries | `_workspace_problem(workspace, real_root)` | WIRED | first statement in each try block |
| `approve_review`, `open_workspace` | `_write_once` -> `_open_exclusive` | WIRED | only writers of approval and marker |
| `_workspace_path_problem` | `_workspace_name_problem(Path(path).name)` | WIRED | :221 |
| pages render_* | `escape(` | WIRED | 32 sites, bare global name |
| `pages.FIXTURE_LABEL` | `labels.RUN_LABEL_FIXTURE` | WIRED | :30 |
| `ConsoleHandler._handle` | `host_allowed`, `query_token`, `token_matches`, `cookie_token` | WIRED | Host first, then token, then routing |
| `end_headers` / `send_error` | `SECURITY_HEADERS` | WIRED | one choke point; send_error -> `_refuse` -> `_respond` -> `end_headers` |
| `main` | `bind_address`, `parse_arguments`, `console.open_workspace`, `new_token`, `make_handler`, `ThreadingHTTPServer`, `launch_line` | WIRED | only `sys.stdout.write` of the module |
| ROUTES | core functions | WIRED | see 89-05 row |
| `_post_start` | `ConsoleState.results` | WIRED | under `results_lock` |

### Data-Flow Trace (Level 4)

| Artifact | Data | Source | Real data | Status |
|---|---|---|---|---|
| Target screen | review, package kind | `console.read_review` (reviews/ JSON under guard), `console.pinned_package_kind` (sandbox copy) | yes | FLOWING (failure path: WR-04) |
| Plan screen | control ids, digest, EMS commit | `run_service_request` constants | yes | FLOWING |
| Authorization screen | review, approval | `console.read_review` | yes | FLOWING |
| Result page | code, exit code, run id | `console.start_run` result held in `ConsoleState.results` | yes (handler journey asserts `>0<` exit code after a real fixture run) | FLOWING |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|---|---|---|---|
| Phase test set + boundary + byte pin + module pin + shard partition | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock` over the 6 demo6 test files, test_demo0_execution_path_reconciliation.py, test_demo1a_profile_boundaries.py, test_suite_shard_partition.py (C:/temp/v80-p89/89-verify-set.txt) | `257 passed in 44.20s`, exit 0 | PASS |
| SC1 diff | `git diff --quiet 310fc6bf5d..HEAD -- pyproject.toml src/hayes_verify/cli.py` | exit 0 | PASS |
| Module entry point | `./.venv/Scripts/python.exe -m hayes_verify.demo6_console_server` (no args) | usage line, exit 2, no bind | PASS |
| Security headers on the 89-05 routes (not covered by the test, WR-05) | C:/temp/v80-p89/89-verify-headers.py, socketless, stub main (output 89-verify-headers.txt) | all 5 headers exactly once on 11 responses: POST /reviews 303 and 422, GET target/plan/authorize/result 200, start-without-approval 409, blank approver 422, approve 303, start 303, unknown review 404 | PASS |
| Lint of phase files | `ruff check` on the 4 src + 7 test files | All checks passed; `noqa` count in demo6_console.py = 7 | PASS |

### Probe Execution

Not applicable: no plan declares a `scripts/*/tests/probe-*.sh` probe and the phase is not a migration/tooling phase.

### Requirements Coverage

| Requirement | Source plan(s) | Status | Evidence |
|---|---|---|---|
| RCSRV-01 | 89-04, 89-05 | SATISFIED | SC1 |
| RCSRV-02 | 89-04 | SATISFIED | SC2 (WR-01/WR-02 disclosed, both fail closed) |
| RCSRV-03 | 89-03, 89-04, 89-05 | SATISFIED | SC2; `test_every_renderer_escapes_its_values`, `test_console_escapes_every_record_value` |
| RCPREP-01 | 89-01, 89-03, 89-05 | SATISFIED | SC3 (WR-04 disclosed) |
| RCPREP-02 | 89-01, 89-05 | SATISFIED | SC4 (WR-03 disclosed) |
| RCBND-01 | 89-02, 89-04, 89-05 | still SATISFIED (Phase 88, Complete) | boundary file green; handler journey added |
| RCBND-02 | 89-01, 89-02 | still SATISFIED (Phase 88, Complete) | `test_console_sandbox_root_is_never_the_repository` green |
| RCBND-04 | 89-03, 89-04 (and shard rows in all 5) | still SATISFIED (Phase 88, Complete) | module pin 69 -> 70 -> 71 named; both new test files in shard-6; partition test green |

No orphaned IDs: REQUIREMENTS.md maps exactly RCSRV-01..03 and RCPREP-01..02 to Phase 89, and every one is claimed by
a plan. The REQUIREMENTS.md boxes for these five are still unticked; this report does not edit them.

### Anti-Patterns Found

| File | Pattern | Severity | Impact |
|---|---|---|---|
| src/hayes_verify/demo6_console*.py | TBD/FIXME/XXX/TODO/HACK | none found | - |
| demo6_console.py | 7 `except Exception  # noqa: BLE001 -- D88-07` | Info | ruled ("Add noqa, figure 5 to 7"); each returns the coded C7 form |

### Disclosed deviation: 89-04 closure pin (`re.compile`)

The 89-04 plan's STOP rules say "a pre-registered figure differs" is a STOP. After feat commit b4c2d7d798 the measured
server closure gained the dynamic entry `hayes_verify.demo6_console_server:compile` and differed from the pin. The
executor did not stop: it changed the module only (a60ed4f74c, `re.fullmatch(_REVIEW_ROUTE_PATTERN, path)`) and
disclosed this as Deviation 2 in 89-04-SUMMARY.md. Checked independently: `git diff 85959bb0b3..HEAD --
tests/test_demo6_console_boundary.py` contains only the 89-05 journey test and its import, so the pin and the
pre-registered figure were never edited, and `test_console_core_closure_matches_its_pin` passes over all four
modules. Assessment: the end state meets the truth and the pin did its job (it caught the change). The process step
was skipped: the plan's rule called for a STOP and a developer ruling, and none was asked. This is not a phase gap.
It is recorded so the orchestrator can decide whether to ask for a retrospective ruling.

### Code review warnings (89-REVIEW.md, db54ce2c3a) against the truths

| ID | Reproduced / checked | Falsifies a SC or must-have? | Classification |
|---|---|---|---|
| CR89-WR-01: token cookie not port-isolated, so it is sent to other 127.0.0.1 services and a second launch overwrites the first | code read: `_COOKIE_ATTRIBUTES = "; HttpOnly; SameSite=Strict; Path=/"`, no port scoping possible | No. The D89-04 must-have specifies exactly this cookie, and RCSRV-02's rejection of a missing or wrong token still holds. It is a real design exposure that no 89-04 threat row names or accepts (CLAUDE.md threat-model rule). | WARNING, needs a developer disposition |
| CR89-WR-02: an unparseable foreign cookie before `hv_console_token` makes `cookie_token` return None | reproduced: `cookie_token(['other={"a":1}; hv_console_token=TTT'])` -> None; alone -> `TTT` | No. Fails closed (403), so access control holds. Availability/lockout defect. | WARNING |
| CR89-WR-03: non-ASCII approver refused 400 CONSOLE_FORM_INVALID | code read: `_read_form` decodes `ascii`, `errors="strict"` | No. RCPREP-02's approval record is written for any ASCII approver; no truth names non-ASCII names. Usability defect with misleading refusal text. | WARNING |
| CR89-WR-04: a failed `pinned_package_kind` read renders 200 "not of the fixture package kind" | code read: `_get_target` maps every non-OK code to None | No SC falsified (intact workspace shows the kind). The page makes a factual claim from a read error, which runs against D89-10's "claims nothing else about the target". | WARNING |
| CR89-WR-05: the security-header test covers only the 11 plan-04 cases | confirmed by reading `_header_cases`; behavior checked by the verifier's spot-check (all 11 plan-05 responses carry all 5 headers exactly once) | No. The 89-04 must-have (every response, including send_error paths) holds by the single `end_headers` choke point and was observed. D89-07's wording "a test asserts these headers on every route's response" is only partly met in test form, because 89-05's routes were not added to the test. | WARNING (test coverage) |
| CR89-WR-06: type-leg mutant and `pinned_package_kind` guard-call mutant survive | not re-run (classifier-sensitive on-disk mutation); code read confirms the guard is present in all six entries | No. The 89-01 truth's behavior is present in code and its named tests pass. T-89-07 scopes its leg test to "layout or marker" only, and T-89-10 cites the altered-copy test, so no registered mitigation claims to kill these two mutants. The test suite is weaker than "every leg load-bearing". | WARNING (test strength) |

CR89-IN-13 (shard-6 `collected` 1895 vs 1915 collect-only): no Phase 89 truth affected. Each plan pins the figure
in its own commit, and the committed values match every plan's pre-registration (1818 / 1841 / 1862 / 1880 / 1895;
unsharded 10222 / 10245 / 10266 / 10284 / 10299, read from `git show <commit>:tests/suite_shards.json`). The phase's
+86 reconciles per file. Shard-6 also lists an untracked Wave 2D file (tests/test_dependency_supply_chain_family.py,
4 tests collected, not tracked). That explains part of the difference, not all 20. Deferred to the Phase 91 re-measure.

### Human Verification Required

None for Phase 89. The browser journey, accessibility and usability checks are assigned to the Phase 91 blocking
checkpoint (D89-09; 89-VALIDATION.md manual-only row) and are listed under `deferred`. No PLAN contains a
`<human-check>` block.

### Not run (disclosed)

- The full governed suite was not run after this phase (v8.0 start ruling Q7: one suite at Phase 91). The verifier
  ran 257 tests across the phase's nine directly relevant files. The executors' per-plan verify sets passed
  (C:/temp/v80-p89/89-05-set.txt: 425 passed).
- The WR-06 mutants were not re-run by the verifier.

### Gaps Summary

No gaps. Every roadmap success criterion and every plan must-have holds in the code at db54ce2c3a and was checked by
verifier-run commands. Six review warnings remain open. None falsifies a written truth. WR-01, an unregistered
cookie-scope exposure of the only credential, and WR-04, a factual claim made from a read error, are the two that
most need a developer disposition before Phase 90 builds more screens on the same adapter. The 89-04 STOP-rule skip
is disclosed above.

---

_Verified: 2026-12-17T21:05:49Z_
_Verifier: Claude (gsd-verifier)_
