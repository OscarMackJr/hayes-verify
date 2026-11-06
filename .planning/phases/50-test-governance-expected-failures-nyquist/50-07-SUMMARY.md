---
phase: 50-test-governance-expected-failures-nyquist
plan: 07
subsystem: test-governance
tags: [expected-failures, suite-shard-tools, union-check, measure-record, D50-04, HXF-02]
requires: [50-06]
provides:
  - "scripts/suite_shard_tools.py: V61_EXPECTED_FAILED_IDS (13, equal to EXPECTED_FAILED_IDS in order), the default of union_problems and the source of measurement_record's known_failed_ids"
  - "tests/test_suite_shard_six_tools.py: V61_KEPT_THIRTEEN and two new tests (literal pin; a fixed id failing again is reported)"
  - "50-XF-KEPT-RECORD.md and 50-XF-KEPT-CHECK.py.txt"
affects: [scripts/suite_shard_tools.py, tests/test_suite_shard_six_tools.py]
key-files:
  created:
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-XF-KEPT-RECORD.md
    - .planning/phases/50-test-governance-expected-failures-nyquist/50-XF-KEPT-CHECK.py.txt
  modified:
    - scripts/suite_shard_tools.py
    - tests/test_suite_shard_six_tools.py
decisions:
  - "Agent reading, not a ruling: the prior-record re-check (:835-837 at 3007882d36) keeps reading EXPECTED_FAILED_IDS (see § Agent readings)"
  - "Agent reading, not a ruling: the no-default RED plugin also rebinds union_problems in main's own globals, because runpy.run_path returns a copy of the module globals"
metrics:
  completed: 2026-11-06
  tasks: "3 of 3; 3 commits"
status: COMPLETE (no stop)
---

# Phase 50 Plan 07: the live expected-failure constant (D50-04) Summary

This plan adds `V61_EXPECTED_FAILED_IDS`, the live expected-failure constant D50-04 rules. All five
clusters were kept (`50-CHECKPOINT-XF.md`), so the constant equals `EXPECTED_FAILED_IDS` element by
element and in order. It is now the default of `union_problems` (and so of `union-check` and
`measure-record`) and the source of the record's `known_failed_ids`. Two new tests pin it by
literal and show that an id ruled fixed and then failing again is reported. A record places each
kept id beside its diagnosis entry and its verbatim ruling, and a check verifies the record.

## Baseline

| Figure | Value |
|---|---|
| `P0` (HEAD at start) | `88fd75f2e0` |
| `N0` (porcelain) | `268` |
| venv python processes | `0` |
| `sha256sum CLAUDE.md` | `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2` |
| interpreter | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` |

## Commits

| Task | Commit | Files | Porcelain after |
|---|---|---|---|
| 1 | `4c97f3a4b6` feat(50-07): the live expected-failure constant, all 13 kept, as the tool's default (D50-04, HXF-02) | `M scripts/suite_shard_tools.py` | `268` |
| 2 | `e3bfb8a296` test(50-07): pin the live expected-failure constant and its default (D50-04) | `M tests/test_suite_shard_six_tools.py` | `270` (see Deviations) |
| 3 | `edabc8216f` docs(50-07): each kept expected failure with its diagnosis entry, verbatim ruling and index (D50-04, HXF-02) | `A 50-XF-KEPT-CHECK.py.txt`, `A 50-XF-KEPT-RECORD.md` | `268` |

After every commit: `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` printed
`EXIT=0`, `git diff --quiet HEAD -- .planning/STATE.md` printed `EXIT=0` before the commit, the
conftest/`__init__` count printed `0`, and S7 held (the CLAUDE.md sha256 above, both ` M` lines).

## Task 1: the constant and its defaults

`V61_EXPECTED_FAILED_IDS` is at `scripts/suite_shard_tools.py:270-328`. It is a literal tuple of 13
strings, each split by implicit concatenation. One comment line per cluster names the cluster, the
diagnosis heading lines and the checkpoint ruling line (for example
`# reflog: 50-XF-DIAGNOSIS.md:122, :137, :149, :161; 50-CHECKPOINT-XF.md:42`). The diff is 61
lines added and 2 removed. The two removed lines, quoted:

```
-def union_problems(whole_ids, run_texts, expected_failed=EXPECTED_FAILED_IDS):
-        "known_failed_ids": sorted(EXPECTED_FAILED_IDS),
```

The Grep tool finds `expected_failed=V61_EXPECTED_FAILED_IDS` once (`:457`) and
`sorted(V61_EXPECTED_FAILED_IDS)` once (`:595`). `sorted(EXPECTED_FAILED_IDS)` is still at the
prior-record re-check (`:894`). `ruff check` passed, and the longest line is 100 columns with CR 0.

