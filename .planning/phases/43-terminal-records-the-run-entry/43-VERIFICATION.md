---
phase: 43-terminal-records-the-run-entry
verified: 2026-10-23T18:22:47Z
status: passed
score: 5/5 success criteria verified (SC3's missing-source clause under the developer's ruling R43-02)
overrides_applied: 0
head: 81b58ef031
deferred:
  - truth: "SC1 / TERM-01: every accepted run ends in exactly one sealed record -- except a store refusal mid-run or while sealing (T-43-12, accept) and an uncoded exception before CONSUMED (T-43-52, accept), which leave the run unsealed"
    addressed_in: "Phase 44"
    evidence: "Phase 44 goal: 'interrupting a run can never create ... a run with no outcome'; SC5: 'a crash matrix stops a run at every write boundary ... no row yields ... an accepted run without a terminal outcome'; SC4: resume before consumption. Both behaviours are pinned now by tests/test_run_service_entry.py::test_a_store_refusal_mid_run_leaves_the_run_unsealed_with_exit_33, ::test_a_store_refusal_while_sealing_reaches_exit_33 and ::test_an_exception_before_consumption_is_not_caught."
---

# Phase 43: Terminal Records & the Run Entry -- Verification Report

**Phase goal (ROADMAP.md:1976-1981):** Every accepted run, whatever stops it, ends in exactly one
sealed terminal record that accounts for all 21 controls from the profile, says whether it was
blocked or failed and where, and never carries a score or a compliance claim. It is reachable
through one `-m` command that opens no listener. The developer rules the state and accounting
vocabulary, the terminal record's field names, the exit-code table and the module names, either
in this phase's discussion or at a checkpoint.

**Requirements:** SVC-02, TERM-01, TERM-02, TERM-03, TERM-04. Other phases' ids read as not
covered here, which is expected.

**Verified:** 2026-10-23T18:22:47Z at HEAD `81b58ef031`, branch `planning/aa4-d8-milestone`.
**Status:** passed.
**Re-verification:** No. This is the phase's first VERIFICATION.md.

