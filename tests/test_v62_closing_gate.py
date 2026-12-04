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


# ---------------------------------------------------------------------------------------------
# 55-03 Task 1: the checkpoint record grammar, the gate predicate and the rehearsal over answered
# forms (KGATE-03, SC5, D55-05). Every answer below is a synthetic test input applied in memory to
# the skeleton; no test here reads or writes the record on disk.
# ---------------------------------------------------------------------------------------------

ASKED_ON: Final[str] = "2026-11-18"
TEST_INPUT: Final[str] = "TEST INPUT -- not a developer statement"
OPTION_LABEL: Final[str] = "**Option selected (verbatim):** "
NOTES_LABEL: Final[str] = "**Free-text notes (verbatim):** "
PROVENANCE_LINE: Final[str] = (
    "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on "
    f"{ASKED_ON}; not relayed through any subagent."
)
RULING_HEADING: Final[str] = "### Developer Ruling"
AGENT_PROVENANCE: Final[str] = "**Provenance:** Recorded by an agent, not by AskUserQuestion."
SKELETON_TITLE: Final[str] = "# Phase 55 -- KGATE-03 Closing Gate Checkpoint Record"
OUT_OF_WINDOW_DATES: Final[tuple[str, ...]] = ("1900-01-01", "2026-11-17", "2099-12-31")
EXPECTED_FORMS: Final[tuple[str, ...]] = (
    "all-first",
    "all-second",
    "all-not-ruling",
    "partial",
    "typed",
)
COMPLETE_FORMS: Final[tuple[str, ...]] = ("all-first", "all-second", "all-not-ruling")
SYNTHETIC_DATE: Final[str] = "2026-01-01"
REHEARSAL_PROVENANCE: Final[str] = PROVENANCE_LINE.replace(ASKED_ON, SYNTHETIC_DATE)
# D55-07 / W3 pre-registered rehearsal figures, in EXPECTED_FORMS order.
EXPECTED_REHEARSAL_GATE_COUNTS: Final[tuple[int, ...]] = (0, 0, 0, 32, 28)
EXPECTED_CLOSED_COUNTS: Final[tuple[int, ...]] = (80, 80, 0, 8, 11)


def _skeleton() -> str:
    return g.render_checkpoint_skeleton()


def _hand_ruled(text: str, item: str, body: list[str]) -> str:
    """`text` with `item`'s sentinel line replaced by `body`, built by hand in memory."""
    lines = text.split("\n")
    start = lines.index(g._heading_line(item))
    sentinel = next(i for i in range(start, len(lines)) if lines[i] == g.NOT_YET_RULED)
    return "\n".join(lines[:sentinel] + body + lines[sentinel + 1 :])


def _ruling_lines(label: str, provenance: str = PROVENANCE_LINE) -> list[str]:
    return [OPTION_LABEL + f'"{label}"', NOTES_LABEL + "none", provenance]


def _insert_in_header(text: str, extra: list[str]) -> str:
    lines = text.split("\n")
    return "\n".join(lines[:1] + extra + lines[1:])


def _applied(item: str, label: str, typed: str | None = None, **keywords) -> str:
    return g.apply_answers(_skeleton(), {item: (label, typed)}, asked_on=ASKED_ON, **keywords)


def _refused(answers: dict, text: str | None = None, asked_on: str = ASKED_ON, **keywords) -> None:
    base = _skeleton() if text is None else text
    snapshot = base.encode("utf-8")
    with pytest.raises(g.AnswerRefusedError):
        g.apply_answers(base, answers, asked_on=asked_on, **keywords)
    assert base.encode("utf-8") == snapshot


def _without_line(text: str, item: str, prefix: str) -> str:
    """`text` with the first line of `item`'s block that starts with `prefix` removed."""
    lines = text.split("\n")
    start = lines.index(g._heading_line(item))
    at = next(i for i in range(start, len(lines)) if lines[i].startswith(prefix))
    return "\n".join(lines[:at] + lines[at + 1 :])


def _covered(items) -> frozenset[str]:
    return frozenset(ident for item in items for ident in g.COVERS[item])


def _one_replaced(text: str, old: str, new: str) -> str:
    assert old in text
    return text.replace(old, new, 1)


