# Phase 87: Read-Model Residue Keys - Pattern Map

**Mapped:** 2026-12-16
**Files modified:** 2 (no new files)
**Analogs found:** 2 / 2 (the file itself, extended in place; precedent is Phase 85 plan 85-02, e50e3cd215)

## File Classification

| Modified File | Role | Data Flow | Analog | Match |
|---|---|---|---|---|
| `src/hayes_verify/demo5_read_model.py` (`_records_shape_problem`, :178-218) | utility (validator) | request-response (refusal by code) | its own five existing presence checks :197-206 | exact |
| `tests/test_demo5_read_model.py` (:1501-1626) | test | in-memory plant, parametrised | the Phase 85 plant block in the same file | exact |

## Pattern Assignments

### `src/hayes_verify/demo5_read_model.py` : `_records_shape_problem`

No new import and no new constant (purity closure pins). Each check is `if <missing>: return "<literal>"`. Current code, lines 197-206, the insertion area:

```python
197    if "manifest_sha256" not in terminal:
198        return "the terminal record lacks manifest_sha256"
199    if "package_sha256" not in terminal:
200        return "the terminal record lacks package_sha256"
201    if "terminal_state" not in terminal:
202        return "the terminal record lacks terminal_state"
203    if any("control_id" not in row for row in terminal["control_accounting"]):
204        return "an accounting row lacks control_id"
205    if package is not None and any("control_id" not in control for control in package["controls"]):
206        return "a package control lacks control_id"
207    if not isinstance(events, list) or ...   # :207 event check follows, unchanged
```

Insertion points (D87-04), in RCKEY-01 order within each group:
- After :202 (terminal_state): `if "reason_code" not in terminal` / `"stopped_at"` / `"cause_code"` / `"known_limitations"`, returning `the terminal record lacks <key>`.
- After :204 (accounting control_id): four `if any("<key>" not in row for row in terminal["control_accounting"]):` checks for `accounting_state`, `outcome`, `unresolved_condition`, `reason_code`, returning `an accounting row lacks <key>`.
- After :206 (package control_id): `if package is not None and any("<key>" not in control for control in package["controls"]):` for `evaluator_output` and `cited_records`, returning `a package control lacks <key>`.
- Then `if package is not None and "fixture_statement" not in package:` returning `the package lacks fixture_statement`. This goes with the package-side checks, before the events check at :207, so precedence stays terminal, accounting, package.

Caller: `shape_problem = _records_shape_problem(` at :503. The return value is turned into `READ_RECORDS_UNREADABLE` there, so nothing else changes.

### `tests/test_demo5_read_model.py`

**Tables, current (:1501-1519).** Extend all three; `MISSING_KEY_PLANTS` becomes 16 names, `EXPECTED_MISSING_KEY_DETAIL` gets the 11 D87-03 literals.
```python
MISSING_KEY_PLANTS: Final[tuple[str, ...]] = (
    "terminal_no_manifest_sha256", "terminal_no_package_sha256", "terminal_no_terminal_state",
    "accounting_row_no_control_id", "package_control_no_control_id",
)
MISSING_TERMINAL_KEYS: Final[dict[str, str]] = {
    "terminal_no_manifest_sha256": "manifest_sha256",   # plant name -> terminal key
    ...
}
EXPECTED_MISSING_KEY_DETAIL: Final[dict[str, str]] = {
    "terminal_no_terminal_state": "the terminal record lacks terminal_state",
    "accounting_row_no_control_id": "an accounting row lacks control_id",
    "package_control_no_control_id": "a package control lacks control_id",
    ...
}
```
Four new terminal keys fit `MISSING_TERMINAL_KEYS` as is (for example `"terminal_no_reason_code": "reason_code"`).

