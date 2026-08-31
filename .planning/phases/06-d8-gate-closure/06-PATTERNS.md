# Phase 6: D8 Gate Closure - Pattern Map

**Mapped:** 2026-08-31
**Files analyzed:** 6 (plus the pinned artifact and two `docs/*.md` records named in scope but not
independently classified — they are covered under file 6's presence/content patterns)
**Analogs found:** 6 / 6

All six files are `tests/`-owned support/gate modules over an already-implemented, already-tested
codebase. There is no `src/` change in this phase (confirmed by RESEARCH.md Open Question 1), so
none of these are "controller/service/model" in the usual sense — the closest fit in the taxonomy is
**test** (role) and **transform / batch** (data flow: read the tree once, derive a structure, compare
against a committed artifact) for files 1–3, and **event-driven / transform** (classify a document's
state into one of a fixed set) for files 4–6.

## File Classification

| New File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `tests/d8_closure_structural_map.py` | utility (generator, `tests/`-owned support module, not a test module) | transform/batch | `tests/aa4_suite_structural_map.py` | exact |
| `tests/test_d8_closure_structural_map.py` | test | transform/batch (golden-comparison) | `tests/test_aa4_suite_structural_map.py` | exact |
| `schemas/aa4_d8_closure_record.schema.json` | config/schema | CRUD (conformance) | `schemas/aa4_sealed_run_record.schema.json` (shape/nesting), `schemas/aa4_one_run_authorization.schema.json` (flat enum/minLength precedent) | exact |
| `tests/test_d8_closure_checkpoint_d4_15.py` | test | event-driven (state classifier) | `tests/test_aa4_run_orchestration_checkpoint_record.py` | exact |
| `tests/test_d8_closure_checkpoint_d5_13.py` | test | event-driven (state classifier) | `tests/test_aa4_suite_checkpoint_record.py` | exact |
| `tests/test_d8_closure_records.py` | test | request-response (citation-integrity) + transform (presence/structure over markdown) | `tests/test_aa4_run_orchestration_purity.py::test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist` (citation-integrity half); no strong analog exists for markdown-structure presence checks — see below | citation-integrity: exact; markdown-presence: none found |

---

## Pattern Assignments

### `tests/d8_closure_structural_map.py` (generator)

**Analog:** `tests/aa4_suite_structural_map.py` (256 lines, full file read)

**Module docstring convention** (lines 1–53): states what the module produces, what must **never**
appear in it (the volatility rule, stated as a hard rule not a style preference), the determinism
constraint (every derivation function is a pure static-analysis read — no clock, no environment, no
prior-run output), the D5-16 collision check performed and confirmed, and the exact generation
command to run, quoted verbatim so a reader does not have to reconstruct it:

```python
# tests/aa4_suite_structural_map.py:42-46
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import aa4_suite_structural_map as m; m.GOLDEN_PATH.write_text(m.serialize_structural_map(m.build_structural_map()), encoding='utf-8')"
```

Copy this exact command shape, re-pointed at the new module name and `GOLDEN_PATH`.

**Imports and repo-root idiom** (lines 55–71):
```python
# tests/aa4_suite_structural_map.py:55-71
from __future__ import annotations

import json
import re
from pathlib import Path

from aa4_suite_coverage_analyser import (
    MODULE_REASON_PREFIXES,
    analyse_coverage,
    derive_test_surface,
    module_owned_reason_codes,
)
from test_aa4_suite_credential_sweep import _PINNED_EXCLUDED_FILES
from test_aa4_suite_lint import _derive_aa4_lint_surface

REPO_ROOT = Path(__file__).resolve().parents[1]
GOLDEN_PATH = REPO_ROOT / "tests" / "fixtures" / "aa4_suite" / "aa4_suite_governance_map.json"
```
Note the cross-module import of private helpers (`_derive_aa4_lint_surface`,
`_PINNED_EXCLUDED_FILES`) directly from sibling test files rather than re-declaring them — this
repo's explicit "import the proved analyser, never paste a second copy" convention. The new
generator should likewise import the purity-gate constants it needs (e.g.
`ALLOWED_IMPORTS`/`assert_pure` names, or simply the pass/fail outcome) from
`test_aa4_launcher_purity`, `test_aa4_live_runtime_purity`, `test_aa4_real_evidence_purity`,
`test_aa4_run_orchestration_purity`, `test_aa4_suite_offline` rather than re-deriving them. The
repo-root idiom `Path(__file__).resolve().parents[1]` (one level up from `tests/`) is used
identically everywhere in this tree — copy it verbatim, do not invent a different resolution path.

**Volatility predicate to import, not reimplement** (lines 88–181):
```python
# tests/aa4_suite_structural_map.py:88-181 (excerpted signature + guidance, full body present)
VOLATILE_KEY_MARKERS: tuple[str, ...] = (
    "passed", "pass_count", "failed", "ruff_version", "tool_version", "timestamp",
    "duration", "blocked_run", "scanned_path_count", "suite_count", "count", "total",
    "sha", "commit", "version", "elapsed", "generated",
)
_ISO_TIMESTAMP_VALUE_PATTERN = re.compile(
    r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?"
)
_HEX_ID_VALUE_PATTERN = re.compile(r"[0-9a-fA-F]{7,}")

def contains_volatile_measurement(value: object) -> bool: ...
```
Per RESEARCH.md's "Don't Hand-Roll" table: **import** `contains_volatile_measurement` from
`tests.aa4_suite_structural_map` (it is a plain importable module, not a test module — no `pytest`
import inside it) rather than writing a second copy. It has already been widened twice against real
misses; a fresh list would reintroduce those exact gaps.

**Core derivation pattern — the "assemble from already-proved sources" shape** (lines 221–248):
```python
# tests/aa4_suite_structural_map.py:221-248
def build_structural_map() -> dict[str, object]:
    """Assemble the four non-volatile sections. Every value is derived fresh from the tree; nothing
    is trusted from a prior run or hand-copied from a plan or SUMMARY."""
    report = analyse_coverage()
    owning_codes: set[str] = set()
    for module_name in MODULE_REASON_PREFIXES:
        owning_codes |= module_owned_reason_codes(module_name)
    reason_codes: dict[str, str] = {
        code: report.covered.get(code, "UNCOVERED") for code in sorted(owning_codes)
    }
    module_code_counts: dict[str, int] = {
        module_name: len(module_owned_reason_codes(module_name))
        for module_name in MODULE_REASON_PREFIXES
    }
    coverage_test_surface = sorted(
        path.resolve().relative_to(REPO_ROOT).as_posix() for path in derive_test_surface()
    )
    return {
        "reason_codes": reason_codes,
        "module_code_counts": module_code_counts,
        "credential_sweep_exclusions": _credential_sweep_exclusion_reasons(),
        "file_surfaces": {
            "lint_surface": sorted(_derive_aa4_lint_surface()),
            "coverage_test_surface": coverage_test_surface,
        },
    }
```
The Phase 6 generator's `build_d8_closure_record()`-equivalent should follow this exact shape: one
dict-returning function, each top-level key populated by calling into an already-proved external
function (a purity gate's outcome, a checkpoint classifier's state, the authorization JSON's
structured fields), never by re-implementing the derivation locally. Per D6-02, the **pinned**
sections (gap dispositions, GATE-02 scope confirmation, four ledger counters) are the one place this
phase's generator must depart from pure derivation — those are Python literals inside the generator
module itself (or a small pinned-data dict alongside `build_...()`), exactly as Pattern 2 in
RESEARCH.md describes; there is no existing precedent for this half because it is genuinely new
design.

**Fixed serializer — copy verbatim, do not rewrite** (lines 251–255):
```python
# tests/aa4_suite_structural_map.py:251-255
def serialize_structural_map(mapping: dict[str, object]) -> str:
    """The one fixed serializer every comparison in this phase uses. `sort_keys=True` makes byte
    ordering independent of any dict's insertion order; the trailing newline matches
    `tests/test_aa4_run_orchestration.py`'s golden-fixture convention."""
    return json.dumps(mapping, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
```

---

### `tests/test_d8_closure_structural_map.py` (golden-comparison + structural + volatility gate)

**Analog:** `tests/test_aa4_suite_structural_map.py` (336 lines, full file read)

**Imports** (lines 18–30):
```python
# tests/test_aa4_suite_structural_map.py:18-30
from __future__ import annotations

import itertools
import json

from aa4_suite_coverage_analyser import MODULE_REASON_PREFIXES, module_owned_reason_codes
from aa4_suite_structural_map import (
    GOLDEN_PATH,
    _classify_credential_sweep_exclusion,
    build_structural_map,
    contains_volatile_measurement,
    serialize_structural_map,
)
```
The new test file imports its sibling generator module the same way (`from d8_closure_structural_map
import GOLDEN_PATH, build_..., serialize_...`), plus `contains_volatile_measurement` re-exported (or
imported transitively) from `aa4_suite_structural_map` if reused rather than reimplemented (see
generator section above).

**First-diverging-line diagnostic — copy both helpers verbatim, re-pointed** (lines 35–89):
```python
# tests/test_aa4_suite_structural_map.py:35-52
_MISSING_LINE = object()

def _first_differing_line_index(produced_lines: list[str], golden_lines: list[str]) -> int | None:
    return next(
        (
            i
            for i, (a, b) in enumerate(
                itertools.zip_longest(produced_lines, golden_lines, fillvalue=_MISSING_LINE)
            )
            if a != b
        ),
        None,
    )
```
```python
# tests/test_aa4_suite_structural_map.py:55-89 (excerpt — trailing-byte special case first,
# then delegate to _first_differing_line_index, then an unreachable-guard assert rather than a
# bare next(...))
def _diverging_map_message(produced: str, golden: str) -> str:
    produced_lines = produced.splitlines()
    golden_lines = golden.splitlines()
    if produced_lines == golden_lines:
        return (
            "golden structural map differs only in trailing bytes (no line differs) -- most likely "
            f"a trailing-newline or CRLF difference: produced ends {produced[-8:]!r}, golden ends "
            f"{golden[-8:]!r}"
        )
    first_diff = _first_differing_line_index(produced_lines, golden_lines)
    assert first_diff is not None, (
        "unreachable: the line lists were already known to differ (produced_lines != golden_lines)"
    )
    produced_display = produced_lines[first_diff] if first_diff < len(produced_lines) else "<missing>"
    golden_display = golden_lines[first_diff] if first_diff < len(golden_lines) else "<missing>"
    return (
        f"golden structural map diverged at line {first_diff + 1}:\n"
        f"  produced: {produced_display}\n"
        f"  golden:   {golden_display}"
    )
```
Use `itertools.zip_longest` — never bare `zip` — and rename only the local module references
(`GOLDEN_PATH`, `build_...`, `serialize_...`); the diagnostic logic itself must not be re-derived.

**Golden comparison test — build twice for determinism, then compare against committed file**
(lines 92–109):
```python
# tests/test_aa4_suite_structural_map.py:92-109
def test_structural_map_matches_the_golden_byte_for_byte() -> None:
    first_build = serialize_structural_map(build_structural_map())
    second_build = serialize_structural_map(build_structural_map())
    assert first_build == second_build, (
        "serialize_structural_map is not deterministic within a single session: ..."
    )
    produced = first_build
    golden = GOLDEN_PATH.read_text(encoding="utf-8")
    if produced != golden:
        raise AssertionError(_diverging_map_message(produced, golden))
```

**The two mandatory negative controls, named exactly per the phase brief** (lines 112–154):
```python
# tests/test_aa4_suite_structural_map.py:112-127
def test_a_trailing_byte_only_divergence_is_diagnosed_by_name() -> None:
    produced = '{\n  "a": 1\n}\n'
    golden = '{\n  "a": 1\n}'  # identical content, missing only the trailing newline
    assert produced != golden
    assert produced.splitlines() == golden.splitlines()
    message = _diverging_map_message(produced, golden)
    assert "trailing" in message, f"trailing-byte divergence was not diagnosed by name: {message}"
    assert "<missing>" not in message, (...)
```
```python
# tests/test_aa4_suite_structural_map.py:144-154
def test_a_diverging_line_divergence_names_the_line_and_shows_both_sides() -> None:
    produced = "line one\nline two\nline three"
    golden = "line one\nDIFFERENT\nline three"
    message = _diverging_map_message(produced, golden)
    assert "line 2" in message, (...)
    assert "line two" in message, (...)
    assert "DIFFERENT" in message, (...)
```

**Structural-property test read against the committed file directly (never a fresh build)** — this
is where GATE-03's four required properties belong (lines 157–216 for the shape; adapt the specific
assertions to the new schema's `gap_dispositions`/`ledger_counters` sections):
```python
# tests/test_aa4_suite_structural_map.py:157-165 (opening shape)
def test_the_committed_map_carries_the_expected_structural_properties() -> None:
    record = json.loads(GOLDEN_PATH.read_bytes().decode("utf-8-sig"))
    ...
```
Note `read_bytes().decode("utf-8-sig")`, not `read_text(encoding="utf-8")` — this tolerates a BOM
without failing; the same idiom recurs in `tests/test_aa4_one_run_authorization_artifact.py`'s
`_schema()`/`_record()` helpers. Use it for any new file read of a committed JSON artifact.

**The GATE-03 non-vacuous four-part shape maps directly onto this file's existing
"reconcile-don't-just-count" convention** (lines 183–199, the `module_code_counts` reconciliation):
```python
# tests/test_aa4_suite_structural_map.py:183-199
module_code_counts = record["module_code_counts"]
assert set(module_code_counts) == set(MODULE_REASON_PREFIXES), (...)
assert all(count > 0 for count in module_code_counts.values()), (...)
assert sum(module_code_counts.values()) == len(reason_codes), (...)
```
Copy this reconcile-two-derived-collections-against-each-other shape for GATE-03's gap-disposition
artifact: assert the 4 gap-entry keys equal a fixed identifier set (not merely `len == 4`), assert
each `disposition` ∈ `{"closed", "explicitly still open"}`, assert each `enforcing_evidence` is
non-empty, assert each `residuals` key is present.

**Volatility guard, if reused, needs no new control** (lines 257–336) — this test module already
non-vacuously proves `contains_volatile_measurement`; if the Phase 6 module imports and applies it
unchanged to its own committed artifact, no additional control is required per RESEARCH.md's
Validation Architecture note. If Phase 6 introduces a genuinely new volatile-shaped field, add one
control per new marker/value-shape, mirroring the WR-10/WR-G10 controls at lines 273–312 exactly (one
assertion per marker, one assertion per value-shape, plus a reverse/negative-half control for each).

**GATE-04's pin-vs-note-text divergence gate has no existing analog to copy directly** — it is new
design (RESEARCH.md Pattern 2, confirmed MEDIUM confidence). The closest structural precedent for
"drive the predicate against a known-offending synthetic input before trusting it against the real
file" is the volatility guard's own non-vacuity block (lines 268–284 above) — follow that shape: build
a synthetic record whose pinned `issued_tokens: 1` does not match the frozen `note` field's `"issued
tokens 0"` substring, assert the comparison function returns non-equal/fails, **then** run the same
function against the real committed `note` text and assert it matches.

---

### `schemas/aa4_d8_closure_record.schema.json`

**Analogs:** `schemas/aa4_sealed_run_record.schema.json` (108 lines, full file read — nested-object
shape with `$defs`) and `schemas/aa4_one_run_authorization.schema.json` (36 lines, full file read —
flat shape, the direct model for a flatter Phase 6 record).

**Root shape convention — copy verbatim structure** (both files, lines 1–8 of each):
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://hayes-verify.local/schemas/aa4_d8_closure_record.schema.json",
  "title": "...",
  "description": "...",
  "type": "object",
  "additionalProperties": false,
  "required": [ ... ]
}
```
Every existing AA4 schema in this repo sets `additionalProperties: false` at the root **and** at
every nested object (`schemas/aa4_sealed_run_record.schema.json:46`, `:79`, `:91` — each `$defs`
entry repeats it). The new schema must do the same for its `gap_dispositions[i]` entries.

**`enum` usage precedent** (`schemas/aa4_one_run_authorization.schema.json:25,33`):
```json
"status": { "enum": ["active", "expired", "revoked", "superseded"] },
"record_kind": { "enum": ["AUTHORIZATION_OF_RECORD", "FIXTURE_NOT_A_REAL_GRANT"] }
```
and (`schemas/aa4_sealed_run_record.schema.json:31-33`):
```json
"execution_state": { "enum": ["EXECUTION_BLOCKED"] },
"result_state": { "enum": ["UNRESOLVED"] },
"aggregate_underlying_result": { "enum": ["UNRESOLVED", "EXECUTION_BLOCKED", "FAIL"] }
```
Use this exact form for `disposition: { "enum": ["closed", "explicitly still open"] }` — a bare
2-value list, matching the smallest existing enum precedent (`execution_state`) rather than
inventing new enum syntax.

**`minLength` precedent** (`schemas/aa4_one_run_authorization.schema.json:24,26-27,31-32`):
```json
"authorization_id": { "type": "string", "minLength": 1 },
"window_start_utc": { "type": "string", "minLength": 20 },
"target_id": { "type": "string", "minLength": 1 },
"control_id": { "type": "string", "minLength": 1 }
```
Use `"minLength": 1` for `enforcing_evidence` — the exact precedent already used for every
"non-empty identifier string" field in this schema family.

**`oneOf`/nullable pattern, if a field needs to be optionally absent-vs-null distinguished**
(`schemas/aa4_sealed_run_record.schema.json:34-39`):
```json
"primary_reason": {
  "oneOf": [
    { "type": "null" },
    { "type": "string", "pattern": "^ORCH_[A-Z0-9_]+$" }
  ]
}
```
Not obviously needed for Phase 6's shape (D6-05's `residuals` field may be an empty string/list, not
null), but is the precedent to reach for if a nullable-but-required field is needed.

**Runtime loader + `Draft202012Validator` usage — copy the loader shape, not necessarily the
`SealedRecordValidator` class itself** (`src/hayes_verify/aa4_run_record_sink.py:258-307`):
```python
# src/hayes_verify/aa4_run_record_sink.py:270-280
def sealed_record_errors(record: dict) -> list[str]:
    """Validation messages for `record` against the committed sealed-run-record schema.
    Returns `[]` for a valid record. ..."""
    schema = _load_sealed_record_schema()
    validator = Draft202012Validator(schema)
    return sorted(error.message for error in validator.iter_errors(record))
