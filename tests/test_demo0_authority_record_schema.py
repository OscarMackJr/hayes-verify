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

from hayes_verify.demo0_population_gate import EXPECTED_CONTROL_IDS

REPO_ROOT = Path(__file__).resolve().parents[1]
AUTHORITY_RECORD_SCHEMA = REPO_ROOT / "schemas" / "demo0_authority_record.schema.json"
COMMITTED_RECORD_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_authority_record.json"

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
        "dirty_path_count_unit": "status_porcelain_entry_untracked_normal",
        "filtered_path_patterns": [".pytest-*"],
        "authoritative_dirty_path_count_field": "dirty_path_count_raw",
        "provider_error": None,
    }


def _source_ledger_entry(index: int, *, admitted: bool) -> dict:
    """One ledger row. `admitted` drives every field an admission invariant now constrains, so
    every row this builder produces is internally consistent under the tightened schema: an
    admitted row is PUBLISHED with no refusal reason; a refused row is CANDIDATE with one."""
    if admitted:
        return {
            "path": f"registry/source_{index}.yaml",
            "repository": "ems",
            "classification": "PUBLISHED",
            "classification_reason": "SOURCE_COMMITTED_AND_CLEAN",
            "content_declared_status": "PROVISIONAL",
            "read_mode": "blob",
            "authority_admitted": True,
            "authority_refusal_reason": None,
        }
    return {
        "path": f"registry/source_{index}.yaml",
        "repository": "ems",
        "classification": "CANDIDATE",
        "classification_reason": "SOURCE_TRACKED_BUT_MODIFIED",
        "content_declared_status": None,
        "read_mode": "working_tree",
        "authority_admitted": False,
        "authority_refusal_reason": (
            f"AUTHORITY_REFUSED_CANDIDATE_SOURCE: registry/source_{index}.yaml"
        ),
    }


def _source_ledger() -> list:
    """Eleven rows (WR-04's minItems), eight admitted and three refused, each internally
    consistent with its own admission -- the minimal ledger that satisfies every new invariant."""
    return [_source_ledger_entry(i, admitted=(i < 8)) for i in range(11)]


def _population_gate_result() -> dict:
    validated_ids = list(EXPECTED_CONTROL_IDS)
    assert len(validated_ids) == 80, f"expected 80 canonical IDs, found {len(validated_ids)}"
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
        "VALIDATED_CONTROL_IDS": validated_ids,
        "read_mode": "blob",
        "load_error": None,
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
        "discovered_path_classifications": [
            {
                "path": f"src/hayes_verify/component_{spec_item}.py",
                "classification": "PUBLISHED",
                "reason": "SOURCE_COMMITTED_AND_CLEAN",
            }
        ],
    }


def _component_inventory() -> list:
    return [_component_inventory_item(i) for i in range(1, 18)]


def _minimal_valid_record() -> dict:
    return {
        "schema_version": "1.0.0",
        "generated_at_utc": "2026-09-10T00:00:00+00:00",
        "hayes_verify": _hayes_verify(),
        "ems": _ems(),
        "source_ledger": _source_ledger(),
        "population_gate_result": _population_gate_result(),
        "component_inventory": _component_inventory(),
    }


def _blocked_record() -> dict:
    """A well-formed BLOCKED record: no authority, a real blocking reason -- the counterpart to
    `_minimal_valid_record()`'s READY baseline, used as the starting point for every BLOCKED-side
    negative control so each mutation isolates exactly one invariant."""
    record = copy.deepcopy(_minimal_valid_record())
    gate = record["population_gate_result"]
    gate["DEMO_0_STATUS"] = "BLOCKED"
    gate["BLOCKING_REASON"] = "POPULATION_CATALOG_UNREADABLE"
    gate["VALIDATED_CONTROL_IDS"] = []
    gate["DISCOVERED_CONTROL_COUNT"] = 0
    gate["UNIQUE_CONTROL_IDS"] = 0
    gate["EMS_CTRL_001_PRESENT"] = False
    gate["EMS_CTRL_080_PRESENT"] = False
    return record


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


# ------------------------------------------------------------------------------------------
# WR-04 / WR-05 / WR-14 -- invariant negative controls (plan 15-15). Each mutates
# `_minimal_valid_record()` (or `_blocked_record()`) in exactly one place, so a failure names the
# one invariant it tests, not a side effect of another mutation.
# ------------------------------------------------------------------------------------------


