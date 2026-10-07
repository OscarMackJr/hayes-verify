"""ACQ-05 / D35-13 / D35-14 tests: the contract accepts every output the orchestrator produces.

Every reachable status output, the recorded-fixture acquisition and the real-provider acquisition
validate against the committed schema; each named malformation is rejected. The observation
binding is a cross-reference the schema cannot express, so it is enforced beside the schema by
`observation_binding_problems`. Nothing here is a developer ruling.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo2_acquisition_output.py
"""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path

import demo2_schema_builder as builder
import demo3_schema_checks as checks
import pytest
import test_demo2_chain_load_bearing as chain_tests
import test_demo2_evidence_acquisition as stubs
from demo2_fixture_corpus import recorded_fixture_seams
from jsonschema import Draft202012Validator
from test_demo1a_evidence_acquisition import _real_seams

import hayes_verify.demo2_evidence_acquisition as acquisition

CLASSES = acquisition.SIX_EVIDENCE_SOURCE_CLASSES
SUPPLIED = acquisition.SUPPLIED_EVIDENCE_SOURCE_CLASSES
PLATFORM = "EMS_PLATFORM_EVIDENCE"
SERVICE = "EMS_SERVICE_EVIDENCE"
OUTPUT_LEGS = tuple(leg for leg in chain_tests.LEGS if leg[0] in ("run", "class"))


def _schema() -> dict:
    return json.loads(builder.SCHEMA_PATH.read_bytes().decode("utf-8"))


def _as_json(result: object) -> object:
    """Tuples become lists, exactly as a collector reading the serialised output would see."""
    return json.loads(json.dumps(result))


def _errors(instance: object) -> list[str]:
    validator = Draft202012Validator(_schema())
    return sorted(error.message for error in validator.iter_errors(instance))


def _record_errors(record: object) -> list[str]:
    schema = {"$ref": "#/$defs/evidence_record", "$defs": _schema()["$defs"]}
    return sorted(error.message for error in Draft202012Validator(schema).iter_errors(record))


def _slot_of(cls: str) -> str:
    rows = json.loads(builder.DESIGN_RECORD_PATH.read_bytes().decode("utf-8"))["rows"]
    wanted = builder._CONTROL_OF_CLASS[cls]
    return next(row["slots"][0]["slot_id"] for row in rows if row["control_id"] == wanted)


def _fixture_result() -> dict:
    return acquisition.acquire_six_class_evidence(**stubs._seams_with(**recorded_fixture_seams()))


def test_every_reachable_status_output_validates() -> None:
    statuses: set[str] = set()
    run_codes: set[str] = set()
    for chain, code, _predicate, driver, _follow in OUTPUT_LEGS:
        result = driver()
        assert _errors(_as_json(result)) == [], code
        statuses.update(entry["status"] for entry in result["classes"].values())
        if result["run"]["primary_reason"] is not None:
            run_codes.add(result["run"]["primary_reason"])
    acquired = acquisition.acquire_six_class_evidence(**stubs._seams_with())
    assert _errors(_as_json(acquired)) == []
    statuses.update(entry["status"] for entry in acquired["classes"].values())
    assert statuses == set(acquisition.CLASS_STATUSES)
    assert run_codes == set(acquisition.RUN_REFUSAL_CODES)
    assert len(OUTPUT_LEGS) == 13


def test_the_recorded_fixture_acquisition_validates() -> None:
    result = _fixture_result()
    assert result["run"]["state"] == acquisition.RUN_ACCEPTED
    assert {cls: entry["status"] for cls, entry in result["classes"].items()} == dict.fromkeys(
        CLASSES, "ACQUIRED"
    )
    assert _errors(_as_json(result)) == []
    for cls in SUPPLIED:
        assert result["classes"][cls]["slot_id"] == _slot_of(cls)
        assert result["classes"][cls]["provenance"] is not None
        assert result["classes"][cls]["disclosure"] is not None


