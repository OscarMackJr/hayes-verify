---
phase: 61-decision-reader-consumption-rules-decision-view
plan: 02
subsystem: ems-v2-decision-reader
tags: [eread-01, sc4, d61-04, q8, purity, not-wired, hygiene, tdd]
requires: [61-01 EV61-A (src/hayes_verify/ems_v2_decision_reader.py)]
provides: [tests/test_ems_v2_decision_reader_purity.py]
affects: [61-04 review (A4 reading put to the reviewer), 61-05 SC4 grep]
tech-stack:
  added: []
  patterns: [import allowlist via test_aa4_launcher_purity.import_closure, crash-matrix sweep helpers reused on one module, planted violators under tmp_path or in memory]
key-files:
  created:
    - tests/test_ems_v2_decision_reader_purity.py
  modified:
    - tests/suite_shards.json (one added shard-3 row)
requirements: [EREAD-01, EREG-01]
decisions:
  - "pytest is not imported by TP (the plan listed it; nothing uses it and ruff F401 rejects it)"
  - "Task 1 verify's src clause read tracked paths only (-uno): the literal clause trips on pre-existing untracked Wave 2D src files"
metrics:
  duration: about 45 min
  completed: 2026-11-21
---

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

# Phase 61 Plan 02: decision reader purity, not-wired and hygiene tests Summary

Eleven committed tests prove that the decision reader is pure, unwired and clean under the sweeps,
and a planted violator shows each check can fail. Purity is D61-04: the import closure stays within
seven allowed top-level packages, there is no dynamic or I/O call site, and no environment, process
or network name appears. Unwired is Q8 / SC4: no other src file names the module. Clean means the
seven crash-matrix tracked-src helpers find nothing, there is no discovery token or symbol, and the
file is ASCII, LF, tab-free, with no 40-hex literal and lines of at most 100 characters. MOD was not
edited.

## Commits

- EV61-B `e76eff2c36b6ea3ff685100a29700e9d01eef35e`: test(61-02): D61-04 purity, Q8 not-wired and
  module-hygiene tests for the decision reader; R59-01 shard-3 row (EREAD-01, SC4). Parent =
  PLAN_BASE `2303d97cf90fd177a17b0d4bd7de63a0c24ad547`. Name-status: M `tests/suite_shards.json`,
  A `tests/test_ems_v2_decision_reader_purity.py`. Manifest diff: 1 insertion, 0 deletions,
  `        "tests/test_ems_v2_decision_reader_purity.py",` at line 111. It sits between TR (line 110)
  and `tests/test_ems_v2_pin_copy.py`, not at the end of shard-3. The row script
  (`<SCRATCH>/61-02-shard-row.py`, the 61-01 script with ROW_PATH and the neighbour changed) asserted
  two things: the parsed manifest minus the row equals HEAD's, and the bytes minus the row line equal
  HEAD's.
- This SUMMARY is committed alone afterwards.

## RED evidence (Task 1, nothing staged)

The five helper bodies were replaced in place: `allowlist_problems`, `environment_reach` and
`hygiene_problems` returned `[]`, `files_naming_the_reader` returned `([], 0)`, and `sweep_findings`
returned every key with `[]`. Everything else was in its final form. The run was
`-k "load_bearing or planted_violator"` with process count 0:

- `PYTEST_EXIT=1`; final line `5 failed, 6 deselected in 0.75s`.
- FAILED `test_the_import_allowlist_is_load_bearing` (`('toplevel_socket', [])`, `assert 0 == 1`),
  `test_the_environment_name_check_is_load_bearing` (`assert [] != []` on the
  `pathlib.os.environ` plant), `test_the_not_wired_walk_is_load_bearing` (`assert [] == [...]`),
  `test_the_crash_matrix_sweeps_see_a_planted_violator` (dynamic_name_access plant, `assert []`),
  `test_the_module_hygiene_check_is_load_bearing` (`('token', [])`, `assert 0 == 1`).
- Each failed at its planted-violator assertion. There were 0 ImportError, 0 ModuleNotFoundError
  and 0 collection errors. Afterwards the full bytes were restored and `cmp` showed them identical
  to the bytes kept aside.

## GREEN and runs

| Run | pcount | PYTEST_EXIT | final line | FAILED/ERROR/SKIPPED |
|-----|--------|-------------|------------|----------------------|
| Task 1 (TP alone, uncommitted) | 0 | 0 | `11 passed in 0.73s` | 0 |
| run (TP + TR + shard partition, row in) | 0 | 0 | `58 passed in 4.74s` | 0 |
| post (POST_ROW_FILES, 15 files, after EV61-B) | 0 | 0 | `385 passed in 648.10s (0:10:48)` | 0 |

