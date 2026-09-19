---
phase: 23-supported-control-profile-its-approval-gate
plan: 05
status: complete
subsystem: demo1a-profile
tags: [profile, fallback, authority-absent, routing-sweep, PROFILE-04, PROFILE-02, D23-22, D23-19]
requires:
  - src/hayes_verify/demo1a_applicability_resolution.py (RESOLUTION_CODES, RESOLVED_NOT_APPLICABLE, RESOLVED_APPLICABLE; read, byte-unchanged)
  - src/hayes_verify/demo1a_contracts.py (load_schema, CONTRACT_DEFS_SCHEMA_NAME, CONTROL_OUTCOMES)
  - schemas/demo1a_contract_defs.schema.json ($defs.unresolved_fallback_outcome; byte-unchanged)
  - src/hayes_verify/demo1a_profile_approval_gate.py (23-04: profile_branch, load_approved_profile, approved_profile_from_candidate, RULE_BY_M2_OPTION)
  - docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json and the fixture profile (read by tests only)
provides:
  - outcome_when_authority_absent, _fallback_value_allowed, AuthorityReasonUnknownError
  - AUTHORITY_ABSENT_REASONS (14), AUTHORITY_PRESENT_REASONS (2), UNRESOLVED_FALLBACK_OUTCOMES
  - two CAPABILITY_CONTROL_GATES pairs (11 in all)
  - tests/test_demo1a_profile_approval_gate.py items 27-34 (40 collected)
  - tests/test_demo1a_profile_boundaries.py items 35-37 and _ROUTING_ALLOWLIST (10 collected)
affects: [23-06, 23-07, 23-08, 25, 26]
tech-stack:
  added: []
  patterns:
    - "absent authority becomes an outcome in exactly one pure function; every later outcome-assigning demo1a module must import and call it (standing AST sweep)"
    - "reason and outcome vocabularies derived at import from the resolver and the C2 defs schema, never retyped"
key-files:
  created: []
  modified:
    - src/hayes_verify/demo1a_profile_approval_gate.py
    - tests/test_demo1a_profile_approval_gate.py
    - tests/test_demo1a_profile_boundaries.py
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md
decisions:
  - "The fallback validates the control's value for every known reason, authority-present ones included: a malformed control raises even where the fallback would otherwise return None (fail-closed; executor choice, disclosed)."
  - "A control with no when_authority_absent raises ProfileApprovalPreconditionError rather than being defaulted (D23-14 reading; executor choice, tested)."
  - "The routing predicate accepts both `from <gate module> import outcome_when_authority_absent` and a gate-module alias called as `<alias>.outcome_when_authority_absent(...)` (executor choice, disclosed)."
metrics:
  started: 2026-09-19T23:00:00Z
  completed: 2026-09-20T00:35:00Z
  tasks: 2
  files: 4
plan_head_before: 60953cdf3aa3d01cc0b3d94e618a56e1d220deff
commits: 2
actuals:
  tokens: 8023
  tasks: 2
  commits: 2
---

# Phase 23 Plan 05: The authority-absent fallback and the routing sweep Summary

`demo1a_profile_approval_gate.outcome_when_authority_absent(profiled_control, reason)` is now the
one place where absent authority becomes an outcome. It works like this:
- For each of the fourteen `AUTHORITY_ABSENT_REASONS` it returns the control's own
  `when_authority_absent`, unchanged. These reasons are the resolver's `RESOLUTION_CODES` less
  `RESOLVED_NOT_APPLICABLE` and `RESOLVED_APPLICABLE`, derived at import.
- For those two authority-present codes it returns `None`, so a later evaluator decides.
- It raises in three cases: an unknown reason (`AuthorityReasonUnknownError`), a missing value,
  or a value outside `UNRESOLVED_FALLBACK_OUTCOMES` (both `ProfileApprovalPreconditionError`).
  `UNRESOLVED_FALLBACK_OUTCOMES` is read from the C2 defs schema's
  `unresolved_fallback_outcome` enum.

