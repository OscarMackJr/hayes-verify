"""CONTRACT-02 negative controls: a supported-control profile without an approval record is
schema-invalid, a free-text approver field never satisfies the approval schema, a
DEVELOPER_RULING_RECORD approval must cite a committed ruling record by repository-relative
`.planning/` path and 40-hex commit, and a fixture approval marker excludes a ruling-record
citation by construction (D21-07, D21-08).

Every rejection test mutates a `copy.deepcopy` of the committed fixture-approved profile by
exactly one targeted change -- never a hand-typed document -- so a passing test proves the SCHEMA
(or `profile_semantic_problems`) rejects that mutation, not that some hand-built object was
already invalid. The positive control
(`test_the_fixture_approved_profile_validates_with_zero_errors`) is what makes every rejection
test meaningful.

The `_weakened` legs (`test_the_approval_requirement_is_load_bearing`,
`test_the_approval_kind_exclusivity_is_load_bearing`) are the load-bearing proof CLAUDE.md's
threat-model rule requires: a mitigation that removes its own constraint and observes the invalid
document accepted, rather than merely asserting that a constraint exists.

Task 1's first two tests were observed RED (as a scratch probe, before this module and the gate
module existed) before the schema, `demo1a_contracts.py` additions and the fixture were written;
Task 2's own load-bearing legs were then observed RED against a working copy of
`schemas/demo1a_supported_control_profile.schema.json` with each constraint removed by hand and
restored by hand (override 2) -- see `21-RED-OBSERVATIONS.md` § 21-02 Task 1 and § 21-02 Task 2
for the quoted runs.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_supported_control_profile_schema.py
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1a_contracts as c

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SCHEMA_DIR: Final[Path] = REPO_ROOT / "schemas"
FIXTURE_PATH: Final[Path] = (
    REPO_ROOT
    / "tests"
    / "fixtures"
    / "demo1a"
    / "contracts"
    / "supported_control_profile.fixture_approved.json"
)

# The sentinel parametrize case for "the key is absent entirely" -- distinct from both `""` and
# any other real value, mirroring `test_demo1a_target_contract_schema.py`'s own `_DELETE_KEY`.
_DELETE_KEY: Final[object] = object()

# A schema-valid ruling-record citation used by every DEVELOPER_RULING_RECORD test below that is
# not itself testing the citation's own shape. Synthetic (override 4); never a real commit or
# path this repository's history actually carries a ruling at.
_VALID_RULING_RECORD_COMMIT: Final[str] = "1" * 40
_VALID_RULING_RECORD_PATH: Final[str] = ".planning/phases/99-throwaway/99-RULING.md"


def _valid() -> dict:
    """A fresh `json.loads` of the committed fixture-approved profile -- never a shared mutable
    object."""
    return json.loads(FIXTURE_PATH.read_bytes().decode("utf-8"))


# ---------------------------------------------------------------------------------------------
# The positive control
# ---------------------------------------------------------------------------------------------


def test_the_fixture_approved_profile_validates_with_zero_errors() -> None:
    assert c.supported_control_profile_errors(_valid()) == []
    assert c.profile_semantic_problems(_valid()) == []


# ---------------------------------------------------------------------------------------------
# T-21-10: a profile without an approval block is schema-invalid, and the requirement is
# load-bearing
# ---------------------------------------------------------------------------------------------


def test_a_profile_without_an_approval_block_is_schema_invalid() -> None:
    document = _valid()
    del document["approval"]
    errors = c.supported_control_profile_errors(document)
    assert errors
    assert any("approval" in error for error in errors), errors


def test_the_approval_requirement_is_load_bearing() -> None:
    """With `approval` removed from the root `required` array in an in-memory copy, the same
    approval-less profile validates with zero errors -- proving the rejection above fires because
    of that constraint."""
    document = _valid()
    del document["approval"]

    schemas = copy.deepcopy(c.load_contract_schemas())
    root = schemas[c.SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME]
    root["required"] = [name for name in root["required"] if name != "approval"]
    assert c.supported_control_profile_errors(document, schemas=schemas) == []


# ---------------------------------------------------------------------------------------------
# T-21-12: a free-text approver field never satisfies the approval schema
# ---------------------------------------------------------------------------------------------


def test_a_free_text_approver_field_does_not_satisfy_the_approval_schema() -> None:
    only_free_text = _valid()
    only_free_text["approval"] = {"approved_by": "developer", "approved_on": "2026-09-17"}
    assert c.supported_control_profile_errors(only_free_text)

    fixture_plus_free_text = _valid()
    fixture_plus_free_text["approval"]["approver_name"] = "developer"
    assert c.supported_control_profile_errors(fixture_plus_free_text)


# ---------------------------------------------------------------------------------------------
# T-21-13/D21-08: a DEVELOPER_RULING_RECORD approval must cite a well-formed ruling record
# ---------------------------------------------------------------------------------------------


def test_a_developer_ruling_approval_without_a_ruling_record_citation_is_rejected() -> None:
    document = _valid()
    document["approval"] = {
        "approval_kind": "DEVELOPER_RULING_RECORD",
        "approved_on": "2026-09-17",
    }
    assert c.supported_control_profile_errors(document)


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("commit", "62a8955"),
        ("path", "../ems/record.md"),
        ("path", ".planning/../CLAUDE.md"),
        ("path", "docs/ruling.md"),
        ("path", "/abs/record.md"),
    ],
    ids=[
        "short_commit",
        "leading_escape_path",
        "embedded_escape_path",
        "outside_planning_path",
        "absolute_path",
    ],
)
def test_a_ruling_record_citation_with_a_short_commit_or_escaping_path_is_rejected(
    field: str, value: str
) -> None:
    document = _valid()
    ruling_record = {"path": _VALID_RULING_RECORD_PATH, "commit": _VALID_RULING_RECORD_COMMIT}
    ruling_record[field] = value
    document["approval"] = {
        "approval_kind": "DEVELOPER_RULING_RECORD",
        "approved_on": "2026-09-17",
        "ruling_record": ruling_record,
    }
    errors = c.supported_control_profile_errors(document)
    assert errors, (field, value)


# ---------------------------------------------------------------------------------------------
# T-21-11: the two approval kinds are mutually exclusive, and the exclusivity is load-bearing
# ---------------------------------------------------------------------------------------------


def test_an_approval_carrying_both_a_fixture_marker_and_a_ruling_record_is_rejected() -> None:
    ruling_record = {"path": _VALID_RULING_RECORD_PATH, "commit": _VALID_RULING_RECORD_COMMIT}

    developer_kind = _valid()
    developer_kind["approval"] = {
        "approval_kind": "DEVELOPER_RULING_RECORD",
        "approved_on": "2026-09-17",
        "ruling_record": ruling_record,
        "fixture_marker": "FIXTURE_APPROVAL_NOT_A_DEVELOPER_RULING",
    }
    assert c.supported_control_profile_errors(developer_kind)

    fixture_kind = _valid()
    fixture_kind["approval"] = {
        "approval_kind": "FIXTURE_APPROVAL_MARKER",
        "approved_on": "2026-09-17",
        "ruling_record": ruling_record,
        "fixture_marker": "FIXTURE_APPROVAL_NOT_A_DEVELOPER_RULING",
    }
    assert c.supported_control_profile_errors(fixture_kind)


def test_the_approval_kind_exclusivity_is_load_bearing() -> None:
    """With the `allOf` exclusivity rule removed from `$defs.approval` in an in-memory copy, the
    both-carried approval validates with zero errors."""
    document = _valid()
    document["approval"] = {
        "approval_kind": "DEVELOPER_RULING_RECORD",
        "approved_on": "2026-09-17",
        "ruling_record": {"path": _VALID_RULING_RECORD_PATH, "commit": _VALID_RULING_RECORD_COMMIT},
        "fixture_marker": "FIXTURE_APPROVAL_NOT_A_DEVELOPER_RULING",
    }

    schemas = copy.deepcopy(c.load_contract_schemas())
    del schemas[c.SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME]["$defs"]["approval"]["allOf"]
    assert c.supported_control_profile_errors(document, schemas=schemas) == []


# ---------------------------------------------------------------------------------------------
# `approved_on` must be a real, correctly formatted calendar date
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "approved_on",
    [_DELETE_KEY, "17/09/2026", "2026-9-17"],
    ids=["missing", "dmy_form", "unpadded_month_and_day"],
)
def test_an_undated_or_malformed_date_approval_is_rejected(approved_on: object) -> None:
    document = _valid()
    if approved_on is _DELETE_KEY:
        del document["approval"]["approved_on"]
    else:
        document["approval"]["approved_on"] = approved_on
    errors = c.supported_control_profile_errors(document)
    assert errors, approved_on


# ---------------------------------------------------------------------------------------------
# Every required field, at the root and per-control, is actually required
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("scope", "field"),
    [
        ("root", "ems_pin"),
        ("root", "profile_version"),
        ("root", "controls"),
        ("root", "evidence_source_classes"),
        ("control", "control_version"),
        ("control", "collector_id"),
        ("control", "evaluator_id"),
        ("control", "when_authority_absent"),
    ],
)
def test_a_profile_missing_a_required_field_is_rejected(scope: str, field: str) -> None:
    document = _valid()
    if scope == "root":
        del document[field]
    else:
        del document["controls"][0][field]
    errors = c.supported_control_profile_errors(document)
    assert errors, (scope, field)


# ---------------------------------------------------------------------------------------------
# Q3: `when_authority_absent` is restricted to UNSUPPORTED or HUMAN_REVIEW_REQUIRED
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "value", ["PASS", "FAIL", "NOT_APPLICABLE", "AUTHORITY_GAP", "HUMAN_REVIEW"]
)
def test_a_when_authority_absent_outside_unsupported_or_human_review_is_rejected(
    value: str,
) -> None:
    document = _valid()
    document["controls"][0]["when_authority_absent"] = value
    errors = c.supported_control_profile_errors(document)
    assert errors, value


# ---------------------------------------------------------------------------------------------
# `ems_pin.ems_commit` reuses the exact-40-hex-SHA constraint
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("value", ["62a8955", "main", "HEAD"])
def test_a_short_or_moved_ems_pin_is_rejected(value: str) -> None:
    document = _valid()
    document["ems_pin"]["ems_commit"] = value
    errors = c.supported_control_profile_errors(document)
    assert errors, value


# ---------------------------------------------------------------------------------------------
# The closed, per-profile evidence-source class vocabulary, and control-id hygiene
# (`profile_semantic_problems`, post-schema)
# ---------------------------------------------------------------------------------------------


def test_a_control_naming_an_undeclared_evidence_source_class_is_refused() -> None:
    document = _valid()
    document["controls"][0]["evidence_source_classes"] = ["UNDECLARED_CLASS_TOKEN"]
    assert c.supported_control_profile_errors(document) == []  # still schema-valid

    problems = c.profile_semantic_problems(document)
    assert problems
    assert any(
        problem.startswith("PROFILE_EVIDENCE_SOURCE_CLASS_UNDECLARED: ") for problem in problems
    ), problems


def test_duplicate_or_unsorted_control_ids_are_refused() -> None:
    duplicate_document = _valid()
    duplicate_document["controls"][1]["control_id"] = duplicate_document["controls"][0][
        "control_id"
    ]
    assert c.supported_control_profile_errors(duplicate_document) == []
    duplicate_problems = c.profile_semantic_problems(duplicate_document)
    assert any(
        problem.startswith("PROFILE_CONTROL_ID_DUPLICATED: ") for problem in duplicate_problems
    ), duplicate_problems

    unsorted_document = _valid()
    unsorted_document["controls"][0], unsorted_document["controls"][1] = (
        unsorted_document["controls"][1],
        unsorted_document["controls"][0],
    )
    assert c.supported_control_profile_errors(unsorted_document) == []
    unsorted_problems = c.profile_semantic_problems(unsorted_document)
    assert any(
        problem.startswith("PROFILE_CONTROLS_NOT_SORTED: ") for problem in unsorted_problems
    ), unsorted_problems


def test_the_profile_semantic_problem_codes_are_the_declared_tuple() -> None:
    assert c.PROFILE_SEMANTIC_PROBLEM_CODES == (
        "PROFILE_CONTROL_ID_DUPLICATED",
        "PROFILE_CONTROLS_NOT_SORTED",
        "PROFILE_EVIDENCE_SOURCE_CLASS_UNDECLARED",
    )


# ---------------------------------------------------------------------------------------------
# Every object level rejects an undeclared key, and every object schema node says so
# ---------------------------------------------------------------------------------------------


def _dict_node_paths(document: object) -> list[tuple[object, ...]]:
    """Every dict node reachable from `document`, as a key/index-path tuple from the root (`()`
    for the root itself). Descends through both dict values and list items, because `controls` is
    an array of objects this schema constrains with `additionalProperties`."""
    paths: list[tuple[object, ...]] = []

    def _walk(node: object, path: tuple[object, ...]) -> None:
        if isinstance(node, dict):
            paths.append(path)
            for key, value in node.items():
                _walk(value, path + (key,))
        elif isinstance(node, list):
            for index, item in enumerate(node):
                _walk(item, path + (index,))

    _walk(document, ())
    return paths


def _inject_at(document: dict, path: tuple[object, ...], key: str, value: object) -> dict:
    """A deep copy of `document` with `[key] = value` injected at `path` (a dict-key/list-index
    tuple)."""
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path:
        target = target[segment]
    target[key] = value
    return mutated


def test_every_object_level_rejects_an_undeclared_key() -> None:
    base = _valid()
    paths = _dict_node_paths(base)
    # root, ems_pin, approval, and six controls.
    assert len(paths) == 9, paths

    for path in paths:
        mutated = _inject_at(base, path, "unexpected_extra_key", "intruder")
        errors = c.supported_control_profile_errors(mutated)
        assert errors, f"undeclared key accepted at {path or ('<root>',)}"


def _schema_object_nodes(schema: object) -> list[dict]:
    """Every dict node anywhere inside `schema` that carries `"type": "object"`.

    Deliberately narrower than a bare `"properties" in node` check: this schema's `$defs.approval`
    carries two `if` conditionals that each have their own `properties` key (matching only
    `approval_kind`'s value) without being a full object schema of their own -- neither `if` block
    declares, or should declare, `additionalProperties`, because doing so would wrongly restrict
    the conditional match to documents carrying only `approval_kind`. Matching on `"properties" in
    node` alone would flag both `if` blocks here and fail this test for the wrong reason.
    """
    nodes: list[dict] = []

    def _walk(node: object) -> None:
        if isinstance(node, dict):
            if node.get("type") == "object":
                nodes.append(node)
            for value in node.values():
                _walk(value)
        elif isinstance(node, list):
            for item in node:
                _walk(item)

    _walk(schema)
    return nodes


def test_every_object_schema_declares_additional_properties_false() -> None:
    schemas = [
        c.load_schema(c.SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME),
        c.load_schema(c.CONTRACT_DEFS_SCHEMA_NAME),
    ]
    nodes: list[dict] = []
    for schema in schemas:
        nodes.extend(_schema_object_nodes(schema))
    assert len(nodes) >= 5, nodes
    for node in nodes:
        assert node.get("additionalProperties") is False, node


# ---------------------------------------------------------------------------------------------
# D21-01/D21-06: the outcome enum is defined exactly once, and the fallback restricts it by `$ref`
# ---------------------------------------------------------------------------------------------


def _contains_enum_array(node: object, target: list) -> bool:
    """True if `target` appears anywhere inside `node` as the value of an `"enum"` key --
    narrowed from a bare "this list equals `target` wherever it occurs" match (21-03 Task 2, Rule
    1 fix): `demo1a_assessment_package.schema.json`'s `per_state_counts` `$defs` object legitimately
    lists the same six outcome tokens, in the same order, as its own `required` property-name
    array (RESULT-05: `per_state_counts` must carry exactly those six keys) -- a JSON object
    listing the same strings as property names is not a second, parallel *enum* restating D21-01's
    closed vocabulary, and must not be flagged as one. Matching only `"enum"` keys keeps the check
    scoped to what D21-01/D21-06 actually forbid: a second `"enum": [...]` definition of the same
    six tokens, anywhere outside the shared `$defs` schema's own `control_outcome`."""
    if isinstance(node, dict):
        if node.get("enum") == target:
            return True
        return any(_contains_enum_array(value, target) for value in node.values())
    if isinstance(node, list):
        return any(_contains_enum_array(item, target) for item in node)
    return False


def test_the_outcome_enum_is_defined_once_and_the_fallback_restricts_it_by_ref() -> None:
    defs_schema = c.load_schema(c.CONTRACT_DEFS_SCHEMA_NAME)
    control_outcome = defs_schema["$defs"]["control_outcome"]
    six_tokens = [
        "PASS",
        "FAIL",
        "UNSUPPORTED",
        "HUMAN_REVIEW_REQUIRED",
        "AUTHORITY_GAP",
        "NOT_APPLICABLE",
    ]
    assert control_outcome["enum"] == six_tokens

    fallback = defs_schema["$defs"]["unresolved_fallback_outcome"]
    assert fallback["allOf"][0] == {"$ref": "#/$defs/control_outcome"}

    for schema_name in c.CONTRACT_SCHEMA_NAMES:
        if schema_name == c.CONTRACT_DEFS_SCHEMA_NAME:
            continue
        schema = c.load_schema(schema_name)
        assert not _contains_enum_array(schema, six_tokens), schema_name


# ---------------------------------------------------------------------------------------------
# CR-01 (21-10 Task 2): the profile-side trailing-newline controls. Task 1 committed the shared
# guard, so this RED is the load-bearing leg, not a run against an unprotected committed schema
# (`21-04-PLAN.md`'s own `<objective>` established this same shape for RESULT-01 and RESULT-05):
# the same named control, run against a deep copy of `load_contract_schemas()` with that one
# guard deleted, observed accepting the invalid document.
# ---------------------------------------------------------------------------------------------


def _with_newline_at(document: dict, path: tuple[object, ...]) -> dict:
    """A deep copy of `document` with a newline appended to the string at `path` (a
    dict-key/list-index tuple)."""
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path[:-1]:
        target = target[segment]
    target[path[-1]] = target[path[-1]] + "\n"
    return mutated


def _json_path_prefix(path: tuple[object, ...]) -> str:
    """The `error.json_path` prefix `demo1a_contracts` produces for `path` -- `$` followed by
    `.key` for each string segment and `[index]` for each integer segment, matching
    `jsonschema`'s own `json_path` convention (e.g. `$.controls[0].collector_id`)."""
    prefix = "$"
    for segment in path:
        prefix += f"[{segment}]" if isinstance(segment, int) else f".{segment}"
    return prefix


# `"profile_id"` is a sentinel naming the inline `properties.profile_id` node this schema itself
# carries (one of the two nodes `21-REVIEW.md` and the dispatch brief between them missed); every
# other name is a `$defs` entry in the shared defs schema.
_GUARD_LOCATIONS: Final[dict[str, tuple[str, tuple[str, ...]]]] = {
    "profile_id": (c.SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME, ("properties", "profile_id")),
    "semantic_version": (c.CONTRACT_DEFS_SCHEMA_NAME, ("$defs", "semantic_version")),
    "evidence_source_class": (c.CONTRACT_DEFS_SCHEMA_NAME, ("$defs", "evidence_source_class")),
    "binding_id": (c.CONTRACT_DEFS_SCHEMA_NAME, ("$defs", "binding_id")),
    "condition_code": (c.CONTRACT_DEFS_SCHEMA_NAME, ("$defs", "condition_code")),
}


def _weakened_guard(definition_name: str) -> dict[str, dict]:
    """A deep copy of `load_contract_schemas()` with the shared `no_control_characters` guard's
    `allOf` entry removed from the definition `_GUARD_LOCATIONS` names."""
    schema_name, path = _GUARD_LOCATIONS[definition_name]
    schemas = copy.deepcopy(c.load_contract_schemas())
    node = schemas[schema_name]
    for segment in path:
        node = node[segment]
    node.pop("allOf", None)
    return schemas


# controls[3] (EMS-CTRL-904) is the only profiled control whose human_review_triggers array is
# non-empty, so it is the one that can carry a condition_code mutation on the profile side
# (measured 2026-09-17, pre-registered in 21-10-PLAN.md's own <objective>).
_PROFILE_TRAILING_NEWLINE_CASES: Final[tuple[tuple[tuple[object, ...], str], ...]] = (
    (("profile_id",), "profile_id"),
    (("profile_version",), "semantic_version"),
    (("evidence_source_classes", 0), "evidence_source_class"),
    (("controls", 0, "collector_id"), "binding_id"),
    (("controls", 0, "control_version"), "semantic_version"),
    (("controls", 3, "human_review_triggers", 0), "condition_code"),
)

_PROFILE_TRAILING_NEWLINE_IDS: Final[tuple[str, ...]] = tuple(
    ".".join(str(segment) for segment in path)
    for path, _definition in _PROFILE_TRAILING_NEWLINE_CASES
)


@pytest.mark.parametrize(
    ("path", "definition_name"), _PROFILE_TRAILING_NEWLINE_CASES, ids=_PROFILE_TRAILING_NEWLINE_IDS
)
def test_a_trailing_newline_in_a_pattern_only_profile_field_is_rejected(
    path: tuple[object, ...], definition_name: str
) -> None:
    document = _with_newline_at(_valid(), path)
    errors = c.supported_control_profile_errors(document)
    assert errors, (path, definition_name)
    prefix = _json_path_prefix(path)
    assert any(error.startswith(f"{prefix}: ") for error in errors), errors


@pytest.mark.parametrize(
    ("path", "definition_name"), _PROFILE_TRAILING_NEWLINE_CASES, ids=_PROFILE_TRAILING_NEWLINE_IDS
)
def test_the_profile_trailing_newline_guard_is_load_bearing(
    path: tuple[object, ...], definition_name: str
) -> None:
    """With the guard removed from the definition this field reaches, the same trailing-newline
    document validates with zero errors -- the RED for this task (21-04-PLAN.md's own precedent:
    the shared guard was committed by Task 1, so weakening an in-memory copy is how the rejection
    is proven load-bearing rather than merely declared)."""
    document = _with_newline_at(_valid(), path)
    weakened = _weakened_guard(definition_name)
    assert c.supported_control_profile_errors(document, schemas=weakened) == []


def test_the_unmutated_profile_fixture_still_validates_with_zero_errors() -> None:
    """So the pair above cannot pass because the fixture itself broke."""
    assert c.supported_control_profile_errors(_valid()) == []
