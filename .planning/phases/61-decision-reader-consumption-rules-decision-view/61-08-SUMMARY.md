---
phase: 61-decision-reader-consumption-rules-decision-view
plan: 08
subsystem: ems_v2 decision reader
tags: [gap-closure, refusal-rules, tdd, EREAD-01, EVIEW-01]
requires: [61-07]
provides: [DR20 over every rendered header value and key, DR01 distinct applicability_vocabulary]
affects: [61-09]
key-files:
  modified:
    - src/hayes_verify/ems_v2_decision_reader.py
    - tests/test_ems_v2_decision_reader.py
decisions:
  - "DR20 runs its header checks even when the controls cannot be read; only the treatment and prerequisite checks need the controls, and each reads the first control (DR19 makes them uniform)"
metrics:
  completed: 2026-11-21
  tasks: 3
  commits: 2
---

# Phase 61 Plan 08: every rendered header value and key checked before the view (WR61-04) Summary

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

Closes: WR61-04 (R61E-01)

`render_decision_view` can no longer be forged, gain a column or fail with UnicodeEncodeError. DR20 now checks every
string the view writes, not only the row cells:

- **Header values** must be printable ASCII without `|`: the two loader paths, `authority_id`, `version`, the target
  repository and commit, each fact state, the unknown treatment, and each prerequisite element.
- **Header keys** must be printable ASCII without `|` and without `: `: each fact name and each
  `applicability_vocabulary` entry (the entry is also the result cell).
- **Prerequisite elements** may not hold `, `, because the header joins the list with it.

DR01 refuses an `applicability_vocabulary` that repeats an entry. Every failure is refused, never escaped or
normalised. The table stays DR01..DR22 (22 legs). `render_decision_view` is unchanged and the view's bytes are
unchanged.

## EV61-H

`9abc2bf555d748588598a1fc967bc77b6a6e66fd` test(61-08): WR61-04 every rendered header value and key checked before
the view (DR20), vocabulary entries distinct (DR01) (EREAD-01, EVIEW-01). Parent = PLAN_BASE
`a23badd66652e912f65f20491ea64c5daa40dc8b`.

```
M	src/hayes_verify/ems_v2_decision_reader.py
M	tests/test_ems_v2_decision_reader.py
```

## What changed

- **MOD `_dr01_semantics_keys`:** when `applicability_vocabulary` is a list of strings that repeats an entry, it adds
  one problem, `DR01: applicability_vocabulary repeats <sorted repeated entries!a>`.
- **MOD `_dr20_cell_text`:**
  - The per-control cell checks are kept exactly. The early `return []` when the controls are unreadable is gone; the
    cell loop now runs over an empty list in that case.
  - It adds the header-value problem `DR20: <what> holds a character the view cannot carry`, the header-key problem
    `DR20: <what> <value!a> cannot be a view header key` and the prerequisite problem
    `DR20: the prerequisite <value!a> holds ', '`.
  - A value that is not a string is left to DR01, DR04 or DR15. The target and the facts are read only when they are
    objects. The docstring is updated.
  - No import was added and no existing problem string changed.
- **TR `test_the_cell_text_rule_is_load_bearing`:** 11 halves appended after the existing loop, each one
  `_assert_load_bearing(monkeypatch, "DR20", ...)` statement, in the pre-registered order:
  - authority_id + `"\nresult_" + NOT_APPLICABLE + ": 80"`
  - version + `\nauthority_blob: 0`
  - version + `chr(0xE9)`
  - treatment + the forged suffix on every control
  - prerequisites `["production, tier"]` on every control
  - treatment + `chr(0xE9)` on every control
  - vocabulary gains `APPLICABLE | X`
  - vocabulary gains `APPLICABLE[:-1] + chr(0xE9)`
  - three record halves, each with schema bytes `b"{}\n"`: the target repository + the forged suffix; `owner` set to
    `KNOWN_TRUE\nx`; a new fact `region: 1`
- **TR `test_the_semantics_keys_rule_is_load_bearing`:** one half appended, the vocabulary gains a second
  `APPLICABLE`.

## Task 1 (RED) evidence

I wrote the mutant script `$SCRATCH/61-08-mutants.py`. It puts `src` first on `sys.path`, asserts that the imported
module is this repository's MOD, and builds every mutant in memory. Run against the committed module, its output
`61-08-mutants-before.txt` equals the 13 pre-registered BEFORE lines: every label, `real` included, gave
`tags=[] n=0`.

RED run (`61-08-red.txt`; MOD unchanged, nothing staged, pcount 0): `PYTEST_EXIT=1`, `2 failed, 37 passed in 3.60s`.

```
E       AssertionError: DR01
E       AssertionError: DR20
FAILED tests/test_ems_v2_decision_reader.py::test_the_semantics_keys_rule_is_load_bearing
FAILED tests/test_ems_v2_decision_reader.py::test_the_cell_text_rule_is_load_bearing
```

Both legs failed at the armed step (`assert armed, tag`). The run had no ERROR, ImportError, AttributeError,
UnicodeEncodeError or collection error. Task 1 verify printed `LEGS 22` and `TASK1_OK`.

## Task 2 (GREEN) evidence

