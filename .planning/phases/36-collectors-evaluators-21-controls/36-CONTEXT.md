# Phase 36: Collectors & Evaluators (21 Controls) - Context

**Gathered:** 2026-10-07
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 36 delivers (ROADMAP § Phase 36; EVAL-01..03):
1. A per-control collector and evaluator for each of the 21 approved-profile controls, in new `demo3_*`
   modules. Each evaluator either compares observed content against a **developer-ruled** criterion or
   emits its recorded UNSUPPORTED reason.
2. A named degraded-input matrix: missing, malformed, conflicting, insufficient, unsupported and tampered
   inputs × 21 controls. None may yield PASS, and each check has its own disarm/restore leg.
3. The EVAL-03 proof that the admitted test-only applicability seam is unreachable from the live path.
4. **New in this phase (D36-01):** a blocking developer checkpoint that rules the per-control criteria and
   the unruled thresholds. Then a ruled-criteria record bound to that ruling commit, and a fresh
   pre-registration of the expected counts before Phase 37 compares.

Fixed before this discussion and not re-opened. These are the DESIGN-03 rulings, ruling commit R
`01bd6f1720c168d2c11f70d1167d8592062ff710`, recorded verbatim in `34-CHECKPOINT-DESIGN-GATE.md` and
`docs/demo3/DESIGN_RULING_RECORD.json`:
- SEAM = "Admit the seam" (`ADMIT_TEST_ONLY_SEAM`)
- CRITERIA_SOURCE = "Developer-ruled" (`DEVELOPER_RULED_CRITERIA`). Hayes proposals in the design
  record are **not** admitted criteria.
- NO_CRITERION_OUTCOME = "Emit UNSUPPORTED"
- VOCABULARY = "Six-token set" (`SIX_TOKEN_CONTROL_OUTCOMES`)
- PRESENCE_ONLY = "Count them" (`PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW`)
- EMS_ACQUISITION = "Supplied artifact" (consumed by Phase 35)
- CTRL_033 = "By design" (`CTRL_033_UNSUPPORTED_BY_DESIGN`)

The Phase 34 pre-registration `docs/demo3/EXPECTED_COUNTS.json` reads fixture_evaluable 0/21 and
live_reachable 0/21. Seventeen controls read `CRITERION_NOT_DEVELOPER_RULED`. Four read their by-design
reasons: 030 and 052 `OWNER_ISSUED_RECORD_ONLY`, 062 `SHAPE_UNKNOWN`, 075 `EMS_ISSUED_RECORD_ONLY`. All 21
read `EMS_NOT_APPLICABLE_RULE_ABSENT` for live-reachable. That record stays byte-unchanged.

CLAUDE.md § Scope governs unamended: no live run and no live acquisition. Hayes never sets an EMS value.
Certified demo1a/demo1b code, schemas and records, the approved profile, `.gitignore`, `pyproject.toml`
and any `conftest.py` stay byte-stable.

Out of scope: the package schema, the end-to-end run and the replay (Phase 37); the run request (Phase
38); transport and allowlist growth; CTRL-033 rebuild-and-compare.
</domain>

<decisions>
## Implementation Decisions

D36-01..17 come from 17 selections the developer made at the orchestrator's own AskUserQuestion in the
main session on 2026-10-07. Every selection was the option marked "(Recommended)", and the verbatim
selections are in `36-DISCUSSION-LOG.md`. One part was not asked: excluding the four no-criterion rows
in D36-04. That is orchestrator reasoning from the design record, stated so it can be corrected.
Rationale text restates the option as offered; it is not the developer's own words. **These are discussion selections, not the criteria ruling.** The criteria themselves are ruled
only at the D36-01 checkpoint.

### Criteria ruling path
- **D36-01 A blocking criteria checkpoint inside Phase 36.** A `checkpoint:human-verify gate="blocking"`
  task, never auto-approvable, never answered by agent text. It is asked only through the orchestrator's
  own AskUserQuestion in the main session, recorded verbatim (question as asked, options in order,
  selection, free-text notes), and committed alone with an explicit path before any tracking write. The
  executor reaching it halts and returns. The pattern is 34-06 and `34-CHECKPOINT-DESIGN-GATE.md`. A
  partial ruling closes only the items ruled. An "Other" free-text condition is recorded verbatim and
  leaves that item not ruled.
