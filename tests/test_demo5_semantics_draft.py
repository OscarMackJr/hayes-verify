"""D5SEM-01: the drafted semantics table covers the code's vocabulary, exactly once per value.

The draft is an agent draft for the Phase 75 checkpoint (Q8 ruled "Blocking checkpoint in phase 75
(Recommended)"). It is not a ruling, and this module records none.

D75-04: a row is keyed by (field, value, qualifier). The qualifier is the condition code where the
code decides the category, so UNSUPPORTED with a Gate-1 code and UNSUPPORTED with a Gate-3 code
are different rows. The open patterns (cause_code and the trailing applicability-record code) are
one row each, printed verbatim.

D75-05: the draft JSON is the source; the Markdown the developer reads is generated from it by
`render_draft_markdown` and checked byte-equal.

D75-06: `vocabulary` enumerates every required key from the imported code constants and the
schema file, schema-legal but never-emitted values included. Every key must have exactly one row,
and no row may name a value the code does not carry. A self-named evaluator constant that is
neither vocabulary nor a listed non-vocabulary name is reported.

D75-07 / Q9 ("PASS (criterion matched)" (Recommended)): control-outcome rows map to the
categories in `CATEGORIES`, where "criterion matched" stands in for the roadmap's sixth word,
which the draft never spells. D75-08: the run axis and the evidence-origin axis are separate.
D75-09 / D75-10: every contested row is a proposal in a named cluster C1-C9, and every excluded
vocabulary is listed with a reason and a source.

Reproduce with:
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
    tests/test_demo5_semantics_draft.py
"""

from __future__ import annotations

import copy
import json
import re
from collections import Counter
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Final

from hayes_verify import demo3_comparison_kinds as kinds
from hayes_verify import demo3_control_collectors as collectors
from hayes_verify import demo3_control_evaluators as evaluators
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_terminal as terminal

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / "75-disclosure-semantics-gate"
DRAFT_JSON_PATH: Final[Path] = PHASE_DIR / "75-DRAFT-semantics-table.json"
DRAFT_MD_PATH: Final[Path] = PHASE_DIR / "75-DRAFT-semantics-table.md"
SCHEMA_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "EVALUATOR_OUTPUT.schema.json"

CATEGORIES: Final[tuple[str, ...]] = (
    "unassessed",
    "unsupported",
    "unresolved",
    "blocked",
    "failed",
    "criterion matched",
    "no category",
)
NO_CATEGORY: Final[str] = "no category"
CONTESTED_CLUSTER_IDS: Final[tuple[str, ...]] = tuple(f"C{index}" for index in range(1, 10))
UNCONTESTED: Final[str] = "UNCONTESTED"
CLUSTER_IDS: Final[tuple[str, ...]] = (*CONTESTED_CLUSTER_IDS, UNCONTESTED)
DISPLAY_CLUSTERS: Final[frozenset[str]] = frozenset({"C6", "C7"})
AXES: Final[tuple[str, ...]] = (
    "control_outcome",
    "record_field",
    "run_state",
    "evidence_origin",
    "open_pattern",
)
EMISSIONS: Final[tuple[str, ...]] = (
    "emitted",
    "schema_only",
    "open_pattern",
    "derived_label",
    "absent_value",
)
SCHEMA_ONLY: Final[str] = "schema_only"
ORIGIN_LABELS: Final[tuple[str, ...]] = (
    "target-fetched",
    "synthetic fixture",
    "supplied placeholder",
    "mixed",
)
ROW_FIELDS: Final[frozenset[str]] = frozenset(
    {
        "row_id",
        "axis",
        "field",
        "value",
        "qualifier",
        "proposed_category",
        "display",
        "reason",
        "emission",
        "source",
        "cluster",
        "proposal",
    }
)
EXCLUSION_FIELDS: Final[tuple[str, ...]] = ("excl_id", "name", "reason", "source")
RECORD_KIND: Final[str] = "DEMO5_SEMANTICS_DRAFT"
DRAFT_VERSION: Final[int] = 1

# Field names of the row keys.
OUTCOME_FIELD: Final[str] = "control_result.outcome"
GAP_REASON_FIELD: Final[str] = "control_result.authority_gap_reason"
INPUT_PROBLEM_FIELD: Final[str] = "evaluator_output.input_problem"
SOURCE_FIELD: Final[str] = "evaluator_output.applicability_source"
STATE_FIELD: Final[str] = "terminal.terminal_state"
REASON_FIELD: Final[str] = "terminal.reason_code"
STOPPED_FIELD: Final[str] = "terminal.stopped_at"
CAUSE_FIELD: Final[str] = "terminal.cause_code"
ACCOUNTING_FIELD: Final[str] = "control_accounting.accounting_state"
ORIGIN_FIELD: Final[str] = "evidence_origin"
TRAILING_FIELD: Final[str] = "rationale.condition_codes.trailing_applicability_code"

