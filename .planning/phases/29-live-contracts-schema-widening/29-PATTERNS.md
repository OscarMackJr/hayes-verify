# Phase 29: Live Contracts (Schema Widening) - Pattern Map

**Mapped:** 2026-09-28
**Files analyzed:** 8 (2 schemas, 1 module, 3 test files, 1 fixtures dir, 1 gate record/packet pair)
**Analogs found:** 8 / 8

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `schemas/demo1b_live_target_contract.schema.json` | config (JSON Schema contract) | request-response (validated document) | `schemas/demo1a_target_contract.schema.json` | exact |
| `schemas/demo1b_live_assessment_package.schema.json` | config (JSON Schema contract) | request-response (validated document) | `schemas/demo1a_assessment_package.schema.json` | exact |
| `src/hayes_verify/demo1b_contracts.py` | service (schema loader/validator) | transform (load → validate → error list) | `src/hayes_verify/demo1a_contracts.py` (read-only reference; **never edited**) | exact |
| `tests/test_demo1b_live_target_contract_schema.py` | test (negative-control suite) | request-response | `tests/test_demo1a_target_contract_schema.py` | exact |
| `tests/test_demo1b_live_assessment_package_schema.py` | test (negative-control suite) | request-response | `tests/test_demo1a_assessment_package_schema.py` | exact |
| `tests/test_demo1b_review_gate_record.py` | test (governance/checkpoint structural suite) | event-driven (gate record shape, pre/post ruling) | `tests/test_demo1a_w1_gate_record.py` | exact |
| `tests/fixtures/demo1b/contracts/*.json` | fixture (valid document) | file-I/O (read-only JSON fixture) | `tests/fixtures/demo1a/contracts/target_contract.valid.json`, `.../assessment_package.valid.json` | exact |
| `29-REVIEW-PACKET.md` | doc (governance packet) | event-driven (human-review artifact) | `28-REVIEW-PACKET.md` (mechanics), `21-REVIEW-PACKET.md` (constraint/test/RED table shape) | exact |
| `29-CHECKPOINT-CONTRACTS-GATE.md` | doc (blocking checkpoint record) | event-driven (ruling record, pre/post) | `28-CHECKPOINT-W1-GATE.md` | exact |

## Pattern Assignments

### `src/hayes_verify/demo1b_contracts.py` (service, transform)

**Analog:** `src/hayes_verify/demo1a_contracts.py` (530 lines) — **read-only reference; D29-01 forbids
editing it.** Mirror its shape into a new module; the only legitimate call *into* `demo1a_contracts`
is `demo1a_contracts.load_schema("demo1a_contract_defs.schema.json")` to reach the shared `$defs`.

**Module docstring / reproduction line convention** (`demo1a_contracts.py:1-27`):
```python
"""Loader and validator over this repository's own `schemas/demo1a_*` contract schemas.
...
Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_target_contract_schema.py
"""
```
The demo1b module's own docstring should state, symmetrically, that it never edits
`demo1a_contracts.py`, and that its one deliberate cross-module call is the read-only `load_schema`
call for the shared `$defs` file.

