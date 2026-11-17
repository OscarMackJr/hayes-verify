---
phase: 50-test-governance-expected-failures-nyquist
plan: 04
subsystem: test-governance
tags: [suite-shard-tools, union-check, measure-record, estimates, fail-closed]
requires: [50-03]
provides:
  - "scripts/suite_shard_tools.py: the seven D50-09 items, additive, every exit and message unchanged"
  - "nine new named tests in tests/test_suite_shard_six_tools.py (eight in Task 2, one in Task 3)"
  - "tests/suite_estimates.json: four summary lines without the (h:mm:ss) suffix (D50-12)"
affects: [scripts/suite_shard_tools.py, tests/test_suite_shard_six_tools.py, tests/suite_estimates.json]
key-files:
  created: []
  modified:
    - scripts/suite_shard_tools.py
    - tests/test_suite_shard_six_tools.py
    - tests/suite_estimates.json
decisions:
  - "Ledger rows 4, 6 and 7 carry the plan's agent readings unchanged (see § Agent readings)"
  - "Agent reading, not a ruling: KNOWN_NINE's assert sits right after `len(known) == 9`, so the alter-nine plant fails on it first"
  - "Agent reading, not a ruling: the git calls of `_tool_in_a_temporary_repository` go through a small `_git` helper and a `_GIT_CONFIG` constant (helpers, not tests; floor unaffected)"
metrics:
  completed: 2026-11-06
  tasks: "3 of 3; 4 commits"
status: COMPLETE (no stop)
requirements-completed: [HTST-05]
---

# Phase 50 Plan 04: shard tool hardening, six_tools items and the estimate suffix Summary

This plan hardens `scripts/suite_shard_tools.py` additively under D50-09 and R50-01, and adds the
six_tools items of D50-11. It also strips the ` (h:mm:ss)` suffix from four estimate rows under
D50-12, under D50-01's single-file route. Every exit and message is unchanged. Each item has a new
named test, RED against the P0 tool through a scratch plugin. The CR40R7-03 test is a pinning test
with no RED, as predicted. The estimates file went in a commit of its own.

The re-plan's D50-04 constant edits these same two code files after this plan
(`scripts/suite_shard_tools.py` and `tests/test_suite_shard_six_tools.py`).

## Baseline

- `P0` = `61e400d7b8`; `N0` = `268`; venv python processes before start `0`.
- S1: `hayes_verify` resolves to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- § H blobs at P0, re-measured: tool `fd2733a3d4...`, estimates `e0b38e7db7...`. Both equal.
- S11 pre-edit greps:
  - `git grep -nF "outputs. Launches nothing" -- tests scripts` printed only `scripts/suite_shard_tools.py:1`.
  - `git grep -ln "test_suite_shard_six_tools" -- tests scripts` printed `tests/suite_estimates.json`,
    `tests/suite_shards.json` and the file itself. The first two are data rows naming the path, not
    readers of its source, so no process-start or import rule reads this file.
- S3 backups in the scratchpad (`$SP` = `...\scratchpad\50-04`):
  - `p50-04-tool.bak`, sha256 `c0f1fd89...fa56`;
  - `p50-04-six-tools.bak`, sha256 `7f770edb...1eae`;
  - `p50-04-estimates.bak`, sha256 `cfc5a18f...71dc`.

  Each equals its P0 file. No revert was needed.

## Commits

| Task | Commit | Files (`git show --name-status --format= HEAD`) | Porcelain after |
|---|---|---|---|
| 1 | `9d373614b9` fix(50-04): suite shard tool hardening, additive with exits unchanged (...) | `M scripts/suite_shard_tools.py` | 268 |
| 2 | `b36cc8b8e3` test(50-04): pin each tool hardening and the D50-11 six_tools items (...) | `M tests/test_suite_shard_six_tools.py` | 268 |
| 3a | `2c479d6588` chore(50-04): strip the (h:mm:ss) suffix from four estimate summary lines, text only (...) | `M tests/suite_estimates.json` | 268 |
| 3b | `0f54309502` test(50-04): no estimate summary line carries a clock suffix (D50-12) | `M tests/test_suite_shard_six_tools.py` | 268 |

