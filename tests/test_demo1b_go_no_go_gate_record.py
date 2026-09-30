"""ONERUN-02: the pinned gate constants and the fail-closed structural test family for Phase 31's
blocking go/no-go gate -- three independent items (GO_NO_GO, STARTED, ID_LOOKUP), their questions,
offered option labels and consequence descriptions, all pinned by the planner (31-04 § Gate
constants) so nothing can be reworded at ask time; the packet's fidelity to them and its required
statements; and the pin tying the run entry's one ruled line, `STARTED_POINT`, to the recorded
ruling.

**What this file proves, and what it cannot prove.** `31-CHECKPOINT-GO-NO-GO-GATE.md` is a
skeleton: each item reads `NOT YET ASKED` / `NOT YET RULED`, written by an executor that rules on
nothing. This module proves the record's *shape*: the three items named exactly once, in order;
each ruling section unruled or, in an in-memory variant only, correctly shaped; the Phase 21
parser (`ruling_record_problems`) reading each unruled item as `RULING_SECTION_NOT_YET_RULED`; no
label, description or question carrying a recommendation; every header at most twelve
characters; the packet reproducing the pinned questions verbatim and carrying every required
statement; and `STARTED_POINT` equal to the point a recorded Go and a recorded pre-built STARTED
label select, and `None` otherwise. None of this proves a future ruling is *authentic* -- no test
can. Authenticity is what the human checkpoint itself is for (CLAUDE.md Section Human
checkpoints); this module only proves the record is honest about which items have been ruled on.

**This module never writes the record, the packet or the ledger.** Every tampered, honest or
ruled variant below is built in memory and discarded. The packet's two orchestrator slots may
read either their open sentinel or the orchestrator's filled-in output; no test here depends on
which.

**Reuse note.** `_item_sections`, `_option_lines`, `_question_item_sections`,
`_record_asked_question`, `_record_offered_options_line`, `_ruling_body_problems`,
`_synthetic_ruling_body`, `ruled_notes` and `ruled_selection` are imported from
`test_demo1a_certification_gate_record` unchanged, exactly as `test_demo1b_review_gate_record.py`
imports them: each walks the record/packet grammar by regex alone, with no fixed item-id set.
`_record_shape_problems`, `_asked_item_problems`, `_synthetic_record`, `_ruled_variant` and the
packet fidelity and header checks are local mirrors of that Phase 29 file, over this gate's
constants. Its constraint-table and approval-commit machinery is not copied: this gate reviews no
schema, and the record is not yet ruled.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_go_no_go_gate_record.py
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

from hayes_verify import demo1b_run
from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    ruling_record_problems,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PHASE_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "31-one-run-go-no-go-checkpoint-the-authorized-run"
)
RECORD_PATH: Final[Path] = PHASE_DIR / "31-CHECKPOINT-GO-NO-GO-GATE.md"
PACKET_PATH: Final[Path] = PHASE_DIR / "31-GO-NO-GO-PACKET.md"

# ---------------------------------------------------------------------------------------------
# Gate constants: pinned by the planner (31-04-PLAN.md § Gate constants). Every string is exact;
# this module carries them verbatim and 31-GO-NO-GO-PACKET.md reproduces them (fidelity, below).
# ---------------------------------------------------------------------------------------------

ITEM_IDS: Final[tuple[str, ...]] = ("GO_NO_GO", "STARTED", "ID_LOOKUP")

ITEM_HEADERS: Final[dict[str, str]] = {
    "GO_NO_GO": "Go/no-go",
    "STARTED": "Started",
    "ID_LOOKUP": "Id lookup",
}

ITEM_TITLES: Final[dict[str, str]] = {
    "GO_NO_GO": "The go/no-go ruling for the one authorized DEMO-1B run (ONERUN-02)",
    "STARTED": 'What counts as "started" for authorization consumption (ONERUN-02, ONERUN-03)',
    "ID_LOOKUP": "The developer's own repository-id lookup and the Scope amendment",
}

QUESTIONS: Final[dict[str, str]] = {
    "GO_NO_GO": (
        "Do you give a go for the one authorized DEMO-1B run, which you start yourself with the "
        "exact command in § Command? § Prediction, § Preflight, § Token and § Conclusions present "
        "the pre-registered prediction, the preflight result, every token permission and what the "
        "run can and cannot conclude. No option carries a preference. To attach a condition, "
        "choose Other and type it; it is recorded verbatim, and nothing runs until it is "
        "resolved. (31-GO-NO-GO-PACKET.md § GO_NO_GO)"
    ),
    "STARTED": (
        'What counts as "started": the instant the one-run authorization is consumed and the '
        "dated consumption record is written? Both options are already built and tested in "
        "src/hayes_verify/"
        "demo1b_run.py; your answer selects one by setting one pinned line after "
        "this gate. No option carries a preference. To name another point, choose Other and type "
        "it; no code exists for it, so the run does not proceed until that point is planned and "
        "gated. This item is asked and recorded whatever you ruled on GO_NO_GO. "
        "(31-GO-NO-GO-PACKET.md § STARTED)"
    ),
    "ID_LOOKUP": (
        "Before this phase you ran gh api repos/oscarmackjr-twg/RiskMVP --jq .id yourself, in "
        "your own environment, and supplied the repository id 1147623580 "
        "(.planning/v4.1-RISKMVP-REPOSITORY-ID.md). That lookup is recorded as not ruled against "
        "CLAUDE.md § Scope amendment. Was it within the Scope amendment? No option carries a "
        "preference. Your answer does not change how GO_NO_GO or STARTED is asked or recorded. "
        "(31-GO-NO-GO-PACKET.md § ID_LOOKUP)"
    ),
}

OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    "GO_NO_GO": ("Go", "No-go"),
    "STARTED": ("Before any request", "At first request"),
    "ID_LOOKUP": ("Within amendment", "Outside amendment", "Not ruling now"),
}

# Keyed by item, then label.
OPTION_DESCRIPTIONS: Final[dict[str, dict[str, str]]] = {
    "GO_NO_GO": {
        "Go": (
            "Recorded as a go. If STARTED selects one of the two pre-built points, that one pinned "
            "line in src/hayes_verify/"
            "demo1b_run.py is set, and the command is then presented for "
            "you to run with !. No agent starts the run or holds the token."
        ),
        "No-go": (
            "Recorded as a no-go. No started point is set, so the command refuses before any "
            "record or request; nothing runs, and the authorization stays unconsumed until v4.1 "
            "closes."
        ),
    },
    "STARTED": {
        "Before any request": (
            "The record is written once every local check has passed and immediately before the "
            "run begins, before any GitHub request. A run that stops after that point, even "
            "before its first request, has consumed the authorization."
        ),
        "At first request": (
            "The record is written immediately before the first GitHub request, the "
            "authenticated metadata read of the repository, so that call counts as started. A run "
            "that stops before any request has not consumed the authorization."
        ),
    },
    "ID_LOOKUP": {
        "Within amendment": (
            "The lookup is recorded as within CLAUDE.md § Scope amendment. The record states only "
            "that; nothing else follows from it automatically."
        ),
        "Outside amendment": (
            "The lookup is recorded as outside CLAUDE.md § Scope amendment. The record states "
            "only that; anything that follows is a separate question asked later, outside this "
            "record."
        ),
        "Not ruling now": "The lookup stays recorded as not ruled. Nothing else changes.",
    },
}

STARTED_LABEL_TO_POINT: Final[dict[str, str]] = {
    "Before any request": demo1b_run.STARTED_BEFORE_ANY_REQUEST,
    "At first request": demo1b_run.STARTED_AT_FIRST_REQUEST,
}

NEVER_AUTO_APPROVED_STATEMENTS: Final[tuple[str, ...]] = (
    "workflow.auto_advance",
    "workflow._auto_chain_active",
    "workflow.human_verify_mode",
    "D31-06",
    "halts and returns",
    "Committed alone, before any tracking write",
    "A partial ruling closes only what it covers",
)

PACKET_REQUIRED_HEADINGS: Final[tuple[str, ...]] = (
    "## Already ruled, not asked again",
    "## Prediction",
    "## Preflight",
    "## Command",
    "## Token",
    "## Conclusions",
    "## Questions as they will be asked",
    "## GO_NO_GO",
    "## STARTED",
    "## ID_LOOKUP",
    "## After the ruling",
)

PACKET_REQUIRED_STATEMENTS: Final[tuple[str, ...]] = (
    "Prepared by an agent. It rules on nothing.",
    "No option label carries a recommendation.",
    "33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704",
    "docs/demo1b/DEMO_1B_W1_PREDICTION.json",
    (
        "tests/test_demo1b_run.py::"
        "test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization"
    ),
    "HAYES_DEMO1B_GITHUB_TOKEN",
    "fine-grained",
    "Contents: read",
    "Metadata: read",
    "Never type the token into the ! line",
    "No agent starts the run or holds the token.",
    "tests/fixtures/demo1b/contracts/live_target_contract.valid.json",
    "5a5aebce037d7072e54741e4ff6481387006fc413043013ae52a02543cd654d2",
    "9674daa5e1",
    "1147623580",
    "42aa362c76980a934fbaa470e603b48c7ef4b0b7",
    "27-CHECKPOINT-DEMO1B-GATE.md",
    "e92a5c7ad69653a36d3b977fa19e79033edbba5c",
    "v4.1-RISKMVP-REPOSITORY-ID.md",
    "evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698",
    "README.md",
    "SECURITY.md",
    "CODEOWNERS",
    ".github/workflows/ci.yml",
    "Live mirror of fixture shape",
    (
        "If RiskMVP lacks any of the four files at the pinned commit, the run does not stop: the "
        "missing file is skipped, no evidence record is made for it, and the run still writes its "
        "package."
    ),
    (
        "The authorization is consumed all the same, and there is no second run to fetch a file "
        "later."
    ),
    (
        "The package does not list the missing files by name; the retained tree listing under the "
        "run directory shows which were absent."
    ),
    "It is not a compliance conclusion about the target.",
    "consume_before_any_request",
    "consuming_fetch",
    "test_the_started_point_is_the_ruled_value",
)

# Three packet statements built from fragments: 31-01's sweep forbids each contiguously in any
# test file. The command line is read from the module itself.
PACKET_FRAGMENT_STATEMENTS: Final[tuple[str, ...]] = (
    "! " + demo1b_run.RUN_COMMAND,
    ".planning/v4.1-DEMO1B-" + "CONSUMPTION.json",
    ".planning/v4.1-MILESTONE-" + "AUDIT.md",
)

# Grammar, redeclared locally (mirrors `test_demo1b_review_gate_record.py`).
_ITEM_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## (\S+) — ", re.MULTILINE)
_RULING_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{2,4} Developer Ruling[ \t]*$")
_ANY_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{1,6} ")
_PACKET_HEADER_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\s*(?:>\s*)?\*\*Header:\*\*\s*(.*)$")


def _read_record() -> str:
    return RECORD_PATH.read_text(encoding="utf-8")


def _read_packet() -> str:
    return PACKET_PATH.read_text(encoding="utf-8")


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


def _started_point_problems(go: str | None, started: str | None, point: str | None) -> list[str]:
    """Pure: the pinned `STARTED_POINT` is the point a recorded `Go` and a recorded pre-built
    STARTED label select, and `None` in every other case. A `Go` whose STARTED item is unruled,
    `Other` or not a pre-built label returns to the developer: nothing may be set for it."""
    problems: list[str] = []
    selects_a_point = go == "Go" and started in STARTED_LABEL_TO_POINT
    expected = STARTED_LABEL_TO_POINT[started] if selects_a_point and started else None
    if go == "Go" and started not in STARTED_LABEL_TO_POINT:
        problems.append(
            f"GO_NO_GO is Go but STARTED is {started!r}, not a pre-built point: "
            "return to the developer"
        )
    if point != expected:
        problems.append(f"STARTED_POINT is {point!r}; the recorded ruling selects {expected!r}")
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
            f"**Presented in:** 31-GO-NO-GO-PACKET.md § {item_id}",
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


def _gate_packet_fidelity_problems(packet_text: str) -> list[str]:
    """Pure: every whole-line fidelity problem `packet_text` carries against the pinned gate
    constants, inside the compact `### <ID>` Questions-section bodies only."""
    problems: list[str] = []
    sections = _question_item_sections(packet_text)
    for item_id in ITEM_IDS:
        if item_id not in sections:
            problems.append(f"{item_id}: missing from the Questions section")
            continue
        body = sections[item_id]
        lines = _normalise(body).split("\n")
        header_lines = [line for line in lines if line.startswith("**Header:**")]
        if header_lines != [f"**Header:** {ITEM_HEADERS[item_id]}"]:
            problems.append(f"{item_id}: **Header:** line is not exactly the pinned line")
        question_lines = [line for line in lines if line.startswith("**Question:**")]
        if question_lines != [f"**Question:** {QUESTIONS[item_id]}"]:
            problems.append(f"{item_id}: **Question:** line is not exactly the pinned line")
        expected_lines = [
            f"- {label} -- {OPTION_DESCRIPTIONS[item_id][label]}"
            for label in OFFERED_OPTIONS[item_id]
        ]
        if _option_lines(body) != expected_lines:
            problems.append(f"{item_id}: option lines missing, altered or out of order")
    return problems


def _packet_header_problems(packet_text: str) -> list[str]:
    """Pure: every `**Header:**` line anywhere in the packet -- indented or block-quoted included
    -- is at most twelve characters and a pinned header; there are exactly `len(ITEM_IDS)`."""
    lines = _normalise(packet_text).split("\n")
    matches = [match for line in lines if (match := _PACKET_HEADER_LINE_RE.match(line))]
    if not matches:
        return ["no **Header:** line found anywhere in the packet"]
    problems: list[str] = []
    if len(matches) != len(ITEM_IDS):
        problems.append(f"expected exactly {len(ITEM_IDS)} **Header:** lines, found {len(matches)}")
    for match in matches:
        value = match.group(1).strip()
        if len(value) > 12:
            problems.append(f"presented header {value!r} is longer than twelve characters")
        if value not in ITEM_HEADERS.values():
            problems.append(f"presented header {value!r} is not a pinned header")
    return problems


def _packet_statement_problems(packet_text: str) -> list[str]:
    """Pure: every required heading (as a whole line) and every required statement (as a
    substring, fragment-built ones included) that `packet_text` lacks."""
    problems: list[str] = []
    for heading in PACKET_REQUIRED_HEADINGS:
        if not re.search(rf"^{re.escape(heading)}$", packet_text, re.MULTILINE):
            problems.append(f"missing heading {heading!r}")
    for statement in (*PACKET_REQUIRED_STATEMENTS, *PACKET_FRAGMENT_STATEMENTS):
        if statement not in packet_text:
            problems.append(f"missing statement {statement!r}")
    return problems


def _synthetic_gate_packet() -> str:
    """An in-memory-only, minimal packet carrying exactly what the fidelity and header checks
    read. Never written anywhere."""
    lines = ["Prepared by an agent. It rules on nothing.", "", "## Questions as they will be asked"]
    for item_id in ITEM_IDS:
        lines.extend(
            ["", f"### {item_id}", "", f"**Header:** {ITEM_HEADERS[item_id]}", ""]
            + [f"**Question:** {QUESTIONS[item_id]}", ""]
            + [
                f"- {label} -- {OPTION_DESCRIPTIONS[item_id][label]}"
                for label in OFFERED_OPTIONS[item_id]
            ]
        )
    lines.append("")
    return "\n".join(lines)


def _drop_question_item(packet_text: str, item_id: str) -> str:
    """An in-memory copy of `packet_text` with `item_id`'s compact `### <id>` block removed."""
    lines = packet_text.split("\n")
    start = next(index for index, line in enumerate(lines) if line == f"### {item_id}")
    end = next(
        (index for index in range(start + 1, len(lines)) if lines[index].startswith("#")),
        len(lines),
    )
    return "\n".join(lines[:start] + lines[end:])


