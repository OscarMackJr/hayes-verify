"""Pin the section 11 criteria quotation, the four-name roadmap exclusion, the name-confinement
guard, the `BLOCKED` target class, the no-contact proof, and the writer for
`hayes_verify.demo0_external_target_criteria` (Phase 17 plan 17-04, D17-13, D17-14, D17-15,
D17-16, D17-17).

Imports `test_demo0_execution_path_reconciliation` by basename (`tests/` is on `sys.path`) and
reuses its `assert_no_network_reach` / `_recorded_first_party` -- never a copy, per this
repository's "helpers are imported, not copied" convention (module docstring, plan 17-01).

No test in this file names a target, lists a candidate, or evaluates any criterion. No test drives
a network call or a live git clone/fetch/pull/push/ls-remote of any external repository -- every
run of this file loads `-p tests.aa4_suite_netblock`, so any socket attempt fails regardless.

See `.planning/phases/17-execution-path-external-target-reconciliation/17-RED-OBSERVATIONS.md`
for the RED capture backing `observe_confinement_red`.
"""

from __future__ import annotations

import ast
import copy
import json
import re
from pathlib import Path

import pytest
import test_demo0_execution_path_reconciliation as recon_test
from jsonschema import Draft202012Validator

from hayes_verify import demo0_component_discovery
from hayes_verify import demo0_execution_path_reconciliation as recon
from hayes_verify import demo0_external_target_criteria as m
from hayes_verify.demo0_git_reader import path_git_state
from hayes_verify.demo0_source_classifier import (
    classify_from_git_state,
    eligibility_authority_admission,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
AUTHORITY_RECORD_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_authority_record.json"
GENERATED_CRITERIA_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_external_target_criteria.json"

# The only untracked-derived top-level key -- the commit HEAD sat at when the artifact was built.
_REPRODUCIBILITY_EXCLUDED_KEYS = frozenset({"hayes_verify_commit"})


def _criteria_dict() -> dict:
    return json.loads(GENERATED_CRITERIA_PATH.read_text(encoding="utf-8"))


def _schema() -> dict:
    return json.loads(m.SCHEMA_PATH.read_text(encoding="utf-8"))


def _authority_record_dict() -> dict:
    return json.loads(AUTHORITY_RECORD_PATH.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------------------------
# D17-13: the eight criteria, quoted verbatim, each naming evidence and carrying no verdict.
# ---------------------------------------------------------------------------------------------


def test_the_eight_criteria_are_quoted_verbatim_from_spec_section_11() -> None:
    lines = m.SPEC_PATH.read_text(encoding="utf-8").splitlines()
    heading_index = next(
        index for index, line in enumerate(lines) if line.strip() == m.SPEC_SECTION_11_HEADING
    )
    bullets: list[str] = []
    index = heading_index + 1
    while len(bullets) < len(m.SPEC_SECTION_11_CRITERIA):
        stripped = lines[index].strip()
        if stripped.startswith("- "):
            bullets.append(stripped[2:])
        index += 1

    assert tuple(bullets) == tuple(text for _, text in m.SPEC_SECTION_11_CRITERIA)

    record = _criteria_dict()
    for (criterion_id, expected_text), item in zip(m.SPEC_SECTION_11_CRITERIA, record["criteria"]):
        assert item["criterion_id"] == criterion_id
        assert item["spec_text"] == expected_text


def test_each_criterion_names_evidence_and_carries_no_verdict() -> None:
    record = _criteria_dict()
    assert record["criteria_evaluated"] is False

    for item in record["criteria"]:
        assert set(item) == {"criterion_id", "spec_text", "evidence_needed_for_demo1"}
        assert item["evidence_needed_for_demo1"]

    mutated = copy.deepcopy(record)
    mutated["criteria"][0]["status"] = "MET"
    errors = list(Draft202012Validator(_schema()).iter_errors(mutated))
    assert errors


# ---------------------------------------------------------------------------------------------
# D17-14: the four-name exclusion list, cited by roadmap line only.
# ---------------------------------------------------------------------------------------------


def test_the_not_authorized_list_is_exactly_the_four_roadmap_names() -> None:
    record = _criteria_dict()
    names = [entry["name"] for entry in record["not_authorized_by_roadmap_mention"]]
    assert names == list(m.NOT_AUTHORIZED_NAMES)

    roadmap_path = REPO_ROOT / m.ROADMAP_DOCUMENT_PATH
    roadmap_lines = roadmap_path.read_text(encoding="utf-8").splitlines()

    all_distinct_lines: set[int] = set()
    for entry in record["not_authorized_by_roadmap_mention"]:
        name = entry["name"]
        pattern = re.compile(re.escape(name), re.IGNORECASE)

        distinct_lines: set[int] = set()
        total_hits = 0
        for citation in entry["roadmap_citations"]:
            path_part, _, line_part = citation.rpartition(":")
            assert path_part == m.ROADMAP_DOCUMENT_PATH
            line_number = int(line_part)
            line_text = roadmap_lines[line_number - 1]
            assert pattern.search(line_text), (name, line_number)
            distinct_lines.add(line_number)

        for line_text in roadmap_lines:
            total_hits += len(pattern.findall(line_text))

        assert total_hits == entry["occurrence_count"], name
        assert len(distinct_lines) == len(entry["roadmap_citations"]), name
        all_distinct_lines |= distinct_lines

    assert len(all_distinct_lines) == record["roadmap_distinct_line_count"]

    by_name = {entry["name"]: entry for entry in record["not_authorized_by_roadmap_mention"]}

    bluto = by_name["Bluto"]
    assert bluto["prior_authorization"]["status"] == "expired unused"
    assert bluto["prior_authorization"]["transfers"] is False

    telerik = by_name["Telerik"]
    assert "stricter" in telerik["spec_reconciliation"]["statement"]
    spec_path_part, _, spec_line_part = telerik["spec_reconciliation"]["spec_citation"].rpartition(
        ":"
    )
    assert spec_path_part == m.SPEC_PATH.name
    spec_lines = m.SPEC_PATH.read_text(encoding="utf-8").splitlines()
    assert "Telerik" in spec_lines[int(spec_line_part) - 1]

    for name in ("PBCONNECT", "Hometown"):
        assert by_name[name]["prior_authorization"] is None
        assert by_name[name]["spec_reconciliation"] is None


def test_no_target_is_named_as_a_candidate() -> None:
    record = _criteria_dict()
    assert record["candidates"] == []
    with pytest.raises(m.ExternalTargetCriteriaRefusedError):
        m.derive_external_target_class(["x"])


def build_planted_artifacts() -> list[tuple[str, dict]]:
    """Starting from deep copies of the committed artifact, plants each of the four names into a
    field outside its own exclusion-list entry, plants a URL / git remote / known host into
    `external_target_class_reason`, and plants a lowercase name variant into `spec_source.path`.
    None of these mutate `not_authorized_by_roadmap_mention[i]`'s own entry for name `i` -- every
    planted string lands somewhere the confinement guard must refuse."""
    base = _criteria_dict()
    planted: list[tuple[str, dict]] = []

    for name in m.NOT_AUTHORIZED_NAMES:
        variant = copy.deepcopy(base)
        variant["criteria"][0]["evidence_needed_for_demo1"] += f" {name}"
        planted.append((f"name-{name}-in-criteria-evidence", variant))

    bluto_in_telerik = copy.deepcopy(base)
    by_name = {
        entry["name"]: entry for entry in bluto_in_telerik["not_authorized_by_roadmap_mention"]
    }
    by_name["Telerik"]["basis"] += " Bluto"
    planted.append(("bluto-planted-inside-telerik-entry", bluto_in_telerik))

    for identifier in (
        "https://example.org/acme/app",
        "git@example.org:acme/app.git",
        "github.com",
    ):
        variant = copy.deepcopy(base)
        variant["external_target_class_reason"] += f" {identifier}"
        planted.append((f"identifier-{identifier}-in-class-reason", variant))

    lowercase_variant = copy.deepcopy(base)
    lowercase_variant["spec_source"]["path"] += " telerik"
    planted.append(("lowercase-name-in-spec-source-path", lowercase_variant))

    return planted


def observe_confinement_red() -> None:
    """Not a `test_*` function -- run directly (never under pytest) to observe the confinement
    guard fire on a freshly planted artifact, without catching the resulting `AssertionError`."""
    _, first_planted = build_planted_artifacts()[0]
    violations = m.name_confinement_violations(first_planted)
    assert violations == [], violations


def test_a_roadmap_name_anywhere_else_in_the_artifact_is_refused(tmp_path) -> None:
    for label, planted in build_planted_artifacts():
        violations = m.name_confinement_violations(planted)
        assert violations, label

        output_path = tmp_path / f"{label}.json"
        with pytest.raises(m.ExternalTargetCriteriaInvalidError):
            m.write_external_target_criteria(planted, output_path=output_path)
        assert not output_path.exists()

    assert m.name_confinement_violations(_criteria_dict()) == []


# ---------------------------------------------------------------------------------------------
# D17-15: `external_target_class` is `BLOCKED` with an exact reason.
# ---------------------------------------------------------------------------------------------


def test_the_external_target_class_is_blocked_with_an_exact_reason() -> None:
    record = _criteria_dict()
    assert record["external_target_class"] == "BLOCKED"
    assert "approval" in record["external_target_class_reason"]
    assert "candidate" in record["external_target_class_reason"]

    schema = _schema()

    candidate_defined = copy.deepcopy(record)
    candidate_defined["external_target_class"] = "CANDIDATE_DEFINED"
    assert list(Draft202012Validator(schema).iter_errors(candidate_defined))

    empty_reason = copy.deepcopy(record)
    empty_reason["external_target_class_reason"] = ""
    assert list(Draft202012Validator(schema).iter_errors(empty_reason))


def test_the_roadmap_document_is_recorded_as_non_authority() -> None:
    record = _criteria_dict()

    git_state = path_git_state(m.ROADMAP_DOCUMENT_PATH, repository_root=REPO_ROOT)
    classification = classify_from_git_state(m.ROADMAP_DOCUMENT_PATH, git_state)
    admission = eligibility_authority_admission(
        classification["classification"], source_path=m.ROADMAP_DOCUMENT_PATH
    )

    assert record["roadmap_document"]["classification"] == classification["classification"]
    assert record["roadmap_document"]["authority_admitted"] == bool(admission["admitted"])
    assert record["roadmap_document"]["authority_admitted"] is False


# ---------------------------------------------------------------------------------------------
# D17-16: no-contact -- import-closure allowlist plus the netblock plugin.
# ---------------------------------------------------------------------------------------------


def test_no_network_import_in_the_external_target_criteria_module(monkeypatch) -> None:
    module_path = REPO_ROOT / "src" / "hayes_verify" / "demo0_external_target_criteria.py"
    module_name = "hayes_verify.demo0_external_target_criteria"

    recon_test.assert_no_network_reach(module_path, module_name, monkeypatch)

    recorded = recon_test._recorded_first_party(module_path, module_name, monkeypatch)
    overlap = (recorded & set(recon.EVALUATE_CLOSURE_MODULES)) - {"hayes_verify"}
    assert overlap == set(), overlap


def test_the_no_contact_block_names_checks_that_exist() -> None:
    record = _criteria_dict()
    no_contact = record["no_contact"]

    for key in ("import_closure_check", "git_verb_allowlist_check"):
        path_part, _, func_name = no_contact[key].partition("::")
        path = REPO_ROOT / path_part
        assert path.is_file(), path
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        assert any(
            isinstance(node, ast.FunctionDef) and node.name == func_name for node in tree.body
        ), no_contact[key]

    assert "-p tests.aa4_suite_netblock" in no_contact["netblock_command"]


# ---------------------------------------------------------------------------------------------
# Discovery-token hazard guard (Phase 16 precedent, mirrored -- 17-RESEARCH.md Pitfall 2).
# ---------------------------------------------------------------------------------------------


def test_the_criteria_module_does_not_perturb_phase_fifteen_component_discovery() -> None:
    live = demo0_component_discovery.discover_all_components(repository_root=REPO_ROOT)
    live_by_item = {component["spec_item"]: component for component in live["components"]}
    recorded_by_item = {
        component["spec_item"]: component
        for component in _authority_record_dict()["component_inventory"]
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
# The writer: schema-invalid refusal, interrupted-write safety, and reproducibility.
# ---------------------------------------------------------------------------------------------


def test_the_writer_refuses_a_schema_invalid_criteria_artifact(tmp_path) -> None:
    record = copy.deepcopy(_criteria_dict())
    record["candidates"] = ["not-empty"]

    output_path = tmp_path / "criteria.json"
    with pytest.raises(m.ExternalTargetCriteriaInvalidError):
        m.write_external_target_criteria(record, output_path=output_path)
    assert not output_path.exists()


def test_an_interrupted_write_leaves_the_previous_criteria_intact(tmp_path, monkeypatch) -> None:
    record = _criteria_dict()
    output_path = tmp_path / "criteria.json"
    m.write_external_target_criteria(record, output_path=output_path)
    before = output_path.read_bytes()

    def _boom(*args, **kwargs):
        raise OSError("simulated interruption")

    monkeypatch.setattr(m.os, "replace", _boom)
    with pytest.raises(OSError):
        m.write_external_target_criteria(record, output_path=output_path)

    assert output_path.read_bytes() == before
    assert not output_path.with_name(output_path.name + ".tmp").exists()


def test_the_criteria_artifact_is_reproducible_from_its_named_entry_point(tmp_path) -> None:
    output_path = tmp_path / "criteria.json"
    exit_code = m.main(["--output", str(output_path)])
    assert exit_code == 0

    rebuilt = json.loads(output_path.read_text(encoding="utf-8"))
    committed = _criteria_dict()
    for key in committed:
        if key in _REPRODUCIBILITY_EXCLUDED_KEYS:
            continue
        assert rebuilt[key] == committed[key], key


def test_two_criteria_builds_are_identical() -> None:
    first = m.build_external_target_criteria(repository_root=REPO_ROOT)
    second = m.build_external_target_criteria(repository_root=REPO_ROOT)
    for key in first:
        if key in _REPRODUCIBILITY_EXCLUDED_KEYS:
            continue
        assert first[key] == second[key], key

