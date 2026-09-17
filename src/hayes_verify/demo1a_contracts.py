"""Loader and validator over this repository's own `schemas/demo1a_*` contract schemas.

Never the frozen Wave 2D `contracts/` bundle (D3-16, `aa4_evidence_contract.py`'s own module
docstring): this module reads and validates only the DEMO-1A contract schemas that live under
this repository's own top-level `schemas/` directory -- the shared `$defs` schema
(`demo1a_contract_defs.schema.json`) and each contract schema that `$ref`s it.

**The `$ref` vacuity trap.** `Draft202012Validator(schema).validate(record)` with no `registry=`
argument *raises* `_WrappedReferencingError: Unresolvable` for any record that reaches a `$ref`'d
key at all -- including a well-formed one -- while a record *missing* that key validates cleanly
under the same broken construction (`aa4_evidence_contract.py:28-34`). Every public validator
function in this module passes `registry=` explicitly, following that module's own precedent, so
no negative test here can silently pass against a validator that is structurally broken for every
well-formed document.

**Canonical JSON.** `canonical_json_bytes` delegates to `aa4_run_record_sink.serialize_record` --
one canonical-JSON definition in this repository, not two (D21-05). This module never restates
that function's `json.dumps` call. This is drafted against the D21-05a recommendation
(`sort_keys=True`, `indent=2`, one trailing LF), a choice ruled only at the Phase 21 checkpoint.

This module never writes to disk, never opens a network socket, never spawns a subprocess, and
never invokes git.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_target_contract_schema.py
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from hayes_verify.aa4_run_record_sink import serialize_record

SCHEMA_DIR: Final[Path] = Path(__file__).resolve().parents[2] / "schemas"

CONTRACT_DEFS_SCHEMA_NAME: Final[str] = "demo1a_contract_defs.schema.json"
TARGET_CONTRACT_SCHEMA_NAME: Final[str] = "demo1a_target_contract.schema.json"
SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME: Final[str] = "demo1a_supported_control_profile.schema.json"

# 21-03 appends one more name -- the shared `$defs` file's own name is never appended here; it is
# read directly, but it is never validated against as a document schema itself.
CONTRACT_SCHEMA_NAMES: Final[tuple[str, ...]] = (
    CONTRACT_DEFS_SCHEMA_NAME,
    TARGET_CONTRACT_SCHEMA_NAME,
    SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME,
)


class ContractSchemaPathError(RuntimeError):
    """Raised -- never swallowed -- when a schema name resolves outside `SCHEMA_DIR`, or does not
    start `demo1a_`.

    Raising here is deliberate, mirroring `SchemaPathOutsideContractsBundleError`
    (`aa4_evidence_contract.py:82-89`): a schema name escaping this module's own capability
    boundary is a programming error at that boundary, not a governance condition.
    """


def _read_schema_bytes(name: str) -> bytes:
    """Return the raw bytes of `SCHEMA_DIR / name`.

    Refuses (raises `ContractSchemaPathError`) a name that does not start `demo1a_`, or a path
    that resolves outside the resolved `SCHEMA_DIR`, before opening anything. The structural twin
    of `aa4_evidence_contract._read_schema_bytes`, applied at this module's own boundary.
    """
    if not name.startswith("demo1a_"):
        raise ContractSchemaPathError(f"schema name does not start 'demo1a_': {name!r}")
    resolved_dir = SCHEMA_DIR.resolve()
    candidate = (SCHEMA_DIR / name).resolve()
    if candidate != resolved_dir and resolved_dir not in candidate.parents:
        raise ContractSchemaPathError(
            f"schema name resolved outside the schema directory: {name!r} -> {candidate}"
        )
    return candidate.read_bytes()


def load_schema(name: str) -> dict:
    """Decode and parse the named schema, fresh from disk on every call."""
    return json.loads(_read_schema_bytes(name).decode("utf-8-sig"))


def load_contract_schemas() -> dict[str, dict]:
    """Every name in `CONTRACT_SCHEMA_NAMES`, mapped to its loaded schema, read from disk on
    every call -- never cached, following the frozen-schema loader's own convention."""
    return {name: load_schema(name) for name in CONTRACT_SCHEMA_NAMES}


def build_registry(schemas: Mapping[str, dict] | None = None) -> Registry:
    """A `referencing.Registry` binding every schema in `schemas` under its own `$id` string.

    `schemas` defaults to `load_contract_schemas()`. Passing an explicit mapping is the seam every
    load-bearing negative-control leg uses to validate against a deliberately weakened in-memory
    copy of a schema, without touching the committed file on disk. Raises `ValueError` for any
    schema carrying no `$id`.
    """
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
    schema_name: str,
    document: dict,
    *,
    schemas: Mapping[str, dict] | None = None,
) -> list[str]:
    """Validation messages for `document` against `schemas[schema_name]`.

    `schemas` resolves to `load_contract_schemas()` when omitted. Each message is
    `f"{error.json_path}: {error.message}"`, sorted -- the same shape
    `aa4_evidence_contract.py` established, extended with the JSON Pointer prefix so a caller can
    tell which field failed without parsing the message text.
    """
    resolved_schemas = load_contract_schemas() if schemas is None else schemas
    registry = build_registry(resolved_schemas)
    validator = Draft202012Validator(resolved_schemas[schema_name], registry=registry)
    return sorted(
        f"{error.json_path}: {error.message}" for error in validator.iter_errors(document)
    )


