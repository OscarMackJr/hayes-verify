# Phase 37: Fixture End-to-End Package - Context

**Gathered:** 2026-10-08
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 37 delivers (ROADMAP § Phase 37; EVAL-04):
1. One fixture entry that runs all 21 approved-profile controls through the Phase 35 acquisition and the
   Phase 36 collectors and evaluators, and writes a package valid under a **new sibling package schema**.
2. A replay proof: a second run reproduces the package byte for byte.
3. A committed comparison record: the support matrix derived from the run, set against the pre-registered
   counts, with the actual figures stated and any difference reported. No aggregate score and no compliance
   claim.

Fixed before this discussion and not re-opened:
- **The package schema refuses any result stamped `TEST_ONLY_SEAM`** (D36-13; carried obligations T-36-48
  and T-36-89), proven by a named test with a negative control.
- **The comparison is made against both pre-registrations** (D36-06): `docs/demo3/EXPECTED_COUNTS.json`
  (Phase 34: fixture_evaluable 0/21, live_reachable 0/21; sha256 `ae2c49c0…`) and
  `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json` (Phase 36: fixture_evaluable 16/21, live_reachable 0/21;
  sha256 `8c42d504…`). Both stay byte-unchanged.
- The DESIGN-03 rulings (R `01bd6f1720c168d2c11f70d1167d8592062ff710`) and the D36-01 criteria rulings
  (R `268fca792c965df699d1f0ba7608faec8b421757`). Never re-rule, rewrite or re-verify either record.
- Layering is additive. `schemas/demo1a_assessment_package.schema.json` (sha256 `a83d07fa…`) and
  `schemas/demo1b_live_assessment_package.schema.json` (sha256 `376e1d37…`) stay byte-unchanged (SC1), as
  do all certified demo1a/demo1b code and records, the approved profile, `.gitignore`, `pyproject.toml` and
  any `conftest.py`. No dependency, no network-capable import, no allowlist growth.
- Two counts, never the bare word "supported". Hayes never sets an EMS value (start ruling Q5).
- CLAUDE.md § Scope governs unamended: no live run, no live acquisition, no credential use.

Out of scope: the run-authorization request, the draft Scope amendment and the GATE-02 checkpoint (Phase
38); any live transport; any new criterion or threshold; CTRL-033 rebuild-and-compare.
</domain>

<decisions>
## Implementation Decisions

D37-01..16 come from 16 selections the developer made at the orchestrator's own AskUserQuestion in the
main session on 2026-10-08. Every selection was the option marked "(Recommended)"; the verbatim selections
are in `37-DISCUSSION-LOG.md`. Rationale text restates the option as offered; it is not the developer's own
words. Two items were not asked and are orchestrator reasoning, stated so they can be corrected: the
research flag under D37-12 and the run-mode carry-forward in D37-17.

### Seam vs the package
- **D37-01 Two runs, one package.** The same entry runs twice over the same clean fixture. The run under
  real EMS authority is sealed as **the package**. The run under the test-only applicability seam, driven
  only from `tests/`, produces a **separate artifact** that is marked test-only and is never called a
  package. Both feed the comparison.
- **D37-02 A src entry with applicability injected.** A new `src/hayes_verify/demo3_*` entry module takes
  applicability records as an argument. The live path passes real EMS authority; only tests pass seam
  records. The EVAL-03 import-closure sweep (`tests/test_demo3_seam_isolation.py`) is extended to the new
  module, so the seam run exists only when a test supplies it. One code path serves both runs.
- **D37-03 Separate schemas, each refusing the other.** The seam artifact has its own closed schema: a
  const record kind, a const test-only statement, and every result required to carry `TEST_ONLY_SEAM`. The
  package schema admits `EMS_AUTHORITY` or null only. Named tests show each schema rejects the other's
  document, with a negative control in each direction.