# The Gate-4 codes, each paired with the outcome token the verdict map gives it, by attribute name.
GATE4_PAIRS: Final[tuple[tuple[str, str], ...]] = (
    ("PASS", "CRITERION_MATCHED"),
    ("FAIL", "FIELD_VALUE_MISMATCH"),
    ("HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"),
    ("FAIL", "ARTIFACT_NOT_OBSERVED"),
    ("STOP_OUTCOME", "COMPARISON_NOT_COMPARABLE"),
)

# Self-named evaluator constants that are not report vocabulary, each with why.
NON_VOCABULARY_EVALUATOR_NAMES: Final[dict[str, str]] = {
    "ADMITTED": "a criterion decision in CRITERION_DECISIONS, never written to a package",
    "NOT_ADMITTED": "a criterion decision in CRITERION_DECISIONS, never written to a package",
    "NOT_RULED": "a criterion decision in CRITERION_DECISIONS, never written to a package",
    "RECORDED_REASON": "the chain-position marker in CRITERION_CODES, replaced by the reason",
    "AGGREGATION": "a ruled-value id in REQUIRED_VALUE_IDS, an input, not an output",
    "LINK_MINIMUM": "a ruled-value id in REQUIRED_VALUE_IDS, an input, not an output",
    "PATTERN": "a ruled-value id in REQUIRED_VALUE_IDS, an input, not an output",
    "REVIEW_COUNT": "a ruled-value id in REQUIRED_VALUE_IDS, an input, not an output",
    "SAMPLE_SIZE": "a ruled-value id in REQUIRED_VALUE_IDS, an input, not an output",
    "TAG_PATTERN": "a ruled-value id in REQUIRED_VALUE_IDS, an input, not an output",
}

SELF_NAMED_PATTERN: Final[re.Pattern[str]] = re.compile(r"[A-Z][A-Z0-9_]{2,63}")
LINE_PIN_PATTERN: Final[re.Pattern[str]] = re.compile(r":\d")
EXCL_ID_FORMAT: Final[str] = "X{:02d}"
ROW_ID_PATTERN: Final[re.Pattern[str]] = re.compile(r"R\d{3}")

# Built from fragments, so this module's own text never trips the sweeps.
BANNED_WORD: Final[str] = "compl" + "iant"
STATUS_TEXT: Final[str] = "AGENT DRAFT -- NOT A RULING"
MARKERS: Final[tuple[str, ...]] = ("agent " + "pick", "auto-" + "approv", BANNED_WORD)

Key = tuple[str, str | None, str | None]


# ---------------------------------------------------------------------------------------------
# Pure functions
# ---------------------------------------------------------------------------------------------


def _anyof_enum(prop: dict) -> list[str]:
    """The enum values of a schema property written as anyOf(null, enum)."""
    values: list[str] = []
    for branch in prop["anyOf"]:
        values.extend(branch.get("enum", []))
        if "const" in branch:
            values.append(branch["const"])
    return values


def schema_outcomes(schema: dict) -> list[str]:
    return list(schema["$defs"]["control_outcome"]["enum"])


def schema_gap_reasons(schema: dict) -> list[str]:
    return list(schema["$defs"]["authority_gap_reason"]["enum"])


def schema_input_problems(schema: dict) -> list[str]:
    fixture = _anyof_enum(schema["$defs"]["fixture_result"]["properties"]["input_problem"])
    live = _anyof_enum(schema["$defs"]["live_result"]["properties"]["input_problem"])
    if fixture != live:
        raise AssertionError(f"input_problem enums differ: {fixture} against {live}")
    return fixture


def schema_applicability_sources(schema: dict) -> list[str]:
    prop = schema["$defs"]["fixture_result"]["properties"]["applicability_source"]
    return _anyof_enum(prop)


def gate3_codes(evaluators: Any) -> list[str]:
    """CRITERION_CODES without the chain-position marker, then the distinct recorded reasons."""
    codes = [code for code in evaluators.CRITERION_CODES if code != evaluators.RECORDED_REASON]
    reasons = list(dict.fromkeys(evaluators.RECORDED_REASONS.values()))
    return codes + reasons


def gate4_codes(evaluators: Any) -> list[str]:
    return [getattr(evaluators, code_name) for _outcome_name, code_name in GATE4_PAIRS]


def condition_codes(evaluators: Any) -> list[str]:
    """Every condition code: Gates 1-4 and the binding code."""
    return [
        *evaluators.APPLICABILITY_CODES,
        *evaluators.EVIDENCE_QUALITY_CODES,
        *gate3_codes(evaluators),
        *gate4_codes(evaluators),
        evaluators.EVALUATOR_BINDING_ABSENT,
    ]


