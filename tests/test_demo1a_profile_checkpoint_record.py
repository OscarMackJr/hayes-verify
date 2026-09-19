"""D23-15: state-independent shape checks on the Phase 23 supported-control-profile checkpoint
record, and fidelity checks on its review packet.

**What this module proves, and what it cannot prove.** The seven-item pin
(`gate.RULING_ITEM_IDS`/`gate.RULING_ITEM_TITLES`, T-21-18 closed by plan 23-04), the
ruling-section shape (`_ruling_sections`), the unruled-item reader (`_unruled_item_ids`), the
post-ruling body format (`_record_shape_problems`) and the packet fidelity check
(`_packet_fidelity_problems`, added by Task 2) are all pure, state-independent functions. Every
check here holds against the committed skeleton -- every item `NOT YET RULED` -- exactly as it
holds against the same record after the orchestrator has written the developer's verbatim
rulings. None of that proves a ruling is *authentic*: no test can prove that no agent authored,
inferred or relayed it. Authenticity is what the human checkpoint itself is for (CLAUDE.md
Section Human checkpoints); this module only proves the record's *shape* is honest about which
items have been ruled on and which have not.

**This module never writes the record or the packet.** Every tampered or fully-ruled variant
below is built in memory from the committed text and discarded.

**Why `ruling_record_problems` is imported at module level.** It is
`hayes_verify.demo1a_profile_consumption_gate`'s own D21-08 gate, reused rather than
reimplemented; an absent or broken gate is a collection error for this whole file, never a
silent pass.

Reproduction (never an unbound interpreter invocation, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_profile_checkpoint_record.py
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Final

from hayes_verify import demo1a_profile_approval_gate as gate
from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    ruling_record_problems,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_PHASE_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "23-supported-control-profile-its-approval-gate"
)
RECORD_PATH: Final[Path] = _PHASE_DIR / "23-CHECKPOINT-PROFILE-REVIEW.md"
PACKET_PATH: Final[Path] = _PHASE_DIR / "23-REVIEW-PACKET.md"

# The synthetic label used by every in-memory fully-ruled variant. It is not a label any
# checkpoint item offers, so no text this module builds can be mistaken for a real ruling by a
# reader or by a text search over this repository.
SYNTHETIC_OPTION: Final[str] = "SYNTHETIC-OPTION"

_ITEM_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## (\S+) — ", re.MULTILINE)
_RULING_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{2,4} Developer Ruling[ \t]*$")
_ANY_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{1,6} ")

_OPTION_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r'^\*\*Option selected \(verbatim\):\*\* ".+"$', re.MULTILINE
)
_NOTES_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r'^\*\*Free-text notes \(verbatim\):\*\* ("(?:[^"]*)"|none)$', re.MULTILINE
)
_PROVENANCE_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Provenance:\*\* .*AskUserQuestion.*$", re.MULTILINE
)


def _read_record() -> str:
    return RECORD_PATH.read_text(encoding="utf-8")


def _read_packet() -> str:
    return PACKET_PATH.read_text(encoding="utf-8")


def _ruling_sections(text: str) -> dict[str, str]:
    """Pure: each pinned item's `### Developer Ruling` body, keyed by item id.

    Mirrors `ruling_record_problems`'s own line-based walk -- normalise line endings, find
    headings, a body runs to the next heading of any level or to the end of the text -- but
    scoped per checkpoint item rather than per ruling-section index, so a caller can ask "what
    does item M2 say" without recomputing the whole document's numbering. An item with no
    ruling heading contributes no entry.
    """
    normalised = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = normalised.split("\n")

    item_starts: list[tuple[str, int]] = []
    for index, line in enumerate(lines):
        match = _ITEM_HEADING_RE.match(line)
        if match and match.group(1) in gate.RULING_ITEM_IDS:
            item_starts.append((match.group(1), index))

    sections: dict[str, str] = {}
    for position, (item_id, start) in enumerate(item_starts):
        end = item_starts[position + 1][1] if position + 1 < len(item_starts) else len(lines)
        item_lines = lines[start:end]

        ruling_start: int | None = None
        for offset, line in enumerate(item_lines):
            if _RULING_HEADING_RE.match(line):
                ruling_start = offset
                break
        if ruling_start is None:
            continue

        ruling_end = len(item_lines)
        for offset in range(ruling_start + 1, len(item_lines)):
            if _ANY_HEADING_RE.match(item_lines[offset]):
                ruling_end = offset
                break

        sections[item_id] = "\n".join(item_lines[ruling_start + 1 : ruling_end]).strip("\n")

    return sections


def _unruled_item_ids(text: str) -> tuple[str, ...]:
    """Pure: the item ids, in `gate.RULING_ITEM_IDS` order, whose ruling body is exactly
    `NOT_YET_RULED_SENTINEL` -- built on `_ruling_sections`, never on `ruling_record_problems`,
    so item 6's agreement check compares two independently derived readings."""
    sections = _ruling_sections(text)
    return tuple(
        item_id
        for item_id in gate.RULING_ITEM_IDS
        if sections.get(item_id, "").strip() == NOT_YET_RULED_SENTINEL
    )


