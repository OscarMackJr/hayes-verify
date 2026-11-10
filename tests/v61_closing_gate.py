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

import datetime
import hashlib
import json
import re
from pathlib import Path
from typing import Final

import demo3_run_request_builder as builder
import v6_closing_gate as g46
import v6_closing_packet as packet46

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
# The Q11 picks (D51-12, D51-13, R51-02, R51-05, R51-07). Each slice runs from its
# `**Question:**` line through its selection line, or is the R44-118 bullet, which has no
# question block (R51-07: R44-98 1779-1788, R44-101 1835-1846, R44-102 1865-1883, R44-104
# 1925-1946, R44-118 2213-2216). The slices are located by content anchors, never by number.
# ---------------------------------------------------------------------------------------------

Q11_SOURCE_PATH: Final[str] = (
    ".planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md"
)
R44_95_DELEGATION: Final[str] = (
    "go as far as you can, eg. gap phases, unattended using recommended options"
)
_SELECTION: Final[str] = "**Selection (orchestrator under R44-95):** "
_R44_104_ANCHORS: Final[tuple[str, str]] = (
    "**Question:** Review round 10 found",
    _SELECTION + '"Accept all four; correct the record (Recommended)"',
)
Q11_ANCHORS: Final[dict[str, tuple[str, str]]] = {
    "Q_QR44_01": _R44_104_ANCHORS,
    "Q_QR44_02": _R44_104_ANCHORS,
    "Q_QR44_03": _R44_104_ANCHORS,
    "Q_QR44_04": _R44_104_ANCHORS,
    "Q_R44_98": (
        "**Question:** PR44-03 (Info):",
        _SELECTION + '"Accept; correct the record (Recommended)"',
    ),
    "Q_R44_101": (
        "**Question:** 44-21's disclosed residual Z5:",
        _SELECTION + '"Accept as residual (Recommended)"',
    ),
    "Q_R44_102": (
        "**Question:** The draft 44-22 frame sweep",
        _SELECTION + '"Widen and narrow the claims (Recommended)"',
    ),
    "Q_R44_118": ("- R44-118 (U4):", "  recommendation as drafted."),
}
# The ruling block each Q11 item quotes; QR44-01..04 share R44-104's one selection.
Q11_SOURCE: Final[dict[str, str]] = {
    "Q_QR44_01": "R44-104",
    "Q_QR44_02": "R44-104",
    "Q_QR44_03": "R44-104",
    "Q_QR44_04": "R44-104",
    "Q_R44_98": "R44-98",
    "Q_R44_101": "R44-101",
    "Q_R44_102": "R44-102",
    "Q_R44_118": "R44-118",
}

# The verbatim slices, pinned here and held byte-equal to q11_quote by the test file.
Q11_QUOTES: Final[dict[str, str]] = {
    "R44-98": (
        "**Question:** PR44-03 (Info): on 3.13+ line 8497 skips the enumeration label-set che"
        "ck (the 3.14 set is a\n"
        "stable 7 labels) and the docstring still says \"nine\"; the independent C os.scandir"
        " reader still backs it,\n"
        "so it does not fail open. How should it be disposed?\n"
        "\n"
        "**Options:**\n"
        "- \"Accept; correct the record (Recommended)\": no code change; 44-22's SUMMARY reco"
        "rds the skip and the\n"
        "  stale \"nine\" wording as accepted, citing this selection.\n"
        "- \"Pin the 3.14 set in 44-22\": additive pin of the 7-label set for 3.14.\n"
        "\n"
        "**Selection (orchestrator under R44-95):** \"Accept; correct the record (Recommended"
        ")\""
    ),
    "R44-101": (
        "**Question:** 44-21's disclosed residual Z5: a CRLF-only change on disk to a src fil"
        "e committed with LF is\n"
        "invisible to the HEAD-blob test (it compares CR-stripped bytes). No ruling has accep"
        "ted it. Line-ending-only\n"
        "changes do not change the Python token stream or AST; any other change is still caug"
        "ht, and PR44-02's new\n"
        "test catches a stray CR. How should it be disposed?\n"
        "\n"
        "**Options:**\n"
        "- \"Accept as residual (Recommended)\": recorded as accepted, citing this selection;"
        " 44-22's SUMMARY says\n"
        "  so. No code change.\n"
        "- \"Fix in 44-22\": an additive check that every LF-committed src file is LF on disk"
        " (would fail today: 7\n"
        "  tracked src files are CRLF on disk).\n"
        "\n"
        "**Selection (orchestrator under R44-95):** \"Accept as residual (Recommended)\""
    ),
    "R44-102": (
        "**Question:** The draft 44-22 frame sweep can be evaded by match-class keyword patte"
        "rns\n"
        "(ast.MatchClass.kwd_attrs such as f_back=, f_locals=, __traceback__=, tb_frame=) on "
        "frames or exceptions\n"
        "obtained through sys._current_frames, logging.currentframe or sys.exception() (E1, E"
        "3, E4), and by dotted\n"
        "attrgetter strings such as \"f_back.f_locals\" (E2, E5; operator.attrgetter is in R4"
        "4-82's accepted class).\n"
        "The plan's claim \"no other tracked src module can read a frame or a traceback\" is "
        "therefore false. Each\n"
        "review round so far has found a further spelling; frame introspection is an open-end"
        "ed class. How should\n"
        "it be disposed?\n"
        "\n"
        "**Options:**\n"
        "- \"Widen and narrow the claims (Recommended)\": widen block 1 additively as measure"
        "d (a pattern kind for\n"
        "  MatchClass kwd_attrs naming a listed name; a string-argument match on any dot-sepa"
        "rated part of the folded\n"
        "  string; the frame-source names _current_frames, _current_exceptions, currentframe,"
        " last_traceback,\n"
        "  last_exc), with samples and RED legs E1-E5; and rewrite every claim (truths, Purpo"
        "se, Task 1 done,\n"
        "  T-44-113b/c) to say only that the listed spellings are flagged, disclosing that fr"
        "ame introspection\n"
        "  beyond them is an open-ended class accepted on the same footing as R44-82.\n"
        "- \"Widen only\": widen as above, keep the broad claim.\n"
        "- \"Narrow only\": no widening; claims limited to the listed spellings; E1-E5 accept"
        "ed as residual.\n"
        "\n"
        "**Selection (orchestrator under R44-95):** \"Widen and narrow the claims (Recommende"
        "d)\""
    ),
    "R44-104": (
        "**Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb"
        ".Pdb driven by a command\n"
        "string can walk up the stack and store into entry's namespace; the reviewer places i"
        "t inside R44-102's\n"
        "accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 4"
        "4-22-SUMMARY.md:173 says\n"
        "\"messages and paths are never sites\", but strings passed to a call are flagged (er"
        "rs toward flagging; 0\n"
        "sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped "
        "branch \"cannot pass\" a\n"
        "CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. Q"
        "R44-04:\n"
        "logging.traceback.walk_stack (R44-102 class) and a variable field string to string.F"
        "ormatter().get_field\n"
        "(R44-82 class) are not flagged. How should QR44-01..04 be disposed?\n"
        "\n"
        "**Options:**\n"
        "- \"Accept all four; correct the record (Recommended)\": no code change. QR44-01 and"
        " QR44-04 are recorded as\n"
        "  found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command "
        "strings; walk_stack;\n"
        "  variable get_field strings). QR44-02's true statement: string constants that are c"
        "all arguments are\n"
        "  checked, so a message or path passed to a call can be flagged; docstrings and non-"
        "argument strings are\n"
        "  not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a"
        " CR CR LF drift against\n"
        "  a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fa"
        "ils it, so both nodes\n"
        "  must run together. These statements supersede the inaccurate wording at 44-22-SUMM"
        "ARY.md:173 and crash\n"
        "  matrix 9157-9160.\n"
        "- \"Fix QR44-01 in 44-23\": additive block flagging imports of pdb/bdb and the name "
        "breakpoint, with RED legs.\n"
        "- \"Fix QR44-01 and QR44-03 in 44-23\": as above plus a named non-additive docstring"
        " edit.\n"
        "\n"
        "**Selection (orchestrator under R44-95):** \"Accept all four; correct the record (Re"
        "commended)\""
    ),
    "R44-118": (
        "- R44-118 (U4): keep T5 and its one new in-memory one-shot fault at the SEALED seal "
        "(reusing\n"
        "  `_raise_planted_uncoded_error` and `crashing_seam`), so the RAISED residue is driv"
        "en end to end; the\n"
        "  fault-only reachability stays recorded as accepted under R44-110 (T-44-136). The p"
        "lanner's\n"
        "  recommendation as drafted."
    ),
}


