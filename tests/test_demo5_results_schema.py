"""Phase 76 plan 05: the canonical results schema is closed and carries no score-shaped property.

What this proves.
* D5SCH-01 (D76-05, D76-08): `docs/demo5/RESULTS.schema.json` is a Draft 2020-12 schema whose
  every object node declares `additionalProperties: false`. The structural walk is load-bearing,
  and an `extra` key injected at every object path of the hand-built valid instances is refused,
  with every object node of the schema seen firing at least once. 76-06 applies the same
  `extra_key_problems` helper to the read model's real outputs.
* D5SCH-02 (schema clause): no property name holds a score, grade, percent, ratio, rating, rank,
  aggregate, overall, coverage, compliance or rate segment; planted properties are reported.
* The two conditional rules (run label, control row) are discriminated `oneOf`s of closed object
  variants, with no `if`, `then` or `else` keyword; each rule rejects its planted instances.
* `percent_problems(text)` finds a percentage beside an outcome or category word. 76-06 applies it
  to the read model's output; Phase 77 applies it to the rendered Markdown.

Scope (R76-P4, "Carry to Phase 77 SC (Recommended)"): D5SCH-02 closes only partially here. The
schema clause closes in this file, the read-model clause in 76-06, and the rendered-Markdown
percentage clause is carried to Phase 77's success criteria.

Every plant is a deep copy changed in memory; no tracked file is written.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo5_results_schema.py
"""

from __future__ import annotations

import copy
import json
import re
from collections.abc import Iterator
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator
from test_demo1a_assessment_package_schema import _schema_object_nodes
from test_demo1a_result_rules import _BANNED_PROPERTY_SEGMENTS, _property_names

from hayes_verify import demo3_control_evaluators as evaluators
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_semantics
from hayes_verify import run_service_terminal as terminal

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SCHEMA_PATH: Final[Path] = REPO_ROOT / "docs" / "demo5" / "RESULTS.schema.json"
DRAFT_2020_12: Final[str] = "https://json-schema.org/draft/2020-12/schema"
RECORD_KIND: Final[str] = "DEMO5_RESULTS"

_BANNED_WORD: Final[str] = "compl" + "iant"
BANNED_SEGMENTS: Final[frozenset[str]] = _BANNED_PROPERTY_SEGMENTS | {
    "coverage",
    "compliance",
    "rate",
    _BANNED_WORD,
}
_SUBSTRING_BANS: Final[tuple[str, ...]] = ("percent", "score")
_PERCENT_WINDOW: Final[int] = 40
_NUMBER_PERCENT: Final[re.Pattern[str]] = re.compile(r"\d+\s*%")
_CONDITIONAL_KEYWORDS: Final[frozenset[str]] = frozenset({"if", "then", "else"})
_ONE_OF_POINTERS: Final[frozenset[str]] = frozenset({"/$defs/run_label", "/$defs/control_row"})

_SHA_A: Final[str] = "5130103da65b0ed6f152b4c07560b9764cbabf5a132ebb60669b5fd1000cb1f1"
_SET_A: Final[str] = "97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180"
_SHA_B: Final[str] = "fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f"
_RUN_A: Final[str] = "SVC-" + "1" * 64
_RUN_B: Final[str] = "SVC-" + "2" * 64
_REPO: Final[str] = "https://github.com/example-owner/example-target"
_COMMIT: Final[str] = "a" * 40
_AUTHORIZATION: Final[str] = "RSA-TEST-SYNTHETIC-0001"
_EVENTS: Final[tuple[str, ...]] = (
    "RECEIVED",
    "VALIDATED",
    "AUTHORIZED",
    "CONSUMED",
    "ACQUIRING",
    "EVALUATING",
    "SEALED",
)


def load_schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def table_categories() -> list[str]:
    return list(demo5_semantics.load_table()["categories"])


def _dict_nodes(node: object, pointer: str = "") -> Iterator[tuple[str, dict]]:
    """Every dict inside `node`, with its JSON pointer, root included."""
    if isinstance(node, dict):
        yield pointer, node
        for key, value in node.items():
            escaped = str(key).replace("~", "~0").replace("/", "~1")
            yield from _dict_nodes(value, f"{pointer}/{escaped}")
    elif isinstance(node, list):
        for index, item in enumerate(node):
            yield from _dict_nodes(item, f"{pointer}/{index}")


def _pointer_of(schema: dict, target: dict) -> str:
    for pointer, node in _dict_nodes(schema):
        if node is target:
            return pointer or "/"
    return "<not found>"


