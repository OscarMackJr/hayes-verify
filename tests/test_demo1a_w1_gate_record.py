"""DIAG-04: the pinned gate constants and structural checkpoint test family for Phase 28's
blocking W1 gate -- the two independent items (TRANSPORT, CRITERION), their questions, offered
option labels and consequence descriptions, all pinned by the planner under D28-11 so nothing can
be reworded at ask time.

**What this file proves, and what it cannot prove.** `28-CHECKPOINT-W1-GATE.md` is a skeleton:
each item reads `NOT YET ASKED` / `NOT YET RULED`, written by an executor that rules on nothing.
This module proves the skeleton's *shape*: both items named exactly once, in order; each item's
ruling section unruled or, in an in-memory variant only, correctly shaped; the Phase 21 parser
(`ruling_record_problems`) reading each unruled item as `RULING_SECTION_NOT_YET_RULED`, and
exactly one problem when only one item is ruled (D28-12); no label, description or question
carrying a recommendation; every header at most twelve characters; and the packet's Questions
section reproducing `28-REVIEW-PACKET.md`'s own questions verbatim (fidelity). None of this
proves a future ruling is *authentic* -- no test can. Authenticity is what the human checkpoint
itself is for (CLAUDE.md Section Human checkpoints); this module only proves the record's *shape*
is honest about which items have been ruled on and which have not, both before and after a
ruling.

**This module never writes the record or the packet.** Every tampered or fully-ruled variant
below is built in memory (either from the committed text or from a hand-built synthetic record)
and discarded.

**Reuse note.** `_item_sections`, `_option_lines`, `_question_item_sections`,
`_record_asked_question`, `_record_offered_options_line`, `_ruling_body_problems`,
`_synthetic_ruling_body`, `ruled_selection` and `ruled_notes` are imported from
`test_demo1a_certification_gate_record` unchanged: each walks the record/packet grammar by regex
alone, with no reference to Phase 27's own fixed item-id set, so each already works over
`ITEM_IDS` here. `_ruled_variant`, `_synthetic_record` and the packet fidelity helpers below are
local, deliberately not imported, because their Phase 27 originals take a `certification` dict
and derive their item set from it (`all_item_ids(certification)`), which this gate has no
equivalent of.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_w1_gate_record.py
"""

from __future__ import annotations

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
from test_demo1a_phase28_governance import exit_code_paragraph_problems

from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    ruling_record_problems,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / "28-w1-diagnosis-blocking-ruling"
RECORD_PATH: Final[Path] = PHASE_DIR / "28-CHECKPOINT-W1-GATE.md"
PACKET_PATH: Final[Path] = PHASE_DIR / "28-REVIEW-PACKET.md"

# ---------------------------------------------------------------------------------------------
# <gate_constants>: pinned by the planner under D28-11. Every string is exact; this module
# carries them verbatim and 28-REVIEW-PACKET.md reproduces them (fidelity, below).
# ---------------------------------------------------------------------------------------------

ITEM_IDS: Final[tuple[str, ...]] = ("TRANSPORT", "CRITERION")

ITEM_HEADERS: Final[dict[str, str]] = {"TRANSPORT": "Transport", "CRITERION": "Criterion"}

ITEM_TITLES: Final[dict[str, str]] = {
    "TRANSPORT": "Whether v4.1 proceeds to the live transport",
    "CRITERION": (
        "Whether declaring a per-control pass criterion is within Hayes's own authority"
    ),
}

QUESTIONS: Final[dict[str, str]] = {
    "TRANSPORT": (
        "Should v4.1 proceed to the live transport (Phases 29-31)? § TRANSPORT gives the "
        "diagnosis, the pre-registered prediction and each option's measured consequence. No "
        "option carries a preference. Your answer does not change how the other item is asked "
        "or recorded. (28-REVIEW-PACKET.md § TRANSPORT)"
    ),
    "CRITERION": (
        "Is declaring a per-control pass criterion within Hayes's own authority? § CRITERION "
        "states what exists today and each option's consequence. No option carries a "
        "preference. This item is asked and recorded whatever you ruled on TRANSPORT "
        "(D28-12). (28-REVIEW-PACKET.md § CRITERION)"
    ),
}

OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    "TRANSPORT": ("Proceed to transport", "Hold for new EMS pin", "End v4.1 at W1"),
    "CRITERION": (
        "Within Hayes's authority",
        "Only as a request to EMS",
        "Not Hayes's authority",
    ),
}

OPTION_DESCRIPTIONS: Final[dict[str, str]] = {
    "Proceed to transport": (
        "Phases 29-31 build and prove the live transport offline; the run itself waits for "
        "Phase 31's blocking go/no-go checkpoint. The pre-registered prediction is 21 of 21 "
        "UNSUPPORTED, run_status NO_CONTROL_RESOLVED with exit code 0. The single-use "
        "authorization is consumed by the first run started under it, whatever its outcome."
    ),
    "Hold for new EMS pin": (
        "No transport work starts. The approved profile and the prediction both bind EMS pin "
        "62a8955dc28d9458cd1167fad314926e057c31fc; a new pin needs a new, separately "
        "committed prediction (D28-10). The authorization still expires at the close of v4.1, "
        "used or not."
    ),
    "End v4.1 at W1": (
        "No transport is built and no run happens; the authorization lapses unused at the "
        "close of v4.1. The diagnosis and the prediction stand as committed records."
    ),
    "Within Hayes's authority": (
        "Recorded as within Hayes's own authority. v4.1 declares no criterion: per-control "
        "evidence design is a Future requirement. The prediction does not change: every "
        "control stops at applicability before any evaluator runs (EVALUATOR_NOT_INVOKED)."
    ),
    "Only as a request to EMS": (
        "Hayes may draft a criterion only as a request in the EMS authority request "
        "register, never as a value; it has no effect unless EMS adopts it. The prediction "
        "does not change."
    ),
    "Not Hayes's authority": (
        "Recorded as outside Hayes's own authority. The prediction does not change."
    ),
}

PREDICTION_SHA256: Final[str] = (
    "33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704"
)

# The seven strings <behavior> item 6 requires the record's header text to name.
NEVER_AUTO_APPROVED_STATEMENTS: Final[tuple[str, ...]] = (
    "workflow.auto_advance",
    "workflow._auto_chain_active",
    "workflow.human_verify_mode",
    "D28-14",
    "halts and returns",
    "Committed alone, before any tracking write",
    "A partial ruling closes only what it covers",
)

PACKET_REQUIRED_STATEMENTS: Final[tuple[str, ...]] = (
    "Prepared by an agent. It rules on nothing.",
    "No option label carries a recommendation.",
    "## Already ruled, not asked again",
    "27-CHECKPOINT-DEMO1B-GATE.md",
    "v4.1-MILESTONE-START-RULINGS.md",
    "D28-01",
    "D28-14",
    "docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md",
    "docs/demo1b/DEMO_1B_W1_PREDICTION.json",
    PREDICTION_SHA256,
    "NO_CONTROL_RESOLVED",
    "A green pipeline is not acceptance.",
    "What counts as started",
    "## TRANSPORT",
    "## CRITERION",
)

# Grammar, mirroring test_demo1a_certification_gate_record.py's own module constants of the same
# name -- redeclared locally rather than imported, since the helpers below (`_ruled_variant`,
# `_record_shape_problems`, `_synthetic_record`, `_drop_item_section`) are themselves local.
_ITEM_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## (\S+) — ", re.MULTILINE)
_RULING_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{2,4} Developer Ruling[ \t]*$")
_ANY_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{1,6} ")


def _read_record() -> str:
    return RECORD_PATH.read_text(encoding="utf-8")


def _read_packet() -> str:
    return PACKET_PATH.read_text(encoding="utf-8")


