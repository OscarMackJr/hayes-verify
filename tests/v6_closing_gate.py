"""Phase 46 closing gate helper (46-01): the fourteen pinned items, their questions, labels,
descriptions and recorded values (SGATE-02; R46-01, R46-03, D46-01, D46-02, D46-03, D46-05).
46-02 adds the single-select record grammar, transplanted from the Phase 38 gate helper.

Not a test file. It holds no ruling and states or presumes no answer to any item. The questions
are fixed here, verbatim, so nothing can be reworded at ask time; the test file pins every text by
digest. A ruling exists only in a checkpoint record written by the orchestrator from the
developer's own answers, and this module writes no record unless `write_skeleton` is called.

It imports nothing network-capable: only the standard library, the Phase 38 gate helper and the
request builder (imported, never edited), and two constants of the profile consumption gate.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import v6_closing_gate as g; print(g.ITEM_IDS)"
"""

from __future__ import annotations

import datetime
import re
from pathlib import Path
from typing import Final

import demo3_run_request_builder as builder
import demo3_run_request_gate as g38

from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    RULING_SECTION_HEADING_PATTERN,
)

# Bound here for the record grammar of plans 46-02 and 46-03.
NOT_YET_RULED: Final[str] = NOT_YET_RULED_SENTINEL
RULING_HEADING_RE: Final[re.Pattern[str]] = re.compile(RULING_SECTION_HEADING_PATTERN)

REPO_ROOT: Final[Path] = builder.REPO_ROOT
_PHASE_NAME: Final[str] = "46-closing-gate-review-packet-blocking-ruling"
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / _PHASE_NAME
PACKET_PATH: Final[Path] = PHASE_DIR / "46-REVIEW-PACKET.md"
CHECKPOINT_PATH: Final[Path] = PHASE_DIR / "46-CHECKPOINT-CLOSING-GATE.md"
LEDGER_PATH: Final[Path] = PHASE_DIR / "46-RED-OBSERVATIONS.md"
PACKET_RELATIVE_PATH: Final[str] = f".planning/phases/{_PHASE_NAME}/46-REVIEW-PACKET.md"
CHECKPOINT_RELATIVE_PATH: Final[str] = (
    f".planning/phases/{_PHASE_NAME}/46-CHECKPOINT-CLOSING-GATE.md"
)
LEDGER_RELATIVE_PATH: Final[str] = f".planning/phases/{_PHASE_NAME}/46-RED-OBSERVATIONS.md"

SECTION: Final[str] = g38.SECTION
EM_DASH: Final[str] = g38.EM_DASH
NOT_RULING_NOW: Final[str] = g38.NOT_RULING_NOW
OTHER_LABEL: Final[str] = g38.OTHER_LABEL
PREFERENCE_RE: Final[re.Pattern[str]] = g38.PREFERENCE_RE
AGENT_CONCLUSION_PATTERN: Final[re.Pattern[str]] = g38.AGENT_CONCLUSION_PATTERN
SYNTHETIC_PROVENANCE_DATE: Final[str] = g38.SYNTHETIC_PROVENANCE_DATE

# ---------------------------------------------------------------------------------------------
# The items, fixed (R46-01, R46-03, D46-02)
# ---------------------------------------------------------------------------------------------

ITEM_IDS: Final[tuple[str, ...]] = (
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

# The fixed calls only. ACCEPT_WHY is asked alone, in a call of its own immediately after call 1,
# and only when ACCEPT is recorded as `Do not accept`.
ASK_CALLS: Final[tuple[tuple[str, ...], ...]] = (
    ("NEXT", "NEXT_NONE", "ACCEPT"),
    ("DEBT_CR45_W2", "DEBT_T45_62", "DEBT_T43_63", "DEBT_T43_64"),
    ("DEBT_CR43_07", "DEBT_T44_119", "DEBT_T44_120", "DEBT_T44_118"),
    ("DEBT_T44_136", "DEBT_ALL"),
)
CONDITIONAL_ITEMS: Final[dict[str, tuple[str, str]]] = {"ACCEPT_WHY": ("ACCEPT", "Do not accept")}
MULTI_SELECT_ITEMS: Final[tuple[str, ...]] = ("NEXT",)
MULTI_SELECT: Final[dict[str, bool]] = {item: item in MULTI_SELECT_ITEMS for item in ITEM_IDS}

DEBT_ITEMS: Final[tuple[str, ...]] = tuple(
    item for item in ITEM_IDS if item.startswith("DEBT_") and item != "DEBT_ALL"
)
DEBT_IDS: Final[dict[str, str]] = {
    "DEBT_CR45_W2": "CR45-W2 (T-45-31, T-45-61)",
    "DEBT_T45_62": "T-45-62",
    "DEBT_T43_63": "T-43-63 (GC43-IN-06)",
    "DEBT_T43_64": "T-43-64",
    "DEBT_CR43_07": "CR43-07",
    "DEBT_T44_119": "T-44-119 (R44-102, R44-104)",
    "DEBT_T44_120": "T-44-120 (R44-101)",
    "DEBT_T44_118": "T-44-118 (R44-98)",
    "DEBT_T44_136": "T-44-136 (R44-118)",
}

ITEM_HEADERS: Final[dict[str, str]] = {
    "NEXT": "Next steps",
    "NEXT_NONE": "Close only",
    "ACCEPT": "As built",
    "ACCEPT_WHY": "Why not",
    **{item: DEBT_IDS[item].split(" ")[0] for item in DEBT_ITEMS},
    "DEBT_ALL": "Other debt",
}

ITEM_TITLES: Final[dict[str, str]] = {
    "NEXT": "Next steps after v6.0",
    "NEXT_NONE": "None now, close v6.0 only",
    "ACCEPT": "The run service as built",
    "ACCEPT_WHY": "The reason for Do not accept",
    **{item: "Debt item " + DEBT_IDS[item] for item in DEBT_ITEMS},
    "DEBT_ALL": "The debt as listed",
}

NEXT_STEP_LABELS: Final[tuple[str, ...]] = (
    "request a new run authorization in a later milestone",
    "take up the Scope amendment in a later milestone",
    "open DEMO-5 next",
    "fix carried debt first",
)
NONE_NOW_LABEL: Final[str] = "None now -- close v6.0 only"
DO_NOT_ACCEPT: Final[str] = "Do not accept"
FIX_NEXT_LABEL: Final[str] = "Fix in the next milestone"

OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    "NEXT": NEXT_STEP_LABELS,
    "NEXT_NONE": (NONE_NOW_LABEL, NOT_RULING_NOW),
    "ACCEPT": (
        "Accept as built",
        "Accept with the carried debt stated",
        DO_NOT_ACCEPT,
        NOT_RULING_NOW,
    ),
    "ACCEPT_WHY": ("No reason given", NOT_RULING_NOW),
    **{item: ("Let stand", FIX_NEXT_LABEL, NOT_RULING_NOW) for item in DEBT_ITEMS},
    "DEBT_ALL": ("Let stand as listed", FIX_NEXT_LABEL, NOT_RULING_NOW),
}

