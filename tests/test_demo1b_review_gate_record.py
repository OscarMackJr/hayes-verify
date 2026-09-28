"""D29-11: the pinned gate constants and the fail-closed structural test family for Phase 29's
blocking contract-review gate -- two independent items (LIVE_TARGET, LIVE_PACKAGE), their
questions, offered option labels and consequence descriptions, all pinned by the planner so
nothing can be reworded at ask time, plus the packet's own constraint-table fidelity to the real
test functions and RED evidence this phase actually recorded.

**What this file proves, and what it cannot prove.** `29-CHECKPOINT-CONTRACTS-GATE.md` is a
skeleton: each item reads `NOT YET ASKED` / `NOT YET RULED`, written by an executor that rules on
nothing. This module proves the skeleton's *shape*: both items named exactly once, in order; each
item's ruling section unruled or, in an in-memory variant only, correctly shaped; the Phase 21
parser (`ruling_record_problems`) reading each unruled item as `RULING_SECTION_NOT_YET_RULED`, and
exactly one problem when only one item is ruled; no label, description or question carrying a
recommendation; every header at most twelve characters; the packet's Questions section reproducing
`29-REVIEW-PACKET.md`'s own questions verbatim (fidelity); and the packet's own
`Constraint | Named test | RED evidence` tables citing exactly the AST-derived test functions of
the phase's demo1b test files, each RED cell naming a real `29-RED-OBSERVATIONS.md` heading. None
of this proves a future ruling is *authentic* -- no test can. Authenticity is what the human
checkpoint itself is for (CLAUDE.md Section Human checkpoints); this module only proves the
record's *shape* is honest about which items have been ruled on and which have not, both before
and after a ruling.

**This module never writes the record, the packet or the ledger.** Every tampered, honest or
fully-ruled variant below is built in memory (either from the committed text or from a hand-built
synthetic record/packet/ledger) and discarded.

**Reuse note.** `_item_sections`, `_option_lines`, `_question_item_sections`,
`_record_asked_question`, `_record_offered_options_line`, `_ruling_body_problems`,
`_synthetic_ruling_body`, `ruled_selection` and `ruled_notes` are imported from
`test_demo1a_certification_gate_record` unchanged: each walks the record/packet grammar by regex
alone, with no reference to Phase 27's own fixed item-id set, so each already works over
`ITEM_IDS` here (confirmed generic before import, per this plan's own read_first instruction).
`_ruled_variant`, `_synthetic_record` and every packet/table fidelity helper below are local,
deliberately not imported, because their Phase 27/28 originals either take a `certification` dict
this gate has no equivalent of, or (the constraint-table walk) have no Phase 27/28 counterpart at
all -- this gate is the first to tie a packet's table to AST-derived test sets and a RED ledger.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_review_gate_record.py
"""

from __future__ import annotations

import ast
import hashlib
import re
from pathlib import Path
from typing import Final

from test_demo1a_certification_gate_record import (
    _item_sections,
    _option_lines,
    _question_item_sections,
    _record_asked_question,
    _record_offered_options_line,
    _ruling_body_problems,
    _synthetic_ruling_body,
    ruled_notes,
    ruled_selection,
)
from test_demo1b_live_assessment_package_schema import DECLARED_POINTERS

from hayes_verify.demo1a_git_reader import read_blob_bytes
from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    blob_at_commit,
    ruling_record_problems,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / "29-live-contracts-schema-widening"
RECORD_PATH: Final[Path] = PHASE_DIR / "29-CHECKPOINT-CONTRACTS-GATE.md"
PACKET_PATH: Final[Path] = PHASE_DIR / "29-REVIEW-PACKET.md"
LEDGER_PATH: Final[Path] = PHASE_DIR / "29-RED-OBSERVATIONS.md"

# ---------------------------------------------------------------------------------------------
# <gate_constants>: pinned by the planner under D29-11. Every string is exact; this module
# carries them verbatim and 29-REVIEW-PACKET.md reproduces them (fidelity, below).
# ---------------------------------------------------------------------------------------------

ITEM_IDS: Final[tuple[str, ...]] = ("LIVE_TARGET", "LIVE_PACKAGE")

ITEM_HEADERS: Final[dict[str, str]] = {"LIVE_TARGET": "Live target", "LIVE_PACKAGE": "Live package"}

ITEM_TITLES: Final[dict[str, str]] = {
    "LIVE_TARGET": "The DEMO-1B live target contract (LCONTRACT-02)",
    "LIVE_PACKAGE": "The DEMO-1B live assessment-package schema (LCONTRACT-01)",
}

QUESTIONS: Final[dict[str, str]] = {
    "LIVE_TARGET": (
        "Do you approve the DEMO-1B live target contract as committed? § LIVE_TARGET lists "
        "every constraint it admits or refuses, each with its named test and observed RED "
        "evidence. No option carries a preference. To amend it, choose Other and type the "
        "amendment; it is recorded verbatim. Your answer does not change how the other item is "
        "asked or recorded. (29-REVIEW-PACKET.md § LIVE_TARGET)"
    ),
    "LIVE_PACKAGE": (
        "Do you approve the DEMO-1B live assessment-package schema as committed? § LIVE_PACKAGE "
        "lists every constraint it admits or refuses, each with its named test and observed RED "
        "evidence. No option carries a preference. To amend it, choose Other and type the "
        "amendment; it is recorded verbatim. This item is asked and recorded whatever you ruled "
        "on LIVE_TARGET. (29-REVIEW-PACKET.md § LIVE_PACKAGE)"
    ),
}

OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    "LIVE_TARGET": ("Approve", "Reject"),
    "LIVE_PACKAGE": ("Approve", "Reject"),
}

# Keyed by item, then label (design decision, this plan's own <gate_constants>).
OPTION_DESCRIPTIONS: Final[dict[str, dict[str, str]]] = {
    "LIVE_TARGET": {
        "Approve": (
            "The live target contract is recorded as approved as committed, and Phase 30 may "
            "build the transport against it. No run is authorised by this answer: the run still "
            "waits for Phase 31's blocking go/no-go checkpoint."
        ),
        "Reject": (
            "The live target contract is recorded as rejected. Phase 30 does not start on it; a "
            "revised contract is reviewed again at its own blocking gate."
        ),
    },
    "LIVE_PACKAGE": {
        "Approve": (
            "The live assessment-package schema is recorded as approved as committed, and Phase "
            "30 may build the live providers against it. No run is authorised by this answer: "
            "the run still waits for Phase 31's blocking go/no-go checkpoint."
        ),
        "Reject": (
            "The live assessment-package schema is recorded as rejected. Phase 30 does not "
            "start on it; a revised schema is reviewed again at its own blocking gate."
        ),
    },
}