def test_the_real_provider_acquisition_validates(tmp_path: Path) -> None:
    real = _real_seams(tmp_path)
    result = acquisition.acquire_six_class_evidence(
        profile_provider=real["profile_provider"],
        target_provider=real["target_provider"],
        repository_evidence_provider=real["repository_evidence_provider"],
        platform_evidence_provider=real["platform_evidence_provider"],
        minimum_counts=dict.fromkeys(CLASSES, 1),
        **recorded_fixture_seams(),
    )
    assert result["run"]["state"] == acquisition.RUN_ACCEPTED, result["run"]
    assert {cls: entry["status"] for cls, entry in result["classes"].items()} == dict.fromkeys(
        CLASSES, "ACQUIRED"
    )
    assert _errors(_as_json(result)) == []
    assert acquisition.observation_binding_problems(result) == []


def test_every_object_level_rejects_an_undeclared_key() -> None:
    instance = _as_json(_fixture_result())
    assert _errors(instance) == []
    paths = checks.dict_node_paths(instance)
    assert () in paths and len(paths) > 40
    for path in paths:
        mutated = checks.inject_at(instance, path, "undeclared_key", "x")
        assert _errors(mutated) != [], path


def test_an_issuer_outside_the_enum_is_rejected() -> None:
    instance = _as_json(_fixture_result())
    assert _errors(instance) == []
    for cls in SUPPLIED:
        mutated = copy.deepcopy(instance)
        mutated["classes"][cls]["provenance"]["issuer"] = "VENDOR"
        assert _errors(mutated) != [], cls


def test_a_record_stamped_with_another_class_is_rejected() -> None:
    instance = _as_json(_fixture_result())
    mutated = copy.deepcopy(instance)
    held = mutated["classes"]["EMS_SERVICE_EVIDENCE"]["records"]
    assert held, "the service class holds no record, so the stamp proves nothing"
    held[0]["evidence_source_class"] = "EMS_EMS_EVIDENCE"
    assert _record_errors(held[0]) == []
    assert _errors(mutated) != []


def test_a_disclosure_value_over_the_measured_cap_is_rejected() -> None:
    instance = _as_json(_fixture_result())
    for key, cap in (
        ("catalog_evidence_authority", 23),
        ("scope_registry_evidence_authority", 23),
        ("catalog_scope", 12),
        ("scope_registry_scope", 12),
    ):
        at_cap = copy.deepcopy(instance)
        at_cap["classes"][SERVICE]["disclosure"][key] = "A" * cap
        assert _errors(at_cap) == [], key
        over = copy.deepcopy(instance)
        over["classes"][SERVICE]["disclosure"][key] = "A" * (cap + 1)
        assert _errors(over) != [], key


def _mutations() -> dict[str, dict]:
    base = stubs._record(PLATFORM, 21)
    return {
        "id EV-12": base | {"evidence_record_id": "EV-12"},
        "id ev-0001": base | {"evidence_record_id": "ev-0001"},
        "class with a space": base | {"evidence_source_class": "EMS PLATFORM EVIDENCE"},
        "class of 65 characters": base | {"evidence_source_class": "E" + "A" * 64},
        "source of 401 characters": base | {"source": "fixture:" + "a" * 393},
        "source with a tab": base | {"source": "fixture:a\tb"},
        "method lower-case": base | {"acquisition_method": "fixture_supplied_artifact"},
        "timestamp with an offset": base | {"recorded_at_utc": "2026-10-05T00:00:00+01:00"},
        "digest of 63 characters": base | {"content_sha256": "a" * 63},
        "digest upper-case": base | {"content_sha256": "A" * 64},
    }


