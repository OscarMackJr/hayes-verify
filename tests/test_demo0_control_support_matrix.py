"""Pin population, EMS-side condition (D16-05, D16-06, D16-07, D16-09, D16-10), writer,
interrupted-write, reproducibility and determinism behaviour for
`hayes_verify.demo0_control_support_matrix`.

Every expected value here is computed inside the test from the real sources, or typed from the
governing spec -- never copied from the committed artifact. No test in this file pins a count of
eligible, machine-ready or per-state rows (CTRL-04): the published-authority classification's
`demo_eligible_count` and `machine_ready_count` are computed results, not targets.

Plan `16-01` Task 2. Extended by Plan `16-02` (a real supported row through condition 5, the
reducer, and blocking_reason -- D16-01, D16-02; plus D16-03, D16-11, D16-12, D16-13, and the
CTRL-02/CTRL-03 reducer edges).
"""

from __future__ import annotations

import ast
import copy
import functools
import itertools
import json
import re
import subprocess
import unicodedata
import unittest.mock
from pathlib import Path

import pytest
import yaml
from jsonschema import Draft202012Validator
from test_demo0_phase_governance import (
    _line_has_offending_interpreter,
    _line_has_offending_runner,
)

from hayes_verify import demo0_component_discovery
from hayes_verify import demo0_control_support_matrix as m
from hayes_verify.demo0_git_reader import path_git_state, read_blob_bytes_at
from hayes_verify.demo0_population_gate import EXPECTED_CONTROL_IDS
from hayes_verify.demo0_source_classifier import classify_from_git_state

REPO_ROOT = Path(__file__).resolve().parents[1]
EMS_ROOT = REPO_ROOT.parent / "ems"
MATRIX_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_control_support_matrix.json"
SCHEMA_PATH = REPO_ROOT / "schemas" / "demo0_control_support_matrix.schema.json"
AUTHORITY_RECORD_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_authority_record.json"

_SPEC_ROW_FIELDS = (
    "control_id",
    "control_name",
    "ems_authority_source",
    "applicability_authority_source",
    "measure_authority_source",
    "evidence_authority_source",
    "collector",
    "collector_version_or_identity",
    "evaluator",
    "evaluator_family",
    "evaluator_version_or_identity",
    "supported_technologies",
    "requires_runtime_evidence",
    "requires_human_review",
    "machine_support_state",
    "demo_eligible",
    "blocking_reason",
    "source_paths",
    "notes",
)


@functools.lru_cache(maxsize=1)
def _real_sources() -> dict:
    return m.load_matrix_sources(
        hayes_repository_root=REPO_ROOT,
        ems_repository_root=EMS_ROOT,
        authority_record_path=AUTHORITY_RECORD_PATH,
        mode=m.PUBLISHED_AUTHORITY_MODE,
    )


def _committed_matrix() -> dict:
    return json.loads(MATRIX_PATH.read_text(encoding="utf-8"))


def _schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def _authority_record_dict() -> dict:
    return json.loads(AUTHORITY_RECORD_PATH.read_text(encoding="utf-8"))


def _synthetic(**edits: object) -> dict:
    sources = copy.deepcopy(_real_sources())
    sources.update(edits)
    return sources


def _set_ems_entry_field(
    sources: dict, path: str, control_id: str, field: str, value: object
) -> None:
    controls = sources["ems_sources"][path]["parsed"]["controls"]
    for entry in controls:
        if entry.get("control_id") == control_id:
            entry[field] = value
            return
    raise AssertionError(f"{control_id} not found in synthetic {path}")


def _condition(status: str, reason_codes: list[str] | None = None) -> dict:
    """A synthetic condition entry; only `status` and (for condition 5) `reason_codes` are read
    by the reducer under test, so `evidence` is always empty here."""
    return {"status": status, "reason_codes": list(reason_codes or []), "evidence": []}


def _full_conditions(**overrides: dict) -> dict:
    """All ten `CONDITION_KEYS` set to DEMONSTRATED, with `overrides` replacing specific keys."""
    conditions = {key: _condition(m.DEMONSTRATED) for key in m.CONDITION_KEYS}
    conditions.update(overrides)
    return conditions


# ---------------------------------------------------------------------------------------------
# CTRL-01: population and row shape
# ---------------------------------------------------------------------------------------------


def test_the_committed_matrix_validates_against_the_committed_schema() -> None:
    validator = Draft202012Validator(_schema())
    errors = sorted(validator.iter_errors(_committed_matrix()), key=lambda error: list(error.path))
    if errors:
        first = errors[0]
        pytest.fail(f"{first.json_path}: {first.message}")


def test_population_rows_follow_the_validated_population_in_order() -> None:
    rows = _committed_matrix()["rows"]
    assert [row["control_id"] for row in rows] == list(EXPECTED_CONTROL_IDS)


def test_population_validation_block_is_computed_from_the_rows() -> None:
    matrix = _committed_matrix()
    rows = matrix["rows"]
    assert matrix["validation"] == m.compute_validation_block(rows)

    dropped = rows[1:]
    dropped_block = m.compute_validation_block(dropped)
    assert dropped_block["DISCOVERED_CONTROL_COUNT"] == len(rows) - 1
    assert rows[0]["control_id"] in dropped_block["MISSING_CONTROL_IDS"]

    duplicated = [*rows, copy.deepcopy(rows[0])]
    duplicated_block = m.compute_validation_block(duplicated)
    assert rows[0]["control_id"] in duplicated_block["DUPLICATE_CONTROL_IDS"]

    without_080 = [row for row in rows if row["control_id"] != "EMS-CTRL-080"]
    without_080_block = m.compute_validation_block(without_080)
    assert without_080_block["EMS_CTRL_080_PRESENT"] is False


def test_population_gate_blocked_record_refuses_the_matrix(tmp_path, monkeypatch) -> None:
    base = _authority_record_dict()

    def _write(name: str, record: dict) -> Path:
        path = tmp_path / name
        path.write_text(json.dumps(record), encoding="utf-8")
        return path

    blocked = copy.deepcopy(base)
    blocked["population_gate_result"]["DEMO_0_STATUS"] = "BLOCKED"
    blocked_path = _write("blocked.json", blocked)
    with pytest.raises(m.ControlSupportMatrixRefusedError):
        m.load_authority_population(blocked_path)

    short = copy.deepcopy(base)
    short["population_gate_result"]["VALIDATED_CONTROL_IDS"] = list(EXPECTED_CONTROL_IDS)[:79]
    short_path = _write("short.json", short)
    with pytest.raises(m.ControlSupportMatrixRefusedError):
        m.load_authority_population(short_path)

    empty = copy.deepcopy(base)
    empty["population_gate_result"]["VALIDATED_CONTROL_IDS"] = []
    empty_path = _write("empty.json", empty)
    with pytest.raises(m.ControlSupportMatrixRefusedError):
        m.load_authority_population(empty_path)

    malformed_commit = copy.deepcopy(base)
    malformed_commit["ems"]["resolved_commit"] = "not-a-commit"
    malformed_commit_path = _write("malformed_commit.json", malformed_commit)
    with pytest.raises(m.ControlSupportMatrixRefusedError):
        m.load_authority_population(malformed_commit_path)

    monkeypatch.setattr(m, "AUTHORITY_RECORD_PATH", blocked_path)
    output_path = tmp_path / "output.json"
    exit_code = m.main(["--output", str(output_path)])
    assert exit_code == m.EXIT_MATRIX_REFUSED
    assert not output_path.exists()


def test_every_row_carries_the_nineteen_spec_fields() -> None:
    assert m.SPEC_ROW_FIELDS == _SPEC_ROW_FIELDS
    for row in _committed_matrix()["rows"]:
        assert list(row)[:19] == list(_SPEC_ROW_FIELDS)
        for field in m.RECORDED_ROW_ADDITIONS:
            assert field in row


# ---------------------------------------------------------------------------------------------
# EMS-side conditions (D16-05, D16-06, D16-07, D16-09, D16-10)
# ---------------------------------------------------------------------------------------------


def test_identity_names_compare_exactly() -> None:
    sources = _real_sources()
    for control_id in sources["control_ids"]:
        result = m._evaluate_identity_condition(control_id, sources)
        assert result["status"] == m.DEMONSTRATED, (control_id, result)

    control_id = sources["control_ids"][0]
    catalog_path = m.PUBLISHED_EMS_SOURCE_PATHS[0]
    scope_path = m.PUBLISHED_EMS_SOURCE_PATHS[1]
    base_name = m._entry_for(sources["ems_sources"][catalog_path]["parsed"], control_id)[
        "control_name"
    ]

    def assert_mismatch(mutated: dict) -> None:
        result = m._evaluate_identity_condition(control_id, mutated)
        assert result["status"] == m.FAILED
        assert result["reason_codes"] == [m.IDENTITY_NAME_MISMATCH]
        joined = " ".join(result["evidence"])
        assert catalog_path in joined
        assert scope_path in joined

    case_mutated = _synthetic()
    _set_ems_entry_field(case_mutated, catalog_path, control_id, "control_name", base_name.upper())
    assert_mismatch(case_mutated)

    space_mutated = _synthetic()
    _set_ems_entry_field(space_mutated, catalog_path, control_id, "control_name", base_name + " ")
    assert_mismatch(space_mutated)

    composed = unicodedata.normalize("NFC", base_name + "é")
    decomposed = unicodedata.normalize("NFD", base_name + "é")
    assert composed != decomposed
    unicode_mutated = _synthetic()
    _set_ems_entry_field(unicode_mutated, catalog_path, control_id, "control_name", composed)
    _set_ems_entry_field(unicode_mutated, scope_path, control_id, "control_name", decomposed)
    assert_mismatch(unicode_mutated)

    absent_mutated = _synthetic()
    _set_ems_entry_field(absent_mutated, catalog_path, control_id, "control_name", None)
    absent_result = m._evaluate_identity_condition(control_id, absent_mutated)
    assert absent_result["status"] == m.NOT_DEMONSTRATED
    assert absent_result["reason_codes"] == [m.IDENTITY_NAME_ABSENT]


def test_provisional_classification_fails_condition_two_not_one() -> None:
    sources = _real_sources()
    control_id = sources["control_ids"][0]
    catalog_path = m.PUBLISHED_EMS_SOURCE_PATHS[0]

    real_condition_2 = m._evaluate_applicability_condition(control_id, sources)
    assert m.APPLICABILITY_CLASSIFICATION_PROVISIONAL in real_condition_2["reason_codes"]

    condition_1_before = m._evaluate_identity_condition(control_id, sources)

    approved = _synthetic()
    _set_ems_entry_field(approved, catalog_path, control_id, "classification_status", "APPROVED")
    approved_condition_2 = m._evaluate_applicability_condition(control_id, approved)
    assert m.APPLICABILITY_CLASSIFICATION_PROVISIONAL not in approved_condition_2["reason_codes"]
    condition_1_after = m._evaluate_identity_condition(control_id, approved)
    assert condition_1_after == condition_1_before

    for bad_value in (None, "DRAFT"):
        mutated = _synthetic()
        _set_ems_entry_field(mutated, catalog_path, control_id, "classification_status", bad_value)
        mutated_condition_2 = m._evaluate_applicability_condition(control_id, mutated)
        assert m.APPLICABILITY_CLASSIFICATION_PROVISIONAL in mutated_condition_2["reason_codes"]


