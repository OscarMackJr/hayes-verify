---
phase: 43-terminal-records-the-run-entry
plan: 13
subsystem: run-service entry (document bindings check after build_document; recheck first in the demo3-refusal handler)
tags: [gap-closure, GC43B-WR-01, GC43B-WR-02, GC43B-IN-03, GC43B-IN-04, R43-25, R43-26, R43-28, R43-29]
status: complete
requires: [43-12]
key-files:
  modified:
    - src/hayes_verify/run_service_entry.py (commit A)
    - tests/test_run_service_entry.py (commit A)
    - tests/test_run_service_replay.py (commit A)
    - tests/test_run_service_command.py (commit A)
    - tests/suite_estimates.json (commit A)
completed: 2026-10-23
---

# Phase 43 Plan 13: bindings check after build_document and recheck before the demo3-refusal code (GC43B-WR-01/02, IN-03/IN-04)

## Outcome

- **GC43B-WR-01 is closed by commit A (R43-25).** After `build_document` returns, `run` seals
  FAILED `SVC_BOUND_FILES_CHANGED_DURING_RUN` unless both `_bound_files_unchanged` passes and
  `_document_bindings_pinned(document)` holds. A record changed before demo3 reads it and restored
  before the recheck (probes A and A2) is now FAILED, not SEALED.
- **GC43B-WR-02 is closed by commit A (R43-26).** The `FixtureRunRefusedError` handler consults
  `_bound_files_unchanged` first. Over a changed tree a demo3 refusal seals FAILED
  `SVC_BOUND_FILES_CHANGED_DURING_RUN` with a null cause. Over unchanged files it is still
  `SVC_FIXTURE_ASSEMBLY_REFUSED` with demo3's cause (SC1 row unchanged).
- **GC43B-IN-03 and GC43B-IN-04 are closed (R43-28).** The docstrings are corrected, and both 43-12
  load-bearing tests carry the test-only schema `{}` variant (8 variants each).
- **R43-29.** The four existing disarm legs got one inserted line each; no assertion changed.
- Every new check went RED when disarmed in memory (monkeypatch only). No RED was an import or
  attribute error.
- The terminal schema and both goldens are byte-identical.
- Gate (a) reads `526 passed`. Gate (b) reads `4 failed, 1115 passed`; the checker prints
  `UNEXPECTED []` and `ERRORS []`.
- No developer stop was hit, there was no runtime denial, and nothing was rerun.

## N0 and commits

- N0: `268` (measured first, before any edit; no venv python process running).
- Commit A: `88c06a90b6` (`88c06a90b67a968efd6d468dfe739c0478b2e731`), `fix(43-13): bindings check
  after build_document; recheck before the demo3-refusal code (R43-25, R43-26 GC43B-WR-01/02);
  IN-03 docstrings, IN-04 test-only {} (R43-28)`.
- `git show --name-status --format= HEAD`, verbatim:

  ```
  M	src/hayes_verify/run_service_entry.py
  M	tests/suite_estimates.json
  M	tests/test_run_service_command.py
  M	tests/test_run_service_entry.py
  M	tests/test_run_service_replay.py
  ```

- Porcelain: `270` after Task 1 (N0 plus 2 edited), `272` after Task 2/3 edits (N0 plus 4 Python
  files) and N0 plus 5 before the commit; `268` after commit A; `268` before gate (a), before
  gate (b) and after gate (b). It is `269` once this uncommitted SUMMARY exists.

## Task 1 step 1: the record (verbatim outputs)

| Check | Output |
|-------|--------|
| `git rev-list HEAD \| grep -cx eef5b2680a511c1314bb8af9008627e9ffcb50c5` | `1` |
| `git show --name-status --format= eef5b2680a` | `M	.planning/phases/43-terminal-records-the-run-entry/43-RULINGS-REVIEW.md` |
| `grep -c "^## R43-2[5-8]" 43-RULINGS-REVIEW.md` | `4` |
| `git diff --quiet -- 43-RULINGS-REVIEW.md; echo EXIT=$?` | `EXIT=0` |
| `grep -cF '"Check bindings (Recommended)"'` | `1` |
| `grep -cF '"Recheck first (Recommended)"'` | `1` |
| `grep -cF '"Include IN-03 and IN-04 (Recommended)"'` | `1` |
| `git rev-list HEAD \| grep -cx b00b9b962cc848af40151c25eb8badaea7c898a1` | `1` |
| `git show --name-status --format= b00b9b962c` | `M	.planning/phases/43-terminal-records-the-run-entry/43-RULINGS-REVIEW.md` |
| `grep -c "^## R43-29"` | `1` |
| `grep -cF '"Insert one disarm line (Recommended)"'` | `1` |

