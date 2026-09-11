"""Negative controls proving every structural constraint in
`schemas/demo0_control_support_matrix.schema.json` actually rejects -- CLAUDE.md's own rule that a
`mitigate` disposition needs a named enforcing check, applied at the schema layer (T-16-30, Plan
16-05 Task 3).

Locations are derived by walking the parsed schema itself (resolving `$ref` into `$defs`), never
hand-listed, so a future nested object or enum is covered automatically. The real committed matrix
has `demo_eligible_count == 0` and `machine_ready_count == 0` (measured) -- no real row is eligible
or MACHINE_READY, so the CTRL-03/D16-13 cross-field invariant tests build a synthetic row instead
of mutating a real one.
"""

from __future__ import annotations

import copy
import itertools
import json
import re
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

from hayes_verify import demo0_control_support_matrix as m

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schemas" / "demo0_control_support_matrix.schema.json"
MATRIX_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_control_support_matrix.json"

_NOT_A_MEMBER = "__NOT_A_MEMBER__"


def _schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def _committed() -> dict:
    return json.loads(MATRIX_PATH.read_text(encoding="utf-8"))


def _matrix() -> dict:
    return copy.deepcopy(_committed())


# ------------------------------------------------------------------------------------------
# Schema walkers -- derive test surfaces from the parsed schema itself, resolving $ref into
# $defs, rather than hand-listing them.
# ------------------------------------------------------------------------------------------


def _resolve_ref(schema: dict, ref: str) -> dict:
    assert ref.startswith("#/"), ref
    node: object = schema
    for part in ref[2:].split("/"):
        node = node[part]
    return node


def _resolve(schema: dict, node: object) -> object:
    while isinstance(node, dict) and "$ref" in node:
        node = _resolve_ref(schema, node["$ref"])
    return node


def _nested_object_locations(schema: dict) -> list:
    """Every object node under the schema (excluding the root) that itself declares
    `additionalProperties: false`, reached by walking `properties`/`items` and resolving `$ref`.
    Returns `(label, record_path)` pairs, `record_path` directly usable against `_matrix()`."""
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
    """Every `enum` leaf in the schema, resolving `$ref`, as `(record_path, enum_values)`."""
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


def _pattern_locations(schema: dict) -> list:
    """Every `pattern` leaf in the schema (a string-typed field constrained by a regex), resolving
    `$ref`, as `(record_path, pattern)`. Mirrors `_enum_locations` exactly -- CR16-03: this
    repository's own CLAUDE.md rule ("a mitigation must name what enforces it") applied at the
    schema layer, since a declared `pattern` with no proving negative control reads as validated
    without actually being exercised. A `propertyNames.pattern` (the candidate-block key-prefix
    constraint, already covered by `test_an_unprefixed_candidate_key_is_rejected`) is never picked
    up here: `propertyNames` is not a `properties`/`items` child, so `walk` never descends into
    it, and the object node that carries it has no `pattern` key of its own."""
    locations: list = []

    def walk(node: object, record_path: list) -> None:
        node = _resolve(schema, node)
        if not isinstance(node, dict):
            return
        if "pattern" in node:
            locations.append((tuple(record_path), node["pattern"]))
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
    node = _resolve(schema, schema)
    for step in path:
        node = node["items"] if isinstance(step, int) else node["properties"][step]
        node = _resolve(schema, node)
    return node


def _container_at(record: dict, path: tuple) -> object:
    node: object = record
    for step in path:
        node = node[step]
    return node


_NESTED_OBJECT_LOCATIONS = _nested_object_locations(_schema())
_ENUM_LOCATIONS = _enum_locations(_schema())
_PATTERN_LOCATIONS = _pattern_locations(_schema())


# ------------------------------------------------------------------------------------------
# Positive control and generic structural rejections
# ------------------------------------------------------------------------------------------


def test_a_well_formed_matrix_validates() -> None:
    """The positive control. Without it, every rejection test below could be passing because the
    schema rejects everything, not because it rejects the one thing each test names."""
    assert list(Draft202012Validator(_schema()).iter_errors(_matrix())) == []


def test_an_unknown_key_is_rejected_at_the_root() -> None:
    matrix = _matrix()
    matrix["surprise"] = 1
    with pytest.raises(ValidationError, match="surprise"):
        Draft202012Validator(_schema()).validate(matrix)


@pytest.mark.parametrize(
    "label,path",
    _NESTED_OBJECT_LOCATIONS,
    ids=[loc[0] for loc in _NESTED_OBJECT_LOCATIONS],
)
def test_an_unknown_key_is_rejected_inside_every_nested_object(label, path) -> None:
    matrix = _matrix()
    container = _container_at(matrix, path)
    assert isinstance(container, dict), f"{label} did not resolve to a dict in the fixture matrix"
    container["__surprise_key__"] = "nope"
    with pytest.raises(ValidationError, match="surprise_key"):
        Draft202012Validator(_schema()).validate(matrix)


