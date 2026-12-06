"""Phase 71/73: RGATE-01..03 record helpers, bound to the Phase 73 texts and rehearsed in memory.

D71-04, verbatim selection: "Rehearse in memory, bind in Ph 73 (Recommended)". Every record
below is built in memory; no v6.7 record path is created, read or pinned on disk. Phase 73
binds these helpers to the committed records in the plan that records each gate. The only
files read are the two v6.6 gate records (read only, as the carried-over plants), the v6.7
amendment draft (to derive the proposed text), the Phase 73 gate packet and the committed
swap blob of CLAUDE.md.

Phase 73 (plan 73-01, D73-01..D73-03, R73-P1): the question, option and description texts are
the exact texts 73-02 asks. The proposed appended text, AMENDMENT_TEMPLATE, is derived at import
from the draft's bytes (no string constant here holds the real v6.7 record name); its
`<gate date>` token is bound only at ask time, by bind_gate_date. The codes (P0, V1, A1-A3,
R1-R6, T1, W1-W3, Y1, K1, S1-S5), the record layout and the test names are agent picks (not
rulings). T1 replaces v6.6's G10 for v6.7 records only; tests/test_v66_gate_records.py is not
edited.
"""

from __future__ import annotations

import functools
import hashlib
import re
from collections.abc import Callable
from pathlib import Path
from typing import Any, Final

import pytest
import v6_closing_packet as packet46
from demo3_run_request_builder import PIN_DATE_RE, approval_text_problems
from demo3_run_request_draft import applied_problems
from test_demo3_debt_pins import SECTION_LENGTH, SECTION_SHA256, section_problems
from test_v66_gate_records import (
    GONOGO_RECORD_PATH,
    N_PREFIX,
    O_PREFIX,
    OWNER_RECORD_PATH,
    Q_PREFIX,
    S_PREFIX,
    SOURCE_NAMES,
    SOURCE_PREFIX,
    _first,
    _labels,
    gate_record_problems,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PH73: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "73-gates-amendment-owner-approval-wording-append-go-no-go"
)
OWNER73_PATH: Final[Path] = PH73 / "73-CHECKPOINT-OWNER.md"
WORDING73_PATH: Final[Path] = PH73 / "73-CHECKPOINT-WORDING.md"
GONOGO73_PATH: Final[Path] = PH73 / "73-CHECKPOINT-GONOGO.md"
PACKET_PATH: Final[Path] = PH73 / "73-GATE-PACKET.md"
PACKET_COMMIT: Final[str] = "194b1b421f35630c1a6445063fa57e749f3cd5b2"
DRAFT_PATH: Final[Path] = REPO_ROOT / "docs" / "v67_run_package" / "CLAUDE_MD_AMENDMENT_DRAFT.md"
SWAP_COMMIT: Final[str] = "e1d67fed21cc417f0e50e56e57eeae88c4d4c3f1"

RGATE_QUESTIONS: Final[dict[str, str]] = {
    "RGATE-01": (
        "Owner approval (RGATE-01), asked again under the v6.6 close ruling C8. The amended run "
        "package in docs/v67_run_package/ drafts the one run against "
        "https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7 "
        "under the 2.0.3 profile and its 21 controls: a run request, the "
        "RSA-V67-RISKMVP-42AA362C authorization draft with its window unset, the two ! commands, "
        "a CLAUDE.md amendment drafted and not adopted, and a walkthrough. Since your v6.6 "
        "approval (bc00f8ef1a) it gained the C8 fixes, a refusal of any fetch or run start once "
        "a consumption record exists, and that record, written at the first run start. What "
        "changed, the suite result and the carried debt are in "
        ".planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/"
        f"73-GATE-PACKET.md at commit {PACKET_COMMIT}. As owner of the target repository, do "
        "you approve the amended package for the one run in milestone v6.7? Approval applies "
        "nothing by itself: the amendment wording and the go/no-go are asked next, each "
        "separately. Options are agent-prepared."
    ),
    "RGATE-02": (
        "Amendment wording (RGATE-02). The text in the block below is appended to CLAUDE.md "
        "exactly as shown, after one blank-line separator that follows the committed 8091-byte "
        "base (sha256 0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2); no "
        "byte of that base changes. It binds the owner-approval slot and the run-authorization "
        "slot to the two quoted values in its Permitted paragraph; the date in it is the date "
        "of your owner-approval answer. Do you adopt this wording, with both slot values? You "
        "may instead answer with edits: the edited full text is then shown again as a new "
        "question, and only text adopted by selecting an option is appended. Options are "
        "agent-prepared."
    ),
    "RGATE-03": (
        "Go/no-go (RGATE-03). Your owner approval is recorded in 73-CHECKPOINT-OWNER.md and "
        "your adopted wording in 73-CHECKPOINT-WORDING.md, and that wording is now appended to "
        "CLAUDE.md and committed. Go means Phase 74 may proceed: you fill the RSA- window, then "
        "run the agent-prepared fetch command and then the run service, once each, with ! "
        "<command>, holding the read-only credential in your own environment. No-go means "
        "milestone v6.7 ends with no fetch and no run, and the authorization expires unused. "
        "Nothing is fetched or run in Phase 73 whatever the answer. Go or no-go? Options are "
        "agent-prepared."
    ),
}
RGATE_OPTIONS: Final[dict[str, str]] = {
    "RGATE-01": "`Approve the amended package`; `Do not approve`.",
    "RGATE-02": "`Adopt as shown`; `Do not adopt`.",
    "RGATE-03": "`Go`; `No-go`.",
}
RGATE_OPTION_DESCRIPTIONS: Final[dict[str, tuple[tuple[str, str], ...]]] = {
    "RGATE-01": (
        (
            "Approve the amended package",
            (
                "Approves the amended package for the one run; the wording and the go/no-go "
                "are asked next."
            ),
        ),
        ("Do not approve", "Ends the sitting: nothing further is asked and nothing is appended."),
    ),
    "RGATE-02": (
        ("Adopt as shown", "The text shown is appended to CLAUDE.md byte for byte after the base."),
        ("Do not adopt", "Ends the sitting: nothing is appended and no go/no-go is asked."),
    ),
    "RGATE-03": (
        ("Go", "Phase 74 may proceed to your one fetch and one run, started by you."),
        ("No-go", "Milestone v6.7 ends with no fetch and no run."),
    ),
}
GATES: Final[tuple[str, ...]] = ("RGATE-01", "RGATE-02", "RGATE-03")
OWNER_SLOT_PREFIX: Final[str] = "**Owner-approval slot (verbatim):** "
RUN_SLOT_PREFIX: Final[str] = "**Run-authorization slot (verbatim):** "
WORDING_PREFIX: Final[str] = "**Amendment wording (verbatim):** "
ASKED_AFTER_PREFIX: Final[str] = "**Asked after append commit:** "
ANSWER_TYPE_PREFIX: Final[str] = "**Answer type:** "
RUN_PERMITTED_PREFIX: Final[str] = "**Run permitted:** "
REHEARSAL_APPEND_COMMIT: Final[str] = "a" * 40
REHEARSAL_BIND_COMMIT: Final[str] = "c" * 40
OTHER_COMMIT: Final[str] = "b" * 40
V66_BLOB_IDS: Final[tuple[str, str]] = (
    "b4fec691fc3b2364bf6343afa8a5d47f4e2eec13",
    "22b260eb2bd332a67039ea07deca5ddca74abf2f",
)
RUN_PERMITTED_PHRASES: Final[tuple[str, ...]] = (
    "run is permitted",
    "run may start",
    "authorised to run",
    "authorized to run",
)
APPROVE: Final[str] = "Approve the amended package"
ADOPT: Final[str] = "Adopt as shown"

