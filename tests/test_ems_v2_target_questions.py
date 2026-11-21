"""EFACT-02 text half and SC3 (plan 60-01): the Phase 60 checkpoint questions, from the v2 copy.

It generates the eight checkpoint questions from the vendored EMS 2.0.3 authority copy, renders the
question sheet and the D60-01 finding record, and checks the copy by rules S1-S8. It rules on
nothing and asks nothing: every quoted string and every effect is copied or derived from the copy
by code, never written from memory.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q tests/test_ems_v2_target_questions.py
Writers (from the repository root):
    ./.venv/Scripts/python.exe -B -c "import sys; sys.path.insert(0, 'tests'); \
import test_ems_v2_target_questions as m; m.write_question_sheet(); m.write_finding()"
"""

from __future__ import annotations

import copy
import json
import os
import re
from collections.abc import Callable
from pathlib import Path
from typing import Final

import pytest

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
COPY_PATH: Final[Path] = REPO_ROOT / "docs/ems_v2/ems_v2_applicability_authority_2_0_3.json"
PHASE_DIR: Final[str] = (
    ".planning/phases/60-target-classification-schema-riskmvp-eight-fact-record"
)
SHEET_PATH: Final[Path] = REPO_ROOT / (PHASE_DIR + "/60-QUESTION-SHEET.md")
FINDING_PATH: Final[Path] = REPO_ROOT / (PHASE_DIR + "/60-FINDING-UNDEFINED-FACTS.md")

FACTS: Final[tuple[str, ...]] = (
    "production",
    "internet_exposed",
    "contains_customer_data",
    "ai_enabled",
    "owner",
    "tier",
    "service_criticality",
    "data_classification",
)
STATES: Final[tuple[str, ...]] = ("KNOWN_TRUE", "KNOWN_FALSE", "UNKNOWN")
UNDEFINED: Final[tuple[str, ...]] = ("owner", "tier", "service_criticality", "data_classification")
QUESTION_TARGET: Final[str] = (
    "https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7"
)
NO_RULE_EFFECT: Final[str] = (
    "v2 resolution table: no control's result changes, as no published v2 rule names this fact."
)
NO_RULE_SUMMARY: Final[str] = (
    "No published v2 rule names this fact, so in the v2 resolution table no control's result "
    "changes with its state."
)
TREATMENT_TEMPLATE: Final[str] = (
    "Each of the {n} v2 controls states (verbatim) `classification_prerequisites`: "
    "{prerequisites} and `classification_unknown_treatment`: `{treatment}`; the options are "
    "derived from the v2 resolution table only."
)
PER_CONTROL_NOTE: Final[str] = (
    "Each of the eight questions in `60-QUESTION-SHEET.md` quotes both fields. Each option "
    "states only what the v2 resolution table assigns. No agent states how v2 combines the "
    "resolution table with `classification_unknown_treatment` (plan 60-09, WR60-02)."
)
WHAT_IT_STATES: Final[str] = (
    "v2 gives `owner`, `tier`, `service_criticality` and `data_classification` the three "
    "states but no meaning."
)
UNDEFINED_TOKEN_COUNT: Final[int] = 82
UNKNOWN_TREATMENT: Final[str] = "APPLICABILITY_UNRESOLVED"
NAMED_FIELD: Final[str] = "NAMED_FIELD"

SHEET_TITLE: Final[str] = "# Phase 60 -- EFACT-02 question sheet (generated; rules on nothing)"
SHEET_PARAGRAPH: Final[str] = (
    "Written by `render_question_sheet` in `tests/test_ems_v2_target_questions.py` from "
    "`docs/ems_v2/ems_v2_applicability_authority_2_0_3.json`. The orchestrator passes each "
    "section's strings to AskUserQuestion unchanged: one call per fact, multiSelect false, "
    "exactly these three options in this order, none marked as recommended. A free-text "
    "answer is recorded as a finding and sets no state (D60-05)."
)
FINDING_TITLE: Final[str] = (
    "# Phase 60 -- D60-01 finding: four classification facts v2 does not define"
)
FINDING_INTRO: Final[str] = (
    "Written by `render_finding` in `tests/test_ems_v2_target_questions.py` from "
    "`docs/ems_v2/ems_v2_applicability_authority_2_0_3.json` (plan 60-01). It rules on nothing."
)
FINDING_RULING: Final[str] = (
    "The developer selected \"Finding, then ask state (Recommended)\" for D60-01 "
    "(`60-CONTEXT.md`). Each of the four facts' questions in `60-QUESTION-SHEET.md` repeats that "
    "v2 defines no meaning for it. The developer's state for each is recorded in "
    "`60-EFACT02-RULING.md`. No agent supplies, paraphrases or proposes a meaning."
)

Doc = dict[str, object]
CopyRule = Callable[[Doc, bytes], list[str]]


def load_copy() -> tuple[Doc, bytes]:
    """The copy parsed with json, and its raw bytes."""
    raw = COPY_PATH.read_bytes()
    return json.loads(raw.decode("utf-8")), raw


def _sem(doc: Doc) -> dict[str, object]:
    sem = doc["not_applicable_semantics"]
    assert isinstance(sem, dict)
    return sem


def _controls(doc: Doc) -> list[dict[str, object]]:
    controls = doc["controls"]
    assert isinstance(controls, list)
    return controls


