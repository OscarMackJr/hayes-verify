"""EREAD-01 and SC1 (plan 61-01): the EMS 2.0.3 decision reader and its consumption rules.

It tests `hayes_verify.ems_v2_decision_reader` over the vendored v2 copy and the Phase 60 record,
and over synthetic throwaway repositories written under pytest's `tmp_path` (D22-08): the three
consumption rules (NO_RULE_WILL_BE_PUBLISHED is a decision, NOT_YET_DECIDED is undecided, UNKNOWN
never yields NOT_APPLICABLE), that every result follows the copy's resolution rows, and that every
shape problem refuses the whole read. Each refusal rule DR01-DR22 has an in-memory load-bearing leg:
the control is clean, a mutant arms the rule and trips only it, the rule is disarmed through
`monkeypatch.context()` on `REFUSAL_RULES`, then restored. It reads no planning record and rules
on nothing.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_ems_v2_decision_reader.py
"""

from __future__ import annotations

import ast
import hashlib
import itertools
import json
from collections.abc import Callable
from functools import lru_cache
from pathlib import Path
from typing import Final

import pytest

import hayes_verify.ems_v2_decision_reader as reader

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
STATES: Final[tuple[str, ...]] = ("KNOWN_TRUE", "KNOWN_FALSE", "UNKNOWN")
FACTS: Final[tuple[str, ...]] = (
    "production",
    "internet_exposed",
    "contains_customer_data",
    "ai_enabled",
    "owner",
    "tier",
    "service_criticality",
    "data_classification",
)
RULE_FIELDS: Final[tuple[str, ...]] = FACTS[:4]
NO_RULE: Final[str] = "NO_RULE_WILL_BE_PUBLISHED"
NOT_YET: Final[str] = "NOT_YET_DECIDED"
PUBLISHED: Final[str] = "RULE_PUBLISHED"
APPLICABLE: Final[str] = "APPLICABLE"
NOT_APPLICABLE: Final[str] = "NOT_APPLICABLE"
UNRESOLVED: Final[str] = "APPLICABILITY_UNRESOLVED"
ALWAYS: Final[str] = "ALWAYS"
ALL_MET: Final[str] = "ALL_NAMED_FIELDS_KNOWN_AND_ALL_CONDITIONS_MET"
NOT_ALL_MET: Final[str] = "ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET"
ANY_UNKNOWN: Final[str] = "ANY_NAMED_FIELD_UNKNOWN"

# Pre-registered figures (61-01 Common rules), literals, never derived from the reader.
ALL_IDS: Final[tuple[str, ...]] = tuple(f"EMS-CTRL-{n:03d}" for n in range(1, 81))
NO_RULE_IDS: Final[tuple[str, ...]] = tuple(
    f"EMS-CTRL-{n:03d}"
    for n in (9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 33, 42, 62, 75, 79)
)
RULE_IDS: Final[tuple[str, ...]] = ("EMS-CTRL-030", "EMS-CTRL-039", "EMS-CTRL-052")
NOT_YET_IDS: Final[tuple[str, ...]] = tuple(
    cid for cid in ALL_IDS if cid not in NO_RULE_IDS and cid not in RULE_IDS
)
PRODUCTION_RULE: Final[str] = (
    '{"combination":"ALL_CONDITIONS_MUST_MATCH",'
    '"conditions":[{"field":"production","state":"KNOWN_FALSE"}]}'
)
AI_RULE: Final[str] = (
    '{"combination":"ALL_CONDITIONS_MUST_MATCH",'
    '"conditions":[{"field":"ai_enabled","state":"KNOWN_FALSE"}]}'
)
RULE_TEXTS: Final[dict[str, str]] = {
    "EMS-CTRL-030": PRODUCTION_RULE,
    "EMS-CTRL-039": PRODUCTION_RULE,
    "EMS-CTRL-052": AI_RULE,
}
STATE_COUNTS: Final[dict[str, int]] = {PUBLISHED: 3, NO_RULE: 18, NOT_YET: 59}
# The six semantics flags beyond the two of plan 61-01 (WR61-02, plan 61-06).
NEW_FLAGS: Final[tuple[str, ...]] = (
    "no_short_circuit",
    "unknown_is_not_not_applicable",
    "field_may_appear_once",
    "absence_of_evidence_is_not_not_applicable",
    "requires_explicit_controlled_rule",
    "per_control_default_describes_result_absent_a_decision",
)

Inputs = reader.ReaderInputs
Mutate = Callable[[reader.ReaderInputs], reader.ReaderInputs]
Edit = Callable[[dict], None]


def git_blob_id(data: bytes) -> str:
    """The git blob object id of `data` (as `tests/test_ems_v2_pin_copy.py::git_blob_id`)."""
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()


def _has_tag(problems: list[str], tag: str) -> bool:
    return any(problem.startswith(tag + ":") for problem in problems)


@lru_cache(maxsize=1)
def real_inputs() -> reader.ReaderInputs:
    return reader.load_inputs(REPO_ROOT)


def _with_bytes(inputs: Inputs, **fields: object) -> Inputs:
    return inputs._replace(**fields)


def _with_doc(inputs: Inputs, edit: Edit) -> Inputs:
    """The copy edited in memory, re-serialised, with the sidecar recomputed for the new bytes."""
    doc = json.loads(inputs.authority_bytes)
    edit(doc)
    data = (json.dumps(doc, indent=2, sort_keys=True) + "\n").encode("utf-8")
    sidecar = (git_blob_id(data) + "\n").encode("ascii")
    return _with_bytes(inputs, authority_bytes=data, sidecar_bytes=sidecar)


def _with_record(inputs: Inputs, edit: Edit) -> Inputs:
    """The record edited in memory, re-serialised with its key order kept."""
    record = json.loads(inputs.record_bytes)
    edit(record)
    data = (json.dumps(record, indent=2) + "\n").encode("utf-8")
    return _with_bytes(inputs, record_bytes=data)


def _throwaway_repo(tmp_path: Path, inputs: Inputs) -> Path:
    """The four inputs written at their loader paths under `tmp_path` (a D22-08 throwaway repo)."""
    for relative, data in (
        (reader.AUTHORITY_PATH, inputs.authority_bytes),
        (reader.SIDECAR_PATH, inputs.sidecar_bytes),
        (reader.RECORD_PATH, inputs.record_bytes),
        (reader.SCHEMA_PATH, inputs.schema_bytes),
    ):
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return tmp_path


def _read_in_repo(tmp_path: Path, inputs: Inputs) -> reader.DecisionRead:
    return reader.read_decisions(reader.load_inputs(_throwaway_repo(tmp_path, inputs)))


def _facts(inputs: Inputs | None = None, **changes: str) -> Inputs:
    """The record with the named facts changed."""

    def edit(record: dict) -> None:
        for name, state in changes.items():
            assert name in record["facts"], name
            record["facts"][name] = state

    return _with_record(inputs or real_inputs(), edit)