# --- the proposed appended text (D73-01, D73-02, R73-P1) ----------------------------------------

GATE_DATE_TOKEN: Final[str] = "<gate date>"
REHEARSAL_DATE: Final[str] = "2000-01-01"
# The bound gate date of the adopted wording (73-02, RGATE-01 answer date, D73-01).
ADOPTED_GATE_DATE: Final[str] = "2026-12-06"
DATE_RE: Final[re.Pattern[str]] = re.compile(r"\d{4}-\d{2}-\d{2}")
ANSWER_DATE_RE: Final[re.Pattern[str]] = re.compile(r"answered on (\d{4}-\d{2}-\d{2})\.")
WORDING_INDENT: Final[str] = "    "
DRAFT_HEADING_LINE: Final[str] = (
    "## Scope amendment -- one-run acceptance of RiskMVP at 42aa362c (draft)\n"
)
DRAFT_OWNER_CLAUSE: Final[str] = 'owner approval evidenced by "<OWNER APPROVAL as ruled>"'
DRAFT_RUN_SLOT: Final[str] = '"<RUN AUTHORIZATION as ruled>"'
DRAFT_SLOT_TOKENS: Final[tuple[str, str]] = (
    "<OWNER APPROVAL as ruled>",
    "<RUN AUTHORIZATION as ruled>",
)
NEW_HEADING_LINE: Final[str] = (
    "## v6.7 scope amendment -- one-run acceptance of RiskMVP at 42aa362c"
)
OWNER_CLAUSE_OPEN: Final[str] = 'owner approval evidenced by the statement "'
OWNER_SLOT_TEMPLATE: Final[str] = (
    "Developer is the sole owner and committer; approval is the RGATE-01 ruling recorded in "
    "73-CHECKPOINT-OWNER.md, dated <gate date>."
)
RUN_SLOT_VALUE: Final[str] = "RSA-V67-RISKMVP-42AA362C"
PROVENANCE_PARAGRAPH: Final[str] = (
    "Appended in Phase 73 of milestone v6.7, in the gate sitting of <gate date>, per the "
    "developer's\n"
    'RGATE-02 ruling "Adopt as shown" (`73-CHECKPOINT-WORDING.md` in\n'
    "`.planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/`), after the "
    "owner\n"
    "approval recorded in `73-CHECKPOINT-OWNER.md` there (RGATE-01, asked again under the v6.6 "
    "close\n"
    "ruling C8). It is appended after the committed 8091-byte base of this file, sha256\n"
    "`0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`; no byte of that base "
    "is\n"
    "edited. It applies to milestone v6.7 only. \u00a7 Scope above is not edited; it stands for "
    "every other\n"
    "milestone, and for v6.7 in everything this amendment does not permit. No run starts under "
    "it\n"
    "before the developer's go/no-go (RGATE-03) is recorded as Go.\n"
)
TEMPLATE_LENGTH: Final[int] = 2362
TEMPLATE_SHA256: Final[str] = "4b47f9f58dd401c6099150eff625753c89777eef2f6553850d22daad20fdfb4c"
# The D73-02-literal forms R73-P1 reworded; each is a K1 negative control.
COLLIDING_HEADING_LINE: Final[str] = (
    "## Scope amendment -- one-run acceptance of RiskMVP at 42aa362c"
)
COLLIDING_OWNER_CLAUSE_OPEN: Final[str] = 'owner approval evidenced by "'


def derive_amendment_template(draft: bytes) -> str:
    """The proposed appended text, from the draft's bytes (D73-02, R73-P1); fail closed."""
    text = draft.decode("utf-8")
    for anchor in (DRAFT_HEADING_LINE, DRAFT_OWNER_CLAUSE, DRAFT_RUN_SLOT):
        if text.count(anchor) != 1:
            raise ValueError(f"draft anchor {anchor!r} occurs {text.count(anchor)} times")
    rest = text[text.index(DRAFT_HEADING_LINE) + len(DRAFT_HEADING_LINE) :]
    rest = rest.replace(DRAFT_OWNER_CLAUSE, OWNER_CLAUSE_OPEN + OWNER_SLOT_TEMPLATE + '"')
    rest = rest.replace(DRAFT_RUN_SLOT, '"' + RUN_SLOT_VALUE + '"')
    return NEW_HEADING_LINE + "\n\n" + PROVENANCE_PARAGRAPH + rest


AMENDMENT_TEMPLATE: Final[str] = derive_amendment_template(DRAFT_PATH.read_bytes())


def bind_gate_date(template: str, date: str) -> str:
    """The template with its two gate-date tokens bound to `date` (YYYY-MM-DD); fail closed."""
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise ValueError(f"not a YYYY-MM-DD date: {date!r}")
    if template.count(GATE_DATE_TOKEN) != 2:
        raise ValueError(f"expected 2 gate-date tokens, got {template.count(GATE_DATE_TOKEN)}")
    return template.replace(GATE_DATE_TOKEN, date)


def asked_wording_question(text: str) -> str:
    """The RGATE-02 question as asked: the question, an empty line, then `text` fenced."""
    return RGATE_QUESTIONS["RGATE-02"] + "\n\n```\n" + text + "```"


def render_wording_block(text: str) -> str:
    """`text` with every non-empty line indented four spaces."""
    return "".join(
        WORDING_INDENT + line if line.strip("\n") else line for line in text.splitlines(True)
    )