def resolution_result(doc: Doc, condition: str, decision_state: str) -> str:
    """The `result` of the single resolution row with that condition and decision state."""
    rows = [
        row
        for row in _sem(doc)["resolution"]  # type: ignore[attr-defined]
        if row["condition"] == condition and row["decision_state"] == decision_state
    ]
    if len(rows) != 1:
        raise ValueError(f"{len(rows)} resolution rows for {condition} / {decision_state}")
    return str(rows[0]["result"])


def rules_naming(doc: Doc, fact: str) -> list[tuple[str, str, str]]:
    """(control id, control name, condition state) of each published rule naming `fact`."""
    sem = _sem(doc)
    found: list[tuple[str, str, str]] = []
    for control in _controls(doc):
        rule = control["not_applicable_rule"]
        if control["not_applicable_decision_state"] != "RULE_PUBLISHED" or rule is None:
            continue
        assert isinstance(rule, dict)
        conditions = rule["conditions"]
        if fact not in [condition["field"] for condition in conditions]:
            continue
        if len(conditions) != 1:
            raise ValueError(f"{control['control_id']}: a rule with {len(conditions)} conditions")
        if rule["combination"] != sem["condition_combination"]:
            raise ValueError(f"{control['control_id']}: an unexpected combination")
        state = str(conditions[0]["state"])
        if state not in sem["condition_states"]:  # type: ignore[operator]
            raise ValueError(f"{control['control_id']}: condition state {state}")
        found.append((str(control["control_id"]), str(control["control_name"]), state))
    return found


def definition_text(doc: Doc, fact: str) -> str:
    """The v2 definition of `fact` quoted verbatim, or the statement that v2 defines none."""
    sem = _sem(doc)
    definitions = sem["field_definitions"]
    unusable = sem["fields_not_usable_in_rules"]
    assert isinstance(definitions, dict) and isinstance(unusable, list)
    if fact in definitions and fact not in unusable:
        return f'v2 definition (field_definitions, verbatim): "{definitions[fact]}"'
    if fact in unusable and fact not in definitions:
        return (
            "v2 defines no meaning for this field (it has no entry in field_definitions). "
            "v2 states (fields_not_usable_in_rules_statement, verbatim): "
            f'"{sem["fields_not_usable_in_rules_statement"]}"'
        )
    raise ValueError(f"{fact}: neither defined nor undefined in the copy, or both")


def effect_text(doc: Doc, fact: str, state: str) -> str:
    """What the v2 resolution table does with `state` for `fact`, or NO_RULE_EFFECT."""
    if state not in STATES:
        raise ValueError(f"not a state: {state}")
    rules = rules_naming(doc, fact)
    if not rules:
        return NO_RULE_EFFECT
    parts: list[str] = []
    for control_id, control_name, rule_state in rules:
        if state == "UNKNOWN":
            condition = "ANY_NAMED_FIELD_UNKNOWN"
        elif state == rule_state:
            condition = "ALL_NAMED_FIELDS_KNOWN_AND_ALL_CONDITIONS_MET"
        else:
            condition = "ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET"
        result = resolution_result(doc, condition, "RULE_PUBLISHED")
        parts.append(f"{control_id} {control_name} becomes {result}")
    return "v2 resolution table: " + "; ".join(parts) + "."


def per_control_fields(doc: Doc) -> tuple[int, list[str], str]:
    """(control count, the one prerequisites list, the one unknown-treatment value)."""
    controls = _controls(doc)
    lists = {json.dumps(control["classification_prerequisites"]) for control in controls}
    values = {json.dumps(control["classification_unknown_treatment"]) for control in controls}
    if len(controls) == 0 or len(lists) != 1 or len(values) != 1:
        raise ValueError("the controls do not all state the same per-control fields")
    prerequisites = controls[0]["classification_prerequisites"]
    treatment = controls[0]["classification_unknown_treatment"]
    assert isinstance(prerequisites, list) and isinstance(treatment, str)
    return len(controls), [str(name) for name in prerequisites], treatment


def treatment_text(doc: Doc, fact: str) -> str:
    """The per-control fields quoted from the copy; ValueError if `fact` is not a prerequisite."""
    count, prerequisites, treatment = per_control_fields(doc)
    if fact not in prerequisites:
        raise ValueError(f"{fact} is not in classification_prerequisites")
    return TREATMENT_TEMPLATE.format(
        n=count,
        prerequisites=", ".join(f"`{name}`" for name in prerequisites),
        treatment=treatment,
    )


def question_for(doc: Doc, fact: str) -> dict[str, object]:
    """The AskUserQuestion parameters for one fact."""
    number = FACTS.index(fact) + 1
    rules = rules_naming(doc, fact)
    if rules:
        names = ", ".join(f"{control_id} {control_name}" for control_id, control_name, _ in rules)
        summary = (
            f"Published v2 rules that name this fact: {names}. "
            "Each option gives the result the v2 resolution table assigns."
        )
    else:
        summary = NO_RULE_SUMMARY
    question = (
        f"`{fact}` for RiskMVP ({QUESTION_TARGET}). {definition_text(doc, fact)} {summary} "
        f"{treatment_text(doc, fact)} Which state is this fact for RiskMVP?"
    )
    return {
        "header": f"Fact {number} of 8",
        "question": question,
        "multiSelect": False,
        "options": [
            {"label": state, "description": effect_text(doc, fact, state)} for state in STATES
        ],
    }


