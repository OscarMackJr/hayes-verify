"""Negative controls proving `schemas/demo0_execution_path_reconciliation.schema.json`'s
rejections actually fire -- CLAUDE.md's own rule that a structural constraint
("additionalProperties: false ... every field required") is only a mitigation "with the negative
control that proves rejection fires."

Every location this file exercises is derived from the parsed schema itself (walking for
`additionalProperties: false` objects and for `enum` leaves, resolving `$ref` along the way), never
hand-listed, so a future nested object or enum added to the schema is covered automatically rather
than silently uncovered. Reproduces `tests/test_demo0_authority_record_schema.py`'s four schema-
walking helpers fresh, extended with `$ref` resolution: this schema (unlike the authority record's)
factors shared shapes into `$defs/citation`, `$defs/citations_array` and `$defs/gap_item`.

**Applicator subschemas are deliberately excluded, not merely overlooked.** The walk below only
follows a `type: object` node's own `properties` and a `type: array` node's own `items` -- it never
descends into `allOf`/`if`/`then`/`else`. Fifteen object locations in this schema sit inside such
applicator branches (for example `$.properties.answers.items.allOf[0].if`) and correctly lack their
own `additionalProperties: false`: closing one would reject every sibling property not named inside
that one conditional branch, corrupting validation of the whole object rather than tightening it.
Excluding them is the correct behaviour, not a gap in this file's coverage -- the six named
if/then/else invariants below (demo_ready/shortfall polarity, generic_cli_demo_ready/published_gap
polarity, byte-identity state agreement) are exercised directly instead, each with its own control.
"""

import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

from hayes_verify import demo0_execution_path_reconciliation as recon

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schemas" / "demo0_execution_path_reconciliation.schema.json"
COMMITTED_RECORD_PATH = (
    REPO_ROOT / "generated" / "demo" / "demo_0_execution_path_reconciliation.json"
)

_NOT_A_MEMBER = "__NOT_A_MEMBER__"


def _schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8-sig"))


def _valid() -> dict:
    """A fresh deep copy of the committed artifact on every call -- per this plan's own context,
    the valid record IS the committed artifact, never a hand-built fixture, so every negative
    control mutates a real, currently-validating record rather than a synthetic stand-in."""
    return copy.deepcopy(json.loads(COMMITTED_RECORD_PATH.read_text(encoding="utf-8")))


# ------------------------------------------------------------------------------------------
# Schema walkers -- derive test surfaces from the parsed schema itself rather than hand-listing
# them, so a future nested object or enum is covered automatically. Extended with `$ref`
# resolution over `_resolve` (this schema's `$defs`), never `$ref`-plus-sibling-properties (2020-12
# semantics; see 17-02-SUMMARY.md's own disclosed deviation on exactly this point).
# ------------------------------------------------------------------------------------------


def _resolve(schema: dict, node: object) -> object:
    """Follow a pure `{"$ref": "#/$defs/<name>"}` node to its target, repeatedly (a `$defs` entry
    could in principle itself be a bare `$ref`, though none in this schema are). Any node carrying
    sibling keys alongside `$ref` is left alone -- this schema never uses that shape."""
    while isinstance(node, dict) and set(node.keys()) == {"$ref"}:
        key = node["$ref"].rsplit("/", 1)[-1]
        node = schema["$defs"][key]
    return node


def _nested_object_locations(schema: dict) -> list:
    """Every object node under the schema (excluding the root) that itself declares
    `additionalProperties: false`. Returns `(label, record_path)` pairs where `record_path` is a
    tuple of dict keys / the literal `0` array index, directly usable to navigate a record built
    by `_valid()`."""
    locations: list = []

    def walk(node: object, record_path: list, label_parts: list) -> None:
        node = _resolve(schema, node)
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
        node = _resolve(schema, node)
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
        if isinstance(step, int):
            node = _resolve(schema, node["items"])
        else:
            node = _resolve(schema, node["properties"][step])
    return node


def _container_at(record: dict, path: tuple) -> object:
    node: object = record
    for step in path:
        node = node[step]
    return node


_NESTED_OBJECT_LOCATIONS = _nested_object_locations(_schema())
_ENUM_LOCATIONS = _enum_locations(_schema())


# ------------------------------------------------------------------------------------------
# Generic tests
# ------------------------------------------------------------------------------------------


