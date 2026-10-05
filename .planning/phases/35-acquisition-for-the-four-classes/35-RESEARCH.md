# Phase 35: Acquisition for the Four Classes - Research

**Researched:** 2026-10-05
**Domain:** Pure-Python acquisition layer (`demo2_*`), closed JSON schema, recorded fixtures, governance-test pins. No external libraries.
**Confidence:** HIGH on every measured pin and gate (all read from source this session); MEDIUM on the observations-channel design (D35-13 has an unresolved gap, see Open Question 1).

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
D35-01 Disclose the measured state, never a presumed disagreement. The CTRL-052 seam output always carries
an evidence-authority disclosure: catalog value, scope-registry value, an `AGREE`/`DISAGREE` state and the
premise-not-reproduced code. Today `AGREE`. The class is never remapped.
D35-02 The values come from the frozen design record: each row's `ems_facts` (`catalog_evidence_authority`,
`scope_registry_evidence_authority`, `catalog_scope`, `scope_registry_scope`, `evidence_authority_agreement`)
from `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`, passed in as data. No git read, no subprocess;
`demo1a_git_reader` stays off the demo2 import path.
D35-03 A pure-function unit test proves the DISAGREE branch (function takes the values as arguments; a named
test calls it with differing strings). No fixture or live-path file carries an invented EMS value.
D35-04 All four seams carry the disclosure (030, 052, 062, 075).
D35-05 Content is opaque bytes plus a digest. A seam never parses content; it recomputes sha256 over the
supplied bytes and compares with the supplied digest; a mismatch is refused. No per-class content schema.
D35-06 Provenance is the frozen six-field `evidence_record` reused as-is plus a closed provenance block:
`issuer` (closed enum; at least `OWNER`, `EMS`, `FIXTURE_SYNTHETIC`), `supplied_by`, `original_locator`. A
missing or empty provenance field is refused. The frozen `$defs/evidence_record` is not amended.
D35-07 Fixtures are inert placeholders for all four classes ("synthetic fixture, not an issued record",
`issuer: FIXTURE_SYNTHETIC`). No realistic-looking sample document.
D35-08 SC2 sweep: one named test walks every fixture; asserts no fixture declares `issuer: EMS`; every 075
fixture carries the synthetic marker; no fixture carries EMS-record-like keys (planner fixes the key list);
a planted negative control (a fixture with `issuer: EMS`) proves the sweep fires.
D35-09 Per-class status map over six classes; only run-structural failures (target unresolved, profile
unusable) refuse the whole run; one unavailable class never hides another's result.
D35-10 `SOURCE_UNAVAILABLE` (seam raised or returned no answer); `ACQUISITION_INCOMPLETE` (some artifacts but
fewer than the slot `minimum_count`, or declared items it could not read, the analogue of `missing_paths`
D24-09); `EVIDENCE_MISSING` (seam answered cleanly with zero artifacts). Each has its own named test;
planner fixes constant spellings.
D35-11 Wrong-class evidence refuses that class (status becomes a wrong-class refusal, none of its records
pass downstream); other classes unaffected; never remapped.
D35-12 Existing demo1a repository and platform providers injected unchanged as two of six zero-argument
seams. The demo2 orchestrator owns its own check chain copying demo1a's pattern (first-match chain within a
class, codes derived from the chain, zero-argument seam contract, `__future__`/`typing` import closure). It
imports neither the demo1a nor the demo1b orchestrator.
D35-13 The observations channel is defined in this phase: an observations mapping beside the frozen six-field
records, digest-bound to them, populated where content is actually read (repository and platform providers);
for the four new classes only an opaque-artifact reference (record id plus digest). Phase 36 consumes it
unchanged.
D35-14 The output contract is a closed JSON schema under `docs/demo3/`: `additionalProperties: false`, closed
enums for class, status and issuer, negative controls, following the Phase 34 pattern (`demo3_schema_checks`).
Every field cap cites `docs/demo3/FIELD_LENGTH_MEASUREMENT.json` by a named test; a field with no exemplar
gets a structural bound only and is listed as such (D34-02, D34-03).
D35-15 One network-import sweep covers every `demo2_*` and `demo3_*` module: transitive import closure,
refusing `urllib`, `http`, `socket`, `subprocess`, `ssl` (and anything transitively reaching them), with a
planted negative control. Satisfies SC4 and closes CR34-05.
D35-16 Unattended to phase close; stops only for a forced change to an existing assertion, an edit to a
pinned or certified file, or any Critical review finding (gap-closed before close).

Also fixed before the discussion: DESIGN-03 `EMS_ACQUISITION` = "Supplied artifact" (ruling commit R
`01bd6f1720c168d2c11f70d1167d8592062ff710`); layering additive (demo1a/demo1b orchestrators, certified demo1a
modules, demo1a/demo1b schemas, `.gitignore`, `pyproject.toml`, `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md`
byte-stable); D24-06 stays true for demo1a; no exemplar, no invented shape (D34-02); CLAUDE.md Scope governs
unamended; Hayes never sets an EMS value (Q5).

### Claude's Discretion
Module names in the `demo2_*` layer (one orchestrator, four class seams or one parametrised seam module),
schema file name, test module and function names, fixture directory layout. New test modules stay outside the
`test_demo1a_phase*_governance` glob families and are assigned in `tests/suite_shards.json`. Exact status,
refusal and disclosure constant spellings, the full `issuer` enum (must include `FIXTURE_SYNTHETIC`, `OWNER`,
`EMS`), the EMS-record-like key list for the D35-08 sweep. Order of checks inside a class chain, following
demo1a's documented ordering rationale. Whether the four new-class seams share one implementation.

### Deferred Ideas (OUT OF SCOPE)
None. Out of scope per the phase boundary: per-control collectors/evaluators/criteria (Phase 36), the package
schema and end-to-end run (Phase 37), any live transport or allowlist growth, and the other DESIGN-03 rulings
(SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY, PRESENCE_ONLY, CTRL_033).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| ACQ-01 | Service-class (CTRL-030) typed seam ingesting a supplied digest-bound artifact with provenance, fixtures only | Seam contract, fixture layout, digest-recompute pattern (Architecture, Code Examples); row 030 measured values |
| ACQ-02 | Organizational (CTRL-052) same, with catalog/scope evidence-authority disclosed not remapped | D35-01..04: pure `evidence_authority_disclosure` function over `ems_facts`; measured `AGREE` at pin `62a8955d...` |
| ACQ-03 | Application (CTRL-062) same | Same shared seam implementation; row 062 `SHAPE_UNKNOWN` |
| ACQ-04 | EMS-class (CTRL-075) in the DESIGN-03 form, no fabricated EMS-issued record in any fixture | Supplied artifact only; SC2 sweep design; live-path EMS-value sweep globs include `tests/fixtures/demo2/**/*` |
| ACQ-05 | Six-class orchestrator distinguishing unavailable / incomplete / missing, refusing wrong-class, no network import, demo1a/demo1b byte-stable | Status-map design, chain copy, D35-15 sweep, byte-stability pin (sha256 below) |
</phase_requirements>

## Summary

Phase 35 is a pure pattern-copy phase with no external dependencies and no new packages. Everything it needs
exists in-tree: demo1a's orchestrator is the template (a first-match chain of `(code, predicate_name)` pairs
walked through `globals()`, an exception-containing `_call_seam`, zero-argument `Protocol` seams, an import
closure of `__future__` and `typing` only); Phase 34's `tests/demo3_schema_checks.py` supplies the closed-schema
and cap helpers; and `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` supplies the four rows' class strings, slot ids
and `ems_facts`. The work is: one pure `demo2_*` orchestrator, one seam implementation for the four supplied-
artifact classes, one closed output schema, fixtures under `tests/fixtures/demo2/`, and tests that carry
load-bearing (disarm and restore) legs.

The hard parts are not the code but the surrounding gates. Measured this session, a new `src/hayes_verify/demo2_*`
module (a) trips the SEC-23-01 outside-glob tripwire in `tests/test_demo1a_profile_boundaries.py` (pinned at 45,
`new_since_phase_23` set must be extended), exactly as Phase 34 handled `demo3_support_derivation.py` at commit
`e40dd7f0fd`; (b) is swept by the live-path EMS-value sweep because `demo2_*.py` and `tests/fixtures/demo2/**/*`
are in `LIVE_PATH_GLOBS`; (c) must not spell any of five banned discovery tokens; (d) must not contain a string
equal to a `CONTROL_OUTCOMES` member or name an outcome collection, or the routing sweep reports it as an
outcome-assigning bypass. Two design tensions need a ruling or a recorded decision before plans are written: the
observations channel cannot be populated for the repository class without editing a certified provider or
importing `subprocess` into the demo2 closure (Open Question 1), and the SEC-23-01 count bump edits an existing
assertion (Open Question 2, precedent says routine; D35-16 says stop).