**Imports pattern** (`demo1a_contracts.py:29-40`):
```python
from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from hayes_verify.aa4_run_record_sink import serialize_record
```
For `demo1b_contracts.py`, add one further import: `from hayes_verify import demo1a_contracts` (used
only for its `load_schema` function, per the research's Objective 2 finding) — never import
`canonical_json_bytes` or `document_sha256` from `demo1a_contracts`; import `serialize_record`
directly from `aa4_run_record_sink` for any digest helper the demo1b module needs (D21-05: one
canonical-JSON definition, not two).

**Path/name-guard pattern** (`demo1a_contracts.py:42,59-84`, refuses a name before opening anything):
```python
SCHEMA_DIR: Final[Path] = Path(__file__).resolve().parents[2] / "schemas"

class ContractSchemaPathError(RuntimeError):
    """Raised -- never swallowed -- when a schema name resolves outside `SCHEMA_DIR`, or does not
    start `demo1a_`. ..."""

def _read_schema_bytes(name: str) -> bytes:
    if not name.startswith("demo1a_"):
        raise ContractSchemaPathError(f"schema name does not start 'demo1a_': {name!r}")
    resolved_dir = SCHEMA_DIR.resolve()
    candidate = (SCHEMA_DIR / name).resolve()
    if candidate != resolved_dir and resolved_dir not in candidate.parents:
        raise ContractSchemaPathError(
            f"schema name resolved outside the schema directory: {name!r} -> {candidate}"
        )
    return candidate.read_bytes()
```
`demo1b_contracts.py`'s own `_read_schema_bytes`-equivalent must require the `demo1b_` prefix instead
(never `demo1a_`) — this private guard is why `demo1b_contracts.py` cannot call
`demo1a_contracts._read_schema_bytes` directly for its own files, and must not call it for
`demo1a_`-prefixed ones either except through the public `load_schema` wrapper.

**Core loader/registry/validator pattern** (`demo1a_contracts.py:87-135`):
```python
def load_schema(name: str) -> dict:
    """Decode and parse the named schema, fresh from disk on every call."""
    return json.loads(_read_schema_bytes(name).decode("utf-8-sig"))

def load_contract_schemas() -> dict[str, dict]:
    return {name: load_schema(name) for name in CONTRACT_SCHEMA_NAMES}

def build_registry(schemas: Mapping[str, dict] | None = None) -> Registry:
    if schemas is None:
        schemas = load_contract_schemas()
    resources = []
    for schema in schemas.values():
        schema_id = schema.get("$id")
        if not schema_id:
            raise ValueError(f"schema has no $id: {schema!r}")
        resources.append((schema_id, Resource.from_contents(schema)))
    return Registry().with_resources(resources)

def schema_errors(
    schema_name: str, document: dict, *, schemas: Mapping[str, dict] | None = None
) -> list[str]:
    resolved_schemas = load_contract_schemas() if schemas is None else schemas
    registry = build_registry(resolved_schemas)
    validator = Draft202012Validator(resolved_schemas[schema_name], registry=registry)
    return sorted(
        f"{error.json_path}: {error.message}" for error in validator.iter_errors(document)
    )

def target_contract_errors(
    document: dict, *, schemas: Mapping[str, dict] | None = None
) -> list[str]:
    return schema_errors(TARGET_CONTRACT_SCHEMA_NAME, document, schemas=schemas)
```
For `demo1b_contracts.py`: a `CONTRACT_SCHEMA_NAMES` tuple naming only the two new `demo1b_*.schema.json`
files (the shared `demo1a_contract_defs.schema.json` is read via `demo1a_contracts.load_schema`, not
listed in a demo1b-local name tuple that would trip the `demo1b_`-only prefix guard), and two public
functions named analogously — e.g. `live_target_contract_errors`, `live_assessment_package_errors` —
each a thin wrapper over a local `schema_errors`-equivalent, `schemas=` seam included (this is the seam
every load-bearing negative-control "weakened defs" test needs — see below).

**Error handling convention:** no `try/except` anywhere in `demo1a_contracts.py` — errors are raised
directly (`ContractSchemaPathError`, `ValueError`) or surfaced as a sorted list of
`"{json_path}: {message}"` strings from `iter_errors`. Mirror this: raise, never swallow; return
validation errors as data, never as exceptions.

**Digest helper (only if the demo1b module needs one)** (`demo1a_contracts.py:515-530`):
```python
def canonical_json_bytes(document: dict) -> bytes:
    return serialize_record(document).encode("utf-8")

def document_sha256(document: dict) -> str:
    return hashlib.sha256(canonical_json_bytes(document)).hexdigest()
```
If `demo1b_contracts.py` needs the same, reimplement these two lines locally against the directly
imported `serialize_record` — never import `canonical_json_bytes` from `demo1a_contracts` (Don't
Hand-Roll table, RESEARCH.md).

---

### `schemas/demo1b_live_target_contract.schema.json` (config, request-response)

**Analog:** `schemas/demo1a_target_contract.schema.json` (29 lines, read in full):
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://hayes-verify.local/schemas/demo1a_target_contract.schema.json",
  "title": "DEMO-1A target contract (CONTRACT-01)",
  "description": "Repository identity is the commit SHA alone: ... authority_domain is pinned DEMO_1A_FIXTURES_ONLY and repository.repository_kind is pinned FIXTURE_REPOSITORY, so a live repository kind is a contract change for a later phase's own review, not a value this schema admits.",
  "type": "object",
  "additionalProperties": false,
  "required": ["schema_version", "contract_kind", "authority_domain", "target_id", "repository"],
  "properties": {
    "schema_version": { "const": "1.0.0" },
    "contract_kind": { "const": "DEMO1A_TARGET_CONTRACT" },
    "authority_domain": { "const": "DEMO_1A_FIXTURES_ONLY" },
    "target_id": { "$ref": "demo1a_contract_defs.schema.json#/$defs/target_id" },
    "repository": {
      "type": "object",
      "additionalProperties": false,
      "required": ["repository_kind", "repository_name", "commit_sha"],
      "properties": {
        "repository_kind": { "const": "FIXTURE_REPOSITORY" },
        "repository_name": {
          "type": "string",
          "allOf": [ { "$ref": "demo1a_contract_defs.schema.json#/$defs/no_control_characters" } ],
          "pattern": "^[a-z0-9][a-z0-9._-]{0,99}$"
        },
        "commit_sha": { "$ref": "demo1a_contract_defs.schema.json#/$defs/commit_sha" }
      }
    }
  }
}
```
The demo1b live target contract is a genuinely **new shape** (D29-08/09/10), not a field-for-field
mirror — but it must copy this file's *conventions* exactly: `additionalProperties: false` at every
object level (root, `repository`, and every new nested reference object per D29-10's "holds at every
object level" instruction — see Pitfall 3 in RESEARCH.md); a `contract_kind` const and an
`authority_domain` const, both distinct from the demo1a values so no cross-validation is possible
(D29-10); `commit_sha` reached via `$ref` into the shared `demo1a_contract_defs.schema.json#/$defs/commit_sha`
(never restated) for the ruled SHA `42aa362c76980a934fbaa470e603b48c7ef4b0b7`; every variable-length
string field carrying the `no_control_characters` `$ref` (Pitfall 4).

