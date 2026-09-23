"""D25-05's composed run: the real approved profile, the real evidence seams and the real
applicability resolver at the pinned EMS commit, wired through the collectors and evaluators this
phase built, over fixture-only evidence.

This test module is fixture-only: no live evidence, no network, and no write to EMS anywhere in it.
`resolve_every_control` is called read-only against the pinned, developer-confirmed EMS commit
(`../ems`), through `demo1a_applicability_resolution`'s own four-verb git-reader allowlist; the
repository evidence seam is `test_demo1a_evidence_acquisition._real_seams`'s own fixture-repository
composition, exactly as `tests/test_demo1a_evidence_acquisition.py` and
`tests/test_demo1a_control_collectors.py` already use it. D22-07 holds at this pin -- every one of
the 21 profiled controls resolves `APPLICABILITY_UNRESOLVED` -- so the honest composed run shows
zero evaluators invoked; `test_the_invocation_counter_is_not_vacuous` proves that claim falsifiable
by supplying synthetic resolved-applicable records instead.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_control_results_end_to_end.py
"""

from __future__ import annotations

from pathlib import Path

import pytest
from test_demo1a_applicability_resolution import EMS_ROOT
from test_demo1a_evidence_acquisition import _approved_profile, _real_seams

from hayes_verify import demo1a_applicability_resolution as resolution
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_control_collectors as collectors
from hayes_verify import demo1a_control_evaluators as evaluators
from hayes_verify import demo1a_profile_approval_gate as gate


def _composed_run(tmp_path: Path, *, applicability_records: object) -> dict:
    """The composition D25-05 rules: the four zero-argument seams from `_real_seams(tmp_path)`,
    one call to `collectors.assemble_control_evidence`, and one call to
    `evaluators.evaluate_every_control`."""
    seams = _real_seams(tmp_path)
    collected = collectors.assemble_control_evidence(**seams)
    return evaluators.evaluate_every_control(
        collected=collected["control_evidence"], applicability_records=applicability_records
    )


def _install_evaluator_call_counter(monkeypatch: pytest.MonkeyPatch) -> list[int]:
    """Installs a zero-argument-counting stub over every `evaluator_ems_ctrl_*` global of the
    evaluators module, returning a one-element mutable list holding the running tally
    (`tally[0]`). `monkeypatch` restores the originals once the test ends."""
    tally = [0]

    def _counting_stub(_bundle: object) -> tuple[str, ...]:
        tally[0] += 1
        return ()

    for name in dir(evaluators):
        if name.startswith("evaluator_ems_ctrl_"):
            monkeypatch.setattr(evaluators, name, _counting_stub)
    return tally


def _resolved_applicable_records(control_ids: object) -> tuple[dict, ...]:
    """A synthetic applicability record naming `resolution.APPLICABLE` /
    `resolution.RESOLVED_APPLICABLE` for each of `control_ids`, so the invocation counter and the
    sibling-evidence check can exercise the resolved-applicable path this EMS pin never reaches
    (D22-07)."""
    return tuple(
        {
            "control_id": control_id,
            "applicability": resolution.APPLICABLE,
            "code": resolution.RESOLVED_APPLICABLE,
            "applicability_rule_citations": [],
        }
        for control_id in control_ids
    )


def _real_applicability_records_for_profile() -> tuple[tuple[dict, ...], dict, str]:
    """The real sweep at the approved profile's own pinned EMS commit, filtered to the 21 profiled
    control ids -- never retyped. Returns the filtered records, the profile document, and the
    commit read from the profile."""
    profile = _approved_profile()
    profiled_ids = {control["control_id"] for control in profile["controls"]}
    assert len(profiled_ids) == 21
    ems_commit = profile["ems_pin"]["ems_commit"]
    all_records = resolution.resolve_every_control(
        ems_commit=ems_commit, ems_repository_root=EMS_ROOT
    )
    applicability_records = tuple(
        record for record in all_records if record.get("control_id") in profiled_ids
    )
    return applicability_records, profile, ems_commit