def _all_facts(state: str) -> Inputs:
    return _facts(**{name: state for name in FACTS})


def _results(read: reader.DecisionRead) -> dict[str, tuple[str, str, str]]:
    return {
        d.control_id: (d.decision_state, d.resolution_condition, d.result)
        for d in read.decisions
    }


def _counts(read: reader.DecisionRead) -> tuple[int, int, int]:
    """(unresolved, applicable, not applicable)."""
    counts = dict(read.result_counts)
    return (counts[UNRESOLVED], counts[APPLICABLE], counts[NOT_APPLICABLE])


def _control(doc: dict, control_id: str) -> dict:
    for control in doc["controls"]:
        if control["control_id"] == control_id:
            return control
    raise AssertionError(control_id)


def _first_in_state(doc: dict, state: str) -> dict:
    for control in doc["controls"]:
        if control["not_applicable_decision_state"] == state:
            return control
    raise AssertionError(state)


def _row(doc: dict, state: str, condition: str) -> dict:
    for row in doc["not_applicable_semantics"]["resolution"]:
        if row["decision_state"] == state and row["condition"] == condition:
            return row
    raise AssertionError((state, condition))


def _assert_load_bearing(monkeypatch: pytest.MonkeyPatch, tag: str, mutate: Mutate) -> None:
    """Control clean, armed (and only this tag), refused, disarmed, restored (61-01 Common)."""
    control = reader.reader_problems(real_inputs())
    assert not _has_tag(control, tag), control
    mutant = mutate(real_inputs())
    assert mutant != real_inputs()
    armed = reader.reader_problems(mutant)
    assert armed, tag
    assert all(problem.startswith(tag + ":") for problem in armed), armed
    with pytest.raises(reader.DecisionReaderRefusal) as caught:
        reader.read_decisions(mutant)
    assert tag + ":" in str(caught.value)
    with monkeypatch.context() as patch:
        patch.setitem(reader.REFUSAL_RULES, tag, lambda parsed: [])
        assert not _has_tag(reader.reader_problems(mutant), tag)
    assert _has_tag(reader.reader_problems(mutant), tag)


# --- consumption rules over the real copy and throwaway repositories -----------------------------


def test_the_real_copy_and_record_have_no_problem() -> None:
    assert reader.reader_problems(real_inputs()) == []


def test_no_rule_published_is_a_decision_never_not_applicable(tmp_path: Path) -> None:
    read = _read_in_repo(tmp_path, _all_facts("KNOWN_FALSE"))
    results = _results(read)
    for cid in NO_RULE_IDS:
        assert results[cid] == (NO_RULE, ALWAYS, APPLICABLE), cid
    assert _counts(read) == (59, 18, 3)
    assert [cid for cid, row in results.items() if row[0] == NO_RULE] == list(NO_RULE_IDS)
    assert all(row[2] != NOT_APPLICABLE for row in results.values() if row[0] == NO_RULE)


def test_not_yet_decided_shows_undecided(tmp_path: Path) -> None:
    for index, state in enumerate(STATES):
        read = _read_in_repo(tmp_path / str(index), _all_facts(state))
        results = _results(read)
        assert [cid for cid, row in results.items() if row[0] == NOT_YET] == list(NOT_YET_IDS)
        for cid in NOT_YET_IDS:
            assert results[cid] == (NOT_YET, ALWAYS, UNRESOLVED), (state, cid)


def test_unknown_named_field_is_unresolved(tmp_path: Path) -> None:
    read = _read_in_repo(tmp_path, _facts(production="UNKNOWN"))
    results = _results(read)
    for cid in ("EMS-CTRL-030", "EMS-CTRL-039"):
        assert results[cid] == (PUBLISHED, ANY_UNKNOWN, UNRESOLVED), cid
    assert results["EMS-CTRL-052"] == (PUBLISHED, NOT_ALL_MET, APPLICABLE)
    assert _counts(read) == (61, 19, 0)


def test_unknown_named_field_is_unresolved_even_when_another_condition_fails(
    tmp_path: Path,
) -> None:
    production = {"field": "production", "state": "KNOWN_FALSE"}
    ai_enabled = {"field": "ai_enabled", "state": "KNOWN_FALSE"}
    facts = _facts(production="KNOWN_TRUE", ai_enabled="UNKNOWN")
    for index, order in enumerate(([production, ai_enabled], [ai_enabled, production])):

        def edit(doc: dict, order: list[dict] = order) -> None:
            _control(doc, "EMS-CTRL-030")["not_applicable_rule"]["conditions"] = order

        read = _read_in_repo(tmp_path / str(index), _with_doc(facts, edit))
        assert _results(read)["EMS-CTRL-030"] == (PUBLISHED, ANY_UNKNOWN, UNRESOLVED), index


def test_unknown_never_resolves_to_not_applicable() -> None:
    doc = json.loads(real_inputs().authority_bytes)
    named = {
        control["control_id"]: [c["field"] for c in control["not_applicable_rule"]["conditions"]]
        for control in doc["controls"]
        if control["not_applicable_rule"] is not None
    }
    assert sorted(named) == list(RULE_IDS)
    seen_not_applicable = 0
    assignments = list(itertools.product(STATES, repeat=len(RULE_FIELDS)))
    assert len(assignments) == 81
    for assignment in assignments:
        facts = dict(zip(RULE_FIELDS, assignment, strict=True))
        read = reader.read_decisions(_facts(**facts))
        for decision in read.decisions:
            if decision.decision_state != PUBLISHED:
                assert decision.result != NOT_APPLICABLE, (assignment, decision)
                continue
            if any(facts[field] == "UNKNOWN" for field in named[decision.control_id]):
                assert decision.result != NOT_APPLICABLE, (assignment, decision)
                assert decision.result == UNRESOLVED, (assignment, decision)
            seen_not_applicable += decision.result == NOT_APPLICABLE
    assert seen_not_applicable > 0


def test_rule_published_all_conditions_met_is_not_applicable(tmp_path: Path) -> None:
    read = _read_in_repo(tmp_path, _facts(production="KNOWN_FALSE", ai_enabled="KNOWN_FALSE"))
    results = _results(read)
    for cid in RULE_IDS:
        assert results[cid] == (PUBLISHED, ALL_MET, NOT_APPLICABLE), cid


def test_rule_published_not_all_conditions_met_is_applicable(tmp_path: Path) -> None:
    read = _read_in_repo(tmp_path, real_inputs())
    results = _results(read)
    for cid in RULE_IDS:
        assert results[cid] == (PUBLISHED, NOT_ALL_MET, APPLICABLE), cid
    assert _counts(read) == (59, 21, 0)
    assert dict(read.state_counts) == STATE_COUNTS
    assert [d.control_id for d in read.decisions] == list(ALL_IDS)
    for decision in read.decisions:
        assert decision.not_applicable_rule == RULE_TEXTS.get(decision.control_id, "none")
        assert decision.default_applicability_result == UNRESOLVED
    record = json.loads(real_inputs().record_bytes)
    assert read.target_commit == record["target"]["commit"]
    assert read.target_repository == record["target"]["repository"]
    assert read.facts == tuple(record["facts"].items())
    assert read.authority_blob == real_inputs().sidecar_bytes.decode("ascii")[:40]
    assert read.authority_path == reader.AUTHORITY_PATH
    assert read.record_path == reader.RECORD_PATH
    assert read.authority_version == "2.0.3"