def vocabulary_clusters(evaluators: Any, terminal: Any, lifecycle: Any, schema: dict) -> dict:
    """Every required (field, value, qualifier) key, in draft order, with its mandatory cluster."""
    code_outcomes = set(evaluators.OUTCOME_TOKENS)
    if code_outcomes != set(schema_outcomes(schema)):
        raise AssertionError(f"code outcomes {sorted(code_outcomes)} differ from the schema enum")
    stop = evaluators.STOP_OUTCOME
    gate4 = {code_name: getattr(evaluators, outcome) for outcome, code_name in GATE4_PAIRS}
    clusters: dict[Key, str] = {}

    def put(key: Key, cluster: str) -> None:
        if key in clusters:
            raise AssertionError(f"key {key} enumerated twice")
        clusters[key] = cluster

    # C1: HUMAN_REVIEW_REQUIRED against D21-04.
    presence = evaluators.PRESENCE_OBSERVED_HUMAN_REVIEW
    put((OUTCOME_FIELD, gate4["PRESENCE_OBSERVED_HUMAN_REVIEW"], presence), "C1")
    # C2: the Gate-2 evidence stops.
    for code in evaluators.EVIDENCE_QUALITY_CODES:
        put((OUTCOME_FIELD, stop, code), "C2")
    # C3: AUTHORITY_GAP, by its schema reasons.
    for reason in schema_gap_reasons(schema):
        put((OUTCOME_FIELD, evaluators.AUTHORITY_GAP, reason), "C3")
    # C4: NOT_APPLICABLE.
    put((OUTCOME_FIELD, evaluators.NOT_APPLICABLE, None), "C4")
    # C5: COMPARISON_NOT_COMPARABLE and EVALUATOR_BINDING_ABSENT.
    comparison = evaluators.COMPARISON_NOT_COMPARABLE
    put((OUTCOME_FIELD, gate4["COMPARISON_NOT_COMPARABLE"], comparison), "C5")
    put((OUTCOME_FIELD, stop, evaluators.EVALUATOR_BINDING_ABSENT), "C5")
    # C6: the run-level axis.
    final_states = (lifecycle.SEALED, lifecycle.BLOCKED, lifecycle.FAILED)
    if set(final_states) != set(lifecycle.FINAL_STATES):
        raise AssertionError(f"FINAL_STATES is {sorted(lifecycle.FINAL_STATES)}")
    for state in final_states:
        put((STATE_FIELD, state, None), "C6")
    for code, state in terminal.STATE_OF_CODE.items():
        put((REASON_FIELD, code, state), "C6")
    put((REASON_FIELD, None, lifecycle.SEALED), "C6")
    for stopped in terminal.BLOCKED_STOPPED_AT:
        put((STOPPED_FIELD, stopped, lifecycle.BLOCKED), "C6")
    for stopped in terminal.FAILED_STOPPED_AT:
        put((STOPPED_FIELD, stopped, lifecycle.FAILED), "C6")
    put((STOPPED_FIELD, None, lifecycle.SEALED), "C6")
    put((ACCOUNTING_FIELD, terminal.NOT_EVALUATED, lifecycle.BLOCKED), "C6")
    put((ACCOUNTING_FIELD, terminal.NOT_EVALUATED, lifecycle.FAILED), "C6")
    # C7: the evidence-origin axis.
    for label in ORIGIN_LABELS:
        put((ORIGIN_FIELD, label, None), "C7")
    # C8: the open patterns, printed verbatim.
    put((CAUSE_FIELD, terminal.CAUSE_CODE_PATTERN, None), "C8")
    put((TRAILING_FIELD, terminal.CONDITION_CODE_PATTERN, None), "C8")
    # C9: UNSUPPORTED split by gate.
    for code in evaluators.APPLICABILITY_CODES:
        put((OUTCOME_FIELD, stop, code), "C9")
    input_problems = schema_input_problems(schema)
    if input_problems != [evaluators.EVIDENCE_BUNDLE_MALFORMED]:
        raise AssertionError(f"input_problem enum is {input_problems}")
    for problem in input_problems:
        put((INPUT_PROBLEM_FIELD, problem, None), "C9")
    for code in gate3_codes(evaluators):
        put((OUTCOME_FIELD, stop, code), "C9")
    # UNCONTESTED.
    put((OUTCOME_FIELD, gate4["CRITERION_MATCHED"], evaluators.CRITERION_MATCHED), UNCONTESTED)
    put(
        (OUTCOME_FIELD, gate4["FIELD_VALUE_MISMATCH"], evaluators.FIELD_VALUE_MISMATCH), UNCONTESTED
    )
    put(
        (OUTCOME_FIELD, gate4["ARTIFACT_NOT_OBSERVED"], evaluators.ARTIFACT_NOT_OBSERVED),
        UNCONTESTED,
    )
    put((INPUT_PROBLEM_FIELD, None, None), UNCONTESTED)
    sources = list(evaluators.APPLICABILITY_SOURCES)
    if sources != schema_applicability_sources(schema):
        raise AssertionError(f"APPLICABILITY_SOURCES {sources} differ from the schema enum")
    for source in sources:
        put((SOURCE_FIELD, source, None), UNCONTESTED)
    put((SOURCE_FIELD, None, None), UNCONTESTED)
    put((GAP_REASON_FIELD, None, None), UNCONTESTED)
    put((ACCOUNTING_FIELD, terminal.EVALUATED, lifecycle.SEALED), UNCONTESTED)
    put((CAUSE_FIELD, None, None), UNCONTESTED)
    accounting = {key[1] for key in clusters if key[0] == ACCOUNTING_FIELD}
    if accounting != set(terminal.ACCOUNTING_STATES):
        raise AssertionError(f"ACCOUNTING_STATES is {terminal.ACCOUNTING_STATES}")
    return clusters


