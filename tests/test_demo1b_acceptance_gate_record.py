"""ACCEPT-03: the pinned gate constants and the fail-closed structural test family for Phase 32's
blocking acceptance gate -- three independent items (ACCOUNTED, TRACEABLE, ACCEPTANCE), their
questions, offered option labels and consequence descriptions, all pinned by the planner (32-06
Section Gate constants) so nothing can be reworded at ask time.

**What this file proves, and what it cannot prove.** `32-CHECKPOINT-ACCEPTANCE-GATE.md` starts as a
skeleton: each item reads `NOT YET ASKED` / `NOT YET RULED`, written by an executor that rules on
nothing. This module proves the record's *shape*: the three items named exactly once, in order;
each ruling section unruled or, in an in-memory variant only, correctly shaped; the Phase 21
parser (`ruling_record_problems`) reading each unruled item as `RULING_SECTION_NOT_YET_RULED`; no
label, description or question carrying a recommendation; every header at most twelve characters;
and the record stating it is never auto-approvable. Every expectation about which items are ruled
is computed from the record's own parsed state, so every test holds over the unruled record and
over the same record once the developer has ruled. None of this proves a future ruling is
*authentic* -- no test can. Authenticity is what the human checkpoint itself is for (CLAUDE.md
Section Human checkpoints); this module only proves the record is honest about which items have
been ruled on.

**This module never writes the record, the packet or the ledger.** Every tampered, honest or
ruled variant below is built in memory and discarded. The review packet and its tests are not
read here.

**Reuse note.** `_item_sections`, `_ruling_body_problems`, `_synthetic_ruling_body` and
`ruled_selection` (and, in the asked-item checks, `_record_asked_question`,
`_record_offered_options_line` and `ruled_notes`) are imported from
`test_demo1a_certification_gate_record` unchanged: each walks the record grammar by regex alone,
with no fixed item-id set. `_record_shape_problems`, `_asked_item_problems`,
`_synthetic_record` and `_ruled_variant` are local mirrors of the Phase 31 gate file, over this
gate's constants.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_acceptance_gate_record.py
"""

from __future__ import annotations

import re
from itertools import combinations
from pathlib import Path
from typing import Final

from test_demo1a_certification_gate_record import (
    _item_sections,
    _record_asked_question,
    _record_offered_options_line,
    _ruling_body_problems,
    _synthetic_ruling_body,
    ruled_notes,
    ruled_selection,
)

from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    ruling_record_problems,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / "32-demo-1-acceptance-certification"
RECORD_PATH: Final[Path] = PHASE_DIR / "32-CHECKPOINT-ACCEPTANCE-GATE.md"

# ---------------------------------------------------------------------------------------------
# Gate constants: pinned by the planner (32-06-PLAN.md Section Gate constants). Every string is
# exact; the review packet (32-10) reproduces them.
# ---------------------------------------------------------------------------------------------

ITEM_IDS: Final[tuple[str, ...]] = ("ACCOUNTED", "TRACEABLE", "ACCEPTANCE")

ITEM_HEADERS: Final[dict[str, str]] = {
    "ACCOUNTED": "Accounted",
    "TRACEABLE": "Traceable",
    "ACCEPTANCE": "Acceptance",
}

ITEM_TITLES: Final[dict[str, str]] = {
    "ACCOUNTED": (
        "Whether every control in the declared assessment scope is accounted for (ACCEPT-03; the "
        "charter criterion's first limb)"
    ),
    "TRACEABLE": (
        "Whether every machine conclusion is traceable to authoritative EMS semantics and "
        "retained evidence (ACCEPT-03; the charter criterion's second limb)"
    ),
    "ACCEPTANCE": (
        "Whether the one sealed DEMO-1B package meets the DEMO-1 charter's acceptance criterion "
        "(ACCEPT-03)"
    ),
}

