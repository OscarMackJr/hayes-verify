# Phase 17: Execution Path & External Target Reconciliation - Pattern Map

**Mapped:** 2026-09-11
**Files analyzed:** 10 (2 modules, 2 schemas, 4+ tests, 2 generated artifacts; manifest file optional)
**Analogs found:** 10 / 10

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/demo0_execution_path_reconciliation.py` | service (reconciliation builder) | batch/transform (read git+AST, write JSON) | `src/hayes_verify/demo0_control_support_matrix.py` | exact |
| `src/hayes_verify/demo0_external_target_criteria.py` (optional split) | service (criteria/data builder) | batch/transform | `src/hayes_verify/demo0_control_support_matrix.py` (ledger/citation sub-pattern) | role-match |
| `schemas/demo0_execution_path_reconciliation.schema.json` | config (JSON Schema) | request-response (validation) | `schemas/demo0_authority_record.schema.json` | exact |
| `schemas/demo0_external_target_criteria.schema.json` | config (JSON Schema) | request-response (validation) | `schemas/demo0_authority_record.schema.json` | exact |
| `tests/test_demo0_execution_path_reconciliation.py` | test | batch/transform + event-driven (closure/fixture) | `tests/test_demo0_control_support_matrix.py` + `tests/test_evaluation.py` | exact |
| `tests/test_demo0_execution_path_reconciliation_schema.py` | test | request-response (schema negative controls) | `tests/test_demo0_authority_record_schema.py` | exact |
| `tests/test_demo0_external_target_criteria.py` | test | batch/transform (string-scan + closure) | `tests/test_demo0_control_support_matrix.py` (ledger tests) + `tests/test_aa4_launcher_purity.py` (closure) | role-match |
| `tests/test_demo0_external_target_criteria_schema.py` | test | request-response | `tests/test_demo0_authority_record_schema.py` | exact |
| `generated/demo/demo_0_execution_path_reconciliation.json` | config (generated data) | batch/transform output | `generated/demo/demo_0_control_support_matrix.json` | exact |
| `generated/demo/demo_0_external_target_criteria.json` | config (generated data) | batch/transform output | `generated/demo/demo_0_authority_record.json` | role-match |
| untracked-file SHA-256 manifest (D17-01) | utility/config (baseline record) | file-I/O | new — no direct analog; use `hashlib` per Research "Supporting" table | none (see No Analog Found) |

## Pattern Assignments

### `src/hayes_verify/demo0_execution_path_reconciliation.py` (service, batch/transform)

**Analog:** `src/hayes_verify/demo0_control_support_matrix.py` (2227 lines; read in full-shape via targeted sections)

**Module docstring + imports pattern** (lines 1-54):
```python
"""Build the published-authority control support matrix (Phase 16, D16-01..D16-15).
...
Both modes declared by `MATRIX_MODES` run through the same functions (D16-04, "one code path, one
flag"). ...
"""

from __future__ import annotations

import argparse
import ast
import json
import os
import sys
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator

