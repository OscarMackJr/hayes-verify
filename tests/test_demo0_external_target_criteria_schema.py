"""Negative controls proving `schemas/demo0_external_target_criteria.schema.json`'s rejections
actually fire -- the same CLAUDE.md rule `test_demo0_execution_path_reconciliation_schema.py`
exercises for the EXEC schema. Reuses that file's schema-walking helpers by basename (never a
second copy of the same helper in a third file); this schema has no `$defs`, so `_resolve` is a
no-op here, but the shared walk still finds every `additionalProperties: false` object and every
`enum` leaf from the parsed schema itself, never hand-listed.
"""

import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from test_demo0_execution_path_reconciliation_schema import (
    _container_at,
    _enum_locations,
    _nested_object_locations,
    _schema_node_at,
)

from hayes_verify import demo0_external_target_criteria as criteria_module

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schemas" / "demo0_external_target_criteria.schema.json"
COMMITTED_RECORD_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_external_target_criteria.json"

_NOT_A_MEMBER = "__NOT_A_MEMBER__"

_ROADMAP_FILENAME = "EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md"


def _schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8-sig"))


def _valid() -> dict:
    """A fresh deep copy of the committed artifact on every call -- the valid record IS the
    committed artifact, never a hand-built fixture."""
    return copy.deepcopy(json.loads(COMMITTED_RECORD_PATH.read_text(encoding="utf-8")))


_NESTED_OBJECT_LOCATIONS = _nested_object_locations(_schema())
_ENUM_LOCATIONS = _enum_locations(_schema())


# ------------------------------------------------------------------------------------------
# Generic tests (same five as the EXEC schema file, over this schema's own derived locations)
# ------------------------------------------------------------------------------------------


def test_a_well_formed_criteria_record_validates():
    """The positive control, and proof the committed artifact itself still validates."""
    assert list(Draft202012Validator(_schema()).iter_errors(_valid())) == []


def test_an_unknown_key_is_rejected_at_the_root():
    record = _valid()
    record["surprise"] = 1
    with pytest.raises(ValidationError, match="surprise"):
        Draft202012Validator(_schema()).validate(record)


@pytest.mark.parametrize(
    "label,path",
    _NESTED_OBJECT_LOCATIONS,
    ids=[loc[0] for loc in _NESTED_OBJECT_LOCATIONS],
)
def test_an_unknown_key_is_rejected_inside_every_nested_object(label, path):
    record = _valid()
    container = _container_at(record, path)
    assert isinstance(container, dict), f"{label} did not resolve to a dict in the fixture record"
    container["__surprise_key__"] = "nope"
    with pytest.raises(ValidationError, match="surprise_key"):
        Draft202012Validator(_schema()).validate(record)


def test_an_out_of_vocabulary_value_is_rejected_for_every_closed_enum():
    schema = _schema()
    # House "-- vacuous derivation" guard: the TGT schema is small (two closed enums: the four
    # excluded names, and the roadmap document's classification) -- both must be found.
    assert len(_ENUM_LOCATIONS) >= 2, (
        f"enum walk found only {len(_ENUM_LOCATIONS)} enums -- vacuous derivation"
    )
    for path, enum_values in _ENUM_LOCATIONS:
        non_null_members = [value for value in enum_values if value is not None]
        assert _NOT_A_MEMBER not in non_null_members
        record = _valid()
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
    schema = _schema()
    node = _schema_node_at(schema, path)
    field_to_delete = node["required"][0]
    record = _valid()
    container = _container_at(record, path)
    del container[field_to_delete]
    with pytest.raises(ValidationError, match="is a required property"):
        Draft202012Validator(schema).validate(record)


# ------------------------------------------------------------------------------------------
# Named invariant controls (D17-13, D17-14, D17-15, TGT-01)
# ------------------------------------------------------------------------------------------


def test_seven_or_nine_criteria_are_rejected():
    schema = _schema()

    short_record = _valid()
    short_record["criteria"] = short_record["criteria"][:7]
    assert len(short_record["criteria"]) == 7
    with pytest.raises(ValidationError, match="is too short"):
        Draft202012Validator(schema).validate(short_record)

    long_record = _valid()
    long_record["criteria"].append(copy.deepcopy(long_record["criteria"][0]))
    assert len(long_record["criteria"]) == 9
    with pytest.raises(ValidationError, match="is too long"):
        Draft202012Validator(schema).validate(long_record)


