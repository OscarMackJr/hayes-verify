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
ruled variant below is built in memory and discarded. The review packet (32-10) is read here, and
only read: its figures are proven equal to the committed acceptance packet and replay record, and
its wording is held to the pinned gate constants and to the no-conclusion rule.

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

import copy
import hashlib
import inspect
import json
import re
from itertools import combinations, product
from pathlib import Path
from typing import Final

import jsonschema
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

from hayes_verify import demo1a_git_reader
from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    blob_at_commit,
    ruling_record_problems,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / "32-demo-1-acceptance-certification"
RECORD_PATH: Final[Path] = PHASE_DIR / "32-CHECKPOINT-ACCEPTANCE-GATE.md"
PACKET_PATH: Final[Path] = PHASE_DIR / "32-ACCEPTANCE-REVIEW-PACKET.md"
DEMO1B_DOCS: Final[Path] = REPO_ROOT / "docs" / "demo1b"
ACCEPTANCE_PACKET_PATH: Final[Path] = DEMO1B_DOCS / "DEMO_1_ACCEPTANCE_PACKET.json"
REPLAY_RECORD_PATH: Final[Path] = DEMO1B_DOCS / "DEMO_1B_CERTIFYING_REPLAY.json"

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


def _read_packet() -> str:
    return PACKET_PATH.read_text(encoding="utf-8")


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
# The review packet's figure fidelity (32-10). Every figure line of the review packet is derived
# from the two committed documents by `expected_review_figure_lines`; nothing is typed by hand.
# ---------------------------------------------------------------------------------------------

FIGURE_SECTIONS: Final[tuple[str, ...]] = (
    "## The package",
    "## Replay",
    "## Comparison",
    "## Observations",
)

# The pinned order of a control's six per-control comparison fields (32-03).
PER_CONTROL_FIELD_ORDER: Final[tuple[str, ...]] = (
    "predicted_outcome",
    "predicted_applicability",
    "predicted_condition_codes",
    "predicted_refusal_code",
    "predicted_refusal_position",
    "predicted_refusing_check",
)

# The full 40-hex SHAs of the ruling commits the review packet cites, beyond those the committed
# packet and replay record already hold. Each must resolve through `read_commit`.
PINNED_CITED_COMMITS: Final[tuple[str, ...]] = (
    # Phase 27 closing review gate (the Scope amendment).
    "e92a5c7ad69653a36d3b977fa19e79033edbba5c",
    # Phase 28 W1 gate.
    "68e88ab4f38139dca5d61cc6b36e20ed6d67c1ef",
    # Phase 29 contract-review gate.
    "9674daa5e1dd840ca81d33225881b3cb5c2b2020",
    # Phase 31 go/no-go gate.
    "7e0c5e413e7c4ef4ac3e904ef98ee98348c2ec0f",
)

PACKET_REQUIRED_HEADINGS: Final[tuple[str, ...]] = (
    "## Already ruled, not asked again",
    "## The package",
    "## Replay",
    "## Comparison",
    "## Observations",
    "## Disclosures",
    "## What this packet cannot tell you",
    "## Questions as they will be asked",
    "## ACCOUNTED",
    "## TRACEABLE",
    "## ACCEPTANCE",
    "## After the ruling",
)

DISCLOSURE_IDS: Final[tuple[str, ...]] = (
    "W1",
    "W2",
    "W3",
    "W4",
    "W5",
    "SEAMLESS_CLASSES",
    "NO_PER_CONTROL_PASS_CRITERION",
    "WORKFLOW_FILE_WORDING",
    "ONE_COPY",
    "REPLAY_INJECTED_INPUTS",
    "PREDICTED_FIELDS_NOT_CARRIED",
    "ROWS_COMPARED_THROUGH_A_RULE",
    "REPLAY_AND_EXIT_ARE_NOT_ACCEPTANCE",
)

PACKET_REQUIRED_STATEMENTS: Final[tuple[str, ...]] = (
    "Prepared by an agent. It rules on nothing.",
    "No option label carries a preference.",
    "No agent conclusion is offered on any item.",
    "Exit code 0, a byte-identical replay and a sealed package are not acceptance.",
    "A count is not a verdict.",
    "It is not a compliance conclusion about the target.",
    "There is no second run.",
    "7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e",
    "33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704",
    "a0117dfbeb998b9ab98c88c49b53ba5a0414d120",
    "docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json",
    "docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.md",
    "docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json",
    "docs/demo1b/DEMO_1B_W1_PREDICTION.json",
    "docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json",
    "Strict, with disclosed injection",
    "Third status: not carried by the package",
    "Not carried by the package (Recommended)",
    "Equal, each naming its rule (Recommended)",
    "D32-18",
    "D32-19",
    "D32-20",
    "D32-21",
    "NOT_CARRIED_BY_THE_PACKAGE",
    "IS_MEMBER_OF",
    "EQUALS_MAPPED_FIELD",
    "EQUALS_COMPOSED_REPOSITORY_URL",
    "evidence_citations is empty for 21 of 21 control results.",
    "the wording doesn't matter to my Go ruling, record that",
    "1e53ee1c3bc50bf31d068c367f5132058fc09bd4",
    (
        "The package is one copy on this machine; the replay can be performed again only while "
        "that copy exists."
    ),
    *DISCLOSURE_IDS,
    "ACCEPTED",
    "NOT_ACCEPTED",
    "NOT_RULED",
    "OTHER_UNRESOLVED",
    "test_the_acceptance_state_is_a_function_of_the_acceptance_item_alone",
)

