"""W1-02 tests (34-04): real authority refuses all 21 controls, and nothing on the live path
supplies an EMS value.

`../ems` is reached only as `m.EMS_ROOT` handed to the resolver, which reads git objects at the
confirmed pin. No test here skips when it is absent: an unreadable pin raises and the test fails.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_w1_reach.py
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

import demo3_field_measurement as m
import demo3_w1_builder as w
import pytest

from hayes_verify import demo1a_applicability_resolution as r
from hayes_verify import demo1a_profile_approval_gate as gate
from hayes_verify import demo3_support_derivation as d

DESIGN_RECORD_PATH: Final[Path] = m.REPO_ROOT / "docs" / "demo3" / "PER_CONTROL_DESIGN_RECORD.json"
REQUIRED_SWEPT: Final[tuple[str, ...]] = (
    "src/hayes_verify/demo3_support_derivation.py",
    "docs/demo3/PER_CONTROL_DESIGN_RECORD.json",
    "docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json",
)


@pytest.fixture(scope="module")
def profile() -> dict:
    return m.approved_profile(repository_root=m.REPO_ROOT)


@pytest.fixture(scope="module")
def records(profile: dict) -> list[dict]:
    return [
        r.resolve_control_applicability(
            control["control_id"],
            ems_commit=r.CONFIRMED_EMS_PIN,
            ems_repository_root=m.EMS_ROOT,
            target_classification=None,
        )
        for control in profile["controls"]
    ]


def _rows() -> list[dict]:
    return json.loads(DESIGN_RECORD_PATH.read_bytes())["rows"]


def _permissive_ruling() -> dict[str, str]:
    ruling: dict[str, str] = {}
    for fork in d.FORK_IDS:
        admitted = d.ADMITTED_VALUES[fork]
        if fork in d.NON_GATING_FORKS:
            ruling[fork] = admitted[0]
        else:
            ruling[fork] = next(value for value in admitted if value in d.ENABLING_VALUES[fork])
    return ruling


def test_every_profiled_control_refuses_rule_absent_under_real_authority(
    profile: dict, records: list[dict]
) -> None:
    controls = {control["control_id"]: control for control in profile["controls"]}
    checked = 0
    for record in records:
        control_id = record["control_id"]
        assert record["code"] == r.EMS_NOT_APPLICABLE_RULE_ABSENT, control_id
        assert record["applicability"] == r.APPLICABILITY_UNRESOLVED, control_id
        outcome = gate.outcome_when_authority_absent(controls[control_id], record["code"])
        assert outcome == "UNSUPPORTED", control_id
        checked += 1
    assert checked == 21
    assert [record["control_id"] for record in records] == list(controls)


def test_live_reachable_is_derived_from_the_real_resolution(records: list[dict]) -> None:
    rows = _rows()
    for ruling in (d.all_not_ruled(), _permissive_ruling()):
        result = d.derive(rows, ruling, records)
        assert result["control_total"] == 21
        assert result["live_reachable_count"] == 0
        assert {c["live_reachable"]["reason"] for c in result["controls"]} == {
            r.EMS_NOT_APPLICABLE_RULE_ABSENT
        }
    target = next(row["control_id"] for row in rows if row["proposal"]["kind"] == "CRITERION")
    planted = copy.deepcopy(records)
    for record in planted:
        if record["control_id"] == target:
            record["applicability"] = "APPLICABLE"
    moved = d.derive(rows, _permissive_ruling(), planted)
    assert moved["live_reachable_count"] == 1
    state = next(c for c in moved["controls"] if c["control_id"] == target)
    assert state["live_reachable"]["value"] is True
    unchanged = d.derive(rows, d.all_not_ruled(), planted)
    assert unchanged["live_reachable_count"] == 0


def test_the_request_finding_equals_the_real_resolution(records: list[dict]) -> None:
    request = json.loads(w.REQUEST_PATH.read_bytes())
    refusing = sum(1 for record in records if record["code"] == r.EMS_NOT_APPLICABLE_RULE_ABSENT)
    assert request["v41_measurement"]["controls_refusing"] == refusing == 21
    assert request["control_ids"] == [record["control_id"] for record in records]


def test_no_hayes_ems_value_on_the_live_path() -> None:
    files = w.live_path_files(m.REPO_ROOT)
    relative = {path.relative_to(m.REPO_ROOT).as_posix() for path in files}
    assert files
    assert set(REQUIRED_SWEPT) <= relative
    assert w.hayes_ems_value_problems(files) == []


def test_the_live_path_sweep_fires_on_planted_files(tmp_path: Path) -> None:
    planted = {
        "a.txt": "HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1",
        "b.txt": "RECOGNISED_NOT_APPLICABLE_RULE_KIND",
        "c.json": '{"not_applicable_rule": {"kind": "x"}}',
        "d.json": '{"not_applicable_authority": "x"}',
        "e.txt": "KNOWN_TRUE",
        "f.txt": "KNOWN_FALSE",
    }
    assert len(w.HAYES_EMS_VALUE_PATTERNS) == len(planted) == 6
    for (name, text), pattern in zip(planted.items(), w.HAYES_EMS_VALUE_PATTERNS):
        path = tmp_path / name
        path.write_bytes(text.encode("utf-8"))
        assert w.hayes_ems_value_problems([path]) == [f"{path.as_posix()}:{pattern}"], name
    clean = {
        "g.json": '{"not_applicable_rule": null}',
        "h.txt": "requested authority: not_applicable_rule",
    }
    for name, text in clean.items():
        path = tmp_path / name
        path.write_bytes(text.encode("utf-8"))
        assert w.hayes_ems_value_problems([path]) == [], name
