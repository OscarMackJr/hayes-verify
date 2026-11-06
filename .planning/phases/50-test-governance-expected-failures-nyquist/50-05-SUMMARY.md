---
phase: 50-test-governance-expected-failures-nyquist
plan: 05
subsystem: test-governance
tags: [run-service, env-recorder, namespace-rule, rename, self-evidence]
requires: [50-04]
provides:
  - "tests/test_run_service_command.py: UNDRIVEN_OUTCOMES (5 rows), its drivers, and test_the_five_undriven_exits_read_no_environment_variable_at_run_time; _RecordingEnviron records values and __len__"
  - "tests/test_run_service_store_gates.py: rule (c) resolves loads and counts bindings in the binding scope, one report per name; two new named tests"
  - "tests/test_run_service_retained_recovery.py: CR45R2-I1 rename"
  - "tests/test_run_service_retained_gates.py: CR45R2-I3 docstring"
affects:
  - tests/test_run_service_command.py
  - tests/test_run_service_store_gates.py
  - tests/test_run_service_retained_recovery.py
  - tests/test_run_service_retained_gates.py
key-files:
  created: []
  modified:
    - tests/test_run_service_command.py
    - tests/test_run_service_store_gates.py
    - tests/test_run_service_retained_recovery.py
    - tests/test_run_service_retained_gates.py
decisions:
  - "Agent reading, not a ruling: the pre-run 35 row uses the existing empty-fixture driver (P0 tests/test_run_service_command.py:1019-1026), not the :380 OSError plant the plan cites, which drives the post-open BLOCKED 30 row"
  - "Agent reading, not a ruling: the plan's one `_drive_undriven` is two helpers, `_prepare_undriven` and `_arm_undriven`, because the five plants conflict and are undone per row while the recorder stays installed"
  - "Agent reading, not a ruling: R5-IN42-03's dedupe is keyed on the message already reported, not on `name in bound`, which would fail open for a name bound once in one scope and twice in another"
  - "RED rebind target for Task 1: entry._acceptance_digest, row pre_run_unreadable_fixture"
metrics:
  completed: 2026-11-06
  tasks: "3 of 3; 4 commits (the plan predicted 3; see Deviations 5)"
