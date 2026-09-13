"""Negative controls proving `demo0_component_reuse_matrix.schema.json`'s structural constraints
actually fire -- CLAUDE.md's own rule that a structural constraint ("additionalProperties: false
... enum ... required ... minItems/maxItems") is only a mitigation "with the negative control that
proves rejection fires" (Phase 18 plan 18-02, REUSE-01, T-18-16, T-18-17).

Mirrors `tests/test_demo0_authority_record_schema.py`'s per-constraint-negative-control shape and
naming convention. The schema is loaded once at module level via the module's own `SCHEMA_PATH`
constant (never a hard-coded path string), and `Draft202012Validator.check_schema` runs at import
time so a malformed schema fails at collection rather than inside a test. The committed artifact
(`hayes_verify.demo0_component_reuse_matrix.DEFAULT_OUTPUT_PATH`) is the base record every
negative control mutates by exactly one targeted change via `copy.deepcopy` -- never a hand-typed
fixture -- so a passing test proves the SCHEMA rejects the mutation, not that a hand-built fixture
was already invalid.

`test_a_citation_ref_that_fails_its_pattern_is_rejected` is the one exception: the JSON schema
itself declares no per-kind `ref` pattern (that constraint lives in Python, in
`demo0_component_reuse_matrix._classified_citation`'s own regex checks against
`TEST_CITATION_PATTERN` / `SOURCE_LINE_CITATION_PATTERN` / `ARTIFACT_PATH_CITATION_PATTERN`), so
that one test exercises the Python-level enforcement directly rather than the JSON schema
validator -- both are CLAUDE.md-compliant "named enforcing checks" for the same claim.

Every mutated record is validated in-process; no test in this file writes to disk at all.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

from hayes_verify import demo0_component_reuse_matrix as m

REPO_ROOT: Path = Path(__file__).resolve().parents[1]


def _schema() -> dict:
    return json.loads(m.SCHEMA_PATH.read_text(encoding="utf-8"))


Draft202012Validator.check_schema(_schema())


def _committed_record() -> dict:
    return json.loads(m.DEFAULT_OUTPUT_PATH.read_text(encoding="utf-8"))


_BASE_RECORD: dict = _committed_record()
_SCHEMA: dict = _schema()

_NOT_A_MEMBER = "__NOT_A_MEMBER__"


def _container_at(record: dict, path: tuple) -> object:
    node: object = record
    for step in path:
        node = node[step]
    return node


# ---------------------------------------------------------------------------------------------
# Positive control + root-level additionalProperties.
# ---------------------------------------------------------------------------------------------


def test_a_well_formed_record_validates() -> None:
    """The positive control -- without it, every rejection test below could be passing because
    the schema rejects everything, not because it rejects the one thing each test names."""
    assert list(Draft202012Validator(_SCHEMA).iter_errors(_BASE_RECORD)) == []


def test_an_unknown_key_is_rejected_at_the_root() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["surprise"] = 1
    with pytest.raises(ValidationError, match="surprise"):
        Draft202012Validator(_SCHEMA).validate(record)


# ---------------------------------------------------------------------------------------------
# additionalProperties: false inside every nested object kind (D18-14, T-18-16).
# ---------------------------------------------------------------------------------------------

_NESTED_OBJECT_CASES: tuple[tuple[str, tuple], ...] = (
    ("component", ("components", 0)),
    ("citation", ("components", 0, "citations", 0)),
    ("reuse_context", ("reuse_context",)),
    ("section_nine_at_minimum_reconciliation", ("section_nine_at_minimum_reconciliation",)),
    ("frozen_binding_facts_entry", ("components", 0, "frozen_binding_facts", 0)),
    ("carrier_facts_entry", ("components", 3, "carrier_facts", 0)),
)


@pytest.mark.parametrize(
    "label,path", _NESTED_OBJECT_CASES, ids=[case[0] for case in _NESTED_OBJECT_CASES]
)
def test_an_unknown_key_is_rejected_inside_every_nested_object(label, path) -> None:
    record = copy.deepcopy(_BASE_RECORD)
    container = _container_at(record, path)
    assert isinstance(container, dict), f"{label} did not resolve to a dict in the fixture record"
    container["__surprise_key__"] = "nope"
    with pytest.raises(ValidationError, match="surprise_key"):
        Draft202012Validator(_SCHEMA).validate(record)


# ---------------------------------------------------------------------------------------------
# Out-of-vocabulary values for each of the four closed enums (five leaf locations).
# ---------------------------------------------------------------------------------------------

_ENUM_CASES: tuple[tuple[str, tuple], ...] = (
    ("classification", ("components", 0, "classification")),
    ("precedence_arm", ("components", 0, "precedence_arm")),
    ("discovery_status", ("components", 0, "discovery_status")),
    ("citation_kind", ("components", 0, "citations", 0, "kind")),
    ("citation_role", ("components", 0, "citations", 0, "role")),
)


@pytest.mark.parametrize("label,path", _ENUM_CASES, ids=[case[0] for case in _ENUM_CASES])
def test_an_out_of_vocabulary_value_is_rejected_for_every_closed_enum(label, path) -> None:
    record = copy.deepcopy(_BASE_RECORD)
    container = _container_at(record, path[:-1])
    assert isinstance(container, dict), f"{label} did not resolve to a dict in the fixture record"
    container[path[-1]] = _NOT_A_MEMBER
    with pytest.raises(ValidationError, match="is not one of"):
        Draft202012Validator(_SCHEMA).validate(record)


# ---------------------------------------------------------------------------------------------
# A missing required field is rejected, at the root, in a component, and in a citation.
# ---------------------------------------------------------------------------------------------

_COMPONENT_ITEM_SCHEMA: dict = _SCHEMA["properties"]["components"]["items"]
_CITATION_ITEM_SCHEMA: dict = _COMPONENT_ITEM_SCHEMA["properties"]["citations"]["items"]

_ROOT_REQUIRED: tuple[str, ...] = tuple(_SCHEMA["required"])
_COMPONENT_REQUIRED: tuple[str, ...] = tuple(_COMPONENT_ITEM_SCHEMA["required"])
_CITATION_REQUIRED: tuple[str, ...] = tuple(_CITATION_ITEM_SCHEMA["required"])

assert len(_ROOT_REQUIRED) >= 5, f"root required walk found only {len(_ROOT_REQUIRED)}"
assert len(_COMPONENT_REQUIRED) >= 5, (
    f"component required walk found only {len(_COMPONENT_REQUIRED)}"
)
assert len(_CITATION_REQUIRED) >= 3, f"citation required walk found only {len(_CITATION_REQUIRED)}"

_MISSING_FIELD_CASES: tuple[tuple[str, tuple, str], ...] = (
    tuple(("root", (), field) for field in _ROOT_REQUIRED)
    + tuple(("component", ("components", 0), field) for field in _COMPONENT_REQUIRED)
    + tuple(("citation", ("components", 0, "citations", 0), field) for field in _CITATION_REQUIRED)
    + (
        ("carrier_facts_entry", ("components", 3, "carrier_facts", 0), "path"),
        ("carrier_facts_entry", ("components", 3, "carrier_facts", 0), "classification"),
        ("carrier_facts_entry", ("components", 3, "carrier_facts", 0), "authority_admitted"),
        ("carrier_facts_entry", ("components", 3, "carrier_facts", 0), "aa4_governed_surface"),
        ("frozen_binding_facts_entry", ("components", 0, "frozen_binding_facts", 0), "path"),
    )
)


@pytest.mark.parametrize(
    "label,path,field",
    _MISSING_FIELD_CASES,
    ids=[f"{case[0]}.{case[2]}" for case in _MISSING_FIELD_CASES],
)
def test_a_missing_required_field_is_rejected(label, path, field) -> None:
    record = copy.deepcopy(_BASE_RECORD)
    container = _container_at(record, path) if path else record
    assert isinstance(container, dict), f"{label}.{field} did not resolve to a dict"
    del container[field]
    with pytest.raises(ValidationError, match="is a required property"):
        Draft202012Validator(_SCHEMA).validate(record)


# ---------------------------------------------------------------------------------------------
# The components array's fourteen-row cardinality is enforced in both directions (D18-04).
# ---------------------------------------------------------------------------------------------


def test_a_components_array_of_thirteen_or_fifteen_is_rejected() -> None:
    """D18-04's own fourteen is a decision, and a schema that admitted 13 or 15 would silently
    readmit a dropped or duplicated row. Both directions."""
    # component_count is deliberately left at its real (14) value in both records below -- it
    # carries its own `const: 14` constraint, and changing it to match the mutated array length
    # would trip that constraint instead of the minItems/maxItems constraint this test targets.
    short_record = copy.deepcopy(_BASE_RECORD)
    short_record["components"] = short_record["components"][:13]
    assert len(short_record["components"]) == 13
    with pytest.raises(ValidationError, match="is too short"):
        Draft202012Validator(_SCHEMA).validate(short_record)

    long_record = copy.deepcopy(_BASE_RECORD)
    long_record["components"].append(copy.deepcopy(long_record["components"][-1]))
    assert len(long_record["components"]) == 15
    with pytest.raises(ValidationError, match="is too long"):
        Draft202012Validator(_SCHEMA).validate(long_record)


# ---------------------------------------------------------------------------------------------
# A citation ref that fails its kind's own pattern is refused -- Python-level enforcement
# (the schema itself declares no per-kind ref pattern; see module docstring).
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "kind,bad_ref",
    (
        ("test", "tests/test_demo0_component_reuse_matrix.py::not_a_test_function"),
        ("source_line", "src/hayes_verify/demo0_component_reuse_matrix.py"),
        ("artifact_path", "src\\hayes_verify\\demo0_component_reuse_matrix.py"),
    ),
    ids=["test", "source_line", "artifact_path"],
)
def test_a_citation_ref_that_fails_its_pattern_is_rejected(kind, bad_ref) -> None:
    with pytest.raises(m.ComponentReuseMatrixRefusedError):
        m._classified_citation(bad_ref, kind=kind, role="evidence", repository_root=REPO_ROOT)


# ---------------------------------------------------------------------------------------------
# additionalProperties: false at every object level of the schema, walked mechanically.
# ---------------------------------------------------------------------------------------------


def _walk_object_nodes(node: object) -> list:
    found: list = []
    if isinstance(node, dict):
        if node.get("type") == "object" and "properties" in node:
            found.append(node)
        for value in node.values():
            found.extend(_walk_object_nodes(value))
    elif isinstance(node, list):
        for item in node:
            found.extend(_walk_object_nodes(item))
    return found


def test_the_schema_declares_additional_properties_false_at_every_object_level() -> None:
    object_nodes = _walk_object_nodes(_SCHEMA)
    assert len(object_nodes) >= 4, f"object-node walk found only {len(object_nodes)} -- vacuous"
    for node in object_nodes:
        assert node.get("additionalProperties") is False, node


# ---------------------------------------------------------------------------------------------
# The committed record and schema are byte-unchanged after every test in this file has run.
# ---------------------------------------------------------------------------------------------


def test_the_committed_record_still_validates_under_the_committed_schema() -> None:
    """Backstop: re-reads both files fresh from disk (never the module-level cached copies) and
    re-validates -- proving no negative control above leaked a mutation into the real files."""
    fresh_schema = json.loads(m.SCHEMA_PATH.read_text(encoding="utf-8"))
    fresh_record = json.loads(m.DEFAULT_OUTPUT_PATH.read_text(encoding="utf-8"))
    errors = sorted(
        Draft202012Validator(fresh_schema).iter_errors(fresh_record), key=lambda e: list(e.path)
    )
    if errors:
        first = errors[0]
        pytest.fail(f"{first.json_path}: {first.message}")