def _record_shape_problems(text: str) -> list[str]:
    """Pure: every shape problem in `text`, over `ITEM_IDS`. A missing item is always a problem;
    an exactly-`NOT_YET_RULED_SENTINEL` body contributes none; any other body is checked by
    `_ruling_body_problems`. Mirrors Phase 27's `_record_shape_problems`, scoped to `ITEM_IDS`
    instead of a certification-derived item set."""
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


def _expected_options_line(item_id: str) -> str:
    """Pure: `item_id`'s `OFFERED_OPTIONS` labels, backtick-quoted and joined the way
    `_record_offered_options_line` reads them from a committed record."""
    return "; ".join(f"`{label}`" for label in OFFERED_OPTIONS[item_id])


def _asked_item_problems(text: str) -> list[str]:
    """Pure (<behavior> item 4): an asked item's recorded question equals `QUESTIONS[item]`; its
    recorded options equal `OFFERED_OPTIONS[item]` in order; a ruled item was asked; a ruled
    item's selection is an offered label or `Other`. Holds vacuously on the wholly-unasked,
    wholly-unruled skeleton (nothing is asked, nothing is ruled)."""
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
            # WR-07 (28-REVIEW.md): the record's own rule -- a free-text answer is recorded as
            # `Other`, with the text in the notes -- so `Other` with notes `none` loses it.
            if selected == "Other" and notes.get(item_id) is None:
                problems.append(f"{item_id}: selection 'Other' without free-text notes")
            # R2-WR-04 (28-REVIEW-2.md): an empty or whitespace-only quoted note `""` loses the
            # free-text answer just as `none` does.
            elif selected == "Other" and not (notes.get(item_id) or "").strip():
                problems.append(f"{item_id}: selection 'Other' with empty free-text notes")
    return problems


