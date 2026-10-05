"""DESIGN-03 gate helper (34-05): the frozen design record digest, the seven pinned questions, the
review packet renderer, the unruled checkpoint skeleton and the record parser.

Not a test file. Every figure the packet carries is produced by `fork_consequences` over the real
rows and the real applicability records; nothing in this module states, implies or presumes the
answer to any fork (S12). The questions are fixed here, verbatim, so nothing can be reworded at
ask time; the packet reproduces them and the checkpoint record is committed unruled.

Writer (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import demo3_design_gate as g; ..."
"""

from __future__ import annotations

import hashlib
import json
import re
from itertools import zip_longest
from pathlib import Path
from typing import Final

import demo3_field_measurement as m

from hayes_verify import demo1a_applicability_resolution as r
from hayes_verify import demo3_support_derivation as d
from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    RULING_SECTION_HEADING_PATTERN,
)

REPO_ROOT: Final[Path] = m.REPO_ROOT
_PHASE_NAME: Final[str] = "34-per-control-evidence-design-w1-request-blocking-design-rulin"
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / _PHASE_NAME
PACKET_PATH: Final[Path] = PHASE_DIR / "34-REVIEW-PACKET.md"
CHECKPOINT_PATH: Final[Path] = PHASE_DIR / "34-CHECKPOINT-DESIGN-GATE.md"
CHECKPOINT_RELATIVE_PATH: Final[str] = (
    ".planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/"
    "34-CHECKPOINT-DESIGN-GATE.md"
)
DESIGN_RECORD_RELATIVE_PATH: Final[str] = "docs/demo3/PER_CONTROL_DESIGN_RECORD.json"
DESIGN_RECORD_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "PER_CONTROL_DESIGN_RECORD.json"

# D34-10: the sha256 of the frozen design record. A change to the record changes this digest.
FROZEN_DESIGN_RECORD_SHA256: Final[str] = (
    "275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60"
)

ITEM_IDS: Final[tuple[str, ...]] = d.FORK_IDS

ASK_CALLS: Final[tuple[tuple[str, ...], ...]] = (
    ("SEAM", "CRITERIA_SOURCE", "NO_CRITERION_OUTCOME"),
    ("VOCABULARY", "PRESENCE_ONLY", "EMS_ACQUISITION", "CTRL_033"),
)

# D34-20's six locked topics; topic four is asked as two questions.
TOPICS: Final[tuple[tuple[str, ...], ...]] = (
    ("SEAM",),
    ("CRITERIA_SOURCE",),
    ("NO_CRITERION_OUTCOME",),
    ("VOCABULARY", "PRESENCE_ONLY"),
    ("EMS_ACQUISITION",),
    ("CTRL_033",),
)

ITEM_HEADERS: Final[dict[str, str]] = {
    "SEAM": "Seam",
    "CRITERIA_SOURCE": "Criteria",
    "NO_CRITERION_OUTCOME": "No criterion",
    "VOCABULARY": "Vocabulary",
    "PRESENCE_ONLY": "Presence",
    "EMS_ACQUISITION": "EMS evidence",
    "CTRL_033": "CTRL-033",
}

ITEM_TITLES: Final[dict[str, str]] = {
    "SEAM": "Whether a test-only applicability seam is admitted",
    "CRITERIA_SOURCE": "Whether criteria are developer-ruled or Hayes-proposed",
    "NO_CRITERION_OUTCOME": "What a control with no admitted criterion emits",
    "VOCABULARY": "The admissible outcome vocabulary",
    "PRESENCE_ONLY": "Whether presence-only controls count",
    "EMS_ACQUISITION": "How EMS-class evidence is acquired",
    "CTRL_033": "CTRL-033: by design or a narrower claim",
}

QUESTION_TAIL: Final[str] = (
    " No option carries a preference. To state a condition, choose Other and type it; it is "
    "recorded verbatim, and the fork stays not ruled."
)