def test_the_result_follows_the_copy_resolution_rows() -> None:
    doc = json.loads(real_inputs().authority_bytes)
    vocabulary = doc["applicability_vocabulary"]
    reach = {
        ("NOT_YET_DECIDED", ALWAYS): real_inputs(),
        (NO_RULE, ALWAYS): real_inputs(),
        (PUBLISHED, ALL_MET): _facts(production="KNOWN_FALSE", ai_enabled="KNOWN_FALSE"),
        (PUBLISHED, NOT_ALL_MET): real_inputs(),
        (PUBLISHED, ANY_UNKNOWN): _facts(production="UNKNOWN"),
    }
    assert len(doc["not_applicable_semantics"]["resolution"]) == 5
    for row in doc["not_applicable_semantics"]["resolution"]:
        pair = (row["decision_state"], row["condition"])
        facts = reach[pair]
        base = _results(reader.read_decisions(facts))
        new = vocabulary[(vocabulary.index(row["result"]) + 1) % len(vocabulary)]
        assert new != row["result"]

        def edit(mutant: dict, pair: tuple[str, str] = pair, new: str = new) -> None:
            _row(mutant, *pair)["result"] = new

        under = [cid for cid, value in base.items() if value[:2] == pair]
        assert under, pair
        with pytest.raises(reader.DecisionReaderRefusal) as caught:
            reader.read_decisions(_with_doc(facts, edit))
        assert len(caught.value.problems) == 1, caught.value.problems
        assert caught.value.problems[0].startswith("DR13:"), caught.value.problems


def test_the_result_follows_the_copy_rows_with_dr13_disarmed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    doc = json.loads(real_inputs().authority_bytes)
    vocabulary = doc["applicability_vocabulary"]
    reach = {
        ("NOT_YET_DECIDED", ALWAYS): real_inputs(),
        (NO_RULE, ALWAYS): real_inputs(),
        (PUBLISHED, ALL_MET): _facts(production="KNOWN_FALSE", ai_enabled="KNOWN_FALSE"),
        (PUBLISHED, NOT_ALL_MET): real_inputs(),
        (PUBLISHED, ANY_UNKNOWN): _facts(production="UNKNOWN"),
    }
    under_counts = {
        ("NOT_YET_DECIDED", ALWAYS): 59,
        (NO_RULE, ALWAYS): 18,
        (PUBLISHED, ALL_MET): 3,
        (PUBLISHED, NOT_ALL_MET): 3,
        (PUBLISHED, ANY_UNKNOWN): 2,
    }
    rows = doc["not_applicable_semantics"]["resolution"]
    assert len(rows) == 5
    for row in rows:
        pair = (row["decision_state"], row["condition"])
        facts = reach[pair]
        base = _results(reader.read_decisions(facts))
        new = vocabulary[(vocabulary.index(row["result"]) + 1) % len(vocabulary)]
        assert new != row["result"]

        def edit(mutant: dict, pair: tuple[str, str] = pair, new: str = new) -> None:
            _row(mutant, *pair)["result"] = new

        rotated = _with_doc(facts, edit)
        with monkeypatch.context() as patch:
            patch.setitem(reader.REFUSAL_RULES, "DR13", lambda parsed: [])
            changed = _results(reader.read_decisions(rotated))
        under = [cid for cid, value in base.items() if value[:2] == pair]
        assert len(under) == under_counts[pair], (pair, len(under))
        for cid, value in base.items():
            if value[:2] == pair:
                assert changed[cid] == (*pair, new), (pair, cid)
            else:
                assert changed[cid] == value, (pair, cid)
        with pytest.raises(reader.DecisionReaderRefusal):
            reader.read_decisions(rotated)


def test_prerequisites_unknown_treatment_and_default_are_shown_not_applied() -> None:
    def edit(doc: dict) -> None:
        for control in doc["controls"]:
            control["classification_unknown_treatment"] = APPLICABLE
            control["default_applicability_result"] = NOT_APPLICABLE

    base = reader.read_decisions(real_inputs())
    mutant = reader.read_decisions(_with_doc(real_inputs(), edit))
    assert len(mutant.decisions) == 80
    assert [d.result for d in mutant.decisions] == [d.result for d in base.decisions]
    assert all(d.default_applicability_result == NOT_APPLICABLE for d in mutant.decisions)
    assert mutant.unknown_treatment == APPLICABLE
    assert base.unknown_treatment == UNRESOLVED
    assert base.prerequisites == FACTS


def test_unparsable_inputs_are_refused() -> None:
    inputs = real_inputs()
    cases = (
        _with_bytes(inputs, authority_bytes=b"\xff"),
        _with_bytes(inputs, record_bytes=b"{"),
        _with_bytes(inputs, schema_bytes=b"[]"),
        _with_bytes(inputs, authority_bytes=b"\xef\xbb\xbf" + inputs.authority_bytes),
    )
    for mutant in cases:
        problems = reader.reader_problems(mutant)
        assert len(problems) == 1 and problems[0].startswith("DR00:"), problems
        with pytest.raises(reader.DecisionReaderRefusal) as caught:
            reader.read_decisions(mutant)
        assert caught.value.problems == tuple(problems)


def _nested(depth: int) -> bytes:
    """`depth` nested JSON objects around the number 1 (the number one level below the last)."""
    return b'{"a":' * depth + b"1" + b"}" * depth


def test_duplicate_keys_and_non_json_constants_are_refused() -> None:
    """WR61-05: a repeated key is refused, never collapsed; NaN is refused, never accepted."""
    inputs = real_inputs()

    def authority_text(old: str, new: str) -> Inputs:
        text = inputs.authority_bytes.decode("utf-8")
        assert old in text, old
        data = text.replace(old, new, 1).encode("utf-8")
        sidecar = (git_blob_id(data) + "\n").encode("ascii")
        return _with_bytes(inputs, authority_bytes=data, sidecar_bytes=sidecar)

    def record_text(old: str, new: str) -> Inputs:
        text = inputs.record_bytes.decode("utf-8")
        assert old in text, old
        return _with_bytes(inputs, record_bytes=text.replace(old, new, 1).encode("utf-8"))

    state = '"not_applicable_decision_state": '
    cases = (
        authority_text(
            state + '"' + NO_RULE + '"',
            state + '"' + NOT_YET + '", ' + state + '"' + NO_RULE + '"',
        ),
        authority_text('"min_conditions": 1', '"min_conditions": 1, "x_nan": NaN'),
        record_text('"facts": {', '"facts": {"owner": "UNKNOWN", '),
    )
    for mutant in cases:
        assert mutant != inputs
        problems = reader.reader_problems(mutant)
        assert len(problems) == 1 and problems[0].startswith(
            ("DR00: authority:", "DR00: record:")
        ), problems
        with pytest.raises(reader.DecisionReaderRefusal) as caught:
            reader.read_decisions(mutant)
        assert caught.value.problems == tuple(problems)