def render_question_sheet(doc: Doc) -> bytes:
    """The committed question sheet: one section per fact, LF, one trailing newline."""
    lines = [SHEET_TITLE, "", SHEET_PARAGRAPH]
    for number, fact in enumerate(FACTS, start=1):
        question = question_for(doc, fact)
        lines += ["", f"## F60-0{number} -- {fact}", ""]
        lines += [f"- header: {question['header']}", f"- question: {question['question']}"]
        lines.append("- multiSelect: false")
        options = question["options"]
        assert isinstance(options, list)
        for index, option in enumerate(options, start=1):
            lines.append(f"- option {index} label: {option['label']}")
            lines.append(f"- option {index} description: {option['description']}")
    return ("\n".join(lines) + "\n").encode("utf-8")


SECTION_LINE: Final[re.Pattern[str]] = re.compile(r"## F60-0([1-8]) -- ([a-z_]+)")
OPTION_LINE: Final[re.Pattern[str]] = re.compile(r"- option ([123]) (label|description): (.+)")


def parse_question_sheet(text: str) -> dict[str, dict[str, object]]:
    """The inverse of `render_question_sheet`; ValueError on any line of another form."""
    lines = text.split("\n")
    if lines[-1] != "":
        raise ValueError("no trailing newline")
    lines = lines[:-1]
    if lines[:3] != [SHEET_TITLE, "", SHEET_PARAGRAPH]:
        raise ValueError("the sheet head is not the generated head")
    result: dict[str, dict[str, object]] = {}
    current: dict[str, object] | None = None
    options: list[dict[str, str]] = []
    for line in lines[3:]:
        section = SECTION_LINE.fullmatch(line)
        option = OPTION_LINE.fullmatch(line)
        if line == "":
            continue
        if section:
            options = []
            current = {"multiSelect": False, "options": options}
            result[section.group(2)] = current
        elif current is None:
            raise ValueError(f"a line before the first section: {line!r}")
        elif line.startswith("- header: "):
            current["header"] = line[len("- header: ") :]
        elif line.startswith("- question: "):
            current["question"] = line[len("- question: ") :]
        elif line == "- multiSelect: false":
            current["multiSelect"] = False
        elif option:
            index = int(option.group(1))
            if option.group(2) == "label":
                if len(options) != index - 1:
                    raise ValueError(f"option {index} label out of order")
                options.append({"label": option.group(3), "description": ""})
            else:
                if len(options) != index:
                    raise ValueError(f"option {index} description out of order")
                options[index - 1]["description"] = option.group(3)
        else:
            raise ValueError(f"unrecognised line: {line!r}")
    return result


def _ticks(names: object) -> str:
    assert isinstance(names, list)
    return ", ".join(f"`{name}`" for name in names)


def render_finding(doc: Doc, raw: bytes | None = None) -> bytes:
    """The D60-01 finding record; refuses a copy that has a problem under S1-S5."""
    problems = copy_problems(doc, load_copy()[1] if raw is None else raw)
    if problems:
        raise ValueError("the copy has problems: " + "; ".join(problems))
    sem = _sem(doc)
    vocabulary = doc["classification_vocabulary"]
    assert isinstance(vocabulary, dict)
    definitions = sem["field_definitions"]
    assert isinstance(definitions, dict)
    count, prerequisites, treatment = per_control_fields(doc)
    prefix = "- `not_applicable_semantics."
    lines = [
        FINDING_TITLE,
        "",
        FINDING_INTRO,
        "",
        "## The v2 text (verbatim)",
        "",
        (
            f"{prefix}fields_not_usable_in_rules_statement`: "
            f'"{sem["fields_not_usable_in_rules_statement"]}"'
        ),
        f"{prefix}fields_not_usable_in_rules`: {_ticks(sem['fields_not_usable_in_rules'])}",
        f"{prefix}field_definitions` defines only: {_ticks(sorted(definitions))}",
        "",
        "## What it states",
        "",
        WHAT_IT_STATES,
        "",
        "## SC3: value forms",
        "",
        (
            "Every one of the eight `classification_vocabulary.fields` takes exactly the states of "
            f"`classification_vocabulary.states` ({_ticks(vocabulary['states'])}). The copy gives "
            'no fact any other value form, so no SC3 "other value form" finding arises.'
        ),
        "",
        "## The per-control fields (verbatim)",
        "",
        (
            f"- `controls[].classification_prerequisites`, on each of the {count} controls: "
            f"{_ticks(prerequisites)}"
        ),
        (
            f"- `controls[].classification_unknown_treatment`, on each of the {count} controls: "
            f"`{treatment}`"
        ),
        "",
        PER_CONTROL_NOTE,
        "",
        "## How the developer rules on it",
        "",
        FINDING_RULING,
    ]
    return ("\n".join(lines) + "\n").encode("utf-8")


def _atomic_write(path: Path, data: bytes) -> None:
    temp = path.with_name(path.name + ".tmp")
    temp.write_bytes(data)
    os.replace(temp, path)


def write_question_sheet() -> None:
    """Write the generated question sheet (bytes, LF)."""
    _atomic_write(SHEET_PATH, render_question_sheet(load_copy()[0]))


def write_finding() -> None:
    """Write the generated finding record (bytes, LF)."""
    _atomic_write(FINDING_PATH, render_finding(load_copy()[0]))


def _rule_s1(doc: Doc, raw: bytes) -> list[str]:
    vocabulary = doc["classification_vocabulary"]
    assert isinstance(vocabulary, dict)
    problems: list[str] = []
    if vocabulary["states"] != list(STATES):
        problems.append(f"S1: states are {vocabulary['states']!r}, not {list(STATES)!r}")
    if vocabulary["fields"] != list(FACTS):
        problems.append(f"S1: fields are {vocabulary['fields']!r}, not {list(FACTS)!r}")
    return problems