# Recorded values. Typed text under Other is recorded verbatim as FREE_TEXT_RECORDED on every item
# and never mapped onto an option. NOT_RULED stands for `Not ruling now`, a not-representable
# answer, an unasked item and a contradictory NEXT / NEXT_NONE pair (plan 46-03).
FREE_TEXT_RECORDED: Final[str] = "FREE_TEXT_RECORDED"
NOT_RULED: Final[str] = "NOT_RULED"

LABEL_TO_VALUE: Final[dict[str, dict[str, str]]] = {
    "NEXT": {
        NEXT_STEP_LABELS[0]: "NEXT_RUN_AUTHORIZATION_REQUEST_LATER",
        NEXT_STEP_LABELS[1]: "NEXT_SCOPE_AMENDMENT_LATER",
        NEXT_STEP_LABELS[2]: "NEXT_OPEN_DEMO5",
        NEXT_STEP_LABELS[3]: "NEXT_FIX_DEBT_FIRST",
    },
    "NEXT_NONE": {NONE_NOW_LABEL: "NEXT_NONE_CLOSE_ONLY", NOT_RULING_NOW: NOT_RULED},
    "ACCEPT": {
        "Accept as built": "ACCEPT_AS_BUILT",
        "Accept with the carried debt stated": "ACCEPT_WITH_DEBT_STATED",
        DO_NOT_ACCEPT: "NOT_ACCEPTED",
        NOT_RULING_NOW: NOT_RULED,
    },
    "ACCEPT_WHY": {"No reason given": "NO_REASON_GIVEN", NOT_RULING_NOW: NOT_RULED},
    **{
        item: {
            "Let stand": "LET_STAND",
            FIX_NEXT_LABEL: "FIX_NEXT_MILESTONE",
            NOT_RULING_NOW: NOT_RULED,
        }
        for item in DEBT_ITEMS
    },
    "DEBT_ALL": {
        "Let stand as listed": "LET_STAND_AS_LISTED",
        FIX_NEXT_LABEL: "FIX_NEXT_MILESTONE",
        NOT_RULING_NOW: NOT_RULED,
    },
}

INTENT_VALUES: Final[frozenset[str]] = frozenset(
    {value for mapping in LABEL_TO_VALUE.values() for value in mapping.values()}
    | {FREE_TEXT_RECORDED, NOT_RULED}
)

# ---------------------------------------------------------------------------------------------
# The texts, fixed
# ---------------------------------------------------------------------------------------------

TAIL_SINGLE: Final[str] = (
    "Text typed under Other is recorded verbatim and never mapped onto an option. "
    "No option carries a preference."
)
TAIL_MULTI: Final[str] = "Select any number of the four. " + TAIL_SINGLE

_DEBT_QUESTION: Final[str] = (
    "How do you rule on debt item {ids}, quoted from its source record in the review packet "
    "section {section} {item}? A ruling covers only the ids this question names. "
)

QUESTIONS: Final[dict[str, str]] = {
    "NEXT": (
        "Which next steps after v6.0 do you select? Each selection is recorded verbatim. None of "
        "them starts, prepares or appends anything in v6.0. The option 'None now -- close v6.0 "
        "only' is the separate item NEXT_NONE, because one question holds at most four options. "
        + TAIL_MULTI
    ),
    "NEXT_NONE": (
        "Do you select 'None now -- close v6.0 only'? If it is selected together with any step "
        "under NEXT, both answers are recorded verbatim and both items stay NOT YET RULED; "
        "nothing is inferred from either. " + TAIL_SINGLE
    ),
    "ACCEPT": (
        "How do you rule on the run service as built, as the review packet shows it? A "
        "non-acceptance is recorded and spawns no gap plan in v6.0. If you select 'Do not "
        "accept', one follow-up item, ACCEPT_WHY, is asked next so that a reason can be typed. "
        + TAIL_SINGLE
    ),
    "ACCEPT_WHY": (
        "You selected 'Do not accept' on ACCEPT. To state why, type it under Other; the text "
        "is recorded verbatim as the reason. Otherwise select one option. No option carries a "
        "preference."
    ),
    **{
        item: _DEBT_QUESTION.format(ids=DEBT_IDS[item], section=SECTION, item=item) + TAIL_SINGLE
        for item in DEBT_ITEMS
    },
    "DEBT_ALL": (
        f"How do you rule on the debt listed in the review packet section {SECTION} DEBT_ALL, "
        "taken as listed? Items ruled before are cited there and are not asked again; to reopen "
        "one, type its id and your words under Other. A ruling covers only the debt that "
        "section lists. " + TAIL_SINGLE
    ),
}

_NEXT_STEP_DESCRIPTION: Final[str] = (
    "Recorded verbatim as a next step. Nothing is prepared in v6.0."
)
_NOT_RULING_DESCRIPTION: Final[str] = "{item} is recorded as NOT_RULED and listed open."
_LET_STAND_DESCRIPTION: Final[str] = "{item} is recorded as let stand."
_FIX_NEXT_DESCRIPTION: Final[str] = (
    "{item} is recorded for a fix in the next milestone; nothing is fixed in v6.0."
)

OPTION_DESCRIPTIONS: Final[dict[str, dict[str, str]]] = {
    "NEXT": {label: _NEXT_STEP_DESCRIPTION for label in NEXT_STEP_LABELS},
    "NEXT_NONE": {
        NONE_NOW_LABEL: (
            "Recorded verbatim as the next-step answer. Nothing is prepared in v6.0."
        ),
        NOT_RULING_NOW: _NOT_RULING_DESCRIPTION.format(item="NEXT_NONE"),
    },
    "ACCEPT": {
        "Accept as built": "Recorded verbatim as the ruling on the service as built.",
        "Accept with the carried debt stated": (
            "Recorded verbatim, with the debt carried as the packet lists it."
        ),
        DO_NOT_ACCEPT: "Recorded verbatim. It spawns no gap plan in v6.0; ACCEPT_WHY follows.",
        NOT_RULING_NOW: _NOT_RULING_DESCRIPTION.format(item="ACCEPT"),
    },
    "ACCEPT_WHY": {
        "No reason given": "Recorded verbatim; ACCEPT stays as selected.",
        NOT_RULING_NOW: _NOT_RULING_DESCRIPTION.format(item="ACCEPT_WHY"),
    },
    **{
        item: {
            "Let stand": _LET_STAND_DESCRIPTION.format(item=item),
            FIX_NEXT_LABEL: _FIX_NEXT_DESCRIPTION.format(item=item),
            NOT_RULING_NOW: _NOT_RULING_DESCRIPTION.format(item=item),
        }
        for item in DEBT_ITEMS
    },
    "DEBT_ALL": {
        "Let stand as listed": "DEBT_ALL is recorded as let stand, as listed.",
        FIX_NEXT_LABEL: _FIX_NEXT_DESCRIPTION.format(item="DEBT_ALL"),
        NOT_RULING_NOW: _NOT_RULING_DESCRIPTION.format(item="DEBT_ALL"),
    },
}

# ---------------------------------------------------------------------------------------------
# The notes encoding (BACKSLASH_ESCAPED_V1): imported from the Phase 38 helper, never copied, so
# a fix made there is a fix here (T-46-10)
# ---------------------------------------------------------------------------------------------