def vocabulary(evaluators: Any, terminal: Any, lifecycle: Any, schema: dict) -> set[Key]:
    """Every required (field, value, qualifier) key, from the passed objects only."""
    return set(vocabulary_clusters(evaluators, terminal, lifecycle, schema))


def self_named_constants(evaluators: Any) -> dict[str, str]:
    """Module-level str attributes whose name equals their value and matches the code pattern."""
    return {
        name: value
        for name, value in vars(evaluators).items()
        if isinstance(value, str) and name == value and SELF_NAMED_PATTERN.fullmatch(name)
    }


def self_named_problems(evaluators: Any, required: set[Key]) -> list[str]:
    covered = {part for key in required for part in key[1:] if part is not None}
    return [
        f"self-named constant {name} is neither vocabulary nor a listed non-vocabulary name"
        for name in sorted(self_named_constants(evaluators))
        if name not in covered and name not in NON_VOCABULARY_EVALUATOR_NAMES
    ]


def row_key(row: dict) -> Key:
    return (row["field"], row["value"], row["qualifier"])


def _is_text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _row_problems(row: dict, label: str, mandatory: dict) -> list[str]:
    problems: list[str] = []
    if set(row) != ROW_FIELDS:
        return [f"row fields: {label} has {sorted(row)}"]
    key = row_key(row)
    cluster = row["cluster"]
    if not (isinstance(row["row_id"], str) and ROW_ID_PATTERN.fullmatch(row["row_id"])):
        problems.append(f"row id: {label}")
    if row["proposed_category"] not in CATEGORIES:
        problems.append(f"unknown category: {label} {row['proposed_category']!r}")
    if row["axis"] not in AXES:
        problems.append(f"unknown axis: {label} {row['axis']!r}")
    if row["emission"] not in EMISSIONS:
        problems.append(f"unknown emission: {label} {row['emission']!r}")
    if cluster not in CLUSTER_IDS:
        problems.append(f"unknown cluster: {label} {cluster!r}")
    if not _is_text(row["reason"]):
        problems.append(f"empty reason: {label}")
    if not _is_text(row["source"]):
        problems.append(f"empty source: {label}")
    elif LINE_PIN_PATTERN.search(row["source"]):
        problems.append(f"line pin in source: {label}")
    if not isinstance(row["proposal"], bool):
        problems.append(f"proposal not boolean: {label}")
    elif row["proposal"] and cluster == UNCONTESTED:
        problems.append(f"proposal in UNCONTESTED: {label}")
    elif not row["proposal"] and cluster in CONTESTED_CLUSTER_IDS:
        problems.append(f"non-proposal in a contested cluster: {label}")
    if key in mandatory and mandatory[key] != cluster:
        problems.append(f"mandatory cluster: {label} is in {cluster}, must be {mandatory[key]}")
    gap_reason = row["field"] == OUTCOME_FIELD and row["value"] == evaluators.AUTHORITY_GAP
    schema_only_value = row["value"] in (evaluators.AUTHORITY_GAP, evaluators.NOT_APPLICABLE)
    if (schema_only_value or gap_reason) and row["emission"] != SCHEMA_ONLY:
        problems.append(f"schema_only: {label} is {row['emission']!r}")
    if cluster in DISPLAY_CLUSTERS:
        if not _is_text(row["display"]):
            problems.append(f"no display: {label}")
        not_evaluated = row["field"] == ACCOUNTING_FIELD and row["value"] == terminal.NOT_EVALUATED
        if row["proposed_category"] != NO_CATEGORY and not not_evaluated:
            problems.append(f"axis row with a control category: {label}")
    elif row["display"] is not None and not _is_text(row["display"]):
        problems.append(f"display neither text nor null: {label}")
    return problems


def _exclusion_problems(exclusions: object) -> list[str]:
    if not isinstance(exclusions, list) or not exclusions:
        return ["exclusion list: absent or empty"]
    problems: list[str] = []
    for index, entry in enumerate(exclusions, start=1):
        expected = EXCL_ID_FORMAT.format(index)
        if not isinstance(entry, dict) or tuple(entry) != EXCLUSION_FIELDS:
            problems.append(f"exclusion fields: entry {index}")
            continue
        if entry["excl_id"] != expected:
            problems.append(f"exclusion id: entry {index} is {entry['excl_id']!r}, not {expected}")
        for field in EXCLUSION_FIELDS[1:]:
            if not _is_text(entry[field]):
                problems.append(f"exclusion empty {field}: {expected}")
    return problems


