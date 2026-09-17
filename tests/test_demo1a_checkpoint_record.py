"""D21-08..D21-12: state-independent shape checks on the Phase 21 contracts-review checkpoint
record, and fidelity checks on its review packet.

**What this module proves, and what it cannot prove.** The twenty-item pin
(`ITEM_IDS`/`ITEM_TITLES`), the ruling-section shape (`_ruling_sections`), the unruled-item
reader (`_unruled_item_ids`) and the packet fidelity checks (`_tier_selection_problems`, added
by Task 2) are all pure, state-independent functions: every check here holds against the
committed skeleton (every item `NOT YET RULED`) exactly as it holds against the same record
after the orchestrator has filled in the developer's verbatim rulings. None of that proves a
ruling is *authentic* -- that no agent authored, inferred or relayed it. Authenticity is what
the human checkpoint itself is for (CLAUDE.md Section Human checkpoints); this module only
proves the record's *shape* is honest about which items have been ruled on and which have not.

**Why `ruling_record_problems` is imported at module level.** It is
`hayes_verify.demo1a_profile_consumption_gate`'s own D21-08 gate, reused here rather than
reimplemented. Importing it at module level means an absent or broken gate is a collection
error for this whole file, never a silent pass.

Reproduction (never a bare interpreter invocation, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_checkpoint_record.py
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Final

from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    ruling_record_problems,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_PHASE_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "21-contracts-the-contracts-review-gate"
)
RECORD_PATH: Final[Path] = _PHASE_DIR / "21-CHECKPOINT-CONTRACTS-REVIEW.md"
PACKET_PATH: Final[Path] = _PHASE_DIR / "21-REVIEW-PACKET.md"

# The twenty pinned checkpoint items, in the order 21-08-PLAN.md's own objective table presents
# them. Neither this tuple nor `ITEM_TITLES` is ever re-derived from the record itself -- both
# are the independent pin every shape check below is measured against.
ITEM_IDS: Final[tuple[str, ...]] = (
    "C1",
    "C2",
    "C3",
    "R1",
    "R2",
    "R3",
    "R4",
    "R5",
    "D1",
    "D2",
    "D3",
    "D4",
    "D5",
    "D6",
    "D7",
    "J1",
    "J2",
    "J3",
    "J4",
    "J5",
)

ITEM_TITLES: Final[dict[str, str]] = {
    "C1": "Target contract (CONTRACT-01)",
    "C2": "Supported-control profile (CONTRACT-02)",
    "C3": "Assessment package (CONTRACT-03)",
    "R1": "Closed outcome enum (RESULT-01)",
    "R2": "No evaluated PASS or FAIL without evidence (RESULT-02)",
    "R3": "No-resolution terminal status (RESULT-03)",
    "R4": "Authority-gap outcome (RESULT-04)",
    "R5": "No aggregate score (RESULT-05)",
    "D1": "EMS commit pin",
    "D2": "Fixture source marker",
    "D3": "Volatile-field allowlist",
    "D4": "Golden and ignored package locations, with sweep coverage",
    "D5": "Frozen Wave 2D contracts/ bundle reference",
    "D6": "origin/main reuse for the contracts",
    "D7": "Canonical JSON form",
    "J1": "The 41 adapt judgements, read in full",
    "J2": "The 12 blocked-pending-authority judgements, read in full",
    "J3": "The 225 reference-only judgements, grouped summary",
    "J4": "The 11 not-relevant judgements, grouped summary",
    "J5": "The reconciliation record's judgement_review_state",
}

assert set(ITEM_TITLES) == set(ITEM_IDS)

_JUDGEMENT_ITEM_IDS: Final[frozenset[str]] = frozenset({"J1", "J2", "J3", "J4"})

_ITEM_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## (\S+) — ")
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
_ROWS_COVERED_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Rows covered:\*\* .+$", re.MULTILINE
)


def _read_record() -> str:
    return RECORD_PATH.read_text(encoding="utf-8")


def _read_packet() -> str:
    return PACKET_PATH.read_text(encoding="utf-8")


def _ruling_sections(text: str) -> dict[str, str]:
    """Pure: `text`'s twenty-ish item sections, each reduced to its `### Developer Ruling`
    body, keyed by item id.

    Mirrors `ruling_record_problems`'s own line-based walk (normalise line endings, find
    headings, a section's body runs to the next heading of any level or to the end of the
    text), but scoped per checkpoint item rather than per ruling-section index -- so a caller
    can ask "what does item J3 say" without recomputing the whole document's numbering.
    """
    normalised = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = normalised.split("\n")

    item_starts: list[tuple[str, int]] = []
    for index, line in enumerate(lines):
        match = _ITEM_HEADING_RE.match(line)
        if match and match.group(1) in ITEM_IDS:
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

        body = "\n".join(item_lines[ruling_start + 1 : ruling_end]).strip("\n")
        sections[item_id] = body

    return sections


def _unruled_item_ids(text: str) -> tuple[str, ...]:
    """Pure: the item ids, in `ITEM_IDS` order, whose ruling body is exactly
    `NOT_YET_RULED_SENTINEL` -- built on `_ruling_sections`, never on `ruling_record_problems`
    (T-21-66's own non-vacuity leg needs the two readings to be independently derived)."""
    sections = _ruling_sections(text)
    return tuple(
        item_id
        for item_id in ITEM_IDS
        if sections.get(item_id, "").strip() == NOT_YET_RULED_SENTINEL
    )


def _ruling_body_problems(item_id: str, body: str) -> list[str]:
    """Pure: the shape problems in one already-ruled item's body (never called on a body that
    is exactly `NOT_YET_RULED_SENTINEL` -- that is the correct, unruled state, not a problem)."""
    problems: list[str] = []
    if not _OPTION_LINE_RE.search(body):
        problems.append(f"{item_id}: missing a quoted 'Option selected (verbatim)' line")
    if not _NOTES_LINE_RE.search(body):
        problems.append(f"{item_id}: missing a 'Free-text notes (verbatim)' line")
    if not _PROVENANCE_LINE_RE.search(body):
        problems.append(f"{item_id}: missing an AskUserQuestion 'Provenance' line")
    if item_id in _JUDGEMENT_ITEM_IDS and not _ROWS_COVERED_LINE_RE.search(body):
        problems.append(f"{item_id}: missing a 'Rows covered' line")
    return problems


def _record_shape_problems(text: str) -> list[str]:
    """Pure: every shape problem in `text`, over every one of the twenty pinned items. An item
    whose body is exactly `NOT_YET_RULED_SENTINEL` is the correct unruled state and contributes
    no problem; a missing item is always a problem; any other body is checked by
    `_ruling_body_problems`."""
    sections = _ruling_sections(text)
    problems: list[str] = []
    for item_id in ITEM_IDS:
        if item_id not in sections:
            problems.append(f"{item_id}: missing item section")
            continue
        body = sections[item_id]
        if body.strip() == NOT_YET_RULED_SENTINEL:
            continue
        problems.extend(_ruling_body_problems(item_id, body))
    return problems


def _synthetic_ruling_body(item_id: str, *, provenance_date: str = "2026-01-01") -> str:
    """An in-memory, clearly-synthetic post-ruling body -- `SYNTHETIC-OPTION` is not a real
    option label offered by any checkpoint item, so this body can never be mistaken for an
    actual developer ruling by a reader or by a text search over this repository."""
    lines = [
        '**Option selected (verbatim):** "SYNTHETIC-OPTION"',
        "**Free-text notes (verbatim):** none",
    ]
    if item_id in _JUDGEMENT_ITEM_IDS:
        lines.append(f"**Rows covered:** the rows listed in 21-REVIEW-PACKET.md § {item_id}")
    lines.append(
        "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session "
        f"on {provenance_date}; not relayed through any subagent."
    )
    return "\n".join(lines)


def _build_synthetic_record(
    *, omit: frozenset[str] = frozenset(), unrule: frozenset[str] = frozenset()
) -> str:
    """An in-memory record shaped like the real one but built entirely from synthetic labels,
    for shape-check tests that must never write to the repository and must never contain text
    a reader could mistake for a real ruling. `omit` drops an item's section entirely (the
    missing-item variant); `unrule` forces an item's body back to `NOT_YET_RULED_SENTINEL` even
    though every other item in the built record is synthetically ruled."""
    parts: list[str] = [
        (
            "# SYNTHETIC TEST RECORD -- in-memory only, never written to the repository, "
            "never a real ruling.\n"
        )
    ]
    for item_id in ITEM_IDS:
        if item_id in omit:
            continue
        parts.append(f"## {item_id} — {ITEM_TITLES[item_id]}\n")
        parts.append(f"**Presented in:** 21-REVIEW-PACKET.md § {item_id}\n")
        parts.append('**Question as asked:** "SYNTHETIC-QUESTION"\n')
        parts.append('**Options offered, in order:** "SYNTHETIC-OPTION"\n')
        parts.append("### Developer Ruling\n")
        if item_id in unrule:
            parts.append(NOT_YET_RULED_SENTINEL + "\n")
        else:
            parts.append(_synthetic_ruling_body(item_id) + "\n")
    parts.append("## Disposition derivation (orchestrator, mechanical)\n")
    parts.append("SYNTHETIC-DERIVATION\n")
    return "\n".join(parts)


# ---------------------------------------------------------------------------------------------
# Task 1: the skeleton's shape
# ---------------------------------------------------------------------------------------------


def test_the_checkpoint_record_names_the_twenty_pinned_items_exactly_once_in_order() -> None:
    text = _read_record()
    found = re.findall(r"^## (\S+) — ", text, re.MULTILINE)
    assert found == list(ITEM_IDS), found


def test_every_item_has_exactly_one_developer_ruling_section() -> None:
    text = _read_record()
    sections = _ruling_sections(text)
    assert set(sections) == set(ITEM_IDS), set(ITEM_IDS) - set(sections)

    total_ruling_headings = len(
        re.findall(r"^#{2,4} Developer Ruling[ \t]*$", text, re.MULTILINE)
    )
    assert total_ruling_headings == len(ITEM_IDS), total_ruling_headings


def test_every_ruling_section_is_unruled_or_carries_verbatim_provenance() -> None:
    """Holds on the committed skeleton (every body is exactly `NOT_YET_RULED_SENTINEL`, so no
    problem is possible) and is proven, by the two tests below, to actually fire on a malformed
    ruled body -- so this passing here is not vacuous."""
    assert _record_shape_problems(_read_record()) == []


def test_every_judgement_item_states_the_rows_it_covers_once_ruled() -> None:
    text = _read_record()
    sections = _ruling_sections(text)
    for item_id in sorted(_JUDGEMENT_ITEM_IDS):
        body = sections[item_id]
        if body.strip() == NOT_YET_RULED_SENTINEL:
            continue
        assert _ROWS_COVERED_LINE_RE.search(body), item_id


def test_the_record_shape_check_fires_on_a_ruling_without_provenance() -> None:
    """In-memory variants only -- this test never writes the record."""
    body_missing_provenance = (
        '**Option selected (verbatim):** "Approve"\n**Free-text notes (verbatim):** none'
    )
    problems = _ruling_body_problems("C1", body_missing_provenance)
    assert any("Provenance" in problem for problem in problems), problems

    body_missing_quoted_option = (
        "**Option selected (verbatim):** Approve\n"
        "**Free-text notes (verbatim):** none\n"
        "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session "
        "on 2026-01-01; not relayed through any subagent."
    )
    problems = _ruling_body_problems("C1", body_missing_quoted_option)
    assert any("Option selected" in problem for problem in problems), problems

    missing_item_record = _build_synthetic_record(omit=frozenset({"C1"}))
    problems = _record_shape_problems(missing_item_record)
    assert any(problem.startswith("C1: missing item section") for problem in problems), problems


def test_the_record_shape_check_accepts_a_fully_ruled_variant() -> None:
    """An in-memory variant only, built entirely from synthetic labels such as
    `"SYNTHETIC-OPTION"` -- never real option labels, so no test text here reads as a ruling."""
    synthetic = _build_synthetic_record()
    assert _record_shape_problems(synthetic) == []
    assert ruling_record_problems(synthetic) == []


def test_the_consumption_gate_reads_exactly_the_unruled_items_as_not_yet_ruled() -> None:
    """This plan's own refusal assertion for T-21-66: `ruling_record_problems`'s
    `RULING_SECTION_NOT_YET_RULED` results, over the committed record, name exactly the items
    `_unruled_item_ids` (an independent reading, never calling `ruling_record_problems` itself)
    also finds unruled. Holds with all twenty items unruled today, and -- proven in-memory below
    -- holds identically with none unruled, and with exactly one."""
    text = _read_record()
    problems = ruling_record_problems(text)
    unruled = _unruled_item_ids(text)
    expected = {
        f"RULING_SECTION_NOT_YET_RULED: {ITEM_IDS.index(item_id) + 1}" for item_id in unruled
    }
    assert set(problems) == expected
    assert len(problems) == len(expected)
    assert not any(
        problem.startswith(("NO_RULING_SECTION", "RULING_SECTION_EMPTY")) for problem in problems
    )

    fully_ruled = _build_synthetic_record()
    assert _unruled_item_ids(fully_ruled) == ()
    assert ruling_record_problems(fully_ruled) == []

    j3_unruled = _build_synthetic_record(unrule=frozenset({"J3"}))
    assert _unruled_item_ids(j3_unruled) == ("J3",)
    assert ITEM_IDS.index("J3") + 1 == 18
    assert ruling_record_problems(j3_unruled) == ["RULING_SECTION_NOT_YET_RULED: 18"]
