# Phase 88: Console Core & Fixture-Only Boundary - Pattern Map

**Mapped:** 2026-12-16
**Files analyzed:** 8 (6 new, 2 modified)
**Analogs found:** 8 / 8 (two are partial: the plain-file commit reader and the single-flight lock have no src analog)

All excerpts were read this session at the cited lines. Python is always `./.venv/Scripts/python.exe`.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|-------------------|------|-----------|----------------|---------------|
| `src/hayes_verify/demo6_console_records.py` | model/utility (pure) | transform | `src/hayes_verify/run_service_request.py` (hand checks) + `demo5_semantics.py` (pure demo module) | role-match |
| `src/hayes_verify/demo6_console.py` | service (impure core) | file-I/O + request-response | `src/hayes_verify/run_service_entry.py` `main` (caller side) + `run_service_store.py` (impure) | role-match |
| `schemas/console_approval.schema.json` | config (closed schema) | n/a | `schemas/run_service_authorization.schema.json` | exact |
| `tests/test_demo6_console_records.py` | test | transform | `tests/test_run_service_authorization.py:325-337` (schema vs hand-check) | role-match |
| `tests/test_demo6_console_core.py` | test | file-I/O | `tests/test_run_service_entry.py:279-297` (`_case`) + `tests/test_run_service_store.py:74-99` (junctions) | role-match |
| `tests/test_demo6_console_boundary.py` | test | static analysis + event-driven recorders | `tests/test_demo5_purity.py` + `tests/test_v67_consumption_record.py:848-860` | exact |
| `tests/test_demo1a_profile_boundaries.py` (modify) | test | static | itself, `:1450-1586` (67 pin) | exact |
| `tests/suite_shards.json` (modify) | config | manifest | commit `25839e429f` (2-line reconcile) | exact |

## Pattern Assignments

### `tests/test_demo6_console_boundary.py` (test, static + runtime)

**Analog:** `tests/test_demo5_purity.py`

**Imports pattern** (lines 22-38): helpers are imported, never copied; a test asserts that.
```python
from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

import pytest
from test_aa4_launcher_purity import FORBIDDEN_CALLS, _spec_path, _targets, import_closure
from test_demo2_layer_confinement import (
    DISCOVERY_TOKENS,
    FORBIDDEN_TOPS,
    network_reach_problems,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SRC: Final[Path] = REPO_ROOT / "src" / "hayes_verify"
```

**Pinned closure shape** (lines 105-112, 326-350): a dict of `tops`, `first_party`, `dynamic`, with measured vs pin diffing.
```python
CLOSURE_PINS: Final[dict[str, dict[str, frozenset[str]]]] = {
    "demo5_semantics": {
        "tops": frozenset({"__future__", "json", "pathlib", "re", "typing"}),
        "first_party": frozenset({"hayes_verify.demo5_semantics"}),
        "dynamic": frozenset(),
    },
def measured_closure(stem: str) -> dict[str, frozenset[str]]:
    path = SRC / f"{stem}.py"
    module_name = f"{FIRST_PARTY}.{stem}"
    tops, dynamic = import_closure(path, module_name)
    return {
        "tops": frozenset(tops),
        "first_party": first_party_closure(path, module_name),
        "dynamic": frozenset(f"{site}:{call}" for site, call in dynamic),
    }
def closure_pin_problems(stem, measured, pins) -> list[str]:
    ...
        problems.extend(f"{stem}: {kind} added {item}" for item in sorted(got - pin[kind]))
        problems.extend(f"{stem}: {kind} missing {item}" for item in sorted(pin[kind] - got))
```
For demo6, the closure pin MUST be measured on the final core (the first_party set will include the 18 run-service-closure modules, including `aa4_run_record_sink` and `run_service_retained`, per RESEARCH Pitfall 2). Apply the denylist as two checks: direct imports of the core/records modules vs. the whole closure with the single `aa4_run_record_sink` allowlist name. Build denylist names from fragments or by prefix (`"demo1b" + "_"`), as `test_demo5_purity.py:392-420` does, to satisfy sweep rule (l).

**Imported-not-copied assertion** (lines 359-367): copy verbatim, changing nothing but the helper tuple.
```python
def test_the_helpers_are_imported_not_copied() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    def_keyword = "def" + " "
    for helper_name in ("import_closure", "network_reach_problems", "_targets", "_spec_path"):
        assert def_keyword + helper_name + "(" not in source, helper_name
    for helper in (import_closure, _targets, _spec_path):
        assert helper.__module__ == "test_aa4_launcher_purity"
    assert network_reach_problems.__module__ == "test_demo2_layer_confinement"
```