# ---------------------------------------------------------------------------------------------
# D5SCH-01: closed at every object level
# ---------------------------------------------------------------------------------------------


def object_node_problems(schema: dict) -> list[str]:
    """Each object node that is open, and each `properties` holder that is not an object node."""
    problems: list[str] = []
    nodes = _schema_object_nodes(schema)
    if len(nodes) < 8:
        problems.append(f"only {len(nodes)} object nodes")
    for node in nodes:
        if node.get("additionalProperties") is not False:
            problems.append(f"open object node: {_pointer_of(schema, node)}")
    for pointer, node in _dict_nodes(schema):
        if isinstance(node.get("properties"), dict) and node.get("type") != "object":
            problems.append(f"properties without type object: {pointer or '/'}")
    return problems


# ---------------------------------------------------------------------------------------------
# D5SCH-02 (schema clause): no score-shaped property; the percent sweep for text output
# ---------------------------------------------------------------------------------------------


def score_property_problems(schema: dict) -> list[str]:
    problems: list[str] = []
    for name in _property_names(schema):
        lowered = name.lower()
        overlap = set(lowered.split("_")) & BANNED_SEGMENTS
        substrings = [ban for ban in _SUBSTRING_BANS if ban in lowered]
        if overlap or substrings:
            problems.append(f"score-shaped property {name}: {sorted(overlap) + substrings}")
    return problems


def _percent_words() -> tuple[str, ...]:
    return tuple(evaluators.OUTCOME_TOKENS) + tuple(table_categories())


def percent_problems(text: str) -> list[str]:
    """A `%` within 40 characters after an outcome token or a category name, or any number-%."""
    problems: list[str] = []
    lowered = text.lower()
    for word in _percent_words():
        for match in re.finditer(re.escape(word.lower()), lowered):
            window = text[match.end() : match.end() + _PERCENT_WINDOW]
            if "%" in window:
                problems.append(f"percent after {word!r} at {match.start()}")
    for match in _NUMBER_PERCENT.finditer(text):
        problems.append(f"number percent {match.group(0)!r} at {match.start()}")
    return problems


# ---------------------------------------------------------------------------------------------
# Hand-built valid instances (measured values from 76-04 where one exists)
# ---------------------------------------------------------------------------------------------


def _category(row_id: str) -> dict:
    table = demo5_semantics.load_table()
    row = next(row for row in table["rows"] if row["row_id"] == row_id)
    return {"row_id": row["row_id"], "category": row["category"], "display": row["display"]}


def _origin_display(origin: str) -> str:
    table = demo5_semantics.load_table()
    return demo5_semantics.lookup(table, "evidence_origin", origin, None)["display"]


def _row(control_id: str, **fields: object) -> dict:
    row: dict = {
        "control_id": control_id,
        "outcome": None,
        "outcome_display": None,
        "condition_codes": None,
        "unresolved_condition": None,
        "mismatch_detail": None,
        "input_problem": None,
        "applicability_source": None,
        "authority_gap_reason": None,
        "accounting_state": "EVALUATED",
        "accounting_reason_code": None,
        "cited_records": [],
        "category": None,
        "evidence_origin": None,
        "origin_display": None,
    }
    row.update(fields)
    return row


def _cited(number: int) -> dict:
    return {"evidence_record_id": f"EV-{number:04d}", "content_sha256": f"{number:064x}"}


def _run(run_id: str, manifest_sha256: str, retained: str | None, label: dict) -> dict:
    return {
        "run_id": run_id,
        "target_repository": _REPO,
        "commit_sha": _COMMIT,
        "manifest_sha256": manifest_sha256,
        "retained_set_sha256": retained,
        "terminal_state": "SEALED",
        "stopped_at": None,
        "reason_code": None,
        "cause_code": None,
        "event_states": list(_EVENTS),
        "fixture_statement": terminal.KNOWN_LIMITATIONS[0],
        "known_limitations": list(terminal.KNOWN_LIMITATIONS),
        "synthetic_controls_label": terminal.SYNTHETIC_CONTROLS_LABEL,
        "run_label": label,
        "run_state": _category("R014"),
        "placeholder_controls": ["EMS-CTRL-030", "EMS-CTRL-052", "EMS-CTRL-062", "EMS-CTRL-075"],
    }


