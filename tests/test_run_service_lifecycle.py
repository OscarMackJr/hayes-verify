"""LIFE-01 (D41-09..D41-12): the run lifecycle table is total, split at consumption, and folded.

* The nine ruled states are spelt here as a literal, independent of the module.
* `classify_pair` is this file's own rule for every ordered pair, derived from D41-09, D41-10 and
  D41-12 and never from the module's table; it returns None for a state it does not know.
  `totality_problems` compares the module's table with that rule over all 81 ordered pairs.
* The planted controls hand `totality_problems` in-memory tuple and frozenset copies; the module
  is never edited.
"""

from __future__ import annotations

import ast
import itertools
from pathlib import Path
from typing import Final

import pytest

import hayes_verify.run_service_lifecycle as lifecycle
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES
from hayes_verify.run_service_lifecycle import (
    ACQUIRING,
    AUTHORIZED,
    BLOCKED,
    CONSUMED,
    EVALUATING,
    FAILED,
    FINAL_STATES,
    LEGAL_TRANSITIONS,
    RECEIVED,
    SEALED,
    STATES,
    VALIDATED,
    derive_state,
    is_legal,
)

MODULE_PATH = Path(lifecycle.__file__)

RULED_STATES: Final[tuple[str, ...]] = (
    "RECEIVED",
    "VALIDATED",
    "AUTHORIZED",
    "CONSUMED",
    "ACQUIRING",
    "EVALUATING",
    "SEALED",
    "BLOCKED",
    "FAILED",
)
FORWARD: Final[tuple[str, ...]] = RULED_STATES[:7]
BEFORE_CONSUMPTION: Final[frozenset[str]] = frozenset(RULED_STATES[:3])
AFTER_CONSUMPTION: Final[frozenset[str]] = frozenset(RULED_STATES[3:6])
RULED_FINALS: Final[frozenset[str]] = frozenset(RULED_STATES[6:])

LEGAL_CLASSES: Final[frozenset[str]] = frozenset(
    {"forward_step", "blocked_before_consumption", "failed_after_consumption"}
)
ILLEGAL_CLASSES: Final[frozenset[str]] = frozenset(
    {
        "self_pair",
        "out_of_final",
        "blocked_after_consumption",
        "failed_before_consumption",
        "skip_or_backward_step",
    }
)


def classify_pair(a: str, b: str) -> str | None:
    """Exactly one class for each ordered pair of ruled states; None for an unknown state."""
    if a not in RULED_STATES or b not in RULED_STATES:
        return None
    if a == b:
        return "self_pair"
    if a in RULED_FINALS:
        return "out_of_final"
    if b == "BLOCKED":
        if a in BEFORE_CONSUMPTION:
            return "blocked_before_consumption"
        return "blocked_after_consumption"
    if b == "FAILED":
        if a in AFTER_CONSUMPTION:
            return "failed_after_consumption"
        return "failed_before_consumption"
    if FORWARD.index(b) == FORWARD.index(a) + 1:
        return "forward_step"
    return "skip_or_backward_step"


def totality_problems(
    states: tuple[str, ...], legal: frozenset[tuple[str, str]]
) -> dict[str, list[tuple[str, str]]]:
    unclassified: set[tuple[str, str]] = set()
    accepted_illegal: set[tuple[str, str]] = set()
    refused_legal: set[tuple[str, str]] = set()
    for pair in set(itertools.product(states, states)) | set(legal):
        kind = classify_pair(*pair)
        if kind is None:
            unclassified.add(pair)
        elif kind in LEGAL_CLASSES and pair not in legal:
            refused_legal.add(pair)
        elif kind in ILLEGAL_CLASSES and pair in legal:
            accepted_illegal.add(pair)
    return {
        "unclassified": sorted(unclassified),
        "accepted_illegal": sorted(accepted_illegal),
        "refused_legal": sorted(refused_legal),
    }


CLEAN: Final[dict[str, list[tuple[str, str]]]] = {
    "unclassified": [],
    "accepted_illegal": [],
    "refused_legal": [],
}


def test_the_states_are_the_ruled_nine() -> None:
    assert STATES == RULED_STATES
    constants = (
        RECEIVED,
        VALIDATED,
        AUTHORIZED,
        CONSUMED,
        ACQUIRING,
        EVALUATING,
        SEALED,
        BLOCKED,
        FAILED,
    )
    assert constants == RULED_STATES
    for name in RULED_STATES:
        assert getattr(lifecycle, name) == name
    assert "COMPLETED" not in STATES
    assert not set(STATES) & set(CONTROL_OUTCOMES)
    assert FINAL_STATES == frozenset({SEALED, BLOCKED, FAILED})


