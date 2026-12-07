# Phase 75 -- semantics ruling, sitting 1 (D5SEM-02)

**Source.** The questions were asked by the orchestrator's own AskUserQuestion in the main session; no subagent sat between any question and its answer. The developer answered on 2026-12-06. The options are agent-prepared and none was marked Recommended. Each selection and note is the developer's, verbatim.

**Draft:** `.planning/phases/75-disclosure-semantics-gate/75-DRAFT-semantics-table.json` at commit 697db716708f84ed510ffe1a2c0df02198515cfa, sha256 77f922e5617a1ffb1d31dfecf31cceb0fc03249a5c90661508fc29da18cfc672, draft_version 1.

**Rendering shown:** `.planning/phases/75-disclosure-semantics-gate/75-DRAFT-semantics-table.md` at commit 697db716708f84ed510ffe1a2c0df02198515cfa, sha256 6827cfef5f1e614b1c13fe31845c9e33e100190d31667df58900141d9c5473f6.

**Questions printed from:** `tests/test_demo5_semantics_checkpoint.py` at commit c5e672e9bb1bdfe5ceb04784c6f8a9f907dd47b8.

## C1 -- HUMAN_REVIEW_REQUIRED as unresolved, against D21-04

**Question (verbatim):** "Cluster C1: is HUMAN_REVIEW_REQUIRED reported as unresolved? This narrows D21-04, whose unresolved set holds UNSUPPORTED, HUMAN_REVIEW_REQUIRED and AUTHORITY_GAP, to HUMAN_REVIEW_REQUIRED alone. Rows: [R001 control_result.outcome=HUMAN_REVIEW_REQUIRED/PRESENCE_OBSERVED_HUMAN_REVIEW -> unresolved]. You have the full rendering of the draft at commit 697db716708f84ed510ffe1a2c0df02198515cfa. Your answer rules only the rows listed in this question. Any answer other than the adopt option, including a typed answer or added notes, is redrafted and shown back to you for confirmation before it counts (D75-12). The options are agent-prepared."

**Options offered, in order:** `Adopt as drafted` -- "HUMAN_REVIEW_REQUIRED is reported as unresolved, and UNSUPPORTED and AUTHORITY_GAP keep the categories drafted for them elsewhere."; `Keep D21-04 unresolved` -- "Unresolved keeps D21-04's wider set, so UNSUPPORTED, HUMAN_REVIEW_REQUIRED and AUTHORITY_GAP are all reported as unresolved."; `Leave unruled` -- "This cluster stays unruled and is asked again at a later sitting.".

**Selected (verbatim):** "Adopt as drafted"

**Free-text notes (verbatim):** none

**Answer type:** option

**Status:** adopted

**Rows covered:** R001

## C2 -- The Gate-2 evidence stops

**Question (verbatim):** "Cluster C2: where do the six Gate-2 evidence stops go? Each row shows the category the draft proposes for it. Rows: [R002 control_result.outcome=UNSUPPORTED/EVIDENCE_UNSUPPORTED -> unsupported; R003 control_result.outcome=UNSUPPORTED/EVIDENCE_TAMPERED -> unassessed; R004 control_result.outcome=UNSUPPORTED/EVIDENCE_MISSING -> unassessed; R005 control_result.outcome=UNSUPPORTED/EVIDENCE_CONFLICTING -> unassessed; R006 control_result.outcome=UNSUPPORTED/EVIDENCE_MALFORMED -> unassessed; R007 control_result.outcome=UNSUPPORTED/EVIDENCE_INSUFFICIENT -> unassessed]. You have the full rendering of the draft at commit 697db716708f84ed510ffe1a2c0df02198515cfa. Your answer rules only the rows listed in this question. Any answer other than the adopt option, including a typed answer or added notes, is redrafted and shown back to you for confirmation before it counts (D75-12). The options are agent-prepared."

**Options offered, in order:** `Adopt as drafted` -- "The six Gate-2 evidence stops take the categories the draft proposes for them."; `All six as blocked` -- "All six Gate-2 evidence stops are reported as blocked."; `All six as unresolved` -- "All six Gate-2 evidence stops are reported as unresolved."; `Leave unruled` -- "This cluster stays unruled and is asked again at a later sitting.".

**Selected (verbatim):** "Adopt as drafted"

**Free-text notes (verbatim):** none

**Answer type:** option

