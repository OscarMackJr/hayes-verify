"""Phase 36 plan 03: the pure comparison engine answers only MATCH, MISMATCH or NOT_COMPARABLE.

Every kind is proven on synthetic criteria that live only under `tests/`, is total on hostile
input, reads the design record's string `expected` as a typed JSON scalar (OQ5), never lets a
boolean stand for an integer, and never lets an empty collection match. Nothing here is a
developer ruling, and no value here is a proposal for the D36-01 checkpoint (S12).
"""

from __future__ import annotations

import copy

import demo3_synthetic_criteria as sc
import pytest

import hayes_verify.demo1a_contracts as contracts
import hayes_verify.demo3_comparison_kinds as kinds

CASE_IDS = [
    f"{kind}-{expected}-{index}" for index, (kind, _o, _c, expected) in enumerate(sc.KIND_CASES)
]


def _field_equals(observed: object, expected_text: object) -> str:
    """The equality kind over a recorded `expected` string, through the module attribute."""
    return kinds.field_equals(observed, {"expected": expected_text})


def _deep_list(depth: int) -> list:
    node: list = []
    for _ in range(depth):
        node = [node]
    return node


HOSTILE_OBSERVED = (
    None,
    True,
    False,
    0,
    -1,
    2**70,
    float("nan"),
    float("inf"),
    "",
    "text",
    b"",
    b"\xff\xfe",
    bytearray(b"x"),
    [],
    [1, [2, [3]]],
    (),
    {},
    {"a": {"b": {"c": None}}},
    {"a": [1, 2]},
    object(),
    _deep_list(3000),
)
HOSTILE_CRITERIA = (
    None,
    [],
    [{"expected": "true"}],
    "expected",
    0,
    True,
    {},
    {"unrelated": 1},
    {"expected": None},
    {"expected": ["x"]},
    {"expected": {"a": 1}},
    {"expected": "true"},
    {"expected": "present"},
    {"threshold": None},
    {"threshold": float("nan")},
    {"threshold": -1},
    {"threshold": "1"},
    {"members": None},
    {"members": []},
    {"members": [None]},
    {"members": "abc"},
    {"members": [["x"]]},
    {"patterns": None},
    {"patterns": []},
    {"patterns": ""},
    {"patterns": [b"x"]},
    {"patterns": ["x", 1]},
    {"patterns": "abc"},
)
HOSTILE_VERDICT_LISTS = (
    None,
    "MATCH",
    b"MATCH",
    {"MATCH": 1},
    [None],
    [3],
    [[]],
    [{}],
    [kinds.MATCH, 3],
    [kinds.MATCH, None],
    [float("nan")],
)
HOSTILE_AGGREGATIONS = (None, 1, [], {}, "", "every", "EVERY ", b"EVERY", "NONE")


@pytest.mark.parametrize(("kind", "observed", "criterion", "expected"), sc.KIND_CASES, ids=CASE_IDS)
def test_each_kind_returns_its_verdict_on_synthetic_criteria(
    kind: str, observed: object, criterion: object, expected: str
) -> None:
    assert expected in kinds.VERDICTS
    assert kinds.compare(kind, observed, criterion) == expected
    function = getattr(kinds, kinds.KIND_FUNCTION_NAMES[kind])
    assert function(observed, criterion) == expected


def test_every_kind_is_total_on_hostile_input() -> None:
    assert len(HOSTILE_OBSERVED) > 15 and len(HOSTILE_CRITERIA) > 20
    for kind in kinds.COMPARISON_KINDS:
        function = getattr(kinds, kinds.KIND_FUNCTION_NAMES[kind])
        for observed in HOSTILE_OBSERVED:
            for criterion in HOSTILE_CRITERIA:
                assert function(observed, criterion) in kinds.VERDICTS, (kind, criterion)
                assert kinds.compare(kind, observed, criterion) in kinds.VERDICTS, kind
    for kind in (None, 1, [], {}, "", "field_equals", "FIELD_EQUALS ", b"FIELD_EQUALS"):
        assert kinds.compare(kind, "x", {"expected": "x"}) == kinds.NOT_COMPARABLE, kind
    for verdicts in HOSTILE_VERDICT_LISTS:
        for aggregation in (*kinds.AGGREGATIONS, *HOSTILE_AGGREGATIONS):
            assert kinds.aggregate(verdicts, aggregation) in kinds.VERDICTS, verdicts
    for aggregation in HOSTILE_AGGREGATIONS:
        assert kinds.aggregate([kinds.MATCH], aggregation) == kinds.NOT_COMPARABLE, aggregation
    for value in (*HOSTILE_OBSERVED, *HOSTILE_CRITERIA):
        assert isinstance(kinds.canonical_text(value), str)
        readable, _reading = kinds.expected_value(value)
        assert readable in (True, False)


