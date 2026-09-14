"""Discovery-perturbation guard for `hayes_verify.demo0_report` (Phase 19 plan 19-01 Task 2,
D19-38, T-19-05).

Copies `tests/test_demo0_external_target_criteria.py::
test_the_criteria_module_does_not_perturb_phase_fifteen_component_discovery`'s body exactly (the
discovery-token hazard precedent, 17-RESEARCH.md Pitfall 2).
"""

from __future__ import annotations

import json
from pathlib import Path

from hayes_verify import demo0_component_discovery

REPO_ROOT = Path(__file__).resolve().parents[1]
AUTHORITY_RECORD_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_authority_record.json"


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
