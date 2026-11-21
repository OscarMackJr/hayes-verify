# Phase 61: Decision Reader -- Consumption Rules & Decision View - Research

**Researched:** 2026-11-21
**Domain:** a pure-Python reader over a vendored JSON authority copy; a byte-compared Markdown view; existing-test trap audit; EREG-01 phase-end record
**Confidence:** HIGH (every figure below was measured from the repository in this session; the only [ASSUMED] items are listed in the Assumptions Log)

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
- **D61-01:** "Resolution table (Recommended)". The decision state governs, as the copy's flag `not_applicable_semantics.decision_state_governs_resolved_result: true` says. UNKNOWN matters only for a field that a published rule names (the `resolution` row `ANY_NAMED_FIELD_UNKNOWN` under `RULE_PUBLISHED`, giving `APPLICABILITY_UNRESOLVED`). Each control's `classification_prerequisites` and `classification_unknown_treatment` are shown verbatim and are not applied. `NO_RULE_WILL_BE_PUBLISHED` stays a decision, resolved by its `resolution` row (`ALWAYS`, giving `APPLICABLE`). The resolved result comes from the copy's `resolution` rows by code, never from a constant written by hand.
- **D61-02:** "State and result (Recommended)". Each control shows its `not_applicable_decision_state`, the resolved applicability for RiskMVP from the Phase 60 facts (`APPLICABLE`, `NOT_APPLICABLE` or `APPLICABILITY_UNRESOLVED`), and the `resolution` row that produced it. Measured expectation, all eight facts `KNOWN_TRUE`: EMS-CTRL-030, EMS-CTRL-039, EMS-CTRL-052 resolve to `APPLICABLE` (`ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET`), the 18 `NO_RULE_WILL_BE_PUBLISHED` controls to `APPLICABLE`, the 59 `NOT_YET_DECIDED` controls to `APPLICABILITY_UNRESOLVED`. The planner pre-registers these figures and the test measures them.
- **D61-03:** "Name, rule, default (Recommended)". Besides `control_id` and the decision, each row carries `control_name`, the `not_applicable_rule` (or none) and `default_applicability_result`, all copied verbatim from the copy.
- **D61-04:** "Pure, bytes in (Recommended)". The reader is a pure function over the authority bytes and the record bytes: no git, no subprocess, no `os.environ`, no network. A thin loader reads the two files under `docs/ems_v2/`. The pin record's blob check stays in the Phase 59 tests. Tests use synthetic authority documents written to throwaway directories (`tmp_path`, D22-08), plus the vendored copy for SC2.
- **D61-05:** "Refuse the whole read (Recommended)". On an unexpected shape the reader raises with the reason and produces no view (a decision state outside the three; a rule naming a field outside `rule_condition_fields` or inside `fields_not_usable_in_rules`; a missing control field; a `resolution` row missing for a state; a record that fails `schemas/ems_v2_target_classification.schema.json`). No partial or guessed decision is ever shown. Each refusal has an in-memory load-bearing test (`test_<rule>_is_load_bearing`). There are no on-disk disarm legs.
- **D61-06:** "Markdown table + counts (Recommended)". One `.md` under `docs/ems_v2/` whose name contains `decision_view` and `riskmvp`. Header names the copy's blob id (from the `.git-blob` sidecar) and the record path; per-state counts read from the copy; one row per control in `control_id` order; the test regenerates and compares bytes; UTF-8 and LF; follows the style of `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md`.

### Claude's Discretion
- The module's internal API: function names, data shapes, exception class names.
- The test file names, inside `tests/test_ems_v2_*.py`.
- The view's exact column order and file name, inside D61-03 and D61-06.
- The form of the EREG-01 written record for Phases 59-61, as long as it cites each phase's committed comparison (59-EREG-RESULT.md / 59-EREG-SC5-RESULT.md, 60-EREG-RESULT.md and Phase 61's own).
- The plan split and wave order. A pre-checkpoint-style code-review round is advised before the view is frozen (Phase 60 needed three).

### Deferred Ideas (OUT OF SCOPE)
- Applying `classification_unknown_treatment` to every prerequisite was declined (D61-01). It would need an EMS ruling on how the two fields combine.
- Wiring the reader into the evaluators or the run service is out of scope (Q8). That is a later milestone.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| EREAD-01 | New module `src/hayes_verify/ems_v2_decision_reader.py` applies the three consumption rules exactly, takes the Phase 60 record as input | Sections "The authority shape", "Resolution algorithm", "Reader design", "Pure-import test" |
| EVIEW-01 | Committed decision view under `docs/ems_v2/` over 80 controls, regenerated and byte-compared by a test; not wired in | "View format", "Not-wired test", "Trap audit" |
| EREG-01 | No existing test changes outcome vs the Phase 59 baseline; written record for Phases 59, 60, 61 | "EREG-01 phase-end procedure", "Trap audit" |
</phase_requirements>

## Summary

The vendored 2.0.3 copy is a flat JSON document with 80 controls (already in `control_id` order, ASCII only, LF only, no BOM, ends with LF). `not_applicable_semantics.resolution` is a list of five rows keyed `(decision_state, condition)`; the three consumption rules are fully expressed by that table plus the control's `not_applicable_decision_state` and, for `RULE_PUBLISHED`, `not_applicable_rule.conditions` (a flat list of `{field, state}`). A scratchpad implementation resolved the real copy and record exactly as D61-02 pre-registers: 59 `NOT_YET_DECIDED` -> `APPLICABILITY_UNRESOLVED`, 18 `NO_RULE_WILL_BE_PUBLISHED` -> `APPLICABLE`, 3 `RULE_PUBLISHED` -> `APPLICABLE` via `ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET`. D61-02 is CONFIRMED. The three synthetic cases CONTEXT asks for were also computed (production `UNKNOWN` -> 61 unresolved / 19 applicable; production and ai_enabled `KNOWN_FALSE` -> the three rules give `NOT_APPLICABLE`; all facts `KNOWN_FALSE` -> the 18 NO_RULE controls are still `APPLICABLE`).

The new module is the first `ems_v2_` file under `src/`. Because `src/` is swept by many tracked-file tests, the trap audit found no pinned prefix, closure or allowlist that names `ems_v2_`, but it did find five properties the new module and new files must have or they turn an existing test red: (1) no dynamic name access, builtins reach, `getattr`/`hasattr` with a non-literal name, `globals()`, `__dict__`, frame introspection or the identifier `_first_refusal` in the module (crash-matrix tracked-src sweeps, allowlists of fixed content); (2) no physical line over 100 columns and no tab or non-ASCII in any new `.py` (line-length regression gate); (3) the module must not contain the literal `applicability_state` or `live_evaluat` (Phase 15 discovery tokens); (4) NO file under `tests/fixtures/` (the demo2 fixture census pins `json_files: 34` by `rglob`); (5) each new `tests/test_ems_v2_*.py` needs its sorted shard-3 row in the same commit (R59-01/R59-03). Every one of these was checked statically; the module's draft source passes all six crash-matrix sweep helpers (run in scratchpad, outputs `[]`).

**Primary recommendation:** implement the reader as a pure bytes-in function with a module-level `REFUSAL_RULES` dict (so each refusal can be disarmed in memory with `monkeypatch.setitem`, the S1-S8 precedent), derive every result from the copy's `resolution` rows, commit module and tests only through the permitted paths, and prove D61-04 with an AST import-allowlist test that reuses `import_closure` from `tests/test_aa4_launcher_purity.py` with its own allowlist.

## Architectural Responsibility Map

This is a single-process offline library plus a generated document; the table maps the capabilities to the repository layers.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Parse and validate authority and record bytes; apply resolution | `src/hayes_verify/ems_v2_decision_reader.py` (pure core) | -- | D61-04: bytes in, no I/O |
| Read the two files and the sidecar from `docs/ems_v2/` | Same module, thin loader function | tests (tmp_path variants) | D61-04 "thin loader"; uses `pathlib` only |
| Render the Markdown view bytes | Same module (pure `render_decision_view`) | -- | Test regenerates and byte-compares |
| Write the committed view | Test module writer function (`write_decision_view`) | -- | `scripts/` may not be written; Phase 60 precedent put writers in the test file |
| Prove purity, not-wired, refusals, counts | `tests/test_ems_v2_decision_reader.py` (name is discretion) | -- | Q9 path; needs a shard-3 row |
| EREG-01 phase-end comparison and written record | `.planning/` only | -- | Committed 59 script, unedited |

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python (venv) | 3.12.10 | runtime, `./.venv/Scripts/python.exe` only | CLAUDE.md T-1-28 [VERIFIED: venv run] |
| stdlib `json`, `hashlib`, `typing`, `pathlib`, `__future__` | -- | parse, blob id, types, loader | pure; no network/process/env [VERIFIED: scratch draft imports only `json`, `typing`, `__future__`] |
| jsonschema | 4.26.0 | validate the record against `schemas/ems_v2_target_classification.schema.json` (`Draft202012Validator`) | already a project dependency and the Phase 60 precedent [VERIFIED: `pyproject.toml`, `tests/test_ems_v2_target_classification.py`] |
| pytest | >=8,<9 (installed in venv) | tests | existing [VERIFIED: pyproject] |

