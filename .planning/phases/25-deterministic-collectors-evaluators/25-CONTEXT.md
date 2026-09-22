# Phase 25: Deterministic Collectors & Evaluators - Context

**Gathered:** 2026-09-22 (drafted at Hayes `1703e5ac0d`, EMS pin `62a8955dc28d9458cd1167fad314926e057c31fc`)
**Status:** Ready for planning. All seven decisions ruled by the developer on 2026-09-22.
**Requirements:** EVALUATE-01, EVALUATE-02, EVALUATE-03.
**Depends on:** Phase 23 (`PROFILE-demo1a-supported-controls` 1.0.0, sha256 `347364b8…679d74`, 21 controls), Phase 24 (`demo1a_evidence_acquisition.acquire_repository_evidence` is the only evidence seam).

**How the rulings were given.** Each `Ruling:` line below records the option label the developer
selected in an interactive `AskUserQuestion` prompt in the discuss-phase session of 2026-09-22,
quoted verbatim. Everything else in each section (alternatives, measured facts, the elaboration of
what the selected option means) is agent-authored and labelled as such. The option descriptions the
developer chose between are preserved in `25-DISCUSSION-LOG.md`.

<domain>
## Phase Boundary

Implement the 21 collector/evaluator pairs the approved profile already names, so they run
deterministically over the profile's controls, take evidence only through the Phase 24 seam, and
fail closed on each evidence-quality condition (missing, unsupported, conflicting, insufficient),
with a machine-readable per-control rationale in the frozen Phase 21 `control_result` shape.

### Out of scope for Phase 25 (do not let planning reopen these)

- Any change to `pyproject.toml`, `cli.py`, `orchestration.py`, the Phase 21 contracts (schemas
  and `demo1a_contracts.py`), or the approved profile. D25-01 and D25-07 were ruled specifically to
  stay inside this boundary.
- Any new provider for the four classes without one. Their controls are `EVIDENCE_UNSUPPORTED` in
  DEMO-1A by design.
- Any live evidence, any network, any write to EMS.
- Package sealing, output-root confinement, replay proof (Phase 26).

</domain>

<decisions>
## Implementation Decisions

### Measured facts the decisions rest on (agent-measured)

- The approved profile binds 21 controls. Each names `collector_id = hayes.collector.ems_ctrl_NNN`
  and `evaluator_id = hayes.evaluator.ems_ctrl_NNN`, one evidence-source class,
  `human_review_triggers: []`, and `when_authority_absent: UNSUPPORTED`. Collector and evaluator
  identifiers are fixed by an approved artifact; Phase 25 implements them, it does not name them.
- Class distribution: `EMS_REPOSITORY_EVIDENCE` 15 controls (009–015, 017–021, 033, 039, 079);
  `EMS_PLATFORM_EVIDENCE` 2 (022, 042); `EMS_SERVICE_EVIDENCE` 1 (030);
  `EMS_ORGANIZATIONAL_EVIDENCE` 1 (052); `EMS_APPLICATION_EVIDENCE` 1 (062); `EMS_EMS_EVIDENCE` 1
  (075).
- Phase 24's seam exposes four protocols (`ProfileProvider` :214, `TargetProvider` :231,
  `RepositoryEvidenceProvider` :246, `PlatformEvidenceProvider` :276) and one entry point
  (`acquire_repository_evidence` :664) in `src/hayes_verify/demo1a_evidence_acquisition.py`. There
  is no provider for the SERVICE, ORGANIZATIONAL, APPLICATION or EMS_EMS classes, so four of the 21
  controls have no evidence path in DEMO-1A.
- The seam already partitions controls by class (`_control_partition` :601,
  `_record_ids_of_class` :590, `_classes_present_in` :645), validates records
  (`_every_record_is_fixture_marked` :448, `_every_record_is_well_formed` :461,
  `_every_record_class_is_in_scope` :480, `_every_record_id_is_unique` :501) and exposes
  `_missing_paths_of` :539. Phase 25 consumes these results; it does not re-derive them.
  (Line numbers re-measured 2026-09-22.)
