"""Phase 55 gate tests (55-02): the 40 items, the ids each covers, the carried-id scan over the
committed v6.2 records and the v6.1 names imported by identity (D55-05, D55-07, R55-01, R55-05,
R55-07, KGATE-03, KROUTE-01, KCARRY-01).

No test writes the checkpoint record and none states a developer ruling. Every planted text below
is a synthetic test input held in memory.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v62_closing_gate.py
"""

from __future__ import annotations

import collections
import hashlib
import json
import re
import subprocess
from typing import Final

import pytest
import v6_closing_gate as g46
import v61_closing_gate as g61
import v62_closing_gate as g

# P0: the commit that added 55-RULINGS-PLAN.md (the seven R55 picks).
P0_COMMIT: Final[str] = "b0be645bc6f0309add93785e17742d7015838c1f"

EXPECTED_ASK_CALLS: Final[tuple[tuple[str, ...], ...]] = (
    ("R55_01", "R55_05", "R55_07", "V50R3_01"),
    ("W52_01", "R52_03", "R52_01", "R52_02"),
    ("R53_01", "R53_04", "R53_05", "R53_06"),
    ("R53_07", "EMS53", "T11_HEADROOM", "P54_W1"),
    ("P54_W2", "P54_W4", "G_CR5129", "T_50_98"),
    ("NEXT", "NEXT_NONE", "RUN_FAILED", "RUN_CEILING"),
    ("RUN_STANDBY", "EMS55", "R54_01", "R54_02"),
    ("R54_03", "R54_04", "R54_05", "R54_06"),
    ("R54_07", "R54_08", "R54_09", "R54_10"),
    ("R55_02", "R55_03", "R55_04", "R55_06"),
)

# The 27 ids on line-start carry lines of the v6.2 records committed at P0 (55-02 pre-registered
# ground truth: 20 before P0, plus R55-01..R55-07 from 55-RULINGS-PLAN.md).
EXPECTED_CARRY_PIN_IDS: Final[tuple[str, ...]] = (
    "R52-01",
    "R52-02",
    "R52-03",
    "R53-01",
    "R53-04",
    "R53-05",
    "R53-06",
    "R53-07",
    "R54-01",
    "R54-02",
    "R54-03",
    "R54-04",
    "R54-05",
    "R54-06",
    "R54-07",
    "R54-08",
    "R54-09",
    "R54-10",
    "R55-01",
    "R55-02",
    "R55-03",
    "R55-04",
    "R55-05",
    "R55-06",
    "R55-07",
    "V50R3-01",
    "W52-01",
)

CARRY_PATH_RE: Final[re.Pattern[str]] = re.compile(
    r"^\.planning/(phases/5[2-5]-[^/]+/[^/]+\.md|v6\.2-[^/]+\.md)$"
)
RULINGS_PLAN_PATH: Final[str] = f"{g.PHASE_RELATIVE_DIR}/55-RULINGS-PLAN.md"
CARRY_LINE: Final[str] = "**Carried to the packet:**"


def _pin_triples() -> list[tuple[str, str, int]]:
    """The 27 pinned carried ids as scan triples, in memory."""
    return [(ident, "pinned.md", 0) for ident in EXPECTED_CARRY_PIN_IDS]