def test_a_ready_record_with_a_blocking_reason_is_rejected():
    record = copy.deepcopy(_minimal_valid_record())
    record["population_gate_result"]["BLOCKING_REASON"] = "POPULATION_CATALOG_UNREADABLE"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_ready_record_without_eighty_validated_ids_is_rejected():
    canonical = list(EXPECTED_CONTROL_IDS)

    empty_record = copy.deepcopy(_minimal_valid_record())
    empty_record["population_gate_result"]["VALIDATED_CONTROL_IDS"] = []
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(empty_record)

    short_record = copy.deepcopy(_minimal_valid_record())
    short_record["population_gate_result"]["VALIDATED_CONTROL_IDS"] = canonical[:79]
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(short_record)

    duplicated_record = copy.deepcopy(_minimal_valid_record())
    ids_with_duplicate = list(canonical)
    ids_with_duplicate[1] = ids_with_duplicate[0]
    assert len(ids_with_duplicate) == 80
    duplicated_record["population_gate_result"]["VALIDATED_CONTROL_IDS"] = ids_with_duplicate
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(duplicated_record)


def test_a_ready_record_with_missing_or_duplicate_ids_is_rejected():
    missing_record = copy.deepcopy(_minimal_valid_record())
    missing_record["population_gate_result"]["MISSING_CONTROL_IDS"] = ["EMS-CTRL-081"]
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(missing_record)

    duplicate_record = copy.deepcopy(_minimal_valid_record())
    duplicate_record["population_gate_result"]["DUPLICATE_CONTROL_IDS"] = ["duplicate-found"]
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(duplicate_record)


def test_a_ready_record_with_a_count_other_than_eighty_is_rejected():
    discovered_record = copy.deepcopy(_minimal_valid_record())
    discovered_record["population_gate_result"]["DISCOVERED_CONTROL_COUNT"] = 0
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(discovered_record)

    unique_record = copy.deepcopy(_minimal_valid_record())
    unique_record["population_gate_result"]["UNIQUE_CONTROL_IDS"] = 79
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(unique_record)

    present_record = copy.deepcopy(_minimal_valid_record())
    present_record["population_gate_result"]["EMS_CTRL_080_PRESENT"] = False
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(present_record)


def test_a_blocked_record_carrying_validated_ids_is_rejected():
    validated_record = _blocked_record()
    validated_record["population_gate_result"]["VALIDATED_CONTROL_IDS"] = ["EMS-CTRL-001"]
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(validated_record)

    null_reason_record = _blocked_record()
    null_reason_record["population_gate_result"]["BLOCKING_REASON"] = None
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(null_reason_record)

    empty_reason_record = _blocked_record()
    empty_reason_record["population_gate_result"]["BLOCKING_REASON"] = ""
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(empty_reason_record)


@pytest.mark.parametrize(
    "bad_id",
    ["ems-ctrl-050 ", "EMS-CTRL-50", "EMS-CTRL-081", "EMS-CTRL-000"],
    ids=["lowercase-trailing-space", "two-digit", "canonical-shaped-081", "canonical-shaped-000"],
)
def test_a_non_canonical_validated_control_id_is_rejected(bad_id):
    record = copy.deepcopy(_minimal_valid_record())
    ids = list(record["population_gate_result"]["VALIDATED_CONTROL_IDS"])
    ids[49] = bad_id
    assert len(ids) == 80
    record["population_gate_result"]["VALIDATED_CONTROL_IDS"] = ids
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


# ------------------------------------------------------------------------------------------
# GC-WR-04 items 1-6 (plan 15-24) -- the eight contradictory shapes the review measured still
# validating. Items 1-6 are closed here, structurally; items 7-8 (drift-vs-commit-pair and
# filtered-vs-raw dirty count) cannot be expressed in JSON Schema and are closed by
# `write_authority_record`'s `_semantic_contradictions` (tests/test_demo0_authority_record.py).
# ------------------------------------------------------------------------------------------


def test_a_ready_record_whose_validated_ids_are_not_exactly_the_canonical_eighty_is_rejected():
    """GC-WR-04 items 1-2: CR-02's exact canonical-shaped substitution (EMS-CTRL-081 in place of
    050, MISSING_CONTROL_IDS still empty) and EMS-CTRL-000 each still validate on the unfixed
    schema, because the item pattern admits every three-digit form from 000 to 999."""
    substituted_record = copy.deepcopy(_minimal_valid_record())
    sub_ids = list(EXPECTED_CONTROL_IDS)
    sub_ids[49] = "EMS-CTRL-081"
    substituted_record["population_gate_result"]["VALIDATED_CONTROL_IDS"] = sorted(sub_ids)
    substituted_record["population_gate_result"]["MISSING_CONTROL_IDS"] = []
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(substituted_record)

    zero_record = copy.deepcopy(_minimal_valid_record())
    ids = list(zero_record["population_gate_result"]["VALIDATED_CONTROL_IDS"])
    ids[0] = "EMS-CTRL-000"
    zero_record["population_gate_result"]["VALIDATED_CONTROL_IDS"] = ids
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(zero_record)

    assert list(Draft202012Validator(_schema()).iter_errors(_minimal_valid_record())) == []


