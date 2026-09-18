---
phase: 22-ems-classification-applicability-resolution
plan: 01
subsystem: api
tags: [applicability-resolution, ems, git-reader, jsonschema, tdd]

# Dependency graph
requires:
  - phase: 21-contracts-the-contracts-review-gate
    provides: "demo1a_git_reader (four-verb read-only reader), demo1a_contracts.definition_errors, the applicability_rule_citation $defs entry, demo1a_profile_consumption_gate's refusal-code/precondition-error shape as structural precedent, the developer-confirmed EMS pin at 21-DECISION-RECORD.md D1"
  - phase: 15-authenticity-eligibility
    provides: "demo0_source_classifier.classify_source / eligibility_authority_admission (AUTH-02), reused unmodified"
provides:
  - "demo1a_applicability_resolution.resolve_control_applicability: one EMS control resolved end to end from the pinned commit's committed objects, citing the commit/path/blob it was derived from"
  - "The D22-01 pinned-commit fact adapter (classify_ems_source_at_pin), proven to delegate classification to AUTH-02's classifier rather than re-deriving it"
  - "The Hayes-declared synthetic reachability fixture proving APPLICABLE/NOT_APPLICABLE are genuinely reachable (D22-08), never claimed as EMS's own"
  - "D22-02's pin-equality control against the developer-confirmed ruling record"
affects: [22-02, 22-03, 22-04, 23-supported-control-profile]

# Actuals (#2632)
actuals:
  tokens: 11234
  tasks: 2
  commits: 2
  plan_head_before: 317a7d18450a231dcb7df1a580bdcc1d4e2fcd19

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "D22-01 pinned-commit fact adapter: map committed-tree membership onto an existing classifier's six booleans rather than reimplementing classification"
    - "Closed, ordered, first-match-wins resolution-code tuple with a raise/return split (ApplicabilityPreconditionError vs. a returned code), modelled on demo1a_profile_consumption_gate"
    - "AST import-closure gate with an explicit injected-import load-bearing leg, proving the checker actually fires"

key-files:
  created:
    - src/hayes_verify/demo1a_applicability_resolution.py
    - tests/test_demo1a_applicability_resolution.py
    - .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md
  modified:
    - tests/test_demo1a_phase_governance.py

key-decisions:
  - "A control entry absent from the admitted EMS document, or JSON that fails to decode/parse, is treated the same as a null not_applicable_rule (EMS_NOT_APPLICABLE_RULE_ABSENT, citing the admitted source since it was read) -- consistent with 22-RESEARCH.md's own architecture diagram, not explicitly required by Task 1's named tests, and never exercised against real data since EMS-CTRL-001 always resolves"
  - "The five resolution codes' precedence order falls out naturally from the order source-admission, rule-presence and classification evaluation are checked -- no separate precedence table was needed beyond the code itself"

patterns-established:
  - "Every refusal member of RESOLUTION_CODES returns this module's own APPLICABILITY_UNRESOLVED constant, never a value read from the EMS document, so a document declaring a different default can never read as an answer"

requirements-completed: [APPLIC-01, APPLIC-02, APPLIC-03]

