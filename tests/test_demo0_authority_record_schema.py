"""Negative controls proving `schemas/demo0_authority_record.schema.json`'s rejections actually
fire -- CLAUDE.md's own rule that a structural constraint ("additionalProperties: false ... every
field required") is only a mitigation "with the negative control that proves rejection fires."

Every location this file exercises is derived from the parsed schema itself (walking for
`additionalProperties: false` objects and for `enum` leaves), never hand-listed, so a future
nested object or enum added to the schema is covered automatically rather than silently
uncovered.
"""

import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

REPO_ROOT = Path(__file__).resolve().parents[1]
AUTHORITY_RECORD_SCHEMA = REPO_ROOT / "schemas" / "demo0_authority_record.schema.json"

_NOT_A_MEMBER = "__NOT_A_MEMBER__"


def _schema() -> dict:
    return json.loads(AUTHORITY_RECORD_SCHEMA.read_text(encoding="utf-8-sig"))


# ------------------------------------------------------------------------------------------
# _minimal_valid_record -- a fresh, fully-populated dict on every call. Every builder below
# constructs a new dict/list literal each time it runs, so no test that mutates its own copy
# can poison a later test's fixture.
# ------------------------------------------------------------------------------------------


def _hayes_verify() -> dict:
    return {
        "commit": "a1b2c3d4e5f60718293a4b5c6d7e8f90a1b2c3d4",
        "branch": "planning/aa4-d8-milestone",
        "provider_error": None,
    }


def _ems() -> dict:
    return {
        "resolved_commit": "62a8955dc28d9458cd1167fad314926e057c31fc",
        "recorded_pin": "62a8955dc28d9458cd1167fad314926e057c31fc",
        "commit_drift_from_pin": False,
        "branch": "feature/ems-aa3-archive-applicability-authority",
        "latest_tag": "ems-v0.6.0-wave2c",
        "tag_command": "git describe --tags --abbrev=0",
        "dirty_path_count_raw": 116,
        "dirty_path_count_filtered": 108,
        "filtered_path_patterns": [".pytest-*"],
        "authoritative_dirty_path_count_field": "dirty_path_count_raw",
        "provider_error": None,
    }


def _source_ledger_entry() -> dict:
    return {
        "path": "registry/control_catalog.yaml",
        "repository": "ems",
        "classification": "PUBLISHED",
        "classification_reason": "SOURCE_COMMITTED_AND_CLEAN",
        "content_declared_status": "PROVISIONAL",
        "read_mode": "blob",
        "authority_admitted": True,
        "authority_refusal_reason": None,
    }


def _population_gate_result() -> dict:
    return {
        "DEMO_0_STATUS": "READY_FOR_SPECIFICATION",
        "BLOCKING_REASON": None,
        "EXPECTED_CONTROL_COUNT": 80,
        "DISCOVERED_CONTROL_COUNT": 80,
        "UNIQUE_CONTROL_IDS": 80,
        "EMS_CTRL_001_PRESENT": True,
        "EMS_CTRL_080_PRESENT": True,
        "MISSING_CONTROL_IDS": [],
        "DUPLICATE_CONTROL_IDS": [],
        "CORROBORATOR_DECLARED_COUNT": 80,
        "VALIDATED_CONTROL_IDS": ["EMS-CTRL-001"],
    }


def _component_inventory_item(spec_item: int) -> dict:
    return {
        "spec_item": spec_item,
        "spec_phrase": f"component {spec_item}",
        "signature_kind": "module_symbol",
        "status": "found",
        "declared_paths": [f"src/hayes_verify/component_{spec_item}.py"],
        "discovered_paths": [f"src/hayes_verify/component_{spec_item}.py"],
        "search_error": None,
        "notes": "",
    }


def _component_inventory() -> list:
    return [_component_inventory_item(i) for i in range(1, 18)]


def _minimal_valid_record() -> dict:
    return {
        "schema_version": "1.0.0",
        "generated_at_utc": "2026-09-10T00:00:00+00:00",
        "hayes_verify": _hayes_verify(),
        "ems": _ems(),
        "source_ledger": [_source_ledger_entry()],
        "population_gate_result": _population_gate_result(),
        "component_inventory": _component_inventory(),
    }


# ------------------------------------------------------------------------------------------
# Schema walkers -- derive test surfaces from the parsed schema itself rather than hand-listing
# them, so a future nested object or enum is covered automatically.
# ------------------------------------------------------------------------------------------


def _nested_object_locations(schema: dict) -> list:
    """Every object node under the schema (excluding the root) that itself declares
    `additionalProperties: false`. Returns `(label, record_path)` pairs where `record_path` is
    a tuple of dict keys / the literal `0` array index, directly usable to navigate a record
    built by `_minimal_valid_record()`."""
    locations: list = []

    def walk(node: object, record_path: list, label_parts: list) -> None:
        if not isinstance(node, dict):
            return
        node_type = node.get("type")
        if node_type == "object" and "properties" in node:
            if record_path:
                locations.append((".".join(label_parts), tuple(record_path)))
            for key, sub in node["properties"].items():
                walk(sub, record_path + [key], label_parts + [key])
        elif node_type == "array" and "items" in node:
            walk(node["items"], record_path + [0], label_parts + ["[0]"])

    walk(schema, [], [])
    return locations


