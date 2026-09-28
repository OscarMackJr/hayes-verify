# Phase 29: Live Contracts (Schema Widening) - Research

**Researched:** 2026-09-28
**Domain:** JSON Schema (Draft 2020-12) contract widening, in a repository with an extensive
existing self-enforcing governance-test suite
**Confidence:** HIGH (every claim below is either read directly from the committed tree at file:line,
or measured with a read-only command in this session; nothing is drawn from training-data guesses
about this repository's own conventions)

## Summary

Phase 29 is a pure-schema, pure-test phase: two new JSON Schema files (a live target contract and a
live assessment package), one new Python loader/validator module that mirrors
`src/hayes_verify/demo1a_contracts.py` without editing it, a set of negative-control tests named
`tests/test_demo1b_*.py`, and a review-gate record/packet pair modeled exactly on Phase 28's
`28-05-PLAN.md`/`28-06-PLAN.md` (which itself continues the Phase 21/23/27 pattern). No transport,
no network, no live acquisition code — this phase only widens what a document is allowed to *look
like*.

The two hardest technical questions the planner must answer are already answered by evidence in this
research: (1) the live package schema should `$ref` into the demo1a shared `$defs` file
(`schemas/demo1a_contract_defs.schema.json`) rather than copy it, because that file's own `$id` is
already resolver-ready and copying would create a second, driftable definition of `commit_sha`,
`no_control_characters`, etc. — directly against the reason D21-06 gave for centralizing them in the
first place; (2) every pin in this repository that could plausibly catch a new `demo1b_*` file
(module-count pins, certification group derivation, T-23-52's declared-path coverage, the
DEMO1A_ARTIFACT_PATH_PATTERNS/TRANSPORT_LIVE_PATH_PATTERNS history walkers) is keyed to the literal
string `demo1a_`, `demo1a_*.schema.json`, or a commit-bounded history window that ends at Phase 28's
own close commit — a `demo1b_*` path matches **none** of them, verified by reading each pattern's
source rather than assumed.

**Primary recommendation:** Build one new module `src/hayes_verify/demo1b_contracts.py` that
structurally mirrors `demo1a_contracts.py`'s `load_schema`/`build_registry`/`schema_errors` shape
but never imports or edits that module for anything except (a) reading the untouched
`demo1a_contract_defs.schema.json` shared-defs file through its existing public `load_schema`
function, and (b) reusing `aa4_run_record_sink.serialize_record` directly (never through
`demo1a_contracts.canonical_json_bytes`) for canonical JSON, per D21-05's "one canonical-JSON
definition" rule. Every negative-control test file must be named `tests/test_demo1b_*.py`.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Live target-tuple schema (repository/SHA/owner/authz shape) | Contract / Schema (JSON Schema file, no runtime tier) | — | Pure data-shape definition; no process reads or writes it yet (Phase 30 reads it, Phase 29 only defines it) |
| Live source-marker admission (`live_github_api:`) | Contract / Schema | — | Same — a `pattern` constraint inside the shared evidence-record `$defs` entry |
| Schema loading/validation (Python) | Application / Library module (`src/hayes_verify/demo1b_contracts.py`) | — | Mirrors the existing `demo1a_contracts.py` loader tier; never a network or DB tier |
| Negative-control proof that fixture/live markers cannot cross-validate | Test tier (`tests/test_demo1b_*.py`) | — | Pytest, in-process, no I/O beyond reading committed fixtures |
| Blocking human review of the two widened contracts | Governance / Checkpoint tier (`checkpoint:human-verify gate="blocking"`, orchestrator-only `AskUserQuestion`) | — | Never an agent tier; CLAUDE.md § Human checkpoints |

There is no browser, frontend-server, API-runtime or database tier anywhere in this phase's scope —
the entire phase lives in the "Contract / Schema" and "Test" tiers only. Nothing here should be
planned as, or reviewed as, application/runtime code.

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| LCONTRACT-01 | The assessment-package schema admits a distinct live source marker alongside `fixture:`, fixture rules unchanged; negative controls prove cross-marker refusal both directions | § Schema Structure To Mirror; § Code Examples (evidence_record.source pattern); § Common Pitfalls (cross-marker refusal); demo1a source pattern at `schemas/demo1a_assessment_package.schema.json:168-174` |
| LCONTRACT-02 | The target contract admits exactly the ruled live GitHub target tuple shape, `additionalProperties:false` kept, fixture constants still refuse a live tuple (negative control) | § The Ruled Target Values (verbatim, re-read from source); § Code Examples (target-contract shape); demo1a target contract at `schemas/demo1a_target_contract.schema.json:1-29` |
</phase_requirements>

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

**Certification impact**
- **D29-01: Separate demo1b schemas.** `schemas/demo1a_assessment_package.schema.json`,
  `schemas/demo1a_target_contract.schema.json` and `src/hayes_verify/demo1a_contracts.py` stay
  **byte-identical**. `docs/demo1a/DEMO_1A_CERTIFICATION.json` pins their git blobs, and
  `tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head`
  fails on any byte change, so DEMO-1A stays certified untouched. The live contracts are new
  `schemas/demo1b_*` files. LCONTRACT-01/02 are met by the demo1b pair together with negative
  controls run against both pairs.
- **D29-02: The live package mirrors the fixture package.** The demo1b live package schema has the
  demo1a package shape field for field. It differs only at declared paths: the source marker, the
  `package_kind` const, and `target_binding.target_contract` pointing at the demo1b live target
  contract, plus whatever the live target contract itself needs (D29-07..09). A named test proves
  that the two schemas differ at exactly the declared paths and nowhere else.
- **D29-03: The demo1a schemas' descriptions are left untouched**, including the sentence that a
  live kind is "a contract change for a later phase's own review". The demo1b schemas' descriptions
  cite the demo1a schemas and name Phase 29 as that later review.

**Marker and live package**
- **D29-04: The live marker is `live_github_api:`.** It is the single live member of the closed set.
  It keeps the same rules as `fixture:`: a non-empty tail with no whitespace or control characters,
  `maxLength` 400, and the shared `no_control_characters` `$ref`.
- **D29-05: One marker covers both live providers.** The repository and platform (EMS-CTRL-022/042)
  records both use `live_github_api:`; the path after the prefix tells them apart.
- **D29-06: Cross-marker refusal is enforced by schema, in both directions.** The demo1b package
  schema admits only `live_github_api:` and the demo1a schema admits only `fixture:`. Negative
  controls validate a cross-marked record against each schema and assert that it is rejected. No
  code gate is added in this phase.
- **D29-07: The live package's `package_kind` const is `DEMO1B_LIVE_ASSESSMENT_PACKAGE`**, and the
  new schema's `schema_version` starts at `1.0.0`.

**Target tuple references**
- **D29-08: The authorization reference points at the ruling itself; no ID is minted.** It is pinned
  as consts: the record path
  `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md`, the
  ruling commit `e92a5c7ad69653a36d3b977fa19e79033edbba5c` ("docs(27-09): record the developer's
  rulings at the DEMO-1B closing review gate"), and the item ids `AUTHZ` and `SCOPE`. No
  authorization ID was ever assigned, and none is invented.
- **D29-09: The owner-approval reference uses the same record and ruling commit plus item id
  `OWNER`**, as consts. The verbatim approval text stays in the record and is not copied into the
  schema.
- **D29-10: The repository is spelled as three consts.** They are `repository_host: github.com`,
  `repository_owner: oscarmackjr-twg` and `repository_name: RiskMVP`, not a URL, so that Phase 30's
  path allowlist (TRANSPORT-03) does not parse a URL. The commit is the ruled
  `42aa362c76980a934fbaa470e603b48c7ef4b0b7` as a const: the 27 gate's `SHA` item, re-read from
  the record and never typed from memory. `additionalProperties: false` holds at every object level.
  The live contract also carries distinct `contract_kind` and `authority_domain` consts, so that no
  live contract can validate as a fixture contract and no fixture contract as a live one; the planner
  names them.

**Contract review gate**
- **D29-11: The phase ends at a blocking gate with one item per contract, as in Phase 21.** A review
  packet lists every newly admitted shape and every refusal with its **named test function** and
  its **observed RED evidence**. The phase stops at a single `checkpoint:human-verify
  gate="blocking"`, where the orchestrator asks one item per contract (the live target contract and
  the live package schema) through its own AskUserQuestion, and records each answer verbatim and
  committed alone before any tracking write. The gate is never auto-approved and never answered by
  a subagent. Phase 30 does not start until it is ruled; a partial ruling closes only its own item.
- **D29-12: The phase runs unattended up to that gate** (the D28-14 pattern). Execution stops early
  only for something that needs the developer's ruling: a forced change to an existing assertion,
  an edit to an off-limits file, or a review loop that keeps producing new Criticals inside prior
  fixes.

### Claude's Discretion
- The exact demo1b file names (for example `schemas/demo1b_live_target_contract.schema.json` and
  `schemas/demo1b_live_assessment_package.schema.json`). `schemas/demo1b_live_source.schema.json`
  was reserved as a name by Phase 28's transport-path patterns and may be used or not.
- Whether the demo1b schemas `$ref` the demo1a shared `$defs` or copy them. Either way, D29-02's
  structural-equality test is what enforces "no drift".
- How the new schemas are loaded, and where: a new demo1b module, never an edit to
  `demo1a_contracts.py` (D29-01).
- The layout of negative-control fixtures, as long as it creates nothing under
  `tests/fixtures/demo1a/` or `schemas/demo1a_*`.

### Deferred Ideas (OUT OF SCOPE)
- Still held for the developer from Phase 28: the R3-WR-01 follow-on (the unused, subject-aware
  `is_phase_twenty_eight_commit`), WR-09 (`_drive_fixture_run` admission), review of
  `ALLOWED_HAYES_ATTRIBUTES`, and DI-28-SUITE-01 (whether the four reflog tests read the
  supersession record or stay red, disclosed).
- The transport client shape, credential form, platform endpoint and what counts as "started"
  (Q6-Q9) belong to Phases 30-31.
</user_constraints>

## Project Constraints (from CLAUDE.md)

Extracted, actionable, applicable to this phase:

1. **Threat models — a mitigation must name what enforces it.** Every `mitigate` row in this phase's
   `<threat_model>` must cite a test function name, schema constraint, or specific command — never
   bare prose. A `checkpoint:human-verify` row is valid only if it is never auto-approvable and never
   agent-authored.
2. **Interpreter binding.** Always `./.venv/Scripts/python.exe`, never bare `python` — a sibling
   worktree shadows `hayes_verify` on the system interpreter (T-1-28).
3. **Protected worktree.** Never `git clean`, `git reset`, `git stash`, `git checkout --`, `git
   restore`, repo-wide `ruff check --fix` or `ruff check src tests`. Lint only files the task edits
   (T-1-11).
4. **Scope.** No live run, live evidence acquisition, network connection, GitHub App use, workflow
   dispatch, push, merge, or binding activation in Phase 29. Every success criterion must be
   checkable by fixture test, code inspection, or written record — matches ROADMAP Phase 29's own
   three criteria exactly.
5. **Scope amendment — v4.1 DEMO-1B one-run acceptance.** Governs the ruled target tuple values Phase
   29's schema must pin (target, SHA, owner, AUTHZ, SCOPE) — see § The Ruled Target Values below.
6. **Human checkpoints.** Never satisfied by agent-authored text; never auto-approvable regardless of
   `workflow.auto_advance`; a partial ruling closes only the part ruled on.
7. **Never re-open a genuinely-performed checkpoint.** Does not directly bind Phase 29 (no existing
   Phase 29 checkpoint exists yet), but the converse rule it states — "do not un-record a ruling that
   was given" — is the same discipline D29-11's gate record must follow once ruled.
8. **Bare `python` in any command.** Advisory: substitute `./.venv/Scripts/python.exe` in every GSD
   workflow default command.
9. **Trusting the code-review git-diff fallback.** Advisory: scope Phase 29's own code-review surface
   explicitly (by phase commits or `--files`), never accept the unscoped fallback.
10. **Bash cwd persistence.** Advisory: use absolute paths in every verification command.

## Standard Stack

This phase installs **no new external package**. It uses only what is already a project dependency.

### Core (already installed, reused unchanged)
| Library | Version (measured, this venv) | Purpose | Why Standard |
|---------|-------|---------|--------------|
| `jsonschema` | 4.26.0 [VERIFIED: local venv, `importlib.metadata.version`] | Draft 2020-12 validation (`Draft202012Validator`) | Already the sole validator this repository uses for every `demo1a_*` contract; `pyproject.toml:12` pins `jsonschema>=4.23,<5` |
| `referencing` | 0.37.0 [VERIFIED: local venv, `importlib.metadata.version`] | `Registry`/`Resource` — resolves cross-file `$ref` by `$id`, explicitly, avoiding the `$ref` vacuity trap `demo1a_contracts.py:8-14` documents | Transitive dependency of `jsonschema`; already imported directly by `demo1a_contracts.py:38` |

No `pip install` step is needed or should appear in any Phase 29 plan. `pyproject.toml:10-15` shows
these as existing `[project] dependencies`.

### Supporting (already-installed stdlib, reused unchanged)
| Library | Purpose | When to Use |
|---------|---------|-------------|
| `json` (stdlib) | Schema parse (`json.loads(...decode("utf-8-sig"))`, matching `demo1a_contracts.py:89`) | New `demo1b_contracts.py` loader |
| `hashlib` (stdlib) | `document_sha256` equivalent, if the demo1b module needs its own digest helper | Only if a package-level digest check is added; not required for LCONTRACT-01/02 alone |
| `pathlib.Path` (stdlib) | `SCHEMA_DIR` resolution, mirroring `demo1a_contracts.py:42` | New `demo1b_contracts.py` loader |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| A new `demo1b_contracts.py` module | Adding an `if schema_name.startswith(("demo1a_","demo1b_"))` branch inside `demo1a_contracts.py` | Rejected outright by D29-01: the file must stay byte-identical (certification blob pin, `docs/demo1a/DEMO_1A_CERTIFICATION.json:33-36`, `tests/test_demo1a_certification.py:608`) |
| `$ref` into `demo1a_contract_defs.schema.json` | Copy every needed `$defs` entry into a new `demo1b_contract_defs.schema.json` | Copying creates a second definition of `commit_sha`/`no_control_characters`/etc. that can silently drift from the original — exactly what D21-06 (`schemas/demo1a_contract_defs.schema.json:5`) centralized these to prevent. `$ref` is recommended (see § below) |

## Package Legitimacy Audit

**Not applicable — no new package is installed in this phase.** Every library this phase uses
(`jsonschema`, `referencing`, and Python's own stdlib) is already a declared project dependency
(`pyproject.toml:10-15`) and already imported by `src/hayes_verify/demo1a_contracts.py`. `slopcheck`
was not run because there is nothing to check; the planner does not need a `checkpoint:human-verify`
package-install gate for this phase.

## Architecture Patterns — Objective 1: The Schema Structure To Mirror

### The demo1a package/target-contract shape, measured

`schemas/demo1a_assessment_package.schema.json` (322 lines) is the shape the demo1b live package must
mirror field for field (D29-02). Its declared root-level structure:

- `$id` (line 3): `https://hayes-verify.local/schemas/demo1a_assessment_package.schema.json`
- `required` (lines 8-21): twelve top-level keys — `schema_version`, `package_kind`,
  `run_manifest`, `target_binding`, `authority_binding`, `evidence_records`, `control_results`,
  `per_state_counts`, `run_status`, `unresolved_conditions`, `human_review_conditions`,
  `known_limitations`
- `properties.package_kind` (line 24): `{"const": "DEMO1A_ASSESSMENT_PACKAGE"}`
- `properties.target_binding` → `$defs.target_binding` (lines 128-137), whose
  `properties.target_contract` (line 134) is `{"$ref": "demo1a_target_contract.schema.json"}`
- `$defs.evidence_record.properties.source` (lines 168-174): `type: string`, `maxLength: 400`,
  `pattern: "^fixture:[^ \\t\\r\\n]+$"`, `allOf: [{"$ref": "...#/$defs/no_control_characters"}]`,
  description citing "T-21-24"
- Three root-level `allOf` conditionals (lines 53-86) coupling `run_status` to
  `per_state_counts` (RESULT-03/D21-04) — untouched by this phase, since D29-02 says the demo1b
  package differs *only* at the declared paths below

`schemas/demo1a_target_contract.schema.json` (29 lines total) is the shape D29-08/09/10 supersede —
the demo1b live target contract is a genuinely **new** shape (a different ruled tuple), not a
field-for-field mirror of this one. Its structure for reference (what "additionalProperties:false at
every object level" looks like in this repository's own convention):
- `$id` (line 3), `required` (line 8): `schema_version`, `contract_kind`, `authority_domain`,
  `target_id`, `repository`
- `properties.authority_domain` (line 12): `{"const": "DEMO_1A_FIXTURES_ONLY"}`
- `properties.repository` (lines 14-27): nested object, its own `additionalProperties: false`
  (line 16) and its own `required` (line 17): `repository_kind`, `repository_name`, `commit_sha`
- `properties.repository.properties.repository_kind` (line 19): `{"const": "FIXTURE_REPOSITORY"}`

### The declared-paths set (D29-02's structural-equality test)

Walking both trees leaf-by-leaf, the live package schema must differ from the demo1a package schema
at exactly these JSON pointers and nowhere else:

| JSON Pointer | demo1a value | demo1b value |
|---|---|---|
| `/$id` | `.../demo1a_assessment_package.schema.json` | `.../demo1b_live_assessment_package.schema.json` (or the planner's chosen name) |
| `/title` | `"DEMO-1A assessment package (CONTRACT-03)"` | New title naming Phase 29/DEMO-1B |
| `/description` | Long fixture-scoped description | New description citing the demo1a schema and naming Phase 29 as the later review (D29-03) |
| `/properties/package_kind/const` | `"DEMO1A_ASSESSMENT_PACKAGE"` | `"DEMO1B_LIVE_ASSESSMENT_PACKAGE"` (D29-07) |
| `/$defs/target_binding/properties/target_contract/$ref` | `"demo1a_target_contract.schema.json"` | the new demo1b live target contract's filename |
| `/$defs/evidence_record/properties/source/pattern` | `"^fixture:[^ \\t\\r\\n]+$"` | `"^live_github_api:[^ \\t\\r\\n]+$"` (D29-04) |
| `/$defs/evidence_record/properties/source/description` | Cites "T-21-24" fixture framing | New description naming the live marker and Phase 29 |

Everything else — every other `$defs` entry, every `allOf` conditional, every `required` array, every
other `properties` subtree — must be structurally identical between the two schemas. This is
mechanically provable: write a pure function that recursively walks both parsed JSON documents,
collects `(json_pointer, leaf_value)` pairs, and asserts the symmetric difference of the two sets is
exactly the seven pointers above (a literal declared-paths tuple, in the same style as
`EXPECTED_GROUP_PATHS` at `tests/test_demo1a_certification.py:94-130` — a hand-declared literal set,
independently re-derivable, never trusted by assertion alone). Do **not** implement this as a generic
deep-diff library call with no declared-set assertion — the load-bearing proof CLAUDE.md's
threat-model rule requires is that the diff is **exactly** the declared set, not merely "some diff
exists."

### `$ref` vs copy — the resolver evidence

`demo1a_contracts.py:8-14`'s own docstring names the trap directly: `Draft202012Validator(schema)`
with no `registry=` raises `_WrappedReferencingError: Unresolvable` on any `$ref`'d key that is
actually reached, while a record simply missing that key validates cleanly under the same broken
construction — meaning an unresolved `$ref` fails *open* for documents that never touch it. Every
public validator in `demo1a_contracts.py` passes `registry=` explicitly (`schema_errors` at
`demo1a_contracts.py:117-135`, using `build_registry` at `demo1a_contracts.py:98-114`).
`build_registry` requires every schema handed to it to carry a `$id` (`ValueError` otherwise,
`demo1a_contracts.py:110-112`) and keys the `referencing.Registry` by that `$id`
(`Resource.from_contents(schema)`, `demo1a_contracts.py:113`).

Because `demo1a_contract_defs.schema.json` already carries `$id`
`https://hayes-verify.local/schemas/demo1a_contract_defs.schema.json`
(`schemas/demo1a_contract_defs.schema.json:3`), a demo1b module can build its **own**
`referencing.Registry` that resolves cross-file `$ref`s into that file's `$defs` exactly the same
way `demo1a_contracts.build_registry` does — the mechanism is already proven correct in this
codebase; it does not need to be re-invented, only pointed at a different schema set. **Recommended:
`$ref`, not copy.** Reasons, in order of weight:
1. D21-06's own stated purpose (`schemas/demo1a_contract_defs.schema.json:5`) is "no contract schema
   restates `commit_sha`, `sha256_hex` or `target_id`" — a copy directly reintroduces the problem
   D21-06 exists to prevent, for the demo1b schemas specifically.
2. `jsonschema` 4.26.0 + `referencing` 0.37.0 [VERIFIED: local venv] resolve a cross-file `$ref` by
   `$id` through an explicit `Registry`, which is draft-2020-12-correct and already the pattern this
   repository uses everywhere (`demo1a_contracts.py:98-114`, reused unmodified by every existing
   `demo1a_*_schema.py` test file).
3. Certification blob pins (`docs/demo1a/DEMO_1A_CERTIFICATION.json`) hash
   `demo1a_contract_defs.schema.json` itself (`"contracts"` group,
   `docs/demo1a/DEMO_1A_CERTIFICATION.json:24-29` region) — `$ref`ing it read-only cannot change its
   blob or its digest; a copy would not touch that pin either, but a copy creates a second source of
   truth the certification record does not track, which is a durability risk the `$ref` approach does
   not carry.
4. A copy would require its own "does the copy still match the original" test, which is strictly more
   test surface than D29-02's already-required structural-equality test needs to cover.

## Architecture Patterns — Objective 2: Loader Mirroring And Pin-Collision Analysis

### What `demo1a_contracts.py` does, precisely (to mirror, never edit)

- `SCHEMA_DIR` (`demo1a_contracts.py:42`): `Path(__file__).resolve().parents[2] / "schemas"` — two
  parents up from `src/hayes_verify/`, i.e. the repository root's `schemas/` directory. A new
  `demo1b_contracts.py` in the same directory computes the identical `SCHEMA_DIR` value the same way.
- `_read_schema_bytes` (`demo1a_contracts.py:69-84`): refuses any name **not starting with
  `demo1a_`** (line 76-77) before opening anything, and refuses a path resolving outside
  `SCHEMA_DIR` (lines 78-83). This means: (a) the new demo1b module must **not** call this private
  function directly for `demo1b_*` names — it will raise `ContractSchemaPathError`; (b) it **can**
  safely call `demo1a_contracts.load_schema("demo1a_contract_defs.schema.json")` — a public,
  read-only, unedited function — to load the one legitimately `demo1a_`-prefixed file the demo1b
  schemas need to `$ref` into. This is the cleanest way to guarantee the demo1b registry sees the
  exact same bytes `demo1a_contracts.py` itself loads, with zero duplication.
- `load_schema` (`demo1a_contracts.py:87-89`): `json.loads(bytes.decode("utf-8-sig"))`, no caching —
  reads fresh from disk every call. Mirror this exactly in the new module (same BOM-tolerant decode).
- `build_registry` (`demo1a_contracts.py:98-114`): builds a fresh `referencing.Registry` from a
  `{name: schema}` mapping, keyed by each schema's own `$id`; raises `ValueError` for any schema
  missing `$id`. No global/module-level registry state — every call is independent, so a demo1b
  module's own `build_registry`-equivalent cannot collide with `demo1a_contracts.py`'s calls even
  though both may run in the same test process.
- `schema_errors` / `target_contract_errors` / `assessment_package_errors`
  (`demo1a_contracts.py:117-142, 239-243`): thin named wrappers over `Draft202012Validator(...,
  registry=...).iter_errors(document)`, returning sorted `"{json_path}: {message}"` strings. Mirror
  this naming convention for the two new public functions (e.g. `live_target_contract_errors`,
  `live_assessment_package_errors`).
- `canonical_json_bytes` / `document_sha256` (`demo1a_contracts.py:515-530`): delegate to
  `hayes_verify.aa4_run_record_sink.serialize_record` (imported at `demo1a_contracts.py:40`) — D21-05
  states this is deliberately "one canonical-JSON definition ... not two." If the demo1b module needs
  a digest helper at all (not required for LCONTRACT-01/02 alone, only if a package-writer function is
  added later), it must import `serialize_record` **directly** from `aa4_run_record_sink`, never
  reimplement `json.dumps`, and never import `canonical_json_bytes` from `demo1a_contracts.py` merely
  to save one line — direct import keeps the demo1b module's own import closure independent of the
  demo1a namespace for everything except the one deliberate `$defs` read.

### Naming: does `demo1b_contracts` (or any other Phase 29 name) trip any existing pin?

Every relevant glob/pattern in this repository is anchored to the literal string `demo1a_`, not to
"a hayes_verify contracts-shaped module" in general. Verified by reading each one:

| Pin | Pattern (verbatim) | Location | Does a `demo1b_*` path match? |
|---|---|---|---|
| Module-count pin (19) | `_MODULE_GLOB = "demo1a_*.py"` | `tests/test_demo1a_phase_governance.py:76`, asserted at `:245` | **No** — literal `demo1a_` prefix required |
| Test-file scan glob | `_TEST_GLOB = "test_demo1a_*.py"` | `tests/test_demo1a_phase_governance.py:73` | **No** |
| Certification "contracts" group derivation | `_ls_files("schemas/demo1a_*.schema.json")` plus the literal `"src/hayes_verify/demo1a_contracts.py"` | `tests/test_demo1a_certification.py:249-252` | **No** — this is a `git ls-files` pathspec, literally `demo1a_*`, not a general schemas glob |
| DEMO1A artifact-path patterns (checkpoint ancestry, Phase 22-27 detection) | `^src/hayes_verify/demo1a_[^/]+[.]py$`, `^schemas/demo1a_[^/]+[.]schema[.]json$`, `^tests/test_demo1a_[^/]+[.]py$`, `^tests/fixtures/demo1a/`, `^docs/demo1a/` | `src/hayes_verify/demo1a_checkpoint_ancestry.py:80-88` | **No** — every pattern requires literal `demo1a_` |
| T-23-52 declared-path coverage | Uses `demo1a_artifact_paths_at` → `is_demo1a_artifact_path`, i.e. the same patterns above | `tests/test_demo1a_profile_ancestry.py:223-262` (measured against dynamically-resolved HEAD at line 234) | **No** — even though this test resolves current HEAD dynamically, the underlying predicate only matches `demo1a_`-prefixed paths, so a `demo1b_*` file added at any future HEAD is invisible to it |
| Phase 22-27 planning-directory detection | `^[.]planning/phases/2[2-7]-[^/]+/` | `src/hayes_verify/demo1a_checkpoint_ancestry.py:71-73` | **No** — `.planning/phases/29-...`'s second digit is `9`, outside `[2-7]` |
| TRANSPORT_LIVE_PATH_PATTERNS (Phase 28's own transport/live detector) | Includes `^src/hayes_verify/demo1b_[^/]+[.]py$`, `^tests/test_demo1b_[^/]+[.]py$`, `^schemas/demo1b_[^/]+[.]json$` (and, separately, the two literal demo1a schema paths) | `tests/test_demo1a_phase28_governance.py:3270-3282` | **Yes, it matches by design** — but the walker (`transport_path_commits_not_after`) only ever runs `base_commit..PHASE_TWENTY_EIGHT_CLOSE_COMMIT` (`672f31e9d7a595ffde2be4e2b00ea8c874054796`, `tests/test_demo1a_phase28_governance.py:3307`), a fixed historical commit, never a dynamically-resolved HEAD (`tests/test_demo1a_phase28_governance.py:3298-3306`'s comment states this explicitly). Phase 29's commits land after that bound and are structurally excluded from ever entering this walk |

**Conclusion:** name the new module and every new test file with the `demo1b_` prefix (not
`demo1a_live_` or any other shape) — this is the one prefix verified, by reading source, to be
invisible to every count-pinning or path-pinning gate in the tree while still being explicitly
recognized (and therefore intentionally scoped, not accidentally missed) by
`TRANSPORT_LIVE_PATH_PATTERNS`'s own forward-looking design.

## Architecture Patterns — Objective 3: Every Existing Pin A New File Could Trip

Full inventory, each verified by reading its source rather than assumed:

| Pin | What it counts/pins | Current value (measured) | Risk to Phase 29 |
|---|---|---|---|
| `test_every_shipped_demo1a_module_is_reached_by_the_scanner` | `len(module_paths) == 19` over `demo1a_*.py` glob | 19, `tests/test_demo1a_phase_governance.py:245` | None — `demo1b_contracts.py` does not match the glob |
| `test_the_derived_and_expected_group_paths_agree` (via `_derived_group_paths`) | Certification "contracts" group = `git ls-files schemas/demo1a_*.schema.json` + one literal path | 7 entries, `docs/demo1a/DEMO_1A_CERTIFICATION.json` groups.contracts | None — new `schemas/demo1b_*.schema.json` files are outside the pathspec |
| `test_every_digest_matches_the_committed_blob_at_head` | Git-blob + canonical-JSON-sha256 of every pinned "contracts" entry | Exact blobs pinned, e.g. `demo1a_target_contract.schema.json` blob `fc0c5dfa0b49570a11af1b35a7ca6724a634737a` | **Only breaks if `demo1a_target_contract.schema.json` or `demo1a_assessment_package.schema.json` bytes change** — D29-01 forbids exactly that; a green run of this test after Phase 29 is itself the enforcing proof of D29-01 |
| T-23-52 (`test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`) | Every `demo1a_`-namespace path at HEAD outside Phase 20-22 must be a declared Phase 23/24-27/28-test path | `tests/test_demo1a_profile_ancestry.py:223-262` | None — predicate never sees `demo1b_` paths (see table above) |
| `test_no_phase_twenty_document_or_test_invokes_a_bare_python` | Sweeps Phase 20 docs + `test_demo1a_*.py` + `demo1a_*.py` for bare-`python`/bare-runner strings | `tests/test_demo1a_phase_governance.py:131-169` | None — scope is `demo1a_`-prefixed and Phase-20-doc-prefixed only; not a repo-wide gate. Still write correct H1-style reproduction lines in every new file's docstring as house style |
| `test_the_gate_surface_and_the_ruff_config_reach_agree` / line-length regression | `_tracked_python_surface() = git ls-files src/*.py tests/*.py`, floor `>= 100` (not equality) | `tests/test_lint_line_length_regression.py:133-158` | New `.py` files simply join the floor-gated surface; must stay ≤100 chars/line (`pyproject.toml:31-32`, `extend-select = ["E501"]`). No count pin to trip |
| `_PINNED_SINGLE_TOKEN_CARVE_OUT_COUNT == 16` | A closed list of specific pre-existing over-length lines carved out by identity | `tests/test_lint_line_length_regression.py:400` | None, unless a new Phase 29 file needs a genuine single-token exemption — avoid needing one; keep every new line ≤100 chars |
| `TRANSPORT_LIVE_PATH_PATTERNS` history walker | See Objective 2 table | Bounded at commit `672f31e9d7`, `tests/test_demo1a_phase28_governance.py:3307` | None — Phase 29 commits are chronologically after this bound and structurally excluded |
| `PHASE_TWENTY_TWO_TO_TWENTY_SEVEN_DIRECTORY_PATTERN` | `.planning/phases/2[2-7]-...` | `src/hayes_verify/demo1a_checkpoint_ancestry.py:71-73` | None — `29-...` is outside `[2-7]` |
| Any test importing `hayes_verify.demo1a_contracts` and asserting an import-closure allowlist | Various (`test_demo1a_profile_boundaries.py:78`, etc.) | Per-module sanctioned-reader sets | None automatically — but if the planner has `demo1b_contracts.py` import from `demo1a_contracts`, any test elsewhere that walks `demo1a_contracts.py`'s own reverse-dependents (none currently exist) is unaffected since no such reverse-dependency test exists today |

**Pre-registered expected counts, before Phase 29:**
- `tests/test_demo1a_phase_governance.py::test_every_shipped_demo1a_module_is_reached_by_the_scanner`
  → `19` (measured, `tests/test_demo1a_phase_governance.py:245`)
- `docs/demo1a/DEMO_1A_CERTIFICATION.json` `groups.contracts` → `7` entries (measured, file read this
  session)
- `tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head` → passes
  (no blob drift)

**Expected counts, after Phase 29 (unchanged, by construction):** identical to the "before" column —
`19`, `7`, passing. If any of these three numbers changes after Phase 29's plans execute, a
`demo1a_`-prefixed file was touched or added in violation of D29-01, and the plan is wrong.

## Architecture Patterns — Objective 4: The Ruled Target Values (re-read verbatim, this session)

Re-read directly from `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md`
this session (not from memory, not from CONTEXT.md's paraphrase):

| Item | Verbatim ruling | Source line |
|---|---|---|
| TARGET | Option "Other"; free text `"https://github.com/oscarmackjr-twg/RiskMVP"` | `27-CHECKPOINT-DEMO1B-GATE.md:81` |
| SHA | Option "Other"; free text `"42aa362c76980a934fbaa470e603b48c7ef4b0b7"` | `27-CHECKPOINT-DEMO1B-GATE.md:95` |
| OWNER | Option "Other"; free text `"Developer is the sole owner and committer; approval is this ruling. Dated."` | `27-CHECKPOINT-DEMO1B-GATE.md:109` |
| AUTHZ | Option `"Adopt as drafted"` | `27-CHECKPOINT-DEMO1B-GATE.md:150` |
| SCOPE | Option `"Adopt as drafted"` | `27-CHECKPOINT-DEMO1B-GATE.md:164` |

Ruling commit verified this session: `git log -1 --format="%H %s" e92a5c7ad69653a36d3b977fa19e79033edbba5c`
returns `e92a5c7ad69653a36d3b977fa19e79033edbba5c docs(27-09): record the developer's rulings at the
DEMO-1B closing review gate` — matches D29-08's citation exactly [VERIFIED: git log, this session].
The target SHA `42aa362c76980a934fbaa470e603b48c7ef4b0b7` is **not** an object in this repository
(`git cat-file -t` fails with `fatal: bad object`), as expected — it is the *target* repository's
commit, never resolved or fetched by this repository (CLAUDE.md § Scope amendment, § Bounds).

**D29-10's spelling instruction is important and must be followed exactly:** the target is stored as
three separate consts — `repository_host: "github.com"`, `repository_owner: "oscarmackjr-twg"`,
`repository_name: "RiskMVP"` — never as the URL string `"https://github.com/oscarmackjr-twg/RiskMVP"`
that the developer actually typed at the gate. The schema's job is to admit the *shape*; a task
elsewhere in the plan (or the schema `description`) should note that the three consts were derived
from the TARGET ruling by decomposition, citing `27-CHECKPOINT-DEMO1B-GATE.md:81` for provenance.

## Architecture Patterns — Objective 5: The Review-Gate Precedent

Phase 21's `21-CHECKPOINT-CONTRACTS-REVIEW.md:1-9` establishes the pattern D29-11 mirrors: one
blocking checkpoint, every item its own separately-asked `AskUserQuestion`, a packet
(`21-REVIEW-PACKET.md`) presenting, per contract, a table with **"Every constraint, its named test
and where it fired RED"** (`21-REVIEW-PACKET.md:60-89`, `§ C1 — Target contract (CONTRACT-01)`) —
this exact three-column shape (`Constraint | Named test | RED evidence`) is what D29-11's packet must
reproduce for the two demo1b contracts.

Phase 28's `28-05-PLAN.md`/`28-06-PLAN.md` is the most recent, most directly reusable mechanics
precedent (two independent items rather than twenty, closer to Phase 29's own two-item shape):

- **28-05 Task 1** (`28-05-PLAN.md:101-191`): pins gate constants (`ITEM_IDS`, `ITEM_HEADERS`,
  `ITEM_TITLES`, `QUESTIONS`, `OFFERED_OPTIONS`, `OPTION_DESCRIPTIONS`) and a structural test family
  (fifteen `test_checkpoint_*` tests) that proves the record's shape holds **both** before and after
  the ruling, reusing generic helpers from `test_demo1a_certification_gate_record.py` (confirm each
  is actually generic over item ids before reuse; write a local equivalent and say so in the SUMMARY
  if not — `28-05-PLAN.md:128-132`).
- **28-05 Task 2** (`28-05-PLAN.md:193-285`): writes the unruled skeleton record and the
  agent-prepared packet, commits them together, verifies both items read `NOT YET RULED` /
  `NOT YET ASKED` with zero CR bytes.
- **28-06 Task 1** (`28-06-PLAN.md:78-118`): pre-gate confirmation — runs the structural tests,
  confirms no tracking write happened between the packet commit and the gate, appends a `RED-OBSERVATIONS.md`
  entry, commits alone.
- **28-06 Task 2** (`28-06-PLAN.md:120-211`): the actual `checkpoint:human-verify gate="blocking"`
  task. An executor that reaches it does **nothing but return** `## CHECKPOINT REACHED`
  (`28-06-PLAN.md:161-169`) — it never calls `AskUserQuestion` and never edits the record. The
  orchestrator alone asks each item in a **separate** `AskUserQuestion` call, writes the ruling
  fields verbatim with a provenance line, checks the structural tests still pass, confirms zero CR
  bytes, and commits the ruling record **alone** (`28-06-PLAN.md:171-207`).

**`ruling_record_problems` expects, of a record (`src/hayes_verify/demo1a_profile_consumption_gate.py:171-208`):**
normalize CRLF/CR to LF first; find every line matching the ruling-section heading pattern (i.e. every
`### Developer Ruling` occurrence); for each section, take the body from the line after the heading to
the next heading of any level; report `NO_RULING_SECTION` if there is no heading at all,
`RULING_SECTION_EMPTY: <n>` for an all-blank body, `RULING_SECTION_NOT_YET_RULED: <n>` for a body
containing the `NOT_YET_RULED_SENTINEL`. A record with one ruled and one unruled section reports
exactly one problem, not zero — this is what makes D29-11's "a partial ruling closes only its own
item" mechanically checkable. **D29-11 gives two items (the live target contract, the live package
schema)** — Phase 29's gate record needs exactly two `## <ID> — <title>` sections, each with exactly
one `### Developer Ruling` heading, mirroring Phase 28's two-item shape more closely than Phase 21's
twenty-item shape.

## Architecture Patterns — Objective 6: Phase 28 Hazards Carried Forward

`28-01-PLAN.md:66-101`'s "Standing hazards" bind every later Phase 28 plan; the applicable subset for
Phase 29 (H9, which forbade *any* new `src/`/`schemas/`/`tests/fixtures/` file, does **not** carry
forward — Phase 29's whole point is to add such files; it is included below only as a **contrast**,
struck through, so the planner does not mistakenly import it):

- **H1 Interpreter (T-1-28).** `./.venv/Scripts/python.exe` always. Test command form:
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file> [-k <expr>]`
  (`28-01-PLAN.md:68-70`).
- **H2 EMS sibling.** No command string names the EMS sibling path literally; not relevant to Phase
  29 unless a test reaches `demo1a_git_reader` (unlikely — schema/loader work needs no git reads).
- **H3 Protected worktree (T-1-11).** Never `git clean`/`reset`/`stash`/`checkout --`/`restore`.
  Never `ruff check --fix` or repo-wide ruff.
- **H4 Lint contract.** Lint only edited files:
  `./.venv/Scripts/python.exe -m ruff check <edited files>`, then run
  `tests/test_lint_line_length_regression.py` — ruff-clean alone is not the lint contract
  (`28-01-PLAN.md:77-79`, and the standing memory note "ruff clean is not the lint contract").
- **H5 pytest.** Never `--basetemp`. Confirm `ps -W | grep -i pytest | grep -v grep` prints nothing
  before every run — one process at a time.
- **H6 Long runs.** Anything expected to exceed 60s runs backgrounded with output to the session
  scratchpad; read the final summary line, never a piped exit code.
- **H7 Tracking by hand.** Never call gsd-sdk `state.*`/`roadmap.*`/`phase.*`/
  `requirements.mark-complete`; never edit `STATE.md`/`ROADMAP.md`/`REQUIREMENTS.md` directly from a
  task (the orchestrator does this by hand at plan boundaries only).
- **H8 Commits.** `git add -- <explicit paths>` only; after each commit,
  `git show --name-status --format= HEAD` lists exactly the task's files.
- ~~H9 No new modules, no widened sets~~ — **does not apply to Phase 29.** Phase 29's entire
  purpose is new files under `src/hayes_verify/`, `schemas/`, and `tests/fixtures/`. The
  Phase-29-specific corollary is narrower and different: no new or edited file under any
  `demo1a_`-prefixed name, and no edit to `demo1a_profile_ancestry.PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`
  or any other declared-path set that governs `demo1a_` namespace files (irrelevant to `demo1b_`
  files by construction, per Objective 2/3 above).
- **H10 Scope.** No network, no GitHub API call, no EMS value set or inferred, nothing under
  `evidence/`.
- **H11 LF only.** Every file written contains no CR byte.
- **H12 Anchors.** Acceptance checks on planning documents use string anchors, never absolute line
  numbers.

Also carried: **the four-round review lesson** (`governance-test-hardening-needs-review-rounds.md`
memory note; Phase 28 took four review rounds, 5→1→1→0 Criticals, each new Critical born inside the
prior fix — keep fixes additive) and **the executor-left-background-run lesson**
(`executor-watchdog-kills-foreground-long-pytest.md` — background every pytest run expected to exceed
60s; a killed agent resumes via SendMessage; an executor may end its turn mid-run reporting
"completed" with 0 commits — verify commits/processes before accepting a summary).

**Phase 28's own governance history window is now bounded at `PHASE_TWENTY_EIGHT_CLOSE_COMMIT`
(`672f31e9d7a595ffde2be4e2b00ea8c874054796`, `tests/test_demo1a_phase28_governance.py:3307`), fixed
per R4-IN-02, never a dynamically-resolved HEAD** — Phase 29 commits cannot enter or disturb any
Phase 28 history-window check, by construction (see Objective 2/3 tables).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Cross-file `$ref` resolution between the demo1b schemas and the shared `$defs` | A hand-written `$ref` string substitution/inlining pass | `referencing.Registry`/`Resource`, exactly as `demo1a_contracts.build_registry` already does (`demo1a_contracts.py:98-114`) | This repository's own docstring names the exact failure mode of *not* doing this (`demo1a_contracts.py:8-14`, the "$ref vacuity trap") — re-deriving that lesson by hand-rolling would reintroduce a fail-open bug this codebase already fixed once |
| Canonical JSON serialization for any digest this phase needs | A fresh `json.dumps(..., sort_keys=True)` call | `hayes_verify.aa4_run_record_sink.serialize_record`, imported directly | D21-05: "one canonical-JSON definition in this repository, not two" |
| Structural "differs only here" comparison between the two package schemas | A generic third-party deep-diff library with no declared-set assertion | A small pure function collecting `(json_pointer, leaf_value)` pairs and asserting the symmetric difference equals a literal, pre-declared tuple | A diff that merely reports "some difference exists" is not a proof under CLAUDE.md's threat-model rule; the declared-set-equality style is this repository's own established convention (`EXPECTED_GROUP_PATHS`, `tests/test_demo1a_certification.py:94-130`) |
| The review-gate record/packet mechanics | A bespoke ad hoc Markdown structure | Mirror `28-05-PLAN.md`/`28-06-PLAN.md`/`27-CHECKPOINT-DEMO1B-GATE.md` exactly, reusing `test_demo1a_certification_gate_record.py`'s generic helpers where they are actually generic (confirm, don't assume) | Every prior gate in this repository (21, 23, 27, 28) uses the identical shape; a novel shape here would be the first divergence and would need its own from-scratch proof of every property the existing pattern already carries |

**Key insight:** nothing in this phase needs a genuinely new technique. Every mechanism Phase 29
needs — schema loading, cross-file `$ref` resolution, declared-set structural proofs, blocking
human-checkpoint mechanics — already exists once in this codebase, proven, and is meant to be mirrored
into a parallel `demo1b_` namespace, never re-derived or edited in place.

## Common Pitfalls

### Pitfall 1: Editing `demo1a_contracts.py` "just to add one more branch"
**What goes wrong:** The obvious, minimal-diff way to support a second schema set is one `if`
branch inside the existing loader. This edits `demo1a_contracts.py`'s bytes.
**Why it happens:** The mirrored logic is genuinely near-identical; adding a branch feels like less
duplication than a whole new module.
**How to avoid:** D29-01 is absolute — `demo1a_contracts.py` must stay byte-identical, enforced by
`tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head`. Create
`src/hayes_verify/demo1b_contracts.py` instead; import the one read-only function
(`demo1a_contracts.load_schema`) it legitimately needs.
**Warning signs:** `git diff --stat -- src/hayes_verify/demo1a_contracts.py` shows any output at all.

### Pitfall 2: Naming a new test file `test_demo1a_live_*.py` instead of `test_demo1b_*.py`
**What goes wrong:** `test_demo1a_live_[^/]+[.]py$` is one of `DEMO1A_ARTIFACT_PATH_PATTERNS`
(`src/hayes_verify/demo1a_checkpoint_ancestry.py:80-88`) and also one of
`TRANSPORT_LIVE_PATH_PATTERNS` (`tests/test_demo1a_phase28_governance.py:3272,3275`) — such a file
would need to be added to `PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS`-style declared sets (T-23-52)
to avoid failing that coverage test, an unnecessary complication.
**Why it happens:** `demo1a_live_` reads naturally as "the demo1a-namespace live variant."
**How to avoid:** Use `demo1b_` prefix everywhere for Phase 29's own new files — verified invisible
to every pin (Objective 2/3 tables above).
**Warning signs:** Any new file whose name starts `demo1a_` for a Phase-29-authored artifact.

### Pitfall 3: Treating `additionalProperties: false` as automatically nested
**What goes wrong:** JSON Schema's `additionalProperties: false` applies only at the object level it
is declared on — a nested object property needs its own `additionalProperties: false` or it silently
admits arbitrary extra keys. `demo1a_target_contract.schema.json:7,16` shows the correct pattern:
declared once at root, and again inside `properties.repository`.
**Why it happens:** Easy to assume one root-level declaration is "the whole document is closed."
**How to avoid:** Every new object-typed subschema in the demo1b target contract (the owner-approval
reference object, the authorization reference object, the repository object) needs its own explicit
`additionalProperties: false`, matching D29-10's instruction that this "holds at every object level."
**Warning signs:** A negative-control test adding an undeclared key to a nested object passes
validation when it should fail.

### Pitfall 4: The trailing-newline / `pattern`-only acceptance gap
**What goes wrong:** Python `re`'s `$` anchor matches immediately before a trailing newline, so a
`pattern`-only string constraint (no `minLength`/`maxLength` pin) can accept a value with an
appended `\n`. This exact defect class is documented in this repository at
`schemas/demo1a_contract_defs.schema.json:12` (`commit_sha`'s own description) and closed generically
by the `no_control_characters` `$defs` entry (`schemas/demo1a_contract_defs.schema.json:14-19`).
**Why it happens:** A `pattern` alone looks sufficient; the anchor-before-newline behavior is
non-obvious.
**How to avoid:** Every new string field in the demo1b schemas that has a fixed length (like
`commit_sha`) needs matching `minLength`/`maxLength`; every variable-length string field (like the
`live_github_api:` source marker) needs the `no_control_characters` `$ref`, exactly as the existing
`fixture:` pattern does (`schemas/demo1a_assessment_package.schema.json:172`).
**Warning signs:** A negative-control test appending `\n` to a valid value still validates.

### Pitfall 5: A `mitigate` threat-model row with no named enforcing check
**What goes wrong:** CLAUDE.md's own threat-model rule — a real defect class this repository has
already shipped three times (T-1-19, T-1-22, T-1-07 per CLAUDE.md's own "Why this rule exists"
section). Writing "the schema enforces X" in a threat table row without naming the exact test
function that proves it is the same failure mode.
**Why it happens:** It reads as equally authoritative prose either way.
**How to avoid:** Every `mitigate` row in Phase 29's plans must name a real test function (that
either already exists or is created by a task in the same plan) or a real schema constraint path;
every `checkpoint:human-verify` row must be disposition `mitigate` only if it is genuinely
`gate="blocking"` and never auto-approvable — see § Validation Architecture and § Security Domain
below for the concrete test-name mapping this phase needs.
**Warning signs:** A threat row's Mitigation Plan cell describes behavior in prose with no test name,
command, or schema JSON pointer.

### Pitfall 6: Forgetting the cross-marker negative control is bidirectional (D29-06)
**What goes wrong:** Testing only "a `fixture:`-marked record is rejected by the demo1b schema"
covers LCONTRACT-01's first half but not the second: "a `live_github_api:`-marked record is rejected
by the demo1a schema" — which requires validating a record **against the untouched demo1a schema**,
proving the *existing* schema's `pattern: "^fixture:..."` (unmodified) already refuses the new
marker by construction, with no code gate added (D29-06 explicitly: "No code gate is added in this
phase").
**Why it happens:** The two directions feel like the same test, mirrored.
**How to avoid:** Two distinct named tests, one per direction, both required by LCONTRACT-01's own
wording ("a fixture-marked record in a live package, and a live-marked record in a fixture package,
are both refused" — ROADMAP `29-...` success criterion 1).
**Warning signs:** Only one of the two directional tests exists.

## Code Examples

### The loader/validator pattern to mirror (read-only reference, `demo1a_contracts.py`)
```python
# Source: src/hayes_verify/demo1a_contracts.py:87-135 (existing, unedited, read-only reference)
def load_schema(name: str) -> dict:
    """Decode and parse the named schema, fresh from disk on every call."""
    return json.loads(_read_schema_bytes(name).decode("utf-8-sig"))


def build_registry(schemas: Mapping[str, dict] | None = None) -> Registry:
    if schemas is None:
        schemas = load_contract_schemas()
    resources = []
    for schema in schemas.values():
        schema_id = schema.get("$id")
        if not schema_id:
            raise ValueError(f"schema has no $id: {schema!r}")
        resources.append((schema_id, Resource.from_contents(schema)))
    return Registry().with_resources(resources)


def schema_errors(
    schema_name: str, document: dict, *, schemas: Mapping[str, dict] | None = None
) -> list[str]:
    resolved_schemas = load_contract_schemas() if schemas is None else schemas
    registry = build_registry(resolved_schemas)
    validator = Draft202012Validator(resolved_schemas[schema_name], registry=registry)
    return sorted(
        f"{error.json_path}: {error.message}" for error in validator.iter_errors(document)
    )
```
A new `src/hayes_verify/demo1b_contracts.py` reproduces this shape with its own `SCHEMA_DIR`
(identical computation), its own `CONTRACT_SCHEMA_NAMES` tuple naming only `demo1b_*` files, its own
`_read_schema_bytes` requiring a `demo1b_` prefix — plus one explicit, read-only call to
`hayes_verify.demo1a_contracts.load_schema("demo1a_contract_defs.schema.json")` to obtain the shared
`$defs` schema for its own `build_registry`-equivalent's resource list.

### The live source-marker pattern (mirrors T-21-24's fixture pattern)
```json
// Source: schemas/demo1a_assessment_package.schema.json:168-174 (existing fixture pattern, for shape reference)
"source": {
  "type": "string",
  "maxLength": 400,
  "pattern": "^fixture:[^ \\t\\r\\n]+$",
  "allOf": [ { "$ref": "demo1a_contract_defs.schema.json#/$defs/no_control_characters" } ],
  "description": "T-21-24: every v4.0 evidence record's source is marked fixture: so it can never be read as live evidence."
}
```
The demo1b equivalent (D29-04) changes only the `pattern` (`^live_github_api:[^ \t\r\n]+$`) and the
`description`; `maxLength: 400` and the `no_control_characters` `$ref` stay identical, per D29-04's
explicit instruction that the live marker "keeps the same rules as `fixture:`."

### The approval/ruling-citation shape to model the target contract's authorization/owner references on
```json
// Source: schemas/demo1a_contract_defs.schema.json:101-116 (existing shared $defs entry)
"ruling_record_citation": {
  "type": "object",
  "additionalProperties": false,
  "required": ["path", "commit"],
  "properties": {
    "path": {
      "allOf": [
        { "$ref": "#/$defs/repository_relative_path" },
        { "pattern": "^[.]planning/" }
      ]
    },
    "commit": { "$ref": "#/$defs/commit_sha" }
  }
}
```
This existing `$defs` entry already validates a `{path, commit}` pair correctly (a `.planning/`-rooted
path plus a 40-hex commit) and can be `$ref`'d directly for D29-08/09's owner-approval and
authorization references — extended (in a demo1b-local `$defs` entry, or inline) with a closed
`item`/`items` const or enum naming `OWNER` (for the owner-approval reference) and `AUTHZ`+`SCOPE`
(for the authorization reference), since the shared `ruling_record_citation` def carries no item-id
field today and D29-08/09 requires one. Reusing `path`/`commit` via `allOf`+`$ref` and adding only the
new `item` field locally is preferable to copying the whole `{path, commit}` shape.

### The declared-set structural-equality style to reuse for D29-02
```python
# Source: tests/test_demo1a_certification.py:94-130, 244-259 (existing pattern, for style reference)
EXPECTED_GROUP_PATHS: Final[dict[str, tuple[str, ...]]] = {
    "contracts": (
        "schemas/demo1a_adoption_manifest.schema.json",
        # ... a literal, hand-declared tuple ...
    ),
    # ...
}

def _derived_group_paths() -> dict[str, tuple[str, ...]]:
    """Read-only: independently re-derived from a `git ls-files` pattern -- never from
    EXPECTED_GROUP_PATHS itself."""
    return {
        "contracts": tuple(sorted((*_ls_files("schemas/demo1a_*.schema.json"), "src/hayes_verify/demo1a_contracts.py"))),
        # ...
    }
```
D29-02's structural-equality test should follow this exact "declared literal set, independently
re-derived, asserted equal" shape — for a JSON-pointer diff between the two package schemas rather
than a file-path set, but the same discipline: a hand-declared tuple of the seven expected-differing
pointers, and a pure recursive-diff function whose result is asserted equal to that tuple.

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|---------------|--------|
| `jsonschema.validate()` with no registry | `Draft202012Validator(schema, registry=Registry().with_resources(...)).iter_errors(document)` | Already this repository's convention since Phase 21 (`demo1a_contracts.py`) | Not a Phase 29 change — inherited, must not regress by using the simpler unregistered form for demo1b schemas |

No external ecosystem change applies here: this phase works entirely inside an already-established,
already-current in-repo convention (Draft 2020-12 + explicit `referencing.Registry`). There is no
"deprecated/outdated" item to flag for this domain.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The demo1b live target contract's owner-approval and authorization reference objects should extend `ruling_record_citation` via `allOf`+`$ref` plus a local `item`/`items` field, rather than being wholly new, uncoupled `$defs` entries | § Code Examples | Low — this is a design recommendation, not a locked decision; the planner may choose a different concrete shape as long as D29-08/09's pinned consts (path, commit, item ids) are present and `additionalProperties: false` holds. Does not affect LCONTRACT-01/02's pass/fail criteria either way |
| A2 | New Phase 29 `.py`/`.schema.json`/`.md` files should each carry the `demo1b_` prefix (not `demo1a_live_`, not unprefixed) | § Common Pitfalls Pitfall 2, § Objective 2 table | Low-moderate — verified against every currently-existing pin by reading source; a future, not-yet-written pin could theoretically be added with a different assumption, but nothing in the current tree contradicts this recommendation |

**If this table is empty:** N/A — two low-risk design recommendations are logged above; neither is a
compliance, security, or retention judgment call requiring user confirmation. Every hard fact
(ruled values, existing pin patterns, library versions) above is `[VERIFIED]` or `[CITED]`, not
`[ASSUMED]`.

## Open Questions (RESOLVED: the plans take both recommendations -- the marker inline in the package schema, the new consts and reference objects inline in the target schema; 29-01/29-02)

1. **Exact demo1b schema/module file names**
   - What we know: D29-01/CONTEXT.md's "Claude's Discretion" leaves this open; `schemas/demo1b_live_source.schema.json`
     is a name already reserved (but not required to be used) by `TRANSPORT_LIVE_PATH_PATTERNS`
     (`tests/test_demo1a_phase28_governance.py:3281,3446`).
   - What's unclear: whether the planner should use `demo1b_live_source.schema.json` as a standalone
     schema (a third file, defining only the marker) or fold the marker constraint directly into
     `demo1b_live_assessment_package.schema.json`'s own `$defs.evidence_record.properties.source`
     (mirroring how `fixture:` lives inline in the demo1a package schema, with no separate
     `demo1a_live_source.schema.json`-equivalent file today).
   - Recommendation: fold it inline, mirroring the demo1a precedent exactly (no separate marker
     schema exists for `fixture:` either) — simpler, and D29-02 already scopes the marker as one of
     the package schema's own declared-difference paths, not a separate contract.

2. **Whether the demo1b target contract needs its own shared `$defs` file**
   - What we know: D29-10's new consts (`repository_host`, `repository_owner`, `repository_name`,
     `contract_kind`, `authority_domain`) and D29-08/09's reference objects are all new shapes with
     no existing `$defs` entry to `$ref` except `commit_sha` (for the SHA) and (optionally, per A1
     above) `ruling_record_citation` (for the two reference objects).
   - What's unclear: whether a `demo1b_contract_defs.schema.json` is warranted for these new,
     demo1b-only definitions, or whether they should live inline in
     `demo1b_live_target_contract.schema.json` directly (a 29-line file today; the demo1a precedent
     is a single flat file with no separate defs file of its own).
   - Recommendation: keep it inline unless a second demo1b schema will also need these same new
     defs (unlikely within Phase 29's two-schema scope) — avoids an unnecessary extra file and an
     unnecessary extra `$ref` hop for definitions used exactly once.

## Environment Availability

Skipped — this phase has no external dependency beyond the already-installed Python venv and its two
already-declared libraries (`jsonschema`, `referencing`), both confirmed present and correctly
versioned in this session (§ Standard Stack). No database, no network service, no CLI tool beyond
`git` (already required and already used throughout this repository) and
`./.venv/Scripts/python.exe -m pytest`.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.x (`pyproject.toml:19`: `pytest>=8,<9`) |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` (`pyproject.toml:26-28`); `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_<file>.py` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` (whole `tests/` tree) — do **not** run this in this research session (per additional_context instruction); background it and expect a 1-8 hour range per the standing memory note on full-suite runtime |

### Phase Requirements → Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| LCONTRACT-01 | Live package schema admits `live_github_api:` marker with `fixture:`'s rules unchanged | unit (schema negative control) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_assessment_package_schema.py` | ❌ Wave 0 |
| LCONTRACT-01 | A fixture-marked record inside the live package is refused | unit (negative control) | same file, `-k cross_marker` | ❌ Wave 0 |
| LCONTRACT-01 | A live-marked record inside the demo1a (fixture) package is refused, by the untouched demo1a schema alone | unit (negative control, validates against `demo1a_contracts.assessment_package_errors` unmodified) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_assessment_package_schema.py -k cross_marker_against_demo1a` | ❌ Wave 0 |
| LCONTRACT-02 | Live target contract admits exactly the ruled tuple shape, `additionalProperties:false` held | unit (schema positive+negative control) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_target_contract_schema.py` | ❌ Wave 0 |
| LCONTRACT-02 | The fixture constants (demo1a target contract, unmodified) still refuse a live tuple | unit (negative control against demo1a schema) | same file, `-k demo1a_refuses_live` | ❌ Wave 0 |
| D29-01 | `demo1a_contracts.py` and both demo1a schemas stay byte-identical | regression (existing) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head` | ✅ exists |
| D29-02 | The two package schemas differ at exactly the declared paths | unit (structural diff) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_assessment_package_schema.py -k declared_paths` | ❌ Wave 0 |
| D29-11 | Gate record/packet structural family (mirrors 28-05's 15 `test_checkpoint_*` tests) | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_review_gate_record.py` | ❌ Wave 0 |

### Sampling Rate
- **Per task commit:** the specific new test file(s) the task just wrote or touched, plus
  `tests/test_lint_line_length_regression.py` (H4).
- **Per wave merge:** every `tests/test_demo1b_*.py` file together, plus
  `tests/test_demo1a_certification.py` (the byte-identical proof) and
  `tests/test_demo1a_phase_governance.py` (the module-count-19 proof) — both regression checks that
  Phase 29 did not accidentally touch `demo1a_`-namespace files.
- **Phase gate:** full suite green before `/gsd-verify-work` (background, 1-8h, read the log's final
  summary line, never a piped exit code — `piped-pytest-exit-code-is-tail-not-pytest.md`).

### Wave 0 Gaps
- [ ] `tests/test_demo1b_live_target_contract_schema.py` — covers LCONTRACT-02
- [ ] `tests/test_demo1b_live_assessment_package_schema.py` — covers LCONTRACT-01, D29-02
- [ ] `tests/test_demo1b_review_gate_record.py` (or similarly named) — covers D29-11's gate mechanics
- [ ] `tests/fixtures/demo1b/contracts/` (or planner's chosen layout) — valid-document fixtures the
  negative-control tests mutate from, mirroring `tests/fixtures/demo1a/contracts/target_contract.valid.json`
  and `.../assessment_package.valid.json`
- [ ] `src/hayes_verify/demo1b_contracts.py` — the loader/validator module itself; no test framework
  gap, but the module the above tests import

## Security Domain

`security_enforcement` is not set in `.planning/config.json` (absent = enabled), so this section is
included, scoped honestly to what this phase actually is: a schema-definition and governance-test
phase with no runtime authentication, session, or access-control surface of its own.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | No | This phase defines no credential-checking code; Phase 30 (TRANSPORT-04) owns credential handling |
| V3 Session Management | No | No session concept anywhere in this phase's scope |
| V4 Access Control | Partial | The `checkpoint:human-verify gate="blocking"` mechanism is this phase's real access-control boundary — only the orchestrator's own `AskUserQuestion`, never a subagent, may write a ruling (CLAUDE.md § Human checkpoints) |
| V5 Input Validation | Yes | `jsonschema` `Draft202012Validator` with `additionalProperties: false` at every object level, `pattern`/`minLength`/`maxLength` on every string field, closed `const`/`enum` on every classification field — this repository's own established convention (`demo1a_contracts.py`, mirrored unmodified by the new `demo1b_contracts.py`) |
| V6 Cryptography | No | This phase adds no cryptographic operation; `sha256` digesting (if used at all) delegates entirely to the already-existing `hashlib`-based `document_sha256`/`serialize_record` pattern, never hand-rolled |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| A live-marked record silently validating against the fixture (demo1a) schema, or vice versa, collapsing the DEMO-1A/DEMO-1B authority-domain boundary | Spoofing / Elevation of Privilege | D29-06's bidirectional negative controls (§ Common Pitfalls Pitfall 6); enforced entirely by the unmodified `pattern` constraints on each schema's own `source` field — no code gate, by design |
| An agent-authored or relayed ruling recorded as the developer's, at D29-11's gate | Spoofing / Repudiation | `checkpoint:human-verify gate="blocking"`, orchestrator-only `AskUserQuestion`, mirroring `28-06-PLAN.md`'s T-28-40 mitigation exactly: the executor's only action at the gate task is to return `## CHECKPOINT REACHED` |
| A `mitigate` threat-model row asserting a schema/test enforcement that does not actually exist | Repudiation | CLAUDE.md's own threat-model rule; every row in this phase's plans must name a real, existing-or-plan-created test function or schema JSON pointer (§ Common Pitfalls Pitfall 5) |
| A trailing-newline or control-character value silently accepted by a `pattern`-only string field | Tampering | The `no_control_characters` `$defs` `$ref`, reused unmodified from `demo1a_contract_defs.schema.json:14-19`, applied to every new variable-length string field in the demo1b schemas |

## Sources

### Primary (HIGH confidence — read directly from the committed tree, this session)
- `src/hayes_verify/demo1a_contracts.py` (full file, 530 lines) — loader/validator/registry pattern
- `schemas/demo1a_target_contract.schema.json` (full file, 29 lines) — target contract shape
- `schemas/demo1a_assessment_package.schema.json` (full file, 322 lines) — package shape
- `schemas/demo1a_contract_defs.schema.json` (full file, 163 lines) — shared `$defs`, including
  `no_control_characters`, `commit_sha`, `ruling_record_citation`
- `src/hayes_verify/demo1a_checkpoint_ancestry.py` (full file, 276 lines) — `DEMO1A_ARTIFACT_PATH_PATTERNS`,
  Phase 22-27 directory pattern
- `src/hayes_verify/demo1a_profile_consumption_gate.py` (lines 1-60, 150-389) — `ruling_record_problems`,
  `blob_at_commit`, gate mechanics
- `tests/test_demo1a_phase_governance.py` (lines 60-260) — `_MODULE_GLOB`, module-count-19 pin
- `tests/test_demo1a_phase28_governance.py` (lines 1-120, 3260-3460) — `TRANSPORT_LIVE_PATH_PATTERNS`,
  `PHASE_TWENTY_EIGHT_CLOSE_COMMIT`, must-match/must-not-match examples
- `tests/test_demo1a_profile_ancestry.py` (lines 190-290) — T-23-52, `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`
- `tests/test_demo1a_certification.py` (lines 1-260) — `EXPECTED_GROUP_PATHS`, `_derived_group_paths`,
  digest-match test
- `docs/demo1a/DEMO_1A_CERTIFICATION.json` (lines 1-80) — measured blob/digest pins for the "contracts" group
- `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` (full file) —
  TARGET/SHA/OWNER/AUTHZ/SCOPE verbatim rulings
- `.planning/phases/21-contracts-the-contracts-review-gate/21-CHECKPOINT-CONTRACTS-REVIEW.md` (lines 1-50) —
  review-gate pattern origin
- `.planning/phases/21-contracts-the-contracts-review-gate/21-REVIEW-PACKET.md` (lines 60-90) —
  "Every constraint, its named test and where it fired RED" table shape
- `.planning/phases/28-w1-diagnosis-blocking-ruling/28-05-PLAN.md` (full file) and `28-06-PLAN.md`
  (full file) — most recent gate mechanics precedent
- `.planning/phases/28-w1-diagnosis-blocking-ruling/28-01-PLAN.md` (lines 64-102) — standing hazards H1-H12
- `.planning/phases/29-live-contracts-schema-widening/29-CONTEXT.md` (full file) — locked decisions D29-01..12
- `.planning/REQUIREMENTS.md` (full file) — LCONTRACT-01/02 wording, traceability table
- `.planning/ROADMAP.md` (Phase 29 section, lines 1533-1549) — goal, depends-on, success criteria
- `CLAUDE.md` (as provided in this session's system context) — threat-model rule, environment invariants,
  scope, scope amendment
- `pyproject.toml` (full file) — dependency versions, pytest/ruff config
- `git log -1 --format="%H %s" e92a5c7ad69653a36d3b977fa19e79033edbba5c` (this session) — confirmed
  ruling commit and message
- `git cat-file -t 42aa362c76980a934fbaa470e603b48c7ef4b0b7` (this session) — confirmed target SHA is
  not a local object (expected: it belongs to the external target repository)
- `./.venv/Scripts/python.exe -c "import importlib.metadata..."` (this session) — confirmed
  `jsonschema` 4.26.0, `referencing` 0.37.0 installed

### Secondary (MEDIUM confidence)
- None — every claim in this document traces to a primary source read in this session.

### Tertiary (LOW confidence)
- None.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — no new packages; versions measured directly from the installed venv
- Architecture: HIGH — every pattern cited is read from the exact file:line it is drawn from, not
  paraphrased from training knowledge
- Pin-collision analysis (Objective 2/3): HIGH — every pattern's source was read and its match
  behavior against `demo1b_` paths reasoned through explicitly, not assumed from naming convention
- Ruled target values (Objective 4): HIGH — re-read verbatim from the ruling record and
  cross-checked against `git log` this session
- Pitfalls: HIGH — every pitfall traces to either a documented defect class already fixed once in
  this codebase (the `$ref` vacuity trap, the trailing-newline gap) or CLAUDE.md's own named
  historical incidents (T-1-19, T-1-22, T-1-07)

**Research date:** 2026-09-28
**Valid until:** This research is tied to the exact committed state of this repository at the time of
writing (no upstream library changed; `demo1a_contracts.py` etc. are internal, stable within this
milestone). Treat as valid for the remainder of Phase 29's planning and execution; re-verify the pin
tables in § Objective 2/3 if any Phase 29 plan is revised after a Phase 30+ commit lands, since those
later phases may add new `demo1b_`-prefixed pins of their own.
