---
phase: 89-server-preparation-screens
verified: 2026-12-17T21:56:19Z
status: passed
score: 5/5 roadmap success criteria verified; 50/50 plan must-have truths verified (42 from 89-01..05, 8 from 89-06)
overrides_applied: 0
re_verification:
  previous_status: passed
  previous_score: "5/5 SC; 42/42 must-haves (0fae0224ab, verified 2026-12-17T21:05:49Z)"
  trigger: "developer ruling R89-C1 'Gap plan now, all six (Recommended)' (89-CHECKPOINT-CLOSE.md, 750572ee99)"
  gap_plan: "89-06: RED c10c494ef3, fix a952a54ee1, SUMMARY 303131ee28"
  validation_fix: "4f1befe989 (89-VALIDATION.md made compliant at close), made under the developer ruling 'Fix VALIDATION, then resume' after the 89-06 Task 3 STOP on test_closed_new_phases_have_a_compliant_validation"
  gap_re_review: "5b3e993383 (89-REVIEW-GAPS.md): CR89-WR-01..06 closed; 0 Critical; new CR89G-WR-01, CR89G-WR-02; Info CR89G-IN-01..05"
  close_rulings:
    - "R89-C1 (developer): 'Gap plan now, all six (Recommended)'"
    - "R89-C2 (developer): 'Accept as deviation (Recommended)' (89-04 closure-pin STOP handled as a deviation)"
    - "R89-C3 (developer, 2a275fd657): 'Carry both to Phase 90, close (Recommended)' (CR89G-WR-01/02 and CR89G-IN carried)"
  gaps_closed:
    - "CR89-WR-01 cookie clobbering across ports (port-carrying name; residual sending accepted as T-89-81)"
    - "CR89-WR-02 foreign malformed cookie hides the console cookie"
    - "CR89-WR-03 non-ASCII approver refused 400"
    - "CR89-WR-04 Target page claimed a kind from a read error"
    - "CR89-WR-05 header test did not cover the 89-05 routes"
    - "CR89-WR-06 type-leg and pinned_package_kind guard mutants survived"
  gaps_remaining: []
  regressions: []
deferred:
  - truth: "A real browser loads the console on 127.0.0.1 and the preparation journey is usable and accessible (D89-09 manual-only row)"
    addressed_in: "Phase 91"
    evidence: "Phase 91 goal: 'The developer walks the full browser journey at a blocking checkpoint:human-verify'; 89-VALIDATION.md Manual-Only row: 'Any developer-run local launch is decided in Phase 91.'"
  - truth: "Post-phase governed suite (all six shards) is green with the phase in place"
    addressed_in: "Phase 91"
    evidence: "Phase 91 SC2: one governed six-shard suite at a frozen commit (v8.0 start ruling Q7); 89-VALIDATION.md: 'none in this phase'"
  - truth: "shard-6 collected pin (now 1904 after 89-06; was 1895) equals a collect-only measurement (CR89-IN-13 measured 1915 against 1895)"
    addressed_in: "Phase 91"
    evidence: "CR89-IN-13 fix text: 're-measure at the Phase 91 governed suite, together with CR88-IN-04'"
  - truth: "CR89G-WR-01: the T-89-81 accept rationale is accurate (a co-hosted loopback service that receives the cookie cannot POST to the console)"
    addressed_in: "Phase 90"
    evidence: "Developer ruling R89-C3 'Carry both to Phase 90, close (Recommended)' (89-CHECKPOINT-CLOSE.md, 2a275fd657). Not a roadmap-SC match; carried by ruling."
  - truth: "CR89G-WR-02: the hand-written cookie parser's two surviving mutants are killed (two different Cookie headers; different-case name)"
    addressed_in: "Phase 90"
    evidence: "Developer ruling R89-C3, as above"
  - truth: "CR89G-IN-01..05 and CR89-IN-01..13"
    addressed_in: "Phase 90 / carried"
    evidence: "R89-C3 carries CR89G-IN; R89-C1 option text: 'The 13 Info items are carried.'"
---

# Phase 89: Server & Preparation Screens Verification Report