**Method.** I read the code and ran named test files one at a time with
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>`. I did not run the
full suite or the DEMO-0 sweep. Nothing ran live and no network was used. I settle no refusal-path
question here by probing values. Those questions are settled by the five reviews and the
developer's rulings, and I cite them.

## Goal achievement: success criteria

| # | Criterion (ROADMAP.md:1985-1997) | Status | Evidence |
|---|---|---|---|
| 1 | A named test drives every refusal and stop path on fixtures, and each ends in exactly one sealed record. A second seal is refused. A path that exits without sealing fails the test (planted negative control). | VERIFIED (two accepted residuals deferred to Phase 44, below) | `tests/test_run_service_entry.py::test_every_stop_path_seals_exactly_once` is parametrized over the 17-row `MATRIX`. That covers 1 SEALED, 5 BLOCKED, 5 FAILED, 1 journaled and 5 pre-run refusals. Every `STOP_CODES` member is a row: the BLOCKED codes `SVC_APPLICABILITY_NOT_BOUND`, `SVC_FIXTURE_MANIFEST_UNREADABLE`, `SVC_FIXTURE_CORPUS_MISMATCH` and `SVC_BOUND_FILES_NOT_PINNED`, and the FAILED codes `SVC_FIXTURE_ASSEMBLY_REFUSED`, `SVC_PACKAGE_PUBLISH_REFUSED`, `SVC_RUN_RAISED_UNEXPECTEDLY` and `SVC_BOUND_FILES_CHANGED_DURING_RUN`. Each RUN_OPENED row asserts exactly one `terminal.json` and runs the `seal_problems` cross-check. Second seal: `::test_a_second_seal_is_refused` gets `STORE_RECORD_EXISTS` on a re-publish, `STORE_TRANSITION_ILLEGAL` on a second final event, and `STORE_RECORD_EXISTS` from `entry._seal`, and the store is byte-identical afterwards. Planted negative control: `::test_the_sealing_check_is_load_bearing` replaces `_seal` with a no-op, and the checker then reports `TERMINAL_RUN_UNSEALED`. Also `tests/test_run_service_entry_gates.py::test_every_stop_code_the_entry_seals_is_in_the_table`. Code: `run()` `src/hayes_verify/run_service_entry.py:636-800` and `_seal` `:454-503`. The file ran `37 passed in 42.48s` (entry) and `14 passed in 3.85s` (entry_gates). |
| 2 | Each record holds 21 control rows built from the profile, one per control. A control not evaluated carries a state distinct from every evaluator outcome. A planted 20- or 22-row record is rejected by the schema. | VERIFIED | Every `oneOf` branch of `schemas/run_service_terminal_record.schema.json` has `control_accounting` `minItems` 21 and `maxItems` 21 (measured), and its `prefixItems` pin the profile's `control_id` order. `tests/test_run_service_terminal.py::test_the_rows_follow_the_profile_and_number_exactly_21` plants `20_rows`, `22_rows` and `swapped`. Each one is `VALIDATOR.is_valid(...) is False` and gives `TERMINAL_ROWS_MISMATCH`, and a short or reordered package is refused by `control_accounting_for`. `::test_the_accounting_states_are_outside_the_outcomes` shows EVALUATED and NOT_EVALUATED are both outside `CONTROL_OUTCOMES`. Rows come from the manifest's `control_ids` (`run_service_terminal.py:241`, `:280`). The file ran `14 passed in 1.37s`. |
| 3 | A blocked and a failed record differ by a field, and each carries a reason code and a stopped-at stage. A missing source appears as a named condition, and a test shows no missing source yields PASS or FAIL. | VERIFIED, with the missing-source clause met under the developer's ruling R43-02 | Field: `terminal_state` BLOCKED or FAILED, each with `reason_code` and `stopped_at`. The schema ties BLOCKED to the pre-CONSUMED states and FAILED to the post-CONSUMED states. `tests/test_run_service_terminal.py::test_blocked_and_failed_differ_by_a_field_and_carry_reason_and_stopped_at` builds every stop code, and `tests/test_run_service_entry.py::test_stopped_at_is_derived_from_the_event_log` checks `stopped_at == chain.current_state(...)` and that the final event's `reason_code` equals the record's. Missing source: the developer ruled R43-02 "Accept, 3 tests (Recommended)" (43-RULINGS-RESEARCH.md:31-44). The alternative "Mark SC3 clause unmet" was not chosen. The three tests: (i) `tests/test_run_service_entry_sources.py::test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate` takes 4 plants through `run()`. Each seals SEALED with 21 rows, every row has a non-null named condition, and no row is PASS or FAIL. Under real authority each row reads `UNSUPPORTED`/`EVALUATOR_NOT_INVOKED` (the masking). (ii) `tests/test_run_service_terminal.py::test_a_missing_source_is_copied_untouched_from_a_stand_in_artifact` shows the named EVIDENCE_* conditions copied untouched. (iii) `::test_a_dropped_supplied_class_fails_with_its_demo3_cause` gives FAILED with `FIXTURE_MANIFEST_UNUSABLE`. The sources file ran `9 passed in 2.99s`. |
| 4 | A completed run's sealed package replays byte for byte from its manifest, compared against a golden. No terminal record contains a score or compliance field (planted-field control). | VERIFIED | `tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte`: the package equals `docs/demo3/FIXTURE_RUN_PACKAGE.json` and the terminal record equals `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, `replay(...) == ()`, and the store is unchanged by replay. `::test_the_terminal_golden_is_independently_consistent` and `::test_replay_reports_each_planted_difference` also pass. Planted field: `tests/test_run_service_terminal.py::test_a_planted_score_field_is_rejected` rejects `score` at the root and `compliance_percent` on a row (`TERMINAL_FIELDS_MISMATCH`), and a planted `score` property in the schema trips the reserved-name shape check. The goldens are byte-identical (table below). The replay file ran `11 passed in 17.27s`. |
| 5 | The one `-m` command emits JSON. A gate proves its module closure imports no network module and reads no environment variable. `git diff --quiet -- pyproject.toml` exits 0. | VERIFIED | `main()` is at `run_service_entry.py:969` and the single `__main__` guard at `:1017`. `tests/test_run_service_command.py::test_the_command_is_the_one_m_command_of_the_service` shows only `run_service_entry.py` has a guard. `::test_every_command_outcome_prints_one_json_envelope` covers stdout JSON for every outcome. `tests/test_run_service_entry_gates.py::test_the_entry_closure_reaches_no_process_and_no_network` runs the network sweep with a planted `subprocess` control. `::test_the_entry_closure_reads_no_environment_variable` checks a 16-module closure and `environment_variable_reads == []`, with planted controls in `::test_the_env_read_gate_fires_on_planted_modules`. At run time, `tests/test_run_service_command.py::test_the_command_reads_no_environment_variable_at_run_time` records zero `os.environ` reads under R43-14's hand-written parser, and `::test_the_entry_closure_holds_no_argument_parser_library` also passes. `git diff --quiet -- pyproject.toml` gave exit 0, and `git diff --quiet 58d4584a0f~1 HEAD -- pyproject.toml` gave exit 0 over the whole phase range. The command file ran `15 passed in 8.94s`. |

