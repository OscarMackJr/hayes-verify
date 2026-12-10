---
phase: 82-driver-run-service-test-hardening
plan: 01
subsystem: demo5-real-render-driver
tags: [demo5, driver, CLDRV-01, CLDRV-02, CLGOV-01, fail-closed, hardening]
requires: []
provides:
  - "main checks everything, then writes through a '.<name>.partial' temp name (D82-01)"
  - "unexpected exceptions are one hit (exit 3), printed 'error <step>: <ClassName>' only (D82-02, R82-P4)"
  - "absent figures are one hit (CR78-IN-01)"
  - "refusal: OUTPUT_DIR_OVERLAPS_INPUT, exit 5 (D82-03)"
  - "main keyword-only injectable roots, figures, module_file, render_fn (D82-04, R82-P4)"
  - "a None module __file__ is shadowed, exit 6 (CR78-IN-03)"
  - "tests/test_demo5_real_render_driver.py: six CLDRV-01 tests + two T-82-07 AST guards"
  - "test_each_imported_detector_is_called; the inputs leg renders between listings (CLDRV-02)"
affects: [82-02, 82-03]
tech-stack:
  added: []
  patterns:
    - "check-then-write: every check and both after-listings before the one write"
    - "step-named error entries carrying only the exception class name"
    - "AST guards over a test file's own source, each with one in-memory plant per form"
key-files:
  created:
    - tests/test_demo5_real_render_driver.py
    - .planning/phases/82-driver-run-service-test-hardening/82-01-SUMMARY.md
  modified:
    - scripts/demo5_real_render.py
    - tests/test_demo5_real_render.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "Agent pick (not a ruling): temp name '.' + name + '.partial', re-hashed, Path.replace, unlink(missing_ok=True) in finally"
  - "Agent pick (not a ruling): a step exception is counted under the existing figures check; no new counts key"
  - "Agent pick (not a ruling): IN-02 proof is AST over the whole driver plus runtime counting wrappers on 11 detectors"
  - "Agent pick (not a ruling): shard-1 collected/unsharded_collected bumped by 8, seconds unchanged"
  - "Agent pick (not a ruling): the R82-P1 helper passes figures=None when deriving figures raises a driver _REFUSALS"
  - "Agent pick (not a ruling): blind except lines carry '# noqa: BLE001' with a D82-02 rationale (ruff BLE001)"
metrics:
  completed: 2026-12-10
  tasks: 4
  files_modified: 6
---

# Phase 82 Plan 01: driver fail-closed and real-render test hardening (CLDRV-01, CLDRV-02) Summary

The real-render driver now runs every check before it writes. The checks run in this order: shadow 6, output dir 5
(not empty, then overlap), refusal 2, hits 3, listing changed 4. Only after all of them pass does it write, to
`.<name>.partial`, and then replace that file to the final name. An unexpected exception in a detector or in the
results, render, re-verification or figure step is one hit (exit 3), printed as `error <step>: <ClassName>` only.
Absent figures are also a hit. An output directory inside an input root is refused with exit 5. `main` takes
injectable keyword roots, and its six exit codes are tested over `tmp_path` fixture stores. Two AST guards prove
the new test file never reaches the real store. The real-render test now proves that each imported detector is
called, and it renders between its before- and after-listings. That store leg passed once as the D82-05 probe.

## Commits

| Task | Commit | Subject |
|---|---|---|
| 1 | `52855c89f1` | fix(82-01): the driver checks everything, then writes; exit codes over tmp stores (CLDRV-01; D82-01..04, R82-P4) |
| 2 | `7a62d306bf` | chore(82-01): shard-1 and estimates entries for the driver test file (D82-09, CLGOV-01) |
| 3 | `03b9dc720a` | test(82-01): each imported detector is called; the inputs leg renders between listings (CLDRV-02; D82-05) |
| 4 | (this commit) | docs(82-01): summary |

## Binding decisions applied

