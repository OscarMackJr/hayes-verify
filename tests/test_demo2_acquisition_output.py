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


@pytest.fixture(autouse=True)
def _design_slot_for_stub_envelopes(monkeypatch: pytest.MonkeyPatch) -> None:
    """The stub supplied envelopes of the shared test helpers carry a synthetic slot id; the
    contract pins each class's design-record slot id, so the stubs are given that slot id by
    default. Only the default changes; an explicit override still wins."""
    original = stubs._supplied_envelope

    def _with_design_slot(cls: str, held, **overrides) -> dict:
        overrides.setdefault("slot_id", _slot_of(cls))
        return original(cls, held, **overrides)

    monkeypatch.setattr(stubs, "_supplied_envelope", _with_design_slot)
    monkeypatch.setattr(chain_tests, "_supplied_envelope", _with_design_slot)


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