**Shared `$defs` to `$ref` into** (`schemas/demo1a_contract_defs.schema.json`, full file read, 163
lines) — the entries most relevant to the demo1b target contract:
```json
"commit_sha": {
  "type": "string",
  "pattern": "^[0-9a-f]{40}$",
  "minLength": 40,
  "maxLength": 40,
  "description": "Exactly forty lowercase ASCII hex characters, no normalisation. minLength and maxLength are load-bearing beside the pattern: ..."
}
```
```json
"no_control_characters": {
  "not": { "type": "string", "pattern": "[\\u0000-\\u001F\\u007F]" },
  "description": "CR-01 (21-10): closes the acceptance ... a pattern-only string field accepts a value with a trailing newline appended ..."
}
```
```json
"ruling_record_citation": {
  "type": "object",
  "additionalProperties": false,
  "required": ["path", "commit"],
  "properties": {
    "path": {
      "allOf": [
        { "$ref": "#/$defs/repository_relative_path" },
        { "pattern": "^[.]planning/" }
      ]
    },
    "commit": { "$ref": "#/$defs/commit_sha" }
  },
  "description": "D21-08: an approval's ruling_record cites a committed ruling record by repository-relative .planning/ path and exact 40-hex commit. ..."
}
```
`ruling_record_citation` already validates `{path, commit}` correctly for a `.planning/`-rooted path
plus a 40-hex commit — `$ref` it (via `allOf`) for both D29-08's authorization reference (path
`.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md`, commit
`e92a5c7ad69653a36d3b977fa19e79033edbba5c`, item ids `AUTHZ`/`SCOPE`) and D29-09's owner-approval
reference (same path/commit, item id `OWNER`), adding only a local closed `item`/`items` field per
reference object — never copy the whole `{path, commit}` shape (RESEARCH.md § Code Examples).

**Ruled target-tuple values to pin as consts** (re-read verbatim this session by the researcher from
`.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md`):
`repository_host: "github.com"`, `repository_owner: "oscarmackjr-twg"`, `repository_name: "RiskMVP"`
(three separate consts, never a URL — D29-10), SHA `42aa362c76980a934fbaa470e603b48c7ef4b0b7`.

**Positive-control fixture shape to mirror** (`tests/fixtures/demo1a/contracts/target_contract.valid.json`,
full file, 12 lines):
```json
{
  "authority_domain": "DEMO_1A_FIXTURES_ONLY",
  "contract_kind": "DEMO1A_TARGET_CONTRACT",
  "repository": {
    "commit_sha": "0123456789abcdef0123456789abcdef01234567",
    "repository_kind": "FIXTURE_REPOSITORY",
    "repository_name": "demo1a-fixture-repository"
  },
  "schema_version": "1.0.0",
  "target_id": "TARGET-demo1a-fixture"
}
```
The demo1b live fixture under `tests/fixtures/demo1b/contracts/` should carry the *real* ruled values
(the SHA, the three repository consts, the authorization/owner references), not synthetic
placeholders — this fixture doubles as documentation of what the schema actually admits.

---

### `schemas/demo1b_live_assessment_package.schema.json` (config, request-response)

**Analog:** `schemas/demo1a_assessment_package.schema.json` (322 lines; root + `$defs.evidence_record`
read directly, offsets 1-140). D29-02 requires this file to be **field-for-field identical** to the
demo1a package schema except at exactly seven declared JSON pointers.

**Root shape** (`schemas/demo1a_assessment_package.schema.json:1-52`):
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://hayes-verify.local/schemas/demo1a_assessment_package.schema.json",
  "title": "DEMO-1A assessment package (CONTRACT-03)",
  "description": "... a live kind is a contract change for a later phase's own review ...",
  "type": "object",
  "additionalProperties": false,
  "required": [ "schema_version", "package_kind", "run_manifest", "target_binding",
    "authority_binding", "evidence_records", "control_results", "per_state_counts",
    "run_status", "unresolved_conditions", "human_review_conditions", "known_limitations" ],
  "properties": {
    "schema_version": { "const": "1.0.0" },
    "package_kind": { "const": "DEMO1A_ASSESSMENT_PACKAGE" },
    ...
  }
}
```
**`target_binding`** (`:128-137`, one of the seven declared-difference pointers):
```json
"target_binding": {
  "type": "object",
  "additionalProperties": false,
  "required": ["target_id", "target_contract", "target_contract_sha256"],
  "properties": {
    "target_id": { "$ref": "demo1a_contract_defs.schema.json#/$defs/target_id" },
    "target_contract": { "$ref": "demo1a_target_contract.schema.json" },
    "target_contract_sha256": { "$ref": "demo1a_contract_defs.schema.json#/$defs/sha256_hex" }
  }
}
```
Change only `target_contract`'s `$ref` filename to the new demo1b live target contract's filename.

**`evidence_record.source` — the marker pattern** (`:168-174`, the other primary declared-difference
pointer):
```json
"source": {
  "type": "string",
  "maxLength": 400,
  "pattern": "^fixture:[^ \\t\\r\\n]+$",
  "allOf": [ { "$ref": "demo1a_contract_defs.schema.json#/$defs/no_control_characters" } ],
  "description": "T-21-24: every v4.0 evidence record's source is marked fixture: so it can never be read as live evidence."
}
```
The demo1b equivalent (D29-04) changes only `pattern` to `"^live_github_api:[^ \\t\\r\\n]+$"` and the
`description`; `maxLength: 400` and the `no_control_characters` `$ref` stay byte-identical, per D29-04's
explicit "keeps the same rules as `fixture:`."

**The seven declared-difference JSON pointers (D29-02's exhaustive list — the planner's structural test
asserts the symmetric diff equals exactly these):**

| JSON Pointer | demo1a value | demo1b value |
|---|---|---|
| `/$id` | `.../demo1a_assessment_package.schema.json` | `.../demo1b_live_assessment_package.schema.json` |
| `/title` | `"DEMO-1A assessment package (CONTRACT-03)"` | new title naming Phase 29/DEMO-1B |
| `/description` | fixture-scoped description | cites the demo1a schema, names Phase 29 as the later review (D29-03) |
| `/properties/package_kind/const` | `"DEMO1A_ASSESSMENT_PACKAGE"` | `"DEMO1B_LIVE_ASSESSMENT_PACKAGE"` (D29-07) |
| `/$defs/target_binding/properties/target_contract/$ref` | `"demo1a_target_contract.schema.json"` | new demo1b live target contract filename |
| `/$defs/evidence_record/properties/source/pattern` | `"^fixture:[^ \\t\\r\\n]+$"` | `"^live_github_api:[^ \\t\\r\\n]+$"` (D29-04) |
| `/$defs/evidence_record/properties/source/description` | cites "T-21-24" fixture framing | names the live marker and Phase 29 |

**Declared-set structural-equality test style to reuse** (`tests/test_demo1a_certification.py:94-130,
244-259` — style reference, not a direct analog for this phase's diff, but the exact discipline to
follow):
```python
EXPECTED_GROUP_PATHS: Final[dict[str, tuple[str, ...]]] = {
    "contracts": (
        "schemas/demo1a_adoption_manifest.schema.json",
        # ... a literal, hand-declared tuple ...
    ),
}

