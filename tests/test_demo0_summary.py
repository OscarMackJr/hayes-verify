"""Discovery-perturbation and import-closure guards for `hayes_verify.demo0_summary` (Phase 19
plan 19-01 Task 2, D19-38, T-19-05, T-19-07), plus the partition/control-ID integrity, provenance
and AUTH-01 tests plan 19-03 adds (D19-19, D19-20, D19-28, D19-30..D19-35).

`test_the_summary_module_does_not_perturb_phase_fifteen_component_discovery` copies
`tests/test_demo0_external_target_criteria.py::
test_the_criteria_module_does_not_perturb_phase_fifteen_component_discovery`'s body exactly (the
discovery-token hazard precedent, 17-RESEARCH.md Pitfall 2): a new `demo0_*` module's own source
text can silently reclassify an AUTH-04 component if it happens to name one of Phase 15's
discovery signatures.
"""

from __future__ import annotations

import ast
import copy
import hashlib
import inspect
import json
import re
import shutil
from pathlib import Path

import pytest

from hayes_verify import demo0_component_discovery
from hayes_verify import demo0_report as report_module
from hayes_verify import demo0_summary as m
from hayes_verify.demo0_control_support_matrix import (
    AUTHORITY_GAP,
    MACHINE_READY,
    UNSUPPORTED,
)
from hayes_verify.demo0_population_gate import EXPECTED_CONTROL_IDS
from hayes_verify.demo0_runtime_gap_matrix import GAP_STATUSES

REPO_ROOT = Path(__file__).resolve().parents[1]
GENERATED_DEMO_DIR = REPO_ROOT / "generated" / "demo"
EMS_REPOSITORY_ROOT = REPO_ROOT.parent / "ems"
AUTHORITY_RECORD_PATH = GENERATED_DEMO_DIR / "demo_0_authority_record.json"
MATRIX_PATH = GENERATED_DEMO_DIR / "demo_0_control_support_matrix.json"

# D17-16/D19 precedent: the network-capable modules no Phase 19 module may import directly. The
# only sanctioned `subprocess` route in this project is `hayes_verify.demo0_git_reader`.
_FORBIDDEN_DIRECT_IMPORTS = frozenset({"subprocess", "socket", "urllib", "http", "requests"})

# States with no matching row today, per 19-CONTEXT.md's measurement -- their mapping entries
# still exist under the total mapping (D19-32a).
_ZERO_ROW_STATES = (
    "EVALUATOR_GAP",
    "COLLECTOR_GAP",
    "RUNTIME_ROUTE_GAP",
    "DETECTOR_QUALITY_GAP",
    "PARTIAL",
    "MACHINE_READY",
)

_INPUT_FILENAMES = (
    "demo_0_authority_record.json",
    "demo_0_control_support_matrix.json",
    "demo_0_execution_path_reconciliation.json",
    "demo_0_external_target_criteria.json",
    "demo_0_evaluator_code_manifest.json",
    "demo_0_component_reuse_matrix.json",
    "demo_0_runtime_gap_matrix.json",
)

_SECTION_THIRTEEN_KEYS = (
    "demo_profile_status",
    "ems_commit",
    "hayes_verify_commit",
    "control_population",
    "machine_ready_count",
    "demo_eligible_count",
    "demo_eligible_control_ids",
    "human_review_control_ids",
    "unsupported_for_demo",
    "reusable_aa4_components",
    "runtime_gaps_to_close",
    "generic_cli_demo_ready",
    "external_target_class",
    "next_specifications",
)


def _authority_record_dict() -> dict:
    return json.loads(AUTHORITY_RECORD_PATH.read_text(encoding="utf-8"))


def _matrix_rows() -> list[dict]:
    return json.loads(MATRIX_PATH.read_text(encoding="utf-8"))["rows"]


def _committed_summary() -> dict:
    return json.loads(m.DEFAULT_OUTPUT_PATH.read_text(encoding="utf-8"))


def _copy_inputs_to(tmp_path: Path) -> Path:
    for filename in _INPUT_FILENAMES:
        shutil.copy2(GENERATED_DEMO_DIR / filename, tmp_path / filename)
    return tmp_path


def _mutate_matrix_rows(tmp_path: Path, mutate) -> None:
    path = tmp_path / "demo_0_control_support_matrix.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    mutate(data["rows"])
    path.write_text(json.dumps(data), encoding="utf-8")


