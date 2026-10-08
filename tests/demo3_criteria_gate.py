"""D36-01 gate helper (36-07): the pinned questions, the criteria row transform, the review packet
renderer, the unruled checkpoint skeleton and the record parser.

Not a test file. Every reading and figure the packet carries is rendered from the evaluators' own
constants, `criterion_availability_code`, `post_criteria_rows` and `derive` over the frozen design
record, the DESIGN-03 ruling and the real applicability records; nothing in this module states,
implies or presumes the answer to any item (S12). The questions are fixed here, verbatim, so
nothing can be reworded at ask time; the packet reproduces them and the checkpoint record is
committed unruled.

Writer (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import demo3_criteria_gate as g; ..."
"""

from __future__ import annotations

import ast
import copy
import hashlib
import json
import re
from itertools import zip_longest
from pathlib import Path
from typing import Final

import demo3_design_gate as g34
import demo3_field_measurement as m

from hayes_verify import demo3_comparison_kinds as kinds
from hayes_verify import demo3_control_collectors as collectors
from hayes_verify import demo3_control_evaluators as ev
from hayes_verify import demo3_support_derivation as d
from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    RULING_SECTION_HEADING_PATTERN,
)

REPO_ROOT: Final[Path] = m.REPO_ROOT
_PHASE_NAME: Final[str] = "36-collectors-evaluators-21-controls"
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / _PHASE_NAME
PACKET_PATH: Final[Path] = PHASE_DIR / "36-REVIEW-PACKET.md"
CHECKPOINT_PATH: Final[Path] = PHASE_DIR / "36-CHECKPOINT-CRITERIA-GATE.md"
PACKET_RELATIVE_PATH: Final[str] = f".planning/phases/{_PHASE_NAME}/36-REVIEW-PACKET.md"
CHECKPOINT_RELATIVE_PATH: Final[str] = (
    f".planning/phases/{_PHASE_NAME}/36-CHECKPOINT-CRITERIA-GATE.md"
)
DESIGN_RECORD_RELATIVE_PATH: Final[str] = g34.DESIGN_RECORD_RELATIVE_PATH
DESIGN_RECORD_PATH: Final[Path] = g34.DESIGN_RECORD_PATH
DESIGN_RULING_RELATIVE_PATH: Final[str] = "docs/demo3/DESIGN_RULING_RECORD.json"
DESIGN_RULING_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "DESIGN_RULING_RECORD.json"

# D34-10: the sha256 of the frozen design record. A change to the record changes this digest.
FROZEN_DESIGN_RECORD_SHA256: Final[str] = (
    "275c8f5c6bc46accb520a036e7145a33"
    "81853841756a79343dcf76928d8d8d60"
)

SECTION: Final[str] = "§"
EM_DASH: Final[str] = chr(0x2014)
NOT_RULING_NOW: Final[str] = "Not ruling now"

_CRITERION_NUMBERS: Final[tuple[str, ...]] = (
    "009",
    "010",
    "011",
    "012",
    "013",
    "014",
    "015",
    "017",
    "018",
    "019",
    "020",
    "021",
    "022",
    "039",
    "042",
    "079",
)
CRITERION_ITEMS: Final[tuple[str, ...]] = tuple(f"CRITERION_{n}" for n in _CRITERION_NUMBERS)
VALUE_ITEMS: Final[tuple[str, ...]] = (
    "REVIEW_COUNT_010",
    "REVIEW_COUNT_039",
    "TAG_PATTERN_013",
    "SAMPLE_SIZE_014",
    "LINK_MINIMUM_014",
    "READING_013",
    "READING_014",
    "READING_039",
    "PATTERN_042",
)
ITEM_IDS: Final[tuple[str, ...]] = CRITERION_ITEMS + VALUE_ITEMS
ASKED_CONTROLS: Final[tuple[str, ...]] = tuple(f"EMS-CTRL-{n}" for n in _CRITERION_NUMBERS)

ASK_CALLS: Final[tuple[tuple[str, ...], ...]] = (
    CRITERION_ITEMS[0:4],
    CRITERION_ITEMS[4:8],
    CRITERION_ITEMS[8:12],
    CRITERION_ITEMS[12:16],
    VALUE_ITEMS[0:4],
    VALUE_ITEMS[4:8],
    VALUE_ITEMS[8:9],
)

# D36-04: asked about nothing; each keeps the recorded reason the evaluators emit.
NOT_ASKED_CONTROLS: Final[tuple[str, ...]] = (
    "EMS-CTRL-033",
    "EMS-CTRL-030",
    "EMS-CTRL-052",
    "EMS-CTRL-062",
    "EMS-CTRL-075",
)

ITEM_TARGETS: Final[dict[str, tuple[str, str] | None]] = {
    **{item: None for item in CRITERION_ITEMS},
    "REVIEW_COUNT_010": ("EMS-CTRL-010", ev.REVIEW_COUNT),
    "REVIEW_COUNT_039": ("EMS-CTRL-039", ev.REVIEW_COUNT),
    "TAG_PATTERN_013": ("EMS-CTRL-013", ev.TAG_PATTERN),
    "SAMPLE_SIZE_014": ("EMS-CTRL-014", ev.SAMPLE_SIZE),
    "LINK_MINIMUM_014": ("EMS-CTRL-014", ev.LINK_MINIMUM),
    "READING_013": ("EMS-CTRL-013", ev.AGGREGATION),
    "READING_014": ("EMS-CTRL-014", ev.AGGREGATION),
    "READING_039": ("EMS-CTRL-039", ev.AGGREGATION),
    "PATTERN_042": ("EMS-CTRL-042", ev.PATTERN),
}

QUESTION_TAIL: Final[str] = (
    " No option carries a preference. To state a condition, choose Other and type it; it is "
    "recorded verbatim, and the item stays not ruled."
)

CRITERION_LABELS: Final[tuple[str, str, str]] = (
    "Admit as proposed",
    "Do not admit",
    NOT_RULING_NOW,
)
_CRITERION_VALUES: Final[tuple[str, str, str]] = (ev.ADMITTED, ev.NOT_ADMITTED, ev.NOT_RULED)
_TYPE_NAMES: Final[dict[type, str]] = {bool: "boolean", int: "integer", str: "string"}

_COUNT_123: Final[tuple[tuple[str, str, int], ...]] = (
    ("1", "The minimum is 1.", 1),
    ("2", "The minimum is 2.", 2),
    ("3", "The minimum is 3.", 3),
)

