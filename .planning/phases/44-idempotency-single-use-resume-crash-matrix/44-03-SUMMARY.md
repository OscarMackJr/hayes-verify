---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 03
subsystem: run-service recovery
tags: [recovery, decision-table, purity, tripwire, D44-18, IDEM-05, IDEM-06]
requires:
  - src/hayes_verify/run_service_lifecycle.py (state constants)
provides:
  - src/hayes_verify/run_service_recovery.py (ACTIONS, RULES, decide, DRIFT_BINDINGS, CAUSE_OF_BINDING, manifest_drift, missing_accept_states)
affects:
  - plans 44-04, 44-05, 44-07 (the entry wires `decide`), 44-08, 44-09 (crash residues)
tech-stack:
  added: []
  patterns: [hand-written first-match table, exact-closure gate with planted controls]
key-files:
  created:
    - src/hayes_verify/run_service_recovery.py
    - tests/test_run_service_recovery.py
    - tests/test_run_service_recovery_gates.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "R44-18: load-bearing drop runs for the 8 non-fallback rows; R2, R4, R7 pinned by literal in a new test"
  - "R44-19: boundaries numstat is 8/2 (the Phase 43 docstring closing line and the 58 assert)"
  - "R44-20: a new suite_estimates.json entry for tests/test_demo1a_profile_boundaries.py"
metrics:
  completed: 2026-10-25
  tasks: 2
  files: 6
---

# Phase 44 Plan 03: Pure recovery decision table Summary

A pure, hand-written, 11-row first-match table (`decide`) maps every one of the 960 on-disk shapes to
one of eight recovery actions. The plan also adds the D44-10 drift compare and the accept-state
helper. The module's closure is pinned to exactly `{__future__, typing, hayes_verify}`, and the
tripwire goes 58 -> 59 in the module's own commit.

## Baseline and commit

- N0 = **268**, measured first: HEAD `e5624086d7` at dispatch, then `54dcf3f6a9`, `c1919e4302` and
  `82ecb478f3` after the three ruling commits.
- Commit: **`5dfa5a9b8e`**: `feat(44-03): pure total recovery decision table with its closure gates;
  tripwire 58 -> 59 (D44-18)`.
- `git show --name-status --format= HEAD`: `A src/hayes_verify/run_service_recovery.py`,
  `M tests/suite_estimates.json`, `M tests/suite_shards.json`,
  `M tests/test_demo1a_profile_boundaries.py`, `A tests/test_run_service_recovery.py`,
  `A tests/test_run_service_recovery_gates.py`.
- After the commit:
  - porcelain is **268** (= N0);
  - `git diff --quiet -- pyproject.toml contracts .gitignore` prints **EXIT=0**, and so does the
    same check with `src schemas` added;
  - the conftest/`__init__` check prints `0`;
  - no deletions.
- Task 1 and Task 2 share the one commit, as the plan directs.

## RULES as committed

```python
# Written out by hand, eleven rows, first match wins, no loop or comprehension. Columns:
# manifest_present, chain_intact, last_state, ledger, package_present, terminal_present,
# seal_intact, action. ANY (None) matches anything; a frozenset matches its members.
RULES: Final[tuple[tuple[object, ...], ...]] = (
    (False, ANY, ANY, ANY, ANY, ANY, ANY, START_FRESH),  # R1
    (True, False, ANY, ANY, ANY, ANY, ANY, REFUSE_NOT_INTACT),  # R2
    (True, True, _FINAL, ANY, ANY, True, True, RETURN_DUPLICATE),  # R3
    (True, True, _FINAL, ANY, ANY, ANY, ANY, REFUSE_NOT_INTACT),  # R4
    (True, True, _PRE_OR_POST, ANY, ANY, True, ANY, FINISH_SEAL),  # R5
    (True, True, _EVAL, _THIS_OR_ABSENT, True, False, ANY, VERIFY_PACKAGE_THEN_SEAL),  # R6
    (True, True, ANY, ANY, True, False, ANY, REFUSE_NOT_INTACT),  # R7
    (True, True, _PRE, _ABSENT, False, False, ANY, RESUME),  # R8
    (True, True, _PRE, _OTHER, False, False, ANY, SEAL_BLOCKED_SPENT),  # R9
    (True, True, _AUTH, _THIS, False, False, ANY, SEAL_FAILED_INTERRUPTED),  # R10
    (True, True, _POST, _THIS_OR_ABSENT, False, False, ANY, SEAL_FAILED_INTERRUPTED),  # R11
)
```

The named frozensets are literal sets of `lifecycle.<STATE>` attributes and `LEDGER_*` constants:

| Name | Members |
|---|---|
| `_PRE` | `{None, RECEIVED, VALIDATED, AUTHORIZED}` |
| `_POST` | `{CONSUMED, ACQUIRING, EVALUATING}` |
| `_FINAL` | `{SEALED, BLOCKED, FAILED}` |
| `_PRE_OR_POST` | the seven members of `_PRE` and `_POST` together |
| `_EVAL` | `{EVALUATING}` |
| `_AUTH` | `{AUTHORIZED}` |
| `_ABSENT` | `{LEDGER_ABSENT}` |
| `_OTHER` | `{LEDGER_OTHER_RUN}` |
| `_THIS` | `{LEDGER_THIS_RUN}` |
| `_THIS_OR_ABSENT` | `{LEDGER_THIS_RUN, LEDGER_ABSENT}` |

Module sha256 at commit: `e05af2605d095b4b7b5587b14c5ba8e926518f92f7966779b817736e39644f85`. It is
unchanged since the R44-18 stop.

## Summary lines (verbatim)

| Run | File | Summary line |
|---|---|---|
| DEMO-0 before (Task 1, W-4) | `$SP/44-03-demo0-before.txt` | `2 failed, 103 passed in 1943.41s (0:32:23)` |
| Task 1 verify, first (pre-R44-18) | `$SP/44-03-t1-verify.txt` | `1 failed, 15 passed in 0.62s` (stop DS-11) |
| Task 1 verify, after R44-18 | `$SP/44-03-t1-verify-2.txt` | `17 passed in 0.56s` |
| S9 sweep node, after the test-file edit | `$SP/44-03-sweep-1.txt` | `1 passed in 49.12s` |
| S9 sweep node, after the gates file and boundaries edit | `$SP/44-03-sweep-2.txt` | `1 passed in 44.00s` |
| single: `tests/test_run_service_recovery.py` | `$SP/44-03-run_service_recovery-single.txt` | `11 passed in 0.24s` |
| single: `tests/test_run_service_recovery_gates.py` | `$SP/44-03-run_service_recovery_gates-single.txt` | `7 passed in 1.18s` |
| single: `tests/test_demo1a_profile_boundaries.py` | `$SP/44-03-demo1a_profile_boundaries-single.txt` | `23 passed in 7.66s` |
| Task 2 verify | `$SP/44-03-a.txt` | `83 passed in 15.15s` |
| post-commit gates | `$SP/44-03-post.txt` | `60 passed in 59.31s` |
| DEMO-0 after (Task 2, W-4) | `$SP/44-03-demo0-after.txt` | `2 failed, 103 passed in 1436.74s (0:23:56)` |

`$SP` = `C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/f25859e8-61d9-4a63-b574-4e534a5ee723/scratchpad`.

## DEMO-0 targeted check (W-4)

- **Before.** The run went from 2026-10-24T20:25:02Z to 2026-10-24T20:57:27Z. The module file was
  first created at 2026-10-24T20:57:44Z, after the run ended.
- **After.** The run went from 2026-10-25T01:50:26Z to 2026-10-25T02:14:23Z.
- Failing ids before:
  - `FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`
  - `FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`
- Failing ids after: the same two.
- The `diff` of the two sorted sets prints only `EXIT=0`.

## Planted-module messages against the pre-registered ground truth

All of the following are confirmed by passing assertions in
`tests/test_run_service_recovery_gates.py`. Each plant uses the module's own import lines plus one
item.

- The module itself: `closure_problems(..., {"__future__", "typing", "hayes_verify"})` is `[]`, and
  `first_party_imports` is `{"hayes_verify.run_service_lifecycle"}`.
- `adds_os` gives `["extra imports: ['os']"]`.
- `adds_socket` gives `["extra imports: ['socket']"]`.
- `calls_open` gives `["dynamic/IO call sites: ['open']"]`.
- `adds_chain` gives `["extra imports: ['datetime', 'hashlib', 'json', 're']"]`. Its
  `first_party_imports` is `{"hayes_verify.run_service_chain", "hayes_verify.run_service_lifecycle"}`.
  Both match the pre-registered figures.
- The other pre-registered figures:
  - the boundaries file collects 23 tests;
  - `chain.MANIFEST_FIELDS` is the ten `DRIFT_BINDINGS` plus `record_kind` and `run_id`;
  - every action, ledger and cause name is not success-shaped and is not a `CONTROL_OUTCOMES` token;
  - every cause matches `CAUSE_CODE_PATTERN`.

## Acceptance greps