def _deindented(lines: list[str]) -> str | None:
    while lines and not lines[-1]:
        lines = lines[:-1]
    if not lines or any(line and not line.startswith(WORDING_INDENT) for line in lines):
        return None
    return "\n".join(line[len(WORDING_INDENT) :] for line in lines) + "\n"


def wording_block(record_text: str) -> str | None:
    """The de-indented block after the wording line and one empty line, ending with one LF."""
    lines = record_text.split("\n")
    starts = [n for n, line in enumerate(lines) if line.startswith(WORDING_PREFIX)]
    if len(starts) != 1:
        return None
    after = lines[starts[0] + 1 :]
    if len(after) < 2 or after[0] != "":
        return None
    return _deindented(after[1:])


def wording_line_value(text: str) -> str:
    data = text.encode("utf-8")
    return (
        "the text shown in the question's fenced block, below, each non-empty line indented "
        f"four spaces; {len(data)} bytes UTF-8, sha256 {hashlib.sha256(data).hexdigest()}."
    )


def bind_owner_slot(date: str) -> str:
    """OWNER_SLOT_TEMPLATE with its one gate-date token bound to `date`; fail closed."""
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise ValueError(f"not a YYYY-MM-DD date: {date!r}")
    if OWNER_SLOT_TEMPLATE.count(GATE_DATE_TOKEN) != 1:
        raise ValueError("expected 1 gate-date token in the owner slot")
    return OWNER_SLOT_TEMPLATE.replace(GATE_DATE_TOKEN, date)


REHEARSAL_TEXT: Final[str] = bind_gate_date(AMENDMENT_TEMPLATE, REHEARSAL_DATE)
REHEARSAL_OWNER_SLOT: Final[str] = bind_owner_slot(REHEARSAL_DATE)