NOTES_ENCODING: Final[str] = g38.NOTES_ENCODING
NOT_REPRESENTABLE: Final[str] = g38.NOT_REPRESENTABLE
NotesNotRepresentableError = g38.NotesNotRepresentableError
encode_notes = g38.encode_notes
decode_notes = g38.decode_notes
write_lf = g38.write_lf

# ---------------------------------------------------------------------------------------------
# The checkpoint grammar (46-02): Phase 38's single-select grammar, bound to this module's items
# ---------------------------------------------------------------------------------------------

_OPTION_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r'^\*\*Option selected \(verbatim\):\*\* "(.+)"$', re.MULTILINE
)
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
_NOTES_LABEL: Final[str] = "**Free-text notes (verbatim):** "
# A ruling line holds one of these labels with no letter before it; a mention after a word is not.
_RULING_LINE_PREFIXES: Final[tuple[str, ...]] = (
    "**Option selected (verbatim):**",
    "**Free-text notes (verbatim):**",
    "**Provenance:**",
    "**Options selected (verbatim):**",
)
_HEADER_RULING_PROBLEM: Final[str] = "record: ruling line outside every item's ruling body"
_NOT_YET_ASKED: Final[str] = "NOT YET ASKED"

MALFORMED: Final[str] = "MALFORMED"
MALFORMED_PROBLEM: Final[str] = (
    "record: item headings are not exactly the pinned items, each once (state MALFORMED)"
)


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
        if RULING_HEADING_RE.match(line):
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
    ruling_start = next((i for i in range(start, end) if RULING_HEADING_RE.match(lines[i])), None)
    if ruling_start is None:
        return None
    return "\n".join(lines[ruling_start + 1 : end]).strip("\n")


def _body_lines(body: str) -> list[str]:
    return [line for line in body.split("\n") if line.strip()]


def _ruling_body_problem(item: str, body: str) -> str | None:
    """A problem for a ruled body (one that is not the sentinel): its first non-blank line is not
    the option line, or it is not exactly the option line, a notes line and a provenance line;
    the notes line must match the escaped-form pattern."""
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
        if body is None or body.strip() == NOT_YET_RULED:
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
    if body is None or body.strip() == NOT_YET_RULED:
        return None
    found = _NOTES_LINE_RE.findall(body)
    return found[0] if len(found) == 1 else None


def free_text_notes(text: str, item: str) -> str | None:
    """The escaped body between the quotes; None for `none` and `NOT REPRESENTABLE`."""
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


def _is_ruling_line(line: str) -> bool:
    """True when the lower-cased line holds one of the four ruling labels, lower-cased, with no
    letter before its first occurrence, whatever else (space, tab, marker, BOM) precedes it."""
    lowered = line.lower()
    for label in _RULING_LINE_PREFIXES:
        at = lowered.find(label.lower())
        if at >= 0 and not any(char.isalpha() for char in lowered[:at]):
            return True
    return False


def _misplaced_ruling_problems(lines: list[str]) -> list[str]:
    """One record-level problem when a ruling line lies in no item's block (the header, or a
    region after a duplicated heading), then one problem per item, in ITEM_IDS order, whose block
    holds a ruling line before its ruling heading (or holds one and has no ruling heading)."""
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
        ruling = next((i for i in range(start, end) if RULING_HEADING_RE.match(lines[i])), None)
        if ruling is None or index < ruling:
            misplaced.add(owner)
    problems = [_HEADER_RULING_PROBLEM] if outside_every_block else []
    problems.extend(
        f"{item}: ruling line outside its ruling body" for item in ITEM_IDS if item in misplaced
    )
    return problems


def _notes_problems(text: str, item: str, selected: str) -> list[str]:
    """The notes rules: NOT REPRESENTABLE only beside Other, an escaped body decode_notes accepts,
    `none` beside an offered label, and non-empty text beside Other."""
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


# A multi-select ruling body is the sentinel or opens with its `Options selected` line (46-03).
MULTI_SELECT_BODY_PROBLEM: Final[str] = (
    "{item}: multi-select ruling body is neither the sentinel nor an Options selected line"
)


