"""Phase 46 closing gate helper (46-01): the fourteen pinned items, their questions, labels,
descriptions and recorded values (SGATE-02; R46-01, R46-03, D46-01, D46-02, D46-03, D46-05).

Not a test file. It holds no ruling and states or presumes no answer to any item. The questions
are fixed here, verbatim, so nothing can be reworded at ask time; the test file pins every text by
digest. A ruling exists only in a checkpoint record written by the orchestrator from the
developer's own answers, and this module writes no record.

It imports nothing network-capable: only the standard library, the Phase 38 gate helper and the
request builder (imported, never edited), and two constants of the profile consumption gate.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import v6_closing_gate as g; print(g.ITEM_IDS)"
"""

from __future__ import annotations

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