def draft_problems(draft: dict, required: set[Key]) -> list[str]:
    """One named problem for each way the draft fails D75-04..D75-10."""
    problems: list[str] = []
    if draft.get("record_kind") != RECORD_KIND:
        problems.append("record_kind")
    if draft.get("draft_version") != DRAFT_VERSION:
        problems.append("draft_version")
    if draft.get("status") != STATUS_TEXT:
        problems.append("status")
    if tuple(draft.get("categories", ())) != CATEGORIES:
        problems.append("categories")
    cluster_ids = tuple(entry.get("id") for entry in draft.get("clusters", ()))
    if cluster_ids != CLUSTER_IDS:
        problems.append(f"clusters: {cluster_ids}")
    for entry in draft.get("clusters", ()):
        for field in ("title", "research_item", "decisions"):
            if not _is_text(entry.get(field)):
                problems.append(f"cluster empty {field}: {entry.get('id')}")
    rows = draft.get("rows", [])
    keys = [row_key(row) for row in rows]
    counts = Counter(keys)
    for key in sorted(required - set(counts), key=repr):
        problems.append(f"missing: {key}")
    for key in sorted(set(counts) - required, key=repr):
        problems.append(f"phantom: {key}")
    for key, count in sorted(counts.items(), key=repr):
        if count > 1:
            problems.append(f"duplicate: {key} x{count}")
    row_ids = [row.get("row_id") for row in rows]
    if row_ids != [f"R{index:03d}" for index in range(1, len(rows) + 1)]:
        problems.append("row ids: not R001.. in order")
    for row in rows:
        problems.extend(
            _row_problems(row, f"{row.get('row_id')} {row_key(row)}", MANDATORY_CLUSTER)
        )
    used = {row.get("cluster") for row in rows}
    for cluster in CONTESTED_CLUSTER_IDS:
        if cluster not in used:
            problems.append(f"empty cluster: {cluster}")
    problems.extend(_exclusion_problems(draft.get("excluded_vocabularies")))
    text = json.dumps(draft, ensure_ascii=False).lower()
    for marker in MARKERS:
        if marker in text:
            problems.append(f"marker: {marker!r} in the draft")
    return problems


def _cell(value: object) -> str:
    if value is None:
        return "null"
    return str(value).replace("|", "\\|").replace("<", "\\<")


def _code_cell(value: object) -> str:
    if value is None:
        return "null"
    return "`" + str(value).replace("|", "\\|") + "`"


def render_draft_markdown(draft: dict) -> str:
    """The Markdown the developer reads at the checkpoint, generated from the JSON (D75-05)."""
    lines = [
        "# DEMO-5 semantics table -- draft for the Phase 75 checkpoint",
        "",
        f"**Status:** {draft['status']}",
        "",
        f"**Draft version:** {draft['draft_version']}",
        "",
        "**Categories:** " + ", ".join(f"`{category}`" for category in draft["categories"]),
        "",
        "Generated from `75-DRAFT-semantics-table.json` by `render_draft_markdown` in",
        "`tests/test_demo5_semantics_draft.py`. The JSON is the source; do not edit this file.",
    ]
    clusters = {entry["id"]: entry for entry in draft["clusters"]}
    header = (
        "| Row | Field | Value | Qualifier | Proposed category | Display | Emission | Reason "
        "| Source |"
    )
    for cluster_id in CLUSTER_IDS:
        entry = clusters[cluster_id]
        proposal = (
            "yes, asked at the checkpoint"
            if cluster_id in CONTESTED_CLUSTER_IDS
            else "no, asked together as adopt-as-drafted"
        )
        lines += [
            "",
            f"## {cluster_id}. {_cell(entry['title'])}",
            "",
            f"- Research item: {_cell(entry['research_item'])}",
            f"- Decisions: {_cell(entry['decisions'])}",
            f"- Proposal: {proposal}",
            "",
            header,
            "|---|---|---|---|---|---|---|---|---|",
        ]
        for row in draft["rows"]:
            if row["cluster"] != cluster_id:
                continue
            cells = [
                row["row_id"],
                _code_cell(row["field"]),
                _code_cell(row["value"]),
                _code_cell(row["qualifier"]),
                _cell(row["proposed_category"]),
                _cell(row["display"]),
                _cell(row["emission"]),
                _cell(row["reason"]),
                _cell(row["source"]),
            ]
            lines.append("| " + " | ".join(cells) + " |")
    lines += [
        "",
        "## EXCL -- excluded vocabularies",
        "",
        "| Id | Name | Reason | Source |",
        "|---|---|---|---|",
    ]
    for entry in draft["excluded_vocabularies"]:
        cells = [_cell(entry[field]) for field in EXCLUSION_FIELDS]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def markdown_problems(markdown: bytes, draft: dict) -> list[str]:
    rendered = render_draft_markdown(draft).encode("utf-8")
    return [] if markdown == rendered else ["markdown differs from the rendering of the JSON"]


def load_draft() -> dict:
    return json.loads(DRAFT_JSON_PATH.read_text(encoding="utf-8"))


SCHEMA: Final[dict] = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
MANDATORY_CLUSTER: Final[dict] = vocabulary_clusters(evaluators, terminal, lifecycle, SCHEMA)
REQUIRED: Final[set[Key]] = set(MANDATORY_CLUSTER)


# ---------------------------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------------------------


