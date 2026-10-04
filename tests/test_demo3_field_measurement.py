"""DESIGN-04 tests (34-01): the committed field-length table and the cap gate (D34-01..D34-04).

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_field_measurement.py
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

import demo1b_sealed_package as sealed
import demo3_field_measurement as m
import demo3_schema_checks as checks
import pytest
from jsonschema import Draft202012Validator

import hayes_verify

THIS_FILE: Final[Path] = Path(__file__).resolve()
SHA_POINTER: Final[str] = "/properties/sources/items/properties/sha256"
SHA_BASIS: Final[str] = "MEASURED:ACCEPTANCE_RECORD:checkpoint.sha256_at_ruling_commit"
ACQUISITION_BASIS: Final[str] = (
    "MEASURED:DEMO1B_SEALED_PACKAGE:evidence_records[].acquisition_method"
)


def _measurement() -> dict:
    return json.loads(m.MEASUREMENT_PATH.read_bytes())


def _schema() -> dict:
    return json.loads(m.MEASUREMENT_SCHEMA_PATH.read_bytes())


def _schema_errors(schema: dict, document: object) -> list:
    return list(Draft202012Validator(schema).iter_errors(document))


def _source(measurement: dict, source_id: str) -> dict:
    return next(entry for entry in measurement["sources"] if entry["source_id"] == source_id)


def _field(measurement: dict, source_id: str, field: str) -> dict:
    return next(e for e in _source(measurement, source_id)["fields"] if e["field"] == field)


def _under_repository_source(path: Path) -> bool:
    return path.resolve().is_relative_to(m.REPO_ROOT / "src" / "hayes_verify")


def _one_node_schema(node: dict) -> dict:
    return {"type": "object", "properties": {"code": node}}


def _cap(node: dict, basis: dict[str, str]) -> list[str]:
    return checks.cap_problems(_one_node_schema(node), cap_basis=basis, measurement=_measurement())


def _string_brace_count(node: object) -> int:
    if isinstance(node, str):
        return node.count("{")
    if isinstance(node, dict):
        return sum(_string_brace_count(v) for v in node.values())
    if isinstance(node, list):
        return sum(_string_brace_count(v) for v in node)
    return 0


def test_the_interpreter_is_bound_to_this_repository() -> None:
    assert _under_repository_source(Path(hayes_verify.__file__))
    outside = m.REPO_ROOT.parent / "elsewhere" / "src" / "hayes_verify" / "__init__.py"
    assert not _under_repository_source(outside)


def test_committed_measurement_equals_rebuild_from_committed_sources() -> None:
    raw = m.MEASUREMENT_PATH.read_bytes()
    assert b"\r" not in raw
    committed = json.loads(raw)
    rebuilt = checks.canonical_text(
        m.assemble_measurement(
            m.build_committed_sources_measurement(repository_root=m.REPO_ROOT, ems_root=m.EMS_ROOT),
            _source(committed, "DEMO1B_SEALED_PACKAGE"),
        )
    )
    assert raw == rebuilt.encode("utf-8")


def test_sealed_package_lengths_match_committed_measurement() -> None:
    if sealed.package_is_absent(sealed.SEALED_RUN_DIRECTORY):
        pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)
    fresh = m.build_sealed_source_measurement(sealed.SEALED_RUN_DIRECTORY)
    assert fresh == _source(_measurement(), "DEMO1B_SEALED_PACKAGE")
    assert fresh["sha256"] == sealed.SEALED_PACKAGE_SHA256


def test_every_skip_in_this_file_is_guarded_by_the_absence_predicate() -> None:
    assert sealed.skip_site_problems(THIS_FILE.read_text(encoding="utf-8")) == []


def test_measurement_script_is_leak_scope_clean() -> None:
    governed = frozenset({"build_sealed_source_measurement", "field_statistics", "character_class"})
    path = THIS_FILE.parent / "demo3_field_measurement.py"
    source = path.read_text(encoding="utf-8")
    assert sealed.leak_scope_problems(source, governed_functions=governed) == []
    anchor = '    """Lengths of `package.json` only; never the retained responses."""\n    try:\n'
    assert anchor in source
    planted = source.replace(anchor, anchor.replace("    try:", "    print(document)\n    try:"))
    assert planted != source
    assert sealed.leak_scope_problems(planted, governed_functions=governed) != []


def test_the_measurement_validates_against_its_closed_schema() -> None:
    assert _schema_errors(_schema(), _measurement()) == []
    assert Draft202012Validator.check_schema(_schema()) is None
    assert len(_measurement()["sources"]) == 10


def test_every_object_level_of_the_measurement_schema_rejects_an_undeclared_key() -> None:
    schema, document = _schema(), _measurement()
    paths = checks.dict_node_paths(document)
    structural_braces = checks.canonical_text(document).count("{") - _string_brace_count(document)
    assert len(paths) == structural_braces, (len(paths), structural_braces)
    assert len(paths) >= 100, len(paths)
    for path in paths:
        mutated = checks.inject_at(document, path, "unexpected_extra_key", "intruder")
        assert _schema_errors(schema, mutated) != [], path or ("<root>",)


def test_the_measurement_schema_is_closed_and_tightly_constrained() -> None:
    schema = _schema()
    assert checks.open_object_problems(schema) == []
    assert checks.unconstrained_string_pointers(schema) == []
    assert checks.name_shape_problems(schema) == []
    assert checks.discovery_id_problems(schema) == []
    opened = copy.deepcopy(schema)
    del opened["properties"]["sources"]["items"]["additionalProperties"]
    assert checks.open_object_problems(opened) != []
    loose = copy.deepcopy(schema)
    del loose["properties"]["sources"]["items"]["properties"]["sha256"]["pattern"]
    assert checks.unconstrained_string_pointers(loose) != []


def test_no_real_exemplar_list_is_exactly_the_pinned_set() -> None:
    entries = _measurement()["no_real_exemplar"]
    assert [entry["field_kind"] for entry in entries] == list(checks.NO_REAL_EXEMPLAR_KINDS)
    assert {entry["basis"] for entry in entries} == {"STRUCTURAL_NOT_MEASURED"}
    assert {entry["structural_pattern"] for entry in entries} == {checks.STRUCTURAL_PATTERN}


def test_the_measurement_caps_are_pinned_by_measured_values() -> None:
    problems = checks.cap_problems(
        _schema(), cap_basis={SHA_POINTER: SHA_BASIS}, measurement=_measurement()
    )
    assert problems == []
    assert checks.cap_problems(_schema(), cap_basis={}, measurement=_measurement()) != []


def test_the_cap_check_fires_on_a_planted_31_character_cap() -> None:
    measurement = _measurement()
    longest = _field(measurement, "DEMO1B_SEALED_PACKAGE", "evidence_records[].acquisition_method")
    assert longest["max_length"] > 31
    pointer = "/properties/code"
    plain = {"type": "string", "pattern": checks.STRUCTURAL_PATTERN}
    planted = _cap({**plain, "maxLength": 31}, {pointer: ACQUISITION_BASIS})
    assert any("maxLength is below" in problem for problem in planted)
    admitted = {**plain, "maxLength": longest["max_length"]}
    assert _cap(admitted, {pointer: ACQUISITION_BASIS}) == []
    assert any("no cap basis" in problem for problem in _cap(plain, {}))
    assert any("names no schema node" in p for p in _cap(plain, {"/properties/other": SHA_BASIS}))
    synthetic = _source(measurement, "TRANSPORT_CORPUS")
    assert synthetic["exemplar_kind"] == "SYNTHETIC_COMMITTED_FIXTURE"
    basis = "MEASURED:TRANSPORT_CORPUS:" + synthetic["fields"][0]["field"]
    assert any("synthetic" in problem for problem in _cap(plain, {pointer: basis}))
    invented = "NO_REAL_EXEMPLAR:CRITERION_STATEMENT_PROSE"
    assert any("invented cap" in p for p in _cap({**plain, "maxLength": 200}, {pointer: invented}))
    assert _cap(plain, {pointer: invented}) == []
    assert any("no pinned pattern" in p for p in _cap({"type": "string", "pattern": "^a$"}, {}))
    wrong_width = {"type": "string", "pattern": "^[0-9a-f]{40}$"}
    assert any("fixed width differs" in p for p in _cap(wrong_width, {pointer: SHA_BASIS}))
    assert _cap({"type": "string", "pattern": "^[0-9a-f]{64}$"}, {pointer: SHA_BASIS}) == []
