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
from typing import Final

import demo3_run_request_builder as builder
import demo3_run_request_gate as g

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