def _instance_a() -> dict:
    label = {
        "case": labels.RUN_CASE_AUTHORIZED,
        "text": labels.RUN_LABEL_AUTHORIZED.format(
            authorization=_AUTHORIZATION, repository=_REPO, sha=_COMMIT
        ),
        "authorization_id": _AUTHORIZATION,
        "target_repository": _REPO,
        "commit_sha": _COMMIT,
    }
    fail_row = _row(
        "EMS-CTRL-042",
        outcome="FAIL",
        outcome_display=demo5_semantics.outcome_display("FAIL"),
        condition_codes=["ARTIFACT_NOT_OBSERVED"],
        mismatch_detail={
            "expected": '["checkov"]',
            "observed": "sha256:" + "e45d04b5" + "0" * 56,
            "read": "workflow file text at the pinned SHA",
        },
        cited_records=[_cited(20)],
        category=_category("R061"),
        evidence_origin=labels.ORIGIN_TARGET,
        origin_display=_origin_display(labels.ORIGIN_TARGET),
    )
    review_row = _row(
        "EMS-CTRL-011",
        outcome="HUMAN_REVIEW_REQUIRED",
        outcome_display=demo5_semantics.outcome_display("HUMAN_REVIEW_REQUIRED"),
        condition_codes=["PRESENCE_OBSERVED_HUMAN_REVIEW"],
        unresolved_condition={
            "condition_code": "PRESENCE_OBSERVED_HUMAN_REVIEW",
            "control_id": "EMS-CTRL-011",
            "detail": "presence was observed and a human must judge it",
        },
        cited_records=[_cited(2), _cited(3)],
        category=_category("R001"),
        evidence_origin=labels.ORIGIN_SYNTHETIC,
        origin_display=_origin_display(labels.ORIGIN_SYNTHETIC),
    )
    skipped_row = _row(
        "EMS-CTRL-009",
        accounting_state="NOT_EVALUATED",
        accounting_reason_code="SVC_BOUND_FILES_NOT_PINNED",
        category=_category("R036"),
    )
    return {
        "record_kind": RECORD_KIND,
        "schema_version": 1,
        "run": _run(_RUN_A, _SHA_A, _SET_A, label),
        "controls": [fail_row, review_row, skipped_row],
    }


def _instance_b() -> dict:
    label = {
        "case": labels.RUN_CASE_FIXTURE,
        "text": labels.RUN_LABEL_FIXTURE,
        "authorization_id": None,
        "target_repository": None,
        "commit_sha": None,
    }
    pass_row = _row(
        "EMS-CTRL-009",
        outcome="PASS",
        outcome_display=demo5_semantics.outcome_display("PASS"),
        condition_codes=["CRITERION_MATCHED"],
        cited_records=[_cited(1)],
        category=_category("R059"),
        evidence_origin=labels.ORIGIN_SYNTHETIC,
        origin_display=_origin_display(labels.ORIGIN_SYNTHETIC),
    )
    return {
        "record_kind": RECORD_KIND,
        "schema_version": 1,
        "run": _run(_RUN_B, _SHA_B, None, label),
        "controls": [pass_row],
    }


def valid_instances() -> list[dict]:
    """Two hand-built valid instances, built afresh on each call."""
    return [copy.deepcopy(_instance_a()), copy.deepcopy(_instance_b())]


# ---------------------------------------------------------------------------------------------
# Instance-level extra-key plant at every object path (checker warning 3)
# ---------------------------------------------------------------------------------------------


def object_paths(instance: object) -> list[tuple]:
    """Every path, root included, whose value is a dict, found by walking dicts and lists."""
    paths: list[tuple] = []

    def _walk(node: object, path: tuple) -> None:
        if isinstance(node, dict):
            paths.append(path)
            for key, value in node.items():
                _walk(value, (*path, key))
        elif isinstance(node, list):
            for index, item in enumerate(node):
                _walk(item, (*path, index))

    _walk(instance, ())
    return paths


def _at(instance: object, path: tuple) -> object:
    node = instance
    for step in path:
        node = node[step]  # type: ignore[index]
    return node


def _additional_properties_schemas(errors: list) -> list[dict]:
    found: list[dict] = []
    for error in errors:
        if error.validator == "additionalProperties":
            found.append(error.schema)
        found.extend(_additional_properties_schemas(list(error.context or [])))
    return found


