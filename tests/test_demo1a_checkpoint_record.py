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

import json
import re
from pathlib import Path
from typing import Final

from hayes_verify.demo1a_git_reader import read_blob_bytes
from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    blob_at_commit,
    ruling_record_problems,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_PHASE_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "21-contracts-the-contracts-review-gate"
)
RECORD_PATH: Final[Path] = _PHASE_DIR / "21-CHECKPOINT-CONTRACTS-REVIEW.md"
PACKET_PATH: Final[Path] = _PHASE_DIR / "21-REVIEW-PACKET.md"
_RECORD_REPO_RELATIVE_PATH: Final[str] = (
    ".planning/phases/21-contracts-the-contracts-review-gate/21-CHECKPOINT-CONTRACTS-REVIEW.md"
)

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


# ---------------------------------------------------------------------------------------------
# Task 2: the review packet's fidelity to the committed record
# ---------------------------------------------------------------------------------------------

RECON_PATH: Final[Path] = REPO_ROOT / "docs" / "demo1a" / "DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json"
RED_OBSERVATIONS_PATH: Final[Path] = _PHASE_DIR / "21-RED-OBSERVATIONS.md"
DECISION_RECORD_PATH: Final[Path] = _PHASE_DIR / "21-DECISION-RECORD.md"

# Tier selection is by `rows[].outcome.final_state` ONLY (D21-10). Never
# `rows[].judgement.technical_state` (reads `adapt` on 53 rows, J1's 41 plus J2's 12) and never
# `rows[].outcome.authority_blocked` (true on 157 rows).
_TIER_STATES: Final[dict[str, str]] = {
    "J1": "adapt",
    "J2": "blocked-pending-authority",
    "J3": "reference-only",
    "J4": "not-relevant",
}

_TOP_LEVEL_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## ", re.MULTILINE)

# Each quote is an exact substring of both `21-RED-OBSERVATIONS.md` and this item's own packet
# section -- test function names or a RED summary line, never prose that could drift.
_R_RED_QUOTES: Final[dict[str, str]] = {
    "R1": "test_the_outcome_enum_is_exactly_the_six_demo0_tokens",
    "R2": "test_an_evaluated_pass_citing_zero_evidence_records_is_rejected",
    "R3": "test_the_run_status_rule_is_load_bearing",
    "R4": "test_the_authority_gap_reason_rule_is_load_bearing",
    "R5": "17 failed, 85 passed in 1.07s",
}


def _read_red_observations() -> str:
    return RED_OBSERVATIONS_PATH.read_text(encoding="utf-8")


def _read_decision_record() -> str:
    return DECISION_RECORD_PATH.read_text(encoding="utf-8")


def _load_rows() -> list[dict]:
    return json.loads(RECON_PATH.read_text(encoding="utf-8"))["rows"]


def _section_span(text: str, item_id: str) -> tuple[int, int]:
    """The `[start, end)` character span of item `item_id`'s own `## <item_id> — ...` section,
    running to the next top-level `## ` heading or to the end of the text."""
    heading_re = re.compile(rf"^## {re.escape(item_id)} — ", re.MULTILINE)
    match = heading_re.search(text)
    assert match is not None, item_id
    start = match.start()
    rest = text[match.end() :]
    next_match = _TOP_LEVEL_HEADING_RE.search(rest)
    end = match.end() + next_match.start() if next_match else len(text)
    return start, end


def _packet_tier_paths(packet_text: str, tier: str) -> list[str]:
    """Every path named by tier `tier`'s own `### <tier>.<n> — `<path>`` headings (J1/J2) or
    `| <tier>.<n> | `<path>` | ...` index rows (J3/J4), sorted. Matches the exact shape
    `21-08-PLAN.md`'s own tier-selection verify script uses."""
    pattern = re.compile(
        rf"^(?:### |\| )({re.escape(tier)})\.[0-9]+ \S+ `([^`]+)`", re.MULTILINE
    )
    return sorted(match.group(2) for match in pattern.finditer(packet_text))


def _tier_selection_problems(packet_text: str, rows: list[dict]) -> list[str]:
    """Pure: one problem string per tier whose packet-listed paths disagree with the paths
    `rows[].outcome.final_state` names for that tier -- an extra, missing, duplicated or misfiled
    row is a problem. Empty over a faithful packet."""
    problems: list[str] = []
    for tier, state in _TIER_STATES.items():
        want = sorted(row["path"] for row in rows if row["outcome"]["final_state"] == state)
        got = _packet_tier_paths(packet_text, tier)
        if got == want:
            continue
        missing = sorted(set(want) - set(got))
        extra = sorted(set(got) - set(want))
        duplicated = sorted({path for path in got if got.count(path) > 1})
        problems.append(f"{tier}: missing={missing} extra={extra} duplicated={duplicated}")
    return problems