QUESTIONS: Final[dict[str, str]] = {
    "SEAM": (
        "SEAM (DESIGN-03): May Phase 36 evaluators be exercised on fixtures with applicability "
        "supplied through a test-only seam (EVAL-03)? Under real EMS authority at pin 62a8955d "
        "all 21 controls refuse at applicability (W1-02). 34-REVIEW-PACKET.md § SEAM shows "
        "the counts the derivation computes for each option."
    )
    + QUESTION_TAIL,
    "CRITERIA_SOURCE": (
        "CRITERIA_SOURCE (DESIGN-03): Are per-control criteria to be developer-ruled, or are the "
        "criteria the design record proposes admitted as Hayes proposals? At pin 62a8955d the EMS "
        "catalog carries no description for any of the 21 controls. Thresholds the record lists "
        "as unruled stay unruled under either option. 34-REVIEW-PACKET.md § CRITERIA_SOURCE "
        "shows the counts the derivation computes for each option."
    )
    + QUESTION_TAIL,
    "NO_CRITERION_OUTCOME": (
        "NO_CRITERION_OUTCOME (DESIGN-03): What does a control with no admitted criterion emit? "
        "Every approved-profile row carries when_authority_absent UNSUPPORTED, and the existing "
        "demo1a evaluators fall back to UNSUPPORTED with EVALUATION_CRITERION_UNDECLARED. This "
        "fork does not change either count in this phase; it determines what Phase 36 emits for "
        "such a control. 34-REVIEW-PACKET.md § NO_CRITERION_OUTCOME shows the computed "
        "figures."
    )
    + QUESTION_TAIL,
    "VOCABULARY": (
        "VOCABULARY (DESIGN-03, topic four, first of its two questions): Which outcome "
        "vocabulary may Phase 36 evaluators emit? Every approved-profile row has "
        "human_review_triggers []. Whether presence-only controls count is the next question, "
        "PRESENCE_ONLY, recorded separately. 34-REVIEW-PACKET.md § VOCABULARY shows the "
        "counts the derivation computes for each option."
    )
    + QUESTION_TAIL,
    "PRESENCE_ONLY": (
        "PRESENCE_ONLY (DESIGN-03, topic four, second of its two questions): Do controls whose "
        "proposed criterion observes artifact or text presence only count as fixture-evaluable? "
        "The design record tags those rows PRESENCE_ONLY by rule (comparison kind "
        "ARTIFACT_PRESENT or TEXT_PATTERN_PRESENT). Presence is not treated as effectiveness "
        "under either option. 34-REVIEW-PACKET.md § PRESENCE_ONLY lists the rows and shows "
        "the counts the derivation computes for each option."
    )
    + QUESTION_TAIL,
    "EMS_ACQUISITION": (
        "EMS_ACQUISITION (DESIGN-03): How is EMS-class evidence (EMS-CTRL-075) to be acquired in "
        "Phase 35? No fixture may carry a fabricated EMS-issued record (ACQ-04). This fork does "
        "not change either count in this phase; it determines the form of the Phase 35 "
        "EMS-class seam. 34-REVIEW-PACKET.md § EMS_ACQUISITION shows the computed figures."
    )
    + QUESTION_TAIL,
    "CTRL_033": (
        "CTRL_033 (DESIGN-03): Is EMS-CTRL-033 UNSUPPORTED by design in this milestone, or is it "
        "assessed on a narrower claim? Rebuild-and-compare is outside the read-only, "
        "fixture-only scope (REQUIREMENTS.md § Future Requirements). 34-REVIEW-PACKET.md "
        "§ CTRL_033 shows the design record's row for EMS-CTRL-033 and the counts the "
        "derivation computes for each option."
    )
    + QUESTION_TAIL,
}

NOT_RULING_NOW: Final[str] = "Not ruling now"

OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    "SEAM": ("Admit the seam", "Do not admit", NOT_RULING_NOW),
    "CRITERIA_SOURCE": ("Developer-ruled", "Hayes proposals", NOT_RULING_NOW),
    "NO_CRITERION_OUTCOME": ("Emit UNSUPPORTED", "Emit AUTHORITY_GAP", NOT_RULING_NOW),
    "VOCABULARY": ("Six-token set", "No-PASS set", NOT_RULING_NOW),
    "PRESENCE_ONLY": ("Count them", "Do not count", NOT_RULING_NOW),
    "EMS_ACQUISITION": ("Supplied artifact", "Service call", NOT_RULING_NOW),
    "CTRL_033": ("By design", "Narrower claim", NOT_RULING_NOW),
}