def _ruling_body_problems(item_id: str, body: str) -> list[str]:
    """Pure: the shape problems in one already-ruled body. Never called on a body that is exactly
    `NOT_YET_RULED_SENTINEL`: that is the correct unruled state, not a problem. Whether the
    quoted label is one the item offers is the gate's job (`gate.APPROVING_OPTIONS`), not this
    check's -- here only the post-ruling *format* is checked."""
    problems: list[str] = []
    if not _OPTION_LINE_RE.search(body):
        problems.append(f"{item_id}: missing a quoted 'Option selected (verbatim)' line")
    if not _NOTES_LINE_RE.search(body):
        problems.append(f"{item_id}: missing a 'Free-text notes (verbatim)' line")
    if not _PROVENANCE_LINE_RE.search(body):
        problems.append(f"{item_id}: missing an AskUserQuestion 'Provenance' line")
    return problems


def _record_shape_problems(text: str) -> list[str]:
    """Pure: every shape problem in `text`, over each of the seven pinned items. A missing item
    is always a problem; an exactly-`NOT_YET_RULED_SENTINEL` body contributes none; any other
    body is checked by `_ruling_body_problems`."""
    sections = _ruling_sections(text)
    problems: list[str] = []
    for item_id in gate.RULING_ITEM_IDS:
        if item_id not in sections:
            problems.append(f"{item_id}: missing item section")
            continue
        body = sections[item_id]
        if body.strip() == NOT_YET_RULED_SENTINEL:
            continue
        problems.extend(_ruling_body_problems(item_id, body))
    return problems


def _synthetic_ruling_body(*, provenance_date: str = "2026-01-01") -> str:
    """An in-memory, clearly-synthetic post-ruling body in the pinned format."""
    return "\n".join(
        [
            f'**Option selected (verbatim):** "{SYNTHETIC_OPTION}"',
            "**Free-text notes (verbatim):** none",
            (
                "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main "
                f"session on {provenance_date}; not relayed through any subagent."
            ),
        ]
    )


def _ruled_variant(text: str, *, unrule: frozenset[str] = frozenset()) -> str:
    """An in-memory copy of the committed record with every item's `NOT YET RULED` body replaced
    by `_synthetic_ruling_body()`, except the items named in `unrule`.

    Derived from the committed record rather than rebuilt from the pins, so it exercises the
    record as actually written -- its headings, its ordering and its section boundaries -- and
    never leaves this process.
    """
    normalised = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = normalised.split("\n")

    item_starts: list[tuple[str, int]] = []
    for index, line in enumerate(lines):
        match = _ITEM_HEADING_RE.match(line)
        if match and match.group(1) in gate.RULING_ITEM_IDS:
            item_starts.append((match.group(1), index))

    out: list[str] = list(lines)
    for position in reversed(range(len(item_starts))):
        item_id, start = item_starts[position]
        if item_id in unrule:
            continue
        end = item_starts[position + 1][1] if position + 1 < len(item_starts) else len(lines)
        ruling_start = next(
            (
                offset
                for offset in range(start, end)
                if _RULING_HEADING_RE.match(lines[offset])
            ),
            None,
        )
        if ruling_start is None:
            continue
        ruling_end = next(
            (
                offset
                for offset in range(ruling_start + 1, end)
                if _ANY_HEADING_RE.match(lines[offset])
            ),
            end,
        )
        out[ruling_start + 1 : ruling_end] = ["", _synthetic_ruling_body(), ""]
    return "\n".join(out)


def _drop_item_section(text: str, item_id: str) -> str:
    """An in-memory copy of `text` with `item_id`'s whole `## <id> — ...` section removed."""
    normalised = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = normalised.split("\n")
    start = next(
        index
        for index, line in enumerate(lines)
        if (match := _ITEM_HEADING_RE.match(line)) and match.group(1) == item_id
    )
    end = next(
        (index for index in range(start + 1, len(lines)) if lines[index].startswith("## ")),
        len(lines),
    )
    return "\n".join(lines[:start] + lines[end:])


# ---------------------------------------------------------------------------------------------
# Task 1: the skeleton's shape
# ---------------------------------------------------------------------------------------------


def test_the_checkpoint_record_names_the_seven_pinned_items_exactly_once_in_order() -> None:
    text = _read_record()
    found = _ITEM_HEADING_RE.findall(text)
    assert found == list(gate.RULING_ITEM_IDS), found
    for item_id in gate.RULING_ITEM_IDS:
        heading = f"## {item_id} — {gate.RULING_ITEM_TITLES[item_id]}"
        assert text.count(heading + "\n") == 1, item_id