### Supporting
| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| ruff | 0.16.3 | lint only the files a task edits (`ruff check <file>`; never `--fix`, never repo-wide) | after each task [VERIFIED: venv] |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| jsonschema validator inside the module | hand-rolled shape check | D61-05 names the schema; hand-rolling duplicates it. Cost: the import-allowlist must include `jsonschema` (a third-party top, not followed transitively by `import_closure`; say so in the test docstring). |

**Installation:** none. No new package is installed. jsonschema is already in `pyproject.toml` dependencies. 

## Package Legitimacy Audit

No new external package is recommended; jsonschema 4.26.0 and pytest are existing project dependencies already imported by repository code (`src/hayes_verify/contracts.py`, `tests/test_ems_v2_target_classification.py`). slopcheck was not needed. 

| Package | Registry | Age | Downloads | Source Repo | slopcheck | Disposition |
|---------|----------|-----|-----------|-------------|-----------|-------------|
| jsonschema | PyPI | existing dep | existing | existing | not run (no new install) | Approved (already installed, `4.26.0`) |

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## The authority shape (measured from `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json`)

[VERIFIED: scripts run in scratchpad; file is 112,371 bytes, 0 non-ASCII bytes, 0 CR, starts `{\n  "$schema"`, ends LF, 2-space indent, keys sorted.]

Top-level keys (16): `$schema`, `applicability_decision_ids`, `applicability_vocabulary` (`["APPLICABLE","NOT_APPLICABLE","APPLICABILITY_UNRESOLVED"]`), `approved_governance_decision_ids`, `assessment_semantics`, `attestation_prohibitions`, `authority_id` (`EMS-AA3-ARCHIVE-APPLICABILITY-AUTHORITY-2.0.3`), `classification_vocabulary`, `controls` (list of 80), `document_id`, `evidence_boundary`, `not_applicable_semantics`, `source_lineage`, `status` (`CONTROLLED`), `target_type`, `version` (`2.0.3`).

`not_applicable_semantics` keys: `absence_of_evidence_is_not_not_applicable: true`, `condition_combination: "ALL_CONDITIONS_MUST_MATCH"`, `condition_states: ["KNOWN_TRUE","KNOWN_FALSE"]`, `decision_state_governs_resolved_result: true`, `decision_states: ["RULE_PUBLISHED","NO_RULE_WILL_BE_PUBLISHED","NOT_YET_DECIDED"]`, `field_definitions` (4 keys), `field_may_appear_once: true`, `fields_not_usable_in_rules: ["owner","tier","service_criticality","data_classification"]`, `fields_not_usable_in_rules_statement`, `min_conditions: 1`, `no_short_circuit: true`, `per_control_default_describes_result_absent_a_decision: true`, `requires_explicit_controlled_rule: true`, `resolution`, `rule_condition_fields: ["production","internet_exposed","contains_customer_data","ai_enabled"]`, `statements` (8 strings), `unknown_is_never_not_applicable: true`, `unknown_is_not_not_applicable: true`.

`resolution`, verbatim (list order; each row is `{condition, decision_state, result}`):

| # | decision_state | condition | result |
|---|----------------|-----------|--------|
| 1 | `NOT_YET_DECIDED` | `ALWAYS` | `APPLICABILITY_UNRESOLVED` |
| 2 | `NO_RULE_WILL_BE_PUBLISHED` | `ALWAYS` | `APPLICABLE` |
| 3 | `RULE_PUBLISHED` | `ALL_NAMED_FIELDS_KNOWN_AND_ALL_CONDITIONS_MET` | `NOT_APPLICABLE` |
| 4 | `RULE_PUBLISHED` | `ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET` | `APPLICABLE` |
| 5 | `RULE_PUBLISHED` | `ANY_NAMED_FIELD_UNKNOWN` | `APPLICABILITY_UNRESOLVED` |

The eight `statements` (verbatim, in order): (1) "A not_applicable_rule is a flat list of conditions and all conditions must match." (2) "When every field named by a published rule is known and every condition is met, the result is NOT_APPLICABLE." (3) "...known and not every condition is met, the result is APPLICABLE." (4) "NO_RULE_WILL_BE_PUBLISHED resolves to APPLICABLE for every target whatever the facts." (5) "NOT_YET_DECIDED resolves to APPLICABILITY_UNRESOLVED." (6) "When any field named by a published rule is UNKNOWN the result is APPLICABILITY_UNRESOLVED, even when another named field already fails its condition." (7) "UNKNOWN never yields NOT_APPLICABLE." (8) "The not_applicable_decision_state governs the resolved result; default_applicability_result describes the result absent a decision."

Statement 6 and `no_short_circuit: true` mean the UNKNOWN test must run over ALL named fields before any condition-met test (a rule with two conditions, one failing and one UNKNOWN, is unresolved). Today every published rule has exactly one condition, so this case has no real-data instance; it needs a synthetic test.

### Each control's fields (all 80 controls have exactly these 16 keys, measured)

`archive_evidence_capability`, `archive_population_membership`, `assessment_semantics`, `catalog_scope`, `classification_prerequisites` (list of the 8 fact names, same list for every control: production, internet_exposed, contains_customer_data, ai_enabled, owner, tier, service_criticality, data_classification), `classification_unknown_treatment` (`APPLICABILITY_UNRESOLVED` for all 80), `control_id`, `control_name` (max 37 chars, no `|`), `decision_ids`, `default_applicability_result` (`APPLICABILITY_UNRESOLVED` for all 80), `not_applicable_authority` (`null`, or `AA4-GOV-014/-016/-018` for CTRL-030/-039/-052), `not_applicable_decision_state`, `not_applicable_rule`, `required_non_repository_authority`, `target_type`, `unresolved_reason`.

Rule shape (only on the three `RULE_PUBLISHED` controls; `null` on the other 77): `{"combination": "ALL_CONDITIONS_MUST_MATCH", "conditions": [{"field": "<fact>", "state": "KNOWN_FALSE"}]}`.

| Control | decision_state | rule condition | authority |
|---------|----------------|----------------|-----------|
| EMS-CTRL-030 | RULE_PUBLISHED | `production` = KNOWN_FALSE | AA4-GOV-014 |
| EMS-CTRL-039 | RULE_PUBLISHED | `production` = KNOWN_FALSE | AA4-GOV-016 |
| EMS-CTRL-052 | RULE_PUBLISHED | `ai_enabled` = KNOWN_FALSE | AA4-GOV-018 |

The 18 `NO_RULE_WILL_BE_PUBLISHED` controls: EMS-CTRL-009, -010, -011, -012, -013, -014, -015, -017, -018, -019, -020, -021, -022, -033, -042, -062, -075, -079. All 80 `default_applicability_result` values are `APPLICABILITY_UNRESOLVED` while 18+3 resolve to `APPLICABLE`: the view will show this contrast; it is the copy's own statement 8 and is not a defect.

### How "all conditions met", "not all met" and "named field UNKNOWN" are determined

[VERIFIED: derived from the resolution rows and statements; implemented and run in scratch.] A condition is `{field, state}` with `state` in `condition_states`. With `facts` the record's `facts` object (values `KNOWN_TRUE|KNOWN_FALSE|UNKNOWN`):
1. named = the `field` of every condition of the control's rule.
2. If any `facts[f]` for f in named is not in `condition_states` (i.e. is `UNKNOWN`): condition key is `ANY_NAMED_FIELD_UNKNOWN`.
3. Else if every condition has `facts[field] == state`: `ALL_NAMED_FIELDS_KNOWN_AND_ALL_CONDITIONS_MET`.
4. Else `ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET`.
For the other two states the condition key is `ALWAYS`. The result is then looked up in the copy's `resolution` rows by `(decision_state, condition)`; there is no literal result string in code.

The condition-key strings (`ALWAYS`, `ANY_NAMED_FIELD_UNKNOWN`, ...) must appear in the module as lookup keys; that is unavoidable. The rule "never from a constant written by hand" is satisfied for results: the module must also refuse (D61-05 "a `resolution` row missing for a state") when a row for any of the five `(state, condition)` pairs is absent or duplicated, and must refuse a `resolution` row whose `result` is outside `applicability_vocabulary` [recommended refusal rule].

## Independent computation of the D61-02 expectation

Script: `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\7d1c48a9-1ec4-4969-b6b0-5440618f7526\scratchpad\draft_reader.py` and `...\scratchpad\run_expect.py` (scratch only, not repo code). Output, run with `./.venv/Scripts/python.exe -I`:

```
80
Counter({('NOT_YET_DECIDED','ALWAYS','APPLICABILITY_UNRESOLVED'): 59,
         ('NO_RULE_WILL_BE_PUBLISHED','ALWAYS','APPLICABLE'): 18,
         ('RULE_PUBLISHED','ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET','APPLICABLE'): 3})
[('EMS-CTRL-030','APPLICABLE'), ('EMS-CTRL-039','APPLICABLE'), ('EMS-CTRL-052','APPLICABLE')]
```

