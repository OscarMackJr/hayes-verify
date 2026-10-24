# Phase 44: Idempotency, Single Use, Resume & Crash Matrix - Pattern Map

**Mapped:** 2026-10-24
**Files analyzed:** 22 (1 new src module, 1 new schema, 8 new test files, 5 edited src modules, 6 edited test or governance files)
**Analogs found:** 22 / 22. Every file has an in-tree analog. Line numbers are at HEAD `369154ae51`.

Binding inputs: D44-01..19 (`44-CONTEXT.md`) and R44-01..R44-10 (`44-RULINGS-RESEARCH.md`, which override
`44-RESEARCH.md` where they differ). Rulings that change what a pattern says are marked **[R44-xx]**.

Rulings that shape every pattern below:
- **[R44-01]** D44-17 is extended to four pin sets: (a) `tests/test_run_service_entry.py:234-235`, (b) `tests/test_run_service_entry_gates.py` `ENTRY_FIRST_PARTY`, `MEASURED_CLOSURE` and `len(closure) == 16`, (c) the terminal schema reason enums, BLOCKED `cause_code` and `CAUSED_CODES`, (d) `replay`'s non-reproducible class plus one replay test per new code. Any other pin is a new developer stop.
- **[R44-02]** `LEDGER_LIMITATION` (`run_service_terminal.py:135-139`) is kept byte-unchanged. No schema, golden or digest re-pin. T-44-15 is `accept`.
- **[R44-03]** SC3 "byte-identical" is read as scoped. Refused-before-run cases: `consumed/` and `runs/` byte-identical plus exactly one new journal entry. Ledger-race loser: `consumed/` byte-identical and the loser's run sealed BLOCKED.
- **[R44-04]** Resume authorization refusal is a new BLOCKED reason `SVC_RESUME_AUTHORIZATION_REFUSED` with `cause_code` = the stage-3 code. The disjointness test at `tests/test_run_service_terminal.py:460-463` stays unchanged.
- **[R44-05]** Two entry seams: `_acquire_document` (counted) and `_rebuild_document` (not counted). Both call `fixture_run.build_document` through the module attribute at call time.
- **[R44-06]** The ledger-race loser seals BLOCKED at once (reason `SVC_RESUME_AUTHORIZATION_REFUSED`, cause `SVC_AUTHORIZATION_ALREADY_CONSUMED`, exit 30).
- **[R44-07]** The crash matrix has 24 rows: 11 run-path publishes plus the journal publish, two sides each.
- **[R44-08]** A legacy run with CONSUMED and no ledger record seals FAILED interrupted. No retroactive ledger record is ever written.
- **[R44-09]** Resume order: re-verify chain, append missing R/V/A, then manifest drift, then authorization re-check. Any failure seals BLOCKED from AUTHORIZED.
- **[R44-10]** `main()` order is unchanged. Exit 34 precedes the duplicate path. This is documented in `main`'s docstring and shown by a named test that writes nothing.

---

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/run_service_recovery.py` (NEW, pure) | pure core: total decision table + drift compare | transform (closed dict of primitives to action) | `src/hayes_verify/run_service_lifecycle.py` (hand-written table) + `run_service_terminal.py` (pure module with pinned closure) | role-match (exact for the purity contract) |
| `schemas/run_service_consumption_record.schema.json` (NEW) | contract | closed single record | `schemas/run_service_manifest.schema.json` | exact |
| `src/hayes_verify/run_service_chain.py` (EDIT: consumption record builder, checker, name) | pure core | transform | itself: `manifest_for` `:174-212`, `manifest_is_well_formed` `:331-368`, `manifest_document` `:371-376` | exact |
| `src/hayes_verify/run_service_store.py` (EDIT: `publish_consumption`, `read_consumed_ids`, `read_consumption`, ledger code, layout docstring) | impure store | file-I/O (exclusive publish, directory read) | itself: `_write_manifest` `:537-568`, `publish_package` `:653-661`, `_records_in` `:433-448`, `read_journal` `:629-634` | exact |
| `src/hayes_verify/run_service_terminal.py` (EDIT: new SVC codes, `STATE_OF_CODE`, `CAUSED_CODES`) | pure core | transform | itself: hand-written `STATE_OF_CODE` (see 43-PATTERNS) | exact |
| `schemas/run_service_terminal_record.schema.json` (EDIT, [R44-01c]) | contract | closed `oneOf` | itself (2696 lines; edit by a scratchpad script, never by hand) | exact |
| `src/hayes_verify/run_service_entry.py` (EDIT: duplicate probe, resume, recovery, ledger write, `main` ledger read, replay class) | orchestrator | request-response + file-I/O | itself: `run()` `:636-800`, `_seal`, `replay`, `main` `:1000-1012` | exact |
| `tests/test_run_service_identity.py` (NEW) | test (unit + integration) | transform | `tests/test_run_service_request.py:735-762` + `tests/test_run_service_entry.py` helpers | role-match |
| `tests/test_run_service_consumption.py` (NEW) | test (builder + schema) | transform | `tests/test_run_service_chain.py:169-190` | exact |
| `tests/test_run_service_ledger.py` (NEW) | test (store, link walk, at-most-once) | file-I/O | `tests/test_run_service_store.py:1033-1075` + `tests/test_run_service_store_records.py:275-290` | exact |
| `tests/test_run_service_recovery.py` (NEW) | test (totality) | transform | `tests/test_run_service_lifecycle.py` (hand-written table, totality) | role-match |
| `tests/test_run_service_recovery_gates.py` (NEW) | test (gate, closure pin, planted impure) | static AST | `tests/test_run_service_terminal_gates.py` | exact |
| `tests/test_run_service_duplicate.py` (NEW) | test (integration, byte-identical store) | request-response + file-I/O | `tests/test_run_service_entry.py:609-657` (`test_a_second_seal_is_refused`) | exact |
| `tests/test_run_service_resume.py` (NEW) | test (integration, drift, load-bearing) | request-response + file-I/O | `tests/test_run_service_entry.py:1034-1093` | exact |
| `tests/test_run_service_crash_matrix.py` (NEW) | test (table-driven + completeness) | file-I/O + event-driven seam | `tests/test_run_service_entry.py:90-235` (MATRIX) + `:1115-1128` (BaseException) + `test_run_service_store_records.py:275-290` (seam wrapper) | exact per concern |
| `tests/test_run_service_entry.py` (EDIT: `:234-235`, `:645-646`, `:1073-1074`, MATRIX rows, `_drive`) | test | n/a | itself | exact |
| `tests/test_run_service_entry_gates.py` (EDIT, [R44-01b]) | test (gate) | static AST | itself: `:60-89`, `:380-392` | exact |
| `tests/test_run_service_command.py` (EDIT, `:717-767`) | test | request-response | itself | exact |
| `tests/test_run_service_terminal.py`, `tests/test_run_service_replay.py` (EDIT, [R44-01c, d]) | test | n/a | themselves | exact |
| `tests/test_demo1a_profile_boundaries.py` (EDIT: tripwire 58 to 59) | tripwire | n/a | itself: `:1112` paragraph, `:1144` set, `:1148`, `:1151` | exact |
| `tests/suite_shards.json`, `tests/suite_estimates.json` (EDIT, every plan) | governance data | n/a | themselves | exact |

---

## Pattern Assignments

### `src/hayes_verify/run_service_chain.py` (EDIT: consumption record builder and checker; pure, transform)

**Analog:** itself. Add at the end of the file or beside `manifest_for`. Chain closure stays `CHAIN_TOPS` (json, hashlib, re, `__future__`, typing, datetime via request).

**Constants pattern** (`run_service_chain.py:42-48`): kinds are `Final[str]`.
```python
MANIFEST_RECORD_KIND: Final[str] = "RUN_SERVICE_MANIFEST"
RUN_ID_PATTERN: Final[str] = "SVC-[0-9a-f]{64}"
```
Add `CONSUMPTION_RECORD_KIND: Final[str] = "RUN_SERVICE_CONSUMPTION_RECORD"` and `CONSUMPTION_FIELDS` (a frozenset of the six members, as `MANIFEST_FIELDS` at `:102-117`).

**Builder pattern** (`manifest_for`, `:174-212`): validate every input, raise `ValueError` on caller error, never return partial.
```python
if not _matches(request_contract.COMMIT_SHA_PATTERN, hayes_code_commit):
    raise ValueError("hayes_code_commit must be a 40-hex lowercase commit")
