"""Phase 46 gate tests (46-01): the fourteen items, their questions, labels and descriptions are
pinned character for character, neutral and within the tool's limits (SGATE-02). 46-02 adds the
single-select record grammar tests.

No test writes the checkpoint record (the skeleton writer is exercised under `tmp_path` only) and
none states a developer ruling. Every planted text and every answered form below is a synthetic
test input held in memory, dated 2026-01-01.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v6_closing_gate.py
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Final

import demo3_run_request_builder as builder
import demo3_run_request_imports as imports
import pytest
import test_demo2_layer_confinement as confinement
import v6_closing_gate as g

NOT_RULING_NOW: Final[str] = "Not ruling now"
QUESTIONS_DIGEST: Final[str] = (
    "df1f70d67d8d9b74561d2b930837ca77"
    "69959ad8826e21d89494c0cba8aeb68b"
)
OLD_OWNER_SENTENCE: Final[str] = "no owner approval is given"

EXPECTED_ITEM_IDS: Final[tuple[str, ...]] = (
    "NEXT",
    "NEXT_NONE",
    "ACCEPT",
    "ACCEPT_WHY",
    "DEBT_CR45_W2",
    "DEBT_T45_62",
    "DEBT_T43_63",
    "DEBT_T43_64",
    "DEBT_CR43_07",
    "DEBT_T44_119",
    "DEBT_T44_120",
    "DEBT_T44_118",
    "DEBT_T44_136",
    "DEBT_ALL",
)
EXPECTED_ASK_CALLS: Final[tuple[tuple[str, ...], ...]] = (
    ("NEXT", "NEXT_NONE", "ACCEPT"),
    ("DEBT_CR45_W2", "DEBT_T45_62", "DEBT_T43_63", "DEBT_T43_64"),
    ("DEBT_CR43_07", "DEBT_T44_119", "DEBT_T44_120", "DEBT_T44_118"),
    ("DEBT_T44_136", "DEBT_ALL"),
)
# R46-01: the four locked next-step labels, word for word.
EXPECTED_NEXT_LABELS: Final[tuple[str, ...]] = (
    "request a new run authorization in a later milestone",
    "take up the Scope amendment in a later milestone",
    "open DEMO-5 next",
    "fix carried debt first",
)
EXPECTED_NEXT_NONE_LABELS: Final[tuple[str, ...]] = ("None now -- close v6.0 only", NOT_RULING_NOW)

# The pinned exception to "the last label is Not ruling now" (R46-01): NEXT holds four steps.
NEXT_EXCEPTION: Final[tuple[str, ...]] = ("NEXT",)

LABEL_PROMISE_WORDS: Final[tuple[str, ...]] = (
    "other",
    "type",
    "edit",
    "specify",
    "enter",
    "write",
    "adopt with edits",
)

# D46-03: no item collects a target, a SHA, an owner approval or a scope.
PARTICULAR_WORDS: Final[tuple[str, ...]] = ("target", "sha", "owner", "approval", "scope:")

SWEEPS: Final[tuple[str, ...]] = (
    "PREFERENCE_RE",
    "AGENT_CONCLUSION_PATTERN",
    "authorizing_text_problems",
    "BARE_WORD",
    "DISCOVERY_TOKENS",
)


def _text_problems(texts: list[str]) -> list[str]:
    """One entry per sweep in SWEEPS that fires on a text, as `<sweep>: <text>`."""
    problems: list[str] = []
    for text in texts:
        hits = {
            "PREFERENCE_RE": g.PREFERENCE_RE.search(text) is not None,
            "AGENT_CONCLUSION_PATTERN": g.AGENT_CONCLUSION_PATTERN.search(text) is not None,
            "authorizing_text_problems": builder.authorizing_text_problems(text) != [],
            "BARE_WORD": confinement.BARE_WORD.search(text) is not None,
            "DISCOVERY_TOKENS": any(token in text for token in confinement.DISCOVERY_TOKENS),
        }
        problems += [f"{sweep}: {text}" for sweep in SWEEPS if hits[sweep]]
    return problems


def _all_texts(descriptions: dict[str, dict[str, str]] | None = None) -> list[str]:
    descriptions = g.OPTION_DESCRIPTIONS if descriptions is None else descriptions
    texts: list[str] = []
    for item in g.ITEM_IDS:
        texts += [g.ITEM_HEADERS[item], g.ITEM_TITLES[item], g.QUESTIONS[item]]
        texts += list(g.OFFERED_OPTIONS[item])
        texts += list(descriptions[item].values())
    return texts


def _last_label_problems(options: dict[str, tuple[str, ...]]) -> list[str]:
    return [
        item
        for item, labels in options.items()
        if item not in NEXT_EXCEPTION and labels[-1] != NOT_RULING_NOW
    ]


def _promise_problems(options: dict[str, tuple[str, ...]]) -> list[str]:
    return [
        f"{item}: {label}"
        for item, labels in options.items()
        for label in labels
        if any(word in label.lower() for word in LABEL_PROMISE_WORDS)
    ]


def _particular_problems(options: dict[str, tuple[str, ...]]) -> list[str]:
    problems: list[str] = []
    for item in g.ITEM_IDS:
        texts = [g.ITEM_TITLES[item], g.QUESTIONS[item], *options[item]]
        problems += [
            f"{item}: {word}: {text}"
            for text in texts
            for word in PARTICULAR_WORDS
            if word in text.lower()
        ]
    return problems


def _digest_rows() -> list[list[object]]:
    return [
        [
            item,
            g.ITEM_HEADERS[item],
            g.ITEM_TITLES[item],
            g.QUESTIONS[item],
            list(g.OFFERED_OPTIONS[item]),
            g.OPTION_DESCRIPTIONS[item],
            g.MULTI_SELECT[item],
        ]
        for item in g.ITEM_IDS
    ]


def questions_digest() -> str:
    blob = json.dumps(_digest_rows(), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def test_questions_are_pinned_neutral_and_within_tool_limits() -> None:
    assert g.ITEM_IDS == EXPECTED_ITEM_IDS and len(g.ITEM_IDS) == 14
    assert g.ASK_CALLS == EXPECTED_ASK_CALLS
    assert [len(call) for call in g.ASK_CALLS] == [3, 4, 4, 2]
    assert all(1 <= len(call) <= 4 for call in g.ASK_CALLS)
    asked = [item for call in g.ASK_CALLS for item in call] + list(g.CONDITIONAL_ITEMS)
    assert len(asked) == len(set(asked)) and set(asked) == set(g.ITEM_IDS)
    assert g.CONDITIONAL_ITEMS == {"ACCEPT_WHY": ("ACCEPT", "Do not accept")}
    assert "Do not accept" in g.OFFERED_OPTIONS["ACCEPT"]
    assert g.MULTI_SELECT_ITEMS == ("NEXT",)
    assert g.MULTI_SELECT == {item: item == "NEXT" for item in g.ITEM_IDS}
    assert set(g.ITEM_HEADERS) == set(g.ITEM_TITLES) == set(g.QUESTIONS) == set(g.ITEM_IDS)
    assert set(g.OFFERED_OPTIONS) == set(g.OPTION_DESCRIPTIONS) == set(g.ITEM_IDS)
    for item in g.ITEM_IDS:
        assert len(g.ITEM_HEADERS[item]) <= 12, item
        labels = g.OFFERED_OPTIONS[item]
        assert 2 <= len(labels) <= 4, item
        assert len(set(labels)) == len(labels), item
        assert set(g.OPTION_DESCRIPTIONS[item]) == set(labels), item
        assert set(g.LABEL_TO_VALUE[item]) == set(labels), item
        assert set(g.LABEL_TO_VALUE[item].values()) <= g.INTENT_VALUES, item
    assert _last_label_problems(g.OFFERED_OPTIONS) == []
    assert g.OFFERED_OPTIONS["NEXT"] == EXPECTED_NEXT_LABELS
    assert NOT_RULING_NOW not in g.OFFERED_OPTIONS["NEXT"]
    assert g.OFFERED_OPTIONS["NEXT_NONE"] == EXPECTED_NEXT_NONE_LABELS
    for text in _all_texts():
        assert "(Recommended)" not in text, text
    assert _text_problems(_all_texts()) == []
    # Planted control: the authorizing-term scan fires on a sentence carrying a term.
    assert builder.authorizing_text_problems(OLD_OWNER_SENTENCE) == [
        "term present: approval is given"
    ]
    assert questions_digest() == QUESTIONS_DIGEST


def test_the_next_exception_is_pinned_not_a_weakened_loop(monkeypatch) -> None:
    assert _last_label_problems(g.OFFERED_OPTIONS) == []
    monkeypatch.setattr(sys.modules[__name__], "NEXT_EXCEPTION", ())
    assert _last_label_problems(g.OFFERED_OPTIONS) == ["NEXT"]
    monkeypatch.undo()
    assert _last_label_problems(g.OFFERED_OPTIONS) == []


def test_label_promise_rule_is_load_bearing(monkeypatch) -> None:
    assert _promise_problems(g.OFFERED_OPTIONS) == []
    planted = {**g.OFFERED_OPTIONS, "ACCEPT_WHY": ("Type a reason", NOT_RULING_NOW)}
    assert _promise_problems(planted) == ["ACCEPT_WHY: Type a reason"]
    monkeypatch.setattr(sys.modules[__name__], "LABEL_PROMISE_WORDS", ())
    assert _promise_problems(planted) == []
    monkeypatch.undo()
    assert _promise_problems(planted) == ["ACCEPT_WHY: Type a reason"]


def test_each_sweep_is_load_bearing_over_pinned_text(monkeypatch) -> None:
    planted_texts = {
        "PREFERENCE_RE": "We recommend this",
        "AGENT_CONCLUSION_PATTERN": "The debt is accepted",
        "authorizing_text_problems": "it is authorized",
        "BARE_WORD": "sup" + "ported",
        "DISCOVERY_TOKENS": "run_" + "evaluation",
    }
    assert _text_problems(_all_texts()) == []
    for sweep, plant in planted_texts.items():
        descriptions = {item: dict(labels) for item, labels in g.OPTION_DESCRIPTIONS.items()}
        descriptions["DEBT_ALL"]["Let stand as listed"] += " " + plant
        planted = descriptions["DEBT_ALL"]["Let stand as listed"]
        assert f"{sweep}: {planted}" in _text_problems(_all_texts(descriptions)), sweep
        others = tuple(name for name in SWEEPS if name != sweep)
        monkeypatch.setattr(sys.modules[__name__], "SWEEPS", others)
        assert f"{sweep}: {planted}" not in _text_problems(_all_texts(descriptions)), sweep
        monkeypatch.undo()
        assert f"{sweep}: {planted}" in _text_problems(_all_texts(descriptions)), sweep


def test_no_item_collects_run_particulars() -> None:
    assert _particular_problems(g.OFFERED_OPTIONS) == []
    planted = {**g.OFFERED_OPTIONS, "ACCEPT_WHY": ("Owner approval", NOT_RULING_NOW)}
    assert _particular_problems(planted) == [
        "ACCEPT_WHY: owner: Owner approval",
        "ACCEPT_WHY: approval: Owner approval",
    ]


# ---------------------------------------------------------------------------------------------
# 46-02: the single-select record grammar. Every form below is a synthetic test input built in
# memory from render_checkpoint_skeleton(); none is read from disk and none is a ruling.
# ---------------------------------------------------------------------------------------------

TEST_INPUT: Final[str] = "TEST INPUT -- not a developer statement"
ASKED_ON: Final[str] = "2026-01-01"
OPTION_LABEL: Final[str] = "**Option selected (verbatim):** "
NOTES_LABEL: Final[str] = "**Free-text notes (verbatim):** "
PROVENANCE_LINE: Final[str] = (
    "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on "
    f"{ASKED_ON}; not relayed through any subagent."
)

# The sentences the header must carry (SGATE-02, D46-03, D46-04, and the kept Phase 38 ones).
REQUIRED_HEADER_SENTENCES: Final[tuple[str, ...]] = (
    "Only the orchestrator writes a ruling field",
    "Committed alone",
    "Never auto-approvable.",
    "`workflow.auto_advance`",
    "An executor that reaches the checkpoint task halts and returns",
    "BACKSLASH_ESCAPED_V1",
    "No answer starts or prepares a run, edits CLAUDE.md or changes the transport allowlist.",
    "The gate collects intent only: no target, commit, owner approval or scope is asked.",
    "An item answered Not ruling now stays NOT YET RULED and carries forward.",
)


def _skeleton() -> str:
    return g.render_checkpoint_skeleton()


def _hand_ruled(text: str, item: str, body: list[str]) -> str:
    """`text` with `item`'s sentinel line replaced by `body`, built by hand in memory."""
    lines = text.split("\n")
    start = lines.index(g._heading_line(item))
    sentinel = next(i for i in range(start, len(lines)) if lines[i] == g.NOT_YET_RULED)
    return "\n".join(lines[:sentinel] + body + lines[sentinel + 1 :])