**Primary recommendation:** Build exactly two new `src/hayes_verify` modules (`demo2_evidence_acquisition.py`,
pure, `__future__`+`typing` only; `demo2_supplied_artifact_seam.py`, `__future__`+`hashlib`+`typing`, bytes passed
in at construction, no path, no `pathlib`/`json`). Keep fixture reading in test helpers. Pre-register both in
SEC-23-01 in the same commit as the count bump (45 to 47). Put fixtures in `tests/fixtures/demo2/`. Write the
closed schema as `docs/demo3/ACQUISITION_OUTPUT.schema.json` using only pinned patterns, enums and consts.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Digest recompute + provenance validation for supplied artifacts | `demo2_supplied_artifact_seam` (hashlib, zero-arg `__call__`) | tests (fixture byte loading) | Bytes are bound at `__init__`, so the module holds no filesystem capability |
| Evidence-authority disclosure (030/052/062/075) | Pure function in the seam module | design record JSON read by tests/composition | Takes strings as arguments; no git read (D35-02) |
| Six-class status map, chain, wrong-class refusal | `demo2_evidence_acquisition` (pure) | - | Pattern copy of demo1a; no first-party import |
| Repository/platform evidence reads | existing demo1a providers (unchanged), injected from the test/composition layer | - | `demo1a_git_reader` reaches `subprocess`; it must never enter a demo2 import closure |
| Observations channel contract | `docs/demo3` closed schema + orchestrator output shape | Phase 36 consumers | Records stay six-field; observations beside them |
| Network-import confinement, byte-stability, fixture sweep | named tests | - | Executable checks required by CLAUDE.md threat-model rule |

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python stdlib `hashlib` | 3.12.10 (venv) [VERIFIED: `./.venv/Scripts/python.exe --version`] | sha256 recompute in the seam | Same idiom as `demo1a_platform_evidence_provider.py` |
| `typing` / `__future__` | stdlib | Protocols, `Final` | demo1a orchestrator import allowlist |
| `jsonschema` | 4.26.0 [VERIFIED: venv import] | `Draft202012Validator` in schema tests | Already used by `tests/test_demo3_design_ruling_record.py` |
| `pytest` | 8.4.2 [VERIFIED: venv] | tests | Existing runner, `-p tests.aa4_suite_netblock` |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| One seam module for four classes | Four modules | Each new module bumps SEC-23-01 by one and adds an import-closure test; four modules would take the count to 50 for no behavioural gain. Use one parametrised class. |
| Cross-file `$ref` to `schemas/demo1a_contract_defs.schema.json` | Embed a copy of the six-field shape and test equality with the frozen node | Cross-file `$ref` needs a `referencing` registry; no existing demo3 test does it. Embed + equality test (recommended). |

**Installation:** none. No package is added. [VERIFIED: no new dependency in scope]

## Package Legitimacy Audit

No external packages are installed or recommended by this phase. `hashlib`, `typing`, `__future__` are stdlib;
`jsonschema` and `pytest` are already in the project venv.

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Measured Source Facts (the planner needs these exact values)

### demo1a orchestrator (`src/hayes_verify/demo1a_evidence_acquisition.py`) [VERIFIED: read in full]
- Constants: `MODULE_NAME`, `SCHEMA_VERSION = "1.0.0"`, `MODE = "FIXTURES_ONLY"`, `FIXTURE_SOURCE_PREFIX = "fixture:"`,
  `EVIDENCE_RECORD_REQUIRED_FIELDS` (the six, in schema order: `evidence_record_id`, `evidence_source_class`,
  `source`, `acquisition_method`, `recorded_at_utc`, `content_sha256`), `_HEX_DIGITS`, `_SHA256_HEX_LENGTH = 64`.
- Every refusal constant's value equals its own name. Ten codes, chain order: `EVIDENCE_TARGET_NOT_RESOLVED`,
  `EVIDENCE_PROFILE_UNUSABLE`, `EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE`, `EVIDENCE_PLATFORM_PROVIDER_UNAVAILABLE`,
  `EVIDENCE_REPOSITORY_COMMIT_MISMATCH`, `EVIDENCE_NOTHING_ACQUIRED`, `EVIDENCE_RECORD_NOT_FIXTURE_MARKED`,
  `EVIDENCE_RECORD_MALFORMED`, `EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE`, `EVIDENCE_RECORD_ID_NOT_UNIQUE`.
- `_ACQUISITION_CHECKS: Final[tuple[tuple[str, str], ...]]` = `(code, predicate_name)` pairs;
  `ACQUISITION_REFUSAL_CODES = tuple(code for code, _ in _ACQUISITION_CHECKS)` (derived, never a second literal).
- Entry point walks the chain with `namespace = globals()` and `namespace[predicate](state)`, so a `monkeypatch.setattr`
  of a predicate is observed at call time (this is what makes the disarm leg work). `primary_reason` = first falsey
  code; `reasons` = all falsey codes, computed afterwards.
- `_call_seam(seam, unavailable_code)` contains every `Exception` and treats a non-dict result as "did not answer".
- Seams are `Protocol` classes whose `__call__(self) -> dict` takes only `self`. All predicates are total.
- `ProfileProvider`/`TargetProvider` contracts: profile `controls` list with `control_id`, `evidence_source_classes`
  (exactly one), `when_authority_absent`; target `{refusal, repository_name, commit_sha}`.
- Repository envelope: `{records, missing_paths, read_error, commit_sha}`. Platform envelope: `{records, read_error}`.
  Platform ids start at `EV-1001`, repository ids at `EV-0001`. Platform `acquisition_method` is
  `FIXTURE_RECORDED_RESPONSE`, repository `FIXTURE_GIT_BLOB_READ`.
- Currently byte-identical to HEAD: `git diff --quiet` on both orchestrators exits 0 [VERIFIED]. Working-tree sha256
  (LF, `core.autocrlf` false here): demo1a `ecfbd3516a067ac288821b75ae3b12d98ddec11642cf38581b7f5351cdb67492`,
  demo1b `03bc36017d3c64c686d43b9e23ad27c8e1c3bc2ed0c8fe1aef49aeec1fb3e771`. Hash after normalising CRLF to LF so the
  pin survives an autocrlf checkout.

### Test patterns in `tests/test_demo1a_evidence_acquisition.py` [VERIFIED: read]
- Imports: `from test_aa4_launcher_purity import ALLOWED_IMPORTS, FIRST_PARTY, FORBIDDEN_CALLS, _targets, assert_pure, import_closure`.
  `ALLOWED_IMPORTS == {"__future__","typing"}` is a module-level constant of that file; `assert_pure` takes no allowlist
  argument. The orchestrator can use `assert_pure` directly; the hashlib seam module cannot (use `import_closure` and
  compare `tops` to its own allowlist, the pattern at `tests/test_demo1a_platform_evidence_provider.py:247-275`).
- Zero-argument seam test: `inspect.signature(Seam.__call__).parameters == ("self",)` for each `Protocol`, plus
  `_seam_signature_offenders(module)` (public classes whose `__module__` is the module and whose `__call__` is not
  `("self",)`), with a planted one-argument `Protocol` proving it fires.
- "Does not import its providers": AST scan via `_targets` against a forbidden-module set, planted-import control built
  from string fragments.
- Load-bearing leg shape: `_assert_check_is_load_bearing(monkeypatch, tmp_path, code=, predicate_name=, driver=,
  follow_on_state=, follow_on_reason=)`: assert `(code, predicate_name)` is in the chain; drive, assert refused with the
  code and its `checks` answer False; `monkeypatch.setattr(module, predicate_name, _neutralised)` (returns True for any
  state); drive again; assert the follow-on state/reason and the check answer True. One leg per chain position. Plus
  `test_each_declared_acquisition_code_is_individually_reachable`, `test_the_reason_list_and_the_primary_reason_agree`,
  `test_every_check_entry_records_its_predicate_answer`, `test_the_seams_are_each_called_exactly_once`,
  `test_the_acquisition_never_raises_when_a_seam_raises`.
- `_real_seams(tmp_path)` builds the real repository seam over a git fixture repository made by `test_demo1a_target_resolution`
  helpers (`_recipe_entry`, `_registration_for`, `_contract_for`, `FIXTURE_REPOSITORY_NAME`). That fixture builds git commits
  via subprocess in the test layer, which is fine; it is not imported by any `demo2_*` module.

