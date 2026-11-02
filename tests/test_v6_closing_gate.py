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
import inspect
import json
import re
import sys
from pathlib import Path
from typing import Final

import demo3_run_request_builder as builder
import demo3_run_request_imports as imports
import pytest
import test_demo2_layer_confinement as confinement
import test_demo3_run_request_endpoints as endpoint_pins
import v6_closing_gate as g
import v6_closing_packet as packet

from hayes_verify import demo1a_git_reader as reader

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


# WR46-03: the packet's assessment and ruling sweeps, run over every pinned text, because the
# packet shows these texts as `gate` derived blocks and so never sweeps them itself.
ASSESSING_SWEEPS: Final[tuple[str, ...]] = ("assessment_problems", "ruling_text_problems")


def _assessing_problems(texts: list[str]) -> list[str]:
    """One entry per sweep in ASSESSING_SWEEPS that fires on a text, as `<sweep>: <text>`."""
    claude = packet.opening_claude_text(g.REPO_ROOT)
    problems: list[str] = []
    for text in texts:
        hits = {
            "assessment_problems": packet.assessment_problems(text) != [],
            "ruling_text_problems": packet.ruling_text_problems(text, claude) != [],
        }
        problems += [f"{sweep}: {text}" for sweep in ASSESSING_SWEEPS if hits[sweep]]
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
    assert _assessing_problems(_all_texts()) == []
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


def test_each_assessing_sweep_is_load_bearing_over_pinned_text(monkeypatch) -> None:
    planted_texts = {
        "assessment_problems": "This is low risk and harmless.",
        "ruling_text_problems": "The developer accepted the service.",
    }
    assert _assessing_problems(_all_texts()) == []
    for sweep, plant in planted_texts.items():
        descriptions = {item: dict(labels) for item, labels in g.OPTION_DESCRIPTIONS.items()}
        descriptions["DEBT_ALL"]["Let stand as listed"] += " " + plant
        planted = descriptions["DEBT_ALL"]["Let stand as listed"]
        assert f"{sweep}: {planted}" in _assessing_problems(_all_texts(descriptions)), sweep
        others = tuple(name for name in ASSESSING_SWEEPS if name != sweep)
        monkeypatch.setattr(sys.modules[__name__], "ASSESSING_SWEEPS", others)
        assert f"{sweep}: {planted}" not in _assessing_problems(_all_texts(descriptions)), sweep
        monkeypatch.undo()
        assert f"{sweep}: {planted}" in _assessing_problems(_all_texts(descriptions)), sweep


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
    # WR46-01: an unruled-looking file that is not the skeleton byte for byte is left untouched.
    skeleton = _skeleton()
    header = g.checkpoint_header(skeleton)
    prose = ["Developer said: let stand. " + TEST_INPUT, ""]
    for label, form in {
        "prose before a ruling heading": _insert_before_ruling_heading(skeleton, "DEBT_ALL", prose),
        "a replaced header": skeleton.replace(header, "# " + TEST_INPUT + "\n", 1),
        "a trailing line": skeleton + TEST_INPUT + "\n",
    }.items():
        assert form != skeleton, label
        target.write_bytes(form.encode("utf-8"))
        with pytest.raises(g.RulingPresentError):
            g.write_skeleton(path=target)
        assert target.read_bytes() == form.encode("utf-8"), label


STALE_PLAN_RE: Final[re.Pattern[str]] = re.compile(r"plan 46-0[0-9]|46-0[0-9]'s")


def _stale_messages() -> list[str]:
    """IN46-02: every problem or refusal message of the gate module that still names a plan as
    the one that will handle it, or a message constant nothing uses."""
    names = [name for name in vars(g) if name.endswith(("_PROBLEM", "_REFUSAL"))]
    source = Path(g.__file__).read_bytes().decode("utf-8")
    stale = [name for name in names if STALE_PLAN_RE.search(str(getattr(g, name)))]
    unused = [name for name in names if source.count(name) < 2]
    return sorted(stale + unused)


def test_the_gate_messages_name_no_pending_plan(monkeypatch) -> None:
    assert _stale_messages() == []
    planted = "{item}: multi-select item, handled by plan 46-03"
    monkeypatch.setattr(g, "MULTI_SELECT_BODY_PROBLEM", planted, raising=True)
    assert _stale_messages() == ["MULTI_SELECT_BODY_PROBLEM"]
    monkeypatch.undo()
    assert _stale_messages() == []


def test_the_skeleton_writers_byte_check_is_load_bearing(tmp_path: Path, monkeypatch) -> None:
    target = tmp_path / "record.md"
    prose = ["Developer said: let stand. " + TEST_INPUT, ""]
    form = _insert_before_ruling_heading(_skeleton(), "DEBT_ALL", prose).encode("utf-8")
    target.write_bytes(form)
    with pytest.raises(g.RulingPresentError):
        g.write_skeleton(path=target)
    monkeypatch.setattr(g, "_is_skeleton_bytes", lambda data: True)
    g.write_skeleton(path=target)
    assert target.read_bytes() == _skeleton().encode("utf-8")
    monkeypatch.undo()
    target.write_bytes(form)
    with pytest.raises(g.RulingPresentError):
        g.write_skeleton(path=target)
    assert target.read_bytes() == form


# IN46R2-03: bytes that are not UTF-8 are no skeleton either; the writer says so, and leaves them.
NON_UTF8_PLANT: Final[bytes] = b"\xff\xfe TEST INPUT -- not a developer statement\n"


def test_the_skeleton_writer_refuses_bytes_that_are_not_utf8(
    tmp_path: Path, monkeypatch
) -> None:
    target = tmp_path / "46-CHECKPOINT-CLOSING-GATE.md"
    target.write_bytes(NON_UTF8_PLANT)
    with pytest.raises((g.RulingPresentError, UnicodeDecodeError)) as caught:
        g.write_skeleton(path=target)
    assert caught.type is g.RulingPresentError
    assert target.read_bytes() == NON_UTF8_PLANT
    monkeypatch.setattr(g, "_existing_text", lambda data: data.decode("utf-8"))
    with pytest.raises(UnicodeDecodeError):
        g.write_skeleton(path=target)
    monkeypatch.undo()
    with pytest.raises(g.RulingPresentError):
        g.write_skeleton(path=target)
    assert target.read_bytes() == NON_UTF8_PLANT


def test_the_gate_module_imports_nothing_network_capable(tmp_path: Path) -> None:
    module = Path(g.__file__).resolve()
    assert imports.import_problems(module, repository_root=g.REPO_ROOT, strict=False) == []
    planted = tmp_path / "tests" / "v6_closing_gate.py"
    planted.parent.mkdir()
    planted.write_bytes(module.read_bytes() + b"import urllib.request\n")
    reached = imports.import_problems(planted, repository_root=tmp_path, strict=False)
    assert "v6_closing_gate.py: network-capable import urllib" in reached


# ---------------------------------------------------------------------------------------------
# 46-02 Task 2: apply_answers over single-select items. Every answer is a synthetic test input.
# ---------------------------------------------------------------------------------------------

SINGLE_SELECT_ITEMS: Final[tuple[str, ...]] = tuple(
    item for item in EXPECTED_ITEM_IDS if item != "NEXT"
)


def _applied(item: str, label: str, typed: str | None = None, **keywords) -> str:
    return g.apply_answers(_skeleton(), {item: (label, typed)}, asked_on=ASKED_ON, **keywords)


def _refused(answers: dict, text: str | None = None, asked_on: str = ASKED_ON, **keywords) -> None:
    base = _skeleton() if text is None else text
    snapshot = base.encode("utf-8")
    with pytest.raises(g.AnswerRefusedError):
        g.apply_answers(base, answers, asked_on=asked_on, **keywords)
    assert base.encode("utf-8") == snapshot


def test_apply_answers_refuses_what_it_cannot_store() -> None:
    skeleton = _skeleton()
    ruled = _applied("DEBT_T45_62", "Let stand")
    assert g.checkpoint_state(ruled) == "PERFORMED"
    step = g.OFFERED_OPTIONS["NEXT"][0]
    cases = {
        "unknown item": ({"NOPE": (NOT_RULING_NOW, None)}, skeleton, ASKED_ON),
        # The exception type only, never its message, so plan 46-03 needs no edit here.
        "NEXT given a bare str label": ({"NEXT": (step, None)}, skeleton, ASKED_ON),
        "a label not offered": ({"ACCEPT": ("Maybe", None)}, skeleton, ASKED_ON),
        "text beside an offered label": (
            {"DEBT_T45_62": ("Let stand", TEST_INPUT)},
            skeleton,
            ASKED_ON,
        ),
        "Other without text": ({"ACCEPT": ("Other", None)}, skeleton, ASKED_ON),
        "Other with empty text": ({"ACCEPT": ("Other", "")}, skeleton, ASKED_ON),
        "Other with whitespace text": ({"ACCEPT": ("Other", " \t ")}, skeleton, ASKED_ON),
        "an already-ruled item": (
            {"DEBT_T45_62": ("Fix in the next milestone", None)},
            ruled,
            ASKED_ON,
        ),
        "a short date": ({"ACCEPT": (NOT_RULING_NOW, None)}, skeleton, "2026-1-1"),
        "not a date": ({"ACCEPT": (NOT_RULING_NOW, None)}, skeleton, "not-a-date"),
        "month 13": ({"ACCEPT": (NOT_RULING_NOW, None)}, skeleton, "2026-13-01"),
        "no such day": ({"ACCEPT": (NOT_RULING_NOW, None)}, skeleton, "2026-02-31"),
        "one bad item voids the set": (
            {"ACCEPT": (NOT_RULING_NOW, None), "DEBT_ALL": ("Maybe", None)},
            skeleton,
            ASKED_ON,
        ),
    }
    for label, (answers, text, date) in cases.items():
        _refused(answers, text, date)
        assert label
    nbsp = chr(0xA0) + TEST_INPUT
    with pytest.raises(g.NotesNotRepresentableError):
        g.encode_notes(nbsp)
    # R46-04: ACCEPT_WHY is applied together with ACCEPT "Do not accept" in the same answers.
    with pytest.raises(g.AnswerRefusedError) as caught:
        g.apply_answers(skeleton, _with_trigger("ACCEPT_WHY", "Other", nbsp), asked_on=ASKED_ON)
    assert isinstance(caught.value.__cause__, g.NotesNotRepresentableError)
    flagged = frozenset({"ACCEPT_WHY"})
    recorded = g.apply_answers(
        skeleton,
        _with_trigger("ACCEPT_WHY", "Other", nbsp),
        asked_on=ASKED_ON,
        not_representable=flagged,
    )
    assert OPTION_LABEL + '"Other"' in recorded
    assert NOTES_LABEL + "NOT REPRESENTABLE" in recorded
    assert g.selection_kind(recorded, "ACCEPT_WHY") == "OTHER_NOT_REPRESENTABLE"
    assert g.ruled_value(recorded, "ACCEPT_WHY") == g.NOT_RULED == "NOT_RULED"
    assert g.record_problems(recorded) == []
    _refused(_with_trigger("ACCEPT_WHY", "Other", TEST_INPUT), not_representable=flagged)
    _refused(_with_trigger("ACCEPT_WHY", "No reason given"), not_representable=flagged)
    assert g.checkpoint_state(skeleton) == "NOT_PERFORMED"


