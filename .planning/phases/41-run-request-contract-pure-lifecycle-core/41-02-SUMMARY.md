---
phase: 41-run-request-contract-pure-lifecycle-core
plan: 02
subsystem: run-service lifecycle core
tags: [lifecycle, LIFE-01, SVC-05, D41-09, D41-10, D41-11, D41-12, D41-13, P41-01, shard-6]
requires: [41-01]
provides:
  - "src/hayes_verify/run_service_lifecycle.py: nine states, hand-written 12-pair LEGAL_TRANSITIONS, is_legal, derive_state"
  - "tests/test_run_service_gates.py: lifecycle purity gate, run_service_* network gate, discovery/outcome token sweep, planted controls"
  - "tests/test_run_service_lifecycle.py: LIFE-01 totality over 81 pairs, consumption split, fold"
affects: [tests/test_demo1a_profile_boundaries.py, tests/suite_shards.json, tests/suite_estimates.json]
tech-stack:
  added: []
  patterns:
    - "pure total transition table keyed (from_state, to_state); state is a fold over entered states"
    - "helpers imported from test_aa4_launcher_purity and test_demo2_layer_confinement, never copied"
key-files:
  created:
    - src/hayes_verify/run_service_lifecycle.py
    - tests/test_run_service_gates.py
    - tests/test_run_service_lifecycle.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "derive_state refuses with None; a non-tuple input raises TypeError; a non-str step is not legal (checked before set membership, so an unhashable step cannot raise)"
  - "the test's classify_pair rule spells the nine ruled states as its own literal, independent of the module"
requirements: [LIFE-01, SVC-05]
metrics:
  completed: 2026-10-18
  tasks: 2
  files: 6
requirements-completed: [LIFE-01]
---

# Phase 41 Plan 02: Pure lifecycle core with purity and network gates Summary

A pure, hand-written run lifecycle (`run_service_lifecycle.py`: nine `Final[str]` states, a
twelve-pair `frozenset` set literal split at consumption, `is_legal`, and `derive_state` folding a
tuple of entered states from RECEIVED), with purity, network and token gates over every
`run_service_*` module, LIFE-01 totality tests over all 81 ordered pairs, and the tripwire moved
from 52 to 53.

## Baseline

- N0 (`git status --porcelain | wc -l`, first step): **268**
- After commit A: 268. After commit B: 268. After run (b): 268.
- Rule-9 after each commit: `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?`
  printed `EXIT=0`; the conftest/`__init__` count printed `0`.

## Commits

- `1309144b78` feat(41-02): pure run-service lifecycle table and fold with purity and network gates; tripwire 52->53 (D41-13, P41-01)
  - name-status: `A src/hayes_verify/run_service_lifecycle.py`, `M tests/suite_estimates.json`,
    `M tests/suite_shards.json`, `M tests/test_demo1a_profile_boundaries.py`, `A tests/test_run_service_gates.py`
  - numstat: `81 0` lifecycle module, `5 0` estimates, `1 0` shards, `9 2` tripwire file, `157 0` gates file
  - tripwire removed lines (`grep -c "^-[^-]"`): `2` (the Phase 37 closing line and `assert len(outside) == 52`)
  - `grep -c "assert len(outside - new_since_phase_23) == 35"` printed `1`; `grep -c "assert len(outside) == 53"` printed `1`
- `451e560b67` test(41-02): LIFE-01 totality, consumption split and fold tests on shard-6 with its estimate
  - name-status: `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_lifecycle.py`
  - numstat: `5 0` estimates, `1 0` shards, `238 0` lifecycle tests
- `git ls-files --eol`: `i/lf w/lf` for all three new files.

## Acceptance checks

- The venv one-liner `import hayes_verify.run_service_lifecycle as m; print(...)` printed
  `9 12 RECEIVED BLOCKED None`; the module resolved to
  `C:\temp\standars\hayes-verify\src\hayes_verify\run_service_lifecycle.py`.
- I/O-import grep on the module printed `0`.
- `ruff check` on `run_service_lifecycle.py`, `test_run_service_gates.py`,
  `test_demo1a_profile_boundaries.py` and `test_run_service_lifecycle.py`: `All checks passed!`.
  No line is over 100 columns, and no file contains a CR.
- `grep -c "^def test_" tests/test_run_service_lifecycle.py` printed `6`.
- The shard-6 check printed `3 True`.

## Test runs (summary lines verbatim)

