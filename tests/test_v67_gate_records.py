"""Phase 71: RGATE-01..03 record helpers, rehearsed over in-memory answered forms (D71-04).

D71-04, verbatim selection: "Rehearse in memory, bind in Ph 73 (Recommended)". Every record
below is built in memory; no v6.7 record path is created, read or pinned on disk. Phase 73
binds these helpers to the committed records in the plan that records each gate. The only
files read are the two v6.6 gate records, read only, as the carried-over plants.

The question and option constants, the codes (P0, V1, A1-A3, R1-R6) and the test names are
agent picks (not rulings): "rehearsal text, bound in Phase 73". Revision round 1 (B1, W2, W5)
is agent picks under the developer's "continue unattended using recommendations".
"""

from __future__ import annotations

import hashlib
from collections.abc import Callable
from typing import Any, Final

import pytest
from test_v66_gate_records import (
    GONOGO_RECORD_PATH,
    N_PREFIX,
    O_PREFIX,
    OWNER_RECORD_PATH,
    Q_PREFIX,
    S_PREFIX,
    SOURCE_NAMES,
    SOURCE_PREFIX,
    _first,
    _labels,
    gate_record_problems,
)

# Rehearsal text, bound in Phase 73.
RGATE_QUESTIONS: Final[dict[str, str]] = {
    "RGATE-01": "Rehearsal text, bound in Phase 73: do you approve the amended run package?",
    "RGATE-02": "Rehearsal text, bound in Phase 73: do you adopt the amendment as drafted?",
    "RGATE-03": "Rehearsal text, bound in Phase 73: go or no-go for the one run?",
}
RGATE_OPTIONS: Final[dict[str, str]] = {
    "RGATE-01": "`Approve the run package`; `Do not approve`.",
    "RGATE-02": "`Adopt as drafted`; `Do not adopt`.",
    "RGATE-03": "`Go`; `No-go`.",
}
GATES: Final[tuple[str, ...]] = ("RGATE-01", "RGATE-02", "RGATE-03")
OWNER_SLOT_PREFIX: Final[str] = "**Owner-approval slot (verbatim):** "
RUN_SLOT_PREFIX: Final[str] = "**Run-authorization slot (verbatim):** "
WORDING_PREFIX: Final[str] = "**Amendment wording (verbatim):** "
ASKED_AFTER_PREFIX: Final[str] = "**Asked after append commit:** "
REHEARSAL_APPEND_COMMIT: Final[str] = "a" * 40
OTHER_COMMIT: Final[str] = "b" * 40
V66_BLOB_IDS: Final[tuple[str, str]] = (
    "b4fec691fc3b2364bf6343afa8a5d47f4e2eec13",
    "22b260eb2bd332a67039ea07deca5ddca74abf2f",
)
RUN_PERMITTED_PHRASES: Final[tuple[str, ...]] = (
    "run is permitted",
    "run may start",
    "authorised to run",
    "authorized to run",
)
APPROVE: Final[str] = "Approve the run package"
ADOPT: Final[str] = "Adopt as drafted"