**Score:** 5/5.

**Goal clause "ruled by the developer".** D43-01..D43-17 were selected at the orchestrator's own
AskUserQuestion on 2026-10-20 (43-CONTEXT.md, 43-DISCUSSION-LOG.md). That set includes the state
and accounting vocabulary (D43-06/07), the field list (D43-14), the module names (D43-15) and the
exit table (D43-17). R43-01..R43-13 are in 43-RULINGS-RESEARCH.md, R43-14 in 43-RULINGS-COMMAND.md,
and R43-15..R43-31 in 43-RULINGS-REVIEW.md, which has 17 verbatim Selection lines. Only the
developer's verbatim selections in these files count as rulings. Agent-authored text in plans,
SUMMARYs or reviews is not a ruling, and I treat none of it as one. Where a selection contradicted
itself (R43-21, R43-27), the orchestrator asked again (R43-23, R43-28) and did not infer. The one
`checkpoint:human-action` task (43-12 Task 1) is satisfied by R43-24. The plan 43-10 Task 1 gate
is satisfied by R43-19, committed at `fca6528dac`. The phase directory has no uncommitted change.

## Deferred items (Phase 44)

| # | Item | Addressed in | Evidence |
|---|---|---|---|
| 1 | A store refusal between appends, or of the terminal or final-event write, leaves the accepted run unsealed with exit 33 (T-43-12, accept, 43-04-PLAN.md:635). | Phase 44 SC5 | "no row yields ... an accepted run without a terminal outcome". Pinned by `test_a_store_refusal_mid_run_leaves_the_run_unsealed_with_exit_33` and `test_a_store_refusal_while_sealing_reaches_exit_33`. |
| 2 | An uncoded exception before CONSUMED propagates and leaves the run at AUTHORIZED (T-43-52, accept). R43-04's ruled option catches Exception only after CONSUMED. | Phase 44 SC4/SC5, goal "interrupting a run can never create ... a run with no outcome" | Pinned by `test_an_exception_before_consumption_is_not_caught`. |

## Required artifacts

| Artifact | Status | Details |
|---|---|---|
| `src/hayes_verify/run_service_terminal.py` (587 lines) | VERIFIED | A pure builder, the 21-row accounting, `STATE_OF_CODE`, the validator and `seal_problems`. Its closure is pinned by `tests/test_run_service_terminal_gates.py` (8 passed). |
| `src/hayes_verify/run_service_entry.py` (1018 lines) | VERIFIED | `run`, `_seal`, `replay`, `main`, the exit table at `:127-133`, `PINNED_BOUND_FILE_SHA256S` and the applicability pin. |
| `schemas/run_service_terminal_record.schema.json` | VERIFIED | 85877 B, sha256 `e1f08fb6bf692fee8b71b0894d549f6ab8ca2483f6af469a5a951a58a0dc7056`. Matches the figure pre-registered under R43-24. |
| `docs/run_service/TERMINAL_RECORD_GOLDEN.json` | VERIFIED | 9862 B, sha256 `f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874`. |
| `docs/demo3/FIXTURE_RUN_PACKAGE.json` (package golden) | VERIFIED | 33734 B, sha256 `94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3`. The phase range does not change it. |
| `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` | VERIFIED | `tests/test_run_service_applicability_pin.py` ran `4 passed in 96.23s`, including a fresh re-resolution checked for equality. |
| `schemas/run_service_manifest.schema.json`, `run_service_chain.py`, `run_service_store.py` | VERIFIED | Edits limited to D43-02 and R43-01 (phase-range numstat: manifest schema 8/0, chain 14/2, store 77/3). |

Pinned files unchanged over the phase range (`git diff --quiet 58d4584a0f~1 HEAD -- ...` exit 0):
`demo3_fixture_run.py`, `demo1a_contracts.py`, `fixture_package_launcher.py` and
`schemas/aa4_sealed_run_record.schema.json`.

## Key links