def test_the_skeleton_header_carries_every_pinned_statement() -> None:
    skeleton = _skeleton()
    header = g.checkpoint_header(skeleton)
    assert header.split("\n")[0] == SKELETON_TITLE
    assert g.HEADER_STATEMENTS is g61.HEADER_STATEMENTS and len(set(g.HEADER_STATEMENTS)) == 7
    for statement in g.HEADER_STATEMENTS:
        assert header.count(statement) == 1, statement
        assert skeleton.count(statement) == 1, statement
    what = next(line for line in header.split("\n") if line.startswith("**What this record is"))
    assert what.startswith("**What this record is (KGATE-03).**")
    assert "the v6.2 closing gate" in what and "40 items" in what and "10 fixed calls" in what
    assert ", ".join(g.ITEM_IDS) in what
    assert g.PACKET_RELATIVE_PATH in header
    # The grammar names bound from v6.1 are bound by identity; none is also copy-adapted.
    for name in g.GRAMMAR_IMPORTED_FROM_V61:
        assert getattr(g, name) is getattr(g61, name), name
    assert set(g.GRAMMAR_IMPORTED_FROM_V61).isdisjoint(g.COPY_ADAPTED)
    assert g.SECTION is g61.SECTION == chr(0xA7)
    authored = g.agent_authored_checkpoint_text(skeleton)
    assert header in authored
    assert g.NOT_YET_RULED not in authored.split("\n")
    assert RULING_HEADING not in authored.split("\n")
    assert "(Recommended)" not in skeleton
    assert g.PREFERENCE_RE.search(authored) is None
    assert g.AGENT_CONCLUSION_PATTERN.search(authored) is None
    # LF only; ASCII apart from the em dash of each heading and the section sign of each
    # Presented in line; no line starts with the carry phrase (KCARRY-01).
    assert "\r" not in skeleton
    assert {char for char in skeleton if ord(char) > 127} == {g.EM_DASH, g.SECTION}
    assert not any(line.startswith(CARRY_LINE) for line in skeleton.split("\n"))
    # Each item's block, in order: heading, Presented in, Covers ids, question, options, ruling.
    lines = skeleton.split("\n")
    for item in g.ITEM_IDS:
        start = lines.index(g._heading_line(item))
        assert lines[start : start + 13] == [
            "## " + item + " " + chr(0x2014) + " " + g.ITEM_TITLES[item],
            "",
            "**Presented in:** 55-REVIEW-PACKET.md " + chr(0xA7) + " " + item,
            "",
            "**Covers ids:** " + g._id_list(g.COVERS[item]),
            "",
            "**Question as asked:** NOT YET ASKED",
            "",
            "**Options offered, in order:** NOT YET ASKED",
            "",
            RULING_HEADING,
            "",
            g.NOT_YET_RULED,
        ], item
        assert g.covers_line(item) in authored.split("\n"), item
    # Planted control: an agent conclusion added to the header is caught.
    marker = g.HEADER_STATEMENTS[4]
    planted = skeleton.replace(marker, "This should be read. " + marker)
    assert planted != skeleton
    assert g.AGENT_CONCLUSION_PATTERN.search(g.agent_authored_checkpoint_text(planted))
    assert "record: header differs from the skeleton's header" in g.record_problems(planted)


def test_checkpoint_state_is_not_performed_until_a_ruling_exists() -> None:
    skeleton = _skeleton()
    assert g.checkpoint_state(skeleton) == "NOT_PERFORMED"
    assert g.record_problems(skeleton) == []
    assert g.asked_item_problems(skeleton) == []
    assert skeleton.count(RULING_HEADING) == len(g.ITEM_IDS) == 40
    assert all(value is None for value in g.ruled_selection(skeleton).values())
    assert all(g.asked_question(skeleton, item) is None for item in g.ITEM_IDS)
    assert g.closed_ids(skeleton) == frozenset() and g.open_after_ruling(skeleton) == frozenset()
    # Empty, truncated and duplicated-heading texts are MALFORMED, never NOT_PERFORMED.
    heading = g._heading_line("R55_06")
    for broken in ("", skeleton[: skeleton.index(heading)], skeleton + heading + "\n"):
        assert g.checkpoint_state(broken) == g.MALFORMED
        assert g.MALFORMED_PROBLEM in g.record_problems(broken)
    ruled = _hand_ruled(skeleton, "T_50_98", _ruling_lines(g.NOT_RULING_NOW))
    assert g.checkpoint_state(ruled) == "PERFORMED"
    assert g.ruled_selection(ruled)["T_50_98"] == g.NOT_RULING_NOW
    in_header = _insert_in_header(skeleton, [OPTION_LABEL + '"Ratify"'])
    assert g.checkpoint_state(in_header) == "PERFORMED"
    assert "record: ruling line outside every item's ruling body" in g.record_problems(in_header)
    mention = _insert_in_header(skeleton, ["See " + OPTION_LABEL + "for the grammar."])
    assert g.checkpoint_state(mention) == "NOT_PERFORMED"
    # A ruled form reads PERFORMED and passes; agent text, no provenance or a bad date fail.
    answered = _applied("V50R3_01", g.ACCEPT_LABEL)
    assert g.checkpoint_state(answered) == "PERFORMED"
    assert g.record_problems(answered) == []
    agent_text = answered.replace(PROVENANCE_LINE, AGENT_PROVENANCE, 1)
    no_provenance = answered.replace("\n" + PROVENANCE_LINE, "", 1)
    bad_date = answered.replace(f"on {ASKED_ON};", "on 2026-02-31;", 1)
    in_body = answered.replace(PROVENANCE_LINE, PROVENANCE_LINE + "\nThe item is closed.", 1)
    for label, form in {
        "provenance replaced by agent text": agent_text,
        "provenance removed": no_provenance,
        "a date that is no calendar day": bad_date,
        "an agent line inside the ruling body": in_body,
    }.items():
        assert form != answered, label
        assert g.checkpoint_state(form) == "PERFORMED", label
        assert g.record_problems(form) != [], label
    sentence = g.PROVENANCE_SENTENCE_PROBLEM.format(item="V50R3_01")
    assert sentence in g.record_problems(agent_text)
    assert sentence in g.record_problems(bad_date)


