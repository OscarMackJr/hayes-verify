"""Phase 36 plan 05: one load-bearing leg per chain position of gates 1 to 3 (D36-11, D36-14).

Each position of the applicability, evidence-quality and criterion-availability chains has exactly
one leg: a driver that reaches the refusal, a disarm that rebinds that one predicate to a stub that
never applies, the pre-registered follow-on, and the refusal again after the undo. A disarm is a
rebinding of an attribute on the module object that `evaluate_control` belongs to; an import
failure can never stand in for it. The criteria used are the test-only all-admitted set; nothing
here is a developer ruling or a proposal for any checkpoint item.
"""

from __future__ import annotations

import sys

import demo3_degraded_matrix as dm
import pytest

import hayes_verify.demo3_control_evaluators as evaluators

LEGS = dm.CHAIN_LEGS


def _declared() -> set:
    return {(code, name) for chain in dm.CHAIN_OF.values() for code, name in chain}


def _leg_problems(legs: tuple) -> dict:
    """What is wrong with a leg table: positions with no leg, legs naming no declared position,
    positions with two legs, and drivers not named `_drive_<code lower>`."""
    declared = _declared()
    keys = [(code, predicate) for _chain, code, predicate, _driver, _follow in legs]
    legged = set(keys)
    return {
        "unlegged": sorted(declared - legged),
        "undeclared": sorted(legged - declared),
        "duplicated": sorted({key for key in keys if keys.count(key) > 1}),
        "misnamed": sorted(
            code
            for _chain, code, _predicate, driver, _follow in legs
            if driver.__name__ != "_drive_" + code.lower()
        ),
        "wrong_chain": sorted(
            code
            for chain, code, predicate, _driver, _follow in legs
            if (code, predicate) not in dm.CHAIN_OF.get(chain, ())
        ),
    }


def _clean_of_problems(problems: dict) -> bool:
    return all(not found for found in problems.values())


@pytest.mark.parametrize(
    ("chain", "code", "predicate_name", "driver", "follow_on"),
    LEGS,
    ids=[leg[1] for leg in LEGS],
)
def test_the_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, chain: str, code: str, predicate_name: str, driver, follow_on
) -> None:
    assert (code, predicate_name) in dm.CHAIN_OF[chain], (code, predicate_name)
    assert callable(getattr(evaluators, predicate_name)), predicate_name

    before = driver()
    assert dm.outcome_of(before) == evaluators.STOP_OUTCOME, before
    assert dm.position_of(before) == code, (dm.codes_of(before), code)

    monkeypatch.setattr(evaluators, predicate_name, dm.neutralised)

    after = driver()
    follow_on(after)

    monkeypatch.undo()

    restored = driver()
    assert (dm.outcome_of(restored), dm.codes_of(restored)) == (
        dm.outcome_of(before),
        dm.codes_of(before),
    )


def test_every_chain_position_has_exactly_one_load_bearing_leg() -> None:
    legs = dm.CHAIN_LEGS
    problems = _leg_problems(legs)
    assert _clean_of_problems(problems), problems
    assert len(legs) == 17
    assert len(_declared()) == 17

    # Negative controls: the helper reports a duplicated position and a missing position.
    duplicated = _leg_problems(legs + (legs[0],))
    assert duplicated["duplicated"] == [(legs[0][1], legs[0][2])], duplicated
    missing = _leg_problems(legs[1:])
    assert missing["unlegged"] == [(legs[0][1], legs[0][2])], missing
    assert not _clean_of_problems(duplicated)
    assert not _clean_of_problems(missing)

    by_gate = {chain: sum(1 for leg in legs if leg[0] == chain) for chain in dm.CHAIN_OF}
    assert by_gate == {"applicability": 4, "evidence": 6, "criterion": 7}, by_gate


def test_each_declared_condition_code_is_individually_reachable() -> None:
    reached = []
    for _chain, code, _predicate, driver, _follow in dm.CHAIN_LEGS:
        result = driver()
        assert dm.position_of(result) == code, (code, dm.codes_of(result))
        reached.append(dm.position_of(result))
    assert len(reached) == len(set(reached)), f"two drivers reached one code: {reached}"
    declared = (
        set(evaluators.APPLICABILITY_CODES)
        | set(evaluators.EVIDENCE_QUALITY_CODES)
        | set(evaluators.CRITERION_CODES)
    )
    assert set(reached) == declared, {
        "undriven": sorted(declared - set(reached)),
        "undeclared": sorted(set(reached) - declared),
    }


def test_a_disarm_is_a_rebinding_never_an_import_failure(monkeypatch: pytest.MonkeyPatch) -> None:
    module = sys.modules[evaluators.__name__]
    assert module is evaluators
    for _chain, code, predicate_name, _driver, _follow in dm.CHAIN_LEGS:
        original = getattr(module, predicate_name)
        assert callable(original), (code, predicate_name)

        monkeypatch.setattr(module, predicate_name, dm.neutralised)
        assert sys.modules[evaluators.__name__] is module
        assert getattr(module, predicate_name) is dm.neutralised

        monkeypatch.undo()
        assert sys.modules[evaluators.__name__] is module
        assert getattr(module, predicate_name) is original, (code, predicate_name)
        assert callable(getattr(module, predicate_name))