The exhaustive test covers the 66 R3 candidate controls and the six fixture controls against all
fourteen absent reasons. That makes **1008 evaluations: 966 `UNSUPPORTED` and 42
`HUMAN_REVIEW_REQUIRED`**, and none is PASS, FAIL, NOT_APPLICABLE or AUTHORITY_GAP. This matches
the planner's pre-registered figures. The authority-present case uses the real resolver over a
D22-08 throwaway repository. Both resolving codes give `None`, and the same control under
`TARGET_CLASSIFICATION_UNKNOWN` gives its own value, so the function is not constant.

A standing AST sweep in the boundary file checks every `src/hayes_verify/demo1a_*.py` module. Any
module that assigns a per-control outcome must import and call the fallback, unless it is on a
three-module allowlist. That allowlist was measured and is asserted equal to the flagged set.

**No approved profile exists, and none was written.** `test -e` on
`docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` printed `EXIT=1` before Task 1 and at
plan end. Every ruling record and profile in the new tests is SYNTHETIC and lives under
`tmp_path`. Nothing in this plan rules, records or simulates a developer ruling, and it does not
choose which controls are approved or which fallback any control gets. Each value comes from the
control's own committed field.

## Commits

| # | Commit | Files (`git show --name-status --format= HEAD` at the time) |
|---|--------|------|
| Task 1 | `6d18e8c836` feat(23-05): the authority-absent fallback and the approved-profile state tests | M `23-RED-OBSERVATIONS.md`, M `src/hayes_verify/demo1a_profile_approval_gate.py`, M `tests/test_demo1a_profile_approval_gate.py` |
| Task 2 | `93f7eebb02` test(23-05): the fallback-routing sweep over every demo1a module | M `23-RED-OBSERVATIONS.md`, M `tests/test_demo1a_profile_boundaries.py` |

- **Numstat.** Task 1: RED file `52 0`, module `73 0`, gate tests `285 1`. Task 2: RED file
  `32 0`, boundary file `187 1`. The RED file's removed-lines count is 0 both times.
- **Porcelain.** 265 after each commit (and at the start).
- **Commit count.** `git rev-list --count 60953cdf3a..HEAD` read `2` before this SUMMARY's commit.

## Verification, verbatim (runner's own summary lines)