def q11_quote(item: str) -> str:
    """The slice of the Q11 source as committed at HEAD, decoded UTF-8."""
    text = packet46.blob_at(REPO_ROOT, "HEAD", Q11_SOURCE_PATH).decode("utf-8")
    start, end = Q11_ANCHORS[item]
    return packet46.slice_quote(text, start, packet46.through(end))


def q11_question(item: str) -> str:
    """The pick, one sentence for QR44-01..04, the verbatim span, and the question."""
    pick = COVERS[item][0]
    lead = (
        f"{pick}, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, "
        "section Q11)."
    )
    if Q11_SOURCE[item] == "R44-104":
        lead += f" {pick} is one of four ids accepted by the one selection R44-104 quoted below."
    quote = Q11_QUOTES[Q11_SOURCE[item]]
    return f"{lead}\n{QUOTE_BEGIN}\n{quote}\n{QUOTE_END}\nRatify or reopen this pick?"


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
    item: q11_question(item) if item in Q11_ITEMS else item_question(item)
    for item in ITEM_IDS
}


# ---------------------------------------------------------------------------------------------
# 51-03: the checkpoint record grammar (HGATE-04), copy-adapted from tests/v6_closing_gate.py
# (Phase 46, lines 287-1100) so that every function reads this module's ITEM_IDS, QUESTIONS,
# OFFERED_OPTIONS and COVERS. Single-select only: no multi-select, pair or conditional item
# (D51-11). The names below bound from the Phase 46 module are its re-exports of the Phase 38
# helper (constants, the notes encoding and the LF writer); none reads Phase 46's ITEM_IDS.
# ---------------------------------------------------------------------------------------------

EM_DASH: Final[str] = g46.EM_DASH
RULING_HEADING_RE: Final[re.Pattern[str]] = g46.RULING_HEADING_RE
NOTES_ENCODING: Final[str] = g46.NOTES_ENCODING
NOT_REPRESENTABLE: Final[str] = g46.NOT_REPRESENTABLE
NotesNotRepresentableError = g46.NotesNotRepresentableError
encode_notes = g46.encode_notes
decode_notes = g46.decode_notes
write_lf = g46.write_lf

# Typed text under Other is recorded as FREE_TEXT_RECORDED and never mapped onto an option.
FREE_TEXT_RECORDED: Final[str] = "FREE_TEXT_RECORDED"
# The values that close the ids an item covers (closed_ids). NOT_RULED and FREE_TEXT_RECORDED
# close nothing.
CLOSING_VALUES: Final[frozenset[str]] = frozenset(
    {ACCEPTED_AS_RECORDED, FIX_LATER, RATIFIED, REOPENED}
)

PACKET_RELATIVE_PATH: Final[str] = f"{PHASE_RELATIVE_DIR}/51-REVIEW-PACKET.md"
NOT_YET_ASKED: Final[str] = "NOT YET ASKED"
RULING_HEADING_LINE: Final[str] = "### Developer Ruling"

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
_QUESTION_PREFIX: Final[str] = "**Question as asked:** "
_OPTIONS_PREFIX: Final[str] = "**Options offered, in order:** "
_QUESTION_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*Question as asked:\*\* (.*)$")
_OPTIONS_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*Options offered, in order:\*\* (.*)$")
_PRESENTED_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*Presented in:\*\*")
_COVERS_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*Covers ids:\*\*")
_NOTES_LABEL: Final[str] = "**Free-text notes (verbatim):** "
# A ruling line holds one of these labels with no letter before it; a mention after a word is not.
_RULING_LINE_PREFIXES: Final[tuple[str, ...]] = (
    "**Option selected (verbatim):**",
    "**Free-text notes (verbatim):**",
    "**Provenance:**",
    "**Options selected (verbatim):**",
)
_HEADER_RULING_PROBLEM: Final[str] = "record: ruling line outside every item's ruling body"

MALFORMED: Final[str] = "MALFORMED"
MALFORMED_PROBLEM: Final[str] = (
    "record: item headings are not exactly the pinned items, each once (state MALFORMED)"
)
ASKED_HEAD_PROBLEM: Final[str] = (
    "{item}: ruled item's lines before its ruling heading differ from the asked skeleton's"
)
RULED_SHAPE_PROBLEM: Final[str] = (
    "{item}: ruled item's block is not its ruling heading, a blank line and its body lines"
)


def _expected_options_line(item: str) -> str:
    return "; ".join(f"`{label}`" for label in OFFERED_OPTIONS[item])


def covers_line(item: str) -> str:
    """The item's Covers ids line: its COVERS ids joined by `, ` (an id holding a space or a comma
    double-quoted, as in its question)."""
    return f"**Covers ids:** {_id_list(COVERS[item])}"