**Module-set pin** (lines 370-373): model for `test_the_demo6_module_set_is_the_expected_one`.
```python
stems = sorted(path.stem for path in SRC.glob("demo5_*.py"))
assert stems == sorted(EXPECTED_MODULES)
assert set(CLOSURE_PINS) == set(EXPECTED_MODULES)
```

**Planted-source load-bearing leg** (lines 353-356, 386-426): plant under a temp dir, build forbidden tokens from fragments (`imp = "im" + "port "`), assert clean first, then each plant is flagged.
```python
def _plant(tmp_path: Path, text: str, name: str) -> tuple[Path, str]:
    path = tmp_path / f"{name}.py"
    path.write_bytes(text.encode("utf-8"))
    return path, f"planted.{name}"
...
    for label, (text, plant_name, needle) in plants.items():
        assert text != clean, label
        path, name = _plant(tmp_path, text, plant_name)
        problems = module_problems(path, name)
        assert any(needle in problem for problem in problems), (label, problems)
```
Note `tmp_path` is inside the repo (`--basetemp=.pytest-temp`); that is fine for plants that only write a planted source, but NOT for workspaces (see core test).

**Pin load-bearing leg** (lines 429-463): changes the measured set in memory; no file touched.
```python
def changed(kind: str, add: str | None = None, remove: str | None = None) -> dict:
    result = dict(original)
    items = set(result[kind])
    ...
    assert result != original, (kind, add, remove)
    return result
...
unpinned = closure_pin_problems("demo5_unpinned", original, CLOSURE_PINS)
assert unpinned == ["demo5_unpinned: no closure pin"]
```

**Per-rule in-memory disarm leg** (`tests/test_v67_consumption_record.py:848-860`): the shape for `test_console_*_is_load_bearing`: plant, assert refused with the rule, drop the rule, `pytest.raises(AssertionError)`, restore, assert same problem again.
```python
for rule_id, plant in V67_PLANTS:
    [problem] = _assert_plant_refused(plant, V67_RULES)
    assert problem.startswith(f"({rule_id}) "), problem
    without = tuple(pair for pair in V67_RULES if pair[0] != rule_id)
    with pytest.raises(AssertionError) as caught:
        _assert_plant_refused(plant, without)
    with capsys.disabled():
        print(f"RED v67_rule_{rule_id} {type(caught.value).__name__}")
    [restored] = _assert_plant_refused(plant, V67_RULES)
    assert restored == problem
```

**Runtime journey recorders** (no existing whole-journey analog). Build from the netblock target list and the RESEARCH call-through spy:
`tests/aa4_suite_netblock.py:67-75` lists the targets the shard netblock stubs and raises `NetworkAccessBlockedError(OSError)`:
```python
_PATCH_TARGETS: tuple[str, ...] = (
    "socket.socket.connect", "socket.socket.connect_ex", "socket.socket.sendto",
    "socket.socket.bind", "socket.create_connection", "socket.getaddrinfo", "socket.socketpair",
)
```
The journey test must use RECORDING stubs (a raising stub is swallowed by `except OSError`), installed with `monkeypatch.setattr` as a test parameter only (sweep rule (u)); add `urllib.request.urlopen` and `subprocess.Popen`, which the netblock does not cover. Never call `install_network_block()`.

**Spy on `run` through `main`** (`run_service_entry.py:2277-2293`): `main` resolves `run` by module global at call time, and passes `**retained_flag` which is `{}` when `--retained-set` is absent, so the recorded keywords lack `retained_set_directory` entirely.
```python
retained_flag = (
    {"retained_set_directory": Path(parsed["retained_set"])}
    if "retained_set" in parsed
    else {}
)
...
envelope = run(request, authorization, applicability_records=..., fixture_directory=...,
    consumed_ids=consumed, now=..., hayes_code_commit=..., store_root=..., repository_root=...,
    **retained_flag)
```
Spy assertions: `"retained_set_directory" not in calls[0]`, `"consumption" not in calls[0]`, `Path(calls[0]["repository_root"]) == sandbox`, `paths_overlap(str(sandbox), str(real_root))` is False.

