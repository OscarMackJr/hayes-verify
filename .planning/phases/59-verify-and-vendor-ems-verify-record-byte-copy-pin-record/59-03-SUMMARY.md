---
phase: 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record
plan: 03
subsystem: ems-v2-verify-record
tags: [EVER-01, D59-01, D59-04, R59-01, R59-03]
requires: ["59-02"]
provides: ["59-EVER01-RECORD.md (EV59-R)", "tests/test_ems_v2_verify_record.py (EV59-T)"]
affects: ["tests/suite_shards.json shard-3"]
tech-stack:
  added: []
  patterns: ["RULES table + in-memory test_<rule>_is_load_bearing legs via monkeypatch.context()"]
key-files:
  created:
    - .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EVER01-RECORD.md
    - tests/test_ems_v2_verify_record.py
  modified:
    - tests/suite_shards.json
decisions:
  - "PROMPT is the prompt with its own trailing space plus 8 spaces (9 spaces after `>`), measured on the committed record; see Deviations"
metrics:
  completed: 2026-11-20
  duration: "about 10 min (Task 2, executor)"
---

# Phase 59 Plan 03: EVER-01 verify record and its committed check Summary

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md (Task 1 orchestrator-run; Task 2 executor)

The developer's three EMS verify outputs are committed verbatim, by script, in `59-EVER01-RECORD.md`. A committed
pytest check, `tests/test_ems_v2_verify_record.py`, now asserts them with rules V1-V9, and each rule is proven
load-bearing in memory. This summary rules on nothing.

## Commits

| Task | Commit | Subject | name-status |
|------|--------|---------|-------------|
| 1 (orchestrator) | EV59-R `42d8dc050d84ea7d1f6b0e8c67efc06212c39afe` | docs(59-03): EVER-01 verify record -- developer paste verbatim by script (1264 B, sha256 8c4f21a6), D59-01 disclosures (EVER-01, SC2) | `A 59-EVER01-RECORD.md` |
| 2 (executor) | EV59-T `b550b895233c569e1c0987eb8eb8ec8aefa472ca` | test(59-03): EVER-01 verify-record check, rules V1-V9 with in-memory load-bearing legs; R59-01 shard-3 row (EVER-01, D59-04) | `A tests/test_ems_v2_verify_record.py`, `M tests/suite_shards.json` |

## Task 1 (orchestrator-run, as reported in the dispatch prompt)

- The record's sha256 is `d97532f588cab7d6b53e5ee3306022c7c1720d16da9ed1509b2b6661c185d4b0`. The paste is 1264 bytes with sha256
  `8c4f21a692de629abc1a85b9cd8a9a535e2e96bce407e100f904bd374c6e2bd5`.
- Results: step_a_validate_at_pin PASS, step_b_validate_at_87a46d1 PASS, step_c_notice_check PASS.
- The Task 1 verify printed `FENCE_OK` and `TASK1_OK`.
- The D59-01 disclosures are in the record: the paste came from the developer's own terminal, not through `!`, and was
  transcribed through model text.

## Task 2 (executor)

- `tests/test_ems_v2_verify_record.py` contains `parse_record`, `RULES` V1-V9 and `verify_record_problems`. It has 12
  tests, and the measured collected count is **12**, matching the expected 12:
  - `test_the_record_has_no_problems`
  - `test_the_record_on_disk_is_the_committed_blob` (`resolve_head_commit` + `blob_at_commit` + `read_blob_bytes`)
  - `test_the_rules_table_is_exactly_v1_to_v9`
  - nine `test_the_<name>_rule_is_load_bearing(monkeypatch)` legs: armed, disarmed with
    `monkeypatch.context()` + `setitem(RULES, tag, lambda parsed: [])`, then restored
- Shape checks: ruff check on the new file only printed `All checks passed!` and `SHAPE_OK`. The file has no tab, no CR, no line
  over 100, no `as monkeypatch`, no star import, no `subprocess`, no `skip`, and none of the forbidden strings.