_FIGURE_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^- [^`]+: `[^`]*`")
_REVIEW_TOKEN_RES: Final[tuple[re.Pattern[str], ...]] = (
    re.compile(r"\b[0-9a-f]{64}\b"),
    re.compile(r"\b[0-9a-f]{40}\b"),
    re.compile(r"\bEV-[0-9]{4}\b"),
    re.compile(r"\bRESP-[0-9]{4}\b"),
    re.compile(r"\bEMS-CTRL-[0-9]{3}\b"),
)


def _figure(label: str, value: object) -> str:
    return f"- {label}: `{value}`"


def _truth(flag: object) -> str:
    return "true" if flag else "false"


def _status_counts(rows: list[dict]) -> list[tuple[str, int]]:
    counts: dict[str, int] = {}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    return sorted(counts.items())


def expected_review_figure_lines(
    acceptance_packet: dict, replay_record: dict, replay_record_sha256: str
) -> dict[str, list[str]]:
    """Pure: the figure lines (`- <label>: ` plus one backticked value) the review packet must
    carry, by section heading, derived from the two committed documents alone."""
    subject = acceptance_packet["subject"]
    output = replay_record["output"]
    comparison = acceptance_packet["comparison"]
    not_predicted = acceptance_packet["not_predicted"]
    ledger = not_predicted["request_ledger"]
    tree = not_predicted["retained_tree"]

    package = [
        _figure("package sha256", subject["package_sha256"]),
        _figure("package kind", subject["package_kind"]),
        _figure("target id", subject["target_id"]),
        _figure("target commit", subject["target_commit_sha"]),
        _figure("run status", acceptance_packet["run_status"]),
        _figure("control count", acceptance_packet["control_count"]),
    ]
    for state, count in sorted(acceptance_packet["per_state_counts"].items()):
        package.append(_figure(f"controls {state}", count))

    replay = [
        _figure("replay record sha256", replay_record_sha256),
        _figure("output sha256", replay_record["output_sha256"]),
        _figure("sealed package sha256", output["sealed_package_sha256"]),
        _figure("replayed package sha256", output["replayed_package_sha256"]),
        _figure("retained files compared", output["retained_file_count"]),
        _figure("artifacts consumed", output["consumed_artifact_count"]),
        _figure("measured at head", replay_record["measured_at_head"]),
    ]

    compare: list[str] = []
    for status, count in _status_counts(comparison["per_control_rows"]):
        compare.append(_figure(f"per-control rows {status}", count))
    for status, count in _status_counts(comparison["run_level_rows"]):
        compare.append(_figure(f"run-level rows {status}", count))
    by_control: dict[str, dict[str, str]] = {}
    for row in comparison["per_control_rows"]:
        by_control.setdefault(row["control_id"], {})[row["field"]] = row["status"]
    for control in acceptance_packet["controls"]:
        statuses = by_control.get(control["control_id"], {})
        compare.append(
            _figure(
                control["control_id"],
                " ".join(statuses.get(field, "MISSING") for field in PER_CONTROL_FIELD_ORDER),
            )
        )

    observed: list[str] = []
    for stage in ledger["stages"]:
        observed.append(_figure(f"requests {stage['stage']}", stage["request_count"]))
    observed.append(_figure("requests total", ledger["request_total"]))
    observed.append(
        _figure(
            "evidence record ids",
            ", ".join(record["evidence_record_id"] for record in not_predicted["evidence_records"]),
        )
    )
    observed.append(_figure("evidence records", not_predicted["evidence_record_count"]))
    for ruled in not_predicted["ruled_paths"]:
        listed = _truth(ruled["listed_in_retained_tree"])
        observed.append(_figure(f"{ruled['path']} listed in retained tree", listed))
    observed.append(_figure("retained tree entries", tree["entry_count"]))
    observed.append(_figure("retained tree truncated", _truth(tree["truncated"])))

    return dict(zip(FIGURE_SECTIONS, (package, replay, compare, observed), strict=True))


def _h2_sections(text: str) -> dict[str, list[str]]:
    """Pure: each `## ` heading line (exactly two hashes) to the lines under it, up to the next."""
    sections: dict[str, list[str]] = {}
    current: list[str] | None = None
    for line in _normalise(text).split("\n"):
        if line.startswith("## "):
            current = sections.setdefault(line.rstrip(), [])
        elif current is not None:
            current.append(line)
    return sections


def _canonical_text(document: dict) -> str:
    return json.dumps(document, indent=2, sort_keys=True, ensure_ascii=False)


def _review_tokens(text: str) -> set[str]:
    return {token for pattern in _REVIEW_TOKEN_RES for token in pattern.findall(text)}


def review_packet_figure_problems(
    packet_text: str,
    acceptance_packet: dict,
    replay_record: dict,
    replay_record_sha256: str,
) -> list[str]:
    """Pure: every figure the review packet gets wrong. An expected figure line missing from its
    section; a `- <label>: ` figure line in one of the four sections that is not expected; and any
    digest, commit or record id anywhere in the packet that neither document (nor
    `PINNED_CITED_COMMITS`) holds."""
    expected = expected_review_figure_lines(acceptance_packet, replay_record, replay_record_sha256)
    sections = _h2_sections(packet_text)
    problems: list[str] = []
    for heading in FIGURE_SECTIONS:
        if heading not in sections:
            problems.append(f"missing section {heading!r}")
            continue
        present = [line for line in sections[heading] if _FIGURE_LINE_RE.match(line)]
        for line in expected[heading]:
            if line not in present:
                problems.append(f"{heading}: expected figure line missing: {line}")
        for line in present:
            if line not in expected[heading]:
                problems.append(f"{heading}: unexpected figure line: {line}")
    known = (
        _review_tokens(_canonical_text(acceptance_packet))
        | _review_tokens(_canonical_text(replay_record))
        | set(PINNED_CITED_COMMITS)
    )
    for token in sorted(_review_tokens(packet_text) - known):
        problems.append(f"token not in the committed records: {token}")
    return problems


def _synthetic_review_records() -> tuple[dict, dict, str]:
    """Small hand-built acceptance packet and replay record carrying only the keys
    `expected_review_figure_lines` reads. Two controls. Never written anywhere."""
    package_sha = hashlib.sha256(b"synthetic package").hexdigest()
    rows = []
    for control_id in ("EMS-CTRL-001", "EMS-CTRL-002"):
        for field in PER_CONTROL_FIELD_ORDER:
            carried = field not in ("predicted_refusal_position", "predicted_refusing_check")
            rows.append(
                {
                    "control_id": control_id,
                    "field": field,
                    "status": "EQUAL" if carried else "NOT_CARRIED_BY_THE_PACKAGE",
                }
            )
    acceptance_packet = {
        "subject": {
            "package_sha256": package_sha,
            "package_kind": "SYNTHETIC_PACKAGE",
            "target_id": "TARGET-synthetic",
            "target_commit_sha": hashlib.sha1(b"synthetic target").hexdigest(),
            "replay_record": {"sha256": hashlib.sha256(b"synthetic replay").hexdigest()},
        },
        "run_status": "SYNTHETIC_STATUS",
        "control_count": 2,
        "per_state_counts": {"PASS": 0, "UNSUPPORTED": 2},
        "controls": [{"control_id": "EMS-CTRL-001"}, {"control_id": "EMS-CTRL-002"}],
        "comparison": {
            "per_control_rows": rows,
            "run_level_rows": [
                {"control_id": None, "field": "run.status", "status": "EQUAL"},
                {
                    "control_id": None,
                    "field": "run.exit_code",
                    "status": "NOT_CARRIED_BY_THE_PACKAGE",
                },
            ],
        },
        "not_predicted": {
            "request_ledger": {
                "request_total": 5,
                "stages": [
                    {"stage": "STAGE_ONE", "request_count": 2},
                    {"stage": "STAGE_TWO", "request_count": 3},
                ],
            },
            "evidence_records": [
                {"evidence_record_id": "EV-0001"},
                {"evidence_record_id": "EV-0002"},
            ],
            "evidence_record_count": 2,
            "ruled_paths": [
                {"path": "README.md", "listed_in_retained_tree": True},
                {"path": "SECURITY.md", "listed_in_retained_tree": False},
            ],
            "retained_tree": {"entry_count": 7, "truncated": False},
        },
    }
    replay_record = {
        "output_sha256": hashlib.sha256(b"synthetic output").hexdigest(),
        "measured_at_head": hashlib.sha1(b"synthetic head").hexdigest(),
        "output": {
            "sealed_package_sha256": package_sha,
            "replayed_package_sha256": package_sha,
            "retained_file_count": 4,
            "consumed_artifact_count": 5,
        },
    }
    return acceptance_packet, replay_record, hashlib.sha256(b"synthetic replay").hexdigest()


def _synthetic_review_text(expected: dict[str, list[str]]) -> str:
    """In-memory review text: the four figure headings, each with its expected lines, a table row
    the figure grammar must not read, and a prose line."""
    lines = ["Prepared by an agent. It rules on nothing.", ""]
    for heading in FIGURE_SECTIONS:
        lines.extend([heading, "", *expected[heading], ""])
    lines.extend(["| run.status | EQUAL |", "", "A prose line with no figure.", ""])
    return "\n".join(lines)


def _packet_statement_problems(packet_text: str) -> list[str]:
    """Pure: every required heading (as a whole line) and every required statement (as a
    substring) that `packet_text` lacks."""
    problems: list[str] = []
    for heading in PACKET_REQUIRED_HEADINGS:
        if not re.search(rf"^{re.escape(heading)}$", packet_text, re.MULTILINE):
            problems.append(f"missing heading {heading!r}")
    for statement in PACKET_REQUIRED_STATEMENTS:
        if statement not in packet_text:
            problems.append(f"missing statement {statement!r}")
    return problems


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


# ---------------------------------------------------------------------------------------------
# The review packet's figure functions, proven over synthetic records (32-10 Task 1)
# ---------------------------------------------------------------------------------------------


def test_the_expected_review_figure_lines_are_derived_from_the_two_records() -> None:
    packet, replay, replay_sha = _synthetic_review_records()
    expected = expected_review_figure_lines(packet, replay, replay_sha)
    assert tuple(expected) == FIGURE_SECTIONS
    for heading, lines in expected.items():
        assert lines, heading
        for line in lines:
            assert re.fullmatch(r"- [^`]+: `[^`]+`", line), (heading, line)

    compare = expected["## Comparison"]
    assert "- per-control rows EQUAL: `8`" in compare
    assert "- per-control rows NOT_CARRIED_BY_THE_PACKAGE: `4`" in compare
    assert "- run-level rows EQUAL: `1`" in compare
    assert "- run-level rows NOT_CARRIED_BY_THE_PACKAGE: `1`" in compare
    status_line = (
        "EQUAL EQUAL EQUAL EQUAL NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE"
    )
    assert compare[-2:] == [
        f"- EMS-CTRL-001: `{status_line}`",
        f"- EMS-CTRL-002: `{status_line}`",
    ]
    assert "- requests total: `5`" in expected["## Observations"]
    assert "- evidence record ids: `EV-0001, EV-0002`" in expected["## Observations"]
    assert "- README.md listed in retained tree: `true`" in expected["## Observations"]
    assert "- SECURITY.md listed in retained tree: `false`" in expected["## Observations"]

    # One row changed: exactly the count lines and that control's status line move.
    packet["comparison"]["per_control_rows"][3]["status"] = "DIFFERENT"
    changed = expected_review_figure_lines(packet, replay, replay_sha)
    assert changed != expected
    for heading in FIGURE_SECTIONS:
        if heading != "## Comparison":
            assert changed[heading] == expected[heading], heading
    moved = set(expected["## Comparison"]) ^ set(changed["## Comparison"])
    changed_line = (
        "EQUAL EQUAL EQUAL DIFFERENT NOT_CARRIED_BY_THE_PACKAGE NOT_CARRIED_BY_THE_PACKAGE"
    )
    assert moved == {
        "- per-control rows EQUAL: `8`",
        "- per-control rows EQUAL: `7`",
        "- per-control rows DIFFERENT: `1`",
        f"- EMS-CTRL-001: `{status_line}`",
        f"- EMS-CTRL-001: `{changed_line}`",
    }, moved
    assert changed["## Comparison"][-1] == expected["## Comparison"][-1]


def test_the_review_packet_figure_check_fires_on_a_planted_mismatch() -> None:
    packet, replay, replay_sha = _synthetic_review_records()
    expected = expected_review_figure_lines(packet, replay, replay_sha)
    honest = _synthetic_review_text(expected)
    assert review_packet_figure_problems(honest, packet, replay, replay_sha) == []

    package_sha = packet["subject"]["package_sha256"]
    flipped = ("0" if package_sha[0] != "0" else "1") + package_sha[1:]
    mutants = {
        "status count": honest.replace(
            "- per-control rows EQUAL: `8`", "- per-control rows EQUAL: `9`", 1
        ),
        "stage count": honest.replace(
            "- requests STAGE_ONE: `2`", "- requests STAGE_ONE: `3`", 1
        ),
        "digest": honest.replace(package_sha, flipped, 1),
        "unknown record id": honest.replace("EV-0002", "EV-9999", 1),
        "deleted line": honest.replace("- requests total: `5`\n", "", 1),
        "control status line": honest.replace(
            "- EMS-CTRL-002: `EQUAL EQUAL", "- EMS-CTRL-002: `EQUAL DIFFERENT", 1
        ),
        "extra figure line": honest.replace(
            "- requests total: `5`\n", "- requests total: `5`\n- requests extra: `1`\n", 1
        ),
        "loose token": honest + "\nSee EV-9999 for the rest.\n",
    }
    for name, mutant in mutants.items():
        assert mutant != honest, name
        assert review_packet_figure_problems(mutant, packet, replay, replay_sha) != [], name
    # The digest mutant is reported by the token rule as well as by the missing figure line.
    assert any(
        flipped in problem
        for problem in review_packet_figure_problems(mutants["digest"], packet, replay, replay_sha)
    )
    assert any(
        "EV-9999" in problem
        for problem in review_packet_figure_problems(
            mutants["unknown record id"], packet, replay, replay_sha
        )
    )
    assert any(
        problem.startswith("missing section")
        for problem in review_packet_figure_problems("", packet, replay, replay_sha)
    )


# ---------------------------------------------------------------------------------------------
# The review packet itself (32-10 Task 2)
# ---------------------------------------------------------------------------------------------


def test_checkpoint_packet_opens_prepared_by_an_agent_ruling_on_nothing() -> None:
    raw_bytes = PACKET_PATH.read_bytes()
    assert b"\r" not in raw_bytes
    packet_text = raw_bytes.decode("utf-8")
    first_paragraph = packet_text.split("\n\n", 1)[0]
    assert "Prepared by an agent. It rules on nothing." in first_paragraph
    positions = []
    for heading in PACKET_REQUIRED_HEADINGS:
        match = re.search(rf"^{re.escape(heading)}$", packet_text, re.MULTILINE)
        assert match, heading
        positions.append(match.start())
    assert positions == sorted(positions)


def test_checkpoint_packet_carries_every_required_statement() -> None:
    assert _packet_statement_problems(_read_packet()) == []


def test_checkpoint_packet_required_statement_check_fires_on_a_dropped_statement() -> None:
    """In memory, over the committed packet: removing every occurrence of any one required
    statement, or renaming any one required heading, is reported by name."""
    packet_text = _read_packet()
    assert _packet_statement_problems(packet_text) == []
    for statement in PACKET_REQUIRED_STATEMENTS:
        dropped = packet_text.replace(statement, "")
        assert dropped != packet_text, statement
        assert f"missing statement {statement!r}" in _packet_statement_problems(dropped)
    for heading in PACKET_REQUIRED_HEADINGS:
        renamed = re.sub(
            rf"^{re.escape(heading)}$", f"{heading} (renamed)", packet_text, flags=re.MULTILINE
        )
        assert renamed != packet_text, heading
        assert f"missing heading {heading!r}" in _packet_statement_problems(renamed)


def test_every_figure_the_review_packet_states_equals_the_committed_packet_and_replay_record() -> (
    None
):
    acceptance_packet = json.loads(ACCEPTANCE_PACKET_PATH.read_text(encoding="utf-8"))
    replay_bytes = REPLAY_RECORD_PATH.read_bytes()
    replay_record = json.loads(replay_bytes.decode("utf-8"))
    replay_sha = hashlib.sha256(replay_bytes).hexdigest()
    assert replay_sha == acceptance_packet["subject"]["replay_record"]["sha256"]
    assert review_packet_figure_problems(
        _read_packet(), acceptance_packet, replay_record, replay_sha
    ) == []
    for commit in PINNED_CITED_COMMITS:
        assert re.fullmatch(r"[0-9a-f]{40}", commit), commit
        assert demo1a_git_reader.read_commit(commit, repository_root=REPO_ROOT)["tree"], commit


# ---------------------------------------------------------------------------------------------
# The no-conclusion rule and the question fidelity checks (32-10 Task 3)
# ---------------------------------------------------------------------------------------------

_QUESTIONS_HEADING: Final[str] = "## Questions as they will be asked"


def _phase_record(phase_directory: str, file_name: str) -> Path:
    return REPO_ROOT / ".planning" / "phases" / phase_directory / file_name


# Every text a quoted span may be a verbatim substring of (D32-14, T-32-44). Nothing else is
# exempt: not a blockquote, not a pinned sentence outside quotes.
PINNED_QUOTE_SOURCES: Final[tuple[Path, ...]] = (
    PHASE_DIR / "32-DISCUSSION-LOG.md",
    _phase_record("27-certification-the-closing-review-gate", "27-CHECKPOINT-DEMO1B-GATE.md"),
    _phase_record("28-w1-diagnosis-blocking-ruling", "28-CHECKPOINT-W1-GATE.md"),
    _phase_record("29-live-contracts-schema-widening", "29-CHECKPOINT-CONTRACTS-GATE.md"),
    _phase_record(
        "31-one-run-go-no-go-checkpoint-the-authorized-run", "31-CHECKPOINT-GO-NO-GO-GATE.md"
    ),
    _phase_record("31-one-run-go-no-go-checkpoint-the-authorized-run", "31-RED-OBSERVATIONS.md"),
    REPO_ROOT / ".planning" / "v4.1-MILESTONE-START-RULINGS.md",
    REPO_ROOT / ".planning" / "v4.0-MILESTONE-START-RULINGS.md",
)

# Their string leaves, not their text, are the quotable material.
PINNED_QUOTE_JSON_SOURCES: Final[tuple[Path, ...]] = (
    DEMO1B_DOCS / "DEMO_1_ACCEPTANCE_DISCLOSURES.json",
    ACCEPTANCE_PACKET_PATH,
    REPLAY_RECORD_PATH,
)

QUOTED_TOKEN_PATTERN: Final[re.Pattern[str]] = re.compile(r"[A-Za-z0-9_./:@#=<>\[\]-]+")

VERDICT_WORDS: Final[frozenset[str]] = frozenset(
    {
        "met",
        "meets",
        "accepted",
        "acceptable",
        "satisfied",
        "satisfies",
        "traceable",
        "accounted",
        "compliant",
        "passes",
        "passed",
    }
)

RECORDED_SELECTION_PATTERN: Final[re.Pattern[str]] = re.compile(
    r'Selected, verbatim:(?:\*\*)?\s*(?:\*\*)?(?:"([^"]*)"|`([^`]*)`)'
)

AGENT_CONCLUSION_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"\brecommend"
    r"|\bwe (conclude|find|judge|believe)\b"
    r"|\b(is|are) (therefore |thus |fully |clearly )?"
    r"(met|satisfied|accepted|acceptable|accounted for|traceable)\b"
    r"|\bshould (be accepted|accept|select|rule|choose)\b"
    r"|\b(the|this) package (meets|does not meet)\b"
    r"|\b(as expected|as predicted)\b",
    re.IGNORECASE,
)

# The sentence form "<limb, control, package> is/are <verdict>". QUOTEDSPAN is the placeholder an
# exempt quoted or backticked span is replaced by, so a verdict cannot hide in a quoted fragment.
AGENT_VERDICT_FORM_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"\b(limb|limbs|control|controls|package|criterion|item|accounted|traceable|acceptance)\b"
    r"(\s+\S+){0,2}?\s+(is|are)\s+(not\s+)?"
    r"(QUOTEDSPAN|met|meets|accepted|acceptable|satisfied|satisfies|traceable|accounted"
    r"|compliant|passes|passed)\b",
    re.IGNORECASE,
)