@pytest.mark.parametrize("verdict_key", ["status", "met", "result"])
def test_a_criterion_carrying_a_verdict_is_rejected(verdict_key):
    """D17-13: no criterion may ever carry a verdict field -- TGT-01 defines the filter and does
    not run it."""
    record = _valid()
    record["criteria"][0][verdict_key] = "MET"
    with pytest.raises(ValidationError, match=verdict_key):
        Draft202012Validator(_schema()).validate(record)


def test_a_candidate_is_rejected():
    """TGT-01: no target is ever named as a candidate through this artifact."""
    record = _valid()
    record["candidates"] = ["some-repository"]
    with pytest.raises(ValidationError, match="is expected to be empty"):
        Draft202012Validator(_schema()).validate(record)


@pytest.mark.parametrize("bad_class", ["CANDIDATE_DEFINED", "READY"])
def test_a_class_other_than_blocked_is_rejected(bad_class):
    """D17-15: `external_target_class` is pinned `BLOCKED`; never fabricated to avoid it."""
    record = _valid()
    record["external_target_class"] = bad_class
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_an_empty_class_reason_is_rejected():
    record = _valid()
    record["external_target_class_reason"] = ""
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_three_or_five_exclusion_entries_are_rejected():
    """D17-14: the exclusion list holds exactly Telerik, PBCONNECT, Hometown and Bluto."""
    schema = _schema()

    short_record = _valid()
    short_record["not_authorized_by_roadmap_mention"] = short_record[
        "not_authorized_by_roadmap_mention"
    ][:3]
    assert len(short_record["not_authorized_by_roadmap_mention"]) == 3
    with pytest.raises(ValidationError, match="is too short"):
        Draft202012Validator(schema).validate(short_record)

    long_record = _valid()
    long_record["not_authorized_by_roadmap_mention"].append(
        copy.deepcopy(long_record["not_authorized_by_roadmap_mention"][0])
    )
    assert len(long_record["not_authorized_by_roadmap_mention"]) == 5
    with pytest.raises(ValidationError):
        Draft202012Validator(schema).validate(long_record)


def test_a_duplicate_or_unknown_excluded_name_is_rejected():
    schema = _schema()

    duplicate_record = _valid()
    duplicate_record["not_authorized_by_roadmap_mention"][1] = copy.deepcopy(
        duplicate_record["not_authorized_by_roadmap_mention"][0]
    )
    with pytest.raises(ValidationError):
        Draft202012Validator(schema).validate(duplicate_record)

    unknown_record = _valid()
    unknown_record["not_authorized_by_roadmap_mention"][0]["name"] = "UnknownName"
    with pytest.raises(ValidationError, match="is not one of"):
        Draft202012Validator(schema).validate(unknown_record)


@pytest.mark.parametrize(
    "bad_ref",
    [
        _ROADMAP_FILENAME,
        "OTHER_FILE.md:124",
        f"{_ROADMAP_FILENAME}:124 \"Telerik POC\"",
    ],
    ids=["missing-line", "wrong-path", "quoted-excerpt"],
)
def test_a_roadmap_citation_of_the_wrong_form_is_rejected(bad_ref):
    record = _valid()
    record["not_authorized_by_roadmap_mention"][0]["roadmap_citations"] = [bad_ref]
    with pytest.raises(ValidationError, match="does not match"):
        Draft202012Validator(_schema()).validate(record)


def test_an_admitted_roadmap_document_is_rejected():
    """D17-14: the roadmap is never authority -- cited only as where a name appeared."""
    record = _valid()
    record["roadmap_document"]["authority_admitted"] = True
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_criteria_evaluated_true_is_rejected():
    """D17-13: no criterion is ever evaluated here."""
    record = _valid()
    record["criteria_evaluated"] = True
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_the_criteria_schema_enums_match_the_module_constants():
    schema = _schema()

    names_enum = schema["properties"]["not_authorized_by_roadmap_mention"]["items"][
        "properties"
    ]["name"]["enum"]
    assert tuple(names_enum) == criteria_module.NOT_AUTHORIZED_NAMES

    class_const = schema["properties"]["external_target_class"]["const"]
    assert class_const == criteria_module.EXTERNAL_TARGET_CLASS_BLOCKED