def test_the_code_and_schema_outcome_tokens_agree() -> None:
    assert len(evaluators.OUTCOME_TOKENS) == 6
    assert len(set(evaluators.OUTCOME_TOKENS)) == 6
    assert set(evaluators.OUTCOME_TOKENS) == set(schema_outcomes(SCHEMA))
    assert len(schema_outcomes(SCHEMA)) == 6
    assert evaluators.STOP_OUTCOME == "UNSUPPORTED"


def test_the_vocabulary_has_the_pre_registered_sizes() -> None:
    assert len(evaluators.APPLICABILITY_CODES) == 4
    assert len(evaluators.EVIDENCE_QUALITY_CODES) == 6
    assert "EVIDENCE_UNSUPPORTED" in evaluators.EVIDENCE_QUALITY_CODES
    assert evaluators.RECORDED_REASON in evaluators.CRITERION_CODES
    criterion = [c for c in evaluators.CRITERION_CODES if c != evaluators.RECORDED_REASON]
    assert len(criterion) == 6
    assert len(set(evaluators.RECORDED_REASONS.values())) == 4
    gate4 = gate4_codes(evaluators)
    assert len(gate4) == 5
    assert all(getattr(evaluators, code) == code for code in gate4)
    assert evaluators.EVALUATOR_BINDING_ABSENT == "EVALUATOR_BINDING_ABSENT"
    codes = condition_codes(evaluators)
    assert len(codes) == 26
    assert len(set(codes)) == 26
    named = self_named_constants(evaluators)
    assert len(named) == 44
    covered = {part for key in REQUIRED for part in key[1:] if part is not None}
    assert set(named) - covered == set(NON_VOCABULARY_EVALUATOR_NAMES)
    assert len(NON_VOCABULARY_EVALUATOR_NAMES) == 10
    assert set(codes) <= set(named)
    assert "STOP_OUTCOME" not in named
    assert len(schema_gap_reasons(SCHEMA)) == 3
    assert schema_input_problems(SCHEMA) == [evaluators.EVIDENCE_BUNDLE_MALFORMED]
    assert len(terminal.STATE_OF_CODE) == 11
    states = Counter(terminal.STATE_OF_CODE.values())
    assert states == Counter({lifecycle.BLOCKED: 6, lifecycle.FAILED: 5})
    assert len(terminal.BLOCKED_STOPPED_AT) == 3
    assert len(terminal.FAILED_STOPPED_AT) == 3
    assert len(terminal.ACCOUNTING_STATES) == 2
    assert isinstance(terminal.CAUSE_CODE_PATTERN, str)
    assert isinstance(terminal.CONDITION_CODE_PATTERN, str)
    assert len(lifecycle.FINAL_STATES) == 3
    assert len(evaluators.APPLICABILITY_SOURCES) == 2
    accounting = [key for key in REQUIRED if key[0] == ACCOUNTING_FIELD]
    assert len(accounting) == 3


def test_every_self_named_evaluator_constant_is_vocabulary_or_excluded() -> None:
    assert self_named_problems(evaluators, REQUIRED) == []


def test_every_vocabulary_value_has_exactly_one_draft_row() -> None:
    counts = Counter(row_key(row) for row in load_draft()["rows"])
    wrong = {key: counts.get(key, 0) for key in REQUIRED if counts.get(key, 0) != 1}
    assert wrong == {}


def test_no_draft_row_names_a_value_absent_from_the_code() -> None:
    keys = {row_key(row) for row in load_draft()["rows"]}
    assert keys - REQUIRED == set()


def test_every_draft_row_is_well_formed() -> None:
    assert draft_problems(load_draft(), REQUIRED) == []


def test_the_markdown_rendering_equals_the_json() -> None:
    assert DRAFT_MD_PATH.read_bytes() == render_draft_markdown(load_draft()).encode("utf-8")


def test_the_draft_never_spells_the_banned_word() -> None:
    for path in (DRAFT_JSON_PATH, DRAFT_MD_PATH):
        assert BANNED_WORD not in path.read_text(encoding="utf-8").lower(), path.name


def _first(rows: list[dict], predicate: Any) -> dict:
    return next(row for row in rows if predicate(row))


def _planted(base: dict, plant: Any) -> list[str]:
    draft = copy.deepcopy(base)
    plant(draft)
    return draft_problems(draft, REQUIRED)


def _has(problems: list[str], prefix: str) -> bool:
    return any(problem.startswith(prefix) for problem in problems)


