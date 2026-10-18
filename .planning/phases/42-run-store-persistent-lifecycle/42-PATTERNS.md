# Phase 42: Run Store & Persistent Lifecycle - Pattern Map

**Mapped:** 2026-10-18
**Files analyzed:** 12 (2 new src modules, 3 new schemas, 4 new test files, 3 ruled edits to existing files)
**Analogs found:** 12 / 12 (every file has an in-tree analog; the scratch prototypes are cited as reference shapes only)

Binding inputs: D42-01..20 (`42-CONTEXT.md`), R42-01..05 (`42-RULINGS-RESEARCH.md`), `42-RESEARCH.md`.
Rulings that change what a pattern says are flagged **[R42-0x]** inline.

Prototype root (reference shapes, NOT tree analogs, never copied verbatim without the gates):
`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\5f8d684a-bd92-459a-bd20-1c7ba785ea51\scratchpad\proto\`
(`src/hayes_verify/run_service_chain.py` 207 lines, `src/hayes_verify/run_service_store.py` 203 lines,
`schemas/run_service_{manifest,event,journal_entry}.schema.json`, `tests/test_run_service_store.py` 87 lines).
The prototypes do NOT contain `verify_journal`, the accept/journal/append store functions, the R42-01 single
unlink gate, or a module docstring; those are still to be written.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/run_service_chain.py` (NEW) | pure core / builder + verifier | transform (dict -> canonical bytes -> digest; bytes -> findings) | `src/hayes_verify/run_service_request.py` (+ `run_service_lifecycle.py`) | exact (same family, same purity contract) |
| `src/hayes_verify/run_service_store.py` (NEW) | impure store / persistence | file-I/O (exclusive create, read-back) + refusal chain | `src/hayes_verify/demo3_fixture_run.py:77-88, 568-705` (root refusals) + `src/hayes_verify/demo1b_run.py:252-294` / `demo1a_assessment_package_writer.py:132-162, 280-374` (atomic publish) | exact per concern (copied, never imported: D42-03, D42-06) |
| `schemas/run_service_manifest.schema.json` (NEW) | contract | n/a (closed record) | `schemas/run_service_authorization.schema.json` | exact |
| `schemas/run_service_event.schema.json` (NEW) | contract | n/a (closed `oneOf` of 3 variants) | `schemas/run_service_authorization.schema.json` + prototype `proto/schemas/run_service_event.schema.json` | role-match (no in-tree `oneOf` run_service schema yet) |
| `schemas/run_service_journal_entry.schema.json` (NEW) | contract | n/a (closed record, one nullable) | `schemas/run_service_authorization.schema.json` | exact |
| `tests/test_run_service_chain.py` (NEW) | test (unit + schema agreement) | transform | `tests/test_run_service_authorization.py` | exact |
| `tests/test_run_service_chain_gates.py` (NEW) | test (gate) | static AST | `tests/test_run_service_request_gates.py` + `tests/test_run_service_gates.py` | exact |
| `tests/test_run_service_store.py` (NEW) | test (unit, tmp_path, real-root read-only) | file-I/O | `tests/test_demo3_fixture_run_seal.py` (refusals, legs, junctions, no-change) + `tests/test_run_service_authorization.py` (leg tables) | exact |
| `tests/test_run_service_store_gates.py` (NEW) | test (gate) | static AST | `tests/test_portfolio_purity.py:131-215` (write-capable-call visitor) + `tests/test_run_service_request_gates.py` (closure pin) | role-match (the R42-01 one-unlink carve-out is new) |
| `tests/test_demo1a_profile_boundaries.py` (RULED EDIT, D42-09) | test (tripwire) | n/a | itself, Phase 41 paragraph `:1100-1104` | exact (self-precedent) |
| `tests/suite_shards.json` (RULED EDIT, D40-12) | governance data | n/a | itself, shard-6 `files` `:287-292` | exact |
| `tests/suite_estimates.json` (RULED EDIT, D40-12) | governance data | n/a | itself, `entries` `:10-39` | exact |

---

## Pattern Assignments

### `src/hayes_verify/run_service_chain.py` (pure core, transform)

**Analog:** `src/hayes_verify/run_service_request.py` (459 lines) and `src/hayes_verify/run_service_lifecycle.py` (81 lines).

**Module docstring pattern** (`run_service_lifecycle.py:1-13`): state what the module does, cite the
D-ids, and end with the purity claim. Per R42-04 the docstring must ALSO state the tail limit (a backward
chain cannot see removal/alteration of the last event; head anchor left to Phase 43) and the no-key limit
(T-42-05).
```python
"""The run lifecycle as a pure, total transition table (D41-09..D41-12).
...
This module writes nothing and reads nothing. It imports only `__future__` and `typing`.
"""
```

**Imports pattern** (prototype `proto/.../run_service_chain.py:8-16`; tree style from `run_service_request.py:31-37`):
```python
from __future__ import annotations

import hashlib
import json
import re
from typing import Final

from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request_contract
```
Measured closure tops: `{__future__, datetime, hashlib, hayes_verify, json, re, typing}` (datetime arrives
through `run_service_request`). Do not call `re.compile`, `open` or `print`: `import_closure` matches
`FORBIDDEN_CALLS` (`tests/test_aa4_launcher_purity.py:51-63`: `__import__, import_module, eval, exec,
compile, open, print, input, breakpoint`) by bare name OR attribute name. Use `re.fullmatch(pattern, value)`
as `run_service_request.py:128-129` does.

**Code constants pattern** (`run_service_request.py:94-109`, `run_service_lifecycle.py:19-27`): every code
is `Final[str]` equal to its name.
```python
SVC_REQUEST_NOT_AN_OBJECT: Final[str] = "SVC_REQUEST_NOT_AN_OBJECT"
```
Prototype codes (`proto/.../run_service_chain.py:18-31`): `MANIFEST_RECORD_KIND = "RUN_SERVICE_MANIFEST"`,
`EVENT_RECORD_KIND = "RUN_SERVICE_EVENT"`, `JOURNAL_RECORD_KIND = "RUN_SERVICE_JOURNAL_ENTRY"`,
`REASON_CODE_PATTERN = "SVC_[A-Z0-9_]{1,60}"`, `CHAIN_EVENT_MALFORMED`, `CHAIN_EVENT_MISSING`,
`CHAIN_EVENT_REORDERED`, `CHAIN_EVENT_DUPLICATED`, `CHAIN_EVENT_ALTERED`, `CHAIN_MANIFEST_MISMATCH`,
`CHAIN_TRANSITION_ILLEGAL`. Journal finding codes (e.g. `JOURNAL_ENTRY_MISSING/REORDERED/ALTERED/
DUPLICATED/MALFORMED`, `JOURNAL_GENESIS_MISMATCH`) are the planner's to name in the same style.
`record_kind` must never be `AUTHORIZATION_OF_RECORD` (DEMO-0 item 14).

