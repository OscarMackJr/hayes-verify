# Phase 19: Outputs, Tooling Guarantees & the Terminal Gate - Pattern Map

**Mapped:** 2026-09-13
**Files analyzed:** 13 (new source + schema + test files implied by CONTEXT.md/RESEARCH.md)
**Analogs found:** 13 / 13

All analogs below were verified tracked with `git ls-files -- <path>` before being cited. None is a
`.gsd/` or other gitignored mirror path.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/demo0_summary.py` (summary builder) | service/utility | batch (load-refuse-derive-write) | `src/hayes_verify/demo0_control_support_matrix.py` | exact — same load-refuse-derive-write shape, same repo |
| `src/hayes_verify/demo0_report.py` (or same module) | service/utility | transform (JSON → Markdown) | `src/hayes_verify/demo0_external_target_criteria.py` | role-match — closest-sized `build_*`/`write_*`/`main(argv)` module with a walker precedent |
| `schemas/demo0_summary.schema.json` | config/schema | request-response (validation) | `schemas/demo0_runtime_gap_matrix.schema.json` | exact — `additionalProperties: false`, `required[]`, Draft 2020-12 |
| `tests/test_demo0_summary.py` | test | CRUD (load/derive assertions) | `tests/test_demo0_control_support_matrix.py` (via `demo0_control_support_matrix.py`'s tested surface) | role-match |
| `tests/test_demo0_summary_schema.py` | test | request-response (schema negative controls) | `tests/test_demo0_runtime_gap_matrix_schema.py` | exact |
| `tests/test_demo0_summary_mutation_kills.py` | test | event-driven (mutation kill) | `tests/test_demo0_control_support_matrix_mutation_kills.py` | exact |
| `tests/test_demo0_report.py` | test | transform | `tests/test_demo0_external_target_criteria.py` | role-match |
| `tests/test_demo0_terminal_gate_no_ruling.py` | test | event-driven (structure+content sweep) | `demo0_external_target_criteria.py`'s `_walk_json_strings`/`name_confinement_violations` + `schemas/*.schema.json` `additionalProperties: false` pattern | role-match (pattern composite, not a single test file precedent) |
| `tests/test_demo0_node_id_survival.py` | test | batch (git-archive + collect-only) | none existing — first TEST-03 node-ID-survival check in the repo; nearest shape is `demo0_execution_path_reconciliation.py`'s tracked-closure byte-identity check (same "compare against `v2.1`" idea, different mechanism) | partial — see "No Analog Found" |
| Git-fact checks for `LIVE_ASSESSMENTS_EXECUTED`/`PUSHES`/`MERGES` (new function(s) in the summary builder, routed through `demo0_git_reader`) | utility | request-response (read-only git command) | `demo0_git_reader.py`'s existing resolver functions (`resolve_branch`, `resolve_latest_tag`, `resolve_dirty_paths`) + its `ALLOWED_GIT_VERBS` gate | role-match — same module, needs allowlist widening, see Shared Patterns |
| Gate-run plan with blocking checkpoint before the one full-suite run | plan structure, not source | request-response (governance) | `.planning/phases/17-execution-path-external-target-reconciliation/17-06-PLAN.md` / `17-06-SUMMARY.md` | exact — closest prior single-full-suite-run gate plan |
| `_SWEPT_MODULE_STEMS` update in `tests/test_portfolio_enforced_claim_gate.py` | test (modified, not new) | batch (enumeration gate) | same file, prior commit `c548e0769c` (18-03, widened 17→18) | exact — the pattern to repeat for 18→19/20 |
| Narrative source file (D19-02) | config/data | file-I/O | no existing narrative/generated-merge precedent in this repo; closest conceptual analog is the schema+negative-control "declared constant, tested against" shape used throughout `demo0_*` | no analog — new pattern, see "No Analog Found" |

## Pattern Assignments

### `src/hayes_verify/demo0_summary.py` (service/utility, batch)

**Analog:** `src/hayes_verify/demo0_control_support_matrix.py` (tracked: confirmed via `git ls-files`)

**Imports pattern** (lines 24-38):
```python
from __future__ import annotations

import argparse
import ast
import glob as glob_module
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Final

import yaml
from jsonschema import Draft202012Validator

from hayes_verify.demo0_git_reader import (
    path_git_state,
    read_blob_bytes_at,
    resolve_head_commit,
)
from hayes_verify.demo0_population_gate import EXPECTED_CONTROL_COUNT, EXPECTED_CONTROL_IDS
```
Phase 19's builder should import `resolve_head_commit`, `resolve_branch`, `resolve_latest_tag`,
`resolve_dirty_paths`, `resolve_repository_identity` from `demo0_git_reader`, and
`RECORDED_EMS_PIN` (do not hand-type the pin hex a second time — RESEARCH.md Pitfall 2).

**Refusal-class pattern** (lines 344-352):
```python
class ControlSupportMatrixInvalidError(ValueError):
    """Raised by `write_control_support_matrix` when `matrix` fails schema validation or one of
    `_semantic_contradictions`' checks. A matrix that fails either check is never written."""


class ControlSupportMatrixRefusedError(ValueError):
    """Raised by `load_authority_population` when the authority record's population is not
    `READY_FOR_SPECIFICATION` with exactly the validated 80-control population, or its EMS commit
    is not a resolvable 40-hex object name. No matrix is built from an unresolved population."""
```
Copy this exact two-class shape: `Demo0SummaryInvalidError(ValueError)` for write-time
schema/semantic failures, `Demo0SummaryRefusedError(ValueError)` for load-time input failures (one
per upstream artifact class, per D19-07).

**Core load-refuse pattern** (lines 362-417):
```python
def load_authority_population(authority_record_path: Path) -> dict:
    try:
        text = Path(authority_record_path).read_text(encoding="utf-8")
    except OSError as exc:
        raise ControlSupportMatrixRefusedError(
            f"authority_record_path is unreadable: {exc}"
        ) from exc
    try:
        record = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ControlSupportMatrixRefusedError(
            f"authority_record_path is not valid JSON: {exc}"
        ) from exc
    if not isinstance(record, dict):
        raise ControlSupportMatrixRefusedError(
            "authority_record_path did not parse to a JSON object"
        )
    population = record.get("population_gate_result")
    if not isinstance(population, dict):
        raise ControlSupportMatrixRefusedError(
            "population_gate_result is missing or is not an object"
        )
    status = population.get("DEMO_0_STATUS")
    if status != "READY_FOR_SPECIFICATION":
        raise ControlSupportMatrixRefusedError(
            f"population_gate_result.DEMO_0_STATUS is not READY_FOR_SPECIFICATION "
            f"(observed {status!r})"
        )
    # ... further named-field checks, one ControlSupportMatrixRefusedError per defect class
    return {"control_ids": tuple(validated), "ems_commit": ems_commit}
```
Phase 19's `load_*` should be one function per of the 7 upstream `generated/demo/*.json` inputs
(or one function that loads all 7, refusing on the first unusable one — D19-07), each branch
raising a specifically-worded `Demo0SummaryRefusedError`, never a bare `except Exception: pass`
(RESEARCH.md "Anti-Patterns to Avoid").

**Precedence-constant pattern (D19-09's mirror)** — `src/hayes_verify/demo0_population_gate.py:139-152`:
```python
# Assembled from the nine constants above, in the plan's declared precedence order. This tuple's
# ORDER IS THE PRECEDENCE ORDER: evaluate_population iterates it top to bottom and reports the
# first arm that fires. Do not reorder without re-reading the module docstring's own table.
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
```
D19-09's `BLOCKING_REASON` constant should follow this literal shape: a single
`Final[tuple[str, ...]]` module constant, most-severe-first, walked top to bottom, with a
docstring warning against silent reordering.

---

### `src/hayes_verify/demo0_report.py` (or combined module) (utility, transform)

**Analog:** `src/hayes_verify/demo0_external_target_criteria.py` (tracked; 600 lines, closest-sized)

**Module docstring / no-contact pattern** (lines 1-27):
```python
"""Write the section 11 external-target eligibility criteria down as criteria, and record that no
target is authorized (Phase 17, D17-13, D17-14, D17-15, D17-16, D17-17).
...
No-contact proof (D17-16): this module's import closure carries none of the network-capable
modules the test suite's own network-module set names, and reaches `subprocess` only through the
already-allowlisted `hayes_verify.demo0_git_reader` -- proven by
`tests/test_demo0_external_target_criteria.py::
test_no_network_import_in_the_external_target_criteria_module` ...

Reproduction command (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m hayes_verify.demo0_external_target_criteria
"""
```
Copy this exact structure for the report/summary module docstring: state what it does NOT do, name
the enforcing test by dotted path, and state the exact reproduction command with the
`./.venv/Scripts/python.exe -m` invocation (never bare `python`).

**Refused/Invalid classes** (lines 201-214):
```python
class ExternalTargetCriteriaInvalidError(ValueError): ...
class ExternalTargetCriteriaRefusedError(ValueError): ...
```

**Recursive string-walker pattern** (function signatures, lines 440-489):
```python
def _walk_json_strings(node: object, path: str):
    ...  # generator, yields (json_path, value) for every string leaf

def name_confinement_violations(record: dict) -> list[str]:
    ...

def _semantic_contradictions(record: dict) -> list[str]:
    ...
```
This is the direct precedent for **both**:
1. D19-12's ruling-vocabulary sweep — walk every string in the gate record, flag any hit against
   `{"approved", "rejected", "accepted", "ruled", "signed-off", ...}`.
2. D19-25's ordering walker — walk every array in every Phase 19 output, assert sorted-by-declared-key.

Copy the walk shape (dict/list recursion, JSON-path-string accumulation), not the specific
`name_confinement_violations` predicate — write a fresh predicate for each new check.

**`main(argv)` CLI shape** — function at line 569 (`def main(argv: list[str] | None = None) -> int:`)
is the CLI entry-point pattern every `demo0_*` module follows; Phase 19's module(s) should mirror it
so any Phase 15/16/17/19 module is invoked identically.

---

### `demo0_git_reader.py` git-fact checks for `LIVE_ASSESSMENTS_EXECUTED` / `PUSHES` / `MERGES`

**Analog:** `src/hayes_verify/demo0_git_reader.py` (tracked)

**The allowlist that governs every new check** (lines 111-113):
```python
ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset(
    {"status", "describe", "rev-parse", "cat-file", "ls-files", "check-ignore"}
)
```
This is a **fixed six-verb allowlist**. It does **not** currently admit `log` or `reflog` — the two
verbs RESEARCH.md's Open Question 2 proposes for `PUSHES`/`MERGES` (`git log --merges`,
`git reflog show`). **Any new rung-2 check for these three counters that uses `log`/`reflog` must
widen `ALLOWED_GIT_VERBS`, and that widening is itself a decision needing its own named test** (the
same discipline `demo0_git_reader.py`'s own docstring applies to every verb add/drop, lines 15-40)
— do not silently add a verb to the frozenset without a comment block naming why, mirroring the
existing "ADDED / DROPPED verbs" docstring convention. If the planner instead records
`UNRESOLVED` for these three counters (per D19-10's own fallback), no allowlist change is needed at
all — this is the two-way fork RESEARCH.md's Assumption A2 flags.

**Verb-gate enforcement location** (line ~304):
```python
if verb not in ALLOWED_GIT_VERBS:
    raise UnsupportedGitVerbError(
        f"git verb {verb!r} is not on the read-only allowlist {sorted(ALLOWED_GIT_VERBS)!r}"
    )
```

**The pinned EMS commit constant** (line 197):
```python
RECORDED_EMS_PIN: Final[str] = "62a8955dc28d9458cd1167fad314926e057c31fc"
```
Import this constant for AUTH-01's re-measurement; never hand-type the hex string a second time.

---

### `tests/test_demo0_summary_schema.py` (test, request-response schema negative controls)

**Analog:** `tests/test_demo0_runtime_gap_matrix_schema.py` (tracked)

**Module docstring / shape** (lines 1-19):
```python
"""Negative controls proving `demo0_runtime_gap_matrix.schema.json`'s structural constraints
actually fire -- CLAUDE.md's own rule that a structural constraint ("additionalProperties: false
... enum ... required ... minItems/maxItems") is only a mitigation "with the negative control that
proves rejection fires" ...

Mirrors `tests/test_demo0_component_reuse_matrix_schema.py`'s per-constraint-negative-control shape
and naming convention exactly ... The schema is loaded once at module level via the module's own
`SCHEMA_PATH` constant (never a hard-coded path string), and `Draft202012Validator.check_schema`
runs at import time so a malformed schema fails at collection rather than inside a test. The
committed artifact ... is the base record every negative control mutates by exactly one targeted
change via `copy.deepcopy` -- never a hand-typed fixture ...
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

from hayes_verify import demo0_runtime_gap_matrix as g
```
Reuse this exact shape for `demo0_summary.schema.json`'s negative controls, and specifically for
D19-12's `additionalProperties: false` guard: "add a `ruling` key, assert `ValidationError`."

---

### `tests/test_demo0_summary_mutation_kills.py` (test, event-driven mutation kill)

**Analog:** `tests/test_demo0_control_support_matrix_mutation_kills.py` (tracked)

Confirmed shape (RESEARCH.md, read this session): a frozen `Mutant` dataclass, an `apply_mutant`
context manager that swaps one module attribute via `setattr` for the duration of one killer call,
a parsed-and-pinned Markdown ledger naming each mutant (`M<phase>-<NN>`), and killers obtained by
calling the target function *at call time* (e.g. `m.load_matrix_sources(...)`), never bound at
import time. Each file's own stated convention: "never imported... the two module surfaces share no
code" — reproduce the shape fresh for Phase 19, do not import the Phase 16 file.

---

### `tests/test_portfolio_enforced_claim_gate.py` (existing file, must be edited, not created)

**Analog:** the same file's own prior commit `c548e0769c` ("18-03: pre-register REUSE-02's three
runtime-gap criteria" — the commit that widened this exact gate from 17 to 18 stems).

**Current state** (lines 102-103, 208-209):
```python
_SWEPT_MODULE_STEM_GLOBS: Final[tuple[str, str, str]] = (
    "portfolio_*.py", "stream_*.py", "demo0_*.py",
)
...
assert len(discovered_files) == 18, (
    f"expected exactly 18 swept module files, found {len(discovered_files)}: "
```
Any task adding a new `src/hayes_verify/demo0_*.py` module **must**, in the same commit, add its
stem to `_SWEPT_MODULE_STEMS` and bump the `== 18` literal (to `19` for one new module, `20` for
two) — see RESEARCH.md Pitfall 3. This is a modified-file, not a new-file, pattern assignment.

---

### `tests/test_lint_line_length_regression.py` (existing file, referenced not edited)

**Analog:** itself — the E501 carve-out precedent this file already enforces.

**Docstring excerpt** (lines 1-11):
```python
"""D12-14/15/16 line-length regression gate for LINT-03 (W6's gate half).
...
This gate exists to close LINT-03 ... D12-14 puts every tracked `.py` file under `src/` and
`tests/` inside one gate rather than only W6's own six `d8_*` names ... D12-15 makes the check a
pure-Python line-length sweep -- no ruff subprocess ... with a mandatory synthetic non-vacuity
control. Plan `12-17` corrected that sweep's own line-splitting ... D12-16 derives that sweep's
surface from `git ls-files` rather than a filesystem walk, so an untracked Wave 2D `.py` path can
never enter it ...
"""
```
Any new `src/hayes_verify/demo0_*.py` or `tests/test_demo0_*.py` file is **automatically** in this
gate's surface (derived from `git ls-files`, not a hand-maintained list). A ruff-clean new file can
still fail this test if it introduces a long line outside the pinned exemption set — run this test
explicitly after `ruff check` on any new/edited file (RESEARCH.md hazard, memory note
"ruff-clean-is-not-the-lint-contract").

---

### Gate-run plan with blocking checkpoint before the single full-suite run

**Analog:** `.planning/phases/17-execution-path-external-target-reconciliation/17-06-PLAN.md` /
`17-06-SUMMARY.md` (tracked; both exist — confirmed via `Glob`).

This is the closest prior plan that performs exactly one full-suite gate run with a preceding
precondition check. RESEARCH.md's own "Validation Architecture" section states the exact command
Phase 19 should mirror:
```
./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock --basetemp=.pytest-temp-19-full
```
D19-38 ("exactly one full-suite run, at the phase gate, plus per-file discipline") is this plan's
own pattern, applied. The blocking `checkpoint:human-verify` over removing the stray untracked
`.pytest-temp-18/` (Open Question 3) has no exact prior-plan analog for *this specific* precondition
removal — the closest structural precedent is D19-37 itself (Phase 17's own "confirm no stray
`.pytest-temp-*` and zero concurrent python processes, both recorded with their check commands"),
which is prose in `19-CONTEXT.md`/`19-RESEARCH.md`, not an existing test file. The planner's new
task must create the checkpoint text and the recorded check commands fresh; do not cite an
existing gate as already covering this — none does (see "No Analog Found" below for the
enforcing-check angle).

---

## Shared Patterns

### Load-refuse-derive-write (all new `demo0_*` builders)

**Source:** `src/hayes_verify/demo0_control_support_matrix.py` (`load_authority_population`,
`ControlSupportMatrixRefusedError`), confirmed by RESEARCH.md as the pattern every prior `demo0_*`
builder follows: `load_*` (raises `...RefusedError` on any unusable input, named reason) → pure
derivation functions (no I/O) → `build_*` (assembles the record) → `write_*` (atomic tmp-file +
`os.replace`, refuses to overwrite an existing output).

**Apply to:** `demo0_summary.py`, `demo0_report.py` (or whichever module split the planner picks).

### The `...RefusedError` / `...InvalidError` two-class split

**Source:** every `demo0_*` module (`ControlSupportMatrixInvalidError` / `...RefusedError`,
`ExternalTargetCriteriaInvalidError` / `...RefusedError`).
**Apply to:** every new Phase 19 module — one pair of exception classes, `Refused` for load-time
input failure, `Invalid` for write-time schema/semantic failure.

### Read-only git access — `demo0_git_reader` only

**Source:** `src/hayes_verify/demo0_git_reader.py`, `ALLOWED_GIT_VERBS` (six-verb frozenset),
`_run_git`'s verb-gate check before subprocess construction.
**Apply to:** AUTH-01's re-measurement (both repos), and any new `LIVE_ASSESSMENTS_EXECUTED` /
`PUSHES` / `MERGES` check. **Never** a hand-rolled `subprocess.run(["git", ...])` call site anywhere
in Phase 19 code.

### Recursive JSON-string/array walker

**Source:** `src/hayes_verify/demo0_external_target_criteria.py::_walk_json_strings`.
**Apply to:** D19-12's ruling-vocabulary content sweep and D19-25's ordering walker. Copy the
recursion shape; write fresh predicates.

### Schema + negative control per structural constraint

**Source:** `schemas/demo0_runtime_gap_matrix.schema.json` +
`tests/test_demo0_runtime_gap_matrix_schema.py` — Draft 2020-12, `additionalProperties: false` at
root, `check_schema` at import time, `copy.deepcopy`-and-mutate-the-committed-artifact per test.
**Apply to:** `schemas/demo0_summary.schema.json` and any report-metadata schema, and specifically
D19-12's "no field a ruling could occupy" guard.

### Enumeration gate widening (the `== N` literal)

**Source:** `tests/test_portfolio_enforced_claim_gate.py`, prior commit `c548e0769c` (18-03,
17→18 widening), current state `_SWEPT_MODULE_STEMS` (18 entries) / `== 18`.
**Apply to:** any task adding a new `src/hayes_verify/demo0_*.py` file — must widen this same file,
same commit.

### `main(argv)` CLI entry point

**Source:** every `demo0_*` module (e.g. `demo0_external_target_criteria.py:569`).
**Apply to:** every new Phase 19 module, invoked as
`./.venv/Scripts/python.exe -m hayes_verify.demo0_<name>` — never bare `python` (T-1-28).

### Precedence-constant pattern for `BLOCKING_REASON`

**Source:** `src/hayes_verify/demo0_population_gate.py:139-152`, `POPULATION_BLOCKING_REASONS`.
**Apply to:** D19-09's single pinned, ordered `Final[tuple[str, ...]]` constant.

## No Analog Found

Files/mechanisms with no close existing-code match in the repository (planner should design fresh,
guided by RESEARCH.md's "Code Examples" section, since no prior `demo0_*` module has done these
before):

| File / Mechanism | Role | Data Flow | Reason |
|---|---|---|---|
| `tests/test_demo0_node_id_survival.py` (TEST-03 node-ID survival via `git archive v2.1`) | test | batch | No existing test in this repository performs a `git archive`-then-`--collect-only` comparison against a historical tag; this is the first TEST-03-shaped check. RESEARCH.md flags it as needing a one-task Wave 0 spike before being relied on. |
| Narrative source file + generated/authored merge mechanism (D19-01/D19-02) | config/data | file-I/O | No existing `demo0_*` module merges a generated skeleton with a separately-versioned authored narrative source at build time; every prior report-shaped artifact (e.g. `demo_0_external_target_criteria.json`) is pure JSON, not a merged Markdown document. Design fresh per D19-02's shape (narrative keyed by section ID, merged at build, committed report is a pure build output with a round-trip test). |
| Claim-resolution test (`test_every_report_claim_resolves_to_its_printed_value`) | test | request-response | No existing test parses inline citation tokens out of a Markdown report and re-resolves them against JSON pointers; RESEARCH.md's "Code Examples" section sketches the shape (`resolve_citation`) but no prior code exists to copy. |
| Rung-2 git-fact checks for `LIVE_ASSESSMENTS_EXECUTED` / `PUSHES` / `MERGES` if built | utility | request-response | No existing check in the repository asserts "zero pushes"/"zero merges"/"zero assessments executed" as a repository fact; would require widening `ALLOWED_GIT_VERBS` past its current six verbs (see Shared Patterns above) — a genuinely new mechanism, not a copy of an existing one. |
| `docs/demo/` directory itself | — | file-I/O | Does not exist in the tree today (confirmed by RESEARCH.md); D19-14 requires creating it fresh. No analog directory exists to pattern from beyond the `generated/demo/` sibling's flat-JSON-files convention. |

## Metadata

**Analog search scope:** `src/hayes_verify/demo0_*.py` (10 files), `schemas/demo0_*.schema.json`,
`tests/test_demo0_*.py` (23 files), `tests/test_portfolio_enforced_claim_gate.py`,
`tests/test_lint_line_length_regression.py`, `.planning/phases/17-*/17-06-*`,
`.planning/phases/18-*` close artifacts.
**Files scanned:** ~15 read/grepped directly this session, all confirmed git-tracked via
`git ls-files`.
**Pattern extraction date:** 2026-09-13