OUT_OF_WINDOW_DATES: Final[tuple[str, ...]] = ("1900-01-01", "2099-12-31", "2026-10-31")


def test_apply_answers_bounds_its_date(monkeypatch) -> None:
    # IN46-03: outside the rehearsal's own date, asked_on lies in the ruling window.
    answers = {"ACCEPT": (NOT_RULING_NOW, None)}
    assert g.apply_answers(_skeleton(), answers, asked_on=g.SYNTHETIC_PROVENANCE_DATE)
    for date in OUT_OF_WINDOW_DATES:
        _refused(answers, asked_on=date)
    monkeypatch.setattr(g, "PHASE_OPENING_DATE", OUT_OF_WINDOW_DATES[0])
    assert g.apply_answers(_skeleton(), answers, asked_on=OUT_OF_WINDOW_DATES[0])
    monkeypatch.undo()
    _refused(answers, asked_on=OUT_OF_WINDOW_DATES[0])


def _with_trigger(item: str, label: str, typed: str | None = None) -> dict:
    """R46-04: one answer, with ACCEPT "Do not accept" alongside when the item is ACCEPT_WHY."""
    trigger = {"ACCEPT": ("Do not accept", None)} if item == "ACCEPT_WHY" else {}
    return {**trigger, item: (label, typed)}


def _applied_with_trigger(item: str, label: str, typed: str | None = None) -> str:
    return g.apply_answers(_skeleton(), _with_trigger(item, label, typed), asked_on=ASKED_ON)


def test_typed_text_round_trips_exactly() -> None:
    typed = (
        " " + TEST_INPUT + ' with a "double quote", a ' + chr(92) + " backslash, a new line"
        + chr(10) + "a tab" + chr(9) + "and a trailing space "
    )
    for item in SINGLE_SELECT_ITEMS:
        applied = _applied_with_trigger(item, "Other", typed)
        assert g.decoded_notes(applied, item) == typed, item
        assert "\r" not in applied, item
        assert g.record_problems(applied) == [], item
        assert g.selection_kind(applied, item) == "OTHER_FREE_TEXT", item
        assert g.ruled_value(applied, item) == g.FREE_TEXT_RECORDED, item
        assert g.checkpoint_state(applied) == "PERFORMED", item
    for item in SINGLE_SELECT_ITEMS:
        for label in g.OFFERED_OPTIONS[item]:
            applied = _applied_with_trigger(item, label)
            assert g.record_problems(applied) == [], (item, label)
            assert g.ruled_value(applied, item) == g.LABEL_TO_VALUE[item][label], (item, label)
            assert g.decoded_notes(applied, item) is None, (item, label)
    every = {item: (g.OFFERED_OPTIONS[item][0], None) for item in SINGLE_SELECT_ITEMS}
    every["ACCEPT"] = ("Do not accept", None)  # R46-04: the trigger ACCEPT_WHY requires
    answered = g.apply_answers(_skeleton(), every, asked_on=ASKED_ON)
    assert g.record_problems(answered) == []
    assert g.ruled_selection(answered)["NEXT"] is None
    assert answered.count(PROVENANCE_LINE) == len(SINGLE_SELECT_ITEMS) == 13


def test_free_text_is_never_mapped_onto_an_option() -> None:
    text = _applied("DEBT_T45_62", "Other", "Let stand")
    assert g.ruled_selection(text)["DEBT_T45_62"] == "Other"
    assert g.selection_kind(text, "DEBT_T45_62") == "OTHER_FREE_TEXT"
    assert g.ruled_value(text, "DEBT_T45_62") == "FREE_TEXT_RECORDED"
    assert g.decoded_notes(text, "DEBT_T45_62") == "Let stand"
    for item in SINGLE_SELECT_ITEMS:
        for label in g.OFFERED_OPTIONS[item]:
            text = _applied_with_trigger(item, "Other", label)
            assert g.selection_kind(text, item) == "OTHER_FREE_TEXT", (item, label)
            assert g.ruled_value(text, item) == g.FREE_TEXT_RECORDED, (item, label)
            assert g.record_problems(text) == [], (item, label)


def test_a_ruled_item_is_never_overwritten_is_load_bearing(monkeypatch) -> None:
    ruled = _applied("DEBT_T44_136", "Let stand")
    answers = {"DEBT_T44_136": ("Fix in the next milestone", None)}
    _refused(answers, ruled)
    monkeypatch.setattr(g, "_is_unruled", lambda body: True)
    overwritten = g.apply_answers(ruled, answers, asked_on=ASKED_ON)
    assert overwritten != ruled
    assert g.ruled_selection(overwritten)["DEBT_T44_136"] == "Fix in the next milestone"
    monkeypatch.undo()
    _refused(answers, ruled)


def test_asked_item_checks_fire_on_an_altered_question_or_unoffered_selection() -> None:
    item = "DEBT_T43_63"
    clean = _applied(item, "Let stand")
    assert g.asked_question(clean, item) == g.QUESTIONS[item]
    assert g.offered_labels(clean, item) == g.OFFERED_OPTIONS[item]
    assert g.record_problems(clean) == []
    question = "**Question as asked:** " + g.QUESTIONS[item]
    assert clean.count(question) == 1 and question.endswith(".")
    altered = clean.replace(question, question[:-1] + "!")
    assert "DEBT_T43_63: recorded question does not match QUESTIONS" in g.record_problems(altered)
    options = "`Let stand`; `Fix in the next milestone`; `Not ruling now`"
    assert clean.count(options) == 1
    reordered = clean.replace(options, "`Fix in the next milestone`; `Let stand`; `Not ruling now`")
    problem = "DEBT_T43_63: recorded options do not match OFFERED_OPTIONS"
    assert problem in g.record_problems(reordered)
    chosen = OPTION_LABEL + '"Let stand"'
    assert clean.count(chosen) == 1
    unoffered = clean.replace(chosen, OPTION_LABEL + '"Maybe"')
    problem = "DEBT_T43_63: selection 'Maybe' is not offered or Other"
    assert problem in g.record_problems(unoffered)
    bare_other = clean.replace(chosen, OPTION_LABEL + '"Other"')
    problem = "DEBT_T43_63: selection 'Other' without free-text notes"
    assert problem in g.record_problems(bare_other)
    quoted = clean.replace(NOTES_LABEL + "none", NOTES_LABEL + '"x"')
    assert "DEBT_T43_63: quoted notes beside an offered label" in g.record_problems(quoted)
    no_provenance = clean.replace(PROVENANCE_LINE + "\n", "")
    assert no_provenance != clean
    problem = "DEBT_T43_63: ruled without an AskUserQuestion provenance line"
    assert problem in g.record_problems(no_provenance)
    blank = "**Question as asked:** NOT YET ASKED"
    asked_only = _skeleton().replace(blank, "**Question as asked:** " + g.QUESTIONS["NEXT"], 1)
    assert "NEXT: unruled item differs from the skeleton's block" in g.record_problems(asked_only)


# ---------------------------------------------------------------------------------------------
# 46-03 Task 1: the multi-select NEXT, the NEXT / NEXT_NONE pair rule and the conditional
# ACCEPT_WHY. Every selection and typed text below is a synthetic test input, held in memory.
# ---------------------------------------------------------------------------------------------

STEPS: Final[tuple[str, ...]] = EXPECTED_NEXT_LABELS
NONE_NOW: Final[str] = "None now -- close v6.0 only"
DO_NOT_ACCEPT: Final[str] = "Do not accept"
MULTI_LABEL: Final[str] = "**Options selected (verbatim):** "
EDGE_TEXT: Final[str] = (
    " " + TEST_INPUT + ' with a "quote", a ' + chr(92) + " backslash, a new line" + chr(10)
    + "and an edge space "
)


def _next(labels: tuple[str, ...], typed: str | None = None, text: str | None = None) -> str:
    base = _skeleton() if text is None else text
    return g.apply_answers(base, {"NEXT": (labels, typed)}, asked_on=ASKED_ON)


def _multi_lines(text: str) -> list[str]:
    return [line for line in text.split("\n") if line.startswith(MULTI_LABEL)]


def test_multi_select_round_trips_and_refuses() -> None:
    selections = (
        ((STEPS[2],), None),
        ((STEPS[0], STEPS[3]), None),
        ((STEPS[3], STEPS[1], STEPS[0], STEPS[2]), None),
        ((STEPS[2], "Other"), EDGE_TEXT),
    )
    for labels, typed in selections:
        applied = _next(labels, typed)
        lines = _multi_lines(applied)
        assert len(lines) == 1, labels
        assert g.parse_multi_selection(lines[0]) == labels
        assert g.render_multi_selection(labels) == lines[0]
        assert g.render_multi_selection(g.parse_multi_selection(lines[0])) == lines[0]
        assert g.ruled_multi_selection(applied) == labels
        assert g.record_problems(applied) == [], labels
        assert g.decoded_notes(applied, "NEXT") == typed, labels
        assert g.checkpoint_state(applied) == "PERFORMED", labels
        assert g.ruled_selection(applied)["NEXT_NONE"] is None
    several = _next((STEPS[0], STEPS[3]))
    assert g.ruled_multi_value(several) == (
        "NEXT_RUN_AUTHORIZATION_REQUEST_LATER",
        "NEXT_FIX_DEBT_FIRST",
    )
    assert g.ruled_value(several, "NEXT") == (
        "NEXT_RUN_AUTHORIZATION_REQUEST_LATER; NEXT_FIX_DEBT_FIRST"
    )
    assert g.selection_kind(several, "NEXT") == "OFFERED_OPTION"
    with_other = _next((STEPS[2], "Other"), EDGE_TEXT)
    assert g.ruled_multi_value(with_other) == ("NEXT_OPEN_DEMO5", "FREE_TEXT_RECORDED")
    assert g.selection_kind(with_other, "NEXT") == "OTHER_FREE_TEXT"
    assert g.ruled_multi_value(_skeleton()) is None
    assert g.ruled_value(_skeleton(), "NEXT") == "NOT_RULED"
    assert g.selection_kind(_skeleton(), "NEXT") == "NOT_ASKED"
    refusals = {
        "an empty selection": {"NEXT": ((), None)},
        "a duplicate label": {"NEXT": ((STEPS[0], STEPS[0]), None)},
        "an unoffered label": {"NEXT": (("Maybe",), None)},
        "Not ruling now on NEXT": {"NEXT": ((NOT_RULING_NOW,), None)},
        "a bare str for NEXT": {"NEXT": (STEPS[0], None)},
        "a tuple for a single-select item": {"ACCEPT": (("Accept as built",), None)},
        "Other without text": {"NEXT": (("Other",), None)},
        "text without Other": {"NEXT": ((STEPS[0],), TEST_INPUT)},
    }
    for label, answers in refusals.items():
        _refused(answers)
        assert label
    with pytest.raises(g.AnswerRefusedError):
        g.render_multi_selection(('a "quoted" label',))
    with pytest.raises(g.AnswerRefusedError):
        g.render_multi_selection(())
    with pytest.raises(ValueError):
        g.parse_multi_selection(OPTION_LABEL + f'"{STEPS[0]}"')


