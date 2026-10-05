# Phase 35: Acquisition for the Four Classes - Context

**Gathered:** 2026-10-05
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 35 delivers (ROADMAP § Phase 35; ACQ-01..05):
1. A typed seam for each of the four classes v4.1 left without one: service (EMS-CTRL-030),
   organizational (EMS-CTRL-052), application (EMS-CTRL-062) and EMS (EMS-CTRL-075). Each seam ingests a
   supplied, digest-bound artifact with provenance, and is proven on recorded fixtures only.
2. A six-class orchestrator in the new `demo2_*` layer. It keeps an unavailable source, an incomplete
   acquisition and missing evidence distinct, refuses evidence stamped with the wrong class, and imports
   no network-capable module.
3. The observations channel and the acquisition output contract that Phase 36 collectors consume.

Fixed before this discussion and not re-opened:
- **DESIGN-03 `EMS_ACQUISITION` = "Supplied artifact"** (ruling commit R
  `01bd6f1720c168d2c11f70d1167d8592062ff710`, `34-CHECKPOINT-DESIGN-GATE.md`; record
  `docs/demo3/DESIGN_RULING_RECORD.json`). The EMS-class seam takes that form and no other. No service
  call and no new egress target.
- **Layering is additive.** `demo1a_evidence_acquisition.py`, `demo1b_evidence_acquisition.py`, all
  certified demo1a modules, demo1a/demo1b schemas, `.gitignore`, `pyproject.toml` and
  `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` stay byte-stable. `git diff --quiet` on the two
  orchestrators exits 0 (SC4). D24-06 ("exactly two classes") stays true for demo1a; ACQ-05 is the
  authority for six classes *inside the new layer only*. If any existing test asserts D24-06 in a way
  that a new module trips, that is a forced assertion change and a developer stop. It is not routed around.
- **No exemplar, no invented shape.** All four rows in the frozen design record (sha256 `275c8f5c…`)
  carry `shape_basis: NO_REAL_EXEMPLAR` and an UNSUPPORTED Hayes proposal (`OWNER_ISSUED_RECORD_ONLY`
  for 030 and 052, `SHAPE_UNKNOWN` for 062, `EMS_ISSUED_RECORD_ONLY` for 075). D34-02 applies: structural
  bounds only, and no measured cap.
- CLAUDE.md § Scope governs v5.0 unamended: no live run, no live acquisition, no credential use. Hayes
  never sets an EMS value (start ruling Q5).
- The other DESIGN-03 rulings (SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY, PRESENCE_ONLY,
  CTRL_033) bind Phase 36 and are not acted on here.

Out of scope: per-control collectors and evaluators, outcome assignment, and criteria (Phase 36); the
package schema and end-to-end run (Phase 37); any live transport or allowlist growth.
</domain>

<decisions>
## Implementation Decisions

All D35-01..16 were selected by the developer at the orchestrator's own AskUserQuestion in the main
session on 2026-10-05 (verbatim selections in `35-DISCUSSION-LOG.md`). Every selection except D35-04
was the option marked "(Recommended)". D35-04 was offered with no recommendation. Rationale text below
restates the option as offered; it is not the developer's own words.

### CTRL-052 evidence-authority disclosure (ACQ-02, SC1)
- **D35-01 Disclose the measured state, never a presumed disagreement.** ACQ-02 and SC1 were written on
  the premise that the catalog and the scope registry disagree for CTRL-052. Phase 34 measured that they
  **agree** at pin `62a8955d…` (row disclosure `EVIDENCE_AUTHORITY_DISAGREEMENT_NOT_REPRODUCED_AT_PIN`;
  `34-02-SUMMARY.md` "Phase 35 ACQ-02 inherits this finding"). The seam output always carries an
  evidence-authority disclosure: the catalog value, the scope-registry value, an `AGREE`/`DISAGREE`
  state, and the premise-not-reproduced code. Today it reads `AGREE`. The class is never remapped. SC1's
  "discloses ... rather than remapping the class" is met by disclosing the measured state.