def extra_key_problems(schema: dict, instances: list[dict]) -> list[str]:
    problems: list[str] = []
    validator = Draft202012Validator(schema)
    fired: list[dict] = []
    path_count = 0
    for number, instance in enumerate(instances):
        base_errors = list(validator.iter_errors(instance))
        if base_errors:
            problems.append(f"instance {number} does not validate: {base_errors[0].message}")
            continue
        for path in object_paths(instance):
            path_count += 1
            planted = copy.deepcopy(instance)
            target = _at(planted, path)
            assert isinstance(target, dict)
            target["extra"] = "x"
            assert planted != instance, path
            errors = list(validator.iter_errors(planted))
            if not errors:
                problems.append(f"instance {number} accepted an extra key at {list(path)}")
            fired.extend(_additional_properties_schemas(errors))
    if path_count == 0:
        problems.append("no object paths")
    for node in _schema_object_nodes(schema):
        if not any(node == seen for seen in fired):
            problems.append(f"object node never fired: {_pointer_of(schema, node)}")
    return problems


# ---------------------------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------------------------


def test_the_schema_is_draft_2020_12_and_its_id_avoids_discovery_substrings() -> None:
    schema = load_schema()
    Draft202012Validator.check_schema(schema)
    assert schema["$schema"] == DRAFT_2020_12
    # R81-P1: the check is case-sensitive, as DEMO-0 discovery is.
    schema_id = schema["$id"]
    assert "result" not in schema_id, schema_id
    assert "evidence" not in schema_id, schema_id
    assert schema["properties"]["record_kind"] == {"const": RECORD_KIND, "type": "string"}
    assert _BANNED_WORD not in SCHEMA_PATH.read_text(encoding="utf-8").lower()


def test_every_object_schema_declares_additional_properties_false() -> None:
    schema = load_schema()
    nodes = _schema_object_nodes(schema)
    assert len(nodes) >= 8, len(nodes)
    for node in nodes:
        assert node.get("additionalProperties") is False, _pointer_of(schema, node)
    assert object_node_problems(schema) == []


def test_the_additional_properties_walk_is_load_bearing() -> None:
    schema = load_schema()
    assert object_node_problems(schema) == []

    opened = copy.deepcopy(schema)
    del opened["properties"]["run"]["additionalProperties"]
    assert opened != schema
    assert object_node_problems(opened) == ["open object node: /properties/run"]

    untyped = copy.deepcopy(schema)
    untyped["$defs"]["control_row"]["properties"] = {"control_id": {"type": "string"}}
    assert untyped != schema
    assert object_node_problems(untyped) == ["properties without type object: /$defs/control_row"]


def test_no_schema_property_is_score_shaped() -> None:
    schema = load_schema()
    names = _property_names(schema)
    assert "control_id" in names and "evidence_origin" in names
    assert score_property_problems(schema) == []


def test_the_score_property_ban_fires_on_planted_properties() -> None:
    schema = load_schema()

    at_root = copy.deepcopy(schema)
    at_root["properties"]["coverage_ratio"] = {"type": "number"}
    assert score_property_problems(at_root) == [
        "score-shaped property coverage_ratio: ['coverage', 'ratio']"
    ]

    in_row = copy.deepcopy(schema)
    in_row["$defs"]["control_row_evaluated"]["properties"]["grade"] = {"type": "string"}
    assert score_property_problems(in_row) == ["score-shaped property grade: ['grade']"]

    substring = copy.deepcopy(schema)
    substring["properties"]["passpercent"] = {"type": "number"}
    assert score_property_problems(substring) == ["score-shaped property passpercent: ['percent']"]


def test_the_percent_sweep_fires_on_planted_text() -> None:
    assert percent_problems("PASS 50%") != []
    assert percent_problems("criterion matched (90 %)") != []
    assert percent_problems("PASS (criterion matched)") == []
    assert percent_problems("unresolved: about half %") == ["percent after 'unresolved' at 0"]
    for instance in valid_instances():
        assert percent_problems(json.dumps(instance)) == []


def test_the_hand_built_instances_validate() -> None:
    schema = load_schema()
    validator = Draft202012Validator(schema)
    instances = valid_instances()
    assert len(instances) == 2
    for instance in instances:
        assert [error.message for error in validator.iter_errors(instance)] == []
    defs = schema["$defs"]
    assert defs["category_ref"]["properties"]["category"]["enum"] == table_categories()
    origins = [
        labels.ORIGIN_TARGET,
        labels.ORIGIN_SYNTHETIC,
        labels.ORIGIN_PLACEHOLDER,
        labels.ORIGIN_MIXED,
    ]
    assert defs["evidence_origin"]["enum"] == origins
    unauthorized = defs["run_label_unauthorized"]["properties"]["case"]["enum"]
    assert unauthorized == [labels.RUN_CASE_FIXTURE, labels.RUN_CASE_UNMATCHED]
    assert defs["run_label_authorized"]["properties"]["case"]["const"] == labels.RUN_CASE_AUTHORIZED