def _rule_s2(doc: Doc, raw: bytes) -> list[str]:
    vocabulary = doc["classification_vocabulary"]
    assert isinstance(vocabulary, dict)
    return [
        f"S2: {control['control_id']} has prerequisites "
        f"{control['classification_prerequisites']!r}, not the vocabulary fields"
        for control in _controls(doc)
        if control["classification_prerequisites"] != vocabulary["fields"]
    ]


def _rule_s3(doc: Doc, raw: bytes) -> list[str]:
    sem = _sem(doc)
    problems: list[str] = []
    if not set(sem["condition_states"]) <= set(STATES):  # type: ignore[call-overload]
        problems.append("S3: condition_states is not a subset of the three states")
    for control in _controls(doc):
        name = control["control_id"]
        rule = control["not_applicable_rule"]
        published = control["not_applicable_decision_state"] == "RULE_PUBLISHED"
        if (rule is not None) != published:
            problems.append(f"S3: {name} has a rule only if its decision state is RULE_PUBLISHED")
        if rule is None:
            continue
        for condition in rule["conditions"]:  # type: ignore[index]
            if condition["field"] not in sem["rule_condition_fields"]:  # type: ignore[operator]
                problems.append(f"S3: {name} names {condition['field']!r} in a rule")
            if condition["state"] not in sem["condition_states"]:  # type: ignore[operator]
                problems.append(f"S3: {name} has condition state {condition['state']!r}")
    return problems


def _rule_s4(doc: Doc, raw: bytes) -> list[str]:
    sem = _sem(doc)
    vocabulary = doc["classification_vocabulary"]
    assert isinstance(vocabulary, dict)
    definitions = sem["field_definitions"]
    assert isinstance(definitions, dict)
    problems: list[str] = []
    undefined = [name for name in vocabulary["fields"] if name not in definitions]
    if sem["fields_not_usable_in_rules"] != list(UNDEFINED):
        problems.append(f"S4: fields_not_usable_in_rules is {sem['fields_not_usable_in_rules']!r}")
    if undefined != list(UNDEFINED):
        problems.append(f"S4: the fields without a definition are {undefined!r}")
    statement = str(sem["fields_not_usable_in_rules_statement"])
    problems.extend(f"S4: the statement does not name {n}" for n in UNDEFINED if n not in statement)
    return problems


def _walk(node: object) -> list[dict[str, object]]:
    found: list[dict[str, object]] = []
    if isinstance(node, dict):
        found.append(node)
        for value in node.values():
            found.extend(_walk(value))
    elif isinstance(node, list):
        for value in node:
            found.extend(_walk(value))
    return found


def _s5_value_forms(doc: Doc, raw: bytes) -> list[str]:
    problems: list[str] = []
    for node in _walk(doc):
        if node.get("field") in FACTS and node.get("state") not in STATES:
            problems.append(f"S5: {node['field']!r} has the value form {node.get('state')!r}")
    return problems


def _s5_token_counts(doc: Doc, raw: bytes) -> list[str]:
    problems: list[str] = []
    for name in UNDEFINED:
        count = raw.count(f'"{name}"'.encode())
        if count != UNDEFINED_TOKEN_COUNT:
            problems.append(f"S5: the token \"{name}\" occurs {count} times, not 82")
    return problems


def _rule_s5(doc: Doc, raw: bytes) -> list[str]:
    return _s5_value_forms(doc, raw) + _s5_token_counts(doc, raw)


def _rule_s6(doc: Doc, raw: bytes) -> list[str]:
    return [
        f"S6: {control['control_id']} has classification_unknown_treatment "
        f"{control['classification_unknown_treatment']!r}, not {UNKNOWN_TREATMENT!r}"
        for control in _controls(doc)
        if control["classification_unknown_treatment"] != UNKNOWN_TREATMENT
    ]


def _s7_rule_published_keys(doc: Doc, raw: bytes) -> list[str]:
    return [
        f"S7: the RULE_PUBLISHED row {row['condition']!r} is not keyed to named fields"
        for row in _sem(doc)["resolution"]  # type: ignore[attr-defined]
        if row["decision_state"] == "RULE_PUBLISHED" and NAMED_FIELD not in row["condition"]
    ]


def _s7_always_rows(doc: Doc, raw: bytes) -> list[str]:
    return [
        f"S7: the {row['decision_state']} row has condition {row['condition']!r}, not 'ALWAYS'"
        for row in _sem(doc)["resolution"]  # type: ignore[attr-defined]
        if row["decision_state"] != "RULE_PUBLISHED" and row["condition"] != "ALWAYS"
    ]


def _rule_s7(doc: Doc, raw: bytes) -> list[str]:
    return _s7_rule_published_keys(doc, raw) + _s7_always_rows(doc, raw)


def _rule_s8(doc: Doc, raw: bytes) -> list[str]:
    sem = _sem(doc)
    problems: list[str] = []
    for flag in ("decision_state_governs_resolved_result", "no_short_circuit"):
        if sem[flag] is not True:
            problems.append(f"S8: {flag} is not true")
    return problems


COPY_RULES: dict[str, CopyRule] = {
    "S1": _rule_s1,
    "S2": _rule_s2,
    "S3": _rule_s3,
    "S4": _rule_s4,
    "S5": _rule_s5,
}
TREATMENT_RULES: dict[str, CopyRule] = {"S6": _rule_s6, "S7": _rule_s7, "S8": _rule_s8}