- **D35-02 The values come from the frozen design record.** The disclosure reads each row's `ems_facts`
  (`catalog_evidence_authority`, `scope_registry_evidence_authority`, `catalog_scope`,
  `scope_registry_scope`, `evidence_authority_agreement`) from
  `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`, passed in as data. The seam does no git read and no
  subprocess, and `demo1a_git_reader` stays off the demo2 import path.
- **D35-03 A pure-function unit test proves the DISAGREE branch.** The disclosure function takes the
  values as arguments, and a named test calls it with differing strings. No fixture and no live-path file
  carries an invented EMS value, so the Phase 34 W1-02 live-path sweep (`HAYES_HYPOTHETICAL_*` and
  similar) stays clean.
- **D35-04 All four seams carry the disclosure.** The same computed catalog/scope disclosure is emitted
  by the 030, 052, 062 and 075 seams, since every row has both fields. This reaches past ACQ-02's
  wording, which names only 052; it was the developer's choice.

### Supplied-artifact shape (ACQ-01..04)
- **D35-05 Content is opaque bytes plus a digest.** A seam never parses artifact content. It recomputes
  sha256 over the supplied bytes and compares it with the supplied digest; a mismatch is refused (SC1).
  The content shape stays unknown, consistent with `NO_REAL_EXEMPLAR` and `SHAPE_UNKNOWN`. No per-class
  content schema is invented.
- **D35-06 Provenance is the six-field record plus a closed issuer block.** The frozen six-field
  `evidence_record` is reused as-is (`evidence_record_id`, `evidence_source_class`, `source` with the
  `fixture:` prefix, `acquisition_method`, `recorded_at_utc`, `content_sha256`). Beside it sits a closed
  provenance block: `issuer` (closed enum; at least `OWNER`, `EMS`, `FIXTURE_SYNTHETIC`), `supplied_by`
  and `original_locator`. A missing or empty provenance field is refused (SC1). The frozen
  `$defs/evidence_record` is not amended.
- **D35-07 Fixtures are inert placeholders for all four classes.** Every fixture's bytes are an explicit
  "synthetic fixture, not an issued record" placeholder with `issuer: FIXTURE_SYNTHETIC`. The fixtures
  prove plumbing only: digest, provenance and class. Owner-issued records (030, 052), the application
  inventory (062) and EMS records (075) are treated alike. No realistic-looking sample document is
  written (Pitfall 3; FEATURES anti-feature: fabricated DR-test and EMS scan records).
- **D35-08 SC2 sweep: issuer plus marker.** One named test walks every fixture in the tree. It asserts:
  no fixture declares `issuer: EMS`; every 075 fixture carries the synthetic marker; and no fixture
  carries EMS-record-like keys (the planner fixes the key list). A planted negative control (a fixture
  with `issuer: EMS`) proves the sweep fires.

### Six-class orchestrator result model (ACQ-05, SC3)
- **D35-09 A per-class status map.** Each of the six classes (`EMS_REPOSITORY_EVIDENCE`,
  `EMS_PLATFORM_EVIDENCE`, and the four new ones) gets its own status. Only run-structural failures
  (target unresolved, profile unusable) refuse the whole run. One unavailable class never hides another
  class's result.
- **D35-10 The three non-acquired states, as defined:**
  - `SOURCE_UNAVAILABLE`: the class's seam raised, or returned no answer.
  - `ACQUISITION_INCOMPLETE`: the seam answered with some artifacts but fewer than the slot's
    `minimum_count`, or it reported declared items it could not read (the analogue of demo1a's
    `missing_paths`, D24-09).
  - `EVIDENCE_MISSING`: the seam answered cleanly with zero artifacts for the class.
  Each has its own named test (SC3), and the planner fixes the exact constant spellings.
- **D35-11 Wrong-class evidence refuses that class.** If a seam returns a record stamped with a class
  other than its own, that class's status becomes a wrong-class refusal and none of its records pass
  downstream. Other classes are unaffected. The class is never remapped (SC3).
- **D35-12 Repository and platform: the existing providers, injected as seams.** The existing demo1a
  fixture repository and platform providers are injected, unchanged, as two of the six zero-argument
  seams. The demo2 orchestrator owns its own check chain, copying demo1a's pattern (first-match chain
  within a class, codes derived from the chain, a zero-argument seam contract, a `__future__`/`typing`
  import closure). It imports neither the demo1a nor the demo1b orchestrator.