- **D82-01 (CR78-WR-02):** Check everything, then write. Every check runs first, in today's order: shadowed package 6, output dir 5, render refusal 2, hits 3, store or retained listing changed 4. The after-listings are taken before any write. Only a run that passes every check writes, to a temp name in the output dir, then replaces to the final name. Each exit code keeps its current meaning; only the write moves. `test_a_failed_input_check_leaves_no_render` proves no render file exists after a failed check.
- **D82-02 (CR78-WR-03, CR78-IN-01):** No new exit code. SC1's exit set 0/2/3/4/5/6 stays exact. An unexpected exception in a detector, or in the figure, re-verification or results step of the checks, counts as one hit (exit 3). Only the exception's class name is printed, never a traceback, path or value. Absent figures count as a hit, never a clean 0. `main` always supplies figures.
- **D82-03 (CR78-WR-01):** An `--output-dir` equal to or inside the store root, the retained parent or the repository root is refused with exit 5 and the refusal line `refusal: OUTPUT_DIR_OVERLAPS_INPUT`. It is checked right after the not-empty check, before any listing or render. The shadow check (exit 6) still runs first.
- **D82-04 (CR78-WR-04):** `main` gets injectable roots: keyword parameters that default to the module constants. `test_main_exit_codes_and_fail_closed_order` drives exits 0/2/3/4/5/6 over `tmp_path` stores and never reads `C:/temp/v67-run/...`.
- **D82-05:** `test_each_imported_detector_is_called` ran once, in the Task 3 set, and was deselected from the Task 4 light set. `test_the_inputs_are_unchanged_by_the_render` ran once, last, as the probe. Every other store leg stayed suite-only.
- **D82-09:** This was plan 1 of 3, run serially on the main tree. The new driver test file is in shard-1, with an estimates entry from its own single-file run. Its verify set included the CLGOV-01 gates.
- **R82-P1:** the selection was "Run 14 non-store legs (Recommended)". `_result` and `_counts` now supply fixture-derived figures, and the 14 non-store legs ran in the Task 1 and Task 3 sets.
- **R82-P4:** the selection was "Wide keywords; render error = exit 3 (Recommended)". `main` has the full keyword set, and a render-function exception counts as one hit (exit 3), printed with its class name only.
- **A3** (uncaught `build_inputs`/`listing` failures) is **unchanged and not ruled**. Those paths still raise, as they did at BASE.

## Agent picks (not rulings)

- The temp name is `"." + name + ".partial"`. It is re-hashed, moved with `Path.replace(target)`, and removed with `unlink(missing_ok=True)` in `finally`. No import was added (C2). agent pick (not a ruling)
- A step exception gives `RenderResult(None, None, None, None, counts, None, (entry,))`, with `figures`=1 and the other counts 0. A figure-comparison exception inside `check_counts` is counted under `figures`. No new `counts` key was added. agent pick (not a ruling)
- The IN-02 proof has an AST half (12 names) and a runtime half (11 counting wrappers). `store_records` is covered by the AST half only. agent pick (not a ruling)
- The shard bump is +8 on both `collected` and `unsharded_collected`. `seconds` is unchanged. agent pick (not a ruling)
- The R82-P1 `_result` helper falls back to `figures=None` when deriving figures raises a driver `_REFUSALS`. agent pick (not a ruling)
- `T-82-07` is split into two guards: `unguarded_main_calls` checks only that the root keywords are present, and `module_root_reads` checks every module-constant root read. agent pick (not a ruling)

## RED evidence (Task 1, BASE driver, new test file only)

The RED run gave `6 failed, 2 passed in 1.08s`. Every failure was an AssertionError raised by the test's first assertion. None was an ImportError, NameError, AttributeError or TypeError escaping the test. The two passes were `test_no_driver_main_call_reads_the_real_store` and `test_no_driver_test_reads_a_module_root`.

| Test | First assertion line (verbatim) |
|---|---|
| test_the_output_dir_may_not_overlap_an_input_root | `AssertionError: driver.output_overlap_problems is missing` |
| test_a_failed_input_check_leaves_no_render | `AssertionError: ([416], [417, 418, 427, 429, 433, 435, ...])` / `assert 416 > 435` |
| test_an_unexpected_exception_is_a_hit_not_a_traceback | `AssertionError: assert 'PlantedError' == 1` |
| test_main_exit_codes_and_fail_closed_order | `AssertionError: []` / `assert {'figures', '... 'store_root'} <= set()` |
| test_absent_figures_are_not_a_clean_zero | `assert 0 == 1` |
| test_a_missing_module_file_is_shadowed | `assert 'TypeError' == ["hayes_verify is not the repository's src"]` |

## The five exact error lines (asserted by test_an_unexpected_exception_is_a_hit_not_a_traceback)

`error section_problems: PlantedError`, `error results: PlantedError`, `error render: PlantedError`,
`error reverification: PlantedError` and `error figures: PlantedError`. Each leg returned exit 3. None of
them printed `Traceback`, `str(tmp_path)` or `value-7319` on stdout or stderr, and none left a file in the
output directory. The precondition held: the case has a package and its terminal state is `SEALED`.

## T-82-07 plant results (asserted in the tests; also recorded by a scratch script under SCRATCH)

The file's own source gave `unguarded_main_calls == []` and `module_root_reads == []`. Each plant returned
the count shown below.

