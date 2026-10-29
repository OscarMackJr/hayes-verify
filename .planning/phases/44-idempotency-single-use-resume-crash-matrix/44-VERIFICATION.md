---
phase: 44-idempotency-single-use-resume-crash-matrix
verified: 2026-10-29T00:55:39Z
status: gaps_found
score: 4/5 success criteria verified (SC5 partial -- the write boundaries of the BLOCKED/FAILED seal sources T-44-53c names have no crash-matrix row, and that item is unruled)
overrides_applied: 0
head: 28a7a7a44c
gaps:
  - truth: "SC5 / IDEM-06: a table-driven crash matrix stops a run at every write boundary ... and removing one boundary from the matrix makes a completeness test fail"
    status: partial
    reason: "The matrix covers the clean run (24 rows, D44-15/R44-07), the RESUME-drift BLOCKED and SEAL_FAILED_INTERRUPTED recovery seals (R44-31, 44-12) and the VERIFY_PACKAGE_THEN_SEAL seal (R44-47, 44-14), each with a completeness check. The publishes of the input-check, resume-authorization and ledger-race BLOCKED seals, SEAL_BLOCKED_SPENT, the FINISH_SEAL branch as its own source and the fresh FAILED seal have no row, and a new publish on those paths would not fail any completeness test. These paths rest only on the planner-authored accept rows T-44-53c (44-12-PLAN.md:442) and T-44-55c (44-14-PLAN.md:621). R44-47's Scope says they 'have not been ruled'. No developer ruling accepts them."
    artifacts:
      - path: "tests/test_run_service_crash_matrix.py"
        issue: "ROWS, RECOVERY_ROWS (paths 'drift' and 'interrupted' only) and VERIFY_ROWS. No rows for the seal sources listed in the reason."
    missing:
      - "A developer ruling on the T-44-53c remainder: either a gap plan adding rows and completeness for those seal paths (R44-47's unselected option 'Gap plan: all uncovered paths'), or the developer's own acceptance of the residual (then recorded as an override with that ruling cited). The verifier cannot supply either."
deferred:
  - truth: "WR44-03 (44-REVIEW.md:166): VERIFY_PACKAGE_THEN_SEAL seals FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION beside a package.json that may be valid when today's supplied inputs fail to reproduce it. This conflicts with D44-14's literal 'no run ends FAILED beside a valid package', and under R44-13 every later duplicate of that run answers 33. R44-43 (q1-a) widened the surface to any uncoded Exception on that path (44-REVIEW-GAPCLOSURE-2.md, 'Deferred and accepted items')."
    addressed_in: "Tech debt, by developer ruling R44-29 'Defer to tech debt (Recommended)'. No later v6.0 phase names it, because it needs a design ruling on D44-14/R44-13 first."
    evidence: "44-RULINGS-REVIEW.md R44-29. Pinned as it stands by tests/test_run_service_resume.py::test_a_durable_package_that_does_not_rebuild_seals_failed, ::test_a_duplicate_of_a_failed_interrupted_run_beside_an_unmatched_package_is_not_intact and ::test_an_uncoded_rebuild_error_is_sealed_not_raised."
---

# Phase 44: Idempotency, Single Use, Resume & Crash Matrix -- Verification Report

**Phase goal (ROADMAP.md:2001-2006):** Repeating, retrying or interrupting a run can never create a
second consumption or a run with no outcome. A duplicate request returns the existing record. An
authorization is consumed at most once, by a record that cannot be overwritten. BLOCKED and FAILED
are both final for their request (Q10). Resume works only before consumption. A crash matrix proves
what every write boundary leaves behind. The developer rules the request identity model, the
consumption boundary, the crash-point set and the resume rules, either in this phase's discussion
or at a checkpoint.

**Requirements:** IDEM-01, IDEM-02, IDEM-03, IDEM-04, IDEM-05, IDEM-06.

