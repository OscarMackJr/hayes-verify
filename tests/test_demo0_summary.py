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
import subprocess
from pathlib import Path

import pytest
import test_aa4_launcher_purity as purity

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
DECISIONS_PATH = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "19-outputs-tooling-guarantees-the-terminal-gate"
    / "19-RECONCILIATION-DECISIONS.md"
)

# D19-10 (plan 19-04): the sanctioned subprocess readers for the walk route
# (`walk-with-phase-seven-private-helper`) -- the only two modules Phase 19 code may reach
# `subprocess` through.
SANCTIONED_SUBPROCESS_READERS = frozenset(
    {"hayes_verify.demo0_git_reader", "hayes_verify.stream_git_object_provider"}
)
_NETWORK_MODULES = frozenset({"socket", "urllib", "http", "requests", "ssl"})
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


# ---------------------------------------------------------------------------------------------
# Plan 19-04 Task 1 -- the audited counters, the developer's PUSHES/MERGES route, the recorded
# departure, and the reach proof.
# ---------------------------------------------------------------------------------------------


def test_every_rung_one_counter_names_a_defined_test() -> None:
    committed = _committed_summary()
    rung_one = [
        entry
        for entry in committed["reconciliation_evidence"]["counter_evidence"]
        if entry["rung"] == 1
    ]
    assert rung_one, "no rung-1 counter found -- test would be vacuous"
    for entry in rung_one:
        assert entry["enforcing_checks"], entry["counter"]
        for check in entry["enforcing_checks"]:
            file_part, sep, func_name = check.partition("::")
            assert sep, check
            path = REPO_ROOT / file_part
            assert path.is_file(), check
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            top_level_defs = {
                node.name
                for node in tree.body
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            }
            assert func_name in top_level_defs, check


def test_every_rung_two_counter_records_its_commands_and_limitation() -> None:
    committed = _committed_summary()
    rung_two = [
        entry
        for entry in committed["reconciliation_evidence"]["counter_evidence"]
        if entry["rung"] == 2
    ]
    assert rung_two, "no rung-2 counter found -- test would be vacuous"
    for entry in rung_two:
        assert entry["commands"], entry["counter"]
        for command in entry["commands"]:
            assert command["command"], entry["counter"]
            assert command["measured_status"] in ("MATCH", "DIFFERENT"), entry["counter"]
        assert entry["limitation"], entry["counter"]


def test_every_unresolved_counter_carries_a_reason() -> None:
    committed = _committed_summary()
    unresolved = [
        entry
        for entry in committed["reconciliation_evidence"]["counter_evidence"]
        if entry["value"] == "UNRESOLVED"
    ]
    assert unresolved, "no UNRESOLVED counter found -- test would be vacuous"
    for entry in unresolved:
        assert entry["rung"] == 3, entry["counter"]
        assert entry["reason"], entry["counter"]


_PROPOSED_RUNG_PATTERN = re.compile(
    r"rung\s+(\d)\s*,\s*(?:\*\*value\s+(\d+)\*\*|`UNRESOLVED`)", re.IGNORECASE
)
_TASK_THREE_CONDITIONAL_PHRASE = "unless and until Task 3's checkpoint selects"


def _decisions_text() -> str:
    return DECISIONS_PATH.read_text(encoding="utf-8")


def _expected_rungs_from_decision_record() -> dict[str, int]:
    """Derives every counter's expected rung from `19-RECONCILIATION-DECISIONS.md` alone --
    section 1.2's per-counter `**Proposed:**` paragraphs, settled for PUSHES/MERGES by section
    2's developer response. Never reads this plan's SUMMARY, generated output, or any
    executor-written value. Fails, never skips, on any parsing ambiguity."""
    text = _decisions_text()
    section_1_2_start = text.index("### 1.2")
    section_1_3_start = text.index("### 1.3", section_1_2_start)
    section_1_2 = text[section_1_2_start:section_1_3_start]

    subsections = re.split(r"(?m)^#### ", section_1_2)[1:]
    assert subsections, "no #### subsections found under section 1.2"

    counter_names = m.COUNTER_NAMES
    expected: dict[str, int] = {}
    conditional_counters: list[str] = []

    for subsection in subsections:
        heading_line = subsection.splitlines()[0]
        matched = [name for name in counter_names if name in heading_line]
        if not matched:
            continue

        proposed_index = subsection.index("**Proposed:**")
        proposed_paragraph = subsection[proposed_index:]

        match = _PROPOSED_RUNG_PATTERN.search(proposed_paragraph)
        assert match, f"no proposed rung phrase found for {matched} in {heading_line!r}"
        rung = int(match.group(1))

        is_conditional = _TASK_THREE_CONDITIONAL_PHRASE in proposed_paragraph
        for name in matched:
            assert name not in expected, f"{name} matched more than one #### subsection"
            expected[name] = rung
            if is_conditional:
                conditional_counters.append(name)

    section_2_start = text.index("## Section 2")
    section_2 = text[section_2_start:]
    response_match = re.search(r"Developer response \(verbatim\):\s*`([^`]+)`", section_2)
    assert response_match, "no verbatim developer response found in section 2"
    response = response_match.group(1).strip()

    if response == "walk-with-phase-seven-private-helper":
        settled_rung = 2
    elif response == "public-functions-only":
        settled_rung = 3
    else:
        raise AssertionError(
            f"developer response names neither listed option: {response!r} -- this plan must "
            "stop at a checkpoint, not interpret it"
        )

    assert conditional_counters, "PUSHES/MERGES conditional clause not found in section 1.2"
    for name in conditional_counters:
        expected[name] = settled_rung

    assert set(expected) == set(counter_names), (
        f"derivation did not yield exactly one rung per counter: {expected}"
    )
    return expected


