"""EFACT-01 schema half (plan 60-02): the closed three-state schema and the record identity.

It shows the Phase 60 schema accepts the three states for each of the eight facts and rejects every
omission, every value outside the three states and every extra key, and it pins the record
identity once, cross-checked against tests/demo3_w1_builder.py by `ast` (read as text, never
imported). Plans 60-03 and 60-04 add the ruling parser and the record coupling. It rules on
nothing and sets no value.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_ems_v2_target_classification.py
"""

from __future__ import annotations

import ast
import copy
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any, Final

import test_ems_v2_target_questions as questions
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_git_reader as reader
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SCHEMA_REL: Final[str] = "schemas/ems_v2_target_classification.schema.json"
SCHEMA_PATH: Final[Path] = REPO_ROOT / SCHEMA_REL
RECORD_PATH: Final[Path] = REPO_ROOT / (
    "docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json"
)
RULING_PATH: Final[str] = (
    ".planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/"
    "60-EFACT02-RULING.md"
)
REPOSITORY: Final[str] = "https://github.com/oscarmackjr-twg/RiskMVP"
COMMIT: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
BUILDER_PATH: Final[Path] = REPO_ROOT / "tests/demo3_w1_builder.py"

FACTS: Final[tuple[str, ...]] = questions.FACTS
BAD_VALUES: Final[tuple[Any, ...]] = (
    "known_true",
    "True",
    "",
    None,
    1,
    True,
    "Other",
    "UNKNOWN ",
    "KNOWN_TRUE (Recommended)",
    {"state": "KNOWN_TRUE"},
)


def load_schema() -> dict[str, Any]:
    return json.loads(SCHEMA_PATH.read_bytes())


def valid_record(state: str = "UNKNOWN") -> dict[str, Any]:
    return {
        "schema_version": "1.0.0",
        "target": {"repository": REPOSITORY, "commit": COMMIT},
        "ruling_record": RULING_PATH,
        "facts": {name: state for name in FACTS},
    }


def errors(schema: dict[str, Any], record: dict[str, Any]) -> list[Any]:
    return list(Draft202012Validator(schema).iter_errors(record))


def identity_problems(source: str) -> list[str]:
    """I1 problems: the demo3 builder's two identity literals against REPOSITORY and COMMIT."""
    expected = {"TARGET_REPOSITORY": REPOSITORY, "TARGET_COMMIT": COMMIT}
    found: dict[str, list[Any]] = {name: [] for name in expected}
    for node in ast.parse(source).body:
        if isinstance(node, ast.AnnAssign):
            targets = [node.target]
            value = node.value
        elif isinstance(node, ast.Assign):
            targets = list(node.targets)
            value = node.value
        else:
            continue
        if len(targets) != 1 or not isinstance(targets[0], ast.Name):
            continue
        name = targets[0].id
        if name in found and value is not None:
            found[name].append(ast.literal_eval(value))
    problems: list[str] = []
    for name, want in expected.items():
        values = found[name]
        if not values:
            problems.append(f"I1: {name} is not assigned in the builder")
        elif len(values) > 1:
            problems.append(f"I1: {name} is assigned {len(values)} times in the builder")
        elif values[0] != want:
            problems.append(f"I1: {name} is {values[0]!r}, not {want!r}")
    return problems


def test_the_schema_is_a_valid_draft_2020_12_schema() -> None:
    Draft202012Validator.check_schema(load_schema())


def test_the_schema_accepts_a_record_with_every_state() -> None:
    schema = load_schema()
    for state in questions.STATES:
        assert errors(schema, valid_record(state)) == []
    mixed = valid_record()
    mixed["facts"]["production"] = "KNOWN_FALSE"
    mixed["facts"]["ai_enabled"] = "KNOWN_TRUE"
    assert errors(schema, mixed) == []


def test_the_schema_rejects_a_record_omitting_any_one_fact() -> None:
    schema = load_schema()
    for name in FACTS:
        record = valid_record()
        del record["facts"][name]
        assert errors(schema, record), name


def test_the_schema_rejects_a_value_outside_the_three_states() -> None:
    schema = load_schema()
    for name in FACTS:
        for bad in BAD_VALUES:
            record = valid_record()
            record["facts"][name] = bad
            assert errors(schema, record), (name, bad)


def test_the_schema_rejects_an_extra_key_at_the_root_on_target_and_on_facts() -> None:
    schema = load_schema()
    root = valid_record()
    root["extra"] = "x"
    on_target = valid_record()
    on_target["target"]["extra"] = "x"
    on_facts = valid_record()
    on_facts["facts"]["extra"] = "UNKNOWN"
    for record in (root, on_target, on_facts):
        assert errors(schema, record)


