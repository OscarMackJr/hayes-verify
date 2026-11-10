"""Phase 51 gate tests (51-02): the 25 items, the ids each covers, their questions, labels and
descriptions are pinned, neutral and within the tool's limits (HGATE-01, HGATE-03, HGATE-04;
D51-08, D51-09, D51-11, R51-03, R51-04).

No test writes the checkpoint record and none states a developer ruling. Every planted text below
is a synthetic test input held in memory.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v61_closing_gate.py
"""

from __future__ import annotations

import hashlib
import importlib.machinery
import importlib.util
import json
import re
import sys
import types
from typing import Final

import demo3_run_request_builder as builder
import pytest
import test_demo2_layer_confinement as confinement
import v6_closing_packet as packet
import v61_closing_gate as g

NOT_RULING_NOW: Final[str] = "Not ruling now"
QUESTIONS_DIGEST: Final[str] = (
    "3bfda24da85e1c7505b15c43d8194139"
    "9472e1092acb4f46d7891899a6865803"
)

EXPECTED_ASK_CALLS: Final[tuple[tuple[str, ...], ...]] = (
    ("SELFKEY", "IN48", "P48_VERIF", "CR49"),
    ("P50_14", "P50_15", "P50_16", "R50_30"),
    ("DEBT_B6", "DEBT_NOOWN"),
    ("G_V60_GATE", "G_V60_C4C5", "G_P47", "G_P48"),
    ("G_P49", "G_P50", "G_P4445"),
    ("Q_QR44_01", "Q_QR44_02", "Q_QR44_03", "Q_QR44_04"),
    ("Q_R44_98", "Q_R44_101", "Q_R44_102", "Q_R44_118"),
)
EXPECTED_INTENT_VALUES: Final[frozenset[str]] = frozenset(
    {"ACCEPTED_AS_RECORDED", "FIX_LATER", "RATIFIED", "REOPENED", "NOT_RULED"}
)
# R51-04, verbatim id list in its order.
EXPECTED_R51_04_PICKS: Final[tuple[str, ...]] = (
    "R44-96",
    "R44-97",
    "R44-99",
    "R44-100",
    "R44-103",
    "R44-105",
    "R44-113",
    "R44-114",
    "R44-115",
    "R44-119",
    "CR45R2-W2",
    "CR45R2-W3",
)
# D51-11: no item asks a next step. Compared without case.
NEXT_STEP_WORDS: Final[tuple[str, ...]] = (
    "next step",
    "next milestone",
    "run authorization",
    "scope amendment",
    "demo-5",
    "open demo",
)

# The `(Recommended)` ban, the five pinned-text sweeps and the two assessing sweeps.
SWEEPS: Final[tuple[str, ...]] = (
    "(Recommended)",
    "PREFERENCE_RE",
    "AGENT_CONCLUSION_PATTERN",
    "authorizing_text_problems",
    "BARE_WORD",
    "DISCOVERY_TOKENS",
    "assessment_problems",
    "ruling_text_problems",
)


def _hit(sweep: str, text: str, claude: str) -> bool:
    if sweep == "(Recommended)":
        return "(Recommended)" in text
    if sweep == "PREFERENCE_RE":
        return g.PREFERENCE_RE.search(text) is not None
    if sweep == "AGENT_CONCLUSION_PATTERN":
        return g.AGENT_CONCLUSION_PATTERN.search(text) is not None
    if sweep == "authorizing_text_problems":
        return builder.authorizing_text_problems(text) != []
    if sweep == "BARE_WORD":
        return confinement.BARE_WORD.search(text) is not None
    if sweep == "DISCOVERY_TOKENS":
        return any(token in text for token in confinement.DISCOVERY_TOKENS)
    if sweep == "assessment_problems":
        return packet.assessment_problems(text) != []
    if sweep == "ruling_text_problems":
        return packet.ruling_text_problems(text, claude) != []
    raise AssertionError(f"unknown sweep {sweep}")


def _text_problems(texts: list[str]) -> list[str]:
    """One entry per sweep in SWEEPS that fires on a text, as `<sweep>: <text>`. A sweep named in
    g.QUOTE_SPAN_EXEMPT_SWEEPS reads the text outside its quote spans; every other sweep reads the
    whole text (R51-02, R51-05)."""
    claude = packet.opening_claude_text(g.REPO_ROOT)
    problems: list[str] = []
    for text in texts:
        for sweep in SWEEPS:
            scope = g.outside_spans(text) if sweep in g.QUOTE_SPAN_EXEMPT_SWEEPS else text
            if _hit(sweep, scope, claude):
                problems.append(f"{sweep}: {text}")
    return problems


def _all_texts(descriptions: dict[str, dict[str, str]] | None = None) -> list[str]:
    descriptions = g.OPTION_DESCRIPTIONS if descriptions is None else descriptions
    texts: list[str] = []
    for item in g.ITEM_IDS:
        texts += [g.ITEM_HEADERS[item], g.ITEM_TITLES[item]]
        texts += [g.QUESTIONS[item]] if item in g.QUESTIONS else []
        texts += list(g.OFFERED_OPTIONS[item])
        texts += list(descriptions[item].values())
    return texts


def _digest_rows() -> list[list[object]]:
    rows: list[list[object]] = [
        [
            item,
            g.ITEM_HEADERS[item],
            g.ITEM_TITLES[item],
            g.QUESTIONS.get(item, ""),
            list(g.OFFERED_OPTIONS[item]),
            g.OPTION_DESCRIPTIONS[item],
            g.LABEL_TO_VALUE[item],
            list(g.COVERS[item]),
        ]
        for item in g.ITEM_IDS
    ]
    rows.append(["DISCLOSURE_ONLY", list(g.DISCLOSURE_ONLY), list(g.R51_04_PICKS)])
    return rows