def copy_problems(doc: Doc, raw: bytes) -> list[str]:
    """Run every rule of `COPY_RULES`, then of `TREATMENT_RULES`; no rule masks another."""
    problems: list[str] = []
    for rule in [*COPY_RULES.values(), *TREATMENT_RULES.values()]:
        problems.extend(rule(doc, raw))
    return problems


def _has_tag(problems: list[str], tag: str) -> bool:
    return any(problem.startswith(tag + ":") for problem in problems)


def _first_ruled(doc: Doc) -> dict[str, object]:
    for control in _controls(doc):
        if control["not_applicable_rule"] is not None:
            return control
    raise AssertionError("the copy has no control with a rule")


Mutate = Callable[[Doc, bytes], bytes]


def _assert_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
    tag: str,
    mutate: Mutate,
    *,
    table: dict[str, CopyRule] = COPY_RULES,
) -> None:
    doc, raw = load_copy()
    control = copy_problems(doc, raw)
    assert not _has_tag(control, tag)
    mutant = copy.deepcopy(doc)
    mutant_raw = mutate(mutant, raw)
    assert mutant != doc or mutant_raw != raw
    assert _has_tag(copy_problems(mutant, mutant_raw), tag)
    with monkeypatch.context() as patch:
        patch.setitem(table, tag, lambda doc, raw: [])
        assert not _has_tag(copy_problems(mutant, mutant_raw), tag)
    assert _has_tag(copy_problems(mutant, mutant_raw), tag)


def test_the_vocabulary_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def mutate(doc: Doc, raw: bytes) -> bytes:
        doc["classification_vocabulary"]["states"].append("MAYBE")  # type: ignore[index]
        return raw

    _assert_load_bearing(monkeypatch, "S1", mutate)


def test_the_prerequisites_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def mutate(doc: Doc, raw: bytes) -> bytes:
        _controls(doc)[0]["classification_prerequisites"].pop()  # type: ignore[attr-defined]
        return raw

    _assert_load_bearing(monkeypatch, "S2", mutate)


def test_the_rule_shape_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def mutate(doc: Doc, raw: bytes) -> bytes:
        rule = _first_ruled(doc)["not_applicable_rule"]
        rule["conditions"][0]["state"] = "UNKNOWN"  # type: ignore[index]
        return raw

    _assert_load_bearing(monkeypatch, "S3", mutate)


def test_the_undefined_fields_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def mutate(doc: Doc, raw: bytes) -> bytes:
        _sem(doc)["fields_not_usable_in_rules"].remove("tier")  # type: ignore[attr-defined]
        return raw

    _assert_load_bearing(monkeypatch, "S4", mutate)


def test_the_value_forms_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def mutate(doc: Doc, raw: bytes) -> bytes:
        rule = _first_ruled(doc)["not_applicable_rule"]
        rule["conditions"][0] = {"field": "owner", "state": "UNSET"}  # type: ignore[index]
        return raw + b'"owner"'

    _assert_load_bearing(monkeypatch, "S5", mutate)


def test_the_unknown_treatment_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def mutate(doc: Doc, raw: bytes) -> bytes:
        for control in _controls(doc):
            control["classification_unknown_treatment"] = "NOT_APPLICABLE"
        return raw

    _assert_load_bearing(monkeypatch, "S6", mutate, table=TREATMENT_RULES)


def test_the_resolution_keys_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    def mutate(doc: Doc, raw: bytes) -> bytes:
        for row in _sem(doc)["resolution"]:  # type: ignore[attr-defined]
            if row["decision_state"] == "NO_RULE_WILL_BE_PUBLISHED":
                row["condition"] = "ANY_NAMED_FIELD_UNKNOWN"
        return raw

    _assert_load_bearing(monkeypatch, "S7", mutate, table=TREATMENT_RULES)


def test_the_resolution_flags_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    for flag in ("decision_state_governs_resolved_result", "no_short_circuit"):

        def mutate(doc: Doc, raw: bytes, flag: str = flag) -> bytes:
            _sem(doc)[flag] = False
            return raw

        _assert_load_bearing(monkeypatch, "S8", mutate, table=TREATMENT_RULES)
        doc, raw = load_copy()
        mutant = copy.deepcopy(doc)
        mutate(mutant, raw)
        assert [p for p in copy_problems(mutant, raw) if p.startswith("S8:")] == [
            f"S8: {flag} is not true"
        ]


def test_the_treatment_rules_table_is_exactly_s6_to_s8() -> None:
    assert list(TREATMENT_RULES) == ["S6", "S7", "S8"]


S5_VALUE_FORM_PROBLEMS: Final[list[str]] = ["S5: 'production' has the value form 'UNSET'"]
S5_COUNT_PROBLEMS: Final[list[str]] = ['S5: the token "owner" occurs 83 times, not 82']


def _s5_only(problems: list[str]) -> list[str]:
    return [problem for problem in problems if problem.startswith("S5:")]


def test_the_value_forms_half_of_s5_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    doc, raw = load_copy()
    assert _s5_only(copy_problems(doc, raw)) == []
    mutant = copy.deepcopy(doc)
    rule = _first_ruled(mutant)["not_applicable_rule"]
    rule["conditions"][0]["state"] = "UNSET"  # type: ignore[index]
    assert _s5_only(copy_problems(mutant, raw)) == S5_VALUE_FORM_PROBLEMS
    with monkeypatch.context() as patch:
        patch.setitem(COPY_RULES, "S5", _s5_token_counts)
        assert _s5_only(copy_problems(mutant, raw)) == []
    assert _s5_only(copy_problems(mutant, raw)) == S5_VALUE_FORM_PROBLEMS