The four selections, quoted from the record:
- R43-25, header "GC43B-WR-01": **Selection (verbatim):** "Check bindings (Recommended)"
- R43-26, header "GC43B-WR-02": **Selection (verbatim):** "Recheck first (Recommended)"
- R43-28, header "GC43B Info": **Selection (verbatim):** "Include IN-03 and IN-04 (Recommended)"
- R43-29, header "43-13 legs": **Selection (verbatim):** "Insert one disarm line (Recommended)"

Apply script: `sha256sum "$SP/43-13-plan/43-13-apply.py"` printed
`12f61325e787921399c4f19368490fbce93cd2ee9c1622a0b7d2d7036b01d954`. A comparison script
(`$SP/43-13/appendix_compare.py`) parsed the plan's appendix and the script's `STAGES`: 18 edits
each, every one `MATCH`, `RESULT IDENTICAL`.

Plan file sha256 at dispatch: `c606f0de7bf45c1f36c92e8ba11d6f69db28fb0b8820d3093c0726398bf330a6`
(91958 B). The plan pins no sha256 of itself, so the orchestrator's read_first edit
("R43-25 .. R43-29") touched no check.

Backups of the five `files_modified` paths are under `$SP/43-13/backup/`; each backup sha256
equalled its HEAD file (entry src `a1eb5c52...`, entry test `ff656bc1...`, replay `18444af3...`,
command `5fa39a79...`, estimates `738a2d4e...`). No backup was needed.

HEAD `check` output (equal to the ground-truth HEAD column):

```
src/hayes_verify/run_service_entry.py 42356 a1eb5c52bbb3a1db38e4915d5aa6727c4314c61fe5726f89b305b7a62b5bfed7
tests/test_run_service_entry.py 50502 ff656bc1160104d39b8ea101b5bd68cd5910ad4869a05b7113c152436ae6741c
tests/test_run_service_replay.py 24128 18444af3172911951df3f0ac86546601a5cae8b2f9b2bde5c63f52a52ce5f0d7
tests/test_run_service_command.py 37030 5fa39a79f17df5491addb8ff82bcc278a870908d5f63335f2934ba84d459feaf
```

## Stage pre-images and outputs (apply script, verbatim)

Before each stage the `check` mode printed exactly the plan's pre-image row for every file the
stage touches.

```
t1-test tests/test_run_service_replay.py 28951 02f2c1c4e067ebcaea2a9b2e93f93028a2195a7da93458fd0b801f1bfa280140
t1-src src/hayes_verify/run_service_entry.py 42847 02d7462cd8049daf88e7849decc4f432ee5fe13a7276df5084a91133da7a9f1b
t2-test tests/test_run_service_entry.py 56245 5d5e4de15e0c9c1cd50da7b7b9597e853f759ddfa198cf25f2fd7a16d3587bd3
t2-test tests/test_run_service_replay.py 30594 921f1f15fd2f25252de9b5b7a9c723a78ff96588fcf67a70def52829c27a4533
t2-src src/hayes_verify/run_service_entry.py 44199 632b0bcb98bf2ab47e9c8c226e26d34f169406ce241bca37527cffc48aae8e0b
t2-legs tests/test_run_service_entry.py 56417 13fb5f970291fc4730e45dd44b560e8c6865a594b9432267f1a3e81afbd90ed5
t2-legs tests/test_run_service_replay.py 30680 5fde26dde3a2ef8a7ce49749a586c2852fc606efbf0be934a5d8174fee7ea272
t2-legs tests/test_run_service_command.py 37116 1207f861bbb184e79cb54d5be972f08d430302ca3abf3f88af194b2f546fbc22
t3 src/hayes_verify/run_service_entry.py 44626 31bdf0936f3ce6f34da5fc2b076f1a2d6cca02f5f42ae321d7e02b08eb67eff7
t3 tests/test_run_service_entry.py 56506 ae94753b17b8b877b4008839548ed0ab48c36c7e621ef3298ad84dbe1f8f0243
t3 tests/test_run_service_replay.py 30757 b6bbf9684e6fb969b61e11c18e8df0cf3c58c7088837512e6c0be585389bce83
```

The post-`t3` `check` printed the four final rows of the ground truth (command unchanged at
37116 `1207f861...`).