...
return {
    "record_kind": MANIFEST_RECORD_KIND,
    "run_id": request_contract.run_id_for(request),
    ...
}
```
Apply to `consumption_record_for(*, authorization_id, run_id, manifest_sha256, consumed_at_utc)`: `_matches(request_contract.AUTHORIZATION_ID_PATTERN, ...)`, `_matches(RUN_ID_PATTERN, ...)`, `_matches(request_contract.DIGEST_PATTERN, ...)`, `request_contract.is_utc_instant(consumed_at_utc)` (the same instant check `event_for` uses at `:241`).

**Total checker pattern** (`manifest_is_well_formed`, `:331-368`, and `manifest_document`, `:371-376`): never raises, `set(document) != FIELDS` first, then a chain of `and` conditions; `manifest_document` returns the dict only when the canonical bytes equal the input.
```python
if type(document) is not dict or set(document) != MANIFEST_FIELDS:
    return False
...
def manifest_document(data: object) -> dict | None:
    document = _canonical_document(data)
    if document is None or not manifest_is_well_formed(document):
        return None
    return document
```
Apply to `consumption_record_problems(record)` and `consumption_document(data)`. The name helper (`consumption_name(authorization_id)`) mirrors `event_name` (`:157`): validate the id by pattern and return `f"{authorization_id}.json"`. Do not use `str.replace`, `.remove`, `.truncate` (store AST gate matches by call name).

---

### `schemas/run_service_consumption_record.schema.json` (NEW, contract)

**Analog:** `schemas/run_service_manifest.schema.json` (lines 1-40 read). Copy the head shape:
```json
{
  "$comment": "Closed record (D42-10, D41-14); written once on acceptance (D42-18).",
  "$id": "https://hayes-verify.local/schemas/run_service_manifest.schema.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "commit_sha": {
      "description": "The full 40-hex commit of the target.",
      "maxLength": 40, "minLength": 40,
      "pattern": "^[0-9a-f]{40}$", "type": "string"
    },
```
Rules: `additionalProperties: false`; every string has `pattern` plus `minLength`/`maxLength` (or `const`/`enum`); sorted keys, canonical text equals the file; `$id` `https://hayes-verify.local/schemas/run_service_consumption_record.schema.json` (no `result`/`evidence`); `record_kind` as `const`. Six members only (D44-04). Never store the authorization body.

**Test for it** (copy shape from `tests/test_run_service_chain.py:169-186`, put in the NEW `tests/test_run_service_consumption.py`; do not edit `SCHEMA_STEMS`):
```python
assert open_object_problems(schema) == []
assert unconstrained_string_pointers(schema) == []
assert name_shape_problems(schema) == []
assert discovery_id_problems(schema) == []
assert text == schema_canonical_text(schema)
assert schema["$id"] == f"https://hayes-verify.local/schemas/{stem}.schema.json"
assert "result" not in schema["$id"]
assert "evidence" not in schema["$id"]
Draft202012Validator.check_schema(schema)
```
Also assert builder-versus-schema agreement (mutation list, as `tests/test_run_service_terminal.py` does for its 46 mutations).

---