def test_condition_two_cites_the_archive_applicability_authority() -> None:
    archive_path = m.PUBLISHED_EMS_SOURCE_PATHS[3]
    for row in _committed_matrix()["rows"]:
        source = row["applicability_authority_source"]
        assert source["state"] == m.CITED
        assert f"ems:{archive_path}" in source["source_paths"]
        condition_2 = row["eligibility_conditions"]["2"]
        assert m.APPLICABILITY_AUTHORITY_ARCHIVE_SCOPED in condition_2["reason_codes"]
        assert m.APPLICABILITY_REQUIRES_TARGET_CLASSIFICATION in condition_2["reason_codes"]


def _catalog_and_scope_registry_maps() -> tuple[dict, dict]:
    sources = _real_sources()
    ems_commit = sources["ems_commit"]
    catalog_path = m.PUBLISHED_EMS_SOURCE_PATHS[0]
    scope_registry_path = m.PUBLISHED_EMS_SOURCE_PATHS[2]
    catalog_blob = read_blob_bytes_at(ems_commit, catalog_path, repository_root=EMS_ROOT)
    scope_registry_blob = read_blob_bytes_at(
        ems_commit, scope_registry_path, repository_root=EMS_ROOT
    )
    catalog = {entry["control_id"]: entry for entry in yaml.safe_load(catalog_blob)["controls"]}
    scope_registry = {
        entry["control_id"]: entry for entry in yaml.safe_load(scope_registry_blob)["controls"]
    }
    return catalog, scope_registry


def test_ems_disagreement_fails_condition_three_naming_both() -> None:
    catalog, scope_registry = _catalog_and_scope_registry_maps()
    disagreeing = {
        control_id
        for control_id, entry in catalog.items()
        if entry.get("scope") != scope_registry.get(control_id, {}).get("scope")
        or entry.get("evidence_authority")
        != scope_registry.get(control_id, {}).get("evidence_authority")
    }
    assert disagreeing, "the fixture EMS pin no longer carries a measured disagreement"

    matrix = _committed_matrix()
    catalog_path = m.PUBLISHED_EMS_SOURCE_PATHS[0]
    scope_registry_path = m.PUBLISHED_EMS_SOURCE_PATHS[2]
    failed_rows = {
        row["control_id"]
        for row in matrix["rows"]
        if row["eligibility_conditions"]["3"]["status"] == m.FAILED
    }
    assert failed_rows == disagreeing

    for row in matrix["rows"]:
        condition_3 = row["eligibility_conditions"]["3"]
        if row["control_id"] in disagreeing:
            assert condition_3["status"] == m.FAILED
            joined_evidence = " ".join(condition_3["evidence"])
            assert catalog_path in joined_evidence
            assert scope_registry_path in joined_evidence
            assert row["evidence_authority_source"]["state"] == m.CONFLICTED
        else:
            assert condition_3["status"] == m.DEMONSTRATED
            assert row["evidence_authority_source"]["state"] == m.CITED
            assert set(row["evidence_authority_source"]["source_paths"]) == {
                f"ems:{catalog_path}",
                f"ems:{scope_registry_path}",
            }


def test_condition_six_names_the_undefined_target_class() -> None:
    for row in _committed_matrix()["rows"]:
        condition_6 = row["eligibility_conditions"]["6"]
        assert condition_6["status"] == m.NOT_DEMONSTRATED
        assert condition_6["reason_codes"] == [m.TARGET_CLASS_UNDEFINED]

    sources = _real_sources()
    control_id = sources["control_ids"][0]
    result = m._evaluate_target_technology_condition(control_id, sources)
    assert result["status"] == m.NOT_DEMONSTRATED
    assert result["reason_codes"] == [m.TARGET_CLASS_UNDEFINED]


def test_run_dependent_concepts_are_never_null() -> None:
    for row in _committed_matrix()["rows"]:
        assert row["machine_result_state"] == "MACHINE_RESULT_NOT_PRODUCED_NO_RUN"
        assert row["final_acceptance_state"] == "FINAL_ACCEPTANCE_NOT_PERFORMED_NO_RUN"
        assert row["evidence_promotion_state"] == "EVIDENCE_PROMOTION_NOT_PERFORMED_NO_RUN"


def test_published_ledger_admission_agrees_with_classification() -> None:
    matrix = _committed_matrix()
    ledger = matrix["published_source_ledger"]
    for entry in ledger:
        expected_admitted = entry["classification"] in ("PUBLISHED", "ACTIVATED")
        assert entry["authority_admitted"] == expected_admitted, entry

    ems_paths = set(m.PUBLISHED_EMS_SOURCE_PATHS)
    registry_path = m.PUBLISHED_REGISTRY_PATH
    for entry in ledger:
        if entry["repository"] == "ems" and entry["path"] in ems_paths:
            assert entry["read_mode"] == "blob", entry
        if entry["repository"] == "hayes-verify" and entry["path"] == registry_path:
            assert entry["read_mode"] == "blob", entry

    sources = _real_sources()
    hayes_commit = sources["hayes_commit"]
    registry_blob = read_blob_bytes_at(hayes_commit, registry_path, repository_root=REPO_ROOT)
    registry_content = json.loads(registry_blob)
    registry_ledger_entry = next(
        entry
        for entry in ledger
        if entry["repository"] == "hayes-verify" and entry["path"] == registry_path
    )
    assert registry_ledger_entry["content_declared_status"] == registry_content["status"]


# ---------------------------------------------------------------------------------------------
# Writer, interrupted write, reproducibility, determinism
# ---------------------------------------------------------------------------------------------


def test_the_writer_refuses_a_schema_invalid_matrix(tmp_path) -> None:
    invalid_matrix = copy.deepcopy(_committed_matrix())
    invalid_matrix["rows"][0]["machine_support_state"] = "NOT_A_REAL_STATE"
    output_path = tmp_path / "invalid.json"

    with pytest.raises(m.ControlSupportMatrixInvalidError):
        m.write_control_support_matrix(invalid_matrix, output_path=output_path)

    assert not output_path.exists()


def test_the_writer_refuses_a_count_that_contradicts_the_rows(tmp_path) -> None:
    base = _committed_matrix()

    tampered_eligible_count = copy.deepcopy(base)
    tampered_eligible_count["derived_counts"]["demo_eligible_count"] += 1
    eligible_path = tmp_path / "eligible.json"
    with pytest.raises(m.ControlSupportMatrixInvalidError):
        m.write_control_support_matrix(tampered_eligible_count, output_path=eligible_path)
    assert not eligible_path.exists()

    tampered_discovered = copy.deepcopy(base)
    tampered_discovered["validation"]["DISCOVERED_CONTROL_COUNT"] += 1
    discovered_path = tmp_path / "discovered.json"
    with pytest.raises(m.ControlSupportMatrixInvalidError):
        m.write_control_support_matrix(tampered_discovered, output_path=discovered_path)
    assert not discovered_path.exists()

    flipped_eligible = copy.deepcopy(base)
    first_row = flipped_eligible["rows"][0]
    first_row["demo_eligible"] = not first_row["demo_eligible"]
    first_row["blocking_reason"] = None if first_row["demo_eligible"] else "synthetic reason"
    flipped_path = tmp_path / "flipped.json"
    with pytest.raises(m.ControlSupportMatrixInvalidError):
        m.write_control_support_matrix(flipped_eligible, output_path=flipped_path)
    assert not flipped_path.exists()

    changed_state = copy.deepcopy(base)
    original_state = changed_state["rows"][0]["machine_support_state"]
    replacement_state = next(
        state for state in m.MACHINE_SUPPORT_STATE_PRECEDENCE if state != original_state
    )
    changed_state["rows"][0]["machine_support_state"] = replacement_state
    changed_state_path = tmp_path / "changed_state.json"
    with pytest.raises(m.ControlSupportMatrixInvalidError):
        m.write_control_support_matrix(changed_state, output_path=changed_state_path)
    assert not changed_state_path.exists()

    duplicated_row = copy.deepcopy(base)
    duplicated_row["rows"].append(copy.deepcopy(duplicated_row["rows"][0]))
    duplicated_path = tmp_path / "duplicated.json"
    with pytest.raises(m.ControlSupportMatrixInvalidError):
        m.write_control_support_matrix(duplicated_row, output_path=duplicated_path)
    assert not duplicated_path.exists()


def test_an_interrupted_write_leaves_the_previous_matrix_intact(tmp_path, monkeypatch) -> None:
    output_path = tmp_path / "matrix.json"
    output_path.write_text("PREVIOUS\n", encoding="utf-8")

    def _interrupting_dump(obj, fh, *args, **kwargs):
        fh.write('{"partial": true')
        raise OSError("synthetic interrupt")

    monkeypatch.setattr(m.json, "dump", _interrupting_dump)

    with pytest.raises(OSError):
        m.write_control_support_matrix(_committed_matrix(), output_path=output_path)

    assert output_path.read_text(encoding="utf-8") == "PREVIOUS\n"
    tmp_sibling = output_path.with_name(output_path.name + ".tmp")
    assert not tmp_sibling.exists()


def test_the_matrix_is_reproducible_from_its_named_entry_point(tmp_path) -> None:
    output_path = tmp_path / "reproduced.json"
    exit_code = m.main(["--output", str(output_path)])
    assert exit_code == 0

    written = json.loads(output_path.read_text(encoding="utf-8"))
    errors = list(Draft202012Validator(_schema()).iter_errors(written))
    assert errors == [], errors[:1]

    written_copy = copy.deepcopy(written)
    committed_copy = copy.deepcopy(_committed_matrix())
    written_copy.pop("hayes_verify_commit", None)
    committed_copy.pop("hayes_verify_commit", None)
    assert written_copy == committed_copy


def test_rows_do_not_depend_on_source_listing_order() -> None:
    sources = _real_sources()
    baseline_rows = m.classify_control_rows(sources)

    reversed_sources = _synthetic()
    for path in (
        m.PUBLISHED_EMS_SOURCE_PATHS[0],
        m.PUBLISHED_EMS_SOURCE_PATHS[1],
        m.PUBLISHED_EMS_SOURCE_PATHS[2],
    ):
        controls = reversed_sources["ems_sources"][path]["parsed"]["controls"]
        reversed_sources["ems_sources"][path]["parsed"]["controls"] = list(reversed(controls))

    reversed_rows = m.classify_control_rows(reversed_sources)
    assert reversed_rows == baseline_rows


