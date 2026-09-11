# Phase 16: Control Support Matrix - Research

**Researched:** 2026-09-11
**Domain:** Internal reconciliation tooling (pure Python + PyYAML + jsonschema), extending Phase 15's
`demo0_*` module family. No new framework, no new external library, no live/network activity.
**Confidence:** HIGH for code shapes and measured facts (all read or executed this session); MEDIUM
for the exact row-builder decomposition (a design choice within CONTEXT.md's already-locked rules);
LOW/none for anything requiring a live run (out of scope by CLAUDE.md § Scope).

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

**Published evaluator surface (§ 7 conditions 4 and 5; CTRL-05)**

- **D16-01**: A row passes #4/#5 only when the registry row AND the code it resolves to are both
  `PUBLISHED`. `src/hayes_verify/evaluator_registry.py` and `evaluator_families/` are untracked, so
  #5 is expected to fail on every row against published authority.
- **D16-02**: `v1_5`'s rows govern; its header/row contradiction (`implementation_state_counts.
  IMPLEMENTED = 3` vs. 24 rows `IMPLEMENTED`/`supported: true`) is a computed, blocking finding.
  `v1_5`'s self-declared `status: "CANDIDATE_FROZEN"` is recorded as its content-declared status.
- **D16-03**: CTRL-05's "tracked rules files" are a measured absence — zero tracked
  `registry/*_rules*.json` on this branch, derived from `git ls-files` at run time, not asserted.
- **D16-04**: The candidate delta is a full shadow classification — the same classifier runs a
  second time with candidate sources admitted, producing a separately labelled `candidate_*` block
  per row plus per-field diffs. A named test proves no `candidate_*` value feeds `demo_eligible`,
  `machine_support_state`, or any published-side count, observed RED first. Publishing the delta is
  out of scope; measuring it is the deliverable.

**EMS-side identity and classification (§ 7 conditions 1-3; deferred from D15-06)**

- **D16-05**: `classification_status: PROVISIONAL` fails condition #2, not #1 (it qualifies scope
  classification, which feeds applicability).
- **D16-06**: Disagreement between `control_catalog.yaml` and `control_scope_registry.yaml` on
  scope/`evidence_authority` fails condition #3 for that row, both paths and values named. Measured
  at the pin: 14 of 80 controls disagree.
- **D16-07**: A per-row control-name mismatch between `control_catalog.yaml` and
  `wave2d/scope.json` fails condition #1. Measured at the pin: 0 mismatches — the planner must prove
  the arm fires by mutation (a renamed control in a mutated catalog kills #1); a green run over real
  data is not evidence the arm works.

**Conditions with no target (§ 7 conditions 2, 6, 7-10)**

- **D16-08**: The ten § 7 conditions are an explicit ten-key `eligibility_conditions` object per row,
  tri-state (`DEMONSTRATED` / `NOT_DEMONSTRATED` / `FAILED`, each with cited evidence).
  `demo_eligible` is computed as "all ten `DEMONSTRATED`". This is a field added beyond § 5's
  nineteen and must be recorded as a recorded addition, citing D15-11 as precedent.
- **D16-09**: #6 (technology supported for the demo target class) is `NOT_DEMONSTRATED` on every
  row, with a fixed reason naming the undefined target class (Phase 17 writes it). No class is
  assumed.
- **D16-10**: The AA3 archive applicability authority
  (`../ems registry/archive_assessment_applicability_authority.json`,
  `EMS-AA3-ARCHIVE-APPLICABILITY-AUTHORITY-1.0.0`) is cited as #2's applicability authority source,
  and its semantics (`CURRENT_POLICY_AGAINST_HISTORICAL_SNAPSHOT`, archive-scoped, requiring a target
  classification that resolves to `APPLICABILITY_UNRESOLVED`) are part of #2's evidence. #2 is
  `NOT_DEMONSTRATED` with both this reason and D16-05's.
- **D16-11**: #7-#10 are `DEMONSTRATED` only by a named, committed test exercising that evaluator's
  behaviour. Agent code inspection does not count. Untracked tests count only in the D16-04 shadow
  classification.

**State and reason precedence (§ 6, § 12; CTRL-02, CTRL-03, CTRL-06)**

- **D16-12**: `machine_support_state` is chosen by one pinned, ordered precedence constant, most
  fundamental gap first: `AUTHORITY_GAP` -> `UNSUPPORTED` -> `EVALUATOR_GAP` -> `COLLECTOR_GAP` ->
  `RUNTIME_ROUTE_GAP` -> `DETECTOR_QUALITY_GAP` -> `HUMAN_REVIEW_REQUIRED` -> `PARTIAL` ->
  `MACHINE_READY`. First match wins; a test pins the tuple's exact value. The registry's
  self-declared `implementation_state` is evidence feeding predicates, never a seed for the state.
- **D16-13**: `MACHINE_READY` iff conditions #3, #4, #5, #7, #8, #9 are all `DEMONSTRATED`. So
  `machine_ready_count >= demo_eligible_count`, distinct numbers. CTRL-03 inversion: an unsupported
  evaluator can never reach `MACHINE_READY` — observed RED first.
- **D16-14**: `HUMAN_REVIEW_REQUIRED` is kept, defined narrowly as a Machine Support value ("the
  machine cannot decide this control"). Human Review is a separate § 12 field. This single shared
  token between the two vocabularies is a documented, test-pinned exception.
- **D16-15**: The seven § 12 concepts are seven fields with closed, pairwise-disjoint vocabularies
  (Applicability, Machine Support = `machine_support_state`, Evidence Sufficiency, Machine Result,
  Human Review, Final Acceptance, Evidence Promotion). The three run-dependent ones carry an explicit
  `NOT_PRODUCED`/`NOT_PERFORMED`-class value, never `null`, never absent. One named check proves
  pairwise disjointness and discharges CTRL-02.

### Claude's Discretion

- `blocking_reason` rendering: lists every non-`DEMONSTRATED` condition, in condition order
  (#1..#10), rendered deterministically (no set/dict iteration order), each naming its cited path or
  value.
- Exact vocabulary tokens for non-Machine-Support § 12 fields and the `NOT_PRODUCED`/`NOT_PERFORMED`
  values, within D16-15's disjointness constraint.
- Schema placement: own `schemas/demo0_*.schema.json` following the `demo0_authority_record.
  schema.json` precedent, and how the candidate block nests.
- Full-suite run budget: prefer per-file runs; any full run must be explicitly budgeted (suite
  runtime measured 8.5-30 min in this tree; concurrent pytest unsafe due to fixed `--basetemp`).

### Deferred Ideas (OUT OF SCOPE)

- Amending REQUIREMENTS.md CTRL-05's "tracked rules files" wording — declined; D16-03 records the
  absence in the artifact instead.
- Assuming a working target class to let #6 discriminate — declined; Phase 17/DEMO-1's job.
- Publishing the untracked Hayes candidate set to close the delta — out of scope per REQUIREMENTS.md.

**Expected outcome, per CONTEXT.md, stated so it is not read as a target.** Under D16-01 (evaluator
code must be `PUBLISHED`, and it is untracked) and D16-05 (catalog `PROVISIONAL` fails #2 on every
row), the published-authority classification very likely yields `demo_eligible_count = 0` and
`machine_ready_count = 0` on all 80 rows. That is a legitimate result per spec § 7/§ 17, computed by
the tooling, never asserted, and no decision may be tuned to move it.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| CTRL-01 | Exactly one row per control, all 19 § 5 fields, six validation assertions computed and emitted | § "The 80-control ID source", § "§ 5 field-by-field sourcing table" below give the exact source for each of the 19 fields and confirm `VALIDATED_CONTROL_IDS` (already computed by Phase 15's `evaluate_population`) is the correct source for the population loop, avoiding re-deriving AUTH-03 |
| CTRL-02 | Every row carries one of the nine § 6 states; a named check proves these never appear in a result-shaped artifact | § "Precedence-tuple pattern to reuse" and § "D16-15's disjointness check" give the reusable pattern (from `demo0_population_gate.POPULATION_BLOCKING_REASONS`) and note this repo has no existing "result-shaped artifact" schema to diff against — Phase 16 must define what "result-shaped" means structurally |
| CTRL-03 | `demo_eligible` requires all ten § 7 conditions; two inversions proven impossible by test, RED first | § "RED-first observation pattern to reuse" gives Phase 15's own template (`15-RED-OBSERVATIONS.md`) and the exact deviation it recorded (a `-k` substring that silently selected zero tests) as a pitfall to avoid when writing the RED capture command |
| CTRL-04 | Demo-eligible count is an output; no literal 15/20/25/80 governs eligibility | § "The literal-80 trap, verified" shows `EXPECTED_CONTROL_COUNT = 80` legitimately exists in the population gate module already reused by this phase, so the planner's check must scope to eligibility logic specifically, not ban the literal from any module the matrix imports |
| CTRL-05 | Published/candidate split reconciled in both directions; eligibility strictly against published authority | § "Verified: registry files are keyed by control_id, not a list" and § "Verified: rules-file and v1_8 tracking status" give the exact measured facts (v1_5/v1_8/v1_8_draft shape, 11 untracked rules files, v1_8 non-draft also untracked) the candidate-delta code must read |
| CTRL-06 | Seven § 12 concepts as distinct fields, no field carries two | § "D16-15's disjointness check" gives the test-writing pattern; § "The shared-token precedent" cites D16-14's own worked example of a documented exception |
</phase_requirements>

## Summary

Phase 16 adds one net-new module family (`src/hayes_verify/demo0_control_support_matrix.py`, or
split further at the planner's discretion) that composes **already-built** Phase 15 primitives —
`demo0_population_gate.evaluate_authoritative_population` (the 80-ID population), `demo0_source_
classifier.classify_from_git_state` / `eligibility_authority_admission` (per-source PUBLISHED/
CANDIDATE/ACTIVATED/UNRESOLVED classification), and `demo0_git_reader.path_git_state` (the git-fact
reader) — into one row per control, evaluated against the ten § 7 conditions and reduced through a
single ordered precedence constant (D16-12) to one of the nine § 6 states. Every design pattern this
phase needs already exists once in this codebase (a precedence tuple with a declared-order constant;
a pure classifier taking pre-resolved booleans; a schema with `if`/`then` cross-field invariants; a
RED-first mutation-kill harness) — Phase 16's job is to apply the same shapes to control rows, not to
invent new ones. Two integration traps are real and measured this session: (1) the enforced-claim
gate (`tests/test_portfolio_enforced_claim_gate.py`) globs `demo0_*.py` automatically but pins the
*module count* (currently 13) and the *stem set* by hand — any new `demo0_*.py` file requires a
matching edit in that test, in the same commit, or CI goes red on an unrelated file; and (2) the same
gate separately requires any claim-vocabulary word (`prove*`, `verif*`, `enforc*`, `assert*`,
`guarant*`, `cross-check*`, `duplicat*`, `consumed`) appearing in a comment or docstring attached to
an UPPERCASE module-level constant to carry a resolvable `# enforced-by: tests/x.py::test_y` marker.
This project's house style (as seen in every `demo0_*.py` module read this session) uses that
vocabulary constantly, so new precedence/vocabulary constants in Phase 16's own modules will trip
this gate unless every such constant's attached comment either avoids the vocabulary or cites a real
test.

**Primary recommendation:** Build one new module that (a) reads `generated/demo/demo_0_authority_
record.json`'s `population_gate_result.VALIDATED_CONTROL_IDS` for the 80-row population (never
re-running the population gate), (b) extends — does not replace — the authority record's
`CITED_SOURCE_PATHS` pattern with a second, Phase-16-owned constant naming every source this phase
newly cites (the 11 untracked rules files, `registry/wave2d_evaluator_registry_v1_8.json` itself,
`evaluator_registry.py`/`evaluator_families/`), and (c) evaluates the ten § 7 conditions into a
`eligibility_conditions` object per row before reducing to `machine_support_state` via one
`Final[tuple[str, ...]]` precedence constant, mirroring `demo0_population_gate.
POPULATION_BLOCKING_REASONS` exactly.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Read authority record + population (control ID set, EMS/Hayes commit identities) | Reconciliation tooling (pure Python module, this phase) | — | Already built by Phase 15; Phase 16 is a pure consumer, never re-derives |
| Per-source PUBLISHED/CANDIDATE/ACTIVATED/UNRESOLVED classification | Reconciliation tooling (`demo0_source_classifier`, reused) | — | Phase 15 owns this axis; Phase 16 must not build a second classifier |
| Per-control § 7 condition evaluation (`eligibility_conditions`) | Reconciliation tooling (new `demo0_control_support_matrix` module) | — | New logic; no existing module owns "is condition N demonstrated for control X" |
| § 6 state reduction (`machine_support_state`) | Reconciliation tooling (new module, precedence-tuple pattern) | — | New logic, same shape as the population gate's own precedence reduction |
| Candidate-authority shadow classification (D16-04) | Reconciliation tooling (new module, same classifier re-invoked with candidate sources admitted) | — | Deliberately the same code path with a flag, per D16-04's own "one code path, one flag" instruction — never a second classifier |
| Schema validation of the emitted matrix | JSON Schema (`schemas/demo0_control_support_matrix.schema.json`, new) | Reconciliation tooling (writer function) | Matches the `demo0_authority_record.schema.json` precedent — schema encodes cross-field invariants the planner would otherwise have to re-check by hand at every row |
| Enforced-claim / lint / line-length gates on the new module(s) | Existing test infrastructure (`tests/test_portfolio_enforced_claim_gate.py`, `tests/test_lint_line_length_regression.py`) | Reconciliation tooling (must not weaken these) | These gates auto-glob `demo0_*.py` but require hand-typed constant updates in the same commit (see Common Pitfalls) |
| Storage of the output artifact | Filesystem (`generated/demo/demo_0_control_support_matrix.json`) | — | Beside `demo_0_authority_record.json`, same directory convention |

## Standard Stack

No new external library is required. This phase extends an existing internal module family using
the same two third-party dependencies Phase 15 already used identically, both already declared in
this project's dependency set (confirmed present and importable in this repository's `.venv` this
session — `[VERIFIED: ./.venv/Scripts/python.exe -c "import yaml, jsonschema"`, exit 0, printed
`pyyaml 6.0.3`, `jsonschema 4.26.0`]).

### Core

| Library | Version (measured in this venv) | Purpose | Why Standard (in this repo) |
|---------|------|---------|--------------|
| PyYAML | 6.0.3 | Parse `control_catalog.yaml`, `control_scope_registry.yaml` | Already the only YAML parser used across `demo0_population_gate.py` (`yaml.safe_load`) — do not add a second YAML library |
| jsonschema | 4.26.0 | Validate the new matrix artifact against its own schema before write | Already the only JSON Schema validator used, via `Draft202012Validator` in `demo0_authority_record.py` — reuse the identical `Draft202012Validator(schema); sorted(validator.iter_errors(record), key=lambda e: list(e.path))` pattern |

### Supporting

| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| stdlib `json`, `re`, `pathlib`, `collections.Counter`, `typing.Final` | (stdlib) | Everything else | Every `demo0_*.py` module uses only these plus PyYAML/jsonschema — no other import appears anywhere in the family |

### Alternatives Considered

None — this is a closed internal extension of an established module family under an explicit
project convention (CLAUDE.md's protected-worktree and interpreter-binding rules, plus the
`demo0_*` naming and composition pattern Phase 15 set). Introducing a different YAML/JSON-Schema
library, or a different validation approach (e.g. `pydantic`), would create a second competing
pattern in a codebase that already enforces one — not recommended.

**Installation:** none required — both libraries are already project dependencies.

**Version verification:** `./.venv/Scripts/python.exe -c "import yaml, jsonschema; print(yaml.
__version__, jsonschema.__version__)"` (run this session; do not use bare `python`, T-1-28).

## Package Legitimacy Audit

Not applicable — this phase installs no new external package. No `npm view` / `pip index versions`
check is required; the Standard Stack table above documents only already-installed, already-used
dependencies confirmed importable in this repository's own venv this session.

## Architecture Patterns

### System Architecture Diagram

```
generated/demo/demo_0_authority_record.json  (Phase 15 output, read-only input)
        |
        |  population_gate_result.VALIDATED_CONTROL_IDS  (80 control IDs, already gate-checked)
        v
+-------------------------------------------------------------+
| NEW: demo0_control_support_matrix.py                        |
|                                                               |
|  for each of the 80 control IDs:                             |
|    1. read control_catalog.yaml row (EMS, working-tree read) |
|    2. read wave2d/scope.json row (EMS corroborator)           |
|    3. read control_scope_registry.yaml row (EMS second src)   |
|    4. read wave2d_evaluator_registry_v1_5.json row (Hayes)     |
|         --> classify_from_git_state() each cited source path  |
|             (reused from demo0_source_classifier, PUBLISHED/  |
|              CANDIDATE/ACTIVATED/UNRESOLVED)                  |
|    5. evaluate ten S7 conditions -> eligibility_conditions{}  |
|    6. reduce via ordered precedence tuple -> machine_support_ |
|       state (one of nine S6 states)                            |
|    7. demo_eligible = all(ten conditions == DEMONSTRATED)      |
|    8. blocking_reason built from non-DEMONSTRATED conditions   |
|    9. re-run steps 1-8 a second time with candidate sources    |
|       admitted -> candidate_* shadow block (D16-04)            |
+-------------------------------------------------------------+
        |
        v
  one row dict (19 S5 fields + eligibility_conditions +
  candidate_* block), appended to a list of 80
        |
        v
  validate against schemas/demo0_control_support_matrix.schema.json
  (Draft202012Validator, same pattern as demo0_authority_record.py)
        |
        v
  write atomically (.tmp + os.replace) to
  generated/demo/demo_0_control_support_matrix.json
```

### Recommended Project Structure

```
src/hayes_verify/
├── demo0_control_support_matrix.py   # new: row builder, precedence reduction, candidate shadow
schemas/
├── demo0_control_support_matrix.schema.json   # new: 80-row array schema with cross-field invariants
generated/demo/
├── demo_0_control_support_matrix.json   # new output, beside demo_0_authority_record.json
tests/
├── test_demo0_control_support_matrix.py             # new: unit tests for the row builder
├── test_demo0_control_support_matrix_schema.py       # new: schema validation + negative controls
├── test_demo0_control_support_matrix_mutation_kills.py  # new: mutation-kill harness for the two
│                                                          CTRL-03 inversions + D16-07's 0-mismatch arm
```

### Pattern 1: Ordered-precedence reduction to one state (reuse verbatim)

**What:** A `Final[tuple[str, ...]]` naming reason codes in fixed precedence order; a dict mapping
each code to `(fired: bool, detail: str)`; a loop over the tuple selecting the first fired code.
**When to use:** Exactly D16-12's `machine_support_state` reduction — nine states from a fixed
precedence, "most fundamental gap first."
**Example, the real code this phase's precedence constant should mirror:**
```python
# Source: src/hayes_verify/demo0_population_gate.py:142-152 (read this session)
POPULATION_BLOCKING_REASONS: Final[tuple[str, ...]] = (
    POPULATION_CATALOG_MALFORMED,
    POPULATION_CONTROLS_KEY_ABSENT,
    POPULATION_CONTROLS_LIST_EMPTY,
    POPULATION_DUPLICATE_IDS,
    POPULATION_ENDPOINT_MISSING,
    POPULATION_SHORT,
    POPULATION_LONG,
    POPULATION_ID_SET_MISMATCH,
    POPULATION_CORROBORATOR_DISAGREEMENT,
)
# ... later, in evaluate_population():
blocking_reason: str | None = None
for reason_code in POPULATION_BLOCKING_REASONS:
    fired, detail = arms[reason_code]
    if fired:
        blocking_reason = f"{reason_code}: {detail}"
        break
```
Phase 16's `machine_support_state` selection should use the identical shape:
`_STATE_PRECEDENCE: Final[tuple[str, ...]] = (AUTHORITY_GAP, UNSUPPORTED, EVALUATOR_GAP,
COLLECTOR_GAP, RUNTIME_ROUTE_GAP, DETECTOR_QUALITY_GAP, HUMAN_REVIEW_REQUIRED, PARTIAL,
MACHINE_READY)` (D16-12's own literal order), with `arms: dict[str, tuple[bool, str]]` built from the
row's `eligibility_conditions` map before the loop.

### Pattern 2: Pure classifier taking pre-resolved facts (reuse the function, don't reimplement it)

**What:** `demo0_source_classifier.classify_source` / `classify_from_git_state` take booleans as
parameters and never perform a filesystem or git read themselves.
**When to use:** Every per-source classification this phase needs (control_catalog.yaml, the two
corroborators, v1_5, and — for the candidate delta — v1_8, the 11 rules files, evaluator_registry.py,
evaluator_families/).
**Example:**
```python
# Source: src/hayes_verify/demo0_authority_record.py:329-335 (read this session) —
# the exact call shape Phase 16 should reuse for every newly-cited source path.
git_state = path_git_state(path, repository_root=root)
classified = classify_from_git_state(path, git_state)
admission = eligibility_authority_admission(classified["classification"], source_path=path)
```
**Do not write a second classifier.** `eligibility_authority_admission` already encodes AUTH-02's
exact admission rule (`PUBLISHED`/`ACTIVATED` admit, `CANDIDATE`/`UNRESOLVED` refuse) and is
explicitly documented as "Phase 16's row builder (CTRL-03) consumes this function; it does not
reimplement it" (`demo0_source_classifier.py:513-516`, read this session).

### Pattern 3: Schema cross-field invariants via `if`/`then` (reuse verbatim)

**What:** JSON Schema Draft 2020-12 `allOf` with `if`/`then` blocks constrains one field's allowed
values based on another field's value — used four times in the existing schema to pin the
classification/reason pairing.
**When to use:** `demo_eligible: true` must imply all ten `eligibility_conditions` values are
`DEMONSTRATED`; `machine_support_state: MACHINE_READY` must imply conditions #3/#4/#5/#7/#8/#9 are
`DEMONSTRATED` (D16-13); a `BLOCKED`-shaped row must carry a non-empty `blocking_reason`.
**Example:**
```json
// Source: schemas/demo0_authority_record.schema.json:265-296 (read this session)
{
  "if": {
    "required": ["DEMO_0_STATUS"],
    "properties": { "DEMO_0_STATUS": { "const": "READY_FOR_SPECIFICATION" } }
  },
  "then": {
    "properties": {
      "BLOCKING_REASON": { "const": null },
      "VALIDATED_CONTROL_IDS": { "minItems": 80, "maxItems": 80, "uniqueItems": true }
    }
  }
}
```
The same shape, keyed on `demo_eligible` and `machine_support_state`, is how the planner should make
CTRL-03's "no unsupported evaluator reaches MACHINE_READY" and "no missing-authority row reaches
demo_eligible" structural at the schema layer, in addition to the required behavioural test.

### Anti-Patterns to Avoid

- **Re-running `evaluate_population` or `evaluate_authoritative_population` from Phase 16.** The 80
  control IDs are already gate-checked and available at `generated/demo/demo_0_authority_record.
  json`'s `population_gate_result.VALIDATED_CONTROL_IDS` (verified present, 80 entries, this
  session). CONTEXT.md's phase boundary states "it does not re-derive authority" — read the record,
  do not recompute the gate.
- **Re-deriving `PUBLISHED`/`CANDIDATE` classification instead of calling `classify_from_git_state`.**
  A second, slightly-different classifier is exactly how `12-11`'s `_selects_e501` /
  `13-13`'s WR-01 bugs happened in this same codebase (cited in `demo0_source_classifier.py`'s own
  docstring) — a duplicated predicate silently diverges from the original.
- **Hand-writing the nine-state precedence as an `if/elif` chain.** `demo0_population_gate.py`'s own
  docstring states the reason: a hand-written chain "could silently reorder" — a declared tuple
  iterated in a loop is what makes the order itself pinnable by a test.
- **Treating `controls` as a list in the Hayes-side registries.** See Common Pitfalls — this is a
  measured, non-obvious shape difference from the EMS-side catalog.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| PUBLISHED/CANDIDATE/ACTIVATED/UNRESOLVED classification | A second classifier scoped to Phase 16's new source paths | `demo0_source_classifier.classify_from_git_state` (existing, generic over any path) | It is already generic — it takes a path and a `path_git_state` dict; nothing about it is Phase-15-specific |
| Draft-name detection (`_draft`, `.draft`, `-draft`, versioned/plural forms) | A second regex | `demo0_source_classifier.is_draft_named` | Already handles the measured edge cases (`_drafts`, `_draftv2`, `.DRAFT.`) this project found the hard way across three gap-closure rounds |
| Repository-relative / canonical path confinement | A new path-safety check for any new activation-record-shaped source | `demo0_source_classifier.is_repository_relative_path` / `is_canonical_repository_path` | Already closes the NUL-byte, `..`-escape, backslash, short-name (`~1`), trailing-dot/space classes of path confusion this project measured on this platform |
| Git fact reading (tracked/modified/ignored/exists) | A new subprocess wrapper | `demo0_git_reader.path_git_state` | Already handles the allowed-verb allowlist, timeout, and env-var confinement CLAUDE.md's threat model requires |
| Schema validation + atomic write | A bespoke validate-then-write function | Copy `demo0_authority_record.write_authority_record`'s three-guard shape (schema validate -> semantic-contradiction check -> atomic `.tmp` + `os.replace`) | Already proven, already tested (`test_an_interrupted_write_leaves_the_previous_record_intact`) |

**Key insight:** Every generic primitive Phase 16 needs was deliberately built generic in Phase 15
(each `demo0_*` module's own docstring states it takes pre-resolved facts as parameters specifically
so later phases could reuse it without re-deriving anything). Building a parallel version of any of
these is the literal anti-pattern `demo0_source_classifier.py`'s own docstring names by citing two
this project's own prior bugs.

## Common Pitfalls

### Pitfall 1: The Hayes-side registries are dicts keyed by `control_id`, not lists

**What goes wrong:** A row builder written against the EMS-side shape (`control_catalog.yaml`'s
`controls` is a **list** of dicts, each with its own `control_id` field) will crash or silently
iterate nothing if applied unchanged to `wave2d_evaluator_registry_v1_5.json`, `_v1_8.json`, or
`_v1_8_draft.json`.
**Why it happens:** The two sides of this reconciliation were built independently and use different
container shapes for logically the same idea ("one entry per control").
**How to avoid:** `[VERIFIED: registry/wave2d_evaluator_registry_v1_5.json, read via `json.load` this
session]` — `d["controls"]` is a `dict` with 80 keys, each key an `EMS-CTRL-NNN` string, each value a
row dict with keys `{control_id, control_name, family, implementation_state, supported,
decision_source, decision_owner, decision_rationale}` and, on 24 of the 80 rows,
`{priority2_expansion_state, verification_batch_id}` additionally. Confirmed identically shaped for
`registry/wave2d_evaluator_registry_v1_8.json` and `_v1_8_draft.json` (both `dict`, 80 keys, this
session). By contrast `[VERIFIED: git -C ../ems show <pin>:registry/control_catalog.yaml, read this
session]` — `control_catalog.yaml`'s `controls` key is a YAML **list**, each entry a mapping with its
own `control_id` field (fields: `control_id, control_name, scope, scope_owner, inheritance_allowed,
evidence_authority, rationale, classification_status, description, definition_recovery_source,
definition_recovery_confidence`), and `[VERIFIED: git -C ../ems show <pin>:registry/wave2d/scope.json,
read this session]` — `wave2d/scope.json`'s `controls` is also a **list**, each entry
`{control_id, control_name, decision, rationale, decision_owner}`. `[VERIFIED: git -C ../ems show
<pin>:registry/control_scope_registry.yaml, read this session]` — same list shape as
`control_catalog.yaml`, fields `{control_id, control_name, scope, scope_owner, inheritance_allowed,
evidence_authority, rationale, classification_status}` (no `description`/`definition_recovery_*`),
and its `control_name` values are placeholders (`"Control 001"`, `"Control 002"`, ...) — genuinely
different text from `control_catalog.yaml`'s real names, which is why D16-07's name-mismatch check is
scoped to `control_catalog.yaml` vs. `wave2d/scope.json` only, never `control_scope_registry.yaml`.
**Warning signs:** `AttributeError: 'dict' object has no attribute 'append'` or a silently-empty row
if code written for the EMS list shape is pointed at a Hayes registry `dict` without adaptation
(e.g. `for row in registry["controls"]` iterates dict *keys* — strings — not row dicts).

### Pitfall 2: `v1_5`'s header count and its own rows disagree — confirmed exactly as D16-02 states

**What goes wrong:** A row builder that trusts `implementation_state_counts.IMPLEMENTED` (the file's
own header) instead of counting rows would report 3 supported controls instead of 24.
**Why it happens:** The header was apparently not regenerated when Priority-2 expansion rows were
added.
**How to avoid:** `[VERIFIED: registry/wave2d_evaluator_registry_v1_5.json, computed this session]` —
`implementation_state_counts.IMPLEMENTED == 3` (header) while
`sum(1 for r in controls.values() if r["implementation_state"] == "IMPLEMENTED") == 24` and
`sum(1 for r in controls.values() if r["supported"]) == 24` — the same 24 control IDs in both counts
(`EMS-CTRL-003, 009-015, 017-022, 030, 033, 039, 042, 052, 055, 058, 062, 075, 079`). D16-02 already
rules the row values govern; the header/row disagreement itself must additionally be computed and
emitted as a blocking finding (not merely silently resolved by picking the rows).
**Warning signs:** Any code path that reads `implementation_state_counts` for a count used in
eligibility math, rather than only for the disagreement-detection comparison itself.

### Pitfall 3: New `demo0_*.py` files are auto-globbed by the enforced-claim gate but not auto-counted

**What goes wrong:** Adding `src/hayes_verify/demo0_control_support_matrix.py` (or any second new
`demo0_*` module) makes `tests/test_portfolio_enforced_claim_gate.py::_swept_module_files()`
discover it automatically (it globs `demo0_*.py`), but `_SWEPT_MODULE_STEMS` (a hand-typed
`frozenset`) and the literal `len(discovered_files) == 13` assertion do **not** update themselves.
The very next full-suite or targeted run of that file goes red on an unrelated-looking assertion.
**Why it happens:** `[VERIFIED: tests/test_portfolio_enforced_claim_gate.py:102-188, read this
session]` — the glob (`_SWEPT_MODULE_STEM_GLOBS`, a 3-tuple including `"demo0_*.py"`) is
tree-derived, but the stem set and count are "typed out by hand... a pin that compared a derivation
to itself would prove nothing" (the module's own comment, lines 108-111). This is a deliberate
design choice (D11-14/D15-12's own precedent), not an oversight — but it means the constant is a
second thing to update.
**How to avoid:** In the same commit that adds any new `src/hayes_verify/demo0_*.py` file, add its
stem to `_SWEPT_MODULE_STEMS` and update the `len(discovered_files) == 13` and any other module-count
literal in that test file to the new total (currently 13; +1 per new `demo0_*.py` file). Widening
this set is a **strengthening** (more coverage), explicitly permitted under TEST-03 per D15-09's own
precedent — do not treat it as forbidden.
**Warning signs:** `test_the_swept_module_surface_equals_the_declared_eight_modules` failing with a
non-empty `unexpected` set naming the new file's stem.

### Pitfall 4: Claim-vocabulary comments on new module-level constants require a resolvable `# enforced-by:` marker

**What goes wrong:** This project's house style attaches a comment or docstring to every
`Final[...]`-typed module constant explaining *why* the constant is trustworthy — and that
explanation habitually uses words like "proven", "verified", "asserted", "enforced", "cross-checked".
The enforced-claim gate scans exactly those comments (for UPPERCASE module-level constants only) and
fails any occurrence of the frozen ten-stem vocabulary that has no adjacent `# enforced-by:
tests/<file>.py::<test_name>` marker resolving to a real, collected test.
**Why it happens:** `[VERIFIED: tests/test_portfolio_enforced_claim_gate.py:251-262, 395-421, read
this session]` — the frozen vocabulary is `cross-check\w*, duplicat\w*, enforc\w*, prove[sd]?,
proven, proving, verif\w*, guarant\w*, assert(?:ed|s)?, consumed` (word-boundary anchored, so
`hayes_verify`'s own package name does not self-match). It already caught two real offenders in
Phase 15 (`ADMISSIBLE_AUTHORITY_CLASSIFICATIONS` and `_DRAFT_NAME_RE` in `demo0_source_classifier.py`,
per `15-AUTHORITY-DECISIONS.md` § 5) — this is not a hypothetical.
**How to avoid:** For every new `Final[...]` constant Phase 16 declares (e.g. a `_STATE_PRECEDENCE`
tuple, a `CANDIDATE_SOURCE_PATHS` tuple), either write its comment without the ten vocabulary stems,
or add a genuine `# enforced-by: tests/test_demo0_control_support_matrix.py::test_x` marker whose
named test actually exists and actually references the constant.
**Warning signs:** `tests/test_portfolio_enforced_claim_gate.py`'s unmarked-claim sweep failing on a
new module.

### Pitfall 5: The population gate's own `EXPECTED_CONTROL_COUNT = 80` is a legitimate reused literal — CTRL-04's check must not ban it

**What goes wrong:** A naive "no literal 80 anywhere in files this phase imports" check would fail
against `demo0_population_gate.py` itself, which legitimately declares `EXPECTED_CONTROL_COUNT: Final[
int] = 80` (this is AUTH-03's own population size, already verified correct by Phase 15).
**Why it happens:** CTRL-04's literal wording says "no literal 15, 20, 25, or 80 governs
*eligibility*" — the population size and the eligibility count are two different numbers that happen
to share a literal.
**How to avoid:** CONTEXT.md's own § Established Patterns already names this exact trap ("CTRL-04's
literal check needs care: 80 legitimately appears in the population gate. The check must prove no
literal governs eligibility specifically, not ban the integer from the module"). Scope the check's
AST/grep sweep to the new module(s) computing `demo_eligible`/`demo_eligible_count`, or to a named
function, not to every file in the import graph.
**Warning signs:** A false-positive test failure citing `demo0_population_gate.py:113`.

### Pitfall 6: A condition that is uniformly `NOT_DEMONSTRATED`/`FAILED` across all 80 rows passes vacuously without a mutation test

**What goes wrong:** D16-07's name-mismatch check (condition #1) never fires on real data (0
mismatches measured). D16-09's condition #6 is `NOT_DEMONSTRATED` on literally every row by design.
A behavioural test asserting "row X's condition #1 is DEMONSTRATED" or "#6 is NOT_DEMONSTRATED"
passes today whether or not the underlying comparison logic is even wired up correctly — a stub
that always returns the same value looks identical to working logic under the live data.
**Why it happens:** The real EMS data at this pin happens not to exercise several of the ten
conditions' negative arms.
**How to avoid:** CONTEXT.md already names this pattern and requires mutation-kill proof for D16-07
specifically; per the "Specific Ideas" note, "the planner should look for others" — condition #6 and
condition #2 (uniformly `NOT_DEMONSTRATED`, per D16-05/D16-09/D16-10) are the two additional
candidates this research identifies. Any condition arm the live 80-row dataset never exercises in
both directions needs a synthetic-mutation test proving the arm can produce the *other* tri-state
value, following `tests/test_demo0_population_gate_mutation_kills.py`'s existing harness shape
(`apply_mutant` swaps a module attribute, then re-runs the real evaluator against the mutated
source).
**Warning signs:** 100% of rows sharing the identical value for any one of the ten conditions, with
no test proving the code path that would produce the opposite value.

### Pitfall 7: `content_declared_status` reads the working tree, not the blob — correct for PUBLISHED sources, silently wrong if reused for a CANDIDATE one

**What goes wrong:** `demo0_authority_record._content_declared_status` reads file content directly
from disk (`Path.read_text()`), not from a git blob at a pinned commit. This is safe **only** because
a `PUBLISHED` (tracked + clean) file's working-tree content is byte-identical to its committed blob
by definition of "clean." If the same helper pattern is reused to read a `CANDIDATE` (modified or
untracked) source's declared status, the value read is whatever happens to be on disk right now, not
any committed authority.
**Why it happens:** `[VERIFIED: src/hayes_verify/demo0_authority_record.py:210-247, read this
session]` — `_content_declared_status` takes no commit parameter and always does a working-tree
`open()`.
**How to avoid:** For the published-authority row build, this pattern is fine (every cited published
source is tracked+clean by construction, or the row already reads `UNRESOLVED`/`CANDIDATE` and
should not consult its content-declared status as authority at all). For the D16-04 candidate shadow
classification, be explicit that the same working-tree read is being used deliberately (candidate
content is, by definition, whatever is on disk) rather than accidentally treating it as pinned.
**Warning signs:** A candidate-block field that silently changes value between two runs on the same
git commit because someone edited an untracked file in between — expected for `CANDIDATE`, would be
a bug for anything read as `PUBLISHED`.

## Code Examples

### Reading the 80-control population without re-deriving it

```python
# Pattern confirmed against the real committed record this session.
import json
from pathlib import Path

record = json.loads(
    Path("generated/demo/demo_0_authority_record.json").read_text(encoding="utf-8")
)
control_ids = record["population_gate_result"]["VALIDATED_CONTROL_IDS"]
assert len(control_ids) == 80  # [VERIFIED: generated/demo/demo_0_authority_record.json, this session]
```

### Reusing the classifier for a newly-cited source (e.g. `registry/wave2d_evaluator_registry_v1_8.json`)

```python
# Source pattern: src/hayes_verify/demo0_authority_record.py:329-335 (read this session)
from hayes_verify.demo0_git_reader import path_git_state
from hayes_verify.demo0_source_classifier import (
    classify_from_git_state,
    eligibility_authority_admission,
)

path = "registry/wave2d_evaluator_registry_v1_8.json"
git_state = path_git_state(path, repository_root=hayes_repository_root)
classified = classify_from_git_state(path, git_state)
# [VERIFIED: git ls-files registry/wave2d_evaluator_registry_v1_8.json returns nothing, this
# session] -> untracked -> classified["classification"] == "CANDIDATE",
# classified["reason"] == "SOURCE_UNTRACKED"
admission = eligibility_authority_admission(classified["classification"], source_path=path)
assert admission["admitted"] is False  # candidate can never be eligibility authority (AUTH-02)
```

### Schema skeleton for the per-row `eligibility_conditions` field (D16-08)

```json
// New schema fragment to add under a control-row's "properties" -- ten keys, tri-state enum,
// following the demo0_authority_record.schema.json "additionalProperties: false" discipline.
"eligibility_conditions": {
  "type": "object",
  "additionalProperties": false,
  "required": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"],
  "properties": {
    "1": { "$ref": "#/$defs/condition_result" },
    "2": { "$ref": "#/$defs/condition_result" },
    "3": { "$ref": "#/$defs/condition_result" },
    "4": { "$ref": "#/$defs/condition_result" },
    "5": { "$ref": "#/$defs/condition_result" },
    "6": { "$ref": "#/$defs/condition_result" },
    "7": { "$ref": "#/$defs/condition_result" },
    "8": { "$ref": "#/$defs/condition_result" },
    "9": { "$ref": "#/$defs/condition_result" },
    "10": { "$ref": "#/$defs/condition_result" }
  }
}
// $defs.condition_result: { "enum": ["DEMONSTRATED", "NOT_DEMONSTRATED", "FAILED"] } plus a
// sibling "evidence" string field, per D16-08's "each DEMONSTRATED/NOT_DEMONSTRATED/FAILED plus
// cited evidence" requirement. Numeric-string keys avoid JSON's lack of integer object keys while
// keeping the ten-key literal reviewable against spec S7's own numbering.
```

### RED-first observation pattern to reuse (and a deviation to avoid repeating)

Phase 15's own `15-RED-OBSERVATIONS.md` (read this session) records that the plan's literal `pytest
-k` expression for the required RED capture (`-k candidate_cannot`) **silently matched zero tests**
(pytest exit 5, "no tests collected"), which the orchestrator caught only by checking the reported
test count, not just the exit code. Applying this to CTRL-03's two required RED-first inversions:
verify the `-k` expression (or exact node ID) actually collects **exactly one** test before trusting
its failing output as the required RED observation —
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k
<expr> --collect-only --basetemp=.pytest-temp` should report `1 test collected`, not `0 selected`,
before the RED run is taken as evidence.

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|---------------|--------|
| Three-state PUBLISHED/CANDIDATE/ACTIVATED classification | Four-state, with `UNRESOLVED` added (D15-11) | Phase 15 | Phase 16 must route every newly-cited source through the four-state classifier, never re-implement a three-state one |
| `_SWEPT_MODULE_STEMS` frozenset had 8 entries | Now 13 (5 `demo0_*` stems added, D15-12) | Phase 15 plan 15-09 | Phase 16 adding modules moves this number again — see Pitfall 3 |

**Deprecated/outdated:** None specific to this phase's domain — this is the newest module family in
the repository (created this same milestone, Phase 15).

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The planner will create exactly one new primary module (`demo0_control_support_matrix.py`) rather than splitting the row-builder logic across two or more new `demo0_*.py` files | Recommended Project Structure | Low — either way, Pitfall 3's "update the swept-module count in the same commit" applies; only the exact delta (+1 vs +2) changes |
| A2 | `demo0_control_support_matrix.schema.json` (new) will be validated the same way `demo0_authority_record.schema.json` is (`Draft202012Validator`, sorted `iter_errors`) rather than a different jsonschema API surface | Pattern 3 / Code Examples | Low — this is the only validator already in the project; a different call shape would be a deviation from established convention, not a technical risk |
| A3 | No row in the real data ever needs the `ACTIVATED` classification for Phase 16's newly-cited sources (mirroring Phase 15's own measured finding that the `ACTIVATED` partition is empty over the real source ledger) | Don't Hand-Roll, Pattern 2 | Low if wrong — `eligibility_authority_admission` already handles `ACTIVATED` as admissible; no code change needed, only a different observed classification in a row's output |

**A1-A3 are all low-risk structural assumptions about how the planner will decompose the work, not
substantive technical claims — none affect correctness of the eventual matrix.**

## Open Questions

1. **Exact field layout for the `candidate_*` shadow block (D16-04)**
   - What we know: D16-04 requires "state, eligibility, `blocking_reason`, condition map... plus
     per-field diffs against the published classification," under "one code path, one flag."
   - What's unclear: Whether the diff is emitted as a flat list of `{field, published_value,
     candidate_value}` triples or as a nested mirror of the row's own shape prefixed `candidate_`.
   - Recommendation: Left to the planner/Claude's Discretion per CONTEXT.md's own "how the candidate
     block nests" discretion item; either shape satisfies D16-04's stated requirement as long as the
     isolation test (no `candidate_*` value feeds any published-side field) is unambiguous to write
     against the chosen shape.

2. **Whether the new module composes directly from Phase-15 primitives or from `demo_0_authority_
   record.json`'s already-composed `source_ledger`**
   - What we know: `demo_0_authority_record.json`'s `source_ledger` already covers 9 of the ~15+
     source paths Phase 16 needs (missing: `registry/wave2d_evaluator_registry_v1_8.json` itself,
     the 11 untracked rules files, `evaluator_registry.py`/`evaluator_families/` as code paths rather
     than component-inventory entries).
   - What's unclear: Whether the planner should widen Phase 15's own `CITED_SOURCE_PATHS` constant
     in `demo0_authority_record.py` (re-running that module regenerates the authority record with a
     wider ledger) or build a second, Phase-16-owned source list that composes independently.
   - Recommendation: Build a second, Phase-16-owned constant. CONTEXT.md's phase boundary states this
     phase "consumes" the authority record; widening a closed Phase-15 artifact's own declared
     constant would blur that boundary and require touching a file `15-AUTHORITY-DECISIONS.md`
     documents as closed. A second constant, following the identical pattern, keeps the phases'
     outputs independently regenerable.

## Environment Availability

Not applicable — this phase has no external tool, service, or runtime dependency beyond the Python
venv and PyYAML/jsonschema already confirmed present. No live run, network access, or GitHub App use
is authorized in this milestone (CLAUDE.md § Scope).

## Validation Architecture

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest (already in use; version not re-measured this session, unchanged from Phase 15's `./.venv/Scripts/python.exe -m pytest`) |
| Config file | none dedicated — repository-root `pytest.ini`/`pyproject.toml` config, unchanged by this phase |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py tests/test_demo0_control_support_matrix_schema.py tests/test_demo0_control_support_matrix_mutation_kills.py --basetemp=.pytest-temp` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q -rf --basetemp=.pytest-temp` (background; per CLAUDE.md/CONTEXT.md, budget explicitly and prefer per-file runs; suite measured 8.5-30 min in this tree, most recently `2 failed, 1552 passed in 322.35s` at Phase 15 close per `15-27` authorized run) |

### Phase Requirements -> Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| CTRL-01 | Exactly one row per control, all 19 fields, six validation assertions computed | unit + schema | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k population --basetemp=.pytest-temp` | Wave 0 |
| CTRL-01 | No machine-support-state value emitted inside a result-shaped artifact | unit (named, structural) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k result_shaped --basetemp=.pytest-temp` | Wave 0 |
| CTRL-02 | Every row carries one of the nine § 6 states | schema + unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_schema.py -k machine_support_state --basetemp=.pytest-temp` | Wave 0 |
| CTRL-03 | Unsupported evaluator can never reach `MACHINE_READY` (observed RED first) | mutation-kill / inversion | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py -k machine_ready_inversion --basetemp=.pytest-temp` | Wave 0 (new file) |
| CTRL-03 | No-evidence-authority control can never reach `demo_eligible` (observed RED first) | mutation-kill / inversion | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py -k eligibility_inversion --basetemp=.pytest-temp` | Wave 0 (new file) |
| CTRL-03 | Every non-eligible row names its failing condition | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k blocking_reason --basetemp=.pytest-temp` | Wave 0 |
| CTRL-04 | Demo-eligible count derived from rows; no literal 15/20/25/80 governs eligibility | AST/structural | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k no_literal_governs_eligibility --basetemp=.pytest-temp` | Wave 0 |
| CTRL-05 | Eligibility computed strictly against published authority; candidate delta measured, isolated | unit + isolation test, RED first | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k candidate_isolation --basetemp=.pytest-temp` | Wave 0 |
| CTRL-06 | Seven § 12 concepts distinct, pairwise disjoint vocabularies | unit (structural) | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix.py -k concept_vocabularies_disjoint --basetemp=.pytest-temp` | Wave 0 |
| D16-07 | Name-mismatch arm fires by mutation (0 real mismatches) | mutation-kill | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_control_support_matrix_mutation_kills.py -k name_mismatch --basetemp=.pytest-temp` | Wave 0 (new file) |
| Regression | New `demo0_*.py` file(s) don't silently break the enforced-claim gate | unit (existing gate) | `./.venv/Scripts/python.exe -m pytest -q tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp` | Existing — run after adding any new module |
| Regression | New code stays lint-clean and under the line-length gate | lint + unit | `ruff check <new files only>` then `./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py --basetemp=.pytest-temp` | Existing — run after every task, never repo-wide `ruff check` (T-1-11) |

### Sampling Rate

- **Per task commit:** targeted per-file runs above, plus `tests/test_portfolio_enforced_claim_gate.py`
  and `tests/test_lint_line_length_regression.py` whenever a new file is added or edited.
- **Per wave merge:** the full `demo0_*` collection —
  `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py --basetemp=.pytest-temp` (191 tests
  collected across the existing 8 files this session; this phase's new files add to that count).
- **Phase gate:** at most one full-suite run, explicitly authorized and budgeted per CLAUDE.md /
  CONTEXT.md's Claude's-Discretion item — prefer to spend it only once, at the end, mirroring Phase
  15's own single-run discipline (`15-AUTHORITY-DECISIONS.md` § 2.3).

### Wave 0 Gaps

- [ ] `tests/test_demo0_control_support_matrix.py` — new, covers CTRL-01/02/04/05/06 row-level
  assertions.
- [ ] `tests/test_demo0_control_support_matrix_schema.py` — new, schema validation + negative
  controls (mirroring `test_demo0_authority_record_schema.py`'s pattern).
- [ ] `tests/test_demo0_control_support_matrix_mutation_kills.py` — new, the two CTRL-03 inversions
  plus D16-07's mutation-kill arm plus any other vacuously-passing condition arm identified per
  Pitfall 6.
- [ ] `schemas/demo0_control_support_matrix.schema.json` — new, no test framework gap but required
  before the schema-validation tests above can be written.

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | No | No auth surface — internal reconciliation tooling only |
| V3 Session Management | No | Not applicable |
| V4 Access Control | No | Not applicable — no multi-user surface |
| V5 Input Validation | Yes | JSON Schema (`Draft202012Validator`) validates the emitted artifact before write; YAML parsed only via `yaml.safe_load` (never `yaml.load`), matching every existing `demo0_*.py` module |
| V6 Cryptography | No | Not applicable |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| A `mitigate` disposition with no named enforcing check (CLAUDE.md's own governing rule for this repo) | Repudiation (an unenforced claim reads as a real control) | Every threat row this phase's plan writes must cite a real test name, following the pattern this research already surfaces for CTRL-01..06 above in the Validation Architecture table |
| Path confusion in a newly-cited candidate source (e.g. a rules-file path escaping the repository root) | Tampering / Elevation of Privilege | Reuse `demo0_source_classifier.is_repository_relative_path` / `is_canonical_repository_path` — do not write a new path-safety predicate (see Don't Hand-Roll) |
| Candidate-authority leakage into a published-side field (D16-04's own central risk) | Tampering (an unpublished/candidate source silently raises eligibility) | The named isolation test D16-04 requires, observed RED first — this is this phase's own most consequential threat and its own headline mitigating test |
| Vacuous condition-arm test passing without exercising the failing branch (Pitfall 6) | Repudiation (a green suite implies coverage that does not exist) | Mutation-kill harness, `tests/test_demo0_population_gate_mutation_kills.py`'s shape reused |

## Sources

### Primary (HIGH confidence — read or executed directly this session)

- `DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md` (repository root)
  — read in full, §§ 4-18.
- `.planning/phases/16-control-support-matrix/16-CONTEXT.md` — read in full.
- `.planning/REQUIREMENTS.md` — read in full.
- `.planning/STATE.md` — read (relevant sections; file exceeds single-page limit).
- `.planning/phases/15-authority-resolution-discovery/15-AUTHORITY-DECISIONS.md`,
  `15-COMPONENT-INVENTORY.md` — read in full.
- `src/hayes_verify/demo0_source_classifier.py`, `demo0_population_gate.py`,
  `demo0_authority_record.py` — read in full.
- `schemas/demo0_authority_record.schema.json`, `generated/demo/demo_0_authority_record.json` — read
  in full.
- `tests/test_portfolio_enforced_claim_gate.py` — read relevant sections (constant declarations,
  claim-phrase vocabulary, swept-module test).
- `registry/wave2d_evaluator_registry_v1_5.json`, `_v1_8.json`, `_v1_8_draft.json` — executed
  `json.load` and computed counts this session.
- `../ems` (pinned commit `62a8955dc28d9458cd1167fad314926e057c31fc`) `registry/control_catalog.yaml`,
  `control_scope_registry.yaml`, `registry/wave2d/scope.json`,
  `registry/archive_assessment_applicability_authority.json` — read via `git show <pin>:<path>` this
  session.
- `git ls-files` / `git status --porcelain` against both `hayes-verify` and `../ems` `registry/` —
  executed this session, confirming 20 tracked / 50 untracked (hayes-verify) and 0 tracked
  `*_rules*.json` (11 untracked) counts CONTEXT.md's decisions state.
- `./.venv/Scripts/python.exe -c "import yaml, jsonschema"` — executed this session, versions 6.0.3 /
  4.26.0.
- `./.venv/Scripts/python.exe -m pytest -q --collect-only tests/test_demo0_*.py` — executed this
  session, 191 tests collected.

### Secondary (MEDIUM confidence)

- `.planning/phases/15-authority-resolution-discovery/15-RED-OBSERVATIONS.md` — read (excerpt), cited
  for the RED-first pattern and its own recorded deviation.

### Tertiary (LOW confidence)

- None — this research required no external web search or documentation lookup; the entire domain is
  internal to this repository and every claim above traces to a file read or command executed this
  session.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — both libraries confirmed installed and importable this session; no new
  dependency choice was needed.
- Architecture: HIGH for reused patterns (all read directly from shipped Phase 15 code this session);
  MEDIUM for the exact new-module decomposition (a legitimate planner decision, not a researched
  fact).
- Pitfalls: HIGH — every pitfall above traces to a specific file, line range, or executed command
  this session, not to training-data assumption.

**Research date:** 2026-09-11
**Valid until:** This research is tied to the exact `../ems` pin (`62a8955dc2`) and the current
working-tree state of `registry/`. Re-verify the measured counts (24 supported rows, 14 scope
disagreements, 0 name mismatches, 11 untracked rules files) if the pin moves or if `registry/` gains
new tracked/untracked files before Phase 16 executes — otherwise valid indefinitely (no time-based
staleness; this is not a fast-moving external ecosystem).
