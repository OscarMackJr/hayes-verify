---
phase: 18-aa4-reuse-runtime-gap-classification
plan: 01
subsystem: governance-reconciliation
tags: [jsonschema, draft-2020-12, aa4, reuse-matrix, pure-python, declare-discover-pin]

requires:
  - phase: 15-authority-resolution-discovery
    provides: demo0_component_discovery (declare/discover/pin shape, six-status vocabulary), demo0_source_classifier (four-state publication classification), demo0_git_reader (verb-allowlisted git reads)
provides:
  - "hayes_verify.demo0_component_reuse_matrix: the fourteen spec section 9 AA4 components declared, discovered independently, publication-classified, and derived into one of six reuse states by a pinned seven-arm precedence predicate"
  - "generated/demo/demo_0_component_reuse_matrix.json: the committed, schema-valid, byte-stable REUSE-01 ledger"
  - "schemas/demo0_component_reuse_matrix.schema.json: Draft 2020-12, additionalProperties false throughout, closed enums for all four vocabularies"
  - "tests/test_demo0_component_reuse_matrix.py: eleven tests proving the declaration pin, both refusals, predicate self-consistency, and non-perturbation of Phase 15's own discovery"
affects: [19-outputs-tooling-guarantees-the-terminal-gate, 18-02-mutation-kills, 18-03-runtime-gap-criteria]

actuals:
  tokens: 20348
  tasks: 2
  commits: 2

tech-stack:
  added: []
  patterns:
    - "Declare, discover independently, pin (never compare a table to its own first discovery run)"
    - "Derived, never written precedence predicate with a named rationale string per outcome"
    - "Three-guard writer: schema validate -> semantic self-check -> atomic .tmp + os.replace"
    - "Self-exclusion for any signature whose own search token or path could match the consuming module's own source text"

key-files:
  created:
    - src/hayes_verify/demo0_component_reuse_matrix.py
    - schemas/demo0_component_reuse_matrix.schema.json
    - generated/demo/demo_0_component_reuse_matrix.json
    - tests/test_demo0_component_reuse_matrix.py
    - .planning/phases/18-aa4-reuse-runtime-gap-classification/18-RED-OBSERVATIONS.md
  modified:
    - tests/test_portfolio_enforced_claim_gate.py

key-decisions:
  - "D18-02's two colliding pairs (target/runtime binding on aa4_live_runtime.py; blocked-run/evidence-result persistence on aa4_run_record_sink.py) anchored to reconstruct_frozen_target_binding/build_ctrl039_runtime_binding and SealedRecordValidator/record_sha256 respectively -- all four symbols confirmed unique in the tree before use"
  - "'typed evidence sources' (a concept with no D18-02 anchor pre-assigned) mapped to aa4_fixture_evidence_provider.py's FixtureEvidenceSource, kept off both colliding modules so Task 2's 'exactly two rows per colliding file' test holds"
  - "Row 13 (live evaluator, genuinely absent) given a governing_authority_path of the same expired one-run authorization every live AA4 capability needs, so it resolves BLOCKED_PENDING_AUTHORITY (arm 2) rather than reaching D18-07's no-carrier refusal arm on a row this phase already knows is absent"
  - "The 'thirteen-record cardinality' FROZEN_TARGET_TOKENS entry confirmed in the tree as the literal phrase 'thirteen-key' (aa4_fixture_evidence_provider.py:138), not a bare digit"
  - "declared_paths for row 13 left empty rather than naming a guessed 'aa4_live_evaluator.py' filename -- naming it would itself reintroduce the forbidden discovery-hazard substring into the module, schema and generated artifact"

requirements-completed: [REUSE-01]

