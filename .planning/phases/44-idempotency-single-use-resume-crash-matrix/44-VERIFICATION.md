---
phase: 44-idempotency-single-use-resume-crash-matrix
verified: 2026-10-31T22:50:00Z
status: passed
score: 5/5 success criteria verified (SC5 met under developer rulings R44-106/R44-108/R44-110 with the named row-86 finding and the R44-120 residual); the record-only gap found at 277b95f747 (the R44-32 accept row missing from 44-SECURITY.md) is closed at 50a325bd96
overrides_applied: 0
head: 50a325bd96
re_verification:
  previous_status: gaps_found
  previous_score: 4/5 (SC5 partial)
  previous_report: 6e0a40a1a2
  gaps_closed:
    - "SC5 / IDEM-06: the T-44-53c/T-44-55c seal paths (input-check, resume-authorization and ledger-race BLOCKED seals, SEAL_BLOCKED_SPENT, FINISH_SEAL as its own source, the fresh FAILED seal) now have rows, completeness checks and phantom-publish controls (44-15 under R44-51; 44-16 under R44-52/R44-53 for the T-44-66 paths). Developer ruling R44-107: T-44-53c, T-44-55c, T-44-59c and T-44-66 are closed by later mitigation."
    - "SC5 rows 84-85 (R44-56): fixed in src under developer ruling R44-106 (44-23), widened to the RAISED residue under R44-110 (44-24). Rows 84-85 end FAILED, exit 31, with their final event; their one remaining finding is row 86's, exempted under R44-108."
    - "Record gap found by this re-verification at 277b95f747 (R44-32's WR44-06 accept row missing from 44-SECURITY.md): closed at HEAD `50a325bd96` (an orchestrator correction of the record; no new ruling): 44-SECURITY.md now has register row `R44-32-WR44-06` (disposition accept, :400), Accepted Risks Log entry `AR-WR44-06` (:429, citing developer rulings R44-32 with rationale R44-08, and R44-55) and an audit-trail row (:491); frontmatter threats_total 255, threats_closed 255, threats_open 0. Verified by the verifier with `git show 50a325bd96` (one file, +5/-2, only 44-SECURITY.md) and by reading the rows at HEAD. The gap as found is kept below under closed_record_gaps."
  gaps_remaining: []
  regressions: []
closed_record_gaps:
  - truth: "Developer ruling R44-32 (WR44-06, 'Accept with rationale (Recommended)'): a threat row with disposition accept, naming legacy-consumed reuse by a different request, with R44-08 as rationale, is added to the Phase 44 verification AND security record. R44-55 ('Create it before re-verify') ordered 44-SECURITY.md to record the WR44-06 accept under R44-32."
    status: closed
    closed_by: "closed at HEAD `50a325bd96` (an orchestrator correction of the record; no new ruling): 44-SECURITY.md now has register row `R44-32-WR44-06` (disposition accept, :400), Accepted Risks Log entry `AR-WR44-06` (:429, citing developer rulings R44-32 with rationale R44-08, and R44-55) and an audit-trail row (:491); frontmatter threats_total 255, threats_closed 255, threats_open 0. Verified by the verifier with `git show 50a325bd96` (one file, +5/-2, only 44-SECURITY.md) and by reading the rows at HEAD."
    reason_as_found: "The verification half is in this report (Accepted dispositions, WR44-06 row). The security half is missing. 44-SECURITY.md at HEAD 277b95f747 contains no WR44-06 item, no R44-32 citation and no row for reuse of a legacy-consumed authorization by a different request: `grep -n 'WR44-06\\|R44-32' 44-SECURITY.md` prints nothing. Its 254 register items and its Accepted Risks Log omit it, yet its sign-off ticks 'Accepted risks documented in Accepted Risks Log'. T-44-19 (the nearest row) covers resuming the legacy run, not reuse by another request; R44-32's own question says so. This is a record defect, not a code defect. The residual itself is accepted by the developer, and nothing in src needs to change."
    artifacts:
      - path: ".planning/phases/44-idempotency-single-use-resume-crash-matrix/44-SECURITY.md"
        issue: "No accept row and no Accepted Risks Log entry for WR44-06 under R44-32 (rationale R44-08)."
    missing:
      - "An accept row for WR44-06 (R44-32, rationale R44-08), with a matching Accepted Risks Log entry, added to 44-SECURITY.md by the next gsd-secure-phase or an orchestrator correction. R44-32 and R44-55 already order it, so no new ruling is needed, and the verifier has not edited that file."
deferred:
  - truth: "WR44-03 (44-REVIEW.md:166): VERIFY_PACKAGE_THEN_SEAL seals FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION beside a package.json that may be valid when today's supplied inputs fail to reproduce it. This conflicts with D44-14's literal 'no run ends FAILED beside a valid package', and under R44-13 every later duplicate of that run answers 33. R44-43 (q1-a) widened the surface to any uncoded Exception on that path (44-REVIEW-GAPCLOSURE-2.md, 'Deferred and accepted items')."
    addressed_in: "Tech debt, by developer ruling R44-29 'Defer to tech debt (Recommended)'. No later v6.0 phase names it, because it needs a design ruling on D44-14/R44-13 first."
    evidence: "44-RULINGS-REVIEW.md R44-29. Pinned as it stands by tests/test_run_service_resume.py::test_a_durable_package_that_does_not_rebuild_seals_failed, ::test_a_duplicate_of_a_failed_interrupted_run_beside_an_unmatched_package_is_not_intact and ::test_an_uncoded_rebuild_error_is_sealed_not_raised. 44-SECURITY.md carries it as T-44-45d, a deferral, not an acceptance."
---

# Phase 44: Idempotency, Single Use, Resume & Crash Matrix -- Verification Report

**Phase goal (ROADMAP.md, Phase 44):** Repeating, retrying or interrupting a run can never create a
second consumption or a run with no outcome. A duplicate request returns the existing record. An
authorization is consumed at most once, by a record that cannot be overwritten. BLOCKED and FAILED
are both final for their request (Q10). Resume works only before consumption. A crash matrix proves
what every write boundary leaves behind. The developer rules the request identity model, the
consumption boundary, the crash-point set and the resume rules, either in this phase's discussion
or at a checkpoint.

**Requirements:** IDEM-01, IDEM-02, IDEM-03, IDEM-04, IDEM-05, IDEM-06.