def _normalise(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def agent_authored_checkpoint_text(text: str) -> str:
    """The parts of a record written by code: the header, each item heading, each `Presented in`
    line and each `Covers ids` line. Question and option lines and every ruling section are
    dropped."""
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
        if not seen_item or _PRESENTED_LINE_RE.match(line) or _COVERS_LINE_RE.match(line):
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


def _question_region(lines: list[str], block: tuple[int, int]) -> str | None:
    """The recorded question of a block. A Q11 question spans several lines, so the question runs
    from the `Question as asked` line to the line before the blank line that precedes the
    `Options offered` line (or is that one line when no options line follows)."""
    start, end = block
    at = next((i for i in range(start, end) if _QUESTION_LINE_RE.match(lines[i])), None)
    if at is None:
        return None
    first = _QUESTION_LINE_RE.match(lines[at])
    assert first is not None
    options = next((i for i in range(at + 1, end) if _OPTIONS_LINE_RE.match(lines[i])), None)
    if options is None:
        return first.group(1)
    stop = options - 1 if options - 1 > at and lines[options - 1] == "" else options
    return "\n".join([first.group(1), *lines[at + 1 : stop]])


def asked_question(text: str, item: str) -> str | None:
    """The item's recorded question, or None while it still reads NOT YET ASKED."""
    lines = _normalise(text).split("\n")
    block = _item_blocks(lines).get(item)
    if block is None:
        return None
    question = _question_region(lines, block)
    if question is None or question.strip() == NOT_YET_ASKED:
        return None
    return question


def offered_labels(text: str, item: str) -> tuple[str, ...] | None:
    line = _item_line(text, item, _OPTIONS_LINE_RE)
    if line is None or line.strip() == NOT_YET_ASKED:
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
    """True when the lower-cased line holds one of the ruling labels, lower-cased, with no letter
    before its first occurrence, whatever else (space, tab, marker, BOM) precedes it."""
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
        if body.strip() == NOT_YET_RULED:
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
        elif provenance_date(bodies.get(item, "")) is None:
            problems.append(PROVENANCE_SENTENCE_PROBLEM.format(item=item))
    problems.extend(_misplaced_ruling_problems(lines))
    return problems


# A ruled body's provenance is exactly the sentence apply_answers writes, with a calendar date.
_ORCHESTRATOR_PROVENANCE_RE: Final[re.Pattern[str]] = re.compile(
    r"\*\*Provenance:\*\* Asked by the orchestrator's own AskUserQuestion in the main session "
    r"on ([0-9]{4}-[0-9]{2}-[0-9]{2}); not relayed through any subagent\."
)
PROVENANCE_SENTENCE_PROBLEM: Final[str] = (
    "{item}: provenance is not the orchestrator's AskUserQuestion sentence with a calendar date"
)


def provenance_date(body: str) -> str | None:
    """The date of a ruling body's one provenance line when that line is exactly the
    orchestrator's AskUserQuestion sentence with a calendar date; None otherwise (no such line,
    two of them, agent text, or a date that is no calendar day)."""
    found = [line for line in _body_lines(body) if line.startswith("**Provenance:**")]
    match = _ORCHESTRATOR_PROVENANCE_RE.fullmatch(found[0]) if len(found) == 1 else None
    if match is None:
        return None
    try:
        datetime.date.fromisoformat(match.group(1))
    except ValueError:
        return None
    return match.group(1)


def checkpoint_state(text: str) -> str:
    """MALFORMED when the item headings are not exactly ITEM_IDS, each once (an empty or
    truncated text, a duplicated heading). Else NOT_PERFORMED only when every item has a ruling
    body equal to the sentinel and no ruling line lies outside its item's ruling body, else
    PERFORMED (CLAUDE.md Human checkpoints: until a ruling exists, the record reads not
    performed)."""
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
    "This record was written by an agent and holds no ruling.",
    "Only the orchestrator writes a ruling field, verbatim from its own AskUserQuestion.",
    "The record is committed alone.",
    "A partial ruling closes only the ids its answered questions name.",
    "This checkpoint is never auto-approvable, whatever `workflow.auto_advance` says.",
    "Until this checkpoint is performed, this record says that it has not been performed.",
    "No answer starts or prepares a run.",
)


def _skeleton_header() -> list[str]:
    s = HEADER_STATEMENTS
    return [
        "# Phase 51 -- HGATE-04 Closing Gate Checkpoint Record",
        "",
        (
            "**What this record is (HGATE-04).** The committed record of Phase 51's blocking "
            "checkpoint, the v6.1 closing gate. It holds "
            f"{len(ITEM_IDS)} items, asked in {len(ASK_CALLS)} fixed calls of at most four "
            f"items: {', '.join(ITEM_IDS)}. Each item covers exactly the ids on its Covers ids "
            f"line. {s[6]}"
        ),
        "",
        (
            f"**{s[0]}** Every field below reading `{NOT_YET_ASKED}` or `{NOT_YET_RULED}` was "
            f"left that way by the code that wrote this skeleton. {s[5]}"
        ),
        "",
        (
            f"**{s[1]}** The orchestrator, never a subagent, asks each call in the main session. "
            "After each answer it alone writes the item's question as asked, its options offered "
            "in order and the three lines under its Developer Ruling heading, exactly as "
            "AskUserQuestion returned them. Text typed under Other is recorded verbatim and is "
            "never mapped onto an offered option. It is stored on one line in the escaped form "
            f"{NOTES_ENCODING}; text that cannot be stored is recorded as {NOT_REPRESENTABLE}."
        ),
        "",
        (
            f"**{s[2]}** Once answered, it is committed by itself, with an explicit path, before "
            "any tracking file is touched."
        ),
        "",
        (
            f"**{s[3]}** An item not asked stays `{NOT_YET_ASKED}` and `{NOT_YET_RULED}`. An "
            "item answered Not ruling now closes none of its ids; they stay open and carry "
            "forward."
        ),
        "",
        (
            f"**{s[4]}** An executor that reaches the checkpoint task halts and returns; it does "
            "not call AskUserQuestion and does not write to this file."
        ),
        "",
        (
            "**Where the material lives.** Every question exactly as it is asked, with its "
            f"sources, is in `{PACKET_RELATIVE_PATH}`, section by section."
        ),
        "",
    ]


def render_checkpoint_skeleton() -> str:
    """The unruled record: header, then per item its heading, `Presented in`, `Covers ids`, the
    question and options lines reading NOT YET ASKED, and the ruling heading over the sentinel."""
    lines = _skeleton_header()
    for item in ITEM_IDS:
        lines += [
            _heading_line(item),
            "",
            f"**Presented in:** 51-REVIEW-PACKET.md {SECTION} {item}",
            "",
            covers_line(item),
            "",
            f"{_QUESTION_PREFIX}{NOT_YET_ASKED}",
            "",
            f"{_OPTIONS_PREFIX}{NOT_YET_ASKED}",
            "",
            RULING_HEADING_LINE,
            "",
            NOT_YET_RULED,
            "",
        ]
    return "\n".join(lines)


def _blocks_of(text: str) -> dict[str, list[str]]:
    lines = _normalise(text).split("\n")
    return {item: lines[s:e] for item, (s, e) in _item_blocks(lines).items()}


def _head(block: list[str]) -> list[str] | None:
    """The lines of an item block before its first ruling heading; None with no ruling heading."""
    ruling = next((i for i, line in enumerate(block) if RULING_HEADING_RE.match(line)), None)
    return None if ruling is None else block[:ruling]


def asked_head(item: str) -> list[str]:
    """The skeleton's lines of `item` before its ruling heading, with the question (one or more
    lines) and the options line in the form `apply_answers` writes them."""
    head = _head(_blocks_of(render_checkpoint_skeleton())[item]) or []
    out: list[str] = []
    for line in head:
        if _QUESTION_LINE_RE.match(line):
            out.extend(f"{_QUESTION_PREFIX}{QUESTIONS[item]}".split("\n"))
            continue
        if _OPTIONS_LINE_RE.match(line):
            line = f"{_OPTIONS_PREFIX}{_expected_options_line(item)}"
        out.append(line)
    return out


def _ruled_head_problems(item: str, block: list[str]) -> list[str]:
    """One problem when a ruled item's block, before its ruling heading, is not `asked_head`."""
    if _head(block) != asked_head(item):
        return [ASKED_HEAD_PROBLEM.format(item=item)]
    return []


def _ruled_shape_problems(item: str, block: list[str]) -> list[str]:
    """One problem when a ruled item's block, from its ruling heading on, differs from the shape
    rebuilt from its own non-blank body lines."""
    head = _head(block)
    if head is None:
        return []
    rest = block[len(head):]
    body = [line for line in rest[1:] if line.strip()]
    if rest != [RULING_HEADING_LINE, "", *body, ""]:
        return [RULED_SHAPE_PROBLEM.format(item=item)]
    return []


