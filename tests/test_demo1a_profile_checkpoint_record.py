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

**Two checks did not hold across the ruling, and were repaired by plan 23-08 before its Task 1.**
`23-07-PLAN.md:27` claims every check here holds before and after the ruling. Two did not, and
the defect was in this file, never in the record: `_ruled_variant`'s `unrule` argument *skipped*
an item rather than writing the unruled sentinel into it, so on a ruled record it left that item
**ruled**; and `test_the_gate_parser_and_the_record_parser_agree_on_every_item` asserted the
branch constant `PROFILE_NOT_APPROVED` instead of deriving the branch from the record it had just
parsed. Both now read the committed record and derive what they expect from it
(`_selected_options`, `_branch_from_record`). The record was not touched: a record whose content
does not suit a test is reported, never corrected (CLAUDE.md Section Never re-open a
genuinely-performed checkpoint).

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

from test_demo1a_profile_ancestry import PROFILE_RULING_RECORD_COMMIT

from hayes_verify import demo1a_git_reader as reader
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
# reader or by a text search over this repository. The branch-reachability legs below need real
# option labels; they take them from `gate.APPROVING_OPTIONS` and `gate.EMPTY_CANDIDATE_OPTIONS`
# at run time, so this file's own source still spells no offered label.
SYNTHETIC_OPTION: Final[str] = "SYNTHETIC-OPTION"

_ITEM_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## (\S+) — ", re.MULTILINE)
_RULING_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{2,4} Developer Ruling[ \t]*$")
_ANY_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{1,6} ")

# Carries a capture group so the same pattern serves the format check (`.search`, presence only)
# and this module's own verbatim reading of the label (`.findall`, used by `_selected_options`).
_OPTION_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r'^\*\*Option selected \(verbatim\):\*\* "(.+)"$', re.MULTILINE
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


def _selected_options(text: str) -> dict[str, str | None]:
    """Pure: each pinned item's verbatim selected label, read from `_ruling_sections` alone.

    Never calls `gate.ruled_options`: this is the independent second reading that item 7's
    agreement check compares against. `None` for an item whose body is exactly
    `NOT_YET_RULED_SENTINEL`, whose section is missing, or which carries other than exactly one
    quoted selection line.
    """
    sections = _ruling_sections(text)
    selected: dict[str, str | None] = {}
    for item_id in gate.RULING_ITEM_IDS:
        body = sections.get(item_id)
        if body is None or body.strip() == NOT_YET_RULED_SENTINEL:
            selected[item_id] = None
            continue
        found = _OPTION_LINE_RE.findall(body)
        selected[item_id] = found[0] if len(found) == 1 else None
    return selected


def _branch_from_record(text: str) -> str:
    """Pure: this module's own mechanical derivation of the branch, from `_selected_options` and
    the pins `gate.EMPTY_CANDIDATE_OPTIONS` and `gate.APPROVING_OPTIONS`.

    Exists so that item 7 expects *what the record says*, rather than a branch constant typed into
    this file. A pinned constant asserts the record's contents instead of the two parsers'
    agreement, and stops being true the moment the record is ruled -- which is exactly what
    happened to the `PROFILE_NOT_APPROVED` this replaces. Nothing here rules on anything: it reads
    a committed record and applies pinned sets to it.
    """
    selected = _selected_options(text)
    for item_id, empty_options in gate.EMPTY_CANDIDATE_OPTIONS.items():
        if selected[item_id] in empty_options:
            return gate.CANDIDATE_EMPTY
    approving = all(
        selected[item_id] in gate.APPROVING_OPTIONS[item_id] for item_id in gate.RULING_ITEM_IDS
    )
    if approving and not ruling_record_problems(text):
        return gate.PROFILE_APPROVED
    return gate.PROFILE_NOT_APPROVED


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


def _synthetic_ruling_body(
    *, option: str = SYNTHETIC_OPTION, provenance_date: str = "2026-01-01"
) -> str:
    """An in-memory, clearly-synthetic post-ruling body in the pinned format.

    `option` defaults to `SYNTHETIC_OPTION`. The branch-reachability legs pass a real label taken
    from the gate's own pinned sets at run time; the result never leaves this process and is never
    written to any file.
    """
    return "\n".join(
        [
            f'**Option selected (verbatim):** "{option}"',
            "**Free-text notes (verbatim):** none",
            (
                "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main "
                f"session on {provenance_date}; not relayed through any subagent."
            ),
        ]
    )


