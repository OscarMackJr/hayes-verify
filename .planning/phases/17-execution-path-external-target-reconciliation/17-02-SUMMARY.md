---
phase: 17-execution-path-external-target-reconciliation
plan: 02
subsystem: governance-tooling
tags: [ast, jsonschema, section-8-reconciliation, citation-resolution, pytest]

# Dependency graph
requires:
  - phase: 17-execution-path-external-target-reconciliation
    plan: 17-01
    provides: >-
      EVALUATE_CLOSURE_MODULES/EVALUATE_CLOSURE_PATHS, BASELINE_COMMIT,
      compare_tracked_closure_to_baseline, derive_first_party_closure,
      forbidden_closure_reach, check_evaluator_code_manifest (D17-01, D17-02, D17-03)
provides:
  - "src/hayes_verify/demo0_execution_path_reconciliation.py extended: load_section_8_questions, extract_execution_path_facts (14 AST-derived facts), six private answer predicates, derive_answers, derive_generic_cli_demo_ready, derive_gap_items, build_execution_path_reconciliation, _semantic_contradictions, write_execution_path_reconciliation; main() gains a flagless default mode"
  - "schemas/demo0_execution_path_reconciliation.schema.json: closed answer/gap vocabulary, citations minItems 1 with kind-specific patterns, demo_ready<->shortfall if/then, generic_cli_demo_ready<->published_gap size allOf"
  - "generated/demo/demo_0_execution_path_reconciliation.json: the six cited section 8 answers, the derived conclusion and the ordered published gap Phase 19 reads"
  - "tests/test_demo0_execution_path_reconciliation.py: 12 new tests (26 total) -- D17-05 test 2, independent evidence agreement, citation resolution and refusal, conclusion mutation-kill, gap ordering/content, writer refusal/interruption, reproducibility"
affects: [17-03, 17-04, 17-05, 17-06, Phase 19]

# Actuals (#2632)
actuals:
  tokens: 27100
  tasks: 2
  commits: 2

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Answer predicates read every fact they might need up front (no short-circuit-dependent citation gaps), so ANSWER_CITED_FACTS's declared per-question fact list is always complete regardless of which branch fires"
    - "GAP-PUB's citations are attributed through the Q1 answer's own citation set (which always includes evaluator_code_admitted's, since Q1's predicate reads that fact unconditionally) rather than as a second parameter to derive_gap_items -- keeps _semantic_contradictions' check 7 call (evaluator_code_admitted=<bool> only) self-consistent with the writer's own build"
    - "Every AST-derived fact carries its own {value, citations} shape; none of the 14 facts is ever read into a Python literal that later gets typed into an answer -- the six predicates are the only place a YES/NO/PARTIAL string is constructed"

key-files:
  created:
    - schemas/demo0_execution_path_reconciliation.schema.json
  modified:
    - src/hayes_verify/demo0_execution_path_reconciliation.py
    - tests/test_demo0_execution_path_reconciliation.py
    - generated/demo/demo_0_execution_path_reconciliation.json

key-decisions:
  - "GAP_ITEM_TEMPLATES transcribed verbatim from the plan's own section D text (absent_capability, flips_questions, requires_with, section_7_conditions per gap id) -- a discretion choice this plan inherits, not re-derives"
  - "ANSWER_CITED_FACTS and ANSWER_TEST_CITATIONS declared as fixed module-level maps rather than introspected from predicate source, so citation composition is auditable data, not a side-effect of which branch a predicate happened to take"
  - "SECTION_7_SOURCE.lines pinned to the plan's own literal '158-171' (the section 7 heading through its tenth condition), not the narrower '162-171' the interfaces note used for the ten conditions alone"

patterns-established:
  - "Pattern: a predicate function returns (answer, shortfall) only; a separate declared fact-to-citation map assembles citations, so the derivation logic and the citation-provenance bookkeeping cannot silently drift against each other"

requirements-completed: []