- **D36-02 Per-control items.** One item per control with a proposed criterion: the 17 SEAM-dependent
  rows minus CTRL-033, so 16 controls (009, 010, 011, 012, 013, 014, 015, 017, 018, 019, 020, 021, 022,
  039, 042, 079). Options: admit as proposed / do not admit / not ruling now, plus Other. At most 4 items
  per AskUserQuestion call.
- **D36-03 Thresholds are separate value questions.** REVIEW_COUNT (CTRL-010, CTRL-039), TAG_PATTERN
  (CTRL-013) and SAMPLE_SIZE (CTRL-014) are each asked with concrete value options plus Other. A control
  whose criterion is admitted but whose threshold is unruled stays UNSUPPORTED, under a distinct reason
  (for example `THRESHOLD_NOT_DEVELOPER_RULED`; the planner fixes the spelling). That is 16 + 4 = 20
  items, about 5 calls.
- **D36-04 CTRL-033 is not asked.** It was ruled "By design" and stays UNSUPPORTED. The four
  no-criterion rows (030, 052, 062, 075) are not asked either. They carry recorded unsupported reasons,
  not proposals, and offering them would mean Hayes inventing a criterion.
- **D36-05 Mid-phase placement.** Wave order:
  1. Collectors, the shared comparison engine, the evidence-quality chain, the degraded-input matrix,
     and the seam isolation.
  2. A freeze, then a review packet **built by code** with the questions pinned, as in 34-05.
  3. The blocking checkpoint.
  4. A ruled-criteria record built by code, bound to the ruling commit, and wired into the evaluators,
     as in 34-07.
  5. The new pre-registration.
  The developer rules on machinery that already exists and is tested.
- **D36-06 Re-pre-register after the ruling.** A new record, for example
  `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json`. It is derived by code from the ruled-criteria record,
  bound to the criteria-ruling commit, and committed before Phase 37 begins. The Phase 34
  `EXPECTED_COUNTS.json` is byte-unchanged. Phase 37 compares against both and reports both differences.

### Testing the comparison engine
- **D36-07 Pure comparison kinds, proven with test-only criteria.** FIELD_EQUALS, FIELD_AT_LEAST,
  FIELD_IN_SET, ARTIFACT_PRESENT and TEXT_PATTERN_PRESENT are each a pure function of
  `(observed, criterion)`, following the D35-03 pattern. Tests drive each one with synthetic criteria that
  live **only under `tests/`**. A named sweep proves no synthetic criterion value appears in `src/` or in
  the ruled-criteria record.
- **D36-08 An admitted presence-only control never yields PASS.** For 011, 017, 020, 021, 042 and 079 (and
  033, were it ever admitted), artifact present emits `HUMAN_REVIEW_REQUIRED`. This is the literal reading
  of `PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW`. A named test fails if any presence-only control emits PASS.
  An absent artifact goes through the chain as missing or failing.
- **D36-09 A clean mismatch is FAIL.** A well-formed observation that differs from an admitted, ruled
  FIELD_* expectation yields `FAIL`, with a reason code naming the field and the expected and observed
  values. Degraded inputs never reach the comparison, because the evidence-quality chain stops them
  first.
- **D36-10 "Positive" means PASS.** EVAL-02 asserts that no degraded input yields PASS. The chain stops
  degraded input before any comparison, so HUMAN_REVIEW_REQUIRED on a degraded input is also refused.
  Degraded input yields its evidence-quality outcome or UNSUPPORTED.
- **D36-11 The degraded-input matrix runs twice per control.** Every control runs the six degraded kinds
  under the real ruled-criteria record **and** under a test-only "all admitted" criteria set. A clean-input
  leg under test criteria proves each control *can* reach PASS or HUMAN_REVIEW_REQUIRED, so each refusal
  is load-bearing. Each check gets its own disarm/restore leg. A moved module or an ImportError is not a
  RED (memory: executors substitute ImportError for RED). For the four supplied-artifact classes,
  "tampered" means a digest mismatch against the Phase 35 binding.

### Applicability seam (EVAL-03)
- **D36-12 The seam lives under `tests/` only.** Evaluators take applicability as an argument. On the
  live path it comes from real EMS authority, which refuses all 21 with `EMS_NOT_APPLICABLE_RULE_ABSENT`.
  The test-only supplier is a module under `tests/` and never under `src/`. The named EVAL-03 test walks
  the transitive import closure of every `src/hayes_verify/demo3_*` module and proves none reaches the
  seam. A planted import (the negative control) proves the walk fires.