def test_deeply_nested_inputs_are_refused() -> None:
    """WR61-06: nesting deeper than 32 levels is refused at DR00; no RecursionError leaves."""
    inputs = real_inputs()
    fields = ("authority_bytes", "record_bytes", "schema_bytes")
    cases = [_with_bytes(inputs, **{field: _nested(2000)}) for field in fields]
    cases += [_with_bytes(inputs, **{field: _nested(200000)}) for field in fields]
    cases.append(_with_bytes(inputs, authority_bytes=_nested(32)))
    for mutant in cases:
        problems = reader.reader_problems(mutant)
        assert len(problems) == 1 and problems[0].startswith("DR00:"), problems
        with pytest.raises(reader.DecisionReaderRefusal) as caught:
            reader.read_decisions(mutant)
        assert caught.value.problems == tuple(problems)
    bound = reader.reader_problems(_with_bytes(inputs, authority_bytes=_nested(31)))
    assert not any(problem.startswith("DR00:") for problem in bound), bound


def test_reader_inputs_of_the_wrong_type_are_refused() -> None:
    """WR61R2-03: a `ReaderInputs` field of the wrong type is refused at DR00 before anything is
    read, so a path that is not a str can no longer forge a header line."""
    inputs = real_inputs()
    forged = "\nresult_" + NOT_APPLICABLE + ": 80"
    cases = (
        ("authority_path", _with_bytes(inputs, authority_path=Path("docs/x.json" + forged))),
        ("record_path", _with_bytes(inputs, record_path=Path(reader.RECORD_PATH + forged))),
        ("record_path", _with_bytes(inputs, record_path=None)),
        ("authority_bytes", _with_bytes(inputs, authority_bytes=inputs.authority_bytes.decode())),
        ("schema_bytes", _with_bytes(inputs, schema_bytes=memoryview(inputs.schema_bytes))),
        ("record_bytes", _with_bytes(inputs, record_bytes=bytearray(inputs.record_bytes))),
        ("sidecar_bytes", _with_bytes(inputs, sidecar_bytes=inputs.sidecar_bytes.decode())),
    )
    for field, mutant in cases:
        kind = "str" if field.endswith("_path") else "bytes"
        with pytest.raises(reader.DecisionReaderRefusal) as caught:
            reader.read_decisions(mutant)
        problems = list(caught.value.problems)
        assert problems == [f"DR00: {field} is not {kind}"], problems
        assert reader.reader_problems(mutant) == problems


def test_the_input_type_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """WR61R2-03: the DR00 type check alone refuses a path that is not a str. Disarmed in memory,
    the same input renders a forged `result_` line above the real one; restored, it is refused."""
    forged_line = "result_" + NOT_APPLICABLE + ": 80"
    mutant = _with_bytes(real_inputs(), record_path=Path(reader.RECORD_PATH + "\n" + forged_line))
    assert reader.reader_problems(real_inputs()) == []
    with pytest.raises(reader.DecisionReaderRefusal, match="^DR00: record_path is not str$"):
        reader.read_decisions(mutant)
    with monkeypatch.context() as patch:
        patch.setattr(reader, "_input_type_problems", lambda inputs: [])
        view = reader.render_decision_view(reader.read_decisions(mutant))
    lines = view.decode("ascii").split("\n")
    assert forged_line in lines, lines
    assert lines.index(forged_line) < lines.index("result_" + NOT_APPLICABLE + ": 0"), lines
    with pytest.raises(reader.DecisionReaderRefusal, match="^DR00: record_path is not str$"):
        reader.read_decisions(mutant)


def _forged_inputs() -> Inputs:
    """The real inputs with the NO_RULE_WILL_BE_PUBLISHED row sent to NOT_APPLICABLE (the sidecar
    recomputed) and a forged `result_` line after each path. Passed as itself it is refused."""

    def edit(doc: dict) -> None:
        _row(doc, NO_RULE, ALWAYS)["result"] = NOT_APPLICABLE

    forged = "\nresult_" + NOT_APPLICABLE + ": 80"
    mutant = _with_doc(real_inputs(), edit)
    return _with_bytes(
        mutant,
        authority_path=reader.AUTHORITY_PATH + forged,
        record_path=reader.RECORD_PATH + forged,
    )


def _lying_inputs(name: str, reads: dict[str, int], limits: dict[str, int]) -> Inputs:
    """An instance of a `ReaderInputs` subclass `name` whose six fields are properties, each read
    counted in `reads`: a field named in `limits` gives the real value for its first `limits[field]`
    reads and the `_forged_inputs()` value after that; any other field always gives the real value
    (the CR61R3-01 probe shapes: exact bytes and exact str on every read)."""
    honest, later = real_inputs(), _forged_inputs()

    def field(index: int, field_name: str) -> property:
        def value(self: object) -> object:
            reads[field_name] = reads.get(field_name, 0) + 1
            limit = limits.get(field_name, reads[field_name])
            return (honest if reads[field_name] <= limit else later)[index]

        return property(value)

    body = {key: field(index, key) for index, key in enumerate(reader.ReaderInputs._fields)}
    return type(name, (reader.ReaderInputs,), body)(*honest)


def test_inputs_that_are_not_exactly_reader_inputs_are_refused() -> None:
    """WR61R3-01, CR61R3-01: only an exact `ReaderInputs` is read. A subclass (whose fields may
    answer a later read differently), a duck type, a plain tuple and None are each refused at DR00
    with exactly one problem before any field is read: never an AttributeError, never a read. An
    exact `ReaderInputs` with 0, 5 or 7 slots is refused the same way, never an IndexError."""
    inputs = real_inputs()
    reads: dict[str, int] = {}
    every = {key: 1 for key in reader.ReaderInputs._fields}
    cases = (
        ("Plain", type("Plain", (reader.ReaderInputs,), {})(*inputs)),
        ("Nth", _lying_inputs("Nth", reads, {"authority_bytes": 4})),
        ("C4", _lying_inputs("C4", reads, {"record_path": 2})),
        ("Lying", _lying_inputs("Lying", reads, every)),
        ("Duck", type("Duck", (), inputs._asdict())()),
        ("tuple", tuple(inputs)),
        ("NoneType", None),
    )
    for name, mutant in cases:
        with pytest.raises(reader.DecisionReaderRefusal) as caught:
            reader.read_decisions(mutant)
        problems = list(caught.value.problems)
        assert problems == [f"DR00: inputs is not a ReaderInputs ({name!a})"], problems
        assert reader.reader_problems(mutant) == problems
    assert reads == {}, reads
    slots = tuple(inputs) + (inputs.record_path,)
    for size in (0, 5, 7):
        short = tuple.__new__(reader.ReaderInputs, slots[:size])
        with pytest.raises(reader.DecisionReaderRefusal) as caught:
            reader.read_decisions(short)
        problems = list(caught.value.problems)
        assert problems == [f"DR00: inputs holds {size} fields, not 6"], problems
        assert reader.reader_problems(short) == problems