def test_the_next_pair_reads_contradictory_and_stays_not_ruled() -> None:
    answers = {"NEXT": ((STEPS[2],), None), "NEXT_NONE": (NONE_NOW, None)}
    pair = g.apply_answers(_skeleton(), answers, asked_on=ASKED_ON)
    assert g.pair_state(pair) == "CONTRADICTORY"
    for item in ("NEXT", "NEXT_NONE"):
        assert g.selection_kind(pair, item) == "CONTRADICTORY", item
        assert g.ruled_value(pair, item) == "NOT_RULED", item
    assert g.ruled_multi_value(pair) is None
    assert g.ruled_multi_selection(pair) == (STEPS[2],)
    assert g.ruled_selection(pair)["NEXT_NONE"] == NONE_NOW
    assert g.record_problems(pair) == []
    in_two_calls = _next((STEPS[2],), text=g.apply_answers(
        _skeleton(), {"NEXT_NONE": (NONE_NOW, None)}, asked_on=ASKED_ON
    ))
    assert g.pair_state(in_two_calls) == "CONTRADICTORY"
    other = g.apply_answers(
        _skeleton(),
        {"NEXT": (("Other",), TEST_INPUT), "NEXT_NONE": (NONE_NOW, None)},
        asked_on=ASKED_ON,
    )
    assert g.pair_state(other) == "CONSISTENT"
    assert g.ruled_value(other, "NEXT_NONE") == "NEXT_NONE_CLOSE_ONLY"
    assert g.ruled_value(other, "NEXT") == "FREE_TEXT_RECORDED"
    for step in STEPS:
        not_now = g.apply_answers(
            _skeleton(),
            {"NEXT": ((step,), None), "NEXT_NONE": (NOT_RULING_NOW, None)},
            asked_on=ASKED_ON,
        )
        assert g.pair_state(not_now) == "CONSISTENT", step
        assert g.ruled_value(not_now, "NEXT") == g.LABEL_TO_VALUE["NEXT"][step], step
    alone = g.apply_answers(_skeleton(), {"NEXT_NONE": (NONE_NOW, None)}, asked_on=ASKED_ON)
    assert g.pair_state(alone) == "INCOMPLETE"
    assert g.pair_state(_next((STEPS[0],))) == "INCOMPLETE"
    assert g.pair_state(_skeleton()) == "INCOMPLETE"


def test_accept_why_is_conditional_on_do_not_accept() -> None:
    why = {"ACCEPT_WHY": ("No reason given", None)}
    _refused(why)
    for label in g.OFFERED_OPTIONS["ACCEPT"]:
        if label == DO_NOT_ACCEPT:
            continue
        _refused({"ACCEPT": (label, None), **why})
        _refused(why, _applied("ACCEPT", label))
    _refused({"ACCEPT": ("Other", TEST_INPUT), **why})
    same = g.apply_answers(_skeleton(), {"ACCEPT": (DO_NOT_ACCEPT, None), **why}, asked_on=ASKED_ON)
    after = g.apply_answers(_applied("ACCEPT", DO_NOT_ACCEPT), why, asked_on=ASKED_ON)
    assert same == after
    assert g.record_problems(same) == []
    assert g.ruled_value(same, "ACCEPT_WHY") == "NO_REASON_GIVEN"
    assert g.ruled_value(same, "ACCEPT") == "NOT_ACCEPTED"
    chosen = OPTION_LABEL + f'"{DO_NOT_ACCEPT}"'
    assert same.count(chosen) == 1
    planted = same.replace(chosen, OPTION_LABEL + '"Accept as built"')
    problem = "ACCEPT_WHY: ruled without ACCEPT recorded as 'Do not accept'"
    assert problem in g.record_problems(planted)
    assert problem not in g.record_problems(same)
    for typed in (TEST_INPUT, "Accept as built"):
        reason = g.apply_answers(
            _skeleton(),
            {"ACCEPT": (DO_NOT_ACCEPT, None), "ACCEPT_WHY": ("Other", typed)},
            asked_on=ASKED_ON,
        )
        assert g.record_problems(reason) == [], typed
        assert g.selection_kind(reason, "ACCEPT_WHY") == "OTHER_FREE_TEXT", typed
        assert g.ruled_value(reason, "ACCEPT_WHY") == "FREE_TEXT_RECORDED", typed
        assert g.ruled_value(reason, "ACCEPT") == "NOT_ACCEPTED", typed
        assert g.decoded_notes(reason, "ACCEPT_WHY") == typed, typed


def test_the_multi_select_rule_is_load_bearing(monkeypatch) -> None:
    duplicate = {"NEXT": ((STEPS[1], STEPS[1]), None)}
    single = _next((STEPS[1],))
    line = g.render_multi_selection((STEPS[1],))
    assert single.count(line) == 1
    planted = single.replace(line, MULTI_LABEL + f'"{STEPS[1]}"; "{STEPS[1]}"')
    problem = f"NEXT: label {STEPS[1]!r} selected more than once"
    pair_answers = {"NEXT": ((STEPS[0],), None), "NEXT_NONE": (NONE_NOW, None)}
    pair = g.apply_answers(_skeleton(), pair_answers, asked_on=ASKED_ON)
    _refused(duplicate)
    assert problem in g.record_problems(planted)
    assert g.pair_state(pair) == "CONTRADICTORY"
    monkeypatch.setattr(g, "_duplicate_labels", lambda labels: [])
    recorded = g.apply_answers(_skeleton(), duplicate, asked_on=ASKED_ON)
    assert g.ruled_multi_selection(recorded) == (STEPS[1], STEPS[1])
    assert g.record_problems(planted) == []
    monkeypatch.setattr(g, "_is_contradictory", lambda next_labels, none_label: False)
    assert g.pair_state(pair) == "CONSISTENT"
    assert g.ruled_value(pair, "NEXT") == "NEXT_RUN_AUTHORIZATION_REQUEST_LATER"
    monkeypatch.undo()
    _refused(duplicate)
    assert problem in g.record_problems(planted)
    assert g.pair_state(pair) == "CONTRADICTORY"
    assert g.ruled_value(pair, "NEXT") == "NOT_RULED"


# ---------------------------------------------------------------------------------------------
# 46-03 Task 2: the SC2 gate predicate (R46-02) and the rehearsal over every answered form. The
# forms are built in memory from render_checkpoint_skeleton(); none is read from disk, and no
# test here applies gate_problems to the committed record (D46-04).
# ---------------------------------------------------------------------------------------------

EXPECTED_FORM_NAMES: Final[tuple[str, ...]] = (
    "all_accept",
    "all_decline",
    "partial_call_1",
    "other_text_edges",
    "not_ruling_now_everywhere",
    "next_single",
    "next_several",
    "next_all_four",
    "next_other_text",
    "pair_contradictory",
    "not_representable",
    "do_not_accept_with_reason",
    "do_not_accept_without_reason",
)
INCOMPLETE_FORMS: Final[tuple[str, ...]] = ("partial_call_1", "do_not_accept_without_reason")
FORMS: Final = g.rehearsal_forms()
REHEARSAL_PROVENANCE: Final[str] = PROVENANCE_LINE
AGENT_PROVENANCE: Final[str] = "**Provenance:** Recorded by an agent."


def _one_replaced(text: str, old: str, new: str) -> str:
    assert old in text
    return text.replace(old, new, 1)


def test_the_gate_fails_unperformed_and_passes_only_on_a_relayed_answer() -> None:
    skeleton = _skeleton()
    assert g.REQUIRED_ITEMS == tuple(item for item in EXPECTED_ITEM_IDS if item != "ACCEPT_WHY")
    assert g.gate_problems(skeleton) == [f"{item}: not asked" for item in g.REQUIRED_ITEMS]
    assert len(g.gate_problems(skeleton)) == 13
    for name in EXPECTED_FORM_NAMES:
        if name not in INCOMPLETE_FORMS:
            assert g.gate_problems(g.rehearse(name), rehearsal=True) == [], name
    partial = g.gate_problems(g.rehearse("partial_call_1"), rehearsal=True)
    debts = [item for item in EXPECTED_ITEM_IDS if item.startswith("DEBT_")]
    assert len(debts) == 10
    assert partial == [f"{item}: not asked" for item in debts]
    assert g.gate_problems(g.rehearse("do_not_accept_without_reason"), rehearsal=True) == [
        "ACCEPT_WHY: required after Do not accept"
    ]
    answered = g.rehearse("all_accept")
    assert answered.count(REHEARSAL_PROVENANCE) == 13
    removed = _one_replaced(answered, REHEARSAL_PROVENANCE + "\n", "")
    replaced = _one_replaced(answered, REHEARSAL_PROVENANCE, AGENT_PROVENANCE)
    in_body = _one_replaced(
        answered, REHEARSAL_PROVENANCE, REHEARSAL_PROVENANCE + "\nThis answer is accepted."
    )
    bad_date = _one_replaced(answered, f"on {ASKED_ON};", "on 2026-02-31;")
    no_trigger = _one_replaced(
        g.rehearse("do_not_accept_with_reason"),
        OPTION_LABEL + '"Do not accept"',
        OPTION_LABEL + '"Accept as built"',
    )
    for label, form in {
        "a provenance line removed": removed,
        "a provenance line replaced by agent text": replaced,
        "a non-grammar line inside a ruling body": in_body,
        "a provenance date that is no calendar day": bad_date,
        "ACCEPT_WHY without Do not accept": no_trigger,
    }.items():
        assert form != answered, label
        assert g.gate_problems(form, rehearsal=True) != [], label
    assert g.PROVENANCE_PROBLEM.format(item="NEXT") in g.gate_problems(removed, rehearsal=True)
    assert "ACCEPT_WHY: asked without Do not accept" in g.gate_problems(
        no_trigger, rehearsal=True
    )
    assert g.PROVENANCE_PROBLEM.format(item="NEXT") in g.gate_problems(bad_date, rehearsal=True)
    assert g.record_problems(bad_date) == []