def test_the_summary_module_does_not_perturb_phase_fifteen_component_discovery() -> None:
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


def _direct_import_names(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module is not None:
            names.add(node.module.split(".")[0])
    return names


def test_the_phase_nineteen_modules_import_no_subprocess_directly() -> None:
    for path in (Path(m.__file__), Path(report_module.__file__)):
        found = _direct_import_names(path) & _FORBIDDEN_DIRECT_IMPORTS
        assert found == set(), (path, found)


# ---------------------------------------------------------------------------------------------
# Plan 19-03 Task 1 -- the partition: a total state mapping, disjoint coverage, a cross-cutting
# human-review list, and control-ID integrity.
# ---------------------------------------------------------------------------------------------


def test_the_state_to_list_mapping_is_total_over_all_nine_states_and_both_eligibility_values() -> (
    None
):
    assert m.partition_mapping_gaps(m.SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY) == []


def test_a_mapping_missing_a_state_is_detected() -> None:
    original = dict(m.SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY)
    mutated = dict(original)
    del mutated[("PARTIAL", False)]
    try:
        gaps = m.partition_mapping_gaps(mutated)
        assert "PARTIAL|False" in gaps

        m.SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY = mutated  # type: ignore[attr-defined]
        with pytest.raises(m.Demo0SummaryInvalidError):
            m.derive_partition_lists(_matrix_rows())
    finally:
        m.SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY = original  # type: ignore[attr-defined]


def test_the_emitted_lists_are_exactly_the_mapping_applied_to_the_rows() -> None:
    rows = _matrix_rows()
    demo_eligible: list[str] = []
    unsupported: list[str] = []
    for row in rows:
        key = (row["machine_support_state"], bool(row["demo_eligible"]))
        target = m.SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY[key]
        if target == "demo_eligible_control_ids":
            demo_eligible.append(row["control_id"])
        elif target == "unsupported_for_demo":
            unsupported.append(row["control_id"])
    demo_eligible.sort()
    unsupported.sort()

    committed = _committed_summary()
    assert committed["demo_eligible_control_ids"] == demo_eligible
    assert committed["unsupported_for_demo"] == unsupported


def test_the_partition_lists_are_disjoint_and_cover_all_controls() -> None:
    committed = _committed_summary()
    demo_eligible = set(committed["demo_eligible_control_ids"])
    unsupported = set(committed["unsupported_for_demo"])
    assert demo_eligible & unsupported == set()
    assert demo_eligible | unsupported == set(EXPECTED_CONTROL_IDS)


def test_a_duplicated_control_id_across_partition_lists_is_detected() -> None:
    lists = {
        "demo_eligible_control_ids": ["EMS-CTRL-001"],
        "unsupported_for_demo": ["EMS-CTRL-001", "EMS-CTRL-002"],
        "human_review_control_ids": [],
    }
    problems = m.partition_integrity(lists, expected_ids=EXPECTED_CONTROL_IDS)
    assert any("overlap" in problem for problem in problems)


def test_the_human_review_list_is_a_subset_and_may_overlap_the_unsupported_list() -> None:
    committed = _committed_summary()
    human_review = set(committed["human_review_control_ids"])
    unsupported = set(committed["unsupported_for_demo"])
    assert human_review <= set(EXPECTED_CONTROL_IDS)
    assert "EMS-CTRL-001" in human_review
    assert "EMS-CTRL-001" in unsupported


def test_human_review_ids_come_from_the_section_twelve_field() -> None:
    rows = _matrix_rows()
    expected = sorted(
        row["control_id"]
        for row in rows
        if row["requires_human_review"] == m.HUMAN_REVIEW_REQUIRED
    )
    assert m.derive_human_review_control_ids(rows) == expected


def test_the_machine_support_human_review_projection_is_its_own_key() -> None:
    rows = [copy.deepcopy(row) for row in _matrix_rows()]
    target_id = m.derive_machine_support_human_review_control_ids(rows)[0]
    before_human_review = m.derive_human_review_control_ids(rows)

    for row in rows:
        if row["control_id"] == target_id:
            row["machine_support_state"] = UNSUPPORTED
            break

    after_human_review = m.derive_human_review_control_ids(rows)
    after_machine_support = m.derive_machine_support_human_review_control_ids(rows)

    assert after_human_review == before_human_review
    assert target_id not in after_machine_support


def test_a_machine_ready_row_that_is_not_eligible_lands_in_unsupported_for_demo() -> None:
    rows = [copy.deepcopy(_matrix_rows()[0])]
    rows[0]["machine_support_state"] = MACHINE_READY
    rows[0]["demo_eligible"] = False
    result = m.derive_partition_lists(rows)
    assert rows[0]["control_id"] in result["unsupported_for_demo"]


def test_an_eligible_row_that_is_not_machine_ready_is_refused_as_a_contradiction() -> None:
    rows = [copy.deepcopy(_matrix_rows()[0])]
    rows[0]["machine_support_state"] = AUTHORITY_GAP
    rows[0]["demo_eligible"] = True
    with pytest.raises(m.Demo0SummaryRefusedError):
        m.derive_partition_lists(rows)


def test_an_empty_state_bucket_still_has_a_mapping_entry() -> None:
    for state in _ZERO_ROW_STATES:
        assert (state, True) in m.SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY
        assert (state, False) in m.SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY


def test_an_unknown_control_id_is_refused(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    _copy_inputs_to(tmp_path)

    def _inject_unknown(rows: list[dict]) -> None:
        extra = copy.deepcopy(rows[0])
        extra["control_id"] = "EMS-CTRL-081"
        rows.append(extra)

    _mutate_matrix_rows(tmp_path, _inject_unknown)
    output_path = tmp_path / "demo_0_summary.json"
    exit_code = m.main(["--inputs-dir", str(tmp_path), "--output", str(output_path)])
    captured = capsys.readouterr()

    assert exit_code == m.EXIT_SUMMARY_REFUSED
    assert m.CONTROL_ID_UNKNOWN in captured.err
    assert not output_path.exists()


def test_a_dropped_control_id_is_refused(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    _copy_inputs_to(tmp_path)
    _mutate_matrix_rows(tmp_path, lambda rows: rows.pop(0))
    output_path = tmp_path / "demo_0_summary.json"
    exit_code = m.main(["--inputs-dir", str(tmp_path), "--output", str(output_path)])
    captured = capsys.readouterr()

    assert exit_code == m.EXIT_SUMMARY_REFUSED
    assert m.CONTROL_ID_NOT_COVERED in captured.err
    assert not output_path.exists()


def test_a_duplicated_row_control_id_is_refused(
    tmp_path: Path, capsys: pytest.CaptureFixture
) -> None:
    _copy_inputs_to(tmp_path)
    _mutate_matrix_rows(tmp_path, lambda rows: rows.append(copy.deepcopy(rows[0])))
    output_path = tmp_path / "demo_0_summary.json"
    exit_code = m.main(["--inputs-dir", str(tmp_path), "--output", str(output_path)])
    captured = capsys.readouterr()

    assert exit_code == m.EXIT_SUMMARY_REFUSED
    assert m.CONTROL_ID_DUPLICATED in captured.err
    assert not output_path.exists()


def test_the_reusable_components_filter_is_exactly_the_ruled_pair() -> None:
    assert m.REUSABLE_AA4_CLASSIFICATIONS == frozenset({"REUSE_AS_IS", "GENERALIZE"})
    components = [
        {"spec_item": 1, "spec_phrase": "a", "classification": "REUSE_AS_IS"},
        {"spec_item": 2, "spec_phrase": "b", "classification": "GENERALIZE"},
        {"spec_item": 3, "spec_phrase": "c", "classification": "REFERENCE_PATTERN_ONLY"},
        {"spec_item": 4, "spec_phrase": "d", "classification": "BLOCKED_PENDING_AUTHORITY"},
        {"spec_item": 5, "spec_phrase": "e", "classification": "SUPERSEDED"},
        {"spec_item": 6, "spec_phrase": "f", "classification": "NOT_RELEVANT_TO_DEMO"},
    ]
    result = m.derive_reusable_aa4_components(components)
    assert [item["spec_item"] for item in result] == [1, 2]


def test_runtime_gaps_to_close_follow_a_disposition_total_over_the_four_statuses() -> None:
    assert set(m.RUNTIME_GAP_STATUS_TO_CLOSE) == set(GAP_STATUSES)
    assert m.RUNTIME_GAP_STATUS_TO_CLOSE["UNRESOLVED"] is True
    assert m.RUNTIME_GAP_STATUS_TO_CLOSE["PARTIALLY_RESOLVED"] is True
    assert m.RUNTIME_GAP_STATUS_TO_CLOSE["RESOLVED"] is False
    assert m.RUNTIME_GAP_STATUS_TO_CLOSE["SUPERSEDED"] is False

    gaps = [
        {"gap_number": 1, "phrase": "a", "status": "RESOLVED"},
        {"gap_number": 2, "phrase": "b", "status": "PARTIALLY_RESOLVED"},
        {"gap_number": 3, "phrase": "c", "status": "UNRESOLVED"},
        {"gap_number": 4, "phrase": "d", "status": "SUPERSEDED"},
    ]
    result = m.derive_runtime_gaps_to_close(gaps)
    assert [item["gap_number"] for item in result] == [2, 3]

    with pytest.raises(m.Demo0SummaryInvalidError):
        m.derive_runtime_gaps_to_close([{"gap_number": 5, "phrase": "e", "status": "MYSTERY"}])


# ---------------------------------------------------------------------------------------------
# Plan 19-03 Task 2 -- per-key provenance, derived figures, and the AUTH-01 re-measurement.
# ---------------------------------------------------------------------------------------------


def _provenance_mismatches(summary: dict) -> list[str]:
    return m.provenance_mismatches(
        summary,
        inputs_dir=GENERATED_DEMO_DIR,
        hayes_repository_root=REPO_ROOT,
        ems_repository_root=EMS_REPOSITORY_ROOT,
    )


def test_every_top_level_key_has_exactly_one_provenance_entry() -> None:
    committed = _committed_summary()
    top_level_keys = set(committed) - m.PROVENANCE_EXEMPT_KEYS
    provenance_keys = [entry["key"] for entry in m.KEY_PROVENANCE_SOURCES]
    assert len(provenance_keys) == len(set(provenance_keys))

    non_figure_keys = {key for key in provenance_keys if not key.startswith("derived_figures.")}
    assert non_figure_keys == top_level_keys

    figure_keys = {
        key.split(".", 1)[1] for key in provenance_keys if key.startswith("derived_figures.")
    }
    assert figure_keys == set(committed["reconciliation_evidence"]["derived_figures"])


def test_the_provenance_exemptions_are_exactly_the_declared_three() -> None:
    assert m.PROVENANCE_EXEMPT_KEYS == frozenset(
        {"schema_version", "next_gate_record", "reconciliation_evidence"}
    )


def test_every_provenance_entry_resolves_to_the_emitted_value() -> None:
    assert _provenance_mismatches(_committed_summary()) == []


def test_a_stale_provenance_value_is_detected() -> None:
    committed = _committed_summary()
    assert _provenance_mismatches(committed) == []

    stale = copy.deepcopy(committed)
    stale["machine_ready_count"] = stale["machine_ready_count"] + 1
    assert "machine_ready_count" in _provenance_mismatches(stale)


def _find_summary_dict_assignment(tree: ast.Module) -> ast.Dict:
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id == "summary"
            and isinstance(node.value, ast.Dict)
        ):
            return node.value
    raise AssertionError("no `summary: dict = {...}` assignment found")


def _section_thirteen_literal_keys(source_text: str) -> list[str]:
    tree = ast.parse(source_text)
    summary_dict = _find_summary_dict_assignment(tree)
    violations: list[str] = []
    for key_node, value_node in zip(summary_dict.keys, summary_dict.values):
        if not (isinstance(key_node, ast.Constant) and isinstance(key_node.value, str)):
            continue
        key = key_node.value
        if key not in _SECTION_THIRTEEN_KEYS:
            continue
        if isinstance(value_node, (ast.Constant, ast.List, ast.Dict)):
            violations.append(key)
    return violations


def test_no_section_thirteen_key_resolves_to_a_literal_in_the_builder() -> None:
    source = inspect.getsource(m.build_summary)
    assert _section_thirteen_literal_keys(source) == []


def test_the_literal_detector_flags_a_literal_section_thirteen_value() -> None:
    synthetic_source = (
        "def build_summary():\n"
        "    summary: dict = {\n"
        '        "demo_profile_status": terminal["DEMO_0_STATUS"],\n'
        '        "machine_ready_count": 0,\n'
        "    }\n"
        "    return summary\n"
    )
    assert _section_thirteen_literal_keys(synthetic_source) == ["machine_ready_count"]


def test_input_digests_match_the_committed_input_bytes() -> None:
    committed = _committed_summary()
    for entry in committed["reconciliation_evidence"]["input_digests"]:
        path = REPO_ROOT / entry["path"]
        data = path.read_bytes()
        assert entry["sha256"] == hashlib.sha256(data).hexdigest()
        assert entry["size_bytes"] == len(data)


def test_the_ems_identity_is_resolved_live_and_compared_with_the_phase_fifteen_record() -> None:
    build_time = {
        "commit": "a" * 40,
        "branch": "b",
        "latest_tag": "t",
        "dirty_path_count_raw": 5,
        "dirty_path_count_filtered": 3,
    }
    phase_fifteen = {
        "resolved_commit": "a" * 40,
        "branch": "b",
        "latest_tag": "t",
        "dirty_path_count_raw": 5,
        "dirty_path_count_filtered": 3,
    }
    comparison = m.ems_identity_comparison(build_time, phase_fifteen)
    assert all(not entry["diverged"] for entry in comparison.values())


def test_an_equal_dirty_path_count_is_not_flagged_and_one_either_side_is() -> None:
    build_time = {"dirty_path_count_raw": 5}
    equal = m.ems_identity_comparison(build_time, {"dirty_path_count_raw": 5})
    assert equal["dirty_path_count_raw"]["diverged"] is False

    plus_one = m.ems_identity_comparison(build_time, {"dirty_path_count_raw": 4})
    assert plus_one["dirty_path_count_raw"]["diverged"] is True

    minus_one = m.ems_identity_comparison(build_time, {"dirty_path_count_raw": 6})
    assert minus_one["dirty_path_count_raw"]["diverged"] is True


def test_commit_identities_compare_as_exact_forty_hex_strings() -> None:
    full = "a" * 40
    prefix = "a" * 39
    upper = "A" * 40

    same = m.ems_identity_comparison({"commit": full}, {"resolved_commit": full})
    assert same["commit"]["diverged"] is False

    prefix_case = m.ems_identity_comparison({"commit": full}, {"resolved_commit": prefix})
    assert prefix_case["commit"]["diverged"] is True

    upper_case = m.ems_identity_comparison({"commit": upper}, {"resolved_commit": full})
    assert upper_case["commit"]["diverged"] is True


def test_divergence_is_flagged_and_never_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _copy_inputs_to(tmp_path)
    original = m.measure_repository_identities

    def _patched(*, hayes_repository_root: Path, ems_repository_root: Path) -> dict:
        identities = original(
            hayes_repository_root=hayes_repository_root, ems_repository_root=ems_repository_root
        )
        identities["ems"] = dict(identities["ems"])
        identities["ems"]["branch"] = "a-different-branch"
        return identities

    monkeypatch.setattr(m, "measure_repository_identities", _patched)
    output_path = tmp_path / "demo_0_summary.json"
    exit_code = m.main(["--inputs-dir", str(tmp_path), "--output", str(output_path)])
    assert exit_code == 0

    built = json.loads(output_path.read_text(encoding="utf-8"))
    comparison = built["reconciliation_evidence"]["ems_identity"]["comparison"]
    assert comparison["branch"]["diverged"] is True


def test_an_unresolvable_ems_repository_is_refused(
    tmp_path: Path, capsys: pytest.CaptureFixture
) -> None:
    _copy_inputs_to(tmp_path)
    not_a_repo = tmp_path / "not-a-repo"
    not_a_repo.mkdir()
    output_path = tmp_path / "demo_0_summary.json"
    exit_code = m.main(
        [
            "--inputs-dir",
            str(tmp_path),
            "--output",
            str(output_path),
            "--ems-repository-root",
            str(not_a_repo),
        ]
    )
    captured = capsys.readouterr()

    assert exit_code == m.EXIT_SUMMARY_REFUSED
    assert m.EMS_REPOSITORY_UNRESOLVED in captured.err
    assert not output_path.exists()


_COMMIT_LOOKALIKE_PATTERN = re.compile(r"^[0-9a-f]{40}$")


def test_the_ems_pin_is_imported_not_retyped() -> None:
    tree = ast.parse(Path(m.__file__).read_text(encoding="utf-8"))
    hits = [
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and _COMMIT_LOOKALIKE_PATTERN.match(node.value)
    ]
    assert hits == []
