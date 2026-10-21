---
phase: 43-terminal-records-the-run-entry
plan: 04
subsystem: run-service entry
tags: [D43-01, D43-03, D43-04, D43-10, D43-11, D43-12, D43-15, D43-17, R43-03, R43-04, R43-08, R43-10, R43-11, TERM-01, TERM-02, TERM-03, SVC-02, SC1, SC5]
requires: ["43-01", "43-02", "43-03"]
provides:
  - "src/hayes_verify/run_service_entry.py: run(), exit_code_of(), EXIT table 0/30-35, three-check input chain, _seal"
  - "tests/test_run_service_entry_gates.py: 12 gates on shard-6"
  - "tests/test_run_service_entry.py: 14 tests (25 collected), the SC1 matrix, on shard-6"
affects: [43-05, 43-06]
tech-stack:
  added: []
  patterns:
    - "first-match input chain looked up through globals(); one _seal looked up through globals() on every stop"
    - "nested try so a store refusal raised while sealing reaches exit 33 (W6)"
key-files:
  created:
    - src/hayes_verify/run_service_entry.py
    - tests/test_run_service_entry_gates.py
    - tests/test_run_service_entry.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "Planner discretion applied as written: write order B, the seven EXIT_* names, the four entry-level codes, the envelope of eight keys"
  - "run() checks `now` with request_contract.is_utc_instant before anything is read (see deviation 1)"
metrics:
  completed: 2026-10-21
  tasks: 3
  files: 6
status: COMPLETE
---

# Phase 43 Plan 04: Run-service entry, its gates and the SC1 matrix Summary

This plan adds `run_service_entry.run(...)`. It drives the store and the certified demo3
`build_document` to exactly one sealed terminal record. The input chain has three checks and runs
before CONSUMED. Write order is B. One `_seal` handles every stop, and nested `try` blocks send any
store refusal to exit 33. `exit_code_of` maps the 8-key envelope to the ruled exits 0 and 30-35.
The tripwire went from 57 to 58 in the module's own commit. Twelve gates landed, including the
closure-wide environment-variable walk for SC5. Fourteen behaviour tests drive all 12 SC1 cases;
every case reproduced the pre-registered table on its first run.

## N0 and porcelain

- N0 = 268 (`git status --porcelain | wc -l`), the same as the pre-registered 268. No venv python
  process was running at the start (`ps` count 0).
- Before the Task 1 verify: 270. After commit A: 268.
- Before the Task 2 verify: 271. After commit B: 268.
- Before the Task 3 runs: 271. After commit C: 268.
- Before run (a) and before run (b): 268. After run (b): 268.
- Writing this SUMMARY.md adds one untracked path, so the count is 269 until the orchestrator
  commits it. All scratch scripts and logs are in `$SP`. None is in the repository.

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 | `ab51a54021` | feat(43-04): run-service entry run() with input checks, write order and single seal; tripwire 57 -> 58 (D43-15) |
| 2 | `776e9e38d5` | test(43-04): entry gates -- closure env-read walk, no-write, no-process, clock, tokens, exit disjointness (D43-15, SC5) |
| 3 | `ab8f9efd41` | test(43-04): SC1 stop-path matrix, sealing control, second seal and input-check legs on shard-6 |

Output of `git show --name-status --format= HEAD` after each commit:
- A: `A src/hayes_verify/run_service_entry.py`, `M tests/test_demo1a_profile_boundaries.py`.
- B: `M tests/suite_estimates.json`, `M tests/suite_shards.json`,
  `A tests/test_run_service_entry_gates.py`. `git log -2` shows B directly above A.
- C: `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_entry.py`.

Baseline checks:
- After A, `git diff --quiet -- pyproject.toml contracts .gitignore` printed `EXIT=0`.
- After B and after C, `git diff --quiet -- pyproject.toml src schemas contracts .gitignore`
  printed `EXIT=0`.
- After every commit, the conftest/`__init__` check printed `0`.
- `git ls-files --eol` shows `i/lf w/lf` for all three new files.

## Summary lines (verbatim)