def test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer() -> None:
    skeleton = _skeleton()
    assert g.REHEARSAL_FORMS == EXPECTED_FORMS
    assert g.SYNTHETIC_PROVENANCE_DATE == SYNTHETIC_DATE
    assert g.PHASE_OPENING_DATE == "2026-11-18"
    unasked = [f"{item}: not asked" for item in g.ITEM_IDS]
    assert len(unasked) == 40 and unasked[0] == "R55_01: not asked"
    assert g.gate_problems(skeleton) == unasked
    assert g.gate_problems(skeleton, rehearsal=True) == unasked
    # Each rehearsed form read for real: one `provenance not relayed` per answered item, after
    # the `not asked` lines, then the rehearsal tag for the typed form.
    for name in EXPECTED_FORMS:
        form = g.rehearse(name)
        answered = [item for item in g.ITEM_IDS if item in g.rehearsal_answers(name)]
        expected = [f"{item}: not asked" for item in g.ITEM_IDS if item not in answered]
        expected += [f"{item}: provenance not relayed" for item in answered]
        if name == "typed":
            expected.append(g.REHEARSAL_TEXT_PROBLEM)
        assert g.gate_problems(form) == expected, name
    for name in COMPLETE_FORMS:
        assert g.gate_problems(g.rehearse(name), rehearsal=True) == [], name
    # The same answers relayed with a date in the ruling window pass the real reading only.
    relayed = g.apply_answers(skeleton, g.rehearsal_answers("all-first"), asked_on=ASKED_ON)
    assert g.gate_problems(relayed) == []
    assert g.rehearsal_problems(relayed) == []
    assert g.gate_problems(relayed, rehearsal=True) == [
        f"{item}: provenance not relayed" for item in g.ITEM_IDS
    ]
    assert g.rehearsal_problems(g.rehearse("all-first")) == [
        g.REHEARSAL_DATE_PROBLEM.format(item=item) for item in g.ITEM_IDS
    ]
    # The rehearsal date is refused outside the rehearsal; the rehearsal tag in a relayed record
    # is refused by the real reading.
    _refused(g.rehearsal_answers("all-first"), asked_on=SYNTHETIC_DATE)
    tagged = dict(g.rehearsal_answers("all-first"))
    tagged["R53_04"] = (g.OTHER_LABEL, g.rehearsal_typed_text("R53_04"))
    assert g.gate_problems(g.apply_answers(skeleton, tagged, asked_on=ASKED_ON)) == [
        g.REHEARSAL_TEXT_PROBLEM
    ]
    # A relayed date outside the window (the day before the phase opened) is not relayed.
    early = _one_replaced(relayed, f"on {ASKED_ON};", "on 2026-11-17;")
    assert g.gate_problems(early) == [f"{g.ITEM_IDS[0]}: provenance not relayed"]
    assert g.rehearsal_problems(early) == [g.DATE_WINDOW_PROBLEM.format(item=g.ITEM_IDS[0])]
    answered = g.rehearse("all-first")
    assert answered.count(REHEARSAL_PROVENANCE) == 40
    removed = _one_replaced(answered, "\n" + REHEARSAL_PROVENANCE, "")
    replaced = _one_replaced(answered, REHEARSAL_PROVENANCE, AGENT_PROVENANCE)
    in_body = _one_replaced(
        answered, REHEARSAL_PROVENANCE, REHEARSAL_PROVENANCE + "\nThis answer is accepted."
    )
    bad_date = _one_replaced(answered, f"on {SYNTHETIC_DATE};", "on 2026-02-31;")
    for label, form in {
        "a provenance line removed": removed,
        "a provenance line replaced by agent text": replaced,
        "an extra line inside a ruling body": in_body,
        "a provenance date that is no calendar day": bad_date,
    }.items():
        assert form != answered, label
        assert g.gate_problems(form, rehearsal=True) != [], label
        assert g.gate_problems(form) != [], label
    first = g.ITEM_IDS[0]
    for form in (removed, replaced, bad_date):
        assert f"{first}: provenance not relayed" in g.gate_problems(form, rehearsal=True)


