---
phase: 22-ems-classification-applicability-resolution
plan: 02
subsystem: api
tags: [applicability-resolution, ems, refusal-codes, fail-closed, tdd]
status: complete

# Dependency graph
requires:
  - phase: 22-ems-classification-applicability-resolution
    provides: "22-01's tracer resolver (five-member RESOLUTION_CODES, resolve_control_applicability, classify_ems_source_at_pin), its throwaway fixture helpers and the D22-08 synthetic reachability fixture"
  - phase: 21-contracts-the-contracts-review-gate
    provides: "demo1a_git_reader's four-verb reader and CAPABILITY_CONTROL_GATES precedent; demo1a_profile_consumption_gate's ordered refusal-tuple precedent"
provides:
  - "RESOLUTION_CODES closed at thirteen ordered members, first-match-wins, eleven refusals with a terminal APPLICABILITY_UNRESOLVED and two resolving members"
  - "applicability_refusal: the pure precedence walk (D22-04)"
  - "ems_semantics_problems: EMS's own applicability_vocabulary, not_applicable_semantics and classification_vocabulary blocks verified at read time, before any control entry is interpreted"
  - "The default-applicability refusal: an entry declaring any default other than APPLICABILITY_UNRESOLVED refuses"
  - "CAPABILITY_CONTROL_GATES: five declared controls bound to real top-level test defs by ast"
  - "The observed-codes equality gate: an end-to-end sweep observes every declared code firing"
affects: [22-03, 22-04, 23-supported-control-profile]

# Actuals (#2632)
actuals:
  tokens: 18154
  tasks: 3
  commits: 7
  plan_head_before: 459a4813fcbc91eebbf87de3eb542ee73effd666

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Read-time verification of data-declared (not schema-pinned) semantics blocks, each with its own named refusal code"
    - "Load-bearing legs that neutralise one module predicate in memory (monkeypatch, raising=True) and observe the wrong answer, a resolving None, accepted"
    - "Observed-codes equality gate: one shared end-to-end sweep, with scenario ids used only as labels and codes observed from the resolver, compared by set equality to the declared tuple behind a non-empty guard"

key-files:
  created:
    - .planning/phases/22-ems-classification-applicability-resolution/22-02-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_applicability_resolution.py
    - tests/test_demo1a_applicability_resolution.py
    - .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md

key-decisions:
  - "Final 13-member order: SOURCE_REFUSED_AS_AUTHORITY, SOURCE_DOCUMENT_UNREADABLE, APPLICABILITY_VOCABULARY_UNRECOGNISED, NOT_APPLICABLE_SEMANTICS_UNRECOGNISED, CLASSIFICATION_VOCABULARY_UNRECOGNISED, CONTROL_ENTRY_ABSENT, CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED, NOT_APPLICABLE_RULE_ABSENT, NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED, NOT_APPLICABLE_AUTHORITY_ABSENT, TARGET_CLASSIFICATION_UNKNOWN, RESOLVED_NOT_APPLICABLE, RESOLVED_APPLICABLE (the design the previous executor derived, used unchanged)"
  - "ems_semantics_problems is consulted inside applicability_refusal after the document-is-None check and before the entry-is-None check (the design the previous executor derived, used unchanged)"
  - "not_applicable_semantics must carry exactly the three measured keys; an extra key refuses as well as a missing or false one"
  - "classification_vocabulary.fields is deliberately not verified: the resolver reads prerequisite fields only through a recognised rule's `when` mapping and adds no second classification channel (D22-07)"
  - "Boolean flags accept only the bool True itself (type(value) is bool and value is True), citing classify_source row 0"

patterns-established:
  - "A declared refusal code must be observed firing end to end by the sweep, or test_every_declared_resolution_code_is_observed_by_a_named_leg fails"

requirements-completed: []
---

# Phase 22 Plan 02: The Full Resolution-Code Set Summary

**`RESOLUTION_CODES` is now closed at thirteen ordered, first-match-wins members. Before interpreting any control entry, the resolver checks the three semantics blocks EMS's own document declares. It refuses any declared default that is not the unresolved token, and it refuses every rule shape it does not recognise. Every code is observed firing by an end-to-end sweep, and each code has a load-bearing leg.**

