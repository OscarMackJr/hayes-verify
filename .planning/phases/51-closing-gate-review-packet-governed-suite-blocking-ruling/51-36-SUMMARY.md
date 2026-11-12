---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 36
subsystem: demo0-summary-walk
tags: [gap-closure, cr5129, walk-memo, tdd]
requires: [51-28]
provides: [_walk_memo_key widened to every walk-path binding plus a _git_env snapshot, tuple-normalizing _copy_walk, refusal-prefix _is_environmental_timeout]
affects: [51-37, 51-38, 51-39, 51-30]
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

# Phase 51 Plan 36: CR5129-W1, I1, I2 -- memo key reach, tuple copy, timeout prefix Summary

Tasks 1-2 by a gsd-executor (uncommitted); Task 3 and the commits by the orchestrator. Routes:
R51-122 `Widen key + 2 tests`, R51-124 `Tuple-normalize + 2 tests`, R51-125 `Prefix match + 1 test`.

- P0 `ca8f0dc202b2b01758c0a1576b1369d49eb13ebb`; N0 268; no venv python at dispatch.
- RED: `5 failed in 0.59s`, each at its own assertion (`_require_walk_sha rebound was served the
  memoized walk` / `assert 3 > 3`; the reach leg's armed half `assert 3 > 3`; lists `!=` tuples; the
  tuple-copy leg's armed half `['aaa..', 'leaked'] == ('aaa..',)`; `assert True is False`). No import,
  attribute, name, type or collection error.
- GREEN: `-k` subset `34 passed, 88 deselected in 214.61s`; Task 2 verify `8 passed in 0.40s`; 51-31's
  seven pins `7 passed in 25.12s`; shard-tool node `1 passed in 0.24s`; line length `8 passed in 2.46s`;
  ruff `All checks passed!`; key command `KEY [] 18 True True`.
- Code: `_walk_memo_key` keeps its nine entries and appends `_require_walk_sha`, `_WALK_COMMIT_SHA_RE`,
  `WALK_GIT_TIMEOUT_ATTEMPTS`, `_WALK_GIT_TIMEOUT_ERRORS`, the provider's `ALLOWED_GIT_VERBS`,
  `GIT_CONFIG_OVERRIDES`, `GIT_SUBPROCESS_TIMEOUT_SECONDS`, `_git_env` and
  `tuple(sorted(stream_git_object_provider._git_env().items()))` (18 entries); its docstring states
  what it holds and what it does not. `_copy_walk` returns `{k: tuple(v) for k, v in walk.items()}`.
  `_is_environmental_timeout` keys on `walk_milestone_commits: WALK_GIT_TIMEOUT:` (containment).
  src numstat `25 5`, hunks inside `_copy_walk` and `_walk_memo_key` only; tests numstat `139 0` and
  `27 2` (only `_is_environmental_timeout` changed there).
- Tests added: exactly 5 -- `test_a_rebound_walk_path_constant_or_git_env_is_never_served_a_memoized_walk`,
  `test_walk_memo_key_reach_is_load_bearing`, `test_a_list_returning_walk_is_never_shared_through_the_memo`,
  `test_walk_memo_tuple_copy_is_load_bearing`,
  `test_an_assertion_quoting_the_walk_timeout_token_is_not_environmental`. Collected 65 and 57 (122).
- Task 3:
  - mutation-kill file alone `57 passed in 346.66s (0:05:46)`, 36 mutant ids PASSED, M19-34 `call` 3.93 s;
  - determinism file `2 failed, 12 passed in 364.29s`, FAILED exactly the two S13 ids at 180.02 s;
  - `tests/test_demo0_summary.py` alone `2 failed, 63 passed in 326.41s`, FAILED exactly the two
    DEMO0_PROVENANCE_IDS.
- Unchanged: `stream_git_object_provider.py`, `generated/demo/demo_0_summary.json`,
  `tests/v61_closing_gate.py`, `tests/v61_closing_packet.py`, `tests/suite_estimates.json`, `.gitignore`.
- Commit `17a7508251739145ff2879e87e7000afa64ec1e1` (the three code files and the ledger, explicit
  paths); porcelain 272 before, 268 after.
- Accepted residue: T-51-334 (an unhashable rebinding raises, never serves stale), T-51-335 (the key
  holds non-credential allowlisted env values in process memory only), T-51-336 (narrows T-51-152:
  `repository_root_confirmed`, `Demo0SummaryRefusedError`, `ALLOWED_GIT_ENV_NAMES`, `refs/replace` and
  grafts stay outside the key, each for its stated reason).

## Deviations

None. No stop, no Q8 item.

## Next

51-37 by explicit id (R51-128, R51-129); `--gaps-only` is not used before 51-38 Task 2 and the
orchestrator's `51-29-SUMMARY.md` are committed.