**Status:** adopted

**Rows covered:** R002, R003, R004, R005, R006, R007

## C3 -- AUTHORITY_GAP and its three reasons

**Question (verbatim):** "Cluster C3: which category do AUTHORITY_GAP and its three reasons take? The value is schema-legal, but the code never emits it. Rows: [R008 control_result.outcome=AUTHORITY_GAP/EVIDENCE_AUTHORITY_MISSING -> unresolved; R009 control_result.outcome=AUTHORITY_GAP/EVIDENCE_AUTHORITY_SOURCES_DISAGREE -> unresolved; R010 control_result.outcome=AUTHORITY_GAP/EVIDENCE_AUTHORITY_CANDIDATE_ONLY -> unresolved]. You have the full rendering of the draft at commit 697db716708f84ed510ffe1a2c0df02198515cfa. Your answer rules only the rows listed in this question. Any answer other than the adopt option, including a typed answer or added notes, is redrafted and shown back to you for confirmation before it counts (D75-12). The options are agent-prepared."

**Options offered, in order:** `Adopt as drafted` -- "AUTHORITY_GAP and its three reasons take the category the draft proposes, as schema-legal values the code never emits."; `AUTHORITY_GAP as unsupported` -- "AUTHORITY_GAP is reported as unsupported, whatever its reason."; `Leave unruled` -- "This cluster stays unruled and is asked again at a later sitting.".

**Selected (verbatim):** "Adopt as drafted"

**Free-text notes (verbatim):** none

**Answer type:** option

**Status:** adopted

**Rows covered:** R008, R009, R010

## C4 -- NOT_APPLICABLE

**Question (verbatim):** "Cluster C4: which category does NOT_APPLICABLE take? The value is schema-legal, but the code never emits it. Rows: [R011 control_result.outcome=NOT_APPLICABLE -> no category]. You have the full rendering of the draft at commit 697db716708f84ed510ffe1a2c0df02198515cfa. Your answer rules only the rows listed in this question. Any answer other than the adopt option, including a typed answer or added notes, is redrafted and shown back to you for confirmation before it counts (D75-12). The options are agent-prepared."

**Options offered, in order:** `Adopt as drafted` -- "NOT_APPLICABLE takes the category the draft proposes, as a schema-legal value the code never emits."; `NOT_APPLICABLE as unassessed` -- "NOT_APPLICABLE is reported as unassessed."; `Leave unruled` -- "This cluster stays unruled and is asked again at a later sitting.".

**Selected (verbatim):** "Adopt as drafted"

**Free-text notes (verbatim):** none

**Answer type:** option

**Status:** adopted

**Rows covered:** R011

## C5 -- COMPARISON_NOT_COMPARABLE and EVALUATOR_BINDING_ABSENT

**Question (verbatim):** "Cluster C5: which categories do COMPARISON_NOT_COMPARABLE and EVALUATOR_BINDING_ABSENT take? Rows: [R012 control_result.outcome=UNSUPPORTED/COMPARISON_NOT_COMPARABLE -> unsupported; R013 control_result.outcome=UNSUPPORTED/EVALUATOR_BINDING_ABSENT -> unassessed]. You have the full rendering of the draft at commit 697db716708f84ed510ffe1a2c0df02198515cfa. Your answer rules only the rows listed in this question. Any answer other than the adopt option, including a typed answer or added notes, is redrafted and shown back to you for confirmation before it counts (D75-12). The options are agent-prepared."

**Options offered, in order:** `Adopt as drafted` -- "COMPARISON_NOT_COMPARABLE and EVALUATOR_BINDING_ABSENT take the categories the draft proposes for them."; `Both as unsupported` -- "Both are reported as unsupported."; `Both as unassessed` -- "Both are reported as unassessed."; `Leave unruled` -- "This cluster stays unruled and is asked again at a later sitting.".

**Selected (verbatim):** "Adopt as drafted"

**Free-text notes (verbatim):** none

**Answer type:** option

**Status:** adopted

**Rows covered:** R012, R013

## C6 -- The run-level axis: terminal state, reason code, stopped_at and NOT_EVALUATED

