"""ACQ-05 / D35-14 tests: the acquisition output schema is closed, cap-pinned and built by code.

The schema is the contract Phase 36 collectors consume. These tests prove the committed file equals
its builder, every object is closed, every string cap cites the frozen Phase 34 measurement, every
field with no real exemplar is structural only, and the embedded evidence record is the frozen
record. Nothing here is a developer ruling.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo2_acquisition_schema.py
"""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path

import demo2_schema_builder as builder
import demo3_schema_checks as checks
import pytest
from jsonschema import Draft202012Validator

import hayes_verify.demo2_evidence_acquisition as acquisition
import hayes_verify.demo2_supplied_artifact_seam as seam

REPO_ROOT = Path(__file__).resolve().parent.parent
MEASUREMENT_PATH = REPO_ROOT / "docs" / "demo3" / "FIELD_LENGTH_MEASUREMENT.json"
_BARE_WORD = re.compile(r"(?i)\b" + "supp" + r"orted\b")
_SUPPLIED = acquisition.SUPPLIED_EVIDENCE_SOURCE_CLASSES
_CLASS_ROOT = "/properties/classes/properties/"


def _schema() -> dict:
    return json.loads(builder.SCHEMA_PATH.read_bytes().decode("utf-8"))


def _measurement() -> dict:
    return json.loads(MEASUREMENT_PATH.read_bytes().decode("utf-8"))


def _node(schema: dict, pointer: str) -> dict:
    target: object = schema
    for segment in pointer.split("/")[1:]:
        target = target[int(segment)] if isinstance(target, list) else target[segment]
    return target  # type: ignore[return-value]


def _caps(schema: dict) -> list[str]:
    return checks.cap_problems(
        builder.schema_without_frozen_copies(schema),
        cap_basis=builder.CAP_BASIS,
        measurement=_measurement(),
    )


def test_the_acquisition_schema_file_equals_its_builder() -> None:
    schema = _schema()
    Draft202012Validator.check_schema(schema)
    raw = builder.SCHEMA_PATH.read_bytes()
    assert raw == checks.canonical_text(builder.build_acquisition_schema()).encode("utf-8")
    assert b"\r" not in raw
    assert schema["$id"] == builder.SCHEMA_ID


def test_the_acquisition_schema_is_closed_and_tightly_constrained() -> None:
    schema = _schema()
    assert checks.open_object_problems(schema) == []
    assert checks.unconstrained_string_pointers(builder.schema_without_frozen_copies(schema)) == []
    assert checks.name_shape_problems(schema) == []
    assert checks.discovery_id_problems(schema) == []

    opened = copy.deepcopy(schema)
    del opened["properties"]["classes"]["properties"][_SUPPLIED[0]]["additionalProperties"]
    assert checks.open_object_problems(opened) != []
    opened_inner = copy.deepcopy(schema)
    provenance = opened_inner["properties"]["classes"]["properties"][_SUPPLIED[0]]["properties"][
        "provenance"
    ]["anyOf"][1]
    del provenance["additionalProperties"]
    assert checks.open_object_problems(opened_inner) != []


def test_the_acquisition_schema_caps_are_pinned_by_measured_values() -> None:
    schema = _schema()
    assert _caps(schema) == []

    disclosure = f"{_CLASS_ROOT}{_SUPPLIED[0]}/properties/disclosure/anyOf/1/properties/"
    too_small = copy.deepcopy(schema)
    _node(too_small, disclosure + "catalog_evidence_authority")["maxLength"] = 10
    assert _caps(too_small) != []

    provenance = f"{_CLASS_ROOT}{_SUPPLIED[0]}/properties/provenance/anyOf/1/properties/"
    invented = copy.deepcopy(schema)
    _node(invented, provenance + "supplied_by")["maxLength"] = 80
    assert _caps(invented) != []


def test_every_no_exemplar_field_is_listed_as_structural_only() -> None:
    schema = _schema()
    no_exemplar = {
        pointer
        for pointer, basis in builder.CAP_BASIS.items()
        if basis.startswith("NO_REAL_EXEMPLAR:")
    }
    assert set(builder.STRUCTURAL_ONLY_FIELDS) == no_exemplar
    assert len(no_exemplar) == 14
    for pointer in builder.STRUCTURAL_ONLY_FIELDS:
        node = _node(schema, pointer)
        assert node["pattern"] == checks.STRUCTURAL_PATTERN, pointer
        assert "maxLength" not in node, pointer
    measured = _measurement()
    listed = {entry["field_kind"] for entry in measured["no_real_exemplar"]}
    for basis in builder.CAP_BASIS.values():
        if basis.startswith("NO_REAL_EXEMPLAR:"):
            assert basis[len("NO_REAL_EXEMPLAR:") :] in listed, basis


def test_the_embedded_record_equals_the_frozen_evidence_record() -> None:
    schema = _schema()
    package = json.loads(builder.PACKAGE_SCHEMA_PATH.read_bytes().decode("utf-8"))["$defs"]
    contract = json.loads(builder.DEFS_SCHEMA_PATH.read_bytes().decode("utf-8"))["$defs"]
    frozen_record = package["evidence_record"]
    embedded = schema["$defs"]["evidence_record"]
    prefix = "demo1a_contract_defs.schema.json#/$defs/"
    for field in acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS:
        leaf = frozen_record["properties"][field]
        if "$ref" in leaf:
            name = leaf["$ref"][len(prefix) :]
            assert embedded["properties"][field] == {"$ref": "#/$defs/" + name}, field
            assert schema["$defs"][name] == contract[name], name
    rewritten = json.loads(json.dumps(frozen_record).replace(prefix, "#/$defs/"))
    assert embedded == rewritten
    for name in builder.FROZEN_COPY_DEFS[1:]:
        assert schema["$defs"][name] == contract[name], name
    assert set(schema["$defs"]) == set(builder.FROZEN_COPY_DEFS)

    stripped = builder.schema_without_frozen_copies(schema)
    assert stripped["$defs"] == {}
    without_defs = {key: value for key, value in schema.items() if key != "$defs"}
    assert {key: value for key, value in stripped.items() if key != "$defs"} == without_defs