**Verified:** 2026-10-29T00:55:39Z at HEAD `28a7a7a44c`, branch `planning/aa4-d8-milestone`.
`git diff --name-only 424281070e HEAD` names only `44-FULL-SUITE.md`, so the code verified here is
the code the full suite ran on.
**Status:** gaps_found. One criterion, SC5, is partly met. What is missing needs a developer ruling.
**Re-verification:** No. This is the phase's first VERIFICATION.md.

**Method.** I read the code and the tests. I ran nine named test files one at a time, in sequence,
in one background script, with `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
<file>`, with no `--basetemp`, and with no other python process running. I did not run the full
suite, the DEMO-0 sweep or any multi-file subset. Nothing ran live and no network was used. I
settle no refusal-path or fail-open question here by probing values. Those questions are settled
by the three reviews and the developer's rulings, and I cite them.

## Goal achievement: success criteria

| # | Criterion (ROADMAP.md:2009-2021) | Status | Evidence |
|---|---|---|---|
| 1 | A named test changes each bound field in turn and shows a different identity. It shows the same identity across two submissions at different times. A planted volatile field in the identity makes it fail. | VERIFIED | `tests/test_run_service_identity.py::test_each_bound_field_changes_the_identity_end_to_end` changes all six `REQUEST_FIELDS` and the EMS commit, one at a time. It asserts the changed set equals `REQUEST_FIELDS`, gets 7 distinct run ids, and shows that reordering `control_ids` does not move the id. `::test_the_identity_is_the_same_across_two_submissions_at_different_times` runs `run()` at `12:00:00Z` and `12:00:07Z` into fresh stores and gets the same run id, byte-identical manifests, and manifest sha256 `570ccc19...0687`. Planted negative control: `::test_the_production_identity_is_load_bearing_end_to_end` (added under R44-35) plants `submitted_at_utc` into the production `request_contract.identity_of`. The two end-to-end run ids and manifests then split, and they return to the baseline once restored. `::test_a_planted_volatile_identity_member_is_detected` shows `identity_stable_across` turning False. Wiring: `run_id_for` hashes `identity_of` (`run_service_request.py:277-302`), and `_existing_run` computes the id through it (`run_service_entry.py:936`). File result: `5 passed in 8.66s`. GR44-05 is accepted as known (below). |
| 2 | A duplicate request returns the existing record. A named test shows the store is byte-identical before and after it, with no second consumption. | VERIFIED | `tests/test_run_service_duplicate.py::test_a_duplicate_leaves_the_store_byte_identical_and_publishes_nothing` covers SEALED, BLOCKED and FAILED runs. It checks every file's bytes and `st_mtime_ns` before and after, and it checks `store._publish_exclusive` is never called, zero `_acquire_document` and zero `_fixture_manifest` calls, one ledger file (none for BLOCKED), one run directory and no journal. `::test_a_duplicate_of_a_sealed_run_returns_the_existing_record` pins `RUN_EXISTS` with the stored terminal sha256 `f92ab076...` and package sha256 `94826fc0...`. `::test_a_duplicate_of_a_blocked_or_failed_run_returns_its_original_exit` gives 30 and 31 (D44-07). D44-08: `::test_a_duplicate_of_a_tampered_run_is_refused_with_exit_33` plants into the chain, seal, package and manifest. Each gives `STORE_LOG_NOT_INTACT`, exit 33, with no publish. Negative control: `::test_the_duplicate_check_is_load_bearing` disarms `_existing_run`, which gives `STORE_RECORD_EXISTS`. `::test_the_duplicate_path_calls_no_store_writer` makes all five writers raise. Code: `_existing_run` `run_service_entry.py:892-960`. File result: `13 passed in 3.76s`. |
| 3 | A second consumption attempt, an expired authorization and a consumed authorization are each refused and leave the store byte-identical. A run blocked before consumption consumes nothing. A FAILED run's authorization is spent, and a further attempt is a new request with a new identity. | VERIFIED under the developer's scoped reading R44-03, with WR44-06 accepted (R44-32) | "Byte-identical" is read as R44-03 ruled it ("Scoped reading (Recommended)", 44-RULINGS-RESEARCH.md:57-70): `consumed/` and `runs/` are byte-identical with exactly one new journal entry, and the race loser leaves `consumed/` byte-identical and is sealed BLOCKED. `tests/test_run_service_single_use.py::test_an_expired_authorization_cannot_start_a_run` and `::test_a_consumed_authorization_cannot_start_a_run` (through `run` and through `main`, which reads the ledger itself, D44-03) each journal exactly one entry, with runs and ledger unchanged. `::test_sc3_a_second_consumption_attempt_leaves_the_ledger_byte_identical`: the run seals BLOCKED `SVC_RESUME_AUTHORIZATION_REFUSED`, cause `SVC_AUTHORIZATION_ALREADY_CONSUMED`, exit 30, the ledger is unchanged, and a direct second `publish_consumption` is `STORE_RECORD_EXISTS`. Write-once ledger: `tests/test_run_service_ledger.py::test_a_second_consumption_of_one_authorization_is_refused_whichever_run_attempts_it`. `::test_a_run_blocked_before_consumption_consumes_nothing` covers all 7 BLOCKED rows with no ledger and no CONSUMED event. `::test_a_failed_run_spends_its_authorization_and_a_further_attempt_is_a_new_request`: the same request is RUN_EXISTS 31 with the store byte-identical, and a new authorization gives a new run id that seals. `::test_blocked_and_failed_are_final_for_their_request` also checks that no lifecycle transition leaves a final state. Ledger-race negative control: `tests/test_run_service_resume.py::test_the_race_loser_seal_is_load_bearing`. Code: the ledger publish and race branch are at `run_service_entry.py:1173-1206`. File results: single_use `7 passed in 2.48s`, ledger `21 passed in 2.21s`, consumption `9 passed in 0.21s`. Accepted residual: WR44-06 (below). |
| 4 | Resume before consumption re-verifies every manifest digest and refuses when one input is changed (planted drift control). Resume after consumption is refused. | VERIFIED | `tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding` is parametrized over 10 bindings. Four are real drifts (request record, authorization record, Hayes commit, fixture corpus) and six are planted into `chain.manifest_for` (request digest, profile digest, EMS pin, control ids, target, commit). Each seals BLOCKED `SVC_RESUME_INPUT_CHANGED` with the binding upper-cased as cause, exit 30, with nothing consumed and zero acquisitions. `tests/test_run_service_recovery.py::test_the_drift_bindings_are_the_manifest_fields_less_kind_and_run_id` ties the binding list to the manifest fields. Planted drift control: `::test_the_drift_check_is_load_bearing` disarms `_resume_drift`, and the changed commit then seals SEALED. Authorization at resume (D44-11): `::test_resume_rechecks_the_authorization_at_the_resume_instant` and `::test_the_resume_authorization_check_is_load_bearing`. After consumption (D44-13, the ruled form of "refused"): `::test_resume_after_consumption_seals_failed_interrupted_without_acquiring` (CONSUMED, ACQUIRING and EVALUATING, exit 31, zero acquisitions and rebuilds, ledger unchanged) and `::test_a_crash_between_the_ledger_record_and_consumed_appends_consumed_first`. WR44-02 fix: `::test_resume_with_an_unreadable_fixture_directory_is_refused_35_writing_nothing`. File result: `40 passed in 12.25s`. GR44-03 is accepted as known (below). |
| 5 | A table-driven crash matrix stops a run at every write boundary on a counting fixture transport. For each it asserts the on-disk residue and the next invocation's action. No row yields a second consumption or an accepted run without a terminal outcome. Removing one boundary from the matrix makes a completeness test fail. | **PARTIAL (gap)** | **Met for the ruled crash set.** `tests/test_run_service_crash_matrix.py::ROWS` has 24 literal rows (AST-checked by `::test_the_rows_are_spelled_by_hand`): both sides of the 11 clean-run publishes plus the journal publish (D44-15, R44-07). The crash is the `BaseException` `SimulatedCrash`, and acquisition is counted at `_acquire_document` (D44-16, R44-05). `::test_crash_matrix_rows` asserts each row's residue temp, action, end state, exit, stopped_at, acquisitions, rebuilds, ledger and journal. `::test_each_row_dispatches_its_action_and_consumes_at_most_once` records the action the entry actually dispatched and counts CONSUMED events from the run log (WR44-04, IN44-01 fixes). Its real-second-consumption control is `::test_the_consumption_check_fires_on_a_real_second_consumed_event`. `::test_no_row_yields_a_second_consumption_or_an_accepted_run_without_an_outcome` passes. Completeness: `::test_every_write_boundary_has_two_rows`, with the controls `::test_the_completeness_check_fires_when_a_row_is_dropped` and `::test_the_completeness_check_fires_when_a_publish_is_added`. The same structure covers RECOVERY_ROWS (`drift`, `interrupted`; R44-31) and VERIFY_ROWS (R44-47, 44-14). Their controls are `::test_the_recovery_completeness_check_fires_when_a_publish_is_added` and `::test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish`. File result: `89 passed in 30.64s`. **Not met:** the write boundaries of the input-check, resume-authorization and ledger-race BLOCKED seals, SEAL_BLOCKED_SPENT, the FINISH_SEAL branch as its own source and the fresh FAILED seal have no row. A new publish there would fail no completeness test. These are the T-44-53c remainder, which is unruled (open item 1). |