# Each value or reading item: (header, title, question before the tail, options), where an option
# is (label, description, mapped value). The question texts are the plan's, verbatim.
_VALUE_SPECS: Final[dict[str, tuple[str, str, str, tuple[tuple[str, str, object], ...]]]] = {
    "REVIEW_COUNT_010": (
        "Count 010",
        "Minimum approving review count for EMS-CTRL-010",
        (
            "REVIEW_COUNT_010 (D36-03): What minimum required_approving_review_count must "
            "EMS-CTRL-010's branch protection reply show? This value is used only if "
            "CRITERION_010 is admitted; while it is not ruled, EMS-CTRL-010 emits UNSUPPORTED "
            "with THRESHOLD_NOT_DEVELOPER_RULED."
        ),
        _COUNT_123,
    ),
    "REVIEW_COUNT_039": (
        "Count 039",
        "Minimum environment reviewer count for EMS-CTRL-039",
        (
            "REVIEW_COUNT_039 (D36-03): What minimum reviewer count must an environment show "
            "for EMS-CTRL-039? An environment's count is the number of reviewers entries "
            "across its protection_rules. This value is used only if CRITERION_039 is "
            "admitted; while it is not ruled, EMS-CTRL-039 emits UNSUPPORTED with "
            "THRESHOLD_NOT_DEVELOPER_RULED."
        ),
        _COUNT_123,
    ),
    "TAG_PATTERN_013": (
        "Tag 013",
        "Tag pattern EMS-CTRL-013's tag-target rulesets name",
        (
            "TAG_PATTERN_013 (D36-03): Which tag pattern must EMS-CTRL-013's tag-target "
            "rulesets name? Each conditions.ref_name.include entry of a ruleset whose target "
            "is tag is compared with the ruled pattern as an exact string; READING_013 asks "
            "how the entries combine. This value is used only if CRITERION_013 is admitted; "
            "while it is not ruled, EMS-CTRL-013 emits UNSUPPORTED with "
            "THRESHOLD_NOT_DEVELOPER_RULED."
        ),
        (
            ("refs/tags/*", "The ruled pattern is refs/tags/*.", "refs/tags/*"),
            ("refs/tags/v*", "The ruled pattern is refs/tags/v*.", "refs/tags/v*"),
            ("~ALL", "The ruled pattern is ~ALL.", "~ALL"),
        ),
    ),
    "SAMPLE_SIZE_014": (
        "Sample 014",
        "Pull request sample size for EMS-CTRL-014",
        (
            "SAMPLE_SIZE_014 (D36-03): How many pull requests form EMS-CTRL-014's sample? The "
            "first N pull request nodes of the recorded reply are taken in recorded order; "
            "fewer than N recorded is EVIDENCE_INSUFFICIENT. This value is used only if "
            "CRITERION_014 is admitted; while it is not ruled, EMS-CTRL-014 emits UNSUPPORTED "
            "with THRESHOLD_NOT_DEVELOPER_RULED."
        ),
        (
            ("5", "The sample is the first 5 pull requests.", 5),
            ("10", "The sample is the first 10 pull requests.", 10),
            ("25", "The sample is the first 25 pull requests.", 25),
        ),
    ),
    "LINK_MINIMUM_014": (
        "Link 014",
        "Minimum linked issues per sampled pull request",
        (
            "LINK_MINIMUM_014 (Open Question 3): What minimum closingIssuesReferences.totalCount "
            "must a sampled pull request show for EMS-CTRL-014? The design record lists only "
            "SAMPLE_SIZE as unruled, but the comparison also needs this value. It is used only "
            "if CRITERION_014 is admitted; while it is not ruled, EMS-CTRL-014 emits "
            "UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED."
        ),
        (
            ("1", "The minimum is 1.", 1),
            ("2", "The minimum is 2.", 2),
        ),
    ),
    "READING_013": (
        "Reading 013",
        "How EMS-CTRL-013's tag patterns combine",
        (
            "READING_013 (Open Question 3): How do the include entries of EMS-CTRL-013's "
            "tag-target rulesets combine? The design record states no rule. With no tag-target "
            "ruleset the comparison does not match under either option. Used only if "
            "CRITERION_013 is admitted; while it is not ruled, EMS-CTRL-013 emits UNSUPPORTED "
            "with READING_NOT_DEVELOPER_RULED."
        ),
        (
            (
                "Every entry",
                "Every include entry of every tag-target ruleset must equal the ruled pattern.",
                kinds.EVERY,
            ),
            (
                "Any entry",
                "At least one include entry of a tag-target ruleset must equal the ruled pattern.",
                kinds.ANY,
            ),
        ),
    ),
    "READING_014": (
        "Reading 014",
        "How EMS-CTRL-014's sampled pull requests combine",
        (
            "READING_014 (Open Question 3): How do the sampled pull requests of EMS-CTRL-014 "
            "combine? The design record states no rule. With an empty sample the comparison "
            "does not match under either option. Used only if CRITERION_014 is admitted; while "
            "it is not ruled, EMS-CTRL-014 emits UNSUPPORTED with READING_NOT_DEVELOPER_RULED."
        ),
        (
            (
                "Every pull request",
                "Every sampled pull request must meet LINK_MINIMUM_014.",
                kinds.EVERY,
            ),
            (
                "Any pull request",
                "At least one sampled pull request must meet LINK_MINIMUM_014.",
                kinds.ANY,
            ),
        ),
    ),
    "READING_039": (
        "Reading 039",
        "How EMS-CTRL-039's environments combine",
        (
            "READING_039 (Open Question 3): How do the environments of EMS-CTRL-039 combine? "
            "The design record states no rule. With no environment the comparison does not "
            "match under either option. Used only if CRITERION_039 is admitted; while it is "
            "not ruled, EMS-CTRL-039 emits UNSUPPORTED with READING_NOT_DEVELOPER_RULED."
        ),
        (
            (
                "Every environment",
                "Every environment must meet REVIEW_COUNT_039.",
                kinds.EVERY,
            ),
            (
                "Any environment",
                "At least one environment must meet REVIEW_COUNT_039.",
                kinds.ANY,
            ),
        ),
    ),
    "PATTERN_042": (
        "Pattern 042",
        "Literal EMS-CTRL-042's workflow text must contain",
        (
            "PATTERN_042 (Open Question 3): Which literal must EMS-CTRL-042's workflow text "
            "contain? The design record's expected value, infrastructure scanner name, is a "
            "description, not a literal. The ruled literal is matched as an exact, "
            "case-sensitive substring. Used only if CRITERION_042 is admitted; while it is "
            "not ruled, EMS-CTRL-042 emits UNSUPPORTED with PATTERN_NOT_DEVELOPER_RULED."
        ),
        (
            ("checkov", "The literal is checkov.", "checkov"),
            ("tfsec", "The literal is tfsec.", "tfsec"),
            ("trivy", "The literal is trivy.", "trivy"),
        ),
    ),
}

PREFERENCE_RE: Final[re.Pattern[str]] = g34.PREFERENCE_RE
AGENT_CONCLUSION_PATTERN: Final[re.Pattern[str]] = g34.AGENT_CONCLUSION_PATTERN

# Grammar of the checkpoint record, in the pinned Phase 23 / 32 / 34 form.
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
_RULING_HEADING_RE: Final[re.Pattern[str]] = re.compile(RULING_SECTION_HEADING_PATTERN)
_NOTES_LABEL: Final[str] = "**Free-text notes (verbatim):** "
# A ruling line holds one of these labels with no letter before it; a mention after a word is not.
_RULING_LINE_PREFIXES: Final[tuple[str, ...]] = (
    "**Option selected (verbatim):**",
    "**Free-text notes (verbatim):**",
    "**Provenance:**",
)
_HEADER_RULING_PROBLEM: Final[str] = "record: ruling line outside every item's ruling body"
_NOT_YET_ASKED: Final[str] = "NOT YET ASKED"
SYNTHETIC_PROVENANCE_DATE: Final[str] = "2026-01-01"

# The test files whose function names the packet lists as covering the machinery.
COVERING_TEST_FILES: Final[tuple[str, ...]] = (
    "test_demo3_control_evaluators.py",
    "test_demo3_degraded_inputs.py",
    "test_demo3_chain_load_bearing.py",
    "test_demo3_evaluator_output.py",
    "test_demo3_seam_isolation.py",
    "test_demo3_pregate_refusals.py",
)

_REPLY_TAG_RULESET: Final[str] = '[{"target":"tag","conditions":{"ref_name":{"include":%s}}}]'
_REPLY_ENVIRONMENT: Final[str] = (
    '{"environments":[{"protection_rules":[{"reviewers":[%s,%s]}]}]}'
)
_REPLY_REVIEWER: Final[str] = '{"reviewer":{"login":"a"}}'