def test_the_input_container_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """WR61R3-01: the DR00 container check alone refuses an argument that is not exactly a
    `ReaderInputs`. Disarmed in memory, a plain subclass is read and None raises AttributeError (the
    finding's non-refusal exception); restored, both are refused again."""
    plain = type("Plain", (reader.ReaderInputs,), {})(*real_inputs())
    assert reader.reader_problems(real_inputs()) == []
    for name, mutant in (("Plain", plain), ("NoneType", None)):
        with pytest.raises(reader.DecisionReaderRefusal) as caught:
            reader.read_decisions(mutant)
        assert caught.value.problems == (f"DR00: inputs is not a ReaderInputs ({name!a})",)
    with monkeypatch.context() as patch:
        patch.setattr(reader, "_input_container_problems", lambda inputs: [])
        view = reader.render_decision_view(reader.read_decisions(plain))
        with pytest.raises(AttributeError):
            reader.read_decisions(None)
    assert view == reader.render_decision_view(reader.read_decisions(real_inputs()))
    for mutant in (plain, None):
        with pytest.raises(reader.DecisionReaderRefusal, match="^DR00: inputs is not a Reader"):
            reader.read_decisions(mutant)


def test_each_input_field_is_read_once(monkeypatch: pytest.MonkeyPatch) -> None:
    """CR61R3-01: the rules and the read share one snapshot of the input, each field read once.
    Armed, a subclass whose every field answers each later read with a forged copy is refused
    before any field is read. With the container check disarmed in memory it is read as the real
    copy (the same view bytes), each field read exactly once per call; restored, refused again."""
    reads: dict[str, int] = {}
    once_each = {key: 1 for key in reader.ReaderInputs._fields}
    lying = _lying_inputs("Lying", reads, once_each)
    with pytest.raises(reader.DecisionReaderRefusal) as caught:
        reader.read_decisions(lying)
    assert caught.value.problems == ("DR00: inputs is not a ReaderInputs ('Lying')",), caught.value
    assert reads == {}, reads
    expected = reader.render_decision_view(reader.read_decisions(real_inputs()))
    with monkeypatch.context() as patch:
        patch.setattr(reader, "_input_container_problems", lambda inputs: [])
        assert reader.reader_problems(lying) == []
        assert reads == once_each, reads
        reads.clear()
        view = reader.render_decision_view(reader.read_decisions(lying))
        assert reads == once_each, reads
    assert view == expected
    reads.clear()
    with pytest.raises(reader.DecisionReaderRefusal, match="^DR00: inputs is not a ReaderInputs"):
        reader.read_decisions(lying)
    assert reads == {}, reads


class _RaisingRepr(str):
    """A str whose `__repr__` raises (WR61R4-01)."""

    def __repr__(self) -> str:
        raise RuntimeError("the repr of the class name was read")


class _LineRepr(str):
    """A str whose `__repr__` holds a line break and a forged problem line (WR61R4-01)."""

    def __repr__(self) -> str:
        return "'X'\nDR13: forged problem line"


def _raise_on_name_read() -> object:
    raise RuntimeError("the metaclass __name__ was read")


def _raise_on_repr_read() -> object:
    raise RuntimeError("the metaclass __repr__ was read")


def _hostile_metaclass_inputs(name: Callable[[], object], module: object = "hostile") -> object:
    """An instance of a class `Hostile` in module `module` whose metaclass defines `__name__` as a
    property returning `name()` and a `__repr__` that raises (WR61R4-01): it is not a
    `ReaderInputs`, and a read of its name or repr through the metaclass runs that code."""
    body = {"__name__": property(lambda cls: name()), "__repr__": lambda cls: _raise_on_repr_read()}
    meta = type("Meta", (type,), body)
    return meta("Hostile", (), {"__module__": module})()


def test_a_class_name_its_metaclass_controls_is_never_read() -> None:
    """WR61R4-01: the DR00 container problem never reads a class name through the argument's
    metaclass. A metaclass whose `__name__` raises, whose `__name__` has a repr that raises or holds
    a line break, and whose `__repr__` raises is refused by both entry points with exactly one DR00
    problem naming the class as `type.__repr__` does, on one line; a module name holding a line
    break or a str subclass is escaped or copied, never run: never a RuntimeError, never a
    second line."""
    expected = "DR00: inputs is not a ReaderInputs (\"<class 'hostile.Hostile'>\")"
    forged = "m" + chr(10) + "DR13: forged problem line"
    escaped = "DR00: inputs is not a ReaderInputs (" + ascii(f"<class '{forged}.Hostile'>") + ")"
    cases = (
        (expected, _hostile_metaclass_inputs(_raise_on_name_read)),
        (expected, _hostile_metaclass_inputs(lambda: _RaisingRepr("X"))),
        (expected, _hostile_metaclass_inputs(lambda: _LineRepr("X"))),
        (expected, _hostile_metaclass_inputs(_raise_on_name_read, _RaisingRepr("hostile"))),
        (escaped, _hostile_metaclass_inputs(_raise_on_name_read, forged)),
    )
    for want, mutant in cases:
        with pytest.raises(reader.DecisionReaderRefusal) as caught:
            reader.read_decisions(mutant)
        assert caught.value.problems == (want,), caught.value.problems
        assert "\n" not in str(caught.value), caught.value
        assert reader.reader_problems(mutant) == [want]


def test_a_class_name_that_is_a_str_subclass_is_copied_before_its_repr() -> None:
    """WR61R4-01: a class whose metaclass is `type` may still be named by a str subclass with its
    own `__repr__`. The DR00 problem copies the name into an exact str first, so that repr is
    never run: a `ReaderInputs` subclass and a plain class, each so named, are refused by both
    entry points with exactly one DR00 problem naming `'X'`, on one line."""
    expected = "DR00: inputs is not a ReaderInputs ('X')"
    cases = []
    for kind in (_RaisingRepr, _LineRepr):
        cases.append(type(kind("X"), (reader.ReaderInputs,), {})(*real_inputs()))
        cases.append(type(kind("X"), (), {})())
    for mutant in cases:
        with pytest.raises(reader.DecisionReaderRefusal) as caught:
            reader.read_decisions(mutant)
        assert caught.value.problems == (expected,), caught.value.problems
        assert "\n" not in str(caught.value), caught.value
        assert reader.reader_problems(mutant) == [expected]


