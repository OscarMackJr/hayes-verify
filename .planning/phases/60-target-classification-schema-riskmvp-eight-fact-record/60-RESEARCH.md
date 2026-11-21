# Phase 60: Target Classification -- Schema & RiskMVP Eight-Fact Record - Research

**Researched:** 2026-11-21
**Domain:** JSON Schema (Draft 2020-12) + a committed ruling-record parsing test + a blocking human checkpoint, all fixture-only, new files only (v6.4 dispatch rule)
**Confidence:** HIGH for the sweep inventory, the vendored-copy measurements, the schema convention and the Phase 59 tooling (all measured or read in this session); MEDIUM for "no existing test turns red" (read by grep and code reading plus targeted file runs; no file was added, per the protected worktree, so the proof is a rehearsal the plan must run, see Pitfall 1)

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
(D60-01..D60-09, copied from `60-CONTEXT.md` § Implementation Decisions)

- **D60-01:** "Finding, then ask state (Recommended)".
  - **The finding.** A finding record quotes the vendored v2 text:
    - `not_applicable_semantics.fields_not_usable_in_rules_statement`: "owner, tier, service_criticality and data_classification are declared classification fields that are not usable in rules in this version.";
    - `not_applicable_semantics.field_definitions` defines only `ai_enabled`, `contains_customer_data`, `internet_exposed` and `production`.
  - **What it states.** v2 gives `owner`, `tier`, `service_criticality` and `data_classification` the three states but no meaning, so no control's result depends on them.
  - **How they are asked.** Each of the four questions repeats that, and the developer's answer is recorded as given. No agent supplies, paraphrases or proposes a meaning.
- **D60-02:** "States only (Recommended)".
  - Each fact in the record is exactly `KNOWN_TRUE`, `KNOWN_FALSE` or `UNKNOWN`.
  - There is no free-text value, owner name or tier number. The schema forbids extra fields on a fact.
- **D60-03:** "Definition + effect (Recommended)". Each of the 8 questions shows:
  - the fact name;
  - the v2 definition quoted verbatim, or, for the four in D60-01, the statement that v2 defines none and that the field is not usable in rules;
  - a neutral statement of what each state does, as the vendored v2 resolution table gives it. The measured rule-based controls are EMS-CTRL-030 Disaster Recovery Testing and EMS-CTRL-039 Release Approval Workflow (`production` KNOWN_FALSE) and EMS-CTRL-052 AI Attribution (`ai_enabled` KNOWN_FALSE). KNOWN_FALSE on that field makes the control NOT_APPLICABLE, KNOWN_TRUE makes it APPLICABLE, and UNKNOWN leaves it APPLICABILITY_UNRESOLVED. For a fact no rule names, the question says no control's result changes.
  - **No option is marked "(Recommended)".** The three options are exactly the three states, in the order `KNOWN_TRUE`, `KNOWN_FALSE`, `UNKNOWN`.
  - The effect text is generated from the vendored copy by script, or checked against it, not written from memory.
- **D60-04:** "Execution checkpoint (Recommended)".
  - The values are asked in an orchestrator-run plan. It is a `checkpoint:human-verify` gate: blocking, never auto-approved, never satisfied by agent-authored text.
  - It comes after the schema and its tests are committed.
  - The ruling record is committed alone. Then the RiskMVP record is written from it by script.
  - Until the checkpoint is performed, the correct record is that it has not been performed.
- **D60-05:** "One per call; Other is a finding (Recommended)".
  - There are 8 separate `AskUserQuestion` calls, one fact each, `multiSelect` false, with exactly the three states as options.
  - **Free text.** An "Other" answer is recorded verbatim as a finding. That fact stays unanswered until the developer selects one of the three states. No agent maps free text to a state.
- **D60-06:** "docs/ems_v2/ (Recommended)".
  - The RiskMVP record is a new JSON file under `docs/ems_v2/`, next to the 2.0.3 copy and the pin record. The planner picks its name, which must contain `riskmvp` and the short commit `42aa362c`.
  - It is not under `tests/fixtures/ems_v2/`, because the demo2 fixture census pins `json_files` at 34 (R59-02 precedent).
  - The Phase 61 reader takes it as input.
- **D60-07:** "Target + ruling ref (Recommended)". Besides the eight facts, the record carries:
  - the repository URL `https://github.com/oscarmackjr-twg/RiskMVP`;
  - the full commit `42aa362c76980a934fbaa470e603b48c7ef4b0b7`;
  - a schema version;
  - the repository-relative path of the Phase 60 ruling record the values came from.

  The schema has `additionalProperties: false` at the root and on the facts object, and it requires all eight keys.
- **D60-08:** "Parse the ruling record (Recommended)". A committed `tests/test_ems_v2_*.py` test:
  - reads the committed Phase 60 ruling file;
  - takes each fact's `**Option selected (verbatim):**` line;
  - asserts there are exactly 8 fact sections, one per fact name, with no duplicates and no missing fact;
  - asserts the RiskMVP record's eight values equal them.

  Each rule has an in-memory leg that shows it can fail, `test_<rule>_is_load_bearing`, as in Phase 59. There are no on-disk disarm legs.
- **D60-09:** "Keep answers, pause (Recommended)".
  - If the checkpoint stops partway, the answered facts are committed verbatim in the ruling record.
  - No RiskMVP record is written, because the schema needs all 8 and no agent may default one.
  - The phase pauses at the checkpoint, and later only the unanswered facts are asked.
  - A partial ruling fills only the facts it names (SC2).

### Claude's Discretion
- The schema's `$id`, title, version string and draft, matching the existing `schemas/` convention.
- The exact names of the ruling record (under the phase directory), the finding record and the new test files, inside the Q9 patterns.
- How the effect text in D60-03 is derived from the vendored copy, as long as a script or test ties it to the copy.
- Plan split and wave order, with the D60-04 checkpoint after the schema and tests, and the ruling committed alone.

### Deferred Ideas (OUT OF SCOPE)
- Raw values behind facts (owner name, tier number) were declined (D60-02). If wanted later, they would need an EMS definition first.
- An EMS request for definitions of the four undefined fields was offered and not chosen (D60-01). That remains possible in a later milestone.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| EFACT-01 | New schema `schemas/ems_v2_target_classification.schema.json` requires all eight facts, each of three states; a committed record carries them for RiskMVP at `42aa362c...`; no pinned schema/contract edited | § Schema design, § Sweep inventory (nothing fires), § Q2 literals, `test_ems_v2_*` validation legs (SC1) |
| EFACT-02 | Each value is the developer's, one at a time at a blocking human checkpoint, verbatim; no agent infers or defaults; UNKNOWN keeps a rule-based control `APPLICABILITY_UNRESOLVED` (Phase 61 applies it) | § Ruling-record skeleton, § Parser rules R1-R10, § Three-state rehearsal, § Question generator |
| EREG-01 (phase-end, SC4) | No existing test changes outcome vs `59-EREG-BASELINE-RUN.txt`; new-files-only vs `2237ab9d23` | § Phase-end machinery (commands, runtimes, runs A and B both required) |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **Threat-model rule.** Every `mitigate` row in a plan's `<threat_model>` must name its enforcing check (a test function name, a schema constraint, a command with its assertion) or carry `accept` with a rationale. A gate the plan describes must be created by a task in that same plan. See § Threat rows the plans need, for candidate rows with their named checks.
- **Human checkpoints.** `checkpoint:human-verify` is valid, never satisfied by agent-authored text, never auto-approvable (regardless of `workflow.auto_advance`), a partial ruling closes only the part ruled. "If a checkpoint has not been performed, the correct record is that it has not been performed."
- **Interpreter.** Always `./.venv/Scripts/python.exe`; never bare `python`/`pytest`.
- **Protected worktree.** Never `git clean/reset/stash/checkout --`; no `ruff check --fix`, no repo-wide ruff; lint only edited files.
- **Scope.** No live run, evidence acquisition, persistence, GitHub App use, dispatch, push, merge, activation. Every SC must be checkable by fixture test, code inspection or written record.
- **Guard hook** (memory): denies bare python, banned git verbs, `--basetemp`, `../ems`, concurrent pytest, and any `state.`/`roadmap.`/`phase.` helper. `pyproject.toml` already has `addopts = "--basetemp=.pytest-temp"`; do not pass the flag on a command line.
- **v6.4 dispatch rule** (`.planning/v6.4-DISPATCH-RULE.md`): the only creatable non-`.planning` paths are `schemas/ems_v2_*.schema.json`, `tests/test_ems_v2_*.py`, `tests/fixtures/ems_v2/`, `docs/ems_v2/` (and the Phase 61 module). The one existing-file edit is the R59-01 sorted shard-3 row. `scripts/` is never written. Every plan carries `## Permitted paths (v6.4 dispatch rule)`.

## Summary