### Frozen `evidence_record` [VERIFIED: `schemas/demo1a_assessment_package.schema.json` `$defs/evidence_record`]
Lives in the **assessment package schema**, not in `demo1a_contract_defs.schema.json` (whose `$defs` hold only the leaf
types). Closed object, six required fields:
- `evidence_record_id`: `$ref` contract_defs `evidence_record_id`, `^EV-[0-9]{4}$`, min/max length 7.
- `evidence_source_class`: `^[A-Z][A-Z0-9_]{2,63}$`, min 3 max 64, plus `no_control_characters`.
- `source`: string, `maxLength: 400`, `pattern: "^fixture:[^ \\t\\r\\n]+$"`, plus `no_control_characters`.
- `acquisition_method`: `condition_code`, `^[A-Z][A-Z0-9_]{2,63}$`.
- `recorded_at_utc`: `^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$`, length 20.
- `content_sha256`: `^[0-9a-f]{64}$`, length 64.

### Rows 030/052/062/075 [VERIFIED: `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`, file sha256 prefix `275c8f5c6bc46acc`]
| Control | `evidence_class` | slot id | min | `ems_facts` catalog / registry authority | scope (both) | `evidence_authority_agreement` | proposal code |
|---|---|---|---|---|---|---|---|
| EMS-CTRL-030 | `EMS_SERVICE_EVIDENCE` | `S030_DR_TEST_RECORD` | 1 DECLARED | "Service evidence" / "Service evidence" | `SERVICE` | `AGREE` | `OWNER_ISSUED_RECORD_ONLY` |
| EMS-CTRL-052 | `EMS_ORGANIZATIONAL_EVIDENCE` | `S052_ATTRIBUTION_RECORD` | 1 DECLARED | "Organizational evidence" / same | `ORGANIZATION` | `AGREE` | `OWNER_ISSUED_RECORD_ONLY` |
| EMS-CTRL-062 | `EMS_APPLICATION_EVIDENCE` | `S062_SCHEMA_INVENTORY` | 1 DECLARED | "Application evidence" / same | `APPLICATION` | `AGREE` | `SHAPE_UNKNOWN` |
| EMS-CTRL-075 | `EMS_EMS_EVIDENCE` | `S075_EMS_SCAN_RECORD` | 1 DECLARED | "EMS evidence" / same | `EMS` | `AGREE` | `EMS_ISSUED_RECORD_ONLY` |

All four slots: `shape_basis: NO_REAL_EXEMPLAR`, `source: SUPPLIED_DIGEST_BOUND_ARTIFACT`. Row 052's only disclosure code:
`EVIDENCE_AUTHORITY_DISAGREEMENT_NOT_REPRODUCED_AT_PIN` (pin `62a8955dc28d9458cd1167fad314926e057c31fc`); rows 030/062/075 carry
`disclosures: []`. `ems_facts` keys (all rows): `archive_evidence_capability`, `catalog_description_present`,
`catalog_evidence_authority`, `catalog_scope`, `classification_status`, `evidence_authority_agreement`,
`not_applicable_rule_present`, `required_non_repository_authority`, `scope_registry_evidence_authority`, `scope_registry_scope`.
Class strings also appear in `demo1a_profile_conditions.py:487-492` (label to class map), so tests can derive them instead of retyping.
Repository and platform slots all carry `minimum_count: 1` (one slot per control), so a class-level `minimum_count` for
those two classes is a count of slots, not a property of one slot; pass it in as data.

