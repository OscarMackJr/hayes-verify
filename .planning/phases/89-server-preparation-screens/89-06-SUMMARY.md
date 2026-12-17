---
phase: 89-server-preparation-screens
plan: 06
subsystem: demo6-console
gap_closure: true
tags: [RCSRV-02, RCSRV-03, RCPREP-01, RCPREP-02, D89-01, D89-04, D89-07, D89-08, D89-10, CR89-WR-01, CR89-WR-02, CR89-WR-03, CR89-WR-04, CR89-WR-05, CR89-WR-06]
requires:
  - "89-05: the review routes, ROUTES, route_path, SECURITY_HEADERS, the socketless driver; shard-6 1895 / unsharded 10299"
provides:
  - "src/hayes_verify/demo6_console_server.py: cookie_name(port), hand-written cookie_token(values, name), strict UTF-8 form decoding, _get_target refusing a non-OK package-kind result"
  - "src/hayes_verify/demo6_console_pages.py: render_target's three truthful kind cases"
  - "tests: 7 new + 1 edited server tests (37), 1 edited pages test (21), 2 new core tests (26); shard-6 1904, unsharded 10308"
affects: [89, 90, 91]
tech-stack:
  added: []
  patterns:
    - "port-carrying cookie name hv_console_token_<port>, used for both Set-Cookie and the lookup"
    - "pure string-method Cookie parsing: exactly one header, exactly one exact-name pair, non-empty value"
key-files:
  created:
    - .planning/phases/89-server-preparation-screens/89-06-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console_server.py
    - src/hayes_verify/demo6_console_pages.py
    - tests/test_demo6_console_server.py
    - tests/test_demo6_console_pages.py
    - tests/test_demo6_console_core.py
    - tests/suite_shards.json
key-decisions:
  - "Disclosures 1-10 of 89-06-PLAN.md, each an agent pick (Q8), not a ruling"
requirements-completed: []
requirements-contributed: [RCSRV-02, RCSRV-03, RCPREP-01, RCPREP-02]
duration: about 60 min (including the Task 3 STOP)
completed: 2026-12-17
---

# Phase 89 Plan 06: CR89-WR-01..06 gap closure Summary

The console cookie is now named per port (`hv_console_token_<port>`) and read by a hand-written exact-name parser. Form
input is decoded as strict UTF-8, so `José` is accepted. The Target screen refuses with CONSOLE_STAGE_ERROR 500 when the
package kind cannot be read. A header test now drives every route. Two new core tests kill both workspace-guard mutants.

## Ruling applied (verbatim)

R89-C1 (89-CHECKPOINT-CLOSE.md), selection: "Gap plan now, all six (Recommended)". The option as presented:

> Plan and execute a Phase 89 gap plan, RED-first: port in the cookie name plus an accept threat row (WR-01), a
> hand-written Cookie parser (WR-02), strict UTF-8 form decoding (WR-03), a truthful page when the kind is unreadable
> (WR-04), header test over every route (WR-05), and tests that kill both mutants (WR-06). Then re-review, re-verify and
> close. The 13 Info items are carried.

Task 3 STOP ruling (developer, given in-session to the orchestrator on 2026-12-17 and relayed to this executor):
"Fix VALIDATION, then resume (Recommended)". The orchestrator applied it in its own commit 4f1befe989, which touches only
89-VALIDATION.md.

## Decisions honoured (verbatim from 89-CONTEXT.md)

These are excerpts. Bullets with sub-items are quoted up to the part this plan touches; the full text is at the line
cited.

- (89-CONTEXT.md:42) "**D89-01: Fix the core items first.** The first plan fixes these, before any adapter code. Each fix is RED-first,
  and each has a named test."
- (89-CONTEXT.md:80) "**D89-04: The token is given once in the URL, then kept in a cookie.**" ... "The first request with a valid token sets an `HttpOnly; SameSite=Strict` cookie, then 303-redirects to the same
    path without the query, so the token leaves the address bar." ... "Every later request, GET or POST, needs the cookie. A missing or wrong token gets a coded refusal page. That page
    echoes no input."
- (89-CONTEXT.md:96) "**D89-07: No JavaScript, and a strict set of security headers.**" ... "Pages are plain HTML forms. Every response carries:" (the header list follows at :98-).
- (89-CONTEXT.md:106) "**D89-08: Coded refusals render as a page.** Every `ConsoleResult` code from the core renders as a page that shows
  the code and a fixed, plain explanation. It shows no traceback, path or raw value (C7 form, D88-07). For
  CONSOLE_ENVELOPE_MALFORMED it also shows the exit code and points to the run listing (D89-01, WR-02)."