| Run | Scope | Summary line |
|-----|-------|--------------|
| Single-file, estimate | `tests/test_run_service_gates.py` | `14 passed in 1.56s` |
| Task 1 verify, before commit A | gates, pins, profile boundaries, shard partition, six-tools | `79 passed in 42.12s` |
| Task 1 verify, after commit A | same | `79 passed in 23.46s` |
| Single-file, estimate | `tests/test_run_service_lifecycle.py` | `6 passed in 0.23s` |
| Before commit B | lifecycle, gates, pins, profile boundaries, partition, six-tools | `85 passed in 21.55s` |
| Post-commit (a) | pins, gates, lifecycle, profile boundaries, partition, six-tools, manifest untracked pin, line-length gate | `94 passed in 32.51s` |
| Post-commit (b) | every `tests/test_demo0_*.py` (31 files), demo3 seam isolation, demo3 debt seam/schema, demo2 layer confinement, consumption-record sweep node, `-rA` | `4 failed, 1152 passed in 4692.57s (1:18:12)` |

Estimate entries added: `{"path": "tests/test_run_service_gates.py", "seconds": 1.56, "summary_line": "14 passed in 1.56s"}`
and `{"path": "tests/test_run_service_lifecycle.py", "seconds": 0.23, "summary_line": "6 passed in 0.23s"}`.

### Run (b) failed ids and membership check

The scratch check script (written with the Write tool, run with the venv interpreter) imported
`EXPECTED_FAILED_IDS` from `scripts/suite_shard_tools.py` (13 ids):

```
errors: []
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected IN_EXPECTED
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value IN_EXPECTED
FAILED tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected IN_EXPECTED
FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist IN_EXPECTED
all failed expected: True
```

Failure messages:
- Both `test_demo0_summary` ids: `AssertionError: assert ['ems_branch'...IES_MODIFIED'] == []`
  (`Left contains 2 more items, first extra item: 'ems_branch'`). This is the live-EMS-HEAD
  provenance drift.
- Both `test_demo0_terminal_determinism` ids: `subprocess.TimeoutExpired: ... -m hayes_verify.demo0_summary ...
  timed out after 180 seconds`.

No failure is outside `EXPECTED_FAILED_IDS`, and nothing was "fixed".

## Planted-control (RED) evidence

All legs ran in memory. Scratchpad scripts imported the test modules, rebound helpers or module
attributes on the module objects, called the test functions, and then restored them. No tracked file
was edited. The sha256 of each test file, and of the src module, was the same before and after.

Gates file (`tests/test_run_service_gates.py`):

```
LEG assert_pure -> no-op: RED (Failed) at line 94: with pytest.raises(AssertionError, match="disallowed imports"):
LEG LIFECYCLE_MODULE -> plant importing os: RED at line 86: assert_pure(LIFECYCLE_MODULE, "hayes_verify.run_service_lifecycle")
LEG service_modules + planted socket module: RED at line 107: assert network_reach_problems(swept) == []
LEG network_reach_problems -> [] (direct_http): RED at line 138: assert any(expected in problem for problem in problems), (name, problems)
LEG network_reach_problems -> [] (direct_socket): RED at line 138: (same assertion)
LEG network_reach_problems -> [] (direct_ssl): RED at line 138: (same assertion)
LEG network_reach_problems -> [] (direct_subprocess): RED at line 138: (same assertion)
LEG network_reach_problems -> [] (direct_urllib): RED at line 138: (same assertion)
LEG network_reach_problems -> [] (aliased): RED at line 138: (same assertion)
LEG network_reach_problems -> [] (local): RED at line 138: (same assertion)
LEG network_reach_problems -> [] (transitive): RED at line 138: (same assertion)
LEG network_reach_problems -> [] (dynamic): RED at line 138: (same assertion)
LEG discovery_token_hits -> []: RED at line 148: assert discovery_token_hits([token_plant]) == [f"token_plant.py: {DISCOVERY_TOKENS[0]}"]
LEG outcome_token_hits -> []: RED at line 153: assert hits == [
LEG service_modules + planted outcome-constant module: RED at line 145: assert outcome_token_hits(paths) == []
LEG assert_pure copied locally: RED at line 80: assert assert_pure.__module__ == "test_aa4_launcher_purity"
restored: GREEN; sha256 unchanged: True
```

Lifecycle file (`tests/test_run_service_lifecycle.py`). Each table leg rebinds `LEGAL_TRANSITIONS`
in both the module and the test namespace:

```
LEG table accepts CONSUMED->BLOCKED / test_the_legal_set_is_the_twelve_ruled_pairs: RED at line 158: assert LEGAL_TRANSITIONS == ruled
LEG table accepts CONSUMED->BLOCKED / test_every_ordered_state_pair_is_classified: RED at line 189: assert totality_problems(STATES, LEGAL_TRANSITIONS) == CLEAN
LEG table accepts CONSUMED->BLOCKED / test_blocked_is_refused_after_consumption_and_failed_before_it: RED at line 213: assert {s for s in STATES if is_legal(s, BLOCKED)} == {RECEIVED, VALIDATED, AUTHORIZED}
LEG table accepts VALIDATED->FAILED / (legal set): RED at line 158; (totality): RED at line 189; (split): RED at line 214: assert {s for s in STATES if is_legal(s, FAILED)} == {CONSUMED, ACQUIRING, EVALUATING}
LEG table accepts SEALED->FAILED / (legal set): RED at line 158; (totality): RED at line 189; (split): RED at line 214
LEG table accepts ACQUIRING->ACQUIRING / (legal set): RED at line 158; (totality): RED at line 189; (split): RED at line 217: assert not [s for s in STATES if is_legal(s, s)]
LEG table refuses EVALUATING->SEALED / (legal set): RED at line 158; (totality): RED at line 189; (split): STILL GREEN
LEG totality_problems -> clean: RED at line 200: assert len(unclassified["unclassified"]) == 19
LEG classify_pair accepts unknown states: RED at line 200: assert len(unclassified["unclassified"]) == 19
LEG derive_state skips legality: RED at line 227: assert derive_state(entered[:position] + (RECEIVED,) + entered[position:]) is None
LEG derive_state accepts a list: RED (Failed) at line 236: with pytest.raises(TypeError):
LEG module grows current_status: RED at line 238: assert not [name for name in vars(lifecycle) if "status" in name.lower()]
LEG SEALED renamed COMPLETED: RED at line 121: assert STATES == RULED_STATES
restored: GREEN; sha256 unchanged: True
```

The one STILL GREEN leg is expected. Dropping `(EVALUATING, SEALED)` is outside the scope of
`test_blocked_is_refused_after_consumption_and_failed_before_it`, and the same disarm turns the
legal-set and totality tests RED.

The tests also carry their own planted controls, and they pass because each control fires:
- The purity gate raises on a `tmp_path` module importing `os`, on the real
  `stream_portfolio_reader.py`, and on a module calling `open(...)`.
- The network sweep reports each of the five `D35_15_FORBIDDEN` direct imports, the aliased `http`
  import, a function-local `socket` import, a transitive reach through
  `hayes_verify.demo1a_git_reader`, and an `__import__` site.
- The token sweep reports a planted discovery-token file and a planted module holding an outcome
  constant, an outcome-set name and an outcome-set attribute.
- `totality_problems` reports 19 `unclassified` pairs for a planted tenth state,
  `accepted_illegal == [(CONSUMED, BLOCKED)]`, and `refused_legal == [(EVALUATING, SEALED)]`.

## Threat register coverage

- T-41-07, T-41-27 and T-41-08: the named tests in `tests/test_run_service_lifecycle.py`.
- T-41-19, T-41-10 and T-41-13: the named tests in `tests/test_run_service_gates.py`, plus run (b).
- T-41-20: the audit above (numstat `9 2`, 2 removed lines, the `== 35` line present once) and the
  passing tripwire test.
- T-41-09: `tests/test_run_service_pins.py`, in every verify run.
- T-41-14: the `git show --name-status` audits.
- T-41-16: the partition test and the manifest untracked pin in run (a).
- T-41-SC: `EXIT=0`.

## Deviations from Plan

1. **[Rule 2 - Robustness] derive_state type-checks each step.** `type(step) is not str` is checked
   before set membership, so an unhashable step (e.g. a list) returns None instead of raising
   `TypeError` from the frozenset lookup. The plan says non-strings are "simply not legal". The
   test covers this with `derive_state((VALIDATED, ["AUTHORIZED"])) is None`. Commit `1309144b78`.
2. For the transitive plant, `test_the_network_sweep_fires_on_planted_violations` also asserts that
   the plant's own top-level imports are exactly `{"hayes_verify"}`, copying the shape of
   `test_demo2_layer_confinement.py:116-135`. A direct hit therefore cannot pass the transitive
   case. The gates file holds exactly the six behaviour-block test names.
3. **SUMMARY commit.** The plan's output section and dispatch-template rule 1 say the orchestrator
   commits SUMMARY.md. The dispatch prompt told the executor to commit it, so it is committed by
   explicit path, as in 41-01.
4. **One guard-hook denial.** It hit a scratchpad `sed` edit whose replacement text put the bare
   test-runner word in a comment (rule 5's naming rule). Nothing ran. The comment in the scratchpad
   script was reworded with the Edit tool. No repository file or test command was involved.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: src/hayes_verify/run_service_lifecycle.py, tests/test_run_service_gates.py, tests/test_run_service_lifecycle.py
- FOUND: commits 1309144b78, 451e560b67
- STATE.md, ROADMAP.md and REQUIREMENTS.md are untouched; no state/roadmap/requirements/phase helper was called.
