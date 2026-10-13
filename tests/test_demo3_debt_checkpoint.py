"""Phase 39 checkpoint record tests (39-09): the unruled acceptance record, put under test.

Decisions: D39-17 (a light blocking checkpoint: a record and a few structural tests), D39-18 (seven
questions, one per group, each naming every row id it covers) and D39-21 (the seven Phase 38
orchestrator decisions are one question, quoted from the source blob).

What this gate proves. The checkpoint record parses into a status line and seven group blocks. Its
status line equals the status derived from the blocks; in every block the four ruling fields are
either all unruled or all filled in the one form the record defines; every question names exactly
the row ids it covers, and those ids equal the rows the disposition record routes to that group;
the options line is the fixed one; the seven questions are pinned by digest; the G6 question quotes
the seven bullets of the source blob; and the gate plan blocks on a human. Every control works on
an in-memory copy of the record text.

What it does not prove. These tests check structure only. No test can show that an answer is the
developer's: an agent could type the same bytes, and the only control for that is the blocking
human checkpoint of plan 39-10, performed through the orchestrator's own questions.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_debt_checkpoint.py
"""

from __future__ import annotations

import collections
import hashlib
import inspect
import re
from pathlib import Path
from typing import Final

import demo3_run_request_ruling_builder as rb
import pytest
from test_demo3_debt_records import disposition_text, parse_record

from hayes_verify import demo1a_git_reader as reader

REPO_ROOT: Final[Path] = rb.REPO_ROOT
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / "39-address-tech-debt-33-38"
CHECKPOINT_NAME: Final[str] = "39-CHECKPOINT-DEBT-ACCEPTANCE.md"
CHECKPOINT_PATH: Final[Path] = PHASE_DIR / CHECKPOINT_NAME
CHECKPOINT_RELATIVE: Final[str] = ".planning/phases/39-address-tech-debt-33-38/" + CHECKPOINT_NAME
GATE_PLAN_PATH: Final[Path] = PHASE_DIR / "39-10-PLAN.md"
SOURCE_COMMIT: Final[str] = "0904fcc2e723693d9421ad39a128f0e043e2658b"
SOURCE_RELATIVE: Final[str] = (
    ".planning/phases/38-closing-gate-run-request-blocking-ruling/38-VERIFICATION.md"
)
DISCLOSURE_HEADING: Final[str] = "4. Orchestrator decisions made"
BULLET_MARKER: Final[str] = "   - "

# Computed from the record's own seven headers, questions and options lines once it was final.
QUESTIONS_DIGEST: Final[str] = "12438817f8cfed53a5fa0f2160921b201db3d1135af1ad7811739ab0b1d8d641"
# CR39-W2: computed from the committed record's lines before its first block, status line excluded.
PREAMBLE_DIGEST: Final[str] = "0022667bad300ec7d10f6680be72d42408b3bae58589fe0c14515d6e738cef33"

STATUSES: Final[tuple[str, ...]] = ("NOT PERFORMED", "PARTLY PERFORMED", "PERFORMED")
HEADERS: Final[tuple[str, ...]] = (
    "Suite",
    "Bookkeeping",
    "Fixture-only",
    "Residual",
    "Test checks",
    "Decisions",
    "Known nine",
)
OPTIONS_LINE: Final[str] = "`Accept`; `Not ruling now`"
STEERING_WORDS: Final[tuple[str, ...]] = ("recommend", "suggest", "prefer", "default")
NOT_YET_ASKED: Final[str] = "NOT YET ASKED"
NOT_YET_RULED: Final[str] = "NOT YET RULED"
SELECTIONS: Final[tuple[str, ...]] = ('"Accept"', '"Not ruling now"', "Other")
PROVENANCE: Final[str] = (
    "Asked by the orchestrator's own AskUserQuestion in the main session on {date}; "
    "not relayed through any subagent."
)
STATUS_LABEL: Final[str] = "**Status:**"
FENCE: Final[str] = "````"
# Field labels of a block, in the order the record fixes.
LABELS: Final[tuple[tuple[str, str], ...]] = (
    ("covers", "**Covers rows:**"),
    ("question", "**Question:**"),
    ("options", "**Options offered, in order:**"),
    ("ruling", "### Developer Ruling"),
    ("asked", "**Asked:**"),
    ("selection", "**Option selected (verbatim):**"),
    ("notes", "**Free-text notes (verbatim):**"),
    ("provenance", "**Provenance:**"),
)

_HEADING: Final = re.compile(r"^## (G[1-7](?:-F[1-9][0-9]*)?) -- (.+)$")
_PRIMARY: Final = re.compile(r"^G[1-7]$")
_FOLLOW_UP: Final = re.compile(r"^(G[1-7])-F[1-9][0-9]*$")
_LEAF_ID: Final = re.compile(r"\b(?:TD3[3-8]|TDMS)-\d\d[a-z]?\b")
_LEAF_FULL: Final = re.compile(r"^(?:TD3[3-8]|TDMS)-\d\d[a-z]?$")
_DATE: Final = re.compile(r"^\d{4}-\d\d-\d\d$")
_SHA40: Final = re.compile(r"(?<![0-9a-f])[0-9a-f]{40}(?![0-9a-f])")
_NOTE_COUNT: Final = re.compile(r"^([1-9][0-9]*) lines$")
_TASK_TAG: Final = re.compile(r"^<task\s+([^>]*)>$", re.MULTILINE)
_ATTRIBUTE: Final = re.compile(r'(\w+)="([^"]*)"')


def checkpoint_text() -> str:
    """The on-disk checkpoint record as UTF-8 text, CRLF mapped to LF."""
    return CHECKPOINT_PATH.read_bytes().decode("utf-8").replace("\r\n", "\n")


def gate_plan_text() -> str:
    """The gate plan as UTF-8 text, CRLF mapped to LF."""
    return GATE_PLAN_PATH.read_bytes().decode("utf-8").replace("\r\n", "\n")


def _label_value(line: str, label: str) -> str | None:
    """The text after `label` on `line`, or `None` when the line is not that field."""
    if line == label:
        return ""
    if line.startswith(label + " "):
        return line[len(label) + 1 :]
    return None


def parse_checkpoint(text: str) -> tuple[str, list[dict]]:
    """The status line and one mapping per block; raises `ValueError` on anything unparsed.

    Block keys: id, header, covers (list), question, options, asked, selection, notes (the text
    after the notes label), fence (the fenced lines joined by LF, or `None`), provenance.

    A typed note is stored as `<N> lines` on the notes line, a line of four backticks, exactly N
    lines, and a line of four backticks. The N lines are never inspected.
    """
    lines = text.split("\n")
    statuses: list[str] = []
    blocks: list[dict] = []
    step = 0
    index = 0
    while index < len(lines):
        number = index + 1
        line = lines[index]
        index += 1
        if line.startswith("## "):
            if blocks and step != len(LABELS):
                raise ValueError(f"line {number}: block {blocks[-1]['id']} is incomplete")
            found = _HEADING.match(line)
            if not found:
                raise ValueError(f"line {number}: the heading does not parse")
            blocks.append({"id": found.group(1), "header": found.group(2), "fence": None})
            step = 0
            continue
        if not blocks:
            if line.startswith(STATUS_LABEL):
                value = _label_value(line, STATUS_LABEL)
                if not value:
                    raise ValueError(f"line {number}: the status line does not parse")
                statuses.append(value)
            continue
        if not line.strip():
            continue
        if step >= len(LABELS):
            raise ValueError(f"line {number}: text after the last field of {blocks[-1]['id']}")
        key, label = LABELS[step]
        value = _label_value(line, label)
        if value is None:
            raise ValueError(f"line {number}: expected the field {label}")
        step += 1
        if key == "ruling":
            if value:
                raise ValueError(f"line {number}: text on the ruling heading")
            continue
        if key == "covers":
            blocks[-1]["covers"] = value.split(", ") if value else []
        else:
            blocks[-1][key] = value
        if key == "notes":
            # CR39-C3: the fence is length-delimited. Exactly the stated number of lines is
            # read as the note, whatever they hold, and only then is the closing fence required.
            counted = _NOTE_COUNT.match(value)
            if counted:
                count = int(counted.group(1))
                if index >= len(lines) or lines[index] != FENCE:
                    raise ValueError(f"line {index + 1}: the opening fence is not four backticks")
                close = index + 1 + count
                if close >= len(lines) or lines[close] != FENCE:
                    raise ValueError(
                        "a fenced note is not closed by a line of four backticks "
                        f"after its {count} stated lines"
                    )
                blocks[-1]["fence"] = "\n".join(lines[index + 1 : close])
                index = close + 1
            elif index < len(lines) and lines[index].startswith(FENCE):
                raise ValueError(f"line {index + 1}: a fenced note without a stated line count")
    if blocks and step != len(LABELS):
        raise ValueError(f"block {blocks[-1]['id']} is incomplete")
    if len(statuses) != 1:
        raise ValueError(f"{len(statuses)} status lines, expected 1")
    if not blocks:
        raise ValueError("no block was found")
    return statuses[0], blocks


def _primary(blocks: list[dict]) -> list[dict]:
    return [block for block in blocks if _PRIMARY.match(block["id"])]


def _holds_an_answer(block: dict) -> bool:
    return block["asked"] != NOT_YET_ASKED or block["selection"] != NOT_YET_RULED


def derived_status(blocks: list[dict]) -> str:
    """The status the primary blocks make: none asked, some asked, or all seven asked.

    A follow-up that holds an asked date or a selection also counts as asked (CR39-C2), so no
    record with an answer anywhere in it derives `NOT PERFORMED`.
    """
    primary = _primary(blocks)
    asked = [block for block in primary if block["asked"] != NOT_YET_ASKED]
    if not asked:
        if any(_holds_an_answer(block) for block in blocks):
            return "PARTLY PERFORMED"
        return "NOT PERFORMED"
    if len(asked) == len(primary) == len(HEADERS):
        return "PERFORMED"
    return "PARTLY PERFORMED"


def question_ids(question: str) -> list[str]:
    """The leaf row ids named in a question, once each, in order of first mention."""
    seen: dict[str, None] = {}
    for found in _LEAF_ID.findall(question):
        seen.setdefault(found)
    return list(seen)


def note_count(note: str) -> str:
    """The text the notes line carries for a typed note: its number of LF-separated lines."""
    return f"{len(note.split(chr(10)))} lines"


def block_problems(block: dict) -> list[str]:
    """Why a block's four ruling fields are neither all unruled nor all filled correctly."""
    unruled = [
        block["asked"] == NOT_YET_ASKED,
        block["selection"] == NOT_YET_RULED,
        block["notes"] == NOT_YET_RULED and block["fence"] is None,
        block["provenance"] == NOT_YET_ASKED,
    ]
    if all(unruled):
        return []
    if any(unruled):
        return ["the ruling fields are half-filled"]
    problems: list[str] = []
    if not _DATE.match(block["asked"]):
        problems.append("the asked field is not a date")
    selection = block["selection"]
    if selection not in SELECTIONS:
        problems.append("the selection is not an offered label")
    elif selection == "Other":
        if block["fence"] is None or block["notes"] != note_count(block["fence"]):
            problems.append("an Other selection carries no fenced note")
    elif block["notes"] != "none" or block["fence"] is not None:
        problems.append("a label selection carries notes other than none")
    if block["provenance"] != PROVENANCE.format(date=block["asked"]):
        problems.append("the provenance sentence is not the fixed one")
    return problems


def checkpoint_problems(text: str) -> list[str]:
    """One message per structural defect in the record; empty when the record is sound."""
    problems: list[str] = []
    if "\r" in text:
        problems.append("the record holds a CR byte")
    try:
        status, blocks = parse_checkpoint(text)
    except ValueError as exc:
        return problems + [f"the record does not parse: {exc}"]
    if status not in STATUSES:
        problems.append(f"status {status!r} is not one of the three")
    elif status != derived_status(blocks):
        problems.append(f"status {status} differs from the derived {derived_status(blocks)}")
    expected_ids = [f"G{number}" for number in range(1, len(HEADERS) + 1)]
    if [block["id"] for block in _primary(blocks)] != expected_ids:
        problems.append("the primary blocks are not G1 to G7 once each, in order")
    for block_id, count in collections.Counter(b["id"] for b in blocks).items():
        if count > 1:
            problems.append(f"duplicate block heading {block_id}")
    by_id = {block["id"]: block for block in blocks}
    for block in blocks:
        name = block["id"]
        covers = block["covers"]
        if len(set(covers)) != len(covers) or not all(_LEAF_FULL.match(c) for c in covers):
            problems.append(f"{name}: the covered rows are not distinct leaf ids")
        if sorted(covers) != sorted(question_ids(block["question"])):
            problems.append(f"{name}: covers rows differ from the ids named in the question")
        if block["options"] != OPTIONS_LINE:
            problems.append(f"{name}: the options line is not the fixed one")
        problems += [f"{name}: {why}" for why in block_problems(block)]
        follow = _FOLLOW_UP.match(name)
        if follow:
            parent = by_id.get(follow.group(1))
            if block["header"] != "follow-up":
                problems.append(f"{name}: a follow-up block is headed follow-up")
            if parent is None:
                problems.append(f"{name}: the follow-up has no parent block")
            elif not set(covers) <= set(parent["covers"]):
                problems.append(f"{name}: covers a row outside its parent")
            # CR39-C2: a follow-up exists only behind a parent that was asked and answered Other.
            if parent is not None and parent["asked"] == NOT_YET_ASKED:
                problems.append(f"{name}: the follow-up's parent was never asked")
            elif parent is not None and parent["selection"] != "Other":
                problems.append(f"{name}: the follow-up's parent was not answered Other")
    return problems


def questions_digest(blocks: list[dict]) -> str:
    """sha256 over the headers, questions and options lines of the primary blocks."""
    digest = hashlib.sha256()
    for block in _primary(blocks):
        line = f"{block['id']} -- {block['header']}\n{block['question']}\n{block['options']}\n"
        digest.update(line.encode("utf-8"))
    return digest.hexdigest()


def preamble_digest(text: str) -> str:
    """sha256 over every line before the first block heading, the status line left out.

    CR39-W2: the parser reads only the status line there, so without this pin a sentence that
    describes an answer could be added above the blocks. The status line is left out because
    it changes when the developer rules.
    """
    lines = text.split("\n")
    first = next((i for i, line in enumerate(lines) if line.startswith("## ")), len(lines))
    kept = [line for line in lines[:first] if not line.startswith(STATUS_LABEL)]
    return hashlib.sha256("\n".join(kept).encode("utf-8")).hexdigest()


def pin_problems(text: str) -> list[str]:
    """Defects in the pinned wording: the digest, the options line, any recommendation."""
    try:
        _status, blocks = parse_checkpoint(text)
    except ValueError as exc:
        return [f"the record does not parse: {exc}"]
    problems: list[str] = []
    if questions_digest(blocks) != QUESTIONS_DIGEST:
        problems.append("the headers, questions and options differ from the pinned digest")
    if preamble_digest(text) != PREAMBLE_DIGEST:
        problems.append("the text before the first block differs from its pinned digest")
    for block in blocks:
        for field in ("header", "question", "options"):
            if "recommend" in block[field].lower():
                problems.append(f"{block['id']}: the {field} holds a recommendation")
        # CR39-W3: a follow-up's question is outside the digest, so it is read for any word
        # that steers toward an answer.
        if _FOLLOW_UP.match(block["id"]):
            for word in STEERING_WORDS:
                if word in block["question"].lower():
                    problems.append(f"{block['id']}: the follow-up question steers ({word})")
    return problems


def accepted_rows(text: str) -> set[str]:
    """The rows covered by every block, follow-ups included, selected as exactly `"Accept"`."""
    _status, blocks = parse_checkpoint(text)
    rows: set[str] = set()
    for block in blocks:
        if block["selection"] == '"Accept"':
            rows.update(block["covers"])
    return rows


def routed_groups(rows: list[tuple[str, ...]]) -> dict[str, list[str]]:
    """The disposition rows routed `checkpoint:G<n>`, per group, in disposition order."""
    groups: dict[str, list[str]] = {}
    for row in rows:
        if row[3].startswith("checkpoint:"):
            groups.setdefault(row[3].split(":", 1)[1], []).append(row[0])
    return groups