def test_every_record_check_holds_over_every_rehearsed_form() -> None:
    skeleton = _skeleton()
    for name, (answers, flagged) in FORMS.items():
        form = g.rehearse(name)
        assert form != skeleton, name
        assert g.record_problems(form) == [], name
        assert g.checkpoint_header(form) == g.checkpoint_header(skeleton), name
        assert g.checkpoint_state(form) == "PERFORMED", name
        assert "\r" not in form, name
        assert form.encode("utf-8").decode("utf-8") == form, name
        for item, (label, typed) in answers.items():
            if item in flagged:
                assert g.selection_kind(form, item) == "OTHER_NOT_REPRESENTABLE", (name, item)
                assert g.decoded_notes(form, item) is None, (name, item)
            elif typed is not None:
                assert g.decoded_notes(form, item) == typed, (name, item)
        lines = _multi_lines(form)
        if "NEXT" in answers:
            assert len(lines) == 1, name
            assert g.parse_multi_selection(lines[0]) == answers["NEXT"][0], name
            assert g.render_multi_selection(g.parse_multi_selection(lines[0])) == lines[0], name
        else:
            assert lines == [], name
    assert g.pair_state(g.rehearse("pair_contradictory")) == "CONTRADICTORY"
    assert g.ruled_value(g.rehearse("pair_contradictory"), "NEXT_NONE") == "NOT_RULED"


def test_gate_problems_is_load_bearing(monkeypatch) -> None:
    answered = g.rehearse("all_accept")
    mention = "**Provenance:** Recorded by an agent, not by AskUserQuestion."
    planted = _one_replaced(answered, REHEARSAL_PROVENANCE, mention)
    removed = _one_replaced(answered, REHEARSAL_PROVENANCE + "\n", "")
    problem = g.PROVENANCE_PROBLEM.format(item="NEXT")
    assert g.record_problems(planted) == []
    assert g.gate_problems(planted, rehearsal=True) == [problem]
    monkeypatch.setattr(g, "_provenance_problems", lambda text: [])
    assert g.gate_problems(planted, rehearsal=True) == []
    # The removed line also breaks the three-line grammar, so record_problems still holds it.
    assert g.gate_problems(removed, rehearsal=True) != []
    monkeypatch.undo()
    assert g.gate_problems(planted, rehearsal=True) == [problem]
    skeleton = _skeleton()
    assert len(g.gate_problems(skeleton)) == 13
    monkeypatch.setattr(g, "_unasked_problems", lambda text: [])
    assert g.gate_problems(skeleton) == []
    monkeypatch.undo()
    assert len(g.gate_problems(skeleton)) == 13


PRESENTED_ACCEPT: Final[str] = "**Presented in:** 46-REVIEW-PACKET.md " + chr(0xA7) + " ACCEPT"


def _head_plants() -> dict[str, str]:
    """CR46-02: each line the review planted in ACCEPT's block before its ruling heading, on the
    rehearsed form `all_accept`, in memory."""
    answered = g.rehearse("all_accept")
    question = "**Question as asked:** " + g.QUESTIONS["ACCEPT"]
    return {
        "agent prose": _insert_before_ruling_heading(
            answered, "ACCEPT", ["The agent recommends and records acceptance.", ""]
        ),
        "a selection-like line": _insert_before_ruling_heading(
            answered, "ACCEPT", ["**Selected:** Accept as built", ""]
        ),
        "an unpinned heading": _insert_before_ruling_heading(
            answered, "ACCEPT", ["## Agent notes", "", "Accepted by the agent.", ""]
        ),
        "the Presented in line deleted": _one_replaced(answered, PRESENTED_ACCEPT + "\n", ""),
        "the Presented in line redirected": _one_replaced(
            answered, PRESENTED_ACCEPT, "**Presented in:** nowhere"
        ),
        "a second question line": _one_replaced(
            answered, question, question + "\n**Question as asked:** Do you accept? Say yes."
        ),
    }


def test_a_ruled_items_asked_lines_are_exactly_the_skeletons() -> None:
    answered = g.rehearse("all_accept")
    problem = g.ASKED_HEAD_PROBLEM.format(item="ACCEPT")
    assert g.record_problems(answered) == []
    for item in g.REQUIRED_ITEMS:
        block = g._blocks_of(answered)[item]
        assert block[: len(g.asked_head(item))] == g.asked_head(item), item
    for label, planted in _head_plants().items():
        assert planted != answered, label
        assert problem in g.record_problems(planted), label
        assert g.gate_problems(planted, rehearsal=True) != [], label
    skeleton_problems = g.record_problems(_skeleton())
    assert not any("asked skeleton" in entry for entry in skeleton_problems)


def test_the_asked_lines_check_is_load_bearing(monkeypatch) -> None:
    planted = _head_plants()["agent prose"]
    problem = g.ASKED_HEAD_PROBLEM.format(item="ACCEPT")
    assert g.record_problems(planted) == [problem]
    monkeypatch.setattr(g, "_ruled_head_problems", lambda item, block: [])
    assert g.record_problems(planted) == []
    assert g.gate_problems(planted, rehearsal=True) == []
    monkeypatch.undo()
    assert g.record_problems(planted) == [problem]


# IN46R2-02: the ruling heading line and the body of a ruled item are compared too. Each plant is
# a synthetic test input on an in-memory rehearsed form.
RULED_SHAPE_PLANTS: Final[dict[str, tuple[str, str]]] = {
    "level two": ("### Developer Ruling", "## Developer Ruling"),
    "level four": ("### Developer Ruling", "#### Developer Ruling"),
    "trailing tab": ("### Developer Ruling", "### Developer Ruling\t"),
    "blank-looking line": (
        "**Free-text notes (verbatim):** none",
        " \t \n**Free-text notes (verbatim):** none",
    ),
}


def _in_ruled_block(text: str, item: str, old: str, new: str) -> str:
    start = text.index(g._heading_line(item) + "\n")
    end = text.index("\n## ", start + 1)
    block = text[start:end]
    assert block.count(old) == 1, (item, old)
    return text[:start] + block.replace(old, new) + text[end:]


def test_a_ruled_block_has_the_shape_apply_answers_writes(monkeypatch) -> None:
    form = g.rehearse("all_accept")
    assert g.record_problems(form) == []
    planted = {
        name: _in_ruled_block(form, "ACCEPT", old, new)
        for name, (old, new) in RULED_SHAPE_PLANTS.items()
    }
    for name, text in planted.items():
        assert g.record_problems(text) != [], name
    shape = [g.RULED_SHAPE_PROBLEM.format(item="ACCEPT")]
    for name, text in planted.items():
        assert g.record_problems(text) == shape, name
    for name in g.REHEARSAL_FORM_NAMES:
        assert g.record_problems(g.rehearse(name)) == [], name
    monkeypatch.setattr(g, "_ruled_shape_problems", lambda item, block: [])
    assert [g.record_problems(text) for text in planted.values()] == [[]] * len(planted)
    monkeypatch.undo()
    assert [g.record_problems(text) for text in planted.values()] == [shape] * len(planted)


def _redated(text: str, date: str) -> str:
    """Every rehearsal provenance date in `text` replaced by `date`, in memory."""
    assert f"on {ASKED_ON};" in text
    return text.replace(f"on {ASKED_ON};", f"on {date};")


def test_the_gate_refuses_every_rehearsed_form_as_a_ruling() -> None:
    # CR46-01: a record written by code alone, dated with the rehearsal's own date, is no ruling.
    assert g.SYNTHETIC_PROVENANCE_DATE == ASKED_ON
    assert g.rehearsal_problems(_skeleton()) == []
    assert g.gate_problems(_skeleton()) == g.gate_problems(_skeleton(), rehearsal=True)
    for name in EXPECTED_FORM_NAMES:
        form = g.rehearse(name)
        strict = g.gate_problems(form)
        assert strict != [], name
        assert strict == g.gate_problems(form, rehearsal=True) + g.rehearsal_problems(form), name
        answered = [item for item in g.ITEM_IDS if item in FORMS[name][0]]
        dated = [g.REHEARSAL_DATE_PROBLEM.format(item=item) for item in answered]
        marks = g.rehearsal_problems(form)
        assert [problem for problem in marks if problem in dated] == dated, name
    edges = g.rehearse("other_text_edges")
    assert g.REHEARSAL_TEXT_PROBLEM in g.rehearsal_problems(edges)
    assert g.REHEARSAL_TEXT_PROBLEM not in g.rehearsal_problems(g.rehearse("all_accept"))
    answered = g.rehearse("all_accept")
    for date in ("1900-01-01", "2099-12-31", "2026-10-31"):
        form = _redated(answered, date)
        assert not g.in_ruling_window(date), date
        assert g.record_problems(form) == [], date
        assert g.gate_problems(form, rehearsal=True) == [], date
        assert g.rehearsal_problems(form) == [
            g.DATE_WINDOW_PROBLEM.format(item=item) for item in g.REQUIRED_ITEMS
        ], date
    assert g.in_ruling_window(g.PHASE_OPENING_DATE)
    assert g.in_ruling_window(g._today())


def test_the_rehearsal_marks_are_load_bearing(monkeypatch) -> None:
    answered = g.rehearse("all_accept")
    edges = g.rehearse("other_text_edges")
    dated = [g.REHEARSAL_DATE_PROBLEM.format(item=item) for item in g.REQUIRED_ITEMS]
    window = [g.DATE_WINDOW_PROBLEM.format(item=item) for item in g.REQUIRED_ITEMS]
    assert g.rehearsal_problems(answered) == dated
    monkeypatch.setattr(g, "rehearsal_problems", lambda text: [])
    assert g.gate_problems(answered) == []
    monkeypatch.undo()
    assert g.gate_problems(answered) == dated
    monkeypatch.setattr(g, "SYNTHETIC_PROVENANCE_DATE", "1999-01-01")
    assert g.rehearsal_problems(answered) == window
    monkeypatch.setattr(g, "PHASE_OPENING_DATE", ASKED_ON)
    assert g.rehearsal_problems(answered) == []
    assert g.gate_problems(answered) == []
    assert g.rehearsal_problems(edges) == [g.REHEARSAL_TEXT_PROBLEM]
    monkeypatch.setattr(g, "REHEARSAL_TEXT", "absent " + TEST_INPUT[::-1])
    assert g.rehearsal_problems(edges) == []
    monkeypatch.undo()
    assert g.rehearsal_problems(answered) == dated
    assert g.REHEARSAL_TEXT_PROBLEM in g.rehearsal_problems(edges)


def test_rehearsal_covers_every_required_form() -> None:
    assert g.REHEARSAL_FORM_NAMES == EXPECTED_FORM_NAMES
    assert tuple(FORMS) == EXPECTED_FORM_NAMES
    assert len(EXPECTED_FORM_NAMES) == 13
    for name, (answers, flagged) in FORMS.items():
        assert flagged <= set(answers), name
        for _label, typed in answers.values():
            assert typed is None or g.REHEARSAL_TEXT in typed, name
    nexts = {name: FORMS[name][0]["NEXT"][0] for name in FORMS if "NEXT" in FORMS[name][0]}
    assert len(nexts["next_single"]) == 1
    assert len(nexts["next_several"]) == 2
    assert sorted(nexts["next_all_four"]) == sorted(EXPECTED_NEXT_LABELS)
    assert nexts["next_all_four"] != EXPECTED_NEXT_LABELS
    assert "Other" in nexts["next_other_text"]
    edges = FORMS["other_text_edges"][0]
    assert all(typed.startswith(" ") and typed.endswith(" ") for _, typed in edges.values())
    for _label, typed in edges.values():
        assert '"' in typed and chr(92) in typed and chr(10) in typed, typed
    offering = [item for item in g.ITEM_IDS if NOT_RULING_NOW in g.OFFERED_OPTIONS[item]]
    everywhere = FORMS["not_ruling_now_everywhere"][0]
    assert all(everywhere[item][0] == NOT_RULING_NOW for item in offering if item in everywhere)
    assert set(offering) - set(everywhere) == {"ACCEPT_WHY"}
    assert FORMS["do_not_accept_with_reason"][0]["ACCEPT_WHY"][0] == "Other"
    assert "ACCEPT_WHY" not in FORMS["do_not_accept_without_reason"][0]
    assert FORMS["not_representable"][1] == frozenset({"NEXT", "DEBT_T45_62"})