**Score:** 4/5. SC5 is partial.

**Goal clause "ruled by the developer".** The developer selected D44-01..D44-19 at the
orchestrator's own AskUserQuestion on 2026-10-24 (44-CONTEXT.md:42, 44-DISCUSSION-LOG.md). They
cover:
- the identity model, carried forward unchanged from D41-01 (D44-05..07);
- the consumption boundary (D44-01..04);
- the resume rules (D44-09..14);
- the crash-point set (D44-15/16).

The other rulings are R44-01..R44-10 (44-RULINGS-RESEARCH.md), R44-11..R44-14
(44-RULINGS-PLAN.md), R44-15..R44-24 (44-RULINGS-EXECUTE.md) and R44-25..R44-50
(44-RULINGS-REVIEW.md, 26 Selection lines). Only the developer's verbatim Selection lines count as
rulings. Agent-authored text in plans, SUMMARYs or reviews is not a ruling, and I count none of it
as one. The goal clause is met. The crash-point set the developer ruled (D44-15) is "both sides of
every publish on the run path", and its remainder is the open item below.

**Phase 43 residuals T-43-12 and T-43-52: closed on the next invocation.** 43-VERIFICATION.md
deferred both to Phase 44. Within one invocation the behaviour is unchanged, as D44-17 required. The
three Phase 43 tests that pin it stay in `tests/test_run_service_entry.py`, and a diff of that file
over the phase range shows no hunk in them. Phase 44 closes both at the next invocation (D44-13):
- **T-43-12**, a store refusal mid-run or while sealing:
  `tests/test_run_service_crash_matrix.py::test_t_43_12_a_store_refusal_mid_run_or_while_sealing_is_sealed_by_the_next_invocation`.
  Its three legs first reproduce the unsealed exit-33 residue, with `_checker == ("TERMINAL_RUN_UNSEALED",)`.
  The next invocation then seals:
  - FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` at CONSUMED;
  - FAILED interrupted at EVALUATING;
  - BLOCKED `SVC_APPLICABILITY_NOT_BOUND` at AUTHORIZED.

  Each leg ends with `_checker == ()` and at most one ledger record.
- **T-43-52**, an uncoded exception before CONSUMED:
  `::test_t_43_52_an_exception_before_consumption_is_resumed_by_the_next_invocation`. The raise
  leaves the run at AUTHORIZED with no ledger record and zero acquisitions. The next invocation
  resumes it to SEALED with exactly one acquisition and one ledger record.

## Deferred items

| # | Item | Addressed in | Evidence |
|---|---|---|---|
| 1 | **WR44-03.** VERIFY_PACKAGE_THEN_SEAL seals FAILED interrupted beside a package that may be valid when today's inputs fail to rebuild it. This contradicts D44-14's literal text, and per R44-13 every later duplicate then answers 33. R44-43 widened it to any uncoded `Exception` on that path. | Tech debt. **Deferred by the developer's ruling R44-29** "Defer to tech debt (Recommended)". It needs a design ruling on D44-14/R44-13 first. No later v6.0 phase names it. This is a deferral, not a pass. | 44-RULINGS-REVIEW.md R44-29. The current behaviour is pinned by `test_a_durable_package_that_does_not_rebuild_seals_failed`, `test_a_duplicate_of_a_failed_interrupted_run_beside_an_unmatched_package_is_not_intact` and `test_an_uncoded_rebuild_error_is_sealed_not_raised` (all in `tests/test_run_service_resume.py`). |

## Open items (unruled)

1. **T-44-53c remainder: NOT RULED.** R44-47 ("Gap plan: add VERIFY seal rows") authorized only the
   VERIFY_PACKAGE_THEN_SEAL rows, and 44-14 added them (`70e65cac16`). R44-47's Scope reads: "It
   does not rule on the other paths T-44-53c names (input-check, resume-authorization and
   ledger-race BLOCKED seals, SEAL_BLOCKED_SPENT). Those remain covered only by the planner's
   unruled accept row; they have not been ruled."
   - 44-14's own T-44-55c row (44-14-PLAN.md:621) adds two more sources to the uncovered list: the
     FINISH_SEAL branch as its own source and the fresh FAILED seal. That row states that it "is
     not a ruling, claims no coverage".
   - The developer has not accepted these paths. I infer no ruling for them.
   - They are the reason SC5 is partial. The decision is the developer's: a gap plan, or the
     developer's own acceptance.

## Accepted and covered dispositions (developer rulings, carried individually)

- **WR44-06: accepted with rationale (R44-32 "Accept with rationale (Recommended)").** R44-32 asked
  for a threat row with disposition accept, citing R44-08. It is recorded here:

  | Threat ID | Category | Component | Disposition | Rationale |
  |---|---|---|---|---|
  | WR44-06 (R44-32) | Elevation | An authorization consumed before Phase 44 has a CONSUMED event but no ledger record. `read_consumed_ids` reads only `consumed/`, so a *different* request naming that id can pass stage 3, win `publish_consumption` and consume it a second time. | accept | R44-08 "Seal FAILED interrupted (Recommended)": no retroactive ledger record is ever written. `LEDGER_LIMITATION` (kept byte-unchanged under R44-02) discloses it on the legacy record. Resuming or back-filling the legacy run itself is T-44-19, mitigated by `test_a_legacy_consumed_run_without_a_ledger_record_seals_failed_and_writes_no_ledger_record`. |

  R44-32 also names the phase's security record. No `44-SECURITY.md` exists yet, so that half is
  still to be written.
- **GR44-03: accepted as known (R44-49 "Accept all four as known").** RESUME reads the fixture
  digest twice. A read that succeeds the first time and fails the second permanently seals BLOCKED
  `SVC_RESUME_INPUT_CHANGED` with cause `FIXTURE_CORPUS_SHA256`, not "unreadable". It is not a
  fail-open.
- **GR44-04: accepted as known (R44-49).** The old ledger-count "second consumption" checks are
  vacuous: the ledger is keyed by authorization id, so its count is at most 1. They still make their
  old claims (`row_problems`, the planted `("ledger", 2)`, and `test_no_row_yields_...` through
  `max(ledger) == 1`). The real check is `test_each_row_dispatches_its_action_and_consumes_at_most_once`.
- **GR44-05: accepted as known (R44-49).** The old wrapper-disarm identity test
  (`test_the_volatile_member_detector_is_load_bearing`) and its "load-bearing" header bullet remain.
  It disarms a test-local helper.
- **GR44-06: accepted as known (R44-49).** The crash-matrix module header does not describe the
  44-12 additions, and at `:19-21` it still calls 44-09 future work.
- **IN44-02** (R44-38), **IN44-03** (R44-39), **GC44-02** (R44-41) and **GC44-03** (R44-42) are
  accepted with rationale.
- **IN44-04, IN44-05 and IN44-06** are recorded as covered by R44-09, R44-02 and R44-11, per R44-40
  "Record as ruled (Recommended)".
- **Fixed as ruled:**
  - CR44-01 (R44-25, 44-10);
  - WR44-01 (R44-27, R44-43 q1-a, R44-45);
  - WR44-02 (R44-28);
  - WR44-04, WR44-05 in part, WR44-07 (R44-44 q2-a), WR44-08, WR44-09 and IN44-01 (R44-30..37,
    44-11..44-13);
  - GC44-01 (R44-36);
  - GR44-01 for the VERIFY path only (R44-47), and GR44-02 (R44-48), both in 44-14.

  44-REVIEW-GAPCLOSURE-2.md's verdict table records these as closed, with WR44-05 "Not closed in
  full". I cite the table and do not re-adjudicate it. 44-14 itself has had no review round: no
  review file covers commits `70e65cac16` and `4b578f661d`. No ruling required one.

## Required artifacts

| Artifact | Status | Details |
|---|---|---|
| `src/hayes_verify/run_service_recovery.py` (221 lines) | VERIFIED | The pure, total `decide` table with eight actions (D44-18). Totality, reachability and rule-drop tests are in `tests/test_run_service_recovery.py` (`11 passed in 0.18s`). Its closure, network, clock/env, writer and token gates are in `tests/test_run_service_recovery_gates.py` (`7 passed in 0.54s`), which plants impure modules. The tripwire `len(outside) == 59` is at `tests/test_demo1a_profile_boundaries.py:1154`. |
| `src/hayes_verify/run_service_entry.py` (1612 lines) | VERIFIED | `_on_disk_state` `:692`, `_sealed_consistent` `:759`, `_finishable` `:783`, `_resume_drift` `:795`, `_spent_by_another_run` `:832`, `_verified_rebuild` `:846`, `_existing_run` `:892`, `_run_opened` `:1134` (ledger, then CONSUMED, `:1173-1206`), `main` `:1548` (reads the ledger at `:1589`). |
| `src/hayes_verify/run_service_store.py`, `run_service_chain.py`, `run_service_terminal.py` | VERIFIED | The ledger publish/read, the consumption record builder and checker, and the new SVC codes. Over the phase range (`7b15ba62e4..HEAD`): store +111, chain +96, terminal +26. |
| `schemas/run_service_consumption_record.schema.json` | VERIFIED | 55 lines, sha256 `a84aba3dd2aa3d59e089b153fd43b21ddfda7fed20f38705ff6fe25803408fb1`. It is closed (`test_the_consumption_schema_is_closed_and_every_string_is_constrained`). |
| `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, `docs/demo3/FIXTURE_RUN_PACKAGE.json` | UNCHANGED | `git diff --quiet 7b15ba62e4 HEAD -- <both>` exit 0. |
| `pyproject.toml` | UNCHANGED | `git diff --quiet 7b15ba62e4 HEAD -- pyproject.toml` exit 0. |

