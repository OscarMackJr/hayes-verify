# Phase 4: Run Orchestration — Research

**Researched:** 2026-08-29
**Repository:** `C:\temp\standars\hayes-verify`, branch `planning/aa4-d8-milestone`, HEAD `5dfba8217bcc5565b8cea9e9db8e06f8bbc785f4` [VERIFIED: `git rev-parse HEAD`]
**Domain:** Sealing a schema-conformant `EXECUTION_BLOCKED` run record — the first AA4 module that
genuinely writes to disk and the first whose aggregation can express `PASS`
**Confidence:** HIGH on every measured claim (each carries a `file:line` citation or an executed
command); MEDIUM on the concrete sealed-record schema shape, which 04-CONTEXT.md leaves to Claude's
discretion within named constraints

## Evidence discipline for this document

Sixteen decisions are already locked in `04-CONTEXT.md` (D4-01…D4-16) and are **not** re-litigated
here — this document exists to fill the six unmeasured surfaces 04-CONTEXT.md names, plus re-take
the baseline. Every claim below carries `[VERIFIED: ...]`, `[CITED: file:line]`, or `[ASSUMED]`.

**All commands in this document were run through `./.venv/Scripts/python.exe`**, per `CLAUDE.md`'s
interpreter-binding invariant (T-1-28). `sys.executable` was confirmed as
`C:\temp\standars\hayes-verify\.venv\Scripts\python.exe` today.

No file under `src/`, `tests/`, `schemas/`, or `contracts/` was created or modified during this
research. No live action of any kind was performed. `evidence/` was not created.

---

## Summary

Phase 4 builds `src/hayes_verify/aa4_run_orchestration.py` (pure) + `aa4_run_record_sink.py`
(impure, the write capability) + `aa4_run_record_validator.py`-shaped impurity (the `RecordValidator`
seam) to seal a complete `EXECUTION_BLOCKED` run record as a byte-deterministic, schema-conformant
artifact under `evidence/aa4_runs/`, gitignored by construction. Every structural decision (seam
shape, sink root, golden-record byte comparison, build→validate→write ordering, D-16 vocabulary
ownership, two-tier `UNRESOLVED`/`FAIL` mapping, frozen required-set-of-three, envelope-carries-
digest-not-body, double-enforced ORCH-02, `gate_trail` array, `RecordValidator` seam,
`PASS`-capable-and-refused-at-sealing, double-marked synthetic fixtures, the human checkpoint, and
never-write-to-real-`evidence/`) is already locked by D4-01 through D4-16. This document supplies
what those decisions still need to be planned concretely:

1. **The house style for a new frozen JSON Schema in this repository** is now fully characterized
   from `schemas/aa4_governed_result.schema.json` and `schemas/aa4_one_run_authorization.schema.json`
   — draft 2020-12, `$id` under `https://hayes-verify.local/schemas/…`, `$defs` for repeated shapes,
   `allOf`/`if`/`then` for state-coupling, `additionalProperties: false` at every object level, and
   the exact enum/const idioms Phase 4's new `schemas/aa4_sealed_run_record.schema.json` should copy.
2. **The frozen-schema loader pattern is `aa4_evidence_contract.py` (179 lines), and it is hard-bound
   to the two evidence schemas — it cannot be reused as-is.** Its *shape* (read fresh from disk every
   call, an explicit `referencing.Registry`, an `errors: list[str]` positive-path function returning
   `[]` on success via `iter_errors`, never `validate()` for the governed path) is exactly the
   `RecordValidator` pattern D4-12 needs, with a new directory constant pointed at `schemas/` (not
   `contracts/schemas/`) and, if the sealed-record schema has no cross-file `$ref`, no registry is
   even required — a simpler case than the one this loader solves.
3. **The three upstream governed-envelope shapes are now measured exactly**, from each module's own
   final `return {...}` block: field names, `checks[]` names, `detail` sub-shapes, and the
   `authorization` metadata sub-object `aa4_real_evidence.py` already assembles — this is the
   concrete input Phase 4's fixtures must depict.
4. **Determinism mechanics are already established** at `aa4_evidence_contract.py`'s
   `sha256(json.dumps(..., sort_keys=True))` idiom and `github_collectors.py:66,78`'s identical
   pattern; nothing new needs inventing, only reuse, plus a derived (not random) `run_id`.
5. **The check-enum widening this phase must land first is measured to the value**: it is currently
   **exactly 13** (not 8 → 13 as `04-CONTEXT.md` narrates for the milestone-to-date — Phase 3 already
   did that widening). Phase 4 widens **13 → N**. Critically, **an existing test asserts the enum
   equals exactly the 13-value list** (`test_phase_three_check_enum_is_exactly_thirteen_values`,
   `tests/test_aa4_governed_result_schema.py:201-218`) — this test **must be edited**, not merely
   supplemented, in the same commit that widens the enum, or the phase's first plan breaks a
   pre-existing green test on day one.
6. **The Phase 3 checkpoint gate to copy is fully read**
   (`tests/test_aa4_real_evidence_checkpoint_record.py`, 255 lines) — every constant, function, and
   assertion that is Phase-3-scoped by literal string (`PHASE_DIR`, `RULING_HEADING`) is now
   identified so the Phase 4 sibling changes exactly those two things and nothing else.
7. **The purity-gate mechanics for a phase whose modules genuinely write are already proven**:
   `violator_file_write.py` exists and discriminates on the `open` call in `FORBIDDEN_CALLS`; the
   ten-module network-capable-confinement list from Phase 3's Gate F-2 is captured verbatim; the
   T-2-43 tree-derivation lesson and the `.pytest-temp` exclusion are both directly reusable.