def _ruling_body(label: str) -> list[str]:
    return [OPTION_LABEL + f'"{label}"', NOTES_LABEL + "none", PROVENANCE_LINE]


def _insert_in_header(text: str, extra: list[str]) -> str:
    lines = text.split("\n")
    return "\n".join(lines[:1] + extra + lines[1:])


def _insert_before_ruling_heading(text: str, item: str, extra: list[str]) -> str:
    lines = text.split("\n")
    start = lines.index(g._heading_line(item))
    ruling = next(i for i in range(start, len(lines)) if lines[i] == "### Developer Ruling")
    return "\n".join(lines[:ruling] + extra + lines[ruling:])


def test_the_skeleton_header_carries_every_pinned_statement() -> None:
    skeleton = _skeleton()
    header = g.checkpoint_header(skeleton)
    assert header and not header.startswith("## ")
    assert len(g.HEADER_STATEMENTS) == len(set(g.HEADER_STATEMENTS)) == 17
    for statement in g.HEADER_STATEMENTS:
        assert header.count(statement) == 1, statement
        assert skeleton.count(statement) == 1, statement
    for sentence in REQUIRED_HEADER_SENTENCES:
        assert any(sentence in statement for statement in g.HEADER_STATEMENTS), sentence
    authored = g.agent_authored_checkpoint_text(skeleton)
    assert header in authored
    assert g.NOT_YET_RULED not in authored.split("\n")
    assert "### Developer Ruling" not in authored.split("\n")
    assert _text_problems(authored.split("\n")) == []
    assert "(Recommended)" not in skeleton
    marker = "Never auto-approvable."
    planted = skeleton.replace(marker, "This should be read. " + marker)
    assert planted != skeleton
    found = _text_problems(g.agent_authored_checkpoint_text(planted).split("\n"))
    assert [problem.split(":")[0] for problem in found] == ["AGENT_CONCLUSION_PATTERN"]