QUESTIONS: Final[dict[str, str]] = {
    "ACCOUNTED": (
        "The DEMO-1 charter's acceptance criterion has two limbs. This item asks the first only. "
        "For the one sealed DEMO-1B package (sha256 "
        "7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e): is every control in "
        "the declared assessment scope accounted for? § ACCOUNTED presents, as measured, the 21 "
        "control results, the per-state counts and the comparison with the pre-registered "
        "prediction. No option carries a preference. To state a condition, choose Other and type "
        "it; it is recorded verbatim. Your answer here decides nothing about TRACEABLE or "
        "ACCEPTANCE. (32-ACCEPTANCE-REVIEW-PACKET.md § ACCOUNTED)"
    ),
    "TRACEABLE": (
        "This item asks the second limb only. For the same sealed package: is every machine "
        "conclusion traceable to authoritative EMS semantics and retained evidence? § TRACEABLE "
        "presents, as measured, each control's condition codes and applicability-rule citation, "
        "the evidence records and which controls cite them, the retained-request ledger, the "
        "certifying replay record and the disclosures. No option carries a preference. To state a "
        "condition, choose Other and type it; it is recorded verbatim. Your answer here decides "
        "nothing about ACCOUNTED or ACCEPTANCE. (32-ACCEPTANCE-REVIEW-PACKET.md § TRACEABLE)"
    ),
    "ACCEPTANCE": (
        "Does the one sealed DEMO-1B package meet the DEMO-1 charter's acceptance criterion: that "
        "an independently selected external codebase can be assessed end-to-end with every "
        "control in the declared assessment scope accounted for and every machine conclusion "
        "traceable to authoritative EMS semantics and retained evidence? This is your ruling on "
        "the run package; it is not a conclusion about the target repository. Exit code 0, a "
        "byte-identical replay and a sealed package are not acceptance, and nothing is inferred "
        "from your answers on ACCOUNTED or TRACEABLE. No option carries a preference. To state a "
        "condition, choose Other and type it; it is recorded verbatim, and the phase stays open "
        "until you resolve it. (32-ACCEPTANCE-REVIEW-PACKET.md § ACCEPTANCE)"
    ),
}

_OFFERED: Final[tuple[str, ...]] = ("Meets", "Does not meet", "Not ruling now")

OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    "ACCOUNTED": _OFFERED,
    "TRACEABLE": _OFFERED,
    "ACCEPTANCE": _OFFERED,
}

# Keyed by item, then label.
OPTION_DESCRIPTIONS: Final[dict[str, dict[str, str]]] = {
    "ACCOUNTED": {
        "Meets": (
            "Recorded as: this limb is met. The record states only that; it decides nothing "
            "about TRACEABLE or ACCEPTANCE."
        ),
        "Does not meet": (
            "Recorded as: this limb is not met. The record states only that; it decides nothing "
            "about TRACEABLE or ACCEPTANCE."
        ),
        "Not ruling now": "This limb stays recorded as not ruled. Nothing is inferred from it.",
    },
    "TRACEABLE": {
        "Meets": (
            "Recorded as: this limb is met. The record states only that; it decides nothing "
            "about ACCOUNTED or ACCEPTANCE."
        ),
        "Does not meet": (
            "Recorded as: this limb is not met. The record states only that; it decides nothing "
            "about ACCOUNTED or ACCEPTANCE."
        ),
        "Not ruling now": "This limb stays recorded as not ruled. Nothing is inferred from it.",
    },
    "ACCEPTANCE": {
        "Meets": (
            "Recorded as: the package meets the acceptance criterion. The acceptance record then "
            "states ACCEPTED, bound to this ruling's commit. Phase 32 can then close."
        ),
        "Does not meet": (
            "Recorded as: the package does not meet the acceptance criterion. The acceptance "
            "record then states NOT_ACCEPTED, bound to this ruling's commit. Phase 32 can then "
            "close; there is no rework and no second run."
        ),
        "Not ruling now": (
            "The item stays recorded as not ruled. The acceptance record then states NOT_RULED, "
            "and Phase 32 stays open at this gate."
        ),
    },
}

NEVER_AUTO_APPROVED_STATEMENTS: Final[tuple[str, ...]] = (
    "workflow.auto_advance",
    "workflow._auto_chain_active",
    "workflow.human_verify_mode",
    "D32-17",
    "halts and returns",
    "Committed alone, before any tracking write",
    "A partial ruling closes only what it covers",
)

# Grammar, redeclared locally (mirrors the Phase 31 gate file).
_ITEM_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## (\S+) — ", re.MULTILINE)
_RULING_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{2,4} Developer Ruling[ \t]*$")
_ANY_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{1,6} ")


def _read_record() -> str:
    return RECORD_PATH.read_text(encoding="utf-8")


