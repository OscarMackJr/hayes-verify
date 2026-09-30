---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
plan: 03
subsystem: demo1b one-run preflight
tags: [ONERUN-01, D31-05, D31-04, Q6, SC1, IN-05]
requires: [31-02 build_run_inputs / assess, _preflight_corpus, _corpus_without, redirected_run_paths]
provides:
  - tests/test_demo1b_run.py::test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization (the named D31-05 preflight)
  - four guard tests and seven absent-path cases (43 collected in the file)
  - the 31-03 ledger section, with the verbatim -k preflight -v output the go/no-go packet quotes
affects: [31-04 (the packet quotes the preflight and the absent-path table), 31-06]
tech-stack:
  added: []
  patterns: [in-memory corpus rebuild, leaf-diff against the frozen corpus, pure AST unconditional check with planted positive controls]
key-files:
  created: []
  modified:
    - tests/test_demo1b_run.py
    - .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-RED-OBSERVATIONS.md
decisions:
  - "demo1b_contracts is imported as `contracts` on its own line: ruff's isort would otherwise merge it into the existing `demo1b_run` import line, removing a line and breaking the append-only acceptance"
  - "The unconditional checker also flags comprehension filters and `match`, stricter than the plan's list; the named preflight test contains neither"
metrics:
  duration: "about 12 min (17:46Z to 17:58Z), including two backgrounded runs"
  completed: 2026-09-30
  tasks: 1
  files: 2
---

# Phase 31 Plan 03: The network-free preflight Summary

The named preflight,
`tests/test_demo1b_run.py::test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization`,
drives `demo1b_run.build_run_inputs` and then `demo1b_run.assess`, the same route `main` takes. It
runs over recorded responses rebuilt in memory around repository id 1147623580, carrying all four
Q6 paths. It runs under `-p tests.aa4_suite_netblock`, with the credential variable deleted and the
record and marker redirected under `tmp_path`. The result is exit 0, a valid written package, 21
UNSUPPORTED, `NO_CONTROL_RESOLVED`, 13 GETs, EV-0001..EV-0004 plus EV-1001 and EV-1002, and no
consumption record.

Four guards back it:
- it matches the Phase 28 prediction, control by control and in the run block;
- the corpus it uses differs from the frozen 999999999 corpus only by the id leaf and the two added
  blobs, which are verified against the demo1a fixture and their git blob ids;
- the same route over the frozen corpus refuses with exit 6 and `TARGET_REPOSITORY_SUBSTITUTED`;
- an AST check, with planted positive controls, proves the preflight cannot be skipped or made
  conditional.

Seven more cases pin what the single run does when RiskMVP lacks a ruled file: it completes and
consumes exactly as a four-path run would.

**The preflight's evidence is synthetic.** It proves that the pipeline composes over the ruled target
tuple. It does not predict what the live API will return (T-31-27, accepted).

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 | `faaa5ca633` test(31-03): add the network-free preflight and the absent-evidence-path tests | tests/test_demo1b_run.py, 31-RED-OBSERVATIONS.md |

There is no `feat` commit, because the plan edits no source file. The tests exercise code 31-02
already landed, so they were green on the first run. RED evidence is the eight per-check disarms
below, not a failing-first run.

## Pre-registered against measured

| Figure | Pre-registered | Measured |
|--------|----------------|----------|
| `-k preflight` collected / passed | 12 | `12/43 tests collected (31 deselected)`; `12 passed, 31 deselected in 36.51s` |
| `tests/test_demo1b_run.py` collected / passed | 43 | `43 passed in 66.95s (0:01:06)` (backgrounded) |
| Test names and parametrize ids | the seven names; `readme`, `security`, `codeowners`, `ci-workflow`, `none-of-four`; `before-any-request`, `at-first-request` | identical (see the -v output below) |
| Prediction sha256 | `33228caa...bfa293704` | same (asserted in-test) |
| Frozen corpus sha256 | `378770e7...dfdc9` | `378770e7e4a9cd7ccc002e9d52c97b57f183c2428f346554a17e33cb1a5dfdc9` |
| `git diff --quiet 642820d67d... -- tests/demo1b_recorded_github.py tests/fixtures/demo1b/transport tests/fixtures/demo1a` | `EXIT=0` | `EXIT=0` |
| P31-H9 commands | EXIT=0 x3; at most the two permitted test files | EXIT=0 x3; `tests/test_demo1a_profile_boundaries.py`, `tests/test_demo1b_phase30_governance.py` |
| `git diff HEAD~1 HEAD -- tests/test_demo1b_run.py \| grep -c "^-[^-]"` | 0 | 0 |
| `git show --name-status --format= HEAD` | the two task files | the two task files |
| Porcelain after commit | 265 | 265 |
| `git status --porcelain --untracked-files=all -- evidence \| wc -l` | 0 | 0 |
| Governance helper pin for `tests/test_demo1b_run.py` | unchanged (no new sibling helper) | unchanged; `tests/test_demo1b_phase30_governance.py` not touched |
| `ruff check tests/test_demo1b_run.py` | clean | `All checks passed!` |

