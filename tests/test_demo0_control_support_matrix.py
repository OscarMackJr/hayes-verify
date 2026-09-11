"""Pin population, EMS-side condition (D16-05, D16-06, D16-07, D16-09, D16-10), writer,
interrupted-write, reproducibility and determinism behaviour for
`hayes_verify.demo0_control_support_matrix`.

Every expected value here is computed inside the test from the real sources, or typed from the
governing spec -- never copied from the committed artifact. No test in this file pins a count of
eligible, machine-ready or per-state rows (CTRL-04): the published-authority classification's
`demo_eligible_count` and `machine_ready_count` are computed results, not targets.

Plan `16-01` Task 2. Extended by Plan `16-02` Task 1 (a real supported row through condition 5,
the reducer, and blocking_reason -- D16-01, D16-02).
"""

from __future__ import annotations

import copy
import functools
import json
import unicodedata
from pathlib import Path

import pytest
import yaml
from jsonschema import Draft202012Validator

from hayes_verify import demo0_component_discovery
from hayes_verify import demo0_control_support_matrix as m
from hayes_verify.demo0_git_reader import read_blob_bytes_at
from hayes_verify.demo0_population_gate import EXPECTED_CONTROL_IDS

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