def test_the_items_cover_the_carried_inventory_exactly() -> None:
    assert g.ASK_CALLS == EXPECTED_ASK_CALLS
    assert [len(call) for call in g.ASK_CALLS] == [4] * 10
    assert g.ITEM_IDS == tuple(item for call in EXPECTED_ASK_CALLS for item in call)
    assert len(g.ITEM_IDS) == 40 and len(set(g.ITEM_IDS)) == 40
    # D55-07: call 1 holds the gate-shape picks, then V50R3-01.
    assert g.ASK_CALLS[0] == ("R55_01", "R55_05", "R55_07", "V50R3_01")
    assert set(g.ITEM_KINDS) == set(g.ITEM_HEADERS) == set(g.ITEM_TITLES) == set(g.ITEM_IDS)
    assert set(g.COVERS) == set(g.ITEM_IDS)
    kinds = collections.Counter(g.ITEM_KINDS.values())
    assert kinds == {g.FINDING: 14, g.PICK: 24, g.NEXT_PAIR: 2}
    assert {item for item, kind in g.ITEM_KINDS.items() if kind == g.NEXT_PAIR} == {
        "NEXT",
        "NEXT_NONE",
    }
    for item in g.ITEM_IDS:
        if item != "G_CR5129":
            assert len(g.COVERS[item]) == 1, item
    covered = [ident for item in g.ITEM_IDS for ident in g.COVERS[item]]
    assert len(covered) == 80 and len(set(covered)) == 80
    assert len(g.FIXED_INVENTORY) == 53 and len(set(g.FIXED_INVENTORY)) == 53
    assert set(g.FIXED_INVENTORY) & set(EXPECTED_CARRY_PIN_IDS) == set()
    assert set(covered) == set(g.FIXED_INVENTORY) | set(EXPECTED_CARRY_PIN_IDS)
    # The carried ids, pinned at the fixed commit P0.
    assert g.carry_pin_commit() == P0_COMMIT
    assert g.CARRY_PIN_IDS == EXPECTED_CARRY_PIN_IDS
    pinned = g.carried_at(g.carry_pin_commit())
    assert pinned == frozenset(g.CARRY_PIN_IDS) and len(pinned) == 27
    # At HEAD, the coverage only: every carried id is covered by exactly one item.
    assert g.inventory_problems(g.carried_ids(g.committed_carry_texts("HEAD")), g.COVERS) == []


def test_the_carry_scan_reads_both_line_forms_and_fails_closed() -> None:
    texts = {
        "b.md": (
            "intro\n"
            f"{CARRY_LINE} R70-02, R70-03\n"
            f"see `{CARRY_LINE} R70-04` held mid-line\n"
        ),
        "a.md": f"## R70-01 -- a pick\n\nbody\n{CARRY_LINE} yes\n",
    }
    expected = [("R70-01", "a.md", 4), ("R70-02", "b.md", 2), ("R70-03", "b.md", 2)]
    assert g.carried_ids(texts) == expected
    # CRLF gives the same triples as LF.
    crlf = {path: text.replace("\n", "\r\n") for path, text in texts.items()}
    assert g.carried_ids(crlf) == expected
    # The phrase held mid-line gives nothing.
    assert g.carried_ids({"m.md": f"see `{CARRY_LINE} R70-04`\n  {CARRY_LINE} R70-05\n"}) == []
    # Fail closed: a `yes` with no preceding heading in its own file, and an empty id.
    for planted in (
        {"c.md": f"{CARRY_LINE} yes\n"},
        {"a.md": "## R70-01 -- a pick\n", "b.md": f"{CARRY_LINE} yes\n"},
        {"d.md": f"{CARRY_LINE} R70-05, , R70-06\n"},
        {"e.md": f"{CARRY_LINE} R70-05,\n"},
    ):
        with pytest.raises(g.CarryScanError):
            g.carried_ids(planted)
    # The committed texts at P0: exactly the v6.2 record paths, CR-free, read from git bytes.
    committed = g.committed_carry_texts(P0_COMMIT)
    assert committed and all(CARRY_PATH_RE.match(path) for path in committed)
    assert RULINGS_PLAN_PATH in committed
    assert not any("\r" in text for text in committed.values())
    blob = subprocess.run(
        ["git", "-C", str(g.REPO_ROOT), "show", f"{P0_COMMIT}:{RULINGS_PLAN_PATH}"],
        capture_output=True,
        check=True,
    ).stdout
    assert committed[RULINGS_PLAN_PATH] == blob.decode("utf-8").replace("\r\n", "\n")
    assert g.carried_at(P0_COMMIT) == frozenset(EXPECTED_CARRY_PIN_IDS)