_SUBSTANTIVE_DESCRIPTIONS: Final[dict[str, tuple[str, str]]] = {
    "SEAM": (
        "Phase 36 may supply applicability to evaluators on fixtures through a test-only seam.",
        "Phase 36 supplies no applicability to evaluators on fixtures.",
    ),
    "CRITERIA_SOURCE": (
        "Criteria are admitted only as the developer rules them.",
        "The design record's proposed criteria are admitted as Hayes proposals.",
    ),
    "NO_CRITERION_OUTCOME": (
        "A control with no admitted criterion emits UNSUPPORTED.",
        "A control with no admitted criterion emits AUTHORITY_GAP.",
    ),
    "VOCABULARY": (
        ("Evaluators emit the six CONTROL_OUTCOMES tokens: PASS, FAIL, UNSUPPORTED, "
        "HUMAN_REVIEW_REQUIRED, AUTHORITY_GAP, NOT_APPLICABLE."),
        ("Evaluators emit EVIDENCE_PRESENT_UNASSESSED, EVIDENCE_MISSING, EVIDENCE_CONFLICTING, "
        "EVIDENCE_INSUFFICIENT, UNSUPPORTED, HUMAN_REVIEW; the schema refuses PASS, COMPLIANT "
        "and EFFECTIVE."),
    ),
    "PRESENCE_ONLY": (
        "Presence-only controls route to human review and count as fixture-evaluable.",
        ("Presence-only controls emit their recorded reason and do not count as "
        "fixture-evaluable."),
    ),
    "EMS_ACQUISITION": (
        ("EMS-class evidence enters as a file read of a supplied, digest-bound artifact with "
        "provenance."),
        ("EMS-class evidence enters through a call to an EMS service, an egress target a later "
        "run request would name."),
    ),
    "CTRL_033": (
        "EMS-CTRL-033 is recorded UNSUPPORTED by design in this milestone.",
        "EMS-CTRL-033 is assessed on the narrower claim its design row states.",
    ),
}

OPTION_DESCRIPTIONS: Final[dict[str, dict[str, str]]] = {
    item: {
        OFFERED_OPTIONS[item][0]: _SUBSTANTIVE_DESCRIPTIONS[item][0],
        OFFERED_OPTIONS[item][1]: _SUBSTANTIVE_DESCRIPTIONS[item][1],
        NOT_RULING_NOW: f"{item} is recorded as NOT_RULED and listed open.",
    }
    for item in ITEM_IDS
}

# Per item, the label that selects each fork value; `Not ruling now` selects NOT_RULED.
LABEL_TO_FORK_VALUE: Final[dict[str, dict[str, str]]] = {
    item: {
        OFFERED_OPTIONS[item][0]: d.ADMITTED_VALUES[item][0],
        OFFERED_OPTIONS[item][1]: d.ADMITTED_VALUES[item][1],
        NOT_RULING_NOW: d.NOT_RULED,
    }
    for item in ITEM_IDS
}

NO_MOVEMENT_LINE: Final[str] = (
    "Computed: every option gives the same fixture-evaluable and live-reachable counts in this "
    "phase."
)

TOPIC_FOUR_NOTICE: Final[str] = (
    "D34-20 locked six question topics. Topic four (VOCABULARY / PRESENCE_ONLY) is asked as two "
    "questions, each answered and recorded separately, so seven items are asked in two calls."
)

VIEWS_SENTENCE: Final[str] = (
    "Both views are hypotheticals computed by the derivation, not rulings: the baseline view "
    "holds every other fork at NOT_RULED, the permissive view holds every other fork at the "
    "value that admits rows (for NO_CRITERION_OUTCOME, its first admitted value)."
)

NETWORK_STATEMENT: Final[str] = (
    "v5.0 adds no network-capable import (REQUIREMENTS.md design decisions)."
)

PREFERENCE_RE: Final[re.Pattern[str]] = re.compile(r"(?i)recommend|prefer(?!ence\.)|suggest|advis")

AGENT_CONCLUSION_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"\brecommend"
    r"|\bwe (conclude|find|judge|believe)\b"
    r"|\b(is|are) (therefore |thus |fully |clearly )?"
    r"(met|satisfied|accepted|acceptable|accounted for|traceable)\b"
    r"|\bshould (be accepted|accept|select|rule|choose)\b"
    r"|\b(the|this) package (meets|does not meet)\b"
    r"|\b(as expected|as predicted)\b"
    r"|\bshould\b"
    r"|\bwe (suggest|advise)\b"
    r"|\b(better|safer|best) (option|choice)\b",
    re.IGNORECASE,
)

