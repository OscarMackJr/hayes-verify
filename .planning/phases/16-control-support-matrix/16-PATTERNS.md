# Phase 16: Control Support Matrix - Pattern Map

**Mapped:** 2026-09-11
**Files analyzed:** 5 planned new files (+2 existing files edited for gate/count maintenance)
**Analogs found:** 5 / 5

All analog paths below were confirmed git-tracked via `git ls-files -- <path>` on
`planning/aa4-d8-milestone` this session. No gitignored mirror path is cited.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/demo0_control_support_matrix.py` | service (row builder + precedence reducer) | transform (batch, 80-row) | `src/hayes_verify/demo0_authority_record.py` | exact |
| `schemas/demo0_control_support_matrix.schema.json` | config (JSON Schema) | request-response (validate-before-write) | `schemas/demo0_authority_record.schema.json` | exact |
| `tests/test_demo0_control_support_matrix.py` | test (unit) | transform | `tests/test_demo0_authority_record.py` (not read this session; same family) / `tests/test_demo0_population_gate_mutation_kills.py` for structure conventions | role-match |
| `tests/test_demo0_control_support_matrix_schema.py` | test (schema validation) | request-response | `tests/test_demo0_authority_record_schema.py` | exact |
| `tests/test_demo0_control_support_matrix_mutation_kills.py` | test (mutation-kill harness) | event-driven (mutant swap / restore) | `tests/test_demo0_population_gate_mutation_kills.py` | exact |
| `tests/test_portfolio_enforced_claim_gate.py` (edited, not created) | test (structural gate) | batch (glob sweep) | itself — edit `_SWEPT_MODULE_STEMS` and the `== 13` count literal in the same commit as the new module | n/a — maintenance edit, no separate analog needed |

## Pattern Assignments

### `src/hayes_verify/demo0_control_support_matrix.py` (service, batch transform)

**Analog:** `src/hayes_verify/demo0_authority_record.py` (also reuse `demo0_population_gate.py` and
`demo0_source_classifier.py` as called libraries, not as structural analogs to copy wholesale).

**Reused-classifier call pattern** (`demo0_authority_record.py:329-335`):
```python
git_state = path_git_state(path, repository_root=root)
classified = classify_from_git_state(path, git_state)
admission = eligibility_authority_admission(classified["classification"], source_path=path)
```
Every newly-cited source path (the 11 untracked rules files, `v1_8`, `v1_8_draft`,
`evaluator_registry.py`, `evaluator_families/`) must be routed through this exact call shape. Do
not write a second classifier — `demo0_source_classifier.py`'s own docstring names this as the
literal anti-pattern that caused two prior bugs (`12-11`'s `_selects_e501`, `13-13`'s WR-01).

**Ordered-precedence reduction pattern** (`demo0_population_gate.py:142-152`, mirrored exactly for
`machine_support_state`):
```python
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
# ... later:
blocking_reason: str | None = None
for reason_code in POPULATION_BLOCKING_REASONS:
    fired, detail = arms[reason_code]
    if fired:
        blocking_reason = f"{reason_code}: {detail}"
        break