def test_the_demo1a_run_stops_every_control_at_applicability(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """D25-05: 21 controls, 21 governed stops, 0 resolved, 0 evaluators invoked (proved by a
    call-counting stub), run status `NO_CONTROL_RESOLVED`, and every stop citing its EMS reason
    code. The set of reason codes across the run is exactly `{"EMS_NOT_APPLICABLE_RULE_ABSENT"}`
    at this pin, and every result validates against the frozen `$defs/control_result`."""
    tally = _install_evaluator_call_counter(monkeypatch)
    applicability_records, _profile, _ems_commit = _real_applicability_records_for_profile()
    assert len(applicability_records) == 21

    run = _composed_run(tmp_path, applicability_records=applicability_records)

    assert len(run["control_results"]) == 21
    outcomes = {result["outcome"] for result in run["control_results"]}
    assert outcomes == {evaluators.STOP_OUTCOME}
    assert not (outcomes & contracts.RESOLVED_OUTCOMES)
    assert run["run_status"] == evaluators.NO_CONTROL_RESOLVED
    assert len(run["unresolved_conditions"]) == 21
    assert tally[0] == 0

    records_by_id = {record["control_id"]: record for record in applicability_records}
    codes_seen: set[str] = set()
    for result in run["control_results"]:
        record = records_by_id[result["control_id"]]
        assert record["code"] in result["rationale"]["condition_codes"]
        codes_seen.add(record["code"])
    assert codes_seen == {"EMS_NOT_APPLICABLE_RULE_ABSENT"}

    for result in run["control_results"]:
        errors = contracts.definition_errors(
            contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME, "control_result", result
        )
        assert errors == [], (result, errors)


def test_the_invocation_counter_is_not_vacuous(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Without this, "0 invoked" would be unfalsifiable: the same composition with synthetic
    resolved-applicable records records 21 calls."""
    tally = _install_evaluator_call_counter(monkeypatch)
    profile = _approved_profile()
    profiled_ids = tuple(control["control_id"] for control in profile["controls"])
    assert len(profiled_ids) == 21
    applicability_records = _resolved_applicable_records(profiled_ids)

    run = _composed_run(tmp_path, applicability_records=applicability_records)

    assert tally[0] == 21
    assert len(run["control_results"]) == 21


def test_sibling_controls_of_one_class_cite_identical_evidence(tmp_path: Path) -> None:
    """RESEARCH Pitfall 4's coarseness is a stated, tested property rather than a silent
    assumption: under synthetic resolved-applicable records, two controls of
    `EMS_REPOSITORY_EVIDENCE` carry byte-identical `evidence_citations`."""
    profile = _approved_profile()
    profiled_ids = tuple(control["control_id"] for control in profile["controls"])
    applicability_records = _resolved_applicable_records(profiled_ids)

    run = _composed_run(tmp_path, applicability_records=applicability_records)
    results_by_id = {result["control_id"]: result for result in run["control_results"]}

    first, second = "EMS-CTRL-009", "EMS-CTRL-010"
    assert results_by_id[first]["evidence_citations"] == results_by_id[second]["evidence_citations"]


def test_every_applicability_stop_agrees_with_the_profiled_fallback(tmp_path: Path) -> None:
    """The run-level form of the Phase 23 routing rule that the pure evaluators module cannot
    state for itself: for each of the 21 stops, `gate.outcome_when_authority_absent` over that
    control's own profile entry and its resolver code equals the result's own `outcome`."""
    applicability_records, profile, _ems_commit = _real_applicability_records_for_profile()
    profile_by_id = {control["control_id"]: control for control in profile["controls"]}
    records_by_id = {record["control_id"]: record for record in applicability_records}

    run = _composed_run(tmp_path, applicability_records=applicability_records)

    for result in run["control_results"]:
        control_id = result["control_id"]
        record = records_by_id[control_id]
        profile_entry = profile_by_id[control_id]
        expected = gate.outcome_when_authority_absent(profile_entry, record["code"])
        assert expected == result["outcome"]