## Performance

- **Task 1:** committed 2026-09-18T14:55:35Z (d524bec8f5), by an earlier executor that was then killed by the stream watchdog.
- **Tasks 2-3 (this executor):** resumed at d3b3fc3c7f, with the start time not recorded but before Task 2's DEMO-0 run began at 19:50:07Z; Task 2 committed after its DEMO-0 regression finished at 20:12:51Z; Task 3 committed after the chained glob and DEMO-0 runs finished at 20:46:48Z (2026-09-18).
- **Tasks:** 3 of 3
- **Files modified:** 3 (plus this SUMMARY)

## Accomplishments

- **Task 1 (d524bec8f5, not touched by this executor):** four structural and rule-side codes (unreadable document, entry absent, rule shape unrecognised, authority absent), the pure `applicability_refusal` walk, the never-guess rule recognition and `test_no_classification_field_is_added_to_the_target_contract_schema`.
- **Task 2 (bc2e1a6cf8):** `ems_semantics_problems` plus four private predicates, and the four codes that take the tuple from 9 to 13. Each code has a named leg, parametrised over absent, null, wrong-valued and non-bool stand-ins (row 0), 29 cases in all, plus a monkeypatch-neutralised load-bearing leg. The task also added a row-0 truthiness load-bearing leg, a tuple-order test for `ems_semantics_problems`, and `test_the_real_pinned_document_passes_every_declared_semantics_check`, which asserts `[]` on the real pinned document and that all 80 real defaults are recognised.
- **Task 3 (eeb9b2909a):** `CAPABILITY_CONTROL_GATES` plus its `ast` gate, the four-cause precedence chain, the shared 13-scenario end-to-end sweep feeding the observed-codes equality gate and its load-bearing leg, the 11/2 terminal partition, the D22-08 re-exercise, and three appended RED sections.

## Task Commits

1. **Task 1: structural and rule-side refusal codes**: `d524bec8f5` (feat, earlier executor)
2. **Task 2: EMS-declared-semantics gate and default-applicability refusal**: `bc2e1a6cf8` (feat)
3. **Task 3: capability-control binding, precedence proof, observed-codes gate, RED record**: `eeb9b2909a` (feat)