def test_the_schema_rejects_a_bad_identity_shape() -> None:
    schema = load_schema()
    bad_commits = (COMMIT[:39], COMMIT.upper(), COMMIT + "0")
    for commit in bad_commits:
        record = valid_record()
        record["target"]["commit"] = commit
        assert errors(schema, record), commit
    record = valid_record()
    record["target"]["repository"] = "https://example.com/oscarmackjr-twg/RiskMVP"
    assert errors(schema, record)
    record = valid_record()
    record["ruling_record"] = ".planning/phases/59-x/59-RULING.md"
    assert errors(schema, record)
    record = valid_record()
    record["schema_version"] = "2.0.0"
    assert errors(schema, record)
    for key in schema["required"]:
        record = valid_record()
        del record[key]
        assert errors(schema, record), key
    for key in schema["properties"]["target"]["required"]:
        record = valid_record()
        del record["target"][key]
        assert errors(schema, record), key


def _drop_one_required(schema: dict[str, Any]) -> None:
    schema["properties"]["facts"]["required"].remove("owner")


def _add_other(schema: dict[str, Any]) -> None:
    schema["$defs"]["state"]["enum"].append("Other")


def _open_facts(schema: dict[str, Any]) -> None:
    schema["properties"]["facts"]["additionalProperties"] = True


def _open_root(schema: dict[str, Any]) -> None:
    schema["additionalProperties"] = True


def _drop_version_const(schema: dict[str, Any]) -> None:
    del schema["properties"]["schema_version"]["const"]


def _record_omitting_owner() -> dict[str, Any]:
    record = valid_record()
    del record["facts"]["owner"]
    return record


def _record_with_other() -> dict[str, Any]:
    record = valid_record()
    record["facts"]["owner"] = "Other"
    return record


def _record_with_extra_fact() -> dict[str, Any]:
    record = valid_record()
    record["facts"]["extra"] = "UNKNOWN"
    return record


def _record_with_extra_root_key() -> dict[str, Any]:
    record = valid_record()
    record["extra"] = "x"
    return record


def _record_with_other_version() -> dict[str, Any]:
    record = valid_record()
    record["schema_version"] = "2.0.0"
    return record


SCHEMA_MUTANTS: Final[
    tuple[tuple[str, Callable[[dict[str, Any]], None], Callable[[], dict[str, Any]]], ...]
] = (
    ("facts.required loses one name", _drop_one_required, _record_omitting_owner),
    ("the state enum gains Other", _add_other, _record_with_other),
    ("facts additionalProperties true", _open_facts, _record_with_extra_fact),
    ("root additionalProperties true", _open_root, _record_with_extra_root_key),
    ("schema_version const removed", _drop_version_const, _record_with_other_version),
)


def test_the_schema_constraints_are_load_bearing() -> None:
    for label, mutate, make_record in SCHEMA_MUTANTS:
        record = make_record()
        assert errors(load_schema(), record), label
        mutant = copy.deepcopy(load_schema())
        mutate(mutant)
        assert errors(mutant, record) == [], label


def _walk_keys(node: Any) -> set[str]:
    keys: set[str] = set()
    if isinstance(node, dict):
        for key, value in node.items():
            keys.add(key)
            keys |= _walk_keys(value)
    elif isinstance(node, list):
        for item in node:
            keys |= _walk_keys(item)
    return keys


def test_the_schema_avoids_the_discovery_and_acceptance_tokens() -> None:
    schema = load_schema()
    ident = schema["$id"]
    assert "result" not in ident
    assert "evidence" not in ident
    keys = _walk_keys(schema)
    assert "record_kind" not in keys
    assert "acceptance_state" not in keys
    assert not ({"result_states", "evaluation_states"} <= set(schema))


def test_the_schema_facts_are_the_vocabulary_fields() -> None:
    schema = load_schema()
    facts = schema["properties"]["facts"]
    assert tuple(facts["required"]) == questions.FACTS
    assert tuple(facts["properties"]) == questions.FACTS
    assert tuple(schema["$defs"]["state"]["enum"]) == questions.STATES


def test_the_identity_literals_equal_the_demo3_builder() -> None:
    assert identity_problems(BUILDER_PATH.read_bytes().decode("utf-8")) == []


def test_the_identity_cross_check_is_load_bearing() -> None:
    source = BUILDER_PATH.read_bytes().decode("utf-8")
    assert identity_problems(source) == []
    digit = "1" if COMMIT[-1] != "1" else "2"
    changed = source.replace(COMMIT, COMMIT[:-1] + digit)
    assert changed != source
    assert any(p.startswith("I1:") for p in identity_problems(changed))
    lines = source.split("\n")
    kept = [ln for ln in lines if not ln.startswith("TARGET_REPOSITORY")]
    assert len(kept) == len(lines) - 1
    assert any(p.startswith("I1:") for p in identity_problems("\n".join(kept)))


def test_the_question_target_names_the_record_identity() -> None:
    assert questions.QUESTION_TARGET == f"{REPOSITORY} at {COMMIT}"


def test_the_schema_on_disk_is_the_committed_blob() -> None:
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    blob = blob_at_commit(head, SCHEMA_REL, repository_root=REPO_ROOT)
    assert blob is not None
    disk = SCHEMA_PATH.read_bytes()
    assert reader.read_blob_bytes(blob, repository_root=REPO_ROOT) == disk


def test_the_module_never_bypasses_a_check() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    tokens = ("pytest." + "sk" + "ip", "sk" + "ipif", "importorsk" + "ip", "x" + "fail")
    for token in tokens:
        assert token not in source, token