- **D37-04 A clean fixture, plus one mismatch fixture.** The compared runs use the clean fixture. A second
  recorded fixture, well-formed but non-conforming, is run through the same entry under the seam to show
  that `FAIL` is reachable end to end. It is reported beside the comparison and does not enter the counts.
  Degraded kinds stay proven per control by the Phase 36 matrix and are not repeated here.

### Package contents and carried debt
- **D37-05 Results plus evidence references.** Per control the package holds the evaluator result (outcome,
  reason, applicability source, mismatch detail) and the ids and digests of the evidence records it cites.
  Collector bundles and raw observations are **not** persisted, so control 014's out-of-sample values
  (36-17 "For Phase 37") and the opaque supplied-artifact bytes of 030, 052, 062 and 075 never enter it.
- **D37-06 The entry enforces the slot-naming contract.** Before collection the entry verifies that every
  repository and platform record's `source` names exactly one design slot (one slot-id segment after
  `fixture:`, case-insensitive; 36-14), and refuses the run with a named code otherwise. A named test with
  a disarm and restore leg proves the check fires. This turns accepted row T-36-115 into an enforced check.
- **D37-07 CR36-W1..W4 are closed first.** An opening plan fixes all four Phase 36 close-review warnings
  RED-first and additively, before the entry reads the criteria record or the post-criteria counts. The
  committed records at R and their digests stay byte-unchanged. A forced change to an existing assertion is
  a developer stop.
- **D37-08 Full input bindings and a fixture statement.** The package carries closed fields binding it to
  the sha256 of the design record, the criteria ruling record, both ruling commits, the EMS pin and the
  fixture corpus digest. It also carries a const statement that it is a fixture run, not a live assessment,
  with no aggregate score and no compliance claim. A named test recomputes every digest from the committed
  files.

### Replay rule and location
- **D37-09 Literal bytes, no volatile fields.** The package has no wall-clock field and no run-root field.
  Any instant comes from the fixture, and the output path is not recorded inside the package. Two runs into
  different directories produce identical file bytes and an identical sha256. There is no strip step and no
  volatile-pointer allowlist (research Pitfall 17). demo1a's `packages_agree_except_volatile` is not used.
- **D37-10 The second run is a fresh process.** The replay test runs the entry again in a separate
  interpreter process from the same fixture inputs into a different directory, and compares raw file bytes.
  The seam artifact gets the same test. Each child process is the venv interpreter, never bare `python`.
- **D37-11 Committed goldens under `docs/demo3/`, rebuilt by test.** The package and the seam artifact are
  committed as new files under `docs/demo3/`. A named test runs the entry into `tmp_path` and requires the
  fresh bytes to equal the committed bytes. Phase 38 cites their sha256. Nothing is written under
  `evidence/` (digest-pinned) or `generated/` (ignored).
- **D37-12 A module command with confined output.** The entry is started as
  `./.venv/Scripts/python.exe -m ...`, taking a fixture directory and an output directory. It wires only
  fixture providers and refuses to write under `evidence/`, `generated/` or outside the given root. Real EMS
  authority is the only applicability the command can supply. The comparison record names the exact command
  that produced the goldens.
  - **Research flag (not asked; orchestrator reasoning).** Real EMS applicability is read today through
    `demo1a_applicability_resolution` and the git reader, which uses a subprocess. The D35-15 sweep forbids
    `subprocess` in every `demo3_*` import closure. The researcher must establish how the command obtains
    real applicability without breaking that sweep or EVAL-03, for example a launcher outside the
    `demo3_*` closure that resolves applicability and passes it in. If no additive route exists, that is a
    developer stop; the sweep is not loosened.

### Comparison and differences
- **D37-13 The matrix is derived from the sealed outputs, by code.** A pure function reads the committed
  package and seam artifact. `live_reachable` counts a control whose package result got past applicability
  under EMS authority. `fixture_evaluable` counts a control whose seam result reached `PASS`, `FAIL` or
  `HUMAN_REVIEW_REQUIRED` on the clean fixture. Each control's state and reason code come from its own
  result. Nothing is re-derived from the design rows, so the comparison is observation against expectation
  and never the derivation against itself.