def test_a_partial_ruling_closes_only_the_ids_it_names() -> None:
    skeleton = _skeleton()
    partial = g.rehearse("partial")
    answered = [item for call in g.ASK_CALLS[:2] for item in call]
    others = [item for item in g.ITEM_IDS if item not in answered]
    assert len(answered) == 8 and len(others) == 32
    assert g.closed_ids(partial) == _covered(answered)
    assert len(g.closed_ids(partial)) == 8
    assert g.closed_ids(partial) & _covered(others) == frozenset()
    assert g.record_problems(partial) == []
    assert g.gate_problems(partial, rehearsal=True) == [f"{item}: not asked" for item in others]
    expected = g._blocks_of(skeleton)
    found = g._blocks_of(partial)
    for item in others:
        assert g.asked_question(partial, item) is None, item
        assert g.ruled_selection(partial)[item] is None, item
        assert g.selection_kind(partial, item) == "NOT_ASKED", item
        assert found[item] == expected[item], item
        assert "**Question as asked:** NOT YET ASKED" in found[item], item
        assert g.NOT_YET_RULED in found[item], item
    for item in answered:
        assert g.ruled_value(partial, item) == g.LABEL_TO_VALUE[item][g.OFFERED_OPTIONS[item][0]]
    # The typed form stops after call 3: it closes the ids of calls 1-3 but R53-04.
    typed = g.rehearse("typed")
    through_three = [item for call in g.ASK_CALLS[:3] for item in call]
    assert g.closed_ids(typed) == _covered(through_three) - {"R53-04"}
    assert len(g.closed_ids(typed)) == 11
    assert g.gate_problems(typed, rehearsal=True) == [
        f"{item}: not asked" for item in g.ITEM_IDS if item not in through_three
    ]


def test_not_ruling_now_closes_nothing() -> None:
    form = g.rehearse("all-not-ruling")
    assert g.closed_ids(form) == frozenset()
    assert g.open_after_ruling(form) == frozenset()
    assert g.gate_problems(form, rehearsal=True) == []
    assert g.record_problems(form) == []
    for item in g.ITEM_IDS:
        assert g.selection_kind(form, item) == "NOT_RULING_NOW", item
        assert g.ruled_value(form, item) == "NOT_RULED", item
    assert "NOT_RULED" not in g.CLOSING_VALUES
    assert g.FREE_TEXT_RECORDED not in g.CLOSING_VALUES
    # One item answered Not ruling now among first labels: exactly its ids stay open.
    answers = g.rehearsal_answers("all-first")
    answers["G_CR5129"] = (g.NOT_RULING_NOW, None)
    mixed = g.apply_answers(_skeleton(), answers, asked_on=ASKED_ON)
    assert g.record_problems(mixed) == [] and g.gate_problems(mixed) == []
    everything = _covered(g.ITEM_IDS)
    assert g.closed_ids(mixed) == everything - _covered(["G_CR5129"])
    assert everything - g.closed_ids(mixed) == frozenset(g.COVERS["G_CR5129"])
    assert len(everything - g.closed_ids(mixed)) == 41


def test_a_typed_answer_is_recorded_verbatim_and_closes_nothing() -> None:
    assert g.NOTES_ENCODING == "BACKSLASH_ESCAPED_V1"
    assert g.TYPED_ITEMS == ("R53_04",)
    assert g.typed_answer_items is g.free_text_items
    typed_form = g.rehearse("typed")
    typed = g.rehearsal_typed_text("R53_04")
    assert '"' in typed and chr(92) in typed and chr(0xE9) in typed
    assert g.decoded_notes(typed_form, "R53_04") == typed
    escaped = g.free_text_notes(typed_form, "R53_04")
    assert escaped is not None and chr(92) + '"' in escaped and chr(92) * 2 in escaped
    assert g.ruled_selection(typed_form)["R53_04"] == g.OTHER_LABEL
    assert g.selection_kind(typed_form, "R53_04") == "OTHER_FREE_TEXT"
    assert g.ruled_value(typed_form, "R53_04") == g.FREE_TEXT_RECORDED == "FREE_TEXT_RECORDED"
    assert g.typed_answer_items(typed_form) == ("R53_04",)
    assert "R53-04" not in g.closed_ids(typed_form)
    # One item of each kind: a typed answer round-trips exactly and closes nothing, and typed
    # text equal to an offered label is still typed text, never that option.
    line = (
        " " + TEST_INPUT + ' with a "double quote", a ' + chr(92) + " backslash, a new line"
        + chr(10) + "a tab" + chr(9) + "a letter " + chr(0xE9) + " and a trailing space "
    )
    for item in ("V50R3_01", "R53_04", "NEXT"):
        applied = _applied(item, g.OTHER_LABEL, line)
        assert g.decoded_notes(applied, item) == line, item
        assert "\r" not in applied, item
        assert g.record_problems(applied) == [], item
        assert g.gate_problems(applied)[-1] == g.REHEARSAL_TEXT_PROBLEM, item
        assert g.ruled_value(applied, item) == g.FREE_TEXT_RECORDED, item
        assert g.closed_ids(applied) == frozenset(), item
        assert g.typed_answer_items(applied) == (item,), item
        for label in g.OFFERED_OPTIONS[item]:
            same = _applied(item, g.OTHER_LABEL, label)
            assert g.ruled_value(same, item) == g.FREE_TEXT_RECORDED, (item, label)
            assert g.closed_ids(same) == frozenset(), (item, label)