# Grammar of the checkpoint record, in the pinned Phase 23 / 32 form.
_OPTION_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r'^\*\*Option selected \(verbatim\):\*\* "(.+)"$', re.MULTILINE
)
_NOTES_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r'^\*\*Free-text notes \(verbatim\):\*\* ("(?:[^"]*)"|none)$', re.MULTILINE
)
_PROVENANCE_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"^\*\*Provenance:\*\* .*AskUserQuestion.*$", re.MULTILINE
)
_QUESTION_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*Question as asked:\*\* (.*)$")
_OPTIONS_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*Options offered, in order:\*\* (.*)$")
_PRESENTED_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\*\*Presented in:\*\*")
_ITEM_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## (\S+) — ")
_RULING_HEADING_RE: Final[re.Pattern[str]] = re.compile(RULING_SECTION_HEADING_PATTERN)
_ANY_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^#{1,6} ")
_NOT_YET_ASKED: Final[str] = "NOT YET ASKED"
SYNTHETIC_PROVENANCE_DATE: Final[str] = "2026-01-01"


# ---------------------------------------------------------------------------------------------
# Real inputs and the figures the packet carries
# ---------------------------------------------------------------------------------------------


def file_sha256(path: Path = DESIGN_RECORD_PATH) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_design_record(path: Path = DESIGN_RECORD_PATH) -> dict:
    return json.loads(path.read_bytes())


def real_applicability_records(profile: dict) -> list[dict]:
    """The real applicability records, one per profile control, at the confirmed EMS pin."""
    return [
        r.resolve_control_applicability(
            control["control_id"],
            ems_commit=r.CONFIRMED_EMS_PIN,
            ems_repository_root=m.EMS_ROOT,
            target_classification=None,
        )
        for control in profile["controls"]
    ]


def measured_facts(record: dict, records: list[dict]) -> dict:
    """Every fact the questions assert, computed from the record and the real records."""
    counts: dict[str, int] = {}
    for item in records:
        key = f"{item['applicability']} / {item.get('code')}"
        counts[key] = counts.get(key, 0) + 1
    rows = record["rows"]
    row_052 = next(row for row in rows if row["control_id"] == "EMS-CTRL-052")
    facts_052 = row_052["ems_facts"]
    return {
        "ems_pin": r.CONFIRMED_EMS_PIN,
        "applicability_record_count": len(records),
        "applicability_code_counts": dict(sorted(counts.items())),
        "row_count": len(rows),
        "catalog_description_present_count": sum(
            1 for row in rows if row["ems_facts"]["catalog_description_present"]
        ),
        "ctrl_052": {
            "catalog_scope": facts_052["catalog_scope"],
            "scope_registry_scope": facts_052["scope_registry_scope"],
            "catalog_evidence_authority": facts_052["catalog_evidence_authority"],
            "scope_registry_evidence_authority": facts_052["scope_registry_evidence_authority"],
            "evidence_authority_agreement": facts_052["evidence_authority_agreement"],
        },
        "network_statement": NETWORK_STATEMENT,
    }


def moves_no_count(entry: dict) -> bool:
    """True when every value of the fork gives the same baseline and permissive figures."""
    figures = {
        (
            tuple(sorted(value["baseline_view"].items())),
            tuple(sorted(value["permissive_view"].items())),
        )
        for value in entry["values"]
    }
    return len(figures) == 1


def _cell(ids: list[str]) -> str:
    return ", ".join(ids) if ids else "none"


def _facts_lines(facts: dict) -> list[str]:
    lines = [
        (f"- Applicability records resolved at pin {facts['ems_pin']}: "
        f"{facts['applicability_record_count']}."),
    ]
    for key, count in facts["applicability_code_counts"].items():
        lines.append(f"- Records with applicability / code {key}: {count}.")
    lines.append(
        f"- Design rows with an EMS catalog description present: "
        f"{facts['catalog_description_present_count']} of {facts['row_count']}."
    )
    c52 = facts["ctrl_052"]
    lines.append(
        "- EMS-CTRL-052 at the pin: catalog scope "
        f"{c52['catalog_scope']}, scope registry scope {c52['scope_registry_scope']}, catalog "
        f"evidence authority {c52['catalog_evidence_authority']}, scope registry evidence "
        f"authority {c52['scope_registry_evidence_authority']}; recorded agreement "
        f"{c52['evidence_authority_agreement']}."
    )
    lines.append(f"- {facts['network_statement']}")
    return lines