**Verified:** 2026-10-31 at HEAD `277b95f747`, branch `planning/aa4-d8-milestone`; the record gap
was re-checked and closed at HEAD `50a325bd96`.
`git diff --name-only be19be222f HEAD` names only `44-FULL-SUITE-3.md` and `44-SECURITY.md` (at
`50a325bd96` as at `277b95f747`), so the code verified here is the code the third governed full
suite ran on.
**Status:** passed. All five success criteria are verified. The one gap this re-verification found
at `277b95f747` was a record item: the security half of developer ruling R44-32 was missing from
`44-SECURITY.md`. It was closed at `50a325bd96` (see Gaps summary). It needed no code change and
no new ruling.
**Re-verification:** Yes. This is a re-verification under developer ruling R44-51 ("Gap plan: all
uncovered paths": "followed by a review round and a re-verification"). The previous report was
committed at `6e0a40a1a2` (HEAD then `28a7a7a44c`) with `gaps_found`, 4/5, SC5 partial.

**Superseded statements of the previous report (kept with their replacement).**
- "`git diff --name-only 424281070e HEAD` names only `44-FULL-SUITE.md`, so the code verified here
  is the code the full suite ran on." This was true at `28a7a7a44c`. It is replaced by the
  `be19be222f` statement above, because 44-23 and 44-24 changed src after `424281070e`.
- The previous report's `run_service_entry.py` line numbers were `:692`, `:759`, `:783`, `:795`
  (then `_resume_drift`), `:832`, `:846`, `:892`, `:936`, `:950`, `:1098-1115`, `:1134`,
  `:1173-1206`, `:1174`, `:1204`, `:1548` and `:1589`, plus `run_service_entry.py:892-960` and
  `run_service_request.py:299-302`. They described the file at `28a7a7a44c` (1612 lines). The
  44-23/44-24 insertions moved everything after `:792` by 39 to 46 lines. This report re-reads the
  file at HEAD (1658 lines) and cites HEAD numbers.
- The anti-pattern range was `7b15ba62e4..424281070e`, and the frozen-file check was
  `git diff --quiet 7b15ba62e4 HEAD -- pyproject.toml`, run at `28a7a7a44c`. Both are re-run here
  over `7b15ba62e4..HEAD` at `277b95f747`.
- The previous score line, "4/5 success criteria verified (SC5 partial -- the write boundaries of
  the BLOCKED/FAILED seal sources T-44-53c names have no crash-matrix row, and that item is
  unruled)", and its gap's missing item, "A developer ruling on the T-44-53c remainder: either a gap
  plan adding rows and completeness for those seal paths (R44-47's unselected option 'Gap plan: all
  uncovered paths'), or the developer's own acceptance of the residual", are answered by R44-51,
  which selected that gap plan.

**Method.** I read the code and the tests, the rulings file and the SUMMARYs, reviews, full-suite
records and security record named below. I read every refusal path of the new src helper and of
FINISH_SEAL in `run_service_entry.py`; I did not settle any refusal-path question by sampling
values. I ran one pytest process over the nine Phase 44 test files, in the background, with
`./.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider <nine files>`, with no `--basetemp`,
after confirming that no other venv python process was running. I did not run the full suite. The
third governed full suite (`44-FULL-SUITE-3.md`) is the full-suite evidence. Nothing ran live, and
no network was used. Only the developer's verbatim Selection lines count as developer rulings.
Orchestrator selections under R44-95 are labelled as such throughout and are not counted as
developer rulings.

**Method of the previous report (kept, `6e0a40a1a2`).** "I ran nine named test files one at a time,
in sequence, in one background script, with `./.venv/Scripts/python.exe -m pytest -q -p
tests.aa4_suite_netblock <file>`, with no `--basetemp`, and with no other python process running. I
did not run the full suite, the DEMO-0 sweep or any multi-file subset. Nothing ran live and no
network was used. I settle no refusal-path or fail-open question here by probing values. Those
questions are settled by the three reviews and the developer's rulings, and I cite them."

## Goal achievement: success criteria

| # | Criterion (ROADMAP.md, Phase 44) | Status | Evidence |
|---|---|---|---|
| 1 | A named test changes each bound field in turn and shows a different identity. It shows the same identity across two submissions at different times. A planted volatile field in the identity makes it fail. | VERIFIED (regression check: no src change touches identity) | `tests/test_run_service_identity.py::test_each_bound_field_changes_the_identity_end_to_end` changes all six `REQUEST_FIELDS` and the EMS commit, one at a time. It asserts the changed set equals `REQUEST_FIELDS`, gets 7 distinct run ids, and shows that reordering `control_ids` does not move the id. `::test_the_identity_is_the_same_across_two_submissions_at_different_times` runs `run()` at `12:00:00Z` and `12:00:07Z` into fresh stores and gets the same run id, byte-identical manifests, and manifest sha256 `570ccc19...0687`. Planted negative control: `::test_the_production_identity_is_load_bearing_end_to_end` (added under R44-35) plants `submitted_at_utc` into the production `request_contract.identity_of`. The two end-to-end run ids and manifests then split, and they return to the baseline once restored. `::test_a_planted_volatile_identity_member_is_detected` shows `identity_stable_across` turning False. Wiring: `run_id_for` hashes `identity_of` (`run_service_request.py:277-302`), and `_existing_run` computes the id through it (`run_service_entry.py:976`). The only src change since the previous report is in `run_service_entry.py` (+50/-4, `git diff 28a7a7a44c HEAD -- src`): the new `_finishable_beside_stray_package`, its call in the FINISH_SEAL branch and docstring text. None of it touches identity. GR44-05 is accepted as known (below). |
| 2 | A duplicate request returns the existing record. A named test shows the store is byte-identical before and after it, with no second consumption. | VERIFIED (regression check) | `tests/test_run_service_duplicate.py::test_a_duplicate_leaves_the_store_byte_identical_and_publishes_nothing` covers SEALED, BLOCKED and FAILED runs. It checks every file's bytes and `st_mtime_ns` before and after, and it checks `store._publish_exclusive` is never called, zero `_acquire_document` and zero `_fixture_manifest` calls, one ledger file (none for BLOCKED), one run directory and no journal. `::test_a_duplicate_of_a_sealed_run_returns_the_existing_record` pins `RUN_EXISTS` with the stored terminal sha256 `f92ab076...` and package sha256 `94826fc0...`. `::test_a_duplicate_of_a_blocked_or_failed_run_returns_its_original_exit` gives 30 and 31 (D44-07). D44-08: `::test_a_duplicate_of_a_tampered_run_is_refused_with_exit_33` plants into the chain, seal, package and manifest. Each gives `STORE_LOG_NOT_INTACT`, exit 33, with no publish. Negative control: `::test_the_duplicate_check_is_load_bearing` disarms `_existing_run`, which gives `STORE_RECORD_EXISTS`. `::test_the_duplicate_path_calls_no_store_writer` makes all five writers raise. Code: `_existing_run` `run_service_entry.py:931-1172`. The duplicate answer is `RETURN_DUPLICATE`/`REFUSE_NOT_INTACT` at `:990-1005`, before the FINISH_SEAL branch. It is decided on `seal_intact` (`_on_disk_state` `:718-725`), which still calls `_sealed_consistent` with the stored package, so the 44-23/44-24 helper cannot change a duplicate's answer. The helper is reached only under FINISH_SEAL, whose last state is not final (`run_service_recovery.py:121`, R5). |
| 3 | A second consumption attempt, an expired authorization and a consumed authorization are each refused and leave the store byte-identical. A run blocked before consumption consumes nothing. A FAILED run's authorization is spent, and a further attempt is a new request with a new identity. | VERIFIED under the developer's scoped reading R44-03, with WR44-06 accepted (R44-32) | "Byte-identical" is read as R44-03 ruled it ("Scoped reading (Recommended)", 44-RULINGS-RESEARCH.md:57-70): `consumed/` and `runs/` are byte-identical with exactly one new journal entry, and the race loser leaves `consumed/` byte-identical and is sealed BLOCKED. `tests/test_run_service_single_use.py::test_an_expired_authorization_cannot_start_a_run` and `::test_a_consumed_authorization_cannot_start_a_run` (through `run` and through `main`, which reads the ledger itself, D44-03) each journal exactly one entry, with runs and ledger unchanged. `::test_sc3_a_second_consumption_attempt_leaves_the_ledger_byte_identical`: the run seals BLOCKED `SVC_RESUME_AUTHORIZATION_REFUSED`, cause `SVC_AUTHORIZATION_ALREADY_CONSUMED`, exit 30, the ledger is unchanged, and a direct second `publish_consumption` is `STORE_RECORD_EXISTS`. Write-once ledger: `tests/test_run_service_ledger.py::test_a_second_consumption_of_one_authorization_is_refused_whichever_run_attempts_it`. `::test_a_run_blocked_before_consumption_consumes_nothing` covers all 7 BLOCKED rows with no ledger and no CONSUMED event. `::test_a_failed_run_spends_its_authorization_and_a_further_attempt_is_a_new_request`: the same request is RUN_EXISTS 31 with the store byte-identical, and a new authorization gives a new run id that seals. `::test_blocked_and_failed_are_final_for_their_request` also checks that no lifecycle transition leaves a final state. Ledger-race negative control: `tests/test_run_service_resume.py::test_the_race_loser_seal_is_load_bearing`. Code (HEAD line numbers): the ledger publish is at `run_service_entry.py:1219-1231`, the race branch at `:1232-1249` and CONSUMED at `:1250`. The new helper writes nothing; FINISH_SEAL appends only the final event and never publishes a ledger record. Accepted residual: WR44-06 (below; its security-record half, found missing at `277b95f747`, was added at `50a325bd96`). |
| 4 | Resume before consumption re-verifies every manifest digest and refuses when one input is changed (planted drift control). Resume after consumption is refused. | VERIFIED (regression check: the RESUME and SEAL_FAILED_INTERRUPTED branches are unchanged by 44-23/44-24) | `tests/test_run_service_resume.py::test_resume_refuses_a_changed_binding` is parametrized over 10 bindings. Four are real drifts (request record, authorization record, Hayes commit, fixture corpus) and six are planted into `chain.manifest_for` (request digest, profile digest, EMS pin, control ids, target, commit). Each seals BLOCKED `SVC_RESUME_INPUT_CHANGED` with the binding upper-cased as cause, exit 30, with nothing consumed and zero acquisitions. `tests/test_run_service_recovery.py::test_the_drift_bindings_are_the_manifest_fields_less_kind_and_run_id` ties the binding list to the manifest fields. Planted drift control: `::test_the_drift_check_is_load_bearing` disarms `_resume_drift`, and the changed commit then seals SEALED. Authorization at resume (D44-11): `::test_resume_rechecks_the_authorization_at_the_resume_instant` and `::test_the_resume_authorization_check_is_load_bearing`. After consumption (D44-13, the ruled form of "refused"): `::test_resume_after_consumption_seals_failed_interrupted_without_acquiring` (CONSUMED, ACQUIRING and EVALUATING, exit 31, zero acquisitions and rebuilds, ledger unchanged) and `::test_a_crash_between_the_ledger_record_and_consumed_appends_consumed_first`. WR44-02 fix: `::test_resume_with_an_unreadable_fixture_directory_is_refused_35_writing_nothing`. Code (HEAD): `_resume_drift` `:834`, the RESUME branch `:1035-1099`, post-consumption seal `:1162-1168`. GR44-03 is accepted as known (below). |
| 5 | A table-driven crash matrix stops a run at every write boundary on a counting fixture transport. For each it asserts the on-disk residue and the next invocation's action. No row yields a second consumption or an accepted run without a terminal outcome. Removing one boundary from the matrix makes a completeness test fail. | **VERIFIED** under developer rulings R44-51, R44-53, R44-106, R44-108 and R44-110, with the R44-13/R44-108 named finding and the R44-120 accepted residual | See "SC5 in detail" below. In short, every seal path R44-51 and R44-53 named now has hand-written rows, a completeness test and a phantom-publish control. Rows 84-85, which R44-56 pinned as not met, are fixed in src: they end FAILED, exit 31, with their final event. Their one remaining finding is row 86's `TERMINAL_PACKAGE_PRESENCE_MISMATCH`, exempted through `R44_106_FINISHED_ROWS` exactly as R44-108 ruled. R44-108: "SC5 counts as met for rows 84-85 with this named finding once 44-23 is verified". This report is that verification. |

**Score:** 5/5 success criteria verified. At `277b95f747` the status was `gaps_found` because one
developer-ordered record item was unmet (the R44-32 row in 44-SECURITY.md). It did not bear on any
criterion's code. It was closed at `50a325bd96`, so the status is `passed`.

**Previous SC5 verdict (superseded, kept for the record).** At `28a7a7a44c` SC5 was "PARTIAL
(gap)": "the write boundaries of the input-check, resume-authorization and ledger-race BLOCKED
seals, SEAL_BLOCKED_SPENT, the FINISH_SEAL branch as its own source and the fresh FAILED seal have
no row. A new publish there would fail no completeness test. These are the T-44-53c remainder,
which is unruled." Superseded by: 44-15 (R44-51), 44-16 (R44-52, R44-53), developer ruling R44-107
("Closed by later mitigation"), and the src fix in 44-23/44-24 (R44-106, R44-110). The previous
report's file result for the crash matrix was `89 passed in 30.64s`. At HEAD the file has 687 nodes.

### SC5 in detail

**1. The ruled clean-run crash set (unchanged from the previous report).**
`tests/test_run_service_crash_matrix.py::ROWS` has 24 literal rows (AST-checked by
`::test_the_rows_are_spelled_by_hand`): both sides of the 11 clean-run publishes plus the journal
publish (D44-15, R44-07). The crash is the `BaseException` `SimulatedCrash`, and acquisition is
counted at `_acquire_document` (D44-16, R44-05). `::test_crash_matrix_rows` asserts each row's
residue temp, action, end state, exit, stopped_at, acquisitions, rebuilds, ledger and journal.
`::test_each_row_dispatches_its_action_and_consumes_at_most_once` records the action the entry
actually dispatched and counts CONSUMED events from the run log (WR44-04, IN44-01 fixes). Its
real-second-consumption control is `::test_the_consumption_check_fires_on_a_real_second_consumed_event`.
`::test_no_row_yields_a_second_consumption_or_an_accepted_run_without_an_outcome` passes.
Completeness: `::test_every_write_boundary_has_two_rows`, with the controls
`::test_the_completeness_check_fires_when_a_row_is_dropped` and
`::test_the_completeness_check_fires_when_a_publish_is_added`. The same structure covers
RECOVERY_ROWS (`drift`, `interrupted`; R44-31) and VERIFY_ROWS (R44-47, 44-14), with the controls
`::test_the_recovery_completeness_check_fires_when_a_publish_is_added` and
`::test_the_verify_completeness_check_fires_when_the_seal_gains_a_publish`.

**2. The T-44-53c/T-44-55c seal paths (the previous gap): closed.** I read the tables at HEAD:
- `SEAL_STARTS` (`:1885`), rows 45-62: `input`, `resume_auth`, `spent` (SEAL_BLOCKED_SPENT),
  `race` (the ledger-race loser) and `finish` (FINISH_SEAL as its own source), with
  `EXPECTED_SEAL_BOUNDARIES` pre-registered. These are the five BLOCKED/FINISH sources R44-51 named.
- `FRESH_FAILED_STARTS` (`:2693`), rows 63-82: the fresh FAILED seal at all five call sites
  (`assembly_changed`, `assembly_refused`, `bound_changed`, `package_refused`, `raised`). This is
  R44-51's sixth path.
- `EXTRA_SEAL_STARTS` (`:3827`), rows 83-104: `verify_failed` (the VERIFY FAILED-interrupted arm,
  R44-53 (a)), `resume` (RESUME through `_run_opened` to its seal, R44-53 (b)), and `finish_blocked`
  and `finish_failed` (FINISH_SEAL's BLOCKED and FAILED arms, HR44-03 under R44-52).

Each table has its completeness test, its row-drop control and its phantom-publish control:
`test_every_seal_write_boundary_has_two_rows` / `..._fires_when_a_row_is_dropped` /
`..._fires_when_the_seal_gains_a_publish` (`:2551-2572`), the same three for fresh FAILED
(`:3194-3216`, plus the restored-tree variant at `:3730`) and for the extra seals (`:4533-4555`).
The tree-checked variants are at `:4989` and `:5033`, and the next-invocation phantom pins at `:7504`,
`:8222` and `:8255`. Developer ruling R44-107 ("Closed by later mitigation") records T-44-53c,
T-44-55c, T-44-59c and T-44-66 as closed by these mitigations. 44-SECURITY.md rows T-44-53c,
T-44-55c and T-44-66 (`:261`, `:269`, `:282`) say the accept disposition itself "remains
unratified". That is consistent: R44-107 closes them by mitigation, not by acceptance.

**3. Rows 84-85 (R44-56, then R44-106/R44-108/R44-110): fixed, verified by reading the code.**
- **Residue.** A crash inside the VERIFY FAILED-interrupted seal, after `terminal.json` (row 84) or
  before `0007-FAILED.json` (row 85), leaves: a log ending at EVALUATING, this run's ledger record,
  `package.json`, and a FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` record. That record has a
  null cause, a null package digest and `stopped_at` EVALUATING, because `_seal` takes `stopped_at`
  from `chain.current_state(events)` (`:527`).
- **Dispatch.** `recovery.decide` gives FINISH_SEAL (R5, `run_service_recovery.py:121`: the
  terminal is present and the last state is not final).
- **Before the fix.** `_finishable` (`:783`) passed the stored package to `_sealed_consistent`,
  which reported `TERMINAL_PACKAGE_PRESENCE_MISMATCH`. The result was `not_intact`, exit 33,
  forever, with no final event.
- **After the fix.** FINISH_SEAL (`:1100-1139`) now accepts `_finishable(...) or
  _finishable_beside_stray_package(...)` (`:1126-1130`). The helper (`:795-831`) returns True only
  when all of these hold:
  - the last state is EVALUATING;
  - the ledger is this run's or absent;
  - a package is stored;
  - the stored record is FAILED with reason INTERRUPTED or RAISED_UNEXPECTEDLY (R44-110), a null
    cause, a null package digest and `stopped_at` EVALUATING;
  - `_sealed_consistent` holds over the stored manifest, the events plus the would-be final event,
    and the terminal bytes, with the package left out.
- **What gets appended.** The event takes its `entered_state` from the stored record
  (`:1109`). The helper requires that state to be FAILED, so FINISH_SEAL can only ever append a
  FAILED final event through it, never SEALED. No package or ledger record is written.
- **Refusal paths, read in full.**
  - The helper raises nothing on the shapes FINISH_SEAL can pass it. `decision` always has its
    seven keys, and R5 guarantees `state["terminal"]` is present.
  - `chain._canonical_document` returning a non-dict refuses.
  - Every other last state, an OTHER_RUN ledger, a missing package, any other reason (including
    `SVC_PACKAGE_PUBLISH_REFUSED`, `SVC_BOUND_FILES_CHANGED_DURING_RUN` and the BLOCKED reasons), a
    non-null cause or package digest, a `stopped_at` other than EVALUATING, and a record built over
    another manifest each fall through to `not_intact`, exit 33, with nothing written.
  - An event the chain cannot build refuses earlier, at `:1121-1122`.
- **Pins.** These paths are pinned as follows:
  - `test_the_stray_package_finish_is_narrow_under_r44_106` (`:9238`): 3 finished and 5 refused
    legs. Each leg asserts, through the R44-114 delegating spy, that the helper was consulted and
    gave that answer.
  - `test_last_state_and_stopped_at_are_a_jointly_load_bearing_pair_under_r44_113` (`:9540`):
    ACQUIRING and CONSUMED records are refused by the helper as bound and by either single-check
    removal. They are finished only with both checks removed.
  - `test_the_stray_package_finish_is_load_bearing` (`:9323`): with the helper disarmed, row 84
    returns to exit 33 at EVALUATING.
- **Row outcomes.** `EXTRA_SEAL_ROWS` gives rows 84 and 85 the next action FINISH_SEAL with end
  state FAILED; row 86 stays REFUSE_NOT_INTACT.
  `test_rows_84_and_85_finish_to_the_run_row_86_seals_under_r44_106` (`:9200`, T1) asserts that each
  of rows 84 and 85 then ends FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`, exit 31, no package
  digest, exactly one publish (`0007-FAILED.json`), the checker reporting only
  `TERMINAL_PACKAGE_PRESENCE_MISMATCH`, and the store byte-equal to row 86's. A further duplicate is
  exit 33 with the store unchanged.
- **The exemption.** `extra_seal_row_problems` (`:4507-4530`) runs every SC5 check, including
  "the run ends with its final event". For rows in `R44_13_RULED_ROWS` (86) or
  `R44_106_FINISHED_ROWS` (84, 85) it removes exactly `R44_13_RULED_PROBLEMS` (the one presence
  mismatch string), each once. An exempted string that is not observed is itself reported.
  `test_no_row_is_exempted_from_the_final_event_check_under_r44_106` (T4, `:9344`) pins:
  - `SC5_UNRULED_EXCEPTION_ROWS == ()`;
  - `R44_106_FINISHED_ROWS == (84, 85)`;
  - `R44_13_RULED_ROWS == (86,)`;
  - that the exempted set is exactly {84, 85, 86};
  - that the raw problems of each of rows 84-86 equal exactly that one string.

  `test_the_r44_56_exemption_branch_stays_unused_under_r44_112` (T7, `:9588`) pins the dead R44-56
  branch as unreachable. This is exactly R44-108's scope: "exempted through a new
  R44_106_FINISHED_ROWS = (84, 85) constant naming exactly row 86's problem string ... R44-13 is not
  widened."
- **R44-110 widening (44-24).** `test_a_raised_seal_beside_its_package_finishes_under_r44_110` (T5,
  `:9462`) drives the real `_run_opened` with one in-memory uncoded fault at the SEALED seal after
  the package publish. The run seals FAILED `SVC_RUN_RAISED_UNEXPECTEDLY` (exit 31). Crashed after
  `terminal.json` or before `0007-FAILED.json`, the next invocation finishes it: FAILED, exit 31, one
  publish, store byte-equal to the uncrashed run's. A further duplicate is exit 33.
- **Other residues after the package publish, all read.**
  - A `StoreRefusedError` from `_seal(SEALED)` is re-raised (`:1322-1323`) to exit 33 with the run
    id. That leaves EVALUATING plus the package and either no terminal (R6 then gives
    VERIFY_PACKAGE_THEN_SEAL) or a SEALED terminal (`_finishable` then holds).
  - An uncoded `Exception` there is the RAISED shape above.
  - The package-publish refusal is the R44-120 shape below.

  I found no further shape that leaves a consumed run beside a package with no final event.

**4. Accepted residual R44-120 (developer ruling).** A FAILED `SVC_PACKAGE_PUBLISH_REFUSED` (cause
`STORE_RECORD_EXISTS`) record sealed beside a pre-existing package (`run_service_entry.py:1305-1314`),
crashed before its final event, is refused by both `_finishable` (presence mismatch) and the helper
(reason). It stays `STORE_LOG_NOT_INTACT`, exit 33, on every invocation, and it fails closed: nothing
is written. Selection verbatim: "Accept as residual (Recommended)". Scope: "reachable only by store
tampering or a foreign writer".

I checked the reachability claim by reading the code:
- `store._publish_exclusive` (`run_service_store.py:383-409`) refuses `STORE_RECORD_EXISTS` only
  when `os.link` finds the name taken.
- `_remove_temporary` never raises (`:375-380`), so the publish cannot refuse after its own link
  succeeds.
- The package is published only after EVALUATING on the fresh tail, a RESUME re-enters
  `_run_opened` only before consumption, and VERIFY never publishes a package.

So a package already present at `:1306` needs a writer other than this run's code path. No test pins
this shape (UR44-03's optional refused T2 leg was not added; 44-SECURITY.md row R44-120-UR44-03 says
so). This residual is the developer's and is not counted against SC5.

**5. Named finding R44-13/R44-108.** Rows 84, 85 and 86 end with `TERMINAL_PACKAGE_PRESENCE_MISMATCH`
(the unverified package stays beside the FAILED record), and each later duplicate is exit 33 under
R44-13 ("Exit 33, accepted and tested"). This is accepted, not met in the strict sense. It is also
the surface of the deferred WR44-03 (D44-14 literal text).

**Phase 43 residuals T-43-12 and T-43-52: closed on the next invocation.** 43-VERIFICATION.md
deferred both to Phase 44. Within one invocation the behaviour is unchanged, as D44-17 required. The
three Phase 43 tests that pin it stay in `tests/test_run_service_entry.py`, and a diff of that file
over the phase range showed no hunk in them (previous report; not re-diffed here, and
`git diff 28a7a7a44c HEAD -- src` touches only FINISH_SEAL). Phase 44 closes both at the next
invocation (D44-13):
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

**Goal clause "ruled by the developer".** The developer selected D44-01..D44-19 at the
orchestrator's own AskUserQuestion on 2026-10-24 (44-CONTEXT.md:42, 44-DISCUSSION-LOG.md). They
cover:
- the identity model, carried forward unchanged from D41-01 (D44-05..07);
- the consumption boundary (D44-01..04);
- the resume rules (D44-09..14);
- the crash-point set (D44-15/16).

The other rulings are R44-01..R44-10 (44-RULINGS-RESEARCH.md), R44-11..R44-14
(44-RULINGS-PLAN.md), R44-15..R44-24 (44-RULINGS-EXECUTE.md) and R44-25..R44-121
(44-RULINGS-REVIEW.md). In 44-RULINGS-REVIEW.md:
- **Developer rulings** (verbatim Selection lines): R44-25..R44-94, R44-106..R44-112, R44-116,
  R44-117, R44-120 and R44-121. R44-95 is the developer's own message delegating later decisions
  ("go as far as you can, eg. gap phases, unattended using recommended options").
- **Orchestrator selections under R44-95, NOT developer rulings:** R44-96..R44-105, R44-113..R44-115,
  R44-118 and R44-119. The developer did not see those questions.

Agent-authored text in plans, SUMMARYs or reviews is not a ruling, and I count none of it as one.
The goal clause is met. The crash-point set the developer ruled (D44-15) is "both sides of every
publish on the run path". Its remainder, the open item of the previous report, was ordered covered
by R44-51 and R44-53 and is covered (SC5 item 2).

## Deferred items

| # | Item | Addressed in | Evidence |
|---|---|---|---|
| 1 | **WR44-03.** VERIFY_PACKAGE_THEN_SEAL seals FAILED interrupted beside a package that may be valid when today's inputs fail to rebuild it. This contradicts D44-14's literal text, and per R44-13 every later duplicate then answers 33. R44-43 widened it to any uncoded `Exception` on that path. Rows 84-85's finished run (R44-106) and the RAISED shape (R44-110) carry the same presence-mismatch finding. | Tech debt. **Deferred by the developer's ruling R44-29** "Defer to tech debt (Recommended)". It needs a design ruling on D44-14/R44-13 first. No later v6.0 phase names it. This is a deferral, not a pass. | 44-RULINGS-REVIEW.md R44-29. The current behaviour is pinned by `test_a_durable_package_that_does_not_rebuild_seals_failed`, `test_a_duplicate_of_a_failed_interrupted_run_beside_an_unmatched_package_is_not_intact` and `test_an_uncoded_rebuild_error_is_sealed_not_raised` (all in `tests/test_run_service_resume.py`). 44-SECURITY.md T-44-45d / AR-45d (a deferral, not an acceptance). |

## Open items (unruled)

None that needs a developer judgement. The one gap found (R44-32's security-record row) was already
ruled by R44-32 and R44-55. It needed the record corrected, not a decision, and it was corrected at
`50a325bd96`.

**Previous open item 1, superseded (kept for the record).** "T-44-53c remainder: NOT RULED. R44-47
('Gap plan: add VERIFY seal rows') authorized only the VERIFY_PACKAGE_THEN_SEAL rows, and 44-14 added
them (`70e65cac16`). R44-47's Scope reads: 'It does not rule on the other paths T-44-53c names
(input-check, resume-authorization and ledger-race BLOCKED seals, SEAL_BLOCKED_SPENT). Those remain
covered only by the planner's unruled accept row; they have not been ruled.' 44-14's own T-44-55c row
(44-14-PLAN.md:621) adds two more sources to the uncovered list: the FINISH_SEAL branch as its own
source and the fresh FAILED seal. That row states that it 'is not a ruling, claims no coverage'."
Superseded by:
- developer ruling R44-51 ("Gap plan: all uncovered paths"), executed as 44-15;
- R44-52 and R44-53, executed as 44-16;
- R44-107 ("Closed by later mitigation").

R44-107 closes T-44-53c, T-44-55c, T-44-59c and T-44-66 by mitigation. It does not ratify their
accept dispositions.

## Accepted and covered dispositions (carried individually)

**Developer rulings:**

- **WR44-06: accepted with rationale (R44-32 "Accept with rationale (Recommended)").** R44-32 asked
  for a threat row with disposition accept, citing R44-08. It is recorded here:

  | Threat ID | Category | Component | Disposition | Rationale |
  |---|---|---|---|---|
  | WR44-06 (R44-32) | Elevation | An authorization consumed before Phase 44 has a CONSUMED event but no ledger record. `read_consumed_ids` reads only `consumed/`, so a *different* request naming that id can pass stage 3, win `publish_consumption` and consume it a second time. | accept | R44-08 "Seal FAILED interrupted (Recommended)": no retroactive ledger record is ever written. `LEDGER_LIMITATION` (kept byte-unchanged under R44-02) discloses it on the legacy record. Resuming or back-filling the legacy run itself is T-44-19, mitigated by `test_a_legacy_consumed_run_without_a_ledger_record_seals_failed_and_writes_no_ledger_record`. |

  R44-32 also names the phase's security record. Previously: "No `44-SECURITY.md` exists yet, so
  that half is still to be written." **Status at HEAD:** 44-SECURITY.md now exists (R44-55), but it
  still contains no WR44-06 / R44-32 row. That half is still unwritten. This is the gap.
  **Closed at `50a325bd96`:** 44-SECURITY.md now carries register row `R44-32-WR44-06`
  (accept, `:400`), Accepted Risks Log entry `AR-WR44-06` (`:429`, citing R44-32 with rationale
  R44-08, and R44-55) and an audit-trail row (`:491`); frontmatter 255/255/0. This was an
  orchestrator correction of the record, not a new ruling.
- **R44-13 ("DS-6 stray"), extended in effect by R44-108 ("Exempt like row 86 (Recommended)").**
  The presence-mismatch finding on rows 84, 85 and 86, with exit 33 on their duplicates. It is
  exempted only through `R44_13_RULED_ROWS = (86,)` and `R44_106_FINISHED_ROWS = (84, 85)`, which
  are pinned by T4.
- **R44-120 ("Accept as residual (Recommended)").** The FAILED `SVC_PACKAGE_PUBLISH_REFUSED` record
  beside a pre-existing package, crashed before its final event, stays exit 33 forever. It is
  reachable only by store tampering or a foreign writer (SC5 item 4). No test pins it. 44-SECURITY.md
  R44-120-UR44-03 / AR-R44-120 records it.
- **R44-82 ("Accept as residual").** The open-ended dynamic-resolution class left after 44-20's
  MR44-02 fix (pickle, string.Formatter, operator.attrgetter, functools, gc, ctypes, and strings built
  other than by `+` of literals) can still reach builtins or `_seal` from another module without a
  static rule catching it. 44-SECURITY.md T-44-96c / AR-96c.
- **R44-88 ("Pre-flight; accept -05").** NR44-05: the HEAD-blob test hard-codes SHA-1, so a SHA-256
  repository would read every file as drifted. The pre-flight ran before FS3 (`1 passed in 0.41s`;
  `git diff --quiet -- src` 0). 44-SECURITY.md T-44-116 / AR-116.
- **R44-110 ("Widen in gap plan 44-24 (Recommended)").** Its question stated the RAISED residue's
  fault-only reachability: no crash-matrix row reaches it, and only an in-memory fault after the
  package publish does. Recording that reachability as accepted (T-44-136) and keeping T5 is R44-118,
  an orchestrator selection.
- **R44-121 ("Accept all; record only (Recommended)").** UR44-01, UR44-02, UR44-04, UR44-05 and
  UR44-06 are accepted as recorded in 44-REVIEW-GAPCLOSURE-12.md. They include two src docstring
  inaccuracies:
  - `:960-961` says "a FAILED record", but only two reasons are accepted;
  - `:802-806` says "byte for byte the uncrashed seal", which is untrue for the R11 shape and the
    pre-publish RAISED shape.

  UR44-07 and SR44-07 went to the secure-phase, which records them closed.
- **Helper limits, disclosed in its own docstring (`:802-804`) and accepted with R44-106/R44-110's
  design.** The helper "cannot tell the VERIFY arm's FAILED-interrupted record from the identical
  record SEAL_FAILED_INTERRUPTED (R11) publishes", and it "checks only that a package is stored,
  never its bytes: any bytes at `package.json`, from any origin, pass". It also accepts an absent
  ledger. Each of these can only end the run FAILED (fail-closed), never SEALED.
- **GR44-03: accepted as known (R44-49 "Accept all four as known").** RESUME reads the fixture
  digest twice. A read that succeeds the first time and fails the second permanently seals BLOCKED
  `SVC_RESUME_INPUT_CHANGED` with cause `FIXTURE_CORPUS_SHA256`, not "unreadable". It is not a
  fail-open.
- **GR44-04: accepted as known (R44-49).** The old ledger-count "second consumption" checks are
  vacuous: the ledger is keyed by authorization id, so its count is at most 1. They still make their
  old claims (`row_problems`, the planted `("ledger", 2)`, and `test_no_row_yields_...` through
  `max(ledger) == 1`). The real check is `test_each_row_dispatches_its_action_and_consumes_at_most_once`.
- **GR44-05: accepted as known (R44-49).** The old wrapper-disarm identity test
  (`test_the_volatile_member_detector_is_load_bearing`, still at `test_run_service_identity.py:157`)
  and its "load-bearing" header bullet remain. It disarms a test-local helper.
- **GR44-06: accepted as known (R44-49).** The crash-matrix module header does not describe the
  44-12 additions, and it still calls 44-09 future work (now at `:19-21` of the header text, "What
  this does not prove yet: ... are asserted row by row in plan 44-09"; re-read at HEAD).
- **IN44-02** (R44-38), **IN44-03** (R44-39), **GC44-02** (R44-41) and **GC44-03** (R44-42) are
  accepted with rationale.
- **IN44-04, IN44-05 and IN44-06** are recorded as covered by R44-09, R44-02 and R44-11, per R44-40
  "Record as ruled (Recommended)".
- **R44-02, R44-14 and D44-16** (T-44-15, T-44-18 and T-44-16 respectively) are carried as
  44-SECURITY.md records them.

**Orchestrator selections under R44-95 (NOT developer rulings; the developer did not see these
questions; R44-95 is the developer's delegation):**

- **PR44-03 (R44-98 "Accept; correct the record (Recommended)").** On CPython 3.13+, crash-matrix
  line 8497 skips the enumeration label-set check, and the docstring still says "nine". The
  independent C `os.scandir` reader still backs it, so it does not fail open. 44-SECURITY.md T-44-118.
- **Z5 (R44-101 "Accept as residual (Recommended)").** A CRLF-only change on disk to a src file
  committed with LF is invisible to the HEAD-blob test. 44-SECURITY.md T-44-120.
- **R44-102 ("Widen and narrow the claims (Recommended)").** Frame and traceback introspection by
  spellings outside the listed set is an open-ended residual, on the same footing as R44-82.
  44-SECURITY.md T-44-119.
- **R44-104 ("Accept all four; correct the record (Recommended)").** QR44-01 (pdb command strings)
  and QR44-04 (`walk_stack`, variable `get_field` strings) are recorded as spellings inside the
  R44-102/R44-82 classes. QR44-02's and QR44-03's corrected statements supersede 44-22-SUMMARY.md:173
  and the crash-matrix docstring at 9157-9160 (line numbers as cited in R44-104).
- **R44-118.** T-44-136, the RAISED residue's fault-only reachability, is recorded as accepted.

**Fixed as ruled (previous report, kept):**
- CR44-01 (R44-25, 44-10);
- WR44-01 (R44-27, R44-43 q1-a, R44-45);
- WR44-02 (R44-28);
- WR44-04, WR44-05 in part, WR44-07 (R44-44 q2-a), WR44-08, WR44-09 and IN44-01 (R44-30..37,
  44-11..44-13);
- GC44-01 (R44-36);
- GR44-01 for the VERIFY path only (R44-47), and GR44-02 (R44-48), both in 44-14.

44-REVIEW-GAPCLOSURE-2.md's verdict table records these as closed, with WR44-05 "Not closed in
full". I cite the table and do not re-adjudicate it. WR44-05's remainder (the other seal sources) is
the path set R44-51 then ordered covered (SC5 item 2). 44-14 itself has had no review round: no
review file covers commits `70e65cac16` and `4b578f661d`, and both precede `cbde1d0759`, the base of
the first later review's diff (re-checked at HEAD). No ruling required one. Later deep reviews read
the same file but were diff-scoped to their own plans.

**Fixed in the gap rounds since the previous report (rulings cited, review files cited, not
re-adjudicated):**
- 44-15 (R44-51), review -3 (HR44-01..04, 0 Critical / 2 Warning);
- 44-16 (R44-52, R44-53, R44-56), review -4 (JR44-01..06, 1 Critical / 2 Warning);
- 44-17, review -5 (0 / 3);
- 44-18, review -6 (0 / 3);
- 44-19, review -7 (0 / 3);
- 44-20, review -8 (0 / 3);
- 44-21, review -9 (0 / 2);
- 44-22, review -10 (0 / 0, 4 Info);
- 44-23 (R44-106..R44-109), review -11 (SR44-01..08, 0 / 3);
- 44-24 (R44-110..R44-119), review -12 (UR44-01..07, 0 Critical / 0 Warning / 7 Info).

The SR44 Warnings were fixed in 44-24 (SR44-02 under R44-110, SR44-01 under R44-113, SR44-03 under
R44-114). The last review, -12, has no Critical or Warning.

## Required artifacts

| Artifact | Status | Details |
|---|---|---|
| `src/hayes_verify/run_service_recovery.py` (221 lines) | VERIFIED | The pure, total `decide` table with eight actions (D44-18). R5 FINISH_SEAL is at `:121` and R6 VERIFY_PACKAGE_THEN_SEAL at `:122`. Totality, reachability and rule-drop tests are in `tests/test_run_service_recovery.py`. Its closure, network, clock/env, writer and token gates are in `tests/test_run_service_recovery_gates.py`, which plants impure modules. The tripwire `len(outside) == 59` is at `tests/test_demo1a_profile_boundaries.py:1154` (previous report; not re-read). Unchanged since the previous report. |
| `src/hayes_verify/run_service_entry.py` (1658 lines) | VERIFIED | HEAD line numbers: `_on_disk_state` `:692`, `_ledger_class` `:744`, `_sealed_consistent` `:759`, `_finishable` `:783`, **`_finishable_beside_stray_package` `:795` (new, 44-23/44-24)**, `_resume_drift` `:834`, `_spent_by_another_run` `:871`, `_verified_rebuild` `:885`, `_existing_run` `:931` (FINISH_SEAL `:1100-1139`, helper call `:1128`), `_run_opened` `:1180` (ledger then CONSUMED `:1219-1252`), `run` `:1338`, `main` `:1594` (reads the ledger at `:1635`). |
| `src/hayes_verify/run_service_store.py`, `run_service_chain.py`, `run_service_terminal.py` | VERIFIED | The ledger publish/read, the consumption record builder and checker, and the new SVC codes. Over the phase range (`7b15ba62e4..HEAD`): store +111, chain +96, terminal +26. These are the same figures as the previous report, so the files are unchanged since. |
| `tests/test_run_service_crash_matrix.py` (9617 lines, 687 nodes per FS3) | VERIFIED | ROWS 1-24, RECOVERY_ROWS, VERIFY_ROWS, SEAL_ROWS 45-62, FRESH_FAILED_ROWS 63-82, EXTRA_SEAL_ROWS 83-104, each with completeness and phantom-publish controls. T1-T7 for R44-106..R44-114 are at `:9200-9617`. |
| `schemas/run_service_consumption_record.schema.json` | VERIFIED | sha256 `a84aba3dd2aa3d59e089b153fd43b21ddfda7fed20f38705ff6fe25803408fb1`, the same as the previous report. It is closed (`test_the_consumption_schema_is_closed_and_every_string_is_constrained`). |
| `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, `docs/demo3/FIXTURE_RUN_PACKAGE.json` | UNCHANGED | `git diff --quiet 7b15ba62e4 HEAD -- <both> pyproject.toml` exit 0 (re-run at HEAD). |
| `pyproject.toml` | UNCHANGED | As above. |
| `44-SECURITY.md` | VERIFIED (record) | At `277b95f747`: PARTIAL, 254/254 closed, threats_open 0, SC5-R44-56 closed, but missing the R44-32 WR44-06 accept row (the gap). At `50a325bd96`: 255/255 closed, threats_open 0, with `R44-32-WR44-06` (`:400`), `AR-WR44-06` (`:429`) and an audit-trail row (`:491`). |

## Key links

| From | To | Via | Status |
|---|---|---|---|
| `run()` | `_existing_run` / `recovery.decide` | `run_service_entry.py:1361`, `:990`. The dispatched action is recorded per row by `dispatch_recorder`. | WIRED |
| `_run_opened` | `store.publish_consumption`, then the CONSUMED event | `:1220`, `:1250` | WIRED. Ledger before CONSUMED is pinned by `test_a_run_publishes_its_ledger_record_before_consumed`. |
| `main()` | `store.read_consumed_ids` | `:1635` | WIRED. Tested by `test_a_consumed_authorization_cannot_start_a_run` (main leg). |
| `_existing_run` VERIFY branch | `_verified_rebuild` -> `_rebuild_document` (uncounted) / `_seal` | `:1140-1161` | WIRED. Rows 18-19, VERIFY_ROWS and EXTRA_SEAL_ROWS 83-86. |
| `_existing_run` FINISH_SEAL branch | `_finishable` or `_finishable_beside_stray_package`, then `store.append_event` | `:1126-1131`, looked up by name at call time | WIRED. T1 (rows 84-85), T5 (RAISED), the narrow, load-bearing and joint-pair tests. |
| `_finishable_beside_stray_package` | `_sealed_consistent` (package left out) | `:826-831` | WIRED. The foreign-manifest refused leg of the narrow test. |
| `request_contract.run_id_for` | `identity_of` | `run_service_request.py:277-302` | WIRED. The end-to-end plant in SC1. |

## Behavioral spot-checks and test runs

**This re-verification.** One background pytest process over the nine Phase 44 files:
`./.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider tests/test_run_service_identity.py
tests/test_run_service_duplicate.py tests/test_run_service_single_use.py
tests/test_run_service_consumption.py tests/test_run_service_ledger.py
tests/test_run_service_recovery.py tests/test_run_service_recovery_gates.py
tests/test_run_service_resume.py tests/test_run_service_crash_matrix.py`. No other venv python
process was running at launch (`ps -W | grep -i venv | grep -ic "pytho[n]"` printed 0). The output
is in scratchpad `44v2/targeted.txt`. I read the result from its summary line, not from a piped exit
code.

| Run | Result |
|---|---|
| nine files, one process | `800 passed in 312.98s (0:05:12)`, 0 failed (`EXIT=0` written by the script after pytest, not piped). 800 = 687 crash-matrix nodes (the FS3 count) + 113 in the other eight files (the previous report's 202 - 89). |

**Previous report's runs (`6e0a40a1a2`, at `28a7a7a44c`, kept for the record).** Each file ran in
its own process, in sequence, from a background script
(`C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/c49a8fc8-d0e9-461d-baa2-5ca1b5761f07/scratchpad/44v/run_targeted.sh`).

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

Total then: 202 passed and 0 failed. No probes are declared for this phase.

**Full suite (cited, not re-run).** `44-FULL-SUITE-3.md` records the third governed six-shard suite
at frozen commit `be19be222f`. Its code is HEAD's: only `44-FULL-SUITE-3.md` and `44-SECURITY.md`
differ. It was run under R44-106/R44-110 and released by developer ruling R44-121:
- R44-88 pre-flight: `test_every_swept_src_file_matches_its_head_blob` `1 passed in 0.41s`;
  `git diff --quiet -- src` and `--cached` both 0;
- `collect-check`: 8479, PROBLEMS 0;
- 8465 passed, 13 failed, 1 skipped, 13708.26 s of shard time;
- `union-check`: PROBLEMS 0.

**The 13 expected failures** are exactly the thirteen `EXPECTED_FAILED_IDS`, the same per shard as
in `44-FULL-SUITE.md` and `44-FULL-SUITE-2.md`. None is a Phase 44 test. They are:
- shard 2: `test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value` and
  `::test_a_stale_provenance_value_is_detected`;
- shard 3: `test_demo0_terminal_determinism.py` x2,
  `test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
  and `test_demo1a_readonly_proof.py` x3 (reflog);
- shard 4: `test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
  and `test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`;
- shard 5: `test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`;
- shard 6: `test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`
  and `::test_main_exits_non_zero_under_a_shadowed_hayes_verify`.

The one skip is the known Phase 39 id
`test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`.

FS3 records two Modern Standby entries inside the run window. It states they bear on timing only;
every shard completed with its summary line.

**Earlier full suites (kept).**
- `44-FULL-SUITE.md` (`28a7a7a44c` record) was the governed six-shard suite at frozen commit
  `424281070e`, 44-14's final code, run under R44-50 "Run it after any gap plan": `collect-check`
  7881, PROBLEMS 0; 7867 passed, 13 failed, 1 skipped; `union-check`: PROBLEMS 0. The 13 failures
  were exactly the thirteen `EXPECTED_FAILED_IDS`, and the skip was the known Phase 39 id.
- `44-FULL-SUITE-2.md` at `a77cb0ded9`: 8459 passed, 13 expected failed, 1 known skip, union
  PROBLEMS 0.

## Requirements coverage

| Requirement | Status | Evidence |
|---|---|---|
| IDEM-01 | SATISFIED | SC1 row |
| IDEM-02 | SATISFIED | SC2 row |
| IDEM-03 | SATISFIED under R44-03. WR44-06 is accepted (R44-32); its security-record row, found missing at `277b95f747`, was added at `50a325bd96`. | SC3 row |
| IDEM-04 | SATISFIED | SC3 row (`test_blocked_and_failed_are_final_for_their_request`, `test_a_failed_run_spends_...`) |
| IDEM-05 | SATISFIED | SC4 row |
| IDEM-06 | SATISFIED under R44-106/R44-108/R44-110, with the R44-13/R44-108 named finding and the R44-120 residual. Previously PARTIAL. | SC5 row and "SC5 in detail" |

The six REQUIREMENTS.md boxes are still unchecked (`Pending`, re-read at HEAD). I did not change
them. No orphaned Phase 44 requirement exists.

## Anti-patterns

The 24 `src`/`schemas`/`tests` files changed in the phase range (`7b15ba62e4..HEAD`) contain no
`TBD`, `FIXME`, `XXX`, `TODO`, `HACK` or `PLACEHOLDER` marker (re-scanned at HEAD).

The module has two `except Exception` handlers (count re-checked at HEAD): `_run_opened` (`:1324`,
R43-04) and `_verified_rebuild` (`:926`, R44-43). Both are ruled. They are pinned by count and
location in `tests/test_run_service_ledger.py::test_the_shared_tail_keeps_one_exception_handler`
(R44-45, R44-48). 44-23/44-24 added no handler. The new helper catches nothing; it relies on
`_sealed_consistent` ("Never raises").

`SC5_UNRULED_EXCEPTION_PROBLEMS` and its branch are dead code, kept under developer ruling R44-112
and pinned unused by T7. The four, and then three more, "SC5 not met for rows 84-85" test docstrings
were reworded under R44-112/R44-116. The other older comments R44-109 left as history are superseded
by the block header at `:9153-9161`.

## Human verification required

None for behaviour. No `checkpoint:human-verify` gate is pending in this phase's scope. The gap found
was a record correction already ordered by R44-32/R44-55, and it was made at `50a325bd96`.

## Gaps summary

All five success criteria are verified, and the goal clause on developer rulings is met. Phase 44
closes both Phase 43 residuals, T-43-12 and T-43-52, at the next invocation.

The previous gap, SC5's "every write boundary", is closed:
- the six R44-51 seal paths and the two R44-53 paths have rows, completeness checks and
  phantom-publish controls;
- R44-107 closes T-44-53c, T-44-55c, T-44-59c and T-44-66 by later mitigation;
- rows 84-85, which a crash left without a final event, are fixed in src (R44-106) and end FAILED,
  exit 31, with their final event;
- R44-110 extends the same fix to the RAISED shape.

What SC5 carries is ruled:
- row 86's `TERMINAL_PACKAGE_PRESENCE_MISMATCH` finding on rows 84-86 (R44-13, R44-108), exempted
  only by name and pinned;
- the R44-120 residual (a pre-existing package, reachable only by tampering or a foreign writer).

I did not round anything up. The named finding is accepted, not met in the strict sense, and it is
the same surface as WR44-03.

**The gap this re-verification found was a record item, not code (closed at `50a325bd96`).** Developer ruling R44-32 ordered a WR44-06 accept
row "added to the Phase 44 verification and security record, with R44-08 as the rationale", and R44-55
ordered 44-SECURITY.md written "recording the WR44-06 accept under R44-32". This report carries the
verification half. 44-SECURITY.md (HEAD `277b95f747`) contains neither WR44-06 nor R44-32, and its
sign-off ticks "Accepted risks documented". Closing the gap needs a correction to 44-SECURITY.md (an
accept row and an Accepted Risks Log entry citing R44-32 and R44-08), then a re-check of this item.
It needs no new ruling, and I did not edit 44-SECURITY.md.

**Closed.** The orchestrator corrected the record at `50a325bd96`. I checked that commit
(`git show 50a325bd96`: only 44-SECURITY.md, +5/-2) and the rows at HEAD:
- register row `R44-32-WR44-06`, disposition accept (`:400`);
- Accepted Risks Log entry `AR-WR44-06` (`:429`), citing developer rulings R44-32 (rationale
  R44-08) and R44-55;
- an audit-trail row (`:491`);
- frontmatter `threats_total: 255`, `threats_closed: 255`, `threats_open: 0`.

No ruling was made, and none was needed. No gap remains.

WR44-03 is a developer deferral to tech debt (R44-29), not a pass.

Porcelain: 268 at the start of this re-verification. The verifier changed only this file (tracked),
so the porcelain count after this edit is 269 (268 plus ` M 44-VERIFICATION.md`). Previously: "268
before verification. After this file it is 269 (268 plus this one new file)."

---

_Verified: 2026-10-31_
_Verifier: Claude (gsd-verifier), re-verification under R44-51_