def test_the_class_name_read_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """WR61R4-01: `_class_name_text` alone keeps the class name read safe. Armed, a hostile
    metaclass and a str-subclass name are each refused at DR00. Disarmed in memory to the round-3
    read (`__name__` through `!a`), each raises the finding's RuntimeError; restored, both are
    refused again."""
    hostile = _hostile_metaclass_inputs(_raise_on_name_read)
    named = type(_RaisingRepr("X"), (reader.ReaderInputs,), {})(*real_inputs())
    assert reader.reader_problems(real_inputs()) == []
    for mutant in (hostile, named):
        with pytest.raises(reader.DecisionReaderRefusal, match="^DR00: inputs is not a Reader"):
            reader.read_decisions(mutant)
    with monkeypatch.context() as patch:
        patch.setattr(reader, "_class_name_text", lambda kind: f"{kind.__name__!a}")
        with pytest.raises(RuntimeError, match="^the metaclass __name__ was read$"):
            reader.read_decisions(hostile)
        with pytest.raises(RuntimeError, match="^the repr of the class name was read$"):
            reader.reader_problems(named)
    for mutant in (hostile, named):
        with pytest.raises(reader.DecisionReaderRefusal, match="^DR00: inputs is not a Reader"):
            reader.read_decisions(mutant)


def test_a_refusal_lists_every_problem_and_returns_nothing() -> None:
    def edit(doc: dict) -> None:
        _first_in_state(doc, NOT_YET)["not_applicable_decision_state"] = "DEFERRED"
        _row(doc, NO_RULE, ALWAYS)["result"] = "EXEMPT"

    mutant = _with_doc(real_inputs(), edit)
    result = None
    with pytest.raises(reader.DecisionReaderRefusal) as caught:
        result = reader.read_decisions(mutant)
    assert result is None
    problems = caught.value.problems
    assert {problem.split(":")[0] for problem in problems} == {"DR03", "DR13"}
    assert "DR03:" in str(caught.value) and "DR13:" in str(caught.value)


def test_the_refusal_table_is_exactly_dr01_to_dr22() -> None:
    tags = [f"DR{n:02d}" for n in range(1, 23)]
    assert sorted(reader.REFUSAL_RULES) == tags
    tree = ast.parse(Path(__file__).read_bytes().decode("ascii"))
    legs = [
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name.endswith("_rule_is_load_bearing")
    ]
    assert len(legs) == 22
    owners: dict[str, set[str]] = {}
    for leg in legs:
        found: set[str] = set()
        for node in ast.walk(leg):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "_assert_load_bearing"
            ):
                argument = node.args[1]
                assert isinstance(argument, ast.Constant), leg.name
                found.add(argument.value)
        assert len(found) == 1, (leg.name, found)
        for tag in found:
            owners.setdefault(tag, set()).add(leg.name)
    assert sorted(owners) == tags
    assert all(len(names) == 1 for names in owners.values()), owners


def test_the_module_never_bypasses_a_check() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    tokens = ("pytest." + "sk" + "ip", "sk" + "ipif", "importorsk" + "ip", "x" + "fail")
    for token in tokens:
        assert token not in source, token


# --- the 22 load-bearing legs (in memory only) -------------------------------------------------


def _doc_mutant(edit: Edit) -> Mutate:
    return lambda inputs: _with_doc(inputs, edit)


def _sem(doc: dict) -> dict:
    return doc["not_applicable_semantics"]


def _rule_030(doc: dict) -> dict:
    return _control(doc, "EMS-CTRL-030")["not_applicable_rule"]


def test_the_semantics_keys_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_load_bearing(monkeypatch, "DR01", _doc_mutant(lambda d: _sem(d).pop("resolution")))
    _assert_load_bearing(
        monkeypatch, "DR01", _doc_mutant(lambda d: d.pop("applicability_vocabulary"))
    )
    for removed in NEW_FLAGS:

        def drop_flag(doc: dict, removed: str = removed) -> None:
            _sem(doc).pop(removed)

        _assert_load_bearing(monkeypatch, "DR01", _doc_mutant(drop_flag))

    # WR61-04 (P9c): a repeated vocabulary entry would be counted twice in the view header.
    def repeat_entry(doc: dict) -> None:
        doc["applicability_vocabulary"].append(APPLICABLE)

    _assert_load_bearing(monkeypatch, "DR01", _doc_mutant(repeat_entry))


def test_the_decision_states_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def edit(doc: dict) -> None:
        _sem(doc)["decision_states"].append("MAYBE_LATER")

    _assert_load_bearing(monkeypatch, "DR02", _doc_mutant(edit))

    def unknown_state(doc: dict) -> None:
        _sem(doc)["condition_states"].append("UNKNOWN")

    def unknown_rule(doc: dict) -> None:
        unknown_state(doc)
        _control(doc, "EMS-CTRL-052")["not_applicable_rule"]["conditions"][0]["state"] = "UNKNOWN"

    def p1_composite(inputs: Inputs) -> Inputs:
        return _facts(_with_doc(inputs, unknown_rule), ai_enabled="UNKNOWN")

    _assert_load_bearing(monkeypatch, "DR02", _doc_mutant(unknown_state))
    _assert_load_bearing(monkeypatch, "DR02", p1_composite)


def test_the_state_outside_the_three_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def edit(doc: dict) -> None:
        _first_in_state(doc, NOT_YET)["not_applicable_decision_state"] = "DEFERRED"

    _assert_load_bearing(monkeypatch, "DR03", _doc_mutant(edit))


def test_the_control_fields_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def drop_default(doc: dict) -> None:
        _first_in_state(doc, NOT_YET).pop("default_applicability_result")

    def replace_by_string(doc: dict) -> None:
        doc["controls"][0] = "EMS-CTRL-001"

    def empty(doc: dict) -> None:
        doc["controls"] = []

    def ill_typed(doc: dict) -> None:
        _first_in_state(doc, NOT_YET)["control_name"] = 7

    for edit in (drop_default, replace_by_string, empty, ill_typed):
        _assert_load_bearing(monkeypatch, "DR04", _doc_mutant(edit))


def test_the_field_outside_condition_fields_rule_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def edit(doc: dict) -> None:
        _rule_030(doc)["conditions"][0]["field"] = "region"

    _assert_load_bearing(monkeypatch, "DR05", _doc_mutant(edit))


def test_the_field_not_usable_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def edit(doc: dict) -> None:
        _sem(doc)["rule_condition_fields"].append("owner")
        _rule_030(doc)["conditions"][0]["field"] = "owner"

    _assert_load_bearing(monkeypatch, "DR06", _doc_mutant(edit))


