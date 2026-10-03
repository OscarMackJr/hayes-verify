"""The DEMO-1B acceptance packet's pure core, over small in-memory inputs (32-03, ACCEPT-02).

What this file proves: the prediction comparison marks every registered field in one of three
states by code, reads the actual condition codes from the control rationale, names the rule and
the package source of the three mapped comparisons, and never summarises. It reads no package and
no retained body; the real package is first read by 32-05.

Reproduction (never a bare `python`, T-1-28):
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo1b_acceptance_packet.py
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Final

import demo1b_acceptance_builder as builder
import demo1b_sealed_package as sealed

_BUILDER_SOURCE: Final[Path] = Path(builder.__file__)
_FORBIDDEN_KEY: Final[re.Pattern[str]] = re.compile(
    r"summary|verdict|tally|total|match|agree|result", re.IGNORECASE
)
_REFUSAL: Final[str] = "EMS_NOT_APPLICABLE_RULE_ABSENT"
_UNRESOLVED: Final[str] = "APPLICABILITY_UNRESOLVED"
_CODES: Final[list[str]] = [_UNRESOLVED, _REFUSAL, "EVALUATOR_NOT_INVOKED"]
_CONTROL_IDS: Final[tuple[str, ...]] = ("EMS-CTRL-009", "EMS-CTRL-010", "EMS-CTRL-011")
_COMMIT: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"


def _prediction() -> dict:
    return {
        "approved_profile": {"document_sha256": "a" * 64, "path": "docs/x.json"},
        "controls": [
            {
                "control_id": control_id,
                "predicted_applicability": _UNRESOLVED,
                "predicted_condition_codes": list(_CODES),
                "predicted_outcome": "UNSUPPORTED",
                "predicted_refusal_code": _REFUSAL,
                "predicted_refusal_position": 4,
                "predicted_refusing_check": "src/x.py:_entry_refusal",
            }
            for control_id in _CONTROL_IDS
        ],
        "ems_pin": "b" * 40,
        "falsifiers": ["first falsifier.", "second falsifier."],
        "measured_by": ["tests/x.py"],
        "measured_on": "2026-09-27",
        "phase": "28-x",
        "reading_rule": "a rule.",
        "record_kind": "KIND",
        "record_version": "1.0.0",
        "refusal_position_walk": "a walk.",
        "run": {
            "exit_code": 0,
            "per_state_counts": {"PASS": 0, "UNSUPPORTED": len(_CONTROL_IDS)},
            "run_status": "NO_CONTROL_RESOLVED",
        },
        "supersession": "never edited.",
        "target": {
            "commit": _COMMIT,
            "repository": "https://github.com/oscarmackjr-twg/RiskMVP",
        },
    }


def _package() -> dict:
    return {
        "authority_binding": {
            "ems_commit": "b" * 40,
            "supported_control_profile_sha256": "a" * 64,
        },
        "control_results": [
            {
                "control_id": control_id,
                "outcome": "UNSUPPORTED",
                "rationale": {"condition_codes": list(_CODES)},
            }
            for control_id in _CONTROL_IDS
        ],
        "per_state_counts": {"PASS": 0, "UNSUPPORTED": len(_CONTROL_IDS)},
        "run_status": "NO_CONTROL_RESOLVED",
        "target_binding": {
            "target_contract": {
                "repository": {
                    "commit_sha": _COMMIT,
                    "repository_host": "github.com",
                    "repository_name": "RiskMVP",
                    "repository_owner": "oscarmackjr-twg",
                }
            }
        },
        "unresolved_conditions": [
            {"control_id": control_id, "condition_code": _UNRESOLVED, "detail": "d"}
            for control_id in _CONTROL_IDS
        ],
    }


def _rows(prediction: dict, package: dict) -> list[dict]:
    result = builder.comparison_rows(prediction, package)
    return [*result["per_control_rows"], *result["run_level_rows"]]


def _statuses(rows: list[dict], status: str) -> list[tuple[str | None, str]]:
    return [(row["control_id"], row["field"]) for row in rows if row["status"] == status]


def _walk(node: object):
    if isinstance(node, dict):
        for key, value in node.items():
            yield key, value
            yield from _walk(value)
    elif isinstance(node, list):
        for item in node:
            yield from _walk(item)


def test_the_comparison_covers_every_registered_field_and_has_no_summary() -> None:
    result = builder.comparison_rows(_prediction(), _package())
    assert set(result) == {
        "per_control_rows",
        "run_level_rows",
        "falsifiers_as_registered",
        "prediction_metadata_not_compared",
    }
    per_control = result["per_control_rows"]
    field_order = [field for field, _rule, _source in builder.PER_CONTROL_FIELDS]
    assert len(per_control) == len(_CONTROL_IDS) * 6
    for index, control_id in enumerate(_CONTROL_IDS):
        block = per_control[index * 6 : index * 6 + 6]
        assert [row["control_id"] for row in block] == [control_id] * 6
        assert [row["field"] for row in block] == field_order
    run_fields = [row["field"] for row in result["run_level_rows"]]
    assert run_fields == [
        "run.exit_code",
        "run.per_state_counts",
        "run.run_status",
        "ems_pin",
        "approved_profile.document_sha256",
        "target.commit",
        "target.repository",
        "controls[].control_id",
    ]
    for row in [*per_control, *result["run_level_rows"]]:
        assert tuple(row) == builder.ROW_KEYS
        assert row["status"] in builder.STATUSES
    assert result["falsifiers_as_registered"] == _prediction()["falsifiers"]
    assert result["prediction_metadata_not_compared"] == list(
        builder.PREDICTION_METADATA_NOT_COMPARED
    )
    for key, value in _walk(result):
        assert _FORBIDDEN_KEY.search(key) is None, key
        assert isinstance(value, bool) or not isinstance(value, int), key
    assert "DIFFERENT" not in {row["status"] for row in per_control}


def test_a_planted_divergence_is_reported_as_different() -> None:
    baseline = _rows(_prediction(), _package())
    assert _statuses(baseline, builder.STATUS_DIFFERENT) == []

    def different_after(mutate) -> list[tuple[str | None, str]]:
        package = _package()
        mutate(package)
        rows = _rows(_prediction(), package)
        assert len(rows) == len(baseline)
        return _statuses(rows, builder.STATUS_DIFFERENT)

    def outcome(package: dict) -> None:
        package["control_results"][1]["outcome"] = "PASS"

    def code_order(package: dict) -> None:
        package["control_results"][0]["rationale"]["condition_codes"].reverse()

    def run_status(package: dict) -> None:
        package["run_status"] = "SOMETHING_ELSE"

    def count(package: dict) -> None:
        package["per_state_counts"]["PASS"] = 1

    def ems(package: dict) -> None:
        package["authority_binding"]["ems_commit"] = "c" * 40

    def drop(package: dict) -> None:
        del package["control_results"][2]

    assert different_after(outcome) == [("EMS-CTRL-010", "predicted_outcome")]
    assert different_after(code_order) == [("EMS-CTRL-009", "predicted_condition_codes")]
    assert different_after(run_status) == [(None, "run.run_status")]
    assert different_after(count) == [(None, "run.per_state_counts")]
    assert different_after(ems) == [(None, "ems_pin")]
    dropped = different_after(drop)
    assert (None, "controls[].control_id") in dropped
    assert ("EMS-CTRL-011", "predicted_outcome") in dropped
    assert ("EMS-CTRL-011", "predicted_condition_codes") in dropped
    assert ("EMS-CTRL-011", "predicted_refusal_code") in dropped
    assert all(control in (None, "EMS-CTRL-011") for control, _field in dropped)
    package = _package()
    del package["control_results"][2]
    rows = _rows(_prediction(), package)
    missing = [
        row
        for row in rows
        if row["control_id"] == "EMS-CTRL-011" and row["field"] == "predicted_outcome"
    ]
    assert missing[0]["observed"] == "null"


def test_a_field_the_package_does_not_carry_is_never_equal_or_different() -> None:
    not_carried = {"predicted_refusal_position", "predicted_refusing_check", "run.exit_code"}
    plain = _package()
    planted = _package()
    planted["exit_code"] = 0
    planted["predicted_refusal_position"] = 4
    planted["predicted_refusing_check"] = "src/x.py:_entry_refusal"
    for control_result in planted["control_results"]:
        control_result["exit_code"] = 0
        control_result["refusal_position"] = 4
    for package in (plain, planted, {}):
        rows = _rows(_prediction(), package)
        marked = [row for row in rows if row["field"] in not_carried]
        assert len(marked) == len(_CONTROL_IDS) * 2 + 1
        for row in marked:
            assert row["status"] == builder.STATUS_NOT_CARRIED
            assert row["observed"] is None
            assert row["observed_source"] is None
            assert row["rule"] == builder.RULE_NOT_COMPARED
        others = [row for row in rows if row["field"] not in not_carried]
        assert all(row["status"] != builder.STATUS_NOT_CARRIED for row in others)
    assert builder.row_state(0, 0, carried=False, rule=builder.RULE_EQUALS) == (
        builder.STATUS_NOT_CARRIED
    )
    assert builder.row_state(0, 0, carried=True, rule=builder.RULE_NOT_COMPARED) == (
        builder.STATUS_NOT_CARRIED
    )


def test_the_builder_is_leak_scope_clean() -> None:
    builder_source = _BUILDER_SOURCE.read_text(encoding="utf-8")
    assert sealed.leak_scope_problems(builder_source, governed_functions=None) == []
    own_source = Path(__file__).read_text(encoding="utf-8")
    assert sealed.leak_scope_problems(own_source, governed_functions=frozenset()) == []
    planted = builder_source + "\nassert False\n"
    assert sealed.leak_scope_problems(planted, governed_functions=None) != []