## RED / GREEN evidence (verbatim; every RED is an assertion, none an import or attribute error)

- **RED-1** (`43-13-red-1.txt`, N3 after `t1-test`): `1 failed in 1.97s`, at
  `assert envelope["reason_code"] == "SVC_BOUND_FILES_CHANGED_DURING_RUN", (name, payload)` with
  `E           AssertionError: ('CRITERIA_RULING_RECORD.json', b'{}')` and
  `E           assert 'SVC_FIXTURE_ASSEMBLY_REFUSED' == 'SVC_BOUND_FI...ED_DURING_RUN'`.
- **GREEN-1** (`43-13-green-1.txt`, N3 after `t1-src`): `1 passed in 5.69s`.
- **sc1** (`43-13-sc1.txt`, `-v`): `19 passed in 4.16s`. Row lines, verbatim:
  - `tests/test_run_service_entry.py::test_every_stop_path_seals_exactly_once[failed_assembly_manifest_unusable] PASSED [ 36%]`
  - `tests/test_run_service_entry.py::test_every_stop_path_seals_exactly_once[failed_assembly_bound_input_unreadable] PASSED [ 42%]`
- **verify-1** (`43-13-verify-1.txt`): `60 passed in 39.20s` (entry 36, replay 10, entry gates
  14), including `test_every_stop_code_the_entry_seals_is_in_the_table`,
  `test_the_entry_catches_exception_once_and_never_base_exception` and
  `test_the_entry_spells_no_discovery_or_outcome_token`.
- **RED-2** (`43-13-red-2.txt`, N1 after `t2-test`): `1 failed in 2.37s`, at
  `assert envelope["terminal_state"] == "FAILED", (name, envelope)` with
  `E       AssertionError: ('PER_CONTROL_DESIGN_RECORD.json', {'journal_entry': None, 'package_sha256': 'fc7408e7ddb48c4c00dc1f4891e769f55dd14747b7128fe11c19bea6ac0cc114', 'reason_code': None, 'record_kind': 'RUN_SERVICE_RESULT_ENVELOPE', ...})`
  and `E       assert 'SEALED' == 'FAILED'`.
- **RED-3** (`43-13-red-3.txt`, N2 after `t2-test`): `1 failed in 1.13s`, at the record tuple
  assertion: `E       AssertionError: assert ('SEALED', None, None) == ('FAILED', 'S...NG_RUN', None)`.
- **GREEN-2** (`43-13-green-2.txt`, N1 and N2 after `t2-src`): `2 passed in 4.15s`.
- **forced** (`43-13-forced.txt`, before `t2-legs`): `4 failed, 2 passed in 10.57s`. The four
  failure texts, verbatim:
  1. `test_the_run_bound_file_check_has_one_load_bearing_leg`:
     `>       assert follow_on == (None, True), follow_on` /
     `E       AssertionError: ('SVC_BOUND_FILES_CHANGED_DURING_RUN', True)`
  2. `test_the_bound_file_recheck_is_load_bearing` (leg 2):
     `>       assert disarmed["terminal_state"] == "SEALED", disarmed` /
     `E       AssertionError: {'journal_entry': None, 'package_sha256': None, 'reason_code': 'SVC_BOUND_FILES_CHANGED_DURING_RUN', 'record_kind': 'RUN_SERVICE_RESULT_ENVELOPE', ...}` /
     `E       assert 'FAILED' == 'SEALED'`
  3. `test_the_sealed_replay_bound_file_check_is_load_bearing` (leg 4):
     `>       assert envelope["terminal_state"] == "SEALED", envelope` /
     `E       AssertionError: {'journal_entry': None, 'package_sha256': None, 'reason_code': 'SVC_BOUND_FILES_CHANGED_DURING_RUN', 'record_kind': 'RUN_SERVICE_RESULT_ENVELOPE', ...}` /
     `E       assert 'FAILED' == 'SEALED'`
  4. `test_every_bound_file_check_has_exactly_one_leg`:
     `>       assert follow_on == (None, 0), follow_on` /
     `E       AssertionError: ('SVC_BOUND_FILES_CHANGED_DURING_RUN', 31)`

  These are exactly the four registered failures; N1 and N2 passed.
- **legs** (`43-13-legs.txt`, after `t2-legs`): `6 passed in 10.96s`.
- **verify-2** (`43-13-verify-2.txt`): `77 passed in 52.67s` (entry 37, replay 11, command 15,
  entry gates 14), including `test_the_entry_catches_exception_once_and_never_base_exception` and
  `test_the_entry_spells_no_discovery_or_outcome_token`.