def record_problems(text: str) -> list[str]:
    """Problems of a record against the code-built skeleton. Holds over the skeleton and over any
    ruled form: only an item that is not ruled must equal its skeleton block, and a ruled item's
    lines before its ruling heading (Presented in, Covers ids, question, options) must equal the
    pinned asked form."""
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
        ruled = selections.get(item) is not None
        if not ruled and item in found and found[item] != expected[item]:
            problems.append(f"{item}: unruled item differs from the skeleton's block")
        if ruled and item in found:
            problems.extend(_ruled_head_problems(item, found[item]))
            problems.extend(_ruled_shape_problems(item, found[item]))
    return problems


class RulingPresentError(RuntimeError):
    """The target file already holds a ruling, or is not the skeleton; it is left untouched."""


def write_skeleton(path: Path = CHECKPOINT_PATH) -> None:
    """Write the skeleton, refusing to overwrite a file that holds anything but the unruled
    record: an existing file is left untouched unless it is the skeleton byte for byte."""
    if path.exists():
        data = path.read_bytes()
        if data != render_checkpoint_skeleton().encode("utf-8"):
            raise RulingPresentError(f"{path.name} is not the skeleton byte for byte")
    write_lf(path, render_checkpoint_skeleton())


# ---------------------------------------------------------------------------------------------
# Selection kinds, recorded values and the ids a record closes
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
    answer on every item."""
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
    OTHER_FREE_TEXT; NOT_RULED otherwise. Typed text is never mapped onto an option."""
    kind = selection_kind(text, item)
    if kind == OFFERED_OPTION:
        return LABEL_TO_VALUE[item][ruled_selection(text)[item]]
    if kind == OTHER_FREE_TEXT:
        return FREE_TEXT_RECORDED
    return NOT_RULED


def closed_ids(text: str) -> frozenset[str]:
    """The union of COVERS[item] over the items whose recorded value is one of CLOSING_VALUES. An
    item answered Not ruling now, an unasked item and a FREE_TEXT_RECORDED item close nothing; a
    partial ruling closes only the ids its answered questions name. Pure."""
    return frozenset(
        ident
        for item in ITEM_IDS
        if ruled_value(text, item) in CLOSING_VALUES
        for ident in COVERS[item]
    )


def free_text_items(text: str) -> tuple[str, ...]:
    """The items recorded FREE_TEXT_RECORDED, in ITEM_IDS order: listed for the developer as
    recorded text, never mapped onto an option and never closing an id."""
    return tuple(item for item in ITEM_IDS if ruled_value(text, item) == FREE_TEXT_RECORDED)


# ---------------------------------------------------------------------------------------------
# apply_answers: Phase 46's signature and behaviour, single-select items only
# ---------------------------------------------------------------------------------------------

# The first day a Phase 51 ruling can be asked: the date the phase context was gathered
# (51-CONTEXT.md, 2026-11-07). A real ruling is dated from here to today.
PHASE_OPENING_DATE: Final[str] = "2026-11-07"
_DATE_RE: Final[re.Pattern[str]] = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")

SINGLE_SELECT_SHAPE_REFUSAL: Final[str] = (
    "{item}: a single-select answer is (one label, typed text or None)"
)


class AnswerRefusedError(ValueError):
    """An answer set that cannot be applied; nothing is returned or written."""


def _today() -> str:
    """The later of the local and the UTC calendar date, so that neither clock reads ahead."""
    local = datetime.datetime.now(datetime.UTC).astimezone().date()
    utc = datetime.datetime.now(datetime.UTC).date()
    return max(local, utc).isoformat()


def in_ruling_window(date: str) -> bool:
    """True when the ISO date lies from PHASE_OPENING_DATE to today, both included."""
    return PHASE_OPENING_DATE <= date <= _today()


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
    # The rehearsal's own date, or a date in the ruling window (gate_problems refuses the
    # rehearsal's date on a record read as a ruling).
    if asked_on != SYNTHETIC_PROVENANCE_DATE and not in_ruling_window(asked_on):
        raise AnswerRefusedError("asked_on is before PHASE_OPENING_DATE or after today")


def _notes_line_for(item: str, label: str, typed: str | None, flagged: bool) -> str:
    """The right-hand side of the notes line, or AnswerRefusedError."""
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
    """A new text in which each named item's question, options line and ruling body are filled:
    the label verbatim, typed text through `encode_notes`, the provenance line with `asked_on`.
    Pure; refuses with `AnswerRefusedError` before changing anything, and never overwrites an
    item that is already ruled. Each item takes one label (single-select only)."""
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
        if not isinstance(label, str):
            raise AnswerRefusedError(SINGLE_SELECT_SHAPE_REFUSAL.format(item=item))
        if item not in blocks:
            raise AnswerRefusedError(f"{item}: item heading is duplicated or missing")
        if not _is_unruled(bodies.get(item)):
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
            if RULING_HEADING_RE.match(line):
                body = _ruled_body(answers[item][0], notes_lines[item], asked_on)
                out += [line, "", body, ""]
                in_ruling = True
                continue
            if in_ruling:
                continue
            if _QUESTION_LINE_RE.match(line):
                out.extend(f"{_QUESTION_PREFIX}{QUESTIONS[item]}".split("\n"))
                continue
            if _OPTIONS_LINE_RE.match(line):
                line = f"{_OPTIONS_PREFIX}{_expected_options_line(item)}"
            out.append(line)
        lines[start:end] = out
    return "\n".join(lines)


# ---------------------------------------------------------------------------------------------
# 51-03 Task 2: the gate predicate (HGATE-04, SC4) and the in-memory rehearsal (gate-plan traps
# 2-3). A ruling and a rehearsal are told apart: a rehearsal is dated SYNTHETIC_PROVENANCE_DATE
# and its typed text carries REHEARSAL_TEXT; a ruling is dated inside the ruling window.
# ---------------------------------------------------------------------------------------------

REHEARSAL_TEXT: Final[str] = "TEST INPUT -- not a developer statement"
NOT_ASKED_PROBLEM: Final[str] = "{item}: not asked"
ASKED_NOT_ANSWERED_PROBLEM: Final[str] = "{item}: asked, not answered"
PROVENANCE_NOT_RELAYED: Final[str] = "{item}: provenance not relayed"
REHEARSAL_TEXT_PROBLEM: Final[str] = "record: the rehearsal tag REHEARSAL_TEXT is present"


def _answered(text: str, item: str) -> bool:
    """True when the item's ruling body opens with its option line."""
    return ruled_selection(text).get(item) is not None


def _unasked_problems(text: str) -> list[str]:
    """Each item not asked, or asked and not answered, in ITEM_IDS order."""
    problems: list[str] = []
    for item in ITEM_IDS:
        if asked_question(text, item) is None:
            problems.append(NOT_ASKED_PROBLEM.format(item=item))
        elif not _answered(text, item):
            problems.append(ASKED_NOT_ANSWERED_PROBLEM.format(item=item))
    return problems


