"""Discovery-perturbation guard for `hayes_verify.demo0_report` (Phase 19 plan 19-01 Task 2,
D19-38, T-19-05), plus plan 19-05 Task 2's full report tests: both D19-04 checks with their RED
controls, the round trip, the artifact inventory, citation confinement, and the five OUT-02 edges.

Copies `tests/test_demo0_external_target_criteria.py::
test_the_criteria_module_does_not_perturb_phase_fifteen_component_discovery`'s body exactly (the
discovery-token hazard precedent, 17-RESEARCH.md Pitfall 2).

Every mutation below is made on a copy under `tmp_path`, or on an in-memory string/dict derived
from a committed file -- never on a committed file itself. `_repository_fixture` builds the
`tmp_path` repository copy `generated/demo/*.json`, `docs/demo/DEMO_0_REPORT_NARRATIVE.json` and
the spec file share; nothing else is copied in.
"""

from __future__ import annotations

import json
import os
import re
import shutil
from pathlib import Path

import pytest

from hayes_verify import demo0_component_discovery, demo0_report

REPO_ROOT = Path(__file__).resolve().parents[1]
AUTHORITY_RECORD_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_authority_record.json"
SPEC_FILENAME = "DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md"


def _authority_record_dict() -> dict:
    return json.loads(AUTHORITY_RECORD_PATH.read_text(encoding="utf-8"))


def test_the_report_module_does_not_perturb_phase_fifteen_component_discovery() -> None:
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


# -------------------------------------------------------------------------------------------
# Plan 19-05 Task 2 -- shared fixtures.
# -------------------------------------------------------------------------------------------


def _repository_fixture(tmp_path: Path) -> Path:
    """A `tmp_path` repository copy of every `generated/demo/*.json` input, the narrative
    source, and the spec file -- nothing else. Mutations for the RED controls below are always
    made on this copy, never on a committed file."""
    repo_root = tmp_path / "repo"
    demo_dir = repo_root / "generated" / "demo"
    demo_dir.mkdir(parents=True)
    for path in (REPO_ROOT / "generated" / "demo").glob("*.json"):
        shutil.copy2(path, demo_dir / path.name)

    docs_dir = repo_root / "docs" / "demo"
    docs_dir.mkdir(parents=True)
    shutil.copy2(
        REPO_ROOT / "docs" / "demo" / "DEMO_0_REPORT_NARRATIVE.json",
        docs_dir / "DEMO_0_REPORT_NARRATIVE.json",
    )
    shutil.copy2(REPO_ROOT / SPEC_FILENAME, repo_root / SPEC_FILENAME)
    return repo_root


def _committed_report_text() -> str:
    return demo0_report.REPORT_PATH.read_text(encoding="utf-8")


def _committed_summary() -> dict:
    return json.loads(demo0_report.DEFAULT_SUMMARY_PATH.read_text(encoding="utf-8"))


def _committed_matrix() -> dict:
    matrix_path = REPO_ROOT / "generated" / "demo" / "demo_0_control_support_matrix.json"
    return json.loads(matrix_path.read_text(encoding="utf-8"))


def _narrative_dict() -> dict:
    return json.loads(demo0_report.NARRATIVE_PATH.read_text(encoding="utf-8"))


