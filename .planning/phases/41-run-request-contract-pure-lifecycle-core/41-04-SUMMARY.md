---
phase: 41-run-request-contract-pure-lifecycle-core
plan: 04
subsystem: run-service request contract, stage 3 (run authorization)
tags: [run-authorization, SVC-04, P41-03, D41-05, D41-06, D41-07, D41-08, D41-14, shard-6, phase-gate]
requires: [41-03]
provides:
  - "schemas/run_service_authorization.schema.json: closed Draft 2020-12 run-authorization record (record_kind RUN_SERVICE_AUTHORIZATION)"
  - "src/hayes_verify/run_service_request.py: stage-3 chain (clock code + five defect codes), check_authorization, evaluate_request"
  - "tests/test_run_service_authorization.py: nineteen SVC-04 tests with in-memory legs"
affects: [tests/suite_shards.json, tests/suite_estimates.json]
tech-stack:
  added: []
  patterns:
    - "stage-3 predicates take (request, authorization, consumed_ids, now) and are looked up by name at call time through the existing _first_refusal"
    - "the ledger type is checked before any stage; a non-frozenset is a TypeError, never a refusal code"
key-files:
  created:
    - schemas/run_service_authorization.schema.json
    - tests/test_run_service_authorization.py
  modified:
    - src/hayes_verify/run_service_request.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "Stage-3 scope well-formedness re-applies the stage-1 patterns and the target length cap through a private _scope_well_formed. It does not call the stage-1 predicates, so a stage-1 disarm leg cannot change stage 3."
  - "_authorization_in_window re-validates now, start and end with is_utc_instant before comparing. That keeps it total when the clock predicate is disarmed (a non-string now gives EXPIRED, not a TypeError)."
  - "_authorization_not_consumed refuses a non-string id rather than test membership, so an unhashable id cannot raise."
requirements: [SVC-04]
metrics:
  completed: 2026-10-18
  tasks: 3
  files: 5
requirements-completed: [SVC-04]
---

# Phase 41 Plan 04: Run-authorization stage and phase gate Summary

This plan adds stage 3 to the run-service request module. Stage 3 is a first-match chain with six codes. `SVC_CLOCK_INSTANT_INVALID` comes first and is a caller error (P41-03). The five defect codes follow: `SVC_AUTHORIZATION_ABSENT`, `_MALFORMED`, `_EXPIRED`, `_OUT_OF_SCOPE` and `_ALREADY_CONSUMED`.

The clock is only the injected `now` string. The window is start-inclusive and end-exclusive. The consumed set must be a `frozenset`, and any other type raises `TypeError`.

The plan also adds a closed `RUN_SERVICE_AUTHORIZATION` record schema and `evaluate_request`, which runs the three stages in order. Nineteen named tests prove SVC-04, and every test has at least one in-memory RED leg. The phase-gate affected sweep failed only on 4 ids, all in `EXPECTED_FAILED_IDS`.

## Baseline

- N0 (`git status --porcelain | wc -l`, first step): **268**
- Before the commit, the count was 273: N0 plus the 5 task files. After the commit it was 268. Before the phase-gate run it was 268, after the phase-gate run 268, and after the Task 3 verify 268.
- Rule 9 after the commit and again after the phase gate: `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?` printed `EXIT=0`. `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"` printed `0`. Porcelain was `268`.

## Commit

- `8c093f6f78` feat(41-04): run-authorization stage with five defect codes, clock code and closed record schema (SVC-04, P41-03)
  - name-status: `A schemas/run_service_authorization.schema.json`, `M src/hayes_verify/run_service_request.py`, `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_authorization.py`
  - numstat: `72 0` schema, `164 0` module, `5 0` estimates, `1 0` shards, `800 0` test file. The module has 0 removed lines, and no stage-1 or stage-2 node changed.
  - `git ls-files --eol`: `i/lf w/lf` for the schema, the module and the test file.

## Acceptance checks