def asked_item_problems(text: str) -> list[str]:
    """An asked item carries its pinned question and options; a selection is one offered label,
    or Other with non-empty notes (or NOT REPRESENTABLE); a ruled item carries the provenance line.
    Holds vacuously on the wholly unasked, wholly unruled skeleton. A body that is not the
    sentinel, a body line outside the three-line grammar, a duplicated or missing item heading and
    a ruling line outside its item's ruling body are each reported. A multi-select item reports
    any body outside its three-line multi-select grammar (46-03)."""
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
        if body.strip() == NOT_YET_RULED:
            continue
        if item in MULTI_SELECT_ITEMS:
            problems.extend(_multi_body_problems(text, item, body, asked))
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
    PERFORMED (D46-04: until a ruling exists, the record reads not performed)."""
    bodies = _item_bodies(text)
    lines = _normalise(text).split("\n")
    if any(_heading_problem(lines, item) is not None for item in ITEM_IDS):
        return MALFORMED
    unruled = all(
        bodies.get(item, "").strip() == NOT_YET_RULED for item in ITEM_IDS
    ) and not _misplaced_ruling_problems(lines)
    return "NOT_PERFORMED" if unruled else "PERFORMED"


# ---------------------------------------------------------------------------------------------
# The skeleton record: written by code, unruled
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
    "D46-12, which runs this phase unattended only up to this gate and stops *at* it",
    "No answer starts or prepares a run, edits CLAUDE.md or changes the transport allowlist.",
    "The gate collects intent only: no target, commit, owner approval or scope is asked.",
    "An item answered Not ruling now stays NOT YET RULED and carries forward.",
    (
        "Text typed under Other is recorded verbatim as the developer's answer and is never "
        "mapped onto an offered option."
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


def _skeleton_header() -> list[str]:
    s = HEADER_STATEMENTS
    return [
        "# Phase 46 -- SGATE-02 Closing Gate Checkpoint Record",
        "",
        (
            "**What this record is (SGATE-02).** This is the committed ruling record for Phase "
            "46's blocking checkpoint, the v6.0 closing gate: the developer's ruling on the next "
            "steps after v6.0, on the run service as built and on the carried debt. It holds "
            f"{len(ITEM_IDS)} items, each ruled on its own: {', '.join(ITEM_IDS)}. {s[10]} "
            f"{s[11]}"
        ),
        "",
        (
            "**Written by an agent; every unasked or unruled field is unruled on purpose.** "
            "Every field below reading `NOT YET ASKED` or `NOT YET RULED` was left that way "
            "deliberately by the code that wrote this skeleton. Nothing here is a developer "
            f"ruling, an approval, an inference or a default. {s[0]}, and an unruled item is "
            "the correct, honest state of this record until then (CLAUDE.md Section Human "
            f'checkpoints: "{s[16]}").'
        ),
        "",
        (
            f"**{s[1]}** The orchestrator, never a subagent, asks the items through its own "
            f"`AskUserQuestion` calls in the main session, in {len(ASK_CALLS)} fixed calls of "
            "at most four items, with ACCEPT_WHY asked in a call of its own only when ACCEPT is "
            "recorded as `Do not accept`. After each answer, the orchestrator alone writes that "
            "item's question as asked, its options offered in order, and the body under its "
            "Developer Ruling heading, exactly as `AskUserQuestion` returned it, with no "
            f"paraphrase, normalisation or translation. {s[13]} {s[14]} No agent may author, "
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
            f"`NOT YET RULED`. {s[12]} The {len(ITEM_IDS)} items are independent: a ruling on "
            "one never implies a ruling on another."
        ),
        "",
        (
            f"**{s[4]}** This checkpoint carries `gate=\"blocking\"` and is never satisfied by "
            f"agent-authored text. {s[5]}, whatever {s[6]}, {s[7]} or {s[8]} says, and not by "
            f"{s[9]}. {s[15]}"
        ),
        "",
        (
            "**Where the material lives.** Everything the developer reviews, and every question "
            f"exactly as it will be asked, is in `{PACKET_RELATIVE_PATH}`, referenced item by "
            "item below. This record carries no duplicate of that material; it carries only "
            "each item's question, options and ruling."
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
            f"**Presented in:** 46-REVIEW-PACKET.md {SECTION} {item}",
            "",
            f"**Question as asked:** {_NOT_YET_ASKED}",
            "",
            f"**Options offered, in order:** {_NOT_YET_ASKED}",
            "",
            "### Developer Ruling",
            "",
            NOT_YET_RULED,
            "",
        ]
    return "\n".join(lines)


def _blocks_of(text: str) -> dict[str, list[str]]:
    lines = _normalise(text).split("\n")
    return {item: lines[s:e] for item, (s, e) in _item_blocks(lines).items()}


def record_problems(text: str) -> list[str]:
    """Problems of a record against the code-built skeleton. Holds over the skeleton and over any
    ruled form: only an item that is not ruled must equal its skeleton block."""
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
        ruled = selections.get(item) is not None or (
            item in MULTI_SELECT_ITEMS and ruled_multi_selection(text, item) is not None
        )
        if not ruled and item in found and found[item] != expected[item]:
            problems.append(f"{item}: unruled item differs from the skeleton's block")
        if ruled and item in found:
            problems.extend(_ruled_head_problems(item, found[item]))
            problems.extend(_ruled_shape_problems(item, found[item]))
    problems.extend(_conditional_problems(text))
    return problems


# Round-1 review fix CR46-02: a ruled item's lines before its ruling heading are exactly the
# skeleton's, with the question and options lines filled in their pinned asked form. Nothing an
# agent adds there (prose, a heading, a second question, a changed `Presented in` line) passes.
ASKED_HEAD_PROBLEM: Final[str] = (
    "{item}: ruled item's lines before its ruling heading differ from the asked skeleton's"
)


def _head(block: list[str]) -> list[str] | None:
    """The lines of an item block before its first ruling heading; None with no ruling heading."""
    ruling = next((i for i, line in enumerate(block) if RULING_HEADING_RE.match(line)), None)
    return None if ruling is None else block[:ruling]


def asked_head(item: str) -> list[str]:
    """The skeleton's lines of `item` before its ruling heading, with the question line and the
    options line in the form `apply_answers` writes them."""
    head = _head(_blocks_of(render_checkpoint_skeleton())[item]) or []
    out: list[str] = []
    for line in head:
        if _QUESTION_LINE_RE.match(line):
            line = f"**Question as asked:** {QUESTIONS[item]}"
        elif _OPTIONS_LINE_RE.match(line):
            line = f"**Options offered, in order:** {_expected_options_line(item)}"
        out.append(line)
    return out


def _ruled_head_problems(item: str, block: list[str]) -> list[str]:
    """One problem when a ruled item's block, before its ruling heading, is not `asked_head`."""
    if _head(block) != asked_head(item):
        return [ASKED_HEAD_PROBLEM.format(item=item)]
    return []


# Round-2 review fix IN46R2-02: from its ruling heading on, a ruled item's block is the skeleton's
# heading line, one blank line, its non-blank body lines and one blank line, as `apply_answers`
# writes it; a changed heading level, a trailing tab or a whitespace-only line does not pass.
RULED_SHAPE_PROBLEM: Final[str] = (
    "{item}: ruled item's block is not its ruling heading, a blank line and its body lines"
)
_RULING_HEADING_LINE: Final[str] = "### Developer Ruling"


def _ruled_shape_problems(item: str, block: list[str]) -> list[str]:
    """One problem when a ruled item's block, from its ruling heading on, differs from the shape
    rebuilt from its own non-blank body lines."""
    head = _head(block)
    if head is None:
        return []
    rest = block[len(head):]
    body = [line for line in rest[1:] if line.strip()]
    if rest != [_RULING_HEADING_LINE, "", *body, ""]:
        return [RULED_SHAPE_PROBLEM.format(item=item)]
    return []


class RulingPresentError(RuntimeError):
    """The target file already holds a ruling, or is not the skeleton; it is left untouched."""


def _is_skeleton_bytes(data: bytes) -> bool:
    """True only for the skeleton's own bytes (WR46-01): nothing else is overwritten."""
    return data == render_checkpoint_skeleton().encode("utf-8")


def _existing_text(data: bytes) -> str:
    """Round-2 review fix IN46R2-03: the existing file's text; bytes that are not UTF-8 are no
    skeleton, and are refused as such rather than raising a decode error."""
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as error:
        raise RulingPresentError("the existing file is not UTF-8, so not the skeleton") from error


def write_skeleton(path: Path = CHECKPOINT_PATH) -> None:
    """Write the skeleton, refusing to overwrite a file that holds anything but the unruled
    record: an existing file is left untouched unless it is the skeleton byte for byte."""
    if path.exists():
        data = path.read_bytes()
        existing = _existing_text(data)
        if checkpoint_state(existing) != "NOT_PERFORMED" or asked_item_problems(existing):
            raise RulingPresentError(f"{path.name} holds a ruling or is not the skeleton")
        if not _is_skeleton_bytes(data):
            raise RulingPresentError(f"{path.name} is not the skeleton byte for byte")
    write_lf(path, render_checkpoint_skeleton())


# ---------------------------------------------------------------------------------------------
# Selection kinds and recorded values (46-02 Task 2), as in Phase 38
# ---------------------------------------------------------------------------------------------

NOT_ASKED: Final[str] = "NOT_ASKED"
ASKED_UNANSWERED: Final[str] = "ASKED_UNANSWERED"
OFFERED_OPTION: Final[str] = "OFFERED_OPTION"
KIND_NOT_RULING_NOW: Final[str] = "NOT_RULING_NOW"
OTHER_FREE_TEXT: Final[str] = "OTHER_FREE_TEXT"
OTHER_NOT_RULED: Final[str] = "OTHER_NOT_RULED"
OTHER_NOT_REPRESENTABLE: Final[str] = "OTHER_NOT_REPRESENTABLE"