def test_the_token_count_half_of_s5_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    doc, raw = load_copy()
    assert _s5_only(copy_problems(doc, raw)) == []
    mutant_raw = raw + b'"owner"'
    assert _s5_only(copy_problems(doc, mutant_raw)) == S5_COUNT_PROBLEMS
    with monkeypatch.context() as patch:
        patch.setitem(COPY_RULES, "S5", _s5_value_forms)
        assert _s5_only(copy_problems(doc, mutant_raw)) == []
    assert _s5_only(copy_problems(doc, mutant_raw)) == S5_COUNT_PROBLEMS


def test_the_copy_rules_table_is_exactly_s1_to_s5() -> None:
    assert list(COPY_RULES) == ["S1", "S2", "S3", "S4", "S5"]


def test_the_copy_has_no_problems() -> None:
    doc, raw = load_copy()
    assert copy_problems(doc, raw) == []


def test_the_pre_registered_figures_hold() -> None:
    doc, _ = load_copy()
    controls = _controls(doc)
    assert len(controls) == 80
    counts: dict[str, int] = {}
    for control in controls:
        state = str(control["not_applicable_decision_state"])
        counts[state] = counts.get(state, 0) + 1
    assert counts == {"NOT_YET_DECIDED": 59, "NO_RULE_WILL_BE_PUBLISHED": 18, "RULE_PUBLISHED": 3}
    assert rules_naming(doc, "production") == [
        ("EMS-CTRL-030", "Disaster Recovery Testing", "KNOWN_FALSE"),
        ("EMS-CTRL-039", "Release Approval Workflow", "KNOWN_FALSE"),
    ]
    assert rules_naming(doc, "ai_enabled") == [("EMS-CTRL-052", "AI Attribution", "KNOWN_FALSE")]
    others = [fact for fact in FACTS if fact not in ("production", "ai_enabled")]
    assert all(rules_naming(doc, fact) == [] for fact in others)
    assert _sem(doc)["condition_states"] == ["KNOWN_TRUE", "KNOWN_FALSE"]
    assert sorted(_sem(doc)["field_definitions"]) == [  # type: ignore[call-overload]
        "ai_enabled",
        "contains_customer_data",
        "internet_exposed",
        "production",
    ]


def _table(prefix: str, results: tuple[str, str, str]) -> list[str]:
    return [f"v2 resolution table: {prefix.format(r)}." for r in results]


def test_the_generated_effect_text_follows_the_resolution_table() -> None:
    doc, _ = load_copy()
    production = "EMS-CTRL-030 Disaster Recovery Testing becomes {0}; "
    production += "EMS-CTRL-039 Release Approval Workflow becomes {0}"
    ai = "EMS-CTRL-052 AI Attribution becomes {0}"
    results = ("APPLICABLE", "NOT_APPLICABLE", "APPLICABILITY_UNRESOLVED")
    for fact, template in (("production", production), ("ai_enabled", ai)):
        descriptions = [effect_text(doc, fact, state) for state in STATES]
        assert descriptions == _table(template, results)
        asked = question_for(doc, fact)["options"]
        assert [option["description"] for option in asked] == descriptions  # type: ignore[index]
    for fact in FACTS:
        if fact not in ("production", "ai_enabled"):
            assert [effect_text(doc, fact, state) for state in STATES] == [NO_RULE_EFFECT] * 3


def test_the_generator_follows_mutations_of_the_copy() -> None:
    doc, _ = load_copy()
    before = effect_text(doc, "production", "KNOWN_FALSE")
    changed = copy.deepcopy(doc)
    for row in _sem(changed)["resolution"]:  # type: ignore[attr-defined]
        if row["condition"] == "ALL_NAMED_FIELDS_KNOWN_AND_ALL_CONDITIONS_MET":
            row["result"] = "APPLICABLE"
    assert effect_text(changed, "production", "KNOWN_FALSE") != before
    undecided = copy.deepcopy(doc)
    for control in _controls(undecided):
        if control["control_id"] == "EMS-CTRL-052":
            control["not_applicable_decision_state"] = "NOT_YET_DECIDED"
            control["not_applicable_rule"] = None
    assert [effect_text(undecided, "ai_enabled", state) for state in STATES] == [NO_RULE_EFFECT] * 3
    defined = copy.deepcopy(doc)
    _sem(defined)["field_definitions"]["owner"] = "a made-up meaning"  # type: ignore[index]
    with pytest.raises(ValueError):
        definition_text(defined, "owner")
    duplicated = copy.deepcopy(doc)
    rows = _sem(duplicated)["resolution"]
    assert isinstance(rows, list)
    unknown_row = next(r for r in rows if r["condition"] == "ANY_NAMED_FIELD_UNKNOWN")
    rows.append(dict(unknown_row))
    with pytest.raises(ValueError):
        effect_text(duplicated, "production", "UNKNOWN")
    missing = copy.deepcopy(doc)
    gone = _sem(missing)["resolution"]
    assert isinstance(gone, list)
    gone[:] = [r for r in gone if r["condition"] != "ANY_NAMED_FIELD_UNKNOWN"]
    with pytest.raises(ValueError):
        effect_text(missing, "production", "UNKNOWN")