### Observations and output contract
- **D35-13 The observations channel is defined in this phase.** An observations mapping sits beside the
  frozen six-field records and is digest-bound to them. It is populated where content is actually read
  (the repository and platform providers). For the four new classes it carries only an opaque-artifact
  reference (record id plus digest), because their content is not parsed (D35-05). Phase 36 collectors
  consume it unchanged.
- **D35-14 The output contract is a closed JSON schema.** A sibling schema under `docs/demo3/` has
  `additionalProperties: false`, closed enums for class, status and issuer, and negative controls,
  following the Phase 34 pattern (`demo3_schema_checks`). Every field cap cites
  `docs/demo3/FIELD_LENGTH_MEASUREMENT.json` by a named test. A field with no exemplar gets a structural
  bound only, and is listed as such (D34-02, D34-03).
- **D35-15 One network-import sweep covers every `demo2_*` and `demo3_*` module.** A named test walks
  the transitive import closure of every `src/hayes_verify/demo2_*` and `demo3_*` module and refuses
  `urllib`, `http`, `socket`, `subprocess` and `ssl` (and anything transitively reaching them). A planted
  negative control proves it fires. This satisfies SC4 and closes carried debt CR34-05
  (`34-REVIEW-DISPOSITION.md`).

### Run mode
- **D35-16 Unattended to phase close.** Planning and execution run without stopping, per the
  2026-09-17 standing ruling. Developer-decision stops still stop: a forced change to an existing
  assertion, an edit to a pinned or certified file, and any Critical review finding (gap-closed before
  close).

### Claude's Discretion
- Module names in the `demo2_*` layer (one orchestrator, four class seams or one parametrised seam
  module), the schema file name, test module and function names, and the fixture directory layout. New
  test modules stay outside the `test_demo1a_phase*_governance` glob families and are assigned in
  `tests/suite_shards.json`.
- Exact status, refusal and disclosure constant spellings, the full `issuer` enum (it must include
  `FIXTURE_SYNTHETIC`, `OWNER` and `EMS`), and the EMS-record-like key list for the D35-08 sweep.