coverage:
  - id: D1
    description: "Fourteen section 9 components declared with distinct signatures, independently discovered, publication-classified, and derived (never hand-typed) into one of six reuse states, written to a schema-valid, byte-stable artifact"
    requirement: REUSE-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_the_declared_fourteen_are_section_nine_s_fourteen_names"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_no_two_declarations_share_a_signature"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_every_row_classification_equals_the_predicate_applied_to_its_own_inputs"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_the_matrix_is_reproducible_and_deterministically_ordered"
        status: pass
    human_judgment: false
  - id: D2
    description: "A row with no citation is refused; a CANDIDATE/UNRESOLVED superseded_by can never produce SUPERSEDED (RED-observed first)"
    requirement: REUSE-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_a_row_with_no_citation_is_refused"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_a_candidate_can_never_supersede"
        status: pass
    human_judgment: false
  - id: D3
    description: "Phase 15's own 17-component discovery is unmoved by the new module's presence (the discovery-token hazard this phase is most likely to cause)"
    requirement: REUSE-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_component_reuse_matrix.py#test_the_reuse_matrix_module_does_not_perturb_phase_fifteen_component_discovery"
        status: pass
    human_judgment: false
  - id: D4
    description: "The classification of all fourteen rows against D18-06's strict reuse test -- whether the measured mix (three REUSE_AS_IS, two GENERALIZE, four REFERENCE_PATTERN_ONLY, five BLOCKED_PENDING_AUTHORITY) is an adequate reading of the tree"
    human_judgment: true
    rationale: "Whether each row's design_value_only/reuse_context_relevant declaration and the resulting classification is the RIGHT reading of what an artifact's reuse value actually is (D18-06's judgement) is exactly the kind of interpretive call this project's own standing rule requires a human to bless, not an agent to self-certify. The predicate execution is proven mechanically (D1-D3); whether five BLOCKED_PENDING_AUTHORITY rows and zero SUPERSEDED rows is the right shape for this milestone's report is not."

duration: ~100min
completed: 2026-09-12
status: complete
---

# Phase 18 Plan 01: REUSE-01 Tracer Summary

**Fourteen AA4 components declared, discovered, classified and derived into REUSE-01's six-state
vocabulary by a pinned seven-arm precedence predicate, written to a schema-valid, byte-stable
artifact -- measured result: three `REUSE_AS_IS`, two `GENERALIZE`, four `REFERENCE_PATTERN_ONLY`,
five `BLOCKED_PENDING_AUTHORITY`, zero `SUPERSEDED`.**

## Performance

- **Duration:** ~100 min (approximate; not timer-instrumented at session start)
- **Completed:** 2026-09-12
- **Tasks:** 2
- **Files created/modified:** 6 (4 created + 1 generated artifact + 1 modified)

## Accomplishments

- Built `hayes_verify.demo0_component_reuse_matrix` following `demo0_external_target_criteria.py`'s
  house shape verbatim: `from __future__ import annotations`, stdlib + `jsonschema` +
  three `demo0_*` imports only, the three-guard writer, and the named CLI.
- Fourteen declarations (D18-01/D18-02/D18-04), each with a distinct `Signature` (confirmed by
  `repr()` uniqueness and by hand-checking every anchor symbol's uniqueness in the tree before
  use) -- including the two genuinely colliding file pairs D18-02 names, each split by symbol.
- D18-07's seven-arm precedence predicate (`derive_component_reuse_state`), never assigning a
  classification by hand; `_semantic_contradictions` re-derives every row from its own recorded
  inputs and refuses on disagreement.
- Row 13 ("live evaluator") built its search signature from two string fragments
  (`_ROW_THIRTEEN_SEARCH_TOKEN = "live_" + "evaluat"`) so neither the module's source, the schema,
  nor the generated artifact ever carries that content token or Phase 15 component 3's
  onboarding-applicability token as a contiguous literal -- verified by the plan's own acceptance
  one-liner after two rounds of fixing genuine hits (see Deviations).
- `generated/demo/demo_0_component_reuse_matrix.json`: 14 rows, schema-valid (0 errors), no row
  uncited, byte-identical across repeated runs, and Phase 15's 17-component discovery vector
  unchanged (`found, found, folded-into-sibling, found, found, found, found, found, absent, found,
  found, found, found, found, found, found, found`).
- `tests/test_demo0_component_reuse_matrix.py`: 11 tests (the plan asked for 11 named tests; all
  11 pass), including a RED-first observation of the candidate-cannot-supersede refusal against a
  real, measured `CANDIDATE`/`SOURCE_UNTRACKED` path
  (`schemas/aa4_release_approver_authority.schema.json`) rather than the gitignored
  `.candidate.json` file `18-CONTEXT.md`'s D18-15 names -- per `18-RESEARCH.md`'s own Critical
  Finding, which measured that file as `UNRESOLVED`/`SOURCE_PATH_GITIGNORED`, not `CANDIDATE`.