def selection_kind(text: str, item: str) -> str:
    """One of the seven selection kinds. An unoffered label is not an answer and reads
    ASKED_UNANSWERED (asked_item_problems reports it). Typed text under Other is a recorded
    answer on every item. 46-03: NEXT and NEXT_NONE read CONTRADICTORY while `pair_state` says so,
    and the multi-select NEXT is read from its `Options selected` line."""
    if item in PAIR_ITEMS and pair_state(text) == CONTRADICTORY:
        return CONTRADICTORY
    if item in MULTI_SELECT_ITEMS:
        return _multi_selection_kind(text, item)
    selected = ruled_selection(text).get(item)
    asked = asked_question(text, item) is not None
    if selected is None:
        return ASKED_UNANSWERED if asked else NOT_ASKED
    if selected == OTHER_LABEL:
        if _notes_token(text, item) == NOT_REPRESENTABLE:
            return OTHER_NOT_REPRESENTABLE
        typed = decoded_notes(text, item)
        if typed is not None and typed.strip():
            return OTHER_FREE_TEXT
        return OTHER_NOT_RULED
    if selected == NOT_RULING_NOW:
        return KIND_NOT_RULING_NOW
    if selected in OFFERED_OPTIONS[item]:
        return OFFERED_OPTION
    return ASKED_UNANSWERED


def ruled_value(text: str, item: str) -> str:
    """The offered label's value only for OFFERED_OPTION; FREE_TEXT_RECORDED only for
    OTHER_FREE_TEXT; NOT_RULED otherwise. Typed text is never mapped onto an option. For the
    multi-select NEXT (R46-05): NOT_RULED when the pair is contradictory or NEXT is unanswered,
    otherwise the mapped values joined by "; " (`ruled_multi_value` gives them as a tuple)."""
    if item in MULTI_SELECT_ITEMS:
        values = ruled_multi_value(text, item)
        return NOT_RULED if values is None else "; ".join(values)
    kind = selection_kind(text, item)
    if kind == OFFERED_OPTION:
        return LABEL_TO_VALUE[item][ruled_selection(text)[item]]
    if kind == OTHER_FREE_TEXT:
        return FREE_TEXT_RECORDED
    return NOT_RULED


# ---------------------------------------------------------------------------------------------
# apply_answers (46-02 Task 2): Phase 38's signature and behaviour, single-select items only
# ---------------------------------------------------------------------------------------------

_DATE_RE: Final[re.Pattern[str]] = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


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
    return body is not None and body.strip() == NOT_YET_RULED


def _check_date(asked_on: str) -> None:
    if not isinstance(asked_on, str) or _DATE_RE.fullmatch(asked_on) is None:
        raise AnswerRefusedError("asked_on is not shaped YYYY-MM-DD")
    try:
        datetime.date.fromisoformat(asked_on)
    except ValueError as error:
        raise AnswerRefusedError("asked_on is not a calendar date") from error
    # IN46-03: the rehearsal's own date, or a date in the ruling window (gate_problems refuses the
    # rehearsal's date on a record read as a ruling, CR46-01).
    if asked_on != SYNTHETIC_PROVENANCE_DATE and not in_ruling_window(asked_on):
        raise AnswerRefusedError("asked_on is before PHASE_OPENING_DATE or after today")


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
    answers: dict[str, tuple[str | tuple[str, ...], str | None]],
    *,
    asked_on: str,
    not_representable: frozenset[str] = frozenset(),
) -> str:
    """A new text in which each named item's question line, options line and ruling body are
    filled: the label verbatim, typed text through `encode_notes`, the provenance line with
    `asked_on`. Pure; refuses with `AnswerRefusedError` before changing anything, and never
    overwrites an item that is already ruled. 46-03: the multi-select NEXT takes a tuple of
    labels (recorded in the order given; empty, duplicate and unoffered selections are refused),
    every other item takes one label, and a conditional item is refused unless its trigger is
    recorded, or given in the same answers, with the trigger label."""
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
        if item in MULTI_SELECT_ITEMS:
            if not isinstance(label, tuple):
                raise AnswerRefusedError(MULTI_SELECT_SHAPE_REFUSAL.format(item=item))
        elif not isinstance(label, str):
            raise AnswerRefusedError(SINGLE_SELECT_SHAPE_REFUSAL.format(item=item))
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
        if item in MULTI_SELECT_ITEMS:
            notes_lines[item] = _multi_notes_line_for(
                item, label, typed, item in not_representable
            )
        else:
            notes_lines[item] = _notes_line_for(item, label, typed, item in not_representable)
    _check_conditions(text, answers)
    for item, (start, end) in sorted(blocks.items(), key=lambda pair: -pair[1][0]):
        if item not in answers:
            continue
        out: list[str] = []
        in_ruling = False
        for line in lines[start:end]:
            if RULING_HEADING_RE.match(line):
                body = _answer_body(item, answers[item][0], notes_lines[item], asked_on)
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
# 46-03: the multi-select NEXT grammar, the NEXT / NEXT_NONE pair rule and the conditional
# ACCEPT_WHY item (R46-01, R46-05, D46-02)
# ---------------------------------------------------------------------------------------------

_MULTI_LABEL: Final[str] = "**Options selected (verbatim):** "
_OPTIONS_LINE_MULTI_RE: Final[re.Pattern[str]] = re.compile(
    r'\*\*Options selected \(verbatim\):\*\* ("[^"\n]+"(?:; "[^"\n]+")*)'
)
_MULTI_ENTRY_RE: Final[re.Pattern[str]] = re.compile(r'"([^"\n]+)"')

MULTI_SELECT_SHAPE_REFUSAL: Final[str] = (
    "{item}: a multi-select answer is (a tuple of labels, typed text or None)"
)
SINGLE_SELECT_SHAPE_REFUSAL: Final[str] = (
    "{item}: a single-select answer is (one label, typed text or None)"
)
MULTI_SELECT_GRAMMAR_PROBLEM: Final[str] = (
    "{item}: ruling body carries a line outside its three-line multi-select grammar"
)

CONTRADICTORY: Final[str] = "CONTRADICTORY"
CONSISTENT: Final[str] = "CONSISTENT"
INCOMPLETE: Final[str] = "INCOMPLETE"
PAIR_ITEMS: Final[tuple[str, str]] = ("NEXT", "NEXT_NONE")


def render_multi_selection(labels: tuple[str, ...]) -> str:
    """The one `Options selected` line: each label double-quoted verbatim, in the order given,
    separated by `; `. A label that is empty, not a str, or holds a double quote or a line break
    cannot be recorded between quotes and is refused."""
    if not isinstance(labels, tuple) or not labels:
        raise AnswerRefusedError("a multi-selection is a non-empty tuple of labels")
    for label in labels:
        if not isinstance(label, str) or not label or '"' in label or "\n" in label:
            raise AnswerRefusedError(f"label {label!r} cannot be recorded between double quotes")
    return _MULTI_LABEL + "; ".join(f'"{label}"' for label in labels)


def parse_multi_selection(line: str) -> tuple[str, ...]:
    """The labels of one `Options selected` line, in recorded order; `render_multi_selection` of
    the result is the line again. A line outside that grammar raises ValueError."""
    match = _OPTIONS_LINE_MULTI_RE.fullmatch(line)
    if match is None:
        raise ValueError("not an `Options selected (verbatim)` line")
    return tuple(_MULTI_ENTRY_RE.findall(match.group(1)))