def test_every_item_has_exactly_one_developer_ruling_section() -> None:
    text = _read_record()
    sections = _ruling_sections(text)
    assert set(sections) == set(gate.RULING_ITEM_IDS), set(gate.RULING_ITEM_IDS) - set(sections)

    total = len(re.findall(r"^#{2,4} Developer Ruling[ \t]*$", text, re.MULTILINE))
    assert total == len(gate.RULING_ITEM_IDS), total


def test_every_ruling_section_is_unruled_or_carries_verbatim_provenance() -> None:
    """Holds on the committed skeleton -- every body is exactly `NOT_YET_RULED_SENTINEL`, so no
    problem is possible -- and holds unchanged once the orchestrator writes the rulings. The two
    tests below prove it actually fires on a malformed ruled body, so passing here is not
    vacuous."""
    assert _record_shape_problems(_read_record()) == []


def test_the_record_shape_check_fires_on_a_ruling_without_provenance() -> None:
    """In-memory variants only -- this test never writes the record."""
    text = _read_record()

    body_missing_provenance = (
        '**Option selected (verbatim):** "SYNTHETIC-OPTION"\n'
        "**Free-text notes (verbatim):** none"
    )
    problems = _ruling_body_problems("O6", body_missing_provenance)
    assert any("Provenance" in problem for problem in problems), problems

    body_unquoted_option = (
        "**Option selected (verbatim):** SYNTHETIC-OPTION\n"
        "**Free-text notes (verbatim):** none\n"
        "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session "
        "on 2026-01-01; not relayed through any subagent."
    )
    problems = _ruling_body_problems("O6", body_unquoted_option)
    assert any("Option selected" in problem for problem in problems), problems

    missing_item = _drop_item_section(_ruled_variant(text), "M2")
    problems = _record_shape_problems(missing_item)
    assert any(problem.startswith("M2: missing item section") for problem in problems), problems


def test_the_record_shape_check_accepts_a_fully_ruled_variant() -> None:
    """An in-memory copy of the committed record with every body replaced by a synthetic ruled
    body in the pinned post-ruling format. `SYNTHETIC-OPTION` is not a label any item offers, so
    nothing here reads as a ruling."""
    ruled = _ruled_variant(_read_record())
    assert _record_shape_problems(ruled) == []
    assert ruling_record_problems(ruled) == []
    assert NOT_YET_RULED_SENTINEL not in "\n".join(_ruling_sections(ruled).values())


def test_the_consumption_gate_reads_exactly_the_unruled_items_as_not_yet_ruled() -> None:
    """The Phase 21 parser's `RULING_SECTION_NOT_YET_RULED` results, over the committed record,
    name exactly the items `_unruled_item_ids` -- an independent reading that never calls
    `ruling_record_problems` -- also finds unruled. Holds with all seven unruled today and,
    proven in-memory below, with none unruled and with exactly one."""
    text = _read_record()
    problems = ruling_record_problems(text)
    unruled = _unruled_item_ids(text)
    expected = {
        f"RULING_SECTION_NOT_YET_RULED: {gate.RULING_ITEM_IDS.index(item_id) + 1}"
        for item_id in unruled
    }
    assert set(problems) == expected
    assert len(problems) == len(expected)
    assert not any(
        problem.startswith(("NO_RULING_SECTION", "RULING_SECTION_EMPTY")) for problem in problems
    )

    fully_ruled = _ruled_variant(text)
    assert _unruled_item_ids(fully_ruled) == ()
    assert ruling_record_problems(fully_ruled) == []

    m2_unruled = _ruled_variant(text, unrule=frozenset({"M2"}))
    assert _unruled_item_ids(m2_unruled) == ("M2",)
    assert gate.RULING_ITEM_IDS.index("M2") + 1 == 3
    assert ruling_record_problems(m2_unruled) == ["RULING_SECTION_NOT_YET_RULED: 3"]


def test_the_gate_parser_and_the_record_parser_agree_on_every_item() -> None:
    """For every item, `gate.ruled_options`'s `None` coincides with this module's
    `NOT YET RULED` body reading -- two parsers, written independently, over the same text. On
    the committed skeleton both read all seven unruled; on the synthetic ruled copy both read
    all seven ruled, and the gate reports the synthetic label verbatim."""
    text = _read_record()
    options = gate.ruled_options(text)
    sections = _ruling_sections(text)
    assert set(options) == set(gate.RULING_ITEM_IDS)
    for item_id in gate.RULING_ITEM_IDS:
        unruled_here = sections.get(item_id, "").strip() == NOT_YET_RULED_SENTINEL
        assert (options[item_id] is None) is unruled_here, item_id

    assert gate.profile_branch(text) == gate.PROFILE_NOT_APPROVED

    ruled = _ruled_variant(text)
    ruled_options = gate.ruled_options(ruled)
    for item_id in gate.RULING_ITEM_IDS:
        assert ruled_options[item_id] == SYNTHETIC_OPTION, item_id
        assert _ruling_sections(ruled)[item_id].strip() != NOT_YET_RULED_SENTINEL, item_id
