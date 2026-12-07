# Phase 75: Disclosure & Semantics Gate - Context

**Gathered:** 2026-12-06
**Status:** Ready for planning

**Relay path.** `/gsd-discuss-phase 75` was run by the developer in the main session. The orchestrator asked every
question below through its own `AskUserQuestion`: one area-selection call (multiSelect), one four-question call and
one two-question call (all `multiSelect` false). No subagent sat between any question and its answer. Every
selection was the option marked "(Recommended)". No free-text notes were given. The verbatim log is in
`75-DISCUSSION-LOG.md`.

These are discuss-phase implementation decisions inside the ruled v7.0 scope. They are **not** the D5SEM-02 ruling,
which is made only at the blocking checkpoint this phase plans.

<domain>
## Phase Boundary

Phase 75 delivers two things:
1. **An appended, dated disclosure record** of the v6.7 synthetic-evidence finding (D5DIS-01). It lists the evidence
   origin of each of the 21 v6.7 controls, and a named test re-derives the list.
2. **A drafted semantics table** (D5SEM-01) that the developer rules on at a blocking `checkpoint:human-verify`
   (D5SEM-02). The ruling is asked by the orchestrator and recorded verbatim. It is never auto-approved, even under
   U1.

**Not in this phase:**
- no renderer, report, read-model or schema code (Phase 76 onward);
- no data file the report reads (D5SEM-03 is Phase 76);
- no read of the v6.7 store or retained set (Q10 grants that to the Phase 78 render only);
- no edit to any v6.7 record, `run_service_*` or `demo3_*` module.

</domain>

<decisions>
## Implementation Decisions

### Disclosure test inputs (D5DIS-01)
- **D75-01:** The disclosure test reads only in-repo inputs:
  - the committed `tests/demo3_run_fixtures/clean/manifest.json`, which has 20 slot-keyed `fixture:synthetic` records
    in `records[]` and 4 `supplied[]` records with `provenance.issuer` FIXTURE_SYNTHETIC;
  - the retained-slot constant `run_service_retained.WORKFLOW_SLOTS` (S033/S039/S042_WORKFLOW_BLOB), imported and not
    retyped.

  From these it derives:
  - target-fetched: 033 and 042;
  - mixed: 039, which has one synthetic record and one workflow slot;
  - supplied placeholder: 030, 052, 062 and 075;
  - synthetic fixture: the 13 controls Q7 names.

  It asserts that the derived list equals the list in the disclosure record.
- **D75-02:** The test has no skip-when-absent leg and reads nothing outside the repository. The cross-check against
  the real retained set belongs to the Phase 78 render, which Q10 covers. A test that read the real set would widen
  Q10 and need a ruling.
- **D75-03:** The same test, or a sibling, asserts `git diff --quiet` on the v6.7 records the requirement names:
  74-OUTCOME.md, `docs/v67_run_package/WALKTHROUGH.md` and the other v6.7 records. The planner names the exact path
  list, and the record is appended, never edited in.

### Draft table form (D5SEM-01)
- **D75-04:** The draft's unit is a row keyed by field and value. Where the condition code decides the category, the
  row is keyed by the (outcome, condition_code) pair. Example: UNSUPPORTED with a Gate-1 code is a different row from
  UNSUPPORTED with a Gate-3 code. The open-pattern `cause_code` is one row, "printed verbatim, no category", not an
  enumeration.
- **D75-05:** The draft is committed as JSON in the phase directory, with a Markdown rendering of the same rows for
  the developer to read at the checkpoint. The JSON is the source and the Markdown is generated from it, or checked
  equal to it.
- **D75-06:** A named completeness test enumerates the vocabulary from the code constants and asserts that every
  value, including schema-legal but never-emitted values, has exactly one row:
  - outcome tokens;
  - condition-code constants in `demo3_control_evaluators.py`;
  - `run_service_terminal.STATE_OF_CODE`, final states and `stopped_at` states;
  - `input_problem`, `authority_gap_reason`, `accounting_state`, `applicability_source`.

  It also asserts that every row's value exists in the code, so there is no phantom row. Where possible it imports
  the constants rather than retyping them, and a schema-only value is read from the schema file. This is not renderer
  code.

### Drafting stance
- **D75-07:** Control-outcome rows map to the six roadmap words (unassessed, unsupported, unresolved, blocked, failed,
  and "criterion matched" in place of "compliant", per Q9), or to "no category" with a reason.
- **D75-08:** Run-level state (SEALED, BLOCKED, FAILED, with reason_code and stopped_at) and evidence origin
  (target-fetched, synthetic fixture, supplied placeholder, mixed) are drafted as **separate axes**, not folded into
  the outcome categories. A failed run can then never be read as a FAIL control (pick P2).