def test_checkpoint_state_is_not_performed_until_a_ruling_exists() -> None:
    skeleton = _skeleton()
    assert g.checkpoint_state(skeleton) == "NOT_PERFORMED"
    assert g.record_problems(skeleton) == []
    assert g.asked_item_problems(skeleton) == []
    assert skeleton.count("### Developer Ruling") == len(g.ITEM_IDS) == 14
    assert "\r" not in skeleton
    assert all(value is None for value in g.ruled_selection(skeleton).values())
    assert all(g.asked_question(skeleton, item) is None for item in g.ITEM_IDS)
    ruled = _hand_ruled(skeleton, "ACCEPT", _ruling_body(NOT_RULING_NOW))
    assert g.checkpoint_state(ruled) == "PERFORMED"
    assert g.ruled_selection(ruled)["ACCEPT"] == NOT_RULING_NOW
    in_header = _insert_in_header(skeleton, [OPTION_LABEL + '"Let stand"'])
    assert g.checkpoint_state(in_header) == "PERFORMED"
    mention = _insert_in_header(skeleton, ["See " + OPTION_LABEL + "for the grammar."])
    assert g.checkpoint_state(mention) == "NOT_PERFORMED"


def _damaged_forms() -> dict[str, str]:
    skeleton = _skeleton()
    lines = skeleton.split("\n")
    headings = [g._heading_line(item) for item in g.ITEM_IDS]
    cut = lines.index(headings[3])
    twice = lines.index(headings[2])
    duplicated = lines[: twice + 1] + [headings[2]] + lines[twice + 1 :]
    missing = [line for line in lines if line != headings[5]]
    ruled = _hand_ruled(skeleton, "ACCEPT", _ruling_body(NOT_RULING_NOW)).split("\n")
    ruled_cut = ruled[: ruled.index(headings[3]) + 4]
    return {
        "empty text": "",
        "cut after the third item": "\n".join(lines[:cut]),
        "duplicated item heading": "\n".join(duplicated),
        "missing item heading": "\n".join(missing),
        "ruled record cut mid-item": "\n".join(ruled_cut),
    }