| Output file | Run | Summary line |
|-------------|-----|--------------|
| `$SP/43-04-a.txt` | Task 1 verify (boundaries, run-service gates, terminal, pins) | `56 passed in 13.24s` |
| `$SP/43-04-gates-single.txt` | gates file alone (used for its estimate) | `12 passed in 2.10s` |
| `$SP/43-04-b.txt` | Task 2 verify (6 files) | `93 passed in 21.98s` |
| `$SP/43-04-single.txt` | behaviour file alone (used for its estimate) | `25 passed in 16.67s` |
| `$SP/43-04-c.txt` | Task 3 verify (5 files), run before commit C | `66 passed in 24.16s` |
| `$SP/43-04-post-a.txt` | post-commit run (a): every `test_run_service_*.py` plus the named sweeps | `444 passed in 157.81s (0:02:37)` |
| `$SP/43-04-post-b.txt` | post-commit run (b): DEMO-0 sweep, `-rA` | `4 failed, 1152 passed in 5203.31s (1:26:43)` |

None of the files a, gates-single, b, single, c or post-a contains a FAILED or ERROR line.

Estimates added:
- `tests/test_run_service_entry_gates.py`: 2.1 / `"12 passed in 2.10s"`.
- `tests/test_run_service_entry.py`: 16.67 / `"25 passed in 16.67s"`.

Both rows are in sorted position on shard-6, after `test_run_service_chain_gates.py`. The shard-6
`collected` and `seconds` are unchanged. The estimates test passed in run (a).

## Pre-registered figures as confirmed

Each figure below was measured before it was used, and each matched.

- **Tripwire.** Before the plan: `== 57`, 22 names ending `"run_service_store.py",` then
  `"run_service_terminal.py",`, and `== 35`. After commit A: 58, 23 names, 35.
  - `git diff --numstat HEAD~1 HEAD -- tests/test_demo1a_profile_boundaries.py` printed `2	1`.
  - The three greps (`== 58`, `== 35`, `"run_service_entry.py",`) each printed `1`.
- **Module greps.**
  - `^(import|from) ` printed `9`.
  - `^\s*except Exception` printed `1`.
  - `BaseException` printed `0`.
  - The forbidden-import grep printed `0`.
- **Closure.** The entry's first-party closure is exactly the 15 pre-registered modules plus the
  entry itself (16 names).
  - Environment-variable reads: `[]`.
  - Location reads: exactly `{(hayes_verify.aa4_run_record_sink, __file__),
    (hayes_verify.demo1a_contracts, __file__)}`.
  - Dynamic sites: `[('hayes_verify.aa4_run_record_sink', 'open')]`.
  - Network problems: `[]`. `subprocess` is not among the tops.
  - All of these are asserted in `test_the_entry_closure_reads_no_environment_variable` and
    `test_the_entry_closure_reaches_no_process_and_no_network`.
- **EXIT values.** The other modules' `EXIT_*` values are exactly `{0, 2..14, 20..27}`. The entry's
  values, in table order, are `(0, 30, 31, 32, 33, 34, 35)`. This is asserted by AST in
  `test_the_entry_exit_codes_are_disjoint_from_every_other_module`.
- **Clean run.** This was measured first with a scratch probe (`$SP/probe_clean.py`, writing only
  under `$SP/probe1`), then asserted in `test_a_clean_run_is_sealed_with_21_evaluated_rows`.
  - `package.json` equals `docs/demo3/FIXTURE_RUN_PACKAGE.json` byte for byte. Its sha256 is
    `94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3`.
  - `terminal.json` is 9862 bytes, sha256
    `f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874`.
  - The events are `0001-RECEIVED.json` .. `0007-SEALED.json`.
  - All 21 rows are (EVALUATED, UNSUPPORTED, EVALUATOR_NOT_INVOKED).
  - `seal_problems` returned `()`.
  - The run id is `SVC-fce1b7ea...443a09`.
- **SC1 table as observed.** All 12 parametrised cases of `test_every_stop_path_seals_exactly_once`
  passed. Each asserts submission, terminal_state, reason_code and exit. For the post-acceptance
  cases it also asserts the record's cause_code and stopped_at, exactly one `terminal.json`, exactly
  one run directory, and `seal_problems == ()`. The observed rows are identical to the plan's table:

