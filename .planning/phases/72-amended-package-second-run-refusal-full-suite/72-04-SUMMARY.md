---
phase: 72-amended-package-second-run-refusal-full-suite
plan: 04
subsystem: run-service entry (overlap guard, path fold, applicability pin)
tags: [d72-09, cr71-in-06, r72-07, cr71-in-05, r72-04, cr71-in-01, rpkg-01, rreg-01]
requires:
  - 72-03 (e1490d65ae, PLAN_BASE)
provides:
  - entry._roots_overlap, shared by main (through _store_retained_overlap), run and replay
  - entry.path_key folds with .upper()
  - the control_id_type load-bearing leg and the liar-id manifest plant
affects:
  - plan 72-09 (re-records shard counts; this plan adds 3 nodes to tests/test_v67_run_package.py and 1 to tests/test_run_service_applicability_pin.py)
tech-stack:
  added: []
  patterns: [in-memory load-bearing legs (armed / disarmed AssertionError / restored)]
key-files:
  created:
    - .planning/phases/72-amended-package-second-run-refusal-full-suite/72-04-SUMMARY.md
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_v67_run_package.py
    - tests/test_run_service_applicability_pin.py
decisions: []
metrics:
  completed: 2026-12-05
  tasks: 3
  files: 4
---

# Phase 72 Plan 04: Shared overlap guard, upper-case fold, control-id leg Summary

`main`, `run` and `replay` now refuse an overlapping store root and retained set through one guard,
`_roots_overlap`. `path_key` now folds case to upper case, as NTFS does. The control-id exact-`str`
clause of `_applicability_bound` now has a behavioural test that shows it is needed. Every test in
the Task 3 verify set kept its outcome. The one failure is the R71-E1 node, which the plan names
as an expected red.

## Commits

- C72-GUARD `b95a6cf2338ae3e03c9d037ebdd2eb03e3191311`: `fix(72-04): shared overlap guard in
  main, run and replay; upper-case path fold (D72-09, CR71-IN-06, R72-07, CR71-IN-05)`.
  Name-status: `M src/hayes_verify/run_service_entry.py`, `M tests/test_v67_run_package.py`.
- C72-IN01 `1355a168afb52b8af72677c4ead2519f0ee86715`: `test(72-04): behavioural leg for the
  control-id exact-str clause (R72-04, CR71-IN-01)`. Name-status:
  `M tests/test_run_service_applicability_pin.py`.

## Rulings implemented

- D72-09 (CR71-IN-06), selected "Move into a shared guard (Recommended)".
- R72-07 (CR71-IN-05), option selected (verbatim): "Fix (Recommended)".
- R72-04 (CR71-IN-01), option selected (verbatim): "Fix (Recommended)".

Step 0 (`SCRATCH/72-04-start.txt`): the plan sha256 `f7d523f0...2411e` matched. PLAN_BASE was
`e1490d65ae` and PORC0 was 266. All the pre-registered facts held after 72-02's additions:

- the fold line was `return (drive.lower(), *(name.lower() for name in kept))` and the docstring
  said "lower-cased";
- `run` began with the `now` check and then the ledger read;
- `replay` began with `roots = {...}` and then `store.read_run` inside `try`;
- the collect counts were 30 and 50;
- `"\u017f".upper() == "S"` and `"\u0131".upper() == "I"`, and the `.lower()` of each is itself;
- `type(control_id) is not str` occurred once;
- there were 39 `tests/test_run_service_*.py` files;
- the four files that call `entry.main` were as listed.

## What was built

**Entry (C72-GUARD):**

- `path_key` returns `(drive.upper(), *(name.upper() for name in kept))`. Its docstring now says
  "upper-cased (NTFS compares through its upcase table; CR71-IN-05, R72-07)".
- `_roots_overlap(store_root: object, retained_set_directory: object) -> bool` sits after
  `_store_retained_overlap`. It returns False when the retained set is None or either value is
  neither `str` nor a `PureWindowsPath`. Otherwise it returns
  `paths_overlap(str(store_root), str(retained_set_directory))`. The docstring cites D72-09 and
  CR71-IN-06 and says "Lexical; nothing is resolved on disk".
- `_store_retained_overlap` keeps its signature and its dict/key guard. It now returns
  `_roots_overlap(parsed["store_root"], parsed["retained_set"])`.
- `run`: directly after the `now` check, `if _roots_overlap(store_root, retained_set_directory):
  return _envelope(reason_code=SVC_STORE_RETAINED_OVERLAP)`.