# The one sentence outside the Questions section that names the gate's option labels.
PINNED_OPTION_LABEL_SENTENCE: Final[str] = (
    'The phase can close on a recorded "Meets" or "Does not meet" for ACCEPTANCE and stays '
    'open on "Not ruling now" or an unresolved Other (D32-16).'
)

_QUOTE_SPAN_RE: Final[re.Pattern[str]] = re.compile(r'`[^`\n]*`|"[^"\n]*"')
_TOKEN_STRIP: Final[str] = ".,;:!?()[]{}\"'`"


def _collapse(text: str) -> str:
    return " ".join(text.split())


def _json_string_leaves(value: object) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [leaf for item in value.values() for leaf in _json_string_leaves(item)]
    if isinstance(value, list):
        return [leaf for item in value for leaf in _json_string_leaves(item)]
    return []


def quote_corpus() -> list[str]:
    """Every pinned text a quoted span may be a verbatim substring of, whitespace collapsed:
    the pinned ruling records, the string leaves of the three pinned JSON documents and the
    gate's own constants. Reads tracked files only; writes nothing."""
    texts = [source.read_text(encoding="utf-8") for source in PINNED_QUOTE_SOURCES]
    for json_source in PINNED_QUOTE_JSON_SOURCES:
        texts.extend(_json_string_leaves(json.loads(json_source.read_text(encoding="utf-8"))))
    texts.extend(QUESTIONS.values())
    texts.extend(ITEM_TITLES.values())
    for item_id in ITEM_IDS:
        for label in OFFERED_OPTIONS[item_id]:
            texts.append(label)
            texts.append(OPTION_DESCRIPTIONS[item_id][label])
    texts.extend(PACKET_REQUIRED_STATEMENTS)
    return [_collapse(text) for text in texts]


def _recorded_selections(corpus: list[str]) -> frozenset[str]:
    """Pure: the text on every `Selected, verbatim:` line of the corpus, whitespace collapsed."""
    found: set[str] = set()
    for text in corpus:
        for match in RECORDED_SELECTION_PATTERN.finditer(text):
            found.add(_collapse(match.group(1) if match.group(1) is not None else match.group(2)))
    return frozenset(found)


def _span_is_exempt(content: str, corpus: list[str], selections: frozenset[str]) -> bool:
    """Pure: the three exemptions, and nothing else. (iii) exactly a recorded developer
    selection; (i) a verbatim substring of a corpus text, of six or more words; (ii) a single
    whitespace-free id, path, digest or status token that is not a verdict word."""
    content = _collapse(content)
    if not content:
        return False
    if content in selections:
        return True
    if len(content.split()) >= 6 and any(content in text for text in corpus):
        return True
    if QUOTED_TOKEN_PATTERN.fullmatch(content):
        return content.strip(_TOKEN_STRIP).lower() not in VERDICT_WORDS
    return False


def _scanned_line(line: str, corpus: list[str], selections: frozenset[str]) -> str:
    """Pure: `line` with each exempt span replaced, quotes included, by `QUOTEDSPAN`, and each
    other span reduced to its text. Never deletes a span."""

    def replace(match: re.Match[str]) -> str:
        inner = match.group(0)[1:-1]
        return "QUOTEDSPAN" if _span_is_exempt(inner, corpus, selections) else inner

    return _QUOTE_SPAN_RE.sub(replace, line)


def _lines_outside_questions(packet_text: str) -> list[tuple[int, str]]:
    kept: list[tuple[int, str]] = []
    inside = False
    for number, line in enumerate(_normalise(packet_text).split("\n"), start=1):
        if line.startswith("## "):
            inside = line.rstrip() == _QUESTIONS_HEADING
        if not inside:
            kept.append((number, line))
    return kept


def agent_conclusion_problems(packet_text: str, corpus: list[str]) -> list[str]:
    """Pure: every line outside the Questions section on which either pinned pattern fires,
    after exempt quoted spans are replaced by `QUOTEDSPAN`."""
    selections = _recorded_selections(corpus)
    problems: list[str] = []
    for number, line in _lines_outside_questions(packet_text):
        scanned = _scanned_line(line, corpus, selections)
        if AGENT_CONCLUSION_PATTERN.search(scanned) or AGENT_VERDICT_FORM_PATTERN.search(scanned):
            problems.append(f"line {number}: {line[:100]}")
    return problems


def recommended_outside_exempt_spans(packet_text: str, corpus: list[str]) -> list[str]:
    """Pure: every line outside the Questions section that still carries `(Recommended)` once
    its exempt spans are replaced: a mark outside a quote, or inside a quote that is not
    verbatim from a pinned source."""
    selections = _recorded_selections(corpus)
    return [
        f"line {number}: {line[:100]}"
        for number, line in _lines_outside_questions(packet_text)
        if "(Recommended)" in _scanned_line(line, corpus, selections)
    ]


def _gate_packet_fidelity_problems(packet_text: str) -> list[str]:
    """Pure: every whole-line fidelity problem `packet_text` carries against the pinned gate
    constants, inside the compact `### <ID>` Questions-section bodies only."""
    problems: list[str] = []
    sections = _question_item_sections(packet_text)
    for item_id in ITEM_IDS:
        if item_id not in sections:
            problems.append(f"{item_id}: missing from the Questions section")
            continue
        lines = _normalise(sections[item_id]).split("\n")
        if [x for x in lines if x.startswith("**Header:**")] != [
            f"**Header:** {ITEM_HEADERS[item_id]}"
        ]:
            problems.append(f"{item_id}: **Header:** line is not exactly the pinned line")
        if [x for x in lines if x.startswith("**Question:**")] != [
            f"**Question:** {QUESTIONS[item_id]}"
        ]:
            problems.append(f"{item_id}: **Question:** line is not exactly the pinned line")
        expected_lines = [
            f"- {label} -- {OPTION_DESCRIPTIONS[item_id][label]}"
            for label in OFFERED_OPTIONS[item_id]
        ]
        if _option_lines(sections[item_id]) != expected_lines:
            problems.append(f"{item_id}: option lines missing, altered or out of order")
    return problems


_PACKET_HEADER_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\s*(?:>\s*)?\*\*Header:\*\*\s*(.*)$")


def _packet_header_problems(packet_text: str) -> list[str]:
    """Pure: every `**Header:**` line anywhere in the packet -- indented or block-quoted
    included -- is at most twelve characters and a pinned header; there are exactly
    `len(ITEM_IDS)`."""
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


def _synthetic_gate_packet() -> str:
    """An in-memory-only, minimal packet carrying exactly what the fidelity and header checks
    read. Never written anywhere."""
    lines = ["Prepared by an agent. It rules on nothing.", "", _QUESTIONS_HEADING]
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


def _option_line(item_id: str, index: int) -> str:
    label = OFFERED_OPTIONS[item_id][index]
    return f"- {label} -- {OPTION_DESCRIPTIONS[item_id][label]}"


def _fidelity_mutants(packet_text: str) -> list[tuple[str, str, str]]:
    """In-memory mutants of `packet_text`, each as (item, kind, text): a dropped item, a
    dropped option row, an altered label, an altered description, an altered question, a
    reordered option pair and a header over twelve characters."""
    mutants: list[tuple[str, str, str]] = []
    for item_id in ITEM_IDS:
        lines = packet_text.split("\n")
        start = lines.index(f"### {item_id}")
        end = next(
            (index for index in range(start + 1, len(lines)) if lines[index].startswith("#")),
            len(lines),
        )
        mutants.append((item_id, "dropped item", "\n".join(lines[:start] + lines[end:])))
        first, second = _option_line(item_id, 0), _option_line(item_id, 1)
        header_line = f"**Header:** {ITEM_HEADERS[item_id]}"
        question_line = f"**Question:** {QUESTIONS[item_id]}"
        label = OFFERED_OPTIONS[item_id][0]
        for kind, old, new in (
            ("dropped option row", first + "\n", ""),
            ("altered label", first, first.replace(f"- {label} --", f"- {label}! --", 1)),
            ("altered description", first, first + " Altered."),
            ("altered question", question_line, question_line + " Proceed."),
            ("reordered option pair", first + "\n" + second, second + "\n" + first),
            ("long header", header_line, header_line + " and the rest"),
        ):
            assert packet_text.count(old) == 1, (item_id, kind)
            mutants.append((item_id, kind, packet_text.replace(old, new, 1)))
    return mutants


# ---------------------------------------------------------------------------------------------
# Question fidelity and the no-conclusion rule: the tests (32-10 Task 3)
# ---------------------------------------------------------------------------------------------


def test_checkpoint_packet_presents_every_item_verbatim() -> None:
    packet_text = _read_packet()
    sections = _question_item_sections(packet_text)
    assert set(sections) == set(ITEM_IDS), set(ITEM_IDS) ^ set(sections)
    assert _gate_packet_fidelity_problems(packet_text) == []
    assert _packet_header_problems(packet_text) == []
    for item_id, body in sections.items():
        assert not re.search(r"(?i)recommend", body), item_id
        assert "%" not in body, item_id


def test_checkpoint_packet_fidelity_check_fires_on_a_dropped_or_altered_row() -> None:
    """In memory. Each mutant of the synthetic packet and of the committed packet is reported
    for the item it damages; a stray, indented or block-quoted header line, or none at all, is
    reported by the header check. Nothing is written."""
    for base in (_synthetic_gate_packet(), _read_packet()):
        assert _gate_packet_fidelity_problems(base) == []
        assert _packet_header_problems(base) == []
        for item_id, kind, mutant in _fidelity_mutants(base):
            assert mutant != base, (item_id, kind)
            problems = _gate_packet_fidelity_problems(mutant)
            assert any(problem.startswith(item_id) for problem in problems), (
                item_id,
                kind,
                problems,
            )
            if kind == "long header":
                assert _packet_header_problems(mutant) != [], item_id
        assert _packet_header_problems(f"{base}\n  **Header:** Other\n") != []
        assert _packet_header_problems(f"{base}\n> **Header:** Other\n") != []
        no_header = base
        for item_id in ITEM_IDS:
            no_header = no_header.replace(f"**Header:** {ITEM_HEADERS[item_id]}", "", 1)
        assert _packet_header_problems(no_header) == [
            "no **Header:** line found anywhere in the packet"
        ]


def test_the_review_packet_carries_no_agent_conclusion_on_any_item() -> None:
    corpus = quote_corpus()
    packet_text = _read_packet()
    assert agent_conclusion_problems(packet_text, corpus) == []
    assert recommended_outside_exempt_spans(packet_text, corpus) == []
    for source in (*PINNED_QUOTE_SOURCES, *PINNED_QUOTE_JSON_SOURCES):
        assert source.exists(), source
    after_ruling = packet_text.split("## After the ruling", 1)[1]
    assert PINNED_OPTION_LABEL_SENTENCE in after_ruling
    assert agent_conclusion_problems(PINNED_OPTION_LABEL_SENTENCE, corpus) == []


def test_the_agent_conclusion_check_fires_on_planted_text() -> None:
    corpus = quote_corpus()
    reported = (
        "Every control is accounted for.",
        "The package meets the criterion.",
        "We conclude the limb is satisfied.",
        "You should select Meets.",
        "Leave UNSUPPORTED, disclosed (Recommended)",
        "we recommend",
        "The rows are equal, as predicted.",
        '"Every control is accounted for."',
        "`The limb is met.`",
        '"Accept it (Recommended)"',
        'The limb is "met".',
        'Every control "is accounted for".',
        "The criterion is `satisfied`.",
        "The limb is `NOT_CARRIED_BY_THE_PACKAGE`.",
        'He selected "Stays one copy, disclosed (Recommended) now".',
        'He selected "one copy, disclosed (Recommended)".',
    )
    for text in reported:
        assert agent_conclusion_problems(text, corpus) != [], text

    digest = hashlib.sha256(b"a synthetic digest").hexdigest()
    charter = (
        "> Its acceptance criterion is that an independently selected external codebase can be "
        "assessed end-to-end with every control in the declared assessment scope accounted for "
        "and every machine conclusion traceable to authoritative EMS semantics and retained "
        "evidence."
    )
    questions_line = (
        f"{_QUESTIONS_HEADING}\n\n### ACCEPTANCE\n\n{_option_line('ACCEPTANCE', 0)}\n"
    )
    not_reported = (
        'He selected "Stays one copy, disclosed (Recommended)".',
        "He selected `Stays one copy, disclosed (Recommended)`.",
        'He selected "Not carried by the package (Recommended)".',
        "- run status: `NO_CONTROL_RESOLVED`",
        f"- package sha256: `{digest}`",
        charter,
        questions_line,
        PINNED_OPTION_LABEL_SENTENCE,
    )
    for text in not_reported:
        assert agent_conclusion_problems(text, corpus) == [], text
    assert recommended_outside_exempt_spans('He selected "Accept it (Recommended)".', corpus)
    assert recommended_outside_exempt_spans("Leave it (Recommended)", corpus)
    assert recommended_outside_exempt_spans(
        'He selected "Stays one copy, disclosed (Recommended)".', corpus
    ) == []