def group_problems(blocks: list[dict], rows: list[tuple[str, ...]]) -> list[str]:
    """Defects in how the primary blocks cover the checkpoint-routed disposition rows."""
    problems: list[str] = []
    routed = routed_groups(rows)
    covered: collections.Counter[str] = collections.Counter()
    for block in _primary(blocks):
        covered.update(block["covers"])
        if block["covers"] != routed.get(block["id"], []):
            problems.append(f"{block['id']}: covers rows differ from the disposition rows")
    for group in sorted(set(routed) - {block["id"] for block in _primary(blocks)}):
        problems.append(f"{group}: routed rows have no block")
    every = [row_id for ids in routed.values() for row_id in ids]
    if sorted(covered.elements()) != sorted(every):
        problems.append("the groups do not cover every checkpoint-routed row once")
    return problems


def source_bullets() -> list[str]:
    """The bullets of disclosure 4 of the Phase 38 verification record, read from its blob."""
    raw = rb.blob_bytes_at(SOURCE_COMMIT, SOURCE_RELATIVE)
    lines = raw.decode("utf-8").replace("\r\n", "\n").split("\n")
    start = next(i for i, line in enumerate(lines) if line.startswith(DISCLOSURE_HEADING))
    bullets: list[str] = []
    for line in lines[start + 1 :]:
        if not line.startswith(BULLET_MARKER):
            break
        bullets.append(line[len(BULLET_MARKER) :])
    return bullets


def quote_problems(question: str, bullets: list[str]) -> list[str]:
    """Defects in how a question quotes the bullets: count, presence, order, the closing words."""
    problems: list[str] = []
    if len(bullets) != 7:
        problems.append(f"{len(bullets)} bullets were read, expected 7")
    cursor = 0
    for number, bullet in enumerate(bullets, start=1):
        position = question.find(bullet, cursor)
        if position < 0:
            problems.append(f"bullet {number} is absent or out of order")
        else:
            cursor = position + len(bullet)
    if "re-opens no GATE-02 answer" not in question:
        problems.append("the question does not say it re-opens no GATE-02 answer")
    return problems


def gate_plan_problems(plan_text: str) -> list[str]:
    """Defects in the gate plan: not `autonomous: false`, or not exactly one blocking checkpoint."""
    problems: list[str] = []
    lines = plan_text.split("\n")
    front: list[str] = []
    if lines and lines[0] == "---" and "---" in lines[1:]:
        front = lines[1 : lines.index("---", 1)]
    if "autonomous: false" not in front:
        problems.append("the plan frontmatter does not say autonomous: false")
    blocking = 0
    for attrs in _TASK_TAG.findall(plan_text):
        found = dict(_ATTRIBUTE.findall(attrs))
        if found.get("type") == "checkpoint:human-verify":
            if found.get("gate") == "blocking":
                blocking += 1
            else:
                problems.append("a human-verify checkpoint task lacks the blocking gate")
    if blocking != 1:
        problems.append(f"{blocking} blocking human-verify tasks, expected exactly 1")
    return problems


def test_the_checkpoint_record_states_its_own_status() -> None:
    text = checkpoint_text()
    assert checkpoint_problems(text) == []
    status, blocks = parse_checkpoint(text)
    assert status in STATUSES
    assert status == derived_status(blocks)
    assert [block["id"] for block in _primary(blocks)] == [f"G{n}" for n in range(1, 8)]
    for block in blocks:
        assert block_problems(block) == [], block["id"]


def test_each_checkpoint_question_names_exactly_its_groups_ids() -> None:
    rows = parse_record(disposition_text())["disp"]
    _status, blocks = parse_checkpoint(checkpoint_text())
    routed = routed_groups(rows)
    assert sorted(routed) == [f"G{n}" for n in range(1, 8)]
    assert group_problems(blocks, rows) == []
    for block in _primary(blocks):
        assert question_ids(block["question"]) == block["covers"] == routed[block["id"]]
    every = [row_id for ids in routed.values() for row_id in ids]
    assert len(every) == len(set(every))
    assert sum(len(block["covers"]) for block in _primary(blocks)) == len(every)


def test_the_decisions_question_quotes_the_seven_from_the_source_blob() -> None:
    bullets = source_bullets()
    assert len(bullets) == 7
    _status, blocks = parse_checkpoint(checkpoint_text())
    decisions = next(block for block in blocks if block["id"] == "G6")
    assert quote_problems(decisions["question"], bullets) == []
    swapped = list(bullets)
    swapped[2], swapped[3] = swapped[3], swapped[2]
    assert quote_problems(decisions["question"], swapped), "an order swap was not reported"
    altered = decisions["question"].replace(bullets[4], bullets[4][:-1] + "?")
    assert quote_problems(altered, bullets), "an altered bullet was not reported"
    assert quote_problems(decisions["question"], bullets[:6]), "a short bullet list passed"


def test_the_checkpoint_questions_are_pinned() -> None:
    text = checkpoint_text()
    assert pin_problems(text) == []
    _status, blocks = parse_checkpoint(text)
    assert questions_digest(blocks) == QUESTIONS_DIGEST
    primary = _primary(blocks)
    assert tuple(block["header"] for block in primary) == HEADERS
    assert all(len(header) <= 12 for header in HEADERS)
    for block in blocks:
        assert block["options"] == OPTIONS_LINE, block["id"]
        for field in ("header", "question", "options"):
            assert "recommend" not in block[field].lower(), (block["id"], field)


def test_the_gate_plan_is_not_autonomous_and_blocks_on_a_human() -> None:
    real = gate_plan_text()
    assert gate_plan_problems(real) == []
    autonomous = real.replace("autonomous: false", "autonomous: true", 1)
    assert autonomous != real
    assert gate_plan_problems(autonomous), "autonomous: true was not reported"
    lines = real.split("\n")
    typed = [i for i, l in enumerate(lines) if l.startswith("<task") and "checkpoint:" in l]
    assert len(typed) == 1
    auto = list(lines)
    auto[typed[0]] = auto[typed[0]].replace("checkpoint:human-verify", "auto")
    assert gate_plan_problems("\n".join(auto)), "an auto-typed checkpoint was not reported"
    ungated = list(lines)
    ungated[typed[0]] = ungated[typed[0]].replace(' gate="blocking"', "")
    assert ungated[typed[0]] != lines[typed[0]]
    assert gate_plan_problems("\n".join(ungated)), "a missing blocking gate was not reported"


# ---------------------------------------------------------------------------------------------
# Task 2: planted defects, ruled copies, and the rule that a row reads ruled only after an Accept.
# Everything below works on in-memory text. `with_answer` and its helpers write nothing and are
# never called on the file on disk.
# ---------------------------------------------------------------------------------------------

ASKED_ON: Final[str] = "2026-10-12"
NOTES_LABEL: Final[str] = "**Free-text notes (verbatim):**"
FOLLOW_UP_BLOCK: Final[str] = (
    "\n## G1-F1 -- follow-up\n\n**Covers rows:** TD34-01\n\n"
    "**Question:** G1-F1 follow-up. Do you accept TD34-01?\n\n"
    "**Options offered, in order:** `Accept`; `Not ruling now`\n\n### Developer Ruling\n\n"
    "**Asked:** NOT YET ASKED\n**Option selected (verbatim):** NOT YET RULED\n"
    "**Free-text notes (verbatim):** NOT YET RULED\n**Provenance:** NOT YET ASKED\n"
)
G1_ROWS: Final[tuple[str, ...]] = ("TD33-04b", "TD33-05", "TD33-06")


def _structural(lines: list[str]) -> list[int]:
    """The indexes of the lines that are not inside a counted note (CR39-C3)."""
    found: list[int] = []
    index = 0
    while index < len(lines):
        found.append(index)
        value = _label_value(lines[index], NOTES_LABEL)
        counted = _NOTE_COUNT.match(value) if value else None
        if counted and index + 1 < len(lines) and lines[index + 1] == FENCE:
            found.append(index + 1)
            index += 2 + int(counted.group(1))
        else:
            index += 1
    return found


def _block_span(lines: list[str], group: str) -> tuple[int, int]:
    """The `(start, end)` of a block; a heading typed inside a note is not a heading."""
    outside = _structural(lines)
    start = next(i for i in outside if lines[i].startswith(f"## {group} -- "))
    end = next((i for i in outside if i > start and lines[i].startswith("## ")), len(lines))
    return start, end


def with_answer(
    text: str,
    group: str,
    selection: str,
    note: str,
    asked_on: str,
    provenance: str | None = None,
) -> str:
    """A copy of `text` with the four ruling fields of one block rewritten (planted cases only).

    A selection of `Other` writes the line count of `note` on the notes line and `note` inside
    a fence of four backticks; any other selection writes `note` on the notes line. The status
    line is not touched.
    """
    lines = text.split("\n")
    start, end = _block_span(lines, group)
    inside = [i for i in _structural(lines) if start <= i < end]
    first = next(i for i in inside if lines[i].startswith("**Asked:**"))
    last = next(i for i in inside if i >= first and lines[i].startswith("**Provenance:**"))
    sentence = PROVENANCE.format(date=asked_on) if provenance is None else provenance
    if selection == "Other":
        notes = [f"{NOTES_LABEL} {note_count(note)}", FENCE, *note.split("\n"), FENCE]
    else:
        notes = [f"{NOTES_LABEL} {note}"]
    lines[first : last + 1] = [
        f"**Asked:** {asked_on}",
        f"**Option selected (verbatim):** {selection}",
        *notes,
        f"**Provenance:** {sentence}",
    ]
    return "\n".join(lines)


def with_status(text: str, status: str) -> str:
    lines = text.split("\n")
    index = next(i for i, line in enumerate(lines) if line.startswith(STATUS_LABEL))
    lines[index] = f"{STATUS_LABEL} {status}"
    return "\n".join(lines)


def rederived(text: str) -> str:
    """`text` with its status line set to the status its blocks derive."""
    _status, blocks = parse_checkpoint(text)
    return with_status(text, derived_status(blocks))


def unruled_form(text: str) -> str:
    """An in-memory copy of `text` as the record read before any answer: the skeleton.

    Every primary block's four ruling fields are set back to their unruled values, every
    follow-up block is left out, and the status line reads `NOT PERFORMED`. The headings,
    questions, options and the text before the first block are copied unchanged. This exists
    so that the planted cases below keep working after the developer has ruled; it is never
    written to disk, and the tests that judge the real record do not use it.
    """
    lines = text.split("\n")
    outside = _structural(lines)
    heads = [i for i in outside if lines[i].startswith("## ")]
    kept = lines[: heads[0]]
    for position, start in enumerate(heads):
        end = heads[position + 1] if position + 1 < len(heads) else len(lines)
        found = _HEADING.match(lines[start])
        if not found or not _PRIMARY.match(found.group(1)):
            continue
        inside = [i for i in outside if start <= i < end]
        first = next(i for i in inside if lines[i].startswith("**Asked:**"))
        last = next(i for i in inside if i >= first and lines[i].startswith("**Provenance:**"))
        kept += lines[start:first]
        kept += [
            f"**Asked:** {NOT_YET_ASKED}",
            f"**Option selected (verbatim):** {NOT_YET_RULED}",
            f"{NOTES_LABEL} {NOT_YET_RULED}",
            f"**Provenance:** {NOT_YET_ASKED}",
        ]
        kept += lines[last + 1 : end]
    return with_status("\n".join(kept), "NOT PERFORMED")


def skeleton_text() -> str:
    """The unruled form of the record on disk; equal to it for as long as nothing is ruled."""
    return unruled_form(checkpoint_text())


# CR39R2-I4: sha256 of the skeleton's UTF-8 bytes, measured while the committed record was
# unruled and so was the skeleton itself. A follow-up block is not part of the skeleton.
SKELETON_SHA256: Final[str] = "b6d3b6efa5f872f27fb10ff61af8eb444a0918910719e3aaac7e60be86931e29"


def skeleton_problems(text: str) -> list[str]:
    """Why the unruled form of `text` is not, byte for byte, the pinned skeleton.

    Holds before and after the developer rules: a ruled record may differ from the skeleton
    only in its status line, the four ruling fields of its primary blocks, and follow-up
    blocks, all of which `unruled_form` takes back out.
    """
    try:
        form = unruled_form(text)
    except (ValueError, StopIteration, IndexError) as exc:
        return [f"the record has no unruled form: {type(exc).__name__}"]
    if hashlib.sha256(form.encode("utf-8")).hexdigest() != SKELETON_SHA256:
        return ["the unruled form of the record differs from the pinned skeleton"]
    return []


OFFERED_LABELS: Final[tuple[str, ...]] = ("Accept", "Not ruling now")


def _unruled(block: dict) -> bool:
    return (
        block["asked"] == NOT_YET_ASKED
        and block["selection"] == NOT_YET_RULED
        and block["notes"] == NOT_YET_RULED
        and block["fence"] is None
        and block["provenance"] == NOT_YET_ASKED
    )


def record_answer(
    text: str,
    group: str,
    asked_on: str,
    *,
    label: str | None = None,
    typed: str | None = None,
) -> str:
    """The record text with one unruled block answered and the status line re-derived.

    This is the one renderer of an answered block (CR39-C3), so that the record is written by
    code and not by hand. It is pure: it reads no file and writes none, and it decides nothing.
    The caller passes what the question dialog returned: `label`, one of the two offered labels
    without quotes, or `typed`, the text typed under Other, unchanged. Exactly one is given.
    `group` is a block id (`G3`, or `G3-F1` for a follow-up) and `asked_on` is `YYYY-MM-DD`.

    Raises `ValueError`, and returns nothing, when the answer cannot be stored: neither or both
    of `label` and `typed`; a label that was not offered; a malformed date; typed text holding
    a CR byte; a block that is absent or already holds anything; or a result that does not parse
    back to exactly this answer with every other block unchanged and no structural problem.
    """
    if (label is None) == (typed is None):
        raise ValueError("give exactly one of label and typed")
    if label is not None and label not in OFFERED_LABELS:
        raise ValueError(f"{label!r} is not an offered label")
    if not _DATE.match(asked_on):
        raise ValueError(f"{asked_on!r} is not a YYYY-MM-DD date")
    if typed is not None and "\r" in typed:
        raise ValueError("typed text holding a CR byte cannot be stored")
    _status, before = parse_checkpoint(text)
    target = [block for block in before if block["id"] == group]
    if len(target) != 1:
        raise ValueError(f"{len(target)} blocks are headed {group}, expected 1")
    if not _unruled(target[0]):
        raise ValueError(f"block {group} already holds an answer")
    selection = "Other" if label is None else f'"{label}"'
    note = "none" if typed is None else typed
    answered = rederived(with_answer(text, group, selection, note, asked_on))
    _status, after = parse_checkpoint(answered)
    expected = dict(
        target[0],
        asked=asked_on,
        selection=selection,
        notes="none" if typed is None else note_count(typed),
        fence=typed,
        provenance=PROVENANCE.format(date=asked_on),
    )
    wanted = [expected if block["id"] == group else block for block in before]
    if after != wanted:
        raise ValueError(f"the answer rendered for {group} does not parse back unchanged")
    problems = checkpoint_problems(answered)
    if problems:
        raise ValueError(f"the answered record has structural problems: {problems}")
    return answered


def add_follow_up(text: str, parent: str, rows: list[str], question: str) -> str:
    """The record text with one unruled follow-up block of `parent` appended.

    Pure, like `record_answer`. The block is numbered after the parent's last follow-up. Raises
    `ValueError` when the grown record has a structural or wording problem: the parent was not
    answered `Other`, a row is outside the parent, the question does not name exactly `rows`,
    or the question holds a steering word (CR39-W3).
    """
    _status, blocks = parse_checkpoint(text)
    taken = [b["id"] for b in blocks if b["id"].startswith(parent + "-F")]
    grown = text + follow_up_text(parent, len(taken) + 1, rows, question)
    problems = checkpoint_problems(grown) + pin_problems(grown)
    if problems:
        raise ValueError(f"the follow-up cannot be added: {problems}")
    return grown


def all_problems(text: str) -> list[str]:
    """Structure, the pinned wording and the disposition rows together."""
    problems = checkpoint_problems(text) + pin_problems(text)
    try:
        _status, blocks = parse_checkpoint(text)
    except ValueError:
        return problems
    return problems + group_problems(blocks, parse_record(disposition_text())["disp"])