**Equality script.** `$SP/p50-07-equal.py` loads the edited tool and `$SP/p50-07-tool-P0.py` (the
bytes of `git show 88fd75f2e0:scripts/suite_shard_tools.py`, sha256 `550feadb...eb15e`, equal to the
pre-edit backup) with `runpy`. It asserts tuple equality with `EXPECTED_FAILED_IDS`, 13 distinct
ids, that the `union_problems` default `is` the V61 object, that `KNOWN_FAILED_IDS`,
`S13_TIMEOUT_IDS` and `EXPECTED_FAILED_IDS` equal P0's (value and type), and that P0 had no V61.
Output: `PROBLEMS 0`, `EXIT=0`.

**Runs.**
- `$SP/r50-07-t1.txt`, eight files: `129 passed in 155.79s (0:02:35)`. There were 0 FAILED/ERROR
  lines and 129 PASSED lines.
- `$SP/r50-07-t1-len.txt`: `8 passed in 3.85s`.

`git diff --quiet 88fd75f2e0 HEAD -- .planning/suite-runtime tests/suite_shards.json
tests/suite_estimates.json` printed `EXIT=0`.

## Task 2: the literal pin and the fixed-id leg

Added after `test_the_demo0_provenance_ids_rule_is_load_bearing`:
- `V61_KEPT_THIRTEEN`, a literal of the 13 ids. Its comment is "All five clusters were kept
  (50-CHECKPOINT-XF.md, D50-04): the live list is the thirteen."
- `test_the_v61_expected_ids_are_the_thirteen_kept_in_order`. It asserts, in this order: the
  literal; equality with `EXPECTED_FAILED_IDS`; the default `is` the constant; and
  `measurement_record`'s source holds `sorted(V61_EXPECTED_FAILED_IDS)`.
- `test_the_v61_default_reports_a_fixed_id_that_fails_again(tmp_path, capsys, monkeypatch)`. Here
  `fixed` is #13 and `reduced` has the other 12. It sets
  `monkeypatch.setattr(TOOLS["union_problems"], "__defaults__", (reduced,))`. `union-check` over
  `_record_plant` then exits 1 and prints the three lines
  `failed set differs: unexpected ['<#13>'] absent []`, the summary, and `PROBLEMS 1`. After
  `monkeypatch.undo()` the same call exits 0 and prints the `:709` two lines.

`git diff -U0 88fd75f2e0 HEAD -- tests/test_suite_shard_six_tools.py | grep -c '^-[^-]'` printed `0`.
The Grep tool finds `as monkeypatch` 0 times. `ruff check` passed, the longest line is 100
columns, and there were 0 CR and 0 tabs.

**RED plugin** `$SP/p50_07_p0.py`. It was loaded by `-p p50_07_p0` with `PYTHONPATH="$SP"`. In
`pytest_collection_finish` it applies exactly one disarm, chosen by `P50_07_MODE`, to the collected
six_tools module's `TOOLS`. It writes one `P50_07 DISARM` line and never touches a file. Both new
tests were selected by node id. Results:

| Mode | Plugin text (verbatim) | Failing assertion line (verbatim) | Final line |
|---|---|---|---|
| swap | `P50_07 DISARM swap: TOOLS['V61_EXPECTED_FAILED_IDS'] has #1 and #2 swapped; defaults untouched` | `>       assert tuple(live) == V61_KEPT_THIRTEEN, "V61_KEPT_THIRTEEN: the live ids differ"` (`E       AssertionError: V61_KEPT_THIRTEEN: the live ids differ`) | `1 failed, 1 passed in 0.88s` |
| identity | `P50_07 DISARM identity: union_problems.__defaults__ = (tuple(EXPECTED_FAILED_IDS),), equal to but not the V61 object (the P0 wiring)` | `>       assert default is live, "the union_problems default is not the live constant"` (`E       AssertionError: the union_problems default is not the live constant`) | `1 failed, 1 passed in 0.57s` |
| no-default | `P50_07 DISARM no-default: union_problems is a wrapper that always passes EXPECTED_FAILED_IDS explicitly and ignores its default (TOOLS and the module globals main reads)` | `>       assert TOOLS["main"](argv) == 1, "a fixed id failing again went unreported"` (`E       assert 0 == 1`) | `1 failed, 1 passed in 0.50s` |

- In swap and identity, the pin test FAILED and the fixed-id test PASSED. In no-default, the
  fixed-id test FAILED and the pin test PASSED.
- In identity, the literal and equality assertions passed before the `is` assertion failed.
- There are 0 `ERROR` lines and 0 `ImportError` in all three files:
  `$SP/r50-07-red-swap.txt`, `$SP/r50-07-red-identity.txt` and `$SP/r50-07-red-nodefault.txt`.

**Runs.**
- `$SP/r50-07-t2.txt`: `37 passed in 16.44s`, with 0 FAILED/ERROR. There are PASSED lines for both
  new tests, `test_the_demo0_provenance_ids_rule_is_load_bearing` and
  `test_the_union_check_command_prints_problems_and_exits_one`.
- `$SP/r50-07-t2-len.txt`: `8 passed in 3.69s`.

