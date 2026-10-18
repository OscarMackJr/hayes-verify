# Phase 41: Run Request Contract & Pure Lifecycle Core - Pattern Map

**Mapped:** 2026-10-17
**Files analyzed:** 13 (10 new, 3 edited)
**Analogs found:** 13 / 13 (two partial: authorization schema, lifecycle table)

All excerpts below were read from source on 2026-10-17. Line numbers are as read. Where 41-RESEARCH.md already
verified a citation, this file extracts the excerpt and does not redo the audit.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/run_service_request.py` | service (pure check chain + digest) | request-response / transform | `src/hayes_verify/demo3_fixture_run.py:64-73, 501-506` | role-match (chain exact, no I/O) |
| `src/hayes_verify/run_service_lifecycle.py` | utility (pure table + fold) | transform | `src/hayes_verify/portfolio_coverage_matrix.py` (purity shape only) | partial: no state-table analog exists |
| `schemas/run_service_request.schema.json` | config (closed schema) | request-response | `docs/demo3/RUN_AUTHORIZATION_REQUEST.schema.json` + `tests/demo3_schema_checks.py:107-139` | role-match |
| `schemas/run_service_authorization.schema.json` | config (closed schema) | request-response | `schemas/aa4_one_run_authorization.json` (a record, not a schema) + same demo3 schema | partial |
| `tests/test_run_service_pins.py` | test (blob-map pin) | file-I/O (git read) | `tests/test_demo3_debt_pins.py:223-231` | role-match |
| `tests/test_run_service_lifecycle.py` | test (totality + fold) | transform | `tests/test_demo3_chain_load_bearing.py:27-96` (leg helper shape) | partial |
| `tests/test_run_service_gates.py` | test (network + purity gate) | request-response | `tests/test_demo2_layer_confinement.py:65-135` | exact |
| `tests/test_run_service_request.py` | test (chain legs, schema agreement) | request-response | `tests/test_demo3_chain_load_bearing.py` | exact (pattern) |
| `tests/test_run_service_request_gates.py` | test (exact closure pin) | transform | `tests/test_portfolio_purity.py:39-72` + `test_demo2_layer_confinement.py:90-99` | exact |
| `tests/test_run_service_authorization.py` | test (SVC-04 legs) | request-response | `tests/test_demo3_chain_load_bearing.py` | exact (pattern) |
| `tests/test_demo1a_profile_boundaries.py` (edit) | test (tripwire) | transform | itself, Phase 37 paragraph `:1095-1098` | exact |
| `tests/suite_shards.json` (edit) | config | batch | existing shard-6 `files` rows (`:237+`) | exact |
| `tests/suite_estimates.json` (edit) | config | batch | existing `entries` rows (`:5-9`) | exact |

## Pattern Assignments

### `src/hayes_verify/run_service_request.py` (service, request-response)

**Analog:** `src/hayes_verify/demo3_fixture_run.py`

**Code constants and chain** (lines 56-73): codes are `Final[str]` equal to their name; the chain is `(CODE, predicate_name)`; the code tuple is derived.
```python
FIXTURE_MANIFEST_UNUSABLE: Final[str] = "FIXTURE_MANIFEST_UNUSABLE"
...
_ASSEMBLY_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (FIXTURE_MANIFEST_UNUSABLE, "_manifest_usable"),
    (BOUND_INPUT_UNREADABLE, "_bound_inputs_readable"),
    ...
)
ASSEMBLY_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _name in _ASSEMBLY_CHECKS)
```
Use `SVC_`-prefixed names (discretion; never `ORCH_`). One chain per stage (request, profile/control set, authorization), stage order fixed (D41-06).

**Call-time lookup driver** (lines 501-506). The analog raises per code; the new module must be first-match returning `str | None` (RESEARCH Pattern 1). Keep the `globals()` lookup, which is what lets a test rebind one predicate:
```python
def _refuse_unless(code: str, *arguments: object, detail: str) -> None:
    namespace = globals()
    for chain_code, predicate_name in _ASSEMBLY_CHECKS:
        if chain_code == code and not namespace[predicate_name](*arguments):
            raise FixtureRunRefusedError(code, detail)