def test_the_counters_match_the_audit_proposal() -> None:
    expected = _expected_rungs_from_decision_record()
    committed = _committed_summary()
    actual = {
        entry["counter"]: entry["rung"]
        for entry in committed["reconciliation_evidence"]["counter_evidence"]
    }
    assert actual == expected


def _recorded_first_party(source: Path, module_name: str, monkeypatch) -> set[str]:
    """Wrap `purity._spec_path` so every call that returns non-`None` records its own `name`
    argument, run `purity.import_closure(source, module_name)`, and return the recorded names --
    reproduced fresh (never imported) from
    `test_demo0_execution_path_reconciliation.py::_recorded_first_party`'s own shape."""
    recorded: set[str] = set()
    original_spec_path = purity._spec_path

    def _wrapped(name: str):
        result = original_spec_path(name)
        if result is not None:
            recorded.add(name)
        return result

    monkeypatch.setattr(purity, "_spec_path", _wrapped)
    purity.import_closure(source, module_name)
    return recorded


def assert_reach_only_sanctioned_subprocess_readers(
    source: Path, module_name: str, monkeypatch, *, sanctioned: frozenset
) -> None:
    """Two legs, copied in shape from
    `test_demo0_execution_path_reconciliation.py::assert_no_network_reach`, with
    `SANCTIONED_SUBPROCESS_READERS` a literal frozenset parameter rather than that function's own
    hardcoded single-module allowance: (1) the whole transitive first-party closure's top-level
    import set must be disjoint from `_NETWORK_MODULES`; (2) for every first-party module the
    closure actually reaches, a direct (non-recursive) scan of that module's own file must show
    `subprocess` imported only by a module named in `sanctioned`."""
    tops, _dynamic = purity.import_closure(source, module_name)
    network_hits = tops & _NETWORK_MODULES
    if network_hits:
        raise AssertionError(f"{module_name}: network imports present: {sorted(network_hits)}")

    recorded = _recorded_first_party(source, module_name, monkeypatch)
    for name in recorded | {module_name}:
        target_path = source if name == module_name else purity._spec_path(name)
        if target_path is None:
            continue
        if "subprocess" in _direct_import_names(target_path) and name not in sanctioned:
            raise AssertionError(
                f"{name}: imports subprocess directly but is not in the sanctioned reader set "
                f"{sorted(sanctioned)}"
            )