**Question (verbatim):** "Cluster C6: the run state stands as a separate run-level axis, with display texts for a FAILED run and a BLOCKED run (P2). Two consequences follow: under the separate run axis the roadmap category "blocked" has no member in the draft, and NOT_EVALUATED under a BLOCKED run is offered as "blocked" in an alternative option. Rows: [R014 terminal.terminal_state=SEALED -> no category; R015 terminal.terminal_state=BLOCKED -> no category; R016 terminal.terminal_state=FAILED -> no category; R017 terminal.reason_code=SVC_APPLICABILITY_NOT_BOUND/BLOCKED -> no category; R018 terminal.reason_code=SVC_FIXTURE_MANIFEST_UNREADABLE/BLOCKED -> no category; R019 terminal.reason_code=SVC_FIXTURE_CORPUS_MISMATCH/BLOCKED -> no category; R020 terminal.reason_code=SVC_BOUND_FILES_NOT_PINNED/BLOCKED -> no category; R021 terminal.reason_code=SVC_RESUME_INPUT_CHANGED/BLOCKED -> no category; R022 terminal.reason_code=SVC_RESUME_AUTHORIZATION_REFUSED/BLOCKED -> no category; R023 terminal.reason_code=SVC_FIXTURE_ASSEMBLY_REFUSED/FAILED -> no category; R024 terminal.reason_code=SVC_PACKAGE_PUBLISH_REFUSED/FAILED -> no category; R025 terminal.reason_code=SVC_RUN_RAISED_UNEXPECTEDLY/FAILED -> no category; R026 terminal.reason_code=SVC_BOUND_FILES_CHANGED_DURING_RUN/FAILED -> no category; R027 terminal.reason_code=SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION/FAILED -> no category; R028 terminal.reason_code=null/SEALED -> no category; R029 terminal.stopped_at=RECEIVED/BLOCKED -> no category; R030 terminal.stopped_at=VALIDATED/BLOCKED -> no category; R031 terminal.stopped_at=AUTHORIZED/BLOCKED -> no category; R032 terminal.stopped_at=CONSUMED/FAILED -> no category; R033 terminal.stopped_at=ACQUIRING/FAILED -> no category; R034 terminal.stopped_at=EVALUATING/FAILED -> no category; R035 terminal.stopped_at=null/SEALED -> no category; R036 control_accounting.accounting_state=NOT_EVALUATED/BLOCKED -> unassessed; R037 control_accounting.accounting_state=NOT_EVALUATED/FAILED -> unassessed]. You have the full rendering of the draft at commit 697db716708f84ed510ffe1a2c0df02198515cfa. Your answer rules only the rows listed in this question. Any answer other than the adopt option, including a typed answer or added notes, is redrafted and shown back to you for confirmation before it counts (D75-12). The options are agent-prepared."

**Options offered, in order:** `Adopt as drafted` -- "The run state stays a separate axis with the drafted display texts, so no row carries the category "blocked"."; `NOT_EVALUATED under BLOCKED as blocked` -- "Controls left NOT_EVALUATED by a BLOCKED run are reported as "blocked", and the rest of the run axis stays as drafted."; `Fold run states into categories` -- "The run states are folded into the control categories instead of standing as a separate axis, and the rows are redrafted to show how."; `Leave unruled` -- "This cluster stays unruled and is asked again at a later sitting.".

**Selected (verbatim):** "Adopt as drafted"

**Free-text notes (verbatim):** none

**Answer type:** option

**Status:** adopted

**Rows covered:** R014, R015, R016, R017, R018, R019, R020, R021, R022, R023, R024, R025, R026, R027, R028, R029, R030, R031, R032, R033, R034, R035, R036, R037

## C7 -- The evidence-origin axis

**Question (verbatim):** "Cluster C7: evidence origin stands as a separate axis, with four labels and their display texts (Q7). Rows: [R038 evidence_origin=target-fetched -> no category; R039 evidence_origin=synthetic fixture -> no category; R040 evidence_origin=supplied placeholder -> no category; R041 evidence_origin=mixed -> no category]. You have the full rendering of the draft at commit 697db716708f84ed510ffe1a2c0df02198515cfa. Your answer rules only the rows listed in this question. Any answer other than the adopt option, including a typed answer or added notes, is redrafted and shown back to you for confirmation before it counts (D75-12). The options are agent-prepared."

**Options offered, in order:** `Adopt as drafted` -- "Evidence origin stays a separate axis with the four drafted labels and display texts."; `Leave unruled` -- "This cluster stays unruled and is asked again at a later sitting.".