# The replies the packet shows, per control, run through the collectors' own read. A wrong-shape
# value (`0`, `1`, `5`, `7`) stands where an object, a list or a string belongs; none is an
# offered value, and no probe carries an offered tag pattern or literal.
SHAPE_PROBES: Final[dict[str, tuple[str, ...]]] = {
    "EMS-CTRL-013": (
        "[]",
        '[{"target":"branch","conditions":{"ref_name":{"include":["example-entry"]}}}]',
        _REPLY_TAG_RULESET % '["example-entry"]',
        '[{"target":"tag"}]',
        _REPLY_TAG_RULESET % "[]",
        _REPLY_TAG_RULESET % '"example-entry"',
        _REPLY_TAG_RULESET % "[1]",
        "[7]",
        '{"message":"Not Found"}',
    ),
    "EMS-CTRL-020": (
        '{"license":{"spdx_id":"EXAMPLE-ID"}}',
        '{"license":null}',
        '{"license":{"spdx_id":null}}',
        '{"license":{"spdx_id":""}}',
        '{"license":{}}',
        "{}",
        '{"message":"Not Found"}',
        "[]",
        '{"license":{"spdx_id":0}}',
    ),
    "EMS-CTRL-021": (
        '{"sbom":{"packages":[{"name":"example"}]}}',
        '{"sbom":{"packages":[]}}',
        '{"sbom":{"packages":null}}',
        '{"sbom":{}}',
        "{}",
        '{"message":"Not Found"}',
        "[]",
        '{"sbom":{"packages":[null]}}',
        '{"sbom":{"packages":5}}',
    ),
    "EMS-CTRL-039": (
        '{"environments":[]}',
        _REPLY_ENVIRONMENT % (_REPLY_REVIEWER, _REPLY_REVIEWER),
        '{"environments":[{"protection_rules":[]}]}',
        '{"environments":[{}]}',
        '{"environments":[{"protection_rules":"x"}]}',
        '{"environments":[{"protection_rules":[{"reviewers":[null]}]}]}',
        '{"environments":[{"protection_rules":[{"reviewers":[{"id":1}]}]}]}',
        '{"message":"Not Found"}',
    ),
    "EMS-CTRL-079": (
        '{"files":{"readme":{"name":"a"},"security":{"name":"b"}}}',
        '{"files":{"readme":{"name":"a"},"security":null}}',
        '{"files":{"readme":{"name":"a"}}}',
        '{"files":{"readme":7,"security":true}}',
        "{}",
        '{"message":"Not Found"}',
        "[]",
    ),
}
_VERDICT_READ_CONTROLS: Final[tuple[str, ...]] = ("EMS-CTRL-020", "EMS-CTRL-021", "EMS-CTRL-079")
_EMPTY_MEMBER_CONTROLS: Final[tuple[str, ...]] = ("EMS-CTRL-013", "EMS-CTRL-039")


# ---------------------------------------------------------------------------------------------
# Real inputs
# ---------------------------------------------------------------------------------------------


def file_sha256(path: Path = DESIGN_RECORD_PATH) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_design_record(path: Path = DESIGN_RECORD_PATH) -> dict:
    return json.loads(path.read_bytes())


def load_design_ruling(path: Path = DESIGN_RULING_PATH) -> dict:
    """The seven DESIGN-03 fork values, read from the closed ruling record."""
    return dict(json.loads(path.read_bytes())["ruling"])


def real_applicability_records(profile: dict) -> list[dict]:
    return g34.real_applicability_records(profile)


def _rows_by_control(rows: list) -> dict[str, dict]:
    return {row["control_id"]: row for row in rows}


def control_of(item: str) -> str:
    """The control a criterion item or a value item is about."""
    target = ITEM_TARGETS.get(item)
    if target is not None:
        return target[0]
    return f"EMS-CTRL-{item[-3:]}"


def value_items_of(control_id: str) -> tuple[str, ...]:
    return tuple(
        item
        for item in VALUE_ITEMS
        if ITEM_TARGETS[item] is not None and ITEM_TARGETS[item][0] == control_id
    )


def _join_ids(ids: tuple[str, ...]) -> str:
    if len(ids) == 1:
        return ids[0]
    return ", ".join(ids[:-1]) + " and " + ids[-1]


# ---------------------------------------------------------------------------------------------
# The questions, pinned
# ---------------------------------------------------------------------------------------------


def _expected_detail(row: dict) -> str:
    proposal = row["proposal"]
    kind = proposal["comparison_kind"]
    control_id = row["control_id"]
    if kind == kinds.FIELD_EQUALS:
        readable, value = kinds.expected_value(proposal["expected"])
        if not readable:
            raise ValueError(f"{control_id}: expected value not readable")
        return (
            f", expected {proposal['expected']}, read as the JSON {_TYPE_NAMES[type(value)]} "
            f"{kinds.canonical_text(value)}"
        )
    if kind == kinds.FIELD_AT_LEAST:
        ids = _join_ids(value_items_of(control_id))
        return f", at least the value asked separately as {ids}"
    if kind == kinds.FIELD_IN_SET:
        return f", in the set asked separately as {_join_ids(value_items_of(control_id))}"
    if kind == kinds.ARTIFACT_PRESENT:
        return (
            ", presence only; a match routes to human review and never to PASS "
            "(PRESENCE_ONLY ruling)"
        )
    if kind == kinds.TEXT_PATTERN_PRESENT:
        return (
            f", presence of a literal asked separately as {_join_ids(value_items_of(control_id))}"
            "; a match routes to human review and never to PASS (PRESENCE_ONLY ruling)"
        )
    raise ValueError(f"{control_id}: comparison kind {kind!r} not admitted")


def criterion_question(row: dict) -> str:
    """The pinned question for a criterion item, built from the design row (D36-02)."""
    control_id = row["control_id"]
    item = f"CRITERION_{control_id[-3:]}"
    proposal = row["proposal"]
    return (
        f"{item} (D36-02): Is the proposed criterion for {control_id} admitted? "
        f"Proposal: {proposal['statement']} "
        f"Comparison: {proposal['comparison_kind']} on {row['observation']['reads']}"
        f"{_expected_detail(row)}. "
        f"36-REVIEW-PACKET.md {SECTION} {item} states how Hayes reads it, the evidence slots "
        "it needs and what each answer changes."
    ) + QUESTION_TAIL


def _criterion_descriptions(control_id: str) -> tuple[str, str, str]:
    item = f"CRITERION_{control_id[-3:]}"
    return (
        f"{control_id}'s proposed criterion is admitted as the packet reads it.",
        f"{control_id}'s proposed criterion is not admitted.",
        f"{item} is recorded as NOT_RULED and listed open.",
    )


def _build_questions(record: dict) -> dict[str, str]:
    rows = _rows_by_control(record["rows"])
    questions: dict[str, str] = {}
    for item in CRITERION_ITEMS:
        questions[item] = criterion_question(rows[control_of(item)])
    for item in VALUE_ITEMS:
        questions[item] = _VALUE_SPECS[item][2] + QUESTION_TAIL
    return questions


ITEM_HEADERS: Final[dict[str, str]] = {
    **{item: f"CTRL-{item[-3:]}" for item in CRITERION_ITEMS},
    **{item: _VALUE_SPECS[item][0] for item in VALUE_ITEMS},
}

ITEM_TITLES: Final[dict[str, str]] = {
    **{
        item: f"Whether EMS-CTRL-{item[-3:]}'s proposed criterion is admitted"
        for item in CRITERION_ITEMS
    },
    **{item: _VALUE_SPECS[item][1] for item in VALUE_ITEMS},
}

QUESTIONS: Final[dict[str, str]] = _build_questions(load_design_record())

OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    **{item: CRITERION_LABELS for item in CRITERION_ITEMS},
    **{
        item: tuple(label for label, _desc, _value in _VALUE_SPECS[item][3]) + (NOT_RULING_NOW,)
        for item in VALUE_ITEMS
    },
}