def _enum_locations(schema: dict) -> list:
    """Every `enum` leaf in the schema, as `(record_path, enum_values)` pairs."""
    locations: list = []

    def walk(node: object, record_path: list) -> None:
        if not isinstance(node, dict):
            return
        if "enum" in node:
            locations.append((tuple(record_path), tuple(node["enum"])))
            return
        node_type = node.get("type")
        if node_type == "object" and "properties" in node:
            for key, sub in node["properties"].items():
                walk(sub, record_path + [key])
        elif node_type == "array" and "items" in node:
            walk(node["items"], record_path + [0])

    walk(schema, [])
    return locations


def _schema_node_at(schema: dict, path: tuple) -> dict:
    node = schema
    for step in path:
        node = node["items"] if isinstance(step, int) else node["properties"][step]
    return node


def _container_at(record: dict, path: tuple) -> object:
    node: object = record
    for step in path:
        node = node[step]
    return node


_NESTED_OBJECT_LOCATIONS = _nested_object_locations(_schema())
_ENUM_LOCATIONS = _enum_locations(_schema())


# ------------------------------------------------------------------------------------------
# Tests
# ------------------------------------------------------------------------------------------


def test_a_well_formed_record_validates():
    """The positive control. Without it, every rejection test below could be passing because
    the schema rejects everything, not because it rejects the one thing each test names."""
    assert list(Draft202012Validator(_schema()).iter_errors(_minimal_valid_record())) == []


def test_an_unknown_key_is_rejected_at_the_root():
    record = copy.deepcopy(_minimal_valid_record())
    record["surprise"] = 1
    with pytest.raises(ValidationError, match="surprise"):
        Draft202012Validator(_schema()).validate(record)


@pytest.mark.parametrize(
    "label,path",
    _NESTED_OBJECT_LOCATIONS,
    ids=[loc[0] for loc in _NESTED_OBJECT_LOCATIONS],
)
def test_an_unknown_key_is_rejected_inside_every_nested_object(label, path):
    record = copy.deepcopy(_minimal_valid_record())
    container = _container_at(record, path)
    assert isinstance(container, dict), f"{label} did not resolve to a dict in the fixture record"
    container["__surprise_key__"] = "nope"
    with pytest.raises(ValidationError, match="surprise_key"):
        Draft202012Validator(_schema()).validate(record)


def test_an_out_of_vocabulary_value_is_rejected_for_every_closed_enum():
    schema = _schema()
    # House "-- vacuous derivation" guard: the walk must have found something to iterate over.
    assert len(_ENUM_LOCATIONS) >= 8, (
        f"enum walk found only {len(_ENUM_LOCATIONS)} enums -- vacuous derivation"
    )
    for path, enum_values in _ENUM_LOCATIONS:
        assert _NOT_A_MEMBER not in enum_values
        record = copy.deepcopy(_minimal_valid_record())
        container = _container_at(record, path[:-1])
        container[path[-1]] = _NOT_A_MEMBER
        with pytest.raises(ValidationError, match="is not one of"):
            Draft202012Validator(schema).validate(record)


@pytest.mark.parametrize(
    "label,path",
    _NESTED_OBJECT_LOCATIONS,
    ids=[loc[0] for loc in _NESTED_OBJECT_LOCATIONS],
)
def test_a_missing_required_field_is_rejected(label, path):
    """Covers every nested object the schema walk found -- a superset of "one field in each of
    the four top-level objects" the plan names, since the walk also reaches source_ledger's and
    component_inventory's own item objects."""
    schema = _schema()
    node = _schema_node_at(schema, path)
    field_to_delete = node["required"][0]
    record = copy.deepcopy(_minimal_valid_record())
    container = _container_at(record, path)
    del container[field_to_delete]
    with pytest.raises(ValidationError, match="is a required property"):
        Draft202012Validator(schema).validate(record)


def test_a_component_inventory_of_sixteen_or_eighteen_is_rejected():
    """D15-14's 17 is a decision, and a schema that accepted 14 would silently readmit
    AUTH-04's collapsed count. Both directions."""
    schema = _schema()

    short_record = copy.deepcopy(_minimal_valid_record())
    short_record["component_inventory"] = short_record["component_inventory"][:16]
    assert len(short_record["component_inventory"]) == 16
    with pytest.raises(ValidationError, match="is too short"):
        Draft202012Validator(schema).validate(short_record)

    long_record = copy.deepcopy(_minimal_valid_record())
    long_record["component_inventory"].append(_component_inventory_item(17))
    assert len(long_record["component_inventory"]) == 18
    with pytest.raises(ValidationError, match="is too long"):
        Draft202012Validator(schema).validate(long_record)


@pytest.mark.parametrize(
    "bad_commit",
    ["a" * 39, "a" * 41, "A" * 40, "HEAD"],
    ids=["39-hex", "41-hex", "uppercase-40-hex", "literal-HEAD"],
)
def test_a_malformed_commit_identity_is_rejected(bad_commit):
    record = copy.deepcopy(_minimal_valid_record())
    record["ems"]["resolved_commit"] = bad_commit
    with pytest.raises(ValidationError, match="does not match"):
        Draft202012Validator(_schema()).validate(record)


def test_the_recorded_pin_constant_cannot_be_edited_to_a_different_value():
    """`commit_drift_from_pin` is measured against `recorded_pin`; a record that could quietly
    restate the pin could report no drift by moving the goalposts."""
    record = copy.deepcopy(_minimal_valid_record())
    record["ems"]["recorded_pin"] = "1111111111111111111111111111111111111111"
    with pytest.raises(ValidationError, match="was expected"):
        Draft202012Validator(_schema()).validate(record)