- **D75-09:** Every departure from a plain six-word mapping is marked `PROPOSAL` in the draft and asked at the
  checkpoint, never decided by the draft. Examples: the separate axes, narrowing D21-04's "unresolved", and placing
  the Gate-2 stops.

### Checkpoint shape (D5SEM-02)
- **D75-10:** The developer sees the full Markdown rendering of the draft first. The ruling is then asked **one
  question per contested cluster**, at least these:
  1. HUMAN_REVIEW_REQUIRED as "unresolved" against D21-04's {UNSUPPORTED, HRR, AUTHORITY_GAP};
  2. the Gate-2 evidence stops (EVIDENCE_MISSING, TAMPERED, CONFLICTING, MALFORMED, INSUFFICIENT; and
     EVIDENCE_UNSUPPORTED);
  3. AUTHORITY_GAP with its three reasons, and NOT_APPLICABLE;
  4. COMPARISON_NOT_COMPARABLE and EVALUATOR_BINDING_ABSENT;
  5. run-level FAILED/BLOCKED naming and the separate run and origin axes (D75-08).

  A final question asks "adopt the uncontested rows as drafted". The planner may split a cluster further, but may
  not merge clusters.
- **D75-11:** Each question is asked by the orchestrator's own `AskUserQuestion` in the main session, never by a
  subagent. The record states the relay path and gives each question, its options and the selected option verbatim.
  The checkpoint task is `checkpoint:human-verify`, blocking, and not auto-approvable whatever
  `workflow.auto_advance` or U1 says.

### Partial ruling
- **D75-12:** A partial ruling closes only the clusters it answers. Answered clusters are recorded and closed. The
  agent redrafts only the open or amended clusters, and they are asked again at a later sitting. **Phase 75 stays
  open until every row is ruled**, so Phase 76 never starts on an unruled row. An amendment given as free text is
  turned into rows and shown back to the developer for confirmation before it counts.

### Placement
- **D75-13:** The draft JSON, its Markdown rendering, the disclosure record and the checkpoint record all live in
  `.planning/phases/75-disclosure-semantics-gate/`. The ruled table moves to the report-read data file in Phase 76
  (D5SEM-03).
- **D75-14:** Both new test files (disclosure and completeness) are pure-read and fast, well under a second each.
  Each is assigned to a shard in `tests/suite_shards.json` by the plan that creates it, from measured duration (pick
  P4). The plan's verify set includes `tests/test_suite_shard_partition.py`.

### Claude's Discretion
- File names of the disclosure record, the draft and the checkpoint record. They follow the repo's
  `75-<KIND>-<topic>.md/.json` convention.
- Wording of the disclosure record, within D5DIS-01: it states that the listed PASS and HUMAN_REVIEW_REQUIRED results
  describe the committed fixture, not RiskMVP.
- The exact JSON shape of draft rows, provided each row carries field, value (or outcome/code pair), proposed
  category or "no category", reason, whether the value is emitted or schema-only, and a source citation (file:line or
  constant name).
- Test names, provided each threat row and each requirement cites the named test (CLAUDE.md threat-model rule).
- Plan split: for example, 75-01 disclosure and 75-02 draft plus completeness test plus checkpoint, or a separate
  checkpoint plan.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and requirements
- `.planning/v7.0-MILESTONE-START-RULINGS.md`: Q1-Q10 verbatim, U1, and picks P1-P4. Q7 (disclose + label), Q8
  (blocking checkpoint in Phase 75), Q9 ("PASS (criterion matched)") and Q10 (read scope) bind this phase.
- `.planning/REQUIREMENTS.md`: D5DIS-01, D5SEM-01 and D5SEM-02 (this phase), and D5SEM-03 (Phase 76, which consumes
  the ruling).
- `.planning/ROADMAP.md` § Phase 75: goal and the three success criteria.
- `CLAUDE.md`: § Threat models (named enforcing checks), § Human checkpoints (never agent-ruled, never auto-approved,
  partial rulings close only what they rule), § Environment invariants and § Scope.

### Research (agent-written, not binding)
- `.planning/research/v7.0/RESEARCH.md`:
  - §0 headline findings;
  - §1.1 vocabulary inventory, which is the minimum value set for the draft;
  - §1.2 measured v6.7 values;
  - §1.3 draft mapping and unmapped items 1-7, which are the contested clusters;
  - §2 existing approved semantics, including D21-04, RESULT-01..05 and the Phase 34 forks;
  - §5 synthetic controls;
  - §8 traps.