# ---------------------------------------------------------------------------------------------
# The review packet
# ---------------------------------------------------------------------------------------------


def render_review_packet(
    *, record: dict, record_sha256: str, consequences: list, facts: dict
) -> str:
    rows = {row["control_id"]: row for row in record["rows"]}
    lines: list[str] = [
        "# Phase 34 -- DESIGN-03 Review Packet",
        "",
        ("Prepared by an agent, built by code from the frozen design record and the figures the "
        "derivation computes. It rules on nothing. It carries no agent conclusion and says "
        "nothing about which option to choose."),
        "",
        f"- Frozen design record: `{DESIGN_RECORD_RELATIVE_PATH}`, sha256 `{record_sha256}`.",
        f"- Checkpoint record: `{CHECKPOINT_RELATIVE_PATH}`.",
        "",
        "## How the questions are asked",
        "",
        TOPIC_FOUR_NOTICE,
        "",
    ]
    for number, call in enumerate(ASK_CALLS, start=1):
        lines.append(f"- Call {number}: {', '.join(call)}.")
    lines += [
        "",
        ("Each item offers two closed options and `Not ruling now`. An `Other` answer is recorded "
        "verbatim and the fork stays not ruled."),
        "",
        "## Measured facts",
        "",
        *_facts_lines(facts),
        "",
        "## Defined terms",
        "",
        f"- Fixture-evaluable: {record['defined_terms']['fixture_evaluable']}",
        f"- Live-reachable: {record['defined_terms']['live_reachable']}",
        "",
    ]
    for entry in consequences:
        fork = entry["fork_id"]
        lines += [f"## {fork}", "", f"Question: {ITEM_TITLES[fork]}.", ""]
        lines.append(f"Rows depending on this fork ({len(entry['rows_depending'])}):")
        lines.append("")
        for control_id in entry["rows_depending"]:
            row = rows[control_id]
            detail = ""
            if fork == "PRESENCE_ONLY":
                detail = f" (comparison kind {row['proposal'].get('comparison_kind')})"
            lines.append(f"- {control_id}: {row['control_name']}{detail}")
        lines.append("")
        if fork == "CTRL_033":
            row = rows["EMS-CTRL-033"]
            lines += [
                "Design record row for EMS-CTRL-033, quoted:",
                "",
                f"- Control name: {row['control_name']}",
                f"- Criterion statement: {row['proposal']['statement']}",
                f"- Comparison kind: {row['proposal'].get('comparison_kind')}",
                f"- Expected: {row['proposal'].get('expected')}",
                f"- Observation: {row['observation']['statement']}",
                "",
            ]
        lines += [
            ("| Value | Selected by | Baseline fixture-evaluable | Baseline live-reachable "
            "| Permissive fixture-evaluable | Permissive live-reachable "
            "| Controls moved (permissive view) |"),
            "|---|---|---|---|---|---|---|",
        ]
        labels = {value: label for label, value in LABEL_TO_FORK_VALUE[fork].items()}
        for value in entry["values"]:
            base, perm = value["baseline_view"], value["permissive_view"]
            lines.append(
                f"| {value['value']} | {labels[value['value']]} "
                f"| {base['fixture_evaluable_count']} | {base['live_reachable_count']} "
                f"| {perm['fixture_evaluable_count']} | {perm['live_reachable_count']} "
                f"| {_cell(value['moved_in_permissive_view'])} |"
            )
        lines.append("")
        if moves_no_count(entry):
            lines += [NO_MOVEMENT_LINE, ""]
        lines += [VIEWS_SENTENCE, ""]
    lines += ["## Questions as they will be asked", ""]
    for item in ITEM_IDS:
        call_number = next(n for n, call in enumerate(ASK_CALLS, start=1) if item in call)
        lines += [
            f"### {item}",
            "",
            f"Header: {ITEM_HEADERS[item]}",
            f"Ask call: {call_number}",
            "",
            f"Question: {QUESTIONS[item]}",
            "",
        ]
        for label in OFFERED_OPTIONS[item]:
            lines.append(f"- `{label}`: {OPTION_DESCRIPTIONS[item][label]}")
        lines.append("")
    return "\n".join(lines)


