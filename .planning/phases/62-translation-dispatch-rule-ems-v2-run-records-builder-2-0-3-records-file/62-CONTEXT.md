# Phase 62: Translation -- Dispatch Rule, ems_v2_run_records Builder & 2.0.3 Records File - Context

**Gathered:** 2026-11-22
**Status:** Ready for planning

<domain>
## Phase Boundary

WGOV-01, WBLD-01, WREC-01 and WREG-01 (ROADMAP Phase 62 SC1-SC5), as amended by D62-02 and D62-03 below. The phase
is fixture-only (v6.5 Q1). Only the run service is in the seam (Q2), and the v6.4 Q5/Q8/Q9 rulings are superseded only
within that seam (Q7).

- **WGOV-01.** `.planning/v6.5-DISPATCH-RULE.md` records the seam, and a committed check asserts two things: every
  v6.5 plan carries a permitted-paths section, and every existing-file path listed in one lies inside the seam. The
  WREG-01 baseline is measured and committed before the first source edit.
- **WBLD-01.** A new pure bytes-in module `src/hayes_verify/ems_v2_run_records.py` turns the v6.4 reader's decisions
  for the 21 `run_service_request.APPROVED_CONTROL_IDS` into the closed 8-key record. Each record cites commit
  `1544dc19ba235d732c832d1651895550ed5a265d`, path `registry/archive_assessment_applicability_authority_v2.json` and
  blob `e8637ed0aa94f616be1edcb96edb65a4d5a6843e`.
- **WREC-01, as amended by D62-03.** The builder's output is committed in Phase 62 as a **new** `ems_v2_`-prefixed
  staged file, and a test re-derives it byte-for-byte. Phase 62 does **not** overwrite
  `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`. Phase 63 installs the staged bytes over it, in the same change
  as the sha pin and binding switch.
- **WREG-01.** `git diff --quiet` holds over the 45 byte-pinned files, the `demo1a_*`/`demo1b_*` modules, the approved
  profile and `.gitignore`. `tests/test_run_service_pins.py` passes. Every phase-end outcome change against the
  baseline is put to the developer per test.

Measured at HEAD dcf21385f0 by the orchestrator (`.venv` interpreter, reader over the vendored copy and the Phase 60
record). All 21 approved controls are APPLICABLE:

- 18 are `NO_RULE_WILL_BE_PUBLISHED` / `ALWAYS`;
- 3 are `RULE_PUBLISHED` / `ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET`.

The reader's `authority_blob` is `e8637ed0aa94f616be1edcb96edb65a4d5a6843e`.

Not in this phase:
- any edit to `run_service_entry.py`, `run_service_request.py`, `PINNED_APPLICABILITY_RECORDS.json`,
  `tests/test_run_service_applicability_pin.py` or the not-wired gate. That is Phase 63 (D62-03).
- any changed golden or expected output (Phase 64);
- any edit to `src/hayes_verify/ems_v2_decision_reader.py`, which is outside the seam;
- any run, run request, push, merge, dispatch or binding activation (CLAUDE.md § Scope).
</domain>

<decisions>
## Implementation Decisions

On 2026-11-22 the developer selected all four offered areas. They then answered four questions in one
`AskUserQuestion` call and a closing question in a second, all asked through the orchestrator's own `AskUserQuestion`
in the main session. No subagent was relayed. Each selection is quoted verbatim below. The full questions and every
option offered are in `62-DISCUSSION-LOG.md`. An option marked "(Recommended)" was the orchestrator's recommendation;
selecting it is the developer's ruling.

These answers are the developer's rulings for ROADMAP Phase 62 SC2 (the `decision_state` -> `code` mapping and the
`applicability_source` stamp). They were given at a blocking human question in the main session, not chosen by an
agent. A plan must not re-ask them, and must not re-decide them.

### Stamp vs the evaluator gate
- **D62-01 (stamp):** "EMS_AUTHORITY (Recommended)". Every record carries `applicability_source: "EMS_AUTHORITY"`.
  - **Why:** `src/hayes_verify/demo3_control_evaluators.py:64-66` is byte-pinned and accepts only `EMS_AUTHORITY` or
    `TEST_ONLY_SEAM` (`_applicability_unstamped`, :321-325). A new stamp would stop all 21 records at
    `APPLICABILITY_SOURCE_UNSTAMPED`.
  - **WBLD-01 is amended by this ruling.** "a new `applicability_source` stamp" now reads "the existing
    `EMS_AUTHORITY` stamp". What tells a 2.0.3 record from a v1 record is the citation (1544dc1 / v2 path /
    e8637ed0aa), not the stamp.