def test_apply_answers_refuses_what_it_cannot_store() -> None:
    skeleton = _skeleton()
    ruled = _applied("P54_W1", g.ACCEPT_LABEL)
    assert g.checkpoint_state(ruled) == "PERFORMED"
    no_question = _without_line(skeleton, "R54_01", "**Question as asked:**")
    no_options = _without_line(skeleton, "R54_01", "**Options offered, in order:**")
    cases = {
        "unknown item": ({"NOPE": (g.NOT_RULING_NOW, None)}, skeleton, ASKED_ON),
        "a v6.1 item": ({"CR49": (g.NOT_RULING_NOW, None)}, skeleton, ASKED_ON),
        "a tuple of labels": ({"P54_W1": ((g.ACCEPT_LABEL,), None)}, skeleton, ASKED_ON),
        "no label": ({"P54_W1": (None, None)}, skeleton, ASKED_ON),
        "a label not offered": ({"P54_W1": ("Maybe", None)}, skeleton, ASKED_ON),
        "a label of another item kind": ({"P54_W1": ("Ratify", None)}, skeleton, ASKED_ON),
        "text beside an offered label": (
            {"P54_W1": (g.ACCEPT_LABEL, TEST_INPUT)},
            skeleton,
            ASKED_ON,
        ),
        "Other without text": ({"P54_W1": (g.OTHER_LABEL, None)}, skeleton, ASKED_ON),
        "Other with whitespace text": ({"P54_W1": (g.OTHER_LABEL, " \t ")}, skeleton, ASKED_ON),
        "an already-ruled item": ({"P54_W1": (g.FIX_LATER_LABEL, None)}, ruled, ASKED_ON),
        "a missing question line": ({"R54_01": ("Ratify", None)}, no_question, ASKED_ON),
        "a missing options line": ({"R54_01": ("Ratify", None)}, no_options, ASKED_ON),
        "a short date": ({"P54_W1": (g.NOT_RULING_NOW, None)}, skeleton, "2026-1-1"),
        "not a date": ({"P54_W1": (g.NOT_RULING_NOW, None)}, skeleton, "not-a-date"),
        "no such day": ({"P54_W1": (g.NOT_RULING_NOW, None)}, skeleton, "2026-02-31"),
        "the rehearsal date": ({"P54_W1": (g.NOT_RULING_NOW, None)}, skeleton, SYNTHETIC_DATE),
        "one bad item voids the set": (
            {"P54_W1": (g.NOT_RULING_NOW, None), "R54_02": ("Maybe", None)},
            skeleton,
            ASKED_ON,
        ),
    }
    for label, (answers, text, date) in cases.items():
        _refused(answers, text, date)
        assert label
    for date in OUT_OF_WINDOW_DATES:
        _refused({"P54_W1": (g.NOT_RULING_NOW, None)}, asked_on=date)
    # The rehearsal date is accepted only by the rehearsal's own call.
    assert g.apply_answers(
        skeleton, {"P54_W1": (g.NOT_RULING_NOW, None)}, asked_on=SYNTHETIC_DATE, rehearsal=True
    )
    escape = TEST_INPUT + chr(0x1B)
    with pytest.raises(g.AnswerRefusedError) as caught:
        g.apply_answers(skeleton, {"R54_02": (g.OTHER_LABEL, escape)}, asked_on=ASKED_ON)
    assert isinstance(caught.value.__cause__, g.NotesNotRepresentableError)
    flagged = frozenset({"R54_02"})
    recorded = g.apply_answers(
        skeleton, {"R54_02": (g.OTHER_LABEL, escape)}, asked_on=ASKED_ON, not_representable=flagged
    )
    assert NOTES_LABEL + "NOT REPRESENTABLE" in recorded
    assert g.selection_kind(recorded, "R54_02") == "OTHER_NOT_REPRESENTABLE"
    assert g.ruled_value(recorded, "R54_02") == g.NOT_RULED
    assert g.closed_ids(recorded) == frozenset()
    assert g.record_problems(recorded) == []
    _refused({"R54_02": (g.OTHER_LABEL, TEST_INPUT)}, not_representable=flagged)
    _refused({"R54_02": ("Ratify", None)}, not_representable=flagged)
    _refused({"P54_W1": (g.NOT_RULING_NOW, None)}, not_representable=flagged)
    assert g.checkpoint_state(skeleton) == "NOT_PERFORMED"