def target_contract_errors(
    document: dict, *, schemas: Mapping[str, dict] | None = None
) -> list[str]:
    """Validation messages for `document` against the target-contract schema (CONTRACT-01)."""
    return schema_errors(TARGET_CONTRACT_SCHEMA_NAME, document, schemas=schemas)


def definition_errors(
    schema_name: str,
    definition: str,
    document: object,
    *,
    schemas: Mapping[str, dict] | None = None,
) -> list[str]:
    """Validation messages for `document` against one named `$defs` entry of `schemas[schema_name]`
    (21-02, D21-07).

    Builds `{"$ref": f"{schemas[schema_name]['$id']}#/$defs/{definition}"}` and validates against
    that one-key wrapper schema through the same `registry=` seam `schema_errors` uses -- the
    `profile_consumption_gate` module's approval-block check validates only the `approval`
    sub-shape this way, without re-validating the whole profile.
    """
    resolved_schemas = load_contract_schemas() if schemas is None else schemas
    registry = build_registry(resolved_schemas)
    wrapper = {"$ref": f"{resolved_schemas[schema_name]['$id']}#/$defs/{definition}"}
    validator = Draft202012Validator(wrapper, registry=registry)
    return sorted(
        f"{error.json_path}: {error.message}" for error in validator.iter_errors(document)
    )


def supported_control_profile_errors(
    document: dict, *, schemas: Mapping[str, dict] | None = None
) -> list[str]:
    """Validation messages for `document` against the supported-control profile schema
    (CONTRACT-02)."""
    return schema_errors(SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME, document, schemas=schemas)


# The closed set of semantic (post-schema) problem codes `profile_semantic_problems` can report,
# pinned so a test can assert the declared set never silently grows or shrinks (21-02 Task 2).
PROFILE_SEMANTIC_PROBLEM_CODES: Final[tuple[str, ...]] = (
    "PROFILE_CONTROL_ID_DUPLICATED",
    "PROFILE_CONTROLS_NOT_SORTED",
    "PROFILE_EVIDENCE_SOURCE_CLASS_UNDECLARED",
)


def profile_semantic_problems(profile: dict) -> list[str]:
    """Semantic problems in a schema-valid supported-control profile (CONTRACT-02).

    Called only on a document that has already passed `supported_control_profile_errors` with
    `[]` -- this function assumes `profile["controls"]` is a list of dicts each carrying
    `control_id` and `evidence_source_classes`, and `profile["evidence_source_classes"]` is a
    list of strings. Returns sorted `"<CODE>: <detail>"` strings, one per problem found: a
    repeated `control_id` (`PROFILE_CONTROL_ID_DUPLICATED`); `controls` not in ascending
    `control_id` order (`PROFILE_CONTROLS_NOT_SORTED`); a control naming an evidence-source class
    the root `evidence_source_classes` array does not declare
    (`PROFILE_EVIDENCE_SOURCE_CLASS_UNDECLARED`).
    """
    problems: list[str] = []
    controls = profile.get("controls", [])
    control_ids = [control.get("control_id") for control in controls]

    seen: set[object] = set()
    duplicated: set[object] = set()
    for control_id in control_ids:
        if control_id in seen:
            duplicated.add(control_id)
        seen.add(control_id)
    for control_id in sorted(duplicated):
        problems.append(f"PROFILE_CONTROL_ID_DUPLICATED: {control_id}")

    if control_ids != sorted(control_ids):
        problems.append(f"PROFILE_CONTROLS_NOT_SORTED: {control_ids}")

    declared_classes = set(profile.get("evidence_source_classes", []))
    for control in controls:
        control_id = control.get("control_id")
        for evidence_class in control.get("evidence_source_classes", []):
            if evidence_class not in declared_classes:
                problems.append(
                    f"PROFILE_EVIDENCE_SOURCE_CLASS_UNDECLARED: {control_id} names "
                    f"{evidence_class!r}, not declared in the profile's evidence_source_classes"
                )

    return sorted(problems)


def supported_control_profile_problems(document: dict) -> list[str]:
    """Schema errors if any, else semantic problems (CONTRACT-02).

    Never both: a schema-invalid document's semantic problems are not computed, because
    `profile_semantic_problems` assumes a schema-valid shape.
    """
    schema_problems = supported_control_profile_errors(document)
    if schema_problems:
        return schema_problems
    return profile_semantic_problems(document)


def canonical_json_bytes(document: dict) -> bytes:
    """The canonical-JSON bytes of `document`.

    Delegates to `aa4_run_record_sink.serialize_record` (D21-05) -- this module never restates
    its `json.dumps` call, so the contracts and the sealed run records share one canonicalisation.
    """
    return serialize_record(document).encode("utf-8")


def document_sha256(document: dict) -> str:
    """The sha256 hex digest of `canonical_json_bytes(document)`.

    Insertion-order independent, because it is derived from the sorted-key serialization, never
    from `document`'s own dict iteration order (D21-06 edge: ordering).
    """
    return hashlib.sha256(canonical_json_bytes(document)).hexdigest()