def test_the_draft_completeness_check_is_load_bearing() -> None:
    base = load_draft()
    assert draft_problems(base, REQUIRED) == []
    stop = evaluators.STOP_OUTCOME

    def delete_row(draft: dict) -> None:
        del draft["rows"][0]

    def add_phantom(draft: dict) -> None:
        row = copy.deepcopy(draft["rows"][0])
        row.update(value=stop, qualifier="NOT_A_CODE")
        draft["rows"].append(row)

    def duplicate_row(draft: dict) -> None:
        draft["rows"].append(copy.deepcopy(draft["rows"][1]))

    def unknown_category(draft: dict) -> None:
        draft["rows"][0]["proposed_category"] = "accepted"

    def proposal_to_uncontested(draft: dict) -> None:
        _first(draft["rows"], lambda row: row["proposal"])["cluster"] = UNCONTESTED

    def c2_to_c5(draft: dict) -> None:
        _first(draft["rows"], lambda row: row["cluster"] == "C2")["cluster"] = "C5"

    def gap_emitted(draft: dict) -> None:
        row = _first(draft["rows"], lambda row: row["value"] == evaluators.AUTHORITY_GAP)
        row["emission"] = "emitted"

    def empty_reason(draft: dict) -> None:
        draft["rows"][0]["reason"] = " "

    def c6_no_display(draft: dict) -> None:
        _first(draft["rows"], lambda row: row["cluster"] == "C6")["display"] = None

    def exclusion_no_reason(draft: dict) -> None:
        draft["excluded_vocabularies"][0]["reason"] = ""

    def banned_in_reason(draft: dict) -> None:
        draft["rows"][0]["reason"] += " " + BANNED_WORD.capitalize()

    def marker_in_exclusion(draft: dict) -> None:
        draft["excluded_vocabularies"][0]["reason"] += " " + MARKERS[0].capitalize()

    plants = (
        (delete_row, "missing: "),
        (add_phantom, "phantom: "),
        (duplicate_row, "duplicate: "),
        (unknown_category, "unknown category: "),
        (proposal_to_uncontested, "proposal in UNCONTESTED: "),
        (c2_to_c5, "mandatory cluster: "),
        (gap_emitted, "schema_only: "),
        (empty_reason, "empty reason: "),
        (c6_no_display, "no display: "),
        (exclusion_no_reason, "exclusion empty reason: "),
        (banned_in_reason, f"marker: {BANNED_WORD!r}"),
        (marker_in_exclusion, f"marker: {MARKERS[0]!r}"),
    )
    for plant, prefix in plants:
        problems = _planted(base, plant)
        assert _has(problems, prefix), (plant.__name__, problems)


def test_the_vocabulary_enumeration_is_load_bearing() -> None:
    draft = load_draft()
    codes = evaluators.EVIDENCE_QUALITY_CODES
    removed = SimpleNamespace(**vars(evaluators))
    removed.EVIDENCE_QUALITY_CODES = codes[1:]
    fewer = vocabulary(removed, terminal, lifecycle, SCHEMA)
    assert f"phantom: {(OUTCOME_FIELD, evaluators.STOP_OUTCOME, codes[0])}" in draft_problems(
        draft, fewer
    )
    added = SimpleNamespace(**vars(evaluators))
    added.EVIDENCE_QUALITY_CODES = (*codes, "EVIDENCE_NEW_CODE")
    more = vocabulary(added, terminal, lifecycle, SCHEMA)
    missing = f"missing: {(OUTCOME_FIELD, evaluators.STOP_OUTCOME, 'EVIDENCE_NEW_CODE')}"
    assert missing in draft_problems(draft, more)
    extra = SimpleNamespace(**vars(evaluators))
    extra.NEW_STOP_CODE = "NEW_STOP_CODE"
    problems = self_named_problems(extra, REQUIRED)
    assert len(problems) == 1
    assert "NEW_STOP_CODE" in problems[0]


def test_the_markdown_check_is_load_bearing() -> None:
    draft = load_draft()
    committed = DRAFT_MD_PATH.read_bytes()
    assert render_draft_markdown(draft) == render_draft_markdown(copy.deepcopy(draft))
    assert markdown_problems(committed, draft) == []
    altered = committed.replace(b"| R001 |", b"| R001 (edited) |", 1)
    assert altered != committed
    assert markdown_problems(altered, draft) != []
    changed = copy.deepcopy(draft)
    changed["rows"][0]["reason"] += " (changed)"
    assert markdown_problems(committed, changed) != []


# ---------------------------------------------------------------------------------------------
# Phase 76 plan 01: the Phase 75 review debt (75-REVIEW.md WR-05, IN-07, IN-09)
# ---------------------------------------------------------------------------------------------


def derived_gate4_pairs(outcome_for_verdict: Any = None) -> set[tuple[str, str]]:
    """WR-05: the Gate-4 (outcome, code) pairs, by calling the verdict map over every verdict and
    one presence-only and one ordinary control (the first of each, sorted)."""
    verdict_map = outcome_for_verdict or evaluators._outcome_for_verdict
    controls = sorted(collectors.CONTROL_SLOTS)
    presence = next(control for control in controls if evaluators._is_presence_only(control))
    ordinary = next(control for control in controls if not evaluators._is_presence_only(control))
    verdicts = (kinds.MATCH, kinds.MISMATCH, kinds.NOT_COMPARABLE)
    return {
        verdict_map(verdict, control) for verdict in verdicts for control in (presence, ordinary)
    }


AXIS_OF_FIELD: Final[dict[str, str]] = {
    OUTCOME_FIELD: "control_outcome",
    GAP_REASON_FIELD: "record_field",
    STATE_FIELD: "run_state",
    REASON_FIELD: "run_state",
    STOPPED_FIELD: "run_state",
    TRAILING_FIELD: "open_pattern",
    ORIGIN_FIELD: "evidence_origin",
}
AXIS_OF_PREFIX: Final[dict[str, str]] = {
    "evaluator_output.": "record_field",
    "control_accounting.": "run_state",
}
OPEN_PATTERN_CLUSTER: Final[str] = "C8"


