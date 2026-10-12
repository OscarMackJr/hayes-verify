"""D38-13 gate helper (38-05): the eleven pinned items, their questions, labels and ruled values,
and the checkpoint grammar with a quote-safe encoding for typed answers.

Not a test file. It states and presumes no answer to any item. The questions are fixed here,
verbatim, so nothing can be reworded at ask time; the figures a question carries are read from the
committed request record when the module is imported. Nothing here is a developer ruling: a ruling
exists only in a checkpoint record written by the orchestrator, and this module writes no record.

Sibling of `demo3_criteria_gate.py` (Phase 36). It imports nothing of that module's items,
questions, options, paths or parsers; the parser below is a copy bound to this module's items.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import demo3_run_request_gate as g; print(g.ITEM_IDS)"
"""

from __future__ import annotations

import datetime
import hashlib
import json
import re
from pathlib import Path
from typing import Final

import demo3_design_gate as g34
import demo3_run_request_builder as builder
import demo3_run_request_draft as draft_module

from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    RULING_SECTION_HEADING_PATTERN,
)

REPO_ROOT: Final[Path] = builder.REPO_ROOT
_PHASE_NAME: Final[str] = "38-closing-gate-run-request-blocking-ruling"
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / _PHASE_NAME
PACKET_PATH: Final[Path] = PHASE_DIR / "38-REVIEW-PACKET.md"
CHECKPOINT_PATH: Final[Path] = PHASE_DIR / "38-CHECKPOINT-RUN-REQUEST-GATE.md"
PACKET_RELATIVE_PATH: Final[str] = f".planning/phases/{_PHASE_NAME}/38-REVIEW-PACKET.md"
CHECKPOINT_RELATIVE_PATH: Final[str] = (
    f".planning/phases/{_PHASE_NAME}/38-CHECKPOINT-RUN-REQUEST-GATE.md"
)
REQUEST_PATH: Final[Path] = builder.REQUEST_PATH

SECTION: Final[str] = chr(0xA7)
EM_DASH: Final[str] = chr(0x2014)
NOT_RULING_NOW: Final[str] = "Not ruling now"
OTHER_LABEL: Final[str] = "Other"

# The commit that tightened the rule CR37-W7 describes (plan 38-01), as 38-01-SUMMARY.md records it.
CR37_W7_FIX_COMMIT: Final[str] = "a20fab42f41f9c2e47c26690ba0f03828361bbc0"