## Key links

| From | To | Via | Status |
|---|---|---|---|
| `run()` | `_existing_run` / `recovery.decide` | `run_service_entry.py:950`. The dispatched action is recorded per row by `dispatch_recorder`. | WIRED |
| `_run_opened` | `store.publish_consumption`, then the CONSUMED event | `:1174`, `:1204` | WIRED. Ledger before CONSUMED is pinned by `test_a_run_publishes_its_ledger_record_before_consumed`. |
| `main()` | `store.read_consumed_ids` | `:1589` | WIRED. Tested by `test_a_consumed_authorization_cannot_start_a_run` (main leg). |
| `_existing_run` VERIFY branch | `_rebuild_document` (uncounted) / `_seal` | `:1098-1115` | WIRED. Rows 18-19 and VERIFY_ROWS. |
| `request_contract.run_id_for` | `identity_of` | `run_service_request.py:299-302` | WIRED. The end-to-end plant in SC1. |

## Behavioral spot-checks and test runs

Each file ran in its own process, in sequence, from a background script
(`C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/c49a8fc8-d0e9-461d-baa2-5ca1b5761f07/scratchpad/44v/run_targeted.sh`).
I read each result from its summary line, not from a piped exit code.

| File | Result |
|---|---|
| tests/test_run_service_identity.py | 5 passed in 8.66s |
| tests/test_run_service_duplicate.py | 13 passed in 3.76s |
| tests/test_run_service_single_use.py | 7 passed in 2.48s |
| tests/test_run_service_consumption.py | 9 passed in 0.21s |
| tests/test_run_service_ledger.py | 21 passed in 2.21s |
| tests/test_run_service_recovery.py | 11 passed in 0.18s |
| tests/test_run_service_recovery_gates.py | 7 passed in 0.54s |
| tests/test_run_service_resume.py | 40 passed in 12.25s |
| tests/test_run_service_crash_matrix.py | 89 passed in 30.64s |