**Selected (verbatim):** "Adopt as drafted"

**Free-text notes (verbatim):** none

**Answer type:** option

**Status:** adopted

**Rows covered:** R038, R039, R040, R041

## C8 -- Open patterns, printed verbatim

**Question (verbatim):** "Cluster C8: cause_code and the trailing applicability-record code are open patterns, printed verbatim with no category. Rows: [R042 terminal.cause_code=[A-Z][A-Z0-9_]{2,63} -> no category; R043 rationale.condition_codes.trailing_applicability_code=[A-Z][A-Z0-9_]{2,63} -> no category]. You have the full rendering of the draft at commit 697db716708f84ed510ffe1a2c0df02198515cfa. Your answer rules only the rows listed in this question. Any answer other than the adopt option, including a typed answer or added notes, is redrafted and shown back to you for confirmation before it counts (D75-12). The options are agent-prepared."

**Options offered, in order:** `Adopt as drafted` -- "cause_code and the trailing applicability-record code are printed verbatim with no category."; `Leave unruled` -- "This cluster stays unruled and is asked again at a later sitting.".

**Selected (verbatim):** "Adopt as drafted"

**Free-text notes (verbatim):** none

**Answer type:** option

**Status:** adopted

**Rows covered:** R042, R043

## C9 -- UNSUPPORTED split by gate: Gate 1 unassessed, Gate 3 unsupported

**Question (verbatim):** "Cluster C9: UNSUPPORTED is split by gate, into unassessed for the Gate-1 codes and unsupported for the Gate-3 codes. Rows: [R044 control_result.outcome=UNSUPPORTED/APPLICABILITY_RECORD_ABSENT -> unassessed; R045 control_result.outcome=UNSUPPORTED/APPLICABILITY_RECORD_MALFORMED -> unassessed; R046 control_result.outcome=UNSUPPORTED/APPLICABILITY_SOURCE_UNSTAMPED -> unassessed; R047 control_result.outcome=UNSUPPORTED/EVALUATOR_NOT_INVOKED -> unassessed; R048 evaluator_output.input_problem=EVIDENCE_BUNDLE_MALFORMED -> unassessed; R049 control_result.outcome=UNSUPPORTED/CRITERIA_MALFORMED -> unsupported; R050 control_result.outcome=UNSUPPORTED/CRITERION_NOT_ADMITTED -> unsupported; R051 control_result.outcome=UNSUPPORTED/CRITERION_NOT_DEVELOPER_RULED -> unsupported; R052 control_result.outcome=UNSUPPORTED/THRESHOLD_NOT_DEVELOPER_RULED -> unsupported; R053 control_result.outcome=UNSUPPORTED/PATTERN_NOT_DEVELOPER_RULED -> unsupported; R054 control_result.outcome=UNSUPPORTED/READING_NOT_DEVELOPER_RULED -> unsupported; R055 control_result.outcome=UNSUPPORTED/OWNER_ISSUED_RECORD_ONLY -> unsupported; R056 control_result.outcome=UNSUPPORTED/SHAPE_UNKNOWN -> unsupported; R057 control_result.outcome=UNSUPPORTED/EMS_ISSUED_RECORD_ONLY -> unsupported; R058 control_result.outcome=UNSUPPORTED/CTRL_033_UNSUPPORTED_BY_DESIGN_RULED -> unsupported]. You have the full rendering of the draft at commit 697db716708f84ed510ffe1a2c0df02198515cfa. Your answer rules only the rows listed in this question. Any answer other than the adopt option, including a typed answer or added notes, is redrafted and shown back to you for confirmation before it counts (D75-12). The options are agent-prepared."

**Options offered, in order:** `Adopt as drafted` -- "UNSUPPORTED is split by gate: the Gate-1 rows as unassessed and the Gate-3 rows as unsupported, as drafted."; `No split: all as unsupported` -- "Every UNSUPPORTED row is reported as unsupported, whatever the gate."; `Leave unruled` -- "This cluster stays unruled and is asked again at a later sitting.".

**Selected (verbatim):** "Adopt as drafted"

**Free-text notes (verbatim):** none

**Answer type:** option

**Status:** adopted

**Rows covered:** R044, R045, R046, R047, R048, R049, R050, R051, R052, R053, R054, R055, R056, R057, R058

## BULK -- Uncontested rows, asked together as adopt-as-drafted