**D61-02 is CONFIRMED, not refuted.** Why the three rules are APPLICABLE: every rule needs the named fact `KNOWN_FALSE`, and the Phase 60 record has `production` and `ai_enabled` both `KNOWN_TRUE`, so every named field is known and the condition is not met.

Pre-registrable result counts for RiskMVP: `APPLICABLE` 21 (18 + 3), `NOT_APPLICABLE` 0, `APPLICABILITY_UNRESOLVED` 59. State counts: 59 / 18 / 3. Mutation figures computed (use as synthetic-case expectations): production `UNKNOWN` -> 61 unresolved, 19 applicable (CTRL-030 and -039 become unresolved; CTRL-052 stays applicable); production and ai_enabled `KNOWN_FALSE` -> the three `RULE_PUBLISHED` controls `NOT_APPLICABLE`; every fact `KNOWN_FALSE` -> still 59 unresolved / 18 applicable / 3 `NOT_APPLICABLE` (the NO_RULE controls stay `APPLICABLE`: consumption rule 1).

### The Phase 60 record and the sidecar

`docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json` (588 bytes, LF, ASCII, ends LF): keys `schema_version` (`"1.0.0"`), `target` (`repository` `https://github.com/oscarmackjr-twg/RiskMVP`, `commit` `42aa362c76980a934fbaa470e603b48c7ef4b0b7`), `ruling_record` (`.planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EFACT02-RULING.md`), `facts` (eight keys, each `"KNOWN_TRUE"` today). Fact names, in schema order: production, internet_exposed, contains_customer_data, ai_enabled, owner, tier, service_criticality, data_classification. Value encoding is the string enum `KNOWN_TRUE | KNOWN_FALSE | UNKNOWN`. The schema is `additionalProperties: false` at the root, `target` and `facts`; repository and ruling-record patterns reject a trailing LF (`"not": {"pattern": "\\n"}`), commit is `^[0-9a-f]{40}$` with `maxLength 40`. Four facts (owner, tier, service_criticality, data_classification) are not usable in rules in this version; they are carried in the record but never read by the resolution. [VERIFIED: schema file read]

Sidecar `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json.git-blob`: exactly 41 bytes: 40 lowercase hex characters then one LF (`e8637ed0aa94f616be1edcb96edb65a4d5a6843e\n`). The Phase 59 parser is `tests/test_ems_v2_pin_copy.py::sidecar_value`: split on `\n`, require exactly two parts, second empty, first matching 40-hex. The blob id of bytes is `sha1(b"blob %d\x00" % len(data) + data).hexdigest()` (`git_blob_id`). The reader (or loader) can compute the blob id of the authority bytes with `hashlib` alone and refuse when it differs from the sidecar; that stays inside D61-04 because it uses neither git nor a process. The view header then names a blob id the reader itself verified (recommended; the Phase 59 tests remain the check that the sidecar equals the EMS blob).

## Reader design (recommended, prescriptive)