- `replay`: its first statement after the docstring is `if _roots_overlap(store_root,
  retained_set_directory): return (REPLAY_RECORDS_UNREADABLE,)`.
- The `run`, `replay` and `main` docstrings each gained one sentence citing D72-09.
- Nothing else was added: no new import, code constant, `except`, `REPLAY_*` code or
  `run_service_*` module.

Acceptance greps on the entry:

| Check | Before | After |
|-------|--------|-------|
| `grep -c "\.lower()"` | 1 | 0 |
| `grep -c "_roots_overlap("` | 0 | 4 |
| `grep -cE "REPLAY_[A-Z_]+: Final"` | 14 | 14 |

**Package tests (C72-GUARD):**

- Two `OVERLAP_TABLE` rows, written with `\u` escapes:
  - `("C:/s/\u017f", "C:/s/S/retained", True)`
  - `("C:/s/\u0131", "C:/s/I/retained", True)`
- An R72-07 docstring on the normaliser test. Its length assertion changed from 22 to 24.
- `_assert_run_overlap_refused`: the retained set is a child of the store root, equal to it, or its
  parent. Each case must give `SVC_STORE_RETAINED_OVERLAP` and exit 35, and nothing is created under
  the case directory.
- `_assert_replay_overlap_refused`: seals one fixture-only run with `test_run_service_entry._run`
  in a `_case`, then replays it with `retained_set_directory=store_root / "x"`. The answer must be
  `(REPLAY_RECORDS_UNREADABLE,)`.
- `test_run_refuses_overlapping_store_and_retained_set` and
  `test_replay_refuses_overlapping_store_and_retained_set`.
- `test_the_shared_overlap_guard_is_load_bearing_for_every_entry`: for main (through the existing
  `_assert_overlap_refused`), run and replay, it calls `_assert_load_bearing(...,
  owner=entry, attribute="_roots_overlap", replacement=lambda *_a: False)`. No `as monkeypatch`.

**Pin tests (C72-IN01):**

- `_manifest_plants` returns a fourth value:
  `liar_ids = {"control_ids": [_LiarEqStr("X" + control_id) for control_id in ids]}`. Its
  docstring names CR71-IN-01.
- `_assert_manifest_plants_refused` unpacks four values and asserts the fourth `is False`.
- `MANIFEST_LEGS` gained `("control_id_type", (("type(control_id) is not str", "False"),))`.
- New `test_a_liar_eq_control_id_manifest_is_refused` (R72-04).
- The leg test's docstring now names the three clauses.
- `as monkeypatch` count: 0 before and 0 after.

## Disarmed values recorded

These are the values each entry returns when the guard is absent (from `72-04-red1.txt`, before
GREEN):

- `run` with retained = `store_root/retained` returns `SVC_FIXTURE_MANIFEST_UNREADABLE`, because the
  absent set is refused by `retained_set_sha256`.
- `replay` with `store_root/x` on a null binding returns `('REPLAY_CORPUS_MISMATCH',)`, as the
  replay docstring predicted.

## Agent picks (not rulings)

- The guard name `_roots_overlap(store_root, retained_set_directory) -> bool`, False when the
  retained set is None or either value is neither str nor PureWindowsPath: agent pick (not a ruling).
- In `run()` the guard follows the `now` check and precedes the ledger read: agent pick (not a ruling).
- `replay()` answers `(REPLAY_RECORDS_UNREADABLE,)` and reads nothing; no new REPLAY_* code: agent
  pick (not a ruling).
- The IN-01 plant is a fourth manifest plant: agent pick (not a ruling).
- The run helper's three geometries (retained set a child of, equal to, or the parent of the
  store root): agent pick (not a ruling).
- PORC0 266, as 72-01: agent pick (not a ruling).

## RED evidence

- `SCRATCH/72-04-red1.txt` (Task 1, tests before GREEN): `4 failed, 29 passed in 1.91s`. All four
  failures are AssertionErrors:
  - `('C:/s/\u017f', 'C:/s/S/retained')`;
  - the run envelope `SVC_FIXTURE_MANIFEST_UNREADABLE`;
  - `('REPLAY_CORPUS_MISMATCH',)`;
  - `entry._roots_overlap is missing`.

  The ImportError/NameError/AttributeError/ModuleNotFoundError grep printed `0`.
