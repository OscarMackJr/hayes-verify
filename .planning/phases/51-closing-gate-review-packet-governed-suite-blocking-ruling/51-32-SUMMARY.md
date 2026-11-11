---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 32
subsystem: demo0-summary-walk
tags: [gap-closure, m19-34, walk-memo, tdd]
requires: [51-31]
provides: [_WALK_MEMO per-process memo of _default_walk under a binding-aware key, _copy_walk, _walk_memo_key]
affects: [51-33, 51-34, 51-29]
key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_summary.py
    - tests/test_demo0_summary.py
    - tests/test_demo0_summary_mutation_kills.py
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RED-OBSERVATIONS.md
requirements-completed: []
duration: about 40 min
completed: 2026-11-11
---

# Phase 51 Plan 32: the milestone walk is memoized per process (R51-106 fix 4) Summary

Tasks 1-2 by a gsd-executor (uncommitted); the precondition build, Task 3 and the commit by the
orchestrator.

- P0 `d95113f8254e618d7014ea215394a378dd3a306b`; N0 268; precondition build at P0 `BUILD 0 207.75`.
- RED: `1 failed in 0.45s` (`assert 6 == 3`: the second walk repeated all three fake git calls); no
  import, attribute, name or collection error.
- GREEN (12 new ids with 51-31's 7): `19 passed in 1.32s`; Task 2 verify alone `12 passed in 0.51s`;
  51-31's seven pins `7 passed in 26.08s`; ledger/restore harness pins `2 passed in 0.35s`; line
  length `8 passed in 2.61s`; ruff `All checks passed!`.
- Code (section E.1): `_WALK_MEMO: dict[tuple, dict]`; `_copy_walk` (`dict(walk)`, read at call time
  for the stored and the served copy); `_walk_memo_key` = resolved root, head, baseline and six
  callables read at call time (`walk_milestone_commits`, `_read_commit_parents`, `_is_ancestor_of`,
  `_run_walk_git`, `stream_git_object_provider._run_git`, `stream_git_object_provider.subprocess.run`);
  `_default_walk` runs its root check first on every call, serves a copy on a hit, else walks, stores
  a copy and returns a copy; a refused walk is never stored. No new import; no functools, lru_cache,
  getattr, globals or vars in src. Two src lines removed (the docstring's closing line, re-added
  with one more sentence; `return walk_milestone_commits(` became `walk = walk_milestone_commits(`).
- Provider untouched: sha256 `d4645052c96529f13f664aca3019f4c66dcee74f1c58a567d9f3daf972cf706f`.
- Task 3 at P0 (one HEAD): `--double` `BUILD 1 0 223.34` (miss) and `BUILD 2 0 2.67` (hit);
  `--compare` before/after-1/after-2: `BUILD EQUAL True`,
  `COMMITTED SUMMARY e25c85e54d570d48d0c4ed705643b1c3eb866471340845e6be2b2bc9feaee2a3 True`, exit 0.
- Determinism file: `2 failed, 12 passed in 362.75s (0:06:02)`; failed exactly the two S13 ids, calls
  `180.05s` (`...volatile_allowlist`) and `180.03s` (`...sibling_difference_between_builds_is_detected`),
  so they still time out and the V61 union stays intact.
- Real walk: `1 passed in 208.43s (0:03:28)`.
- Commit `7c1e1e08e35ce30b4346c26c529c4b3caa1b7b8e`: the three code files and the ledger (`M`);
  porcelain 268; `git diff --quiet HEAD -- generated/demo/demo_0_summary.json src/hayes_verify/stream_git_object_provider.py` exit 0.
  Plan verify after the commit: `2 passed in 0.34s`.
- Tests: 10 added to `tests/test_demo0_summary.py` (51 -> 61), 2 to the mutation-kill file (8 -> 10);
  none removed or changed.
- Extra in-memory probe by the executor (scratchpad only): dropping each of the six key callables in
  turn fails `test_a_rebound_walk_reader_is_never_served_a_memoized_walk` at its own case, so all six
  are needed; the key was restored.

## Residuals and notes

- T-51-152 and T-51-153 stand as written (unkeyed bindings justified; the first walk in a process is
  fully exposed).
- `_copy_walk` is a shallow copy (`dict(walk)`), as planned. Carried to the 51-29 review: whether any
  walk value is a mutable container a caller could change and leak through the memo.

## Deviations

1. `ruff format --check` was not adopted (the files were not format-clean at P0); one new line joined.
2. Test helpers added with the tests (`_WALK_HISTORY_PARENTS`, `_WALK_ABC`, `_walk_history_rule`,
   `_root_is_confirmed`, `_install_walk_history`, `_memo_walk`, `_CallRecord`, `_history_subprocess_run`,
   `_arguments_only_key`).
3. `test_walk_target_rule_is_load_bearing` blinds `_WALK_PATH_SYMBOLS` with
   `monkeypatch.setitem(globals(), ...)` in the test file (precedent
   `tests/test_demo1a_certification_gate_record.py:4396`); no `globals` use in src.
4. One drafted assertion was removed before the first run (it was false for the `_is_ancestor_of` case).
5. No-store-on-refusal has a guard test and no load-bearing leg, as T-51-170 states.

Ruling citations: R51-106 by its own id; never R51-99 for R51-100..R51-104.

## Next

51-33 (harness-wide killer-leg retry, R51-106 fix 3, R51-107, R51-108), by explicit id.