- Exception class `DecisionReaderRefusal(ValueError)`; message `"<RULE_ID>: <reason>"`.
- `REFUSAL_RULES: dict[str, Callable[...]]` module-level, each rule `(doc, record) -> list[str]` of problems; `read_decisions` runs every rule, and raises if any problem exists, before building any row. This is the `COPY_RULES` / `_assert_load_bearing` pattern of `tests/test_ems_v2_target_questions.py` (lines 384-566): the load-bearing test builds an in-memory mutant, asserts the rule fires, then `monkeypatch.setitem(REFUSAL_RULES, tag, lambda *a: [])` and asserts the mutant is accepted, then restores. No file is edited and no on-disk leg exists (CLAUDE.md memory: classifier denies on-disk disarm legs).
- Pure core: `read_decisions(authority_bytes: bytes, record_bytes: bytes, schema_bytes: bytes) -> tuple[Decision...]`, `render_decision_view(...) -> bytes`. The schema bytes are a third argument so the core imports no path logic; the thin loader reads the three repository files plus the sidecar.
- Rows carry, in `control_id` order: `control_id`, `control_name`, `not_applicable_decision_state`, resolved result, the `resolution` row's `condition` key, `not_applicable_rule` (compact JSON from the copy, or `none`), `default_applicability_result`. Per D61-01 also show `classification_prerequisites` and `classification_unknown_treatment` verbatim (header lines, since they are identical for all 80; the reader must check that and refuse or show per row if they differ [recommended: a rule that refuses if they differ]).
- Refusal rule set to implement (each needs its own `test_<rule>_is_load_bearing`, and each half of a compound rule gets its own leg, per WR60-03 / WR60R2-04):
  1. `R1` decision state of any control not in `decision_states`, and `decision_states` is not exactly the three expected names.
  2. `R2` a control missing any required field (the 7 the reader reads: `control_id`, `control_name`, `not_applicable_decision_state`, `not_applicable_rule`, `default_applicability_result`, `classification_prerequisites`, `classification_unknown_treatment`).
  3. `R3` `RULE_PUBLISHED` control whose rule is null, not `combination == ALL_CONDITIONS_MUST_MATCH`, has zero conditions (`min_conditions`), repeats a field (`field_may_appear_once`), names a field outside `rule_condition_fields` or inside `fields_not_usable_in_rules`, or has a condition `state` outside `condition_states`. Split into at least three legs: unknown-field, not-usable-field, bad-state/shape.
  4. `R4` a non-`RULE_PUBLISHED` control carries a non-null rule [recommended].
  5. `R5` resolution rows: each of the five `(decision_state, condition)` pairs present exactly once, no extra pair, every result in `applicability_vocabulary` (exact-equality tests, not substring: IN60R3-01 found a substring `NAMED_FIELD not in condition` leak in S7).
  6. `R6` the flag `decision_state_governs_resolved_result` is exactly `true`, and `unknown_is_never_not_applicable` is `true` [recommended; the reader's whole semantics depends on them].
  7. `R7` record fails the schema (`Draft202012Validator`); plus records whose bytes are not valid UTF-8 JSON, and (recommended) a trailing-newline/CR check is NOT needed because the schema patterns already refuse them.
  8. `R8` duplicate or unsorted `control_id`s, or a count other than what the copy holds is NOT a refusal (count is read, not fixed), but duplicates are [recommended].
  9. `R9` (if the loader checks it) authority blob id differs from the sidecar.
- Keep the module free of the discovery tokens and the dynamic-access patterns listed in the trap audit.

## Architecture Patterns

### System Architecture Diagram

```
docs/ems_v2/ems_v2_applicability_authority_2_0_3.json  (+ .git-blob sidecar)
docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json   (Phase 60 record)
schemas/ems_v2_target_classification.schema.json
        | thin loader reads bytes (pathlib only)
        v
read_decisions(authority_bytes, record_bytes, schema_bytes)
   |-- REFUSAL_RULES (R1..R8) over the parsed docs ---- any problem --> raise DecisionReaderRefusal (no view)
   |-- resolution rows -> {(state, condition): result}
   |-- per control, in control_id order:
   |       state in {NO_RULE, NOT_YET} -> condition "ALWAYS"
   |       state RULE_PUBLISHED -> ANY_NAMED_FIELD_UNKNOWN | ALL_MET | NOT_ALL_MET  (from record facts)
   |       result = rows[(state, condition)]
   v
tuple of decisions + per-state counts (counted from the copy)
        | render_decision_view (pure, UTF-8, LF, ASCII)
        v
docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md   (committed)
        ^ byte-compared by test_the_decision_view_is_the_generator_output
(no evaluator, profile, run service or CLI imports the module: git grep -l ems_v2_decision_reader -- src lists only itself)
```

### Recommended Project Structure
```
src/hayes_verify/ems_v2_decision_reader.py            # new (Q9)
tests/test_ems_v2_decision_reader.py                  # refusals, consumption rules, purity, not-wired
tests/test_ems_v2_decision_view.py                    # (optional split) view regeneration + counts
docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md  # new; name contains decision_view and riskmvp
tests/suite_shards.json                               # R59-01: one sorted shard-3 row per new test file, same commit
.planning/phases/61-.../                              # plans, EREG record, summaries
```
No `tests/fixtures/ems_v2/` content (see trap T4), no `scripts/`, no new `schemas/` file is needed.

### Pattern: synthetic authority documents (D22-08)
Build mutants in memory from the vendored copy bytes (`json.loads`, edit, `json.dumps`) and, where a path is needed, write to `tmp_path` (never in-repo, no `--basetemp`). Put measured real values in synthetic fixtures (memory: synthetic fixtures shaped to fit hide failures): derive every synthetic case from the real copy's controls, e.g. flip the real CTRL-030 rule, not a hand-made toy.

### Anti-Patterns to Avoid
- **A literal result table in code** (`{"NOT_YET_DECIDED": "APPLICABILITY_UNRESOLVED", ...}`): violates D61-01; also makes the "mutate the copy" tests pass vacuously. A test must mutate a `resolution` row's `result` and see the view change.
- **Short-circuiting the UNKNOWN check** behind the first failing condition (statement 6).
- **Reading `default_applicability_result` or `classification_unknown_treatment` into the result.** They are shown, never applied.
- **Substring or `in` tests for rule conditions** (IN60R3-01); use equality on the whole key.
- **Normalising input** (stripping a trailing LF, tolerating CR): refuse rather than normalise (WR60-04 / WR60R2-02).
- **`getattr`, `hasattr`, `vars`, `globals()`, `__dict__`, `eval`, `__import__`, `import_module`** in the module (trap T1).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Record shape validation | a custom field checker | `Draft202012Validator` over `schemas/ems_v2_target_classification.schema.json` | The schema already carries newline/dot-segment guards that Phase 60 needed three review rounds to get right |
| Blob id of bytes | a new hasher helper design | the one-liner `sha1(b"blob %d\x00" % len + data)` already in `tests/test_ems_v2_pin_copy.py::git_blob_id` | keep identical; do not import the test module from src |
| Import closure analysis | a new AST walker | `import_closure(source, module_name)` from `tests/test_aa4_launcher_purity.py` with an own allowlist | proven non-vacuous with violator fixtures |
| Disarm legs | on-disk file edits | `monkeypatch.setitem(REFUSAL_RULES, tag, lambda ...: [])` | in-memory; the on-disk form is denied by the classifier |
| Phase-end comparison | a new compare script | the committed `59-EREG-COMPARE.py.txt`, unedited | Q11; compare script is pinned by sha256 of the baseline |
| Dispatch check | a new checker | `59-DISPATCH-CHECK.py.txt --end HEAD` | already covers Phase 61 plans |

## Trap audit (CONTEXT.md "Checks the researcher must run")

Each check was done by reading the test code and, where noted, running the sweep helper on the draft source. No pytest process was started (0 running before and after).

### T0. Pinned src closures, prefixes, import closures (CLEAR)
- `tests/test_run_service_pins.py:36` `PIN_PREFIXES = ("aa4_", "demo1a_", "demo1b_", "demo2_", "demo3_")`; the pinned set is enumerated by `PurePosixPath(m).name.startswith(prefix)` over `src/hayes_verify`. `ems_v2_decision_reader.py` matches none. The test also pins an independent seven-path CRLF allowlist (`CRLF_ALLOWLIST_PINNED`) unrelated to a new LF file. [VERIFIED: read lines 36-130, 236-257]
- Crash matrix name lists: `RUN_SERVICE_REACH_NAMES` (`tests/test_run_service_crash_matrix.py:5406`) and `RUN_SERVICE_IMPORT_CLOSURE` (`:7928`) list modules the run service imports; the new module is not imported by the run service (Q8), so both stay equal. Name lists keyed on `run_service_*` do not match `ems_v2_*`. [VERIFIED]
- `tests/test_demo3_debt_closure_allowlist.py`, `tests/test_demo1b_phase30_governance.py:387`, `tests/test_stream_*`: all key on `demo1b_`/`stream_` stems or on specific import graphs of named files. Unaffected. [VERIFIED by reading the enumerators]

### T1. Crash-matrix sweeps over EVERY tracked src file (ACTION REQUIRED in the module's style)
`tests/test_run_service_crash_matrix.py` runs these over every tracked `src/**/*.py` except the entry module, each comparing the findings to a pinned allowlist (`TRACKED_SRC_DYNAMIC_NAME_ACCESS` lists only existing modules; the others are empty `()`), so ANY finding in the new module fails the test once it is committed:
`test_no_other_src_module_has_unlisted_dynamic_name_access` (:6027), `test_no_tracked_src_module_has_unlisted_dynamic_name_access`, `test_no_tracked_src_module_reaches_the_builtins_unlisted` (:6604), `test_no_tracked_src_module_has_dynamic_resolution_reach` (:7798), `test_no_other_tracked_src_module_rebinds_an_entry_global` (:7904), `test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals` (:8919), `test_no_other_tracked_src_module_introspects_frames` (:9215), `test_no_other_tracked_src_module_reaches_the_entry_first_refusal` (:6740), `test_no_other_src_module_refers_to_the_seal` (:5152), plus the blob-equality pair `test_every_swept_src_file_matches_its_head_blob` (:8779) and `test_no_swept_src_file_holds_a_cr_after_crlf_stripping` (:9322).

What the module must avoid (from `_dynamic_name_access`, `BUILTIN_DYNAMIC_CALLS`, `NAME_ARGUMENT_CALLS`, `NAMESPACE_ATTRIBUTES`, `DYNAMIC_BUILTIN_NAMES`, lines 5789-5824): calls to `__import__`, `compile`, `eval`, `exec`, `locals`, `vars`, `import_module`, `__getattribute__`; `getattr/setattr/delattr/hasattr/attrgetter/methodcaller` with a first-name argument that is not a string literal; a bare `globals()`; any `__dict__`, `__globals__`, `f_globals`; those builtins used as values; `getmembers`, `builtins`, `__builtins__`; the identifier `_first_refusal`; and the names in `ENTRY_REBINDING_NAMES`. [VERIFIED] The scratch draft source (`draft_reader.py`) was passed through `_dynamic_name_access`, `_builtins_reach`, `_resolution_reach`, `_entry_rebinding`, `_frame_introspection` and `_seal_references` imported from that test module: all returned `[]`. The planner should require the executor to repeat that check on the real module (script in scratchpad, same call) before the commit, and to run the named tests after the commit.

Blob-equality timing hazard: `test_every_swept_src_file_matches_its_head_blob` requires `git ls-files -- src` to equal the HEAD tree listing. A module that is `git add`ed but not committed (or edited after commit) turns it red. Stage and commit the module in one step; edit before staging only. `git ls-files` ignores untracked files, so a not-yet-staged module cannot trip the T1 sweeps (this is why executors do not see them red early; they must be run after the commit). Write the module LF-only (`core.autocrlf` is `false` here; `git ls-files --eol` shows `i/lf w/lf` for every existing `ems_v2` file) with the Write tool.

### T2. Discovery tokens (ACTION REQUIRED: two literals to avoid)
`demo0_component_discovery.DECLARED_COMPONENTS` (17 components, dumped with a scratch script):
- Component 3 is a `source_token` search for the literal `applicability_state` across every `src/hayes_verify/**/*.py` except two named files; any new src file containing that substring changes component 3's `discovered_paths`, and `tests/test_demo0_component_discovery.py` plus `tests/test_demo0_control_support_matrix.py::test_matrix_module_does_not_perturb_phase_fifteen_component_discovery` compare live discovery with the recorded Phase 15 authority record. Do not write `applicability_state` anywhere in the module (docstrings and comments included). The copy's own key `not_applicable_decision_state` does not contain it (it contains `decision_state`); `default_applicability_result` does not either. [VERIFIED: grep of the draft and of the token]
- Component 9 broad glob `*live_evaluat*` over filenames and content token `live_evaluat`: do not use `live_evaluat` in the module name or text.
- Components 1, 2, 4, 6, 7, 8, 10 look for defined symbols or stems: `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `aa4_*`. Do not define those names.
- Components 5, 11-17 look in `src/hayes_verify/evaluator_families`, `schemas`, `contracts`, `generated`: the milestone adds no schema (a new `schemas/ems_v2_*.schema.json` would be searched for `result`/`evidence` id substrings for component 11; no schema is needed).
Run D at phase end is `tests/test_demo0_component_discovery.py` (13 passed in Phase 60); extend the run to `tests/test_demo0_control_support_matrix.py -k discovery` as a precaution.

### T3. Token sweep `HAYES_EMS_VALUE_PATTERNS` (CLEAR)
`tests/demo3_w1_builder.py:86-101`: `LIVE_PATH_GLOBS` = `src/hayes_verify/demo2_*.py`, `src/hayes_verify/demo3_*.py`, `docs/demo3/*`, `tests/fixtures/demo2/**/*`, `tests/fixtures/demo3/**/*`. The patterns ban `KNOWN_TRUE`, `KNOWN_FALSE`, `HAYES_HYPOTHETICAL_`, `RECOGNISED_NOT_APPLICABLE_RULE_KIND` and non-null `"not_applicable_rule":` / `"not_applicable_authority":`. `src/hayes_verify/ems_v2_*` and `docs/ems_v2/*` are outside every glob, so the reader and the view may contain those tokens (the view will carry the three rules, which names `KNOWN_FALSE`). [VERIFIED] Also verified: no other test sweeps the repository for `KNOWN_TRUE`/`KNOWN_FALSE` (grep of `tests/*.py` shows only demo1a/demo3 files that use those names as values, none as a sweep over `docs/` or `src/`).

### T4. Fixture census (ACTION REQUIRED: do not add anything under `tests/fixtures/`)
`tests/test_demo2_fixture_sweep.py:43,192`: `EXPECTED_CENSUS = {"json_files": 34, "ems_class_fixture_files": 2}` over `tests/fixtures` using `rglob("*")`, and it scans every fixture for EMS record-like keys. `tests/fixtures/ems_v2/` is listed as a Q9 path in the dispatch rule, but any `.json` there changes the census and turns `test_no_fixture_carries_an_ems_issued_record` (run B) red. Use in-memory mutants and `tmp_path` instead (D61-04 already says so). Phases 59 and 60 added nothing under `tests/fixtures/`.

### T5. Shard partition (ACTION REQUIRED, R59-01/R59-03)
`tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` compares every `tests/**/test_*.py` with `tests/suite_shards.json`. Current manifest: six shards; shard-3 has 55 files, and the four existing `tests/test_ems_v2_*.py` rows sit at lines 110-113. Each new `tests/test_ems_v2_*.py` needs one line `        "tests/test_ems_v2_<name>.py",` at its sorted position in shard-3's `files`, in the same commit as the file, no other byte changed (the sorted position of `test_ems_v2_decision_reader.py` is BEFORE `test_ems_v2_pin_copy.py` and `test_ems_v2_decision_view.py` sorts before `test_ems_v2_pin_copy.py` too; `test_ems_v2_decision_reader.py` < `test_ems_v2_decision_view.py`). `tests/test_demo3_debt_pins.py` tolerates an added row while seconds and counts do not move. The dispatch check leg D7 verifies this per commit. [VERIFIED: read manifest and D7 text]

### T6. Lint and line-length (ACTION REQUIRED)
`tests/test_lint_line_length_regression.py` checks every tracked `src/*.py` and `tests/*.py` (via `git ls-files`) for physical lines over 100 columns, with pinned carve-out counts (`_PINNED_ENFORCED_BY_EXEMPT_COUNT = 9`, `_PINNED_SINGLE_TOKEN_CARVE_OUT_COUNT = 16`), and `test_the_swept_surfaces_contain_no_tab_or_wide_character` forbids tabs and wide characters. `pyproject.toml`: `line-length = 100`, `extend-select = ["E501"]`. Every new `.py` must have no line over 100 columns, no tab, ASCII only. Run `./.venv/Scripts/python.exe -m ruff check <the new files>` only (never repo-wide, never `--fix`), then run this gate test file after lint (memory: ruff clean is not the lint contract). `tests/test_aa4_suite_lint.py` and `tests/test_aa4_suite_offline.py` derive their surfaces from `aa4_*` names and `tests/fixtures/aa4_*/` only; the new files are outside both. [VERIFIED: `_is_lint_surface_member`, `_is_aa4_suite_member`]

### T7. Credential sweep (CLEAR)
`tests/test_aa4_suite_credential_sweep.py` scans every tracked and untracked-not-ignored file (including `docs/`) for `gh[pousr]_` + 36 alnum, `github_pat_` + 40 chars and a PEM header. A new module, test or view must not contain those shapes (the repository URL and 40-hex commit are not matches). The in-repo basetemp trap (a non-ignored `--basetemp` directory) does not arise: no `--basetemp` is passed and `pyproject.toml addopts = --basetemp=.pytest-temp` already covers it as the repository's own setting. [VERIFIED]

### T8. Whole-repo walkers over `src/hayes_verify/*.py` (CLEAR, verified)
- `tests/test_demo0_authority_record.py:1240-1330`: scans every `src/hayes_verify/*.py` for call sites that supply `activation_record*` arguments to `classify_from_git_state`; asserts `scanned_names == every_module_name` (derived from the same glob). A new module that calls nothing of the kind is neutral. Avoid the identifiers `activation_record`, `activation_record_git_state`, `record_git_state` anyway.
- `tests/test_stream_identity_authority.py:462`: asserts no production module imports `stream_identity_authority`; neutral.
- `tests/test_demo1a_adoption_manifest.py:540`: byte-copy scan over `src/hayes_verify/*.py`, `tests/test_*.py`, `schemas/*.json` for an unregistered byte copy of an origin population blob or a `# demo1a-adoption:` header in the first 5 lines. The new files are original; do not start any file with that header.
- `tests/test_demo1a_certification.py`, `tests/test_demo1a_demo0_byte_unchanged.py`: groups keyed on `demo1a_*` / DEMO-0 directories; neutral.
No test enumerates `src/hayes_verify/` for a module inventory, `__init__` exports, a docs index or a schema inventory that keys on the module list (checked: `src/hayes_verify/__init__.py` is not an export table; the greps for `iterdir`, `glob("*.py")`, `rglob`, `ls-files` found only the files above). `docs/ems_v2/` is walked by no sweep other than the credential sweep (T7) and Phase 59's own tests.
[ASSUMED]: that no test module outside the ones grepped sweeps `docs/**/*.md` by content; the Phase 59 and 60 additions of `docs/ems_v2/*.md` and `.json` caused no extra red nodes in their runs A/B/C/D (59-EREG-RESULT, 60-EREG-RESULT: CHANGES 0), which is the evidence for it.

### T9. Not-wired (Q8)
`git grep -l ems_v2_decision_reader -- src` must list only `src/hayes_verify/ems_v2_decision_reader.py`. Enforce it with a test (see Threat T-61-04) rather than a plan-time command alone. Note `git grep` sees tracked files only; the test should instead walk `src/hayes_verify/**/*.py` on disk and also the git-tracked list is NOT needed (the test avoids subprocess), so use `Path.rglob` and exclude `__pycache__`.

## Pure-import test (D61-04) -- recommended

Reuse, do not edit, `tests/test_aa4_launcher_purity.py`:
- `import_closure(source: Path, module_name: str) -> (tops: set[str], dynamic: list[(module, call)])` follows only into first-party `hayes_verify` sources and reports every top-level import (function-local ones too, since it `ast.walk`s) and dynamic call sites (`FORBIDDEN_CALLS`: `__import__`, `import_module`, `eval`, `exec`, `compile`, `open`, `print`, `input`, `breakpoint`).
- `assert_pure` hard-codes `ALLOWED_IMPORTS = {"__future__", "typing"}`, so it is not directly reusable for a module that needs `json`/`hashlib`/`pathlib`/`jsonschema`. Do not edit it. The new test imports `import_closure` and `_require_in_repo`-style origin handling and applies its own allowlist:
  `ALLOWED = frozenset({"__future__", "typing", "json", "hashlib", "pathlib", "collections", "jsonschema"})` (trim to what the module actually imports; `os`, `sys`, `subprocess`, `socket`, `urllib`, `http`, `importlib`, `logging`, `shutil`, `tempfile`, `glob` stay out, which is what proves "no subprocess, no `os.environ`, no network, no git").
- Add the `assert_pure`-style non-vacuity: in-memory planted sources written to `tmp_path` (imports `subprocess`, `os`, `socket`; a function-local `import os`; `from os import environ`; `__import__("os")`; `open(...)`) each rejected by the same function, and a clean control accepted, the way `test_purity_assertion_rejects_known_violation` does it. Name them `test_the_import_allowlist_is_load_bearing` and `test_the_import_allowlist_accepts_the_real_module`.
- Add a second, independent AST check for `environ` and `getenv` attribute/name use and for `subprocess` strings, because the import allowlist alone cannot see `os` reached through `pathlib` objects (not possible) or a `jsonschema` transitive import (third-party; not followed). State this limit in the test docstring. Do not hold the literals `sub` + `process` in one token in the test source if the pins test style is copied (`test_the_pin_file_holds_no_literal_blob_list_and_spawns_no_process` forms the word by concatenation to keep itself clean).
- Hazard: `tests/test_aa4_launcher_purity.py` imports `hayes_verify.aa4_github_app_launcher` at module import; importing it from the new test is read-only and safe. Under the project interpreter binding, `_require_in_repo` guards against the foreign worktree shadowing (T-1-28).

Existing precedent also usable: `tests/test_demo3_module_surface.py` (`EXPECTED_TOPS` per module, `_module_import_problems`-style checks).

## View format (D61-06) -- recommended layout

File: `docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md`. UTF-8, LF, ASCII only (the copy has 0 non-ASCII bytes; keeping the view ASCII avoids the `git show` cp1252 decode trap in verify one-liners). Style of `EMS_2_0_3_PIN_RECORD.md`: a title, an agent-written provenance sentence ("Written by code ...; it rules on nothing"), `key: value` header lines, then the body.

Header lines: `authority_copy`, `authority_blob` (the id from the sidecar, equal to the id the reader computed), `authority_version` (read from the copy: `2.0.3`), `target_record` (the repository-relative record path), `target` (repository and commit read from the record), the eight fact states read from the record, the per-state counts read from the copy (`NOT_YET_DECIDED 59`, `NO_RULE_WILL_BE_PUBLISHED 18`, `RULE_PUBLISHED 3`, total 80), the per-result counts for the target, and the verbatim `classification_prerequisites` and `classification_unknown_treatment` (shown, not applied). Then the table, one row per control in `control_id` order, columns: `control_id | control_name | decision_state | result | resolution_condition | not_applicable_rule | default_applicability_result`. Escape `|` in cells (none occur today; the reader should refuse or escape; add a synthetic test that proves the escape or refusal is load-bearing). The copy's rule JSON is shown compact and verbatim.

Test (byte comparison, no `read_text`): `committed = VIEW_PATH.read_bytes(); regenerated = render(...); assert committed == regenerated`, plus `b"\r" not in committed`, ends with exactly one LF, decodes as ASCII. Mutation legs in memory: change one `resolution` row's result in the in-memory copy, change one fact, drop a control, and assert the regenerated bytes differ (this proves the view follows the copy and is the real "load-bearing" evidence for SC2/SC3). Also a counts test: the header counts equal `collections.Counter` of the copy's decision states computed in the test independently (the test must not call the reader to produce its own expectation; the pre-registered literals 59, 18, 3, 21, 0, 59 are asserted, as `test_the_pre_registered_figures_hold` does in Phase 60).

Writer: `write_decision_view()` in the test module (atomic write: encode first, temp file + `os.replace`, gate the commit on exit code: memory "append script truncates before encode"), invoked by the documented `./.venv/Scripts/python.exe -B -c "import sys; sys.path.insert(0,'tests'); import test_ems_v2_decision_view as m; m.write_decision_view()"`. Per the memory "Write scripts with the Write tool, not heredocs", write any helper script with Write.

## Common Pitfalls

### Pitfall 1: Short-circuit on the first failing condition
**What goes wrong:** a rule with two conditions where the first fails and the second names an UNKNOWN field returns `APPLICABLE` instead of `APPLICABILITY_UNRESOLVED` (statement 6, `no_short_circuit`).
**How to avoid:** compute `any(unknown)` over all named fields first. **Warning sign:** no synthetic two-condition test; the real copy has none, so only a synthetic mutant exercises it.

### Pitfall 2: Load-bearing leg that stays green with a half of the rule deleted
**What goes wrong:** WR60-03, WR60R2-04, IN60R3-01 (Phase 60): a leg whose mutant trips both halves of a compound rule passes when one half is deleted.
**How to avoid:** one rule per refusal concern; per-half legs; assert the exact problem text; mutate to trip only that half. The `_assert_load_bearing` three-step (control clean, mutant fires, disarmed mutant passes, restored mutant fires) is the template.

### Pitfall 3: Constant results hidden behind the table
**What goes wrong:** results coded literally give a green test when the copy changes. **How to avoid:** the view-follows-the-copy mutation tests above.

### Pitfall 4: Verification digest and 40-hex source literals
`tests/test_run_service_pins.py` asserts that only the opening commit's 40-hex appears in THAT file; unrelated to new files. But memory "gate-plan traps" records pinned text tripping its own sweeps: keep the target commit `42aa362c76980a934fbaa470e603b48c7ef4b0b7` out of the module source (read it from the record), and have tests read it from the record too.

### Pitfall 5: git show decoding and byte comparison
Verify one-liners that compare `git show HEAD:<view>` text against the file flag non-ASCII as changed under cp1252 (memory). The view is ASCII, and tests compare bytes. In verification commands compare bytes or set `PYTHONUTF8=1` inside the script, not as a `VAR=... &&` prefix.

### Pitfall 6: Long pytest and processes
Run only targeted files. Check `ps -W | grep -i venv | grep -ic "pytho[n]"` is 0 before any pytest. Background anything over a minute with `run_in_background`, unpiped (a piped pytest's exit code is `tail`'s). Never pass `--basetemp`.

### Pitfall 7: Staging order for src
See T1: a staged-not-committed or later-edited src module turns the head-blob test red. Edit, then commit once.

### Pitfall 8: Executors reaching for forbidden git verbs and scratch files
Memory: an executor ran `git checkout --`; another left scratch files. Dispatch prompts must name the hand-revert path (write bytes captured from `git show HEAD:<path>` with the venv Python) and compare the full porcelain count after each executor (`git status --porcelain -uall`).

## Phase 59/60 precedent

### Plan split in Phase 60 (21 plans in Phases 59+60 total; Phase 60 has 13)
Phase 60 split: 60-01 generator and copy rules + question sheet; 60-02..05 schema, record coupling, ruling parser; 60-06 checkpoint mechanics; 60-07 the record (EV60-G); 60-08 phase-end EREG run (orchestrator-run, `autonomous: false`); 60-09..13 gap closures from three review rounds (R1 found WR60-01..06, R2 WR60R2-01..04, R3 WR60R3-01 plus IN60R3-01..04). The recorded lessons: refuse rather than normalise; every compound rule gets a leg per half; a gate that passes on an agent-written line is fail-open (WR60R3-01); the verifier probes values, not missing fields (memory), so never let it settle a refusal-path question; review rounds are advised BEFORE freezing the view.

### Recommended Phase 61 split (suggestion; the plan split is Claude's discretion)
| Plan | Wave | Content | Files |
|------|------|---------|-------|
| 61-01 | 1 | pre-registration record (the figures above, measured before code), dispatch/trap script in scratchpad; no repo file other than `.planning/` | .planning only |
| 61-02 | 2 | reader module core: parse, `REFUSAL_RULES`, resolution, `render_decision_view`; tests for the three consumption rules and each refusal rule with load-bearing legs; shard row | src + tests + `tests/suite_shards.json` |
| 61-03 | 3 | purity AST test, not-wired test, crash-matrix self-sweep (calls the six helpers on the module) | tests (`test_ems_v2_decision_reader_purity.py` or inside 02's file; if a separate file, a second shard row) |
| 61-04 | 4 | the view: writer, committed `.md`, regeneration/byte test, counts test, SC2 over the vendored copy | docs + tests |
| 61-05 | 5 | code-review round(s) gate, then gap plans as needed (expect 1-3 rounds) | .planning |
| 61-06 | last | phase-end EREG run (A, B, C, D), written EREG-01 record for Phases 59, 60, 61, dispatch check, orchestrator-run, `autonomous: false` | .planning only |
Each plan carries exactly one `## Permitted paths (v6.4 dispatch rule)` section.

## EREG-01 phase-end procedure

[VERIFIED: read `60-08-PLAN.md`, `60-EREG-RESULT.md`, `59-DISPATCH-CHECK.py.txt`, `v6.4-DISPATCH-RULE.md`, `59-RULINGS-PLAN.md`.]

**Base:** `2237ab9d23c4115551ed270b0f9a3774a4490020` (the v6.4 base). **Baseline:** `59-EREG-BASELINE-RUN.txt` (runs A and B; pre-registered 1089 and 348 passed). **Compare script (use as committed, unedited):** `59-EREG-COMPARE.py.txt`; the 4-argument form is pinned to the Phase 59 set; a later phase passes `--runs A,B --uncompared C,D`; exit 0 only for `CHANGES 0`.

Run A (`-q -rA -p tests.aa4_suite_netblock` plus ten files): `tests/test_run_service_pins.py tests/test_demo1a_applicability_resolution.py tests/test_run_service_applicability_pin.py tests/test_demo3_w1_reach.py tests/test_demo1a_w1_diagnosis.py tests/test_run_service_crash_matrix.py tests/test_demo1a_target_allowlist_pins.py tests/test_demo3_debt_pins.py tests/test_demo1a_certification.py tests/test_v62_closing_packet.py` (about 10.5 minutes; includes the crash-matrix sweeps of T1, so the new module is exercised here). Run B: `tests/test_suite_shard_partition.py tests/test_demo2_fixture_sweep.py tests/test_aa4_suite_credential_sweep.py tests/test_lint_line_length_regression.py tests/test_demo1b_consumption_record.py tests/test_demo1b_acceptance_gate_record.py tests/test_aa4_suite_lint.py tests/test_suite_shard_completeness.py tests/test_suite_shard_signed_list.py tests/test_suite_shard_six_measurement.py tests/test_suite_shard_six_tools.py tests/test_v61_closing_packet.py tests/test_demo3_debt_suite_measurement.py` (about 5.5 minutes; includes T4, T5, T6, T7). Run C (uncompared): the `tests/test_ems_v2_*.py` files (now five or six with Phase 61's). Run D (uncompared): `tests/test_demo0_component_discovery.py` (13 passed). Each run: one `run_in_background` Bash call, unpiped, no `--basetemp`, one pytest process at a time (process count 0 before each, written to a scratch file), before/after `date -u` windows, then Kernel-Power 506/507 read for the window (Modern Standby stalls the governed suite; read before blaming code), output to scratch, then a transcript writer script producing `61-EREG-PHASE-END-RUN.txt` in the baseline format (nine `# ` keys per run: `command`, `run_commit`, `date`, `window_utc`, `worktree_diff_names`, `worktree_diff_sha256`, `kernel_power_506_507`, `pytest_exit`, `final`, then pytest's `-rA` lines; line 1 `# record: EREG-01 phase-end run ...`, line 2 `# watchlist: run B is an agent choice (planner), not a ruling`). Run at HEAD = the plan base, with no uncommitted change to a tracked file beyond the protected ones (compare `git status --porcelain -uall` and `git diff | sha256sum` before and after; they must be unchanged).

Compare: `./.venv/Scripts/python.exe -B ".planning/phases/59-.../59-EREG-COMPARE.py.txt" --baseline ".../59-EREG-BASELINE-RUN.txt" --phase-end ".../61-EREG-PHASE-END-RUN.txt" --runs A,B --uncompared C,D` -> expected `RUNS A B`, `CHANGES 0`. Any CHANGED, MISSING, ADDED, EXIT, SKIPS or FINAL line and any red node in C or D goes to the developer one by one through the orchestrator's own AskUserQuestion, ruling recorded verbatim (`61-EREG-RULINGS.md`), committed alone; never repaired, never re-run silently. The task is `checkpoint:human-action`, `gate="blocking"`, never auto-approved (CLAUDE.md).

SC4 commands (printed in the result file): `git diff --name-status --diff-filter=MDRT 2237ab9d23c4115551ed270b0f9a3774a4490020 HEAD -- src schemas tests scripts docs .gitignore` must print exactly one line, `M	tests/suite_shards.json` (the R59-01 exception, checked by leg D7); and `git diff --name-only --diff-filter=A <base> HEAD -- src schemas tests scripts docs` must list only paths matching `tests/test_ems_v2_*.py`, `docs/ems_v2/*`, `schemas/ems_v2_*.schema.json` and, new in Phase 61, `src/hayes_verify/ems_v2_decision_reader.py`. Check that the dispatch checker's added-path allowlist includes that `src` path (it reads `v6.4-DISPATCH-RULE.md`, which lists it; the self-test covers it). Also run `59-DISPATCH-CHECK.py.txt --end HEAD` and `--end <EV61-commit>`; both must end `PROBLEMS 0`. [ASSUMED: that the check's D9 whole-tree leg accepts the new src path; Phase 59-61 plans were included in its census from the start (it reads `(59|60|61)-*/NN-NN-PLAN.md`) but no run has yet had a `src/` add. Verify with a plan-time dry run: `./.venv/Scripts/python.exe -B <check> --end HEAD` on the Phase 61 plans before any src file exists, and re-run after the module commit.]