# ---------------------------------------------------------------------------------------------
# 46-03 Task 3: the committed record. Its check holds over the unruled skeleton on disk and, by
# the in-memory twin, over every rehearsed ruled form before anything is asked. No test asserts
# gate_problems over the record on disk (R46-02, D46-04).
# ---------------------------------------------------------------------------------------------


def _check_record_text(text: str, *, rehearsal: bool = False) -> None:
    """The committed-record check. Read as a record (the default), it also refuses every mark of
    a rehearsal (CR46-01); `rehearsal=True` is the in-memory twin's reading only."""
    skeleton = g.render_checkpoint_skeleton()
    assert "\r" not in text
    assert g.record_problems(text) == []
    assert g.checkpoint_state(text) in {"NOT_PERFORMED", "PERFORMED"}
    assert g.checkpoint_header(text) == g.checkpoint_header(skeleton)
    if g.checkpoint_state(text) == "NOT_PERFORMED":
        assert text == skeleton
    if not rehearsal:
        assert g.rehearsal_problems(text) == []


def test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it() -> None:
    data = g.CHECKPOINT_PATH.read_bytes()
    assert b"\r" not in data
    _check_record_text(data.decode("utf-8"))


@pytest.mark.parametrize("name", EXPECTED_FORM_NAMES)
def test_the_committed_record_check_holds_over_a_rehearsed_form(name: str) -> None:
    form = g.rehearse(name)
    assert g.checkpoint_state(form) == "PERFORMED"
    _check_record_text(form, rehearsal=True)
    # CR46-01: the same form, read as the record on disk would be, is refused.
    assert g.rehearsal_problems(form) != []
    with pytest.raises(AssertionError):
        _check_record_text(form)


# ---------------------------------------------------------------------------------------------
# 46-04 Task 1: SC3 over committed trees (D46-08, D46-09). CLAUDE.md and the transport allowlist
# are compared as blobs at the opening commit and at K: K is the ledger's freeze line once plan
# 46-08 records it, else HEAD. No test here reads the working-tree copy of either file.
# ---------------------------------------------------------------------------------------------

CLAUDE_PATH: Final[str] = "CLAUDE.md"
# The parent of de26f2aedd, the last commit before the opening commit that changed CLAUDE.md; its
# CLAUDE.md blob differs from the opening one (measured, ledger section 46-04 Task 1).
PLANTED_COMMIT: Final[str] = "cf5e3de3f1f4c62e1c7ee2c79b17f68feede2d43"
FREEZE_HEX: Final[str] = "0123456789abcdef" * 2 + "01234567"
FREEZE_LABEL: Final[str] = "**Freeze commit K:** "


def _entry(tree: str, name: str, mode: str) -> str:
    for entry in reader.read_tree(tree, repository_root=g.REPO_ROOT):
        if entry.name == name and entry.mode == mode:
            return entry.object_id
    raise KeyError(f"{name} (mode {mode}) is not in tree {tree}")


def _blob_at(commit: str, path: str) -> bytes:
    """The committed bytes of `path` at `commit`, walked one tree at a time. KeyError if absent."""
    tree = reader.read_commit(commit, repository_root=g.REPO_ROOT)["tree"]
    *directories, name = path.split("/")
    for part in directories:
        tree = _entry(tree, part, "40000")
    return reader.read_blob_bytes(_entry(tree, name, "100644"), repository_root=g.REPO_ROOT)


def _freeze_commit_for_test() -> str:
    """K from the ledger's freeze line once plan 46-08 records it, else HEAD."""
    recorded = g.freeze_commit(g.LEDGER_PATH.read_text(encoding="utf-8"))
    if recorded is not None:
        return recorded
    return reader.resolve_head_commit(repository_root=g.REPO_ROOT)


def _reaches_head(freeze: str) -> bool:
    head = reader.resolve_head_commit(repository_root=g.REPO_ROOT)
    return freeze == head or reader.is_ancestor(freeze, head, repository_root=g.REPO_ROOT)


def _pin_problems(freeze: str, path: str, sha256: str, size: int | None = None) -> list[str]:
    try:
        frozen = _blob_at(freeze, path)
    except KeyError:
        return [f"{path}: absent at {freeze}"]
    problems: list[str] = []
    if _blob_at(g.OPENING_COMMIT, path) != frozen:
        problems.append(f"{path}: the blob at {freeze} differs from the opening commit's")
    if hashlib.sha256(frozen).hexdigest() != sha256:
        problems.append(f"{path}: the sha256 at {freeze} is not the pinned digest")
    if size is not None and len(frozen) != size:
        problems.append(f"{path}: {len(frozen)} bytes at {freeze}, pinned {size}")
    return problems


def _claude_problems(freeze: str) -> list[str]:
    return _pin_problems(freeze, CLAUDE_PATH, g.CLAUDE_COMMITTED_SHA256, g.CLAUDE_COMMITTED_BYTES)


def test_the_freeze_commit_line_is_read_exactly() -> None:
    line = FREEZE_LABEL + FREEZE_HEX
    assert len(FREEZE_HEX) == 40
    assert g.freeze_commit("") is None
    assert g.freeze_commit(line) == FREEZE_HEX
    assert g.freeze_commit(f"## 46-08 Task 1\n\n{line}\n\nmore text\n") == FREEZE_HEX
    near_misses = {
        "indented": "  " + line,
        "39 hex": line[:-1],
        "41 hex": line + "8",
        "uppercase": FREEZE_LABEL + FREEZE_HEX.upper(),
        "mid-line": "the line " + line,
        "trailing text": line + " (K)",
    }
    for name, planted in near_misses.items():
        assert g.freeze_commit(f"before\n{planted}\nafter\n") is None, name
    with pytest.raises(ValueError):
        g.freeze_commit(f"{line}\n\n{line}\n")


def test_claude_md_is_unchanged_over_committed_trees() -> None:
    freeze = _freeze_commit_for_test()
    assert _reaches_head(freeze)
    assert reader.is_ancestor(g.OPENING_COMMIT, freeze, repository_root=g.REPO_ROOT)
    frozen = _blob_at(freeze, CLAUDE_PATH)
    assert _blob_at(g.OPENING_COMMIT, CLAUDE_PATH) == frozen
    assert len(g.CLAUDE_COMMITTED_SHA256) == 64
    assert hashlib.sha256(frozen).hexdigest() == g.CLAUDE_COMMITTED_SHA256
    assert len(frozen) == g.CLAUDE_COMMITTED_BYTES
    assert _claude_problems(freeze) == []


def test_the_claude_md_pin_is_load_bearing(monkeypatch) -> None:
    assert _blob_at(PLANTED_COMMIT, CLAUDE_PATH) != _blob_at(g.OPENING_COMMIT, CLAUDE_PATH)
    monkeypatch.setattr(sys.modules[__name__], "_freeze_commit_for_test", lambda: PLANTED_COMMIT)
    assert _freeze_commit_for_test() == PLANTED_COMMIT
    size = len(_blob_at(PLANTED_COMMIT, CLAUDE_PATH))
    assert _claude_problems(_freeze_commit_for_test()) == [
        f"CLAUDE.md: the blob at {PLANTED_COMMIT} differs from the opening commit's",
        f"CLAUDE.md: the sha256 at {PLANTED_COMMIT} is not the pinned digest",
        f"CLAUDE.md: {size} bytes at {PLANTED_COMMIT}, pinned {g.CLAUDE_COMMITTED_BYTES}",
    ]
    monkeypatch.undo()
    assert _freeze_commit_for_test() != PLANTED_COMMIT
    assert _claude_problems(_freeze_commit_for_test()) == []


# WR46-02: K is the freeze commit only when it holds the frozen phase surface: the unruled record,
# and the committed packet as it stands at HEAD. The opening commit, or any early ancestor, does
# not, so SC3 cannot be met by comparing the opening blob with itself.
FROZEN_PATHS: Final[tuple[str, ...]] = (g.PACKET_RELATIVE_PATH,)
FREEZE_OPENING_PROBLEM: Final[str] = "the freeze commit K is the opening commit"
# 46-01 Task 1 (no record, no packet) and 46-06 Task 3 (the packet before the round-1 fixes).
EARLY_PHASE_COMMIT: Final[str] = "40eeeb21cf2a1cdd8ca178e96c0c766645925ebc"
PRE_FIX_PACKET_COMMIT: Final[str] = "9fcba6807a55f35d76c3b587c7b3636b71880322"


def _freeze_surface_problems(freeze: str) -> list[str]:
    """Problems of a K that does not hold the frozen surface: K is the opening commit; a path of
    FROZEN_PATHS is absent at K or differs from its blob at HEAD; the record at K is absent or is
    not the unruled skeleton byte for byte."""
    problems = [FREEZE_OPENING_PROBLEM] if freeze == g.OPENING_COMMIT else []
    head = reader.resolve_head_commit(repository_root=g.REPO_ROOT)
    for path in FROZEN_PATHS:
        try:
            frozen = _blob_at(freeze, path)
        except KeyError:
            problems.append(f"{path}: absent at {freeze}")
            continue
        if frozen != _blob_at(head, path):
            problems.append(f"{path}: differs between {freeze} and HEAD")
    return [*problems, *_record_problems(freeze)]


def _record_problems(freeze: str) -> list[str]:
    """WR46R2-03: the record branch of the frozen surface: the record at K is absent or is not
    the unruled skeleton byte for byte."""
    record = g.CHECKPOINT_RELATIVE_PATH
    try:
        recorded = _blob_at(freeze, record)
    except KeyError:
        return [f"{record}: absent at {freeze}"]
    if recorded != g.render_checkpoint_skeleton().encode("utf-8"):
        return [f"{record}: not the unruled skeleton at {freeze}"]
    return []


def _planted_freeze(commit: str) -> str:
    """K read by freeze_commit from an in-memory ledger text holding `commit`; never on disk."""
    recorded = g.freeze_commit(f"## 46-08 Task 1\n\n{FREEZE_LABEL}{commit}\n\nmore text\n")
    assert recorded == commit
    return recorded