def test_the_inventory_rule_is_load_bearing(monkeypatch) -> None:
    carried = _pin_triples()
    assert g.inventory_problems(carried, g.COVERS) == []
    planted = carried + [("R99-99", "planted.md", 1)]
    assert g.inventory_problems(planted, g.COVERS) == ["R99-99: carried, covered by no item"]
    dropped = {**g.COVERS, "V50R3_01": ()}
    assert g.inventory_problems(carried, dropped) == ["V50R3-01: carried, covered by no item"]
    twice = {**g.COVERS, "R52_01": ("R52-01", "W52-01")}
    assert g.inventory_problems(carried, twice) == ["W52-01: covered by 2 items"]
    extra = {**g.COVERS, "R52_01": ("R52-01", "R99-98")}
    assert g.inventory_problems(carried, extra) == [
        "R99-98: covered, neither carried nor in the fixed inventory"
    ]
    lost = {**g.COVERS, "T_50_98": ()}
    assert g.inventory_problems(carried, lost) == ["T-50-98: inventory, covered by no item"]
    # Disarm leg, in memory only.
    monkeypatch.setattr(g, "INVENTORY_ARMED", False)
    assert g.inventory_problems(planted, g.COVERS) == []
    monkeypatch.undo()
    assert g.inventory_problems(planted, g.COVERS) == ["R99-99: carried, covered by no item"]


def test_the_cr5129_group_covers_the_41_ids_of_rulings_r51_114_to_r51_209() -> None:
    assert g.CR5129_SOURCE_COMMIT == "63e3e95675"
    derived = g.cr5129_ids_at(g.CR5129_SOURCE_COMMIT)
    assert len(derived) == 41 and len(set(derived)) == 41
    assert derived == g.CR5129_IDS == g.COVERS["G_CR5129"]
    assert (derived[0], derived[-1]) == ("CR5129-W1", "CR5129R6-I2")
    # Fail closed: a source missing any of the 96 headings R51-114..R51-209 is refused.
    with pytest.raises(g.CarryScanError):
        g.cr5129_ids("## R51-114 -- CR5129-W1\n")
    headings = "".join(f"## R51-{n} -- procedural\n" for n in range(114, 210))
    assert g.cr5129_ids(headings) == ()
    named = headings.replace("## R51-150 -- procedural", "## R51-150 -- CR5129R2-I9, CR5129-W2")
    assert g.cr5129_ids(named + "CR5129-W1 outside a heading\n") == ("CR5129R2-I9", "CR5129-W2")
    for broken in (
        headings.replace("## R51-150 ", "## R51-1500 "),
        headings + "## R51-150 -- repeated\n",
    ):
        with pytest.raises(g.CarryScanError):
            g.cr5129_ids(broken)


def test_the_v61_gate_names_are_imported_by_identity() -> None:
    assert g.IMPORTED_FROM_V61
    assert len(set(g.IMPORTED_FROM_V61)) == len(g.IMPORTED_FROM_V61)
    for name in g.IMPORTED_FROM_V61:
        assert getattr(g, name) is getattr(g61, name), name
    assert set(g.IMPORTED_FROM_V61).isdisjoint(g.COPY_ADAPTED)
    for name, reason in g.COPY_ADAPTED.items():
        assert hasattr(g61, name), name
        assert getattr(g, name) is not getattr(g61, name), name
        assert reason.strip(), name


# ---------------------------------------------------------------------------------------------
# 55-02 Task 2: the questions, options, descriptions and ask payloads are pinned by digest,
# neutral, within the tool's limits, name every id they cover and hold no run-action word with
# no pinned exception (KGATE-03, D55-05, R55-07, S12).
# ---------------------------------------------------------------------------------------------

# sha256 of the canonical JSON (sorted keys, ASCII, no spaces) of the ten ask payloads.
PINNED_TEXT_SHA256: Final[str] = (
    "553a878f6c19808a5632c0d0dff4c1936253f738f55632b0c4fb69852ff2bc06"
)