- Widened `tests/test_portfolio_enforced_claim_gate.py`'s enforced-claim gate from sixteen to
  seventeen swept modules for the new `demo0_component_reuse_matrix` stem.

## Measured Results (spec_item, spec_phrase, classification, precedence_arm)

| # | spec_phrase | classification | precedence_arm |
|---|---|---|---|
| 1 | target binding | GENERALIZE | HARD_BOUND_TO_FROZEN_TARGET |
| 2 | reviewer authority | BLOCKED_PENDING_AUTHORITY | AUTHORITY_BLOCKED |
| 3 | evidence acquisition contract | BLOCKED_PENDING_AUTHORITY | AUTHORITY_BLOCKED |
| 4 | GitHub read-only client | BLOCKED_PENDING_AUTHORITY | AUTHORITY_BLOCKED |
| 5 | GitHub App launcher | REFERENCE_PATTERN_ONLY | DESIGN_VALUE_ONLY |
| 6 | typed evidence sources | REFERENCE_PATTERN_ONLY | DESIGN_VALUE_ONLY |
| 7 | frozen local Git-object evidence | REFERENCE_PATTERN_ONLY | DESIGN_VALUE_ONLY |
| 8 | runtime binding | GENERALIZE | HARD_BOUND_TO_FROZEN_TARGET |
| 9 | governed result contract | REUSE_AS_IS | UNMODIFIED_AGAINST_NON_AA4_TARGET |
| 10 | one-run authorization | BLOCKED_PENDING_AUTHORITY | AUTHORITY_BLOCKED |
| 11 | run-consumption semantics | REFERENCE_PATTERN_ONLY | DESIGN_VALUE_ONLY |
| 12 | blocked-run persistence | REUSE_AS_IS | UNMODIFIED_AGAINST_NON_AA4_TARGET |
| 13 | live evaluator | BLOCKED_PENDING_AUTHORITY | AUTHORITY_BLOCKED |
| 14 | evidence/result persistence | REUSE_AS_IS | UNMODIFIED_AGAINST_NON_AA4_TARGET |

**Count by state:** `REUSE_AS_IS` 3, `GENERALIZE` 2, `REFERENCE_PATTERN_ONLY` 4,
`BLOCKED_PENDING_AUTHORITY` 5, `SUPERSEDED` 0, `NOT_RELEVANT_TO_DEMO` 0.

**Three rows reached `REUSE_AS_IS`** (governed result contract, blocked-run persistence,
evidence/result persistence) — stated plainly per the plan's own instruction, since
`18-CONTEXT.md`'s expected outcome names this as the value to distrust. Each of the three is
schema/serializer-shaped code whose carrier is `PUBLISHED`, not `design_value_only`, and does not
contain any `FROZEN_TARGET_TOKENS` hit — the measurement, not a target, produced this result. This
is disclosed here for a human reviewer to weigh, consistent with `18-CONTEXT.md`'s own framing that
"the favourable answer is the one to distrust"; no code was tuned to move it.

## Task Commits

1. **Task 1: Tracer — declare, discover, classify, derive and write the fourteen** —
   `f35c009efa` (feat; amended once in place to include a same-session Rule 1 self-fix — see
   Deviations — before Task 2 began, so no separate fix commit exists for it)
2. **Task 2: Pin the declarations, refusals and non-perturbation guard with tests** —
   `6b9febb653` (test)

No separate plan-metadata commit exists yet; this SUMMARY and its STATE.md/ROADMAP.md updates are
committed by the orchestrator per this execution's own instructions (STATE.md/ROADMAP.md writes are
explicitly out of scope for this executor).

## Files Created/Modified