| Check | Result |
|---|---|
| test functions in `tests/test_run_service_recovery.py` | `11` (see deviation 1) |
| `with .* as monkeypatch` in that file | `0` |
| import lines in the module | `3` |
| `^RULES: Final` in the module | `1` |
| quoted state literals in the module | `0` |
| `EXIT_` in the module | `0` |
| `__file__`, `print(`, `open(`, `compile(` in the module | `0` |
| test functions in `tests/test_run_service_recovery_gates.py` | `7` |
| `len(outside) == 59` in the boundaries file | `1` |
| `len(outside) == 58` in the boundaries file | `0` |
| `len(outside - new_since_phase_23) == 35` in the boundaries file | `1` |
| `"run_service_recovery.py",` in the boundaries file | `1` |
| `D44-18` in the boundaries file | `1` |
| boundaries-file numstat | `8	2` (see deviation 2) |

## Deviations from Plan

The three rulings are R44-18, R44-19 and R44-20 in `44-RULINGS-EXECUTE.md`. Each was ruled by the
developer at the orchestrator's own AskUserQuestion. The PLAN file was not edited.

1. **Plan-text deviation, R44-18 (DS-11).**
   - **Problem:** `test_dropping_a_rule_changes_a_hand_written_row`, as written in the plan, cannot
     pass. R2, R4 and R7 return `REFUSE_NOT_INTACT`, which is the fallback action, and no later row
     matches the inputs they decide. Dropping any of them changed **0** of 960 decisions; they decide
     240, 54 and 38 inputs. Measured by `$SP/44-03-loadbearing.py`, output in
     `$SP/44-03-loadbearing.txt`.
   - **Ruled:** the drop-and-compare runs only for rows whose action is not `"REFUSE_NOT_INTACT"`,
     spelled literally. That is 8 rows, asserted as `dropped == 8`, and the `monkeypatch.undo()`
     restore leg is kept. A new test, `test_the_fallback_equivalent_rows_are_pinned`, asserts
     `len(RULES) == 11` and pins `RULES[1]`, `RULES[3]` and `RULES[6]` to literal tuples.
   - **Consequence:** the file's test count rises from the plan's 10 to **11**. The table and the
     module are unchanged.
   - **T-44-12c mitigation reference** becomes
     `tests/test_run_service_recovery.py::test_dropping_a_rule_changes_a_hand_written_row` (8
     non-fallback rows, in-memory rebinding of `RULES`) and
     `::test_the_fallback_equivalent_rows_are_pinned` (R2, R4, R7 by literal).
2. **Plan-text deviation, R44-19 (DS-12).**
   - **Problem:** the plan required exactly 1 removed line in the boundaries file. That is not
     possible, because adding the docstring paragraph after the Phase 43 paragraph rewrites the line
     carrying the closing `"""`.
   - **Ruled:** accept the measured `8	2`. The 2 removed lines are the Phase 43 closing line
     (re-added without its closing quotes) and `assert len(outside) == 58`. No other line was
     removed.
3. **R44-20 (DS-13).**
   - **Problem:** `tests/suite_estimates.json` had no entry for
     `tests/test_demo1a_profile_boundaries.py` (shard-5) to refresh.
   - **Ruled:** add a new entry from its single-file run, in sorted position:
     `{"path": "tests/test_demo1a_profile_boundaries.py", "seconds": 7.66, "summary_line": "23 passed in 7.66s"}`.
   - Shard-6 `collected` (1735) and `seconds` (2923.06) are unchanged.

## Process notes

- **Guard retry under R44-17.** My first DEMO-0 baseline launch was denied with the exact R44-17
  message, "a pytest is already running (or the process query timed out)...". The venv python count
  was 0; that was stop DS-10. After the R44-17 ruling I waited well over ten seconds, confirmed the
  count printed `0`, and re-ran the byte-identical command once. It was not denied. That was the
  only occurrence.
- **Developer stops.** Three S15 stops occurred during execution: DS-10, DS-11 and DS-12/DS-13. Each
  was resumed after the developer's ruling.
- **Execution rules.**
  - The test-file edits were lint-clean (`ruff check` and `ruff format --check`); no `--fix` was used.
  - Background runs were read only after their completion notice, one test process at a time.
  - No tracked file was edited to disarm a rule.
  - Backups and sha256 of the three edited existing files are in `$SP/44-03-bak-*` and
    `$SP/44-03-bak.sha256`.
- **Estimate entries** were added for both new files: `tests/test_run_service_recovery.py` with
  0.24 s / `11 passed in 0.24s`, and `tests/test_run_service_recovery_gates.py` with 1.18 s /
  `7 passed in 1.18s`.

## Known Stubs

None.

## Self-Check: PASSED

- All six committed paths exist at `5dfa5a9b8e`.
- `git log` contains `5dfa5a9b8e`.
- The porcelain count is N0 + 1, the uncommitted SUMMARY.md.
