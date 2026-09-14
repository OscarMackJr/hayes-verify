"""Discovery-perturbation and import-closure guards for `hayes_verify.demo0_summary` (Phase 19
plan 19-01 Task 2, D19-38, T-19-05, T-19-07).

`test_the_summary_module_does_not_perturb_phase_fifteen_component_discovery` copies
`tests/test_demo0_external_target_criteria.py::
test_the_criteria_module_does_not_perturb_phase_fifteen_component_discovery`'s body exactly (the
discovery-token hazard precedent, 17-RESEARCH.md Pitfall 2): a new `demo0_*` module's own source
text can silently reclassify an AUTH-04 component if it happens to name one of Phase 15's
discovery signatures.
"""

from __future__ import annotations

import ast
import json
from pathlib import Path

from hayes_verify import demo0_component_discovery
from hayes_verify import demo0_report as report_module
from hayes_verify import demo0_summary as m

REPO_ROOT = Path(__file__).resolve().parents[1]
AUTHORITY_RECORD_PATH = REPO_ROOT / "generated" / "demo" / "demo_0_authority_record.json"

# D17-16/D19 precedent: the network-capable modules no Phase 19 module may import directly. The
# only sanctioned `subprocess` route in this project is `hayes_verify.demo0_git_reader`.
_FORBIDDEN_DIRECT_IMPORTS = frozenset({"subprocess", "socket", "urllib", "http", "requests"})


def _authority_record_dict() -> dict:
    return json.loads(AUTHORITY_RECORD_PATH.read_text(encoding="utf-8"))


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