def _decision_record_recommendations() -> dict[str, str]:
    """Pure: D1..D7's own recommended alternative id, re-derived from `21-DECISION-RECORD.md`'s
    own `**Recommended alternative:** A<n>` line in each item's section -- never hand-typed, so a
    future edit to the decision record cannot silently drift from this check."""
    text = _read_decision_record()
    recommendations: dict[str, str] = {}
    for number in range(1, 8):
        item_id = f"D{number}"
        heading_re = re.compile(rf"^## D{number} — ", re.MULTILINE)
        match = heading_re.search(text)
        assert match is not None, item_id
        rest = text[match.end() :]
        next_match = re.search(r"^## D", rest, re.MULTILINE)
        end = match.end() + next_match.start() if next_match else len(text)
        section = text[match.start() : end]
        recommendation_match = re.search(r"\*\*Recommended alternative:\*\* (A[0-9]+)", section)
        assert recommendation_match is not None, item_id
        recommendations[item_id] = recommendation_match.group(1)
    return recommendations


def test_the_review_packet_tier_counts_are_the_pinned_measurement() -> None:
    packet = _read_packet()
    rows = _load_rows()
    expected_counts = {"J1": 41, "J2": 12, "J3": 225, "J4": 11}
    for tier, count in expected_counts.items():
        assert len(_packet_tier_paths(packet, tier)) == count, tier
        derived = sum(1 for row in rows if row["outcome"]["final_state"] == _TIER_STATES[tier])
        assert derived == count, tier


def test_the_review_packet_tiers_are_selected_by_outcome_final_state() -> None:
    packet = _read_packet()
    rows = _load_rows()
    assert _tier_selection_problems(packet, rows) == []

    # Non-vacuity leg: selecting by `judgement.technical_state == "adapt"` yields 53 paths --
    # J1's 41 plus J2's 12 -- proving this check can tell the two fields apart on the committed
    # record, rather than passing because the two selections happen to coincide.
    technical_adapt_paths = sorted(
        row["path"] for row in rows if row["judgement"]["technical_state"] == "adapt"
    )
    assert len(technical_adapt_paths) == 53
    j1_paths = _packet_tier_paths(packet, "J1")
    j2_paths = _packet_tier_paths(packet, "J2")
    assert sorted(j1_paths + j2_paths) == technical_adapt_paths


def test_the_review_packet_reproduces_every_read_in_full_row_verbatim() -> None:
    packet = _read_packet()
    rows = _load_rows()
    for tier, state in (("J1", "adapt"), ("J2", "blocked-pending-authority")):
        start, end = _section_span(packet, tier)
        section_text = packet[start:end]
        tier_rows = [row for row in rows if row["outcome"]["final_state"] == state]
        assert tier_rows, tier
        for row in tier_rows:
            assert f"`{row['path']}`" in section_text, row["path"]
            assert row["judgement"]["rationale"] in section_text, row["path"]


def test_the_review_packet_lists_every_grouped_row_exactly_once() -> None:
    packet = _read_packet()
    rows = _load_rows()
    for tier, state in (("J3", "reference-only"), ("J4", "not-relevant")):
        start, end = _section_span(packet, tier)
        section_text = packet[start:end]
        tier_rows = [row for row in rows if row["outcome"]["final_state"] == state]
        assert tier_rows, tier
        for row in tier_rows:
            token = f"`{row['path']}`"
            assert section_text.count(token) == 1, (tier, row["path"], section_text.count(token))


def test_the_review_packet_presents_every_checkpoint_item() -> None:
    packet = _read_packet()
    found = re.findall(r"^## (\S+) — ", packet, re.MULTILINE)
    assert found == list(ITEM_IDS), found


def test_every_result_rule_item_quotes_observed_red_evidence() -> None:
    packet = _read_packet()
    red = _read_red_observations()
    for item_id, quote in _R_RED_QUOTES.items():
        assert quote in red, (item_id, quote)
        start, end = _section_span(packet, item_id)
        assert quote in packet[start:end], (item_id, quote)


def test_every_decision_item_in_the_packet_matches_the_decision_record_recommendation() -> None:
    packet = _read_packet()
    recommendations = _decision_record_recommendations()
    assert set(recommendations) == {f"D{number}" for number in range(1, 8)}
    for item_id, alternative in recommendations.items():
        start, end = _section_span(packet, item_id)
        assert alternative in packet[start:end], (item_id, alternative)