QUOTE: Final[re.Pattern[str]] = re.compile(r'verbatim\): "([^"]*)"')


def test_every_generated_quote_is_a_substring_of_the_copy() -> None:
    doc, raw = load_copy()
    decoded = raw.decode("utf-8")
    sem = _sem(doc)
    for fact in FACTS:
        text = str(question_for(doc, fact)["question"])
        quotes = QUOTE.findall(text)
        assert len(quotes) == 1, fact
        expected = (
            sem["fields_not_usable_in_rules_statement"]
            if fact in UNDEFINED
            else sem["field_definitions"][fact]  # type: ignore[index]
        )
        assert quotes[0] == expected
        assert quotes[0] in decoded


def test_the_options_are_the_three_states_in_order_and_none_is_recommended() -> None:
    doc, _ = load_copy()
    for fact in FACTS:
        question = question_for(doc, fact)
        options = question["options"]
        assert [option["label"] for option in options] == list(STATES)  # type: ignore[index]
        strings = [str(question["header"]), str(question["question"])]
        for option in options:  # type: ignore[attr-defined]
            strings += [str(value) for value in option.values()]
        assert all("Recommended" not in string for string in strings)


def test_the_sheet_fits_the_ask_user_question_limits() -> None:
    doc, _ = load_copy()
    for fact in FACTS:
        question = question_for(doc, fact)
        header = str(question["header"])
        assert 0 < len(header) <= 12
        strings = [header, str(question["question"])]
        for option in question["options"]:  # type: ignore[attr-defined]
            assert len(option["label"].split()) == 1
            assert '"' not in option["description"]
            strings += [option["label"], option["description"]]
        for string in strings:
            assert string
            assert string.isascii()
            assert "\r" not in string and "\n" not in string


def test_the_question_sheet_parser_round_trips() -> None:
    doc, _ = load_copy()
    text = render_question_sheet(doc).decode("utf-8")
    assert parse_question_sheet(text) == {fact: question_for(doc, fact) for fact in FACTS}
    edited = text.replace("Which state", "Which states", 1)
    assert edited != text
    assert parse_question_sheet(edited) != parse_question_sheet(text)


def test_the_question_sheet_is_the_generator_output() -> None:
    doc, _ = load_copy()
    assert SHEET_PATH.read_bytes() == render_question_sheet(doc)


def test_the_finding_record_is_the_generator_output() -> None:
    doc, _ = load_copy()
    assert FINDING_PATH.read_bytes() == render_finding(doc)


def test_the_finding_record_quotes_equal_the_copy() -> None:
    doc, _ = load_copy()
    sem = _sem(doc)
    lines = FINDING_PATH.read_bytes().decode("utf-8").split("\n")
    statement = [x for x in lines if x.startswith("- `not_applicable_semantics.fields_not_usable")]
    assert len(statement) == 2
    quoted = re.fullmatch(r'- `[a-z_.]+_statement`: "(.*)"', statement[0])
    assert quoted is not None
    assert quoted.group(1) == sem["fields_not_usable_in_rules_statement"]
    names = re.fullmatch(r"- `[a-z_.]+`: (.*)", statement[1])
    assert names is not None
    assert re.findall(r"`([a-z_]+)`", names.group(1)) == sem["fields_not_usable_in_rules"]
    defined = [x for x in lines if "field_definitions` defines only: " in x]
    assert len(defined) == 1
    keys = re.findall(r"`([a-z_]+)`", defined[0].split("only: ", 1)[1])
    assert keys == sorted(sem["field_definitions"])  # type: ignore[call-overload]


PRE_REGISTERED_OWNER_TREATMENT: Final[str] = (
    "Each of the 80 v2 controls states (verbatim) `classification_prerequisites`: `production`, "
    "`internet_exposed`, `contains_customer_data`, `ai_enabled`, `owner`, `tier`, "
    "`service_criticality`, `data_classification` and `classification_unknown_treatment`: "
    "`APPLICABILITY_UNRESOLVED`; the options are derived from the v2 resolution table only."
)
PRE_FIX_NO_RULE_EFFECT: Final[str] = (
    "No control's result changes: no published v2 rule names this fact."
)
TREATMENT_QUOTE: Final[re.Pattern[str]] = re.compile(
    r"`classification_prerequisites`: (.*) and `classification_unknown_treatment`: `([^`]*)`;"
)


def test_every_question_quotes_the_per_control_fields() -> None:
    doc, _ = load_copy()
    assert treatment_text(doc, "owner") == PRE_REGISTERED_OWNER_TREATMENT
    for fact in FACTS:
        question = str(question_for(doc, fact)["question"])
        quoted = treatment_text(doc, fact)
        assert question.count(quoted) == 1, fact
        assert (quoted + " Which state is this fact for RiskMVP?") in question
        match = TREATMENT_QUOTE.search(question)
        assert match is not None, fact
        names = re.findall(r"`([a-z_]+)`", match.group(1))
        for control in _controls(doc):
            assert names == control["classification_prerequisites"]
            assert match.group(2) == control["classification_unknown_treatment"]