def test_a_ruled_item_is_never_overwritten_is_load_bearing(monkeypatch) -> None:
    ruled = _applied("G_CR5129", g.ACCEPT_LABEL)
    answers = {"G_CR5129": (g.FIX_LATER_LABEL, None)}
    _refused(answers, ruled)
    # Disarm leg, in memory only: the never-overwrite check lets an overwrite through.
    monkeypatch.setattr(g, "_is_unruled", lambda body: True)
    overwritten = g.apply_answers(ruled, answers, asked_on=ASKED_ON)
    assert overwritten != ruled
    assert g.ruled_selection(overwritten)["G_CR5129"] == g.FIX_LATER_LABEL
    monkeypatch.undo()
    _refused(answers, ruled)
    assert g.ruled_selection(ruled)["G_CR5129"] == g.ACCEPT_LABEL


def test_every_rehearsed_form_passes_every_record_check() -> None:
    skeleton = _skeleton()
    everything = _covered(g.ITEM_IDS)
    assert len(everything) == 80
    forms = {name: g.rehearse(name) for name in EXPECTED_FORMS}
    for name, form in forms.items():
        answers = g.rehearsal_answers(name)
        assert form != skeleton, name
        assert g.record_problems(form) == [], name
        assert g.checkpoint_header(form) == g.checkpoint_header(skeleton), name
        assert g.agent_authored_checkpoint_text(form) == g.agent_authored_checkpoint_text(
            skeleton
        ), name
        assert g.checkpoint_state(form) == "PERFORMED", name
        assert "\r" not in form, name
        for item, (label, typed) in answers.items():
            assert g.ruled_selection(form)[item] == label, (name, item)
            assert g.asked_question(form, item) == g.QUESTIONS[item], (name, item)
            assert g.offered_labels(form, item) == g.OFFERED_OPTIONS[item], (name, item)
            if typed is not None:
                assert g.decoded_notes(form, item) == typed, (name, item)
        assert g.rehearsal_problems(form)[0] == g.REHEARSAL_DATE_PROBLEM.format(
            item=g.ITEM_IDS[0]
        ), name
    gate_counts = tuple(len(g.gate_problems(forms[name], rehearsal=True)) for name in forms)
    assert gate_counts == EXPECTED_REHEARSAL_GATE_COUNTS
    assert tuple(len(g.closed_ids(forms[name])) for name in forms) == EXPECTED_CLOSED_COUNTS
    assert g.closed_ids(forms["all-first"]) == everything == g.closed_ids(forms["all-second"])
    assert g.open_after_ruling(forms["all-first"]) == frozenset()
    opened = g.open_after_ruling(forms["all-second"])
    assert len(opened) == 78 and everything - opened == {"NEXT", "NEXT_NONE"}
    assert g.typed_answer_items(forms["typed"]) == ("R53_04",)
    assert [name for name in forms if g.typed_answer_items(forms[name])] == ["typed"]


# ---------------------------------------------------------------------------------------------
# 55-03 Task 2: the committed record (state-tolerant), CLAUDE.md over committed trees (SC5) and
# the post-freeze chain rule (R55-06). The record is read from git at HEAD, never the working
# tree; every other form and chain below is a synthetic test input held in memory.
# ---------------------------------------------------------------------------------------------

OPENING_COMMIT_SHORT: Final[str] = "1e84ed5e89"
CLAUDE_SHA256: Final[str] = "615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1"
CLAUDE_BLOB_ID: Final[str] = "9626182ab33e670505f1718323b568e2c736b043"
# D70-01: the parent of the developer's 8091-B swap e1d67fed21, the last commit holding the
# 9477-B CLAUDE.md these pins describe; HEAD:CLAUDE.md is 8091 B since the swap and grows in
# Phase 73.
CLAUDE_PRE_SWAP_COMMIT: Final[str] = "1673c996d801602c33cd48438fcc0d44299df653"
ROADMAP_PATH: Final[str] = ".planning/ROADMAP.md"