| Run | Pre-registered | Measured |
|-----|----------------|----------|
| Task 1 precondition: collect-only, gate file | `32 tests collected` | `32 tests collected in 0.16s` |
| Task 1 RED (eight items, 23-04's module unchanged) | `5 failed, 35 passed` | `5 failed, 35 passed in 44.14s` |
| Task 1 GREEN | `40 passed` | `40 passed in 46.09s` |
| `p2305_fallback_stub.py`, `-k test_the_fallback_subset_check_is_load_bearing` | `1 failed, 39 deselected` | `1 failed, 39 deselected in 0.16s` |
| `p2305_fallback_neutral.py`, same `-k` | `1 failed, 39 deselected` | `1 failed, 39 deselected in 0.15s` |
| `p2305_state_neutral.py`, `-k test_the_approved_profile_state_check_fires_on_a_planted_profile` | `1 failed, 39 deselected` | `1 failed, 39 deselected in 1.12s` |
| Task 1 DEMO-0 regression (backgrounded) | `1133 passed` | `1133 passed in 1709.29s (0:28:29)` |
| Task 2 precondition: collect-only, boundary file | `7 tests collected` | `7 tests collected in 0.23s` |
| Task 2 boundary file | `10 passed` | `10 passed in 2.82s` |
| `p2305_route_stub.py`, `-k test_the_routing_sweep_fires_on_a_planted_bypass` | `1 failed, 9 deselected` | `1 failed, 9 deselected in 0.25s` |
| `p2305_route_neutral.py`, same `-k` | `1 failed, 9 deselected` | `1 failed, 9 deselected in 0.22s` |
| Plan-end `tests/test_demo1a_*.py` glob (backgrounded, 28 files) | `1083 passed` | `1083 passed in 970.74s (0:16:10)` |
| Line-length gate, after each task | `1 failed, 7 passed` | `1 failed, 7 passed in 11.73s` / `in 1.72s` |

Install lines (all five are quoted in `23-RED-OBSERVATIONS.md` § 23-05 Task 1 and § 23-05 Task 2):
- `[p23-05] installed outcome_when_authority_absent stub (input-ignoring, always UNSUPPORTED)`
- `[p23-05] installed _fallback_value_allowed neutral (accepts every value)`
- `[p23-05] installed _approved_profile_state_problems neutral (reports nothing)`
- `[p23-05] installed _module_sources stub (ignores both arguments, returns the real declared modules' sources)`
- `[p23-05] installed _routes_through_the_fallback neutral (every source routes)`

The five Task 1 RED failures were five `AttributeError`s, one for each of the absent names
`UNRESOLVED_FALLBACK_OUTCOMES`, `outcome_when_authority_absent`, `AuthorityReasonUnknownError`,
`AUTHORITY_ABSENT_REASONS` and `AUTHORITY_PRESENT_REASONS`. Items 32 to 34 passed at RED, as
pre-registered.

The routing allowlist was re-measured by a scratch script before the tests were written. It
flagged `demo1a_contracts.py` (21 hits), `demo1a_applicability_resolution.py` (1 hit, the literal
`NOT_APPLICABLE`) and `demo1a_profile_conditions.py` (1 hit, the literal `UNSUPPORTED`). The other
seven modules, the gate module among them, had 0 hits. That is the planner's three.

## Acceptance checks

- **Override 36.** `git grep -n` for the five banned tokens over
  `src/hayes_verify/demo1a_profile_approval_gate.py` (the only `src/` file touched) printed
  `EXIT=1` before the Task 1 commit. Task 2 touched no `src/` file.
- **Override 27 (`../ems`).** Checked at the start and at plan end, each output redirected to a
  file. Each time HEAD read `62a8955dc28d9458cd1167fad314926e057c31fc`, the porcelain had 116
  lines, and its sha256 was `cc2f26e3afde18dbedd1b73a71d99857e48daf3ac777abdcd24997a6e3accbe7`.
- **Override 28.** `git diff --quiet 23094e6877a3a12e81c5facfd2c1212563a38d11 --` over the three
  C2 files printed `EXIT=0` after Task 1 and at plan end. The C2 blob-pin item stays green in the
  40.
- **Override 31.** Printed `[]` / `EXIT=0` for every written file after each edit.
- **Override 33.** Printed `[]` / `EXIT=0` after each RED append.
- **Lint.** `ruff check` on each edited `.py` file printed `All checks passed!`. The line-length
  gate's `arrived:` named only `src/hayes_verify/demo1a_reconciliation.py`, with `left: []`: the
  carried baseline (override 25).
- **Override 38.** `git diff --quiet 60953cdf3a --` over STATE, ROADMAP, REQUIREMENTS,
  23-CONTEXT, 23-RESEARCH and 23-DISCUSSION-LOG printed `EXIT=0`. No `state.*`, `roadmap.*`,
  `requirements.*`, `phase.complete` or `config-set` helper was called.

## Deviations from Plan

**1. [Rule 3 - Blocking] The 23-04 capability-gate count pin was moved from 9 to 11.**
- **Found during:** Task 1 GREEN.
- **Issue:** 23-04's `test_every_declared_capability_control_names_a_gate_that_exists` asserts
  `len(gate.CAPABILITY_CONTROL_GATES) == 9`. The plan's action appends two pairs, which makes 11,
  so the pre-registered `40 passed` could not hold with the pin unchanged.
- **Fix:** one line, `== 9` became `== 11`. It was edited at GREEN, not at RED, so the RED figure
  (`5 failed, 35 passed`) was measured with the old pin and matched. The rest of that test (every
  pair names a real attribute and a real top-level `def`, and the planted-pair leg) is unchanged
  and covers the two new pairs.
- **Commit:** `6d18e8c836`. This is the `1` in the gate test file's `285 1` numstat.

**2. [Disclosure] Additive imports in both test files.**
- The gate test file imports `json`, `collections.Counter` and, by basename,
  `_SYN_CONTROL_ID`, `_SYN_WHEN`, `_synthetic_control` and `_throwaway_applicability_repository`
  from `tests/test_demo1a_applicability_resolution.py`. The plan names these.
- The boundary file imports `demo1a_contracts` so it can read `CONTROL_OUTCOMES` at test time.
- The boundary file's module docstring said "Two named sweeps". It now says "Three" and gains one
  bullet describing the new sweep. This is the `1` in that file's `187 1` numstat.

**3. [Disclosure] Helpers beyond the plan's named list.**
- Gate test file: `_fallback_controls`, `_control_with` and `_json_bytes`.
- Boundary file: `_outcome_assigning_modules`, the flagged-before-allowlist set that items 36
  and 37 assert on, and `_planted_routing_modules`.
- The planted outcome literal is taken from `CONTROL_OUTCOMES[2]` rather than typed.

**4. [Disclosure] Additional coverage beyond the plan's behaviours.**
- Item 29 also checks that a control with no `when_authority_absent` raises, and that all four
  out-of-subset outcomes raise under both an absent and a present reason.
- Item 28 also runs the resolver's `TARGET_CLASSIFICATION_UNKNOWN` leg, to show the absent branch
  on a real resolver record.
- None of this moved a pre-registered figure.

**5. [Ordering, hard rule 4]** Task 1 was committed before its DEMO-0 regression. During that
regression no pytest ran and no `src/` file was edited. The Task 2 edits were staged as a scratch
script and applied after the regression finished, once the Task 2 precondition collect-only had
run.

## TDD Gate Compliance

- **Task 1:**
  - RED `5 failed, 35 passed`;
  - GREEN `40 passed`;
  - three legs at `1 failed, 39 deselected`.
- **Task 2:** this task is test-only. It characterises the real modules at `10 passed`. Its RED
  evidence is its two legs, each at `1 failed, 9 deselected`.
- All evidence is in `23-RED-OBSERVATIONS.md`, taken from pytest's own summary lines. No TAP was
  synthesized.

## Known Stubs

None. The approved-profile path is intentionally empty. The ruling is plan 23-07's human
checkpoint, and writing the profile belongs to 23-08, on the approved branch only. Items 32 and 33
assert this state now and switch automatically to checking the profile once it exists.

## Threat Flags

No new surface outside the plan's threat model:
- There is no network endpoint, git call, write or schema.
- The module's one new read is `contracts.load_schema` of the C2 defs schema at import. That is
  the loader the plan names, and the Phase 23 boundary sweeps stay green over it (`10 passed`).

| Flag | File | Description |
|------|------|-------------|
| none | — | — |

Each `mitigate` row's named check exists and is green in the `1083 passed` glob:
- **T-23-40:** items 27 (1008 evaluations), 29 and 30. Item 30 was observed under
  `p2305_fallback_stub.py` and `p2305_fallback_neutral.py`.
- **T-23-41:** item 28, where the real resolver reaches both resolving codes and the fallback
  returns `None` for each.
- **T-23-42:** item 31. The reasons equal `RESOLUTION_CODES` less the two resolving codes, the
  subset equals the defs schema enum, and the gate module has no literal of either.
- **T-23-43:** items 35, 36 and 37. Item 36 was observed under `p2305_route_stub.py` and
  `p2305_route_neutral.py`.
- **T-23-44:** items 32, 33 and 34. Item 34 was observed under `p2305_state_neutral.py`. The
  `test -e` check printed `EXIT=1`.
- **T-23-45:** override 27's commands, porcelain 265, name-status exactly per task, and RED
  numstat `0` removed.

## Self-Check: PASSED

- All four modified files exist:
  - `src/hayes_verify/demo1a_profile_approval_gate.py`
  - `tests/test_demo1a_profile_approval_gate.py`
  - `tests/test_demo1a_profile_boundaries.py`
  - `23-RED-OBSERVATIONS.md`
- Both commits, `6d18e8c836` and `93f7eebb02`, are present in `git log`.