def test_orchestrator_acceptance_implies_schema_acceptance() -> None:
    clean = stubs._record(PLATFORM, 21)
    assert _record_errors(clean) == []
    refused = 0
    for name, record in _mutations().items():
        assert _record_errors(record) != [], f"the frozen record accepts: {name}"
        envelope = {"records": (record,), "read_error": None}
        result = acquisition.acquire_six_class_evidence(
            **stubs._with_class_envelope(PLATFORM, envelope)
        )
        entry = result["classes"][PLATFORM]
        assert entry["status"] != acquisition.ACQUIRED, name
        refused += 1
        assert _errors(_as_json(result)) == [], name
    assert refused == 10


def test_observation_binding_is_checked_beside_the_schema() -> None:
    result = _fixture_result()
    assert acquisition.observation_binding_problems(result) == []
    instance = _as_json(result)
    mutated = copy.deepcopy(instance)
    observations = mutated["classes"][SERVICE]["observations"]
    assert observations, "the service class holds no observation"
    other = "f" * 64
    assert observations[0]["content_sha256"] != other
    observations[0]["content_sha256"] = other
    assert _errors(mutated) == []
    problems = acquisition.observation_binding_problems(mutated)
    assert problems != [] and any("does not bind" in problem for problem in problems)


# ---------------------------------------------------------------------------------------------
# 35-07 (R35-G1): the control-character guard, the no-repair stubs, metadata implies schema
# ---------------------------------------------------------------------------------------------

_CODE_SHAPE = r"^[A-Z][A-Z0-9_]*$"
_DISCLOSURE = ("disclosure",)
# id -> (path under the service class entry, wrapped in a list, code-shaped)
_CONTROL_FIELDS = {
    "supplied_by": (("provenance", "supplied_by"), False, False),
    "original_locator": (("provenance", "original_locator"), False, False),
    "catalog_evidence_authority": (_DISCLOSURE + ("catalog_evidence_authority",), False, False),
    "scope_registry_evidence_authority": (
        _DISCLOSURE + ("scope_registry_evidence_authority",),
        False,
        False,
    ),
    "catalog_scope": (_DISCLOSURE + ("catalog_scope",), False, False),
    "scope_registry_scope": (_DISCLOSURE + ("scope_registry_scope",), False, False),
    "premise_code": (_DISCLOSURE + ("premise_codes",), True, True),
    "unreadable_item": (("unreadable_items",), True, False),
    "seam_refusal": (("seam_refusal",), False, True),
}


def _place(instance: dict, path: tuple[str, ...], value: object) -> dict:
    """A deep copy of the instance with `value` written at `path` of the service class entry."""
    mutated = copy.deepcopy(instance)
    node = mutated["classes"][SERVICE]
    for key in path[:-1]:
        node = node[key]
    node[path[-1]] = value
    return mutated


@pytest.mark.parametrize("field", list(_CONTROL_FIELDS))
def test_a_control_character_in_a_structural_field_is_rejected(field: str) -> None:
    path, wrapped, is_code = _CONTROL_FIELDS[field]
    pattern = _CODE_SHAPE if is_code else checks.STRUCTURAL_PATTERN
    instance = _as_json(_fixture_result())
    assert _errors(instance) == []

    def shaped(value: str) -> object:
        return [value] if wrapped else value

    assert _errors(_place(instance, path, shaped("ABC" if is_code else "x"))) == []
    dirty = ("ABC\n",) if is_code else ("x\n", "a\x00b")
    for value in dirty:
        assert re.search(pattern, value) is not None, repr(value)
        assert _errors(_place(instance, path, shaped(value))) != [], (field, repr(value))