def _derived_group_paths() -> dict[str, tuple[str, ...]]:
    """Read-only: independently re-derived from a `git ls-files` pattern -- never from
    EXPECTED_GROUP_PATHS itself."""
    return { "contracts": tuple(sorted((*_ls_files("schemas/demo1a_*.schema.json"),
        "src/hayes_verify/demo1a_contracts.py"))) }
```
Apply the same "hand-declared literal tuple, independently re-derived, asserted equal" discipline to a
`(json_pointer, leaf_value)`-collecting walk over both parsed package schemas, asserting the symmetric
difference equals exactly the seven-pointer tuple above — **not** a generic deep-diff with no declared
set (RESEARCH.md's own Don't-Hand-Roll and threat-model-rule warnings apply directly here).

---

### `tests/test_demo1b_live_target_contract_schema.py` (test, negative-control suite)

**Analog:** `tests/test_demo1a_target_contract_schema.py` (675 lines; header, positive-control,
load-bearing legs, and the undeclared-key/`$ref`-resolution sections read directly, lines 1-135 and
238-380).

**Module docstring — the negative-control discipline to state and follow verbatim**
(`tests/test_demo1a_target_contract_schema.py:1-24`):
```python
"""CONTRACT-01 negative controls: the target contract binds repository identity to an exact
40-hex commit SHA, resolved through a cross-file `$ref` against the shared `$defs` schema
(D21-06), with `additionalProperties: false` at every object level.

Every rejection test mutates a `copy.deepcopy` of the committed valid fixture by exactly one
targeted change -- never a hand-typed document -- so a passing test proves the SCHEMA rejects
that mutation, not that some hand-built object was already invalid. The positive control
(`test_the_valid_target_contract_fixture_validates_with_zero_errors`) is what makes every
rejection test meaningful: without it, every rejection test below could be passing because the
schema rejects everything.

The `_weakened_defs` legs are the load-bearing proof CLAUDE.md's threat-model rule requires: a
mitigation that removes its own constraint and observes the invalid document accepted, rather
than merely asserting that a constraint exists.
...
The undeclared-key controls were observed RED against a working copy of
`schemas/demo1a_target_contract.schema.json` with `repository.additionalProperties` removed by
hand, then the schema was restored by hand -- see `21-RED-OBSERVATIONS.md` § 21-01 Task 2 for the
quoted run.
"""
```

**Imports** (`:31-43`):
```python
from __future__ import annotations

import copy
import json
from collections.abc import Mapping
from pathlib import Path
from typing import Final

import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_contracts as c
from hayes_verify.aa4_run_record_sink import serialize_record
```
For the demo1b test file: `from hayes_verify import demo1b_contracts as c` (import alias `c`, same
convention), plus `demo1a_contracts` only if a cross-schema negative control is needed (it is, per
LCONTRACT-02: "fixture constants still refuse a live tuple").

**Fresh-fixture-copy helper** (`:65-67`):
```python
def _valid() -> dict:
    """A fresh `json.loads` of the committed valid fixture -- never a shared mutable object."""
    return json.loads(FIXTURE_PATH.read_bytes().decode("utf-8"))
```

**The `_weakened_defs` load-bearing-proof seam** (`:70-79`, the pattern that makes a `mitigate` row
satisfy CLAUDE.md's threat-model rule):
```python
def _weakened_defs(pointer_keys: tuple[str, ...]) -> dict[str, dict]:
    """A deep copy of `load_contract_schemas()` with the named keys deleted from
    `$defs.commit_sha` in the shared defs schema -- the seam the load-bearing legs use to prove a
    constraint is what makes a negative control fire, by removing it and observing the invalid
    document accepted."""
    schemas = copy.deepcopy(c.load_contract_schemas())
    commit_sha_def = schemas[c.CONTRACT_DEFS_SCHEMA_NAME]["$defs"]["commit_sha"]
    for key in pointer_keys:
        commit_sha_def.pop(key, None)
    return schemas