OPTION_DESCRIPTIONS: Final[dict[str, dict[str, str]]] = {
    **{
        item: dict(zip(CRITERION_LABELS, _criterion_descriptions(control_of(item)), strict=True))
        for item in CRITERION_ITEMS
    },
    **{
        item: {
            **{label: desc for label, desc, _value in _VALUE_SPECS[item][3]},
            NOT_RULING_NOW: f"{item} is recorded as NOT_RULED and listed open.",
        }
        for item in VALUE_ITEMS
    },
}

# Per item, the label that selects each value; `Not ruling now` selects NOT_RULED.
LABEL_TO_VALUE: Final[dict[str, dict[str, object]]] = {
    **{
        item: {
            CRITERION_LABELS[0]: _CRITERION_VALUES[0],
            CRITERION_LABELS[1]: _CRITERION_VALUES[1],
            NOT_RULING_NOW: ev.NOT_RULED,
        }
        for item in CRITERION_ITEMS
    },
    **{
        item: {
            **{label: value for label, _desc, value in _VALUE_SPECS[item][3]},
            NOT_RULING_NOW: ev.NOT_RULED,
        }
        for item in VALUE_ITEMS
    },
}


def mapped_value(item: str, label: object) -> object:
    """The contract value an offered label selects. `Other`, an unoffered label, an unasked item
    (None) and `Not ruling now` give NOT_RULED; free text is never mapped onto an option."""
    mapping = LABEL_TO_VALUE[item]
    if isinstance(label, str) and label in mapping:
        return mapping[label]
    return ev.NOT_RULED


def values_from_selections(selections: dict) -> dict[str, object]:
    """Each item's contract value from its selected label (None when unasked or unruled)."""
    return {item: mapped_value(item, selections.get(item)) for item in ITEM_IDS}


# ---------------------------------------------------------------------------------------------
# The criteria mapping and the row transform
# ---------------------------------------------------------------------------------------------


def criteria_from_values(values_by_item: dict, rows: list) -> dict[str, dict]:
    """The 36-01 criteria mapping for the 16 asked controls. The decision comes from the
    criterion item, the kind and expected value from the design row, and the ruled values from
    the value items; an item absent from `values_by_item` reads NOT_RULED."""
    by_control = _rows_by_control(rows)
    criteria: dict[str, dict] = {}
    for item in CRITERION_ITEMS:
        control_id = control_of(item)
        proposal = by_control[control_id]["proposal"]
        ruled = {value_id: ev.NOT_RULED for value_id in ev.REQUIRED_VALUE_IDS.get(control_id, ())}
        for value_item in value_items_of(control_id):
            ruled[ITEM_TARGETS[value_item][1]] = values_by_item.get(value_item, ev.NOT_RULED)
        criteria[control_id] = {
            "decision": values_by_item.get(item, ev.NOT_RULED),
            "comparison_kind": proposal["comparison_kind"],
            "expected": proposal["expected"],
            "ruled_values": ruled,
        }
    return criteria


def post_criteria_rows(rows: list, criteria: object) -> list[dict]:
    """The design rows as the derivation reads them after a criteria ruling (36-11 reuses it).

    For each of the 16 asked controls, a criterion that is available at the criterion gate loses
    the CRITERIA_SOURCE dependency; one that is not becomes an UNSUPPORTED_REASON row carrying the
    code the evaluators emit. EMS-CTRL-033 carries the DESIGN-03 by-design reason. The four
    recorded-reason controls are unchanged. Input rows are never mutated."""
    entries = criteria if isinstance(criteria, dict) else {}
    transformed: list[dict] = []
    for row in rows:
        copied = copy.deepcopy(dict(row))
        control_id = copied["control_id"]
        if control_id == "EMS-CTRL-033":
            copied["proposal"] = {
                "kind": "UNSUPPORTED_REASON",
                "code": ev.CTRL_033_UNSUPPORTED_BY_DESIGN_RULED,
            }
        elif control_id in ASKED_CONTROLS:
            code = ev.criterion_availability_code(control_id, entries.get(control_id))
            if code is None:
                copied["fork_dependencies"] = [
                    fork for fork in copied["fork_dependencies"] if fork != "CRITERIA_SOURCE"
                ]
            else:
                copied["proposal"] = {"kind": "UNSUPPORTED_REASON", "code": code}
        transformed.append(copied)
    return transformed


def offered_values(item: str) -> list[object]:
    """The concrete values an item offers, in offered order, without `Not ruling now`."""
    return [
        LABEL_TO_VALUE[item][label] for label in OFFERED_OPTIONS[item] if label != NOT_RULING_NOW
    ]


def hypothetical_values(*, admitted: bool, pick: int = 0) -> dict[str, object]:
    """Every criterion item admitted with every value item at its `pick`-th offered value, or
    every item unruled."""
    if not admitted:
        return {item: ev.NOT_RULED for item in ITEM_IDS}
    values: dict[str, object] = {item: ev.ADMITTED for item in CRITERION_ITEMS}
    for item in VALUE_ITEMS:
        offered = offered_values(item)
        values[item] = offered[pick % len(offered)]
    return values


def _figures(result: dict) -> dict:
    return {
        "fixture_evaluable_count": result["fixture_evaluable_count"],
        "live_reachable_count": result["live_reachable_count"],
        "fixture_evaluable_reason_counts": result["fixture_evaluable_reason_counts"],
        "live_reachable_reason_counts": result["live_reachable_reason_counts"],
    }


def _derive_from_values(rows: list, ruling: dict, records: list, values: dict) -> dict:
    criteria = criteria_from_values(values, rows)
    return d.derive(post_criteria_rows(rows, criteria), ruling, records)


def hypothetical_views(rows: list, ruling: dict, records: list, pick: int = 0) -> dict:
    """Two computed views over the real DESIGN-03 ruling and the real applicability records."""
    every = hypothetical_values(admitted=True, pick=pick)
    nothing = hypothetical_values(admitted=False)
    return {
        "every_criterion_admitted": _figures(_derive_from_values(rows, ruling, records, every)),
        "no_criterion_admitted": _figures(_derive_from_values(rows, ruling, records, nothing)),
    }


def item_consequences(rows: list, records: list, ruling: dict | None = None) -> dict[str, list]:
    """Per criterion item, the criterion-gate code and the derived fixture state for each answer,
    all computed through `criterion_availability_code`, `post_criteria_rows` and `derive`."""
    chosen = load_design_ruling() if ruling is None else ruling
    consequences: dict[str, list] = {}
    for item in CRITERION_ITEMS:
        control_id = control_of(item)
        owned = value_items_of(control_id)
        ruled = {value_item: offered_values(value_item)[0] for value_item in owned}
        cases: list[tuple[str, dict]] = [
            (f"{CRITERION_LABELS[0]}, every value ruled", {item: ev.ADMITTED, **ruled}),
        ]
        for value_item in owned:
            cases.append(
                (
                    f"{CRITERION_LABELS[0]}, {value_item} not ruled",
                    {item: ev.ADMITTED, **ruled, value_item: ev.NOT_RULED},
                )
            )
        cases.append((CRITERION_LABELS[1], {item: ev.NOT_ADMITTED, **ruled}))
        cases.append((CRITERION_LABELS[2], dict(ruled)))
        entries = []
        for answer, values in cases:
            criteria = criteria_from_values(values, rows)
            code = ev.criterion_availability_code(control_id, criteria[control_id])
            derived = d.derive(post_criteria_rows(rows, criteria), chosen, records)
            state = next(c for c in derived["controls"] if c["control_id"] == control_id)
            entries.append(
                {
                    "answer": answer,
                    "criterion_gate_code": code,
                    "fixture_evaluable": state["fixture_evaluable"]["value"],
                    "reason": state["fixture_evaluable"]["reason"],
                }
            )
        consequences[item] = entries
    return consequences