- Manifest row: `$SCRATCH/59-03-shard-row.py` (bytes, temp + `os.replace`) inserted the row before
  `tests/test_evaluation.py`, after `tests/test_demo3_seam_isolation.py`. It sits at index 39, and shard-3 now has 52 rows
  (51 before). The diff is exactly one added line. The script asserted that the JSON parses, that shard-3 is sorted, and that
  the parsed manifest minus the row equals the original. `collected` and `seconds` were not touched.

### RED evidence

The test file was first written with `RULES = {}` and no rule functions yet. Then
`pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_verify_record.py` was run, with process count 0 before it:
`PYTEST_EXIT=1`, `10 failed, 2 passed in 0.45s`.

- All nine `_is_load_bearing` legs failed at the armed assertion
  `assert _has_tag(verify_record_problems(mutant), tag)` with `where False = _has_tag([], 'V1')` ... `'V9'`.
- `test_the_rules_table_is_exactly_v1_to_v9` failed with `assert [] == ['V1', ...]`.
- There was no ImportError, no collection error and no missing file. The two record tests passed, which is expected,
  because they do not depend on the rules.

An earlier RED attempt had the V2 leg failing at `assert mutant != text`, not at the armed assertion. That failure was
caused by the prompt-width issue below and is not counted as RED evidence. The run above, made after the fix, is the
recorded RED.

### GREEN

- Targeted background run, unpiped, process count 0
  (`tests/test_ems_v2_verify_record.py tests/test_suite_shard_partition.py`): `PYTEST_EXIT=0`, final line
  `23 passed in 1.92s`, 0 FAILED/ERROR.
- 9 `PASSED ..._rule_is_load_bearing` nodes.
- 12 `PASSED tests/test_ems_v2_verify_record.py` nodes.
- `PASSED tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard`.

### Dispatch check

`59-DISPATCH-CHECK.py.txt --end b550b895233c569e1c0987eb8eb8ec8aefa472ca` exited 0 and printed:

```
PLANS 6
PROBLEMS 0
```

### Post-row run (POST_ROW_FILES, W7/W8)

- Launched in the background right after EV59-T, unpiped, process count 0.
- Result: `PYTEST_EXIT=0`, final line `268 passed in 341.76s (0:05:41)`.
- FAILED/ERROR nodes: 0, and the baseline `59-EREG-BASELINE-RUN.txt` also has 0. The set of red nodes not red at the
  baseline is empty, so there is no `STOP_NEW_RED_FINDING`.

## Deviations from Plan

**1. [Rule 1 - Bug] PROMPT width.** The plan specifies `PROMPT = "(.venv) PS C:\\Users\\OMack\\ems>" + " " * 8`. The committed
record, measured by bytes, has **9** spaces between `>` and each of the five commands: the PowerShell prompt's own
trailing space plus the 8 the plan counts. With the plan's literal constant, every command parsed with a leading
space, so V2's comparison against `EXPECTED_COMMANDS` and the V2 mutant would not have matched. PROMPT was set to
`"(.venv) PS C:\\Users\\OMack\\ems> " + " " * 8`, and a comment states the measurement.

The paste bytes themselves are unaffected: the sha256 and length match the pre-registered values, which are the STOP
criteria. The pre-registered prose "followed by 8 spaces" counts after the prompt's own space. This is reported for
the orchestrator and developer, not ruled on here.

**2. V2 mutant wording.** The fourth command's branch name was changed by appending `-x` in the prompt line only
(`PROMPT + "git checkout " + EMS_BRANCH + "\n"`). V7's one-character alteration changes the last character of the pin
(`d` to `e`).

Otherwise the plan was executed as written.

## Known Stubs

None.

## Snapshots

- Porcelain count was 268 before Task 2 and after EV59-T.
- `git diff | sha256sum` is `d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62`, unchanged.
- The after-snapshots are taken after this SUMMARY's commit.