Total: 202 passed and 0 failed. No probes are declared for this phase.

**Full suite (cited, not re-run).** `44-FULL-SUITE.md` (`28a7a7a44c`) records the governed six-shard
suite at frozen commit `424281070e`, which is 44-14's final code. It was run under R44-50 "Run it
after any gap plan":
- `collect-check`: 7881, PROBLEMS 0;
- 7867 passed, 13 failed, 1 skipped;
- `union-check`: PROBLEMS 0. The 13 failures are exactly the thirteen `EXPECTED_FAILED_IDS`, and the
  skip is the known Phase 39 id.

## Requirements coverage

| Requirement | Status | Evidence |
|---|---|---|
| IDEM-01 | SATISFIED | SC1 row |
| IDEM-02 | SATISFIED | SC2 row |
| IDEM-03 | SATISFIED under R44-03. WR44-06 is accepted (R44-32). | SC3 row |
| IDEM-04 | SATISFIED | SC3 row (`test_blocked_and_failed_are_final_for_their_request`, `test_a_failed_run_spends_...`) |
| IDEM-05 | SATISFIED | SC4 row |
| IDEM-06 | PARTIAL | SC5 row. The T-44-53c seal paths have no rows (open item 1). |

The six REQUIREMENTS.md boxes are still unchecked (`Pending`). I did not change them. No orphaned
Phase 44 requirement exists.