def covering_test_names() -> list[str]:
    """`file::function` for every top-level test function of the covering test files."""
    names: list[str] = []
    for file_name in COVERING_TEST_FILES:
        path = REPO_ROOT / "tests" / file_name
        tree = ast.parse(path.read_text(encoding="utf-8"))
        names += [
            f"tests/{file_name}::{node.name}"
            for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
        ]
    return names


# ---------------------------------------------------------------------------------------------
# The review packet
# ---------------------------------------------------------------------------------------------


def _reason_cell(counts: dict) -> str:
    return "; ".join(f"{reason} {count}" for reason, count in counts.items())


def _docstring_line(function: object) -> str:
    return " ".join(str(getattr(function, "__doc__", "") or "").split())


def _slot_text(control_id: str) -> str:
    return ", ".join(f"`{slot}` ({basis})" for slot, basis in collectors.CONTROL_SLOTS[control_id])


def _outcome_text(verdict: str, control_id: str) -> str:
    outcome, code = ev._outcome_for_verdict(verdict, control_id)
    return f"{verdict} gives {outcome} with {code}"


def _refusal_code() -> str:
    """The evidence-quality code a read-path-absent slot stops at, from the evaluators' own chain
    over a bundle that is otherwise complete."""
    bundle = {
        "class_status": collectors.ACQUIRED,
        "slots": [{"has_content": True}],
        "problems": [collectors.READ_PATH_ABSENT],
    }
    codes = ev._evidence_quality_codes(bundle, None)
    if len(codes) != 1 or codes[0] not in ev.EVIDENCE_QUALITY_CODES:
        raise ValueError(f"a read-path-absent slot does not stop the chain at one code: {codes!r}")
    return codes[0]


def _refusal_text() -> str:
    return (
        f"refused: {collectors.READ_PATH_ABSENT}, stopped as {_refusal_code()} "
        "before any comparison"
    )


def _read_probe(control_id: str, probe: str) -> tuple[object, bool]:
    """The collectors' own read of one pinned reply: the fact and whether the path was absent."""
    slot_id = collectors._FACT_SLOT[control_id]
    return collectors._read_fact(control_id, {slot_id: json.loads(probe)}, {}, None)


def _presence_verdict(control_id: str, fact: object) -> str:
    kind, expected = ev.CRITERION_DESIGN[control_id]
    kind_criterion = {"expected": expected}
    if isinstance(fact, list):
        verdicts = [kinds.compare(kind, member, kind_criterion) for member in fact]
        return kinds.aggregate(verdicts, kinds.EVERY)
    return kinds.compare(kind, fact, kind_criterion)


def _empty_aggregate_text() -> str:
    every = kinds.aggregate([], kinds.EVERY)
    any_of = kinds.aggregate([], kinds.ANY)
    if every != kinds.MISMATCH or any_of != kinds.MISMATCH:
        raise ValueError(f"an empty member list does not aggregate to MISMATCH: {every} {any_of}")
    return f"with no member the aggregate is {every} under {kinds.EVERY} and under {kinds.ANY}"


def shape_readings(control_id: str) -> list[tuple[str, str]]:
    """`(probe, read as)` for each pinned reply of `control_id`, computed through the collectors'
    own read, the evaluators' chain, the comparison engine and the verdict mapping."""
    readings: list[tuple[str, str]] = []
    for probe in SHAPE_PROBES[control_id]:
        fact, absent = _read_probe(control_id, probe)
        if absent:
            readings.append((probe, _refusal_text()))
            continue
        text = f"observed fact {kinds.canonical_text(fact)}"
        if control_id in _VERDICT_READ_CONTROLS:
            text += "; " + _outcome_text(_presence_verdict(control_id, fact), control_id)
        elif control_id in _EMPTY_MEMBER_CONTROLS and fact == []:
            text += "; " + _empty_aggregate_text()
        readings.append((probe, text))
    return readings


def _short_sample_statement() -> str:
    """Control 014: a sample shorter than the ruled size, an empty one included, stops at the
    completeness position for every offered size, before any comparison."""
    sizes = offered_values("SAMPLE_SIZE_014")
    for size in sizes:
        criterion = {"ruled_values": {ev.SAMPLE_SIZE: size}}
        for count in (0, size - 1):
            bundle = {
                "control_id": ev._SAMPLE_CONTROL,
                "class_status": collectors.ACQUIRED,
                "slots": [{"has_content": True}],
                "problems": [],
                "observed": [1] * count,
            }
            if ev._evidence_quality_codes(bundle, criterion) != (ev.EVIDENCE_INSUFFICIENT,):
                raise ValueError(f"a sample of {count} does not stop for size {size}")
    shown = ", ".join(str(size) for size in sizes)
    return (
        "- A recorded sample shorter than the ruled size, an empty one included, stops at "
        f"{ev.EVIDENCE_INSUFFICIENT} before any comparison, for every offered "
        f"SAMPLE_SIZE_014 value ({shown}); no comparison runs over an empty sample."
    )


def _unusable_include_statements() -> list[str]:
    """Control 013: a tag-target ruleset without a usable include is refused, never dropped; with
    no tag-target ruleset the member list is empty."""
    rulesets = (
        '[{"target":"tag"}]',
        _REPLY_TAG_RULESET % "[]",
        _REPLY_TAG_RULESET % '"example-entry"',
        _REPLY_TAG_RULESET % "[1]",
        _REPLY_TAG_RULESET % '[""]',
    )
    for probe in rulesets:
        if _read_probe("EMS-CTRL-013", probe) != (None, True):
            raise ValueError(f"an unusable include is not refused: {probe}")
    if _read_probe("EMS-CTRL-013", "[]") != ([], False):
        raise ValueError("no tag-target ruleset does not give an empty member list")
    refusal = f"{collectors.READ_PATH_ABSENT}, stopped as {_refusal_code()}"
    _empty_aggregate_text()
    verdict = kinds.aggregate([], kinds.EVERY)
    return [
        (
            "- A tag-target ruleset whose include list is absent, empty, not a list, or holds a "
            f"member that is not a non-empty string is refused under both options ({refusal}); "
            "it is never dropped."
        ),
        (
            "- With no tag-target ruleset the member list is empty and the aggregate is "
            f"{verdict} under {kinds.EVERY} and under {kinds.ANY}."
        ),
    ]


def _reviewer_count_statement() -> str:
    """Control 039: each reviewers entry counts once, a repeated entry included; a malformed
    entry, a malformed list or a malformed rule is refused."""
    if _read_probe("EMS-CTRL-039", SHAPE_PROBES["EMS-CTRL-039"][1]) != ([2], False):
        raise ValueError("a repeated reviewers entry is not counted once per entry")
    refused = (
        '{"environments":[{"protection_rules":[{"reviewers":[null]}]}]}',
        '{"environments":[{"protection_rules":[{"reviewers":[{"id":1}]}]}]}',
        '{"environments":[{"protection_rules":[{"reviewers":"x"}]}]}',
        '{"environments":[{"protection_rules":[7]}]}',
        '{"environments":[{"protection_rules":"x"}]}',
    )
    for probe in refused:
        if _read_probe("EMS-CTRL-039", probe) != (None, True):
            raise ValueError(f"a malformed reviewers shape is not refused: {probe}")
    refusal = f"{collectors.READ_PATH_ABSENT}, stopped as {_refusal_code()}"
    return (
        "- Each reviewers entry is counted once, a repeated entry included. A reviewers member "
        "that is not an object carrying a reviewer object, a reviewers value that is not a list, "
        "a rule that is not an object, or a protection_rules value that is not a list is "
        f"refused ({refusal})."
    )