**Phase Goal:** A stdlib `http.server` adapter, bound to loopback with Host and per-launch token checks and full
escaping, serves New Review, Target/Classification, Review Plan and Authorization over the Phase 88 core (Q2, Q3,
OQ-4).
**Verified:** 2026-12-17T21:56:19Z
**Status:** passed (no success criterion or must-have falsified; CR89G-WR-01/02 disclosed and carried to Phase 90 by
developer ruling R89-C3)
**Re-verification:** Yes, after gap plan 89-06 (prior report 0fae0224ab, saved verbatim at
C:/temp/v80-p89/89-verify-prior.md)

Phase commits: a8aad54710..db54ce2c3a (21 commits, initial), then 750572ee99 (R89-C1/C2), d6a6aeec84 (89-06 plan),
c10c494ef3 (RED), a952a54ee1 (fix), 4f1befe989 (VALIDATION), 303131ee28 (89-06 SUMMARY), 5b3e993383 (gap re-review),
2a275fd657 (R89-C3). Tree at re-verification: HEAD 2a275fd657, `git status --porcelain` 266 lines before and after.
(Prior run's note kept: one transient 267 reading in the initial verification came from a `.continue-here.md` /
`HANDOFF.json` write by another process, not from the verifier; it returned to 266.)

## Goal Achievement

### Roadmap Success Criteria

| # | Success criterion | Status | Evidence (verifier-run at 2a275fd657) |
|---|---|---|---|
| 1 | `git diff --quiet <v8.0-open>..HEAD -- pyproject.toml src/hayes_verify/cli.py` exits 0, and the v2.1 byte pin passes (RCSRV-01) | VERIFIED | `git diff --quiet 310fc6bf5d..HEAD -- pyproject.toml src/hayes_verify/cli.py` -> exit 0. `test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1` run alone: `1 passed` (C:/temp/v80-p89/89-reverify-bytepin.txt). Entry point unchanged by 89-06 (`main`, `__main__` guard not in the fix diff); the initial run's no-argument check (usage, exit 2, no bind) not repeated. |
| 2 | Socketless handler tests prove loopback-only binding, foreign-Host and bad-token rejection, and escaping of a planted `<script>` value (RCSRV-02, RCSRV-03) | VERIFIED | All prior named tests still present and passing in the 247-test run. Token check now reads `cookie_token(self.headers.get_all("Cookie"), cookie_name(state.port))` (server :394); a wrong or missing token still 403 (`test_console_rejects_a_missing_or_wrong_token`, `test_token_check_is_load_bearing`, new `test_exactly_one_exact_name_cookie_pair_counts`). CR89G-WR-01 does not falsify this SC: see the section below. |
| 3 | Preparation screens render from the request shape, the 2.0.3 profile and the pinned applicability records, and state that the fixture corpus is evaluated whatever target is typed (RCPREP-01) | VERIFIED | Unchanged sources as before. `_get_target` (server :502-512) now refuses with `handler._refuse(kind.code)` when `pinned_package_kind` is not CONSOLE_OK and renders `render_target(review, kind.value)` otherwise; `render_target` (pages :322-340) has three cases: fixture kind, "another kind:" + escaped `<code>`, "carry no recognised package kind." The old "not of the fixture package kind" sentence is gone (grep 0). WR-04 closed. |
| 4 | Approval writes a separate console record; a start without one is refused; approve and start are separate requests (RCPREP-02) | VERIFIED | Unchanged route/core path; `test_approve_and_start_are_separate_posts`, `test_start_without_an_approval_is_refused_over_http` pass. `_read_form` now `parse_qs(raw.decode("ascii"), ..., encoding="utf-8", errors="strict", ...)` (:343-352); `test_a_non_ascii_approver_round_trips_and_invalid_utf8_is_refused` passes (José recorded; `%FF` 400). WR-03 closed. |
| 5 | The Phase 88 boundary tests still pass with the adapter in place (RCBND-01) | VERIFIED | tests/test_demo6_console_boundary.py passes in the 247-test run. Server closure re-measured (`measured_closure('demo6_console_server')`) and byte-equal to C:/temp/v80-p89/89-05-closure.txt (`cmp` silent; C:/temp/v80-p89/89-reverify-closure.txt). 89-06 changed no boundary test. |

**Score:** 5/5 success criteria verified.

### Plan must-have truths (50 across 6 plans)