**Code-tuple pattern** (`run_service_request.py:231, 238, 423-429`): a public tuple derived from the
private chain, used by tests to enumerate codes.
```python
REQUEST_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _name in _REQUEST_CHECKS)
AUTHORIZATION_DEFECT_CODES: Final[tuple[str, ...]] = AUTHORIZATION_REFUSAL_CODES[1:]
```
Journal stage map (prototype `:33-37`), **[R42-02]** exactly 20 codes, clock code excluded:
```python
STAGE_OF_CODE: Final[dict[str, int]] = {
    **{code: 1 for code in request_contract.REQUEST_REFUSAL_CODES},      # 12
    **{code: 2 for code in request_contract.PROFILE_REFUSAL_CODES},      # 3
    **{code: 3 for code in request_contract.AUTHORIZATION_DEFECT_CODES}, # 5
}
```

**Canonical bytes / digest pattern** (D42-07; source `run_service_request.py:272-274, 297-299`):
```python
def canonical_text(document: object) -> str:
    return json.dumps(document, indent=2, sort_keys=True) + "\n"

def request_digest(request: object) -> str:
    return hashlib.sha256(canonical_text(identity_of(request)).encode("utf-8")).hexdigest()
```
Chain wraps it (prototype `:40-45`): `record_bytes(doc) = request_contract.canonical_text(doc).encode("utf-8")`,
`sha256_hex(data) = hashlib.sha256(data).hexdigest()`. Never a second `json.dumps`; never import
`aa4_run_record_sink`.

**Builder pattern** (prototype `:48-68` manifest, `:71-103` event, `:110-135` journal). Builders validate
and raise `ValueError` on caller error, mirroring `run_service_request.identity_of` (`:277-281`):
```python
def identity_of(request: object) -> dict:
    code = check_request(request)
    if code is not None:
        raise ValueError(f"request refused before identity: {code}")
```
- `manifest_for` binds exactly the D42-18 fields (prototype `:56-68`). Use `identity_of(request)` for the
  sorted control ids and the pin triple; validate `hayes_code_commit` with
  `re.fullmatch(request_contract.COMMIT_SHA_PATTERN, ...)`.
- `event_for` (prototype `:81-103`): reject state not in `lifecycle.STATES`; validate `entered_at_utc` with
  `request_contract.is_utc_instant` (`run_service_request.py:260-269`); `terminal_record_sha256` present
  iff `entered_state in lifecycle.FINAL_STATES` (D42-14); `reason_code` present iff BLOCKED/FAILED (D42-15).
  Add a pattern check of `reason_code` against `REASON_CODE_PATTERN` and of `terminal_record_sha256` against
  `request_contract.DIGEST_PATTERN` (prototype omits both).
- `event_name(seq, state) -> f"{seq:04d}-{state}.json"` (prototype `:106-107`); journal names
  `f"{seq:06d}-{reason_code}.json"` (D42-19).