def test_the_schema_enums_equal_the_module_constants() -> None:
    schema = _schema()
    classes = schema["properties"]["classes"]["properties"]
    assert set(classes) == set(acquisition.SIX_EVIDENCE_SOURCE_CLASSES)
    assert list(builder.build_acquisition_schema()["properties"]["classes"]["properties"]) == list(
        acquisition.SIX_EVIDENCE_SOURCE_CLASSES
    )
    assert tuple(seam.ISSUERS) == tuple(acquisition.SUPPLIED_ISSUERS)

    run = schema["properties"]["run"]["properties"]
    assert run["state"]["enum"] == [acquisition.RUN_ACCEPTED, acquisition.RUN_REFUSED]
    assert run["primary_reason"]["anyOf"][1]["enum"] == list(acquisition.RUN_REFUSAL_CODES)
    assert run["reasons"]["items"]["enum"] == list(acquisition.RUN_REFUSAL_CODES)
    run_checks = run["checks"]["items"]["properties"]
    assert run_checks["code"]["enum"] == [code for code, _ in acquisition._RUN_CHECKS]
    assert run_checks["predicate"]["enum"] == [name for _, name in acquisition._RUN_CHECKS]

    design = json.loads(builder.DESIGN_RECORD_PATH.read_bytes().decode("utf-8"))["rows"]
    for name, entry in classes.items():
        properties = entry["properties"]
        assert properties["evidence_source_class"]["const"] == name
        assert properties["status"]["enum"] == list(acquisition.CLASS_STATUSES)
        assert properties["primary_reason"]["anyOf"][1]["enum"] == list(
            acquisition.CLASS_REFUSAL_CODES
        )
        assert properties["reasons"]["items"]["enum"] == list(acquisition.CLASS_REFUSAL_CODES)
        assert properties["source_failure"]["anyOf"][1]["enum"] == list(
            acquisition.SOURCE_FAILURE_KINDS
        )
        class_checks = properties["checks"]["items"]["properties"]
        assert class_checks["code"]["enum"] == [code for code, _ in acquisition._CLASS_CHECKS]
        assert class_checks["predicate"]["enum"] == [n for _, n in acquisition._CLASS_CHECKS]
        if name in _SUPPLIED:
            issuer = properties["provenance"]["anyOf"][1]["properties"]["issuer"]["enum"]
            assert issuer == list(seam.ISSUERS) == list(acquisition.SUPPLIED_ISSUERS)
            slots = {
                slot["slot_id"]
                for row in design
                if row["evidence_class"] == name
                and row["control_id"] in builder._CONTROL_OF_CLASS.values()
                for slot in row["slots"]
            }
            assert slots == {properties["slot_id"]["anyOf"][1]["const"]}, name
        else:
            for key in ("slot_id", "provenance", "disclosure"):
                assert properties[key] == {"type": "null"}, (name, key)


def test_no_bare_supported_word_in_the_schema_or_builder() -> None:
    builder_text = Path(builder.__file__).read_text(encoding="utf-8")
    schema_text = builder.SCHEMA_PATH.read_text(encoding="utf-8")
    assert _BARE_WORD.search(schema_text) is None
    assert _BARE_WORD.search(builder_text) is None
    planted = 'a "' + "supp" + 'orted" string'
    assert _BARE_WORD.search(planted) is not None


def _pattern_nodes(node: object, pattern: str) -> list[dict]:
    found: list[dict] = []
    if isinstance(node, dict):
        if node.get("pattern") == pattern:
            found.append(node)
        for value in node.values():
            found.extend(_pattern_nodes(value, pattern))
    elif isinstance(node, list):
        for item in node:
            found.extend(_pattern_nodes(item, pattern))
    return found


def test_every_structural_and_code_node_carries_the_control_character_guard() -> None:
    guard = [{"$ref": "#/$defs/no_control_characters"}]
    frozen = json.loads(builder.DEFS_SCHEMA_PATH.read_bytes().decode("utf-8"))["$defs"]
    committed = _schema()
    assert committed["$defs"]["no_control_characters"] == frozen["no_control_characters"]
    for label, document in (
        ("committed", committed),
        ("builder", builder.build_acquisition_schema()),
    ):
        stripped = builder.schema_without_frozen_copies(document)
        structural = _pattern_nodes(stripped, checks.STRUCTURAL_PATTERN)
        code = _pattern_nodes(stripped, r"^[A-Z][A-Z0-9_]*$")
        assert (len(structural), len(code)) == (30, 10), label
        for node in structural + code:
            assert node.get("allOf") == guard, (label, node)


@pytest.mark.parametrize("name", acquisition.SIX_EVIDENCE_SOURCE_CLASSES)
def test_each_class_entry_is_closed_with_the_fourteen_contract_keys(name: str) -> None:
    entry = _schema()["properties"]["classes"]["properties"][name]
    assert entry["additionalProperties"] is False
    assert len(entry["properties"]) == 14
    assert sorted(entry["required"]) == sorted(entry["properties"])