def _computed_statements(item: str) -> list[str]:
    """The computed statements a value or reading item's packet section carries."""
    if item == "READING_013":
        return _unusable_include_statements()
    if item == "READING_014":
        return [_short_sample_statement()]
    if item == "REVIEW_COUNT_039":
        return [_reviewer_count_statement()]
    return []


def _criterion_section(control_id: str, row: dict, entries: list) -> list[str]:
    item = f"CRITERION_{control_id[-3:]}"
    proposal = row["proposal"]
    kind = proposal["comparison_kind"]
    function_name = kinds.KIND_FUNCTION_NAMES[kind]
    lines = [
        f"## {item}",
        "",
        f"- Control: {control_id}, {row['control_name']}.",
        f"- Proposal, quoted from the design record: {proposal['statement']}",
        f"- Comparison kind: {kind}.",
        f"- Read, quoted from the design record: {row['observation']['reads']}",
        (
            "- Read description in the collectors' constants: "
            f"{collectors.READ_DESCRIPTIONS[control_id]}"
        ),
        (
            f"- The kind, quoted from `{function_name}` in the comparison engine: "
            f"{_docstring_line(getattr(kinds, function_name))}"
        ),
    ]
    expected = proposal["expected"]
    if kind == kinds.FIELD_EQUALS:
        value = kinds.expected_value(expected)[1]
        lines.append(
            f"- Recorded expected value `{expected}` is read as the JSON "
            f"{_TYPE_NAMES[type(value)]} {kinds.canonical_text(value)}."
        )
    else:
        lines.append(f"- Recorded expected value: `{expected}`.")
    lines.append(f"- Evidence slots: {_slot_text(control_id)}.")
    lines.append(
        "- Verdict mapping: "
        + "; ".join(
            _outcome_text(verdict, control_id)
            for verdict in (kinds.MATCH, kinds.MISMATCH, kinds.NOT_COMPARABLE)
        )
        + "."
    )
    if ev._is_presence_only(control_id):
        lines.append(
            "- Presence only: a match routes to human review and is never the pass outcome "
            "(PRESENCE_ONLY ruling)."
        )
    if control_id in ev._LIST_CONTROLS:
        if control_id == ev._FIXED_AGGREGATION_CONTROL:
            aggregation = f"fixed by the evaluators at {kinds.EVERY}"
        else:
            aggregation = f"{kinds.EVERY} or {kinds.ANY}, as ruled by the reading item"
        lines.append(
            "- Members are compared one by one, then aggregated; aggregation is "
            f"{aggregation}. The aggregator, quoted: {_docstring_line(kinds.aggregate)}"
        )
    if control_id == ev._SAMPLE_CONTROL:
        lines.append(
            "- Sample: the first SAMPLE_SIZE_014 nodes in recorded order; fewer recorded is "
            f"{ev.EVIDENCE_INSUFFICIENT}."
        )
        lines.append(_short_sample_statement())
    depends = value_items_of(control_id)
    lines.append(f"- Value items this criterion depends on: {', '.join(depends) or 'none'}.")
    unruled = proposal.get("unruled_thresholds") or []
    lines.append(
        f"- Thresholds the design record lists as unruled: {', '.join(unruled) or 'none'}."
    )
    if control_id in SHAPE_PROBES:
        lines += [
            "",
            f"How a reply's shape is read, computed by the collector for {control_id}:",
            "",
            "| Reply (JSON) | Read as |",
            "|---|---|",
        ]
        lines += [f"| `{probe}` | {read_as} |" for probe, read_as in shape_readings(control_id)]
    lines += [
        "",
        f"What each answer changes, computed for {control_id}:",
        "",
        "| Answer | Criterion gate code | Fixture-evaluable | Derivation reason |",
        "|---|---|---|---|",
    ]
    for entry in entries:
        code = entry["criterion_gate_code"] or "no stop"
        value = "true" if entry["fixture_evaluable"] else "false"
        lines.append(f"| {entry['answer']} | {code} | {value} | {entry['reason']} |")
    lines.append("")
    return lines


def _value_section(item: str, rows: dict, call_number: int) -> list[str]:
    control_id, value_id = ITEM_TARGETS[item]
    row = rows[control_id]
    criterion_item = f"CRITERION_{control_id[-3:]}"
    values = {criterion_item: ev.ADMITTED}
    for other in value_items_of(control_id):
        values[other] = offered_values(other)[0]
    values[item] = ev.NOT_RULED
    entry = criteria_from_values(values, list(rows.values()))[control_id]
    code = ev.criterion_availability_code(control_id, entry)
    listed = value_id in (row["proposal"].get("unruled_thresholds") or [])
    labels = ", ".join(f"`{label}`" for label in OFFERED_OPTIONS[item])
    return [
        f"## {item}",
        "",
        f"- Supplies: the value {value_id} for {control_id}, {row['control_name']}.",
        f"- Read by the control, quoted from the design record: {row['observation']['reads']}",
        f"- The design record lists {value_id} as unruled: {'yes' if listed else 'no'}.",
        f"- Offered options, in order: {labels}.",
        f"- Used only if {criterion_item} is admitted.",
        (
            f"- While unruled, with {criterion_item} admitted, {control_id} emits "
            f"{ev.STOP_OUTCOME} with {code}."
        ),
        *_computed_statements(item),
        f"- Asked in call {call_number}.",
        "",
    ]