from hayes_verify.demo0_git_reader import (
    path_git_state,
    read_blob_bytes_at,
    resolve_head_commit,
)
from hayes_verify.demo0_source_classifier import (
    ACTIVATED,
    CANDIDATE,
    PUBLISHED,
    classify_from_git_state,
)
```
Apply the same shape but do **not** import `demo0_population_gate` (that's Phase 16-specific), and
add `import ast` for D17-02's mechanical closure walk plus `import hashlib` for D17-01's manifest.
Do **not** import `assert_pure` — see Shared Patterns → Import-closure allowlist below.

**Module-level path constants** (lines 56-91):
```python
SCHEMA_VERSION: Final[str] = "1.0.0"
_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
SCHEMA_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "schemas" / "demo0_control_support_matrix.schema.json"
)
DEFAULT_OUTPUT_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "generated" / "demo" / "demo_0_control_support_matrix.json"
)
```
Mirror exactly, renaming to `demo0_execution_path_reconciliation.schema.json` /
`demo_0_execution_path_reconciliation.json`.

**One-code-path-one-flag / published-vs-candidate split** (lines 73-77, docstring lines 11-17):
```python
PUBLISHED_AUTHORITY_MODE: Final[str] = "PUBLISHED_AUTHORITY"
CANDIDATE_SHADOW_MODE: Final[str] = "CANDIDATE_SHADOW"
MATRIX_MODES: Final[frozenset[str]] = frozenset({PUBLISHED_AUTHORITY_MODE, CANDIDATE_SHADOW_MODE})
```
D17-10 mirrors this directly: rename to e.g. `PUBLISHED_GAP_MODE` / `CANDIDATE_DELTA_MODE`. The
candidate pass must attach a **separately labelled** block (never merge into the published gap
list or into `generic_cli_demo_ready`'s inputs). The precedent's isolation test is
`test_candidate_isolation_holds` (see `tests/test_demo0_control_support_matrix.py`) — D17-10 needs
the identically-shaped RED-first mutation test for the gap list / `generic_cli_demo_ready`.

**Atomic writer pattern** (lines 2159-2187, read in full):
```python
def write_control_support_matrix(matrix: dict, *, output_path: Path) -> None:
    """Schema validation, then `_semantic_contradictions`, then an atomic `.tmp` write plus
    `os.replace` with unlink-on-failure ..."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(matrix), key=lambda error: list(error.path))
    if errors:
        first = errors[0]
        raise ControlSupportMatrixInvalidError(f"{first.json_path}: {first.message}")

    contradictions = _semantic_contradictions(matrix)
    if contradictions:
        raise ControlSupportMatrixInvalidError(contradictions[0])

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="\n") as fh:
            json.dump(matrix, fh, indent=2, sort_keys=False, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise
```
Copy this shape verbatim (schema validate → semantic self-consistency check → atomic tmp+replace
→ unlink-on-failure). Add a semantic contradiction to check: no candidate-side value appears in
the published `generic_cli_demo_ready` or gap fields (D17-10's isolation guard belongs here too,
symmetrically with the runtime test).

**`main()` / CLI entrypoint pattern** (lines 2190-2226, read in full):
```python
def main(argv: list[str] | None = None) -> int:
    """... Reproduction command (never a bare `python`, T-1-28):
    `./.venv/Scripts/python.exe -m hayes_verify.demo0_control_support_matrix`."""
    parser = argparse.ArgumentParser(description="...")
    parser.add_argument("--output", default=None, help="...")
    args = parser.parse_args(argv)
    output_path = Path(args.output) if args.output is not None else DEFAULT_OUTPUT_PATH
    ...
    try:
        matrix = build_control_support_matrix(...)
    except ControlSupportMatrixRefusedError as exc:
        print(f"...: {exc}", file=sys.stderr)
        return EXIT_MATRIX_REFUSED
    try:
        write_control_support_matrix(matrix, output_path=output_path)
    except ControlSupportMatrixInvalidError as exc:
        print(f"...: {exc}", file=sys.stderr)
        return EXIT_MATRIX_INVALID
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```
Copy shape; keep the docstring's explicit non-bare-`python` reproduction command per CLAUDE.md.

**Mechanically-derived AST closure pattern (D17-02) — NOT in the analog module, import from test file:**
```python
# Source: tests/test_aa4_launcher_purity.py:104-141 (verified this session)
def import_closure(source: Path, module_name: str) -> tuple[set[str], list[tuple[str, str]]]:
    """Return (top-level packages imported, dynamic-call sites), following only into first-party
    source. Never follows into stdlib or third-party."""
```
Import via `from test_aa4_launcher_purity import import_closure` (matching
`test_portfolio_purity.py:22`'s precedent). Walk from `cli.main`, pin the resulting set `==` a
declared tuple (never a bare hand list checked with `in`/`issuperset`).

**Byte-identity check against `v2.1` (D17-01/D17-02):**
```python
# Source: src/hayes_verify/demo0_git_reader.py:535-563 (existing, reusable — do not reimplement)
def read_blob_bytes_at(commit: str, path: str, *, repository_root: Path) -> bytes | None:
    """Read the raw bytes of the blob committed at `<commit>:<path>` ... Reuses the already-
    allowlisted `cat-file blob --` shape; no new `show` verb is added."""
```
Call with the **dereferenced commit SHA** `85ddb92825ec5f6484c425fdd9d34ec68057b6d9` (never the
tag-object SHA `c946f62c...` — Pitfall 4 in RESEARCH.md), compare against
`Path(path).read_bytes()`.

---

### `src/hayes_verify/demo0_external_target_criteria.py` (service, batch/transform — if split)

**Analog:** `demo0_control_support_matrix.py`'s ledger/citation helpers (`_ledger_entry_from`,
`_source_citation`, lines 1332-1340, 1636-1657) for the "quote + cite" shape D17-13 needs per
criterion, plus the same module-constant / atomic-writer / `main()` shape as above.

**Citation entry pattern** (lines 1336-1340):
```python
def _source_citation(state: str, source_paths: list[str], detail: str) -> dict:
    return {"state": state, "source_paths": source_paths, "detail": detail}
```
Use this shape for each of the eight criteria: `{"id": "TGT-CRIT-01", "text": "<verbatim quote>",
"evidence_kind": "<what DEMO-1 would need>"}`, and for the `not_authorized_by_roadmap_mention`
entries: `{"name": "Telerik", "roadmap_citation": "<file:line or occurrence citation>"}`.

If not split into a second module, fold this into the same `demo0_execution_path_reconciliation.py`
module, but still write two separate output artifacts/schemas per D17-17.

---

### `schemas/demo0_execution_path_reconciliation.schema.json` and `schemas/demo0_external_target_criteria.schema.json` (config)

**Analog:** `schemas/demo0_authority_record.schema.json` (481 lines)

Follow its `additionalProperties: false` + `required: [...]` (every field required) discipline at
every object level, and its `enum` leaves for closed vocabularies (D17-06's `YES`/`NO`/`PARTIAL`;
D17-15's `BLOCKED` target class). Per CLAUDE.md's threat-model rule, every structural constraint
here is a mitigation **only when paired with a negative-control test** that proves rejection fires
(see next section).

---

### `tests/test_demo0_execution_path_reconciliation_schema.py` / `tests/test_demo0_external_target_criteria_schema.py` (test)

**Analog:** `tests/test_demo0_authority_record_schema.py` (668 lines)

**Negative-control philosophy** (lines 1-6, comment header):
```python
# fire -- CLAUDE.md's own rule that a structural constraint ("additionalProperties: false ... every
# field required") is only a mitigation "with the negative control that proves rejection fires."
```
**Derived-not-hand-listed constraint enumeration** (lines 6, 179, 345):
```python
# `additionalProperties: false` objects and for `enum` leaves), never hand-listed, so a future
```
i.e. enumerate every `additionalProperties: false` location and every `enum` leaf **from the
schema itself** (walk the schema JSON), not from a manually maintained Python list, then generate
one negative-control mutation per constraint and assert each is rejected. Mirror this exactly for
both new schemas.

---

### `tests/test_demo0_execution_path_reconciliation.py` (test, batch/transform + event-driven)

**Analogs:**
1. `tests/test_demo0_control_support_matrix.py` (984+ lines) for module-level test shape: fixtures
   (`_real_sources`, `_committed_matrix`, `_schema`, `_synthetic(**edits)`), writer-refusal tests
   (`test_the_writer_refuses_a_schema_invalid_matrix`, `test_an_interrupted_write_leaves_the_
   previous_matrix_intact`), reproducibility tests (`test_two_builds_are_identical`,
   `test_rows_do_not_depend_on_source_listing_order`), and the precedent guard
   `test_matrix_module_does_not_perturb_phase_fifteen_component_discovery` at line 1057 — **mirror
   this exact guard** for the new module (D17's own discovery-token hazard).
2. `tests/test_evaluation.py::test_bootstrap_evaluation_never_promotes` — the `tmp_path` fixture
   run pattern D17-05 test 2 extends: drive `run_evaluation` in-process with `EMS-CTRL-009`
   (`supported: true` per `registry/wave2d_evaluator_registry_v1_5.json:104-111`) and assert
   `evaluation_state: BLOCKED` plus the bootstrap rationale string still fires.
3. `tests/test_aa4_launcher_purity.py::import_closure` (lines 104-141) for the D17-02 closure test,
   with a **synthetic importer non-vacuity control observed RED first** (D17-05 test 1) — assert
   the closure walk actually fires on a planted fixture that imports `evaluator_registry`, before
   asserting the real closure does not.

**Mutation-kill harness pattern** (`test_candidate_isolation_holds`'s shape, referenced at
docstring lines 16-17 and `demo0_control_support_matrix.py` module docstring): observe RED first
against a leak mutant, then GREEN against the real isolation. Apply this identically to D17-12's
mutation test (flip one Q1..Q6 answer, assert `generic_cli_demo_ready` or the gap list changes)
and to D17-10's candidate-isolation test.

---

### `tests/test_demo0_external_target_criteria.py` (test)

**Analogs:**
- `tests/test_demo0_control_support_matrix.py` ledger tests (`test_published_ledger_admission_
  agrees_with_classification`, `_ledger_entry_from`-adjacent tests) for the "cite exactly, verify
  the citation resolves" shape applied to D17-13's eight criteria and D17-14's four-name exclusion
  list.
- `tests/test_aa4_launcher_purity.py::import_closure`, reused (imported, not copied) for D17-16's
  no-contact import-closure allowlist. **Do not reuse `assert_pure` directly** (Pitfall 1 in
  RESEARCH.md: its `ALLOWED_IMPORTS = frozenset({"__future__", "typing"})` at line 50 is a
  module-level global, not a parameter — any module importing `json`/`pathlib`/`hashlib` fails for
  the wrong reason). Write a **new** assertion function in the new test file:
```python
tops, _ = import_closure(module_path, module_name)
assert tops.isdisjoint({"socket", "urllib", "http", "requests", "ssl"})
if "subprocess" in tops:
    # assert the only first-party importer of subprocess in the closure is demo0_git_reader
    ...
```
- Mutation-kill test for D17-14: "any other target-repository identifier appearing anywhere else
  in the artifact" — live data never exercises this arm, so it must be proven by a planted mutant,
  never by an absence count alone (D15-08 discipline, cited in RESEARCH.md § Established Patterns).

---

## Shared Patterns

### Git reads: only through `demo0_git_reader`
**Source:** `src/hayes_verify/demo0_git_reader.py:111-113`
```python
ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset(
    {"status", "describe", "rev-parse", "cat-file", "ls-files", "check-ignore"}
)
```
**Apply to:** any code in either new module that needs `v2.1` blob bytes or git state. There is no
`show` verb — use `read_blob_bytes_at(commit, path, repository_root=...)`, never
`subprocess.run(["git", "show", ...])` directly (Pitfall 3, RESEARCH.md).

### Source classification: only through `demo0_source_classifier`
**Source:** `src/hayes_verify/demo0_source_classifier.py:44-48`
```python
PUBLISHED: Final[str] = "PUBLISHED"
CANDIDATE: Final[str] = "CANDIDATE"
ACTIVATED: Final[str] = "ACTIVATED"
UNRESOLVED: Final[str] = "UNRESOLVED"
```
**Apply to:** every cited source in both new artifacts — D17-01's `UNRESOLVED` state for the
untracked registry/families is this exact vocabulary applied to a new question ("byte-identical to
pre-milestone state?"), never a new boolean invented ad hoc.

### Import-closure allowlist (no-contact proof, D17-16)
**Source:** `tests/test_aa4_launcher_purity.py:104-141` (`import_closure`, imported not copied) —
**never** `assert_pure` (line 144, reads module-global `ALLOWED_IMPORTS` at line 50).
**Apply to:** every new `demo0_*.py` module file, as a new disallow-list assertion in the new
module's own test file.

### Atomic write + schema validation + semantic self-consistency
**Source:** `demo0_control_support_matrix.write_control_support_matrix` (lines 2159-2187)
**Apply to:** both new writer functions — schema-validate first, then a module-specific semantic
contradiction check (candidate isolation, citation completeness), then `.tmp` + `os.replace` +
unlink-on-failure.

### Discovery-token hazard guard
**Source:** `tests/test_demo0_control_support_matrix.py:1057`
(`test_matrix_module_does_not_perturb_phase_fifteen_component_discovery`)
**Apply to:** both new modules' test files — a live `discover_all_components(...)` call compared
against the Phase 15 authority record's `component_inventory`, run **after** confirming the new
module's source never contains the bare literal `"applicability_state"` (build it from parts, or
cite `orchestration.py:10` by line number instead of re-typing the field name). Also run every
`tests/test_demo0_*.py` after adding either module (D17's Claude's-Discretion budget note).

### JSON Schema negative-control enumeration
**Source:** `tests/test_demo0_authority_record_schema.py` (constraint enumeration walks the schema
itself for every `additionalProperties: false` and `enum` leaf, never a hand list)
**Apply to:** both new schema test files.

## No Analog Found

| File | Role | Data Flow | Reason |
|---|---|---|---|
| untracked-file SHA-256 manifest (D17-01) | utility/config | file-I/O | No existing module builds a plain content-hash manifest of on-disk untracked files as a standalone baseline artifact; closest precedent is only the *pattern* of `hashlib` usage cited in RESEARCH.md's Supporting-library table, not a file to copy. Build as a small function inside the new module (or a `--check-manifest` mode of `main()`) following the same atomic-write discipline as `write_control_support_matrix`, with its own small JSON shape (`{"path": ..., "sha256": ..., "recorded_at_commit": ...}` per file), and the D17-03 named re-check command recorded in the plan, not the test suite. |

## Metadata

**Analog search scope:** `src/hayes_verify/` (demo0_* modules), `schemas/` (demo0_authority_record),
`tests/` (test_demo0_control_support_matrix.py, test_demo0_authority_record_schema.py,
test_aa4_launcher_purity.py, test_evaluation.py)
**Files scanned:** 6 read in targeted sections (no re-reads of any range), plus 3 additional files
grepped for line-number anchors
**Pattern extraction date:** 2026-09-11