### The absent-path table, as measured

I reproduced every row of the plan's § Absent evidence paths table with a scratch script before
writing the tests. The parametrized test then asserts each row.

| Case | exit | written | GET count | evidence records | stage_refusal / acquisition_primary_reason | counts / status |
|---|---|---|---|---|---|---|
| all four present | 0 | yes | 13 | EV-0001..EV-0004, EV-1001, EV-1002 | None / None | 21 UNSUPPORTED / NO_CONTROL_RESOLVED |
| README.md absent (`readme`) | 0 | yes | 12 | EV-0001..EV-0003, EV-1001, EV-1002 | None / None | 21 UNSUPPORTED / NO_CONTROL_RESOLVED |
| SECURITY.md absent (`security`) | 0 | yes | 12 | EV-0001..EV-0003, EV-1001, EV-1002 | None / None | 21 UNSUPPORTED / NO_CONTROL_RESOLVED |
| CODEOWNERS absent (`codeowners`) | 0 | yes | 12 | EV-0001..EV-0003, EV-1001, EV-1002 | None / None | 21 UNSUPPORTED / NO_CONTROL_RESOLVED |
| .github/workflows/ci.yml absent (`ci-workflow`) | 0 | yes | 11 | EV-0001..EV-0003, EV-1001 | None / None | 21 UNSUPPORTED / NO_CONTROL_RESOLVED |
| none of the four (`none-of-four`) | 0 | yes | 8 | EV-1001 | None / None | 21 UNSUPPORTED / NO_CONTROL_RESOLVED |
| frozen 999999999 corpus (substitution guard) | 6 | (package result `written` True; no consumption record) | 1 | none | TARGET_REPOSITORY_SUBSTITUTED / None | all zero / NO_CONTROL_RESOLVED |

All six pre-registered rows match exactly. The last row is an extra measurement, not a
pre-registered row.

**Codeowners measurement, for the packet.** The written `package.json` contains no `CODEOWNERS`
string. The three retained tree-listing responses (`RESP-0003.body`, `RESP-0005.body`,
`RESP-0011.body`) each list exactly
`['.github', '.github/workflows', '.github/workflows/ci.yml', 'README.md', 'SECURITY.md']`, which is
the listing without CODEOWNERS, and no retained file contains the string `CODEOWNERS`.

So an absence is recorded nowhere by name. It can be reconstructed only by comparing a retained
listing against `demo1b_run.REPOSITORY_ACQUISITION_PATHS`. This is IN-05 / T-31-60, which is
accepted, and the packet must say it in plain words (31-04 Task 2).

## GREEN output (verbatim)

The plan's command,
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_run.py -k preflight -v`:

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collected 43 items / 31 deselected / 12 selected

tests\test_demo1b_run.py ............                                    [100%]

===================== 12 passed, 31 deselected in 36.51s ======================
```

`-q` and `-v` cancel, so the plan's exact command prints no PASSED lines. The same command without
`-q` does print them:

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0 -- C:\temp\standars\hayes-verify\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collecting ... collected 43 items / 31 deselected / 12 selected