```
Adapted (RESEARCH Pattern 1): `for code, predicate_name in checks: if not namespace[predicate_name](*arguments): return code`. `globals` is not in `FORBIDDEN_CALLS`, so the purity gate stays green.

**Imports** (module header, allowlist `{__future__, typing, json, hashlib, re, datetime}` only). The analog's header (`demo3_fixture_run.py:20-30`) imports `hashlib, json, Path, Final, jsonschema, first-party`. Copy only the stdlib subset; no `Path`, no `jsonschema`, no first-party import. Docstring style: state what it writes ("Writes nothing") as the analog's does.

**Canonical form / identity** (re-implement, do not import `serialize_record`; source `aa4_run_record_sink.py:101`):
```python
def canonical_text(document: dict) -> str:
    return json.dumps(document, indent=2, sort_keys=True) + "\n"
def request_digest(identity_tuple: dict) -> str:
    return hashlib.sha256(canonical_text(identity_tuple).encode("utf-8")).hexdigest()
```
**Traps the planner must carry** (all from RESEARCH, measured): `re.compile` is flagged as a dynamic call, so use `re.fullmatch(str_pattern, v)`; use `[0-9]` never `\d`; check `type(v) is str` / `type(v) is list`, never truthiness; accept only the `Z` instant form with `start <= now < end` (end exclusive, divergence from aa4 `evaluate_run_authorization`, state it in the docstring); spell none of: `CONTROL_OUTCOMES` tokens as string constants, Phase 15 discovery tokens (even in comments), tests-side `demo3_*` stems, `TEST_ONLY_SEAM`; do not name a constant `APPROVED_PROFILE_PATH`.

**Error handling:** none raised; refusals are return values. SC2 "no file created" is proven structurally by the closure pin plus behaviourally with `monkeypatch.chdir(tmp_path)` and a tmp-dir listing (parameter fixture only, never `with ... as monkeypatch:`).

---

### `src/hayes_verify/run_service_lifecycle.py` (utility, transform)

**Analog:** `src/hayes_verify/portfolio_coverage_matrix.py` for module shape only (closure `{__future__, typing}`, gated by `assert_pure`, `tests/test_portfolio_purity.py:53-69`). No existing state-table module exists; use RESEARCH Pitfall 3.

Concrete requirements to copy into the plan:
- Imports: `from __future__ import annotations` and `from typing import Final` only.
- States as `Final[str]` constants equal to name: RECEIVED, VALIDATED, AUTHORIZED, CONSUMED, ACQUIRING, EVALUATING, SEALED, BLOCKED, FAILED (never PASS/FAIL/etc.; the existing sweep only checks equality with `CONTROL_OUTCOMES` tokens, so `FAILED` is fine).
- Legal set is a **hand-written explicit frozenset of 12 `(from, to)` pairs** (6 forward steps, 3 BLOCKED, 3 FAILED), not built by a loop (Pitfall 3).
- Fold `derive_state(entered: tuple[str, ...])` starts at RECEIVED, applies the table step by step, any illegal step refuses the whole derivation. No status field.
- Do not use `open`, `print`, `eval`, `compile`, `exec`, `input`, `__import__` anywhere (they match `FORBIDDEN_CALLS` by bare or attribute name).

---

### `schemas/run_service_request.schema.json` and `schemas/run_service_authorization.schema.json` (config, request-response)

**Analog for closedness:** `tests/demo3_schema_checks.py:107-139`. These are the checks both schemas must pass.
```python
def open_object_problems(schema: dict) -> list[str]:
    ...
        if node.get("additionalProperties") is not False: ...
        if sorted(node.get("required", [])) != sorted(node.get("properties", {})): ...

def unconstrained_string_pointers(schema: object, pointer: str = "") -> list[str]:
    """Pointers of every string node with no `const`, `enum` or `pattern`."""