**Question (verbatim):** "Uncontested rows: are they adopted as drafted? Rows: [R059 control_result.outcome=PASS/CRITERION_MATCHED -> criterion matched; R060 control_result.outcome=FAIL/FIELD_VALUE_MISMATCH -> failed; R061 control_result.outcome=FAIL/ARTIFACT_NOT_OBSERVED -> failed; R062 evaluator_output.input_problem=null -> no category; R063 evaluator_output.applicability_source=EMS_AUTHORITY -> no category; R064 evaluator_output.applicability_source=TEST_ONLY_SEAM -> no category; R065 evaluator_output.applicability_source=null -> no category; R066 control_result.authority_gap_reason=null -> no category; R067 control_accounting.accounting_state=EVALUATED/SEALED -> no category; R068 terminal.cause_code=null -> no category]. You have the full rendering of the draft at commit 697db716708f84ed510ffe1a2c0df02198515cfa. Your answer rules only the rows listed in this question. Any answer other than the adopt option, including a typed answer or added notes, is redrafted and shown back to you for confirmation before it counts (D75-12). The options are agent-prepared."

**Options offered, in order:** `Adopt the uncontested rows as drafted` -- "The listed uncontested rows are adopted with their drafted categories."; `Leave unruled` -- "The uncontested rows stay unruled and are asked again at a later sitting.".

**Selected (verbatim):** "Adopt the uncontested rows as drafted"

**Free-text notes (verbatim):** none

**Answer type:** option

**Status:** adopted

**Rows covered:** R059, R060, R061, R062, R063, R064, R065, R066, R067, R068

## EXCL -- Excluded vocabularies

**Question (verbatim):** "Excluded vocabularies: the draft leaves these vocabularies out of the table because a run-service package does not carry them. Each is listed with its reason. Each is a drafting choice and is not ruled until you rule it (D75-09). Rows: [X01 DEMO-1A/1B run_status (NO_CONTROL_RESOLVED, ALL_SCOPED_CONTROLS_RESOLVED, SOME_SCOPED_CONTROLS_UNRESOLVED) -- A different contract: a DEMO-1A/1B package value that a DEMO-3 run-service package never carries.; X02 DEMO-0 machine_support_state -- A DEMO-0 support-matrix value, not in the package.; X03 Journal request-refusal codes (REQUEST_, PROFILE_ and AUTHORIZATION_ refusals) -- They describe a refused request, not a run, and are not in a run directory.; X04 Envelope and exit codes (SVC_AUTHORIZATION_EXPIRED, SVC_CONSUMPTION_RECORD_EXISTS, SVC_ARGUMENTS_REFUSED and the exit statuses) -- Process-level answers of the entry point, not persisted in the run directory.; X05 The support dimension (fixture_evaluable and live_reachable, with their reasons) -- Design inputs, not in the package; derivable from the design records if ever shown.; X06 Retained-index origin (RETAINED_GITHUB_RESPONSE, FIXTURE_SUPPLIED) -- In the retained set, not the store. It feeds the C7 evidence-origin labels, which are drafted instead.; X07 Event entered_state progress values (RECEIVED, VALIDATED, AUTHORIZED, CONSUMED, ACQUIRING, EVALUATING) -- Lifecycle progress in the event chain. The report shows the final state and stopped_at (C6), which carry these values where a run stopped.; X08 record_kind consts (package, terminal record, manifest, event and journal kinds) -- Constant record identifiers, not outcomes; shown, if at all, verbatim as record metadata.]. You have the full rendering of the draft at commit 697db716708f84ed510ffe1a2c0df02198515cfa. Your answer rules only the rows listed in this question. Any answer other than the adopt option, including a typed answer or added notes, is redrafted and shown back to you for confirmation before it counts (D75-12). The options are agent-prepared."

**Options offered, in order:** `Adopt the exclusions as drafted` -- "The listed vocabularies stay out of the table, for the reasons given."; `Leave unruled` -- "The exclusions stay unruled and are asked again at a later sitting.".

**Selected (verbatim):** "Adopt the exclusions as drafted"

**Free-text notes (verbatim):** none

**Answer type:** option

**Status:** adopted

**Rows covered:** X01, X02, X03, X04, X05, X06, X07, X08

## Clusters not asked in this sitting

None.

**Amendment requested:** none

**Unruled after this sitting:** none