def render_review_packet(*, record: dict, record_sha256: str, ruling: dict, records: list) -> str:
    rows_list = record["rows"]
    rows = _rows_by_control(rows_list)
    facts = g34.measured_facts(record, records)
    consequences = item_consequences(rows_list, records, ruling)
    views = hypothetical_views(rows_list, ruling, records)
    lines: list[str] = [
        "# Phase 36 -- D36-01 Review Packet",
        "",
        (
            "Prepared by an agent, built by code from the frozen design record, the evaluators' "
            "own constants and the derivation. It rules on nothing. It carries no agent "
            "conclusion and says nothing about which option to choose."
        ),
        "",
        f"- Frozen design record: `{DESIGN_RECORD_RELATIVE_PATH}`, sha256 `{record_sha256}`.",
        f"- DESIGN-03 ruling record: `{DESIGN_RULING_RELATIVE_PATH}`.",
        f"- Checkpoint record: `{CHECKPOINT_RELATIVE_PATH}`.",
        (
            "- K is the commit that freezes this material (K3, the re-freeze after the "
            "confirmation review, ruling R36-E10); its hash is recorded in 36-18-SUMMARY.md and "
            "is not stated here."
        ),
        "",
        "## How the questions are asked",
        "",
        (
            f"{len(ITEM_IDS)} independent items are asked in {len(ASK_CALLS)} calls of at most "
            f"four, multiSelect false: {len(CRITERION_ITEMS)} criterion items (D36-02) first, "
            f"then {len(VALUE_ITEMS)} value and reading items (D36-03 and Open Question 3)."
        ),
        "",
    ]
    for number, call in enumerate(ASK_CALLS, start=1):
        lines.append(f"- Call {number}: {', '.join(call)}.")
    lines += [
        "",
        (
            "The value and reading items are asked whatever the criterion answers were. Every "
            "call is asked whatever the earlier answers were; nothing is inferred for one item "
            "from another."
        ),
        "",
        (
            f"Each item offers its closed options and `{NOT_RULING_NOW}`. An `Other` answer is "
            "recorded verbatim and the item stays not ruled. An admitted criterion whose value "
            "is unruled stays UNSUPPORTED under its own reason."
        ),
        "",
        "Not asked (D36-04), each with the reason the evaluators emit:",
        "",
    ]
    for control_id in NOT_ASKED_CONTROLS:
        lines.append(f"- {control_id}: {ev.RECORDED_REASONS[control_id]}")
    presence = [
        row["control_id"]
        for row in rows_list
        if row["proposal"].get("comparison_kind") in kinds.PRESENCE_KINDS
    ]
    criterion_rows = sum(1 for row in rows_list if row["proposal"]["kind"] == "CRITERION")
    lines += ["", "## Measured facts", ""]
    lines.append(
        f"- Applicability records resolved at pin {facts['ems_pin']}: "
        f"{facts['applicability_record_count']}."
    )
    for key, count in facts["applicability_code_counts"].items():
        lines.append(f"- Records with applicability / code {key}: {count}.")
    lines += [
        f"- Design rows proposing a criterion: {criterion_rows} of {facts['row_count']}.",
        (
            "- Rows whose comparison kind is "
            f"{' or '.join(kinds.PRESENCE_KINDS)}: {', '.join(presence)}."
        ),
        "",
        "## The machinery being ruled on",
        "",
        "Each chain is walked first match wins, in the order listed.",
        "",
        f"- Applicability chain: {', '.join(ev.APPLICABILITY_CODES)}.",
        f"- Evidence-quality chain: {', '.join(ev.EVIDENCE_QUALITY_CODES)}.",
        f"- Criterion chain: {', '.join(ev.CRITERION_CODES)}.",
        (
            "- Recorded reasons emitted at the criterion chain's first position: "
            + ", ".join(f"{cid} {code}" for cid, code in ev.RECORDED_REASONS.items())
            + "."
        ),
        "",
        "The tests that cover the machinery:",
        "",
    ]
    lines += [f"- `{name}`" for name in covering_test_names()]
    lines += ["", "## Hypothetical views (computed)", "", "DESIGN-03 ruling used:", ""]
    lines += [f"- {fork}: {ruling[fork]}" for fork in d.FORK_IDS]
    lines += [
        "",
        (
            "Both views are computations by the derivation over that ruling and the real "
            "applicability records, not rulings. The counts do not depend on which offered "
            "value is chosen for any value item."
        ),
        "",
    ]
    labels = {
        "every_criterion_admitted": "Every criterion item admitted, every value item ruled",
        "no_criterion_admitted": "No criterion item admitted, every item unruled",
    }
    for key, figures in views.items():
        total = len(rows_list)
        lines += [
            f"{labels[key]}:",
            "",
            (
                f"- Fixture-evaluable: {figures['fixture_evaluable_count']} of {total}; "
                f"reasons: {_reason_cell(figures['fixture_evaluable_reason_counts'])}."
            ),
            (
                f"- Live-reachable: {figures['live_reachable_count']} of {total}; "
                f"reasons: {_reason_cell(figures['live_reachable_reason_counts'])}."
            ),
            "",
        ]
    for item in CRITERION_ITEMS:
        control_id = control_of(item)
        lines += _criterion_section(control_id, rows[control_id], consequences[item])
    for item in VALUE_ITEMS:
        call_number = next(n for n, call in enumerate(ASK_CALLS, start=1) if item in call)
        lines += _value_section(item, rows, call_number)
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
    """`text` with each design-record control name replaced by a fixed token (the names are
    quoted record data, and one real name contains a word the preference pattern matches)."""
    return g34.scannable_text(text, record)


def packet_problems(text: str, expected: str) -> list[str]:
    """Empty when equal; else one entry naming the first differing line."""
    got_lines, want_lines = text.split("\n"), expected.split("\n")
    for number, (got, want) in enumerate(zip_longest(got_lines, want_lines), start=1):
        if got != want:
            return [f"line {number}: {got!r} != {want!r}"]
    return []


def packet_section(text: str, heading: str) -> str:
    """The text of the packet's section, from `heading` to the next `## ` heading."""
    lines = text.split("\n")
    start = lines.index(heading)
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "\n".join(lines[start:end])


# ---------------------------------------------------------------------------------------------
# The checkpoint record
# ---------------------------------------------------------------------------------------------


def _expected_options_line(item: str) -> str:
    return "; ".join(f"`{label}`" for label in OFFERED_OPTIONS[item])


def _skeleton_header() -> list[str]:
    return [
        "# Phase 36 -- D36-01 Criteria Blocking Gate Checkpoint Record",
        "",
        (
            "**What this record is (D36-01).** This is the committed ruling record for Phase "
            "36's blocking checkpoint: the developer's ruling on the per-control criteria and "
            f"the unruled values of the Phase 36 evaluators. It holds {len(ITEM_IDS)} items, "
            f"each ruled on its own: {', '.join(CRITERION_ITEMS)}, then {', '.join(VALUE_ITEMS)}."
        ),
        "",
        (
            "**Written by an agent; every unasked or unruled field is unruled on purpose.** "
            "Every field below reading `NOT YET ASKED` or `NOT YET RULED` was left that way "
            "deliberately by the executor that wrote this skeleton. Nothing here is a developer "
            "ruling, an approval, an inference or a default. This checkpoint has not been "
            "performed until a ruling is recorded, and an unruled item is the correct, honest "
            "state of this record until then (CLAUDE.md Section Human checkpoints: \"If a "
            "checkpoint has not been performed, the correct record is that it has not been "
            "performed.\")."
        ),
        "",
        (
            "**Only the orchestrator writes a ruling field, and only verbatim.** The "
            "orchestrator, never a subagent, asks the items through its own `AskUserQuestion` "
            f"calls in the main session, in {len(ASK_CALLS)} calls of at most four items. After "
            "each answer, the orchestrator alone writes that item's question as asked, its "
            "options offered in order, and its `### Developer Ruling` body, exactly as "
            "`AskUserQuestion` returned it, with no paraphrase, normalisation or translation. "
            "A free-text answer, including a condition, is recorded as the option `Other`, with "
            "the text in the notes, and the item stays not ruled. No agent may author, infer, "
            "pre-fill, relay or record a ruling on this record's behalf."
        ),
        "",
        (
            "**Committed alone, before any tracking write.** Once ruled, this record is "
            "committed by itself, with an explicit path, before `.planning/STATE.md`, "
            "`.planning/ROADMAP.md` or `.planning/REQUIREMENTS.md` are touched and before "
            "anything downstream consumes it."
        ),
        "",
        (
            "**A partial ruling closes only what it covers.** An item the developer does not "
            f"answer stays `NOT YET ASKED` and `NOT YET RULED`. The {len(ITEM_IDS)} items are "
            "independent: a ruling on one never implies a ruling on another."
        ),
        "",
        (
            "**Not asked (D36-04).** EMS-CTRL-033, EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062 and "
            "EMS-CTRL-075 are not asked."
        ),
        "",
        (
            "**Never auto-approvable.** This checkpoint carries `gate=\"blocking\"` and is "
            "never satisfied by agent-authored text. It is never auto-approved, whatever "
            "`workflow.auto_advance`, `workflow._auto_chain_active` or "
            "`workflow.human_verify_mode` says, and not by D36-17 or the standing unattended "
            "ruling of 2026-09-17: both stop *at* this gate. An executor that reaches the "
            "checkpoint task halts and returns; it does not call `AskUserQuestion` and it does "
            "not write to this file."
        ),
        "",
        (
            "**Where the material lives.** The frozen design record is "
            f"`{DESIGN_RECORD_RELATIVE_PATH}`, sha256 `{FROZEN_DESIGN_RECORD_SHA256}`. "
            "Everything the developer reviews, and every question exactly as it will be asked, "
            f"is in `{PACKET_RELATIVE_PATH}`, referenced item by item below. This record carries "
            "no duplicate of that material; it carries only each item's question, options and "
            "ruling."
        ),
        "",
    ]