```
Phase 6 has **no `src/` module** (confirmed — see RESEARCH.md Open Question 1), so there is no
runtime consumer to mirror `SealedRecordValidator`'s three-key verdict class; the schema is only ever
loaded and applied from inside the new `tests/*.py` gate files. The pattern to copy instead is the
**test-time** loader, exactly as `tests/test_aa4_one_run_authorization_artifact.py:42-47,77-85` does:
```python
# tests/test_aa4_one_run_authorization_artifact.py:20-21,42-47,77-85
AUTHORIZATION_SCHEMA = REPO_ROOT / "schemas" / "aa4_one_run_authorization.schema.json"
AUTHORIZATION_RECORD = REPO_ROOT / "schemas" / "aa4_one_run_authorization.json"

def _schema() -> dict:
    return json.loads(AUTHORIZATION_SCHEMA.read_text(encoding="utf-8-sig"))

def _record() -> dict:
    return json.loads(AUTHORIZATION_RECORD.read_text(encoding="utf-8-sig"))

def test_authorization_schema_is_self_valid():
    schema = _schema()
    Draft202012Validator.check_schema(schema)
    assert schema["additionalProperties"] is False

def test_committed_authorization_record_validates():
    errors = list(Draft202012Validator(_schema()).iter_errors(_record()))
    assert errors == []
```
Copy this four-function shape (`_schema()`, `_record()`, `test_..._schema_is_self_valid`,
`test_committed_..._record_validates`) into `tests/test_d8_closure_structural_map.py`, re-pointed at
`schemas/aa4_d8_closure_record.schema.json` and the pinned artifact's own path.

**Negative-control precedent for schema rejection** (`tests/test_aa4_one_run_authorization_artifact.py:117-138`):
```python
# tests/test_aa4_one_run_authorization_artifact.py:117-123, 132-138
def test_absent_granted_to_key_and_explicit_null_are_distinguishable():
    missing = _fixture("authorization_malformed_missing_granted_to_NOT_A_REAL_GRANT.json")
    assert "granted_to" not in missing
    missing_errors = list(Draft202012Validator(_schema()).iter_errors(missing))
    assert len(missing_errors) >= 1
    assert any("'granted_to' is a required property" in e.message for e in missing_errors)

def test_absent_status_key_is_rejected():
    missing_status = _fixture("authorization_malformed_missing_status_NOT_A_REAL_GRANT.json")
    assert "status" not in missing_status
    errors = list(Draft202012Validator(_schema()).iter_errors(missing_status))
    assert any("'status' is a required property" in e.message for e in errors)
```
Use `Draft202012Validator(_schema()).iter_errors(synthetic_instance)` against an in-memory dict
literal rather than a fixture file for Phase 6's negative controls (a near-miss `"Closed"` disposition,
an empty `enforcing_evidence` string) — no fixture directory is warranted for a single-artifact
schema; construct the synthetic instances inline in the test, per the phase brief's own suggested
shape.

---

### `tests/test_d8_closure_checkpoint_d4_15.py` and `tests/test_d8_closure_checkpoint_d5_13.py`

**Analogs:** `tests/test_aa4_run_orchestration_checkpoint_record.py` (D4-15's own instance —
`RULING_HEADING`/`PHASE_DIR` spot-read) and `tests/test_aa4_suite_checkpoint_record.py` (D5-13's own
instance, 350 lines, full file read).

**The exact separation mechanism — report this precisely, per the phase brief's explicit request.**
CONTEXT.md's prose ("asserted to contain zero references to Phase 4's plan") does **not** match what
exists in the tree. I grepped `tests/test_aa4_suite_checkpoint_record.py` for any literal
"zero references" / "no references to Phase 4" assertion and found none. The real mechanism is two
independent things, both required, neither alone sufficient:

1. **Directory scoping.** `_checkpoint_plans()` globs `*-PLAN.md` only inside that file's own
   `PHASE_DIR`:
   ```python
   # tests/test_aa4_suite_checkpoint_record.py:50-51, 67-80
   PHASE_DIR = REPO_ROOT / ".planning" / "phases" / "05-fixture-test-suite-static-verification"
   ...
   def _checkpoint_plans() -> list[Path]:
       return sorted(
           path
           for path in PHASE_DIR.glob("*-PLAN.md")
           if CHECKPOINT_TASK_MARKER in path.read_text(encoding="utf-8")
       )
   ```
   ```python
   # tests/test_aa4_run_orchestration_checkpoint_record.py:44
   PHASE_DIR = REPO_ROOT / ".planning" / "phases" / "04-run-orchestration"
   ```
   Two different `PHASE_DIR` values structurally prevent either file's glob from ever reading the
   other phase's `*-PLAN.md`/`*-SUMMARY.md`.

2. **A distinct `RULING_HEADING` literal string per instance**, used both to slice the ruling section
   out of a SUMMARY and (implicitly) as the human-readable marker a developer's response is recorded
   under:
   ```python
   # tests/test_aa4_run_orchestration_checkpoint_record.py:47
   RULING_HEADING = "## Checkpoint — Phase 4 scope (blocking human ruling on two new capabilities)"
   # tests/test_aa4_suite_checkpoint_record.py:54-56
   RULING_HEADING = (
       "## Checkpoint — Phase 5 vocabulary completeness (blocking human ruling on the D5-01 residual)"
   )
   ```

**For Phase 6's two new files:** give `tests/test_d8_closure_checkpoint_d4_15.py` and
`tests/test_d8_closure_checkpoint_d5_13.py` each their own `PHASE_DIR` — almost certainly both
pointed at `.planning/phases/06-d8-gate-closure/` (this phase's own plan/SUMMARY files, not Phase 4's
or Phase 5's — re-scanning `04-*-PLAN.md`/`05-*-PLAN.md` from a Phase 6 gate would be "widening a
prior phase's gate", the explicit anti-pattern) — and each its own `RULING_HEADING` string, textually
distinct from both existing headings above **and** from each other, e.g. something like `"##
Checkpoint — D4-15 re-presentation (blocking human ruling, Phase 6)"` and `"## Checkpoint — D5-13
re-presentation (blocking human ruling, Phase 6)"` (exact wording is planner's discretion). Do **not**
attempt to write a "contains zero references to the other's plan" assertion by grepping for the
other's plan number — no such assertion exists in the analog, and inventing one to satisfy a
misreading of CONTEXT.md would be redundant with (and weaker than) the directory-scoping + distinct-
heading mechanism that actually provides the guarantee.

**The four-state classifier — copy the three helper functions and the constants verbatim, re-pointed
only at the new `RULING_HEADING`** (`tests/test_aa4_suite_checkpoint_record.py:53-59, 83-141`):
```python
# tests/test_aa4_suite_checkpoint_record.py:53-59
CHECKPOINT_TASK_MARKER = "checkpoint:human-verify"
RULING_HEADING = "..."   # distinct per new file
VERBATIM_MARKER = "DEVELOPER RESPONSE (VERBATIM):"
NOT_PERFORMED_MARKER = "RULING NOT PERFORMED"
PARTIAL_MARKER = "PARTIAL RULING"
```
```python
# tests/test_aa4_suite_checkpoint_record.py:83-87
def _ruling_section(text: str) -> str | None:
    if RULING_HEADING not in text:
        return None
    return text[text.index(RULING_HEADING) :]
```
```python
# tests/test_aa4_suite_checkpoint_record.py:90-112 (CR-03 paragraph-scoping fix, must be preserved)
def _has_nonempty_line_after(section: str, marker: str) -> bool:
    remainder = section[section.index(marker) + len(marker) :]
    for line in remainder.splitlines():
        if line.lstrip().startswith("#"):
            break
        if line.strip():
            return True
    return False
```
```python
# tests/test_aa4_suite_checkpoint_record.py:115-141
def _summary_state(text: str) -> str:
    section = _ruling_section(text)
    if section is None:
        return "DEFECT"
    has_verbatim = VERBATIM_MARKER in section
    has_not_performed = NOT_PERFORMED_MARKER in section
    if has_verbatim and has_not_performed:
        return "PARTIAL" if PARTIAL_MARKER in section else "DEFECT"
    if has_verbatim:
        return "RULED" if _has_nonempty_line_after(section, VERBATIM_MARKER) else "DEFECT"
    if has_not_performed:
        return "NOT PERFORMED" if _has_nonempty_line_after(section, NOT_PERFORMED_MARKER) else "DEFECT"
    return "DEFECT"
```

**The non-vacuity guard — mandatory, name it exactly this shape** (lines 163–174):
```python
# tests/test_aa4_suite_checkpoint_record.py:163-174
def test_phase_contains_at_least_one_checkpoint_plan():
    plans = _checkpoint_plans()
    assert plans != [], "no checkpoint:human-verify plan found under PHASE_DIR"
    assert any(path.name == "05-06-PLAN.md" for path in plans), (...)
```
Re-point the second assertion at whichever Phase 6 plan file actually carries the
`checkpoint:human-verify` task for D4-15 / D5-13 respectively.

**The CR-06 loop-skip fix — must be preserved, not silently dropped** (lines 260–279 of the main
gate function, and the dedicated regression test at lines 180–236): `pytest.skip` is **only** called
after every plan has been classified and every DEFECT has already been asserted against — never
inside the loop on the first missing SUMMARY. Copy `test_a_defect_in_a_later_plan_is_caught_even_when
_an_earlier_plan_has_no_summary` (lines 180–236) verbatim, re-pointed at the new module's
`PHASE_DIR`/`_summary_state` via `monkeypatch.setattr`.

**The seven-control non-vacuity block inside the main gate** (lines 280–319) — copy the shape: one
`assert _summary_state(...) == "RULED"` / `"NOT PERFORMED"` / `"PARTIAL"`, and four separate DEFECT
constructions (heading absent; heading present but no marker; both markers without
`PARTIAL_MARKER`; marker present but the CR-03 empty-then-later-section case). All seven use the
file's own `RULING_HEADING`, so they will differ textually between the two new files without any
further reasoning.

**The anti-fabrication sweep — the named function the brief asks for** (lines 331–349):
```python
# tests/test_aa4_suite_checkpoint_record.py:144-157, 331-349
_APPROVAL_ASSERTION_WORDS: tuple[str, ...] = ("approved", "ruling given", "developer confirmed")

def _claims_ruling_without_verbatim_marker(text: str) -> bool:
    section = _ruling_section(text)
    if section is None:
        return False
    lower = section.lower()
    if not any(word in lower for word in _APPROVAL_ASSERTION_WORDS):
        return False
    return VERBATIM_MARKER not in section

def test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker():
    offenders = [
        path.name
        for path in sorted(PHASE_DIR.glob("*-SUMMARY.md"))
        if _claims_ruling_without_verbatim_marker(path.read_text(encoding="utf-8"))
    ]
    assert offenders == [], (...)
    # Non-vacuity, mandatory:
    synthetic_offender = f"{RULING_HEADING}\n\napproved\n"
    assert _claims_ruling_without_verbatim_marker(synthetic_offender) is True
```
Copy into both new files, each sweeping its own `PHASE_DIR` (Phase 6's own `*-SUMMARY.md` files) with
its own `RULING_HEADING` baked into the synthetic-offender control.

**Module docstring convention for these two files** — follow the analog's shape (lines 1–41 of
`tests/test_aa4_suite_checkpoint_record.py`): state the Phase-1 fabrication history briefly, state
which prior phase's shape is being copied (Phase 4's, the "more-corrected sibling"), state which
specific judgement this instance re-presents (D4-15 or D5-13, quoting CONTEXT.md's own wording), and
close with the one-line disclosure this repo's convention requires: "This file reads only
`.planning/` documents as plain text and imports no first-party (`hayes_verify.*`) module — it is a
governance-record gate, not a code gate." (verbatim from line 39–40 of the analog, true of the new
files too).

---

### `tests/test_d8_closure_records.py` (citation-integrity + presence/non-emptiness + GATE-05 absence)

**Analog for citation-integrity (the strongest match in this whole phase):**
`tests/test_aa4_run_orchestration_purity.py::test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist`
(lines 736–812, full function read).

**The mechanism: resolve a named test to a real, AST-discoverable function — never import the
module** (lines 759–811, the two-half structure):
```python
# tests/test_aa4_run_orchestration_purity.py:759-773 (half one: self-derived tuple)
this_module = sys.modules[__name__]
self_gate_names = tuple(
    sorted(
        name
        for name, value in vars(this_module).items()
        if name.startswith("test_")
        and inspect.isfunction(value)
        and getattr(value, "__module__", None) == __name__
    )
)
assert self_gate_names, "no gate names discovered in this module -- vacuous self-derivation"
```
```python
# tests/test_aa4_run_orchestration_purity.py:775-791 (half two: extract references from
# <threat_model> blocks in every phase-owned PLAN.md)
plan_dir = REPO_ROOT / ".planning" / "phases" / "04-run-orchestration"
reference_pattern = re.compile(r"(tests/[A-Za-z0-9_./]+\.py)::(test_[A-Za-z0-9_]+)")
references: list[tuple[str, str, str]] = []
for plan_path in sorted(plan_dir.glob("04-*-PLAN.md")):
    if plan_path.name in _DEFERRED_PLAN_AUDIT_ENTRIES:
        continue
    text = plan_path.read_text(encoding="utf-8")
    match = re.search(r"<threat_model>(.*?)</threat_model>", text, re.DOTALL)
    assert match is not None, f"{plan_path.name} carries no <threat_model> block"
    threat_model_text = match.group(1)
    for test_file, test_name in reference_pattern.findall(threat_model_text):
        references.append((plan_path.name, test_file, test_name))
assert len(references) >= 20, (...)
```
```python
# tests/test_aa4_run_orchestration_purity.py:793-811 (resolution: AST-parse, never import)
missing: list[str] = []
for plan_name, test_file, test_name in references:
    test_path = REPO_ROOT / test_file
    if test_file == _THIS_FILE_ENTRY:
        if test_name not in self_gate_names:
            missing.append(f"{plan_name}: {test_file}::{test_name} (function not defined)")
        continue
    if not test_path.is_file():
        missing.append(f"{plan_name}: {test_file}::{test_name} (file does not exist)")
        continue
    tree = ast.parse(test_path.read_text(encoding="utf-8"))
    defined = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    if test_name not in defined:
        missing.append(f"{plan_name}: {test_file}::{test_name} (function not defined)")
assert missing == [], f"gate name(s) cited by plan threat models do not exist: {missing}"
```
This is the exact mechanism GATE-02's citation-integrity requirement depends on: it never imports the
target module (avoiding unrelated import-time side effects), it uses `ast.parse` +
`ast.FunctionDef` walk to prove the named test really exists as a callable function, and it resolves
`file::name` pairs extracted by regex from a specific XML-ish tagged block. For Phase 6, adapt the
**source** of citations: instead of `<threat_model>` blocks in `04-*-PLAN.md`, the source is the
implementation-review record's own prose (`docs/aa4-d8-implementation-review.md` or whatever name the
planner picks) — every "confirmed by `test_X`" citation in that markdown file must resolve the same
way. The `reference_pattern` regex (`tests/[A-Za-z0-9_./]+\.py)::(test_[A-Za-z0-9_]+)`) is directly
reusable if the markdown record cites tests in the same `path::name` notation; otherwise adapt the
regex to whatever citation convention the markdown record actually uses (a plan decision, not fixed
by this pattern).

**No strong analog exists for asserting over markdown *document structure* itself** (headings,
required sections, non-emptiness) — I searched for any test reading a `.md` file for heading/section
presence outside the checkpoint-classifier shape (which reads a `.md` file but classifies ruling
*state*, not document *structure*) and found none. The closest transferable idiom is the checkpoint
files' own `path.read_text(encoding="utf-8")` + substring/regex scan over the full text (see
`_ruling_section`, `_claims_ruling_without_verbatim_marker` above) — the new presence checks should
follow that same "read as plain text, assert substrings/headings present and non-empty" idiom rather
than pulling in a markdown parser (none is imported anywhere in this tree; adding one would violate
the D-01 "no new dependency" pin).

**GATE-05 absence assertions — no direct analog; compose two existing idioms.** (1) File-existence
absence, using the same idiom as `test_path.is_file()` above:
```python
assert not (REPO_ROOT / "schemas" / "aa4_one_run_authorization_002_request.json").exists()
```
(2) `granted_to`/`granted_by` non-population sweep, composing the credential-sweep's own
"scan every tracked+untracked path" idiom (`tests/test_aa4_suite_credential_sweep.py:205-217`, see
below) with a simple substring/JSON-key check over the new artifact only (not repository-wide — GATE-
05's absence claim is scoped to "this phase's own artifact," not the whole tree).

---

## Shared Patterns

### Repo-root resolution idiom (used identically in every file read this session)
```python
REPO_ROOT = Path(__file__).resolve().parents[1]
```
One level up from `tests/` (or from `schemas/`, if ever needed there). Every new file in this phase
must use this exact expression — never `os.getcwd()`, never a hard-coded absolute path, never
`Path(__file__).parent.parent` (equivalent but not the idiom this repo standardizes on). Confirmed
present verbatim in `tests/aa4_suite_structural_map.py:70`,
`tests/test_aa4_one_run_authorization_artifact.py:19`,
`tests/test_aa4_suite_checkpoint_record.py:50`,
`tests/test_aa4_run_orchestration_checkpoint_record.py` (same pattern, spot-checked).

### Reading committed JSON with BOM tolerance
```python
json.loads(GOLDEN_PATH.read_bytes().decode("utf-8-sig"))
# or, for a schema/record pair:
def _schema() -> dict:
    return json.loads(AUTHORIZATION_SCHEMA.read_text(encoding="utf-8-sig"))
```
Both forms appear (`.read_bytes().decode(...)` and `.read_text(encoding=...)`), both specifying
`"utf-8-sig"`. Apply to every new read of a committed JSON file. Markdown files, by contrast, are
read with plain `encoding="utf-8"` everywhere (no BOM tolerance needed/used for `.md`).

### Module docstring convention (all `tests/test_aa4_*.py` files)
Every analyzed file opens with a substantial docstring (30–50+ lines is typical, not a one-liner)
that states: what defect or review finding motivated the file, which prior phase's shape is being
copied and why, any deliberate deviation from that shape, and a one-line self-description of what the
file reads/imports (e.g. "This file reads only `.planning/` documents as plain text and imports no
first-party module"). New Phase 6 files should match this depth — it is load-bearing documentation in
this codebase, not boilerplate.

### Import style
```python
from __future__ import annotations

import <stdlib modules, alphabetical>
from pathlib import Path

import pytest                      # only in files that use pytest.skip/parametrize/fixtures
from <sibling_test_module> import (  # cross-module reuse of private helpers, alphabetical within group
    ...
)

from hayes_verify import <module>  # only if a src/ module needs importing — none of the six new
                                    # files import from hayes_verify.* per current design
```
`from __future__ import annotations` is the first line of every single file read this session, with
no exception.

### No `conftest.py`, no `tests/__init__.py` — confirmed still true
```
$ ls tests/conftest.py tests/__init__.py
ls: cannot access 'tests/conftest.py': No such file or directory
ls: cannot access 'tests/__init__.py': No such file or directory
```
Helpers stay module-local; a new file needing a helper another file already defined imports it
directly (`from test_aa4_suite_checkpoint_record import ...`) rather than promoting it to a shared
conftest fixture.

### Credential-sweep constraint — what the new `docs/*.md` prose must avoid
**Source:** `tests/test_aa4_suite_credential_sweep.py:143-148` (three patterns), `:255-261` (5-entry
pinned exclusion tuple), `:213-217` (scanned surface = tracked ∪ untracked, repository-wide):
```python
# tests/test_aa4_suite_credential_sweep.py:143-148
TOKEN_PATTERN: re.Pattern[str] = re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}")
FINE_GRAINED_PATTERN: re.Pattern[str] = re.compile(r"github_pat_[A-Za-z0-9_]{40,}")
PEM_PATTERN: re.Pattern[str] = re.compile(
    r"-----BEGIN ((?:[A-Z0-9 ]+ )?PRIVATE KEY(?: BLOCK)?)-----.*?-----END \1-----",
    re.DOTALL | re.IGNORECASE,
)
```
```python
# tests/test_aa4_suite_credential_sweep.py:255-261
_PINNED_EXCLUDED_FILES: tuple[str, ...] = (
    ".planning/phases/04-run-orchestration/04-08-SUMMARY.md",
    ".planning/phases/05-fixture-test-suite-static-verification/05-PATTERNS.md",
    ".planning/phases/05-fixture-test-suite-static-verification/05-RESEARCH.md",
    "tests/test_aa4_launcher_purity.py",
    "tests/test_aa4_run_orchestration_purity.py",
)
```
This sweep runs over **every tracked and untracked path in the repository** (`git ls-files` plus
`git ls-files --others --exclude-standard`), so any new `docs/*.md` file is automatically in scope —
it needs no separate opt-in. The two new markdown records must not contain: any `gh[pousr]_` token
36+ chars, any `github_pat_` string 40+ chars, or any `-----BEGIN ... PRIVATE KEY...-----END...-----`
block — not even as an illustrative synthetic example — or the new record itself becomes a
credential-sweep offender and turns this gate red in the same plan that wrote it. **Correction to
CLAUDE.md's own worked example:** the "sweeps for six patterns" language refers to a different,
narrower Phase-1-only test (`tests/test_aa4_launcher_purity.py:342`'s
`test_no_key_material_in_repository`, six literal substrings over Phase 1's 13 owned files) — do not
cite that test for Phase 6's repository-wide exposure; cite `test_aa4_suite_credential_sweep.py`'s
three-regex sweep instead. If a docs record needs to add a genuinely new pinned exclusion entry (it
should not need to — no legitimate reason for Phase 6 prose to contain a credential-shaped string
exists), that must be its own explicit, reasoned task, never a silent 6th tuple entry.

### `Draft202012Validator` usage convention
```python
from jsonschema import Draft202012Validator
Draft202012Validator.check_schema(schema)                       # schema self-validity
list(Draft202012Validator(schema).iter_errors(record))           # instance conformance, list of errors
```
Never `validator.validate(record)` (which raises on first error) for a gate that wants to report
*all* violations — every analog file reads uses `.iter_errors(...)`, collecting into a list, so a test
failure message can enumerate every problem at once.

---

## No Analog Found

| File/Aspect | Role | Data Flow | Reason |
|---|---|---|---|
| Markdown document-structure presence check (headings, required sections, non-emptiness) for `docs/*.md` | test | transform/presence | No existing test in this tree asserts over a markdown file's heading structure; the closest idiom (checkpoint classifiers) reads markdown but classifies ruling *state*, not section presence. Planner should use plain substring/regex checks over `path.read_text(encoding="utf-8")`, following the checkpoint files' text-scanning idiom, rather than importing a markdown parser (would violate the D-01 no-new-dependency pin). |
| GATE-04 pin-vs-derived-note-text divergence gate | test | transform (new design) | RESEARCH.md itself flags this as genuinely new design, MEDIUM confidence — no precedent pins a *human judgement* against its own derivable counterpart and fails on divergence. The closest transferable shape is the volatility guard's "drive the predicate against known-offending synthetic input before trusting it against the real file" non-vacuity pattern (`tests/test_aa4_suite_structural_map.py:268-284`). |
| GATE-05 absence-of-request-payload sweep, scoped to the new artifact only | test | transform (new, narrow) | No existing test asserts "no populated `granted_to`/`granted_by` anywhere in a specific new artifact" — the closest existing check (`test_committed_authorization_grantee_is_null_and_carries_no_personal_identifier`, `tests/test_aa4_one_run_authorization_artifact.py:98-114`) asserts this over the *existing* authorization record, not a new one. Compose its non-vacuity-control idiom (construct a synthetic offending copy, assert it is caught) with a plain key-presence check over the new artifact's own JSON. |

---

## Metadata

**Analog search scope:** `tests/*.py` (27 `test_aa4_*.py`/`aa4_*.py` files present), `schemas/*.json`
(all `.schema.json` and instance files), `src/hayes_verify/aa4_run_record_sink.py`,
`.planning/phases/01-github-app-launcher/01-INSPECTION-RECOMMENDATION.md` (format precedent, not
code — not independently excerpted here since D6-06's checkpoint files are the mandated code shape;
the inspection-recommendation document format is CONTEXT.md's own concern, not a code pattern this
report classifies).

**Files scanned (fully read, not grepped):** `tests/aa4_suite_structural_map.py` (256 lines),
`tests/test_aa4_suite_structural_map.py` (336 lines), `tests/test_aa4_suite_checkpoint_record.py`
(350 lines), `schemas/aa4_sealed_run_record.schema.json` (108 lines),
`schemas/aa4_one_run_authorization.schema.json` (36 lines), `schemas/aa4_one_run_authorization.json`
(15 lines), `tests/test_aa4_one_run_authorization_artifact.py` (first 150 lines of a larger file),
`src/hayes_verify/aa4_run_record_sink.py` (lines 240–309), `06-CONTEXT.md`, `06-RESEARCH.md`,
`06-VALIDATION.md` (all full).

**Files scanned via targeted grep + partial read (large-file strategy):**
`tests/test_aa4_run_orchestration_purity.py` (docstring lines 1–71, function body lines 736–812 of a
much larger file), `tests/test_aa4_run_orchestration_checkpoint_record.py` (grep for
`RULING_HEADING`/`PHASE_DIR`/`def test_` only — not fully read, since
`tests/test_aa4_suite_checkpoint_record.py` is its "more-corrected sibling" per RESEARCH.md and was
read in full instead), `tests/test_aa4_suite_credential_sweep.py` (grep for pattern/constant
definitions, then lines 140–270 read directly).

**Pattern extraction date:** 2026-08-31