def test_a_ready_record_with_an_unreadable_or_disagreeing_corroborator_count_is_rejected():
    """GC-WR-04 items 3-4: a READY record with a null (unreadable) or a wrong (79) corroborator
    count still validates today -- the READY `then` places no constraint on the field at all."""
    null_record = copy.deepcopy(_minimal_valid_record())
    null_record["population_gate_result"]["CORROBORATOR_DECLARED_COUNT"] = None
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(null_record)

    wrong_record = copy.deepcopy(_minimal_valid_record())
    wrong_record["population_gate_result"]["CORROBORATOR_DECLARED_COUNT"] = 79
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(wrong_record)

    assert list(Draft202012Validator(_schema()).iter_errors(_minimal_valid_record())) == []


def test_an_empty_or_short_source_ledger_is_rejected():
    empty_record = copy.deepcopy(_minimal_valid_record())
    empty_record["source_ledger"] = []
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(empty_record)

    short_record = copy.deepcopy(_minimal_valid_record())
    short_record["source_ledger"] = short_record["source_ledger"][:10]
    assert len(short_record["source_ledger"]) == 10
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(short_record)


def test_an_admitted_candidate_or_unresolved_row_is_rejected():
    admitted_candidate = copy.deepcopy(_minimal_valid_record())
    admitted_candidate["source_ledger"][0]["classification"] = "CANDIDATE"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(admitted_candidate)

    admitted_unresolved = copy.deepcopy(_minimal_valid_record())
    admitted_unresolved["source_ledger"][0]["classification"] = "UNRESOLVED"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(admitted_unresolved)

    admitted_with_reason = copy.deepcopy(_minimal_valid_record())
    admitted_with_reason["source_ledger"][0]["authority_refusal_reason"] = (
        "AUTHORITY_REFUSED_CANDIDATE_SOURCE: spurious"
    )
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(admitted_with_reason)

    refused_without_reason = copy.deepcopy(_minimal_valid_record())
    refused_without_reason["source_ledger"][8]["authority_refusal_reason"] = None
    assert refused_without_reason["source_ledger"][8]["authority_admitted"] is False
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(refused_without_reason)


def test_a_ledger_row_whose_reason_contradicts_its_classification_is_rejected():
    """GC-WR-04 items 5-6: today the schema binds nothing between `classification` and
    `classification_reason`, so any pairing validates -- an admitted PUBLISHED row can carry an
    untracked reason, a refused CANDIDATE row can carry a committed-and-clean reason, a refused
    UNRESOLVED row can carry a draft-named reason, and an admitted ACTIVATED row can carry a
    committed-and-clean reason instead of the one activation reason."""
    admitted_published_untracked = copy.deepcopy(_minimal_valid_record())
    admitted_published_untracked["source_ledger"][0]["classification_reason"] = "SOURCE_UNTRACKED"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(admitted_published_untracked)

    refused_candidate_clean = copy.deepcopy(_minimal_valid_record())
    refused_candidate_clean["source_ledger"][8]["classification_reason"] = (
        "SOURCE_COMMITTED_AND_CLEAN"
    )
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(refused_candidate_clean)

    refused_unresolved_draft = copy.deepcopy(_minimal_valid_record())
    refused_unresolved_draft["source_ledger"][8]["classification"] = "UNRESOLVED"
    refused_unresolved_draft["source_ledger"][8]["classification_reason"] = "SOURCE_DRAFT_NAMED"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(refused_unresolved_draft)

    admitted_activated_clean = copy.deepcopy(_minimal_valid_record())
    admitted_activated_clean["source_ledger"][0]["classification"] = "ACTIVATED"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(admitted_activated_clean)

    assert list(Draft202012Validator(_schema()).iter_errors(_minimal_valid_record())) == []


def test_a_non_null_provider_error_is_rejected():
    hayes_verify_record = copy.deepcopy(_minimal_valid_record())
    hayes_verify_record["hayes_verify"]["provider_error"] = "COMMIT_RESOLUTION_FAILED"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(hayes_verify_record)

    ems_record = copy.deepcopy(_minimal_valid_record())
    ems_record["ems"]["provider_error"] = "STATUS_RESOLUTION_FAILED"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(ems_record)