**Plant builder, current (:1523-1542).** Terminal-key plants need no change. The accounting and package-control plants are hard-coded to `control_id`, so extend them with a table (plant -> key) in the same shape, or add branches:
```python
def _missing_key_plant(records, plant):
    if plant in MISSING_TERMINAL_KEYS:
        terminal = json.loads(records.terminal)
        planted = copy.deepcopy(terminal)
        del planted[MISSING_TERMINAL_KEYS[plant]]
        assert planted != terminal, plant
        return records._replace(terminal=_dumps(planted))
    if plant == "accounting_row_no_control_id":
        ...
        del planted["control_accounting"][0]["control_id"]     # :1534
        assert planted != terminal, plant
        return records._replace(terminal=_dumps(planted))
    assert plant == "package_control_no_control_id", plant       # :1537, final assert; adjust
    package = _package(records)
    planted_package = copy.deepcopy(package)
    del planted_package["controls"][0]["control_id"]             # :1540
    assert planted_package != package, plant
    return _rebound(records, package=planted_package)
```
`fixture_statement` is a top-level package key: `del planted_package["fixture_statement"]`, then `_rebound(records, package=planted_package)`. Every plant must keep `assert planted != original, plant`. Row 0 only is deleted, which is enough because the check is every-row.

**Helpers (do not edit).**
- `_rebound` (:189-206): `_rebound(records, *, package=None, manifest=None, terminal=None)`; re-serialises with `_dumps` and rebinds `package_sha256` and `manifest_sha256` in the terminal.
- `_raised_by` (:1179-1182): `with pytest.raises(Exception) as raised: call(...)`; `return raised.value`. It fails by `Failed`, not `AssertionError`, if nothing is raised.
- `_source_strings` (:1434), `_package` (:209), `_dumps` (:185), `_build` (:172), `UNREADABLE_PREFIX` (:1431).

**Parametrised refusal test, current (:1553-1563)** needs no edit; it picks up the new plants through `MISSING_KEY_PLANTS`. It asserts `ReadModelRefused`, `.code == "READ_RECORDS_UNREADABLE"`, the prefix, the detail in `_source_strings()`, and equality with `EXPECTED_MISSING_KEY_DETAIL[plant]`. Before the fix, each new plant fails by `AssertionError` here (via the `type(raised) is ReadModelRefused` assert), unless `_raised_by` itself fails first because nothing is raised. Check each plant for that: a plant that raises nothing gives `Failed`, not `AssertionError`, and that is not RED under D87-07.

**Leg 1 (:1576-1590)** `test_the_missing_key_refusals_are_load_bearing`: loops `MISSING_KEY_PLANTS`, disarms `_records_shape_problem` with `monkeypatch.setattr(..., no_shape_problem)`, asserts `type(disarmed) is KeyError`, then `monkeypatch.undo()` and asserts `ReadModelRefused` with code `READ_RECORDS_UNREADABLE`. It covers the new plants with no edit, but every new plant must give `KeyError` when disarmed (16 of 16). If a key is read on `plain` only through a `.get`, the plant gives no `KeyError` and the leg fails. CONTEXT notes key 7 reaches `KeyError` only because `plain` agrees with the package; verify the 11 against this leg.

**Leg 2 (:1597-1626)** `test_the_missing_key_details_are_load_bearing`: `control_plant = "terminal_no_manifest_sha256"`; asserts `set(EXPECTED_MISSING_KEY_DETAIL) == set(MISSING_KEY_PLANTS)`; a `merged` mutant returns the control plant's detail whenever the original returns non-None; calls `test_a_missing_run_record_key_refuses_with_a_code(plain, plant)` per plant; asserts `survived == [control_plant]`. It also covers the new plants with no edit, provided each of the 11 details is distinct from the control's detail (and from the others).

## Shared Patterns

- Details are literal strings with no value and no path (D85-08), and each must be unique among the source's string constants (`_source_strings()`).
- Plants are in memory only: no disk, no `monkeypatch` outside a test parameter (consumption-sweep rule (u)).
- 85-02 precedent: RED task first, then the fix (D87-07). Record RED evidence by hand, one line per plant, as `AssertionError`. ImportError, a collection error or a `KeyError` escaping does not count.
- Run with `./.venv/Scripts/python.exe -m pytest`. Lint only the two edited files.

## No Analog Found

None.

## Metadata

**Files read:** `87-CONTEXT.md`, `demo5_read_model.py` :170-219, `test_demo5_read_model.py` :150-225, :1175-1197, :1425-1630.
**Not read:** 85-02-SUMMARY.md and 87-RESEARCH.md (the in-tree code was read directly).