### `src/hayes_verify/run_service_store.py` (EDIT: ledger publish and read; impure, file-I/O)

**Analog:** itself. **Pitfall 1 (hard constraint):** `tests/test_run_service_entry_gates.py:116-118` pins store line numbers 167 (`realpath`), 200 and 317 (`.absolute()`). Put every constant, tuple, code and function **below line 317, at the end of the file** under a new banner. The layout-docstring edit (`:7-14`) must be line-neutral: merge the `package.json` and `terminal.json` bullets (`:11-12`) onto one line, then add `consumed/`.

**Publish pattern** (`_write_manifest`, `:537-568`): validate, `_require_root`, link-free check, mkdir, link-free check again, `_publish_exclusive`.
```python
root = _require_root(store_root, repository_root)
...
_require_link_free(root, events_directory, manifest_path)
try:
    events_directory.mkdir(parents=True, exist_ok=True)
except OSError as exc:
    raise _write_failed("create the run directory", exc) from exc
_require_link_free(root, events_directory, manifest_path)
_publish_exclusive(data, record_path=manifest_path)
```
Apply to `publish_consumption(data, *, authorization_id, store_root, repository_root)`:
1. `re.fullmatch(request_contract.AUTHORIZATION_ID_PATTERN, authorization_id)` else `ValueError` before any path is built (shape of `_run_directory`, `:417-421`). The store's imports are closed (`STORE_TOPS`), so check how the module already reaches the pattern (it uses `chain.RUN_ID_PATTERN` with `re`); do not add an import without checking `test_run_service_store_gates.py:69-89`.
2. `type(data) is not bytes` raises `TypeError` (as `_publish_run_file`, `:640-641`).
3. `consumed_dir.mkdir(exist_ok=True)` between two `_require_link_free` calls.
4. `_publish_exclusive(data, record_path=consumed_dir / f"{id}.json")`. A second publish of the same id raises `StoreRefusedError(STORE_RECORD_EXISTS)` from `os.link` (`:403-405`) whichever `run_id` is in the data. No existence pre-check (R42-01).

**`_publish_exclusive`** (`:383-409`) is the only write primitive. It must not be copied; call it through the module-global name so `monkeypatch.setattr(store, "_publish_exclusive", wrapper)` observes it (this is what makes the crash seam work with no source change):
```python
def _publish_exclusive(data: bytes, *, record_path: Path) -> None:
    """Publish `data` at `record_path`, which must not exist. The link is the enforcement."""
    ...
        try:
            os.link(tmp_name, record_path)
        except FileExistsError as exc:
            raise StoreRefusedError(STORE_RECORD_EXISTS, detail=record_path.name) from exc
    finally:
        _remove_temporary(tmp_name)
```

**Read pattern** (`read_journal`, `:629-634`, and `_records_in`, `:433-448`):
```python
def read_journal(*, store_root: Path, repository_root: Path) -> tuple[tuple[str, bytes], ...]:
    root = _require_root(store_root, repository_root)
    return _records_in(
        root / JOURNAL_DIRECTORY_NAME, store_root=root, code=STORE_JOURNAL_NOT_INTACT
    )
```
Apply to `read_consumed_ids(*, store_root, repository_root) -> frozenset[str]`: `_records_in(root / "consumed", store_root=root, code=STORE_LEDGER_NOT_INTACT)`; for every `(name, data)` require the name to be `<id>.json` with the id matching the pattern and `chain.consumption_document(data)` passing with `authorization_id == stem`; anything else raises, never skipped (D44-03). `_records_in` already returns `()` for an absent directory without creating it, and `_is_record_name` (`:424-425`) ignores `.record-*.tmp` residue. Add `read_consumption(*, authorization_id, store_root, repository_root) -> bytes | None` for the "this run or another run" classification (Pitfall 5).

**Code pattern**: the new ledger code goes in its own tuple, **not** in `WRITE_REFUSAL_CODES` (`tests/test_run_service_store.py:51-60` and `:476-484` pin 8 write codes and 13 in total):
```python
STORE_LOG_NOT_INTACT: Final[str] = "STORE_LOG_NOT_INTACT"
...
JOURNAL_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _name in _JOURNAL_CHECKS)
```
Recommended names: `STORE_LEDGER_NOT_INTACT`, `LEDGER_REFUSAL_CODES = (STORE_LEDGER_NOT_INTACT,)`. The entry's `_STORE_CODES` spreads the tuple explicitly.

**Gates the new store code must satisfy** (`tests/test_run_service_store_gates.py`): no `replace`, `remove`, `rename`, `truncate`, write-mode `open` (`BANNED_CALLS` `:90`, `record_mutation_problems` `:900`, `test_the_store_offers_no_delete_and_no_overwrite` `:1596`); one `unlink`, one `_remove_temporary` caller; module-level imports only. Avoid `resolve`, `absolute`, `abspath`, `realpath`, `home`, `cwd`, `getcwd` as names (`LOCATION_NAMES`). `is_absolute` is allowed.

---

### `src/hayes_verify/run_service_recovery.py` (NEW, pure, transform)

**Analogs:** `src/hayes_verify/run_service_lifecycle.py:43-60` for the hand-written table ("a generated table would let the totality test pass vacuously against its own generator"), and `run_service_terminal.py` for the pure-module contract.

**Proposed closure** (RESEARCH item 7): `RECOVERY_TOPS = {"__future__", "typing", "hayes_verify"}`, `RECOVERY_FIRST_PARTY = {"hayes_verify.run_service_lifecycle"}`. No `json`, `hashlib`, `re`: input is primitives, drift compare is dict equality.