def scannable_text(text: str, record: dict) -> str:
    """`text` with each design-record control name replaced by a fixed token.

    The names are quoted record data, not agent prose, and one real name ("Security Advisory
    Monitoring") contains a word the preference pattern matches. Only those exact strings are
    removed; every other word stays scanned."""
    names = sorted({row["control_name"] for row in record["rows"]}, key=len, reverse=True)
    for name in names:
        text = text.replace(name, "CONTROL_NAME")
    return text


def packet_problems(text: str, expected: str) -> list[str]:
    """Empty when equal; else one entry naming the first differing line."""
    got_lines, want_lines = text.split("\n"), expected.split("\n")
    for number, (got, want) in enumerate(zip_longest(got_lines, want_lines), start=1):
        if got != want:
            return [f"line {number}: {got!r} != {want!r}"]
    return []


def packet_fork_section(text: str, fork: str) -> str:
    """The text of the packet's `## <fork>` section, to the next `## ` heading."""
    lines = text.split("\n")
    start = lines.index(f"## {fork}")
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "\n".join(lines[start:end])


# ---------------------------------------------------------------------------------------------
# The checkpoint record
# ---------------------------------------------------------------------------------------------


def _expected_options_line(item: str) -> str:
    return "; ".join(f"`{label}`" for label in OFFERED_OPTIONS[item])


def _skeleton_header() -> list[str]:
    return [
        "# Phase 34 -- DESIGN-03 Blocking Gate Checkpoint Record",
        "",
        ("**What this record is (DESIGN-03, D34-20).** This is the committed ruling record for "
        "Phase 34's blocking checkpoint: the developer's ruling on the seven design forks of "
        "the per-control evidence design. D34-20 locked six topics; they map to seven items, "
        "each ruled on its own: SEAM, CRITERIA_SOURCE, NO_CRITERION_OUTCOME, VOCABULARY, "
        "PRESENCE_ONLY, EMS_ACQUISITION and CTRL_033."),
        "",
        ("**Written by an agent; every unasked or unruled field is unruled on purpose.** Every "
        "field below reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately "
        "by the executor that wrote this skeleton. Nothing here is a developer ruling, an "
        "approval, an inference or a default. This checkpoint has not been performed until a "
        "ruling is recorded, and an unruled item is the correct, honest state of this record "
        "until then (CLAUDE.md Section Human checkpoints: \"If a checkpoint has not been "
        "performed, the correct record is that it has not been performed.\")."),
        "",
        ("**Only the orchestrator writes a ruling field, and only verbatim.** The orchestrator, "
        "never a subagent, asks the items through its own `AskUserQuestion` calls in the main "
        "session, in two calls of at most four items. After each answer, the orchestrator alone "
        "writes that item's question as asked, its options offered in order, and its "
        "`### Developer Ruling` body, exactly as `AskUserQuestion` returned it, with no "
        "paraphrase, normalisation or translation. A free-text answer, including a condition, "
        "is recorded as the option `Other`, with the text in the notes, and the fork stays not "
        "ruled. No agent may author, infer, pre-fill, relay or record a ruling on this "
        "record's behalf."),
        "",
        ("**Committed alone, before any tracking write.** Once ruled, this record is committed "
        "by itself, with an explicit path, before `.planning/STATE.md`, `.planning/ROADMAP.md` "
        "or `.planning/REQUIREMENTS.md` are touched and before anything downstream consumes it."),
        "",
        ("**A partial ruling closes only what it covers.** An item the developer does not answer "
        "stays `NOT YET ASKED` and `NOT YET RULED`. The seven items are independent: a ruling "
        "on one never implies a ruling on another."),
        "",
        f"**Topic four.** {TOPIC_FOUR_NOTICE}",
        "",
        ("**Never auto-approvable.** This checkpoint carries `gate=\"blocking\"` and is never "
        "satisfied by agent-authored text. It is never auto-approved, whatever "
        "`workflow.auto_advance`, `workflow._auto_chain_active` or `workflow.human_verify_mode` "
        "says, and not by D34-21 or the standing unattended ruling of 2026-09-17: both stop "
        "*at* this gate. An executor that reaches the checkpoint task halts and returns; it "
        "does not call `AskUserQuestion` and it does not write to this file."),
        "",
        ("**Where the material lives.** The frozen design record is "
        f"`{DESIGN_RECORD_RELATIVE_PATH}`, sha256 `{FROZEN_DESIGN_RECORD_SHA256}`. Everything "
        "the developer reviews, and every question exactly as it will be asked, is in "
        "`.planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/"
        "34-REVIEW-PACKET.md`, referenced item by item below. This record carries no duplicate "
        "of that material; it carries only each item's question, options and ruling."),
        "",
    ]