### Phase 34 schema helpers [VERIFIED: `tests/demo3_schema_checks.py`]
- `open_object_problems` (every object node: `additionalProperties: false` and `required` equals `properties`), `unconstrained_string_pointers`
  (string nodes need `const`, `enum` or `pattern`), `name_shape_problems`, `discovery_id_problems`, `canonical_text`
  (`json.dumps(indent=2, sort_keys=True) + "\n"`, LF), `dict_node_paths` and `inject_at` (the "every object level rejects an
  undeclared key" control), `cap_problems(schema, cap_basis=, measurement=)`.
- `cap_problems` admits only these patterns: `STRUCTURAL_PATTERN` (`^\S(?:[^\r\n\t]*\S)?$`), the two grammar patterns
  (`^[A-Z][A-Z0-9_]*$` and the field-path grammar), and `MEASURED_PATTERNS` (`^EMS-CTRL-[0-9]{3}$` len 12, `^[0-9a-f]{64}$` len 64,
  `^[0-9a-f]{40}$` len 40). Any other pattern yields "pattern is in no pinned pattern set"; any non-const/enum string node
  without a basis yields "string node has no cap basis". Basis forms: `MEASURED:<SOURCE_ID>:<field>` (source must not be the
  synthetic one; `maxLength` must not be below the measured max; fixed-width pattern must equal measured length) or
  `NO_REAL_EXEMPLAR:<KIND>` (kind must be in `FIELD_LENGTH_MEASUREMENT.json`'s `no_real_exemplar` list; **no `maxLength`, and
  `minLength` at most 1**).
- Usable measured bases [VERIFIED: measurement file]: sha256 `MEASURED:ACCEPTANCE_RECORD:packet.sha256` (64/64); commit 40 hex
  `MEASURED:ACCEPTANCE_RECORD:checkpoint.ruling_commit` (40/40); control id `MEASURED:EMS_CONTROL_CATALOG:controls[].control_id` (12/12).
  Usable no-exemplar kinds: `SERVICE_CLASS_EVIDENCE`, `ORGANIZATIONAL_CLASS_EVIDENCE`, `APPLICATION_CLASS_EVIDENCE`,
  `EMS_CLASS_EVIDENCE`, `DISCLOSURE_NOTE_PROSE`, `UNSUPPORTED_REASON_NOTE_PROSE`. The measurement list is pinned exactly by
  `tests/test_demo3_field_measurement.py::test_no_real_exemplar_list_is_exactly_the_pinned_set`, and the measurement file is itself a
  frozen Phase 34 record; do not add a kind or re-measure.

### Gates a new module or test must satisfy [VERIFIED: read]
| Gate | Where | What it does to this phase |
|---|---|---|
| SEC-23-01 outside-glob tripwire | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` (line ~1048) | Asserts `len(outside) == 45`, `new_since_phase_23 <= outside`, `len(outside - new_since_phase_23) == 35`. Every new non-`demo1a_` module in `src/hayes_verify` raises `len(outside)` and fails unless the count and the `new_since_phase_23` set are bumped in the same commit. Precedent: `e40dd7f0fd` (44 to 45). Two new modules means 47 and two added names. |
| Routing sweep over outside-glob modules | same file: `_outside_glob_module_names`, `_fallback_bypasses`, `test_the_outside_glob_routing_exemptions_are_the_measured_set` (pinned 9 exemptions) | A `demo2_*` module with a non-docstring string constant equal to any of `PASS FAIL UNSUPPORTED HUMAN_REVIEW_REQUIRED AUTHORITY_GAP NOT_APPLICABLE`, or naming `CONTROL_OUTCOMES`/`RESOLVED_OUTCOMES`/`UNRESOLVED_OUTCOMES`, is flagged as a bypass. Avoid those literals and names in `demo2_*` source. |
| Network-confinement sweep | `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined` | Scans only `aa4_*`/`test_aa4_*`/`tests/fixtures/aa4_*` paths (`_is_aa4_suite_member`). **It does not see `demo2_*`.** D35-15's new test is the only network gate for the new layer. `_NETWORK_CAPABLE_MODULES` there: `subprocess socket http urllib requests httpx ftplib telnetlib smtplib asyncio importlib`. |
| Live-path EMS-value sweep | `tests/test_demo3_w1_reach.py::test_no_hayes_ems_value_on_the_live_path`; `tests/demo3_w1_builder.py` `LIVE_PATH_GLOBS` = `src/hayes_verify/demo2_*.py`, `demo3_*.py`, `docs/demo3/*`, `tests/fixtures/demo2/**/*`, `tests/fixtures/demo3/**/*` | Regex over bytes: `HAYES_HYPOTHETICAL_`, `RECOGNISED_NOT_APPLICABLE_RULE_KIND`, `"not_applicable_rule"\s*:\s*+(?!null)`, `"not_applicable_authority"\s*:\s*+(?!null)`, `\bKNOWN_TRUE\b`, `\bKNOWN_FALSE\b`. New fixtures, the new schema and the new modules must not match. Fixtures belong in `tests/fixtures/demo2/` so they are swept, not hidden. |
| Phase 15 discovery tokens | `src/hayes_verify/demo0_component_discovery.py`; banned set per `24-CONTEXT.md` D24-01: `applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat` | A `src/hayes_verify` file containing one reclassifies an AUTH-04 component (`live_evaluat` and `applicability_state` are matched by content). Also component 11 matches schema `$id` containing `result` or `evidence` under `schemas/` and `contracts/schemas/` only; the new schema lives in `docs/demo3/`, but `demo3_schema_checks.discovery_id_problems` still bans both words in `$id`, so name it `https://hayes-verify.example/demo3/acquisition_output.schema.json`. Build test strings from fragments (`"live_" + "evaluat"`) as `tests/test_demo3_support_derivation.py:30-33` does. Run `tests/test_demo0_component_discovery.py` after adding a module. |
| Activation-fact guard | `tests/test_demo0_authority_record.py::test_only_the_reader_backed_resolver_supplies_activation_facts` (scans every `src/hayes_verify/*.py`) | Do not use keyword args or dict keys named `activation_record`, `activation_record_git_state`, `record_git_state`. |
| Schema property-name shape | `demo3_schema_checks.NAME_SHAPE` = `score|grade|rating|percent|pct|ratio|rate|compli|certif|verdict|summary|tally` (case-insensitive substring) | Applies to schema property names. Substrings bite: `generated_*` (contains "rate"), `duration`/`operation_*` (contain "ratio"), `separate`, `accurate`. Use `acquired_at`, `records`, `status`, `issuer`, `supplied_by`, `original_locator`, `observations`. |
| Shard partition | `tests/test_suite_shard_partition.py`, `tests/suite_shards.json` (3 shards, `measured: true`, `unsharded_collected: 4995`) | Each new `tests/test_*.py` must be in exactly one shard's `files`. Recorded `collected` has large slack over the AST floor (shard-1 1985 vs 1292, shard-2 1443 vs 1103, shard-3 1567 vs 940), and Phase 34 added `test_demo3_expected_counts.py` to shard-2 (`fbb62d04d0`) without bumping counts, so adding files without changing `collected` passes. Put demo2/demo3 tests in shard-2 beside the `test_demo3_*` files. |
| Line length | `tests/test_lint_line_length_regression.py`; ruff `line-length = 100`, `extend-select = ["E501"]` | Every tracked `.py` under `src/` and `tests/` must have physical lines at most 100 columns, except a pinned count of single-token lines. A new long single-token line (e.g. a long quoted path) changes that pinned count and fails; wrap long literals so no line is a lone over-length token. Lint only the files you create, never `ruff --fix`, never repo-wide. |
| Credential sweep | `tests/test_aa4_suite_credential_sweep.py` | `gh[pousr]_[A-Za-z0-9]{36,}`, `github_pat_...{40,}`, PEM blocks across tracked plus untracked paths. Placeholder fixtures must not resemble any. |
| `.gitignore` | `.gitignore` ignores `generated/`, `evidence/`, `.pytest-temp/` etc.; `git check-ignore` returns no match for `tests/fixtures/demo2/x.json`, `docs/demo3/*.schema.json`, `src/hayes_verify/demo2_x.py`, `tests/test_demo2_x.py` [VERIFIED] | Fixtures at `tests/fixtures/demo2/` are tracked normally. `.gitignore` is a pinned population path (`test_demo1a_reconciliation.py:88`); never edit. Never place a fixture under `generated/`. |
| D24-06 "exactly two classes" | `tests/test_demo1a_evidence_acquisition.py` (constant and four-controls-fall-back tests), `test_demo1a_control_collectors.py:310,456` | These inspect `demo1a_evidence_acquisition.ACQUIRED_EVIDENCE_SOURCE_CLASSES` only. A new `demo2_*` module defining its own six-class tuple trips none of them [VERIFIED by grep: no test scans the tree for that constant name]. No forced assertion change from this source. |
| Other whole-tree module walkers | `test_demo0_authority_record.py:1320` (every `src/hayes_verify/*.py` must be scanned; `>= 29`), `test_stream_identity_authority.py:469` | Pass by construction for new modules. |

## Architecture Patterns

### System Architecture Diagram

```
 (test / composition layer: reads fixture bytes; builds git fixture repo; loads design record JSON)
        |                                |                                   |
        | zero-arg seams                 | zero-arg seams                    | rows' ems_facts, slots (as data)
        v                                v                                   v
 profile_provider --+            repository_seam (demo1a provider, unchanged)  +--> disclosure inputs
 target_provider  --+            platform_seam   (demo1a provider, unchanged)  |
                    |            service_seam / organizational_seam /          |
                    |            application_seam / ems_seam                    |
                    |              = SuppliedArtifactSeam(class, slot, bytes,  |
                    |                supplied_digest, provenance, ...)         |
                    v                                |                         v
        demo2_evidence_acquisition.acquire_six_class(...)  <--------------------+
          1. call each seam once via _call_seam (exceptions contained)
          2. RUN-STRUCTURAL chain: target resolved? profile usable?  -> refuse whole run
          3. per class, first-match chain:
               seam answered? -> SOURCE_UNAVAILABLE
               records stamped with this class? -> wrong-class refusal (records dropped)
               record shape / fixture marker / unique ids ok? -> malformed refusals
               zero records: declared-unreadable items? INCOMPLETE : MISSING
               count < minimum_count, or unreadable items -> ACQUISITION_INCOMPLETE
               else ACQUIRED
          4. assemble observations (record id + digest) beside records
                    |
                    v
   result: run state, per-class status map, records per class, observations, disclosures
           (validated against docs/demo3/ACQUISITION_OUTPUT.schema.json in tests)
                    |
                    v
   Phase 36 collectors (consume status map + observations unchanged)
```

### Recommended Project Structure
```
src/hayes_verify/
├── demo2_evidence_acquisition.py     # pure: __future__, typing; six-class orchestrator + chain
└── demo2_supplied_artifact_seam.py   # __future__, hashlib, typing; digest recompute, provenance check, disclosure fn
docs/demo3/
└── ACQUISITION_OUTPUT.schema.json    # closed output contract (+ builder under tests/ writes it with canonical_text)
tests/
├── demo2_acquisition_builder.py      # helpers: fixture loaders, schema builder, constants (not a test file)
├── test_demo2_supplied_artifact_seam.py
├── test_demo2_evidence_acquisition.py
├── test_demo2_acquisition_schema.py
├── test_demo2_fixture_sweep.py       # SC2 sweep + planted control
├── test_demo2_layer_confinement.py   # D35-15 sweep, byte-stability, SEC-23-01 pre-registration cross-check
└── fixtures/demo2/<class>/           # inert placeholders: artifact bytes + sidecar provenance json
```
Test module names must not match `test_demo1a_phase*_governance`. Keep every name free of the five banned tokens.

### Pattern 1: first-match chain per class (copy of demo1a)
**What:** `_CLASS_CHECKS: Final[tuple[tuple[str, str], ...]]` of `(code, predicate_name)`; a derived `*_CODES = tuple(...)`; the
walk goes through `globals()` so a monkeypatched predicate is observed. Run-structural chain (target, profile) is separate and
runs first; per-class chain runs for each of the six classes using that class's own state. All predicates total; use
`_is_non_empty_str`, `isinstance(..., (tuple, list))` guards like demo1a.
**Constants:** each value equals its own name. Suggested spellings (planner may change): statuses `CLASS_STATUS_ACQUIRED`,
`CLASS_STATUS_SOURCE_UNAVAILABLE = "SOURCE_UNAVAILABLE"`, `CLASS_STATUS_ACQUISITION_INCOMPLETE = "ACQUISITION_INCOMPLETE"`,
`CLASS_STATUS_EVIDENCE_MISSING = "EVIDENCE_MISSING"`, `CLASS_STATUS_WRONG_CLASS_REFUSED = "EVIDENCE_WRONG_CLASS"`, plus malformed
and non-fixture-marked refusals reusing demo1a's code names where meaning is identical (`EVIDENCE_RECORD_MALFORMED`,
`EVIDENCE_RECORD_NOT_FIXTURE_MARKED`, `EVIDENCE_RECORD_ID_NOT_UNIQUE`); run refusals `EVIDENCE_TARGET_NOT_RESOLVED`,
`EVIDENCE_PROFILE_UNUSABLE`. Status values must not collide with any `CONTROL_OUTCOMES` member (routing sweep).
**Precedence (recommended, a decision the planner must record):** SOURCE_UNAVAILABLE, then wrong-class, then malformed/marker/id
refusals, then INCOMPLETE, then MISSING, then ACQUIRED. Rationale: a seam that raised cannot be "missing"; wrong-class evidence
must never be counted toward completeness; INCOMPLETE (declared items unreadable) outranks MISSING because zero records plus a
declared-unreadable item is an acquisition gap, not an absence (the repository seam docstring: dropping such a path "is how an
acquisition gap becomes an evaluation conclusion").

### Pattern 2: supplied-artifact seam (ACQ-01..04)
`SuppliedArtifactSeam.__init__(*, evidence_source_class, slot_id, artifact_bytes, supplied_digest, provenance, record_id, recorded_at_utc, source)`;
`__call__(self) -> dict` takes only `self`, never raises on a bad artifact: it returns `{"records": (), "read_error": None, "refused": <code>, ...}`
or a classified `read_error`. Recompute `hashlib.sha256(artifact_bytes).hexdigest()`, compare with `supplied_digest`; mismatch yields a
named refusal and zero records. Provenance refusal when `issuer`, `supplied_by` or `original_locator` is missing, empty, non-string, or
`issuer` is not in the closed enum. Emit exactly one six-field record (`evidence_source_class` = the seam's own class,
`source = "fixture:" + <repo-relative fixture path>`, `acquisition_method = "FIXTURE_SUPPLIED_ARTIFACT"`, `content_sha256` = recomputed digest)
plus `provenance` and `disclosure`. Content is never decoded or parsed. Id ranges that cannot collide with the existing 1.. and 1001..: service
`EV-2001`, organizational `EV-3001`, application `EV-4001`, EMS `EV-5001`.
**Why bytes, not a path:** `pathlib` in the seam module would hold filesystem capability that an import-closure check cannot see (the
module-docstring argument in demo1a). Bytes bound at construction keep the claim true; the tests read the fixture file and pass the bytes.

### Pattern 3: pure disclosure function (D35-01..03)
`evidence_authority_disclosure(*, catalog_evidence_authority, scope_registry_evidence_authority, catalog_scope, scope_registry_scope) -> dict`
returns the four values, `evidence_authority_agreement` = `"AGREE"` if both pairs are equal strings else `"DISAGREE"`, and, for the 052 row, the
premise code. Computed, never hard-coded. Total over non-string inputs (non-strings compare as DISAGREE or yield a refusal, never raise). The
premise-not-reproduced code `EVIDENCE_AUTHORITY_DISAGREEMENT_NOT_REPRODUCED_AT_PIN` is read from the row's `disclosures` (passed in as data),
not re-spelled as a literal that could drift; a test asserts equality with the design record. Include a test that feeding the real row 052 values
gives `AGREE` and differing strings give `DISAGREE`, and a test that no seam output remaps `evidence_source_class`.

### Pattern 4: schema built by a builder, validated by a test (Phase 34 precedent)
`tests/demo2_acquisition_builder.py` builds the schema dict; test asserts `schema == builder()` and file bytes equal `canonical_text(schema)`.
Use `Draft202012Validator.check_schema`; `additionalProperties: false` and `required == properties` at every object; closed enums for class (six
values), status, issuer; every string node a `const`, `enum`, or a pinned pattern with a `CAP_BASIS` entry. The six-field record node is embedded as an
exact copy of the frozen `$defs/evidence_record` and a test asserts equality with the node in `schemas/demo1a_assessment_package.schema.json`; the cap
test exempts exactly those pointers by name (their patterns, e.g. `^EV-[0-9]{4}$`, are frozen and not in `cap_problems`' pinned set), and says so. For
`supplied_by` and `original_locator` use `NO_REAL_EXEMPLAR:<class kind>` with `STRUCTURAL_PATTERN` and no `maxLength` (listed as "structural bound only",
D34-02/D34-03). Negative controls: `inject_at` over every object path rejects an undeclared key; an `issuer` outside the enum is rejected; a record with
a wrong `evidence_source_class` is rejected; planted cap invention (`maxLength` on a no-exemplar field) makes `cap_problems` non-empty.

### Anti-Patterns to Avoid
- **Importing a provider or either demo1a/demo1b orchestrator from `demo2_*`.** Injection happens in the test/composition layer. Importing `demo1a_repository_evidence_provider` drags in `demo1a_git_reader` and `subprocess`, which fails D35-15.
- **A `pathlib`/`json` fixture reader inside a `demo2_*` module.** Not network-capable, but it is the capability smuggling the zero-argument contract exists to prevent, and it would put a read path into the new pinned layer.
- **Committing the planted `issuer: EMS` control as a file under `tests/fixtures/demo2/`.** The SC2 sweep walks that tree and would fail on its own control. Build the planted fixture in `tmp_path` at test time.
- **Fitting a fixture or schema to pass.** Memory: a synthetic fixture shaped to fit hides real-value failures (Ph 32). The synthetic placeholder must also be refused when it is wrong in each way the check names.
- **Hard-coding `AGREE` or copying `ems_facts` strings into a module.** Read the row as data; test against the design record.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Closed-schema and cap checks | New schema linters | `tests/demo3_schema_checks.py` (`open_object_problems`, `unconstrained_string_pointers`, `name_shape_problems`, `discovery_id_problems`, `cap_problems`, `inject_at`, `dict_node_paths`, `canonical_text`) | Already proven non-vacuous in Phase 34 |
| Import closure and purity | New AST walker | `test_aa4_launcher_purity.import_closure` / `assert_pure` / `_targets` | Proven against nine violator fixtures; `test_the_purity_analyser_is_the_launcher_gates_analyser` guards a pasted copy |
| Schema validation | Hand validators | `jsonschema.Draft202012Validator` | In venv |
| Pure derivation precedent | - | `src/hayes_verify/demo3_support_derivation.py` (typing only) | Template for pure-module tests and SEC-23-01 registration |
| sha256 | Custom | `hashlib.sha256(bytes).hexdigest()` | Same idiom as platform provider |

**Key insight:** every gate here already has a proven helper; the failure mode is not missing machinery but forgetting that a new module is simultaneously
subject to ~8 whole-tree sweeps that were written before it existed.

## Runtime State Inventory

Not a rename/refactor/migration phase. Omitted.

## Common Pitfalls

### Pitfall 1: SEC-23-01 count bump is an edit to an existing assertion
**What goes wrong:** Adding `demo2_*` modules fails `test_the_module_scope_figures_are_the_measured_set` (`len(outside) == 45`) until the literal and the
`new_since_phase_23` set change in the same commit.
**Why it happens:** the tripwire is deliberately a developer-visible stop (Phases 29, 30, 31, 34 each carry a recorded developer selection).
**How to avoid:** see Open Question 2. Minimise to two modules; pre-register both names; append a docstring paragraph dated Phase 35 like Phase 34's.
**Warning signs:** `assert 47 == 45` style failure on the first commit that adds a module.

### Pitfall 2: Observations for the repository class cannot come from a demo2 module
**What goes wrong:** The certified repository provider returns only `{records, missing_paths, read_error, commit_sha}`; blob bytes are consumed inside it and
discarded. Any demo2-side re-read goes through `demo1a_git_reader` and therefore `subprocess`, which D35-15 forbids transitively.
**How to avoid:** Open Question 1. Do not edit the certified provider.

### Pitfall 3: The SC2 sweep and the live-path sweep read the same tree
**What goes wrong:** A fixture or sidecar containing the literal text `KNOWN_TRUE`, `HAYES_HYPOTHETICAL_...`, or `"not_applicable_rule": "x"` fails
`test_no_hayes_ems_value_on_the_live_path` even though it is a placeholder. A planted-control fixture committed into the tree fails the SC2 sweep.
**How to avoid:** placeholder text is plain prose ("synthetic fixture, not an issued record"); planted controls only in `tmp_path`.

### Pitfall 4: Banned-token and outcome-literal collisions in new source
**What goes wrong:** a docstring or constant spelling `live_evaluat`, `applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`
silently reclassifies an AUTH-04 component (caught only by the DEMO-0 regression, which takes ~10 minutes); a status string equal to `UNSUPPORTED`/`PASS`/`FAIL`
makes the routing sweep flag the module. `EVIDENCE_MISSING`, `SOURCE_UNAVAILABLE`, `ACQUISITION_INCOMPLETE` are not outcome members [VERIFIED against
`CONTROL_OUTCOMES = ('PASS','FAIL','UNSUPPORTED','HUMAN_REVIEW_REQUIRED','AUTHORITY_GAP','NOT_APPLICABLE')`], but `UNSUPPORTED_REASON` text in a *non-docstring* constant is not
equal to a member either; only exact equality matters. Words in docstrings are exempt from the outcome sweep but not from the content-token discovery sweep.
**How to avoid:** grep the new files for the five tokens before committing; run `tests/test_demo0_component_discovery.py` (background if long).

### Pitfall 5: `ACQUISITION_INCOMPLETE` is nearly unreachable for the four new classes
**What goes wrong:** every new-class slot has `minimum_count` 1, so "fewer than minimum" collapses to "zero", which is `EVIDENCE_MISSING`. A test that only drives the
count path cannot show INCOMPLETE distinct from MISSING.
**How to avoid:** the seam envelope needs an explicit declared-but-unreadable member (suggest `unreadable_items`, a sequence of strings, the analogue of `missing_paths`).
INCOMPLETE fires when that member is non-empty, including with zero records. Drive INCOMPLETE with a stub seam that reports one unreadable item, and prove distinctness by
a test whose only difference from the MISSING driver is that member. Also add a unit test with `minimum_count=2` and one record to cover the count branch.

### Pitfall 6: Partial `missing_paths` changes meaning versus demo1a
In demo1a a partial gap is a disclosure only (D24-09, "Keep as disclosure") and only all-missing stops (`EVIDENCE_NOTHING_ACQUIRED`). D35-10 makes a reported unreadable item
`ACQUISITION_INCOMPLETE`. Record this as a deliberate divergence in the module docstring and a test; do not claim demo1a parity. Recommend INCOMPLETE keeps its valid records
and carries the unreadable list, so only wrong-class (D35-11) and malformed refusals drop records.

### Pitfall 7: Commit-binding check for the repository class
demo1a's position 5 (`EVIDENCE_REPOSITORY_COMMIT_MISMATCH`, D24-10) is what ties repository evidence to the contracted commit. D35-12 says copy the check chain; dropping it would silently
regress a ruled safety. Recommend keeping it as a repository-class check (class status `SOURCE_UNAVAILABLE`-like refusal or its own code), with its own driver and load-bearing leg. If the planner
drops it, that is a decision to record, not an omission.

### Pitfall 8: Piped pytest exit code, concurrent pytest, basetemp
Project memory: never judge pass/fail from a piped command's exit code; never run two pytest processes in one tree; never pass `--basetemp`; run anything over a minute in the background
(guard denies bare `python`, `nohup`, `&`). The DEMO-0 regression alone takes about 10 minutes.

### Pitfall 9: Verifier and gate blind spots (project memory)
`gsd-verifier` probes values, not missing fields; plan-checker samples threat rows; subset test runs hide mutation-kill regressions; executors substitute `ImportError` for RED. Make per-check disarm
and restore a named hard acceptance condition per chain position, and have the plan name the shard-complete run.

## Code Examples

### Chain walk and disarmable predicate (pattern copied from demo1a, lines 176-194 and 728-736)
```python
# Source: src/hayes_verify/demo1a_evidence_acquisition.py (measured this session)
_CLASS_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (CLASS_STATUS_SOURCE_UNAVAILABLE, "_class_seam_answered"),
    (CLASS_STATUS_WRONG_CLASS_REFUSED, "_every_record_carries_this_class"),
    # ... malformed / marker / unique-id, then INCOMPLETE, then MISSING
)
CLASS_CHECK_CODES: Final[tuple[str, ...]] = tuple(code for code, _p in _CLASS_CHECKS)

namespace = globals()          # monkeypatch.setattr(module, name, _neutralised) is observed
for code, predicate in _CLASS_CHECKS:
    answer = bool(namespace[predicate](class_state))
    ...
```

### Digest recompute that never reads a declared digest (platform-provider idiom)
```python
# Source: src/hayes_verify/demo1a_platform_evidence_provider.py (build_platform_evidence_record)
digest = hashlib.sha256(artifact_bytes).hexdigest()
if digest != supplied_digest:            # supplied_digest is the claim; digest is the measurement
    return refused(DIGEST_MISMATCH)
```

### Import-closure sweep over every `demo2_*` and `demo3_*` module (D35-15)
```python
# Reuse import_closure from tests/test_aa4_launcher_purity.py; it follows only first-party source.
FORBIDDEN = frozenset({"urllib", "http", "socket", "subprocess", "ssl"})
modules = sorted(SRC.glob("demo2_*.py")) + sorted(SRC.glob("demo3_*.py"))
assert modules, "vacuous sweep"
for path in modules:
    tops, dynamic = import_closure(path, f"hayes_verify.{path.stem}")
    assert not (tops & FORBIDDEN), (path.name, tops & FORBIDDEN)
    assert dynamic == []
# Negative control: write a planted module in tmp_path built from fragments ("im" + "port " + "sub" + "process"),
# and a planted module that imports a first-party helper which itself imports subprocess (transitive leg).
```
Consider asserting against the union of this list and `test_aa4_suite_offline._NETWORK_CAPABLE_MODULES` (adds `requests httpx ftplib telnetlib smtplib asyncio importlib`), since the
D35-15 five are a subset of what the project already treats as network-capable.

### Byte-stability pin (SC4)
```python
# Normalise CRLF so an autocrlf checkout does not false-fail; also run the command form in verification.
PINS = {
    "src/hayes_verify/demo1a_evidence_acquisition.py":
        "ecfbd3516a067ac288821b75ae3b12d98ddec11642cf38581b7f5351cdb67492",
    "src/hayes_verify/demo1b_evidence_acquisition.py":
        "03bc36017d3c64c686d43b9e23ad27c8e1c3bc2ed0c8fe1aef49aeec1fb3e771",
}
```
Verification command: `git diff --quiet -- src/hayes_verify/demo1a_evidence_acquisition.py src/hayes_verify/demo1b_evidence_acquisition.py` exits 0 (measured: exits 0 now).
Keep each pin on a line of at most 100 columns and not a lone single-token line over 100.

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| demo1a refuses the whole acquisition at first failure | per-class status map, only run-structural failures refuse the run | D35-09 | Orchestrator result shape differs from demo1a's pinned fourteen-key dict; do not add keys to demo1a/demo1b |
| Records only | Records plus observations beside them | D35-13 / research Fork 10 | Records stay six-field; facts never go in `$defs/evidence_record` |

**Deprecated/outdated:** none relevant.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | `acquisition_method` value `FIXTURE_SUPPLIED_ARTIFACT` and id ranges `EV-2001/3001/4001/5001` are acceptable spellings | Pattern 2 | Cosmetic; planner may rename (Claude's discretion) |
| A2 | Recommended status precedence (unavailable, wrong-class, malformed, incomplete, missing) | Pattern 1 | A different precedence changes which status a mixed-defect envelope gets; D35-10 does not fix an order |
| A3 | Keeping demo1a's commit-binding check in the repository class chain | Pitfall 7 | If dropped silently, a ruled safety (D24-10) regresses in the new layer |
| A4 | Hashing with CRLF normalisation for the byte-stability pin | Code Examples | If the pin is wrong on another checkout, one named test fails loudly; the `git diff --quiet` form is the authoritative SC4 command |
| A5 | EMS-record-like key list for the D35-08 sweep (below) | Validation Architecture | The list is Claude's discretion; a thinner list weakens SC2 |
| A6 | Putting new tests in shard-2 without bumping `collected` passes the partition test | Gates | Verified by arithmetic on current slack and by the Phase 34 precedent; `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` is the check |

## Open Questions (RESOLVED)

1. **Observations for the repository class (D35-13 gap)** — RESOLVED by R35-P2 (`35-PLANNING-RULINGS.md`): digest reference for all six classes.
   - What we know: D35-13 says observations are "populated where content is actually read (the repository and platform providers)". Both providers are certified and unchanged
     (D35-12); neither returns content. The repository provider's reads go through `demo1a_git_reader` (subprocess), which D35-15 forbids in any `demo2_*`/`demo3_*` closure.
     The platform provider reads a fixture JSON with `pathlib`/`json` and discards `response` after hashing.
   - What's unclear: who extracts facts for repository and platform content, and where.
   - Recommendation: define the channel as `observations[evidence_record_id] = {content_sha256, observed}` where the orchestrator always populates `content_sha256` from the record (so
     every record of every class has a digest-bound reference) and `observed` is `null` unless the seam envelope itself carries an `observations` member for that record id. Phase 35 populates only
     the reference for all six classes and records, as a disclosed limit, that repository/platform fact extraction is deferred to Phase 36 (whose collectors may extract where content is available
     without editing certified code). This honours "digest-bound, consumed unchanged" and does not require editing a certified provider. If the developer wants real repository/platform
     facts in Phase 35, that needs a ruling (an edit to a certified provider, or a non-`demo2_*`/`demo3_*` extraction module outside D35-15's namespace).

2. **SEC-23-01 count bump versus D35-16** — RESOLVED by R35-P1 (`35-PLANNING-RULINGS.md`): 45→47, exactly two modules.
   - What we know: the bump is a literal edit of an existing assertion (45 to N) plus an added name in `new_since_phase_23`. Phases 29, 30, 31 and 34 each recorded a developer selection before doing it;
     CONTEXT lists "the SEC-23-01 outside-glob list. Additive only" under integration points and says a pre-registration is required, but D35-16 also says a forced assertion change is a stop.
   - What's unclear: whether the pre-registration in CONTEXT's established patterns counts as already authorised.
   - Recommendation: treat the bump as the routine, pre-registered form (as `e40dd7f0fd`), keep it to exactly two modules, and make it its own task in the same commit as the first module. If the orchestrator
     reads D35-16 strictly, surface it as a single developer question before execution rather than mid-phase.

3. **Where does the demo2 result shape get its run-level provenance?** The fixture-only orchestrator has no `contracted_commit` comparison for the four new classes. Recommend the run-level block carry
   `mode: "FIXTURES_ONLY"`, `schema_version`, `module`, and a class-ordered status map; nothing about commits except the repository class. RESOLVED: adopted as recommended in `35-01-PLAN.md` § Module contract (Claude's discretion).

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | all commands | yes | 3.12.10 | none (bare `python` is denied by the guard hook) |
| pytest | tests | yes | 8.4.2 | - |
| `jsonschema` | schema tests | yes | 4.26.0 | - |
| git | fixture repository, `git diff --quiet` | yes | - | - |
| `../ems` checkout | not required by this phase | not needed | - | design record is read as data (D35-02) |
| network | none | forbidden | - | fixtures only (CLAUDE.md Scope) |

**Missing dependencies with no fallback:** none.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 |
| Config file | repository pytest config (discovery `test_*.py`); `tests/aa4_suite_netblock.py` loaded with `-p` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo2_supplied_artifact_seam.py tests/test_demo2_acquisition_schema.py tests/test_demo2_fixture_sweep.py tests/test_demo2_layer_confinement.py` |
| Orchestrator file | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo2_evidence_acquisition.py` (builds a git fixture repository: run in background if it exceeds a minute) |
| Gate subset after adding a module | `tests/test_demo1a_profile_boundaries.py tests/test_demo3_w1_reach.py tests/test_suite_shard_partition.py tests/test_lint_line_length_regression.py` then `tests/test_demo0_*.py` (long; background) |
| Full suite | three serial shards per `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` (about 40 min each; never unsharded, never concurrent) |

### Phase Requirements to Test Map (names are proposals; planner fixes spellings)
| Req / SC | Behavior | Test Type | Automated Command | File Exists? |
|----------|----------|-----------|-------------------|-------------|
| ACQ-01 / SC1 | service fixture ingested; record is six-field, class `EMS_SERVICE_EVIDENCE`, digest recomputed | unit | `... tests/test_demo2_supplied_artifact_seam.py -k service` | Wave 0 |
| ACQ-01..03 / SC1 | digest mismatch refused (one test per class via parametrize over the 3 classes + EMS) | unit | `test_a_digest_mismatch_is_refused_for_every_supplied_class` | Wave 0 |
| ACQ-01..04 / SC1 | missing or empty `issuer`/`supplied_by`/`original_locator`, issuer outside enum refused | unit | `test_missing_or_empty_provenance_is_refused` | Wave 0 |
| ACQ-01..04 | artifact content never parsed or decoded | unit (AST: no `json`/`decode` use in seam module) + behaviour on non-UTF-8 bytes | `test_the_seam_never_parses_artifact_content` | Wave 0 |
| ACQ-02 / SC1 | disclosure computed from `ems_facts`, `AGREE` for real rows, premise code equals design record | unit | `test_the_authority_disclosure_is_computed_from_the_design_record` | Wave 0 |
| ACQ-02 / D35-03 | DISAGREE branch via pure function with differing strings | unit | `test_the_authority_disclosure_reports_disagree_for_differing_values` | Wave 0 |
| ACQ-02 / SC1 | class never remapped | unit | `test_the_052_seam_never_remaps_the_evidence_class` | Wave 0 |
| D35-04 | all four seams emit the disclosure | unit | `test_every_supplied_seam_carries_the_disclosure` | Wave 0 |
| ACQ-04 / SC2 | sweep over every fixture: no `issuer: EMS`, every 075 fixture marked synthetic, no EMS-record-like keys | sweep | `test_no_fixture_carries_an_ems_issued_record` | Wave 0 |
| ACQ-04 / SC2 | planted `issuer: EMS` fixture (built in `tmp_path`) makes the sweep report it | negative control | `test_the_fixture_sweep_fires_on_a_planted_ems_issued_fixture` | Wave 0 |
| ACQ-04 | EMS seam is the DESIGN-03 form (supplied artifact; no transport, no URL, no callable that takes an argument) | unit + AST | `test_the_ems_seam_takes_only_the_ruled_supplied_artifact_form` (reads `docs/demo3/DESIGN_RULING_RECORD.json` value `SUPPLIED_DIGEST_BOUND_ARTIFACT`) | Wave 0 |
| ACQ-05 / SC3 | SOURCE_UNAVAILABLE (seam raises; seam returns non-dict) | unit | `test_a_seam_that_raises_is_source_unavailable_not_missing` | Wave 0 |
| ACQ-05 / SC3 | ACQUISITION_INCOMPLETE (declared unreadable item with and without records; count below minimum) | unit | `test_an_unreadable_declared_item_is_incomplete_not_missing` | Wave 0 |
| ACQ-05 / SC3 | EVIDENCE_MISSING (clean answer, zero records, nothing declared) | unit | `test_a_clean_empty_answer_is_evidence_missing` | Wave 0 |
| ACQ-05 / SC3 | the three states are pairwise distinct for one otherwise-identical input | unit | `test_unavailable_incomplete_and_missing_are_pairwise_distinct` | Wave 0 |
| ACQ-05 / SC3 / D35-11 | wrong-class record refuses that class only; records dropped; others unaffected; never remapped | unit | `test_a_wrong_class_record_refuses_only_its_own_class` | Wave 0 |
| D35-09 | one unavailable class does not hide another's result; run-structural failures refuse the whole run | unit | `test_one_unavailable_class_never_hides_another` / `test_a_run_structural_failure_refuses_the_whole_run` | Wave 0 |
| D35-12 | existing demo1a repository and platform providers injected unchanged and acquired | integration | `test_the_demo1a_providers_are_injected_as_two_of_six_seams` (uses the `_real_seams` git fixture pattern) | Wave 0 |
| ACQ-05 / SC4 | orchestrator import closure is `__future__`+`typing`; imports no provider or either demo1a/demo1b orchestrator | AST | `test_demo2_orchestrator_import_closure_is_allowlisted`, `test_demo2_orchestrator_does_not_import_demo1_orchestrators_or_providers` | Wave 0 |
| ACQ-05 | every `__call__` is zero-argument | AST/inspect | `test_every_demo2_seam_call_signature_is_zero_argument` (+ planted one-arg `Protocol` control) | Wave 0 |
| D35-15 / SC4 / CR34-05 | transitive no-network sweep over every `demo2_*` and `demo3_*` module | AST | `test_every_demo2_and_demo3_module_closure_is_network_free` (+ planted direct and transitive controls) | Wave 0 |
| SC4 | demo1a and demo1b orchestrators byte-stable | hash + command | `test_the_demo1a_and_demo1b_orchestrators_are_byte_stable`; `git diff --quiet -- <both files>` exits 0 | Wave 0 |
| every chain position | disarm and restore firing leg per position, incl. each run-structural and class position | mutation | `test_the_<code>_check_is_load_bearing` x N (monkeypatch predicate to `_neutralised`; assert follow-on, restore) | Wave 0 |
| every chain | codes derived from the chain; every code value equals its name; every predicate exists | unit | `test_the_declared_demo2_codes_are_derived_from_the_enforced_chain` | Wave 0 |
| D35-14 | output schema closed, tightly constrained, caps cite the measurement, undeclared key rejected at every object level, embedded record equals frozen node | schema | `test_the_acquisition_schema_is_closed_and_tightly_constrained`, `test_the_acquisition_schema_caps_are_pinned_by_measured_values`, `test_every_object_level_rejects_an_undeclared_key`, `test_the_embedded_record_equals_the_frozen_evidence_record` | Wave 0 |
| D35-13 | observations digest-bound: tamper a record's digest or an observation's digest and validation/refusal fires; every record id has an entry | unit + schema | `test_every_record_has_a_digest_bound_observation_reference` | Wave 0 |
| gates | new modules pre-registered; shard assignment; live-path sweep still clean | existing | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`, `tests/test_suite_shard_partition.py`, `tests/test_demo3_w1_reach.py::test_no_hayes_ems_value_on_the_live_path` | exists |
| discovery | no banned token in new source/tests | existing + new | `tests/test_demo0_component_discovery.py` plus `test_no_demo2_file_spells_a_discovery_token` (fragments) | partly Wave 0 |

**Proposed D35-08 EMS-record-like key list (A5):** `scan_run`, `scan_runs`, `scan_id`, `scan_result`, `scan_results`, `findings`, `ems_run_id`, `ems_signature`, `ems_attestation`, `attestation`,
`issued_by_ems`, `ems_issued`. The sweep walks JSON sidecars key-by-key (recursively) and fails on any of these; a planted fixture carrying one proves it fires. Placeholder text bytes are checked for the
synthetic marker, not parsed.

### Sampling Rate
- **Per task commit:** the quick-run command above plus the gate subset after any task that adds a module or test file.
- **Per wave merge:** the quick-run, the orchestrator file, `tests/test_demo0_component_discovery.py`, and all `tests/test_demo3_*.py`.
- **Phase gate:** all three shards green (read pytest's own summary line, not a piped exit code), then `/gsd-verify-work`.

### Wave 0 Gaps
- [ ] `src/hayes_verify/demo2_supplied_artifact_seam.py`, `src/hayes_verify/demo2_evidence_acquisition.py`
- [ ] `tests/demo2_acquisition_builder.py` (schema builder, fixture loaders, constants)
- [ ] `tests/test_demo2_supplied_artifact_seam.py`, `test_demo2_evidence_acquisition.py`, `test_demo2_acquisition_schema.py`, `test_demo2_fixture_sweep.py`, `test_demo2_layer_confinement.py`
- [ ] `tests/fixtures/demo2/{service,organizational,application,ems}/` placeholders
- [ ] `docs/demo3/ACQUISITION_OUTPUT.schema.json`
- [ ] SEC-23-01 bump and shard-2 file assignment in the same commits as the modules/tests they register

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | no credential, no service call (Scope; DESIGN-03 supplied artifact) |
| V3 Session Management | no | - |
| V4 Access Control | no | - |
| V5 Input Validation | yes | closed JSON schema (`additionalProperties: false`), digest recompute, closed `issuer` enum, total predicates |
| V6 Cryptography | yes | `hashlib.sha256` only; never hand-rolled; recompute, never trust a declared digest |
| V10 Malicious Code / V14 Config | yes | no network-capable import (D35-15), zero-argument seams, no filesystem capability in the seam module |

### Known Threat Patterns (CLAUDE.md-compliant: each `mitigate` row names its enforcing check; checks to be created by a task in the same plan)

| Threat | STRIDE | Mitigation and enforcing check |
|---|---|---|
| Artifact bytes swapped after digest recorded | Tampering | mitigate: `test_a_digest_mismatch_is_refused_for_every_supplied_class` (digest recomputed from bytes, declared digest never trusted) |
| Missing or empty provenance accepted | Repudiation | mitigate: `test_missing_or_empty_provenance_is_refused` and the schema's `required == properties` (`test_the_acquisition_schema_is_closed_and_tightly_constrained`) |
| Fabricated EMS-issued record enters a fixture | Spoofing | mitigate: `test_no_fixture_carries_an_ems_issued_record` with planted control `test_the_fixture_sweep_fires_on_a_planted_ems_issued_fixture`; plus `tests/test_demo3_w1_reach.py::test_no_hayes_ems_value_on_the_live_path` over `tests/fixtures/demo2/**/*` |
| Hayes supplies an EMS value | Spoofing | mitigate: the existing live-path sweep above; accept-no-new-risk if the new files add none, enforced by running that test in the phase gate |
| Evidence stamped with another class is accepted or remapped | Spoofing/Tampering | mitigate: `test_a_wrong_class_record_refuses_only_its_own_class`, `test_the_052_seam_never_remaps_the_evidence_class`, and the load-bearing leg for the wrong-class position |
| Unavailable source reported as missing/absent (success-shaped answer) | Repudiation/DoS | mitigate: `test_unavailable_incomplete_and_missing_are_pairwise_distinct` and each state's named test |
| Network or subprocess capability enters the new layer | Elevation of privilege | mitigate: `test_every_demo2_and_demo3_module_closure_is_network_free` with direct and transitive planted controls; `test_every_demo2_seam_call_signature_is_zero_argument` |
| Certified orchestrators modified | Tampering | mitigate: `test_the_demo1a_and_demo1b_orchestrators_are_byte_stable` and `git diff --quiet` exit 0 |
| Disclosure reads a git object or runs a process | Elevation of privilege | mitigate: the same closure sweep (no `subprocess`) and `test_the_authority_disclosure_is_computed_from_the_design_record` (values arrive as arguments) |
| New module reclassifies an AUTH-04 component | Tampering | mitigate: `tests/test_demo0_component_discovery.py` and `test_no_demo2_file_spells_a_discovery_token` |
| New module assigns a per-control outcome | Tampering | mitigate: `tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set` (exemption set unchanged at 9) |
| Planned human decision (SEC-23-01 bump, observations scope) auto-approved | Repudiation | accept only with developer ruling; a `checkpoint:human-verify` is never agent-authored; if not performed, record that it was not performed |
| Fixtures leak credential-shaped text | Information disclosure | mitigate: `tests/test_aa4_suite_credential_sweep.py` in the phase gate |

## Project Constraints (from CLAUDE.md)
- Every `mitigate` row in a plan's threat model must name its enforcing check (test function, schema constraint, or command), or carry `accept` with rationale; a gate a plan describes must be created by a task in that same plan. Check that named tests exist in the tree or are created by a task in the plan.
- `checkpoint:human-verify` is never satisfied by agent-authored text and never auto-approvable; do not infer approval of the remainder of a partial ruling. Never re-rule or "re-verify" the Phase 02 `02-06-SUMMARY.md` § Task 2 ruling.
- Invoke Python only as `./.venv/Scripts/python.exe`; never bare `python` (guard denies it; the sibling worktree shadows `hayes_verify`).
- Protected worktree: never `git clean`, `git reset`, `git stash`, `git checkout --`; never `ruff check --fix`; never repo-wide `ruff check src tests`; lint only files the task edits.
- Scope: no live run, live acquisition, persistence, GitHub App use, workflow dispatch, push, merge, or binding activation; every success criterion checkable by fixture test, code inspection, or written record. The v4.1 DEMO-1B amendment is consumed/expired and does not apply to v5.0.
- Code-review scoping: enumerate the phase surface explicitly; the Tier-3 git-diff fallback returns vendored history. Use absolute paths in verification commands (cwd persists across Bash calls).
- Memory rules that bind this phase: do not edit `.gitignore`; no `--basetemp`; background any pytest over a minute and never run two at once; check `git status` porcelain counts after every executor; always pass explicit `--files` to `gsd-sdk commit`; make planning-doc edits line-neutral; do not rely on `gsd-verifier` for refusal-path questions; executors may substitute ImportError for RED, so require per-check disarm and restore as a named acceptance condition.

## Sources

### Primary (HIGH confidence, read from source this session)
- `src/hayes_verify/demo1a_evidence_acquisition.py`, `demo1a_repository_evidence_provider.py`, `demo1a_platform_evidence_provider.py`, `demo1b_evidence_acquisition.py` (header)
- `tests/test_demo1a_evidence_acquisition.py`, `tests/demo3_schema_checks.py`, `tests/demo3_w1_builder.py`, `tests/test_demo3_w1_reach.py`, `tests/test_demo3_design_ruling_record.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_aa4_suite_offline.py`, `tests/test_suite_shard_partition.py`, `tests/suite_shards.json`, `tests/test_aa4_launcher_purity.py`
- `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`, `docs/demo3/FIELD_LENGTH_MEASUREMENT.json`, `docs/demo3/DESIGN_RULING_RECORD.json`, `schemas/demo1a_assessment_package.schema.json`, `schemas/demo1a_contract_defs.schema.json`
- `src/hayes_verify/demo0_component_discovery.py`, `.planning/phases/24-.../24-CONTEXT.md` (D24-01 banned set), `.planning/phases/34-.../34-REVIEW-DISPOSITION.md`, `34-02-SUMMARY.md`
- `.planning/research/v5.0/ARCHITECTURE.md`; `CLAUDE.md`; git commits `e40dd7f0fd`, `fbb62d04d0`

### Secondary / Tertiary
- None. No web or Context7 lookups were needed; the phase uses only stdlib and in-repo code.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, stdlib plus in-repo helpers, versions measured.
- Architecture: MEDIUM-HIGH, the pattern is copied from certified code; Open Questions 1 and 2 are real.
- Pitfalls: HIGH for the gate collisions (each read from source), MEDIUM for status precedence (a design choice, A2).

**Research date:** 2026-10-05
**Valid until:** until any of the pinned files changes (design record sha256 prefix `275c8f5c`, the two orchestrators' sha256, `suite_shards.json`, SEC-23-01 literal 45); otherwise stable.