```
So every object (including the EMS pin object and the authorization `scope` object) has `additionalProperties: false` and `required == properties`; every string has `const`, `enum` or `pattern`.

**Schema style analog:** `docs/demo3/RUN_AUTHORIZATION_REQUEST.schema.json:1-3`:
```json
{
  "$id": "https://hayes-verify.example/demo3/run_authorization_request.schema.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
```
Note the existing `$id` host is `hayes-verify.example`; D41-14 rules `https://hayes-verify.local/schemas/<name>.schema.json`. Follow D41-14, and put `$id` containing neither "result" nor "evidence". Keys are sorted alphabetically in the analog and `const` fields carry `"type"` beside them.

**Authorization shape analog:** `schemas/aa4_one_run_authorization.json` is a record (not a schema). Fields to carry over: `authorization_id`, `window_start_utc`, `window_end_utc` (`"2026-08-27T16:29:37Z"`, the `Z` form). Do NOT copy `"record_kind": "AUTHORIZATION_OF_RECORD"` (trips discovery item 14, `demo0_component_discovery.py:378-392`); use a different const such as `RUN_SERVICE_AUTHORIZATION`. Do not copy `status`, `granted_to`, `granted_by`, `consumed`, `note`. Add the closed `scope` object {target repository, commit SHA, profile digest}. Fixture ids must not start with `FIXTURE-NOT-A-GRANT-` and no path may contain `one_run` (RESEARCH Pitfall 9).

**Pattern traps (RESEARCH Pitfall 2):** pair every fixed-width `pattern` with equal `minLength`/`maxLength` (jsonschema uses `re.search`, so `$` accepts a trailing newline); `[0-9a-f]`, never `\d`; `control_ids` array has no `minItems`/`maxItems`/`uniqueItems` (so SC2's control-set code is reachable). No top-level `result_states`/`evaluation_states` keys.

---

### `tests/test_run_service_pins.py` (test, file-I/O)

**Analog:** `tests/test_demo3_debt_pins.py`

**Imports pattern** (lines 23-33): the reader is used only through `hayes_verify.demo1a_git_reader`, no `subprocess` in the test file.
```python
from __future__ import annotations
import hashlib
import json
from pathlib import Path
from typing import Final

import demo3_run_request_ruling_builder as rb
import pytest

from hayes_verify import demo1a_git_reader as reader

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
BASE_COMMIT: Final[str] = "87b5711700d9c5446c81c4686210d3860d4d17b8"
```
Here the constant is `K = "ba327723bc234c68ba6e935f6d896cd445424098"`.

**Core pattern with CRLF rule** (lines 223-231):
```python
def test_the_uat_record_is_tracked_and_unchanged() -> None:
    head = _head()
    blobs = reader.walk_blobs(head, repository_root=REPO_ROOT)
    assert blobs[UAT_PATH][1] == UAT_BLOB, "..."
    committed = rb.blob_bytes_at(head, UAT_PATH, repository_root=REPO_ROOT)
    on_disk = (REPO_ROOT / UAT_PATH).read_bytes()
    if b"\r" not in committed:
        on_disk = on_disk.replace(b"\r\n", b"\n")
    assert on_disk == committed
```
`walk_blobs(commit, *, repository_root) -> dict[str, tuple[str, str]]` (`demo1a_git_reader.py:421`; value is `(mode, blob_id)`, blob at index 1). `read_blob_bytes(blob, *, repository_root)` at `:534`. `rb.blob_bytes_at` is at `tests/demo3_run_request_ruling_builder.py:246-251`.

Per RESEARCH Pattern 5, compute git blob id from the CRLF-normalised bytes with `sha1(b"blob %d\0" % len(data) + data)` (five `aa4_*` files are `i/lf w/crlf`; do not shell out to `git hash-object`). Pin set = five globs + `schemas/aa4_sealed_run_record.schema.json` + `src/hayes_verify/fixture_package_launcher.py` by explicit name (P41-02; 45 files). The pure `pin_problems(pinned, committed, working)` helper takes dicts, so the planted-drift leg runs in memory (no on-disk edit). Three legs: blob equality, completeness (glob set == set at K), planted drift. No literal hash list. Reproduction line in module docstring in the style of `test_demo3_debt_pins.py:18-20` (`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock ...`).

---

### `tests/test_run_service_request.py`, `tests/test_run_service_authorization.py`, `tests/test_run_service_lifecycle.py` (test, one load-bearing leg per code)

**Analog:** `tests/test_demo3_chain_load_bearing.py`

**Leg-problem helper** (lines 27-47) reports `unlegged`, `undeclared`, `duplicated`, `misnamed`, `wrong_chain`; drivers are named `_drive_<code lower>` (line 40).

**Per-leg test** (lines 54-80), the in-memory disarm template:
```python
def test_the_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch, chain, code, predicate_name, driver, follow_on) -> None:
    before = driver()
    ...
    monkeypatch.setattr(evaluators, predicate_name, dm.neutralised)
    after = driver()
    follow_on(after)
    monkeypatch.undo()
    restored = driver()
    assert (...) == (...)
```
**Exactly-one test with negative controls** (lines 83-96):
```python
problems = _leg_problems(legs)
assert _clean_of_problems(problems), problems
duplicated = _leg_problems(legs + (legs[0],))
assert duplicated["duplicated"] == [(legs[0][1], legs[0][2])], duplicated
missing = _leg_problems(legs[1:])
assert missing["unlegged"] == [(legs[0][1], legs[0][2])], missing
```
Also copy `test_each_declared_condition_code_is_individually_reachable` (lines 102-117) and `test_a_disarm_is_a_rebinding_never_an_import_failure` (line 120). The disarm uses the `monkeypatch` fixture **parameter** (never `with ... as monkeypatch:`, Phase 37 shard-2 sweep). Other load-bearing-leg templates: `tests/test_demo3_fixture_run_entry.py:620-680`, `tests/test_demo2_chain_load_bearing.py:374`. Note the analog's disarm stub comes from a helper module (`dm.neutralised`); here a one-line lambda returning True suffices.

Additions specific to this phase (RESEARCH Pitfalls 4, 5, 6): per-field degenerate-value matrix with `assert set(params) == set(schema["properties"])` (request, EMS pin object, authorization, scope); stage-order test with a counting stub; `Draft202012Validator` agreement test with a named `HAND_STRICTER_THAN_SCHEMA` set (trailing `\n`, Unicode digits, calendar-invalid date, tuple-vs-list, bool); lifecycle totality enumerates `itertools.product(STATES, STATES)` independently of the table (81 pairs, 12 legal).

---

### `tests/test_run_service_gates.py` (test, network gate)

**Analog:** `tests/test_demo2_layer_confinement.py` (exact)

**Imports** (lines 15-26 for the style; the new file imports the helpers rather than redefining):
```python
from test_demo2_layer_confinement import FORBIDDEN_TOPS, network_reach_problems
```
Sweep function and test (lines 79-100, adapted):
```python
def layer_modules() -> list[tuple[Path, str]]:
    paths = sorted(SRC.glob("demo2_*.py")) + sorted(SRC.glob("demo3_*.py"))
    return [(path, f"hayes_verify.{path.stem}") for path in paths]

def test_every_demo2_and_demo3_module_closure_is_network_free() -> None:
    swept = layer_modules()
    stems = {path.stem for path, _ in swept}
    assert set(PRE_REGISTERED_TOPS) <= stems, sorted(stems)
    assert network_reach_problems(swept) == []
```
New version globs `run_service_*.py` and pre-registers membership (`>= {"run_service_lifecycle"}`, add `run_service_request` in its plan, per RESEARCH Pattern 4).

**Planted-violation helper and controls** (lines 84-134), to copy for `run_service_*`:
```python
def _plant(tmp_path, text, name="planted_module"):
    path = tmp_path / f"{name}.py"
    path.write_bytes(text.encode("utf-8"))
    return [(path, f"planted.{name}")]

problems = network_reach_problems(_plant(tmp_path, "im" + "port " + name + "\n"))   # per name in sorted(D35_15_FORBIDDEN)
text = "from hayes_verify " + "im" + "port demo1a_git_reader\n"                      # transitive reach to subprocess
text = "x = __im" + "port__(" + '"sock' + 'et")\n'                                  # dynamic site
```
Planted import text is always assembled from fragments so the test file never spells a contiguous forbidden token. Also copy `test_the_sweep_uses_the_launcher_analyser` (line 137). Importing names (not `test_*` functions) from `test_demo2_layer_confinement` avoids double collection. The lifecycle purity leg lives here too (see next file's analog).

---

### `tests/test_run_service_request_gates.py` (test, exact closure pin)

**Analog:** `tests/test_portfolio_purity.py:39-72` (helpers imported, not copied) plus `tests/test_demo2_layer_confinement.py:39-43, 90-99` (exact tops).

**Imports** (portfolio_purity.py:22): `from test_aa4_launcher_purity import ALLOWED_IMPORTS, assert_pure, import_closure`.

**Not-copied guard** (lines 39-50), fragment-assembled:
```python
source = Path(__file__).read_text(encoding="utf-8")
def_keyword = "def" + " "
for helper_name in ("assert_pure", "import_closure"):
    assert def_keyword + helper_name not in source
assert assert_pure.__module__ == "test_aa4_launcher_purity"
```
**Exact-set half** (lines 59-69):
```python
tops, dynamic = import_closure(MATRIX_MODULE, "hayes_verify.portfolio_coverage_matrix")
assert tops == frozenset({"__future__", "typing"}), sorted(tops)
assert dynamic == [], dynamic
```
Use `assert_pure` + exact `{__future__, typing}` for the lifecycle module. For the request module use `import_closure` plus `tops == {"__future__","typing","json","hashlib","re","datetime"}` only: `assert_pure` would fail with `disallowed imports` because `ALLOWED_IMPORTS` is fixed (RESEARCH Pitfall 1). Precedent for a wider exact set: `PRE_REGISTERED_TOPS` carrying `{"__future__", "hashlib", "typing"}` for `demo2_supplied_artifact_seam` (`test_demo2_layer_confinement.py:39-43`).

**Negative control** (lines 72-80): `with pytest.raises(AssertionError, match="disallowed imports"): assert_pure(READER, "hayes_verify.stream_portfolio_reader")`. Also plant a module under `tmp_path` importing a non-allowlisted name and one calling `open(...)`, each reported by the exact-set check.

---

### `tests/test_demo1a_profile_boundaries.py` (edit: tripwire; the one ruled pinned edit, D41-13 + P41-01)

**Analog:** the test itself, `test_the_module_scope_figures_are_the_measured_set` at `:1056`.

**Docstring paragraph to append** after the Phase 37 paragraph (`:1095-1098`), same shape (phase, ruling id, quoted selection, which modules, count change):
```
    Phase 37 (R37-P1, developer selection 2026-10-09, 'Pre-register 2, 50 -> 52 (Recommended)'):
    the fixture entry demo3_fixture_run.py and the launcher fixture_package_launcher.py are
    pre-registered, and each lands in the same commit as its bump. The count goes from 50 to 51
    with the entry and from 51 to 52 with the launcher."""
```
The closing `"""` moves to the new last paragraph. Cite D41-13 and P41-01 (two steps: 41-02 takes 52 to 53 with `run_service_lifecycle.py`; 41-03 takes 53 to 54 with `run_service_request.py`).

**Assertions to edit** (lines 1102-1127): `new_since_phase_23` frozenset gains `"run_service_lifecycle.py"` (plan 41-02) then `"run_service_request.py"` (plan 41-03), with the `.py` suffix; `assert len(outside) == 52` (`:1124`) becomes 53 then 54; `assert len(outside - new_since_phase_23) == 35` (`:1127`) is untouched. Each bump lands in the same commit as its module. No other assertion in this file or elsewhere may be edited without a developer stop.

---

### `tests/suite_shards.json` and `tests/suite_estimates.json` (edit: config)

**Shard analog** (`suite_shards.json:237+`, shard-6): `files` rows are quoted paths in sorted order inside the `"files"` array, e.g.
```json
      "name": "shard-6",
      "files": [
        "tests/test_aa4_ctrl039_target_binding_schema.py",
        "tests/test_aa4_launcher_purity.py",
```
Insert each `tests/test_run_service_*.py` in sorted position. Do not touch `collected`/`seconds`/`measured`/`manifest_version`/`unsharded_collected` (pinned recorded figures, `test_demo3_debt_pins.py:252-254`; shard-6 slack of 829 holds).

**Estimates analog** (`suite_estimates.json:5-9`):
```json
    {
      "path": "tests/test_demo3_debt_suite_measurement.py",
      "seconds": 43.26,
      "summary_line": "42 passed in 43.26s"
    },
```
One entry per new test file, `seconds` from its own single-file run, summary line from that run. Commit test files plus both manifest edits in one commit, then run `test_every_test_file_is_assigned_to_exactly_one_shard` and `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` after the commit (RESEARCH Pitfall 7: it compares to the HEAD tree).

## Shared Patterns

### Purity and network gates (SC5)
**Source:** `tests/test_aa4_launcher_purity.py:104-150` (`import_closure`, `assert_pure`); `tests/test_demo2_layer_confinement.py:65-76`.
**Apply to:** both new src modules; each gate created by a task in the same plan as its module.
```python
def assert_pure(source: Path, module_name: str) -> None:
    tops, dynamic = import_closure(source, module_name)
    problems: list[str] = []
    if not tops <= ALLOWED_IMPORTS:
        problems.append(f"disallowed imports: {sorted(tops - ALLOWED_IMPORTS)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {dynamic}")
    assert not problems, f"{module_name}: " + "; ".join(problems)
```
`import_closure` follows only first-party modules, never stdlib. It flags any call whose bare or attribute name is in `FORBIDDEN_CALLS` (including `compile`, `open`, `print`).

### Closed-schema checks
**Source:** `tests/demo3_schema_checks.py:107-139` (plus `discovery_id_problems`, `name_shape_problems`).
**Apply to:** both schemas; run all four helpers in tests, and validate planted cases with `Draft202012Validator` in tests only.

### In-memory planted violations
**Source:** `_plant(tmp_path, ...)` in `test_demo2_layer_confinement.py:84-87`; `shipped_record_problems(base_map, head_map, allowed)` dict-mutation controls in `test_demo3_debt_pins.py:~205-220`.
**Apply to:** every gate. Never edit a tracked file on disk to disarm (classifier denies it); never `with ... as monkeypatch:`.

### CRLF normalisation for working-tree vs committed bytes
**Source:** `tests/test_demo3_debt_pins.py:229-231`, `tests/test_demo2_layer_confinement.py:141-143`.
**Apply to:** the pin test only.

### Repository-wide sweeps new files must survive (RESEARCH Pitfalls 8-10)
New test files must not: bind `monkeypatch` other than as a parameter, star-import, spell `CONSUMPTION`+`.json`, `AUDIT`+`.md`, `demo1b-`+`riskmvp-`, or `demo1b_run`; have a physical line over 100 columns, a tab, or a wide character. New src modules must not spell the Phase 15 discovery tokens, even in comments. After adding a module run all `tests/test_demo0_*.py`. File names must avoid `aa4_`, `demo1b_`, `demo2_`, `demo3_`, `stream_`, `portfolio_` prefixes and `one_run` anywhere.

### Dispatch exceptions to name (RESEARCH Pitfall 11)
`EXECUTOR-DISPATCH-TEMPLATE.md` rule 4 forbids `src/`/`schemas/` edits and existing-test edits. Plans must name three exceptions with ruling ids: new `src`/`schemas` files, the D41-13 tripwire edit, and the D40-12 shard/estimate edits.

## No Analog Found

| File | Role | Data Flow | Reason |
|---|---|---|---|
| `src/hayes_verify/run_service_lifecycle.py` (table + fold) | utility | transform | No pure state-transition table or event fold exists in the repo. Use CONTEXT D41-09..12 and RESEARCH Pitfall 3. Purity shape copies `portfolio_coverage_matrix.py`. |
| `schemas/run_service_authorization.schema.json` | config | request-response | The aa4 authorization is a record, not a schema, and carries kinds the new schema must avoid. Build from `demo3_schema_checks` closedness rules and the aa4 field names. |
| Totality test (81-pair enumeration) | test | transform | The `_leg_problems` shape from `test_demo3_chain_load_bearing.py` is the nearest, but no pair-classification test exists. |

## Metadata

**Analog search scope:** `src/hayes_verify/demo3_fixture_run.py`, `tests/test_demo3_chain_load_bearing.py`, `tests/test_portfolio_purity.py`, `tests/test_demo2_layer_confinement.py`, `tests/test_aa4_launcher_purity.py`, `tests/demo3_schema_checks.py`, `tests/test_demo3_debt_pins.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/suite_shards.json`, `tests/suite_estimates.json`, `schemas/aa4_one_run_authorization.json`, `docs/demo3/RUN_AUTHORIZATION_REQUEST.schema.json`. Remaining analogs and values were taken from the already-verified 41-RESEARCH.md (read lines 1-395 only).
**Files scanned:** 12 read directly
**Pattern extraction date:** 2026-10-17