```

**Positive control** (`:87-88`):
```python
def test_the_valid_target_contract_fixture_validates_with_zero_errors() -> None:
    assert c.target_contract_errors(_valid()) == []
```

**One mutation → one rejection → one load-bearing proof, paired** (`:96-112`):
```python
@pytest.mark.parametrize("branch_name", ["main", "feature/demo1a", "refs/heads/main"])
def test_a_target_contract_naming_a_branch_is_rejected(branch_name: str) -> None:
    document = _valid()
    document["repository"]["commit_sha"] = branch_name
    errors = c.target_contract_errors(document)
    assert errors, f"branch name accepted: {branch_name!r}"
    assert all(error.startswith("$.repository.commit_sha: ") for error in errors), errors


def test_the_commit_sha_constraint_is_load_bearing() -> None:
    """With `pattern`, `minLength` and `maxLength` removed from an in-memory copy of the shared
    defs schema, the same branch-name document validates with zero errors -- proving the
    rejection above fires because of that constraint, not for some unrelated reason."""
    document = _valid()
    document["repository"]["commit_sha"] = "main"
    weakened = _weakened_defs(("pattern", "minLength", "maxLength"))
    assert c.target_contract_errors(document, schemas=weakened) == []
```

**Every-object-level undeclared-key sweep** (`:245-279`, generic path-walk + injection):
```python
def _dict_node_paths(document: dict) -> list[tuple[str, ...]]:
    paths: list[tuple[str, ...]] = []
    def _walk(node: object, path: tuple[str, ...]) -> None:
        if isinstance(node, dict):
            paths.append(path)
            for key, value in node.items():
                _walk(value, path + (key,))
    _walk(document, ())
    return paths

def _inject_at(document: dict, path: tuple[str, ...], key: str, value: object) -> dict:
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path:
        target = target[segment]
    target[key] = value
    return mutated

def test_every_object_level_rejects_an_undeclared_key() -> None:
    base = _valid()
    paths = _dict_node_paths(base)
    assert len(paths) == 2, paths  # the root document, and `repository`
    for path in paths:
        mutated = _inject_at(base, path, "unexpected_extra_key", "intruder")
        errors = c.target_contract_errors(mutated)
        assert errors, f"undeclared key accepted at {path or ('<root>',)}"
```
The demo1b target contract will have **more** than 2 dict-node paths (D29-08/09's reference objects,
the repository object) — update the asserted count to match the new shape's actual node count; do not
copy `2` blindly.

**Undeclared-key ban's own load-bearing proof** (`:322-331`):
```python
def test_the_undeclared_key_ban_is_load_bearing() -> None:
    document = _valid()
    document["unexpected_extra_key"] = "intruder"
    schemas = copy.deepcopy(c.load_contract_schemas())
    del schemas[c.TARGET_CONTRACT_SCHEMA_NAME]["additionalProperties"]
    assert c.target_contract_errors(document, schemas=schemas) == []