def test_two_builds_are_identical() -> None:
    first = m.build_control_support_matrix(
        hayes_repository_root=REPO_ROOT, ems_repository_root=EMS_ROOT
    )
    second = m.build_control_support_matrix(
        hayes_repository_root=REPO_ROOT, ems_repository_root=EMS_ROOT
    )
    assert first == second


# ---------------------------------------------------------------------------------------------
# Plan 16-02 Task 1: a real supported row, blocked by header + code (D16-01, D16-02)
# ---------------------------------------------------------------------------------------------


def _first_real_supported_row_control_id() -> str:
    """The first control, in `EXPECTED_CONTROL_IDS` order, whose v1_5 registry row is
    `supported: true` and `implementation_state: IMPLEMENTED` -- read via `read_blob_bytes_at`
    at the resolved Hayes HEAD, never hard-coded -- and whose EMS-side condition 3
    (evidence-authority agreement between the catalog and the scope registry) is DEMONSTRATED."""
    sources = _real_sources()
    hayes_commit = sources["hayes_commit"]
    registry_blob = read_blob_bytes_at(
        hayes_commit, m.PUBLISHED_REGISTRY_PATH, repository_root=REPO_ROOT
    )
    controls = json.loads(registry_blob)["controls"]
    catalog, scope_registry = _catalog_and_scope_registry_maps()
    for control_id in EXPECTED_CONTROL_IDS:
        row = controls.get(control_id)
        if not isinstance(row, dict):
            continue
        if row.get("supported") is not True or row.get("implementation_state") != "IMPLEMENTED":
            continue
        catalog_entry = catalog.get(control_id, {})
        scope_entry = scope_registry.get(control_id, {})
        if catalog_entry.get("scope") != scope_entry.get("scope"):
            continue
        if catalog_entry.get("evidence_authority") != scope_entry.get("evidence_authority"):
            continue
        return control_id
    raise AssertionError("no real row is supported+IMPLEMENTED with condition-3 agreement")


def test_a_real_supported_row_is_blocked_by_header_and_code() -> None:
    control_id = _first_real_supported_row_control_id()

    module_path = m.EVALUATOR_REGISTRY_MODULE_PATH
    git_state = m.path_git_state(module_path, repository_root=REPO_ROOT)
    classified = m.classify_from_git_state(module_path, git_state)
    if classified["classification"] == m.PUBLISHED:
        pytest.fail(
            f"{module_path} has become PUBLISHED; the matrix must be regenerated -- this "
            "test's D16-01 assumption no longer holds against the real tree"
        )

    row = next(r for r in _committed_matrix()["rows"] if r["control_id"] == control_id)
    condition_5 = row["eligibility_conditions"]["5"]

    assert condition_5["status"] == m.NOT_DEMONSTRATED
    assert m.REGISTRY_HEADER_CONTRADICTS_ROWS in condition_5["reason_codes"]
    assert m.EVALUATOR_CODE_NOT_ADMITTED in condition_5["reason_codes"]

    code_evidence = [e for e in condition_5["evidence"] if module_path in e]
    assert code_evidence, condition_5["evidence"]
    assert "AUTHORITY_REFUSED" in code_evidence[0], code_evidence

    assert row["machine_support_state"] == m.AUTHORITY_GAP

    blocking_reason = row["blocking_reason"]
    assert blocking_reason is not None
    assert "#5 NOT_DEMONSTRATED" in blocking_reason
    assert "#6 NOT_DEMONSTRATED" in blocking_reason

    assert row["demo_eligible"] is False


# ---------------------------------------------------------------------------------------------
# Plan 16-02 Task 2: remaining Hayes-side predicates (D16-01, D16-02, D16-03, D16-11)
# ---------------------------------------------------------------------------------------------


def test_every_supported_row_names_the_header_contradiction() -> None:
    sources = _real_sources()
    controls = sources["registry"]["parsed"]["controls"]
    header = sources["registry"]["parsed"]["implementation_state_counts"]

    row_counts: dict[str, int] = {}
    for row in controls.values():
        state = row.get("implementation_state") if isinstance(row, dict) else None
        if isinstance(state, str):
            row_counts[state] = row_counts.get(state, 0) + 1
    contradicted_states = {
        state
        for state in set(header) | set(row_counts)
        if header.get(state) != row_counts.get(state, 0)
    }
    assert contradicted_states, "the fixture registry no longer contradicts its own header"

    for row in _committed_matrix()["rows"]:
        registry_row = controls.get(row["control_id"])
        condition_5 = row["eligibility_conditions"]["5"]
        carries = m.REGISTRY_HEADER_CONTRADICTS_ROWS in condition_5["reason_codes"]
        should_carry = (
            isinstance(registry_row, dict)
            and registry_row.get("supported") is True
            and registry_row.get("implementation_state") == "IMPLEMENTED"
            and "IMPLEMENTED" in contradicted_states
        )
        assert carries == should_carry, (row["control_id"], condition_5)


def test_the_registry_header_findings_are_computed_not_asserted() -> None:
    sources = _real_sources()
    registry_parsed = sources["registry"]["parsed"]
    expected = m.registry_header_findings(registry_parsed, source_path=m.PUBLISHED_REGISTRY_PATH)

    assert _committed_matrix()["registry_header_findings"] == expected
    assert expected, "the fixture registry no longer carries a header/row contradiction"

    consistent = copy.deepcopy(registry_parsed)
    row_counts: dict[str, int] = {}
    for row in consistent["controls"].values():
        state = row.get("implementation_state") if isinstance(row, dict) else None
        if isinstance(state, str):
            row_counts[state] = row_counts.get(state, 0) + 1
    consistent["implementation_state_counts"] = row_counts
    recomputed = m.registry_header_findings(consistent, source_path=m.PUBLISHED_REGISTRY_PATH)
    assert recomputed == []


def _admitted_code_entry(path: str) -> dict:
    return {
        "path": path,
        "exists": True,
        "classification": m.PUBLISHED,
        "classification_reason": "synthetic",
        "admitted": True,
        "refusal_reason": None,
    }


def test_evaluator_code_must_be_published_for_condition_five() -> None:
    module_path = m.EVALUATOR_REGISTRY_MODULE_PATH
    git_state = m.path_git_state(module_path, repository_root=REPO_ROOT)
    classified = m.classify_from_git_state(module_path, git_state)
    if classified["classification"] == m.PUBLISHED:
        pytest.fail(
            f"{module_path} has become PUBLISHED; this test's real-data assumption "
            "(D16-01) no longer holds"
        )

    for row in _committed_matrix()["rows"]:
        assert row["eligibility_conditions"]["5"]["status"] != m.DEMONSTRATED, row["control_id"]

    sources = _real_sources()
    control_id = _first_real_supported_row_control_id()
    registry_parsed = sources["registry"]["parsed"]
    family = registry_parsed["controls"][control_id]["family"]

    consistent_header: dict[str, int] = {}
    for row in registry_parsed["controls"].values():
        state = row.get("implementation_state") if isinstance(row, dict) else None
        if isinstance(state, str):
            consistent_header[state] = consistent_header.get(state, 0) + 1

    synthetic_registry = copy.deepcopy(sources["registry"])
    synthetic_registry["parsed"]["implementation_state_counts"] = consistent_header
    synthetic_evaluator_code = {
        "registry_module": _admitted_code_entry(m.EVALUATOR_REGISTRY_MODULE_PATH),
        "package_init": _admitted_code_entry(f"{m.EVALUATOR_FAMILIES_DIR}/__init__.py"),
        "family_modules": {
            family: _admitted_code_entry(f"{m.EVALUATOR_FAMILIES_DIR}/{family}.py")
        },
    }
    synthetic_sources = _synthetic(
        registry=synthetic_registry,
        registry_header_findings=m.registry_header_findings(
            synthetic_registry["parsed"], source_path=m.PUBLISHED_REGISTRY_PATH
        ),
        evaluator_code=synthetic_evaluator_code,
    )
    result = m._evaluate_evaluator_condition(control_id, synthetic_sources)
    assert result["status"] == m.DEMONSTRATED
    assert result["reason_codes"] == [m.EVALUATOR_CONFIRMED]


def test_unsupported_rows_fail_condition_five() -> None:
    sources = _real_sources()
    controls = sources["registry"]["parsed"]["controls"]
    unsupported_count = 0
    for row in _committed_matrix()["rows"]:
        registry_row = controls.get(row["control_id"])
        if isinstance(registry_row, dict) and registry_row.get("supported") is not True:
            unsupported_count += 1
            condition_5 = row["eligibility_conditions"]["5"]
            assert condition_5["status"] == m.FAILED, row["control_id"]
            assert condition_5["reason_codes"] == [m.REGISTRY_DECLARES_UNSUPPORTED]
    assert unsupported_count > 0, "the fixture registry no longer carries an unsupported row"


def test_the_published_rules_file_set_is_derived_at_run_time() -> None:
    on_disk_paths = sorted(
        path.relative_to(REPO_ROOT).as_posix() for path in REPO_ROOT.glob(m.RULES_FILE_GLOB)
    )
    published_paths = []
    for rel_path in on_disk_paths:
        git_state = m.path_git_state(rel_path, repository_root=REPO_ROOT)
        classified = m.classify_from_git_state(rel_path, git_state)
        if classified["classification"] == m.PUBLISHED:
            published_paths.append(rel_path)
    published_paths = sorted(published_paths)

    matrix = _committed_matrix()
    assert matrix["published_rules_files"]["published_paths"] == published_paths

    if published_paths:
        pytest.fail(
            "the fixture repository now carries a published rules file; this test's "
            "empty-set assumption (D16-03) must be revisited"
        )

    for row in matrix["rows"]:
        condition_4 = row["eligibility_conditions"]["4"]
        assert condition_4["status"] == m.NOT_DEMONSTRATED
        assert m.ROUTE_NO_ADMITTED_RULES_FILE in condition_4["reason_codes"]
        assert row["collector"]["state"] == m.NO_SOURCE