- **D37-14 A difference stops for the developer.** Execution halts at the first difference from the
  post-criteria pre-registration: a count, or any one control's state or reason. The orchestrator reports
  the observed and expected values and asks whether to record it as found or investigate a defect. Nothing
  is adjusted to make figures agree, and neither pre-registration is edited. The known difference from the
  Phase 34 record (fixture_evaluable 0 to 16) is expected and is reported without stopping.
- **D37-15 The record is JSON with a closed schema and a rendered `.md`.** It is built by code under
  `docs/demo3/`. Per control it holds the pre-registered and observed state and reason for both counts and
  an `AGREE` or `DIFFER` mark. It also holds the four count pairs, the digests of both pre-registrations,
  the package and the seam artifact, and a const statement that it is a measurement on fixtures with no
  aggregate score and no compliance claim. A sweep test refuses score and compliance wording.
- **D37-16 Limitations are a closed, pinned list in the record.** At least:
  - the fixture figures say nothing about real reply shapes for control 079 (`files.security`) and control
    013 (`conditions` on the rulesets list);
  - the fixtures for 030, 052, 062 and 075 are synthetic placeholders;
  - `fixture_evaluable` depends on the test-only seam.
  A named test pins the list, so Phase 38's packet carries the limitations unchanged.

### Run mode
- **D37-17 Unattended, with the standing stops (carried from D35-16 and D36-17; not re-asked).** Planning
  and execution run without stopping except at:
  - any difference from the post-criteria pre-registration (D37-14)
  - any forced change to an existing assertion
  - any edit to a pinned or certified file
  - any Critical review finding, which is gap-closed before close

### Claude's Discretion
- Module, schema, record and golden file names; test module and function names; the fixture directory
  layout. New test modules stay outside the `test_demo1a_phase*_governance` glob families and are assigned
  in `tests/suite_shards.json`.
- Exact constant spellings: the seam artifact's record kind, the slot-naming refusal code, the limitation
  codes, and the `AGREE`/`DIFFER` marks.
- Whether the package is sealed by importing the certified `demo1a_assessment_package_writer.seal_package`
  or by a copied writer in the new layer, provided no certified file is edited and the import closure
  passes the D35-15 sweep.
- The reason code a control carries in the matrix where its result has more than one candidate code,
  provided the rule is one function and is tested.
- How new test time is placed across the three shards. All three are already over the 3600 s re-sharding
  threshold; that threshold decision stays open with the developer and is not settled here.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Requirements and rulings
- `.planning/REQUIREMENTS.md` — EVAL-04; the orchestrator's design decisions (layering, fixture realism);
  the out-of-scope table
- `.planning/ROADMAP.md` — § Phase 37 (goal, SC1-3); § Phase 38 (the review packet carries Phase 37's
  figures unchanged)
- `.planning/v5.0-MILESTONE-START-RULINGS.md` — Q2, Q4, Q5
- `.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/34-CHECKPOINT-DESIGN-GATE.md`
  — the seven DESIGN-03 rulings, verbatim (never re-rule)
- `.planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md` — the D36-01
  criteria rulings, verbatim (never re-rule)
- `./CLAUDE.md` — the threat-model rule (every `mitigate` row names its check), § Human checkpoints,
  Environment invariants, § Scope

### Records this phase reads (all byte-unchanged)
- `docs/demo3/EXPECTED_COUNTS.json` / `.md` — the Phase 34 pre-registration
- `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json` / `.md` / `.schema.json` — the Phase 36 pre-registration
  the run is compared against; states that it is an expectation and not a measurement
- `docs/demo3/CRITERIA_RULING_RECORD.json` (sha256 `91659fae…`) — the criteria the evaluators run under
- `docs/demo3/DESIGN_RULING_RECORD.json`, `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` (sha256
  `275c8f5c…`) — slots, classes and the binding inputs for D37-06 and D37-08