coverage:
  - id: D1
    description: "One call resolves one real EMS control (EMS-CTRL-001) from the developer-confirmed pinned commit's committed objects, returning APPLICABILITY_UNRESOLVED with code EMS_NOT_APPLICABLE_RULE_ABSENT, EMS's own verbatim unresolved_reason, and exactly one citation naming the commit/path/blob"
    requirement: "APPLIC-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_the_real_pinned_commit_resolves_every_leg_unresolved_for_the_first_control"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_the_citation_validates_against_the_shipped_applicability_rule_citation_definition"
        status: pass
    human_judgment: false
  - id: D2
    description: "D22-08's synthetic reachability fixture proves the resolver's NOT_APPLICABLE and APPLICABLE branches are genuinely reachable, against a Hayes-declared hypothetical rule shape built in a throwaway repository -- never claimed as EMS's own"
    requirement: "APPLIC-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_a_synthetic_rule_reaches_not_applicable"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_a_synthetic_rule_reaches_applicable"
        status: pass
    human_judgment: false
  - id: D3
    description: "An unknown or absent target-classification fact never reaches NOT_APPLICABLE or an applicable-shaped token; it produces TARGET_CLASSIFICATION_UNKNOWN with a terminal APPLICABILITY_UNRESOLVED"
    requirement: "APPLIC-02"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_an_unknown_or_absent_classification_fact_never_reaches_not_applicable[explicit_unknown]"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_an_unknown_or_absent_classification_fact_never_reaches_not_applicable[absent_field]"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_a_source_absent_from_the_pinned_tree_is_refused_with_no_citation"
        status: pass
    human_judgment: false
  - id: D4
    description: "classify_source and eligibility_authority_admission are called unmodified -- the module holds no classifier-token/reason-code/admission-code string literal, and monkeypatching classify_source changes the resolver's answer (ROADMAP criterion 1)"
    requirement: "APPLIC-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_the_resolver_delegates_classification_rather_than_re_deriving_it"
        status: pass
      - kind: other
        ref: "AST literal-ban command over demo1a_applicability_resolution.py against demo0_source_classifier's four classification tokens, eight reason codes and five admission codes -- prints [] EXIT=0"
        status: pass
    human_judgment: false
  - id: D5
    description: "The EMS pin the resolver reads is asserted equal to the pin the developer confirmed at 21-DECISION-RECORD.md D1, read from that record's own committed text; the module's import closure names no demo0_git_reader symbol, and the comparison/checker load-bearing legs are proven to fire on a perturbed pin and an injected import"
    requirement: "APPLIC-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_the_confirmed_pin_equals_the_developer_ruling_record"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_the_confirmed_pin_is_not_inherited_from_the_phase_fifteen_constant"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_the_pin_equality_check_is_load_bearing"
        status: pass
    human_judgment: false
  - id: D6
    description: "The module reaches git only through demo1a_git_reader's four-verb allowlist (no subprocess, no second git-surface import), proven by an AST checker with an injected-import load-bearing leg; a caller-supplied malformed commit or unconfirmed repository root raises ApplicabilityPreconditionError rather than returning a code; the Phase 20 module-count pin moves to eight; the D22-08 vacuity RED and the two Task 2 in-memory RED legs are recorded"
    requirement: "APPLIC-01"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_the_module_reaches_git_only_through_the_four_verb_reader"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_the_import_closure_check_fires_on_an_injected_import"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_a_malformed_commit_or_unconfirmed_root_raises_rather_than_refusing"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_phase_governance.py#test_every_shipped_demo1a_module_is_reached_by_the_scanner"
        status: pass
      - kind: other
        ref: ".planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md sections '22-01 Task 1' and '22-01 Task 2'"
        status: pass
    human_judgment: false
  - id: D7
    description: "The confirmed pin validates against the shipped $defs.commit_sha the supported-control profile's own ems_pin.ems_commit field is $ref'd to; APPLIC-03's citation shape validates against $defs.applicability_rule_citation with zero errors and no role field"
    requirement: "APPLIC-03"
    verification:
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_a_profile_shaped_ems_pin_carrying_the_confirmed_commit_validates"
        status: pass
      - kind: unit
        ref: "tests/test_demo1a_applicability_resolution.py#test_the_citation_validates_against_the_shipped_applicability_rule_citation_definition"
        status: pass
    human_judgment: false

# Metrics
duration: 55min
completed: 2026-09-18
status: complete
---

# Phase 22 Plan 01: EMS Applicability Resolver Tracer Summary

**One EMS control resolved end to end from the developer-confirmed pinned commit's committed objects through AUTH-02's unmodified classifier, proven non-vacuous by a synthetic reachability fixture reaching both APPLICABLE and NOT_APPLICABLE.**

## Performance

- **Duration:** ~55 min (dominated by the ~29-min DEMO-0 regression and the ~10-min full `test_demo1a_*.py` glob, both required by override 6)
- **Started:** 2026-09-18T12:05:00Z (approx.)
- **Completed:** 2026-09-18T12:54:41Z
- **Tasks:** 2/2
- **Files modified:** 4 (2 created source/test, 1 planning record created, 1 existing test file edited)

## Accomplishments

- `src/hayes_verify/demo1a_applicability_resolution.py`: the D22-01 pinned-commit fact adapter (`classify_ems_source_at_pin`) and `resolve_control_applicability`, delegating classification unmodified to `demo0_source_classifier` and reaching git only through `demo1a_git_reader`'s existing four-verb allowlist
- Against the real pinned EMS commit (`62a8955dc28d9458cd1167fad314926e057c31fc`), `EMS-CTRL-001` resolves `APPLICABILITY_UNRESOLVED` / `EMS_NOT_APPLICABLE_RULE_ABSENT` with exactly one citation and EMS's own verbatim `unresolved_reason` -- the honest result D22-07 rules the milestone proceeds on, measured live and matching the plan's pre-registered figures exactly
- D22-08's synthetic reachability fixture (`RECOGNISED_NOT_APPLICABLE_RULE_KIND = "HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1"`, built in a throwaway repository) proves the resolver genuinely reaches both `NOT_APPLICABLE` and `APPLICABLE`, and the unknown/absent classification-fact leg proves it can never reach `NOT_APPLICABLE` on an unresolved fact
- D22-02's pin-equality control reads the developer-confirmed pin from `21-DECISION-RECORD.md` D1's own committed text and asserts equality, with a load-bearing perturbation leg and an import-closure negative proving no `demo0_git_reader` dependency
- The RED-first vacuity evidence D22-08 requires is recorded: against an input-ignoring stub, 10 of 12 tests failed (the two synthetic legs and the delegation proof) while the two real-data legs passed -- proof that these tests do distinguish a correct resolver from a vacuous one