## Task 3: the kept-id record and its check

`50-XF-KEPT-RECORD.md` has a status paragraph (agent-written, rules on nothing), `## Kept ids` with
13 rows, and `## Agent readings (agent reading, not a ruling)`. Each row gives:
- `#`, the index (0-12) and the node id;
- `50-XF-DIAGNOSIS.md:<heading line>` and the cluster;
- `50-CHECKPOINT-XF.md:<line>` followed by the verbatim selection line;
- the constant's `scripts/suite_shard_tools.py:<start>-<end>` at HEAD.

The diagnosis lines are those of the addendum § B (80, 96, 109, 122, 137, 149, 161, 177, 194,
207, 221, 233, 253), and the ruling lines are 26, 42, 58, 74 and 90.

The check outputs were:
- `50-XF-KEPT-CHECK.py.txt` (no argument): `PROBLEMS 0`, `EXIT=0`.
- `--self-test`:
  ```
  k1 MATCHED ['#1 index 5 does not hold tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest in V61_EXPECTED_FAILED_IDS']
  k2 MATCHED ['#1 checkpoint line 26 is not byte-equal to the selection']
  k3 MATCHED ["#1 checkpoint line 42 is in section 'Cluster reflog', not 'Cluster DEMO-1A certification'"]
  k4 MATCHED ['row count 12 is not 13']
  SELF-TEST 4/4
  ```
  It exited 0.
- S15: the check measured `0 164 True` and the record `0 39 True`. The check's longest line is 98
  columns.

**Plan-end runs.**
- `$SP/r50-07-floor.txt` (partition and line-length): `19 passed in 5.72s`.
- The S13 floor command printed `[('shard-1', 8), ('shard-2', 757), ('shard-3', 751),
  ('shard-4', 896), ('shard-5', 806), ('shard-6', 1669)]`. Shard-2 is **757**, as predicted
  (755 -> 757), and shard-6 is 1669.
- `git diff --quiet 88fd75f2e0 HEAD -- src schemas pyproject.toml .gitignore
  tests/suite_shards.json .planning/suite-runtime` printed `EXIT=0`.
- Porcelain read `268`.

## Agent readings (agent reading, not a ruling)

- **The prior-record re-check `:835-837` (at `3007882d36`; `:894-896` at HEAD).** It keeps
  reading `EXPECTED_FAILED_IDS`. D50-04 names "defaults", and this check re-checks a committed
  historical record, which is not a default. R50-06 was not asked, because all 13 were kept, and
  its option text says "nothing moves". The two tuples are equal, so the reading changes no
  behaviour. The same reading is recorded in `50-XF-KEPT-RECORD.md`.
- **The no-default plugin rebinds main's globals too.** `runpy.run_path` returns a copy of the
  module globals, so replacing `TOOLS["union_problems"]` alone would not reach `main`. The plugin
  therefore also sets `TOOLS["main"].__globals__["union_problems"]` to the wrapper. The test
  itself needs no such step, because it changes `__defaults__` on the shared function object.
- **The check verifies more than the plan lists.** `50-XF-KEPT-CHECK.py.txt` also verifies each
  row's cited tool line range and the row order. Neither is required by the plan, and both read
  clean.

## Deviations from Plan

1. **Porcelain after the Task 2 commit read 270, not 268.** I wrote the two Task 3 files while the
   Task 1 eight-file run was in progress, before the Task 2 commit. They were the only extra lines
   (`?? 50-XF-KEPT-CHECK.py.txt`, `?? 50-XF-KEPT-RECORD.md`). After the Task 3 commit, porcelain
   read 268. No other path moved.
2. **The six_tools edit was made while the Task 1 run was alive.** The run had already collected
   and imported the file. Its 129 results are of the Task 1 tree: 35 six_tools tests at 129 =
   35 + 11 + 18 + 9 + 42 + 9 + 4 + 1. The edited file was then run on its own (`37 passed`).

There were no stops, no denials, no unpredicted reds and no edits outside the permitted paths.
No tracking edits were made and no gsd-sdk helper was called. This SUMMARY is not committed; the
orchestrator commits it.

## Threat register (T-50-54..60)

- **T-50-54:** RED swap and identity each fail the pin test on their own assertion.
- **T-50-55:** RED no-default fails the fixed-id test on its exit-code assertion.
- **T-50-56:** The check reads `PROBLEMS 0`, and its self-test reads `SELF-TEST 4/4`.
- **T-50-57:** The equality script reads `PROBLEMS 0`, and the suite-runtime diff exits 0.
- **T-50-58:** The run reads `129 passed`, and the removed-line count is 0.
- **T-50-59:** Shard-2 is 757 against 1493.
- **T-50-60:** S7 held after every commit.

Next: plan 50-08, the R50-07 run.

## Self-Check: PASSED

The commits `4c97f3a4b6`, `e3bfb8a296` and `edabc8216f` are in the log. The created files exist.