def test_the_questions_follow_the_unknown_treatment() -> None:
    doc, _ = load_copy()
    real_sheet = render_question_sheet(doc)
    changed = copy.deepcopy(doc)
    for control in _controls(changed):
        control["classification_unknown_treatment"] = "NOT_APPLICABLE"
    for fact in FACTS:
        assert question_for(changed, fact)["question"] != question_for(doc, fact)["question"]
    assert render_question_sheet(changed) != real_sheet
    assert _has_tag(copy_problems(changed, load_copy()[1]), "S6")
    one_value = copy.deepcopy(doc)
    _controls(one_value)[0]["classification_unknown_treatment"] = "NOT_APPLICABLE"
    with pytest.raises(ValueError):
        treatment_text(one_value, "owner")
    shortened = copy.deepcopy(doc)
    _controls(shortened)[0]["classification_prerequisites"].pop()  # type: ignore[attr-defined]
    with pytest.raises(ValueError):
        treatment_text(shortened, "owner")


def test_every_option_is_scoped_to_the_resolution_table() -> None:
    doc, _ = load_copy()
    descriptions = [
        str(option["description"])
        for fact in FACTS
        for option in question_for(doc, fact)["options"]  # type: ignore[attr-defined]
    ]
    assert len(descriptions) == 24
    assert all(text.startswith("v2 resolution table: ") for text in descriptions)
    assert PRE_FIX_NO_RULE_EFFECT not in descriptions
    assert NO_RULE_EFFECT != PRE_FIX_NO_RULE_EFFECT


def test_the_finding_record_quotes_the_per_control_fields() -> None:
    doc, _ = load_copy()
    _, prerequisites, treatment = per_control_fields(doc)
    text = FINDING_PATH.read_bytes().decode("utf-8")
    lines = text.split("\n")
    fields = [x for x in lines if x.startswith("- `controls[].classification_")]
    assert len(fields) == 2
    first = re.fullmatch(r"- `[a-z_\[\].]+`, on each of the 80 controls: (.*)", fields[0])
    assert first is not None
    assert re.findall(r"`([a-z_]+)`", first.group(1)) == prerequisites
    second = re.fullmatch(r"- `[a-z_\[\].]+`, on each of the 80 controls: `([^`]*)`", fields[1])
    assert second is not None
    assert second.group(1) == treatment
    assert lines.count(PER_CONTROL_NOTE) == 1


def test_the_module_never_bypasses_a_check() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    tokens = ("pytest." + "sk" + "ip", "sk" + "ipif", "importorsk" + "ip", "x" + "fail")
    for token in tokens:
        assert token not in source, token


# ---------------------------------------------------------------------------------------------
# Plan 60-12 (R60E-02..03): WR60R2-04 the two halves of S7, WR60R2-03 the finding states no
# effect of its own. Fixture-only: in-memory mutants of the copy; nothing is written.
# ---------------------------------------------------------------------------------------------

S7_RULE_PUBLISHED_PROBLEMS: Final[list[str]] = [
    "S7: the RULE_PUBLISHED row 'ANY_DECLARED_FIELD_UNKNOWN' is not keyed to named fields"
]
S7_ALWAYS_PROBLEMS: Final[list[str]] = [
    "S7: the NO_RULE_WILL_BE_PUBLISHED row has condition 'ANY_NAMED_FIELD_UNKNOWN', not 'ALWAYS'"
]
WHAT_IT_STATES_RULED: Final[str] = (
    "v2 gives `owner`, `tier`, `service_criticality` and `data_classification` the three "
    "states but no meaning."
)


def _s7_only(problems: list[str]) -> list[str]:
    return [problem for problem in problems if problem.startswith("S7:")]


def test_the_rule_published_keys_half_of_s7_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    doc, raw = load_copy()
    assert _s7_only(copy_problems(doc, raw)) == []
    mutant = copy.deepcopy(doc)
    mutant_rows = _sem(mutant)["resolution"]
    mutant_rows.append(  # type: ignore[attr-defined]
        {
            "decision_state": "RULE_PUBLISHED",
            "condition": "ANY_DECLARED_FIELD_UNKNOWN",
            "result": "APPLICABILITY_UNRESOLVED",
        }
    )
    assert _s7_only(copy_problems(mutant, raw)) == S7_RULE_PUBLISHED_PROBLEMS
    with monkeypatch.context() as patch:
        patch.setitem(TREATMENT_RULES, "S7", _s7_always_rows)
        assert _s7_only(copy_problems(mutant, raw)) == []
    assert _s7_only(copy_problems(mutant, raw)) == S7_RULE_PUBLISHED_PROBLEMS


def test_the_always_rows_half_of_s7_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    doc, raw = load_copy()
    assert _s7_only(copy_problems(doc, raw)) == []
    mutant = copy.deepcopy(doc)
    for row in _sem(mutant)["resolution"]:  # type: ignore[attr-defined]
        if row["decision_state"] == "NO_RULE_WILL_BE_PUBLISHED":
            row["condition"] = "ANY_NAMED_FIELD_UNKNOWN"
    assert _s7_only(copy_problems(mutant, raw)) == S7_ALWAYS_PROBLEMS
    with monkeypatch.context() as patch:
        patch.setitem(TREATMENT_RULES, "S7", _s7_rule_published_keys)
        assert _s7_only(copy_problems(mutant, raw)) == []
    assert _s7_only(copy_problems(mutant, raw)) == S7_ALWAYS_PROBLEMS


def test_the_finding_states_no_effect_of_its_own() -> None:
    doc, _ = load_copy()
    assert WHAT_IT_STATES == WHAT_IT_STATES_RULED
    committed = FINDING_PATH.read_bytes().decode("utf-8").split("\n")
    assert committed.count(WHAT_IT_STATES) == 1
    for line in render_finding(doc).decode("utf-8").split("\n"):
        if "result" in line:
            assert "resolution table" in line, line