def _on_disk_problems() -> list[str]:
    """The committed-record check: the unruled skeleton exactly, or a ruled form with no record
    problem whose agent-authored text is the skeleton's."""
    text = g.committed_checkpoint_text()
    if "\r" in text:
        return ["record: carriage return present"]
    skeleton = g.render_checkpoint_skeleton()
    if text == skeleton:
        return []
    problems = list(g.record_problems(text))
    if g.agent_authored_checkpoint_text(text) != g.agent_authored_checkpoint_text(skeleton):
        problems.append("record: agent-authored text differs from the skeleton's")
    if g.checkpoint_state(text) != "PERFORMED":
        problems.append("record: neither the skeleton nor a ruled form")
    return problems


def test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it(monkeypatch) -> None:
    assert g.CHECKPOINT_RELATIVE_PATH == g.CHECKPOINT_PATH.relative_to(g.REPO_ROOT).as_posix()
    text = g.committed_checkpoint_text()
    assert "\r" not in text
    assert _on_disk_problems() == []
    assert g.checkpoint_state(text) in {"NOT_PERFORMED", "PERFORMED"}
    if g.checkpoint_state(text) == "NOT_PERFORMED":
        assert text == g.render_checkpoint_skeleton()
    # In memory: every rehearsed form, and a relayed form, substituted for the HEAD text passes.
    skeleton = g.render_checkpoint_skeleton()
    relayed = g.apply_answers(skeleton, g.rehearsal_answers("all-first"), asked_on=ASKED_ON)
    forms = {name: g.rehearse(name) for name in g.REHEARSAL_FORMS}
    forms["relayed"] = relayed
    for name, form in forms.items():
        monkeypatch.setattr(g, "committed_checkpoint_text", lambda commit="HEAD", form=form: form)
        assert _on_disk_problems() == [], name
    # Planted malformed forms fail: a Covers line changed in a ruled form, a heading removed
    # from the skeleton, a CRLF skeleton and an empty text.
    covers = g.covers_line("R55_01")
    planted = {
        "a Covers line changed": relayed.replace(covers, covers + ", R99-99", 1),
        "a heading removed": skeleton.replace(g._heading_line("EMS55") + "\n", "", 1),
        "CRLF line endings": skeleton.replace("\n", "\r\n"),
        "an empty text": "",
    }
    for name, form in planted.items():
        assert form != skeleton, name
        monkeypatch.setattr(g, "committed_checkpoint_text", lambda commit="HEAD", form=form: form)
        assert _on_disk_problems() != [], name
    monkeypatch.undo()
    assert _on_disk_problems() == []


def _git_bytes(*args: str) -> bytes:
    return subprocess.run(
        ["git", "-C", str(g.REPO_ROOT), *args], capture_output=True, check=True
    ).stdout


def test_claude_md_is_unchanged_over_committed_trees() -> None:
    assert g.claude_md_problems is g61.claude_md_problems
    assert g61.OPENING_COMMIT.startswith(OPENING_COMMIT_SHORT)
    assert g61.claude_md_problems(g61.OPENING_COMMIT, CLAUDE_PRE_SWAP_COMMIT) == []
    pre_swap = _git_bytes("show", f"{CLAUDE_PRE_SWAP_COMMIT}:CLAUDE.md")
    assert hashlib.sha256(pre_swap).hexdigest() == g.CLAUDE_COMMITTED_SHA256 == CLAUDE_SHA256
    assert len(pre_swap) == g.CLAUDE_COMMITTED_BYTES == 9477
    for commit in (OPENING_COMMIT_SHORT, CLAUDE_PRE_SWAP_COMMIT):
        blob = _git_bytes("rev-parse", f"{commit}:CLAUDE.md").decode("ascii").strip()
        assert blob == CLAUDE_BLOB_ID, commit
    # The SC5 command itself: it compares two commits, never the working tree.
    done = subprocess.run(
        ["git", "-C", str(g.REPO_ROOT), "diff", "--quiet", OPENING_COMMIT_SHORT]
        + [CLAUDE_PRE_SWAP_COMMIT, "--", "CLAUDE.md"],
        capture_output=True,
        check=False,
    )
    assert done.returncode == 0