**Rules to obey in this file (from RESEARCH, sweeps that read tests):** no `repository_root=REPO_ROOT` in any `run`/`main`/`replay` call (rule (d)); no string spelling the v6.7 consumption or audit file names, use `store.V67_CONSUMPTION_RECORD_NAME` and `store.v67_consumption_record_exists` / `store.v67_close_marker_exists` (rules (a), (q)); `monkeypatch` only as a parameter; the spent-id load-bearing leg replaces `entry.main` with a recording stub so no V67-id run is ever executed (Pitfall 4).

---

### `tests/test_demo6_console_core.py` (test, file-I/O)

**Analog:** `tests/test_run_service_entry.py:279-297` (`_case`) for the sandbox shape; `tests/test_run_service_store.py:74-99` for junctions.

**Sandbox shape to assert against** (`test_run_service_entry.py:279-293`):
```python
def _case(tmp_path: Path) -> tuple[Path, Path]:
    """A fresh `(store_root, repository_root)`: an empty `.git/`, `docs/`, `evidence/`,
    `generated/` and `.planning/`, plus byte copies of the five bound demo3 files."""
    case = tmp_path / f"case{next(_UNIQUE)}"
    store_root = case / "store"
    repository_root = case / "repo"
    store_root.mkdir(parents=True)
    (repository_root / "docs" / "demo3").mkdir(parents=True)
    for name in (".git", "evidence", "generated", ".planning"):
        (repository_root / name).mkdir()
    for name in BOUND_FILES:
        shutil.copyfile(
            REPO_ROOT / "docs" / "demo3" / name, repository_root / "docs" / "demo3" / name
        )
    return store_root, repository_root
```
The console version differs: it also copies `entry.PINNED_APPLICABILITY_RELATIVE_PATH` (sixth file), uses `read_bytes`/`write_bytes` rather than `shutil`, and sources the six paths from `entry.PINNED_BOUND_FILE_SHA256S` plus the pinned path constant. The sandbox test asserts the listing equals exactly those six files and the five directories.

**Outside-repo workspace fixture** (precedent `tests/test_aa4_suite_credential_sweep.py:458-461`; others `test_demo0_execution_path_reconciliation.py:612`, `test_demo0_summary_mutation_kills.py:344`):
```python
with tempfile.TemporaryDirectory() as tmp_dir:
    token_path = Path(tmp_dir) / "leaked_token.txt"
```
Use `tempfile.TemporaryDirectory()` for EVERY positive-path workspace, because `tmp_path` lives under the repo (`.pytest-temp`) and D88-01 refuses it. The "inside the real repository" refusal test uses a path under the real root and asserts nothing was created. No `conftest.py` exists; define the fixture in the test file.

**Junction creation and cleanup** (`tests/test_run_service_store.py:74-99`): copy as is; remove with `os.rmdir`, never `shutil.rmtree`.
```python
def _remove_registered_links(registry: list[Path]) -> None:
    try:
        for link in registry:
            if os.path.lexists(link):
                os.rmdir(link)
    finally:
        registry.clear()

@pytest.fixture(autouse=True)
def _remove_links():
    yield
    _remove_registered_links(_LINKS)

def _make_junction(target: Path, link: Path, *, registry: list[Path]) -> Path:
    import _winapi
    try:
        _winapi.CreateJunction(str(target), str(link))
    except OSError as exc:
        pytest.fail(f"could not create a junction {link} -> {target}: {exc!r}")
    registry.append(link)
    return link
```
Keep junctions under the outside-repo temp dir. Symlink rows skip when `os.symlink` is denied.

**In-memory guard disarm with `monkeypatch`** (`tests/test_demo5_read_model.py:1631-1645`): the exact form for `test_console_sandbox_guard_is_load_bearing` and spent-id legs. The guard must be a module-level function called by bare global name.
```python
def test_the_missing_key_refusals_are_load_bearing(
    plain: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    def no_shape_problem(*arguments: object) -> None:
        return None
    for plant in MISSING_KEY_PLANTS:
        records = _missing_key_plant(plain, plant)
        monkeypatch.setattr(read_model, "_records_shape_problem", no_shape_problem)
        disarmed = _raised_by(_build, records)
        assert type(disarmed) is KeyError, (plant, repr(disarmed))
        monkeypatch.undo()
        restored = _raised_by(_build, records)
        assert type(restored) is read_model.ReadModelRefused, (plant, repr(restored))
```
Do not use `globals()["x"]` with non-literal keys, `getattr/setattr` with non-literal names, `vars()`, `locals()`, `__dict__` in the test or core (crash-matrix dynamic-access pin).

**Single-flight busy test:** no analog. Hold `console._START_LOCK.acquire()` in the test, assert the coded busy result, then release in `finally`. No real thread is needed.