| From | To | Via | Status |
|---|---|---|---|
| `run()` | `demo3_fixture_run.build_document` | the direct call at `run_service_entry.py:734` | WIRED |
| `run()` | `store.publish_package` / `_seal` -> `store.publish_terminal_record` + `append_event` | `:484-495`, `:771` | WIRED |
| `_seal` | `terminal.terminal_record_for` | `:472` | WIRED |
| `main()` | `run()` / `exit_code_of` | the `__main__` guard at `:1017` | WIRED. Exercised by `test_every_command_outcome_prints_one_json_envelope` |
| `replay()` | rebuild and compare against the sealed files | `:828-960` | WIRED. Exercised by `test_a_sealed_run_replays_byte_for_byte` |

## Behavioral spot-checks and test runs

Each file ran in its own process, in sequence, through a background script
(`.../scratchpad/43-verify/run_targeted.sh`). The outputs are in the same directory.

| File | Result |
|---|---|
| tests/test_run_service_terminal.py | 14 passed in 1.37s |
| tests/test_run_service_terminal_gates.py | 8 passed in 2.58s |
| tests/test_run_service_entry_sources.py | 9 passed in 2.99s |
| tests/test_run_service_command.py | 15 passed in 8.94s |
| tests/test_run_service_entry_gates.py | 14 passed in 3.85s |
| tests/test_run_service_replay.py | 11 passed in 17.27s |
| tests/test_run_service_entry.py | 37 passed in 42.48s |
| tests/test_run_service_applicability_pin.py | 4 passed in 96.23s |

Total: 112 passed and 0 failed. I judged each run from its summary line, not from a piped exit
code. No probes are declared for this phase (Step 7c: none).

## Requirements coverage

| Requirement | Status | Evidence |
|---|---|---|
| SVC-02 | SATISFIED | SC5 row |
| TERM-01 | SATISFIED. T-43-12 and T-43-52 are accepted and deferred to Phase 44. | SC1 row |
| TERM-02 | SATISFIED | SC2 row |
| TERM-03 | SATISFIED under R43-02 (the masking is accepted as T-43-13) | SC3 row |
| TERM-04 | SATISFIED | SC4 row |

The REQUIREMENTS.md boxes for these five ids are still unchecked (`Pending`). I did not change
them. No orphaned Phase 43 requirement exists.

## Disclosures (not dropped)

**Full-suite gate (b), as recorded by the executors (not re-run here).** Every one of 43-11,
43-12, 43-13 and 43-14 reads `4 failed, 1115 passed`, with the checker printing `UNEXPECTED []` and
`ERRORS []`:

| Plan | Run time |
|---|---|
| 43-11 | 6909.79s |
| 43-12 | 5376.88s |
| 43-13 | 5214.71s |
| 43-14 | 6941.81s |

The four failures are the expected DEMO-0 sweep failures in `EXPECTED_FAILED_IDS`
(`scripts/suite_shard_tools.py:239-258`). They are not Phase 43 defects and they are not passing.
- Two come from live EMS HEAD provenance:
  - `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`;
  - `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`.
- Two come from terminal determinism (`S13_TIMEOUT_IDS`):
  - `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`;
  - `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`.

**Accepted residual risks.** Each has an `accept` row in a Phase 43 plan:
- T-43-12: a store refusal mid-run leaves the run unsealed.
- T-43-13: a missing source is masked by the applicability gate (R43-02).
- T-43-14: no ledger, so a different request naming the same authorization re-runs (D43-03).
- T-43-31: drift-test EMS read.
- T-43-34: the corpus changes between the check and the build.
- T-43-38: the target differs from the fixture target (R43-10).
- T-43-50: a package-publish or raised-unexpectedly FAILED stop cannot be re-derived.
- T-43-52: an uncoded exception before CONSUMED.
- T-43-54: an uncoded exception escapes `replay`.
- T-43-57: library `run()` with relative roots.
- T-43-63: package content is swapped under SEALED; replay sees it, the SC1 checker does not.
- T-43-64: `publish_package` still accepts a package for a terminal run.
- T-43-68 and T-43-72: post-open checks occupy the run id.
- T-43-77: docstring prose.
- T-43-84 and T-43-86: restored or swapped files inside the build (R43-25).
- T-43-89: an uncoded demo3 raise seals `SVC_RUN_RAISED_UNEXPECTEDLY`.
- **T-43-95 (GC43C-WR-01, R43-30 "Accept + pin test (Recommended)").** A bound file changed and
  restored inside the build so that demo3 refuses, or a transient read failure, seals FAILED
  `SVC_FIXTURE_ASSEMBLY_REFUSED`. Its replay gives `REPLAY_STOP_DIFFERS` over every tree. It is
  pinned by legs 5 and 6 of
  `tests/test_run_service_replay.py::test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run`.