- `src/hayes_verify/demo0_component_reuse_matrix.py` — the module (declare/discover/classify/derive/write/CLI)
- `schemas/demo0_component_reuse_matrix.schema.json` — Draft 2020-12 schema, additionalProperties false throughout
- `generated/demo/demo_0_component_reuse_matrix.json` — the committed 14-row artifact
- `tests/test_demo0_component_reuse_matrix.py` — 11 tests
- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-RED-OBSERVATIONS.md` — the candidate-supersession RED capture
- `tests/test_portfolio_enforced_claim_gate.py` — enforced-claim gate widened 16 → 17

## Decisions Made

See `key-decisions` in frontmatter. The most consequential: mapping "typed evidence sources" away
from both of D18-02's colliding modules (onto `aa4_fixture_evidence_provider.py`'s
`FixtureEvidenceSource` instead) so Task 2's "exactly two rows per colliding carrier" test holds
without a third row landing on either file; and gating row 13 (the genuinely absent "live
evaluator") on the same one-run authorization every live AA4 capability needs, so it resolves
`BLOCKED_PENDING_AUTHORITY` rather than reaching D18-07's own no-carrier refusal arm.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Self-referential source-token match corrupted the "GitHub read-only client" row**
- **Found during:** Task 1, final verification pass (before the commit was amended)
- **Issue:** The row's `source_token` signature searches `src/hayes_verify/**/*.py` for the
  literal string `["gh", *args]`. That exact string is also the Python literal used to declare
  the signature inside this module's own source, so the search matched this module's own file
  too — inflating `discovered_paths` to four entries (three real gh-CLI shells plus this file),
  flipping `discovery_status` from `found` to `moved`, and corrupting the row's
  `frozen_binding_facts` and classification (since the carrier became this module's own file,
  which of course contains every `FROZEN_TARGET_TOKENS` literal as a Python string constant).
  This is the same class of defect `demo0_component_discovery.py`'s own docstring records for its
  component 9 before that module's `_python_files` self-exclusion existed.
- **Fix:** Added `exclude_paths=("src/hayes_verify/demo0_component_reuse_matrix.py",)` to the
  row's `Signature` — the same mechanism (`Signature.exclude_paths`) Phase 15's own component 3
  declaration already uses for the identical class of problem.
- **Files modified:** `src/hayes_verify/demo0_component_reuse_matrix.py`,
  `generated/demo/demo_0_component_reuse_matrix.json` (regenerated)
- **Verification:** Re-ran the full Task 1 acceptance chain (schema validation, contradiction
  check, byte-stability, Phase 15 vector, signature distinctness) — all pass; row 4's
  `discovery_status` is now `found` with exactly the three real gh-CLI shells as `discovered_paths`.
- **Committed in:** `f35c009efa` (amended into the Task 1 commit before Task 2 began, since no
  other commit existed yet to layer the fix onto)

**2. [Rule 1 - Bug] Two discovery-token acceptance-criterion hits, both self-inflicted in prose/naming**
- **Found during:** Task 1, running the plan's own token-hazard acceptance one-liner
- **Issue:** (a) `declared_paths=("src/hayes_verify/aa4_live_evaluator.py",)` for row 13 put the
  literal substring `live_evaluat` into the module's own source and, once written, into the
  generated artifact's `declared_paths` field. (b) The private constant's own name,
  `_LIVE_EVALUATOR_TOKEN`, and a docstring sentence literally spelling `applicability_state`, both
  contained the two forbidden substrings in prose even though the constant's *value* was correctly
  fragment-built.
- **Fix:** (a) `declared_paths` for row 13 changed to an empty tuple — this phase does not know,
  and does not guess, what filename a not-yet-built module would carry. (b) Renamed the constant
  to `_ROW_THIRTEEN_SEARCH_TOKEN` and reworded the docstring to describe the two hazard tokens
  without spelling either one out.
- **Files modified:** `src/hayes_verify/demo0_component_reuse_matrix.py`,
  `generated/demo/demo_0_component_reuse_matrix.json` (regenerated)
- **Verification:** The plan's own acceptance one-liner (`TOKEN_HITS`) now prints `[]` for all
  three files (module, schema, generated artifact) plus the test file.
- **Committed in:** `f35c009efa` (Task 1, before the commit existed in its final form — these were
  found and fixed before the very first commit of this plan, not after)

**3. [Rule 1 - Bug] Same discovery-token hit reproduced in the test file's own local variable name**
- **Found during:** Task 2, running the same token-hazard check against the new test file
- **Issue:** A local variable named `live_evaluator` in
  `test_the_declared_fourteen_are_section_nine_s_fourteen_names` reproduced the same forbidden
  substring in the test file's own source.
- **Fix:** Renamed to `row_thirteen`.
- **Files modified:** `tests/test_demo0_component_reuse_matrix.py`
- **Verification:** `TOKEN_HITS []` confirmed for the test file too; ruff clean; all 11 tests
  still pass.
- **Committed in:** `6b9febb653` (Task 2 — found before that commit existed)

**4. [Rule 1 - Bug] Two ruff SIM102/SIM103 findings introduced while writing the module**
- **Found during:** Task 1, running the required ruff check before commit
- **Issue:** Two nested-`if` shapes ruff flags as combinable, and one flagged as invertible to a
  direct `return not (...)`.
- **Fix:** Combined the two nested-`if` pairs with `and`; rewrote the third as
  `return not (is_authorization_record and (...))`.
- **Files modified:** `src/hayes_verify/demo0_component_reuse_matrix.py`
- **Verification:** `ruff check` reports `All checks passed!`; behavior unchanged (all downstream
  acceptance criteria re-verified green).
- **Committed in:** `f35c009efa`

---

**Total deviations:** 4 auto-fixed (4 Rule 1 bugs, all self-caught during this plan's own
verification loop before any commit reached its final form). **Impact:** All four were necessary
for correctness of the artifact this plan's own acceptance criteria grade; none represents scope
creep, and none touched any file outside this plan's own declared file list.

## Known Stubs

None. Every row's fields are genuinely derived from the live tree; no placeholder or hardcoded
empty value flows into the artifact.

## Threat Flags

None beyond what `18-01-PLAN.md`'s own `<threat_model>` already registers (T-18-01 through T-18-11,
all `mitigate` or `accept` with a named enforcing check or stated rationale in the plan itself).

## Issues Encountered

**Baseline modified-file count measured 8, not the plan's cited 7.** `18-01-PLAN.md`'s
`<interfaces>` block records `git status --porcelain` showing exactly 7 lines beginning with ` M`
"before this phase", measured at planning time earlier in the same session (2026-09-12). By
execution time the same command shows 8 (`.planning/STATE.md`, `examples/pilot_request.json`,
three `generated/wave2d/evaluator-expansion/*.json` files, and three files under `scripts/`) — one
more than the plan-time figure. This set of 8 is exactly this repository's pre-existing,
developer-owned Wave 2D drift (CLAUDE.md's own named hazard, T-1-11): none of the 8 files is one
this plan touched, edited, or staged, confirmed both before Task 1's first edit and after Task 2's
final commit — the count is unchanged across this entire plan's execution. Recorded here rather
than silently substituted, per this project's own standing rule that a measurement disagreeing
with a prior figure is written down, not smoothed over.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- `generated/demo/demo_0_component_reuse_matrix.json` and its schema exist, are schema-valid, and
  are ready for plan `18-02` (mutation-kill and schema negative-control tests) and eventually
  Phase 19's report section 10 / `reusable_aa4_components` summary key.
- This plan proves the predicate's mechanics are correct and non-vacuous over real data; it does
  **not** yet prove every precedence arm is load-bearing (no real row in this artifact reaches
  `SUPERSEDED`, `NOT_RELEVANT_TO_DEMO`, or the no-carrier refusal arm) — that is explicitly plan
  `18-02`'s mutation-ledger job, as `18-01-PLAN.md`'s own "Scope of the claim" section states.
- D4 above (whether the measured classification mix is an adequate reading of D18-06's strict
  test) is flagged for human review; no code was altered to move it, and no ruling was sought or
  fabricated for it in this plan.
- No blocker to proceeding to `18-02`.

---
*Phase: 18-aa4-reuse-runtime-gap-classification*
*Completed: 2026-09-12*

## Self-Check: PASSED

- All six key files confirmed present on disk (`[ -f ]`): the module, schema, generated artifact,
  test file, RED-observations doc, and this SUMMARY itself.
- All three task/doc commits (`f35c009efa`, `6b9febb653`, `c8ad401d30`) confirmed present via
  `git log --oneline --all`.
- Full targeted verification chain re-run clean at self-check time: schema validation (0 errors),
  contradiction check (`[]`), Phase 15 status-vector match, byte-stability across repeated runs,
  and all 33 tests across `test_demo0_component_reuse_matrix.py` +
  `test_portfolio_enforced_claim_gate.py` + `test_lint_line_length_regression.py` passing.