GREEN run (`61-08-green.txt`; pcount 0, background, nothing staged): `PYTEST_EXIT=0`, `210 passed in 78.19s
(0:01:18)`. TR 39, TP 12 and TV 8 nodes PASSED, with 0 FAILED, ERROR or SKIPPED.

AFTER mutant measure (`61-08-mutants.txt`) beside the pre-registered lines. The two are equal and `cmp` is clean:

| label | measured | pre-registered |
|---|---|---|
| real | tags=[] n=0 | tags=[] n=0 |
| WR61-04 authority_id LF forge | ['DR20'] n=1 | ['DR20'] n=1 |
| WR61-04 version LF | ['DR20'] n=1 | ['DR20'] n=1 |
| WR61-04 version non-ascii | ['DR20'] n=1 | ['DR20'] n=1 |
| WR61-04 treatment LF | ['DR20'] n=1 | ['DR20'] n=1 |
| WR61-04 treatment non-ascii | ['DR20'] n=1 | ['DR20'] n=1 |
| WR61-04 prerequisite ', ' | ['DR20'] n=1 | ['DR20'] n=1 |
| WR61-04 vocab '\|' | ['DR20'] n=1 | ['DR20'] n=1 |
| WR61-04 vocab non-ascii | ['DR20'] n=1 | ['DR20'] n=1 |
| WR61-04 vocab dup | ['DR01'] n=1 | ['DR01'] n=1 |
| WR61-04 target repo LF (schema {}) | ['DR20'] n=1 | ['DR20'] n=1 |
| WR61-04 fact state LF (schema {}) | ['DR20'] n=1 | ['DR20'] n=1 |
| WR61-04 fact name ': ' (schema {}) | ['DR20'] n=1 | ['DR20'] n=1 |

Task 2 verify printed `ADDITIVE_OK 97 97 0` (TR; R and E `-`), `RESULT_LITERALS_ONLY_IN_DR13_PIN`, `MOD_OK` and
`TASK2_OK`. The VIEW sha256 is unchanged at `f0b1ec9c09f54521495304d10434fc925dd659eed8f5f83bf306b24cf73f118d`, and
RiskMVP still reads 21 / 0 / 59 (`test_the_pre_registered_figures_hold` PASSED).

Dispatch check `--end 9abc2bf555` (`61-08-check.txt`): `PLANS 30` / `PROBLEMS 0`.

## Task 3 post-commit runs (STOP_NEW_RED_FINDING against 59-EREG-BASELINE-RUN.txt)

| run | pcount | exit | final line | red nodes | new red |
|---|---|---|---|---|---|
| post (POST_ROW_FILES) | 0 | PYTEST_EXIT=0 | 385 passed in 650.21s (0:10:50) | 0 | 0 |
| swa (SRC_SWEEP_A) | 0 | PYTEST_EXIT=0 | 13 passed, 683 deselected in 5.51s | 0 | 0 |
| swb (SRC_SWEEP_B) | 0 | PYTEST_EXIT=0 | 112 passed in 119.42s (0:01:59) | 0 | 0 |

`test_every_swept_src_file_matches_its_head_blob` PASSED with the changed MOD committed.

## Deviations from Plan

1. **[Rule 3 - Blocking, tooling] Verify one-liners run from script files.** As the dispatch allows, I wrote the Task 1
   and Task 2 one-liners, unchanged and with their variable prefix, to `$SCRATCH/61-08-task1-verify.sh` and
   `$SCRATCH/61-08-task2-verify.sh`, and ran them with `bash`. No clause was changed. They printed `TASK1_OK` and
   `TASK2_OK`.
2. **Waiting on background runs.** Foreground waits are moved to the background after 180 s, so I waited for the
   POST_ROW run with short polling loops that only read the exit file. One of them was a venv Python `time.sleep` loop.
   Every waiter had exited before the next pcount was taken, and every pcount was 0. No test or command changed.

Nothing was denied, no forbidden command was run or attempted, and nothing triggered a STOP. I did not use
`git checkout --`, reset, stash, restore or clean.

## Agent recommendations (not rulings)

- **The ban on `: ` in a header key.** A fact name or vocabulary entry holding `: ` would render a line such as
  `fact_region: 1: KNOWN_TRUE`, which a `key: value` reader splits at the wrong place. The ban is a reader-side
  convention, not an EMS rule. Only keys are checked for it; values such as `authority_id` may legitimately hold `: `
  and are checked only for printable ASCII without `|`. If the developer prefers, the key ban could be narrowed to `:`
  alone, or widened to the values as well.
- **Checking the two loader paths.** `authority_path` and `record_path` come from `ReaderInputs`. `load_inputs`
  always sets them to the module constants, so on the real path the check can never fire. It exists because
  `ReaderInputs` is a public NamedTuple that any caller can build, and the header prints both paths. No half disarms it
  on its own: an input changing only a path would trip DR20, but no pre-registered half covers that, so the check is
  exercised only by the real inputs passing. The re-review 61-09 may want a path half.

## Snapshots

Before Task 1: porcelain 268 (`-uall` 292), diff sha256 `d84eeab9...8e62` (`61-08-porc-before.txt`,
`61-08-diff-before.txt`). After the SUMMARY commit, the Task 3 verify compares the after pair with these.