def _synthetic_unruled_section(item_id: str) -> str:
    """A hand-built, in-memory-only `## <id> — ...` section in the pinned unruled skeleton
    grammar. Never written anywhere."""
    return "\n".join(
        [
            f"## {item_id} — {ITEM_TITLES[item_id]}",
            "",
            f"**Presented in:** 28-REVIEW-PACKET.md § {item_id}",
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
            f"**Presented in:** 28-REVIEW-PACKET.md § {item_id}",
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
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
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
    `_synthetic_ruling_body()` (the `SYNTHETIC-OPTION` label). Mirrors Phase 27's `_ruled_variant`
    scoped to `ITEM_IDS`. Never leaves this process."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")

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
    """Pure: every fidelity problem `packet_text` carries against the pinned gate constants.
    Empty over an honest packet. Never reads or writes any file itself."""
    problems: list[str] = []
    sections = _question_item_sections(packet_text)
    for item_id in ITEM_IDS:
        if item_id not in sections:
            problems.append(f"{item_id}: missing from the Questions section")
            continue
        body = sections[item_id]
        header_line = f"**Header:** {ITEM_HEADERS[item_id]}"
        if header_line not in body:
            problems.append(f"{item_id}: header line missing or wrong")
        question_line = f"**Question:** {QUESTIONS[item_id]}"
        if question_line not in body:
            problems.append(f"{item_id}: question line missing or wrong")
        expected_lines = [
            f"- {label} -- {OPTION_DESCRIPTIONS[label]}" for label in OFFERED_OPTIONS[item_id]
        ]
        if _option_lines(body) != expected_lines:
            problems.append(f"{item_id}: option lines missing, altered or out of order")
        problems.extend(_whole_line_problems(item_id, body, header_line, question_line))
    return problems


def _whole_line_problems(
    item_id: str, body: str, header_line: str, question_line: str
) -> list[str]:
    """WR-08 (28-REVIEW.md), pure: the header and question lines must each appear exactly once as
    a whole line, no other `**Header:**` or `**Question:**` line may appear, and every header
    presented is at most twelve characters -- the substring checks above accept appended text."""
    lines = body.replace("\r\n", "\n").split("\n")
    problems: list[str] = []
    for prefix, expected in (("**Header:**", header_line), ("**Question:**", question_line)):
        presented = [line for line in lines if line.startswith(prefix)]
        if presented != [expected]:
            problems.append(f"{item_id}: {prefix} line is not exactly the pinned line")
    for line in lines:
        if line.startswith("**Header:** ") and len(line.removeprefix("**Header:** ")) > 12:
            problems.append(f"{item_id}: presented header is longer than twelve characters")
    return problems


def _synthetic_gate_packet() -> str:
    """An in-memory-only, minimal packet carrying exactly what `_gate_packet_fidelity_problems`
    checks. Never written anywhere."""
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
            lines.append(f"- {label} -- {OPTION_DESCRIPTIONS[label]}")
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


# ---------------------------------------------------------------------------------------------
# The fifteen tests
# ---------------------------------------------------------------------------------------------


def test_checkpoint_record_names_both_items_exactly_once_in_order() -> None:
    text = _read_record()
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
    next test proves it actually fires on a malformed ruled body, so passing here is not
    vacuous."""
    assert _record_shape_problems(_read_record()) == []


def test_checkpoint_shape_check_fires_on_a_malformed_ruling() -> None:
    """In-memory variants only -- this test never reads or writes the committed record."""
    body_missing_provenance = (
        '**Option selected (verbatim):** "SYNTHETIC-OPTION"\n'
        "**Free-text notes (verbatim):** none"
    )
    problems = _ruling_body_problems("TRANSPORT", body_missing_provenance)
    assert any("Provenance" in problem for problem in problems), problems

    body_unquoted_option = (
        "**Option selected (verbatim):** SYNTHETIC-OPTION\n"
        "**Free-text notes (verbatim):** none\n"
        "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session "
        "on 2026-01-01; not relayed through any subagent."
    )
    problems = _ruling_body_problems("TRANSPORT", body_unquoted_option)
    assert any("Option selected" in problem for problem in problems), problems

    missing_item = _drop_item_section(_synthetic_record(), "TRANSPORT")
    problems = _record_shape_problems(missing_item)
    assert any(
        problem.startswith("TRANSPORT: missing item section") for problem in problems
    ), problems


def test_checkpoint_record_shape_check_fires_on_a_malformed_ruled_record() -> None:
    """WR-06 (28-REVIEW.md): whole in-memory records, routed through `_record_shape_problems`
    itself -- the function the committed-record test calls -- so a mutant that skips every
    non-empty ruling body goes red. Never reads or writes the committed record."""
    ruled = _ruled_variant(_synthetic_record())
    assert '"SYNTHETIC-OPTION"' in ruled
    assert _record_shape_problems(ruled) == []

    missing_provenance = ruled.replace("**Provenance:**", "**Source:**", 1)
    assert missing_provenance != ruled
    problems = _record_shape_problems(missing_provenance)
    assert any(p.startswith("TRANSPORT") and "Provenance" in p for p in problems), problems

    unquoted_option = ruled.replace('"SYNTHETIC-OPTION"', "SYNTHETIC-OPTION", 1)
    assert unquoted_option != ruled
    problems = _record_shape_problems(unquoted_option)
    assert any(p.startswith("TRANSPORT") and "Option selected" in p for p in problems), problems

    missing_notes = ruled.replace("**Free-text notes (verbatim):** none", "", 1)
    assert missing_notes != ruled
    problems = _record_shape_problems(missing_notes)
    assert any(p.startswith("TRANSPORT") and "Free-text notes" in p for p in problems), problems


def test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled() -> None:
    """`ruling_record_problems`, over the committed record, reports one
    `RULING_SECTION_NOT_YET_RULED` per item still unruled there, in order, and nothing else. On
    the fully-unruled and fully-ruled in-memory copies it reports every item and none. With
    exactly one item ruled, it reports exactly the other (D28-12: TRANSPORT and CRITERION are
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

    only_transport_ruled = _ruled_variant(text, unrule=frozenset({"CRITERION"}))
    assert ruling_record_problems(only_transport_ruled) == ["RULING_SECTION_NOT_YET_RULED: 2"]

    only_criterion_ruled = _ruled_variant(text, unrule=frozenset({"TRANSPORT"}))
    assert ruling_record_problems(only_criterion_ruled) == ["RULING_SECTION_NOT_YET_RULED: 1"]


def test_checkpoint_every_asked_item_records_its_pinned_question_and_options() -> None:
    """Holds vacuously on the committed skeleton (nothing is asked yet) and will hold unchanged
    once the orchestrator writes the rulings, since it only checks items actually asked."""
    assert _asked_item_problems(_read_record()) == []


def test_checkpoint_asked_item_check_fires_on_an_altered_question_or_label() -> None:
    """In-memory only. Never reads or writes the committed record."""
    honest = "\n".join(_synthetic_asked_section(item_id) for item_id in ITEM_IDS)
    assert _asked_item_problems(honest) == []

    altered_question = honest.replace(QUESTIONS["TRANSPORT"], "An altered question.", 1)
    assert altered_question != honest
    assert _asked_item_problems(altered_question) != []

    altered_label = honest.replace("Proceed to transport", "Proceed transport", 1)
    assert altered_label != honest
    assert _asked_item_problems(altered_label) != []

    ruled_but_never_asked = _ruled_variant(_synthetic_record(), unrule=frozenset({"CRITERION"}))
    problems = _asked_item_problems(ruled_but_never_asked)
    assert any("never recorded as asked" in problem for problem in problems), problems


def test_checkpoint_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other() -> None:
    """WR-07 negative controls, in memory only: an asked item ruled with a label never offered,
    and an asked item ruled `Other` with notes `none`, are each reported for both items; `Other`
    carrying its free-text notes is not."""
    asked = "\n".join(_synthetic_asked_section(item_id) for item_id in ITEM_IDS)
    unoffered = _ruled_variant(asked)
    assert unoffered.count('"SYNTHETIC-OPTION"') == len(ITEM_IDS)
    problems = _asked_item_problems(unoffered)
    assert sum("is not offered or Other" in problem for problem in problems) == 2, problems

    bare_other = unoffered.replace('"SYNTHETIC-OPTION"', '"Other"')
    problems = _asked_item_problems(bare_other)
    assert sum("'Other' without free-text notes" in problem for problem in problems) == 2
    assert not any("is not offered" in problem for problem in problems), problems

    other_with_notes = bare_other.replace(
        "**Free-text notes (verbatim):** none",
        '**Free-text notes (verbatim):** "a synthetic free-text answer"',
    )
    assert other_with_notes != bare_other
    assert _asked_item_problems(other_with_notes) == []


def test_checkpoint_asked_item_check_fires_on_other_with_empty_quoted_notes() -> None:
    """R2-WR-04 negative controls, in memory only: an asked item ruled `Other` whose notes are
    the empty quoted string `""`, or a whitespace-only quoted string, is reported for both items."""
    asked = "\n".join(_synthetic_asked_section(item_id) for item_id in ITEM_IDS)
    bare_other = _ruled_variant(asked).replace('"SYNTHETIC-OPTION"', '"Other"')
    for empty in ('""', '" "', '"   "'):
        empty_notes = bare_other.replace(
            "**Free-text notes (verbatim):** none", f"**Free-text notes (verbatim):** {empty}"
        )
        assert empty_notes != bare_other, empty
        problems = _asked_item_problems(empty_notes)
        assert sum("'Other' with empty free-text notes" in problem for problem in problems) == 2, (
            empty,
            problems,
        )


def test_checkpoint_no_label_description_or_question_carries_a_recommendation() -> None:
    for item_id in ITEM_IDS:
        for label in OFFERED_OPTIONS[item_id]:
            assert not re.search(r"(?i)recommend", label), label
        assert not re.search(r"(?i)recommend", QUESTIONS[item_id]), item_id
    for label, description in OPTION_DESCRIPTIONS.items():
        assert not re.search(r"(?i)recommend", description), label


def test_checkpoint_every_header_is_at_most_twelve_characters() -> None:
    for item_id in ITEM_IDS:
        header = ITEM_HEADERS[item_id]
        assert len(header) <= 12, (item_id, header)


def test_checkpoint_record_states_it_is_never_auto_approvable() -> None:
    text = _read_record()
    for statement in NEVER_AUTO_APPROVED_STATEMENTS:
        assert statement in text, statement


def test_checkpoint_packet_opens_prepared_by_an_agent_ruling_on_nothing() -> None:
    packet_text = _read_packet()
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

    dropped = _drop_question_item(honest, "TRANSPORT")
    dropped_problems = _gate_packet_fidelity_problems(dropped)
    assert any("TRANSPORT" in problem for problem in dropped_problems), dropped_problems

    altered_description = honest.replace(
        OPTION_DESCRIPTIONS["Hold for new EMS pin"],
        "An altered description that does not match the pinned one.",
        1,
    )
    assert altered_description != honest
    assert _gate_packet_fidelity_problems(altered_description) != []

    reordered_lines = [
        f"- {label} -- {OPTION_DESCRIPTIONS[label]}" for label in OFFERED_OPTIONS["TRANSPORT"]
    ]
    line_a, line_b = reordered_lines[0], reordered_lines[1]
    reordered = honest.replace(f"{line_a}\n{line_b}", f"{line_b}\n{line_a}", 1)
    assert reordered != honest
    assert _gate_packet_fidelity_problems(reordered) != []


def test_checkpoint_every_packet_header_is_at_most_twelve_characters() -> None:
    """WR-08: the header actually presented in the packet, not only the `ITEM_HEADERS`
    constant, is at most twelve characters and is exactly the pinned header."""
    sections = _question_item_sections(_read_packet())
    assert set(sections) == set(ITEM_IDS)
    for item_id, body in sections.items():
        presented = [
            line.removeprefix("**Header:** ")
            for line in body.split("\n")
            if line.startswith("**Header:** ")
        ]
        assert presented == [ITEM_HEADERS[item_id]], (item_id, presented)
        assert all(len(header) <= 12 for header in presented), item_id


def test_checkpoint_packet_fidelity_check_fires_on_appended_header_or_question_text() -> None:
    """WR-08 negative controls, in memory: text appended to a header line, or to a question
    line, is reported; a second header line is reported."""
    honest = _synthetic_gate_packet()
    header_line = f"**Header:** {ITEM_HEADERS['TRANSPORT']}"
    question_line = f"**Question:** {QUESTIONS['TRANSPORT']}"

    long_header = honest.replace(header_line, f"{header_line} and live run", 1)
    assert long_header != honest
    problems = _gate_packet_fidelity_problems(long_header)
    assert any("**Header:** line is not exactly" in problem for problem in problems), problems
    assert any("longer than twelve" in problem for problem in problems), problems

    appended_question = honest.replace(question_line, f"{question_line} Proceeding is wise.", 1)
    assert appended_question != honest
    problems = _gate_packet_fidelity_problems(appended_question)
    assert any("**Question:** line is not exactly" in problem for problem in problems), problems

    second_header = honest.replace(header_line, f"{header_line}\n\n**Header:** Other", 1)
    problems = _gate_packet_fidelity_problems(second_header)
    assert any("**Header:** line is not exactly" in problem for problem in problems), problems


def test_checkpoint_packet_states_exit_code_only_beside_run_status() -> None:
    packet_text = _read_packet()
    assert exit_code_paragraph_problems(packet_text) == []
    assert "NO_CONTROL_RESOLVED" in packet_text


def test_checkpoint_packet_carries_every_required_statement() -> None:
    packet_text = _read_packet()
    for statement in PACKET_REQUIRED_STATEMENTS:
        assert statement in packet_text, statement