status: COMPLETE (no stop; disclosures 1-5 for the orchestrator's judgement)
---

# Phase 50 Plan 05: run-service self-evidence Summary

The five exits that the env recorder never drove are now driven, under a recorder that also sees
`values` and `len`. None of them reads the environment, so there is no R50-02 / S21 src finding.
Rule (c) of the store gates now polices a namespace-bound name only in its binding scope, and
reports a double binding once. Of the 79 plants, only `namespace_bound_twice` changes (2 messages
to 1), and the `:1826` leg is unchanged and passes. The CR45R2-I1 rename and the CR45R2-I3
docstring are in. No `src/` file was edited.

## Baseline

- `P0` = `fe127057b4`; `N0` = `268`; 0 venv python processes at start.
- S1: `./.venv/Scripts/python.exe -c "import hayes_verify; ..."` printed
  `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- S7 at start and after every commit: `sha256sum CLAUDE.md` printed
  `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`; both developer files ` M`.
- Backups (S3), sha256 equal to the P0 files: command `96e0b04b...190e`, store_gates
  `ef980f2b...2532`, retained_recovery `4d50ef8d...443e`, retained_gates `5906738d...0d41`.

## Commits

| # | Hash | Files | Porcelain after |
|---|------|-------|-----------------|
| 1 | `7706484edd` | `tests/test_run_service_command.py` | 268 |
| 2 | `fa2be5a67d` | `tests/test_run_service_store_gates.py` | 268 |
| 3 | `5dcdd7ff7a` | `tests/test_run_service_retained_recovery.py`, `tests/test_run_service_retained_gates.py` | 268 |
| 4 | `20c2e40361` | `tests/test_run_service_command.py` (comment-only fix, Deviations 5) | 268 |

After every commit, `git show --name-status --format= HEAD` listed exactly that commit's files.
`git diff --quiet -- pyproject.toml src schemas contracts .gitignore` printed `EXIT=0`, and the
conftest/`__init__` check printed `0`. Before each commit, `git diff --quiet HEAD --
.planning/STATE.md` printed `EXIT=0`. At the end,
`git diff --quiet P0 HEAD -- src schemas scripts pyproject.toml .gitignore` printed `EXIT=0`, and so
did the same command with `tests/suite_shards.json` added.
`git diff --numstat P0 HEAD`: command `111 0`, retained_gates `2 0`, retained_recovery `1 1`,
store_gates `104 6`.

## Q8 ledger rows at HEAD (`20c2e40361`)

| # | Change | HEAD file:line |
|---|--------|----------------|
| 1 | `_RecordingEnviron.values` and `.__len__` | `tests/test_run_service_command.py:471-479` (class `:440`) |
| 2 | `UNDRIVEN_OUTCOMES`, `_prepare_undriven`, `_arm_undriven` | `tests/test_run_service_command.py:242-297` (tuple `:245-257`, helpers `:259`, `:271`) |
| 3 | `test_the_five_undriven_exits_read_no_environment_variable_at_run_time` | `tests/test_run_service_command.py:894` |
| 4 | `namespace_binding_problems`: scoped `bound` map, once-per-name report, scoped load check; `_resolving_scope` | `tests/test_run_service_store_gates.py:680-738` (`:715`, `:729`); `_resolving_scope` `:668-677` |
| 4a | `NAMESPACE_SCOPE_RESOLUTION_ARMED: Final = True` with R50-03 comment | `tests/test_run_service_store_gates.py:145-149` |
| 5 | `_bindings_of(name, scope)`: own-body count; P0 `ast.walk` count when the flag is False | `tests/test_run_service_store_gates.py:649-665` |
| 5b | `_bindings_of` docstring (cites R50-03, R50-08) | `tests/test_run_service_store_gates.py:650-652` |
| 6 | `namespace_bound_twice` 2 -> 1 messages; `:1826` leg (now `:1868`) unchanged | `tests/test_run_service_store_gates.py:1868` |
| 7 | plants `:1884-1907`, `_namespace_rule_on` `:1910`, two new tests | `tests/test_run_service_store_gates.py:1915`, `:1929` |
| 8 | rename to `test_replay_of_a_failed_retained_run_keeps_its_bound_cause` | `tests/test_run_service_retained_recovery.py:296` |
| 9 | CR45R2-I3 docstring; comment below it kept | `tests/test_run_service_retained_gates.py:538-539` (comment now `:540-541`) |

`OUTCOMES`, the `:795` test (now `:861`), `MUTATION_PLANTS` and `_ROUND_FIVE_LEGS` are
byte-unchanged. `git diff -U0 P0 HEAD -- tests/test_run_service_command.py | grep -c '^-[^-]'`
printed `0`.

## The five tuple rows

| Case | Exit | terminal_state | reason_code | Source (`path:line`) | Plant |
|------|------|----------------|-------------|----------------------|-------|
| `pre_run_unreadable_fixture` | 35 | None | `SVC_FIXTURE_MANIFEST_UNREADABLE` | `tests/test_run_service_command.py:1130-1137` (P0 `:1019-1026`) | empty fixture directory |
| `mid_run_store_refusal` | 33 | None | `STORE_WRITE_FAILED` | `tests/test_run_service_entry.py:1321-1339` | `store.append_event` refused at `ACQUIRING` |
| `raised_unexpectedly` | 31 | `FAILED` | `SVC_RUN_RAISED_UNEXPECTEDLY` | `tests/test_run_service_command.py:238`, `:309-312`; exit `tests/test_run_service_entry.py:190` | `entry._acquire_document` raises, no seal plant |
| `publish_refused` | 31 | `FAILED` | `SVC_PACKAGE_PUBLISH_REFUSED` | `tests/test_run_service_entry.py:706`, `:735-740`; exit `:181` | `store.publish_package` refused |
| `command_raised` | 36 | None | `SVC_COMMAND_RAISED_UNEXPECTEDLY` | `tests/test_run_service_command.py:326`, `:330` | `_plant_escaping_failure("second_failure_in_the_handler", ...)` |

The mid-run store 33 driver was found with the plan's `git grep -n "EXIT_STORE_REFUSED\|== 33"`.
It is `test_a_store_refusal_mid_run_leaves_the_run_unsealed_with_exit_33`, at
`tests/test_run_service_entry.py:1321`, which asserts exit 33 at `:1339`. Recorded reads on all
five rows: `[]`, as predicted.

## RED evidence (S18, in memory; no file disarmed on disk)

**Task 1:** `$SP/p50-05-red.py _acceptance_digest`. The rebind target is
**`entry._acceptance_digest`**, row **`pre_run_unreadable_fixture`**. Main reaches it through
`globals()["_acceptance_digest"]`. None of the five plants rebinds it; they rebind
`store.append_event`, `entry._acquire_document`, `store.publish_package` and `entry._seal`. The
stand-in calls `os.environ.get("HAYES_P50_PLANT")` and then delegates. Output (`p50-05-red.txt`),
verbatim:
```
[planted read in entry._acceptance_digest] FAILED: AssertionError: ('pre_run_unreadable_fixture', [('get', 'HAYES_P50_PLANT')])
    at test_run_service_command.py:923 in test_the_five_undriven_exits_read_no_environment_variable_at_run_time: assert path_reads == [], (case_name, path_reads)
    stand-in calls while planted: 5
[entry._acceptance_digest restored] PASSED
RESULT: OK
```

**Task 2:** `$SP/p50-05-red-t2.py`. It sets `NAMESPACE_SCOPE_RESOLUTION_ARMED = False` on the loaded
module object, which is the P0 rule. Output (`p50-05-red-t2.txt`), verbatim:
```
[scope test, rule at P0 (flag False)] FAILED: AssertionError
    at test_run_service_store_gates.py:1919 in test_a_namespace_name_is_resolved_in_its_binding_scope: assert _namespace_rule_on(NAMESPACE_IN_ANOTHER_SCOPE) == []
[scope test, restored] PASSED
[load-bearing test, rule at P0 (flag False)] FAILED: AssertionError
    at test_run_service_store_gates.py:1933 in test_the_namespace_scope_rule_is_load_bearing: assert _namespace_rule_on(NAMESPACE_IN_ANOTHER_SCOPE) == []
[load-bearing test, restored] PASSED
RESULT: OK
```
The load-bearing test's own in-memory disarm, through the `monkeypatch` parameter, passes in every
run.

**Recorder control (T-50-39):** with the extended recorder and before any other change,
`test_the_command_reads_no_environment_variable_at_run_time` alone gave `1 passed in 2.73s`
(`r50-05-t1-pre.txt`).

## Plants script (T-50-41)

`$SP/p50-05-plants.py`. Its P0 baseline is `git show fe127057b4:tests/test_run_service_store_gates.py`
written to `$SP/p50-05-store-gates-P0.py`, whose sha256 `ef980f2b...2532` equals the P0 backup.
Output (`p50-05-plants.txt`), verbatim:
```
plants: 79; cases with the real store: 80
  namespace_bound_twice: P0 ['namespace name bound more than once: n', 'namespace name bound more than once: n'] -> new ['namespace name bound more than once: n']
differing cases 1: namespace_bound_twice 2 -> 1
expected message present: P0 79/79, new 79/79
real store: P0 [], new []
flag-False lists equal the P0 lists: True (80 cases)
  research plant: P0 ['attribute of a namespace: get'] -> new []
  review reproduction: P0 ['namespace name bound more than once: namespace', 'attribute of a namespace: get'] -> new []
  positive control: P0 ['attribute of a namespace: get'] -> new ['attribute of a namespace: get']
  bound twice: P0 ['namespace name bound more than once: n', 'namespace name bound more than once: n'] -> new ['namespace name bound more than once: n']
  once in a, twice in b: P0 ['namespace name bound more than once: n', 'namespace name bound more than once: n'] -> new ['namespace name bound more than once: n']
RESULT: OK
```
Every figure matches `50-PREREGISTRATION.md` § F and the plan. The last line is an agent check, not
a plan figure (Deviations 4).

## Runs (final summary lines, verbatim)

| Output | Scope | Final line |
|--------|-------|------------|
| `r50-05-t1-pre.txt` | `:795` test alone, extended recorder | `1 passed in 2.73s` |
| `r50-05-t1-new.txt` | new command test alone | `1 passed in 1.42s` |
| `r50-05-t1.txt` | command file (Task 1 content) | `21 passed in 10.18s` |
| `r50-05-t1-len.txt` | line length after commit 1 | `8 passed in 6.09s` |
| `r50-05-t2.txt` | store_gates file | `107 passed in 3.85s` |
| `r50-05-t2-len.txt` | line length after commit 2 | `8 passed in 3.49s` |
| `r50-05-all.txt` | all 39 `tests/test_run_service_*.py` (at `5dcdd7ff7a`) | `1416 passed in 972.61s (0:16:12)` |
| `r50-05-t1-fix.txt` | command file after the comment fix | `21 passed in 32.46s` |
| `r50-05-floor.txt` | partition + completeness + line length (at `20c2e40361`) | `23 passed in 55.41s` |

`r50-05-all.txt` has 0 FAILED and 0 ERROR lines. Its `-rA` list shows PASSED for
`test_replay_of_a_failed_retained_run_keeps_its_bound_cause`,
`test_the_transport_importer_gate_is_load_bearing` and
`test_every_pinned_file_has_its_blob_at_the_v6_opening_commit`. 1416 is 50-03's 1413 plus the 3
new tests. `r50-05-floor.txt` has 0 FAILED and 4 completeness PASSED lines, so D40-07 is unaffected.
Before the rename, `git cat-file -e 409ceff8a2:tests/test_run_service_retained_recovery.py` exited
128 (absent), and the old-name `git grep` over `tests scripts .planning/suite-runtime` found only
the def line.

## Floor (S13)

`[('shard-1', 8), ('shard-2', 755), ('shard-3', 751), ('shard-4', 896), ('shard-5', 806), ('shard-6', 1669)]`.
Every figure equals `50-PREREGISTRATION.md` § I, with shard-6 at `1669`, margin 66 against the
recorded 1735.

## Figures that differed

None of the registered figures. Two figures are measurements and were not predicted. The all-run
took 972.61 s, against 50-03's 616.15 s for 1413 tests. The command file took 32.46 s on the fix
rerun, against 10.18 s on the first.

## src findings (S21)

None. All five newly driven exits recorded `[]`. The existing test passed with the extended
recorder. Nothing in `src/` was edited.

## Deviations and disclosures (for the orchestrator's judgement)

1. **The pre-run 35 driver (agent reading, not a ruling).** The plan cites
   `tests/test_run_service_entry.py:380` ("planted `OSError`"). That line is `_raise_os_error`,
   which `_drive` uses only through `_first_call_then` for `blocked_fixture_unreadable`: the clean
   manifest on the first call, then `OSError`. The MATRIX gives that case as BLOCKED, exit 30 (`:112-118`),
   not a pre-run 35. The existing R43-03 pre-run 35 driver is the empty fixture directory.
   `test_a_bad_ledger_answers_33_before_an_unreadable_fixture_manifest`, through `main`, asserts
   `(35, "")` and `SVC_FIXTURE_MANIFEST_UNREADABLE` for it (P0 `:1019-1026`, HEAD `:1130-1137`).
   The entry MATRIX row `fixture_unreadable_before_run` asserts the same at
   `tests/test_run_service_entry.py:219-227`, `:466-469`. Loading that empty directory raises an
   `OSError` (no `manifest.json`) inside `_fixture_manifest`. I used it, with the exit and reason
   the plan registers. No plant was invented.
2. **Two helpers instead of `_drive_undriven` (agent reading).** The five plants conflict. Rows 3
   and 5 both rebind `entry._acquire_document`, and row 2's `append_event` refusal would break the
   other rows. So each row's plant goes on its own `pytest.MonkeyPatch()`, armed inside the
   recorder window and undone in `finally` before the next row (S9's second form). The recorder
   stays installed through the `monkeypatch` parameter until the one `monkeypatch.undo()`.
   `_prepare_undriven` builds every argv before the window, and `_arm_undriven` arms one row.
   Ledger row 2 says "the drivers it needs".
3. **The new test asserts slightly more than the plan's minimum.** Per row it also checks
   `terminal_state` and `reason_code` against the tuple, and `run_id is not None` for the mid-run
   row. It also asserts the whole-window `reads == []`, as the `:795` test does. All of this is in
   the new test only, and no existing assertion changed.
4. **R5-IN42-03 dedupe (agent reading).** The review's literal fix, "only report when
   `name not in bound`", fails open: a name bound once in `a()` and twice in `b()` would never be
   reported. The rule instead appends the message only if it is not already in `problems`. When
   the flag is False, every binding reports, as at P0. The plants script's last line shows the
   case reported once.
5. **A fourth commit, comments only (my error, Rule 1).** Commit 1's source comments on the
   tuple rows cited `tests/test_run_service_command.py` lines at P0 (`:1019-1026`, `:252-255`,
   `:269`, `:273`). My own insertion above them had shifted them. Commit `20c2e40361` corrects
   them to `:1130-1137`, `:309-312`, `:326`, `:330` (3 lines changed, 0 added; ruff clean). The
   command file was rerun afterwards (`21 passed in 32.46s`), and the floor run came after it.
   Its additive check against P0 still prints `0`. The plan predicted three commits.
6. **S24 (agent reading).** `namespace_binding_problems`'s docstring (`:681-686`) was read
   against the new behaviour and left unchanged. It says the name "is loaded only as the value of
   a subscript", which still holds for loads of the namespace binding. I found no other false
   prose, so there was no S24 stop.

## Known Stubs

None.

## Self-Check: PASSED

- Files: all four modified test files exist at HEAD. This SUMMARY is at
  `$PH/50-05-SUMMARY.md`, uncommitted, for the orchestrator.
- Commits: `7706484edd`, `fa2be5a67d`, `5dcdd7ff7a` and `20c2e40361` are each in
  `git log --oneline fe127057b4..HEAD`.