EXPECTED_INTENT_VALUES: Final[frozenset[str]] = frozenset(
    {"ACCEPTED_AS_RECORDED", "FIX_LATER", "RATIFIED", "REOPENED", "KEPT", "WITHDRAWN", "NOT_RULED"}
)
FINDING_OPTIONS: Final[tuple[str, ...]] = (
    "Accept the outcome as recorded",
    "Fix in a later milestone",
    "Not ruling now",
)
PICK_OPTIONS: Final[tuple[str, ...]] = ("Ratify", "Reopen", "Not ruling now")
NEXT_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    "NEXT": ("Keep the v6.0 NEXT selection", "Withdraw the v6.0 NEXT selection", "Not ruling now"),
    "NEXT_NONE": (
        "Keep the v6.0 NEXT_NONE selection",
        "Withdraw the v6.0 NEXT_NONE selection",
        "Not ruling now",
    ),
}
V60_NONE_NOW_LABEL: Final[str] = "None now -- close v6.0 only"


def _payloads() -> list[list[dict]]:
    return [g.ask_payload(index) for index in range(10)]


def payload_digest() -> str:
    blob = json.dumps(_payloads(), sort_keys=True, ensure_ascii=True, separators=(",", ":"))
    return hashlib.sha256(blob.encode("ascii")).hexdigest()


def _gate_texts() -> list[str]:
    texts: list[str] = []
    for item in g.ITEM_IDS:
        texts += [g.ITEM_HEADERS[item], g.ITEM_TITLES[item], g.QUESTIONS[item]]
        texts += list(g.OFFERED_OPTIONS[item])
        texts += list(g.OPTION_DESCRIPTIONS[item].values())
    return texts


def _token(ident: str) -> re.Pattern[str]:
    """`ident` as a whole token: no letter, digit, `_` or `-` on either side."""
    return re.compile(r"(?<![A-Za-z0-9_-])" + re.escape(ident) + r"(?![A-Za-z0-9_-])")


def _unnamed(item: str, question: str) -> list[str]:
    return [ident for ident in g.COVERS[item] if _token(ident).search(question) is None]


def test_questions_are_pinned_neutral_and_within_tool_limits() -> None:
    assert set(g.QUESTIONS) == set(g.OFFERED_OPTIONS) == set(g.ITEM_IDS)
    assert set(g.OPTION_DESCRIPTIONS) == set(g.LABEL_TO_VALUE) == set(g.ITEM_IDS)
    assert g.INTENT_VALUES == EXPECTED_INTENT_VALUES
    for call in g.ASK_CALLS:
        headers = [g.ITEM_HEADERS[item] for item in call]
        assert len(set(headers)) == len(headers), call
    for item in g.ITEM_IDS:
        assert 0 < len(g.ITEM_HEADERS[item]) <= 12, item
        labels = g.OFFERED_OPTIONS[item]
        assert len(labels) == 3 and len(set(labels)) == 3, item
        assert labels[-1] == g.NOT_RULING_NOW, item
        assert tuple(g.OPTION_DESCRIPTIONS[item]) == labels, item
        assert tuple(g.LABEL_TO_VALUE[item]) == labels, item
        assert set(g.LABEL_TO_VALUE[item].values()) <= g.INTENT_VALUES, item
        expected = {
            g.FINDING: FINDING_OPTIONS,
            g.PICK: PICK_OPTIONS,
        }.get(g.ITEM_KINDS[item], NEXT_OPTIONS.get(item))
        assert labels == expected, item
    for text in _gate_texts():
        assert "(Recommended)" not in text, text
        assert g.PREFERENCE_RE.search(text) is None, text
        assert g.AGENT_CONCLUSION_PATTERN.search(text) is None, text
    assert payload_digest() == PINNED_TEXT_SHA256


def test_each_question_names_every_id_it_covers() -> None:
    for item in g.ITEM_IDS:
        assert g.QUESTIONS[item] == g.item_question(item), item
        assert _unnamed(item, g.QUESTIONS[item]) == [], item
        assert f"section {item}" in g.QUESTIONS[item], item
    # Planted control: a question with one id taken out reports exactly that id.
    question = g.QUESTIONS["G_CR5129"].replace("CR5129R3-I4, ", "")
    assert _unnamed("G_CR5129", question) == ["CR5129R3-I4"]