Written EREG-01 record for Phases 59-61 (new `61-EREG-RESULT.md`, plus a cross-phase table): cite `59-EREG-RESULT.md` and `59-EREG-SC5-RESULT.md` (Phase 59: the baseline and the SC5 re-run), `60-EREG-RESULT.md` (CHANGES 0; runs C `222 passed`, D `13 passed`), and Phase 61's own, with each result as a verbatim line, and the three SC4 outputs. The record rules on nothing. Tracking (ROADMAP, STATE, REQUIREMENTS) is written by hand by the orchestrator, outside the plan, with raw-byte checks (memory: ROADMAP CRLF/LF mixed endings; `requirements.mark-complete` ticks too early; `phase.complete` unreliable; do not run the gsd-sdk tracking helpers).

### The `## Permitted paths (v6.4 dispatch rule)` section (verbatim format; the check parses it)
Exactly one heading line `## Permitted paths (v6.4 dispatch rule)` per PLAN.md, then (blank lines allowed) exactly these six lines in this order, each a prefix then `none` or backticked paths joined by `, `:
```
- src/: `src/hayes_verify/ems_v2_decision_reader.py`   (or none)
- schemas/: none
- tests/: `tests/test_ems_v2_decision_reader.py`, `tests/suite_shards.json`
- docs/: `docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md`
- scripts/: none
- .planning/ (only these): `.planning/phases/61-.../61-0N-SUMMARY.md`, ...
```
The union of listed paths must equal the frontmatter `files_modified`; each path sits under its line's directory and (outside `.planning/`) matches a Q9 glob (`tests/suite_shards.json` only on the tests line); every non-`.planning/` path other than the manifest must be absent at the base; the plan cites `.planning/v6.4-DISPATCH-RULE.md` by path; plan run by the orchestrator records the citation in its SUMMARY. The stop sentence from the rule applies to any plan: any edit to an existing file other than the manifest row, any path a plan does not list, or any existing test a new file turns red, is a stop reported to the orchestrator for the developer.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | No test outside those grepped sweeps `docs/**/*.md` by content | Trap T8 | A green-in-research doc turns a test red at phase end; surfaces in run B/at the first commit, is a stop-and-ask finding, not a silent repair |
| A2 | `59-DISPATCH-CHECK.py.txt` D9 accepts the new `src/hayes_verify/ems_v2_decision_reader.py` path (no run has had a src add) | EREG procedure | the check prints a problem; a developer ruling would be needed about the check, not about the module. Dry-run it before the module commit |
| A3 | Recommended refusal rules R4, R6, R8 and the `classification_prerequisites`-identical check go beyond the five examples in D61-05 | Reader design | They are consistent with D61-05's "unexpected shape" wording; the developer may consider them extra. Low risk; list them in the plan so the checker can see them |
| A4 | jsonschema's transitive imports (referencing, urllib) do not count against D61-04 | Pure-import test | If the developer reads "no network" transitively, schema validation would have to move to the loader/test. The module imports no network code itself; flag in the plan |
| A5 | Loader location (same module, `pathlib` allowed) satisfies "A thin loader reads the two files" | Reader design | If the loader should be outside `src`, the import allowlist loses `pathlib`; design choice, not a ruling |