**C7 test** (`scripts/demo5_real_render.py:215-217`): assert the exact string and that no path or value appears.
```python
def _error_entry(step: str, error: Exception) -> str:
    """The one form an exception is ever reported in: its step and its class name (D82-02)."""
    return step + ": " + type(error).__name__
```

**Core argv under test** (`run_service_entry.py:2224-2301`, the seven flags, 14 tokens, never `--retained-set`; all five path flags absolute and non-empty or exit 35). Envelope assertion: `set(envelope) == set(entry.ENVELOPE_KEYS) and code == entry.exit_code_of(envelope)`.

---

### `tests/test_demo6_console_records.py` (test, transform)

**Analog:** `tests/test_run_service_authorization.py:325-337` for a closed schema checked against its hand check.
```python
assert SCHEMA["additionalProperties"] is False
assert sorted(SCHEMA["required"]) == sorted(SCHEMA["properties"])
assert set(SCHEMA["properties"]) == AUTHORIZATION_FIELDS
assert SCHEMA["properties"]["record_kind"]["const"] == "RUN_SERVICE_AUTHORIZATION"
Draft202012Validator.check_schema(SCHEMA)
assert Draft202012Validator(SCHEMA).is_valid(_authorization())
```
Plus one parametrised test feeding identical positive and negative records (extra key, missing key, wrong kind, bad id, bad instant) to both `Draft202012Validator` and the src hand check, asserting agreement. The src hand check must NOT import jsonschema (precedent: `run_service_terminal.py:4` "checks it against the closed contract ... by hand").

Id format test: `re.fullmatch(request_contract.AUTHORIZATION_ID_PATTERN, "RSA-CONSOLE-" + now.strftime("%Y%m%dT%H%M%S") + "-" + secrets.token_hex(4).upper())` (36 chars).

---

### `schemas/console_approval.schema.json` (config, closed schema)

**Analog:** `schemas/run_service_authorization.schema.json:1-40`
```json
{
  "$comment": "Closed record (D41-14); no status or consumed field: both are derived.",
  "$id": "https://hayes-verify.local/schemas/run_service_authorization.schema.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The permission to run (D41-05). EMS applicability authority is never accepted.",
  "properties": {
    "authorization_id": {
      "description": "The id a request names as its run_authorization_id.",
      "maxLength": 67,
      "minLength": 7,
      "pattern": "^(?!.*\\n)RSA-[A-Z0-9][A-Z0-9-]{2,62}$",
      "type": "string"
    },
    "record_kind": {
      "const": "RUN_SERVICE_AUTHORIZATION",
      "type": "string"
    },
```
Copy: sorted keys, 2-space indent, `additionalProperties: false`, every property in `required`, `record_kind` a `const`, the `authorization_id` pattern verbatim, the 20-character Z instant pattern from the same schema's window fields. `$id` `https://hayes-verify.local/schemas/console_approval.schema.json`. ASCII, LF, own `$id`/title (no duplicate of the two wave2d schemas; `test_aa4_evidence_contract.py:473-529`). Do not place under `docs/demo*`. No test pins the `schemas/` file set.

---

### `src/hayes_verify/demo6_console_records.py` (pure model/utility)

**Analogs:** `src/hayes_verify/run_service_request.py` (hand checks) and `demo5_semantics.py` (closure `{__future__, json, pathlib, re, typing}`).

**Imports pattern** (`run_service_request.py:34-40`):
```python
from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime
from typing import Final
```
Keep the records module to stdlib tops plus `hayes_verify.run_service_request` if the id pattern is reused (single source: `request_contract.AUTHORIZATION_ID_PATTERN`, `:63`). Mint (clock + entropy) lives in the impure core, not here (RESEARCH).

**Hand-check style** (`run_service_request.py:136-296`): one small predicate per field, `_first_refusal(checks, *arguments)` returning the first code; each check is a module-level function called by global name so in-memory disarm works.
```python
def _first_refusal(checks: tuple[tuple[str, str], ...], *arguments: object) -> str | None:
def check_request(request: object) -> str | None:
def is_utc_instant(value: object) -> bool:
```
Also copy the Final-constant, no-outcome-word rule: never define a string constant equal to `PASS`, `FAIL`, `UNSUPPORTED`, `HUMAN_REVIEW_REQUIRED`, `AUTHORITY_GAP`, `NOT_APPLICABLE` (pinned 13 sites, `test_demo1a_profile_boundaries.py:590-604,1093-1109`). No module-level `EXIT_* = int` (`test_run_service_entry_gates.py:155,680-688`). Line length 100, no tabs, no new `# noqa`.

