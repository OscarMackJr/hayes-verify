---
phase: 68-fetch-command-offline-end-to-end
plan: 03
subsystem: fetch command (DFETCH-01, DE2E-01; the named tests)
tags: [riskmvp-fetch, recorded-opener, offline-e2e, load-bearing, shard-re-record]
requires:
  - 68-02 (src/hayes_verify/riskmvp_fetch.py at C68-M 75e438a280)
provides:
  - tests/test_riskmvp_fetch.py (the 21 named Phase 68 tests)
  - tests/suite_shards.json shard-6 row and re-recorded counts (R66-D13)
affects:
  - 68-04 (the phase-end compare)
tech-stack:
  added: []
  patterns: [fixture-armed main, in-memory disarm legs, AST self-inspection with planted controls]
key-files:
  created:
    - tests/test_riskmvp_fetch.py
  modified:
    - tests/suite_shards.json
decisions:
  - "Agent pick (not a ruling): test 17 asserts the explicit `ProxyHandler({})` argument in the module source and the absence of any proxy handler in `_OPENER.handlers`, not a ProxyHandler instance with `proxies == {}` (Deviation 1)"
  - "Agent pick (not a ruling): `from hayes_verify import riskmvp_fetch` in place of the planned `import hayes_verify.riskmvp_fetch as riskmvp_fetch` (ruff PLR0402; Deviation 2)"
metrics:
  completed: 2026-12-01
  tasks: 3
  files: 2
---

# Phase 68 Plan 03: the named fetch and offline end-to-end tests Summary

`tests/test_riskmvp_fetch.py` holds the 21 named Phase 68 tests, all PASSED over the committed module (C68-M,
unchanged). The fetch, driven through `main()` with a fixture-injected recorded opener, issues only the six ruled
GETs. Its output is byte-identical to the stage-1 set (14 files, `retained_set_sha256` 97cf9d45...5180) and is
accepted unchanged by `--retained-set`. It seals offline through the run service command: package 4c98135d...85ee,
terminal record a5ae4e93...5ca0, the indirect chain, and "It is not a live assessment." with no other "live". Both
load-bearing legs are RED by AssertionError when disarmed in memory. The file landed with its shard-6 row and
re-recorded counts in one commit, C68-T (R66-D13).

## Record