def test_the_freeze_commit_holds_the_frozen_surface() -> None:
    assert _freeze_surface_problems(_freeze_commit_for_test()) == []
    packet, record = g.PACKET_RELATIVE_PATH, g.CHECKPOINT_RELATIVE_PATH
    opening = _planted_freeze(g.OPENING_COMMIT)
    assert _claude_problems(opening) == []
    assert _freeze_surface_problems(opening) == [
        FREEZE_OPENING_PROBLEM,
        f"{packet}: absent at {opening}",
        f"{record}: absent at {opening}",
    ]
    early = _planted_freeze(EARLY_PHASE_COMMIT)
    assert _freeze_surface_problems(early) == [
        f"{packet}: absent at {early}",
        f"{record}: absent at {early}",
    ]
    stale = _planted_freeze(PRE_FIX_PACKET_COMMIT)
    assert _freeze_surface_problems(stale) == [f"{packet}: differs between {stale} and HEAD"]


def test_the_frozen_surface_check_is_load_bearing(monkeypatch) -> None:
    stale = _planted_freeze(PRE_FIX_PACKET_COMMIT)
    caught = [f"{g.PACKET_RELATIVE_PATH}: differs between {stale} and HEAD"]
    assert _freeze_surface_problems(stale) == caught
    monkeypatch.setattr(sys.modules[__name__], "FROZEN_PATHS", ())
    assert _freeze_surface_problems(stale) == []
    monkeypatch.undo()
    assert _freeze_surface_problems(stale) == caught


def test_the_frozen_record_branch_is_load_bearing(monkeypatch) -> None:
    # WR46R2-03: the record half of the frozen surface has a negative control of its own. K is
    # read as the other K tests read it (CR46R3-01): at K the record is the skeleton, after R too.
    freeze = _planted_freeze(_freeze_commit_for_test())
    assert _freeze_surface_problems(freeze) == []
    caught = [f"{g.CHECKPOINT_RELATIVE_PATH}: not the unruled skeleton at {freeze}"]
    monkeypatch.setattr(g, "render_checkpoint_skeleton", lambda: "planted\n")
    assert _freeze_surface_problems(freeze) == caught
    monkeypatch.setattr(sys.modules[__name__], "_record_problems", lambda freeze: [])
    assert _freeze_surface_problems(freeze) == []
    monkeypatch.undo()
    assert _freeze_surface_problems(freeze) == []
    monkeypatch.setattr(g, "render_checkpoint_skeleton", lambda: "planted\n")
    assert _freeze_surface_problems(freeze) == caught


# WR46R2-03: K is bounded above. Once a commit records the K line, that commit's only parent is K
# and it touches only the ledger; while no commit records it, K is HEAD. The planted cases are
# real single-purpose commits of this phase (measured): cb088f279a added 46-REVIEW-R2.md alone
# on 3c4940438e; 916f675306 added a ledger section together with three other files.
FREEZE_UNRECORDED_PROBLEM: Final[str] = "K {freeze} is not HEAD, and no commit records it"
FREEZE_PARENT_PROBLEM: Final[str] = "{holder}: the commit recording K is not a child of {freeze}"
FREEZE_FILES_PROBLEM: Final[str] = "{holder}: the commit recording K touches more than the ledger"
PLANTED_LEDGER: Final[str] = f"{g.PHASE_DIR.relative_to(g.REPO_ROOT).as_posix()}/46-REVIEW-R2.md"
PLANTED_LINE: Final[str] = "# Phase 46: Code Review Report, round 2"
PLANTED_K: Final[str] = "3c4940438e8cbcaa5c6b1a33ad9eb36934fdcf39"
OTHER_K: Final[str] = "96171947e8abe90931031bb0e7670008220cb55e"
CROWDED_PARENT: Final[str] = "c635466962aaede2ed0af3a41ba0387cf5bd2cea"
CROWDED_LINE: Final[str] = (
    "## Round-2 review fix CR46R2-01 -- the packet cites content ids and is evaluated at K once "
    "recorded"
)


def _commit_files(commit: str) -> frozenset[str]:
    out = packet._git_out(g.REPO_ROOT, "show", "--no-renames", "--name-only", "--format=", commit)
    return frozenset(name for name in out.decode("utf-8").split("\n") if name)


def _parents(commit: str) -> list[str]:
    return packet._git_out(g.REPO_ROOT, "rev-list", "--parents", "-n", "1", commit).decode(
        "ascii"
    ).split()[1:]


def _first_holder(path: str, line: str) -> str | None:
    """The earliest commit reachable from HEAD whose blob of `path` holds `line`, or None."""
    try:
        return packet.earliest_commit_holding(g.REPO_ROOT, path, line)
    except packet.QuoteMarkerError:
        return None


def _freeze_line_problems(
    freeze: str, *, ledger: str = g.LEDGER_RELATIVE_PATH, line: str | None = None
) -> list[str]:
    """K is the commit right before the ledger commit that records it, and that commit holds
    nothing but the ledger."""
    line = FREEZE_LABEL + freeze if line is None else line
    holder = _first_holder(ledger, line)
    if holder is None:
        head = reader.resolve_head_commit(repository_root=g.REPO_ROOT)
        return [] if freeze == head else [FREEZE_UNRECORDED_PROBLEM.format(freeze=freeze)]
    problems: list[str] = []
    if _parents(holder) != [freeze]:
        problems.append(FREEZE_PARENT_PROBLEM.format(holder=holder[:10], freeze=freeze[:10]))
    if _commit_files(holder) != {ledger}:
        problems.append(FREEZE_FILES_PROBLEM.format(holder=holder[:10]))
    return problems


def test_the_freeze_commit_is_the_one_before_its_ledger_commit(monkeypatch) -> None:
    assert _freeze_line_problems(_freeze_commit_for_test()) == []
    assert _freeze_line_problems(PLANTED_K, ledger=PLANTED_LEDGER, line=PLANTED_LINE) == []
    holder = _first_holder(PLANTED_LEDGER, PLANTED_LINE)
    assert holder is not None and _parents(holder) == [PLANTED_K]
    parent = [FREEZE_PARENT_PROBLEM.format(holder=holder[:10], freeze=OTHER_K[:10])]
    assert _freeze_line_problems(OTHER_K, ledger=PLANTED_LEDGER, line=PLANTED_LINE) == parent
    crowded = _first_holder(g.LEDGER_RELATIVE_PATH, CROWDED_LINE)
    assert crowded is not None and len(_commit_files(crowded)) > 1
    assert _freeze_line_problems(CROWDED_PARENT, line=CROWDED_LINE) == [
        FREEZE_FILES_PROBLEM.format(holder=crowded[:10])
    ]
    unrecorded = [FREEZE_UNRECORDED_PROBLEM.format(freeze=FREEZE_HEX)]
    assert _freeze_line_problems(FREEZE_HEX) == unrecorded
    monkeypatch.setattr(sys.modules[__name__], "_parents", lambda commit: [OTHER_K])
    assert _freeze_line_problems(OTHER_K, ledger=PLANTED_LEDGER, line=PLANTED_LINE) == []
    monkeypatch.undo()
    assert _freeze_line_problems(OTHER_K, ledger=PLANTED_LEDGER, line=PLANTED_LINE) == parent


# IN46R2-01: once the record at HEAD is no longer the skeleton, the last commit touching it (R)
# holds the record alone, and its only parent is the ledger commit that recorded K. This is
# 46-08's step-8 sequence as a committed check; it is not proof that a developer ruled. The
# planted case is real: c635466962 recorded 46-RULINGS-EXECUTE.md alone, on cb088f279a.
RULING_FILES_PROBLEM: Final[str] = "{ruling}: the ruling commit R touches more than the record"
RULING_PARENT_PROBLEM: Final[str] = "{ruling}: R's only parent is not the commit recording K"
PLANTED_RECORD: Final[str] = (
    f"{g.PHASE_DIR.relative_to(g.REPO_ROOT).as_posix()}/46-RULINGS-EXECUTE.md"
)
PLANTED_R: Final[str] = "c635466962aaede2ed0af3a41ba0387cf5bd2cea"
NOT_R: Final[str] = "cb088f279a23dfabb12578e8c6a53d6964c5d439"


def _last_touch(commit: str, path: str) -> str:
    """The last commit reachable from `commit` that touches `path`."""
    return packet._git_out(g.REPO_ROOT, "log", "-1", "--format=%H", commit, "--", path).decode(
        "ascii"
    ).strip()


def _ruling_commit_problems(
    freeze: str,
    *,
    record: str = g.CHECKPOINT_RELATIVE_PATH,
    ledger: str = g.LEDGER_RELATIVE_PATH,
    line: str | None = None,
    ruling: str | None = None,
) -> list[str]:
    """R holds the record alone and follows the ledger commit that recorded K; nothing while the
    record at HEAD is the skeleton."""
    root = g.REPO_ROOT
    if ruling is None:
        head = reader.resolve_head_commit(repository_root=root)
        if _blob_at(head, record) == g.render_checkpoint_skeleton().encode("utf-8"):
            return []
        ruling = _last_touch(head, record)
    line = FREEZE_LABEL + freeze if line is None else line
    holder = _first_holder(ledger, line)
    problems: list[str] = []
    if _commit_files(ruling) != {record}:
        problems.append(RULING_FILES_PROBLEM.format(ruling=ruling[:10]))
    if holder is None or _parents(ruling) != [holder]:
        problems.append(RULING_PARENT_PROBLEM.format(ruling=ruling[:10]))
    return problems


def test_the_ruling_commit_follows_the_freeze_ledger_commit(monkeypatch) -> None:
    assert _ruling_commit_problems(_freeze_commit_for_test()) == []
    planted = {"record": PLANTED_RECORD, "ledger": PLANTED_LEDGER, "line": PLANTED_LINE}
    assert _ruling_commit_problems(PLANTED_K, **planted, ruling=PLANTED_R) == []
    caught = [
        RULING_FILES_PROBLEM.format(ruling=NOT_R[:10]),
        RULING_PARENT_PROBLEM.format(ruling=NOT_R[:10]),
    ]
    assert _ruling_commit_problems(PLANTED_K, **planted, ruling=NOT_R) == caught
    module = sys.modules[__name__]
    monkeypatch.setattr(module, "_commit_files", lambda commit: frozenset({PLANTED_RECORD}))
    monkeypatch.setattr(module, "_parents", lambda commit: [NOT_R])
    assert _ruling_commit_problems(PLANTED_K, **planted, ruling=NOT_R) == []
    monkeypatch.undo()
    assert _ruling_commit_problems(PLANTED_K, **planted, ruling=NOT_R) == caught


def test_the_transport_allowlist_is_unchanged_over_committed_trees() -> None:
    freeze = _freeze_commit_for_test()
    assert _reaches_head(freeze)
    assert _pin_problems(freeze, g.TRANSPORT_PATH, g.TRANSPORT_SHA256) == []
    frozen = _blob_at(freeze, g.TRANSPORT_PATH)
    assert _blob_at(g.OPENING_COMMIT, g.TRANSPORT_PATH) == frozen
    assert hashlib.sha256(frozen).hexdigest() == g.TRANSPORT_SHA256
    assert g.TRANSPORT_SHA256 == endpoint_pins.TRANSPORT_SHA256
    absent = _pin_problems(PLANTED_COMMIT, g.TRANSPORT_PATH, g.TRANSPORT_SHA256)
    assert absent == [f"{g.TRANSPORT_PATH}: absent at {PLANTED_COMMIT}"]