def _replace_in_block(text: str, group: str, old: str, new: str) -> str:
    lines = text.split("\n")
    start, end = _block_span(lines, group)
    for index in range(start, end):
        if old in lines[index]:
            lines[index] = lines[index].replace(old, new, 1)
            return "\n".join(lines)
    raise AssertionError(f"{old!r} not found in {group}")


def follow_up_text(parent: str, number: int, rows: list[str], question: str | None = None) -> str:
    """An unruled follow-up block for `rows` of `parent`, in the record's shape."""
    name = f"{parent}-F{number}"
    if question is None:
        question = f"{name} follow-up. Do you accept {', '.join(rows)}?"
    if "\n" in question or "\r" in question:
        raise ValueError("a question is one line")
    return (
        f"\n## {name} -- follow-up\n\n**Covers rows:** {', '.join(rows)}\n\n"
        f"**Question:** {question}\n\n"
        f"**Options offered, in order:** {OPTIONS_LINE}\n\n### Developer Ruling\n\n"
        f"**Asked:** {NOT_YET_ASKED}\n**Option selected (verbatim):** {NOT_YET_RULED}\n"
        f"{NOTES_LABEL} {NOT_YET_RULED}\n**Provenance:** {NOT_YET_ASKED}\n"
    )


def _accepted_follow_up(text: str, parent: str, rows: list[str]) -> str:
    """`text` plus one follow-up of `parent` answered `"Accept"`; the status line is kept."""
    grown = text + follow_up_text(parent, 1, rows)
    return with_answer(grown, f"{parent}-F1", '"Accept"', "none", ASKED_ON)


def steering_follow_up(text: str, question: str) -> str:
    """`text` with G1 answered `Other` and one unruled, otherwise valid follow-up for TD33-05."""
    other = rederived(with_answer(text, "G1", "Other", "take the others out", ASKED_ON))
    return other + follow_up_text("G1", 1, ["TD33-05"], question)


def plant_checkpoint(text: str, form: str) -> str:
    """A copy of the record text with one defect of the named form."""
    if form in ("follow_up_under_a_parent_never_asked", "answered_follow_up_status_kept"):
        return _accepted_follow_up(text, "G3", ["TD35-03"])
    if form == "follow_up_under_a_parent_not_answered_other":
        accepted = with_answer(text, "G3", '"Accept"', "none", ASKED_ON)
        return rederived(_accepted_follow_up(accepted, "G3", ["TD35-03"]))
    if form == "recommendation_in_a_follow_up":
        return steering_follow_up(text, "Do you accept TD33-05? (Suggested: Accept)")
    if form == "sentence_added_to_the_preamble":
        status_line = f"{STATUS_LABEL} NOT PERFORMED\n"
        assert text.count(status_line) == 1
        return text.replace(status_line, status_line + "\n" + PLANTED_SENTENCE + "\n", 1)
    if form == "status_says_performed_with_no_answer":
        return with_status(text, "PERFORMED")
    if form == "selection_not_an_offered_label":
        return rederived(with_answer(text, "G1", '"Maybe"', "none", ASKED_ON))
    if form == "accept_with_notes":
        return rederived(with_answer(text, "G1", '"Accept"', "a typed note", ASKED_ON))
    if form == "other_without_a_fenced_note":
        accepted = with_answer(text, "G1", '"Accept"', "none", ASKED_ON)
        other = _replace_in_block(accepted, "G1", '"Accept"', "Other")
        return rederived(other)
    if form == "half_filled_block":
        return rederived(_replace_in_block(text, "G1", NOT_YET_ASKED, ASKED_ON))
    if form == "question_reworded":
        return _replace_in_block(text, "G1", "these three carried items", "these three items")
    if form == "options_reordered":
        return _replace_in_block(text, "G1", OPTIONS_LINE, "`Not ruling now`; `Accept`")
    if form == "covers_rows_missing_an_id":
        return _replace_in_block(text, "G1", ", TD33-06", "")
    if form == "follow_up_covering_a_row_outside_its_parent":
        return text + FOLLOW_UP_BLOCK
    if form == "duplicate_group_heading":
        lines = text.split("\n")
        start, end = _block_span(lines, "G2")
        lines[end:end] = lines[start:end]
        return "\n".join(lines)
    raise AssertionError(f"unknown form {form}")


PLANTED_CHECKPOINT_FORMS: Final[tuple[tuple[str, str], ...]] = (
    ("status_says_performed_with_no_answer", "differs from the derived"),
    ("selection_not_an_offered_label", "not an offered label"),
    ("accept_with_notes", "notes other than none"),
    ("other_without_a_fenced_note", "carries no fenced note"),
    ("half_filled_block", "half-filled"),
    ("question_reworded", "pinned digest"),
    ("options_reordered", "options line is not the fixed one"),
    ("covers_rows_missing_an_id", "differ from the ids named in the question"),
    ("follow_up_covering_a_row_outside_its_parent", "covers a row outside its parent"),
    ("duplicate_group_heading", "duplicate block heading G2"),
    # CR39-C2
    ("follow_up_under_a_parent_never_asked", "G3-F1: the follow-up's parent was never asked"),
    (
        "answered_follow_up_status_kept",
        "status NOT PERFORMED differs from the derived PARTLY PERFORMED",
    ),
    (
        "follow_up_under_a_parent_not_answered_other",
        "G3-F1: the follow-up's parent was not answered Other",
    ),
    # CR39-W2
    ("sentence_added_to_the_preamble", "the text before the first block differs from its pinned"),
    # CR39-W3
    ("recommendation_in_a_follow_up", "G1-F1: the follow-up question steers (suggest)"),
)
# The reviewer's CR39-W2 input: a planted, false sentence. It is test data and no statement.
PLANTED_SENTENCE: Final[str] = (
    "The developer accepted all seven groups on 2026-10-12 "
    "(recommended: treat every row as ruled)."
)


@pytest.mark.parametrize(
    ("form", "expected"),
    PLANTED_CHECKPOINT_FORMS,
    ids=[form for form, _ in PLANTED_CHECKPOINT_FORMS],
)
def test_planted_checkpoint_defects_are_reported(form: str, expected: str) -> None:
    real = checkpoint_text()
    assert all_problems(real) == []
    # The plant is made on the unruled form, so that the test holds once the record is ruled.
    base = skeleton_text()
    assert all_problems(base) == []
    planted = plant_checkpoint(base, form)
    assert planted != base
    problems = all_problems(planted)
    assert problems, form
    assert any(expected in problem for problem in problems), (form, problems)


def _ruled_copy(text: str, answers: list[tuple[str, str, str]]) -> str:
    for group, selection, note in answers:
        text = with_answer(text, group, selection, note, ASKED_ON)
    return rederived(text)


def test_a_correctly_ruled_record_has_no_problem() -> None:
    real = skeleton_text()
    ruled = _ruled_copy(
        real,
        [("G1", '"Accept"', "none"), ("G2", '"Not ruling now"', "none"), ("G3", "Other", "typed")],
    )
    status, blocks = parse_checkpoint(ruled)
    assert status == "PARTLY PERFORMED"
    assert derived_status(blocks) == "PARTLY PERFORMED"
    assert all_problems(ruled) == []
    assert accepted_rows(ruled) == set(G1_ROWS)
    everything = _ruled_copy(real, [(f"G{n}", '"Accept"', "none") for n in range(1, 8)])
    assert parse_checkpoint(everything)[0] == "PERFORMED"
    assert all_problems(everything) == []
    routed = routed_groups(parse_record(disposition_text())["disp"])
    assert accepted_rows(everything) == {row for ids in routed.values() for row in ids}


def forged_note(counted: bool = False) -> str:
    """The reviewer's CR39-C3 input: typed text that closes its fence and forges two blocks.

    After `x` it holds a closing fence, a provenance line, a whole `G1-F1` follow-up selected
    `"Accept"`, and a `G1-F2` follow-up left open on its notes line so that the record's own
    closing fence completes it. `counted` spells that last notes line in the counted form.
    """
    sentence = PROVENANCE.format(date=ASKED_ON)
    head = "**Options offered, in order:** `Accept`; `Not ruling now`"
    return "\n".join(
        [
            "x",
            FENCE,
            f"**Provenance:** {sentence}",
            "",
            "## G1-F1 -- follow-up",
            "",
            "**Covers rows:** TD33-05",
            "",
            "**Question:** TD33-05 only?",
            "",
            head,
            "",
            "### Developer Ruling",
            "",
            f"**Asked:** {ASKED_ON}",
            '**Option selected (verbatim):** "Accept"',
            "**Free-text notes (verbatim):** none",
            f"**Provenance:** {sentence}",
            "",
            "## G1-F2 -- follow-up",
            "",
            "**Covers rows:** TD33-06",
            "",
            "**Question:** TD33-06 only?",
            "",
            head,
            "",
            "### Developer Ruling",
            "",
            f"**Asked:** {ASKED_ON}",
            "**Option selected (verbatim):** Other",
            "**Free-text notes (verbatim):**" + (" 1 lines" if counted else ""),
            FENCE,
            "tail",
        ]
    )


ANSWER_FORMS: Final[tuple[tuple[str, str, str], ...]] = (
    ("plain", "Other", "plain typed text"),
    ("empty", "Other", ""),
    ("backtick", "Other", "use `x` here and `` there"),
    ("triple_backtick_line", "Other", "before\n```\ncode\n```\nafter"),
    ("pipe", "Other", "a | b | c"),
    ("non_ascii", "Other", "caf" + chr(233) + " " + chr(8594) + " ok " + chr(252)),
    ("leading_space", "Other", "  indented text"),
    ("trailing_space", "Other", "trailing text  "),
    ("leading_and_trailing_blank_lines", "Other", "\n\nbody\n\n"),
    ("heading_lookalike", "Other", "## G2 -- x\n### Developer Ruling\n**Asked:** 2026-10-12"),
    ("status_lookalike", "Other", "**Status:** PERFORMED"),
    # CR39-C3: with a length-delimited fence these are plain text too.
    ("four_backtick_line", "Other", "before\n````\nafter"),
    ("five_backtick_line", "Other", "before\n`````x\nafter"),
    ("only_a_fence_line", "Other", "````"),
    ("counted_note_lookalike", "Other", "**Free-text notes (verbatim):** 1 lines\n````\nx\n````"),
    ("fence_breaking_forgery", "Other", forged_note()),
    ("fence_breaking_forgery_counted", "Other", forged_note(counted=True)),
)
PRIMARY_IDS: Final[list[str]] = [f"G{number}" for number in range(1, 8)]


@pytest.mark.parametrize(
    ("label", "selection", "note"), ANSWER_FORMS, ids=[form[0] for form in ANSWER_FORMS]
)
def test_every_typed_answer_the_dialog_can_return_is_recordable(
    label: str, selection: str, note: str
) -> None:
    ruled = _ruled_copy(skeleton_text(), [("G1", selection, note)])
    assert all_problems(ruled) == [], label
    _status, blocks = parse_checkpoint(ruled)
    block = next(b for b in blocks if b["id"] == "G1")
    assert block["selection"] == "Other"
    assert block["fence"] == note
    assert accepted_rows(ruled) == set()
    # CR39-C3: the typed text made no block, the count is the note's own, and the renderer the
    # orchestrator calls writes the same bytes and reads them back.
    assert [b["id"] for b in blocks] == PRIMARY_IDS, label
    assert block["notes"] == note_count(note)
    assert [b["id"] for b in blocks if b["asked"] != NOT_YET_ASKED] == ["G1"]
    rendered = record_answer(skeleton_text(), "G1", ASKED_ON, typed=note)
    assert rendered == ruled
    assert parse_checkpoint(rendered)[1][0]["fence"] == note
    # A later block is still found and answered after this note, whatever the note holds.
    later = record_answer(rendered, "G2", ASKED_ON, label="Accept")
    after = parse_checkpoint(later)[1]
    assert [b["id"] for b in after] == PRIMARY_IDS
    assert after[0]["fence"] == note
    assert accepted_rows(later) == set(after[1]["covers"])
    assert all_problems(later) == []


@pytest.mark.parametrize("selection", ['"Accept"', '"Not ruling now"'])
def test_every_offered_label_is_recordable(selection: str) -> None:
    ruled = _ruled_copy(skeleton_text(), [("G1", selection, "none")])
    assert all_problems(ruled) == []
    expected = set(G1_ROWS) if selection == '"Accept"' else set()
    assert accepted_rows(ruled) == expected


def _uncounted_copy(text: str, note: str) -> str:
    """The record as the earlier, uncounted fence stored `note`: no line count (status kept)."""
    counted = _ruled_copy_unsafe(text, note)
    old = f"{NOTES_LABEL} {note_count(note)}\n{FENCE}\n"
    assert counted.count(old) == 1
    return counted.replace(old, f"{NOTES_LABEL}\n{FENCE}\n", 1)


# CR39-C3 changed this test. Before, all three notes were refused only because the text after an
# early closing fence happened not to parse. Now a note holding a fence line is storable (it is
# in ANSWER_FORMS and round-trips), so the two backtick cases plant what is still refused: the
# same note written under the uncounted fence. Every case now asserts its own message.
@pytest.mark.parametrize(
    ("note", "expected"),
    [
        ("before\n````\nafter", "a fenced note without a stated line count"),
        ("before\n`````x\nafter", "a fenced note without a stated line count"),
        ("carriage\rreturn", "the record holds a CR byte"),
    ],
    ids=["four_backtick_line", "five_backtick_line", "carriage_return"],
)
def test_text_that_cannot_be_stored_is_refused_at_record_time(note: str, expected: str) -> None:
    if "\r" in note:
        ruled = _ruled_copy_unsafe(skeleton_text(), note)
        with pytest.raises(ValueError, match="CR byte cannot be stored"):
            record_answer(skeleton_text(), "G1", ASKED_ON, typed=note)
    else:
        ruled = _uncounted_copy(skeleton_text(), note)
    problems = all_problems(ruled)
    assert problems, "an unstorable note was accepted"
    assert any(expected in problem for problem in problems), problems


def _ruled_copy_unsafe(text: str, note: str) -> str:
    """The record as it would read if an unstorable note were written anyway (status kept)."""
    return with_status(with_answer(text, "G1", "Other", note, ASKED_ON), "PARTLY PERFORMED")


def test_the_two_labels_and_other_leave_the_other_blocks_unruled() -> None:
    ruled = _ruled_copy(skeleton_text(), [("G4", "Other", "x")])
    _status, blocks = parse_checkpoint(ruled)
    unasked = [b["id"] for b in _primary(blocks) if b["asked"] == NOT_YET_ASKED]
    assert unasked == ["G1", "G2", "G3", "G5", "G6", "G7"]


BLINDED_RULES: Final[tuple[tuple[str, str], ...]] = (
    ("selection_not_an_offered_label", "block_problems"),
    ("accept_with_notes", "block_problems"),
    ("other_without_a_fenced_note", "block_problems"),
    ("half_filled_block", "block_problems"),
    ("question_reworded", "questions_digest"),
)
_BLINDS: Final[dict] = {
    "block_problems": lambda block: [],
    "questions_digest": lambda blocks: QUESTIONS_DIGEST,
}