def _git_blob_id(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()


@functools.lru_cache(maxsize=1)
def swap_blob() -> bytes:
    """The committed 8091-byte CLAUDE.md base, at the swap commit."""
    return packet46.blob_at(REPO_ROOT, SWAP_COMMIT, "CLAUDE.md")


RECORD_HEADS: Final[dict[str, tuple[str, str]]] = {
    "RGATE-01": (
        "# Phase 73 -- owner-approval record (RGATE-01)",
        "## RGATE-01 -- owner approval",
    ),
    "RGATE-02": (
        "# Phase 73 -- amendment-wording record (RGATE-02)",
        "## RGATE-02 -- amendment wording",
    ),
    "RGATE-03": ("# Phase 73 -- go/no-go record (RGATE-03)", "## RGATE-03 -- go/no-go"),
}


def _source_line(gate: str, answer_date: str) -> str:
    packet = f" It cites 73-GATE-PACKET.md at commit {PACKET_COMMIT}." if gate == "RGATE-01" else ""
    return (
        f"{SOURCE_PREFIX}The developer's answer in {SOURCE_NAMES} during /gsd-execute-phase 73, "
        f"plan 73-02; the developer answered on {answer_date}.{packet} The question and options "
        "are the constants RGATE_QUESTIONS, RGATE_OPTIONS and RGATE_OPTION_DESCRIPTIONS of "
        f"tests/test_v67_gate_records.py at commit {REHEARSAL_BIND_COMMIT}. The options are "
        "agent-prepared and none was marked Recommended; the selection and the notes are the "
        "developer's, verbatim."
    )


def _rgate_answered(
    gate: str,
    selection: str,
    notes: str,
    *,
    owner_slot: str | None = REHEARSAL_OWNER_SLOT,
    run_slot: str | None = RUN_SLOT_VALUE,
    wording: str | None = "",
    text: str = REHEARSAL_TEXT,
    with_block: bool = True,
    asked_after: str | None = REHEARSAL_APPEND_COMMIT,
    answer_type: str | None = "",
    run_permitted: str | None = "",
    answer_date: str = REHEARSAL_DATE,
) -> str:
    """An in-memory answered record in the Phase 73 layout. An empty-string default is derived:
    the wording line from `text`, the answer type from label membership, the run-permitted
    value from the selection. None leaves the line out."""
    title, head = RECORD_HEADS[gate]
    if answer_type == "":
        answer_type = "option" if selection in _labels(RGATE_OPTIONS[gate]) else "typed"
    lines = [
        title,
        "",
        _source_line(gate, answer_date),
        "",
        head,
        "",
        f'{Q_PREFIX}"{RGATE_QUESTIONS[gate]}"',
        "",
        f"{O_PREFIX}{RGATE_OPTIONS[gate]}",
        "",
        f'{S_PREFIX}"{selection}"',
        "",
        f"{N_PREFIX}{notes}",
        "",
    ]
    if answer_type is not None:
        lines += [f"{ANSWER_TYPE_PREFIX}{answer_type}", ""]
    if gate == "RGATE-03":
        if asked_after is not None:
            lines += [f"{ASKED_AFTER_PREFIX}{asked_after}", ""]
        if run_permitted == "":
            run_permitted = "yes" if selection == "Go" else "no"
        if run_permitted is not None:
            lines += [f"{RUN_PERMITTED_PREFIX}{run_permitted}", ""]
    if gate != "RGATE-02":
        return "\n".join(lines)
    for prefix, value in ((OWNER_SLOT_PREFIX, owner_slot), (RUN_SLOT_PREFIX, run_slot)):
        if value is not None:
            lines += [f"{prefix}{value}", ""]
    if wording is None:
        return "\n".join(lines)
    lines += [f"{WORDING_PREFIX}{wording or wording_line_value(text)}", ""]
    if not with_block:
        return "\n".join(lines)
    return "\n".join([*lines, ""]) + render_wording_block(text)


def _selected(text: str | None) -> str | None:
    if text is None:
        return None
    line = _first(text.split("\n"), S_PREFIX)
    if line is None:
        return None
    raw = line[len(S_PREFIX) :]
    return raw[1:-1] if len(raw) >= 2 and raw[0] == raw[-1] == '"' else None


def _slot_absent(prefix: str) -> Callable[[str], bool]:
    def _rule(text: str) -> bool:
        line = _first(text.split("\n"), prefix)
        return line is None or not line[len(prefix) :].strip()

    return _rule


def _slot_value(text: str, prefix: str) -> str | None:
    line = _first(text.split("\n"), prefix)
    return None if line is None else line[len(prefix) :]


def _is_go(gonogo: str | None) -> bool:
    """CR71-WR-02 (R71-E4): fail closed; every recorded selection but the exact `No-go` is a Go."""
    return gonogo is not None and _selected(gonogo) != "No-go"


def _flat(text: str) -> str:
    return " ".join(text.split())


def _answer_type_wrong(gate: str, text: str) -> bool:
    """T1: exactly one answer-type line, `option` iff the selection is an offered label."""
    found = [line for line in text.split("\n") if line.startswith(ANSWER_TYPE_PREFIX)]
    selection = _selected(text)
    expected = "option" if selection in _labels(RGATE_OPTIONS[gate]) else "typed"
    return found != [f"{ANSWER_TYPE_PREFIX}{expected}"]


def _wording_block_absent(text: str) -> bool:
    return _first(text.split("\n"), WORDING_PREFIX) is not None and wording_block(text) is None


def _slot_not_in_block(text: str) -> bool:
    block = wording_block(text)
    if block is None:
        return False
    values = [_slot_value(text, prefix) for prefix in (OWNER_SLOT_PREFIX, RUN_SLOT_PREFIX)]
    return any(
        value is not None and value.strip() and _flat(value) not in _flat(block) for value in values
    )


def _token_unbound(text: str) -> bool:
    block = wording_block(text)
    return block is not None and any(
        token in block for token in (GATE_DATE_TOKEN, *DRAFT_SLOT_TOKENS)
    )


def claude_pin_problems(claude_text: bytes) -> list[str]:
    """K1: every existing CLAUDE.md pin over `claude_text`; empty when none collides."""
    decoded = claude_text.decode("utf-8")
    problems = list(section_problems(claude_text, SECTION_LENGTH, SECTION_SHA256))
    problems += approval_text_problems("", decoded)
    dates = PIN_DATE_RE.findall(decoded)
    if len(dates) != 1:
        problems.append(f"pin date matched {len(dates)} times")
    problems += applied_problems(decoded)
    return problems


def _collides(text: str) -> bool:
    block = wording_block(text)
    if block is None:
        return False
    return claude_pin_problems(swap_blob() + b"\n" + block.encode("utf-8")) != []


def _run_permitted_wrong(text: str) -> bool:
    found = [line for line in text.split("\n") if line.startswith(RUN_PERMITTED_PREFIX)]
    expected = "yes" if _selected(text) == "Go" else "no"
    return found != [f"{RUN_PERMITTED_PREFIX}{expected}"]


def _owner_stops(owner: str | None) -> bool:
    return owner is not None and _selected(owner) != APPROVE


def _wording_stops(wording: str | None) -> bool:
    return wording is not None and _selected(wording) != ADOPT


def _adopted(wording: str | None) -> bool:
    return wording is not None and _selected(wording) == ADOPT


def _answer_date(owner: str | None) -> str | None:
    found = [] if owner is None else ANSWER_DATE_RE.findall(owner)
    return found[0] if len(found) == 1 else None


RGATE_RULES: dict[str, Callable[..., bool]] = {
    "P0": lambda text: text is None,
    "V1": lambda text: _git_blob_id(text.encode("utf-8")) in V66_BLOB_IDS,
    "A1": _slot_absent(OWNER_SLOT_PREFIX),
    "A2": _slot_absent(RUN_SLOT_PREFIX),
    "A3": _slot_absent(WORDING_PREFIX),
    "T1": _answer_type_wrong,
    "W1": _wording_block_absent,
    "W2": _slot_not_in_block,
    "W3": _token_unbound,
    "K1": _collides,
    "Y1": _run_permitted_wrong,
    "R1": lambda owner, amendment, gonogo, commit: _is_go(gonogo) and owner is None,
    "R2": lambda owner, amendment, gonogo, commit: (
        _is_go(gonogo) and owner is not None and _selected(owner) != APPROVE
    ),
    "R3": lambda owner, amendment, gonogo, commit: (
        _is_go(gonogo) and (amendment is None or _selected(amendment) != ADOPT)
    ),
    "R4": lambda owner, amendment, gonogo, commit: (
        gonogo is not None
        and _first(gonogo.split("\n"), ASKED_AFTER_PREFIX) != f"{ASKED_AFTER_PREFIX}{commit}"
    ),
    "R5": lambda owner, amendment, gonogo, commit: (
        gonogo is not None
        and _selected(gonogo) == "No-go"
        and any(phrase in gonogo.lower() for phrase in RUN_PERMITTED_PHRASES)
    ),
    "R6": lambda owner, amendment, gonogo, commit: (
        len([t for t in (owner, amendment, gonogo) if t is not None])
        != len({t for t in (owner, amendment, gonogo) if t is not None})
    ),
    "S1": lambda owner, wording, gonogo, claude, base: (
        (_owner_stops(owner) and (wording is not None or gonogo is not None))
        or (_wording_stops(wording) and gonogo is not None)
    ),
    "S2": lambda owner, wording, gonogo, claude, base: claude != base and not _adopted(wording),
    "S3": lambda owner, wording, gonogo, claude, base: (
        _adopted(wording)
        and (
            wording_block(wording) is None
            or claude != base + b"\n" + (wording_block(wording) or "").encode("utf-8")
        )
    ),
    "S4": lambda owner, wording, gonogo, claude, base: (
        (owner is not None and not _owner_stops(owner) and wording is None)
        or (_adopted(wording) and gonogo is None)
    ),
    "S5": lambda owner, wording, gonogo, claude, base: (
        _adopted(wording)
        and owner is not None
        and (
            _answer_date(owner) is None
            or DATE_RE.findall(wording_block(wording) or "") != [_answer_date(owner)] * 2
        )
    ),
}
A_RULE_PROBLEMS: Final[dict[str, str]] = {
    "A1": "A1 owner-approval slot value absent",
    "A2": "A2 run-authorization slot value absent",
    "A3": "A3 amendment wording absent",
}
T_RULE_PROBLEMS: Final[dict[str, str]] = {
    "T1": "T1 the answer-type line is absent, repeated or does not match the selection",
}
W_RULE_PROBLEMS: Final[dict[str, str]] = {
    "W2": "W2 a slot value is not in the wording block",
    "W3": "W3 the wording block holds an unbound token",
    "K1": "K1 base + LF + block trips an existing CLAUDE.md pin",
}
W1_PROBLEM: Final[str] = "W1 the wording block is absent"
Y_RULE_PROBLEMS: Final[dict[str, str]] = {
    "Y1": "Y1 the run-permitted line is absent or does not match the selection",
}
R_RULE_PROBLEMS: Final[dict[str, str]] = {
    "R1": "R1 Go without an owner record",
    "R2": "R2 Go while the owner selection is not 'Approve the amended package'",
    "R3": "R3 Go without an amendment record selecting 'Adopt as shown'",
    "R4": "R4 Go asked before the append commit",
    "R5": "R5 a No-go that states a run is permitted",
}
S_RULE_PROBLEMS: Final[dict[str, str]] = {
    "S1": "S1 a record exists after a stop",
    "S2": "S2 CLAUDE.md differs from the base without an adopting record",
    "S3": "S3 after adoption CLAUDE.md is not base + LF + the adopted block",
    "S4": "S4 a required next record is absent",
    "S5": "S5 the date bound in the adopted block is not the RGATE-01 answer date",
}


def rgate_record_problems(gate: str, text: str | None) -> list[str]:
    """RGATE-01..03 record check; an empty list means the record is well formed."""
    if RGATE_RULES["P0"](text):
        return [f"P0 {gate} record absent"]
    if text is None:
        return []
    if RGATE_RULES["V1"](text):
        return [f"V1 {gate} record is carried over from v6.6"]
    other = RGATE_QUESTIONS[GATES[(GATES.index(gate) + 1) % len(GATES)]]
    problems = [
        problem
        for problem in gate_record_problems(text, RGATE_QUESTIONS[gate], RGATE_OPTIONS[gate], other)
        if not problem.startswith("G10 ")
    ]
    problems += [msg for rule, msg in T_RULE_PROBLEMS.items() if RGATE_RULES[rule](gate, text)]
    if gate == "RGATE-02":
        problems += [msg for rule, msg in A_RULE_PROBLEMS.items() if RGATE_RULES[rule](text)]
        if RGATE_RULES["W1"](text):
            problems.append(W1_PROBLEM)
        problems += [msg for rule, msg in W_RULE_PROBLEMS.items() if RGATE_RULES[rule](text)]
    if gate == "RGATE-03":
        problems += [msg for rule, msg in Y_RULE_PROBLEMS.items() if RGATE_RULES[rule](text)]
    return problems


def rgate_order_problems(
    owner: str | None,
    amendment: str | None,
    gonogo: str | None,
    append_commit: str = REHEARSAL_APPEND_COMMIT,
) -> list[str]:
    """The order rules: Go needs the approving owner record and the adopted amendment."""
    args = (owner, amendment, gonogo, append_commit)
    if RGATE_RULES["R6"](*args):
        return ["R6 two gate records are one text"]
    return [msg for rule, msg in R_RULE_PROBLEMS.items() if RGATE_RULES[rule](*args)]


def rgate_sitting_problems(
    owner: str | None,
    wording: str | None,
    gonogo: str | None,
    claude_blob: bytes,
    base_blob: bytes,
    append_commit: str = REHEARSAL_APPEND_COMMIT,
) -> list[str]:
    """The whole sitting: each present record, the stops, CLAUDE.md and the order rules."""
    problems = rgate_record_problems("RGATE-01", owner)
    for gate, text in (("RGATE-02", wording), ("RGATE-03", gonogo)):
        if text is not None:
            problems += rgate_record_problems(gate, text)
    args = (owner, wording, gonogo, claude_blob, base_blob)
    problems += [msg for rule, msg in S_RULE_PROBLEMS.items() if RGATE_RULES[rule](*args)]
    if gonogo is not None:
        problems += rgate_order_problems(owner, wording, gonogo, append_commit)
    return problems


def _owner_bytes_text(path: Any) -> str:
    data = path.read_bytes()
    assert _git_blob_id(data) in V66_BLOB_IDS
    return data.decode("utf-8")


def _form_plant(gate: str, plant: str) -> tuple[str | None, str]:
    sel = {"RGATE-01": APPROVE, "RGATE-02": ADOPT, "RGATE-03": "Go"}[gate]
    good = _rgate_answered(gate, sel, "none")
    lines = good.split("\n")
    if plant == "absent":
        return None, "P0"
    if plant == "no_question":
        return good.replace(_first(lines, Q_PREFIX) + "\n", ""), "G4,G5"
    if plant == "options_not_recorded":
        return good.replace(_first(lines, O_PREFIX) + "\n", ""), "G4,G6"
    if plant == "selection_empty":
        return _rgate_answered(gate, "", "none"), "G7"
    if plant == "selection_unoffered":
        # Phase 73 (blocker 2): "Maybe later" recorded as an option is T1, not v6.6's G10.
        return _rgate_answered(gate, "Maybe later", "none", answer_type="option"), "T1"
    if plant == "relay_missing":
        return good.replace(_first(lines, SOURCE_PREFIX) + "\n", ""), "G2"
    if plant == "agent_marker":
        return _rgate_answered(gate, sel, "Agent pick (not a ruling)."), "G9"
    if plant == "answer_type_wrong":
        return _rgate_answered(gate, sel, "none", answer_type="typed"), "T1"
    assert plant == "carried_over", plant
    path = GONOGO_RECORD_PATH if gate == "RGATE-03" else OWNER_RECORD_PATH
    return _owner_bytes_text(path), "V1"


_FORM_NAMES: Final[tuple[str, ...]] = (
    "absent",
    "no_question",
    "options_not_recorded",
    "selection_empty",
    "selection_unoffered",
    "relay_missing",
    "agent_marker",
    "carried_over",
)
_SLOT_PLANTS: Final[dict[str, tuple[dict[str, Any], str]]] = {
    "owner_slot_absent": ({"owner_slot": None}, "A1"),
    "run_slot_absent": ({"run_slot": None}, "A2"),
    "wording_absent": ({"wording": None}, "A3"),
    "wording_block_absent": ({"with_block": False}, "W1"),
    "slot_not_in_block": ({"run_slot": "RSA-V67-RISKMVP-00000000"}, "W2"),
    "token_unbound": ({"owner_slot": OWNER_SLOT_TEMPLATE, "text": AMENDMENT_TEMPLATE}, "W3"),
    "collides": (
        {"text": REHEARSAL_TEXT.replace(NEW_HEADING_LINE, COLLIDING_HEADING_LINE)},
        "K1",
    ),
}
_ORDER_NAMES: Final[tuple[str, ...]] = (
    "go_without_owner",
    "go_owner_not_approving",
    "go_without_adoption",
    "go_before_append",
    "nogo_permits_run",
    "records_one_text",
    "free_go_without_owner",
    "free_go_owner_not_approving",
    "free_go_without_adoption",
)
_SITTING_NAMES: Final[tuple[str, ...]] = (
    "record_after_stop",
    "claude_changed_without_adoption",
    "claude_not_base_plus_block",
    "next_record_absent",
    "date_not_owner_date",
)
# CR71-WR-02 (R71-E4): a free-text Go, well formed beside its note, still meets R1-R3.
FREE_GO_LABEL: Final[str] = "Go, proceed with the one run"
CASES: Final[list[str]] = (
    [f"{gate}:{name}" for gate in GATES for name in _FORM_NAMES]
    + [f"RGATE-02:{name}" for name in _SLOT_PLANTS]
    + [f"RGATE-03:{name}" for name in _ORDER_NAMES]
    + ["RGATE-01:answer_type_wrong", "RGATE-03:run_permitted_wrong"]
    + [f"RGATE-03:{name}" for name in _SITTING_NAMES]
)


def _appended(text: str = REHEARSAL_TEXT) -> bytes:
    return swap_blob() + b"\n" + text.encode("utf-8")


def _sitting_plant(plant: str) -> tuple[tuple[Any, ...], str]:
    owner = _rgate_answered("RGATE-01", APPROVE, "none")
    adopted = _rgate_answered("RGATE-02", ADOPT, "none")
    not_adopted = _rgate_answered("RGATE-02", "Do not adopt", "none")
    go = _rgate_answered("RGATE-03", "Go", "none")
    base = swap_blob()
    if plant == "record_after_stop":
        decline = _rgate_answered("RGATE-01", "Do not approve", "none")
        return (decline, not_adopted, None, base, base), "S1"
    if plant == "claude_changed_without_adoption":
        return (owner, not_adopted, None, _appended(), base), "S2"
    if plant == "claude_not_base_plus_block":
        return (owner, adopted, go, _appended() + b"x", base), "S3"
    if plant == "next_record_absent":
        return (owner, adopted, None, _appended(), base), "S4"
    assert plant == "date_not_owner_date", plant
    later = bind_gate_date(AMENDMENT_TEMPLATE, "2000-01-02")
    late = _rgate_answered(
        "RGATE-02", ADOPT, "none", text=later, owner_slot=bind_owner_slot("2000-01-02")
    )
    return (owner, late, go, _appended(later), base), "S5"


def _actual_and_expected(case: str) -> tuple[list[str], list[str]]:
    gate, _sep, plant = case.partition(":")
    if plant in _FORM_NAMES or plant == "answer_type_wrong":
        text, codes = _form_plant(gate, plant)
        return [p.split(" ")[0] for p in rgate_record_problems(gate, text)], codes.split(",")
    if plant in _SLOT_PLANTS:
        kwargs, code = _SLOT_PLANTS[plant]
        text = _rgate_answered(gate, ADOPT, "none", **kwargs)
        return [p.split(" ")[0] for p in rgate_record_problems(gate, text)], [code]
    if plant == "run_permitted_wrong":
        text = _rgate_answered(gate, "Go", "none", run_permitted="no")
        return [p.split(" ")[0] for p in rgate_record_problems(gate, text)], ["Y1"]
    if plant in _SITTING_NAMES:
        args, code = _sitting_plant(plant)
        return [p.split(" ")[0] for p in rgate_sitting_problems(*args)], [code]
    owner = _rgate_answered("RGATE-01", APPROVE, "none")
    amendment = _rgate_answered("RGATE-02", ADOPT, "none")
    go = _rgate_answered("RGATE-03", "Go", "none")
    free_go = _rgate_answered("RGATE-03", FREE_GO_LABEL, "Free text.")
    decline = _rgate_answered("RGATE-01", "Do not approve", "none")
    not_adopted = _rgate_answered("RGATE-02", "Do not adopt", "none")
    expected = {
        "free_go_without_owner": ("R1", (None, amendment, free_go)),
        "free_go_owner_not_approving": ("R2", (decline, amendment, free_go)),
        "free_go_without_adoption": ("R3", (owner, not_adopted, free_go)),
        "go_without_owner": ("R1", (None, amendment, go)),
        "go_owner_not_approving": (
            "R2",
            (_rgate_answered("RGATE-01", "Do not approve", "none"), amendment, go),
        ),
        "go_without_adoption": (
            "R3",
            (owner, _rgate_answered("RGATE-02", "Do not adopt", "none"), go),
        ),
        "go_before_append": (
            "R4",
            (owner, amendment, _rgate_answered("RGATE-03", "Go", "none", asked_after=OTHER_COMMIT)),
        ),
        "nogo_permits_run": (
            "R5",
            (
                owner,
                amendment,
                _rgate_answered("RGATE-03", "No-go", "The run is permitted."),
            ),
        ),
        "records_one_text": ("R6", (owner, owner, go)),
    }[plant]
    code, texts = expected
    return [p.split(" ")[0] for p in rgate_order_problems(*texts)], [code]


def _assert_plant(case: str) -> None:
    actual, expected = _actual_and_expected(case)
    assert actual == expected, (case, actual, expected)


TYPED_ANSWER: Final[str] = "A typed answer of the developer's own"


def test_every_rgate_answered_form_is_well_formed() -> None:
    for gate in GATES:
        for label in _labels(RGATE_OPTIONS[gate]):
            assert rgate_record_problems(gate, _rgate_answered(gate, label, "none")) == []
        free = _rgate_answered(gate, TYPED_ANSWER, "Free text.")
        assert rgate_record_problems(gate, free) == []
        typed = _rgate_answered(gate, TYPED_ANSWER, "none")
        assert "**Answer type:** typed" in typed
        assert rgate_record_problems(gate, typed) == [], gate
    owner = _rgate_answered("RGATE-01", APPROVE, "none")
    amendment = _rgate_answered("RGATE-02", ADOPT, "none")
    assert wording_block(amendment) == REHEARSAL_TEXT
    go = _rgate_answered("RGATE-03", "Go", "none")
    assert rgate_order_problems(owner, amendment, go) == []
    decline = _rgate_answered("RGATE-01", "Do not approve", "none")
    not_adopted = _rgate_answered("RGATE-02", "Do not adopt", "none")
    nogo = _rgate_answered("RGATE-03", "No-go", "none")
    assert rgate_order_problems(decline, not_adopted, nogo) == []


EDITED_FROM: Final[str] = "runs the agent-prepared commands"
EDITED_TO: Final[str] = "runs the two agent-prepared commands"


def sitting_branches() -> dict[str, tuple[tuple[Any, ...], list[str]]]:
    """Every sitting branch in memory: the sitting args and any earlier-round records."""
    base = swap_blob()
    owner = _rgate_answered("RGATE-01", APPROVE, "none")
    adopted = _rgate_answered("RGATE-02", ADOPT, "none")
    go = _rgate_answered("RGATE-03", "Go", "none")
    nogo = _rgate_answered("RGATE-03", "No-go", "none")
    assert EDITED_FROM in REHEARSAL_TEXT
    edited = REHEARSAL_TEXT.replace(EDITED_FROM, EDITED_TO)
    round1 = _rgate_answered("RGATE-02", "Please say the two agent-prepared commands.", "none")
    return {
        "go": ((owner, adopted, go, _appended(), base), []),
        "nogo": ((owner, adopted, nogo, _appended(), base), []),
        "do_not_approve": (
            (_rgate_answered("RGATE-01", "Do not approve", "none"), None, None, base, base),
            [],
        ),
        "typed_owner": (
            (_rgate_answered("RGATE-01", TYPED_ANSWER, "none"), None, None, base, base),
            [],
        ),
        "do_not_adopt": (
            (owner, _rgate_answered("RGATE-02", "Do not adopt", "none"), None, base, base),
            [],
        ),
        "edit_round_then_adopt_then_go": (
            (
                owner,
                _rgate_answered("RGATE-02", ADOPT, "none", text=edited),
                go,
                _appended(edited),
                base,
            ),
            [round1],
        ),
        "typed_gonogo": (
            (
                owner,
                adopted,
                _rgate_answered("RGATE-03", TYPED_ANSWER, "none"),
                _appended(),
                base,
            ),
            [],
        ),
    }


def test_every_sitting_branch_is_well_formed_in_memory() -> None:
    branches = sitting_branches()
    assert len(branches) == 7
    for name, (args, rounds) in branches.items():
        assert rgate_sitting_problems(*args) == [], name
        for earlier in rounds:
            assert rgate_record_problems("RGATE-02", earlier) == [], name
    typed_gonogo = branches["typed_gonogo"][0][2]
    assert f"{RUN_PERMITTED_PREFIX}no" in typed_gonogo
    assert f"{RUN_PERMITTED_PREFIX}yes" in branches["go"][0][2]


def test_no_rgate_option_is_marked_recommended() -> None:
    for gate in GATES:
        described = RGATE_OPTION_DESCRIPTIONS[gate]
        assert [label for label, _desc in described] == _labels(RGATE_OPTIONS[gate]), gate
        assert "Recommended" not in RGATE_OPTIONS[gate]
        for label, description in described:
            assert "Recommended" not in label, (gate, label)
            assert "Recommended" not in description, (gate, label)


def test_bind_gate_date_refuses_a_malformed_date() -> None:
    assert AMENDMENT_TEMPLATE.count(GATE_DATE_TOKEN) == 2
    for bad in ("2026-12-6", ""):
        with pytest.raises(ValueError):
            bind_gate_date(AMENDMENT_TEMPLATE, bad)
    one_token = AMENDMENT_TEMPLATE.replace(GATE_DATE_TOKEN, REHEARSAL_DATE, 1)
    with pytest.raises(ValueError):
        bind_gate_date(one_token, REHEARSAL_DATE)
    bound = bind_gate_date(AMENDMENT_TEMPLATE, REHEARSAL_DATE)
    assert GATE_DATE_TOKEN not in bound
    assert bound.count(REHEARSAL_DATE) == 2


def test_the_template_derivation_refuses_a_changed_draft() -> None:
    draft = DRAFT_PATH.read_bytes()
    derived = derive_amendment_template(draft).encode("utf-8")
    assert len(derived) == TEMPLATE_LENGTH
    assert hashlib.sha256(derived).hexdigest() == TEMPLATE_SHA256
    for anchor in (DRAFT_HEADING_LINE, DRAFT_OWNER_CLAUSE, DRAFT_RUN_SLOT):
        raw = anchor.encode("utf-8")
        assert draft.count(raw) == 1, anchor
        for variant in (draft.replace(raw, b""), draft.replace(raw, raw + raw)):
            with pytest.raises(ValueError):
                derive_amendment_template(variant)


def test_the_proposed_amendment_collides_with_no_claude_md_pin() -> None:
    assert claude_pin_problems(swap_blob()) == []
    assert claude_pin_problems(_appended()) == []
    assert REHEARSAL_TEXT.count(NEW_HEADING_LINE) == 1
    assert REHEARSAL_TEXT.count(OWNER_CLAUSE_OPEN) == 1
    heading = REHEARSAL_TEXT.replace(NEW_HEADING_LINE, COLLIDING_HEADING_LINE)
    assert claude_pin_problems(_appended(heading)) != []
    clause = REHEARSAL_TEXT.replace(OWNER_CLAUSE_OPEN, COLLIDING_OWNER_CLAUSE_OPEN)
    assert claude_pin_problems(_appended(clause)) != []


def test_the_packet_shows_the_proposed_amendment_verbatim() -> None:
    lines = PACKET_PATH.read_bytes().decode("utf-8").split("\n")
    heading = "## 4. The amendment text proposed for RGATE-02"
    assert lines.count(heading) == 1
    after = lines[lines.index(heading) + 1 :]
    first = next(n for n, line in enumerate(after) if line.startswith(WORDING_INDENT))
    assert _deindented(after[first:]) == AMENDMENT_TEMPLATE


def test_the_asked_wording_question_fences_the_bound_text() -> None:
    asked = asked_wording_question(REHEARSAL_TEXT)
    opening = RGATE_QUESTIONS["RGATE-02"] + "\n\n```\n"
    assert asked.startswith(opening)
    assert asked.endswith("\n```")
    assert asked[len(opening) : -3] == REHEARSAL_TEXT


@pytest.mark.parametrize("case", CASES)
def test_each_rgate_refusal_case_is_reported(case: str) -> None:
    _assert_plant(case)


def test_rgate_presence_is_load_bearing(capsys: pytest.CaptureFixture[str]) -> None:
    _assert_plant("RGATE-01:absent")
    with pytest.MonkeyPatch.context() as patch:
        patch.setitem(RGATE_RULES, "P0", lambda *_: False)
        with pytest.raises(AssertionError):
            _assert_plant("RGATE-01:absent")
        with capsys.disabled():
            print("RED P0 AssertionError")
    _assert_plant("RGATE-01:absent")


_RULE_CASES: Final[dict[str, str]] = {
    "V1": "RGATE-01:carried_over",
    "A1": "RGATE-02:owner_slot_absent",
    "A2": "RGATE-02:run_slot_absent",
    "A3": "RGATE-02:wording_absent",
    "R1": "RGATE-03:go_without_owner",
    "R2": "RGATE-03:go_owner_not_approving",
    "R3": "RGATE-03:go_without_adoption",
    "R4": "RGATE-03:go_before_append",
    "R5": "RGATE-03:nogo_permits_run",
    "R6": "RGATE-03:records_one_text",
    "T1": "RGATE-01:answer_type_wrong",
    "W1": "RGATE-02:wording_block_absent",
    "W2": "RGATE-02:slot_not_in_block",
    "W3": "RGATE-02:token_unbound",
    "K1": "RGATE-02:collides",
    "Y1": "RGATE-03:run_permitted_wrong",
    "S1": "RGATE-03:record_after_stop",
    "S2": "RGATE-03:claude_changed_without_adoption",
    "S3": "RGATE-03:claude_not_base_plus_block",
    "S4": "RGATE-03:next_record_absent",
    "S5": "RGATE-03:date_not_owner_date",
}
# CR71-WR-02 (R71-E4): the free-text-Go plant rides in each of R1-R3's load-bearing legs.
_FREE_GO_CASES: Final[dict[str, str]] = {
    "R1": "RGATE-03:free_go_without_owner",
    "R2": "RGATE-03:free_go_owner_not_approving",
    "R3": "RGATE-03:free_go_without_adoption",
}


@pytest.mark.parametrize("rule", list(_RULE_CASES))
def test_each_rgate_rule_is_load_bearing(rule: str, capsys: pytest.CaptureFixture[str]) -> None:
    cases = [_RULE_CASES[rule]] + ([_FREE_GO_CASES[rule]] if rule in _FREE_GO_CASES else [])
    for case in cases:
        _assert_plant(case)
    with pytest.MonkeyPatch.context() as patch:
        patch.setitem(RGATE_RULES, rule, lambda *_: False)
        for case in cases:
            with pytest.raises(AssertionError):
                _assert_plant(case)
        with capsys.disabled():
            print(f"RED {rule} AssertionError")
    for case in cases:
        _assert_plant(case)


def test_the_adopted_wording_is_the_proposed_template_bound() -> None:
    """73-02, no edit round: the committed RGATE-02 record's wording block is the proposed
    template with its gate-date tokens bound to ADOPTED_GATE_DATE; both read or derived here."""
    record = WORDING73_PATH.relative_to(REPO_ROOT).as_posix()
    text = packet46.blob_at(REPO_ROOT, "HEAD", record).decode("utf-8")
    assert wording_block(text) == bind_gate_date(AMENDMENT_TEMPLATE, ADOPTED_GATE_DATE)


# --- the committed sitting (73-02 Task 5, D71-04, RDEBT-01) --------------------------------------

ROUND73_PATHS: Final[tuple[Path, ...]] = (
    PH73 / "73-CHECKPOINT-WORDING-ROUND1.md",
    PH73 / "73-CHECKPOINT-WORDING-ROUND2.md",
)
BASE_LENGTH: Final[int] = 8091


def _head_record(path: Path) -> str | None:
    """The HEAD blob of `path`, decoded as UTF-8, or None when the path is absent at HEAD."""
    relative = path.relative_to(REPO_ROOT).as_posix()
    head = packet46.head_commit(REPO_ROOT)
    code, _out = packet46._run_git(str(REPO_ROOT), "cat-file", "-e", f"{head}:{relative}")
    if code != 0:
        return None
    return packet46.blob_at(REPO_ROOT, "HEAD", relative).decode("utf-8")


def _committed_sitting() -> tuple[str | None, str | None, str | None, bytes, bytes, str | None]:
    """The sitting args as committed: the three records, HEAD CLAUDE.md, the base, the append."""
    head_claude = packet46.blob_at(REPO_ROOT, "HEAD", "CLAUDE.md")
    append_commit = None
    if len(head_claude) > BASE_LENGTH:
        code, out = packet46._run_git(str(REPO_ROOT), "log", "-1", "--format=%H", "--", "CLAUDE.md")
        assert code == 0
        append_commit = out.decode("ascii").strip()
    return (
        _head_record(OWNER73_PATH),
        _head_record(WORDING73_PATH),
        _head_record(GONOGO73_PATH),
        head_claude,
        swap_blob(),
        append_commit,
    )


def _codes(problems: list[str]) -> list[str]:
    return [problem.split(" ")[0] for problem in problems]


def test_the_committed_v67_gate_records_hold_one_sitting() -> None:
    owner, wording, gonogo, head_claude, base, append_commit = _committed_sitting()
    assert owner is not None
    if append_commit is None:
        assert gonogo is None
        assert rgate_sitting_problems(owner, wording, gonogo, head_claude, base) == []
    else:
        assert (
            rgate_sitting_problems(owner, wording, gonogo, head_claude, base, append_commit) == []
        )


def test_each_committed_wording_round_is_well_formed() -> None:
    for path in ROUND73_PATHS:
        text = _head_record(path)
        if text is None:
            continue
        assert rgate_record_problems("RGATE-02", text) == [], path.name
        assert _selected(text) not in _labels(RGATE_OPTIONS["RGATE-02"]), path.name


def test_the_committed_sitting_fails_without_its_owner_record() -> None:
    """RDEBT-01, in memory only: no file is deleted or edited."""
    owner, wording, gonogo, head_claude, base, append_commit = _committed_sitting()
    assert owner is not None
    commit = append_commit or REHEARSAL_APPEND_COMMIT
    absent = rgate_sitting_problems(None, wording, gonogo, head_claude, base, commit)
    assert "P0" in _codes(absent)
    selected_line = f'{S_PREFIX}"{_selected(owner)}"'
    assert owner.count(selected_line) == 1
    declined = owner.replace(selected_line, f'{S_PREFIX}"Do not approve"')
    found = _codes(rgate_sitting_problems(declined, wording, gonogo, head_claude, base, commit))
    if _is_go(gonogo):
        assert "R2" in found, found
    elif wording is not None or gonogo is not None:
        assert "S1" in found, found
    elif head_claude != base:
        assert "S2" in found, found
    if gonogo is not None:
        asked_line = _first(gonogo.split("\n"), ASKED_AFTER_PREFIX)
        assert asked_line is not None
        early = gonogo.replace(asked_line, f"{ASKED_AFTER_PREFIX}{OTHER_COMMIT}")
        found = _codes(rgate_sitting_problems(owner, wording, early, head_claude, base, commit))
        assert "R4" in found, found