def test_the_legal_set_is_the_twelve_ruled_pairs() -> None:
    ruled = frozenset(
        {
            ("RECEIVED", "VALIDATED"),
            ("VALIDATED", "AUTHORIZED"),
            ("AUTHORIZED", "CONSUMED"),
            ("CONSUMED", "ACQUIRING"),
            ("ACQUIRING", "EVALUATING"),
            ("EVALUATING", "SEALED"),
            ("RECEIVED", "BLOCKED"),
            ("VALIDATED", "BLOCKED"),
            ("AUTHORIZED", "BLOCKED"),
            ("CONSUMED", "FAILED"),
            ("ACQUIRING", "FAILED"),
            ("EVALUATING", "FAILED"),
        }
    )
    assert LEGAL_TRANSITIONS == ruled
    tree = ast.parse(MODULE_PATH.read_text(encoding="utf-8"))
    values = [
        node.value
        for node in tree.body
        if isinstance(node, (ast.Assign, ast.AnnAssign))
        and any(
            isinstance(target, ast.Name) and target.id == "LEGAL_TRANSITIONS"
            for target in (node.targets if isinstance(node, ast.Assign) else [node.target])
        )
    ]
    assert len(values) == 1
    [value] = values
    assert isinstance(value, ast.Call)
    assert isinstance(value.func, ast.Name) and value.func.id == "frozenset"
    assert len(value.args) == 1 and not value.keywords
    [literal] = value.args
    assert isinstance(literal, ast.Set)
    assert len(literal.elts) == 12
    for element in literal.elts:
        assert isinstance(element, ast.Tuple) and len(element.elts) == 2
        assert all(isinstance(part, ast.Name) for part in element.elts)
    loops = (ast.For, ast.While, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
    assert not [node for node in ast.walk(value) if isinstance(node, loops)]


def test_every_ordered_state_pair_is_classified() -> None:
    pairs = list(itertools.product(STATES, STATES))
    assert len(pairs) == 81
    kinds = {pair: classify_pair(*pair) for pair in pairs}
    assert all(kind in LEGAL_CLASSES | ILLEGAL_CLASSES for kind in kinds.values()), kinds
    assert totality_problems(STATES, LEGAL_TRANSITIONS) == CLEAN
    legal = [pair for pair in pairs if is_legal(*pair)]
    illegal = [pair for pair in pairs if not is_legal(*pair)]
    assert len(legal) == 12
    assert len(illegal) == 69
    assert {pair for pair, kind in kinds.items() if kind in LEGAL_CLASSES} == set(legal)


def test_the_totality_check_fires_on_a_planted_unclassified_and_a_planted_accepted_pair() -> None:
    planted_state = "PAU" + "SED"
    unclassified = totality_problems(STATES + (planted_state,), LEGAL_TRANSITIONS)
    assert len(unclassified["unclassified"]) == 19
    assert all(planted_state in pair for pair in unclassified["unclassified"])
    assert unclassified["accepted_illegal"] == []
    assert unclassified["refused_legal"] == []

    accepted = totality_problems(STATES, LEGAL_TRANSITIONS | {(CONSUMED, BLOCKED)})
    assert accepted == {**CLEAN, "accepted_illegal": [(CONSUMED, BLOCKED)]}

    refused = totality_problems(STATES, LEGAL_TRANSITIONS - {(EVALUATING, SEALED)})
    assert refused == {**CLEAN, "refused_legal": [(EVALUATING, SEALED)]}


def test_blocked_is_refused_after_consumption_and_failed_before_it() -> None:
    assert {s for s in STATES if is_legal(s, BLOCKED)} == {RECEIVED, VALIDATED, AUTHORIZED}
    assert {s for s in STATES if is_legal(s, FAILED)} == {CONSUMED, ACQUIRING, EVALUATING}
    for final in (SEALED, BLOCKED, FAILED):
        assert not [s for s in STATES if is_legal(final, s)], final
    assert not [s for s in STATES if is_legal(s, s)]


def test_state_is_a_fold_over_the_entered_states() -> None:
    entered = FORWARD[1:]
    assert derive_state(()) == RECEIVED
    assert derive_state(entered) == SEALED
    for end in range(1, len(entered) + 1):
        assert derive_state(entered[:end]) == entered[end - 1]
    for position in range(len(entered) + 1):
        assert derive_state(entered[:position] + (RECEIVED,) + entered[position:]) is None
    assert derive_state(entered + (FAILED,)) is None
    assert derive_state((VALIDATED, BLOCKED, FAILED)) is None
    assert derive_state((AUTHORIZED,)) is None
    assert derive_state((VALIDATED, AUTHORIZED, CONSUMED, BLOCKED)) is None
    assert derive_state((FAILED,)) is None
    assert derive_state((VALIDATED, "VALID" + "ATED_X")) is None
    assert derive_state((VALIDATED, 7)) is None  # type: ignore[arg-type]
    assert derive_state((VALIDATED, ["AUTHORIZED"])) is None  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        derive_state([VALIDATED])  # type: ignore[arg-type]
    assert not [name for name in vars(lifecycle) if "status" in name.lower()]


# D49-02 IN41-03 (HCON-02): `is_legal` is total; a non-str state, hashable or not, is never legal.
NON_STR_STATES: Final[tuple[object, ...]] = (["RECEIVED"], {"RECEIVED": 1}, None, 7, b"RECEIVED")


def test_is_legal_is_false_for_non_str_states() -> None:
    for value in NON_STR_STATES:
        assert lifecycle.is_legal(value, VALIDATED) is False, repr(value)  # type: ignore[arg-type]
        assert lifecycle.is_legal(RECEIVED, value) is False, repr(value)  # type: ignore[arg-type]
    for from_state, to_state in LEGAL_TRANSITIONS:
        assert lifecycle.is_legal(from_state, to_state) is True, (from_state, to_state)


def test_the_is_legal_type_guard_is_load_bearing() -> None:
    def unguarded(from_state: object, to_state: object) -> bool:
        return (from_state, to_state) in lifecycle.LEGAL_TRANSITIONS

    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(lifecycle, "is_legal", unguarded)
        with pytest.raises(TypeError):
            lifecycle.is_legal(["RECEIVED"], VALIDATED)
    finally:
        disarm.undo()
    assert lifecycle.is_legal(["RECEIVED"], VALIDATED) is False  # type: ignore[arg-type]
