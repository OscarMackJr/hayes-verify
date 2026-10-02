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
