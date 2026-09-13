"""Negative controls proving `demo0_runtime_gap_matrix.schema.json`'s structural constraints
actually fire -- CLAUDE.md's own rule that a structural constraint ("additionalProperties: false
... enum ... required ... minItems/maxItems") is only a mitigation "with the negative control that
proves rejection fires" (Phase 18 plan 18-06, REUSE-02, REUSE-03, T-18-62 through T-18-65).

Mirrors `tests/test_demo0_component_reuse_matrix_schema.py`'s per-constraint-negative-control shape
and naming convention exactly (itself following `tests/test_demo0_authority_record_schema.py`'s
precedent). The schema is loaded once at module level via the module's own `SCHEMA_PATH` constant
(never a hard-coded path string), and `Draft202012Validator.check_schema` runs at import time so a
malformed schema fails at collection rather than inside a test. The committed artifact
(`hayes_verify.demo0_runtime_gap_matrix.DEFAULT_OUTPUT_PATH`) is the base record every negative
control mutates by exactly one targeted change via `copy.deepcopy` -- never a hand-typed fixture --
so a passing test proves the SCHEMA rejects the mutation, not that a hand-built fixture was already
invalid.

`test_a_citation_ref_that_fails_its_pattern_is_rejected` is the one exception: the JSON schema
itself declares no per-kind `ref` pattern (that constraint lives in Python, in
`demo0_runtime_gap_matrix.evidence_citation`'s own regex checks against `TEST_CITATION_PATTERN` /
`SOURCE_LINE_CITATION_PATTERN` / `ARTIFACT_PATH_CITATION_PATTERN`), so that one test exercises the
Python-level enforcement directly rather than the JSON schema validator -- both are
CLAUDE.md-compliant "named enforcing checks" for the same claim.

Every mutated record is validated in-process; no test in this file writes to disk at all.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

from hayes_verify import demo0_runtime_gap_matrix as g

REPO_ROOT: Path = Path(__file__).resolve().parents[1]


def _schema() -> dict:
    return json.loads(g.SCHEMA_PATH.read_text(encoding="utf-8"))


Draft202012Validator.check_schema(_schema())


def _committed_record() -> dict:
    return json.loads(g.DEFAULT_OUTPUT_PATH.read_text(encoding="utf-8"))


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
# additionalProperties: false inside every nested object kind (behavior block's seven kinds).
# ---------------------------------------------------------------------------------------------

_NESTED_OBJECT_CASES: tuple[tuple[str, tuple], ...] = (
    ("gap", ("gaps", 0)),
    ("criterion", ("gaps", 0, "criteria", 0)),
    ("citation", ("gaps", 0, "criteria", 0, "citations", 0)),
    ("unperformed_ruling", ("gaps", 2, "unperformed_ruling")),
    ("capability_scope_split", ("gaps", 2, "capability_scope_split")),
    ("absent_candidate_contracts_entry", ("absent_candidate_contracts", 0)),
    ("aa4_candidate_surface_member", ("aa4_candidate_surface", "members", 0)),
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
# Out-of-vocabulary values for each of the five closed enums (behavior block's five leaves).
# ---------------------------------------------------------------------------------------------

_ENUM_CASES: tuple[tuple[str, tuple, object], ...] = (
    ("status", ("gaps", 0, "status"), "resolved"),
    ("criterion_outcome", ("gaps", 0, "criteria", 0, "outcome"), "NOT-SATISFIED"),
    ("status_rule_arm", ("gaps", 0, "status_arm"), "PARTIALLY_OPEN_CAP"),
    ("citation_kind", ("gaps", 0, "criteria", 0, "citations", 0, "kind"), "artifact_paths"),
    ("citation_role", ("gaps", 0, "criteria", 0, "citations", 0, "role"), "evidences"),
)


@pytest.mark.parametrize(
    "label,path,near_miss", _ENUM_CASES, ids=[case[0] for case in _ENUM_CASES]
)
def test_an_out_of_vocabulary_value_is_rejected_for_every_closed_enum(label, path, near_miss):
    record = copy.deepcopy(_BASE_RECORD)
    container = _container_at(record, path[:-1])
    assert isinstance(container, dict), f"{label} did not resolve to a dict in the fixture record"
    container[path[-1]] = near_miss
    with pytest.raises(ValidationError, match="is not one of"):
        Draft202012Validator(_SCHEMA).validate(record)


# ---------------------------------------------------------------------------------------------
# A missing required field is rejected: at the root, in a gap, in a criterion, in a citation, and
# in gap 3's unperformed_ruling.
# ---------------------------------------------------------------------------------------------

_GAP_ITEM_SCHEMA: dict = _SCHEMA["$defs"]["gap_record"]
_CRITERION_ITEM_SCHEMA: dict = _SCHEMA["$defs"]["criterion_entry"]
_CITATION_ITEM_SCHEMA: dict = _SCHEMA["$defs"]["classified_citation"]
_UNPERFORMED_RULING_SCHEMA: dict = _SCHEMA["$defs"]["unperformed_ruling"]

_ROOT_REQUIRED: tuple[str, ...] = tuple(_SCHEMA["required"])
_GAP_REQUIRED: tuple[str, ...] = tuple(_GAP_ITEM_SCHEMA["required"])
_CRITERION_REQUIRED: tuple[str, ...] = tuple(_CRITERION_ITEM_SCHEMA["required"])
_CITATION_REQUIRED: tuple[str, ...] = tuple(_CITATION_ITEM_SCHEMA["required"])
_UNPERFORMED_RULING_REQUIRED: tuple[str, ...] = tuple(_UNPERFORMED_RULING_SCHEMA["required"])

assert len(_ROOT_REQUIRED) >= 10, f"root required walk found only {len(_ROOT_REQUIRED)}"
assert len(_GAP_REQUIRED) >= 5, f"gap required walk found only {len(_GAP_REQUIRED)}"
assert len(_CRITERION_REQUIRED) >= 5, (
    f"criterion required walk found only {len(_CRITERION_REQUIRED)}"
)
assert len(_CITATION_REQUIRED) >= 3, f"citation required walk found only {len(_CITATION_REQUIRED)}"
assert len(_UNPERFORMED_RULING_REQUIRED) >= 5, (
    f"unperformed_ruling required walk found only {len(_UNPERFORMED_RULING_REQUIRED)}"
)

# Gap 1 (index 0) is used for the gap/criterion/citation cases -- it carries no `then`-added
# required fields (those apply only to gap_number == 3), so deleting a base-required field here
# never gets confused with the conditional extension. Gap 3 (index 2) is used only for the
# unperformed_ruling case, since that object exists only on gap 3.
_MISSING_FIELD_CASES: tuple[tuple[str, tuple, str], ...] = (
    tuple(("root", (), field) for field in _ROOT_REQUIRED)
    + tuple(("gap", ("gaps", 0), field) for field in _GAP_REQUIRED)
    + tuple(
        ("criterion", ("gaps", 0, "criteria", 0), field) for field in _CRITERION_REQUIRED
    )
    + tuple(
        ("citation", ("gaps", 0, "criteria", 0, "citations", 0), field)
        for field in _CITATION_REQUIRED
    )
    + tuple(
        ("unperformed_ruling", ("gaps", 2, "unperformed_ruling"), field)
        for field in _UNPERFORMED_RULING_REQUIRED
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
# The gaps array's three-entry cardinality is enforced in both directions (spec section 10's own
# count).
# ---------------------------------------------------------------------------------------------


def test_a_gaps_array_of_two_or_four_is_rejected() -> None:
    """Section 10's own three is fixed, and a schema that admitted 2 or 4 would silently readmit a
    dropped or duplicated gap. Both directions. `gap_count` is deliberately left at its real (3)
    value in both records below -- it carries its own `const: 3` constraint, and changing it to
    match the mutated array length would trip that constraint instead of the minItems/maxItems
    constraint this test targets."""
    short_record = copy.deepcopy(_BASE_RECORD)
    short_record["gaps"] = short_record["gaps"][:2]
    assert len(short_record["gaps"]) == 2
    with pytest.raises(ValidationError, match="is too short"):
        Draft202012Validator(_SCHEMA).validate(short_record)

    long_record = copy.deepcopy(_BASE_RECORD)
    long_record["gaps"].append(copy.deepcopy(long_record["gaps"][-1]))
    assert len(long_record["gaps"]) == 4
    with pytest.raises(ValidationError, match="is too long"):
        Draft202012Validator(_SCHEMA).validate(long_record)


# ---------------------------------------------------------------------------------------------
# D18-12: a ruling status other than NOT_PERFORMED is unrepresentable.
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "bad_status",
    ("PERFORMED", "APPROVED", "not_performed", ""),
    ids=["PERFORMED", "APPROVED", "lowercase", "empty"],
)
def test_a_ruling_status_other_than_not_performed_is_rejected(bad_status) -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["gaps"][2]["unperformed_ruling"]["ruling_status"] = bad_status
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(record)


# ---------------------------------------------------------------------------------------------
# D18-15: an admitted candidate-surface member is unrepresentable.
# ---------------------------------------------------------------------------------------------


def test_an_admitted_candidate_surface_member_is_rejected() -> None:
    record = copy.deepcopy(_BASE_RECORD)
    record["aa4_candidate_surface"]["members"][0]["authority_admitted"] = True
    with pytest.raises(ValidationError):
        Draft202012Validator(_SCHEMA).validate(record)


# ---------------------------------------------------------------------------------------------
# A citation ref that fails its kind's own pattern is refused -- Python-level enforcement
# (the schema itself declares no per-kind ref pattern; see module docstring).
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "kind,bad_ref",
    (
        (
            g.TEST_CITATION_KIND,
            "tests/test_demo0_runtime_gap_matrix_mutation_kills.py::not_a_test_function",
        ),
        ("source_line", "src/hayes_verify/demo0_runtime_gap_matrix.py"),
        (g.ARTIFACT_PATH_CITATION_KIND, "src\\hayes_verify\\demo0_runtime_gap_matrix.py"),
    ),
    ids=["test", "source_line", "artifact_path"],
)
def test_a_citation_ref_that_fails_its_pattern_is_rejected(kind, bad_ref) -> None:
    with pytest.raises(g.RuntimeGapMatrixInvalidError):
        g.evidence_citation(bad_ref, kind=kind, repository_root=REPO_ROOT)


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
    assert len(object_nodes) >= 7, f"object-node walk found only {len(object_nodes)} -- vacuous"
    for node in object_nodes:
        assert node.get("additionalProperties") is False, node


# ---------------------------------------------------------------------------------------------
# The committed record and schema are byte-unchanged after every test in this file has run.
# ---------------------------------------------------------------------------------------------


def test_the_committed_record_still_validates_under_the_committed_schema() -> None:
    """Backstop: re-reads both files fresh from disk (never the module-level cached copies) and
    re-validates -- proving no negative control above leaked a mutation into the real files."""
    fresh_schema = json.loads(g.SCHEMA_PATH.read_text(encoding="utf-8"))
    fresh_record = json.loads(g.DEFAULT_OUTPUT_PATH.read_text(encoding="utf-8"))
    errors = sorted(
        Draft202012Validator(fresh_schema).iter_errors(fresh_record), key=lambda e: list(e.path)
    )
    if errors:
        first = errors[0]
        pytest.fail(f"{first.json_path}: {first.message}")