def _git_blob_id(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()


def _rgate_answered(
    gate: str,
    selection: str,
    notes: str,
    *,
    owner_slot: str | None = "<owner slot>",
    run_slot: str | None = "<run slot>",
    wording: str | None = "<wording>",
    asked_after: str | None = REHEARSAL_APPEND_COMMIT,
) -> str:
    """An in-memory answered record in the v6.6 form plus the RGATE-02/03 lines."""
    lines = [
        f"# Rehearsal -- {gate} record",
        "",
        (
            f"{SOURCE_PREFIX}The developer's selection in {SOURCE_NAMES}. "
            "Rehearsal text, bound in Phase 73."
        ),
        "",
        f"## {gate} -- rehearsal",
        "",
        f'{Q_PREFIX}"{RGATE_QUESTIONS[gate]}"',
        "",
        f"{O_PREFIX}{RGATE_OPTIONS[gate]}",
        "",
        f'{S_PREFIX}"{selection}"',
        "",
        f"{N_PREFIX}{notes}",
        "",
    ]
    if gate == "RGATE-02":
        for prefix, value in (
            (OWNER_SLOT_PREFIX, owner_slot),
            (RUN_SLOT_PREFIX, run_slot),
            (WORDING_PREFIX, wording),
        ):
            if value is not None:
                lines += [f"{prefix}{value}", ""]
    if gate == "RGATE-03" and asked_after is not None:
        lines += [f"{ASKED_AFTER_PREFIX}{asked_after}", ""]
    return "\n".join(lines)


def _selected(text: str | None) -> str | None:
    if text is None:
        return None
    line = _first(text.split("\n"), S_PREFIX)
    if line is None:
        return None
    raw = line[len(S_PREFIX) :]
    return raw[1:-1] if len(raw) >= 2 and raw[0] == raw[-1] == '"' else None


def _slot_absent(prefix: str) -> Callable[[str], bool]:
    def _rule(text: str) -> bool:
        line = _first(text.split("\n"), prefix)
        return line is None or not line[len(prefix) :].strip()

    return _rule


def _is_go(gonogo: str | None) -> bool:
    """CR71-WR-02 (R71-E4): fail closed; every recorded selection but the exact `No-go` is a Go."""
    return gonogo is not None and _selected(gonogo) != "No-go"


RGATE_RULES: dict[str, Callable[..., bool]] = {
    "P0": lambda text: text is None,
    "V1": lambda text: _git_blob_id(text.encode("utf-8")) in V66_BLOB_IDS,
    "A1": _slot_absent(OWNER_SLOT_PREFIX),
    "A2": _slot_absent(RUN_SLOT_PREFIX),
    "A3": _slot_absent(WORDING_PREFIX),
    "R1": lambda owner, amendment, gonogo, commit: _is_go(gonogo) and owner is None,
    "R2": lambda owner, amendment, gonogo, commit: (
        _is_go(gonogo) and owner is not None and _selected(owner) != APPROVE
    ),
    "R3": lambda owner, amendment, gonogo, commit: (
        _is_go(gonogo) and (amendment is None or _selected(amendment) != ADOPT)
    ),
    "R4": lambda owner, amendment, gonogo, commit: (
        gonogo is not None
        and _first(gonogo.split("\n"), ASKED_AFTER_PREFIX) != f"{ASKED_AFTER_PREFIX}{commit}"
    ),
    "R5": lambda owner, amendment, gonogo, commit: (
        gonogo is not None
        and _selected(gonogo) == "No-go"
        and any(phrase in gonogo.lower() for phrase in RUN_PERMITTED_PHRASES)
    ),
    "R6": lambda owner, amendment, gonogo, commit: (
        len([t for t in (owner, amendment, gonogo) if t is not None])
        != len({t for t in (owner, amendment, gonogo) if t is not None})
    ),
}
A_RULE_PROBLEMS: Final[dict[str, str]] = {
    "A1": "A1 owner-approval slot value absent",
    "A2": "A2 run-authorization slot value absent",
    "A3": "A3 amendment wording absent",
}
R_RULE_PROBLEMS: Final[dict[str, str]] = {
    "R1": "R1 Go without an owner record",
    "R2": "R2 Go while the owner selection is not 'Approve the run package'",
    "R3": "R3 Go without an amendment record selecting 'Adopt as drafted'",
    "R4": "R4 Go asked before the append commit",
    "R5": "R5 a No-go that states a run is permitted",
}


def rgate_record_problems(gate: str, text: str | None) -> list[str]:
    """RGATE-01..03 record check; an empty list means the record is well formed."""
    if RGATE_RULES["P0"](text):
        return [f"P0 {gate} record absent"]
    if text is None:
        return []
    if RGATE_RULES["V1"](text):
        return [f"V1 {gate} record is carried over from v6.6"]
    other = RGATE_QUESTIONS[GATES[(GATES.index(gate) + 1) % len(GATES)]]
    problems = gate_record_problems(text, RGATE_QUESTIONS[gate], RGATE_OPTIONS[gate], other)
    if gate == "RGATE-02":
        problems += [msg for rule, msg in A_RULE_PROBLEMS.items() if RGATE_RULES[rule](text)]
    return problems


def rgate_order_problems(
    owner: str | None,
    amendment: str | None,
    gonogo: str | None,
    append_commit: str = REHEARSAL_APPEND_COMMIT,
) -> list[str]:
    """The order rules: Go needs the approving owner record and the adopted amendment."""
    args = (owner, amendment, gonogo, append_commit)
    if RGATE_RULES["R6"](*args):
        return ["R6 two gate records are one text"]
    return [msg for rule, msg in R_RULE_PROBLEMS.items() if RGATE_RULES[rule](*args)]


def _owner_bytes_text(path: Any) -> str:
    data = path.read_bytes()
    assert _git_blob_id(data) in V66_BLOB_IDS
    return data.decode("utf-8")


def _form_plant(gate: str, plant: str) -> tuple[str | None, str]:
    sel = {"RGATE-01": APPROVE, "RGATE-02": ADOPT, "RGATE-03": "Go"}[gate]
    good = _rgate_answered(gate, sel, "none")
    lines = good.split("\n")
    if plant == "absent":
        return None, "P0"
    if plant == "no_question":
        return good.replace(_first(lines, Q_PREFIX) + "\n", ""), "G4,G5"
    if plant == "options_not_recorded":
        return good.replace(_first(lines, O_PREFIX) + "\n", ""), "G4,G6"
    if plant == "selection_empty":
        return _rgate_answered(gate, "", "none"), "G7"
    if plant == "selection_unoffered":
        return _rgate_answered(gate, "Maybe later", "none"), "G10"
    if plant == "relay_missing":
        return good.replace(_first(lines, SOURCE_PREFIX) + "\n", ""), "G2"
    if plant == "agent_marker":
        return _rgate_answered(gate, sel, "Agent pick (not a ruling)."), "G9"
    assert plant == "carried_over", plant
    path = GONOGO_RECORD_PATH if gate == "RGATE-03" else OWNER_RECORD_PATH
    return _owner_bytes_text(path), "V1"


_FORM_NAMES: Final[tuple[str, ...]] = (
    "absent",
    "no_question",
    "options_not_recorded",
    "selection_empty",
    "selection_unoffered",
    "relay_missing",
    "agent_marker",
    "carried_over",
)
_SLOT_PLANTS: Final[dict[str, tuple[dict[str, Any], str]]] = {
    "owner_slot_absent": ({"owner_slot": None}, "A1"),
    "run_slot_absent": ({"run_slot": None}, "A2"),
    "wording_absent": ({"wording": None}, "A3"),
}
_ORDER_NAMES: Final[tuple[str, ...]] = (
    "go_without_owner",
    "go_owner_not_approving",
    "go_without_adoption",
    "go_before_append",
    "nogo_permits_run",
    "records_one_text",
    "free_go_without_owner",
    "free_go_owner_not_approving",
    "free_go_without_adoption",
)
# CR71-WR-02 (R71-E4): a free-text Go, well formed beside its note, still meets R1-R3.
FREE_GO_LABEL: Final[str] = "Go, proceed with the one run"
CASES: Final[list[str]] = (
    [f"{gate}:{name}" for gate in GATES for name in _FORM_NAMES]
    + [f"RGATE-02:{name}" for name in _SLOT_PLANTS]
    + [f"RGATE-03:{name}" for name in _ORDER_NAMES]
)


def _actual_and_expected(case: str) -> tuple[list[str], list[str]]:
    gate, _sep, plant = case.partition(":")
    if plant in _FORM_NAMES:
        text, codes = _form_plant(gate, plant)
        return [p.split(" ")[0] for p in rgate_record_problems(gate, text)], codes.split(",")
    if plant in _SLOT_PLANTS:
        kwargs, code = _SLOT_PLANTS[plant]
        text = _rgate_answered(gate, ADOPT, "none", **kwargs)
        return [p.split(" ")[0] for p in rgate_record_problems(gate, text)], [code]
    owner = _rgate_answered("RGATE-01", APPROVE, "none")
    amendment = _rgate_answered("RGATE-02", ADOPT, "none")
    go = _rgate_answered("RGATE-03", "Go", "none")
    free_go = _rgate_answered("RGATE-03", FREE_GO_LABEL, "Free text.")
    decline = _rgate_answered("RGATE-01", "Do not approve", "none")
    not_adopted = _rgate_answered("RGATE-02", "Do not adopt", "none")
    expected = {
        "free_go_without_owner": ("R1", (None, amendment, free_go)),
        "free_go_owner_not_approving": ("R2", (decline, amendment, free_go)),
        "free_go_without_adoption": ("R3", (owner, not_adopted, free_go)),
        "go_without_owner": ("R1", (None, amendment, go)),
        "go_owner_not_approving": (
            "R2",
            (_rgate_answered("RGATE-01", "Do not approve", "none"), amendment, go),
        ),
        "go_without_adoption": (
            "R3",
            (owner, _rgate_answered("RGATE-02", "Do not adopt", "none"), go),
        ),
        "go_before_append": (
            "R4",
            (owner, amendment, _rgate_answered("RGATE-03", "Go", "none", asked_after=OTHER_COMMIT)),
        ),
        "nogo_permits_run": (
            "R5",
            (
                owner,
                amendment,
                _rgate_answered("RGATE-03", "No-go", "The run is permitted."),
            ),
        ),
        "records_one_text": ("R6", (owner, owner, go)),
    }[plant]
    code, texts = expected
    return [p.split(" ")[0] for p in rgate_order_problems(*texts)], [code]


def _assert_plant(case: str) -> None:
    actual, expected = _actual_and_expected(case)
    assert actual == expected, (case, actual, expected)


def test_every_rgate_answered_form_is_well_formed() -> None:
    for gate in GATES:
        for label in _labels(RGATE_OPTIONS[gate]):
            assert rgate_record_problems(gate, _rgate_answered(gate, label, "none")) == []
        free = _rgate_answered(gate, "A typed answer of the developer's own", "Free text.")
        assert rgate_record_problems(gate, free) == []
    owner = _rgate_answered("RGATE-01", APPROVE, "none")
    amendment = _rgate_answered("RGATE-02", ADOPT, "none")
    go = _rgate_answered("RGATE-03", "Go", "none")
    assert rgate_order_problems(owner, amendment, go) == []
    decline = _rgate_answered("RGATE-01", "Do not approve", "none")
    not_adopted = _rgate_answered("RGATE-02", "Do not adopt", "none")
    nogo = _rgate_answered("RGATE-03", "No-go", "none")
    assert rgate_order_problems(decline, not_adopted, nogo) == []


@pytest.mark.parametrize("case", CASES)
def test_each_rgate_refusal_case_is_reported(case: str) -> None:
    _assert_plant(case)


def test_rgate_presence_is_load_bearing(capsys: pytest.CaptureFixture[str]) -> None:
    _assert_plant("RGATE-01:absent")
    with pytest.MonkeyPatch.context() as patch:
        patch.setitem(RGATE_RULES, "P0", lambda *_: False)
        with pytest.raises(AssertionError):
            _assert_plant("RGATE-01:absent")
        with capsys.disabled():
            print("RED P0 AssertionError")
    _assert_plant("RGATE-01:absent")


_RULE_CASES: Final[dict[str, str]] = {
    "V1": "RGATE-01:carried_over",
    "A1": "RGATE-02:owner_slot_absent",
    "A2": "RGATE-02:run_slot_absent",
    "A3": "RGATE-02:wording_absent",
    "R1": "RGATE-03:go_without_owner",
    "R2": "RGATE-03:go_owner_not_approving",
    "R3": "RGATE-03:go_without_adoption",
    "R4": "RGATE-03:go_before_append",
    "R5": "RGATE-03:nogo_permits_run",
    "R6": "RGATE-03:records_one_text",
}
# CR71-WR-02 (R71-E4): the free-text-Go plant rides in each of R1-R3's load-bearing legs.
_FREE_GO_CASES: Final[dict[str, str]] = {
    "R1": "RGATE-03:free_go_without_owner",
    "R2": "RGATE-03:free_go_owner_not_approving",
    "R3": "RGATE-03:free_go_without_adoption",
}


@pytest.mark.parametrize("rule", list(_RULE_CASES))
def test_each_rgate_rule_is_load_bearing(rule: str, capsys: pytest.CaptureFixture[str]) -> None:
    cases = [_RULE_CASES[rule]] + ([_FREE_GO_CASES[rule]] if rule in _FREE_GO_CASES else [])
    for case in cases:
        _assert_plant(case)
    with pytest.MonkeyPatch.context() as patch:
        patch.setitem(RGATE_RULES, rule, lambda *_: False)
        for case in cases:
            with pytest.raises(AssertionError):
                _assert_plant(case)
        with capsys.disabled():
            print(f"RED {rule} AssertionError")
    for case in cases:
        _assert_plant(case)