def _normalise(text: str) -> str:
    """Pure: CRLF and bare CR normalised to LF. Never touches a file."""
    return text.replace("\r\n", "\n").replace("\r", "\n")


def _expected_options_line(item_id: str) -> str:
    """Pure: `item_id`'s `OFFERED_OPTIONS` labels, backtick-quoted and joined the way
    `_record_offered_options_line` reads them from a committed record."""
    return "; ".join(f"`{label}`" for label in OFFERED_OPTIONS[item_id])


def _asked_item_problems(text: str) -> list[str]:
    """Pure: an asked item's recorded question equals `QUESTIONS[item]`; its recorded options
    equal `OFFERED_OPTIONS[item]` in order; a ruled item was asked; a ruled item's selection is an
    offered label or `Other`, and `Other` carries non-empty free-text notes. Holds vacuously on
    the wholly-unasked, wholly-unruled skeleton."""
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


def _record_shape_problems(text: str) -> list[str]:
    """Pure: every shape problem in `text`, over `ITEM_IDS`. A missing item is always a problem;
    an exactly-`NOT_YET_RULED_SENTINEL` body contributes none; any other body is checked by
    `_ruling_body_problems`."""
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


def _synthetic_section(item_id: str, *, asked: bool) -> str:
    """A hand-built, in-memory-only `## <id> — ...` section in the pinned skeleton grammar,
    recorded as asked (pinned question and options) or not. Never written anywhere."""
    question = QUESTIONS[item_id] if asked else "NOT YET ASKED"
    options = _expected_options_line(item_id) if asked else "NOT YET ASKED"
    return "\n".join(
        [
            f"## {item_id} — {ITEM_TITLES[item_id]}",
            "",
            f"**Presented in:** 32-ACCEPTANCE-REVIEW-PACKET.md § {item_id}",
            "",
            f"**Question as asked:** {question}",
            "",
            f"**Options offered, in order:** {options}",
            "",
            "### Developer Ruling",
            "",
            NOT_YET_RULED_SENTINEL,
            "",
        ]
    )


def _synthetic_record(*, asked: bool = False) -> str:
    """An in-memory-only, fully-unruled record carrying every `ITEM_IDS` member, in order."""
    return "\n".join(_synthetic_section(item_id, asked=asked) for item_id in ITEM_IDS)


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


def _ruled_variant(
    text: str,
    *,
    unrule: frozenset[str] = frozenset(),
    options: dict[str, str] | None = None,
) -> str:
    """An in-memory copy of `text` with every `ITEM_IDS` member's ruling body rewritten: to
    `NOT_YET_RULED_SENTINEL` for items named in `unrule`, otherwise to a synthetic ruled body
    selecting `options[item]` (default the `SYNTHETIC-OPTION` label). Never leaves this process."""
    chosen = options or {}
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
        if item_id in unrule:
            body = NOT_YET_RULED_SENTINEL
        elif item_id in chosen:
            body = _synthetic_ruling_body(option=chosen[item_id])
        else:
            body = _synthetic_ruling_body()
        out[ruling_start + 1 : ruling_end] = ["", body, ""]
    return "\n".join(out)


# ---------------------------------------------------------------------------------------------
# The record-shape tests: each holds over the unruled record and over the ruled record
# ---------------------------------------------------------------------------------------------


def test_checkpoint_record_names_every_item_exactly_once_in_order() -> None:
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
    """Holds on the committed skeleton and will hold unchanged once the orchestrator writes the
    rulings. The in-memory variant without provenance proves the check fires."""
    assert _record_shape_problems(_read_record()) == []

    ruled_one = _ruled_variant(
        _synthetic_record(asked=True), unrule=frozenset(ITEM_IDS) - {"ACCOUNTED"}
    )
    assert _record_shape_problems(ruled_one) == []
    no_provenance = ruled_one.replace("**Provenance:**", "**Source:**", 1)
    assert no_provenance != ruled_one
    problems = _record_shape_problems(no_provenance)
    assert any(p.startswith("ACCOUNTED") and "Provenance" in p for p in problems), problems