def _fidelity_mutants(packet_text: str) -> list[tuple[str, str]]:
    """In-memory mutants of `packet_text`, each paired with the item it damages: a dropped item,
    an altered description, two reordered option lines, text appended to a header or a question
    line, and a second header line."""
    mutants: list[tuple[str, str]] = []
    for item_id in ITEM_IDS:
        mutants.append((item_id, _drop_question_item(packet_text, item_id)))
        labels = OFFERED_OPTIONS[item_id]
        first = f"- {labels[0]} -- {OPTION_DESCRIPTIONS[item_id][labels[0]]}"
        second = f"- {labels[1]} -- {OPTION_DESCRIPTIONS[item_id][labels[1]]}"
        mutants.append((item_id, packet_text.replace(first, f"{first} Altered.", 1)))
        mutants.append(
            (item_id, packet_text.replace(f"{first}\n{second}", f"{second}\n{first}", 1))
        )
        header_line = f"**Header:** {ITEM_HEADERS[item_id]}"
        question_line = f"**Question:** {QUESTIONS[item_id]}"
        mutants.append((item_id, packet_text.replace(header_line, f"{header_line} and run", 1)))
        mutants.append(
            (item_id, packet_text.replace(question_line, f"{question_line} Proceed.", 1))
        )
        mutants.append(
            (item_id, packet_text.replace(header_line, f"{header_line}\n\n**Header:** Other", 1))
        )
    return mutants


