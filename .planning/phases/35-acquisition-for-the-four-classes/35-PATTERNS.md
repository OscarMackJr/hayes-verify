# Phase 35: Acquisition for the Four Classes - Pattern Map

**Mapped:** 2026-10-05
**Files analyzed:** 17 new, 2 modified (additive only)
**Analogs found:** 19 / 19 (fixtures are role-match only; see "No Analog Found")

Rulings that bind this map: R35-P1 (exactly two new `src/hayes_verify` modules; SEC-23-01 45 to 47) and
R35-P2 (observations are a digest reference for all six classes). All excerpts below were read this session.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/demo2_evidence_acquisition.py` | orchestrator (pure) | request-response, first-match chain | `src/hayes_verify/demo1a_evidence_acquisition.py` | exact (pattern copy, per-class granularity is new) |
| `src/hayes_verify/demo2_supplied_artifact_seam.py` | service (seam + pure disclosure fn) | transform (bytes + digest to record) | `demo1a_platform_evidence_provider.py` (hashlib idiom), `demo3_support_derivation.py` (pure fn) | role-match |
| `docs/demo3/ACQUISITION_OUTPUT.schema.json` | config (closed schema) | n/a | `docs/demo3/DESIGN_RULING_RECORD.schema.json` | exact |
| `tests/demo2_acquisition_builder.py` | utility (schema builder, fixture loaders) | transform | `tests/demo3_ruling_builder.py` (`build_ruling_schema`) and `tests/demo3_field_measurement.py` | role-match |
| `tests/test_demo2_supplied_artifact_seam.py` | test | request-response | `tests/test_demo1a_platform_evidence_provider.py`, `tests/test_demo3_support_derivation.py` | role-match |
| `tests/test_demo2_evidence_acquisition.py` | test | request-response | `tests/test_demo1a_evidence_acquisition.py` | exact |
| `tests/test_demo2_acquisition_schema.py` | test | schema | `tests/test_demo3_design_ruling_record.py` lines 221-278 | exact |
| `tests/test_demo2_fixture_sweep.py` | test (sweep + planted control) | file-I/O walk | `tests/test_demo3_w1_reach.py::test_no_hayes_ems_value_on_the_live_path`, `LIVE_PATH_GLOBS` in `tests/demo3_w1_builder.py:86-101` | role-match |
| `tests/test_demo2_layer_confinement.py` | test (network sweep, byte-stability, SEC cross-check) | AST walk | `test_demo1a_evidence_acquisition.py:413-548`, `test_demo1a_platform_evidence_provider.py:247-284` | role-match |
| `tests/fixtures/demo2/{service,organizational,application,ems}/*` | fixture (inert placeholders) | n/a | none in demo3 layer (see No Analog) | none |
| `tests/test_demo1a_profile_boundaries.py` (MODIFY, R35-P1) | test | n/a | itself, lines 1048-1099 (Phase 34 bump) | exact |
| `tests/suite_shards.json` (MODIFY) | config | n/a | shard-2 entries lines 119-126 | exact |

## Pattern Assignments

### `src/hayes_verify/demo2_evidence_acquisition.py` (orchestrator, first-match chain)

**Analog:** `src/hayes_verify/demo1a_evidence_acquisition.py` (read; do not edit; sha256 `ecfbd351...`).

**Imports and constants** (lines 104-110, 125-141): `from __future__ import annotations` then only
`from typing import Final, Protocol`. No `re`, no `json`, no first-party import. Hex test is a comprehension
over `_HEX_DIGITS`, not a regex.
```python
from __future__ import annotations

from typing import Final, Protocol

MODULE_NAME: Final[str] = "demo1a_evidence_acquisition"
SCHEMA_VERSION: Final[str] = "1.0.0"
MODE: Final[str] = "FIXTURES_ONLY"
FIXTURE_SOURCE_PREFIX: Final[str] = "fixture:"
EVIDENCE_RECORD_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "evidence_record_id", "evidence_source_class", "source",
    "acquisition_method", "recorded_at_utc", "content_sha256",
)
_HEX_DIGITS: Final[str] = "0123456789abcdef"
_SHA256_HEX_LENGTH: Final[int] = 64
```
Do NOT reuse the name `ACQUIRED_EVIDENCE_SOURCE_CLASSES` (D24-06 pins it to two in demo1a; use a distinct name
such as `SIX_EVIDENCE_SOURCE_CLASSES`). Do not spell `UNSUPPORTED`, `PASS`, `FAIL`, `HUMAN_REVIEW_REQUIRED`,
`AUTHORITY_GAP`, `NOT_APPLICABLE` as a non-docstring string constant, nor name `CONTROL_OUTCOMES`/
`RESOLVED_OUTCOMES`/`UNRESOLVED_OUTCOMES` (routing sweep). Never spell `applicability_state`, `run_evaluation`,
`EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat` (Phase 15 discovery tokens).

**Constants equal their own names; codes derived from chain** (lines 145-154, 176-194):
```python
EVIDENCE_TARGET_NOT_RESOLVED: Final[str] = "EVIDENCE_TARGET_NOT_RESOLVED"
...
_ACQUISITION_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (EVIDENCE_TARGET_NOT_RESOLVED, "_target_resolved"),
    (EVIDENCE_PROFILE_UNUSABLE, "_profile_usable"),
    ...
)
ACQUISITION_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(
    code for code, _predicate in _ACQUISITION_CHECKS
)
```
Demo2 has two chains: a run-structural chain (target resolved, profile usable; refuses whole run) and a
per-class chain (`_CLASS_CHECKS`: SOURCE_UNAVAILABLE, wrong-class, fixture-marked/malformed/unique-id,
INCOMPLETE, MISSING). Each gets its own `*_CODES = tuple(code for code, _p in ...)`. Keep the long
ordering-rationale comment block (lines 156-175) in the demo1a style, one rationale per position. Record the
Pitfall 6 divergence (a reported unreadable item is INCOMPLETE here, a disclosure only in demo1a D24-09) and
the Pitfall 7 decision (keep or consciously drop the D24-10 commit-binding check) in the docstring.

**Zero-argument Protocol seams** (lines 202-228, 246-288): every seam class has `def __call__(self) -> dict: ...`
only. Docstring states the contract members read with `.get()`. Define six class seams (or one parametrised
`Protocol` per envelope kind) plus Profile and Target providers. Envelope for the new classes adds an
`unreadable_items` sequence (analogue of `missing_paths`, Pitfall 5).

**Exception-containing call** (lines 291-310), copy verbatim, parametrised by code:
```python
def _call_seam(seam: object, unavailable_code: str) -> tuple[object, str | None]:
    try:
        result = seam()  # type: ignore[operator]
    except Exception as exc:  # noqa: BLE001 -- a provider exception must never propagate
        return {"provider_exception_type": type(exc).__name__}, unavailable_code
    if not isinstance(result, dict):
        return {"provider_result_type": type(result).__name__}, unavailable_code
    return result, None
```

**Total predicates** (lines 327-329, 448-521): `_is_non_empty_str`, loops over `state.get("records", ())`,
`isinstance(record, dict)` guard first, string guard before `set()` so an unhashable id is a governed refusal
and not a `TypeError`. Predicates take the one assembled `state` dict and return bool.

**Chain walk through `globals()`** (lines 728-736) so `monkeypatch.setattr(module, predicate, ...)` is observed:
```python
namespace = globals()
checks: list[dict] = []
primary_reason: str | None = None
for code, predicate in _ACQUISITION_CHECKS:
    answer = bool(namespace[predicate](state))
    checks.append({"code": code, "predicate": predicate, "answer": answer})
    if not answer and primary_reason is None:
        primary_reason = code
reasons = tuple(entry["code"] for entry in checks if not entry["answer"])
```
Apply this per class (D35-09): one `checks`/`primary_reason`/`reasons` per class, collected into a class-ordered
status map; each seam called exactly once. A refused class returns `records = ()`; INCOMPLETE keeps valid records
and carries the unreadable list (Research Pitfall 6). Entry point is keyword-only, six zero-arg seams plus
profile/target, one dict return, never raises (lines 664-670).

**Observations (R35-P2):** orchestrator populates `observations[evidence_record_id] = {content_sha256, ...}` from
each returned record for all six classes; digest-bound; no fact extraction. No `demo1a_*` import of any kind.

---

### `src/hayes_verify/demo2_supplied_artifact_seam.py` (seam class + pure disclosure function)

**Analogs:** `src/hayes_verify/demo1a_platform_evidence_provider.py` (hashlib idiom, line 58 import, line 129
digest), `src/hayes_verify/demo3_support_derivation.py` (pure module header and `Final`/`Mapping` style).

**Allowed imports:** `__future__`, `hashlib`, `typing` only. No `pathlib`, no `json`: bytes arrive at
`__init__`, so the module holds no filesystem capability. The `assert_pure` helper cannot be applied (it takes the
fixed `{"__future__","typing"}` allowlist); use `import_closure` and compare `tops` to
`{"__future__","hashlib","typing"}` (pattern below under confinement test).

**Pure-module docstring pattern** (`demo3_support_derivation.py` lines 1-6):
```python
"""... This module is pure: it imports only `__future__` and `typing`, reads no file, path, git object,
environment variable or network, and returns new data without mutating its inputs.
"""
from __future__ import annotations

from typing import Final, Mapping, Sequence  # noqa: UP035 -- the import closure is typing only
```

**Digest recompute** (platform provider idiom, line 129): the digest is the measurement, the supplied digest is
only the claim.
```python
digest = hashlib.sha256(artifact_bytes).hexdigest()
if digest != supplied_digest:
    return refused(DIGEST_MISMATCH)
```
Seam shape: `SuppliedArtifactSeam.__init__(*, evidence_source_class, slot_id, artifact_bytes, supplied_digest,
provenance, record_id, recorded_at_utc, source)` and `__call__(self) -> dict` takes only `self`, never raises on
a bad artifact. Emits one six-field record (`source` begins `fixture:`), plus `provenance` and `disclosure`.
Closed `issuer` enum includes `OWNER`, `EMS`, `FIXTURE_SYNTHETIC`. Never decode or parse the bytes. Suggested id
ranges `EV-2001/3001/4001/5001` (A1, discretionary). Never name keyword args or dict keys `activation_record`,
`activation_record_git_state`, `record_git_state` (guard in `test_demo0_authority_record.py`).

**Pure disclosure function:** `evidence_authority_disclosure(*, catalog_evidence_authority,
scope_registry_evidence_authority, catalog_scope, scope_registry_scope)` returns the four values plus
`evidence_authority_agreement` computed `AGREE`/`DISAGREE`; total over non-strings; premise code read from the
row's `disclosures` passed in as data, not re-spelled.

---

### `docs/demo3/ACQUISITION_OUTPUT.schema.json` and `tests/demo2_acquisition_builder.py`

**Analog:** `docs/demo3/DESIGN_RULING_RECORD.schema.json` and the builder/test pair around it.

**`$id` shape** (schema line 2): `https://hayes-verify.example/demo3/design_ruling.schema.json`. Use
`https://hayes-verify.example/demo3/acquisition_output.schema.json`; `discovery_id_problems` bans the substrings
`result` and `evidence` in `$id`. Every object: `"additionalProperties": false`, `required` equals `properties`.
File bytes are `canonical_text(schema)` = `json.dumps(document, indent=2, sort_keys=True) + "\n"`
(`tests/demo3_schema_checks.py:61-62`), LF only.

**Property-name hazard** (`demo3_schema_checks.NAME_SHAPE`): names must not contain `score grade rating percent
pct ratio rate compli certif verdict summary tally`. Use `acquired_at`, `records`, `status`, `issuer`,
`supplied_by`, `original_locator`, `observations`.

**Cap basis** (`test_demo3_design_ruling_record.py` lines 33-46): a `CAP_BASIS` dict mapping JSON pointers of
string nodes to `MEASURED:<SOURCE>:<field>` or `NO_REAL_EXEMPLAR:<KIND>`.
```python
_COMMIT = "MEASURED:ACCEPTANCE_RECORD:checkpoint.ruling_commit"
_DIGEST = "MEASURED:ACCEPTANCE_RECORD:checkpoint.sha256_at_ruling_commit"
_NOTES = "NO_REAL_EXEMPLAR:CHECKPOINT_VERBATIM_TEXT"
CAP_BASIS: Final[dict[str, str]] = {
    "/properties/checkpoint/properties/ruling_commit": _COMMIT,
    ...
}
```
For this schema usable bases: sha256 `MEASURED:ACCEPTANCE_RECORD:packet.sha256`; control id
`MEASURED:EMS_CONTROL_CATALOG:controls[].control_id`; no-exemplar kinds `SERVICE_CLASS_EVIDENCE`,
`ORGANIZATIONAL_CLASS_EVIDENCE`, `APPLICATION_CLASS_EVIDENCE`, `EMS_CLASS_EVIDENCE`. Do not add a kind, do not
re-measure. No-exemplar fields: no `maxLength`, `minLength` at most 1, pattern `STRUCTURAL_PATTERN`
(`^\S(?:[^\r\n\t]*\S)?$`). The embedded six-field record node is an exact copy of
`schemas/demo1a_assessment_package.schema.json` `$defs/evidence_record`; its frozen patterns (`^EV-[0-9]{4}$`
etc.) are outside `cap_problems`' pinned pattern set, so the cap test exempts those pointers by name and says so.

---

### `tests/test_demo2_acquisition_schema.py` (test, schema)

**Analog:** `tests/test_demo3_design_ruling_record.py` (imports lines 12-28, helpers 52-70, tests 221-278).

**Imports** (lines 14-28): `import demo3_schema_checks as checks`, `import demo3_field_measurement as m`,
`from jsonschema import Draft202012Validator`. Bare module names (not `tests.`), tests dir is on sys.path.

**Core excerpts** (lines 221-278), copy shape:
```python
def test_the_ruling_record_validates_against_its_closed_schema() -> None:
    schema, record = _schema(), _record()
    Draft202012Validator.check_schema(schema)
    assert _errors(schema, record) == []
    assert schema["$id"].endswith("demo3/design_ruling.schema.json")
    assert schema == rb.build_ruling_schema()
    assert rb.SCHEMA_PATH.read_bytes() == checks.canonical_text(schema).encode("utf-8")

def test_every_object_level_rejects_an_undeclared_key() -> None:
    paths = checks.dict_node_paths(record)
    for path in paths:
        mutated = checks.inject_at(record, path, "undeclared_key", "x")
        assert _errors(schema, mutated), f"no rejection at {path}"

def test_the_ruling_schema_is_closed_and_tightly_constrained() -> None:
    assert checks.open_object_problems(schema) == []
    assert checks.unconstrained_string_pointers(schema) == []
    assert checks.name_shape_problems(schema) == []
    assert checks.discovery_id_problems(schema) == []
    opened = copy.deepcopy(schema)
    del opened["properties"]["ruling"]["additionalProperties"]
    assert checks.open_object_problems(opened)        # negative control

def test_the_ruling_schema_caps_are_pinned_by_measured_values() -> None:
    measurement = json.loads(m.MEASUREMENT_PATH.read_bytes())
    assert checks.cap_problems(schema, cap_basis=CAP_BASIS, measurement=measurement) == []
    invented = copy.deepcopy(schema)
    invented[...]["maxLength"] = 10                    # planted cap invention
    assert checks.cap_problems(invented, cap_basis=CAP_BASIS, measurement=measurement)
```
Add negative controls: issuer outside enum rejected, wrong `evidence_source_class` rejected, tampered
observation digest rejected, embedded record node equals the frozen `$defs/evidence_record`.

---

### `tests/test_demo2_evidence_acquisition.py` (test, chain + load-bearing legs)

**Analog:** `tests/test_demo1a_evidence_acquisition.py` (1900 lines; ranges below are non-overlapping).

**Imports** (lines 12-47): `import test_aa4_launcher_purity`; `from test_aa4_launcher_purity import
ALLOWED_IMPORTS, FIRST_PARTY, FORBIDDEN_CALLS, _targets, assert_pure, import_closure`; reuse
`from test_demo1a_target_resolution import FIXTURE_REPOSITORY_NAME, _contract_for, _recipe_entry,
_registration_for` for `_real_seams` (D35-12 injection test, line 120); `from hayes_verify import
demo2_evidence_acquisition as acquisition`. Module path constants (lines 50-53):
```python
_ACQUISITION_MODULE_NAME: Final[str] = f"{FIRST_PARTY}.demo1a_evidence_acquisition"
_ACQUISITION_SOURCE_PATH: Final[Path] = (
    REPO_ROOT / "src" / "hayes_verify" / "demo1a_evidence_acquisition.py"
)
```

**Derived-codes test** (lines 85-100):
```python
assert acquisition.ACQUISITION_REFUSAL_CODES == tuple(
    code for code, _predicate in acquisition._ACQUISITION_CHECKS
)
assert acquisition.ACQUISITION_REFUSAL_CODES == _EXPECTED_ACQUISITION_CODES
for code, predicate_name in acquisition._ACQUISITION_CHECKS:
    assert getattr(acquisition, code) == code
    assert callable(getattr(acquisition, predicate_name))
```

**Import-closure gate** (lines 413-437): `assert ALLOWED_IMPORTS == frozenset({"__future__","typing"})`;
`assert_pure(path, module_name)`; `tops, dynamic = import_closure(...)`; `assert tops == {"__future__","typing"}`;
`assert dynamic == []`. Keep the "narrower true claim" docstring plus its enforcing check
(lines 440-479), because it cites `path::test_name` and asserts the cited function exists.

**No-provider-import** (lines 379-393, 482-510): AST scan via `_targets`, never substring; planted import built
from fragments `"im" + "port " + planted_target`.

**Zero-argument seam test with planted control** (lines 396-410, 513-548): `_seam_signature_offenders(module)`
checks `__module__` equality and `tuple(inspect.signature(obj.__dict__["__call__"]).parameters) != ("self",)`;
planted `Protocol` with a one-arg `__call__`, `PlantedSeam.__module__ = "planted_module"`, `types.ModuleType`.

**Stub seams and drivers** (lines 714-1010): `_stub_seam(value)`, `_raising_seam()`, `_seams_with(tmp_path,
**overrides)`, one `_drive_<code>(tmp_path)` per chain position, `_assert_refused_with(result, code)`. Write one
driver per demo2 status and code. For SC3 add `test_unavailable_incomplete_and_missing_are_pairwise_distinct`
whose three drivers differ only in the one member under test.

**Load-bearing leg** (lines 1588-1633), copy exactly; one leg per chain position (run-structural and per-class):
```python
def _neutralised(_state: dict) -> bool:
    return True

def _assert_check_is_load_bearing(monkeypatch, tmp_path, *, code, predicate_name, driver,
                                  follow_on_state, follow_on_reason) -> None:
    assert (code, predicate_name) in acquisition._ACQUISITION_CHECKS, (code, predicate_name)
    before = driver(tmp_path)
    _assert_refused_with(before, code)
    assert _answer_for(before, code) is False
    monkeypatch.setattr(acquisition, predicate_name, _neutralised)
    after = driver(tmp_path)
    assert after["state"] == follow_on_state, after["reasons"]
    assert after["primary_reason"] == follow_on_reason, after["reasons"]
    assert _answer_for(after, code) is True
```
Per-leg wrapper, lines 1636-1649. For demo2 the leg should assert on the affected class's own `checks`, and that
the other five classes' statuses are unchanged. Also port `test_the_seams_are_each_called_exactly_once` (297),
`test_the_acquisition_never_raises_when_a_seam_raises` (318), `test_each_declared_acquisition_code_is_
individually_reachable` (1547), `test_the_reason_list_and_the_primary_reason_agree` (1860),
`test_every_check_entry_records_its_predicate_answer` (1888). Executors must not substitute an ImportError for a
RED: make per-check disarm and restore a named acceptance condition.

---

### `tests/test_demo2_supplied_artifact_seam.py` (test)

**Analogs:** `tests/test_demo1a_platform_evidence_provider.py` lines 247-284 for the hashlib-allowlist closure
test; `tests/test_demo3_support_derivation.py` lines 1-33 for header, REPO_ROOT, record loading, and
discovery-token fragment constants.

**Allowlist closure for the hashlib module** (platform test 247-276):
```python
PLATFORM_PROVIDER_ALLOWED_IMPORTS: Final[frozenset[str]] = frozenset(
    {"__future__", "typing", "json", "hashlib", "pathlib"}
)
def test_the_platform_provider_import_closure_carries_no_network_capable_import() -> None:
    tops, _dynamic = import_closure(_PROVIDER_SOURCE_PATH, _PROVIDER_MODULE_NAME)
    assert tops <= PLATFORM_PROVIDER_ALLOWED_IMPORTS, tops - PLATFORM_PROVIDER_ALLOWED_IMPORTS
    assert not (tops & _NETWORK_CAPABLE_MODULES), tops & _NETWORK_CAPABLE_MODULES
```
For demo2 use `{"__future__","hashlib","typing"}` and assert closure equality. Include
`assert import_closure is test_aa4_launcher_purity.import_closure` (lines 279-283).

**Design record as data** (`test_demo3_support_derivation.py:22-28`):
```python
REPO_ROOT = Path(__file__).resolve().parent.parent
RECORD = json.loads(
    (REPO_ROOT / "docs" / "demo3" / "PER_CONTROL_DESIGN_RECORD.json").read_text(encoding="utf-8")
)
ROWS = RECORD["rows"]
```
Feed rows' `ems_facts` into the disclosure function; DISAGREE branch via differing literal strings in the test
(D35-03); no EMS value in any file under the live-path globs. Discovery tokens by fragments
(lines 30-33): `"applicability" + "_state"`, `"live_" + "evaluat"`.

Required tests (names from RESEARCH): `test_a_digest_mismatch_is_refused_for_every_supplied_class`,
`test_missing_or_empty_provenance_is_refused`, `test_the_seam_never_parses_artifact_content` (include non-UTF-8
bytes), `test_the_authority_disclosure_is_computed_from_the_design_record`,
`test_the_authority_disclosure_reports_disagree_for_differing_values`,
`test_the_052_seam_never_remaps_the_evidence_class`, `test_every_supplied_seam_carries_the_disclosure`,
`test_the_ems_seam_takes_only_the_ruled_supplied_artifact_form` (reads
`docs/demo3/DESIGN_RULING_RECORD.json`).

---

### `tests/test_demo2_fixture_sweep.py` (test, sweep with planted control)

**Analog:** `tests/demo3_w1_builder.py` lines 86-101 and 309-311, and
`tests/test_demo3_w1_reach.py::test_no_hayes_ems_value_on_the_live_path`.
```python
LIVE_PATH_GLOBS: Final[tuple[str, ...]] = (
    "src/hayes_verify/demo2_*.py",
    "src/hayes_verify/demo3_*.py",
    "docs/demo3/*",
    "tests/fixtures/demo2/**/*",
    "tests/fixtures/demo3/**/*",
)
HAYES_EMS_VALUE_PATTERNS = (r"HAYES_HYPOTHETICAL_", r"RECOGNISED_NOT_APPLICABLE_RULE_KIND",
    r'"not_applicable_rule"\s*:\s*+(?!null)', r'"not_applicable_authority"\s*:\s*+(?!null)',
    r"\bKNOWN_TRUE\b", r"\bKNOWN_FALSE\b")