def _relay_problems(text: str, rehearsal: bool) -> list[str]:
    """Each answered item whose provenance is not the orchestrator's AskUserQuestion sentence
    with a calendar date, or whose date is not one this reading accepts: with `rehearsal` only
    SYNTHETIC_PROVENANCE_DATE; otherwise a date in the ruling window, never the synthetic one."""
    bodies = _item_bodies(text)
    problems: list[str] = []
    for item in ITEM_IDS:
        if not _answered(text, item):
            continue
        date = provenance_date(bodies.get(item, ""))
        if rehearsal:
            relayed = date == SYNTHETIC_PROVENANCE_DATE
        else:
            relayed = (
                date is not None and date != SYNTHETIC_PROVENANCE_DATE and in_ruling_window(date)
            )
        if not relayed:
            problems.append(PROVENANCE_NOT_RELAYED.format(item=item))
    return problems


def gate_problems(text: str, *, rehearsal: bool = False) -> list[str]:
    """The gate predicate: record_problems, then one `<item>: not asked` per item still NOT YET
    ASKED (or `asked, not answered`), then one `<item>: provenance not relayed` per answered item
    whose provenance is not the orchestrator's own AskUserQuestion with an accepted date, then
    (unless `rehearsal`) the REHEARSAL_TEXT tag. Non-empty on the skeleton (25 `not asked`) and on
    any partial record; `[]` only when every item carries a relayed answer. `Not ruling now`
    answers still give `[]`: they are recorded, and close nothing (closed_ids). `rehearsal=True`
    is the in-memory rehearsal's reading only and accepts only SYNTHETIC_PROVENANCE_DATE; the real
    reading never accepts it. Pure apart from the calendar date; it reads no file."""
    problems = record_problems(text) + _unasked_problems(text) + _relay_problems(text, rehearsal)
    if not rehearsal and REHEARSAL_TEXT in text:
        problems.append(REHEARSAL_TEXT_PROBLEM)
    return problems


# The rehearsal. Every answer below is a synthetic test input, never a developer statement and
# never written to disk: it is applied through apply_answers, call by call, to
# render_checkpoint_skeleton() with SYNTHETIC_PROVENANCE_DATE.

REHEARSAL_FORMS: Final[tuple[str, ...]] = (
    "all-accept",
    "all-decline",
    "all-not-ruling",
    "partial",
    "other-free-text",
)
# other-free-text answers one single, one group and one Q11 item with Other.
OTHER_FREE_TEXT_ITEMS: Final[tuple[str, ...]] = ("SELFKEY", "G_P47", "Q_R44_102")


def rehearsal_typed_text(item: str) -> str:
    """Typed text with a double quote, a backslash and a non-ASCII letter, tagged with its item."""
    return (
        f'{REHEARSAL_TEXT} on {item}, with a "quote", a ' + chr(92) + " backslash and the letter "
        + chr(0xE9)
    )


def _first_label(item: str) -> str:
    return OFFERED_OPTIONS[item][0]


def rehearsal_answers(name: str) -> dict[str, tuple[str, str | None]]:
    """The answers of the rehearsed form `name`, one of REHEARSAL_FORMS."""
    if name == "all-accept":
        return {item: (_first_label(item), None) for item in ITEM_IDS}
    if name == "all-decline":
        return {item: (OFFERED_OPTIONS[item][1], None) for item in ITEM_IDS}
    if name == "all-not-ruling":
        return {item: (NOT_RULING_NOW, None) for item in ITEM_IDS}
    if name == "partial":
        return {item: (_first_label(item), None) for call in ASK_CALLS[:2] for item in call}
    if name == "other-free-text":
        answers: dict[str, tuple[str, str | None]] = {
            item: (_first_label(item), None) for item in ITEM_IDS
        }
        answers.update(
            {item: (OTHER_LABEL, rehearsal_typed_text(item)) for item in OTHER_FREE_TEXT_ITEMS}
        )
        return answers
    raise KeyError(name)


def rehearse(name: str) -> str:
    """The form `name` applied to render_checkpoint_skeleton() through apply_answers only, call
    by call in ASK_CALLS order, as the orchestrator would ask. In memory only. Every form is dated
    SYNTHETIC_PROVENANCE_DATE, so `gate_problems` reports it unless read with `rehearsal=True`."""
    answers = rehearsal_answers(name)
    text = render_checkpoint_skeleton()
    for call in ASK_CALLS:
        part = {item: answers[item] for item in call if item in answers}
        if part:
            text = apply_answers(text, part, asked_on=SYNTHETIC_PROVENANCE_DATE)
    return text


# ---------------------------------------------------------------------------------------------
# 51-04 Task 1: SC4 over committed trees (D46-08, D46-09 carried) and the no-action rule
# (CLAUDE.md Scope). Nothing here reads the working tree: CLAUDE.md is compared as committed
# blobs at named commits only.
# ---------------------------------------------------------------------------------------------

OPENING_COMMIT: Final[str] = "1e84ed5e898910dccc3bcb19511db861d0011ad7"
CLAUDE_COMMITTED_SHA256: Final[str] = (
    "615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1"
)
CLAUDE_COMMITTED_BYTES: Final[int] = 9477
CLAUDE_RELATIVE_PATH: Final[str] = "CLAUDE.md"


def claude_md_problems(opening: str, later: str) -> list[str]:
    """Problems of CLAUDE.md as committed at `opening` and at `later` (a commit or HEAD): the two
    blobs differ, or either blob's SHA-256 or byte count is not the pin. Reads committed blobs
    with `blob_at` only, never the working tree."""
    blobs = {
        commit: packet46.blob_at(REPO_ROOT, commit, CLAUDE_RELATIVE_PATH)
        for commit in (opening, later)
    }
    problems: list[str] = []
    if blobs[opening] != blobs[later]:
        problems.append(f"CLAUDE.md: the blob at {later} differs from the blob at {opening}")
    for commit in dict.fromkeys((opening, later)):
        blob = blobs[commit]
        if hashlib.sha256(blob).hexdigest() != CLAUDE_COMMITTED_SHA256:
            problems.append(f"CLAUDE.md: the sha256 at {commit} is not the pinned digest")
        if len(blob) != CLAUDE_COMMITTED_BYTES:
            problems.append(
                f"CLAUDE.md: {len(blob)} bytes at {commit}, pinned {CLAUDE_COMMITTED_BYTES}"
            )
    return problems


# Whole words no offered label or description may hold outside a quote span; compared without
# case. A recorded value must be one of INTENT_VALUES.
RUN_ACTION_WORDS: tuple[str, ...] = (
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


def _action_word_hits(text: str) -> list[str]:
    scope = outside_spans(text)
    return [
        word
        for word in RUN_ACTION_WORDS
        if re.search(r"\b" + re.escape(word) + r"\b", scope, re.IGNORECASE) is not None
    ]


def no_action_problems(options, descriptions, values) -> list[str]:
    """Pure: each label or description holding a RUN_ACTION_WORDS word outside a quote span, and
    each value outside INTENT_VALUES."""
    problems = [
        f"label {label!r}: holds {word!r}" for label in options for word in _action_word_hits(label)
    ]
    problems += [
        f"description {text!r}: holds {word!r}"
        for text in descriptions
        for word in _action_word_hits(text)
    ]
    problems += [
        f"value {value!r}: not an intent value" for value in values if value not in INTENT_VALUES
    ]
    return problems


# ---------------------------------------------------------------------------------------------
# 51-04 Task 2: F read from committed records, and the record committed alone after exactly the
# two post-F commits (D51-04, D51-05, D51-06, HGATE-04). F is never read from a moving HEAD: it
# is the run commit the committed measurement record names, or, on the D51-06 mismatch path,
# the one `**Run commit F:**` line of the committed mismatch record.
# ---------------------------------------------------------------------------------------------

CHECKPOINT_RELATIVE_PATH: Final[str] = f"{PHASE_RELATIVE_DIR}/51-CHECKPOINT-CLOSING-GATE.md"
MEASURE_RELATIVE_PATH: Final[str] = ".planning/suite-runtime/SUITE-MEASURE-PHASE-51.json"
MISMATCH_RELATIVE_PATH: Final[str] = f"{PHASE_RELATIVE_DIR}/51-SUITE-MISMATCH.md"
EMS_RECORD_RELATIVE_PATH: Final[str] = f"{PHASE_RELATIVE_DIR}/51-EMS-RECORD.md"
# The records commit between EMS record 2 and R touches a non-empty subset of these.
RECORDS_PATHS: Final[frozenset[str]] = frozenset(
    {MEASURE_RELATIVE_PATH, PACKET_RELATIVE_PATH, MISMATCH_RELATIVE_PATH}
)
RUN_COMMIT_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Run commit F:\*\* ([0-9a-f]{40})$", re.MULTILINE
)
_HEX40_RE: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")
FREEZE_UNREAD_PROBLEM: Final[str] = (
    "record: ruled, but no freeze commit F is read from the committed records"
)
RECORD_ABSENT_PROBLEM: Final[str] = f"{CHECKPOINT_RELATIVE_PATH}: absent at HEAD"