NEVER_AUTO_APPROVED_STATEMENTS: Final[tuple[str, ...]] = (
    "workflow.auto_advance",
    "workflow._auto_chain_active",
    "workflow.human_verify_mode",
    "D29-12",
    "halts and returns",
    "Committed alone, before any tracking write",
    "A partial ruling closes only what it covers",
)

PACKET_REQUIRED_HEADINGS: Final[tuple[str, ...]] = (
    "## Already ruled, not asked again",
    "## What is being reviewed",
    "## Questions as they will be asked",
    "## LIVE_TARGET",
    "## LIVE_PACKAGE",
)

PACKET_REQUIRED_STATEMENTS: Final[tuple[str, ...]] = (
    "Prepared by an agent. It rules on nothing.",
    "No option label carries a recommendation.",
    "27-CHECKPOINT-DEMO1B-GATE.md",
    "e92a5c7ad69653a36d3b977fa19e79033edbba5c",
    "42aa362c76980a934fbaa470e603b48c7ef4b0b7",
    "28-CHECKPOINT-W1-GATE.md",
    "68e88ab4f38139dca5d61cc6b36e20ed6d67c1ef",
    "v4.1-MILESTONE-START-RULINGS.md",
    "D29-01",
    "D29-12",
    "schemas/demo1a_target_contract.schema.json",
    "schemas/demo1a_assessment_package.schema.json",
    "schemas/demo1b_live_target_contract.schema.json",
    "schemas/demo1b_live_assessment_package.schema.json",
    "live_github_api:",
    "DEMO1B_LIVE_ASSESSMENT_PACKAGE",
    "DEMO1B_LIVE_TARGET_CONTRACT",
    "DEMO_1B_LIVE_SINGLE_RUN",
    "5a5aebce037d7072e54741e4ff6481387006fc413043013ae52a02543cd654d2",
    "3c8e99a0cd1b73bba8e62b5b1e3256bd686e85daf2c19e1c61ba4ce15ce90d6d",
    "No live action",
    "Phase 30 does not start until",
)

TABLE_LEAD_LINE: Final[str] = "**Every constraint, its named test and where it fired RED:**"
TABLE_HEADER_LINE: Final[str] = "| Constraint | Named test | RED evidence |"
TABLE_SEPARATOR_LINE: Final[str] = "|---|---|---|"
LEDGER_NAME: Final[str] = "29-RED-OBSERVATIONS.md"

ITEM_TEST_FILES: Final[dict[str, tuple[str, ...]]] = {
    "LIVE_TARGET": (
        "tests/test_demo1b_contracts.py",
        "tests/test_demo1b_live_target_contract_schema.py",
    ),
    "LIVE_PACKAGE": ("tests/test_demo1b_live_assessment_package_schema.py",),
}

# Grammar, redeclared locally rather than imported -- the helpers below (`_ruled_variant`,
# `_record_shape_problems`, `_synthetic_record`, `_drop_item_section`) are themselves local,
# mirroring `test_demo1a_w1_gate_record.py`'s own convention of the same name.
_ITEM_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## (\S+) — ", re.MULTILINE)
_RULING_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{2,4} Developer Ruling[ \t]*$")
_ANY_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{1,6} ")
_ROW_TEST_NAME_RE: Final[re.Pattern[str]] = re.compile(r"`test_[a-z0-9_]+`")
_PACKET_HEADER_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\s*(?:>\s*)?\*\*Header:\*\*\s*(.*)$")


def _read_record() -> str:
    return RECORD_PATH.read_text(encoding="utf-8")


def _read_packet() -> str:
    return PACKET_PATH.read_text(encoding="utf-8")


def _read_ledger() -> str:
    return LEDGER_PATH.read_text(encoding="utf-8")


def _normalise(text: str) -> str:
    """Pure: CRLF and bare CR normalised to LF. Never touches a file."""
    return text.replace("\r\n", "\n").replace("\r", "\n")


def _expected_options_line(item_id: str) -> str:
    """Pure: `item_id`'s `OFFERED_OPTIONS` labels, backtick-quoted and joined the way
    `_record_offered_options_line` reads them from a committed record."""
    return "; ".join(f"`{label}`" for label in OFFERED_OPTIONS[item_id])


def _record_shape_problems(text: str) -> list[str]:
    """Pure: every shape problem in `text`, over `ITEM_IDS`. A missing item is always a problem;
    an exactly-`NOT_YET_RULED_SENTINEL` body contributes none; any other body is checked by
    `_ruling_body_problems`. Mirrors Phase 27/28's own `_record_shape_problems`, scoped to
    `ITEM_IDS` instead of a certification-derived item set."""
    sections = _item_sections(text)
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


def _asked_item_problems(text: str) -> list[str]:
    """Pure: an asked item's recorded question equals `QUESTIONS[item]`; its recorded options
    equal `OFFERED_OPTIONS[item]` in order; a ruled item was asked; a ruled item's selection is an
    offered label or `Other`. `Other` whose notes are missing, `none`, `""` or whitespace-only is
    reported by the one combined check (WR-07 and R2-WR-04, 28-REVIEW.md/28-REVIEW-2.md, folded
    into a single leg here). Holds vacuously on the wholly-unasked, wholly-unruled skeleton."""
    problems: list[str] = []
    selections = ruled_selection(text)
    notes = ruled_notes(text)
    for item_id in ITEM_IDS:
        question = _record_asked_question(text, item_id)
        options_line = _record_offered_options_line(text, item_id)
        asked = question is not None
        if asked:
            if question != QUESTIONS[item_id]:
                problems.append(f"{item_id}: recorded question does not match QUESTIONS")
            if options_line != _expected_options_line(item_id):
                problems.append(f"{item_id}: recorded options do not match OFFERED_OPTIONS")
        selected = selections.get(item_id)
        if selected is not None:
            if not asked:
                problems.append(f"{item_id}: ruled but never recorded as asked")
            elif selected not in OFFERED_OPTIONS[item_id] and selected != "Other":
                problems.append(f"{item_id}: selection {selected!r} is not offered or Other")
            if selected == "Other" and not (notes.get(item_id) or "").strip():
                problems.append(f"{item_id}: selection 'Other' without free-text notes")
    return problems


def _synthetic_unruled_section(item_id: str) -> str:
    """A hand-built, in-memory-only `## <id> — ...` section in the pinned unruled skeleton
    grammar. Never written anywhere."""
    return "\n".join(
        [
            f"## {item_id} — {ITEM_TITLES[item_id]}",
            "",
            f"**Presented in:** 29-REVIEW-PACKET.md § {item_id}",
            "",
            "**Question as asked:** NOT YET ASKED",
            "",
            "**Options offered, in order:** NOT YET ASKED",
            "",
            "### Developer Ruling",
            "",
            NOT_YET_RULED_SENTINEL,
            "",
        ]
    )