# sweep:  for pattern in LIVE_PATH_GLOBS: found.update(p for p in root.glob(pattern) if p.is_file())
```
Walk `tests/fixtures/demo2` the same way (assert the walk is non-empty to avoid a vacuous sweep). The planted
`issuer: EMS` fixture is built in `tmp_path` at test time, never committed (it would fail its own sweep).
Key list for D35-08 (A5, discretionary): `scan_run scan_runs scan_id scan_result scan_results findings
ems_run_id ems_signature ems_attestation attestation issued_by_ems ems_issued`.

---

### `tests/test_demo2_layer_confinement.py` (test: D35-15 sweep, byte-stability)

**Analogs:** the `import_closure` usage above; `tests/test_aa4_suite_offline.py` `_NETWORK_CAPABLE_MODULES`
(`subprocess socket http urllib requests httpx ftplib telnetlib smtplib asyncio importlib`), which does NOT see
`demo2_*` (it scans only `aa4_*` members), so this test is the only network gate for the layer.
```python
FORBIDDEN = frozenset({"urllib", "http", "socket", "subprocess", "ssl"})
modules = sorted(SRC.glob("demo2_*.py")) + sorted(SRC.glob("demo3_*.py"))
assert modules, "vacuous sweep"
for path in modules:
    tops, dynamic = import_closure(path, f"hayes_verify.{path.stem}")
    assert not (tops & FORBIDDEN), (path.name, tops & FORBIDDEN)
    assert dynamic == []