def test_two_component_rows_with_the_same_spec_item_are_rejected():
    duplicated_record = copy.deepcopy(_minimal_valid_record())
    duplicated_record["component_inventory"][1]["spec_item"] = 1
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(duplicated_record)

    swapped_record = copy.deepcopy(_minimal_valid_record())
    inventory = swapped_record["component_inventory"]
    inventory[0], inventory[1] = inventory[1], inventory[0]
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(swapped_record)


def test_a_ready_record_with_a_load_error_or_a_non_blob_read_is_rejected():
    """CR-05/WR-15, made structural (plan 15-16): a READY record can only ever have come from a
    genuine blob read with no load failure. Two independent legs -- a non-null `load_error` while
    READY (rejected by the READY `if`/`then`'s own `load_error` const `null`), and a `read_mode`
    other than `blob` at all, READY or not (rejected unconditionally by the top-level `const`)."""
    load_error_record = copy.deepcopy(_minimal_valid_record())
    load_error_record["population_gate_result"]["load_error"] = "LOAD_CATALOG_PARSE_FAILED: x"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(load_error_record)

    working_tree_record = copy.deepcopy(_minimal_valid_record())
    working_tree_record["population_gate_result"]["read_mode"] = "working_tree"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(working_tree_record)

    null_read_mode_record = copy.deepcopy(_minimal_valid_record())
    null_read_mode_record["population_gate_result"]["read_mode"] = None
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(null_read_mode_record)


def test_a_null_latest_tag_validates_and_an_empty_one_is_rejected():
    """The RED runs in the opposite direction from every other test in this file: today's schema
    *rejects* the legitimate tagless answer (WR-14). After the fix, `None` must validate and only
    the empty string must be rejected."""
    null_record = copy.deepcopy(_minimal_valid_record())
    null_record["ems"]["latest_tag"] = None
    assert list(Draft202012Validator(_schema()).iter_errors(null_record)) == []

    empty_record = copy.deepcopy(_minimal_valid_record())
    empty_record["ems"]["latest_tag"] = ""
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(empty_record)


def test_the_dirty_count_unit_schema_const_matches_the_reader_constant():
    """WR-06: the schema's `ems.dirty_path_count_unit` const must equal the reader's own declared
    unit -- never a second, independently hand-typed literal that could silently drift."""
    from hayes_verify.demo0_git_reader import DIRTY_PATH_COUNT_UNIT

    const = _schema()["properties"]["ems"]["properties"]["dirty_path_count_unit"]["const"]
    assert const == DIRTY_PATH_COUNT_UNIT


def test_a_component_path_classification_outside_the_vocabulary_is_rejected():
    """IN-04 / WR-07: a component's `discovered_path_classifications` entry must carry one of the
    four-state classification vocabulary and one of the eight reason codes -- never a value
    outside either closed set."""
    classification_record = copy.deepcopy(_minimal_valid_record())
    classification_record["component_inventory"][0]["discovered_path_classifications"][0][
        "classification"
    ] = "NOT_A_REAL_CLASSIFICATION"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(classification_record)

    reason_record = copy.deepcopy(_minimal_valid_record())
    reason_record["component_inventory"][0]["discovered_path_classifications"][0]["reason"] = (
        "NOT_A_REAL_REASON"
    )
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(reason_record)


def test_a_component_path_classification_whose_reason_contradicts_it_is_rejected():
    """GC-WR-04: the same unbound classification-to-reason pairing applies to component discovery
    rows -- component 1's first `discovered_path_classifications` entry set to PUBLISHED with
    SOURCE_UNTRACKED still validates today."""
    record = copy.deepcopy(_minimal_valid_record())
    record["component_inventory"][0]["discovered_path_classifications"][0]["reason"] = (
        "SOURCE_UNTRACKED"
    )
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)

    assert list(Draft202012Validator(_schema()).iter_errors(_minimal_valid_record())) == []


def test_the_committed_record_still_validates_under_the_tightened_schema():
    """T-15-207: tightening the schema must not silently invalidate the real committed record --
    re-checked here, never assumed. Plan 15-16, not this plan, regenerates the record."""
    committed = json.loads(COMMITTED_RECORD_PATH.read_text(encoding="utf-8"))
    errors = sorted(
        Draft202012Validator(_schema()).iter_errors(committed), key=lambda e: list(e.path)
    )
    if errors:
        first = errors[0]
        pytest.fail(f"{first.json_path}: {first.message}")