After every commit:
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?` printed `EXIT=0`;
- `git diff --quiet HEAD -- .planning/STATE.md` exited 0 before each commit;
- the conftest/`__init__` check printed `0`.

At the end:
- `git diff --quiet 61e400d7b8 HEAD -- tests/suite_shards.json src schemas pyproject.toml .gitignore .planning/suite-runtime`
  gave `EXIT=0`;
- `git diff --quiet P0 HEAD -- scripts ':(exclude)scripts/suite_shard_tools.py'` gave `EXIT=0`;
- the template blob is `6de48d7211c95dfedc017f5e04a99a8aa6ee85a7`;
- S7 held: `sha256sum CLAUDE.md` printed `0555b210...3ee2`, and both developer files read ` M`.

## Runs (final summary line verbatim, read from the file, never through a pipe)

| Output | What | Final line |
|---|---|---|
| `r50-04-t1.txt` | Task 1: the five files of § Pre-registered ground truth | `106 passed in 126.94s (0:02:06)` |
| `r50-04-t1-len.txt` | line length after Task 1 | `8 passed in 3.32s` |
| `r50-04-red.txt` | S19 RED, the eight new Task 2 tests vs the P0 tool | `7 failed, 1 passed in 2.13s` |
| `r50-04-red-nine.txt` | S19, `P50_04_MODE=alter-nine`, the eleven-ids test | `1 failed in 0.51s` |
| `r50-04-t2.txt` | Task 2: the whole six_tools file | `34 passed in 14.17s` |
| `r50-04-t2-len.txt` | line length after Task 2's commit | `8 passed in 2.73s` |
| `r50-04-red-suffix.txt` | S19 RED, the suffix test vs the P0 estimates | `1 failed in 0.76s` |
| `r50-04-t3.txt` | Task 3: the whole six_tools file | `35 passed in 13.58s` |
| `r50-04-all.txt` | plan-end run 1: the eight files | `129 passed in 151.47s (0:02:31)` |
| `r50-04-len.txt` | plan-end run 2: line length | `8 passed in 3.20s` |

- `r50-04-t2.txt` has PASSED lines for the eight new tests and for the four named existing tests:
  - `test_the_union_check_command_prints_problems_and_exits_one`;
  - `test_union_check_and_measure_record_read_a_non_utf8_byte_in_a_traceback_line`;
  - `test_the_measure_record_command_refuses_a_bad_union_and_holds_the_manifest_at_the_ceiling`;
  - `test_the_measure_record_command_refuses_a_bad_date_commit_order_or_pass_number`.
- `r50-04-all.txt` has PASSED lines for:
  - `test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line`;
  - `test_no_estimate_summary_line_carries_a_clock_suffix`;
  - `tests/test_suite_shard_partition.py::test_every_measured_shard_is_under_the_sixty_minute_ceiling`.

## Floor figures (S13, after Task 3)

`[('shard-1', 8), ('shard-2', 755), ('shard-3', 751), ('shard-4', 896), ('shard-5', 806), ('shard-6', 1666)]`

Shard-2 is `755`, as registered (746 + 9), margin 1493 - 755 = 738. Shard-6 is `1666`, as
registered after 50-03. six_tools collected 34 after Task 2 and 35 after Task 3, as registered.

## Measured figures against the pre-registration (all equal)

- The predicted red set of Task 1 over 106 tests was empty: `106 passed`.
- After Task 3, `tests/suite_estimates.json` reads:
  - S15 `0 251 True`; `wc -l` `251`;
  - `grep -cE '\([0-9]+:[0-9]{2}:[0-9]{2}\)"'` `0`;
  - `git diff -U0 P0 HEAD -- tests/suite_estimates.json | grep -c '^-[^-]'` `4`. The four
    `+` lines are exactly the "After D50-12" column of § C.
- The `runpy` count of `EXPECTED_FAILED_IDS`, `KNOWN_FAILED_IDS` and `S13_TIMEOUT_IDS` printed
  `13 9 2`.
- `git diff -U0 P0 HEAD -- scripts/suite_shard_tools.py | grep -cE '^[-+].*(EXPECTED_FAILED_IDS|known_failed_ids)'`
  printed `0`, and `0` again with `KNOWN_FAILED_IDS|S13_TIMEOUT_IDS` added. So `:249-258`, `:521` and
  `:811-813` are byte-unchanged.
- In the tool:
  - `head -1` prints `"""Assign test files to shards and compare run outputs. Launches no test run.`;
  - `grep -c "Launches nothing"` prints `0`;
  - `grep -c '"cat-file", "-e"'` prints `0`, and `grep -c '"cat-file", "-t"'` prints `1`.
- In the test file:
  - `grep -cE "pytest\.(skip|mark)"` is `0` at P0 and `0` at HEAD;
  - `git grep -n "as monkeypatch"` prints nothing;
  - `grep -n "eleven = tuple"` still prints the line (now `:447`), and `grep -c "eleven = len"` prints `0`.

## Q8 ledger, each row with its HEAD (`0f54309502`) file:line

| # | Change | HEAD location |
|---|---|---|
| 1 | Docstring first line `Launches no test run.` | `scripts/suite_shard_tools.py:1` |
| 2 | `commit_ok`: `import os` `:672`; `env` without `GIT_*` `:682`; `["git", "cat-file", "-t", commit]` `:684`; `env=env` `:688`; `returncode == 0 and stdout.strip() == b"commit"` `:690`. The regex guard, the docstring and both refusal messages are unchanged | `scripts/suite_shard_tools.py:672-690` |
| 3 | `whole_raw = Path(args.whole).read_bytes()` `:721`, decoded `:722`, hashed `:765`. The only other `args.whole` reads are in `_cmd_collect_check` `:625` and `_cmd_union_check` `:638`, outside `_cmd_measure_record` | `scripts/suite_shard_tools.py:721-765` |
| 4 | `repeated = len(whole) - len(set(whole))`; `duplicates {repeated}` appended to `problems`; summary `print` unchanged | `scripts/suite_shard_tools.py:642-644` |
| 5 | xfail then xpass loop, `{kind} id outside the expected set: {node}` | `scripts/suite_shard_tools.py:432-435` |
| 6 | `the whole list is empty` in `_cmd_collect_check` | `scripts/suite_shard_tools.py:628-629` |
| 7 | `_stems_of` `:95-103` raises `two known files share the junit stem {stem!r}` `:101`; called by `file_seconds_from_xml` `:108` and `file_case_counts_from_xml` `:281` | `scripts/suite_shard_tools.py:95-108`, `:281` |
| 8 | `TOOL_SOURCE` `:44`, `TOOLS = runpy.run_path(str(TOOL_SOURCE))` `:45`; `_GIT_CONFIG`, `_git` `:1026`, `_tool_in_a_temporary_repository` `:1034` | `tests/test_suite_shard_six_tools.py` |
| 9 | Nine new tests (listed below) | `tests/test_suite_shard_six_tools.py` |
| 10 | `KNOWN_NINE` literal `:77-112`; `assert tuple(known) == KNOWN_NINE` `:449`; test name kept | `tests/test_suite_shard_six_tools.py` |
| 11 | Direct `TOOLS["file_case_counts_from_xml"](stray, known)` that must raise `RunOutputError` with `testcase maps to no known file` `:208-214`; the one-element loop stays | `tests/test_suite_shard_six_tools.py:208-214` |
| 12 | Local `eleven` becomes `expected` at `:1193`, `:1194`, `:1207` (P0 `:967`, `:968`, `:981`); the `eleven` at P0 `:354` (HEAD `:447`) is untouched | `tests/test_suite_shard_six_tools.py` |
| 13 | Four suffixes removed | `tests/suite_estimates.json:18`, `:48`, `:243`, `:248` |

**The nine new tests and their HEAD lines:**
- `test_the_junit_helpers_refuse_two_known_files_with_one_stem` `:223`;
- `test_the_tool_docstring_says_it_launches_no_test_run` `:242`;
- `test_no_estimate_summary_line_carries_a_clock_suffix` `:355`, with `_clock_suffix_rows` `:350`;
- `test_union_check_reports_xfail_and_xpass_ids` `:429`;
- `test_union_check_prints_a_duplicates_problem_only_when_the_whole_repeats_an_id` `:717`;
- `test_collect_check_reports_an_empty_whole` `:737`;
- `test_commit_ok_refuses_an_annotated_tag_and_ignores_git_dir` `:1057`;
- `test_a_non_utf8_byte_in_a_failed_tail_parses_and_in_an_id_fails_closed` `:1319`;
- `test_measure_record_reads_the_collect_only_file_once` `:1354`.

**The pinned lines stay byte-identical.** The P0 `:590` union-check assertion is now `:709`. The P0
`:1065-1066` pair is now `:1291-1292`. The CEILING assertion (P0 `:682`) is now `:838`. Each is
unchanged text. Nothing in the plan's diff range touched them.

### Removed lines of `scripts/suite_shard_tools.py` (P0 to HEAD, 7)

```
-"""Assign test files to shards and compare run outputs. Launches nothing.
-    stems = {Path(path).stem: path for path in known_files}
-    stems = {Path(path).stem: path for path in known_files}
-            ["git", "cat-file", "-e", commit + "^{commit}"],
-        return found.returncode == 0
-        whole_text = Path(args.whole).read_bytes().decode("utf-8", errors="replace")
-                "output_sha256": hashlib.sha256(Path(args.whole).read_bytes()).hexdigest(),
```

### Removed lines of `tests/test_suite_shard_six_tools.py` (P0 to HEAD, 4: ledger rows 8 and 12 only)

```
-TOOLS = runpy.run_path(str(ROOT / "scripts" / "suite_shard_tools.py"))
-    eleven = len(TOOLS["EXPECTED_FAILED_IDS"])
-    assert good["runs"][0]["shards"][0]["failed"] == eleven
-        row["failed"], row["passed"] = 0, row["passed"] + eleven
```

### Removed lines of `tests/suite_estimates.json` (P0 to HEAD, 4)

```
-      "summary_line": "4 passed in 72.49s (0:01:12)"
-      "summary_line": "687 passed in 264.25s (0:04:24)"
-      "summary_line": "63 passed in 72.36s (0:01:12)"
-      "summary_line": "50 passed in 270.05s (0:04:30)"
```

## RED evidence (S19; nothing tracked disarmed on disk)

The plugin `$SP/p50_04_p0.py` was loaded with `-p p50_04_p0` and `PYTHONPATH` set to the
scratchpad. It rebinds the six_tools module object only after collection.
`$SP/p50-04-tool-P0.py` is `git show 61e400d7b8:scripts/suite_shard_tools.py`, sha256
`c0f1fd89...fa56`. `$SP/p50-04-estimates-P0.json` is `git show 61e400d7b8:tests/suite_estimates.json`,
sha256 `cfc5a18f...71dc`. The plugin's full text:

```python
"""Scratch plugin for plan 50-04 RED (S19). Nothing tracked is touched.

After collection it rebinds, on the six_tools module object only:
- default mode: TOOLS to the P0 tool (bytes of `git show P0:scripts/suite_shard_tools.py`),
  TOOL_SOURCE to that copy, ESTIMATES_PATH to the P0 estimates copy, and the module's
  RunOutputError / EstimateError to the P0 tool's classes;
- P50_04_MODE=alter-nine: TOOLS["KNOWN_FAILED_IDS"] with its first id altered.
"""

