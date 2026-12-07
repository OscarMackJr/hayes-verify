# v7.0 DEMO-5 Report Contract -- codebase research

**Researched:** 2026-12-06, by one codebase researcher (start ruling Q6: "One focused codebase research").
**Scope:** this repository and the v6.7 sealed run store, both read-only. No web research.
**Status:** agent-written. Nothing in this file is a ruling. Items marked **NEEDS RULING** are questions for the developer.

**Store read.** `C:/temp/v67-run/store/runs/SVC-51a5...3833/`: `package.json`, `manifest.json`, `terminal.json` and `events/0001..0007`.
**Retained set read.** The run's retained set at `C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c/`, read for
keys and counts only. The store alone cannot answer Q4 and Q5, so the set had to be read. It sits outside the store
directory that the brief named. Treat this as a disclosed widening of the read scope.

Only shapes, keys, counts, short codes and digest prefixes from those files are quoted here. No store byte was
copied into the repository.

---

## 0. Headline findings

1. **The v6.7 "live" run rests mostly on synthetic evidence. This has not been disclosed anywhere I could find.**
   - **The counts.** Of the 24 evidence records the package cites, 3 came from the RiskMVP fetch:
     - EV-0017 (EMS-CTRL-033), EV-0019 (EMS-CTRL-039) and EV-0020 (EMS-CTRL-042);
     - each is a `RETAINED_GITHUB_RESPONSE` in the retained index;
     - each has a `fixture:retained/...` source in the materialised manifest.
   - **The other 21** are `FIXTURE_SUPPLIED`:
     - 17 are `fixture:synthetic/...` records from `tests/demo3_run_fixtures/clean/manifest.json`, for example
       `{"enforce_admins": {"enabled": true}}` and `* @fixture-owner`;
     - 4 are the supplied placeholders of 030/052/062/075.
   - **Effect on outcomes.**
     - Nine of the ten PASS outcomes rest only on synthetic records: 009, 010, 012, 013, 014, 015, 018, 019 and 022.
     - All five HUMAN_REVIEW_REQUIRED outcomes rest only on synthetic records: 011, 017, 020, 021 and 079.
     - Only 039 (PASS, citing one synthetic and one retained record) and 042 (FAIL) carry any target material.
     - 033 is target material, but it is UNSUPPORTED by design.
   - **What was disclosed.** v6.6 Q6 told the developer that only the four supplied controls were synthetic ("because
     their evidence class isn't GitHub"; `.planning/v6.6-MILESTONE-START-RULINGS.md:76-82`). The terminal record
     labels only those four. `74-OUTCOME.md` says nothing about the other 17.
   - **This is the most important input to DEMO-5.** A report that shows "EMS-CTRL-009 PASS" for RiskMVP would display
     a conclusion about a synthetic fixture as if it were about the target. See §3 and §5.
2. **Nothing in the manifest, terminal record or events says "live".**
   - The only run-level discriminator is `manifest.retained_set_sha256`: null for a fixture-only run, 64-hex when a
     retained set was bound. The code defines its origin label `RETAINED_GITHUB_RESPONSE` as never meaning
     "obtained from GitHub".
   - The terminal record also carries the fixture sentence, as `known_limitations[0]`, so "take it from the terminal
     record, not from `fixture_statement`" (Q5 summary) does not by itself escape that sentence.
   - The honest label is per evidence record and per control, not per run. See §3.
3. **Changing `fixture_statement` would make the one real sealed run fail its own verifier.**
   - `run_service_terminal._scalars_ok` requires `known_limitations == list(KNOWN_LIMITATIONS)`
     (`src/hayes_verify/run_service_terminal.py:441`).
   - The constant also sits in a byte-pinned, never-edited module, three schema `const`s, five goldens and builders,
     and four test files.
   - Deriving the label in a new report module costs nothing in pinned code. See §3.4.
4. **"Approved semantics" exist for the outcome tokens, but not for the roadmap's six categories.**
   - The tokens have developer-ruled meanings: v4.0 RESULT-01..05, and the Phase 34 design ruling forks VOCABULARY,
     PRESENCE_ONLY, NO_CRITERION_OUTCOME and CTRL_033.
   - The words unassessed, unsupported, unresolved, blocked, failed and compliant have no ruled definition anywhere.
   - Two existing ruled sets collide with the roadmap:
     - D21-04 already defines "unresolved" as UNSUPPORTED ∪ HUMAN_REVIEW_REQUIRED ∪ AUTHORITY_GAP;
     - RESULT-03's `SUCCESS_SHAPED_WORDS` lists COMPLIANT as a word that may never appear in a run status.
   - The mapping in §1.3 therefore needs a ruling.

---

## 1. Outcome, state and reason vocabularies

### 1.1 Where each vocabulary is defined

| Field (location in record) | Values | Defined at | Reachable in a DEMO-3 run-service package? |
|---|---|---|---|
| `control_result.outcome` | PASS, FAIL, UNSUPPORTED, HUMAN_REVIEW_REQUIRED, AUTHORITY_GAP, NOT_APPLICABLE | Enum `$defs/control_outcome` in `docs/demo3/EVALUATOR_OUTPUT.schema.json:69`; tokens in `src/hayes_verify/demo3_control_evaluators.py:48-53` (`STOP_OUTCOME = "UNSUPPORTED"`); same six in `schemas/demo1a_assessment_package.schema.json` and `src/hayes_verify/demo1a_contracts.py` | **Four only.** PASS, FAIL, HUMAN_REVIEW_REQUIRED and UNSUPPORTED. Every stop emits UNSUPPORTED (`demo3_control_evaluators.py:793,796,1004,1023,1030`); the verdict map emits PASS, FAIL and HRR (`:706-718`). `tests/test_demo3_module_surface.py:497` `test_every_emitted_outcome_is_a_chain_stop_or_the_verdict_mapping` enforces this. AUTHORITY_GAP and NOT_APPLICABLE are schema-legal but never emitted. |
| `control_result` = null | -- | `fixture_result` in `EVALUATOR_OUTPUT.schema.json` | Yes, with `input_problem = EVIDENCE_BUNDLE_MALFORMED` (`demo3_control_evaluators.py:1019`) |
| `evaluator_output.input_problem` | null, EVIDENCE_BUNDLE_MALFORMED | Schema `fixture_result` and `live_result`; `demo3_control_evaluators.py:142` | Yes |
| `evaluator_output.applicability_source` | null, EMS_AUTHORITY, TEST_ONLY_SEAM (`live_result` admits EMS_AUTHORITY only) | Schema `$defs/fixture_result` and `$defs/live_result`; `demo3_control_evaluators.py:64-65` | Yes. The v6.7 package has EMS_AUTHORITY ×21. TEST_ONLY_SEAM yields the test-only artifact kind, not a package (`demo3_fixture_run.py:1-9`). |
| `evaluator_output.unresolved_condition` | null or {condition_code, control_id, detail} | Schema `$defs/unresolved_condition`; built at `demo3_control_evaluators.py:955-958` | Set exactly when outcome ∈ {UNSUPPORTED, HRR} (`:968`). Its `condition_code` is the first condition code. |
| `evaluator_output.mismatch_detail` | null or {read, expected, observed} | Schema `$defs/mismatch_detail`; `demo3_control_evaluators.py:775-785` | FAIL only. File text is carried as `sha256:<hex>`, never as text (`:761-770`, R36-E6, R36-E9). |
| `control_result.authority_gap_reason` | EVIDENCE_AUTHORITY_MISSING, EVIDENCE_AUTHORITY_SOURCES_DISAGREE, EVIDENCE_AUTHORITY_CANDIDATE_ONLY | Enum `EVALUATOR_OUTPUT.schema.json:24` (D21-03) | Never; DEMO-3 always writes null (`demo3_control_evaluators.py:950`) |
| `rationale.condition_codes` | Gate 1: APPLICABILITY_RECORD_ABSENT, APPLICABILITY_RECORD_MALFORMED, APPLICABILITY_SOURCE_UNSTAMPED, EVALUATOR_NOT_INVOKED (+ the applicability record's own `code`, e.g. EMS_NOT_APPLICABLE_RULE_ABSENT). Gate 2: EVIDENCE_UNSUPPORTED, EVIDENCE_TAMPERED, EVIDENCE_MISSING, EVIDENCE_CONFLICTING, EVIDENCE_MALFORMED, EVIDENCE_INSUFFICIENT. Gate 3: OWNER_ISSUED_RECORD_ONLY, SHAPE_UNKNOWN, EMS_ISSUED_RECORD_ONLY, CTRL_033_UNSUPPORTED_BY_DESIGN_RULED, CRITERIA_MALFORMED, CRITERION_NOT_ADMITTED, CRITERION_NOT_DEVELOPER_RULED, THRESHOLD_/PATTERN_/READING_NOT_DEVELOPER_RULED. Gate 4: CRITERION_MATCHED, FIELD_VALUE_MISMATCH, PRESENCE_OBSERVED_HUMAN_REVIEW, ARTIFACT_NOT_OBSERVED, COMPARISON_NOT_COMPARABLE. Binding: EVALUATOR_BINDING_ABSENT | Constants at `demo3_control_evaluators.py:98-143`; the five recorded reasons per control at `:122-131`; pattern `^[A-Z][A-Z0-9_]{2,63}$` (schema `$defs/condition_code`) | Yes. v6.7 used CRITERION_MATCHED ×10, PRESENCE_OBSERVED_HUMAN_REVIEW ×5, ARTIFACT_NOT_OBSERVED ×1, OWNER_ISSUED_RECORD_ONLY ×2, SHAPE_UNKNOWN, EMS_ISSUED_RECORD_ONLY and CTRL_033_UNSUPPORTED_BY_DESIGN_RULED. |
| `terminal_state` | SEALED, BLOCKED, FAILED | `run_service_lifecycle.py:26-28,43` `FINAL_STATES`; terminal schema `oneOf` | Yes |
| Lifecycle / event `entered_state` | RECEIVED, VALIDATED, AUTHORIZED, CONSUMED, ACQUIRING, EVALUATING + the three final states | `run_service_lifecycle.py:20-40`; 12 legal transitions at `:46-61` | Yes, 7 events in v6.7 |
| `terminal.stopped_at` | null (SEALED); RECEIVED, VALIDATED or AUTHORIZED (BLOCKED); CONSUMED, ACQUIRING or EVALUATING (FAILED) | `run_service_terminal.py:135-148` | Yes |
| `terminal.reason_code` and the row `reason_code` | BLOCKED: SVC_APPLICABILITY_NOT_BOUND, SVC_FIXTURE_MANIFEST_UNREADABLE, SVC_FIXTURE_CORPUS_MISMATCH, SVC_BOUND_FILES_NOT_PINNED, SVC_RESUME_INPUT_CHANGED, SVC_RESUME_AUTHORIZATION_REFUSED. FAILED: SVC_FIXTURE_ASSEMBLY_REFUSED, SVC_PACKAGE_PUBLISH_REFUSED, SVC_RUN_RAISED_UNEXPECTEDLY, SVC_BOUND_FILES_CHANGED_DURING_RUN, SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION | `run_service_terminal.py:83-133` (`STATE_OF_CODE`, a hand-written 11-entry table); pattern `SVC_[A-Z0-9_]{1,60}` (`run_service_chain.py:48`) | Yes |
| `terminal.cause_code` | Any `[A-Z][A-Z0-9_]{2,63}`: a demo3 assembly/output refusal code (`demo3_fixture_run.py:55-89`), a store code, a retained-set code (`run_service_retained.py:66-76`, e.g. RETAINED_BODY_DIGEST_MISMATCH), or a resume cause | `run_service_terminal.py:110-117,153`; open pattern, **not a closed enum** | Only under the four `CAUSED_CODES` |
| `control_accounting[].accounting_state` | EVALUATED, NOT_EVALUATED | `run_service_terminal.py:79-81` | EVALUATED only under SEALED; NOT_EVALUATED rows carry the stop code (`:313-328`) |
| `control_accounting[].outcome` | Copied untouched from the package; `OUTCOME_PATTERN` `[A-Z][A-Z0-9_]{0,63}` | `run_service_terminal.py:151,274-310` | Same four tokens, or null |
| `synthetic_controls_label`, `known_limitations` | `const` strings | `run_service_terminal.py:156-170`; terminal schema `const` at `schemas/run_service_terminal_record.schema.json:967,1875,2772` | Always |
| Package `record_kind`, `fixture_statement` | DEMO3_FIXTURE_RUN_PACKAGE (DEMO3_FIXTURE_RUN_TEST_ONLY_ARTIFACT for the stand-in) | `demo3_fixture_run.py:40-48`; `const` at `docs/demo3/FIXTURE_RUN_PACKAGE.schema.json:764` | Always |
| Manifest `record_kind` | RUN_SERVICE_MANIFEST (events: RUN_SERVICE_EVENT; journal: RUN_SERVICE_JOURNAL_ENTRY) | `run_service_chain.py:44-46` | -- |
| Journal reason codes (a refused request, not a run) | `run_service_request` REQUEST_/PROFILE_/AUTHORIZATION_ refusal codes | `run_service_request.py:266,274,471-476`; `run_service_chain.py:99-102` | Not in a run directory |
| Envelope / exit codes | SVC_AUTHORIZATION_EXPIRED, SVC_CONSUMPTION_RECORD_EXISTS, SVC_ARGUMENTS_REFUSED, ...; exits 0/30-36 | `run_service_entry.py:208-221`; `docs/v67_run_package/WALKTHROUGH.md` step 7 | Not persisted in the run directory |
| Retained index `origin` | RETAINED_GITHUB_RESPONSE, FIXTURE_SUPPLIED | `run_service_retained.py:24-27,57-58` | In the retained set, not in the store |
| Materialised `source` prefixes | `fixture:synthetic/...`, `fixture:retained/<slot>/RESP-nnnn`, `fixture:tests/fixtures/demo2/<class>/artifact.txt` (supplied) | `run_service_retained.py:59` `RETAINED_SOURCE_PREFIX`; fixture manifest | In the retained set; the source is **not** in the package |
| Applicability record (input, not in the package) | `applicability` APPLICABLE; `code` RESOLVED_APPLICABLE; `ems_unresolved_reason` (e.g. CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED); `resolution_basis.decision_state` (e.g. NO_RULE_WILL_BE_PUBLISHED) | `src/hayes_verify/ems_v2_run_records.py:1-40`; `docs/ems_v2/ems_v2_run_records_2_0_3.json` | The package keeps only `applicability_source`; `applicability_rule_citations` is `[]` on all 21 rows |
| Support dimension (inputs) | fixture_evaluable / live_reachable + reason (FIXTURE_EVALUABLE_UNDER_RULING, LIVE_REACHABLE_UNDER_RULING, APPLICABILITY_CODE_ABSENT, blocking-fork reasons) | `src/hayes_verify/demo3_support_derivation.py:1-110` | Not in the package; derivable from `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` and `DESIGN_RULING_RECORD.json` |
| DEMO-0 `machine_support_state` | AUTHORITY_GAP, UNSUPPORTED, EVALUATOR_GAP, COLLECTOR_GAP, RUNTIME_ROUTE_GAP, DETECTOR_QUALITY_GAP, HUMAN_REVIEW_REQUIRED, PARTIAL, MACHINE_READY | `schemas/demo0_control_support_matrix.schema.json` | Not in the package |
| DEMO-1A/1B `run_status` (different contract) | NO_CONTROL_RESOLVED, ALL_SCOPED_CONTROLS_RESOLVED, SOME_SCOPED_CONTROLS_UNRESOLVED | `demo1a_contracts.py:293-298` | Not in DEMO-3 packages. The v4.1 package on disk is gitignored (`evidence/` at `.gitignore:12`) and is `DEMO1B_LIVE_ASSESSMENT_PACKAGE`, UNSUPPORTED ×21 |

### 1.2 Measured v6.7 values

All 21 controls:
- carry `applicability_source` EMS_AUTHORITY, `input_problem` null and `authority_gap_reason` null;
- carry `applicability_rule_citations` `[]`;
- have accounting_state EVALUATED.

| Outcome | Count | Condition codes | Other fields |
|---|---|---|---|
| PASS | 10 | CRITERION_MATCHED | -- |
| HUMAN_REVIEW_REQUIRED | 5 | PRESENCE_OBSERVED_HUMAN_REVIEW (011, 017, 020, 021, 079) | `unresolved_condition` set |
| UNSUPPORTED | 5 | OWNER_ISSUED_RECORD_ONLY ×2 (030, 052), SHAPE_UNKNOWN (062), EMS_ISSUED_RECORD_ONLY (075), CTRL_033_UNSUPPORTED_BY_DESIGN_RULED (033) | `unresolved_condition` set |
| FAIL | 1 | ARTIFACT_NOT_OBSERVED (042) | `mismatch_detail`: `expected` `["checkov"]`, `observed` `sha256:f15b...`, `read` "workflow file text at the pinned SHA"; `unresolved_condition` null |

Terminal fields:
- `terminal_state` is SEALED;
- `stopped_at`, `reason_code` and `cause_code` are null;
- `known_limitations` has 2 entries;
- `sealed_at_utc` is 2026-12-06T23:54:00Z.

**Fixture warning.** The in-repo goldens have **no FAIL row**:
- `docs/ems_v2/ems_v2_run_service_package_golden.json` and `docs/run_service/TERMINAL_RECORD_GOLDEN.json` are PASS 10,
  HRR 6, UNSUPPORTED 5;
- `docs/demo3/FIXTURE_RUN_PACKAGE.json` is UNSUPPORTED ×21 (EVALUATOR_NOT_INVOKED, EMS_NOT_APPLICABLE_RULE_ABSENT).

Report fixtures must add the measured real shapes: a FAIL row (ARTIFACT_NOT_OBSERVED) with `mismatch_detail`, two
`cited_records` on one control (011, 022, 039), and a mixed-origin control (039). See the memory note "synthetic fixture
shaped to fit hides real-value failures".

### 1.3 Mapping onto the roadmap's six categories (agent proposal; **NEEDS RULING**)

| Roadmap category | Proposed members | Confidence |
|---|---|---|
| **compliant** | PASS (CRITERION_MATCHED). **But:** PASS over a `fixture:synthetic` record is not an observation of the target, so it must be shown as such (see §3). The word "compliant" is itself in `SUCCESS_SHAPED_WORDS` (`demo1a_contracts.py:303-320`), and the No-PASS vocabulary option the developer declined in Phase 34 would have refused COMPLIANT outright. | Medium. The token maps cleanly; the label word conflicts with ruled practice. |
| **failed** | FAIL (FIELD_VALUE_MISMATCH, ARTIFACT_NOT_OBSERVED). **Collision:** run-level `terminal_state` FAILED is a different thing. | High for the token. The label needs a ruling. |
| **unresolved** | HUMAN_REVIEW_REQUIRED (PRESENCE_OBSERVED_HUMAN_REVIEW, ruled PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW). **Conflict:** D21-04 `UNRESOLVED_OUTCOMES` = {UNSUPPORTED, HRR, AUTHORITY_GAP} (`demo1a_contracts.py:283-290`); the roadmap separates unsupported from unresolved. | Low. Needs a ruling. |
| **unsupported** | UNSUPPORTED with a Gate-3 code: the four recorded reasons, CTRL_033_UNSUPPORTED_BY_DESIGN_RULED, the criterion-not-ruled codes and CRITERION_NOT_ADMITTED (ruled NO_CRITERION_OUTCOME → EMIT_UNSUPPORTED_OUTCOME). Also EVIDENCE_UNSUPPORTED. | Medium |
| **unassessed** | UNSUPPORTED with a Gate-1 code (EVALUATOR_NOT_INVOKED, APPLICABILITY_RECORD_ABSENT/MALFORMED/SOURCE_UNSTAMPED); `control_result` null with `input_problem` EVIDENCE_BUNDLE_MALFORMED; every NOT_EVALUATED row of a BLOCKED or FAILED terminal record. | Medium |
| **blocked** | Run level: `terminal_state` BLOCKED with one of the six BLOCKED_CODES; per row, NOT_EVALUATED with that code. | High at run level. Nothing per-control is named "blocked". |

**Unmapped. Each needs a ruling.**

1. **AUTHORITY_GAP** and its three reasons. Not emitted by DEMO-3, but schema-legal; D21-04 calls it unresolved.
2. **NOT_APPLICABLE.** An applicability result, not one of the six. Not emitted by DEMO-3.
3. **The Gate-2 evidence-quality stops:** EVIDENCE_MISSING, EVIDENCE_TAMPERED, EVIDENCE_CONFLICTING,
   EVIDENCE_MALFORMED and EVIDENCE_INSUFFICIENT. All are UNSUPPORTED outcomes. Each could be "blocked" (evidence
   prevented assessment), "unresolved" or "unassessed". Note R43-02 masking: under real authority a missing source
   surfaces as EVALUATOR_NOT_INVOKED, never EVIDENCE_MISSING (`run_service_terminal.py:45-48`).
4. **COMPARISON_NOT_COMPARABLE** (UNSUPPORTED from Gate 4) and **EVALUATOR_BINDING_ABSENT**: unsupported or
   unassessed?
5. **Run-level FAILED** (the five FAILED_CODES), against the control outcome FAIL. The roadmap's "failed observations"
   most likely means control FAIL. A failed run is a seventh run-level state with no per-control observation.
6. **Synthetic or fixture-sourced evidence** (all 21 FIXTURE_SUPPLIED records). This is a provenance dimension that
   cuts across all six categories; it is not a seventh outcome.
7. **cause_code.** An open pattern, not a closed vocabulary. The report can only print it verbatim.

---

## 2. Existing "approved semantics"

| Record | What it defines | Ruled by the developer? |
|---|---|---|
| `.planning/milestones/v4.0-REQUIREMENTS.md:169-194` RESULT-01..05 | Closed six-token enum with no default; PASS and FAIL must cite evidence; a no-resolved run has a distinct non-success-shaped status; AUTHORITY_GAP is distinct; per-state counts only, with no score, grade or percentage | **Yes.** Requirements under v4.0 start ruling Q9, ticked with derivations. |
| Phase 21 D21-01..04 (`demo1a_contracts.py:280-331`, `schemas/demo1a_assessment_package.schema.json:5,56-58`) | "resolved" = PASS/FAIL/NOT_APPLICABLE; "unresolved" = UNSUPPORTED/HRR/AUTHORITY_GAP; `SUCCESS_SHAPED_WORDS` (includes COMPLIANT, PASS, COMPLETE, GREEN) | Decisions agent-written from discussion, closed by the developer gate `21-CHECKPOINT-CONTRACTS-REVIEW.md`. **Ruled through the gate.** |
| `docs/demo3/DESIGN_RULING_RECORD.json` (ruling commit `01bd6f17`, `34-CHECKPOINT-DESIGN-GATE.md`) | VOCABULARY = SIX_TOKEN_CONTROL_OUTCOMES (the "No-PASS set" option with EVIDENCE_PRESENT_UNASSESSED was declined); PRESENCE_ONLY = PRESENCE_ONLY_COUNTED_AS_HUMAN_REVIEW; NO_CRITERION_OUTCOME = EMIT_UNSUPPORTED_OUTCOME; CTRL_033 = CTRL_033_UNSUPPORTED_BY_DESIGN; EMS_ACQUISITION = SUPPLIED_DIGEST_BOUND_ARTIFACT; SEAM = ADMIT_TEST_ONLY_SEAM; CRITERIA_SOURCE = DEVELOPER_RULED_CRITERIA | **Yes**, verbatim transcription ("free text is never mapped onto an option") |
| `docs/demo3/CRITERIA_RULING_RECORD.json` (ruling commit `268fca79`, bound in `package.bindings`) | Per-control criteria and thresholds | **Yes** |
| `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` + `demo3_support_derivation.py:1-60` | `control_name`, `evidence_class`, `observation.reads`, recorded unsupported reasons; the definitions of "fixture-evaluable" and "live-reachable" | Agent-built, reviewed at the Phase 34 gate. The two definitions are agent text the gate saw, not separately ruled. |
| D36-08/09, D43-06/07, R43-02/13 (module docstrings `demo3_control_evaluators.py:1-31`, `run_service_terminal.py:1-61`) | Presence-only never PASS; a clean mismatch is FAIL with `mismatch_detail`; SEALED/BLOCKED/FAILED are the only run-outcome vocabulary ("No other run-outcome vocabulary is created"); 21 rows from the manifest, never from results; no count, tally or score in the record | D-numbers are agent decisions from discuss-phase; R-numbers are developer rulings |
| v6.6 Q6 "Keep, labelled synthetic"; R69-01 "Run package + terminal only" (`69-PLAN-RULINGS.md:8-23`) | The four controls labelled synthetic in the terminal record, WALKTHROUGH and docs/v66_run_package; package.json stays unlabelled | **Yes** |
| EMS 2.0.3 pin (`docs/ems_v2/EMS_2_0_3_PIN_RECORD.md`, `ems_v2_run_records.py:37-40`) | Applicability only (APPLICABLE/RESOLVED_APPLICABLE; commit `1544dc19`, blob `e8637ed0`). Defines no outcome semantics. | Pin record written by the orchestrator "from rulings E1, E5, Q5, Q6, Q10, R59-02"; "It rules on nothing." |
| Roadmap §4, §8 (`EMS_Hayes_..._Roadmap_2026-09-09.md:287-291,458-460`) | "Applicability ≠ support ≠ evidence sufficiency ≠ evaluation result ≠ evidence promotion"; the report contents list; no coverage percentage shown as compliance | The document calls itself "non-normative", and it has no Hayes ruling record. The six category words are **defined nowhere**. |

**Conclusion.** "Approved semantics" can honestly cover the token meanings (RESULT-01..05, the Phase 34 forks and R69-01).
The six-category grouping and its label words need a new ruling. Writing them into a schema without one would be the
agent ruling.

**Ambiguity to surface: two EMS pins.**
- `package.bindings.ems_pin` is `62a8955d...`, the v1 design-record pin.
- `manifest.ems_authority_pin` is the 2.0.3 triple, `1544dc19...`.

A report that shows one "EMS version" would be wrong. Show both, each named for its role.

---

## 3. Live-or-fixture labelling

### 3.1 What says a run was live

- **Manifest.** `retained_set_sha256`: "null for a fixture-only run, 64 lowercase hex for a retained replay" (D45-04,
  `run_service_chain.py:190-195`). v6.7: `aca80fe1...`. This is the only run-level field that differs.
  - `target_repository` and `commit_sha` come from the request for every run.
  - `fixture_corpus_sha256` is present for every run.
- **Terminal.** Nothing. `known_limitations[0]` is the same fixture sentence for every run
  (`run_service_terminal.py:156-165,389`), and `record_kind` is always `RUN_SERVICE_TERMINAL_RECORD`.
- **Events.** Nothing. The seven events are identical in shape for fixture and retained runs.
- **Retained set** (outside the store; the manifest binds only its digest):
  - `retained_index.records[].origin`: RETAINED_GITHUB_RESPONSE ×3, FIXTURE_SUPPLIED ×21;
  - `RESP-nnnn.json` keys: artifact_id, body_byte_count, body_file, body_sha256, error, headers, method,
    retrieved_at_utc, status, url.
  - But `run_service_retained.py:24-27` says: "`RETAINED_GITHUB_RESPONSE` means 'retained through the transport fetch
    seam' and never 'obtained from GitHub'". Test sets are built from the synthetic Phase 30 corpus, so this field
    cannot prove that bytes came from GitHub.
- **Repository record.** `.planning/v6.7-RISKMVP-CONSUMPTION.json` (record_kind V67_RISKMVP_CONSUMPTION) binds
  `run_id`, `manifest_sha256` `542bacd0...`, authorization `RSA-V67-RISKMVP-42AA362C` and the target. It is committed,
  and its creation is developer-attested in `74-CHECKPOINT-RUN.md` / `74-OUTCOME.md`. This is the strongest
  "this was the authorized live run" fact. It is written by `run_service_entry.py:1851-1865` and checked by
  `run_service_store.py:911-935`.

**Answer.** Nothing in the three store records states "live". A deterministic, honest label can be derived from:
- (a) `retained_set_sha256` null → fixture run;
- (b) non-null, plus a consumption record whose `run_id` and `manifest_sha256` equal the store's → the authorized
  run under that authorization;
- (c) per evidence record, origin and source prefix from the retained set → "from target fetch" against "synthetic
  fixture" against "synthetic supplied placeholder".

The signal in (c) is the one that matters for the reader. It needs the retained set at render time.

### 3.2 What pins the constant (`grep` of tests, docs and schemas)

- `src/hayes_verify/demo3_fixture_run.py:42-45` `FIXTURE_STATEMENT`.
  - It is in the 45-file byte-pin set (`tests/test_run_service_pins.py:36-42`, every `demo3_*.py`).
  - It is on the R65-02 never-edited list (`.planning/v6.6-DISPATCH-RULE.md:95-108`).
- `src/hayes_verify/run_service_terminal.py:156-159` `FIXTURE_LIMITATION`. `_scalars_ok` requires
  `known_limitations == list(KNOWN_LIMITATIONS)` (`:441`).
- `docs/demo3/FIXTURE_RUN_PACKAGE.schema.json:764-780`: a `const`.
  - The entry sha-pins this schema (a change exits 34; `69-PLAN-RULINGS.md:10`).
  - It is never-edited per R69-01.
- `schemas/run_service_terminal_record.schema.json:967,1875,2772`: a `const` in each of the three `oneOf` variants.
- Goldens:
  - `docs/demo3/FIXTURE_RUN_PACKAGE.json`, `FIXTURE_RUN_TEST_ONLY_ARTIFACT.json` (and its schema);
  - `docs/ems_v2/ems_v2_run_service_package_golden.json`;
  - `docs/run_service/TERMINAL_RECORD_GOLDEN.json`;
  - `docs/demo3/RUN_AUTHORIZATION_REQUEST.{json,md,schema.json}` (they contain the text).
- Tests:
  - `tests/test_run_service_terminal.py:359,492-498` asserts `KNOWN_LIMITATIONS[0] == demo3_fixture_run.FIXTURE_STATEMENT`
    and the schema consts;
  - `tests/demo3_fixture_run_schema_builder.py:37-38,147,236`;
  - `tests/test_demo3_fixture_run_goldens.py:176`;
  - `tests/test_demo3_fixture_run_entry.py:49`;
  - `tests/demo3_fixture_run_comparison_builder.py:666`;
  - `tests/test_riskmvp_fetch.py:90,1198`: `NOT_LIVE = "It is not a live assessment."` is asserted present in the
    sealed document (SC4, R68-02).
- `tests/test_ems_v2_output_regen.py:384-389`: the terminal tests and the golden are regen candidates, with the
  `SEALED_RECORD_SHA256` DERIVED_67 site.

### 3.3 What R69-01 said

**Selected:** "Run package + terminal only (Recommended)" (`.planning/phases/69-.../69-PLAN-RULINGS.md:8-23`).

The label goes in:
- the Phase 69 run package (`docs/v66_run_package/`);
- a new required `const` field in the terminal record (`synthetic_controls_label`);
- the walkthrough.

What stays unchanged:
- "The run's package.json stays unlabelled";
- `demo3_fixture_run.py`, `FIXTURE_RUN_PACKAGE.schema.json`, the v5.0 goldens and
  `ems_v2_run_service_package_golden.json`;
- R65-02 is not lifted.

R69-01 ruled on the *synthetic* label only. It did not address the fixture or live sentence.

### 3.4 Cost: change the constant, or derive the label

- **Change the constant.**
  - It needs an R65-02 lift and an R69-01 re-ruling. It touches about 2 src modules (one byte-pinned), 3 schemas
    (one sha-pinned by the run command), 5+ goldens, 6 test files and the output_regen derived sites.
  - Worst of all, the v6.7 sealed terminal record would then fail `terminal_record_problems`
    (TERMINAL_RECORD_MALFORMED) and `seal_problems` and replay under the new code, because the check is equality
    against the constant. The one real run would stop verifying.
  - It would also leave the 17 synthetic-sourced records unlabelled, so it fixes the wrong thing.
- **Derive in the report.**
  - A new module outside every pinned prefix reads `retained_set_sha256` and the consumption-record match, plus the
    retained index and materialised sources when the set is supplied.
  - It quotes `fixture_statement` and `known_limitations` verbatim as "record text", with the derived label beside
    them.
  - No pinned file moves. **Recommended.**

---

## 4. Provenance and evidence links

The trace was proven offline on 2026-12-06 with read-only scripts in the scratchpad.

```
package.controls[i].cited_records[j] {evidence_record_id EV-nnnn, content_sha256}
  == evaluator_output.control_result.evidence_citations (demo3_fixture_run.py:456-470)
  -> materialised/manifest.json records[] (sha256(content_text.utf8) == content_sha256)   20/20 match
     or supplied[] (supplied_digest == sha256(artifact_text) == content_sha256)          4/4 match
       .source "fixture:retained/<slot>/RESP-nnnn" -> retained_responses/RESP-nnnn.{json,body}
                                                     (url, retrieved_at_utc, body_sha256, headers allowlist)
       retained_index.records[].origin / slot_id / body_sha256
  materialised manifest canonical sha (serialize_record) == package.bindings.fixture_corpus_sha256 (f27ac3c9...)
  retained_index.base_fixture_corpus_sha256 == manifest.fixture_corpus_sha256 (37ef4b68...)
  retained_set_sha256(dir) == manifest.retained_set_sha256 (aca80fe1...)  [run_service_retained.retained_set_sha256]
control_result.provenance {collector_id hayes.collector.ems_ctrl_NNN, evaluator_id hayes.evaluator.ems_ctrl_NNN}
  -> demo3_control_collectors.py:46-68 CONTROL_BINDINGS, code at manifest.hayes_code_commit (5912d360...)
package.bindings.{design_record, design_ruling_record, criteria_record} {path, sha256, ruling_commit} -> docs/demo3/*
manifest.ems_authority_pin {ems_commit, authority_path, authority_blob} -> docs/ems_v2/ (vendored copy + .git-blob)
store integrity: sha256(package.json)==terminal.package_sha256; sha256(manifest.json)==terminal.manifest_sha256
  ==events/0001.previous_sha256; sha256(terminal.json)==events/0007.terminal_record_sha256  (all True)
  -> run_service_terminal.seal_problems (:620) is the existing total checker.
```

**Can every conclusion be traced offline?**
- **Yes, given the store, the retained set and the repository at `hayes_code_commit`.**
- **Not from the store alone.** The store holds no evidence content and no source label, and the manifest does not
  record the retained set's location (only its digest).
- **A fixture-only run** traces to `tests/demo3_run_fixtures/<dir>/manifest.json`, bound by `fixture_corpus_sha256`.
- **Applicability gap.** Applicability is not traceable from the package: `applicability_rule_citations` is `[]` even
  for APPLICABLE rows. The 2.0.3 record file `docs/ems_v2/ems_v2_run_records_2_0_3.json` holds the citations. Its own
  digest is pinned inside `run_service_entry` (SVC_APPLICABILITY_FILE_DIGEST_MISMATCH), not in the manifest.
- **Keyless chain.** The hash chain is tamper-evidence, not proof against a forger (T-42-05,
  `run_service_chain.py:26-31`). Say so in the report's limitations.

---

## 5. Synthetic controls

**How they are marked today:**
- terminal `synthetic_controls_label`, a prose `const` naming 030/052/062/075 (`run_service_terminal.py:166-170`);
- `docs/v66_run_package/WALKTHROUGH.md:34-36`, `docs/v67_run_package/WALKTHROUGH.md:50-52` and
  `74-OUTCOME.md:51-57`.

**No machine-readable list exists in any run record.**

**Deterministic options, from most to least robust:**
1. **Evidence-origin rule (recommended).**
   - A control is synthetic-sourced when every cited record's materialised source is not `fixture:retained/`.
   - Within that, it is a "synthetic supplied placeholder" when the record is in `supplied[]` and its provenance
     `issuer` is `FIXTURE_SYNTHETIC`.
   - This yields: the four placeholders; 17 PASS/HRR controls on `fixture:synthetic`; 039 mixed; 033 and 042
     target-sourced.
   - It needs the retained set, or for fixture runs the fixture manifest.
2. **Store-only rule.**
   - Parse nothing from the prose. Pin the four ids in the report module as a constant.
   - Add a test that asserts the constant against `run_service_terminal.SYNTHETIC_CONTROLS_LABEL` (each id appears in
     it) and against `demo3_control_evaluators.RECORDED_REASONS` minus 033.
   - This labels only the four and misses the 17.
3. **Slot rule.** `evidence_source_class != EMS_REPOSITORY_EVIDENCE` identifies the four (service, organizational,
   application and EMS classes). Same limitation.

Option 1 is the only rule that tells a reader the truth about v6.7. **NEEDS RULING**: the wording, and whether the
real render may read the retained set.

---

## 6. Reusable patterns

- **`src/hayes_verify/demo0_report.py`. Not byte-pinned (no `demo0_` prefix in `test_run_service_pins`).**
  - `render_claim` / `CLAIM_PATTERN` `**<json>** (source: \`path#/pointer\`)` (`:281-292`), `extract_claims` (`:294`)
    and `_walk_pointer` (RFC 6901, `:308-333`) are directly reusable.
  - `resolve_citation` (`:351-380`) is **hard-confined to `generated/demo/`** (`CITABLE_ARTIFACT_DIR`, `:51`,
    `:336-348`), and it refuses backslashes and junction escapes.
    - DEMO-5 needs the same algorithm over a different root (a store-relative citation such as
      `package.json#/controls/7/evaluator_output/control_result/outcome`).
    - Copy the shape into a new module with a parameterised citable root, keeping the parents-membership check and
      the backslash refusal. Do not edit demo0_report (it has its own test set and the Phase 15 sweep).
  - `claim_mismatches` (`:383-400`) is the drift checker: re-resolve every printed claim. This is the natural named
    check for "every displayed conclusion traces to its source".
  - Generated and narrative regions (`:193-279`):
    - `<!-- generated:begin/end -->`, and `text_outside_generated_regions`;
    - narrative JSON blocks with a closed slug set, which refuse any digit and any `RULING_VOCABULARY` term
      (`demo0_summary.py:2564`).
    - Reuse these for the executive summary and limitations prose, so that no number or ruling word enters through
      authored text.
  - `mask_volatile_claims` (`:406-423`) shows how to handle volatile fields (timestamps) in byte-equality tests.
- **Canonical JSON.** `run_service_request.canonical_text` (`:308-310`) is the same form as
  `aa4_run_record_sink.serialize_record` (`:101-109`): `json.dumps(indent=2, sort_keys=True) + "\n"`. Use it for the
  canonical results JSON. Digest with `run_service_chain.sha256_hex(record_bytes(...))`.
- **Validators.** The DEMO-3 and terminal modules check by hand and are total (they never raise). `demo3_fixture_run`
  uses `jsonschema.Draft202012Validator` (`:27`). `jsonschema>=4.23,<5` is the only runtime dependency
  (`pyproject.toml:11-12`).
- **Schema conventions.**
  - `$schema` `https://json-schema.org/draft/2020-12/schema`, `$id` `https://hayes-verify.example/...`;
  - `additionalProperties: false` at every object level, with a per-schema test
    `test_every_object_schema_declares_additional_properties_false` (e.g.
    `tests/test_demo1a_assessment_package_schema.py:481`);
  - `minLength`/`maxLength` beside fixed-length patterns (the `$`-before-newline defect, EVALUATOR_OUTPUT
    `commit_sha` description);
  - a `no_control_characters` guard;
  - `const` for fixed text;
  - an `if`/`then` `allOf` for outcome coupling;
  - every constraint gets a named negative control that is observed firing.
- **Score ban.** RESULT-05's no-score / no-percentage property ban and its negative control
  (`test_the_score_property_ban_fires_on_a_planted_property`) are the model for "no coverage percentage as compliance".
- **The precedent for a real-store test leg.** `tests/test_v67_outcome_record.py:1-5` "the sealed-package leg runs
  only where the developer's local store root exists, and skips with a stated reason elsewhere".

---

## 7. Redaction

**What could appear:**
- **Store records.** Measured clean of `C:/`, `temp`, `Users` and the username. The fixture run writes "no clock value
  and no path" (`demo3_fixture_run.py:15-17`).
- **Manifest.** `target_repository` carries the owner login, `oscarmackjr-twg`. This is public and already in
  CLAUDE.md, but it is still personal data. Hashes and commit shas also appear.
- **Retained RESP json.**
  - `url` names the owner and repository;
  - the `headers` allowlist holds Retry-After, X-GitHub-Request-Id and X-RateLimit-* (`riskmvp_fetch.py:71-76`,
    copied from `demo1b_github_transport.py:56-64`);
  - `retrieved_at_utc` is present;
  - the bodies are real ci.yml text, which could carry internal hostnames or secret names.
- **Inputs outside the store.** `inputs/RUN_AUTHORIZATION.json` and `fetch.log`/`run.log` would carry absolute paths
  and windows.
- **Already committed.** Planning records already carry `C:/temp/v67-run/...`
  (`tests/test_v67_outcome_record.py:106`, `74-OUTCOME.md`).
- **Report risk points.** The render command's `--store-root` and `--retained-set` arguments; any echo of an absolute
  path in an error message (follow `FixtureRunRefusedError`'s "never carries a filesystem path",
  `demo3_fixture_run.py:132-134`); and file text. `mismatch_detail` already digests file text, as R36-E6 does.

**Existing sweeps to reuse:**
- `tests/test_aa4_suite_credential_sweep.py:144-150`: `TOKEN_PATTERN gh[pousr]_[A-Za-z0-9]{36,}`,
  `FINE_GRAINED_PATTERN github_pat_[A-Za-z0-9_]{40,}` and `PEM_PATTERN`, run repository-wide over tracked and
  untracked files.
- `tests/test_riskmvp_fetch.py:95-97` `TOKEN_SHAPE_RE` plus `_token_findings` (`:205-211`).
- `tests/test_demo1b_run.py:325` and `tests/test_demo1b_live_assessment_run.py:56` `_TOKEN_SHAPE_RE`.
- `tests/test_aa4_launcher_purity.py:320-343` `_KEY_MATERIAL_PATTERNS` and `test_no_key_material_in_repository`
  (a fixed 13-file surface).

**Rule shape.**
- The redaction function is a pure allowlist over output text. It refuses (it does not silently mask) any absolute
  path (drive letter, a leading `/`, `\\`), any token shape from the patterns above, and any header outside the
  allowlist.
- A test applies it to every fixture render and plants each class as a negative control.
- Import the patterns; do not retype them (memory: the 74.1 STOP over a detector regex in a staged grep).

---

## 8. Traps, checked against the tree on 2026-12-06

| Trap | Still applies? | Evidence | What to do |
|---|---|---|---|
| New `run_service_*` module | **Yes** | `tests/test_run_service_crash_matrix.py:4820` `RUN_SERVICE_MODULE_NAMES`, `:8054` `TRACKED_RUN_SERVICE_FILES` (+ REACH_NAMES, IMPORT_CLOSURE); `.planning/v6.6-DISPATCH-RULE.md:92` "No new `src/hayes_verify/run_service_*.py` module, in any phase (R45-04)" | Name the module `demo5_*` or `report_*` |
| `aa4_`/`demo1a_`/`demo1b_`/`demo2_`/`demo3_` prefixes | **Yes, a new trap** | `tests/test_run_service_pins.py:36-42,124-146`: the glob set must equal the v6.0 opening set, count 45 | A `demo3_report.py` would turn 2 tests red. Use `demo5_` |
| `tests/suite_shards.json` | **Yes** | `tests/test_suite_shard_partition.py:137` "on disk but unassigned"; manifest v1, `unsharded_collected` 9713 = sum of shard `collected`; shard-6 at 3347.65 s against `CEILING_SECONDS = 3600` (`:31`) | Every new test file is a suite_shards edit, so the file must be in the seam. Shard 6 has about 250 s of headroom; keep tests fast or plan a ruled shard 7 |
| Line-length gate | **Yes** | `tests/test_lint_line_length_regression.py:405` `_SINGLE_TOKEN_CARVE_OUT_LINES` (an identity pin, `:519`), `:555`, `:744` (a tracked `.py` outside src/tests/scripts turns it red); ruff `line-length = 100` (`pyproject.toml:30`) | Run the gate after ruff, and join gate and commit with `&&`. Long citation strings and long Markdown literals in src are the likely offender. A committed planning script is `.py.txt` |
| Consumption-record sweeps | **Yes, two** | (1) `tests/test_demo1b_consumption_record.py:1197`, rules incl. (q) `_FRAGMENT_HOMES` (`:672-690`): a string with `CONSUMPTION.json`, `AUDIT.md` or `demo1b-riskmvp-` outside its homes; (u) a `monkeypatch` rebinding; (l) dynamic constructs in files naming `demo1b_run`. (2) `tests/test_v67_consumption_record.py:618-694,746`: (a) any string or `+`-folded string holding the real v6.7 record or marker name; (b) the fetch module's real-path constants; (c) publish calls; (d) run/main/replay with `repository_root=REPO_ROOT` | A live-label test that checks the consumption-record match must get the name via `run_service_store.V67_CONSUMPTION_RECORD_NAME` (the `test_v67_outcome_record.py:24` precedent), never a literal, not even a fragmented one. Never bind `monkeypatch` as a `with` target |
| Byte pins in output_regen | Yes, for **edits** | `tests/test_ems_v2_output_regen.py:384` `_WHOLE_OWNER`, `:1222` `module_paths()`, `:3514`; the candidates are existing files (terminal module, schema, golden, the run_service tests) | New files are not candidates. Any edit to `run_service_terminal.py`, its schema or golden, or a `test_run_service_*.py` needs the regen node admitted |
| Phase 15 discovery-token collision | **Yes** | `demo0_component_discovery.py:225` token `applicability_state`; `:297-300` filename glob `*live_evaluat*` and content token `live_evaluat`; `defines_symbol` run_evaluation, EvaluatorRegistry, collect_repository_evidence | **A report module about applicability and live labelling is the likeliest module ever to trip this.** Never write the string `applicability_state` or `live_evaluat` (e.g. "live evaluator") in `src/hayes_verify/**`. Name the field e.g. `applicability_dimension`. Run `tests/test_demo0_*.py` after adding the module |
| `.gitignore` is a pinned population path | **Yes** | `tests/test_demo1a_reconciliation.py:807`; HEAD blob `131669fb90...` | Render outputs outside the repo; never edit `.gitignore` (use `.git/info/exclude`) |
| v6.7 close marker | **Yes, and present** | `.planning/v6.7-MILESTONE-AUDIT.md` exists; `run_service_store.py:912-928` checks it and `.planning/milestones/v6.7-MILESTONE-AUDIT.md` | Any new start or fetch now refuses (SVC_AUTHORIZATION_EXPIRED / FETCH_AUTHORIZATION_EXPIRED). The report must only read; never call `run`/`replay` against REPO_ROOT (sweep rule d). Moving or archiving the audit file is harmless to the check (both paths count) |
| Never-edited set | Yes by test; the v7.0 dispatch rule is not yet written | `.planning/v6.7-DISPATCH-RULE.md:3-11` "applies to milestone v6.7 only"; the pins are enforced by tests regardless | Decide whether v7.0 adopts a dispatch rule |
| `generated/` and `evidence/` | Yes | `demo3_fixture_run.py:78` `PROTECTED_DIRECTORY_NAMES`; the memory note "generated/ artifacts cannot classify CANDIDATE" | Commit fixture renders under `docs/demo5/` or `tests/fixtures/`, never under `generated/` or `evidence/` |
| Import side effects | Watch | `demo0_report` imports `demo0_execution_path_reconciliation.SPEC_PATH` and `demo0_summary` | A new module importing demo0_report pulls the DEMO-0 graph in; prefer copying the four small functions |

---

## Recommended requirement candidates

Each candidate names the check that would enforce it. The test names are proposals, to be created by the plan that
introduces the requirement.

1. **SCHEMA-01.**
   - The canonical results JSON has a Draft 2020-12 schema with `additionalProperties: false` at every object level.
   - Enforced by `test_every_object_schema_declares_additional_properties_false` over the new schema, plus a planted
     extra-property negative control.
2. **SCHEMA-02.**
   - The schema admits no score, grade, percentage, ratio or coverage-as-compliance property.
   - Enforced by `test_the_score_property_ban_fires_on_a_planted_property` (RESULT-05 pattern), plus a text sweep of
     the Markdown output for `%` next to an outcome word.
3. **READ-01.**
   - The read model is a pure function of (package, manifest, terminal, events[, retained set, consumption record]).
   - Its 21 rows follow `manifest.control_ids` in order, never the results.
   - Enforced by `test_read_model_rows_follow_manifest_control_ids` with a reordered-package negative control.
4. **READ-02.**
   - Every source value (outcome, condition codes, unresolved_condition, mismatch_detail, terminal_state, reason_code,
     cause_code) is carried verbatim.
   - Enforced by a round-trip equality test over the measured-shape fixture.
5. **CAT-01.**
   - Every reachable vocabulary value maps to exactly one ruled report category through a hand-written table, with no
     default branch.
   - Enforced by `test_every_vocabulary_value_has_exactly_one_category`, plus an unknown-token refusal control.
   - Blocked on the open questions below.
6. **TRACE-01.**
   - Every displayed claim in the Markdown is a `render_claim`-shaped citation into a store-relative record and
     pointer, and re-resolves to the printed value.
   - Enforced by a `claim_mismatches` equivalent returning `[]`, plus a planted-drift negative control.
7. **TRACE-02.**
   - Every cited evidence record shows `evidence_record_id`, `content_sha256`, origin and source class.
   - When a retained set or fixture manifest is supplied, the digest is re-verified.
   - Enforced by `test_cited_digests_reverify_against_materialised_manifest` (fixture with 20 plain + 4 supplied,
     mirroring v6.7).
8. **LABEL-01.**
   - The run-level label is derived from `retained_set_sha256` and the consumption-record match, never from
     `fixture_statement`.
   - `fixture_statement` and `known_limitations` are shown verbatim as record text.
   - Enforced by a three-case test (null, non-null without record, non-null with matching record) and a disarm leg.
9. **LABEL-02.**
   - Each control shows its evidence origin: target-fetched, synthetic fixture, synthetic supplied placeholder, or
     mixed.
   - Enforced by a fixture reproducing the v6.7 split (3 / 17 / 4; 039 mixed).
10. **SYN-01.**
    - The four supplied synthetic controls are labelled from the record data or a pinned constant cross-checked to
      `SYNTHETIC_CONTROLS_LABEL` and `RECORDED_REASONS`.
    - Enforced by `test_synthetic_ids_agree_with_terminal_label`.
11. **DET-01.**
    - Export is deterministic: two renders of the same inputs are byte-identical; there are no clock reads and no paths.
    - Enforced by a double-render equality test and an AST/import-closure purity test (`assert_pure` pattern).
12. **RED-01.**
    - The render output contains no absolute path, no token shape (imported `TOKEN_PATTERN`, `FINE_GRAINED_PATTERN`,
      `PEM_PATTERN`) and no non-allowlisted header.
    - Enforced by `test_render_output_passes_redaction`, plus one planted control per class.
13. **LIM-01.**
    - The limitations section always includes: the keyless-chain limit (T-42-05); the not-promoted statement;
      "artifact presence is not operating effectiveness"; and the synthetic-evidence counts.
    - Enforced by a presence test over each fixture render.
14. **REAL-01.**
    - One read-only render of the v6.7 store is written outside the repo, and the written record cites its sha256.
    - Enforced by a skip-when-absent test leg (the `test_v67_outcome_record` precedent), plus `git status --porcelain`
      count equality before and after.
15. **GOV-01.**
    - No new module carries a pinned prefix (`run_service_`, `aa4_`, `demo1a_`, `demo1b_`, `demo2_`, `demo3_`) or the
      tokens `applicability_state` / `live_evaluat`.
    - Enforced by the existing `test_run_service_pins.py`, `test_run_service_crash_matrix.py` and
      `tests/test_demo0_component_discovery.py` in each plan's verify set.

## Open questions for the developer

1. **NEEDS RULING: the six categories.** Adopt §1.3 or amend it?
   - Specifically: is HUMAN_REVIEW_REQUIRED "unresolved" while UNSUPPORTED is "unsupported", which narrows D21-04's
     "unresolved"?
   - Where do the Gate-2 evidence stops, COMPARISON_NOT_COMPARABLE, EVALUATOR_BINDING_ABSENT, AUTHORITY_GAP and
     NOT_APPLICABLE go?
2. **NEEDS RULING: the word "compliant".** The repo's ruled `SUCCESS_SHAPED_WORDS` bans COMPLIANT in a run status, and
   the developer kept PASS without a COMPLIANT token in Phase 34. Display "PASS (criterion matched)" instead?
3. **NEEDS RULING: run FAILED against control FAIL.** How should the report name a failed run so it is not read as a
   failed control?
4. **NEEDS RULING: the synthetic-evidence disclosure.** The v6.7 run's PASS and HRR conclusions, except 039, rest on
   `fixture:synthetic` records, not on RiskMVP. Should the report label evidence origin per control (§5 option 1)?
   Should the v6.7 records (74-OUTCOME.md, the WALKTHROUGH) get an appended disclosure? This contradicts the reading
   of v6.6 Q6 that only four controls were synthetic.
5. **NEEDS RULING: the read scope of the one real render.** Q2 permits reading the v6.7 *store* in place. Tracing
   evidence (TRACE-02, LABEL-02) also needs the retained set at `C:/temp/v67-run/retained-parent/`. May the render
   read it, read-only?
6. **NEEDS RULING: the live-label wording.** Confirm deriving the label and leaving `fixture_statement` and
   `FIXTURE_LIMITATION` untouched (§3.4). Also confirm the wording for a retained run with a matching consumption
   record. Changing the constant would invalidate the v6.7 seal check.
7. **NEEDS RULING: the v7.0 dispatch rule.** Adopt a v7.0 dispatch rule (seams, never-edited set) as v6.6 and v6.7
   did, or rely on the test pins alone?
8. **NEEDS RULING: shard placement.** New report tests go to shard 6 (about 250 s of headroom), or open a shard 7.

## Uncertainties

- I did not run pytest. Statements about which tests would go red come from reading the code.
- D-numbered semantics (D21, D36, D43) are classed as agent decisions closed by developer gates. I did not open every
  checkpoint file to confirm that each D-number was shown at its gate.
- I found no record anywhere that discloses the 17 `fixture:synthetic` records in the v6.7 run. "Not found" is not
  proof that no such record exists. 74.1-CONTEXT.md:131-133 shows the fixture's synthetic sources were known at
  planning time.
