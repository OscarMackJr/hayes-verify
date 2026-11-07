"""Phase 51 closing gate helper (51-02): the 25 pinned items, the ids each covers, their
questions, labels, descriptions and recorded values (HGATE-01, HGATE-03, HGATE-04; D51-08, D51-09,
D51-11, D51-12, D51-13, R51-02..R51-05).

Not a test file. It holds no ruling and states or presumes no answer to any item. The questions
are fixed here, verbatim, so nothing can be reworded at ask time; the test file pins every text by
digest. A ruling covers only the ids its question names (R51-03), so COVERS is the contract, and
the committed check 51-ITEMS-CHECK.py.txt proves it against the carried-item inventory.

Copy-adapted from tests/v6_closing_gate.py. It binds only that module's re-exported constants and
never calls a Phase 46 function that reads Phase 46's ITEM_IDS. It imports nothing
network-capable.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import v61_closing_gate as g; print(g.ITEM_IDS)"
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Final

import demo3_run_request_builder as builder
import v6_closing_gate as g46

PREFERENCE_RE: Final[re.Pattern[str]] = g46.PREFERENCE_RE
AGENT_CONCLUSION_PATTERN: Final[re.Pattern[str]] = g46.AGENT_CONCLUSION_PATTERN
NOT_RULING_NOW: Final[str] = g46.NOT_RULING_NOW
OTHER_LABEL: Final[str] = g46.OTHER_LABEL
SECTION: Final[str] = g46.SECTION
SYNTHETIC_PROVENANCE_DATE: Final[str] = g46.SYNTHETIC_PROVENANCE_DATE
NOT_YET_RULED: Final[str] = g46.NOT_YET_RULED

REPO_ROOT: Final[Path] = builder.REPO_ROOT
_PHASE_NAME: Final[str] = "51-closing-gate-review-packet-governed-suite-blocking-ruling"
PHASE_RELATIVE_DIR: Final[str] = f".planning/phases/{_PHASE_NAME}"
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / _PHASE_NAME
CHECKPOINT_PATH: Final[Path] = PHASE_DIR / "51-CHECKPOINT-CLOSING-GATE.md"
PACKET_PATH: Final[Path] = PHASE_DIR / "51-REVIEW-PACKET.md"
LEDGER_PATH: Final[Path] = PHASE_DIR / "51-RED-OBSERVATIONS.md"
ITEMS_CHECK_PATH: Final[Path] = PHASE_DIR / "51-ITEMS-CHECK.py.txt"

# ---------------------------------------------------------------------------------------------
# The items, fixed (D51-08, R51-03, R51-04, D51-12, D51-13)
# ---------------------------------------------------------------------------------------------

SINGLE_ITEMS: Final[tuple[str, ...]] = (
    "SELFKEY",
    "IN48",
    "P48_VERIF",
    "CR49",
    "P50_14",
    "P50_15",
    "P50_16",
    "R50_30",
    "DEBT_B6",
    "DEBT_NOOWN",
)
GROUP_ITEMS: Final[tuple[str, ...]] = (
    "G_V60_GATE",
    "G_V60_C4C5",
    "G_P47",
    "G_P48",
    "G_P49",
    "G_P50",
    "G_P4445",
)
Q11_ITEMS: Final[tuple[str, ...]] = (
    "Q_QR44_01",
    "Q_QR44_02",
    "Q_QR44_03",
    "Q_QR44_04",
    "Q_R44_98",
    "Q_R44_101",
    "Q_R44_102",
    "Q_R44_118",
)
ASK_CALLS: Final[tuple[tuple[str, ...], ...]] = (
    ("SELFKEY", "IN48", "P48_VERIF", "CR49"),
    ("P50_14", "P50_15", "P50_16", "R50_30"),
    ("DEBT_B6", "DEBT_NOOWN"),
    ("G_V60_GATE", "G_V60_C4C5", "G_P47", "G_P48"),
    ("G_P49", "G_P50", "G_P4445"),
    ("Q_QR44_01", "Q_QR44_02", "Q_QR44_03", "Q_QR44_04"),
    ("Q_R44_98", "Q_R44_101", "Q_R44_102", "Q_R44_118"),
)
ITEM_IDS: Final[tuple[str, ...]] = tuple(item for call in ASK_CALLS for item in call)

ITEM_HEADERS: Final[dict[str, str]] = {
    "SELFKEY": "Self-key",
    "IN48": "IN48",
    "P48_VERIF": "48 verif",
    "CR49": "CR49",
    "P50_14": "50-14 carry",
    "P50_15": "50-15 carry",
    "P50_16": "50-16 carry",
    "R50_30": "R50-30 rows",
    "DEBT_B6": "B6 prose",
    "DEBT_NOOWN": "No owner",
    "G_V60_GATE": "v6.0 gate",
    "G_V60_C4C5": "v6.0 C4/C5",
    "G_P47": "Phase 47",
    "G_P48": "Phase 48",
    "G_P49": "Phase 49",
    "G_P50": "Phase 50",
    "G_P4445": "44/45 debt",
    "Q_QR44_01": "QR44-01",
    "Q_QR44_02": "QR44-02",
    "Q_QR44_03": "QR44-03",
    "Q_QR44_04": "QR44-04",
    "Q_R44_98": "R44-98",
    "Q_R44_101": "R44-101",
    "Q_R44_102": "R44-102",
    "Q_R44_118": "R44-118",
}

ITEM_TITLES: Final[dict[str, str]] = {
    "SELFKEY": "The rule-(c) self-key escape carried to this gate by 50-15-SUMMARY.md",
    "IN48": "The five Info items of the Phase 48 code review",
    "P48_VERIF": "The deferred items of 48-VERIFICATION.md, under agent labels",
    "CR49": "The carried debt of 49-REVIEW-DISPOSITION.md",
    "P50_14": "The items carried to this gate by 50-14-SUMMARY.md",
    "P50_15": "The items carried to this gate by 50-15-SUMMARY.md, other than the self-key escape",
    "P50_16": "The review round 3 items carried to this gate by 50-16-SUMMARY.md",
    "R50_30": "The 50-15 threat rows that name session-scratchpad scripts",
    "DEBT_B6": "The 47-DEBT-DISPOSITION.md ids of groups B5 and B6 with owner 51 gate",
    "DEBT_NOOWN": "The 47-DEBT-DISPOSITION.md ids with owner 51 gate and no clear owner",
    "G_V60_GATE": "The v6.0 closing-gate items and their recorded outcomes",
    "G_V60_C4C5": "The v6.0 close items C4 and C5 and their recorded outcomes",
    "G_P47": "Phase 47: the ids it closed by record or fixed, and the v6.1 dispatch rule",
    "G_P48": "Phase 48: the 47-DEBT-DISPOSITION.md ids it owned and the outcomes of its rulings",
    "G_P49": "Phase 49: the 47-DEBT-DISPOSITION.md ids it owned and the outcomes of its rulings",
    "G_P50": "Phase 50: the 47-DEBT-DISPOSITION.md ids it owned and the outcomes of its rulings",
    "G_P4445": "The Phase 44 and 45 ids of groups B12 and B18 with owner 51 gate",
    "Q_QR44_01": "Orchestrator pick QR44-01",
    "Q_QR44_02": "Orchestrator pick QR44-02",
    "Q_QR44_03": "Orchestrator pick QR44-03",
    "Q_QR44_04": "Orchestrator pick QR44-04",
    "Q_R44_98": "Orchestrator pick R44-98",
    "Q_R44_101": "Orchestrator pick R44-101",
    "Q_R44_102": "Orchestrator pick R44-102",
    "Q_R44_118": "Orchestrator pick R44-118",
}

# Each item's ids, in source order, from the inventory of 51-ITEMS-CHECK.py.txt (51-02 Task 1).
# The labels WR48-04-ALIAS and SEALPATH-1..3 are agent labels for 48-VERIFICATION.md deferred
# items. R50-25 stands for the rule-(c) false positive carried as R50-25-R5-IN42-02, and R50-27
# for the self-key escape carried as R50-27-SELF-KEY (50-15-SUMMARY.md).
COVERS: Final[dict[str, tuple[str, ...]]] = {
    "SELFKEY": (
        "R50-27",
    ),
    "IN48": (
        "IN48-01", "IN48-02", "IN48-03", "IN48-04", "IN48-05",
    ),
    "P48_VERIF": (
        "WR48-04-ALIAS", "SEALPATH-1", "SEALPATH-2", "SEALPATH-3",
    ),
    "CR49": (
        "CR49-W1", "CR49-W2", "CR49-W3", "CR49-W4", "CR49-W5", "CR49-I1", "CR49-I2", "CR49-I3",
    ),
    "P50_14": (
        "CR50-I1", "CR50-I2", "CR50-I3", "CR50-I4", "CR50-I5", "R50-17", "R50-18",
    ),
    "P50_15": (
        "R50-25", "CR50R2-W1", "CR50R2-I1", "CR50R2-I2",
    ),
    "P50_16": (
        "CR50R3-W1", "CR50R3-I1", "CR50R3-I2", "CR50R3-I3",
    ),
    "R50_30": (
        "T-50-114", "T-50-115", "T-50-122",
    ),
    "DEBT_B6": (
        "CR40-21", "CR40-22", "CR40R4-16", "CR40R8-01", "CR40R8-03", "CR40R8-04",
        "The slowest shard, shard-4, ran 3586.83 s", "CR40R5-07", "CR40R5-08", "CR40R5-10",
    ),
    "DEBT_NOOWN": (
        "CR45R2-I2", "45-07 amended its own commit before any other commit",
        "The 45-07 judge waives three Phase 40 binding messages",
    ),
    "G_V60_GATE": (
        "CR45-W2", "T-45-62", "T-43-63", "T-43-64", "CR43-07", "T-44-119", "T-44-120", "T-44-118",
        "T-44-136", "ACCEPT", "DEBT_ALL",
    ),
    "G_V60_C4C5": (
        "WR41-02", "WR44-03", "CR45R3-W1", "W1", "W2", "W3", "Nyquist",
    ),
    "G_P47": (
        "R5-IN42-01", "T-43-12", "T-43-14", "T-43-52", "GC43-IN-08", "HGOV-01",
    ),
    "G_P48": (
        "CR43-08", "CR43-09", "R48-01", "R48-02", "R48-03", "R48-04", "R48-05", "R48-06", "R48-07",
        "R48-08", "R48-09", "R48-10", "R48-11", "R48-12", "R48-13",
    ),
    "G_P49": (
        "IN41-01", "IN41-02", "IN41-03", "IN41-04", "IN41-06", "IN41-07", "R2-IN42-02", "CR43-10",
        "GC43-IN-05", "GC43-IN-07", "GC43B-IN-01", "GC43B-IN-02", "GC43C-IN-01", "GC43C-IN-02",
        "GC43C-IN-03", "GC43D-IN-01", "GC43D-IN-02", "GC43D-IN-03", "GC43D-IN-04", "CR45-I1",
        "CR45-I2", "CR45-I3", "CR45-I4", "CR45-I5", "CR45R3-I1", "CR45R3-I2", "R49-01", "R49-02",
        "R49-03", "R49-04", "R49-05", "R49-06",
    ),
    "G_P50": (
        "CR40-04", "CR40-05", "CR40-06", "CR40-09", "CR40-14", "CR40-15", "CR40-16", "CR40-17",
        "CR40-18", "CR40-19", "CR40-20", "CR40R4-08", "CR40R4-09", "CR40R4-10", "CR40R4-11",
        "CR40R4-12", "CR40R4-13", "CR40R4-14", "CR40R4-15", "CR40R4-17", "CR40R7-02", "CR40R7-03",
        "CR40R7-04", "CR40R8-02", "CR40R5-03", "CR40R5-04", "CR40R5-06", "CR40R5-09", "IN41-05",
        "R5-IN42-02", "R5-IN42-03", "CR43-11", "UR44-07", "CR45R2-I1", "CR45R2-I3",
        "The 13 known failing ids are pre-existing and unchanged", "R50-01", "R50-02", "R50-03",
        "R50-04", "R50-05", "R50-06", "R50-07", "R50-08", "R50-09", "R50-10", "R50-11", "R50-12",
        "R50-13", "R50-14", "R50-15", "R50-16", "R50-19", "R50-20", "R50-21", "R50-22", "R50-23",
        "R50-24", "R50-26", "R50-28", "R50-29", "R50-30",
    ),
    "G_P4445": (
        "T-43-13", "T-43-31", "T-43-34", "T-43-38", "T-43-50", "T-43-54", "T-43-57", "T-43-68",
        "T-43-72", "T-43-77", "T-43-84", "T-43-86", "T-43-89", "R44-96", "R44-97", "R44-99",
        "R44-100", "R44-103", "R44-105", "R44-113", "R44-114", "R44-115", "R44-119", "CR45R2-W2",
        "CR45R2-W3",
    ),
    "Q_QR44_01": (
        "QR44-01",
    ),
    "Q_QR44_02": (
        "QR44-02",
    ),
    "Q_QR44_03": (
        "QR44-03",
    ),
    "Q_QR44_04": (
        "QR44-04",
    ),
    "Q_R44_98": (
        "R44-98",
    ),
    "Q_R44_101": (
        "R44-101",
    ),
    "Q_R44_102": (
        "R44-102",
    ),
    "Q_R44_118": (
        "R44-118",
    ),
}

# W4 is the developer's own CLAUDE.md swap, not agent work: disclosed, asked by no item.
DISCLOSURE_ONLY: Final[tuple[str, ...]] = ("W4",)

# R51-04, in its order: named in the G_P4445 question, asked singly by no item.
R51_04_PICKS: Final[tuple[str, ...]] = (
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

ACCEPT_LABEL: Final[str] = "Accept the outcome as recorded"
FIX_LATER_LABEL: Final[str] = "Fix in a later milestone"
RATIFY_LABEL: Final[str] = "Ratify"
REOPEN_LABEL: Final[str] = "Reopen"

OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    **{
        item: (ACCEPT_LABEL, FIX_LATER_LABEL, NOT_RULING_NOW)
        for item in SINGLE_ITEMS + GROUP_ITEMS
    },
    **{item: (RATIFY_LABEL, REOPEN_LABEL, NOT_RULING_NOW) for item in Q11_ITEMS},
}

ACCEPTED_AS_RECORDED: Final[str] = "ACCEPTED_AS_RECORDED"
FIX_LATER: Final[str] = "FIX_LATER"
RATIFIED: Final[str] = "RATIFIED"
REOPENED: Final[str] = "REOPENED"
NOT_RULED: Final[str] = "NOT_RULED"
INTENT_VALUES: Final[frozenset[str]] = frozenset(
    {ACCEPTED_AS_RECORDED, FIX_LATER, RATIFIED, REOPENED, NOT_RULED}
)

LABEL_TO_VALUE: Final[dict[str, dict[str, str]]] = {
    **{
        item: {
            ACCEPT_LABEL: ACCEPTED_AS_RECORDED,
            FIX_LATER_LABEL: FIX_LATER,
            NOT_RULING_NOW: NOT_RULED,
        }
        for item in SINGLE_ITEMS + GROUP_ITEMS
    },
    **{
        item: {RATIFY_LABEL: RATIFIED, REOPEN_LABEL: REOPENED, NOT_RULING_NOW: NOT_RULED}
        for item in Q11_ITEMS
    },
}

OPTION_DESCRIPTIONS: Final[dict[str, dict[str, str]]] = {
    **{
        item: {
            ACCEPT_LABEL: (
                f"{item}: the outcome the packet records is kept for the ids this question names."
            ),
            FIX_LATER_LABEL: (
                f"{item}: the ids this question names are recorded for a fix in a later "
                "milestone; nothing is fixed in v6.1."
            ),
            NOT_RULING_NOW: f"{item}: the ids this question names stay NOT_RULED and open.",
        }
        for item in SINGLE_ITEMS + GROUP_ITEMS
    },
    **{
        item: {
            RATIFY_LABEL: f"{item}: the pick is recorded as ratified for the one id named.",
            REOPEN_LABEL: (
                f"{item}: the pick is recorded as reopened for the one id named; nothing is "
                "changed in v6.1."
            ),
            NOT_RULING_NOW: f"{item}: the one id named stays NOT_RULED and open.",
        }
        for item in Q11_ITEMS
    },
}

# ---------------------------------------------------------------------------------------------
# The quote spans (R51-02, R51-05). Only the members of QUOTE_SPAN_EXEMPT_SWEEPS skip a span, and
# only a span between QUOTE_BEGIN and QUOTE_END; every other sweep reads the whole text. The
# tuple's membership is the only switch; no other flag widens it.
# ---------------------------------------------------------------------------------------------

QUOTE_BEGIN: Final[str] = "QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):"
QUOTE_END: Final[str] = "QUOTE END"
QUOTE_SPAN_EXEMPT_SWEEPS: tuple[str, ...] = (
    "(Recommended)",
    "PREFERENCE_RE",
    "AGENT_CONCLUSION_PATTERN",
    "assessment_problems",
    "ruling_text_problems",
)
_SPAN_RE: Final[re.Pattern[str]] = re.compile(
    re.escape(QUOTE_BEGIN) + "\n(.*?)\n" + re.escape(QUOTE_END), re.DOTALL
)


def quote_spans(text: str) -> list[str]:
    """The texts between each QUOTE_BEGIN line and the next QUOTE_END, markers excluded."""
    return _SPAN_RE.findall(text)


def outside_spans(text: str) -> str:
    """`text` with each quote span removed; the two markers stay, so they are swept too."""
    return _SPAN_RE.sub(QUOTE_BEGIN + "\n" + QUOTE_END, text)


# ---------------------------------------------------------------------------------------------
# The questions, fixed
# ---------------------------------------------------------------------------------------------


def _id_list(ids: tuple[str, ...]) -> str:
    """The ids joined by `, `; an id holding a space or a comma is double-quoted."""
    return ", ".join(f'"{ident}"' if (" " in ident or "," in ident) else ident for ident in ids)


_PICKS_SENTENCE: Final[str] = (
    "Of these ids, {picks} were orchestrator picks under R44-95 or under the standing unattended "
    "delegation, quoted in the packet. "
)


def item_question(item: str) -> str:
    """The question of a single or group item, built from its title and the ids it covers."""
    picks = ""
    if item == "G_P4445":
        picks = _PICKS_SENTENCE.format(picks=_id_list(R51_04_PICKS))
    return (
        f"{ITEM_TITLES[item]}. Ids: {_id_list(COVERS[item])}. "
        f"Sources and recorded outcomes: 51-REVIEW-PACKET.md, section {item}. {picks}"
        "Which outcome is recorded for exactly these ids? An answer covers only the ids this "
        "question names. Text typed under Other is recorded verbatim and never mapped onto an "
        "option."
    )


QUESTIONS: Final[dict[str, str]] = {
    item: item_question(item) for item in SINGLE_ITEMS + GROUP_ITEMS
}