def test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row() -> None:
    """In-memory variants only -- none of these tampered packets is ever written to disk."""
    packet = _read_packet()
    rows = _load_rows()

    # One J1 rationale truncated by one character.
    j1_rows = [row for row in rows if row["outcome"]["final_state"] == "adapt"]
    victim = j1_rows[0]
    original_rationale = victim["judgement"]["rationale"]
    truncated_rationale = original_rationale[:-1]
    start, end = _section_span(packet, "J1")
    tampered_section = packet[start:end].replace(original_rationale, truncated_rationale, 1)
    tampered_packet = packet[:start] + tampered_section + packet[end:]
    new_start, new_end = _section_span(tampered_packet, "J1")
    assert original_rationale not in tampered_packet[new_start:new_end]

    # One J3 row removed.
    j3_rows = [row for row in rows if row["outcome"]["final_state"] == "reference-only"]
    victim_j3 = j3_rows[0]
    start3, end3 = _section_span(packet, "J3")
    section3 = packet[start3:end3]
    row_line_re = re.compile(
        rf"^\| J3\.[0-9]+ \| `{re.escape(victim_j3['path'])}` \|.*$\n?", re.MULTILINE
    )
    assert row_line_re.search(section3) is not None, victim_j3["path"]
    removed_section3 = row_line_re.sub("", section3, count=1)
    assert removed_section3.count(f"`{victim_j3['path']}`") == 0

    # One J4 row duplicated.
    j4_rows = [row for row in rows if row["outcome"]["final_state"] == "not-relevant"]
    victim_j4 = j4_rows[0]
    start4, end4 = _section_span(packet, "J4")
    section4 = packet[start4:end4]
    row_match = re.search(
        rf"^\| J4\.[0-9]+ \| `{re.escape(victim_j4['path'])}` \|.*$", section4, re.MULTILINE
    )
    assert row_match is not None, victim_j4["path"]
    duplicated_section4 = (
        section4[: row_match.end()] + "\n" + row_match.group(0) + section4[row_match.end() :]
    )
    assert duplicated_section4.count(f"`{victim_j4['path']}`") == 2

    # One J2 row copied into J1 as `### J1.42` -- the technical-state selection error: this path
    # is already in J2 (blocked-pending-authority) but would now also appear in J1 (adapt).
    j2_rows = [row for row in rows if row["outcome"]["final_state"] == "blocked-pending-authority"]
    victim_j2 = j2_rows[0]
    _, j1_end = _section_span(packet, "J1")
    injected_heading = f"### J1.42 — `{victim_j2['path']}`\n\n"
    tampered_j1_packet = packet[:j1_end] + injected_heading + packet[j1_end:]
    problems = _tier_selection_problems(tampered_j1_packet, rows)
    assert any(problem.startswith("J1:") for problem in problems), problems


# ---------------------------------------------------------------------------------------------
# 21-09 Task 1: 20-UAT.md item 1 binds to the committed ruling record
# ---------------------------------------------------------------------------------------------

UAT_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "20-read-only-reconciliation-of-origin-main"
    / "20-UAT.md"
)

_ITEM_ONE_START_MARKER: Final[str] = (
    "### 1. Substantive correctness of the 289 judgements against the DEMO-1 charter"
)
_ITEM_TWO_START_MARKER: Final[str] = "### 2. Two questions never put to the developer"
_UAT_RULING_RECORD_MARKER: Final[str] = "**Ruling record ("
_UAT_SCOPE_MARKER: Final[str] = "**Scope of this ruling.**"
_UAT_SHA_RE: Final[re.Pattern[str]] = re.compile(r"\b[0-9a-f]{40}\b")
_UAT_J_BULLET_RE: Final[re.Pattern[str]] = re.compile(r"^- \*\*(J[1-5]) — ", re.MULTILINE)


def _read_uat() -> str:
    return UAT_PATH.read_text(encoding="utf-8")


def _uat_item_one_section(uat_text: str) -> str:
    """Pure: `uat_text`'s item 1 section, `[start, end)` bounded by the two `### ` markers that
    open items 1 and 2 -- the same span `21-09-PLAN.md`'s own pre-registered facts name."""
    start = uat_text.index(_ITEM_ONE_START_MARKER)
    end = uat_text.index(_ITEM_TWO_START_MARKER)
    return uat_text[start:end]


def _uat_item_one_ruling_record_sha(item_one_text: str) -> str:
    """The single 40-hex SHA in item 1's ruling paragraph. Asserts there is exactly one: more
    than one or none is a shape defect in the quote, never a value to guess between."""
    shas = _UAT_SHA_RE.findall(item_one_text)
    assert len(shas) == 1, shas
    return shas[0]


def _read_checkpoint_record_at_commit(commit: str) -> str:
    """The full text of the Phase 21 checkpoint record's blob at `commit`, read only through
    `blob_at_commit`/`read_blob_bytes` -- never `git show`, never a working-tree read."""
    blob = blob_at_commit(commit, _RECORD_REPO_RELATIVE_PATH, repository_root=REPO_ROOT)
    assert blob is not None, commit
    return read_blob_bytes(blob, repository_root=REPO_ROOT).decode("utf-8")