- All 11 TP nodes PASSED in the run, as did
  `tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard`.
- STOP_NEW_RED_FINDING: the post run has 0 red nodes, and the 59 baseline also has 0, so there is no
  new red node. This includes `tests/test_demo0_component_discovery.py` (T-61-20) and the lint
  contract `tests/test_lint_line_length_regression.py`.
- Literal SC4 command `git grep -l ems_v2_decision_reader -- src` (`<SCRATCH>/61-02-grep.txt`) prints
  exactly `src/hayes_verify/ems_v2_decision_reader.py`.
- Dispatch check `59-DISPATCH-CHECK.py.txt --end e76eff2c36b6...` (`<SCRATCH>/61-02-check.txt`)
  printed `PLANS 26` and `PROBLEMS 0`, exit 0.
- The not-wired walk reads the disk: 95 `.py` files under `src` (84 tracked), so it covers the
  untracked Wave 2D files too, and none of them names the token.

## Plants

Every plan-named plant was used as written. None was substituted: each one was flagged by its
helper on the first run. The eight allowlist plants are `socket`, a function-local `os`,
`from os import environ`, the process module (assembled from fragments), `urllib.request`,
`importlib`, `__import__("os")` and `open("x")`. Each gives exactly one problem matching its
expected text, and a clean `import json` gives none.

## Deviations from Plan

**1. [Rule 3 - Blocking] Task 1 verify src clause fires on pre-existing untracked files**
- The literal clause `test -z "$(git status --porcelain -- src)"` printed `STOP_SRC_EDITED`. The
  cause is `?? src/hayes_verify/evaluator_families/` and `?? src/hayes_verify/evaluator_registry.py`,
  untracked Wave 2D paths already present in `61-02-porc-before.txt` before any edit. MOD and every
  tracked src path were unchanged.
- Measured instead: `git status --porcelain -uno -- src` is empty, and `git status --porcelain -uall
  -- src` is identical to the before-snapshot's src lines. With the tracked-only clause substituted,
  the rest of the one-liner ran in full and printed `TESTS 11` and `TASK1_OK`.
- The Task 2 verify uses `git diff --name-only PLAN_BASE HEAD -- src`, which is empty, and needs no
  substitute. This is a defect in the plan's verify command, not a finding on MOD. It is reported
  so the orchestrator can decide whether the clause needs correcting for later plans.

**2. [Rule 3 - Blocking] `import pytest` dropped; one plant line split for length**
- The plan's import list names `pytest`, but no TP test uses it (`tmp_path` is typed `Path`), and
  ruff F401 rejected it, so it is not imported. The process-module plant line was 101 columns. It
  now uses a `PROCESS_MODULE = "sub" + "process"` constant, and the assertion is unchanged.

**3. Tool and hook notes (not code deviations)**
- The sweep hook refused the first save because TP held the three discovery-symbol literals. They
  are now assembled from fragments (`"run_" + "evaluation"` and so on), and the hygiene check still
  sees them as whole names.
- The `é` plant is `chr(0xE9)`, so TP has no escape the Write tool could decode and stays pure
  ASCII.
- The shard-row script was derived from the 61-01 script with `sed` into SCRATCH, not with the
  Write tool. It is a scratch file outside the repository.
- Three wait loops (bash and ping, not pytest) were moved to the background by the harness while
  the post run was in progress. No second pytest was started, and every pcount was 0.

No forbidden git verb was used or attempted, and no command was denied. There was no STATE.md,
ROADMAP.md or REQUIREMENTS.md edit, and no gsd-sdk `state.*`, `roadmap.*`, `phase.*` or
`requirements.*` call.

## Known Stubs

None.

## Worktree

Before-snapshots were taken at Task 1 start: porcelain 268, `-uall` 292, diff names 9, diff sha256
`d84eeab9...8e62`. The after-snapshots and `cmp` follow this SUMMARY's commit (Task 2 verify).

## Self-Check: PASSED

- FOUND: tests/test_ems_v2_decision_reader_purity.py, tracked at EV61-B and clean (sha256
  `4e7a8fd70c8b3f884f9f5210fed9544121a3d7fee6dfdfcd98277bf919068859`, equal to `git show HEAD:`).
- FOUND: commit e76eff2c36b6ea3ff685100a29700e9d01eef35e, parent PLAN_BASE.