| Plan | Truths | Status | Notes |
|---|---|---|---|
| 89-01 | 7 | 7 VERIFIED | Unchanged by 89-06 (`demo6_console.py` not in any 89-06 commit). Prior evidence kept: guard first in all six entries; `_write_once` only writer; malformed capture coded; RED 9/15 and step-0 10/14 (ruled) in 89-01-red*.txt; shard-6 1818/10222 at 2ea8780168; noqa 7 (ruled). WR-06's two mutants are now killed (see 89-06). |
| 89-02 | 9 | 9 VERIFIED | Unchanged by 89-06; workspace and records files pass. RESULT_CODES 23. |
| 89-03 | 7 | 7 VERIFIED | `escape` path unchanged; pages noqa 0; no `<script`/`style=` added. The D89-10 truth ("the package kind it is given, and claims nothing else about the target") is now met more strictly: no sentence asserts a kind that was not read. |
| 89-04 | 9 | 9 VERIFIED (one literal superseded) | The D89-04 truth's literal "sets hv_console_token=<token>" is superseded by the ruled gap truth (R89-C1, 89-06 truth 1) to `hv_console_token_<port>`; attributes `; HttpOnly; SameSite=Strict; Path=/` unchanged; compare_digest unchanged; all named tests pass. Extra tops still `{html, http, urllib}` (closure equal; `from http import cookies` removed, `http` stays via `http.server`; import lines 12). Server noqa 0. |
| 89-05 | 10 | 10 VERIFIED | ROUTES still reach the workspace only via core functions; `_get_target` change is inside the route and still uses `console.pinned_package_kind`. Shard-6 pin moved 1895 -> 1904 / 10299 -> 10308 by 89-06 (named). |
| 89-06 | 8 | 8 VERIFIED | All eight checked, below. |

#### 89-06 must-haves, every one

| # | Truth (short) | Status | Evidence |
|---|---|---|---|
| 1 | WR-01: cookie name carries the port; residual sending is accept row T-89-81 | VERIFIED | `cookie_name(port)` = `COOKIE_NAME + "_" + str(port)` (:149-151); `cookie_name(state.port)` count 2 (Set-Cookie :390, lookup :394); tests `test_the_cookie_name_carries_the_bound_port`, `test_two_consoles_on_different_ports_keep_separate_cookies` present and passing; T-89-81 row exists in 89-06-PLAN with disposition `accept` (its rationale is partly inaccurate: CR89G-WR-01). |
| 2 | WR-02: hand-written parser, exactly one header, exactly one exact-name pair, non-empty value | VERIFIED | `cookie_token` (:154-174) read in full: `len(values) != 1` -> None; split `;`, strip ` \t`, `partition("=")`, exact `key == name`, `len(found) != 1` -> None, `equals != "="` or empty -> None. No regex/try. `SimpleCookie` / `from http import cookies` grep 0. Tests `test_a_foreign_cookie_does_not_hide_the_console_cookie`, `test_exactly_one_exact_name_cookie_pair_counts` pass. Two parser mutants survive (CR89G-WR-02, carried). |
| 3 | WR-03: strict UTF-8 form; José round-trips; `%FF` 400; non-ASCII corpus 422 | VERIFIED | `_read_form` :343-352; `test_a_non_ascii_approver_round_trips_and_invalid_utf8_is_refused` and edited `test_a_form_with_unknown_duplicate_or_non_ascii_fields_is_refused` pass. |
| 4 | WR-04: non-OK kind -> coded refusal (CONSOLE_STAGE_ERROR 500); three truthful renderer cases; old sentence gone | VERIFIED | `_refuse(kind.code)` count 1 (:511); pages :322-340; old-sentence grep 0; `test_an_unreadable_package_kind_is_refused_and_claims_no_kind`, `test_the_target_screen_shows_the_shape_check_and_the_package_kind` pass. |
| 5 | WR-05: one header test over every ROUTES key plus 303/400/404/409/422/500 | VERIFIED | `test_every_route_response_carries_the_security_headers` with `CASE_KEYS` and `assert set(CASE_KEYS) == set(server.ROUTES)` (:1105) and `set(driven) == set(CASE_KEYS)` (:1147); passes. CR89G-IN-04 notes not every response kind is covered (Info, carried). |
| 6 | WR-06: type leg and kind guard load-bearing | VERIFIED | Both tests present and passing with RED legs printed in this run (55 `RED <label> AssertionError` lines, 0 other failed/error matches). Reviewer-mutant runs read from the executor's files (not re-run by this verifier, as before): `type_leg` exit 1 `1 failed, 25 passed`, FAILED `test_the_type_leg_refuses_a_non_workspace_and_a_subclass`; `kind_guard` exit 1 `1 failed, 25 passed`, FAILED `test_pinned_package_kind_refuses_a_foreign_store_workspace`. |
| 7 | Pins hold: closure equal; tops {html,http,urllib}; module pin 71; server noqa 0; SC1 0 | VERIFIED | closure `cmp` silent (verifier-measured); import lines 12; server noqa 0, pages noqa 0; `test_demo1a_profile_boundaries.py` passes (module pin); SC1 exit 0. |
| 8 | RED discipline: Task 1 run 9 failed, 75 passed, all assertions | VERIFIED (record) | C:/temp/v80-p89/89-06-red.txt last line `9 failed, 75 passed in 9.06s`; green `103 passed`. Executor record, consistent with the commit split: c10c494ef3 touches only the four test/shard files, a952a54ee1 only the two modules plus 6 changed test lines (measured `6`). |