## Task Commits

Each task was committed atomically:

1. **Task 1: Tracer -- one control resolved end to end, synthetic reachability fixture** - `ba4935663f` (feat)
2. **Task 2: D22-02 pin assertion, import-closure gate, module pin, RED record** - `6e28215ceb` (test)

_Note: Task 1 is TDD (`tdd="true"`): the RED run was captured against a hand-built input-ignoring stub, never committed, before the real implementation was written and committed._

## Files Created/Modified

- `src/hayes_verify/demo1a_applicability_resolution.py` - the resolver module (this plan's one new library module)
- `tests/test_demo1a_applicability_resolution.py` - 18 tests: the APPLIC-01/02/03 tracer legs, the D22-08 synthetic reachability legs, the delegation proof, and Task 2's pin-equality/import-closure controls
- `.planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md` - created; the append-only RED record, sections `22-01 Task 1` and `22-01 Task 2`
- `tests/test_demo1a_phase_governance.py` - the sanctioned module-pin edit only, inside `test_every_shipped_demo1a_module_is_reached_by_the_scanner`: count moved 7 → 8, `demo1a_applicability_resolution.py` added to `expected_modules`

## Decisions Made

- A control entry absent from the admitted EMS document, or an admitted source whose bytes fail to decode/parse as JSON, is treated the same as a `null` `not_applicable_rule` (`EMS_NOT_APPLICABLE_RULE_ABSENT`, still citing the admitted source since it was read). This follows 22-RESEARCH.md's own architecture diagram guidance and is never exercised against real data (EMS-CTRL-001 always has an entry), so it is documented here rather than left silent.
- The five resolution codes' first-match-wins precedence order falls out of the natural evaluation sequence (source admission, then rule presence, then classification evaluation) rather than needing a separate precedence table.

## Deviations from Plan

None - plan executed exactly as written. No Rule 1/2/3 auto-fixes were needed; the implementation matched the plan's specified constants, function contracts, and test list directly.

## Known Stubs

None. No placeholder data, no hardcoded empty/mock values reach any consumer; the resolver genuinely reads the pinned commit's committed objects on every call.

## Issues Encountered

None. All pre-registered measured facts (blob id, byte count, control count, real-pin resolution result) matched the plan's pre-registration exactly on first measurement. `tests/test_lint_line_length_regression.py` reported the expected carried-debt figure (1 failed, 7 passed) unchanged from baseline, per override 13.

## User Setup Required

None - no external service configuration required.

## Verification Evidence

- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_applicability_resolution.py` -- 12 passed (Task 1), later 18 passed once Task 2's tests were added
- `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_applicability_resolution.py tests/test_demo1a_phase_governance.py` -- 26 passed (Task 2)
- DEMO-0 regression (`tests/test_demo0_*.py` + `tests/test_portfolio_enforced_claim_gate.py`, backgrounded): **1133 passed in 1759.85s (0:29:19)**
- Full `tests/test_demo1a_*.py` glob (backgrounded): **685 passed in 605.98s (0:10:05)** -- exactly the pre-registered baseline of 667 plus this plan's 18 new tests
- Override 20's interpreter sweep over `22-*.md`: `[]`, `EXIT=0`
- `git -C ../ems status --porcelain` line count: 116 before and after every task (unchanged, `../ems` never written)
- `git status --porcelain` line count: 265 before dispatch and after every commit (override 14)
- Zero CR bytes in `22-RED-OBSERVATIONS.md`; zero deletions in either task commit; each commit's `git show --name-status --format= HEAD` listed exactly that task's declared files

## Next Phase Readiness

- `resolve_control_applicability`'s field names, the closed `RESOLUTION_CODES` vocabulary, and the citation shape are now the extension surface for plans 22-02..22-04 and Phase 23's profile condition 2
- The rule-interpretation branch explicitly reserves a sibling code for a non-null, non-recognised `not_applicable_rule` shape for plan 22-02 to add -- not declared here per the plan's own instruction
- No blockers

---
*Phase: 22-ems-classification-applicability-resolution*
*Completed: 2026-09-18*

## Self-Check: PASSED

- `src/hayes_verify/demo1a_applicability_resolution.py` - FOUND
- `tests/test_demo1a_applicability_resolution.py` - FOUND
- `.planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md` - FOUND
- `tests/test_demo1a_phase_governance.py` - FOUND
- `.planning/phases/22-ems-classification-applicability-resolution/22-01-SUMMARY.md` - FOUND
- Commit `ba4935663f` - FOUND
- Commit `6e28215ceb` - FOUND