def test_the_stub_envelopes_carry_the_design_slot_without_repair() -> None:
    repair_name = "_design_slot" + "_for_stub_envelopes"
    assert repair_name not in globals()
    source = Path(__file__).read_text(encoding="utf-8")
    assert "@pytest.fixture(" + "autouse=True)" not in source
    for cls in SUPPLIED:
        assert stubs._supplied_envelope(cls, ())["slot_id"] == _slot_of(cls)

    synthetic = "S_SYNTHETIC" + "_SLOT"
    envelope = stubs._supplied_envelope(SERVICE, (stubs._record(SERVICE, 91),), slot_id=synthetic)
    result = acquisition.acquire_six_class_evidence(**stubs._with_class_envelope(SERVICE, envelope))
    entry = result["classes"][SERVICE]
    assert entry["status"] == "EVIDENCE_SUPPLIED_METADATA_MALFORMED"
    assert entry["slot_id"] is None
    assert _errors(_as_json(result)) == []

    instance = _as_json(_fixture_result())
    assert _errors(instance) == []
    for wrong in ("S075_EMS_SCAN_RECORD", synthetic):
        assert _errors(_place(instance, ("slot_id",), wrong)) != [], wrong


_EMS = "EMS_EMS_EVIDENCE"


def _metadata_envelope(cls: str, **overrides) -> dict:
    return stubs._supplied_envelope(cls, (stubs._record(cls, 91),), **overrides)


def _provenance_with(**changes):
    def _build(cls: str) -> dict:
        base = stubs._supplied_envelope(cls, ())["provenance"]
        return _metadata_envelope(cls, provenance=base | changes)

    return _build


def _disclosure_with(**changes):
    def _build(cls: str) -> dict:
        base = stubs._supplied_envelope(cls, ())["disclosure"]
        return _metadata_envelope(cls, disclosure=base | changes)

    return _build


def _other_slot(cls: str) -> str:
    return "S075_EMS_SCAN_RECORD" if cls != _EMS else "S030_DR_TEST_RECORD"


def _other_class(cls: str) -> str:
    return _EMS if cls != _EMS else SERVICE


_MALFORMED = "EVIDENCE_SUPPLIED_METADATA_MALFORMED"
_UNAVAILABLE = "SOURCE_UNAVAILABLE"
# id -> (builder taking a class, expected status, optional (output path, defective value))
_METADATA_MUTATIONS = {
    "wrong-slot": (
        lambda cls: _metadata_envelope(cls, slot_id=_other_slot(cls)),
        _MALFORMED,
        (("slot_id",), "S075_EMS_SCAN_RECORD"),
    ),
    "provenance-edge-space": (
        _provenance_with(supplied_by=" x"),
        _MALFORMED,
        (("provenance", "supplied_by"), " x"),
    ),
    "provenance-embedded-newline": (
        _provenance_with(original_locator="a\nb"),
        _MALFORMED,
        (("provenance", "original_locator"), "a\nb"),
    ),
    "provenance-trailing-newline": (
        _provenance_with(supplied_by="x\n"),
        _MALFORMED,
        (("provenance", "supplied_by"), "x\n"),
    ),
    "provenance-nul": (
        _provenance_with(supplied_by="a\x00b"),
        _MALFORMED,
        (("provenance", "supplied_by"), "a\x00b"),
    ),
    "disclosure-over-cap": (
        _disclosure_with(catalog_scope="A" * 13, scope_registry_scope="A" * 13),
        _MALFORMED,
        (("disclosure", "catalog_scope"), "A" * 13),
    ),
    "premise-lowercase": (
        _disclosure_with(premise_codes=("lower",)),
        _MALFORMED,
        (("disclosure", "premise_codes"), ["lower"]),
    ),
    "agreement-mismatch": (
        _disclosure_with(
            catalog_evidence_authority="Organizational evidence",
            scope_registry_evidence_authority="Service evidence",
            evidence_authority_agreement="AGREE",
        ),
        _MALFORMED,
        None,
    ),
    "junk-provenance-empty-records": (
        lambda cls: stubs._supplied_envelope(cls, (), provenance={"issuer": "VENDOR", "x": 1}),
        _MALFORMED,
        (("provenance",), {"issuer": "VENDOR", "x": 1}),
    ),
    "unreadable-edge-space": (
        lambda cls: _metadata_envelope(cls, unreadable_items=(" x",)),
        _UNAVAILABLE,
        (("unreadable_items",), [" x"]),
    ),
    "unreadable-empty-on-read-error": (
        lambda cls: _metadata_envelope(cls, read_error="X", unreadable_items=("",)),
        _UNAVAILABLE,
        (("unreadable_items",), [""]),
    ),
    "ems-live-api-pull-form": (
        lambda cls: _metadata_envelope(cls, acquisition_form="LIVE_API_PULL"),
        _MALFORMED,
        None,
    ),
    "envelope-class-mismatch": (
        lambda cls: _metadata_envelope(cls, evidence_source_class=_other_class(cls)),
        _MALFORMED,
        None,
    ),
    "refusal-reasons-without-refusal": (
        lambda cls: _metadata_envelope(
            cls, refusal_reasons=("SUPPLIED_ARTIFACT_DIGEST_MISMATCH",), refused=None
        ),
        "EVIDENCE_ARTIFACT_REFUSED",
        None,
    ),
}