def test_published_mode_admits_only_tracked_test_modules() -> None:
    sources = _real_sources()
    by_family = sources["test_evidence"]["by_family"]
    any_admitted = any(entry["admitted"] for entries in by_family.values() for entry in entries)
    if any_admitted:
        pytest.fail(
            "a PUBLISHED test module now imports an evaluator family; this test's "
            "no-admitted-evidence assumption (D16-11) must be revisited"
        )

    for row in _committed_matrix()["rows"]:
        for key in ("7", "8", "9", "10"):
            condition = row["eligibility_conditions"][key]
            assert condition["status"] == m.NOT_DEMONSTRATED, (row["control_id"], key)
            assert condition["reason_codes"] == [m.NO_ADMITTED_NAMED_TEST]

    control_id = sources["control_ids"][0]
    registry_row = m._registry_row(sources["registry"]["parsed"], control_id)
    family = registry_row["family"]

    admitted_entry = {
        "path": "tests/test_synthetic_evaluator.py",
        "classification": m.PUBLISHED,
        "classification_reason": "synthetic",
        "admitted": True,
        "test_names": ["test_fails_closed_on_missing_evidence"],
    }
    admitted_synthetic = _synthetic(
        test_evidence={"by_family": {family: [admitted_entry]}, "scan_errors": []}
    )
    result = m._evaluate_test_evidence_condition("7", control_id, admitted_synthetic)
    assert result["status"] == m.DEMONSTRATED
    assert result["reason_codes"] == [m.NAMED_TEST_ADMITTED]
    assert result["evidence"] == [
        "tests/test_synthetic_evaluator.py::test_fails_closed_on_missing_evidence"
    ]

    candidate_entry = {**admitted_entry, "classification": m.CANDIDATE, "admitted": False}
    candidate_synthetic = _synthetic(
        test_evidence={"by_family": {family: [candidate_entry]}, "scan_errors": []}
    )
    candidate_result = m._evaluate_test_evidence_condition("7", control_id, candidate_synthetic)
    assert candidate_result["status"] == m.NOT_DEMONSTRATED
    assert candidate_result["reason_codes"] == [m.NO_ADMITTED_NAMED_TEST]


# ---------------------------------------------------------------------------------------------
# Code-review fix -- CR16-01: `_load_test_evidence` must honour `mode` like its sibling loaders
# ---------------------------------------------------------------------------------------------


def _scratch_hayes_repository_for_test_evidence(tmp_path: Path) -> Path:
    """A throwaway git repository under pytest's own `tmp_path`, containing a `tests/` directory
    -- never the live tree's own untracked test files -- for driving the real `_load_test_evidence`
    path against a synthetic untracked candidate test module. Setup uses `subprocess.run` directly,
    never through the reader/classifier under test, mirroring
    `tests/test_demo0_git_reader.py::_scratch_repository`'s setup discipline. No commit is made:
    `path_git_state`'s three git calls (`ls-files --error-unmatch`, `status --porcelain`,
    `check-ignore`) and `repository_root_confirmed`'s `rev-parse --show-toplevel` all work against
    a freshly-initialised, commit-less repository."""
    root = tmp_path / "scratch_hayes"
    root.mkdir()
    subprocess.run(
        ["git", "-c", "init.defaultBranch=main", "init", str(root)],
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "-C", str(root), "config", "core.autocrlf", "true"],
        check=True,
        capture_output=True,
    )
    (root / "tests").mkdir()
    return root


def test_cr16_01_candidate_test_evidence_loader_honours_mode(tmp_path: Path) -> None:
    """CR16-01: every sibling per-mode loader (`_load_registry_source`, `_load_evaluator_code`,
    `_load_rules_files`) takes a `mode` parameter and routes admission through `_admission_info`.
    `_load_test_evidence` did not, so a genuinely untracked candidate test module could never be
    admitted for conditions 7-10 even in `CANDIDATE_SHADOW_MODE`, contradicting D16-04/D16-11.

    This drives the real `_load_test_evidence` and `_evaluate_test_evidence_condition` functions
    -- never `_make_candidate_maximally_favourable`, which bypasses `_load_test_evidence` entirely
    by hand-setting `test_evidence[...]["admitted"] = True` -- against a synthetic scratch git
    repository, so the assertion holds regardless of what the live tree's own untracked test files
    happen to be. Proves both directions: the untracked module IS admitted under
    `CANDIDATE_SHADOW_MODE`, and the identical module is still NOT admitted under
    `PUBLISHED_AUTHORITY_MODE` -- published eligibility must stay computed strictly from
    tracked/published authority (CTRL-05)."""
    root = _scratch_hayes_repository_for_test_evidence(tmp_path)
    family = "cr16_01_synthetic_family"
    module_path = root / "tests" / f"test_{family}.py"
    module_path.write_text(
        '"""Synthetic untracked candidate test module for CR16-01."""\n'
        f"from hayes_verify.evaluator_families import {family}\n\n\n"
        "def test_fails_closed_for_unregistered_control() -> None:\n"
        "    pass\n",
        encoding="utf-8",
    )
    # left untracked deliberately -- never `git add`ed -- so it classifies CANDIDATE
    # (SOURCE_UNTRACKED), never PUBLISHED.

    candidate_evidence = m._load_test_evidence(
        hayes_repository_root=root, mode=m.CANDIDATE_SHADOW_MODE
    )
    published_evidence = m._load_test_evidence(
        hayes_repository_root=root, mode=m.PUBLISHED_AUTHORITY_MODE
    )

    candidate_entries = candidate_evidence["by_family"].get(family, [])
    assert len(candidate_entries) == 1, candidate_evidence
    assert candidate_entries[0]["classification"] == m.CANDIDATE
    assert candidate_entries[0]["admitted"] is True, (
        "a real untracked candidate test module importing the family must be admitted "
        "under CANDIDATE_SHADOW_MODE (D16-04/D16-11)"
    )

    published_entries = published_evidence["by_family"].get(family, [])
    assert len(published_entries) == 1, published_evidence
    assert published_entries[0]["classification"] == m.CANDIDATE
    assert published_entries[0]["admitted"] is False, (
        "the identical untracked module must never be admitted under "
        "PUBLISHED_AUTHORITY_MODE -- published eligibility is computed strictly from "
        "tracked/published authority (CTRL-05)"
    )

    control_id = "EMS-CTRL-999"
    registry_source = {
        "admitted": True,
        "parsed": {"controls": {control_id: {"family": family}}},
    }

    candidate_condition = m._evaluate_test_evidence_condition(
        "7",
        control_id,
        {"registry": registry_source, "test_evidence": candidate_evidence},
    )
    assert candidate_condition["status"] == m.DEMONSTRATED, candidate_condition
    assert candidate_condition["reason_codes"] == [m.NAMED_TEST_ADMITTED]
    assert candidate_condition["evidence"] == [
        f"tests/test_{family}.py::test_fails_closed_for_unregistered_control"
    ]

    published_condition = m._evaluate_test_evidence_condition(
        "7",
        control_id,
        {"registry": registry_source, "test_evidence": published_evidence},
    )
    assert published_condition["status"] == m.NOT_DEMONSTRATED, published_condition
    assert published_condition["reason_codes"] == [m.NO_ADMITTED_NAMED_TEST]


# ---------------------------------------------------------------------------------------------
# Plan 16-02 Task 2: the reducer's order, totality, iff and rendering
# (D16-12, D16-13, CTRL-02/CTRL-03 edges)
# ---------------------------------------------------------------------------------------------


def test_state_precedence_is_pinned() -> None:
    assert m.MACHINE_SUPPORT_STATE_PRECEDENCE == (
        m.AUTHORITY_GAP,
        m.UNSUPPORTED,
        m.EVALUATOR_GAP,
        m.COLLECTOR_GAP,
        m.RUNTIME_ROUTE_GAP,
        m.DETECTOR_QUALITY_GAP,
        m.HUMAN_REVIEW_REQUIRED,
        m.PARTIAL,
        m.MACHINE_READY,
    )

    undetermined_human = "HUMAN_REVIEW_REQUIREMENT_UNDETERMINED"
    undetermined_runtime = "RUNTIME_EVIDENCE_UNDETERMINED"

    both = _full_conditions(**{"3": _condition(m.NOT_DEMONSTRATED), "5": _condition(m.FAILED)})
    state = m.select_machine_support_state(
        both,
        requires_human_review=undetermined_human,
        requires_runtime_evidence=undetermined_runtime,
    )
    assert state == m.AUTHORITY_GAP

    tied = _full_conditions(**{"4": _condition(m.NOT_DEMONSTRATED)})
    tied_state = m.select_machine_support_state(
        tied,
        requires_human_review=undetermined_human,
        requires_runtime_evidence=undetermined_runtime,
    )
    assert tied_state == m.COLLECTOR_GAP


def test_every_machine_support_state_is_reachable() -> None:
    undetermined_human = "HUMAN_REVIEW_REQUIREMENT_UNDETERMINED"
    undetermined_runtime = "RUNTIME_EVIDENCE_UNDETERMINED"
    cases: dict[str, tuple[dict, str, str]] = {
        m.AUTHORITY_GAP: (
            _full_conditions(**{"3": _condition(m.NOT_DEMONSTRATED)}),
            undetermined_human,
            undetermined_runtime,
        ),
        m.UNSUPPORTED: (
            _full_conditions(**{"5": _condition(m.FAILED, [m.REGISTRY_DECLARES_UNSUPPORTED])}),
            undetermined_human,
            undetermined_runtime,
        ),
        m.EVALUATOR_GAP: (
            _full_conditions(
                **{"5": _condition(m.NOT_DEMONSTRATED, [m.EVALUATOR_CODE_NOT_ADMITTED])}
            ),
            undetermined_human,
            undetermined_runtime,
        ),
        m.COLLECTOR_GAP: (
            _full_conditions(**{"4": _condition(m.NOT_DEMONSTRATED)}),
            undetermined_human,
            undetermined_runtime,
        ),
        m.RUNTIME_ROUTE_GAP: (
            _full_conditions(**{"4": _condition(m.NOT_DEMONSTRATED)}),
            undetermined_human,
            "RUNTIME_EVIDENCE_REQUIRED",
        ),
        m.DETECTOR_QUALITY_GAP: (
            _full_conditions(**{"8": _condition(m.FAILED)}),
            undetermined_human,
            undetermined_runtime,
        ),
        m.HUMAN_REVIEW_REQUIRED: (
            _full_conditions(**{"4": _condition(m.NOT_DEMONSTRATED)}),
            "HUMAN_REVIEW_REQUIRED",
            undetermined_runtime,
        ),
        m.PARTIAL: (
            _full_conditions(**{"8": _condition(m.NOT_DEMONSTRATED)}),
            undetermined_human,
            undetermined_runtime,
        ),
        m.MACHINE_READY: (_full_conditions(), undetermined_human, undetermined_runtime),
    }
    assert set(cases) == set(m.MACHINE_SUPPORT_STATES)

    for expected_state, (conditions, human, runtime) in cases.items():
        state = m.select_machine_support_state(
            conditions, requires_human_review=human, requires_runtime_evidence=runtime
        )
        assert state == expected_state, (expected_state, state)


