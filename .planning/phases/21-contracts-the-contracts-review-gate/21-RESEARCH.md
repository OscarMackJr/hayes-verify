# Phase 21: Contracts & the Contracts Review Gate - Research

**Researched:** 2026-09-17
**Domain:** JSON Schema contract design (target/profile/package), a fail-closed outcome vocabulary,
a read-only git-ancestry gate, and a blocking human-checkpoint governance record. Pure Python,
`jsonschema`/`referencing`, no network, no live git targets.
**Confidence:** HIGH for schema/validator mechanics and existing precedent (all measured this
session); MEDIUM for the exact reason-code/token-name choices left to Claude's Discretion; LOW
(flagged `[ASSUMED]`) for nothing load-bearing — every claim below is either `[VERIFIED: …]` against
a file read this session and a command run this session, or `[CITED: …]` against a committed
research/planning document.

## Summary

Phase 21 is schema-and-governance work, not runtime work: three new `demo1a_` JSON Schemas, a
decision record, and a blocking checkpoint. Every mechanical piece the plan needs already has a
shipped precedent in this repository — `Draft202012Validator` + `referencing.Registry` for
cross-file `$ref` (`aa4_evidence_contract.py`), `additionalProperties: false` + closed-enum +
`allOf`/`if`/`then` coupling (`aa4_governed_result.schema.json`), a JSON-pointer volatile-field
allowlist with non-vacuous resolution (`demo0_summary.py`), and a four-verb read-only git reader
whose `merge-base` verb already computes ancestry (`demo1a_git_reader.py`). No new dependency is
needed: `jsonschema` 4.26.0 and `referencing` 0.37.0 are already installed
`[VERIFIED: pip install output, this session]`, and `referencing` is a transitive dependency of
`jsonschema>=4.23,<5` — it is not itself pinned in `pyproject.toml`
`[VERIFIED: pyproject.toml:11-14]`.

The one genuinely open technical question this research resolved by measurement, not by asking, is
which named test D21-16's credential-sweep coverage claim should actually target. The test name
**literally** cited in `21-CONTEXT.md` D21-16 —
`tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository` — sweeps a **fixed
thirteen-file allowlist from Phase 1** (`PHASE_FILES_OWNED`, `assert len(PHASE_FILES_OWNED) == 13`)
and will **never** reach a Phase 21 golden-package directory unless that tuple is edited by hand
`[VERIFIED: tests/test_aa4_launcher_purity.py:303-318,356-359]`. The repository-wide sweep that
actually walks `git ls-files` union untracked-not-ignored and would organically reach a new tracked
directory is a **different** test, `tests/test_aa4_suite_credential_sweep.py
::test_no_real_credential_or_key_material_in_the_repository`
`[VERIFIED: tests/test_aa4_suite_credential_sweep.py:1-12,351-386]` — and the project's own research
already recommends exactly this one for exactly this purpose: "a reused/extended
`test_no_real_credential_or_key_material_in_the_repository` run with the new fixture paths named in
its pinned exclusion/surface list" `[CITED: .planning/research/PITFALLS.md:498]`. This is flagged as
an Open Question / plan-checker item below, not silently corrected — the planner must decide whether
to read D21-16's literal test name as the intended enforcing check or as a documentation slip, since
CLAUDE.md's threat-model rule requires the named check to actually exist and actually do what the
prose claims.