### 62/63 sequencing
- **D62-03 (stage, then swap):** "Stage in 62, swap in 63 (Recommended)".
  - Phase 62 commits the builder and its output as a new `ems_v2_`-prefixed file, re-derived byte-for-byte by a
    test.
  - Phase 63 copies those bytes over `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` in one atomic change,
    together with the sha pin (`run_service_entry.py:220-222`, `tests/test_run_service_applicability_pin.py`) and the
    binding switch.
  - Every phase end stays green.
  - **This ruling amends ROADMAP Phase 62's goal and SC3 and WREC-01** to "staged in 62, installed in 63". SC3's
    assertions (21 records, ids equal to `APPROVED_CONTROL_IDS`, uniform stamp, each with the 2.0.3 citation)
    apply to the staged file in 62. In 63 they apply to the installed file, by byte equality with the staged file.
  - The ROADMAP.md and REQUIREMENTS.md text has not yet been edited to carry this amendment or D62-01's. The plan
    that writes `.planning/v6.5-DISPATCH-RULE.md` should record both amendments, citing this CONTEXT. Any
    ROADMAP/REQUIREMENTS text edit is insert-only and byte-checked; see the memory notes on CRLF.

### Non-citation record fields
- **D62-04 (fields):** "Copy 2.0.3 fields; basis names decision (Recommended)".
  - `ems_unresolved_reason` and `ems_required_non_repository_authority` are copied verbatim from the 2.0.3 control
    entry's `unresolved_reason` and `required_non_repository_authority`. Those are present for all 80 controls: 80
    unresolved_reason are `CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED`, and
    required_non_repository_authority values vary per control.
  - The builder parses the copy itself for these two fields, because the reader's `Decision` does not expose them
    and the reader is outside the seam. It may reuse the reader's public `parse_inputs`/`Parsed.doc`; it must not edit
    the reader.
  - `resolution_basis` is a small mapping that names the reader's `decision_state` and `resolution_condition`.
    Nothing is invented. The exact key names are the planner's to propose, and they must be fixed in a test.

### Mapping
- **D62-02 (mapping, SC2 ruling):** "Rule now; non-APPLICABLE refuses (Recommended)".
  - A decision with result `APPLICABLE` becomes `applicability: "APPLICABLE"` and `code: "RESOLVED_APPLICABLE"`.
  - If any of the 21 decisions is not APPLICABLE (NOT_APPLICABLE or APPLICABILITY_UNRESOLVED), the builder refuses
    to build and writes nothing. No code is assigned to a state that does not occur.
  - A test proves that no decision other than APPLICABLE yields `RESOLVED_APPLICABLE`. Its refusal leg must be
    load-bearing: disarm and restore in memory, per the classifier rule.

### WREG-01 test set
- **D62-05:** "Write context; planner defines set (Recommended)".
  - The planner/researcher proposes the WREG-01 baseline test set and records it with the baseline, before the
    first source edit. It must cover at least the `run_service_*` tests, `tests/test_run_service_pins.py`, the demo3
    evaluator tests, `tests/test_run_service_applicability_pin.py` and the `tests/test_ems_v2_*` tests.
  - Every outcome change is ruled per test by the developer.

### Claude's Discretion
- The staged file's exact name and directory, as long as it carries the `ems_v2_` prefix. Examples:
  `docs/ems_v2/ems_v2_run_records_2_0_3.json`, or an `ems_v2_`-prefixed file under `docs/run_service/`.
- The serialisation that makes the bytes match `PINNED_APPLICABILITY_RECORDS.json`'s existing form (key order, indent,
  trailing newline), so the Phase 63 swap is a straight byte copy.
- The `resolution_basis` key names (D62-04).
- How the builder is driven to write the staged file (a `__main__`, or a script under an `ems_v2_` name). The core
  stays pure bytes-in. Only a thin writer touches the filesystem, and no git, subprocess or environment access
  happens anywhere (SC4).

### Open items the planner must put to the developer, not decide
- **`tests/suite_shards.json` is not in the v6.5 seam.** The shard file enumerates test files explicitly
  (`tests/suite_shards.json:110-116`). A new `tests/test_ems_v2_*.py` needs a row there. v6.4 handled this with
  R59-01. v6.5's seam list (REQUIREMENTS.md "Seam") does not name the shard file. Either the dispatch rule records a
  ruled exception, or new tests go into existing files inside the seam. The developer rules on this; the planner
  does not choose.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Milestone rulings and requirements
