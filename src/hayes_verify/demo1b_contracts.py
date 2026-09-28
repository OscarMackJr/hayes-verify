"""Loader and validators over this repository's own `schemas/demo1b_*` live contract schemas
(Phase 29, D29-01).

**This module never edits `demo1a_contracts.py`, and never will.** `demo1a_contracts.py` and
every `schemas/demo1a_*` file must stay byte-identical after this phase --
`tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head` is the
enforcing check. This module's deliberate cross-module calls are
`demo1a_contracts.load_contract_schemas()` and, since WR-04 (29-REVIEW.md),
`demo1a_contracts.package_semantic_problems()` -- both read-only, and both named in
`tests/test_demo1b_contracts.py`'s measured `ALLOWED_DEMO1A_ATTRIBUTES`. The first is there so
the demo1b schemas' `$ref`s into the shared `demo1a_contract_defs.schema.json` resolve
through one explicit registry alongside every
demo1a schema, exactly as `demo1a_contracts.py`'s own docstring warns is necessary (the `$ref`
vacuity trap: `Draft202012Validator(schema)` with no `registry=` raises for a record that reaches
a `$ref`'d key at all, while a record missing that key validates cleanly under the same broken
construction -- every validator here passes `registry=` explicitly).

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_target_contract_schema.py
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from hayes_verify import demo1a_contracts

SCHEMA_DIR: Final[Path] = Path(__file__).resolve().parents[2] / "schemas"

# WR-03 (29-REVIEW.md): every demo1b schema's `$id` is this prefix followed by its own file name.
SCHEMA_ID_PREFIX: Final[str] = "https://hayes-verify.local/schemas/"

LIVE_TARGET_CONTRACT_SCHEMA_NAME: Final[str] = "demo1b_live_target_contract.schema.json"
LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME: Final[str] = "demo1b_live_assessment_package.schema.json"

# One member per line, trailing comma -- 29-02 appends one further line to this tuple.
# 29-02: inserted before, not after, the existing member -- alphabetically,
# "demo1b_live_assessment_package..." sorts before "demo1b_live_target_contract...", which is
# what `test_the_demo1b_schema_names_are_exactly_the_demo1b_files_on_disk`'s (29-01) own
# sorted-on-disk-name equality requires.
CONTRACT_SCHEMA_NAMES: Final[tuple[str, ...]] = (
    LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME,
    LIVE_TARGET_CONTRACT_SCHEMA_NAME,
)


class LiveContractSchemaPathError(RuntimeError):
    """Raised -- never swallowed -- when a schema name resolves outside `SCHEMA_DIR`, or does not
    start `demo1b_`.

    The structural twin of `demo1a_contracts.ContractSchemaPathError`, applied at this module's
    own boundary: a schema name escaping this module's own capability boundary is a programming
    error at that boundary, not a governance condition.
    """


def _read_schema_bytes(name: str) -> bytes:
    """Return the raw bytes of `SCHEMA_DIR / name`.

    Refuses (raises `LiveContractSchemaPathError`), before opening anything: a name that is not
    a bare file name (any `/`, `\\`, `..`, drive letter or absolute path); a name that does not
    start `demo1b_`; and a name whose resolved file is not a direct child of the resolved
    `SCHEMA_DIR` or whose resolved file name does not start `demo1b_` (CR-01, 29-REVIEW.md).
    """
    if (
        not name
        or "/" in name
        or "\\" in name
        or ".." in name
        or ":" in name
        or Path(name).is_absolute()
        or Path(name).name != name
    ):
        raise LiveContractSchemaPathError(f"schema name is not a bare file name: {name!r}")
    if not name.startswith("demo1b_"):
        raise LiveContractSchemaPathError(f"schema name does not start 'demo1b_': {name!r}")
    resolved_dir = SCHEMA_DIR.resolve()
    candidate = (SCHEMA_DIR / name).resolve()
    if candidate.parent != resolved_dir:
        raise LiveContractSchemaPathError(
            f"schema name resolved outside the schema directory: {name!r} -> {candidate}"
        )
    if not candidate.name.startswith("demo1b_"):
        raise LiveContractSchemaPathError(
            f"resolved schema file does not start 'demo1b_': {name!r} -> {candidate}"
        )
    return candidate.read_bytes()


def load_schema(name: str) -> dict:
    """Decode and parse the named `demo1b_` schema, fresh from disk on every call."""
    return json.loads(_read_schema_bytes(name).decode("utf-8-sig"))


def load_contract_schemas() -> dict[str, dict]:
    """Every demo1a contract schema (read-only, through `demo1a_contracts.load_contract_schemas`)
    plus every `CONTRACT_SCHEMA_NAMES` entry, read fresh from disk on every call.

    Raises `ValueError` if a `demo1b_` name collides with a demo1a name -- structurally
    impossible today since every demo1a name starts `demo1a_`, but asserted rather than assumed
    -- or if a `demo1b_` schema's `$id` is not `SCHEMA_ID_PREFIX` followed by its own file name
    (WR-03, 29-REVIEW.md).
    """
    schemas = dict(demo1a_contracts.load_contract_schemas())
    for name in CONTRACT_SCHEMA_NAMES:
        if name in schemas:
            raise ValueError(f"schema name collides with the demo1a namespace: {name!r}")
        schema = load_schema(name)
        expected_id = SCHEMA_ID_PREFIX + name
        if schema.get("$id") != expected_id:
            raise ValueError(
                f"schema $id is not pinned to its file name: {name!r} carries "
                f"{schema.get('$id')!r}, expected {expected_id!r}"
            )
        schemas[name] = schema
    return schemas


def build_registry(schemas: Mapping[str, dict] | None = None) -> Registry:
    """A `referencing.Registry` binding every schema in `schemas` under its own `$id` string.

    `schemas` defaults to `load_contract_schemas()`. Passing an explicit mapping is the seam
    every load-bearing negative-control leg uses to validate against a deliberately weakened
    in-memory copy of a schema, without touching the committed file on disk. Raises `ValueError`
    for any schema carrying no `$id`, and for any `$id` carried by more than one schema (WR-03,
    29-REVIEW.md): a repeated `$id` would let one resource silently shadow another, so a `$ref`
    could resolve to the wrong schema.
    """
    if schemas is None:
        schemas = load_contract_schemas()
    resources = []
    seen_ids: dict[str, str] = {}
    for name, schema in schemas.items():
        schema_id = schema.get("$id")
        if not schema_id:
            raise ValueError(f"schema has no $id: {schema!r}")
        if schema_id in seen_ids:
            raise ValueError(
                f"schema $id {schema_id!r} is carried by both {seen_ids[schema_id]!r} and {name!r}"
            )
        seen_ids[schema_id] = name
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
    `f"{error.json_path}: {error.message}"`, sorted.
    """
    resolved_schemas = load_contract_schemas() if schemas is None else schemas
    registry = build_registry(resolved_schemas)
    validator = Draft202012Validator(resolved_schemas[schema_name], registry=registry)
    return sorted(
        f"{error.json_path}: {error.message}" for error in validator.iter_errors(document)
    )