**C7 builder** (copy from `scripts/demo5_real_render.py:215-217`, shown above).

---

### `src/hayes_verify/demo6_console.py` (impure core)

**Analog (caller side):** `run_service_entry.main` and constants; **(impure side):** `run_service_store.py`.

**Reuse, do not rewrite** (RESEARCH "Don't Hand-Roll"):
- `store.store_root_refusal(store_root=, repository_root=)` (`run_service_store.py:332-334`), which refuses evidence, generated, .planning, root, links, no-`.git` and non-local drives.
- `entry.paths_overlap(first: str, second: str)` (`run_service_entry.py:1021-1029`): component-wise, case-folded, lexical, true for either-way nesting; use for workspace-vs-real-repo.
- `store.read_consumed_ids`, `store.read_run`, `store.read_sealed_files`, `store.read_journal`.
- `entry.exit_code_of`, `entry.ENVELOPE_KEYS`, `entry.V67_RUN_AUTHORIZATION_ID` (`:217`), `entry.PINNED_BOUND_FILE_SHA256S` (`:242-258`), `entry.PINNED_APPLICABILITY_RELATIVE_PATH` (`:229-231`).

**Real-repo root derivation** (precedent `riskmvp_fetch.py:158`, `aa4_run_record_sink.py:43`, `demo0_authority_record.py:136`): `Path(__file__).resolve().parents[2]`, exposed as a keyword-only `repository_root` default so a hermetic test can inject a stand-in. The tests must use `tempfile.TemporaryDirectory()`, never `tmp_path` (D88-01 refuses repo-contained paths).

**Start via `main` with capture:**
```python
argv = ["--request", str(request_path), "--authorization", str(authorization_path),
        "--fixture-dir", str(real_root / "tests" / "demo3_run_fixtures" / corpus_name),
        "--store-root", str(store), "--repository-root", str(sandbox),
        "--now", now_z, "--hayes-commit", commit40]
buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    code = entry.main(argv)
envelope = json.loads(buffer.getvalue())
```
Check `corpus_name in ("clean", "mismatch")` before building the path. Fixture-dir precedent: `scripts/demo5_real_render.py:51` (`FIXTURE_MANIFEST_RELATIVE = "tests/demo3_run_fixtures/clean/manifest.json"`). Never import `tests`; never spell a top-level `tests/demo3_*.py` stem.

**Write-once without `open`:** the core must have no `open`/`print`/`compile`/`eval`/`exec`/`input`/`breakpoint`/`__import__`/`import_module` call sites (each is a "dynamic" site in `import_closure`, `test_aa4_launcher_purity.py:136-140`, and changes the closure pin). Use `Path.read_bytes`/`write_bytes`; for write-once `Path.touch(exist_ok=False)` then `write_bytes`, or `os.link` from a temp name as `run_service_store.py:939-975` does.

**Single-flight lock** (no src analog; RESEARCH Pattern 3): module-level `_START_LOCK = threading.Lock()`, `acquire(blocking=False)`, `try/finally release`; busy returns a coded result, nothing queued.

**Commit reader from `.git` plain files** (no src analog; the two existing readers `demo0_git_reader.py:103,320` and `demo1a_git_reader.py:95,265` use `subprocess` and must NOT enter the closure, `*_git_reader` denylist). Use the RESEARCH Code Examples `read_commit`; refuse `.git` as a file, `..` or absolute ref, non-40-lowercase-hex, unresolved ref; skip `#` and `^` lines in `packed-refs`.

**Stage guard (C7):** one `try/except Exception` per stage returning `stage + ": " + type(error).__name__`. ruff selects only defaults plus E501 (BLE not selected), so no `# noqa` is needed; D12-08 bars new `# noqa`. Note the run service itself has `except Exception:  # noqa: BLE001` at `run_service_entry.py:2291`; do not copy the noqa.

---

### `tests/test_demo1a_profile_boundaries.py` (modify)