tests/test_demo1b_run.py::test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization PASSED [  8%]
tests/test_demo1b_run.py::test_the_preflight_matches_the_pre_registered_prediction PASSED [ 16%]
tests/test_demo1b_run.py::test_the_preflight_corpus_differs_from_the_frozen_corpus_only_by_the_id_and_the_two_added_paths PASSED [ 25%]
tests/test_demo1b_run.py::test_the_preflight_refuses_a_substituted_repository_id PASSED [ 33%]
tests/test_demo1b_run.py::test_the_preflight_is_unconditional PASSED     [ 41%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[readme] PASSED [ 50%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[security] PASSED [ 58%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[codeowners] PASSED [ 66%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[ci-workflow] PASSED [ 75%]
tests/test_demo1b_run.py::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[none-of-four] PASSED [ 83%]
tests/test_demo1b_run.py::test_the_preflight_absent_path_makes_no_consumption_difference[before-any-request] PASSED [ 91%]
tests/test_demo1b_run.py::test_the_preflight_absent_path_makes_no_consumption_difference[at-first-request] PASSED [100%]

===================== 12 passed, 31 deselected in 36.46s ======================
```

Other summary lines:
- `tests/test_demo1b_run.py` alone, backgrounded: `43 passed in 66.95s (0:01:06)`.
- With `tests/test_demo1b_phase30_governance.py`, `tests/test_lint_line_length_regression.py` and
  `tests/test_demo1b_consumption_record.py`, backgrounded: `75 passed in 75.32s (0:01:15)`.

## RED evidence

The ledger section `## 31-03 Task 1 -- the preflight` in `31-RED-OBSERVATIONS.md` holds eight
per-check REDs. Each was disarmed by one anchored swap in `tests/test_demo1b_run.py`, the named test
failed on a specific assertion, the swap was reversed by hand, and `cmp` against the GREEN scratch
copy printed nothing.

| # | Check | Disarm | Failure |
|---|---|---|---|
| 1 | no-record assertion | the test writes the redirected record first | `assert not True` (`exists()`), 1 failed |
| 2 | id rebuild | id left at 999999999 | `assert 6 == 0` (exit 6, not an error), 1 failed |
| 3 | the two added paths | CODEOWNERS not added | `assert 12 == 13` on the GET count, 1 failed |
| 4 | prediction comparison | EMS-CTRL-009 expected PASS in memory | `assert 'UNSUPPORTED' == 'PASS'`, 1 failed |
| 5 | diff check | a third leaf changed | `Left contains one more item: ('responses', 0, 'status')`, 1 failed |
| 6 | unconditional check | `@pytest.mark.skipif(False, ...)` on the preflight | `'skip form: .skipif at line 958'`, 1 failed |
| 7 | absent-path expectations | `ci-workflow` expected GET count 12 | `assert 11 == 12`, 1 failed |
| 8 | record-bytes comparison | expected record built with the other started point | `At index 808 diff: b'B' != b'A'` and the converse, 2 failed |

None of the eight is an ImportError, NameError or collection error.

For RED 3, pytest stops at the first failed assertion. The record-id assertion that follows it would
also fail: the measured codeowners row carries five ids, not six. I disclose this rather than
double-disarm.

## Deviations from Plan

1. **The contracts import is aliased.** The file imports `demo1b_contracts` as `contracts`. A plain
   `from hayes_verify import demo1b_contracts` makes ruff's I001 demand that it merge with the
   `demo1b_run` import line. That merge removes a line, which the append-only acceptance
   (`grep -c "^-[^-]"` = 0) forbids, and `ruff --fix` is banned. The alias keeps the import on its
   own line, clean under ruff. The call is `contracts.live_assessment_package_problems`, the same
   function the plan names.
2. **Plan inconsistency, disclosed and not acted on: `-q -v`.** The GREEN command combines `-q` and
   `-v`, which cancel, so it prints no PASSED lines. The plan also asks for "every PASSED line". I
   recorded the exact command's output verbatim, and additionally the same command without `-q`,
   which prints every PASSED line.
3. **The unconditional checker is stricter than the plan.** It also reports comprehension filters,
   `match`, imported skip names and a named test defined other than once, and each form has a
   planted control. Nothing in the file trips any of them, so the plan's forms are all still
   covered.
4. **Additional assertions, with no count change.** The named test also asserts
   `not record_path.is_symlink()`. The for-each-path check requires exactly one record per path
   among the repository (`EV-0…`) records: `ci.yml` is also the source of platform record EV-1002,
   so "one repository record" was read as exactly one among EV-0 records. Each absent-path case also
   validates its package schema.

There were no stop conditions: no existing assertion changed, no governance trip, and every name, id
and count matches the pre-registration.

## Known Stubs

None added. `STARTED_POINT = None` (31-02) is still intentional until 31-06.

## Threat Flags

None. The plan adds only tests: no network endpoint, file write outside `tmp_path`, source change or
schema change. Every `main` call is under `redirected_run_paths` with the synthetic token. The only
real-path interaction is the autouse snapshot fixture's read of the real record and marker paths.

## Self-Check: PASSED

- FOUND: `tests/test_demo1b_run.py` (43 collected) and `31-RED-OBSERVATIONS.md` (the 31-03
  section appended; the prior bytes are an identical prefix, checked with `cmp -n`).
- FOUND commit: `faaa5ca633`.
- The real `.planning/v4.1-DEMO1B-CONSUMPTION.json` and `.planning/v4.1-MILESTONE-AUDIT.md` do not
  exist, and nothing is under `evidence/`.
- No agent ran the command, read or set a real credential, or opened a network connection. The
  scratch scripts (`measure_absent.py`, `measure_codeowners.py`, `disarm.py`) live in the session
  scratchpad only.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not edited, and no gsd-sdk tracking helper was
  called.
