# Phase 32 -- RED and GREEN observations

Append-only, LF-only ledger (P32-H10). Digests, pointers, counts and test identifiers only; never
retained content. Each RED is a disarm of the named check, run under
`./.venv/Scripts/python.exe -m pytest -q -x -p tests.aa4_suite_netblock <test id>`, followed by a
restore whose sha256 is compared with the pre-mutation backup.

## 32-01 Task 1 -- helper and hygiene pins

**P32-H0.** `git status --porcelain | wc -l` at the start of plan 32-01: `N0 = 265` (required 265).

Helper under mutation: `tests/demo1b_sealed_package.py`, sha256
`be63ad7fd5dfe6cbfb99636c4d48d1bbc532fbcce0cbd47cd1360e676ecb5b80` (pre-mutation backup, recorded
before every RED below).

**RED (i)** -- `package_is_absent` with its `is_symlink` clause dropped (returns
`not run_directory.exists()`):
`test_package_is_absent_is_true_only_for_a_missing_path` fails for its own reason.
- Failing assertion line: `assert sealed.package_is_absent(_DanglingLinkStub()) is False` ->
  `E       assert True is False`
- Summary: `1 failed in 0.31s`
- Restore: sha256 `be63ad7fd5dfe6cbfb99636c4d48d1bbc532fbcce0cbd47cd1360e676ecb5b80`, equal to
  the backup.

**RED (ii)** -- `skip_site_problems` with its first-statement rule disarmed (the sanctioned `if`
admitted anywhere inside a module-level function):
`test_the_skip_site_check_fires_on_planted_sources` fails for its own reason.
- Failing assertion line: `assert sealed.skip_site_problems(planted) != [], label` ->
  `E           AssertionError: skip inside a for loop` / `E           assert [] != []`
- Summary: `1 failed in 0.11s`
- Restore: sha256 `be63ad7fd5dfe6cbfb99636c4d48d1bbc532fbcce0cbd47cd1360e676ecb5b80`, equal to
  the backup.

**RED (iii)** -- rule L2b disarmed whole (`_sealed_alias_problems` call replaced by an empty
extension; it carries the import alias, the assignment alias and the `getattr` checks):
`test_the_leak_scope_check_fires_on_planted_sources` fails for its own reason.
- Failing assertion line: `assert problems != [], label` ->
  `E           AssertionError: L2b import by name with as` / `E           assert [] != []`
- Summary: `1 failed in 0.12s`
- Restore: sha256 `be63ad7fd5dfe6cbfb99636c4d48d1bbc532fbcce0cbd47cd1360e676ecb5b80`, equal to
  the backup.

**RED (iv)** -- rule L3 disarmed: the wrapper handler's `from None` requirement dropped
(`from_none = True`) and the handler re-raise rule dropped (`ExceptHandler` branch guarded by
`and False`):
`test_the_leak_scope_parse_rule_fires_on_planted_sources` fails for its own reason.
- Failing assertion line:
  `assert sealed.leak_scope_problems(planted, governed_functions=None) != [], label` ->
  `E           AssertionError: bare re-raise in a handler` / `E           assert [] != []`
- Summary: `1 failed in 0.12s`
- Restore: sha256 `be63ad7fd5dfe6cbfb99636c4d48d1bbc532fbcce0cbd47cd1360e676ecb5b80`, equal to
  the backup.