**Constants** (43-PATTERNS code-table style): each action is a `Final[str]` equal to its name, in a hand-written literal table, no loop or comprehension.
```python
from __future__ import annotations

from typing import Final

from hayes_verify import run_service_lifecycle as lifecycle
```
Actions (planner names them): `START_FRESH`, `RESUME`, `SEAL_BLOCKED_SPENT`, `SEAL_FAILED_INTERRUPTED`, `VERIFY_PACKAGE_THEN_SEAL`, `FINISH_SEAL`, `RETURN_DUPLICATE`, `REFUSE_NOT_INTACT`. Per RESEARCH Pattern 4 the input is a closed dict (manifest present, chain intact, last state, ledger `absent|this_run|other_run`, package present, terminal present, final event last). **[R44-08]** a CONSUMED-or-later unsealed run with ledger `absent` is `SEAL_FAILED_INTERRUPTED`. No names containing `now`, `today`, `time`, `utcnow` (`clock_reads` flags any call). Never name a function `open`, never call `print` or `re.compile` (`FORBIDDEN_CALLS` `tests/test_aa4_launcher_purity.py:51-63`).

Do not spell `applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence` (DEMO-0 discovery tokens, `tests/test_demo2_layer_confinement.py:55-61`). Do not assign an outcome (`CONTROL_OUTCOMES` tokens) and avoid success-shaped words (`is_success_shaped`, `demo1a_contracts.py:321-325`).

**Totality test** (`tests/test_run_service_recovery.py`): enumerate the full product of input domains (about 960), assert each returns one of the eight actions and never raises, and assert the hand-written lawful rows return the table's action (see lifecycle test as the shape).

**Tripwire commit** (same commit as the module): see the tripwire section below.

---

### `src/hayes_verify/run_service_terminal.py` and terminal schema (EDIT, [R44-01c], [R44-04])

New codes (measured safe set, RESEARCH § Naming): `SVC_RESUME_INPUT_CHANGED` (BLOCKED, with `cause_code`), `SVC_RESUME_AUTHORIZATION_REFUSED` (BLOCKED, with `cause_code` = stage-3 code), `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` (FAILED). **Do not** put `SVC_AUTHORIZATION_EXPIRED` or `SVC_AUTHORIZATION_ALREADY_CONSUMED` in `STATE_OF_CODE` [R44-04]. Pattern (hand-written, `Final[str]` equal to its name, every code passes `REASON_CODE_PATTERN` `SVC_[A-Z0-9_]{1,60}`):
```python
SVC_PACKAGE_PUBLISH_REFUSED: Final[str] = "SVC_PACKAGE_PUBLISH_REFUSED"
STATE_OF_CODE: Final[dict[str, str]] = {
    SVC_APPLICABILITY_NOT_BOUND: lifecycle.BLOCKED,
    ...
    SVC_RUN_RAISED_UNEXPECTEDLY: lifecycle.FAILED,
}
```
`CAUSED_CODES` (at `run_service_terminal.py:93-95`) gains the two BLOCKED resume codes; the schema's BLOCKED branch `cause_code: {"type": "null"}` must become a pattern-constrained string for those codes only. Drift cause codes are the upper-cased manifest field names (`REQUEST_DIGEST` ... `FIXTURE_CORPUS_SHA256`), all matching `CAUSE_CODE_PATTERN` `[A-Z][A-Z0-9_]{2,63}`. `LEDGER_LIMITATION` (`:135-139`) and its three schema consts and the golden stay byte-unchanged [R44-02].

**Schema edit (Pitfall 7):** the root and each of the 21 rows per branch carry the reason enum. Write a throwaway script in the scratchpad that loads the JSON, updates the enums and the BLOCKED `cause_code`, and rewrites with `canonical_text`. Then run all of `tests/test_run_service_terminal.py` (67 object nodes, canonical text equality, 46-mutation agreement).

**Entry-side coupling (Pitfall 2):** `tests/test_run_service_entry.py:234` asserts `{row[3] for row in STOPPED} == set(terminal.STATE_OF_CODE)` at import time and `:235` pins `(17, 11, 6)`. Adding any key makes the whole file fail collection. The plan that adds the codes also adds MATRIX rows and updates `:235` in the same commit. MATRIX row shape (`tests/test_run_service_entry.py:121-129`):
```python
(
    "failed_package_publish_refused",
    "RUN_OPENED",
    "FAILED",
    "SVC_PACKAGE_PUBLISH_REFUSED",
    "STORE_RECORD_EXISTS",
    "EVALUATING",
    31,
),
```
(name, submission, terminal_state, reason_code, cause_code, stopped_at, exit code). Extend `_drive` (`:377`) additively with a driver per new row.

---

### `src/hayes_verify/run_service_entry.py` (EDIT: wiring; impure, request-response)