def test_an_out_of_vocabulary_value_is_rejected_for_every_closed_enum() -> None:
    assert len(_ENUM_LOCATIONS) >= 8, (
        f"enum walk found only {len(_ENUM_LOCATIONS)} enums -- vacuous derivation"
    )
    schema = _schema()
    for path, enum_values in _ENUM_LOCATIONS:
        assert _NOT_A_MEMBER not in enum_values
        matrix = _matrix()
        container = _container_at(matrix, path[:-1])
        container[path[-1]] = _NOT_A_MEMBER
        with pytest.raises(ValidationError, match="is not one of"):
            Draft202012Validator(schema).validate(matrix)


_PATTERN_NEGATIVE_VALUE = "NOT-A-VALID-PATTERN-MATCH"


def test_a_value_violating_every_pattern_constraint_is_rejected() -> None:
    """CR16-03: `test_an_out_of_vocabulary_value_is_rejected_for_every_closed_enum`'s own pattern
    applied to the schema's three `pattern`-constrained fields (`control_id`'s
    `^EMS-CTRL-0(0[1-9]|[1-7][0-9]|80)$`, and `hayes_verify_commit`/`ems_commit`'s two 40-hex
    commit patterns) -- located by walking the parsed schema itself, never hand-listed, so a
    future `pattern` addition is covered automatically. Positive control first: the real committed
    matrix's own current value at every located pattern already satisfies that pattern (a
    positive-control failure here would mean the location-resolution above is wrong, not that the
    schema itself is broken) -- without it, the rejection below could be passing because the
    schema rejects everything at that path, not because it rejects specifically a
    pattern-violating value."""
    assert len(_PATTERN_LOCATIONS) >= 3, (
        f"pattern walk found only {len(_PATTERN_LOCATIONS)} pattern constraints -- vacuous "
        "derivation"
    )
    schema = _schema()
    for path, pattern in _PATTERN_LOCATIONS:
        assert not re.fullmatch(pattern, _PATTERN_NEGATIVE_VALUE), (path, pattern)

        matrix = _matrix()
        container = _container_at(matrix, path[:-1])
        current_value = container[path[-1]]
        assert current_value is None or re.fullmatch(pattern, current_value), (
            path,
            pattern,
            current_value,
        )

        container[path[-1]] = _PATTERN_NEGATIVE_VALUE
        with pytest.raises(ValidationError, match="does not match"):
            Draft202012Validator(schema).validate(matrix)


@pytest.mark.parametrize("bad_value", ["PASS", "BLOCKED", "", "machine_ready"])
def test_machine_support_state_outside_the_nine_is_rejected(bad_value) -> None:
    matrix = _matrix()
    matrix["rows"][0]["machine_support_state"] = bad_value
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(matrix)


_MISSING_REQUIRED_FIELD_CASES = tuple(
    [("root", (), field) for field in _schema()["required"]]
    + [("row", ("rows", 0), field) for field in _schema()["$defs"]["control_row"]["required"]]
)


@pytest.mark.parametrize(
    "label,path,field",
    _MISSING_REQUIRED_FIELD_CASES,
    ids=[f"{label}.{field}" for label, _, field in _MISSING_REQUIRED_FIELD_CASES],
)
def test_a_missing_required_field_is_rejected(label, path, field) -> None:
    matrix = _matrix()
    container = _container_at(matrix, path)
    del container[field]
    with pytest.raises(ValidationError, match="is a required property"):
        Draft202012Validator(_schema()).validate(matrix)


def test_seventy_nine_or_eighty_one_rows_are_rejected() -> None:
    short_matrix = _matrix()
    short_matrix["rows"] = short_matrix["rows"][:79]
    assert len(short_matrix["rows"]) == 79
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(short_matrix)

    long_matrix = _matrix()
    long_matrix["rows"].append(copy.deepcopy(long_matrix["rows"][0]))
    assert len(long_matrix["rows"]) == 81
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(long_matrix)


# ------------------------------------------------------------------------------------------
# Cross-field invariants (CTRL-03, D16-13) -- built from a synthetic row since no real row is
# eligible or MACHINE_READY at this pin.
# ------------------------------------------------------------------------------------------


def _demonstrated_condition() -> dict:
    return {"status": "DEMONSTRATED", "reason_codes": ["SYNTHETIC"], "evidence": ["synthetic"]}


def _not_demonstrated_condition() -> dict:
    return {
        "status": "NOT_DEMONSTRATED",
        "reason_codes": ["SYNTHETIC"],
        "evidence": ["synthetic"],
    }


def _synthetic_eligible_row() -> dict:
    """A row copied from the real committed matrix, forced eligible and MACHINE_READY with all
    ten conditions DEMONSTRATED -- the baseline every mutation test below starts from."""
    row = copy.deepcopy(_committed()["rows"][0])
    row["demo_eligible"] = True
    row["blocking_reason"] = None
    row["machine_support_state"] = "MACHINE_READY"
    row["requires_human_review"] = "HUMAN_REVIEW_REQUIREMENT_UNDETERMINED"
    row["eligibility_conditions"] = {
        key: _demonstrated_condition() for key in map(str, range(1, 11))
    }
    return row