- **in04** (`43-13-in04.txt`, after `t3`): `2 passed in 7.22s`.
- **in04 probe** (`$SP/43-13/in04_probe.py`, `-I`, no test runner; `hayes_verify` asserted inside
  the repository), verbatim:

  ```
  outcome ['returned']
  reason SVC_BOUND_FILES_CHANGED_DURING_RUN state FAILED
  ```

- **single files**: entry `37 passed in 30.98s`; replay `11 passed in 12.94s`; command
  `15 passed in 9.00s`.
- **precommit** (`43-13-precommit.txt`): `44 passed in 31.81s`, 0 failed, 0 errors, including
  `test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line` and
  `test_every_test_file_is_assigned_to_exactly_one_shard`.
- **verify-3** (`43-13-a.txt`): `106 passed in 59.45s`, 0 failed, 0 errors, including each of the
  nine named nodes (`test_a_clean_run_is_sealed_with_21_evaluated_rows`,
  `test_a_sealed_run_replays_byte_for_byte`, `test_the_terminal_golden_is_independently_consistent`,
  `test_every_command_outcome_prints_one_json_envelope`, `test_the_code_table_is_complete_and_shaped`,
  `test_the_replay_codes_equal_their_names`, `test_the_exit_code_table_is_the_ruled_one`,
  `test_every_pinned_file_has_its_blob_at_the_v6_opening_commit`, `test_a_planted_drift_is_reported`).

Lint: `ruff check` and `ruff format --check` on the edited files only, after each task:
`All checks passed!` and `4 files already formatted` (2 files after Task 1).

## Task 3 step 3 and commit A acceptance (verbatim)

- `grep -c "made absolute against"`: `0`; `grep -c "the one fixture read seam of this module"`:
  `1`; `grep -c "opened against the caller's working directory by this module's own reads"`: `1`;
  `awk 'length > 100' ... | wc -l`: `0`.
- `grep -c "with .* as monkeypatch"`: `0`, `0`, `0` (entry, replay, command tests).
- `git diff --numstat HEAD~1 HEAD -- <four Python files>`:

  ```
  45	4	src/hayes_verify/run_service_entry.py
  1	0	tests/test_run_service_command.py
  116	2	tests/test_run_service_entry.py
  127	1	tests/test_run_service_replay.py
  ```

  (identical before the commit with `git diff --numstat`).
- Removed lines (`git diff -U0 HEAD~1 HEAD -- ... | grep '^-' | grep -v '^---'`), count `7`:

  ```
  -relative root reaches the store and is made absolute against the caller's working directory; only
  -`main` refuses a relative or empty path flag (R43-15).
  -    """The parsed fixture manifest; the one read seam of this module (R43-03)."""
  -            if not globals()["_bound_files_unchanged"](repository_root):
  -    assert len(variants) == 7
  -    # Leg 1: each of the seven changes made inside the build is FAILED, with no package.
  -    assert len(variants) == 7
  ```

- `git diff --quiet HEAD~1 HEAD -- docs schemas src/hayes_verify/run_service_terminal.py src/hayes_verify/demo3_fixture_run.py; echo EXIT=$?`: `EXIT=0`.
- Digests: schema `e1f08fb6bf692fee8b71b0894d549f6ab8ca2483f6af469a5a951a58a0dc7056` (85877 B);
  package golden `94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3`; terminal golden
  `f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874` (9862 B).
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?`: `EXIT=0`.
- `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"`: `0`.
- `git ls-files --eol`: `i/lf w/lf` for all five committed paths.
- `tests/suite_estimates.json`: only the three entries changed: command `9.0` /
  `15 passed in 9.00s`; entry `30.98` / `37 passed in 30.98s`; replay `12.94` /
  `11 passed in 12.94s`.

## Task 4: phase gate

Each gate run was started with `run_in_background`. Before each one, the venv-python process
count was `0` and the porcelain count was `268`.

- **Gate (a)** (`43-13-gate-a.txt`): the 21 `tests/test_run_service_*.py` files plus the 12 named
  files and nodes. Summary: `526 passed in 548.22s (0:09:08)`, 0 failed, 0 errors.
- **Gate (b)** (`43-13-gate-b.txt`, `tests/test_demo0_*.py`, `-q -rA -p tests.aa4_suite_netblock`):
  started 2026-10-23T13:57:05Z, finished by 15:24:09Z. Summary:
  `4 failed, 1115 passed in 5214.71s (1:26:54)`. The pytest exit code was 1, which the four
  expected failures produce; the run was judged from the summary line and the checker.