- **Phase 21 contract shape (measured during discussion, changed D25-01 and D25-07).**
  `CONTROL_OUTCOMES` in `src/hayes_verify/demo1a_contracts.py:274` is a closed six-member tuple:
  PASS, FAIL, UNSUPPORTED, HUMAN_REVIEW_REQUIRED, AUTHORITY_GAP, NOT_APPLICABLE, mirrored by
  `control_outcome` in `schemas/demo1a_contract_defs.schema.json`. `control_result` in
  `schemas/demo1a_assessment_package.schema.json` is `additionalProperties: false` with required
  fields `control_id`, `control_version`, `outcome`, `rationale{summary (20–2000 chars),
  condition_codes (unique)}`, `evidence_citations (unique)`, `applicability_rule_citations`,
  `authority_gap_reason`, `provenance{collector_id, evaluator_id}`. `condition_code` is an open
  pattern `^[A-Z][A-Z0-9_]{2,63}$`, not a closed enum, so new condition codes need no contract
  change. RESULT-04 requires every UNSUPPORTED or AUTHORITY_GAP result to have an
  `unresolved_conditions` entry (`{control_id, condition_code, detail}`).
- No existing result vocabulary in `src/hayes_verify/` names any of the four evidence-quality
  conditions (grep of 2026-09-22).
- D22-07 (Phase 22 ruling) holds: every control resolves `APPLICABILITY_UNRESOLVED` at this EMS
  pin, so the end-to-end DEMO-1A run ends `NO_CONTROL_RESOLVED` regardless of what the evaluators
  can do.