- `SCRATCH/72-04-red2.txt` (Task 2, the leg row present and the helper not yet asserting the
  fourth plant): `1 failed, 50 passed in 12.41s`. The failure is
  `Failed: DID NOT RAISE <class 'AssertionError'>` in
  `test_the_manifest_exact_type_checks_are_load_bearing`. The same grep printed `0`.
- Load-bearing lines. Each leg was armed green, then disarmed AssertionError, then restored green,
  all in memory:
  - `RED overlap_main AssertionError`
  - `RED overlap_run AssertionError`
  - `RED overlap_replay AssertionError`
  - `RED control_id_type AssertionError`, printed beside the existing `RED manifest_type
    AssertionError` and `RED ids_type AssertionError`.

## Summary lines (verbatim)

Task 1:
- `72-04-pkg.txt` (`tests/test_v67_run_package.py`, `-s`): `33 passed in 2.53s`. The RED grep
  printed `3`.
- `72-04-gates.txt` (`tests/test_run_service_entry_gates.py`): `19 passed in 2.74s`
- lint: `ruff check` on both files printed `All checks passed!`. `tests/test_lint_line_length_regression.py`:
  `8 passed in 2.85s`

Task 2:
- `72-04-pin.txt` (`tests/test_run_service_applicability_pin.py`, `-s`): `51 passed in 12.08s`.
  The RED grep printed `3`.
- lint: `ruff check` printed `All checks passed!`. Line-length: `8 passed in 2.66s`

Task 3 (after both commits, one pytest at a time, `-q -rA -p tests.aa4_suite_netblock`):
- v1, all 39 `tests/test_run_service_*.py`: `1494 passed in 434.53s (0:07:14)`.
  `^(FAILED|ERROR) ` count: `0`. This is 72-02's 1493 plus the new pin node.
- v2, `tests/test_ems_v2_output_regen.py`: `52 passed in 218.88s (0:03:38)`. `^(FAILED|ERROR) `
  count: `0`.
- v3, the v6 and v62 packets, the v67 run package, the v67 consumption record and the riskmvp
  fetch: `1 failed, 180 passed in 374.01s (0:06:14)`. The only FAILED line is `FAILED
  tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`,
  the R71-E1 expected red.
- v4, demo1b consumption record, decision-reader purity and line-length: `49 passed in 46.34s`.
  `^(FAILED|ERROR) ` count: `0`.
- Dispatch check: `PLANS 25`, `PROBLEMS 0`. `--self-test`: `SELF-TEST 70/70`.
- Porcelain before this SUMMARY: `266` (= PORC0).

## Collect counts (`--collect-only -q`)

| File | Before (PLAN_BASE) | After (C72-IN01) |
|------|--------------------|------------------|
| tests/test_v67_run_package.py | 30 | 33 |
| tests/test_run_service_applicability_pin.py | 50 | 51 |

## Plan-named outcome changes

None. The plan only adds code and tests. Every earlier `OVERLAP_TABLE` row keeps its answer, and no
existing test changed outcome. The R71-E1 node was red before this plan and is still red.

## Deviations from Plan

1. The normaliser test asserts `len(OVERLAP_TABLE) == 22`, so adding the two planned rows forced
   that number to change to 24. The plan did not name this edit. It is in the same planned file and
   is a direct consequence of the planned rows. No row's answer changed.
2. Process: one tidy-up edit to `tests/test_v67_run_package.py`, before C72-GUARD, was applied with
   a quoted heredoc Python script. The dispatch forbids heredoc scripts. The script asserted each of
   its three replacements occurred exactly once and wrote LF bytes. The file was then re-verified by
   the RED and GREEN runs, ruff and the line-length test. Every later edit used the Edit tool.

No STOP condition occurred. The ruff format check reports three pre-existing format differences in
`tests/test_v67_run_package.py` (lines 49-53, 479, 506). These are out of scope and were not touched.

## Threat register coverage

T-72-29, T-72-30 and T-72-31 are covered by the three named tests in `tests/test_v67_run_package.py`.
T-72-32 is covered by the two R72-07 rows. T-72-33 is covered by
`test_a_liar_eq_control_id_manifest_is_refused` and the `control_id_type` row. T-72-21 is covered by
verify runs v1 and v2, with 0 failed. T-71-08 is accepted, as carried.

## Self-Check: PASSED

- C72-GUARD `b95a6cf233` and C72-IN01 `1355a168af` are present in `git log`.
- The three modified files exist with the contents committed. This SUMMARY is the only new path.