**Primary recommendation:** Build the three schemas as `demo1a_` files sharing one `$defs` file
consumed through `aa4_evidence_contract.py`'s registry pattern; write D21-16's coverage test against
`test_aa4_suite_credential_sweep.py`'s `_scanned_surface()`/`_PINNED_EXCLUDED_FILES` machinery (not
the Phase-1 fixed-list test literally named in D21-16); land the golden package fixtures under
`tests/fixtures/demo1a/` (confirmed not gitignored this session); and build D21-12's ancestry check
as a new, small `demo1a_`-namespaced module calling `demo1a_git_reader.is_ancestor` — no widening of
`ALLOWED_GIT_VERBS`.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Target/profile/package schema definition | Contract/Schema layer (`schemas/demo1a_*.json`) | — | Pure JSON Schema, no runtime component owns it |
| Outcome-vocabulary enforcement (RESULT-01..05) | Contract/Schema layer | Validator module (`src/hayes_verify/`) | Schema does the structural work; a thin validator module (Phase 21's own, or reused `aa4_evidence_contract` pattern) exposes it to Python callers |
| Profile-consumption refusal gate (D21-07) | Application logic (`src/hayes_verify/demo1a_*.py`) | Contract/Schema layer | The schema requires the field; a small pure function refuses at call time — same split as `aa4_evidence_contract.py` vs. `wave2d_evidence_record.schema.json` |
| Ancestry check (D21-12) | Application logic + git reader | `demo1a_git_reader.py` (existing) | `is_ancestor`/`merge_base` already exist; Phase 21 adds only the "what counts as a Phase 22-27 path" enumeration and the negative control |
| Decision record (CONTRACT-04) | Documentation / generated record | — | Not runtime-consumed in this phase; consumed by the developer at the checkpoint |
| Checkpoint (CONTRACT-05) | Orchestrator session (never a subagent) | — | CLAUDE.md § Human checkpoints — must be the orchestrator's own `AskUserQuestion`, never relayed |
| Credential-sweep coverage proof (D21-16) | Test layer (`tests/test_aa4_suite_credential_sweep.py`) | — | Existing repository-wide sweep; Phase 21 extends its exclusion/surface accounting, never re-implements scanning |

## User Constraints (from CONTEXT.md)

<user_constraints>

### Locked Decisions

**Already decided, not re-opened** (`.planning/v4.0-MILESTONE-START-RULINGS.md`):
- Contracts come first, with a stop for developer review (Q4).
- All four result rules are hard requirements (Q9).
- Replay is byte-identical canonical JSON except for an exactly pinned, non-vacuous volatile allowlist (Q10).
- Golden packages are tracked and swept under a named test; run output goes under an ignored root (Q11).
- The EMS pin is re-measured and proposed here, and confirmed only by the developer (Q12).
- Profile controls whose authority does not arrive resolve `UNSUPPORTED` or `HUMAN_REVIEW_REQUIRED` (Q3).

**Outcome vocabulary (RESULT-01, RESULT-03, RESULT-04)**
- D21-01: The per-control outcome enum reuses DEMO-0's tokens: `PASS`, `FAIL`, `UNSUPPORTED`,
  `HUMAN_REVIEW_REQUIRED`, `AUTHORITY_GAP`, `NOT_APPLICABLE`. RESULT-01's "`HUMAN_REVIEW`" reads as
  `HUMAN_REVIEW_REQUIRED`. No second spelling. No default branch, proven by a named negative
  control. Reversibility: costly.
- D21-02: `NOT_APPLICABLE` must cite an EMS applicability rule source (APPLIC-03's citation shape);
  the schema rejects an uncited one. Unresolved/unknown applicability can never yield it (APPLIC-02).
  Phase 21 ships the schema half only.
- D21-03: Missing and conflicting evidence authority are one outcome, `AUTHORITY_GAP`, with a
  required closed reason code distinguishing at least missing from disagreeing sources (DEMO-0's
  `EVIDENCE_AUTHORITY_SOURCES_DISAGREE` pattern). Exact reason-code list is planner discretion.
  `AUTHORITY_GAP` stays distinct from `FAIL`, `UNSUPPORTED`, `HUMAN_REVIEW_REQUIRED`.
- D21-04: The run-level terminal status is its own closed enum with a dedicated no-control-resolved
  value (illustrative name `NO_CONTROL_RESOLVED`), required via conditional `allOf`/`if-then` over
  per-state counts whenever zero controls resolve. Never success-shaped (no PASS/SUCCESS/OK/COMPLETE
  token), asserted by a named test. "Resolved" = `PASS`, `FAIL`, or `NOT_APPLICABLE` — defined in the
  schema description and pinned by a test. Exact token names are planner discretion.

**Contract linkage (CONTRACT-01..03)**
- D21-05: The assessment package embeds an exact copy of the target contract and approved profile it
  ran under, plus a canonical-JSON sha256 digest of each. A named negative control proves a tampered
  embedded copy fails its digest check. The canonicalisation must be the same one Q10's replay
  comparison uses — one canonical-JSON definition, not two.
- D21-06: Three schema files (`schemas/demo1a_target_contract.schema.json`,
  `schemas/demo1a_supported_control_profile.schema.json`,
  `schemas/demo1a_assessment_package.schema.json`) share one common `$defs` schema (name is planner
  discretion, `demo1a_` prefix) via `$ref`, holding the outcome enum, the 40-hex SHA pattern, and the
  citation shapes. Validation uses `jsonschema.Draft202012Validator` with a `referencing.Registry`,
  following `src/hayes_verify/aa4_evidence_contract.py`'s call shape. Every schema has
  `additionalProperties: false` at every object level, with a negative control.
- D21-07: "A profile without an approval record cannot be consumed" (CONTRACT-02) is enforced twice:
  (1) the profile schema requires the approval block; (2) a minimal profile-consumption gate refuses
  with a named reason code when the approval block is absent or malformed. Each has its own negative
  control. Phase 21 ships only the refusal gate — not real profile loading (Phase 23).
- D21-08: The approval block must cite a committed ruling record by path and commit. A named test
  checks that record exists at that commit and contains a ruling section. Free-text approver fields
  alone do not satisfy the schema. Fixture profiles carry an explicit fixture-approval marker the
  consumption gate can never accept as real approval, proven by a named negative control.
  Reversibility: costly.

**Review checkpoint shape (CONTRACT-05, success criterion 5)**
- D21-09: One blocking checkpoint at the end of the phase, presenting the three contracts, the
  result-rule negative controls with observed RED evidence, the decision record, and the 289
  judgements. Each item is its own separate `AskUserQuestion` item, ruled and recorded verbatim in a
  committed checkpoint record before any tracking write. `checkpoint:human-verify gate="blocking"`,
  never auto-approvable, never satisfied by agent-authored text. An executor that reaches it halts,
  never rules (the 20-12 precedent). The orchestrator asks it itself, never through a subagent.
- D21-10: The 289 judgements are reviewed in tiers — read in full: all 41 `adapt` and all 12
  `blocked-pending-authority` rows; grouped summary: the 225 `reference-only` and 11 `not-relevant`
  rows, with a way to flag any individual row. The ruling states exactly which rows it covers.
  `judgement_review_state` is a schema `const`, not flipped by this phase unless the planner
  surfaces that question to the developer at the checkpoint; never flipped by inference.
- D21-11: A partial rejection or amendment triggers in-phase revision and a re-ask, revising only the
  rejected parts. Approved parts stay approved and are not re-asked. Phase 22 does not begin until
  every part is approved.
- D21-12: "Predates the ruling" is measured by git ancestry (`git merge-base --is-ancestor`), not
  timestamps. Every commit touching a Phase 22-27 path must have the ruling-record commit as an
  ancestor. Runs through `demo1a_git_reader`'s existing allowed verbs (`merge-base` already present),
  with a negative control planting a pre-ruling commit on a throwaway baseline. The planner must
  concretely define "a Phase 22-27 path": phase directories plus the artifact paths those phases will
  create.

**Decision-record latitude (CONTRACT-04)**
- D21-13: Each decision-record item lists real alternatives, measured facts, and exactly one
  recommendation labelled as the agent's. The developer picks at the checkpoint; contracts are
  drafted against the recommendation. If the developer picks otherwise, D21-11 applies. No item left
  with a value chosen by default.
- D21-14: The EMS pin is "measure fresh, disclose all" — re-measure `../ems` HEAD, branch, exact-tag
  status, dirty-path count during planning or execution; propose the exact 40-hex HEAD; also list
  "request a tagged release from EMS governance" as an alternative. Never propose working-tree or
  candidate state as authority. Context-only figures from discussion time: HEAD `62a8955`
  (`62a8955dc28d9458cd1167fad314926e057c31fc`), branch `feature/ems-aa3-archive-applicability-
  authority`, no exact tag, 116 dirty paths. The executor must re-measure rather than copy these.
- D21-15: The decision record carries a sixth item, origin/main reuse for the contracts — which of
  Phase 20's 41 `adapt` rows (e.g. onboarding schemas) the three contract schemas draw on, and how.
  Adoption is shape-level only, with provenance per D20-11/D20-12, no code copied in this phase. The
  12 `blocked-pending-authority` rows cannot be proposed for adoption.
- D21-16: Phase 21 proves the credential sweep reaches the proposed golden package location. A named
  test asserts the sweep (`tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository`)
  covers the proposed golden directory, with a planted-marker negative control. Uses a schema-valid
  fixture package, never a real run. If the developer rules a different location, the test is revised
  under D21-11. Beware: an in-repo non-ignored `--basetemp` trips this sweep; check `.gitignore`
  before any governed full-suite run.

### Claude's Discretion

- The exact run-status token names and the exact `AUTHORITY_GAP` reason-code list, within D21-03 and
  D21-04.
- The name of the common `$defs` schema file, and the internal `$defs` layout.
- The run-identity format, as long as CONTRACT-03's "run identity distinct from target identity" is
  enforced by a named negative control.
- The evidence-source class vocabulary shape in the profile schema — values are Phase 23's; Phase 21
  fixes only the shape and that it is a closed set.
- The plan and wave split.

### Deferred Ideas (OUT OF SCOPE)

None. The discussion stayed within phase scope. Explicitly not in this phase: choosing the EMS pin,
fixture marker, volatile allowlist, package locations, Wave 2D bundle reference, or origin/main
adoption (the record proposes, only the developer's ruling at the checkpoint chooses); applicability
resolution (Phase 22); the profile's actual control contents and approval gate (Phase 23); target
resolution/acquisition (Phase 24); collectors/evaluators (Phase 25); the package writer and entry
point (Phase 26); copying any `origin/main` code; any live access, real run, or naming/contacting a
target; re-ruling start rulings Q1-Q15, D20-19, D20-20, or the 2026-09-17 rulings on `20-UAT.md`
item 2.

</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| CONTRACT-01 | Target-contract schema binds identity to exact 40-hex SHA, rejects branch/tag/short SHA, each constraint has an observed negative control | Pattern precedent: `aa4_ctrl039_target_binding.schema.json`'s `immutable_repository_revision` field (`^[0-9a-f]{40}$`); common `$defs`/`commit_sha` precedent in `demo1a_reconciliation_record.schema.json:126` (`^[0-9a-f]{40}$`, reused via `$ref`) |
| CONTRACT-02 | Versioned supported-control profile schema: EMS pin, control IDs/versions, evidence-source classes, collector/evaluator binding, unsupported/human-review behaviour, dated approval record; unconsumable without approval | D21-07/D21-08 decisions; approval-citation-by-path-and-commit pattern is new to this phase — no direct precedent, modelled on the checkpoint-record-citation discipline CLAUDE.md § Human checkpoints already requires |
| CONTRACT-03 | Assessment-package schema: run manifest, target/authority bindings, evidence records, per-control results w/ rationale+provenance, unresolved/human-review conditions, known limitations; run identity distinct from target identity | `aa4_governed_result.schema.json`'s `$defs/provenance` (five-key shape) and `demo1a_reconciliation_record.schema.json`'s `$defs/citation` are the closest shipped analogues for provenance/citation sub-shapes |
| CONTRACT-04 | Decision record proposes EMS pin, fixture marker, volatile allowlist, golden/ignored locations+sweep coverage, Wave 2D bundle reference — defaults none | `../ems` re-measured this session: HEAD `62a8955dc28d9458cd1167fad314926e057c31fc`, branch `feature/ems-aa3-archive-applicability-authority`, no exact tag, 116 dirty paths — unchanged from discussion-time figures `[VERIFIED: git commands, this session]`; `.gitignore` re-measured this session confirming `evidence/demo1a_runs/`, `evidence/aa4_runs/`, `generated/demo1a/`, `.pytest-temp/` ignored and `tests/fixtures/demo1a/` NOT ignored `[VERIFIED: git check-ignore, this session]` |
| CONTRACT-05 | Blocking human checkpoint over all of the above; never auto-approved; agent cannot rule | CLAUDE.md § Human checkpoints; `20-12-SUMMARY.md`/`20-UAT.md` precedent (the developer's own `AskUserQuestion`, orchestrator-only, verbatim record) |
| RESULT-01 | Closed per-control outcome enum, no default branch, schema + named negative control | `demo0_control_support_matrix.schema.json`'s `machine_support_state` closed `enum` + `allOf`/`if`/`then` coupling is the direct shape precedent; `aa4_governed_result.schema.json`'s `state` enum + `allOf` coupling is the second |
| RESULT-02 | Reject evaluated PASS/FAIL citing zero evidence records | New construct — no exact shipped precedent; model as `allOf`/`if`(`outcome` in `[PASS,FAIL]`)/`then`(`evidence_citations` `minItems: 1`), same idiom `demo0_control_support_matrix.schema.json`'s `condition_result.evidence` (`minItems: 1`) already uses |
| RESULT-03 | Distinct, never-success-shaped, no-resolution terminal status, proven by named test | `demo0_summary.schema.json`'s `DEMO_0_STATUS`/`BLOCKING_REASON` `allOf`/`if`/`then` pairing is the direct run-level-status precedent |
| RESULT-04 | Distinct authority-gap outcome, separate from FAIL/UNSUPPORTED/HUMAN_REVIEW | D21-03; DEMO-0's `AUTHORITY_GAP` token already exists in `machine_support_state` enum (`demo0_control_support_matrix.schema.json:114-135`) — reused, not reinvented |
| RESULT-05 | No aggregate score/grade/percentage field, proven by negative control | `demo0_summary.schema.json` and `aa4_governed_result.schema.json` both already omit any such field at `additionalProperties:false` — the pattern to inherit is "never add the field," proven by a negative-control fixture that adds one and is rejected |

</phase_requirements>

## Standard Stack

### Core

| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| jsonschema | 4.26.0 (installed) `[VERIFIED: pip, this session]`, pinned `>=4.23,<5` `[VERIFIED: pyproject.toml:11-14]` | `Draft202012Validator` for all three new schemas | Already the sole schema-validation library in the codebase; every existing `demo0_*`/`demo1a_*`/`aa4_*` schema uses it |
| referencing | 0.37.0 (installed) `[VERIFIED: pip, this session]`, transitive (not directly pinned) | `Registry`/`Resource` for cross-file `$ref` resolution (D21-06) | `aa4_evidence_contract.py`'s `build_registry()` is the exact, shipped, tested call shape to copy |

No new dependency is required. `pyproject.toml` must remain byte-unchanged for this phase (CERTIFY-03
downstream; also D-01 precedent already forbids editing it for a schema-loader module).

### Supporting

None. This phase writes JSON Schema files, small pure Python validator/gate modules, and Markdown
governance records — no additional runtime library is implicated.

### Alternatives Considered

| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| `jsonschema` + `referencing`'s explicit `Registry` | `jsonschema.RefResolver` (legacy) | Deprecated upstream and already measured to raise `_WrappedReferencingError` for well-formed records when a registry is omitted (`aa4_evidence_contract.py:28-34`) — do not use |
| Hand-rolled cross-file `$ref` (manual dict merge before validation) | `referencing.Registry` | Duplicates a solved, tested problem; `aa4_evidence_contract.py`'s own docstring documents exactly this trap |

**Installation:** none — no `pip install` step; dependencies already present and pinned.

## Package Legitimacy Audit

Not applicable. This phase installs no new package; `jsonschema` and `referencing` are already
installed, already pinned in `pyproject.toml`, and `pyproject.toml` must not be touched. Skipping the
Package Legitimacy Gate protocol accordingly — there is no install to audit.

## Architecture Patterns

### System Architecture Diagram

```
 Contracts decision record (CONTRACT-04)
   |  proposes: EMS pin, fixture marker, volatile allowlist,
   |            golden/ignored locations, Wave2D bundle Q, origin/main reuse Q
   v
 Three JSON Schemas (schemas/demo1a_*.schema.json)          Common $defs schema
   target_contract  --------\                                (demo1a_ prefix,
   supported_control_profile-+---- $ref -------------------->  outcome enum,
   assessment_package -------/                                 40-hex SHA, citation)
   |         |            |
   |         |            +--> RESULT-01..05 enforced by construction
   |         |                 (allOf/if-then; additionalProperties:false)
   |         +--> D21-07 profile-consumption refusal gate (new pure fn)
   |         +--> D21-08 approval-record-citation check (new pure fn)
   +--> D21-05 embedded-copy + canonical-JSON sha256 digest check (new pure fn)

 Negative controls (per constraint, observed RED first)
   |
   v
 D21-12 ancestry gate                    D21-16 credential-sweep coverage proof
   demo1a_git_reader.is_ancestor()  -->    test_aa4_suite_credential_sweep.py's
   (existing 4-verb reader,                _scanned_surface()/_PINNED_EXCLUDED_FILES
    merge-base already allowed)            (existing repo-wide sweep, extended)
   |
   v
 Blocking checkpoint (CONTRACT-05, D21-09..D21-11)
   orchestrator's own AskUserQuestion, per-item ruling,
   committed verbatim BEFORE any tracking write
   |
   v
 Phase 22+ gated: every commit touching a Phase 22-27 path
 must have the ruling-record commit as a git ancestor (D21-12)
```

### Recommended Project Structure

```
schemas/
├── demo1a_target_contract.schema.json              # CONTRACT-01
├── demo1a_supported_control_profile.schema.json     # CONTRACT-02
├── demo1a_assessment_package.schema.json            # CONTRACT-03
├── demo1a_contract_defs.schema.json                 # D21-06 shared $defs (name is discretion)
src/hayes_verify/
├── demo1a_contracts.py                              # validators (Draft202012Validator+Registry,
│                                                     #   modelled on aa4_evidence_contract.py)
├── demo1a_profile_consumption_gate.py                # D21-07/D21-08 refusal gate (pure)
├── demo1a_checkpoint_ancestry.py                     # D21-12 (calls demo1a_git_reader.is_ancestor)
tests/
├── test_demo1a_target_contract_schema.py
├── test_demo1a_supported_control_profile_schema.py
├── test_demo1a_assessment_package_schema.py
├── test_demo1a_result_rules.py                       # RESULT-01..05 negative controls, one file
│                                                      #   or split per rule — planner discretion
├── test_demo1a_profile_consumption_gate.py
├── test_demo1a_checkpoint_ancestry.py
tests/fixtures/demo1a/
├── golden/<scenario>/package.json                    # tracked, non-ignored (confirmed this session)
.planning/phases/21-contracts-the-contracts-review-gate/
├── 21-DECISION-RECORD.md (or .json)                  # CONTRACT-04
├── 21-CHECKPOINT-CONTRACTS-REVIEW.md                 # CONTRACT-05 verbatim ruling record (D21-08's
│                                                      #   own citation target)
```

### Pattern 1: Draft202012Validator + referencing.Registry for cross-file `$ref` (D21-06)

**What:** Load the shared `$defs` schema and each of the three contract schemas fresh from disk,
bind them into a `Registry`, and validate with `Draft202012Validator(schema, registry=registry)`.

**When to use:** Any of the three new schemas that `$ref`s the common `$defs` file.

**Example (measured call shape):**
```python
# Source: src/hayes_verify/aa4_evidence_contract.py:130-146,149-159 [VERIFIED, read this session]
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

def build_registry() -> Registry:
    defs_schema = _load_schema(CONTRACT_DEFS_SCHEMA_NAME)
    target_schema = _load_schema(TARGET_CONTRACT_SCHEMA_NAME)
    return Registry().with_resources(
        [
            (CONTRACT_DEFS_SCHEMA_NAME, Resource.from_contents(defs_schema)),
            (TARGET_CONTRACT_SCHEMA_NAME, Resource.from_contents(target_schema)),
        ]
    )

def target_contract_errors(record: dict) -> list[str]:
    schema = _load_schema(TARGET_CONTRACT_SCHEMA_NAME)
    registry = build_registry()
    validator = Draft202012Validator(schema, registry=registry)
    return sorted(error.message for error in validator.iter_errors(record))
```
**Critical trap, measured and documented in the source:** `Draft202012Validator(schema).validate(record)`
with **no** `registry=` argument raises `_WrappedReferencingError: Unresolvable` for **any** record
that reaches a `$ref`'d key at all — including a well-formed one — while a record **missing** that
key validates cleanly under the same broken construction. A negative test of the form "a record
missing the referenced key is rejected" therefore silently passes against a validator that is
structurally broken for every well-formed record `[VERIFIED: src/hayes_verify/aa4_evidence_contract.py:28-34]`.
Always pass `registry=` explicitly; never rely on the no-registry constructor path in this phase.

### Pattern 2: Closed-enum outcome coupled by `allOf`/`if`/`then` (RESULT-01, RESULT-03, RESULT-04)

**What:** A closed `enum` for the outcome token, with structural rules ("PASS/FAIL requires
`evidence_citations`", "`NOT_APPLICABLE` requires an applicability citation", "zero resolved requires
the no-resolution status") expressed as `allOf` blocks with `if`/`then`, never in prose alone.

**Example (measured shape, DEMO-0 precedent):**
```json
// Source: schemas/demo0_summary.schema.json:90-124 [VERIFIED, read this session]
"allOf": [
  {
    "if": { "required": ["DEMO_0_STATUS"], "properties": { "DEMO_0_STATUS": { "const": "READY_FOR_SPECIFICATION" } } },
    "then": { "properties": { "BLOCKING_REASON": { "type": "null" } } }
  },
  {
    "if": { "required": ["DEMO_0_STATUS"], "properties": { "DEMO_0_STATUS": { "const": "BLOCKED" } } },
    "then": { "properties": { "BLOCKING_REASON": { "type": "string", "enum": [ /* closed reason list */ ] } } }
  }
]
```
The outcome enum itself (D21-01's six tokens) already exists verbatim as `machine_support_state`'s
sibling concept in `demo0_control_support_matrix.schema.json:337-349`
(`AUTHORITY_GAP, UNSUPPORTED, ..., HUMAN_REVIEW_REQUIRED, ...`) — quoted:
```
"machine_support_state": {
  "enum": [
    "AUTHORITY_GAP", "UNSUPPORTED", "EVALUATOR_GAP", "COLLECTOR_GAP",
    "RUNTIME_ROUTE_GAP", "DETECTOR_QUALITY_GAP", "HUMAN_REVIEW_REQUIRED",
    "PARTIAL", "MACHINE_READY"
  ]
}
```
`[VERIFIED: schemas/demo0_control_support_matrix.schema.json:337-349]`. D21-01's enum is a
**different, smaller** set (`PASS, FAIL, UNSUPPORTED, HUMAN_REVIEW_REQUIRED, AUTHORITY_GAP,
NOT_APPLICABLE`) — reusing the *tokens* `AUTHORITY_GAP`, `UNSUPPORTED`, `HUMAN_REVIEW_REQUIRED`
verbatim per D21-01, not the whole DEMO-0 enum.

### Pattern 3: JSON-pointer volatile-field allowlist with non-vacuous resolution (D21-05's canonical-JSON note, decision-record item)

**What:** A `frozenset` of RFC-6901 JSON pointers naming exactly the fields excluded from a
byte-identity comparison, with a strip function that **raises** if any pointer fails to resolve
(never a silent no-op on a stale entry).

**Example (measured shape):**
```python
# Source: src/hayes_verify/demo0_summary.py:1554-1601 [VERIFIED, read this session]
VOLATILE_FIELD_POINTERS: Final[frozenset[str]] = frozenset({
    "/reconciliation_evidence/built_at_utc",
    "/ems_dirty_path_count",
    # ...
})

def strip_volatile_fields(record: dict, pointers=VOLATILE_FIELD_POINTERS) -> dict:
    stripped = copy.deepcopy(record)
    for pointer in pointers:
        try:
            _delete_json_pointer(stripped, pointer)
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            raise Demo0SummaryInvalidError(
                f"strip_volatile_fields: pointer does not resolve: {pointer!r}: {exc}"
            ) from exc
    return stripped
```
This is the precedent the decision record's volatile-allowlist proposal item should point to and the
shape any later phase's replay test should reuse — Phase 21 itself does not need to build the replay
test (that is Phase 26/PACKAGE-03's job), only to **propose** the allowlist shape in the decision
record per D21-13.

### Pattern 4: Read-only git ancestry check (D21-12)

**What:** `merge-base --is-ancestor` through the existing four-verb reader.

**Example (measured, existing, no widening needed):**
```python
# Source: src/hayes_verify/demo1a_git_reader.py:561-581 [VERIFIED, read this session]
def is_ancestor(ancestor: str, descendant: str, *, repository_root: Path) -> bool:
    """`merge-base --is-ancestor`: return code 0 is true, 1 is false, anything else raises."""
    _require_object_name(ancestor)
    _require_object_name(descendant)
    returncode, _out, stderr = _run_git(
        "merge-base", "--is-ancestor", ancestor, descendant, repository_root=repository_root,
    )
    if returncode == 0:
        return True
    if returncode == 1:
        return False
    raise GitReadError(...)
```
`ALLOWED_GIT_VERBS` is already `{"cat-file", "rev-parse", "for-each-ref", "merge-base"}`
`[VERIFIED: src/hayes_verify/demo1a_git_reader.py:102-104]` — D21-12 needs **no widening**. The new
work is: (a) resolve the SHA of every commit touching each enumerated Phase 22-27 path (this needs
either `rev-parse` on a pathspec-free walk, or a small extension reusing `diff_tree_blobs`/`walk_blobs`
already in this module — a fifth verb such as `log --follow` is **not** needed and must not be added
without a fresh developer ruling per this module's own docstring), and (b) define concretely what "a
Phase 22-27 path" means (phase directories `.planning/phases/22-*` through `.planning/phases/27-*`,
plus the artifact paths those phases are expected to create — `schemas/demo1a_*` files Phase 22+
would add, `src/hayes_verify/demo1a_*` modules Phase 22+ would add, and any `tests/test_demo1a_*.py`
files Phase 22+ would add). The negative control plants a pre-ruling commit on a **throwaway
baseline**, mirroring `test_demo1a_readonly_proof.py`'s own "the strong layer holds on a throwaway
baseline" pattern already proven in Phase 20 `[CITED: REQUIREMENTS.md RECON-02 derivation]`.

### Anti-Patterns to Avoid

- **A second canonical-JSON serializer.** Two shipped forms already exist and disagree:
  `aa4_run_record_sink.serialize_record` uses `json.dumps(record, indent=2, sort_keys=True)` + one
  trailing newline `[VERIFIED: src/hayes_verify/aa4_run_record_sink.py:101-109]`, while
  `demo1a_reconciliation.write_record` uses `json.dump(record, handle, indent=2, sort_keys=False,
  ensure_ascii=False)` + `"\n"` `[VERIFIED: src/hayes_verify/demo1a_reconciliation.py:1791-1793]`.
  D21-05 requires **one** canonical-JSON definition, not two. This is a genuine open technical
  question the decision record (or the schema/module docstring) must settle explicitly — see Open
  Questions below; do not let Phase 21 silently inherit whichever one a copy-pasted snippet happens
  to use.
- **Widening `ALLOWED_GIT_VERBS`** to measure `../ems` dirty-path count. `git status --porcelain` is
  **not** in the four-verb allowlist and this module's own docstring requires "a fresh developer
  ruling" before adding a fifth verb `[VERIFIED: src/hayes_verify/demo1a_git_reader.py:34-40]`. The
  re-measurement in this research was done via a **direct, ungated `git status --porcelain` shell
  call from the research/planning session**, exactly as Phase 20's git-reader docstring anticipates
  ("Test code may shell out to one for a cross-check") — this must stay a planning-time/decision-
  record measurement, never a call from shipped `src/` code.
- **Modifying `tests/test_aa4_launcher_purity.py`'s `PHASE_FILES_OWNED` tuple** to "make" D21-16's
  sweep reach the golden directory. That file is Phase 1's own closed surface (`assert len(...) == 13`,
  `existing == set(PHASE_FILES_OWNED)`); editing it to add unrelated Phase 21 paths would violate its
  own non-vacuity contract and does not match what the sweep is designed to do. Target
  `test_aa4_suite_credential_sweep.py` instead (see Open Questions).
- **Re-implementing the credential-sweep regex.** `_KEY_MATERIAL_PATTERNS`/`TOKEN_PATTERN`/
  `PEM_PATTERN`/`FINE_GRAINED_PATTERN` already exist, tuned across five widening rounds (D5-11
  through WR-G09) `[VERIFIED: tests/test_aa4_suite_credential_sweep.py:1-127]`. Any new Phase 21
  fixture-secret control should call the existing `_is_offender`/`_scan_matches` predicates, never a
  parallel regex.
- **Using `read_text()` on any fixture-package byte content the digest check touches.** Windows
  `core.autocrlf` can silently rewrite line endings on checkout; use `read_bytes()` for anything a
  sha256 digest is computed over (D21-05), matching the project's own established caution
  `[CITED: .planning/research/PITFALLS.md:108-149, Pitfall 3]`.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Cross-file JSON Schema `$ref` resolution | A manual dict-merge of `$defs` before validation | `referencing.Registry` + `Draft202012Validator(schema, registry=registry)` | Already solved and tested in `aa4_evidence_contract.py`; the no-registry path is a measured trap that raises for every well-formed record |
| Git ancestry / "does X predate Y" | A custom commit-walk in Python parsing `git log` | `demo1a_git_reader.is_ancestor` (`merge-base --is-ancestor`) | Already exists, already hardened (env rebuild, `-c` config overrides, `--no-optional-locks`), already in the allowlist |
| Repository-wide secret/credential scanning | A new regex sweep scoped to the golden-package directory only | Extend `test_aa4_suite_credential_sweep.py`'s existing `_scanned_surface()`/`_PINNED_EXCLUDED_FILES` accounting | Five rounds of hardening already went into the shared patterns (D5-11..WR-G09); a narrower parallel sweep would regress all of that tuning for the new directory |
| Canonical JSON serialization | A third bespoke `json.dumps(...)` call site with its own kwargs | Pick and cite exactly one of the two existing forms (`aa4_run_record_sink.serialize_record`'s `sort_keys=True` form is the stronger "canonical" candidate — see Open Questions) | D21-05 explicitly requires one definition, not two; a third invents a third |

**Key insight:** Every mechanical building block Phase 21 needs (validator+registry, ancestry check,
credential sweep, volatile-field stripping) is already shipped and tested somewhere in this
repository. The actual work of this phase is schema *design* (getting RESULT-01..05 encoded as
structural `allOf`/`if`/`then` rules rather than prose) and governance *process* (the decision record
and the checkpoint), not new infrastructure.

## Common Pitfalls

### Pitfall 1: D21-16's named test does not do what its name suggests

**What goes wrong:** A plan task writes "extend `test_no_key_material_in_repository` to cover the
golden directory" and either (a) edits `PHASE_FILES_OWNED` — which fails that test's own
`assert len(PHASE_FILES_OWNED) == 13` and existence/set-equality assertions and is a change to a
closed Phase 1 surface — or (b) adds a new test with a similar name that the plan-checker cannot
distinguish from the CONTEXT-cited one, so the CLAUDE.md-required "named enforcing check" citation in
the threat register points at a check that doesn't cover what the prose claims.

**Why it happens:** `21-CONTEXT.md` D21-16 names
`tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository` verbatim as the sweep to
extend, but that test's own docstring says it "sweeps the thirteen phase files this plan can itself
guarantee are on disk" and explicitly says it "advances TEST-03 **ahead of** Phase 5's repository-wide
sweep" `[VERIFIED: tests/test_aa4_launcher_purity.py:342-350]` — i.e., it was **superseded** for
repository-wide coverage by `test_aa4_suite_credential_sweep.py`, which this project's own research
already names for exactly this job: "a reused/extended
`test_no_real_credential_or_key_material_in_the_repository` run with the new fixture paths named in
its pinned exclusion/surface list" `[CITED: .planning/research/PITFALLS.md:487-499]`.

**How to avoid:** Design D21-16's coverage test against
`tests/test_aa4_suite_credential_sweep.py`'s `_scanned_surface()` (the `git ls-files` union
untracked-not-ignored derivation) and its `_PINNED_EXCLUDED_FILES`/`_PINNED_UNREADABLE_PATHS`
equality-based accounting: assert every file under the proposed golden directory appears in
`_scanned_surface()` and is neither excluded nor skipped, then plant a marker (a synthetic offender
string, same technique as `test_the_sweep_reports_every_token_prefix_written_to_a_temp_path`) inside
a fixture file under that directory and assert `test_no_real_credential_or_key_material_in_the_
repository`'s underlying predicate (`_is_offender`) would catch it. Surface the literal-name
discrepancy to the plan-checker and, if load-bearing, to the checkpoint itself — do not silently
"fix" a locked D21-16 decision without flagging it, per this repo's own re-opening discipline.

**Warning signs:** A plan task diff touching `PHASE_FILES_OWNED`; a threat-register row citing
`test_no_key_material_in_repository` as the enforcing check for a golden-directory claim with no
`test_aa4_suite_credential_sweep.py` involvement anywhere in the same plan.

### Pitfall 2: Two canonical-JSON serializers silently coexist

**What goes wrong:** D21-05's digest check (or a later phase's replay test) computes a sha256 over
`json.dumps(x, sort_keys=True)` bytes for the embedded target contract, while the package writer (a
later phase, but its shape is fixed here) serializes the outer package with `sort_keys=False` — the
two are self-consistent individually but "one canonical-JSON definition" is violated the moment
anything hashes across the boundary, or a human diffs the two forms and sees a spurious difference in
key order.

**Why it happens:** Both forms are already shipped and both are locally correct for their own module
— `aa4_run_record_sink.serialize_record` (sort_keys=True, `[VERIFIED: aa4_run_record_sink.py:101-
109]`) predates `demo1a_reconciliation.write_record` (sort_keys=False, `[VERIFIED: demo1a_
reconciliation.py:1791-1793]`), and nothing in the tree enforces they agree because they have never
needed to interoperate until D21-05.

**How to avoid:** The contracts decision record (or, if genuinely structural, a schema/module
docstring) must name exactly one canonicalisation and cite which existing module it matches. The
`sort_keys=True` form is the stronger "canonical JSON" candidate (canonicalization conventionally
implies deterministic key order) and is already labelled "this repository's established determinism
idiom" citing `pilots/github_collectors.py:66,78`
`[VERIFIED: aa4_run_record_sink.py:107-108, direct quote]`. Recommend adopting that form and citing it
from the new `demo1a_` module(s) this phase writes, rather than inventing a third.

**Warning signs:** A new `demo1a_*.py` module in this phase calling `json.dumps`/`json.dump` with
neither `sort_keys=True` nor an explicit citation of which existing serializer it matches.

### Pitfall 3: `../ems` dirty-path count needs a verb the reader doesn't have

**What goes wrong:** A task tries to call `demo1a_git_reader` for the `../ems` dirty-path count and
either widens `ALLOWED_GIT_VERBS` to include `status` (a threat-register change requiring a fresh
developer ruling per the module's own docstring), or silently shells out to `git status` from a
shipped `src/` module without going through the reader's hardening at all (losing the env-rebuild and
`-c` config-override protections).

**Why it happens:** `demo1a_git_reader.py`'s allowlist is `{cat-file, rev-parse, for-each-ref,
merge-base}` and its docstring is explicit: "No shipped module computes a blob id from local bytes...
The developer ruled against it... No such helper module exists in shipped code... **Test code may
shell out to one for a cross-check**, exactly as the Phase 19 byte-unchanged tests already shell out
to read-only git" `[VERIFIED: src/hayes_verify/demo1a_git_reader.py:34-40]`. `git status` for a dirty
count is the same shape of problem one level up.

**How to avoid:** Treat the `../ems` HEAD/branch/tag/dirty-count measurement exactly as Phase 20 and
this research session treated it — a **planning-time or decision-record-generation-time** shell
command (not shipped `src/` code, and not something Phase 21's runtime validators ever call), whose
output is written into the decision record as a disclosed, re-measured fact. This session's own
re-measurement (below) is the concrete pattern: `git -C ../ems rev-parse HEAD`,
`git -C ../ems rev-parse --abbrev-ref HEAD`, `git -C ../ems describe --tags --exact-match`,
`git -C ../ems status --porcelain | wc -l` — none of these need to become part of
`demo1a_git_reader.ALLOWED_GIT_VERBS`.

**Warning signs:** A diff touching `ALLOWED_GIT_VERBS` in `demo1a_git_reader.py`; a new `src/`-level
function that shells to git for the EMS dirty count outside of a clearly-scoped decision-record
generator.

### Pitfall 4: A Phase 21-scoped interpreter-binding/phase-governance sweep is easy to forget

**What goes wrong:** Phase 20 shipped `tests/test_demo1a_phase_governance.py`, a sweep scoped to
`20-*.md`, `tests/test_demo1a_*.py` (except itself), and the four Phase-20-shipped
`src/hayes_verify/demo1a_*.py` modules, checking for bare-`python` instructions (T-1-28)
`[VERIFIED: tests/test_demo1a_phase_governance.py:1-53]`. That file's own scope is fixed to
Phase 20's surface; it does **not** automatically grow to cover Phase 21's new `21-*.md` documents or
new `demo1a_*` modules/tests this phase adds.

**Why it happens:** Each phase's governance sweep so far has been a **new, phase-scoped file**
(the docstring: "Until this file existed, no gate in this tree was scoped to a `20-*` path... none
of [Phase 15/16-17/18's gates'] globs reaches Phase 20"), not a generalized, self-extending one.

**How to avoid:** Plan a Phase 21-scoped sibling (or confirm with the plan-checker that one is
out of scope because Phase 21 introduces no bare-interpreter-invoking instructions) covering
`21-*.md` and the new `demo1a_*` schema/module/test surface this phase creates. This is a
CLAUDE.md-relevant check (Environment invariants — Interpreter binding) even though it is not named
in any D21-NN decision, because CLAUDE.md applies to "any plan touching this repository."

**Warning signs:** A Phase 21 SUMMARY or PLAN with no test whose docstring mentions T-1-28 or bare
`python`, in a phase that writes multiple new Markdown documents with example commands.

## Runtime State Inventory

Not applicable — Phase 21 is a greenfield schema/governance phase, not a rename/refactor/migration.
No existing runtime state (stored data, live service config, OS-registered state, secrets, or build
artifacts) is renamed or reinterpreted by this phase.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | All test execution | ✓ | Python (see below) | — |
| `jsonschema` | All three schema validators | ✓ | 4.26.0 `[VERIFIED: pip, this session]` | — |
| `referencing` | Cross-file `$ref` registry | ✓ | 0.37.0 `[VERIFIED: pip, this session]` | — |
| `git` (via `demo1a_git_reader`) | D21-12 ancestry check | ✓ | system git, already used by Phase 20's ten test files | — |
| `../ems` sibling checkout | D21-14's re-measurement | ✓ | HEAD `62a8955dc28d9458cd1167fad314926e057c31fc`, 116 dirty paths `[VERIFIED: git commands, this session]` | Decision-record generator must re-measure again at execution time, not reuse this session's numbers verbatim, per D21-14 |
| `pytest` | Test execution | ✓ (pinned `>=8,<9`) `[VERIFIED: pyproject.toml:19]` | — | — |

**Missing dependencies with no fallback:** none.

**Missing dependencies with fallback:** none.

## Validation Architecture

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest `>=8,<9` `[VERIFIED: pyproject.toml:19]` |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]`, `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` `[VERIFIED: pyproject.toml:25-28]` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_<new_file>.py` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q` (no `--basetemp` override — the pinned default `.pytest-temp` is gitignored `[VERIFIED: .gitignore:9]`) |

**CLAUDE.md interpreter binding applies to every command above** — never bare `python`.

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| CONTRACT-01 | 40-hex SHA required, branch/tag/short-SHA rejected | unit (schema) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_target_contract_schema.py` | ❌ Wave 0 |
| CONTRACT-02 | Unapproved profile schema-invalid; approval-citation checked | unit (schema+gate) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_supported_control_profile_schema.py` | ❌ Wave 0 |
| CONTRACT-03 | Package schema shape; run identity != target identity | unit (schema) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_assessment_package_schema.py` | ❌ Wave 0 |
| CONTRACT-04 | Decision record has no defaulted item | manual-only (developer reads it) + a structural test that every item names ≥1 alternative and exactly 1 labelled recommendation | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_decision_record.py` | ❌ Wave 0 |
| CONTRACT-05 | Checkpoint never auto-approved, ruling recorded verbatim | manual-only (the checkpoint itself) + a structural test that the checkpoint record file exists and contains no agent-authored ruling language | N/A (human) + `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_checkpoint_record_shape.py` | ❌ Wave 0 |
| RESULT-01 | Closed enum, no default branch | unit, negative control | same target_contract/package schema test files, parametrized negative cases | ❌ Wave 0 |
| RESULT-02 | PASS/FAIL with zero evidence citations rejected | unit, negative control | included in `test_demo1a_assessment_package_schema.py` | ❌ Wave 0 |
| RESULT-03 | Zero-resolved run status, never success-shaped | unit, negative control + string-ban test | included in `test_demo1a_assessment_package_schema.py` | ❌ Wave 0 |
| RESULT-04 | `AUTHORITY_GAP` distinct, reason code required | unit, negative control | included in `test_demo1a_assessment_package_schema.py` | ❌ Wave 0 |
| RESULT-05 | No aggregate score/grade/percentage field | unit, negative control (extra-property fixture rejected) | included in `test_demo1a_assessment_package_schema.py` | ❌ Wave 0 |
| D21-12 (success criterion 5) | No Phase 22+ artifact predates the ruling commit | unit, negative control on throwaway baseline | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_checkpoint_ancestry.py` | ❌ Wave 0 |
| D21-16 | Credential sweep reaches golden directory | unit, planted-marker negative control | extend `tests/test_aa4_suite_credential_sweep.py` or add a sibling that imports its helpers | ❌ Wave 0 (extension) |

### Sampling Rate

- **Per task commit:** the quick run command for the file(s) the task touched.
- **Per wave merge:** `./.venv/Scripts/python.exe -m pytest -q tests/test_demo1a_*.py` (regression
  across the whole DEMO-1A surface — Phase 20 used this exact pattern: "all ten test_demo1a_*.py"
  `[CITED: STATE.md, Phase 20 close record]`).
- **Phase gate:** full suite green before `/gsd-verify-work`. Budget pessimistically — full-suite
  runtime has been observed between 8.5 and 30 minutes on this tree across sessions
  `[CITED: user memory: full-suite-runtime-varies-8-to-30-min]`; background any run over ~1 minute
  rather than foregrounding it, per this project's own standing lesson about the 600s watchdog
  `[CITED: user memory: executor-watchdog-kills-foreground-long-pytest]`.

### Wave 0 Gaps

- [ ] `tests/test_demo1a_target_contract_schema.py`
- [ ] `tests/test_demo1a_supported_control_profile_schema.py`
- [ ] `tests/test_demo1a_assessment_package_schema.py`
- [ ] `tests/test_demo1a_decision_record.py` (or fold into a single decision-record structural test)
- [ ] `tests/test_demo1a_checkpoint_record_shape.py`
- [ ] `tests/test_demo1a_checkpoint_ancestry.py`
- [ ] `schemas/demo1a_contract_defs.schema.json` (or chosen name) — the shared `$defs` file itself
- [ ] Extension to `tests/test_aa4_suite_credential_sweep.py` (or a named sibling file importing its
      helpers) for D21-16
- [ ] Possibly `tests/test_demo1a_phase21_governance.py` (Pitfall 4) if Phase 21 introduces any
      example commands in its own Markdown documents

No test framework install is needed — pytest, jsonschema, and referencing are already present.

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | This phase touches no authentication surface |
| V3 Session Management | no | N/A |
| V4 Access Control | yes | The profile-consumption refusal gate (D21-07) and the approval-citation check (D21-08) are access-control-shaped: "no consumption without an approval record" |
| V5 Input Validation | yes | `jsonschema.Draft202012Validator` with `additionalProperties: false` everywhere (D21-06); every negative control is an input-validation proof |
| V6 Cryptography | yes (limited) | sha256 digest for D21-05's embedded-copy tamper check — `hashlib.sha256`, already the project's standard (`aa4_run_record_sink.record_sha256`); never hand-roll a digest |
| V1 Architecture, Design and Threat Modeling | yes | This entire phase *is* threat-modeling-as-contract-design; CLAUDE.md's own threat-model rule applies directly |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| A `mitigate` threat row naming a check that doesn't exist or doesn't do what's claimed (this repo's own Phase 1 lesson, restated in CLAUDE.md) | Repudiation / process integrity | Every `mitigate` row must name a real test function, existing or created by a task in the same plan; the plan-checker verifies existence, not just prose (CLAUDE.md § Threat models) |
| Schema silently accepting an extra field (e.g., a future `aggregate_score` key slipping past RESULT-05) | Tampering | `additionalProperties: false` at every object level, with a negative-control fixture that adds the forbidden field and is asserted rejected |
| Agent-authored checkpoint ruling passed off as a developer ruling (T-1-07 precedent) | Spoofing / Repudiation | `checkpoint:human-verify gate="blocking"`, orchestrator's own `AskUserQuestion` only, verbatim record committed before any tracking write; an executor that reaches the checkpoint halts rather than rules |
| Widening a read-only verb allowlist to reach a convenient measurement (T-1-11 / T-20-38 precedent) | Elevation of Privilege | Keep `demo1a_git_reader.ALLOWED_GIT_VERBS` unchanged; any new verb requires an explicit developer ruling, recorded as its own threat row |
| A tampered embedded target-contract/profile copy inside a package going undetected (D21-05) | Tampering | sha256 digest check over the canonical-JSON form, with a negative control that mutates one byte of the embedded copy and asserts the digest check fails |
| A new fixture directory silently outside the repository-wide credential sweep's scanned surface (Pitfall 10) | Information Disclosure | D21-16's coverage test, targeting the *actual* repository-wide sweep (`test_aa4_suite_credential_sweep.py`), not the narrower Phase-1 file (see Pitfall 1 above) |
| Interpreter-binding hazard: bare `python` silently running against the sibling `hayes-aa4-runtime-promotion` worktree (T-1-28) | Tampering (wrong-target execution) | Always `./.venv/Scripts/python.exe`; consider a Phase 21-scoped governance sweep (Pitfall 4) |

## Code Examples

### Validating a record against a `$ref`-linked schema with an explicit registry

```python
# Source: src/hayes_verify/aa4_evidence_contract.py:130-159 [VERIFIED, read this session]
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

def build_registry() -> Registry:
    a = _load_schema("demo1a_contract_defs.schema.json")
    b = _load_schema("demo1a_target_contract.schema.json")
    return Registry().with_resources([
        ("demo1a_contract_defs.schema.json", Resource.from_contents(a)),
        ("demo1a_target_contract.schema.json", Resource.from_contents(b)),
    ])

def target_contract_errors(record: dict) -> list[str]:
    schema = _load_schema("demo1a_target_contract.schema.json")
    validator = Draft202012Validator(schema, registry=build_registry())
    return sorted(error.message for error in validator.iter_errors(record))
```

### 40-hex commit SHA pattern, shared via `$defs`

```json
// Source: schemas/demo1a_reconciliation_record.schema.json:126 [VERIFIED, read this session]
"commit_sha": { "type": "string", "pattern": "^[0-9a-f]{40}$" }
```

### Ancestry check, no verb widening

```python
# Source: src/hayes_verify/demo1a_git_reader.py:561-581 [VERIFIED, read this session]
def is_ancestor(ancestor: str, descendant: str, *, repository_root: Path) -> bool: ...
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|---------------|--------|
| `jsonschema.RefResolver` for cross-file `$ref` | `referencing.Registry` + `Resource.from_contents` | Already the case in this codebase (`aa4_evidence_contract.py`) | Nothing to change — Phase 21 should follow the already-current pattern, not the deprecated one |
| Proportional/heuristic credential-sweep coverage claims | Exact-equality accounting (`_PINNED_UNREADABLE_PATHS`, `_PINNED_EXCLUDED_FILES`) | D5-11 through WR-G09 (Phase 5 hardening, already shipped) | D21-16's coverage test should extend this exact-accounting discipline, not introduce a looser one |

**Deprecated/outdated:** `jsonschema.RefResolver` — not used anywhere in this codebase already;
do not introduce it.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The common `$defs` schema file should be named with the `demo1a_` prefix and live under `schemas/` alongside the three contract schemas (not under a subdirectory) | Recommended Project Structure | Low — this is explicitly Claude's Discretion per CONTEXT.md; any `demo1a_`-prefixed name satisfies D21-06 |
| A2 | `sort_keys=True` (the `aa4_run_record_sink` form) is the better candidate for D21-05's "one canonical-JSON definition" than `sort_keys=False` (the `demo1a_reconciliation` form) | Anti-Patterns / Pitfall 2 | Medium — if the developer or planner prefers the other form, every digest/replay computation downstream must consistently use whichever is chosen; this is a recommendation, not a locked decision, and should be an explicit item the decision record or schema docstring settles rather than silently inherited |
| A3 | D21-16's literal test-name citation in `21-CONTEXT.md` is a discussion-time slip rather than an intentional instruction to edit `PHASE_FILES_OWNED` | Common Pitfalls / Pitfall 1 | High if wrong — if the developer genuinely meant the Phase-1 fixed-list test, the planner needs an explicit checkpoint or plan-checker flag before proceeding, since editing that tuple has its own non-vacuity contract to preserve |
| A4 | A Phase 21-scoped interpreter-binding governance sweep (Pitfall 4) is needed only if Phase 21's own new Markdown documents contain example shell commands | Common Pitfalls / Pitfall 4 | Low — if no new document contains a bare-`python` risk, the sweep is unnecessary; the planner should verify by grepping the drafted `21-*.md` documents before deciding to add the test |

## Open Questions

1. **Which named test does D21-16 actually bind to?**
   - What we know: `21-CONTEXT.md` names `tests/test_aa4_launcher_purity.py::test_no_key_material_in_
     repository` verbatim; that test's own scope is a fixed 13-file Phase-1 allowlist, measured this
     session to never reach any new directory without a hand-edit to `PHASE_FILES_OWNED`. The
     project's own `PITFALLS.md` (written before D21-16 was ruled) already recommends the *other*,
     repository-wide sweep (`test_aa4_suite_credential_sweep.py`) for exactly this purpose.
   - What's unclear: whether the developer's D21-16 ruling was made with full knowledge of this
     distinction, or copied the test name from an earlier draft/summary without re-checking it.
   - Recommendation: the planner should design the coverage test against
     `test_aa4_suite_credential_sweep.py`'s machinery (matches the actual repository-wide claim
     D21-16's own prose makes: "Phase 21 proves the credential sweep reaches the proposed golden
     package location") and flag this substitution explicitly in the plan and to the plan-checker,
     citing this research section, rather than silently doing either thing.

2. **Which canonical-JSON serializer is "the one" for D21-05?**
   - What we know: two shipped, internally-consistent, mutually-inconsistent forms exist
     (`sort_keys=True` vs. `sort_keys=False`), both from Phase 4 and Phase 20 respectively.
   - What's unclear: whether the developer has a preference, or whether this is squarely inside
     Claude's Discretion since CONTEXT.md does not name it explicitly (D21-05 only requires that
     there be exactly one).
   - Recommendation: pick `sort_keys=True` (the `aa4_run_record_sink` form, already labelled "this
     repository's established determinism idiom") and cite that choice explicitly in the new
     `demo1a_contracts.py`-equivalent module's docstring, so a later phase cannot silently drift to
     the other form.

3. **What exactly counts as "a Phase 22-27 path" for D21-12's ancestry check?**
   - What we know: phase directories `.planning/phases/22-*` through `.planning/phases/27-*` are
     certain members. The REQUIREMENTS.md traceability table names which requirement lands in which
     phase (APPLIC → 22, PROFILE → 23, TARGET/ACQUIRE → 24, EVALUATE → 25, PACKAGE/ENTRY → 26,
     CERTIFY → 27), which bounds the artifact-path guess (new `schemas/demo1a_*`, `src/hayes_verify/
     demo1a_*`, `tests/test_demo1a_*` files those phases will create).
   - What's unclear: the exact file list cannot be enumerated today since those phases are unplanned;
     a glob-based definition (e.g., "any path matching `.planning/phases/2[2-7]-*/**` or any
     newly-created `demo1a_`-prefixed path outside Phase 21's own delivered set") is more robust than
     a literal list but needs the planner's own explicit statement, per D21-12's own instruction
     ("The planner must define 'a Phase 22-27 path' concretely").
   - Recommendation: define it as the union of (a) `.planning/phases/2[2-7]-*/` glob, and (b) any
     path outside Phase 21's own delivered-file set that did not exist at the ruling-record commit
     and is `demo1a_`-prefixed — verified by an `is_ancestor` check per new commit, not a fixed list.

## Sources

### Primary (HIGH confidence — files read and commands run this session)

- `src/hayes_verify/aa4_evidence_contract.py` — validator+registry call shape, the no-registry trap
- `src/hayes_verify/demo1a_git_reader.py` — four-verb allowlist, `is_ancestor`, `merge_base`, why no widening
- `src/hayes_verify/aa4_run_record_sink.py` — `serialize_record`/`record_sha256`, D3-16 comment (never the frozen Wave 2D bundle)
- `src/hayes_verify/aa4_fixture_evidence_provider.py` — `FIXTURE_SOURCE_PREFIX = "fixture:"` precedent
- `src/hayes_verify/demo1a_reconciliation.py:1767-1801` — `write_record`'s `sort_keys=False` serialization
- `src/hayes_verify/demo0_summary.py:1554-1601` — `VOLATILE_FIELD_POINTERS`/`strip_volatile_fields`
- `src/hayes_verify/demo0_report.py:406-421` — `mask_volatile_claims`
- `src/hayes_verify/demo0_authority_record.py:105-621` — single-file `Draft202012Validator(schema)` (no registry) precedent for self-contained schemas
- `tests/test_aa4_launcher_purity.py:46-378` — `PHASE_FILES_OWNED` (13-entry fixed tuple), `_contains_key_material`, `_KEY_MATERIAL_PATTERNS`
- `tests/test_aa4_suite_credential_sweep.py` (whole file) — the actual repository-wide sweep, `_scanned_surface`, `_PINNED_EXCLUDED_FILES`, `_PINNED_UNREADABLE_PATHS`
- `tests/test_demo1a_phase_governance.py:1-60` — Phase 20's own scoped bare-interpreter sweep precedent
- `schemas/demo0_control_support_matrix.schema.json` (whole file) — `machine_support_state` enum, `allOf`/`if`/`then`, `condition_result` (`evidence: minItems 1`)
- `schemas/demo0_summary.schema.json` (whole file) — `DEMO_0_STATUS`/`BLOCKING_REASON` coupling precedent
- `schemas/aa4_governed_result.schema.json` (whole file) — `state`/`reasons` `allOf` coupling, `$defs/provenance`
- `schemas/aa4_ctrl039_target_binding.schema.json` (whole file) — 40-hex SHA field precedent
- `schemas/demo1a_reconciliation_record.schema.json:1-100,126` — `$defs/commit_sha`, `$defs/citation`, D20-11/D20-12 references
- `contracts/consumer_manifest.json` — frozen Wave 2D bundle contents and authority split
- `.planning/phases/21-contracts-the-contracts-review-gate/21-CONTEXT.md` (whole file) — D21-01..D21-16 verbatim
- `.planning/REQUIREMENTS.md` (whole file) — CONTRACT-01..05, RESULT-01..05 exact wording, traceability table
- `.planning/STATE.md:1-273` — Phase 20 close record, 289/41/12/225/11 figures, credential-sweep/basetemp lesson
- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-UAT.md` (whole file) — item 1 pending, item 2 ruled verbatim
- `.planning/phases/20-read-only-reconciliation-of-origin-main/20-CONTEXT.md:165-189` — D20-11, D20-12, D20-13 verbatim
- `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` (queried via script this session) — `population_count: 289`, `final_state_counts: {reuse:0, adapt:41, reference-only:225, not-relevant:11, blocked-pending-authority:12}`, `judgement_review_state: AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER`
- `pyproject.toml` (whole relevant section) — `jsonschema>=4.23,<5`, `PyYAML>=6.0,<7`, pytest config, ruff config
- `.gitignore:9,11,12` — `evidence/`, `generated/`, `.pytest-temp/` ignore rules
- Command output this session: `./.venv/Scripts/python.exe -c "import jsonschema"` → 4.26.0; `importlib.metadata.version('referencing')` → 0.37.0; `git check-ignore -v evidence/demo1a_runs/ evidence/aa4_runs/ generated/demo1a/ .pytest-temp/ tests/fixtures/demo1a/`; `git -C ../ems rev-parse HEAD` / `--abbrev-ref HEAD` / `describe --tags --exact-match` / `status --porcelain | wc -l`

### Secondary (MEDIUM confidence — committed research documents, not re-verified against live tools this session)

- `.planning/research/SUMMARY.md:73-176` — Orchestrator Corrections 1-6, Phase 1 roadmap implications, Open Decisions 1-6
- `.planning/research/PITFALLS.md:108-165` (Pitfall 3), `:454-510` (Pitfall 10) — replay/canonicalization and fixture-sweep-coverage guidance
- `.planning/v4.0-MILESTONE-START-RULINGS.md:228-335` — Q9-Q15 verbatim question/answer text

### Tertiary

None used — every claim in this document traces to either a file read this session, a command run
this session, or a committed project document cited above.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — no new dependency; both libraries' installed versions measured directly this session
- Architecture: HIGH — every pattern cited traces to a file read this session with line numbers
- Pitfalls: HIGH for Pitfalls 1-3 (each backed by a command or file read this session that directly
  contradicts or complicates the locked-decision text); MEDIUM for Pitfall 4 (pattern is proven to
  exist for Phase 20, but whether Phase 21 specifically needs its own instance depends on documents
  not yet drafted)

**Research date:** 2026-09-17
**Valid until:** 30 days, or immediately upon any edit to `demo1a_git_reader.py`,
`aa4_evidence_contract.py`, `test_aa4_suite_credential_sweep.py`, `pyproject.toml`, or `.gitignore`
(this phase itself is not expected to touch any of these, so an edit to one during Phase 21 execution
is itself a signal worth flagging to the plan-checker).