```

**Cross-contract negative control for LCONTRACT-02** ("the fixture constants still refuse a live
tuple") is not literally present in this analog (demo1a has no live counterpart yet) but follows the
same mutation shape: take a valid demo1b live-target document, validate it against the **unmodified**
`demo1a_target_contract_errors` (imported from `demo1a_contracts`, never edited) and assert rejection
— mirroring D29-06's "no code gate is added" principle, enforced entirely by each schema's own
unmodified `const`s (`authority_domain`, `contract_kind` / `repository_kind`).

**RED evidence recording convention** (docstring reference + `.planning/phases/21-.../21-RED-OBSERVATIONS.md`
§ 21-01 Task 2, and the Phase-28 equivalent `28-RED-OBSERVATIONS.md` — see § Shared Patterns below for
the exact ledger shape to reuse).

---

### `tests/test_demo1b_live_assessment_package_schema.py` (test, negative-control suite)

**Analog:** `tests/test_demo1a_assessment_package_schema.py` (786 lines) — same negative-control
discipline as the target-contract test file (fresh `_valid()` fixture copy, `_weakened_defs`-style
load-bearing legs, `copy.deepcopy` mutation-by-exactly-one-change). Reuse the same helper shapes shown
above; the two behaviors this file must add beyond the target-contract analog:

1. **Bidirectional cross-marker negative control (D29-06, Pitfall 6 in RESEARCH.md)** — two distinct
   named tests, not one:
   - A `fixture:`-marked evidence record inside an otherwise-valid demo1b live package is rejected by
     `demo1b_contracts.live_assessment_package_errors` (or equivalent).
   - A `live_github_api:`-marked evidence record inside an otherwise-valid demo1a package is rejected
     by the **unmodified** `demo1a_contracts.assessment_package_errors` — proving the existing,
     untouched `pattern: "^fixture:..."` already refuses the new marker, with no code gate added.
2. **D29-02's declared-paths structural-equality test** — see the demo1b package schema section above
   for the exact seven-pointer tuple and the `EXPECTED_GROUP_PATHS`-style discipline to follow.

---

### `tests/test_demo1b_review_gate_record.py` (test, governance structural suite)

**Analog:** `tests/test_demo1a_w1_gate_record.py` (713 lines; header and `test_checkpoint_*` function
names enumerated).

**Module docstring — states exactly what the suite proves and does not prove**
(`tests/test_demo1a_w1_gate_record.py:1-31`):
```python
"""DIAG-04: the pinned gate constants and structural checkpoint test family for Phase 28's
blocking W1 gate -- the two independent items (TRANSPORT, CRITERION), their questions, offered
option labels and consequence descriptions, all pinned by the planner under D28-11 so nothing can
be reworded at ask time.

**What this file proves, and what it cannot prove.** `28-CHECKPOINT-W1-GATE.md` is a skeleton:
each item reads `NOT YET ASKED` / `NOT YET RULED`, written by an executor that rules on nothing.
This module proves the skeleton's *shape* ... None of this proves a future ruling is *authentic*
-- no test can. Authenticity is what the human checkpoint itself is for (CLAUDE.md Section Human
checkpoints); this module only proves the record's *shape* is honest about which items have been
ruled on and which have not, both before and after a ruling.

**This module never writes the record or the packet.** Every tampered or fully-ruled variant
below is built in memory ... and discarded.

**Reuse note.** `_item_sections`, `_option_lines`, `_question_item_sections`,
`_record_asked_question`, `_record_offered_options_line`, `_ruling_body_problems`,
`_synthetic_ruling_body`, `ruled_selection` and `ruled_notes` are imported from
`test_demo1a_certification_gate_record` unchanged: each walks the record/packet grammar by regex
alone ... `_ruled_variant`, `_synthetic_record` and the packet fidelity helpers below are local,
deliberately not imported, because their Phase 27 originals take a `certification` dict and derive
their item set from it, which this gate has no equivalent of.
"""
```
For `tests/test_demo1b_review_gate_record.py`: state the same — confirm which generic helpers from
`test_demo1a_certification_gate_record.py` are actually item-id-generic before reusing them (do not
assume; RESEARCH.md flags this explicitly), and write a local equivalent, disclosed in the SUMMARY, for
any that are not.

**The structural test family to mirror (function names, `tests/test_demo1a_w1_gate_record.py:429-713`):**
```
test_checkpoint_record_names_both_items_exactly_once_in_order
test_checkpoint_every_item_has_exactly_one_developer_ruling_section
test_checkpoint_every_ruling_section_is_unruled_or_carries_verbatim_provenance
test_checkpoint_shape_check_fires_on_a_malformed_ruling
test_checkpoint_record_shape_check_fires_on_a_malformed_ruled_record
test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled
test_checkpoint_every_asked_item_records_its_pinned_question_and_options
test_checkpoint_asked_item_check_fires_on_an_altered_question_or_label
test_checkpoint_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other
test_checkpoint_asked_item_check_fires_on_other_with_empty_quoted_notes
test_checkpoint_no_label_description_or_question_carries_a_recommendation
test_checkpoint_every_header_is_at_most_twelve_characters
test_checkpoint_record_states_it_is_never_auto_approvable
test_checkpoint_packet_opens_prepared_by_an_agent_ruling_on_nothing
test_checkpoint_packet_presents_both_items_verbatim
test_checkpoint_packet_fidelity_check_fires_on_a_dropped_or_altered_row
test_checkpoint_every_packet_header_is_at_most_twelve_characters
test_checkpoint_packet_fidelity_check_fires_on_appended_header_or_question_text
test_checkpoint_packet_states_exit_code_only_beside_run_status
test_checkpoint_packet_carries_every_required_statement
```
Rename for Phase 29's own two items (e.g. `CONTRACT_TARGET`, `CONTRACT_PACKAGE` in place of
`TRANSPORT`, `CRITERION`) but keep the same 15-20 function shape: name-and-order, exactly-one-ruling-
section-per-item, malformed-ruling detection (a "fires on a malformed X" test is itself the
load-bearing proof for D29-11's own threat-model row), unruled-state parsing via
`ruling_record_problems` (`src/hayes_verify/demo1a_profile_consumption_gate.py:171-208`, imported
unmodified — this function is generic over section headings, not over a fixed item-id set), no
recommendation-carrying label, header length, and packet-fidelity checks.

**RED evidence recording for this file itself:** `28-RED-OBSERVATIONS.md` § "28-06 Task 1 -- the gate
is reached and not performed" records the exact background-test-run summary lines
(`tests/test_demo1a_w1_gate_record.py -> 15 passed in 0.26s`) — use the same one-line-per-file
"`<file> -> <pytest summary line>`" convention for Phase 29's own RED-OBSERVATIONS ledger.

---

### `tests/fixtures/demo1b/contracts/*.json` (fixture, file-I/O)

**Analog:** `tests/fixtures/demo1a/contracts/target_contract.valid.json` (12 lines, full file above)
and `tests/fixtures/demo1a/contracts/assessment_package.valid.json`. Layout is Claude's discretion
(CONTEXT.md), constrained only to "creates nothing under `tests/fixtures/demo1a/` or `schemas/demo1a_*`."
Recommended: mirror the demo1a directory shape exactly —
`tests/fixtures/demo1b/contracts/target_contract.valid.json`,
`tests/fixtures/demo1b/contracts/assessment_package.valid.json` — each a single valid document the
negative-control tests `copy.deepcopy` and mutate, never a hand-typed document per test.

---

### `29-REVIEW-PACKET.md` (doc, event-driven governance artifact)

**Mechanics analog:** `.planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-PACKET.md` (full
file read). **Constraint/test/RED table shape analog:** `.planning/phases/21-contracts-the-contracts-review-gate/21-REVIEW-PACKET.md`
§ C1 (lines 72-93 read directly).

**Opening disclaimer convention** (`28-REVIEW-PACKET.md:1-7`):
```markdown
**Prepared by an agent. It rules on nothing.** This is Phase 28's packet for the blocking W1 gate:
the two items the developer must rule on before v4.1 can proceed past its first phase, so they can
be ruled on from the committed diagnosis record and prediction rather than from an agent's summary
of them. Every figure below comes from ... and `tests/test_demo1a_w1_gate_record.py` fails if a
question, label or description here is dropped or altered. Nothing here is a ruling, a
recommendation or a default.
```

**Per-contract section shape to reproduce** (`21-REVIEW-PACKET.md:72-93`):
```markdown
## C1 — Target contract (CONTRACT-01)

**Schema:** `schemas/demo1a_target_contract.schema.json`, `$id`
`https://hayes-verify.local/schemas/demo1a_target_contract.schema.json`. Shared definitions:
`schemas/demo1a_contract_defs.schema.json`, `$id` `https://hayes-verify.local/schemas/demo1a_contract_defs.schema.json`.

**Fixture:** `tests/fixtures/demo1a/contracts/target_contract.valid.json` -- synthetic, `target_id`
`TARGET-demo1a-fixture`, `repository.commit_sha` `0123456789abcdef0123456789abcdef01234567`.

**What the shape says.** ...

**Every constraint, its named test and where it fired RED:**

| Constraint | Named test | RED evidence |
|---|---|---|
| `commit_sha` is exactly forty lowercase hex characters, no more, no less | `test_a_forty_hex_sha_boundary_accepts_forty_and_rejects_thirty_nine_and_forty_one` | `21-RED-OBSERVATIONS.md` § 21-01 Task 1 |
```
D29-11 needs exactly this three-column table (`Constraint | Named test | RED evidence`) reproduced for
each of Phase 29's two contracts (the live target contract and the live package schema), naming every
newly admitted shape and every refusal, including the two D29-06 cross-marker directions and the
D29-02 structural-equality proof.

**"Already ruled, not asked again" section** (`28-REVIEW-PACKET.md:33-57`) — carries forward prior
rulings this phase inherits without re-opening (the Phase 27 gate rulings, the v4.1 start rulings) —
Phase 29's packet needs an equivalent section citing the Phase 27 DEMO-1B gate ruling (TARGET, SHA,
OWNER, AUTHZ, SCOPE) and CLAUDE.md's protected-checkpoint rule, since D29-08/09's consts derive
directly from that record.

**"Questions as they will be asked" section** (`28-REVIEW-PACKET.md:102-122`) — verbatim question text,
header (≤12 chars per the structural test), and option labels, reproduced exactly as the orchestrator's
`AskUserQuestion` will ask them; the packet-fidelity test asserts this section matches the later
material sections word-for-word.

---

### `29-CHECKPOINT-CONTRACTS-GATE.md` (doc, blocking checkpoint record)

**Analog:** `.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md` (full file
read, 75 lines).

**Full skeleton shape to mirror** (`28-CHECKPOINT-W1-GATE.md:1-47`, the invariant preamble every gate
record in this repository carries):
```markdown
# Phase 28 -- W1 Blocking Gate Checkpoint Record

**What this record is (...).** ...

**Written by an agent; every unasked or unruled field is unruled on purpose.** Every field below
reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately by the executor that
wrote this skeleton. Nothing here is a developer ruling ... (CLAUDE.md Section Human checkpoints:
"If a checkpoint has not been performed, the correct record is that it has not been performed.").

**Only the orchestrator writes a ruling field, and only verbatim.** ...

**Committed alone, before any tracking write.** ...

**A partial ruling closes only what it covers (...).** ...

**Never auto-approvable.** This checkpoint carries `gate="blocking"` and is never satisfied by
agent-authored text. It is never auto-approved, whatever `workflow.auto_advance`, ... An executor
that reaches the checkpoint task halts and returns; it does not call `AskUserQuestion` and it does
not write to this file.

**Where the material lives.** Everything the developer reviews ... is in `...-REVIEW-PACKET.md`,
referenced item by item below. This record carries no duplicate of that material; it carries only
each item's question, options and ruling.
```

**Per-item section shape** (`28-CHECKPOINT-W1-GATE.md:48-60`):
```markdown
## TRANSPORT — Whether v4.1 proceeds to the live transport

**Presented in:** 28-REVIEW-PACKET.md § TRANSPORT

**Question as asked:** ...

**Options offered, in order:** `Proceed to transport`; `Hold for new EMS pin`; `End v4.1 at W1`

### Developer Ruling

**Option selected (verbatim):** "Proceed to transport"
**Free-text notes (verbatim):** none
**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-27; not relayed through any subagent.
```
Phase 29's record needs two such sections (CONTRACT_TARGET / CONTRACT_PACKAGE or similarly named),
each with the `NOT YET ASKED` / `NOT YET RULED` skeleton state until the orchestrator's own
`AskUserQuestion` rules it — the executor at the `checkpoint:human-verify gate="blocking"` task does
**nothing but return** `## CHECKPOINT REACHED` (`28-06-PLAN.md:161-169`), mirroring T-28-40's mitigation
exactly.

---

## Shared Patterns

### The `$ref` vacuity trap — never validate without an explicit registry
**Source:** `src/hayes_verify/demo1a_contracts.py:8-14` (module docstring)
**Apply to:** `demo1b_contracts.py` and every test in `tests/test_demo1b_*.py` that constructs its own
`Draft202012Validator`.
```python
# demo1a_contracts.py:8-14 (docstring, quoted verbatim)
# Draft202012Validator(schema).validate(record) with no `registry=` argument *raises*
# _WrappedReferencingError: Unresolvable for any record that reaches a $ref'd key at all --
# including a well-formed one -- while a record *missing* that key validates cleanly under the
# same broken construction. Every public validator function in this module passes `registry=`
# explicitly.
```
Always pass `registry=build_registry(...)` (or the demo1b-local equivalent) — never
`Draft202012Validator(schema)` alone.

### Every string field's length must be pinned or control-character-guarded
**Source:** `schemas/demo1a_contract_defs.schema.json:7-19` (`commit_sha`, `no_control_characters`)
**Apply to:** every new string field in both demo1b schemas.
```json
"commit_sha": {
  "type": "string", "pattern": "^[0-9a-f]{40}$", "minLength": 40, "maxLength": 40,
  "description": "... minLength and maxLength are load-bearing beside the pattern: Python re lets $ match immediately before a trailing newline, so a pattern-only check accepts a 40-hex value followed by a newline (measured 2026-09-17)."
}
```
Fixed-length fields need `minLength`/`maxLength` matching the pattern's own bound; variable-length
fields (like the `live_github_api:` marker) need the `no_control_characters` `$ref` instead.

### `additionalProperties: false` at every object level, no exceptions
**Source:** `schemas/demo1a_target_contract.schema.json:7,16` (root and `repository`, each declared
separately)
**Apply to:** every object-typed subschema in both new demo1b schemas — root, `repository`, and every
new D29-08/09 reference object.

### One canonical-JSON definition, never restated
**Source:** `src/hayes_verify/demo1a_contracts.py:515-521`, `hayes_verify/aa4_run_record_sink.serialize_record`
**Apply to:** any digest helper `demo1b_contracts.py` adds — import `serialize_record` directly, never
copy `demo1a_contracts.canonical_json_bytes` or reimplement `json.dumps`.

### Negative-control discipline: mutate a fresh copy of a committed valid fixture, one change at a time
**Source:** `tests/test_demo1a_target_contract_schema.py:1-24, 65-67`
**Apply to:** every `tests/test_demo1b_*_schema.py` file.
- `_valid()` returns a fresh `json.loads` of the committed fixture (never a shared mutable object).
- Every rejection test does exactly one `copy.deepcopy` + one targeted mutation, then asserts `errors`
  is non-empty and (where meaningful) that every error's `json_path` prefix names the mutated field.
- Every constraint that has a rejection test also has a paired "is load bearing" test using a
  `_weakened_defs`-style in-memory schema mutation (deleting the constraint's own keys) that proves the
  mutation validates cleanly *without* the constraint — this pairing is what makes a `mitigate`
  threat-model row satisfy CLAUDE.md's "name what enforces it" rule.

### RED-evidence ledger convention
**Source:** `.planning/phases/28-w1-diagnosis-blocking-ruling/28-RED-OBSERVATIONS.md` (full file, 68
lines) and `.planning/phases/21-contracts-the-contracts-review-gate/21-RED-OBSERVATIONS.md`
**Apply to:** `29-RED-OBSERVATIONS.md` (new file, append-only, per RED-OBSERVATIONS convention).
```markdown
**Eight background test-file runs, one at a time, each logged to the session scratchpad, final
summary line recorded verbatim:**

1. `tests/test_demo1a_w1_gate_record.py` -> `15 passed in 0.26s`
...
```
Every new negative-control test in Phase 29 needs its RED observation recorded this way — the exact
pytest summary line, or (for a schema constraint removed by hand to observe acceptance) the quoted
before/after run — cited by name from the review packet's constraint table, per D29-11.

### Blocking human checkpoint — executor returns, never asks
**Source:** `.planning/phases/28-w1-diagnosis-blocking-ruling/28-06-PLAN.md:161-169` (Task 2, the
`checkpoint:human-verify gate="blocking"` task itself)
**Apply to:** Phase 29's own final gate task.
An executor that reaches the blocking checkpoint task does **nothing but return**
`## CHECKPOINT REACHED` — it never calls `AskUserQuestion` and never edits
`29-CHECKPOINT-CONTRACTS-GATE.md`. Only the orchestrator, in the main session, asks each item
separately and writes the ruling verbatim.

## No Analog Found

None — every file in scope has a strong, recently-modified (Phase 21/27/28) exact-match analog in this
repository.

## Metadata

**Analog search scope:** `schemas/demo1a_*.schema.json`, `src/hayes_verify/demo1a_contracts.py`,
`tests/test_demo1a_target_contract_schema.py`, `tests/test_demo1a_assessment_package_schema.py`,
`tests/test_demo1a_w1_gate_record.py`, `tests/fixtures/demo1a/contracts/`,
`.planning/phases/28-w1-diagnosis-blocking-ruling/28-REVIEW-PACKET.md` and
`28-CHECKPOINT-W1-GATE.md`, `.planning/phases/21-contracts-the-contracts-review-gate/21-REVIEW-PACKET.md`.
**Files scanned:** 8 read in full or by targeted non-overlapping offset/limit passes (all ≤ 900 lines);
no file in this phase's analog set exceeded 2,000 lines.
**Pattern extraction date:** 2026-09-28