## Open Questions

1. **Does the reader take the schema as a third bytes argument, or load it itself?**
   - Known: D61-05 requires schema failure to refuse; D61-04 says bytes in.
   - Recommendation: third bytes argument; the loader supplies it. Plan states it explicitly.
2. **Where does the writer for the view live?** `scripts/` is forbidden; CONTEXT lists no script path. Recommendation: `write_decision_view()` in the view test module (Phase 60 precedent `write_question_sheet`).
3. **Shard row sort positions** depend on the final test file names; the planner measures the sorted index at plan time and records it (Phase 59 measured index 39 of 51, now 55 entries).

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12.10 | none (never bare `python`) |
| jsonschema | record validation | yes | 4.26.0 | -- |
| pytest | tests | yes | in venv | -- |
| ruff | lint of new files | yes | 0.16.3 | -- |
| git | SC4 commands, commits | yes | on PATH | -- |
| Git Bash / PowerShell | commands, Kernel-Power read | yes | -- | PowerShell if Git Bash start-up crashes (exit 5) |
| `../ems` | not used | n/a | -- | Phase 61 never reads it |

**Missing dependencies:** none.

## Validation Architecture

(`.planning/config.json` has no `workflow.nyquist_validation` key: treated as enabled.)

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8 (venv), `-p tests.aa4_suite_netblock` per repository config |
| Config file | `pyproject.toml` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`: never add another `--basetemp`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_decision_reader.py` |
| Full suite command | NOT run (hours; Q3: no full governed suite). Phase gate = runs A, B, C, D of the EREG procedure |