- **D36-13 Seam values are stamped.** A seam-supplied applicability value carries a closed marker, for
  example `applicability_source: TEST_ONLY_SEAM`. Phase 36 defines the marker and its closed enum in its
  evaluator-output contract. That contract must be able to reject a stamped result where a live result is
  required, and a named test proves the rejection. Phase 37's package schema must refuse it (carried
  forward below).
- **D36-14 Applicability comes first in the chain.** The applicability refusal precedes evidence quality
  and the criterion check. Under real authority every control stops at `EMS_NOT_APPLICABLE_RULE_ABSENT`,
  which agrees with W1-02 and live_reachable 0/21. Only seam-supplied applicability lets a control reach
  the evidence and criterion steps.

### Module shape, inputs, run mode
- **D36-15 Per-control functions over a shared engine.** Each of the 21 controls gets a named collector
  and evaluator in `demo3_*`, named per control as in demo1a (`evaluator_ems_ctrl_009`, …). Each delegates
  to the shared pure comparison kinds and to a shared evidence-quality chain *copied* from
  `demo1a_control_evaluators.py`, never imported from it. Constants equal their own names, and reason
  tuples are derived from the enforced chain.
- **D36-16 Collectors read Phase 35 output only.** Collectors consume only the demo2 per-class status map
  and the observations channel (D35-13), validated against `docs/demo3/ACQUISITION_OUTPUT.schema.json`.
  They never re-acquire and never read raw fixture files. They never parse the opaque supplied-artifact
  bytes of 030, 052, 062 and 075 (D35-05). Those four take their recorded UNSUPPORTED reason after the
  status and digest checks.
- **D36-17 Unattended run, stopping at the checkpoint.** Planning and execution run without stopping, as
  in D35-16 and the 2026-09-17 standing ruling, **except** at:
  - the D36-01 blocking checkpoint
  - any forced change to an existing assertion
  - any edit to a pinned or certified file
  - any Critical review finding, which is gap-closed before close

### Claude's Discretion
- Module names in `demo3_*` (collectors, evaluators and the comparison engine in one module or several),
  the record and schema file names, the test module and function names, and the layout of the tests/-only
  seam and synthetic criteria. New test modules stay outside the `test_demo1a_phase*_governance` glob
  families and are assigned in `tests/suite_shards.json`.
- Exact reason-code spellings: the threshold-unruled code, the mismatch codes, and the seam marker
  constant.
- Concrete value options for each threshold question at D36-03. They must be offered without a
  preference, and every option must be a value the developer could rule, never a recommended one.
- Evidence-quality chain order within a class, following demo1a's documented rationale, with
  applicability first (D36-14).
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Requirements and rulings
- `.planning/REQUIREMENTS.md` — EVAL-01..03; the orchestrator's design decisions (layering, Fork 12
  fixture realism); the out-of-scope table; § Future Requirements (criterion thresholds)
- `.planning/ROADMAP.md` — § Phase 36 (goal, SC1-3); § Phase 37 (what consumes this phase)
- `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-CHECKPOINT-DESIGN-GATE.md`
  — the seven DESIGN-03 rulings, verbatim (never re-rule)
- `docs/demo3/DESIGN_RULING_RECORD.json` — the ruling as a closed record
- `.planning/v5.0-MILESTONE-START-RULINGS.md` — Q2 (21-control profile), Q5 (Hayes never sets EMS values)
- `./CLAUDE.md` — the threat-model rule (every `mitigate` row names its check), § Human checkpoints,
  Environment invariants, § Scope

### Phase 34 design inputs
- `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` (sha256 `275c8f5c…`) and `.md` — per-row slots,
  observation reads, proposed criterion (kind, expected), unruled thresholds, fork dependencies
- `docs/demo3/EXPECTED_COUNTS.json` / `.md` — the Phase 34 pre-registration (0/21); byte-unchanged
- `src/hayes_verify/demo3_support_derivation.py` — the derivation that computes state and reason; the
  new pre-registration (D36-06) is derived the same way
- `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-REVIEW-PACKET.md`
  — how a packet built by code with pinned questions is structured (D36-05)
- `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-05-PLAN.md`,
  `34-06-PLAN.md`, `34-07-PLAN.md`, `34-08-PLAN.md` — the freeze, checkpoint, ruling record and
  pre-registration sequence to copy
- `docs/demo3/FIELD_LENGTH_MEASUREMENT.json` — any new field cap must cite it by a named test (D34-03)