# ---------------------------------------------------------------------------------------------
# The acceptance record (32-07, D32-13, D32-15). The record is written only by 32-09, after the
# developer's ruling is committed alone. Every record below is built in memory; none is written
# to docs/.
# ---------------------------------------------------------------------------------------------

ACCEPTANCE_RECORD_PATH: Final[Path] = DEMO1B_DOCS / "DEMO_1_ACCEPTANCE_RECORD.json"
ACCEPTANCE_RECORD_SCHEMA_PATH: Final[Path] = DEMO1B_DOCS / "DEMO_1_ACCEPTANCE_RECORD.schema.json"
ACCEPTANCE_RECORD_KIND: Final[str] = "DEMO1_ACCEPTANCE_RECORD"
PROVENANCE_PATTERN: Final[str] = (
    r"^Asked by the orchestrator's own AskUserQuestion in the main session on "
    r"[0-9]{4}-[0-9]{2}-[0-9]{2}; not relayed through any subagent\.$"
)
ACCEPTANCE_RECORD_STATEMENT: Final[str] = (
    "Acceptance is the developer's ruling on the run package. It is not a conclusion about the "
    "target repository."
)
SEALED_PACKAGE_DIGEST: Final[str] = (
    "7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e"
)
CONSUMPTION_RECORD_COMMIT: Final[str] = "a0117dfbeb998b9ab98c88c49b53ba5a0414d120"

# The state each recorded selection (or none) maps to, and the acceptance state it maps to. Used
# only to build a valid in-memory record; the derivations under test are defined below.
_FIXTURE_ITEM_STATE: Final[dict[str | None, str]] = {
    "Meets": "MEETS",
    "Does not meet": "DOES_NOT_MEET",
    "Not ruling now": "NOT_RULED",
    "Other": "OTHER",
    None: "NOT_RULED",
}
_FIXTURE_ACCEPTANCE_STATE: Final[dict[str | None, str]] = {
    "Meets": "ACCEPTED",
    "Does not meet": "NOT_ACCEPTED",
    "Not ruling now": "NOT_RULED",
    "Other": "OTHER_UNRESOLVED",
    None: "NOT_RULED",
}
_FIXTURE_PROVENANCE: Final[str] = (
    "Asked by the orchestrator's own AskUserQuestion in the main session on 2026-01-01; "
    "not relayed through any subagent."
)


def _read_acceptance_schema() -> dict:
    return json.loads(ACCEPTANCE_RECORD_SCHEMA_PATH.read_text(encoding="utf-8"))


def acceptance_record_problems(record: dict, schema: dict | None = None) -> list[str]:
    """Pure: every error `record` draws from the closed acceptance-record schema (`schema`, or the
    committed one). Empty for a record the schema admits."""
    validator = jsonschema.Draft202012Validator(schema or _read_acceptance_schema())
    return sorted(
        f"{'/'.join(str(part) for part in error.absolute_path) or '<root>'}: {error.message}"
        for error in validator.iter_errors(record)
    )


def committed_acceptance_record_problems(directory: Path) -> list[str]:
    """Every problem in any `*.json` under `directory`, whatever its file name, whose
    `record_kind` is the acceptance-record kind. Empty when there is no such file."""
    problems: list[str] = []
    for path in sorted(directory.glob("*.json")):
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            # Includes UnicodeDecodeError: a file that does not parse is reported, not skipped.
            problems.append(f"{path.name}: unparseable json")
            continue
        if not isinstance(document, dict):
            continue
        kind = document.get("record_kind")
        if kind != ACCEPTANCE_RECORD_KIND:
            if (isinstance(kind, str) and "ACCEPTANCE_RECORD" in kind) or (
                "acceptance_state" in document
            ):
                problems.append(f"{path.name}: acceptance-like record of another kind {kind!r}")
            continue
        found = acceptance_record_problems(document)
        problems.extend(f"{path.name}: {problem}" for problem in found)
    return problems


def _dict_node_paths(document: object) -> list[tuple[object, ...]]:
    """Every dict node reachable from `document`, as a key/index path from the root. Descends
    through dict values and list items (copied by pattern from the package-schema tests)."""
    paths: list[tuple[object, ...]] = []

    def _walk(node: object, path: tuple[object, ...]) -> None:
        if isinstance(node, dict):
            paths.append(path)
            for key, value in node.items():
                _walk(value, path + (key,))
        elif isinstance(node, list):
            for index, item in enumerate(node):
                _walk(item, path + (index,))

    _walk(document, ())
    return paths


def _inject_at(document: dict, path: tuple[object, ...], key: str, value: object) -> dict:
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path:
        target = target[segment]
    target[key] = value
    return mutated


def _schema_object_nodes(schema: object) -> list[dict]:
    nodes: list[dict] = []

    def _walk(node: object) -> None:
        if isinstance(node, dict):
            if node.get("type") == "object":
                nodes.append(node)
            for value in node.values():
                _walk(value)
        elif isinstance(node, list):
            for item in node:
                _walk(item)

    _walk(schema)
    return nodes


def _open_object_problems(schema: dict) -> list[str]:
    """Every `"type": "object"` node lacking `additionalProperties: false`;
    `["no object node"]` when there is none at all."""
    nodes = _schema_object_nodes(schema)
    if not nodes:
        return ["no object node"]
    return [
        f"object node without additionalProperties:false: {node!r}"
        for node in nodes
        if node.get("additionalProperties") is not False
    ]


def _valid_item(item_id: str, option: str | None) -> dict:
    """An in-memory item: ruled with `option` (verbatim), or unasked and wholly null."""
    ruled = option is not None
    return {
        "item_id": item_id,
        "asked": ruled,
        "option_selected_verbatim": option,
        "free_text_notes_verbatim": "a condition, typed" if option == "Other" else None,
        "provenance": _FIXTURE_PROVENANCE if ruled else None,
        "state": _FIXTURE_ITEM_STATE[option],
    }


def _valid_record(
    acceptance_option: str | None = "Meets",
    limb_options: tuple[str | None, str | None] = ("Meets", "Meets"),
) -> dict:
    """A hand-built, in-memory acceptance record the closed schema admits. Never written."""
    return {
        "record_kind": ACCEPTANCE_RECORD_KIND,
        "schema_version": "1.0.0",
        "statement": ACCEPTANCE_RECORD_STATEMENT,
        "package": {"sha256": SEALED_PACKAGE_DIGEST},
        "consumption_record": {"commit": CONSUMPTION_RECORD_COMMIT},
        "packet": {
            "path": "docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json",
            "sha256": "1" * 64,
            "view_path": "docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.md",
            "view_sha256": "2" * 64,
        },
        "replay_record": {
            "path": "docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json",
            "sha256": "3" * 64,
        },
        "checkpoint": {
            "path": ".planning/phases/32-demo-1-acceptance-certification/"
            "32-CHECKPOINT-ACCEPTANCE-GATE.md",
            "ruling_commit": "4" * 40,
            "sha256_at_ruling_commit": "5" * 64,
        },
        "items": [
            _valid_item("ACCOUNTED", limb_options[0]),
            _valid_item("TRACEABLE", limb_options[1]),
            _valid_item("ACCEPTANCE", acceptance_option),
        ],
        "acceptance_state": _FIXTURE_ACCEPTANCE_STATE[acceptance_option],
    }


_OPTION_KEY: Final[str] = "option_selected_verbatim"


def _acceptance_item(record: dict) -> dict:
    return record["items"][2]


def _record_with(mutate) -> dict:
    """A fresh valid ACCEPTED record with `mutate(record)` applied to it."""
    record = _valid_record("Meets")
    mutate(record)
    return record


def _consistent_item(record: dict, index: int, option: str | None) -> None:
    """Replace `record["items"][index]` with a fully consistent item for `option`."""
    item_id = record["items"][index]["item_id"]
    record["items"][index] = _valid_item(item_id, option)


def _refusal_cases() -> list[tuple[str, dict]]:
    """Every way an accepted record can lack the developer's verbatim ruling. Each is refused."""

    def _del_key(record: dict, key: str) -> None:
        del _acceptance_item(record)[key]

    def _set(record: dict, key: str, value: object) -> None:
        _acceptance_item(record)[key] = value

    cases: list[tuple[str, dict]] = [
        ("option removed", _record_with(lambda r: _del_key(r, _OPTION_KEY))),
        ("option null", _record_with(lambda r: _set(r, _OPTION_KEY, None))),
        ("option Does not meet", _record_with(lambda r: _set(r, _OPTION_KEY, "Does not meet"))),
        ("option Not ruling now", _record_with(lambda r: _set(r, _OPTION_KEY, "Not ruling now"))),
        ("option Other", _record_with(lambda r: _set(r, _OPTION_KEY, "Other"))),
        ("option never offered", _record_with(lambda r: _set(r, _OPTION_KEY, "Accept"))),
        ("provenance removed", _record_with(lambda r: _del_key(r, "provenance"))),
        ("provenance null", _record_with(lambda r: _set(r, "provenance", None))),
        (
            "provenance reworded",
            _record_with(
                lambda r: _set(r, "provenance", _FIXTURE_PROVENANCE.replace("own ", "")),
            ),
        ),
        ("not asked", _record_with(lambda r: _set(r, "asked", False))),
        ("state NOT_RULED", _record_with(lambda r: _set(r, "state", "NOT_RULED"))),
        ("state OTHER", _record_with(lambda r: _set(r, "state", "OTHER"))),
        ("ruling commit removed", _record_with(lambda r: r["checkpoint"].pop("ruling_commit"))),
        (
            "ruling commit not 40-hex",
            _record_with(lambda r: r["checkpoint"].__setitem__("ruling_commit", "abc123")),
        ),
        (
            "ruling-time digest removed",
            _record_with(lambda r: r["checkpoint"].pop("sha256_at_ruling_commit")),
        ),
        (
            "package digest changed by one character",
            _record_with(
                lambda r: r["package"].__setitem__("sha256", SEALED_PACKAGE_DIGEST[:-1] + "f")
            ),
        ),
        ("packet digest removed", _record_with(lambda r: r["packet"].pop("sha256"))),
        ("replay digest removed", _record_with(lambda r: r["replay_record"].pop("sha256"))),
        ("ACCEPTANCE item dropped", _record_with(lambda r: r["items"].pop())),
        (
            "items reordered",
            _record_with(lambda r: r["items"].insert(0, r["items"].pop())),
        ),
        (
            "unruled ACCEPTANCE item (Not ruling now) with ACCEPTED claimed",
            _record_with(lambda r: _consistent_item(r, 2, "Not ruling now")),
        ),
        (
            "unasked ACCEPTANCE item with ACCEPTED claimed",
            _record_with(lambda r: _consistent_item(r, 2, None)),
        ),
    ]
    return cases


def test_the_acceptance_record_schema_is_closed_at_every_level() -> None:
    schema = _read_acceptance_schema()
    assert _open_object_problems(schema) == []
    base = _valid_record("Meets")
    assert acceptance_record_problems(base) == []
    paths = _dict_node_paths(base)
    assert len(paths) == _canonical_text(base).count("{")
    for path in paths:
        injected = _inject_at(base, path, "undeclared_key", "x")
        assert acceptance_record_problems(injected) != [], path

    # Control: opening the item definition admits an injection at an item path.
    opened = copy.deepcopy(schema)
    del opened["$defs"]["item"]["additionalProperties"]
    item_path = ("items", 2)
    assert item_path in paths
    assert acceptance_record_problems(_inject_at(base, item_path, "undeclared_key", "x")) != []
    assert (
        acceptance_record_problems(_inject_at(base, item_path, "undeclared_key", "x"), opened) == []
    )
    assert _open_object_problems(opened) != []


def test_an_accepted_record_without_the_verbatim_ruling_is_refused() -> None:
    schema = _read_acceptance_schema()
    pattern = schema["$defs"]["item"]["allOf"][5]["then"]["properties"]["provenance"]["pattern"]
    assert pattern == PROVENANCE_PATTERN
    assert acceptance_record_problems(_valid_record("Meets")) == []
    for option in ("Does not meet", "Not ruling now", "Other", None):
        assert acceptance_record_problems(_valid_record(option)) == [], option
    cases = _refusal_cases()
    assert len(cases) == 22
    for name, record in cases:
        assert record["acceptance_state"] == "ACCEPTED", name
        assert acceptance_record_problems(record) != [], name
    # The honest states are admitted only with their own item state, never as ACCEPTED.
    for option, state in (
        ("Does not meet", "NOT_ACCEPTED"),
        ("Not ruling now", "NOT_RULED"),
        ("Other", "OTHER_UNRESOLVED"),
        (None, "NOT_RULED"),
    ):
        honest = _valid_record(option)
        assert honest["acceptance_state"] == state
        honest["acceptance_state"] = "ACCEPTED"
        assert acceptance_record_problems(honest) != [], option