def _write_narrative(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "narrative.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def _section(text: str, start_heading: str, end_heading: str | None) -> str:
    after = text.split(start_heading, 1)[1]
    return after.split(end_heading, 1)[0] if end_heading is not None else after


# -------------------------------------------------------------------------------------------
# Section structure.
# -------------------------------------------------------------------------------------------


def test_the_report_carries_the_fifteen_section_thirteen_sections_in_spec_order() -> None:
    spec_text = demo0_report.SPEC_PATH.read_text(encoding="utf-8")
    titles = demo0_report.parse_report_section_titles(spec_text)
    assert len(titles) == 15
    assert [ordinal for ordinal, _ in titles] == list(range(1, 16))

    text = _committed_report_text()
    headings = re.findall(r"^## (\d+)\. ", text, re.MULTILINE)
    assert headings == [str(number) for number in range(1, 16)]


# -------------------------------------------------------------------------------------------
# D19-04 check 1 -- a printed claim resolves to its cited source; stale value and changed
# artifact are each observed RED.
# -------------------------------------------------------------------------------------------


def test_every_report_claim_resolves_to_its_printed_value() -> None:
    text = _committed_report_text()
    assert demo0_report.claim_mismatches(text, repository_root=REPO_ROOT) == []


def test_a_stale_claim_value_is_detected() -> None:
    """RED, observed before being trusted -- see 19-RED-OBSERVATIONS.md, 'Plan 19-05 Task 2'."""
    text = _committed_report_text()
    matches = list(demo0_report.CLAIM_PATTERN.finditer(text))
    target = next(match for match in matches if match.group(1) == "0")
    start, end = target.span(1)
    mutated = text[:start] + "1" + text[end:]
    mismatches = demo0_report.claim_mismatches(mutated, repository_root=REPO_ROOT)
    assert len(mismatches) == 1, mismatches
    assert "printed 1 resolved 0" in mismatches[0]


def test_a_changed_artifact_without_regeneration_is_detected(tmp_path: Path) -> None:
    """RED, observed before being trusted -- see 19-RED-OBSERVATIONS.md, 'Plan 19-05 Task 2'."""
    repo_root = _repository_fixture(tmp_path)
    summary_path = repo_root / "generated" / "demo" / "demo_0_summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    summary["machine_ready_count"] = summary["machine_ready_count"] + 1
    summary_path.write_text(json.dumps(summary), encoding="utf-8")

    mismatches = demo0_report.claim_mismatches(_committed_report_text(), repository_root=repo_root)
    assert any("machine_ready_count" in mismatch for mismatch in mismatches), mismatches


# -------------------------------------------------------------------------------------------
# D19-04 check 2 -- no digit outside a generated region; a narrative digit and an
# immediately-adjacent digit are each observed RED / caught.
# -------------------------------------------------------------------------------------------


def test_no_digit_appears_outside_a_generated_region() -> None:
    text = _committed_report_text()
    outside = demo0_report.text_outside_generated_regions(text)
    assert not re.search(r"\d", outside)


def test_a_digit_in_a_narrative_region_is_detected() -> None:
    """RED, observed before being trusted -- see 19-RED-OBSERVATIONS.md, 'Plan 19-05 Task 2'."""
    text = _committed_report_text()
    marker = f"{demo0_report.NARRATIVE_BEGIN_PREFIX}current-architecture -->\n"
    index = text.index(marker) + len(marker)
    mutated = text[:index] + "7" + text[index:]
    outside = demo0_report.text_outside_generated_regions(mutated)
    assert re.search(r"\d", outside)


def test_a_digit_immediately_after_a_generated_region_end_is_detected() -> None:
    """Edge: adjacency -- a digit placed in the character immediately following a
    `generated:end` marker is still detected."""
    text = _committed_report_text()
    index = text.index(demo0_report.GENERATED_END) + len(demo0_report.GENERATED_END)
    mutated = text[:index] + "9" + text[index:]
    outside = demo0_report.text_outside_generated_regions(mutated)
    assert re.search(r"\d", outside)


# -------------------------------------------------------------------------------------------
# Round trip.
# -------------------------------------------------------------------------------------------


def test_the_committed_report_is_a_fresh_build_byte_for_byte() -> None:
    fresh = demo0_report.build_report(
        repository_root=REPO_ROOT,
        summary_path=demo0_report.DEFAULT_SUMMARY_PATH,
        narrative_path=demo0_report.NARRATIVE_PATH,
    )
    assert fresh.encode("utf-8") == demo0_report.REPORT_PATH.read_bytes()


def test_the_report_bytes_are_utf8_with_lf_and_one_trailing_newline() -> None:
    """Edge: encoding."""
    raw = demo0_report.REPORT_PATH.read_bytes()
    raw.decode("utf-8")
    assert b"\r" not in raw
    assert raw.endswith(b"\n")
    assert not raw.endswith(b"\n\n")


# -------------------------------------------------------------------------------------------
# Empty-list / empty-block edges.
# -------------------------------------------------------------------------------------------


def test_an_empty_list_claim_resolves_and_renders_as_the_empty_list() -> None:
    """Edge: empty."""
    text = _committed_report_text()
    all_claims = demo0_report.extract_claims(text)
    empty_claims = [claim for claim in all_claims if claim["printed"] == "[]"]
    assert empty_claims
    for claim in empty_claims:
        resolved = demo0_report.resolve_citation(claim["citation"], repository_root=REPO_ROOT)
        assert resolved == []
        assert demo0_report.render_claim_value(resolved) == "[]"


def test_an_empty_narrative_block_is_refused(tmp_path: Path) -> None:
    """Edge: empty."""
    data = _narrative_dict()
    data["blocks"]["current-architecture"] = "   "
    path = _write_narrative(tmp_path, data)
    with pytest.raises(demo0_report.Demo0ReportRefusedError):
        demo0_report.load_narrative(path)


# -------------------------------------------------------------------------------------------
# Ordering edge.
# -------------------------------------------------------------------------------------------


def test_sections_and_table_rows_follow_their_source_order() -> None:
    """Edge: ordering -- each of the two per-state tables in section 6 is independently ascending
    by control ID (the tables themselves follow the fixed UNSUPPORTED-then-AUTHORITY_GAP order
    the action text declares, not a single global ascending run across both)."""
    section_6 = _section(_committed_report_text(), "## 6. ", "## 7. ")
    unsupported_table = _section(section_6, "#### UNSUPPORTED", "#### AUTHORITY_GAP")
    authority_gap_table = _section(section_6, "#### AUTHORITY_GAP", None)
    for table_text in (unsupported_table, authority_gap_table):
        control_ids = re.findall(r"EMS-CTRL-\d{3}", table_text)
        assert control_ids
        assert control_ids == sorted(control_ids)


# -------------------------------------------------------------------------------------------
# Concurrency edge.
# -------------------------------------------------------------------------------------------


def test_an_interrupted_write_leaves_the_previous_report_bytes_intact(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Edge: concurrency."""
    output_path = tmp_path / "report.md"
    output_path.write_text("previous bytes", encoding="utf-8")

    def _boom(*_args: object, **_kwargs: object) -> None:
        raise OSError("simulated os.replace failure")

    monkeypatch.setattr(demo0_report.os, "replace", _boom)
    with pytest.raises(OSError):
        demo0_report.write_report("new text", output_path=output_path)

    assert output_path.read_text(encoding="utf-8") == "previous bytes"
    assert not output_path.with_name(output_path.name + ".tmp").exists()


# -------------------------------------------------------------------------------------------
# Narrative source refusals.
# -------------------------------------------------------------------------------------------


@pytest.mark.parametrize("case", ["digit", "ruling_vocabulary", "unknown_slug", "missing_slug"])
def test_the_narrative_source_refuses_a_digit_or_ruling_vocabulary_or_an_unknown_or_missing_slug(
    tmp_path: Path, case: str
) -> None:
    data = _narrative_dict()
    if case == "digit":
        data["blocks"]["current-architecture"] += " has 7 items"
    elif case == "ruling_vocabulary":
        data["blocks"]["current-architecture"] = "This has been approved for use."
    elif case == "unknown_slug":
        data["blocks"]["an-unknown-slug"] = data["blocks"].pop("current-architecture")
    elif case == "missing_slug":
        del data["blocks"]["current-architecture"]
    path = _write_narrative(tmp_path, data)
    with pytest.raises(demo0_report.Demo0ReportRefusedError):
        demo0_report.load_narrative(path)


# -------------------------------------------------------------------------------------------
# Citation confinement.
# -------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "citation",
    [
        "docs/demo/x.json#/a",
        "generated/demo/../../pyproject.toml#/a",
        "generated/other/x.json#/a",
        pytest.param(
            "generated/demo/..\\..\\schemas\\demo0_summary.schema.json#/title",
            id="backslash-traversal",
        ),
        pytest.param(
            "generated/demo/..\\..\\schemas/demo0_summary.schema.json#/title",
            id="mixed-separator-traversal",
        ),
        pytest.param(
            "generated/demo/sub\\..\\..\\..\\schemas/demo0_summary.schema.json#/title",
            id="mixed-separator-subdirectory-traversal",
        ),
        pytest.param(
            "generated/demo/.\\demo_0_summary.json#/DEMO_0_STATUS",
            id="backslash-inside-citable-dir",
        ),
        pytest.param(
            "#/DEMO_0_STATUS",
            id="empty-path-half",
        ),
    ],
)
def test_a_citation_outside_the_citable_directory_is_refused(citation: str) -> None:
    with pytest.raises(
        demo0_report.Demo0ReportRefusedError, match=demo0_report.CITATION_OUTSIDE_CITABLE_DIR
    ):
        demo0_report.resolve_citation(citation, repository_root=REPO_ROOT)


def test_a_citation_resolving_through_a_link_outside_the_citable_directory_is_refused(
    tmp_path: Path,
) -> None:
    """CR-01's belt-and-suspenders against any other separator or symlink trick -- the planner
    measured today's resolver reading straight through a directory junction under
    generated/demo/. generated/demo-sibling's name extends generated/demo's own, so a
    string-prefix confinement would wrongly admit it; this test asserts Path.resolve().parents
    membership catches it instead."""
    inside_dir = tmp_path / "generated" / "demo"
    inside_dir.mkdir(parents=True)
    (inside_dir / "inside.json").write_bytes(json.dumps({"a": "inside-value"}).encode("utf-8"))

    sibling_dir = tmp_path / "generated" / "demo-sibling"
    sibling_dir.mkdir(parents=True)
    outside_path = sibling_dir / "outside.json"
    outside_path.write_bytes(json.dumps({"a": "outside-value"}).encode("utf-8"))

    link = inside_dir / "link"
    junction_error: Exception | None = None
    symlink_error: Exception | None = None
    link_kind = "junction"
    try:
        import _winapi

        _winapi.CreateJunction(str(sibling_dir), str(link))
    except Exception as exc:  # noqa: BLE001 -- fallback attempted below, both errors reported
        junction_error = exc
        link_kind = "symlink"
        try:
            os.symlink(sibling_dir, link, target_is_directory=True)
        except OSError as exc2:
            symlink_error = exc2

    if junction_error is not None and symlink_error is not None:
        pytest.fail(
            f"could not create a directory link: junction failed with {junction_error!r}, "
            f"symlink failed with {symlink_error!r}"
        )

    try:
        resolved = demo0_report.resolve_citation(
            "generated/demo/inside.json#/a", repository_root=tmp_path
        )
        assert resolved == "inside-value"

        with pytest.raises(
            demo0_report.Demo0ReportRefusedError,
            match=demo0_report.CITATION_OUTSIDE_CITABLE_DIR,
        ):
            demo0_report.resolve_citation(
                "generated/demo/link/outside.json#/a", repository_root=tmp_path
            )
    finally:
        if link_kind == "symlink":
            os.unlink(link)
        else:
            os.rmdir(link)

    assert outside_path.is_file()


# -------------------------------------------------------------------------------------------
# Artifact inventory (OUT-01).
# -------------------------------------------------------------------------------------------


def test_the_artifact_inventory_lists_every_generated_demo_file_exactly() -> None:
    spec_text = demo0_report.SPEC_PATH.read_text(encoding="utf-8")
    spec_output_paths = demo0_report.parse_spec_output_paths(spec_text)
    rows = demo0_report._build_artifact_inventory_rows(
        repository_root=REPO_ROOT, spec_output_paths=spec_output_paths
    )
    on_disk = sorted((REPO_ROOT / "generated" / "demo").glob("*.json"))
    assert len(rows) == len(on_disk) == len(demo0_report.ARTIFACT_INVENTORY)
    assert {row[0] for row in rows} == {f"generated/demo/{path.name}" for path in on_disk}


def test_an_undeclared_or_absent_generated_file_is_refused(tmp_path: Path) -> None:
    repo_root = _repository_fixture(tmp_path)
    spec_text = demo0_report.SPEC_PATH.read_text(encoding="utf-8")
    spec_output_paths = demo0_report.parse_spec_output_paths(spec_text)

    extra_path = repo_root / "generated" / "demo" / "extra.json"
    extra_path.write_text("{}", encoding="utf-8")
    undeclared = demo0_report.ARTIFACT_INVENTORY_UNDECLARED
    with pytest.raises(demo0_report.Demo0ReportRefusedError, match=undeclared):
        demo0_report._build_artifact_inventory_rows(
            repository_root=repo_root, spec_output_paths=spec_output_paths
        )
    extra_path.unlink()

    declared_path = repo_root / "generated" / "demo" / "demo_0_summary.json"
    declared_path.unlink()
    absent = demo0_report.ARTIFACT_INVENTORY_ABSENT
    with pytest.raises(demo0_report.Demo0ReportRefusedError, match=absent):
        demo0_report._build_artifact_inventory_rows(
            repository_root=repo_root, spec_output_paths=spec_output_paths
        )


def test_the_spec_named_statuses_come_from_the_parsed_output_list() -> None:
    spec_text = demo0_report.SPEC_PATH.read_text(encoding="utf-8")
    spec_output_paths = demo0_report.parse_spec_output_paths(spec_text)
    json_paths = {path for path in spec_output_paths if path.endswith(".json")}
    assert len(json_paths) == 4

    rows = demo0_report._build_artifact_inventory_rows(
        repository_root=REPO_ROOT, spec_output_paths=spec_output_paths
    )
    spec_named = {row[0] for row in rows if row[1] == "SPEC_NAMED"}
    assert spec_named == json_paths


# -------------------------------------------------------------------------------------------
# Section-content assertions.
# -------------------------------------------------------------------------------------------


def test_the_recommended_profile_section_names_no_control() -> None:
    section_13 = _section(_committed_report_text(), "## 13. ", "## 14. ")
    assert re.findall(r"EMS-CTRL-\d{3}", section_13) == []


def test_the_human_review_section_is_cross_cutting_and_names_the_differing_control() -> None:
    # (D19-33/D19-35: shortened from the plan's own longer name -- "states_the_list_" removed --
    # because the full name's minimal `def <name>():` form already exceeds the line-length gate's
    # 100-column limit and this test is not cited by literal name anywhere in the phase's threat
    # register or SUMMARY coverage block, unlike the sibling tests this file also carries.)
    section_7 = _section(_committed_report_text(), "## 7. ", "## 8. ")
    assert "cross-cutting" in section_7
    summary = _committed_summary()
    figures = summary["reconciliation_evidence"]["derived_figures"]
    for control_id in figures["human_review_difference_control_ids"]:
        assert control_id in section_7


def test_the_partial_unsupported_section_carries_the_two_counted_tables() -> None:
    section_6 = _section(_committed_report_text(), "## 6. ", "## 7. ")
    assert "#### UNSUPPORTED" in section_6
    assert "#### AUTHORITY_GAP" in section_6
    counts = _committed_matrix()["derived_counts"]["machine_support_state_counts"]
    assert f"**{counts['UNSUPPORTED']}**" in section_6
    assert f"**{counts['AUTHORITY_GAP']}**" in section_6


def test_the_blockers_section_carries_the_terminal_reason_and_every_counter() -> None:
    section_14 = _section(_committed_report_text(), "## 14. ", "## 15. ")
    summary = _committed_summary()
    assert summary["BLOCKING_REASON"] in section_14
    for entry in summary["reconciliation_evidence"]["counter_evidence"]:
        assert entry["counter"] in section_14


def test_the_gate_section_shows_reached_not_performed_and_the_prepared_label() -> None:
    section_15 = _section(_committed_report_text(), "## 15. ", None)
    assert "REACHED_NOT_PERFORMED" in section_15
    label = _committed_summary()["next_gate_record"]["RECOMMENDATION_PREPARED"]["label"]
    assert label in section_15