- `docs/demo3/EVALUATOR_OUTPUT.schema.json` (sha256 `5320c2d8…`) — the `fixture_result` and `live_result`
  variants; the new schemas build on these shapes
- `docs/demo3/ACQUISITION_OUTPUT.schema.json` — the acquisition contract the collectors consume
- `docs/demo3/FIELD_LENGTH_MEASUREMENT.json` — every new field cap must cite it by a named test (D34-03)

### Phase 36 hand-offs addressed to this phase
- `.planning/phases/36-collectors-evaluators-21-controls/36-CONTEXT.md` — D36-06, D36-13, D36-14 and
  § Deferred
- `.planning/phases/36-collectors-evaluators-21-controls/36-REVIEW.md` — CR36-W1..W4 (closed first, D37-07)
  and CR36-I1..I4
- `.planning/phases/36-collectors-evaluators-21-controls/36-14-SUMMARY.md` — the `source` slot-naming input
  contract (T-36-115)
- `.planning/phases/36-collectors-evaluators-21-controls/36-17-SUMMARY.md` § For Phase 37 — control 014's
  bundle holds out-of-sample values
- `.planning/phases/36-collectors-evaluators-21-controls/36-13-SUMMARY.md` — the unverified 079 and 013
  reply shapes
- `.planning/phases/36-collectors-evaluators-21-controls/36-11-SUMMARY.md` § Dependency;
  `.planning/phases/36-collectors-evaluators-21-controls/36-SECURITY.md` — T-36-48 and T-36-89 are Phase 37
  preconditions
- `.planning/phases/36-collectors-evaluators-21-controls/36-EXECUTION-RULINGS.md` — R36-E7: schema-weakening
  REDs are done in memory, never by editing the schema file on disk

### Research
- `.planning/research/v5.0/SUMMARY.md` — Fork 10, build step 6 (entry and replay)
- `.planning/research/v5.0/ARCHITECTURE.md` — the third sibling package schema; the fixture entry
- `.planning/research/v5.0/PITFALLS.md` — Pitfall 3 (fixtures shaped to fit), Pitfall 10, Pitfall 17
  (replay contract drift, volatile pointers, goldens in new files)

### Pattern sources (copy or call, never edit)
- `src/hayes_verify/demo1a_run_entrypoint.py` — the entry and pipeline shape; certified
- `src/hayes_verify/demo1a_assessment_package_writer.py` — `seal_package`, path confinement and atomic
  write; certified
- `schemas/demo1a_assessment_package.schema.json`, `schemas/demo1b_live_assessment_package.schema.json` —
  the two existing package schemas; byte-unchanged
- `tests/test_demo1a_run_entrypoint.py`, `tests/test_demo1b_live_package_replay.py` — determinism, replay
  and child-process test patterns
- `tests/demo3_schema_checks.py`, `tests/demo3_evaluator_output_builder.py`,
  `tests/demo3_post_criteria_builder.py` — closed-schema, builder and record-by-code patterns

### Pins this phase must not break
- `tests/test_demo3_seam_isolation.py` (EVAL-03), `tests/test_demo2_layer_confinement.py` (the D35-15
  network sweep over `demo2_*` and `demo3_*`), `tests/test_demo3_w1_reach.py` (the live-path EMS-value sweep)
- `tests/test_demo3_layer_hygiene.py`, `tests/test_demo3_module_surface.py`,
  `tests/test_demo1a_profile_boundaries.py`
- `tests/suite_shards.json` and its partition test; the line-length carve-out pin; the credential sweep;
  `test_suite_wide_network_capable_imports_are_confined`; the SEC-23-01 outside-glob tripwire