ITEM_IDS: Final[tuple[str, ...]] = (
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
ASK_CALLS: Final[tuple[tuple[str, ...], ...]] = (
    ("REQUEST", "TARGET", "SHA", "OWNER"),
    ("SCOPE", "W1", "CARRIED_RESHARD", "CARRIED_CODE"),
    ("CARRIED_CRLF", "CARRIED_WARNINGS", "CARRIED_REPAIR"),
)
FREE_TEXT_ITEMS: Final[tuple[str, ...]] = tuple(item for item in ITEM_IDS if item != "REQUEST")
CARRIED_ITEMS: Final[tuple[str, ...]] = tuple(i for i in ITEM_IDS if i.startswith("CARRIED_"))
NOT_PRECONDITION_ITEMS: Final[tuple[str, ...]] = ("W1", *CARRIED_ITEMS)

ITEM_HEADERS: Final[dict[str, str]] = {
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

ITEM_TITLES: Final[dict[str, str]] = {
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

_OVERRULE: Final[str] = (
    "An instruction typed under Other overrules it and is recorded verbatim. "
)

# Ruled values.
FREE_TEXT_RECORDED: Final[str] = "FREE_TEXT_RECORDED"
NOT_RULED: Final[str] = "NOT_RULED"

OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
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

LABEL_TO_VALUE: Final[dict[str, dict[str, str]]] = {
    "REQUEST": {
        "Run A": "REQUEST_RUN_A",
        "Run B": "REQUEST_RUN_B",
        "Neither run": "REQUEST_NEITHER",
        NOT_RULING_NOW: NOT_RULED,
    },
    "TARGET": {"Confirm the proposal": "PROPOSAL_CONFIRMED", NOT_RULING_NOW: NOT_RULED},
    "SHA": {"Confirm the proposal": "PROPOSAL_CONFIRMED", NOT_RULING_NOW: NOT_RULED},
    "OWNER": {"Decline to give approval": "APPROVAL_DECLINED", NOT_RULING_NOW: NOT_RULED},
    "SCOPE": {
        "Adopt as drafted": "DRAFT_ADOPTED_AS_DRAFTED",
        "Do not adopt now": "DRAFT_NOT_ADOPTED",
        NOT_RULING_NOW: NOT_RULED,
    },
    "W1": {
        "I will send it": "DEVELOPER_WILL_SEND",
        "Do not send": "NOT_SENT",
        NOT_RULING_NOW: NOT_RULED,
    },
    **{item: {"Let stand": "LET_STAND", NOT_RULING_NOW: NOT_RULED} for item in CARRIED_ITEMS},
}

_NOT_RULING_DESCRIPTION: Final[str] = "{item} is recorded as NOT_RULED and listed open."
_LET_STAND_DESCRIPTION: Final[str] = "{item} is recorded as let stand."

OPTION_DESCRIPTIONS: Final[dict[str, dict[str, str]]] = {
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
        NOT_RULING_NOW: _NOT_RULING_DESCRIPTION.format(item="REQUEST"),
    },
    "TARGET": {
        "Confirm the proposal": (
            "The proposed repository is recorded as confirmed by you. "
            "It stays unverified by any agent."
        ),
        NOT_RULING_NOW: _NOT_RULING_DESCRIPTION.format(item="TARGET"),
    },
    "SHA": {
        "Confirm the proposal": (
            "The proposed commit is recorded as confirmed by you. "
            "It stays unverified by any agent."
        ),
        NOT_RULING_NOW: _NOT_RULING_DESCRIPTION.format(item="SHA"),
    },
    "OWNER": {
        "Decline to give approval": (
            "Recorded as a ruling that you give no owner approval. "
            "The draft's owner slot stays unbound."
        ),
        NOT_RULING_NOW: _NOT_RULING_DESCRIPTION.format(item="OWNER"),
    },
    "SCOPE": {
        "Adopt as drafted": (
            "The draft's wording is recorded as adopted as drafted. "
            "CLAUDE.md is not edited in v5.0."
        ),
        "Do not adopt now": "The draft's wording is recorded as not adopted.",
        NOT_RULING_NOW: _NOT_RULING_DESCRIPTION.format(item="SCOPE"),
    },
    "W1": {
        "I will send it": (
            "Recorded as your decision to send the W1 request yourself, with no recipient named. "
            "No agent sends it."
        ),
        "Do not send": (
            "Recorded as your decision not to send the W1 request now. It stays NOT_TRANSMITTED."
        ),
        NOT_RULING_NOW: _NOT_RULING_DESCRIPTION.format(item="W1"),
    },
    **{
        item: {
            "Let stand": _LET_STAND_DESCRIPTION.format(item=item),
            NOT_RULING_NOW: _NOT_RULING_DESCRIPTION.format(item=item),
        }
        for item in CARRIED_ITEMS
    },
}

PREFERENCE_RE: Final[re.Pattern[str]] = g34.PREFERENCE_RE
AGENT_CONCLUSION_PATTERN: Final[re.Pattern[str]] = g34.AGENT_CONCLUSION_PATTERN


# ---------------------------------------------------------------------------------------------
# The questions, pinned
# ---------------------------------------------------------------------------------------------


def load_request(path: Path = REQUEST_PATH) -> dict:
    """The committed run authorization request record."""
    return json.loads(path.read_bytes())


def _build_questions(request: dict) -> dict[str, str]:
    runs = {run["run_id"]: run for run in request["candidate_runs"]}
    run_a, run_b = runs["RUN_A"], runs["RUN_B"]
    proposal = request["target_proposal"]
    w1 = request["w1_request"]
    owner_name = f"{proposal['repository_owner']}/{proposal['repository_name']}"
    packet = f"38-REVIEW-PACKET.md {SECTION}"
    shared = f"{NOT_PRECONDITION} "
    questions = {
        "REQUEST": (
            "REQUEST (D38-01): Is a new run authorization to be requested, and for which "
            f"candidate run? Run A is the run as things stand: {run_a['expected_outcome']} "
            "Run B is conditional on an EMS answer to the W1 request and is not requestable as "
            "a run until EMS publishes its rule; its outcome is not known, and the "
            "pre-registered live_reachable count stays "
            f"{run_b['pre_registered_live_reachable_count']} of {run_b['control_total']} until "
            "EMS answers. Neither run can start in v5.0: no live entry exists for the demo3 "
            "layer. No answer here starts a run, edits CLAUDE.md, changes the transport "
            "allowlist or sends the W1 request. "
            f"{packet} REQUEST sets the two runs side by side."
        )
        + TAIL_REQUEST,
        "TARGET": (
            "TARGET (D38-05): Which repository would a requested run target? The proposal is "
            f"{proposal['repository']}, copied from the CLAUDE.md v4.1 Scope amendment and the "
            "v4.1 consumption record. No agent has looked it up, resolved it, contacted it or "
            "verified it. The built transport paths of List A are pinned to "
            f"{owner_name}; another repository is not served by List A. Another repository "
            "typed under Other is recorded verbatim and unverified. "
            f"{packet} TARGET shows the sources."
        )
        + TAIL_FREE,
        "SHA": (
            "SHA (D38-06): Which commit would a requested run pin? The proposal is "
            f"{proposal['commit']}, the only commit with a committed record behind it. It was "
            f"pinned on {proposal['pinned_on']}, and no agent has checked whether it is still "
            "the commit you would want. A different 40-hex SHA typed under Other is recorded "
            f"verbatim and unverified. {packet} SHA shows the sources."
        )
        + TAIL_FREE,
        "OWNER": (
            "OWNER (D38-07): Do you give an owner-approval statement for the target of a "
            "requested run? The v4.1 approval was for one run, is consumed and cannot be "
            "reused, and no draft holds words of approval before you give them. A statement "
            "typed under Other is recorded verbatim; code binds it into the draft's owner "
            f"slot inside the ruling record only. {packet} OWNER shows the slot."
        )
        + TAIL_FREE,
        "SCOPE": (
            "SCOPE (D38-13): Is the wording of the draft CLAUDE.md Scope amendment adopted? "
            "The draft is headed AGENT DRAFT -- NOT ADOPTED. No answer applies it to "
            "CLAUDE.md; applying an adopted amendment belongs to a later milestone's opening. "
            "To adopt it with edits, type the edits or the edited wording under Other. "
            f"{packet} SCOPE shows the full draft."
        )
        + TAIL_FREE,
        "W1": (
            f"W1 (D38-13): Will the W1 request, {w1['path']}, be sent to EMS? It is recorded "
            f"as {w1['transmission_status']}. Sending is your own act; no agent sends "
            f"anything. {shared}A recipient or a condition typed under Other is recorded "
            f"verbatim. {packet} W1 shows the request."
        )
        + TAIL_FREE,
        "CARRIED_RESHARD": (
            "CARRIED_RESHARD (D38-14): Does the open item on the 3600 s re-sharding threshold "
            "stand as it is? All three suite shards were over the threshold at the Phase 37 "
            "close, and re-sharding has been an open developer decision since Phase 34. "
            f"{shared}{_OVERRULE}"
            f"{packet} CARRIED_RESHARD quotes the source."
        )
        + TAIL_FREE,
        "CARRIED_CODE": (
            "CARRIED_CODE (D38-14): Does the orchestrator's decision in gap plan 37-10 stand, "
            "to reuse the refusal code OUTPUT_UNDER_PROTECTED_TREE for an output location that "
            f"is not local? {NO_INSTRUCTION} {shared}{_OVERRULE}"
            f"{packet} CARRIED_CODE quotes the source."
        )
        + TAIL_FREE,
        "CARRIED_CRLF": (
            "CARRIED_CRLF (D38-14): Does the orchestrator's decision in plan 37-07 stand, that "
            "the stdout test admits the one carriage return of a final CRLF on Windows and the "
            f"launcher is unchanged? {NO_INSTRUCTION} {shared}{_OVERRULE}"
            f"{packet} CARRIED_CRLF quotes the source."
        )
        + TAIL_FREE,
        "CARRIED_WARNINGS": (
            "CARRIED_WARNINGS (D38-14): Does the orchestrator's decision stand, to leave the "
            "Warnings of 37-REVIEW.md out of the Phase 37 gap plan and carry them as disclosed "
            "debt? Eight were carried, CR37-W1 to CR37-W8. Plan 38-01 tightened the rule "
            f"CR37-W7 describes, at commit {CR37_W7_FIX_COMMIT[:10]}, so this question names "
            "only the seven others: CR37-W1, CR37-W2, CR37-W3, CR37-W4, CR37-W5, CR37-W6 and "
            f"CR37-W8. {NO_INSTRUCTION} {shared}{_OVERRULE}"
            f"{packet} CARRIED_WARNINGS quotes the source."
        )
        + TAIL_FREE,
        "CARRIED_REPAIR": (
            "CARRIED_REPAIR (D38-14): Does the orchestrator's decision stand, to repair a "
            "Phase 37 test file at phase close, commit 5436f413a3, by renaming two "
            "with-targets so that the v4.1 consumption-record sweep passes? "
            f"{NO_INSTRUCTION} {shared}{_OVERRULE}"
            f"{packet} CARRIED_REPAIR quotes the source."
        )
        + TAIL_FREE,
    }
    return questions


QUESTIONS: Final[dict[str, str]] = _build_questions(load_request())


# ---------------------------------------------------------------------------------------------
# The notes encoding (BACKSLASH_ESCAPED_V1)
# ---------------------------------------------------------------------------------------------

NOTES_ENCODING: Final[str] = "BACKSLASH_ESCAPED_V1"
NOT_REPRESENTABLE: Final[str] = "NOT REPRESENTABLE"
_NEVER_REPRESENTABLE: Final[frozenset[int]] = frozenset({0x7F, 0x85, 0x2028, 0x2029})
_ENCODE_ESCAPES: Final[dict[str, str]] = {
    "\\": "\\\\",
    '"': '\\"',
    "\n": "\\n",
    "\r": "\\r",
    "\t": "\\t",
}
_DECODE_ESCAPES: Final[dict[str, str]] = {
    "\\": "\\",
    '"': '"',
    "n": "\n",
    "r": "\r",
    "t": "\t",
    "s": " ",
}


class NotesNotRepresentableError(ValueError):
    """Typed text that the one-line escaped form cannot hold (never edited, never dropped)."""


def encode_notes(text: str) -> str:
    """The escaped body of a typed answer, without its outer double quotes (this module's change 1).

    Backslash, double quote, line feed, carriage return and tab are escaped, and a space that is
    the first or the last character becomes `\\s`. Empty text, any other character below U+0020,
    U+007F, U+0085, U+2028 and U+2029 raise `NotesNotRepresentableError` naming the code point."""
    if text == "":
        raise NotesNotRepresentableError("empty text is not representable")
    last = len(text) - 1
    out: list[str] = []
    for index, char in enumerate(text):
        code = ord(char)
        if char in _ENCODE_ESCAPES:
            out.append(_ENCODE_ESCAPES[char])
        elif code < 0x20 or code in _NEVER_REPRESENTABLE:
            raise NotesNotRepresentableError(f"U+{code:04X} at index {index} is not representable")
        elif char.isspace() and char != " " and index in (0, last):
            # A non-ASCII edge space would be stored raw and the pinned notes pattern refuses it,
            # after the ruling commit; refuse it here instead (CR38R2-C1). Never trimmed.
            raise NotesNotRepresentableError(
                f"U+{code:04X} at index {index} is edge whitespace and is not representable"
            )
        elif char == " " and index in (0, last):
            out.append("\\s")
        else:
            out.append(char)
    return "".join(out)


def decode_notes(encoded: str) -> str:
    """The exact inverse of `encode_notes`; an unknown escape or a lone trailing backslash raises
    `ValueError`."""
    out: list[str] = []
    index = 0
    while index < len(encoded):
        char = encoded[index]
        if char != "\\":
            out.append(char)
            index += 1
            continue
        if index + 1 >= len(encoded):
            raise ValueError("trailing lone backslash in notes")
        escape = encoded[index + 1]
        if escape not in _DECODE_ESCAPES:
            raise ValueError(f"unknown escape \\{escape} in notes")
        out.append(_DECODE_ESCAPES[escape])
        index += 2
    return "".join(out)


# ---------------------------------------------------------------------------------------------
# The checkpoint grammar
# ---------------------------------------------------------------------------------------------

_OPTION_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r'^\*\*Option selected \(verbatim\):\*\* "(.+)"$', re.MULTILINE
)
# Change 2: escaped quotes are allowed inside; the third alternative is NOT REPRESENTABLE.
_NOTES_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r'^\*\*Free-text notes \(verbatim\):\*\* ("(?:[^"\\]|\\.)*"|none|NOT REPRESENTABLE)$',
    re.MULTILINE,
)
_PROVENANCE_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Provenance:\*\* .*AskUserQuestion.*$", re.MULTILINE
)
_QUESTION_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*Question as asked:\*\* (.*)$")
_OPTIONS_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*Options offered, in order:\*\* (.*)$")
_PRESENTED_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*Presented in:\*\*")
_RULING_HEADING_RE: Final[re.Pattern[str]] = re.compile(RULING_SECTION_HEADING_PATTERN)
_NOTES_LABEL: Final[str] = "**Free-text notes (verbatim):** "
# A ruling line holds one of these labels with no letter before it; a mention after a word is not.
_RULING_LINE_PREFIXES: Final[tuple[str, ...]] = (
    "**Option selected (verbatim):**",
    "**Free-text notes (verbatim):**",
    "**Provenance:**",
)
_HEADER_RULING_PROBLEM: Final[str] = "record: ruling line outside every item's ruling body"
_NOT_YET_ASKED: Final[str] = "NOT YET ASKED"
SYNTHETIC_PROVENANCE_DATE: Final[str] = "2026-01-01"
_DATE_RE: Final[re.Pattern[str]] = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")