- Module one-liner: `6 5 5 False 21`. The module resolved to `C:\temp\standars\hayes-verify\src\hayes_verify\run_service_request.py`.
- Schema one-liner: `[] [] [] [] True False`.
- `grep -cE "re\.compile|\.now\(|utcnow|\.today\(|time\.time" src/hayes_verify/run_service_request.py`: `0`.
- `ruff check` on the module and on the test file: `All checks passed!`. `ruff format` was applied to the new test file only. The module was already formatted.
- `grep -c "^def test_" tests/test_run_service_authorization.py`: `19`. `grep -c "with .* as monkeypatch"`: `0`. `grep -c "FIXTURE-NOT-A-GRANT-"`: `0`.
- shard-6 one-liner: `6 True`.
- The module's imports are unchanged: `__future__`, `hashlib`, `json`, `re`, `datetime`, `typing`. `test_request_module_closure_is_exactly_the_declared_set` stayed green in every run.

## Test runs (summary lines verbatim)

| Run | Scope | Summary line |
|-----|-------|--------------|
| Task 1 verify (module edit only) | request, request gates, run_service gates | `57 passed in 0.67s` |
| Single-file, estimate | `tests/test_run_service_authorization.py` | `31 passed in 0.34s` |
| Task 2 pre-commit | all six `tests/test_run_service_*.py`, partition, six-tools, profile boundaries | `159 passed in 21.88s` |
| Task 2 verify, after commit | six `test_run_service_*.py`, line-length regression, partition | `119 passed in 11.25s` |
| Phase gate (`$SP/phase-gate.txt`, `-rA`) | affected-sweep set below | `4 failed, 1584 passed in 4605.38s (1:16:45)` |
| Task 3 verify | six `test_run_service_*.py` and profile boundaries, `-rA` | `123 passed in 10.79s` |

Estimate entry added: `{"path": "tests/test_run_service_authorization.py", "seconds": 0.34, "summary_line": "31 passed in 0.34s"}`.

### Phase-gate run

Command (background, `-q -rA -p tests.aa4_suite_netblock`):
`tests/test_run_service_*.py tests/test_demo1a_profile_boundaries.py tests/test_demo0_*.py tests/test_demo2_layer_confinement.py tests/test_demo3_seam_isolation.py tests/test_demo3_debt_seam_and_schema.py tests/test_demo3_debt_suite_measurement.py tests/test_aa4_suite_offline.py tests/test_aa4_launcher_purity.py tests/test_aa4_one_run_authorization_artifact.py tests/test_d8_closure_records.py tests/test_aa4_run_record_sink.py tests/test_portfolio_purity.py tests/test_stream_identity_authority.py tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_suite_shard_six_measurement.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py tests/test_aa4_suite_credential_sweep.py tests/test_aa4_evidence_contract.py`

The membership script was written with the Write tool and run with the venv interpreter. It reads `EXPECTED_FAILED_IDS` through `runpy.run_path` on `scripts/suite_shard_tools.py`, and printed:

```
EXPECTED_FAILED_IDS count: 13
final line: 4 failed, 1584 passed in 4605.38s (1:16:45)
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected IN_EXPECTED
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value IN_EXPECTED
FAILED tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected IN_EXPECTED
FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist IN_EXPECTED
UNEXPECTED []
ERRORS []
```

The failure messages are the known ones. Both `test_demo0_summary` ids fail with `AssertionError: assert ['ems_branch'...IES_MODIFIED'] == []`, the live-EMS-HEAD provenance drift. Both `test_demo0_terminal_determinism` ids fail with `subprocess.TimeoutExpired`. These are the same 4 ids that failed in 41-02 and 41-03.

### D41-15 command leg and tripwire end state

- `git diff --stat ba327723bc234c68ba6e935f6d896cd445424098 HEAD -- 'src/hayes_verify/aa4_*.py' 'src/hayes_verify/demo1a_*.py' 'src/hayes_verify/demo1b_*.py' 'src/hayes_verify/demo2_*.py' 'src/hayes_verify/demo3_*.py' schemas/aa4_sealed_run_record.schema.json src/hayes_verify/fixture_package_launcher.py` printed nothing.
- `grep -c "assert len(outside) == 54"` printed `1`. `grep -c "assert len(outside - new_since_phase_23) == 35"` printed `1`. `grep -cE '^ +"(run_service_lifecycle|run_service_request)\.py",$'` printed `2`. The `new_since_phase_23` literal holds `19` names. The last commit to touch `tests/test_demo1a_profile_boundaries.py` is still `02a22c5732` (41-03), so this plan did not edit it.
- `ls src/hayes_verify/run_service_*.py schemas/run_service_*.json | wc -l`: `4`.