def render_checkpoint_skeleton() -> str:
    lines = _skeleton_header()
    for item in ITEM_IDS:
        lines += [
            f"## {item} — {ITEM_TITLES[item]}",
            "",
            f"**Presented in:** 34-REVIEW-PACKET.md § {item}",
            "",
            f"**Question as asked:** {_NOT_YET_ASKED}",
            "",
            f"**Options offered, in order:** {_NOT_YET_ASKED}",
            "",
            "### Developer Ruling",
            "",
            NOT_YET_RULED_SENTINEL,
            "",
        ]
    return "\n".join(lines)


def _normalise(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def agent_authored_checkpoint_text(text: str) -> str:
    """The agent-authored parts of a record: the header, each item heading and each
    `Presented in` line. Question and option lines and every ruling section are dropped."""
    lines = _normalise(text).split("\n")
    kept: list[str] = []
    in_ruling = False
    seen_item = False
    for line in lines:
        if line.startswith("## "):
            in_ruling = False
            seen_item = True
            kept.append(line)
            continue
        if _RULING_HEADING_RE.match(line):
            in_ruling = True
            continue
        if in_ruling:
            continue
        if not seen_item or _PRESENTED_LINE_RE.match(line):
            kept.append(line)
    return "\n".join(kept)


def checkpoint_header(text: str) -> str:
    """Everything before the first `## ` item heading."""
    lines = _normalise(text).split("\n")
    end = next((i for i, line in enumerate(lines) if line.startswith("## ")), len(lines))
    return "\n".join(lines[:end])


def _item_blocks(lines: list[str]) -> dict[str, tuple[int, int]]:
    starts: dict[str, list[int]] = {}
    for index, line in enumerate(lines):
        match = _ITEM_HEADING_RE.match(line)
        if match:
            starts.setdefault(match.group(1), []).append(index)
    blocks: dict[str, tuple[int, int]] = {}
    for item, indexes in starts.items():
        if len(indexes) != 1:
            continue
        start = indexes[0]
        end = next(
            (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines)
        )
        blocks[item] = (start, end)
    return blocks


def _ruling_body(lines: list[str], block: tuple[int, int]) -> str | None:
    start, end = block
    ruling_start = next((i for i in range(start, end) if _RULING_HEADING_RE.match(lines[i])), None)
    if ruling_start is None:
        return None
    ruling_end = next(
        (i for i in range(ruling_start + 1, end) if _ANY_HEADING_RE.match(lines[i])), end
    )
    return "\n".join(lines[ruling_start + 1 : ruling_end]).strip("\n")


def _item_bodies(text: str) -> dict[str, str]:
    lines = _normalise(text).split("\n")
    bodies: dict[str, str] = {}
    for item, block in _item_blocks(lines).items():
        body = _ruling_body(lines, block)
        if body is not None:
            bodies[item] = body
    return bodies


def _item_line(text: str, item: str, pattern: re.Pattern[str]) -> str | None:
    lines = _normalise(text).split("\n")
    block = _item_blocks(lines).get(item)
    if block is None:
        return None
    for line in lines[block[0] : block[1]]:
        match = pattern.match(line)
        if match:
            return match.group(1)
    return None


def asked_question(text: str, item: str) -> str | None:
    """The item's recorded question, or None while it still reads NOT YET ASKED."""
    question = _item_line(text, item, _QUESTION_LINE_RE)
    if question is None or question.strip() == _NOT_YET_ASKED:
        return None
    return question


def offered_labels(text: str, item: str) -> tuple[str, ...] | None:
    line = _item_line(text, item, _OPTIONS_LINE_RE)
    if line is None or line.strip() == _NOT_YET_ASKED:
        return None
    return tuple(part.strip().strip("`") for part in line.split(";"))


def ruled_selection(text: str) -> dict[str, str | None]:
    """Each item's verbatim selected label, or None for an unruled or malformed body."""
    bodies = _item_bodies(text)
    selected: dict[str, str | None] = {}
    for item in ITEM_IDS:
        body = bodies.get(item)
        if body is None or body.strip() == NOT_YET_RULED_SENTINEL:
            selected[item] = None
            continue
        found = _OPTION_LINE_RE.findall(body)
        selected[item] = found[0] if len(found) == 1 else None
    return selected


def free_text_notes(text: str, item: str) -> str | None:
    body = _item_bodies(text).get(item)
    if body is None or body.strip() == NOT_YET_RULED_SENTINEL:
        return None
    found = _NOTES_LINE_RE.findall(body)
    if len(found) != 1 or found[0] == "none":
        return None
    return found[0][1:-1]


def asked_item_problems(text: str) -> list[str]:
    """An asked item carries its pinned question and options; a selection is one offered label,
    or Other with non-empty notes; a ruled item carries the provenance line. Holds vacuously on
    the wholly unasked, wholly unruled skeleton."""
    problems: list[str] = []
    selections = ruled_selection(text)
    bodies = _item_bodies(text)
    for item in ITEM_IDS:
        question = asked_question(text, item)
        asked = question is not None
        if asked:
            if question != QUESTIONS[item]:
                problems.append(f"{item}: recorded question does not match QUESTIONS")
            if offered_labels(text, item) != OFFERED_OPTIONS[item]:
                problems.append(f"{item}: recorded options do not match OFFERED_OPTIONS")
        selected = selections.get(item)
        if selected is None:
            continue
        if not asked:
            problems.append(f"{item}: ruled but never recorded as asked")
        elif selected not in OFFERED_OPTIONS[item] and selected != "Other":
            problems.append(f"{item}: selection {selected!r} is not offered or Other")
        if selected == "Other" and not (free_text_notes(text, item) or "").strip():
            problems.append(f"{item}: selection 'Other' without free-text notes")
        if not _PROVENANCE_LINE_RE.search(bodies.get(item, "")):
            problems.append(f"{item}: ruled without an AskUserQuestion provenance line")
    return problems


def _ruled_body(selected: str, notes: str | None) -> str:
    notes_text = "none" if notes is None else f'"{notes}"'
    return "\n".join(
        [
            f'**Option selected (verbatim):** "{selected}"',
            f"**Free-text notes (verbatim):** {notes_text}",
            ("**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main "
            f"session on {SYNTHETIC_PROVENANCE_DATE}; not relayed through any subagent."),
        ]
    )


def ruled_variant(
    text: str, selections: dict[str, str], notes: dict[str, str] | None = None
) -> str:
    """An in-memory copy of `text` with each item in `selections` recorded as asked (pinned
    question and options) and ruled to that label. Never written anywhere."""
    chosen_notes = notes or {}
    lines = _normalise(text).split("\n")
    blocks = _item_blocks(lines)
    for item, (start, end) in sorted(blocks.items(), key=lambda pair: -pair[1][0]):
        if item not in selections:
            continue
        out: list[str] = []
        in_ruling = False
        for line in lines[start:end]:
            if _RULING_HEADING_RE.match(line):
                out += [line, "", _ruled_body(selections[item], chosen_notes.get(item)), ""]
                in_ruling = True
                continue
            if in_ruling:
                continue
            if _QUESTION_LINE_RE.match(line):
                line = f"**Question as asked:** {QUESTIONS[item]}"
            elif _OPTIONS_LINE_RE.match(line):
                line = f"**Options offered, in order:** {_expected_options_line(item)}"
            out.append(line)
        lines[start:end] = out
    return "\n".join(lines)


def checkpoint_state(text: str) -> str:
    """NOT_PERFORMED when every item is unruled, else PERFORMED."""
    bodies = _item_bodies(text)
    unruled = all(
        bodies.get(item, NOT_YET_RULED_SENTINEL).strip() == NOT_YET_RULED_SENTINEL
        for item in ITEM_IDS
    )
    return "NOT_PERFORMED" if unruled else "PERFORMED"


def write_lf(path: Path, text: str) -> None:
    """Write `text` as LF-only UTF-8 bytes (S6)."""
    path.write_bytes(text.encode("utf-8"))