def live_target_contract_errors(
    document: dict, *, schemas: Mapping[str, dict] | None = None
) -> list[str]:
    """Validation messages for `document` against the live target-contract schema
    (LCONTRACT-02)."""
    return schema_errors(LIVE_TARGET_CONTRACT_SCHEMA_NAME, document, schemas=schemas)


def live_assessment_package_errors(
    document: dict, *, schemas: Mapping[str, dict] | None = None
) -> list[str]:
    """Validation messages for `document` against the live assessment-package schema
    (LCONTRACT-01)."""
    return schema_errors(LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME, document, schemas=schemas)


def live_package_semantic_problems(package: dict) -> list[str]:
    """Semantic problems in a schema-valid live assessment package (WR-04, 29-REVIEW.md).

    Delegates, read-only, to `demo1a_contracts.package_semantic_problems` (CONTRACT-03), never
    restating it: the live package has the demo1a package's twelve sections under the same field
    names (the live schema differs only at its declared paths), and that function reads the
    package by field name alone. So the same checks apply unchanged -- among them the embedded
    target-contract digest recomputed against `target_binding.target_contract_sha256`,
    `target_binding.target_id` against the embedded contract's own `target_id`, and each declared
    count against the tally of `control_results`. Called only on a document that has already
    passed `live_assessment_package_errors` with `[]`.
    """
    return demo1a_contracts.package_semantic_problems(package)


def live_assessment_package_problems(
    document: dict, *, schemas: Mapping[str, dict] | None = None
) -> list[str]:
    """Schema errors if any, else semantic problems -- the live counterpart of
    `demo1a_contracts.assessment_package_problems` (WR-04). Never both: a schema-invalid
    document's semantic problems are not computed, because `live_package_semantic_problems`
    assumes the schema-valid shape."""
    schema_problems = live_assessment_package_errors(document, schemas=schemas)
    if schema_problems:
        return schema_problems
    return live_package_semantic_problems(document)
