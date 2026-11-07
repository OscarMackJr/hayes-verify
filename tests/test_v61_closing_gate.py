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