def _item_then(schema: dict, index: int) -> dict:
    """The `then.properties` of the item definition's `allOf[index]`."""
    return schema["$defs"]["item"]["allOf"][index]["then"]["properties"]


def _checkpoint_properties(schema: dict) -> dict:
    return schema["properties"]["checkpoint"]["properties"]


def _drop_required(schema: dict, path: tuple[str, ...], name: str) -> None:
    node = schema
    for segment in path:
        node = node[segment]
    node["required"].remove(name)


def _load_bearing_cases() -> list[tuple[str, dict, object]]:
    """(constraint, a record only that constraint refuses, a function deleting that constraint
    from a schema copy). Limb items carry the constraints the ACCEPTANCE state pairing would
    otherwise refuse a second time."""

    def _limb(option: str | None, **fields: object):
        def _apply(record: dict) -> None:
            _consistent_item(record, 0, option)
            record["items"][0].update(fields)

        return _record_with(_apply)

    def _acceptance(**fields: object):
        return _record_with(lambda r: _acceptance_item(r).update(fields))

    def _swap(record: dict) -> None:
        record["items"][0], record["items"][1] = record["items"][1], record["items"][0]

    def _drop_position_pins(schema: dict) -> None:
        for index in (0, 1):
            del schema["properties"]["items"]["prefixItems"][index]["properties"]

    def _pop(path_to: object, key: str):
        return lambda schema: path_to(schema).pop(key)

    def provenance_rule(schema: dict) -> dict:
        return _item_then(schema, 5)["provenance"]

    def notes_rule(schema: dict) -> dict:
        return _item_then(schema, 7)["free_text_notes_verbatim"]

    bad_ruling_commit = _record_with(lambda r: r["checkpoint"].update(ruling_commit="abc123"))
    return [
        (
            "Meets pairs with MEETS",
            _limb("Meets", state="NOT_RULED"),
            _pop(lambda s: _item_then(s, 0), "state"),
        ),
        (
            "Does not meet pairs with DOES_NOT_MEET",
            _limb("Does not meet", state="MEETS"),
            _pop(lambda s: _item_then(s, 1), "state"),
        ),
        (
            "Other pairs with OTHER",
            _limb("Other", state="MEETS"),
            _pop(lambda s: _item_then(s, 2), "state"),
        ),
        (
            "Not ruling now pairs with NOT_RULED",
            _limb("Not ruling now", state="MEETS"),
            _pop(lambda s: _item_then(s, 3), "state"),
        ),
        (
            "a non-null option requires asked",
            _acceptance(asked=False),
            _pop(lambda s: _item_then(s, 4), "asked"),
        ),
        (
            "a non-null option requires a string provenance",
            _acceptance(provenance=None),
            _pop(provenance_rule, "type"),
        ),
        (
            "a non-null option requires the provenance pattern",
            _acceptance(provenance=_FIXTURE_PROVENANCE.replace("own ", "")),
            _pop(provenance_rule, "pattern"),
        ),
        (
            "a null option requires a null provenance",
            _limb(None, provenance=_FIXTURE_PROVENANCE),
            _pop(lambda s: _item_then(s, 6), "provenance"),
        ),
        (
            "a null option requires null notes",
            _limb(None, free_text_notes_verbatim="a note"),
            _pop(lambda s: _item_then(s, 6), "free_text_notes_verbatim"),
        ),
        (
            "Other requires string notes",
            _limb("Other", free_text_notes_verbatim=None),
            _pop(lambda s: _item_then(s, 7), "free_text_notes_verbatim"),
        ),
        (
            "Other requires non-empty notes",
            _limb("Other", free_text_notes_verbatim=""),
            _pop(notes_rule, "minLength"),
        ),
        (
            "the option key is required",
            _record_with(lambda r: r["items"][0].pop(_OPTION_KEY)),
            lambda s: s["$defs"]["item"]["required"].remove(_OPTION_KEY),
        ),
        (
            "the four-branch oneOf pairs the state with the ACCEPTANCE item",
            _record_with(lambda r: _consistent_item(r, 2, "Not ruling now")),
            lambda s: s.pop("oneOf"),
        ),
        (
            "the ruling commit is 40-hex",
            bad_ruling_commit,
            _pop(lambda s: _checkpoint_properties(s)["ruling_commit"], "pattern"),
        ),
        (
            "the ruling commit is required",
            _record_with(lambda r: r["checkpoint"].pop("ruling_commit")),
            lambda s: _drop_required(s, ("properties", "checkpoint"), "ruling_commit"),
        ),
        (
            "the digest at the ruling commit is required",
            _record_with(lambda r: r["checkpoint"].pop("sha256_at_ruling_commit")),
            lambda s: _drop_required(s, ("properties", "checkpoint"), "sha256_at_ruling_commit"),
        ),
        (
            "the package digest is pinned",
            _record_with(lambda r: r["package"].update(sha256=SEALED_PACKAGE_DIGEST[:-1] + "f")),
            lambda s: s["properties"]["package"]["properties"]["sha256"].pop("const"),
        ),
        (
            "the packet digest is required",
            _record_with(lambda r: r["packet"].pop("sha256")),
            lambda s: _drop_required(s, ("properties", "packet"), "sha256"),
        ),
        (
            "the replay record digest is required",
            _record_with(lambda r: r["replay_record"].pop("sha256")),
            lambda s: _drop_required(s, ("properties", "replay_record"), "sha256"),
        ),
        (
            "exactly three items",
            _record_with(lambda r: r["items"].pop()),
            lambda s: s["properties"]["items"].pop("minItems"),
        ),
        (
            "each position pins its item",
            _record_with(_swap),
            _drop_position_pins,
        ),
    ]


def test_every_acceptance_constraint_is_load_bearing() -> None:
    schema = _read_acceptance_schema()
    cases = _load_bearing_cases()
    assert len(cases) == 21
    for name, bad_record, delete in cases:
        assert acceptance_record_problems(bad_record, schema) != [], name
        reduced = copy.deepcopy(schema)
        delete(reduced)
        assert acceptance_record_problems(bad_record, reduced) == [], name
        assert acceptance_record_problems(_valid_record("Meets"), reduced) == [], name


def test_every_committed_acceptance_record_validates_against_the_closed_schema(
    tmp_path: Path,
) -> None:
    assert committed_acceptance_record_problems(DEMO1B_DOCS) == []
    assert ACCEPTANCE_RECORD_SCHEMA_PATH.is_file()

    # Controls over a scratch directory: a planted bad record is reported, a planted valid record
    # is not, and a record of the kind is found under any file name.
    planted_bad = _valid_record("Meets")
    planted_bad["items"][2] = _valid_item("ACCEPTANCE", None)
    planted_bad_text = _canonical_text(planted_bad)
    assert acceptance_record_problems(planted_bad) != []
    (tmp_path / ACCEPTANCE_RECORD_PATH.name).write_text(planted_bad_text, encoding="utf-8")
    assert committed_acceptance_record_problems(tmp_path) != []

    valid_dir = tmp_path / "valid"
    valid_dir.mkdir()
    (valid_dir / ACCEPTANCE_RECORD_PATH.name).write_text(
        _canonical_text(_valid_record("Meets")), encoding="utf-8"
    )
    assert committed_acceptance_record_problems(valid_dir) == []

    other_dir = tmp_path / "other"
    other_dir.mkdir()
    (other_dir / "SOME_OTHER_NAME.json").write_text(planted_bad_text, encoding="utf-8")
    assert committed_acceptance_record_problems(other_dir) != []
    (other_dir / "SOME_OTHER_NAME.json").write_text(
        json.dumps({"record_kind": "SOMETHING_ELSE"}), encoding="utf-8"
    )
    assert committed_acceptance_record_problems(other_dir) == []


# ---------------------------------------------------------------------------------------------
# The derivations (32-07, D32-13, D32-16). The acceptance state is a function of the ACCEPTANCE
# item alone; the builder transcribes the checkpoint record and takes digests, never content.
# ---------------------------------------------------------------------------------------------

_PROVENANCE_LINE_TEXT_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Provenance:\*\* (.+)$", re.MULTILINE
)
_CHECKPOINT_RELATIVE_PATH: Final[str] = (
    ".planning/phases/32-demo-1-acceptance-certification/32-CHECKPOINT-ACCEPTANCE-GATE.md"
)
_SELECTION_STATES: Final[tuple[str | None, ...]] = (
    "Meets",
    "Does not meet",
    "Not ruling now",
    "Other",
    None,
)


def item_state_of(selection: str | None) -> str:
    """Pure: the item state a recorded selection (or none) maps to. Any other string raises."""
    if selection == "Meets":
        return "MEETS"
    if selection == "Does not meet":
        return "DOES_NOT_MEET"
    if selection == "Other":
        return "OTHER"
    if selection is None or selection == "Not ruling now":
        return "NOT_RULED"
    raise ValueError(f"not an offered selection: {selection!r}")


def acceptance_state_of(acceptance_selection: str | None) -> str:
    """Pure: the acceptance state, a function of the ACCEPTANCE item's selection alone (D32-13).
    It takes no other argument: the limbs, the replay and the comparison never feed it."""
    if acceptance_selection == "Meets":
        return "ACCEPTED"
    if acceptance_selection == "Does not meet":
        return "NOT_ACCEPTED"
    if acceptance_selection == "Other":
        return "OTHER_UNRESOLVED"
    if acceptance_selection is None or acceptance_selection == "Not ruling now":
        return "NOT_RULED"
    raise ValueError(f"not an offered selection: {acceptance_selection!r}")


def phase_may_close(acceptance_state: str) -> bool:
    """Pure predicate (D32-16): True exactly for ACCEPTED and NOT_ACCEPTED. It gates nothing by
    itself; the close is the orchestrator's manual step."""
    if acceptance_state in ("ACCEPTED", "NOT_ACCEPTED"):
        return True
    if acceptance_state in ("NOT_RULED", "OTHER_UNRESOLVED"):
        return False
    raise ValueError(f"not an acceptance state: {acceptance_state!r}")


def ruled_provenance(text: str) -> dict[str, str | None]:
    """Pure: each item's `**Provenance:**` line text in `text`, or `None` when the item is
    unruled, missing, or carries other than exactly one such line."""
    sections = _item_sections(text)
    found: dict[str, str | None] = {}
    for item_id, body in sections.items():
        if body.strip() == NOT_YET_RULED_SENTINEL:
            found[item_id] = None
            continue
        lines = _PROVENANCE_LINE_TEXT_RE.findall(body)
        found[item_id] = lines[0] if len(lines) == 1 else None
    return found


def build_acceptance_record(
    checkpoint_text: str,
    *,
    ruling_commit: str,
    checkpoint_sha256: str,
    packet_sha256: str,
    packet_view_sha256: str,
    replay_record_sha256: str,
) -> dict:
    """Transcribe the checkpoint record into an acceptance record. Each item's selection, notes
    and provenance are copied from the record's own parse, never authored; a notes value of
    `none` is recorded as `null`. Digests only: no replay content, comparison row or packet
    content is taken."""
    selections = ruled_selection(checkpoint_text)
    notes = ruled_notes(checkpoint_text)
    provenance = ruled_provenance(checkpoint_text)
    items = []
    for item_id in ITEM_IDS:
        selected = selections.get(item_id)
        items.append(
            {
                "item_id": item_id,
                "asked": _record_asked_question(checkpoint_text, item_id) is not None,
                "option_selected_verbatim": selected,
                "free_text_notes_verbatim": notes.get(item_id),
                "provenance": provenance.get(item_id),
                "state": item_state_of(selected),
            }
        )
    return {
        "record_kind": ACCEPTANCE_RECORD_KIND,
        "schema_version": "1.0.0",
        "statement": ACCEPTANCE_RECORD_STATEMENT,
        "package": {"sha256": SEALED_PACKAGE_DIGEST},
        "consumption_record": {"commit": CONSUMPTION_RECORD_COMMIT},
        "packet": {
            "path": "docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json",
            "sha256": packet_sha256,
            "view_path": "docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.md",
            "view_sha256": packet_view_sha256,
        },
        "replay_record": {
            "path": "docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json",
            "sha256": replay_record_sha256,
        },
        "checkpoint": {
            "path": _CHECKPOINT_RELATIVE_PATH,
            "ruling_commit": ruling_commit,
            "sha256_at_ruling_commit": checkpoint_sha256,
        },
        "items": items,
        "acceptance_state": acceptance_state_of(selections.get("ACCEPTANCE")),
    }


def derivation_independence_problems(derive) -> list[str]:
    """Every way `derive(selections)` departs from `acceptance_state_of` of the ACCEPTANCE
    selection alone, over the full product of the five states for the three items. `derive`
    receives `{item_id: selection}`; empty for a derivation reading the ACCEPTANCE item only."""
    problems: list[str] = []
    for accounted, traceable, acceptance in product(_SELECTION_STATES, repeat=3):
        selections = {"ACCOUNTED": accounted, "TRACEABLE": traceable, "ACCEPTANCE": acceptance}
        if derive(selections) != acceptance_state_of(acceptance):
            problems.append(f"{accounted!r} / {traceable!r} / {acceptance!r}")
    return problems


