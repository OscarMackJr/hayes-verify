---
phase: 85-suite-precheck-code-fixes
plan: 01
subsystem: suite-runtime
tags: [CDFIX-01, AUD71-5, dangling-walk, shard-precheck, injected-runner, shard-1]
requires: []
provides:
  - "scripts/suite_dangling_walk.py: dangling_count(root) and a main printing DANGLING <n>"
  - "scripts/suite_precheck.py: main(argv, *, runner, own_pids, repo_root), six CHECK lines, PRECHECK_OK / PRECHECK_FAIL <what>"
  - "tests/test_suite_precheck_scripts.py: 13 behaviour tests and 13 in-memory load-bearing ids, shard-1"
  - "tests/test_v67_consumption_record.py: AUD71-5 links unlinked in a finally; test_the_aud71_5_test_leaves_no_dangling_link"
affects: [85-08, 86]
tech-stack:
  added: []
  patterns:
    - "injected runner run(argv) -> (returncode, stdout); dict-backed fake keyed on argv[:2]"
    - "module-level checker per behaviour; disarmed stand-ins passed as arguments, nothing patched"
key-files:
  created:
    - scripts/suite_dangling_walk.py
    - scripts/suite_precheck.py
    - tests/test_suite_precheck_scripts.py
    - .planning/phases/85-suite-precheck-code-fixes/85-01-SUMMARY.md
  modified:
    - tests/test_v67_consumption_record.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
key-decisions:
  - "diff pathspec ported verbatim including .planning/STATE.md (agent pick, not a ruling)"
  - "venv count drops ps -W lines whose WINPID is os.getpid() or os.getppid() (agent pick, not a ruling)"
requirements-completed: [CDFIX-01]
duration: 45min
completed: 2026-12-12
---

# Phase 85 Plan 01: Committed dangling walk and shard precheck, AUD71-5 fixed RED first Summary

The Phase 83 scratch walk and shard precheck are now committed Python scripts under `scripts/`. Both are tested
over fixture trees through an injected runner. The AUD71-5 test no longer leaves three dangling links under
`.pytest-temp`: a new named test was RED with `assert 3 == 0` before the fix and passes after it.

## Commits

| Task | Commit | Message |
|------|--------|---------|
| 1 | `a7b5348c3c` | feat(85-01): committed dangling walk and shard precheck with fixture-tree tests, shard-1 (CDFIX-01; D85-12, D85-13) |
| 2 (RED) | `b59206c173` | test(85-01): AUD71-5 dangling-link test, RED (CDFIX-01; D85-11) |
| 2 (fix) | `fa8b36230e` | fix(85-01): AUD71-5 test unlinks its links in a finally (CDFIX-01; D85-11) |
| 3 | this commit | docs(85-01): summary |

BASE (HEAD at dispatch) = `a973cad7bf96413ce40f11f31b51b3c9a5f27c4c`. Every commit was audited with
`git show --name-status --format= HEAD`, and porcelain was re-counted at 266 after each one (PORC0 266).

## Decisions honoured (verbatim)

- "**D85-11. Unlink in a `finally`.** The AUD71-5 test keeps every existing assertion and removes each link it made in a try/finally, so no link dangles even when an assertion fails. A new named test fails if a dangling link remains under that test's `tmp_path` after it runs. It is RED first against the unfixed test. Any `.unlink()` form must pass the consumption-record sweep (`tests/test_demo1b_consumption_record.py`)."
- "**D85-12. Port both scripts to Python.** `scripts/` gains a dangling walk that prints `DANGLING <n>`, and a shard precheck that takes the frozen sha and N0 as arguments, prints the `CHECK ...` lines and ends `PRECHECK_OK` or `PRECHECK_FAIL <what>`. The precheck runs from the repository root, with no hard-coded `cd`. Both run via `./.venv/Scripts/python.exe`, are ruff-clean, and stay inside the line-length regression gate. The suggested names `scripts/suite_dangling_walk.py` and `scripts/suite_precheck.py` are not binding. Phase 86's end suite uses them."
- "**D85-13. Both scripts are tested over fixture trees.** One test file, assigned to a shard, contains both. The walk is shown to count a planted dangling link. The precheck is shown failing on a wrong-head and a porcelain-mismatch fixture through an injected runner, with no real git mutation and no real process kill."

## Pre-registered figures (checked, not measured first)