def test_an_eligible_row_with_an_undemonstrated_condition_is_rejected() -> None:
    base_row = _synthetic_eligible_row()
    baseline_matrix = _matrix()
    baseline_matrix["rows"][0] = base_row
    assert list(Draft202012Validator(_schema()).iter_errors(baseline_matrix)) == [], (
        "the synthetic eligible baseline row must itself validate"
    )

    for key in map(str, range(1, 11)):
        mutated_matrix = _matrix()
        mutated_row = copy.deepcopy(base_row)
        mutated_row["eligibility_conditions"][key] = _not_demonstrated_condition()
        mutated_matrix["rows"][0] = mutated_row
        with pytest.raises(ValidationError):
            Draft202012Validator(_schema()).validate(mutated_matrix)


def test_an_eligible_row_carrying_a_blocking_reason_is_rejected() -> None:
    row = _synthetic_eligible_row()
    row["blocking_reason"] = "synthetic non-null reason"
    matrix = _matrix()
    matrix["rows"][0] = row
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(matrix)


def test_an_ineligible_row_without_a_blocking_reason_is_rejected() -> None:
    matrix = _matrix()
    matrix["rows"][0]["demo_eligible"] = False
    matrix["rows"][0]["blocking_reason"] = None
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(matrix)


def test_machine_ready_with_an_undemonstrated_machine_condition_is_rejected() -> None:
    base_row = _synthetic_eligible_row()
    baseline_matrix = _matrix()
    baseline_matrix["rows"][0] = base_row
    assert list(Draft202012Validator(_schema()).iter_errors(baseline_matrix)) == [], (
        "the synthetic MACHINE_READY baseline row must itself validate"
    )

    for key in m.MACHINE_SIDE_CONDITION_KEYS:
        mutated_matrix = _matrix()
        mutated_row = copy.deepcopy(base_row)
        mutated_row["eligibility_conditions"][key] = _not_demonstrated_condition()
        mutated_row["demo_eligible"] = False
        mutated_row["blocking_reason"] = "synthetic: machine-side condition undemonstrated"
        mutated_matrix["rows"][0] = mutated_row
        with pytest.raises(ValidationError):
            Draft202012Validator(_schema()).validate(mutated_matrix)


def test_nine_or_eleven_condition_keys_are_rejected() -> None:
    short_matrix = _matrix()
    del short_matrix["rows"][0]["eligibility_conditions"]["10"]
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(short_matrix)

    long_matrix = _matrix()
    long_matrix["rows"][0]["eligibility_conditions"]["11"] = _demonstrated_condition()
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(long_matrix)


def test_a_no_source_value_carrying_a_value_is_rejected() -> None:
    matrix = _matrix()
    matrix["rows"][0]["collector"] = {
        "state": "NO_SOURCE",
        "value": "should-be-null",
        "source_paths": ["hayes-verify:registry/wave2d_evaluator_registry_v1_5.json"],
        "detail": "synthetic",
    }
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(matrix)


def test_no_field_accepts_another_concepts_values() -> None:
    checked = 0
    for (concept_a, _field_a), (concept_b, field_b) in itertools.permutations(
        m.LIFECYCLE_CONCEPT_FIELDS, 2
    ):
        vocab_a = m.LIFECYCLE_CONCEPT_VOCABULARIES[concept_a]
        vocab_b = m.LIFECYCLE_CONCEPT_VOCABULARIES[concept_b]
        for token in vocab_a - vocab_b:
            matrix = _matrix()
            matrix["rows"][0][field_b] = token
            with pytest.raises(ValidationError):
                Draft202012Validator(_schema()).validate(matrix)
            checked += 1
    assert checked > 0, "no foreign-token pair was exercised -- vacuous derivation"


def test_an_unprefixed_candidate_key_is_rejected() -> None:
    block_matrix = _matrix()
    block_matrix["rows"][0]["candidate_classification"]["unprefixed_key"] = "nope"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(block_matrix)

    summary_matrix = _matrix()
    summary_matrix["candidate_delta_summary"]["unprefixed_key"] = "nope"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(summary_matrix)


@pytest.mark.parametrize(
    "field,token",
    [
        ("machine_result_state", "MACHINE_RESULT_NOT_PRODUCED_NO_RUN"),
        ("final_acceptance_state", "FINAL_ACCEPTANCE_NOT_PERFORMED_NO_RUN"),
        ("evidence_promotion_state", "EVIDENCE_PROMOTION_NOT_PERFORMED_NO_RUN"),
    ],
)
def test_the_run_dependent_fields_accept_only_their_token(field, token) -> None:
    matrix = _matrix()
    assert matrix["rows"][0][field] == token
    matrix["rows"][0][field] = "SOMETHING_ELSE"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(matrix)