- `.planning/v6.5-MILESTONE-START-RULINGS.md` — Q0-Q13: seam (Q2), replace (Q3), profile kept (Q4), offline 8-key
  builder (Q5), per-file outcomes (Q6), supersede within the seam (Q7), phase split (Q8), full suite once at 64 (Q12)
- `.planning/REQUIREMENTS.md` — WGOV-01, WBLD-01, WREC-01, WREG-01 and the "Seam" list. The WBLD-01 stamp is amended
  by D62-01, and WREC-01 by D62-03.
- `.planning/ROADMAP.md` § Phase 62 (`:2824-2847`) — goal and SC1-SC5. The goal and SC3 are amended by D62-03.
- `CLAUDE.md` — threat-model rule (every `mitigate` row names its check), interpreter binding, protected worktree,
  § Scope
- `.planning/v6.4-DISPATCH-RULE.md` — the precedent for the dispatch-rule document and its committed check

### The record form and its consumers
- `src/hayes_verify/demo3_control_evaluators.py:63-87, :256-344` — the closed 8-key set, the stamp set, the frozen
  code/citation shapes and Gate 1 (byte-pinned; read only)
- `src/hayes_verify/demo1a_applicability_resolution.py:215-243, :1287-1299, :1411-1441` — the code vocabulary and how
  v1 builds RESOLVED_APPLICABLE records and `resolution_basis` (read only)
- `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` — the current v1 file (sha256 `149c4187…`): its byte form is
  the serialisation the staged file must match
- `src/hayes_verify/run_service_entry.py:217-227, :567-598` — the sha pin and `_applicability_bound`. Phase 63 edits
  them; Phase 62 only reads them.
- `src/hayes_verify/run_service_request.py:93-94` — `CONFIRMED_EMS_COMMIT` / `CONFIRMED_AUTHORITY_BLOB` (v1, Phase 63)

### The 2.0.3 source
- `src/hayes_verify/ems_v2_decision_reader.py` — `load_inputs`, `parse_inputs`, `read_decisions`, `Decision`,
  `DecisionRead` (outside the seam; not edited)
- `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json` and its `.git-blob` sidecar — the vendored copy
- `docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json` — the Phase 60 classification record
- `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md` — the pin record. It also names `PINNED_APPLICABILITY_RECORDS`.
- `tests/test_ems_v2_decision_reader_purity.py` — the not-wired gate (Phase 63 narrows it). Phase 62's builder will
  name the reader. The planner must check whether this gate goes red in 62, and if it does, route it under WREG-01.
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `ems_v2_decision_reader.read_decisions(inputs)` -> `DecisionRead` with `.decisions` (control_id, decision_state,
  resolution_condition, result, …) and `.authority_blob`. `parse_inputs` gives `Parsed.doc` for the two copied
  fields.
- `ems_v2_decision_reader.blob_id(bytes)` — the git blob id of the copy, for the citation

### Established Patterns
- Pure core over bytes, with only a loader touching the filesystem (D61-04). Whole-input refusal with every problem
  listed (D61-05).
- Import closure and name checks with a load-bearing in-memory leg (`test_<rule>_is_load_bearing`); never an on-disk
  disarm.
- Byte-for-byte regeneration tests for committed docs (EVIEW-01 precedent).

### Integration Points
- The staged file is consumed only in Phase 63 (copied over the run-service records). Phase 62 wires nothing into
  any `run_service_*` module, and the crash-matrix module-name lists must not see a new `run_service_*` module.
- Watch the token bans: no CONTROL_OUTCOMES string constants in `run_service_*` modules, and `KNOWN_TRUE` is banned
  over demo2/demo3 paths. Check whether either sweep reaches the new `ems_v2_` module and the staged doc.
</code_context>

<specifics>
## Specific Ideas

- The builder's output for each control should match the v1 record's shape exactly. It differs only in
  `applicability`, `code`, the citation, the two copied fields and `resolution_basis`, so the Phase 63 swap and the
  Phase 64 diffs are easy to read.
</specifics>

<deferred>
## Deferred Ideas

- Installing the staged file over `PINNED_APPLICABILITY_RECORDS.json`, moving the sha pin and switching the citation
  identity: Phase 63 (D62-03).
- Editing ROADMAP.md/REQUIREMENTS.md text to carry the D62-01/D62-03 amendments: recorded via the dispatch-rule plan
  (see D62-03), not done in this discussion.
</deferred>

---

*Phase: 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file*
*Context gathered: 2026-11-22*
