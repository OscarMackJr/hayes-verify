# Phase 60: Target Classification -- Schema & RiskMVP Eight-Fact Record - Context

**Gathered:** 2026-11-21
**Status:** Ready for planning

<domain>
## Phase Boundary

EFACT-01 and EFACT-02 (ROADMAP Phase 60 SC1-SC4), plus the EREG-01 phase-end comparison. Fixture-only (Q1), new
files only (Q9):

- **EFACT-01.** A new schema `schemas/ems_v2_target_classification.schema.json` requires all eight facts
  (`production`, `internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, `service_criticality`,
  `data_classification`). Each is `KNOWN_TRUE`, `KNOWN_FALSE` or `UNKNOWN`. A committed record carries the facts for
  RiskMVP at `42aa362c76980a934fbaa470e603b48c7ef4b0b7`. No pinned schema or contract is edited (Q7).
- **EFACT-02.** Each value is the developer's, given one at a time at a blocking human checkpoint that is never
  auto-approved, and recorded verbatim. No agent infers or defaults a value. A fact left `UNKNOWN` keeps a rule-based
  control at `APPLICABILITY_UNRESOLVED`; the Phase 61 reader applies that, not this phase.
- **SC3.** Any fact the vendored v2 copy gives in a value form other than the three states is a finding put to the
  developer. Measured 2026-11-21: `classification_vocabulary.states` is exactly the three states for all eight
  `fields`. So no other value form exists, but four fields have no definition (D60-01).
- **SC4.** The Phase 59 new-files-only checks against `2237ab9d23` still print nothing for existing files, apart from
  the R59-01 row-append in `tests/suite_shards.json`. Runs A and B show no outcome change against
  `59-EREG-BASELINE-RUN.txt`, or each change goes to the developer per test (Q11).

Permitted new paths (Q9, `.planning/v6.4-DISPATCH-RULE.md`): `schemas/ems_v2_*.schema.json`, `tests/test_ems_v2_*.py`,
`tests/fixtures/ems_v2/`, `docs/ems_v2/`, plus `.planning/` records. The one existing-file edit allowed is R59-01: a
sorted row insert in `tests/suite_shards.json` shard 3 for each new `tests/test_ems_v2_*.py` (R59-03).

Not in this phase:
- the decision reader `src/hayes_verify/ems_v2_decision_reader.py` and the decision view (Phase 61);
- any edit to an existing `src/`, `schemas/`, `tests/`, `scripts/` or `docs/` file, or to `.gitignore` or `CLAUDE.md`;
- any change to the demo1a or demo1b target contracts, schemas or fixtures;
- any run, push, merge, dispatch or binding activation (CLAUDE.md § Scope).
</domain>

<decisions>
## Implementation Decisions

The phase's content is ruled at the milestone start (E4, Q7, Q9, Q11). This discussion asked only "how" questions.
The developer selected all four offered areas, then answered nine questions in four `AskUserQuestion` calls (plus the selection and closing calls), through
the orchestrator's own `AskUserQuestion` in the main session on 2026-11-21. Selections are quoted verbatim here, and
the questions and every option are in `60-DISCUSSION-LOG.md`.

### The four undefined facts
- **D60-01:** "Finding, then ask state (Recommended)".
  - **The finding.** A finding record quotes the vendored v2 text:
    - `not_applicable_semantics.fields_not_usable_in_rules_statement`: "owner, tier, service_criticality and
      data_classification are declared classification fields that are not usable in rules in this version.";
    - `not_applicable_semantics.field_definitions` defines only `ai_enabled`, `contains_customer_data`,
      `internet_exposed` and `production`.
  - **What it states.** v2 gives `owner`, `tier`, `service_criticality` and `data_classification` the three states
    but no meaning, so no control's result depends on them.
  - **How they are asked.** Each of the four questions repeats that, and the developer's answer is recorded as given.
    No agent supplies, paraphrases or proposes a meaning.
- **D60-02:** "States only (Recommended)".
  - Each fact in the record is exactly `KNOWN_TRUE`, `KNOWN_FALSE` or `UNKNOWN`.
  - There is no free-text value, owner name or tier number. The schema forbids extra fields on a fact.

### How each fact is asked
- **D60-03:** "Definition + effect (Recommended)". Each of the 8 questions shows:
  - the fact name;
  - the v2 definition quoted verbatim, or, for the four in D60-01, the statement that v2 defines none and that the
    field is not usable in rules;
  - a neutral statement of what each state does, as the vendored v2 resolution table gives it. The measured
    rule-based controls are EMS-CTRL-030 Disaster Recovery Testing and EMS-CTRL-039 Release Approval Workflow
    (`production` KNOWN_FALSE) and EMS-CTRL-052 AI Attribution (`ai_enabled` KNOWN_FALSE). KNOWN_FALSE on that field
    makes the control NOT_APPLICABLE, KNOWN_TRUE makes it APPLICABLE, and UNKNOWN leaves it
    APPLICABILITY_UNRESOLVED. For a fact no rule names, the question says no control's result changes.
  - **No option is marked "(Recommended)".** The three options are exactly the three states, in the order
    `KNOWN_TRUE`, `KNOWN_FALSE`, `UNKNOWN`.
  - The effect text is generated from the vendored copy by script, or checked against it, not written from memory.
- **D60-04:** "Execution checkpoint (Recommended)".
  - The values are asked in an orchestrator-run plan. It is a `checkpoint:human-verify` gate: blocking, never
    auto-approved, never satisfied by agent-authored text.
  - It comes after the schema and its tests are committed.
  - The ruling record is committed alone. Then the RiskMVP record is written from it by script.
  - Until the checkpoint is performed, the correct record is that it has not been performed.
- **D60-05:** "One per call; Other is a finding (Recommended)".
  - There are 8 separate `AskUserQuestion` calls, one fact each, `multiSelect` false, with exactly the three states
    as options.
  - **Free text.** An "Other" answer is recorded verbatim as a finding. That fact stays unanswered until the
    developer selects one of the three states. No agent maps free text to a state.

### Where the record lives
- **D60-06:** "docs/ems_v2/ (Recommended)".
  - The RiskMVP record is a new JSON file under `docs/ems_v2/`, next to the 2.0.3 copy and the pin record. The
    planner picks its name, which must contain `riskmvp` and the short commit `42aa362c`.
  - It is not under `tests/fixtures/ems_v2/`, because the demo2 fixture census pins `json_files` at 34 (R59-02
    precedent).
  - The Phase 61 reader takes it as input.
- **D60-07:** "Target + ruling ref (Recommended)". Besides the eight facts, the record carries:
  - the repository URL `https://github.com/oscarmackjr-twg/RiskMVP`;
  - the full commit `42aa362c76980a934fbaa470e603b48c7ef4b0b7`;
  - a schema version;
  - the repository-relative path of the Phase 60 ruling record the values came from.

  The schema has `additionalProperties: false` at the root and on the facts object, and it requires all eight keys.

### Record versus ruling
- **D60-08:** "Parse the ruling record (Recommended)". A committed `tests/test_ems_v2_*.py` test:
  - reads the committed Phase 60 ruling file;
  - takes each fact's `**Option selected (verbatim):**` line;
  - asserts there are exactly 8 fact sections, one per fact name, with no duplicates and no missing fact;
  - asserts the RiskMVP record's eight values equal them.

  Each rule has an in-memory leg that shows it can fail, `test_<rule>_is_load_bearing`, as in Phase 59. There are no
  on-disk disarm legs.
- **D60-09:** "Keep answers, pause (Recommended)".
  - If the checkpoint stops partway, the answered facts are committed verbatim in the ruling record.
  - No RiskMVP record is written, because the schema needs all 8 and no agent may default one.
  - The phase pauses at the checkpoint, and later only the unanswered facts are asked.
  - A partial ruling fills only the facts it names (SC2).

### Claude's Discretion
- The schema's `$id`, title, version string and draft, matching the existing `schemas/` convention.
- The exact names of the ruling record (under the phase directory), the finding record and the new test files, inside
  the Q9 patterns.
- How the effect text in D60-03 is derived from the vendored copy, as long as a script or test ties it to the copy.
- Plan split and wave order, with the D60-04 checkpoint after the schema and tests, and the ruling committed alone.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings that fix the phase
- `.planning/EMS-2.0.3-REPIN-RULING.md` -- E4 (supersedes E3): the eight facts are in scope, values are the developer's.
- `.planning/v6.4-MILESTONE-START-RULINGS.md` -- Q1, Q7 (new target classification record), Q9 (new files only), Q11.
- `.planning/v6.4-DISPATCH-RULE.md` -- the permitted paths. Every plan needs its `## Permitted paths (v6.4 dispatch rule)` section.
- `.planning/REQUIREMENTS.md` -- EFACT-01, EFACT-02, EREG-01.
- `.planning/ROADMAP.md` § Phase 60 -- goal and SC1-SC4.
- `.planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-RULINGS-PLAN.md` -- R59-01 (row-append only), R59-02 (docs/ems_v2/), R59-03 (sorted shard-3 insert).
- `CLAUDE.md` -- threat-model rule (every `mitigate` row names its check), human-checkpoint rules, interpreter binding, protected worktree.

### The v2 authority
- `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json` -- `classification_vocabulary`, `not_applicable_semantics` (`field_definitions`, `fields_not_usable_in_rules`, `resolution`), and the three controls with a non-null `not_applicable_rule`.
- `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md` -- the pin is current at `1544dc19ba235d732c832d1651895550ed5a265d`.

### Phase 59 precedent to reuse
- `tests/test_ems_v2_verify_record.py`, `tests/test_ems_v2_pin_copy.py` -- the record-parsing test pattern with in-memory load-bearing legs.
- `.planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt` -- must still print `PROBLEMS 0` with the Phase 60 plans (`--end HEAD`).
- `.planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-COMPARE.py.txt` and `59-EREG-BASELINE-RUN.txt` -- phase-end comparison. Run A and run B are both required, because the pinned run set is A,B; an A-only compare prints `FORMAT.absent`.
- `.planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-RULINGS-EXECUTE.md` -- the verbatim ruling-record format (question as asked, options in order, option selected, free-text notes).
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `tests/test_ems_v2_verify_record.py`: it parses a committed `.planning` record line by line and has
  `test_<rule>_is_load_bearing` legs. D60-08's ruling-parsing test follows it.
- `tests/demo3_w1_builder.py:65-67`: `TARGET_REPOSITORY` and `TARGET_COMMIT` already hold the RiskMVP identity. A new
  test may compare against them, but must not import from or edit that module if this would widen a pinned closure.
  The researcher checks this.

### Established Patterns
- **Token sweep.** `tests/demo3_w1_builder.py` `HAYES_EMS_VALUE_PATTERNS` bans `KNOWN_TRUE` and `KNOWN_FALSE` only
  under `LIVE_PATH_GLOBS`: `src/hayes_verify/demo2_*`, `demo3_*`, `docs/demo3/*`, and `tests/fixtures/demo2/**` and
  `demo3/**`. `docs/ems_v2/` and `schemas/ems_v2_*` are outside it. The researcher confirms no other sweep covers
  them, for example a schema census or a whole-repo walker.
- **Shards.** `tests/test_suite_shard_partition.py` requires every `tests/test_*.py` on disk to be in
  `tests/suite_shards.json`, sorted. Each new test file needs its R59-01 row in the same commit.
- **Census.** The demo2 fixture census pins `json_files` at 34 under `tests/fixtures/`, hence D60-06.

### Integration Points
- The Phase 61 reader (EREAD-01) takes the D60-06 record as input. Its shape must be stable once committed.
</code_context>

<specifics>
## Specific Ideas

- Measured from the vendored copy, 2026-11-21:
  - 80 controls, all with the same eight `classification_prerequisites`;
  - `not_applicable_decision_state`: 59 `NOT_YET_DECIDED`, 18 `NO_RULE_WILL_BE_PUBLISHED`, 3 `RULE_PUBLISHED`;
  - the three rules are CTRL-030 and CTRL-039 (`production` KNOWN_FALSE) and CTRL-052 (`ai_enabled` KNOWN_FALSE);
  - `internet_exposed` and `contains_customer_data` have definitions but appear in no published rule.
- The question text for each fact is pre-built and its effect text checked against the copy before the checkpoint
  (rehearse the answered record forms in memory before asking; memory: rehearse gate tests over a ruled record).
</specifics>

<deferred>
## Deferred Ideas

- Raw values behind facts (owner name, tier number) were declined (D60-02). If wanted later, they would need an EMS
  definition first.
- An EMS request for definitions of the four undefined fields was offered and not chosen (D60-01). That remains
  possible in a later milestone.
</deferred>

---

*Phase: 60-target-classification-schema-riskmvp-eight-fact-record*
*Context gathered: 2026-11-21*