_BUILD_ARGUMENTS: Final[dict[str, str]] = {
    "ruling_commit": "4" * 40,
    "checkpoint_sha256": "5" * 64,
    "packet_sha256": "1" * 64,
    "packet_view_sha256": "2" * 64,
    "replay_record_sha256": "3" * 64,
}
_NOTES_FOR_OTHER: Final[str] = "a condition, typed by the developer"


def _provenance_text(date: str) -> str:
    return (
        "Asked by the orchestrator's own AskUserQuestion in the main session on "
        f"{date}; not relayed through any subagent."
    )


def _ruled_body(option: str, notes: str | None, date: str) -> str:
    notes_line = "none" if notes is None else f'"{notes}"'
    return "\n".join(
        [
            f'**Option selected (verbatim):** "{option}"',
            f"**Free-text notes (verbatim):** {notes_line}",
            f"**Provenance:** {_provenance_text(date)}",
        ]
    )


def _checkpoint_text(
    selections: dict[str, str | None],
    *,
    notes: dict[str, str] | None = None,
    asked: frozenset[str] = frozenset(ITEM_IDS),
) -> str:
    """An in-memory checkpoint record: each item recorded as asked (or not) and ruled with its
    selection (or left unruled). Never written."""
    chosen_notes = notes or {}
    sections = []
    for index, item_id in enumerate(ITEM_IDS):
        section = _synthetic_section(item_id, asked=item_id in asked)
        option = selections.get(item_id)
        if option is not None:
            body = _ruled_body(option, chosen_notes.get(item_id), f"2026-01-0{index + 1}")
            section = section.replace(NOT_YET_RULED_SENTINEL, body)
        sections.append(section)
    return "\n".join(sections)


def _built(text: str) -> dict:
    return build_acceptance_record(text, **_BUILD_ARGUMENTS)


def _all_other_notes() -> dict[str, str]:
    return {item_id: _NOTES_FOR_OTHER for item_id in ITEM_IDS}


def _rejects(function, argument: object) -> bool:
    try:
        function(argument)
    except ValueError:
        return True
    return False


def test_the_acceptance_state_is_a_function_of_the_acceptance_item_alone() -> None:
    observed: dict[str | None, set[str]] = {}
    for accounted, traceable, acceptance in product(_SELECTION_STATES, repeat=3):
        selections = {"ACCOUNTED": accounted, "TRACEABLE": traceable, "ACCEPTANCE": acceptance}
        record = _built(_checkpoint_text(selections, notes=_all_other_notes()))
        assert record["acceptance_state"] == acceptance_state_of(acceptance), selections
        assert acceptance_record_problems(record) == [], selections
        observed.setdefault(acceptance, set()).add(record["acceptance_state"])
    assert all(len(states) == 1 for states in observed.values()), observed
    assert len(observed) == 5

    assert list(inspect.signature(acceptance_state_of).parameters) == ["acceptance_selection"]
    assert list(inspect.signature(build_acceptance_record).parameters) == [
        "checkpoint_text",
        "ruling_commit",
        "checkpoint_sha256",
        "packet_sha256",
        "packet_view_sha256",
        "replay_record_sha256",
    ]
    assert _rejects(acceptance_state_of, "Accept")
    assert _rejects(item_state_of, "Accept")
    assert [acceptance_state_of(s) for s in _SELECTION_STATES] == [
        "ACCEPTED",
        "NOT_ACCEPTED",
        "NOT_RULED",
        "OTHER_UNRESOLVED",
        "NOT_RULED",
    ]

    def real(selections: dict[str, str | None]) -> str:
        return acceptance_state_of(selections["ACCEPTANCE"])

    def limbs_make_it_accepted(selections: dict[str, str | None]) -> str:
        both_limbs = selections["ACCOUNTED"] == "Meets" == selections["TRACEABLE"]
        if both_limbs and selections["ACCEPTANCE"] is None:
            return "ACCEPTED"
        return real(selections)

    def a_failed_limb_makes_it_not_accepted(selections: dict[str, str | None]) -> str:
        failed = "Does not meet" in (selections["ACCOUNTED"], selections["TRACEABLE"])
        if failed and selections["ACCEPTANCE"] == "Meets":
            return "NOT_ACCEPTED"
        return real(selections)

    assert derivation_independence_problems(real) == []
    assert derivation_independence_problems(limbs_make_it_accepted) != []
    assert derivation_independence_problems(a_failed_limb_makes_it_not_accepted) != []


def test_not_accepted_not_ruled_and_other_are_recorded_as_faithfully_as_accepted() -> None:
    limbs = {"ACCOUNTED": "Meets", "TRACEABLE": "Meets"}

    def build(acceptance: str | None, **kwargs: object) -> dict:
        return _built(_checkpoint_text({**limbs, "ACCEPTANCE": acceptance}, **kwargs))

    not_accepted = build("Does not meet")
    assert not_accepted["acceptance_state"] == "NOT_ACCEPTED"
    assert _acceptance_item(not_accepted)["option_selected_verbatim"] == "Does not meet"
    assert _acceptance_item(not_accepted)["provenance"] == _provenance_text("2026-01-03")

    not_ruled = build("Not ruling now")
    assert not_ruled["acceptance_state"] == "NOT_RULED"
    assert _acceptance_item(not_ruled)["option_selected_verbatim"] == "Not ruling now"
    assert _acceptance_item(not_ruled)["provenance"] == _provenance_text("2026-01-03")

    unasked = build(None, asked=frozenset({"ACCOUNTED", "TRACEABLE"}))
    assert unasked["acceptance_state"] == "NOT_RULED"
    assert _acceptance_item(unasked) == {
        "item_id": "ACCEPTANCE",
        "asked": False,
        "option_selected_verbatim": None,
        "free_text_notes_verbatim": None,
        "provenance": None,
        "state": "NOT_RULED",
    }

    other = build("Other", notes={"ACCEPTANCE": _NOTES_FOR_OTHER})
    assert other["acceptance_state"] == "OTHER_UNRESOLVED"
    assert _acceptance_item(other)["option_selected_verbatim"] == "Other"
    assert _acceptance_item(other)["free_text_notes_verbatim"] == _NOTES_FOR_OTHER

    accepted = build("Meets")
    assert accepted["acceptance_state"] == "ACCEPTED"
    for record in (accepted, not_accepted, not_ruled, unasked, other):
        assert acceptance_record_problems(record) == []
    for record in (not_accepted, not_ruled, unasked, other):
        record["acceptance_state"] = "ACCEPTED"
        assert acceptance_record_problems(record) != []


def test_the_built_record_transcribes_the_checkpoint_verbatim() -> None:
    variants = (
        {"ACCOUNTED": "Meets", "TRACEABLE": "Does not meet", "ACCEPTANCE": "Does not meet"},
        {"ACCOUNTED": "Not ruling now", "TRACEABLE": "Other", "ACCEPTANCE": "Meets"},
        {"ACCOUNTED": "Other", "TRACEABLE": None, "ACCEPTANCE": "Other"},
        {"ACCOUNTED": None, "TRACEABLE": None, "ACCEPTANCE": None},
    )
    for selections in variants:
        text = _checkpoint_text(selections, notes=_all_other_notes())
        record = _built(text)
        expected_selection = ruled_selection(text)
        expected_notes = ruled_notes(text)
        expected_provenance = ruled_provenance(text)
        for item in record["items"]:
            item_id = item["item_id"]
            assert item["option_selected_verbatim"] == expected_selection[item_id], item_id
            assert item["free_text_notes_verbatim"] == expected_notes[item_id], item_id
            assert item["provenance"] == expected_provenance[item_id], item_id
            assert item["option_selected_verbatim"] == selections[item_id], item_id
    # A notes value of `none` is recorded as null; a label keeps its case; a note keeps its words.
    record = _built(_checkpoint_text(variants[0]))
    assert all(item["free_text_notes_verbatim"] is None for item in record["items"])
    assert record["items"][1]["option_selected_verbatim"] == "Does not meet"
    other = _built(_checkpoint_text(variants[1], notes=_all_other_notes()))
    assert other["items"][1]["free_text_notes_verbatim"] == _NOTES_FOR_OTHER

    committed = _read_record()
    committed_record = _built(committed)
    for item in committed_record["items"]:
        item_id = item["item_id"]
        assert item["option_selected_verbatim"] == ruled_selection(committed).get(item_id)
        assert item["free_text_notes_verbatim"] == ruled_notes(committed).get(item_id)
        assert item["provenance"] == ruled_provenance(committed).get(item_id)
        assert item["asked"] == (_record_asked_question(committed, item_id) is not None)
    assert committed_record["checkpoint"]["path"] == RECORD_PATH.relative_to(REPO_ROOT).as_posix()


def test_the_phase_close_condition_follows_the_acceptance_item() -> None:
    expected = {
        "ACCEPTED": True,
        "NOT_ACCEPTED": True,
        "NOT_RULED": False,
        "OTHER_UNRESOLVED": False,
    }
    assert {state: phase_may_close(state) for state in expected} == expected
    for selection in _SELECTION_STATES:
        assert phase_may_close(acceptance_state_of(selection)) == (
            selection in ("Meets", "Does not meet")
        )
    for not_a_state in ("MEETS", "accepted", "", "Meets"):
        assert _rejects(phase_may_close, not_a_state), not_a_state


# ---------------------------------------------------------------------------------------------
# 32-REVIEW CR-01: a committed acceptance record follows the committed ruling. The full binding
# (ruling commit, blob digest, packet and replay digests) is 32-09's test; this is the part that
# needs no git history. Every control is built in memory or under tmp_path.
# ---------------------------------------------------------------------------------------------


def acceptance_record_ruling_problems(checkpoint_text: str, record: dict) -> list[str]:
    """Pure: every way `record` departs from the ruling in `checkpoint_text`. Empty when the
    record's acceptance state is the one the ACCEPTANCE selection maps to (NOT_RULED when it is
    unasked or unruled) and each item equals the builder's own transcription of the checkpoint."""
    selections = ruled_selection(checkpoint_text)
    problems: list[str] = []
    acceptance = selections.get("ACCEPTANCE")
    # R3-WR-02: an unasked or unruled ACCEPTANCE item maps to NOT_RULED. A record is admitted for it
    # only when it equals the rebuild from the checkpoint, so it can never claim more than that.
    try:
        expected_state = acceptance_state_of(acceptance)
    except ValueError as error:
        problems.append(str(error))
    else:
        if record.get("acceptance_state") != expected_state:
            problems.append(
                f"acceptance_state {record.get('acceptance_state')!r} is not {expected_state!r}"
            )
    items = record.get("items")
    by_id: dict = {}
    if isinstance(items, list):
        by_id = {item.get("item_id"): item for item in items if isinstance(item, dict)}
    for item_id in ITEM_IDS:
        item = by_id.get(item_id)
        if item is None:
            problems.append(f"{item_id}: no such item in the record")
        elif item.get(_OPTION_KEY) != selections.get(item_id):
            problems.append(
                f"{item_id}: {item.get(_OPTION_KEY)!r} is not the checkpoint's "
                f"{selections.get(item_id)!r}"
            )
        else:
            # R2-WR-04: the whole item, not only the selection. The transcription is the builder's
            # own (`none` notes are `null`), so every field has one source of truth.
            expected_item = next(
                built
                for built in build_acceptance_record(checkpoint_text, **_BUILD_ARGUMENTS)["items"]
                if built["item_id"] == item_id
            )
            for field in sorted(set(expected_item) | set(item)):
                if item.get(field) != expected_item.get(field):
                    problems.append(
                        f"{item_id}: {field} {item.get(field)!r} is not the checkpoint's "
                        f"{expected_item.get(field)!r}"
                    )
    return problems


def test_the_committed_record_sweep_reports_unparseable_and_variant_kind_records(
    tmp_path: Path,
) -> None:
    unparseable = tmp_path / "unparseable"
    unparseable.mkdir()
    (unparseable / ACCEPTANCE_RECORD_PATH.name).write_text(
        _canonical_text(_valid_record("Meets")) + ",", encoding="utf-8"
    )
    assert committed_acceptance_record_problems(unparseable) != []

    mis_encoded = tmp_path / "mis_encoded"
    mis_encoded.mkdir()
    (mis_encoded / "ANY_NAME.json").write_bytes(b"\xff\xfe not utf-8")
    assert committed_acceptance_record_problems(mis_encoded) != []

    variant = _valid_record("Meets")
    variant["record_kind"] = "DEMO1_ACCEPTANCE_RECORD_V2"
    variant_dir = tmp_path / "variant"
    variant_dir.mkdir()
    (variant_dir / "ANY_NAME.json").write_text(_canonical_text(variant), encoding="utf-8")
    assert committed_acceptance_record_problems(variant_dir) != []

    stateful = tmp_path / "stateful"
    stateful.mkdir()
    (stateful / "ANY_NAME.json").write_text(
        json.dumps({"record_kind": "SOMETHING_ELSE", "acceptance_state": "ACCEPTED"}),
        encoding="utf-8",
    )
    assert committed_acceptance_record_problems(stateful) != []

    unrelated = tmp_path / "unrelated"
    unrelated.mkdir()
    (unrelated / "ANY_NAME.json").write_text(
        json.dumps({"record_kind": "SOMETHING_ELSE"}), encoding="utf-8"
    )
    assert committed_acceptance_record_problems(unrelated) == []