def test_the_rule_shape_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def null_rule(doc: dict) -> None:
        _control(doc, "EMS-CTRL-030")["not_applicable_rule"] = None

    def other_combination(doc: dict) -> None:
        _rule_030(doc)["combination"] = "ANY_CONDITION"

    def no_conditions(doc: dict) -> None:
        _rule_030(doc)["conditions"] = []

    def extra_key(doc: dict) -> None:
        _rule_030(doc)["conditions"][0]["note"] = "x"

    for edit in (null_rule, other_combination, no_conditions, extra_key):
        _assert_load_bearing(monkeypatch, "DR07", _doc_mutant(edit))

    def rename_everywhere(doc: dict) -> None:
        _sem(doc)["condition_combination"] = "ANY_CONDITION_MAY_MATCH"
        for control in doc["controls"]:
            if control["not_applicable_rule"] is not None:
                control["not_applicable_rule"]["combination"] = "ANY_CONDITION_MAY_MATCH"

    def unless_key(doc: dict) -> None:
        _rule_030(doc)["unless"] = [{"field": "tier", "state": "KNOWN_TRUE"}]

    _assert_load_bearing(monkeypatch, "DR07", _doc_mutant(rename_everywhere))
    _assert_load_bearing(monkeypatch, "DR07", _doc_mutant(unless_key))


def test_the_repeated_field_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def edit(doc: dict) -> None:
        conditions = _rule_030(doc)["conditions"]
        conditions.extend(json.loads(json.dumps(conditions)))

    _assert_load_bearing(monkeypatch, "DR08", _doc_mutant(edit))


def test_the_condition_state_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def edit(doc: dict) -> None:
        _control(doc, "EMS-CTRL-052")["not_applicable_rule"]["conditions"][0]["state"] = "UNKNOWN"

    _assert_load_bearing(monkeypatch, "DR09", _doc_mutant(edit))


def test_the_rule_without_publication_rule_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def edit(doc: dict) -> None:
        rule = json.loads(json.dumps(_rule_030(doc)))
        _control(doc, "EMS-CTRL-009")["not_applicable_rule"] = rule

    _assert_load_bearing(monkeypatch, "DR10", _doc_mutant(edit))


def test_the_missing_resolution_row_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def edit(doc: dict) -> None:
        _sem(doc)["resolution"].remove(_row(doc, NO_RULE, ALWAYS))

    _assert_load_bearing(monkeypatch, "DR11", _doc_mutant(edit))


def test_the_extra_resolution_row_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def duplicate(doc: dict) -> None:
        _sem(doc)["resolution"].append(dict(_row(doc, NOT_YET, ALWAYS)))

    def extra_pair(doc: dict) -> None:
        row = dict(_row(doc, NOT_YET, ALWAYS))
        row["condition"] = ANY_UNKNOWN
        _sem(doc)["resolution"].append(row)

    for edit in (duplicate, extra_pair):
        _assert_load_bearing(monkeypatch, "DR12", _doc_mutant(edit))


def test_the_resolution_result_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def edit(doc: dict) -> None:
        _row(doc, NO_RULE, ALWAYS)["result"] = "EXEMPT"

    _assert_load_bearing(monkeypatch, "DR13", _doc_mutant(edit))
    halves = (
        ((NO_RULE, ALWAYS, NOT_APPLICABLE),),
        ((NOT_YET, ALWAYS, NOT_APPLICABLE),),
        ((PUBLISHED, ANY_UNKNOWN, NOT_APPLICABLE),),
        ((PUBLISHED, NOT_ALL_MET, NOT_APPLICABLE),),
        (
            (NOT_YET, ALWAYS, NOT_APPLICABLE),
            (NO_RULE, ALWAYS, NOT_APPLICABLE),
            (PUBLISHED, ANY_UNKNOWN, NOT_APPLICABLE),
        ),
        (
            (PUBLISHED, ALL_MET, APPLICABLE),
            (PUBLISHED, NOT_ALL_MET, NOT_APPLICABLE),
            (NO_RULE, ALWAYS, NOT_APPLICABLE),
        ),
        ((NOT_YET, ALWAYS, APPLICABLE),),
    )
    for changes in halves:

        def set_rows(doc: dict, changes: tuple[tuple[str, str, str], ...] = changes) -> None:
            for state, condition, result in changes:
                _row(doc, state, condition)["result"] = result

        _assert_load_bearing(monkeypatch, "DR13", _doc_mutant(set_rows))

    # WR61R2-02: a vocabulary entry a header key can carry is one of the 2.0.3 results; an extra
    # entry would render a `result_<entry>: 0` line no row can produce. No row is changed.
    for extra in (NOT_APPLICABLE + ":80", NOT_APPLICABLE + " ", "EXEMPT"):

        def gain_entry(doc: dict, extra: str = extra) -> None:
            doc["applicability_vocabulary"].append(extra)

        _assert_load_bearing(monkeypatch, "DR13", _doc_mutant(gain_entry))


def test_the_semantics_flags_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    for flag in ("decision_state_governs_resolved_result", "unknown_is_never_not_applicable"):

        def edit(doc: dict, flag: str = flag) -> None:
            _sem(doc)[flag] = False

        _assert_load_bearing(monkeypatch, "DR14", _doc_mutant(edit))
    for falsified in NEW_FLAGS:

        def falsify(doc: dict, falsified: str = falsified) -> None:
            _sem(doc)[falsified] = False

        _assert_load_bearing(monkeypatch, "DR14", _doc_mutant(falsify))


def test_the_record_schema_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def record_key(inputs: Inputs) -> Inputs:
        return _with_record(inputs, lambda record: record.update(note="x"))

    def schema_type(inputs: Inputs) -> Inputs:
        schema = json.loads(inputs.schema_bytes)
        schema["type"] = 7
        return _with_bytes(inputs, schema_bytes=(json.dumps(schema) + "\n").encode("utf-8"))

    _assert_load_bearing(monkeypatch, "DR15", record_key)
    _assert_load_bearing(monkeypatch, "DR15", schema_type)

    # WR61-03 (P6a, P6b): a permissive schema never lets a malformed record through.
    def permissive_empty_record(inputs: Inputs) -> Inputs:
        return _with_bytes(inputs, schema_bytes=b"{}\n", record_bytes=b"{}\n")

    def permissive_facts_list(inputs: Inputs) -> Inputs:
        record = {"target": {"repository": "x", "commit": "y"}, "facts": ["production"]}
        data = (json.dumps(record) + "\n").encode("utf-8")
        return _with_bytes(inputs, schema_bytes=b"{}\n", record_bytes=data)

    # CR61-03: a schema with another root $id is not the committed schema.
    def other_schema_id(inputs: Inputs) -> Inputs:
        schema = json.loads(inputs.schema_bytes)
        schema["$id"] = "https://example.invalid/x.json"
        return _with_bytes(inputs, schema_bytes=(json.dumps(schema) + "\n").encode("utf-8"))

    _assert_load_bearing(monkeypatch, "DR15", permissive_empty_record)
    _assert_load_bearing(monkeypatch, "DR15", permissive_facts_list)
    _assert_load_bearing(monkeypatch, "DR15", other_schema_id)

    # WR61R2-01: a schema whose own check raises (a pattern no regex engine can build) is refused
    # as DR15, never let out as an exception.
    def facts_pattern(pattern: str) -> Mutate:
        def mutate(inputs: Inputs) -> Inputs:
            schema = json.loads(inputs.schema_bytes)
            schema["properties"]["facts"]["pattern"] = pattern
            data = (json.dumps(schema) + "\n").encode("utf-8")
            return _with_bytes(inputs, schema_bytes=data)

        return mutate

    _assert_load_bearing(monkeypatch, "DR15", facts_pattern("a{4294967296}"))
    _assert_load_bearing(monkeypatch, "DR15", facts_pattern("(" * 600 + "a" + ")" * 600))