**GREEN** (before the commit, restored tree):
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_package_replay.py`
-> `4 passed in 0.10s`.

**Task verify run** (replay file + governance + consumption record + line length):
`46 passed in 25.12s`. Governance dict length `20`; `grep -c "^\s*assert "` on the helper `0`.

## 32-01 Task 2 -- driver identity

Driver file under mutation: `tests/test_demo1b_live_package_replay.py`, sha256
`96ddd2c1c1bcb076106f3c06bb62f8372db0850bf37fddfed193530d04a37af8` (pre-mutation backup, recorded
before every RED below). First GREEN of the eight tests: `8 passed in 55.60s`.

**RED (i)** -- the driver compares the package only: `json_bytes_equal` and `body_bytes_equal`
forced `True` per artifact. `test_the_replay_reproduces_a_synthetic_run_byte_for_byte` fails on
its planted leg (one changed trailing byte in a copy of `RESP-0001.json`).
- Failing assertion: `assert [a["artifact_id"] for a in planted["artifacts"] if not
  a["json_bytes_equal"]] == ["RESP-0001"]` -> `E       AssertionError: assert [] == ['RESP-0001']`
- Summary: `1 failed in 19.08s`
- Restore: sha256 `96ddd2c1c1bcb076106f3c06bb62f8372db0850bf37fddfed193530d04a37af8`, equal to
  the backup.

**RED (ii)** -- `inject_head` ignored (always patch): `if inject_head:` -> `if True:`.
`test_the_head_injection_is_load_bearing_and_named_in_the_report` fails.
- Failing assertion: `assert bare["package_differing_pointers"] == ["/run_manifest/hayes_commit"]`
  -> `E       AssertionError: assert [] == ['/run_manifest/hayes_commit']`
- Summary: `1 failed in 19.46s`
- Restore: sha256 `96ddd2c1c1bcb076106f3c06bb62f8372db0850bf37fddfed193530d04a37af8`, equal to
  the backup.

**RED (iii)** -- the clock returns its first reading twice (`reading = readings[0]`). The mutation
also changes the clock that makes the synthetic source run, so the source's two readings coincide;
`test_the_clock_injection_is_load_bearing_and_named_in_the_report` fails at its first guard.
- Failing assertion: `assert start != finish` -> `E       AssertionError: assert
  '2026-09-28T00:00:00Z' != '2026-09-28T00:00:00Z'`
- Summary: `1 failed in 7.30s`
- Restore: sha256 `96ddd2c1c1bcb076106f3c06bb62f8372db0850bf37fddfed193530d04a37af8`, equal to
  the backup.

**RED (iv)** -- `identity_holds` ignores `replay_exit_code` (its first conjunct replaced by
`True`). `test_a_tampered_retained_body_fails_the_replay` fails on the exit-code-only control (an
otherwise identical report whose only change is `replay_exit_code` 14). The tampered-body report
itself is refused by other fields as well, which is why the test carries this control: without it
this disarm could not be seen.
- Failing assertion: `assert identity_holds({**identical, "replay_exit_code": 14}) is False` ->
  `E       AssertionError: assert True is False`
- Summary: `1 failed in 16.39s`
- Restore: sha256 `96ddd2c1c1bcb076106f3c06bb62f8372db0850bf37fddfed193530d04a37af8`, equal to
  the backup.

**GREEN** (restored tree):
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_package_replay.py tests/test_demo1b_phase30_governance.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py`
-> `50 passed in 79.58s (0:01:19)`. `ls "$TEMP" | grep -c "demo1b-replay-"` -> `0`.

## 32-01 Task 3 -- driver hygiene

Driver file under mutation: `tests/test_demo1b_live_package_replay.py`, sha256
`71ad2205e53c9c3382640ea38da053262f600f1352032437f91e0e4db291ce07` (pre-mutation backup, recorded
before every RED below). First GREEN of the twelve tests: `12 passed in 70.46s (0:01:10)`.

**RED (i)** -- the driver calls `pytest.skip("absent")` instead of raising when the source has no
readable `package.json`. `test_a_present_but_wrong_run_directory_fails_and_never_skips` fails (the
skip outcome is observed by `_outcome_of`, not allowed to skip the test).
- Failing assertion: `assert isinstance(raised, ReplayIdentityError), type(raised).__name__` ->
  `E           AssertionError: Skipped`
- Summary: `1 failed in 7.49s`
- Restore: sha256 `71ad2205e53c9c3382640ea38da053262f600f1352032437f91e0e4db291ce07`, equal to
  the backup.

**RED (ii)** -- the output-root-removed check disarmed (`output_root_removed` reported `True`
unconditionally) while the temporary directory is held open past the report (`mkdtemp` in place of
the context manager). `test_the_replay_output_root_is_outside_the_repository_and_leaves_nothing_behind`
fails.
- Failing assertion: `assert leftovers == []` ->
  `E       AssertionError: assert ['demo1b-replay-3svbe_gp'] == []`
- Summary: `1 failed in 14.51s`
- Restore: sha256 `71ad2205e53c9c3382640ea38da053262f600f1352032437f91e0e4db291ce07`, equal to
  the backup. The one OS-temp directory this mutation deliberately left behind was removed by hand;
  `ls "$TEMP" | grep -c "demo1b-replay-"` -> `0`.

**RED (iii)** -- the string rule of `_leaf_is_admissible` disarmed (returns `True` for every leaf).
`test_the_replay_report_is_digest_only` fails on its planted report.
- Failing assertion: `assert problems != [], label` ->
  `E           AssertionError: free-text value` / `E           assert [] != []`
- Summary: `1 failed in 13.01s`
- Restore: sha256 `71ad2205e53c9c3382640ea38da053262f600f1352032437f91e0e4db291ce07`, equal to
  the backup.