def test_the_phase_nineteen_modules_reach_subprocess_only_through_the_sanctioned_readers(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    for module_path, module_name in (
        (Path(m.__file__), "hayes_verify.demo0_summary"),
        (Path(report_module.__file__), "hayes_verify.demo0_report"),
    ):
        assert_reach_only_sanctioned_subprocess_readers(
            module_path, module_name, monkeypatch, sanctioned=SANCTIONED_SUBPROCESS_READERS
        )


def test_the_reach_proof_fires_on_a_network_violator(monkeypatch: pytest.MonkeyPatch) -> None:
    fixture = purity.FIXTURES / "violator_toplevel_network.py"
    with pytest.raises(AssertionError, match="network imports present"):
        assert_reach_only_sanctioned_subprocess_readers(
            fixture,
            "fixtures.violator_toplevel_network",
            monkeypatch,
            sanctioned=SANCTIONED_SUBPROCESS_READERS,
        )


def test_a_departure_is_recorded_for_the_subprocess_route() -> None:
    committed = _committed_summary()
    departures = committed["reconciliation_evidence"]["departures"]
    keys = [entry["key"] for entry in departures]
    assert keys == ["subprocess_route"]
    statement = departures[0]["statement"]
    assert "stream_git_object_provider" in statement
    assert "demo0_git_reader" in statement


# ---- Pure walk logic (no real git repository needed) ------------------------------------------


def test_a_linear_history_has_no_merges_and_one_boundary() -> None:
    parents = {"c3": ("c2",), "c2": ("c1",), "c1": ("b0",)}

    def read_parents(sha: str) -> tuple[str, ...]:
        return parents.get(sha, ())

    def is_ancestor(a: str, b: str) -> bool:
        return a == "b0" and b == "b0"

    result = m.walk_milestone_commits(
        head_commit="c3", baseline_commit="b0", read_parents=read_parents, is_ancestor=is_ancestor
    )
    assert result["commits"] == ("c1", "c2", "c3")
    assert result["merge_commits"] == ()
    assert result["boundary_commits"] == ("c1",)


def test_a_two_parent_commit_is_counted_as_a_merge() -> None:
    parents = {"merge": ("p1", "p2"), "p1": ("b0",), "p2": ("b0",)}

    def read_parents(sha: str) -> tuple[str, ...]:
        return parents.get(sha, ())

    def is_ancestor(a: str, b: str) -> bool:
        return False

    result = m.walk_milestone_commits(
        head_commit="merge",
        baseline_commit="b0",
        read_parents=read_parents,
        is_ancestor=is_ancestor,
    )
    assert result["merge_commits"] == ("merge",)
    assert result["commits"] == ("merge", "p1", "p2")


def test_the_walk_stops_at_baseline_ancestry_on_a_side_branch() -> None:
    # "side" was forked BELOW the baseline -- it is an ancestor of the baseline, not the baseline
    # itself -- so the walk must stop at c1 without ever visiting "side".
    parents = {"c1": ("side",)}

    def read_parents(sha: str) -> tuple[str, ...]:
        return parents.get(sha, ())

    def is_ancestor(a: str, b: str) -> bool:
        return a == "side" and b == "b0"

    result = m.walk_milestone_commits(
        head_commit="c1", baseline_commit="b0", read_parents=read_parents, is_ancestor=is_ancestor
    )
    assert result["commits"] == ("c1",)
    assert result["boundary_commits"] == ("c1",)
    assert "side" not in result["commits"]


def test_only_remote_tracking_refs_count_as_pushes() -> None:
    lines = (
        "aaaa commit\trefs/remotes/origin/main",
        "bbbb commit\trefs/heads/main",
        "cccc tag\trefs/tags/v1.0",
        "dddd commit\trefs/remotes/upstream/main",
        "malformed-line-no-tab",
    )
    result = m.remote_tracking_refs(lines)
    assert result == ("refs/remotes/origin/main", "refs/remotes/upstream/main")


# ---- Real-repository walk cross-check and throwaway-repository PUSHES control -----------------


def test_the_real_milestone_walk_agrees_with_git_rev_list() -> None:
    head = m.resolve_head_commit(repository_root=REPO_ROOT)
    assert head["provider_error"] is None
    walk = m._default_walk(
        repository_root=REPO_ROOT, head_commit=head["commit"], baseline_commit=m.BASELINE_COMMIT
    )

    count_proc = subprocess.run(
        ["git", "rev-list", "--count", f"{m.BASELINE_COMMIT}..HEAD"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    merges_proc = subprocess.run(
        ["git", "rev-list", "--count", "--merges", f"{m.BASELINE_COMMIT}..HEAD"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    assert len(walk["commits"]) == int(count_proc.stdout.strip())
    assert len(walk["merge_commits"]) == int(merges_proc.stdout.strip())


def _throwaway_git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", *args], cwd=str(root), capture_output=True, text=True, check=True
    )


def _throwaway_repo(tmp_path: Path) -> Path:
    """A throwaway repository under `tmp_path`, never this repository -- in the shape of
    `tests/test_stream_git_object_provider.py::_decoy_repo`, reproduced fresh (never imported,
    per that module's own closed-surface status, override 9)."""
    root = tmp_path / "throwaway"
    root.mkdir()
    _throwaway_git(root, "-c", "init.defaultBranch=main", "init", "-q")
    _throwaway_git(root, "config", "user.email", "throwaway@example.invalid")
    _throwaway_git(root, "config", "user.name", "Throwaway")
    return root


def test_a_remote_tracking_ref_containing_a_milestone_commit_counts_as_a_push(
    tmp_path: Path,
) -> None:
    root = _throwaway_repo(tmp_path)

    _throwaway_git(root, "commit", "--allow-empty", "-q", "-m", "c0")
    c0 = _throwaway_git(root, "rev-parse", "HEAD").stdout.strip()
    _throwaway_git(root, "commit", "--allow-empty", "-q", "-m", "c1")
    c1 = _throwaway_git(root, "rev-parse", "HEAD").stdout.strip()
    _throwaway_git(root, "commit", "--allow-empty", "-q", "-m", "c2")
    c2 = _throwaway_git(root, "rev-parse", "HEAD").stdout.strip()

    before = m.measure_pushes(repository_root=root, head_commit=c2, baseline_commit=c0)
    assert before["value"] == 0

    _throwaway_git(root, "update-ref", "refs/remotes/origin/main", c1)
    during = m.measure_pushes(repository_root=root, head_commit=c2, baseline_commit=c0)
    assert during["value"] == 1

    _throwaway_git(root, "update-ref", "-d", "refs/remotes/origin/main")
    after = m.measure_pushes(repository_root=root, head_commit=c2, baseline_commit=c0)
    assert after["value"] == 0


# ---- 51-31: walk git timeouts re-issued, then a named refusal (R51-106 fixes 1-2, R51-110) ----

_WALK_SHA_A = "a" * 40
_WALK_SHA_B = "b" * 40
_WALK_SHA_C = "c" * 40
_WALK_TIMEOUT = "timeout"
_WALK_COMMIT_BODY = b"tree " + b"d" * 40 + b"\nparent " + _WALK_SHA_B.encode("ascii") + b"\n\nm\n"


def _walk_timeout() -> BaseException:
    """The TimeoutExpired the walk catches, reached through the provider module's own
    `subprocess` binding (the `tests/test_demo1b_run.py:2358` precedent)."""
    return m.stream_git_object_provider.subprocess.TimeoutExpired(["git"], 30)


class _RecordingWalkGit:
    """A stand-in for `stream_git_object_provider._run_git`, installed in memory only.

    `calls` records `(verb, *args)` for every call. With `rule`, `rule(verb, args,
    repository_root)` gives each outcome; otherwise outcomes come from `script` in order and the
    last one repeats. An outcome is `_WALK_TIMEOUT` (raise `_walk_timeout()`) or a
    `(returncode, stdout, stderr)` triple."""

    def __init__(self, script: tuple = (), rule=None) -> None:
        self.calls: list[tuple[str, ...]] = []
        self._script = list(script)
        self._rule = rule

    def __call__(self, verb: str, *args: str, repository_root: Path) -> tuple[int, bytes, str]:
        self.calls.append((verb, *args))
        if self._rule is not None:
            outcome = self._rule(verb, args, repository_root)
        elif len(self._script) > 1:
            outcome = self._script.pop(0)
        else:
            outcome = self._script[0]
        if isinstance(outcome, str):
            raise _walk_timeout()
        return outcome


def _rev_parse_times_out(verb: str, args: tuple, repository_root: Path) -> object:
    if verb == "rev-parse":
        return _WALK_TIMEOUT
    return (128, b"", "unexpected call after the root check")


def test_a_walk_git_read_that_times_out_once_is_reissued(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    parents_fake = _RecordingWalkGit((_WALK_TIMEOUT, (0, _WALK_COMMIT_BODY, "")))
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", parents_fake)
    assert m._read_commit_parents(_WALK_SHA_A, repository_root=REPO_ROOT) == (_WALK_SHA_B,)
    assert parents_fake.calls == [("cat-file", "commit", _WALK_SHA_A)] * 2

    ancestor_fake = _RecordingWalkGit((_WALK_TIMEOUT, (0, b"", "")))
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", ancestor_fake)
    assert m._is_ancestor_of(_WALK_SHA_A, _WALK_SHA_B, repository_root=REPO_ROOT) is True
    assert ancestor_fake.calls == [("merge-base", "--is-ancestor", _WALK_SHA_A, _WALK_SHA_B)] * 2


def test_a_walk_git_read_that_keeps_timing_out_is_a_named_refusal(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    parents_fake = _RecordingWalkGit((_WALK_TIMEOUT,))
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", parents_fake)
    with pytest.raises(m.Demo0SummaryRefusedError, match="WALK_GIT_TIMEOUT"):
        m._read_commit_parents(_WALK_SHA_A, repository_root=REPO_ROOT)

    ancestor_fake = _RecordingWalkGit((_WALK_TIMEOUT,))
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", ancestor_fake)
    with pytest.raises(m.Demo0SummaryRefusedError, match="WALK_GIT_TIMEOUT"):
        m._is_ancestor_of(_WALK_SHA_A, _WALK_SHA_B, repository_root=REPO_ROOT)

    assert m.WALK_GIT_TIMEOUT == "WALK_GIT_TIMEOUT"
    assert m.WALK_GIT_TIMEOUT_ATTEMPTS >= 2
    assert len(parents_fake.calls) == m.WALK_GIT_TIMEOUT_ATTEMPTS
    assert len(ancestor_fake.calls) == m.WALK_GIT_TIMEOUT_ATTEMPTS

    failing_fake = _RecordingWalkGit(((128, b"", "fatal: x"),))
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", failing_fake)
    with pytest.raises(m.Demo0SummaryRefusedError, match=r"failed \(rc=128\)"):
        m._read_commit_parents(_WALK_SHA_A, repository_root=REPO_ROOT)
    assert failing_fake.calls == [("cat-file", "commit", _WALK_SHA_A)]


def test_a_walk_timeout_in_a_build_is_refused_with_exit_six(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    original = m.stream_git_object_provider._run_git

    def cat_file_commit_times_out(verb: str, args: tuple, repository_root: Path) -> object:
        if verb == "cat-file" and args[0] == "commit":
            return _WALK_TIMEOUT
        return original(verb, *args, repository_root=repository_root)

    fake = _RecordingWalkGit(rule=cat_file_commit_times_out)
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", fake)
    output = tmp_path / "demo_0_summary.json"

    exit_code = m.main(["--output", str(output)])

    stderr = capsys.readouterr().err
    assert exit_code == m.EXIT_SUMMARY_REFUSED
    assert "Demo0SummaryRefusedError" in stderr
    assert "WALK_GIT_TIMEOUT" in stderr
    assert not output.exists()


def test_a_root_check_timeout_in_the_walk_is_a_named_refusal(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    fake = _RecordingWalkGit(rule=_rev_parse_times_out)
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", fake)
    with pytest.raises(m.Demo0SummaryRefusedError, match="WALK_GIT_TIMEOUT"):
        m._default_walk(
            repository_root=tmp_path, head_commit=_WALK_SHA_A, baseline_commit=_WALK_SHA_C
        )
    assert fake.calls == [("rev-parse", "--show-toplevel")]


def test_walk_git_timeout_retry_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(m, "WALK_GIT_TIMEOUT_ATTEMPTS", 1)
    disarmed = _RecordingWalkGit((_WALK_TIMEOUT, (0, _WALK_COMMIT_BODY, "")))
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", disarmed)
    with pytest.raises(m.Demo0SummaryRefusedError, match="WALK_GIT_TIMEOUT"):
        m._read_commit_parents(_WALK_SHA_A, repository_root=REPO_ROOT)
    assert len(disarmed.calls) == 1

    monkeypatch.undo()
    armed = _RecordingWalkGit((_WALK_TIMEOUT, (0, _WALK_COMMIT_BODY, "")))
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", armed)
    assert m._read_commit_parents(_WALK_SHA_A, repository_root=REPO_ROOT) == (_WALK_SHA_B,)
    assert len(armed.calls) == 2


def test_walk_git_timeout_refusal_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(m, "_WALK_GIT_TIMEOUT_ERRORS", ())
    disarmed = _RecordingWalkGit((_WALK_TIMEOUT,))
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", disarmed)
    with pytest.raises(m.stream_git_object_provider.subprocess.TimeoutExpired):
        m._read_commit_parents(_WALK_SHA_A, repository_root=REPO_ROOT)
    assert len(disarmed.calls) == 1

    monkeypatch.undo()
    armed = _RecordingWalkGit((_WALK_TIMEOUT,))
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", armed)
    with pytest.raises(m.Demo0SummaryRefusedError, match="WALK_GIT_TIMEOUT"):
        m._read_commit_parents(_WALK_SHA_A, repository_root=REPO_ROOT)
    assert len(armed.calls) == m.WALK_GIT_TIMEOUT_ATTEMPTS


def test_walk_root_check_timeout_refusal_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setattr(m, "_WALK_GIT_TIMEOUT_ERRORS", ())
    disarmed = _RecordingWalkGit(rule=_rev_parse_times_out)
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", disarmed)
    with pytest.raises(m.stream_git_object_provider.subprocess.TimeoutExpired):
        m._default_walk(
            repository_root=tmp_path, head_commit=_WALK_SHA_A, baseline_commit=_WALK_SHA_C
        )
    assert disarmed.calls == [("rev-parse", "--show-toplevel")]

    monkeypatch.undo()
    armed = _RecordingWalkGit(rule=_rev_parse_times_out)
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", armed)
    with pytest.raises(m.Demo0SummaryRefusedError, match="WALK_GIT_TIMEOUT"):
        m._default_walk(
            repository_root=tmp_path, head_commit=_WALK_SHA_A, baseline_commit=_WALK_SHA_C
        )
    assert armed.calls == [("rev-parse", "--show-toplevel")]


# ---- 51-32: the milestone walk memoized per process (R51-106 fix 4) ----

_WALK_HISTORY_PARENTS = {_WALK_SHA_A: _WALK_SHA_B, _WALK_SHA_B: _WALK_SHA_C}
_WALK_ABC = {
    "commits": (_WALK_SHA_A, _WALK_SHA_B),
    "merge_commits": (),
    "boundary_commits": (_WALK_SHA_B,),
}


def _walk_history_rule(verb: str, args: tuple, repository_root: Path) -> object:
    """A three-commit history for `_RecordingWalkGit`: A's parent is B, B's parent is C (the
    baseline). `merge-base --is-ancestor P C` exits 0 when P == C, else 1."""
    if verb == "cat-file" and args[0] == "commit":
        body = b"tree " + b"d" * 40 + b"\n"
        parent = _WALK_HISTORY_PARENTS.get(args[1])
        if parent is not None:
            body += b"parent " + parent.encode("ascii") + b"\n"
        return (0, body + b"\nm\n", "")
    if verb == "merge-base" and args[0] == "--is-ancestor":
        return (0, b"", "") if args[1] == args[2] else (1, b"", "")
    return (128, b"", "unexpected call")


def _root_is_confirmed(repository_root: Path) -> bool:
    return True


def _install_walk_history(monkeypatch: pytest.MonkeyPatch) -> _RecordingWalkGit:
    """An empty walk memo, a confirmed root and the recording history fake, all in memory."""
    monkeypatch.setattr(m, "_WALK_MEMO", {}, raising=False)
    monkeypatch.setattr(m, "repository_root_confirmed", _root_is_confirmed)
    fake = _RecordingWalkGit(rule=_walk_history_rule)
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", fake)
    return fake


def _memo_walk(root: Path, head: str = _WALK_SHA_A, baseline: str = _WALK_SHA_C) -> dict:
    return m._default_walk(repository_root=root, head_commit=head, baseline_commit=baseline)


def test_a_repeated_walk_in_one_process_reads_git_once(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    fake = _install_walk_history(monkeypatch)
    first = _memo_walk(tmp_path)
    after_first = len(fake.calls)
    second = _memo_walk(tmp_path)
    assert first == second == _WALK_ABC
    assert len(fake.calls) == after_first


def test_a_walk_with_another_root_head_or_baseline_is_walked_afresh(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    fake = _install_walk_history(monkeypatch)
    assert _memo_walk(tmp_path) == _WALK_ABC
    other_root = tmp_path / "other"
    other_root.mkdir()

    before = len(fake.calls)
    assert _memo_walk(other_root) == _WALK_ABC
    assert len(fake.calls) > before, "another root was served the primed walk"

    before = len(fake.calls)
    assert _memo_walk(tmp_path, head=_WALK_SHA_B)["commits"] == (_WALK_SHA_B,)
    assert len(fake.calls) > before, "another head was served the primed walk"

    before = len(fake.calls)
    assert _memo_walk(tmp_path, baseline=_WALK_SHA_B)["commits"] == (_WALK_SHA_A,)
    assert len(fake.calls) > before, "another baseline was served the primed walk"


class _CallRecord:
    """A stand-in callable that records its positional arguments and returns `result`."""

    def __init__(self, result: object) -> None:
        self.calls: list[tuple] = []
        self._result = result

    def __call__(self, *args: object, **kwargs: object) -> object:
        self.calls.append(args)
        return self._result


def _history_subprocess_run(record: list) -> object:
    """A stand-in for `subprocess.run`, reached through the real provider `_run_git`: it answers
    `cat-file commit` and `merge-base --is-ancestor` from `_walk_history_rule` with
    `subprocess.CompletedProcess` objects and records every argv."""

    def run(argv: list, **kwargs: object) -> subprocess.CompletedProcess:
        record.append(tuple(argv))
        verb = "cat-file" if "cat-file" in argv else "merge-base"
        at = argv.index(verb)
        rc, out, err = _walk_history_rule(verb, tuple(argv[at + 1 :]), Path(argv[2]))
        return subprocess.CompletedProcess(argv, rc, stdout=out, stderr=err.encode("ascii"))

    return run


def test_a_rebound_walk_reader_is_never_served_a_memoized_walk(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    real_run_git = m.stream_git_object_provider._run_git
    fake = _install_walk_history(monkeypatch)
    assert _memo_walk(tmp_path) == _WALK_ABC
    primed_calls = len(fake.calls)

    rebound_walk = {"commits": ("rebound",), "merge_commits": (), "boundary_commits": ()}
    walker = _CallRecord(rebound_walk)
    mp = pytest.MonkeyPatch()
    try:
        mp.setattr(m, "walk_milestone_commits", walker)
        assert _memo_walk(tmp_path) == rebound_walk
        assert len(walker.calls) == 1
    finally:
        mp.undo()

    reader = _CallRecord(())
    mp = pytest.MonkeyPatch()
    try:
        mp.setattr(m, "_read_commit_parents", reader)
        assert _memo_walk(tmp_path)["commits"] == (_WALK_SHA_A,)
        assert reader.calls == [(_WALK_SHA_A,)]
    finally:
        mp.undo()

    ancestor = _CallRecord(True)
    mp = pytest.MonkeyPatch()
    try:
        mp.setattr(m, "_is_ancestor_of", ancestor)
        assert _memo_walk(tmp_path)["boundary_commits"] == (_WALK_SHA_A,)
        assert ancestor.calls == [(_WALK_SHA_B, _WALK_SHA_C)]
    finally:
        mp.undo()

    walk_git = _RecordingWalkGit(rule=_walk_history_rule)
    mp = pytest.MonkeyPatch()
    try:
        mp.setattr(m, "_run_walk_git", walk_git)
        assert _memo_walk(tmp_path) == _WALK_ABC
        assert len(walk_git.calls) == primed_calls
    finally:
        mp.undo()

    provider_git = _RecordingWalkGit(rule=_walk_history_rule)
    mp = pytest.MonkeyPatch()
    try:
        mp.setattr(m.stream_git_object_provider, "_run_git", provider_git)
        assert _memo_walk(tmp_path) == _WALK_ABC
        assert len(provider_git.calls) == primed_calls
    finally:
        mp.undo()

    run_a: list = []
    run_b: list = []
    mp = pytest.MonkeyPatch()
    try:
        mp.setattr(m.stream_git_object_provider, "_run_git", real_run_git)
        mp.setattr(m.stream_git_object_provider.subprocess, "run", _history_subprocess_run(run_a))
        assert _memo_walk(tmp_path) == _WALK_ABC
        assert len(run_a) == primed_calls
        assert _memo_walk(tmp_path) == _WALK_ABC
        assert len(run_a) == primed_calls, "the subprocess.run binding was not memoized"
        mp.setattr(m.stream_git_object_provider.subprocess, "run", _history_subprocess_run(run_b))
        assert _memo_walk(tmp_path) == _WALK_ABC
        assert len(run_b) == primed_calls
        assert len(run_a) == primed_calls
    finally:
        mp.undo()


def test_a_refused_walk_is_not_memoized_and_a_served_walk_is_a_copy(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _install_walk_history(monkeypatch)
    refused: list[str] = []

    def first_head_read_fails(verb: str, args: tuple, repository_root: Path) -> object:
        if verb == "cat-file" and args[1] == _WALK_SHA_A and not refused:
            refused.append(args[1])
            return (128, b"", "fatal: first read")
        return _walk_history_rule(verb, args, repository_root)

    fake = _RecordingWalkGit(rule=first_head_read_fails)
    monkeypatch.setattr(m.stream_git_object_provider, "_run_git", fake)
    with pytest.raises(m.Demo0SummaryRefusedError, match=r"failed \(rc=128\)"):
        _memo_walk(tmp_path)
    assert m._WALK_MEMO == {}

    served = _memo_walk(tmp_path)
    assert served == _WALK_ABC
    assert len(m._WALK_MEMO) == 1
    served["commits"] = ("replaced",)
    again = _memo_walk(tmp_path)
    assert again == _WALK_ABC
    assert again is not served


def test_a_memo_hit_still_refuses_an_unconfirmed_root(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    fake = _install_walk_history(monkeypatch)
    assert _memo_walk(tmp_path) == _WALK_ABC
    primed_calls = len(fake.calls)
    monkeypatch.setattr(m, "repository_root_confirmed", lambda repository_root: False)
    with pytest.raises(m.Demo0SummaryRefusedError, match="is False"):
        _memo_walk(tmp_path)
    assert len(fake.calls) == primed_calls


def test_walk_memo_is_load_bearing(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    disarmed = _install_walk_history(monkeypatch)
    monkeypatch.setattr(m, "_walk_memo_key", lambda **kwargs: object())
    assert _memo_walk(tmp_path) == _WALK_ABC
    after_first = len(disarmed.calls)
    assert _memo_walk(tmp_path) == _WALK_ABC
    assert len(disarmed.calls) > after_first

    monkeypatch.undo()
    armed = _install_walk_history(monkeypatch)
    assert _memo_walk(tmp_path) == _WALK_ABC
    after_first = len(armed.calls)
    assert _memo_walk(tmp_path) == _WALK_ABC
    assert len(armed.calls) == after_first


def _arguments_only_key(*, repository_root: Path, head_commit: str, baseline_commit: str) -> tuple:
    return (str(repository_root), head_commit, baseline_commit)


def test_walk_memo_key_callables_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _install_walk_history(monkeypatch)
    monkeypatch.setattr(m, "_walk_memo_key", _arguments_only_key)
    assert _memo_walk(tmp_path) == _WALK_ABC
    disarmed_reader = _CallRecord(())
    monkeypatch.setattr(m, "_read_commit_parents", disarmed_reader)
    assert _memo_walk(tmp_path) == _WALK_ABC, "the stale primed walk was not served"
    assert disarmed_reader.calls == []

    monkeypatch.undo()
    _install_walk_history(monkeypatch)
    assert _memo_walk(tmp_path) == _WALK_ABC
    armed_reader = _CallRecord(())
    monkeypatch.setattr(m, "_read_commit_parents", armed_reader)
    assert _memo_walk(tmp_path)["commits"] == (_WALK_SHA_A,)
    assert armed_reader.calls == [(_WALK_SHA_A,)]


def test_walk_memo_key_arguments_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    original_key = m._walk_memo_key

    def primed_arguments_key(
        *, repository_root: Path, head_commit: str, baseline_commit: str
    ) -> tuple:
        return original_key(
            repository_root=tmp_path, head_commit=_WALK_SHA_A, baseline_commit=_WALK_SHA_C
        )

    disarmed = _install_walk_history(monkeypatch)
    monkeypatch.setattr(m, "_walk_memo_key", primed_arguments_key)
    assert _memo_walk(tmp_path) == _WALK_ABC
    primed_calls = len(disarmed.calls)
    assert _memo_walk(tmp_path, head=_WALK_SHA_B) == _WALK_ABC
    assert len(disarmed.calls) == primed_calls

    monkeypatch.undo()
    armed = _install_walk_history(monkeypatch)
    assert _memo_walk(tmp_path) == _WALK_ABC
    primed_calls = len(armed.calls)
    assert _memo_walk(tmp_path, head=_WALK_SHA_B)["commits"] == (_WALK_SHA_B,)
    assert len(armed.calls) > primed_calls


def test_walk_memo_copy_is_load_bearing(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    _install_walk_history(monkeypatch)
    monkeypatch.setattr(m, "_copy_walk", lambda walk: walk)
    served = _memo_walk(tmp_path)
    served["commits"] = ("replaced",)
    assert _memo_walk(tmp_path)["commits"] == ("replaced",)

    monkeypatch.undo()
    _install_walk_history(monkeypatch)
    served = _memo_walk(tmp_path)
    served["commits"] = ("replaced",)
    assert _memo_walk(tmp_path) == _WALK_ABC


def test_walk_memo_root_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _install_walk_history(monkeypatch)
    monkeypatch.setattr(m, "_walk_root_confirmed", lambda repository_root: True)
    assert _memo_walk(tmp_path) == _WALK_ABC
    monkeypatch.setattr(m, "repository_root_confirmed", lambda repository_root: False)
    assert _memo_walk(tmp_path) == _WALK_ABC, "the unconfirmed root was not served the memo"

    monkeypatch.undo()
    _install_walk_history(monkeypatch)
    assert _memo_walk(tmp_path) == _WALK_ABC
    monkeypatch.setattr(m, "repository_root_confirmed", lambda repository_root: False)
    with pytest.raises(m.Demo0SummaryRefusedError, match="is False"):
        _memo_walk(tmp_path)


# ---- 51-36: memo key reach and tuple copy (R51-122, R51-124) ----

_ORIGINAL_REQUIRE_WALK_SHA = m._require_walk_sha
_ORIGINAL_GIT_ENV = m.stream_git_object_provider._git_env


def _passthrough_walk_sha(sha: str) -> str:
    """Unequal to `m._require_walk_sha` as an object, identical in effect."""
    return _ORIGINAL_REQUIRE_WALK_SHA(sha)


def _same_git_env() -> dict[str, str]:
    """Unequal to the provider's `_git_env` as an object; builds the same environment."""
    return _ORIGINAL_GIT_ENV()


def _callables_only_walk_memo_key(
    *, repository_root: Path, head_commit: str, baseline_commit: str
) -> tuple:
    """The 9-tuple `_walk_memo_key` returned before R51-122, read at call time."""
    return (
        str(Path(repository_root).resolve()),
        head_commit,
        baseline_commit,
        m.walk_milestone_commits,
        m._read_commit_parents,
        m._is_ancestor_of,
        m._run_walk_git,
        m.stream_git_object_provider._run_git,
        m.stream_git_object_provider.subprocess.run,
    )


def test_a_rebound_walk_path_constant_or_git_env_is_never_served_a_memoized_walk(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    provider = m.stream_git_object_provider
    fake = _install_walk_history(monkeypatch)
    assert _memo_walk(tmp_path) == _WALK_ABC

    rebindings = (
        (m, "_require_walk_sha", _passthrough_walk_sha),
        (m, "_WALK_COMMIT_SHA_RE", re.compile(r"^[0-9a-f]{40}\Z")),
        (m, "WALK_GIT_TIMEOUT_ATTEMPTS", m.WALK_GIT_TIMEOUT_ATTEMPTS + 1),
        (
            m,
            "_WALK_GIT_TIMEOUT_ERRORS",
            m._WALK_GIT_TIMEOUT_ERRORS + (provider.subprocess.TimeoutExpired,),
        ),
        (provider, "ALLOWED_GIT_VERBS", frozenset({"cat-file", "merge-base", "rev-parse"})),
        (provider, "GIT_CONFIG_OVERRIDES", provider.GIT_CONFIG_OVERRIDES + ("core.pager=cat",)),
        (
            provider,
            "GIT_SUBPROCESS_TIMEOUT_SECONDS",
            provider.GIT_SUBPROCESS_TIMEOUT_SECONDS + 1,
        ),
        (provider, "_git_env", _same_git_env),
    )
    for target, name, value in rebindings:
        before = len(fake.calls)
        mp = pytest.MonkeyPatch()
        try:
            mp.setattr(target, name, value)
            assert _memo_walk(tmp_path) == _WALK_ABC, name
            assert len(fake.calls) > before, f"{name} rebound was served the memoized walk"
        finally:
            mp.undo()

    monkeypatch.setenv("TMPDIR", str(tmp_path / "r51-36-env"))
    before = len(fake.calls)
    assert _memo_walk(tmp_path) == _WALK_ABC
    assert len(fake.calls) > before, "a changed git environment was served the memoized walk"
    before = len(fake.calls)
    assert _memo_walk(tmp_path) == _WALK_ABC
    assert len(fake.calls) == before, "the same git environment was not served the memo"


def test_walk_memo_key_reach_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    three_verbs = frozenset({"cat-file", "merge-base", "rev-parse"})
    disarmed = _install_walk_history(monkeypatch)
    monkeypatch.setattr(m, "_walk_memo_key", _callables_only_walk_memo_key)
    assert _memo_walk(tmp_path) == _WALK_ABC
    primed_calls = len(disarmed.calls)
    monkeypatch.setattr(m, "WALK_GIT_TIMEOUT_ATTEMPTS", m.WALK_GIT_TIMEOUT_ATTEMPTS + 1)
    monkeypatch.setattr(m.stream_git_object_provider, "ALLOWED_GIT_VERBS", three_verbs)
    monkeypatch.setenv("TMPDIR", str(tmp_path / "r51-36-env"))
    assert _memo_walk(tmp_path) == _WALK_ABC
    assert len(disarmed.calls) == primed_calls, "the stale primed walk was not served"

    monkeypatch.undo()
    armed = _install_walk_history(monkeypatch)
    assert _memo_walk(tmp_path) == _WALK_ABC
    primed_calls = len(armed.calls)
    monkeypatch.setattr(m, "WALK_GIT_TIMEOUT_ATTEMPTS", m.WALK_GIT_TIMEOUT_ATTEMPTS + 1)
    monkeypatch.setattr(m.stream_git_object_provider, "ALLOWED_GIT_VERBS", three_verbs)
    monkeypatch.setenv("TMPDIR", str(tmp_path / "r51-36-env"))
    assert _memo_walk(tmp_path) == _WALK_ABC
    assert len(armed.calls) > primed_calls, "the widened key served the stale walk"


def test_a_list_returning_walk_is_never_shared_through_the_memo(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _install_walk_history(monkeypatch)
    produced = {"commits": [_WALK_SHA_A], "merge_commits": [], "boundary_commits": []}
    walker = _CallRecord(produced)
    monkeypatch.setattr(m, "walk_milestone_commits", walker)
    served = _memo_walk(tmp_path)
    assert served == {"commits": (_WALK_SHA_A,), "merge_commits": (), "boundary_commits": ()}
    assert all(type(value) is tuple for value in served.values()), served

    produced["commits"].append("leaked")
    again = _memo_walk(tmp_path)
    assert len(walker.calls) == 1
    assert again["commits"] == (_WALK_SHA_A,)


def test_walk_memo_tuple_copy_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    _install_walk_history(monkeypatch)
    monkeypatch.setattr(m, "_copy_walk", dict)
    produced = {"commits": [_WALK_SHA_A], "merge_commits": [], "boundary_commits": []}
    monkeypatch.setattr(m, "walk_milestone_commits", _CallRecord(produced))
    _memo_walk(tmp_path)
    produced["commits"].append("leaked")
    assert _memo_walk(tmp_path)["commits"] == [_WALK_SHA_A, "leaked"]

    monkeypatch.undo()
    _install_walk_history(monkeypatch)
    produced = {"commits": [_WALK_SHA_A], "merge_commits": [], "boundary_commits": []}
    monkeypatch.setattr(m, "walk_milestone_commits", _CallRecord(produced))
    _memo_walk(tmp_path)
    produced["commits"].append("leaked")
    assert _memo_walk(tmp_path)["commits"] == (_WALK_SHA_A,)