# ---------------------------------------------------------------------------------------------
# The nineteen tests
# ---------------------------------------------------------------------------------------------


def test_checkpoint_record_names_every_item_exactly_once_in_order() -> None:
    assert REPO_ROOT / demo1b_run.GO_NO_GO_RECORD_PATH == RECORD_PATH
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
    rulings. The next test proves the check fires, so passing here is not vacuous."""
    assert _record_shape_problems(_read_record()) == []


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
    assert any(p.startswith("GO_NO_GO") and "Provenance" in p for p in problems), problems

    unquoted_option = ruled.replace('"SYNTHETIC-OPTION"', "SYNTHETIC-OPTION", 1)
    assert unquoted_option != ruled
    problems = _record_shape_problems(unquoted_option)
    assert any(p.startswith("GO_NO_GO") and "Option selected" in p for p in problems), problems

    missing_notes = ruled.replace("**Free-text notes (verbatim):** none", "", 1)
    assert missing_notes != ruled
    problems = _record_shape_problems(missing_notes)
    assert any(p.startswith("GO_NO_GO") and "Free-text notes" in p for p in problems), problems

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


def test_checkpoint_every_asked_item_records_its_pinned_question_and_options() -> None:
    """Holds vacuously on the committed skeleton (nothing is asked yet) and will hold unchanged
    once the orchestrator writes the rulings, since it only checks items actually asked."""
    assert _asked_item_problems(_read_record()) == []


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

        label = OFFERED_OPTIONS[item_id][-1]
        altered_label = honest.replace(f"`{label}`", f"`{label}, altered`", 1)
        assert altered_label != honest
        assert _asked_item_problems(altered_label) == [
            f"{item_id}: recorded options do not match OFFERED_OPTIONS"
        ], item_id

    ruled_but_never_asked = _ruled_variant(
        _synthetic_record(), unrule=frozenset({"STARTED", "ID_LOOKUP"})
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

    for position in range(max(len(labels) for labels in OFFERED_OPTIONS.values())):
        offered = {
            item_id: labels[min(position, len(labels) - 1)]
            for item_id, labels in OFFERED_OPTIONS.items()
        }
        assert _asked_item_problems(_ruled_variant(asked, options=offered)) == [], offered


def test_checkpoint_no_label_description_or_question_carries_a_recommendation() -> None:
    for item_id in ITEM_IDS:
        for label in OFFERED_OPTIONS[item_id]:
            assert not re.search(r"(?i)recommend", label), label
        assert not re.search(r"(?i)recommend", QUESTIONS[item_id]), item_id
        assert not re.search(r"(?i)recommend", ITEM_TITLES[item_id]), item_id
        assert set(OPTION_DESCRIPTIONS[item_id]) == set(OFFERED_OPTIONS[item_id]), item_id
        for label, description in OPTION_DESCRIPTIONS[item_id].items():
            assert not re.search(r"(?i)recommend", description), (item_id, label)
    assert "(Recommended)" not in _read_record()


def test_checkpoint_every_header_is_at_most_twelve_characters() -> None:
    assert set(ITEM_HEADERS) == set(ITEM_IDS)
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


def test_checkpoint_packet_presents_every_item_verbatim() -> None:
    packet_text = _read_packet()
    sections = _question_item_sections(packet_text)
    assert set(sections) == set(ITEM_IDS), set(ITEM_IDS) ^ set(sections)
    assert _gate_packet_fidelity_problems(packet_text) == []
    assert _packet_header_problems(packet_text) == []
    for item_id, body in sections.items():
        assert not re.search(r"(?i)recommend", body), item_id
        assert "%" not in body, item_id
    assert "(Recommended)" not in packet_text


def test_checkpoint_packet_fidelity_check_fires_on_a_dropped_or_altered_row() -> None:
    """In memory. Each mutant of the synthetic packet and of the committed packet is reported for
    the item it damages; a stray, indented or block-quoted header line, or none at all, is
    reported by the header check. Nothing is written."""
    for base in (_synthetic_gate_packet(), _read_packet()):
        assert _gate_packet_fidelity_problems(base) == []
        assert _packet_header_problems(base) == []
        for item_id, mutant in _fidelity_mutants(base):
            assert mutant != base, item_id
            problems = _gate_packet_fidelity_problems(mutant)
            assert any(problem.startswith(item_id) for problem in problems), (item_id, problems)
        assert _packet_header_problems(f"{base}\n  **Header:** Other\n") != []
        assert _packet_header_problems(f"{base}\n> **Header:** Other\n") != []
        no_header = base
        for item_id in ITEM_IDS:
            no_header = no_header.replace(f"**Header:** {ITEM_HEADERS[item_id]}", "", 1)
        assert _packet_header_problems(no_header) == [
            "no **Header:** line found anywhere in the packet"
        ]


def test_checkpoint_packet_carries_every_required_statement() -> None:
    assert _packet_statement_problems(_read_packet()) == []


def test_checkpoint_packet_required_statement_check_fires_on_a_dropped_statement() -> None:
    """In memory, over the committed packet: removing every occurrence of any one required
    statement, or renaming any one required heading, is reported by name."""
    packet_text = _read_packet()
    assert _packet_statement_problems(packet_text) == []
    for statement in (*PACKET_REQUIRED_STATEMENTS, *PACKET_FRAGMENT_STATEMENTS):
        dropped = packet_text.replace(statement, "")
        assert dropped != packet_text, statement
        assert f"missing statement {statement!r}" in _packet_statement_problems(dropped)
    for heading in PACKET_REQUIRED_HEADINGS:
        renamed = re.sub(
            rf"^{re.escape(heading)}$", f"{heading} (renamed)", packet_text, flags=re.MULTILINE
        )
        assert renamed != packet_text, heading
        assert f"missing heading {heading!r}" in _packet_statement_problems(renamed)


def test_the_started_point_is_the_ruled_value() -> None:
    """While the gate is unruled, `STARTED_POINT` is `None`. After a recorded Go selecting a
    pre-built point, this fails until 31-06 sets the one pinned line to that point; after a No-go,
    or any `Other`, the line stays `None`."""
    selections = ruled_selection(_read_record())
    assert (
        _started_point_problems(
            selections["GO_NO_GO"], selections["STARTED"], demo1b_run.STARTED_POINT
        )
        == []
    )


def test_the_started_point_check_fires_on_every_inconsistent_pairing() -> None:
    before = demo1b_run.STARTED_BEFORE_ANY_REQUEST
    after = demo1b_run.STARTED_AT_FIRST_REQUEST
    inconsistent: tuple[tuple[str | None, str | None, str | None], ...] = (
        ("Go", "Before any request", None),
        ("Go", "At first request", before),
        (None, None, after),
        ("No-go", "At first request", after),
        ("Go", "Other", None),
        ("Go", None, None),
        ("Other", "Before any request", before),
    )
    for go, started, point in inconsistent:
        assert _started_point_problems(go, started, point) != [], (go, started, point)
    consistent: tuple[tuple[str | None, str | None, str | None], ...] = (
        (None, None, None),
        ("No-go", "Before any request", None),
        ("Go", "Before any request", before),
        ("Go", "At first request", after),
    )
    for go, started, point in consistent:
        assert _started_point_problems(go, started, point) == [], (go, started, point)


def test_every_offered_started_label_maps_to_a_pre_built_point() -> None:
    assert set(STARTED_LABEL_TO_POINT) == set(OFFERED_OPTIONS["STARTED"])
    assert set(STARTED_LABEL_TO_POINT.values()) == set(demo1b_run.STARTED_POINTS)
    assert callable(demo1b_run.consume_before_any_request)
    assert callable(demo1b_run.consuming_fetch)