def test_a_committed_acceptance_record_follows_the_committed_checkpoint_ruling() -> None:
    # Controls over in-memory inputs: an ACCEPTED record judged against an unruled checkpoint is
    # reported, and so is each single departure from a ruled one; a faithful record is not.
    unruled = _checkpoint_text({})
    assert acceptance_record_ruling_problems(unruled, _valid_record("Meets")) != []

    ruled_text = _checkpoint_text(
        {"ACCOUNTED": "Meets", "TRACEABLE": "Meets", "ACCEPTANCE": "Does not meet"}
    )
    faithful = _built(ruled_text)
    assert acceptance_record_ruling_problems(ruled_text, faithful) == []
    wrong_state = copy.deepcopy(faithful)
    wrong_state["acceptance_state"] = "ACCEPTED"
    assert acceptance_record_ruling_problems(ruled_text, wrong_state) != []
    wrong_option = copy.deepcopy(faithful)
    wrong_option["items"][0]["option_selected_verbatim"] = "Does not meet"
    assert acceptance_record_ruling_problems(ruled_text, wrong_option) != []
    assert acceptance_record_ruling_problems(ruled_text, _valid_record("Meets")) != []

    # The committed record, if there is one, must follow the committed ruling.
    if ACCEPTANCE_RECORD_PATH.exists():
        committed = json.loads(ACCEPTANCE_RECORD_PATH.read_text(encoding="utf-8"))
        assert acceptance_record_ruling_problems(_read_record(), committed) == []


# ---------------------------------------------------------------------------------------------
# 32-REVIEW-2 R2-CR-01: every acceptance-kind record, under any file name, follows the ruling and
# sits at the one canonical path. Ruling: "Fix R2-CR-01 + R2-WR-04, round 3".
# ---------------------------------------------------------------------------------------------


def _acceptance_kind_records(directory: Path) -> list[tuple[Path, dict]]:
    """Every `*.json` under `directory` that parses to a dict whose `record_kind` is exactly the
    acceptance-record kind. An unparseable file is skipped here; `committed_acceptance_record_
    problems` reports it."""
    found: list[tuple[Path, dict]] = []
    for path in sorted(directory.rglob("*.json")):
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if isinstance(document, dict) and document.get("record_kind") == ACCEPTANCE_RECORD_KIND:
            found.append((path, document))
    return found


def acceptance_records_follow_ruling_problems(directory: Path, checkpoint_text: str) -> list[str]:
    """Every problem with the acceptance-kind records under `directory`, judged against
    `checkpoint_text`."""
    problems: list[str] = []
    for path, document in _acceptance_kind_records(directory):
        if path.relative_to(directory).as_posix() != ACCEPTANCE_RECORD_PATH.name:
            problems.append(f"{path.name}: not at the canonical name {ACCEPTANCE_RECORD_PATH.name}")
        problems.extend(
            f"{path.name}: {problem}"
            for problem in acceptance_record_ruling_problems(checkpoint_text, document)
        )
    return problems


def test_every_acceptance_record_follows_the_ruling_and_sits_at_the_canonical_path(
    tmp_path: Path,
) -> None:
    # The committed tree: every record of the kind, found under any name.
    assert acceptance_records_follow_ruling_problems(DEMO1B_DOCS, _read_record()) == []

    unruled = _checkpoint_text({})
    ruled_text = _checkpoint_text(
        {"ACCOUNTED": "Meets", "TRACEABLE": "Meets", "ACCEPTANCE": "Does not meet"}
    )

    # A fabricated ACCEPTED record under a non-canonical name: the schema-only sweep admits it,
    # the placement and ruling check refuses it.
    renamed = tmp_path / "renamed"
    renamed.mkdir()
    fabricated = _canonical_text(_valid_record("Meets"))
    (renamed / "DEMO_1_ACCEPTANCE_RECORD_FINAL.json").write_text(fabricated, encoding="utf-8")
    assert committed_acceptance_record_problems(renamed) == []
    assert acceptance_records_follow_ruling_problems(renamed, unruled) != []

    # Even a faithful record is refused under a non-canonical name.
    faithful_renamed = tmp_path / "faithful_renamed"
    faithful_renamed.mkdir()
    (faithful_renamed / "DEMO_1_ACCEPTANCE_RECORD_FINAL.json").write_text(
        _canonical_text(_built(ruled_text)), encoding="utf-8"
    )
    assert acceptance_records_follow_ruling_problems(faithful_renamed, ruled_text) != []

    # A canonical-name fabricated record judged against an unruled checkpoint is refused.
    canonical_fabricated = tmp_path / "canonical_fabricated"
    canonical_fabricated.mkdir()
    (canonical_fabricated / ACCEPTANCE_RECORD_PATH.name).write_text(fabricated, encoding="utf-8")
    assert acceptance_records_follow_ruling_problems(canonical_fabricated, unruled) != []

    # A faithful canonical-name record judged against a ruled text passes.
    canonical_faithful = tmp_path / "canonical_faithful"
    canonical_faithful.mkdir()
    (canonical_faithful / ACCEPTANCE_RECORD_PATH.name).write_text(
        _canonical_text(_built(ruled_text)), encoding="utf-8"
    )
    assert acceptance_records_follow_ruling_problems(canonical_faithful, ruled_text) == []

    # No record of the kind at all: nothing to refuse.
    empty = tmp_path / "empty"
    empty.mkdir()
    assert acceptance_records_follow_ruling_problems(empty, unruled) == []


# ---------------------------------------------------------------------------------------------
# 32-REVIEW-2 R2-WR-04: the ruling is read from the checkpoint as committed at HEAD, the working
# tree must equal it, and a record's items are compared whole. Ruling: "Fix R2-CR-01 + R2-WR-04,
# round 3". The ruling-commit ancestry and the digest equality stay 32-09's.
# ---------------------------------------------------------------------------------------------


def head_checkpoint_bytes() -> bytes:
    """The checkpoint record's bytes as committed at HEAD, read through the Phase 21 git reader."""
    root = REPO_ROOT
    commit = demo1a_git_reader.resolve_head_commit(repository_root=root)
    tree = demo1a_git_reader.read_commit(commit, repository_root=root)["tree"]
    parts = _CHECKPOINT_RELATIVE_PATH.split("/")
    for name in parts[:-1]:
        entries = demo1a_git_reader.read_tree(tree, repository_root=root)
        tree = next(
            entry.object_id
            for entry in entries
            if entry.name == name and entry.mode == demo1a_git_reader.TREE_MODE
        )
    leaf = next(
        entry
        for entry in demo1a_git_reader.read_tree(tree, repository_root=root)
        if entry.name == parts[-1] and entry.mode != demo1a_git_reader.TREE_MODE
    )
    return demo1a_git_reader.read_blob_bytes(leaf.object_id, repository_root=root)


def committed_records_follow_head_ruling_problems(
    directory: Path, head_checkpoint: bytes, working_checkpoint: bytes
) -> list[str]:
    """Every problem with the acceptance-kind records under `directory`, judged against the
    checkpoint as committed at HEAD (`head_checkpoint`). When a record exists, the working-tree
    checkpoint (`working_checkpoint`) must be byte-equal to the HEAD blob."""
    problems: list[str] = []
    if _acceptance_kind_records(directory) and working_checkpoint != head_checkpoint:
        problems.append("the working-tree checkpoint is not byte-equal to the HEAD blob")
    problems.extend(
        acceptance_records_follow_ruling_problems(directory, head_checkpoint.decode("utf-8"))
    )
    return problems


def test_the_acceptance_record_is_judged_against_the_checkpoint_committed_at_head(
    tmp_path: Path,
) -> None:
    head_bytes = head_checkpoint_bytes()
    assert head_bytes
    assert _CHECKPOINT_RELATIVE_PATH == RECORD_PATH.relative_to(REPO_ROOT).as_posix()
    assert (
        committed_records_follow_head_ruling_problems(
            DEMO1B_DOCS, head_bytes, RECORD_PATH.read_bytes()
        )
        == []
    )
    if any(_acceptance_kind_records(DEMO1B_DOCS)):
        assert RECORD_PATH.read_bytes() == head_bytes

    unruled = _checkpoint_text({}).encode("utf-8")
    ruled_text = _checkpoint_text(
        {"ACCOUNTED": "Meets", "TRACEABLE": "Meets", "ACCEPTANCE": "Does not meet"}
    )
    ruled = ruled_text.encode("utf-8")

    # A record faithful to an uncommitted working-tree ruling, while HEAD's checkpoint is unruled.
    pairing = tmp_path / "pairing"
    pairing.mkdir()
    (pairing / ACCEPTANCE_RECORD_PATH.name).write_text(
        _canonical_text(_built(ruled_text)), encoding="utf-8"
    )
    assert committed_records_follow_head_ruling_problems(pairing, unruled, ruled) != []

    # The same record, with HEAD ruled and a differing working tree, is refused too.
    edited = (ruled_text + "\nan uncommitted edit\n").encode("utf-8")
    assert committed_records_follow_head_ruling_problems(pairing, ruled, edited) != []

    # Faithful to HEAD, working tree equal to HEAD: nothing to report.
    assert committed_records_follow_head_ruling_problems(pairing, ruled, ruled) == []

    # With no record, a working tree that differs from HEAD is not this check's concern.
    empty = tmp_path / "empty"
    empty.mkdir()
    assert committed_records_follow_head_ruling_problems(empty, unruled, ruled) == []


def test_the_ruling_check_compares_every_item_field_not_only_the_selection() -> None:
    ruled_text = _checkpoint_text(
        {"ACCOUNTED": "Meets", "TRACEABLE": "Other", "ACCEPTANCE": "Does not meet"},
        notes={"TRACEABLE": _NOTES_FOR_OTHER},
    )
    faithful = _built(ruled_text)
    assert acceptance_record_ruling_problems(ruled_text, faithful) == []
    assert faithful["items"][0]["free_text_notes_verbatim"] is None
    assert faithful["items"][1]["free_text_notes_verbatim"] == _NOTES_FOR_OTHER

    altered_provenance = copy.deepcopy(faithful)
    for item in altered_provenance["items"]:
        item["provenance"] = _provenance_text("2099-12-31")
    assert acceptance_record_ruling_problems(ruled_text, altered_provenance) != []

    altered_notes = copy.deepcopy(faithful)
    altered_notes["items"][1]["free_text_notes_verbatim"] = "an invented condition"
    assert acceptance_record_ruling_problems(ruled_text, altered_notes) != []

    invented_notes = copy.deepcopy(faithful)
    invented_notes["items"][0]["free_text_notes_verbatim"] = "an invented condition"
    assert acceptance_record_ruling_problems(ruled_text, invented_notes) != []

    flipped_asked = copy.deepcopy(faithful)
    flipped_asked["items"][2]["asked"] = False
    assert acceptance_record_ruling_problems(ruled_text, flipped_asked) != []

    # `none` in the checkpoint is `null` in the record, exactly as the builder writes it.
    string_none = copy.deepcopy(faithful)
    string_none["items"][0]["free_text_notes_verbatim"] = "none"
    assert acceptance_record_ruling_problems(ruled_text, string_none) != []


# ---------------------------------------------------------------------------------------------
# 32-REVIEW-3 R3-CR-01 + R3-WR-01: an acceptance-kind record is looked for in every committed
# `*.json` blob at HEAD and in a recursive scan of the working-tree docs/; its full repository
# path must be ACCEPTANCE_RECORD_PATH, and a record present at HEAD is judged by its HEAD bytes.
# Ruling: "Fix it, then round 4". Every control is an in-memory (path, bytes) list.
# ---------------------------------------------------------------------------------------------

_CANONICAL_RECORD_REPO_PATH: Final[str] = ACCEPTANCE_RECORD_PATH.relative_to(REPO_ROOT).as_posix()


def _is_acceptance_kind(document: object) -> bool:
    """The sweep's own rule: the exact kind, a kind naming ACCEPTANCE_RECORD, or an
    `acceptance_state` key."""
    if not isinstance(document, dict):
        return False
    kind = document.get("record_kind")
    return (
        kind == ACCEPTANCE_RECORD_KIND
        or (isinstance(kind, str) and "ACCEPTANCE_RECORD" in kind)
        or "acceptance_state" in document
    )