import os
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
P0_TOOL = HERE / "p50-04-tool-P0.py"
P0_ESTIMATES = HERE / "p50-04-estimates-P0.json"


def pytest_collection_modifyitems(session, config, items):
    mode = os.environ.get("P50_04_MODE", "")
    modules = {
        item.module
        for item in items
        if getattr(item, "module", None) is not None
        and item.module.__name__.rsplit(".", 1)[-1] == "test_suite_shard_six_tools"
    }
    for module in modules:
        if mode == "alter-nine":
            known = list(module.TOOLS["KNOWN_FAILED_IDS"])
            known[0] = known[0] + "_altered"
            module.TOOLS["KNOWN_FAILED_IDS"] = tuple(known)
            print(f"p50_04_p0: alter-nine applied to {module.__name__}")
        else:
            tools = runpy.run_path(str(P0_TOOL))
            module.TOOLS = tools
            module.TOOL_SOURCE = P0_TOOL
            module.ESTIMATES_PATH = P0_ESTIMATES
            module.RunOutputError = tools["RunOutputError"]
            module.EstimateError = tools["EstimateError"]
            print(f"p50_04_p0: P0 tool and estimates bound on {module.__name__}")
```

**`r50-04-red.txt`** (`7 failed, 1 passed in 2.13s`). The plugin line read
`p50_04_p0: P0 tool and estimates bound on test_suite_shard_six_tools`. There was no ERROR line.
Each failure's own message, verbatim:
- docstring test, FAILED: `AssertionError: Assign test files to shards and compare run outputs. Launches nothing.`
- tag test, FAILED: `AssertionError: the annotated tag id was accepted as a run commit: exit 0`.
- read-once test, FAILED: `AssertionError: the collect-only file was read 2 times` (`assert 2 == 1`).
  The `assert code == 0` before it passed, so the P0 copy inside the temporary repository accepted
  the commit and read `--whole`. That is the right reason, not exit 1 and not 0 reads.
- duplicates test, FAILED: `AssertionError: ['whole 20 runs [14, 1, 1, 1, 1, 1] failed 13', 'PROBLEMS 0']`.
  There is no `duplicates` line.
- xfail test, FAILED: `AssertionError: []`.
- empty-whole test, FAILED: `AssertionError: ['whole 0 shards [0]', 'PROBLEMS 0']` (`assert 0 == 1`,
  exit 0).
- stem test, FAILED: `AssertionError: file_seconds_from_xml accepted two known files with one junit stem`
  (no raise).
- `test_a_non_utf8_byte_in_a_failed_tail_parses_and_in_an_id_fails_closed`: **PASSED under P0**, as
  predicted. It is a pinning test with no RED. It pins the behaviour that already holds
  (`40-REVIEW-R7.md:126-138`): the tail case parses, and the id case fails closed.

**`r50-04-red-nine.txt`** (`1 failed in 0.51s`). The plugin line read
`p50_04_p0: alter-nine applied to test_suite_shard_six_tools`. The test failed at
`assert tuple(known) == KNOWN_NINE, ...` with
`AssertionError: KNOWN_NINE: the nine known ids differ from the literal`, at index 0 (`..._altered`).

**`r50-04-red-suffix.txt`** (`1 failed in 0.76s`). `ESTIMATES_PATH` was the P0 copy:
`AssertionError: 4 rows carry a clock suffix: ['tests/test_run_service_applicability_pin.py', 'tests/test_run_service_crash_matrix.py', 'tests/test_v6_closing_gate.py', 'tests/test_v6_closing_packet.py']`.
Those are the four rows of § C.

## Agent readings (each an agent reading, not a ruling)

- **Row 4 (from the plan).** The `duplicates N` line is counted in `PROBLEMS`, so a duplicated whole
  exits 1. This is read from R50-01's option text ("a separate 'duplicates N' problem line is
  printed").
- **Row 6 (from the plan).** The empty-whole problem is in the `collect-check` CLI only, not in
  `collection_partition_problems` (`50-RESEARCH.md:461`).
- **Row 7 (from the plan).** The stem refusal applies to `file_seconds_from_xml` as well as
  `file_case_counts_from_xml` (`50-RESEARCH.md:462`). `merged_junit` refuses through both.
- **Row 10 placement (executor).** `assert tuple(known) == KNOWN_NINE` is inserted directly after the
  existing `assert len(known) == 9`. Under the alter-nine plant it is the first assertion to fail.
  Below it, the existing set-equality assert would also fail. No existing assert line moved or
  changed.
- **Row 8 helpers (executor).** The temporary repository's git calls go through `_git` and the
  constant `_GIT_CONFIG`. Together these carry the plan's `env` without `GIT_*`, `cwd`,
  `check=True` and the four `-c` options. They are helpers, not tests, so the floor is unaffected.
- **CR40R7-03 plant shapes (executor).**
  - The tail plant changes `FAILED <id> - AssertionError: x` to end in `\xa7`.
  - The id plant puts `\xa7` right after `::` in the first expected id's FAILED line. It decodes as
    a different id and fails closed through `union_problems`: exit 1, `PROBLEMS` > 0.
- **Read-once count (executor).** `Path.read_bytes` is wrapped with the `monkeypatch` fixture
  parameter (`monkeypatch.setattr`), and `monkeypatch.undo()` is called after the one call. There is
  no `with ... as monkeypatch:`.

## Deviations and disclosures

- **No stop, and no deviation from the ledger.** No runtime denial occurred. No figure differed from
  `50-PREREGISTRATION.md` or the plan.
- **Ruff, Task 2.** The first lint of the test file reported FURB192 (`sorted(...)[0]`). Before the
  first commit it was changed to `min(...)`, in the new CR40R7-03 test only.
- **D50-12 disclosure.** After the strip, the four `summary_line` values are no longer verbatim
  pytest output. The procedure (`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:88-95`) records an
  estimate "with the summary line it came from". D50-12 rules the change as text only, and the
  seconds are unchanged. The existing estimates test still matches each seconds figure to its line.
- **The full suite was not run.** That is not part of this plan, and repository-wide sweeps were
  not run. The new `KNOWN_NINE` literal adds a ninth test file that carries the nine id strings as
  constants. No sweep found in `tests/` pins the carriers of those ids. The 129-test plan-end run
  covers every shard, measurement and completeness file.
- **No prose found false (S24).** The tool's `:6` "It never starts pytest" still holds. The
  six_tools module docstring still holds as well.
- **No tracking edits.** No gsd-sdk helper was called. STATE.md, ROADMAP.md and REQUIREMENTS.md were
  not opened for edit.
- **The D50-04 constant** is planned in the re-plan. It edits these same two code files after this
  plan.

## Threat surface

- The new tests start `git` only inside a `git init` repository under `tmp_path`, with `GIT_*`
  dropped from the environment.
- The tool's `commit_ok` drops `GIT_*` from the environment. That is a narrowing; it adds no surface.

No new network, auth or file-access surface.

## Self-Check: PASSED

- The commits `9d373614b9`, `b36cc8b8e3`, `2c479d6588` and `0f54309502` exist on the branch, from
  `git log --oneline 61e400d7b8..HEAD`.
- The three modified files exist at HEAD.
- Every output file named under § Runs ends in its final summary line, quoted above.
- The porcelain count is `268`; with this SUMMARY written and uncommitted, it is `269`.