def _duplicate_labels(labels: tuple[str, ...]) -> list[str]:
    """Each label that occurs more than once, once, in order of its first repeat."""
    seen: set[str] = set()
    repeated: list[str] = []
    for label in labels:
        if label in seen and label not in repeated:
            repeated.append(label)
        seen.add(label)
    return repeated


def ruled_multi_selection(text: str, item: str = "NEXT") -> tuple[str, ...] | None:
    """The verbatim labels of a multi-select item: those of the ruling body's first non-blank line
    when that line is an `Options selected` line, else None (unruled or outside the grammar)."""
    body = _item_bodies(text).get(item)
    if body is None or body.strip() == NOT_YET_RULED:
        return None
    found = _body_lines(body)
    if not found or _OPTIONS_LINE_MULTI_RE.fullmatch(found[0]) is None:
        return None
    return parse_multi_selection(found[0])


def _multi_body_problems(text: str, item: str, body: str, asked: bool) -> list[str]:
    """The asked-item checks for a multi-select ruled body: exactly the `Options selected` line,
    the notes line and the provenance line; every label offered or Other; no label twice; the
    notes rules of Phase 38 read with Other when Other is among the labels."""
    found = _body_lines(body)
    if not found or _OPTIONS_LINE_MULTI_RE.fullmatch(found[0]) is None:
        return [MULTI_SELECT_BODY_PROBLEM.format(item=item)]
    problems: list[str] = []
    grammar = (
        len(found) == 3
        and found[1].startswith(_NOTES_LABEL)
        and _NOTES_LINE_RE.match(found[1]) is not None
        and _PROVENANCE_LINE_RE.match(found[2]) is not None
    )
    if not grammar:
        problems.append(MULTI_SELECT_GRAMMAR_PROBLEM.format(item=item))
    labels = parse_multi_selection(found[0])
    if not asked:
        problems.append(f"{item}: ruled but never recorded as asked")
    problems.extend(
        f"{item}: selection {label!r} is not offered or Other"
        for label in labels
        if label not in OFFERED_OPTIONS[item] and label != OTHER_LABEL
    )
    problems.extend(
        f"{item}: label {label!r} selected more than once" for label in _duplicate_labels(labels)
    )
    if grammar:
        selected = OTHER_LABEL if OTHER_LABEL in labels else labels[0]
        problems.extend(_notes_problems(text, item, selected))
    if not _PROVENANCE_LINE_RE.search(body):
        problems.append(f"{item}: ruled without an AskUserQuestion provenance line")
    return problems


def _multi_selection_kind(text: str, item: str) -> str:
    """OFFERED_OPTION when every label is offered; with Other among them, the Other reading
    (OTHER_FREE_TEXT, OTHER_NOT_REPRESENTABLE, OTHER_NOT_RULED); a duplicate or unoffered label is
    not an answer and reads ASKED_UNANSWERED."""
    labels = ruled_multi_selection(text, item)
    if labels is None:
        return ASKED_UNANSWERED if asked_question(text, item) is not None else NOT_ASKED
    offered = OFFERED_OPTIONS[item]
    if _duplicate_labels(labels) or any(
        label not in offered and label != OTHER_LABEL for label in labels
    ):
        return ASKED_UNANSWERED
    if OTHER_LABEL in labels:
        if _notes_token(text, item) == NOT_REPRESENTABLE:
            return OTHER_NOT_REPRESENTABLE
        typed = decoded_notes(text, item)
        return OTHER_FREE_TEXT if typed is not None and typed.strip() else OTHER_NOT_RULED
    return OFFERED_OPTION


def _is_contradictory(next_labels: tuple[str, ...], none_label: str) -> bool:
    """`None now -- close v6.0 only` on NEXT_NONE together with any step label on NEXT."""
    return none_label == NONE_NOW_LABEL and any(
        label in NEXT_STEP_LABELS for label in next_labels
    )


def pair_state(text: str) -> str:
    """CONTRADICTORY when NEXT_NONE is recorded `None now -- close v6.0 only` and NEXT holds any
    step label; INCOMPLETE while either item is unanswered; CONSISTENT otherwise (Other alone on
    NEXT, or `Not ruling now` on NEXT_NONE, is no contradiction).

    While the pair reads CONTRADICTORY, both answers stay recorded verbatim and both items read
    CONTRADICTORY / NOT_RULED; nothing is inferred from either (CLAUDE.md Human checkpoints,
    R43-21 / R43-23 precedent). R46-01's text says the answer marks `that item` NOT YET RULED, in
    the singular. Marking both items is the orchestrator's conservative interpretation of R46-01,
    not a ruling; the review packet discloses it before the developer answers (plan 46-06)."""
    next_labels = ruled_multi_selection(text, "NEXT")
    none_label = ruled_selection(text).get("NEXT_NONE")
    if next_labels is None or none_label is None:
        return INCOMPLETE
    if _is_contradictory(next_labels, none_label):
        return CONTRADICTORY
    return CONSISTENT


def ruled_multi_value(text: str, item: str = "NEXT") -> tuple[str, ...] | None:
    """The mapped value of each recorded label, in recorded order (FREE_TEXT_RECORDED for Other
    with typed text, NOT_RULED for Other without it); None while the pair is contradictory or the
    item is unanswered or outside its grammar (R46-05)."""
    if item in PAIR_ITEMS and pair_state(text) == CONTRADICTORY:
        return None
    kind = _multi_selection_kind(text, item)
    if kind in (NOT_ASKED, ASKED_UNANSWERED):
        return None
    labels = ruled_multi_selection(text, item) or ()
    other = FREE_TEXT_RECORDED if kind == OTHER_FREE_TEXT else NOT_RULED
    return tuple(
        other if label == OTHER_LABEL else LABEL_TO_VALUE[item][label] for label in labels
    )


def _multi_notes_line_for(
    item: str, labels: tuple[str, ...], typed: str | None, flagged: bool
) -> str:
    """The notes right-hand side for a multi-selection, after refusing an empty, duplicate,
    unoffered or unrecordable selection; then Phase 38's notes rules, read with Other when Other
    is among the labels and with an offered label otherwise."""
    render_multi_selection(labels)
    for label in labels:
        if label not in OFFERED_OPTIONS[item] and label != OTHER_LABEL:
            raise AnswerRefusedError(f"{item}: label {label!r} is neither offered nor Other")
    repeated = _duplicate_labels(labels)
    if repeated:
        raise AnswerRefusedError(f"{item}: label {repeated[0]!r} selected more than once")
    selected = OTHER_LABEL if OTHER_LABEL in labels else labels[0]
    return _notes_line_for(item, selected, typed, flagged)


def _answer_body(
    item: str, answer: str | tuple[str, ...], notes_line: str, asked_on: str
) -> str:
    """The ruled body: Phase 38's three lines, with the `Options selected` line in place of the
    `Option selected` line for a multi-select item."""
    if item not in MULTI_SELECT_ITEMS:
        return _ruled_body(answer, notes_line, asked_on)
    tail = _ruled_body(OTHER_LABEL, notes_line, asked_on).split("\n")[1:]
    return "\n".join([render_multi_selection(answer), *tail])