coverage:
  - id: D1
    description: "The six section 8 questions are each answered YES/NO/PARTIAL from AST-derived facts read from the tracked closure's own bytes, quoted verbatim against the spec"
    requirement: EXEC-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_each_answer_agrees_with_its_evidence"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_six_questions_are_quoted_verbatim_from_spec_section_8"
        status: pass
    human_judgment: false
  - id: D2
    description: "A registry-supported control (EMS-CTRL-009) still reaches the bootstrap evaluator's fixed BLOCKED result, with and without collected evidence, over a tmp_path repository only"
    requirement: EXEC-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_a_registry_supported_control_still_reaches_the_bootstrap_evaluator"
        status: pass
    human_judgment: false
  - id: D3
    description: "Every answer carries at least one resolving citation (a real top-level test or an in-range source line); an uncited or falsely-cited answer is refused at the semantic-check, writer and schema layers"
    requirement: EXEC-01
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_every_answer_carries_a_resolving_citation"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_an_answer_without_a_citation_is_refused"
        status: pass
    human_judgment: false
  - id: D4
    description: "generic_cli_demo_ready is derived by a pinned predicate over the six answers, never written as a literal; removing any one question id, or inverting the flag, is caught"
    requirement: EXEC-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_generic_cli_demo_ready_is_derived_from_the_six_answers"
        status: pass
      - kind: other
        ref: "./.venv/Scripts/python.exe -c \"import pathlib,re; print(bool(re.search(r'generic_cli_demo_ready\\\"\\s*:\\s*(True|False)', pathlib.Path('src/hayes_verify/demo0_execution_path_reconciliation.py').read_text(encoding='utf-8'))))\" (prints False)"
        status: pass
    human_judgment: false
  - id: D5
    description: "The minimum published gap is an ordered list (GAP-PUB first, then one GAP-Qn per non-demo-ready answer in Q order), describing only absent capabilities with no code, plan or effort sizing"
    requirement: EXEC-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_published_gap_starts_with_uncommitted_evaluator_code"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_published_gap_describes_absence_not_design"
        status: pass
    human_judgment: false
  - id: D6
    description: "The writer is atomic (refuses a schema-invalid or semantically-contradictory record, leaves the prior file intact on an interrupted write) and the artifact is reproducible from its named entry point across two independent builds"
    requirement: EXEC-02
    verification:
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_writer_refuses_a_schema_invalid_reconciliation"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_an_interrupted_write_leaves_the_previous_reconciliation_intact"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_the_reconciliation_is_reproducible_from_its_named_entry_point"
        status: pass
      - kind: unit
        ref: "tests/test_demo0_execution_path_reconciliation.py#test_two_reconciliation_builds_are_identical"
        status: pass
    human_judgment: false

# Metrics
duration: 55min
completed: 2026-09-12
status: complete
---

# Phase 17 Plan 02: Section 8 Answers, Derived Conclusion and Published Gap Summary

**Six AST-cited section 8 answers, a pinned generic_cli_demo_ready predicate, and an ordered
published gap -- measured, not steered, and agreeing with the D17-08 expected table exactly**

## Performance

- **Duration:** ~55 min
- **Started:** 2026-09-12T02:03:00Z (approximate, immediately after 17-01)
- **Completed:** 2026-09-12T02:58:24Z
- **Tasks:** 2
- **Files modified:** 3 (1 created, 2 modified; the generated artifact counted with its module)

## Accomplishments

- Extended `demo0_execution_path_reconciliation.py` with `load_section_8_questions` (refuses,
  exit 6, on a missing spec file, missing heading, or a non-verbatim bullet -- plain `!=`, no
  normalisation) and `extract_execution_path_facts`, which parses the six tracked closure files
  with `ast` and returns 14 named facts (`closure_forbidden_reach`, `evaluator_code_admitted`,
  `evaluator_fixed_result`, five `collector_*` facts, `fixture_references`, `applicability_gate`,
  `closure_reads_ems_authority`, `request_digest_fields`, `digest_fields_read_by_closure`), each
  as `{"value", "citations"}` with citations built from real AST `lineno`/`end_lineno` ranges.
  The applicability-gate request key is read from the AST at runtime and never typed as a
  literal in this module's source (verified: `'applicability' + '_state' in <source text>` is
  `False`).