`commits: 7` is measured (`git rev-list --count 459a4813fc..HEAD` before this SUMMARY's commit). It includes four orchestrator pause/resume commits (`fa492dfeda`, `641896f24e`, `9f6fb4f3e0`, `d3b3fc3c7f`) that fall inside the range and are not 22-02 work. The plan itself has three task commits.

## Files Created/Modified

- `src/hayes_verify/demo1a_applicability_resolution.py`: the thirteen-member tuple and its ordering comment, `EXPECTED_NOT_APPLICABLE_SEMANTICS_FLAGS`, `EXPECTED_CLASSIFICATION_VOCABULARY_FLAGS`, `ems_semantics_problems`, `_is_exactly_true`, the four check predicates, and `CAPABILITY_CONTROL_GATES`.
- `tests/test_demo1a_applicability_resolution.py`: now 74 collected (it was 31 at d524bec8f5).
- `22-RED-OBSERVATIONS.md`: `## 22-02 Task 1`, `## 22-02 Task 2` and `## 22-02 Task 3` appended (155 added, 0 removed).

## Verification Evidence

All summary lines below are pytest's own, read from redirected files, never from a piped exit code.

| Check | Result |
|---|---|
| Task 2 RED, single file | `36 failed, 32 passed in 36.31s` |
| Task 2 GREEN, single file | `68 passed in 37.74s` |
| Task 2 verify 2 (real pin) | printed `13 []`, `EXIT=0` |
| Task 2 acceptance: tuple distinct and 13 | printed `('APPLICABLE', 'NOT_APPLICABLE', 'APPLICABILITY_UNRESOLVED')`, `EXIT=0` |
| `git diff --quiet -- schemas/ demo0_source_classifier.py demo1a_git_reader.py` | `EXIT=0` |
| Banned-token and rule-engine grep (override 7 tokens, `json_logic`, `jsonlogic`, `eval(`, `exec(`, `literal_eval`) on the module | no output (git grep exit 1) |
| DEMO-0 regression after Task 2 (`tests/test_demo0_*.py` + `tests/test_portfolio_enforced_claim_gate.py`, backgrounded) | `1133 passed in 1363.16s (0:22:43)` |
| Task 3 RED leg 1, single file | `1 failed, 73 passed in 45.18s` (AttributeError: no `CAPABILITY_CONTROL_GATES`) |
| Task 3 RED leg 2, equality gate with in-memory unreachable member | `1 failed, 73 deselected in 7.40s` |
| Task 3 GREEN, single file | `74 passed in 40.69s` |
| Task 3 verify 2 (`ast` binding) | printed `[]`, `EXIT=0` |
| **Plan-end glob, `tests/test_demo1a_*.py` (21 files, backgrounded)** | **`741 passed in 552.81s (0:09:12)`** |
| DEMO-0 regression after Task 3 (backgrounded) | `1133 passed in 1231.92s (0:20:31)` |
| ruff on the two edited `.py` files | `All checks passed!` |
| `tests/test_lint_line_length_regression.py` (after Task 2 and after Task 3) | `1 failed, 7 passed`: the carried `demo1a_reconciliation.py` debt only; neither edited file appears in its output |
| RED file bytes | `CR 0 sections 5` |
| Override 20 interpreter sweep | `[]`, `EXIT=0` |
| Porcelain after Task 2 and after Task 3 | 265 lines, identical to the pre-task snapshot (no new `??`) |
| `git -C ../ems status --porcelain` redirected | `EXIT=0`, 116 lines before, after Task 2 and after Task 3 |

**Glob count reconciliation.** Before dispatch the orchestrator measured 698 collected at d3b3fc3c7f. This plan added 43 tests to the file (Task 2 added 37, taking it from 31 to 68; Task 3 added 6, taking it to 74). 698 + 43 = 741, which equals the measured 741 passed, so every collected item passed.

**Pre-existing count discrepancies, recorded rather than resolved.** 22-01-SUMMARY records "685 passed". The orchestrator measured 686 collectible at 459a4813fc, one more. Separately, this test file went from 18 collected items at 459a4813fc (22-01's 14 top-level defs, two of them parametrised, measured from `git show`) to 31 at d524bec8f5, so it grew by 13. The glob delta the orchestrator relayed, 686 to 698, is +12. These two figures differ by one. This executor did not re-measure the 459a4813fc glob, and it does not know which figure is wrong.

## Decisions Made

See the `key-decisions` frontmatter. The two design decisions the previous executor derived, the final order and the `ems_semantics_problems` placement, were used unchanged. The Task 3 sweep is a shared end-to-end helper over throwaway repositories, run once by a module-scoped fixture, not a cross-test recorder, as previously derived.

## Deviations from Plan

1. **[Disclosure] Task 1's RED record has no verbatim failing assertion.** The executor that ran Task 1's RED was killed before writing `22-RED-OBSERVATIONS.md`, and its pytest output was lost. The `## 22-02 Task 1` section records the relayed counts (12 failed / 19 passed, then 31 passed) and states explicitly that they were relayed and not re-observed. It quotes no assertion, because reconstructing one would be fabricated evidence. The section lists which 12 tests failed as an inference, and states why the inference holds: at 459a4813fc the module lacks `applicability_refusal`, `_recognised_rule_when` and `EMS_SOURCE_DOCUMENT_UNREADABLE`, and 18 + 1 = 19. This falls short of override 21's "one failing assertion verbatim" for that one section.
2. **[Disclosure] Task 2's pytest RED is 36 `AttributeError`s.** An `AttributeError` does not show the fall-through the new codes close, so the RED record adds a behavioural probe of the pre-implementation module, run from the scratchpad. All four perturbed documents returned `None` (resolves to `NOT_APPLICABLE`). That output is quoted verbatim.
3. **[Plan check defect] The T-22-22 removed-line check reads 1, not 0.** Task 3's acceptance criterion `grep -c "^-" < "$RED_DIFF"` counts the unified diff's own `--- a/...` header line. The only matching line is that header (line 3 of the diff). `git show --numstat` reports `155 0` for the file, which is zero removed lines. The invariant holds, but the plan's literal command cannot print 0 for any change. 22-03's plan should use `grep -c "^-[^-]"` or `--numstat`.
4. **[Mechanism] Load-bearing legs neutralise by monkeypatch, not by a deep copy.** Task 2's four load-bearing legs use `monkeypatch.setattr(r, "<predicate>", lambda _v: True, raising=True)`, run the real `applicability_refusal`, and observe `None` where the real code refuses. This is in-memory and automatically reverted, and it touches no committed file (T-22-23). `raising=True` makes a renamed predicate fail the leg instead of silently neutralising nothing. Task 1's legs (not touched) use local re-implementations instead.
5. **[Rule 2 - critical addition] Extra Task 2 legs beyond the plan:** `test_the_unperturbed_semantics_fixture_reaches_not_applicable` is the control for every perturbed leg. `test_a_non_bool_flag_is_not_coerced_by_truthiness_is_load_bearing` covers row 0, and `test_the_semantics_problems_are_reported_in_tuple_order` covers tuple order. `test_the_observed_code_gate_fires_on_an_unreachable_declared_code` also checks the undeclared-code direction, with a real member removed.
6. **DEMO-0 regression run twice** (after Task 2 and after Task 3's module edit): override 6 applies after any module edit, so both runs are reported.

**Total deviations:** 2 disclosures of evidence limits, 1 defect in a plan check, 1 difference in mechanism, 1 set of added legs. None changed scope or touched a closed surface.

## Threat Register Coverage

T-22-15: `test_the_real_pinned_document_passes_every_declared_semantics_check`, plus the per-code legs and load-bearing legs. T-22-16: `test_a_control_default_other_than_unresolved_refuses` and `test_every_refusal_member_carries_a_terminal_unresolved_applicability`. T-22-17: Task 1's legs and the empty grep. T-22-18: `test_every_declared_resolution_code_is_observed_by_a_named_leg`, `test_the_observed_code_gate_fires_on_an_unreachable_declared_code` and `test_every_declared_capability_control_names_a_gate_that_exists`. T-22-19: `test_the_refusal_precedence_is_first_match_wins`. T-22-20: Task 1's schema guard; `git diff --quiet -- schemas/` exits 0. T-22-21: `test_the_expanded_tuple_still_reaches_both_resolving_branches`. T-22-22: numstat shows 0 removed lines (see Deviation 3). T-22-23: `../ems` held at 116, porcelain at 265. T-22-24: grep and `git diff` both clean. T-22-25: no ruling was touched, and D22-07 and D22-08 were not re-opened.

## Known Stubs

None.

## Issues Encountered

- One Bash invocation failed with a Git-for-Windows `add_item ... errno 1` fatal error before running anything. An identical retry succeeded.

## User Setup Required

None.

## Next Phase Readiness

22-03 can build on a closed, fully observed 13-code tuple. The observed-codes gate will fail if 22-03 declares a new code that no sweep scenario reaches, so the sweep's scenario table must be extended alongside any new member. The orchestrator still owns all tracking: STATE.md, ROADMAP.md and REQUIREMENTS.md were not edited, and no helpers were run.

## Self-Check: PASSED

- FOUND: src/hayes_verify/demo1a_applicability_resolution.py, tests/test_demo1a_applicability_resolution.py, 22-RED-OBSERVATIONS.md
- FOUND commits: d524bec8f5, bc2e1a6cf8, eeb9b2909a (`git log --oneline 459a4813fc..HEAD`)

## Orchestrator correction (appended 2026-09-18)

The "pre-existing count discrepancies" recorded above are not discrepancies; the error was the orchestrator's. The applicability test file collected 18 items at 459a4813fc and 31 at d524bec8f5 (+13), so the glob at 459a4813fc was 698 - 13 = 685, exactly what 22-01-SUMMARY records. The orchestrator's "686" came from reading Task 1's RED line "12 failed, 19 passed" as though 19 were the file's prior size. Nothing above is edited; this note supersedes it.