def test_machine_ready_iff_six_conditions() -> None:
    statuses = (m.DEMONSTRATED, m.NOT_DEMONSTRATED, m.FAILED)
    human_values = ("HUMAN_REVIEW_REQUIRED", "HUMAN_REVIEW_REQUIREMENT_UNDETERMINED")
    runtime_values = ("RUNTIME_EVIDENCE_REQUIRED", "RUNTIME_EVIDENCE_UNDETERMINED")
    checked = 0

    for combo in itertools.product(statuses, repeat=len(m.MACHINE_SIDE_CONDITION_KEYS)):
        conditions = _full_conditions()
        for key, status in zip(m.MACHINE_SIDE_CONDITION_KEYS, combo):
            conditions[key] = _condition(status)
        expected_ready = all(status == m.DEMONSTRATED for status in combo)
        for human, runtime in itertools.product(human_values, runtime_values):
            state = m.select_machine_support_state(
                conditions, requires_human_review=human, requires_runtime_evidence=runtime
            )
            assert (state == m.MACHINE_READY) == expected_ready, (combo, human, runtime, state)
            checked += 1

    combos = 3 ** len(m.MACHINE_SIDE_CONDITION_KEYS)
    assert checked == combos * len(human_values) * len(runtime_values)


def test_nine_demonstrated_and_one_other_is_ineligible() -> None:
    for key in m.CONDITION_KEYS:
        for status in (m.NOT_DEMONSTRATED, m.FAILED):
            conditions = _full_conditions(**{key: _condition(status)})
            assert m.derive_demo_eligible(conditions) is False, (key, status)
            reason = m.render_blocking_reason(conditions)
            assert reason is not None
            segments = reason.split(" | ")
            assert len(segments) == 1, segments
            assert segments[0].startswith(f"#{key} {status}:"), segments[0]

    for key in m.CONDITION_KEYS:
        missing = _full_conditions()
        del missing[key]
        assert m.derive_demo_eligible(missing) is False, key

    all_demonstrated = _full_conditions()
    assert m.derive_demo_eligible(all_demonstrated) is True
    assert m.render_blocking_reason(all_demonstrated) is None


def test_blocking_reason_order_is_numeric() -> None:
    conditions = _full_conditions(
        **{"2": _condition(m.NOT_DEMONSTRATED), "10": _condition(m.NOT_DEMONSTRATED)}
    )
    reason = m.render_blocking_reason(conditions)
    assert reason is not None
    assert reason.index("#2 ") < reason.index("#10 ")

    copy_a = copy.deepcopy(conditions)
    copy_b = copy.deepcopy(conditions)
    assert m.render_blocking_reason(copy_a) == m.render_blocking_reason(copy_b)


def test_every_row_rederives_from_its_own_fields() -> None:
    for row in _committed_matrix()["rows"]:
        conditions = row["eligibility_conditions"]
        recomputed_eligible = m.derive_demo_eligible(conditions)
        recomputed_state = m.select_machine_support_state(
            conditions,
            requires_human_review=row["requires_human_review"],
            requires_runtime_evidence=row["requires_runtime_evidence"],
        )
        recomputed_blocking = m.render_blocking_reason(conditions)
        assert recomputed_eligible == row["demo_eligible"], row["control_id"]
        assert recomputed_state == row["machine_support_state"], row["control_id"]
        assert recomputed_blocking == row["blocking_reason"], row["control_id"]


# ---------------------------------------------------------------------------------------------
# Deviation fix -- 16-01 discovery token collision (Phase 15 regression, CLAUDE.md Rule 1).
# ---------------------------------------------------------------------------------------------


def test_matrix_module_does_not_perturb_phase_fifteen_component_discovery() -> None:
    """This module's own row-field vocabulary must never collide with a Phase 15
    `demo0_component_discovery.DECLARED_COMPONENTS` signature. Component 3
    (onboarding/current-policy applicability) is a `source_token` search, scoped to
    `src/hayes_verify/**/*.py` and excluding only `orchestration.py` and
    `pilots/orchestration.py`, for a literal token this module's D16-15 applicability concept
    field once shared as its own field name -- see 16-01-FIX-SUMMARY.md -- which made the
    zero-match primary search resolve against this module instead of falling through to the
    folded-into-sibling check. A live discovery pass must reproduce the Phase 15 authority
    record's `component_inventory` for every one of the 17 declared components, not merely the
    one this plan happens to know about."""
    live = demo0_component_discovery.discover_all_components(repository_root=REPO_ROOT)
    live_by_item = {c["spec_item"]: c for c in live["components"]}
    recorded_by_item = {
        c["spec_item"]: c for c in _authority_record_dict()["component_inventory"]
    }

    assert set(live_by_item) == set(recorded_by_item)
    for spec_item, recorded in recorded_by_item.items():
        live_component = live_by_item[spec_item]
        assert live_component["status"] == recorded["status"], (
            spec_item,
            live_component["status"],
            recorded["status"],
        )
        assert list(live_component["discovered_paths"]) == list(recorded["discovered_paths"]), (
            spec_item,
            live_component["discovered_paths"],
            recorded["discovered_paths"],
        )


# ---------------------------------------------------------------------------------------------
# D16-04: the candidate shadow pass -- isolation is the headline control (T-16-20, plan 16-04)
# ---------------------------------------------------------------------------------------------


def _make_candidate_maximally_favourable(sources: dict) -> None:
    """Edits a `CANDIDATE_SHADOW_MODE` `sources` dict in place so every candidate-side input is
    maximally favourable, for every control: catalog rows APPROVED; authority entries non-archive
    and without APPLICABILITY_UNRESOLVED treatment; scope registry equal to the catalog; every
    registry row supported and IMPLEMENTED under a consistent header; every evaluator-code entry
    admitted and existing; one complete admitted rules entry per control for its family; and one
    admitted test module per family whose names match conditions 7-10. Mirrors the shape of
    `tests/test_demo0_control_support_matrix_mutation_kills.py::_all_green_sources`, generalised
    from one control to every control this sources dict carries."""
    catalog_path = m.PUBLISHED_EMS_SOURCE_PATHS[0]
    scope_registry_path = m.PUBLISHED_EMS_SOURCE_PATHS[2]
    archive_path = m.PUBLISHED_EMS_SOURCE_PATHS[3]

    catalog_entries = {
        entry["control_id"]: entry
        for entry in sources["ems_sources"][catalog_path]["parsed"]["controls"]
        if isinstance(entry, dict)
    }
    scope_registry_entries = {
        entry["control_id"]: entry
        for entry in sources["ems_sources"][scope_registry_path]["parsed"]["controls"]
        if isinstance(entry, dict)
    }
    archive_entries = {
        entry["control_id"]: entry
        for entry in sources["ems_sources"][archive_path]["parsed"]["controls"]
        if isinstance(entry, dict)
    }

    for control_id, catalog_entry in catalog_entries.items():
        catalog_entry["classification_status"] = "APPROVED"
        archive_entry = archive_entries.get(control_id)
        if archive_entry is not None:
            archive_entry["assessment_semantics"] = "CURRENT_POLICY"
            archive_entry["classification_unknown_treatment"] = "APPLICABILITY_RESOLVED_BY_POLICY"
        scope_entry = scope_registry_entries.get(control_id)
        if scope_entry is not None:
            scope_entry["scope"] = catalog_entry.get("scope")
            scope_entry["evidence_authority"] = catalog_entry.get("evidence_authority")

    registry_parsed = sources["registry"]["parsed"]
    registry_controls = registry_parsed.get("controls")
    families: list[str] = []
    if isinstance(registry_controls, dict):
        row_counts: dict[str, int] = {}
        for row in registry_controls.values():
            if isinstance(row, dict):
                row["supported"] = True
                row["implementation_state"] = "IMPLEMENTED"
                row_counts["IMPLEMENTED"] = row_counts.get("IMPLEMENTED", 0) + 1
        registry_parsed["implementation_state_counts"] = row_counts
        sources["registry_header_findings"] = m.registry_header_findings(
            registry_parsed, source_path=sources["registry"]["path"]
        )
        families = sorted(
            {
                row.get("family")
                for row in registry_controls.values()
                if isinstance(row, dict) and isinstance(row.get("family"), str)
            }
        )

    def _admit(entry: dict) -> None:
        entry["admitted"] = True
        entry["classification"] = m.PUBLISHED
        entry["refusal_reason"] = None
        entry["exists"] = True

    evaluator_code = sources["evaluator_code"]
    _admit(evaluator_code["registry_module"])
    _admit(evaluator_code["package_init"])
    for entry in evaluator_code["family_modules"].values():
        _admit(entry)

    for family in families:
        control_ids_for_family = [
            control_id
            for control_id, row in registry_controls.items()
            if isinstance(row, dict) and row.get("family") == family
        ]
        sources["rules_files"]["by_family"][family] = {
            "path": f"registry/{family}_rules.json",
            "classification": m.PUBLISHED,
            "classification_reason": "synthetic",
            "admitted": True,
            "refusal_reason": None,
            "parsed": {
                "rules": {
                    control_id: {"supported": True, "evidence_type": "X", "checks": [{"type": "t"}]}
                    for control_id in control_ids_for_family
                }
            },
        }
        sources["test_evidence"]["by_family"][family] = [
            {
                "path": f"tests/test_synthetic_{family}_evaluator.py",
                "classification": m.PUBLISHED,
                "classification_reason": "synthetic",
                "admitted": True,
                "test_names": [
                    "test_fails_closed_on_missing_input",
                    "test_provenance_is_recorded",
                    "test_never_pass_when_unsupported",
                    "test_explanation_is_rendered",
                ],
            }
        ]