def _uat_j_blocks(item_one_text: str) -> dict[str, str]:
    """Pure: item 1's own J1-J5 bullet blocks, keyed by item id, bounded to the ruling-record
    paragraph -- between the `**Ruling record (` marker and the `**Scope of this ruling.**`
    marker (or the end of item 1's text if the scope marker is absent, e.g. before this plan's
    edit). Empty dict before the edit: no `**Ruling record (` marker exists yet."""
    if _UAT_RULING_RECORD_MARKER not in item_one_text:
        return {}
    start = item_one_text.index(_UAT_RULING_RECORD_MARKER)
    end = (
        item_one_text.index(_UAT_SCOPE_MARKER)
        if _UAT_SCOPE_MARKER in item_one_text
        else len(item_one_text)
    )
    section = item_one_text[start:end]

    starts = [(match.group(1), match.start()) for match in _UAT_J_BULLET_RE.finditer(section)]
    blocks: dict[str, str] = {}
    for position, (item_id, block_start) in enumerate(starts):
        block_end = starts[position + 1][1] if position + 1 < len(starts) else len(section)
        blocks[item_id] = section[block_start:block_end]
    return blocks


def _uat_item_one_quote_problems(item_one_text: str, record_text: str) -> list[str]:
    """Pure: one problem string per J1-J5 item whose UAT-quoted option, notes or (for J1-J4)
    rows-covered line does not appear verbatim, within that item's own bounded bullet block,
    exactly as the committed record's own `### Developer Ruling` body states it. Empty over a
    faithful quote of a fully ruled record."""
    record_sections = _ruling_sections(record_text)
    uat_blocks = _uat_j_blocks(item_one_text)
    problems: list[str] = []
    for item_id in ("J1", "J2", "J3", "J4", "J5"):
        block = uat_blocks.get(item_id, "")
        if not block:
            problems.append(f"{item_id}: no bullet block found in item 1")
            continue
        body = record_sections[item_id]

        option_match = _OPTION_LINE_RE.search(body)
        assert option_match is not None, item_id
        if option_match.group(0) not in block:
            problems.append(f"{item_id}: option not quoted verbatim")

        notes_match = _NOTES_LINE_RE.search(body)
        assert notes_match is not None, item_id
        if notes_match.group(0) not in block:
            problems.append(f"{item_id}: notes not quoted verbatim")

        if item_id in _JUDGEMENT_ITEM_IDS:
            rows_match = _ROWS_COVERED_LINE_RE.search(body)
            assert rows_match is not None, item_id
            if rows_match.group(0) not in block:
                problems.append(f"{item_id}: rows-covered line not quoted verbatim")
    return problems


def test_phase_twenty_uat_item_one_quotes_the_committed_ruling_record() -> None:
    """The binding T-21-74 mitigates: exactly one SHA in item 1's ruling paragraph, a record at
    that commit with no ruling problem, and every J1-J5 option/notes/rows-covered line quoted
    verbatim from that record within item 1's own bounded block for that item."""
    uat_text = _read_uat()
    item_one = _uat_item_one_section(uat_text)
    sha = _uat_item_one_ruling_record_sha(item_one)
    record_text = _read_checkpoint_record_at_commit(sha)
    assert ruling_record_problems(record_text) == []
    problems = _uat_item_one_quote_problems(item_one, record_text)
    assert problems == [], problems


def test_the_uat_binding_fires_on_an_altered_quote() -> None:
    """In-memory only: J3's quoted option in item 1 is corrupted by one character; the binding
    check must report a J3 problem, proving `test_phase_twenty_uat_item_one_quotes_the_committed
    _ruling_record` is not vacuously satisfied by any text containing a SHA."""
    uat_text = _read_uat()
    item_one = _uat_item_one_section(uat_text)
    sha = _uat_item_one_ruling_record_sha(item_one)
    record_text = _read_checkpoint_record_at_commit(sha)

    blocks = _uat_j_blocks(item_one)
    assert "J3" in blocks, blocks
    j3_block = blocks["J3"]
    option_line = _OPTION_LINE_RE.search(j3_block)
    assert option_line is not None, j3_block
    corrupted_line = option_line.group(0)[:-2] + 'X"'
    assert corrupted_line != option_line.group(0)
    corrupted_j3_block = j3_block.replace(option_line.group(0), corrupted_line, 1)
    corrupted_item_one = item_one.replace(j3_block, corrupted_j3_block, 1)

    problems = _uat_item_one_quote_problems(corrupted_item_one, record_text)
    assert any(problem.startswith("J3:") for problem in problems), problems