All matched: `tests/test_v67_consumption_record.py` 21 collected (GREEN `23 passed` = 21 + new test + sweep
node); AUD71-5 test at `:143-176`; `suite_shards.json` `unsharded_collected` 10015, shard-1 `collected` 321,
`seconds` 545.67, last two files `tests/test_planning_record_frontmatter.py`, `tests/test_v67_outcome_record.py`,
shard-6 `collected` 3684; estimates neighbours `tests/test_run_service_terminal_gates.py` /
`tests/test_suite_shard_completeness.py`; `scripts/` had only `suite_shard_tools.py`; `ps -W` header
`PID PPID PGID WINPID TTY UID STIME COMMAND`; porcelain 266 at dispatch; process check 0. The AST floors (262,
1944) were not re-derived by hand; the partition, six-tools and completeness gates passed over the edited manifest.

## Scripts and tests

`scripts/suite_dangling_walk.py`: `REPO_ROOT` from `__file__`; `dangling_count(root)` with the original's predicate
(`islink or isjunction`, and `not exists`, over `dirs + files`, plus the root itself); `main(argv=None)` with an
optional root defaulting to `<repo>/.pytest-temp`. Deletes nothing.

`scripts/suite_precheck.py`: `run(argv)` default runner (argument list, `cwd=REPO_ROOT`, no shell);
`venv_python_count(ps_text, own_pids)`; `main(argv=None, *, runner=run, own_pids=None, repo_root=REPO_ROOT)`. It
prints `CHECK head`, `CHECK venv`, `CHECK porcelain`, `CHECK diff`, `CHECK conftest` and `CHECK dangling DANGLING`
in the shell original's order and wording. It stops at the first failure with `PRECHECK_FAIL <what>` (exit 1), or
ends with `PRECHECK_OK` (exit 0). It exits 2 with a usage line on bad arguments. The dangling check loads
`dangling_count` from the sibling file with `runpy.run_path`, so there is one definition. It has no `cd` and no
`chdir`.

Pinned behaviour tests in `tests/test_suite_precheck_scripts.py`, each a one-line call of its checker:
`test_dangling_count_is_zero_over_an_empty_tree`, `test_dangling_count_counts_a_planted_dangling_link`,
`test_dangling_count_is_zero_over_a_missing_root`, `test_the_walk_main_prints_dangling_n`,
`test_a_wrong_head_fails_head_before_any_later_git_call`, `test_own_pids_are_excluded_from_the_venv_count`,
`test_a_foreign_venv_python_line_fails_venv`, `test_a_missing_ps_fails_venv_without_a_traceback`,
`test_a_porcelain_mismatch_fails_porcelain`, `test_a_dirty_diff_fails_diff`, `test_a_planted_conftest_fails_conftest`,
`test_a_planted_dangling_link_fails_dangling`, `test_a_clean_fixture_tree_ends_precheck_ok`.

Negative controls `test_each_precheck_check_is_load_bearing[<id>]` for the ids `walk-empty`, `walk-planted`,
`walk-missing-root`, `walk-main`, `head`, `venv-own`, `venv-foreign`, `ps-missing`, `porcelain`, `diff`, `conftest`,
`dangling` and `clean`.

### Negative-control RED evidence (`C:/temp/v72-p85/85-01-disarm.txt`, verbatim)

```
ARMED walk-empty PASSED
DISARMED walk-empty AssertionError: 
ARMED walk-planted PASSED
DISARMED walk-planted AssertionError: 
ARMED walk-missing-root PASSED
DISARMED walk-missing-root AssertionError: 
ARMED walk-main PASSED
DISARMED walk-main AssertionError: DANGLING 0
ARMED head PASSED
DISARMED head AssertionError: ['PRECHECK_OK']
ARMED venv-own PASSED
DISARMED venv-own AssertionError: ['CHECK head aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'CHECK venv 1', 'PRECHECK_FAIL venv']
ARMED venv-foreign PASSED
DISARMED venv-foreign AssertionError: ['PRECHECK_OK']
ARMED ps-missing PASSED
DISARMED ps-missing AssertionError: ['PRECHECK_OK']
ARMED porcelain PASSED
DISARMED porcelain AssertionError: ['PRECHECK_OK']
ARMED diff PASSED
DISARMED diff AssertionError: ['PRECHECK_OK']
ARMED conftest PASSED
DISARMED conftest AssertionError: ['PRECHECK_OK']
ARMED dangling PASSED
DISARMED dangling AssertionError: ['PRECHECK_OK']
ARMED clean PASSED
DISARMED clean AssertionError: ['PRECHECK_FAIL head']
```

(The three walk-count assertions carry no message, so their first line after `AssertionError:` is empty.)

## Manifest figures