**Analog:** itself, `:1544-1586`. Edits per module commit (OQ-9, named):
```python
    new_since_phase_23 = frozenset(
        {
            ...
            "demo5_report.py",
            # + "demo6_console_records.py", then + "demo6_console.py"
        }
    )
    assert globbed <= all_source
    assert len(outside) == 67          # 67 -> 68 (records) -> 69 (core)
    assert "demo1b_contracts.py" in outside
    assert new_since_phase_23 <= outside
    assert len(outside - new_since_phase_23) == 35   # stays 35
```
Also append a "Phase 88 (OQ-9, ...)" paragraph to the docstring that ends at `:1539`, in the form of the Phase 82 paragraph (`:1535-1539`: file names, commit hash, "tracked count goes from 67 to 68, and the count outside new_since_phase_23 stays 35"). The test counts TRACKED modules at HEAD, so the bump and the module go in the SAME commit. This file is a ruled edit (OQ-9); `output_regen` byte-pins candidate test files, so grep for pins before and run the verify set after.

---

### `tests/suite_shards.json` (modify)

**Analog:** commit `25839e429f` (`chore(85-10): reconcile shard-1 collected count`), a two-line diff:
```diff
-  "unsharded_collected": 10060,
+  "unsharded_collected": 10072,
...
-      "collected": 365,
+      "collected": 377,
```
For each new test file, in the same commit that adds the file: `--collect-only -q` the file for N; insert the path in sorted position in one shard's `files` (recommended `shard-6`, lowest at 1747.43 s); add N to that shard's `collected` and to `unsharded_collected`. Files are sorted lexicographically and unique. `tests/test_demo3_debt_suite_measurement.py:424-433` (`test_the_manifest_untracked_files_are_pinned`) fails on any manifest file untracked at HEAD (13 pinned exceptions are Wave 2D files; never commit one to make it pass), so the new test file and the manifest edit must land in one commit. Do not run the partition tests between the edit and the commit.

## Shared Patterns

### In-memory load-bearing legs
**Source:** `tests/test_demo5_read_model.py:1631-1645`, `tests/test_v67_consumption_record.py:848-860`, `tests/test_demo5_purity.py:386-463`
**Apply to:** every named boundary/refusal test. Name `test_<rule>_is_load_bearing`; RED by `AssertionError`, never `ImportError`. Create module skeletons first so RED is not an import failure (Pitfall 6). Never run the leg on disk (classifier denies on-disk disarm legs).

### Imported-not-copied analyzers
**Source:** `tests/test_demo5_purity.py:29-34, 359-367`
**Apply to:** `test_demo6_console_boundary.py` only.

### Outside-repo workspaces
**Source:** `tests/test_aa4_suite_credential_sweep.py:458`
**Apply to:** all workspace tests in the core and boundary files. Never `--basetemp`; never leave junctions or in-repo temp leftovers (whole-repo walkers).

### C7 error form
**Source:** `scripts/demo5_real_render.py:215-217`
**Apply to:** every core stage boundary and the records builder.

### Sweep constraints on src and tests
Line length 100, no tabs, no wide characters, no new `# noqa` (`test_lint_line_length_regression.py`); no outcome-word string constants; no `demo6` token collision (none exists today); no `run_service_`, `demo5_`, `aa4_` prefix on new modules; lint only edited files, never repo-wide ruff or `--fix`.

## No Analog Found

| File / concern | Role | Data Flow | Reason |
|----------------|------|-----------|--------|
| plain-file git commit reader in `demo6_console.py` | utility | file-I/O | Both existing readers use `subprocess`; use the RESEARCH Code Examples sketch |
| single-flight lock | utility | concurrency | No `threading` or `Lock(` in `src/hayes_verify` |
| whole-journey recording stubs over `socket`, `urlopen`, `Popen` | test | event-driven | No existing test combines these; build from `aa4_suite_netblock._PATCH_TARGETS` plus recorders; do not call `install_network_block()` |
| v4.1 "id" literal (D88-09) | constant | n/a | v4.1 carries no `RSA-` id (RESEARCH Open Question 1); use the structural `RSA-CONSOLE-<ts>-<hex>` fullmatch rule plus V67 (from `entry`) and V66 draft literals |

## Metadata

**Analog search scope:** `src/hayes_verify`, `schemas`, `tests`, `scripts`, `tests/suite_shards.json`, commit `25839e429f`
**Files read this session:** CONTEXT, RESEARCH, `test_demo5_purity.py` (1-120, 255-463), `test_run_service_entry.py:270-319`, `test_demo5_read_model.py:1620-1659`, `test_demo1a_profile_boundaries.py:1535-1589`, `run_service_entry.py` (main, `paths_overlap`), `run_service_store.py:332-345`, `test_v67_consumption_record.py:845-862`, `test_aa4_launcher_purity.py:104-141`, `aa4_suite_netblock.py:60-100`, authorization schema, shard manifest and `25839e429f` diff
**Pattern extraction date:** 2026-12-16