def _named_damage() -> dict[str, tuple[str, str]]:
    skeleton = _skeleton()
    header = g.checkpoint_header(skeleton)
    option = OPTION_LABEL + '"Let stand"'
    return {
        "a carriage return": (skeleton.replace("\n", "\r\n"), "record: carriage return present"),
        "an altered header": (
            skeleton.replace(header, header + " extra"),
            "record: header differs from the skeleton's header",
        ),
        "a ruling line in the header": (
            _insert_in_header(skeleton, [option]),
            "record: ruling line outside every item's ruling body",
        ),
        "a ruling line before its ruling heading": (
            _insert_before_ruling_heading(skeleton, "DEBT_T45_62", [option]),
            "DEBT_T45_62: ruling line outside its ruling body",
        ),
        "a single-select body on the multi-select item": (
            _hand_ruled(skeleton, "NEXT", _ruling_body(g.OFFERED_OPTIONS["NEXT"][0])),
            g.MULTI_SELECT_BODY_PROBLEM.format(item="NEXT"),
        ),
        "a ruled body outside the three-line grammar": (
            _hand_ruled(skeleton, "DEBT_ALL", _ruling_body("Let stand as listed")[:2]),
            "DEBT_ALL: ruling body carries a line outside its three-line grammar",
        ),
    }