- **Checker output** (`sweep_check.py <gate-b> scripts/suite_shard_tools.py`), verbatim:

  ```
  SUMMARY 4 failed, 1115 passed in 5214.71s (1:26:54)
  FAILED ['tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist']
  UNEXPECTED []
  ERRORS []
  ```

- **`pyproject.toml`:** `git diff --quiet -- pyproject.toml; echo EXIT=$?` prints `EXIT=0`.
- After the gates, the porcelain count is `268` and `git log -1 --format=%H` is commit A,
  `88c06a90b67a968efd6d468dfe739c0478b2e731`.
- **Kernel-Power 506/507:** `Get-WinEvent` on the System log, Ids 506 and 507, from 13:50Z
  onward, returned no events. The run produced its final summary line, so it was not cut off.

## Deviations

1. **[Run form]** The sc1 run used `-v` (not `-q`) so the per-row PASSED lines the acceptance
   criteria quote are printed; verify, precommit and gate runs added `-rA` so named nodes can be
   confirmed from the output. Neither changes what is collected or run.
2. **[Order]** This SUMMARY was written only after gate (b) finished, so no untracked file existed
   in the tree during the porcelain-sensitive DEMO-0 sweep.

Otherwise the plan was executed exactly as written. No developer stop, no runtime denial, no
rerun, no backup restore.

## Supersedes (W4; no old file edited)

| Reference | Was | Now |
|-----------|-----|-----|
| `43-12-PLAN.md:661`, T-43-84 (accept) | "closing the window inside the build would need the digests of the bytes demo3 itself read, which certified demo3 ... does not expose" | False for the three records (GC43B-WR-01): `_assemble` copies those digests into `document["bindings"]`. Superseded by T-43-85 (mitigate: `tests/test_run_service_entry.py::test_the_document_bindings_check_is_load_bearing` and `tests/test_run_service_replay.py::test_a_restored_bound_record_failed_run_replays_its_terminal_record_only`) for the records, and by T-43-86 (accept, the ruled R43-25 residual, with leg 4 of the bindings test asserting it) for the two schemas |
| `43-12-PLAN.md` truth "With `_bound_files_unchanged` rebound to True: a criteria ruling changed inside `build_document` seals SEALED with package 09f45171..." | one predicate disarmed | `_document_bindings_pinned` must be disarmed too (TE3, RE2); the package is unchanged |
| `43-12-PLAN.md` behaviour and test text "seven variants", `len(variants) == 7` (both 43-12 tests) | 7 | 8: the test-only schema `{}` added (R43-28, GC43B-IN-04) |
| 43-09's legs `test_the_run_bound_file_check_has_one_load_bearing_leg` and `test_every_bound_file_check_has_exactly_one_leg` | disarming the pin predicate alone reproduces `09f45171...` | the bindings check is disarmed beside it (TE4, CE1); expected values unchanged |
| `run_service_entry.py` R43-08 bullet "a demo3 refusal ... seals FAILED with SVC_FIXTURE_ASSEMBLY_REFUSED" | every demo3 refusal | qualified by the new R43-25/R43-26 bullet: only over unchanged bound files (the R43-08 bullet's own text is not edited) |
| `43-REVIEW-GAPCLOSURE-2.md` GC43B-WR-01 fix "Add an ABA leg ... to `test_the_bound_file_recheck_is_load_bearing`" | a leg in the 43-12 test | a separate test, `test_the_document_bindings_check_is_load_bearing` (planner choice above) |
| `43-REVIEW-GAPCLOSURE-2.md` GC43B-WR-02 "Otherwise, add an accept row" | accept | superseded by the mitigate row T-43-87 |

No row proved wrong.

## Deferred and unruled

- GC43B-IN-01, GC43B-IN-02 (no disposition).
- CR43-07, CR43-08, CR43-09, CR43-10, CR43-11 (no disposition).
- GC43-IN-05, GC43-IN-06, GC43-IN-07, GC43-IN-08 (no disposition).

## Self-Check: PASSED

- Commit `88c06a90b6` exists on HEAD with exactly the five paths.
- The four final file digests equal the ground truth; schema and goldens byte-identical.
- All scratch evidence files named above exist under `$SP/43-13/`.
- This SUMMARY is left uncommitted, as the plan requires.
