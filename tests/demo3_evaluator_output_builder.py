"""D36-13 evaluator-output contract builder (36-06): not a test file.

Builds the closed schema of the wrapper `hayes_verify.demo3_control_evaluators` returns for one
control. Every enum and const is read from that module's own constants, never retyped. The embedded
`control_result` is the frozen definition of the certified assessment-package schema, copied with
its transitive contract definitions byte for byte except for the one reference-prefix rewrite. Two
variants share every definition: `fixture_result` admits both applicability-source markers, and
`live_result` admits only the real-authority marker (or null), so a result stamped with the
tests-only marker is refused where a live result is required. A pass, fail or human-review outcome
requires a non-null marker in both. Every string cap cites the frozen Phase 34 measurement through
`CAP_BASIS`; a field with no real exemplar carries a structural bound only (D34-02).

Writer (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe <scratch script calling write_evaluator_output_schema>
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

from demo3_schema_checks import STRUCTURAL_PATTERN, canonical_text

import hayes_verify.demo3_control_evaluators as evaluators

REPO_ROOT: Final[Path] = Path(__file__).resolve().parent.parent
SCHEMA_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "EVALUATOR_OUTPUT.schema.json"
PACKAGE_SCHEMA_PATH: Final[Path] = REPO_ROOT / "schemas" / "demo1a_assessment_package.schema.json"
DEFS_SCHEMA_PATH: Final[Path] = REPO_ROOT / "schemas" / "demo1a_contract_defs.schema.json"
SCHEMA_ID: Final[str] = "https://hayes-verify.example/demo3/evaluator_output.schema.json"
DRAFT: Final[str] = "https://json-schema.org/draft/2020-12/schema"

FIXTURE_VARIANT: Final[str] = "fixture_result"
LIVE_VARIANT: Final[str] = "live_result"
FROZEN_RESULT_DEF: Final[str] = "control_result"
POSITIVE_OUTCOMES: Final[tuple[str, ...]] = (
    evaluators.PASS,
    evaluators.FAIL,
    evaluators.HUMAN_REVIEW_REQUIRED,
)

_DEFS_REFERENCE_PREFIX: Final[str] = "demo1a_contract_defs.schema.json#/$defs/"
_LOCAL_REFERENCE_PREFIX: Final[str] = "#/$defs/"
_CONTROL_GUARD_REF: Final[str] = "#/$defs/no_control_characters"

# Fields with no real exemplar: structural pattern only, no invented cap (D34-02, D34-03). The
# kinds are listed in docs/demo3/FIELD_LENGTH_MEASUREMENT.json `no_real_exemplar`.
CAP_BASIS: Final[dict[str, str]] = {
    "/$defs/mismatch_detail/properties/read": "NO_REAL_EXEMPLAR:OBSERVATION_STATEMENT_PROSE",
    "/$defs/mismatch_detail/properties/expected": "NO_REAL_EXEMPLAR:CRITERION_EXPECTED_VALUE",
    "/$defs/mismatch_detail/properties/observed": "NO_REAL_EXEMPLAR:OBSERVATION_STATEMENT_PROSE",
    "/$defs/unresolved_condition/properties/detail": (
        "NO_REAL_EXEMPLAR:UNSUPPORTED_REASON_NOTE_PROSE"
    ),
}
STRUCTURAL_ONLY_FIELDS: Final[tuple[str, ...]] = tuple(sorted(CAP_BASIS))


def _load(path: Path) -> dict:
    return json.loads(path.read_bytes().decode("utf-8"))


def _rewrite_references(node: object) -> object:
    """The single permitted change to a frozen copy: contract-defs references become local."""
    if isinstance(node, dict):
        return {
            key: (
                _LOCAL_REFERENCE_PREFIX + value[len(_DEFS_REFERENCE_PREFIX) :]
                if key == "$ref"
                and isinstance(value, str)
                and value.startswith(_DEFS_REFERENCE_PREFIX)
                else _rewrite_references(value)
            )
            for key, value in node.items()
        }
    if isinstance(node, list):
        return [_rewrite_references(item) for item in node]
    return node


def _local_references(node: object) -> set[str]:
    found: set[str] = set()
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "$ref" and isinstance(value, str) and value.startswith(
                _LOCAL_REFERENCE_PREFIX
            ):
                found.add(value[len(_LOCAL_REFERENCE_PREFIX) :])
            else:
                found |= _local_references(value)
    elif isinstance(node, list):
        for item in node:
            found |= _local_references(item)
    return found


def frozen_copy_defs() -> dict:
    """The frozen `control_result` and the transitive closure of the contract definitions it
    references, each copied from its certified schema with one prefix rewrite."""
    package = _load(PACKAGE_SCHEMA_PATH)["$defs"]
    contract = _load(DEFS_SCHEMA_PATH)["$defs"]
    copies = {
        FROZEN_RESULT_DEF: _rewrite_references(copy.deepcopy(package[FROZEN_RESULT_DEF]))
    }
    pending = sorted(_local_references(copies[FROZEN_RESULT_DEF]))
    while pending:
        name = pending.pop()
        if name in copies:
            continue
        copies[name] = _rewrite_references(copy.deepcopy(contract[name]))
        pending.extend(sorted(_local_references(copies[name])))
    return copies


FROZEN_COPY_DEFS: Final[tuple[str, ...]] = tuple(sorted(frozen_copy_defs()))


def schema_without_frozen_copies(schema: dict) -> dict:
    """A deep copy with exactly the frozen `$defs` removed, for the cap and name sweeps."""
    stripped = copy.deepcopy(schema)
    for name in FROZEN_COPY_DEFS:
        del stripped["$defs"][name]
    return stripped


def _nullable(schema: dict) -> dict:
    return {"anyOf": [{"type": "null"}, schema]}


def _enum(values: tuple[str, ...]) -> dict:
    return {"type": "string", "enum": list(values)}


def _const(value: str) -> dict:
    return {"type": "string", "const": value}


def _closed(properties: dict) -> dict:
    return {
        "type": "object",
        "additionalProperties": False,
        "required": sorted(properties),
        "properties": properties,
    }


def _guarded_text() -> dict:
    """A structural string that also reuses the frozen control-character guard."""
    return {
        "type": "string",
        "pattern": STRUCTURAL_PATTERN,
        "allOf": [{"$ref": _CONTROL_GUARD_REF}],
    }


def _mismatch_detail() -> dict:
    return _closed(
        {"read": _guarded_text(), "expected": _guarded_text(), "observed": _guarded_text()}
    )


def _unresolved_condition() -> dict:
    return _closed(
        {
            "control_id": {"$ref": "#/$defs/control_id"},
            "condition_code": {"$ref": "#/$defs/condition_code"},
            "detail": _guarded_text(),
        }
    )


def _stamp_rule() -> dict:
    """A pass, fail or human-review outcome requires a non-null applicability source."""
    return {
        "if": {
            "required": ["control_result"],
            "properties": {
                "control_result": {
                    "not": {"type": "null"},
                    "required": ["outcome"],
                    "properties": {"outcome": {"enum": list(POSITIVE_OUTCOMES)}},
                }
            },
        },
        "then": {"properties": {"applicability_source": {"not": {"type": "null"}}}},
    }


def _result_variant(source_schema: dict) -> dict:
    variant = _closed(
        {
            "control_id": _nullable({"$ref": "#/$defs/control_id"}),
            "control_result": _nullable({"$ref": "#/$defs/" + FROZEN_RESULT_DEF}),
            "unresolved_condition": _nullable({"$ref": "#/$defs/unresolved_condition"}),
            "applicability_source": source_schema,
            "mismatch_detail": _nullable({"$ref": "#/$defs/mismatch_detail"}),
            "input_problem": _nullable(_enum((evaluators.EVIDENCE_BUNDLE_MALFORMED,))),
        }
    )
    variant["allOf"] = [_stamp_rule()]
    return variant


def build_evaluator_output_schema() -> dict:
    defs = frozen_copy_defs()
    defs["mismatch_detail"] = _mismatch_detail()
    defs["unresolved_condition"] = _unresolved_condition()
    defs[FIXTURE_VARIANT] = _result_variant(
        _nullable(_enum(tuple(evaluators.APPLICABILITY_SOURCES)))
    )
    defs[LIVE_VARIANT] = _result_variant(_nullable(_const(evaluators.EMS_AUTHORITY)))
    return {
        "$schema": DRAFT,
        "$id": SCHEMA_ID,
        "$ref": _LOCAL_REFERENCE_PREFIX + FIXTURE_VARIANT,
        "$defs": defs,
    }


def variant_schema(schema: dict, name: str) -> dict:
    """A document validating exactly one variant (`fixture_result` or `live_result`)."""
    document = {key: value for key, value in schema.items() if key != "$ref"}
    document["$ref"] = _LOCAL_REFERENCE_PREFIX + name
    return document


def write_evaluator_output_schema() -> None:
    SCHEMA_PATH.write_bytes(canonical_text(build_evaluator_output_schema()).encode("utf-8"))