## Disarm-leg (RED) evidence

All legs ran in memory. The scratch script `4104-disarm.py` rebound attributes on `hayes_verify.run_service_request` and on the test module with `pytest.MonkeyPatch`, called each test function, and then called `undo()`. The sha256 of the module, the schema and the test file was the same before and after (`sha256 unchanged: True`), and no stray file was written. Every RED below is the named test's own `AssertionError`, or `pytest.raises`'s `Failed` for the ledger test. None comes from an ImportError.

```
LEG clock predicate always True / unparseable-now test: RED at line 368: assert check_authorization(_request(), None, frozenset(), now) == (
LEG clock code counted as a defect / unparseable-now test: RED at line 357: assert SVC_CLOCK_INSTANT_INVALID not in AUTHORIZATION_DEFECT_CODES
LEG absent ignores id mismatch / another-id test: RED at line 383: assert check_authorization(_request(), other, frozenset(), NOW) == SVC_AUTHORIZATION_ABSENT
LEG absent ignores id mismatch / degenerate[authorization_id]: RED at line 512: assert wrong == {}, path
LEG absent ignores id mismatch / EMS-in-place test: RED at line 467: assert check_authorization(_request(), record, ...) == SVC_AUTHORIZATION_ABSENT
LEG window skips calendar check / agreement test: RED at line 542: assert set(disagreements) == set(HAND_STRICTER_THAN_SCHEMA), disagreements
LEG window skips calendar check / missing-window test: RED at line 410: assert check_authorization(_request(), case, frozenset(), NOW) == (
LEG HAND_STRICTER_THAN_SCHEMA emptied / agreement test: RED at line 516: assert HAND_STRICTER_THAN_SCHEMA != frozenset()
LEG end inclusive / window-boundaries test: RED at line 397: assert code(WINDOW_END) == SVC_AUTHORIZATION_EXPIRED
LEG end inclusive / five-defects test: RED at line 339: assert results == list(AUTHORIZATION_DEFECT_CODES)
LEG scope check always True / five-defects test: RED at line 339: assert results == list(AUTHORIZATION_DEFECT_CODES)
LEG ledger ignored / consumed-set test: RED at line 418: assert check_authorization(_request(), _authorization(), consumed, NOW) == (
LEG ledger type not checked / ledger TypeError test: RED (Failed) at line 433: with pytest.raises(TypeError):
LEG well-formed always True / EMS-in-place test: RED at line 455: assert check_authorization(_request(), supplied, frozenset(), NOW) == (
LEG pattern admits 40-hex / pattern-disjoint test: RED at line 494: assert re.fullmatch(AUTHORIZATION_ID_PATTERN, value) is None, value
LEG scope tolerates an extra field / degenerate[scope]: RED at line 512: assert wrong == {}, path
LEG scope schema opened / schema-closed test: RED at line 308: assert SCOPE_SCHEMA["additionalProperties"] is False
LEG record_kind const drifts / schema-closed test: RED at line 314: assert AUTHORIZATION_RECORD_KIND == "RUN_SERVICE_AUTHORIZATION"
LEG chain binds predicates eagerly / load-bearing[each of the 6 codes]: RED at line 637: assert follow_on != code, (follow_on, code)
LEG _leg_problems reports clean / exactly-one-leg test: RED at line 648: assert duplicated["duplicated"] == [(LEGS[0][0], LEGS[0][1])], duplicated
LEG stage 3 runs first / stage-order test: RED at line 659: assert evaluate_request(all_three, None, frozenset(), NOW) == SVC_COMMIT_SHA_INVALID
LEG window always closed / fully-valid test: RED at line 686: assert evaluate_request(VALID_REQUEST, VALID_AUTHORIZATION, frozenset(), NOW) is None
LEG code renamed to an outcome token / codes test: RED at line 700: assert getattr(request_module, code) == code, code
LEG a refusal predicate opens a file / no-file test: RED at line 746: raise AssertionError("a refusal path opened a file")
LEG clock helper reports nothing / no-clock test: RED at line 797: assert clock_reads(planted) == ["clock_plant.py:3: call now"]
RESTORED: 31 calls, all GREEN: True
sha256 unchanged: True
stray file in repo: False
```

