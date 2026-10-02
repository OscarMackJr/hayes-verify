# Phase 31 RED/GREEN observations ledger (P31-H14, P31-H17)

## 31-01 Task 1 -- consumption record and governance

Executor: gsd-executor for plan 31-01, 2026-09-30, base HEAD `2e75b9b0ac`. Every command used
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`. Each check below was disarmed
by an exact, single-occurrence string swap in the named file (a scratch copy of the file saved
first), the named test run, the swap reversed by hand, and the restore proven with
`cmp <scratch copy> <file>` printing nothing. No entry below is an `ImportError`, `NameError` or
collection error.

### Ledger opener (not a per-check RED)

Tests written before the module existed:
`tests/test_demo1b_consumption_record.py` ->
`E   ImportError: cannot import name 'demo1b_run' from 'hayes_verify' (C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py)`
/ `1 error in 0.43s`. Module absence opens the ledger only; it proves no single check.

### Per-check RED

1. **Marker branch** (`src/hayes_verify/demo1b_run.py`, `require_authorization_unconsumed`).
   Disarm: `if close_marker_path.exists() or close_marker_path.is_symlink():` -> `if False:`.
   Test `::test_a_start_after_v41_closes_is_refused`:
   `E       Failed: DID NOT RAISE <class 'hayes_verify.demo1b_run.ConsumptionRefusedError'>`
   / `1 failed in 0.20s`. Restored; `cmp` silent.

2. **Record-exists branch** (same function). Disarm: `if record_path.exists() or
   record_path.is_symlink():` -> `if False:`. Test
   `::test_a_second_start_is_refused_when_the_record_exists`:
   `E       AssertionError: assert FileExistsError(17, 'Cannot create a file when that file already exists') is None`
   / `1 failed in 0.17s`. Restored; `cmp` silent. (The test asserts the refusal's `__cause__ is
   None`, so a refusal that only the publish-time `os.link` backstop produced is distinguished
   from the start check's own refusal; see SUMMARY § Deviations.)

3. **`FileExistsError` branch** (`write_consumption_record`). Disarm: the `except
   FileExistsError` clause removed, so the error falls to the `OSError` clause. Test
   `::test_a_record_appearing_before_publish_is_refused_never_overwritten`:
   `E       AssertionError: assert 'CONSUMPTION_..._WRITE_FAILED' == 'CONSUMPTION_...LREADY_EXISTS'`
   / `1 failed in 0.18s`. Restored; `cmp` silent. (A first attempt's automated restore anchor was
   not unique and refused to apply; the file was hand-restored with the Edit tool and `cmp`
   against the scratch copy was silent before the check was re-run with a unique anchor.)

4. **`OSError` branch** (`write_consumption_record`, publish). Disarm: the `except OSError` clause
   after `os.link` removed. Test `::test_a_record_write_failure_leaves_no_record_and_no_temporary_file`:
   `E       PermissionError: planted` / `1 failed in 0.17s` -- the planted `os.link` error escapes
   unmapped instead of becoming `CONSUMPTION_RECORD_WRITE_FAILED`. Restored; `cmp` silent.

5. **Temporary-file unlink** (`finally: _remove_temporary(tmp_name)` -> `finally: pass`). Test
   `::test_the_record_is_published_exclusively_as_canonical_lf_json`:
   `E       AssertionError: assert [WindowsPath(...pitwx9i.tmp')] == []`
   / `E         Left contains one more item: WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_the_record_is_published_e0/.consumption-zpitwx9i.tmp')`
   / `1 failed in 0.18s`. Restored; `cmp` silent.

6. **`consuming_fetch` write-before-delegate order.** Disarm: `result = fetch(url)` inserted
   before the first-call record write and `return fetch(url)` -> `return result`. Test
   `::test_consuming_fetch_writes_the_record_immediately_before_the_first_request`:
   `E       assert None is not None` / `1 failed in 0.18s`. Restored; `cmp` silent.

7. **`consuming_fetch` no-delegate-on-failure.** Disarm: the first-call record write wrapped in
   `try: ... except ConsumptionRefusedError: pass`. Test
   `::test_consuming_fetch_never_requests_when_the_record_cannot_be_written`:
   `E           Failed: DID NOT RAISE <class 'hayes_verify.demo1b_run.ConsumptionRefusedError'>`
   / `1 failed in 0.16s`. Restored; `cmp` silent.

8. **SEC-23-01 44 bump** (`tests/test_demo1a_profile_boundaries.py`). Disarm:
   `assert len(outside) == 44` -> `== 43`. Test `::test_the_module_scope_figures_are_the_measured_set`:
   `E       AssertionError: assert 44 == 43` / `1 failed in 0.28s`. Restored; `cmp` silent.

9. **Environment carve-out equality** (`tests/test_demo1b_phase30_governance.py`). Disarm: the
   sanctioned tuple for `src/hayes_verify/demo1b_run.py` emptied to `()`. Tests
   `::test_no_demo1b_module_reads_the_environment_logs_or_prints` and
   `::test_the_environment_carve_out_admits_only_its_exact_problems`:
   `E         {'src/hayes_verify/demo1b_run.py': ("disallowed import: 'os'",)} != {'src/hayes_verify/demo1b_run.py': ()}`
   (both tests) / `2 failed in 0.22s`. Restored; `cmp` silent.

10. **Carve-out plant (i), `import logging`.** Disarm: the planted `"import logging\n"` suffix
    replaced by `""`. Test `::test_the_environment_carve_out_admits_only_its_exact_problems`
    fails at `tests\test_demo1b_phase30_governance.py:733` (the `with_logging` assertion):
    `E       assert {'src/hayes_verify/demo1b_run.py': ("disallowed import: 'os'",)} != {'src/hayes_verify/demo1b_run.py': ("disallowed import: 'os'",)}`
    / `1 failed in 0.20s`. Restored; `cmp` silent.

11. **Carve-out plant (ii), `print("x")`.** Disarm: the planted `'print("x")\n'` suffix replaced
    by `''`. Same test fails at `tests\test_demo1b_phase30_governance.py:735` (the `with_print`
    assertion), same message / `1 failed in 0.20s`. Restored; `cmp` silent.

12. **Carve-out plant (iii), another demo1b module with `import os`.** Disarm: the planted
    `src/hayes_verify/demo1b_planted_reader.py` source `"import os\n"` replaced by `""`. Same test
    fails at `tests\test_demo1b_phase30_governance.py:737` (the `other_reader` assertion), same
    message / `1 failed in 0.21s`. Restored; `cmp` silent.

### GREEN

- `tests/test_demo1b_consumption_record.py` alone: `13 passed in 0.18s` (13 collected).
- `tests/test_demo1b_phase30_governance.py` collects `9 tests`.
- Task 1 verify (`tests/test_demo1b_consumption_record.py tests/test_demo1b_phase30_governance.py
  tests/test_demo1a_profile_boundaries.py tests/test_lint_line_length_regression.py`):
  `53 passed in 4.38s` (baseline of the last three files before any edit: `39 passed in 4.53s`).
- Whole-source sweeps (`tests/test_aa4_suite_lint.py tests/test_stream_phase_governance.py
  tests/test_aa4_launcher_purity.py tests/test_aa4_run_record_sink.py
  tests/test_aa4_suite_offline.py tests/test_stream_identity_authority.py`): `117 passed in 11.41s`.
- `tests/test_demo0_*.py` (Phase 15 token-collision check for a new `src/hayes_verify` module,
  backgrounded): `1119 passed in 1951.33s (0:32:31)`.

## 31-01 Task 2 -- the real record is unreachable from tests

Same method as Task 1: an exact single-occurrence swap in
`tests/test_demo1b_consumption_record.py` (scratch copy saved first), the named test run, the swap
reversed, and `cmp <scratch copy> <file>` silent. Each disarm switches off exactly one rule of
`_real_record_reach_problems`; the failing test is
`::test_the_real_record_sweep_fires_on_planted_sources`, each time on that rule's first planted
source.

1. **Rule (a), needle string constants.** Disarm: `if needle in node.value:` -> `if False:`.
   `E           AssertionError: ('(a)', 'P = ".planning/v4.1-DEMO1B-CONSUMPTION.json"` ... `', [])`
   / `1 failed in 0.22s`. Restored; `cmp` silent.
2. **Rule (b), a real-path attribute passed as a call argument.** Disarm: the
   `isinstance(argument, ast.Attribute) and argument.attr in _REAL_PATH_ATTRIBUTES` test -> `False`.
   `E           AssertionError: ('(b)', "from hayes_verify import demo1b_run` ...
   `Path.write_text(demo1b_run.CONSUMPTION_RECORD_PATH, 'x')` ... `", [])`
   / `1 failed in 0.24s`. Restored; `cmp` silent.
3. **Rule (c), the run's `main` called outside a `redirected_run_paths` function.** Disarm:
   `and outside_fixture` -> `and False`.
   `E           AssertionError: ('(c)', 'from hayes_verify import demo1b_run` ...
   `def test_x(tmp_path):` ... `demo1b_run.main()` ... `', [])` / `1 failed in 0.21s`.
   Restored; `cmp` silent.
4. **Rule (d), unparseable source.** Disarm: `return ["(d) unparseable"]` -> `return []`.
   `E           AssertionError: ('(d)', 'def (` ... `', [])` / `1 failed in 0.19s`.
   Restored; `cmp` silent.

(The ledger quotes the failing needle-bearing planted source as pytest printed it at run time; the
test file itself builds every needle from fragments, and
`grep -c "DEMO1B-CONSUMPTION\|v4.1-MILESTONE-AUDIT\|hayes_verify.demo1b_run" tests/test_demo1b_consumption_record.py`
prints `0`.)

### GREEN

- `tests/test_demo1b_consumption_record.py` alone: `15 passed in 2.10s` (`15 tests collected`).
- Task 2 verify (`tests/test_demo1b_consumption_record.py tests/test_demo1b_phase30_governance.py
  tests/test_lint_line_length_regression.py`): `32 passed in 4.27s`.

## 31-02 Task 1 -- the pinned run inputs

**Opener (not RED for any check).** The seven tests were written first, against the 31-01 module.
`tests/test_demo1b_run.py` alone: `5 failed, 2 passed in 0.36s`, each failure an `AttributeError`
naming a missing 31-02 attribute (for example `module 'hayes_verify.demo1b_run' has no attribute
'REPOSITORY_ACQUISITION_PATHS'`). An absent attribute is not RED for any single check (P31-H14);
it only opens this section. The two that passed before implementation read only 31-01 pins
(`REPOSITORY_ID`, and the contract's target and authorization fields); both have their own RED
below or in 31-01.

Method, per check: a scratch copy of the file is saved, exactly one anchored swap disarms the check
(each anchor required to occur exactly once), the named test is run, the reverse swap restores the
file by hand, and `cmp <scratch copy> <file>` prints nothing. No git undo command was used.

1. **The contract sha check.** Disarm: `LIVE_TARGET_CONTRACT_SHA256`'s last hex digit `2` -> `3`.
   `::test_the_live_target_contract_is_the_frozen_approved_bytes` fails at
   `tests\test_demo1b_run.py:154`:
   `E       AssertionError: assert '5a5aebce037d...a02543cd654d2' == '5a5aebce037d...a02543cd654d3'`
   / `1 failed in 0.36s`. Restored; `cmp` silent.
2. **The acquisition paths (start ruling Q6).** Disarm: `REPOSITORY_ACQUISITION_PATHS` back to the
   old two-path tuple `("README.md", "docs/SECURITY.md")`.
   `::test_the_acquisition_paths_mirror_the_fixture_evidence_shape` fails on the tuple comparison
   at `tests\test_demo1b_run.py:265`:
   `E       AssertionError: assert ('README.md',...flows/ci.yml') == ('README.md',.../SECURITY.md')`
   / `E         At index 1 diff: 'SECURITY.md' != 'docs/SECURITY.md'` / `1 failed in 0.30s`.
   Restored; `cmp` silent.
3. **The repository id (D31-04, T-31-14).** Disarm: `REPOSITORY_ID: Final[int] = 1147623580` ->
   `999999999`. `::test_the_repository_id_is_the_recorded_value` fails at
   `tests\test_demo1b_run.py:146`: `E       AssertionError: assert 1147623580 == 999999999` /
   `E        +  and   999999999 = demo1b_run.REPOSITORY_ID` / `1 failed in 0.27s`. Restored; `cmp`
   silent.
4. **The registry's id.** Disarm: `live_registry`'s registration built on `999999999` instead of
   `REPOSITORY_ID`. `::test_build_run_inputs_supplies_exactly_the_eight_run_parameters` fails at
   `tests\test_demo1b_run.py:207`:
   `E       AssertionError: assert {('github.com...id=999999999)} == {('github.com...d=1147623580)}`
   / `1 failed in 0.60s`. Restored; `cmp` silent.
5. **The eight-key composition.** Disarm: `build_run_inputs`'s `"ems_repository_root":
   EMS_REPOSITORY_ROOT,` line replaced by a comment. Same test fails at
   `tests\test_demo1b_run.py:200`:
   `E       AssertionError: assert {'clock', 'fe...un_root', ...} == {'clock', 'em...n_paths', ...}`
   / `E         Extra items in the right set:` / `E         'ems_repository_root'` /
   `1 failed in 0.59s`. Restored; `cmp` silent.
6. **`assess`'s single reference.** Disarm: a second, module-level reference
   `_PLANTED_SECOND_REFERENCE = demo1b_evidence_acquisition.run_live_assessment` planted after
   `assess`. `::test_main_reaches_the_run_only_through_build_run_inputs_and_assess` fails at
   `tests\test_demo1b_run.py:233`: `E       AssertionError: [393, 390]` / `E       assert 2 == 1`
   / `1 failed in 0.27s`. Restored; `cmp` silent.

### GREEN

- `tests/test_demo1b_run.py` alone: `7 passed in 0.68s` (7 collected).
- Task 1 verify (`tests/test_demo1b_run.py tests/test_demo1b_consumption_record.py
  tests/test_demo1b_phase30_governance.py tests/test_demo1a_profile_boundaries.py
  tests/test_lint_line_length_regression.py`): `62 passed in 6.75s`.
- Whole-source sweeps (`tests/test_aa4_suite_lint.py tests/test_stream_phase_governance.py
  tests/test_aa4_launcher_purity.py tests/test_aa4_run_record_sink.py
  tests/test_aa4_suite_offline.py tests/test_stream_identity_authority.py`): `117 passed in 9.57s`.
- `_environment_or_log_problems(demo1b_run.py)`: `["disallowed import: 'os'"]` (carve-out
  unchanged in this task); SEC-23-01 one-liner: `44 9`.
- `ruff check` on the three edited `.py` files: `All checks passed!`

## 31-02 Task 2 -- main

Same method as Task 1: one anchored swap per check (each anchor occurring exactly once, a scratch
copy saved first), the named test run, the reverse swap applied by hand, and
`cmp <scratch copy> <file>` silent. No git undo command was used. Every refusal test drives the real
`main` under `redirected_run_paths`, over the in-memory `_preflight_corpus()`, with the synthetic
token; a disarmed refusal lets the run continue against that recorded corpus only (netblock on).

1. **Step 1, the authorization check.** Disarm: `main`'s `require_authorization_unconsumed(...)`
   call replaced by `pass`. `::test_an_expired_authorization_is_refused_before_any_record_or_request`
   (started point `AT_FIRST_REQUEST`, planted marker) fails at `tests\test_demo1b_run.py:529`:
   `E       assert 14 == 20` / `E        +  where 20 = demo1b_run.EXIT_AUTHORIZATION_EXPIRED` /
   `1 failed in 2.85s` (the first-request wrapper refused inside the run, which reported
   `EXIT_RUN_FAILED`). Restored; `cmp` silent.
2. **Step 2, the unruled started point.** Disarm: `if STARTED_POINT not in STARTED_POINTS:` ->
   `if False:`. `::test_an_unruled_started_point_is_refused_before_any_record_or_request` fails at
   `tests\test_demo1b_run.py:572`: `E       assert 0 == 22` /
   `E        +  where 22 = demo1b_run.EXIT_STARTED_POINT_NOT_RULED` / `1 failed in 6.23s` (the run
   went ahead, unconsumed). Restored; `cmp` silent.
3. **Step 3, the run directory.** Disarm: `if RUN_DIRECTORY.exists() or
   RUN_DIRECTORY.is_symlink():` -> `if False:`.
   `::test_a_present_run_directory_is_refused_before_any_record_or_request` fails at
   `tests\test_demo1b_run.py:608`: `E       assert 0 == 24` /
   `E        +  where 24 = demo1b_run.EXIT_RUN_DIRECTORY_PRESENT` / `1 failed in 6.26s`. Restored;
   `cmp` silent.
4. **Step 4, the credential.** Disarm: `if not token:` -> `if False:`.
   `::test_an_absent_credential_is_refused_before_any_record_or_request` fails at
   `tests\test_demo1b_run.py:586`: `E       assert 14 == 23` /
   `E        +  where 23 = demo1b_run.EXIT_CREDENTIAL_ABSENT` / `1 failed in 3.22s` (the record was
   consumed and the transport's own token validation then refused). Restored; `cmp` silent.
5. **Step 6, the contract bytes check.** Disarm: `load_live_target_contract`'s
   `if hashlib.sha256(data).hexdigest() != LIVE_TARGET_CONTRACT_SHA256:` -> `if False:`.
   `::test_a_changed_target_contract_is_refused_before_any_record_or_request` fails at
   `tests\test_demo1b_run.py:625`: `E       assert 0 == 25` /
   `E        +  where 25 = demo1b_run.EXIT_RUN_INPUT_REFUSED` / `1 failed in 5.20s` (the changed
   contract was consumed and run). Restored; `cmp` silent.
6. **Step 6, `main`'s refusal branch.** Disarm: `except RunInputRefusedError as exc:` ->
   `except ZeroDivisionError as exc:`. The same test fails with the refusal escaping `main`:
   `E           hayes_verify.demo1b_run.RunInputRefusedError: RUN_INPUT_REFUSED: the live target
   contract is not the approved bytes` / `1 failed in 0.35s`. Restored; `cmp` silent.
   **Disclosure:** this failure is an uncaught domain exception, not an assertion failure. It is
   the branch's own refusal reaching the test unconverted, not an `ImportError`, `NameError` or
   collection error; entry 5 is the assertion-failure RED for the same refusal.
7. **Step 7, the consumption refusal.** Disarm: step 7's `except ConsumptionRefusedError as exc:
   return _refused(...)` -> `except ConsumptionRefusedError: pass`.
   `::test_a_consumed_authorization_is_refused_before_any_record_or_request` fails in its second
   half (step 1 stubbed, so the planted record is met by the `os.link` backstop at step 7) at
   `tests\test_demo1b_run.py:557`: `E       assert 0 == 21` / `1 failed in 5.80s`. Restored;
   `cmp` silent.
8. **The started-point dispatch.** Disarm: the two branch conditions swapped
   (`== STARTED_AT_FIRST_REQUEST` at step 5 and `== STARTED_BEFORE_ANY_REQUEST` at step 7
   exchanged). Both dispatch tests fail: `::test_main_consumes_before_any_request_at_the_entry_point`
   at `tests\test_demo1b_run.py:643`:
   `E       AssertionError: assert 'AT_FIRST_REQUEST' == 'BEFORE_ANY_REQUEST'`; and
   `::test_main_consumes_at_the_first_request` at `tests\test_demo1b_run.py:664`:
   `E       assert [b'{\n  "auth...e"\n  }\n}\n'] == [None]` (the record existed at the hand-over
   to `assess`) / `2 failed in 13.48s`. Restored; `cmp` silent.
9. **The report's `(written)`.** Disarm: `state = "written" if CONSUMPTION_RECORD_PATH.exists()
   else "not written"` -> `state = "not written"`.
   `::test_main_prints_exactly_the_exit_code_package_path_sha256_and_record_path` fails at
   `tests\test_demo1b_run.py:730`:
   `E       AssertionError: assert ['exit_code: ...not written)'] == ['exit_code: ...on (written)']`
   / `1 failed in 5.67s`. Restored; `cmp` silent.
10. **The carve-out tuple.** Disarm: the `"disallowed attribute: 'environ'"` entry dropped from
    `_SANCTIONED_DEMO1B_ENVIRONMENT_READERS["src/hayes_verify/demo1b_run.py"]`.
    `tests/test_demo1b_phase30_governance.py::test_no_demo1b_module_reads_the_environment_logs_or_prints`
    fails at `tests\test_demo1b_phase30_governance.py:737`:
    `E       AssertionError: {'src/hayes_verify/demo1b_run.py': ("disallowed attribute: 'environ'",
    "disallowed call: 'print'", "disallowed import: 'os'")}` / `1 failed in 0.26s`. Restored;
    `cmp` silent.
11. **The token sweep.** Disarm: `_token_findings` returns `[]`.
    `::test_the_token_sweep_fires_on_a_planted_token` fails at `tests\test_demo1b_run.py:815`:
    `E       AssertionError: assert [] != []` (on the planted-stdout case; pytest printed the synthetic
    fine-grained token, which is built from fragments in `tests/demo1b_recorded_github.py`) /
    `1 failed in 0.36s`. Restored; `cmp` silent.
12. **The single `environ` read** (additional, beyond the named list). Disarm: a second read
    `def _planted_second_read() -> object: return os.environ` planted before the `__main__` guard.
    `::test_the_token_is_read_only_in_main_from_the_named_variable` fails at
    `tests\test_demo1b_run.py:485`: `E       assert 2 == 1` / `1 failed in 0.34s`. Restored; `cmp`
    silent.
13. **No arguments** (additional, beyond the named list). Disarm: `def main() -> int:` ->
    `def main(argv: list[str] | None = None) -> int:`.
    `::test_the_command_takes_no_arguments_and_has_no_mode` fails at
    `tests\test_demo1b_run.py:510`: `E       assert mappingproxy(...e' = None">})) == {}` /
    `1 failed in 0.27s`. Restored; `cmp` silent.

### GREEN

- `tests/test_demo1b_run.py` collects `31 tests`; the nine parametrize ids are exactly
  `ok-before-any-request`, `ok-first-request`, `expired`, `consumed`, `unruled`, `no-credential`,
  `run-directory`, `contract`, `pre-request-refusal`.
- First verify run: `1 failed, 85 passed in 42.89s`. The failure was the new print test's own
  expectation: pytest's configured basetemp (`pyproject.toml` `--basetemp=.pytest-temp`) is inside
  this repository, so the report printed the redirected paths repo-relative, as the plan's path
  rule specifies, while the test expected absolute paths. The test now applies the same rule; the
  module did not change.
- Task 2 verify (`tests/test_demo1b_run.py tests/test_demo1b_consumption_record.py
  tests/test_demo1b_phase30_governance.py tests/test_demo1a_profile_boundaries.py
  tests/test_lint_line_length_regression.py`): `86 passed in 48.59s`.
- Whole-source sweeps plus every `tests/test_demo1b_*.py` (`tests/test_aa4_suite_lint.py
  tests/test_stream_phase_governance.py tests/test_aa4_launcher_purity.py
  tests/test_aa4_run_record_sink.py tests/test_aa4_suite_offline.py
  tests/test_stream_identity_authority.py tests/test_lint_line_length_regression.py
  tests/test_demo1a_profile_boundaries.py tests/test_demo1b_*.py`, backgrounded): `512 passed in
  294.74s (0:04:54)`.
- `_environment_or_log_problems(demo1b_run.py)`: `["disallowed attribute: 'environ'", "disallowed
  call: 'print'", "disallowed import: 'os'"]`, equal to the landed carve-out tuple (one `print`
  call, in `_emit`). SEC-23-01 one-liner: `44 9`.
- `ruff check` on the three edited `.py` files: `All checks passed!`

## 31-03 Task 1 -- the preflight

Executor: gsd-executor for plan 31-03, 2026-09-30, base HEAD `8b96330572`. Every command used
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`. The tests exercise code that
31-02 already landed, so this task has no module-absent opener: the first run of the 12 new tests
was green (`12 passed, 31 deselected in 37.19s`). Each check below was disarmed by an exact,
single-occurrence string swap in `tests/test_demo1b_run.py`. A scratch copy of the GREEN file was
saved first, the named test was run, the swap was reversed by hand, and `cmp <scratch copy>
tests/test_demo1b_run.py` printed nothing. No entry below is an `ImportError`, `NameError` or
collection error.

### Pre-registered absent-path table, reproduced before the tests were written

A scratch script in the session scratchpad drove `demo1b_run.build_run_inputs` and
`demo1b_run.assess` over `RecordedFetch` with `_preflight_corpus()` and `_corpus_without(...)`. It
reproduced every row of the plan's § Absent evidence paths table:

| Case | exit | written | GET count | evidence records |
|---|---|---|---|---|
| all four present | 0 | yes | 13 | EV-0001..EV-0004, EV-1001, EV-1002 |
| README.md absent | 0 | yes | 12 | EV-0001..EV-0003, EV-1001, EV-1002 |
| SECURITY.md absent | 0 | yes | 12 | EV-0001..EV-0003, EV-1001, EV-1002 |
| CODEOWNERS absent | 0 | yes | 12 | EV-0001..EV-0003, EV-1001, EV-1002 |
| .github/workflows/ci.yml absent | 0 | yes | 11 | EV-0001..EV-0003, EV-1001 |
| none of the four present | 0 | yes | 8 | EV-1001 |

In every case `stage_refusal` was None, `acquisition_primary_reason` was None, the counts were 21
UNSUPPORTED and the run status was NO_CONTROL_RESOLVED. Over the unmodified 999999999 corpus, the
same route returned exit 6 with `stage_refusal` `TARGET_REPOSITORY_SUBSTITUTED` after 1 GET.

### Per-check RED

1. **The no-record assertion.** Disarm: in
   `::test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization`, the redirected
   record is written first (`record_path.parent.mkdir(parents=True)`;
   `record_path.write_bytes(b"{}\n")`, inserted after `_redirect_the_authorization`). Result:
   `E       AssertionError: assert not True` /
   `E        +  where True = exists()` at `tests\test_demo1b_run.py:996` / `1 failed in 5.42s`.
   Restored; `cmp` silent.
2. **The id rebuild.** Disarm: in `_preflight_corpus`,
   `repository_entries[0]["body"]["id"] = demo1b_run.REPOSITORY_ID` ->
   `= double.REPOSITORY_ID` (the id stays 999999999). The named preflight fails on the exit code
   rather than raising an error: `E       assert 6 == 0` at `tests\test_demo1b_run.py:969` /
   `1 failed in 3.25s`. Restored; `cmp` silent.
3. **The two added paths.** Disarm: in `_preflight_corpus`, `if path in listed:` ->
   `if path in listed or path == "CODEOWNERS":` (CODEOWNERS is not added). The named preflight fails
   on the GET count: `E       AssertionError: assert 12 == 13` /
   `E        +  where 12 = len([...]) ... RecordedFetch object ... .urls` at
   `tests\test_demo1b_run.py:977` / `1 failed in 4.66s`. pytest stops at the first failed
   assertion. The record-id assertion comes next in the same test, and it would also fail: the
   scratch measurement's codeowners row gives EV-0001..EV-0003, EV-1001, EV-1002, not the six
   expected ids. Restored; `cmp` silent.
4. **The prediction comparison.** Disarm: in
   `::test_the_preflight_matches_the_pre_registered_prediction`,
   `predicted["EMS-CTRL-009"] = "PASS"` inserted after the 21-count assertion (one expected outcome
   altered in memory). Result: `E           AssertionError: EMS-CTRL-009` /
   `E           assert 'UNSUPPORTED' == 'PASS'` at `tests\test_demo1b_run.py:1025` /
   `1 failed in 4.61s`. Restored; `cmp` silent.
5. **The diff check.** Disarm: in
   `::test_the_preflight_corpus_differs_from_the_frozen_corpus_only_by_the_id_and_the_two_added_paths`,
   `preflight["responses"][0]["status"] = 299` inserted after `preflight = _preflight_corpus()` (a
   third leaf changed). Result:
   `E       AssertionError: assert [('responses'... 0, 'status')] == [('responses'...'body', 'id')]` /
   `E         Left contains one more item: ('responses', 0, 'status')` at
   `tests\test_demo1b_run.py:1065` / `1 failed in 0.36s`. Restored; `cmp` silent.
6. **The unconditional check.** Disarm: `@pytest.mark.skipif(False, reason="disarm")` added above
   `def test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization(`. Test
   `::test_the_preflight_is_unconditional`:
   `E       AssertionError: assert ['skip form: ... at line 958'] == []` /
   `E         Left contains one more item: 'skip form: .skipif at line 958'` at
   `tests\test_demo1b_run.py:1118` / `1 failed in 0.38s`. Restored; `cmp` silent.
7. **The absent-path expectations.** Disarm: the `ci-workflow` case's expected GET count `11` ->
   `12` in `_ABSENT_PATH_CASES`. Test
   `::test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes[ci-workflow]`:
   `E       AssertionError: assert 11 == 12` /
   `E        +  where 11 = len([...]) ... RecordedFetch object ... .urls` at
   `tests\test_demo1b_run.py:1195` / `1 failed in 4.42s`. Restored; `cmp` silent.
8. **The record-bytes comparison.** Disarm: in
   `::test_the_preflight_absent_path_makes_no_consumption_difference`, the expected record is built
   with the other started point
   (`started_point=demo1b_run.STARTED_POINTS[demo1b_run.STARTED_POINTS.index(point) - 1]`). Both
   ids fail at `tests\test_demo1b_run.py:1240`:
   `E       assert b'{\n  "autho...ve"\n  }\n}\n' == b'{\n  "autho...ve"\n  }\n}\n'` /
   `E         At index 808 diff: b'B' != b'A'` (`before-any-request`), and `b'A' != b'B'`
   (`at-first-request`) / `2 failed, 41 deselected in 8.11s`. Restored; `cmp` silent.

### Measurement for the packet: the codeowners case

A scratch script in the session scratchpad ran the preflight route over
`_corpus_without(_preflight_corpus(), "CODEOWNERS")`. It reported `exit_code 0 written True`, and
`package.json contains 'CODEOWNERS': False`: the written package names the absent path nowhere.
The run retained three tree-listing responses. Each one, `retained_responses/RESP-0003.body`,
`RESP-0005.body` and `RESP-0011.body`, lists
`['.github', '.github/workflows', '.github/workflows/ci.yml', 'README.md', 'SECURITY.md']`, and
each reported `equals the listing without CODEOWNERS: True` and `contains CODEOWNERS: False`.
`retained files containing 'CODEOWNERS': 0`.

So the absence can be read only by comparing the retained listing against
`demo1b_run.REPOSITORY_ACQUISITION_PATHS`. Nothing in the run directory names the missing path.
This is IN-05 / T-31-60, which is accepted.

### GREEN

The plan's exact command,
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_run.py -k preflight -v`,
verbatim (`-q` and `-v` cancel, so it prints no per-test lines):

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collected 43 items / 31 deselected / 12 selected

tests\test_demo1b_run.py ............                                    [100%]

===================== 12 passed, 31 deselected in 36.51s ======================
```

The same command without `-q`
(`./.venv/Scripts/python.exe -m pytest -p tests.aa4_suite_netblock tests/test_demo1b_run.py -k preflight -v`),
verbatim, with every PASSED line:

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

- Whole file, backgrounded (`tests/test_demo1b_run.py`): `43 passed in 66.95s (0:01:06)`.
- Backgrounded with the governance, lint-regression and consumption-record gates
  (`tests/test_demo1b_run.py tests/test_demo1b_phase30_governance.py
  tests/test_lint_line_length_regression.py tests/test_demo1b_consumption_record.py`):
  `75 passed in 75.32s (0:01:15)`.
- `ruff check tests/test_demo1b_run.py`: `All checks passed!`
- Frozen bytes: `sha256sum tests/fixtures/demo1b/transport/recorded_responses.json` ->
  `378770e7e4a9cd7ccc002e9d52c97b57f183c2428f346554a17e33cb1a5dfdc9`; the P31-H9 commands print
  `EXIT=0` x3 and only `tests/test_demo1a_profile_boundaries.py`,
  `tests/test_demo1b_phase30_governance.py`; the acceptance `git diff --quiet 642820d67d... --
  tests/demo1b_recorded_github.py tests/fixtures/demo1b/transport tests/fixtures/demo1a` prints
  `EXIT=0`.

## 31-04 Task 1 -- gate record

Written 2026-09-30 by the 31-04 executor. Files: `tests/test_demo1b_go_no_go_gate_record.py` (new, 19
tests), `31-CHECKPOINT-GO-NO-GO-GATE.md` (new, unruled), and one `_SANCTIONED_TEST_HELPER_IMPORTS` row in
`tests/test_demo1b_phase30_governance.py` (`"tests/test_demo1b_go_no_go_gate_record.py":
frozenset({"test_demo1a_certification_gate_record"})`, 0 removed lines). The gate constants were checked
against `31-04-PLAN.md` § Gate constants by a scratch script, string by string: 32 plain required
statements, every question, title, description, header and item id, `bad 0`.

**First run, record and packet both absent (not counted as per-check RED; a missing file is not RED).**
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_go_no_go_gate_record.py`,
with the record moved out of the tree for this one run and moved back (`cmp` silent):

```
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_record_names_every_item_exactly_once_in_order
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_every_item_has_exactly_one_developer_ruling_section
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_every_ruling_section_is_unruled_or_carries_verbatim_provenance
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_every_asked_item_records_its_pinned_question_and_options
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_no_label_description_or_question_carries_a_recommendation
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_record_states_it_is_never_auto_approvable
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_packet_opens_prepared_by_an_agent_ruling_on_nothing
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_packet_presents_every_item_verbatim
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_packet_fidelity_check_fires_on_a_dropped_or_altered_row
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_packet_carries_every_required_statement
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_packet_required_statement_check_fires_on_a_dropped_statement
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_the_started_point_is_the_ruled_value
13 failed, 6 passed in 0.67s
```

**Record present, packet absent (expected until Task 2).** Same command:

```
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_packet_opens_prepared_by_an_agent_ruling_on_nothing
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_packet_presents_every_item_verbatim
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_packet_fidelity_check_fires_on_a_dropped_or_altered_row
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_packet_carries_every_required_statement
FAILED tests/test_demo1b_go_no_go_gate_record.py::test_checkpoint_packet_required_statement_check_fires_on_a_dropped_statement
5 failed, 14 passed in 0.42s
```

All five fail on `FileNotFoundError: [Errno 2] No such file or directory:
'...\\31-GO-NO-GO-PACKET.md'`. These are the five tests with `packet` in their names; they go green in Task 2.

**Per-check RED (P31-H14).** Each check was disarmed by one hand edit, the named test was run with
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_go_no_go_gate_record.py -k <test>`,
the edit was reversed by hand, and `cmp` against the scratch GREEN copy printed nothing. None is an
ImportError, NameError or collection error.

1. **Item-order check.** Disarm: the GO_NO_GO and STARTED sections of the uncommitted record swapped
   on disk (headings now at `## STARTED`, `## GO_NO_GO`, `## ID_LOOKUP`), then swapped back by the same
   scratch swap. Test `test_checkpoint_record_names_every_item_exactly_once_in_order`:
   ```
   >       assert found == list(ITEM_IDS), found
   E       AssertionError: ['STARTED', 'GO_NO_GO', 'ID_LOOKUP']
   E       assert ['STARTED', '..., 'ID_LOOKUP'] == ['GO_NO_GO', ..., 'ID_LOOKUP']
   E         
   E         At index 0 diff: 'STARTED' != 'GO_NO_GO'
   E         Use -v to get more diff
   1 failed, 18 deselected in 0.33s
   ```
2. **Provenance check.** Disarm: `_record_shape_problems` extends only the problems of
   `_ruling_body_problems` that do not mention `Provenance`. Test
   `test_checkpoint_record_shape_check_fires_on_a_malformed_ruled_record` (the in-memory ruled body
   with `**Provenance:**` renamed):
   ```
   >       assert any(p.startswith("GO_NO_GO") and "Provenance" in p for p in problems), problems
   E       AssertionError: []
   E       assert False
   E        +  where False = any(<generator object test_checkpoint_record_shape_check_fires_on_a_malformed_ruled_record.<locals>.<genexpr> at 0x000001BE9A6FC040>)
   1 failed, 18 deselected in 0.31s
   ```
3. **Asked-item check.** Disarm: `if False and options_line != _expected_options_line(item_id):`. Test
   `test_checkpoint_asked_item_check_fires_on_an_altered_question_or_label` (one label altered in memory,
   `` `No-go` `` to `` `No-go, altered` ``):
   ```
   >           assert _asked_item_problems(altered_label) == [
   E           AssertionError: GO_NO_GO
   E           assert [] == ['GO_NO_GO: r...ERED_OPTIONS']
   E             
   E             Right contains one more item: 'GO_NO_GO: recorded options do not match OFFERED_OPTIONS'
   E             Use -v to get more diff
   1 failed, 18 deselected in 0.35s
   ```
4. **Recommendation check.** Plant: ` Recommended.` appended to the `ID_LOOKUP` / `Not ruling now`
   description. Test `test_checkpoint_no_label_description_or_question_carries_a_recommendation`:
   ```
   >               assert not re.search(r"(?i)recommend", description), (item_id, label)
   E               AssertionError: ('ID_LOOKUP', 'Not ruling now')
   E               assert not <re.Match object; span=(62, 71), match='Recommend'>
   E                +  where <re.Match object; span=(62, 71), match='Recommend'> = <function search at 0x000001C3ABAC3CE0>('(?i)recommend', 'The lookup stays recorded as not ruled. Nothing else changes. Recommended.')
   E                +    where <function search at 0x000001C3ABAC3CE0> = re.search
   1 failed, 18 deselected in 0.42s
   ```
5. **`_started_point_problems`.** Disarm: `if False and point != expected:`. Test
   `test_the_started_point_check_fires_on_every_inconsistent_pairing`:
   ```
   >           assert _started_point_problems(go, started, point) != [], (go, started, point)
   E           AssertionError: ('Go', 'Before any request', None)
   E           assert [] != []
   E            +  where [] = _started_point_problems('Go', 'Before any request', None)
   1 failed, 18 deselected in 0.33s
   ```
6. **Label mapping.** Disarm: the `"At first request"` key dropped from `STARTED_LABEL_TO_POINT`. Test
   `test_every_offered_started_label_maps_to_a_pre_built_point`:
   ```
   >       assert set(STARTED_LABEL_TO_POINT) == set(OFFERED_OPTIONS["STARTED"])
   E       AssertionError: assert {'Before any request'} == {'At first re... any request'}
   E         
   E         Extra items in the right set:
   E         'At first request'
   E         Use -v to get more diff
   1 failed, 18 deselected in 0.33s
   ```

**GREEN (the Task 1 verify, backgrounded).**
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_go_no_go_gate_record.py -k "not packet" tests/test_demo1b_phase30_governance.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py`:
`46 passed, 5 deselected in 6.76s`.

**Acceptance one-liner** (`ruling_record_problems` and `ruled_selection` over the committed record):
`['RULING_SECTION_NOT_YET_RULED: 1', 'RULING_SECTION_NOT_YET_RULED: 2', 'RULING_SECTION_NOT_YET_RULED: 3'] [('GO_NO_GO', None), ('ID_LOOKUP', None), ('STARTED', None)]`.
`grep -c "DEMO1B-CONSUMPTION\|v4.1-MILESTONE-AUDIT\|hayes_verify.demo1b_run"` over the test file prints
`0`. That grep's unescaped `.` also matches `hayes_verify/demo1b_run`, which two pinned constants
contain (`src/hayes_verify/demo1b_run.py`); each of those literals is split across two source lines by
implicit concatenation, so the runtime strings are byte-identical to the plan's. The record contains no
CR byte. `ruff check` over both edited `.py` files: `All checks passed!`. P31-H9: `EXIT=0` x3, and the
modified-file list is `tests/test_demo1a_profile_boundaries.py`, `tests/test_demo1b_phase30_governance.py`.

## 31-04 Task 2 -- packet

Written 2026-09-30 by the 31-04 executor. File: `31-GO-NO-GO-PACKET.md` (new, LF only). No new check
is added in this task: the packet is what Task 1's five packet tests read, and their per-check REDs are
in § 31-04 Task 1 (all five failed on the absent packet before this task).

**GREEN.** `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_go_no_go_gate_record.py`:
`19 passed in 0.32s`.

**Acceptance.** `grep -c "NOT YET RUN BY THE ORCHESTRATOR"` over the packet prints `2` (the two slots
`### Orchestrator's own run` and `### Orchestrator's full-suite run` in § Preflight, left for the
orchestrator). The packet contains no CR byte. `grep -c "^## "` prints `11`. `(Recommended)` appears
nowhere in it, so start ruling Q6's label is cited as "Live mirror of fixture shape". The ID_LOOKUP
section's quotation of `.planning/v4.1-RISKMVP-REPOSITORY-ID.md` § What this record does not decide was
checked verbatim by script (`IDQUOTE_VERBATIM True`).

**The absent-file wording (IN-05 / T-31-60).** The pinned statement "The package does not list the missing
files by name; the retained tree listing under the run directory shows which were absent." is carried
verbatim, as `PACKET_REQUIRED_STATEMENTS` requires. 31-03 measured that a retained listing names only the
files that were present, and that nothing names an absent file. Read by omission against a complete
listing, the pinned sentence holds. Read as "the listing marks the absent files", it would not. So the
packet follows the pinned sentence at once with "Put precisely: the retained tree listing shows only the
files that were present, and nothing in the package or the run directory names an absent file, so which
of the four were absent can be worked out only by comparing that listing with the four paths above". No
pinned string was changed.

## 31-04 Task 3 -- phase-end regression

Run 2026-09-30 by the 31-04 executor at HEAD `95b3710690`, with `src/hayes_verify/demo1b_run.py` on disk.
One pytest process at a time: `ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0` before each
run. Every run was backgrounded with its output in a session-scratchpad log, and each verdict below is
that log's own final summary line, not a piped exit code. Porcelain before this section was appended:
`265`.

1. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py`
   `1119 passed in 2059.52s (0:34:19)`
2. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification.py`
   `17 passed in 3.99s`
3. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py tests/test_demo1a_adoption_manifest.py tests/test_demo1a_profile_boundaries.py`
   `66 passed in 34.13s`
4. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_aa4_suite_offline.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_credential_sweep.py`
   `69 passed in 25.91s`
5. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_*.py`
   `395 passed in 301.41s (0:05:01)`. Pre-registered `395` (317 collected at 642820d67d, plus 15 + 1 +
   43 + 19 added by 31-01..31-04): matches.
6. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py`
   `8 passed in 2.11s`
7. P31-H9 commands:
   ```
   EXIT=0
   EXIT=0
   EXIT=0
   tests/test_demo1a_profile_boundaries.py
   tests/test_demo1b_phase30_governance.py
   ```
   SEC-23-01 one-liner, `./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import test_demo1a_profile_boundaries as m; outside = set(m._outside_glob_module_names()); print(len(outside)); print(len(set(m._fallback_bypasses(m._MODULE_DIR, outside)))); import pathlib; print(sorted(p.name for p in pathlib.Path('src/hayes_verify').glob('demo1b_*.py')))"`:
   ```
   44
   9
   ['demo1b_contracts.py', 'demo1b_evidence_acquisition.py', 'demo1b_github_transport.py', 'demo1b_live_platform_evidence_provider.py', 'demo1b_live_repository_evidence_provider.py', 'demo1b_live_target_resolution.py', 'demo1b_retained_response_replay_provider.py', 'demo1b_retained_response_writer.py', 'demo1b_run.py']
   ```
   Pre-registered `44`, `9`, and the eight Phase 29/30 names plus `demo1b_run.py`: all match.

Task 3's own verify, `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase_governance.py tests/test_demo1a_profile_boundaries.py tests/test_demo1b_phase30_governance.py`:
`40 passed in 3.52s`.

`git status --porcelain --untracked-files=all -- evidence | wc -l` prints `0`. Neither
`.planning/v4.1-DEMO1B-` + `CONSUMPTION.json` nor `.planning/v4.1-MILESTONE-` + `AUDIT.md` exists
(`ls`: No such file or directory, both). No run failed, and no git `TimeoutExpired` occurred, so nothing
was re-run.

## Code review fix round 1 (31-REVIEW.md, P31- findings)

Fixer: gsd-code-fixer, 2026-09-30, base HEAD `885bf46451`. Every command used
`./.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider -p tests.aa4_suite_netblock`. Each
check was disarmed by an exact, single-occurrence byte swap applied by a scratch helper (a copy
of the file saved first), the named tests run, the original bytes written back, and the restore
proven by a byte comparison against the saved copy (`restored_cmp_equal=True` in every entry).
No entry below is an `ImportError`, `NameError` or collection error. Baseline before any edit:
the three Phase 31 test files, `77 passed in 91.11s`.

### P31-CR-01 -- the malformed-credential refusal

1. **The step-4 shape check** (`src/hayes_verify/demo1b_run.py`, `main`). Disarm:
   `    if not _token_is_well_formed(token_provider()):` -> `    if False:`. Tests
   `-k test_a_malformed_credential` (6 suffixes x 2 started points):
   `E       assert 14 == 27` / `12 failed, 45 deselected in 27.70s`. Every case fell through to
   the reviewer's defect (exit 14 from the transport's own late check). Restored; compare equal.
2. **The mirrored rule** (`_token_is_well_formed`). Disarm: `and bool(token)` removed, so the
   empty string is accepted. Test `::test_the_entry_token_rule_is_the_transport_token_rule`:
   `E       assert ["''"] == []` / `1 failed in 0.29s`. Restored; compare equal.
3. **The new exit code** (`EXIT_CREDENTIAL_MALFORMED`). Disarm: `= 27` -> `= 24`. Test
   `::test_the_malformed_credential_exit_code_is_disjoint_from_every_other_exit_code`:
   `E       assert 24 == 27` / `1 failed in 0.28s`. Restored; compare equal.

### P31-CR-02 -- the run's own pre-request checks, before the record

Design note: `pre_request_refusal` runs `assess` over the real run inputs with a fetch that raises
a `BaseException` subclass at its first call. `run_live_assessment`'s handlers are all
`except Exception`, so the stop returns with nothing fetched, retained or written, and exactly the
run's own pre-GET code has run, in its own order. No Phase 30 file is edited, no private helper
is called from `demo1b_run`, and no import-row pin changes.

1. **Point A, the pre-request check** (`main`, step 7). Disarm:
   `        result = pre_request_refusal(run_inputs)` -> `        result = None`. Tests
   `-k "pre_request_check or missing_ems_root"`: all 8 `before-any-request` cases and
   `::test_a_missing_ems_root_is_refused_before_any_record_or_request` failed
   (`E       AssertionError: assert not True` / `+  where True = exists()` on the record,
   `E       assert 26 == 10` for the malformed clock, `E       RuntimeError: planted clock failure`
   for the raising clock) / `9 failed, 8 passed, 57 deselected in 56.00s`. The 8 passing are the
   `at-first-request` cases, which this disarm does not touch. Restored; compare equal.
2. **Point B, the record written inside the first fetch** (`main`, step 5). Disarm: at the
   first-request point the record is written eagerly at step 5 (`consume_before_any_request(...)`
   inserted before `fetch = consuming_fetch(`). Same selection: all 8 `at-first-request` cases
   failed (record `exists()`, `ConsumptionRefusedError: CONSUMPTION_INSTANT_INVALID`,
   `RuntimeError: planted clock failure`) / `8 failed, 9 passed, 57 deselected in 15.34s`.
   Restored; compare equal.

### P31-WR-01 -- a first-request consumption refusal is classified, never swallowed

1. **The stop wrapper** (`main`, step 5: `fetch = _stopping_on_refusal(fetch,
   first_request_refusals)`). Disarm: that line removed, so a `ConsumptionRefusedError` raised in
   the first fetch reaches `run_live_assessment`'s catch-all again. Tests
   `-k "first_request_record_write_failure or first_request_refusal_after"`:
   `E       assert 14 == 26` (write failure), `E       assert 14 == 21` (record appears),
   `E       assert 14 == 20` (marker appears) / `3 failed, 74 deselected in 7.29s` -- the
   reviewer's exit-14 defect, reproduced by each test. Restored; compare equal.

### P31-WR-02 -- a failed HEAD read is the input refusal, exit 25

1. **The classification** (`_head_commit`). Disarm: `    except RuntimeError as exc:` ->
   `    except KeyError as exc:` (the handler stays, so the module still parses). Tests
   `-k failed_head_read` (both started points):
   `E       hayes_verify.demo1a_git_reader.GitReadError: planted` / `2 failed, 77 deselected in
   0.36s` -- the reviewer's unclassified traceback. Restored; compare equal.

### P31-WR-03 -- the archived v4.1 close marker

1. **The archived location** (`require_authorization_unconsumed`). Disarm:
   `for marker_path in (close_marker_path, *archived_close_marker_paths):` ->
   `for marker_path in (close_marker_path,):`. Tests `-k either_marker_path` in both files:
   the three `archived-marker` cases failed (`E       assert 0 == 20` -- the run went ahead,
   under the redirected paths) / `3 failed, 3 passed, 95 deselected in 10.23s`; the three
   `root-marker` cases passed, as this disarm leaves them. Restored; compare equal.
2. **Either marker** (same function). Disarm: `if marker_path.exists() or
   marker_path.is_symlink():` -> `if False:`. Same selection: `6 failed, 95 deselected in
   20.10s` (`E       assert 0 == 20`). Restored; compare equal.
3. **The pinned archived path** (`V41_ARCHIVED_CLOSE_MARKER_PATH`). Disarm: `"milestones"` ->
   `"milestone"`. Test `::test_the_archived_close_marker_path_is_pinned`:
   `E       AssertionError: assert WindowsPath('C:/temp/standars/hayes-verify/.planning/milestone/v4.1-MILESTONE-AUDIT.md') == ...`
   / `1 failed in 0.30s`. Restored; compare equal.

### P31-WR-04 -- the dangling-symlink branches (M03) and the marker-first order (M38)

The symlink tests make a path read as a dangling symlink by patching `Path.is_symlink` for that
one path (no real symlink, so no privilege and no skip).

1. **Marker symlink branch** (M03's analogue on the WR-03 loop). Disarm:
   `if marker_path.exists() or marker_path.is_symlink():` -> `if marker_path.exists():`. Tests
   `-k dangling_symlink`: both `test_a_dangling_symlink_close_marker_is_refused` cases,
   `E       Failed: DID NOT RAISE <class 'hayes_verify.demo1b_run.ConsumptionRefusedError'>` /
   `2 failed, 1 passed, 104 deselected in 0.36s`. Restored; compare equal.
2. **Record symlink branch.** Disarm: `if record_path.exists() or record_path.is_symlink():` ->
   `if record_path.exists():`. Same selection: `::test_a_dangling_symlink_record_is_refused`,
   `E       Failed: DID NOT RAISE ...` / `1 failed, 2 passed, 104 deselected in 0.37s`. Restored;
   compare equal.
3. **Marker before record** (M38). Disarm: the record block moved above the marker loop. Tests
   `-k "checked_before_the_record or both_the_record_and_the_close_marker"`:
   `E       assert 21 == 20` (both started points) and the unit test /
   `3 failed, 104 deselected in 0.37s`. Restored; compare equal.

### P31-WR-05 -- `main` runs the preflight pipeline and consumes only the redirected record

The existing preflight test and its assertions are unchanged. The new test drives `main` at each
started point through the real `make_fetch`/`github_get` over the recorded opener.

1. **Point A consumption** (`main`, step 7). Disarm:
   `    if STARTED_POINT == STARTED_BEFORE_ANY_REQUEST and result is None:` -> `    if False:`.
   Test `-k consumes_only_the_redirected_record`: the `before-any-request` case,
   `E       FileNotFoundError: [Errno 2] No such file or directory: '...\redirected\planning\record.json'`
   (no record was written) / `1 failed, 1 passed, 85 deselected in 10.39s`. Restored; compare
   equal.
2. **Point B consumption** (`main`, step 5). Disarm: `    if STARTED_POINT ==
   STARTED_AT_FIRST_REQUEST:` (before `fetch = consuming_fetch(`) -> `    if False:`. Same
   selection: the `at-first-request` case, the same `FileNotFoundError` / `1 failed, 1 passed, 85
   deselected in 10.44s`. Restored; compare equal.

### P31-IN-03 -- the record line reports authorship

`_record_line` now prints `(written)` only when this run wrote the record, `(present, not written
by this run)` when a record exists that this run did not write, and `(not written)` otherwise.

1. **Authorship, not existence** (`_record_line`). Disarm: `if written_by_this_run:` ->
   `if written_by_this_run or CONSUMPTION_RECORD_PATH.exists():`. Tests `-k record_line`:
   `::test_the_record_line_reports_authorship_not_existence`,
   `E       assert 'consumption_...son (written)' == 'consumption_... by this run)'` /
   `1 failed, 2 passed, 87 deselected in 19.59s`. Restored; compare equal.
2. **Point B's authorship signal** (`on_recorded=lambda: record_written.append(True)` removed).
   Same selection: the `at-first-request` case of
   `::test_the_record_line_says_written_when_this_run_wrote_it`,
   `E       assert 'consumption_... by this run)' == 'consumption_...son (written)'` /
   `1 failed, 2 passed, 87 deselected in 17.71s`. Restored; compare equal.
3. **Point A's authorship signal** (`record_written.append(True)` after
   `consume_before_any_request`, removed). Same selection: the `before-any-request` case, the same
   assertion / `1 failed, 2 passed, 87 deselected in 20.87s`. Restored; compare equal.

### P31-IN-04 -- the autouse real-path guards cover the run directory

Both autouse guards (`_real_paths_unchanged` in `tests/test_demo1b_run.py`,
`_redirected_record_paths` in `tests/test_demo1b_consumption_record.py`) now also snapshot the real
`RUN_DIRECTORY` tree (every entry and each file's bytes, or `None` when absent) and compare it at
teardown. No new test; the guard itself was shown to fire. The guard cannot be disarmed by
creating the real run directory (forbidden), so the RED points the guard's captured path at the
pytest basetemp, which the selected test writes under.

1. **`tests/test_demo1b_run.py` guard.** Swap: `_REAL_RUN_DIRECTORY: Final[Path] =
   demo1b_run.RUN_DIRECTORY` -> `... = Path(__file__).resolve().parents[1] / ".pytest-temp"`.
   Test `::test_a_present_run_directory_is_refused_before_any_record_or_request`: teardown
   `ERROR` at `assert _tree_state(_REAL_RUN_DIRECTORY) == run_directory_before`
   (`At index 0 diff: ('test_a_present_run_directory_i0', None) != ...`) / `1 passed, 1 error in
   6.17s`. Restored; compare equal.
2. **`tests/test_demo1b_consumption_record.py` guard.** The same swap. Test
   `::test_consume_before_any_request_writes_the_record_at_its_point`: teardown `ERROR` at the same
   assertion (`At index 1 diff: ('test_consume_before_any_reques0/record.json', b'{...`) /
   `1 passed, 1 error in 1.07s`. Restored; compare equal.

### P31-IN-01 -- fsync before publish (M06)

1. **The fsync** (`write_consumption_record`). Disarm: `os.fsync(handle.fileno())` -> `pass`
   (mutant M06). Test `::test_the_record_is_fsynced_before_it_is_published`:
   `E       AssertionError: assert ['link'] == ['fsync', 'link']` / `1 failed in 0.92s`.
   Restored; compare equal. The parent directory is still not fsynced after `os.link`; that part
   of P31-IN-01 is disclosed in 31-REVIEW-FIX.md, not fixed.

### P31-WR-05 -- rename (no behaviour change)

The WR-05 test was renamed from `test_main_runs_the_preflight_pipeline_and_consumes_only_the_redirected_record`
to `test_main_runs_the_full_pipeline_and_consumes_only_the_redirected_record`, so that the packet's
`-k preflight` command still selects exactly the twelve tests the packet names (measured after the
rename: `12/90 tests collected (78 deselected)`). The body is unchanged; the RED entries above used
`-k consumes_only_the_redirected_record`, which selects it under either name
(`2 passed, 88 deselected in 20.28s` after the rename).

### Step 1's order (mutant M16, re-exposed by P31-WR-01)

The mutation re-run after the fixes (45 mutants: the reviewer's 40, 11 of them re-anchored to the
moved text with the same mutation, plus M41-M45 over the new checks) found one survivor: M16
(`main`'s step 1 removed), `132 passed`. Before this round M16 was killed; P31-WR-01 and P31-CR-02
made the consumption functions' own re-checks classify a closed or consumed start as 20/21 before
any request, so step 1 became distinguishable only by order. The new test plants the marker or the
record and also removes the credential; step 1 must answer before step 4.

1. **Step 1** (`main`). Disarm: M16's own swap (the whole step-1 `try` block removed). Tests
   `-k authorization_checks_come_before` (expired/consumed x both started points):
   `E       assert 23 == 20` (x2), `E       assert 23 == 21` (x2) / `4 failed, 90 deselected in
   0.41s`. Restored; compare equal.

## Code review fix round 2 (31-REVIEW-2.md, P31R2- findings)

Each disarm below is an exact single-occurrence swap in the tracked file, made by the scratch
helper `fix31b/red.py`, which runs one pytest (`-p tests.aa4_suite_netblock`), restores the
original bytes and compares them with a backup copy (`restored_cmp_equal=True` every time). No
disarm was an import removal; every failure quoted is the new test's own assertion.

### P31R2-CR-01 -- the twice-run residual at "Before any request" (documented, not endorsed)

The two new tests document current behaviour. They pin the asymmetry the packet now discloses in
§ Command and § STARTED, so a change to it fails here first.

1. **The second execution at A** (`main` step 7). Disarm: `result = pre_request_refusal(run_inputs)`
   -> `result = None` (no pre-check, so the run's checks execute once at A). Tests
   `-k "check_failing_only_in_the_run or execute_twice"`: `E       assert 2 == 3` /
   `E        +  where 2 = len([1, 1])` (x2: the residual test and the before-any-request case) /
   `2 failed, 1 passed, 94 deselected in 20.38s`. Restored; compare equal.
2. **The single execution at B.** Disarm: the step-7 guard
   `if STARTED_POINT == STARTED_BEFORE_ANY_REQUEST:` -> `if True:` (a pre-check at B too). Test
   `-k execute_twice`: `E       assert 3 == 2` / `E        +  where 3 = len([1, 1, 1])` /
   `1 failed, 1 passed, 95 deselected in 20.95s`. Restored; compare equal.

GREEN: `3 passed, 94 deselected in 20.93s`.

### P31R2-WR-01 -- the pre-check's scratch run root

`pre_request_refusal` now runs over `run_inputs` with only `fetch` and `run_root` replaced; the run
root is a fresh `tempfile.TemporaryDirectory`, removed afterwards. If the real run directory has
appeared since step 3, the scratch root is made non-empty so the run's own run-root check refuses
(exit 8, nothing written). A pre-check refusal reports `package: none`.

1. **The scratch root.** Disarm: `{**run_inputs, "run_root": scratch_run_root, "fetch": ...}` ->
   `{**run_inputs, "fetch": ...}` (the pre-check runs on the real run directory again). Test
   `-k leaves_the_run_directory_absent`: `E       AssertionError: assert WindowsPath('.../redirected/evidence/run') != WindowsPath('.../redirected/evidence/run')`
   / `1 failed, 98 deselected in 0.72s`. Restored; compare equal.
2. **The report.** Disarm: `written = bool(result["written"]) and not refused_in_pre_check` ->
   `written = bool(result["written"])`. Tests
   `-k "leaves_the_run_directory_absent or appearing_after_step_3"`:
   `E         At index 1 diff: 'package: .pytest-temp/test_a_pre_check_refusal_leave0/redirected/evidence/run/package.json' != 'package: none'`
   / `1 failed, 1 passed, 97 deselected in 0.98s`. Restored; compare equal.
3. **A run directory appearing after step 3.** Disarm: the scratch root's
   `(scratch_run_root / "run-directory-present").write_bytes(b"")` -> `pass`. Tests
   `-k "appearing_after_step_3 or run-root-not-empty"`: `E       assert 0 == 8` (the new test) and
   `E       AssertionError: assert not True` on `record_path.exists()` (the existing
   `[run-root-not-empty-before-any-request]` case) / `2 failed, 1 passed, 96 deselected in
   13.98s`. Restored; compare equal.
4. **The "At first request" counterpart (documented, not endorsed).** Disarm: `main`'s step 3
   (`if RUN_DIRECTORY.exists() or ...: return _refused(RUN_DIRECTORY_PRESENT, ...)` -> `pass`).
   Test `-k packaged_pre_request_refusal`: `E       assert 8 == 24` / `1 failed, 99 deselected in
   0.97s`. Restored; compare equal. This also shows that step 3 is what refuses the next start.

GREEN: `-k "pre_check or pre_request or present_run_directory or missing_ems or
check_failing_only or execute_twice"`: `24 passed, 75 deselected in 44.31s`;
`-k packaged_pre_request_refusal`: `1 passed, 99 deselected in 1.69s`.

### P31R2-WR-02 -- a failed git read on the profile route is exit 25

`build_run_inputs` re-raises `RunInputRefusedError` unchanged and then classifies any other
`RuntimeError` (`demo1a_git_reader.GitReadError` among them) as `RunInputRefusedError`. No import
row widens.

1. **The `RuntimeError` clause.** Disarm: `except RuntimeError as exc:` -> `except
   NotImplementedError as exc:` (the profile gate's `GitReadError` escapes again). Tests
   `-k failed_profile_blob_read` (both started points): `E       hayes_verify.demo1a_git_reader.GitReadError: planted`
   (x2, raised out of `main`, the defect the finding reports) / `2 failed, 100 deselected in
   1.00s`. Restored; compare equal.

The `except RunInputRefusedError: raise` clause changes only the refusal's detail, not its exit
code, so it is killed by the P31R2-IN-01 test below, which asserts the detail.

GREEN: `-k "run_input or changed_target_contract or eight_run_parameters"`: `7 passed, 95
deselected in 2.42s`.

### P31R2-WR-03 -- the archived-marker re-check at both consumption points (R09, R10)

One new test, both started points x {root marker, archived marker, record}: the file appears after
step 1 (at A just after the pre-check returns, at B just before the run), and the consumption
point refuses 20/20/21 with no record written and no request made.

1. **Point A** (`consume_before_any_request`'s call in `main`). Disarm: R09's own swap (the
   `archived_close_marker_paths=(V41_ARCHIVED_CLOSE_MARKER_PATH,),` argument removed from that
   call). Test `-k appearing_after_step_1`: `E       assert 0 == 20`, failing
   `[archived-marker-before-any-request]` / `1 failed, 5 passed, 102 deselected in 27.71s`.
   Restored; compare equal.
2. **Point B** (`consuming_fetch`'s call in `main`). Disarm: R10's own swap (the same argument
   removed from that call). Test `-k appearing_after_step_1`: `E       assert 0 == 20`, failing
   `[archived-marker-at-first-request]` / `1 failed, 5 passed, 102 deselected in 25.65s`.
   Restored; compare equal.

GREEN: `6 passed, 102 deselected in 22.14s`.

### P31R2-WR-04 -- the pre-check catches only its own stop (R06)

1. **The catch.** Disarm: R06's own swap, re-anchored to the scratch-root body:
   `except _StoppedAtFirstFetch:` -> `except BaseException:` in `pre_request_refusal`. Test
   `-k interrupt_during_the_pre_check` (the second HEAD read, the pre-check's, raises
   `KeyboardInterrupt`): `E       Failed: DID NOT RAISE <class 'KeyboardInterrupt'>` (the
   interrupt was read as "checks passed", the record written and the run completed) / `1 failed,
   108 deselected in 7.31s`. Restored; compare equal.

GREEN: `1 passed, 108 deselected in 2.30s`.

### P31R2-IN-01 -- exit 25 prints its detail, never the token

`main` prints `detail: <detail>` after `refusal: RUN_INPUT_REFUSED`, and drops it if it contains
the token. Why it cannot carry the token: `build_run_inputs` is never given the token, and every
`RunInputRefusedError` detail in the module is a string constant, `type(exc).__name__`, or the
profile handler's `f"{type(exc).__name__}: {exc.code}"` (pinned by the AST test); the planted-token
test proves the backstop.

1. **The print.** Disarm: `detail = exc.detail if token not in exc.detail else None` ->
   `detail = None`. Tests `-k detail`: `E         At index 1 diff: 'exit_code: 25' != 'detail: the
   live target contract is not the approved bytes'` (and the three other routes) / `4 failed, 2
   passed, 109 deselected in 1.16s`. Restored; compare equal.
2. **The token backstop.** Disarm: the same line -> `detail = exc.detail`. Test
   `::test_an_input_refusal_detail_carrying_the_token_is_not_printed`: `E         At index 1 diff:
   'detail: planted github_pat_SYNTHETIC0NOT0A0REAL0TOKEN000...' != 'exit_code: 25'` (the
   synthetic token) / `1 failed, 5 passed, 109 deselected in 0.73s`. Restored; compare equal.
3. **P31R2-WR-02's re-raise clause.** Disarm: `except RunInputRefusedError:\n        raise\n`
   removed. Tests `-k detail`: `E         At index 1 diff: 'detail: RunInputRefusedError' !=
   'detail: the live target contract is not the approved bytes'` (`[contract-bytes]`, and
   `[head-read]`) / `2 failed, 4 passed, 109 deselected in 1.46s`. Restored; compare equal.
4. **The detail's construction.** Disarm: `_head_commit`'s
   `RunInputRefusedError(type(exc).__name__)` -> `RunInputRefusedError(str(exc))` (a message).
   Tests `-k detail`: `E         At index 1 diff: 'detail: planted' != 'detail: GitReadError'` and
   `FAILED ...::test_every_input_refusal_detail_is_a_sentence_a_type_name_or_a_code` / `2 failed,
   4 passed, 109 deselected in 0.79s`. Restored; compare equal.

GREEN: `-k "detail or run_input or changed_target_contract or no_exit_path"`: `22 passed, 93
deselected in 21.11s`.

### P31R2-IN-02 -- `_record_line`'s dangling-symlink branch (R17)

The helper is a local copy of `test_demo1b_consumption_record.py::_read_as_a_dangling_symlink`,
not an import, so the pinned test-helper import row does not widen.

1. **The symlink branch.** Disarm: R17's own swap,
   `elif CONSUMPTION_RECORD_PATH.exists() or CONSUMPTION_RECORD_PATH.is_symlink():` ->
   `elif CONSUMPTION_RECORD_PATH.exists():`. Test `-k dangling_symlink_record`:
   `E       assert 'consumption_...(not written)' == 'consumption_... by this run)'` / `1 failed,
   115 deselected in 0.28s`. Restored; compare equal.

GREEN: `1 passed, 115 deselected in 0.78s`.

## Code review fix round 3 (31-REVIEW-3.md, P31R3- findings)

Each disarm below is an exact single-occurrence swap in the tracked file, made by the scratch
helper `fix31c/disarm.py`, which saves a byte copy first; one pytest then runs
(`-p tests.aa4_suite_netblock`), and the helper restores the original bytes and compares them
with the copy ("compare equal" every time). No disarm was an import removal; every failure quoted
is the new test's own assertion or the defect the finding reports.

### P31R3-WR-01 -- a git read that times out on the profile route is exit 25

`build_run_inputs` gains a final `except Exception` after its `RuntimeError` clause: any other
failure on the step-6 route is `RunInputRefusedError` naming its type only. The test reaches
`TimeoutExpired` through `git_reader.subprocess`, so no import row widens. The AST inventory in
`test_every_input_refusal_detail_is_a_sentence_a_type_name_or_a_code` counts the new call
(5 -> 6); the new call is `type(exc).__name__`, which the same test checks.

1. **The `Exception` clause.** Disarm: the whole new clause removed (its four lines). Tests
   `-k timing_out` (HEAD read and profile blob read, both started points):
   `E       subprocess.TimeoutExpired: Command '['git']' timed out after 30 seconds` (x4, raised
   out of `main`, the defect the finding reports) / `4 failed, 116 deselected in 1.09s`.
   Restored; compare equal.

GREEN: `-k "timing_out or detail or run_input or head_read or profile_blob"`: `16 passed, 104
deselected in 2.66s`.

### P31R3-IN-01 -- a scratch root that cannot be made is exit 25

`pre_request_refusal` makes its `TemporaryDirectory` in its own `try`; an `OSError` there is
`RunInputRefusedError` naming its type, and `main`'s step 7 reports it as exit 25 before any
record, dropping the detail if it holds the token (as step 6 does). The tests make
`tempfile.mkdtemp` raise. The AST inventory counts the new call (6 -> 7); it is
`type(exc).__name__`.

1. **The classification in the pre-check.** Disarm: `except OSError as exc:` ->
   `except NotImplementedError as exc:` (the P31R3-IN-01 clause). Test
   `-k scratch_root_that_cannot`: `E       PermissionError: [Errno 13] planted` (raised out of
   `main`, the defect the finding reports) / `1 failed, 120 deselected in 1.16s`. Restored;
   compare equal.
2. **The report at step 7.** Disarm: `except RunInputRefusedError as exc:` -> `except KeyError
   as exc:` (step 7's clause). Same test:
   `E           hayes_verify.demo1b_run.RunInputRefusedError: RUN_INPUT_REFUSED: PermissionError`
   / `1 failed, 120 deselected in 1.20s`. Restored; compare equal.
3. **The token backstop at step 7.** Disarm: `pre_check_detail = None if token in exc.detail else
   exc.detail` -> `pre_check_detail = exc.detail`. Tests `-k scratch_root` (the second test raises
   an `OSError` subclass named by the synthetic token): `E         At index 1 diff: 'detail:
   github_pat_SYNTHETIC0NOT0A0REAL0TOKEN000...' != 'exit_code: 25'` / `1 failed, 1 passed, 120
   deselected in 1.06s`. Restored; compare equal.

GREEN: `-k "scratch_root or every_input_refusal_detail or pre_check or detail or run_input or
appearing or no_exit_path"`: `36 passed, 86 deselected in 55.27s`.

### P31R3-IN-04 -- the pre-check's symlink branch (N03) and ignored cleanup errors (N04)

The symlink case reuses `_reads_as_a_dangling_symlink` (no real symlink is made), applied after
step 3. The cleanup case redirects `tempfile.tempdir` under `tmp_path`, holds a file open in the
scratch root after `assess` returns (probe Q7's method), and removes the directory itself
afterwards, so nothing is left in the system temporary directory.

1. **The `is_symlink()` half (N03).** Disarm: N03's own swap,
   `if real_run_root.exists() or real_run_root.is_symlink():` -> `if real_run_root.exists():`.
   Test `-k symlink_appearing`: `E       AssertionError: assert not True` /
   `E        +  where True = exists()` on `paths.record_path` (the pre-check passed, the record was
   written, and the run's own check then refused with 8 after it) / `1 failed, 123 deselected in
   8.01s`. Restored; compare equal.
2. **`ignore_cleanup_errors` (N04).** Disarm: N04's own swap, `ignore_cleanup_errors=True` ->
   `ignore_cleanup_errors=False`. Test `-k cannot_be_removed`: `E                   PermissionError:
   [WinError 32] The process cannot access the file because it is being used by another process:
   '...\demo1b-pre-check-gklg1r38\held-open'` (the cleanup failure masked the result) / `1
   failed, 123 deselected in 3.51s`. Restored; compare equal.

GREEN: `-k "symlink_appearing or cannot_be_removed or appearing_after_step_3 or pre_check"`: `5
passed, 119 deselected in 19.08s`. `demo1b-pre-check-*` entries in `%TEMP%` after every run: 0.

## Code review fix round 4 (31-REVIEW-4.md, P31R4- findings)

Each disarm below is an exact single-occurrence swap in the tracked source, made by hand edit,
with the file's SHA-256 recorded before (`e9ece7b2...1292`); one pytest then runs
(`-p tests.aa4_suite_netblock`), the swap is reversed by hand edit, and the SHA-256 is re-read
("restored: same SHA-256" every time) and `git diff --quiet -- src` exits 0. No disarm was an import
removal.

### P31R4-WR-01 -- the N04 test, made platform-independent

The held-open file is gone. The `rmtree` that `TemporaryDirectory`'s cleanup calls (reached as
`tempfile._shutil.rmtree`, so the test file's import row does not widen) is patched to report a
plain `OSError(16, "planted")` for the scratch root through the cleanup's own `onexc`, from inside
an `except` block so the cleanup's bare `raise` re-raises it. The patch is restored before the
test removes the directory by hand. Every existing assertion is kept; `failed == [str(roots[0])]`
is added, so the test cannot pass without the planted route firing.

1. **`ignore_cleanup_errors` (N04).** Disarm: `ignore_cleanup_errors=True` ->
   `ignore_cleanup_errors=False`. Test `-k scratch_root_that_cannot_be_removed`:
   `E               OSError: [Errno 16] planted` (raised out of `pre_request_refusal`, the cleanup
   failure masking the result) / `1 failed, 123 deselected in 2.73s`. Restored: same SHA-256.

GREEN: `-k scratch_root_that_cannot_be_removed`: `1 passed, 123 deselected in 4.66s`; `-k
"symlink_appearing or cannot_be_removed or pre_check"`: `5 passed, 119 deselected in 14.54s`.
`demo1b-pre-check-*` entries in `%TEMP%` after every run: 0.

### P31R4-IN-02 -- a stop during step 6 propagates (D02)

New test `test_an_interrupt_during_step_6_propagates_with_no_record`, over `KeyboardInterrupt` and
`SystemExit` raised from the step-6 HEAD read (call 1 of `resolve_head_commit`) at both started
points. It expects the stop to propagate out of `main`, one HEAD read, empty stdout, no record, no
request and no run directory. The existing pre-check interrupt test is unchanged.

1. **The final clause's `Exception` (D02).** Disarm: D02's own swap, `except Exception as exc:` ->
   `except BaseException as exc:` (step 6's final clause, the only such line). Test `-k
   interrupt`: `E       Failed: DID NOT RAISE <class 'KeyboardInterrupt'>` (x2) and `E
   Failed: DID NOT RAISE <class 'SystemExit'>` (x2) (the stop was reported as exit 25) / `4
   failed, 1 passed, 123 deselected in 0.67s`; the one pass is the unchanged pre-check test.
   Restored: same SHA-256.

GREEN: `-k interrupt`: `5 passed, 123 deselected in 3.23s`.

### P31R4-IN-03 -- the final clause names the type that reached it (D04)

New test `test_a_defect_inside_the_profile_gate_is_refused_naming_its_type`, over `AssertionError`
and `TypeError` raised from `profile_gate.approved_profile_refusal` (neither a `RuntimeError`,
`OSError` nor `ValueError`, so each reaches the final clause) at both started points. It expects
one gate call, exit 25, the exact four lines with `detail: <the type's name>`, no record, no
request and no run directory. The existing timeout test is unchanged.

1. **The type-name derivation (D04).** Disarm: D04's own swap in the final clause only,
   `raise RunInputRefusedError(type(exc).__name__) from exc` -> `raise
   RunInputRefusedError("TimeoutExpired") from exc` (applied by an exact-bytes script that asserts
   one occurrence of the clause's comment plus raise). Tests `-k "defect_inside_the_profile_gate
   or timing_out"`: `E         At index 1 diff: 'detail: TimeoutExpired' != 'detail:
   AssertionError'` (x2) and `... != 'detail: TypeError'` (x2) / `4 failed, 4 passed, 124
   deselected in 0.95s`; the four passes are the timeout test, which D04 cannot kill. Restored:
   same SHA-256.

GREEN: same selection: `8 passed, 124 deselected in 1.94s`.

## 31-05 Task 1 -- the gate is reached and not performed

Measured by the orchestrator in the main session on 2026-10-01, at HEAD = K =
`bed4e5075d7cc294c816dd9fd52c844e3cabd0b7` (no executor subagent was used for this task).

1. No pytest process was running beforehand (`ps -W | grep -i venv | grep -ic "pytho[n]"` printed
   `0`). The four files were run one at a time with `-q -p tests.aa4_suite_netblock`, each with a
   scratchpad log. Final lines, verbatim:
   - `tests/test_demo1b_go_no_go_gate_record.py`: `19 passed in 0.31s`
   - `tests/test_demo1b_consumption_record.py`: `23 passed in 2.73s`
   - `tests/test_demo1b_run.py`: `132 passed in 224.86s (0:03:44)`
   - `tests/test_lint_line_length_regression.py`: `8 passed in 2.78s`

   **Disclosed count deviation.** The plan pre-registered `15 passed` and `43 passed` for the
   second and third files. Those figures date from 31-04. The review-fix rounds 1-4
   (`31-REVIEW-FIX.md` .. `31-REVIEW-FIX-4.md`) added tests to both files, so the counts are now 23
   and 132. All of them pass, and no test failed.
2. The unruled-state command printed, verbatim, and exited 0:
   `(['RULING_SECTION_NOT_YET_RULED: 1', 'RULING_SECTION_NOT_YET_RULED: 2', 'RULING_SECTION_NOT_YET_RULED: 3'], [('GO_NO_GO', None), ('ID_LOOKUP', None), ('STARTED', None)], [None, None, None], None)`
3. K = `bed4e5075d7cc294c816dd9fd52c844e3cabd0b7`. `git show --name-status --format=` on K lists
   exactly `M	.planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-GO-NO-GO-PACKET.md`.
   The packet's `NOT YET RUN BY THE ORCHESTRATOR` count is `0`. T =
   `3c1e38f7bab3bf9f078b62021f8e5e8b3f0b0552`, and `git rev-list --count "$K..$T"` printed `0`.
   (The first attempt used a mistyped abbreviation of K and failed with `fatal: ambiguous
   argument`. Steps 3 and 4 were re-run with the full SHA, and those figures are the ones recorded
   here.)
4. `git diff --quiet "$K" HEAD -- src tests schemas docs <packet> <record>` printed `EXIT=0`.
   P31-H9 printed `EXIT=0`, `EXIT=0` and `EXIT=0`, and the modified-test list contains only
   `tests/test_demo1a_profile_boundaries.py` and `tests/test_demo1b_phase30_governance.py`.
5. `test -e .planning/v4.1-DEMO1B-CONSUMPTION.json`, `test -e .planning/v4.1-MILESTONE-AUDIT.md`
   and `test -e evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698` each printed `EXIT=1`.
   `git status --porcelain --untracked-files=all -- evidence | wc -l` printed `0`, and porcelain
   is `265`.
6. The items, in order: GO_NO_GO, STARTED, ID_LOOKUP. None has been asked and none has been ruled.

## 31-06 Task 1 -- the ruled line

Performed by the orchestrator in the main session on 2026-10-01, at the developer's instruction
"go ahead with 31-06".

- `ruled_selection` over the record at R = `7e0c5e413e7c4ef4ac3e904ef98ee98348c2ec0f` returned
  `[('GO_NO_GO', 'Go'), ('ID_LOOKUP', 'Within amendment'), ('STARTED', 'Before any request')]`.
  That is a Go with a pre-built point, so the plan proceeds.
- RED, before the edit (`tests/test_demo1b_go_no_go_gate_record.py`):
  `FAILED tests/test_demo1b_go_no_go_gate_record.py::test_the_started_point_is_the_ruled_value` and
  `1 failed, 18 passed in 0.50s`.
- The diff (`1	1	src/hayes_verify/demo1b_run.py`, 0 CR bytes):
  ```
  -STARTED_POINT: Final[str | None] = None
  +STARTED_POINT: Final[str | None] = STARTED_BEFORE_ANY_REQUEST
  ```
- GREEN: the gate file printed `19 passed in 0.54s`. Then, one process at a time in the background:
  - `tests/test_demo1b_run.py`: `132 passed in 231.04s (0:03:51)`
  - `tests/test_demo1b_consumption_record.py`: `23 passed in 7.47s`
  - `tests/test_lint_line_length_regression.py`: `8 passed in 6.46s`

  `ruff check src/hayes_verify/demo1b_run.py`: `All checks passed!`. The plan's figures of 43 and
  15 predate review rounds 1-4; the same count deviation is disclosed in § 31-05 Task 1.
- `test -e .planning/v4.1-DEMO1B-CONSUMPTION.json` printed `EXIT=1`. Nothing is consumed, and no
  run has started.

## 31-06 Task 2 -- the developer's run

The developer started the run on 2026-10-01 with the `!` prefix in the main session. No agent ran
the command, read or set the credential, or opened a connection. The developer's output, verbatim
(stderr was empty):

```
exit_code: 0
package: evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/package.json
package_sha256: 7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e
consumption_record: .planning/v4.1-DEMO1B-CONSUMPTION.json (written)
```

- Before the commit: `test -f .planning/v4.1-DEMO1B-CONSUMPTION.json` printed `EXIT=0`, the file
  parsed as JSON, and the plan's token one-liner over it printed `0`. HEAD was still
  `016d0e73d8e6e69054dd2dc7c1e4c0b89b0d2e54`, the index was empty, and porcelain read `266`
  (the baseline 265 plus the untracked record).
- The record was committed alone, by hand, at `a0117dfbeb998b9ab98c88c49b53ba5a0414d120`.
  `git show --name-status --format= HEAD` listed exactly
  `A	.planning/v4.1-DEMO1B-CONSUMPTION.json`. Porcelain returned to `265`. Nothing under
  `evidence/` was staged.
- The record reads `started_at_utc` `2026-10-01T22:22:30Z` and `started_point`
  `BEFORE_ANY_REQUEST`. The one-run authorization is consumed.

## 31-06 Task 3 -- post-run inspection

Performed by the orchestrator in the main session on 2026-10-01, by file inspection only: no
network, no run, no replay, and no write under `evidence/`. Every line below is the command's own
output.

1. The record (the plan's verify one-liner) printed
   `('DEMO1B_ONE_RUN_AUTHORIZATION_CONSUMPTION', 1147623580, '42aa362c76980a934fbaa470e603b48c7ef4b0b7', True, True, 'evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698', 'e92a5c7ad69653a36d3b977fa19e79033edbba5c')`
   and `EXIT=0`.
2. Exactly one package: `ls -A evidence/demo1a_runs | wc -l` printed `1`; `ls -A evidence/demo1a_runs`
   printed `demo1b-riskmvp-42aa362c7698`; `test -f .../package.json` printed `EXIT=0`;
   `sha256sum` printed `7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`, equal to
   the developer's printed `package_sha256:`.
3. Sealed and schema-valid, offline. The one-liner printed
   `DEMO1B_LIVE_ASSESSMENT_PACKAGE [] {'AUTHORITY_GAP': 0, 'FAIL': 0, 'HUMAN_REVIEW_REQUIRED': 0, 'NOT_APPLICABLE': 0, 'PASS': 0, 'UNSUPPORTED': 21} NO_CONTROL_RESOLVED`.
   Recorded, not judged: acceptance is Phase 32's.
4. Gitignored, untracked, unpromoted: `git check-ignore -q .../package.json` printed `EXIT=0`;
   `git ls-files evidence | wc -l` printed `0`;
   `git status --porcelain --untracked-files=all -- evidence | wc -l` printed `0`.
5. No token: a one-liner over the record and every file under the run directory (26 files: the
   record, `package.json`, and `retained_responses/RESP-0001..RESP-0012` as a `.json` and a `.body`
   each) for `github_pat_[A-Za-z0-9_]{20,}` and `ghp_[A-Za-z0-9]{20,}` printed `0`.
6. The ruled paths, by whether a package evidence record's `source` ends with `:` plus the path:
   ```
   README.md True
   SECURITY.md False
   CODEOWNERS False
   .github/workflows/ci.yml True
   ```
   The package's five evidence records, as written:
   ```
   EV-0001 EMS_REPOSITORY_EVIDENCE LIVE_GITHUB_COMMIT_TREE_BLOB_READ    ...@42aa362c76980a934fbaa470e603b48c7ef4b0b7:.github/workflows/ci.yml
   EV-0002 EMS_REPOSITORY_EVIDENCE LIVE_GITHUB_COMMIT_TREE_BLOB_READ    ...@42aa362c76980a934fbaa470e603b48c7ef4b0b7:README.md
   EV-1001 EMS_PLATFORM_EVIDENCE   LIVE_GITHUB_REPOSITORY_METADATA_READ live_github_api:oscarmackjr-twg/RiskMVP:repository_metadata
   EV-1002 EMS_PLATFORM_EVIDENCE   LIVE_GITHUB_WORKFLOW_BLOB_READ       ...@42aa362c76980a934fbaa470e603b48c7ef4b0b7:.github/workflows/ci.yml
   EV-1003 EMS_PLATFORM_EVIDENCE   LIVE_GITHUB_WORKFLOW_BLOB_READ       ...@42aa362c76980a934fbaa470e603b48c7ef4b0b7:.github/workflows/deploy.yml
   ```
   (`...` stands for the prefix `live_github_api:oscarmackjr-twg/RiskMVP`.) Recorded, not judged.
   Two observations, neither a finding of this task:
   - `SECURITY.md` and `CODEOWNERS` have no evidence record. Under 31-03 § Absent evidence paths
     that is the expected shape of a file the tree does not list. This inspection did not open the
     retained tree listing to confirm absence.
   - `EV-1003` is a workflow file, `.github/workflows/deploy.yml`, that is not one of the four
     ruled acquisition paths. It was read by the platform provider (`LIVE_GITHUB_WORKFLOW_BLOB_READ`,
     D30-04, EMS-CTRL-042), not the repository provider. The packet's preflight table has no row
     with an `EV-1003`, because the synthetic corpus has one workflow file. Whether this needs
     anything is put to the developer; it is not decided here.
7. With the real record present: `tests/test_demo1b_consumption_record.py` printed
   `23 passed in 2.56s` (EXIT=0) and `tests/test_demo1b_go_no_go_gate_record.py` printed
   `19 passed in 0.63s` (EXIT=0), one process at a time. The plan's figure of 15 predates review
   rounds 1-4; the same count deviation is disclosed in § 31-05 Task 1 and § 31-06 Task 1.

After the inspection, porcelain read `265` and
`git status --porcelain --untracked-files=all -- evidence | wc -l` read `0`.

## 31-06 follow-up -- the three open observations, by inspection of the retained responses

Performed by the orchestrator in the main session on 2026-10-01, at the developer's instruction
"close phase 31 and read deploy.yml". Local file inspection only, under the run directory's
`retained_responses/`: no network, no run, no replay, no write under `evidence/`.

1. **The 12 retained responses.** Every one is `GET`, status `200`, `error` `None`, to
   `https://api.github.com/repos/oscarmackjr-twg/RiskMVP` or a path beneath it:
   - `RESP-0001..0003`: repository, commit `42aa362c...`, tree `c9650507...?recursive=1` (the
     target resolver).
   - `RESP-0004..0007`: commit, tree, blob `5efd3970...`, blob `ed4e79f1...` (the repository
     provider: `.github/workflows/ci.yml` and `README.md`).
   - `RESP-0008..0012`: repository, commit, tree, blob `5efd3970...`, blob `8446cea6...` (the
     platform provider: repository metadata, `ci.yml`, `deploy.yml`).
   So 3 + 4 + 5 = 12. The preflight's 13-GET row is 3 + 6 + 4 (four ruled files, one workflow
   file); this run had two ruled files and two workflow files.
2. **`SECURITY.md` and `CODEOWNERS` are absent from the tree.** The retained tree listing
   (`RESP-0003.body`) has 488 entries and `truncated` `False`. `README.md` and
   `.github/workflows/ci.yml` are listed as blobs. `SECURITY.md`, `CODEOWNERS`,
   `.github/CODEOWNERS` and `docs/CODEOWNERS` are not listed. Under `.github` the tree lists
   exactly `.github`, `.github/workflows`, `.github/workflows/README.md`,
   `.github/workflows/ci.yml` and `.github/workflows/deploy.yml`.
3. **Why `deploy.yml` was read.** `src/hayes_verify/demo1b_live_platform_evidence_provider.py`
   reads every blob directly under `.github/workflows/` whose name ends `.yml` or `.yaml`
   (`_is_workflow_blob_path`, gated by
   `test_only_workflow_yaml_files_directly_under_the_workflows_directory_are_read`), for
   EMS-CTRL-042 under D30-04 ("The `.github/workflows/*` files at the pinned SHA"). It is separate
   from the repository provider's four ruled acquisition paths (start ruling Q6). The tree lists two
   such files, so the provider read two. `.github/workflows/README.md` was not read.
4. **The retained `deploy.yml` blob** (`RESP-0012.body`): blob sha
   `8446cea6ed0993c500c34a1ccad4d029c1f7372b`, 5946 bytes; the decoded content hashes to that git
   blob sha, and its sha256 `d5ad20064cdb78b189924d7eb4ac9865d6b14f6bc1aebf5e9d0bcbaa019f2520`
   equals `EV-1003`'s `content_sha256`. It is a GitHub Actions workflow named
   `Deploy to AWS ECS` (triggers: push to `main`, `workflow_dispatch`; jobs `build-and-push` and
   `deploy-ecs`). It refers to secrets only by name (`${{ secrets.AWS_REGION }}`,
   `${{ secrets.ECR_REGISTRY }}`, `${{ secrets.AWS_ROLE_ARN }}`) and holds no secret value. The
   content stays under `evidence/`, gitignored and uncommitted; it is not reproduced here.

**Disclosure gap, recorded and not decided.** `31-GO-NO-GO-PACKET.md` § Command lists the four
acquisition paths and § Token says `Contents: read` covers "the workflow file (EMS-CTRL-042,
D30-04)", in the singular. Neither says that the platform provider reads every workflow file the
tree lists. The read was a GET against the one permitted repository, under the D30-04 design and
its named test. Whether the packet's wording matters to the go ruling is the developer's question.

## 31-06 follow-up -- developer ruling on the packet's workflow-file wording

**What was put to the developer** (the orchestrator's message in the main session, 2026-10-01,
verbatim): "The go/no-go packet listed the four acquisition paths and said `Contents: read` covers
"the workflow file", singular. It did not say the platform provider reads every workflow file the
tree lists. The read stayed within the one permitted repository and was read-only. Whether the
wording matters to your Go ruling is your call; I have recorded it as not decided."

**Developer ruling (typed in the main session, 2026-10-01, verbatim):**

> the wording doesn't matter to my Go ruling, record that

**Provenance:** typed by the developer in the main session in reply to the message above; not
asked through AskUserQuestion and not relayed through any subagent.

**What this covers, and what it does not.** It covers the disclosure gap recorded in the section
above: the packet's wording about workflow files, as it bears on the GO_NO_GO ruling. It does not
edit or re-rule `31-CHECKPOINT-GO-NO-GO-GATE.md`, which stands as committed at `7e0c5e413e`. It is
not an acceptance of the run's result (Phase 32), and it rules nothing about any other finding.

## Phase 31 close -- the first full suite after the run

Run by the orchestrator at commit `1c60e6c2e3a112cc644a63217fa147e269a8675e`, 2026-10-01T22:29:39Z
to 2026-10-02T00:07:20Z, one background process, no commit and no tree write during it:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`, `EXIT=1`. Final line
verbatim:

```
18 failed, 4853 passed, 1 skipped in 5858.91s (1:37:38)
```

Six of the eighteen are the known six (DI-26-01, DI-26-02, DI-28-SUITE-01's four), unchanged from
the K step at `2dd38c6edd`. The other twelve are new, and each fails on an assertion that an
artifact of the developer's authorized run is absent:

```
FAILED tests/test_aa4_run_record_sink.py::test_sink_refuses_paths_outside_its_root[AA4-RUN-../escape-RUN_ID_MALFORMED]
FAILED tests/test_aa4_run_record_sink.py::test_sink_refuses_paths_outside_its_root[AA4-RUN-../../pyproject-RUN_ID_MALFORMED]
FAILED tests/test_aa4_run_record_sink.py::test_sink_refuses_paths_outside_its_root[AA4-RUN-a/b-RUN_ID_MALFORMED]
FAILED tests/test_aa4_run_record_sink.py::test_sink_refuses_paths_outside_its_root[AA4-RUN-a\\b-RUN_ID_MALFORMED]
FAILED tests/test_aa4_run_record_sink.py::test_sink_refuses_paths_outside_its_root[C:\\Users\\escape\\AA4-RUN-x-RUN_ID_MALFORMED]
FAILED tests/test_aa4_run_record_sink.py::test_sink_refuses_paths_outside_its_root[-RUN_ID_MALFORMED]
FAILED tests/test_aa4_run_record_sink.py::test_sink_refuses_paths_outside_its_root[42-RUN_ID_MALFORMED]
FAILED tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
FAILED tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces
FAILED tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify
FAILED tests/test_demo1b_run.py::test_main_runs_the_full_pipeline_and_consumes_only_the_redirected_record[before-any-request]
FAILED tests/test_demo1b_run.py::test_main_runs_the_full_pipeline_and_consumes_only_the_redirected_record[at-first-request]
```

The failing assertions, read from the suite output:

- `tests/test_aa4_run_record_sink.py:127`, seven parametrized cases:
  `assert Path("evidence").exists() is False`.
- `tests/test_demo1a_certification_gate_record.py:1549`: `assert not (REPO_ROOT / path).exists(), path`
  with `path` `evidence/demo1a_runs`, one of the certifying replay's `removed_paths`.
- `tests/test_demo1a_certification_replay.py:315` and `:448`:
  `assert (REPO_ROOT / "evidence").exists() is False`.
- `tests/test_demo1b_run.py:1661`, both started points: `assert real_record_before is None`, where
  the value is the bytes of the real `.planning/v4.1-DEMO1B-CONSUMPTION.json`.

Each was written when no `evidence/` directory and no real consumption record existed (Phase 27
hazard H11: "`evidence/` must be absent at every plan's start and end"). The Scope amendment puts
the one package under `evidence/demo1a_runs/`, and D31-01 commits the record, so both now exist by
design. No Phase 31 plan or research file names any of these four test files' failing tests, so
none predicted the twelve.

Not fixed here. Every fix changes an existing assertion, and
`tests/test_demo1a_certification_replay.py` is a digested path of
`docs/demo1a/DEMO_1A_CERTIFICATION.json`, so editing it bears on the DEMO-1A certification. The
question goes to the developer.

## DI-31-SUITE-01 -- developer ruling on the twelve absence-assertion failures

Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-01 (local date; the
suite ended 2026-10-02T00:07:20Z); not relayed through any subagent. Recorded verbatim.

**Question as asked:** The suite at 1c60e6c2e3 has 12 new failures, all assertions that evidence/ or the real consumption record is absent (7 in test_aa4_run_record_sink.py, 2 in test_demo1b_run.py, 3 in the DEMO-1A certification tests). Both now exist by design. Fixing any of them changes an existing assertion, and test_demo1a_certification_replay.py is a digested path of the DEMO-1A certification. How should Phase 31 treat the twelve?

**Options offered, in order, with the description shown beside each:**

1. `Fix 9, carry 3 (Recommended)` -- Narrow the 9 assertions in test_aa4_run_record_sink.py and test_demo1b_run.py to allow exactly the one authorized run directory and the committed record, unchanged before and after. Carry the 3 DEMO-1A certification failures as disclosed; no certified file is edited. Needs a gap plan, review and another ~1.6 h suite.
2. `Carry all 12` -- Edit no test. Record the twelve as a disclosed consequence of the authorized run; the known set becomes 18 while the package is on disk. Phase 31 closes on verifier and security audit with the suite red in those tests.
3. `Fix all 12` -- Narrow all twelve assertions, including the DEMO-1A certification tests. That edits a certification-digested file, so DEMO-1A needs re-certification (the R27-01 pattern) inside v4.1.
4. `Stop here` -- Make no change and do not close Phase 31 now. The ledger already records the suite result; you decide later.

### Developer Ruling

**Option selected (verbatim):** "Fix 9, carry 3 (Recommended)"

**Free-text notes (verbatim):** none

**What this covers, and what it does not.** It authorises changing the failing assertions at
`tests/test_aa4_run_record_sink.py:127` and `tests/test_demo1b_run.py:1661` and `:1689`, within the
shape the option names. It authorises no edit to `tests/test_demo1a_certification_replay.py`,
`tests/test_demo1a_certification_gate_record.py` or any other certified file; their three failures
are carried as disclosed. The option was labelled "(Recommended)" by the orchestrator, and that
label is part of what the developer saw.

## DI-31-SUITE-01 -- the nine narrowed assertions (RED, GREEN, disarm)

Performed by the orchestrator in the main session under the developer's ruling "Fix 9, carry 3
(Recommended)" (`b4e853cb38`). Two test files changed; no source file, no schema, no certified
file. Fix commit: the commit before this ledger commit.

**RED** (the suite at `1c60e6c2e3`, § Phase 31 close): the seven
`test_sink_refuses_paths_outside_its_root` cases and both
`test_main_runs_the_full_pipeline_and_consumes_only_the_redirected_record` cases failed.

**The change.**

- `tests/test_aa4_run_record_sink.py` (`89` added, `2` removed): the line
  `assert Path("evidence").exists() is False` became two assertions, that
  `_unauthorized_evidence_entries(Path("evidence")) == []` and that
  `_evidence_tree_state(Path("evidence"))` equals its value taken before the sink call. The only
  entries allowed under `evidence/` are `demo1a_runs`, `demo1a_runs/demo1b-riskmvp-42aa362c7698`
  and paths beneath the latter. An absent `evidence/` still passes. New control test:
  `test_the_real_evidence_check_reports_everything_but_the_authorized_run`.
- `tests/test_demo1b_run.py` (`38` added, `3` removed): `assert real_record_before is None` and
  `assert not _REAL_RECORD_PATH.exists()` each became
  `assert _is_absent_or_the_authorized_record(...)`: the real record is absent, or its sha256 is
  `5804471d90df0c979951f5487a355e69dbd885b4b38f9ba3f4d761d0ec803dec`. The existing before/after
  equality is unchanged. New control test:
  `test_the_real_record_check_accepts_only_absence_or_the_authorized_bytes`, which also reads the
  blob at `a0117dfbeb998b9ab98c88c49b53ba5a0414d120` through the governed git reader and asserts it
  hashes to the pin.

**GREEN.** `tests/test_aa4_run_record_sink.py`: `20 passed in 15.34s` (19 before, plus the
control). `tests/test_demo1b_run.py`: `133 passed in 231.76s (0:03:51)` (132 before, plus the
control). Then, in one process: the line-length regression gate, the seven `tests/test_aa4_suite_*`
governance files, `tests/test_aa4_run_orchestration_purity.py`,
`tests/test_demo1b_consumption_record.py`, `tests/test_demo1b_go_no_go_gate_record.py` and
`tests/test_demo1a_profile_boundaries.py`: `245 passed in 22.25s`. `ruff check` on the two files:
`All checks passed!`. Both files have 0 CR bytes.

**Disarm and restore.** Eight mutants, one at a time, each written into the test file, run once,
and the file's original bytes restored (sha256 before and after equal: sink
`58dc3458f673ef82af48427bfab3e04ecea2916890acde82026441a91b7d159a`, run
`46c026caf2174671a7305cacc6f10f07449823e15e5dba45891c72fc19128170`). Every mutant failed a test:

```
S1 unauthorized entry not reported: exit 1; 1 failed, 19 passed in 0.72s
    FAILED test_the_real_evidence_check_reports_everything_but_the_authorized_run
S2 prefix match without the separator: exit 1; 1 failed, 19 passed in 0.58s
    FAILED test_the_real_evidence_check_reports_everything_but_the_authorized_run
S3 a file where an authorized directory belongs is accepted: exit 1; 1 failed, 19 passed in 1.30s
    FAILED test_the_real_evidence_check_reports_everything_but_the_authorized_run
S4 a non-directory root reads as absent: exit 1; 1 failed, 19 passed in 0.47s
    FAILED test_the_real_evidence_check_reports_everything_but_the_authorized_run
S5 the state ignores file bytes: exit 1; 1 failed, 19 passed in 0.36s
    FAILED test_the_real_evidence_check_reports_everything_but_the_authorized_run
R1 the record predicate accepts anything: exit 1; 1 failed, 2 passed, 130 deselected in 14.97s
    FAILED test_the_real_record_check_accepts_only_absence_or_the_authorized_bytes
R2 the pinned digest is another value: exit 1; 3 failed, 130 deselected in 0.62s
    FAILED test_main_runs_the_full_pipeline_and_consumes_only_the_redirected_record
    FAILED test_the_real_record_check_accepts_only_absence_or_the_authorized_bytes
R3 the predicate rejects absence only by digest (absence arm removed): exit 1; 1 failed, 2 passed, 130 deselected in 12.87s
    FAILED test_the_real_record_check_accepts_only_absence_or_the_authorized_bytes
```

**Limits, disclosed.**

- No mutant plants a stray under the real `evidence/`: no agent writes there. The real-tree
  assertions are proved to fire only through the controls, which apply the same helpers to a
  `tmp_path` tree.
- The before/after equality in the sink test cannot be disarmed without changing the real tree, so
  it has no mutant of its own; S5 shows the state it compares is byte-sensitive.
- **Carried, not fixed (the ruling):**
  `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`,
  `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`
  and `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify`
  fail while `evidence/` exists. No certified file was edited.

## Phase 31 close -- the second full suite, after the DI-31-SUITE-01 fixes

Run by the orchestrator at commit `f0712c56ef31f8d01e07e602bca3d25ed6100bdb`,
2026-10-02T01:09:53Z to 2026-10-02T02:49:43Z, one background process, no commit and no tree write
during it: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`, `EXIT=1`. Final
line verbatim:

```
9 failed, 4866 passed, 1 skipped in 5988.56s (1:39:48)
```

Pre-registered by the orchestrator before the run: nine failures, the known six plus the three
carried DEMO-1A certification tests. The nine, verbatim:

```
FAILED tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
FAILED tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces
FAILED tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify
FAILED tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
FAILED tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
FAILED tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
FAILED tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
```

The first three are the carried three (DI-31-SUITE-01, the developer's ruling). The other six are
DI-26-01, DI-26-02 and DI-28-SUITE-01's four, unchanged. The passed count is 4853 + 9 (the nine
narrowed assertions) + 4 (the new control tests) = 4866.

After the run: HEAD unchanged, porcelain `265`,
`git status --porcelain --untracked-files=all -- evidence | wc -l` `0`, and the package still
hashes to `7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`.

Review rounds 5 and 6 (`31-REVIEW-5.md`, `31-REVIEW-6.md`): 0 Critical in each. Round 6 was
written outside the repository while this suite ran and copied in afterwards; it confirms the
eight round-5 fixes closed and finds one Warning (P31R6-WR-01, a control gap) and five Info.

## P31R5-WR-07 / P31R6-IN-05 -- developer ruling on the record check

**What was put to the developer** (the orchestrator's message in the main session, verbatim): "the
reviewer notes I tightened the record check to reject a deleted record without a separate ruling
from you, although round 5 had flagged it as your call. Both the reviewer and I read it as inside
your ruling's wording ("exactly … the committed record"). If you want absence accepted again, say
so and I'll revert that part."

**Developer ruling (typed in the main session, verbatim):**

> keep the record check tight, keep going

**Provenance:** typed by the developer in the main session in reply to the message above; not asked
through AskUserQuestion and not relayed through any subagent.

**What this covers, and what it does not.** It covers `_is_the_authorized_record` in
`tests/test_demo1b_run.py` as committed at `dc86b7c134`: the real record must be present and hash
to the pin, and absence is rejected. It rules nothing about P31R5-WR-06 (the CRLF checkout state,
carried) or any other finding.

## DI-31-SEC-01 -- developer ruling on the T-31-05 / T-31-06 residual

Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-01 (local date);
not relayed through any subagent. Recorded verbatim.

**Background.** The security audit (`31-SECURITY.md`, written after this ledger entry) left T-31-05
open: the real-record sweep saw a real path only as a call argument. The sweep was widened at
`8c80d7da95` (rules e-h) and `7fb7863ce4` (rule i). The re-audit reported every ordinary form
caught and listed a residual of dynamic or contrived routes.

**Question as asked:** The security audit closes threat rows T-31-05 and T-31-06 for every ordinary form, after the sweep was widened (8c80d7da95, 7fb7863ce4). What remains are dynamic or contrived routes a source sweep cannot settle: aliasing the run module (m = demo1b_run; m.main()), vars()/__dict__/sys.modules/importlib, exec/eval, string-built runpy, a path rebuilt from fragments or a glob over .planning, a helper redefined under an allow-listed name, and a test file placed in a subdirectory of tests/. Backstops today: any start refuses while the record exists, and the record's bytes are pinned by sha256 and tracked in git. How should Phase 31 treat this residual?

**Options offered, in order, with the description shown beside each:**

1. `Accept as documented limit` -- Record the listed routes as an accepted, documented limit of T-31-05 and T-31-06 (the Phase 30 T-30-03 pattern). No further test change. The security report closes 61 of 61 with this acceptance named in it.
2. `Fix further` -- Keep hardening the sweep against the listed routes (module aliasing, recursive tests/ surface, fragment-built paths) before closing. Each round needs its own controls and re-audit, and some routes (exec/eval) cannot be closed by any static sweep.
3. `Leave open, stop` -- Record the residual as not ruled. The security report stays open on these two rows and Phase 31 is not closed now.

### Developer Ruling

**Option selected (verbatim):** "Fix further"

**Free-text notes (verbatim):** none

**What this covers, and what it does not.** It directs further hardening of the sweep against the
listed routes. It accepts nothing: whatever remains after the hardening is not accepted by this
ruling and returns to the developer.

## DI-31-SEC-02 -- developer ruling on how T-31-05 and T-31-06 close

Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-02; not relayed
through any subagent. Recorded verbatim.

**Background.** Under DI-31-SEC-01 ("Fix further") the sweep was hardened in two further commits
(`31c7105844`, rules j-q; `82baa65e4c`, rules r-x). Re-audit 3 of `31-SECURITY.md` found everything
earlier listed closed, seven new forms inside the round-3 rules (N1-N7), nine irreducible classes
(B1-B9), and judged the rounds converged for accidental forms and not converging for "any form a
cheap rule could close".

**Question as asked:** Re-audit 3 of T-31-05/T-31-06 (HEAD 82baa65e4c): everything previously listed is closed, 167 of my mutants and 747 of the auditor's 784 are killed, and the sweep reads clean. But the auditor found 7 new deliberate-author forms inside the round-3 rules (one mildly plausible: importing a test module as tests.test_demo1b_run) and judges that the rounds have converged for accidental forms but will NOT converge for 'any form a cheap rule could close' - each rule set's exemptions become the next round's surface. Nine irreducible classes (B1-B9: names built at run time, globs over .planning or evidence, code outside tests/, object-graph access, value flow from a permitted use) pass every rule. How should Phase 31 close these two rows?

**Options offered, in order, with the description shown beside each:**

1. `Close on accidental forms (Recommended)` -- I fix the one mildly plausible form (N1) and the four control gaps the auditor's mutants exposed, with one more mutation run. The rows then close for accidental forms, and you accept the deliberate-author residual: N2-N7 and B1-B9, named in the security report. Backstops stay: any start refuses, the record is sha-pinned and tracked, the evidence tree is digest-pinned.
2. `Another sweep round` -- I write rules for all seven new forms (N1-N7) plus the control gaps and send it for re-audit 4. The auditor expects that round to expose comparable new forms again. The rows stay open until a round finds none, or you rule otherwise.
3. `Build a run-time guard` -- Keep both rows open and add a control that does not depend on source shape: a session-level check that the record, markers and run directory are byte-identical before and after the whole test session. Needs a gap plan with its own threat rows, review and a full suite; it would also cover the untracked package.
4. `Leave open, stop` -- Record re-audit 3 as it stands (2 rows open, status draft) and do not close Phase 31 now.

### Developer Ruling

**Option selected (verbatim):** "Close on accidental forms (Recommended)"

**Free-text notes (verbatim):** none

**What this covers, and what it does not.** It accepts, for T-31-05 and T-31-06, the residual the
option names: the forms N2-N7 and the classes B1-B9 as `31-SECURITY.md` re-audit 3 states them,
once N1 and the four control gaps are fixed. It accepts nothing else: no other threat row, and no
form found later that is not in those lists. The option was labelled "(Recommended)" by the
orchestrator, and that label is part of what the developer saw. The figures in the question
("167 of my mutants", "747 of the auditor's 784") are the orchestrator's and the auditor's own
reports.

## Phase 31 close -- verification, the security audit, and the stopped third suite

**Verification.** `31-VERIFICATION.md` (`f711b7eeab`), written by the verifier at `c60b083310`:
passed, 4/4 roadmap criteria, 4/4 ONERUN requirements, 37/37 plan must-haves with one qualified
(31-04's "DEMO-1A certification green" holds only under the DI-31-SUITE-01 carry). ONERUN-01..04
were ticked by hand before it, at `c60b083310`. Every test change listed below came after that
report; it was not re-run.

**Security audit.** `31-SECURITY.md`, written by the auditor outside the repository and copied in
by the orchestrator. First audit at `c60b083310`: 60 of 61 rows closed, T-31-05 open (the
real-record sweep saw a real path only as a call argument). The sweep, all in
`tests/test_demo1b_consumption_record.py`, was then widened in six commits, each re-audited:

| Commit | What | Re-audit |
|---|---|---|
| `8c80d7da95` | rules (e)-(h): pathlib method forms, captures, imports from the run module | 1: ordinary forms closed; residual listed |
| `7fb7863ce4` | rule (i): the `RUN_COMMAND` constant | 2 |
| `31c7105844` | `_indirect_reach_problems`, rules (j)-(q); recursive surface (DI-31-SEC-01 "Fix further") | 2: nine cheap-rule forms (A1-A9) |
| `82baa65e4c` | `_binding_reach_problems`, rules (r)-(x); pins asserted against the tree | 3: seven new forms (N1-N7), nine irreducible classes (B1-B9); judged not converging |
| `a7627edc95` | N1 and four control gaps (DI-31-SEC-02 "Close on accidental forms (Recommended)") | 4: final |

Final state, re-audit 4 at `a7627edc95`: `status: verified`, 61 of 61 closed (53 mitigate, 8
accept), `threats_open: 0`. T-31-05 and T-31-06 are closed for accidental forms; the residual N2-N7
and B1-B9 is accepted by the developer under DI-31-SEC-02 (`66da9de60e`), not by any agent.

**Not covered by any ruling.** Re-audit 4 found one form outside the ruled lists: `import tests`
followed by `tests.test_demo1b_run._REAL_RECORD_PATH.unlink()`. The auditor judges it deliberate,
not accidental-plausible, and not functional at HEAD (it raises `AttributeError`). A cheap rule
exists. It is neither fixed nor accepted.

**Mutation evidence.** The orchestrator's exhaustive on-disk disarm over the three helpers and
every pinned set (each `problems.append` silenced, each single-line `and`/`or` condition deleted,
each quoted set member removed), last run before `a7627edc95`: `mutants: 167`,
`killed: 167 survivors: 0 not run: 0`, the file's sha256 equal to the pre-run backup
(`9dcf05aa92aebd8d907476f34886b2a696feb257de1d68263a1430006b05713e`). One control string was
shortened for line length after that run. The auditor's own in-memory runs: 747 of 784 killed at
`82baa65e4c` (re-audit 3), 45 of 49 targeted at `a7627edc95` (re-audit 4), the survivors classed
by the auditor as equivalent, stricter or failing closed.

**Incident, disclosed.** An earlier 170-mutant run was stopped by the harness at its two-hour
limit in the middle of a mutant, so its restore never ran, and one `problems.append` (rule (t),
the fixture's name assigned to) was left replaced by `pass` in the working tree. The file still
passed lint and its own tests. It was found by reconstructing the last printed sha256, restored by
hand, and re-verified equal to that digest before any commit. The harness now backs the file up
first and stops on its own time budget. No commit carries the mutant: re-audits 3 and 4 each
confirm every rule letter a-x has a live report and no helper holds a `pass`.

**The third full suite was started and stopped; Phase 31 has no full-suite result at HEAD.**
Started by the orchestrator at `a7627edc9502c3bebaf270d1d0d29932aacaeee9`, 2026-10-02T12:16:40Z,
while the auditor's in-memory probes for re-audit 4 were running in the same worktree (python
processes, no pytest). At about 32% the progress output showed six failures that the second suite
(`f0712c56ef`) did not have. The orchestrator stopped the run to identify them. By collection
order (4879 collected) they are:

```
tests/test_demo0_runtime_gap_matrix.py::test_the_matrix_is_reproducible_and_deterministically_ordered
tests/test_demo0_runtime_gap_matrix.py::test_published_candidate_separation_holds_across_the_derived_aa4_surface
tests/test_demo0_runtime_gap_matrix.py::test_published_candidate_surface_pin_fails_on_drift_in_both_directions
tests/test_demo0_runtime_gap_matrix.py::test_published_candidate_separation_is_not_vacuous
tests/test_demo0_runtime_gap_matrix_mutation_kills.py::test_the_candidate_surface_membership_is_not_a_filename_heuristic
tests/test_demo0_runtime_gap_matrix_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control[M18-27]
```

Run alone afterwards, with nothing else running, the two files read `58 passed in 134.37s
(0:02:14)`. The cause of the six in-suite failures is **not established**. The mapping from
progress position to test id is by index and was not confirmed by a failure report, because the
stopped run printed none. Two candidates, neither tested: the auditor's concurrent processes, or
an order dependence on a test earlier in the suite. After the stop: no venv process, porcelain
`265`, `evidence` porcelain `0`, and the evidence tree's digest unchanged.

**What the close still needs.** A full suite at HEAD with nothing else running in the worktree,
expected to read nine failures (DI-26-01, DI-26-02, DI-28-SUITE-01's four, and the three carried
under DI-31-SUITE-01). The last completed full suite is the second, at `f0712c56ef`
(`9 failed, 4866 passed, 1 skipped`), which predates `09f495ebde` and the six sweep commits.
Phase 31's tracking is not closed: the ROADMAP phase line is unticked and the Progress row reads
`6/6 | In Progress`.

## Phase 31 close -- the six gap-matrix failures: cause, fix, and the full suite at `ed253cf6c5`

Resumed 2026-10-02 via `/gsd-resume-work` at `9f6bc93251`; the pause carrier was deleted in the
resumption's first commit (`078bf5a5a1`). Everything below was run by the orchestrator in the main
session; no subagent ran.

**The fourth full suite, started and stopped.** At `078bf5a5a14d483dac3b46f3be3d475a328ce986`,
started 2026-10-02T12:48:16Z, one background process, 0 interpreter processes before it, no commit
and no tree write during it. The six failures of the stopped third suite recurred at 29-30% with
nothing else running, which rules out the auditor's concurrent processes. The orchestrator stopped
the run at about 61% (2026-10-02T13:53Z) once the cause below was found by inspection; it printed
no summary and is not a result. After the stop: 0 interpreter processes, HEAD unchanged, porcelain
`265`, the package sha256 unchanged.

**Cause, established.** `pyproject.toml` sets `--basetemp=.pytest-temp`, inside the repository.
The dangling-root control added at `09f495ebde`
(`tests/test_aa4_run_record_sink.py::test_the_real_evidence_check_reports_a_link_and_never_follows_it`)
makes a directory junction and renames its target away, and left it so. The six tests build the AA4
candidate surface through `demo0_runtime_gap_matrix._walk_repository_files`, an `os.walk` over the
repository root whose `onerror` re-raises, and the walk fails on a junction whose target is gone.
Alone, the two files passed because a fresh session wipes the basetemp first. The second suite
(`f0712c56ef`) predates `09f495ebde`.

**RED, at `078bf5a5a1`.** `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_aa4_run_record_sink.py tests/test_demo0_runtime_gap_matrix.py
tests/test_demo0_runtime_gap_matrix_mutation_kills.py`, `EXIT=1`,
`6 failed, 75 passed in 35.10s`. The six ids are exactly the six listed in the section above (now
confirmed by a failure report, not by index). Each fails on the same line, verbatim:

```
E   FileNotFoundError: [WinError 3] The system cannot find the path specified: 'C:\\temp\\standars\\hayes-verify\\.pytest-temp\\test_the_real_evidence_check_r2\\dangling_root'
```

**Fix, `ed253cf6c5`.** Seven added lines in `tests/test_aa4_run_record_sink.py`, 0 removed: after
the control's assertions the target is renamed back and `dangling_root.exists()` is asserted. No
existing assertion changed, nothing is deleted, no `src/` file changed. `ruff check` on the file:
`All checks passed!`.

**GREEN, at `ed253cf6c5`.** The same command: `EXIT=0`, `81 passed in 76.27s (0:01:16)`. The tests
that pin the edited file (`tests/test_lint_line_length_regression.py`,
`tests/test_aa4_suite_lint.py`, `tests/test_aa4_run_orchestration_purity.py`,
`tests/test_demo1b_consumption_record.py`, `tests/test_demo1b_run.py`): `EXIT=0`,
`191 passed in 278.47s (0:04:38)`.

**Disclosed.**

- No commit bisect was run. The pause record asked for one over `f0712c56ef..HEAD`; the cause was
  found by reading the walker and listing the basetemp, and the RED/GREEN pair differs by
  `ed253cf6c5` alone.
- A run of the same command with the fix applied but **uncommitted** read `5 failed, 76 passed`:
  the walk error was gone (the reproducibility test passed) and the other five failed because a
  modified tracked `tests/test_aa4_*` file classifies `CANDIDATE` and joins the derived surface.
  That is the gate working; the fix was committed and the GREEN above is on the committed tree.
- `ruff format --check` reports two would-reformat hunks in the file (lines 79 and 616), neither
  in the added lines; not touched.
- The walker is unchanged. Whether a whole-repository walk should fail on a dangling link under an
  ignored directory is not ruled on and not changed here.

**The fifth full suite -- the phase-close result.** Run by the orchestrator at commit
`ed253cf6c58d9ce3a9d88d1b5ef1861bcd4f12a8`, 2026-10-02T14:02:43Z to 2026-10-02T15:47:47Z, one
background process, 0 interpreter processes before it, no commit and no tree write during it:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`, `EXIT=1`. Output sha256
`bf8d513ddbcd4d3dc1e4f10862b4bed504bd9a01b5ade2b591c0f275b927b6a1` (kept outside the repository).
Final line verbatim:

```
9 failed, 4869 passed, 1 skipped in 6303.37s (1:45:03)
```

Pre-registered before the run (the pause record and `078bf5a5a1`'s STATE entry): nine failures, the
known six plus the three carried DEMO-1A certification tests. The nine, verbatim:

```
FAILED tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
FAILED tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces
FAILED tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify
FAILED tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
FAILED tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
FAILED tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
FAILED tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
```

The same nine ids as the second suite: the three carried under DI-31-SUITE-01, then DI-26-01,
DI-26-02 and DI-28-SUITE-01's four. No `tests/test_demo0_runtime_gap_matrix*.py` failure.
9 + 4869 + 1 = 4879 collected.

After the run: 0 interpreter processes, HEAD unchanged, porcelain `265`,
`git status --porcelain --untracked-files=all -- evidence | wc -l` `0`, and the package still
hashes to `7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`.

Not re-run after `ed253cf6c5`: the verifier (`31-VERIFICATION.md`) and the security auditor
(`31-SECURITY.md`). The change is seven lines in one test's tail.

## DI-31-SEC-03 -- developer ruling on the `import tests` form

Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-02, while the fourth
full suite was running; not relayed through any subagent. Recorded verbatim. It was held unrecorded
until the fifth suite ended, because no tree write was made while a suite ran.

**Background.** Re-audit 4 of `31-SECURITY.md` found one form outside the lists DI-31-SEC-02
accepted, recorded above under "Not covered by any ruling" as neither fixed nor accepted.

**Question as asked:** Re-audit 4 found one sweep-evading form outside DI-31-SEC-02's ruled lists: `import tests` followed by `tests.test_demo1b_run._REAL_RECORD_PATH.unlink()`. The auditor judges it deliberate (not accidental-plausible) and non-functional at HEAD (raises AttributeError); a cheap rule exists. It is neither fixed nor accepted. How do you rule?

**Options offered, in order, with the description shown beside each:**

1. `Accept as residual (Recommended)` -- Record it as a developer-accepted residual of T-31-05/06 alongside N2-N7 and B1-B9: a deliberate-author form, consistent with 'Close on accidental forms'. No code change; the suite now running stays the phase-close result.
2. `Fix with the cheap rule` -- Add the sweep rule (report an attribute access naming a run-binding test module) plus a planted control test, after the current suite ends. Changes a governance test, so it needs a review round and another full suite (1.5 h or more) before Phase 31 closes.
3. `Defer to Phase 32` -- Leave it recorded as unruled, close Phase 31 with it disclosed as open, and carry it into Phase 32's context for a ruling there.

### Developer Ruling

**Option selected (verbatim):** "Accept as residual (Recommended)"

**Free-text notes (verbatim):** none

**What this covers, and what it does not.** It accepts, for T-31-05 and T-31-06, the one form the
question names: `import tests` followed by an attribute access through
`tests.test_demo1b_run`, as `31-SECURITY.md` § Re-audit 4 states it. It accepts no other form and
no other threat row. The option was labelled "(Recommended)" by the orchestrator, and that label
is part of what the developer saw; "deliberate" and "non-functional at HEAD" are the auditor's
judgements, relayed in the question, not re-measured by the orchestrator. The option's clause "the
suite now running stays the phase-close result" did not hold: that suite (the fourth) was stopped,
and the phase-close result is the fifth, above. The ruling's subject is the form, not the suite.
`31-SECURITY.md` is not edited: its statement that the form is not covered by DI-31-SEC-02 remains
true, and this ruling is the acceptance.