- Dispatch rule: `.planning/v6.6-DISPATCH-RULE.md` (68 § Common). CHECK66 at close: see § Delta checks.
- P0 = `c2ff829173032e6a317cd25e7fd4d03c9b30b9c7`
- PLANS_COMMIT = `6697f52546a14e325c611aaa42d02cbe7a622c83`
- PLAN_BASE = `9b4ec3de51b314f486712ecf65a1c52b384850eb` (68-02 SUMMARY). PLAN file sha256
  `01d79ddb0420658ca24d57bcb93de549970724d8320522d4811b5dba886ab7a0` (equal to the dispatch prompt's).
- Start checks: ancestry `1`; commits after PLANS_COMMIT `4` (d8431ab4fe, 8e78f2142b, 75e438a280, 9b4ec3de51);
  `tests/suite_shards.json` 16355 B, `ff41e29f...6b49`, clean; backup
  `$SCRATCH/68-03-suite_shards.before.bytes` = `git show 9b4ec3de51:tests/suite_shards.json`, sha256
  `ff41e29f...6b49`, `cmp` equal; module sha256 `a6daf9fa...ca1c` (equal to 68-02-SUMMARY's C68-M figure);
  porcelain 268; origin/main `ee9aa255...3ede`; the 3 scripts at `e1e108e6...4ff4`, `073dcb9f...02e4`,
  `9702c88f...942a`.
- C68-T = `15835566078f57d56256517c1e6488438c4f8309`
  `test(68-03): the 21 named fetch and offline end-to-end tests, shard-6 row and re-recorded counts (DFETCH-01, DE2E-01; R66-D13)`
  ```text
  M	tests/suite_shards.json
  A	tests/test_riskmvp_fetch.py
  ```
- Commit window `PLANS_COMMIT..HEAD`: `4` at start, `5` after C68-T, `6` after this SUMMARY's commit.
- Test file at C68-T: 44468 bytes, 1075 lines, LF, no line over 100 columns, sha256
  `977dae3aed90ba4a219f9d4f5d30a61c937d80abcb84053b63a8155f714478a2`.
- `tests/suite_shards.json` at C68-T: 16394 B, sha256 `258399a6457c44974ca6c92ff1bd6b7d9628e0b8422059af34607c48ff0e6f1a`.

## Requirement and ruling map

| Id | Test(s) (task) |
|---|---|
| DFETCH-01 | tests 1-9, 11-15, 17, 18, 20, 21 (Task 1) |
| DE2E-01 | test 16 `test_the_fetch_output_is_accepted_unchanged_by_the_retained_set_flag`, test 19 `test_the_fetch_output_seals_offline_through_the_run_service` (Task 1) |
| SC1 | `test_the_fetch_issues_only_get_requests_on_the_ruled_paths`, `test_no_phase_68_test_opens_a_socket` |
| SC2 | `test_the_fetch_output_is_accepted_unchanged_by_the_retained_set_flag` |
| SC4 | `test_the_fetch_output_seals_offline_through_the_run_service` |
| D68-03 | `test_the_token_is_read_only_in_main_from_the_named_variable` |
| D68-06 (a) | `test_an_off_allowlist_request_is_refused_before_any_request` |
| D68-06 (b) | `test_a_missing_or_empty_token_is_refused_before_any_opener_call` |
| D68-06 (c) | `test_error_replies_are_refused_and_leave_no_set` |
| D68-06 (d) | `test_a_blob_not_matching_its_sha_is_refused_and_no_set_is_written` |
| D68-09 | `test_the_token_variable_name_is_pinned` |
| D68-10 | `test_an_existing_output_directory_is_refused`, `test_the_existing_output_refusal_is_load_bearing` |
| D68-11 | `test_main_prints_the_set_path_and_its_sha256`, `test_no_exit_path_prints_or_writes_the_token` |
| D68-12 | `test_the_command_is_a_python_m_module` |
| R68-01 | `test_the_fetch_allowlist_only_narrows_the_transport`, `test_the_materialise_copy_equals_the_verifier_s`, `test_the_commit_narrowing_is_load_bearing` |
| R68-02 | `test_the_fetch_output_seals_offline_through_the_run_service` (the chain and the existing sentence; no src change, no golden moved) |
| R68-03 | `test_the_arguments_are_two_absolute_flags`, `test_the_fixture_directory_must_be_the_expected_corpus` |
| R68-04 | `test_zero_or_several_workflow_blobs_are_refused` |
| R68-11 | `tests/test_demo1a_adoption_manifest.py` ran in the Task 2 pre-commit sweep (35 nodes PASSED) |

## Task 1: the test file (`68-03-fetch.txt`, exit `PYTEST_EXIT=0`, final run)

`68-03-fetch.txt` sha256 `6dbdc97f6694433a922aa758bd428d4301f40d5c5a1f19935c0cca235812e2c2`; summary line
`21 passed in 1.26s`.

```text
PASSED tests/test_riskmvp_fetch.py::test_the_fetch_issues_only_get_requests_on_the_ruled_paths
PASSED tests/test_riskmvp_fetch.py::test_an_off_allowlist_request_is_refused_before_any_request
PASSED tests/test_riskmvp_fetch.py::test_a_missing_or_empty_token_is_refused_before_any_opener_call
PASSED tests/test_riskmvp_fetch.py::test_error_replies_are_refused_and_leave_no_set
PASSED tests/test_riskmvp_fetch.py::test_a_blob_not_matching_its_sha_is_refused_and_no_set_is_written
PASSED tests/test_riskmvp_fetch.py::test_zero_or_several_workflow_blobs_are_refused
PASSED tests/test_riskmvp_fetch.py::test_the_token_is_read_only_in_main_from_the_named_variable
PASSED tests/test_riskmvp_fetch.py::test_the_token_variable_name_is_pinned
PASSED tests/test_riskmvp_fetch.py::test_an_existing_output_directory_is_refused
PASSED tests/test_riskmvp_fetch.py::test_main_prints_the_set_path_and_its_sha256
PASSED tests/test_riskmvp_fetch.py::test_no_exit_path_prints_or_writes_the_token
PASSED tests/test_riskmvp_fetch.py::test_the_command_is_a_python_m_module
PASSED tests/test_riskmvp_fetch.py::test_the_arguments_are_two_absolute_flags
PASSED tests/test_riskmvp_fetch.py::test_the_fixture_directory_must_be_the_expected_corpus
PASSED tests/test_riskmvp_fetch.py::test_no_phase_68_test_opens_a_socket
PASSED tests/test_riskmvp_fetch.py::test_the_fetch_output_is_accepted_unchanged_by_the_retained_set_flag
PASSED tests/test_riskmvp_fetch.py::test_the_fetch_allowlist_only_narrows_the_transport
PASSED tests/test_riskmvp_fetch.py::test_the_materialise_copy_equals_the_verifier_s
PASSED tests/test_riskmvp_fetch.py::test_the_fetch_output_seals_offline_through_the_run_service
PASSED tests/test_riskmvp_fetch.py::test_the_commit_narrowing_is_load_bearing
PASSED tests/test_riskmvp_fetch.py::test_the_existing_output_refusal_is_load_bearing
```

Task 1 verify: ancestry `1`; commits after PLANS_COMMIT `4`; `PYTEST_EXIT=0`; PASSED `21`; FAILED/ERROR `0`;
ImportError/NameError/collection `0`; per-name loop `     21 1`; rebinding `0`; banned spellings `0`; lines over 100
columns `0`; `SRC_UNCHANGED`.

### RED evidence of the two in-memory disarm legs

Each leg is `with monkeypatch.context() as disarm:` around `pytest.raises(AssertionError) as red`. Each test then
also asserts that the rule's own code is in `str(red.value)`, so the AssertionError came from the rule check and
not from anywhere else. The lines each test prints:

```text
RED AssertionError assert None == 'FETCH_COMMIT_REFUSED'
RED AssertionError assert ['refusal: FE...TPUT_REFUSED'] == ['refusal: FE...UTPUT_EXISTS']
```

- `test_the_commit_narrowing_is_load_bearing`: `_REQUEST_CHECKS` set to its first four pairs. Another commit is then
  admitted, `_refusal` returns None, and the helper's first assert raises AssertionError. Armed before the leg and
  restored after it (five checks), the helper passes.
- `test_the_existing_output_refusal_is_load_bearing`: `_output_problem` set to always None. The run then reaches
  the rename, which fails on the existing directory and prints `refusal: FETCH_OUTPUT_REFUSED`. The helper's first
  assert, which expects `FETCH_OUTPUT_EXISTS`, raises AssertionError. Armed and restored, the helper passes.

Neither leg errored with ImportError, NameError, AttributeError or a collection error, and nothing was written to
disk as a mutant.

### Planted controls (test 15 and test 11)

- (c) the planted `_sneak` opener-less `make_fetch` call is reported: `["_sneak", "test_no_phase_68_test_opens_a_socket"]`.
- (d) the planted second `riskmvp_fetch.main` call is reported: `["_run", "_sneak"]`.
- (e) the planted `import socket` is reported: `["socket"]`.
- (b) the unstubbed fetch returns status None and `URLError: NetworkAccessBlockedError`.
- Test 11: `_token_findings("x" + TOKEN) == ["token", "token shape"]`.

## Task 2: collect, shards, sweep, lint, C68-T, readers

- Collect (`68-03-collect.txt`): `PYTEST_EXIT=0`, `9492 tests collected in 8.97s`. `-uall --ignored` porcelain
  before and after `cmp` equal: `RC_WROTE_NOTHING`.
- `$SCRATCH/68-03-shards.py` was extracted with the 68 § Common EXTRACT command. sha256
  `8a8e40c3a1447d6d0ad0eb7d1edbc34e279b0a435f6da5dde7eebe24fc09cffa` (equal); `../ems` count `0`.
- `68-03-shards-out.txt` in full (`dry`, then `write`; sha256 `6cd451c5...9ec5`):

```text
SHARD shard-1 57 57
SHARD shard-2 1534 1534
SHARD shard-3 1645 1645
SHARD shard-4 1498 1498
SHARD shard-5 1305 1305
SHARD shard-6 3432 3453
TOTAL 9471 9492
SHARDS_OK
SHARD shard-1 57 57
SHARD shard-2 1534 1534
SHARD shard-3 1645 1645
SHARD shard-4 1498 1498
SHARD shard-5 1305 1305
SHARD shard-6 3432 3453
TOTAL 9471 9492
WROTE 16394 258399a6457c44974ca6c92ff1bd6b7d9628e0b8422059af34607c48ff0e6f1a
SHARDS_OK
```

- The file reads `9492 [57, 1534, 1645, 1498, 1305, 3453]`. Every pre-registered shard figure held.
- Sweep (`68-03-sweep.txt`, final run over the committed bytes): `PYTEST_EXIT=0`, FAILED/ERROR `0`,
  `66 passed in 53.23s`. It covers `test_no_test_writes_the_real_consumption_record`,
  `tests/test_aa4_suite_credential_sweep.py`, `test_no_other_test_module_names_the_decision_reader` and
  `tests/test_demo1a_adoption_manifest.py` (R68-11; 35 nodes PASSED). An earlier sweep run, over the bytes before
  the lint fix, also read `66 passed` (`68-03-sweep-first.txt`).
- Lint (`68-03-lint.txt`): `ruff check tests/test_riskmvp_fetch.py` gave `All checks passed!` and `RUFF_EXIT=0`.
  `tests/test_lint_line_length_regression.py` gave `8 passed`. The first lint run was red with one PLR0402 finding
  (`68-03-lint-first.txt`; Deviation 2), fixed before the commit.
- C68-T `15835566078f57d56256517c1e6488438c4f8309`: `M tests/suite_shards.json`, `A tests/test_riskmvp_fetch.py`;
  commits after PLANS_COMMIT `5`.
- Readers at HEAD (`68-03-readers.txt`; the nine shard/debt reader files + `tests/test_riskmvp_fetch.py`):
  `PYTEST_EXIT=0`, FAILED/ERROR `0`, `178 passed in 86.83s (0:01:26)`;
  `test_the_manifest_untracked_files_are_pinned` PASSED (R66-E4).

Every pytest ran with `-p tests.aa4_suite_netblock`, after a process check printed `0`, one at a time, with no
`--basetemp`. Each of the new file, the collect, the sweep and the readers ran alone in the background with an exit
file, capped at 900 s.

## Delta checks

- Porcelain: 268 before, 268 after, `PORC_SAME`. `REFS_SAME` (origin/main `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`).
  `SCRIPTS_SAME` (the 3 scripts at `e1e108e6...4ff4`, `073dcb9f...02e4`, `9702c88f...942a`; the snapshot also holds
  the whole `scripts/` porcelain listing).
- `git diff --name-only HEAD -- src tests schemas docs` prints only `tests/demo3_run_request_draft.py`, whose
  porcelain line ` M tests/demo3_run_request_draft.py` is unchanged.
- `../ems` count over every `$SCRATCH/68-03-*.py`: `0`.
- `PROTECTED_SAME` since P0 (the Task 3 verify): the DEMO-1B transport, every `run_service_*.py`, the stage-1 driver,
  the recorded-opener helper, `tests/fixtures`, pyproject.toml and .gitignore.
- No src file was edited. The module is byte-identical to C68-M.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched. No gsd-sdk tracking helper was used. No hand-revert was
  needed.

## Agent picks (each: Agent pick (not a ruling))

- Agent pick (not a ruling): the shard-6 placement of `tests/test_riskmvp_fetch.py` (research A4; R66-D13 rules the
  re-record, not the shard). This placement was pre-registered by the planner.
- Agent pick (not a ruling): the helper shapes. These are `_Recorded`, `recorded_fetch` (its wrapper calls the real
  `make_fetch` held as `real_make_fetch`, always with `opener=`), `_run`, `_argv_for`, `_outs`, `_listing`,
  `_files_of`, `_token_findings`, `_refusal`, `_fetch_refusal`, `_transport_refusal`, `_reply`,
  `_transport_classification`, `_RaisingOpener`, the three corpus builders, `_enclosing_top_level`,
  `_opener_less_make_fetch_calls`, `_fetch_main_calls`, `_banned_imports`, `_module_tree`,
  `_opener_proxy_arguments`, `_function_segment` and `_success`.
- Agent pick (not a ruling): a test with several cases gives each case its own fresh empty parent,
  `tmp_path / <case>` or `tmp_path / "outs" / <case>`. "Nothing left behind" is then that parent's listing `[]`.
- Agent pick (not a ruling): the names of the two R68-03 tests, `test_the_arguments_are_two_absolute_flags` and
  `test_the_fixture_directory_must_be_the_expected_corpus`.
- Agent pick (not a ruling): the R68-02 no-live-claim check takes the form "`live` occurs exactly once in the
  lower-cased package and terminal text, and `It is not a live assessment.` is present".
- Agent pick (not a ruling): the raising opener records each request, then raises `ConnectionResetError` on the blob
  URL, so three responses were already retained. The token-with-a-space case uses the value `with a space`.
- Agent pick (not a ruling): test 18 builds "the fetched set's index and texts" in memory. It reads the ci.yml blob
  through `riskmvp_fetch.read_blob` over a recorded opener, calls `riskmvp_fetch.build_index` with the three bound
  body digests, and compares the two `materialise` results. It also asserts that the result differs from the base
  manifest, so the comparison is not vacuous.
- Agent pick (not a ruling): assertions stricter than the plan's wording, all true:
  - test 4 also asserts the opener request count, 4 for a blob override and 1 for the repository override;
  - test 2 also asserts the provider count after the positive control;
  - the two load-bearing tests also assert the rule's code is in the AssertionError text and print a `RED` line;
  - test 17 also asserts the admitted pairs are exactly the four distinct ruled URLs with `GET`.
- Agent pick (not a ruling): `from collections.abc import Callable, Iterator` is imported for annotations. It is not
  in § Test file design's import list, and it imports no process or network module.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug in the test design] Test 17's `ProxyHandler` assertion could not hold under urllib**
- **Found during:** Task 1, first run (`1 failed, 20 passed`; `assert len(proxies) == 1`, `0 == 1`).
- **Issue:** § Test file design says `_OPENER` "holds a handler that is an instance of ProxyHandler whose `proxies`
  is `{}`". `OpenerDirector.add_handler` keeps a handler only when it registers a protocol hook. An empty
  `ProxyHandler({})` registers none, so it is dropped. No built opener can ever hold one. The module is correct: it
  passes `urllib.request.ProxyHandler({})`, which also stops `build_opener` installing the default ambient-proxy
  handler. The existing `tests/test_demo1b_github_transport.py::test_the_opener_never_uses_an_ambient_proxy`
  asserts the same absence for the DEMO-1B transport.
- **Fix (test only):** test 17 asserts three things. The `ProxyHandler(...)` call inside the module-level `_OPENER`
  assignment has exactly the arguments `["{}"]`. `_OPENER.handlers` holds no `ProxyHandler` instance. No handler
  has `https_proxy_open`. The redirect-handler assertion is unchanged. No pre-registered figure is involved, and the
  module did not change. Agent pick (not a ruling).
- **Files modified:** tests/test_riskmvp_fetch.py (before C68-T). **Commit:** 15835566078f.

**2. [Rule 3 - Blocking] ruff PLR0402 on the planned import form**
- **Found during:** Task 2 lint (`68-03-lint-first.txt`).
- **Issue:** § Test file design lists `hayes_verify.riskmvp_fetch as riskmvp_fetch`. Ruff reports PLR0402 on that
  alias form, and red lint is a STOP if it is not fixed.
- **Fix:** `from hayes_verify import riskmvp_fetch`. The bound name is the same, so every check that reads
  `riskmvp_fetch.<name>` is unaffected. After the fix, the test file run, the sweep and the lint were each re-run
  over the final bytes, and all are green. No `--fix` was used. Agent pick (not a ruling).
- **Files modified:** tests/test_riskmvp_fetch.py (before C68-T). **Commit:** 15835566078f.

No STOP condition was met. Every pre-registered figure held: the suite_shards digest before and after, the shard
counts, the shards script sha256, the commit-window counts, the node count of 21 and the E2E digests. No test needed
a value other than the ground truth. No reader, sweep or post-commit run was red, and no delta check failed.

## Known Stubs

None.

## Threat Flags

None. The file adds no network, auth or file-access surface. Every write goes under pytest's `tmp_path`.

## Self-Check: PASSED

- `tests/test_riskmvp_fetch.py` and `tests/suite_shards.json` are at C68-T `15835566078f`. The commit exists, with
  name-status exactly the two paths.
- These scratch outputs and their exit files are present: `68-03-fetch.txt`, `68-03-collect.txt`,
  `68-03-shards-out.txt`, `68-03-sweep.txt`, `68-03-lint.txt` and `68-03-readers.txt`.