class FreezeCommitError(ValueError):
    """The committed mismatch record names F on more than one line."""


def _run_commit_of(measure: bytes) -> str | None:
    """`runs[-1]["run_commit"]` of a measurement record's bytes when it is 40 lowercase hex."""
    try:
        record = json.loads(measure.decode("utf-8"))
        commit = record["runs"][-1]["run_commit"]
    except (UnicodeDecodeError, ValueError, KeyError, IndexError, TypeError):
        return None
    if isinstance(commit, str) and _HEX40_RE.fullmatch(commit) is not None:
        return commit
    return None


def freeze_commit_from(measure: bytes | None, mismatch: bytes | None) -> str | None:
    """Pure: F from the measurement record's bytes, else from the mismatch record's one
    `**Run commit F:**` line, else None. Two or more such lines raise FreezeCommitError."""
    if measure is not None:
        commit = _run_commit_of(measure)
        if commit is not None:
            return commit
    if mismatch is None:
        return None
    found = RUN_COMMIT_LINE_RE.findall(mismatch.decode("utf-8", errors="replace"))
    if len(found) > 1:
        raise FreezeCommitError(f"the run commit F is recorded on {len(found)} lines, not one")
    return found[0] if found else None


def _committed_blob(commit: str, path: str) -> bytes | None:
    """The bytes of `path` committed at `commit` (a full commit), or None when it is absent."""
    code, _ = packet46._run_git(str(REPO_ROOT), "cat-file", "-e", f"{commit}:{path}")
    if code != 0:
        return None
    return packet46.blob_at(REPO_ROOT, commit, path)


def freeze_commit() -> str | None:
    """F as the committed records at HEAD name it (freeze_commit_from), never HEAD itself."""
    head = packet46.head_commit(REPO_ROOT)
    return freeze_commit_from(
        _committed_blob(head, MEASURE_RELATIVE_PATH), _committed_blob(head, MISMATCH_RELATIVE_PATH)
    )


ChainRow = tuple[str, tuple[str, ...], frozenset[str]]


def ruling_commit_problems(
    chain: list[ChainRow],
    record: str,
    ems_record: str,
    records_paths: frozenset[str],
) -> list[str]:
    """Pure. `chain` is F's own `(sha, parents, files)` row, then each commit after F to HEAD,
    oldest first. F holds `ems_record` alone (EMS record 1); the first commit after F holds
    `ems_record` alone (EMS record 2); the second (the records commit) a non-empty subset of
    `records_paths`; the third is R, the first commit after F that changes `record`: it holds
    `record` alone and has one parent, the records commit. Each commit up to R has the one before
    it as its only parent. Any other commit between F and R is a problem; commits after R
    (tracking, SUMMARYs) are not examined."""
    # Correction (CR51-C3, R51-23): a commit after R that changes the record is a problem.
    # CR51R2-I4 (R51-44): "not examined" is superseded; every later touch is, R51-42 pins the blob.
    if not chain:
        return ["chain: no freeze commit F"]
    freeze, after = chain[0], chain[1:]
    problems: list[str] = []
    if freeze[2] != frozenset({ems_record}):
        problems.append(
            f"F {freeze[0][:10]}: touches {sorted(freeze[2])}, not the EMS record alone"
        )
    ruling = next((i for i, row in enumerate(after) if record in row[2]), None)
    if ruling is None:
        return [*problems, "R: no commit after F changes the record"]
    before, r_row = after[:ruling], after[ruling]
    if len(before) != 2:
        problems.append(f"{len(before)} commits between F and R, not exactly two")
    if before and before[0][2] != frozenset({ems_record}):
        problems.append(f"{before[0][0][:10]}: the first commit after F is not EMS record 2 alone")
    if len(before) >= 2 and not (before[1][2] and before[1][2] <= records_paths):
        problems.append(f"{before[1][0][:10]}: the second commit after F is not a records commit")
    problems += [f"{row[0][:10]}: an extra commit between F and R" for row in before[2:]]
    previous = freeze[0]
    for row in before:
        if row[1] != (previous,):
            problems.append(f"{row[0][:10]}: its only parent is not {previous[:10]}")
        previous = row[0]
    if r_row[2] != frozenset({record}):
        problems.append(f"R {r_row[0][:10]}: touches {sorted(r_row[2])}, not the record alone")
    if len(r_row[1]) != 1:
        problems.append(f"R {r_row[0][:10]}: has {len(r_row[1])} parents, not one")
    if r_row[1] != (previous,):
        problems.append(f"R {r_row[0][:10]}: its only parent is not {previous[:10]}")
    # CR51-C3 (R51-23), Phase 46's last-touch rule: R is the only commit after F that may change
    # the record. Every later commit that changes it is a problem, whatever else it changes.
    if LATER_RECORD_RULE_ARMED:
        problems += [
            f"{row[0][:10]}: changes the record after R"
            for row in after[ruling + 1 :]
            if record in row[2]
        ]
    return problems


def _commit_row(sha: str) -> ChainRow:
    listed = packet46._git_out(REPO_ROOT, "rev-list", "--parents", "-n", "1", sha)
    parents = tuple(listed.decode("ascii").split()[1:])
    names = packet46._git_out(REPO_ROOT, "diff-tree", "--no-commit-id", "--name-only", "-r", sha)
    files = frozenset(line for line in names.decode("utf-8").split("\n") if line)
    # CR51R2-C2 (R51-42, R51-46): a merge's one-commit diff-tree prints nothing, so its files are
    # read as the two-tree diff against its first parent. A single-parent row is untouched.
    if FIRST_PARENT_FILES_ARMED and len(parents) > 1:
        names = packet46._git_out(
            REPO_ROOT, "diff-tree", "--no-commit-id", "--name-only", "-r", parents[0], sha
        )
        files = frozenset(line for line in names.decode("utf-8").split("\n") if line)
    return sha, parents, files