@pytest.mark.parametrize("name", list(_METADATA_MUTATIONS))
def test_supplied_metadata_acceptance_implies_schema_acceptance(name: str) -> None:
    build, expected, injection = _METADATA_MUTATIONS[name]
    cls = _EMS if name == "ems-live-api-pull-form" else SERVICE
    result = acquisition.acquire_six_class_evidence(**stubs._with_class_envelope(cls, build(cls)))
    status = result["classes"][cls]["status"]
    assert status == expected, (name, status)
    assert status != acquisition.ACQUIRED, name
    assert _errors(_as_json(result)) == [], name
    if injection is not None:
        path, value = injection
        valid = _as_json(_fixture_result())
        assert _errors(valid) == []
        assert _errors(_place(valid, path, value)) != [], f"the contract accepts: {name}"


def test_no_supplied_metadata_mutation_reaches_an_invalid_output() -> None:
    assert len(_METADATA_MUTATIONS) == 14
    acquisitions = 0
    for name, (build, expected, _injection) in _METADATA_MUTATIONS.items():
        for cls in SUPPLIED:
            result = acquisition.acquire_six_class_evidence(
                **stubs._with_class_envelope(cls, build(cls))
            )
            status = result["classes"][cls]["status"]
            assert status == expected, (name, cls, status)
            assert _errors(_as_json(result)) == [], (name, cls)
            acquisitions += 1
    assert acquisitions == 56


def test_a_hostile_seam_answer_yields_a_contract_valid_output() -> None:
    """35-08 (R35-G4, CR35R2-W2, T-35-87): the fifteen hostile inputs each yield an output the
    committed contract accepts."""
    for name in stubs._HOSTILE_DECLARED_ITEMS:
        assert _errors(_as_json(stubs._hostile_item_result(name))) == [], name
    for name in stubs._HOSTILE_SEAM_ANSWERS:
        assert _errors(_as_json(stubs._hostile_answer_result(name))) == [], name


def test_a_shared_cyclic_or_failing_copy_yields_a_contract_valid_output() -> None:
    """35-10 (R35-G6, CR35R3-W1, T-35-117): the eight shared or cyclic answers and the five copy
    failures each yield an output the committed contract accepts."""
    for name in stubs._SHARED_SEAM_ANSWERS:
        assert _errors(_as_json(stubs._shared_answer_result(name)[0])) == [], name
    for name in stubs._COPY_FAILURES:
        assert _errors(_as_json(stubs._copy_failure_result(name))) == [], name


def test_a_key_order_case_yields_a_contract_valid_output() -> None:
    """35-12 (R35-G8, CR35R4-W1): the three key-order answers, in both key orders, each yield an
    output the committed contract accepts."""
    for name in stubs._KEY_ORDER_ANSWERS:
        for reverse in (False, True):
            result = stubs._key_order_result(name, reverse)[0]
            assert _errors(_as_json(result)) == [], (name, reverse)