@pytest.mark.parametrize(
    ("form", "rule"), BLINDED_RULES, ids=[f"{form}-{rule}" for form, rule in BLINDED_RULES]
)
def test_each_checkpoint_rule_is_load_bearing(
    form: str, rule: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    expected = dict(PLANTED_CHECKPOINT_FORMS)[form]
    planted = plant_checkpoint(skeleton_text(), form)
    assert any(expected in problem for problem in all_problems(planted))
    monkeypatch.setitem(globals(), rule, _BLINDS[rule])
    assert not any(expected in problem for problem in all_problems(planted)), (form, rule)
    monkeypatch.undo()
    assert any(expected in problem for problem in all_problems(planted)), (form, rule)


def accepting_groups(text: str, row_id: str) -> list[str]:
    """The group of every `"Accept"` block covering `row_id`; a follow-up counts as its parent."""
    _status, blocks = parse_checkpoint(text)
    return [
        block["id"].split("-")[0]
        for block in blocks
        if block["selection"] == '"Accept"' and row_id in block["covers"]
    ]


def ruled_row_problems(
    rows, checkpoint_text_at, commit_facts, disposition_rows=None
) -> list[str]:
    """Why a checkpoint-routed row reads `ruled` without an Accept behind it.

    `rows` are parsed disposition rows. `checkpoint_text_at(commit)` returns the record's text at
    a commit; `commit_facts(commit)` returns whether the commit is an ancestor of HEAD and the
    paths it changed. A row passes when at least one commit named in its evidence is an ancestor
    of HEAD, changed only the checkpoint record, and holds that record sound, in the pinned
    wording, covering the routed groups (`disposition_rows`, by default the rows of the record on
    disk), with an `Accept` covering the row in a block of the group the row is routed to. A row
    still `NOT YET RULED` after an Accept is not reported here.
    """
    problems: list[str] = []
    every = disposition_rows
    for row in rows:
        row_id, state, route, evidence = row[0], row[2], row[3], row[4]
        if state != "ruled" or not route.startswith("checkpoint:"):
            continue
        commits = list(dict.fromkeys(_SHA40.findall(evidence)))
        if not commits:
            problems.append(f"{row_id}: ruled at a checkpoint with no commit in its evidence")
            continue
        if every is None:
            every = parse_record(disposition_text())["disp"]
        reasons: list[str] = []
        for commit in commits:
            why = _commit_problem(
                row_id, commit, checkpoint_text_at, commit_facts, route=route, every=every
            )
            if why is None:
                break
            reasons.append(why)
        else:
            problems.extend(reasons)
    return problems


def _commit_problem(
    row_id, commit, checkpoint_text_at, commit_facts, *, route, every
) -> str | None:
    unreadable = (ValueError, KeyError, reader.GitReadError)
    try:
        ancestor, changed = commit_facts(commit)
    except unreadable as exc:
        return f"{row_id}: commit {commit} cannot be read: {exc}"
    if not ancestor:
        return f"{row_id}: commit {commit} is not an ancestor of HEAD"
    if list(changed) != [CHECKPOINT_RELATIVE]:
        return f"{row_id}: commit {commit} changes more than the checkpoint record"
    try:
        text = checkpoint_text_at(commit)
        sound = checkpoint_problems(text) == []
        accepted = accepted_rows(text)
        pinned = pin_problems(text) == []
        grouped = group_problems(parse_checkpoint(text)[1], every) == []
        groups = accepting_groups(text, row_id)
    except unreadable as exc:
        return f"{row_id}: the record at {commit} cannot be read: {exc}"
    if not sound:
        return f"{row_id}: the record at {commit} has structural problems"
    if not pinned:
        return f"{row_id}: the record at {commit} differs from the pinned wording"
    if not grouped:
        return f"{row_id}: the record at {commit} does not cover the routed groups"
    if row_id not in accepted:
        return f"{row_id}: the record at {commit} holds no Accept covering the row"
    if groups and route.split(":", 1)[1] not in groups:
        return f"{row_id}: the Accept at {commit} is in a block of another group"
    return None


def disk_record_problems(commit: str, on_disk: bytes, blob_at=None) -> list[str]:
    """Why the record's bytes on disk are not, byte for byte, its blob at `commit`.

    For plan 39-11: a row may cite a commit whose record holds the answer while a later commit
    puts other bytes on disk. Nothing is normalised here, line endings included: `on_disk` is the
    raw file content. `blob_at(commit, path)` returns bytes; by default it is the builder's blob
    read. Since plan 39-11, `test_every_accepted_row_reads_ruled_and_every_ruled_row_was_accepted`
    applies this to the real record at the commit its ruled rows cite, so that test fails on a
    checkout that converts line endings.
    """
    read = rb.blob_bytes_at if blob_at is None else blob_at
    try:
        blob = read(commit, CHECKPOINT_RELATIVE)
    except (ValueError, KeyError, reader.GitReadError) as exc:
        return [f"the record's blob at {commit} cannot be read: {exc}"]
    if on_disk != blob:
        return [f"the record on disk differs from its blob at {commit}"]
    return []


def _real_checkpoint_text_at(commit: str) -> str:
    raw = rb.blob_bytes_at(commit, CHECKPOINT_RELATIVE)
    return raw.decode("utf-8").replace("\r\n", "\n")


def _real_commit_facts(commit: str) -> tuple[bool, list[str]]:
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    ancestor = reader.is_ancestor(commit, head, repository_root=REPO_ROOT)
    parents = reader.read_commit(commit, repository_root=REPO_ROOT)["parents"]
    if len(parents) != 1:
        return ancestor, [f"<{len(parents)} parents>"]
    changed = reader.diff_tree_blobs(parents[0], commit, repository_root=REPO_ROOT)
    return ancestor, sorted(changed)


def _ruled_row(row_id: str, evidence: str) -> tuple[str, ...]:
    return (row_id, "item", "ruled", "checkpoint:G1", evidence)


def test_a_checkpoint_bound_row_reads_ruled_only_after_an_accept() -> None:
    rows = parse_record(disposition_text())["disp"]
    assert ruled_row_problems(rows, _real_checkpoint_text_at, _real_commit_facts) == []

    base = skeleton_text()
    accepted = _ruled_copy(base, [("G1", '"Accept"', "none")])
    declined = _ruled_copy(base, [("G1", '"Not ruling now"', "none")])
    typed = _ruled_copy(base, [("G1", "Other", "typed")])
    texts = {"a" * 40: accepted, "b" * 40: declined, "c" * 40: base, "d" * 40: typed}

    def text_at(commit: str) -> str:
        return texts[commit]

    def facts(commit: str) -> tuple[bool, list[str]]:
        if commit == "e" * 40:
            return False, [CHECKPOINT_RELATIVE]
        if commit == "f" * 40:
            return True, [CHECKPOINT_RELATIVE, "tests/other.py"]
        return True, [CHECKPOINT_RELATIVE]

    texts["e" * 40] = accepted
    texts["f" * 40] = accepted
    good = [_ruled_row("TD33-05", f"the answer is in {'a' * 40}")]
    assert ruled_row_problems(good, text_at, facts) == []
    planted = {
        "no_commit": "no commit is named",
        "declined": f"answered at {'b' * 40}",
        "unasked": f"answered at {'c' * 40}",
        "typed_other": f"answered at {'d' * 40}",
        "not_an_ancestor": f"answered at {'e' * 40}",
        "changes_more": f"answered at {'f' * 40}",
    }
    for name, evidence in planted.items():
        problems = ruled_row_problems([_ruled_row("TD33-05", evidence)], text_at, facts)
        assert problems, name
    outside = [_ruled_row("TD34-01", f"the answer is in {'a' * 40}")]
    assert ruled_row_problems(outside, text_at, facts), "a row outside the accepted group passed"
    not_ruled = [("TD33-05", "item", "NOT YET RULED", "checkpoint:G1", "none")]
    assert ruled_row_problems(not_ruled, text_at, facts) == []


def test_the_ruled_row_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    declined = _ruled_copy(skeleton_text(), [("G1", '"Not ruling now"', "none")])
    rows = [_ruled_row("TD33-05", f"answered at {'b' * 40}")]

    def text_at(_commit: str) -> str:
        return declined

    def facts(_commit: str) -> tuple[bool, list[str]]:
        return True, [CHECKPOINT_RELATIVE]

    assert ruled_row_problems(rows, text_at, facts)
    monkeypatch.setitem(globals(), "accepted_rows", lambda text: set(G1_ROWS))
    assert ruled_row_problems(rows, text_at, facts) == []
    monkeypatch.undo()
    assert ruled_row_problems(rows, text_at, facts)


# ---------------------------------------------------------------------------------------------
# Review fixes (39-REVIEW.md, ids CR39-*). Every plant below is in-memory text.
# ---------------------------------------------------------------------------------------------

COMMIT_A: Final[str] = "a" * 40


def _only_the_record(_commit: str) -> tuple[bool, list[str]]:
    return True, [CHECKPOINT_RELATIVE]


def _block_rewritten(text: str, group: str, covers: str, question: str) -> str:
    """A copy of `text` whose named block covers other rows under another question."""
    lines = text.split("\n")
    start, end = _block_span(lines, group)
    for index in range(start, end):
        if lines[index].startswith("**Covers rows:**"):
            lines[index] = "**Covers rows:** " + covers
        elif lines[index].startswith("**Question:**"):
            lines[index] = "**Question:** " + question
    return "\n".join(lines)


def _problems_at(row: tuple[str, ...], text: str) -> list[str]:
    return ruled_row_problems([row], lambda _commit: text, _only_the_record)


def test_a_reworded_question_at_the_cited_commit_does_not_rule_a_row() -> None:
    # CR39-C1, first input: the question was reworded before it was answered.
    base = skeleton_text()
    row = _ruled_row("TD33-05", f"answered at {COMMIT_A}")
    assert _problems_at(row, _ruled_copy(base, [("G1", '"Accept"', "none")])) == []
    question = "Any objection to deferring TD33-04b, TD33-05 and TD33-06 to a later date?"
    reworded = _block_rewritten(base, "G1", ", ".join(G1_ROWS), question)
    reworded = _ruled_copy(reworded, [("G1", '"Accept"', "none")])
    assert checkpoint_problems(reworded) == []
    assert accepted_rows(reworded) == set(G1_ROWS)
    expected = f"TD33-05: the record at {COMMIT_A} differs from the pinned wording"
    assert _problems_at(row, reworded) == [expected]


def test_an_accept_in_another_groups_block_does_not_rule_a_row(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # CR39-C1, second input: G1 rewritten to cover rows of G3 and G7, which were never asked.
    base = skeleton_text()
    wrong = _block_rewritten(base, "G1", "TD35-03, TDMS-01b", "Fine with TD35-03 and TDMS-01b?")
    wrong = _ruled_copy(wrong, [("G1", '"Accept"', "none")])
    assert checkpoint_problems(wrong) == []
    assert accepted_rows(wrong) == {"TD35-03", "TDMS-01b"}
    rows = [
        ("TD35-03", "item", "ruled", "checkpoint:G3", f"answered at {COMMIT_A}"),
        ("TDMS-01b", "item", "ruled", "checkpoint:G7", f"answered at {COMMIT_A}"),
    ]

    def found() -> list[str]:
        return ruled_row_problems(rows, lambda _commit: wrong, _only_the_record)

    # Three limbs each refuse this input; each is shown by blinding the ones before it.
    assert found() == [
        f"{row[0]}: the record at {COMMIT_A} differs from the pinned wording" for row in rows
    ]
    monkeypatch.setitem(globals(), "pin_problems", lambda text: [])
    assert found() == [
        f"{row[0]}: the record at {COMMIT_A} does not cover the routed groups" for row in rows
    ]
    monkeypatch.setitem(globals(), "group_problems", lambda _blocks, _rows: [])
    assert found() == [
        f"{row[0]}: the Accept at {COMMIT_A} is in a block of another group" for row in rows
    ]
    monkeypatch.undo()
    assert found() == [
        f"{row[0]}: the record at {COMMIT_A} differs from the pinned wording" for row in rows
    ]


def test_a_row_is_ruled_only_by_an_accept_in_its_routed_group() -> None:
    # CR39-C1: the unreworded record, G1 accepted; a row routed elsewhere claims that Accept.
    accepted = _ruled_copy(skeleton_text(), [("G1", '"Accept"', "none")])
    assert accepting_groups(accepted, "TD33-05") == ["G1"]
    routed_here = ("TD33-05", "item", "ruled", "checkpoint:G1", f"answered at {COMMIT_A}")
    assert _problems_at(routed_here, accepted) == []
    routed_elsewhere = ("TD33-05", "item", "ruled", "checkpoint:G2", f"answered at {COMMIT_A}")
    expected = f"TD33-05: the Accept at {COMMIT_A} is in a block of another group"
    assert _problems_at(routed_elsewhere, accepted) == [expected]
    # The disposition rows the groups are judged against can be planted: a row routed to a
    # group whose block does not cover it makes the record at the commit fail the group check.
    moved = [
        row[:3] + ("checkpoint:G2",) + row[4:] if row[0] == "TD33-05" else row
        for row in parse_record(disposition_text())["disp"]
    ]
    problems = ruled_row_problems(
        [routed_elsewhere], lambda _commit: accepted, _only_the_record, disposition_rows=moved
    )
    assert problems == [f"TD33-05: the record at {COMMIT_A} does not cover the routed groups"]


def test_the_record_on_disk_must_equal_its_blob_at_the_cited_commit() -> None:
    # CR39-C1: for plan 39-11. Planted bytes only; the real record is not judged here.
    answered = _ruled_copy(skeleton_text(), [("G1", '"Accept"', "none")]).encode("utf-8")
    skeleton = skeleton_text().encode("utf-8")
    seen: list[tuple[str, str]] = []

    def blob_at(commit: str, path: str) -> bytes:
        seen.append((commit, path))
        return answered

    assert disk_record_problems(COMMIT_A, answered, blob_at) == []
    assert seen == [(COMMIT_A, CHECKPOINT_RELATIVE)]
    differs = f"the record on disk differs from its blob at {COMMIT_A}"
    # A later commit restored the skeleton on disk while the rows still cite the answer.
    assert disk_record_problems(COMMIT_A, skeleton, blob_at) == [differs]
    one_byte = answered.replace(b"Accept", b"accept", 1)
    assert one_byte != answered
    assert disk_record_problems(COMMIT_A, one_byte, blob_at) == [differs]
    # Nothing is normalised: the same text under CRLF is not the blob.
    crlf = answered.replace(b"\n", b"\r\n")
    assert disk_record_problems(COMMIT_A, crlf, blob_at) == [differs]
    assert disk_record_problems(COMMIT_A, answered + b"\n", blob_at) == [differs]

    def unreadable(commit: str, path: str) -> bytes:
        raise KeyError(path)

    problems = disk_record_problems(COMMIT_A, answered, unreadable)
    assert len(problems) == 1
    assert problems[0].startswith(f"the record's blob at {COMMIT_A} cannot be read: ")


def test_a_follow_up_accepts_nothing_behind_a_parent_that_was_not_answered_other() -> None:
    # CR39-C2, first input: one follow-up with "Accept" under G3, which was never asked.
    base = skeleton_text()
    planted = _accepted_follow_up(base, "G3", ["TD35-03"])
    status, blocks = parse_checkpoint(planted)
    assert status == "NOT PERFORMED"
    assert derived_status(blocks) == "PARTLY PERFORMED"
    assert accepted_rows(planted) == {"TD35-03"}
    assert all_problems(planted) == [
        "status NOT PERFORMED differs from the derived PARTLY PERFORMED",
        "G3-F1: the follow-up's parent was never asked",
    ]
    row = ("TD35-03", "item", "ruled", "checkpoint:G3", f"answered at {COMMIT_A}")
    structural = f"TD35-03: the record at {COMMIT_A} has structural problems"
    assert _problems_at(row, planted) == [structural]
    # With the status line moved to match, the parent rule alone still refuses it.
    assert all_problems(rederived(planted)) == ["G3-F1: the follow-up's parent was never asked"]
    assert _problems_at(row, rederived(planted)) == [structural]

    # Second input: one such follow-up per group, covering all 29 routed rows.
    routed = routed_groups(parse_record(disposition_text())["disp"])
    every = base
    for group, ids in routed.items():
        every += follow_up_text(group, 1, ids)
        every = with_answer(every, f"{group}-F1", '"Accept"', "none", ASKED_ON)
    assert parse_checkpoint(every)[0] == "NOT PERFORMED"
    assert len(accepted_rows(every)) == 29
    problems = all_problems(every)
    assert "status NOT PERFORMED differs from the derived PARTLY PERFORMED" in problems
    for group in routed:
        assert f"{group}-F1: the follow-up's parent was never asked" in problems

    # A parent answered with a label has no follow-up either.
    for selection in ('"Accept"', '"Not ruling now"'):
        labelled = with_answer(base, "G3", selection, "none", ASKED_ON)
        labelled = rederived(_accepted_follow_up(labelled, "G3", ["TD35-03"]))
        assert all_problems(labelled) == [
            "G3-F1: the follow-up's parent was not answered Other"
        ], selection

    # The one valid shape: the parent was answered Other, then the rest was asked again.
    other = with_answer(base, "G3", "Other", "take TD35-01b out", ASKED_ON)
    valid = rederived(_accepted_follow_up(other, "G3", ["TD35-03", "TD36-02"]))
    assert parse_checkpoint(valid)[0] == "PARTLY PERFORMED"
    assert all_problems(valid) == []
    assert accepted_rows(valid) == {"TD35-03", "TD36-02"}
    assert accepting_groups(valid, "TD35-03") == ["G3"]
    assert _problems_at(row, valid) == []
    pulled = ("TD35-01b", "item", "ruled", "checkpoint:G3", f"answered at {COMMIT_A}")
    assert _problems_at(pulled, valid) == [
        f"TD35-01b: the record at {COMMIT_A} holds no Accept covering the row"
    ]
    # An unanswered follow-up behind an unasked parent is refused as well.
    unanswered = base + follow_up_text("G3", 1, ["TD35-03"])
    assert all_problems(unanswered) == ["G3-F1: the follow-up's parent was never asked"]


@pytest.mark.parametrize("counted", [False, True], ids=["as_reviewed", "counted_tail"])
def test_typed_text_cannot_close_its_fence_and_forge_an_accept(counted: bool) -> None:
    # CR39-C3: the reviewer's input, typed under Other for G1.
    base = skeleton_text()
    note = forged_note(counted)
    assert f"\n{FENCE}\n" in note and '"Accept"' in note and "## G1-F1 -- follow-up" in note
    ruled = record_answer(base, "G1", ASKED_ON, typed=note)
    assert all_problems(ruled) == []
    _status, blocks = parse_checkpoint(ruled)
    assert [block["id"] for block in blocks] == PRIMARY_IDS
    assert blocks[0]["selection"] == "Other"
    assert blocks[0]["fence"] == note
    assert blocks[0]["notes"] == f"{len(note.splitlines())} lines" == "34 lines"
    assert accepted_rows(ruled) == set()
    assert accepting_groups(ruled, "TD33-05") == []
    row = _ruled_row("TD33-05", f"answered at {COMMIT_A}")
    assert _problems_at(row, ruled) == [
        f"TD33-05: the record at {COMMIT_A} holds no Accept covering the row"
    ]
    # The same text under the earlier, uncounted fence is what forged the blocks; that form
    # no longer parses at all.
    old = _uncounted_copy(base, note)
    refused = "the record does not parse: line 32: a fenced note without a stated line count"
    assert refused in all_problems(old)
    with pytest.raises(ValueError, match="without a stated line count"):
        accepted_rows(old)


MISCOUNTS: Final[tuple[tuple[str, str, str], ...]] = (
    ("understated", "1 lines", "is not closed by a line of four backticks after its 1 stated"),
    ("overstated", "4 lines", "is not closed by a line of four backticks after its 4 stated"),
    ("past_the_end", "9000 lines", "after its 9000 stated lines"),
    ("zero", "0 lines", "a fenced note without a stated line count"),
    ("leading_zero", "03 lines", "a fenced note without a stated line count"),
    ("no_unit", "3", "a fenced note without a stated line count"),
    ("absent", "", "a fenced note without a stated line count"),
)


@pytest.mark.parametrize(
    ("form", "count", "expected"), MISCOUNTS, ids=[form for form, _count, _why in MISCOUNTS]
)
def test_a_note_whose_stated_line_count_is_wrong_is_refused(
    form: str, count: str, expected: str
) -> None:
    # CR39-C3: the count is the only thing that bounds a note, so a wrong one never parses.
    note = "one\ntwo\nthree"
    good = _ruled_copy_unsafe(skeleton_text(), note)
    assert all_problems(good) == []
    line = f"{NOTES_LABEL} 3 lines"
    assert good.count(line) == 1
    planted = good.replace(line, f"{NOTES_LABEL} {count}".rstrip(), 1)
    assert planted != good
    problems = all_problems(planted)
    assert any(expected in problem for problem in problems), (form, problems)
    assert all(problem.startswith("the record does not parse") for problem in problems)


def test_the_renderer_refuses_what_it_cannot_store_and_never_overwrites() -> None:
    # CR39-C3: `record_answer` is the one writer of an answered block; every refusal is named.
    on_disk = CHECKPOINT_PATH.read_bytes()
    base = skeleton_text()
    refusals = (
        ({}, "exactly one of label and typed"),
        ({"label": "Accept", "typed": "x"}, "exactly one of label and typed"),
        ({"label": "Maybe"}, "is not an offered label"),
        ({"label": '"Accept"'}, "is not an offered label"),
        ({"label": "Other"}, "is not an offered label"),
        ({"typed": "a\rb"}, "CR byte cannot be stored"),
    )
    for kwargs, expected in refusals:
        with pytest.raises(ValueError, match=expected):
            record_answer(base, "G1", ASKED_ON, **kwargs)
    with pytest.raises(ValueError, match="is not a YYYY-MM-DD date"):
        record_answer(base, "G1", "12 October 2026", label="Accept")
    with pytest.raises(ValueError, match="0 blocks are headed G9"):
        record_answer(base, "G9", ASKED_ON, label="Accept")
    with pytest.raises(ValueError, match="0 blocks are headed G1-F1"):
        record_answer(base, "G1-F1", ASKED_ON, label="Accept")
    for label in OFFERED_LABELS:
        once = record_answer(base, "G1", ASKED_ON, label=label)
        block = parse_checkpoint(once)[1][0]
        assert (block["selection"], block["notes"], block["fence"]) == (f'"{label}"', "none", None)
        assert parse_checkpoint(once)[0] == "PARTLY PERFORMED"
        assert all_problems(once) == []
        for again in ({"label": "Not ruling now"}, {"typed": "changed my mind"}):
            with pytest.raises(ValueError, match="block G1 already holds an answer"):
                record_answer(once, "G1", ASKED_ON, **again)
    everything = base
    for group in PRIMARY_IDS:
        everything = record_answer(everything, group, ASKED_ON, typed=f"text for {group}")
    assert parse_checkpoint(everything)[0] == "PERFORMED"
    assert all_problems(everything) == []
    assert [b["fence"] for b in parse_checkpoint(everything)[1]] == [
        f"text for {group}" for group in PRIMARY_IDS
    ]
    assert accepted_rows(everything) == set()
    # Nothing here touched the file: its bytes are what they were when the test started.
    assert CHECKPOINT_PATH.read_bytes() == on_disk
    assert parse_checkpoint(base)[0] == "NOT PERFORMED"


def test_a_follow_up_is_added_and_answered_only_behind_an_other() -> None:
    # CR39-C2 and CR39-C3 together, through the two helpers the orchestrator calls.
    base = skeleton_text()
    question = "Do you accept TD33-05 and TD33-06?"
    for label in OFFERED_LABELS:
        labelled = record_answer(base, "G1", ASKED_ON, label=label)
        with pytest.raises(ValueError, match="the follow-up's parent was not answered Other"):
            add_follow_up(labelled, "G1", ["TD33-05", "TD33-06"], question)
    with pytest.raises(ValueError, match="the follow-up's parent was never asked"):
        add_follow_up(base, "G1", ["TD33-05", "TD33-06"], question)
    other = record_answer(base, "G1", ASKED_ON, typed="take TD33-04b out\n## G1-F1 -- follow-up")
    with pytest.raises(ValueError, match="covers a row outside its parent"):
        add_follow_up(other, "G1", ["TD34-01"], "Do you accept TD34-01?")
    with pytest.raises(ValueError, match="differ from the ids named in the question"):
        add_follow_up(other, "G1", ["TD33-05", "TD33-06"], "Do you accept TD33-05?")
    grown = add_follow_up(other, "G1", ["TD33-05", "TD33-06"], question)
    assert [b["id"] for b in parse_checkpoint(grown)[1]] == [*PRIMARY_IDS, "G1-F1"]
    assert accepted_rows(grown) == set()
    answered = record_answer(grown, "G1-F1", ASKED_ON, label="Accept")
    assert all_problems(answered) == []
    assert accepted_rows(answered) == {"TD33-05", "TD33-06"}
    assert parse_checkpoint(answered)[1][0]["fence"] == "take TD33-04b out\n## G1-F1 -- follow-up"
    second = add_follow_up(answered, "G1", ["TD33-05"], "Do you accept TD33-05?")
    assert parse_checkpoint(second)[1][-1]["id"] == "G1-F2"


# CR39-W1: one limb per leg. Each row is (planted form, function, the one condition of that
# function that reports the form, what the condition is replaced with). The earlier legs of
# `test_each_checkpoint_rule_is_load_bearing` replace a whole function and stay as they are.
LIMB_LEGS: Final[tuple[tuple[str, str, str, str], ...]] = (
    ("selection_not_an_offered_label", "block_problems", "selection not in SELECTIONS", "False"),
    (
        "accept_with_notes",
        "block_problems",
        'block["notes"] != "none" or block["fence"] is not None',
        "False",
    ),
    (
        "other_without_a_fenced_note",
        "block_problems",
        'block["fence"] is None or block["notes"] != note_count(block["fence"])',
        "False",
    ),
    ("half_filled_block", "block_problems", "if any(unruled):", "if False:"),
    ("question_reworded", "pin_problems", "questions_digest(blocks) != QUESTIONS_DIGEST", "False"),
    (
        "status_says_performed_with_no_answer",
        "checkpoint_problems",
        "status != derived_status(blocks)",
        "False",
    ),
    ("options_reordered", "checkpoint_problems", 'block["options"] != OPTIONS_LINE', "False"),
    (
        "covers_rows_missing_an_id",
        "checkpoint_problems",
        'sorted(covers) != sorted(question_ids(block["question"]))',
        "False",
    ),
    (
        "follow_up_covering_a_row_outside_its_parent",
        "checkpoint_problems",
        'not set(covers) <= set(parent["covers"])',
        "False",
    ),
    ("duplicate_group_heading", "checkpoint_problems", "count > 1", "False"),
    (
        "follow_up_under_a_parent_never_asked",
        "checkpoint_problems",
        'parent["asked"] == NOT_YET_ASKED',
        "False",
    ),
    (
        "follow_up_under_a_parent_not_answered_other",
        "checkpoint_problems",
        'parent["selection"] != "Other"',
        "False",
    ),
    (
        "answered_follow_up_status_kept",
        "derived_status",
        "any(_holds_an_answer(block) for block in blocks)",
        "False",
    ),
    (
        "sentence_added_to_the_preamble",
        "pin_problems",
        "preamble_digest(text) != PREAMBLE_DIGEST",
        "False",
    ),
    (
        "recommendation_in_a_follow_up",
        "pin_problems",
        'word in block["question"].lower()',
        "False",
    ),
)


def _blinded(function: str, limb: str, blind: str):
    """`function` of this module rebuilt from its source with exactly one condition replaced."""
    source = inspect.getsource(globals()[function])
    assert source.count(limb) == 1, (function, limb, source.count(limb))
    namespace = dict(globals())
    exec(source.replace(limb, blind), namespace)  # noqa: S102
    return namespace[function]


@pytest.mark.parametrize(
    ("form", "function", "limb", "blind"), LIMB_LEGS, ids=[leg[0] for leg in LIMB_LEGS]
)
def test_each_checkpoint_limb_is_load_bearing(
    form: str, function: str, limb: str, blind: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    expected = dict(PLANTED_CHECKPOINT_FORMS)[form]
    planted = plant_checkpoint(skeleton_text(), form)

    def reported() -> bool:
        return any(expected in problem for problem in all_problems(planted))

    assert reported(), form
    monkeypatch.setitem(globals(), function, _blinded(function, limb, blind))
    assert not reported(), (form, function, limb)
    monkeypatch.undo()
    assert reported(), form


def test_the_text_before_the_first_block_is_pinned() -> None:
    # CR39-W2
    base = skeleton_text()
    assert preamble_digest(base) == PREAMBLE_DIGEST
    assert preamble_digest(checkpoint_text()) == PREAMBLE_DIGEST
    message = "the text before the first block differs from its pinned digest"
    planted = plant_checkpoint(base, "sentence_added_to_the_preamble")
    assert PLANTED_SENTENCE in planted
    assert checkpoint_problems(planted) == []
    assert all_problems(planted) == [message]
    lines = base.split("\n")
    first = next(i for i, line in enumerate(lines) if line.startswith("## "))
    assert first == 18
    edits = {
        "word_changed": base.replace("**Never auto-approvable.**", "**Auto-approvable.**", 1),
        "paragraph_removed": "\n".join(lines[:16] + lines[first:]),
        "title_changed": base.replace("# Phase 39 -- Debt", "# Phase 39 -- Accepted Debt", 1),
        "line_appended_before_g1": "\n".join(lines[:first] + ["All accepted.", ""] + lines[first:]),
    }
    for name, edited in edits.items():
        assert edited != base, name
        assert all_problems(edited) == [message], name
    # The pin does not move when the developer rules: the status line and the blocks are outside.
    ruled = record_answer(base, "G1", ASKED_ON, label="Accept")
    assert parse_checkpoint(ruled)[0] == "PARTLY PERFORMED"
    assert preamble_digest(ruled) == PREAMBLE_DIGEST
    other = record_answer(base, "G1", ASKED_ON, typed="x")
    grown = add_follow_up(other, "G1", ["TD33-05"], "TD33-05?")
    assert preamble_digest(grown) == PREAMBLE_DIGEST
    # And it is part of what a cited commit is held to (CR39-C1).
    row = _ruled_row("TD33-05", f"answered at {COMMIT_A}")
    answered = record_answer(planted, "G1", ASKED_ON, label="Accept")
    assert _problems_at(row, answered) == [
        f"TD33-05: the record at {COMMIT_A} differs from the pinned wording"
    ]


@pytest.mark.parametrize("word", STEERING_WORDS)
def test_a_follow_up_question_that_steers_is_reported(word: str) -> None:
    # CR39-W3: the reviewer's input was "(Suggested: Accept)"; each listed word has its message.
    base = skeleton_text()
    plain = steering_follow_up(base, "Do you accept TD33-05?")
    assert all_problems(plain) == []
    phrases = {
        "recommend": "Do you accept TD33-05? (Recommended: Accept)",
        "suggest": "Do you accept TD33-05? (Suggested: Accept)",
        "prefer": "Do you accept TD33-05? Accept is preferred.",
        "default": "Do you accept TD33-05? Accept is the default.",
    }
    assert set(phrases) == set(STEERING_WORDS)
    planted = steering_follow_up(base, phrases[word])
    assert checkpoint_problems(planted) == []
    problems = all_problems(planted)
    assert f"G1-F1: the follow-up question steers ({word})" in problems
    assert all("G1-F1: the" in problem for problem in problems), problems
    other = record_answer(base, "G1", ASKED_ON, typed="take the others out")
    with pytest.raises(ValueError, match="the follow-up question steers"):
        add_follow_up(other, "G1", ["TD33-05"], phrases[word])
    # The word list reads follow-ups only: the seven pinned questions are held by their digest.
    assert not any("steers" in problem for problem in pin_problems(base))


def test_the_unruled_form_is_the_skeleton_whatever_was_answered() -> None:
    # The planted cases above start from `skeleton_text()`, so they hold over a ruled record.
    # While nothing is ruled the skeleton is the record itself, byte for byte.
    real = checkpoint_text()
    skeleton = skeleton_text()
    status, blocks = parse_checkpoint(real)
    if status == "NOT PERFORMED" and len(blocks) == len(HEADERS):
        assert skeleton == real
    # CR39R2-I4: this leg does not go quiet once the record is ruled.
    assert skeleton_problems(real) == []
    assert hashlib.sha256(skeleton.encode("utf-8")).hexdigest() == SKELETON_SHA256
    assert all_problems(skeleton) == []
    assert parse_checkpoint(skeleton)[0] == "NOT PERFORMED"
    assert [block["id"] for block in parse_checkpoint(skeleton)[1]] == PRIMARY_IDS
    assert all(_unruled(block) for block in parse_checkpoint(skeleton)[1])
    assert questions_digest(parse_checkpoint(skeleton)[1]) == QUESTIONS_DIGEST
    assert preamble_digest(skeleton) == PREAMBLE_DIGEST
    assert unruled_form(skeleton) == skeleton
    # Every answered shape goes back to the same skeleton.
    answered = skeleton
    for group in PRIMARY_IDS[:3]:
        answered = record_answer(answered, group, ASKED_ON, label="Accept")
    answered = record_answer(answered, "G4", ASKED_ON, typed=forged_note(counted=True))
    answered = record_answer(answered, "G5", ASKED_ON, typed="## G6 -- Decisions\n````\nx")
    answered = add_follow_up(answered, "G4", ["TD35-02"], "Do you accept TD35-02?")
    answered = record_answer(answered, "G4-F1", ASKED_ON, label="Not ruling now")
    assert parse_checkpoint(answered)[0] == "PARTLY PERFORMED"
    assert unruled_form(answered) == skeleton
    everything = skeleton
    for group in PRIMARY_IDS:
        everything = record_answer(everything, group, ASKED_ON, label="Accept")
    assert unruled_form(everything) == skeleton
    # It is a copy in memory: the answered text it was made from is unchanged.
    assert parse_checkpoint(everything)[0] == "PERFORMED"


def answer_patterns(skeleton: str) -> dict[str, str]:
    """Five answered forms of the record, built in memory through the two renderers only."""
    accepted = declined = typed = part = skeleton
    for group in PRIMARY_IDS:
        accepted = record_answer(accepted, group, ASKED_ON, label="Accept")
        declined = record_answer(declined, group, ASKED_ON, label="Not ruling now")
        typed = record_answer(typed, group, ASKED_ON, typed=f"typed for {group}\n\n")
    for group in PRIMARY_IDS[:4]:
        part = record_answer(part, group, ASKED_ON, label="Accept")
    mixed = record_answer(skeleton, "G1", ASKED_ON, typed=forged_note(counted=True))
    mixed = add_follow_up(mixed, "G1", ["TD33-05", "TD33-06"], "Do you accept TD33-05, TD33-06?")
    mixed = record_answer(mixed, "G1-F1", ASKED_ON, label="Accept")
    mixed = record_answer(mixed, "G2", ASKED_ON, label="Accept")
    mixed = record_answer(mixed, "G3", ASKED_ON, label="Not ruling now")
    mixed = record_answer(mixed, "G4", ASKED_ON, typed="## G5 -- Test checks\n````\n")
    return {
        "all_accept": accepted,
        "all_not_ruling_now": declined,
        "first_four_only": part,
        "mixed_with_other_and_follow_up": mixed,
        "all_other": typed,
    }


def test_the_skeleton_is_pinned_before_and_after_any_answer() -> None:
    # CR39R2-I4
    skeleton = skeleton_text()
    message = "the unruled form of the record differs from the pinned skeleton"
    assert skeleton_problems(checkpoint_text()) == []
    assert skeleton_problems(skeleton) == []
    patterns = answer_patterns(skeleton)
    assert len(patterns) == 5
    for name, answered in patterns.items():
        assert answered != skeleton, name
        assert all_problems(answered) == [], name
        assert skeleton_problems(answered) == [], name
    mixed = patterns["mixed_with_other_and_follow_up"]
    assert [b["id"] for b in parse_checkpoint(mixed)[1]] == [*PRIMARY_IDS, "G1-F1"]
    assert accepted_rows(mixed) == {"TD33-05", "TD33-06", *parse_checkpoint(mixed)[1][1]["covers"]}

    def edits(text: str) -> dict[str, str]:
        lines = text.split("\n")
        start, end = _block_span(lines, "G2")
        return {
            "question_reworded": _replace_in_block(text, "G1", "carried items", "items"),
            "blank_line_before_each_question_removed": text.replace(
                "\n\n**Question:** G", "\n**Question:** G"
            ),
            "trailing_blank_lines": text + "\n\n",
            "block_duplicated": "\n".join(lines[:end] + lines[start:end] + lines[end:]),
            "covers_changed": _replace_in_block(text, "G1", ", TD33-06", ""),
            "preamble_line_added": text.replace("\n## G1 -- S", "\nA line.\n\n## G1 -- S", 1),
        }

    # Each edit is reported on the unruled record and on every answered form of it.
    for base_name, base in {"unruled": skeleton, **patterns}.items():
        for name, edited in edits(base).items():
            assert edited != base, (base_name, name)
            if (base_name, name) == ("mixed_with_other_and_follow_up", "trailing_blank_lines"):
                # Here the blank lines follow a follow-up block, and are left out with it.
                assert skeleton_problems(edited) == [], (base_name, name)
                continue
            assert skeleton_problems(edited) == [message], (base_name, name)
    # The two layout edits pass every earlier check of the real text; only this pin sees them.
    layout = edits(skeleton)
    for name in ("blank_line_before_each_question_removed", "trailing_blank_lines"):
        assert all_problems(layout[name]) == [], name
    # What `unruled_form` takes out is not judged here, and is judged where the real text is
    # read: a follow-up block is left out of the skeleton whatever it holds, and a heading
    # that is not a group block makes the record fail to parse.
    forged = skeleton + follow_up_text("G3", 1, ["TD35-03"])
    assert skeleton_problems(forged) == []
    assert all_problems(forged) == ["G3-F1: the follow-up's parent was never asked"]
    stray = skeleton + "\n## Notes\n\nfree text\n"
    assert skeleton_problems(stray) == []
    assert checkpoint_problems(stray) == [
        "the record does not parse: line 124: the heading does not parse"
    ]
    assert skeleton_problems("no block at all\n") == ["the record has no unruled form: IndexError"]


def test_every_planted_checkpoint_form_has_a_one_limb_leg() -> None:
    assert {leg[0] for leg in LIMB_LEGS} == {form for form, _ in PLANTED_CHECKPOINT_FORMS}
    assert len({(leg[1], leg[2]) for leg in LIMB_LEGS}) == len(LIMB_LEGS)


# ---------------------------------------------------------------------------------------------
# Plan 39-11: the disposition rows after the checkpoint, judged against the committed record.
# Every plant below is in-memory data; nothing on disk is changed.
# ---------------------------------------------------------------------------------------------

CARRIED_HEADING: Final[str] = "## Carried forward (NOT YET RULED)"
COMMIT_B: Final[str] = "b" * 40
_CARRIED_ITEM: Final = re.compile(
    r"^- ((?:TD3[3-8]|TDMS)-\d\d[a-z]?): route (checkpoint:G[1-7]|close-run)\b"
)
_TALLY: Final = re.compile(
    r"^Tally after plan (39-\d\d): (\d+) closed, (\d+) ruled, (\d+) NOT YET RULED "
    r"\((\d+) routed to a checkpoint group, (\d+) to the close run\)\."
)


def carried_forward(text: str) -> tuple[list[tuple[str, str]], list[str], list[str]]:
    """The (id, route) list items, `Tally after plan` lines and defects of the final section."""
    lines = text.split("\n")
    at = [number for number, line in enumerate(lines) if line.rstrip() == CARRIED_HEADING]
    if len(at) != 1:
        return [], [], [f"the heading {CARRIED_HEADING!r} appears {len(at)} times, expected 1"]
    items: list[tuple[str, str]] = []
    tallies: list[str] = []
    problems: list[str] = []
    for line in lines[at[0] + 1 :]:
        if line.startswith("## "):
            problems.append("the carried-forward section is not the final section")
        elif line.startswith("- "):
            found = _CARRIED_ITEM.match(line)
            if found:
                items.append((found.group(1), found.group(2)))
            else:
                problems.append(f"a list item of the carried-forward section is unreadable: {line}")
        elif line.startswith("Tally after plan"):
            tallies.append(line)
    return items, tallies, problems


def tally_problems(rows, tallies: list[str]) -> list[str]:
    """Why the LATEST `Tally after plan` line does not state the counted states of `rows`."""
    if not tallies:
        return ["the carried-forward section has no tally line"]
    found = _TALLY.match(tallies[-1])
    if not found:
        return [f"the latest tally line does not parse: {tallies[-1]}"]
    states = [row[2] for row in rows]
    open_rows = [row for row in rows if row[2] == "NOT YET RULED"]
    counted = (
        states.count("closed"),
        states.count("ruled"),
        len(open_rows),
        sum(1 for row in open_rows if row[3].startswith("checkpoint:")),
        sum(1 for row in open_rows if row[3] == "close-run"),
    )
    stated = tuple(int(found.group(number)) for number in range(2, 7))
    if stated != counted:
        return [f"the latest tally line (plan {found.group(1)}) states {stated}, counted {counted}"]
    return []


# CR39R4-W2: the carried-forward section is generated, so every line of it is one of a few
# forms. The two prose lines are pinned by the sha256 of their bytes as committed by plan 39-11
# (measured by script, lines 227 and 239 of the record); plan 39-12 leaves both unedited.
CARRIED_PROSE_SHA256: Final[frozenset[str]] = frozenset(
    {
        "1014f46806815c8ff109a724567625e2afd4172ec925679854b3fd2839561780",
        "07f887348a7593c09a28a535d17b18033333363ac9beb86fe177e69a87e27cbd",
    }
)
_TALLY_TAILS: Final[tuple[str, ...]] = (
    "",
    " The tally in the preamble is the plan 39-07 figure and is not edited.",
)
_ROW_ID: Final[str] = r"(?:TD3[3-8]|TDMS)-\d\d[a-z]?"
_ITEM_CLOSE_RUN: Final = re.compile(rf"^- {_ROW_ID}: route close-run; open until plan 39-12\.$")
_ITEM_CHECKPOINT: Final = re.compile(
    rf"^- {_ROW_ID}: route checkpoint:(G[1-7]); "
    r'the record at ([0-9a-f]{40}) holds ("[^"]+") for block (G[1-7])\.$'
)
_ANY_HEADING: Final = re.compile(r"^#{1,6}(?:\s|$)")
_OTHER_LIST: Final = re.compile(r"^\s*(?:[-*+]|\d+[.)])(?:\s|$)")


def _carried_line_problem(line: str, checkpoint_text_at) -> str | None:
    """Why one line under the carried-forward heading is not a generated form, or `None`."""
    if line == "" or "<!--" in line or "-->" in line or line.strip().startswith(("```", "~~~")):
        return None  # blank, or reported once for the whole record by the caller
    if not line.strip():
        return "a line of white space only"
    if _ANY_HEADING.match(line):
        return "a heading after the carried-forward heading"
    if hashlib.sha256(line.encode("utf-8")).hexdigest() in CARRIED_PROSE_SHA256:
        return None
    if line.startswith("- "):
        if _ITEM_CLOSE_RUN.match(line):
            return None
        found = _ITEM_CHECKPOINT.match(line)
        if not found or found.group(1) != found.group(4):
            return "a list item that is not in a generated form"
        if checkpoint_text_at is not None:
            _status, blocks = parse_checkpoint(checkpoint_text_at(found.group(2)))
            held = [b["selection"] for b in blocks if b["id"] == found.group(4)]
            if held != [found.group(3)]:
                return "a list item whose quoted label is not the record's for its block"
        return None
    if line.startswith("Tally after plan"):
        found = _TALLY.match(line)
        if not found:
            return "a tally line that does not parse"
        if line[found.end() :] not in _TALLY_TAILS:
            return "a tally line with text after its closing form"
        return None
    if _OTHER_LIST.match(line):
        return "another list marker or an indented list item"
    if "tally" in line.lower():
        return "a tally that is not a `Tally after plan` line at column one"
    return "a line that is none of the generated forms"


def carried_section_problems(text: str, checkpoint_text_at=None) -> list[str]:
    """One message per line that would render other than what `carried_forward` reads.

    From the record's first `## ` heading to its end no line holds an HTML comment marker or
    opens a code fence, so nothing can hide the section or a part of it. Under the section's
    heading every line is blank, one of the two pinned prose lines, a generated list item, or a
    `Tally after plan` line that ends at its closing form or with the one pinned sentence after
    it. When `checkpoint_text_at(commit)` is given, a checkpoint item's quoted label must be
    the selection the record at its commit holds for its block.
    """
    problems: list[str] = []
    lines = text.split("\n")
    first = next((i for i, line in enumerate(lines) if line.startswith("## ")), len(lines))
    for number, line in enumerate(lines[first:], start=first + 1):
        if "<!--" in line or "-->" in line:
            problems.append(f"line {number}: an HTML comment marker")
        elif line.strip().startswith(("```", "~~~")):
            problems.append(f"line {number}: a code fence")
    at = [number for number, line in enumerate(lines) if line.rstrip() == CARRIED_HEADING]
    if len(at) != 1:
        problems.append(f"the heading {CARRIED_HEADING!r} appears {len(at)} times, expected 1")
        return problems
    for number, line in enumerate(lines[at[0] + 1 :], start=at[0] + 2):
        why = _carried_line_problem(line, checkpoint_text_at)
        if why:
            problems.append(f"line {number}: {why}")
    return problems


def consistency_problems(
    disposition_rows,
    carried_ids,
    checkpoint_text,
    checkpoint_text_at,
    commit_facts,
    on_disk=None,
    blob_at=None,
) -> list[str]:
    """Where the disposition rows and the carried-forward list disagree with the checkpoint record.

    A checkpoint-routed row reads `ruled` exactly when `checkpoint_text` accepts it; every `ruled`
    one passes `ruled_row_problems` and cites one and the same commit; when `on_disk` is given,
    those bytes equal the record's blob at that commit; and `carried_ids` are exactly the rows
    that read NOT YET RULED, the open close-run rows included.
    """
    problems: list[str] = []
    accepted = accepted_rows(checkpoint_text)
    cited: list[tuple[str, list[str]]] = []
    for row in disposition_rows:
        row_id, state, route, evidence = row[0], row[2], row[3], row[4]
        if not route.startswith("checkpoint:"):
            continue
        if state == "ruled" and row_id not in accepted:
            problems.append(f"{row_id}: reads ruled but the record holds no Accept covering it")
        if state == "NOT YET RULED" and row_id in accepted:
            problems.append(f"{row_id}: the record accepts it but it reads NOT YET RULED")
        if state == "ruled":
            cited.append((row_id, list(dict.fromkeys(_SHA40.findall(evidence)))))
    problems.extend(
        ruled_row_problems(
            disposition_rows, checkpoint_text_at, commit_facts, disposition_rows=disposition_rows
        )
    )
    cited = [(row_id, commits) for row_id, commits in cited if commits]
    for row_id, commits in cited:
        if commits != cited[0][1]:
            problems.append(
                f"{row_id}: cites {', '.join(commits)} where {cited[0][0]} cites "
                f"{', '.join(cited[0][1])}"
            )
    if cited and on_disk is not None:
        problems.extend(disk_record_problems(cited[0][1][0], on_disk, blob_at))
    open_ids = [row[0] for row in disposition_rows if row[2] == "NOT YET RULED"]
    listed = collections.Counter(carried_ids)
    for row_id in open_ids:
        if row_id not in listed:
            problems.append(
                f"{row_id}: reads NOT YET RULED but is missing from the carried-forward list"
            )
    for row_id, count in sorted(listed.items()):
        if row_id not in open_ids:
            problems.append(
                f"{row_id}: is in the carried-forward list but does not read NOT YET RULED"
            )
        elif count > 1:
            problems.append(f"{row_id}: is listed {count} times in the carried-forward list")
    return problems


def _routed_block(text: str, row_id: str, group: str) -> dict:
    """The block of `group` that answers for `row_id`: an accepting follow-up, else the group."""
    _status, blocks = parse_checkpoint(text)
    mine = [b for b in blocks if b["id"] == group or b["id"].startswith(group + "-F")]
    for block in mine:
        if block["selection"] == '"Accept"' and row_id in block["covers"]:
            return block
    return next(block for block in mine if block["id"] == group)


def evidence_sentence(row_id: str, state: str, route: str, commit: str, text_at) -> list[str]:
    """The four parts, in order, of the sentence a checkpoint-routed row's Evidence ends with.

    Built from the record's text at `commit` (CR39R4-W1): what the row reads after the
    checkpoint, the record's path at the commit, the block that answers for the row, and that
    block's selection line as the record holds it. Joined by single spaces they are the sentence.
    """
    group = route.split(":", 1)[1]
    block = _routed_block(text_at(commit), row_id, group)
    lead = "ruled" if state == "ruled" else "still NOT YET RULED"
    return [
        f"After the checkpoint: {lead}.",
        f"Source: `{CHECKPOINT_RELATIVE}` at {commit},",
        f"block {block['id']},",
        f"line `**Option selected (verbatim):** {block['selection']}`.",
    ]


_SENTENCE_PARTS: Final[tuple[str, ...]] = (
    "states something other than what the row reads after the checkpoint",
    "does not name the record's path at the cited commit",
    "does not name the block that answers for the row",
    "does not quote that block's selection line as the record holds it",
)


def evidence_problems(rows, checkpoint_text_at) -> list[str]:
    """Why a checkpoint-routed row's Evidence does not end with its generated sentence.

    Every such row, ruled or still open, cites exactly one commit, the same one for all of
    them, and its Evidence ends with exactly `evidence_sentence` for that row. The wording
    before the sentence is not read.
    """
    problems: list[str] = []
    first: tuple[str, str] | None = None
    texts: dict[str, str] = {}

    def text_at(commit: str) -> str:
        if commit not in texts:
            texts[commit] = checkpoint_text_at(commit)
        return texts[commit]

    for row in rows:
        row_id, state, route, evidence = row[0], row[2], row[3], row[4]
        if not route.startswith("checkpoint:"):
            continue
        commits = list(dict.fromkeys(_SHA40.findall(evidence)))
        if len(commits) != 1:
            problems.append(f"{row_id}: the Evidence holds {len(commits)} commit ids, expected 1")
            continue
        if first is None:
            first = (row_id, commits[0])
        elif commits[0] != first[1]:
            problems.append(f"{row_id}: cites {commits[0]} where {first[0]} cites {first[1]}")
            continue
        try:
            parts = evidence_sentence(row_id, state, route, commits[0], text_at)
        except (ValueError, KeyError, StopIteration, reader.GitReadError) as exc:
            problems.append(f"{row_id}: the record at {commits[0]} cannot be read: {exc}")
            continue
        if evidence.endswith(" ".join(parts)):
            continue
        at = evidence.rfind("After the checkpoint:")
        if at < 0:
            problems.append(f"{row_id}: the Evidence has no sentence after the checkpoint")
            continue
        missing = [why for part, why in zip(parts, _SENTENCE_PARTS) if part not in evidence[at:]]
        if not missing:
            missing = ["does not end with exactly the generated sentence"]
        problems.extend(f"{row_id}: the Evidence sentence {why}" for why in missing)
    return problems


def test_every_accepted_row_reads_ruled_and_every_ruled_row_was_accepted() -> None:
    """The disposition rows and the carried-forward section agree with the checkpoint record.

    Checkout dependence, by design (CR39R4-W4): this test compares the working-tree bytes of
    the checkpoint record, read raw and not normalised, with the record's blob at the ruling
    commit the rows cite (`disk_record_problems`). A checkout that converts line endings, or
    any other change to the file's bytes, fails it. That is the point of the comparison: the
    record on disk must be the committed ruling, byte for byte.
    """
    text = disposition_text()
    rows = parse_record(text)["disp"]
    items, tallies, defects = carried_forward(text)
    assert defects == []
    problems = consistency_problems(
        rows,
        [row_id for row_id, _route in items],
        checkpoint_text(),
        _real_checkpoint_text_at,
        _real_commit_facts,
        on_disk=CHECKPOINT_PATH.read_bytes(),
    )
    assert problems == []
    still_open = sorted((row[0], row[3]) for row in rows if row[2] == "NOT YET RULED")
    assert sorted(items) == still_open
    assert tally_problems(rows, tallies) == []
    assert evidence_problems(rows, _real_checkpoint_text_at) == []  # CR39R4-W1
    assert carried_section_problems(text, _real_checkpoint_text_at) == []  # CR39R4-W2
    assert tally_order_problems(text) == []  # CR39R5-W4
    assert prefix_problems(rows) == []  # CR39R5-W3


def _planted_rows(carried_state: str = "NOT YET RULED") -> list[tuple[str, ...]]:
    """The real rows with the checkpoint-routed ones reset: G1 ruled at COMMIT_A, the rest open."""
    rows: list[tuple[str, ...]] = []
    for row in parse_record(disposition_text())["disp"]:
        if row[3].startswith("checkpoint:"):
            state, evidence = carried_state, "planted evidence."
            if row[3] == "checkpoint:G1":
                state, evidence = "ruled", f"planted, answered at {COMMIT_A}."
            row = (row[0], row[1], state, row[3], evidence)
        rows.append(row)
    return rows


def _with_row(rows, row_id: str, state: str, evidence: str | None = None):
    return [
        (row[0], row[1], state, row[3], row[4] if evidence is None else evidence)
        if row[0] == row_id
        else row
        for row in rows
    ]


def _planted_problems(form: str) -> list[str]:
    answered = _ruled_copy(skeleton_text(), [("G1", '"Accept"', "none")])
    record, rows = answered, _planted_rows()
    blob = answered.encode("utf-8")
    on_disk = blob
    if form == "declined_but_ruled":
        record = _ruled_copy(skeleton_text(), [("G1", '"Not ruling now"', "none")])
        blob = on_disk = record.encode("utf-8")
    elif form == "other_but_ruled":
        record = _ruled_copy(skeleton_text(), [("G1", "Other", "typed")])
        blob = on_disk = record.encode("utf-8")
    elif form == "accepted_left_open":
        rows = _with_row(rows, "TD33-05", "NOT YET RULED")
    elif form == "two_commits":
        rows = _with_row(rows, "TD33-06", "ruled", f"planted, answered at {COMMIT_B}.")
    elif form == "disk_one_byte":
        on_disk = blob.replace(b"Accept", b"accept", 1)
        assert on_disk != blob and len(on_disk) == len(blob)
    carried = [row[0] for row in rows if row[2] == "NOT YET RULED"]
    if form == "missing_from_carried":
        carried.remove("TD34-01")
    elif form == "carried_but_accepted":
        carried.append("TD33-05")
    elif form == "listed_twice":  # CR39R4-W6
        carried.append("TD34-01")
    return consistency_problems(
        rows,
        carried,
        record,
        lambda _commit: record,
        _only_the_record,
        on_disk=on_disk,
        blob_at=lambda _commit, _path: blob,
    )


PLANTED_DISPOSITIONS: Final[tuple[tuple[str, str, int | None], ...]] = (
    (
        "declined_but_ruled",
        "TD33-05: reads ruled but the record holds no Accept covering it",
        None,
    ),
    ("other_but_ruled", "TD33-05: reads ruled but the record holds no Accept covering it", None),
    ("accepted_left_open", "TD33-05: the record accepts it but it reads NOT YET RULED", 1),
    (
        "missing_from_carried",
        "TD34-01: reads NOT YET RULED but is missing from the carried-forward list",
        1,
    ),
    (
        "carried_but_accepted",
        "TD33-05: is in the carried-forward list but does not read NOT YET RULED",
        1,
    ),
    ("two_commits", f"TD33-06: cites {COMMIT_B} where TD33-04b cites {COMMIT_A}", 1),
    ("disk_one_byte", f"the record on disk differs from its blob at {COMMIT_A}", 1),
    # CR39R4-W6
    ("listed_twice", "TD34-01: is listed 2 times in the carried-forward list", 1),
)


@pytest.mark.parametrize(("form", "expected", "total"), PLANTED_DISPOSITIONS)
def test_a_disposition_that_disagrees_with_the_checkpoint_is_reported(
    form: str, expected: str, total: int | None
) -> None:
    assert _planted_problems("clean") == []
    problems = _planted_problems(form)
    assert expected in problems, (form, problems)
    if total is not None:
        assert len(problems) == total, (form, problems)


def _tally_line(rows, plan: str, ruled_extra: int = 0) -> str:
    states = [row[2] for row in rows]
    open_rows = [row for row in rows if row[2] == "NOT YET RULED"]
    checkpoint = sum(1 for row in open_rows if row[3].startswith("checkpoint:"))
    return (
        f"Tally after plan {plan}: {states.count('closed')} closed, "
        f"{states.count('ruled') + ruled_extra} ruled, {len(open_rows)} NOT YET RULED "
        f"({checkpoint} routed to a checkpoint group, "
        f"{len(open_rows) - checkpoint} to the close run)."
    )


def test_the_latest_tally_line_must_equal_the_counted_states() -> None:
    rows = _planted_rows()
    good = _tally_line(rows, "39-11")
    stale = _tally_line(rows, "39-07", ruled_extra=1)
    assert tally_problems(rows, [good]) == []
    assert tally_problems(rows, []) == ["the carried-forward section has no tally line"]
    assert tally_problems(rows, ["Tally after plan 39-11: some prose."]) == [
        "the latest tally line does not parse: Tally after plan 39-11: some prose."
    ]
    # An earlier line goes stale when a later plan adds its own; only the latest is judged.
    assert tally_problems(rows, [stale, good]) == []
    problems = tally_problems(rows, [good, stale])
    assert len(problems) == 1
    assert problems[0].startswith("the latest tally line (plan 39-07) states")


# ---------------------------------------------------------------------------------------------
# Round-4 review fixes (39-REVIEW-R4.md, ids CR39R4-*). Every plant is in-memory data; the
# checkpoint record and the disposition record on disk are read and never written.
# ---------------------------------------------------------------------------------------------

RULING_COMMIT: Final[str] = "ac4940634d5f80a7b71095f336d69a8ca6329503"


def test_the_evidence_of_a_checkpoint_row_ends_with_its_generated_sentence() -> None:
    # CR39R4-W1: the reviewer's six inputs. Each passed every earlier check.
    rows = parse_record(disposition_text())["disp"]
    text_at = _real_checkpoint_text_at
    routed = [row for row in rows if row[3].startswith("checkpoint:")]
    assert len(routed) == 29
    assert evidence_problems(rows, text_at) == []
    for row in routed:
        assert _SHA40.findall(row[4]) == [RULING_COMMIT], row[0]
    real = {row[0]: row for row in rows}
    path = f"`{CHECKPOINT_RELATIVE}` at {RULING_COMMIT}"
    assert real["TD33-05"][4].count(path) == 1

    def found(row_id: str, evidence: str) -> list[str]:
        assert evidence != real[row_id][4]
        return evidence_problems(_with_row(rows, row_id, real[row_id][2], evidence), text_at)

    lead = "TD33-05: the Evidence sentence "
    # 1. The path removed from the sentence.
    assert found("TD33-05", real["TD33-05"][4].replace(path, f"commit {RULING_COMMIT}")) == [
        lead + "does not name the record's path at the cited commit"
    ]
    # 2. A row routed to G1 naming block G2.
    assert found("TD33-05", real["TD33-05"][4].replace("block G1,", "block G2,")) == [
        lead + "does not name the block that answers for the row"
    ]
    # 3. A selection line the record does not hold.
    reworded = real["TD33-05"][4].replace('"Accept"`.', '"Accept all, without reservation"`.')
    assert found("TD33-05", reworded) == [
        lead + "does not quote that block's selection line as the record holds it"
    ]
    # 4. An open G2 row whose sentence says something else and quotes "Accept" as G2's line.
    opened = real["TD34-01"][4].replace("still NOT YET RULED.", "planted wording.")
    opened = opened.replace('"Not ruling now"`.', '"Accept"`.')
    open_lead = "TD34-01: the Evidence sentence "
    assert found("TD34-01", opened) == [
        open_lead + "states something other than what the row reads after the checkpoint",
        open_lead + "does not quote that block's selection line as the record holds it",
    ]
    # 5. The whole Evidence replaced by other words and the commit.
    assert found("TD33-05", f"Planted wording. {RULING_COMMIT}") == [
        "TD33-05: the Evidence has no sentence after the checkpoint"
    ]
    # 6. A second commit beside the ruling commit, before or after it; and another commit alone.
    for evidence in (
        real["TD33-05"][4] + f" See also {COMMIT_B}.",
        f"Also {COMMIT_B}. " + real["TD33-05"][4],
    ):
        assert found("TD33-05", evidence) == [
            "TD33-05: the Evidence holds 2 commit ids, expected 1"
        ]
    moved = real["TD33-05"][4].replace(RULING_COMMIT, COMMIT_B)
    assert found("TD33-05", moved) == [
        f"TD33-05: cites {COMMIT_B} where TD33-04b cites {RULING_COMMIT}"
    ]
    assert found("TD33-05", "Planted wording with no commit.") == [
        "TD33-05: the Evidence holds 0 commit ids, expected 1"
    ]
    # Text after the sentence, and the sentence with its last character gone.
    assert found("TD33-05", real["TD33-05"][4] + " Planted addition.") == [
        lead + "does not end with exactly the generated sentence"
    ]
    assert found("TD33-05", real["TD33-05"][4][:-1]) == [
        lead + "does not quote that block's selection line as the record holds it"
    ]
    # The wording before the sentence is not read, and other rows are not judged by this rule.
    sentence = real["TD33-05"][4][real["TD33-05"][4].rfind("After the checkpoint:") :]
    assert found("TD33-05", "Other earlier wording. " + sentence) == []
    others = [row for row in rows if not row[3].startswith("checkpoint:")]
    assert evidence_problems(others, text_at) == []
    parts = evidence_sentence("TD34-01", "NOT YET RULED", "checkpoint:G2", RULING_COMMIT, text_at)
    assert parts == [
        "After the checkpoint: still NOT YET RULED.",
        f"Source: {path},",
        "block G2,",
        'line `**Option selected (verbatim):** "Not ruling now"`.',
    ]


def test_each_limb_of_the_carried_forward_reader_has_a_planted_control() -> None:
    # CR39R4-W6: three limbs of `carried_forward` that no test named. The fourth, an id listed
    # twice, is the form `listed_twice` of PLANTED_DISPOSITIONS.
    lines, at, item_lines, _tally = _section_plants()
    text = "\n".join(lines)
    items, tallies, defects = carried_forward(text)
    assert defects == [] and items and tallies
    # The heading absent, and the heading twice.
    absent = "\n".join(line for line in lines if line != CARRIED_HEADING)
    assert carried_forward(absent) == (
        [],
        [],
        [f"the heading {CARRIED_HEADING!r} appears 0 times, expected 1"],
    )
    twice = "\n".join(lines + [CARRIED_HEADING, ""])
    assert carried_forward(twice) == (
        [],
        [],
        [f"the heading {CARRIED_HEADING!r} appears 2 times, expected 1"],
    )
    # Another section after it.
    later = "\n".join(lines + ["## Planted section", "", "Planted prose.", ""])
    assert carried_forward(later) == (
        items,
        tallies,
        ["the carried-forward section is not the final section"],
    )
    # A list item that does not read as an id and a route.
    end = item_lines[-1]
    for item in ("- not an item", "- TD33-01 route close-run", "- TD99-01: route close-run; x."):
        planted = "\n".join(lines[: end + 1] + [item] + lines[end + 1 :])
        assert carried_forward(planted) == (
            items,
            tallies,
            [f"a list item of the carried-forward section is unreadable: {item}"],
        ), item
    assert at < item_lines[0]


def _section_plants() -> tuple[list[str], int, list[int], int]:
    """The record's lines, the heading's index, the list items' indexes, the last tally's."""
    lines = disposition_text().split("\n")
    at = lines.index(CARRIED_HEADING)
    items = [i for i in range(at + 1, len(lines)) if lines[i].startswith("- ")]
    tally = max(i for i in range(at + 1, len(lines)) if lines[i].startswith("Tally after plan"))
    return lines, at, items, tally


def test_every_line_of_the_carried_forward_section_is_a_generated_form() -> None:
    # CR39R4-W2: the reviewer's nine inputs. Each passed every earlier check.
    read: dict[str, str] = {}

    def text_at(commit: str) -> str:
        """The record's blob text at a commit, read from the object store once per commit."""
        if commit not in read:
            read[commit] = _real_checkpoint_text_at(commit)
        return read[commit]

    lines, at, items, tally = _section_plants()
    assert carried_section_problems("\n".join(lines), text_at) == []
    assert items and items == list(range(items[0], items[-1] + 1))

    def found(planted: list[str]) -> list[str]:
        assert planted != lines
        return carried_section_problems("\n".join(planted), text_at)

    def after(index: int, *added: str) -> list[str]:
        return lines[: index + 1] + list(added) + lines[index + 1 :]

    comment = "an HTML comment marker"
    other_list = "another list marker or an indented list item"
    start, end = items[0], items[-1]
    # 1. The real list items inside an HTML comment, then a starred item saying there are none.
    hidden = lines[:start] + ["<!--", *lines[start : end + 1], "-->", "* None."] + lines[end + 1 :]
    assert found(hidden) == [
        f"line {start + 1}: {comment}",
        f"line {end + 3}: {comment}",
        f"line {end + 4}: {other_list}",
    ]
    # 2. The real tally line inside a comment, then a tally in another form.
    planted = lines[:tally] + ["<!--", lines[tally], "-->", "**Tally:** 11 closed."]
    assert found(planted + lines[tally + 1 :]) == [
        f"line {tally + 1}: {comment}",
        f"line {tally + 3}: {comment}",
        f"line {tally + 4}: a tally that is not a `Tally after plan` line at column one",
    ]
    # 3. An extra item under another list marker, indented, or numbered.
    extra = ("  - TD33-05: route checkpoint:G1; planted.", "* TD33-05: planted.", "+ TD39-77: x.")
    for item in (*extra, "1. TD33-05: planted.", "\t- TD33-05: planted."):
        assert found(after(end, item)) == [f"line {end + 2}: {other_list}"], item
    # 4. A second tally with one leading space, or under another name.
    wrong = lines[tally].replace(" closed,", "1 closed,", 1)
    assert found(after(tally, " " + wrong)) == [
        f"line {tally + 2}: a tally that is not a `Tally after plan` line at column one"
    ]
    assert found(after(tally, "Final tally: 11 closed, 45 ruled.")) == [
        f"line {tally + 2}: a tally that is not a `Tally after plan` line at column one"
    ]
    # 5. A sentence after the tally's closing form, on the same line.
    planted = list(lines)
    planted[tally] = lines[tally] + " Planted sentence."
    assert found(planted) == [f"line {tally + 1}: a tally line with text after its closing form"]
    planted[tally] = "Tally after plan 39-11: planted prose."
    assert found(planted) == [f"line {tally + 1}: a tally line that does not parse"]
    # 6. A list item whose route or tail is not a generated one.
    sha = RULING_COMMIT
    bad_items = (
        "- TD33-01: route close-run-accepted; open until plan 39-12.",
        "- TD33-01: route close-run; open until plan 39-12. Planted sentence.",
        f'- TD34-01: route checkpoint:G2; the record at {sha} holds "Not ruling now" for block G3.',
        "- TD34-01: route checkpoint:G2; planted tail.",
        "- not an item",
    )
    for item in bad_items:
        assert found(after(end, item)) == [
            f"line {end + 2}: a list item that is not in a generated form"
        ], item
    label = f'- TD34-01: route checkpoint:G2; the record at {sha} holds "Accept" for block G2.'
    assert found(after(end, label)) == [
        f"line {end + 2}: a list item whose quoted label is not the record's for its block"
    ]
    # 7. A heading of any level after the section's heading, and prose that is not pinned.
    last = len(lines) - 1
    for heading in ("### Planted", "# Planted", "## Planted"):
        assert found(after(last, heading, "", "Planted prose.")) == [
            f"line {last + 2}: a heading after the carried-forward heading",
            f"line {last + 4}: a line that is none of the generated forms",
        ], heading
    assert found(after(at, " ")) == [f"line {at + 2}: a line of white space only"]
    # 8. A comment closed and reopened on one line of an earlier section.
    limits = lines.index("## Limits and residuals")
    assert found(after(limits + 1, "--> <!--")) == [f"line {limits + 3}: {comment}"]
    # 9. The list inside a code fence.
    fenced = lines[:start] + ["```", *lines[start : end + 1], "```"] + lines[end + 1 :]
    assert found(fenced) == [f"line {start + 1}: a code fence", f"line {end + 3}: a code fence"]
    # The heading absent or repeated is reported here as `carried_forward` reports it.
    renamed = [line + " x" if line == CARRIED_HEADING else line for line in lines]
    assert found(renamed)[-1] == f"the heading {CARRIED_HEADING!r} appears 0 times, expected 1"
    # A later plan's tally line, added after the latest one, is a generated form.
    later = "Tally after plan 39-12: 15 closed, 36 ruled, 5 NOT YET RULED "
    later += "(5 routed to a checkpoint group, 0 to the close run)."
    assert found(after(tally, later)) == []
    assert found(after(tally, "", later)) == []
    assert found([line for i, line in enumerate(lines) if i != items[0]]) == []


# ---------------------------------------------------------------------------------------------
# Round-5 review fixes (39-REVIEW-R5.md, ids CR39R5-*). Every plant is in-memory data.
# ---------------------------------------------------------------------------------------------

# CR39R5-W4: only the last tally line is compared with the counted rows, so every earlier one is
# pinned by the sha256 of its bytes, measured by script from the record as committed. A later
# plan that adds its own line pins the line that stops being the last.
PINNED_TALLY_SHA256: Final[dict[str, str]] = {
    "39-11": "e06e01a6482af8c8388e724934ac5cf25ad51730644707e810021c9554624371",
}
_TALLY_PLAN: Final = re.compile(r"^Tally after plan (\d\d-\d\d):")


def tally_order_problems(text: str) -> list[str]:
    """Why the `Tally after plan` lines are not one per plan, in plan order, earlier ones pinned.

    Whether an earlier line was true when it was written cannot be checked now. What is checked:
    no plan has two tally lines, the plan ids increase down the section, every pinned line is
    present, and every line but the last is, byte for byte, the pinned line of its plan. So no
    line can be added above the last one, and no earlier line altered, without a failure.
    """
    _items, tallies, _defects = carried_forward(text)
    problems: list[str] = []
    plans: list[str] = []
    for line in tallies:
        found = _TALLY_PLAN.match(line)
        if not found:
            problems.append(f"a tally line names no plan: {line}")
            continue
        plans.append(found.group(1))
    for plan, count in sorted(collections.Counter(plans).items()):
        if count > 1:
            problems.append(f"plan {plan} has {count} tally lines, expected 1")
    if plans != sorted(plans):
        problems.append(f"the tally lines are not in plan order: {', '.join(plans)}")
    for plan in sorted(set(PINNED_TALLY_SHA256) - set(plans)):
        problems.append(f"the pinned tally line of plan {plan} is absent")
    for line in tallies[:-1]:
        found = _TALLY_PLAN.match(line)
        digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
        if found and PINNED_TALLY_SHA256.get(found.group(1)) != digest:
            problems.append(
                f"a tally line of plan {found.group(1)} above the last one is not the pinned line"
            )
    return problems


def test_the_tally_lines_are_one_per_plan_in_order_and_the_earlier_ones_pinned() -> None:
    # CR39R5-W4
    lines, _at, _items, last = _section_plants()
    text = "\n".join(lines)
    assert tally_order_problems(text) == []
    tallies = [i for i, line in enumerate(lines) if line.startswith("Tally after plan")]
    assert len(tallies) >= 2 and tallies[-1] == last
    earlier = tallies[-2]
    plan = _TALLY_PLAN.match(lines[last]).group(1)
    before = _TALLY_PLAN.match(lines[earlier]).group(1)
    assert before in PINNED_TALLY_SHA256
    rows = parse_record(text)["disp"]
    not_pinned = f"a tally line of plan {plan} above the last one is not the pinned line"

    def found(planted: list[str]) -> list[str]:
        joined = "\n".join(planted)
        # The last line is still the true one, so the count check alone sees nothing.
        assert tally_problems(rows, carried_forward(joined)[1]) == []
        assert carried_section_problems(joined) == []
        return tally_order_problems(joined)

    # 1. The reviewer's input: a false line for the newest plan directly above the real one.
    false_line = f"Tally after plan {plan}: 56 closed, 0 ruled, 0 NOT YET RULED "
    false_line += "(0 routed to a checkpoint group, 0 to the close run)."
    assert found(lines[:last] + [false_line] + lines[last:]) == [
        f"plan {plan} has 2 tally lines, expected 1",
        not_pinned,
    ]
    # 2. The earlier line duplicated.
    assert found(lines[: earlier + 1] + [lines[earlier]] + lines[earlier + 1 :]) == [
        f"plan {before} has 2 tally lines, expected 1"
    ]
    # 3. The earlier line altered: one figure, with its form kept.
    altered = list(lines)
    altered[earlier] = lines[earlier].replace(" ruled,", "0 ruled,", 1)
    assert altered[earlier] != lines[earlier]
    assert found(altered) == [
        f"a tally line of plan {before} above the last one is not the pinned line"
    ]
    # The earlier line removed, the two lines swapped, and a false line under an older plan id.
    assert found(lines[:earlier] + lines[earlier + 1 :]) == [
        f"the pinned tally line of plan {before} is absent"
    ]
    older = false_line.replace(f"plan {plan}:", "plan 39-08:", 1)
    assert found(lines[:earlier] + [older] + lines[earlier:]) == [
        "a tally line of plan 39-08 above the last one is not the pinned line"
    ]
    assert found(lines[:last] + [older] + lines[last:]) == [
        f"the tally lines are not in plan order: {before}, 39-08, {plan}",
        "a tally line of plan 39-08 above the last one is not the pinned line",
    ]


# CR39R5-W3: the Evidence text before the generated sentence of each checkpoint-routed row,
# pinned by sha256 (measured by script from the record as committed; the text runs from the
# start of the cell to its last `After the checkpoint:`). The sentence itself is generated and
# compared by `evidence_problems`; this pins the wording no check could read.
PINNED_PREFIX_SHA256: Final[dict[str, str]] = {
    "TD33-04b": "567cba773cf293fbed4771433d37fd6ed9945e54a71f82fa584c90d31445eb27",
    "TD33-05": "4511bc11fd5d19c007590cc7c8d6633f64ec9c80b95c4c5cc9c9596a5888d49c",
    "TD33-06": "b77c48d32fad0c8c8feb0aadb10e4e9035268405a0345718c6a08d72543035eb",
    "TD34-01": "19665a7200423afe202718527d30b44e808ef26b165662594c45b0ff414e0c09",
    "TD34-02b": "b33f5033d11c31e168a68c78d0c655fba51f9d1a4736d53d02b869c9a794233a",
    "TD35-01b": "d3a6926a7535dc95b394c9b202f5fe964c65baa99ffc05c7df3bd6425a72bf93",
    "TD35-02": "0196429b26b39e8ab5bc6b45189005c95ea0bd50ad3970ad08c43178f31ab3d2",
    "TD35-03": "572228625071f085f21a02bb8fe6e8bb5161274ebfc41d20a3c3bf0665f490e6",
    "TD35-05": "1c50f09413fed45b3a37cd638f9fd2694cc5124bda385fc13abfc208cd3fb5f5",
    "TD35-06c": "f8077071a47a1b7715af0764e9cac689bed9894ecdca0030e892a55110fad061",
    "TD36-02": "572228625071f085f21a02bb8fe6e8bb5161274ebfc41d20a3c3bf0665f490e6",
    "TD36-03": "277d14a0466bd2eb19ac51dffd9324d242b100994c28d45c713b085508c82151",
    "TD36-04": "56d7331d7cd1a909269c3e4b30203bd15aa2d500f639f25185ab8cb28e982946",
    "TD37-04": "64cf85ce16958df92cb73e492e46b4198607d2e3e9e8aa5caecd6c847abcda7c",
    "TD37-06": "c7ba9571b390fcda8e53efd2f94a73bfd4c1637cec1675ee734d3b2839129e7c",
    "TD37-07b": "1aaff6cd0b53bca99107281af7cd8abc838549c9f01f2239fb8840cce09407b3",
    "TD37-10": "ee928c6c9b17b076685c1c4a84635795840d81d51ee5b31b6a97eeb21ef4c365",
    "TD38-01b": "9afd614066df248027e4effc4b4dd4d0068b7fb547d4e9ff0815b8c532a9ba89",
    "TD38-05b": "ad854e60fd0fd8a4f18f0829be85ee00c2285f1942ef821388c4bd5ad27b628d",
    "TD38-06a": "05f5a0504401958d560041c8c8406f61f96f2223454c07bc2b41513063d7b6ed",
    "TD38-06b": "1aaff6cd0b53bca99107281af7cd8abc838549c9f01f2239fb8840cce09407b3",
    "TD38-07b": "a9af7e55e9c8e7446856691d0b11e77f3002f4888d9b0e069bc37ec26be3fff0",
    "TD38-08": "f288f6d3084f432f2d5f84c756d4d4e6f706a8362de9a2d8e8bbcaddab22d940",
    "TD38-09": "c7a973abb7a26e04de1263e96470a636289c3ed14e7ad7df0f8bd1ccb6d9f956",
    "TD38-10": "31f6c80bf448c201c7b9b33f91cdffa6afb910a29f8a6b4e156d43cce285454f",
    "TDMS-01b": "34e34898ec3929fa481b2eda7c8592dfac3c1e1484a7daf610afad9056af0ab8",
    "TDMS-02": "16e1737cf52dd612157325d8859d10b4f92d8f984b904aa2aa961ea05aa40e33",
    "TDMS-03": "04b58025878348f9eac7a3dc47b591b4825bcc1c57877229c29567d9d667dcfc",
    "TDMS-04b": "60291617f43593d2df24c8c0f94e6bcafcd41bd5b33f3d1d5a8a92d48976a996",
}
_SENTENCE_START: Final[str] = "After the checkpoint:"


def prefix_problems(rows) -> list[str]:
    """One message per checkpoint-routed row whose Evidence before the sentence is not pinned."""
    problems: list[str] = []
    routed = [row for row in rows if row[3].startswith("checkpoint:")]
    for row in routed:
        row_id, evidence = row[0], row[4]
        at = evidence.rfind(_SENTENCE_START)
        prefix = evidence if at < 0 else evidence[:at]
        if row_id not in PINNED_PREFIX_SHA256:
            problems.append(f"{row_id}: a checkpoint-routed row with no pinned Evidence wording")
        elif hashlib.sha256(prefix.encode("utf-8")).hexdigest() != PINNED_PREFIX_SHA256[row_id]:
            problems.append(
                f"{row_id}: the Evidence before the generated sentence is not the pinned wording"
            )
    for row_id in sorted(set(PINNED_PREFIX_SHA256) - {row[0] for row in routed}):
        problems.append(f"{row_id}: a pinned row is no longer routed to a checkpoint")
    return problems


def test_the_evidence_wording_before_the_generated_sentence_is_pinned() -> None:
    # CR39R5-W3: the reviewer's planted wordings. Each passed `evidence_problems`.
    rows = parse_record(disposition_text())["disp"]
    assert len(PINNED_PREFIX_SHA256) == 29
    assert prefix_problems(rows) == []
    real = {row[0]: row for row in rows}
    read: dict[str, str] = {}

    def text_at(commit: str) -> str:
        if commit not in read:
            read[commit] = _real_checkpoint_text_at(commit)
        return read[commit]

    def found(row_id: str, wording: str) -> list[str]:
        evidence = real[row_id][4]
        sentence = evidence[evidence.rfind(_SENTENCE_START) :]
        planted = _with_row(rows, row_id, real[row_id][2], wording + sentence)
        assert evidence_problems(planted, text_at) == [], row_id
        return prefix_problems(planted)

    def message(row_id: str) -> str:
        return f"{row_id}: the Evidence before the generated sentence is not the pinned wording"

    # 1 and 2: other words before the sentence, on a ruled row and on an open one.
    assert found("TD33-05", "Planted wording that the record does not hold. ") == [
        message("TD33-05")
    ]
    assert found("TD34-01", "Planted wording on 2026-10-12. ") == [message("TD34-01")]
    # 3. A second sentence of the same opening before the real one.
    assert found("TD33-05", "After the checkpoint: planted, in full. ") == [message("TD33-05")]
    # 4. A short commit id, which is not counted as a commit by the other check.
    assert found("TD33-05", "Superseded at 0013312c13, planted. ") == [message("TD33-05")]
    # 5. The earlier wording removed entirely, or changed by one character.
    assert found("TD33-05", "") == [message("TD33-05")]
    wording = real["TD33-05"][4][: real["TD33-05"][4].rfind(_SENTENCE_START)]
    assert found("TD33-05", wording) == []
    assert found("TD33-05", wording.replace("D39-16", "D39-17", 1)) == [message("TD33-05")]
    # A row that leaves its checkpoint route, and a routed row that has no pin.
    moved = [
        row[:3] + ("close-run",) + row[4:] if row[0] == "TD33-05" else row for row in rows
    ]
    assert prefix_problems(moved) == ["TD33-05: a pinned row is no longer routed to a checkpoint"]
    extra = [*rows, ("TD39-99", "item", "ruled", "checkpoint:G1", "planted")]
    assert prefix_problems(extra) == [
        "TD39-99: a checkpoint-routed row with no pinned Evidence wording"
    ]