8. **Baseline re-measured today, not copied**: 421 tests pass in 8.95s at HEAD `5dfba8217b`
   (04-CONTEXT.md's cited HEAD `2c6680a5f7` is one commit stale — a docs-only commit landed since).
   `git status --porcelain` is 255 (7 modified + 248 untracked), matching the numstat preservation
   baseline Phase 2/3 used unchanged. `evidence/` remains absent (0 tracked files); `generated/`
   remains 18.

**Primary recommendation:** Build the sealed-record schema and `RecordValidator` following the
`aa4_evidence_contract.py` *pattern* (not import), point its schema directory at `schemas/` (not
`contracts/schemas/`), author the three upstream fixture files from the exact shapes captured in §C
below, and land the check-enum widening — **including the edit to
`test_phase_three_check_enum_is_exactly_thirteen_values`** — as the phase's literal first task.

---

## Project Constraints (from CLAUDE.md)

These bind every Phase 4 plan with the same authority as a locked decision.

| # | Directive | Source | Planner obligation |
|---|-----------|--------|--------------------|
| C-1 | Every `mitigate` STRIDE row must name an executable check (test name, schema constraint, or runnable command) or carry `accept` | `CLAUDE.md` § Threat models | Plan-checker reports an unnamed mitigation as an issue, same class as a missing `verify` |
| C-2 | If a mitigation needs a new gate, a task **in that same plan** must create it, and the cell must say which task | `CLAUDE.md` § What does not satisfy it | No forward-referenced gates |
| C-3 | A `checkpoint:human-verify` is never satisfied by agent-authored text, never auto-approvable, and a partial ruling closes only what was ruled on | `CLAUDE.md` § Human checkpoints | D4-15's checkpoint must follow this exactly |
| C-4 | Always `./.venv/Scripts/python.exe`, never bare `python` (T-1-28) | `CLAUDE.md` § Environment invariants | Every plan command must be interpreter-bound |
| C-5 | Never `git clean`/`reset`/`stash`/`checkout --`; never `ruff check --fix`; never repo-wide `ruff check src tests` (T-1-11) | `CLAUDE.md` § Environment invariants | Lint only files the task edits |
| C-6 | No live run, live evidence acquisition, result persistence beyond sealed-blocked records, GitHub App use, workflow dispatch, push, merge, binding activation | `CLAUDE.md` § Scope | Every criterion checkable by fixture test, code inspection, or written record |

**Worktree state re-measured today** [VERIFIED]: `git status --porcelain` → **255** entries (7
modified outside `.planning/`, 248 untracked), exactly the Phase 2/3 preservation baseline
(`02-06-PLAN.md:272`'s `len(mod)==7 and unt>=248` check). `git diff --numstat` on the seven protected
paths reproduces the exact byte counts Phase 2's preservation attestation recorded
(`examples/pilot_request.json` 5/5, the three `priority2_remaining_*.json` files 2/28, 3/73, 5/7, and
the three scripts 1/1, 11/4, 21/13) — **[VERIFIED today]**, so the Wave 2D workstream is unchanged
since Phase 2 closed. `git diff --quiet -- pyproject.toml` exits 0 [VERIFIED].

## User Constraints (from CONTEXT.md)

<user_constraints>
### Locked Decisions

All sixteen (D4-01…D4-16) are reproduced in full in `.planning/phases/04-run-orchestration/04-CONTEXT.md`
`<decisions>`. In summary, not re-litigated here:

- **D4-01**: write capability lives in a separate impure `aa4_run_record_sink.py` behind a
  `RunRecordSink` Protocol; pure module holds no write capability.
- **D4-02**: sink's default root is `evidence/aa4_runs/`, path-containment guarded, mirroring
  `_require_in_fixture_dir`.
- **D4-03**: one committed golden sealed record, byte-compared, fully deterministic (derived `run_id`,
  injected clock, `sort_keys=True` serializer).
- **D4-04**: build and validate first, then write; a sink failure is a named tier-1 governed stop.
- **D4-05**: AA4 owns its run-state vocabulary as D-16 frozen constants, mapped by a named test onto
  the frozen Wave 2D vocabulary (`contracts/registry/evaluation_status_vocabulary.json`).
- **D4-06**: underlying results are the three upstream governed envelopes via a zero-argument seam;
  D-11's two tiers distinguish `UNRESOLVED` from `FAIL`.
- **D4-07**: required set is exactly three (launcher, runtime, evidence), frozen, not caller-settable.
- **D4-08**: orchestration evaluates the authorization itself, under its own `ORCH_` reason codes,
  importing `normalize_utc_instant` (never reimplementing it).
- **D4-09**: two artifacts — the D-15 governed envelope (carries a digest reference) and a separate
  sealed record validated against its own schema.
- **D4-10**: ORCH-02 enforced twice — disjoint schema enums *and* field-disjoint frozen types (the
  02-03 construct).
- **D4-11**: ORCH-06's trail is an ordered `gate_trail` array, one entry per gate always, outcome enum
  `ENTERED`/`PASSED`/`STOPPED`/`NOT_REACHED`.
- **D4-12**: a `RecordValidator` seam the pure module calls before the sink; never raises; loads the
  schema through the `aa4_evidence_contract.py` loader **pattern**.
- **D4-13**: aggregation is genuinely `PASS`-capable and tested as such (behavioural positive
  control), **and** the sealed record's result field is const-pinned to the blocked vocabulary
  (structural backstop), refused-at-sealing under its own named stop.
- **D4-14**: synthetic run fixtures marked twice — the reserved id prefix (`RESERVED_FIXTURE_ID_PREFIX`
  extended to `run_id`s and upstream-envelope fixture ids) and a self-describing `record_kind`.
- **D4-15**: one `checkpoint:human-verify gate="blocking"` on the scope question (writing to disk,
  aggregation expressing `PASS`); **NOT yet performed**.
- **D4-16**: the test suite never writes to the real `evidence/aa4_runs/`; a named test asserts the
  full suite creates nothing under `evidence/`.

Carried forward, locked, not re-litigated: D-01 (zero new deps, `pyproject.toml` byte-unchanged),
D-02 (capability-by-absence), D-04/D2-05/D3-18 (zero-argument Protocol seams, never `Path`-typed),
D-05 (never raise), D-07/D-17 (evaluate all, report all), D-11 (two-tier precedence), D-15 (shared
envelope schema), D-16 (module-owned frozen vocabulary), D3-16 (never enter
`wave2d_evaluation_result.schema.json`), D3-17 (enum widening lands in the phase's first plan, proven
non-regressing via the subset assertion), CR-02(b) (additive per-code detail).

### Claude's Discretion

- Exact `ORCH_*` reason-code spelling and full `PRIMARY_REASON_PRECEDENCE` ordering within D-11's
  two-tier structure.
- Exact AA4 run-state/execution-state enum members beyond `EXECUTION_BLOCKED`, `UNRESOLVED`, `PASS`,
  `FAIL` — including whether `WARNING`/`NOT_APPLICABLE` appear.
- New check names (13 → N) and their count; sealed-record schema's filename and placement; golden
  fixture's filename.
- Reserved run-id prefix spelling; `record_kind` value vocabulary.
- Protocol signatures beyond the zero-argument-returning-already-read-data constraint:
  `RunRecordSink`, `RecordValidator`, `AuthorizationProvider`, `ClockProvider`, upstream-envelope
  provider.
- Whether `aa4_run_record_sink.py` and the `RecordValidator` implementation are one impure module or
  two; `referencing.Registry` construction.
- Sealed record's non-required fields; `run_id`'s exact derivation (subject to D4-03's determinism
  constraint).
- Test file organisation, fixture layout, plan/wave decomposition.

### Deferred Ideas (OUT OF SCOPE)

- The canonical cross-stream result vocabulary (`PASS`/`FAIL`/`UNRESOLVED`/`EXECUTION_BLOCKED`/
  `NOT_APPLICABLE` published for AA4, Ruby, C++ together) — `state_update.md:44`, v2, PORT-01…04.
  Phase 4 defines AA4's own vocabulary and *maps* to the frozen Wave 2D one; it does not publish a
  cross-stream standard.
- Widening `FORBIDDEN_CALLS` with `read_text`/`read_bytes`/`write_text`/`write_bytes`/`iterdir`/
  `glob`/`rglob` — carried from Phase 3's deferred list, stakes raised here since this is the first
  phase whose modules genuinely write, but still not to be done mid-phase.
- A live `RunRecordSink` and a live `AuthorizationProvider` — out of scope while no run is authorized.
- A generated cross-module reason-code index — Phase 6's review is the right venue.
- Amending the authorization artifact if a grantee of record is ever produced — not an open question,
  no licence to fill `granted_to`.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description (`.planning/REQUIREMENTS.md:45-50`) | Research support |
|----|---------------------------------------------------|-------------------|
| ORCH-01 | Operator can seal a complete blocked run — persists as a complete, schema-conformant record | §A (schema shape), §B (validator/loader mechanics), §D (determinism), §H (sink-root/path-guard pattern already available at `aa4_fixture_evidence_provider.py`) |
| ORCH-02 | Sealed record keeps coverage/execution state distinct from assessment result status | §A (disjoint-enum idiom), §I (field-disjoint frozen-type idiom, `aa4_live_runtime.py:256-337`) |
| ORCH-03 | Sealed record carries authorization id, window, consumed flag | §J (the authorization record's fields are already committed data; `aa4_real_evidence.py:846-853` already assembles an equivalent metadata sub-object) |
| ORCH-04 | No aggregate PASS when any required underlying result is `UNRESOLVED`/`EXECUTION_BLOCKED` | §C (the three upstream envelope shapes to build fixtures from), §K (the vacuity trap and D4-13's positive control) |
| ORCH-05 | Refuses expired-authorization reuse, names expiry | §J (the committed 002 record's exact fields); D4-08's note that expiry and consumed-reuse are different fixtures |
| ORCH-06 | Gate stop leaves auditable trail naming gate + unmet prerequisite | §A (`gate_trail` shape guidance); D4-11 (locked) |
</phase_requirements>

---

## Architectural Responsibility Map

| Capability | Primary tier | Secondary tier | Rationale |
|------------|--------------|----------------|-----------|
| Run-sealing governance decision (which underlying results, which authorization state, which gate outcomes) | Pure decision module `aa4_run_orchestration.py` | — | Must be capability-free to be provable by import closure (D2-05/D3-18 pattern) |
| Writing the sealed record to `evidence/aa4_runs/` | Impure sink module `aa4_run_record_sink.py` | — | `pathlib`/file I/O rejected by `assert_pure` (proven in Phase 3 §E, R2) |
| Sealed-record schema validation | Impure `RecordValidator` implementation | — | `jsonschema`/`referencing` outside `ALLOWED_IMPORTS` |
| Reading the committed/fixture authorization record | Injected `AuthorizationProvider` seam | Impure provider | Same shape as `aa4_real_evidence.AuthorizationProvider`, reused by pattern not import |
| Reading upstream governed envelopes (launcher/runtime/evidence) | Injected zero-argument seam | Impure provider(s) | D4-06: orchestration never calls the three upstream modules directly; envelopes arrive as already-read data |
| Clock (for `collected_at_utc`/`run_id` derivation) | Injected `ClockProvider` seam | Impure provider | `datetime` import rejected by `assert_pure` (Phase 3 §C, R4) |
| Run-state vocabulary mapping to frozen Wave 2D vocabulary | Pure module + a named mapping test | Read-only reach into `contracts/registry/evaluation_status_vocabulary.json` | D4-05; nothing frozen is touched, only read and asserted against |
| Promotion / evaluation-result construction | **Nowhere — structurally absent** | — | Same D3-16 boundary Phase 3 established; carried into Phase 4 by Gate B-1's forbidden-call list |
| Network access | **Nowhere — structurally absent** | — | Phase 4 needs none of the ten network-capable modules (§H) |

---

# A. The sealed-record schema's concrete shape

## The house style, read from the two existing sibling schemas

**[VERIFIED — both files read in full today]**

`schemas/aa4_governed_result.schema.json` (111 lines) and `schemas/aa4_one_run_authorization.schema.json`
(37 lines) establish a consistent, repeatable house style. Every element below is drawn from one or
both, cited by line.

| Idiom | Exact form | Source |
|-------|------------|--------|
| `$schema` | `"https://json-schema.org/draft/2020-12/schema"` | `aa4_governed_result.schema.json:2` |
| `$id` | `"https://hayes-verify.local/schemas/{filename}"` | `:3` — the `$id` mirrors the filename exactly |
| Root type | `"type": "object"`, `"additionalProperties": false` immediately after | `:6-7` |
| `required` | An array of every top-level field, listed in the same order the `properties` block declares them | `:8-18` |
| `const` for a fixed field | `{ "const": "1.0.0" }` — no `type` alongside a `const`, the const alone constrains | `:20`, `aa4_one_run_authorization.schema.json:23` |
| Fixed pattern-matched field | `{ "const": "STATIC" }` for `mode` | `:22` |
| Enum field | `{ "enum": [...] }`, values in the order the milestone introduced them | `:23`, `aa4_one_run_authorization.schema.json:25,33` |
| Nullable-oneOf field | `{ "oneOf": [ {"type": "null"}, {"type": "string", "pattern": "..."} ] }` | `:28-33` (`primary_reason`) |
| Nullable-but-required-present field | `{ "type": ["string", "null"] }` — an **absent key** is a schema violation (tier 1, malformed); an **explicit `null`** validates (tier 2, verified-unattributable) | `aa4_one_run_authorization.schema.json:28-29` (`granted_to`/`granted_by`), documented explicitly in the schema's own `description` at `:5` |
| Array-of-`$ref` field | `{ "type": "array", "items": { "$ref": "#/$defs/reason" } }`, `minItems` added only where the state coupling below requires it | `:24-27`, `:34-38` |
| `$defs` for repeated shapes | `reason`, `check`, `provenance` all under `$defs`, each independently `additionalProperties: false` | `:68-110` |
| State-coupling via `allOf`/`if`/`then` | Two `if`/`then` blocks, each `if` gated on `required: ["state"]` + a `const` match, `then` narrowing `reasons`/`primary_reason` | `:42-67` |
| Cross-field disjointness / const-pinning | *(established in the sibling contracts layer, not this schema)* `wave2d_evaluation_result.schema.json`'s `"promotion_state": {"const": "NOT_PROMOTED"}` against a three-value vocabulary — the pattern D4-13(2) reuses | `contracts/schemas/wave2d_evaluation_result.schema.json` (cited in `03-RESEARCH.md` §B, P1-P3) |
| `description` carrying design rationale | A multi-sentence `description` at the schema root explaining *why* a structural choice was made, not merely what it is | `aa4_governed_result.schema.json:5`, `aa4_one_run_authorization.schema.json:5` |
| Deliberately inert `format` avoided | Neither schema declares `format: "date-time"` anywhere — `aa4_one_run_authorization.schema.json:5` states this explicitly as a design choice, not an omission, because `format` is measured inert in this repository (03-RESEARCH.md G-5) | `aa4_one_run_authorization.schema.json:5` |
| `minLength` in place of `format` for informal well-formedness | `window_start_utc`/`window_end_utc` are `{"type": "string", "minLength": 20}` — a cheap floor, not a real format check; real well-formedness lives in a pure character predicate | `aa4_one_run_authorization.schema.json:26-27` |

## What ORCH-01's schema-conformance and ORCH-06's `additionalProperties: false` at the sealed
record's **own** root require

D4-09 requires the sealed record be independently schema-validated, at **its own root**, separate
from the governed envelope. This means `schemas/aa4_sealed_run_record.schema.json` needs its own
`additionalProperties: false` at the top level — copying `aa4_one_run_authorization.schema.json`'s
shape (a flat object, no `$defs` needed unless `gate_trail` entries are non-trivial enough to
warrant one) is the closer sibling to imitate than `aa4_governed_result.schema.json`, because the
sealed record is a **standalone artifact**, not an envelope wrapping sub-objects with their own
independent lifecycle.

**A worked illustrative shape** [ASSUMED — field names and exact enum values are Claude's discretion
per 04-CONTEXT.md; this shows the *idiom*, not the locked design]:

```jsonc
// Source: house style synthesized from schemas/aa4_governed_result.schema.json and
// schemas/aa4_one_run_authorization.schema.json, both read in full today.
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://hayes-verify.local/schemas/aa4_sealed_run_record.schema.json",
  "title": "AA4 sealed run record",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version", "record_kind", "run_id", "sealed_at_utc",
    "execution_state", "result_state", "authorization",
    "underlying_results", "gate_trail"
  ],
  "properties": {
    "schema_version": { "const": "1.0.0" },
    "record_kind": { "enum": ["SEALED_RUN_RECORD", "FIXTURE_NOT_A_REAL_RUN"] },
    "run_id": { "type": "string", "minLength": 1 },
    "sealed_at_utc": { "type": "string", "minLength": 20 },

    // ORCH-02, D4-10: two REQUIRED fields, disjoint enums, asserted by a named zero-overlap test.
    "execution_state": { "enum": ["EXECUTION_BLOCKED", "EXECUTION_ATTEMPTED"] },
    "result_state": { "enum": ["EXECUTION_BLOCKED"] },   // D4-13(2): const-shaped via a 1-value enum
                                                          // or a literal {"const": "EXECUTION_BLOCKED"}

    // ORCH-03: id + window + consumed flag, the exact three ORCH-03 names.
    "authorization": {
      "type": "object",
      "additionalProperties": false,
      "required": ["authorization_id", "window_start_utc", "window_end_utc", "consumed"],
      "properties": {
        "authorization_id": { "type": "string", "minLength": 1 },
        "window_start_utc": { "type": "string", "minLength": 20 },
        "window_end_utc": { "type": "string", "minLength": 20 },
        "consumed": { "type": "boolean" }
      }
    },

    // D4-07: exactly three, frozen membership -- a schema-level `minItems`/`maxItems` pin plus a
    // pure-module frozen-constant pin (belt-and-suspenders, matching D4-10's own double-enforcement).
    "underlying_results": {
      "type": "array", "minItems": 3, "maxItems": 3,
      "items": { "$ref": "#/$defs/underlying_result" }
    },

    // ORCH-06, D4-11: always all gates, in order, NOT_REACHED included.
    "gate_trail": {
      "type": "array", "minItems": 1,
      "items": { "$ref": "#/$defs/gate_trail_entry" }
    }
  },
  "$defs": {
    "underlying_result": {
      "type": "object", "additionalProperties": false,
      "required": ["source_module", "classification"],
      "properties": {
        "source_module": { "enum": ["aa4_github_app_launcher", "aa4_live_runtime", "aa4_real_evidence"] },
        "classification": { "enum": ["PASS", "FAIL", "UNRESOLVED", "EXECUTION_BLOCKED"] }
      }
    },
    "gate_trail_entry": {
      "type": "object", "additionalProperties": false,
      "required": ["gate", "outcome"],
      "properties": {
        "gate": { "type": "string", "minLength": 1 },
        "outcome": { "enum": ["ENTERED", "PASSED", "STOPPED", "NOT_REACHED"] },
        "unmet_prerequisite": { "type": ["string", "null"] }
      }
    }
  }
}
```

**Why `result_state` is drawn as a single-value enum, not an unconstrained string:** D4-13(2)
requires "the sealed-record schema pins the result field to the blocked vocabulary, with a negative
control proving rejection fires — the `promotion_state: const NOT_PROMOTED` pattern." A single-value
`enum` and a `const` are functionally identical for a single value; either satisfies the cited
pattern, and both need the same negative control (attempt `"PASS"`, assert rejection with the
specific message, mirroring `03-RESEARCH.md`'s P1-P3 probes against `wave2d_evaluation_result.schema.json`).

**The disjointness test D4-10 requires** — modeled directly on `03-RESEARCH.md`'s recommended
form and this repo's existing `test_schema_rejects_unlisted_provenance_key` idiom
(`tests/test_aa4_governed_result_schema.py:131-135`):

```python
# [RECOMMENDATION] test_execution_state_and_result_state_enums_are_disjoint
schema = json.loads(SEALED_RECORD_SCHEMA.read_text(encoding="utf-8-sig"))
execution_values = set(schema["properties"]["execution_state"]["enum"])
result_values = set(schema["properties"]["result_state"]["enum"])
assert execution_values & result_values == set()   # non-vacuous: a shared member fails this
```

**Non-vacuity control, mandatory**: temporarily add a shared member (e.g. `"EXECUTION_BLOCKED"` to
both, or an intentionally-overlapping synthetic pair) and confirm the assertion fails, in the style
every structural gate in this repository carries.

---

# B. The frozen-schema loader and `referencing.Registry` mechanics

## Exactly how `aa4_evidence_contract.py` loads a schema, constructs its Registry, and proves it

**[VERIFIED — read in full, 180 lines]** `src/hayes_verify/aa4_evidence_contract.py`.

The module is organized as five pure functions plus one guarded path-read primitive:

1. **`_read_schema_bytes(name: str) -> bytes`** (`:92-107`) — resolves `CONTRACTS_SCHEMA_DIR / name`,
   asserts the resolved path lies inside the resolved `CONTRACTS_SCHEMA_DIR` (raising
   `SchemaPathOutsideContractsBundleError` otherwise — the `_require_in_repo`/`_require_in_fixture_dir`
   containment discipline applied at this module's own boundary), then `.read_bytes()`.
2. **`_load_schema(name: str) -> dict`** (`:110-111`) — `json.loads(_read_schema_bytes(name).decode("utf-8-sig"))`.
   Note the `utf-8-sig` decode — the established convention across this repo's schema readers
   (`contracts.py:15,23`) because these files may carry a BOM.
3. **`build_registry() -> Registry`** (`:130-146`) — loads **both** schema names it knows about
   (`EVIDENCE_RECORD_SCHEMA_NAME`, `PROVENANCE_ENVELOPE_SCHEMA_NAME`), constructs
   `Registry().with_resources([(name, Resource.from_contents(schema)), ...])`, and returns it. **This
   is hard-coded to exactly two names** — it is not a generic n-schema registry builder.
4. **`evidence_record_errors(record: dict) -> list[str]`** (`:149-159`) — the error-list positive-path
   form: `Draft202012Validator(schema, registry=registry).iter_errors(record)`, returning
   `sorted(error.message for error in ...)`. **Returns `[]` for a valid record — never raises.** This
   is exactly the shape D4-12's `RecordValidator` needs: "returns a verdict dict and never raises."
5. **`validate_evidence_record(record: dict) -> None`** (`:162-169`) — the exception-raising sibling,
   `Draft202012Validator(...).validate(record)`, provided for callers that want it; **the pure
   orchestration module must never call this form** (D-05's never-raise rule).
6. **`frozen_schema_sha256(name)`** / **`pinned_schema_sha256(freeze_key)`** (`:114-127`) — the
   freeze-pin pair. `frozen_schema_sha256` hashes what was actually loaded from disk;
   `pinned_schema_sha256` looks up the same digest by logical key from `contract_freeze.json`,
   **never by the `path` label** (those labels are stale/reversed — a documented, deliberate
   non-fix, see `03-RESEARCH.md` G-7). A test asserting `frozen_schema_sha256(name) ==
   pinned_schema_sha256(key)` is D3-27's freeze-pin proof: it proves the loaded schema **is** the
   committed one, not a local copy drifted from it.

## Is this reusable as-is for a new schema? — Measured: no, but the pattern is directly portable

**[VERIFIED by inspection]** `CONTRACTS_SCHEMA_DIR` is a module-level `Final[Path]` hard-pointed at
`contracts/schemas/` (`:59-61`). `EVIDENCE_RECORD_SCHEMA_NAME` and `PROVENANCE_ENVELOPE_SCHEMA_NAME`
are likewise hard-coded string constants baked into `build_registry()`. There is no parameterized
"load schema X" entry point — every function in this module is specific to the two evidence schemas.

**Consequence for D4-12:** the Phase 4 `RecordValidator` implementation is a **new module** (or a
new function set, per the discretion item on one-vs-two impure modules) that:
- points its own directory constant at `schemas/` (the repo-root schema directory
  `aa4_governed_result.schema.json` and `aa4_one_run_authorization.schema.json` already live in —
  **not** `contracts/schemas/`, which is the frozen Wave 2D bundle Phase 4 must not touch),
- loads `aa4_sealed_run_record.schema.json` by the same `_load_schema`-shaped primitive,
- **does not necessarily need a `Registry` at all** — the sealed-record schema Phase 4 designs is
  self-contained (§A's worked shape has no cross-file `$ref`). If no `$ref` crosses files, calling
  `Draft202012Validator(schema).iter_errors(record)` directly is correct and a `Registry` is
  unneeded ceremony. If the schema does end up referencing another file, the `Registry` pattern
  above is the one to reuse,
- exposes the same `errors: list[str]`-returning, never-raising positive-path function shape, so
  the pure module can call it and receive a list rather than catching an exception,
- gets its own freeze-pin test in the D3-27 style, **but** freeze-pinning is only meaningful once
  the sealed-record schema is itself frozen by a later phase's contract — for Phase 4, the
  equivalent proof is simpler: assert the loaded schema's `sha256` matches a value recorded in the
  test itself (a self-pin), or, more simply, assert the loader reads from the one committed
  `schemas/aa4_sealed_run_record.schema.json` path and no parallel copy exists anywhere in the tree
  (the `test_no_duplicate_contracts_schema_exists_outside_the_frozen_bundle` idiom, generalized).

## What a validator "returning a verdict dict without raising" looks like against `jsonschema`'s API

**[VERIFIED — the exact API surface used today]** Two methods on `Draft202012Validator` matter:

- **`.validate(instance)`** — raises `jsonschema.exceptions.ValidationError` on the **first**
  violation, then stops. This is the exception form; never call it from the pure module (D-05), and
  in this repo it is reserved for callers explicitly opting into raising (`validate_evidence_record`).
- **`.iter_errors(instance)`** — a generator yielding **every** `ValidationError` found, never
  raising itself. `evidence_record_errors` (`:149-159`) consumes it as
  `sorted(error.message for error in validator.iter_errors(record))`, producing a plain
  `list[str]` — empty on success, non-empty with human-readable messages on failure. **This is the
  form D4-12's `RecordValidator.__call__` should wrap**, returning a dict like
  `{"valid": not errors, "errors": errors}` so the pure module gets a governed-shaped verdict rather
  than a bare list, matching every other seam's `dict`-returning contract in this repository (D-04).

**Each `ValidationError.message` is a human string** (e.g. `"'collector_version' is a required
property"`, `"Additional properties are not allowed ('X' was unexpected)"` — both observed verbatim
in Phase 3's probes), not a structured path. If Phase 4 wants the failing JSON Pointer path as well
(useful for `gate_trail`'s `unmet_prerequisite` field), `error.json_path` or `error.absolute_path`
are both available on the same `ValidationError` object `iter_errors` yields — **[ASSUMED — not
executed in this session; `jsonschema` 4.26.0's public `ValidationError` API is documented upstream
to carry both attributes, but this project's own code has never yet read either one, so treat this
as a training-data claim needing a two-line probe before relying on it]**.

---

# C. The three upstream governed-envelope fixtures — exact shapes measured from source

**[VERIFIED — all three modules' final `return {...}` blocks read directly]**. No fixtures exist for
any of the three today (`tests/fixtures/` holds only `aa4_evidence/` and `aa4_purity/` —
[VERIFIED: `ls tests/fixtures/`]). This is real, unbudgeted work Phase 4 must plan for.

## `aa4_github_app_launcher.py` (515 lines)

**Envelope, from `build_github_app_binding`'s return** (`aa4_github_app_launcher.py:505-514`):

```python
{
    "schema_version": "1.0.0",
    "module": "aa4_github_app_launcher",
    "mode": "STATIC",
    "state": governed_state,          # "READY_STATIC" | "BLOCKED"
    "reasons": reasons,               # [] on READY_STATIC
    "primary_reason": primary_reason, # None on READY_STATIC
    "checks": checks,                 # 4 entries: identity, scope, permissions, credential
    "provenance": provenance_detail,  # the 5-key governed provenance
    "detail": {
        "binding": {
            "app_id": APP_ID,                                   # 4738698
            "installation_id": INSTALLATION_ID,                 # 157004879
            "repository_registry_identity": REPOSITORY_REGISTRY_IDENTITY,  # "REPO-001"
            "required_permissions": [...],                      # sorted "name:level" strings
        },
        "scope": scope_detail,
        "permissions": permissions_detail,
        "credential": credential_detail,
    },
}
```

**The exact all-clean `READY_STATIC` record** — verified against the schema, drawn from the existing
committed test fixture `_ready_static_record()` (`tests/test_aa4_governed_result_schema.py:27-43`),
which is already known-schema-valid and uses the module's real check names verbatim:

```python
# Source: tests/test_aa4_governed_result_schema.py:27-43, already schema-valid, cited verbatim.
{
    "schema_version": "1.0.0", "module": "aa4_github_app_launcher", "mode": "STATIC",
    "state": "READY_STATIC", "reasons": [], "primary_reason": None,
    "checks": [
        {"check": "identity", "verdict": "PASS", "reason_codes": []},
        {"check": "scope", "verdict": "PASS", "reason_codes": []},
        {"check": "permissions", "verdict": "PASS", "reason_codes": []},
        {"check": "credential", "verdict": "PASS", "reason_codes": []},
    ],
    "provenance": {
        "collector": "aa4_github_app_launcher", "collector_version": "1.0.0",
        "repository_commit_sha": "0" * 40, "collected_at_utc": "2026-08-28T00:00:00+00:00",
        "command_or_method": "static_binding_check",
    },
    "detail": {},
}
```

Note the test's `detail: {}` is a simplified stand-in used for schema-conformance testing, not the
module's actual runtime `detail` shape (which includes `binding`/`scope`/`permissions`/`credential`
sub-objects per the source above) — Phase 4's fixture should use the **real** detail shape from
`aa4_github_app_launcher.py:493-503`, since D4-06's mapping reads real envelope structure, not the
schema-test's minimized stand-in.

## `aa4_live_runtime.py` (794 lines)

**Envelope, from `build_ctrl039_runtime_binding`'s return** (`aa4_live_runtime.py:784-793`):

```python
{
    "schema_version": "1.0.0", "module": "aa4_live_runtime", "mode": "STATIC",
    "state": governed_state,  "reasons": reasons, "primary_reason": primary_reason,
    "checks": checks,   # 4 entries: tuple_reconstruction, revision_match, request_method, identity_collision
    "provenance": provenance_detail,
    "detail": {
        "binding": {
            "reconstructed": bool, "binding_source_path": str | None,
            "binding_source_ref": str | None, "head_revision": str | None,
        },
        "revision_match": revision_detail,
        "request_method": method_detail,
        "identity_collision": identity_detail,
        "live_source": {
            "source_identity": str | None, "control_identity": str | None,
            "permitted_methods": list[str], "dispatcher_supplied": bool,
        },
    },
}
```

**A schema-valid all-clean READY_STATIC template**, in the same style, using the module's real check
names (`test_phase_two_check_names_validate`, `tests/test_aa4_governed_result_schema.py:138-168`,
already known valid):

```python
{
    "schema_version": "1.0.0", "module": "aa4_live_runtime", "mode": "STATIC",
    "state": "READY_STATIC", "reasons": [], "primary_reason": None,
    "checks": [
        {"check": "tuple_reconstruction", "verdict": "PASS", "reason_codes": []},
        {"check": "revision_match", "verdict": "PASS", "reason_codes": []},
        {"check": "request_method", "verdict": "PASS", "reason_codes": []},
        {"check": "identity_collision", "verdict": "PASS", "reason_codes": []},
    ],
    "provenance": {...same 5-key shape...},
    "detail": {...the real "binding"/"revision_match"/"request_method"/"identity_collision"/"live_source" shape above, all clean...},
}
```

## `aa4_real_evidence.py` (877 lines)

**Envelope, from `acquire_governed_evidence`'s return** (`aa4_real_evidence.py:867-877`), with the
authorization metadata sub-object it assembles at `:846-853` — **this is the single most important
shape for Phase 4**, since ORCH-03's fields already exist in exactly the sub-object form Phase 4's
sealed record needs to echo:

```python
{
    "schema_version": "1.0.0", "module": "aa4_real_evidence", "mode": "STATIC",
    "state": governed_state, "reasons": reasons, "primary_reason": primary_reason,
    "checks": checks,  # 5 entries: authorization, provenance_stamp, contract_conformance, evidence_source, promotion_boundary
    "provenance": provenance_detail,
    "detail": {
        "authorization": {                     # <-- ORCH-03's three fields, already assembled here
            "authorization_id": str | None,
            "window_start_utc": str | None,
            "window_end_utc": str | None,
            "status": str | None,
            "consumed": bool | None,
            "record_kind": str | None,
        },
        "evidence_records": list[dict],
        "evidence_record_count": int,
        "by_code": dict,                       # CR-02(b) additive per-code detail
    },
}
```

**Consequence for D4-08:** because `aa4_real_evidence.py`'s own envelope already carries
`detail.authorization`, Phase 4's orchestration module has a real, measured precedent for exactly the
sub-object shape `ORCH-03` needs on the sealed record — it is not inventing a new shape, it is
reproducing one that already exists one module upstream. Per D4-08, orchestration must still
**evaluate the authorization itself** under its own `ORCH_` codes (not simply copy this sub-object
verbatim, since Phase 4's evaluation must be provably its own code, not Phase 3's) — but the field
**names** to echo onto the sealed record's own `authorization` object are already established by this
precedent, and reusing them (rather than inventing parallel names) keeps the sealed record
recognizable against the envelope shape a reviewer already knows.

**Building an all-clean `READY_STATIC` positive control for this module is more work than the other
two**, because `READY_STATIC` here requires an **active, unexpired, attributable** authorization —
which under D3-07's committed ruling the real `AA4-BLUTO-ONE-RUN-002` record can never provide
(`granted_to`/`granted_by` are explicit `null` by developer ruling). The existing Phase 3 synthetic
fixture `tests/fixtures/aa4_evidence/authorization_synthetic_active_NOT_A_REAL_GRANT.json`
[VERIFIED: file exists] is exactly the input that would drive this module to `READY_STATIC` — Phase
4's own upstream-envelope fixture for `aa4_real_evidence` should be **the resulting envelope**, built
by running the module against that existing synthetic authorization (in a scratch/test context, never
committed as a live run), not a hand-typed envelope guessed at.

## Where these three fixtures live and how they must be marked

Per D4-14, extended from D3-26: place them under a new `tests/fixtures/aa4_run_orchestration/`
directory (sibling to `aa4_evidence/`), name each so its origin is unmistakable (e.g.
`launcher_envelope_ready_static_FIXTURE_NOT_A_REAL_RUN.json`), and ensure none of the three real
module names' authorization or credential fixtures are reachable from these files by construction —
they are envelopes, not authorization records, so D3-26's reserved-prefix guard applies to any
`run_id`/`authorization_id` values embedded inside them, not to the fixture filenames themselves
(which follow their own, Phase-4-owned naming convention).

---

# D. Determinism mechanics for D4-03's golden record

## What in the record could be non-derived — the concrete hazard list

Every one of these was independently identified as a determinism hazard somewhere else in this
repository already; none is new to Phase 4:

| Hazard | Where it has already bitten or been guarded against | Phase 4 consequence |
|--------|-------------------------------------------------------|----------------------|
| `uuid`/random `run_id` | Not yet present anywhere in this repo, but the class is D4-03's explicit named risk | `run_id` must be **derived**, e.g. from the authorization id + a fixed epoch/sequence, never `uuid.uuid4()` |
| Wall-clock read | `datetime` is rejected by `assert_pure` (Phase 3 §C, probe R4) | The pure module cannot read a clock at all; `sealed_at_utc` must come from the injected `ClockProvider` seam, same discipline as Phase 3's `EVIDENCE_CLOCK_*` codes |
| Set iteration order | Not directly measured in this repo, but Python's `set` iteration order is insertion/hash-dependent across runs for non-deterministic hash seeds unless `PYTHONHASHSEED` is fixed | Any place code does `set(...)` before serializing (e.g. `present_codes` in `aa4_real_evidence.py:824-830`) must be converted through the frozen precedence tuple before it reaches the record — exactly the existing pattern (`for code in PRIMARY_REASON_PRECEDENCE if code in present_codes`), never `sorted(list(some_set))` as a substitute unless the tuple ordering is itself what's wanted |
| Dict ordering | CPython dicts preserve insertion order since 3.7 — this is not a live hazard for `json.dumps` **without** `sort_keys=True`, but the established convention in this repo is `sort_keys=True` regardless (see below), so it is moot once that convention is followed |
| Float formatting | No float fields appear anywhere in the schemas Phase 4 touches (`aa4_governed_result.schema.json`, `aa4_one_run_authorization.schema.json` — both string/bool/enum/const/object/array only) [VERIFIED by inspection] | Not a live hazard for this phase — no float field is proposed in §A's worked shape either |
| sha256 of what, over what serialization | Established convention, see below | Reuse directly |

## The established `sort_keys=True` shape — cited by file:line, ready to reuse

**[VERIFIED]** `src/hayes_verify/aa4_evidence_contract.py` does not itself compute a record digest,
but the pattern 04-CONTEXT.md refers to (03-04's `evidence_id` determinism shape) is
`src/hayes_verify/pilots/github_collectors.py:66,78`:

```python
# Source: src/hayes_verify/pilots/github_collectors.py:66,78 (cited verbatim in 03-RESEARCH.md
# "A contract-valid evidence record" code example, itself verified against the contracts schema
# via probe A9 during Phase 3 research).
sha256 = hashlib.sha256(
    json.dumps(observation, sort_keys=True).encode("utf-8")
).hexdigest()
```

`json.dumps(..., sort_keys=True)` is the one fixed serializer already established in this codebase
for producing a deterministic digest input. **[VERIFIED: `hashlib`/`json` are both stdlib, already
used identically elsewhere in this repo — no new dependency.]**

**For D4-03's golden-record byte comparison**, the same discipline extends one level further: the
**entire sealed record**, not just an embedded digest, must serialize identically byte-for-byte on
every run. This means:
- Every dict literal built inside the pure module and the sink must use a fixed key-insertion order
  (Python dict literals preserve source order; this is already how every envelope in this repo is
  constructed — `{"schema_version": ..., "module": ..., ...}` in a fixed order at every `return`
  site measured in §C above), **and**
- The sink's write path must call `json.dumps(record, sort_keys=True, indent=2)` (or an equally
  fixed set of kwargs) exactly once, with no variation between the golden-fixture-generation run and
  test runs. **[RECOMMENDATION]** — pin the exact `json.dumps` kwargs (including `indent`) in a
  single named constant the sink and the golden-fixture-generation script both import, so the two
  paths cannot silently diverge on formatting even though they agree on content.

## `run_id`'s derivation — the constraint, not the value

D4-03 requires `run_id` be "derived rather than random." Given D4-07's frozen required-set-of-three
and D4-08's own authorization evaluation, the natural derivation input is the authorization id itself
(`AA4-BLUTO-ONE-RUN-002` for the real committed record) plus a fixed, injected instant (never
`uuid4`, never `time.time()`). **[ASSUMED — exact derivation formula is Claude's discretion per
04-CONTEXT.md]**; the constraint the golden test enforces is that **the same authorization id +
the same injected clock value always produce the same `run_id` byte-for-byte**, which the golden
fixture comparison itself is the non-vacuity proof for (D4-03: "perturb any seam and the comparison
fails").

---

# E. The `checks[].check` enum widening — measured to the exact current state

## The enum today, verbatim

**[VERIFIED]** `schemas/aa4_governed_result.schema.json:84`, **13 values, in this exact order**:

```
identity, scope, permissions, credential,
tuple_reconstruction, revision_match, request_method, identity_collision,
authorization, provenance_stamp, contract_conformance, evidence_source, promotion_boundary
```

This confirms 04-CONTEXT.md's finding 2 arithmetic is stated milestone-wide ("13 → N" is what remains
for Phase 4; the "8 → 13" step already happened in Phase 3's first plan). **Phase 4 widens 13 → N.**

## The naming convention across the three existing widenings

| Phase | Names added | Shape |
|-------|-------------|-------|
| 1 (`d81c3ea51e`) | `identity`, `scope`, `permissions`, `credential` | noun, singular, lower_snake |
| 2 (`85c5796f8d`) | `tuple_reconstruction`, `revision_match`, `request_method`, `identity_collision` | verb_noun or noun_noun compound, lower_snake |
| 3 (plan 03-01) | `authorization`, `provenance_stamp`, `contract_conformance`, `evidence_source`, `promotion_boundary` | noun or noun_noun, lower_snake, one per requirement family the phase closes |

Phase 4's natural mirror, given ORCH-01…06, is **[RECOMMENDATION]** something in the shape
`sealing`/`record_conformance`/`authorization` *(name collision with Phase 3's `authorization` check —
must be distinguished, e.g. `run_authorization`)*/`aggregation`/`gate_trail`/`persistence` — five or
six names, one per distinct verification concern the sealed record's own `checks[]` array reports.
**Exact names and count are Claude's discretion** (04-CONTEXT.md), but the **collision risk with
Phase 3's existing `authorization` check name is a real, measured hazard**: the enum is a flat set of
strings shared across all four modules' `checks[].check` values, so a bare `"authorization"` re-used
by Phase 4 would be schema-legal but semantically ambiguous to a reader scanning a mixed set of
envelopes — name Phase 4's check distinctly (e.g. `run_authorization`, matching the `ORCH_`-vs-
`EVIDENCE_`-prefix discipline already used for reason codes).

## The subset (`<=`) non-regression pattern to mirror, and the equality test that MUST be edited

**[VERIFIED]** `tests/test_aa4_governed_result_schema.py:171-182` (`test_phase_three_check_names_validate`)
is the pattern to copy verbatim for Phase 4: assert `set(phase_four_check_names) <= set(enum)`, then
build and validate a full record using only the new names.

**Critical, not optional:** `tests/test_aa4_governed_result_schema.py:201-218`
(`test_phase_three_check_enum_is_exactly_thirteen_values`) asserts **equality** —
`enum == [... exactly these 13 values in this exact order ...]`. **This test currently passes** (the
enum is exactly 13 today, [VERIFIED]) **and it will fail the instant Phase 4 widens the enum**,
because `13 → N` breaks the literal 13-element equality check by construction. This is not a
regression Phase 4 introduces by mistake — it is an existing test whose name promises something that
becomes false the moment this phase does its intended job. **The phase's first plan must rename or
rewrite this test in the same commit that widens the enum** (e.g. rename to
`test_phase_three_check_enum_was_exactly_thirteen_values_before_phase_four` asserting the **Phase
1-3 subset**, plus a new `test_phase_four_check_enum_is_exactly_n_values` asserting the new full
equality) — mirroring exactly how each phase's own subset assertions (`phase_one_check_names <=
enum`, `phase_two_check_names <= enum`, both still present and still true at lines 220-228) survive
widening while an equality assertion cannot.

---

# F. The Phase-3 checkpoint gate test to copy

**[VERIFIED — read in full, 255 lines]** `tests/test_aa4_real_evidence_checkpoint_record.py`.

## What is Phase-3-scoped, by exact name

| Constant/function | Phase-3-scoped value | What Phase 4's sibling must change it to |
|--------------------|------------------------|---------------------------------------------|
| `PHASE_DIR` (`:36`) | `REPO_ROOT / ".planning" / "phases" / "03-real-evidence-acquisition"` | `.../04-run-orchestration` |
| `RULING_HEADING` (`:39`) | `"## Checkpoint — ROADMAP criterion 3 (blocking human code inspection)"` | Phase 4's checkpoint heading text, matching whatever the D4-15 task's plan actually titles its ruling section — must match exactly, since `_ruling_section` does a literal substring search |
| `test_phase_contains_at_least_one_checkpoint_plan` non-vacuity assertion (`:145-156`) | Hard-codes `path.name == "03-08-PLAN.md"` as the expected checkpoint-bearing plan | Update to whichever Phase 4 plan number carries the D4-15 checkpoint task (plan/wave decomposition is Claude's discretion, so this string is only known once the plan numbering is fixed) |
| Docstring narrative (`:1-27`) | Recounts the Phase 1 fabrication and Phase 2/3 history | Phase 4's version should retain this narrative (it is the reason the gate exists) but may shorten the historical recap, since the full history is now three phases deep — **do not drop the T-1-07/CR-03 lessons**, only avoid re-narrating Phase 3's own remediation in exhaustive detail |

**Everything else in the file is mechanism, not Phase-3-specific data**, and should be copied
unchanged: `CHECKPOINT_TASK_MARKER`, `VERBATIM_MARKER`, `NOT_PERFORMED_MARKER`, `PARTIAL_MARKER`,
`_APPROVAL_ASSERTION_WORDS`, `_checkpoint_plans()`, `_ruling_section()`,
`_has_nonempty_line_after()` (including its CR-03-derived paragraph-scoping, which is a **general**
lesson, not Phase-3-specific), `_summary_state()`'s four-state classifier, and both test functions'
bodies including all seven non-vacuity controls (`test_every_phase_three_checkpoint_summary_is_in_a_
permissible_state`'s RULED/NOT-PERFORMED/PARTIAL/four-DEFECT-shapes controls at `:195-230`, and
`test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker`'s synthetic-offender
control at `:252-254`).

**Function names should also be renamed** (not merely the module) so a reader distinguishes Phase
3's gate from Phase 4's at a glance — e.g.
`test_every_phase_four_checkpoint_summary_is_in_a_permissible_state`, following the same naming
convention the existing file uses for its own Phase-3-specific name.

---

# G. Purity-gate mechanics for a phase whose modules genuinely write

## `violator_file_write.py` — confirmed to exist and to discriminate correctly

**[VERIFIED — read in full]** `tests/fixtures/aa4_purity/violator_file_write.py`:

```python
from __future__ import annotations
# Forbidden-call violation with no forbidden import: isolates the FORBIDDEN_CALLS branch.

def write_marker_file(path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("marker")
```

This is caught because `open` is one of the nine names in `FORBIDDEN_CALLS`
(`tests/test_aa4_launcher_purity.py:51-63`): `{"__import__", "import_module", "eval", "exec",
"compile", "open", "print", "input", "breakpoint"}`. D4-01's claim — "the write-capability control
D4-01 needs already exists and already discriminates" — is **confirmed exactly as stated**; no new
violator fixture needs authoring for the write-capability class.

**Important scope note:** this fixture catches a **literal `open()` call inside the pure module's own
source**. It does **not** by itself prove `aa4_run_orchestration.py` never writes — that proof is the
combination of (a) this violator control demonstrating the gate detects `open`, and (b) the same
import-closure assertion (`ALLOWED_IMPORTS == {"__future__", "typing"}`) applied to
`aa4_run_orchestration.py` itself, which rules out `pathlib`/`io`/`os` entirely. The two together are
what makes "the pure module cannot write" a proven claim rather than an asserted one — exactly D4-01's
own framing ("import closure still proves the decision module cannot write").

## The ten network-capable modules Phase 3's Gate F-2 asserts absence of — verbatim

**[VERIFIED]** `tests/test_aa4_real_evidence_purity.py:290-299`, the exact frozenset:

```python
{"subprocess", "socket", "http", "urllib", "requests", "httpx", "ftplib", "telnetlib", "smtplib", "asyncio"}
```

Phase 4 is in the same position Phase 3 was: `aa4_run_orchestration.py` (pure), `aa4_run_record_sink.py`
(impure, filesystem-only), and the `RecordValidator` implementation (impure, filesystem + jsonschema
only) need **none** of these ten. **Take the same stronger claim**: assert no file in the Phase 4
surface imports any of the ten, not merely that the impure surface is confined to one file (which
would be the weaker Phase-2-style claim, appropriate only when a module genuinely needs `subprocess`).

## The analyser-identity pin, the sole-importer sweep, and the T-2-43 lesson — mechanism to copy

**[VERIFIED, all read directly]**

- **Analyser-identity pin** (`tests/test_aa4_live_runtime_purity.py:51-59`,
  `test_purity_analyser_is_the_launcher_gates_analyser`): asserts
  `assert_pure.__module__ == "test_aa4_launcher_purity"`,
  `import_closure.__module__ == "test_aa4_launcher_purity"`, and
  `ALLOWED_IMPORTS == frozenset({"__future__", "typing"})`. Guards against a future "fix" pasting a
  local analyser copy. **Phase 4's purity test file needs its own copy of this same pin.**
- **Sole-importer sweep** (`:141-163`, `test_git_provider_module_is_the_only_subprocess_importer_in_phase_two`):
  derives the scan set from the phase's own file surface (never hand-enumerated), asserts
  `len(scan_paths) >= N` as a non-emptiness floor, then asserts the **set** of files importing the
  target module equals exactly `{the one expected impure file}`. **Phase 4's equivalent** would
  assert the set of files calling `open`/writing bytes equals exactly `{"src/hayes_verify/aa4_run_record_sink.py"}`
  (or the two impure files, if `RecordValidator` is implemented separately per the discretion item).
- **The T-2-43 lesson, restated exactly** (`:234-248`): a hand-written file-surface enumeration that
  is only ever compared to itself (`set-equality against PHASE_TWO_FILES_OWNED plus assert
  len(...) == 8`) is "structurally incapable of detecting an omission." The fix, already built and
  proven (`test_phase_two_file_surface_is_derived_from_the_tree`, referenced but not shown in the
  excerpt read), derives the surface from the tree by name-marker search over
  `("schemas", "src/hayes_verify", "tests", "contracts")`, skipping ignored directories, and asserts
  the derivation is non-empty **before** comparing it to the hand-written enumeration. **Phase 4 must
  build this from scratch for its own name markers** (`aa4_run_orchestration`,
  `aa4_run_record_sink`, `aa4_sealed_run_record`, plus whatever the `RecordValidator` module is
  named) — it is not importable, since it is inherently phase-specific data, but the **derivation
  function shape** is directly copyable.
- **`.pytest-temp/` exclusion** (`:265`, `_PHASE_TWO_IGNORED_DIRS = frozenset({"__pycache__",
  ".pytest-temp", ".venv"})`): **[VERIFIED]** `pyproject.toml` still sets
  `addopts = "--basetemp=.pytest-temp"` and `.pytest-temp/` still exists and is populated today
  [VERIFIED: `ls .pytest-temp` — non-empty]. Any Phase 4 tree-derivation gate must exclude this
  directory (plus `__pycache__`, `.venv`, and — new for Phase 4 specifically — the sink's own
  default write root `evidence/`, since a derivation walking `("schemas", "src/hayes_verify",
  "tests", "contracts")` will not reach `evidence/` anyway, but any *future* derivation that widens
  its search roots must exclude it explicitly, or a stray sealed record written by a misconfigured
  test run would corrupt the derived surface).

---

# H. Measured baseline — re-taken today, not copied

**[VERIFIED — commands executed this session under `./.venv/Scripts/python.exe`]**

| Measurement | Value | Command |
|---|---|---|
| HEAD | `5dfba8217bcc5565b8cea9e9db8e06f8bbc785f4` | `git rev-parse HEAD` |
| Full suite | **421 passed in 8.95s** | `./.venv/Scripts/python.exe -m pytest -q` |
| `git status --porcelain` count | **255** (7 modified outside `.planning/`, 248 untracked) | `git status --porcelain \| wc -l` |
| `evidence/` tracked files | **0** | `git ls-files evidence/ \| wc -l` |
| `generated/` tracked files | **18** | `git ls-files generated/ \| wc -l` |
| `pyproject.toml` drift | none, exit 0 | `git diff --quiet -- pyproject.toml` |
| Preserved Wave 2D numstat | byte-identical to Phase 2's recorded baseline (5/5, 2/28, 3/73, 5/7, 1/1, 11/4, 21/13) | `git diff --numstat -- <the seven paths>` |

**Discrepancy with 04-CONTEXT.md's recorded baseline, noted and reconciled:** 04-CONTEXT.md cites
"421 tests passing in 6.58s at HEAD `2c6680a5f7`." Today's HEAD is `5dfba8217b`, one commit ahead
(`git log` shows `5dfba8217b docs(state): record phase 4 context session` as the very next commit
after `2c6680a5f7`, i.e. the commit that recorded 04-CONTEXT.md itself). **The test count (421) is
unchanged; the runtime (8.95s vs 6.58s) is measurement noise, not a regression** — no `src/`,
`tests/`, or `schemas/` file differs between the two commits [reasonable inference from the commit
message being `docs(state):`, not independently diffed in this session — **[ASSUMED]**, low risk].
**421 is the floor Phase 4 must hold**; every plan's `verify` block should assert `421 + N` where `N`
is that plan's own new tests, per D3-30's carried-forward policy.

---

# I. Field-disjoint frozen types — the D2-11 construct, read directly, for D4-10's second enforcement

**[VERIFIED]** `aa4_live_runtime.py:256-295` defines three `NamedTuple` classes —
`FrozenTargetBinding` (7 fields), `LiveEnvironmentSource` (4 fields), `EvidenceRequest` (2 fields) —
whose field **names** are disjoint across all three (`FrozenTargetBinding`'s docstring states this
explicitly: "no field name here appears in either other type, so the three cannot be structurally
confused for one another"). Enforcement is **not** naming discipline alone — `describe_frozen_target_binding`
and `describe_live_environment_source` (`:317-337`) both guard with **exact type identity**,
`type(value) is FrozenTargetBinding` / `type(value) is LiveEnvironmentSource`, refusing a subclass or
a same-shaped anonymous tuple, each returning a `RUNTIME_*_SUBSTITUTION_REFUSED` code on mismatch.

**For D4-10's second enforcement layer**, Phase 4's pure module needs an analogous pair (or more,
depending on how many state-carrying types the design uses) — e.g. an `ExecutionState` type and a
`ResultState` type (or, more likely given the scale, simply two `Final[str]` frozen constant groups
with field-disjoint **usage sites** rather than two full `NamedTuple`s, since the sealed record's
`execution_state`/`result_state` are flat string fields, not composite objects like
`FrozenTargetBinding`). The generalizable lesson from this pattern, independent of exact
implementation: **whatever in-module representation carries `execution_state` and `result_state`
must be structurally incapable of one being assigned into the other's slot** — a shared `str` type
alone does not enforce this (as D4-10's own "Considered and rejected: schema-only" note observes);
either two distinct enum-like frozen sets with a membership-checking helper, or two distinct types
with an exact-identity guard, satisfies the requirement. Exact-identity type guards (this pattern)
are the more direct copy of the cited precedent; a lighter-weight frozen-constant-group + membership
test is also defensible and is **Claude's discretion**.

---

# J. The authorization record — fields already committed, ready to read

**[VERIFIED — both files read in full]**

`schemas/aa4_one_run_authorization.schema.json` (37 lines) already declares exactly the shape
ORCH-03 needs, and `schemas/aa4_one_run_authorization.json` (the committed record of `AA4-BLUTO-ONE-RUN-002`)
is already populated:

```json
{
  "schema_version": "1.0.0",
  "authorization_id": "AA4-BLUTO-ONE-RUN-002",
  "status": "expired",
  "window_start_utc": "2026-08-27T16:29:37Z",
  "window_end_utc": "2026-08-27T17:29:37Z",
  "granted_to": null,
  "granted_by": null,
  "consumed": false,
  "target_id": "REPO-001",
  "control_id": "CTRL-039",
  "record_kind": "AUTHORIZATION_OF_RECORD",
  "note": "..."
}
```

**Directly confirms D4-08's planner note**: `status: "expired"` **and** `consumed: false` on the
committed record — so ORCH-05's "refuses expired reuse" and a hypothetical "refuses consumed reuse"
are **necessarily different test fixtures**, since the one committed record can only ever exercise
the expired path. A `consumed: true` scenario needs a synthetic fixture under the
`FIXTURE-NOT-A-GRANT-` prefix (mirroring the existing
`authorization_synthetic_*_NOT_A_REAL_GRANT.json` fixtures in `tests/fixtures/aa4_evidence/`,
[VERIFIED: six such files already exist there] — Phase 4 can add a
`authorization_synthetic_consumed_NOT_A_REAL_GRANT.json` alongside them, or place it in a
Phase-4-owned fixture directory per the discretion item on fixture layout).

**`record_kind` enum is `["AUTHORIZATION_OF_RECORD", "FIXTURE_NOT_A_REAL_GRANT"]`** [VERIFIED,
`aa4_one_run_authorization.schema.json:33`] — this is the exact vocabulary
`tests/test_aa4_one_run_authorization_artifact.py:59` checks fixtures against
(`record.get("record_kind") != "FIXTURE_NOT_A_REAL_GRANT"` is one of `_fixture_is_offending`'s two
direct assertions). Any new consumed-reuse fixture Phase 4 authors must use this exact value.

**`RESERVED_FIXTURE_ID_PREFIX = "FIXTURE-NOT-A-GRANT-"`** [VERIFIED,
`tests/test_aa4_one_run_authorization_artifact.py:24`], with `_contains_reserved_prefix` (`:64-67`)
checking "no committed artifact outside the fixture directory may carry the reserved prefix" — D4-14
extends this same predicate to sealed `run_id`s and to upstream-envelope fixture ids, per
04-CONTEXT.md's explicit instruction.

---

# K. The ORCH-04 vacuity trap — restated with the concrete positive control it needs

The single sharpest risk in this phase, per 04-CONTEXT.md's own "Specific Ideas" analysis, restated
here with the concrete mechanics now measured:

**The trap:** "Orchestration never emits an aggregate PASS" is trivially true (and trivially
*passable*, vacuously) against a module whose vocabulary has no `PASS` value at all. If Phase 4's AA4
run-state vocabulary is defined with only `EXECUTION_BLOCKED`/`UNRESOLVED`/`FAIL` and never `PASS`,
then ORCH-04's fixture test — "orchestration never emits PASS" — is unfalsifiable: there is no code
path that could produce the forbidden value in the first place, so the test cannot distinguish a
correct suppression mechanism from the complete absence of one. This is the exact WR-04/T-1-19 shape
that has already recurred three times in this project (Phase 1's grep gate, Phase 2's AST gate,
Phase 3's checkpoint).

**D4-13's answer, already locked, restated with what makes it concretely non-vacuous:**

1. **Behavioural positive control**: the aggregation function **must** be able to return `PASS` on
   an all-clean input — which is exactly why §C above measured what an all-`READY_STATIC`,
   all-`PASS`-checks envelope from each of the three upstream modules looks like. Without those three
   fixtures, there is no way to construct the all-clean input this positive control needs, which is
   precisely why 04-CONTEXT.md calls fixture authorship "real work the planner must budget for, not
   a reuse." A parametrized test then flips each of the three underlying results in turn to
   `UNRESOLVED`/`EXECUTION_BLOCKED`/`FAIL` and asserts the aggregate `PASS` disappears each time.
2. **Structural backstop, independent of the behavioural test**: the sealed record's `result_state`
   field is pinned (const or single-value enum, §A) to the blocked vocabulary, so **even if the
   aggregation function were later changed to allow `PASS` through**, sealing a record carrying it
   would fail schema validation — this is the `promotion_state: const NOT_PROMOTED` pattern, whose
   own non-vacuity proof (probes P1-P3 in `03-RESEARCH.md` §B) is directly reusable: attempt
   `"PASS"` and `"UNRESOLVED"` (or whatever the non-blocked values would be) against the const/enum
   and assert both are rejected with the specific `jsonschema` message.

**The reason this needs its own named reason code** (per D4-13's "the refusal needs its own reason
code and its own test"): when the aggregation function *does* compute `PASS` (the behavioural code
path proves it can), sealing must refuse it under an explicit `ORCH_*` stop — e.g.
`ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING` [ASSUMED — exact spelling is Claude's discretion] — **never**
silently downgrading the record to `EXECUTION_BLOCKED`, which per D4-13's own framing would make a
`PASS` computation invisible rather than refused.

---

## Standard Stack

### Core

| Library | Version | Purpose | Why standard here |
|---------|---------|---------|--------------------|
| `jsonschema` | 4.26.0 [VERIFIED: unchanged dependency, `pyproject.toml`] | Draft 2020-12 validation for the new sealed-record schema | Already a hard dependency; used identically by every prior AA4 module |
| `referencing` | bundled with `jsonschema>=4.18` [VERIFIED: prior-phase probe] | Only needed if the sealed-record schema grows a cross-file `$ref` (§B) | Not required for the worked shape in §A, which is self-contained |
| `pytest` | 8.4.2 [VERIFIED: `pytest --version`, unchanged] | Fixture suite | `pyproject.toml` |
| `ruff` | 0.16.3 [VERIFIED: `ruff --version`, unchanged] | Lint | `pyproject.toml` |
| `ast` (stdlib) | — | Gate mechanism for every structural check | Established, `tests/test_aa4_launcher_purity.py:27` |
| `hashlib`, `json`, `pathlib` (stdlib) | — | Digest, serialization, sink path handling | Impure sink module only |

### Alternatives considered

| Instead of | Could use | Tradeoff |
|------------|-----------|----------|
| A `Registry`-backed validator (§B) | A plain `Draft202012Validator(schema).iter_errors(record)` with no registry | **Recommended for Phase 4** if the sealed-record schema has no cross-file `$ref` — simpler, and avoids the `_WrappedReferencingError` vacuity trap (03-RESEARCH.md G-6) entirely by never needing to resolve anything |
| `NamedTuple` field-disjoint types (§I) | Two frozen `Final[frozenset[str]]` vocabularies with a membership-checking helper | Both satisfy D4-10's second enforcement layer; the frozenset form is lighter-weight and arguably more apt for two flat string fields (vs. `FrozenTargetBinding`'s composite-object case) |

**Installation:** none required. **No new third-party package is needed for Phase 4, and none
should be added** (D-01 unchanged: `git diff --quiet -- pyproject.toml` exits 0 today [VERIFIED]).

## Package Legitimacy Audit

**Not applicable — Phase 4 installs no external packages.** Every library it uses is either the
Python standard library or an already-declared dependency whose byte-unchanged state is itself a
Phase 1 gate. Slopcheck was not run: there is no candidate package to check.

**Packages removed due to `[SLOP]`:** none. **Packages flagged `[SUS]`:** none.

---

## Architecture Patterns

### System architecture diagram

```
   operator / fixture                ┌───────────────────────────────────┐
   supplies all seams  ────────────► │  caller (test, out of scope)       │
                                      └──────────────┬──────────────────────┘
                                                     │ injects seams:
                                                     │  AuthorizationProvider, ClockProvider,
                                                     │  3× upstream-envelope providers,
                                                     │  RecordValidator, RunRecordSink
                                                     ▼
   ┌───────────────────────────────────────────────────────────────────────────────┐
   │  aa4_run_orchestration.py     PURE — closure {__future__, typing}             │
   │  ─────────────────────────────────────────────────────────────────────────── │
   │  seal_blocked_run(*, authorization_provider, clock_provider,                 │
   │      launcher_envelope_provider, runtime_envelope_provider,                  │
   │      evidence_envelope_provider, record_validator, sink) -> dict (never raises)│
   │                                                                                │
   │   ┌────────────────┐  ┌──────────────────────────┐  ┌─────────────────┐      │
   │   │ authorization  │  │ D4-06 mapping: each of    │  │ ORCH-04         │      │
   │   │  evaluated     │  │ 3 upstream envelopes ->   │  │ aggregation:    │      │
   │   │  under own     │  │ PASS/FAIL/UNRESOLVED/     │  │ PASS iff all 3  │      │
   │   │  ORCH_ codes   │  │ EXECUTION_BLOCKED         │  │ clean; else     │      │
   │   │  (D4-08)       │  │ (D-11 two-tier, D4-06)    │  │ refused at seal │      │
   │   └───────┬────────┘  └────────────┬──────────────┘  └────────┬────────┘      │
   │           │                        │                          │               │
   │           ▼                        ▼                          ▼               │
   │   gate_trail accumulates: ENTERED/PASSED/STOPPED/NOT_REACHED, ALWAYS all gates│
   │           │                                                                    │
   │           ▼                                                                    │
   │   build sealed-record dict (execution_state, result_state DISJOINT — D4-10)   │
   │           │                                                                    │
   │           ▼  call RecordValidator (D4-12) -- BEFORE any write (D4-04)         │
   │   valid? ──NO──► tier-1 governed stop, record NOT written, in-memory returned │
   │      │YES                                                                     │
   │      ▼  call RunRecordSink (D4-01) -- write to evidence/aa4_runs/ (D4-02)     │
   │   write ok? ──NO──► sink-failure tier-1 stop, record still returned in-memory │
   │      │YES                                                                     │
   └──────┼──────────────────────────────────────────────────────────────────────┘
          │ returns TWO artifacts (D4-09)
          ▼
   ┌────────────────────────────┐         ┌──────────────────────────────────────┐
   │ D-15 governed envelope     │         │ sealed record (its own schema,        │
   │ detail carries run_id +    │◄───────►│ additionalProperties:false at ITS     │
   │ sealed record's sha256     │  digest  │ own root -- schemas/aa4_sealed_       │
   │ (digest reference, not     │  binds   │ run_record.schema.json)               │
   │ the record body)           │  the two │                                        │
   └────────────────────────────┘         └──────────────────────────────────────┘

   ══════════ HARD BOUNDARIES (Gate B-1/B-2/F-2 pattern, carried from Phase 3) ══════════
   ✗ never imports the 3 upstream modules directly (D4-06: envelopes arrive pre-read)
   ✗ never emits wave2d_evaluation_result   ✗ ten network-capable modules (§H)
   ✗ never writes from the PURE module (proven by import closure + violator_file_write.py, §G)
```

Trace the primary case: caller injects seven seams → orchestration evaluates its own authorization
(distinctly from Phase 3's, D4-08) → maps each of the three required upstream envelopes to
PASS/FAIL/UNRESOLVED/EXECUTION_BLOCKED → aggregates (never emitting PASS while any is
UNRESOLVED/EXECUTION_BLOCKED, ORCH-04) → records every gate's outcome in order, always all of them
(ORCH-06) → builds the sealed record with disjoint execution/result state fields (ORCH-02) →
validates before writing (D4-04/D4-12) → writes only on success (D4-01/D4-02) → returns both the
governed envelope (digest reference) and the sealed record.

### Recommended project structure

```
schemas/
└── aa4_sealed_run_record.schema.json     # NEW — Phase 4's own, additionalProperties:false at root

src/hayes_verify/
├── aa4_run_orchestration.py              # NEW  pure decision module
├── aa4_run_record_sink.py                # NEW  the one write-capable impure file (D4-01)
└── (RecordValidator impl -- one file or a function set inside the sink module; discretion, D4-12)

tests/
├── test_aa4_run_orchestration.py         # NEW  behaviour + governed stops
├── test_aa4_run_orchestration_purity.py  # NEW  import closure, network confinement, tree-derived surface
├── test_aa4_run_record_sink.py           # NEW  the impure sink's own tests, tmp_path-injected
├── test_aa4_sealed_run_record_schema.py  # NEW  schema self-valid, disjointness, const-pin negative controls
├── test_aa4_governed_result_schema.py    # MODIFY  += phase-four check names; EDIT the exactly-13 test (§E)
├── test_aa4_run_orchestration_checkpoint_record.py  # NEW  D4-15's sibling of the Phase-3 gate (§F)
└── fixtures/
    ├── aa4_run_orchestration/            # NEW
    │   ├── launcher_envelope_ready_static_FIXTURE_NOT_A_REAL_RUN.json
    │   ├── runtime_envelope_ready_static_FIXTURE_NOT_A_REAL_RUN.json
    │   ├── evidence_envelope_ready_static_FIXTURE_NOT_A_REAL_RUN.json
    │   └── (BLOCKED/FAIL/UNRESOLVED variants of each, per ORCH-04's parametrized flip)
    ├── aa4_runs/                         # NEW — the ONE committed golden sealed record (D4-03)
    │   └── golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json  # name illustrative, discretion
    └── aa4_evidence/                     # EXISTING — add a synthetic consumed-reuse authorization here
        └── authorization_synthetic_consumed_NOT_A_REAL_GRANT.json   # NEW
```

### Pattern 1 — Capability-free module with injected Protocol seams (D2-05/D2-07/D3-18)

**What:** the module defines every Protocol it consumes; live implementations are injected, never
imported. **Source:** `aa4_live_runtime.py:207-254`, `aa4_real_evidence.py:361-417`.
**Critical detail, restated a third time because it is load-bearing every phase:** seams must be
**zero-argument callables returning already-read data**, never `Path`-accepting functions — the
purity gate's measured blind spot (Phase 3 §E, probe R1) makes a `(path: Path)` seam pass
`assert_pure` while holding full filesystem capability.

### Pattern 2 — Never raise, always return the governed envelope (D-05)

**Source:** every module's own `_call_*_provider` wrapper (`aa4_real_evidence.py:419-436`,
`aa4_live_runtime.py:340-360`). The one documented exception is a programming error at a module's
own capability boundary (`SchemaPathOutsideContractsBundleError`,
`aa4_evidence_contract.py:82-89`), which may raise because it signals a bug, not a governance
condition.

### Pattern 3 — Additive per-code detail, never last-write-wins (CR-02(b))

**Source:** `aa4_real_evidence.py:811-822`, `aa4_live_runtime.py:711-712`, both using
`detail_by_code.setdefault(code, {}).setdefault(check_name, ...)`.

### Pattern 4 — The error-list validator that never raises (D4-12's shape)

**Source:** `aa4_evidence_contract.py:149-159`, `evidence_record_errors`. Wraps
`Draft202012Validator(...).iter_errors(record)` into a plain `list[str]`, empty on success. This is
the exact shape a `RecordValidator.__call__` should follow, wrapped one layer further into a small
dict (`{"valid": bool, "errors": [...]}`) so the pure module receives a governed-shaped verdict.

### Pattern 5 — Field-disjoint frozen types with exact-identity guards (D2-11)

**Source:** `aa4_live_runtime.py:256-337`. See §I above for the full analysis and the
lighter-weight frozenset alternative.

### Anti-patterns to avoid

- **Reusing `aa4_evidence_contract.py`'s loader by import.** It is hard-bound to
  `contracts/schemas/` and the two evidence schema names — copy the *pattern*, point a new directory
  constant at `schemas/` (§B).
- **Widening the check enum without editing `test_phase_three_check_enum_is_exactly_thirteen_values`.**
  Breaks a pre-existing green test on day one of the phase (§E).
- **Reusing `"authorization"` as Phase 4's own check name.** Collides semantically with Phase 3's
  existing check of the same name in the shared enum (§E).
- **Hand-typing the three upstream envelope fixtures from imagination.** They must be built from the
  exact `return {...}` shapes measured in §C, or, better, generated by actually running each module
  against a known-good fixture input and capturing the result.
- **Letting `run_id` be a `uuid4()` or a raw wall-clock read.** Breaks D4-03's golden byte comparison
  by construction (§D).
- **A schema-only or behavioural-only defence for ORCH-04.** Vacuous in one direction or the other —
  D4-13 requires both, and both need the all-clean positive control from §C to be non-vacuous (§K).

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---------|-------------|-------------|-----|
| AST import-closure analysis | A new analyser | `assert_pure`/`import_closure`, imported from `test_aa4_launcher_purity` | Proved against nine violator fixtures; a copy silently diverges (§G) |
| JSON Schema validation | Hand-written field checks | `jsonschema.Draft202012Validator.iter_errors` | Already the project convention; the error-list-never-raises shape already exists at `aa4_evidence_contract.py:149-159` |
| File-surface enumeration | A hand-written path list | Tree derivation + set-equality + non-emptiness | T-2-43 is exactly the hand-written-list failure (§G) |
| Digest/serialization determinism | A new hashing scheme | `sha256(json.dumps(..., sort_keys=True))` | Already established at `github_collectors.py:66,78` (§D) |
| Authorization-expiry timestamp comparison | Lexicographic string comparison | `normalize_utc_instant` (`aa4_real_evidence.py:337`), imported | `'Z'` vs `'+00:00'` do not compare correctly as strings (Phase 3 §C); D4-08 already mandates this import |
| Reserved-prefix / synthetic-marking discipline | A new marking convention | `RESERVED_FIXTURE_ID_PREFIX`/`_contains_reserved_prefix`, extended | Already proven, already tested in both directions (§J) |

**Key insight:** as in every prior phase, the *gates* are as much the deliverable as the module.
Every mechanism Phase 4 needs — the analyser, the error-list validator shape, the digest recipe, the
timestamp normalizer, the reserved-prefix marker — already exists in this repository in a proved
form. Reuse by import or by directly-cited pattern, never by blind re-derivation.

## Common Pitfalls

### Pitfall 1 — The ORCH-04 vacuity trap
See §K. **Warning sign:** a threat-model row claiming "no aggregate PASS" with no test that
demonstrates PASS was ever reachable in the first place. **Avoidance:** D4-13's positive control —
an all-clean input built from §C's fixtures must produce `PASS` behaviourally, and the schema must
independently refuse it structurally.

### Pitfall 2 — Editing the enum without editing its own equality-pinning test
See §E. **Warning sign:** the phase's first plan's `verify` block shows a pre-existing test now
failing. **Avoidance:** rewrite `test_phase_three_check_enum_is_exactly_thirteen_values` (rename +
widen its assertion) in the same commit that widens the enum.

### Pitfall 3 — Treating `aa4_evidence_contract.py` as directly reusable
See §B. **Warning sign:** an import of `aa4_evidence_contract` inside a Phase 4 module. **Avoidance:**
copy the pattern into a new module pointed at `schemas/`, not `contracts/schemas/`.

### Pitfall 4 — Non-deterministic `run_id` or serialization order
See §D. **Warning sign:** a golden-record test that is flaky or that the planner "fixes" by relaxing
the byte comparison to a structural one. **Avoidance:** derive `run_id`; fix `json.dumps` kwargs in
one named constant both the sink and the fixture-generation path import.

### Pitfall 5 — Copying the Phase-3 checkpoint file wholesale, including its hard-coded plan name
See §F. **Warning sign:** `test_phase_contains_at_least_one_checkpoint_plan`'s non-vacuity assertion
still checks for `"03-08-PLAN.md"` inside the Phase-4 sibling file. **Avoidance:** update `PHASE_DIR`,
`RULING_HEADING`, and the hard-coded plan-name string together; nothing else needs to change.

### Pitfall 6 — Assuming the committed 002 record can exercise the consumed-reuse path
See §J. **Warning sign:** ORCH-05's fixture test claims to prove "refuses consumed reuse" against
the committed record, which is `consumed: false`. **Avoidance:** author a distinct synthetic
`consumed: true` fixture under the reserved prefix.

## Code Examples

### The error-list `RecordValidator` shape, adapted from the proven pattern

```python
# Pattern source: src/hayes_verify/aa4_evidence_contract.py:149-159, evidence_record_errors.
# Adapted for a schema with no cross-file $ref (schemas/aa4_sealed_run_record.schema.json, §A),
# so no referencing.Registry is constructed -- simpler than the evidence-record case this pattern
# was proven against.
import json
from pathlib import Path
from jsonschema import Draft202012Validator

SCHEMA_DIR = Path(__file__).resolve().parents[2] / "schemas"   # NOT contracts/schemas -- §B
SEALED_RECORD_SCHEMA_NAME = "aa4_sealed_run_record.schema.json"


def _load_schema() -> dict:
    raw = (SCHEMA_DIR / SEALED_RECORD_SCHEMA_NAME).read_bytes()
    return json.loads(raw.decode("utf-8-sig"))


def sealed_record_errors(record: dict) -> list[str]:
    """[] for a valid record -- the positive-path assertion this validator's own test requires."""
    schema = _load_schema()
    validator = Draft202012Validator(schema)
    return sorted(error.message for error in validator.iter_errors(record))
```

### The disjoint-enum non-regression test, adapted from the established idiom

```python
# Pattern source: tests/test_aa4_governed_result_schema.py:131-135
# (test_schema_rejects_unlisted_provenance_key) -- same "attempt the forbidden thing, assert the
# specific rejection message" idiom, applied to ORCH-02's disjointness requirement.
def test_execution_state_and_result_state_enums_are_disjoint():
    schema = _schema()
    execution_values = set(schema["properties"]["execution_state"]["enum"])
    result_values = set(schema["properties"]["result_state"]["enum"])
    assert execution_values & result_values == set()

    # Non-vacuity, mandatory: a synthetic schema with one shared member must fail this assertion.
    synthetic_execution = execution_values | {"SHARED_PROBE_VALUE"}
    synthetic_result = result_values | {"SHARED_PROBE_VALUE"}
    assert synthetic_execution & synthetic_result != set()
```

### Interpreter-bound commands this phase must use

```bash
# Full suite. 421 passed at HEAD 5dfba8217b before any Phase 4 file exists (VERIFIED today).
./.venv/Scripts/python.exe -m pytest -q

# Scoped lint -- NEVER repo-wide, NEVER --fix (CLAUDE.md).
./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_run_orchestration.py \
  src/hayes_verify/aa4_run_record_sink.py \
  tests/test_aa4_run_orchestration*.py tests/test_aa4_run_record_sink.py \
  tests/test_aa4_sealed_run_record_schema.py

# Contract freeze intact -- carried check, must still exit 0.
./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .

# Config drift -- D-01. Exits 0 today (VERIFIED).
git diff --quiet -- pyproject.toml

# D4-16's named test: assert nothing new appears under evidence/ after a full suite run.
git status --porcelain -- evidence/
```

## Runtime State Inventory

Phase 4 is greenfield-additive with one new characteristic no prior AA4 phase had: it introduces a
sink that, if misconfigured, *could* write outside its intended root. Each category is answered
explicitly, per the checklist.

| Category | Items found | Action |
|----------|-------------|--------|
| Stored data | **None yet.** `evidence/` does not exist on disk and holds zero tracked files [VERIFIED today]. Phase 4 is what would first create it, gitignored by construction (D4-02) — but the standing constraint (D4-16) is that no *test* run may create it for real | D4-16's named test must assert this after every full suite run |
| Live service config | **None.** No external service is configured or contacted anywhere in this phase's scope | none |
| OS-registered state | **None.** No scheduled task, service, or daemon registration anywhere in the repo | none |
| Secrets / env vars | **None consumed by Phase 4.** The authorization record carries no secret material; DPAPI/credential paths belong to Phase 1 and are not on Phase 4's surface | none |
| Build artifacts | `__pycache__/` and `.pytest-temp/` exist and are gitignored, both must be excluded from every tree derivation (§G) | exclude in gates |

## Environment Availability

| Dependency | Required by | Available | Version | Fallback |
|------------|-------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | ✓ | CPython 3.12.10 [VERIFIED today] | none — mandatory |
| `jsonschema` | sealed-record validation | ✓ | 4.26.0 (unchanged) | none |
| `referencing` | only if a cross-file `$ref` is added (§B) | ✓ (bundled) | — | Not needed for the worked shape in §A |
| `pytest` | all criteria | ✓ | 8.4.2 (unchanged) | none |
| `ruff` | phase gate | ✓ | 0.16.3 (unchanged) | none |
| `git` | preservation attestation, freeze check | ✓ | used successfully throughout this research | none |
| Filesystem write access to `evidence/` (test-scoped, via `tmp_path` only) | D4-01/D4-16 | ✓ | — | Tests inject `tmp_path`; the real root is never exercised (D4-16) |
| Network | **must NOT be reachable** | intentionally unused | — | n/a — its absence is the requirement |

**Missing with no fallback:** none. **Missing with fallback:** none — every dependency Phase 4
needs is already present and verified.

---

## Validation Architecture

### Test framework

| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 [VERIFIED: `pytest --version`, unchanged since Phase 3] |
| Config file | `pyproject.toml` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` |
| Import mode | default `prepend`; **no** `tests/__init__.py`, **no** `conftest.py` (unchanged, G-2 from Phase 3, re-verified: [VERIFIED: neither exists today]) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py tests/test_aa4_run_orchestration_purity.py -q` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q` |
| Baseline | **421 tests passing in 8.95s** at HEAD `5dfba8217b` [VERIFIED today] |

### Phase requirements → test map

| Req | Behaviour | Type | Automated command | File exists? |
|-----|-----------|------|--------------------|---------------|
| ORCH-01 | Sealing a complete `EXECUTION_BLOCKED` run persists a schema-conformant record rather than failing to persist | unit | `pytest tests/test_aa4_run_orchestration.py::test_seal_blocked_run_persists_a_schema_conformant_record -x` | ❌ Wave 0 |
| ORCH-01 | A sink write failure is a named tier-1 governed stop; the complete record is still returned in-memory | unit | `pytest tests/test_aa4_run_orchestration.py::test_sink_failure_is_a_governed_stop_not_a_raise -x` | ❌ Wave 0 |
| ORCH-01 | D4-03's golden sealed record byte-compares against the committed fixture | unit | `pytest tests/test_aa4_run_orchestration.py::test_sealed_record_matches_the_golden_fixture_byte_for_byte -x` | ❌ Wave 0 |
| ORCH-01 | D4-16: a full suite run creates nothing under the real `evidence/` root | structural | `pytest tests/test_aa4_run_record_sink.py::test_full_suite_never_writes_the_real_evidence_root -x` (or equivalent tree-diff check) | ❌ Wave 0 |
| ORCH-02 | Sealed record's `execution_state` and `result_state` enums are disjoint by construction | schema | `pytest tests/test_aa4_sealed_run_record_schema.py::test_execution_state_and_result_state_enums_are_disjoint -x` | ❌ Wave 0 |
| ORCH-02 | In-module representation cannot substitute one state for the other (D4-10's second layer) | unit | `pytest tests/test_aa4_run_orchestration.py::test_execution_state_and_result_state_are_not_interchangeable -x` | ❌ Wave 0 |
| ORCH-03 | Sealed record carries `authorization_id`, window, `consumed` — schema requires all three | schema | `pytest tests/test_aa4_sealed_run_record_schema.py::test_authorization_metadata_fields_are_required -x` | ❌ Wave 0 |
| ORCH-03 | Sealed record's authorization sub-object matches the committed `AA4-BLUTO-ONE-RUN-002` fields exactly | unit | `pytest tests/test_aa4_run_orchestration.py::test_authorization_metadata_matches_the_committed_record -x` | ❌ Wave 0 |
| ORCH-04 | Aggregation returns `PASS` on an all-clean synthetic fixture set (D4-13's positive control) | unit | `pytest tests/test_aa4_run_orchestration.py::test_aggregation_returns_pass_on_an_all_clean_input -x` | ❌ Wave 0 |
| ORCH-04 | Flipping any one of the three underlying results to `UNRESOLVED`/`EXECUTION_BLOCKED`/`FAIL` removes `PASS` | unit, parametrized | `pytest tests/test_aa4_run_orchestration.py::test_pass_is_suppressed_when_any_underlying_result_is_not_clean -x` | ❌ Wave 0 |
| ORCH-04 | A `PASS`-shaped result_state value is refused by the schema (structural backstop) | schema | `pytest tests/test_aa4_sealed_run_record_schema.py::test_result_state_rejects_pass -x` | ❌ Wave 0 |
| ORCH-04 | A computed `PASS` aggregate is refused at sealing under its own named reason code, never silently downgraded | unit | `pytest tests/test_aa4_run_orchestration.py::test_pass_aggregate_is_refused_at_sealing_under_its_own_code -x` | ❌ Wave 0 |
| ORCH-05 | Reuse of the expired `AA4-BLUTO-ONE-RUN-002` is refused, naming expiry as the block reason | unit | `pytest tests/test_aa4_run_orchestration.py::test_expired_committed_authorization_is_refused_by_name -x` | ❌ Wave 0 |
| ORCH-05 | Reuse of an already-consumed synthetic authorization is refused, distinctly from expiry | unit | `pytest tests/test_aa4_run_orchestration.py::test_consumed_authorization_is_refused_distinctly_from_expired -x` | ❌ Wave 0 |
| ORCH-06 | Every gate-stop scenario leaves a `gate_trail` entry naming the gate and the unmet prerequisite | unit, parametrized | `pytest tests/test_aa4_run_orchestration.py::test_gate_trail_names_the_gate_and_the_unmet_prerequisite -x` | ❌ Wave 0 |
| ORCH-06 | `gate_trail` always contains one entry per gate, including `NOT_REACHED` gates | unit | `pytest tests/test_aa4_run_orchestration.py::test_gate_trail_is_complete_including_not_reached_gates -x` | ❌ Wave 0 |
| (D3-17 precedent) | Check enum widened 13 → N before any module emits a record; the exactly-13 test updated in the same commit | schema | `pytest tests/test_aa4_governed_result_schema.py::test_phase_four_check_names_validate -x` and the rewritten exactly-13 test | ⚠️ enum test exists today, must be edited (§E) |
| (all) | Pure module import closure is allowlisted | structural | `pytest tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted -x` | ❌ Wave 0 |
| (all) | No network-capable import anywhere in the phase surface | structural | `pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_network_capable_imports_are_confined -x` | ❌ Wave 0 |
| (all) | Sink is the sole file with write-capable calls in the phase surface | structural | `pytest tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four -x` | ❌ Wave 0 |
| (all) | File surface derived from the tree, not enumerated | structural | `pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_file_surface_is_derived_from_the_tree -x` | ❌ Wave 0 |
| D4-14 | Reserved prefix extended to `run_id`s and upstream-envelope fixture ids; both guard directions | structural | `pytest tests/test_aa4_run_orchestration_purity.py::test_reserved_prefix_covers_run_ids_and_envelope_fixtures -x` | ❌ Wave 0 |
| D4-15 | Checkpoint SUMMARY is in a permissible state (Phase-4 sibling of the D3-29 gate, §F) | structural | `pytest tests/test_aa4_run_orchestration_checkpoint_record.py::test_every_phase_four_checkpoint_summary_is_in_a_permissible_state -x` | ❌ Wave 0 |
| (TEST-03, carried) | No key material in any Phase 4 file | structural | `pytest tests/test_aa4_run_orchestration_purity.py::test_phase_four_files_exist_and_carry_no_key_material -x` | ❌ Wave 0 |

**Every structural gate above must carry an inline synthetic non-vacuity control**, per `CLAUDE.md`.

### Sampling rate

- **Per task commit:** `./.venv/Scripts/python.exe -m pytest tests/test_aa4_run_orchestration.py tests/test_aa4_run_orchestration_purity.py -q`
- **Per wave merge:** full suite (`-m pytest -q`) **plus** the scoped ruff command **plus**
  `git diff --quiet -- pyproject.toml` **plus** `git status --porcelain -- evidence/` (D4-16)
- **Phase gate:** full suite green (421 + N), `validate_contract_bundle.py --root .` exit 0, scoped
  lint clean, D4-16's evidence-root check clean, and the mitigation-enforcement audit before
  `/gsd:verify-work`

### Wave 0 gaps

- [ ] `schemas/aa4_sealed_run_record.schema.json` — the new schema, additive-only, `additionalProperties: false` at its own root
- [ ] `schemas/aa4_governed_result.schema.json` — widen check enum **before** any Phase 4 module emits a record
- [ ] `tests/test_aa4_governed_result_schema.py` — add Phase 4 check-name test **and edit** the exactly-13 equality test (§E)
- [ ] `tests/test_aa4_sealed_run_record_schema.py` — schema self-valid, disjointness, const-pin negative controls
- [ ] `tests/test_aa4_run_orchestration.py` — behaviour + governed stops (all six ORCH requirements)
- [ ] `tests/test_aa4_run_orchestration_purity.py` — import closure, network confinement, sole-writer sweep, tree-derived surface, key-material sweep
- [ ] `tests/test_aa4_run_record_sink.py` — the impure sink's own tests, `tmp_path`-injected, D4-16's real-root-untouched assertion
- [ ] `tests/test_aa4_run_orchestration_checkpoint_record.py` — D4-15's Phase-4 sibling of the Phase-3 checkpoint gate
- [ ] `tests/fixtures/aa4_run_orchestration/` — three upstream envelope fixtures (launcher/runtime/evidence), each in a clean and at least one blocked/unresolved/fail variant
- [ ] `tests/fixtures/aa4_runs/` — the one committed golden sealed record (D4-03)
- [ ] `tests/fixtures/aa4_evidence/authorization_synthetic_consumed_NOT_A_REAL_GRANT.json` — new synthetic fixture for the consumed-reuse path (§J)
- [ ] Re-measure the true baseline immediately before Wave 0 begins: `./.venv/Scripts/python.exe -m pytest -q` (421 recorded today, drift is possible before execution starts)

Framework install: **none required** — pytest 8.4.2 and ruff 0.16.3 are present.

### Manual-only verification

D4-15's checkpoint (§F structure) — the scope judgement of whether writing to disk and being able to
express `PASS` stay within the approved static-only scope. Per `CLAUDE.md` § Human checkpoints, an
agent may prepare a recommendation but **may not rule**, and it is never auto-approvable regardless
of `workflow.auto_advance`. If it has not been performed, the correct record is
`RULING NOT PERFORMED` with a reason, and the phase completes honestly on that basis (D3-29's
completion semantics, explicitly carried forward by D4-15).

---

## Security Domain

`security_enforcement` is not set in `.planning/config.json` [VERIFIED: the file contains only
`workflow.use_worktrees` and `workflow._auto_chain_active`], so it is treated as enabled.

### Applicable ASVS categories

| Category | Applies | Standard control here |
|----------|---------|--------------------------|
| V2 Authentication | No | Phase 4 issues no token, authenticates to nothing |
| V3 Session Management | No | No sessions |
| V4 Access Control | **Yes** | The authorization-consumption gate (ORCH-05) is the access-control decision; the required-set-of-three (D4-07) is a fail-closed completeness gate |
| V5 Input Validation | **Yes** | `jsonschema` Draft 2020-12 against the new sealed-record schema (D4-12); disjoint-enum + const-pin structural controls (D4-10, D4-13) |
| V6 Cryptography | **Partial** | `hashlib.sha256` for the digest reference (D4-09) and the golden-record comparison only. No key material, no signing, never hand-rolled |
| V7 Error Handling & Logging | **Yes** | Never raise (D-05); every failure is a returned governed dict; `gate_trail` makes every stop auditable (ORCH-06) |
| V8 Data Protection | **Yes** | D4-02's path-containment guard (mirroring `_require_in_fixture_dir`) prevents the sink writing outside `evidence/aa4_runs/`; D4-16 prevents the test suite from ever exercising the real write path |
| V12 Files & Resources | **Yes** | All filesystem write capability confined to one impure sink module (D4-01), enforced by the purity gate + `violator_file_write.py` (§G) |
| V14 Configuration | **Yes** | `pyproject.toml` byte-unchanged; `contracts/` hash-frozen and untouched by this phase |

### Known threat patterns for this stack

| Pattern | STRIDE | Standard mitigation (with its named enforcer) |
|---------|--------|--------------------------------------------------|
| A PASS aggregate silently downgraded to EXECUTION_BLOCKED, hiding the computation from a reviewer | Repudiation | D4-13's named refusal reason code + `test_pass_aggregate_is_refused_at_sealing_under_its_own_code` |
| ORCH-04's test passing vacuously against a vocabulary with no PASS at all | Repudiation | D4-13's behavioural positive control, requiring §C's all-clean fixtures to exist and drive a real PASS |
| A sink write escaping `evidence/aa4_runs/` via a path-join bug | Tampering | The `_require_in_fixture_dir`-mirrored path-containment guard (D4-02), with traversal-payload negative controls |
| A sealed record written during the test suite polluting the real `evidence/` root | Tampering / Information Disclosure | D4-16's named test asserting a full suite run creates nothing under `evidence/`; `tmp_path`-only injection in every sink test |
| "Could not verify" (UNRESOLVED) conflated with "verified and failed" (FAIL) | Repudiation | D-11's two-tier precedence, reused verbatim from three prior phases' proven discipline (D4-06) |
| Expired-authorization reuse succeeding silently | Elevation of Privilege | ORCH-05's named refusal, D4-08's own authorization evaluation (not inherited from Phase 3) |
| Consumed-authorization reuse mistaken for the expired case | Repudiation | A distinct synthetic fixture and a distinct reason code (§J) |
| execution_state/result_state values swapped or conflated in code | Repudiation | D4-10's double enforcement — disjoint schema enums + field-disjoint in-module types (§I) |
| A synthetic all-clean fixture set mistaken for a real successful AA4 run | Spoofing | D4-14's double-marking (reserved id prefix + `record_kind`), extended from D3-26 |
| A gate that cannot fail (the T-2-43 class) | Repudiation | Mandatory inline synthetic control on every structural gate; tree-derived surfaces |
| Wrong-repository analysis via the sibling worktree | Spoofing | `./.venv/Scripts/python.exe` binding (T-1-28) + the origin guard |

---

## Assumptions Log

| # | Claim | Section | Risk if wrong |
|---|-------|---------|-----------------|
| A1 | The worked sealed-record schema shape (field names, `underlying_result`/`gate_trail_entry` sub-shapes) | §A | Illustrative only, explicitly not locked — low risk if the planner treats it as a house-style example rather than a final design |
| A2 | Five or six new check names, one collision-avoided from Phase 3's `authorization` | §E | Under-naming leaves a verification concern unreported in `checks[]`; over-naming ships a dead enum value; both are cheap to correct before the schema freezes |
| A3 | `error.json_path`/`error.absolute_path` are available on `jsonschema` 4.26.0's `ValidationError` for gate_trail's `unmet_prerequisite` field | §B | Not executed this session — a two-line probe should confirm before a plan depends on it; the sorted-message-list form (already proven) is a safe fallback |
| A4 | `run_id` derived from authorization id + injected clock is the right derivation | §D | Constraint (determinism) is what matters, not the exact formula; any derivation satisfying it is equally valid |
| A5 | The runtime discrepancy between 04-CONTEXT.md's 6.58s and today's measured 8.95s is measurement noise, not a code change | §H | Low risk — test count (421) is unchanged and the intervening commit is `docs(state):`-prefixed, but not independently diffed this session |
| A6 | Exact-identity `NamedTuple` type guards (vs. a lighter frozenset-membership form) is the better fit for D4-10's second layer | §I | Either satisfies the requirement; this is a style judgement flagged explicitly as Claude's discretion |
| A7 | `ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING`-shaped reason code spelling | §K | Cosmetic — exact spelling is Claude's discretion per 04-CONTEXT.md |

**If this table looks long:** every entry above is explicitly flagged by 04-CONTEXT.md as Claude's
discretion, not a locked decision this research invented unilaterally — the assumptions are about
*which reasonable option to illustrate*, not about facts needing verification.

## Open Questions (RESOLVED)

*All three were resolved at plan-writing time on 2026-08-29, each in the direction this section
recommended. The resolving plan and task are named inline below.*

1. **Should the `RecordValidator` implementation live inside `aa4_run_record_sink.py` or as a third,
   separate impure module?**
   **RESOLVED — one impure module.** `04-04-PLAN.md` ships a single `aa4_run_record_sink.py` holding
   the sink, the containment guard, the `SealedRecordValidator`, the serializer, and three sources,
   following `aa4_fixture_evidence_provider.py`'s precedent of grouping several capability classes
   behind one auditable file. Plan 04-08's sole-writer sweep is what keeps that consolidation
   auditable.
   *Known:* D4-12 requires it be impure (jsonschema outside `ALLOWED_IMPORTS`) and D4-04 requires
   build→validate→write ordering, meaning the pure module calls both the validator and the sink as
   two distinct seams regardless of how many files implement them.
   *Unclear:* whether one impure file serving two Protocols, or two separate impure files, better
   matches this repository's existing "one impure file per capability class" convention
   (`aa4_git_object_provider.py` for Git, `aa4_fixture_evidence_provider.py` for fixtures+clock+
   contracts-validation+provenance — note that file already mixes several capability classes in one
   file, so precedent favors consolidation).
   *Recommendation:* one impure module (`aa4_run_record_sink.py`) exposing both the write function
   and the validation function, following `aa4_fixture_evidence_provider.py`'s precedent of grouping
   several capability classes behind one auditable file rather than fragmenting. Explicitly flagged
   as Claude's discretion in 04-CONTEXT.md; take it to plan-writing time, not further research.

2. **Does the sealed-record schema need a `Registry` after all, if `gate_trail` entries or
   `underlying_results` entries grow complex enough to warrant their own named `$defs` referenced
   from a sibling file?**
   **RESOLVED — no `Registry` needed.** `04-02-PLAN.md`'s `schemas/aa4_sealed_run_record.schema.json`
   is self-contained with in-file `$defs` and no cross-file `$ref`; `04-04-PLAN.md`'s
   `SealedRecordValidator` correspondingly constructs no `referencing.Registry`.
   *Known:* §A's worked shape is fully self-contained using in-file `$defs`, requiring no
   cross-file `$ref` and therefore no `Registry`.
   *Unclear:* whether the final design (Claude's discretion) stays self-contained.
   *Recommendation:* keep it self-contained unless a concrete reuse need across schemas emerges —
   every cross-file `$ref` this repository has needed so far (`wave2d_evidence_record.schema.json`
   → `wave2d_provenance_envelope.schema.json`) was reusing a *pre-existing frozen* schema, which does
   not apply here since Phase 4's schema is new and self-owned.

3. **Should the three upstream envelope fixtures be authored by hand, or generated by actually
   running each of the three real modules against known-good inputs and capturing the output?**
   **RESOLVED — generated by running the real modules.** `04-03-PLAN.md` Task 1 generates all six
   upstream envelope fixtures from the modules' own output, and `04-03-PLAN.md` Task 1's
   `test_committed_envelope_fixtures_match_module_output` re-runs each module against the same pinned
   seam inputs and compares, so the fixtures cannot drift into hand-typed approximations.
   *Known:* running the modules is well within the read-only/no-live-run scope fence (these are pure
   modules, no network, no persistence beyond what's captured as a fixture) and produces envelopes
   that are guaranteed schema-conformant by construction, since they come from the actual code path.
   *Unclear:* whether the planner wants this as an explicit plan task (a small script that invokes
   each module with fixture-shaped seam inputs and writes the result to
   `tests/fixtures/aa4_run_orchestration/`) or wants hand-authored JSON matching the shapes in §C.
   *Recommendation:* generate them by running the real modules. This both guarantees conformance and
   demonstrates D4-06's "the envelopes arrive as already-read data" contract is exercised against
   real output, not an approximation of it.

---

## Sources

### Primary (HIGH confidence — read in full or executed today)

- `CLAUDE.md`, `.planning/phases/04-run-orchestration/04-CONTEXT.md` (617 lines, read in full)
- `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md` § Phase 4, `.planning/STATE.md`
- `.planning/phases/03-real-evidence-acquisition/03-RESEARCH.md` (1640 lines, read in full — the
  sibling document this one mirrors), `03-VALIDATION.md`, `03-CONTEXT.md`
- `schemas/aa4_governed_result.schema.json` (111 lines), `schemas/aa4_one_run_authorization.schema.json`
  (37 lines), `schemas/aa4_one_run_authorization.json` (14 lines) — all read in full
- `src/hayes_verify/aa4_evidence_contract.py` (180 lines, read in full)
- `src/hayes_verify/aa4_real_evidence.py` (877 lines — key sections read: 1-135, 320-460, 760-877)
- `src/hayes_verify/aa4_live_runtime.py` (794 lines — key sections read: 1-115, 256-360, 700-794)
- `src/hayes_verify/aa4_github_app_launcher.py` (515 lines — key section read: 460-515)
- `src/hayes_verify/aa4_fixture_evidence_provider.py` (362 lines — grep-located key symbols)
- `tests/test_aa4_launcher_purity.py` (key section read: 1-100), `tests/test_aa4_live_runtime_purity.py`
  (key sections read: 1-70, 141-170, 230-274)
- `tests/test_aa4_governed_result_schema.py` (229 lines, read in full)
- `tests/test_aa4_one_run_authorization_artifact.py` (key section read: 1-70)
- `tests/test_aa4_real_evidence_checkpoint_record.py` (255 lines, read in full)
- `tests/fixtures/aa4_purity/violator_file_write.py` (read in full)
- `contracts/registry/evaluation_status_vocabulary.json` (read in full), `contracts/contract_freeze.json`
  (grep-verified), `contracts/schemas/wave2d_evaluation_result.schema.json` (grep-verified structure)
- `AUTHORITY.md` (19 lines, read in full)
- `handoff.md` (key lines read: 15-25, 90-96), `state_update.md` (key lines read: 40-58)
- `.planning/config.json` (read in full)
- `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-PLAN.md` (key section read: 260-319)

### Executed commands (HIGH confidence — all under `./.venv/Scripts/python.exe` or `git`)

| Command | Result |
|---------|--------|
| `git rev-parse HEAD` | `5dfba8217bcc5565b8cea9e9db8e06f8bbc785f4` |
| `./.venv/Scripts/python.exe -m pytest -q` | 421 passed in 8.95s |
| `git status --porcelain \| wc -l` | 255 |
| `git ls-files evidence/ \| wc -l` | 0 |
| `git ls-files generated/ \| wc -l` | 18 |
| `git diff --numstat -- <seven preserved paths>` | byte-identical to Phase 2's recorded baseline |
| `git diff --quiet -- pyproject.toml` | exit 0 |
| `./.venv/Scripts/python.exe -c "import sys; print(sys.executable)"` | confirms venv interpreter, not the sibling worktree |
| `ls schemas/`, `ls tests/fixtures/`, `ls tests/fixtures/aa4_evidence/`, `ls tests/fixtures/aa4_purity/` | confirmed directory contents cited throughout §A/§C/§G/§J |

### Not consulted

No Context7 lookup, no WebSearch, no WebFetch. Every question in this phase's research scope is
about *this repository's* frozen contracts, locked decisions, and existing gates — the same
conclusion Phase 3's research reached, for the same reason: external documentation could not answer
any of the six unmeasured surfaces 04-CONTEXT.md named.

## Metadata

**Confidence breakdown:**

| Area | Level | Reason |
|------|-------|--------|
| Schema house style (§A) | **HIGH** for the idiom catalogue, **MEDIUM** for the worked illustrative shape | Every idiom cited by line from two files read in full; the worked shape is explicitly illustrative, not locked (Claude's discretion) |
| Loader/Registry mechanics (§B) | **HIGH** | `aa4_evidence_contract.py` read in full; every function's behavior traced to its exact lines |
| Upstream envelope shapes (§C) | **HIGH** | All three modules' final `return` blocks read directly from source, not inferred |
| Determinism mechanics (§D) | **HIGH** for the established pattern, **MEDIUM** for the hazard enumeration's completeness | The `sort_keys=True` pattern is cited exactly; the hazard list is reasoned from measured facts elsewhere in the repo but not independently probed here |
| Enum widening (§E) | **HIGH** | Enum contents and the equality-pinning test both read directly; the "must be edited" consequence is a direct logical consequence, not speculation |
| Checkpoint gate (§F) | **HIGH** | File read in full; every Phase-3-scoped element identified by exact line |
| Purity mechanics (§G) | **HIGH** | Violator fixture read in full; network-module list and sole-importer pattern both read directly |
| Baseline (§H) | **HIGH** | All commands executed this session |
| Field-disjoint types (§I) | **HIGH** | `aa4_live_runtime.py:256-337` read directly |
| Authorization record (§J) | **HIGH** | Both schema and committed record read in full |
| ORCH-04 vacuity trap (§K) | **HIGH** for the mechanism, **inherently forward-looking** for the exact reason-code spelling (discretion) | D4-13 is a locked decision this section explains, not invents |

**Research date:** 2026-08-29
**Valid until:** stable while HEAD is `5dfba8217b` and `contracts/`/`schemas/aa4_governed_result.schema.json`/
`schemas/aa4_one_run_authorization*.json` stay unchanged. Re-verify §E's enum content, §H's baseline
count, and the 255-entry `git status --porcelain` figure if any of those files or the worktree
change before planning begins — 04-CONTEXT.md's own note that "the worktree drifts" is confirmed
correct by this session finding HEAD one commit ahead of 04-CONTEXT.md's own citation.

**Scope attestation.** No live run, live evidence acquisition, result persistence beyond reading
already-committed fixtures, GitHub App use against the target repository, workflow dispatch, push,
merge, or binding activation occurred during this research. No file under `src/`, `tests/`,
`schemas/`, or `contracts/` was created or modified. `evidence/` was not created. Authorization
ledger unchanged: AA4 executions `0`; `AA4-BLUTO-ONE-RUN-002` expired and unused.