- `tests/test_aa4_run_record_sink.py` (`evidence/` digest-pinned); `tests/test_demo1a_reconciliation.py`
  (`.gitignore`)
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md`
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `demo2_evidence_acquisition.acquire_six_class_evidence` — the six-class acquisition the entry calls;
  `observation_binding_problems` checks the observations binding.
- `demo3_control_collectors.collect_every_control(acquisition_output, observed_content)` — the 21 bundles.
- `demo3_control_evaluators.evaluate_every_control(bundles, applicability_records, criteria)` — the 21
  wrappers in binding order, each with `control_id`, `control_result`, `unresolved_condition`,
  `applicability_source`, `mismatch_detail` and `input_problem`. It never raises. Applicability is already
  an argument, which is what D37-02 relies on.
- `demo3_support_derivation.py` — the Phase 34 derivation; its state and reason vocabulary is what the
  observed matrix must be comparable with. It is not the source of the observed figures (D37-13).
- `tests/demo3_applicability_seam.py` — `seam_applicability_records`, `ems_authority_records`; tests-only.
- `tests/demo3_fixture_content.py`, `tests/demo2_fixture_corpus.py`, `tests/fixtures/demo2/` — the clean
  fixture content already used by Phase 36. On it the seam regime reads 10 PASS, 6 HUMAN_REVIEW_REQUIRED and
  5 UNSUPPORTED (36-02).

### Established Patterns
- Records and schemas are built by code. A committed file must equal its builder's output, proven by a
  rebuild test. A `.md` view comes from one renderer with a view check.
- Every check has a driving test and a load-bearing disarm and restore leg. A moved module or an
  ImportError is not a RED. Schema-weakening REDs are done in memory (R36-E7).
- A new `src/hayes_verify` module needs a SEC-23-01 outside-glob pre-registration and an import-closure
  test. Run `tests/test_demo0_*.py` after adding one (the Phase 15 discovery-token collision).
- Constants equal their own names; refusal-code tuples are derived from the enforced chain.
- Long pytest runs go to the background and pass/fail is read from pytest's own summary line. The full
  suite runs as three serial shards. No `--basetemp` inside the repository.

### Integration Points
- New: one `src/hayes_verify/demo3_*` entry module (and, if the research flag requires it, a launcher
  outside the `demo3_*` closure); the package schema, the seam-artifact schema, the comparison record with
  its schema and `.md`, and the two goldens under `docs/demo3/` (or `schemas/` for the package schema, the
  planner's choice); a mismatch fixture; `tests/test_demo3_*` modules assigned in `tests/suite_shards.json`.
- Phase 38 consumes the comparison record's figures, its limitation list, and the sha256 of the two goldens.
</code_context>

<specifics>
## Specific Ideas

- Expected observed figures, stated as an expectation and never as a target: the package reads 21 of 21
  `EMS_NOT_APPLICABLE_RULE_ABSENT` under real authority (live_reachable 0/21). The seam artifact on the
  clean fixture reads 16 evaluable (10 PASS, 6 HUMAN_REVIEW_REQUIRED) and 5 UNSUPPORTED (033, 030, 052, 062,
  075). Any departure is a D37-14 stop, never a fixture or code adjustment.
- The orchestrator should measure these figures itself from the committed tree before dispatching the
  executor, so the executor's result is checked against an independent figure.
- The mismatch fixture exists so the end-to-end path is not proven only on content shaped to pass.
</specifics>

<deferred>
## Deferred Ideas

- **Carried to Phase 38:** the run request should state that a real acquisition must meet the `source`
  slot-naming rule, and should carry the D37-16 limitation list unchanged.
- **Open with the developer, not settled here:** the 3600 s re-sharding threshold, exceeded by all three
  shards since Phase 36.
- Carried Info findings from Phase 36 (PG-IN-01..06, PG2-IN-01..08, PG3-IN-01..03, CR36-I1..I4) and
  accepted residual T-36-182 stay disclosed debt. Only CR36-W1..W4 are closed here.
</deferred>

---

*Phase: 37-fixture-end-to-end-package*
*Context gathered: 2026-10-08*
