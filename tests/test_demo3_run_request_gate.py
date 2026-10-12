"""D38-13 gate tests (38-05): the eleven questions are pinned character for character, neutral and
within the tool's limits, and the checkpoint grammar stores a typed answer exactly.

Every ruled form below is a synthetic test input on an in-memory text dated 2026-01-01. No test
writes a checkpoint record and none states a developer ruling.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_run_request_gate.py
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Final

import demo3_run_request_builder as builder
import demo3_run_request_gate as g
import demo3_run_request_imports as imports
import pytest
from demo3_schema_checks import STRUCTURAL_PATTERN

from hayes_verify import demo1a_git_reader as reader

SECTION: Final[str] = chr(0xA7)
NOT_RULING_NOW: Final[str] = "Not ruling now"
QUESTIONS_DIGEST: Final[str] = (
    "71b0b29320ad196bdf905fa3827ee336"
    "68aabebc4f2d589e05a9b5118a4f3e4c"
)
TAIL_REQUEST: Final[str] = (
    " No option carries a preference. To state a condition, choose Other and type it; it is "
    "recorded verbatim, and the item stays not ruled."
)
TAIL_FREE: Final[str] = (
    " No option carries a preference. Text typed under Other is recorded verbatim as your "
    "answer to this item."
)
NOT_PRECONDITION: Final[str] = "This item is not a precondition of the run decision."
NO_INSTRUCTION: Final[str] = "It was made without a developer instruction."
OVERRULE: Final[str] = "An instruction typed under Other overrules it and is recorded verbatim."
OLD_OWNER_SENTENCE: Final[str] = "Recorded as a ruling that no owner approval is given."

EXPECTED_ITEM_IDS: Final[tuple[str, ...]] = (
    "REQUEST",
    "TARGET",
    "SHA",
    "OWNER",
    "SCOPE",
    "W1",
    "CARRIED_RESHARD",
    "CARRIED_CODE",
    "CARRIED_CRLF",
    "CARRIED_WARNINGS",
    "CARRIED_REPAIR",
)
EXPECTED_ASK_CALLS: Final[tuple[tuple[str, ...], ...]] = (
    ("REQUEST", "TARGET", "SHA", "OWNER"),
    ("SCOPE", "W1", "CARRIED_RESHARD", "CARRIED_CODE"),
    ("CARRIED_CRLF", "CARRIED_WARNINGS", "CARRIED_REPAIR"),
)
EXPECTED_HEADERS: Final[dict[str, str]] = {
    "REQUEST": "Request",
    "TARGET": "Target",
    "SHA": "Commit SHA",
    "OWNER": "Owner",
    "SCOPE": "Scope draft",
    "W1": "W1 request",
    "CARRIED_RESHARD": "Re-sharding",
    "CARRIED_CODE": "Output code",
    "CARRIED_CRLF": "CRLF stdout",
    "CARRIED_WARNINGS": "Warnings",
    "CARRIED_REPAIR": "Test repair",
}
EXPECTED_TITLES: Final[dict[str, str]] = {
    "REQUEST": "Whether a new run authorization is requested, and for which run",
    "TARGET": "The repository a requested run would target",
    "SHA": "The commit a requested run would pin",
    "OWNER": "The owner-approval statement",
    "SCOPE": "Whether the draft Scope amendment's wording is adopted",
    "W1": "Whether the W1 request is sent to EMS",
    "CARRIED_RESHARD": "The 3600 s re-sharding threshold",
    "CARRIED_CODE": "Reuse of OUTPUT_UNDER_PROTECTED_TREE for a not-local output",
    "CARRIED_CRLF": "The stdout test admitting one final carriage return",
    "CARRIED_WARNINGS": "The Warnings of 37-REVIEW.md carried as disclosed debt",
    "CARRIED_REPAIR": "The Phase 37 test file repaired at phase close",
}
_REPO: Final[str] = "https://github.com/oscarmackjr-twg/RiskMVP"
_SHA: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
EXPECTED_QUESTIONS: Final[dict[str, str]] = {
    "REQUEST": (
        "REQUEST (D38-01): Is a new run authorization to be requested, and for which candidate "
        "run? Run A is the run as things stand: 21 of 21 controls refused with "
        "EMS_NOT_APPLICABLE_RULE_ABSENT; live_reachable 0 of 21. Run B is conditional on an EMS "
        "answer to the W1 request and is not requestable as a run until EMS publishes its rule; "
        "its outcome is not known, and the pre-registered live_reachable count stays 0 of 21 "
        "until EMS answers. Neither run can start in v5.0: no live entry exists for the demo3 "
        "layer. No answer here starts a run, edits CLAUDE.md, changes the transport allowlist "
        "or sends the W1 request. "
        f"38-REVIEW-PACKET.md {SECTION} REQUEST sets the two runs side by side." + TAIL_REQUEST
    ),
    "TARGET": (
        "TARGET (D38-05): Which repository would a requested run target? The proposal is "
        f"{_REPO}, copied from the CLAUDE.md v4.1 Scope amendment and the v4.1 consumption "
        "record. No agent has looked it up, resolved it, contacted it or verified it. The built "
        "transport paths of List A are pinned to oscarmackjr-twg/RiskMVP; another repository is "
        "not served by List A. Another repository typed under Other is recorded verbatim and "
        f"unverified. 38-REVIEW-PACKET.md {SECTION} TARGET shows the sources." + TAIL_FREE
    ),
    "SHA": (
        "SHA (D38-06): Which commit would a requested run pin? The proposal is "
        f"{_SHA}, the only commit with a committed record behind it. It was pinned on "
        "2026-09-27, and no agent has checked whether it is still the commit you would want. "
        "A different 40-hex SHA typed under Other is recorded verbatim and unverified. "
        f"38-REVIEW-PACKET.md {SECTION} SHA shows the sources." + TAIL_FREE
    ),
    "OWNER": (
        "OWNER (D38-07): Do you give an owner-approval statement for the target of a requested "
        "run? The v4.1 approval was for one run, is consumed and cannot be reused, and no draft "
        "holds words of approval before you give them. A statement typed under Other is "
        "recorded verbatim; code binds it into the draft's owner slot inside the ruling record "
        f"only. 38-REVIEW-PACKET.md {SECTION} OWNER shows the slot." + TAIL_FREE
    ),
    "SCOPE": (
        "SCOPE (D38-13): Is the wording of the draft CLAUDE.md Scope amendment adopted? The "
        "draft is headed AGENT DRAFT -- NOT ADOPTED. No answer applies it to CLAUDE.md; "
        "applying an adopted amendment belongs to a later milestone's opening. To adopt it with "
        "edits, type the edits or the edited wording under Other. "
        f"38-REVIEW-PACKET.md {SECTION} SCOPE shows the full draft." + TAIL_FREE
    ),
    "W1": (
        "W1 (D38-13): Will the W1 request, docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json, be "
        "sent to EMS? It is recorded as NOT_TRANSMITTED. Sending is your own act; no agent "
        f"sends anything. {NOT_PRECONDITION} A recipient or a condition typed under Other is "
        f"recorded verbatim. 38-REVIEW-PACKET.md {SECTION} W1 shows the request." + TAIL_FREE
    ),
    "CARRIED_RESHARD": (
        "CARRIED_RESHARD (D38-14): Does the open item on the 3600 s re-sharding threshold stand "
        "as it is? All three suite shards were over the threshold at the Phase 37 close, and "
        "re-sharding has been an open developer decision since Phase 34. "
        f"{NOT_PRECONDITION} {OVERRULE} "
        f"38-REVIEW-PACKET.md {SECTION} CARRIED_RESHARD quotes the source." + TAIL_FREE
    ),
    "CARRIED_CODE": (
        "CARRIED_CODE (D38-14): Does the orchestrator's decision in gap plan 37-10 stand, to "
        "reuse the refusal code OUTPUT_UNDER_PROTECTED_TREE for an output location that is not "
        f"local? {NO_INSTRUCTION} {NOT_PRECONDITION} {OVERRULE} "
        f"38-REVIEW-PACKET.md {SECTION} CARRIED_CODE quotes the source." + TAIL_FREE
    ),
    "CARRIED_CRLF": (
        "CARRIED_CRLF (D38-14): Does the orchestrator's decision in plan 37-07 stand, that the "
        "stdout test admits the one carriage return of a final CRLF on Windows and the launcher "
        f"is unchanged? {NO_INSTRUCTION} {NOT_PRECONDITION} {OVERRULE} "
        f"38-REVIEW-PACKET.md {SECTION} CARRIED_CRLF quotes the source." + TAIL_FREE
    ),
    "CARRIED_WARNINGS": (
        "CARRIED_WARNINGS (D38-14): Does the orchestrator's decision stand, to leave the "
        "Warnings of 37-REVIEW.md out of the Phase 37 gap plan and carry them as disclosed "
        "debt? Eight were carried, CR37-W1 to CR37-W8. Plan 38-01 tightened the rule CR37-W7 "
        "describes, at commit a20fab42f4, so this question names only the seven others: "
        "CR37-W1, CR37-W2, CR37-W3, CR37-W4, CR37-W5, CR37-W6 and CR37-W8. "
        f"{NO_INSTRUCTION} {NOT_PRECONDITION} {OVERRULE} "
        f"38-REVIEW-PACKET.md {SECTION} CARRIED_WARNINGS quotes the source." + TAIL_FREE
    ),
    "CARRIED_REPAIR": (
        "CARRIED_REPAIR (D38-14): Does the orchestrator's decision stand, to repair a Phase 37 "
        "test file at phase close, commit 5436f413a3, by renaming two with-targets so that the "
        f"v4.1 consumption-record sweep passes? {NO_INSTRUCTION} {NOT_PRECONDITION} "
        f"{OVERRULE} 38-REVIEW-PACKET.md {SECTION} CARRIED_REPAIR quotes the source." + TAIL_FREE
    ),
}
EXPECTED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    "REQUEST": ("Run A", "Run B", "Neither run", NOT_RULING_NOW),
    "TARGET": ("Confirm the proposal", NOT_RULING_NOW),
    "SHA": ("Confirm the proposal", NOT_RULING_NOW),
    "OWNER": ("Decline to give approval", NOT_RULING_NOW),
    "SCOPE": ("Adopt as drafted", "Do not adopt now", NOT_RULING_NOW),
    "W1": ("I will send it", "Do not send", NOT_RULING_NOW),
    "CARRIED_RESHARD": ("Let stand", NOT_RULING_NOW),
    "CARRIED_CODE": ("Let stand", NOT_RULING_NOW),
    "CARRIED_CRLF": ("Let stand", NOT_RULING_NOW),
    "CARRIED_WARNINGS": ("Let stand", NOT_RULING_NOW),
    "CARRIED_REPAIR": ("Let stand", NOT_RULING_NOW),
}
EXPECTED_DESCRIPTIONS: Final[dict[str, dict[str, str]]] = {
    "REQUEST": {
        "Run A": (
            "Recorded as a decision to request a new authorization for Run A. "
            "No run follows from it in v5.0."
        ),
        "Run B": (
            "Recorded as a decision to request a new authorization for Run B, which is not "
            "requestable as a run until EMS answers W1. No run follows from it in v5.0."
        ),
        "Neither run": (
            "Recorded as a ruling that no new authorization is requested. It opens no gap plan."
        ),
        NOT_RULING_NOW: "REQUEST is recorded as NOT_RULED and listed open.",
    },
    "TARGET": {
        "Confirm the proposal": (
            "The proposed repository is recorded as confirmed by you. "
            "It stays unverified by any agent."
        ),
        NOT_RULING_NOW: "TARGET is recorded as NOT_RULED and listed open.",
    },
    "SHA": {
        "Confirm the proposal": (
            "The proposed commit is recorded as confirmed by you. "
            "It stays unverified by any agent."
        ),
        NOT_RULING_NOW: "SHA is recorded as NOT_RULED and listed open.",
    },
    "OWNER": {
        "Decline to give approval": (
            "Recorded as a ruling that you give no owner approval. "
            "The draft's owner slot stays unbound."
        ),
        NOT_RULING_NOW: "OWNER is recorded as NOT_RULED and listed open.",
    },
    "SCOPE": {
        "Adopt as drafted": (
            "The draft's wording is recorded as adopted as drafted. "
            "CLAUDE.md is not edited in v5.0."
        ),
        "Do not adopt now": "The draft's wording is recorded as not adopted.",
        NOT_RULING_NOW: "SCOPE is recorded as NOT_RULED and listed open.",
    },
    "W1": {
        "I will send it": (
            "Recorded as your decision to send the W1 request yourself, with no recipient named. "
            "No agent sends it."
        ),
        "Do not send": (
            "Recorded as your decision not to send the W1 request now. It stays NOT_TRANSMITTED."
        ),
        NOT_RULING_NOW: "W1 is recorded as NOT_RULED and listed open.",
    },
    **{
        item: {
            "Let stand": f"{item} is recorded as let stand.",
            NOT_RULING_NOW: f"{item} is recorded as NOT_RULED and listed open.",
        }
        for item in (
            "CARRIED_RESHARD",
            "CARRIED_CODE",
            "CARRIED_CRLF",
            "CARRIED_WARNINGS",
            "CARRIED_REPAIR",
        )
    },
}
EXPECTED_VALUES: Final[dict[str, dict[str, str]]] = {
    "REQUEST": {
        "Run A": "REQUEST_RUN_A",
        "Run B": "REQUEST_RUN_B",
        "Neither run": "REQUEST_NEITHER",
        NOT_RULING_NOW: "NOT_RULED",
    },
    "TARGET": {"Confirm the proposal": "PROPOSAL_CONFIRMED", NOT_RULING_NOW: "NOT_RULED"},
    "SHA": {"Confirm the proposal": "PROPOSAL_CONFIRMED", NOT_RULING_NOW: "NOT_RULED"},
    "OWNER": {"Decline to give approval": "APPROVAL_DECLINED", NOT_RULING_NOW: "NOT_RULED"},
    "SCOPE": {
        "Adopt as drafted": "DRAFT_ADOPTED_AS_DRAFTED",
        "Do not adopt now": "DRAFT_NOT_ADOPTED",
        NOT_RULING_NOW: "NOT_RULED",
    },
    "W1": {
        "I will send it": "DEVELOPER_WILL_SEND",
        "Do not send": "NOT_SENT",
        NOT_RULING_NOW: "NOT_RULED",
    },
    **{
        item: {"Let stand": "LET_STAND", NOT_RULING_NOW: "NOT_RULED"}
        for item in (
            "CARRIED_RESHARD",
            "CARRIED_CODE",
            "CARRIED_CRLF",
            "CARRIED_WARNINGS",
            "CARRIED_REPAIR",
        )
    },
}
REMAINING_WARNINGS: Final[tuple[str, ...]] = (
    "CR37-W1",
    "CR37-W2",
    "CR37-W3",
    "CR37-W4",
    "CR37-W5",
    "CR37-W6",
    "CR37-W8",
)


def _all_texts() -> list[str]:
    texts = list(g.QUESTIONS.values())
    for item in g.ITEM_IDS:
        texts += list(g.OFFERED_OPTIONS[item])
        texts += list(g.OPTION_DESCRIPTIONS[item].values())
    return texts


def test_questions_are_pinned_neutral_and_within_tool_limits() -> None:
    assert g.ITEM_IDS == EXPECTED_ITEM_IDS and len(g.ITEM_IDS) == 11
    assert g.ASK_CALLS == EXPECTED_ASK_CALLS
    assert [len(call) for call in g.ASK_CALLS] == [4, 4, 3]
    assert [item for call in g.ASK_CALLS for item in call] == list(g.ITEM_IDS)
    assert g.ITEM_HEADERS == EXPECTED_HEADERS
    assert g.ITEM_TITLES == EXPECTED_TITLES
    assert g.QUESTIONS == EXPECTED_QUESTIONS
    assert _pin_mismatches(g.QUESTIONS) == []
    assert g.OFFERED_OPTIONS == EXPECTED_OPTIONS
    assert g.OPTION_DESCRIPTIONS == EXPECTED_DESCRIPTIONS
    for item in g.ITEM_IDS:
        assert len(g.ITEM_HEADERS[item]) <= 12, item
        labels = g.OFFERED_OPTIONS[item]
        assert 2 <= len(labels) <= 4 and labels[-1] == NOT_RULING_NOW, item
        assert len(set(labels)) == len(labels), item
        assert set(g.OPTION_DESCRIPTIONS[item]) == set(labels), item
        assert g.QUESTIONS[item].startswith(f"{item} ("), item
        tail = TAIL_REQUEST if item == "REQUEST" else TAIL_FREE
        assert g.QUESTIONS[item].endswith(tail), item
    assert len(g.OFFERED_OPTIONS["REQUEST"]) == 4
    for text in _all_texts():
        assert "(Recommended)" not in text, text
        assert g.PREFERENCE_RE.search(text) is None, text
        assert g.AGENT_CONCLUSION_PATTERN.search(text) is None, text
        # Added by orchestrator instruction after the stop on the OWNER description: no pinned
        # text carries an authorizing term of the request builder.
        assert builder.authorizing_text_problems(text) == [], text
    # Planted control: the sentence the pinned description replaced is reported by that scan.
    assert builder.authorizing_text_problems(OLD_OWNER_SENTENCE) == [
        "term present: approval is given"
    ]
    blob = json.dumps(
        [g.ITEM_IDS, g.ITEM_HEADERS, g.QUESTIONS, g.OFFERED_OPTIONS, g.OPTION_DESCRIPTIONS],
        sort_keys=True,
        separators=(",", ":"),
    )
    assert hashlib.sha256(blob.encode("utf-8")).hexdigest() == QUESTIONS_DIGEST


def test_the_questions_carry_figures_read_from_the_request_record() -> None:
    with builder.REQUEST_PATH.open("rb") as handle:
        request = json.load(handle)
    runs = {run["run_id"]: run for run in request["candidate_runs"]}
    proposal = request["target_proposal"]
    w1 = request["w1_request"]
    assert runs["RUN_A"]["expected_outcome"] in g.QUESTIONS["REQUEST"]
    assert str(runs["RUN_B"]["pre_registered_live_reachable_count"]) in g.QUESTIONS["REQUEST"]
    assert proposal["repository"] in g.QUESTIONS["TARGET"]
    owner_name = f"{proposal['repository_owner']}/{proposal['repository_name']}"
    assert owner_name in g.QUESTIONS["TARGET"]
    assert proposal["commit"] in g.QUESTIONS["SHA"]
    assert proposal["pinned_on"] in g.QUESTIONS["SHA"]
    assert w1["path"] in g.QUESTIONS["W1"]
    assert w1["transmission_status"] in g.QUESTIONS["W1"]
    assert request["authorization_status"] == "NO_RUN_AUTHORIZED"


def test_the_warnings_question_names_exactly_what_remains_carried() -> None:
    question = g.QUESTIONS["CARRIED_WARNINGS"]
    for warning in REMAINING_WARNINGS:
        assert warning in question, warning
    assert g.CR37_W7_FIX_COMMIT[:10] in question
    assert question.count("CR37-W7") == 1
    assert "Plan 38-01 tightened the rule CR37-W7 describes, at commit" in question
    review = (
        g.REPO_ROOT / ".planning" / "phases" / "37-fixture-end-to-end-package" / "37-REVIEW.md"
    ).read_text(encoding="utf-8")
    assert len(re.findall(r"^### CR37-W", review, flags=re.MULTILINE)) == 8
    commit = g.CR37_W7_FIX_COMMIT
    head = reader.resolve_head_commit(repository_root=g.REPO_ROOT)
    assert reader.is_ancestor(commit, head, repository_root=g.REPO_ROOT)
    parents = reader.read_commit(commit, repository_root=g.REPO_ROOT)["parents"]
    assert len(parents) == 1
    changed = reader.diff_tree_blobs(parents[0], commit, repository_root=g.REPO_ROOT)
    assert "tests/demo3_fixture_run_comparison_builder.py" in changed


LABEL_PROMISE_WORDS: Final[tuple[str, ...]] = (
    "other",
    "type",
    "edit",
    "specify",
    "enter",
    "write",
    "adopt with edits",
)


def _promise_problems(options: dict[str, tuple[str, ...]]) -> list[str]:
    return [
        f"{item}: {label}"
        for item, labels in options.items()
        for label in labels
        if any(word in label.lower() for word in LABEL_PROMISE_WORDS)
    ]


def _pin_mismatches(questions: dict[str, str]) -> list[str]:
    return [item for item in EXPECTED_ITEM_IDS if questions[item] != EXPECTED_QUESTIONS[item]]


def test_no_option_label_promises_typed_text() -> None:
    assert _promise_problems(g.OFFERED_OPTIONS) == []
    for item in g.ITEM_IDS:
        assert "Adopt with edits" not in g.OFFERED_OPTIONS[item], item


def test_label_promise_rule_is_load_bearing(monkeypatch) -> None:
    planted = {**g.OFFERED_OPTIONS, "SCOPE": ("Adopt with edits", "Do not adopt now", "x")}
    assert _promise_problems(planted) == ["SCOPE: Adopt with edits"]
    monkeypatch.setattr(sys.modules[__name__], "LABEL_PROMISE_WORDS", ())
    assert _promise_problems(planted) == []
    monkeypatch.undo()
    assert _promise_problems(planted) == ["SCOPE: Adopt with edits"]


def test_question_pin_is_load_bearing(monkeypatch) -> None:
    planted = dict(g.QUESTIONS)
    planted["OWNER"] = planted["OWNER"].replace("approval before", "consent before")
    assert planted["OWNER"] != g.QUESTIONS["OWNER"]
    assert _pin_mismatches(g.QUESTIONS) == []
    assert _pin_mismatches(planted) == ["OWNER"]
    monkeypatch.setattr(sys.modules[__name__], "EXPECTED_QUESTIONS", dict(planted))
    assert _pin_mismatches(planted) == []
    monkeypatch.undo()
    assert _pin_mismatches(planted) == ["OWNER"]


def test_only_w1_and_the_carried_items_are_marked_not_a_run_precondition() -> None:
    marked = {item for item in g.ITEM_IDS if NOT_PRECONDITION in g.QUESTIONS[item]}
    assert marked == set(g.NOT_PRECONDITION_ITEMS)
    assert set(g.NOT_PRECONDITION_ITEMS) == {
        "W1",
        "CARRIED_RESHARD",
        "CARRIED_CODE",
        "CARRIED_CRLF",
        "CARRIED_WARNINGS",
        "CARRIED_REPAIR",
    }
    with_instruction = {item for item in g.ITEM_IDS if NO_INSTRUCTION in g.QUESTIONS[item]}
    assert with_instruction == {
        "CARRIED_CODE",
        "CARRIED_CRLF",
        "CARRIED_WARNINGS",
        "CARRIED_REPAIR",
    }


def test_every_offered_label_maps_to_a_ruled_value() -> None:
    assert g.LABEL_TO_VALUE == EXPECTED_VALUES
    for item in g.ITEM_IDS:
        assert set(g.LABEL_TO_VALUE[item]) == set(g.OFFERED_OPTIONS[item]), item
        assert g.LABEL_TO_VALUE[item][NOT_RULING_NOW] == "NOT_RULED", item
        assert "FREE_TEXT_RECORDED" not in g.LABEL_TO_VALUE[item].values(), item
    assert g.FREE_TEXT_ITEMS == tuple(item for item in EXPECTED_ITEM_IDS if item != "REQUEST")


# ---------------------------------------------------------------------------------------------
# The checkpoint grammar (Task 2). Every ruled form is a synthetic input on an in-memory text.
# ---------------------------------------------------------------------------------------------

TEST_INPUT: Final[str] = "TEST INPUT -- not a developer statement"
ASKED_ON: Final[str] = "2026-01-01"
OPTION_LABEL: Final[str] = "**Option selected (verbatim):** "
NOTES_LABEL: Final[str] = "**Free-text notes (verbatim):** "


def _skeleton() -> str:
    return g.render_checkpoint_skeleton()


def _applied(item: str, label: str, typed: str | None = None) -> str:
    return g.apply_answers(_skeleton(), {item: (label, typed)}, asked_on=ASKED_ON)


def _has_unescaped_quote(encoded: str) -> bool:
    index = 0
    while index < len(encoded):
        if encoded[index] == "\\":
            index += 2
            continue
        if encoded[index] == '"':
            return True
        index += 1
    return False


def _encoding_problems(text: str) -> list[str]:
    encoded = g.encode_notes(text)
    problems: list[str] = []
    if g.decode_notes(encoded) != text:
        problems.append("round trip differs")
    if "\n" in encoded or "\r" in encoded or "\t" in encoded:
        problems.append("a raw line break or tab")
    if _has_unescaped_quote(encoded):
        problems.append("an unescaped double quote")
    if re.match(STRUCTURAL_PATTERN, encoded) is None:
        problems.append("outside STRUCTURAL_PATTERN")
    return problems


def _option_values(item: str) -> set[str]:
    return set(g.LABEL_TO_VALUE[item].values()) - {"NOT_RULED"}


def _other_maps_onto_option(text: str, item: str) -> bool:
    return g.ruled_value(text, item) in _option_values(item)


def _planted_texts() -> list[str]:
    with builder.REQUEST_PATH.open("rb") as handle:
        proposal = json.load(handle)["target_proposal"]
    return [
        '"',
        "\\",
        "a\\n" + chr(10) + "b",
        "a" + chr(9) + "b",
        "a" + chr(13) + "b",
        " lead and trail ",
        "none",
        "NOT REPRESENTABLE",
        proposal["repository"],
        proposal["commit"],
        TEST_INPUT + ' with an inner "quoted" phrase',
    ]


def test_notes_encoding_round_trips_quote_and_backslash() -> None:
    for text in _planted_texts():
        assert _encoding_problems(text) == [], text
        assert g.decode_notes(g.encode_notes(text)) == text, text
    assert g.NOTES_ENCODING == "BACKSLASH_ESCAPED_V1"


def test_notes_quote_escape_is_load_bearing(monkeypatch) -> None:
    text = TEST_INPUT + ' "quoted" \\ back'
    assert _encoding_problems(text) == []
    unescaped = {k: v for k, v in g._ENCODE_ESCAPES.items() if k != '"'}
    monkeypatch.setattr(g, "_ENCODE_ESCAPES", unescaped)
    assert "an unescaped double quote" in _encoding_problems(text)
    monkeypatch.undo()
    assert _encoding_problems(text) == []


def test_unrepresentable_text_is_refused_never_edited() -> None:
    with pytest.raises(g.NotesNotRepresentableError):
        g.encode_notes("")
    for code in (0, 0x1B, 0x7F, 0x85, 0x2028, 0x2029):
        with pytest.raises(g.NotesNotRepresentableError) as caught:
            g.encode_notes("a" + chr(code) + "b")
        assert f"U+{code:04X}" in str(caught.value), code
    assert issubclass(g.NotesNotRepresentableError, ValueError)
    for bad in ("a\\qb", "abc\\", "\\"):
        with pytest.raises(ValueError):
            g.decode_notes(bad)


def test_a_free_text_answer_is_a_recorded_answer_except_on_request() -> None:
    typed = TEST_INPUT + ' with "a quote" and a \\ backslash'
    owner = _applied("OWNER", "Other", typed)
    assert g.selection_kind(owner, "OWNER") == "OTHER_FREE_TEXT"
    assert g.ruled_value(owner, "OWNER") == "FREE_TEXT_RECORDED"
    assert g.decoded_notes(owner, "OWNER") == typed
    assert g.asked_item_problems(owner) == []
    request = _applied("REQUEST", "Other", typed)
    assert g.selection_kind(request, "REQUEST") == "OTHER_NOT_RULED"
    assert g.ruled_value(request, "REQUEST") == "NOT_RULED"
    assert g.decoded_notes(request, "REQUEST") == typed
    assert g.asked_item_problems(request) == []
    for item in g.ITEM_IDS:
        text = _applied(item, "Other", typed)
        assert not _other_maps_onto_option(text, item), item
    assert g.selection_kind(_skeleton(), "OWNER") == "NOT_ASKED"


def test_free_text_never_maps_onto_an_option_is_load_bearing(monkeypatch) -> None:
    text = _applied("OWNER", "Other", TEST_INPUT)
    assert _other_maps_onto_option(text, "OWNER") is False
    monkeypatch.setattr(g, "FREE_TEXT_RECORDED", "APPROVAL_DECLINED")
    assert _other_maps_onto_option(text, "OWNER") is True
    monkeypatch.undo()
    assert _other_maps_onto_option(text, "OWNER") is False


def _refused(answers: dict, text: str | None = None, asked_on: str = ASKED_ON, **keywords) -> None:
    base = _skeleton() if text is None else text
    before = base
    with pytest.raises(g.AnswerRefusedError):
        g.apply_answers(base, answers, asked_on=asked_on, **keywords)
    assert base == before


def test_apply_answers_refuses_what_was_not_given() -> None:
    skeleton = _skeleton()
    ruled = _applied("OWNER", NOT_RULING_NOW)
    cases = (
        ("unknown item", {"NOPE": (NOT_RULING_NOW, None)}, skeleton, ASKED_ON),
        ("already ruled", {"OWNER": ("Decline to give approval", None)}, ruled, ASKED_ON),
        ("unoffered label", {"OWNER": ("Maybe", None)}, skeleton, ASKED_ON),
        ("other without text", {"OWNER": ("Other", None)}, skeleton, ASKED_ON),
        ("other blank text", {"OWNER": ("Other", "   ")}, skeleton, ASKED_ON),
        ("text beside label", {"CARRIED_CODE": ("Let stand", TEST_INPUT)}, skeleton, ASKED_ON),
        ("short date", {"OWNER": (NOT_RULING_NOW, None)}, skeleton, "2026-1-1"),
        ("no date", {"OWNER": (NOT_RULING_NOW, None)}, skeleton, "not-a-date"),
        ("month 13", {"OWNER": (NOT_RULING_NOW, None)}, skeleton, "2026-13-01"),
        ("control char", {"OWNER": ("Other", "a" + chr(1))}, skeleton, ASKED_ON),
        (
            "one bad item voids the set",
            {"TARGET": (NOT_RULING_NOW, None), "OWNER": ("Maybe", None)},
            skeleton,
            ASKED_ON,
        ),
    )
    for label, answers, text, date in cases:
        _refused(answers, text, date)
        assert label
    assert g.checkpoint_state(skeleton) == "NOT_PERFORMED"
    assert g.asked_item_problems(skeleton) == []
    assert g.checkpoint_state(ruled) == "PERFORMED"


def test_ruled_item_is_never_overwritten_is_load_bearing(monkeypatch) -> None:
    ruled = _applied("OWNER", NOT_RULING_NOW)
    answers = {"OWNER": ("Decline to give approval", None)}
    _refused(answers, ruled)
    monkeypatch.setattr(g, "_is_unruled", lambda body: True)
    overwritten = g.apply_answers(ruled, answers, asked_on=ASKED_ON)
    assert overwritten != ruled
    monkeypatch.undo()
    _refused(answers, ruled)


def test_a_not_representable_answer_is_recorded_as_such_and_stays_not_ruled() -> None:
    unsaveable = TEST_INPUT + chr(0x1B)
    text = g.apply_answers(
        _skeleton(),
        {"OWNER": ("Other", unsaveable)},
        asked_on=ASKED_ON,
        not_representable=frozenset({"OWNER"}),
    )
    assert OPTION_LABEL + '"Other"' in text
    assert NOTES_LABEL + "NOT REPRESENTABLE" in text
    assert g.selection_kind(text, "OWNER") == "OTHER_NOT_REPRESENTABLE"
    assert g.ruled_value(text, "OWNER") == "NOT_RULED"
    assert g.asked_item_problems(text) == []
    _refused({"OWNER": ("Other", unsaveable)})
    _refused({"OWNER": ("Other", "plain text")}, not_representable=frozenset({"OWNER"}))


def test_asked_item_check_fires_on_an_altered_question_or_label() -> None:
    clean = _applied("OWNER", NOT_RULING_NOW)
    assert g.asked_item_problems(clean) == []
    altered = clean.replace("OWNER (D38-07)", "OWNER (D38-08)")
    assert altered != clean
    assert "OWNER: recorded question does not match QUESTIONS" in g.asked_item_problems(altered)
    options = "`Decline to give approval`; `Not ruling now`"
    assert options in clean
    for changed in ("`Decline to give approval`", "`Not ruling now`; `Decline to give approval`"):
        text = clean.replace(options, changed)
        problems = g.asked_item_problems(text)
        assert "OWNER: recorded options do not match OFFERED_OPTIONS" in problems


def test_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other() -> None:
    clean = _applied("CARRIED_CODE", "Let stand")
    chosen = OPTION_LABEL + '"Let stand"'
    assert chosen in clean and g.asked_item_problems(clean) == []
    unoffered = clean.replace(chosen, OPTION_LABEL + '"Maybe"')
    problems = g.asked_item_problems(unoffered)
    assert "CARRIED_CODE: selection 'Maybe' is not offered or Other" in problems
    bare_other = clean.replace(chosen, OPTION_LABEL + '"Other"')
    problems = g.asked_item_problems(bare_other)
    assert "CARRIED_CODE: selection 'Other' without free-text notes" in problems
    quoted = clean.replace(NOTES_LABEL + "none", NOTES_LABEL + '"x"')
    assert "CARRIED_CODE: quoted notes beside an offered label" in g.asked_item_problems(quoted)
    lines = clean.split("\n")
    kept = [line for line in lines if not line.startswith("**Provenance:**")]
    assert len(kept) == len(lines) - 1
    assert g.asked_item_problems("\n".join(kept)) != []


def _insert_before_ruling_heading(text: str, item: str, extra: list[str]) -> str:
    lines = text.split("\n")
    heading = f"## {item} {g.EM_DASH} {g.ITEM_TITLES[item]}"
    start = lines.index(heading)
    ruling = next(i for i in range(start, len(lines)) if lines[i] == "### Developer Ruling")
    return "\n".join(lines[:ruling] + extra + lines[ruling:])


def _insert_in_header(text: str, extra: list[str]) -> str:
    lines = text.split("\n")
    return "\n".join(lines[:1] + extra + lines[1:])


def test_a_ruling_line_outside_its_ruling_body_is_reported() -> None:
    skeleton = _skeleton()
    ruling_line = OPTION_LABEL + '"Let stand"'
    header_problem = "record: ruling line outside every item's ruling body"
    item_problem = "CARRIED_CODE: ruling line outside its ruling body"
    checked = 0
    for prefix in ("", "  ", "> ", "- ", chr(9), chr(0xA0)):
        for shape in (ruling_line, ruling_line.upper(), ruling_line.lower()):
            line = prefix + shape
            header = _insert_in_header(skeleton, [line])
            assert g.asked_item_problems(header) == [header_problem], repr(line)
            assert g.checkpoint_state(header) == "PERFORMED", repr(line)
            inside = _insert_before_ruling_heading(skeleton, "CARRIED_CODE", [line])
            assert g.asked_item_problems(inside) == [item_problem], repr(line)
            assert g.checkpoint_state(inside) == "PERFORMED", repr(line)
            checked += 1
    assert checked == 18
    mention = "See " + OPTION_LABEL + "for the grammar."
    assert g.asked_item_problems(_insert_in_header(skeleton, [mention])) == []
    assert g.checkpoint_state(_insert_in_header(skeleton, [mention])) == "NOT_PERFORMED"


def test_a_ruled_but_unparseable_body_is_reported_never_read_as_unruled() -> None:
    skeleton = _skeleton()
    option = OPTION_LABEL + '"Let stand"'
    notes = NOTES_LABEL + "none"
    provenance = (
        "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on "
        f"{ASKED_ON}; not relayed through any subagent."
    )
    bodies = {
        "two lines": [option, notes],
        "four lines": [option, notes, provenance, "extra line"],
        "out of order": [notes, option, provenance],
        "inner quote": [option, NOTES_LABEL + '"a "b" c"', provenance],
    }
    heading = f"## CARRIED_CODE {g.EM_DASH} {g.ITEM_TITLES['CARRIED_CODE']}"
    for label, body in bodies.items():
        lines = skeleton.split("\n")
        start = lines.index(heading)
        found = (i for i in range(start, len(lines)) if lines[i] == g.NOT_YET_RULED_SENTINEL)
        sentinel = next(found)
        text = "\n".join(lines[:sentinel] + body + lines[sentinel + 1 :])
        assert g.asked_item_problems(text) != [], label
        assert g.checkpoint_state(text) == "PERFORMED", label


# ---------------------------------------------------------------------------------------------
# The skeleton record (38-06)
# ---------------------------------------------------------------------------------------------


def _committed_record() -> str:
    return g.CHECKPOINT_PATH.read_bytes().decode("utf-8")


def test_checkpoint_record_is_the_skeleton_or_a_ruled_form_of_it() -> None:
    text = _committed_record()
    assert g.record_problems(text) == []
    skeleton = g.render_checkpoint_skeleton()
    assert g.record_problems(skeleton) == []
    header = g.checkpoint_header(skeleton)
    assert g.record_problems(skeleton.replace(header, header + " extra")) != []
    assert g.record_problems(skeleton.replace("\n", "\r\n")) != []
    asked = g.QUESTIONS["OWNER"]
    blank = "**Question as asked:** NOT YET ASKED"
    planted = skeleton.replace(blank, f"**Question as asked:** {asked}", 1)
    assert planted != skeleton and g.record_problems(planted) != []


def test_checkpoint_record_states_it_is_never_auto_approvable() -> None:
    assert len(g.HEADER_STATEMENTS) == 17 and len(set(g.HEADER_STATEMENTS)) == 17
    skeleton_header = g.checkpoint_header(g.render_checkpoint_skeleton())
    committed_header = g.checkpoint_header(_committed_record())
    for statement in g.HEADER_STATEMENTS:
        assert statement in skeleton_header, statement
        assert statement in committed_header, statement
    modes = ("workflow.auto_advance", "workflow._auto_chain_active")
    for mode in (*modes, "workflow.human_verify_mode"):
        assert f"`{mode}`" in committed_header, mode


def test_checkpoint_state_is_not_performed_until_a_ruling_exists() -> None:
    skeleton = g.render_checkpoint_skeleton()
    assert g.checkpoint_state(skeleton) == "NOT_PERFORMED"
    assert all(value is None for value in g.ruled_selection(skeleton).values())
    assert all(g.asked_question(skeleton, item) is None for item in g.ITEM_IDS)
    ruled = _applied("OWNER", NOT_RULING_NOW)
    assert g.checkpoint_state(ruled) == "PERFORMED"
    blank = "**Question as asked:** NOT YET ASKED"
    asked = skeleton.replace(blank, f"**Question as asked:** {g.QUESTIONS['REQUEST']}", 1)
    assert g.asked_item_problems(asked) != []
    no_body = asked.replace("\n" + g.NOT_YET_RULED_SENTINEL + "\n", "\n", 1)
    assert no_body != asked
    assert g.asked_item_problems(no_body) != []
    assert g.checkpoint_state(no_body) == "PERFORMED"


def _ruled_forms() -> dict[str, str]:
    skeleton = g.render_checkpoint_skeleton()
    first = {item: (g.OFFERED_OPTIONS[item][0], None) for item in g.ITEM_IDS}
    messy = TEST_INPUT + ' with "a quote", a ' + chr(92) + ' backslash' + chr(10) + "and a line"
    return {
        "all eleven answered": g.apply_answers(skeleton, first, asked_on=ASKED_ON),
        "REQUEST alone": g.apply_answers(skeleton, {"REQUEST": ("Run A", None)}, asked_on=ASKED_ON),
        "OWNER free text": g.apply_answers(
            skeleton, {"OWNER": ("Other", messy)}, asked_on=ASKED_ON
        ),
        "SHA not representable": g.apply_answers(
            skeleton,
            {"SHA": ("Other", TEST_INPUT + chr(0x1B))},
            asked_on=ASKED_ON,
            not_representable=frozenset({"SHA"}),
        ),
    }


def test_every_committed_record_check_holds_over_a_ruled_variant() -> None:
    skeleton = g.render_checkpoint_skeleton()
    forms = _ruled_forms()
    assert len(forms) == 4
    for label, form in forms.items():
        assert form != skeleton, label
        assert g.record_problems(form) == [], label
        assert g.checkpoint_header(form) == g.checkpoint_header(skeleton), label
        assert g.checkpoint_state(form) == "PERFORMED", label
    assert g.ruled_selection(forms["all eleven answered"])["TARGET"] == "Confirm the proposal"
    assert g.ruled_selection(forms["REQUEST alone"])["TARGET"] is None
    assert g.selection_kind(forms["SHA not representable"], "SHA") == "OTHER_NOT_REPRESENTABLE"


def test_the_skeleton_writer_refuses_to_overwrite_a_ruling(tmp_path: Path) -> None:
    target = tmp_path / "record.md"
    g.write_skeleton(path=target)
    assert target.read_bytes() == g.render_checkpoint_skeleton().encode("utf-8")
    g.write_skeleton(path=target)
    assert target.read_bytes() == g.render_checkpoint_skeleton().encode("utf-8")
    ruled = _applied("OWNER", NOT_RULING_NOW).encode("utf-8")
    target.write_bytes(ruled)
    with pytest.raises(g.RulingPresentError):
        g.write_skeleton(path=target)
    assert target.read_bytes() == ruled
    target.write_bytes(b"not a record at all\n")
    with pytest.raises(g.RulingPresentError):
        g.write_skeleton(path=target)


def test_agent_authored_text_carries_no_preference() -> None:
    skeleton = g.render_checkpoint_skeleton()
    authored = g.agent_authored_checkpoint_text(skeleton)
    assert g.NOT_YET_RULED_SENTINEL not in authored.split(chr(10))
    assert "### Developer Ruling" not in authored.split(chr(10))
    assert g.AGENT_CONCLUSION_PATTERN.search(authored) is None
    assert g.PREFERENCE_RE.search(authored) is None
    assert "(Recommended)" not in skeleton
    marker = "Never auto-approvable."
    planted = skeleton.replace(marker, "This should be read. " + marker)
    assert planted != skeleton
    assert g.AGENT_CONCLUSION_PATTERN.search(g.agent_authored_checkpoint_text(planted))


def test_the_gate_module_imports_no_network_capable_module(tmp_path: Path) -> None:
    module = Path(g.__file__).resolve()
    assert imports.import_problems(module, repository_root=g.REPO_ROOT, strict=False) == []
    strict = imports.import_problems(module, repository_root=g.REPO_ROOT, strict=True)
    assert strict
    for problem in strict:
        name, _, rest = problem.partition(": process-capable import ")
        assert rest in imports.PROCESS_HEADS, problem
        assert name in ("demo1a_git_reader.py", "demo0_git_reader.py"), problem
    assert any(problem.startswith("demo1a_git_reader.py") for problem in strict)
    sibling = tmp_path / "tests" / "planted_sibling.py"
    sibling.parent.mkdir()
    sibling.write_bytes(b"import urllib.request\n")
    reached = imports.import_problems(sibling, repository_root=tmp_path, strict=False)
    assert reached == ["planted_sibling.py: network-capable import urllib"]


def test_the_ruling_overwrite_refusal_is_load_bearing(tmp_path: Path, monkeypatch) -> None:
    target = tmp_path / "record.md"
    ruled = _applied("OWNER", NOT_RULING_NOW).encode("utf-8")
    target.write_bytes(ruled)
    with pytest.raises(g.RulingPresentError):
        g.write_skeleton(path=target)
    monkeypatch.setattr(g, "checkpoint_state", lambda text: "NOT_PERFORMED")
    g.write_skeleton(path=target)
    assert target.read_bytes() == g.render_checkpoint_skeleton().encode("utf-8")
    monkeypatch.undo()
    target.write_bytes(ruled)
    with pytest.raises(g.RulingPresentError):
        g.write_skeleton(path=target)
    assert target.read_bytes() == ruled


def test_the_performed_state_reading_is_load_bearing(monkeypatch) -> None:
    ruled = _applied("OWNER", NOT_RULING_NOW)
    assert g.checkpoint_state(ruled) == "PERFORMED"
    sentinel_bodies = {item: g.NOT_YET_RULED_SENTINEL for item in g.ITEM_IDS}
    monkeypatch.setattr(g, "_item_bodies", lambda text: sentinel_bodies)
    assert g.checkpoint_state(ruled) == "NOT_PERFORMED"
    monkeypatch.undo()
    assert g.checkpoint_state(ruled) == "PERFORMED"


# ---------------------------------------------------------------------------------------------
# Pre-gate review-fix round (CR38-W4): a damaged record is MALFORMED, never PERFORMED
# ---------------------------------------------------------------------------------------------


def _damaged_forms() -> dict[str, str]:
    skeleton = _skeleton()
    lines = skeleton.split("\n")
    headings = [g._heading_line(item) for item in g.ITEM_IDS]
    cut = lines.index(headings[3])
    twice = lines.index(headings[2])
    duplicated = lines[: twice + 1] + [headings[2]] + lines[twice + 1 :]
    ruled = _applied("OWNER", NOT_RULING_NOW).split("\n")
    ruled_cut = ruled[: ruled.index(headings[3]) + 4]
    return {
        "empty text": "",
        "cut after the third item": "\n".join(lines[:cut]),
        "duplicated item heading": "\n".join(duplicated),
        "ruled record cut mid-item": "\n".join(ruled_cut),
    }


def test_a_damaged_record_reads_malformed_never_performed() -> None:
    for label, form in _damaged_forms().items():
        assert g.checkpoint_state(form) == "MALFORMED", label
        assert g.record_problems(form) != [], label
        assert g.MALFORMED_PROBLEM in g.record_problems(form), label
    assert g.MALFORMED == "MALFORMED"
    assert g.checkpoint_state(_skeleton()) == "NOT_PERFORMED"
    assert g.checkpoint_state(_applied("OWNER", NOT_RULING_NOW)) == "PERFORMED"
    assert g.MALFORMED_PROBLEM not in g.record_problems(_skeleton())
    assert g.MALFORMED_PROBLEM not in g.record_problems(_applied("OWNER", NOT_RULING_NOW))


# ---------------------------------------------------------------------------------------------
# Pre-gate review-fix round (CR38-W5): asked_on is a full YYYY-MM-DD and a real calendar date
# ---------------------------------------------------------------------------------------------


def test_apply_answers_refuses_a_malformed_or_impossible_date_before_rendering() -> None:
    skeleton = _skeleton()
    answers = {"OWNER": (NOT_RULING_NOW, None)}
    for bad in ("2026-10-12" + chr(10), chr(10) + "2026-10-12", " 2026-10-12", "2026-02-31"):
        _refused(answers, skeleton, bad)
    for bad in ("2026-04-31", "2025-02-29", "2026-00-10", "0000-01-01"):
        _refused(answers, skeleton, bad)
    for good in ("2026-10-12", "2024-02-29"):
        text = g.apply_answers(skeleton, answers, asked_on=good)
        assert f"on {good}; not relayed" in text, good
        assert g.record_problems(text) == [], good
