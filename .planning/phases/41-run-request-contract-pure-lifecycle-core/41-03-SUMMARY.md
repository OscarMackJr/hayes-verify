---
phase: 41-run-request-contract-pure-lifecycle-core
plan: 03
subsystem: run-service request contract
tags: [request-contract, SVC-01, SVC-03, SVC-05, D41-01, D41-02, D41-03, D41-04, D41-06, D41-13, D41-14, P41-01, shard-6]
requires: [41-02]
provides:
  - "schemas/run_service_request.schema.json: closed Draft 2020-12 request schema (D41-14)"
  - "src/hayes_verify/run_service_request.py: stage-1 (12 codes) and stage-2 (3 codes) call-time chains, injected constants, identity digest, SVC- run id, is_utc_instant"
  - "tests/test_run_service_request_gates.py: exact-closure pin, no first-party import, planted impure modules, network sweep membership"
  - "tests/test_run_service_request.py: SVC-01/SVC-03 matrix, schema agreement, 15 load-bearing legs, identity"
affects: [tests/test_demo1a_profile_boundaries.py, tests/suite_shards.json, tests/suite_estimates.json]
tech-stack:
  added: []
  patterns:
    - "(CODE, predicate_name) chains looked up in globals() at call time; every predicate total"
    - "exact closure set via import_closure (not assert_pure) for a module wider than {__future__, typing}"
key-files:
  created:
    - schemas/run_service_request.schema.json
    - src/hayes_verify/run_service_request.py
    - tests/test_run_service_request_gates.py
    - tests/test_run_service_request.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "identity_of raises ValueError on a stage-1-invalid request, the same as request_digest, so no unvalidated request has an identity"
  - "is_utc_instant parses with the format %Y-%m-%dT%H:%M:%S%z (ruff DTZ007). The regex has already admitted only the literal Z form, so what is accepted is unchanged"
  - "stage-2 predicates return False on malformed input, so a malformed request gets a stage-2 refusal, never None"
requirements: [SVC-01, SVC-03, SVC-05]
metrics:
  completed: 2026-10-18
  tasks: 2
  files: 7
requirements-completed: [SVC-01, SVC-03, SVC-05]
---

# Phase 41 Plan 03: Run-service request contract Summary

This plan adds the closed run-service request schema and the pure request module. The module checks
the request in two first-match chains: stage 1 is the request shape (12 `SVC_*` codes), stage 2 is
the profile, the control set and the EMS pin (3 `SVC_*_MISMATCH` codes). It also computes the
canonical identity digest and a `SVC-` run id that carries the full 64-hex digest. An exact-closure
purity gate and network-sweep membership guard the module. The tripwire moves from 53 to 54. Sixteen
SVC-01/SVC-03 tests cover the module, and their disarm legs run in memory only.

## Baseline

- N0 (`git status --porcelain | wc -l`, first step): **268**
- After commit A: 268. After commit B: 268. After run (b): 268.
- Rule 9 after each commit: `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?`
  printed `EXIT=0`, and the conftest/`__init__` count printed `0`.

## Commits