| case | submission | terminal_state | reason_code | cause_code | stopped_at | exit |
|------|------------|----------------|-------------|------------|------------|------|
| sealed | RUN_OPENED | SEALED | null | null | null | 0 |
| blocked_applicability_miscited | RUN_OPENED | BLOCKED | SVC_APPLICABILITY_NOT_BOUND | null | AUTHORIZED | 30 |
| blocked_applicability_seam_stamped | RUN_OPENED | BLOCKED | SVC_APPLICABILITY_NOT_BOUND | null | AUTHORIZED | 30 |
| blocked_fixture_unreadable | RUN_OPENED | BLOCKED | SVC_FIXTURE_MANIFEST_UNREADABLE | null | AUTHORIZED | 30 |
| blocked_corpus_mismatch | RUN_OPENED | BLOCKED | SVC_FIXTURE_CORPUS_MISMATCH | null | AUTHORIZED | 30 |
| failed_assembly_manifest_unusable | RUN_OPENED | FAILED | SVC_FIXTURE_ASSEMBLY_REFUSED | FIXTURE_MANIFEST_UNUSABLE | EVALUATING | 31 |
| failed_assembly_bound_input_unreadable | RUN_OPENED | FAILED | SVC_FIXTURE_ASSEMBLY_REFUSED | BOUND_INPUT_UNREADABLE | EVALUATING | 31 |
| failed_package_publish_refused | RUN_OPENED | FAILED | SVC_PACKAGE_PUBLISH_REFUSED | STORE_RECORD_EXISTS | EVALUATING | 31 |
| failed_raised_unexpectedly | RUN_OPENED | FAILED | SVC_RUN_RAISED_UNEXPECTEDLY | null | EVALUATING | 31 |
| journaled_request_refused | REQUEST_JOURNALED | null | SVC_REQUEST_NOT_AN_OBJECT | - | - | 32 |
| store_root_absent | null | null | STORE_ROOT_ABSENT | - | - | 33 |
| fixture_unreadable_before_run | null | null | SVC_FIXTURE_MANIFEST_UNREADABLE | - | - | 35 |

  The journaled case wrote exactly `000001-SVC_REQUEST_NOT_AN_OBJECT.json` and nothing else. The
  33 and 35 cases left no file under the store root. A module-level assert pins
  `{post-acceptance stop codes} == set(terminal.STATE_OF_CODE)` and the 12/9/3 split.

## Load-bearing leg evidence

All disarms were done in memory, through the `monkeypatch` fixture parameter followed by
`monkeypatch.undo()`. There was no on-disk disarm, no `with ... as monkeypatch:`, and no
ImportError used as a RED.

- **`test_the_sealing_check_is_load_bearing`.** With `entry._seal` rebound to a no-op that returns a
  SEALED-shaped envelope:
  - no `terminal.json` exists;
  - the log ends `0006-EVALUATING.json`;
  - the checker reports exactly `("TERMINAL_RUN_UNSEALED",)`.

  After `monkeypatch.undo()`, a fresh run gives `()` and the seven sealed event names.
- **`test_every_input_check_has_exactly_one_leg`.** Each driver returns
  `(reason_code, CONSUMED present)`:
  - `SVC_APPLICABILITY_NOT_BOUND`: before `(code, False)`; `_applicability_bound` disarmed gives
    `(None, True)` (the run seals); restored `(code, False)`.
  - `SVC_FIXTURE_MANIFEST_UNREADABLE`: before `(code, False)`; `_fixture_readable` disarmed gives
    `("SVC_FIXTURE_CORPUS_MISMATCH", False)` (the next check refuses); restored `(code, False)`.
  - `SVC_FIXTURE_CORPUS_MISMATCH`: before `(code, False)`; `_corpus_matches` disarmed gives
    `(None, True)`; restored `(code, False)`.
  - `leg_problems` is clean for the table. It reports a duplicated leg and a missing leg when each
    is planted.
- **Gates.** Each of the twelve gates is shown to fire on a planted file under `tmp_path`:
  - a subprocess import;
  - `os.environ`, `getenv`, and an environment read two first-party hops away;
  - a new `__file__` read;
  - an `os` import, a `write_text` call and an `open(..., "w")` call;
  - a clock call;
  - a discovery token;
  - `EXIT_X = 31`;
  - a base-class handler and a bare handler;
  - `terminal.SVC_UNMAPPED_STOP`.