def test_the_claude_md_pin_is_load_bearing(monkeypatch) -> None:
    opening = g61.OPENING_COMMIT
    assert g61.claude_md_problems(opening, CLAUDE_PRE_SWAP_COMMIT) == []
    monkeypatch.setattr(g61, "CLAUDE_COMMITTED_BYTES", 9476)
    assert g61.claude_md_problems(opening, CLAUDE_PRE_SWAP_COMMIT) == [
        f"CLAUDE.md: 9477 bytes at {opening}, pinned 9476",
        f"CLAUDE.md: 9477 bytes at {CLAUDE_PRE_SWAP_COMMIT}, pinned 9476",
    ]
    monkeypatch.undo()
    monkeypatch.setattr(g61, "CLAUDE_COMMITTED_SHA256", "0" * 64)
    assert g61.claude_md_problems(opening, CLAUDE_PRE_SWAP_COMMIT) == [
        f"CLAUDE.md: the sha256 at {opening} is not the pinned digest",
        f"CLAUDE.md: the sha256 at {CLAUDE_PRE_SWAP_COMMIT} is not the pinned digest",
    ]
    monkeypatch.undo()
    assert g61.CLAUDE_COMMITTED_BYTES == 9477
    assert g61.claude_md_problems(opening, CLAUDE_PRE_SWAP_COMMIT) == []


def _row(sha: str, files: set[str], parents: tuple[str, ...] = ("0" * 40,)):
    return (sha * 20, parents, frozenset(files))


def test_the_post_freeze_chain_rule_is_load_bearing(monkeypatch) -> None:
    assert g.RECORDS_SET == {
        ".planning/suite-runtime/SUITE-MEASURE-PHASE-55.json",
        f"{g.PHASE_RELATIVE_DIR}/55-SUITE-MISMATCH.md",
        f"{g.PHASE_RELATIVE_DIR}/55-RUN-RECORD.md",
        f"{g.PHASE_RELATIVE_DIR}/55-REVIEW-PACKET.md",
    }
    assert g.EMS_RECORD_RELATIVE_PATH == f"{g.PHASE_RELATIVE_DIR}/55-EMS-RECORD.md"
    checkpoint, ems = g.CHECKPOINT_RELATIVE_PATH, g.EMS_RECORD_RELATIVE_PATH
    packet, run = g.PACKET_RELATIVE_PATH, g.RUN_RECORD_RELATIVE_PATH
    measure, mismatch = g.MEASURE_RELATIVE_PATH, g.MISMATCH_RELATIVE_PATH
    e2 = _row("b2", {ems})
    rec = _row("c3", {packet, run, measure})
    ruling = _row("d4", {checkpoint})
    later = _row("e5", {checkpoint})
    tracking = _row("f6", {ROADMAP_PATH})
    clean = {
        "no commit after F": [],
        "E2 alone": [e2],
        "E2, REC": [e2, rec],
        "REC, R": [rec, ruling],
        "E2, REC, R": [e2, rec, ruling],
        "E2, REC, R, R2": [e2, rec, ruling, later],
        "a tracking row after R": [e2, rec, ruling, tracking],
        "REC on the mismatch path": [_row("c3", {packet, run, mismatch}), ruling],
    }
    defects = {
        "a row between REC and R": [e2, rec, tracking, ruling],
        "an R touching two files": [e2, rec, _row("d4", {checkpoint, ROADMAP_PATH})],
        "a REC lacking the run record": [e2, _row("c3", {packet, measure}), ruling],
        "a REC holding both suite records": [e2, _row("c3", {packet, run, measure, mismatch})],
        "a merge row": [e2, rec, ruling, _row("a7", {ROADMAP_PATH}, ("1" * 40, "2" * 40))],
        "a row after R touching tests/": [e2, rec, ruling, _row("a8", {"tests/x.py"})],
        "a tracking row before REC": [e2, tracking, rec, ruling],
        "a second EMS row": [e2, e2, rec, ruling],
    }
    for name, rows in clean.items():
        assert g.post_freeze_chain_problems(rows) == [], name
    for name, rows in defects.items():
        assert len(g.post_freeze_chain_problems(rows)) == 1, name
    # Disarm leg, in memory only: with CHAIN_ARMED False every defect reads [].
    monkeypatch.setattr(g, "CHAIN_ARMED", False)
    for name, rows in defects.items():
        assert g.post_freeze_chain_problems(rows) == [], name
    monkeypatch.undo()
    assert len(g.post_freeze_chain_problems(defects["a merge row"])) == 1
    # Kept rulings: a later record keeps every earlier ruling body exactly.
    skeleton = g.render_checkpoint_skeleton()
    first = g.rehearse("all-first")
    assert g.kept_rulings_problems(first, first) == []
    assert g.kept_rulings_problems(skeleton, first) == []
    assert g.kept_rulings_problems(g.rehearse("partial"), first) == []
    selected = OPTION_LABEL + f'"{g.OFFERED_OPTIONS["R55_01"][0]}"'
    changed = _one_replaced(first, selected, OPTION_LABEL + f'"{g.OFFERED_OPTIONS["R55_01"][1]}"')
    assert g.kept_rulings_problems(first, changed) == [
        "R55_01: the ruling body in the earlier record is not kept in the later one"
    ]
    assert len(g.kept_rulings_problems(first, skeleton)) == 40