- (89-CONTEXT.md:120) "**D89-10: A shape check plus a notice.**" ... "Show the package kind from `demo3_fixture_run.document_kind_of` over the pinned applicability records." ... "Claim nothing about the target itself."

Other Phase 89 rulings: R89-P1 "Pin {html,http,urllib} (Recommended)" and R89-P2 "secrets.compare_digest (Recommended)".
Both hold: the extra tops are unchanged and the closure is byte-equal.

## Agent picks (Q8), not rulings

Disclosures 1-10 of 89-06-PLAN.md were applied as written, and each is an agent pick (Q8), not a ruling. In brief:
- **(1)** `cookie_name(port)` returns `COOKIE_NAME + "_" + str(port)`, and both the Set-Cookie line and the lookup use it.
- **(2)** The residual cross-port send is accepted as T-89-81.
- **(3)** The hand parser refuses a duplicate pair and uses no regex and no try/except.
- **(4)** `from http import cookies` is removed: import lines go from 13 to 12, and `http` stays a top.
- **(5)** `parse_qs` uses `encoding="utf-8", errors="strict"`.
- **(6)** `_get_target` passes a non-OK kind result to `handler._refuse(kind.code)`.
- **(7)** `render_target` has three cases: the fixture kind, another kind shown in `<code>`, and "carry no recognised package kind".
- **(8)** The new header test sits beside the 11-case test.
- **(9)** The type-leg test never calls `pinned_package_kind`.
- **(10)** The fix commit switches exactly three existing test lines to `COOKIE_PAIR_NAME`.

Test names, also agent picks (Q8), not rulings. Nine are new and two are edited:
- New, `tests/test_demo6_console_server.py`:
  - `test_the_cookie_name_carries_the_bound_port`
  - `test_two_consoles_on_different_ports_keep_separate_cookies`
  - `test_a_foreign_cookie_does_not_hide_the_console_cookie`
  - `test_exactly_one_exact_name_cookie_pair_counts`
  - `test_a_non_ascii_approver_round_trips_and_invalid_utf8_is_refused`
  - `test_an_unreadable_package_kind_is_refused_and_claims_no_kind`
  - `test_every_route_response_carries_the_security_headers`
- New, `tests/test_demo6_console_core.py`:
  - `test_the_type_leg_refuses_a_non_workspace_and_a_subclass`
  - `test_pinned_package_kind_refuses_a_foreign_store_workspace`
- Edited:
  - `tests/test_demo6_console_server.py::test_a_form_with_unknown_duplicate_or_non_ascii_fields_is_refused`
  - `tests/test_demo6_console_pages.py::test_the_target_screen_shows_the_shape_check_and_the_package_kind`

## Warnings closed

| Warning | Fix commit | Named tests |
|---|---|---|
| CR89-WR-01 | a952a54ee1 (RED c10c494ef3) | test_the_cookie_name_carries_the_bound_port, test_two_consoles_on_different_ports_keep_separate_cookies; residual exposure is accept row T-89-81 |
| CR89-WR-02 | a952a54ee1 (RED c10c494ef3) | test_a_foreign_cookie_does_not_hide_the_console_cookie, test_exactly_one_exact_name_cookie_pair_counts |
| CR89-WR-03 | a952a54ee1 (RED c10c494ef3) | test_a_non_ascii_approver_round_trips_and_invalid_utf8_is_refused, edited test_a_form_with_unknown_duplicate_or_non_ascii_fields_is_refused |
| CR89-WR-04 | a952a54ee1 (RED c10c494ef3) | test_an_unreadable_package_kind_is_refused_and_claims_no_kind, edited test_the_target_screen_shows_the_shape_check_and_the_package_kind |
| CR89-WR-05 | test only, c10c494ef3 (green after a952a54ee1) | test_every_route_response_carries_the_security_headers |
| CR89-WR-06 | test only, c10c494ef3 | test_the_type_leg_refuses_a_non_workspace_and_a_subclass, test_pinned_package_kind_refuses_a_foreign_store_workspace |