MALFORMED: Final[str] = "MALFORMED"
MALFORMED_PROBLEM: Final[str] = (
    "record: item headings are not exactly the pinned items, each once (state MALFORMED)"
)

NOT_ASKED: Final[str] = "NOT_ASKED"
ASKED_UNANSWERED: Final[str] = "ASKED_UNANSWERED"
OFFERED_OPTION: Final[str] = "OFFERED_OPTION"
KIND_NOT_RULING_NOW: Final[str] = "NOT_RULING_NOW"
OTHER_FREE_TEXT: Final[str] = "OTHER_FREE_TEXT"
OTHER_NOT_RULED: Final[str] = "OTHER_NOT_RULED"
OTHER_NOT_REPRESENTABLE: Final[str] = "OTHER_NOT_REPRESENTABLE"


def _expected_options_line(item: str) -> str:
    return "; ".join(f"`{label}`" for label in OFFERED_OPTIONS[item])


def _normalise(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def agent_authored_checkpoint_text(text: str) -> str:
    """The agent-authored parts of a record: the header, each item heading and each
    `Presented in` line. Question and option lines and every ruling section are dropped."""
    lines = _normalise(text).split("\n")
    kept: list[str] = []
    in_ruling = False
    seen_item = False
    for line in lines:
        if line.startswith("## "):
            in_ruling = False
            seen_item = True
            kept.append(line)
            continue
        if _RULING_HEADING_RE.match(line):
            in_ruling = True
            continue
        if in_ruling:
            continue
        if not seen_item or _PRESENTED_LINE_RE.match(line):
            kept.append(line)
    return "\n".join(kept)


def checkpoint_header(text: str) -> str:
    """Everything before the first `## ` item heading."""
    lines = _normalise(text).split("\n")
    end = next((i for i, line in enumerate(lines) if line.startswith("## ")), len(lines))
    return "\n".join(lines[:end])


def _heading_line(item: str) -> str:
    """The one line that is `item`'s heading: the whole line, character for character."""
    return f"## {item} {EM_DASH} {ITEM_TITLES[item]}"


def _heading_starts(lines: list[str]) -> dict[str, list[int]]:
    """Every recognised item heading, by item: the line indexes at which it occurs."""
    by_line = {_heading_line(item): item for item in ITEM_IDS}
    starts: dict[str, list[int]] = {}
    for index, line in enumerate(lines):
        item = by_line.get(line)
        if item is not None:
            starts.setdefault(item, []).append(index)
    return starts


def _heading_problem(lines: list[str], item: str) -> str | None:
    """A problem when the recognised heading of `item` occurs zero times or more than once."""
    if len(_heading_starts(lines).get(item, [])) != 1:
        return f"{item}: item heading is duplicated or missing"
    return None


def _item_blocks(lines: list[str]) -> dict[str, tuple[int, int]]:
    """Each item that has exactly one recognised heading: its block runs to the next recognised
    heading of any item (a duplicated heading ends the block before it), or to the end."""
    starts = _heading_starts(lines)
    every = sorted(index for indexes in starts.values() for index in indexes)
    blocks: dict[str, tuple[int, int]] = {}
    for item, indexes in starts.items():
        if len(indexes) != 1:
            continue
        start = indexes[0]
        blocks[item] = (start, next((i for i in every if i > start), len(lines)))
    return blocks


def _ruling_body(lines: list[str], block: tuple[int, int]) -> str | None:
    """Every line after the ruling heading to the end of the block."""
    start, end = block
    ruling_start = next((i for i in range(start, end) if _RULING_HEADING_RE.match(lines[i])), None)
    if ruling_start is None:
        return None
    return "\n".join(lines[ruling_start + 1 : end]).strip("\n")


def _body_lines(body: str) -> list[str]:
    return [line for line in body.split("\n") if line.strip()]


def _ruling_body_problem(item: str, body: str) -> str | None:
    """A problem for a ruled body (one that is not the sentinel): its first non-blank line is not
    the option line, or it is not exactly the option line, a notes line and a provenance line.
    Change 5: the notes line must also match the escaped-form pattern."""
    found = _body_lines(body)
    if not found or _OPTION_LINE_RE.match(found[0]) is None:
        return f"{item}: ruling body is neither the sentinel nor exactly one option line"
    if (
        len(found) != 3
        or not found[1].startswith(_NOTES_LABEL)
        or _NOTES_LINE_RE.match(found[1]) is None
        or _PROVENANCE_LINE_RE.match(found[2]) is None
    ):
        return f"{item}: ruling body carries a line outside its three-line grammar"
    return None


def _item_bodies(text: str) -> dict[str, str]:
    lines = _normalise(text).split("\n")
    bodies: dict[str, str] = {}
    for item, block in _item_blocks(lines).items():
        body = _ruling_body(lines, block)
        if body is not None:
            bodies[item] = body
    return bodies


def _item_line(text: str, item: str, pattern: re.Pattern[str]) -> str | None:
    lines = _normalise(text).split("\n")
    block = _item_blocks(lines).get(item)
    if block is None:
        return None
    for line in lines[block[0] : block[1]]:
        match = pattern.match(line)
        if match:
            return match.group(1)
    return None


def asked_question(text: str, item: str) -> str | None:
    """The item's recorded question, or None while it still reads NOT YET ASKED."""
    question = _item_line(text, item, _QUESTION_LINE_RE)
    if question is None or question.strip() == _NOT_YET_ASKED:
        return None
    return question


def offered_labels(text: str, item: str) -> tuple[str, ...] | None:
    line = _item_line(text, item, _OPTIONS_LINE_RE)
    if line is None or line.strip() == _NOT_YET_ASKED:
        return None
    return tuple(part.strip().strip("`") for part in line.split(";"))


def ruled_selection(text: str) -> dict[str, str | None]:
    """Each item's verbatim selected label: the label of the ruling body's first non-blank line
    when that line is an option line, else None. A later line never changes it."""
    bodies = _item_bodies(text)
    selected: dict[str, str | None] = {}
    for item in ITEM_IDS:
        body = bodies.get(item)
        if body is None or body.strip() == NOT_YET_RULED_SENTINEL:
            selected[item] = None
            continue
        found = _body_lines(body)
        match = _OPTION_LINE_RE.match(found[0]) if found else None
        selected[item] = match.group(1) if match else None
    return selected


def _notes_token(text: str, item: str) -> str | None:
    """The raw right-hand side of the item's one notes line (quoted body, `none` or
    `NOT REPRESENTABLE`), or None when the item is unruled or holds not exactly one such line."""
    body = _item_bodies(text).get(item)
    if body is None or body.strip() == NOT_YET_RULED_SENTINEL:
        return None
    found = _NOTES_LINE_RE.findall(body)
    return found[0] if len(found) == 1 else None


def free_text_notes(text: str, item: str) -> str | None:
    """Change 3: the escaped body between the quotes; None for `none` and `NOT REPRESENTABLE`."""
    token = _notes_token(text, item)
    if token is None or token in ("none", NOT_REPRESENTABLE):
        return None
    return token[1:-1]


def decoded_notes(text: str, item: str) -> str | None:
    """The typed text, exactly as given, or None (also None when the escaped body is refused)."""
    escaped = free_text_notes(text, item)
    if escaped is None:
        return None
    try:
        return decode_notes(escaped)
    except ValueError:
        return None


def selection_kind(text: str, item: str) -> str:
    """Change 4: one of the seven selection kinds. An unoffered label is not an answer and reads
    ASKED_UNANSWERED (asked_item_problems reports it)."""
    selected = ruled_selection(text).get(item)
    asked = asked_question(text, item) is not None
    if selected is None:
        return ASKED_UNANSWERED if asked else NOT_ASKED
    if selected == OTHER_LABEL:
        if _notes_token(text, item) == NOT_REPRESENTABLE:
            return OTHER_NOT_REPRESENTABLE
        typed = decoded_notes(text, item)
        if item in FREE_TEXT_ITEMS and typed is not None and typed.strip():
            return OTHER_FREE_TEXT
        return OTHER_NOT_RULED
    if selected == NOT_RULING_NOW:
        return KIND_NOT_RULING_NOW
    if selected in OFFERED_OPTIONS[item]:
        return OFFERED_OPTION
    return ASKED_UNANSWERED


def ruled_value(text: str, item: str) -> str:
    """Change 4: the offered label's value only for OFFERED_OPTION; FREE_TEXT_RECORDED only for
    OTHER_FREE_TEXT; NOT_RULED otherwise. Typed text is never mapped onto an option."""
    kind = selection_kind(text, item)
    if kind == OFFERED_OPTION:
        return LABEL_TO_VALUE[item][ruled_selection(text)[item]]
    if kind == OTHER_FREE_TEXT:
        return FREE_TEXT_RECORDED
    return NOT_RULED


def _is_ruling_line(line: str) -> bool:
    """True when the lower-cased line holds one of the three ruling labels, lower-cased, with no
    letter before its first occurrence, whatever else (space, tab, marker, BOM) precedes it."""
    lowered = line.lower()
    for label in _RULING_LINE_PREFIXES:
        at = lowered.find(label.lower())
        if at >= 0 and not any(char.isalpha() for char in lowered[:at]):
            return True
    return False


def _misplaced_ruling_problems(lines: list[str]) -> list[str]:
    """A ruling line holds an option, notes or provenance label, no letter before it. It is inside
    a ruling body when it lies after its item's ruling heading and before the item's block ends.
    Returns, in this order, one record-level problem when a ruling line lies in no item's block
    (the header, or a region after a duplicated heading), then one problem per item, in ITEM_IDS
    order, whose block holds a ruling line before its ruling heading (or holds one and has no
    ruling heading). Reads nothing as a selection."""
    blocks = _item_blocks(lines)
    outside_every_block = False
    misplaced: set[str] = set()
    for index, line in enumerate(lines):
        if not _is_ruling_line(line):
            continue
        owner = next((item for item, (s, e) in blocks.items() if s <= index < e), None)
        if owner is None:
            outside_every_block = True
            continue
        start, end = blocks[owner]
        ruling = next((i for i in range(start, end) if _RULING_HEADING_RE.match(lines[i])), None)
        if ruling is None or index < ruling:
            misplaced.add(owner)
    problems = [_HEADER_RULING_PROBLEM] if outside_every_block else []
    problems.extend(
        f"{item}: ruling line outside its ruling body" for item in ITEM_IDS if item in misplaced
    )
    return problems


def _notes_problems(text: str, item: str, selected: str) -> list[str]:
    """Change 5: the notes rules the inherited grammar lacked."""
    problems: list[str] = []
    token = _notes_token(text, item)
    if token is None:
        return problems
    if token == NOT_REPRESENTABLE:
        if selected != OTHER_LABEL:
            problems.append(f"{item}: NOT REPRESENTABLE beside a selection other than Other")
        return problems
    if token != "none":
        try:
            decode_notes(token[1:-1])
        except ValueError as error:
            problems.append(f"{item}: notes body is refused by decode_notes ({error})")
    if selected in OFFERED_OPTIONS[item] and token != "none":
        problems.append(f"{item}: quoted notes beside an offered label")
    if selected == OTHER_LABEL and not (decoded_notes(text, item) or "").strip():
        problems.append(f"{item}: selection 'Other' without free-text notes")
    return problems


def asked_item_problems(text: str) -> list[str]:
    """An asked item carries its pinned question and options; a selection is one offered label,
    or Other with non-empty notes (or NOT REPRESENTABLE); a ruled item carries the provenance line.
    Holds vacuously on the wholly unasked, wholly unruled skeleton. A body that is not the
    sentinel, a body line outside the three-line grammar, a duplicated or missing item heading and
    a ruling line outside its item's ruling body are each reported."""
    problems: list[str] = []
    selections = ruled_selection(text)
    bodies = _item_bodies(text)
    lines = _normalise(text).split("\n")
    for item in ITEM_IDS:
        heading_problem = _heading_problem(lines, item)
        if heading_problem is not None:
            problems.append(heading_problem)
            continue
        question = asked_question(text, item)
        asked = question is not None
        if asked:
            if question != QUESTIONS[item]:
                problems.append(f"{item}: recorded question does not match QUESTIONS")
            if offered_labels(text, item) != OFFERED_OPTIONS[item]:
                problems.append(f"{item}: recorded options do not match OFFERED_OPTIONS")
        body = bodies.get(item, "")
        if body.strip() == NOT_YET_RULED_SENTINEL:
            continue
        body_problem = _ruling_body_problem(item, body)
        if body_problem is not None:
            problems.append(body_problem)
        selected = selections.get(item)
        if selected is None:
            continue
        if not asked:
            problems.append(f"{item}: ruled but never recorded as asked")
        elif selected not in OFFERED_OPTIONS[item] and selected != OTHER_LABEL:
            problems.append(f"{item}: selection {selected!r} is not offered or Other")
        if body_problem is None:
            problems.extend(_notes_problems(text, item, selected))
        if not _PROVENANCE_LINE_RE.search(bodies.get(item, "")):
            problems.append(f"{item}: ruled without an AskUserQuestion provenance line")
    problems.extend(_misplaced_ruling_problems(lines))
    return problems


def checkpoint_state(text: str) -> str:
    """MALFORMED when the item headings are not exactly ITEM_IDS, each once (an empty or
    truncated text, a duplicated heading). Else NOT_PERFORMED only when every item has a ruling
    body equal to the sentinel and no ruling line lies outside its item's ruling body, else
    PERFORMED."""
    bodies = _item_bodies(text)
    lines = _normalise(text).split("\n")
    if any(_heading_problem(lines, item) is not None for item in ITEM_IDS):
        return MALFORMED
    unruled = all(
        _heading_problem(lines, item) is None
        and bodies.get(item, "").strip() == NOT_YET_RULED_SENTINEL
        for item in ITEM_IDS
    ) and not _misplaced_ruling_problems(lines)
    return "NOT_PERFORMED" if unruled else "PERFORMED"


def write_lf(path: Path, text: str) -> None:
    """Write `text` as LF-only UTF-8 bytes (S6)."""
    path.write_bytes(text.encode("utf-8"))


# ---------------------------------------------------------------------------------------------
# apply_answers (change 6): replaces Phase 36's ruled_variant
# ---------------------------------------------------------------------------------------------


class AnswerRefusedError(ValueError):
    """An answer set that cannot be applied; nothing is returned or written."""


def _ruled_body(selected: str, notes_line: str, asked_on: str) -> str:
    return "\n".join(
        [
            f'**Option selected (verbatim):** "{selected}"',
            f"{_NOTES_LABEL}{notes_line}",
            (
                "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main "
                f"session on {asked_on}; not relayed through any subagent."
            ),
        ]
    )


def _is_unruled(body: str | None) -> bool:
    """True only for a ruling body equal to the sentinel; the guard against overwriting a ruling."""
    return body is not None and body.strip() == NOT_YET_RULED_SENTINEL


def _check_date(asked_on: str) -> None:
    if not isinstance(asked_on, str) or _DATE_RE.fullmatch(asked_on) is None:
        raise AnswerRefusedError("asked_on is not shaped YYYY-MM-DD")
    try:
        datetime.date.fromisoformat(asked_on)
    except ValueError as error:
        raise AnswerRefusedError("asked_on is not a calendar date") from error


def _notes_line_for(
    item: str, label: str, typed: str | None, flagged: bool
) -> str:  # the right-hand side of the notes line
    if label == OTHER_LABEL:
        if flagged:
            if typed is not None:
                try:
                    encode_notes(typed)
                except NotesNotRepresentableError:
                    return NOT_REPRESENTABLE
                raise AnswerRefusedError(f"{item}: text flagged not representable is representable")
            return NOT_REPRESENTABLE
        if typed is None or not typed.strip():
            raise AnswerRefusedError(f"{item}: Other without text")
        try:
            return f'"{encode_notes(typed)}"'
        except NotesNotRepresentableError as error:
            raise AnswerRefusedError(f"{item}: {error}") from error
    if flagged:
        raise AnswerRefusedError(f"{item}: NOT REPRESENTABLE beside a label other than Other")
    if label not in OFFERED_OPTIONS[item]:
        raise AnswerRefusedError(f"{item}: label {label!r} is neither offered nor Other")
    if typed is not None:
        raise AnswerRefusedError(f"{item}: text beside the offered label {label!r}")
    return "none"


def apply_answers(
    text: str,
    answers: dict[str, tuple[str, str | None]],
    *,
    asked_on: str,
    not_representable: frozenset[str] = frozenset(),
) -> str:
    """A new text in which each named item's question line, options line and ruling body are
    filled: the label verbatim, typed text through `encode_notes`, the provenance line with
    `asked_on`. Pure; refuses with `AnswerRefusedError` before changing anything, and never
    overwrites an item that is already ruled."""
    _check_date(asked_on)
    lines = _normalise(text).split("\n")
    blocks = _item_blocks(lines)
    bodies = _item_bodies(text)
    if not set(not_representable) <= set(answers):
        raise AnswerRefusedError("not_representable names an item with no answer")
    notes_lines: dict[str, str] = {}
    for item, (label, typed) in answers.items():
        if item not in ITEM_IDS:
            raise AnswerRefusedError(f"unknown item {item!r}")
        if item not in blocks:
            raise AnswerRefusedError(f"{item}: item heading is duplicated or missing")
        body = bodies.get(item)
        if not _is_unruled(body):
            raise AnswerRefusedError(f"{item}: already ruled, or has no ruling section")
        start, end = blocks[item]
        block = lines[start:end]
        if not any(_QUESTION_LINE_RE.match(line) for line in block):
            raise AnswerRefusedError(f"{item}: no question line to fill")
        if not any(_OPTIONS_LINE_RE.match(line) for line in block):
            raise AnswerRefusedError(f"{item}: no options line to fill")
        notes_lines[item] = _notes_line_for(item, label, typed, item in not_representable)
    for item, (start, end) in sorted(blocks.items(), key=lambda pair: -pair[1][0]):
        if item not in answers:
            continue
        out: list[str] = []
        in_ruling = False
        for line in lines[start:end]:
            if _RULING_HEADING_RE.match(line):
                body = _ruled_body(answers[item][0], notes_lines[item], asked_on)
                out += [line, "", body, ""]
                in_ruling = True
                continue
            if in_ruling:
                continue
            if _QUESTION_LINE_RE.match(line):
                line = f"**Question as asked:** {QUESTIONS[item]}"
            elif _OPTIONS_LINE_RE.match(line):
                line = f"**Options offered, in order:** {_expected_options_line(item)}"
            out.append(line)
        lines[start:end] = out
    return "\n".join(lines)


# ---------------------------------------------------------------------------------------------
# The skeleton record (38-06): written by code, unruled
# ---------------------------------------------------------------------------------------------

HEADER_STATEMENTS: Final[tuple[str, ...]] = (
    "This checkpoint has not been performed until a ruling is recorded",
    "Only the orchestrator writes a ruling field, and only verbatim.",
    "Committed alone, before any tracking write.",
    "A partial ruling closes only what it covers.",
    "Never auto-approvable.",
    "It is never auto-approved",
    "`workflow.auto_advance`",
    "`workflow._auto_chain_active`",
    "`workflow.human_verify_mode`",
    "D38-17 or the standing unattended ruling of 2026-09-17: both stop *at* this gate",
    "The ruling is only a decision whether to request a new authorization.",
    (
        "No answer starts a run, edits CLAUDE.md, changes the transport allowlist or sends "
        "the W1 request."
    ),
    "On REQUEST, text typed under Other is recorded verbatim and the item stays not ruled.",
    (
        "On every other item, text typed under Other is recorded verbatim as the "
        "developer's answer and is never mapped onto an offered option."
    ),
    (
        "Typed text is stored on one line in the escaped form BACKSLASH_ESCAPED_V1; text "
        "that cannot be stored is recorded as NOT REPRESENTABLE and is never edited."
    ),
    (
        "An executor that reaches the checkpoint task halts and returns; it does not call "
        "`AskUserQuestion` and it does not write to this file."
    ),
    (
        "If a checkpoint has not been performed, the correct record is that it has not "
        "been performed."
    ),
)


def _file_sha256(path: Path) -> str:
    # D39-05: hash the LF form, so a line-ending-converting checkout does not move the digest.
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def _skeleton_header() -> list[str]:
    s = HEADER_STATEMENTS
    request_sha = _file_sha256(REQUEST_PATH)
    draft_sha = _file_sha256(draft_module.DRAFT_PATH)
    return [
        "# Phase 38 -- GATE-02 Run-Request Blocking Gate Checkpoint Record",
        "",
        (
            "**What this record is (GATE-02).** This is the committed ruling record for Phase "
            "38's blocking checkpoint: the developer's ruling on whether a new run "
            f"authorization is requested, and on the items around that decision. It holds "
            f"{len(ITEM_IDS)} items, each ruled on its own: {', '.join(ITEM_IDS)}. {s[10]} "
            f"{s[11]}"
        ),
        "",
        (
            "**Written by an agent; every unasked or unruled field is unruled on purpose.** "
            "Every field below reading `NOT YET ASKED` or `NOT YET RULED` was left that way "
            "deliberately by the executor that wrote this skeleton. Nothing here is a "
            f"developer ruling, an approval, an inference or a default. {s[0]}, and an unruled "
            "item is the correct, honest state of this record until then (CLAUDE.md Section "
            f'Human checkpoints: "{s[16]}").'
        ),
        "",
        (
            f"**{s[1]}** The orchestrator, never a subagent, asks the items through its own "
            f"`AskUserQuestion` calls in the main session, in {len(ASK_CALLS)} calls of at "
            "most four items. After each answer, the orchestrator alone writes that item's "
            "question as asked, its options offered in order, and its `### Developer Ruling` "
            "body, exactly as `AskUserQuestion` returned it, with no paraphrase, "
            f"normalisation or translation. {s[12]} {s[13]} {s[14]} No agent may author, "
            "infer, pre-fill, relay or record a ruling on this record's behalf."
        ),
        "",
        (
            f"**{s[2]}** Once ruled, this record is committed by itself, with an explicit "
            "path, before `.planning/STATE.md`, `.planning/ROADMAP.md` or "
            "`.planning/REQUIREMENTS.md` are touched and before anything downstream consumes "
            "it."
        ),
        "",
        (
            f"**{s[3]}** An item the developer does not answer stays `NOT YET ASKED` and "
            f"`NOT YET RULED`. The {len(ITEM_IDS)} items are independent: a ruling on one "
            "never implies a ruling on another."
        ),
        "",
        (
            f"**{s[4]}** This checkpoint carries `gate=\"blocking\"` and is never satisfied by "
            f"agent-authored text. {s[5]}, whatever {s[6]}, {s[7]} or {s[8]} says, and not by "
            f"{s[9]}. {s[15]}"
        ),
        "",
        (
            "**Where the material lives.** The run authorization request record is "
            f"`{builder.REQUEST_RELATIVE_PATH}`, sha256 `{request_sha}`. The draft Scope "
            f"amendment is `{draft_module.DRAFT_RELATIVE_PATH}`, sha256 `{draft_sha}`. "
            "Everything the developer reviews, and every question exactly as it will be asked, "
            f"is in `{PACKET_RELATIVE_PATH}`, referenced item by item below. This record "
            "carries no duplicate of that material; it carries only each item's question, "
            "options and ruling."
        ),
        "",
    ]


def render_checkpoint_skeleton() -> str:
    """The unruled record: header, then per item every field NOT YET ASKED / NOT YET RULED."""
    lines = _skeleton_header()
    for item in ITEM_IDS:
        lines += [
            _heading_line(item),
            "",
            f"**Presented in:** 38-REVIEW-PACKET.md {SECTION} {item}",
            "",
            f"**Question as asked:** {_NOT_YET_ASKED}",
            "",
            f"**Options offered, in order:** {_NOT_YET_ASKED}",
            "",
            "### Developer Ruling",
            "",
            NOT_YET_RULED_SENTINEL,
            "",
        ]
    return "\n".join(lines)


def _blocks_of(text: str) -> dict[str, list[str]]:
    lines = _normalise(text).split("\n")
    return {item: lines[s:e] for item, (s, e) in _item_blocks(lines).items()}


def record_problems(text: str) -> list[str]:
    """Problems of a committed record against the code-built skeleton. Holds over the skeleton
    and over any ruled form: only an item that is not ruled must equal its skeleton block."""
    problems: list[str] = []
    if "\r" in text:
        problems.append("record: carriage return present")
    skeleton = render_checkpoint_skeleton()
    if checkpoint_header(text) != checkpoint_header(skeleton):
        problems.append("record: header differs from the skeleton's header")
    if checkpoint_state(text) == MALFORMED:
        problems.append(MALFORMED_PROBLEM)
    problems.extend(asked_item_problems(text))
    selections = ruled_selection(text)
    found = _blocks_of(text)
    expected = _blocks_of(skeleton)
    for item in ITEM_IDS:
        if selections.get(item) is None and item in found and found[item] != expected[item]:
            problems.append(f"{item}: unruled item differs from the skeleton's block")
    return problems


class RulingPresentError(RuntimeError):
    """The target file already holds a ruling, or is not the skeleton; it is left untouched."""


def write_skeleton(path: Path = CHECKPOINT_PATH) -> None:
    """Write the skeleton, refusing to overwrite a file that holds anything but the unruled
    record."""
    if path.exists():
        existing = path.read_bytes().decode("utf-8")
        if checkpoint_state(existing) != "NOT_PERFORMED" or asked_item_problems(existing):
            raise RulingPresentError(f"{path.name} holds a ruling or is not the skeleton")
    write_lf(path, render_checkpoint_skeleton())