def test_candidate_isolation_holds() -> None:
    """D16-04's headline control (T-16-20). Takes zero arguments -- the mutation-kill harness
    (`tests/test_demo0_control_support_matrix_mutation_kills.py`) calls this in-process under
    M16-07 and M16-08. Uses `unittest.mock.patch.object` context managers, never the `monkeypatch`
    fixture, since this function accepts no fixture arguments.

    Build A over the real inputs; build B with every candidate input made maximally favourable
    (`_make_candidate_maximally_favourable`) and `_evaluate_target_technology_condition` replaced
    by a mode-aware function that is DEMONSTRATED only in candidate mode -- so candidate
    eligibility can actually change, making a leak of it visible. Every published field, on every
    row and at the top level, must stay identical between A and B."""
    matrix_a = m.build_control_support_matrix(
        hayes_repository_root=REPO_ROOT,
        ems_repository_root=EMS_ROOT,
        authority_record_path=AUTHORITY_RECORD_PATH,
    )

    original_load_matrix_sources = m.load_matrix_sources
    original_target_technology_condition = m._evaluate_target_technology_condition

    def favourable_load_matrix_sources(**kwargs: object) -> dict:
        loaded = original_load_matrix_sources(**kwargs)
        if kwargs.get("mode") != m.CANDIDATE_SHADOW_MODE:
            return loaded
        loaded = copy.deepcopy(loaded)
        _make_candidate_maximally_favourable(loaded)
        return loaded

    def mode_aware_target_technology_condition(control_id: str, sources: dict) -> dict:
        if sources.get("mode") == m.CANDIDATE_SHADOW_MODE:
            return {
                "status": m.DEMONSTRATED,
                "reason_codes": [m.TARGET_CLASS_UNDEFINED],
                "evidence": ["test_candidate_isolation_holds: candidate-mode-only override"],
            }
        return original_target_technology_condition(control_id, sources)

    with (
        unittest.mock.patch.object(m, "load_matrix_sources", favourable_load_matrix_sources),
        unittest.mock.patch.object(
            m, "_evaluate_target_technology_condition", mode_aware_target_technology_condition
        ),
    ):
        matrix_b = m.build_control_support_matrix(
            hayes_repository_root=REPO_ROOT,
            ems_repository_root=EMS_ROOT,
            authority_record_path=AUTHORITY_RECORD_PATH,
        )

    rows_a_by_id = {row["control_id"]: row for row in matrix_a["rows"]}
    rows_b_by_id = {row["control_id"]: row for row in matrix_b["rows"]}
    for control_id, row_a in rows_a_by_id.items():
        row_b = rows_b_by_id[control_id]
        for key in row_a:
            if key == "candidate_classification":
                continue
            assert row_a[key] == row_b[key], (
                f"published field {key} of {control_id} changed with candidate inputs"
            )

    for key in matrix_a:
        if key.startswith("candidate_") or key == "rows":
            continue
        assert matrix_a[key] == matrix_b[key], (
            f"published field {key} changed with candidate inputs"
        )

    # Strengthening beyond the per-row/top-level comparison above: compute_derived_counts must
    # produce the identical published derived_counts whether or not the rows it is fed happen to
    # carry a candidate_classification key -- the exact channel M16-08's defect attacks.
    recomputed_published_counts = m.compute_derived_counts(matrix_b["rows"])
    assert recomputed_published_counts == matrix_b["derived_counts"], (
        "published field derived_counts changed with candidate inputs -- "
        f"recomputed={recomputed_published_counts} stored={matrix_b['derived_counts']}"
    )

    eligible_a = matrix_a["candidate_delta_summary"]["candidate_demo_eligible_count"]
    eligible_b = matrix_b["candidate_delta_summary"]["candidate_demo_eligible_count"]
    assert eligible_b > eligible_a, (
        f"candidate_demo_eligible_count did not increase under favourable candidate inputs "
        f"(A={eligible_a}, B={eligible_b})"
    )
    any_candidate_diff = any(
        rows_a_by_id[control_id]["candidate_classification"]
        != rows_b_by_id[control_id]["candidate_classification"]
        for control_id in rows_a_by_id
    )
    assert any_candidate_diff, "no row's candidate_classification block differed between A and B"


def test_candidate_reads_are_labelled_working_tree() -> None:
    """RESEARCH Pitfall 7 (T-16-21): candidate content is read from the working tree, never
    treated as pinned authority. Every `candidate_source_ledger` entry says so explicitly; the
    published ledger's own registry entry, read from a committed blob, says otherwise."""
    matrix = _committed_matrix()
    assert matrix["candidate_source_ledger"], "candidate_source_ledger is empty"
    for entry in matrix["candidate_source_ledger"]:
        assert entry["read_mode"] == "working_tree", entry

    published_registry_entries = [
        entry
        for entry in matrix["published_source_ledger"]
        if entry["path"] == m.PUBLISHED_REGISTRY_PATH
    ]
    assert len(published_registry_entries) == 1, published_registry_entries
    assert published_registry_entries[0]["read_mode"] == "blob", published_registry_entries[0]


def test_the_candidate_ledger_is_classified_by_the_shared_classifier() -> None:
    """Edge CTRL-05 adjacency (T-16-23): no second classifier exists for candidate paths -- every
    `candidate_source_ledger` entry's classification matches an in-test call through the exact
    same two functions (`path_git_state` + `classify_from_git_state`) the module itself uses, and
    the ledger is sorted by path."""
    matrix = _committed_matrix()
    ledger = matrix["candidate_source_ledger"]
    assert ledger, "candidate_source_ledger is empty"

    paths = [entry["path"] for entry in ledger]
    assert paths == sorted(paths), "candidate_source_ledger is not sorted by path"

    for entry in ledger:
        git_state = path_git_state(entry["path"], repository_root=REPO_ROOT)
        expected = classify_from_git_state(entry["path"], git_state)
        assert entry["classification"] == expected["classification"], entry
        assert entry["classification_reason"] == expected["reason"], entry


def test_candidate_field_diffs_follow_declared_field_order() -> None:
    """Edge CTRL-05 ordering (D16-04): `candidate_field_diffs` lists a subsequence of
    `SPEC_ROW_FIELDS + RECORDED_ROW_ADDITIONS` in that declared order, and equals an in-test
    recomputation from a fresh candidate-mode `classify_control_rows` pass -- not merely the
    committed artifact's own numbers echoed back."""
    candidate_sources = m.load_matrix_sources(
        hayes_repository_root=REPO_ROOT,
        ems_repository_root=EMS_ROOT,
        authority_record_path=AUTHORITY_RECORD_PATH,
        mode=m.CANDIDATE_SHADOW_MODE,
    )
    candidate_rows_by_id = {
        row["control_id"]: row for row in m.classify_control_rows(candidate_sources)
    }
    expected_field_order = tuple(
        field for field in m.SPEC_ROW_FIELDS + m.RECORDED_ROW_ADDITIONS if field != "control_id"
    )

    for row in _committed_matrix()["rows"]:
        control_id = row["control_id"]
        candidate_row = candidate_rows_by_id[control_id]
        field_diffs = row["candidate_classification"]["candidate_field_diffs"]

        diff_fields = [diff["field"] for diff in field_diffs]
        filtered_order = [field for field in expected_field_order if field in diff_fields]
        assert diff_fields == filtered_order, (control_id, diff_fields, filtered_order)

        recomputed_diffs = [
            {
                "field": field,
                "published_value": row.get(field),
                "candidate_value": candidate_row.get(field),
            }
            for field in expected_field_order
            if row.get(field) != candidate_row.get(field)
        ]
        assert field_diffs == recomputed_diffs, control_id


# ---------------------------------------------------------------------------------------------
# Plan 16-05 Task 1: CTRL-06 disjointness -- module constants, schema and committed artifact
# ---------------------------------------------------------------------------------------------


_SPEC_SECTION_12_CONCEPTS = (
    "applicability",
    "machine_support",
    "evidence_sufficiency",
    "machine_result",
    "human_review",
    "final_acceptance",
    "evidence_promotion",
)


def _vocabulary_overlaps(vocabularies: dict, exceptions: frozenset) -> list[str]:
    """One message per unordered concept-pair overlap not excused by `exceptions`, plus one
    message per exception whose token is not actually present in both named vocabularies."""
    messages: list[str] = []
    excused: dict[tuple[str, str], set[str]] = {}
    for concept_a, concept_b, token in exceptions:
        key = tuple(sorted((concept_a, concept_b)))
        excused.setdefault(key, set()).add(token)
        vocab_a = vocabularies.get(concept_a, frozenset())
        vocab_b = vocabularies.get(concept_b, frozenset())
        if token not in vocab_a or token not in vocab_b:
            messages.append(
                f"exception ({concept_a!r}, {concept_b!r}, {token!r}) names a token absent "
                "from at least one of the two named vocabularies"
            )

    concepts = sorted(vocabularies)
    for concept_a, concept_b in itertools.combinations(concepts, 2):
        overlap = vocabularies[concept_a] & vocabularies[concept_b]
        key = tuple(sorted((concept_a, concept_b)))
        unexcused = overlap - excused.get(key, set())
        if unexcused:
            messages.append(
                f"{concept_a} and {concept_b} share unexcused token(s): {sorted(unexcused)}"
            )
    return sorted(messages)


def _concept_field_allowed_values(schema: dict, field: str) -> frozenset:
    node = schema["$defs"]["control_row"]["properties"][field]
    if "enum" in node:
        return frozenset(node["enum"])
    if "const" in node:
        return frozenset({node["const"]})
    raise AssertionError(f"{field}: schema node carries neither enum nor const")


def test_concept_vocabularies_disjoint() -> None:
    """CTRL-06, D16-14, D16-15."""
    concepts = [concept for concept, _ in m.LIFECYCLE_CONCEPT_FIELDS]
    assert concepts == list(_SPEC_SECTION_12_CONCEPTS)
    fields = [field for _, field in m.LIFECYCLE_CONCEPT_FIELDS]
    assert len(set(fields)) == len(fields) == 7

    assert _vocabulary_overlaps(m.LIFECYCLE_CONCEPT_VOCABULARIES, m.SHARED_TOKEN_EXCEPTIONS) == []

    assert m.SHARED_TOKEN_EXCEPTIONS == frozenset(
        {("machine_support", "human_review", "HUMAN_REVIEW_REQUIRED")}
    )

    schema = _schema()
    for concept, field in m.LIFECYCLE_CONCEPT_FIELDS:
        schema_values = _concept_field_allowed_values(schema, field)
        assert schema_values == m.LIFECYCLE_CONCEPT_VOCABULARIES[concept], (concept, field)

    matrix = _committed_matrix()
    for row in matrix["rows"]:
        for concept, field in m.LIFECYCLE_CONCEPT_FIELDS:
            assert row[field] in m.LIFECYCLE_CONCEPT_VOCABULARIES[concept], (
                row["control_id"],
                concept,
                field,
            )
        candidate = row["candidate_classification"]
        assert candidate["candidate_machine_support_state"] in m.MACHINE_SUPPORT_STATES
        assert candidate["candidate_requires_human_review"] in m.HUMAN_REVIEW_STATES

    # Non-vacuity: an injected cross-vocabulary overlap and an emptied exception set must each
    # be reported by _vocabulary_overlaps.
    injected = {
        concept: frozenset(vocab) for concept, vocab in m.LIFECYCLE_CONCEPT_VOCABULARIES.items()
    }
    injected["evidence_sufficiency"] = injected["evidence_sufficiency"] | frozenset(
        {"APPLICABILITY_UNRESOLVED"}
    )
    injected_overlap = _vocabulary_overlaps(injected, m.SHARED_TOKEN_EXCEPTIONS)
    assert any("APPLICABILITY_UNRESOLVED" in message for message in injected_overlap), (
        injected_overlap
    )

    emptied_overlap = _vocabulary_overlaps(m.LIFECYCLE_CONCEPT_VOCABULARIES, frozenset())
    assert any("HUMAN_REVIEW_REQUIRED" in message for message in emptied_overlap), emptied_overlap


# ---------------------------------------------------------------------------------------------
# Plan 16-05 Task 2: CTRL-02 result-shaped check and CTRL-04 literal/derivation checks
# ---------------------------------------------------------------------------------------------

_RESULT_SHAPED_VOCABULARY_PATH = (
    REPO_ROOT / "contracts" / "registry" / "evaluation_status_vocabulary.json"
)
_RESULT_SHAPED_SCHEMA_PATHS = (
    REPO_ROOT / "contracts" / "schemas" / "wave2d_evaluation_result.schema.json",
    REPO_ROOT / "contracts" / "schemas" / "wave2d_evidence_record.schema.json",
    REPO_ROOT / "schemas" / "aa4_governed_result.schema.json",
)