**Deferred findings, all UNRULED.** The developer has given none of these a disposition. None was
accepted or approved.
- CR43-07, CR43-08, CR43-09, CR43-10, CR43-11 (43-REVIEW.md). Not asked about (R43-18 § Not
  ruled).
- GC43-IN-05, GC43-IN-06, GC43-IN-07, GC43-IN-08 (43-REVIEW-GAPCLOSURE.md). Not offered (R43-23
  § Not ruled).
- GC43B-IN-01, GC43B-IN-02 (43-REVIEW-GAPCLOSURE-2.md). Deferred, unruled (R43-28).
- GC43C-IN-01, GC43C-IN-02, GC43C-IN-03 (43-REVIEW-GAPCLOSURE-3.md). Deferred, unruled (R43-31).
- GC43D-IN-01, GC43D-IN-02, GC43D-IN-03, GC43D-IN-04 (43-REVIEW-GAPCLOSURE-4.md, round 5, 0
  Critical / 0 Warning). Not yet asked about.

**Review state.** Round 5 (`43-REVIEW-GAPCLOSURE-4.md`, commit `81b58ef031`) closed GC43C-WR-01
as ruled (R43-30). Every Critical and Warning raised across the five rounds was closed as ruled
(CR43-01..06; GC43-WR-01/02; GC43B-WR-01/02; GC43C-WR-01). I cite this and do not re-adjudicate
it.

**Human checkpoints.** These are satisfied only by the developer's verbatim selections in
43-RULINGS-RESEARCH.md, 43-RULINGS-COMMAND.md and 43-RULINGS-REVIEW.md. No agent-authored text was
counted as a ruling.

## Anti-patterns

The 23 files changed in the phase range contain no `TBD`, `FIXME`, `XXX`, `TODO`, `HACK` or
`PLACEHOLDER` marker. I found no stub returns. The broad `except Exception` at
`run_service_entry.py:789` is ruled (R43-04) and gated by
`test_the_entry_catches_exception_once_and_never_base_exception`. That it also re-codes coded
FAILED seals is CR43-07, which is unruled.

## Human verification required

None. Every checkpoint in the phase has a recorded developer ruling. Every criterion can be checked
by fixture test or code inspection.

## Gaps summary

No blocking gap. Two accepted residuals, unsealed runs after a store refusal or an uncoded
pre-CONSUMED exception, belong to Phase 44's crash matrix and resume criteria. The missing-source
clause of SC3 is met in the form the developer ruled (R43-02): through `run()` it shows as
EVALUATOR_NOT_INVOKED, not as the specific EVIDENCE_* code. Eighteen Info findings remain unruled.

Porcelain: 268 before verification. After this file it is 269 (268 plus this one new file).

---

_Verified: 2026-10-23T18:22:47Z_
_Verifier: Claude (gsd-verifier)_

## Addendum 2026-10-24: governed full suite (orchestrator, appended; the report above is unchanged)

Under the developer's ruling R43-32 "Run full suite first (Recommended)" (`43-RULINGS-REVIEW.md`,
f61267fc27), the orchestrator ran the governed six-shard suite at the frozen commit `f61267fc27`.
`git diff --name-only 81b58ef031 f61267fc27` (this report's HEAD to the frozen commit) names only
this report and `43-RULINGS-REVIEW.md`, so no source or test file changed between them. The result is recorded in `43-FULL-SUITE.md` (f2128534b0):

- `collect-check`: `whole 7671 shards [46, 1493, 1151, 1497, 1305, 2179]`, `PROBLEMS 0`.
- 7657 passed, 13 failed, 1 skipped.
- `union-check`: `PROBLEMS 0`, exit 0. The failed set equals the thirteen `EXPECTED_FAILED_IDS`,
  and the one skip is the known Phase 39 id.

The first launch was cut off during shard 2 by a low-memory stop. That partial output had no
summary line and was not counted. Shards 2-6 were relaunched under the developer's ruling "Resume
from shard 2 (Recommended)", after every precondition was re-checked. `measure-record` was not run.

SVC-02 and TERM-01..04 were ticked by hand in `REQUIREMENTS.md` (f2128534b0). The ticks cite this
report's SC rows and the full suite. Status stays passed, 5/5. The two accepted residuals
(T-43-12, T-43-52) are still deferred to Phase 44. The 18 review findings disclosed above are still
unruled.