All 19 tests have at least one RED leg. The tests also carry their own negative controls, and each one fires:
- `_leg_problems` reports `LEGS + (LEGS[0],)` as duplicated and `LEGS[1:]` as unlegged.
- `clock_reads` reports a planted `datetime.now()` module and a planted `import time` module.
- `HAND_STRICTER_THAN_SCHEMA` is non-empty, and both members disagree in the hand-stricter direction, `(False, True)`.

## Threat register coverage

| Threat | Enforcing check |
|--------|-----------------|
| T-41-03 | `test_ems_authority_supplied_as_the_authorization_is_refused`, `test_authorization_id_pattern_is_disjoint_from_every_ems_pin_value`, `test_the_authorization_schema_is_closed_and_every_string_is_constrained` |
| T-41-30 | `test_five_defects_give_five_distinct_codes`, `test_all_refusal_codes_are_pairwise_distinct_and_equal_their_names` |
| T-41-04 | `test_window_boundaries_start_inclusive_end_exclusive`, `test_a_missing_or_unparseable_window_is_malformed_never_valid`, `test_an_unparseable_now_is_refused_first_and_is_not_a_defect_code` |
| T-41-31 | `test_an_authorization_for_another_id_is_refused_absent` and the scope leg of the five-defects test |
| T-41-05 | `test_an_id_in_the_consumed_set_is_refused`, `test_a_ledger_that_is_not_a_frozenset_is_a_type_error` |
| T-41-25 | `test_the_module_reads_no_clock`; the Task 1 grep printed `0` |
| T-41-02 | `test_hand_checks_agree_with_the_authorization_schema`, `test_each_authorization_field_degenerate_value_is_refused` |
| T-41-11 | `test_each_authorization_check_is_load_bearing`, `test_every_authorization_code_has_exactly_one_load_bearing_leg` |
| T-41-24 | `test_stages_run_in_the_ruled_order` |
| T-41-06 | `test_no_refusal_path_of_any_stage_creates_a_file` |
| T-41-32 | module numstat `164 0`; the closure pin stayed green in every run |
| T-41-33 | the schema one-liner printed `False`; the `FIXTURE-NOT-A-GRANT-` grep printed `0`; the phase gate ran `test_aa4_one_run_authorization_artifact.py` and every `test_demo0_*.py` with no unexpected failure |
| T-41-09 | the pins file in every verify; the D41-15 leg printed nothing |
| T-41-14 | the name-status audit lists exactly the five paths |
| T-41-15 | `test_aa4_launcher_purity.py` in the phase gate; the venv interpreter was used throughout |
| T-41-16 | the partition test before and after the commit; `test_demo3_debt_suite_measurement.py` in the phase gate |
| T-41-34 | the phase gate ended with a final summary line, and the script printed `UNEXPECTED []` and `ERRORS []` |
| T-41-17, T-41-SC | accepted; the credential sweep passed in the phase gate; `EXIT=0` |

## Deviations from Plan

1. **One schema line exceeds 100 columns.** The `scope.target_repository` `pattern` line is 109 columns. It is the request schema's verbatim pattern, serialized in canonical JSON at a deeper indent, and it is a single token that cannot be split. 41-03 recorded the same thing as its deviation 3, at 105 columns. The line-length gate covers tracked `.py` files only and passed. Every `.py` line is 100 columns or fewer.
2. **Schema prose split.** The plan asked for a `description` covering three points: the record is the permission to run, EMS authority is never accepted, and status and consumed are derived. To keep lines at 100 columns or fewer, the third point is in `$comment`. The first two stay in `description`.
3. **Module docstring.** Only an appended paragraph was added. The existing bullet "stage 3, run authorization, is added by plan 41-04." was left as written, because changing it would remove a line, and the plan requires 0 removed lines.
4. **SUMMARY commit.** The plan's output section says the orchestrator commits this SUMMARY. The dispatch prompt told the executor to commit it, so it is committed by explicit path, as in 41-01..41-03.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: schemas/run_service_authorization.schema.json, tests/test_run_service_authorization.py, src/hayes_verify/run_service_request.py (stage 3 present)
- FOUND: commit 8c093f6f78
- STATE.md, ROADMAP.md and REQUIREMENTS.md are untouched. No state, roadmap, requirements or phase helper was called.