def _check_conditions(text: str, answers: dict[str, tuple[object, str | None]]) -> None:
    """Refuse a conditional item unless its trigger is given in the same answers, or already
    recorded, with the trigger label (D46-02: ACCEPT_WHY only after `Do not accept`)."""
    recorded = ruled_selection(text)
    for item, (trigger, label) in CONDITIONAL_ITEMS.items():
        if item not in answers:
            continue
        given = answers[trigger][0] if trigger in answers else None
        if given != label and recorded.get(trigger) != label:
            raise AnswerRefusedError(f"{item}: asked without {trigger} recorded as {label!r}")


def _conditional_problems(text: str) -> list[str]:
    """A ruled conditional item whose trigger is not recorded with the trigger label."""
    bodies = _item_bodies(text)
    selections = ruled_selection(text)
    problems: list[str] = []
    for item, (trigger, label) in CONDITIONAL_ITEMS.items():
        body = bodies.get(item)
        if body is None or _is_unruled(body):
            continue
        if selections.get(trigger) != label:
            problems.append(f"{item}: ruled without {trigger} recorded as {label!r}")
    return problems


# ---------------------------------------------------------------------------------------------
# 46-03 Task 2: the SC2 gate predicate (R46-02) and the in-memory rehearsal (D46-12)
# ---------------------------------------------------------------------------------------------

REQUIRED_ITEMS: Final[tuple[str, ...]] = tuple(
    item for item in ITEM_IDS if item not in CONDITIONAL_ITEMS
)
_ORCHESTRATOR_PROVENANCE_RE: Final[re.Pattern[str]] = re.compile(
    r"\*\*Provenance:\*\* Asked by the orchestrator's own AskUserQuestion in the main session "
    r"on ([0-9]{4}-[0-9]{2}-[0-9]{2}); not relayed through any subagent\."
)
PROVENANCE_PROBLEM: Final[str] = (
    "{item}: provenance is not the orchestrator's AskUserQuestion sentence with a valid date"
)


def _answered(text: str, item: str) -> bool:
    """True when the item's ruling body opens with its selection line (multi or single)."""
    if item in MULTI_SELECT_ITEMS:
        return ruled_multi_selection(text, item) is not None
    return ruled_selection(text).get(item) is not None


def _unasked_problems(text: str) -> list[str]:
    """Each required item not asked, or asked and not answered."""
    problems: list[str] = []
    for item in REQUIRED_ITEMS:
        if asked_question(text, item) is None:
            problems.append(f"{item}: not asked")
        elif not _answered(text, item):
            problems.append(f"{item}: asked, not answered")
    return problems


def _condition_gate_problems(text: str) -> list[str]:
    """A conditional item is required exactly when its trigger is recorded with the trigger
    label, and is neither asked nor answered otherwise."""
    selections = ruled_selection(text)
    problems: list[str] = []
    for item, (trigger, label) in CONDITIONAL_ITEMS.items():
        triggered = selections.get(trigger) == label
        touched = asked_question(text, item) is not None or _answered(text, item)
        if triggered and not _answered(text, item):
            problems.append(f"{item}: required after {label}")
        if touched and not triggered:
            problems.append(f"{item}: asked without {label}")
    return problems


def _is_calendar_date(value: str) -> bool:
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _provenance_problems(text: str) -> list[str]:
    """Each answered item whose ruling body holds not exactly one provenance line equal to the
    orchestrator's AskUserQuestion sentence, with a calendar date."""
    bodies = _item_bodies(text)
    problems: list[str] = []
    for item in ITEM_IDS:
        if not _answered(text, item):
            continue
        found = [
            line for line in _body_lines(bodies.get(item, "")) if line.startswith("**Provenance:**")
        ]
        match = _ORCHESTRATOR_PROVENANCE_RE.fullmatch(found[0]) if len(found) == 1 else None
        if match is None or not _is_calendar_date(match.group(1)):
            problems.append(PROVENANCE_PROBLEM.format(item=item))
    return problems


def gate_problems(text: str, *, rehearsal: bool = False) -> list[str]:
    """The SC2 gate predicate under R46-02: the record_problems problems, then each required item
    not asked or not answered, then the ACCEPT_WHY condition, then each answered item's
    provenance, then (unless `rehearsal`) every mark of a rehearsal (`rehearsal_problems`).
    Non-empty on the skeleton and on any partly asked record; `[]` only when every required item
    was asked and answered with the orchestrator's provenance (ACCEPT_WHY exactly when ACCEPT is
    `Do not accept`), dated inside the ruling window and free of the rehearsal tag. A
    contradictory pair and `Not ruling now` answers still give `[]`: they are recorded verbatim
    (D46-04). `rehearsal=True` is the in-memory rehearsal's reading only: it drops the rehearsal
    marks, so a form `rehearse` built can be checked; no reading of a real record passes it.
    Pure apart from the calendar date; it reads no file, and no committed test applies it to the
    record on disk."""
    problems = (
        record_problems(text)
        + _unasked_problems(text)
        + _condition_gate_problems(text)
        + _provenance_problems(text)
    )
    return problems if rehearsal else problems + rehearsal_problems(text)


# Round-1 review fix CR46-01: a ruling and a rehearsal are told apart. A rehearsal is dated
# SYNTHETIC_PROVENANCE_DATE and its typed text carries REHEARSAL_TEXT; a ruling is asked at this
# gate, so its provenance date lies between the phase's opening date and today.
PHASE_OPENING_DATE: Final[str] = "2026-11-01"
REHEARSAL_DATE_PROBLEM: Final[str] = (
    "{item}: provenance is dated SYNTHETIC_PROVENANCE_DATE, the rehearsal's date"
)
DATE_WINDOW_PROBLEM: Final[str] = (
    "{item}: provenance date is before PHASE_OPENING_DATE or after today"
)
REHEARSAL_TEXT_PROBLEM: Final[str] = "record: the rehearsal tag REHEARSAL_TEXT is present"


def _today() -> str:
    """The later of the local and the UTC calendar date, so that neither clock reads ahead."""
    local = datetime.datetime.now(datetime.UTC).astimezone().date()
    utc = datetime.datetime.now(datetime.UTC).date()
    return max(local, utc).isoformat()


def in_ruling_window(date: str) -> bool:
    """True when the ISO date lies from PHASE_OPENING_DATE to today, both included."""
    return PHASE_OPENING_DATE <= date <= _today()


def _provenance_dates(text: str) -> dict[str, str]:
    """Each answered item whose ruling body holds exactly one orchestrator provenance sentence:
    that sentence's date. `_provenance_problems` reports every other answered item."""
    bodies = _item_bodies(text)
    dates: dict[str, str] = {}
    for item in ITEM_IDS:
        if not _answered(text, item):
            continue
        found = [
            line for line in _body_lines(bodies.get(item, "")) if line.startswith("**Provenance:**")
        ]
        match = _ORCHESTRATOR_PROVENANCE_RE.fullmatch(found[0]) if len(found) == 1 else None
        if match is not None:
            dates[item] = match.group(1)
    return dates


