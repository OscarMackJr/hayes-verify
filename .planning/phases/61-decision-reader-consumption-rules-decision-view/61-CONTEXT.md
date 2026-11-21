# Phase 61: Decision Reader -- Consumption Rules & Decision View - Context

**Gathered:** 2026-11-21
**Status:** Ready for planning

<domain>
## Phase Boundary

EREAD-01, EVIEW-01 and EREG-01 (ROADMAP Phase 61 SC1-SC5). The phase is fixture-only (Q1) and adds new files only
(Q9).

- **EREAD-01.** A new module `src/hayes_verify/ems_v2_decision_reader.py` reads the v2 authority at the pin and
  applies the three consumption rules exactly:
  - `NO_RULE_WILL_BE_PUBLISHED` is a decision, never "not applicable";
  - `NOT_YET_DECIDED` shows as undecided;
  - `UNKNOWN` never resolves to not-applicable.

  It takes the Phase 60 record `docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json` as input.
- **EVIEW-01.** A committed decision view under `docs/ems_v2/` covers the 80 controls, and a test regenerates it and
  fails on any byte difference. It is not wired into the evaluators or the run service (Q8):
  `git grep -l ems_v2_decision_reader -- src` lists only the module itself.
- **SC2.** A test runs the reader over the vendored 2.0.3 copy and the Phase 60 record. The view's per-state counts
  are the ones read from the copy, not taken from the EMS notice.
- **EREG-01 / SC4-SC5.**
  - The Phase 59 new-files-only checks against `2237ab9d23` still print nothing for existing files. The R59-01
    shard-3 row-append is the one exception.
  - Runs A and B at the phase end show no outcome change against `59-EREG-BASELINE-RUN.txt`, or each change goes to
    the developer per test.
  - A written record states the EREG-01 result for each of Phases 59, 60 and 61.
  - EREG-01 is verified here. The milestone then ends with the audit and the close rulings. There is no gate packet
    and no full governed suite (Q3).

Permitted new paths (Q9, `.planning/v6.4-DISPATCH-RULE.md`):
- `src/hayes_verify/ems_v2_decision_reader.py`;
- `schemas/ems_v2_*.schema.json`;
- `tests/test_ems_v2_*.py`;
- `tests/fixtures/ems_v2/`;
- `docs/ems_v2/`;
- `.planning/` records.

The one existing-file edit allowed is R59-01: a sorted shard-3 row in `tests/suite_shards.json` for each new
`tests/test_ems_v2_*.py`, in the same commit (R59-03).

Not in this phase:
- wiring the reader into any evaluator, profile, run service or CLI (Q8);
- any edit to an existing `src/`, `schemas/`, `tests/`, `scripts/` or `docs/` file, or to `.gitignore` or
  `CLAUDE.md`;
- any change to the v1 chain at 62a8955 (Q5);
- any run, push, merge, dispatch or binding activation (CLAUDE.md § Scope).
</domain>

<decisions>
## Implementation Decisions

The phase's content is fixed by the milestone-start rulings (E4, Q1, Q5, Q7, Q8, Q9, Q11). This discussion asked
only "how" questions. On 2026-11-21 the developer selected all four offered areas, then answered six questions in two
`AskUserQuestion` calls, through the orchestrator's own `AskUserQuestion` in the main session. The selections are
quoted verbatim here. The questions and every option are in `61-DISCUSSION-LOG.md`.