def test_the_control_order_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def duplicate_id(doc: dict) -> None:
        doc["controls"][1]["control_id"] = doc["controls"][0]["control_id"]

    def swap(doc: dict) -> None:
        controls = doc["controls"]
        controls[0], controls[1] = controls[1], controls[0]

    for edit in (duplicate_id, swap):
        _assert_load_bearing(monkeypatch, "DR16", _doc_mutant(edit))


def test_the_sidecar_form_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def upper(inputs: Inputs) -> Inputs:
        return _with_bytes(inputs, sidecar_bytes=inputs.sidecar_bytes.upper())

    def second_lf(inputs: Inputs) -> Inputs:
        return _with_bytes(inputs, sidecar_bytes=inputs.sidecar_bytes + b"\n")

    _assert_load_bearing(monkeypatch, "DR17", upper)
    _assert_load_bearing(monkeypatch, "DR17", second_lf)


def test_the_blob_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def other(inputs: Inputs) -> Inputs:
        return _with_bytes(inputs, sidecar_bytes=(git_blob_id(b"other") + "\n").encode("ascii"))

    _assert_load_bearing(monkeypatch, "DR18", other)


def test_the_uniform_prerequisites_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def drop_prerequisite(doc: dict) -> None:
        _first_in_state(doc, NOT_YET)["classification_prerequisites"].pop()

    def other_treatment(doc: dict) -> None:
        _first_in_state(doc, NOT_YET)["classification_unknown_treatment"] = APPLICABLE

    for edit in (drop_prerequisite, other_treatment):
        _assert_load_bearing(monkeypatch, "DR19", _doc_mutant(edit))


def test_the_cell_text_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    for suffix in (" | x", "\nx", " caf\u00e9"):

        def edit(doc: dict, suffix: str = suffix) -> None:
            _first_in_state(doc, NOT_YET)["control_name"] += suffix

        _assert_load_bearing(monkeypatch, "DR20", _doc_mutant(edit))

    # WR61-04 (P8a-P8e, P9a-P9b): every header value and key the view writes is checked too.
    forged = "\nresult_" + NOT_APPLICABLE + ": 80"

    def forge_authority_id(doc: dict) -> None:
        doc["authority_id"] += forged

    def version_lf(doc: dict) -> None:
        doc["version"] += "\nauthority_blob: 0"

    def version_non_ascii(doc: dict) -> None:
        doc["version"] += chr(0xE9)

    def treatment_lf(doc: dict) -> None:
        for control in doc["controls"]:
            control["classification_unknown_treatment"] += forged

    def prerequisite_comma(doc: dict) -> None:
        for control in doc["controls"]:
            control["classification_prerequisites"] = ["production, tier"]

    def treatment_non_ascii(doc: dict) -> None:
        for control in doc["controls"]:
            control["classification_unknown_treatment"] += chr(0xE9)

    def vocabulary_pipe(doc: dict) -> None:
        doc["applicability_vocabulary"].append(APPLICABLE + " | X")

    def vocabulary_non_ascii(doc: dict) -> None:
        doc["applicability_vocabulary"].append(APPLICABLE[:-1] + chr(0xE9))

    _assert_load_bearing(monkeypatch, "DR20", _doc_mutant(forge_authority_id))
    _assert_load_bearing(monkeypatch, "DR20", _doc_mutant(version_lf))
    _assert_load_bearing(monkeypatch, "DR20", _doc_mutant(version_non_ascii))
    _assert_load_bearing(monkeypatch, "DR20", _doc_mutant(treatment_lf))
    _assert_load_bearing(monkeypatch, "DR20", _doc_mutant(prerequisite_comma))
    _assert_load_bearing(monkeypatch, "DR20", _doc_mutant(treatment_non_ascii))
    _assert_load_bearing(monkeypatch, "DR20", _doc_mutant(vocabulary_pipe))
    _assert_load_bearing(monkeypatch, "DR20", _doc_mutant(vocabulary_non_ascii))

    # The record halves use the permissive schema `{}`, which the committed schema is not, so
    # only DR20 can refuse the text.
    def target_lf(inputs: Inputs) -> Inputs:
        def edit(record: dict) -> None:
            record["target"]["repository"] += forged

        return _with_record(_with_bytes(inputs, schema_bytes=b"{}\n"), edit)

    def fact_state_lf(inputs: Inputs) -> Inputs:
        def edit(record: dict) -> None:
            record["facts"]["owner"] = "KNOWN_TRUE\nx"

        return _with_record(_with_bytes(inputs, schema_bytes=b"{}\n"), edit)

    def fact_name_colon(inputs: Inputs) -> Inputs:
        def edit(record: dict) -> None:
            record["facts"]["region: 1"] = "KNOWN_TRUE"

        return _with_record(_with_bytes(inputs, schema_bytes=b"{}\n"), edit)

    _assert_load_bearing(monkeypatch, "DR20", target_lf)
    _assert_load_bearing(monkeypatch, "DR20", fact_state_lf)
    _assert_load_bearing(monkeypatch, "DR20", fact_name_colon)

    # WR61R2-03: a str loader path holding LF is DR20's (a path that is not a str is DR00's).
    def forge_path(field: str, path: str) -> Mutate:
        return lambda inputs: _with_bytes(inputs, **{field: path + forged})

    _assert_load_bearing(monkeypatch, "DR20", forge_path("authority_path", reader.AUTHORITY_PATH))
    _assert_load_bearing(monkeypatch, "DR20", forge_path("record_path", reader.RECORD_PATH))


def test_the_cr_byte_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def authority_crlf(inputs: Inputs) -> Inputs:
        data = inputs.authority_bytes.replace(b"\n", b"\r\n")
        sidecar = (git_blob_id(data) + "\n").encode("ascii")
        return _with_bytes(inputs, authority_bytes=data, sidecar_bytes=sidecar)

    def record_crlf(inputs: Inputs) -> Inputs:
        return _with_bytes(inputs, record_bytes=inputs.record_bytes.replace(b"\n", b"\r\n"))

    _assert_load_bearing(monkeypatch, "DR21", authority_crlf)
    _assert_load_bearing(monkeypatch, "DR21", record_crlf)


def test_the_fact_presence_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def edit(doc: dict) -> None:
        _sem(doc)["rule_condition_fields"].append("region")
        _rule_030(doc)["conditions"][0]["field"] = "region"

    _assert_load_bearing(monkeypatch, "DR22", _doc_mutant(edit))