## DEMO-0 sweep (run b)

- Command: `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo0_*.py tests/test_demo3_seam_isolation.py tests/test_demo3_debt_seam_and_schema.py tests/test_demo2_layer_confinement.py tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`.
- Launched at 18:30 local time through `run_in_background`, with porcelain 268 and no other venv
  python process running. It finished at about 19:56. Its final summary line is present.
- I froze the repository while the sweep ran, and edited no repository file.
- Checker: the existing
  `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\d8ab641d-c3cd-4009-90f6-6d8560686b17\scratchpad\sweep_check.py`,
  run with args `$SP/43-04-post-b.txt scripts/suite_shard_tools.py`, as the dispatch directed.
  Output, verbatim:

```
SUMMARY 4 failed, 1152 passed in 5203.31s (1:26:43)
FAILED ['tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist']
UNEXPECTED []
ERRORS []
```

- The four failures are exactly the expected four: 2 in `test_demo0_summary.py` and 2 in
  `test_demo0_terminal_determinism.py`. There was no `TimeoutExpired`, so no standby evidence was
  needed. The total of 1156 equals 43-02's sweep total (5 + 1151).

## Acceptance checks recorded

- Task 2:
  - `^def test_` printed 12;
  - `with .* as monkeypatch` printed 0.
- Task 3:
  - `^def test_` printed 14;
  - `f92ab076` printed 1;
  - `def _drive_svc_` printed 3;
  - `monkeypatch.undo()` printed 11;
  - `with .* as monkeypatch` printed 0;
  - `runpy|subprocess` printed 0.
- Banned spellings: a grep for the banned spellings across both new test files printed 0. It
  covered the consumption-record and audit file names, `demo1b-`/`demo1b_run`, `_tree_state`,
  `_state_of` and star-imports.
- Lint:
  - `ruff check` and `ruff format --check` were run on each created file only. All are clean.
  - `ruff format` was applied to the three new files only, before their first test run.
  - All new lines are LF, at most 100 columns, with 0 tabs and 0 non-ASCII bytes (checked on raw
    bytes).
  - The line-length regression gate passed in run (a), after all three commits.
  - `ruff check` on `tests/test_demo1a_profile_boundaries.py` is clean. Its `ruff format --check`
    reports six pre-existing formatting differences on lines this plan did not touch. I did not
    reformat it, because the plan allows only the two-line tripwire edit.

## Deviations from Plan

1. **[Rule 3 - Blocking, pre-commit] `request_contract` used for an up-front `now` check.** The
   plan mandates importing `run_service_request as request_contract`, but the specified `run` body
   never uses it, so ruff fails the import as F401.
   - Fix: `run` first checks `request_contract.is_utc_instant(now)` and raises
     `ValueError("SVC_CLOCK_INSTANT_INVALID: ...")`. This is the store's own R42-02 caller-error
     class and the PATTERNS "instants injected" rule.
   - Behaviour change: an invalid `now` now raises before the fixture read. Before the change, the
     store would have raised the same ValueError after the read. No envelope or exit changes.
2. **`# noqa: BLE001` on the single `except Exception`.** Ruff flags the R43-04 handler, which the
   plan requires. I followed the in-tree precedent (`aa4_*` modules) and added
   `# noqa: BLE001 -- R43-04: ...`. The `^\s*except Exception` grep still prints 1.
3. **Docstring rewording, before commit A.**
   - A docstring line beginning with `from` made the import-count grep print 10, so I rewrapped
     the paragraph.
   - A docstring mention of the base exception class made the `BaseException` grep print 1, so I
     reworded it ("an interrupt outside `Exception`").
   - The `_READ_ERRORS` annotation uses `type[Exception]`.
4. **The corpus-mismatch driver.** The plan says the rebound `_fixture_manifest` "returns the
   mismatch corpus manifest". It returns the clean manifest on its first call (the acceptance
   digest) and the mismatch manifest afterwards, the same first-call shape as the unreadable leg.
   Otherwise the acceptance digest would equal the re-read digest and the check could not refuse.