```
Copy this shape verbatim for D16-12's `_STATE_PRECEDENCE: Final[tuple[str, ...]] = (AUTHORITY_GAP,
UNSUPPORTED, EVALUATOR_GAP, COLLECTOR_GAP, RUNTIME_ROUTE_GAP, DETECTOR_QUALITY_GAP,
HUMAN_REVIEW_REQUIRED, PARTIAL, MACHINE_READY)`, built from `arms: dict[str, tuple[bool, str]]`
derived from the row's `eligibility_conditions` map. Never hand-write an if/elif chain —
`demo0_population_gate.py`'s own docstring states a chain "could silently reorder."

**Atomic validate-then-write pattern** (`demo0_authority_record.py:594-638`):
```python
def write_authority_record(record: dict, *, output_path: Path) -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(record), key=lambda e: list(e.path))
    if errors:
        first = errors[0]
        raise AuthorityRecordInvalidError(f"{first.json_path}: {first.message}")

    contradictions = _semantic_contradictions(record)
    if contradictions:
        raise AuthorityRecordInvalidError(contradictions[0])

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="\n") as fh:
            json.dump(record, fh, indent=2, sort_keys=False, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise
```
Copy this three-guard shape verbatim (schema validate -> semantic-contradiction check -> atomic
`.tmp` + `os.replace`) for writing `generated/demo/demo_0_control_support_matrix.json`. This is the
same pattern `test_an_interrupted_write_leaves_the_previous_record_intact` already proves for the
authority record; the equivalent new test for this module should mirror that test's name and shape.

**Reading the 80-control population without re-deriving it** (confirmed shape this session):
```python
record = json.loads(
    Path("generated/demo/demo_0_authority_record.json").read_text(encoding="utf-8")
)
control_ids = record["population_gate_result"]["VALIDATED_CONTROL_IDS"]
```
Never re-run `evaluate_population`/`evaluate_authoritative_population` — this is the single most
important anti-pattern for this file per RESEARCH.md.

**Enforced-claim-gate constant-comment discipline.** Every new `Final[...]` constant in this module
(the state-precedence tuple, any new `CANDIDATE_SOURCE_PATHS`-style tuple) must either avoid the
frozen claim vocabulary (`prove*`, `verif*`, `enforc*`, `assert*`, `guarant*`, `cross-check*`,
`duplicat*`, `consumed`) in its attached comment, or carry a real
`# enforced-by: tests/<file>.py::<test_name>` marker resolving to a collected test — see
`tests/test_portfolio_enforced_claim_gate.py:251-262,395-421` for the exact scanned vocabulary and
`15-AUTHORITY-DECISIONS.md` § 5 for the two real prior offenders this gate already caught.

---

### `schemas/demo0_control_support_matrix.schema.json` (config, validate-before-write)

**Analog:** `schemas/demo0_authority_record.schema.json`

**`additionalProperties: false` discipline + `if`/`then` cross-field invariant pattern**
(`schemas/demo0_authority_record.schema.json:265-296`):
```json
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
Apply the identical `if`/`then` shape keyed on `demo_eligible` (implies all ten
`eligibility_conditions` == `DEMONSTRATED`) and on `machine_support_state == "MACHINE_READY"`
(implies conditions #3/#4/#5/#7/#8/#9 == `DEMONSTRATED`, per D16-13) — this makes CTRL-03's two
inversions structural at the schema layer, in addition to the required behavioural mutation-kill
test.

**Ten-key tri-state `eligibility_conditions` fragment** (new, D16-08, following the same
`additionalProperties: false` discipline as the rest of the authority-record schema):
```json
"eligibility_conditions": {
  "type": "object",
  "additionalProperties": false,
  "required": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"],
  "properties": {
    "1": { "$ref": "#/$defs/condition_result" },
    "...": "..."
  }
}
```
`$defs.condition_result` = `{ "enum": ["DEMONSTRATED", "NOT_DEMONSTRATED", "FAILED"] }` plus a
sibling `evidence` string field.

---

### `tests/test_demo0_control_support_matrix_schema.py` (test, schema validation)

**Analog:** `tests/test_demo0_authority_record_schema.py` (tracked, confirmed).

Follow its structure: one negative control per structural constraint in the schema (missing
required key, wrong enum value, `additionalProperties` violation, and one negative control per new
`if`/`then` cross-field invariant this phase adds). Use the same `Draft202012Validator` +
`sorted(validator.iter_errors(record), key=lambda e: list(e.path))` call shape as
`demo0_authority_record.py`'s writer, so the test's error-sorting matches the production code's
error-sorting exactly.

---

### `tests/test_demo0_control_support_matrix_mutation_kills.py` (test, mutation-kill harness)

**Analog:** `tests/test_demo0_population_gate_mutation_kills.py`

**`apply_mutant` context-manager pattern** (lines 109-122) — copy verbatim, parameterized to this
phase's module:
```python
def apply_mutant(module: ModuleType, attribute: str, replacement: Callable):
    """Swap `module.attribute` for `replacement`, restoring the original in a `finally`..."""
    original = getattr(module, attribute)
    setattr(module, attribute, replacement)
    try:
        yield
    finally:
        setattr(module, attribute, original)
```

**Driving-test self-exclusion pattern** (lines 125-141) — if this phase's mutation-kill file adds a
self-sweeping "every mutant is killed" driving test (mirroring
`test_every_declared_mutant_is_killed_by_its_named_control`), it must exclude its own name (and any
sibling driving/ledger tests) from whatever `_module_level_test_names`-style discovery it performs,
for the same recursion-avoidance reason documented at lines 125-141.

**Three required mutation-kill tests for this phase, by name convention** (mirroring the analog's
`test_a_<mutation>_is_refused_as_a_<reason>` naming):
- CTRL-03 inversion #1 — an unsupported evaluator can never reach `MACHINE_READY` (RED first).
- CTRL-03 inversion #2 — a no-evidence-authority control can never reach `demo_eligible` (RED
  first).
- D16-07's arm — a renamed control in a mutated `control_catalog.yaml` copy kills condition #1
  (0 real mismatches means this is the only proof the arm fires).
- Per Pitfall 6 (RESEARCH.md), evaluate whether condition #6 (uniformly `NOT_DEMONSTRATED`) and
  condition #2 (uniformly `NOT_DEMONSTRATED` per D16-05/D16-09/D16-10) also need a synthetic
  mutation proving the code path that would produce the opposite tri-state value — these two are
  candidates this research already flags as vacuously passing over live data.
- D16-04's isolation test — no `candidate_*` value feeds `demo_eligible`, `machine_support_state`,
  or any published-side count. Must be observed RED first per CONTEXT.md.

**RED-first collection-count check** (deviation to avoid, from `15-RED-OBSERVATIONS.md`): before
trusting any RED-first failing run as evidence, confirm the `-k` expression collects exactly the
expected number of tests via `--collect-only`, not just that pytest exited non-zero. Phase 15's own
RED capture once silently matched zero tests.

---

## Shared Patterns

### Classification / admission (do not reimplement)
**Source:** `src/hayes_verify/demo0_source_classifier.py` — `classify_from_git_state`,
`eligibility_authority_admission`, `is_draft_named`, `is_repository_relative_path`,
`is_canonical_repository_path`.
**Apply to:** every per-source classification in the row builder, both published and D16-04
candidate-shadow arms. Never write a second classifier, regex, or path-safety predicate — this
module's own docstring names the anti-pattern by citing two real prior bugs in this codebase.

### Ordered-precedence reduction (do not hand-roll an if/elif chain)
**Source:** `src/hayes_verify/demo0_population_gate.py:142-152` (`POPULATION_BLOCKING_REASONS`).
**Apply to:** D16-12's `machine_support_state` reduction, in the new matrix module.

### Atomic schema-validated write
**Source:** `src/hayes_verify/demo0_authority_record.py:594-638` (`write_authority_record`).
**Apply to:** `generated/demo/demo_0_control_support_matrix.json` writer function in the new module.

### Enforced-claim gate maintenance (mandatory co-edit, not a copy-pattern)
**Source:** `tests/test_portfolio_enforced_claim_gate.py:102-188` (`_SWEPT_MODULE_STEMS`, the
`len(discovered_files) == 13` literal).
**Apply to:** any commit that adds `src/hayes_verify/demo0_control_support_matrix.py` (or any
further new `demo0_*.py` file) must, in the same commit, add its stem to `_SWEPT_MODULE_STEMS` and
increment the hand-typed count literal (13 -> 13+N). This is a required edit to an existing tracked
file, not itself a new file with its own analog.

## No Analog Found

None. Every planned file has a role-and-data-flow analog already in the `demo0_*` family built in
Phase 15, per RESEARCH.md's own finding that "every design pattern this phase needs already exists
once in this codebase."

## Metadata

**Analog search scope:** `src/hayes_verify/demo0_*.py`, `schemas/demo0_*.schema.json`,
`tests/test_demo0_*.py`, `tests/test_portfolio_enforced_claim_gate.py`.
**Files scanned:** 7 (all confirmed git-tracked via `git ls-files`).
**Pattern extraction date:** 2026-09-11.