_MACHINE_SUPPORT_STATE_VALUE_KEYS = frozenset(
    {"machine_support_state", "candidate_machine_support_state"}
)
_HUMAN_REVIEW_VALUE_KEYS = frozenset({"requires_human_review", "candidate_requires_human_review"})
_DIFF_VALUE_KEYS = frozenset({"published_value", "candidate_value"})
_DIFF_ALLOWED_FIELDS = frozenset({"machine_support_state", "requires_human_review"})
_STATE_COUNTS_CONTAINER_KEYS = frozenset(
    {"machine_support_state_counts", "candidate_machine_support_state_counts"}
)


def _schema_enum_const_tokens(node: object) -> set[str]:
    """Every string value the schema declares as an `enum` member or a `const`, walked
    recursively through every dict value and list item -- `$defs` included automatically."""
    tokens: set[str] = set()
    if isinstance(node, dict):
        enum_values = node.get("enum")
        if isinstance(enum_values, list):
            tokens.update(v for v in enum_values if isinstance(v, str))
        const_value = node.get("const")
        if isinstance(const_value, str):
            tokens.add(const_value)
        for value in node.values():
            tokens |= _schema_enum_const_tokens(value)
    elif isinstance(node, list):
        for item in node:
            tokens |= _schema_enum_const_tokens(item)
    return tokens


def _matrix_state_token_violations(matrix: dict) -> list[str]:
    """Every string value in `matrix` exactly equal to a machine-support state token, at a key
    other than the allowed set, plus every use of a state token as a dict key outside the two
    named `*_state_counts` containers."""
    violations: list[str] = []

    def walk(node: object, key_path: tuple) -> None:
        if isinstance(node, dict):
            field_name = node.get("field")
            for key, value in node.items():
                if key in m.MACHINE_SUPPORT_STATES:
                    parent = key_path[-1] if key_path else None
                    if parent not in _STATE_COUNTS_CONTAINER_KEYS:
                        violations.append(
                            f"dict key {key!r} at {'/'.join((*key_path, key))} is a "
                            "machine-support state token outside a *_state_counts container"
                        )
                if isinstance(value, str) and value in m.MACHINE_SUPPORT_STATES:
                    allowed = (
                        key in _MACHINE_SUPPORT_STATE_VALUE_KEYS
                        or (key in _HUMAN_REVIEW_VALUE_KEYS and value == m.HUMAN_REVIEW_REQUIRED)
                        or (key in _DIFF_VALUE_KEYS and field_name in _DIFF_ALLOWED_FIELDS)
                    )
                    if not allowed:
                        violations.append(
                            f"value {value!r} at key {key!r}, path "
                            f"{'/'.join((*key_path, key))} is a machine-support state outside "
                            "an allowed field"
                        )
                walk(value, (*key_path, key))
        elif isinstance(node, list):
            for item in node:
                walk(item, key_path)

    walk(matrix, ())
    return violations


def _result_shaped_violations(vocabulary: dict, schemas: list, matrix: dict) -> list[str]:
    """CTRL-02: no machine-support state token may appear inside a result-shaped artifact."""
    violations: list[str] = []

    for key, value in vocabulary.items():
        if key.endswith("_states") and isinstance(value, list):
            hits = sorted(set(value) & m.MACHINE_SUPPORT_STATES)
            if hits:
                violations.append(f"vocabulary.{key} carries machine-support state(s): {hits}")

    for index, schema in enumerate(schemas):
        hits = sorted(_schema_enum_const_tokens(schema) & m.MACHINE_SUPPORT_STATES)
        if hits:
            violations.append(
                f"schemas[{index}] enum/const carries machine-support state(s): {hits}"
            )

    for name, states in (
        ("MACHINE_RESULT_STATES", m.MACHINE_RESULT_STATES),
        ("FINAL_ACCEPTANCE_STATES", m.FINAL_ACCEPTANCE_STATES),
        ("EVIDENCE_PROMOTION_STATES", m.EVIDENCE_PROMOTION_STATES),
    ):
        hits = sorted(states & m.MACHINE_SUPPORT_STATES)
        if hits:
            violations.append(f"{name} carries machine-support state(s): {hits}")

    violations.extend(_matrix_state_token_violations(matrix))
    return violations


def _real_result_shaped_inputs() -> tuple[dict, list]:
    vocabulary = json.loads(_RESULT_SHAPED_VOCABULARY_PATH.read_text(encoding="utf-8"))
    schemas = [
        json.loads(path.read_text(encoding="utf-8")) for path in _RESULT_SHAPED_SCHEMA_PATHS
    ]
    return vocabulary, schemas


def test_result_shaped_fields_carry_no_machine_support_state() -> None:
    vocabulary, schemas = _real_result_shaped_inputs()
    matrix = _committed_matrix()

    assert _result_shaped_violations(vocabulary, schemas, matrix) == []

    injected_vocabulary = copy.deepcopy(vocabulary)
    injected_vocabulary["result_states"] = [*injected_vocabulary["result_states"], "PARTIAL"]
    vocab_violations = _result_shaped_violations(injected_vocabulary, schemas, matrix)
    assert any("PARTIAL" in violation for violation in vocab_violations), vocab_violations

    injected_schemas = [copy.deepcopy(schema) for schema in schemas]
    injected_schemas[0]["properties"]["result_state"]["enum"].append("MACHINE_READY")
    schema_violations = _result_shaped_violations(vocabulary, injected_schemas, matrix)
    assert any("MACHINE_READY" in violation for violation in schema_violations), schema_violations

    notes_matrix = copy.deepcopy(matrix)
    notes_matrix["rows"][0]["notes"] = "MACHINE_READY"
    notes_violations = _result_shaped_violations(vocabulary, schemas, notes_matrix)
    assert any("MACHINE_READY" in violation for violation in notes_violations), notes_violations

    result_matrix = copy.deepcopy(matrix)
    result_matrix["rows"][0]["machine_result_state"] = "UNSUPPORTED"
    result_violations = _result_shaped_violations(vocabulary, schemas, result_matrix)
    assert any("UNSUPPORTED" in violation for violation in result_violations), result_violations


_ELIGIBILITY_FORBIDDEN_LITERALS = frozenset({15, 20, 25, 80})
_ELIGIBILITY_SCOPED_FUNCTION_NAMES = frozenset(
    {
        "derive_demo_eligible",
        "select_machine_support_state",
        "render_blocking_reason",
        "compute_derived_counts",
    }
)
_POPULATION_CONSTANT_ALLOWED_FUNCTIONS = frozenset(
    {
        "load_authority_population",
        "classify_control_rows",
        "compute_validation_block",
        "_semantic_contradictions",
    }
)


def _enclosing_function_name(function_defs: dict, node: ast.AST) -> str | None:
    for name, func_node in function_defs.items():
        end_line = getattr(func_node, "end_lineno", None) or func_node.lineno
        if func_node.lineno <= node.lineno <= end_line:
            return name
    return None


_LEGITIMATE_SUBSCRIPT_BASE_NAMES = frozenset({"PUBLISHED_EMS_SOURCE_PATHS"})


def _subscript_index_constant_ids(root: ast.AST) -> set[int]:
    """`id()` of every `Constant` node used directly as a `Subscript`'s index into one of
    `_LEGITIMATE_SUBSCRIPT_BASE_NAMES` (e.g. the `3` in `PUBLISHED_EMS_SOURCE_PATHS[3]`) -- a
    source-path lookup index into a named, tuple-shaped constant this module actually indexes by
    position, never a blanket exemption for every subscript index regardless of what it indexes
    into. CR16-02: the pre-fix version exempted any `Constant` used as a `Subscript` index
    anywhere in the enclosing function, which would have hidden a future magic number smuggled in
    as a dict/list index governing eligibility (e.g. a governing `SOME_TABLE[42]`)."""
    ids: set[int] = set()
    for node in ast.walk(root):
        if (
            isinstance(node, ast.Subscript)
            and isinstance(node.slice, ast.Constant)
            and isinstance(node.value, ast.Name)
            and node.value.id in _LEGITIMATE_SUBSCRIPT_BASE_NAMES
        ):
            ids.add(id(node.slice))
    return ids


def _eligibility_literal_findings(source_text: str) -> list[str]:
    """CTRL-04, RESEARCH Pitfall 5. Parses `source_text` as a module and reports every literal
    or out-of-scope constant use that could govern eligibility outside a legitimate population
    reference."""
    tree = ast.parse(source_text)
    findings: list[str] = []

    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Constant)
            and isinstance(node.value, int)
            and not isinstance(node.value, bool)
            and node.value in _ELIGIBILITY_FORBIDDEN_LITERALS
        ):
            findings.append(f"line {node.lineno}: forbidden literal {node.value!r} in the module")

    function_defs = {
        node.name: node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }

    for name, func_node in function_defs.items():
        if name not in _ELIGIBILITY_SCOPED_FUNCTION_NAMES and not name.startswith("_evaluate_"):
            continue
        subscript_index_ids = _subscript_index_constant_ids(func_node)
        for node in ast.walk(func_node):
            if node is func_node:
                continue
            if (
                isinstance(node, ast.Constant)
                and isinstance(node.value, int)
                and not isinstance(node.value, bool)
                and node.value not in (0, 1)
                and id(node) not in subscript_index_ids
            ):
                findings.append(
                    f"{name}:{node.lineno}: integer literal {node.value!r} other than 0/1"
                )

    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id in (
            "EXPECTED_CONTROL_COUNT",
            "EXPECTED_CONTROL_IDS",
        ):
            enclosing = _enclosing_function_name(function_defs, node)
            if enclosing not in _POPULATION_CONSTANT_ALLOWED_FUNCTIONS:
                findings.append(
                    f"line {node.lineno}: {node.id} used outside the allowed functions "
                    f"(enclosing={enclosing!r})"
                )

    imported_population_names: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "hayes_verify.demo0_population_gate":
            imported_population_names.update(alias.name for alias in node.names)
    if not {"EXPECTED_CONTROL_COUNT", "EXPECTED_CONTROL_IDS"} <= imported_population_names:
        findings.append(
            "module does not import both EXPECTED_CONTROL_COUNT and EXPECTED_CONTROL_IDS "
            "from hayes_verify.demo0_population_gate"
        )

    return findings


def test_no_literal_governs_eligibility() -> None:
    module_path = Path(m.__file__)
    source_text = module_path.read_text(encoding="utf-8")
    assert _eligibility_literal_findings(source_text) == []

    synthetic_source = (
        "def derive_demo_eligible(c):\n"
        "    return sum(1 for v in c.values()) >= 20\n"
    )
    assert _eligibility_literal_findings(synthetic_source) != []