## Anti-patterns

The 24 `src`/`schemas`/`tests` files changed in the phase range (`7b15ba62e4..424281070e`) contain
no `TBD`, `FIXME`, `XXX`, `TODO`, `HACK` or `PLACEHOLDER` marker.

The module has two `except Exception` handlers: `_run_opened` (R43-04) and `_verified_rebuild`
(R44-43). Both are ruled. They are pinned by count and location in
`tests/test_run_service_ledger.py::test_the_shared_tail_keeps_one_exception_handler` (R44-45,
R44-48).

## Human verification required

None for behaviour. The open item above needs a developer **decision**, not a manual test.

## Gaps summary

Four of five criteria are verified, and the goal clause on developer rulings is met. Phase 44 closes
both Phase 43 residuals, T-43-12 and T-43-52, at the next invocation.

The one gap is SC5's "every write boundary". The clean run, two recovery seals and the VERIFY seal
each have rows and a completeness check with a planted control. The publishes of the other
BLOCKED/FAILED seal sources do not. That remainder (T-44-53c, extended by T-44-55c) is not ruled.
R44-47 explicitly left it open. I have not counted it as accepted, and I have not rounded SC5 up.

WR44-03 is a developer deferral to tech debt (R44-29), not a pass.

Porcelain: 268 before verification. After this file it is 269 (268 plus this one new file).

---

_Verified: 2026-10-29T00:55:39Z_
_Verifier: Claude (gsd-verifier)_