def _ruled_variant(
    text: str,
    *,
    unrule: frozenset[str] = frozenset(),
    options: dict[str, str] | None = None,
) -> str:
    """An in-memory copy of the committed record with every item's ruling body **rewritten**: to
    `NOT_YET_RULED_SENTINEL` for the items named in `unrule`, and otherwise to
    `_synthetic_ruling_body(option=...)` -- `options[item_id]` where given, `SYNTHETIC_OPTION`
    elsewhere.

    `unrule` writes the sentinel; it does not skip the item. Skipping was the original defect:
    against the unruled skeleton, leaving an item untouched happened to leave it unruled, so the
    two readings coincided by accident of the record's state. Against the ruled record the same
    skip leaves the item **ruled**, and `_unruled_item_ids` then reports nothing. Writing the
    sentinel makes the variant say what its name says whatever the record holds.

    Derived from the committed record rather than rebuilt from the pins, so it exercises the
    record as actually written -- its headings, its ordering and its section boundaries -- and
    never leaves this process.
    """
    labels = dict(options or {})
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
        body = (
            NOT_YET_RULED_SENTINEL
            if item_id in unrule
            else _synthetic_ruling_body(option=labels.get(item_id, SYNTHETIC_OPTION))
        )
        out[ruling_start + 1 : ruling_end] = ["", body, ""]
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
    `ruling_record_problems` -- also finds unruled.

    The expectation is derived from the record, so the check holds whatever the record's state:
    it held with all seven unruled, and holds today with all seven ruled and both readings empty.
    The in-memory legs below prove it is not vacuous, exercising none unruled and exactly one.
    """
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
    """For every item, `gate.ruled_options`'s label and `None` coincide with this module's own
    `_selected_options` reading -- two parsers, written independently, over the same text -- and
    `gate.profile_branch` equals `_branch_from_record`, this module's own derivation from the
    same record.

    No branch constant is asserted here. The branch expected is the one the committed record
    derives; the four in-memory legs below prove the derivation reaches all three branches, so a
    derivation that always answered the record's own branch would fail.
    """
    text = _read_record()
    options = gate.ruled_options(text)
    mine = _selected_options(text)
    sections = _ruling_sections(text)
    assert set(options) == set(gate.RULING_ITEM_IDS)
    for item_id in gate.RULING_ITEM_IDS:
        unruled_here = sections.get(item_id, "").strip() == NOT_YET_RULED_SENTINEL
        assert (options[item_id] is None) is unruled_here, item_id
        assert options[item_id] == mine[item_id], item_id

    assert gate.profile_branch(text) == _branch_from_record(text)

    ruled = _ruled_variant(text)
    ruled_options = gate.ruled_options(ruled)
    for item_id in gate.RULING_ITEM_IDS:
        assert ruled_options[item_id] == SYNTHETIC_OPTION, item_id
        assert _ruling_sections(ruled)[item_id].strip() != NOT_YET_RULED_SENTINEL, item_id

    # Non-vacuity: all three branches are reachable, and the two derivations agree on each. The
    # labels come from the gate's pinned sets at run time; none is spelled in this file, and no
    # variant is written anywhere.
    approving = {item_id: min(gate.APPROVING_OPTIONS[item_id]) for item_id in gate.RULING_ITEM_IDS}
    empty_o6 = min(gate.EMPTY_CANDIDATE_OPTIONS["O6"])
    reached = {
        gate.PROFILE_NOT_APPROVED: [ruled, _ruled_variant(text, unrule=frozenset(options))],
        gate.PROFILE_APPROVED: [_ruled_variant(text, options=approving)],
        gate.CANDIDATE_EMPTY: [_ruled_variant(text, options=approving | {"O6": empty_o6})],
    }
    for branch, variants in reached.items():
        for variant in variants:
            assert _branch_from_record(variant) == branch, branch
            assert gate.profile_branch(variant) == branch, branch
    assert len(reached) == 3


# ---------------------------------------------------------------------------------------------
# Task 2: the review packet's fidelity to the committed records
# ---------------------------------------------------------------------------------------------

CANDIDATE_PATH: Final[Path] = REPO_ROOT / "docs" / "demo1a" / "DEMO_1A_PROFILE_CANDIDATE.json"

# The six pre-registered membership rules, in plan 23-01's declared order. Independent of the
# candidate record: a rule silently dropped from the record is a problem, not a smaller set.
RULE_IDS: Final[tuple[str, ...]] = ("R0", "R1", "R2", "R2P", "R3", "R4")

# The four rules whose digest M2's question carries (the non-empty rules M2 offers).
_M2_RULES: Final[tuple[str, ...]] = ("R1", "R2", "R2P", "R3")

_QUESTIONS_HEADING: Final[str] = "## Questions as they will be asked"
_MAP_HEADING: Final[str] = "## The condition map at the pin"
_CROSSCHECK_HEADING: Final[str] = "## DEMO-0 cross-check (cross-check, not authority)"
_M2_HEADING: Final[str] = "## M2 — Non-empty membership rule and candidate set"
_ORIGIN_HEADING: Final[str] = "## Origin/main rows considered, none drawn on (D23-26)"

_OPTION_BULLET_RE: Final[re.Pattern[str]] = re.compile(r"^- (.+?) -- ", re.MULTILINE)
_MEMBER_BULLET_RE: Final[re.Pattern[str]] = re.compile(
    r"^- (EMS-CTRL-[0-9]{3}) \(([A-Z_]+)\)$", re.MULTILINE
)
_EXCLUDED_BULLET_RE: Final[re.Pattern[str]] = re.compile(
    r"^- (EMS-CTRL-[0-9]{3}): (.+)$", re.MULTILINE
)
_DIGEST_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Controls digest:\*\* (.+)$", re.MULTILINE
)
_M2_QUESTION_DIGEST_RE: Final[re.Pattern[str]] = re.compile(
    r"\b(R1|R2P|R2|R3) sha256:([0-9a-f]{64})\b"
)


def _load_candidate() -> dict:
    """The committed candidate record, read through the Phase 23 strict loader (override 29),
    never `json.loads` bare."""
    return gate.conditions.load_json_strictly(CANDIDATE_PATH.read_bytes())


def _span_to_next(text: str, start_marker: str, *prefixes: str) -> str:
    """The slice of `text` from `start_marker` to the next line starting with any of `prefixes`,
    or to the end. Asserts the marker appears exactly once."""
    assert text.count(start_marker) == 1, start_marker
    start = text.index(start_marker)
    rest = text[start + len(start_marker) :]
    ends = [
        match.start()
        for prefix in prefixes
        if (match := re.search(rf"^{re.escape(prefix)}", rest, re.MULTILINE)) is not None
    ]
    end = start + len(start_marker) + (min(ends) if ends else len(rest))
    return text[start:end]


def _item_question_block(packet_text: str, item_id: str) -> str:
    questions = _span_to_next(packet_text, _QUESTIONS_HEADING, "## ")
    return _span_to_next(questions, f"### {item_id}\n", "### ", "## ")


def _rule_block(packet_text: str, rule: str, candidate: dict) -> str:
    section = _span_to_next(packet_text, _M2_HEADING, "## V1")
    heading = f"### M2.{rule} — {candidate['rules'][rule]['member_count']} controls"
    return _span_to_next(section, heading, "### ")


def _packet_fidelity_problems(packet_text: str, candidate: dict) -> list[str]:
    """Pure: one problem string per item whose offered options, or per rule whose members,
    controls digest or excluded rows, disagree with the pins and the committed candidate record.
    Empty over a faithful packet; a dropped member, an altered digest character, a dropped
    blocking condition and a reordered option list each produce one."""
    problems: list[str] = []

    for item_id in gate.RULING_ITEM_IDS:
        block = _item_question_block(packet_text, item_id)
        offered = tuple(_OPTION_BULLET_RE.findall(block))
        if offered != gate.OFFERED_OPTIONS[item_id]:
            problems.append(f"{item_id}: options {offered} != {gate.OFFERED_OPTIONS[item_id]}")

    m2_block = _item_question_block(packet_text, "M2")
    found = dict(_M2_QUESTION_DIGEST_RE.findall(m2_block))
    want = {rule: candidate["rules"][rule]["controls_sha256"] for rule in _M2_RULES}
    if found != want:
        problems.append(f"M2: question digests {sorted(found.items())} != {sorted(want.items())}")

    for rule in RULE_IDS:
        entry = candidate["rules"][rule]
        block = _rule_block(packet_text, rule, candidate)
        excluded_marker = "#### Excluded"
        assert excluded_marker in block, rule
        head, tail = block.split(excluded_marker, 1)

        members = [match[0] for match in _MEMBER_BULLET_RE.findall(head)]
        if members != list(entry["members"]):
            problems.append(f"{rule}: members {members} != {list(entry['members'])}")

        digests = _DIGEST_LINE_RE.findall(head)
        want_digest = (
            "none (empty; no profile; never padded)"
            if entry["controls_sha256"] is None
            else f"sha256:{entry['controls_sha256']}"
        )
        if digests != [want_digest]:
            problems.append(f"{rule}: digest {digests} != [{want_digest!r}]")

        excluded = [
            {"control_id": control_id, "blocking": blocking}
            for control_id, blocking in _EXCLUDED_BULLET_RE.findall(tail)
        ]
        if excluded != list(entry["excluded"]):
            problems.append(
                f"{rule}: excluded rows {len(excluded)} against {len(entry['excluded'])} "
                "or differing in content"
            )

    return problems


def test_the_review_packet_presents_every_item_with_its_question_and_options_verbatim() -> None:
    """Every item's header, question and option labels appear in the packet exactly as the
    orchestrator will ask them; the labels equal `gate.OFFERED_OPTIONS`; M2's question carries
    exactly the committed candidate's four digests; and once an item has been asked, the record's
    own question equals the packet's. That last check is vacuous on the unruled skeleton by
    design, and binds the moment an item is asked."""
    packet = _read_packet()
    candidate = _load_candidate()

    for item_id in gate.RULING_ITEM_IDS:
        block = _item_question_block(packet, item_id)
        header = re.search(r"^\*\*Header:\*\* (.+)$", block, re.MULTILINE)
        assert header is not None, item_id
        assert len(header.group(1)) <= 12, (item_id, header.group(1))
        question = re.search(r"^\*\*Question:\*\* (.+)$", block, re.MULTILINE)
        assert question is not None, item_id
        assert tuple(_OPTION_BULLET_RE.findall(block)) == gate.OFFERED_OPTIONS[item_id], item_id
        assert len(gate.OFFERED_OPTIONS[item_id]) <= 4, item_id

    m2_digests = dict(_M2_QUESTION_DIGEST_RE.findall(_item_question_block(packet, "M2")))
    assert m2_digests == {rule: candidate["rules"][rule]["controls_sha256"] for rule in _M2_RULES}

    record = _read_record()
    for item_id in gate.RULING_ITEM_IDS:
        asked = gate.question_as_asked(record, item_id)
        if asked in (None, "NOT YET ASKED"):
            continue
        packet_question = re.search(
            r"^\*\*Question:\*\* (.+)$", _item_question_block(packet, item_id), re.MULTILINE
        )
        assert packet_question is not None, item_id
        assert asked == packet_question.group(1), item_id


def test_the_review_packet_lists_every_rule_with_its_members_and_digest() -> None:
    packet = _read_packet()
    candidate = _load_candidate()
    assert set(candidate["rules"]) == set(RULE_IDS)
    for rule in RULE_IDS:
        entry = candidate["rules"][rule]
        head = _rule_block(packet, rule, candidate).split("#### Excluded", 1)[0]
        assert [m[0] for m in _MEMBER_BULLET_RE.findall(head)] == list(entry["members"]), rule
        assert len(entry["members"]) == entry["member_count"], rule
        if entry["controls_sha256"] is None:
            assert "none (empty; no profile; never padded)" in head, rule
        else:
            assert f"**Controls digest:** sha256:{entry['controls_sha256']}" in head, rule
        assert entry["text"] in head, rule
    assert _packet_fidelity_problems(packet, candidate) == []


def test_the_review_packet_names_every_blocking_condition_of_every_excluded_control() -> None:
    packet = _read_packet()
    candidate = _load_candidate()
    total = 0
    for rule in RULE_IDS:
        entry = candidate["rules"][rule]
        tail = _rule_block(packet, rule, candidate).split("#### Excluded", 1)[1]
        rows = _EXCLUDED_BULLET_RE.findall(tail)
        assert [
            {"control_id": control_id, "blocking": blocking} for control_id, blocking in rows
        ] == list(entry["excluded"]), rule
        total += len(rows)
    assert [len(candidate["rules"][rule]["excluded"]) for rule in RULE_IDS] == [
        80,
        59,
        63,
        65,
        14,
        80,
    ]
    assert total == 361, total


def test_the_review_packet_places_the_demo0_crosscheck_beside_the_map_as_a_crosscheck_only() -> (
    None
):
    packet = _read_packet()
    assert packet.index(_CROSSCHECK_HEADING) > packet.index(_MAP_HEADING)
    section = _span_to_next(packet, _CROSSCHECK_HEADING, "## ")
    assert "cross-check, not authority" in _CROSSCHECK_HEADING
    assert "decides no status here" in section
    assert "nothing is resolved toward it" in section
    assert "DEMO_1A_PROFILE_DEMO0_CROSSCHECK.md" in section
    assert "Status disagreements: 0." in section
    assert "104" in section


def test_the_review_packet_records_every_considered_origin_main_row_and_draws_on_none() -> None:
    packet = _read_packet()
    section = _span_to_next(packet, _ORIGIN_HEADING, "## ")
    assert "schemas/effective_applicability_snapshot.schema.json" in section
    assert "46/34" in section
    assert "Neither is drawn on." in section
    assert "fresh developer question" in section
    rows = re.findall(r"^\| (.+?) \| (.+?) \|$", section, re.MULTILINE)
    data_rows = [row for row in rows if not set(row[0]) <= set("-| ")]
    assert len(data_rows) == 3, data_rows  # the header row plus the two considered rows
    assert all(cell.strip() for row in data_rows for cell in row), data_rows


def test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row() -> None:
    """In-memory variants only -- none of these tampered packets is ever written to disk."""
    packet = _read_packet()
    candidate = _load_candidate()
    assert _packet_fidelity_problems(packet, candidate) == []

    # Scoped to R2's own block: the same member line also appears in R1's and R3's lists, and a
    # whole-packet replace would tamper with whichever rule happens to come first.
    victim = candidate["rules"]["R2"]["members"][0]
    r2_block = _rule_block(packet, "R2", candidate)
    dropped = packet.replace(
        r2_block, r2_block.replace(f"- {victim} (EMS_REPOSITORY_EVIDENCE)\n", "", 1), 1
    )
    assert dropped != packet
    assert any(
        problem.startswith("R2: members")
        for problem in _packet_fidelity_problems(dropped, candidate)
    )

    digest = candidate["rules"]["R3"]["controls_sha256"]
    altered_digest = ("b" if digest[0] != "b" else "c") + digest[1:]
    altered = packet.replace(
        f"**Controls digest:** sha256:{digest}",
        f"**Controls digest:** sha256:{altered_digest}",
        1,
    )
    assert altered != packet
    assert any(
        problem.startswith("R3: digest")
        for problem in _packet_fidelity_problems(altered, candidate)
    )

    # Scoped to R1's own block for the same reason: R0 excludes all 80 controls, so the identical
    # excluded row appears earlier in the packet.
    excluded = candidate["rules"]["R1"]["excluded"][0]
    shortened = excluded["blocking"].rsplit("; ", 1)[0]
    assert shortened != excluded["blocking"]
    r1_block = _rule_block(packet, "R1", candidate)
    trimmed = packet.replace(
        r1_block,
        r1_block.replace(
            f"- {excluded['control_id']}: {excluded['blocking']}",
            f"- {excluded['control_id']}: {shortened}",
            1,
        ),
        1,
    )
    assert trimmed != packet
    assert any(
        problem.startswith("R1: excluded rows")
        for problem in _packet_fidelity_problems(trimmed, candidate)
    )

    block = _item_question_block(packet, "M1")
    bullets = re.findall(r"^- .+$", block, re.MULTILINE)
    assert len(bullets) == len(gate.OFFERED_OPTIONS["M1"])
    swapped_block = block.replace(bullets[0] + "\n" + bullets[1], bullets[1] + "\n" + bullets[0], 1)
    reordered = packet.replace(block, swapped_block, 1)
    assert reordered != packet
    assert any(
        problem.startswith("M1: options")
        for problem in _packet_fidelity_problems(reordered, candidate)
    )

    m2_digest = candidate["rules"]["R2P"]["controls_sha256"]
    stripped = packet.replace(f"R2P sha256:{m2_digest}, ", "", 1)
    assert stripped != packet
    assert any(
        problem.startswith("M2: question digests")
        for problem in _packet_fidelity_problems(stripped, candidate)
    )


# ---------------------------------------------------------------------------------------------
# 23-08 Task 1: the ruling outcome record is a derivation, and says what the record says
# ---------------------------------------------------------------------------------------------

OUTCOME_PATH: Final[Path] = _PHASE_DIR / "23-RULING-OUTCOME.md"

_BRANCH_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Branch \(mechanical\):\*\* (\S+)$", re.MULTILINE
)
# One item row of the outcome record's derivation table. The header row's `Item` and the
# separator row's dashes match neither the id column nor the pinned disposition vocabulary.
_OUTCOME_ROW_RE: Final[re.Pattern[str]] = re.compile(
    r"^\| ([A-Z][A-Z0-9]*) \| (.+?) \| (.+?) \| (APPROVING|NOT APPROVING|NOT ASKED) \|$",
    re.MULTILINE,
)

_NOT_ASKED: Final[str] = "NOT ASKED"


def _outcome_selection(cell: str) -> str | None:
    """The verbatim label an outcome-record selection cell carries, or `None` for `NOT ASKED`.

    A cell that is neither the sentinel nor a double-quoted label is a malformed row, reported by
    the assertion rather than silently read as `None`.
    """
    if cell == _NOT_ASKED:
        return None
    assert cell.startswith('"') and cell.endswith('"'), cell
    return cell[1:-1]


def test_the_ruling_outcome_record_matches_the_mechanical_branch() -> None:
    """T-23-73: `23-RULING-OUTCOME.md` reports exactly the branch `gate.profile_branch` derives
    over the committed record, and every item row carries that item's verbatim selection with the
    disposition the pinned approving sets give it -- or `NOT ASKED` for an item the record leaves
    unruled.

    The outcome record is a derivation an agent computed from a record the developer ruled. This
    test is what keeps it one: a branch or a disposition written there by hand, differing from
    what the record derives, fails here. It also compares the branch against
    `_branch_from_record`, this module's own independent derivation, so the outcome record is
    checked against two readings rather than against the gate alone.
    """
    record = _read_record()
    outcome = OUTCOME_PATH.read_text(encoding="utf-8")

    derived = gate.profile_branch(record)
    assert derived == _branch_from_record(record)
    assert _BRANCH_LINE_RE.findall(outcome) == [derived], outcome[:400]

    rows = _OUTCOME_ROW_RE.findall(outcome)
    assert [row[0] for row in rows] == list(gate.RULING_ITEM_IDS), [row[0] for row in rows]

    selections = gate.ruled_options(record)
    for item_id, selection_cell, _approving_cell, disposition in rows:
        selected = selections[item_id]
        assert _outcome_selection(selection_cell) == selected, item_id
        if selected is None:
            expected = _NOT_ASKED
        elif selected in gate.APPROVING_OPTIONS[item_id]:
            expected = "APPROVING"
        else:
            expected = "NOT APPROVING"
        assert disposition == expected, (item_id, selected)


# ---------------------------------------------------------------------------------------------
# 23-08 Task 2: the profile on disk is exactly what the committed ruling authorises
# ---------------------------------------------------------------------------------------------

# The item whose verbatim selection names the membership rule.
_RULE_ITEM: Final[str] = "M2"

# The date in a provenance line. 23-08-PLAN.md pins `on (<date>);` -- a semicolon immediately
# after the date, the shape 23-07-PLAN.md's template proposed. The committed record's provenance
# lines read `... on 2026-09-19 through the orchestrator's own AskUserQuestion call ...`, so the
# pinned pattern matches nothing at all. Measurement wins (23-01-PLAN.md override 13): the date is
# read at a word boundary, and the developer's record is not edited to suit a regular expression.
_PROVENANCE_DATE_RE: Final[re.Pattern[str]] = re.compile(r"\bon ([0-9]{4}-[0-9]{2}-[0-9]{2})\b")

PROFILE_ABSENT_ON_APPROVED: Final[str] = "PROFILE_ABSENT_ON_PROFILE_APPROVED"
PROFILE_PRESENT_WITHOUT_APPROVAL: Final[str] = "PROFILE_PRESENT_WITHOUT_APPROVAL"
PROFILE_NOT_STRICTLY_READABLE: Final[str] = "PROFILE_NOT_STRICTLY_READABLE"
PROFILE_CITES_ANOTHER_COMMIT: Final[str] = "PROFILE_CITES_ANOTHER_COMMIT"
PROFILE_NOT_THE_RULED_PROJECTION: Final[str] = "PROFILE_NOT_THE_RULED_PROJECTION"
PROFILE_DATE_NOT_IN_THE_RECORD: Final[str] = "PROFILE_DATE_NOT_IN_THE_RECORD"


def _approved_on_from_record(text: str) -> str | None:
    """The approval date, read from the date in the rule item's own provenance line in the record.

    `None` when that item has no single provenance line, or the line carries other than exactly
    one date. Nothing is defaulted: an unreadable date is a reported problem, never today's date.
    """
    body = _ruling_sections(text).get(_RULE_ITEM)
    if body is None:
        return None
    provenance = [line for line in body.splitlines() if _PROVENANCE_LINE_RE.match(line)]
    if len(provenance) != 1:
        return None
    found = _PROVENANCE_DATE_RE.findall(provenance[0])
    return found[0] if len(found) == 1 else None


def _profile_on_disk_problems(root: Path, record_text: str, candidate: dict) -> list[str]:
    """Every disagreement between what the committed ruling authorises and what lies at
    `gate.APPROVED_PROFILE_PATH` under `root`.

    Presence first: a profile present on any branch but `PROFILE_APPROVED`, or absent on that
    branch, is a problem by itself -- that is D23-09 and orchestrator decision 4 made mechanical,
    and it fires in both directions. Then, on the approved branch only, content: the document must
    read strictly, cite `PROFILE_RULING_RECORD_COMMIT`, and equal
    `gate.approved_profile_from_candidate` over the rule the record's own `M2` selection names,
    with the approval date the record's own provenance line carries. Nothing is recomputed from
    the profile itself, so a profile cannot vouch for its own contents.

    `root` is any directory: this repository, or a throwaway one under `tmp_path`.
    """
    problems: list[str] = []
    branch = gate.profile_branch(record_text)
    path = Path(root) / gate.APPROVED_PROFILE_PATH
    present = path.is_file()

    if present and branch != gate.PROFILE_APPROVED:
        problems.append(PROFILE_PRESENT_WITHOUT_APPROVAL)
    if not present and branch == gate.PROFILE_APPROVED:
        problems.append(PROFILE_ABSENT_ON_APPROVED)
    if not present or branch != gate.PROFILE_APPROVED:
        return problems

    try:
        on_disk = gate.conditions.load_json_strictly(path.read_bytes())
    except (OSError, ValueError, RecursionError):
        return [*problems, PROFILE_NOT_STRICTLY_READABLE]

    approved_on = _approved_on_from_record(record_text)
    if approved_on is None:
        return [*problems, PROFILE_DATE_NOT_IN_THE_RECORD]

    cited = None
    if isinstance(on_disk, dict):
        approval = on_disk.get("approval")
        if isinstance(approval, dict):
            ruling_record = approval.get("ruling_record")
            if isinstance(ruling_record, dict):
                cited = ruling_record.get("commit")
    if cited != PROFILE_RULING_RECORD_COMMIT:
        return [*problems, PROFILE_CITES_ANOTHER_COMMIT]

    rule = gate.RULE_BY_M2_OPTION[gate.ruled_options(record_text)[_RULE_ITEM]]
    expected = gate.approved_profile_from_candidate(
        candidate,
        rule=rule,
        ruling_record_commit=PROFILE_RULING_RECORD_COMMIT,
        approved_on=approved_on,
    )
    if on_disk != expected:
        problems.append(PROFILE_NOT_THE_RULED_PROJECTION)
    return problems


def test_the_profile_on_disk_matches_the_committed_branch() -> None:
    """T-23-72, over this repository: exactly what the developer's ruling authorises is on disk.

    On `PROFILE_APPROVED` that is one profile, the projection of the ruled rule, citing the pinned
    ruling commit, which the Phase 23 gate then consumes at HEAD. On either other branch it is no
    profile at all, and the `test -e` half of this assertion is what proves the absence.
    """
    record = _read_record()
    candidate = _load_candidate()
    branch = gate.profile_branch(record)

    assert _profile_on_disk_problems(REPO_ROOT, record, candidate) == []

    path = REPO_ROOT / gate.APPROVED_PROFILE_PATH
    assert path.is_file() is (branch == gate.PROFILE_APPROVED), branch
    if branch != gate.PROFILE_APPROVED:
        return

    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    loaded = gate.load_approved_profile(repository_root=REPO_ROOT, reachable_from=head)
    assert loaded == gate.conditions.load_json_strictly(path.read_bytes())
    assert loaded["approval"]["ruling_record"]["commit"] == PROFILE_RULING_RECORD_COMMIT
    assert loaded["approval"]["ruling_record"]["path"] == RECORD_PATH.relative_to(
        REPO_ROOT
    ).as_posix()
    rule = gate.RULE_BY_M2_OPTION[gate.ruled_options(record)[_RULE_ITEM]]
    assert len(loaded["controls"]) == candidate["rules"][rule]["member_count"]
    assert gate.conditions.profile_controls_digest(loaded["controls"]) == (
        candidate["rules"][rule]["controls_sha256"]
    )


def test_the_profile_on_disk_check_fires_on_a_planted_mismatch(tmp_path: Path) -> None:
    """Non-vacuity for the check above, on `tmp_path` roots only: no path under this repository is
    read or written here, and every record variant is in memory.

    Four plants, one per failure direction: an approving record with no profile; a non-approving
    record beside a planted profile; an approving record beside another rule's projection; and an
    approving record beside a profile citing some other commit.
    """
    record = _read_record()
    candidate = _load_candidate()

    approving = {item_id: min(gate.APPROVING_OPTIONS[item_id]) for item_id in gate.RULING_ITEM_IDS}
    approving_record = _ruled_variant(record, options=approving)
    assert gate.profile_branch(approving_record) == gate.PROFILE_APPROVED
    refusing_record = _ruled_variant(record)
    assert gate.profile_branch(refusing_record) == gate.PROFILE_NOT_APPROVED

    ruled_rule = gate.RULE_BY_M2_OPTION[approving[_RULE_ITEM]]
    approved_on = _approved_on_from_record(approving_record)
    assert approved_on is not None

    def _plant(name: str, profile: dict | None) -> Path:
        root = tmp_path / name
        (root / "docs" / "demo1a").mkdir(parents=True)
        if profile is not None:
            (root / gate.APPROVED_PROFILE_PATH).write_bytes(
                gate.contracts.canonical_json_bytes(profile)
            )
        return root

    def _projection(rule: str, commit: str) -> dict:
        return gate.approved_profile_from_candidate(
            candidate, rule=rule, ruling_record_commit=commit, approved_on=approved_on
        )

    faithful = _projection(ruled_rule, PROFILE_RULING_RECORD_COMMIT)
    faithful_root = _plant("faithful", faithful)
    assert _profile_on_disk_problems(faithful_root, approving_record, candidate) == []

    assert _profile_on_disk_problems(_plant("absent", None), approving_record, candidate) == [
        PROFILE_ABSENT_ON_APPROVED
    ]
    assert _profile_on_disk_problems(_plant("unruled", faithful), refusing_record, candidate) == [
        PROFILE_PRESENT_WITHOUT_APPROVAL
    ]

    other_rule = next(rule for rule in gate.RULE_BY_M2_OPTION.values() if rule != ruled_rule)
    wrong_rule = _projection(other_rule, PROFILE_RULING_RECORD_COMMIT)
    assert _profile_on_disk_problems(
        _plant("wrong-rule", wrong_rule), approving_record, candidate
    ) == [PROFILE_NOT_THE_RULED_PROJECTION]

    other_commit = ("b" if PROFILE_RULING_RECORD_COMMIT[0] != "b" else "c") + (
        PROFILE_RULING_RECORD_COMMIT[1:]
    )
    wrong_citation = _projection(ruled_rule, other_commit)
    assert _profile_on_disk_problems(
        _plant("wrong-citation", wrong_citation), approving_record, candidate
    ) == [PROFILE_CITES_ANOTHER_COMMIT]