def test_the_typed_reading_of_a_recorded_expected_string_is_pinned() -> None:
    boolean = kinds.expected_value("true")
    assert boolean == (True, True) and type(boolean[1]) is bool
    assert kinds.expected_value("false") == (True, False)
    integer = kinds.expected_value("204")
    assert integer == (True, 204) and type(integer[1]) is int
    assert kinds.expected_value("enabled") == (True, "enabled")
    assert kinds.expected_value("1.5") == (False, None)
    assert kinds.expected_value("null") == (False, None)
    for not_a_string in (None, 1, True, 1.5, ["x"], {"a": 1}, b"true"):
        assert kinds.expected_value(not_a_string) == (False, None), not_a_string

    assert _field_equals(True, "true") == kinds.MATCH
    assert _field_equals(1, "true") == kinds.MISMATCH
    assert _field_equals("true", "true") == kinds.MISMATCH
    assert _field_equals(False, "true") == kinds.MISMATCH
    assert _field_equals(204, "204") == kinds.MATCH
    assert _field_equals("204", "204") == kinds.MISMATCH
    assert _field_equals(True, "204") == kinds.MISMATCH
    assert _field_equals("enabled", "enabled") == kinds.MATCH
    assert _field_equals("disabled", "enabled") == kinds.MISMATCH
    assert _field_equals(1, "1.5") == kinds.NOT_COMPARABLE
    assert _field_equals(1, None) == kinds.NOT_COMPARABLE

    assert kinds.field_at_least(True, {"threshold": 1}) == kinds.NOT_COMPARABLE
    assert kinds.field_at_least(2, {"threshold": True}) == kinds.NOT_COMPARABLE
    assert kinds.field_at_least(2, {"threshold": 1}) == kinds.MATCH
    assert kinds.field_at_least(0, {"threshold": 1}) == kinds.MISMATCH


def test_a_bool_is_never_an_integer() -> None:
    assert kinds.field_equals(True, {"expected": "1"}) == kinds.MISMATCH
    assert kinds.field_equals(False, {"expected": "0"}) == kinds.MISMATCH
    assert kinds.field_equals(1, {"expected": "true"}) == kinds.MISMATCH
    assert kinds.field_equals(0, {"expected": "false"}) == kinds.MISMATCH
    assert kinds.field_equals(1, {"expected": "1"}) == kinds.MATCH
    assert kinds.field_equals(True, {"expected": "true"}) == kinds.MATCH
    assert kinds.field_at_least(True, {"threshold": 0}) == kinds.NOT_COMPARABLE
    assert kinds.field_at_least(False, {"threshold": 0}) == kinds.NOT_COMPARABLE
    assert kinds.field_at_least(1, {"threshold": False}) == kinds.NOT_COMPARABLE
    assert kinds.field_in_set(True, {"members": ["True"]}) == kinds.NOT_COMPARABLE
    assert kinds.field_in_set(1, {"members": ["1"]}) == kinds.NOT_COMPARABLE


def test_aggregation_over_an_empty_collection_never_matches() -> None:
    for empty in ([], ()):
        assert kinds.aggregate(empty, kinds.EVERY) == kinds.MISMATCH
        assert kinds.aggregate(empty, kinds.ANY) == kinds.MISMATCH
    assert kinds.aggregate([], "NOT_AN_AGGREGATION") == kinds.NOT_COMPARABLE

    match, mismatch, unreadable = kinds.MATCH, kinds.MISMATCH, kinds.NOT_COMPARABLE
    assert kinds.aggregate([match, match], kinds.EVERY) == match
    assert kinds.aggregate([match, mismatch], kinds.EVERY) == mismatch
    assert kinds.aggregate([mismatch, mismatch], kinds.EVERY) == mismatch
    assert kinds.aggregate([match, mismatch], kinds.ANY) == match
    assert kinds.aggregate([mismatch, mismatch], kinds.ANY) == mismatch
    assert kinds.aggregate((match,), kinds.ANY) == match
    for aggregation in kinds.AGGREGATIONS:
        assert kinds.aggregate([match, unreadable], aggregation) == unreadable
        assert kinds.aggregate([unreadable], aggregation) == unreadable
        assert kinds.aggregate([mismatch, unreadable, match], aggregation) == unreadable


def test_compare_dispatches_through_module_globals(monkeypatch: pytest.MonkeyPatch) -> None:
    criterion = {"expected": "true"}
    assert kinds.compare(kinds.FIELD_EQUALS, True, criterion) == kinds.MATCH

    def stub(_observed: object, _criterion: object) -> str:
        return kinds.MISMATCH

    monkeypatch.setattr(kinds, "field_equals", stub)
    assert kinds.compare(kinds.FIELD_EQUALS, True, criterion) == kinds.MISMATCH
    monkeypatch.undo()

    assert kinds.compare(kinds.FIELD_EQUALS, True, criterion) == kinds.MATCH
    assert kinds.compare("NOT_A_KIND", True, criterion) == kinds.NOT_COMPARABLE


def test_the_verdict_and_kind_tokens_are_not_outcome_tokens() -> None:
    outcomes = set(contracts.CONTROL_OUTCOMES)
    assert outcomes
    for group in (kinds.VERDICTS, kinds.COMPARISON_KINDS, kinds.AGGREGATIONS):
        assert group
        assert outcomes.isdisjoint(group), sorted(outcomes & set(group))


def test_the_kinds_are_pure() -> None:
    def snapshot() -> dict:
        return {name: value for name, value in vars(kinds).items() if not name.startswith("__")}

    before = snapshot()
    for kind, observed, criterion, expected in sc.KIND_CASES:
        observed_copy = copy.deepcopy(observed)
        criterion_copy = copy.deepcopy(criterion)
        first = kinds.compare(kind, observed, criterion)
        second = kinds.compare(kind, observed, criterion)
        assert first == second == expected
        assert observed == observed_copy and criterion == criterion_copy
    verdicts = [kinds.MATCH, kinds.MISMATCH]
    kinds.aggregate(verdicts, kinds.EVERY)
    assert verdicts == [kinds.MATCH, kinds.MISMATCH]
    after = snapshot()
    assert before.keys() == after.keys()
    assert all(before[name] is after[name] for name in before), [
        name for name in before if before[name] is not after[name]
    ]