### Phase 35 inputs
- `.planning/phases/35-acquisition-for-the-four-classes/35-CONTEXT.md` — D35-05 (opaque bytes), D35-09/10
  (per-class status map, three non-acquired states), D35-13 (observations channel), D35-15 (network
  sweep over `demo2_*`/`demo3_*`)
- `docs/demo3/ACQUISITION_OUTPUT.schema.json` — the contract collectors consume
- `src/hayes_verify/demo2_evidence_acquisition.py`, `src/hayes_verify/demo2_supplied_artifact_seam.py`

### Research
- `.planning/research/v5.0/SUMMARY.md`, `FEATURES.md` (six-token `CONTROL_OUTCOMES`, the
  developer-ruled criterion table, the two-tier outcome), `PITFALLS.md`

### Pattern sources (copy, do not edit)
- `src/hayes_verify/demo1a_control_evaluators.py` — per-control evaluator naming, evidence-quality chain
  (`_missing_evidence`, `_conflicting_evidence`, `_insufficient_evidence`, `_unsupported_evidence`),
  `EVALUATION_CRITERION_UNDECLARED` fallback; certified, byte-stable
- `src/hayes_verify/demo1a_control_collectors.py` — collector pattern; certified, byte-stable
- `tests/demo3_schema_checks.py` — closed-schema and negative-control helpers

### Pins this phase must not break
- `tests/test_demo3_w1_reach.py` — the live-path EMS-value sweep (the seam and synthetic criteria must
  stay out of the live path)
- `tests/suite_shards.json` and its partition test; the line-length carve-out pin; the credential sweep;
  `test_suite_wide_network_capable_imports_are_confined`; the SEC-23-01 outside-glob tripwire; the D35-15
  network-import sweep
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md`
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `demo1a_control_evaluators.py` (919 lines): 21 `evaluator_ems_ctrl_NNN` functions over a shared
  evidence-quality chain. Today every one falls back to UNSUPPORTED / `EVALUATION_CRITERION_UNDECLARED`.
  This is the shape to copy into demo3, with the comparison step added.
- `demo1a_control_collectors.py` (460 lines): the collector pattern.
- `demo2_evidence_acquisition.py` (1112 lines): the per-class status map and observations producer that
  collectors consume.
- `demo3_support_derivation.py`: a pure module with an import-closure test and a SEC-23-01 row.

### Established Patterns
- Every check has a driving test and a load-bearing disarm/restore leg. An ImportError is not a RED.
- A new `src/hayes_verify` module needs a SEC-23-01 outside-glob pre-registration and an import-closure
  test. Run `tests/test_demo0_*.py` after adding one (the Phase 15 discovery-token collision). Never spell
  a banned discovery token.
- Records are built by code and bound to their ruling commit, and a structural test proves the binding.
  Rulings are committed alone.
- Long pytest runs go to the background, and pass/fail is read from pytest's own summary line. The full
  suite runs as three serial shards.

### Integration Points
- New: `src/hayes_verify/demo3_*` collector, evaluator and comparison modules; a tests/-only applicability
  seam and synthetic criteria; the review packet, checkpoint record, ruled-criteria record (with schema)
  and post-criteria expected counts under `docs/demo3/` and the phase directory; `tests/test_demo3_*`
  modules assigned in `tests/suite_shards.json`.
- Phase 37 consumes the evaluator outputs, the ruled-criteria record and the post-criteria
  pre-registration.
</code_context>

<specifics>
## Specific Ideas

- The comparison step is reachable only for a control that is all of: applicability supplied (by the
  seam, in fixtures), evidence clean, criterion admitted, and threshold ruled where it has one. Each gate
  is a separate code in the chain.
- After the ruling, fixture-evaluable can move from 0 up to 16. Live-reachable stays 0/21 regardless,
  because applicability refuses first (D36-14).
- The degraded-input matrix size is 6 kinds × 21 controls × 2 criteria regimes (D36-11), with a
  disarm/restore leg per check.
</specifics>

<deferred>
## Deferred Ideas

- **Carried to Phase 37:** the new package schema must refuse any control result stamped
  `TEST_ONLY_SEAM` (D36-13), proven by a named test with a negative control. Phase 37 compares against
  both `EXPECTED_COUNTS.json` and the post-criteria pre-registration (D36-06).
- Criterion thresholds the D36-01 checkpoint leaves unruled stay in REQUIREMENTS § Future Requirements.
</deferred>

---

*Phase: 36-collectors-evaluators-21-controls*
*Context gathered: 2026-10-07*