def test_checkpoint_record_shape_check_fires_on_a_malformed_ruled_record() -> None:
    """Whole in-memory records, routed through `_record_shape_problems` itself. Never reads or
    writes any committed file."""
    honest_unruled = _synthetic_record()
    assert _record_shape_problems(honest_unruled) == []

    ruled = _ruled_variant(honest_unruled)
    assert ruled.count('"SYNTHETIC-OPTION"') == len(ITEM_IDS)
    assert _record_shape_problems(ruled) == []

    missing_provenance = ruled.replace("**Provenance:**", "**Source:**", 1)
    assert missing_provenance != ruled
    problems = _record_shape_problems(missing_provenance)
    assert any(p.startswith("ACCOUNTED") and "Provenance" in p for p in problems), problems

    unquoted_option = ruled.replace('"SYNTHETIC-OPTION"', "SYNTHETIC-OPTION", 1)
    assert unquoted_option != ruled
    problems = _record_shape_problems(unquoted_option)
    assert any(p.startswith("ACCOUNTED") and "Option selected" in p for p in problems), problems

    missing_notes = ruled.replace("**Free-text notes (verbatim):** none", "", 1)
    assert missing_notes != ruled
    problems = _record_shape_problems(missing_notes)
    assert any(p.startswith("ACCOUNTED") and "Free-text notes" in p for p in problems), problems

    for item_id in ITEM_IDS:
        dropped = _drop_item_section(honest_unruled, item_id)
        problems = _record_shape_problems(dropped)
        assert problems == [f"{item_id}: missing item section"], (item_id, problems)

    empty_problems = set(_record_shape_problems(""))
    assert empty_problems == {f"{item_id}: missing item section" for item_id in ITEM_IDS}


def test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled() -> None:
    """`ruling_record_problems`, over the committed record, reports one
    `RULING_SECTION_NOT_YET_RULED` per item still unruled there, and nothing else. On fully
    unruled and fully ruled in-memory copies it reports every item and none. With exactly one
    item ruled, it reports exactly the other two: the three items are independent."""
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
    assert ruling_record_problems(_ruled_variant(text)) == []

    for ruled_index, ruled_item in enumerate(ITEM_IDS):
        only_one_ruled = _ruled_variant(text, unrule=frozenset(ITEM_IDS) - {ruled_item})
        assert ruling_record_problems(only_one_ruled) == [
            f"RULING_SECTION_NOT_YET_RULED: {index + 1}"
            for index in range(len(ITEM_IDS))
            if index != ruled_index
        ], ruled_item


def test_checkpoint_record_shape_holds_for_unruled_and_ruled_variants() -> None:
    """The committed record, and in-memory variants ruling every subset of the three items with
    each offered label and with `Other`, all have no shape problem. Nothing here names a count of
    unruled items or requires the sentinel to be present."""
    committed = _read_record()
    assert _record_shape_problems(committed) == []
    for label in (*_OFFERED, "Other"):
        for size in range(len(ITEM_IDS) + 1):
            for ruled_items in combinations(ITEM_IDS, size):
                unruled = frozenset(ITEM_IDS) - frozenset(ruled_items)
                chosen = {item_id: label for item_id in ruled_items}
                variant = _ruled_variant(committed, unrule=unruled, options=chosen)
                assert _record_shape_problems(variant) == [], (label, ruled_items)
                selections = ruled_selection(variant)
                for item_id in ITEM_IDS:
                    want = label if item_id in ruled_items else None
                    assert selections.get(item_id) == want, (label, ruled_items, item_id)


def test_checkpoint_record_states_it_is_never_auto_approvable() -> None:
    text = _read_record()
    for statement in NEVER_AUTO_APPROVED_STATEMENTS:
        assert statement in text, statement


# ---------------------------------------------------------------------------------------------
# The asked-item and wording tests (D32-14)
# ---------------------------------------------------------------------------------------------


def test_checkpoint_every_asked_item_records_its_pinned_question_and_options() -> None:
    """Holds vacuously on the skeleton (nothing is asked yet) and unchanged once the orchestrator
    writes the rulings, since it only checks items actually asked."""
    assert _asked_item_problems(_read_record()) == []

    asked = _synthetic_record(asked=True)
    assert _asked_item_problems(asked) == []
    for label in _OFFERED:
        offered = {item_id: label for item_id in ITEM_IDS}
        assert _asked_item_problems(_ruled_variant(asked, options=offered)) == [], label

    reversed_line = "; ".join(f"`{x}`" for x in reversed(_OFFERED))
    reordered = asked.replace(_expected_options_line("ACCOUNTED"), reversed_line, 1)
    assert reordered != asked
    assert _asked_item_problems(reordered) == [
        "ACCOUNTED: recorded options do not match OFFERED_OPTIONS"
    ]