5. **Additive assertions beyond the plan's list.**
   - The entry closure's dynamic sites equal the pre-registered `[('...aa4_run_record_sink',
     'open')]`, and the closure has 16 names.
   - The mid-run store-refusal log ends `0004-CONSUMED.json`.
   - Each matrix envelope's terminal digest equals the sealed file's digest.
   - `LEG_FOLLOW_ONS` pins each disarmed leg's follow-on outcome.
   - The handler gate has a planted negative control.
6. **DEMO-0 checker.** I used the existing `sweep_check.py` named in the dispatch prompt rather
   than writing a new Write-tool copy. Its output shape is the one the plan asks for.
7. **TDD ordering (Task 3, `tdd="true"`).** The module was committed in Task 1, so the behaviour
   tests were written against existing code. Their first run was GREEN, `25 passed in 16.67s`.
   There is no RED commit, and I synthesized no RED evidence. RED-equivalent evidence comes from
   the in-memory load-bearing legs listed above.

## TDD Gate Compliance

There is no `test(...)` RED commit before the `feat(...)` commit for Task 3's behaviour (see
deviation 7).

## Not run / not established

- No full suite was run; the plan forbids it.
- The runtime environment recorder and the argument parser are plan 43-06's. SC5 is established
  here for its static half only, and the walk does not see standard-library internals.
- The scratch probe's output was not kept in a file. It printed to the console, and the same
  figures are asserted by the committed tests.

## Threat register: mitigations as executed

| Threat | Mitigation as executed |
|--------|------------------------|
| T-43-01 | `test_every_stop_path_seals_exactly_once` (12 cases) and `test_the_sealing_check_is_load_bearing` passed |
| T-43-02 | `test_a_second_seal_is_refused` passed |
| T-43-03 | `test_the_entry_writes_only_through_the_store` and `test_the_entry_writes_nothing_into_the_real_tree` passed |
| T-43-04 | the entry gate passed, and `test_every_run_service_module_closure_is_network_free` passed in Task 1's verify and in run (a) |
| T-43-05a | `test_the_entry_closure_reads_no_environment_variable` and `test_the_env_read_gate_fires_on_planted_modules` passed |
| T-43-07 | the miscited and seam-stamped matrix cases and the input-leg test passed |
| T-43-32 | the input legs show no CONSUMED on any refusal; `test_an_exception_before_consumption_is_not_caught` passed |
| T-43-33 | the raised matrix case, `test_a_base_exception_after_consumption_is_not_caught` and the handler gate passed |
| T-43-53 | `test_a_store_refusal_while_sealing_reaches_exit_33` passed, for both the raised-seal and BLOCKED-seal legs |
| T-43-12, T-43-52, T-43-14 | accepted as planned; each is pinned by its named test, and each passed |
| T-43-34, T-43-38 | accepted as planned; no check was added (R43-10) |
| T-43-35 | `test_every_stop_code_the_entry_seals_is_in_the_table` and the module-level table assert passed |
| T-43-36 | `test_the_envelope_carries_codes_only` passed |
| T-43-37 | the disjointness gate and `test_the_exit_code_table_is_the_ruled_one` passed |
| T-43-15 | DEMO-0 sweep UNEXPECTED [] / ERRORS []; the token gate passed |
| T-43-18 | numstat `2	1` |
| T-43-27 | the pins test passed in every verify; `git diff --quiet` gave EXIT=0 after B and C |
| T-43-28 | the partition and six-tools tests passed in Task 2's verify and in run (a) |
| T-43-10 | every command used `./.venv/Scripts/python.exe`; the probe printed the in-repo module path |
| T-43-16 | porcelain was 268 after each commit, and each name-status audit listed exactly the named paths |

## Known Stubs

None. `main` (43-06) and `replay` (43-05) are out of this plan's scope by design.

## Self-Check: PASSED

- FOUND: commits `ab51a54021`, `776e9e38d5` and `ab8f9efd41`, with HEAD at `ab8f9efd41`.
- FOUND: the three new files and their LF index entries.
- FOUND: complete `$SP/43-04-post-b.txt` with its final summary line.
- When I checked, no venv python process of mine was running (`ps` count 0).

`$SP` = `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\d8ab641d-c3cd-4009-90f6-6d8560686b17\scratchpad\43-04`