def _conditional_plants() -> list[tuple[str, dict, dict]]:
    """(name, valid base, planted copy) for each conditional rule."""
    plants: list[tuple[str, dict, dict]] = []
    instance_a, instance_b = valid_instances()
    for field in ("authorization_id", "target_repository", "commit_sha"):
        planted = copy.deepcopy(instance_a)
        planted["run"]["run_label"][field] = None
        plants.append((f"authorized label, {field} null", instance_a, planted))

    planted = copy.deepcopy(instance_b)
    planted["run"]["run_label"]["authorization_id"] = _AUTHORIZATION
    plants.append(("fixture label, string authorization_id", instance_b, planted))

    unmatched = copy.deepcopy(instance_b)
    unmatched["run"]["run_label"]["case"] = labels.RUN_CASE_UNMATCHED
    unmatched["run"]["run_label"]["text"] = labels.RUN_LABEL_UNMATCHED
    unmatched["run"]["retained_set_sha256"] = _SET_A
    planted = copy.deepcopy(unmatched)
    planted["run"]["run_label"]["commit_sha"] = _COMMIT
    plants.append(("unmatched label, string commit_sha", unmatched, planted))

    for field in ("evidence_origin", "origin_display"):
        planted = copy.deepcopy(instance_a)
        planted["controls"][0][field] = None
        plants.append((f"EVALUATED row, {field} null", instance_a, planted))

    not_evaluated_fields = {
        "evidence_origin": labels.ORIGIN_SYNTHETIC,
        "origin_display": "Synthetic fixture evidence",
        "outcome": "PASS",
        "outcome_display": "PASS",
        "cited_records": [_cited(4)],
    }
    for field, value in not_evaluated_fields.items():
        planted = copy.deepcopy(instance_a)
        planted["controls"][2][field] = value
        plants.append((f"NOT_EVALUATED row, {field} set", instance_a, planted))
    return plants


def test_each_conditional_rule_rejects_its_planted_instance() -> None:
    schema = load_schema()
    validator = Draft202012Validator(schema)

    keys = {key for _, node in _dict_nodes(schema) for key in node}
    assert keys & _CONDITIONAL_KEYWORDS == set()
    one_of = {pointer for pointer, node in _dict_nodes(schema) if "oneOf" in node}
    assert one_of == _ONE_OF_POINTERS

    plants = _conditional_plants()
    assert len(plants) == 12
    for name, base, planted in plants:
        assert list(validator.iter_errors(base)) == [], name
        assert planted != base, name
        assert list(validator.iter_errors(planted)) != [], name


def test_an_extra_key_at_every_instance_object_path_is_refused() -> None:
    schema = load_schema()
    instances = valid_instances()
    assert sum(len(object_paths(instance)) for instance in instances) > 0
    assert extra_key_problems(schema, instances) == []


def test_the_instance_extra_key_check_is_load_bearing() -> None:
    schema = load_schema()

    opened = copy.deepcopy(schema)
    opened["$defs"]["cited_record"]["additionalProperties"] = True
    problems = extra_key_problems(opened, valid_instances())
    assert "object node never fired: /$defs/cited_record" in problems
    assert any("accepted an extra key at" in problem for problem in problems), problems
    assert all(
        "cited_records" in problem or problem.endswith("/$defs/cited_record")
        for problem in problems
    ), problems

    emptied = valid_instances()
    for instance in emptied:
        for row in instance["controls"]:
            row["cited_records"] = []
    assert extra_key_problems(schema, emptied) == ["object node never fired: /$defs/cited_record"]

    assert extra_key_problems(schema, []) == [
        "no object paths",
        *[
            f"object node never fired: {_pointer_of(schema, node)}"
            for node in _schema_object_nodes(schema)
        ],
    ]


# ---------------------------------------------------------------------------------------------
# Phase 81 plan 03: IN-07, the schema `$id` names its own file (R81-P1).
# ---------------------------------------------------------------------------------------------


def schema_id_problems(schema_id: str, file_name: str) -> list[str]:
    """One problem when the text after the last `/` of `schema_id` is not `file_name`."""
    if schema_id.rsplit("/", 1)[-1] != file_name:
        return ["the schema id does not name its file"]
    return []


def test_the_results_schema_id_names_its_file() -> None:
    assert schema_id_problems(load_schema()["$id"], SCHEMA_PATH.name) == []
    base_id = "https://hayes-verify.example/demo5/READ_MODEL.schema.json"
    assert len(schema_id_problems(base_id, SCHEMA_PATH.name)) == 1