def rehearsal_problems(text: str) -> list[str]:
    """Every mark of a rehearsal in a record: an answered item dated SYNTHETIC_PROVENANCE_DATE,
    an answered item dated outside the ruling window, and the REHEARSAL_TEXT tag anywhere. Empty
    on the skeleton. A record holding any of these is not a ruling."""
    problems: list[str] = []
    for item, date in _provenance_dates(text).items():
        if date == SYNTHETIC_PROVENANCE_DATE:
            problems.append(REHEARSAL_DATE_PROBLEM.format(item=item))
        elif not in_ruling_window(date):
            problems.append(DATE_WINDOW_PROBLEM.format(item=item))
    if REHEARSAL_TEXT in text:
        problems.append(REHEARSAL_TEXT_PROBLEM)
    return problems


# The rehearsal (D46-12). Every answer below is a synthetic test input, never a developer
# statement and never written to disk: it is applied in memory to render_checkpoint_skeleton()
# with SYNTHETIC_PROVENANCE_DATE, so each answered form is proven recordable before anyone asks.

REHEARSAL_TEXT: Final[str] = "TEST INPUT -- not a developer statement"
REHEARSAL_FORM_NAMES: Final[tuple[str, ...]] = (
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

Answers = dict[str, tuple[object, str | None]]


def _edge_text(item: str) -> str:
    """Typed text with a leading and a trailing space, a double quote, a backslash and a line
    break, tagged with its item."""
    return (
        f" {REHEARSAL_TEXT} on {item}, with a \"quote\", a " + chr(92) + " backslash, a new line"
        + chr(10) + "and an edge space "
    )


def _base_answers(
    next_labels: tuple[str, ...] = (NEXT_STEP_LABELS[0],), next_typed: str | None = None
) -> Answers:
    answers: Answers = {
        "NEXT": (next_labels, next_typed),
        "NEXT_NONE": (NOT_RULING_NOW, None),
        "ACCEPT": ("Accept as built", None),
    }
    answers.update({item: ("Let stand", None) for item in DEBT_ITEMS})
    answers["DEBT_ALL"] = ("Let stand as listed", None)
    return answers


def rehearsal_forms() -> dict[str, tuple[Answers, frozenset[str]]]:
    """Each rehearsed form's answers and its not_representable set, keyed by
    REHEARSAL_FORM_NAMES."""
    steps = NEXT_STEP_LABELS
    nothing: frozenset[str] = frozenset()
    decline: Answers = {item: (FIX_NEXT_LABEL, None) for item in (*DEBT_ITEMS, "DEBT_ALL")}
    decline.update(
        {
            "NEXT": ((steps[3],), None),
            "NEXT_NONE": (NOT_RULING_NOW, None),
            "ACCEPT": (DO_NOT_ACCEPT, None),
            "ACCEPT_WHY": ("No reason given", None),
        }
    )
    partial = {item: answer for item, answer in _base_answers().items() if item in ASK_CALLS[0]}
    partial["ACCEPT"] = ("Accept with the carried debt stated", None)
    other: Answers = {item: (OTHER_LABEL, _edge_text(item)) for item in REQUIRED_ITEMS}
    other["NEXT"] = ((OTHER_LABEL,), _edge_text("NEXT"))
    not_ruling: Answers = {
        item: (NOT_RULING_NOW, None)
        for item in REQUIRED_ITEMS
        if NOT_RULING_NOW in OFFERED_OPTIONS[item]
    }
    not_ruling["NEXT"] = ((steps[1],), None)
    pair = _base_answers((steps[2],))
    pair["NEXT_NONE"] = (NONE_NOW_LABEL, None)
    escape = REHEARSAL_TEXT + chr(0x1B)
    unrepresentable = _base_answers((steps[0], OTHER_LABEL), escape)
    unrepresentable["DEBT_T45_62"] = (OTHER_LABEL, escape)
    with_reason = _base_answers()
    with_reason["ACCEPT"] = (DO_NOT_ACCEPT, None)
    without_reason = dict(with_reason)
    with_reason["ACCEPT_WHY"] = (OTHER_LABEL, REHEARSAL_TEXT + " -- a typed reason")
    return {
        "all_accept": (_base_answers(), nothing),
        "all_decline": (decline, nothing),
        "partial_call_1": (partial, nothing),
        "other_text_edges": (other, nothing),
        "not_ruling_now_everywhere": (not_ruling, nothing),
        "next_single": (_base_answers((steps[2],)), nothing),
        "next_several": (_base_answers((steps[1], steps[3])), nothing),
        "next_all_four": (_base_answers((steps[3], steps[2], steps[1], steps[0])), nothing),
        "next_other_text": (
            _base_answers((steps[0], OTHER_LABEL), _edge_text("NEXT")),
            nothing,
        ),
        "pair_contradictory": (pair, nothing),
        "not_representable": (unrepresentable, frozenset({"NEXT", "DEBT_T45_62"})),
        "do_not_accept_with_reason": (with_reason, nothing),
        "do_not_accept_without_reason": (without_reason, nothing),
    }


def rehearse(name: str) -> str:
    """The form `name` applied to render_checkpoint_skeleton() call by call, as the orchestrator
    would ask: call 1, then ACCEPT_WHY in a call of its own, then calls 2 to 4. In memory only.
    Every form is dated SYNTHETIC_PROVENANCE_DATE, so `gate_problems` reports it unless it is read
    with `rehearsal=True` (CR46-01)."""
    answers, flagged = rehearsal_forms()[name]
    text = render_checkpoint_skeleton()
    for call in (ASK_CALLS[0], tuple(CONDITIONAL_ITEMS), *ASK_CALLS[1:]):
        part = {item: answers[item] for item in call if item in answers}
        if part:
            text = apply_answers(
                text,
                part,
                asked_on=SYNTHETIC_PROVENANCE_DATE,
                not_representable=frozenset(flagged & set(part)),
            )
    return text


# ---------------------------------------------------------------------------------------------
# 46-04: SC3 over committed trees (D46-08, D46-09). Nothing here reads the working tree: the test
# file compares blobs at named commits only, the opening commit and the freeze commit K.
# ---------------------------------------------------------------------------------------------

OPENING_COMMIT: Final[str] = "ba327723bc234c68ba6e935f6d896cd445424098"
CLAUDE_COMMITTED_SHA256: Final[str] = (
    "615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1"
)
CLAUDE_COMMITTED_BYTES: Final[int] = 9477
TRANSPORT_PATH: Final[str] = "src/hayes_verify/demo1b_github_transport.py"
TRANSPORT_SHA256: Final[str] = (
    "47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0"
)
# Plan 46-08 Task 1 records K in the ledger as one whole line of exactly this shape.
FREEZE_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Freeze commit K:\*\* ([0-9a-f]{40})$", re.MULTILINE
)
FREEZE_LINE_REPEATED: Final[str] = "the freeze commit K is recorded on {count} lines, not one"


def freeze_commit(text: str) -> str | None:
    """K as recorded in `text`: the 40 lowercase hex of the one whole line matching
    FREEZE_LINE_RE, or None when there is no such line. Two or more raise ValueError. Pure."""
    found = FREEZE_LINE_RE.findall(text)
    if len(found) > 1:
        raise ValueError(FREEZE_LINE_REPEATED.format(count=len(found)))
    return found[0] if found else None