### Phase Requirements -> Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| EREAD-01 | NO_RULE control with every fact KNOWN_FALSE stays a decision (APPLICABLE, never NOT_APPLICABLE) | unit, synthetic | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_decision_reader.py -k no_rule` | Wave 0 |
| EREAD-01 | NOT_YET_DECIDED shows undecided (APPLICABILITY_UNRESOLVED) | unit | `... -k not_yet_decided` | Wave 0 |
| EREAD-01 | RULE_PUBLISHED with UNKNOWN named field -> APPLICABILITY_UNRESOLVED (also two-condition no-short-circuit) | unit | `... -k unknown` | Wave 0 |
| EREAD-01 | RULE_PUBLISHED, all conditions met -> NOT_APPLICABLE; not all met -> APPLICABLE | unit | `... -k rule_published` | Wave 0 |
| EREAD-01 | each refusal rule R1..R9 fires and has `test_<rule>_is_load_bearing` | unit, in-memory | `... -k load_bearing` | Wave 0 |
| EREAD-01 | result follows the copy's resolution rows (mutating a row changes the result) | unit | `... -k follows_the_copy` | Wave 0 |
| EREAD-01 | D61-04 purity: AST import allowlist, no environ/subprocess/network/git; non-vacuity plants | AST | `... -k import_allowlist` | Wave 0 |
| EREAD-01 / SC4 | module named by no other src file | AST/file walk | `... -k not_wired` | Wave 0 |
| EREAD-01 | module passes the six crash-matrix sweep helpers and the discovery tokens (`applicability_state`, `live_evaluat` absent) | AST/text | `... -k module_hygiene` | Wave 0 |
| EVIEW-01 / SC2 | reader over vendored copy and Phase 60 record gives 59/18/3 states and 21/0/59 results, read from the copy | integration | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_decision_view.py -k figures` | Wave 0 |
| EVIEW-01 / SC3 | committed view equals regenerated bytes; 80 rows; LF/ASCII | byte | `... -k view_is_the_generator_output` | Wave 0 |
| EREG-01 | Runs A and B CHANGES 0; SC4 diffs; dispatch check PROBLEMS 0 | phase-end, orchestrator | the compare command in "EREG-01 phase-end procedure" | .planning only |

### Sampling Rate
- **Per task commit:** the new test file(s) named by that task, plus `ruff check` on the task's files only, plus `tests/test_ems_v2_pin_copy.py tests/test_ems_v2_target_classification.py` when the view or reader reads the copy/record.
- **Per wave merge (after the src commit):** crash-matrix sweep tests by `-k` (`dynamic_name_access or builtins_reach or dynamic_resolution_reach or rebinds_an_entry_global or introspects_frames or entry_first_refusal or refers_to_the_seal or matches_its_head_blob or holds_a_cr_after`) on `tests/test_run_service_crash_matrix.py` in the background; `tests/test_suite_shard_partition.py tests/test_lint_line_length_regression.py tests/test_demo2_fixture_sweep.py tests/test_demo0_component_discovery.py tests/test_run_service_pins.py`.
- **Phase gate:** runs A, B, C, D in the background, one pytest at a time, then the compare script and the dispatch check; no full suite.

### Wave 0 Gaps
- [ ] `tests/test_ems_v2_decision_reader.py` -- EREAD-01 consumption rules, refusals, purity, not-wired
- [ ] `tests/test_ems_v2_decision_view.py` -- EVIEW-01, SC2 figures (may be merged with the reader tests; each file needs its shard row)
- [ ] two sorted shard-3 rows in `tests/suite_shards.json`
- [ ] no framework install needed

## Security Domain

`security_enforcement` is not set to false: included. This phase handles no secrets, network, authentication or sessions; the relevant ASVS surface is input validation and integrity of a generated record.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | the reader holds no credential (CLAUDE.md Scope) |
| V3 Session Management | no | -- |
| V4 Access Control | no | read-only repository files |
| V5 Input Validation | yes | `Draft202012Validator` over the record; shape refusal rules R1-R8 over the authority; refuse rather than normalise |
| V6 Cryptography | no (integrity only) | git blob SHA-1 equality with the sidecar, as Phase 59 does; no new crypto |

### Known Threat Patterns (candidate threat-model rows; each names its enforcing check per CLAUDE.md)

Every row below is `mitigate`; the Mitigation Plan cell is the named executable check, which must be created by a task in the same plan (name the task in the plan).

| ID | Threat (STRIDE) | Enforcing check (must exist; named in the plan) |
|----|-----------------|--------------------------------------------------|
| T-61-01 | Tampering/Integrity: `NO_RULE_WILL_BE_PUBLISHED` is shown or resolved as not-applicable | `test_no_rule_published_is_a_decision_never_not_applicable` (all facts KNOWN_FALSE synthetic, asserts `APPLICABLE` and the `ALWAYS` row), with `test_the_no_rule_resolution_rule_is_load_bearing` (mutate the copy's row to `NOT_APPLICABLE`, see the view change) |
| T-61-02 | Tampering: `UNKNOWN` fact resolves a rule control to `NOT_APPLICABLE` or `APPLICABLE` | `test_unknown_named_field_is_unresolved` incl. the two-condition no-short-circuit case; `test_the_unknown_precedence_is_load_bearing` (in-memory swap of the check order fails it) |
| T-61-03 | Information disclosure/Spoofing: `NOT_YET_DECIDED` presented as decided or defaulted | `test_not_yet_decided_shows_undecided` and the counts figure test `test_the_pre_registered_figures_hold` (59 / 59 unresolved) |
| T-61-04 | Elevation/Scope: the reader is wired into an evaluator, profile, run service or CLI (Q8) | `test_no_other_src_module_names_the_decision_reader` (walks `src/hayes_verify/**/*.py`, asserts only the module itself contains `ems_v2_decision_reader`, with a planted-file non-vacuity leg) |
| T-61-05 | Elevation: the reader acquires subprocess, `os.environ`, network or git capability (D61-04) | `test_the_import_allowlist_accepts_the_real_module` and `test_the_import_allowlist_is_load_bearing` (planted `subprocess`/`os`/`socket`/`from os import environ`/function-local import/`__import__` each rejected) plus an AST `environ|getenv|Popen|run` name check |
| T-61-06 | Tampering: partial or guessed decisions shown after an unexpected shape | `test_<rule>_is_load_bearing` for each of R1-R9, each also asserting no view/rows returned (the raise leaves no partial output) |
| T-61-07 | Tampering: the committed view drifts from the copy/record | `test_the_decision_view_is_the_generator_output` (byte equality) and the three mutation legs (row result, fact, dropped control) |
| T-61-08 | Integrity: authority bytes differ from the pin (wrong blob) | R9 `test_the_blob_check_is_load_bearing` in memory; and the unchanged Phase 59 `tests/test_ems_v2_pin_copy.py` (run C) |
| T-61-09 | Repudiation/Scope: an existing file edited or a path outside Q9 added | `59-DISPATCH-CHECK.py.txt --end HEAD` exits 0 printing `PROBLEMS 0`; SC4 `git diff --name-status --diff-filter=MDRT 2237ab9d23c4115551ed270b0f9a3774a4490020 HEAD -- src schemas tests scripts docs .gitignore` prints exactly `M	tests/suite_shards.json` |
| T-61-10 | Tampering/regression: a new file turns an existing test red (module hygiene, shard row, census, line length) | EREG runs A and B compared by `59-EREG-COMPARE.py.txt` (`CHANGES 0`); `test_the_module_passes_the_crash_matrix_sweeps` (calls the six helper functions on the module's AST) |
| T-61-11 | Spoofing: an agent-authored ruling recorded for the developer's checkpoint (EREG findings) | the `checkpoint:human-action` task's verify one-liner (Phase 60 form: one `## F<n> --` section with a verbatim question and selected-option line per FINDING, counted by `grep -c`), plus `autonomous: false`; a `STOP_FINDINGS_UNANSWERED` exit when counts differ. This is a human checkpoint and is never auto-approved |
| T-61-12 | Interpreter/worktree: bare `python` or a forbidden git verb in a command | the hooks enforce it mechanically (`guard.py`); plans embed the `./.venv/Scripts/python.exe` form; the verify one-liners start with `cd /c/temp/standars/hayes-verify` (absolute) and check `ps -W` process count; `git status --porcelain -uall` before/after |