def test_checkpoint_asked_item_check_fires_on_an_altered_question_or_label() -> None:
    """In memory only. Never reads or writes the committed record."""
    honest = _synthetic_record(asked=True)
    assert _asked_item_problems(honest) == []

    for item_id in ITEM_IDS:
        altered_question = honest.replace(QUESTIONS[item_id], "An altered question.", 1)
        assert altered_question != honest
        assert _asked_item_problems(altered_question) == [
            f"{item_id}: recorded question does not match QUESTIONS"
        ], item_id

        section = _synthetic_section(item_id, asked=True)
        label = OFFERED_OPTIONS[item_id][-1]
        altered_section = section.replace(f"`{label}`", f"`{label}, altered`", 1)
        assert altered_section != section
        altered_label = honest.replace(section, altered_section, 1)
        assert _asked_item_problems(altered_label) == [
            f"{item_id}: recorded options do not match OFFERED_OPTIONS"
        ], item_id

        reversed_line = "; ".join(f"`{x}`" for x in reversed(OFFERED_OPTIONS[item_id]))
        reordered_section = section.replace(_expected_options_line(item_id), reversed_line, 1)
        assert reordered_section != section
        reordered = honest.replace(section, reordered_section, 1)
        assert _asked_item_problems(reordered) == [
            f"{item_id}: recorded options do not match OFFERED_OPTIONS"
        ], item_id

    ruled_but_never_asked = _ruled_variant(
        _synthetic_record(), unrule=frozenset({"TRACEABLE", "ACCEPTANCE"})
    )
    problems = _asked_item_problems(ruled_but_never_asked)
    assert any("never recorded as asked" in problem for problem in problems), problems


def test_checkpoint_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other() -> None:
    """In memory only: a label never offered is reported for every item; `Other` with notes
    `none`, `""` or `" "` is reported for every item; `Other` with free-text notes is not, and
    neither is any offered label."""
    asked = _synthetic_record(asked=True)
    unoffered = _ruled_variant(asked)
    assert unoffered.count('"SYNTHETIC-OPTION"') == len(ITEM_IDS)
    problems = _asked_item_problems(unoffered)
    assert sum("is not offered or Other" in p for p in problems) == len(ITEM_IDS), problems

    bare_other = unoffered.replace('"SYNTHETIC-OPTION"', '"Other"')
    for empty_notes in ("none", '""', '" "'):
        variant = bare_other.replace(
            "**Free-text notes (verbatim):** none",
            f"**Free-text notes (verbatim):** {empty_notes}",
        )
        problems = _asked_item_problems(variant)
        assert sum("without free-text notes" in p for p in problems) == len(ITEM_IDS), (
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

    for label in _OFFERED:
        offered = {item_id: label for item_id in ITEM_IDS}
        assert _asked_item_problems(_ruled_variant(asked, options=offered)) == [], offered


_PREFERENCE_RE: Final[re.Pattern[str]] = re.compile(r"(?i)recommend|prefer(?!ence\.)|suggest|advis")


def test_checkpoint_no_label_description_or_question_carries_a_recommendation() -> None:
    assert set(OFFERED_OPTIONS.values()) == {_OFFERED}
    for item_id in ITEM_IDS:
        assert "No option carries a preference." in QUESTIONS[item_id], item_id
        assert not _PREFERENCE_RE.search(QUESTIONS[item_id]), item_id
        assert not _PREFERENCE_RE.search(ITEM_TITLES[item_id]), item_id
        assert set(OPTION_DESCRIPTIONS[item_id]) == set(OFFERED_OPTIONS[item_id]), item_id
        for label in OFFERED_OPTIONS[item_id]:
            assert not _PREFERENCE_RE.search(label), label
            assert not _PREFERENCE_RE.search(OPTION_DESCRIPTIONS[item_id][label]), (item_id, label)
    assert "(Recommended)" not in _read_record()


def test_checkpoint_every_header_is_at_most_twelve_characters() -> None:
    assert set(ITEM_HEADERS) == set(ITEM_IDS)
    for item_id in ITEM_IDS:
        header = ITEM_HEADERS[item_id]
        assert len(header) <= 12, (item_id, header)