def acceptance_kind_documents(entries: list[tuple[str, bytes]]) -> list[tuple[str, dict]]:
    """Pure: every `(repository path, document)` among `entries` (repository-relative POSIX path,
    bytes) that is a `*.json` parsing to an acceptance-kind dict."""
    found: list[tuple[str, dict]] = []
    for path, data in sorted(entries):
        if not path.endswith(".json"):
            continue
        try:
            document = json.loads(data.decode("utf-8"))
        except ValueError:
            continue
        if _is_acceptance_kind(document):
            found.append((path, document))
    return found


def acceptance_kind_record_problems(
    entries: list[tuple[str, bytes]], checkpoint_text: str
) -> list[str]:
    """Pure: every acceptance-kind record among `entries` must sit at the canonical repository
    path and follow the ruling in `checkpoint_text`."""
    problems: list[str] = []
    for path, document in acceptance_kind_documents(entries):
        if path != _CANONICAL_RECORD_REPO_PATH:
            problems.append(f"{path}: not at the canonical path {_CANONICAL_RECORD_REPO_PATH}")
        problems.extend(
            f"{path}: {problem}"
            for problem in acceptance_record_ruling_problems(checkpoint_text, document)
        )
    return problems


def head_json_entries() -> list[tuple[str, bytes]]:
    """Every `*.json` blob in the tree at HEAD, as `(path, bytes)`, read through the Phase 21 git
    reader."""
    commit = demo1a_git_reader.resolve_head_commit(repository_root=REPO_ROOT)
    return [
        (path, demo1a_git_reader.read_blob_bytes(blob, repository_root=REPO_ROOT))
        for path, (_mode, blob) in sorted(
            demo1a_git_reader.walk_blobs(commit, repository_root=REPO_ROOT).items()
        )
        if path.endswith(".json")
    ]


def working_tree_json_entries(
    docs_directory: Path = REPO_ROOT / "docs", root: Path = REPO_ROOT
) -> list[tuple[str, bytes]]:
    """Every `*.json` under `docs_directory`, recursively, as `(path relative to root, bytes)`."""
    return [
        (path.relative_to(root).as_posix(), path.read_bytes())
        for path in sorted(docs_directory.rglob("*.json"))
        if path.is_file()
    ]


def acceptance_records_at_head_and_working_tree_problems(
    head_entries: list[tuple[str, bytes]],
    working_entries: list[tuple[str, bytes]],
    head_checkpoint: bytes,
    working_checkpoint: bytes,
) -> list[str]:
    """Pure: the records at HEAD are judged by their HEAD bytes against the HEAD checkpoint, the
    working-tree records against the same checkpoint, and a working-tree checkpoint that is not
    byte-equal to the HEAD blob is a problem whenever either side holds a record."""
    problems: list[str] = []
    if (
        acceptance_kind_documents(head_entries) or acceptance_kind_documents(working_entries)
    ) and working_checkpoint != head_checkpoint:
        problems.append("the working-tree checkpoint is not byte-equal to the HEAD blob")
    text = head_checkpoint.decode("utf-8")
    problems.extend(
        f"HEAD {problem}" for problem in acceptance_kind_record_problems(head_entries, text)
    )
    problems.extend(
        f"working tree {problem}"
        for problem in acceptance_kind_record_problems(working_entries, text)
    )
    return problems


def test_an_acceptance_kind_record_anywhere_but_the_canonical_path_is_refused() -> None:
    unruled = _checkpoint_text({})
    unruled_bytes = unruled.encode("utf-8")
    ruled_text = _checkpoint_text(
        {"ACCOUNTED": "Meets", "TRACEABLE": "Meets", "ACCEPTANCE": "Does not meet"}
    )
    ruled = ruled_text.encode("utf-8")
    fabricated = _canonical_text(_valid_record("Meets")).encode("utf-8")
    faithful = _canonical_text(_built(ruled_text)).encode("utf-8")
    canonical = _CANONICAL_RECORD_REPO_PATH
    directory = canonical.rsplit("/", 1)[0]

    # R3-CR-01: one directory below docs/demo1b/, directly under docs/, and elsewhere. The
    # fabricated record is refused wherever it is; a faithful record is refused off the path.
    for path in (
        f"{directory}/final/DEMO_1_ACCEPTANCE_RECORD.json",
        "docs/DEMO_1_ACCEPTANCE_RECORD.json",
        "docs/other/anything.json",
    ):
        assert acceptance_kind_record_problems([(path, fabricated)], unruled) != [], path
        assert acceptance_kind_record_problems([(path, faithful)], ruled_text) != [], path
        assert (
            acceptance_records_at_head_and_working_tree_problems(
                [], [(path, fabricated)], unruled_bytes, unruled_bytes
            )
            != []
        ), path
        assert (
            acceptance_records_at_head_and_working_tree_problems(
                [(path, fabricated)], [], unruled_bytes, unruled_bytes
            )
            != []
        ), path
        assert (
            acceptance_records_at_head_and_working_tree_problems(
                [(path, faithful)], [], ruled, ruled
            )
            != []
        ), path

    # An acceptance-kind document of a variant kind, or one carrying only `acceptance_state`.
    variant = json.dumps({"record_kind": "SOMETHING_ACCEPTANCE_RECORD_V2"}).encode("utf-8")
    stateful = json.dumps({"acceptance_state": "ACCEPTED"}).encode("utf-8")
    for body in (variant, stateful):
        assert acceptance_kind_record_problems([("docs/x/y.json", body)], unruled) != []

    # Not acceptance-kind: nothing to refuse. A non-json path is not read.
    unrelated = json.dumps({"record_kind": "SOMETHING_ELSE"}).encode("utf-8")
    assert acceptance_kind_record_problems([("docs/x/y.json", unrelated)], unruled) == []
    assert acceptance_kind_record_problems([("docs/x/y.txt", fabricated)], unruled) == []

    # R3-WR-01: a fabricated record committed at HEAD but absent from the working tree, and one
    # replaced in the working tree by a faithful copy.
    assert (
        acceptance_records_at_head_and_working_tree_problems(
            [(canonical, fabricated)], [], ruled, ruled
        )
        != []
    )
    assert (
        acceptance_records_at_head_and_working_tree_problems(
            [(canonical, fabricated)], [(canonical, faithful)], ruled, ruled
        )
        != []
    )

    # A faithful record at the canonical path, at HEAD and in the working tree: nothing to report.
    assert (
        acceptance_records_at_head_and_working_tree_problems(
            [(canonical, faithful)], [(canonical, faithful)], ruled, ruled
        )
        == []
    )
    assert (
        acceptance_records_at_head_and_working_tree_problems([], [], unruled_bytes, ruled) == []
    )


def test_the_directory_scan_recurses_below_the_docs_directory(tmp_path: Path) -> None:
    unruled = _checkpoint_text({})
    nested = tmp_path / "final"
    nested.mkdir()
    (nested / ACCEPTANCE_RECORD_PATH.name).write_text(
        _canonical_text(_valid_record("Meets")), encoding="utf-8"
    )
    assert acceptance_records_follow_ruling_problems(tmp_path, unruled) != []
    assert (
        committed_records_follow_head_ruling_problems(
            tmp_path, unruled.encode("utf-8"), unruled.encode("utf-8")
        )
        != []
    )
    ruled_text = _checkpoint_text(
        {"ACCOUNTED": "Meets", "TRACEABLE": "Meets", "ACCEPTANCE": "Does not meet"}
    )
    (nested / ACCEPTANCE_RECORD_PATH.name).write_text(
        _canonical_text(_built(ruled_text)), encoding="utf-8"
    )
    assert acceptance_records_follow_ruling_problems(tmp_path, ruled_text) != []
    entries = working_tree_json_entries(tmp_path, tmp_path)
    assert [path for path, _ in entries] == [f"final/{ACCEPTANCE_RECORD_PATH.name}"]
    assert acceptance_kind_record_problems(entries, unruled) != []


def test_no_acceptance_kind_record_exists_off_the_canonical_path_at_head_or_in_docs() -> None:
    head_bytes = head_checkpoint_bytes()
    head_entries = head_json_entries()
    assert head_entries
    assert any(path.startswith("docs/") for path, _ in head_entries)
    working_entries = working_tree_json_entries()
    assert working_entries
    assert (
        acceptance_records_at_head_and_working_tree_problems(
            head_entries, working_entries, head_bytes, RECORD_PATH.read_bytes()
        )
        == []
    )


# ---------------------------------------------------------------------------------------------
# 32-REVIEW-3 R3-WR-02: an unasked or unruled ACCEPTANCE item is admitted only as a faithful
# NOT_RULED record. Ruling: "Allow faithful NOT_RULED".
# ---------------------------------------------------------------------------------------------


def test_a_faithful_not_ruled_record_is_admitted_for_an_unasked_acceptance_item() -> None:
    unasked = _checkpoint_text(
        {"ACCOUNTED": "Meets", "TRACEABLE": "Meets"},
        asked=frozenset({"ACCOUNTED", "TRACEABLE"}),
    )
    faithful = _built(unasked)
    assert faithful["acceptance_state"] == "NOT_RULED"
    assert acceptance_record_problems(faithful) == []
    assert acceptance_record_ruling_problems(unasked, faithful) == []

    # An ACCEPTED record against the same checkpoint is refused.
    accepted = _valid_record("Meets")
    assert acceptance_record_ruling_problems(unasked, accepted) != []
    claimed = copy.deepcopy(faithful)
    claimed["acceptance_state"] = "ACCEPTED"
    assert acceptance_record_ruling_problems(unasked, claimed) != []

    # The asked-but-unruled checkpoint admits only its own faithful record too.
    unruled = _checkpoint_text({})
    assert acceptance_record_ruling_problems(unruled, _built(unruled)) == []
    assert acceptance_record_ruling_problems(unruled, _valid_record("Meets")) != []
    # A faithful NOT_RULED record is not faithful to a ruled checkpoint.
    ruled_text = _checkpoint_text(
        {"ACCOUNTED": "Meets", "TRACEABLE": "Meets", "ACCEPTANCE": "Does not meet"}
    )
    assert acceptance_record_ruling_problems(ruled_text, faithful) != []
    canonical = _CANONICAL_RECORD_REPO_PATH
    body = _canonical_text(faithful).encode("utf-8")
    unasked_bytes = unasked.encode("utf-8")
    assert (
        acceptance_records_at_head_and_working_tree_problems(
            [(canonical, body)], [(canonical, body)], unasked_bytes, unasked_bytes
        )
        == []
    )


# ---------------------------------------------------------------------------------------------
# 32-09: the committed acceptance record is bound to the ruling commit, the packet, its view and
# the replay record. The record is built by `build_acceptance_record` from the checkpoint blob at
# the ruling commit; no agent chooses its state.
# ---------------------------------------------------------------------------------------------


def test_the_acceptance_record_binds_to_the_ruling_commit_the_packet_and_the_replay_record() -> (
    None
):
    raw = ACCEPTANCE_RECORD_PATH.read_bytes()
    assert b"\r" not in raw
    record = json.loads(raw.decode("utf-8"))
    assert acceptance_record_problems(record) == []

    ruling = record["checkpoint"]["ruling_commit"]
    root = REPO_ROOT
    head = demo1a_git_reader.resolve_head_commit(repository_root=root)
    assert demo1a_git_reader.is_ancestor(ruling, head, repository_root=root)

    parents = demo1a_git_reader.read_commit(ruling, repository_root=root)["parents"]
    assert len(parents) == 1
    changed = demo1a_git_reader.diff_tree_blobs(parents[0], ruling, repository_root=root)
    assert sorted(changed) == [_CHECKPOINT_RELATIVE_PATH]

    blob = blob_at_commit(ruling, _CHECKPOINT_RELATIVE_PATH, repository_root=root)
    assert blob is not None
    blob_bytes = demo1a_git_reader.read_blob_bytes(blob, repository_root=root)
    blob_sha256 = hashlib.sha256(blob_bytes).hexdigest()
    assert record["checkpoint"]["sha256_at_ruling_commit"] == blob_sha256
    assert hashlib.sha256(RECORD_PATH.read_bytes()).hexdigest() == blob_sha256

    checkpoint_text = blob_bytes.decode("utf-8")
    rebuilt = build_acceptance_record(
        checkpoint_text,
        ruling_commit=ruling,
        checkpoint_sha256=blob_sha256,
        packet_sha256=hashlib.sha256(ACCEPTANCE_PACKET_PATH.read_bytes()).hexdigest(),
        packet_view_sha256=hashlib.sha256(
            (DEMO1B_DOCS / "DEMO_1_ACCEPTANCE_PACKET.md").read_bytes()
        ).hexdigest(),
        replay_record_sha256=hashlib.sha256(REPLAY_RECORD_PATH.read_bytes()).hexdigest(),
    )
    assert raw == (_canonical_text(rebuilt) + "\n").encode("utf-8")
    assert record["acceptance_state"] == acceptance_state_of(
        ruled_selection(checkpoint_text)["ACCEPTANCE"]
    )