# CR46R3-01: every test that reads K, R, HEAD or the record on disk is rehearsed, in memory,
# over the sequence 46-08 makes: K, the ledger commit L recording K alone on K, and R holding a
# ruled record alone on L. While a commit of the sequence does not exist yet it is planted: its
# id below, its parent, its files and its blobs, all in memory; nothing is written. The ruled
# record is the rehearsed `all_accept` form, dated SYNTHETIC_PROVENANCE_DATE (S11), read with
# the ruling window moved onto that date, as the date legs above do.
SIM_LEDGER_COMMIT: Final[str] = "1e" * 20
SIM_RULING_COMMIT: Final[str] = "2e" * 20
SIM_SECTION: Final[str] = "\n## 46-08 Task 1 -- the gate is reached and not performed\n\n"


class _MemoryFile:
    """A stand-in for a path that is only ever read, holding `data` in memory."""

    def __init__(self, data: bytes) -> None:
        self.data = data

    def read_bytes(self) -> bytes:
        return self.data

    def read_text(self, encoding: str = "utf-8") -> str:
        return self.data.decode(encoding)


class _Sequence:
    """The planted part of the K-L-R sequence over the real history below `base`."""

    def __init__(self, base: str) -> None:
        self.base = base
        self.top = base
        self.parents: dict[str, str] = {}
        self.files: dict[str, frozenset[str]] = {}
        self.blobs: dict[str, dict[str, bytes]] = {}

    def plant(self, commit: str, blobs: dict[str, bytes]) -> None:
        self.parents[commit] = self.top
        self.files[commit] = frozenset(blobs)
        self.blobs[commit] = blobs
        self.top = commit

    def chain(self, commit: str) -> list[str]:
        """The planted commits from `commit` down, newest first."""
        found: list[str] = []
        while commit in self.parents:
            found.append(commit)
            commit = self.parents[commit]
        return found


# IN46R3-03: the packet on disk is its blob at HEAD, always; the record on disk is its blob at HEAD
# once the record at HEAD is not the skeleton (from R on). Before R the record on disk is held to
# the skeleton or a ruled form above; comparing it with HEAD then would fail between writing the
# answers and R (gate-plan trap 2). (path, compared only once the record at HEAD is ruled).
DISK_COPIES: Final[tuple[tuple[str, bool], ...]] = (
    (g.PACKET_RELATIVE_PATH, False),
    (g.CHECKPOINT_RELATIVE_PATH, True),
)
DISK_COPY_PROBLEM: Final[str] = "{path}: the copy on disk differs from its blob at HEAD"


def _disk_bytes(path: str) -> bytes:
    files = {g.PACKET_RELATIVE_PATH: g.PACKET_PATH, g.CHECKPOINT_RELATIVE_PATH: g.CHECKPOINT_PATH}
    return files[path].read_bytes()


def _disk_copy_problems() -> list[str]:
    head = reader.resolve_head_commit(repository_root=g.REPO_ROOT)
    skeleton = g.render_checkpoint_skeleton().encode("utf-8")
    ruled = _blob_at(head, g.CHECKPOINT_RELATIVE_PATH) != skeleton
    return [
        DISK_COPY_PROBLEM.format(path=path)
        for path, after_r in DISK_COPIES
        if (ruled or not after_r) and _disk_bytes(path) != _blob_at(head, path)
    ]


def test_the_packet_and_record_on_disk_are_their_committed_copies(monkeypatch) -> None:
    assert _disk_copy_problems() == []
    packet_path, record_path = (path for path, _ in DISK_COPIES)
    caught = [DISK_COPY_PROBLEM.format(path=packet_path)]
    monkeypatch.setattr(g, "PACKET_PATH", _MemoryFile(_disk_bytes(packet_path) + b"x\n"))
    assert _disk_copy_problems() == caught
    monkeypatch.setattr(sys.modules[__name__], "DISK_COPIES", ())
    assert _disk_copy_problems() == []
    monkeypatch.undo()
    skeleton = g.render_checkpoint_skeleton().encode("utf-8")
    ruled, real = g.rehearse("all_accept").encode("utf-8"), _blob_at
    module = sys.modules[__name__]
    monkeypatch.setattr(g, "CHECKPOINT_PATH", _MemoryFile(skeleton))
    if _blob_at(reader.resolve_head_commit(repository_root=g.REPO_ROOT), record_path) == skeleton:
        assert _disk_copy_problems() == []
    monkeypatch.setattr(module, "_blob_at", lambda c, p: ruled if p == record_path else real(c, p))
    assert _disk_copy_problems() == [DISK_COPY_PROBLEM.format(path=record_path)]
    monkeypatch.setattr(g, "CHECKPOINT_PATH", _MemoryFile(ruled))
    assert _disk_copy_problems() == []


SIM_TESTS: Final[tuple[str, ...]] = (
    "test_the_packet_and_record_on_disk_are_their_committed_copies",
    "test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it",
    "test_claude_md_is_unchanged_over_committed_trees",
    "test_the_claude_md_pin_is_load_bearing",
    "test_the_freeze_commit_holds_the_frozen_surface",
    "test_the_frozen_surface_check_is_load_bearing",
    "test_the_frozen_record_branch_is_load_bearing",
    "test_the_freeze_commit_is_the_one_before_its_ledger_commit",
    "test_the_ruling_commit_follows_the_freeze_ledger_commit",
    "test_the_transport_allowlist_is_unchanged_over_committed_trees",
)


# CR46R4-01: the other compliant end of 46-08, the decline (step 13): no R; the orchestrator
# commits 46-08-SUMMARY.md after L, then tracking by hand. And a later commit after either end,
# touching tracking and the ledger. Each planted blob is a synthetic test input, in memory.
SIM_SUMMARY_COMMIT: Final[str] = "3e" * 20
SIM_STATE_COMMIT: Final[str] = "4e" * 20
SIM_LATER_COMMIT: Final[str] = "5e" * 20
SIM_INPUT: Final[bytes] = b"TEST INPUT -- not a developer statement\n"
SIM_SUMMARY_PATH: Final[str] = f"{g.PHASE_DIR.relative_to(g.REPO_ROOT).as_posix()}/46-08-SUMMARY.md"
SIM_STATE_PATH: Final[str] = ".planning/STATE.md"
SIM_DECLINE: Final[tuple[tuple[str, str], ...]] = (
    (SIM_SUMMARY_COMMIT, SIM_SUMMARY_PATH),
    (SIM_STATE_COMMIT, SIM_STATE_PATH),
)


def _r_can_follow(sequence: _Sequence, holder: str | None) -> bool:
    """CR46R4-01: R can still be committed only on L, the ledger commit recording K: the real one
    when it is the top, or the planted one."""
    return sequence.top in (holder, SIM_LEDGER_COMMIT)


def _plant_ruled_sequence(
    monkeypatch,
    record: bytes,
    *,
    after_l: tuple[tuple[str, str], ...] = (),
    later: bool = False,
) -> _Sequence:
    """Plant whatever of L and R does not exist yet, with `record` as R's record, and route the
    readers the tests use through the plant. While the record at HEAD is the skeleton, the
    commits of `after_l` follow L first; R is planted only where it can still follow
    (`_r_can_follow`), so from R on, and past L with the record unruled, no R is planted.
    `later` plants one commit after all of it."""
    module = sys.modules[__name__]
    head = reader.resolve_head_commit(repository_root=g.REPO_ROOT)
    ledger, path = g.LEDGER_RELATIVE_PATH, g.CHECKPOINT_RELATIVE_PATH
    on_disk = g.freeze_commit(g.LEDGER_PATH.read_text(encoding="utf-8"))
    freeze = on_disk or head
    line = FREEZE_LABEL + freeze
    sequence = _Sequence(head)
    holder = _first_holder(ledger, line)
    if holder is None:
        sequence.plant(SIM_LEDGER_COMMIT, {ledger: _blob_at(head, ledger) + (
            SIM_SECTION + line + "\n").encode("ascii")})
    skeleton = g.render_checkpoint_skeleton().encode("utf-8")
    if _blob_at(head, path) == skeleton:
        for commit, name in after_l:
            sequence.plant(commit, {name: SIM_INPUT})
        if _r_can_follow(sequence, holder):
            sequence.plant(SIM_RULING_COMMIT, {path: record})
    real_blob, real_parents, real_files = _blob_at, _parents, _commit_files
    real_holder, real_touch, real_ancestor = _first_holder, _last_touch, reader.is_ancestor

    def blob_at(commit: str, name: str) -> bytes:
        for planted in sequence.chain(commit):
            if name in sequence.blobs[planted]:
                return sequence.blobs[planted][name]
        return real_blob(sequence.base if sequence.chain(commit) else commit, name)

    def first_holder(name: str, text: str) -> str | None:
        found = real_holder(name, text)
        for planted in reversed(sequence.chain(sequence.top)):
            if found is None and text in sequence.blobs[planted].get(name, b"").decode("utf-8"):
                found = planted
        return found

    def last_touch(commit: str, name: str) -> str:
        touched = [c for c in sequence.chain(commit) if name in sequence.files[c]]
        return touched[0] if touched else real_touch(sequence.base, name)

    def is_ancestor(older: str, newer: str, *, repository_root: Path) -> bool:
        below = sequence.chain(newer)
        if not below:
            return real_ancestor(older, newer, repository_root=repository_root)
        if older in below[1:] or older == sequence.base:
            return True
        return real_ancestor(older, sequence.base, repository_root=repository_root)

    if later:
        appended = blob_at(sequence.top, ledger) + SIM_INPUT
        sequence.plant(SIM_LATER_COMMIT, {SIM_STATE_PATH: SIM_INPUT, ledger: appended})
    top = sequence.top
    monkeypatch.setattr(module, "_blob_at", blob_at)
    monkeypatch.setattr(module, "_first_holder", first_holder)
    monkeypatch.setattr(module, "_last_touch", last_touch)
    monkeypatch.setattr(module, "_parents", lambda c: [sequence.parents[c]]
                        if c in sequence.parents else real_parents(c))
    monkeypatch.setattr(module, "_commit_files", lambda c: sequence.files.get(c)
                        or real_files(c))
    monkeypatch.setattr(reader, "resolve_head_commit", lambda *, repository_root: top)
    monkeypatch.setattr(reader, "is_ancestor", is_ancestor)
    monkeypatch.setattr(g, "LEDGER_PATH", _MemoryFile(blob_at(top, ledger)))
    monkeypatch.setattr(g, "CHECKPOINT_PATH", _MemoryFile(blob_at(top, path)))
    monkeypatch.setattr(g, "PHASE_OPENING_DATE", g.SYNTHETIC_PROVENANCE_DATE)
    monkeypatch.setattr(g, "SYNTHETIC_PROVENANCE_DATE", "1999-01-01")
    return sequence