### Existing semantics records the draft must cite
- `.planning/milestones/v4.0-REQUIREMENTS.md:169-194`: RESULT-01..05.
- `src/hayes_verify/demo1a_contracts.py:280-331`: D21-01..04 `UNRESOLVED_OUTCOMES` and `SUCCESS_SHAPED_WORDS`.
- `docs/demo3/DESIGN_RULING_RECORD.json`: Phase 34 forks (VOCABULARY, PRESENCE_ONLY, NO_CRITERION_OUTCOME, CTRL_033).
- `.planning/v6.6-MILESTONE-START-RULINGS.md:76-82`: v6.6 Q6, which disclosed only four synthetic controls.

### Disclosure inputs and protected records
- `tests/demo3_run_fixtures/clean/manifest.json`: the committed fixture; `records[]` 20, `supplied[]` 4.
- `src/hayes_verify/run_service_retained.py:59-66`: `ORIGIN_*`, `RETAINED_SOURCE_PREFIX`, `WORKFLOW_SLOTS`.
- `src/hayes_verify/run_service_terminal.py:156-170`: `SYNTHETIC_CONTROLS_LABEL`, `KNOWN_LIMITATIONS`. Read-only;
  never edited (pick P1).
- The v6.7 records that must stay byte-unchanged: `.planning/phases/74-the-one-run-records-developer-run-consumption-and-outcome/74-OUTCOME.md`,
  `docs/v67_run_package/WALKTHROUGH.md` and the other v6.7 records the planner enumerates.

### Vocabulary sources for the completeness test
- `src/hayes_verify/demo3_control_evaluators.py:48-53,98-143`: outcome tokens and condition codes.
- `src/hayes_verify/run_service_terminal.py:79-153`: accounting states, `STATE_OF_CODE`, `stopped_at`.
- `src/hayes_verify/run_service_lifecycle.py:20-61`: final and lifecycle states.
- `docs/demo3/EVALUATOR_OUTPUT.schema.json`: schema-legal values (AUTHORITY_GAP, NOT_APPLICABLE,
  `authority_gap_reason`).

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `run_service_retained.WORKFLOW_SLOTS`, `ORIGIN_RETAINED`, `ORIGIN_FIXTURE`, `RETAINED_SOURCE_PREFIX`: import them
  for the disclosure derivation.
- `run_service_terminal.STATE_OF_CODE` (11 entries) and `FINAL_STATES`: the enumerable run-level vocabulary.
- `tests/test_v67_outcome_record.py`: precedent for a test over a v6.7 written record. It gets the consumption-record
  name through `run_service_store.V67_CONSUMPTION_RECORD_NAME`, never as a literal.

### Established Patterns
- Rulings are recorded verbatim, with the question, options, selection and relay path. See
  `.planning/v7.0-MILESTONE-START-RULINGS.md` and `73-CHECKPOINT-*.md` for the shape.
- Every constraint has a named negative control observed firing. For the completeness test: plant a missing row and a
  phantom row.

### Integration Points and traps (research §8)
- The new test files belong in the `tests/suite_shards.json` assignment, under `test_suite_shard_partition.py`.
- Consumption-record sweeps: never write the v6.7 record or marker name as a string literal, fragmented or not, and
  never bind `monkeypatch` as a `with` target (`test_v67_consumption_record.py`, `test_demo1b_consumption_record.py`).
- Line-length gate: run `tests/test_lint_line_length_regression.py` after ruff. A committed planning script must be
  `.py.txt`, and no `.py` file goes under `.planning/`.
- `.gitignore` is pinned and must never be edited.
- No new `src/hayes_verify` module is expected in this phase. If one appears, D5GOV-01's prefix and Phase 15
  discovery-token rules apply (`demo5_`, never `applicability_state` or `live_evaluat`).

</code_context>

<specifics>
## Specific Ideas

- The draft's contested clusters should be exactly research §1.3's unmapped items 1-7, plus the D21-04 narrowing. No
  cluster may be hidden inside an "uncontested" bulk adoption.
- The checkpoint record must state plainly that rows not yet ruled are unruled. It records no inferred approval.

</specifics>

<deferred>
## Deferred Ideas

- Committing the ruled table as the data file the report reads, with the unknown-token refusal and the "compliant"
  sweep: D5SEM-03, Phase 76.
- A real-retained-set cross-check of the disclosure list: belongs to the Phase 78 render (Q10).
- Why the run service bound synthetic records for 13 controls: DEMO-8 readiness (Q7).

</deferred>

---

*Phase: 75-disclosure-semantics-gate*
*Context gathered: 2026-12-06*