**Analog:** itself. `run()` at `:636-800` (the CONTEXT's `:789` `except Exception` is at about `:786`; re-grep, do not trust a stored number).

**Constraints that dictate the shape:**
- **One `except Exception` only.** `tests/test_run_service_entry_gates.py:541-550` pins `handler_profile(ENTRY) == {"exception": 1, "base": 0, "bare": 0}`. Refactor `run()` so the fresh path and RESUME call one shared tail function. Do not add a second handler.
- Seams are looked up through `globals()["_name"](...)` at call time so tests can rebind them. Copy this call style for `_acquire_document`, `_rebuild_document` [R44-05] and any new seam.
- Every `terminal.SVC_*` stop code the entry references must be in `STATE_OF_CODE`, and the entry must reference them all (`test_run_service_entry_gates.py:552-556`). Reference the new codes as `terminal.<CODE>`.
- Importing `run_service_recovery` changes the closure from 16 to 17 [R44-01b].

**Fresh-path excerpt to preserve** (`run()` `:653-700`): instant check, then `_acceptance_digest`, then pre-run applicability refusal, then `submit_request`:
```python
if not request_contract.is_utc_instant(now):
    raise ValueError(f"{request_contract.SVC_CLOCK_INSTANT_INVALID}: now is not a Z instant")
digest = globals()["_acceptance_digest"](fixture_directory)
if digest is None:
    return _envelope(reason_code=terminal.SVC_FIXTURE_MANIFEST_UNREADABLE)
code = globals()["_pre_run_applicability_refusal"](...)
if code is not None:
    return _envelope(reason_code=code)
try:
    submission, name = store.submit_request(...)
except store.StoreRefusedError as exc:
    return _envelope(reason_code=exc.code)
```
**Duplicate probe goes after the instant check and before `_acceptance_digest`** (RESEARCH Pattern 2: tests count calls of the `_fixture_manifest` seam via `_first_call_then`, `tests/test_run_service_entry.py:339`). Only run it when `request_contract.check_request(request) is None`, take `run_id_for(request)`, and probe with `store.read_run(...)`: `STORE_RUN_ABSENT` means fresh path.

**Ledger write** goes after the input checks and before the CONSUMED append, inside the existing `try`:
```python
        if code is not None:
            return globals()["_seal"](... terminal_state=lifecycle.BLOCKED, reason_code=code, ...)
        # NEW (D44-02): store.publish_consumption(chain.record_bytes(chain.consumption_record_for(...)), authorization_id=request["run_authorization_id"], **roots)
        store.append_event(
            run_id=run_id, entered_state=lifecycle.CONSUMED, entered_at_utc=now, **roots
        )
```
Placing it after the input checks keeps `test_an_exception_before_consumption_is_not_caught` (`:1096`) byte-valid. **[R44-06]** catch exactly `StoreRefusedError(STORE_RECORD_EXISTS)` at the ledger step, read the record, and if it names another run seal BLOCKED with `SVC_RESUME_AUTHORIZATION_REFUSED` and cause `SVC_AUTHORIZATION_ALREADY_CONSUMED`.

**Acquisition seam** (current `:734`):
```python
document = fixture_run.build_document(
    fixture_directory=fixture_directory,
    applicability_records=applicability_records,
    repository_root=repository_root,
)
```
becomes `globals()["_acquire_document"](...)` (counted). The D44-14 rebuild uses `globals()["_rebuild_document"](...)` (uncounted). Both call `fixture_run.build_document` through the module attribute so existing rebinding tests (`tests/test_run_service_entry.py:425-435`, `:823`) keep working.

**BaseException precedent in the entry**: the entry deliberately does not catch `BaseException` (`test_a_base_exception_after_consumption_is_not_caught`, `tests/test_run_service_entry.py:1115-1128`). The crash test exception `SimulatedCrash(BaseException)` relies on this.

**Finish-the-seal** (RESEARCH Pattern 4): the final event must carry `entered_at_utc == record["sealed_at_utc"]` and `reason_code == record["reason_code"]`, or `seal_problems` reports `TERMINAL_INSTANT_MISMATCH` / `TERMINAL_REASON_MISMATCH`. Use `store.append_event(..., entered_state=record["terminal_state"], terminal_record_sha256=sha256(terminal bytes), reason_code=record["reason_code"])`.

**`main()`** (`:1000-1012`): replace `consumed_ids=frozenset()` with `store.read_consumed_ids(store_root=..., repository_root=...)`; a `StoreRefusedError` becomes an envelope with exit 33. **[R44-10]** do not reorder the exit-34 check.

**`replay`** [R44-01d]: add the new BLOCKED resume codes to the "no input reproduces" class beside `SVC_PACKAGE_PUBLISH_REFUSED`, with one replay test per new code. Pattern: the existing `derived is None` handling at about `:927-946`.

---

### `tests/test_run_service_crash_matrix.py` (NEW, table-driven integration, event-driven seam)

**Analogs:** `tests/test_run_service_entry.py:90-235` (MATRIX table plus import-time asserts plus `_drive_all`), `:1115-1128` (BaseException leaves the run unsealed), `tests/test_run_service_store_records.py:275-290` (wrapping `_publish_exclusive`).

**Seam wrapper precedent** (`tests/test_run_service_store_records.py:275-290`):
```python
def test_the_records_are_published_in_the_ruled_order(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root = _store(tmp_path)
    recorded: list[str] = []
    original = store._publish_exclusive

    def recording(data: bytes, *, record_path: Path) -> None:
        recorded.append(record_path.name)
        return original(data, record_path=record_path)

    monkeypatch.setattr(store, "_publish_exclusive", recording)
    _accept(store_root, repository_root)
    monkeypatch.undo()
    assert recorded == [ "manifest.json", "0001-RECEIVED.json", ... ]
```
Extend with a crash (RESEARCH Pattern 5; `SimulatedCrash` is a test-only `BaseException` subclass). The "before" side must not call the real function, because the real `finally: _remove_temporary(tmp_name)` (`:408-409`) would delete the temp (Pitfall 3). Fabricate residue named like `.record-crashN.tmp` (prefix `_TEMPORARY_PREFIX = ".record-"`, suffix `.tmp`, `:125-126`) then raise. The "after" side calls the real function and then raises.

**Fixtures to import, never copy:** `_case`, `_run`, `_listing`, `_files_under`, `_sealed_state`, `_checker`, `_only_run_id` from `tests/test_run_service_entry.py` (`:251-340`). A second invocation is `_run(store_root, repository_root, now=LATER)` with the same inputs. Use `monkeypatch.setattr(...)` calls and `monkeypatch.undo()` where existing tests already do (`:601`, `:1081`); restore by re-`setattr` of the original otherwise.

**Mandatory trap (Phase 37 shard-2 sweep):** never write `with ... as monkeypatch:`; never rebind the names `monkeypatch` or `inspect` except as a test parameter (rule (u), `tests/test_demo1b_consumption_record.py`). Use the fixture parameter form `monkeypatch: pytest.MonkeyPatch` as in every excerpt above. Do not spell the contiguous fragments `CONSUMPTION` + `.json`, `AUDIT` + `.md` or `demo1b-` + `riskmvp-` in any test.

**Row shape:** index, boundary name, side (`before`/`after`), expected residue (a `_listing`-derived list of names), next-invocation action, acquisitions this/total, ledger records at end, terminal state, exit code. Counting stand-in at `entry._acquire_document` counts calls and delegates to `fixture_run.build_document`; every row asserts at most one acquisition in total and zero once the run is consumed.

**Import-time total-count assert pattern** (copy from `tests/test_run_service_entry.py:234-235`, but note Pitfall 2: this causes a collection failure if the table and the contract diverge, so keep it in a test function here):
```python
assert {row[3] for row in STOPPED} == set(terminal.STATE_OF_CODE)
assert (len(MATRIX), len(POST_ACCEPTANCE), len(PRE_RUN)) == (17, 11, 6)
```

**Completeness test** (SC5, D44-15, [R44-07]): run one clean SEALED `run()` through a recording wrapper; assert `len(names) == 11`; require the row key set `== {(i, name, side) for i, name in enumerate(names, 1) for side in ("before","after")}` plus the two journal rows from a refused-request run. Two in-memory controls, each a named test: dropping a row fails the assertion, and a planted extra publish fails it. Never disarm on disk.

**Named tests that the threat model cites** (CLAUDE.md rule): `test_every_write_boundary_has_two_rows`, `test_crash_matrix_rows`, `test_the_completeness_check_fires_when_a_row_is_dropped`, `test_the_completeness_check_fires_when_a_publish_is_added`, `test_a_stray_temp_is_ignored_and_never_deleted`, `test_finish_and_verify_paths_publish_only_missing_files`, `test_the_refusal_journal_boundary_rows`. The T-43-12 and T-43-52 rows cite `test_crash_matrix_rows` plus the three Phase 43 tests that stay byte-unchanged (`:1096`, `:1131`, `:1155`).

---

### `tests/test_run_service_duplicate.py` (NEW) and `tests/test_run_service_resume.py` (NEW)

**Analog:** `tests/test_run_service_entry.py:609-657` for the byte-identical store assertion, and `:1034-1093` for the in-memory disarm legs.

**Byte-identical store pattern** (`test_a_second_seal_is_refused`, `:643-651`, edited per D44-17 site 1):
```python
before = _listing(store_root)
...
again = _run(store_root, repository_root)
assert again["reason_code"] == "STORE_RECORD_EXISTS"      # D44-17: re-pointed to RUN_EXISTS / exit 0
assert entry.exit_code_of(again) == 33
assert _listing(store_root) == before
assert _sealed_state(store_root, repository_root, run_id)["terminal"] == state["terminal"]
```
`_listing` records `(relative path, size)` only, so for SC2 also compare bytes and, per A5, assert zero `_publish_exclusive` calls with the recording wrapper. `_snapshot` (`:326`) adds `mtime_ns` and is the stronger check.

**The two D44-17 edits** (do both additively and cite D44-17 and R44-01 in the plan):
- `:645-646` becomes the duplicate envelope: submission token (recommended `RUN_EXISTS`), `terminal_state == "SEALED"`, `terminal_record_sha256 == TERMINAL_SHA256`, exit 0.
- `:1073-1074` (`occupied`) becomes the duplicate of the BLOCKED run: token `RUN_EXISTS`, `terminal_state == "BLOCKED"`, exit 30.

**In-memory disarm / load-bearing pattern** (`:1034-1093`). Disarm by `monkeypatch.setattr(entry, "_pre_run_applicability_refusal", lambda *_a, **_k: None)`, show the failure reappears, `monkeypatch.undo()`, show it is refused again. Copy this for `test_the_duplicate_check_is_load_bearing`, `test_the_drift_check_is_load_bearing`, and per-code load-bearing tests named `test_<rule>_is_load_bearing`. Per project memory, disarm legs live in memory only (never on disk).

**Planted drift (SC4)** (RESEARCH § Code Examples): parametrize over the ten manifest bindings; crash after publish 8, rerun with one changed input, assert `BLOCKED`, `SVC_RESUME_INPUT_CHANGED`, `cause_code == binding.upper()` and an empty `consumed/`.

---

### `tests/test_run_service_ledger.py` (NEW, file-I/O)

**Analog:** `tests/test_run_service_store.py:1033-1075` for the CR42-01 link walk, and `tests/test_run_service_store_records.py` for the roots helper.

**Link-below-root pattern** (`:1037`, `:1040-1062`):
```python
BELOW_ROOT_COMPONENTS: Final[tuple[str, ...]] = ("runs", "run", "events", "journal")

def _target_snapshot(root: Path) -> list[tuple[str, bytes | None]]: ...
def _planted_link_store(tmp_path: Path, component: str) -> tuple[Path, Path, str, Path]: ...
```
A NEW file adds the `consumed` component and reuses these helpers by import; do **not** edit the `BELOW_ROOT_COMPONENTS` tuple (it would be a pin edit outside the authorized sets). Junctions are created with `_winapi.CreateJunction` and cleaned with `os.rmdir`; follow the existing teardown registration.

Named tests: `test_a_second_consumption_of_one_authorization_is_refused_whichever_run_attempts_it`, `test_a_planted_authorization_id_is_refused_before_any_path_is_built` (ids `..\x`, `RSA-a`, over-long, trailing dot), `test_a_link_at_consumed_is_refused_on_every_path`, `test_the_consumed_link_check_is_load_bearing`, `test_a_malformed_or_mismatched_ledger_file_is_refused_never_skipped`, `test_read_consumed_ids_creates_nothing_when_absent`.

---

### `tests/test_run_service_recovery_gates.py` (NEW, static AST gate)

**Analog:** `tests/test_run_service_terminal_gates.py` (read in full above). Copy the whole structure and change the constants:
```python
from test_demo2_layer_confinement import DISCOVERY_TOKENS, network_reach_problems
from test_run_service_authorization import clock_reads
from test_run_service_chain_gates import CHAIN_TOPS, closure_problems, first_party_imports
from test_run_service_gates import discovery_token_hits, outcome_token_hits, service_modules
from test_run_service_store_gates import BANNED_CALLS, environment_reads

RECOVERY_MODULE = SRC / "run_service_recovery.py"
RECOVERY_MODULE_NAME = "hayes_verify.run_service_recovery"
RECOVERY_TOPS: Final[frozenset[str]] = frozenset({"__future__", "typing", "hayes_verify"})
RECOVERY_FIRST_PARTY: Final[frozenset[str]] = frozenset({"hayes_verify.run_service_lifecycle"})
_OPEN: Final[str] = "op" + "en"
```
**Planted impure negative control (D43-15 shape)** (`test_run_service_terminal_gates.py:112-140`): plants are built under `tmp_path` from the module's own import lines plus one extra item, assembled from fragments so the file is never its own offender:
```python
_IMPURE_PLANTS: Final[tuple[tuple[str, str, list[str]], ...]] = (
    ("adds_os", "im" + "port " + "o" + "s\n", ["extra imports: ['os']"]),
    ("adds_socket", "im" + "port " + "sock" + "et\n", ["extra imports: ['sock" + "et']"]),
    ("calls_open", "x = " + _OPEN + "('f')\n", ["dynamic/IO call sites: ['" + _OPEN + "']"]),
)

def test_the_exact_set_check_fires_on_planted_impure_modules(tmp_path: Path) -> None:
    assert closure_problems(RECOVERY_MODULE, RECOVERY_MODULE_NAME, RECOVERY_TOPS) == []
    for name, extra, expected in _IMPURE_PLANTS:
        path, module_name = _plant(tmp_path, name, extra)
        assert closure_problems(path, module_name, RECOVERY_TOPS) == expected, name
```
Add an `adds_chain`/`adds_json` plant (the recovery module must not gain `chain`, `json`, `hashlib`, `re`). Keep `test_the_helpers_are_imported_not_copied` (`def_keyword = "def" + " "`; every helper's `__module__` asserted). Named tests cited by the threat model: `test_the_recovery_closure_is_exactly_the_declared_set`, `test_the_exact_set_check_fires_on_planted_impure_modules`, network, clock, env, discovery-token, outcome-token and `_writing_calls` sweeps.

---

### `tests/test_demo1a_profile_boundaries.py` (EDIT: tripwire 58 to 59)

**Analog:** itself, lines `1112`, `1144`, `1148`, `1151`. Excerpt (`:1141-1153`):
```python
            "run_service_terminal.py",
            "run_service_entry.py",
        }
    )
    assert globbed <= all_source
    assert len(outside) == 58
    assert "demo1b_contracts.py" in outside
    assert new_since_phase_23 <= outside
    assert len(outside - new_since_phase_23) == 35
```
Edit rule (D44-18, following D42-09, D43-15 and P41-01), all in the **module's commit**: add `"run_service_recovery.py",` after `"run_service_entry.py",`; `58` to `59`; `35` unchanged; add one docstring paragraph in the style of the Phase 43 paragraph at `:1112` ("Phase 43 (D43-15, developer selection 2026-10-20, ...") citing D44-18 and the 2026-10-24 selection. The module must not assign an outcome (`test_the_outside_glob_routing_exemptions_are_the_measured_set`, `:1047`) and must not spell profile-consumer names (`_profile_consumption_arms`, `:842`).

Also after adding the module run every `tests/test_demo0_*.py` (a new src module can reclassify a discovery component), in the background.

---

### `tests/suite_shards.json` and `tests/suite_estimates.json` (EDIT, every plan)

**Analog:** themselves. Shard-6 `files` is a sorted list (`suite_shards.json:286-312`), for example:
```json
        "tests/test_run_service_chain_gates.py",
        "tests/test_run_service_command.py",
        "tests/test_run_service_entry.py",
        "tests/test_run_service_entry_gates.py",
```
Insert each new test file in sorted position (`test_run_service_consumption.py`, `_crash_matrix.py`, `_duplicate.py`, `_identity.py`, `_ledger.py`, `_recovery.py`, `_recovery_gates.py`, `_resume.py`). Estimates entry shape (`suite_estimates.json:35-39`):
```json
    {
      "path": "tests/test_run_service_entry.py",
      "seconds": 30.98,
      "summary_line": "37 passed in 30.98s"
    },
```
Rule (`tests/test_suite_shard_six_tools.py:186`): seconds of the file's own single-file run with its summary line. Phase 43's precedent (commit `819efe0d1e`): add new files, refresh every existing file whose count or time changed, leave shard-6 `collected` (1735) and `seconds` (2923.06) unchanged. Phase 45 re-measures. Every plan edits both files, so plans run in strictly sequential waves with one pytest process at a time.

---

## Shared Patterns

### In-memory disarm (`test_<rule>_is_load_bearing`)
**Source:** `tests/test_run_service_entry.py:1034-1093` (legs: refuse, retry, disarm in memory, undo, restore).
**Apply to:** every new code or check (ledger link check, drift check, duplicate check, completeness check, recovery table rows).
Disarm by `monkeypatch.setattr(module, "_seam", lambda ...: None)` on a seam that is looked up through `globals()`, show the failure reappears, then `monkeypatch.undo()` and show it is refused again. Per project memory: classifier denies on-disk disarm legs; the in-memory form is the developer-confirmed substitute. Never `with ... as monkeypatch:`.

### `globals()` seam rebinding
**Source:** `src/hayes_verify/run_service_entry.py:655-668` (`globals()["_acceptance_digest"](fixture_directory)`, `globals()["_pre_run_applicability_refusal"](...)`, `globals()["_seal"](...)`) and tests at `tests/test_run_service_entry.py:425-435`.
**Apply to:** `_acquire_document`, `_rebuild_document`, and every new entry seam. The store has no `globals()` lookup; its seam is the plain module-global `_publish_exclusive`, observed by `monkeypatch.setattr(store, "_publish_exclusive", wrapper)` (`tests/test_run_service_store_records.py:275-290`).

### First-match ordered refusal chains
**Source:** `run_service_store.py:101-112` (`_APPEND_CHECKS`, `_JOURNAL_CHECKS` as tuples of `(code, name)`) and `_first_refusal` (`:323`).
**Apply to:** the recovery table's refusal ordering and the resume check order [R44-09]. Each code has exactly one load-bearing leg.

### Closed-schema checks
**Source:** `tests/test_run_service_chain.py:169-186` (helpers from `tests/demo3_schema_checks.py`).
**Apply to:** the consumption schema and any edit to the terminal schema.

### Error handling and exit codes
**Source:** `exit_code_of` (`run_service_entry.py:803-825`, maps by `terminal_state` first), `_envelope(...)`, `_STORE_CODES`. The D43-17 table is unchanged [D44-19]: 0 / 30 (BLOCKED, incl. drift) / 31 (FAILED, incl. interrupted) / 32 / 33 / 34 / 35.
**Apply to:** the duplicate envelope (original outcome's code, new submission token), ledger refusals (33), `STORE_LOG_NOT_INTACT` on a tampered duplicate (33).

### Threat-model rule (CLAUDE.md)
Every `mitigate` row names an executable check created by a task in the same plan. Seeds: `44-RESEARCH.md` § Threat Seeds T-44-01..T-44-21, adjusted by the rulings (T-44-15 `accept` per R44-02; T-44-17 `mitigate` via two journal rows per R44-07; T-44-16 `accept` for the in-process crash fidelity limit).

### Interpreter and protected worktree
`./.venv/Scripts/python.exe` only. No `git clean/reset/stash/checkout --`, no repo-wide ruff, no `--fix`. `.gitignore`, `CLAUDE.md` and `tests/demo3_run_request_draft.py` are not Phase 44's to edit. `pyproject.toml` stays byte-unchanged (`git diff --quiet -- pyproject.toml` exits 0).

---

## No Analog Found

None. Weaker role-matches (planner should lean on RESEARCH.md for the exact shape):

| File | Role | Data Flow | Reason |
|------|------|-----------|--------|
| `src/hayes_verify/run_service_recovery.py` decision table | pure core | transform | No existing total decision function over an on-disk-state dict. Use `run_service_lifecycle.py` for the hand-written-table style and RESEARCH § Pattern 4 for the rows. |
| `SimulatedCrash(BaseException)` plus fabricated temp residue | test seam | event-driven | Only an in-test `KeyboardInterrupt` precedent (`tests/test_run_service_entry.py:1115-1128`) and a recording wrapper (`test_run_service_store_records.py:275-290`) exist; the combined crash wrapper in RESEARCH § Pattern 5 is new. |
| Counting acquisition stand-in | test seam | request-response | Rebinding of `fixture_run.build_document` exists (`:425-435`) but no counter; wrap and delegate. |

## Pinned sites to edit (authorized) versus keep byte-unchanged

| Site | Status |
|---|---|
| `tests/test_run_service_entry.py:645-646`, `:1073-1074` | edit (D44-17) |
| `tests/test_run_service_command.py:717` `test_the_command_passes_an_empty_consumed_set` (asserts `:738-739`, `:752`) | replace by a test that the command reads the ledger (D44-17); the `:762` other-commit leg still holds |
| `tests/test_run_service_entry.py:234-235` | edit (R44-01a) |
| `tests/test_run_service_entry_gates.py:60-89`, `:389` `len(closure) == 16` | edit (R44-01b) |
| terminal schema enums, BLOCKED `cause_code`, `CAUSED_CODES`; `tests/test_run_service_terminal.py:443-470` code-table counts | edit (R44-01c, D44-19) |
| `replay` class and `tests/test_run_service_replay.py` | edit (R44-01d) |
| `tests/test_demo1a_profile_boundaries.py:1148` | edit (D44-18) |
| `tests/test_run_service_entry.py:1096`, `:1131`, `:1155` (T-43-12/52) | byte-unchanged |
| `tests/test_run_service_terminal.py:460-463` disjointness | byte-unchanged [R44-04] |
| `LEDGER_LIMITATION`, its three schema consts, golden, `TERMINAL_SHA256` digests | byte-unchanged [R44-02] |
| `tests/test_run_service_entry_gates.py:116-118` store line numbers 167/200/317 | do not move: store additions below line 317 |
| `tests/test_run_service_entry_gates.py:541-550` one `except Exception` | do not violate |
| `tests/test_run_service_store.py:51-60`, `:476-484` (8 write codes, 13 total) | new ledger code in its own tuple |
| `tests/test_run_service_pins.py`, `tests/test_demo1b_run.py:292` | unchanged |

## Metadata

**Analog search scope:** `src/hayes_verify/run_service_*.py`, `schemas/run_service_*.schema.json`, `tests/test_run_service_*.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/suite_shards.json`, `tests/suite_estimates.json`, and the Phase 43 PATTERNS format precedent.
**Files scanned:** about 20 read or excerpted; line numbers verified by grep at HEAD `369154ae51`. The CONTEXT/RESEARCH line number for the entry's `except Exception` (`:789`) was not re-verified; the planner re-greps before pinning.
**Pattern extraction date:** 2026-10-24