def questions_digest() -> str:
    blob = json.dumps(_digest_rows(), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def _token(ident: str) -> re.Pattern[str]:
    """`ident` as a whole token: no letter, digit, `_` or `-` on either side."""
    return re.compile(r"(?<![A-Za-z0-9_-])" + re.escape(ident) + r"(?![A-Za-z0-9_-])")


def _unnamed(item: str, question: str) -> list[str]:
    return [ident for ident in g.COVERS[item] if _token(ident).search(question) is None]


def _items_check() -> types.ModuleType:
    """The committed 51-ITEMS-CHECK.py.txt, loaded without writing bytecode beside it."""
    loader = importlib.machinery.SourceFileLoader("v61_items_check", str(g.ITEMS_CHECK_PATH))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    assert spec is not None
    module = importlib.util.module_from_spec(spec)
    previous = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = previous
    return module


def test_the_items_cover_the_inventory_exactly() -> None:
    check = _items_check()
    assert check.coverage_problems(g) == []
    assert g.DISCLOSURE_ONLY == ("W4",)
    assert g.R51_04_PICKS == check.R51_04_PICKS
    # Planted control: one id dropped from a copy of COVERS is reported.
    covers = {**g.COVERS, "IN48": g.COVERS["IN48"][1:]}
    planted = types.SimpleNamespace(COVERS=covers, DISCLOSURE_ONLY=g.DISCLOSURE_ONLY)
    assert check.coverage_problems(planted) == ["IN48-01: covered by no item"]


def test_questions_are_pinned_neutral_and_within_tool_limits() -> None:
    assert g.ASK_CALLS == EXPECTED_ASK_CALLS
    assert [len(call) for call in g.ASK_CALLS] == [4, 4, 2, 4, 3, 4, 4]
    assert len(g.ITEM_IDS) == 25 and len(set(g.ITEM_IDS)) == 25
    assert g.ITEM_IDS == tuple(item for call in EXPECTED_ASK_CALLS for item in call)
    assert g.SINGLE_ITEMS + g.GROUP_ITEMS + g.Q11_ITEMS == g.ITEM_IDS
    assert (len(g.SINGLE_ITEMS), len(g.GROUP_ITEMS), len(g.Q11_ITEMS)) == (10, 7, 8)
    assert set(g.ITEM_HEADERS) == set(g.ITEM_TITLES) == set(g.COVERS) == set(g.ITEM_IDS)
    assert set(g.OFFERED_OPTIONS) == set(g.OPTION_DESCRIPTIONS) == set(g.ITEM_IDS)
    assert set(g.LABEL_TO_VALUE) == set(g.ITEM_IDS)
    assert set(g.QUESTIONS) <= set(g.ITEM_IDS)
    assert set(g.ITEM_IDS) - set(g.QUESTIONS) <= set(g.Q11_ITEMS)
    assert g.INTENT_VALUES == EXPECTED_INTENT_VALUES
    assert g.NOT_RULING_NOW == NOT_RULING_NOW
    for item in g.ITEM_IDS:
        assert len(g.ITEM_HEADERS[item]) <= 12, item
        labels = g.OFFERED_OPTIONS[item]
        assert 2 <= len(labels) <= 4, item
        assert len(set(labels)) == len(labels), item
        assert labels[-1] == NOT_RULING_NOW, item
        assert set(g.OPTION_DESCRIPTIONS[item]) == set(labels), item
        assert set(g.LABEL_TO_VALUE[item]) == set(labels), item
        assert set(g.LABEL_TO_VALUE[item].values()) <= g.INTENT_VALUES, item
    for item in g.SINGLE_ITEMS + g.GROUP_ITEMS:
        assert g.OFFERED_OPTIONS[item] == (
            "Accept the outcome as recorded",
            "Fix in a later milestone",
            NOT_RULING_NOW,
        ), item
    for item in g.Q11_ITEMS:
        assert g.OFFERED_OPTIONS[item] == ("Ratify", "Reopen", NOT_RULING_NOW), item
    assert _text_problems(_all_texts()) == []
    assert questions_digest() == QUESTIONS_DIGEST


def test_each_question_names_every_id_it_covers() -> None:
    assert set(g.QUESTIONS) <= set(g.COVERS)
    for item, question in g.QUESTIONS.items():
        assert _unnamed(item, question) == [], item
    # Planted control: a question with one id taken out reports exactly that id.
    question = g.QUESTIONS["CR49"].replace("CR49-W3, ", "")
    assert _unnamed("CR49", question) == ["CR49-W3"]


def test_the_twelve_further_picks_are_named_in_the_44_45_group_question() -> None:
    assert g.R51_04_PICKS == EXPECTED_R51_04_PICKS
    question = g.QUESTIONS["G_P4445"]
    assert [pick for pick in g.R51_04_PICKS if _token(pick).search(question) is None] == []
    assert set(g.R51_04_PICKS) <= set(g.COVERS["G_P4445"])
    others = {ident for item, ids in g.COVERS.items() if item != "G_P4445" for ident in ids}
    assert set(g.R51_04_PICKS) & others == set()
    assert "orchestrator picks under R44-95" in question


def _next_step_problems(texts: list[str]) -> list[str]:
    problems = [
        f"{word}: {text}" for text in texts for word in NEXT_STEP_WORDS if word in text.lower()
    ]
    problems += [
        f"{name}: {text}"
        for text in texts
        for name in ("NEXT", "NEXT_NONE")
        if _token(name).search(text) is not None
    ]
    return problems


def test_no_item_asks_a_next_step() -> None:
    assert {"NEXT", "NEXT_NONE"} & set(g.ITEM_IDS) == set()
    assert {"NEXT", "NEXT_NONE"} & set(g.COVERS) == set()
    assert _next_step_problems(_all_texts()) == []
    # Planted controls: a next-step label and the Phase 46 item name each fire.
    assert _next_step_problems(["open DEMO-5 next"]) == [
        "demo-5: open DEMO-5 next",
        "open demo: open DEMO-5 next",
    ]
    assert _next_step_problems(["see NEXT_NONE"]) == ["NEXT_NONE: see NEXT_NONE"]


def test_each_sweep_is_load_bearing_over_pinned_text(monkeypatch) -> None:
    planted_texts = {
        "(Recommended)": "Keep (Recommended)",
        "PREFERENCE_RE": "We prefer this",
        "AGENT_CONCLUSION_PATTERN": "The debt is accepted",
        "authorizing_text_problems": "it is authorized",
        "BARE_WORD": "sup" + "ported",
        "DISCOVERY_TOKENS": "run_" + "evaluation",
        "assessment_problems": "This is low risk and harmless.",
        "ruling_text_problems": "The developer accepted the item.",
    }
    assert set(planted_texts) == set(SWEEPS)
    assert _text_problems(_all_texts()) == []
    label = g.ACCEPT_LABEL
    for sweep, plant in planted_texts.items():
        descriptions = {item: dict(labels) for item, labels in g.OPTION_DESCRIPTIONS.items()}
        descriptions["DEBT_NOOWN"][label] += " " + plant
        planted = descriptions["DEBT_NOOWN"][label]
        assert f"{sweep}: {planted}" in _text_problems(_all_texts(descriptions)), sweep
        others = tuple(name for name in SWEEPS if name != sweep)
        monkeypatch.setattr(sys.modules[__name__], "SWEEPS", others)
        assert f"{sweep}: {planted}" not in _text_problems(_all_texts(descriptions)), sweep
        monkeypatch.undo()
        assert f"{sweep}: {planted}" in _text_problems(_all_texts(descriptions)), sweep


# ---------------------------------------------------------------------------------------------
# 51-02 Task 3: the eight Q11 picks quote their source verbatim inside a span that is exempt only
# from the five members R51-02 and R51-05 name (D51-12, D51-13, R51-07).
# ---------------------------------------------------------------------------------------------

EXPECTED_EXEMPT_SWEEPS: Final[tuple[str, ...]] = (
    "(Recommended)",
    "PREFERENCE_RE",
    "AGENT_CONCLUSION_PATTERN",
    "assessment_problems",
    "ruling_text_problems",
)
# Leg b: one trigger per exempt member, planted outside the span.
EXEMPT_TRIGGERS: Final[dict[str, str]] = {
    "(Recommended)": "(Recommended)",
    "PREFERENCE_RE": "prefer",
    "AGENT_CONCLUSION_PATTERN": "should",
    "assessment_problems": "recommend",
    "ruling_text_problems": "recommend",
}
# Leg c: the sweeps that still read inside the span, each with a planted text.
SPAN_SWEPT_PLANTS: Final[dict[str, str]] = {
    "authorizing_text_problems": "it is authorized",
    "BARE_WORD": "sup" + "ported",
    "DISCOVERY_TOKENS": "run_" + "evaluation",
}
QR44_ITEMS: Final[tuple[str, ...]] = ("Q_QR44_01", "Q_QR44_02", "Q_QR44_03", "Q_QR44_04")


def _source_text() -> str:
    return packet.blob_at(g.REPO_ROOT, "HEAD", g.Q11_SOURCE_PATH).decode("utf-8")


def test_the_q11_questions_quote_their_source_verbatim() -> None:
    source = _source_text()
    heading = "## R44-95, developer message (verbatim)"
    assert source.count(f'{heading}\n\n"{g.R44_95_DELEGATION}"\n') == 1
    for item in g.Q11_ITEMS:
        question = g.QUESTIONS[item]
        spans = g.quote_spans(question)
        assert len(spans) == 1, item
        assert spans[0].encode("utf-8") == g.q11_quote(item).encode("utf-8"), item
        assert spans[0] == g.Q11_QUOTES[g.Q11_SOURCE[item]], item
        assert "R44-95" in g.outside_spans(question), item
        assert question.count(g.QUOTE_BEGIN) == 1 and question.count(g.QUOTE_END) == 1, item
    assert len({g.quote_spans(g.QUESTIONS[item])[0] for item in QR44_ITEMS}) == 1
    # R44-118 has no question block: its slice is the bullet alone.
    bullet = g.q11_quote("Q_R44_118")
    assert bullet.startswith("- R44-118 (U4):") and "**Question:**" not in bullet
    assert re.search(r"^## R44-118\b", source, re.MULTILINE) is None
    for item in ("Q_R44_98", "Q_R44_101", "Q_R44_102", "Q_QR44_01"):
        assert g.q11_quote(item).startswith("**Question:**"), item
    # Planted control: one byte changed inside a span fails the byte equality.
    question = g.QUESTIONS["Q_R44_98"]
    changed = question.replace("PR44-03 (Info)", "PR44-03 (lnfo)", 1)
    assert changed != question
    assert g.quote_spans(changed)[0].encode("utf-8") != g.q11_quote("Q_R44_98").encode("utf-8")


def test_each_q11_pick_is_its_own_question_in_two_calls_of_four() -> None:
    assert g.ASK_CALLS[5:] == (
        ("Q_QR44_01", "Q_QR44_02", "Q_QR44_03", "Q_QR44_04"),
        ("Q_R44_98", "Q_R44_101", "Q_R44_102", "Q_R44_118"),
    )
    assert set(g.QUESTIONS) == set(g.ITEM_IDS)
    picks = [g.COVERS[item] for item in g.Q11_ITEMS]
    assert picks == [
        ("QR44-01",), ("QR44-02",), ("QR44-03",), ("QR44-04",),
        ("R44-98",), ("R44-101",), ("R44-102",), ("R44-118",),
    ]
    for item in g.Q11_ITEMS:
        pick = g.COVERS[item][0]
        question = g.QUESTIONS[item]
        assert question.startswith(f"{pick}, an orchestrator pick under R44-95 "), item
        assert question.endswith("\nRatify or reopen this pick?"), item
        assert g.OFFERED_OPTIONS[item] == ("Ratify", "Reopen", NOT_RULING_NOW), item
        sentence = f"{pick} is one of four ids accepted by the one selection R44-104 quoted below."
        assert (sentence in question) == (item in QR44_ITEMS), item


def test_the_quote_span_exempt_set_is_exactly_the_ruled_five() -> None:
    assert g.QUOTE_SPAN_EXEMPT_SWEEPS == EXPECTED_EXEMPT_SWEEPS
    assert len(set(g.QUOTE_SPAN_EXEMPT_SWEEPS)) == 5
    assert set(g.QUOTE_SPAN_EXEMPT_SWEEPS) < set(SWEEPS)
    assert set(SWEEPS) - set(g.QUOTE_SPAN_EXEMPT_SWEEPS) == set(SPAN_SWEPT_PLANTS)


def _inside_span(question: str, plant: str) -> str:
    """`question` with `plant` added at the start of its one span."""
    return question.replace(g.QUOTE_BEGIN + "\n", g.QUOTE_BEGIN + "\n" + plant + " ", 1)


def _exemption_leg_failures(monkeypatch) -> list[str]:
    """Per exempt member: (a) removed from the tuple in memory, it fires on the real R44-98
    span; (b) with the full tuple, its trigger outside the span fires; (c) with the full tuple,
    authorizing, BARE_WORD and DISCOVERY plants inside the span fire. Each failure names its
    member."""
    question = g.QUESTIONS["Q_R44_98"]
    failures: list[str] = []
    for member in g.QUOTE_SPAN_EXEMPT_SWEEPS:
        reduced = tuple(name for name in g.QUOTE_SPAN_EXEMPT_SWEEPS if name != member)
        monkeypatch.setattr(g, "QUOTE_SPAN_EXEMPT_SWEEPS", reduced)
        if f"{member}: {question}" not in _text_problems([question]):
            failures.append(f"{member}: leg a")
        monkeypatch.undo()
        planted = question + " " + EXEMPT_TRIGGERS[member]
        if f"{member}: {planted}" not in _text_problems([planted]):
            failures.append(f"{member}: leg b")
        for sweep, plant in SPAN_SWEPT_PLANTS.items():
            inside = _inside_span(question, plant)
            assert g.quote_spans(inside)[0].startswith(plant)
            if f"{sweep}: {inside}" not in _text_problems([inside]):
                failures.append(f"{member}: leg c {sweep}")
    return failures


def test_the_quote_span_exemption_is_load_bearing(monkeypatch) -> None:
    assert _exemption_leg_failures(monkeypatch) == []
    assert g.QUOTE_SPAN_EXEMPT_SWEEPS == EXPECTED_EXEMPT_SWEEPS
    assert _text_problems([g.QUESTIONS[item] for item in g.Q11_ITEMS]) == []


# ---------------------------------------------------------------------------------------------
# 51-03 Task 1: the checkpoint record grammar (HGATE-04). Every answer below is a synthetic test
# input applied in memory to the skeleton; no test reads or writes the record on disk.
# ---------------------------------------------------------------------------------------------

ASKED_ON: Final[str] = "2026-11-07"
TEST_INPUT: Final[str] = "TEST INPUT -- not a developer statement"
OPTION_LABEL: Final[str] = "**Option selected (verbatim):** "
NOTES_LABEL: Final[str] = "**Free-text notes (verbatim):** "
PROVENANCE_LINE: Final[str] = (
    "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on "
    f"{ASKED_ON}; not relayed through any subagent."
)
RULING_HEADING: Final[str] = "### Developer Ruling"
AGENT_PROVENANCE: Final[str] = "**Provenance:** Recorded by an agent, not by AskUserQuestion."
EXPECTED_HEADER_STATEMENTS: Final[tuple[str, ...]] = (
    "This record was written by an agent and holds no ruling.",
    "Only the orchestrator writes a ruling field, verbatim from its own AskUserQuestion.",
    "The record is committed alone.",
    "A partial ruling closes only the ids its answered questions name.",
    "This checkpoint is never auto-approvable, whatever `workflow.auto_advance` says.",
    "Until this checkpoint is performed, this record says that it has not been performed.",
    "No answer starts or prepares a run.",
)
OUT_OF_WINDOW_DATES: Final[tuple[str, ...]] = ("1900-01-01", "2026-11-06", "2099-12-31")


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


def test_the_skeleton_header_carries_every_pinned_statement() -> None:
    skeleton = _skeleton()
    header = g.checkpoint_header(skeleton)
    assert header and not header.startswith("## ")
    assert g.HEADER_STATEMENTS == EXPECTED_HEADER_STATEMENTS
    assert len(set(g.HEADER_STATEMENTS)) == 7
    for statement in g.HEADER_STATEMENTS:
        assert header.count(statement) == 1, statement
        assert skeleton.count(statement) == 1, statement
    authored = g.agent_authored_checkpoint_text(skeleton)
    assert header in authored
    assert g.NOT_YET_RULED not in authored.split("\n")
    assert RULING_HEADING not in authored.split("\n")
    assert _text_problems(authored.split("\n")) == []
    assert "(Recommended)" not in skeleton
    # Each item's block, in order: heading, Presented in, Covers ids, question, options, ruling.
    lines = skeleton.split("\n")
    for item in g.ITEM_IDS:
        start = lines.index(g._heading_line(item))
        assert lines[start : start + 13] == [
            g._heading_line(item),
            "",
            "**Presented in:** 51-REVIEW-PACKET.md " + chr(0xA7) + " " + item,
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
    # Planted control: an agent conclusion added to the header is reported by its sweep alone.
    marker = EXPECTED_HEADER_STATEMENTS[4]
    planted = skeleton.replace(marker, "This should be read. " + marker)
    assert planted != skeleton
    found = _text_problems(g.agent_authored_checkpoint_text(planted).split("\n"))
    assert [problem.split(":")[0] for problem in found] == [
        "AGENT_CONCLUSION_PATTERN",
        "assessment_problems",
        "ruling_text_problems",
    ]


def test_checkpoint_state_is_not_performed_until_a_ruling_exists() -> None:
    skeleton = _skeleton()
    assert g.checkpoint_state(skeleton) == "NOT_PERFORMED"
    assert g.record_problems(skeleton) == []
    assert g.asked_item_problems(skeleton) == []
    assert skeleton.count(RULING_HEADING) == len(g.ITEM_IDS) == 25
    assert "\r" not in skeleton
    assert all(value is None for value in g.ruled_selection(skeleton).values())
    assert all(g.asked_question(skeleton, item) is None for item in g.ITEM_IDS)
    assert g.closed_ids(skeleton) == frozenset()
    ruled = _hand_ruled(skeleton, "CR49", _ruling_lines(NOT_RULING_NOW))
    assert g.checkpoint_state(ruled) == "PERFORMED"
    assert g.ruled_selection(ruled)["CR49"] == NOT_RULING_NOW
    in_header = _insert_in_header(skeleton, [OPTION_LABEL + '"Ratify"'])
    assert g.checkpoint_state(in_header) == "PERFORMED"
    assert "record: ruling line outside every item's ruling body" in g.record_problems(in_header)
    mention = _insert_in_header(skeleton, ["See " + OPTION_LABEL + "for the grammar."])
    assert g.checkpoint_state(mention) == "NOT_PERFORMED"
    # A ruled form reads PERFORMED and passes; agent text, no provenance or a bad date fail.
    answered = _applied("CR49", g.ACCEPT_LABEL)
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
    sentence = g.PROVENANCE_SENTENCE_PROBLEM.format(item="CR49")
    assert sentence in g.record_problems(agent_text)
    assert sentence in g.record_problems(bad_date)


def test_typed_text_round_trips_exactly() -> None:
    typed = (
        " " + TEST_INPUT + ' with a "double quote", a ' + chr(92) + " backslash, a new line"
        + chr(10) + "a tab" + chr(9) + "a letter " + chr(0xE9) + " and a trailing space "
    )
    for item in g.ITEM_IDS:
        applied = _applied(item, "Other", typed)
        assert g.decoded_notes(applied, item) == typed, item
        assert "\r" not in applied, item
        assert g.record_problems(applied) == [], item
        assert g.selection_kind(applied, item) == "OTHER_FREE_TEXT", item
        assert g.ruled_value(applied, item) == g.FREE_TEXT_RECORDED == "FREE_TEXT_RECORDED"
        assert g.closed_ids(applied) == frozenset(), item
        assert g.free_text_items(applied) == (item,), item
        assert g.asked_question(applied, item) == g.QUESTIONS[item], item
        # Typed text equal to an offered label is still typed text, never that option.
        for label in g.OFFERED_OPTIONS[item]:
            same = _applied(item, "Other", label)
            assert g.ruled_value(same, item) == g.FREE_TEXT_RECORDED, (item, label)
            assert g.closed_ids(same) == frozenset(), (item, label)
    for item in g.ITEM_IDS:
        for label in g.OFFERED_OPTIONS[item]:
            applied = _applied(item, label)
            value = g.LABEL_TO_VALUE[item][label]
            assert g.record_problems(applied) == [], (item, label)
            assert g.ruled_value(applied, item) == value, (item, label)
            assert g.decoded_notes(applied, item) is None, (item, label)
            closes = frozenset(g.COVERS[item]) if value != "NOT_RULED" else frozenset()
            assert g.closed_ids(applied) == closes, (item, label)


def test_apply_answers_refuses_what_it_cannot_store() -> None:
    skeleton = _skeleton()
    ruled = _applied("P50_14", g.ACCEPT_LABEL)
    assert g.checkpoint_state(ruled) == "PERFORMED"
    cases = {
        "unknown item": ({"NEXT": (NOT_RULING_NOW, None)}, skeleton, ASKED_ON),
        "a tuple of labels": ({"CR49": ((g.ACCEPT_LABEL,), None)}, skeleton, ASKED_ON),
        "a label not offered": ({"CR49": ("Maybe", None)}, skeleton, ASKED_ON),
        "a label of another item kind": ({"CR49": ("Ratify", None)}, skeleton, ASKED_ON),
        "text beside an offered label": (
            {"CR49": (g.ACCEPT_LABEL, TEST_INPUT)},
            skeleton,
            ASKED_ON,
        ),
        "Other without text": ({"CR49": ("Other", None)}, skeleton, ASKED_ON),
        "Other with empty text": ({"CR49": ("Other", "")}, skeleton, ASKED_ON),
        "Other with whitespace text": ({"CR49": ("Other", " \t ")}, skeleton, ASKED_ON),
        "an already-ruled item": ({"P50_14": (g.FIX_LATER_LABEL, None)}, ruled, ASKED_ON),
        "a short date": ({"CR49": (NOT_RULING_NOW, None)}, skeleton, "2026-1-1"),
        "not a date": ({"CR49": (NOT_RULING_NOW, None)}, skeleton, "not-a-date"),
        "month 13": ({"CR49": (NOT_RULING_NOW, None)}, skeleton, "2026-13-01"),
        "no such day": ({"CR49": (NOT_RULING_NOW, None)}, skeleton, "2026-02-31"),
        "one bad item voids the set": (
            {"CR49": (NOT_RULING_NOW, None), "Q_R44_98": ("Maybe", None)},
            skeleton,
            ASKED_ON,
        ),
    }
    for label, (answers, text, date) in cases.items():
        _refused(answers, text, date)
        assert label
    for date in OUT_OF_WINDOW_DATES:
        _refused({"CR49": (NOT_RULING_NOW, None)}, asked_on=date)
    assert g.apply_answers(skeleton, {"CR49": (NOT_RULING_NOW, None)}, asked_on="2026-01-01")
    escape = TEST_INPUT + chr(0x1B)
    with pytest.raises(g.AnswerRefusedError) as caught:
        g.apply_answers(skeleton, {"Q_R44_98": ("Other", escape)}, asked_on=ASKED_ON)
    assert isinstance(caught.value.__cause__, g.NotesNotRepresentableError)
    flagged = frozenset({"Q_R44_98"})
    recorded = g.apply_answers(
        skeleton, {"Q_R44_98": ("Other", escape)}, asked_on=ASKED_ON, not_representable=flagged
    )
    assert OPTION_LABEL + '"Other"' in recorded
    assert NOTES_LABEL + "NOT REPRESENTABLE" in recorded
    assert g.selection_kind(recorded, "Q_R44_98") == "OTHER_NOT_REPRESENTABLE"
    assert g.ruled_value(recorded, "Q_R44_98") == g.NOT_RULED == "NOT_RULED"
    assert g.closed_ids(recorded) == frozenset()
    assert g.record_problems(recorded) == []
    _refused({"Q_R44_98": ("Other", TEST_INPUT)}, not_representable=flagged)
    _refused({"Q_R44_98": ("Ratify", None)}, not_representable=flagged)
    _refused({"CR49": (NOT_RULING_NOW, None)}, not_representable=flagged)
    assert g.checkpoint_state(skeleton) == "NOT_PERFORMED"


def test_a_ruled_item_is_never_overwritten_is_load_bearing(monkeypatch) -> None:
    ruled = _applied("G_P50", g.ACCEPT_LABEL)
    answers = {"G_P50": (g.FIX_LATER_LABEL, None)}
    _refused(answers, ruled)
    monkeypatch.setattr(g, "_is_unruled", lambda body: True)
    overwritten = g.apply_answers(ruled, answers, asked_on=ASKED_ON)
    assert overwritten != ruled
    assert g.ruled_selection(overwritten)["G_P50"] == g.FIX_LATER_LABEL
    monkeypatch.undo()
    _refused(answers, ruled)
    assert g.ruled_selection(ruled)["G_P50"] == g.ACCEPT_LABEL


# ---------------------------------------------------------------------------------------------
# 51-03 Task 2: the gate predicate and the five rehearsed forms (HGATE-04, SC4). Every form is a
# synthetic test input built in memory; no test reads the record on disk or asserts it is ruled.
# ---------------------------------------------------------------------------------------------

EXPECTED_FORMS: Final[tuple[str, ...]] = (
    "all-accept",
    "all-decline",
    "all-not-ruling",
    "partial",
    "other-free-text",
)
COMPLETE_FORMS: Final[tuple[str, ...]] = tuple(name for name in EXPECTED_FORMS if name != "partial")
SYNTHETIC_DATE: Final[str] = "2026-01-01"
REHEARSAL_PROVENANCE: Final[str] = PROVENANCE_LINE.replace(ASKED_ON, SYNTHETIC_DATE)


def _one_replaced(text: str, old: str, new: str) -> str:
    assert old in text
    return text.replace(old, new, 1)


def _covered(items) -> frozenset[str]:
    return frozenset(ident for item in items for ident in g.COVERS[item])


def test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer() -> None:
    skeleton = _skeleton()
    assert g.REHEARSAL_FORMS == EXPECTED_FORMS
    assert g.SYNTHETIC_PROVENANCE_DATE == SYNTHETIC_DATE
    unasked = [f"{item}: not asked" for item in g.ITEM_IDS]
    assert g.gate_problems(skeleton) == unasked
    assert g.gate_problems(skeleton, rehearsal=True) == unasked
    assert len(unasked) == 25
    for name in COMPLETE_FORMS:
        form = g.rehearse(name)
        assert g.gate_problems(form, rehearsal=True) == [], name
        real = g.gate_problems(form)
        assert real != [], name
        for item in g.ITEM_IDS:
            assert f"{item}: provenance not relayed" in real, (name, item)
    # The same answers relayed with a date in the ruling window and no rehearsal tag pass the real
    # reading only; the rehearsal reading accepts no date but its own.
    relayed = g.apply_answers(
        skeleton, g.rehearsal_answers("all-accept"), asked_on=ASKED_ON
    )
    assert g.gate_problems(relayed) == []
    assert g.gate_problems(relayed, rehearsal=True) == [
        f"{item}: provenance not relayed" for item in g.ITEM_IDS
    ]
    assert "record: the rehearsal tag REHEARSAL_TEXT is present" in g.gate_problems(
        g.rehearse("other-free-text")
    )
    answered = g.rehearse("all-accept")
    assert answered.count(REHEARSAL_PROVENANCE) == 25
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
    assert f"{first}: provenance not relayed" in g.gate_problems(removed, rehearsal=True)
    assert f"{first}: provenance not relayed" in g.gate_problems(replaced, rehearsal=True)
    assert f"{first}: provenance not relayed" in g.gate_problems(bad_date, rehearsal=True)


def test_a_partial_ruling_closes_only_the_ids_it_names() -> None:
    skeleton = _skeleton()
    partial = g.rehearse("partial")
    answered = [item for call in g.ASK_CALLS[:2] for item in call]
    others = [item for item in g.ITEM_IDS if item not in answered]
    assert len(answered) == 8 and len(others) == 17
    assert g.closed_ids(partial) == _covered(answered)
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
        assert g.ruled_value(partial, item) == "ACCEPTED_AS_RECORDED", item


def test_not_ruling_now_closes_nothing() -> None:
    form = g.rehearse("all-not-ruling")
    assert g.closed_ids(form) == frozenset()
    assert g.gate_problems(form, rehearsal=True) == []
    for item in g.ITEM_IDS:
        assert g.selection_kind(form, item) == "NOT_RULING_NOW", item
        assert g.ruled_value(form, item) == "NOT_RULED", item
    # One item answered Not ruling now among accepted ones: exactly its ids stay open.
    answers = g.rehearsal_answers("all-accept")
    answers["G_P49"] = (NOT_RULING_NOW, None)
    mixed = g.apply_answers(_skeleton(), answers, asked_on=SYNTHETIC_DATE)
    assert g.record_problems(mixed) == []
    everything = _covered(g.ITEM_IDS)
    assert g.closed_ids(mixed) == everything - _covered(["G_P49"])
    assert everything - g.closed_ids(mixed) == frozenset(g.COVERS["G_P49"])


def test_every_rehearsed_form_passes_every_record_check() -> None:
    skeleton = _skeleton()
    everything = _covered(g.ITEM_IDS)
    for name in EXPECTED_FORMS:
        form = g.rehearse(name)
        answers = g.rehearsal_answers(name)
        assert form != skeleton, name
        assert g.record_problems(form) == [], name
        assert g.checkpoint_header(form) == g.checkpoint_header(skeleton), name
        assert g.checkpoint_state(form) != "NOT_PERFORMED", name
        assert g.checkpoint_state(form) == "PERFORMED", name
        assert "\r" not in form, name
        for item, (label, typed) in answers.items():
            assert g.ruled_selection(form)[item] == label, (name, item)
            assert g.asked_question(form, item) == g.QUESTIONS[item], (name, item)
            if typed is not None:
                assert g.decoded_notes(form, item) == typed, (name, item)
    assert g.closed_ids(g.rehearse("all-accept")) == everything
    assert g.closed_ids(g.rehearse("all-decline")) == everything
    other = g.rehearse("other-free-text")
    typed_items = ("SELFKEY", "G_P47", "Q_R44_102")
    assert g.OTHER_FREE_TEXT_ITEMS == typed_items
    assert typed_items[0] in g.SINGLE_ITEMS
    assert typed_items[1] in g.GROUP_ITEMS and typed_items[2] in g.Q11_ITEMS
    for item in typed_items:
        typed = g.rehearsal_typed_text(item)
        assert '"' in typed and chr(92) in typed and chr(0xE9) in typed, item
        assert g.decoded_notes(other, item) == typed, item
        assert g.selection_kind(other, item) == "OTHER_FREE_TEXT", item
        assert g.ruled_value(other, item) == "FREE_TEXT_RECORDED", item
    assert g.free_text_items(other) == typed_items
    assert g.closed_ids(other) == everything - _covered(typed_items)
    assert g.closed_ids(other) & _covered(typed_items) == frozenset()


# ---------------------------------------------------------------------------------------------
# 51-04 Task 1: CLAUDE.md over committed trees (SC4) and the no-action rule (CLAUDE.md Scope).
# No test here reads the working-tree CLAUDE.md; it carries the developer's uncommitted swap.
# ---------------------------------------------------------------------------------------------

# The parent of de26f2aedd, the last commit to change CLAUDE.md; its blob differs (measured).
CLAUDE_PLANTED_COMMIT: Final[str] = "cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43"
EXPECTED_RUN_ACTION_WORDS: Final[tuple[str, ...]] = (
    "run",
    "runs",
    "dispatch",
    "push",
    "merge",
    "start",
    "starts",
    "prepare",
    "prepares",
    "activate",
)
PLANTED_ACTION_DESCRIPTION: Final[str] = "CR49: TEST INPUT -- start the next one."


def _pinned_labels() -> list[str]:
    return [label for item in g.ITEM_IDS for label in g.OFFERED_OPTIONS[item]]


def _pinned_descriptions() -> list[str]:
    return [text for item in g.ITEM_IDS for text in g.OPTION_DESCRIPTIONS[item].values()]


def _mapped_values() -> list[str]:
    return sorted({value for mapping in g.LABEL_TO_VALUE.values() for value in mapping.values()})


def test_claude_md_is_unchanged_over_committed_trees() -> None:
    assert g.OPENING_COMMIT == "1e84ed5e898910dccc3bcb19511db861d0011ad7"
    assert len(g.CLAUDE_COMMITTED_SHA256) == 64 and g.CLAUDE_COMMITTED_BYTES == 9477
    assert g.claude_md_problems(g.OPENING_COMMIT, "HEAD") == []
    head = packet.blob_at(g.REPO_ROOT, "HEAD", "CLAUDE.md")
    assert hashlib.sha256(head).hexdigest() == g.CLAUDE_COMMITTED_SHA256
    assert len(head) == g.CLAUDE_COMMITTED_BYTES
    # The SC4 command itself, by subprocess; it compares two commits, never the working tree.
    code, _ = packet._run_git(
        str(g.REPO_ROOT), "diff", "--quiet", "1e84ed5e89", "HEAD", "--", "CLAUDE.md"
    )
    assert code == 0


def test_the_claude_md_pin_is_load_bearing(monkeypatch) -> None:
    assert g.claude_md_problems(g.OPENING_COMMIT, "HEAD") == []
    monkeypatch.setattr(g, "OPENING_COMMIT", CLAUDE_PLANTED_COMMIT)
    planted = g.claude_md_problems(g.OPENING_COMMIT, "HEAD")
    assert planted != []
    assert f"CLAUDE.md: the blob at HEAD differs from the blob at {CLAUDE_PLANTED_COMMIT}" in (
        planted
    )
    assert f"CLAUDE.md: the sha256 at {CLAUDE_PLANTED_COMMIT} is not the pinned digest" in planted
    monkeypatch.undo()
    assert g.OPENING_COMMIT != CLAUDE_PLANTED_COMMIT
    assert g.claude_md_problems(g.OPENING_COMMIT, "HEAD") == []


def test_no_answer_value_starts_a_run() -> None:
    assert g.RUN_ACTION_WORDS == EXPECTED_RUN_ACTION_WORDS
    assert "No answer starts or prepares a run." in g.HEADER_STATEMENTS
    assert set(_mapped_values()) <= g.INTENT_VALUES
    assert g.no_action_problems(_pinned_labels(), _pinned_descriptions(), _mapped_values()) == []
    # Every value a rehearsed form records is an intent value, or typed text recorded as such.
    recorded = {
        g.ruled_value(g.rehearse(name), item) for name in g.REHEARSAL_FORMS for item in g.ITEM_IDS
    }
    assert recorded - g.INTENT_VALUES <= {g.FREE_TEXT_RECORDED}
    assert g.no_action_problems((), (), sorted(recorded - {g.FREE_TEXT_RECORDED})) == []
    # Planted controls: a label, a description and a value, each reported alone.
    assert g.no_action_problems(["Start it"], (), ()) == ["label 'Start it': holds 'start'"]
    assert g.no_action_problems((), [PLANTED_ACTION_DESCRIPTION], ()) == [
        f"description {PLANTED_ACTION_DESCRIPTION!r}: holds 'start'"
    ]
    assert g.no_action_problems((), (), ["RUN_STARTED"]) == [
        "value 'RUN_STARTED': not an intent value"
    ]
    # A word inside a quote span is not the pinned text's own word; a part of a word is no word.
    quoted = f"{g.QUOTE_BEGIN}\nthe run starts\n{g.QUOTE_END}"
    assert g.no_action_problems((), [quoted, "the outrun rerunning"], ()) == []


def test_the_no_action_rule_is_load_bearing(monkeypatch) -> None:
    caught = [f"description {PLANTED_ACTION_DESCRIPTION!r}: holds 'start'"]
    assert g.no_action_problems((), [PLANTED_ACTION_DESCRIPTION], ()) == caught
    monkeypatch.setattr(g, "RUN_ACTION_WORDS", ())
    assert g.no_action_problems((), [PLANTED_ACTION_DESCRIPTION], ()) == []
    monkeypatch.undo()
    assert g.no_action_problems((), [PLANTED_ACTION_DESCRIPTION], ()) == caught


# ---------------------------------------------------------------------------------------------
# 51-04 Task 2: F read from committed records, and the record committed alone after exactly the
# two post-F commits (D51-04, D51-05, D51-06, HGATE-04). Every check holds over the unruled
# record now and over a ruled one after R. Every chain and blob below is a synthetic test input.
# ---------------------------------------------------------------------------------------------

SIM_F: Final[str] = "a1" * 20
SIM_EMS_2: Final[str] = "b2" * 20
SIM_RECORDS: Final[str] = "c3" * 20
SIM_R: Final[str] = "d4" * 20
SIM_EXTRA: Final[str] = "e5" * 20
SIM_TRACKING: Final[str] = "f6" * 20


def _sim_chain(**changes) -> list:
    """F, EMS record 2, the records commit, R and one tracking commit after R, in memory; each
    keyword replaces one row by its role name."""
    rows = {
        "freeze": (SIM_F, ("0" * 40,), frozenset({g.EMS_RECORD_RELATIVE_PATH})),
        "ems_2": (SIM_EMS_2, (SIM_F,), frozenset({g.EMS_RECORD_RELATIVE_PATH})),
        "records": (
            SIM_RECORDS,
            (SIM_EMS_2,),
            frozenset({g.MEASURE_RELATIVE_PATH, g.PACKET_RELATIVE_PATH}),
        ),
        "ruling": (SIM_R, (SIM_RECORDS,), frozenset({g.CHECKPOINT_RELATIVE_PATH})),
        "after": (SIM_TRACKING, (SIM_R,), frozenset({".planning/STATE.md"})),
    }
    rows.update(changes)
    return list(rows.values())


def _sim_problems(chain: list) -> list[str]:
    return g.ruling_commit_problems(
        chain, g.CHECKPOINT_RELATIVE_PATH, g.EMS_RECORD_RELATIVE_PATH, g.RECORDS_PATHS
    )


def test_the_ruling_commit_follows_the_records_commit() -> None:
    assert g.committed_ruling_problems() == []
    assert g.CHECKPOINT_RELATIVE_PATH == g.CHECKPOINT_PATH.relative_to(g.REPO_ROOT).as_posix()
    assert g.RECORDS_PATHS == {
        ".planning/suite-runtime/SUITE-MEASURE-PHASE-51.json",
        g.PACKET_RELATIVE_PATH,
        g.MISMATCH_RELATIVE_PATH,
    }


def test_the_ruling_commit_rule_is_load_bearing() -> None:
    assert _sim_problems(_sim_chain()) == []
    record, ems = g.CHECKPOINT_RELATIVE_PATH, g.EMS_RECORD_RELATIVE_PATH
    chain = _sim_chain()
    tracking_between = chain[:3] + [
        (SIM_TRACKING, (SIM_RECORDS,), frozenset({".planning/STATE.md"})),
        (SIM_R, (SIM_TRACKING,), frozenset({record})),
    ]
    third_between = chain[:3] + [
        (SIM_EXTRA, (SIM_RECORDS,), frozenset({ems})),
        (SIM_R, (SIM_EXTRA,), frozenset({record})),
    ]
    ledger = f"{g.PHASE_RELATIVE_DIR}/51-RED-OBSERVATIONS.md"
    defects = {
        "R touching two files": _sim_chain(
            ruling=(SIM_R, (SIM_RECORDS,), frozenset({record, ledger}))
        ),
        "a third commit between F and R": third_between,
        "a tracking commit between": tracking_between,
        "R with two parents": _sim_chain(
            ruling=(SIM_R, (SIM_RECORDS, SIM_EXTRA), frozenset({record}))
        ),
        "F touching a second file": _sim_chain(
            freeze=(SIM_F, ("0" * 40,), frozenset({ems, g.MEASURE_RELATIVE_PATH}))
        ),
        "a records commit touching CLAUDE.md": _sim_chain(
            records=(SIM_RECORDS, (SIM_EMS_2,), frozenset({g.MEASURE_RELATIVE_PATH, "CLAUDE.md"}))
        ),
        "no EMS record 2 commit": [
            chain[0],
            (SIM_RECORDS, (SIM_F,), chain[2][2]),
            (SIM_R, (SIM_RECORDS,), frozenset({record})),
        ],
        "an empty records commit": _sim_chain(records=(SIM_RECORDS, (SIM_EMS_2,), frozenset())),
        "R's parent is not the records commit": _sim_chain(
            ruling=(SIM_R, (SIM_EMS_2,), frozenset({record}))
        ),
        "no commit changes the record": chain[:3],
        "no F": [],
    }
    for label, planted in defects.items():
        assert _sim_problems(planted) != [], label
    # Commits after R are not examined: a second tracking commit changes nothing.
    # CR51R2-I4 (R51-44): superseded; the record blob and every later touch are examined.
    # Correction (CR51-C3, R51-23): commits after R that change the record are examined.
    later = (SIM_EXTRA, (SIM_TRACKING,), frozenset({"CLAUDE.md", record}))
    # Superseded by CR51-C3 / R51-23: a commit after R that changes the record is refused.
    assert _sim_problems([*_sim_chain(), later]) != []


def test_the_freeze_commit_is_read_from_committed_records() -> None:
    commit = "9f" * 20
    measure = json.dumps({"runs": [{"run_commit": "0" * 40}, {"run_commit": commit}]}).encode()
    line = f"**Run commit F:** {commit}"
    mismatch = f"# Mismatch\n\n{line}\n\nmore text\n".encode()
    assert g.freeze_commit_from(measure, None) == commit
    assert g.freeze_commit_from(measure, mismatch.replace(commit.encode(), b"1" * 40)) == commit
    assert g.freeze_commit_from(None, mismatch) == commit
    short = json.dumps({"runs": [{"run_commit": commit[:10]}]}).encode()
    assert g.freeze_commit_from(short, mismatch) == commit
    assert g.freeze_commit_from(b"not json", mismatch) == commit
    with pytest.raises(g.FreezeCommitError):
        g.freeze_commit_from(None, f"{line}\n\n{line}\n".encode())
    assert g.freeze_commit_from(None, None) is None
    assert g.freeze_commit_from(short, b"no line here\n") is None
    for near_miss in (line.upper(), line + " (F)", " " + line, line[:-1]):
        assert g.freeze_commit_from(None, f"x\n{near_miss}\ny\n".encode()) is None, near_miss
    # The committed records at HEAD: none yet, or one F of 40 hex; never HEAD itself.
    found = g.freeze_commit()
    assert found is None or re.fullmatch("[0-9a-f]{40}", found) is not None
    assert found != packet.head_commit(g.REPO_ROOT)


def _record_check_problems(text: str) -> list[str]:
    """The committed-record check: the unruled skeleton byte for byte, or a form with no record
    problem whose every asked item's question and options lines equal the pins."""
    if "\r" in text:
        return ["record: carriage return present"]
    if text == g.render_checkpoint_skeleton():
        return []
    problems = list(g.record_problems(text))
    for item in g.ITEM_IDS:
        if g.asked_question(text, item) is None:
            continue
        if g.asked_question(text, item) != g.QUESTIONS[item]:
            problems.append(f"{item}: question differs from its pin")
        if g.offered_labels(text, item) != g.OFFERED_OPTIONS[item]:
            problems.append(f"{item}: options differ from their pin")
    return problems


def test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it() -> None:
    data = g.CHECKPOINT_PATH.read_bytes()
    assert b"\r" not in data
    text = data.decode("utf-8")
    assert _record_check_problems(text) == []
    assert g.checkpoint_state(text) in {"NOT_PERFORMED", "PERFORMED"}
    if g.checkpoint_state(text) == "NOT_PERFORMED":
        assert text == g.render_checkpoint_skeleton()


def test_the_committed_record_check_holds_over_a_rehearsed_form() -> None:
    for name in g.REHEARSAL_FORMS:
        form = g.rehearse(name)
        assert g.checkpoint_state(form) == "PERFORMED", name
        assert _committed_record_problems(form, rehearsal=True) == [], name
        assert _committed_record_problems(form) != [], name  # CR46-01 restored (R51-23)
    # Planted control: a rehearsed form with one asked question reworded is reported.
    form = g.rehearse("all-accept")
    question = g.QUESTIONS["CR49"].split("\n")[0]
    planted = _one_replaced(form, question, question.replace("Ids:", "Ids :"))
    assert _record_check_problems(planted) != []


# ---------------------------------------------------------------------------------------------
# 51-13 (CR51-C2, R51-23): the record read at HEAD carries no mark of a rehearsal, as Phase 46's
# CR46-01 required. Every planted text below is a synthetic test input held in memory.
# ---------------------------------------------------------------------------------------------


def _committed_record_problems(text: str, *, rehearsal: bool = False) -> list[str]:
    """`_record_check_problems`, then, unless `rehearsal`, every mark of a rehearsal."""
    problems = _record_check_problems(text)
    if not rehearsal:
        problems += g.rehearsal_problems(text)
    return problems


def _head_record_text() -> str | None:
    """The checkpoint record as committed at HEAD, decoded as UTF-8; None when absent."""
    data = g._committed_blob(packet.head_commit(g.REPO_ROOT), g.CHECKPOINT_RELATIVE_PATH)
    return None if data is None else data.decode("utf-8")


def _all_accept_at_today(name: str = "all-accept") -> str:
    return g.apply_answers(
        g.render_checkpoint_skeleton(), g.rehearsal_answers(name), asked_on=g._today()
    )


def test_the_record_at_head_carries_no_mark_of_a_rehearsal() -> None:
    head = _head_record_text()
    assert head is not None
    assert "\r" not in head
    assert _committed_record_problems(head) == []
    assert g.rehearsal_problems(g.CHECKPOINT_PATH.read_bytes().decode("utf-8")) == []
    # Plants: every rehearsed form, read as the record, names each answered item's date.
    for name in g.REHEARSAL_FORMS:
        form = g.rehearse(name)
        found = g.rehearsal_problems(form)
        assert found != [], name
        dated = [
            g.REHEARSAL_DATE_PROBLEM.format(item=item)
            for item in g.ITEM_IDS
            if g._answered(form, item)
        ]
        assert [line for line in found if line in dated] == dated, name
    today = g._today()
    accepted = _all_accept_at_today()
    assert g.rehearsal_problems(accepted) == []
    assert g.rehearsal_problems(_all_accept_at_today("other-free-text")) == [
        g.REHEARSAL_TEXT_PROBLEM
    ]
    assert accepted.count(f"session on {today};") == len(g.ITEM_IDS)
    early = accepted.replace(f"session on {today};", "session on 2026-11-06;")
    assert g.rehearsal_problems(early) == [
        g.DATE_WINDOW_PROBLEM.format(item=item) for item in g.ITEM_IDS
    ]


def test_the_rehearsal_marks_rule_is_load_bearing(monkeypatch) -> None:
    form = g.rehearse("all-accept")
    assert g.rehearsal_problems(form) != []
    monkeypatch.setattr(g, "REHEARSAL_MARKS_ARMED", False)
    assert g.rehearsal_problems(form) == []
    assert _committed_record_problems(form) == []
    monkeypatch.undo()
    assert g.rehearsal_problems(form) != []


# ---------------------------------------------------------------------------------------------
# 51-13 (CR51-C3, R51-23): every commit after R that changes the record is refused, and a ruled
# record reverted to the skeleton is refused. Every chain below is a synthetic test input.
# ---------------------------------------------------------------------------------------------

SIM_EXTRA_2: Final[str] = "e7" * 20
RECORD_COMMIT: Final[str] = "4863889d0dfc4c9c19c999c0960b2f3c09e4fc65"


def test_the_later_record_rule_is_load_bearing(monkeypatch) -> None:
    record = g.CHECKPOINT_RELATIVE_PATH
    refused = [f"{SIM_EXTRA[:10]}: changes the record after R"]

    def plant(*files: str) -> list:
        return [*_sim_chain(), (SIM_EXTRA, (SIM_TRACKING,), frozenset(files))]

    plants = {
        "record and STATE.md": plant(record, ".planning/STATE.md"),
        "record and CLAUDE.md": plant(record, "CLAUDE.md"),
        "record alone": plant(record),
    }
    for label, planted in plants.items():
        assert _sim_problems(planted) == refused, label
    twice = [*plant(record), (SIM_EXTRA_2, (SIM_EXTRA,), frozenset({record}))]
    assert _sim_problems(twice) == [*refused, f"{SIM_EXTRA_2[:10]}: changes the record after R"]
    assert _sim_problems(plant(".planning/STATE.md")) == []
    monkeypatch.setattr(g, "LATER_RECORD_RULE_ARMED", False)
    for label, planted in {**plants, "twice": twice}.items():
        assert _sim_problems(planted) == [], label
    monkeypatch.undo()
    for label, planted in plants.items():
        assert _sim_problems(planted) == refused, label


def test_a_ruled_record_reverted_to_the_skeleton_is_refused(monkeypatch) -> None:
    record = g.CHECKPOINT_RELATIVE_PATH
    assert g.reverted_record_problems(_sim_chain(), record) == [
        f"{SIM_R[:10]}: changed the record after F, and HEAD holds the skeleton again"
    ]
    assert g.reverted_record_problems(_sim_chain()[:3], record) == []
    past_r = [*_sim_chain(), (SIM_EXTRA, (SIM_TRACKING,), frozenset({"CLAUDE.md", record}))]
    assert g.reverted_record_problems(past_r, record) == [
        f"{SIM_R[:10]}: changed the record after F, and HEAD holds the skeleton again",
        f"{SIM_EXTRA[:10]}: changed the record after F, and HEAD holds the skeleton again",
    ]
    assert g.committed_ruling_problems() == []
    # Git leg, independent of the HEAD state: the HEAD-record read is rebound to the skeleton and
    # F to the parent of the commit that added the record, so that commit is a later touch.
    real = g._committed_blob
    skeleton = g.render_checkpoint_skeleton().encode("utf-8")

    def blob(commit: str, path: str) -> bytes | None:
        return skeleton if path == g.CHECKPOINT_RELATIVE_PATH else real(commit, path)

    parent = packet._git_out(g.REPO_ROOT, "rev-parse", f"{RECORD_COMMIT}^").decode().strip()
    monkeypatch.setattr(g, "_committed_blob", blob)
    monkeypatch.setattr(g, "freeze_commit", lambda: parent)
    found = g.committed_ruling_problems()
    assert any(line.startswith(RECORD_COMMIT[:10]) for line in found), found
    monkeypatch.setattr(g, "SKELETON_REVERT_RULE_ARMED", False)
    assert g.committed_ruling_problems() == []
    monkeypatch.undo()
    assert g.committed_ruling_problems() == []


# ---------------------------------------------------------------------------------------------
# 51-13 (CR51-I3, R51-25): the wider run-action words, over labels, descriptions and QUESTIONS.
# ---------------------------------------------------------------------------------------------

PLANTED_WIDER_DESCRIPTION: Final[str] = "Draft the request, then schedule it"


def test_the_wider_action_words_are_load_bearing(monkeypatch) -> None:
    labels = [label for item in g.ITEM_IDS for label in g.OFFERED_OPTIONS[item]]
    descriptions = [text for item in g.ITEM_IDS for text in g.OPTION_DESCRIPTIONS[item].values()]
    assert (len(labels), len(descriptions)) == (75, 75)
    assert [g.wider_action_hits(text) for text in labels if g.wider_action_hits(text)] == []
    assert [g.wider_action_hits(text) for text in descriptions if g.wider_action_hits(text)] == []
    assert g.question_action_hits() == g.QUESTION_ACTION_HITS
    caught = ["draft", "request", "schedule"]
    assert g.wider_action_hits(PLANTED_WIDER_DESCRIPTION) == caught
    monkeypatch.setitem(g.QUESTIONS, "CR49", g.QUESTIONS["CR49"] + "\nWhich one was launched?")
    assert g.question_action_hits() == {**g.QUESTION_ACTION_HITS, "CR49": ("launched",)}
    monkeypatch.setattr(g, "WIDER_ACTION_RULE_ARMED", False)
    assert g.wider_action_hits(PLANTED_WIDER_DESCRIPTION) == []
    assert g.question_action_hits() == {}
    monkeypatch.undo()
    assert g.wider_action_hits(PLANTED_WIDER_DESCRIPTION) == caught
    assert g.question_action_hits() == g.QUESTION_ACTION_HITS


# ---------------------------------------------------------------------------------------------
# 51-13 (CR51-I6, R51-25): Reopen and Fix-later ids stay open after a ruling; closed_ids is
# unchanged and its sizes are pinned per rehearsed form.
# ---------------------------------------------------------------------------------------------

CLOSED_ID_COUNTS: Final[dict[str, int]] = {
    "all-accept": 215,
    "all-decline": 215,
    "all-not-ruling": 0,
    "partial": 36,
    "other-free-text": 207,
}


def test_reopened_and_fix_later_ids_stay_open_after_ruling() -> None:
    skeleton = g.render_checkpoint_skeleton()
    assert g.open_after_ruling(skeleton) == frozenset()
    assert g.open_after_ruling(g.rehearse("all-accept")) == frozenset()
    declined = g.rehearse("all-decline")
    assert len(g.open_after_ruling(declined)) == 215
    assert g.open_after_ruling(declined) == g.closed_ids(declined)
    for name in g.REHEARSAL_FORMS:
        form = g.rehearse(name)
        assert g.open_after_ruling(form) <= g.closed_ids(form), name
        assert len(g.closed_ids(form)) == CLOSED_ID_COUNTS[name], name
    today = g._today()
    for item in g.ITEM_IDS:
        label = g.OFFERED_OPTIONS[item][1]
        assert g.LABEL_TO_VALUE[item][label] in {g.REOPENED, g.FIX_LATER}, item
        one = g.apply_answers(skeleton, {item: (label, None)}, asked_on=today)
        assert g.open_after_ruling(one) == frozenset(g.COVERS[item]), item


# ---------------------------------------------------------------------------------------------
# 51-17 (CR51R2-C2, R51-42, R51-46): a merge's files are listed against its first parent, and
# the record at HEAD is the blob R committed. Every chain and blob below is a synthetic test
# input or a real commit read only.
# ---------------------------------------------------------------------------------------------

MERGE_COMMIT: Final[str] = "25d92e47178167d5fa30cc3db12b1cc554c7f49e"
MERGE_FIRST_PARENT_FILES: Final[frozenset[str]] = frozenset(
    {
        ".planning/STATE.md",
        ".planning/lanes/LaneD.md",
        ".planning/lanes/README.md",
        ".planning/phases/06-d8-gate-closure/06-SECURITY.md",
        "tests/test_d8_closure_records.py",
    }
)


def test_a_merge_lists_its_files_against_its_first_parent(monkeypatch) -> None:
    record = g.CHECKPOINT_RELATIVE_PATH
    merge = g._commit_row(MERGE_COMMIT)
    assert len(merge[1]) == 2
    assert merge[2] == MERGE_FIRST_PARENT_FILES
    names = packet._git_out(
        g.REPO_ROOT, "diff-tree", "--no-commit-id", "--name-only", "-r", RECORD_COMMIT
    )
    single = frozenset(line for line in names.decode("utf-8").split("\n") if line)
    assert g._commit_row(RECORD_COMMIT)[2] == single
    # The simulated merge row is built through _commit_row with a rebound git reader (R51-45 W2),
    # which answers bytes, as the real reader does (R51-50 W1).
    real = g.packet46._git_out
    one_commit = ("diff-tree", "--no-commit-id", "--name-only", "-r", SIM_EXTRA)
    two_tree = ("diff-tree", "--no-commit-id", "--name-only", "-r", SIM_TRACKING, SIM_EXTRA)

    def fake(root, *args: str) -> bytes:
        if args == ("rev-list", "--parents", "-n", "1", SIM_EXTRA):
            return f"{SIM_EXTRA} {SIM_TRACKING} {SIM_EXTRA_2}\n".encode("ascii")
        if args == one_commit:
            return b""
        if args == two_tree:
            return (record + "\n").encode("utf-8")
        return real(root, *args)

    refused = [f"{SIM_EXTRA[:10]}: changes the record after R"]
    monkeypatch.setattr(g.packet46, "_git_out", fake)
    row = g._commit_row(SIM_EXTRA)
    assert row[1] == (SIM_TRACKING, SIM_EXTRA_2)
    assert row[2] == frozenset({record})
    assert _sim_problems([*_sim_chain(), row]) == refused
    monkeypatch.setattr(g, "FIRST_PARENT_FILES_ARMED", False)
    row = g._commit_row(SIM_EXTRA)
    assert row[2] == frozenset()
    assert _sim_problems([*_sim_chain(), row]) == []
    assert g._commit_row(MERGE_COMMIT)[2] == frozenset()
    assert g._commit_row(RECORD_COMMIT)[2] == single
    monkeypatch.undo()
    assert g._commit_row(MERGE_COMMIT)[2] == MERGE_FIRST_PARENT_FILES


def test_the_record_at_head_is_the_blob_r_committed(monkeypatch) -> None:
    assert g.record_blob_problems(SIM_R, b"a", b"a") == []
    assert g.record_blob_problems(SIM_R, b"a", b"b") == [
        g.RECORD_BLOB_PIN_PROBLEM.format(r_sha=SIM_R[:10])
    ]
    # Git leg, as 51-13's: two different ruled forms, B at the commit that added the record (R)
    # and A at every other commit (HEAD), F the parent of that commit. In memory only.
    real = g._committed_blob
    ruled_a = _all_accept_at_today().encode("utf-8")
    ruled_b = _all_accept_at_today("other-free-text").encode("utf-8")
    assert ruled_a != ruled_b

    def blob(commit: str, path: str) -> bytes | None:
        if path != g.CHECKPOINT_RELATIVE_PATH:
            return real(commit, path)
        return ruled_b if commit == RECORD_COMMIT else ruled_a

    parent = packet._git_out(g.REPO_ROOT, "rev-parse", f"{RECORD_COMMIT}^").decode().strip()
    pin = g.RECORD_BLOB_PIN_PROBLEM.format(r_sha=RECORD_COMMIT[:10])
    monkeypatch.setattr(g, "_committed_blob", blob)
    monkeypatch.setattr(g, "freeze_commit", lambda: parent)
    found = g.committed_ruling_problems()
    assert pin in found, found
    monkeypatch.setattr(g, "RECORD_BLOB_PIN_ARMED", False)
    assert g.record_blob_problems(SIM_R, b"a", b"b") == []
    assert pin not in g.committed_ruling_problems()
    monkeypatch.undo()
    assert g.committed_ruling_problems() == []


# ---------------------------------------------------------------------------------------------
# 51-17 (CR51R2-W2, R51-43, R51-47): a ruled record reverted to the skeleton is refused when F is
# unreadable, absent or past every touch. Every blob below is a synthetic test input.
# ---------------------------------------------------------------------------------------------


def test_a_reverted_record_with_an_unread_f_is_refused(monkeypatch) -> None:
    assert _record_ruled_over_a_skeleton_history() is False
    real = g._committed_blob
    ruled = _all_accept_at_today().encode("utf-8")
    skeleton = g.render_checkpoint_skeleton().encode("utf-8")

    def blob(commit: str, path: str) -> bytes | None:
        if path != g.CHECKPOINT_RELATIVE_PATH:
            return real(commit, path)
        return ruled if commit == RECORD_COMMIT else skeleton

    def unreadable() -> str | None:
        raise g.FreezeCommitError("planted")

    head = packet.head_commit(g.REPO_ROOT)
    parent = packet._git_out(g.REPO_ROOT, "rev-parse", f"{RECORD_COMMIT}^").decode().strip()
    control = [
        f"{RECORD_COMMIT[:10]}: changed the record after F, and HEAD holds the skeleton again"
    ]
    monkeypatch.setattr(g, "_committed_blob", blob)
    assert g.record_ruled_in_history() is True
    plants = {
        "unreadable": (unreadable, [g.RULED_ONCE_FREEZE_PROBLEM.format(error="planted")]),
        "absent": (lambda: None, [g.FREEZE_UNREAD_PROBLEM]),
        "past every touch": (lambda: head, [g.REVERT_PAST_F_PROBLEM]),
        "control": (lambda: parent, control),
    }
    for label, (freeze, expected) in plants.items():
        monkeypatch.setattr(g, "freeze_commit", freeze)
        assert _committed_over_a_simulated_chain() == expected, label
    monkeypatch.setattr(g, "FREEZE_ON_REVERT_ARMED", False)
    for label in ("unreadable", "absent"):
        monkeypatch.setattr(g, "freeze_commit", plants[label][0])
        assert g.committed_ruling_problems() == [], label
    monkeypatch.setattr(g, "freeze_commit", lambda: parent)
    assert _committed_over_a_simulated_chain() == control
    monkeypatch.setattr(g, "FREEZE_ON_REVERT_ARMED", True)
    monkeypatch.setattr(g, "REVERT_PAST_F_ARMED", False)
    monkeypatch.setattr(g, "freeze_commit", lambda: head)
    assert g.committed_ruling_problems() == []
    monkeypatch.setattr(g, "freeze_commit", lambda: parent)
    assert _committed_over_a_simulated_chain() == control
    monkeypatch.undo()
    assert g.committed_ruling_problems() == []


# ---------------------------------------------------------------------------------------------
# 51-19 (CR51R3-W5, CR51R3-W6, R51-59, R51-61): the revert test reads a simulated history and
# chain, not the real one, and a reverted record whose history holds any non-skeleton blob
# (MALFORMED included) is held as ruled. Every blob below is a synthetic test input.
# ---------------------------------------------------------------------------------------------


def _record_ruled_over_a_skeleton_history() -> bool:
    """CR51R3-W6: record_ruled_in_history with the record read as the skeleton at every commit
    (other paths through the real reader), so the answer does not depend on the real history."""
    real = g._committed_blob
    skeleton = g.render_checkpoint_skeleton().encode("utf-8")

    def blob(commit: str, path: str) -> bytes | None:
        return skeleton if path == g.CHECKPOINT_RELATIVE_PATH else real(commit, path)

    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(g, "_committed_blob", blob)
        return g.record_ruled_in_history()
    finally:
        patch.undo()


def _committed_over_a_simulated_chain() -> list[str]:
    """CR51R3-W6 / R51-61: committed_ruling_problems over a simulated history and chain. The
    record's `log --full-history` is RECORD_COMMIT alone, and `rev-list --reverse --topo-order
    <low>..<high>` is RECORD_COMMIT when <low> is its parent and empty otherwise; every other git
    read goes to the real reader. So the chain from the parent is (parent, RECORD_COMMIT),
    whatever later commits touch the record."""
    real = g.packet46._git_out
    parent = real(g.REPO_ROOT, "rev-parse", f"{RECORD_COMMIT}^").decode("ascii").strip()
    history = ("log", "--full-history", "--format=%H", "--", g.CHECKPOINT_RELATIVE_PATH)
    walk = ("rev-list", "--reverse", "--topo-order")

    def git_out(root: object, *args: str) -> bytes:
        if args == history:
            return f"{RECORD_COMMIT}\n".encode("ascii")
        if args[:3] == walk and len(args) == 4 and ".." in args[3]:
            low = args[3].split("..", 1)[0]
            return f"{RECORD_COMMIT}\n".encode("ascii") if low == parent else b""
        return real(root, *args)

    patch = pytest.MonkeyPatch()
    try:
        patch.setattr(g.packet46, "_git_out", git_out)
        return g.committed_ruling_problems()
    finally:
        patch.undo()


def test_a_reverted_malformed_record_is_held_as_ruled(monkeypatch) -> None:
    skeleton_text = g.render_checkpoint_skeleton()
    skeleton = skeleton_text.encode("utf-8")
    accepted = _all_accept_at_today()
    lines = accepted.split("\n")
    first = g._heading_starts(lines)[g.ITEM_IDS[0]][0]
    malformed = "\n".join([*lines[: first + 1], lines[first], *lines[first + 1 :]])
    extra = skeleton_text + "\n"
    assert g.checkpoint_state(malformed) == g.MALFORMED
    assert g.checkpoint_state(extra) == "NOT_PERFORMED"
    assert malformed.encode("utf-8") != skeleton
    assert extra.encode("utf-8") != skeleton
    real = g._committed_blob
    head = packet.head_commit(g.REPO_ROOT)
    parent = packet._git_out(g.REPO_ROOT, "rev-parse", f"{RECORD_COMMIT}^").decode().strip()
    control = [
        f"{RECORD_COMMIT[:10]}: changed the record after F, and HEAD holds the skeleton again"
    ]

    def unreadable() -> str | None:
        raise g.FreezeCommitError("planted")

    cases = {
        "unreadable": (unreadable, [g.RULED_ONCE_FREEZE_PROBLEM.format(error="planted")]),
        "absent": (lambda: None, [g.FREEZE_UNREAD_PROBLEM]),
        "past every touch": (lambda: head, [g.REVERT_PAST_F_PROBLEM]),
    }

    def planted(form: bytes):
        def blob(commit: str, path: str) -> bytes | None:
            if path != g.CHECKPOINT_RELATIVE_PATH:
                return real(commit, path)
            return form if commit == RECORD_COMMIT else skeleton

        return blob

    for label, form in (("malformed", malformed), ("extra blank line", extra)):
        monkeypatch.setattr(g, "_committed_blob", planted(form.encode("utf-8")))
        assert g.record_touched_in_history() is True, label
        assert g.record_ruled_in_history() is True, label
        for case, (freeze, expected) in cases.items():
            monkeypatch.setattr(g, "freeze_commit", freeze)
            assert _committed_over_a_simulated_chain() == expected, (label, case)
        monkeypatch.setattr(g, "freeze_commit", lambda: parent)
        assert _committed_over_a_simulated_chain() == control, label
        # Leg: disarmed, the P0 behaviour returns; the non-skeleton form is not ruled.
        monkeypatch.setattr(g, "TOUCHED_HISTORY_RULED_ARMED", False)
        assert g.record_ruled_in_history() is False, label
        for case, (freeze, _expected) in cases.items():
            monkeypatch.setattr(g, "freeze_commit", freeze)
            assert _committed_over_a_simulated_chain() == [], (label, case)
        monkeypatch.setattr(g, "freeze_commit", lambda: parent)
        assert _committed_over_a_simulated_chain() == control, label
        monkeypatch.undo()
    monkeypatch.setattr(g, "_committed_blob", planted(accepted.encode("utf-8")))
    monkeypatch.setattr(g, "TOUCHED_HISTORY_RULED_ARMED", False)
    assert g.record_ruled_in_history() is True
    monkeypatch.undo()
    assert _record_ruled_over_a_skeleton_history() is False
    assert g.TOUCHED_HISTORY_RULED_ARMED is True


# ---------------------------------------------------------------------------------------------
# 51-20 (CR51R4-W1, R51-67, HGATE-04): a blob of the record pinned in SKELETON_BLOB_IDS is an
# accepted skeleton form, not a ruled form; the pin is exact, and a pinned blob that holds a
# ruled selection, a pinned id that is no blob of the record, and an unpinned skeleton at HEAD
# are each refused. Every blob below is a synthetic test input.
# ---------------------------------------------------------------------------------------------

SKELETON_PIN_CHECK_ARMED: bool = True
PINNED_RULED_PROBLEM: Final[str] = "{commit}: a pinned skeleton blob holds a ruled selection"
PINNED_ABSENT_PROBLEM: Final[str] = "{blob}: pinned, but not a blob of the record's history"
HEAD_UNPINNED_PROBLEM: Final[str] = (
    "HEAD: the record is today's skeleton, but its blob is not pinned"
)


def skeleton_pin_problems() -> list[str]:
    """CR51R4-W1: every pinned id is a blob of the record's history that is neither PERFORMED
    nor holds a ruled selection, and today's skeleton at HEAD is pinned."""
    if not SKELETON_PIN_CHECK_ARMED:
        return []
    problems: list[str] = []
    seen: set[str] = set()
    listed = packet._git_out(
        g.REPO_ROOT, "log", "--full-history", "--format=%H", "--", g.CHECKPOINT_RELATIVE_PATH
    )
    for commit in listed.decode("ascii").split():
        data = g._committed_blob(commit, g.CHECKPOINT_RELATIVE_PATH)
        if data is None:
            continue
        blob = g.skeleton_blob_id(data)
        seen.add(blob)
        if blob in g.SKELETON_BLOB_IDS:
            text = data.decode("utf-8")
            selected = any(value is not None for value in g.ruled_selection(text).values())
            if g.checkpoint_state(text) == "PERFORMED" or selected:
                problems.append(PINNED_RULED_PROBLEM.format(commit=commit[:10]))
            # CR51R5-C1 (R51-72): armed, a pinned blob holding any ruling line is refused whatever
            # its headings, so a MALFORMED ruled form is seen.
            elif PIN_RULING_LINE_ARMED and ruling_line_count(text) > 0:
                problems.extend([PINNED_RULED_PROBLEM.format(commit=commit[:10])])
    head = g._committed_blob(packet.head_commit(g.REPO_ROOT), g.CHECKPOINT_RELATIVE_PATH)
    if head is not None:
        seen.add(g.skeleton_blob_id(head))
    for blob in sorted(g.SKELETON_BLOB_IDS - seen):
        problems.append(PINNED_ABSENT_PROBLEM.format(blob=blob[:10]))
    if (
        head is not None
        and head == g.render_checkpoint_skeleton().encode("utf-8")
        and g.skeleton_blob_id(head) not in g.SKELETON_BLOB_IDS
    ):
        problems.append(HEAD_UNPINNED_PROBLEM)
    return problems


def _skeleton_pin_plants() -> dict[str, bytes]:
    """The W1 plants, each built from today's skeleton before any rebinding."""
    skeleton_text = g.render_checkpoint_skeleton()
    title = g.ITEM_TITLES[g.ITEM_IDS[0]]
    older = skeleton_text.replace(title, title + " (older)", 1)
    accepted = _all_accept_at_today()
    lines = accepted.split("\n")
    first = g._heading_starts(lines)[g.ITEM_IDS[0]][0]
    malformed = "\n".join([*lines[: first + 1], lines[first], *lines[first + 1 :]])
    texts = {
        "skeleton": skeleton_text,
        "older": older,
        "crlf": skeleton_text.replace("\n", "\r\n"),
        "older_crlf": older.replace("\n", "\r\n"),
        "accepted": accepted,
        "malformed": malformed,
        "extra": skeleton_text + "\n",
    }
    return {label: text.encode("utf-8") for label, text in texts.items()}


def _record_reader(at_record: bytes | None, elsewhere: bytes):
    """51-19's `planted` pattern: the record path gives `at_record` at RECORD_COMMIT (the real
    blob when None) and `elsewhere` at every other commit; other paths go to the real reader."""
    real = g._committed_blob

    def blob(commit: str, path: str) -> bytes | None:
        if path != g.CHECKPOINT_RELATIVE_PATH:
            return real(commit, path)
        if commit == RECORD_COMMIT:
            return real(commit, path) if at_record is None else at_record
        return elsewhere

    return blob


def test_a_pinned_skeleton_form_is_not_held_as_ruled(monkeypatch) -> None:
    plants = _skeleton_pin_plants()
    skeleton = plants["skeleton"]
    unread = [g.FREEZE_UNREAD_PROBLEM]

    def reading() -> list:
        monkeypatch.setattr(g, "freeze_commit", lambda: None)
        return [
            g.record_touched_in_history(),
            g.record_ruled_in_history(),
            _committed_over_a_simulated_chain(),
        ]

    def pin(*labels: str) -> None:
        ids = {g.skeleton_blob_id(plants[label]) for label in labels}
        monkeypatch.setattr(g, "SKELETON_BLOB_IDS", g.SKELETON_BLOB_IDS | ids)

    # A1: the real blob at RECORD_COMMIT is pinned by its git blob id.
    real_record = g._committed_blob(RECORD_COMMIT, g.CHECKPOINT_RELATIVE_PATH)
    assert real_record is not None
    revparse = packet._git_out(
        g.REPO_ROOT, "rev-parse", f"{RECORD_COMMIT}:{g.CHECKPOINT_RELATIVE_PATH}"
    )
    assert g.skeleton_blob_id(real_record) == revparse.decode("ascii").strip()
    assert g.skeleton_blob_id(real_record) in g.SKELETON_BLOB_IDS
    # A2: a legitimate re-render; the real blob at RECORD_COMMIT, `older` everywhere else.
    monkeypatch.setattr(g, "render_checkpoint_skeleton", lambda: plants["older"].decode("utf-8"))
    monkeypatch.setattr(g, "_committed_blob", _record_reader(None, plants["older"]))
    assert reading() == [False, False, []]
    # Leg: the pin disarmed in memory.
    monkeypatch.setattr(g, "SKELETON_PIN_ARMED", False)
    assert reading() == [True, True, unread]
    monkeypatch.undo()
    # A3: the pin is exact.
    monkeypatch.setattr(g, "_committed_blob", _record_reader(plants["crlf"], skeleton))
    assert reading() == [True, True, unread]
    pin("crlf")
    assert reading() == [False, False, []]
    monkeypatch.setattr(g, "SKELETON_PIN_ARMED", False)
    assert reading() == [True, True, unread]
    monkeypatch.undo()
    monkeypatch.setattr(g, "_committed_blob", _record_reader(plants["older_crlf"], skeleton))
    pin("older")
    assert reading() == [True, True, unread]
    monkeypatch.undo()
    # A4: a ruled form is never unruled by the pin.
    monkeypatch.setattr(g, "_committed_blob", _record_reader(plants["accepted"], skeleton))
    pin("accepted")
    assert g.record_touched_in_history() is False
    assert g.record_ruled_in_history() is True
    monkeypatch.undo()
    for label in ("malformed", "extra"):
        assert g.skeleton_blob_id(plants[label]) not in g.SKELETON_BLOB_IDS, label
        monkeypatch.setattr(g, "_committed_blob", _record_reader(plants[label], skeleton))
        assert g.record_touched_in_history() is True, label
        assert g.record_ruled_in_history() is True, label
        monkeypatch.undo()
    assert g.SKELETON_PIN_ARMED is True
    assert g.render_checkpoint_skeleton().encode("utf-8") == skeleton
    assert _record_ruled_over_a_skeleton_history() is False


def test_every_pinned_skeleton_blob_is_an_unruled_form_of_the_record(monkeypatch) -> None:
    module = sys.modules[__name__]
    plants = _skeleton_pin_plants()
    skeleton = plants["skeleton"]
    # B0: the real tree.
    assert skeleton_pin_problems() == []
    assert g.SKELETON_BLOB_IDS
    assert all(re.fullmatch(r"[0-9a-f]{40}", blob) for blob in g.SKELETON_BLOB_IDS)
    # B1: a pinned blob holding a ruled selection.
    ruled = [PINNED_RULED_PROBLEM.format(commit=RECORD_COMMIT[:10])]
    for label in ("malformed", "accepted"):
        monkeypatch.setattr(g, "_committed_blob", _record_reader(plants[label], skeleton))
        monkeypatch.setattr(
            g, "SKELETON_BLOB_IDS", g.SKELETON_BLOB_IDS | {g.skeleton_blob_id(plants[label])}
        )
        assert skeleton_pin_problems() == ruled, label
        if label == "malformed":
            # Leg: the pin check disarmed in memory.
            monkeypatch.setattr(module, "SKELETON_PIN_CHECK_ARMED", False)
            assert skeleton_pin_problems() == []
        monkeypatch.undo()
    # B2: a pinned id that is no blob of the record.
    monkeypatch.setattr(g, "SKELETON_BLOB_IDS", g.SKELETON_BLOB_IDS | {"0" * 40})
    assert skeleton_pin_problems() == [PINNED_ABSENT_PROBLEM.format(blob="0" * 10)]
    monkeypatch.undo()
    # B3: a re-render committed without extending the pin.
    monkeypatch.setattr(g, "render_checkpoint_skeleton", lambda: plants["older"].decode("utf-8"))
    monkeypatch.setattr(g, "_committed_blob", _record_reader(None, plants["older"]))
    assert skeleton_pin_problems() == [HEAD_UNPINNED_PROBLEM]
    monkeypatch.setattr(
        g, "SKELETON_BLOB_IDS", g.SKELETON_BLOB_IDS | {g.skeleton_blob_id(plants["older"])}
    )
    assert skeleton_pin_problems() == []
    monkeypatch.undo()
    assert skeleton_pin_problems() == []


# ---------------------------------------------------------------------------------------------
# 51-21 Task 2 (CR51R5-C1, R51-72, HGATE-04): a pinned blob of the record's history that holds
# any ruling line (_is_ruling_line) is refused whatever its headings, so a ruled form with
# duplicated or renamed item headings (MALFORMED, no parsed selection) cannot be pinned and
# unruled. Every blob below is a synthetic test input. Nothing above is edited except the one
# inserted elif in skeleton_pin_problems.
# ---------------------------------------------------------------------------------------------

PIN_RULING_LINE_ARMED: bool = True


def ruling_line_count(text: str) -> int:
    """CR51R5-C1: the number of lines of `text`, normalised, that _is_ruling_line holds. It does
    not read headings, so a MALFORMED form's rulings are counted."""
    return sum(1 for line in g._normalise(text).split("\n") if g._is_ruling_line(line))


def _ruling_line_plants() -> dict[str, str]:
    """The C1 plants, each built as text before any rebinding: F1, every item heading of the
    all-accept form written twice; F2, every item heading suffixed " (older)"; F3, the skeleton
    with item 1's block taken from the all-accept form and its heading written twice."""
    lines = _all_accept_at_today().split("\n")
    starts = g._heading_starts(lines)
    heads = sorted(index for indexes in starts.values() for index in indexes)
    f1: list[str] = []
    for index, line in enumerate(lines):
        f1.append(line)
        if index in heads:
            f1.append(line)
    f2 = [line + " (older)" if index in heads else line for index, line in enumerate(lines)]
    skeleton_lines = g.render_checkpoint_skeleton().split("\n")
    skeleton_starts = g._heading_starts(skeleton_lines)
    skeleton_heads = sorted(index for indexes in skeleton_starts.values() for index in indexes)
    item = g.ITEM_IDS[0]
    start = starts[item][0]
    end = min((index for index in heads if index > start), default=len(lines))
    own = skeleton_starts[item][0]
    following = min(
        (index for index in skeleton_heads if index > own), default=len(skeleton_lines)
    )
    f3 = [*skeleton_lines[:own], lines[start], *lines[start:end], *skeleton_lines[following:]]
    return {"F1": "\n".join(f1), "F2": "\n".join(f2), "F3": "\n".join(f3)}


def test_a_pinned_blob_holding_a_ruling_line_is_refused(monkeypatch) -> None:
    module = sys.modules[__name__]
    plants = _skeleton_pin_plants()
    skeleton = plants["skeleton"]
    forms = _ruling_line_plants()

    def pin(data: bytes) -> None:
        monkeypatch.setattr(g, "_committed_blob", _record_reader(data, skeleton))
        monkeypatch.setattr(
            g, "SKELETON_BLOB_IDS", g.SKELETON_BLOB_IDS | {g.skeleton_blob_id(data)}
        )

    # C0: the real tree, and the unruled forms hold no ruling line.
    assert skeleton_pin_problems() == []
    for label in ("skeleton", "older", "crlf", "extra"):
        assert ruling_line_count(plants[label].decode("utf-8")) == 0, label
    # C1: a pinned MALFORMED form holding ruling lines.
    ruled = [PINNED_RULED_PROBLEM.format(commit=RECORD_COMMIT[:10])]
    for label, count in (("F1", 75), ("F2", 75), ("F3", 3)):
        text = forms[label]
        assert g.checkpoint_state(text) == g.MALFORMED, label
        assert not any(value is not None for value in g.ruled_selection(text).values()), label
        assert ruling_line_count(text) == count, label
        pin(text.encode("utf-8"))
        assert skeleton_pin_problems() == ruled, label
        # Leg: the ruling-line clause disarmed in memory.
        monkeypatch.setattr(module, "PIN_RULING_LINE_ARMED", False)
        assert skeleton_pin_problems() == [], label
        monkeypatch.undo()
    # C2: a pinned unruled form is not refused.
    for label in ("older", "crlf", "extra"):
        pin(plants[label])
        assert skeleton_pin_problems() == [], label
        monkeypatch.undo()
    assert skeleton_pin_problems() == []
    assert PIN_RULING_LINE_ARMED is True