## Pre-registered figures as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| process check | 0 | 0 before every run |
| porcelain N0 | 266 | 266 at dispatch and after every commit |
| server / core / pages collected | 30/24/21 -> 37/26/21 | 30/24/21 -> 37/26/21 |
| six demo6 files collected | 182 -> 191 | 191 (collect6) |
| shard-6 / unsharded | 1895/10299 -> 1904/10308 | `shard-6 1895 10299 True` -> 1904/10308 |
| Task 1 RED run | exit 1, 9 failed, 75 passed | exit 1, `9 failed, 75 passed in 9.06s`; non-assertion 0; forbidden grep 0; core FAILED 0 |
| RED-line counts at RED | type_leg 1, kind_guard 1 | 1, 1 |
| Task 2 green run | exit 0, 103 passed | exit 0, `103 passed in 19.80s` |
| RED-line counts at green (7 labels) | each 1 | each 1 |
| mutant type_leg | exit 1, 1 failed, 25 passed, named test | exit 1, `1 failed, 25 passed in 4.46s`, FAILED test_the_type_leg_refuses_a_non_workspace_and_a_subclass |
| mutant kind_guard | exit 1, 1 failed, 25 passed, named test | exit 1, `1 failed, 25 passed in 5.01s`, FAILED test_pinned_package_kind_refuses_a_foreign_store_workspace |
| demo6_console.py after mutants | unchanged | core_clean 0 |
| server closure | byte-equal to 89-05-closure.txt | CLOSURE_EQUAL |
| server import lines | 13 -> 12 | 13 -> 12 |
| noqa server / pages / core | 0/0/7 | 0/0/7 |
| forbidden grep, server | 0 | 0 |
| `cookie_name(state.port)` / `_refuse(kind.code)` / `encoding="utf-8"` / old sentence | 2 / 1 / >=1 / 0 | 2 / 1 / 1 / 0 |
| fix-commit test diff | 6 | 6 |
| commits made by this plan | 3 | 3 (c10c494ef3, a952a54ee1, this SUMMARY); `rev-list --count BASE..HEAD` is 4 because of the ruled commit 4f1befe989 (see Deviations) |
| SC1 | 0 | 0 |

## Evidence lines

- RED: see C:/temp/v80-p89/89-06-red-evidence.txt. Each failure is an assertion error:
  - `assert 400 == 422`
  - Set-Cookie name mismatch
  - `assert 403 == 200`
  - `assert 400 == 303`
  - `assert 200 == 500`
  - `(('GET', 'target'), 500)`
  - the pages assertion that `NO_KIND_TEXT` is present
- post1: exit 0, `18 passed in 108.04s`.
- Governance set, first run (89-06-set.txt): exit 1, `1 failed, 433 passed in 297.16s`. The only failure was
  test_closed_new_phases_have_a_compliant_validation, on 89-VALIDATION.md. This was the STOP.
- Governance set, after 4f1befe989 (89-06-set2.txt): exit 0, `434 passed in 169.24s (0:02:49)`, no failed/error line other than RED lines.
- collect6 `191 tests collected in 0.93s`; walk `DANGLING 0`; SC1 `0`; v2.1 byte-pin name grep in the set `0`.
- Ruff: `All checks passed!` on every edited file. Format check: `2 files already formatted` (Task 1) and `3 files already formatted` (Task 2).
- Interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- post2: recorded in the handoff report, because it runs after this commit.

## Deviations from Plan

1. **Task 3 STOP and the ruled VALIDATION commit.** The first governance-set run failed
   test_closed_new_phases_have_a_compliant_validation on three items in 89-VALIDATION.md:
   - `status ['draft']`
   - `nyquist_compliant ['false']`
   - `wave_0_complete ['false']`

   The failure was there before this plan. Running `judge()` gives no items at 0fae0224ab~1 and the same three items at
   0fae0224ab, at BASE and at HEAD. The executor stopped as the plan requires and wrote no SUMMARY. The developer ruled
   "Fix VALIDATION, then resume (Recommended)", and the orchestrator committed 4f1befe989, which touches only
   89-VALIDATION.md. Because of that commit, `git rev-list --count d6a6aeec84..HEAD` is 4, not 3. The plan's
   HEAD~2/HEAD~1 audit is therefore done by sha:
   - c10c494ef3 holds exactly the four Task 1 files;
   - a952a54ee1 holds exactly the three Task 2 files;
   - this commit holds only 89-06-SUMMARY.md.

   This plan still made 3 commits.
2. **Formatting fixed by hand, with no change in behaviour.**
   - Task 1: three spots in the new tests, fixed before the RED commit as the amended plan requires.
   - Task 2: two lines in the server module that ran too long after the `cookie_name(state.port)` change.
3. **Small additions inside the RED commit.**
   - The shared helpers `_with_cookie` and `_corrupt_pinned_copy`.
   - In the header test, a final `set(driven) == set(CASE_KEYS)` check beside the required up-front
     `set(CASE_KEYS) == set(server.ROUTES)`.

No forbidden command was attempted. No socket was bound and `main` was never called. Every disarm was in memory.

CR89-IN-01..13 carried, not touched.

## Threat register

T-89-81..93 are as in 89-06-PLAN.md. T-89-81 (the cookie is still sent to every 127.0.0.1 port) is an `accept` row.