def _sim_failures() -> dict[str, str]:
    """Each test of SIM_TESTS that fails, with the start of its message."""
    module = sys.modules[__name__]
    failures: dict[str, str] = {}
    for name in SIM_TESTS:
        test = getattr(module, name)
        inner = pytest.MonkeyPatch()
        try:
            test(inner) if "monkeypatch" in inspect.signature(test).parameters else test()
        except AssertionError as error:
            failures[name] = str(error)[:200]
        finally:
            inner.undo()
    return failures


def test_the_k_and_r_tests_hold_over_a_ruled_head(monkeypatch) -> None:
    ruled = g.rehearse("all_accept").encode("utf-8")
    sequence = _plant_ruled_sequence(monkeypatch, ruled)
    head = reader.resolve_head_commit(repository_root=g.REPO_ROOT)
    path = g.CHECKPOINT_RELATIVE_PATH
    assert _sim_failures() == {}
    if _blob_at(head, path) == g.render_checkpoint_skeleton().encode("utf-8"):
        # CR46R4-01: HEAD is past L with the record unruled (the decline, 46-08 step 13), so no
        # R can follow and none is planted; test_the_k_and_r_tests_hold_after_a_decline holds it.
        assert SIM_RULING_COMMIT not in sequence.parents
    else:
        # The plant is live: the old K-is-HEAD leg is red over it, and R is the commit it planted.
        assert _record_problems(head) == [f"{path}: not the unruled skeleton at {head}"]
    if SIM_RULING_COMMIT in sequence.parents:
        assert _last_touch(head, path) == SIM_RULING_COMMIT
        monkeypatch.setitem(sequence.files, SIM_RULING_COMMIT, frozenset({path, "x"}))
        crowded = [RULING_FILES_PROBLEM.format(ruling=SIM_RULING_COMMIT[:10])]
        assert _ruling_commit_problems(_freeze_commit_for_test()) == crowded
        monkeypatch.setitem(sequence.files, SIM_RULING_COMMIT, frozenset({path}))
        assert _ruling_commit_problems(_freeze_commit_for_test()) == []
    # CR46R4-01: a later commit past R (tracking and a ledger append) moves nothing either.
    monkeypatch.undo()
    _plant_ruled_sequence(monkeypatch, ruled, later=True)
    assert reader.resolve_head_commit(repository_root=g.REPO_ROOT) == SIM_LATER_COMMIT
    assert _sim_failures() == {}


def test_the_ruled_head_rehearsal_is_load_bearing(monkeypatch) -> None:
    # Planted with the skeleton in place of a ruled record, the old K-is-HEAD leg passes; with
    # the ruled record it is red. Only the ruled plant exposes the trap.
    skeleton = g.render_checkpoint_skeleton().encode("utf-8")
    _plant_ruled_sequence(monkeypatch, skeleton)
    head = reader.resolve_head_commit(repository_root=g.REPO_ROOT)
    if _blob_at(head, g.CHECKPOINT_RELATIVE_PATH) == skeleton:
        assert _record_problems(head) == []
        monkeypatch.undo()
        sequence = _plant_ruled_sequence(monkeypatch, g.rehearse("all_accept").encode("utf-8"))
        head = reader.resolve_head_commit(repository_root=g.REPO_ROOT)
        if SIM_RULING_COMMIT not in sequence.parents:
            # CR46R4-01: past L with the record unruled no R can follow (the decline legs below).
            assert _blob_at(head, g.CHECKPOINT_RELATIVE_PATH) == skeleton
            return
    assert _record_problems(head) != []


def _declined(monkeypatch) -> tuple[_Sequence, bool]:
    """The decline planted over the real state, and whether it occurred: at or past R the record
    at HEAD is ruled, so no decline commit is planted and only the later commit is."""
    skeleton = g.render_checkpoint_skeleton().encode("utf-8")
    head = reader.resolve_head_commit(repository_root=g.REPO_ROOT)
    unruled = _blob_at(head, g.CHECKPOINT_RELATIVE_PATH) == skeleton
    sequence = _plant_ruled_sequence(
        monkeypatch, g.rehearse("all_accept").encode("utf-8"), after_l=SIM_DECLINE, later=True
    )
    return sequence, unruled


def test_the_k_and_r_tests_hold_after_a_decline(monkeypatch) -> None:
    # CR46R4-01: 46-08 step 13. The developer declines, so there is no R; after L the
    # orchestrator commits 46-08-SUMMARY.md, then tracking, then later work follows. A ruled
    # record is offered to the plant all the same: no R is planted past L, and every K, R and
    # HEAD test holds over the declined HEAD.
    sequence, unruled = _declined(monkeypatch)
    assert _sim_failures() == {}
    if not unruled:
        # At or past R: the record at HEAD is ruled and the decline can no longer occur.
        assert SIM_SUMMARY_COMMIT not in sequence.parents
        return
    head = reader.resolve_head_commit(repository_root=g.REPO_ROOT)
    assert head == SIM_LATER_COMMIT and SIM_RULING_COMMIT not in sequence.parents
    assert sequence.parents[SIM_STATE_COMMIT] == SIM_SUMMARY_COMMIT
    assert _last_touch(head, SIM_SUMMARY_PATH) == SIM_SUMMARY_COMMIT
    assert _ruling_commit_problems(_freeze_commit_for_test()) == []
    assert _freeze_line_problems(_freeze_commit_for_test()) == []


def test_the_decline_rehearsal_is_load_bearing(monkeypatch) -> None:
    # The round-3 rule, R planted whenever the record at HEAD is the skeleton, puts R on the
    # decline's last commit, whose parent is not L: the decline rehearsal is red over it.
    module = sys.modules[__name__]
    monkeypatch.setattr(module, "_r_can_follow", lambda sequence, holder: True)
    sequence, unruled = _declined(monkeypatch)
    if not unruled:
        # At or past R no decline can be planted, so there is nothing for the rule to break.
        assert SIM_SUMMARY_COMMIT not in sequence.parents and _sim_failures() == {}
        return
    failures = _sim_failures()
    name = "test_the_ruling_commit_follows_the_freeze_ledger_commit"
    assert list(failures) == [name]
    assert RULING_PARENT_PROBLEM.format(ruling=SIM_RULING_COMMIT[:10]) in failures[name]
    monkeypatch.undo()
    sequence, unruled = _declined(monkeypatch)
    assert unruled and SIM_RULING_COMMIT not in sequence.parents
    assert _sim_failures() == {}


# ---------------------------------------------------------------------------------------------
# 46-04 Task 2: no answer value starts a run, edits CLAUDE.md or changes the allowlist (SGATE-02,
# D46-03, research Pitfall 9). Every planted value and field below is a synthetic test input.
# ---------------------------------------------------------------------------------------------

FORBIDDEN_VALUE_TOKENS: Final[tuple[str, ...]] = (
    "START",
    "PREPARE",
    "APPEND",
    "CLAUDE",
    "ALLOWLIST",
    "TRANSPORT",
    "AUTHORIZED",
    "APPROVED",
)
# Measured from render_checkpoint_skeleton() and every rehearsed form, then pinned.
RECORD_FIELD_LABELS: Final[frozenset[str]] = frozenset(
    {
        "Free-text notes (verbatim):",
        "Option selected (verbatim):",
        "Options offered, in order:",
        "Options selected (verbatim):",
        "Presented in:",
        "Provenance:",
        "Question as asked:",
    }
)
FIELD_LABEL_RE: Final[re.Pattern[str]] = re.compile(r"\*\*([^*\n]+?:)\*\*")
PARTICULAR_FIELD_RE: Final[re.Pattern[str]] = re.compile(
    r"(?i)target|commit sha|owner|approval|scope:"
)
NO_ACTION_SENTENCE: Final[str] = (
    "No answer starts or prepares a run, edits CLAUDE.md or changes the transport allowlist."
)
NO_ACTION_MISSING: Final[str] = "header: the no-action sentence is missing"


def _field_labels(text: str) -> frozenset[str]:
    return frozenset(FIELD_LABEL_RE.findall(text))


def _action_problems(values, field_labels, header) -> list[str]:
    """Pure: a recorded value carrying a forbidden action token, a record field naming a run
    particular, or a header without the no-action sentence."""
    problems = [
        f"value {value}: carries {token}"
        for value in values
        for token in FORBIDDEN_VALUE_TOKENS
        if token in value
    ]
    problems += [
        f"field {label}: names a run particular"
        for label in sorted(field_labels)
        if PARTICULAR_FIELD_RE.search(label)
    ]
    if NO_ACTION_SENTENCE not in header:
        problems.append(NO_ACTION_MISSING)
    return problems


def _record_forms() -> dict[str, str]:
    forms = {name: g.rehearse(name) for name in g.REHEARSAL_FORM_NAMES}
    return {"skeleton": g.render_checkpoint_skeleton(), **forms}


def test_no_answer_value_starts_a_run() -> None:
    mapped = {value for mapping in g.LABEL_TO_VALUE.values() for value in mapping.values()}
    assert mapped <= g.INTENT_VALUES
    assert "NEXT_RUN_AUTHORIZATION_REQUEST_LATER" in g.INTENT_VALUES
    assert NO_ACTION_SENTENCE in g.HEADER_STATEMENTS
    forms = _record_forms()
    labels = frozenset().union(*(_field_labels(text) for text in forms.values()))
    assert labels == RECORD_FIELD_LABELS
    assert [label for label in labels if PARTICULAR_FIELD_RE.search(label)] == []
    for name, text in forms.items():
        assert _action_problems((), _field_labels(text), g.HEADER_STATEMENTS) == [], name
    assert _action_problems(sorted(g.INTENT_VALUES), labels, g.HEADER_STATEMENTS) == []

    planted_value = ["RUN_STARTED"]
    assert _action_problems(planted_value, labels, g.HEADER_STATEMENTS) == [
        "value RUN_STARTED: carries START"
    ]
    planted_record = forms["all_accept"] + "\n**Target:** TEST INPUT -- not a developer statement\n"
    planted_labels = _field_labels(planted_record)
    assert planted_labels - RECORD_FIELD_LABELS == {"Target:"}
    assert _action_problems((), planted_labels, g.HEADER_STATEMENTS) == [
        "field Target:: names a run particular"
    ]
    header = tuple(text for text in g.HEADER_STATEMENTS if text != NO_ACTION_SENTENCE)
    assert _action_problems((), labels, header) == [NO_ACTION_MISSING]


def test_the_no_action_rule_is_load_bearing(monkeypatch) -> None:
    planted = ["RUN_STARTED"]
    caught = ["value RUN_STARTED: carries START"]
    assert _action_problems(planted, RECORD_FIELD_LABELS, g.HEADER_STATEMENTS) == caught
    monkeypatch.setattr(sys.modules[__name__], "FORBIDDEN_VALUE_TOKENS", ())
    assert _action_problems(planted, RECORD_FIELD_LABELS, g.HEADER_STATEMENTS) == []
    monkeypatch.undo()
    assert _action_problems(planted, RECORD_FIELD_LABELS, g.HEADER_STATEMENTS) == caught