def _expected_axis(row: dict) -> str | None:
    field = row["field"]
    if field == CAUSE_FIELD:
        return "open_pattern" if row["cluster"] == OPEN_PATTERN_CLUSTER else "run_state"
    if field in AXIS_OF_FIELD:
        return AXIS_OF_FIELD[field]
    for prefix, axis in AXIS_OF_PREFIX.items():
        if field.startswith(prefix):
            return axis
    return None


def _expected_outcome_emission(value: object) -> str | None:
    emitted = (
        evaluators.PASS,
        evaluators.FAIL,
        evaluators.HUMAN_REVIEW_REQUIRED,
        evaluators.STOP_OUTCOME,
    )
    if value in emitted:
        return "emitted"
    if value in (evaluators.AUTHORITY_GAP, evaluators.NOT_APPLICABLE):
        return SCHEMA_ONLY
    return None


def axis_emission_problems(draft: dict) -> list[str]:
    """IN-07: each row's axis follows its field, and its emission follows its outcome value or
    its open-pattern cluster."""
    problems: list[str] = []
    for row in draft["rows"]:
        row_id = row["row_id"]
        axis = _expected_axis(row)
        if axis is None:
            problems.append(f"axis: {row_id} field {row['field']!r} has no expected axis")
        elif row["axis"] != axis:
            problems.append(f"axis: {row_id} is {row['axis']!r}, its field gives {axis!r}")
        if row["cluster"] == OPEN_PATTERN_CLUSTER:
            emission = "open_pattern"
        elif row["field"] == OUTCOME_FIELD:
            emission = _expected_outcome_emission(row["value"])
            if emission is None:
                problems.append(f"emission: {row_id} outcome {row['value']!r} is unknown")
                continue
        else:
            continue
        if row["emission"] != emission:
            problems.append(f"emission: {row_id} is {row['emission']!r}, expected {emission!r}")
    return problems


def cell_problems(draft: dict) -> list[str]:
    """IN-09: no string value of a row or an exclusion holds a newline or a backtick."""
    problems: list[str] = []
    items = [(row["row_id"], row) for row in draft["rows"]]
    items += [(entry["excl_id"], entry) for entry in draft["excluded_vocabularies"]]
    for item_id, item in items:
        for key, value in item.items():
            if isinstance(value, str) and ("\n" in value or "`" in value):
                problems.append(f"cell: {item_id} {key} holds a newline or a backtick")
    return problems


def _retyped_gate4_pairs() -> set[tuple[str, str]]:
    return {
        (getattr(evaluators, outcome), getattr(evaluators, code)) for outcome, code in GATE4_PAIRS
    }


def test_the_gate4_pairs_equal_the_verdict_map() -> None:
    retyped = _retyped_gate4_pairs()
    assert len(retyped) == len(GATE4_PAIRS) == 5
    assert derived_gate4_pairs() == retyped

    def changed_map(verdict: object, control_id: object) -> tuple[str, str]:
        outcome, code = evaluators._outcome_for_verdict(verdict, control_id)
        if code == evaluators.ARTIFACT_NOT_OBSERVED:
            return (evaluators.HUMAN_REVIEW_REQUIRED, code)
        return (outcome, code)

    assert derived_gate4_pairs(changed_map) != retyped


def _row(draft: dict, row_id: str) -> dict:
    return _first(draft["rows"], lambda row: row["row_id"] == row_id)


def test_each_row_axis_and_emission_follow_its_field() -> None:
    base = load_draft()
    assert axis_emission_problems(base) == []

    def terminal_as_outcome(draft: dict) -> None:
        row = _first(draft["rows"], lambda row: row["field"] == STATE_FIELD)
        row["axis"] = "control_outcome"

    def pass_as_schema_only(draft: dict) -> None:
        row = _first(draft["rows"], lambda row: row["value"] == evaluators.PASS)
        row["emission"] = SCHEMA_ONLY

    for plant, prefix in ((terminal_as_outcome, "axis: "), (pass_as_schema_only, "emission: ")):
        draft = copy.deepcopy(base)
        plant(draft)
        assert draft_problems(draft, REQUIRED) == [], plant.__name__
        problems = axis_emission_problems(draft)
        assert len(problems) == 1 and problems[0].startswith(prefix), (plant.__name__, problems)


def test_no_draft_cell_breaks_the_markdown_table() -> None:
    base = load_draft()
    assert cell_problems(base) == []

    def newline_in_reason(draft: dict) -> None:
        draft["rows"][0]["reason"] += "\nsecond line"

    def backtick_in_value(draft: dict) -> None:
        draft["rows"][0]["value"] += "`"

    for plant, field in ((newline_in_reason, "reason"), (backtick_in_value, "value")):
        draft = copy.deepcopy(base)
        plant(draft)
        problems = cell_problems(draft)
        assert len(problems) == 1 and f" {field} " in problems[0], (plant.__name__, problems)