def test_a_damaged_record_reads_malformed() -> None:
    for label, form in _damaged_forms().items():
        assert g.checkpoint_state(form) == "MALFORMED", label
        assert g.MALFORMED_PROBLEM in g.record_problems(form), label
    skeleton = _skeleton()
    assert g.MALFORMED_PROBLEM not in g.record_problems(skeleton)
    for label, (form, problem) in _named_damage().items():
        assert form != skeleton, label
        assert problem in g.record_problems(form), label
        assert g.checkpoint_state(form) != "MALFORMED", label


def test_the_skeleton_writer_refuses_to_overwrite_a_ruling(tmp_path: Path) -> None:
    target = tmp_path / "record.md"
    expected = g.render_checkpoint_skeleton().encode("utf-8")
    g.write_skeleton(path=target)
    assert target.read_bytes() == expected and b"\r" not in expected
    g.write_skeleton(path=target)
    assert target.read_bytes() == expected
    ruled = _hand_ruled(_skeleton(), "ACCEPT", _ruling_body(NOT_RULING_NOW)).encode("utf-8")
    target.write_bytes(ruled)
    with pytest.raises(g.RulingPresentError):
        g.write_skeleton(path=target)
    assert target.read_bytes() == ruled
    target.write_bytes(b"not a record at all\n")
    with pytest.raises(g.RulingPresentError):
        g.write_skeleton(path=target)
    assert target.read_bytes() == b"not a record at all\n"


def test_the_gate_module_imports_nothing_network_capable(tmp_path: Path) -> None:
    module = Path(g.__file__).resolve()
    assert imports.import_problems(module, repository_root=g.REPO_ROOT, strict=False) == []
    planted = tmp_path / "tests" / "v6_closing_gate.py"
    planted.parent.mkdir()
    planted.write_bytes(module.read_bytes() + b"import urllib.request\n")
    reached = imports.import_problems(planted, repository_root=tmp_path, strict=False)
    assert "v6_closing_gate.py: network-capable import urllib" in reached