- `journal_entry_for` (prototype `:110-135`): **[R42-03]** the authorization id is the REQUEST's
  `run_authorization_id` when `type(submitted) is dict` and it fullmatches `AUTHORIZATION_ID_PATTERN`
  (`run_service_request.py:60`), else `None`; `submitted_sha256 = sha256_hex(record_bytes(submitted))`;
  never the body. Prototype does not validate `entered_at_utc`; the real builder must (`is_utc_instant`).
  Genesis constant (planner's choice; research A4 suggests `"0" * 64`).

**Verifier pattern** (prototype `:138-199`, measured one code per planted defect; RESEARCH Pattern 3):
```python
def _parsed(data: bytes) -> dict | None:
    try:
        document = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return None
    if type(document) is not dict or record_bytes(document) != data:
        return None
    return document
```
Then: duplicates/reorders/gaps judged on the set and order of content `sequence`s (prototype `:170-180`);
link (`previous_sha256 == sha256_hex(prev bytes)`) and legality (`lifecycle.is_legal`) judged only between
consecutive present sequences (`:181-198`); seq 1 cites `sha256_hex(manifest)` and must be RECEIVED
(`:186-191`). Return `tuple(findings)`. `verify_journal` follows the same shape against the genesis constant.

**Current state pattern** (IN41-04; prototype `:202-207`; fold from `run_service_lifecycle.py:68-81`):
```python
def current_state(events: tuple[tuple[str, bytes], ...]) -> str | None:
    entered = tuple(json.loads(data.decode("utf-8"))["entered_state"] for _name, data in events)
    if entered[:1] != (lifecycle.RECEIVED,):
        return None
    return lifecycle.derive_state(entered[1:])
```
`derive_state` raises `TypeError` on a list (`run_service_lifecycle.py:74-75`), so pass a tuple.

---

### `src/hayes_verify/run_service_store.py` (impure store, file-I/O + refusal chain)

**Analogs:** `src/hayes_verify/demo3_fixture_run.py` (root refusals), `src/hayes_verify/demo1a_assessment_package_writer.py`
and `src/hayes_verify/demo1b_run.py` (atomic publish). All COPIED; the store imports none of them (D42-03, D42-06).

**Imports pattern** (prototype `proto/.../run_service_store.py:9-16`):
```python
from __future__ import annotations

import os
import tempfile
from pathlib import Path
from typing import Final

from hayes_verify import run_service_chain as chain
```
(Also `run_service_request` / `run_service_lifecycle` if named directly; the `STORE_FIRST_PARTY` pin
must list exactly what the store names.) Do NOT call `os.open` (matches FORBIDDEN_CALLS `open`), `print`,
or `compile`. Measured store tops: `{__future__, datetime, hashlib, hayes_verify, json, os, pathlib, re, tempfile, typing}`, dynamic `[]`.

**Refusal constants and chain** (copy shape of `demo3_fixture_run.py:77-88`):
```python
PROTECTED_DIRECTORY_NAMES: Final[tuple[str, ...]] = ("evidence", "generated")

OUTPUT_ROOT_ABSENT: Final[str] = "OUTPUT_ROOT_ABSENT"
OUTPUT_ROOT_IS_A_LINK: Final[str] = "OUTPUT_ROOT_IS_A_LINK"
OUTPUT_UNDER_PROTECTED_TREE: Final[str] = "OUTPUT_UNDER_PROTECTED_TREE"

_OUTPUT_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (OUTPUT_UNDER_PROTECTED_TREE, "_output_outside_protected_trees"),
    (OUTPUT_ROOT_ABSENT, "_output_root_exists"),
    (OUTPUT_ROOT_IS_A_LINK, "_output_root_unlinked"),
)
OUTPUT_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _name in _OUTPUT_CHECKS)
```
Store version (prototype `:18-30, :136-143`), order protected -> planning -> repo root -> absent -> link:
`STORE_ROOT_UNDER_PROTECTED_TREE`, `STORE_ROOT_UNDER_PLANNING`, `STORE_ROOT_IS_REPOSITORY_ROOT`,
`STORE_ROOT_ABSENT`, `STORE_ROOT_IS_A_LINK`, plus write codes `STORE_RECORD_EXISTS`, `STORE_WRITE_FAILED`
(and a fork/broken-log append code, planner's name). **[R42-05]** no `.git` refusal; the set stays as D42-01.

**First-match runner + public entry** (`demo3_fixture_run.py:690-705`) — predicates looked up in
`globals()` at call time so each leg can be disarmed in memory:
```python
def _first_output_refusal(*, output_directory: Path, repository_root: Path) -> str | None:
    namespace = globals()
    for code, predicate_name in _OUTPUT_CHECKS:
        if not namespace[predicate_name](output_directory, repository_root):
            return code
    return None

def output_refusal(*, output_directory: Path, repository_root: Path) -> str | None:
    return globals()["_first_output_refusal"](
        output_directory=output_directory, repository_root=repository_root
    )
```
Store: `store_root_refusal(*, store_root: Path, repository_root: Path) -> str | None` (prototype `:146`),
both keyword-only and required (D42-04; nothing from `__file__`/cwd/env).

**Protected-tree identity walk — copy verbatim, extend with `.planning` and repo root**
(`demo3_fixture_run.py:568-649`):
```python
def _identity_of(path: Path) -> tuple[int, int] | None:
    try:
        found = path.stat()
    except FileNotFoundError:
        return None
    return (found.st_dev, found.st_ino)

def _identity_walk_forms(output_directory: Path) -> tuple[Path, ...]:
    return (Path(output_directory).absolute(), writer._normalised(Path(output_directory)))

def _identity_reaches_protected(output_directory: Path, repository_root: Path) -> bool:
    namespace = globals()
    try:
        protected: list[tuple[int, int]] = []
        for name in PROTECTED_DIRECTORY_NAMES:
            held = namespace["_identity_of"](Path(repository_root) / name)
            if held is not None:
                protected.append(held)
        if not protected:
            return False
        if any(held[1] == 0 for held in protected):
            return True
        for form in namespace["_identity_walk_forms"](output_directory):
            for location in (form, *form.parents):
                found = namespace["_identity_of"](location)
                if found is None:
                    continue
                if found in protected or found[1] == 0:
                    return True
    except (OSError, ValueError):
        return True
    return False
```
`_output_outside_protected_trees` (`:627-649`): non-path repository_root refuses; folded-parts prefix check;
`_resolved_location_is_not_local` (`:619-624`, drive-letter test) refuses shares; identity walk last;
`except (OSError, ValueError): return False`. `_output_root_exists` (`:652-659`) is `Path(...).is_dir()`.
`_output_root_unlinked` (`:666-687`) uses `_is_link` (`:662-663`: `is_symlink() or is_junction()`).

The walk calls the writer's private helpers — COPY these too, do not import the writer
(`demo1a_assessment_package_writer.py:120, 128-162`):
```python
_WINDOWS_MOUNT_POINT_TAG: Final[int] = 0xA0000003
_UNC_EXTENDED_PREFIX: Final[str] = "\\\\?\\UNC\\"
_EXTENDED_PREFIX: Final[str] = "\\\\?\\"

def _strip_extended_prefix(text: str) -> str:
    if text.startswith(_UNC_EXTENDED_PREFIX):
        return "\\\\" + text[len(_UNC_EXTENDED_PREFIX) :]
    if text.startswith(_EXTENDED_PREFIX):
        return text[len(_EXTENDED_PREFIX) :]
    return text

def _normalised(path: object) -> Path:
    return Path(_strip_extended_prefix(os.path.realpath(path)))

def _is_reparse_link(path: object) -> bool:
    try:
        if os.path.islink(path):
            return True
        return getattr(os.lstat(path), "st_reparse_tag", 0) == _WINDOWS_MOUNT_POINT_TAG
    except OSError:
        return False
```
Prototype store helpers already in this shape: `_normalised :40`, `_folded :49`, `_identity_of :53`,
`_is_link :61`, `_is_local :70`, `_reaches(store_root, repository_root, names) :75` (generalised walk over
a names tuple, used for both protected and `(".planning",)`), predicates `:96-134`.
Repository-root predicate (RESEARCH Pattern 2 step 3): folded `realpath` parts equal OR `(st_dev, st_ino)` equal.

**Refusal exception pattern** (`demo1b_run.py:168-181`; detail never carries the OSError message):
```python
class ConsumptionRefusedError(RuntimeError):
    def __init__(self, code: str, *, detail: str = "") -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.detail = detail

def _write_failed(operation: str, exc: OSError) -> ConsumptionRefusedError:
    return ConsumptionRefusedError(
        CONSUMPTION_RECORD_WRITE_FAILED, detail=f"{operation}: {type(exc).__name__}"
    )
```
Store analog: `StoreRefusedError` (prototype `:33`) — prefer `RuntimeError` base as both precedents do.

**Exclusive atomic publish** (`demo1b_run.py:252-294`; `demo1a_assessment_package_writer.py:298-374`):
```python
def _remove_temporary(tmp_name: str) -> None:
    try:
        os.unlink(tmp_name)
    except OSError:
        return

def write_consumption_record(record: dict, *, record_path: Path) -> None:
    data = record_bytes(record)
    try:
        fd, tmp_name = tempfile.mkstemp(
            prefix=".consumption-", suffix=".tmp", dir=record_path.parent
        )
    except OSError as exc:
        raise _write_failed("create a temporary file", exc) from exc
    try:
        try:
            with os.fdopen(fd, "wb") as handle:      # <-- replace with os.write loop (R42-01)
                handle.write(data)
                handle.flush()
                os.fsync(handle.fileno())
        except OSError as exc:
            raise _write_failed("write and fsync", exc) from exc
        try:
            os.link(tmp_name, record_path)
        except FileExistsError as exc:
            raise ConsumptionRefusedError(
                CONSUMPTION_RECORD_ALREADY_EXISTS,
                detail=f"{record_path.name} appeared before publish",
            ) from exc
        except OSError as exc:
            raise _write_failed("publish", exc) from exc
    finally:
        _remove_temporary(tmp_name)
```
**[R42-01] "One gated unlink site"** — the store version (RESEARCH Code Examples `:517-541`) writes via an
`os.write` loop so no `"wb"` literal exists, and `os.unlink` appears exactly once, inside `_remove_temporary`,
applied only to the name `mkstemp` returned:
```python
view = memoryview(data)
while view:
    view = view[os.write(fd, view):]
os.fsync(fd)
...
os.close(fd)   # in a finally
```
`os.link` is the enforcement (`demo1b_run.py:266`: "There is no existence pre-check here"). Never a
rename/replace fallback (`demo1a_assessment_package_writer.py:299-303`). Binary throughout.

**Fork guard (RESEARCH Pitfall 1)**: an append lists `events/`, refuses unless `chain.verify_chain(...) == ()`,
computes `next = last + 1`, refuses if any name starts with `f"{next:04d}-"`, then publishes. Journal append
does the same with `f"{next:06d}-"`.

**Caller errors [R42-02]**: before any write, `now` not `is_utc_instant` -> raise; ledger not `frozenset` ->
`TypeError` (reuse `run_service_request._require_ledger` behaviour via `evaluate_request`, `:432-437, 448-452`).
Never journal either. Stage-1/2/3 refusal -> one journal entry, no `runs/` dir (D42-17).

**Read-back** (prototype `:195`): `read_run(*, run_id, store_root) -> (manifest_bytes, ((name, bytes), ...))`
sorted by name; reads with `Path.read_bytes()` only.

---

### `schemas/run_service_manifest.schema.json`, `run_service_journal_entry.schema.json` (contract)

**Analog:** `schemas/run_service_authorization.schema.json` (whole file, 67 lines). Key shape:
```json
{
  "$comment": "Closed record (D41-14); no status or consumed field: both are derived.",
  "$id": "https://hayes-verify.local/schemas/run_service_authorization.schema.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "authorization_id": {
      "maxLength": 67, "minLength": 7,
      "pattern": "^(?!.*\\n)RSA-[A-Z0-9][A-Z0-9-]{2,62}$",
      "type": "string"
    },
    "record_kind": {"const": "RUN_SERVICE_AUTHORIZATION", "type": "string"},
    "window_end_utc": {
      "maxLength": 20, "minLength": 20,
      "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$",
      "type": "string"
    }
  },
  "required": [...all properties...],
  "title": "Run-service authorization",
  "type": "object"
}
```
Rules (enforced by `tests/demo3_schema_checks.py:107-165` and by `test_run_service_authorization.py:315-335`):
- Every object node: `additionalProperties: false` AND `sorted(required) == sorted(properties)` (`:107-119`).
- Every string node has `const`, `enum` or `pattern` (`:127-140`); `"type": ["string","null"]` with a pattern
  passes (journal `authorization_id`, RESEARCH Pitfall 3).
- No property name matching `score|grade|rating|percent|pct|ratio|rate|compli|certif|verdict|summary|tally`
  (`name_shape_problems :156`; beware `generated`, `separate`). No discovery token in `$id` (`:165`).
- File text must equal `json.dumps(schema, indent=2, sort_keys=True) + "\n"` (`demo3_schema_checks.py:61-62`;
  asserted at `test_run_service_authorization.py:320`). Write with LF.
- No `result_states` / `evaluation_states` key; `$id` contains neither "result" nor "evidence".
- Hex fields: `^[0-9a-f]{64}$` with min/max 64; commit fields `^[0-9a-f]{40}$` min/max 40; reason code
  `^SVC_[A-Z0-9_]{1,60}$`; journal `stage` integer enum `[1,2,3]`; journal `reason_code` enum of exactly
  the 20 codes **[R42-02]**.
Prototypes: `proto/schemas/run_service_manifest.schema.json` (1951 B), `run_service_journal_entry.schema.json` (1164 B).

### `schemas/run_service_event.schema.json` (contract, closed `oneOf`)

**Analog:** same as above, plus prototype `proto/schemas/run_service_event.schema.json` (2721 B). Root has
no `type` and no `properties`; it is a `oneOf` of three closed object variants (RESEARCH Pitfall 3,
`:482-484`; Code Examples `:544-556`):
1. non-final: `entered_state` enum RECEIVED..EVALUATING; no `terminal_record_sha256`, no `reason_code`;
2. SEALED: `entered_state` const SEALED + `terminal_record_sha256`;
3. BLOCKED|FAILED: enum + `terminal_record_sha256` + `reason_code`.
Shared leaf defs under `$defs` (e.g. `hex64`). Planted rejections to test: SEALED + `reason_code`,
RECEIVED + `terminal_record_sha256`.

---

### `tests/test_run_service_chain.py` (test, transform + schema agreement)

**Analog:** `tests/test_run_service_authorization.py` (836 lines).

**Docstring + imports pattern** (`:1-68`): bullet list of the requirements/rulings covered, then:
```python
from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Final

import pytest
from demo3_schema_checks import (
    canonical_text as schema_canonical_text,
)
from demo3_schema_checks import (
    discovery_id_problems,
    name_shape_problems,
    open_object_problems,
    unconstrained_string_pointers,
)
from jsonschema import Draft202012Validator

import hayes_verify.run_service_request as request_module
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES
from hayes_verify.run_service_request import (APPROVED_CONTROL_IDS, APPROVED_PROFILE_DIGEST, ...)

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schemas" / "run_service_authorization.schema.json"
SCHEMA_TEXT = SCHEMA_PATH.read_text(encoding="utf-8")
SCHEMA: Final[dict] = json.loads(SCHEMA_TEXT)
```

**Fixture values** (`:79-112`) — reuse the same shape (stand-in ids like `RSA-TEST-0001` are fine; never
`FIXTURE-NOT-A-GRANT-`):
```python
TARGET: Final[str] = "https://github.com/oscarmackjr-twg/RiskMVP"
TARGET_COMMIT: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
NOW: Final[str] = "2026-10-17T12:00:00Z"
VALID_REQUEST: Final[dict] = {
    "target_repository": TARGET, "commit_sha": TARGET_COMMIT,
    "profile_digest": APPROVED_PROFILE_DIGEST, "control_ids": list(APPROVED_CONTROL_IDS),
    "ems_authority_pin": {"ems_commit": CONFIRMED_EMS_COMMIT, "authority_path": AUTHORITY_PATH,
                          "authority_blob": CONFIRMED_AUTHORITY_BLOB},
    "run_authorization_id": AUTHORIZATION_ID,
}
def _request() -> dict:
    return copy.deepcopy(VALID_REQUEST)
```

**Schema-closed test pattern** (`:315-335`):
```python
def test_the_authorization_schema_is_closed_and_every_string_is_constrained() -> None:
    assert open_object_problems(SCHEMA) == []
    assert unconstrained_string_pointers(SCHEMA) == []
    assert name_shape_problems(SCHEMA) == []
    assert discovery_id_problems(SCHEMA) == []
    assert SCHEMA_TEXT == schema_canonical_text(SCHEMA)
    assert SCHEMA["$id"] == SCHEMA_ID
    assert SCHEMA["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    ...
    assert "AUTHORIZATION_OF_" + "RECORD" not in SCHEMA_TEXT
    assert "result_states" not in SCHEMA
    assert "evaluation_states" not in SCHEMA
    Draft202012Validator.check_schema(SCHEMA)
```

**Builder/hand-check vs schema agreement with declared hand-stricter set** (`:114-131`, `:531-562`;
WR41-03 "Declare all seven", RESEARCH Pitfall 4):
```python
OUT_OF_RANGE_INSTANTS: Final[tuple[tuple[str, str], ...]] = (
    ("leap_second", "2026-06-30T23:59:60Z"),
    ("hour_24", "2026-10-01T24:00:00Z"),
    ("second_61", "2026-10-01T00:00:61Z"),
    ... ("year_zero", ...), ("month_zero", ...), ("day_91", ...),
)
...
    disagreements = {
        label: (hand(case), validator.is_valid(case))
        for label, case in cases
        if hand(case) != validator.is_valid(case)
    }
    assert set(disagreements) == set(HAND_STRICTER_THAN_SCHEMA), disagreements
    for label in HAND_STRICTER_THAN_SCHEMA:
        assert disagreements[label] == (False, True), label
    assert any(validator.is_valid(case) for _label, case in cases)
    assert any(not validator.is_valid(case) for _label, case in cases)
```
For builders, "hand" = "builder raises ValueError or not"; apply to `entered_at_utc` in event and journal.

**Codes-equal-names pattern** (`:707-719`):
```python
    for code in REFUSAL_CODES:
        assert getattr(request_module, code) == code, code
        assert code not in CONTROL_OUTCOMES, code
```

**SC2 planted-controls shape** (RESEARCH Pattern 3 `:389-403`, measured): exact tuples, middle event #2 of a
4-event log **[R42-04]**:
`()` clean; `(("CHAIN_EVENT_MISSING", 2),)`; `(("CHAIN_EVENT_REORDERED", 2),)`; `(("CHAIN_EVENT_ALTERED", 2),)`;
`(("CHAIN_MANIFEST_MISMATCH", 1),)`; `(("CHAIN_EVENT_DUPLICATED", 2),)`; illegal transitions at 1, 2, 5.
`test_the_tail_limit_of_the_chain_is_pinned` asserts last-event alteration and tail truncation give `()`
(T-42-04 accept, R42-04).

**Pitfall 5** (RESEARCH `:490-492`): prove `request_record_sha256 != request_digest` with shuffled
`control_ids`, not with the sorted fixture.

---

### `tests/test_run_service_chain_gates.py` (gate, static AST)

**Analog:** `tests/test_run_service_request_gates.py` (115 lines, whole file) + `tests/test_run_service_gates.py` (157 lines).

**Imports + exact-closure pin** (`test_run_service_request_gates.py:13-42`):
```python
from test_aa4_launcher_purity import import_closure
from test_demo2_layer_confinement import network_reach_problems

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src" / "hayes_verify"
REQUEST_MODULE = SRC / "run_service_request.py"
REQUEST_MODULE_NAME = "hayes_verify.run_service_request"

REQUEST_TOPS: Final[frozenset[str]] = frozenset(
    {"__future__", "typing", "json", "hashlib", "re", "datetime"}
)

def closure_problems(path: Path, module_name: str) -> list[str]:
    tops, dynamic = import_closure(path, module_name)
    problems: list[str] = []
    if tops - REQUEST_TOPS:
        problems.append(f"extra imports: {sorted(tops - REQUEST_TOPS)}")
    if REQUEST_TOPS - tops:
        problems.append(f"missing imports: {sorted(REQUEST_TOPS - tops)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {sorted(fn for _name, fn in dynamic)}")
    return problems
```
`closure_problems` there is hard-wired to `REQUEST_TOPS`; the new file defines its own (parametrise the
expected set) with `CHAIN_TOPS = {"__future__","typing","json","hashlib","re","datetime","hayes_verify"}`.

**Planted-plant helper** (`:45-60`, plant = the module's own import lines + one extra):
```python
def _request_import_lines() -> str:
    tree = ast.parse(REQUEST_MODULE.read_text(encoding="utf-8"))
    lines = REQUEST_MODULE.read_text(encoding="utf-8").splitlines()
    kept = [lines[node.lineno - 1] for node in tree.body
            if isinstance(node, (ast.Import, ast.ImportFrom))]
    return "\n".join(kept) + "\n"
```
Note: the chain module's own import lines include `from hayes_verify import ...`; a plant written under
`tmp_path` still resolves those through `_spec_path`, which is what keeps the plant to one-item difference.

**Planted impure set** (`:93-105`), fragments assembled so the file never offends itself:
```python
_IMPURE_PLANTS: Final[tuple[tuple[str, str, str], ...]] = (
    ("adds_os", "im" + "port " + "o" + "s\n", "extra imports: ['os']"),
    ("adds_jsonschema", "im" + "port " + "json" + "schema\n", "extra imports: ['jsonschema']"),
    ("calls_open", "x = op" + "en('f')\n", "dynamic/IO call sites: ['open']"),
    ("calls_re_compile", "y = re.com" + "pile('a')\n", "dynamic/IO call sites: ['compile']"),
)
```

**First-party allowlist by AST** (shape of `:79-90`), here an exact set
`CHAIN_FIRST_PARTY = {"hayes_verify.run_service_lifecycle", "hayes_verify.run_service_request"}`:
```python
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            if node.level > 0 or (node.module or "").split(".")[0] == "hayes_verify":
                offenders.append(f"from {'.' * node.level}{node.module}")
        elif isinstance(node, ast.Import):
            offenders.extend(alias.name for alias in node.names
                             if alias.name.split(".")[0] == "hayes_verify")
```
(`from hayes_verify import run_service_lifecycle` has `module == "hayes_verify"`; record `module + "." + alias.name`.)

**Sweep membership without editing `test_run_service_gates.py`** (`test_run_service_request_gates.py:108-115`):
```python
    swept = [(path, f"hayes_verify.{path.stem}") for path in sorted(SRC.glob("run_service_*.py"))]
    stems = {path.stem for path, _name in swept}
    assert stems >= {"run_service_lifecycle", "run_service_request"}, sorted(stems)
    assert network_reach_problems(swept) == []
```

**Token sweeps — import, do not copy** (`test_run_service_gates.py:51-72` define `discovery_token_hits`,
`outcome_token_hits`; plants at `:141-157`). Importable as `from test_run_service_gates import
discovery_token_hits, outcome_token_hits`.

**Clock gate — import, do not copy** (`test_run_service_authorization.py:782-816`):
```python
def test_the_module_reads_no_clock(tmp_path: Path) -> None:
    assert clock_reads(MODULE_PATH) == []
    planted = tmp_path / "clock_plant.py"
    planted.write_bytes(b"from datetime import datetime\n\nSTAMP = datetime.now()\n")
    assert clock_reads(planted) == ["clock_plant.py:3: call now"]
    imported = tmp_path / "time_plant.py"
    imported.write_bytes(b"import time\n")
    assert clock_reads(imported) == ["time_plant.py:1: import time"]
```
Use `from test_run_service_authorization import clock_reads` and apply to both new modules.

**Helpers-imported-not-copied guard** (`test_run_service_request_gates.py:63-69`; `test_run_service_gates.py:75-82`):
```python
    def_keyword = "def" + " "
    for helper_name in ("import_closure", "assert_pure", "network_reach_problems"):
        assert def_keyword + helper_name not in source, helper_name
    assert import_closure.__module__ == "test_aa4_launcher_purity"
```

---

### `tests/test_run_service_store.py` (test, file-I/O, tmp_path + real root read-only)

**Analog:** `tests/test_demo3_fixture_run_seal.py` (refusals, junctions, legs, real-tree no-change);
`tests/test_run_service_authorization.py:591-668` (leg tables).
Do NOT import `test_demo3_fixture_run_seal` (its imports pull the demo3 collector chain); copy the spellings.

**Junction registry + autouse teardown** (`test_demo3_fixture_run_seal.py:60-77, 112-119`, T-42-20):
```python
_UNIQUE = itertools.count()
_JUNCTIONS: list[Path] = []

@pytest.fixture(autouse=True)
def _remove_junctions():
    yield
    while _JUNCTIONS:
        link = _JUNCTIONS.pop()
        try:
            os.rmdir(link)
        except OSError:
            pass

def _make_junction(target: Path, link: Path) -> None:
    import _winapi
    try:
        _winapi.CreateJunction(str(target), str(link))
    except OSError as exc:
        pytest.fail(f"could not create a junction {link} -> {target}: {exc!r}")
    _JUNCTIONS.append(link)
```
Register symlinks the same way (`os.symlink(target, link, target_is_directory=True)`, `:269-270`; treat
an uncreatable symlink as `None`, `:411-416`).

**Case dir + fake repository** (`:95-109`): `_case(tmp_path)` makes `case{n}`; the fake root is a plain dir
under it (the store needs no bound files, so `root.mkdir()` plus `evidence/`, `generated/`, `.planning/`
as each case requires).

**The ten protected spellings** (`:170-243`; `PROTECTED_VARIANTS`), each `(root, present) -> (path, chdir_to)`:
nested `evidence/demo1a_runs/x`, equal `evidence`, equal `generated`, nested `generated/wave/x`,
relative `Path("evidence/demo1a_runs/x")` (chdir root), relative `Path("generated")`,
`root/"docs"/".."/"evidence"/"x"`, relative `Path("docs/../generated/x")`, `root/"EVIDENCE"/"x"`,
`root/"Generated"`. Run each with `present in (False, True)` (`:380-383`). Add the `.planning` set
(`.planning`, `.planning/phases/x`, `.PLANNING/x`, relative `.planning/x`) and repo-root set (root,
`docs/..`, relative `.`), per RESEARCH Pattern 2 table `:369-384`.

**Relative forms with chdir** (`:388-403`) — never `with ... as monkeypatch:`:
```python
        with pytest.MonkeyPatch.context() as working_directory:
            working_directory.chdir(relative_root)
            direct = ...
```

**Share spellings** (`:898-941`, `:1062-1096`):
```python
def _share_spelling(path: Path, host: str = "localhost") -> Path:
    text = str(path)
    if len(text) < 3 or text[1] != ":" or text[2] != "\\":
        raise ValueError(f"not an absolute drive-letter path: {text}")
    return Path("\\\\" + host + "\\" + text[0] + "$" + text[2:])

def _extended_share_spelling(path: Path, host: str = "localhost") -> Path:
    return Path("\\\\?\\UNC\\" + str(_share_spelling(path, host))[2:])

def share_form_reachable(path: Path) -> bool:
    try:
        return _share_spelling(path).is_dir()
    except (OSError, ValueError):
        return False
```
`SHARE_VARIANTS` (`:933-941`): nested, equal_evidence, equal_generated, nested_generated, case_nested,
loopback `127.0.0.1`, extended. Keep the reachable/unreachable branch (`:1064-1095`); every share form
(even of an ordinary dir) must read `STORE_ROOT_UNDER_PROTECTED_TREE`.

**Load-bearing legs, in-memory disarm** (`test_run_service_authorization.py:641-668`;
`test_demo3_fixture_run_seal.py:302-334, 433-469`):
```python
@pytest.mark.parametrize(("code", "predicate_name", "driver"), LEGS, ids=[leg[0] for leg in LEGS])
def test_each_authorization_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, code: str, predicate_name: str, driver
) -> None:
    assert (code, predicate_name) in request_module._AUTHORIZATION_CHECKS
    before = driver()
    monkeypatch.setattr(request_module, predicate_name, lambda *_a, **_k: True)
    follow_on = driver()
    monkeypatch.undo()
    restored = driver()
    assert before == code, (before, code)
    assert follow_on != code, (follow_on, code)
    assert restored == code, (restored, code)
```
Leg table built from the module's own chain (`test_demo3_fixture_run_seal.py:302-305`):
```python
OUTPUT_LEGS = tuple(
    (code, predicate_name, globals()["_drive_" + code.lower()])
    for code, predicate_name in entry._OUTPUT_CHECKS
)
```
Leg-table self-check `leg_problems` / `_clean_of_problems` (`test_run_service_authorization.py:617-668`,
including the planted duplicate/missing negative controls at `:663-668`). Never an on-disk disarm.

**Real-tree no-change** (`test_demo3_fixture_run_seal.py:846-864`; helper `tests/demo3_fixture_run_hygiene.py`
`tree_state`/`real_evidence_state`):
```python
    before = hygiene.real_evidence_state()
    ...
    assert hygiene.real_evidence_state() == before
```
Apply `hygiene.tree_state(REPO_ROOT / ".planning")` the same way. `demo3_fixture_run_hygiene` imports
`demo3_w1_builder` and `test_demo2_layer_confinement`; if that closure is too heavy, import
`test_aa4_run_record_sink._evidence_tree_state` directly (it is what `tree_state` calls, `:125-140`).

**SC3 no-new-file listing** (`_listing`, `test_demo3_fixture_run_seal.py:122-127`):
```python
def _listing(root: Path) -> list[str]:
    found: list[str] = []
    for current, directories, files in os.walk(root):
        base = Path(current)
        found.extend((base / name).relative_to(root).as_posix() for name in directories + files)
    return sorted(found)
```
Over `REPO_ROOT`, pruning top-level `.git`, `.venv`, `.pytest-temp`, `.pytest_cache` and every `__pycache__`
(RESEARCH Pitfall 6: `pyproject.toml:28` `--basetemp=.pytest-temp` puts `tmp_path` inside the repo).
Add a negative control: a planted file in a stand-in tree is reported.

**No-file-on-refusal pattern** (`test_run_service_authorization.py:751-779`): snapshot `tmp_path.rglob("*")`
and the protected trees before/after; assert equality. Reuse for "refusal creates no `runs/`".

**Signature check** (D42-04): `inspect.signature(store.store_root_refusal)` parameters are
`KEYWORD_ONLY` with `default is inspect.Parameter.empty`.

**Prototype reference:** `proto/tests/test_run_service_store.py` (87 lines; 13 passed with shard tests in the copy).

---

### `tests/test_run_service_store_gates.py` (gate, static AST)

**Analog:** `tests/test_portfolio_purity.py:131-215` (write-capable call visitor + synthetic-writer
non-vacuity control) and `tests/test_run_service_request_gates.py` (closure pin).

**Write-capable call visitor** (`test_portfolio_purity.py:137-183`):
```python
_WRITE_CAPABLE_CALLEE_NAMES = frozenset(
    {"open", "write", "write_text", "write_bytes", "mkdir", "unlink", "rename",
     "replace", "rmtree", "dump", "dumps"}
)

class _WriteCapableCallVisitor(ast.NodeVisitor):
    def __init__(self) -> None:
        self.found: list[str] = []

    def visit_Call(self, node: ast.Call) -> None:
        callee = node.func
        if isinstance(callee, ast.Name) and callee.id in _WRITE_CAPABLE_CALLEE_NAMES:
            self.found.append(callee.id)
        elif isinstance(callee, ast.Attribute):
            if callee.attr in _WRITE_CAPABLE_CALLEE_NAMES:
                self.found.append(callee.attr)
            ...
        self.generic_visit(node)
```
Store-specific banned set (D42-08 + R42-01): `unlink`, `remove`, `rmtree`, `replace`, `rename`,
`write_bytes`, `write_text`, `removedirs`, `truncate`, plus any `open`/`fdopen` call with a mode
constant containing `w`, `a` or `+`. `write` is NOT banned (the `os.write` loop is the ruled form), and
`mkdir` is not banned (the store creates `runs/<id>/events`, `journal/` below the root).
**[R42-01] carve-out**: exactly one `unlink` call site, of the form `os.unlink(<param>)`, inside a function
named `_remove_temporary` whose argument is its own single parameter; `_remove_temporary` has exactly one
call site, passing the second element of `tempfile.mkstemp`'s returned tuple. Planted modules (under
`tmp_path`, fragments assembled) must each turn red: an unlink of another name, a second unlink site,
`os.remove`, `Path.unlink`, `shutil.rmtree`, `os.replace`, `os.rename`, `write_bytes`/`write_text`, an
`open(..., "w"/"a"/"+")`.

**Non-vacuity control** (`test_portfolio_purity.py:211-215` onward, "the mandatory non-vacuity control
(CLAUDE.md's threat-model rule)"): drive the scanner against a synthetic source string first.

**Store closure pin**: `STORE_TOPS = CHAIN_TOPS | {"os", "tempfile", "pathlib"}`, exact, using the same
`closure_problems` shape as above; `STORE_FIRST_PARTY` exact by AST; clock gate via imported `clock_reads`.

---

### `tests/test_demo1a_profile_boundaries.py` (RULED EDIT, D42-09)

**Analog:** itself, the Phase 41 precedent (`:1100-1104` paragraph, `:1108-1130` set, `:1132` count, `:1135` floor):
```python
    Phase 41 (D41-13 and P41-01, developer selections 2026-10-17, 'Two steps 52->53->54
    (Recommended)'): the lifecycle module run_service_lifecycle.py and the request module
    run_service_request.py are pre-registered, and each lands in the same commit as its bump. The
    count goes from 52 to 53 with the lifecycle module (plan 41-02) and from 53 to 54 with the
    request module (plan 41-03); the count outside new_since_phase_23 stays 35."""
    ...
            "run_service_lifecycle.py",
            "run_service_request.py",
        }
    )
    assert globbed <= all_source
    assert len(outside) == 54
    ...
    assert len(outside - new_since_phase_23) == 35
```
Edits: chain plan `54 -> 55` + add `"run_service_chain.py"`; store plan `55 -> 56` + add
`"run_service_store.py"` (with `.py`). One Phase 42 paragraph after `:1104` citing D42-08/D42-09 and
2026-10-18 in the same style (the docstring closes with `"""` on the Phase 41 paragraph's last line, so the
new paragraph moves the closing quotes). `:1135 == 35` untouched. File is LF-only; keep it so.

### `tests/suite_shards.json` (RULED EDIT, D40-12)

**Analog:** shard-6 `files` list, `:287-292`:
```json
        "tests/test_run_service_authorization.py",
        "tests/test_run_service_gates.py",
        "tests/test_run_service_lifecycle.py",
        "tests/test_run_service_pins.py",
        "tests/test_run_service_request.py",
        "tests/test_run_service_request_gates.py",
        "tests/test_stream_adapter_aa4.py",
```
Insert sorted: `test_run_service_chain.py` and `test_run_service_chain_gates.py` after `..._authorization.py`;
`test_run_service_store.py` and `test_run_service_store_gates.py` after `..._request_gates.py`.
Sorted order is asserted (`tests/test_suite_shard_six_tools.py:178`). Do not change `collected` (1735) or
`seconds` (2923.06) (`:295-296`).

### `tests/suite_estimates.json` (RULED EDIT, D40-12)

**Analog:** `entries` `:10-39`:
```json
    {
      "path": "tests/test_run_service_request.py",
      "seconds": 0.42,
      "summary_line": "38 passed in 0.42s"
    },
```
One entry per new file, entries sorted by path (`test_suite_shard_six_tools.py:186-225` refuses
"entries are not sorted by path"), `summary_line` exactly `"N passed in X.XXs"` from that file's own single run,
`seconds` equal to it.

---

## Shared Patterns

### First-match refusal chain, codes equal names, predicates looked up by name
**Source:** `src/hayes_verify/run_service_request.py:217-247`; `src/hayes_verify/demo3_fixture_run.py:83-88, 690-697`
**Apply to:** store root refusals; any append guard chain.
```python
def _first_refusal(checks: tuple[tuple[str, str], ...], *arguments: object) -> str | None:
    namespace = globals()
    for code, predicate_name in checks:
        if not namespace[predicate_name](*arguments):
            return code
    return None
```
Predicates are total (return bool, never raise; wrap filesystem calls in `except (OSError, ValueError)`).

### In-memory disarm, exactly one load-bearing leg per code
**Source:** `tests/test_run_service_authorization.py:591-668`; `tests/test_demo3_fixture_run_seal.py:302-334, 433-469`
**Apply to:** `test_run_service_store.py` (every root code). `monkeypatch` is a fixture parameter; never
`with ... as monkeypatch:` (consumption sweep) and never an on-disk edit of src (classifier).

### Exclusive publish, write-once
**Source:** `src/hayes_verify/demo1b_run.py:252-294`; `src/hayes_verify/demo1a_assessment_package_writer.py:280-374`
**Apply to:** manifest, every event, every journal entry. mkstemp in target dir -> `os.write` loop -> fsync ->
close -> `os.link` (FileExistsError -> `STORE_RECORD_EXISTS`) -> `_remove_temporary` in `finally` (R42-01).

### Purity / network / token / clock gates, imported not copied
**Source:** `tests/test_aa4_launcher_purity.py:104-142` (`import_closure`), `tests/test_demo2_layer_confinement.py`
(`network_reach_problems`, `FORBIDDEN_TOPS`, `DISCOVERY_TOKENS`), `tests/test_run_service_gates.py:51-72`
(`discovery_token_hits`, `outcome_token_hits`), `tests/test_run_service_authorization.py:782-806` (`clock_reads`).
**Apply to:** both `*_gates.py` files. Each gate has a planted control under `tmp_path`, with planted text
assembled from string fragments (`test_run_service_gates.py:93-125`).
`tests/test_run_service_gates.py` itself is NOT edited: its glob (`:41-42`) and superset assertion (`:106`)
already admit the new stems.

### Schema closedness + builder agreement
**Source:** `tests/demo3_schema_checks.py:61, 107-165`; `tests/test_run_service_authorization.py:315-335, 531-562`
**Apply to:** all three schemas, in `test_run_service_chain.py`.

### Injected values only (T-1-28, D41-07)
**Source:** `run_service_request.py:21-27` (docstring), `:336-337` (`_now_ok` takes `now` as an argument)
**Apply to:** `now`, `hayes_code_commit`, `store_root`, `repository_root` are always arguments. No
`__file__`/cwd/env discovery in src; no clock read. (Tests may use `Path(__file__).resolve().parents[1]`
as every analog test does.)

### Token avoidance (RESEARCH Pitfall 8)
**Apply to:** all new files. No Phase 15 discovery tokens (`applicability_state`, `run_evaluation`,
`EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat`) anywhere in text; no outcome-token string
constants; no `CONTROL_OUTCOMES` name in src; tests avoid `CONSUMPTION`+`.json`, `AUDIT`+`.md`,
`demo1b-`+`riskmvp-`, `one_run` in paths, `FIXTURE-NOT-A-GRANT-` ids.

## No Analog Found

None outright. Partial gaps the planner must design from RESEARCH.md rather than copy:

| File / element | Role | Reason |
|---|---|---|
| `run_service_store.py` append fork guard (sequence-prefix refusal) | store | No precedent writes a sequenced log; RESEARCH Pitfall 1 `:472-475` |
| `run_service_chain.verify_journal` | pure verifier | Not in the prototype; mirror `verify_chain`'s finding shape against the genesis constant |
| `test_run_service_store_gates.py` single-unlink carve-out | gate | R42-01 is new; `test_portfolio_purity.py` bans `unlink` with no carve-out |
| `run_service_event.schema.json` `oneOf` root | contract | No in-tree run_service schema uses `oneOf`; the prototype is the only shape (measured to pass all four helpers) |

## Metadata

**Analog search scope:** `src/hayes_verify/run_service_*.py`, `demo3_fixture_run.py`, `demo1a_assessment_package_writer.py`,
`demo1b_run.py`; `schemas/run_service_*.json`; `tests/test_run_service_*.py`, `test_demo3_fixture_run_seal.py`,
`demo3_schema_checks.py`, `demo3_fixture_run_hygiene.py`, `test_aa4_launcher_purity.py`, `test_portfolio_purity.py`,
`test_aa4_run_record_sink.py`, `test_demo1a_profile_boundaries.py`, `suite_shards.json`, `suite_estimates.json`;
scratch prototypes (reference only).
**Files scanned:** 22
**Pattern extraction date:** 2026-10-18