_CR16_02_POPULATION_IMPORT = (
    "from hayes_verify.demo0_population_gate import "
    "EXPECTED_CONTROL_COUNT, EXPECTED_CONTROL_IDS\n"
)
_CR16_02_LEGITIMATE_SOURCE = (
    f"{_CR16_02_POPULATION_IMPORT}"
    "def _evaluate_synthetic_condition(control_id, sources):\n"
    "    catalog_path = PUBLISHED_EMS_SOURCE_PATHS[0]\n"
    "    return catalog_path\n"
)
_CR16_02_OUT_OF_SCOPE_SOURCE = (
    f"{_CR16_02_POPULATION_IMPORT}"
    "def _evaluate_synthetic_condition(control_id, sources):\n"
    "    return SOME_TABLE[42]\n"
)


def test_the_subscript_exemption_only_covers_the_named_source_path_tuple() -> None:
    """CR16-02: `_subscript_index_constant_ids` must exempt only a subscript indexing a name in
    `_LEGITIMATE_SUBSCRIPT_BASE_NAMES` (`PUBLISHED_EMS_SOURCE_PATHS`), not every subscript index
    unconditionally. The pre-fix version exempted, by `id()`, every `Constant` used directly as a
    `Subscript` index anywhere in the enclosing function regardless of what it indexed into, so a
    future magic number smuggled in as a dict/list index inside an eligibility-governing function
    (e.g. a governing `SOME_TABLE[42]`) would have been invisible to this sweep. Positive control:
    a legitimate `PUBLISHED_EMS_SOURCE_PATHS[0]` lookup is still exempted (and the real module
    still passes clean -- `test_no_literal_governs_eligibility` covers that non-vacuously
    already). Negative control: an out-of-scope subscript-index magic number indexing an
    unrelated name is now reported; its own non-vacuity leg is the adjacent function below."""
    assert _eligibility_literal_findings(_CR16_02_LEGITIMATE_SOURCE) == []

    findings = _eligibility_literal_findings(_CR16_02_OUT_OF_SCOPE_SOURCE)
    assert any("42" in finding for finding in findings), findings


def test_the_subscript_exemption_negative_control_is_not_vacuous() -> None:
    """The negative control above (`SOME_TABLE[42]`) only demonstrates something if it would NOT
    have been caught under the pre-fix exemption -- reimplements that exemption's exact
    `id()`-based, base-name-blind logic inline (never imported from the module under test, so this
    can never silently track a future edit to `_subscript_index_constant_ids` itself) and proves
    it swallows the literal `42` silently, unlike the fixed version."""

    def _pre_fix_subscript_index_constant_ids(root: ast.AST) -> set[int]:
        ids: set[int] = set()
        for node in ast.walk(root):
            if isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Constant):
                ids.add(id(node.slice))
        return ids

    tree = ast.parse(_CR16_02_OUT_OF_SCOPE_SOURCE)
    func_node = next(node for node in tree.body if isinstance(node, ast.FunctionDef))
    pre_fix_exempted_ids = _pre_fix_subscript_index_constant_ids(func_node)

    pre_fix_findings = [
        node.value
        for node in ast.walk(func_node)
        if node is not func_node
        and isinstance(node, ast.Constant)
        and isinstance(node.value, int)
        and not isinstance(node.value, bool)
        and node.value not in (0, 1)
        and id(node) not in pre_fix_exempted_ids
    ]
    assert pre_fix_findings == [], (
        "the pre-fix exemption logic no longer swallows this fixture's literal 42 -- the "
        "negative control above would be vacuous against it"
    )


_RATIO_LIKE_KEY_RE = re.compile(r"(^|_)(ratio|percent|rate)(_|$)")


def _all_dict_keys(node: object) -> set[str]:
    keys: set[str] = set()
    if isinstance(node, dict):
        for key, value in node.items():
            keys.add(key)
            keys |= _all_dict_keys(value)
    elif isinstance(node, list):
        for item in node:
            keys |= _all_dict_keys(item)
    return keys


def test_the_demo_eligible_count_is_derived_from_the_rows() -> None:
    matrix = _committed_matrix()
    rows = matrix["rows"]

    def rows_with_n_qualifying(n: int) -> list[dict]:
        synthetic_rows = []
        for index, row in enumerate(rows):
            row_copy = copy.deepcopy(row)
            qualifies = index < n
            row_copy["demo_eligible"] = qualifies
            row_copy["machine_support_state"] = m.MACHINE_READY if qualifies else m.AUTHORITY_GAP
            synthetic_rows.append(row_copy)
        return synthetic_rows

    for n in (0, 1, len(rows)):
        counts = m.compute_derived_counts(rows_with_n_qualifying(n))
        assert counts["demo_eligible_count"] == n, n
        assert counts["machine_ready_count"] == n, n
        assert type(counts["demo_eligible_count"]) is int
        assert type(counts["machine_ready_count"]) is int
        for value in counts["machine_support_state_counts"].values():
            assert type(value) is int

    assert matrix["derived_counts"] == m.compute_derived_counts(rows)

    for container_name in ("derived_counts", "candidate_delta_summary"):
        for key in _all_dict_keys(matrix[container_name]):
            assert not _RATIO_LIKE_KEY_RE.search(key), (container_name, key)
    assert not _RATIO_LIKE_KEY_RE.search("candidate_registry_comparison")


# ---------------------------------------------------------------------------------------------
# Plan 16-06: the decision record's positions, citations, and Phase 16's interpreter-binding gate
# ---------------------------------------------------------------------------------------------

_DECISIONS_RECORD_PATH = (
    REPO_ROOT / ".planning" / "phases" / "16-control-support-matrix" / "16-MATRIX-DECISIONS.md"
)


def test_the_decision_record_states_the_required_positions() -> None:
    """T-16-32: the record names CTRL-04's position, every field-added-beyond-nineteen decision,
    the reducer and test-name-pattern constants, the RUNTIME_EVIDENCE_UNDETERMINED constant, all
    nine machine-support states, and the edge-item reconciliation total."""
    text = _DECISIONS_RECORD_PATH.read_text(encoding="utf-8")
    required_substrings = [
        "smaller defensible control profile is preferred",
        "not a target",
        "D15-11",
        "D16-03",
        "D16-04",
        "D16-08",
        "D16-14",
        "D16-15",
        "MACHINE_SUPPORT_STATE_PRECEDENCE",
        "CONDITION_TEST_NAME_PATTERNS",
        "RUNTIME_EVIDENCE_UNDETERMINED",
        m.MACHINE_READY,
        m.PARTIAL,
        m.HUMAN_REVIEW_REQUIRED,
        m.AUTHORITY_GAP,
        m.COLLECTOR_GAP,
        m.EVALUATOR_GAP,
        m.RUNTIME_ROUTE_GAP,
        m.DETECTOR_QUALITY_GAP,
        m.UNSUPPORTED,
        "17 authored + 1 flagged = 18",
    ]
    missing = [substring for substring in required_substrings if substring not in text]
    assert missing == [], missing


_TEST_CITATION_RE = re.compile(r"tests/[A-Za-z0-9_]+\.py::test_[a-z0-9_]+")


def _cited_test_names_by_file(text: str) -> dict[str, set[str]]:
    by_file: dict[str, set[str]] = {}
    for match in _TEST_CITATION_RE.finditer(text):
        file_part, name = match.group().split("::", 1)
        by_file.setdefault(file_part, set()).add(name)
    return by_file


def _unresolved_test_citations(text: str) -> list[str]:
    """Every `tests/<file>.py::<name>` citation in `text` whose file does not exist, does not
    parse, or does not define `name` as a top-level `def` (checked by AST)."""
    findings: list[str] = []
    for file_part, names in sorted(_cited_test_names_by_file(text).items()):
        path = REPO_ROOT / file_part
        if not path.is_file():
            findings.extend(f"{file_part}::{name}" for name in sorted(names))
            continue
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, UnicodeDecodeError):
            findings.extend(f"{file_part}::{name}" for name in sorted(names))
            continue
        defined_names = {
            node.name
            for node in tree.body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        }
        findings.extend(
            f"{file_part}::{name}" for name in sorted(names) if name not in defined_names
        )
    return findings


def test_every_test_the_decision_record_cites_exists() -> None:
    """T-16-31: every `tests/<file>.py::<name>` citation in the decision record resolves to a
    real, top-level test function -- non-vacuous against a synthetic citation naming a test that
    does not exist."""
    text = _DECISIONS_RECORD_PATH.read_text(encoding="utf-8")
    citations = _TEST_CITATION_RE.findall(text)
    assert citations != []
    assert _unresolved_test_citations(text) == []

    synthetic_text = (
        "See tests/test_demo0_control_support_matrix.py::test_does_not_exist for proof."
    )
    assert _unresolved_test_citations(synthetic_text) != []


_PHASE_SIXTEEN_PLAN_GLOB = ".planning/phases/16-control-support-matrix/16-*-PLAN.md"
_PHASE_SIXTEEN_EXTRA_DOCUMENTS = (
    ".planning/phases/16-control-support-matrix/16-MATRIX-DECISIONS.md",
    ".planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md",
)


def _phase_sixteen_scanned_paths() -> list[Path]:
    paths = sorted(REPO_ROOT.glob(_PHASE_SIXTEEN_PLAN_GLOB))
    paths.extend(REPO_ROOT / relative for relative in _PHASE_SIXTEEN_EXTRA_DOCUMENTS)
    return paths


def _bare_interpreter_offenders(text: str) -> list[tuple[int, str]]:
    """Reuses `test_demo0_phase_governance`'s own two detector functions by basename -- never a
    second regex (T-16-03/T-1-28)."""
    offenders: list[tuple[int, str]] = []
    previous_line = ""
    for lineno, line in enumerate(text.splitlines(), start=1):
        if _line_has_offending_interpreter(line) or _line_has_offending_runner(
            line, previous_line
        ):
            offenders.append((lineno, line))
        previous_line = line
    return offenders


def test_no_phase_sixteen_plan_invokes_a_bare_python() -> None:
    """T-16-03 (T-1-28): no Phase 16 `*-PLAN.md`, the decision record, or the RED-observations
    document instructs a reader to run an unbound interpreter or the bare test-runner console
    script -- the sibling-worktree shadowing hazard CLAUDE.md's own Environment invariants
    section names. Non-vacuous against a synthetic unbound invocation, built from fragments so
    this file's own source never carries the offending shape contiguously (the same
    self-scanning discipline `test_demo0_phase_governance.py` follows)."""
    paths = _phase_sixteen_scanned_paths()
    assert paths != []

    offenders: list[str] = []
    for path in paths:
        text = path.read_text(encoding="utf-8")
        for lineno, line in _bare_interpreter_offenders(text):
            offenders.append(f"{path.name}:{lineno}: {line}")
    assert offenders == [], offenders

    interpreter_word = "py" + "thon"
    module_flag = "-" + "m"
    runner_word = "py" + "test"
    synthetic_line = f"{interpreter_word} {module_flag} {runner_word} -q"
    assert _bare_interpreter_offenders(synthetic_line) != []