- Order of checks inside a class chain, following demo1a's documented ordering rationale.
- Whether the four new-class seams share one implementation, parametrised by class and slot.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Requirements and rulings
- `.planning/REQUIREMENTS.md` — ACQ-01..05; design decisions; out-of-scope table
- `.planning/ROADMAP.md` — § Phase 35 (goal, success criteria 1-4); § Phase 36 (what consumes this
  phase's observations)
- `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-CHECKPOINT-DESIGN-GATE.md`
  — § EMS_ACQUISITION, ruled "Supplied artifact" (verbatim; never re-rule)
- `docs/demo3/DESIGN_RULING_RECORD.json` — the ruling as a closed record
- `.planning/v5.0-MILESTONE-START-RULINGS.md` — Q2 (21-control profile), Q5 (Hayes never sets EMS values)
- `./CLAUDE.md` — threat-model rule (every `mitigate` row names its check); Environment invariants;
  § Scope

### Phase 34 inputs
- `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` (sha256 `275c8f5c…`) — rows EMS-CTRL-030/052/062/075:
  `evidence_class`, `slots` (slot id, `minimum_count`, `SUPPLIED_DIGEST_BOUND_ARTIFACT`,
  `NO_REAL_EXEMPLAR`), `ems_facts`, the 052 disclosure
- `docs/demo3/FIELD_LENGTH_MEASUREMENT.json` — caps must cite it by test (D34-03)
- `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-02-SUMMARY.md`
  — the 052 agreement finding that ACQ-02 inherits
- `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-REVIEW-DISPOSITION.md`
  — carried debt; CR34-05 is closed here by D35-15
- `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-CONTEXT.md` —
  D34-02, D34-03, D34-19 (the live-path EMS-value sweep that new fixtures must pass)

### Research
- `.planning/research/v5.0/SUMMARY.md` — Fork 5 (D24-06 kept by not editing demo1a), Fork 6 (no network
  import), Fork 8 (EMS class), Fork 10 (observations beside records), Fork 12 (fixture realism)
- `.planning/research/v5.0/ARCHITECTURE.md` — `demo2_evidence_acquisition.py` six-class pattern copy;
  observations channel
- `.planning/research/v5.0/PITFALLS.md` — Pitfalls 3, 7, 9, 15

### Pattern sources (copy, do not edit)
- `src/hayes_verify/demo1a_evidence_acquisition.py` — first-match chain, codes derived from the chain,
  zero-argument seams, `missing_paths` carried as a disclosure, import closure `__future__`/`typing`
- `tests/test_demo1a_evidence_acquisition.py` — import-closure, zero-argument-seam and load-bearing
  (firing-leg) test patterns
- `src/hayes_verify/demo1a_repository_evidence_provider.py`,
  `src/hayes_verify/demo1a_platform_evidence_provider.py` — injected unchanged as two seams (D35-12)
- `tests/demo3_schema_checks.py` — closed-schema and negative-control helpers from Phase 34

### Pins this phase must not break
- `git diff --quiet` on `src/hayes_verify/demo1a_evidence_acquisition.py` and
  `src/hayes_verify/demo1b_evidence_acquisition.py` (SC4)
- `tests/test_aa4_run_record_sink.py` (`evidence/` digest-pinned); `tests/test_demo1a_reconciliation.py`
  (`.gitignore`)
- `tests/suite_shards.json` and its partition test; the line-length carve-out pin; the credential
  sweep; `test_suite_wide_network_capable_imports_are_confined`; the SEC-23-01 outside-glob tripwire
- `tests/test_demo3_w1_reach.py` — the live-path EMS-value sweep
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md`
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `demo1a_evidence_acquisition.py`: the orchestrator pattern to copy. Note that it refuses the *whole*
  acquisition at the first failure; D35-09 moves that to per-class granularity in demo2.
- `demo1a_repository_evidence_provider.py` / `demo1a_platform_evidence_provider.py`: fixture providers
  for the two existing classes, injected unchanged (D35-12). Both are certified and must not be edited.
- `tests/demo3_schema_checks.py`, `tests/demo3_field_measurement.py`: closed-schema and cap-pinning
  helpers.
- `src/hayes_verify/demo3_support_derivation.py`: pure-module precedent (import-closure test, SEC-23-01
  row).

### Established Patterns
- Constants equal their own names, and refusal-code tuples are derived from the enforced chain, never a
  second literal.
- Every check has a driving test and a load-bearing (disarm and restore) firing leg. An ImportError is
  not a RED.
- A new `src/hayes_verify` module needs a SEC-23-01 outside-glob pre-registration and an import-closure
  test. Run `tests/test_demo0_*.py` after adding it (Phase 15 discovery-token collision). Never spell a
  banned discovery token; demo1a uses "acquire" for exactly this reason.
- Long pytest runs go to the background. Read pytest's own summary line. The full suite is three serial
  shards.

### Integration Points
- New: `src/hayes_verify/demo2_*` modules (orchestrator and class seams), the acquisition output schema
  under `docs/demo3/`, fixture corpora for the four classes, `tests/test_demo2_*` modules assigned in
  `tests/suite_shards.json`.
- Phase 36 collectors consume the per-class status map and the observations channel (D35-13).
- Possible additive rows in `tests/test_demo1a_profile_boundaries.py` (routing exemptions) and the
  SEC-23-01 outside-glob list. Additive only; any forced edit to an existing assertion is a stop.
</code_context>

<specifics>
## Specific Ideas

- The disclosure's expected value today is `AGREE` for all four rows (every row's
  `evidence_authority_agreement` is `AGREE` at the pin). The disclosure is computed from the row, never
  hard-coded.
- Every new-class slot has `minimum_count` 1 (`DECLARED`), so for these classes `ACQUISITION_INCOMPLETE`
  arises mainly from declared-but-unreadable items. Its test still has to show it distinct from
  `EVIDENCE_MISSING`.
- The fixtures prove plumbing, not evidence. Nothing in this phase moves any control off its
  UNSUPPORTED proposal.
</specifics>

<deferred>
## Deferred Ideas

None. The discussion stayed within phase scope.
</deferred>

---

*Phase: 35-acquisition-for-the-four-classes*
*Context gathered: 2026-10-05*