```
Planted controls in `tmp_path`, built from fragments: one direct `subprocess` import and one transitive (planted
first-party helper that imports it). Caveat: `import_closure` follows only first-party source rooted at
`hayes_verify`; the transitive control must be resolvable by that mechanism (check `FIRST_PARTY`/source-root
handling at `test_aa4_launcher_purity.py:64-144` before writing it). Byte-stability: sha256 over CRLF-normalised
bytes of `demo1a_evidence_acquisition.py` (`ecfbd3516a06...`) and `demo1b_evidence_acquisition.py`
(`03bc36017d3c...`), plus the command `git diff --quiet -- <both>` exits 0. Keep every pin line at most 100
columns; no lone over-length token (line-length regression pin).

---

### `tests/test_demo1a_profile_boundaries.py` (MODIFY, forced assertion change authorised by R35-P1 only)

**Analog:** itself, lines 1048-1099, the Phase 34 bump (`e40dd7f0fd`, 44 to 45).
```python
    Phase 34 (D34-13, developer selection 2026-10-04): the pure derivation module
    demo3_support_derivation.py is pre-registered and lands in the same commit as this bump,
    taking the count from 44 to 45."""
    ...
    new_since_phase_23 = frozenset({ ..., "demo1b_run.py", "demo3_support_derivation.py", })
    assert globbed <= all_source
    assert len(outside) == 45
    assert "demo1b_contracts.py" in outside
    assert new_since_phase_23 <= outside
    assert len(outside - new_since_phase_23) == 35
```
Change: `45` to `47`; add `"demo2_evidence_acquisition.py"` and `"demo2_supplied_artifact_seam.py"` to the set (the
derived `== 35` stays unchanged); append a docstring paragraph dated Phase 35 citing R35-P1. Same commit as the
module(s). Nothing else in the file changes. The routing-exemption test (lines 1040-1045, pinned 9) must remain
untouched and still pass; if it fails, that is a new developer stop, not a fix.

---

### `tests/suite_shards.json` (MODIFY)

**Analog:** shard-2 `files` array, lines 119-126 (alphabetical order, `test_demo3_*` entries from Phase 34,
`fbb62d04d0` added one without changing `collected`). Insert the five new `tests/test_demo2_*.py` paths
alphabetically between `tests/test_demo1b_live_platform_evidence_provider.py` (line 118) and
`tests/test_demo3_design_gate.py` (line 119). Each file in exactly one shard
(`tests/test_suite_shard_partition.py`). Do not change `collected`/`unsharded_collected`
(`test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` has slack). `tests/demo2_acquisition_builder.py`
is not a `test_*.py` file and is not listed. New test modules must stay outside the
`test_demo1a_phase*_governance` globs.

## Shared Patterns

### Constants equal their own names, derived tuples
**Source:** `demo1a_evidence_acquisition.py:145-194`. **Apply to:** every code/status constant in both new modules.

### Disarm-and-restore firing leg per check
**Source:** `tests/test_demo1a_evidence_acquisition.py:1588-1649`. **Apply to:** every chain position (run-structural
and per-class) in `test_demo2_evidence_acquisition.py`. Required by CLAUDE.md threat-model rule: each `mitigate`
row names its enforcing test, and the test must exist or be created by a task in the same plan.

### Planted negative control for every sweep
**Source:** `test_demo1a_evidence_acquisition.py:495-548`, `test_demo3_design_ruling_record.py:261-278`.
**Apply to:** D35-08 fixture sweep, D35-15 network sweep, zero-argument-seam test, schema controls. Planted
content is built from string fragments and lives in `tmp_path`.

### Import closure via the launcher's analyser
**Source:** `test_aa4_launcher_purity.import_closure` / `assert_pure` / `_targets` (`ALLOWED_IMPORTS`, line 50;
`FIRST_PARTY`, line 64). **Apply to:** both new modules; never paste a local copy.

### Whole-tree gates every new module/test is subject to
Live-path EMS-value sweep (`test_demo3_w1_reach.py`), Phase 15 discovery tokens
(`tests/test_demo0_component_discovery.py`, run in background, about 10 min), SEC-23-01 count, routing sweep,
shard partition, line-length pin (`tests/test_lint_line_length_regression.py`), credential sweep
(`tests/test_aa4_suite_credential_sweep.py`). Never edit `.gitignore`, `pyproject.toml`, demo1a/demo1b modules or
schemas.

### Command conventions
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <files>`; lint only files edited, never
`--fix`, never repo-wide; no `--basetemp`; background any run over a minute; read pytest's own summary line.

## No Analog Found

| File | Role | Data Flow | Reason |
|---|---|---|---|
| `tests/fixtures/demo2/<class>/*` | fixture | n/a | No `tests/fixtures/demo2` or `demo3` directory exists yet; the only fixture corpora are `tests/fixtures/demo1a`, `demo1b`, `aa4_*`, which hold realistic-shaped records and must not be copied (D35-07, Pitfall 3). Use plain-prose placeholder bytes ("synthetic fixture, not an issued record") plus a sidecar JSON carrying provenance with `issuer: FIXTURE_SYNTHETIC`. Avoid `KNOWN_TRUE`, `HAYES_HYPOTHETICAL_`, credential-shaped text, and the key list above. |
| Observations channel populated with extracted facts | n/a | n/a | R35-P2 defers it: references only (record id plus digest). No analog needed. |

## Metadata

**Analog search scope:** `src/hayes_verify/demo1a_*`, `demo3_*`; `tests/test_demo1a_evidence_acquisition.py`,
`tests/demo3_*.py`, `tests/test_demo3_*.py`, `tests/suite_shards.json`, `tests/test_demo1a_profile_boundaries.py`,
`docs/demo3/*`.
**Files scanned:** about 20 (read or grepped).
**Pattern extraction date:** 2026-10-05