Phase 60 is small in code and heavy in governance. The code is one closed JSON schema, one JSON record, and a test module (or two) that parses a committed ruling record. The risk is not technical difficulty. It is (a) existing tree-walking tests turning red on a new file, (b) a gate test that passes unruled and fails once ruled (memory: "rehearse gate tests over a ruled record"), and (c) the checkpoint being satisfied by anything but the developer. I read every tree-walking test family in the Phase 59 inventory again against the three new path kinds (`schemas/ems_v2_*`, a `docs/ems_v2/*.json` containing the literal tokens, a `.planning/phases/60-*/` ruling). **None fires.** Every sweep that bans `KNOWN_TRUE`/`KNOWN_FALSE` is scoped to demo2/demo3 paths; schema globs are prefix-scoped (`demo1a_`, `demo1b_`, `portfolio_`, `run_service_`, `aa4_one_run_authorization`); the DEMO-0 discovery tests walk `schemas/` but only match `$id`s containing `result`/`evidence`, a top-level `record_kind: AUTHORIZATION_OF_RECORD`, or top-level keys `result_states`+`evaluation_states` (so the new schema's `$id` and keys must avoid those). The demo2 fixture census (34 JSON) is why the record goes in `docs/ems_v2/`. Two new test files each need one sorted shard-3 row, and they sort between `tests/test_ems_v2_pin_copy.py` and `tests/test_ems_v2_verify_record.py` (or earlier), never at the end of the list, so no existing line changes.

Measured facts of the vendored copy match CONTEXT.md exactly: 80 controls, all with the same eight `classification_prerequisites`; 59 `NOT_YET_DECIDED` / 18 `NO_RULE_WILL_BE_PUBLISHED` / 3 `RULE_PUBLISHED`; the three rules are CTRL-030 and CTRL-039 (`production` KNOWN_FALSE) and CTRL-052 (`ai_enabled` KNOWN_FALSE). No fact has a value form other than the three states (each of `owner`, `tier`, `service_criticality`, `data_classification` appears 82 times in the raw file = 80 controls + `fields` + `fields_not_usable_in_rules`, so SC3's "other value form" finding does not arise; the D60-01 finding about the four *undefined* facts does). One further observation the planner should carry: the four `field_definitions` strings define only what `KNOWN_TRUE` asserts; v2 gives `KNOWN_FALSE` no definition for any fact. The generated question text must therefore quote the definition verbatim and describe `KNOWN_FALSE` only through the `resolution` table, never define it.

**Primary recommendation:** Build, in this order, (1) schema + pure parsing/rendering functions + in-memory tests, (2) a script-generated question sheet and finding record tied to the vendored copy by a byte-equality test, (3) a committed ruling-record skeleton with a tested verbatim renderer, (4) a code-review round before the freeze, (5) the orchestrator-run blocking checkpoint with the ruling committed alone, (6) the record written from the ruling by script, (7) the phase-end plan (dispatch check, runs A+B+C, compare, SC4). Design every record test as a pure function over text, so the same file passes unasked, partial and fully ruled, and rehearse all three in memory before asking.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Closed shape of the eight-fact record (three states, all required, no extras) | Schema file (`schemas/ems_v2_target_classification.schema.json`) | -- | Structural constraint; the enforcing check is a test that validates synthetic accept/reject cases with `Draft202012Validator` |
| Developer's values | Developer, through the orchestrator's `AskUserQuestion` (main session) | Ruling record under `.planning/phases/60-*/` | Only a human may rule; the record is a verbatim transcript, never agent-authored |
| Record <-> ruling equality | Test module (`tests/test_ems_v2_*.py`) parsing the committed ruling | -- | D60-08; pure functions over text so all states are rehearsable |
| RiskMVP record (data) | `docs/ems_v2/` JSON, written by script from the ruling | Phase 61 reader (consumer, later) | D60-06/07; outside the demo2 fixture census |
| Question and effect text | Pure generator over the vendored copy (in a `tests/test_ems_v2_*.py` module; helper modules under `tests/` are not a permitted path) | Committed question sheet, byte-compared to the generator output | D60-03; ties the text to the copy by a test |
| Applying `UNKNOWN` -> `APPLICABILITY_UNRESOLVED` | Phase 61 reader (out of scope here) | -- | EFACT-02 says this phase records the value only |

## Standard Stack

No package is installed in this phase.

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| `jsonschema` (already in `.venv`) | 4.26.0 `[VERIFIED: ./.venv/Scripts/python.exe, importlib]` | `Draft202012Validator` over the schema and synthetic accept/reject cases | Every existing schema test uses it: `tests/test_aa4_ctrl039_target_binding_schema.py:14,31,35`, `tests/test_run_service_request.py:37,359,379` |
| pytest (already in `.venv`) | 8.4.2 (from the committed `.pyc` names) `[ASSUMED]` | Test runner; `monkeypatch` only as a function parameter | Existing convention |
| Python (venv) | 3.12.10 `[VERIFIED: ./.venv/Scripts/python.exe]` | Interpreter | CLAUDE.md |
| ruff | 0.16.3 `[VERIFIED: ./.venv/Scripts/python.exe -m ruff --version]` | Lint only the edited files; line length 100, E501 selected (`pyproject.toml:29-33`) | Existing |

### Supporting
| Library | Purpose | When to Use |
|---------|---------|-------------|
| `hayes_verify.demo1a_git_reader` (`resolve_head_commit`, `read_blob_bytes`) and `hayes_verify.demo1a_profile_consumption_gate.blob_at_commit` | Optional disk-equals-HEAD-blob check, as `tests/test_ems_v2_verify_record.py:405-410` | Only for a committed record after the commit exists; see Pitfall 6 |
| `ast`, `json`, `re`, `hashlib`, `pathlib` (stdlib) | Parsing, canonical rendering | Everything else |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Hard-coded identity literals + AST cross-check | `import demo3_w1_builder` | Import pulls `demo3_field_measurement`, `demo3_schema_checks` and `hayes_verify.demo1a_applicability_resolution` into the new test's closure for two strings; see § Q2 |
| Skeleton ruling record filled in place by a tested renderer | Ruling file created only at the checkpoint | Skeleton gives a committed, testable "not performed" state (precedent `23-CHECKPOINT-PROFILE-REVIEW.md`); absence-only gives fewer states. Either works; recommendation below |

**Installation:** none. **Version verification:** `jsonschema` 4.26.0 read from the venv. No `npm`/`pip`/`cargo` step.

## Package Legitimacy Audit

No external package is installed or newly imported (`jsonschema`, `pytest`, `ruff` are already in the project's `pyproject.toml` / `.venv`). slopcheck was not run because there is nothing to check.

| Package | Registry | Age | Downloads | Source Repo | slopcheck | Disposition |
|---------|----------|-----|-----------|-------------|-----------|-------------|
| (none new) | -- | -- | -- | -- | n/a | n/a |

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

```
 vendored v2 copy (docs/ems_v2/ems_v2_applicability_authority_2_0_3.json, at pin 1544dc1)
        |                                   |
        | classification_vocabulary,        | controls[].not_applicable_rule
        | field_definitions, resolution     |  (CTRL-030, 039, 052)
        v                                   v
  question/effect generator (pure fn, in a tests/test_ems_v2_*.py module)
        |
        +--> question sheet (committed, byte-equal to generator output)   [test: sheet == generate(copy)]
        +--> finding record: the four undefined facts (quotes == copy)    [test: quotes are substrings of copy strings]
        |
        v
  ORCHESTRATOR, main session, 8 x AskUserQuestion (one fact per call, 3 options, no "(Recommended)")
        |   answer / "Other" text, verbatim
        v
  tested renderer record_answer() --> ruling record (.planning/phases/60-*/..., 8 fact sections, skeleton filled in place)
        |                                  \--> "Other" text -> ## Findings section, fact stays NOT YET RULED
        |  (committed ALONE)
        v
  parse_ruling(text) -> {fact: state | None}  ---> state_of(): UNASKED | PARTIAL | COMPLETE
        |                                                |
        |  COMPLETE only                                 |  UNASKED/PARTIAL: record must be absent
        v                                                v
  render_record(ruling) -> docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json (LF, canonical)
        |
        v
  Draft202012Validator(schemas/ems_v2_target_classification.schema.json)  [reject: omit any one fact, value outside 3 states, extra key]
        |
        v
  Phase 61 reader (later; takes the record as input)
```

### Recommended Project Structure
```
schemas/ems_v2_target_classification.schema.json                       # new (EFACT-01)
tests/test_ems_v2_target_classification.py                             # new: schema legs, record legs, parse/render, 3-state coupling
tests/test_ems_v2_target_questions.py                                  # new (optional split): generator, sheet, finding ties
tests/suite_shards.json                                                # R59-01/R59-03: one sorted line per new test file, shard-3
docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json         # new, written after the ruling (name: planner's; must contain riskmvp and 42aa362c)
docs/ems_v2/ems_v2_target_questions_riskmvp_42aa362c.md                # optional: committed question sheet (planner's name)
.planning/phases/60-.../60-RULINGS-PLAN.md                             # planning rulings, if any (dispatch check census knows this name)
.planning/phases/60-.../60-FINDING-UNDEFINED-FACTS.md                  # D60-01 finding record (planner's name)
.planning/phases/60-.../60-RULINGS-EXECUTE.md  (or 60-CHECKPOINT-EFACT.md)  # the ruling record (planner's name)
```
No `tests/fixtures/` file (the census pins 34 JSON). No `tests/ems_v2_*.py` helper (not a permitted path; the dispatch check D4.q9 would flag it). No `scripts/` file; a writer is a function in a test module invoked by `./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); import test_ems_v2_target_classification as t; t.write_record()"`, the same convention as `tests/demo3_w1_builder.py:11-12`.

### Pattern 1: Schema (convention measured from the tree)
**What:** `"$schema": "https://json-schema.org/draft/2020-12/schema"`; `"$id": "https://hayes-verify.local/schemas/<file name>"`; `title`; `description`; `type: object`; `additionalProperties: false`; explicit `required`; `schema_version` as `{ "const": "1.0.0" }` (22 of 28 `schema_version` occurrences in `schemas/` use exactly `{ "const": "1.0.0" }`). `[VERIFIED: grep over schemas/*.json]`
**Examples:** `schemas/aa4_ctrl039_target_binding.schema.json:1-8` (`$schema`, `$id`, `title`, `description`, `additionalProperties: false`, `required` incl. `schema_version`), `schemas/demo1b_live_target_contract.schema.json:1-4`, `schemas/run_service_request.schema.json` (`$comment`, `additionalProperties: false`, `pattern ^[0-9a-f]{40}$` for a commit). Tests: `tests/test_aa4_ctrl039_target_binding_schema.py:31` (`Draft202012Validator.check_schema`), `:35` (`.validate`), `tests/test_run_service_request.py:359,379`.
**Sketch (planner finalises):**
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://hayes-verify.local/schemas/ems_v2_target_classification.schema.json",
  "title": "EMS v2 target classification record (EFACT-01)",
  "type": "object",
  "additionalProperties": false,
  "required": ["schema_version", "target", "ruling_record", "facts"],
  "properties": {
    "schema_version": { "const": "1.0.0" },
    "target": { "type": "object", "additionalProperties": false,
      "required": ["repository", "commit"],
      "properties": { "repository": { "type": "string", "minLength": 1 },
                      "commit": { "type": "string", "pattern": "^[0-9a-f]{40}$" } } },
    "ruling_record": { "type": "string", "pattern": "^\\.planning/phases/60-[A-Za-z0-9_./-]+\\.md$" },
    "facts": { "type": "object", "additionalProperties": false,
      "required": ["production", "internet_exposed", "contains_customer_data", "ai_enabled",
                   "owner", "tier", "service_criticality", "data_classification"],
      "properties": { "production": { "enum": ["KNOWN_TRUE", "KNOWN_FALSE", "UNKNOWN"] } } }
  }
}
```
(each of the eight properties repeats the same `enum`; `{"$ref": "#/$defs/state"}` is fine). Follow the AA4 precedent (`aa4_ctrl039_target_binding.schema.json:6`, description): the schema constrains shape; the RiskMVP identity values are pinned by exactly one test, not const-pinned in the schema.
**Avoid in the schema/record (verified sweeps):** a `$id` containing `result` or `evidence` (DEMO-0 spec-item-11 discovery, `src/hayes_verify/demo0_component_discovery.py:326-331`, and `tests/test_demo1b_acceptance_packet.py:745-763` pattern); a top-level `record_kind` of `AUTHORIZATION_OF_RECORD` (`:380-387`) or one containing `ACCEPTANCE_RECORD`; any key named `acceptance_state` (`tests/test_demo1b_acceptance_gate_record.py:2702-2717`); top-level keys `result_states` and `evaluation_states` together (`:349-357`). Simply do not add a `record_kind` field.

### Pattern 2: Ruling-record test with pure functions and in-memory load-bearing legs
Follow `tests/test_ems_v2_verify_record.py`: a `RULES` dict of rule functions over a parsed record; `verify_record_problems(text)` runs every rule, no rule masks another; `_assert_load_bearing(monkeypatch, tag, old, new)` (`:417-428`) arms a mutant, disarms through `monkeypatch.context()` + `patch.setitem(RULES, tag, lambda parsed: [])`, restores; `test_the_rules_table_is_exactly_...` (`:413`); `monkeypatch` is only ever a function parameter (the consumption sweep refuses `with ... as monkeypatch`). Never an on-disk disarm.

### Pattern 3 (recommended): Three-state design
Every record test calls pure functions on text. A single `state_of(ruling_text) -> "UNASKED" | "PARTIAL" | "COMPLETE"` drives the coupling rule:

| Ruling state | RiskMVP record must be | Other assertions |
|---|---|---|
| UNASKED (skeleton, 0 of 8 answered) | absent | the skeleton parses; the 8 headings equal the vendored `fields` in order |
| PARTIAL (1-7 answered) | absent (D60-09: schema needs all eight; no agent defaults one) | each answered section is exactly one of the three states |
| COMPLETE (8 answered) | present, schema-valid, `facts` equal to the parse, and bytes equal to `render_record(ruling)` | |

### Anti-Patterns to Avoid
- **A test over the on-disk record only.** Passes unruled (the Phase 39 failure: 19 of 40 red once answered). Start every planted case from an in-memory unruled form, never from the on-disk file.
- **Letting any code path map free text to a state** (D60-05). The parser treats anything other than the exact three labels as "not an answer".
- **A skip.** `pytest.skip` on an absent file turns a missing record into a green run. Use asserts on `state_of`.
- **Importing `tests/` helpers that do not exist as permitted paths.** Put helper functions inside the `tests/test_ems_v2_*.py` modules.
- **Writing the record with `Path.write_text`.** Windows text mode can inject CRLF; use `write_bytes(text.encode("utf-8"))` with LF (all v6.4 files are `i/lf w/lf`, `.gitattributes` present, `core.autocrlf=false`: `git ls-files --eol` measured).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Schema validation | A hand-written key/enum checker standing in for the schema | `jsonschema.Draft202012Validator` over the committed schema file | Every schema test does; SC1 demands "the schema rejecting" |
| Question and effect text | Prose written from memory | A pure generator over `classification_vocabulary`, `field_definitions`, `fields_not_usable_in_rules_statement`, `resolution` and `controls[].not_applicable_rule` | D60-03: "not written from memory"; CONTEXT specifics |
| Verbatim ruling capture | An agent paraphrase of the developer's answer | A tested renderer `record_answer(...)`, text passed by file (memory: rehearse-gate-tests-over-a-ruled-record) | Verbatim is the whole point of EFACT-02 |
| Record file | Hand-typed JSON | `render_record(ruling_text)` (canonical `json.dumps(..., indent=2)` + `"\n"`, LF bytes) + a byte-equality test | D60-08 equality plus a stronger tie |
| Git blob / HEAD reads | `subprocess git` in tests | `hayes_verify.demo1a_git_reader` + `blob_at_commit` (as 59 tests) | Existing closure pins; the netblock plugin |

**Key insight:** every "equals the ruling" claim must be a function of the committed bytes, so a mutant of the ruling text, in memory, can be shown to turn the test red.

## Runtime State Inventory

Not a rename/refactor/migration phase. Omitted. (Nothing is renamed; no stored data, service config, OS registration, secret or build artifact carries a Phase 60 name.)

## Common Pitfalls

### Pitfall 1: An existing sweep turns red only once the file exists
**What goes wrong:** this repo has many tree walkers; a clean read does not prove a new file passes. Phase 59 found two by construction.
**Why:** protected worktree forbids adding the file in research, so "nothing fires" is a reading, not a run.
**How to avoid:** the first plan that creates a path kind runs the Run B sweep watchlist (below) plus `tests/test_demo0_component_discovery.py` (measured now: 13 passed in 8.4 s) before its commit, and rehearses the predicates in memory first (scratch script calling `discovery_token_problems`, `_is_acceptance_kind`, the credential regexes on the new schema/record text).
**Warning signs:** `test_demo0_*` or run B nodes changing outcome.

### Pitfall 2: Gate tests pass unruled, fail ruled (or the reverse)
Covered by Pattern 3 and § Three-state rehearsal. Memory: Phase 39 (19/40), Phase 39 rehearsal lesson.

### Pitfall 3: The commit gap between "ruling committed alone" and "record written"
D60-04 commits the ruling alone, then writes the record. Between those two commits the tree is COMPLETE-with-no-record, which a strict coupling test reports red. **Recommendation:** the ruling commit's verify is `git show --name-status` (one path) and does not run pytest, exactly as the 59 ruling commits did; the next plan writes the record and runs the tests. State this in the plan so an executor does not "fix" the red by writing a record early or loosening the rule. Do not make the rule tolerate COMPLETE-without-record: that would let a never-written record pass.

### Pitfall 4: The question as asked drifts from the generated text
`AskUserQuestion` may force wording changes (its length limits are not documented in this context `[ASSUMED]`). If the orchestrator edits the text, rule R9 (question as asked == generated) goes red after the ruling is given. **Recommendation:** put the three per-state effects into the **option descriptions** and keep the question to the fact name plus the verbatim definition (short); have the generator emit a sheet with the exact `question`, three `label`+`description` strings; measure the lengths in the plan; if a limit bites, change the generator and sheet before the checkpoint, never after.

### Pitfall 5: `KNOWN_FALSE` is not defined by v2
All four `field_definitions` strings begin "KNOWN_TRUE asserts ...". Do not generate or paraphrase a meaning for `KNOWN_FALSE` or `UNKNOWN` beyond the `resolution` table rows. The effect text may say what the control's *result* becomes (table), not what the state *means*. (The D60-03 wording in CONTEXT is the same: "as the vendored v2 resolution table gives it".)

### Pitfall 6: Disk-equals-HEAD tests inside the gap
`tests/test_ems_v2_verify_record.py:405-410` compares the disk file with the HEAD blob. For a record written then committed, a test run before the commit is red. Use it only in tests that run after the commit (the plan's final verify), or omit it for the record and keep it for the already-committed schema.

### Pitfall 7: Line-length, CRLF-stdout and shell-quoting traps in verify one-liners
(a) `tests/*.py` lines must be <= 100 code points (`tests/test_lint_line_length_regression.py:555,953`); run that test after ruff (memory). (b) Python on Windows prints CRLF to stdout; compare with `tr -d '\r'` (R59E-03). (c) Never inline typed answer text in a shell command; pass it by file. (d) Git Bash `/c/...` paths fail inside Python scripts; use relative or Windows paths. (e) `git show` with `text=True` decodes cp1252 (memory); compare bytes.

### Pitfall 8: The `.gitignore` pin
Any edit to `.gitignore` fails the DEMO-1A reconciliation pin, visible only in the full suite (memory). Not needed: `git check-ignore -v` on the five planned new paths printed nothing (rc=1, not ignored) `[VERIFIED: git check-ignore]`. Forbid `.gitignore` in every dispatch.

### Pitfall 9: A second pytest at once
Memory: two pytest runs in one tree delete each other's `tmp_path` (fixed basetemp). Check `ps -W | grep -i venv | grep -ic "pytho[n]"` is 0 before any run; background anything over a minute via `run_in_background`; never judge pass/fail from a piped exit code (use `PYTEST_EXIT=$?` in an unpiped run, as 59-06 did).

## Answers to the eight questions

### Q1. Does any sweep, census or walker cover the new paths and turn an existing test red?

Method: re-read the Phase 59 inventory (`59-RESEARCH.md:346-365`, S1-S12) and re-grepped `tests/` for `schemas`, `glob(`, `rglob(`, `os.walk`, `iterdir`, `docs`, `.planning`, `phases`. Result: **none fires for these path kinds**, with the one caveat that the shard test fires by construction for any new `tests/test_*.py` (handled by the R59-01 row).

| # | Candidate (file:line) | Surface | Fires for Phase 60 new files? |
|---|---|---|---|
| 1 | `tests/demo3_w1_builder.py:86-92` `LIVE_PATH_GLOBS` and `:94-101` `HAYES_EMS_VALUE_PATTERNS` (`\bKNOWN_TRUE\b`, `\bKNOWN_FALSE\b`, non-null `not_applicable_rule`/`authority`, `HAYES_HYPOTHETICAL_`); used at `:309-321`, `tests/demo3_fixture_run_hygiene.py:21`, `tests/test_demo3_fixture_run_file_hygiene.py:161`, `tests/test_demo3_layer_hygiene.py` | `src/hayes_verify/demo2_*.py`, `demo3_*.py`, `docs/demo3/*`, `tests/fixtures/demo2/**`, `demo3/**` | **No.** `docs/ems_v2/`, `schemas/ems_v2_*`, `tests/test_ems_v2_*.py` are outside. Only other users of the tokens: `tests/test_demo1a_phase28_governance.py:240` and `tests/test_demo1a_profile_approval_gate.py:986` (constants, not sweeps) `[VERIFIED: grep]` |
| 2 | `tests/test_suite_shard_partition.py:118-` `partition_problems` (every `tests/test_*.py` on disk listed, sorted, no repeats) | all `tests/**/test_*.py` | **Yes, by construction**, cured by the R59-01 row in the same commit as each new test file (Q6) |
| 3 | `tests/test_demo2_fixture_sweep.py:190` census 34 JSON / 2 EMS-class | `tests/fixtures/**` | No, if nothing is put under `tests/fixtures/` (the reason for D60-06). Use in-memory dicts for synthetic cases |
| 4 | `tests/test_demo0_component_discovery.py:84-110` and `src/hayes_verify/demo0_component_discovery.py:326-331,349-361,380-387` | walks `schemas/`, `contracts/`, `generated/` | **No, provided** the new schema `$id` has no `result`/`evidence`, no top-level key pair `result_states`+`evaluation_states`, no top-level `record_kind: AUTHORIZATION_OF_RECORD`. The only count-like test is `len(discovered_paths) >= 2` for `*.schema.json` (`:109`). Measured today: 13 passed, 8.4 s. `docs/` is not walked |
| 5 | `tests/test_demo1b_acceptance_gate_record.py:2747-2770, 2900` (every `*.json` at HEAD + `docs/**/*.json` on disk) | all JSON at HEAD; `docs/**` | **No, provided** the record has no `record_kind` containing `ACCEPTANCE_RECORD` and no top-level `acceptance_state`. The schema file is also a HEAD JSON blob: same two avoidances |
| 6 | `tests/test_demo1b_acceptance_packet.py:745-763` `discovery_token_problems` | `docs/demo1b/*` and `schemas/demo1b_*` only | No |
| 7 | `tests/test_demo1a_adoption_manifest.py:536-547` `ADOPTION_COLLISION_SCAN_GLOBS` includes `schemas/*.json`, `tests/test_*.py` | looks for a `# demo1a-adoption:` header in the first 5 lines (`src/hayes_verify/demo1a_adoption_manifest.py:99-110,215-225`) | No; never start a new file with that comment prefix |
| 8 | `tests/test_aa4_suite_credential_sweep.py` | tracked + untracked, whole repo, UTF-8 decode, GitHub token (`ghp_`.. + 36 chars) and PEM patterns | No, if the ruling's verbatim free text is UTF-8 and holds no token-shaped string; the record's text is under the developer's control, so the plan's last verify runs this test |
| 9 | `tests/test_lint_line_length_regression.py:555,953` | `tests/*.py` and `src/*.py` | Constrains the new tests: <= 100 code points per line, no tab/wide char/form feed. Not JSON or `.md` |
| 10 | `tests/test_demo1b_consumption_record.py:1197` (rules `:476,:705,:951`) | every `tests/**/*.py` | Constrains new tests: no star import, `monkeypatch` only as a parameter, no string containing `CONSUMPTION.json`, `AUDIT.md`, `demo1b-riskmvp-`, `DEMO1B-CONSUMPTION`, `hayes_verify.demo1b_run`. The planned record name contains `riskmvp_42aa362c` (underscore), not `demo1b-riskmvp-` |
| 11 | `tests/test_aa4_suite_lint.py:233-236,443` | whole repo walk | No new `conftest.py`, `tests/__init__.py`, `ruff.toml`/`.ruff.toml` |
| 12 | `tests/test_d8_closure_records.py:781,1076` `rglob("*one_run*")`, `aa4_one_run_authorization*` | whole repo / `schemas/` | Never put `one_run` or `aa4_` in a file name or test name that becomes a file name |
| 13 | Prefix-scoped schema globs: `tests/test_demo1b_contracts.py:258` (`demo1b_*`), `tests/test_demo1a_target_contract_schema.py:401` (`demo1a_*`), `tests/test_portfolio_*` (`portfolio_*`), `tests/v6_closing_packet.py:1585` (`run_service_*`), `tests/test_demo1a_certification.py:251` (`demo1a_*`) | | No (`ems_v2_` prefix) |
| 14 | `tests/test_demo1a_certification_replay.py:410` (`shutil.copytree(REPO_ROOT / "schemas", ...)`), `tests/test_d8_closure_records.py:1151` | copy of `schemas/` into tmp | No (copies, no census) |
| 15 | Phase-directory walkers: `tests/test_demo0_control_support_matrix.py:1948` (`16-*-PLAN.md`), `tests/test_demo0_execution_path_reconciliation.py:1216` (`17-*-PLAN.md`), `tests/test_aa4_suite_checkpoint_record.py:67` (fixed AA4 `PHASE_DIR`), `tests/test_v6_closing_packet.py:1982`, `tests/v62_closing_gate.py:439` (`52-*`) | fixed phases | No (no walker over `.planning/phases/*`) |
| 16 | `tests/test_demo2_layer_confinement.py:150-185` discovery tokens | `demo2_*`/`test_demo2_*` and `docs/demo3/ACQUISITION_OUTPUT.schema.json` | No |
| 17 | `tests/test_demo3_debt_closure_allowlist.py` (seven named builders), `tests/test_demo3_w1_request.py:246-254` (reads `tests/demo3_w1_builder.py` for network imports) | named files | No (Q2) |
| 18 | `tests/test_run_service_crash_matrix.py` and the four module-name lists (memory: R45-04) | `src/hayes_verify/run_service_*` | **Not relevant**: Phase 60 adds no `src/` file |

`docs/` has no census or whole-directory walker apart from #5 (JSON content only) `[VERIFIED: grep for "docs" with glob/walk/iterdir]`. `.planning/` has none (#15). Confidence: HIGH that the inventory covers the grep surface, MEDIUM overall (Pitfall 1).

**Run B (the sweep watchlist) is the backstop.** It already contains the right files: `test_suite_shard_partition`, `test_demo2_fixture_sweep`, `test_aa4_suite_credential_sweep`, `test_lint_line_length_regression`, `test_demo1b_consumption_record`, `test_demo1b_acceptance_gate_record`, `test_aa4_suite_lint`, the shard completeness/signed/six tests, `test_v61_closing_packet`, `test_demo3_debt_suite_measurement`. Add `tests/test_demo0_component_discovery.py` to the per-plan fast check (it is not in A or B; the run-set pin forbids changing A and B, so keep it as an extra uncompared run, label D, see Q7).

### Q2. Compare against `tests/demo3_w1_builder.py:65-67` by import, or hard-code?

Measured: `TARGET_REPOSITORY = "https://github.com/oscarmackjr-twg/RiskMVP"` (`:65`), `TARGET_COMMIT = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"` (`:66`). The module's imports (`:17-26`) are `hashlib, json, re, pathlib, typing`, `demo3_field_measurement as m`, `demo3_schema_checks as checks` and `from hayes_verify.demo1a_applicability_resolution import (...)`. Eight files import it today (`demo3_fixture_run_hygiene.py`, five tests, itself). No test pins "which modules import `demo3_w1_builder`": `test_demo3_debt_closure_allowlist.py` pins the closures of seven *other* builders (`:46-54`), and `test_demo3_w1_request.py:246-254` reads this builder's own source for network imports only. A new importer would therefore **not** turn an existing test red. It would, however, make the new test depend on the demo3 live path, and make the Phase 61 reader's test neighbourhood heavier for two strings, which cuts against D60's "do not import from or edit that module if this would widen a pinned closure".

**Recommendation: hard-code the two literals in the new test and add a cross-check test that reads `tests/demo3_w1_builder.py` with `ast` (no import) and asserts the two module-level `Final[str]` assignments (`TARGET_REPOSITORY`, `TARGET_COMMIT`) equal the hard-coded literals.** Reasons: (1) zero import-closure change, nothing for any allowlist to widen; (2) the cross-check still fails if either side drifts; (3) `ast.parse` + `ast.literal_eval` of the assigned constant is deterministic and offline; (4) the record's own identity values are then pinned in exactly one place (the AA4 `D2-04` precedent). Give the cross-check an in-memory load-bearing leg (feed it a source string with a changed literal; expect a problem).

### Q3. `schemas/` conventions and the validator

See Pattern 1. `$schema` = `https://json-schema.org/draft/2020-12/schema`; `$id` = `https://hayes-verify.local/schemas/<file>`; `title` present (`aa4_ctrl039_target_binding`, `demo1a_target_contract`, `demo1b_live_target_contract`; `run_service_request` has `description` + `$comment`, no `title`); version field is `schema_version`, `{ "const": "1.0.0" }` in 22 places, `"1.1.0"` in one; validator `jsonschema.Draft202012Validator` 4.26.0 with `.check_schema(schema)` then `.validate(instance)` (`tests/test_aa4_ctrl039_target_binding_schema.py:14,31,35,53,103`; `tests/test_run_service_request.py:37,359,379`; `tests/test_demo1a_target_contract_schema.py:40`); JSON on disk is LF (`git ls-files --eol`), key order free. A `title` is cheap and conventional: include it.

### Q4. The vendored copy: extraction, confirmation, and the generator

Measured by script (`scratchpad/p60-research/extract.py`, `./.venv/Scripts/python.exe -I`), file `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json` (112,371 bytes; version `2.0.3`; `document_id` `EMS-AA3-ARCHIVE-APPLICABILITY-AUTHORITY-2.0.3`; status `CONTROLLED`):

- `classification_vocabulary`: `fields` = [production, internet_exposed, contains_customer_data, ai_enabled, owner, tier, service_criticality, data_classification]; `states` = [KNOWN_TRUE, KNOWN_FALSE, UNKNOWN]; `unknown_is_not_false: true`; `unknown_is_not_not_applicable: true`.
- `not_applicable_semantics.field_definitions` (four only):
  - `ai_enabled`: "KNOWN_TRUE asserts that the target includes or uses AI capabilities, so AI-specific controls apply to it."
  - `contains_customer_data`: "KNOWN_TRUE asserts that the target holds or processes customer data."
  - `internet_exposed`: "KNOWN_TRUE asserts that the target, or a service it provides, is reachable from the public internet."
  - `production`: "KNOWN_TRUE asserts that the target is used as, or supports, a production system, so production-data, recovery and release controls are in play."
- `fields_not_usable_in_rules` = [owner, tier, service_criticality, data_classification]; `fields_not_usable_in_rules_statement` = "owner, tier, service_criticality and data_classification are declared classification fields that are not usable in rules in this version." (equals the D60-01 quote exactly); `rule_condition_fields` = [production, internet_exposed, contains_customer_data, ai_enabled]; `condition_states` = [KNOWN_TRUE, KNOWN_FALSE].
- `resolution` (five rows): ALWAYS+NOT_YET_DECIDED -> APPLICABILITY_UNRESOLVED; ALWAYS+NO_RULE_WILL_BE_PUBLISHED -> APPLICABLE; ALL_NAMED_FIELDS_KNOWN_AND_ALL_CONDITIONS_MET+RULE_PUBLISHED -> NOT_APPLICABLE; ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET+RULE_PUBLISHED -> APPLICABLE; ANY_NAMED_FIELD_UNKNOWN+RULE_PUBLISHED -> APPLICABILITY_UNRESOLVED.
- Controls: 80 (`control_id` set size 80); all with identical `classification_prerequisites` (1 distinct set); `not_applicable_decision_state`: NOT_YET_DECIDED 59, NO_RULE_WILL_BE_PUBLISHED 18, RULE_PUBLISHED 3 (**confirms CONTEXT**); `classification_unknown_treatment` is `APPLICABILITY_UNRESOLVED` on all.
- The three `not_applicable_rule`s (key `control_name` for the title): EMS-CTRL-030 "Disaster Recovery Testing" (authority AA4-GOV-014) and EMS-CTRL-039 "Release Approval Workflow" (AA4-GOV-016): `{"combination": "ALL_CONDITIONS_MUST_MATCH", "conditions": [{"field": "production", "state": "KNOWN_FALSE"}]}`; EMS-CTRL-052 "AI Attribution" (AA4-GOV-018): the same shape with `{"field": "ai_enabled", "state": "KNOWN_FALSE"}` (**confirms CTRL-030/039 production KNOWN_FALSE, CTRL-052 ai_enabled KNOWN_FALSE**). `default_applicability_result` is `APPLICABILITY_UNRESOLVED` on each.
- Other value forms (SC3): none. Each of the four undefined field names occurs 82 times in the raw file (80 controls + `fields` + `fields_not_usable_in_rules`); `"KNOWN_TRUE"/"KNOWN_FALSE"/"UNKNOWN"` appear as quoted strings 8 times in total (3 in `states`, 2 in `condition_states`, 3 as the rule condition states). So there is no non-three-state value form and SC3's "other value form" finding does not arise; the D60-01 *undefined meaning* finding does.

**Generator recommendation (D60-03, a task).** A pure function `question_for(doc, fact)` and `effects_for(doc, fact)` (inside a `tests/test_ems_v2_*.py` module) reads only the copy:
1. head text = `field_definitions[fact]` verbatim if present; else the fixed sentence "v2 defines no meaning for this field." plus `fields_not_usable_in_rules_statement` verbatim (assert `fact in fields_not_usable_in_rules`, so a copy that gained a definition fails the generator, not silently differs);
2. rules naming the fact = controls with `not_applicable_decision_state == "RULE_PUBLISHED"` whose `not_applicable_rule.conditions[].field == fact` (assert the state is one of the copy's `condition_states`);
3. per state: `UNKNOWN` -> the `resolution` row `ANY_NAMED_FIELD_UNKNOWN`/`RULE_PUBLISHED`; a state equal to the condition's `state` -> the `ALL_..._CONDITIONS_MET` row's result; the other known state -> the `NOT_ALL_CONDITIONS_MET` row's result (look rows up by `condition` and `decision_state`, `assert len == 1`); no rule names the fact -> "No published rule names this fact, so no control's result changes."

Draft output measured with `scratchpad/p60-research/gen_questions.py` (a draft for the planner, not final wording): `production`: KNOWN_TRUE -> CTRL-030 Disaster Recovery Testing: APPLICABLE; CTRL-039 Release Approval Workflow: APPLICABLE; KNOWN_FALSE -> both NOT_APPLICABLE; UNKNOWN -> both APPLICABILITY_UNRESOLVED. `ai_enabled`: the same for EMS-CTRL-052 AI Attribution. `internet_exposed`, `contains_customer_data` (defined, named by no rule) and the four undefined facts: "No published rule names this fact, so no control's result changes." Note this is what D60-03 asks; it is true for the three rule-based controls and for the other 77 as well (59 NOT_YET_DECIDED stay unresolved whatever the fact; 18 NO_RULE_WILL_BE_PUBLISHED stay APPLICABLE).

**Tie by test (all in memory + one on-disk):** `test_every_generated_quote_is_a_substring_of_the_copy` (definition strings and the statement equal the JSON strings); `test_the_generated_effect_text_follows_the_resolution_table` with `_is_load_bearing` mutants (change a `resolution` result, drop a rule, add a `field_definitions` entry for an undefined fact: each must change or refuse the output); `test_the_question_sheet_is_the_generator_output` (committed sheet bytes == generator bytes; the sheet is the text the orchestrator pastes into `AskUserQuestion`, by file); `test_the_finding_record_quotes_equal_the_copy` (D60-01 quotes). The generator reads the copy by path and asserts its git blob id against the sidecar `docs/ems_v2/...json.git-blob` is already done by `tests/test_ems_v2_pin_copy.py`; do not duplicate it.

### Q5. Ruling-record format and the parser

Exact precedent skeleton from `59-RULINGS-EXECUTE.md` (R59E-01, lines 17-35): a `## <ID> -- <title>` heading; `**Question as asked:** <text>`; `**Options offered, in order:**` then one bullet per option `` - `Label` -- "description" ``; `**Option selected (verbatim):** "Label"`; `**Free-text notes (verbatim):** none` (or the text). The provenance paragraph states the question was asked through the orchestrator's own `AskUserQuestion` in the main session, alone, `multiSelect` false, no subagent between. Option text is quoted with straight double quotes. The Phase 23 skeleton (`23-CHECKPOINT-PROFILE-REVIEW.md:1-60`) supplies the "not performed" convention: unruled fields read `NOT YET ASKED` / `NOT YET RULED`; "an agent may prepare a recommendation; it may not rule"; "A free-text answer is recorded as the option `Other`, with the text in the notes."

**Recommended Phase 60 skeleton** (names are the planner's; the shape is what the parser needs):
```markdown
# Phase 60 -- EFACT-02 ruling record (eight classification facts, RiskMVP at 42aa362c...)

## What this record is
(prose; written by the orchestrator; it rules on nothing until a section below is filled; never auto-approved;
partial ruling closes only the facts it names)

## F60-01 -- production
**Fact:** `production`
**Question as asked:** NOT YET ASKED
**Options offered, in order:**
- NOT YET ASKED
**Option selected (verbatim):** NOT YET RULED
**Free-text notes (verbatim):** NOT YET RULED
(... F60-02 internet_exposed, F60-03 contains_customer_data, F60-04 ai_enabled, F60-05 owner,
 F60-06 tier, F60-07 service_criticality, F60-08 data_classification: exactly these 8, this order ...)

## Findings
(none)
```
Filled section (verbatim from the tool): `**Option selected (verbatim):** "KNOWN_FALSE"`; options bullets `` - `KNOWN_TRUE` -- "<effect>" ``, `` - `KNOWN_FALSE` -- "<effect>" ``, `` - `UNKNOWN` -- "<effect>" ``. An "Other" answer: the fact's section stays `NOT YET RULED`, and a bullet is appended under `## Findings`: `` - F60-0N `fact`: Other, verbatim: "<text>" ``. When the developer later selects a state, the same section gets the selection (a re-ask never creates a second section). Reasoning for a single `Option selected` line per section plus a separate Findings list: it keeps "exactly 8 sections, exactly one selected line each" true in every state, and it records the "Other" text verbatim without any agent mapping it.

**Parser rules** (each a row in a `RULES` table, each with `test_<rule>_is_load_bearing`):

| Rule | Asserts | Mutant (in memory) |
|---|---|---|
| R1 headings | exactly 8 `## F60-NN -- <fact>` sections, fact names equal the vendored `classification_vocabulary.fields` in order, no duplicate, none missing | delete one section; duplicate one; rename one |
| R2 one selected line | each section has exactly one `**Option selected (verbatim):**` line | duplicate the line in one section |
| R3 selected value shape | the value is `NOT YET RULED`, or `"KNOWN_TRUE"`/`"KNOWN_FALSE"`/`"UNKNOWN"` (exact, with quotes), or `"Other"` which counts as unanswered; anything else is a problem and never mapped | `"known_true"`, `"True"`, `"KNOWN_TRUE (Recommended)"`, `"unknown "` |
| R4 no "(Recommended)" | the options block of a filled section has exactly the three labels in the order KNOWN_TRUE, KNOWN_FALSE, UNKNOWN, none containing "Recommended" (D60-03) | add "(Recommended)" to one label; swap two options |
| R5 Other is a finding | a section whose selection is `"Other"` or NOT YET RULED has a state of None; the Findings list carries the verbatim text; the record file must not exist for any state but COMPLETE | `"Other"` section treated as answered |
| R6 question as asked | for a filled section, the question text and the option descriptions equal the generator output for that fact from the copy (ties to Q4) | edit one word in an effect |
| R7 state_of | `UNASKED`/`PARTIAL`/`COMPLETE` computed only from R3 results | |
| R8 record coupling | COMPLETE: record exists, schema-valid, `facts` equal the parse for all eight; PARTIAL/UNASKED: record file absent | change one record value; write a record for a PARTIAL ruling |
| R9 byte equality | `record bytes == render_record(ruling)` (canonical LF JSON), `ruling_record` field equals the ruling path, identity literals equal the pinned ones | reorder keys; CRLF |
| R10 verbatim integrity | no `AskUserQuestion` provenance line claims a subagent; the provenance sentence required by CLAUDE.md is present in every filled section | remove it |

R10 is a presence check only; no test can prove the answer came from the developer, which is why the checkpoint is a human gate and the ruling commit is a separate commit the developer's own ruling precedes. Document that limit honestly (CLAUDE.md: a named check, or `accept`).

**Rehearsal (memory: rehearse-gate-tests-over-a-ruled-record).** Before the checkpoint, the test file must pass over in-memory forms built by the **same renderer** that will write the real answers (`record_answer(text, fact, question, options, selected, notes)`): the skeleton (UNASKED); each single fact answered (8 cases); all eight answered with every combination class (all KNOWN_TRUE, all UNKNOWN, mixed); an `Other` followed by a state; an `Other` only; a duplicate section; a missing section; an answered section with an edited question. For each, assert `state_of`, the R8 coupling outcome with and without a record, and that `render_record` refuses non-COMPLETE input. The real-tree test is then a thin wrapper `problems(read(RULING), read_or_none(RECORD)) == []`. Write the rehearsal results into the plan's verify as a count (e.g. "N rehearsal cases, 0 failed") so an unruled-only pass cannot satisfy it. `record_answer` must refuse to overwrite an already-answered fact (a re-ask of an answered fact is the developer's call, recorded as a new finding line, not a silent replace).

### Q6. `tests/suite_shards.json` shard 3

`tests/suite_shards.json`: `manifest_version`, `measured`, `unsharded_collected`, `shards` (six: files counts 1/47/53/49/50/94; shard-3 `collected` 1151, `seconds` 3074.73). Shard-3's `files` list has 53 entries. Rows around the insertion point (file lines 108-112): `tests/test_demo3_seam_isolation.py`, `tests/test_ems_v2_pin_copy.py` (:110), `tests/test_ems_v2_verify_record.py` (:111), `tests/test_evaluation.py`. The rule (`tests/test_suite_shard_partition.py:118-` `partition_problems`): each shard's `files == sorted(files)`, no repeats, no file in two shards, every listed path on disk and every `tests/test_*.py` on disk listed. Plain Python string sort. So `tests/test_ems_v2_target_classification.py` and `tests/test_ems_v2_target_questions.py` both sort between `..._pin_copy.py` and `..._verify_record.py` (`t` is after `p`, before `v`), and any name starting `test_ems_v2_` sorts before `tests/test_evaluation.py` (`m` < `v`). Therefore the new line is never the last line of the list, so it adds one line and no existing line gains a comma, satisfying R59-03 literally (the end-of-list exception in the R59-03 correction does not apply). Same commit as the test file; no other byte of the manifest changes (`seconds`, `collected`, shard order kept). Dispatch check legs D7.* prove that mechanically (`59-DISPATCH-CHECK.py.txt`; real tree prints `D7` clean today). Headroom: shard-3 `collected` 1151 against the floor 839 the 59 plans measured (`59-RULINGS-PLAN.md` R59-03 question text). Do not edit `collected`/`seconds`.

### Q7. Phase-end machinery (commands, runtimes, both runs required)

All commands use `./.venv/Scripts/python.exe`; first confirm `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0.

1. **Dispatch check** (fast, measured today: `PLANS 8`, `PROBLEMS 0`, 3.0 s; self-test `SELF-TEST 99/99`, 9.2 s):
   - `./.venv/Scripts/python.exe -B .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt` (working tree, before the plans are committed; it reads `.planning/phases/(59|60|61)-*/NN-NN-PLAN.md`)
   - `... --end HEAD` for the committed state; must end `PROBLEMS 0`. Every Phase 60 plan must: contain the exact heading `## Permitted paths (v6.4 dispatch rule)` with exactly six path lines (`- src/: ...`, `- schemas/: ...`, `- tests/: ...`, `- docs/: ...`, `- scripts/: ...`, `- .planning/ (only these): ...`) of backticked, normalised, new-at-base paths matching the Q9 globs; list in the section exactly the set in frontmatter `files_modified` (`D4.fm`); cite `.planning/v6.4-DISPATCH-RULE.md` (`D4.cite`). Every non-`.planning` path created since the base must be listed by some plan (`D9.listed`); the only existing file that may change is `tests/suite_shards.json`, by added `tests/test_ems_v2_*.py` rows (D7). Model the sections on `59-05-PLAN.md:80-87`.
2. **SC4 new-files-only** (instant):
   - `git diff --name-status --diff-filter=MDRT 2237ab9d23c4115551ed270b0f9a3774a4490020 HEAD -- src schemas tests scripts docs .gitignore` must print exactly `M	tests/suite_shards.json` (measured today).
   - `git diff --name-only --diff-filter=A 2237ab9d23c4115551ed270b0f9a3774a4490020 HEAD -- src schemas tests scripts docs` must list only the Phase 59 five plus the Phase 60 paths.
3. **EREG-01 runs** (background, one at a time, unpiped, each run's exit code kept; the run set is pinned to A and B and an A-only compare prints `FORMAT.absent`):
   - Run A (10 files), command pinned in `59-EREG-BASELINE-RUN.txt:4`: `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_pins.py tests/test_demo1a_applicability_resolution.py tests/test_run_service_applicability_pin.py tests/test_demo3_w1_reach.py tests/test_demo1a_w1_diagnosis.py tests/test_run_service_crash_matrix.py tests/test_demo1a_target_allowlist_pins.py tests/test_demo3_debt_pins.py tests/test_demo1a_certification.py tests/test_v62_closing_packet.py` -> 1089 passed; **613 s baseline, 635 s phase-end** (about 10-11 min).
   - Run B (sweep watchlist, an agent choice, not a ruling), command at `:1103`: `... tests/test_suite_shard_partition.py tests/test_demo2_fixture_sweep.py tests/test_aa4_suite_credential_sweep.py tests/test_lint_line_length_regression.py tests/test_demo1b_consumption_record.py tests/test_demo1b_acceptance_gate_record.py tests/test_aa4_suite_lint.py tests/test_suite_shard_completeness.py tests/test_suite_shard_signed_list.py tests/test_suite_shard_six_measurement.py tests/test_suite_shard_six_tools.py tests/test_v61_closing_packet.py tests/test_demo3_debt_suite_measurement.py` -> 348 passed; **335 s baseline, 280 s phase-end** (about 5-6 min).
   - Run C (uncompared, the new tests): `... tests/test_ems_v2_verify_record.py tests/test_ems_v2_pin_copy.py` plus the Phase 60 files; 33 passed in 6.8 s in Phase 59. Add Run D (`tests/test_demo0_component_discovery.py`) only if the planner wants it recorded; `--uncompared C,D` is supported (`59-EREG-COMPARE.py.txt:21-27`).
   - Transcript: written by code from pytest's own output with start/end times, `pytest_exit`, worktree diff names + sha256 (must equal `d84eeab9...` before and after), and the Kernel-Power 506/507 read for the window (PowerShell `Get-WinEvent ... Id=506,507`, plan `59-02-PLAN.md:125-126`; Modern Standby stalls, memory). Writer: Phase 59's transcript writer lived in `$SCRATCH` (`59-06-PLAN.md:166` "the 59-02 transcript writer's exact ..."); the planner reuses its specification and re-creates the script with the Write tool.
   - Compare: `./.venv/Scripts/python.exe -B .planning/phases/59-.../59-EREG-COMPARE.py.txt --baseline .planning/phases/59-.../59-EREG-BASELINE-RUN.txt --phase-end <60 phase-end record> [--runs A,B --uncompared C]`. Expected `UNCOMPARED C PASSED=<n>`, `RUNS A B`, `CHANGES 0` (output is CRLF on Windows: compare after `tr -d '\r'`). The baseline sha256 is pinned in the script (`PHASE59_PIN`); do not re-baseline in Phase 60, and do not edit the compare script. The baseline's `run_commit` is `4bb17d4313...`, so Phase 60's comparison is against the same Phase 59 baseline.
   - Both A and B are required. Any outcome change goes to the developer per test (Q11); never repaired silently.
4. **Total phase-end wall time:** about 16-17 min of pytest, plus the plan overhead.

### Q8. Anything else that would trip a plan

- **Pinned closures / crash matrix:** no `src/` file, so `tests/test_run_service_pins.py`, the byte pins on `src/hayes_verify/{aa4_,demo1a_,demo1b_,demo2_,demo3_}*.py`, and the `run_service_*` crash-matrix name lists are untouched (R45-04 not relevant). A new test importing `hayes_verify.demo1a_git_reader`/`demo1a_profile_consumption_gate` adds no allowlist entry (78 test files already do; Phase 59 did the same).
- **Line endings:** new files LF only. `git ls-files --eol` shows every Phase 59 file `i/lf w/lf` (CRLF absent), `.gitattributes` exists, `core.autocrlf=false`. Write with the Write tool or `write_bytes`; never `Path.write_text` on Windows. Memory: the Edit tool can normalise mixed-ending files; the Phase 60 files are new, so only edits of existing planning files (ROADMAP, STATE) are at risk and must be verified by raw bytes.
- **`.gitignore`:** untouched; the planned paths are not ignored (Pitfall 8).
- **Guard hook:** `-c` one-liners for the writer are used by `tests/demo3_w1_builder.py:11-12`; the guard bans only the listed verbs and flags. Do not pass `--basetemp`.
- **Executor traps** (memory): executors reach for forbidden git undo (name the hand-revert path in dispatch prompts); executors substitute ImportError for RED (make per-rule disarm/restore a hard acceptance condition: arm -> red, disarm -> green, restore -> red); executor scratch files escape a tracked-only baseline (compare the full porcelain count after every executor); executor watchdog kills a foreground pytest silent >600 s (background anything over a minute); `gsd-sdk commit` with empty `--files` stages all of `.planning/` (always pass explicit paths); `state.*`/`roadmap.*`/`phase.*` helpers are denied or unreliable (update tracking by hand, check raw bytes).
- **Classifier denies on-disk disarm legs:** use in-memory `test_<rule>_is_load_bearing` (CONTEXT D60-08 already says so).
- **Review rounds before the freeze:** memory says governance-test hardening takes review rounds (Phase 27 took 4; Phase 39 took 3). Plan a code-review gate between the test plan and the checkpoint, to a new file with a distinct finding-ID prefix (e.g. `60-REVIEW.md`, prefix `WR60-`), so a re-review never overwrites cited findings. The Tier-3 diff fallback over-collects; pass `--files`.
- **Pre-register ground truth before dispatch** (memory): put the measured figures of this document (80; 59/18/3; three rules; 82 occurrences; shard-3 53 rows and 1151; runs A 1089 passed, B 348 passed) in the plans as pre-registered values so an executor's derived figure is not circular.

## Code Examples

### Schema validation legs (SC1)
```python
# Source: tests/test_aa4_ctrl039_target_binding_schema.py:14-35 pattern (Draft202012Validator)
from jsonschema import Draft202012Validator

FACTS = ("production", "internet_exposed", "contains_customer_data", "ai_enabled",
         "owner", "tier", "service_criticality", "data_classification")
STATES = ("KNOWN_TRUE", "KNOWN_FALSE", "UNKNOWN")

def _valid(**over):
    rec = {"schema_version": "1.0.0",
           "target": {"repository": REPOSITORY, "commit": COMMIT},
           "ruling_record": RULING_PATH,
           "facts": {f: "UNKNOWN" for f in FACTS}}
    rec.update(over)
    return rec

def test_the_schema_is_a_valid_draft_2020_12_schema():
    Draft202012Validator.check_schema(SCHEMA)

def test_the_schema_rejects_a_record_omitting_any_one_fact():
    v = Draft202012Validator(SCHEMA)
    for fact in FACTS:
        rec = _valid()
        del rec["facts"][fact]
        assert list(v.iter_errors(rec)), fact          # the negative control per fact

def test_the_schema_rejects_a_value_outside_the_three_states():
    v = Draft202012Validator(SCHEMA)
    for fact in FACTS:
        for bad in ("known_true", "True", "", None, 1, "Other", "UNKNOWN "):
            rec = _valid(); rec["facts"][fact] = bad
            assert list(v.iter_errors(rec)), (fact, bad)

def test_the_schema_rejects_an_extra_key_at_the_root_and_on_facts():
    ...
```
Each accept/reject assertion is itself the load-bearing leg for the schema constraint: also add `test_the_schema_constraints_are_load_bearing`, which mutates a deep copy of the schema (drop one name from `required`, widen `enum` with `"Other"`, set `additionalProperties` true) and asserts the previously rejected record is now accepted.

### Canonical record rendering
```python
def render_record(ruling_text: str) -> bytes:
    parsed = parse_ruling(ruling_text)
    assert state_of(parsed) == "COMPLETE", "refused: not all eight facts are ruled"
    record = {"schema_version": "1.0.0",
              "target": {"repository": REPOSITORY, "commit": COMMIT},
              "ruling_record": RULING_PATH,
              "facts": {f: parsed[f] for f in FACTS}}
    return (json.dumps(record, indent=2, ensure_ascii=True) + "\n").encode("utf-8")
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| v1 EMS pin `62a8955`, "all 21 refuse" | v2 pin `1544dc19ba235d732c832d1651895550ed5a265d`, vendored copy under `docs/ems_v2/`; v1 chain kept | Phases 59 (E1-E5) | Phase 60 adds a classification record; no v1 edit |
| Classification facts not carried by any Hayes contract | A new three-state record outside every pinned contract | v6.4 Q7 | Never edit the demo1a/1b target contracts |

**Deprecated/outdated:** none relevant.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | pytest is 8.4.2 (inferred from committed `__pycache__` file names, not queried) | Standard Stack | None for planning; plans do not pin a pytest version |
| A2 | `AskUserQuestion` has length or format limits that may force shorter question text (the tool schema in this research context lists none) | Pitfall 4 | If a limit exists and the sheet exceeds it, the orchestrator edits the text and rule R6 goes red after the ruling; mitigated by measuring before the checkpoint |
| A3 | The question sheet is the right artefact for the text pasted into the tool (alternatively the generator is run inline) | Q4 | Low; either way the "question as asked" must equal the generator output |
| A4 | Placing the eight selections in a skeleton filled in place (versus creating the file at the checkpoint) is preferable | Q5 | Low; both satisfy D60-08; the skeleton adds a committed "not performed" state and a tested renderer |
| A5 | "Nothing fires" in Q1 holds when files exist, because no file was added in research (protected worktree) | Q1 | A red existing test at the first creating commit; mitigated by running Run B + `test_demo0_component_discovery.py` per plan and an in-memory rehearsal of the predicates |

## Open Questions (RESOLVED)

1. **Does the ruling file exist as a skeleton before the checkpoint, or only after?** RESOLVED: skeleton (60-03).
   - What we know: D60-04 says the ruling is committed alone and "until the checkpoint is performed, the correct record is that it has not been performed." Phase 23 used a skeleton with `NOT YET ASKED/RULED`.
   - What is unclear: CONTEXT does not say which. Both satisfy D60-08.
   - Recommendation: skeleton committed in the test plan (so the parser and renderer have a real "not performed" artefact), filled in place at the checkpoint, and the filled file committed alone. The planner may instead choose absence = not performed; if so `state_of(None)` must return UNASKED and R1-R3 apply only when the file exists.
2. **Where does the D60-01 finding record go, and does it need a ruling of its own?** RESOLVED: script-generated in the phase directory, no ninth question (60-01).
   - What we know: D60-01 already selected "Finding, then ask state"; the finding quotes the copy; the developer's answers (the states) are the rulings. SC3 says "recorded as a finding put to the developer, with the developer's ruling recorded verbatim".
   - Recommendation: the finding is a committed, script-generated record in the phase directory (quotes tested equal to the copy) that the eight questions repeat; the developer's ruling for it is D60-01 itself plus the eight answers. Do not invent a ninth question. If the planner reads SC3 as needing a separate acknowledgement, that is a planning ruling to ask the developer (`60-RULINGS-PLAN.md`), not an agent decision.
3. **Does the coupling test tolerate the one-commit gap (Pitfall 3)?** RESOLVED: no; no pytest in the ruling commit's verify (60-06 Task 3).
   - Recommendation: no; skip pytest in the ruling commit's verify and run it in the record plan. Confirm in the plan text.
4. **One test file or two?** RESOLVED: two (60-01, 60-02). Two files (classification/schema/record; questions/finding) keep each under about 600 lines and need two shard rows; one file needs one. Planner's call. The dispatch check requires every new path listed.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12.10 | none (CLAUDE.md) |
| `jsonschema` | SC1 schema tests | yes | 4.26.0 | none needed |
| ruff | lint of edited files | yes | 0.16.3 | none needed |
| git | dispatch check, SC4, reader | yes | -- | none |
| Sibling EMS clone `../ems` | Not needed in Phase 60 (the Phase 59 pin-copy test reads it; Phase 60 tests do not) | not probed (guard denies `../ems` paths) | -- | none needed; the guard denies it anyway |
| PowerShell `Get-WinEvent` (Kernel-Power 506/507) | phase-end run windows | not probed here (Phase 59 used it) | -- | none; record the read |

**Missing dependencies with no fallback:** none.

## Validation Architecture

`workflow.nyquist_validation` was not read as `false` (config not set to false in the measured Phase 59 research; treated enabled).

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest (venv), `jsonschema` 4.26.0, network block plugin `-p tests.aa4_suite_netblock` |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_target_classification.py tests/test_ems_v2_target_questions.py` (names are the planner's; expected a few seconds; Phase 59's two files ran 117 tests including the shard test in 17.7 s) |
| Full suite command | not used (hours; CLAUDE.md memory). Phase-end uses runs A, B, C (Q7) |

### Phase Requirements -> Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| EFACT-01 / SC1 | schema is valid Draft 2020-12; a valid synthetic record validates; omitting any one of the 8 facts rejects (8 cases); a value outside the three states rejects; extra key at root and on facts rejects; each constraint load-bearing | unit | `pytest ... tests/test_ems_v2_target_classification.py -k schema` | Wave 0 (new) |
| EFACT-01 / SC1 | the real RiskMVP record validates against the schema (COMPLETE state); absent in other states | unit | same file, `-k record` | Wave 0 (new) |
| EFACT-01 | record identity: repository URL and full commit equal the pinned literals; literals equal `tests/demo3_w1_builder.py` by `ast` | unit | same file, `-k identity` | Wave 0 |
| EFACT-02 / SC2 | ruling parser R1-R10; every rule `test_<rule>_is_load_bearing`; rehearsal cases over skeleton, partial, complete, Other, duplicate, missing | unit, in memory | same file, `-k ruling` | Wave 0 |
| EFACT-02 / SC2 | record values equal the recorded answers; a partial ruling fills only the facts it names (record absent) | unit | same file, `-k coupling` | Wave 0 |
| EFACT-02 / D60-03 | generated question/effect text equals the sheet; quotes equal the copy; resolution-table mutants | unit | `pytest ... tests/test_ems_v2_target_questions.py` | Wave 0 |
| SC3 | the vendored copy gives the three states for all eight facts and no other value form; the four undefined facts are exactly `fields_not_usable_in_rules` (measured: yes); the finding record quotes equal the copy | unit | same file, `-k finding` | Wave 0 |
| EFACT-02 | the checkpoint was performed by the developer | **manual-only, human gate** | no automated check can prove authorship; the check is a `checkpoint:human-verify` task, blocking, the orchestrator's own `AskUserQuestion`, the ruling committed alone; R10 asserts only the provenance sentence | n/a |
| SC4 | dispatch check prints `PROBLEMS 0` at HEAD; MDRT diff prints only `M tests/suite_shards.json`; runs A+B `CHANGES 0` | command | Q7 commands | existing (59) |

### Sampling Rate
- **Per task commit:** the quick run command (seconds), plus ruff on the edited files only, plus `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_partition.py` after any shard row change, plus `tests/test_lint_line_length_regression.py` after any `tests/*.py` edit (memory: ruff clean is not the lint contract).
- **Per wave merge:** quick run + `tests/test_demo0_component_discovery.py` (8.4 s) + dispatch check `--end HEAD` (3 s).
- **Phase gate:** runs A (about 10.5 min) and B (about 5.5 min) in the background one at a time, run C, compare, SC4 diff, dispatch check, before `/gsd-verify-work`.

### Wave 0 Gaps
- [ ] `tests/test_ems_v2_target_classification.py` -- EFACT-01/02, SC1/SC2, parser, renderer, coupling
- [ ] `tests/test_ems_v2_target_questions.py` (optional split) -- generator, sheet, finding
- [ ] `schemas/ems_v2_target_classification.schema.json`
- [ ] shard-3 rows for each new test file in `tests/suite_shards.json`
- [ ] no framework install needed

## Threat rows the plans need (CLAUDE.md rule: every `mitigate` names its check)

| Threat | STRIDE | Disposition | Named enforcing check (to be created in the same plan) |
|---|---|---|---|
| Agent supplies or defaults a fact value | Tampering | mitigate | R3 + R5 (`test_a_free_text_answer_never_maps_to_a_state_is_load_bearing`), R8 (`test_a_record_cannot_exist_for_a_partial_ruling_is_load_bearing`); plus the human gate itself |
| Record disagrees with the ruling | Tampering | mitigate | R8/R9 `test_the_record_values_equal_the_ruling_is_load_bearing`, `render_record` byte equality |
| Checkpoint satisfied by agent text | Spoofing / Repudiation | mitigate | blocking `checkpoint:human-verify` task (the only valid mitigation, CLAUDE.md); R10 `test_the_provenance_sentence_is_present` is a presence check only; plain statement that authorship is not machine-provable |
| Schema loosens (extra key, new state, optional fact) | Tampering | mitigate | `test_the_schema_constraints_are_load_bearing`, per-fact omit and bad-value negative controls |
| Question text drifts from the copy | Tampering | mitigate | `test_the_question_sheet_is_the_generator_output`, `test_every_generated_quote_is_a_substring_of_the_copy` |
| New file turns an existing test red | Denial of service (of the baseline) | mitigate | Run B + `tests/test_demo0_component_discovery.py` per plan; phase-end compare `CHANGES 0`; dispatch check `PROBLEMS 0` |
| Edit to an existing file / pinned schema | Tampering | mitigate | `git diff --name-status --diff-filter=MDRT 2237ab9d23... HEAD -- src schemas tests scripts docs .gitignore` prints only `M tests/suite_shards.json`; dispatch check D5/D7 |
| Wrong interpreter shadows `hayes_verify` (T-1-28) | Tampering | mitigate | every command uses `./.venv/Scripts/python.exe`; the guard hook; dispatch check names |
| Credential-shaped text in the verbatim free text | Information disclosure | mitigate | `tests/test_aa4_suite_credential_sweep.py` in Run B |
| Live use of the target (CLAUDE.md § Scope) | Elevation | accept-not-needed | fixture-only phase; no network (`-p tests.aa4_suite_netblock`); no run, push, dispatch authorised |

## Security Domain

`security_enforcement` is not set to false anywhere read; treated enabled.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | -- |
| V3 Session Management | no | -- |
| V4 Access Control | no (the human gate is a governance control, not an access control) | `checkpoint:human-verify` |
| V5 Input Validation | yes | `jsonschema` closed schema: `additionalProperties: false`, `required` all eight, `enum` of three states, `pattern ^[0-9a-f]{40}$`; parser treats any non-exact label as unanswered |
| V6 Cryptography | no | no hashing is needed for the record; sha256 only if the plan adds a byte-pin (stdlib `hashlib`, never hand-rolled) |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Free-text answer coerced into a state | Tampering | exact-match parse, `Other` stays unanswered (R3, R5) |
| Record tampering after the ruling | Tampering | byte-equality to `render_record(ruling)` (R9), blob check after commit |
| Prose control asserted but not enforced (CLAUDE.md) | Repudiation | every mitigation row names its test; human gate is explicit |

## Sources

### Primary (HIGH confidence)
- Repository files read in this session: `60-CONTEXT.md`; `59-RULINGS-EXECUTE.md`, `59-RESEARCH.md:346-365`, `59-DISPATCH-CHECK.py.txt` (header, rules, `main`), `59-EREG-COMPARE.py.txt` (docstring), `59-EREG-BASELINE-RUN.txt` (headers), `59-EREG-PHASE-END-RUN.txt`, `59-EREG-RESULT.md`, `59-EREG-SC5-RESULT.md`, `59-05-PLAN.md`, `.planning/v6.4-DISPATCH-RULE.md`, `.planning/ROADMAP.md:2705-2730`, `.planning/REQUIREMENTS.md:55-90`, `23-CHECKPOINT-PROFILE-REVIEW.md:1-60`
- `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json` and `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md` (extraction script output, this session)
- `tests/demo3_w1_builder.py:15-101,295-335`, `tests/suite_shards.json`, `tests/test_suite_shard_partition.py:100-140`, `tests/test_ems_v2_verify_record.py:360-435`, `tests/test_demo0_component_discovery.py:84-110`, `src/hayes_verify/demo0_component_discovery.py:326-390,655-745`, `tests/test_demo1b_acceptance_gate_record.py:2690-2770`, `tests/test_demo1b_acceptance_packet.py:745-765`, `tests/demo1b_acceptance_builder.py:517-533`, `tests/test_demo3_debt_closure_allowlist.py:1-60`, `schemas/*.schema.json` headers
- Commands run this session: dispatch check (`PLANS 8`, `PROBLEMS 0`, `--self-test` 99/99), `git diff --name-status --diff-filter=MDRT` (one line, the manifest), `git check-ignore -v` (none ignored), `git ls-files --eol` (all LF), `pytest tests/test_demo0_component_discovery.py` (13 passed, 8.4 s), `pytest tests/test_suite_shard_partition.py tests/test_ems_v2_verify_record.py tests/test_ems_v2_pin_copy.py` (117 passed, 17.7 s), `ruff --version`, `jsonschema` version
- Auto-memory entries cited by name in the text (rehearse-gate-tests-over-a-ruled-record, gate-plan-traps-seen-in-phase-38, governance-test-hardening-needs-review-rounds, executors-substitute-import-error-for-red, executor-watchdog-kills-foreground-long-pytest, gsd-commit-empty-files-stages-all-planning, git-show-text-true-decodes-cp1252, pytest-fixed-basetemp-collides-across-sessions, crash-matrix-pins-run-service-module-names, gitignore-is-a-pinned-population-path)

### Secondary (MEDIUM confidence)
- Reading-only inference that no other test walks the new path kinds (grep surface, not a run)

### Tertiary (LOW confidence)
- `AskUserQuestion` length limits (A2): not documented in the context available to this research

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, nothing new; versions read from the venv.
- Architecture: HIGH for the data flow and file layout; MEDIUM for the skeleton-versus-absence choice (A4, Open Question 1).
- Pitfalls: HIGH for the sweep and shard findings, MEDIUM for completeness of the sweep inventory (A5).

**Research date:** 2026-11-21
**Valid until:** 2026-12-21 (the tree changes by commit, not by calendar; re-run the dispatch check and the SC4 diff at plan time)