def test_no_question_option_or_description_holds_an_action_word() -> None:
    assert g61.WIDER_ACTION_RULE_ARMED is True
    assert all(g.QUESTIONS[item] for item in g.ITEM_IDS)
    labels = [label for item in g.ITEM_IDS for label in g.OFFERED_OPTIONS[item]]
    texts = [g.QUESTIONS[item] for item in g.ITEM_IDS]
    texts += [text for item in g.ITEM_IDS for text in g.OPTION_DESCRIPTIONS[item].values()]
    texts += [g.ITEM_HEADERS[item] for item in g.ITEM_IDS]
    texts += [g.ITEM_TITLES[item] for item in g.ITEM_IDS]
    values = [value for item in g.ITEM_IDS for value in g.LABEL_TO_VALUE[item].values()]
    assert g.no_action_problems(labels, texts, values) == []
    # No pinned exception: every text is swept whole, with no allowed hit.
    assert not hasattr(g, "QUESTION_ACTION_HITS")
    assert [text for text in labels + texts if g.wider_action_hits(text)] == []


def test_the_action_word_rule_is_load_bearing(monkeypatch) -> None:
    label = "Start the suite now"
    assert g.no_action_problems([label], [], []) == ["label 'Start the suite now': holds 'start'"]
    description = "A draft request is kept."
    assert g.no_action_problems([], [description], []) == [
        "description 'A draft request is kept.': holds 'draft'",
        "description 'A draft request is kept.': holds 'request'",
    ]
    assert g.no_action_problems([], [], ["KEPT", "MERGED"]) == [
        "value 'MERGED': not an intent value"
    ]
    # Disarm leg, in memory only: the wider word list is not applied.
    monkeypatch.setattr(g61, "WIDER_ACTION_RULE_ARMED", False)
    assert g.no_action_problems([label], [description], []) == []
    monkeypatch.undo()
    assert g.no_action_problems([label], [], []) == ["label 'Start the suite now': holds 'start'"]


def test_the_ask_payloads_are_ten_calls_of_four_pinned_questions() -> None:
    payloads = _payloads()
    assert [len(call) for call in payloads] == [4] * 10
    for call, items in zip(payloads, g.ASK_CALLS, strict=True):
        for entry, item in zip(call, items, strict=True):
            assert set(entry) == {"header", "question", "multiSelect", "options"}, item
            assert entry["header"] == g.ITEM_HEADERS[item], item
            assert entry["question"] == g.QUESTIONS[item], item
            assert entry["multiSelect"] is False, item
            assert [option["label"] for option in entry["options"]] == list(
                g.OFFERED_OPTIONS[item]
            ), item
            for option in entry["options"]:
                assert set(option) == {"label", "description"}, item
                assert option["description"] == g.OPTION_DESCRIPTIONS[item][option["label"]]
    # R55-07: the NEXT pair offers keep / withdraw / Not ruling now and quotes no v6.0 label.
    v60_labels = (*g46.OFFERED_OPTIONS["NEXT"], g46.NONE_NOW_LABEL)
    assert len(g46.OFFERED_OPTIONS["NEXT"]) == 4 and g46.NONE_NOW_LABEL == V60_NONE_NOW_LABEL
    for item in ("NEXT", "NEXT_NONE"):
        assert g.ITEM_KINDS[item] == g.NEXT_PAIR
        assert g.OFFERED_OPTIONS[item] == NEXT_OPTIONS[item]
        assert tuple(g.LABEL_TO_VALUE[item].values()) == ("KEPT", "WITHDRAWN", "NOT_RULED")
        assert f"Is the v6.0 {item} selection kept or withdrawn?" in g.QUESTIONS[item]
    assert [text for text in _gate_texts() for label in v60_labels if label in text] == []