| Plant | Result |
|---|---|
| unguarded called main | 1 (`[508]`) |
| uncalled main | 1 (`[507]`) |
| (a) STORE_ROOT, RETAINED_PARENT, RETAINED_CHILD_NAME, OUTPUT_DIR, REPO_ROOT | 1 each |
| (b) non-constant subscript | 1 |
| (c) DRIVER.get outside _driver_function | 1 |
| (d) alias | 1 |
| (e) `__kwdefaults__` / `__globals__` | 1 / 1 |
| (f) second run_path | 1 |
| explicit-root main call | `unguarded_main_calls` `[]`; `module_root_reads` 3 |
| build_inputs call | 1 |

## CLDRV-02 evidence

- The in-memory AST plant replaced exactly 1 `_guarded(percent_problems, ...)` call, and `uncalled_detectors` returned `['percent_problems']`.
- Runtime counts on `retained_matching` were `redaction_problems 1, section 16, claim_values 1, percent_problems 1, banned_word_problems 1, section_problems 1, order_problems 1, empty_section_problems 1, header_order_problems 1, summary_count_problems 1, limitation_problems 1`. The result had refusal `None` and no hits.
- The AST one-liner over `test_the_inputs_are_unchanged_by_the_render` printed `2 2`. No pin constant was edited.

## Estimates entry as written

```json
{
  "path": "tests/test_demo5_real_render_driver.py",
  "seconds": 2.7,
  "summary_line": "8 passed in 2.70s"
}
```

The single-file run exited `0` with `8 passed in 2.70s`. The shard-1 `collected` went from 303 to 311 and `unsharded_collected` from 9997 to 10005.

## Verify results (verbatim summary lines; exit codes read from .exit files)

- Pre-check at BASE (non-store selection): exit `0`, `14 passed, 3 deselected in 3.53s`. Collect-only counts matched every pre-registered figure.
- Task 1: exit `0`, `30 passed, 3 deselected in 8.33s`. ruff printed `All checks passed!`. The greps printed 1 / 1 / 0 / 0, and `JSON_DIFF=0`. The removed-line audit showed only `_result`'s `figures=None` line.
- Task 2 partition gates: exit `0`, `56 passed in 11.48s`. Both JSON files printed `False True True`. HEAD~1..HEAD lists exactly the two JSON files.
- Task 3: exit `0`, `31 passed, 3 deselected in 7.92s`. ruff printed `All checks passed!`.
- **Light:** exit `0`, `112 passed, 4 deselected in 68.49s (0:01:08)`
- **Heavy:** exit `0`, `752 passed in 484.62s (0:08:04)`
- **Governance:** `GOV_DIFF=0`. The name-status lists `M scripts/demo5_real_render.py`, `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `M tests/test_demo5_real_render.py` and `A tests/test_demo5_real_render_driver.py`.
- **D82-05 probe** (`tests/test_demo5_real_render.py::test_the_inputs_are_unchanged_by_the_render`, run once, last): exit `0`, `1 passed in 0.70s`
- Porcelain count: 266 after every commit, equal to PORC0.

## Deviations from Plan

1. **[Rule 3 - Blocking] ruff BLE001 on the plan-mandated `except Exception` clauses.** The plan requires `except Exception` in `_guarded`, the figure check and the four `render_checked` steps (D82-02), and in the test's `_outcome`. ruff flags each one as BLE001. Each line now carries `# noqa: BLE001 -- a hit, never a traceback (D82-02)` in the driver, or `-- the class name is the outcome under test` in the test file. This follows the repository's D-05 precedent of rationale-carrying `# noqa: BLE001`. Neither file is on the AA4 lint surface that `test_the_only_ruff_suppression_is_the_documented_one` pins. Commit `52855c89f1`.
2. **Overlap-test sibling and upper-case legs use a single-root list.** In the fixture layout, the store and the case repository lie inside the retained parent (`base/retained/caseN/...`). A `<store_root>x` sibling is therefore inside the retained parent. So the `[]` sibling assertion, and the upper-cased `+ "/x"` assertion, call `output_overlap_problems` with `[store_root]` alone. The legs for a dir equal to each root and a dir inside each root use all three roots.
3. **Small lint restructures in the new test file** (FURB192 `min`, SIM114/SIM102). These made no behaviour change.

## Observation (not changed, not ruled)

In `check_counts`, `claim_values(text)` is evaluated as an argument before `_guarded(limitation_problems, ...)` runs. So an exception raised inside `claim_values` itself would still propagate uncaught. The plan's four steps and D82-02's detector guard do not cover this argument evaluation, so it is left for the developer or Phase 83. A3 (`build_inputs`/`listing`) is likewise unchanged.

## Known Stubs

None.

## Self-Check: PASSED

- The commits `52855c89f1`, `7a62d306bf` and `03b9dc720a` exist on the branch.
- `tests/test_demo5_real_render_driver.py` exists. The scratch files are only under `C:/temp/v71-p82`.
- No STATE, ROADMAP or REQUIREMENTS file was edited, no tracking helper was called, and nothing was ticked.