def _synthetic_record() -> str:
    """An in-memory-only, fully-unruled record carrying both `ITEM_IDS`, in order, in the pinned
    skeleton grammar. Never written anywhere."""
    return "\n".join(_synthetic_unruled_section(item_id) for item_id in ITEM_IDS)


def _synthetic_asked_section(item_id: str) -> str:
    """A hand-built, in-memory-only `## <id> — ...` section with the item's pinned question and
    options recorded as asked, but not yet ruled. Never written anywhere."""
    return "\n".join(
        [
            f"## {item_id} — {ITEM_TITLES[item_id]}",
            "",
            f"**Presented in:** 29-REVIEW-PACKET.md § {item_id}",
            "",
            f"**Question as asked:** {QUESTIONS[item_id]}",
            "",
            f"**Options offered, in order:** {_expected_options_line(item_id)}",
            "",
            "### Developer Ruling",
            "",
            NOT_YET_RULED_SENTINEL,
            "",
        ]
    )


def _drop_item_section(text: str, item_id: str) -> str:
    """An in-memory copy of `text` with `item_id`'s whole `## <id> — ...` section removed."""
    lines = _normalise(text).split("\n")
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


def _ruled_variant(text: str, *, unrule: frozenset[str] = frozenset()) -> str:
    """An in-memory copy of `text` with every `ITEM_IDS` member's ruling body **rewritten**: to
    `NOT_YET_RULED_SENTINEL` for items named in `unrule`, and otherwise to
    `_synthetic_ruling_body()` (the `SYNTHETIC-OPTION` label). Mirrors Phase 27/28's own
    `_ruled_variant` scoped to `ITEM_IDS`. Never leaves this process."""
    lines = _normalise(text).split("\n")

    starts: dict[str, int] = {}
    for index, line in enumerate(lines):
        match = _ITEM_HEADING_RE.match(line)
        if match and match.group(1) in ITEM_IDS:
            starts[match.group(1)] = index

    item_starts = sorted(starts.items(), key=lambda pair: pair[1])
    out: list[str] = list(lines)
    for position in reversed(range(len(item_starts))):
        item_id, start = item_starts[position]
        end = item_starts[position + 1][1] if position + 1 < len(item_starts) else len(lines)
        ruling_start = next(
            (offset for offset in range(start, end) if _RULING_HEADING_RE.match(lines[offset])),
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
        body = NOT_YET_RULED_SENTINEL if item_id in unrule else _synthetic_ruling_body()
        out[ruling_start + 1 : ruling_end] = ["", body, ""]
    return "\n".join(out)


def _gate_packet_fidelity_problems(packet_text: str) -> list[str]:
    """Pure: every whole-line fidelity problem `packet_text` carries against the pinned gate
    constants, inside the compact `### <ID>` Questions-section body only. Empty over an honest
    packet. Never reads or writes any file itself."""
    problems: list[str] = []
    sections = _question_item_sections(packet_text)
    for item_id in ITEM_IDS:
        if item_id not in sections:
            problems.append(f"{item_id}: missing from the Questions section")
            continue
        body = sections[item_id]
        lines = _normalise(body).split("\n")
        header_line = f"**Header:** {ITEM_HEADERS[item_id]}"
        question_line = f"**Question:** {QUESTIONS[item_id]}"

        header_lines = [line for line in lines if line.startswith("**Header:**")]
        if header_lines != [header_line]:
            problems.append(f"{item_id}: **Header:** line is not exactly the pinned line")

        question_lines = [line for line in lines if line.startswith("**Question:**")]
        if question_lines != [question_line]:
            problems.append(f"{item_id}: **Question:** line is not exactly the pinned line")

        expected_lines = [
            f"- {label} -- {OPTION_DESCRIPTIONS[item_id][label]}"
            for label in OFFERED_OPTIONS[item_id]
        ]
        if _option_lines(body) != expected_lines:
            problems.append(f"{item_id}: option lines missing, altered or out of order")
    return problems


def _packet_header_problems(packet_text: str) -> list[str]:
    """R2-IN-05 (28-REVIEW-2.md), pure: every line of the whole packet matching a `**Header:**`
    marker -- indented or block-quoted included -- is at most twelve characters and one of
    `ITEM_HEADERS.values()`; there are exactly `len(ITEM_IDS)` such lines; a problem is reported
    when there are none. Scans the entire packet, not only the Questions section, so a stray
    header line placed anywhere else cannot escape it."""
    lines = _normalise(packet_text).split("\n")
    matches = [match for line in lines if (match := _PACKET_HEADER_LINE_RE.match(line))]
    problems: list[str] = []
    if not matches:
        problems.append("no **Header:** line found anywhere in the packet")
        return problems
    if len(matches) != len(ITEM_IDS):
        problems.append(
            f"expected exactly {len(ITEM_IDS)} **Header:** lines, found {len(matches)}"
        )
    for match in matches:
        value = match.group(1).strip()
        if len(value) > 12:
            problems.append(f"presented header {value!r} is longer than twelve characters")
        if value not in ITEM_HEADERS.values():
            problems.append(f"presented header {value!r} is not a pinned header")
    return problems


def _synthetic_gate_packet() -> str:
    """An in-memory-only, minimal packet carrying exactly what `_gate_packet_fidelity_problems`
    and `_packet_header_problems` check. Never written anywhere."""
    lines = [
        "Prepared by an agent. It rules on nothing.",
        "",
        "## Questions as they will be asked",
        "",
    ]
    for item_id in ITEM_IDS:
        lines.append(f"### {item_id}")
        lines.append("")
        lines.append(f"**Header:** {ITEM_HEADERS[item_id]}")
        lines.append("")
        lines.append(f"**Question:** {QUESTIONS[item_id]}")
        lines.append("")
        for label in OFFERED_OPTIONS[item_id]:
            lines.append(f"- {label} -- {OPTION_DESCRIPTIONS[item_id][label]}")
        lines.append("")
    return "\n".join(lines)


def _drop_question_item(packet_text: str, item_id: str) -> str:
    """An in-memory copy of `packet_text` with `item_id`'s whole compact `### <id>` block, inside
    the Questions section, removed."""
    lines = packet_text.split("\n")
    start = next(index for index, line in enumerate(lines) if line == f"### {item_id}")
    end = len(lines)
    for index in range(start + 1, len(lines)):
        if lines[index].startswith("### "):
            end = index
            break
    return "\n".join(lines[:start] + lines[end:])


def _test_function_names(source: str) -> frozenset[str]:
    """Pure: every top-level `def test_*` name in `source`, by `ast.parse`. Raises `SyntaxError`
    on unparseable input rather than returning a partial set -- a fail-closed AST walk, not a
    regex approximation."""
    tree = ast.parse(source)
    return frozenset(
        node.name
        for node in ast.iter_child_nodes(tree)
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
    )


def _expected_tests() -> dict[str, frozenset[str]]:
    """Pure over disk state: the union of top-level `test_*` function names declared in each
    item's `ITEM_TEST_FILES`, read fresh from disk on every call."""
    result: dict[str, frozenset[str]] = {}
    for item_id, file_names in ITEM_TEST_FILES.items():
        names: set[str] = set()
        for file_name in file_names:
            source = (REPO_ROOT / file_name).read_text(encoding="utf-8")
            names |= _test_function_names(source)
        result[item_id] = frozenset(names)
    return result


def _ledger_headings(ledger_text: str) -> frozenset[str]:
    """Pure: every whole `## ` heading line's text (without the `## ` prefix) in `ledger_text`."""
    return frozenset(re.findall(r"^## (.+)$", _normalise(ledger_text), re.MULTILINE))


def _material_section(packet_text: str, item_id: str) -> str | None:
    """Pure: the lines after the whole line `## <item_id>` up to the next line starting `## `, or
    `None` when that heading is not found exactly once."""
    lines = _normalise(packet_text).split("\n")
    heading = f"## {item_id}"
    starts = [index for index, line in enumerate(lines) if line == heading]
    if len(starts) != 1:
        return None
    start = starts[0]
    end = next(
        (index for index in range(start + 1, len(lines)) if lines[index].startswith("## ")),
        len(lines),
    )
    return "\n".join(lines[start + 1 : end])


def _constraint_table_problems(
    packet_text: str, ledger_text: str, expected: dict[str, frozenset[str]]
) -> list[str]:
    """Pure: every fidelity problem the packet's per-item constraint table carries against
    `expected` (AST-derived) and `ledger_text`'s own headings. Fail-closed: an empty `packet_text`
    reports both items missing, an empty `ledger_text` is its own problem, an empty
    `expected[item]` is its own problem, and no branch below ever treats unparseable table text as
    zero problems."""
    problems: list[str] = []
    ledger_headings = _ledger_headings(ledger_text)
    if not ledger_headings:
        problems.append("ledger: no '## ' heading found")

    for item_id in ITEM_IDS:
        expected_names = expected.get(item_id, frozenset())
        if not expected_names:
            problems.append(f"{item_id}: expected test set is empty")

        section = _material_section(packet_text, item_id)
        if section is None:
            problems.append(f"{item_id}: missing material section")
            continue

        lead_count = section.count(TABLE_LEAD_LINE)
        if lead_count != 1:
            problems.append(f"{item_id}: TABLE_LEAD_LINE occurs {lead_count} times, expected 1")
            continue

        after_lead = section[section.index(TABLE_LEAD_LINE) + len(TABLE_LEAD_LINE) :].split("\n")
        cursor = 0
        while cursor < len(after_lead) and after_lead[cursor].strip() == "":
            cursor += 1
        if cursor >= len(after_lead) or after_lead[cursor] != TABLE_HEADER_LINE:
            problems.append(f"{item_id}: TABLE_HEADER_LINE not found where expected")
            continue
        cursor += 1
        if cursor >= len(after_lead) or after_lead[cursor] != TABLE_SEPARATOR_LINE:
            problems.append(f"{item_id}: TABLE_SEPARATOR_LINE not found where expected")
            continue
        cursor += 1

        row_lines: list[str] = []
        while cursor < len(after_lead) and after_lead[cursor].startswith("|"):
            row_lines.append(after_lead[cursor])
            cursor += 1
        if not row_lines:
            problems.append(f"{item_id}: no table rows found")
            continue

        cited_names: set[str] = set()
        for row in row_lines:
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            if len(cells) != 3:
                problems.append(
                    f"{item_id}: row does not split into exactly three cells: {row!r}"
                )
                continue
            _constraint_cell, test_cell, red_cell = cells

            names_in_cell = _ROW_TEST_NAME_RE.findall(test_cell)
            stripped = _ROW_TEST_NAME_RE.sub("", test_cell).replace(", ", "")
            if stripped.strip() != "":
                problems.append(
                    f"{item_id}: Named test cell holds text beyond names: {test_cell!r}"
                )
            if not names_in_cell:
                problems.append(f"{item_id}: Named test cell holds no name: {test_cell!r}")
            for quoted in names_in_cell:
                name = quoted.strip("`")
                cited_names.add(name)
                if name not in expected_names:
                    problems.append(f"{item_id}: unknown test {name!r}")

            for part in red_cell.split("; "):
                match = re.fullmatch(rf"`{re.escape(LEDGER_NAME)}` § (.+)", part)
                if match is None:
                    problems.append(f"{item_id}: bad RED cite {part!r}")
                    continue
                if match.group(1) not in ledger_headings:
                    problems.append(
                        f"{item_id}: RED cite heading not found in ledger: {match.group(1)!r}"
                    )

        for name in sorted(expected_names - cited_names):
            problems.append(f"{item_id}: uncited test {name!r}")

    return problems


def _synthetic_constraint_packet(expected: dict[str, frozenset[str]], heading: str) -> str:
    """An in-memory-only, honest packet carrying one table row per name in each `expected[item]`,
    each citing `heading` in `LEDGER_NAME`. Never written anywhere."""
    lines: list[str] = []
    for item_id in ITEM_IDS:
        lines.append(f"## {item_id}")
        lines.append("")
        lines.append(TABLE_LEAD_LINE)
        lines.append("")
        lines.append(TABLE_HEADER_LINE)
        lines.append(TABLE_SEPARATOR_LINE)
        for name in sorted(expected.get(item_id, frozenset())):
            lines.append(f"| constraint for {name} | `{name}` | `{LEDGER_NAME}` § {heading} |")
        lines.append("")
    return "\n".join(lines)


def _synthetic_ledger(heading: str) -> str:
    """An in-memory-only ledger carrying exactly one `## ` heading. Never written anywhere."""
    return f"## {heading}\n\nSynthetic RED evidence, in memory only.\n"


# ---------------------------------------------------------------------------------------------
# The nineteen tests
# ---------------------------------------------------------------------------------------------


def test_checkpoint_record_names_both_items_exactly_once_in_order() -> None:
    raw_bytes = RECORD_PATH.read_bytes()
    assert b"\r" not in raw_bytes
    text = raw_bytes.decode("utf-8")
    found = _ITEM_HEADING_RE.findall(text)
    assert found == list(ITEM_IDS), found
    for item_id in ITEM_IDS:
        heading = f"## {item_id} — {ITEM_TITLES[item_id]}"
        assert text.count(heading + "\n") == 1, item_id


def test_checkpoint_every_item_has_exactly_one_developer_ruling_section() -> None:
    text = _read_record()
    sections = _item_sections(text)
    assert set(sections) == set(ITEM_IDS), set(ITEM_IDS) - set(sections)
    total = len(re.findall(r"^#{2,4} Developer Ruling[ \t]*$", text, re.MULTILINE))
    assert total == len(ITEM_IDS)


def test_checkpoint_every_ruling_section_is_unruled_or_carries_verbatim_provenance() -> None:
    """Holds on the committed skeleton -- every body is exactly `NOT_YET_RULED_SENTINEL`, so no
    problem is possible -- and will hold unchanged once the orchestrator writes the rulings. The
    next test proves it actually fires on a malformed ruled body, so passing here is not vacuous."""
    assert _record_shape_problems(_read_record()) == []


def test_checkpoint_record_shape_check_fires_on_a_malformed_ruled_record() -> None:
    """WR-06 (28-REVIEW.md): whole in-memory records, routed through `_record_shape_problems`
    itself -- the function the committed-record test calls -- so a mutant that skips every
    non-empty ruling body goes red. Never reads or writes any committed file."""
    honest_unruled = _synthetic_record()
    assert _record_shape_problems(honest_unruled) == []

    ruled = _ruled_variant(honest_unruled)
    assert '"SYNTHETIC-OPTION"' in ruled
    assert _record_shape_problems(ruled) == []

    missing_provenance = ruled.replace("**Provenance:**", "**Source:**", 1)
    assert missing_provenance != ruled
    problems = _record_shape_problems(missing_provenance)
    assert any(p.startswith("LIVE_TARGET") and "Provenance" in p for p in problems), problems

    unquoted_option = ruled.replace('"SYNTHETIC-OPTION"', "SYNTHETIC-OPTION", 1)
    assert unquoted_option != ruled
    problems = _record_shape_problems(unquoted_option)
    assert any(p.startswith("LIVE_TARGET") and "Option selected" in p for p in problems), problems

    missing_notes = ruled.replace("**Free-text notes (verbatim):** none", "", 1)
    assert missing_notes != ruled
    problems = _record_shape_problems(missing_notes)
    assert any(p.startswith("LIVE_TARGET") and "Free-text notes" in p for p in problems), problems

    dropped = _drop_item_section(honest_unruled, "LIVE_TARGET")
    problems = _record_shape_problems(dropped)
    assert any(p.startswith("LIVE_TARGET: missing item section") for p in problems), problems

    empty_problems = set(_record_shape_problems(""))
    assert empty_problems == {f"{item_id}: missing item section" for item_id in ITEM_IDS}


def test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled() -> None:
    """`ruling_record_problems`, over the committed record, reports one
    `RULING_SECTION_NOT_YET_RULED` per item still unruled there, in order, and nothing else. On
    the fully-unruled and fully-ruled in-memory copies it reports every item and none. With
    exactly one item ruled, it reports exactly the other (D29-11: LIVE_TARGET and LIVE_PACKAGE are
    independent)."""
    text = _read_record()
    selections = ruled_selection(text)

    problems = ruling_record_problems(text)
    expected = {
        f"RULING_SECTION_NOT_YET_RULED: {index + 1}"
        for index, item_id in enumerate(ITEM_IDS)
        if selections.get(item_id) is None
    }
    assert set(problems) == expected
    assert len(problems) == len(expected)
    assert not any(
        problem.startswith(("NO_RULING_SECTION", "RULING_SECTION_EMPTY")) for problem in problems
    )

    fully_unruled = _ruled_variant(text, unrule=frozenset(ITEM_IDS))
    assert set(ruling_record_problems(fully_unruled)) == {
        f"RULING_SECTION_NOT_YET_RULED: {index + 1}" for index in range(len(ITEM_IDS))
    }

    fully_ruled = _ruled_variant(text)
    assert ruling_record_problems(fully_ruled) == []

    only_target_ruled = _ruled_variant(text, unrule=frozenset({"LIVE_PACKAGE"}))
    assert ruling_record_problems(only_target_ruled) == ["RULING_SECTION_NOT_YET_RULED: 2"]

    only_package_ruled = _ruled_variant(text, unrule=frozenset({"LIVE_TARGET"}))
    assert ruling_record_problems(only_package_ruled) == ["RULING_SECTION_NOT_YET_RULED: 1"]


def test_checkpoint_every_asked_item_records_its_pinned_question_and_options() -> None:
    """Holds vacuously on the committed skeleton (nothing is asked yet) and will hold unchanged
    once the orchestrator writes the rulings, since it only checks items actually asked."""
    assert _asked_item_problems(_read_record()) == []


def test_checkpoint_asked_item_check_fires_on_an_altered_question_or_label() -> None:
    """In-memory only. Never reads or writes the committed record."""
    honest = "\n".join(_synthetic_asked_section(item_id) for item_id in ITEM_IDS)
    assert _asked_item_problems(honest) == []

    altered_question = honest.replace(QUESTIONS["LIVE_TARGET"], "An altered question.", 1)
    assert altered_question != honest
    assert _asked_item_problems(altered_question) != []

    altered_label = honest.replace("Approve", "Approved", 1)
    assert altered_label != honest
    assert _asked_item_problems(altered_label) != []

    ruled_but_never_asked = _ruled_variant(_synthetic_record(), unrule=frozenset({"LIVE_PACKAGE"}))
    problems = _asked_item_problems(ruled_but_never_asked)
    assert any("never recorded as asked" in problem for problem in problems), problems


def test_checkpoint_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other() -> None:
    """WR-07 and R2-WR-04 (28-REVIEW.md/28-REVIEW-2.md) negative controls, in memory only: an
    asked item ruled with a label never offered is reported for both items; an asked item ruled
    `Other` with notes `none`, `""` or `" "` is reported for both items; `Other` carrying its
    free-text notes is not."""
    asked = "\n".join(_synthetic_asked_section(item_id) for item_id in ITEM_IDS)
    unoffered = _ruled_variant(asked)
    assert unoffered.count('"SYNTHETIC-OPTION"') == len(ITEM_IDS)
    problems = _asked_item_problems(unoffered)
    assert sum("is not offered or Other" in problem for problem in problems) == 2, problems

    bare_other = unoffered.replace('"SYNTHETIC-OPTION"', '"Other"')
    for empty_notes in ("none", '""', '" "'):
        variant = bare_other.replace(
            "**Free-text notes (verbatim):** none",
            f"**Free-text notes (verbatim):** {empty_notes}",
        )
        problems = _asked_item_problems(variant)
        assert sum("without free-text notes" in problem for problem in problems) == 2, (
            empty_notes,
            problems,
        )
        assert not any("is not offered" in problem for problem in problems), problems

    other_with_notes = bare_other.replace(
        "**Free-text notes (verbatim):** none",
        '**Free-text notes (verbatim):** "a synthetic free-text answer"',
    )
    assert other_with_notes != bare_other
    assert _asked_item_problems(other_with_notes) == []


def test_checkpoint_no_label_description_or_question_carries_a_recommendation() -> None:
    for item_id in ITEM_IDS:
        for label in OFFERED_OPTIONS[item_id]:
            assert not re.search(r"(?i)recommend", label), label
        assert not re.search(r"(?i)recommend", QUESTIONS[item_id]), item_id
        for label, description in OPTION_DESCRIPTIONS[item_id].items():
            assert not re.search(r"(?i)recommend", description), (item_id, label)
    assert "(Recommended)" not in _read_packet()
    assert "(Recommended)" not in _read_record()


def test_checkpoint_every_header_is_at_most_twelve_characters() -> None:
    for item_id in ITEM_IDS:
        header = ITEM_HEADERS[item_id]
        assert len(header) <= 12, (item_id, header)


def test_checkpoint_record_states_it_is_never_auto_approvable() -> None:
    text = _read_record()
    for statement in NEVER_AUTO_APPROVED_STATEMENTS:
        assert statement in text, statement


def test_checkpoint_packet_opens_prepared_by_an_agent_ruling_on_nothing() -> None:
    raw_bytes = PACKET_PATH.read_bytes()
    assert b"\r" not in raw_bytes
    packet_text = raw_bytes.decode("utf-8")
    first_paragraph = packet_text.split("\n\n", 1)[0]
    assert "Prepared by an agent. It rules on nothing." in first_paragraph


def test_checkpoint_packet_presents_both_items_verbatim() -> None:
    packet_text = _read_packet()
    sections = _question_item_sections(packet_text)
    assert set(sections) == set(ITEM_IDS), set(ITEM_IDS) - set(sections)
    assert _gate_packet_fidelity_problems(packet_text) == []
    for item_id, body in sections.items():
        assert not re.search(r"(?i)recommend", body), item_id
        assert "%" not in body, item_id


def test_checkpoint_packet_fidelity_check_fires_on_a_dropped_or_altered_row() -> None:
    """In memory. Nothing here reads or writes the committed packet."""
    honest = _synthetic_gate_packet()
    assert _gate_packet_fidelity_problems(honest) == []

    dropped = _drop_question_item(honest, "LIVE_TARGET")
    dropped_problems = _gate_packet_fidelity_problems(dropped)
    assert any("LIVE_TARGET" in problem for problem in dropped_problems), dropped_problems

    altered_description = honest.replace(
        OPTION_DESCRIPTIONS["LIVE_TARGET"]["Reject"],
        "An altered description that does not match the pinned one.",
        1,
    )
    assert altered_description != honest
    assert _gate_packet_fidelity_problems(altered_description) != []

    reordered_lines = [
        f"- {label} -- {OPTION_DESCRIPTIONS['LIVE_TARGET'][label]}"
        for label in OFFERED_OPTIONS["LIVE_TARGET"]
    ]
    line_a, line_b = reordered_lines[0], reordered_lines[1]
    reordered = honest.replace(f"{line_a}\n{line_b}", f"{line_b}\n{line_a}", 1)
    assert reordered != honest
    assert _gate_packet_fidelity_problems(reordered) != []


def test_checkpoint_every_packet_header_is_at_most_twelve_characters() -> None:
    assert _packet_header_problems(_read_packet()) == []


def test_checkpoint_packet_fidelity_check_fires_on_appended_header_or_question_text() -> None:
    """WR-08 (28-REVIEW.md) negative controls, in memory: text appended to a header line, or to a
    question line, is reported by `_gate_packet_fidelity_problems`; a second header line likewise.
    An indented or block-quoted stray `**Header:** Other` line elsewhere in the packet, and a
    packet with no header line at all, are each reported by `_packet_header_problems` (R2-IN-05,
    28-REVIEW-2.md)."""
    honest = _synthetic_gate_packet()
    header_line = f"**Header:** {ITEM_HEADERS['LIVE_TARGET']}"
    question_line = f"**Question:** {QUESTIONS['LIVE_TARGET']}"

    long_header = honest.replace(header_line, f"{header_line} and live run", 1)
    assert long_header != honest
    problems = _gate_packet_fidelity_problems(long_header)
    assert any("**Header:**" in problem for problem in problems), problems

    appended_question = honest.replace(question_line, f"{question_line} Proceeding is wise.", 1)
    assert appended_question != honest
    problems = _gate_packet_fidelity_problems(appended_question)
    assert any("**Question:**" in problem for problem in problems), problems

    second_header = honest.replace(header_line, f"{header_line}\n\n**Header:** Other", 1)
    problems = _gate_packet_fidelity_problems(second_header)
    assert any("**Header:**" in problem for problem in problems), problems

    indented = f"{honest}\n  **Header:** Other\n"
    assert _packet_header_problems(indented) != []

    block_quoted = f"{honest}\n> **Header:** Other\n"
    assert _packet_header_problems(block_quoted) != []

    no_header = honest.replace(header_line, "", 1).replace(
        f"**Header:** {ITEM_HEADERS['LIVE_PACKAGE']}", "", 1
    )
    assert _packet_header_problems(no_header) != []


def test_checkpoint_packet_carries_every_required_statement() -> None:
    packet_text = _read_packet()
    for heading in PACKET_REQUIRED_HEADINGS:
        assert re.search(rf"^{re.escape(heading)}$", packet_text, re.MULTILINE), heading
    for statement in PACKET_REQUIRED_STATEMENTS:
        assert statement in packet_text, statement
    for pointer in DECLARED_POINTERS:
        assert pointer in packet_text, pointer


def test_checkpoint_packet_constraint_tables_name_exactly_the_phase_29_schema_tests() -> None:
    packet_text = _read_packet()
    ledger_text = _read_ledger()
    expected = _expected_tests()
    assert _constraint_table_problems(packet_text, ledger_text, expected) == []
    assert len(expected["LIVE_TARGET"]) == 31
    assert len(expected["LIVE_PACKAGE"]) == 20

    def _def_line_count(file_name: str) -> int:
        source = (REPO_ROOT / file_name).read_text(encoding="utf-8")
        return len(re.findall(r"^def test_", source, re.MULTILINE))

    target_count = sum(_def_line_count(name) for name in ITEM_TEST_FILES["LIVE_TARGET"])
    package_count = sum(_def_line_count(name) for name in ITEM_TEST_FILES["LIVE_PACKAGE"])
    assert target_count == 31
    assert package_count == 20


def test_checkpoint_constraint_table_check_fires_on_a_fabricated_dropped_or_unparseable_table() -> (
    None
):
    """On `_synthetic_constraint_packet`, in memory only: honest is `[]`; a fabricated, dropped or
    malformed row each fires its own named problem class; an empty expected set and an empty
    ledger each fire too. Never reads or writes any committed file."""
    heading = "SYNTHETIC-HEADING -- a synthetic ledger section"
    ledger_text = _synthetic_ledger(heading)
    expected = {
        "LIVE_TARGET": frozenset({"test_alpha", "test_beta"}),
        "LIVE_PACKAGE": frozenset({"test_gamma"}),
    }

    honest = _synthetic_constraint_packet(expected, heading)
    assert _constraint_table_problems(honest, ledger_text, expected) == []

    beta_row = f"| constraint for test_beta | `test_beta` | `{LEDGER_NAME}` § {heading} |"

    added_row = honest.replace(
        beta_row,
        f"{beta_row}\n| constraint for test_does_not_exist | `test_does_not_exist` | "
        f"`{LEDGER_NAME}` § {heading} |",
        1,
    )
    assert added_row != honest
    problems = _constraint_table_problems(added_row, ledger_text, expected)
    assert any("unknown test" in problem for problem in problems), problems

    dropped_row = honest.replace(f"{beta_row}\n", "", 1)
    assert dropped_row != honest
    problems = _constraint_table_problems(dropped_row, ledger_text, expected)
    assert any("uncited test" in problem for problem in problems), problems

    no_lead = honest.replace(f"{TABLE_LEAD_LINE}\n", "", 1)
    assert no_lead != honest
    problems = _constraint_table_problems(no_lead, ledger_text, expected)
    assert any(p.startswith("LIVE_TARGET") for p in problems), problems

    empty_packet_problems = _constraint_table_problems("", ledger_text, expected)
    assert any(p.startswith("LIVE_TARGET") for p in empty_packet_problems), empty_packet_problems
    assert any(p.startswith("LIVE_PACKAGE") for p in empty_packet_problems), empty_packet_problems

    alpha_cite = f"`{LEDGER_NAME}` § {heading} |"
    bad_red_cite = honest.replace(alpha_cite, f"`{LEDGER_NAME}` § no such heading |", 1)
    assert bad_red_cite != honest
    problems = _constraint_table_problems(bad_red_cite, ledger_text, expected)
    assert any("RED cite heading not found" in problem for problem in problems), problems

    alpha_row = f"| constraint for test_alpha | `test_alpha` | `{LEDGER_NAME}` § {heading} |"
    two_cell_row = honest.replace(alpha_row, "| constraint for test_alpha | `test_alpha` |", 1)
    assert two_cell_row != honest
    problems = _constraint_table_problems(two_cell_row, ledger_text, expected)
    assert any("does not split into exactly three cells" in problem for problem in problems), (
        problems
    )

    prose_row = honest.replace(
        alpha_row,
        f"| constraint for test_alpha | `test_alpha` extra prose | `{LEDGER_NAME}` § {heading} |",
        1,
    )
    assert prose_row != honest
    problems = _constraint_table_problems(prose_row, ledger_text, expected)
    assert any("holds text beyond names" in problem for problem in problems), problems

    empty_expected = dict(expected)
    empty_expected["LIVE_TARGET"] = frozenset()
    problems = _constraint_table_problems(honest, ledger_text, empty_expected)
    assert any("expected test set is empty" in problem for problem in problems), problems

    problems = _constraint_table_problems(honest, "", expected)
    assert any("no '## ' heading" in problem for problem in problems), problems


# ---------------------------------------------------------------------------------------------
# WR-01 (29-REVIEW.md): the recorded "Approve" rulings are bound to the bytes that were approved
# ---------------------------------------------------------------------------------------------

# The commit at which the developer's rulings on both items were recorded ("Do you approve ...
# as committed?"): 9674daa5e1, "docs(29): record the developer's contract-review gate rulings".
APPROVAL_COMMIT: Final[str] = "9674daa5e1dd840ca81d33225881b3cb5c2b2020"

# Each approved file's git blob id at `APPROVAL_COMMIT`, measured with
# `git rev-parse 9674daa5e1:<path>` on 2026-09-28. Re-derived through `blob_at_commit` by the
# test below, so a mistyped pin cannot pass.
APPROVED_BLOBS: Final[dict[str, str]] = {
    "schemas/demo1b_live_target_contract.schema.json": (
        "694b7aa108c6998041c080bcc83b6cdde7ebd59c"
    ),
    "schemas/demo1b_live_assessment_package.schema.json": (
        "59b611804b0b76c0d42d12979ac94a0713ccb859"
    ),
    "tests/fixtures/demo1b/contracts/live_target_contract.valid.json": (
        "2076437d8bdee8957ea80fbf071e4c106fe8c68d"
    ),
    "tests/fixtures/demo1b/contracts/live_assessment_package.valid.json": (
        "03ede87b3651973fc520f3a4ba6bb4522b8389e9"
    ),
}


def _git_blob_id(data: bytes) -> str:
    """Pure: the git blob object id of `data`, computed over the raw bytes with no filter or
    line-ending conversion (`sha1(b"blob <len>\\0" + data)`), so a CR byte changes the id."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def _approved_blob_problems(current: dict[str, bytes | None]) -> list[str]:
    """Pure: one problem per `APPROVED_BLOBS` path whose `current` bytes are missing (absent key
    or `None`) or whose raw-byte blob id differs from its pin. Fail-closed: an empty `current`
    reports every path."""
    problems: list[str] = []
    for path, pinned in APPROVED_BLOBS.items():
        data = current.get(path)
        if data is None:
            problems.append(f"{path}: missing")
            continue
        actual = _git_blob_id(data)
        if actual != pinned:
            problems.append(f"{path}: blob {actual} != approved {pinned}")
    return problems


def test_the_approved_contract_bytes_are_unchanged_since_the_approval_commit() -> None:
    """WR-01: both schemas and both fixtures the developer approved "as committed" at
    `APPROVAL_COMMIT` are byte-identical to the approved blobs, so a post-approval edit cannot
    leave the record reading "Approve" over bytes nobody approved. Each pin is re-derived from
    git at `APPROVAL_COMMIT` (read-only tree walk), then compared with the working-tree bytes."""
    assert len(APPROVED_BLOBS) == 4
    for path, pinned in APPROVED_BLOBS.items():
        assert blob_at_commit(APPROVAL_COMMIT, path, repository_root=REPO_ROOT) == pinned, path
    current = {path: (REPO_ROOT / path).read_bytes() for path in APPROVED_BLOBS}
    assert _approved_blob_problems(current) == []


def test_the_approved_bytes_check_fires_on_a_mutated_copy(tmp_path: Path) -> None:
    """WR-01, positive control: a temporary copy of each approved file, mutated by one appended
    byte or by LF -> CRLF, is reported, naming its path; a missing file and an empty mapping are
    reported too. The committed files are only read, never written."""
    originals = {path: (REPO_ROOT / path).read_bytes() for path in APPROVED_BLOBS}
    assert _approved_blob_problems(originals) == []

    for path, data in originals.items():
        for mutated in (data + b" ", data.replace(b"\n", b"\r\n", 1)):
            assert mutated != data
            copy_path = tmp_path / Path(path).name
            copy_path.write_bytes(mutated)
            current = dict(originals)
            current[path] = copy_path.read_bytes()
            problems = _approved_blob_problems(current)
            assert len(problems) == 1, problems
            assert problems[0].startswith(f"{path}: blob "), problems

        missing = dict(originals)
        missing[path] = None
        assert _approved_blob_problems(missing) == [f"{path}: missing"]

    assert len(_approved_blob_problems({})) == len(APPROVED_BLOBS)


# ---------------------------------------------------------------------------------------------
# WR-02 (29-REVIEW.md): a genuinely-performed ruling can never be un-recorded
# ---------------------------------------------------------------------------------------------

# The provenance line each ruled item carries at `APPROVAL_COMMIT`, verbatim.
RULED_PROVENANCE_LINE: Final[str] = (
    "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on "
    "2026-09-28; not relayed through any subagent."
)


def _record_at_approval_commit() -> str:
    """Read-only: the gate record's text at `APPROVAL_COMMIT`, through `blob_at_commit`'s tree
    walk and `read_blob_bytes` (no path string is passed to git). Raises when it cannot be read,
    never returns a partial text."""
    path = RECORD_PATH.relative_to(REPO_ROOT).as_posix()
    blob = blob_at_commit(APPROVAL_COMMIT, path, repository_root=REPO_ROOT)
    assert blob is not None, f"{path} does not resolve to a blob at {APPROVAL_COMMIT}"
    return read_blob_bytes(blob, repository_root=REPO_ROOT).decode("utf-8")


def _unrecorded_ruling_problems(then_text: str, now_text: str) -> list[str]:
    """Pure: mirrors Phase 27's `_unrecorded_ruling_problems` (CR-04 there;
    `tests/test_demo1a_certification_gate_record.py`), scoped to this record and naming
    `APPROVAL_COMMIT`. Every item `ruled_selection(then_text)` reads as ruled, and any difference
    at `now_text` in its selection, its notes, its whole `### Developer Ruling` body (so the
    provenance line is covered), its `Question as asked` line or its `Options offered` line --
    each reported, naming the item. Monotonic: an item unruled at `then_text` may later be ruled
    without being reported. CLAUDE.md § "Never re-open a genuinely-performed checkpoint"."""
    problems: list[str] = []
    then_selection = ruled_selection(then_text)
    then_notes = ruled_notes(then_text)
    then_sections = _item_sections(then_text)
    now_selection = ruled_selection(now_text)
    now_notes = ruled_notes(now_text)
    now_sections = _item_sections(now_text)
    for item_id, selected in then_selection.items():
        if selected is None:
            continue
        if now_selection.get(item_id) != selected:
            problems.append(
                f"{item_id}: selection changed since {APPROVAL_COMMIT} "
                f"({selected!r} -> {now_selection.get(item_id)!r})"
            )
        if now_notes.get(item_id) != then_notes.get(item_id):
            problems.append(f"{item_id}: notes changed since {APPROVAL_COMMIT}")
        if now_sections.get(item_id) != then_sections.get(item_id):
            problems.append(f"{item_id}: Developer Ruling body changed since {APPROVAL_COMMIT}")
        if _record_asked_question(now_text, item_id) != _record_asked_question(then_text, item_id):
            problems.append(f"{item_id}: Question as asked changed since {APPROVAL_COMMIT}")
        if _record_offered_options_line(now_text, item_id) != _record_offered_options_line(
            then_text, item_id
        ):
            problems.append(f"{item_id}: Options offered changed since {APPROVAL_COMMIT}")
    return problems


def test_no_recorded_ruling_has_been_unrecorded_or_altered_since_the_approval_commit() -> None:
    """WR-02: the record at `APPROVAL_COMMIT` carries both items ruled "Approve" with their
    provenance line (non-vacuity), and the working-tree record has un-recorded or altered neither.
    Compares two texts and authors nothing."""
    at_approval = _record_at_approval_commit()
    now = _read_record()
    for text in (at_approval, now):
        selections = ruled_selection(text)
        sections = _item_sections(text)
        for item_id in ITEM_IDS:
            assert selections.get(item_id) == "Approve", item_id
            assert RULED_PROVENANCE_LINE in sections.get(item_id, "").split("\n"), item_id
    assert _unrecorded_ruling_problems(at_approval, now) == []


def test_the_unrecorded_ruling_check_fires_on_a_reverted_or_altered_ruling() -> None:
    """WR-02, RED control, in memory only: reverting either item's ruling body to
    `NOT_YET_RULED_SENTINEL`, or altering its selection or provenance, is reported naming that
    item. Reads the record at `APPROVAL_COMMIT` and in the working tree, never writes."""
    at_approval = _record_at_approval_commit()
    now = _read_record()
    assert _unrecorded_ruling_problems(at_approval, now) == []

    def _in_item(text: str, item_id: str, old: str, new: str) -> str:
        """In-memory: `text` with the first `old` after `item_id`'s own heading replaced."""
        heading = f"## {item_id} — {ITEM_TITLES[item_id]}\n"
        assert text.count(heading) == 1, item_id
        head, tail = text.split(heading, 1)
        assert old in tail, (item_id, old)
        return head + heading + tail.replace(old, new, 1)

    for item_id in ITEM_IDS:
        body = _item_sections(now)[item_id]
        unrecorded = _in_item(now, item_id, body, f"\n{NOT_YET_RULED_SENTINEL}\n")
        assert unrecorded != now
        assert ruled_selection(unrecorded).get(item_id) is None
        problems = _unrecorded_ruling_problems(at_approval, unrecorded)
        assert any(p.startswith(f"{item_id}: selection changed") for p in problems), problems
        assert all(p.startswith(item_id) for p in problems), problems

        rejected = _in_item(now, item_id, '"Approve"', '"Reject"')
        assert rejected != now
        problems = _unrecorded_ruling_problems(at_approval, rejected)
        assert any(p.startswith(f"{item_id}: selection changed") for p in problems), problems
        assert all(p.startswith(item_id) for p in problems), problems

        reprovenanced = _in_item(now, item_id, "not relayed through any subagent", "relayed")
        assert reprovenanced != now
        problems = _unrecorded_ruling_problems(at_approval, reprovenanced)
        assert problems == [f"{item_id}: Developer Ruling body changed since {APPROVAL_COMMIT}"]

    fully_unruled = _ruled_variant(now, unrule=frozenset(ITEM_IDS))
    problems = _unrecorded_ruling_problems(at_approval, fully_unruled)
    for item_id in ITEM_IDS:
        assert any(p.startswith(f"{item_id}: selection changed") for p in problems), problems