### Required Artifacts

| Artifact | Status | Details |
|---|---|---|
| `src/hayes_verify/demo6_console.py` | VERIFIED | unchanged since initial verification |
| `src/hayes_verify/demo6_console_records.py` | VERIFIED | unchanged |
| `src/hayes_verify/demo6_console_pages.py` | VERIFIED | contains "carry no recognised package kind"; imported as `pages` |
| `src/hayes_verify/demo6_console_server.py` | VERIFIED | contains `def cookie_name`; ruff clean |
| six demo6 test files | VERIFIED | all named tests present and passing; shard-6 1904 / unsharded 10308 |
| `tests/test_demo1a_profile_boundaries.py` | VERIFIED | passes |

### Key Link Verification

| From | To | Status | Details |
|---|---|---|---|
| six core entries | `_workspace_problem` | WIRED | unchanged; now proven by the kind-guard and type-leg tests |
| `ConsoleHandler._handle` | `host_allowed`, `query_token`, `token_matches`, `cookie_token(..., cookie_name(state.port))` | WIRED | Host first, then token; both Set-Cookie and lookup use the port name |
| `_get_target` | `handler._refuse(kind.code)` | WIRED | :511 |
| `end_headers` / `send_error` | `SECURITY_HEADERS` | WIRED | now test-covered over every ROUTES key |
| ROUTES | core functions | WIRED | unchanged |
| `_post_start` | `ConsoleState.results` | WIRED | unchanged |

### Data-Flow Trace (Level 4)

| Artifact | Data | Source | Real data | Status |
|---|---|---|---|---|
| Target screen | review, package kind | `console.read_review`, `console.pinned_package_kind` | yes | FLOWING (failure path now a coded refusal) |
| Plan screen | control ids, digest, EMS commit | `run_service_request` constants | yes | FLOWING |
| Authorization screen | review, approval (UTF-8 approver) | `console.read_review` | yes | FLOWING |
| Result page | code, exit code, run id | `ConsoleState.results` | yes | FLOWING |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|---|---|---|---|
| Phase test set | `./.venv/Scripts/python.exe -m pytest -q -rfEs --tb=short -p tests.aa4_suite_netblock` over the six demo6 files, test_demo1a_profile_boundaries.py, test_planning_record_frontmatter.py, test_suite_shard_partition.py (C:/temp/v80-p89/89-reverify-set.txt, background, process check 0 before) | `247 passed in 49.73s`, exit 0 | PASS |
| v2.1 byte pin | same form, the one node (89-reverify-bytepin.txt) | `1 passed` | PASS |
| SC1 diff | `git diff --quiet 310fc6bf5d..HEAD -- pyproject.toml src/hayes_verify/cli.py` | exit 0 | PASS |
| Server closure | `measured_closure('demo6_console_server')` vs 89-05-closure.txt | byte-equal | PASS |
| Lint | `ruff check` on the server and pages modules | All checks passed | PASS |
| Security headers on 89-05 routes | initial run: socketless spot-check script 89-verify-headers.py (11 responses, all 5 headers once) | now superseded by `test_every_route_response_carries_the_security_headers` (passing) | PASS |

### Probe Execution

Not applicable: no plan declares a `scripts/*/tests/probe-*.sh` probe and the phase is not a migration/tooling phase.

### Requirements Coverage