def committed_ruling_problems() -> list[str]:
    """`[]` while the record at HEAD is the unruled skeleton byte for byte. Otherwise a problem
    when the record is absent at HEAD or no F is read from the committed records, else
    ruling_commit_problems over F and the commits from F to HEAD, built with git."""
    # Correction (CR51-C3, R51-23): a skeleton at HEAD after a ruled record is a problem.
    head = packet46.head_commit(REPO_ROOT)
    recorded = _committed_blob(head, CHECKPOINT_RELATIVE_PATH)
    if recorded is None:
        return [RECORD_ABSENT_PROBLEM]
    if SKELETON_REVERT_RULE_ARMED and recorded == render_checkpoint_skeleton().encode("utf-8"):
        return _skeleton_at_head_problems(head)
    if recorded == render_checkpoint_skeleton().encode("utf-8"):
        return []
    try:
        freeze = freeze_commit()
    except FreezeCommitError as error:
        return [f"record: ruled, but {error}"]
    if freeze is None:
        return [FREEZE_UNREAD_PROBLEM]
    after = packet46._git_out(
        REPO_ROOT, "rev-list", "--reverse", "--topo-order", f"{freeze}..{head}"
    )
    shas = [freeze, *after.decode("ascii").split()]
    chain = [_commit_row(sha) for sha in shas]
    # CR51R2-C2 (R51-42): the record's blob at HEAD must be the blob R committed.
    pinned = _record_blob_pin_problems(chain, head)
    if pinned:
        return [
            *ruling_commit_problems(
                chain, CHECKPOINT_RELATIVE_PATH, EMS_RECORD_RELATIVE_PATH, RECORDS_PATHS
            ),
            *pinned,
        ]
    return ruling_commit_problems(
        chain, CHECKPOINT_RELATIVE_PATH, EMS_RECORD_RELATIVE_PATH, RECORDS_PATHS
    )


# ---------------------------------------------------------------------------------------------
# 51-13 (CR51-C2, R51-23): Phase 46's CR46-01 restored. A record that carries any mark of a
# rehearsal (an answered item dated SYNTHETIC_PROVENANCE_DATE or outside the ruling window, or
# the REHEARSAL_TEXT tag) is not a ruling. Strings ported verbatim from tests/v6_closing_gate.py.
# ---------------------------------------------------------------------------------------------

REHEARSAL_DATE_PROBLEM: Final[str] = (
    "{item}: provenance is dated SYNTHETIC_PROVENANCE_DATE, the rehearsal's date"
)
DATE_WINDOW_PROBLEM: Final[str] = (
    "{item}: provenance date is before PHASE_OPENING_DATE or after today"
)
REHEARSAL_MARKS_ARMED: bool = True


def rehearsal_problems(text: str) -> list[str]:
    """Every mark of a rehearsal in a record: one REHEARSAL_DATE_PROBLEM per answered item dated
    SYNTHETIC_PROVENANCE_DATE, one DATE_WINDOW_PROBLEM per answered item dated outside the ruling
    window (an item with no readable date is skipped, as Phase 46 skips it), then
    REHEARSAL_TEXT_PROBLEM when the REHEARSAL_TEXT tag is anywhere. `[]` when not armed. Pure
    apart from the calendar date."""
    if not REHEARSAL_MARKS_ARMED:
        return []
    bodies = _item_bodies(text)
    problems: list[str] = []
    for item in ITEM_IDS:
        if not _answered(text, item):
            continue
        date = provenance_date(bodies.get(item, ""))
        if date == SYNTHETIC_PROVENANCE_DATE:
            problems.append(REHEARSAL_DATE_PROBLEM.format(item=item))
        elif date is not None and not in_ruling_window(date):
            problems.append(DATE_WINDOW_PROBLEM.format(item=item))
    if REHEARSAL_TEXT in text:
        problems.append(REHEARSAL_TEXT_PROBLEM)
    return problems


# ---------------------------------------------------------------------------------------------
# 51-13 (CR51-C3, R51-23): the ruling chain holds every later touch of the record (the rule is
# inside ruling_commit_problems), and a ruled record reverted to the skeleton at HEAD is refused
# (the rule is inside committed_ruling_problems).
# ---------------------------------------------------------------------------------------------

LATER_RECORD_RULE_ARMED: bool = True
SKELETON_REVERT_RULE_ARMED: bool = True


def reverted_record_problems(chain: list[ChainRow], record: str) -> list[str]:
    """Pure. With the skeleton at HEAD, one problem per commit after F (each row of `chain[1:]`)
    that changed `record`: a ruled record was committed and HEAD holds the skeleton again."""
    return [
        f"{row[0][:10]}: changed the record after F, and HEAD holds the skeleton again"
        for row in chain[1:]
        if record in row[2]
    ]


def _skeleton_at_head_problems(head: str) -> list[str]:
    """The skeleton is at HEAD: `[]` while no F is read (None or FreezeCommitError, the
    skeleton's behaviour so far); otherwise reverted_record_problems over F and the commits from
    F to HEAD, built as committed_ruling_problems builds them."""
    # Correction (CR51R3-I5, R51-60): since 51-17, "`[]` while no F is read" holds only while the
    # record's history holds no ruled form; from 51-19 any non-skeleton blob counts as ruled.
    # CR51R2-W2 (R51-43): once a ruled form is in the record's history, an unreadable F
    # (FreezeCommitError) and an absent F are each a problem, not a pass.
    if FREEZE_ON_REVERT_ARMED and record_ruled_in_history():
        try:
            freeze = freeze_commit()
        except FreezeCommitError as error:
            return [RULED_ONCE_FREEZE_PROBLEM.format(error=error)]
        if freeze is None:
            return [FREEZE_UNREAD_PROBLEM]
    try:
        freeze = freeze_commit()
    except FreezeCommitError:
        return []
    if freeze is None:
        return []
    after = packet46._git_out(
        REPO_ROOT, "rev-list", "--reverse", "--topo-order", f"{freeze}..{head}"
    )
    shas = [freeze, *after.decode("ascii").split()]
    chain = [_commit_row(sha) for sha in shas]
    # R51-47 (header "Revert F"): once the record is ruled, an F read from after every touch of
    # the record (no commit after F changes it) is a problem too.
    if (
        REVERT_PAST_F_ARMED
        and reverted_record_problems(chain, CHECKPOINT_RELATIVE_PATH) == []
        and record_ruled_in_history()
    ):
        return [REVERT_PAST_F_PROBLEM]
    return reverted_record_problems(chain, CHECKPOINT_RELATIVE_PATH)


# ---------------------------------------------------------------------------------------------
# 51-13 (CR51-I3, R51-25): a wider run-action word list, swept over labels, descriptions and the
# QUESTIONS outside their quote spans. RUN_ACTION_WORDS and no_action_problems are unchanged.
# ---------------------------------------------------------------------------------------------

MORE_RUN_ACTION_WORDS: tuple[str, ...] = (
    "propose",
    "proposes",
    "proposed",
    "draft",
    "drafts",
    "drafted",
    "request",
    "requests",
    "requested",
    "launch",
    "launches",
    "launched",
    "execute",
    "executes",
    "executed",
    "trigger",
    "triggers",
    "triggered",
    "schedule",
    "schedules",
    "scheduled",
)
WIDER_ACTION_RULE_ARMED: bool = True
# The one pinned hit: QUESTIONS["G_P47"] names "the v6.1 dispatch rule", the dispatch-rule file.
QUESTION_ACTION_HITS: Final[dict[str, tuple[str, ...]]] = {"G_P47": ("dispatch",)}


