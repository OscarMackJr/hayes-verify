"""Phase 38 plan 01 (D38-04, G3 / CR37-W7): the live_reachable rule counts no applicability stop.

A result stopped at applicability and stamped EMS_AUTHORITY must read `value False`; only a result
stamped EMS_AUTHORITY whose condition codes hold no member of `evaluators.APPLICABILITY_CODES` is
counted as reached. These tests drive that rule on single results and on a planted copy of the
committed package. No file under `docs/` is touched; every write goes under `tmp_path`.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_live_reachable_rule.py
"""

from __future__ import annotations

import copy

import demo3_fixture_run_comparison_builder as b
import pytest

from hayes_verify import demo3_control_evaluators as evaluators

LIVE_REACHABLE = "live_reachable"
NOT_APPLICABLE = "EMS_NOT_APPLICABLE_RULE_ABSENT"
SINGLE_STOPS = (
    "APPLICABILITY_RECORD_ABSENT",
    "APPLICABILITY_RECORD_MALFORMED",
    "APPLICABILITY_SOURCE_UNSTAMPED",
)


def _result(outcome: str, codes: list[str], source: str) -> dict:
    return {
        "applicability_source": source,
        "control_result": {"outcome": outcome, "rationale": {"condition_codes": codes}},
    }


def _stop(code: str) -> dict:
    return _result(evaluators.STOP_OUTCOME, [code], evaluators.EMS_AUTHORITY)


def _plant(package: dict, index: int, codes: list[str], outcome: str) -> None:
    output = package["controls"][index]["evaluator_output"]
    output["applicability_source"] = evaluators.EMS_AUTHORITY
    output["control_result"]["outcome"] = outcome
    output["control_result"]["rationale"]["condition_codes"] = codes


def _planted_sources(extra_reach: bool = False) -> dict:
    sources = b.load_sources()
    package = copy.deepcopy(sources["package"][1])
    _plant(package, 0, [evaluators.APPLICABILITY_RECORD_MALFORMED], evaluators.STOP_OUTCOME)
    if extra_reach:
        _plant(package, 4, [evaluators.CRITERION_MATCHED], evaluators.PASS)
    sources["package"] = (sources["package"][0], package)
    return sources


def _live_true_count(rows: list[dict]) -> int:
    return sum(1 for row in rows if row[LIVE_REACHABLE]["value"])


def test_no_applicability_stop_is_counted_as_live_reachable() -> None:
    ems = evaluators.EMS_AUTHORITY
    assert len(evaluators.APPLICABILITY_CODES) == 4
    for code in evaluators.APPLICABILITY_CODES:
        assert b.observed_reason(_stop(code), ems) == {"value": False, "reason": code}
    not_invoked = _result(
        evaluators.STOP_OUTCOME, [evaluators.EVALUATOR_NOT_INVOKED, NOT_APPLICABLE], ems
    )
    assert b.observed_reason(not_invoked, ems) == {"value": False, "reason": NOT_APPLICABLE}


def test_a_planted_malformed_stop_leaves_the_live_reachable_count_at_zero() -> None:
    sources = b.load_sources()
    base = b.observed_matrix(sources["package"][1], sources["test_only_artifact"][1])
    assert _live_true_count(base) == 0
    planted = _planted_sources()
    rows = b.observed_matrix(planted["package"][1], planted["test_only_artifact"][1])
    assert rows[0][LIVE_REACHABLE]["reason"] == evaluators.APPLICABILITY_RECORD_MALFORMED
    assert _live_true_count(rows) == 0


def test_the_existing_reason_rows_still_hold() -> None:
    seam, ems = evaluators.TEST_ONLY_SEAM, evaluators.EMS_AUTHORITY
    matched = evaluators.CRITERION_MATCHED
    not_invoked = evaluators.EVALUATOR_NOT_INVOKED
    table = (
        (_result(evaluators.PASS, [matched], seam), seam, True, "FIXTURE_EVALUABLE_UNDER_RULING"),
        (_result(evaluators.PASS, [matched], ems), ems, True, matched),
        (_result(evaluators.PASS, [matched], seam), ems, False, matched),
        (_result(evaluators.STOP_OUTCOME, [not_invoked, NOT_APPLICABLE], ems), ems, False,
         NOT_APPLICABLE),
    )
    for output, regime, value, reason in table:
        assert b.observed_reason(output, regime) == {"value": value, "reason": reason}
    with pytest.raises(ValueError):
        b.observed_reason(table[0][0], "NO_SUCH_REGIME")


def test_a_planted_malformed_stop_halts_the_writer_before_any_write(
    tmp_path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The mismatch run is slow and irrelevant to the halt, which precedes any write.
    monkeypatch.setattr(b, "mismatch_run", lambda fixture_directory=None: {})
    halted = tmp_path / "halted"
    halted.mkdir()
    with pytest.raises(b.PostCriteriaDifferenceError):
        b.write_outputs(directory=halted, sources=_planted_sources(extra_reach=True))
    assert sorted(halted.iterdir()) == []


def test_the_stop_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    ems = evaluators.EMS_AUTHORITY
    monkeypatch.setattr(evaluators, "APPLICABILITY_CODES", ())
    for code in SINGLE_STOPS:
        assert b.observed_reason(_stop(code), ems)["value"] is True
    monkeypatch.undo()
    for code in SINGLE_STOPS:
        assert b.observed_reason(_stop(code), ems)["value"] is False