| Requirement | Source plan(s) | Status | Evidence |
|---|---|---|---|
| RCSRV-01 | 89-04, 89-05 | SATISFIED | SC1 |
| RCSRV-02 | 89-04, 89-06 | SATISFIED | SC2; WR-01/02 closed; CR89G-WR-01/02 disclosed (carried, R89-C3) |
| RCSRV-03 | 89-03, 89-04, 89-05, 89-06 | SATISFIED | SC2; escaping tests; header test over every route |
| RCPREP-01 | 89-01, 89-03, 89-05, 89-06 | SATISFIED | SC3; WR-04 closed |
| RCPREP-02 | 89-01, 89-05, 89-06 | SATISFIED | SC4; WR-03 closed |
| RCBND-01 | 89-02, 89-04, 89-05 | still SATISFIED (Phase 88, Complete) | boundary file green; closure equal |
| RCBND-02 | 89-01, 89-02 | still SATISFIED (Phase 88, Complete) | `test_console_sandbox_root_is_never_the_repository` green |
| RCBND-04 | 89-03, 89-04 (and shard rows) | still SATISFIED (Phase 88, Complete) | module pin 71; partition test green |

No orphaned IDs: REQUIREMENTS.md maps exactly RCSRV-01..03 and RCPREP-01..02 to Phase 89, and every one is claimed by
a plan. The REQUIREMENTS.md boxes for these five are still unticked at HEAD; this report does not edit them.

### Anti-Patterns Found

| File | Pattern | Severity | Impact |
|---|---|---|---|
| src/hayes_verify/demo6_console*.py | TBD/FIXME/XXX/TODO/HACK | none found (prior scan; 89-06 diff adds none) | - |
| demo6_console.py | 7 `except Exception  # noqa: BLE001 -- D88-07` | Info | ruled ("Add noqa, figure 5 to 7"); each returns the coded C7 form; unchanged |
| demo6_console_server.py `_origin_allowed` | missing Origin -> allowed | Warning (CR89G-WR-01, carried) | see below |

### CR89G-WR-01 against the written success criteria (precise)

Code read: `_origin_allowed` returns True when no Origin header is present (server :355-362). So a loopback service
that has received the console's cookie (the T-89-81 residual) can send a POST with the cookie and no Origin, and the
console accepts it (the re-review reproduced 303). The T-89-81 accept rationale says "cross-port POSTs are still
stopped by the Origin check"; that sentence is inaccurate for Origin-less POSTs.

Does it falsify a written criterion? **No.**
- SC2 names loopback-only binding, foreign-Host rejection, bad-token rejection and escaping. A co-hosted service that
  replays the console's own cookie presents the *correct* token; bad-token rejection still holds, as do the Host check
  (it must send Host 127.0.0.1:<port> to reach the console at all, which is an allowed Host) and the bind.
- SC4 (approval separate, start refused without one, separate requests) still holds under such a request.
- 89-06 truth 1 says the residual exposure "is the accept row T-89-81"; the row exists with disposition `accept`, so
  the truth as written holds. What is wrong is part of the row's rationale, which runs against the CLAUDE.md threat-model
  rule's spirit (an accept rationale should be true) but names no failing check.
- The 89-04 Origin truth ("A POST Origin, when present, must be this console's origin", module docstring item 5) is
  explicitly conditional on presence and holds.
The planted-cookie lockout the re-review also describes is an availability defect, not a falsified SC. Carried to
Phase 90 by developer ruling R89-C3; disclosed here either way.

CR89G-WR-02 (two cookie-parser mutants survive: no test with two different Cookie headers or a different-case name):
not re-run by the verifier. Code read confirms the parser refuses both cases; the tests are weaker than "every leg
load-bearing". No SC or must-have falsified. Carried by R89-C3.

### Disclosed deviation: 89-04 closure pin (`re.compile`) — now ruled

Kept from the prior report: the 89-04 plan's STOP rules say "a pre-registered figure differs" is a STOP. After feat
commit b4c2d7d798 the measured server closure gained the dynamic entry `hayes_verify.demo6_console_server:compile` and
differed from the pin. The executor did not stop: it changed the module only (a60ed4f74c, `re.fullmatch(...)`) and
disclosed it as Deviation 2 in 89-04-SUMMARY.md; the pin and pre-registered figure were never edited. **Now ruled:**
the developer accepted it after the fact, R89-C2 "Accept as deviation (Recommended)", and 89-06-PLAN states it is not
a precedent.

### Disclosed deviation: 89-06 Task 3 STOP and the VALIDATION commit