def wider_action_hits(text: str) -> list[str]:
    """The words of RUN_ACTION_WORDS then MORE_RUN_ACTION_WORDS, in that order, that `text` holds
    as whole words outside its quote spans, compared without case. `[]` when not armed."""
    if not WIDER_ACTION_RULE_ARMED:
        return []
    scope = outside_spans(text)
    return [
        word
        for word in (*RUN_ACTION_WORDS, *MORE_RUN_ACTION_WORDS)
        if re.search(r"\b" + re.escape(word) + r"\b", scope, re.IGNORECASE) is not None
    ]


def question_action_hits() -> dict[str, tuple[str, ...]]:
    """Each QUESTIONS item whose text holds a wider run-action word: its hits, in order."""
    hits = {item: tuple(wider_action_hits(text)) for item, text in QUESTIONS.items()}
    return {item: found for item, found in hits.items() if found}


# ---------------------------------------------------------------------------------------------
# 51-13 (CR51-I6, R51-25): the ids that stay open after a ruling. closed_ids and CLOSING_VALUES
# are unchanged, so what a ruling closes is unchanged.
# ---------------------------------------------------------------------------------------------


def open_after_ruling(text: str) -> frozenset[str]:
    """The union of COVERS[item] over the items answered Reopen or Fix later (REOPENED or
    FIX_LATER). `closed_ids` means "ruled on": it holds these ids too, but under D51-10 they stay
    open and are carried forward, so a downstream reader (a tracking tick or a SUMMARY) must not
    read them as done. Pure."""
    return frozenset(
        ident
        for item in ITEM_IDS
        if ruled_value(text, item) in {REOPENED, FIX_LATER}
        for ident in COVERS[item]
    )


# ---------------------------------------------------------------------------------------------
# 51-17 (CR51R2-C2, R51-42, R51-46, HGATE-04): a merge's files are listed against its first
# parent (the two-tree diff `<parent 1> <sha>`; the branch is inside _commit_row), and the
# record's blob at HEAD is pinned to its blob at R, whatever the chain (the call is inside
# committed_ruling_problems). Module-level names are read at call time.
# ---------------------------------------------------------------------------------------------

FIRST_PARENT_FILES_ARMED: bool = True
RECORD_BLOB_PIN_ARMED: bool = True
RECORD_BLOB_PIN_PROBLEM: Final[str] = "R {r_sha}: the record at HEAD is not the blob R committed"


def record_blob_problems(r_sha: str, head_blob: bytes | None, r_blob: bytes | None) -> list[str]:
    """Pure. `[]` when not armed or when the record's blob at HEAD equals its blob at R, else
    RECORD_BLOB_PIN_PROBLEM for R."""
    if not RECORD_BLOB_PIN_ARMED or head_blob == r_blob:
        return []
    return [RECORD_BLOB_PIN_PROBLEM.format(r_sha=r_sha[:10])]


def _record_blob_pin_problems(chain: list[ChainRow], head: str) -> list[str]:
    """R is the first row of `chain[1:]` whose files hold the record (none: `[]`); then
    record_blob_problems over the record's blobs at HEAD and at R."""
    r_sha = next((row[0] for row in chain[1:] if CHECKPOINT_RELATIVE_PATH in row[2]), None)
    if r_sha is None:
        return []
    return record_blob_problems(
        r_sha,
        _committed_blob(head, CHECKPOINT_RELATIVE_PATH),
        _committed_blob(r_sha, CHECKPOINT_RELATIVE_PATH),
    )


# 51-17 (CR51R2-W2, R51-43, R51-47): a ruled record reverted to the skeleton with an unread F is
# refused (the calls are inside _skeleton_at_head_problems).

FREEZE_ON_REVERT_ARMED: bool = True
REVERT_PAST_F_ARMED: bool = True
RULED_ONCE_FREEZE_PROBLEM: Final[str] = (
    "record: a ruled form is in its history and the skeleton is at HEAD, but {error}"
)
REVERT_PAST_F_PROBLEM: Final[str] = (
    "record: a ruled form is in its history and the skeleton is at HEAD, but no commit after F"
    " changes it"
)


def record_ruled_in_history() -> bool:
    """True when a blob of the record in its own history (`git log --full-history`, R51-45 W3),
    read with _committed_blob, has checkpoint_state PERFORMED."""
    # Correction (CR51R4-I3, R51-67): since 51-19 any non-skeleton blob also counts as ruled, and
    # from 51-20 a blob in SKELETON_BLOB_IDS does not; "a ruled form" in the two texts means that.
    listed = packet46._git_out(
        REPO_ROOT, "log", "--full-history", "--format=%H", "--", CHECKPOINT_RELATIVE_PATH
    )
    # CR51R3-W5 (R51-59): armed, any non-skeleton blob in the record's history counts as ruled,
    # MALFORMED included.
    if TOUCHED_HISTORY_RULED_ARMED and record_touched_in_history():
        return True
    for commit in listed.decode("ascii").split():
        data = _committed_blob(commit, CHECKPOINT_RELATIVE_PATH)
        if data is not None and checkpoint_state(data.decode("utf-8")) == "PERFORMED":
            return True
    return False


# 51-19 (CR51R3-W5, R51-59, HGATE-04): a record whose history holds any blob other than the
# skeleton (MALFORMED included) counts as ruled (the call is inside record_ruled_in_history).

TOUCHED_HISTORY_RULED_ARMED: bool = True


def record_touched_in_history() -> bool:
    """True when a blob of the record in its own history (`git log --full-history`), read with
    _committed_blob, is present and is not the skeleton byte for byte."""
    # Correction (CR51R5-I2, R51-72): "not the skeleton" excludes a 51-20 SKELETON_BLOB_IDS blob
    # (while SKELETON_PIN_ARMED); record_ruled_in_history counts it if TOUCHED_HISTORY_RULED_ARMED.
    skeleton = render_checkpoint_skeleton().encode("utf-8")
    listed = packet46._git_out(
        REPO_ROOT, "log", "--full-history", "--format=%H", "--", CHECKPOINT_RELATIVE_PATH
    )
    for commit in listed.decode("ascii").split():
        data = _committed_blob(commit, CHECKPOINT_RELATIVE_PATH)
        # CR51R4-W1 (R51-67): armed, a pinned accepted skeleton blob is not a ruled form.
        if SKELETON_PIN_ARMED and data is not None and skeleton_blob_id(data) in SKELETON_BLOB_IDS:
            continue
        if data is not None and data != skeleton:
            return True
    return False


# 51-20 (CR51R4-W1, R51-67, HGATE-04): a blob of the record whose git blob id is pinned below as
# an accepted skeleton form is not a ruled form (the call is inside record_touched_in_history).

SKELETON_PIN_ARMED: bool = True
# The pin holds the record's blob at 4863889d0d. A re-render of the skeleton adds its blob id here
# in the same commit; test_every_pinned_skeleton_blob_is_an_unruled_form_of_the_record refuses
# otherwise.
SKELETON_BLOB_IDS: Final[frozenset[str]] = frozenset(
    {"78ce3f1d16fc702c13e7116d41394fac60c14123"}
)


def skeleton_blob_id(data: bytes) -> str:
    """Git's blob id of `data`: the hex sha1 of `blob <len>\\0` plus the bytes. It equals
    `git rev-parse <commit>:<path>` for the same bytes."""
    header = b"blob %d\x00" % len(data)
    return hashlib.sha1(header + data, usedforsecurity=False).hexdigest()
