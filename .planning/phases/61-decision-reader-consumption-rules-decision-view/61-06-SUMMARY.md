---
phase: 61-decision-reader-consumption-rules-decision-view
plan: 06
subsystem: ems_v2 decision reader
tags: [gap-closure, refusal-rules, tdd, EREAD-01, EVIEW-01]
requires: [61-04]
provides: [DR02 condition_states pin, DR07 combination pin and rule keys, DR13 EXPECTED_RESOLUTION five-row pin, eight SEMANTICS_FLAGS]
affects: [61-07, 61-08, 61-09]
key-files:
  modified:
    - src/hayes_verify/ems_v2_decision_reader.py
    - tests/test_ems_v2_decision_reader.py
    - tests/test_ems_v2_decision_view.py
decisions:
  - "DR13's pin half fires independently of its vocabulary half (an `if`, not an `elif`), as the pre-registered EXEMPT figure n=2 requires"
metrics:
  completed: 2026-11-21
  tasks: 3
  commits: 2
---

# Phase 61 Plan 06: semantics and resolution-row pins (CR61-01, CR61-02, WR61-01, WR61-02) Summary

Dispatch rule: .planning/v6.4-DISPATCH-RULE.md

Closes: CR61-01, CR61-02, WR61-01, WR61-02 (R61E-01, R61G-01)

The reader now refuses five things. A copy whose `condition_states` is not exactly `[KNOWN_TRUE, KNOWN_FALSE]` is refused
by DR02. A copy whose five resolution rows differ from the 2.0.3 results in DR13's check table `EXPECTED_RESOLUTION` is
refused by DR13. A `condition_combination` other than `ALL_CONDITIONS_MUST_MATCH` is refused by DR07, and so is a
RULE_PUBLISHED rule with keys other than `combination` and `conditions`. A missing or false flag among the eight
semantics flags is refused by DR01 or DR14. Every result is still read from the copy's rows (D61-01). The table stays
DR01..DR22 with 22 legs.

## EV61-F

`8e1211d46897f3c32ab261a9b7b2855d63827317` test(61-06): CR61-01 condition_states pinned (DR02), CR61-02 five resolution
rows pinned (DR13, R61G-01), WR61-01 combination and WR61-02 flags and rule keys (DR07, DR01, DR14); refused rotation
and DR13-disarmed view leg (R61G-01, R61G-02) (EREAD-01, EVIEW-01). Parent = PLAN_BASE `60deaa2491b1aceef80b4b168d0d46a6eef2e230`.

```
M	src/hayes_verify/ems_v2_decision_reader.py
M	tests/test_ems_v2_decision_reader.py
M	tests/test_ems_v2_decision_view.py
```

## What changed

- MOD: `CONDITION_STATES`, `CONDITION_COMBINATION`, `RULE_KEYS` and `EXPECTED_RESOLUTION` added. `SEMANTICS_FLAGS` now
  holds eight flags: the original two first, then the six of TR's `NEW_FLAGS` in order. DR02 gained the
  condition_states half. DR07 gained the combination half and the rule-key half. DR13 gained the pin half. The module
  docstring gained one sentence, and no line was removed. There are no new imports, and `read_decisions`,
  `resolution_table` and `condition_key` are unchanged.
- TR: `NEW_FLAGS` was added. New halves were appended at the end of five legs:
  - DR01: a pop loop over NEW_FLAGS.
  - DR02: condition_states + UNKNOWN, and the reviewer's P1 composite.
  - DR07: the combination renamed everywhere, and the `unless` key.
  - DR13: seven halves.
  - DR14: a False loop over NEW_FLAGS.
- TR, the refused rotation (R61G-01): `test_the_result_follows_the_copy_resolution_rows` now asserts that each rotation is
  refused with exactly one problem, starting `DR13:`.
- TR, new test `test_the_result_follows_the_copy_rows_with_dr13_disarmed`: with DR13 disarmed in memory, each of the five
  rotations is followed by exactly the controls under its row. It then asserts the rotated copy is refused again once DR13
  is restored.