- `02a22c5732` feat(41-03): run-service request contract stages 1-2 and identity with exact-closure gate; tripwire 53->54 (D41-13, P41-01)
  - name-status: `A schemas/run_service_request.schema.json`, `A src/hayes_verify/run_service_request.py`,
    `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `M tests/test_demo1a_profile_boundaries.py`,
    `A tests/test_run_service_request_gates.py`
  - numstat: `85 0` schema, `290 0` module, `5 0` estimates, `1 0` shards, `2 1` tripwire file, `115 0` gates file
  - `grep -c "assert len(outside) == 54"` printed `1`; `grep -c "assert len(outside - new_since_phase_23) == 35"` printed `1`
- `8b7d4eefc6` test(41-03): SVC-01/SVC-03 degenerate matrix, schema agreement, load-bearing legs and identity on shard-6
  - name-status: `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_request.py`
  - numstat: `5 0` estimates, `1 0` shards, `788 0` test file
- `git ls-files --eol`: `i/lf w/lf` for all four new files.

## Acceptance checks

- Schema one-liner: `[] [] [] [] True`.
- Module one-liner: `12 3 21 True`. The module resolved to `C:\temp\standars\hayes-verify\src\hayes_verify\run_service_request.py`.
- Forbidden-pattern grep: see deviation 2. `grep -cF '\d'` printed `0`, and the other alternatives
  (`re\.compile`, `^import (os|io|pathlib|jsonschema)`, `^from hayes_verify`, `^from \.`) printed `0`. The imports are
  exactly `__future__.annotations`, `hashlib`, `json`, `re`, `datetime.datetime` and `typing.Final`.
- `ruff check` on `run_service_request.py`, `test_run_service_request_gates.py`, `test_demo1a_profile_boundaries.py` and
  `test_run_service_request.py`: `All checks passed!`.
- `grep -c "^def test_" tests/test_run_service_request.py` printed `16`, and `grep -c "with .* as monkeypatch"` printed `0`.

## Test runs (summary lines verbatim)

| Run | Scope | Summary line |
|-----|-------|--------------|
| Single-file, estimate | `tests/test_run_service_request_gates.py` | `5 passed in 0.37s` |
| Task 1 verify, before commit A | request gates, run_service gates, pins, lifecycle, profile boundaries, partition, six-tools | `90 passed in 22.31s` |
| Task 1 verify, after commit A | same | `90 passed in 20.91s` |
| Single-file, estimate | `tests/test_run_service_request.py` | `38 passed in 0.42s` |
| Task 2 verify, before commit B | request, request gates, run_service gates, pins, partition, six-tools | `99 passed in 16.75s` |
| Post-commit (a) | all five `tests/test_run_service_*.py`, profile boundaries, partition, six-tools, manifest untracked pin, line-length gate, duplicate-contracts-schema node, reserved-prefix node | `139 passed in 29.59s` |
| Post-commit (b) | every `tests/test_demo0_*.py`, demo3 seam isolation, demo3 debt seam/schema, demo2 layer confinement, consumption-record sweep node, credential sweep node, `-rA` | `4 failed, 1153 passed in 4577.28s (1:16:17)` |

Estimate entries added:
- `{"path": "tests/test_run_service_request.py", "seconds": 0.42, "summary_line": "38 passed in 0.42s"}`
- `{"path": "tests/test_run_service_request_gates.py", "seconds": 0.37, "summary_line": "5 passed in 0.37s"}`

The first single-file gates run printed `5 passed in 0.60s`. A DTZ007 lint fix to the module followed it, and the
re-run after that fix (`0.37s`) is the one recorded.

### Run (b) failed ids and membership check

A scratch script, written with the Write tool and run with the venv interpreter, checked each failed id against
`EXPECTED_FAILED_IDS` from `scripts/suite_shard_tools.py` (13 ids):

```
errors: []
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected IN_EXPECTED
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value IN_EXPECTED
FAILED tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected IN_EXPECTED
FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist IN_EXPECTED
all failed expected: True
```

The failure messages are the known ones:
- Both `test_demo0_summary` ids fail with `AssertionError: assert ['ems_branch'...IES_MODIFIED'] == []`, the live-EMS-HEAD provenance drift.
- Both `test_demo0_terminal_determinism` ids fail with `subprocess.TimeoutExpired ... timed out after 180 seconds`.

No failure falls outside `EXPECTED_FAILED_IDS`. The new module did not disturb DEMO-0 discovery.

## Disarm-leg (RED) evidence

All legs ran in memory. A scratchpad script rebound attributes on the module objects (`hayes_verify.run_service_request`
and the two test modules) with `pytest.MonkeyPatch`, called each test function, and then undid the rebinding. The
sha256 of the module, the schema and both test files was the same before and after (`sha256 unchanged: True`), and
the "opens a file" leg wrote no stray file (`stray file written: False`).

```
LEG target predicate always True / degenerate[target_repository]: RED at line 362: assert wrong == {}, (path, code)
LEG target predicate always True / agreement: RED at line 395: assert unexplained == set(), disagreements
LEG re.search with ^$ instead of fullmatch / degenerate[commit_sha]: RED at line 362
LEG re.search with ^$ instead of fullmatch / agreement: RED at line 395
LEG control ids accept a tuple / degenerate[control_ids]: RED at line 362
LEG control ids accept a tuple / agreement: RED at line 395
LEG empty pin object accepted / degenerate[ems_authority_pin]: RED at line 362
LEG pin unknown field accepted / unknown-field test: RED at line 369: assert check_request(case) == code, label
LEG root unknown field accepted / unknown-field test: RED at line 369
LEG control set tolerates duplicates / mismatches test: RED at line 666: assert check_profile_and_control_set(case) == code, label
LEG approved ids drift (20) / mismatches test: RED at line 666
LEG ems pin match always True / reachability: RED at line 594: assert reached == [code for ... in LEGS]
LEG stage-2 checks run inside stage 1 / ruled order: RED at line 603: assert check_request(both) == SVC_COMMIT_SHA_INVALID
LEG chain binds predicates at definition, not call time / load-bearing[SVC_EMS_PIN_MISMATCH]: RED at line 575: assert follow_on != code
LEG code constant renamed to an outcome token / codes test: RED at line 638: assert getattr(request_module, code) == code, code
LEG a refusal predicate opens a file / no-file test: RED at line 690: raise AssertionError("a refusal path opened a file")
LEG canonical text without sort_keys / serialize_record agreement: RED at line 716: assert request_digest(...) == expected
LEG identity carries a volatile field / serialize_record agreement: RED at line 716
LEG identity drops run_authorization_id / identity members: RED at line 751: assert all(digest != baseline ...)
LEG identity keeps control ids unsorted / identity members: RED at line 761: assert request_digest(reordered) == baseline
LEG run id truncated / run id: RED at line 768: assert run_id == "SVC-" + digest
LEG instant accepts +00:00 / is_utc_instant: RED at line 788: assert is_utc_instant(value) is False, repr(value)
LEG instant skips calendar check / is_utc_instant: RED at line 788
LEG _leg_problems reports clean / exactly-one-leg: RED at line 585: assert duplicated["duplicated"] == [...]
LEG injected blob drifts / injected constants: RED at line 655: assert CONFIRMED_AUTHORITY_BLOB == BOUND_AUTHORITY_BLOB
LEG injected digest drifts / injected constants: RED at line 648: assert APPROVED_PROFILE_DIGEST == document_sha256(profile)
LEG pin schema opened / schema closed: RED at line 334: assert open_object_problems(SCHEMA) == []
LEG FIELD_CODES misses a schema property / degenerate: RED at line 351: assert set(FIELD_CODES) == set(SCHEMA["properties"])
LEG HAND_STRICTER_THAN_SCHEMA non-empty / agreement: RED at line 374
LEG closure_problems reports nothing / planted impure modules: RED at line 105
LEG REQUEST_TOPS widened by os / exact closure: RED at line 74: assert tops == REQUEST_TOPS
LEG network sweep reports nothing / swept set: RED at line 115: assert any("socket" in problem ...)
LEG swept set lacks the request module / swept set: RED at line 111: assert stems >= {...}
LEG request module imports first-party / first-party: RED at line 90: assert offenders == []
LEG import_closure copied locally / helpers imported: RED at line 68
RESTORED: all 16 request tests (every parametrisation) and all 5 gates tests GREEN; sha256 unchanged: True
```

Every RED is an AssertionError raised by the named test's own assertion. None comes from an ImportError or a missing
module. The tests also carry their own controls, and these pass because each control fires:
- `closure_problems` reports the four plants (`os`, `jsonschema`, `open(...)`, `re.compile(...)`), each built on the
  module's own import lines, with the exact expected message.
- `network_reach_problems` reports a plant that adds a fragment-built `socket` import.
- `_leg_problems` reports `LEGS + (LEGS[0],)` as duplicated and `LEGS[1:]` as unlegged.

## Threat register coverage

| Threat | Enforcing check |
|--------|-----------------|
| T-41-01 | `test_each_field_degenerate_value_is_refused_with_its_own_code` (9 parametrisations), with the coverage asserts |
| T-41-28 | `test_an_unknown_field_is_refused_by_the_closed_schema`, `test_the_request_schema_is_closed_and_every_string_is_constrained` |
| T-41-02 | `test_hand_checks_agree_with_the_request_schema` (`HAND_STRICTER_THAN_SCHEMA` empty) |
| T-41-22 | `test_profile_and_control_set_mismatches_have_their_own_codes` |
| T-41-23 | `test_injected_constants_equal_their_sources` |
| T-41-06 | the exact-closure gate and `test_no_refusal_path_creates_a_file` |
| T-41-29 | the first-party import test and the planted-module test |
| T-41-10 | `test_the_request_module_is_in_the_swept_set` |
| T-41-11 | the load-bearing and exactly-one-leg tests |
| T-41-24 | the stage-order test |
| T-41-21 | the three identity and run-id tests |
| T-41-13 | `test_service_modules_spell_no_discovery_token_and_no_outcome_token` (in every verify) and the codes test, plus run (b) |
| T-41-20 | numstat `2 1` and the passing tripwire test |
| T-41-09 | the pins file in every verify |
| T-41-14 | the name-status audits |
| T-41-16 | the partition test and the manifest untracked pin in run (a) |
| T-41-SC | `EXIT=0` |

## Deviations from Plan

1. **[Rule 1 - Lint] DTZ007 on `datetime.strptime`.** Ruff flagged `datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")`
   as a naive datetime. The call now uses `"%Y-%m-%dT%H:%M:%S%z"` inline. `UTC_INSTANT_PATTERN` has already admitted
   only the literal `Z` form, and `%z` parses `Z` as UTC, so accepted values are unchanged: `2026-02-30` is still
   refused and `+00:00` is still refused by the regex. The planned `UTC_INSTANT_FORMAT` constant was dropped. No
   suppression comment was added. Commit `02a22c5732`.
2. **The acceptance grep with `\\\\d` cannot print 0 with this environment's grep.** GNU grep 3.0 here treats the
   ERE `\\d` as matching a bare `d`: `echo abd | grep -cE '\\d'` printed `1`, so the plan's grep printed `110` (every
   line holding a `d`). The intent was checked as two greps instead: `grep -cF '\d'` gives `0`, and the remaining
   alternatives give `0`.
3. **One schema line exceeds 100 columns.** The `target_repository` `pattern` line is 105 columns. It is the
   plan's verbatim pattern serialized in canonical JSON, a single token that cannot be split. The line-length gate
   covers tracked `.py` files only. Every other schema line is 100 columns or fewer, and the descriptions were kept
   short, with the D41-03 rename note split between `description` and `$comment`.
4. **`identity_of` validates.** It raises `ValueError` when `check_request` refuses, as `request_digest` does. This
   is a fail-closed strengthening; the plan's tests use valid requests.
5. **SUMMARY commit.** The plan's output section says the orchestrator commits this SUMMARY, but the dispatch prompt
   told the executor to commit it. It is committed by explicit path, as in 41-01 and 41-02.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: schemas/run_service_request.schema.json, src/hayes_verify/run_service_request.py,
  tests/test_run_service_request_gates.py, tests/test_run_service_request.py
- FOUND: commits 02a22c5732, 8b7d4eefc6
- STATE.md, ROADMAP.md and REQUIREMENTS.md are untouched. No state, roadmap, requirements or phase helper was called.