- Token scanner constraint (D24-01 / Phase 15 collision): no module, function, class or field name
  in `src/` may contain any of the five tokens on the D24-01 banned list. The tokens are
  deliberately not restated here (Phase 24's summary tripped the document sweep by quoting them).
  Read them from the scanner test.
- Module-count pin: `test_every_shipped_demo1a_module_is_reached_by_the_scanner`
  (`tests/test_demo1a_phase_governance.py`) pins 15 modules under `src/hayes_verify/demo1a_*.py`;
  15 confirmed by listing on 2026-09-22.
- Baselines pre-registered 2026-09-22: DEMO-1A glob 1287; DEMO-0 regression 1133; Hayes porcelain
  265; EMS porcelain 116.

### D25-01 — The four governed evidence-quality outcomes

**Question.** How do missing, unsupported, conflicting and insufficient evidence each get "their own
governed outcome" (EVALUATE-02), given the Phase 21 outcome enum is closed at six?

**Alternatives presented.** (1) Four condition codes under outcome UNSUPPORTED; (2) four new
`control_outcome` members, which reopens the Phase 21 contract; (3) one condition code with a
sub-reason in the detail text. The draft's original recommendation was (2). It was revised to (1)
before the ruling, once the closed six-member enum was measured.

**Ruling:** "Four condition codes (Recommended)" — developer selection, 2026-09-22.

**What the ruling means (agent elaboration of the selected option's text).**
- Outcome stays `UNSUPPORTED` for every evidence-quality stop. `HUMAN_REVIEW_REQUIRED` is not
  available because every profiled control has `human_review_triggers: []`.
- Each condition has its own condition code: `EVIDENCE_MISSING`, `EVIDENCE_UNSUPPORTED`,
  `EVIDENCE_CONFLICTING`, `EVIDENCE_INSUFFICIENT`. The code appears in `rationale.condition_codes`
  and in the `unresolved_conditions` entry that RESULT-04 already requires for UNSUPPORTED.
- Fixed precedence, highest first: UNSUPPORTED (no provider or class out of scope) → MISSING
  (provider answered, zero records or required path absent) → CONFLICTING (records present and
  mutually inconsistent) → INSUFFICIENT (records present and consistent, but below the evaluator's
  stated minimum). One fixture exhibits two conditions and asserts that the higher one wins.
- No change to `CONTROL_OUTCOMES`, `control_outcome`, `per_state_counts` or the run-status
  conditionals.

### D25-02 — Naming and registration of collectors and evaluators

**Ruling:** "Two modules + binding table (Recommended)" — developer selection, 2026-09-22.

**What the ruling means (agent elaboration).** `demo1a_control_collectors.py` and
`demo1a_control_evaluators.py`, one small function per control. A frozen mapping
`control_id → (collector_id, evaluator_id)` is built from the profile, and a test checks it equals
the profile. Lookup is a plain dict access, and an unknown `control_id` is a governed stop, not a
`KeyError`. No class-based registry. Each plan re-runs the banned-token sweep against every new
module, function, constant and field name; the draft's own sweep is not trusted.

### D25-03 — Widening the module-count pin

**Ruling:** "Each shipping plan, RED first (Recommended)" — developer selection, 2026-09-22.

**What the ruling means (agent elaboration).** The plan that ships a module widens the pin in the
same plan. The RED at the old count is observed and quoted in that plan's SUMMARY before the
widening commit. This happens twice: 15 → 16 in the collectors plan, 16 → 17 in the evaluators
plan.

### D25-04 — The evidence entry point and the import boundary

**Ruling:** "One seam call, narrow inputs (Recommended)" — developer selection, 2026-09-22.

**What the ruling means (agent elaboration).**
- Collectors call `acquire_repository_evidence(...)` once per run, not once per control, and
  select their control's records through the seam's own `_control_partition`.
- Evaluators receive only their control's record tuple, that control's profile entry, and the
  seam's missing-paths tuple.
- Neither module imports anything from `src/` other than `demo1a_evidence_acquisition` and shared
  type modules. A test asserts the import set. It is the first task of the collectors plan and is
  observed RED against a deliberately added stray import.
- The four classes with no provider resolve `EVIDENCE_UNSUPPORTED` by construction under D25-01's
  precedence.

### D25-05 — What the end-to-end DEMO-1A run shows under D22-07

**Ruling:** "Not invoked (Recommended)" — developer selection, 2026-09-22.

**What the ruling means (agent elaboration).**
- Evaluators are not invoked for a control whose applicability is unresolved. That control's
  result records the applicability stop: outcome UNSUPPORTED, empty `evidence_citations`, and the
  failed eligibility conditions as condition codes.
- Under D25-07 there is no `evaluator_invoked` field. Non-invocation is expressed by condition
  code.
- Evaluators are exercised only by fixtures that supply resolved applicability.
- Expected demonstration figures: 21 controls, 21 governed stops, 0 resolved, 0 evaluators
  invoked, run status `NO_CONTROL_RESOLVED`, every stop citing its EMS reason.

### D25-06 — RED-observation protocol

**Ruling:** "Committed _defective_ cases (Recommended)" — developer selection, 2026-09-22.

**What the ruling means (agent elaboration).**
- For each condition, a deliberately defective evaluator or fixture is committed to the test module
  under a `_defective_` prefix and is never registered.
- The outcome test runs against it, and the failure line and command are quoted verbatim in
  `25-RED-OBSERVATIONS.md`. The real code then turns it GREEN.
- A separate named check, `test_no_governed_outcome_raises_uncaught`, drives all defective cases
  through the public entry and asserts a result object, never an exception.
- Minimum five RED observations: the four conditions plus the D25-01 precedence fixture. Under
  D25-01 each RED asserts the condition code.
- The line-length gate's arrivals list stays at three. Any new over-length line is fixed in the
  plan that adds it.

### D25-07 — Per-control rationale (EVALUATE-03)

**Question.** Where do the draft's rationale fields go, given `control_result` is
`additionalProperties: false`?

**Alternatives presented.** (1) Map onto the frozen Phase 21 shape; (2) a richer internal record
plus a tested projection; (3) amend the Phase 21 contract. The draft's original ten-field list
would have required (3). It was revised before the ruling.

**Ruling:** "Map onto frozen shape (Recommended)" — developer selection, 2026-09-22.

**What the ruling means (agent elaboration of the selected option's text).**
- Evaluators emit exactly the Phase 21 `control_result`.
- Field mapping:
  - evidence record IDs → `evidence_citations`
  - eligibility conditions and the EMS reason → `rationale.condition_codes`
  - evaluator and collector IDs → `provenance`
  - missing paths → the `detail` of the `unresolved_conditions` entry
- `evaluator_invoked` is dropped as a field and expressed by condition code.
- `rationale.summary` is one deterministic sentence built only from the result's own fields, and
  must be at least 20 characters.
- Determinism check: two runs over unchanged fixtures produce byte-identical canonical JSON of the
  results tuple (`sort_keys=True`), consistent with Phase 21 ruling D7. The check includes an
  unsorted-order RED leg.
- Phase 26 consumes the shape unchanged.

### Claude's Discretion

None. Every decision was ruled by explicit selection.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Contracts (frozen — consume, do not change)
- `schemas/demo1a_assessment_package.schema.json` — `control_result`, `condition`,
  `unresolved_conditions`, the RESULT-02/04 and D21-02/03 conditionals
- `schemas/demo1a_contract_defs.schema.json` — `control_outcome`, `condition_code`,
  `authority_gap_reason`, `binding_id`, `evidence_record_id`
- `src/hayes_verify/demo1a_contracts.py` — `CONTROL_OUTCOMES`, `RESOLVED_OUTCOMES`,
  `UNRESOLVED_OUTCOMES`, `RUN_STATUSES`, `package_semantic_problems`
- `.planning/phases/21-contracts-the-contracts-review-gate/21-CONTEXT.md` — D21-01..05, D7
  (determinism)

### Evidence seam and profile
- `src/hayes_verify/demo1a_evidence_acquisition.py` — the only evidence seam (D25-04)
- `.planning/phases/24-target-resolution-fixture-acquisition/24-CONTEXT.md` — D24-01 banned-token
  constraint, seam design
- `.planning/phases/23-supported-control-profile-its-approval-gate/23-CONTEXT.md` — the approved
  21-control profile and its binding IDs
- `.planning/phases/22-ems-classification-applicability-resolution/22-CONTEXT.md` — D22-07
  (applicability unresolved at this pin)

### Governance
- `tests/test_demo1a_phase_governance.py` — module-count pin (D25-03)
- `.planning/REQUIREMENTS.md` — EVALUATE-01..03
- `.planning/ROADMAP.md` — Phase 25 entry
- `CLAUDE.md` — threat-model mitigation rule, interpreter binding, protected worktree

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `demo1a_evidence_acquisition._control_partition`, `_missing_paths_of` and the `_every_record_*`
  validators: consume their results; do not re-derive.
- `demo1a_contracts.CONTROL_OUTCOMES` / `UNRESOLVED_OUTCOMES`: the single source of truth for
  outcome tokens. Import them; do not restate them.
- `demo1a_applicability_resolution`: already emits `APPLICABILITY_UNRESOLVED` and its eligibility
  condition codes, the input to D25-05's stop.

### Established Patterns
- Closed vocabularies are public tuples/frozensets in `demo1a_contracts.py`, each with a named
  negative control.
- Governed stops are returned as result objects, never raised (D25-06).
- Every new `src/` module is re-checked against the DEMO-0 scanner (run all
  `tests/test_demo0_*.py` after adding one).

### Integration Points
- New modules: `src/hayes_verify/demo1a_control_collectors.py` and
  `src/hayes_verify/demo1a_control_evaluators.py` (15 → 17).
- Output: a tuple of Phase 21 `control_result` objects plus `unresolved_conditions` entries,
  consumed unchanged by Phase 26's package writer.

</code_context>

<specifics>
## Figures to pre-register before plan 25-01 dispatches

| Measure | Now | Expected after Phase 25 |
| --- | --- | --- |
| DEMO-1A glob | 1287 | 1287 + new tests (record the count from the plan) |
| DEMO-0 regression | 1133 | 1133 (re-run after each new `src/` module) |
| `demo1a_*.py` modules | 15 | 17 |
| Module-count pin | 15 | 17, widened in two RED-observed steps |
| Hayes porcelain | 265 | 265 |
| EMS porcelain / pin | 116 / `62a8955d` | 116 / `62a8955d` |
| Line-length arrivals | 3 | 3 |
| End-to-end run (D25-05) | — | 21 controls, 21 stops, 0 resolved, 0 evaluators invoked, `NO_CONTROL_RESOLVED` |
| RED observations (D25-06) | — | ≥ 5 |

</specifics>

<deferred>
## Deferred Ideas

None. The discussion stayed within phase scope.

</deferred>

---

*Phase: 25-deterministic-collectors-evaluators*
*Context gathered: 2026-09-22*
