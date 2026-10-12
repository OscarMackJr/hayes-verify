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
import re
from pathlib import Path
from typing import Final

import demo3_run_request_ruling_builder as rb
from test_demo3_debt_records import disposition_text, parse_record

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
        if key == "notes" and index < len(lines) and lines[index].startswith(FENCE):
            if lines[index] != FENCE:
                raise ValueError(f"line {index + 1}: the opening fence is not four backticks")
            index += 1
            body: list[str] = []
            while index < len(lines) and not lines[index].startswith(FENCE):
                body.append(lines[index])
                index += 1
            if index >= len(lines) or lines[index] != FENCE:
                raise ValueError("a fenced note is not closed by a line of four backticks")
            index += 1
            blocks[-1]["fence"] = "\n".join(body)
    if blocks and step != len(LABELS):
        raise ValueError(f"block {blocks[-1]['id']} is incomplete")
    if len(statuses) != 1:
        raise ValueError(f"{len(statuses)} status lines, expected 1")
    if not blocks:
        raise ValueError("no block was found")
    return statuses[0], blocks


def _primary(blocks: list[dict]) -> list[dict]:
    return [block for block in blocks if _PRIMARY.match(block["id"])]


def derived_status(blocks: list[dict]) -> str:
    """The status the primary blocks make: none asked, some asked, or all seven asked."""
    primary = _primary(blocks)
    asked = [block for block in primary if block["asked"] != NOT_YET_ASKED]
    if not asked:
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
        if block["fence"] is None or block["notes"] != "":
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
    return problems


def questions_digest(blocks: list[dict]) -> str:
    """sha256 over the headers, questions and options lines of the primary blocks."""
    digest = hashlib.sha256()
    for block in _primary(blocks):
        line = f"{block['id']} -- {block['header']}\n{block['question']}\n{block['options']}\n"
        digest.update(line.encode("utf-8"))
    return digest.hexdigest()


def pin_problems(text: str) -> list[str]:
    """Defects in the pinned wording: the digest, the options line, any recommendation."""
    try:
        _status, blocks = parse_checkpoint(text)
    except ValueError as exc:
        return [f"the record does not parse: {exc}"]
    problems: list[str] = []
    if questions_digest(blocks) != QUESTIONS_DIGEST:
        problems.append("the headers, questions and options differ from the pinned digest")
    for block in blocks:
        for field in ("header", "question", "options"):
            if "recommend" in block[field].lower():
                problems.append(f"{block['id']}: the {field} holds a recommendation")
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
