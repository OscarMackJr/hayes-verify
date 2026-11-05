---
phase: 48-entry-seal-path
verified: 2026-11-05T02:42:56Z
status: passed
score: 5/5 must-haves verified
overrides_applied: 0
deferred:
  - truth: "IN48-01..05 (R48-13, 'Carry to the gate (Recommended)')"
    addressed_in: "Phase 51"
    evidence: "Phase 51 SC1: 'The review packet ... quotes every carried item ... with its source record and its outcome as fixed, recorded or developer-accepted'"
  - truth: "Alias-reference residue of the WR48-04 reader-reference pin (plan-checker round 2), open for the gate"
    addressed_in: "Phase 51"
    evidence: "48-04-SUMMARY.md § Open item for the Phase 51 gate; Phase 51 SC1 (every carried item)"
  - truth: "Agent readings in 48-SEAL-PATH-RECORD.md (D44-14 agreement; 'once' in test_the_entry_catches_exception_once_and_never_base_exception; main's outcomes split across two tests) await the developer"
    addressed_in: "Phase 51"
    evidence: "Phase 51 goal: 'The developer, not an agent, rules on each carried item's outcome'"
---

# Phase 48: Entry Seal Path Verification Report

**Phase Goal:** The run entry's fresh-run and existing-run seal path is sound against its carried
debt, in one change at the shared pre-publish point: CR45-W2, CR43-08, CR43-07, WR44-03, the
T-44-136 residue and the library `run()` consumed-set contract (W1). Each fork ruled by the
developer (Q9); only ruled codes, counts and assertions authorized (Q8); the crash-matrix seal
call-site pin changes once.
**Verified:** 2026-11-05T02:42:56Z (2026-11-04 local)
**Status:** passed
**Re-verification:** No -- initial verification (no prior 48-VERIFICATION.md)
**HEAD verified:** `d58d454cbf` ("docs(48): track 48-04 complete by hand (4/4); phase not yet
verified"). Nothing under `src/` or `tests/` changed after `76fe6b1010` (`git diff --name-only
76fe6b1010 HEAD` lists only ROADMAP.md, STATE.md and 48-04-SUMMARY.md); the working-tree
`src/hayes_verify/run_service_entry.py` equals HEAD (`git diff --quiet HEAD -- ...` exit 0).

This report is agent-authored. It rules on nothing and closes no debt id by record; every item
carried to the Phase 51 gate stays open.

## Goal Achievement

### Observable Truths (the five ROADMAP success criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Named fixture tests plant a retained-binding refusal and a fresh-run corpus binding that differs from the manifest and assert the ruled store state; no `package.json` beside the CR45-W2 terminal record unless the ruling accepts that residue, recorded verbatim | VERIFIED | Code: `_pre_publish_problem` is called in `_run_opened`'s inner try after `_acquire_document` and before `publish_package`, raising `RetainedSetRefusedError` into the existing `SVC_FIXTURE_ASSEMBLY_REFUSED` site (`run_service_entry.py:1631-1633`, seal `:1651`). Tests (exist by AST, PASSED in `r48-04-all.txt`, re-run by me: `tests/test_run_service_retained_seal.py` `9 passed in 4.56s`): `test_a_retained_binding_refusal_leaves_no_package_beside_its_record` (asserts `_packages(store_root) == []`, sealed package None, FAILED), `test_the_pre_publish_binding_check_is_load_bearing` (legs `[0, 1, 0]`), `test_a_fixture_only_package_whose_corpus_differs_is_failed_before_publish`, `test_the_next_invocation_after_an_outer_record_refusal_is_a_failed_duplicate` (F1), `test_a_fixture_only_binding_refusal_replays_as_stop_differs` (R48-06). The concurrent residue is accepted verbatim by R48-03 (quoted in 48-RULINGS-PLAN.md and 48-SEAL-PATH-RECORD.md; T-48-07 `accept`). |
| 2 | Planted failure in each coded FAILED seal and the SEALED seal is never re-coded RAISED; every `main` outcome, including a second failure in the handler, gives exactly one envelope; any code/exit/handler change is a ruled one | VERIFIED | AST (mine, `verify48-ast.py`): the RAISED seal moved `_run_opened` ordinal 7 -> 4 (Design B, R48-04); coded seals sit in `except FixtureRunRefusedError` / `else:` outside any `except Exception` body. `main` wraps `run()` in one `except Exception` answering `SVC_COMMAND_RAISED_UNEXPECTEDLY` (`:2077-2091`). Tests PASSED: `test_a_failure_in_each_coded_seal_is_never_recoded_raised` (5 nodes: `_run_opened` 2,3,5,6,7), `test_a_failure_in_each_existing_run_seal_is_never_recoded_raised` (3 nodes, in `tests/test_run_service_resume.py`: verify_sealed, verify_failed, interrupted), `test_a_sealed_builder_refusal_leaves_no_package_beside_a_failed_record` (F2), `test_every_command_outcome_prints_one_json_envelope` (7 outcomes), `test_a_failure_escaping_run_prints_one_envelope` (2 nodes: second failure in the handler; failure in the SEALED seal), `test_the_command_guard_is_load_bearing`, `test_no_coded_seal_sits_in_a_try_body_that_catches_exception`, `test_the_coded_seal_placement_rule_is_load_bearing`, `test_the_entry_catches_exception_once_and_never_base_exception`, `test_the_shared_tail_keeps_one_exception_handler`. Changes: exactly one new code and one new exit (D48-03), handler count 2 -> 3 (D48-03) then 3 -> 4 (R48-10). |
| 3 | D44-14 and VERIFY_PACKAGE_THEN_SEAL agree under the WR44-03 ruling, with a named test per verify-failure cause | VERIFIED | `_verify_inputs_refusal` (`:1135-1173`): drift -> 34 `SVC_BOUND_FILE_DIGEST_MISMATCH`; missing/wrong fixture dir, other corpus, set for a null binding (CR48-01), retained-set omitted/other/mismatched -> 35 `SVC_FIXTURE_MANIFEST_UNREADABLE`, as R48-01 and R48-11 rule; no new code. Per-cause tests PASSED: `test_verify_over_bound_file_drift_refuses_at_34_and_leaves_the_run_open`, `..._a_missing_fixture_directory_...`, `..._a_wrong_fixture_directory_...`, `..._a_different_corpus_...`, `test_verify_with_another_retained_set_refuses_and_leaves_the_run_open`, `test_a_retained_run_rebuilds_through_the_uncounted_seam` (F7), `test_the_rebuild_target_recheck_is_load_bearing` (F8), `test_verify_with_a_set_for_a_fixture_only_run_refuses_and_leaves_the_run_open` (CR48-01), `test_the_null_binding_set_refusal_is_load_bearing`, `test_the_rebuild_target_backstop_is_load_bearing` (WR48-03); FAILED cases that stay: `test_verify_over_a_bound_rebuild_that_differs_still_seals_failed`, `test_verify_over_unbound_applicability_records_still_seals_failed`, F6; plus `test_the_verify_input_binding_check_is_load_bearing`, `test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed` (R48-09/10), `test_a_durable_package_is_verified_by_rebuilding_and_sealed`, `test_no_recovery_path_writes_a_second_package_or_rewrites_a_record`. My re-run of `review48-repro1.py`: refusal `SVC_FIXTURE_MANIFEST_UNREADABLE`, exit 35, run left open (tail `0006-EVALUATING.json`, package golden), next call with bound inputs SEALED exit 0. "Agree" rests on the record's agent reading (carried, see Disclosures). |
| 4 | T-44-136 RAISED-after-publish residue shown unreachable, as ruled (D48-04); W1 consumed-set contract enforced as ruled (D48-06) with a named stale-set test | VERIFIED | Design B puts publish and the SEALED seal in `else:` (`:1668-1695`), so no post-publish fault reaches the RAISED handler. `test_a_fault_after_the_package_publish_never_seals_raised` (F4, renamed from `..._finishes_under_r44_110`) PASSED: terminal None, package present, next call SEALED exit 0. `run()` unions a frozenset `consumed_ids` with `store.read_consumed_ids` (`:1737-1743`). Tests PASSED (in `tests/test_run_service_single_use.py`, re-run by me `10 passed in 3.38s`): `test_a_stale_consumed_set_journals_a_spent_authorization` (journaled, exit 32, no run dir, ledger unchanged), `test_the_ledger_union_is_load_bearing` (armed 32 / disarmed BLOCKED 30 / restored 32), `test_a_ledger_refusal_in_run_answers_33_and_writes_nothing`. |
| 5 | `EXPECTED_SEAL_CALL_SITES` and `SEAL_CALL_SITE_SOURCES` change in one commit; each changed seal site has a load-bearing leg; `tests/test_run_service_pins.py` still proves the 45 certified files byte-unchanged | VERIFIED | `git log 4fb4473fe3..HEAD -- tests/test_run_service_crash_matrix.py` lists one commit, `aea8725498`; `git diff --quiet 9ca6acd1e2 HEAD -- tests/test_run_service_crash_matrix.py` exit 0 (48-04 did not touch it). `48-PIN-DELTA-CHECK.py.txt` (my run): `FILE COMMITS 1`, `PIN COMMIT aea8725498...`, `PIN COMMITS 1`, `QUOTES 15`, `PROBLEMS 0`; `--self-test`: `SELF-TEST 5/5`. Moved sites (P0 vs HEAD by AST): `_run_opened` RAISED 7->4, BOUND 4->5, PUBLISH 5->6, SEALED 6->7; `test_each_moved_run_opened_seal_site_is_load_bearing` has exactly those 4 nodes (`raised`, `bound_changed`, `package_refused`, `resume`), all PASSED. `tests/test_run_service_pins.py` (my run): `6 passed in 6.17s`, `PINNED_COUNT = 45`. |

**Score:** 5/5 truths verified

### Deferred Items

| # | Item | Addressed In | Evidence |
|---|------|-------------|----------|
| 1 | IN48-01..05 (R48-13) | Phase 51 | SC1: packet quotes every carried item with its outcome |
| 2 | Alias-reference residue of the WR48-04 pin (checker round 2) | Phase 51 | 48-04-SUMMARY § Open item; SC1 |
| 3 | Agent readings in 48-SEAL-PATH-RECORD.md, incl. the D44-14 note | Phase 51 | Goal: the developer rules on each carried item |

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/run_service_entry.py` | pre-publish check, Design B tail, main guard, ledger union, VERIFY pre-check, CR48-01 branch | VERIFIED | 2098 lines; all six changes present and exercised by the tests above |
| `tests/test_run_service_crash_matrix.py` | single seal pin edit, F4, F5, F9, moved-site legs | VERIFIED | one commit `aea8725498` |
| `tests/test_run_service_retained_seal.py`, `..._entry.py`, `..._command.py`, `..._entry_gates.py`, `..._ledger.py`, `..._resume.py`, `..._retained_recovery.py`, `..._retained_gaps.py`, `..._single_use.py`, `..._duplicate.py` | named tests per criterion | VERIFIED | 44 named tests: every one a top-level def (AST) with PASSED lines in `r48-04-all.txt` (`verify48-tests.py`: `PROBLEMS 0`) |
| `48-SEAL-PATH-RECORD.md`, `48-PIN-DELTA-CHECK.py.txt` | HSEAL-01/04/07 record and its check | VERIFIED | check `PROBLEMS 0`, self-test 5/5 |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| `_run_opened` | `_pre_publish_problem` -> `retained.package_binding_problem` | `globals()` lookup before `publish_package` | WIRED | `:1631`; raise routes to the `:1651` seal |
| `_existing_run` VERIFY | `_verify_inputs_refusal` | call, refusal returns `_envelope(reason_code=...)` before any seal | WIRED | fourth `except Exception` (`:1471`) falls through (R48-09/10) |
| `main` | `run()` | `try/except Exception` -> `SVC_COMMAND_RAISED_UNEXPECTEDLY` | WIRED | `exit_code_of` maps it to 36 (`:1844-1845`) |
| `run()` | `store.read_consumed_ids` | union with frozenset arg | WIRED | `:1737-1743` |

### Behavioral Spot-Checks and Re-derivations (run by this verifier)

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Exit table | `verify48-ast.py` (HEAD) | 8 constants, `(0, 30, 31, 32, 33, 34, 35, 36)`; P0 `4fb4473fe3` had 7 | PASS |
| Handler count | same | `{'exception': 4, 'base': 0, 'bare': 0}`: `_verified_rebuild:1235`, `_existing_run:1471`, `_run_opened:1660`, `main:2091`; P0 had 2 | PASS |
| Seal sites | same | 14 `globals()["_seal"]` calls (`_existing_run` 6, `_run_opened` 8), 0 direct `_seal(` calls; P0 also 14 | PASS |
| SVC_ names in module | same | 6 at HEAD vs 5 at P0; only `SVC_COMMAND_RAISED_UNEXPECTEDLY` added | PASS |
| CR48-01 fixed | `review48-repro1.py` | refusal 35, `run_id None`, run open, then SEALED 0 | PASS |
| CLAUDE.md committed tree | `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` | exit 0 | PASS |
| No schema/script/pyproject/certified change since `139ff5d1c3` | `git diff --name-only 139ff5d1c3 HEAD` | only `.planning/...`, `src/hayes_verify/run_service_entry.py` and 11 `tests/test_run_service_*.py`; no `schemas/`, `scripts/`, `pyproject.toml`, `contracts/`; pins test 6 passed | PASS |
| Targeted files | pytest, one process, `-p tests.aa4_suite_netblock` | `retained_gaps` 17 passed in 18.53s; `retained_seal` 9 passed in 4.56s; `single_use` 10 passed in 3.38s; `pins` 6 passed in 6.17s | PASS |
| Closing run | `r48-04-all.txt` final line | `1490 passed in 905.75s (0:15:05)`; 1490 PASSED lines, 0 FAILED/ERROR; ended 21:34 after `76fe6b1010` (21:18:50) | PASS (not re-run; full set not run by this verifier) |

### Probe Execution

| Probe | Command | Result | Status |
|-------|---------|--------|--------|
| `48-PIN-DELTA-CHECK.py.txt` | `./.venv/Scripts/python.exe <file>` | exit 0, `PIN COMMITS 1`, `PROBLEMS 0` | PASS |
| same, `--self-test` | `... --self-test` | exit 0, `SELF-TEST 5/5` | PASS |

### Requirements Coverage

| Requirement | Source Plan | Status | Evidence |
|-------------|-------------|--------|----------|
| HSEAL-01 | 48-01, 48-03 | SATISFIED | Truth 1 |
| HSEAL-02 | 48-01 | SATISFIED | Truth 1 |
| HSEAL-03 | 48-01, 48-04 | SATISFIED | Truth 2 |
| HSEAL-04 | 48-02, 48-03, 48-04 | SATISFIED | Truth 3 |
| HSEAL-05 | 48-01 | SATISFIED | Truth 4 |
| HSEAL-06 | 48-01 | SATISFIED | Truth 4 |
| HSEAL-07 | 48-01, 48-03 | SATISFIED | Truth 5 |

No orphaned requirement. The REQUIREMENTS.md boxes still read `[ ]` / Pending; this verifier did
not tick them (a hand tick with its derivation is the project's practice).

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `git diff 4fb4473fe3 HEAD -- src tests` added lines | - | TBD/FIXME/XXX/TODO/HACK/placeholder | none found | - |
| `.planning/ROADMAP.md` § Phase 48 | `**Plans**` | reads "3 plans, waves 1-3" over 4 ticked plans (48-04 is the gap plan) | Info | text only |

## Disclosures carried as they stand

None of these is closed by this report.

- **R48-01..13** are the developer's rulings (48-RULINGS-PLAN.md R48-01..06; 48-RULINGS-EXECUTE.md
  R48-07..13), each selected through the orchestrator's own `AskUserQuestion`. Every one selected
  the "(Recommended)" option, except R48-12, which selected all four warnings.
- **R48-09's option text was wrong.** It said the fall-through needed "no existing assertion
  change". The 48-02 rehearsal showed it needed a fourth `except Exception` handler. **R48-10**
  replaced that clause only and authorized exactly two pins, 3 -> 4
  (`tests/test_run_service_entry_gates.py:596` `handler_profile`, `tests/test_run_service_ledger.py:635`).
  So the count of 4 at HEAD comes from D48-03 (2 -> 3) plus R48-10 (3 -> 4). It does not come from
  the CR43-07 option alone.
- **F1-F9** (R48-02, "Authorize all nine as listed"): F1 rename in `test_run_service_retained_seal.py`;
  F2 disarmed leg in `test_run_service_entry.py`; F3 `test_run_service_ledger.py:635` 2 -> 3 (later
  3 -> 4 under R48-10); F4 rename to `test_a_fault_after_the_package_publish_never_seals_raised`;
  F5 stale-read stand-ins, set-up only, in single_use, resume (two tests) and the crash-matrix
  `_run_sealing` driver; F6 rename to
  `test_a_durable_package_that_differs_seals_failed_and_unbound_inputs_refuse`; F7 and F8 not
  renamed; F9 the seal pin and plant tables (the HSEAL-07 commit `aea8725498`).
- **R48-03 race residue (accepted):** if the retained set changes between the pre-check and
  `_seal`, a package still sits beside a FAILED record, and the next invocation answers
  `STORE_LOG_NOT_INTACT`. `_seal`'s D45-03 backstop stays in place. T-48-07 carries `accept`.
- **R48-05 misnomer:** when a fixture-only corpus differs, the cause is still
  `RETAINED_OUTER_RECORD_ABSENT`, a misnomer for a run with no retained set. The docstring says so
  (`run_service_entry.py:430-433`).
- **R48-06 replay change:** a fixture-only binding-refusal record now replays as
  `REPLAY_STOP_DIFFERS` (it was `REPLAY_SEAL_INCONSISTENT` at P0). A test pins it, and the change is
  listed for the Phase 51 packet.
- **IN48-01..05 go to the Phase 51 gate (R48-13):**
  - IN48-01: the R48-09 fall-through skips the whole pre-check chain;
  - IN48-02: a document without bindings is re-coded from BOUND_FILES_CHANGED to ASSEMBLY_REFUSED (reachable only through a stand-in);
  - IN48-03: two coded-seal cases share one target key;
  - IN48-04: the placement rule is lexical only;
  - IN48-05: F6's second leg asserts less than the dedicated helper.
- **Alias-reference residue (plan-checker round 2), open for the gate:** `entry_reader_references`
  misses a reader called through an alias (`_r = _read_json_file; _r(...)`, or
  `_r = globals()['_read_json_file']`). Either form would let a new read pass the WR48-04 pin. This
  is the same class as IN48-04 and T-42-52, and the helper's docstring states the limit.
- **Seal-path record D44-14 note:** the record's "the text and the code agree" is an agent reading,
  not a ruling. For a retained set supplied to a fixture-only run's VERIFY, the reading was false at
  `9ca6acd1e2`: CR48-01 sealed that run FAILED (exit 31) beside its golden package, and then every
  call answered 33. The reading has held since `d37bf54570`, which my repro run confirms. The record
  itself was not edited after 48-03. The developer confirms or corrects the reading at Phase 51.
- **The duplicate-file stop (R48-07):** the 48-01 red-set run (`58 failed, 1281 passed`) failed
  one node outside the prediction,
  `tests/test_run_service_duplicate.py::test_the_duplicate_check_is_load_bearing`. It was resolved
  by an F5-style stand-in with no assertion change (`2cb1f71102`).
- **The guard stops:**
  - **R48-08:** the guard denied the 48-02 executor's grep because its pattern contained the
    interpreter's bare name. The ruling was script files for guarded literals for the rest of v6.1.
  - **48-02's second stop (R48-10):** the executor stopped with nothing edited, and the ruling is
    recorded above.
  - **This verification:** every check that needed a guarded literal went through
    `verify48-*.py` scratch scripts. No command was denied.
- **Phase 48 debt dispositions:** T-43-34 and T-43-89 moved, and they stay OPEN with owner
  `51 gate` in 47-DEBT-DISPOSITION.md.

## Verifier side effects and limits

- **Side effect:** running `review48-repro1.py` created one more `review48-*` temp directory in the
  session scratchpad. That is the script's own `mkdtemp`, and nothing in the repository changed.
- **My own error, corrected:** in the first pass of `verify48-tests.py` I mapped four test names to
  the wrong files (they live in `test_run_service_resume.py` and `test_run_service_single_use.py`).
  I corrected the mapping and re-ran it, and it reported `PROBLEMS 0`.
- **Porcelain:** 268 before and after, plus this file.
- **Not done:** I did not run the full run-service set or the crash matrix. I did not re-audit the
  `<threat_model>` rows against CLAUDE.md. I did not recompute any verification digest.

## Gaps Summary

None found. Every success criterion has code-level evidence, named tests that exist and passed at
the closing run (`1490 passed`), and re-derivations or targeted re-runs of my own. The open items
are carried to the Phase 51 gate, which is the developer's ruling point.

---

_Verified: 2026-11-05T02:42:56Z_
_Verifier: Claude (gsd-verifier)_