The 89-06 governance set failed `test_closed_new_phases_have_a_compliant_validation` on 89-VALIDATION.md, because
committing the initial 89-VERIFICATION.md (0fae0224ab) activated that rule before VALIDATION was brought to the close
rules (orchestrator ordering error). 89-06 was forbidden to edit VALIDATION and stopped. Under the developer ruling
"Fix VALIDATION, then resume", 4f1befe989 edited only 89-VALIDATION.md; 303131ee28 then added the SUMMARY. This makes
`rev-list --count BASE..HEAD` 4, not the pinned 3 (disclosed in 89-06-SUMMARY Deviations). The verifier ran
`tests/test_planning_record_frontmatter.py` in its set: green.

### Code review warnings: initial (CR89-WR) and gap (CR89G-WR)

| ID | Prior classification (0fae0224ab) | Now |
|---|---|---|
| CR89-WR-01 cookie not port-isolated; second launch overwrites | WARNING, needs developer disposition | CLOSED by 89-06 (port name); residual sending accepted as T-89-81; re-review confirms closed |
| CR89-WR-02 foreign unparseable cookie hides the token | WARNING | CLOSED (hand parser; reproduced cases are tests) |
| CR89-WR-03 non-ASCII approver 400 | WARNING | CLOSED (strict UTF-8) |
| CR89-WR-04 read error rendered as "not of the fixture package kind" | WARNING (against D89-10) | CLOSED (coded refusal; three truthful cases) |
| CR89-WR-05 header test misses 89-05 routes | WARNING (test coverage) | CLOSED (every ROUTES key) |
| CR89-WR-06 two guard mutants survive | WARNING (test strength) | CLOSED (mutant runs 1 failed each, executor files) |
| CR89G-WR-01 T-89-81 rationale inaccurate; Origin-less POST accepted | new | WARNING, no SC falsified, carried to Phase 90 (R89-C3) |
| CR89G-WR-02 two parser mutants survive | new | WARNING (test strength), carried to Phase 90 (R89-C3) |
| CR89G-IN-01..05 | new | Info, carried (R89-C3) |

CR89-IN-13 (kept from prior): shard-6 `collected` 1895 vs 1915 collect-only. No Phase 89 truth affected. Each plan
pinned the figure in its own commit and matched its pre-registration (1818 / 1841 / 1862 / 1880 / 1895; unsharded
10222 / 10245 / 10266 / 10284 / 10299); 89-06 added +9 (1904 / 10308). Shard-6 also lists an untracked Wave 2D file
(tests/test_dependency_supply_chain_family.py, 4 tests collected, not tracked), which explains part of the difference,
not all. Deferred to the Phase 91 re-measure. CR89-IN-01..13 are carried and untouched by 89-06.

### Human Verification Required

None for Phase 89. The browser journey, accessibility and usability checks are assigned to the Phase 91 blocking
checkpoint (D89-09; 89-VALIDATION.md manual-only row) and are listed under `deferred`. No PLAN (89-01..06) contains a
`<human-check>` block.

### Not run (disclosed)

- The full governed suite was not run (v8.0 start ruling Q7: one suite at Phase 91). The verifier ran 247 tests over
  the nine files named for this re-verification plus the v2.1 byte-pin node. `test_demo0_execution_path_reconciliation.py`
  other than that node, and the wider 89-06 governance set, were not re-run by the verifier (89-06-SUMMARY reports it).
- The WR-06 reviewer mutants and the CR89G-WR-02 parser mutants were not re-run by the verifier; WR-06 mutant results
  are read from the executor's files C:/temp/v80-p89/89-06-mutant-*.txt.
- The 89-06 RED run was not reproduced; the record is 89-06-red.txt plus the commit split.
- The module no-argument entry-point check and the socketless header spot-check from the initial run were not repeated
  (the header behavior is now a passing test).

### Gaps Summary

No gaps. Every roadmap success criterion and all 50 plan must-haves hold at 2a275fd657, checked by verifier-run
commands and code reads. CR89-WR-01..06 are closed. The remaining open items are CR89G-WR-01 (an inaccurate accept
rationale: an Origin-less POST from a cookie-holding loopback service is accepted; it falsifies no written SC because
that request carries the correct token) and CR89G-WR-02 (two surviving parser mutants), both carried to Phase 90 by
the developer's R89-C3, plus the deferred Phase 91 items.

---

_Verified: 2026-12-17T21:56:19Z_
_Verifier: Claude (gsd-verifier)_