## Sources

### Primary (HIGH confidence, read or run in this session)
- `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json` and `.git-blob` -- shape, rows, counts, rules (scripts in scratchpad)
- `docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json`, `schemas/ems_v2_target_classification.schema.json`, `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md`
- `tests/test_run_service_pins.py`, `tests/test_run_service_crash_matrix.py` (lines 5152, 5406, 5789-5824, 6027-6040, 6324-6338, 6430-6470, 6604-6640, 7798-7830, 7904+, 7928+, 7985-8010, 8779+, 8919+, 9215+, 9322+), `tests/test_demo0_authority_record.py:1236-1330`, `tests/test_demo0_control_support_matrix.py:1050-1090`, `src/hayes_verify/demo0_component_discovery.py` (components dumped by scratch script), `tests/demo3_w1_builder.py:86-101`, `tests/test_demo2_fixture_sweep.py`, `tests/test_lint_line_length_regression.py`, `tests/test_aa4_suite_credential_sweep.py`, `tests/test_aa4_suite_lint.py`, `tests/test_aa4_suite_offline.py`, `tests/test_demo1a_adoption_manifest.py`, `tests/test_suite_shard_partition.py` (via 59-RULINGS-PLAN.md), `tests/suite_shards.json`, `tests/test_aa4_launcher_purity.py`, `tests/test_ems_v2_target_questions.py`, `tests/test_ems_v2_pin_copy.py`, `tests/test_ems_v2_target_classification.py`
- `.planning/v6.4-DISPATCH-RULE.md`, `59-RULINGS-PLAN.md`, `59-DISPATCH-CHECK.py.txt`, `59-EREG-COMPARE.py.txt` (header), `60-08-PLAN.md`, `60-EREG-RESULT.md`, `60-REVIEW*.md`, `61-CONTEXT.md`, `61-DISCUSSION-LOG.md`, ROADMAP Phase 61 section, REQUIREMENTS EREAD-01/EVIEW-01/EREG-01
- Scratchpad scripts: `...\scratchpad\draft_reader.py`, `run_expect.py`, `sweep_draft.py`, `sigs.py` (not repo files)

### Secondary / Tertiary
- none (no web or Context7 lookups were needed; the work is repository-internal. jsonschema 4.26.0 was confirmed by importing it from the venv.)

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH -- no new package; versions measured from the venv.
- Architecture and resolution semantics: HIGH -- the authority rows are explicit and a scratch implementation reproduced D61-02.
- Trap audit: MEDIUM-HIGH -- checked by reading each sweep's enumerator and by running the six crash-matrix helpers on a draft; the full tests were not run (no module exists yet), so the first real confirmation is the post-commit targeted runs listed under Sampling Rate.
- Pitfalls: HIGH -- drawn from Phase 60 review reports and the memory-cited traps.

**Research date:** 2026-11-21
**Valid until:** until the vendored copy, record, or any of the swept tests change (stable; re-measure after any Wave 2D edit to a tracked src file).