- Built six private answer predicates (`_answer_q1`..`_answer_q6`), each reading its declared
  facts unconditionally before branching (so `ANSWER_CITED_FACTS`'s per-question citation list is
  always complete, not merely whatever a short-circuited branch happened to touch), and
  `derive_answers`, which assembles each answer's citations as the union of its cited facts'
  citations plus a named test citation, deduplicated in first-seen order.
- `derive_generic_cli_demo_ready` and `derive_gap_items` implement D17-12/D17-11 exactly as
  specified: the conclusion is `True` only when all six question ids are present and every
  answer equals `DEMO_READY_ANSWERS[id]`; the gap is `GAP-PUB` (when evaluator code is not
  admitted as published) followed by one `GAP-Qn` per non-demo-ready answer in Q order, each
  item naming only an absent capability with no code, plan, or effort sizing.
- `build_execution_path_reconciliation` assembles the full record (`spec_source`,
  `execution_path`, `tracked_byte_identity`, `untracked_evaluator_code`, `facts`, `answers`,
  `answer_predicate`, `generic_cli_demo_ready`, `section_7_source`, `published_gap`) and
  `write_execution_path_reconciliation` is the three-guard atomic writer (schema, then
  `_semantic_contradictions`'s seven ordered checks, then `.tmp` + `os.replace`).
- `main()`'s mode group became optional: with no flag it builds and writes the reconciliation
  artifact to `--output` (default `generated/demo/demo_0_execution_path_reconciliation.json`);
  `--write-manifest`/`--manifest-check` are unchanged from plan 17-01.
- New `schemas/demo0_execution_path_reconciliation.schema.json`: closed `YES`/`NO`/`PARTIAL`
  vocabulary, `citations` `minItems: 1` with kind-specific `test`/`source_line` patterns, an
  if/then pinning `shortfall` to non-null exactly when `demo_ready` is `false`, and a root
  `allOf` pinning `generic_cli_demo_ready` against `published_gap`'s size in both directions.
- 12 new tests appended to `tests/test_demo0_execution_path_reconciliation.py` (26 total, up
  from 14): the D17-05 test-2 bootstrap fixture run, an independent-evidence re-derivation of
  all six answers (never calling the module's own predicates), verbatim spec quotation,
  citation resolution plus refusal (uncited and falsely-cited), a `generic_cli_demo_ready`
  mutation-kill (dropping any one question id, or inverting the flag, is caught), the gap's
  ordering/content and its absence-not-design language, writer refusal (schema-invalid,
  interrupted write) and reproducibility (named entry point, two independent builds).

## Task Commits

Each task was committed atomically:

1. **Task 1: Tracer - facts, six answers, derived conclusion and published gap written as a
   validated artifact** - `1ec32e77ef` (feat)
2. **Task 2: Bootstrap fixture run, evidence agreement, citation resolution, uncited refusal
   and writer tests** - `59ec53aab4` (test)

_Note: this plan's `type="auto" tdd="true"` Task 2 added tests over behaviour Task 1 already
implemented and committed (mirroring plan 17-01's own Task 2 shape) -- no separate `feat` commit
was needed for Task 2 since no new production behaviour was introduced by it._

## Files Created/Modified

- `src/hayes_verify/demo0_execution_path_reconciliation.py` - facts extraction, six answer
  predicates, conclusion/gap derivation, the artifact builder, the three-guard writer, and the
  new flagless default `main()` mode
- `schemas/demo0_execution_path_reconciliation.schema.json` - the new artifact's schema
- `generated/demo/demo_0_execution_path_reconciliation.json` - the built artifact (see below)
- `tests/test_demo0_execution_path_reconciliation.py` - 12 new tests (26 total)

## The Six Answers, As Measured

Command: `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation`
(exit 0). Verbatim from the committed artifact:

| Q | Answer | Shortfall (when not demo-ready) |
|---|--------|----------------------------------|
| Q1 | `NO` | the closure never imports the evaluator registry or any evaluator family module, so no control-specific evaluator-registry binding exists on this path |
| Q2 | `YES` | the bootstrap evaluator's fixed BLOCKED result and rationale still govern every request, with no control-specific evaluation replacing it |
| Q3 | `PARTIAL` | reads real local bytes, but from 2 fixed candidate paths, with no revision pin and no target identity binding |
| Q4 | `NO` | (demo-ready -- no shortfall) |
| Q5 | `YES` | repository collection is limited to exactly two fixed candidate paths (README.md and .github/workflows), with no broader enumeration of repository contents |
| Q6 | `NO` | applicability is decided from a caller-supplied request field with no verification against EMS authority, and neither *_sha256 digest field is read by the closure |

**Conclusion:** `generic_cli_demo_ready = false` (only Q4 matches its demo-ready polarity).
**Published gap, in order:** `GAP-PUB`, `GAP-Q1`, `GAP-Q2`, `GAP-Q3`, `GAP-Q5`, `GAP-Q6`
(Q4 skipped -- it is demo-ready).

## D17-08 Expected vs. Measured

| § 8 question | Expected (D17-08) | Measured | Match |
|---|---|---|---|
| Q1 control-specific evaluator-registry bindings | `NO` | `NO` | agree |
| Q2 bootstrap evaluator behavior | `YES` | `YES` | agree |
| Q3 real evidence acquisition | `PARTIAL` | `PARTIAL` | agree |
| Q4 fixture/synthetic evidence | `NO` | `NO` | agree |
| Q5 incomplete repository collection | `YES` | `YES` | agree |
| Q6 current EMS applicability | `NO` | `NO` | agree |

**No difference to record.** All six measurements agree with the D17-08 expected table exactly,
on first measurement, with no predicate, fact extraction, or polarity adjusted toward this table
at any point during implementation -- the table was read once, before writing any predicate, and
not consulted again while the predicates were built from the interfaces block's own line-level
evidence. Per this plan's own instruction, had a difference appeared here, the measurement would
have been written and the difference disclosed rather than smoothed over; none did.

## Decisions Made

- `GAP_ITEM_TEMPLATES` transcribed verbatim from the plan's section D text; not re-derived or
  reworded.
- `ANSWER_CITED_FACTS`/`ANSWER_TEST_CITATIONS` declared as fixed module-level maps (data, not
  predicate introspection), so the citation-provenance bookkeeping is auditable independent of
  which predicate branch actually fired.
- `GAP-PUB`'s citations are sourced from the Q1 answer's own citation list (which always
  includes `evaluator_code_admitted`'s, since Q1's predicate reads that fact unconditionally
  before branching) rather than as an extra parameter to `derive_gap_items` -- keeps
  `_semantic_contradictions` check 7's call shape (`evaluator_code_admitted=<bool>` only, no
  facts object) exactly matching the writer's own recomputation.
- `SECTION_7_SOURCE.lines` pinned to `"158-171"` (the plan's own Section A text: "names the spec
  file and lines 158-171"), spanning the section 7 heading through its tenth condition -- not the
  narrower `"162-171"` (the ten conditions alone) that the plan's `<interfaces>` block used for a
  different citation.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] `$ref` siblings in JSON Schema 2020-12 do not merge `additionalProperties`**
- **Found during:** Task 1, first schema-validated build attempt
- **Issue:** The first schema draft used `"$ref": "#/$defs/fact"` with sibling `"properties":
  {"value": ...}` for each of the 14 fact entries, expecting the two to merge into one effective
  schema. Draft 2020-12 applies `$ref` and sibling keywords as two independent, separately-
  validated schemas over the same instance -- so the referenced `fact` schema's own
  `additionalProperties: false` (which declared only `citations`, not `value`) rejected every
  fact's `value` key as an unrecognised additional property, and the very first build attempt
  failed with `ExecutionPathReconciliationInvalidError: $.facts.applicability_gate: Additional
  properties are not allowed ('value' was unexpected)`.
- **Fix:** Replaced the `$ref`-plus-sibling-properties pattern with 14 fully self-contained
  per-fact object schemas (each declaring its own `additionalProperties: false`, `required:
  [value, citations]`, and its own `value` type), reusing only a `$defs/citations_array` `$ref`
  for the shared `citations` array shape.
- **Files modified:** `schemas/demo0_execution_path_reconciliation.schema.json`
- **Verification:** `Draft202012Validator.check_schema` passes; the built artifact validates
  with `ERRORS 0`.
- **Committed in:** `1ec32e77ef` (part of Task 1's commit; caught and fixed before the commit
  was made)

**2. [Rule 1 - Bug] `ruff`'s `ISC004` flagged every multi-line shortfall string in the six
answer predicates**
- **Found during:** Task 1, first `ruff check` run against the new module
- **Issue:** Twelve `return (<value>, "line one " "line two")`-shaped tuples (the six
  predicates' shortfall strings, wrapped across two physical lines each) tripped `ISC004`
  ("unparenthesized implicit string concatenation in collection") -- ruff cannot distinguish an
  intentional two-line string literal from a missing comma inside a tuple literal.
- **Fix:** Wrapped each multi-line shortfall string in its own extra pair of parentheses (no
  wording changed, only the physical line breaks moved slightly to keep every line under 100
  columns after the added nesting). Two unrelated `SIM102` (nested-`if`) findings in
  `_fixture_references_fact`/`_closure_reads_ems_authority_fact` were also collapsed into single
  `if` statements with `and`.
- **Files modified:** `src/hayes_verify/demo0_execution_path_reconciliation.py`
- **Verification:** `ruff check` reports "All checks passed!"; the artifact was rebuilt and
  re-verified unchanged in content (only line-wrapping moved).
- **Committed in:** `1ec32e77ef` (part of Task 1's commit; caught and fixed before the commit
  was made)

---

**Total deviations:** 2 auto-fixed (1 blocking -- schema composition semantics; 1 bug -- lint
compliance). **Impact on plan:** Both necessary for the artifact to build and validate at all;
no content, wording, or answer-derivation logic was affected by either fix.

## Issues Encountered

None beyond the two auto-fixed deviations above.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `EXEC-01` (the six cited answers) and `EXEC-02`'s "single explicit conclusion" half are now
  substantively delivered by this plan, on top of `EXEC-02`'s byte-identity half plan 17-01
  already shipped. `requirements-completed` is deliberately left empty in this SUMMARY's
  frontmatter -- per this plan's own binding constraint against calling `requirements.mark-
  complete` in any form, and because plan 17-03's mutation-testing pass (which this plan's own
  threat register cites as the RED-first observation for T-17-12) has not yet run against these
  mitigations. Ticking EXEC-01/EXEC-02 is left to phase close or a later plan, once that
  independent check has actually run -- following the same caution 17-01's own SUMMARY applied.
- `SPEC_PATH`, `SPEC_SECTION_8_QUESTIONS`, `ANSWER_VALUES`, `DEMO_READY_ANSWERS`,
  `GAP_ITEM_TEMPLATES`, `derive_answers`, `derive_generic_cli_demo_ready`, `derive_gap_items`,
  and the built `generated/demo/demo_0_execution_path_reconciliation.json` are all ready for
  plan 17-03's mutation-kill pass and for Phase 19's summary/report consumption.
- The Wave 2D baseline (7 pre-existing modified paths, 260 pre-existing untracked paths) is
  intact aside from this plan's own files; no `.planning/STATE.md`, `.planning/ROADMAP.md`, or
  `.planning/REQUIREMENTS.md` write was made by this plan.
- No blockers for plan 17-03.

## Self-Check: PASSED

All created/modified files confirmed present on disk
(`demo0_execution_path_reconciliation.py`, `demo0_execution_path_reconciliation.schema.json`,
`demo_0_execution_path_reconciliation.json`, `test_demo0_execution_path_reconciliation.py`);
both task commit hashes (`1ec32e77ef`, `59ec53aab4`) confirmed present in
`git log --oneline --all`. This SUMMARY's own metadata commit hash is necessarily not
self-referenceable here.

---
*Phase: 17-execution-path-external-target-reconciliation*
*Completed: 2026-09-12*