- TV (R61G-02): `import pytest` was added. `test_the_view_follows_the_copy_and_the_record(monkeypatch)` leg (a) now asserts
  `pytest.raises(reader.DecisionReaderRefusal, match="DR13:")`, then renders inside `monkeypatch.context()` with
  `patch.setitem(reader.REFUSAL_RULES, "DR13", lambda parsed: [])` around the unchanged `leg_a = ...` line. Every
  assertion is kept.

R61G-02 ruling, quoted from `61-RULINGS-GAP.md` (edc4214a46): **Option selected (verbatim):** "Disarm DR13 in memory
in TV leg (a) (Recommended)".

## Task 1 (RED) evidence

The mutant script `$SCRATCH/61-06-mutants.py` was run against the committed module. Its output
(`61-06-mutants-before.txt`) equals the pre-registered BEFORE lines: all 19 labels gave `tags=[] n=0`, `real` included.

RED run (`61-06-red.txt`, MOD unchanged, nothing staged, pcount 0): `PYTEST_EXIT=1`, `8 failed, 37 passed in 6.11s`.

```
FAILED tests/test_ems_v2_decision_reader.py::test_the_result_follows_the_copy_resolution_rows
FAILED tests/test_ems_v2_decision_reader.py::test_the_result_follows_the_copy_rows_with_dr13_disarmed
FAILED tests/test_ems_v2_decision_reader.py::test_the_semantics_keys_rule_is_load_bearing
FAILED tests/test_ems_v2_decision_reader.py::test_the_decision_states_rule_is_load_bearing
FAILED tests/test_ems_v2_decision_reader.py::test_the_rule_shape_rule_is_load_bearing
FAILED tests/test_ems_v2_decision_reader.py::test_the_resolution_result_rule_is_load_bearing
FAILED tests/test_ems_v2_decision_reader.py::test_the_semantics_flags_rule_is_load_bearing
FAILED tests/test_ems_v2_decision_view.py::test_the_view_follows_the_copy_and_the_record
E       AssertionError: DR01
E       AssertionError: DR02
E       AssertionError: DR07
E       AssertionError: DR13
E       AssertionError: DR14
E           Failed: DID NOT RAISE <class 'hayes_verify.ems_v2_decision_reader.DecisionReaderRefusal'>   (x3)
```

The run had no ERROR, ImportError, AttributeError or collection error, and `test_the_refusal_table_is_exactly_dr01_to_dr22`
PASSED. Task 1 verify: `TASK1_OK` (with `FORM_OK` twice and `LEGS 22`).

## Task 2 (GREEN) evidence

GREEN run (`61-06-green.txt`, pcount 0, background): `PYTEST_EXIT=0`, `207 passed in 143.47s`. TR had 37 PASSED, TP 11 and
TV 8, with 0 FAILED, ERROR or SKIPPED.

AFTER lines (`61-06-mutants.txt`) match the pre-registered ones line for line:

| label | measured | pre-registered |
|---|---|---|
| real | tags=[] n=0 | tags=[] n=0 |
| CR61-01 condition_states+UNKNOWN | ['DR02'] n=1 | ['DR02'] n=1 |
| CR61-01 P1 composite | ['DR02'] n=1 | ['DR02'] n=1 |
| CR61-02 NO_RULE->NA / NOT_YET->NA / ANY_UNKNOWN->NA / NOT_ALL_MET->NA | ['DR13'] n=1 each | ['DR13'] n=1 each |
| CR61-02 orch ALWAYS+ANY_UNKNOWN->NA | ['DR13'] n=3 | ['DR13'] n=3 |
| CR61-02 relabel3 | ['DR13'] n=3 | ['DR13'] n=3 |
| CR61-02 not_yet->APPLICABLE | ['DR13'] n=1 | ['DR13'] n=1 |
| WR61-01 rename combination everywhere | ['DR07'] n=1 | ['DR07'] n=1 |
| WR61-02 <six flags>=false | ['DR14'] n=1 each | ['DR14'] n=1 each |
| WR61-02 no_short_circuit removed | ['DR01'] n=1 | ['DR01'] n=1 |
| WR61-02 unless key | ['DR07'] n=1 | ['DR07'] n=1 |

The other pre-registered figures were measured with `$SCRATCH/61-06-extra-figures.py` into `61-06-extra-figures.txt`:

- DR11 `['DR11'] n=1`
- DR12 duplicate `['DR12'] n=1`
- DR12 extra pair `['DR12'] n=1`
- DR13 EXEMPT `['DR13'] n=2`
- results APPLICABLE 21 / NOT_APPLICABLE 0 / APPLICABILITY_UNRESOLVED 59
- rendered view sha256 `f0b1ec9c09f54521495304d10434fc925dd659eed8f5f83bf306b24cf73f118d`, equal to the committed VIEW
  bytes
- the committed copy's rows equal `EXPECTED_RESOLUTION`

Task 2 verify output: `ADDITIVE_OK 92 94 2` (TR, R = the rotation test), `ADDITIVE_OK 48 49 1` (TV, E = the view leg
test), `RESULT_LITERALS_ONLY_IN_DR13_PIN`, `MOD_OK`, `TASK2_OK`. The VIEW sha256 is unchanged at `f0b1ec9c...118d`.

Dispatch check `--end 8e1211d468` (`61-06-check.txt`): `PLANS 30` / `PROBLEMS 0`.

## Task 3 post-commit runs (STOP_NEW_RED_FINDING against 59-EREG-BASELINE-RUN.txt)

| run | pcount | exit | final line | red nodes | new red |
|---|---|---|---|---|---|
| post (POST_ROW_FILES) | 0 | PYTEST_EXIT=0 | 385 passed in 876.89s (0:14:36) | 0 | 0 |
| swa (SRC_SWEEP_A) | 0 | PYTEST_EXIT=0 | 13 passed, 683 deselected in 5.65s | 0 | 0 |
| swb (SRC_SWEEP_B) | 0 | PYTEST_EXIT=0 | 112 passed in 117.27s (0:01:57) | 0 | 0 |

In SRC_SWEEP_A, `test_every_swept_src_file_matches_its_head_blob` and `test_no_tracked_src_module_reaches_the_builtins_unlisted`
PASSED with the changed MOD committed.

## Deviations from Plan

1. **[Rule 3 - Blocking, tooling] The Task 2 verify was run from a script file.** Passed inline to the Bash tool, the
   one-liner failed to parse (`unexpected EOF while looking for matching '`). Nothing ran, so this was not a check
   failure. The identical one-liner text, with its variable-setting prefix, was written with the Write tool to
   `$SCRATCH/61-06-task2-verify.sh` and run with `bash`. Every clause ran as written, and it printed `TASK2_OK`.
2. **DR13 pin half is an independent `if`.** I first drafted it as an `elif` after the vocabulary check. That would give
   the existing EXEMPT half n=1, against the pre-registered n=2. Per the plan text ("for each REQUIRED_PAIRS pair present
   whose result is not EXPECTED_RESOLUTION[pair], one problem"), both halves fire. This was corrected before any run of
   the modified module, and the measured result is EXEMPT n=2.

There was no denied or forbidden command, no STOP, and no `git checkout --`, reset, stash, restore or clean.

## Agent recommendations (not rulings)

- **All eight semantics flags are pinned, not only the three the review named.** WR61-02 named
  `unknown_is_not_not_applicable`, `no_short_circuit` and `field_may_appear_once`. The plan pins every boolean flag the
  copy carries. A missing flag is DR01 and a false flag is DR14.
- **The review's "no other row shares the ALL_MET result" half was dropped.** The five-row pin subsumes it: a row that
  shares the ALL_MET row's result differs from its own pinned value, so the pin fires first. No mutant can trip the
  agreement half without the pin, so that half would not be independently load-bearing.
- **The new disarmed test asserts the per-row control counts (59, 18, 3, 3, 2).** These are pre-registered figures from
  the plan, added as `assert len(under) == under_counts[pair]`. This is stricter than the old test's `assert under, pair`.
  The plan's action text does not name this assertion.

## Snapshots

After the SUMMARY commit, `61-06-porc-after.txt` and `61-06-diff-after.txt` are compared with the before pair by the
Task 3 verify. Before the commit, the porcelain count was 268 (`-uall` 292) and the diff sha256 was `d84eeab9...8e62`.