def render_checkpoint_skeleton() -> str:
    lines = _skeleton_header()
    for item in ITEM_IDS:
        lines += [
            f"## {item} {EM_DASH} {ITEM_TITLES[item]}",
            "",
            f"**Presented in:** 36-REVIEW-PACKET.md {SECTION} {item}",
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


def _heading_line(item: str) -> str:
    """The one line that is `item`'s heading: the whole line, character for character."""
    return f"## {item} {EM_DASH} {ITEM_TITLES[item]}"


def _heading_starts(lines: list[str]) -> dict[str, list[int]]:
    """Every recognised item heading, by item: the line indexes at which it occurs."""
    by_line = {_heading_line(item): item for item in ITEM_IDS}
    starts: dict[str, list[int]] = {}
    for index, line in enumerate(lines):
        item = by_line.get(line)
        if item is not None:
            starts.setdefault(item, []).append(index)
    return starts


def _heading_problem(lines: list[str], item: str) -> str | None:
    """A problem when the recognised heading of `item` occurs zero times or more than once."""
    if len(_heading_starts(lines).get(item, [])) != 1:
        return f"{item}: item heading is duplicated or missing"
    return None


def _item_blocks(lines: list[str]) -> dict[str, tuple[int, int]]:
    """Each item that has exactly one recognised heading: its block runs to the next recognised
    heading of any item (a duplicated heading ends the block before it), or to the end."""
    starts = _heading_starts(lines)
    every = sorted(index for indexes in starts.values() for index in indexes)
    blocks: dict[str, tuple[int, int]] = {}
    for item, indexes in starts.items():
        if len(indexes) != 1:
            continue
        start = indexes[0]
        blocks[item] = (start, next((i for i in every if i > start), len(lines)))
    return blocks


def _ruling_body(lines: list[str], block: tuple[int, int]) -> str | None:
    """Every line after the ruling heading to the end of the block."""
    start, end = block
    ruling_start = next((i for i in range(start, end) if _RULING_HEADING_RE.match(lines[i])), None)
    if ruling_start is None:
        return None
    return "\n".join(lines[ruling_start + 1 : end]).strip("\n")


def _body_lines(body: str) -> list[str]:
    return [line for line in body.split("\n") if line.strip()]


def _ruling_body_problem(item: str, body: str) -> str | None:
    """A problem for a ruled body (one that is not the sentinel): its first non-blank line is not
    the option line, or it is not exactly the option line, a notes line and a provenance line."""
    found = _body_lines(body)
    if not found or _OPTION_LINE_RE.match(found[0]) is None:
        return f"{item}: ruling body is neither the sentinel nor exactly one option line"
    if (
        len(found) != 3
        or not found[1].startswith(_NOTES_LABEL)
        or _PROVENANCE_LINE_RE.match(found[2]) is None
    ):
        return f"{item}: ruling body carries a line outside its three-line grammar"
    return None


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
    """Each item's verbatim selected label: the label of the ruling body's first non-blank line
    when that line is an option line, else None. A later line never changes it."""
    bodies = _item_bodies(text)
    selected: dict[str, str | None] = {}
    for item in ITEM_IDS:
        body = bodies.get(item)
        if body is None or body.strip() == NOT_YET_RULED_SENTINEL:
            selected[item] = None
            continue
        found = _body_lines(body)
        match = _OPTION_LINE_RE.match(found[0]) if found else None
        selected[item] = match.group(1) if match else None
    return selected


def free_text_notes(text: str, item: str) -> str | None:
    body = _item_bodies(text).get(item)
    if body is None or body.strip() == NOT_YET_RULED_SENTINEL:
        return None
    found = _NOTES_LINE_RE.findall(body)
    if len(found) != 1 or found[0] == "none":
        return None
    return found[0][1:-1]


def _is_ruling_line(line: str) -> bool:
    """True when the lower-cased line holds one of the three ruling labels, lower-cased, with no
    letter before its first occurrence, whatever else (space, tab, marker, BOM) precedes it."""
    lowered = line.lower()
    for label in _RULING_LINE_PREFIXES:
        at = lowered.find(label.lower())
        if at >= 0 and not any(char.isalpha() for char in lowered[:at]):
            return True
    return False


def _misplaced_ruling_problems(lines: list[str]) -> list[str]:
    """A ruling line holds an option, notes or provenance label, no letter before it. It is inside
    a ruling body when it lies after its item's ruling heading and before the item's block ends.
    Returns, in this order, one record-level problem when a ruling line lies in no item's block
    (the header, or a region after a duplicated heading), then one problem per item, in ITEM_IDS
    order, whose block holds a ruling line before its ruling heading (or holds one and has no
    ruling heading). Reads nothing as a selection."""
    blocks = _item_blocks(lines)
    outside_every_block = False
    misplaced: set[str] = set()
    for index, line in enumerate(lines):
        if not _is_ruling_line(line):
            continue
        owner = next((item for item, (s, e) in blocks.items() if s <= index < e), None)
        if owner is None:
            outside_every_block = True
            continue
        start, end = blocks[owner]
        ruling = next((i for i in range(start, end) if _RULING_HEADING_RE.match(lines[i])), None)
        if ruling is None or index < ruling:
            misplaced.add(owner)
    problems = [_HEADER_RULING_PROBLEM] if outside_every_block else []
    problems.extend(
        f"{item}: ruling line outside its ruling body" for item in ITEM_IDS if item in misplaced
    )
    return problems


def asked_item_problems(text: str) -> list[str]:
    """An asked item carries its pinned question and options; a selection is one offered label,
    or Other with non-empty notes; a ruled item carries the provenance line. Holds vacuously on
    the wholly unasked, wholly unruled skeleton. A body that is not the sentinel, a body line
    outside the three-line grammar, a duplicated or missing item heading and a ruling line
    outside its item's ruling body are each reported."""
    problems: list[str] = []
    selections = ruled_selection(text)
    bodies = _item_bodies(text)
    lines = _normalise(text).split("\n")
    for item in ITEM_IDS:
        heading_problem = _heading_problem(lines, item)
        if heading_problem is not None:
            problems.append(heading_problem)
            continue
        question = asked_question(text, item)
        asked = question is not None
        if asked:
            if question != QUESTIONS[item]:
                problems.append(f"{item}: recorded question does not match QUESTIONS")
            if offered_labels(text, item) != OFFERED_OPTIONS[item]:
                problems.append(f"{item}: recorded options do not match OFFERED_OPTIONS")
        body = bodies.get(item, "")
        if body.strip() == NOT_YET_RULED_SENTINEL:
            continue
        body_problem = _ruling_body_problem(item, body)
        if body_problem is not None:
            problems.append(body_problem)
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
    problems.extend(_misplaced_ruling_problems(lines))
    return problems


def _ruled_body(selected: str, notes: str | None) -> str:
    notes_text = "none" if notes is None else f'"{notes}"'
    return "\n".join(
        [
            f'**Option selected (verbatim):** "{selected}"',
            f"**Free-text notes (verbatim):** {notes_text}",
            (
                "**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main "
                f"session on {SYNTHETIC_PROVENANCE_DATE}; not relayed through any subagent."
            ),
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
    """NOT_PERFORMED only when every item has exactly one recognised heading and a ruling body
    equal to the sentinel, and no ruling line lies outside its item's ruling body, else
    PERFORMED."""
    bodies = _item_bodies(text)
    lines = _normalise(text).split("\n")
    unruled = all(
        _heading_problem(lines, item) is None
        and bodies.get(item, "").strip() == NOT_YET_RULED_SENTINEL
        for item in ITEM_IDS
    ) and not _misplaced_ruling_problems(lines)
    return "NOT_PERFORMED" if unruled else "PERFORMED"


def write_lf(path: Path, text: str) -> None:
    """Write `text` as LF-only UTF-8 bytes (S6)."""
    path.write_bytes(text.encode("utf-8"))