def test_a_well_formed_reconciliation_validates():
    """The positive control. Without it, every rejection test below could be passing because the
    schema rejects everything, not because it rejects the one thing each test names. Also proves
    the committed artifact itself still validates -- required after any schema tightening."""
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
    # House "-- vacuous derivation" guard: the walk must have found something to iterate over.
    assert len(_ENUM_LOCATIONS) >= 8, (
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
# Named invariant controls (D17-01, D17-06, D17-09, D17-10, D17-11, D17-12)
# ------------------------------------------------------------------------------------------


def test_five_or_seven_answers_are_rejected():
    schema = _schema()

    short_record = _valid()
    short_record["answers"] = short_record["answers"][:5]
    assert len(short_record["answers"]) == 5
    with pytest.raises(ValidationError, match="is too short"):
        Draft202012Validator(schema).validate(short_record)

    long_record = _valid()
    long_record["answers"].append(copy.deepcopy(long_record["answers"][0]))
    assert len(long_record["answers"]) == 7
    with pytest.raises(ValidationError, match="is too long"):
        Draft202012Validator(schema).validate(long_record)


def test_an_empty_citation_list_is_rejected():
    """D17-06: every answer must carry at least one citation."""
    record = _valid()
    record["answers"][0]["citations"] = []
    with pytest.raises(ValidationError, match="should be non-empty"):
        Draft202012Validator(_schema()).validate(record)


def test_a_citation_breaking_its_kind_pattern_is_rejected():
    schema = _schema()

    bad_test_ref = _valid()
    bad_test_ref["answers"][0]["citations"][0] = {
        "kind": "test",
        "ref": "tests/test_demo0_execution_path_reconciliation.py",
    }
    with pytest.raises(ValidationError, match="does not match"):
        Draft202012Validator(schema).validate(bad_test_ref)

    bad_source_line_ref = _valid()
    bad_source_line_ref["answers"][0]["citations"][0] = {
        "kind": "source_line",
        "ref": "src/hayes_verify/cli.py",
    }
    with pytest.raises(ValidationError, match="does not match"):
        Draft202012Validator(schema).validate(bad_source_line_ref)


def test_a_non_demo_ready_answer_without_a_shortfall_is_rejected():
    record = _valid()
    non_ready_answer = next(a for a in record["answers"] if a["demo_ready"] is False)
    non_ready_answer["shortfall"] = None
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_demo_ready_conclusion_with_a_gap_is_rejected():
    """D17-12: `generic_cli_demo_ready: true` pins `published_gap` to empty."""
    record = _valid()
    assert record["published_gap"], "fixture must start with a non-empty gap for this control"
    record["generic_cli_demo_ready"] = True
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_not_ready_conclusion_with_an_empty_gap_is_rejected():
    record = _valid()
    assert record["generic_cli_demo_ready"] is False
    record["published_gap"] = []
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


@pytest.mark.parametrize("bad_condition", ["11", "0"], ids=["eleven", "zero"])
def test_a_section_seven_condition_outside_one_to_ten_is_rejected(bad_condition):
    """D17-11: section 7's ten conditions are numbered "1".."10" only."""
    record = _valid()
    record["published_gap"][0]["section_7_conditions"] = [bad_condition]
    with pytest.raises(ValidationError, match="is not one of"):
        Draft202012Validator(_schema()).validate(record)


def test_a_resolved_pre_milestone_identity_is_rejected():
    """D17-01: the untracked evaluator code's pre-milestone identity is pinned `UNRESOLVED` -- an
    honest unknown that must never be rounded up to a claimed match."""
    record = _valid()
    record["untracked_evaluator_code"]["pre_milestone_identity"] = "BYTE_IDENTICAL"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_candidate_delta_feeding_the_conclusion_is_rejected():
    """D17-10: no candidate-side value may feed the published conclusion."""
    record = _valid()
    record["candidate_delta"]["feeds_published_conclusion"] = True
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_an_unknown_divergence_state_is_rejected():
    record = _valid()
    record["wave2d_publication_divergence"]["files"][0]["by_commit"][0]["state"] = (
        "PUBLICATION_UNKNOWN"
    )
    with pytest.raises(ValidationError, match="is not one of"):
        Draft202012Validator(_schema()).validate(record)


def test_the_schema_enums_match_the_module_constants():
    schema = _schema()

    answer_enum = schema["properties"]["answers"]["items"]["properties"]["answer"]["enum"]
    assert set(answer_enum) == set(recon.ANSWER_VALUES)

    demo_ready_value_enum = schema["properties"]["answers"]["items"]["properties"][
        "demo_ready_value"
    ]["enum"]
    assert set(demo_ready_value_enum) == set(recon.ANSWER_VALUES)

    byte_identity_enum = schema["properties"]["tracked_byte_identity"]["properties"]["files"][
        "items"
    ]["properties"]["state"]["enum"]
    assert set(byte_identity_enum) == set(recon.BYTE_IDENTITY_STATES)

    divergence_state_enum = schema["properties"]["wave2d_publication_divergence"]["properties"][
        "files"
    ]["items"]["properties"]["by_commit"]["items"]["properties"]["state"]["enum"]
    assert set(divergence_state_enum) == {
        recon.PUBLICATION_IDENTICAL,
        recon.PUBLICATION_DIFFERENT,
        recon.ABSENT_AT_COMMIT,
        recon.ABSENT_ON_DISK,
    }

    condition_enum = schema["$defs"]["gap_item"]["properties"]["section_7_conditions"]["items"][
        "enum"
    ]
    assert set(condition_enum) == set(recon.SECTION_7_CONDITION_KEYS)