N1 = 26 (`26 tests collected in 0.15s`; 13 behaviour tests and 13 load-bearing ids). `tests/suite_shards.json`:
the new path is inserted in shard-1 between `tests/test_planning_record_frontmatter.py` and
`tests/test_v67_outcome_record.py`; shard-1 `collected` goes 321 -> 347, `unsharded_collected` 10015 -> 10041,
and `seconds` is unchanged. `tests/suite_estimates.json` gets the row
`{"path": "tests/test_suite_precheck_scripts.py", "seconds": 0.29, "summary_line": "26 passed in 0.29s"}`, between
the terminal-gates and shard-completeness entries.

## Run evidence (verbatim summary lines)

- t1 (`-rA`, new file alone): exit 0, `26 passed in 0.29s`, with no failed, error or skipped results.
- t1 gates (partition, six-tools, line-length): exit 0, `64 passed in 19.48s`.
- RED (`85-01-red.txt`): exit 1. `E   AssertionError: assert 3 == 0`, then
  `FAILED tests/test_v67_consumption_record.py::test_the_aud71_5_test_leaves_no_dangling_link` and
  `============================== 1 failed in 0.66s ==============================`. The forbidden-error grep
  printed 0. RED walk: `DANGLING 0` (the new test's `finally` cleaned up).
- GREEN (whole file plus the demo1b sweep node): exit 0, `23 passed in 36.98s`. GREEN walk: `DANGLING 0`.
- Removed-assert count (`git diff -U0 -w BASE HEAD -- tests/test_v67_consumption_record.py`): 0.
- Light set (11 entries): exit 0, `169 passed in 130.06s (0:02:10)`.
- Heavy set (`tests/test_run_service_crash_matrix.py`): exit 0, `696 passed in 257.65s (0:04:17)`.
- Walk after the runs: `DANGLING 0`.
- Precheck smoke (`suite_precheck.py fa8b36230eacb8cdb0404b98d1c5c69311123fc2 266`), exit 0:

```
CHECK head fa8b36230eacb8cdb0404b98d1c5c69311123fc2
CHECK venv 0
CHECK porcelain 266
CHECK diff 0
CHECK conftest 0
CHECK dangling DANGLING 0
PRECHECK_OK
```

The real run through `./.venv/Scripts/python.exe` printed `CHECK venv 0`. This shows that the own-pid exclusion
removes the venv launcher's own `ps -W` line in practice.

## Agent picks (not rulings)

- The diff pathspec is ported verbatim from the scratch original, including `.planning/STATE.md`:
  `pyproject.toml src schemas contracts .gitignore .planning/STATE.md`. This is an agent pick, not a ruling.
- WINPID exclusion: the venv count skips `ps -W` lines whose fourth field is `os.getpid()` or `os.getppid()`
  (injectable as `own_pids`). This is an agent pick, not a ruling.
- A non-zero `ps -W` return code also fails closed with `PRECHECK_FAIL venv`, the same as `FileNotFoundError` /
  `OSError`. This is an agent pick, not a ruling.

## Deviations from Plan

1. **RED summary-line shape.** In this pytest configuration the short-summary `FAILED` line carries no
   ` - AssertionError` suffix, even with `-vv` (pytest drops the crash message on this line). The plan's grep
   `^FAILED .* - (AssertionError|assert)` therefore prints 0, not 1. The RED is still a genuine AssertionError.
   The traceback line is `E   AssertionError: assert 3 == 0`, the forbidden-error grep prints 0, and `3 == 0`
   appears once. The first RED run (`-q` only) is kept as `C:/temp/v72-p85/85-01-red-run1.txt` / `.exit` (exit 1,
   the same assertion). `85-01-red.txt` is the identical `-vv` rerun, made before the RED commit. This is not a
   STOP: the STOP rule concerns a RED that is not an AssertionError.
2. **Manifest edits.** The plan named the Edit tool for the manifests. The edits were made instead with an exact,
   asserted, single-occurrence byte replacement through `./.venv/Scripts/python.exe`. This kept LF and the trailing
   LF. The result is the same.

No STOP fired. No CLAUDE.md, `.gitignore`, `pyproject.toml` or `run_service_*` file was touched.

## Threat register

T-85-01..09 are enforced by the named tests and commands above. All of them were run and are green: the RED is
recorded, removed asserts are 0, the forbidden-token grep is 0, and the interpreter check is in Task 3 verify.

## Self-Check: PASSED

The three created scripts and test file are present at HEAD. Commits `a7b5348c3c`, `b59206c173` and `fa8b36230e`
are in `git log`.