**RED (iv)** -- one `assert` planted inside `replay_run_directory`.
`test_the_replay_driver_and_the_sealed_helper_are_leak_scope_clean` fails.
- Failing assertion: `assert (sealed.leak_scope_problems(this_source,
  governed_functions=GOVERNED_DRIVER_FUNCTIONS) == [])` -> `E       AssertionError: assert ['L1 line 541...overned code'] == []`
  (the problem text is `L1 line 541: assert statement in governed code`)
- Summary: `1 failed in 1.15s`
- Restore: sha256 `71ad2205e53c9c3382640ea38da053262f600f1352032437f91e0e4db291ce07`, equal to
  the backup.

**GREEN** (restored tree, sha256 `71ad2205e53c9c3382640ea38da053262f600f1352032437f91e0e4db291ce07`):
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_package_replay.py`
-> `12 passed in 69.41s (0:01:09)`; `ls "$TEMP" | grep -c "demo1b-replay-"` -> `0`;
`grep -c "demo1b_run" tests/test_demo1b_live_package_replay.py` -> `0`.

**P32-S1** (governance, consumption record, line length):
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_phase30_governance.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py`
-> `42 passed in 24.59s`.

**P32-S2 plan sampling** (once, after the plan's last commit that adds a file; sequential):
1. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py tests/test_aa4_run_record_sink.py tests/test_aa4_suite_credential_sweep.py tests/test_demo1a_certification.py`
   -> `92 passed in 56.20s`.
2. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py`
   -> `1119 passed in 3382.25s (0:56:22)`. A first attempt of this run was stopped by the
   background time limit I had set (50 minutes) at about 90 percent, before any summary line; it
   was rerun from the start with a longer limit and the line above is the rerun's own.

## 32-02 Task 1 -- the sealed package

**P32-H0.** `git status --porcelain | wc -l` at the start of plan 32-02: `N0 = 265` (required 265).

Replay file under mutation: `tests/test_demo1b_live_package_replay.py`, sha256
`ac21da57ef0764d5abeb556bab7e2240cd0d7d960716d5721ea2f7e88f957871` (pre-mutation backup).

**RED (i)** -- `inject_head=False` passed in the fixture's driver call:
`test_the_sealed_live_package_replays_byte_identically_from_its_retained_responses` fails.
- `E       AssertionError: assert ['/run_manifest/hayes_commit'] == []`
- Summary: `1 failed in 7.40s`. Restore sha256 `ac21da57ef0764d5abeb556bab7e2240cd0d7d960716d5721ea2f7e88f957871`, equal to the backup.

**RED (ii)** -- `clock_readings` of the sealed start given twice:
the same test fails.
- `E       AssertionError: assert ['/run_manife...ished_at_utc'] == []` (the pointer is `/run_manifest/finished_at_utc`)
- Summary: `1 failed in 7.29s`. Restore sha256 equal to the backup.

**RED (iii)** -- the fixture's guard predicate replaced by `if True:`:
`test_every_skip_in_this_file_is_guarded_by_the_absence_predicate` fails.
- `E       AssertionError: assert ['line 1052: skip form .skip'] == []`
- Summary: `1 failed in 0.36s`. Restore sha256 equal to the backup.

**RED (iv)** -- `main` added to `RUN_ENTRY_ALLOWED_ATTRIBUTES`:
`test_the_replay_driver_never_references_the_run_entry_main` fails on its planted source.
- `E           AssertionError: reads main` / `E           assert [] != []`
- Summary: `1 failed in 0.37s`. Restore sha256 equal to the backup.

**First P32-S1 attempt** (before the ruling): `1 failed, 64 passed in 25.63s`; the failure was
`tests/test_demo1b_consumption_record.py::test_the_binding_reach_sweep_fires_on_planted_sources`
(`binders` held the extra item `test_demo1b_live_package_replay`). Stopped under D32-17; the
developer ruled "Add to pinned set (Recommended)" through the orchestrator. One additive line was
added to `_RUN_BINDING_TEST_MODULES`.

**GREEN:** replay file `16 passed in 76.40s (0:01:16)`, 0 skipped. Named test alone
(`CERTIFYING_COMMAND`) `1 passed in 7.25s`, one BEGIN and one END marker. Printed canonical report
(CRLF normalised to LF) sha256 `ca8e761febd7ee64921f0a6baab1e424dd884ea9aa48f625a2e4b8671d1c106c`.
The report names 25 sealed digests: 1 package, 12 `.json` (12 distinct), 12 `.body` (6 distinct);
sealed and replayed package sha256 both
`7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`.
**P32-S1 + run-record sink after the ruling:** `65 passed in 23.97s`.