### UNKNOWN vs the per-control field
- **D61-01:** "Resolution table (Recommended)".
  - The decision state governs, as the copy's flag `not_applicable_semantics.decision_state_governs_resolved_result:
    true` says.
  - UNKNOWN matters only for a field that a published rule names. That is the `resolution` row
    `ANY_NAMED_FIELD_UNKNOWN` under `RULE_PUBLISHED`, which gives `APPLICABILITY_UNRESOLVED`.
  - Each control's `classification_prerequisites` and `classification_unknown_treatment` are shown verbatim and are
    not applied.
  - `NO_RULE_WILL_BE_PUBLISHED` stays a decision, resolved by its `resolution` row (`ALWAYS`, giving `APPLICABLE`).
  - The resolved result comes from the copy's `resolution` rows by code, never from a constant written by hand.

### What the reader outputs
- **D61-02:** "State and result (Recommended)". Each control shows:
  - its `not_applicable_decision_state`;
  - the resolved applicability for RiskMVP from the Phase 60 facts (`APPLICABLE`, `NOT_APPLICABLE` or
    `APPLICABILITY_UNRESOLVED`);
  - the `resolution` row that produced it.

  Measured expectation for RiskMVP, with all eight facts `KNOWN_TRUE`: EMS-CTRL-030, EMS-CTRL-039 and EMS-CTRL-052
  resolve to `APPLICABLE` (`ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET`), the 18 `NO_RULE_WILL_BE_PUBLISHED`
  controls to `APPLICABLE`, and the 59 `NOT_YET_DECIDED` controls to `APPLICABILITY_UNRESOLVED`. The planner
  pre-registers these figures and the test measures them, as Phase 59 and Phase 60 did.
- **D61-03:** "Name, rule, default (Recommended)". Besides `control_id` and the decision, each row carries
  `control_name`, the `not_applicable_rule` (or none) and `default_applicability_result`, all copied verbatim from the
  copy.

### Reader input and refusal
- **D61-04:** "Pure, bytes in (Recommended)".
  - The reader is a pure function over the authority bytes and the record bytes. It uses no git, no subprocess, no
    `os.environ` and no network.
  - A thin loader reads the two files under `docs/ems_v2/`. The pin record's blob check stays in the Phase 59 tests.
  - Tests use synthetic authority documents written to throwaway directories (`tmp_path`, the D22-08 precedent), plus
    the vendored copy for SC2.
- **D61-05:** "Refuse the whole read (Recommended)".
  - On an unexpected shape the reader raises with the reason and produces no view. Examples: a decision state outside
    the three; a rule naming a field outside `rule_condition_fields` or inside `fields_not_usable_in_rules`; a missing
    control field; a `resolution` row missing for a state; a record that fails
    `schemas/ems_v2_target_classification.schema.json`.
  - No partial or guessed decision is ever shown.
  - Each refusal has an in-memory load-bearing test (`test_<rule>_is_load_bearing`). There are no on-disk disarm legs.

### Decision view format
- **D61-06:** "Markdown table + counts (Recommended)".
  - One `.md` file under `docs/ems_v2/`. The planner names it, and the name contains `decision_view` and `riskmvp`.
  - The header names the copy's blob id (from the `.git-blob` sidecar) and the record path.
  - The per-state counts are read from the copy.
  - Then comes one row per control, in `control_id` order.
  - The test regenerates the view and compares bytes. The view is UTF-8 and LF.
  - It follows the style of `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md`.

### Claude's Discretion
- The module's internal API: function names, data shapes, exception class names.
- The test file names, inside `tests/test_ems_v2_*.py`.
- The view's exact column order and file name, inside D61-03 and D61-06.
- The form of the EREG-01 written record for Phases 59-61, as long as it cites each phase's committed comparison
  (59-EREG-RESULT.md / 59-EREG-SC5-RESULT.md, 60-EREG-RESULT.md and Phase 61's own).
- The plan split and wave order. A pre-checkpoint-style code-review round is advised before the view is frozen
  (Phase 60 needed three).
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings that fix the phase
- `.planning/EMS-2.0.3-REPIN-RULING.md`: E4, the three consumption rules and the eight facts.
- `.planning/v6.4-MILESTONE-START-RULINGS.md`: Q1, Q3 (no gate packet, no full suite), Q5, Q7, Q8 (not wired in),
  Q9 (new files only), Q11.
- `.planning/v6.4-DISPATCH-RULE.md`: the permitted paths. Every plan needs its `## Permitted paths (v6.4 dispatch
  rule)` section.
- `.planning/REQUIREMENTS.md`: EREAD-01, EVIEW-01, EREG-01.
- `.planning/ROADMAP.md` § Phase 61: the goal and SC1-SC5.
- `.planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-RULINGS-PLAN.md`: R59-01..03.
- `CLAUDE.md`: the threat-model rule, interpreter binding and protected worktree.

### Inputs
- `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json` and its `.git-blob` sidecar: the vendored copy, with the
  keys `not_applicable_semantics` (`resolution`, `decision_states`, `rule_condition_fields`,
  `fields_not_usable_in_rules`, `decision_state_governs_resolved_result`, `statements`) and `controls`.
- `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md`: the pin at `1544dc19ba235d732c832d1651895550ed5a265d`.
- `docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json`: the Phase 60 record (all eight facts
  `KNOWN_TRUE`, EV60-G 505ab3eb08).
- `schemas/ems_v2_target_classification.schema.json`: the record's schema.
- `.planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-VERIFICATION-RULINGS.md`: V60-01
  (the facts are the developer's).

### Precedent to reuse
- `tests/test_ems_v2_target_questions.py`: `load_copy`, the copy rules S1-S8 and their load-bearing legs. Phase 61
  must not edit it. A new test may read the same copy independently.
- `tests/test_ems_v2_target_classification.py`: schema validation of the record. Phase 61 must not edit it.
- `.planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt`: must
  print `PROBLEMS 0` with the Phase 61 plans.
- `59-EREG-COMPARE.py.txt` and `59-EREG-BASELINE-RUN.txt`: the phase-end comparison. Runs A and B are required.
- `.planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-08-PLAN.md` and
  `60-EREG-RESULT.md`: the phase-end plan and record shape.
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `src/hayes_verify/` has no `ems_v2_*` module yet. The reader is the first one.
- The Phase 60 tests' `load_copy` and the record schema validator (`jsonschema.Draft202012Validator`) are the
  patterns to reuse.

### Checks the researcher must run (known traps from earlier phases)
- **Pinned src closures.** `tests/test_run_service_pins.py` byte-pins src files by prefix (`aa4_`, `demo1a_`,
  `demo1b_`, `demo2_`, `demo3_`). Confirm that a new `ems_v2_` module is outside every pinned glob, import closure and
  allowlist test. Also confirm the crash matrix's `run_service_*` name lists are unaffected.
- **Discovery tokens.** In Phase 15, a new src module naming a spec token reclassified AUTH-04. Run
  `tests/test_demo0_*.py`, in particular `tests/test_demo0_component_discovery.py`, once the module exists.
- **Token sweep.** `tests/demo3_w1_builder.py` `HAYES_EMS_VALUE_PATTERNS` bans `KNOWN_TRUE` and `KNOWN_FALSE` under
  its `LIVE_PATH_GLOBS` only. Confirm that `src/hayes_verify/ems_v2_*` and `docs/ems_v2/*.md` are outside it, and
  that no other sweep (src lint, line length, credential, whole-repo walker) fires on the new module or view.
- **Environment.** Under D61-04 the module imports no `subprocess`, `os.environ` or network code. Name the test that
  proves this, for example an AST import allowlist on the module.
- **Shards.** Each new test file gets its R59-01 shard-3 row in the same commit.

### Integration Points
- None by design (Q8). The view is a read-only document.
</code_context>

<specifics>
## Specific Ideas

- Measured from the vendored copy (Phase 60): 80 controls; `not_applicable_decision_state` 59 `NOT_YET_DECIDED`, 18
  `NO_RULE_WILL_BE_PUBLISHED`, 3 `RULE_PUBLISHED`; the three rules are CTRL-030 and CTRL-039 (`production`
  KNOWN_FALSE) and CTRL-052 (`ai_enabled` KNOWN_FALSE).
- Each consumption rule needs a synthetic case where it would go wrong if mis-implemented:
  - a `NO_RULE_WILL_BE_PUBLISHED` control with every fact KNOWN_FALSE is still a decision, not NOT_APPLICABLE;
  - a `RULE_PUBLISHED` control whose named field is `UNKNOWN` is `APPLICABILITY_UNRESOLVED`;
  - a `RULE_PUBLISHED` control with every condition met is `NOT_APPLICABLE`.
</specifics>

<deferred>
## Deferred Ideas

- Applying `classification_unknown_treatment` to every prerequisite was declined (D61-01). It would need an EMS
  ruling on how the two fields combine.
- Wiring the reader into the evaluators or the run service is out of scope (Q8). That is a later milestone.
</deferred>

---

*Phase: 61-decision-reader-consumption-rules-decision-view*
*Context gathered: 2026-11-21*
