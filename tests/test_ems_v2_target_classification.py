"""EFACT-01 schema half (plan 60-02): the closed three-state schema and the record identity.

It shows the Phase 60 schema accepts the three states for each of the eight facts and rejects every
omission, every value outside the three states and every extra key, and it pins the record
identity once, cross-checked against tests/demo3_w1_builder.py by `ast` (read as text, never
imported). Plans 60-03 and 60-04 add the ruling parser and the record coupling. It rules on
nothing and sets no value.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_ems_v2_target_classification.py
"""

from __future__ import annotations

import ast
import copy
import functools
import hashlib
import json
import os
import re
from collections.abc import Callable
from pathlib import Path
from typing import Any, Final

import pytest
import test_ems_v2_target_questions as questions
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_git_reader as reader
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SCHEMA_REL: Final[str] = "schemas/ems_v2_target_classification.schema.json"
SCHEMA_PATH: Final[Path] = REPO_ROOT / SCHEMA_REL
RECORD_REL: Final[str] = "docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json"
RECORD_PATH: Final[Path] = REPO_ROOT / RECORD_REL
RULING_PATH: Final[str] = (
    ".planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/"
    "60-EFACT02-RULING.md"
)
REPOSITORY: Final[str] = "https://github.com/oscarmackjr-twg/RiskMVP"
COMMIT: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
BUILDER_PATH: Final[Path] = REPO_ROOT / "tests/demo3_w1_builder.py"

FACTS: Final[tuple[str, ...]] = questions.FACTS
BAD_VALUES: Final[tuple[Any, ...]] = (
    "known_true",
    "True",
    "",
    None,
    1,
    True,
    "Other",
    "UNKNOWN ",
    "KNOWN_TRUE (Recommended)",
    {"state": "KNOWN_TRUE"},
)


def load_schema() -> dict[str, Any]:
    return json.loads(SCHEMA_PATH.read_bytes())


def valid_record(state: str = "UNKNOWN") -> dict[str, Any]:
    return {
        "schema_version": "1.0.0",
        "target": {"repository": REPOSITORY, "commit": COMMIT},
        "ruling_record": RULING_PATH,
        "facts": {name: state for name in FACTS},
    }


def errors(schema: dict[str, Any], record: dict[str, Any]) -> list[Any]:
    return list(Draft202012Validator(schema).iter_errors(record))


def identity_problems(source: str) -> list[str]:
    """I1 problems: the demo3 builder's two identity literals against REPOSITORY and COMMIT."""
    expected = {"TARGET_REPOSITORY": REPOSITORY, "TARGET_COMMIT": COMMIT}
    found: dict[str, list[Any]] = {name: [] for name in expected}
    for node in ast.parse(source).body:
        if isinstance(node, ast.AnnAssign):
            targets = [node.target]
            value = node.value
        elif isinstance(node, ast.Assign):
            targets = list(node.targets)
            value = node.value
        else:
            continue
        if len(targets) != 1 or not isinstance(targets[0], ast.Name):
            continue
        name = targets[0].id
        if name in found and value is not None:
            found[name].append(ast.literal_eval(value))
    problems: list[str] = []
    for name, want in expected.items():
        values = found[name]
        if not values:
            problems.append(f"I1: {name} is not assigned in the builder")
        elif len(values) > 1:
            problems.append(f"I1: {name} is assigned {len(values)} times in the builder")
        elif values[0] != want:
            problems.append(f"I1: {name} is {values[0]!r}, not {want!r}")
    return problems


def test_the_schema_is_a_valid_draft_2020_12_schema() -> None:
    Draft202012Validator.check_schema(load_schema())


def test_the_schema_accepts_a_record_with_every_state() -> None:
    schema = load_schema()
    for state in questions.STATES:
        assert errors(schema, valid_record(state)) == []
    mixed = valid_record()
    mixed["facts"]["production"] = "KNOWN_FALSE"
    mixed["facts"]["ai_enabled"] = "KNOWN_TRUE"
    assert errors(schema, mixed) == []


def test_the_schema_rejects_a_record_omitting_any_one_fact() -> None:
    schema = load_schema()
    for name in FACTS:
        record = valid_record()
        del record["facts"][name]
        assert errors(schema, record), name


def test_the_schema_rejects_a_value_outside_the_three_states() -> None:
    schema = load_schema()
    for name in FACTS:
        for bad in BAD_VALUES:
            record = valid_record()
            record["facts"][name] = bad
            assert errors(schema, record), (name, bad)


def test_the_schema_rejects_an_extra_key_at_the_root_on_target_and_on_facts() -> None:
    schema = load_schema()
    root = valid_record()
    root["extra"] = "x"
    on_target = valid_record()
    on_target["target"]["extra"] = "x"
    on_facts = valid_record()
    on_facts["facts"]["extra"] = "UNKNOWN"
    for record in (root, on_target, on_facts):
        assert errors(schema, record)


def test_the_schema_rejects_a_bad_identity_shape() -> None:
    schema = load_schema()
    bad_commits = (COMMIT[:39], COMMIT.upper(), COMMIT + "0")
    for commit in bad_commits:
        record = valid_record()
        record["target"]["commit"] = commit
        assert errors(schema, record), commit
    record = valid_record()
    record["target"]["repository"] = "https://example.com/oscarmackjr-twg/RiskMVP"
    assert errors(schema, record)
    record = valid_record()
    record["ruling_record"] = ".planning/phases/59-x/59-RULING.md"
    assert errors(schema, record)
    record = valid_record()
    record["schema_version"] = "2.0.0"
    assert errors(schema, record)
    for key in schema["required"]:
        record = valid_record()
        del record[key]
        assert errors(schema, record), key
    for key in schema["properties"]["target"]["required"]:
        record = valid_record()
        del record["target"][key]
        assert errors(schema, record), key


def _drop_one_required(schema: dict[str, Any]) -> None:
    schema["properties"]["facts"]["required"].remove("owner")


def _add_other(schema: dict[str, Any]) -> None:
    schema["$defs"]["state"]["enum"].append("Other")


def _open_facts(schema: dict[str, Any]) -> None:
    schema["properties"]["facts"]["additionalProperties"] = True


def _open_root(schema: dict[str, Any]) -> None:
    schema["additionalProperties"] = True


def _drop_version_const(schema: dict[str, Any]) -> None:
    del schema["properties"]["schema_version"]["const"]


def _record_omitting_owner() -> dict[str, Any]:
    record = valid_record()
    del record["facts"]["owner"]
    return record


def _record_with_other() -> dict[str, Any]:
    record = valid_record()
    record["facts"]["owner"] = "Other"
    return record


def _record_with_extra_fact() -> dict[str, Any]:
    record = valid_record()
    record["facts"]["extra"] = "UNKNOWN"
    return record


def _record_with_extra_root_key() -> dict[str, Any]:
    record = valid_record()
    record["extra"] = "x"
    return record


def _record_with_other_version() -> dict[str, Any]:
    record = valid_record()
    record["schema_version"] = "2.0.0"
    return record


def _target_props(schema: dict[str, Any]) -> dict[str, Any]:
    props = schema["properties"]["target"]["properties"]
    assert isinstance(props, dict)
    return props


def _drop_commit_max_length(schema: dict[str, Any]) -> None:
    del _target_props(schema)["commit"]["maxLength"]


def _drop_repository_newline_guard(schema: dict[str, Any]) -> None:
    del _target_props(schema)["repository"]["not"]


def _widen_repository_segments(schema: dict[str, Any]) -> None:
    _target_props(schema)["repository"]["pattern"] = (
        "^https://github\\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$"
    )


def _drop_ruling_newline_guard(schema: dict[str, Any]) -> None:
    del schema["properties"]["ruling_record"]["not"]


def _record_commit_with_lf() -> dict[str, Any]:
    record = valid_record()
    record["target"]["commit"] = COMMIT + "\n"
    return record


def _record_repository_with_lf() -> dict[str, Any]:
    record = valid_record()
    record["target"]["repository"] = REPOSITORY + "\n"
    return record


def _record_repository_dot_segments() -> dict[str, Any]:
    record = valid_record()
    record["target"]["repository"] = "https://github.com/../.."
    return record


def _record_ruling_with_lf() -> dict[str, Any]:
    record = valid_record()
    record["ruling_record"] = RULING_PATH + "\n"
    return record


SCHEMA_MUTANTS: Final[
    tuple[tuple[str, Callable[[dict[str, Any]], None], Callable[[], dict[str, Any]]], ...]
] = (
    ("facts.required loses one name", _drop_one_required, _record_omitting_owner),
    ("the state enum gains Other", _add_other, _record_with_other),
    ("facts additionalProperties true", _open_facts, _record_with_extra_fact),
    ("root additionalProperties true", _open_root, _record_with_extra_root_key),
    ("schema_version const removed", _drop_version_const, _record_with_other_version),
    ("commit maxLength removed", _drop_commit_max_length, _record_commit_with_lf),
    (
        "repository newline guard removed",
        _drop_repository_newline_guard,
        _record_repository_with_lf,
    ),
    (
        "repository segments may start with a dot",
        _widen_repository_segments,
        _record_repository_dot_segments,
    ),
    ("ruling_record newline guard removed", _drop_ruling_newline_guard, _record_ruling_with_lf),
)


def test_the_schema_constraints_are_load_bearing() -> None:
    for label, mutate, make_record in SCHEMA_MUTANTS:
        record = make_record()
        assert errors(load_schema(), record), label
        mutant = copy.deepcopy(load_schema())
        mutate(mutant)
        assert errors(mutant, record) == [], label


def test_the_schema_rejects_a_trailing_newline_and_a_dot_segment() -> None:
    schema = load_schema()
    assert errors(schema, valid_record()) == []
    forms: tuple[tuple[str, str, str], ...] = (
        ("commit plus LF", "commit", COMMIT + "\n"),
        ("repository plus LF", "repository", REPOSITORY + "\n"),
        ("repository dot segments", "repository", "https://github.com/../.."),
        ("repository leading dot owner", "repository", "https://github.com/.x/RiskMVP"),
        ("repository dot name", "repository", "https://github.com/oscarmackjr-twg/.."),
        ("ruling_record plus LF", "ruling_record", RULING_PATH + "\n"),
    )
    for label, key, value in forms:
        record = valid_record()
        if key == "ruling_record":
            record[key] = value
        else:
            record["target"][key] = value
        assert errors(schema, record), label


def _walk_keys(node: Any) -> set[str]:
    keys: set[str] = set()
    if isinstance(node, dict):
        for key, value in node.items():
            keys.add(key)
            keys |= _walk_keys(value)
    elif isinstance(node, list):
        for item in node:
            keys |= _walk_keys(item)
    return keys


def test_the_schema_avoids_the_discovery_and_acceptance_tokens() -> None:
    schema = load_schema()
    ident = schema["$id"]
    assert "result" not in ident
    assert "evidence" not in ident
    keys = _walk_keys(schema)
    assert "record_kind" not in keys
    assert "acceptance_state" not in keys
    assert not ({"result_states", "evaluation_states"} <= set(schema))


def test_the_schema_facts_are_the_vocabulary_fields() -> None:
    schema = load_schema()
    facts = schema["properties"]["facts"]
    assert tuple(facts["required"]) == questions.FACTS
    assert tuple(facts["properties"]) == questions.FACTS
    assert tuple(schema["$defs"]["state"]["enum"]) == questions.STATES


def test_the_identity_literals_equal_the_demo3_builder() -> None:
    assert identity_problems(BUILDER_PATH.read_bytes().decode("utf-8")) == []


def test_the_identity_cross_check_is_load_bearing() -> None:
    source = BUILDER_PATH.read_bytes().decode("utf-8")
    assert identity_problems(source) == []
    digit = "1" if COMMIT[-1] != "1" else "2"
    changed = source.replace(COMMIT, COMMIT[:-1] + digit)
    assert changed != source
    assert any(p.startswith("I1:") for p in identity_problems(changed))
    lines = source.split("\n")
    kept = [ln for ln in lines if not ln.startswith("TARGET_REPOSITORY")]
    assert len(kept) == len(lines) - 1
    assert any(p.startswith("I1:") for p in identity_problems("\n".join(kept)))


def test_the_question_target_names_the_record_identity() -> None:
    assert questions.QUESTION_TARGET == f"{REPOSITORY} at {COMMIT}"


def test_the_schema_on_disk_is_the_committed_blob() -> None:
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    blob = blob_at_commit(head, SCHEMA_REL, repository_root=REPO_ROOT)
    assert blob is not None
    disk = SCHEMA_PATH.read_bytes()
    assert reader.read_blob_bytes(blob, repository_root=REPO_ROOT) == disk


# ---------------------------------------------------------------------------------------------
# Plan 60-03: the ruling record (D60-04, D60-05, D60-08, D60-09). The record is filled only by
# `record_answer`, from the strings the orchestrator's own AskUserQuestion returned. Nothing here
# maps free text to a state, and nothing here rules.
# ---------------------------------------------------------------------------------------------

RULING_FILE: Final[Path] = REPO_ROOT / RULING_PATH
TITLE: Final[str] = (
    "# Phase 60 -- EFACT-02 ruling record: the eight classification facts of RiskMVP"
)
WHAT_HEADING: Final[str] = "## What this record is"
FINDINGS_HEADING: Final[str] = "## Findings"
WHAT_THIS_IS: Final[str] = (
    f"Target: {REPOSITORY} at {COMMIT}. "
    "Each value is the developer's, given one fact at a time through the orchestrator's own "
    "AskUserQuestion at the blocking checkpoint of plan 60-06 (D60-04, D60-05), which is never "
    "auto-approved and never satisfied by agent-authored text. A section that reads NOT YET "
    "ASKED and NOT YET RULED has not been performed. A partial ruling fills only the facts it "
    "names (D60-09). A free-text answer is recorded verbatim under Findings and sets no state; "
    "no agent maps it to a state. The sections are filled by record_answer in "
    "tests/test_ems_v2_target_classification.py from 60-QUESTION-SHEET.md."
)
PROVENANCE: Final[str] = (
    "Through the orchestrator's own AskUserQuestion in the main session, this fact alone, "
    "multiSelect false, no subagent between question and answer. Header, question and options: "
    "copied by apply_answer from the ask file, equal to question_for (rule R6). Selected label "
    "and notes: written by the orchestrator from the tool result and checked by apply_answer "
    "against the tool's answer string (rules T1-T3); typed text equal to a label reads as that "
    "label unless the tool result reports it as typed."
)
NOT_ASKED: Final[str] = "NOT YET ASKED"
NOT_RULED: Final[str] = "NOT YET RULED"
OTHER: Final[str] = "Other"
KIND_OTHER: Final[str] = "free-text answer (Other); no state set"
KIND_NOTES: Final[str] = "notes given with the selected state"
FINDING_KINDS: Final[tuple[str, ...]] = (KIND_OTHER, KIND_NOTES)

FACT_K: Final[str] = "**Fact:** "
HEADER_K: Final[str] = "**Header as asked:** "
QUESTION_K: Final[str] = "**Question as asked:** "
OPTIONS_K: Final[str] = "**Options offered, in order:**"
SELECTED_K: Final[str] = "**Option selected (verbatim):** "
NOTES_K: Final[str] = "**Free-text notes (verbatim):** "
ASKED_K: Final[str] = "**Asked:** "
LINE_KINDS: Final[tuple[tuple[str, str], ...]] = (
    ("fact", FACT_K),
    ("header", HEADER_K),
    ("question", QUESTION_K),
    ("options", OPTIONS_K),
    ("selected", SELECTED_K),
    ("notes", NOTES_K),
    ("asked", ASKED_K),
)
SECTION_SHAPE: Final[tuple[str, ...]] = (
    "fact",
    "header",
    "question",
    "options",
    "bullet",
    "selected",
    "notes",
    "asked",
)

FENCE_LINE: Final[re.Pattern[str]] = re.compile(r"`{3,}")
FACT_HEADING: Final[re.Pattern[str]] = re.compile(r"## F60-0([1-8]) -- ([a-z_]+)")
FINDING_HEADING: Final[re.Pattern[str]] = re.compile(
    r"### Finding F60-0([1-8])-([1-9][0-9]*) -- `([a-z_]+)`, (.+)"
)
BULLET: Final[re.Pattern[str]] = re.compile(r'- `([^`]*)` -- "(.*)"')
SEE_LINE: Final[re.Pattern[str]] = re.compile(r"see Finding F60-0([1-8])-([1-9][0-9]*)")
QUOTED_STATES: Final[tuple[str, ...]] = tuple(f'"{state}"' for state in questions.STATES)


@functools.cache
def _doc() -> dict[str, Any]:
    return questions.load_copy()[0]


def _atomic_write(path: Path, data: bytes) -> None:
    temp = path.with_name(path.name + ".tmp")
    temp.write_bytes(data)
    os.replace(temp, path)


def skeleton_text() -> str:
    """The ruling record before the checkpoint: every fact NOT YET ASKED and NOT YET RULED."""
    lines = [TITLE, "", WHAT_HEADING, "", WHAT_THIS_IS, ""]
    for number, fact in enumerate(FACTS, start=1):
        lines += [
            f"## F60-0{number} -- {fact}",
            "",
            f"{FACT_K}`{fact}`",
            HEADER_K + NOT_ASKED,
            QUESTION_K + NOT_ASKED,
            OPTIONS_K,
            f"- {NOT_ASKED}",
            SELECTED_K + NOT_RULED,
            NOTES_K + NOT_RULED,
            ASKED_K + NOT_ASKED,
            "",
        ]
    lines += [FINDINGS_HEADING, "", "none"]
    return "\n".join(lines) + "\n"


def write_skeleton() -> None:
    """Write the skeleton to the ruling path; refuses to replace an existing record."""
    if RULING_FILE.exists():
        raise ValueError("the ruling record already exists")
    _atomic_write(RULING_FILE, skeleton_text().encode("utf-8"))


def asked(fact: str) -> dict[str, Any]:
    """The strings the checkpoint passes to AskUserQuestion for one fact, from the generator."""
    question = questions.question_for(_doc(), fact)
    options = question["options"]
    assert isinstance(options, list)
    return {
        "header": question["header"],
        "question": question["question"],
        "options": [(option["label"], option["description"]) for option in options],
    }


def _heads(lines: list[str]) -> list[int]:
    """Indexes of the level-2 headings that sit outside a fenced block."""
    heads: list[int] = []
    fence: str | None = None
    for index, line in enumerate(lines):
        if fence is None:
            if FENCE_LINE.fullmatch(line):
                fence = line
            elif line.startswith("## "):
                heads.append(index)
        elif line == fence:
            fence = None
    return heads


def _fields(body: list[str]) -> tuple[dict[str, str], list[str]]:
    """First value of each line kind, and the bullet lines, from one section body."""
    fields: dict[str, str] = {}
    bullets: list[str] = []
    for line in body:
        if line.startswith("- "):
            bullets.append(line)
            continue
        for key, prefix in LINE_KINDS:
            if line.startswith(prefix):
                fields.setdefault(key, line[len(prefix) :])
                break
    return fields, bullets


def parse_ruling(text: str) -> dict[str, Any]:
    """Headings, per-section bodies and the Findings body; no rule is applied here."""
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    heads = _heads(lines)
    bodies: list[tuple[str, list[str]]] = []
    for position, index in enumerate(heads):
        stop = heads[position + 1] if position + 1 < len(heads) else len(lines)
        bodies.append((lines[index], lines[index + 1 : stop]))
    sections: list[tuple[str, str, int, list[str]]] = []
    what: list[str] | None = None
    findings: list[str] | None = None
    for heading, body in bodies:
        match = FACT_HEADING.fullmatch(heading)
        if match:
            sections.append((heading, match.group(2), int(match.group(1)), body))
        elif heading == WHAT_HEADING and what is None:
            what = body
        elif heading == FINDINGS_HEADING and findings is None:
            findings = body
    return {
        "text": text,
        "lines": lines,
        "preamble": lines[: heads[0]] if heads else lines,
        "headings": [lines[index] for index in heads],
        "sections": sections,
        "what": what,
        "findings": findings,
    }


def _parse_findings(body: list[str] | None) -> tuple[list[dict[str, Any]], list[str]]:
    """The findings of a Findings body, and the R5 problems found while reading them."""
    found: list[dict[str, Any]] = []
    problems: list[str] = []
    if body is None:
        return found, ["R5: there is no Findings section"]
    if not body or body[0] != "":
        return found, ["R5: the Findings heading is not followed by a blank line"]
    rest = body[1:]
    if rest == ["none"]:
        return found, problems
    counts: dict[str, int] = {}
    index = 0
    while index < len(rest):
        match = FINDING_HEADING.fullmatch(rest[index])
        if not match:
            problems.append(f"R5: unexpected line in Findings: {rest[index]!r}")
            break
        number, ordinal = int(match.group(1)), int(match.group(2))
        fact, kind = match.group(3), match.group(4)
        label = f"F60-0{number}-{ordinal}"
        if fact not in FACTS or FACTS.index(fact) + 1 != number:
            problems.append(f"R5: {label} names the fact {fact!r}, not fact number {number}")
        counts[fact] = counts.get(fact, 0) + 1
        if ordinal != counts[fact]:
            problems.append(f"R5: {label} is not number {counts[fact]} for {fact!r}")
        if kind not in FINDING_KINDS:
            problems.append(f"R5: {label} has an unknown kind {kind!r}")
        if index + 2 >= len(rest) or rest[index + 1] != "" or not FENCE_LINE.fullmatch(
            rest[index + 2]
        ):
            problems.append(f"R5: {label} has no blank line and opening fence")
            break
        fence = rest[index + 2]
        close = next((j for j in range(index + 3, len(rest)) if rest[j] == fence), None)
        if close is None:
            problems.append(f"R5: {label} has a fence that is never closed")
            break
        text = "\n".join(rest[index + 3 : close])
        longest = max((len(run) for run in re.findall("`+", text)), default=0)
        if len(fence) != max(3, longest + 1):
            problems.append(f"R5: {label} has a fence of the wrong length")
        item = {"fact": fact, "number": number, "ordinal": ordinal}
        found.append({**item, "kind": kind, "text": text})
        index = close + 1
        if index < len(rest):
            if rest[index] != "":
                problems.append(f"R5: {label} is not followed by a blank line")
                break
            index += 1
            if index >= len(rest):
                problems.append("R5: the Findings end with a dangling blank line")
    return found, problems


def _add_finding(
    lines: list[str], at: int, fact: str, kind: str, text: str
) -> tuple[list[str], int]:
    """Append one finding after the Findings heading at index `at`; returns lines and its k."""
    body = lines[at + 1 :]
    found, problems = _parse_findings(body)
    if problems:
        raise ValueError("the Findings are malformed: " + "; ".join(problems))
    ordinal = 1 + sum(1 for item in found if item["fact"] == fact)
    longest = max((len(run) for run in re.findall("`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    number = FACTS.index(fact) + 1
    heading = f"### Finding F60-0{number}-{ordinal} -- `{fact}`, {kind}"
    block = [heading, "", fence, *text.split("\n"), fence]
    new_body = ["", *block] if body == ["", "none"] else [*body, "", *block]
    return [*lines[: at + 1], *new_body], ordinal


def record_answer(
    text: str,
    fact: str,
    header: str,
    question: str,
    options: list[tuple[str, str]],
    selected: str,
    notes: str,
    *,
    other_text: str | None = None,
) -> str:
    """Record one answer verbatim. A state fills the section; Other adds a finding only.

    Nothing here strips, folds, matches or maps the text: a value that is not one of the three
    exact labels, or Other, is refused. With Other and `other_text` given, the finding text is
    `other_text` as it is (a typed `none` or blank text is text, not the notes sentinel, R60E-04).
    """
    if fact not in FACTS:
        raise ValueError(f"unknown fact {fact!r}")
    if not text.endswith("\n"):
        raise ValueError("the record has no trailing newline")
    lines = text.split("\n")[:-1]
    number = FACTS.index(fact) + 1
    heading = f"## F60-0{number} -- {fact}"
    heads = _heads(lines)
    hits = [index for index in heads if lines[index] == heading]
    if len(hits) != 1:
        raise ValueError(f"the section for {fact!r} is missing or duplicated")
    start = hits[0]
    end = next((index for index in heads if index > start), len(lines))
    findings_at = [index for index in heads if lines[index] == FINDINGS_HEADING]
    if len(findings_at) != 1 or findings_at[0] < end:
        raise ValueError("the Findings heading is missing or misplaced")
    fields, _ = _fields(lines[start + 1 : end])
    if fields.get("selected") != NOT_RULED:
        raise ValueError(f"{fact!r} is already answered or its section is malformed")
    if selected not in questions.STATES and selected != OTHER:
        raise ValueError(f"{selected!r} is not one of the three labels or {OTHER!r}")
    if "\r" in notes:
        raise ValueError("notes may not contain a carriage return")
    if selected == OTHER:
        if other_text is None:
            if notes in ("", "none"):
                raise ValueError("an Other answer needs its verbatim text as notes")
            finding = notes
        else:
            if other_text == "" or "\r" in other_text:
                raise ValueError("other_text may not be empty or contain a carriage return")
            finding = other_text
        lines, _ordinal = _add_finding(lines, findings_at[0], fact, KIND_OTHER, finding)
        return "\n".join(lines) + "\n"
    if notes == "":
        raise ValueError("notes are 'none' or the verbatim text")
    if len(options) != 3 or tuple(label for label, _ in options) != questions.STATES:
        raise ValueError("the options must be the three labels in order")
    for value in (header, question, *[part for pair in options for part in pair]):
        if "\n" in value or "\r" in value:
            raise ValueError("a question string may not contain a line break")
    if notes == "none":
        notes_line = NOTES_K + "none"
    else:
        lines, ordinal = _add_finding(lines, findings_at[0], fact, KIND_NOTES, notes)
        notes_line = f"{NOTES_K}see Finding F60-0{number}-{ordinal}"
    section = [
        f"{FACT_K}`{fact}`",
        HEADER_K + header,
        QUESTION_K + question,
        OPTIONS_K,
        *[f'- `{label}` -- "{description}"' for label, description in options],
        f'{SELECTED_K}"{selected}"',
        notes_line,
        ASKED_K + PROVENANCE,
    ]
    lines = [*lines[: start + 1], "", *section, "", *lines[end:]]
    return "\n".join(lines) + "\n"


def _as_pairs(options: list[Any]) -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for option in options:
        if isinstance(option, dict):
            pairs.append((option["label"], option["description"]))
        else:
            label, description = option
            pairs.append((label, description))
    return pairs


def _rule_t1(selected: str, notes: str, answer: str) -> list[str]:
    if selected in questions.STATES and answer != selected:
        return [
            (
                f"T1: the selected file holds {selected!r} but the tool answer is {answer!r}; "
                "recorded as a finding"
            )
        ]
    return []


def _rule_t2(selected: str, notes: str, answer: str) -> list[str]:
    effective_other = selected == OTHER or (selected in questions.STATES and answer != selected)
    if effective_other and answer == "":
        return [
            (
                f"T2: the answer string is empty: {answer!r}; "
                "nothing is recorded and the fact is asked again"
            )
        ]
    return []


def _rule_t3(selected: str, notes: str, answer: str) -> list[str]:
    if notes != "none" and notes.strip() in ("", "none"):
        return [f"T3: the notes file holds {notes!r}; write exactly 'none' or the verbatim text"]
    return []


TRANSCRIPTION_RULES: Final[dict[str, Callable[[str, str, str], list[str]]]] = {
    "T1": _rule_t1,
    "T2": _rule_t2,
    "T3": _rule_t3,
}


def transcription_problems(selected: str, notes: str, answer: str) -> list[str]:
    """Run every transcription rule in table order; no rule masks another."""
    problems: list[str] = []
    for rule in list(TRANSCRIPTION_RULES.values()):
        problems.extend(rule(selected, notes, answer))
    return problems


def apply_answer(
    fact: str,
    ask_path: str,
    selected_path: str,
    notes_path: str,
    answer_path: str,
    *,
    ruling_file: Path | None = None,
) -> None:
    """Writer for the orchestrator at plan 60-06: record one answer from five files.

    The fifth file is the tool's answer string for this one question, exactly as returned. A
    label is recorded as a state only when the selected file holds a label equal to that string;
    any other answer string is recorded verbatim as an Other finding and the fact stays
    unanswered (rule T1). A typed `none` or blank text is text and is recorded; an empty answer
    records nothing and the fact is asked again (rule T2, R60E-04); neither raises. A malformed
    notes file (T3) is refused. One read rule: exactly one trailing LF is removed from the
    selected file and from the answer file; the notes file is read exactly.
    """
    target = RULING_FILE if ruling_file is None else ruling_file
    ask = json.loads(Path(ask_path).read_bytes().decode("utf-8"))
    selected = Path(selected_path).read_bytes().decode("utf-8").removesuffix("\n")
    notes = Path(notes_path).read_bytes().decode("utf-8")
    answer = Path(answer_path).read_bytes().decode("utf-8").removesuffix("\n")
    problems = transcription_problems(selected, notes, answer)
    on_t1 = [problem for problem in problems if _has_tag([problem], "T1")]
    on_t2 = [problem for problem in problems if _has_tag([problem], "T2")]
    refusals = [problem for problem in problems if problem not in on_t1 + on_t2]
    if refusals:
        raise ValueError("; ".join(refusals))
    before = target.read_bytes().decode("utf-8")
    if on_t2:
        print(f"T2 {fact}: the answer string is empty; nothing recorded; ask again")
        print(f"STATE {state_of(before)}")
        return
    effective = OTHER if on_t1 else selected
    header, question = ask["header"], ask["question"]
    options = _as_pairs(ask["options"])
    if effective == OTHER:
        after = record_answer(
            before, fact, header, question, options, OTHER, "none", other_text=answer
        )
        if notes != "none":
            after = record_answer(after, fact, header, question, options, OTHER, notes)
    else:
        after = record_answer(before, fact, header, question, options, effective, notes)
    assert ruling_problems(after) == []
    _atomic_write(target, after.encode("utf-8"))
    if on_t1:
        print(
            f"T1 {fact}: the answer string differs from the selected label; "
            "recorded verbatim as an Other finding"
        )
    print(f"ANSWERED {fact} {effective}")
    print(f"STATE {state_of(after)}")


def write_ask_files(directory: str | Path) -> None:
    """Write the eight AskUserQuestion parameter files, from the committed question sheet."""
    sheet = questions.parse_question_sheet(questions.SHEET_PATH.read_bytes().decode("utf-8"))
    for number, fact in enumerate(FACTS, start=1):
        expected = questions.question_for(_doc(), fact)
        assert sheet[fact] == expected, fact
        data = json.dumps(expected, ensure_ascii=False, indent=2) + "\n"
        _atomic_write(Path(directory) / f"60-06-ask-F60-0{number}.json", data.encode("utf-8"))


def fact_states(text: str) -> dict[str, str | None]:
    """Each fact's state from its selected line only; never reads the Findings."""
    result: dict[str, str | None] = {fact: None for fact in FACTS}
    seen: set[str] = set()
    for _heading, name, _number, body in parse_ruling(text)["sections"]:
        if name not in result or name in seen:
            continue
        seen.add(name)
        selected = _fields(body)[0].get("selected")
        if selected in QUOTED_STATES:
            result[name] = questions.STATES[QUOTED_STATES.index(selected)]
    return result


def _rule_r1(parsed: dict[str, Any]) -> list[str]:
    problems: list[str] = []
    text = parsed["text"]
    if not text.endswith("\n") or text.endswith("\n\n"):
        problems.append("R1: the record must end with exactly one newline")
    if "\r" in text:
        problems.append("R1: the record contains a carriage return")
    if parsed["preamble"] != [TITLE, ""]:
        problems.append("R1: the title block is not the expected one")
    expected = [
        WHAT_HEADING,
        *[f"## F60-0{n} -- {fact}" for n, fact in enumerate(FACTS, start=1)],
        FINDINGS_HEADING,
    ]
    if parsed["headings"] != expected:
        problems.append(f"R1: the headings are not the expected ten: {parsed['headings']!r}")
    return problems


def _shape_problems(name: str, body: list[str]) -> list[str]:
    if len(body) < 3 or body[0] != "" or body[-1] != "":
        return ["the section body is not bounded by one blank line each side"]
    shape: list[str] = []
    for line in body[1:-1]:
        if line == "":
            return ["a blank line inside the section"]
        if line.startswith("- "):
            kind: str | None = "bullet"
        else:
            kind = next((key for key, prefix in LINE_KINDS if line.startswith(prefix)), None)
        if kind is None:
            return [f"an unrecognised line {line!r}"]
        if kind != "bullet" or not shape or shape[-1] != "bullet":
            shape.append(kind)
    problems: list[str] = []
    if tuple(shape) != SECTION_SHAPE:
        problems.append(f"the line kinds are {shape!r}")
    fields, _ = _fields(body)
    if fields.get("fact") != f"`{name}`":
        problems.append("the Fact line is not the backticked heading name")
    if OPTIONS_K not in body:
        problems.append("the Options line is not exact")
    return problems


def _rule_r2(parsed: dict[str, Any]) -> list[str]:
    problems: list[str] = []
    for heading, name, _number, body in parsed["sections"]:
        problems += [f"R2: {heading}: {item}" for item in _shape_problems(name, body)]
    return problems


def _rule_r3(parsed: dict[str, Any]) -> list[str]:
    problems: list[str] = []
    for heading, _name, _number, body in parsed["sections"]:
        selected = _fields(body)[0].get("selected")
        if selected is not None and selected != NOT_RULED and selected not in QUOTED_STATES:
            problems.append(f"R3: {heading}: the selected value {selected!r} is not a label")
    return problems


def _is_answered(fields: dict[str, str]) -> bool:
    return fields.get("selected") not in (None, NOT_RULED)


def _rule_r4(parsed: dict[str, Any]) -> list[str]:
    problems: list[str] = []
    for heading, _name, _number, body in parsed["sections"]:
        fields, bullets = _fields(body)
        if "selected" not in fields:
            continue
        if not _is_answered(fields):
            unasked = (
                fields.get("header") == NOT_ASKED
                and fields.get("question") == NOT_ASKED
                and fields.get("asked") == NOT_ASKED
                and fields.get("notes") == NOT_RULED
                and bullets == [f"- {NOT_ASKED}"]
            )
            if not unasked:
                problems.append(f"R4: {heading}: an unanswered section is not entirely unasked")
            continue
        matches = [BULLET.fullmatch(bullet) for bullet in bullets]
        labels = tuple(match.group(1) for match in matches if match)
        if len(bullets) != 3 or None in matches or labels != questions.STATES:
            problems.append(f"R4: {heading}: the options are not the three labels in order")
        if any("recommended" in line.lower() for line in body):
            problems.append(f"R4: {heading}: the section marks an option as recommended")
        if NOT_ASKED in (fields.get("header"), fields.get("question"), fields.get("asked")):
            problems.append(f"R4: {heading}: an answered section still reads {NOT_ASKED}")
        if fields.get("notes") == NOT_RULED:
            problems.append(f"R4: {heading}: an answered section still reads {NOT_RULED}")
    return problems


def _r5_notes_lines(parsed: dict[str, Any]) -> list[str]:
    found, problems = _parse_findings(parsed["findings"])
    for heading, name, number, body in parsed["sections"]:
        fields, _ = _fields(body)
        notes = fields.get("notes")
        if not _is_answered(fields) or notes in (None, "none"):
            continue
        match = SEE_LINE.fullmatch(notes)
        if not match or int(match.group(1)) != number:
            problems.append(f"R5: {heading}: the notes line {notes!r} is neither none nor a see")
            continue
        ordinal = int(match.group(2))
        if not any(
            item["fact"] == name and item["ordinal"] == ordinal and item["kind"] == KIND_NOTES
            for item in found
        ):
            problems.append(f"R5: {heading}: the notes line names no notes finding")
    return problems


def _r5_unreferenced(parsed: dict[str, Any]) -> list[str]:
    found, _ = _parse_findings(parsed["findings"])
    counts: dict[tuple[str, int], int] = {}
    for _heading, name, number, body in parsed["sections"]:
        fields, _ = _fields(body)
        notes = fields.get("notes")
        if not _is_answered(fields) or notes is None:
            continue
        match = SEE_LINE.fullmatch(notes)
        if match and int(match.group(1)) == number:
            key = (name, int(match.group(2)))
            counts[key] = counts.get(key, 0) + 1
    problems: list[str] = []
    for item in found:
        label = f"F60-0{item['number']}-{item['ordinal']}"
        count = counts.get((item["fact"], item["ordinal"]), 0)
        if count > 1:
            problems.append(f"R5: {label} is referenced twice")
        elif count == 0 and item["kind"] == KIND_NOTES:
            problems.append(f"R5: {label} is a notes finding no section references")
    return problems


def _rule_r5(parsed: dict[str, Any]) -> list[str]:
    return _r5_notes_lines(parsed) + _r5_unreferenced(parsed)


def _rule_r6(parsed: dict[str, Any]) -> list[str]:
    problems: list[str] = []
    for heading, name, _number, body in parsed["sections"]:
        fields, bullets = _fields(body)
        if not _is_answered(fields) or name not in FACTS:
            continue
        want = questions.question_for(_doc(), name)
        if fields.get("header") != want["header"]:
            problems.append(f"R6: {heading}: the header differs from the generator")
        if fields.get("question") != want["question"]:
            problems.append(f"R6: {heading}: the question differs from the generator")
        matches = [BULLET.fullmatch(bullet) for bullet in bullets]
        if len(matches) == 3 and None not in matches:
            options = want["options"]
            assert isinstance(options, list)
            for match, option in zip(matches, options, strict=True):
                assert match is not None
                if match.group(2) != option["description"]:
                    problems.append(f"R6: {heading}: an option description differs")
    return problems


def _rule_r7(parsed: dict[str, Any]) -> list[str]:
    problems: list[str] = []
    if parsed["what"] != ["", WHAT_THIS_IS, ""]:
        problems.append("R7: the What this record is body is not the pinned paragraph")
    for heading, _name, _number, body in parsed["sections"]:
        fields, _ = _fields(body)
        if _is_answered(fields) and fields.get("asked") != PROVENANCE:
            problems.append(f"R7: {heading}: the Asked value is not the pinned provenance")
    return problems


RULING_RULES: Final[dict[str, Callable[[dict[str, Any]], list[str]]]] = {
    "R1": _rule_r1,
    "R2": _rule_r2,
    "R3": _rule_r3,
    "R4": _rule_r4,
    "R5": _rule_r5,
    "R6": _rule_r6,
    "R7": _rule_r7,
}


def ruling_problems(text: str) -> list[str]:
    """Run every rule in table order; no rule masks another."""
    parsed = parse_ruling(text)
    problems: list[str] = []
    for rule in list(RULING_RULES.values()):
        problems.extend(rule(parsed))
    return problems


def state_of(text: str) -> str:
    """INVALID, or UNASKED, PARTIAL or COMPLETE from the eight selected lines only."""
    if ruling_problems(text):
        return "INVALID"
    answered = sum(1 for state in fact_states(text).values() if state is not None)
    if answered == 0:
        return "UNASKED"
    return "COMPLETE" if answered == len(FACTS) else "PARTIAL"


def section_block(text: str, fact: str) -> str:
    """The exact substring of one fact's section, heading through its trailing blank line."""
    lines = text.split("\n")[:-1]
    heads = _heads(lines)
    heading = f"## F60-0{FACTS.index(fact) + 1} -- {fact}"
    start = next(index for index in heads if lines[index] == heading)
    end = next((index for index in heads if index > start), len(lines))
    return "\n".join(lines[start:end]) + "\n"


def _form(*answers: tuple[str, str, str]) -> str:
    text = skeleton_text()
    for fact, selected, notes in answers:
        text = record_answer(text, fact, **asked(fact), selected=selected, notes=notes)
    return text


def _all(state: str) -> str:
    return _form(*[(fact, state, "none") for fact in FACTS])


def _full() -> str:
    return _form(*[(fact, questions.STATES[i % 3], "none") for i, fact in enumerate(FACTS)])


def _with_findings() -> str:
    answers = [(fact, "UNKNOWN", "none") for fact in FACTS if fact not in ("owner", "tier")]
    answers += [("owner", "UNKNOWN", "two owners"), ("tier", OTHER, "it depends")]
    return _form(*answers)


def _has_tag(problems: list[str], tag: str) -> bool:
    return any(problem.startswith(tag + ":") for problem in problems)


def _assert_rule_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tag: str, control: str, mutant: str
) -> None:
    assert not _has_tag(ruling_problems(control), tag)
    assert mutant != control
    assert _has_tag(ruling_problems(mutant), tag)
    with monkeypatch.context() as patch:
        patch.setitem(RULING_RULES, tag, lambda parsed: [])
        assert not _has_tag(ruling_problems(mutant), tag)
    assert _has_tag(ruling_problems(mutant), tag)


def test_the_fact_headings_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    control = _full()
    block = section_block(control, "contains_customer_data")
    mutant = control.replace(block, block + block, 1)
    _assert_rule_load_bearing(monkeypatch, "R1", control, mutant)


def test_the_section_lines_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    control = _full()
    line = f'{SELECTED_K}"KNOWN_TRUE"\n'
    assert line in control
    _assert_rule_load_bearing(monkeypatch, "R2", control, control.replace(line, line + line, 1))


def test_the_selected_state_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    control = _full()
    mutant = control.replace('"KNOWN_FALSE"', '"known_false"', 1)
    _assert_rule_load_bearing(monkeypatch, "R3", control, mutant)


def test_the_options_block_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    control = _full()
    mutant = control.replace("- `KNOWN_TRUE`", "- `KNOWN_TRUE (Recommended)`", 1)
    _assert_rule_load_bearing(monkeypatch, "R4", control, mutant)


def test_the_findings_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    control = _with_findings()
    assert "-- `tier`, " in control
    mutant = control.replace("-- `tier`, ", "-- `tierx`, ", 1)
    _assert_rule_load_bearing(monkeypatch, "R5", control, mutant)


def test_the_question_as_asked_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    control = _full()
    mutant = control.replace("Which state is this fact", "Which stage is this fact", 1)
    _assert_rule_load_bearing(monkeypatch, "R6", control, mutant)


def test_the_provenance_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    control = _full()
    mutant = control.replace(PROVENANCE, PROVENANCE[:-1], 1)
    _assert_rule_load_bearing(monkeypatch, "R7", control, mutant)


def test_the_ruling_rules_table_is_exactly_r1_to_r7() -> None:
    assert tuple(RULING_RULES) == ("R1", "R2", "R3", "R4", "R5", "R6", "R7")


def _one(fact: str) -> Callable[[], str]:
    return lambda: _form((fact, "KNOWN_TRUE", "none"))


def _dup() -> str:
    text = _all("UNKNOWN")
    block = section_block(text, "internet_exposed")
    return text.replace(block, block + block, 1)


def _drop() -> str:
    text = _all("UNKNOWN")
    return text.replace(section_block(text, "data_classification"), "", 1)


def _edit_question() -> str:
    return _all("UNKNOWN").replace("Which state is this fact", "Which stage is this fact", 1)


def _recommend() -> str:
    return _all("UNKNOWN").replace("- `KNOWN_TRUE`", "- `KNOWN_TRUE (Recommended)`", 1)


RehearsalCase = tuple[str, Callable[[], str], str, frozenset[str], int | None]
REHEARSAL: Final[tuple[RehearsalCase, ...]] = (
    ("skeleton", skeleton_text, "UNASKED", frozenset(), 0),
    *[
        (f"one_F60-0{n}", _one(fact), "PARTIAL", frozenset(), 0)
        for n, fact in enumerate(FACTS, start=1)
    ],
    ("all_known_true", lambda: _all("KNOWN_TRUE"), "COMPLETE", frozenset(), 0),
    ("all_known_false", lambda: _all("KNOWN_FALSE"), "COMPLETE", frozenset(), 0),
    ("all_unknown", lambda: _all("UNKNOWN"), "COMPLETE", frozenset(), 0),
    (
        "mixed",
        lambda: _form(
            *[
                (
                    fact,
                    {"production": "KNOWN_FALSE", "ai_enabled": "KNOWN_TRUE"}.get(fact, "UNKNOWN"),
                    "none",
                )
                for fact in FACTS
            ]
        ),
        "COMPLETE",
        frozenset(),
        0,
    ),
    ("other_only", lambda: _form(("tier", OTHER, "it depends")), "UNASKED", frozenset(), 1),
    (
        "other_then_state",
        lambda: _form(("tier", OTHER, "it depends"), ("tier", "UNKNOWN", "none")),
        "PARTIAL",
        frozenset(),
        1,
    ),
    (
        "notes_with_state",
        lambda: _form(("owner", "UNKNOWN", "two owners")),
        "PARTIAL",
        frozenset(),
        1,
    ),
    ("duplicate_section", _dup, "INVALID", frozenset({"R1"}), None),
    ("missing_section", _drop, "INVALID", frozenset({"R1"}), None),
    ("edited_question", _edit_question, "INVALID", frozenset({"R6"}), None),
    ("recommended_label", _recommend, "INVALID", frozenset({"R4"}), None),
)


@pytest.mark.parametrize(
    ("build", "state", "tags", "count"),
    [pytest.param(*case[1:], id=case[0]) for case in REHEARSAL],
)
def test_the_ruling_rehearsal(
    build: Callable[[], str], state: str, tags: frozenset[str], count: int | None
) -> None:
    text = build()
    assert state_of(text) == state
    assert {problem.split(":")[0] for problem in ruling_problems(text)} == set(tags)
    if count is not None:
        assert len(_parse_findings(parse_ruling(text)["findings"])[0]) == count


def test_the_rehearsal_has_the_pre_registered_twenty_cases() -> None:
    assert len(REHEARSAL) == 20
    assert len({case[0] for case in REHEARSAL}) == 20


def test_the_mixed_rehearsal_reads_back_its_states() -> None:
    mixed = next(case for case in REHEARSAL if case[0] == "mixed")[1]()
    states = fact_states(mixed)
    assert states["production"] == "KNOWN_FALSE"
    assert states["ai_enabled"] == "KNOWN_TRUE"
    assert {states[f] for f in FACTS if f not in ("production", "ai_enabled")} == {"UNKNOWN"}


def test_a_free_text_answer_never_maps_to_a_state() -> None:
    texts = ("KNOWN_TRUE", "known true", "True", "yes", "KNOWN_FALSE (Recommended)", "UNKNOWN")
    for text in texts:
        form = _form(("tier", OTHER, text))
        assert set(fact_states(form).values()) == {None}
        assert state_of(form) == "UNASKED"
        found, problems = _parse_findings(parse_ruling(form)["findings"])
        assert problems == []
        assert [item["text"] for item in found] == [text]
        assert found[0]["kind"] == KIND_OTHER
    fenced = "a ``` b\n````\n## Findings"
    form = _form(("tier", OTHER, fenced))
    assert ruling_problems(form) == []
    assert _parse_findings(parse_ruling(form)["findings"])[0][0]["text"] == fenced


def test_record_answer_refuses_to_overwrite_an_answered_fact() -> None:
    text = _form(("production", "KNOWN_FALSE", "none"))
    with pytest.raises(ValueError):
        record_answer(text, "production", **asked("production"), selected="UNKNOWN", notes="none")
    with pytest.raises(ValueError):
        record_answer(text, "production", **asked("production"), selected=OTHER, notes="x")


def test_record_answer_refuses_an_unknown_label() -> None:
    text = skeleton_text()
    for label in ("known_true", "True", "KNOWN_TRUE (Recommended)", "UNKNOWN ", "", "yes"):
        with pytest.raises(ValueError):
            record_answer(text, "owner", **asked("owner"), selected=label, notes="none")
    for notes in ("", "none"):
        with pytest.raises(ValueError):
            record_answer(text, "owner", **asked("owner"), selected=OTHER, notes=notes)
    with pytest.raises(ValueError):
        record_answer(text, "tierx", **asked("owner"), selected="UNKNOWN", notes="none")


def test_a_partial_ruling_fills_only_the_facts_it_names() -> None:
    skeleton = skeleton_text()
    partial = _form(("production", "KNOWN_FALSE", "none"), ("ai_enabled", "KNOWN_TRUE", "none"))
    for fact in FACTS:
        if fact in ("production", "ai_enabled"):
            assert section_block(partial, fact) != section_block(skeleton, fact)
        else:
            assert section_block(partial, fact) == section_block(skeleton, fact)
    states = fact_states(partial)
    assert states["production"] == "KNOWN_FALSE" and states["ai_enabled"] == "KNOWN_TRUE"
    assert sum(1 for value in states.values() if value is not None) == 2
    assert state_of(partial) == "PARTIAL"


def test_the_ask_files_equal_the_question_sheet(tmp_path: Path) -> None:
    write_ask_files(tmp_path)
    for number, fact in enumerate(FACTS, start=1):
        data = (tmp_path / f"60-06-ask-F60-0{number}.json").read_bytes()
        assert json.loads(data.decode("utf-8")) == questions.question_for(_doc(), fact)
    assert len(list(tmp_path.glob("60-06-ask-F60-0*.json"))) == 8


def test_the_committed_ruling_record_has_no_problems() -> None:
    assert ruling_problems(RULING_FILE.read_bytes().decode("utf-8")) == []


def test_the_committed_ruling_record_is_unasked_partial_or_complete() -> None:
    assert state_of(RULING_FILE.read_bytes().decode("utf-8")) != "INVALID"


def test_the_ruling_on_disk_is_the_committed_blob() -> None:
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    blob = blob_at_commit(head, RULING_PATH, repository_root=REPO_ROOT)
    assert blob is not None
    disk = RULING_FILE.read_bytes()
    assert reader.read_blob_bytes(blob, repository_root=REPO_ROOT) == disk


def render_record(ruling_text: str) -> bytes:
    """The only writer of the record bytes; the facts come only from fact_states."""
    if state_of(ruling_text) != "COMPLETE":
        raise ValueError("the ruling is not COMPLETE; no record is rendered")
    states = fact_states(ruling_text)
    record = {
        "schema_version": "1.0.0",
        "target": {"repository": REPOSITORY, "commit": COMMIT},
        "ruling_record": RULING_PATH,
        "facts": {fact: states[fact] for fact in FACTS},
    }
    return (json.dumps(record, indent=2, ensure_ascii=True) + "\n").encode("utf-8")


def write_record() -> None:
    """The plan 60-07 writer: renders from the ruling on disk, never overwrites other bytes."""
    data = render_record(RULING_FILE.read_bytes().decode("utf-8"))
    if RECORD_PATH.exists():
        if RECORD_PATH.read_bytes() != data:
            raise ValueError("the record exists with other bytes")
        print("RECORD_UNCHANGED")
        return
    _atomic_write(RECORD_PATH, data)
    print("RECORD_WRITTEN " + hashlib.sha256(data).hexdigest())


def _rule_r8(ruling_text: str, record: bytes | None) -> list[str]:
    state = state_of(ruling_text)
    if state == "INVALID":
        return ["R8: the ruling record is INVALID"]
    if state == "COMPLETE" and record is None:
        return ["R8: the ruling is COMPLETE but the record is absent"]
    if state != "COMPLETE" and record is not None:
        return [f"R8: the ruling is {state} but a record exists"]
    if record is None:
        return []
    try:
        parsed = json.loads(record.decode("utf-8"))
    except ValueError as error:
        return [f"R8: the record is not JSON: {error}"]
    validator = Draft202012Validator(load_schema())
    problems = [f"R8: schema: {error.message}" for error in validator.iter_errors(parsed)]
    facts = parsed.get("facts") if isinstance(parsed, dict) else None
    if facts != fact_states(ruling_text):
        problems.append("R8: the record facts differ from the ruling's selected values")
    return problems


def _rule_r9(ruling_text: str, record: bytes | None) -> list[str]:
    if record is None or state_of(ruling_text) != "COMPLETE":
        return []
    if record != render_record(ruling_text):
        return ["R9: the record bytes differ from render_record(ruling)"]
    return []


RECORD_RULES: Final[dict[str, Callable[[str, bytes | None], list[str]]]] = {
    "R8": _rule_r8,
    "R9": _rule_r9,
}


def record_problems(ruling_text: str, record: bytes | None) -> list[str]:
    """Run every record rule in table order; no rule masks another."""
    problems: list[str] = []
    for rule in list(RECORD_RULES.values()):
        problems.extend(rule(ruling_text, record))
    return problems


def _assert_record_rule_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tag: str, ruling: str, control: bytes, mutant: bytes
) -> None:
    assert not _has_tag(record_problems(ruling, control), tag)
    assert mutant != control
    assert _has_tag(record_problems(ruling, mutant), tag)
    with monkeypatch.context() as patch:
        patch.setitem(RECORD_RULES, tag, lambda *args: [])
        assert not _has_tag(record_problems(ruling, mutant), tag)
    assert _has_tag(record_problems(ruling, mutant), tag)


def test_the_record_coupling_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    ruling = _all("UNKNOWN")
    control = render_record(ruling)
    old = b'"tier": "UNKNOWN"'
    assert old in control
    mutant = control.replace(old, b'"tier": "KNOWN_TRUE"', 1)
    _assert_record_rule_load_bearing(monkeypatch, "R8", ruling, control, mutant)


def test_the_record_bytes_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    ruling = _all("UNKNOWN")
    control = render_record(ruling)
    mutant = control.replace(b"\n", b"\r\n")
    assert not _has_tag(record_problems(ruling, mutant), "R8")
    _assert_record_rule_load_bearing(monkeypatch, "R9", ruling, control, mutant)


def test_the_record_rules_table_is_exactly_r8_r9() -> None:
    assert tuple(RECORD_RULES) == ("R8", "R9")


def _rendered() -> bytes:
    return render_record(_all("UNKNOWN"))


def _record_one_value_changed() -> bytes:
    return _rendered().replace(b'"tier": "UNKNOWN"', b'"tier": "KNOWN_TRUE"', 1)


def _record_keys_reordered() -> bytes:
    parsed = json.loads(_rendered().decode("utf-8"))
    swapped = {key: parsed[key] for key in ("target", "schema_version", "ruling_record", "facts")}
    return (json.dumps(swapped, indent=2, ensure_ascii=True) + "\n").encode("utf-8")


def _record_wrong_ruling_path() -> bytes:
    other = RULING_PATH.replace("60-EFACT02-RULING.md", "60-EFACT02-RULING-COPY.md")
    assert other != RULING_PATH
    return _rendered().replace(RULING_PATH.encode("utf-8"), other.encode("utf-8"), 1)


def _record_extra_key() -> bytes:
    parsed = json.loads(_rendered().decode("utf-8"))
    parsed["owner_name"] = "someone"
    return (json.dumps(parsed, indent=2, ensure_ascii=True) + "\n").encode("utf-8")


CouplingCase = tuple[str, Callable[[], str], Callable[[], bytes | None], frozenset[str]]
COUPLING: Final[tuple[CouplingCase, ...]] = (
    ("unasked_no_record", skeleton_text, lambda: None, frozenset()),
    ("unasked_with_record", skeleton_text, _rendered, frozenset({"R8"})),
    ("partial_no_record", _one("owner"), lambda: None, frozenset()),
    ("partial_with_record", _one("owner"), _rendered, frozenset({"R8"})),
    ("complete_no_record", lambda: _all("UNKNOWN"), lambda: None, frozenset({"R8"})),
    ("complete_rendered_record", lambda: _all("UNKNOWN"), _rendered, frozenset()),
    (
        "complete_record_one_value_changed",
        lambda: _all("UNKNOWN"),
        _record_one_value_changed,
        frozenset({"R8", "R9"}),
    ),
    (
        "complete_record_crlf",
        lambda: _all("UNKNOWN"),
        lambda: _rendered().replace(b"\n", b"\r\n"),
        frozenset({"R9"}),
    ),
    (
        "complete_record_keys_reordered",
        lambda: _all("UNKNOWN"),
        _record_keys_reordered,
        frozenset({"R9"}),
    ),
    (
        "complete_record_wrong_ruling_path",
        lambda: _all("UNKNOWN"),
        _record_wrong_ruling_path,
        frozenset({"R9"}),
    ),
    (
        "complete_record_extra_key",
        lambda: _all("UNKNOWN"),
        _record_extra_key,
        frozenset({"R8", "R9"}),
    ),
)


@pytest.mark.parametrize(
    ("ruling", "record", "tags"),
    [pytest.param(*case[1:], id=case[0]) for case in COUPLING],
)
def test_the_record_coupling_rehearsal(
    ruling: Callable[[], str], record: Callable[[], bytes | None], tags: frozenset[str]
) -> None:
    problems = record_problems(ruling(), record())
    assert {problem.split(":")[0] for problem in problems} == set(tags)


def test_the_coupling_rehearsal_has_the_pre_registered_eleven_cases() -> None:
    assert len(COUPLING) == 11
    assert len({case[0] for case in COUPLING}) == 11


def test_render_record_refuses_a_ruling_that_is_not_complete() -> None:
    forms = [skeleton_text()]
    forms += [_one(fact)() for fact in FACTS]
    forms.append(_edit_question())
    for form in forms:
        with pytest.raises(ValueError):
            render_record(form)
    assert state_of(forms[-1]) == "INVALID"


def test_every_rendered_record_validates_against_the_schema() -> None:
    validator = Draft202012Validator(load_schema())
    mixed = next(case for case in REHEARSAL if case[0] == "mixed")[1]()
    for ruling in (_all("KNOWN_TRUE"), _all("KNOWN_FALSE"), _all("UNKNOWN"), mixed):
        data = render_record(ruling)
        assert list(validator.iter_errors(json.loads(data.decode("utf-8")))) == []
        assert data.endswith(b"\n") and b"\r" not in data


def test_the_record_names_the_target_and_the_ruling() -> None:
    parsed = json.loads(_rendered().decode("utf-8"))
    assert list(parsed) == ["schema_version", "target", "ruling_record", "facts"]
    assert parsed["target"] == {"repository": REPOSITORY, "commit": COMMIT}
    assert parsed["ruling_record"] == RULING_PATH
    assert (REPO_ROOT / parsed["ruling_record"]).is_file()


def _record_disk_bytes() -> bytes | None:
    return RECORD_PATH.read_bytes() if RECORD_PATH.exists() else None


def test_the_committed_record_matches_the_ruling() -> None:
    ruling = RULING_FILE.read_bytes().decode("utf-8")
    assert record_problems(ruling, _record_disk_bytes()) == []


def test_the_record_presence_matches_head() -> None:
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    blob = blob_at_commit(head, RECORD_REL, repository_root=REPO_ROOT)
    disk = _record_disk_bytes()
    if state_of(RULING_FILE.read_bytes().decode("utf-8")) == "COMPLETE":
        assert blob is not None and disk is not None
        assert reader.read_blob_bytes(blob, repository_root=REPO_ROOT) == disk
    else:
        assert blob is None
        assert disk is None


def test_the_module_never_bypasses_a_check() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    tokens = ("pytest." + "sk" + "ip", "sk" + "ipif", "importorsk" + "ip", "x" + "fail")
    for token in tokens:
        assert token not in source, token


# ---------------------------------------------------------------------------------------------
# Plan 60-10 (R60E-01): the transcription rules T1-T3 (WR60-01, WR60-04), the narrowed
# provenance, and the unreferenced-notes half of R5 (WR60-05). Fixture-only: temp files; nothing
# here rules a fact or writes the committed ruling record.
# ---------------------------------------------------------------------------------------------


def _assert_transcription_rule_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
    tag: str,
    control: tuple[str, str, str],
    mutant: tuple[str, str, str],
) -> None:
    assert not _has_tag(transcription_problems(*control), tag)
    assert mutant != control
    assert _has_tag(transcription_problems(*mutant), tag)
    with monkeypatch.context() as patch:
        patch.setitem(TRANSCRIPTION_RULES, tag, lambda *args: [])
        assert not _has_tag(transcription_problems(*mutant), tag)
    assert _has_tag(transcription_problems(*mutant), tag)


def test_the_selected_label_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    control = ("KNOWN_FALSE", "none", "KNOWN_FALSE")
    mutant = ("KNOWN_FALSE", "none", "known false")
    _assert_transcription_rule_load_bearing(monkeypatch, "T1", control, mutant)


def test_the_other_text_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    control = ("Other", "none", "it depends")
    mutant = ("Other", "none", "")
    _assert_transcription_rule_load_bearing(monkeypatch, "T2", control, mutant)


def test_the_notes_form_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    control = ("UNKNOWN", "none", "UNKNOWN")
    mutant = ("UNKNOWN", "none\n", "UNKNOWN")
    _assert_transcription_rule_load_bearing(monkeypatch, "T3", control, mutant)


def test_the_transcription_rules_table_is_exactly_t1_to_t3() -> None:
    assert tuple(TRANSCRIPTION_RULES) == ("T1", "T2", "T3")
    assert transcription_problems("Other", "none", "KNOWN_FALSE") == []
    assert transcription_problems("KNOWN_FALSE", "none", "KNOWN_FALSE") == []


def _apply(
    directory: Path, fact: str, selected: str, notes: str, answer: str, ruling: Path
) -> None:
    """Write the three small files and run apply_answer on a temp ruling file."""
    names = ("selected", "notes", "answer")
    for name, value in zip(names, (selected + "\n", notes, answer), strict=True):
        (directory / f"60-10-{name}.txt").write_bytes(value.encode("utf-8"))
    number = FACTS.index(fact) + 1
    apply_answer(
        fact,
        str(directory / f"60-06-ask-F60-0{number}.json"),
        str(directory / "60-10-selected.txt"),
        str(directory / "60-10-notes.txt"),
        str(directory / "60-10-answer.txt"),
        ruling_file=ruling,
    )


def _temp_ruling(directory: Path) -> Path:
    ruling = directory / "ruling.md"
    ruling.write_bytes(skeleton_text().encode("utf-8"))
    write_ask_files(directory)
    return ruling


def _findings_of(ruling: Path) -> list[dict[str, Any]]:
    text = ruling.read_bytes().decode("utf-8")
    return _parse_findings(parse_ruling(text)["findings"])[0]


def test_apply_answer_checks_the_selected_file_against_the_tool_answer(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    ruling = _temp_ruling(tmp_path)

    def states() -> dict[str, str | None]:
        return fact_states(ruling.read_bytes().decode("utf-8"))

    _apply(tmp_path, "tier", OTHER, "none", "KNOWN_FALSE", ruling)
    assert states()["tier"] is None
    found = _findings_of(ruling)
    assert [(item["kind"], item["text"]) for item in found] == [(KIND_OTHER, "KNOWN_FALSE")]

    _apply(tmp_path, "owner", "KNOWN_FALSE", "none", "KNOWN_FALSE", ruling)
    assert states()["owner"] == "KNOWN_FALSE"
    parsed = parse_ruling(ruling.read_bytes().decode("utf-8"))
    owner = next(body for _h, name, _n, body in parsed["sections"] if name == "owner")
    assert _fields(owner)[0]["asked"] == PROVENANCE

    capsys.readouterr()
    _apply(tmp_path, "production", "KNOWN_FALSE", "none", "known false", ruling)
    assert states()["production"] is None
    assert [item["text"] for item in _findings_of(ruling)][-1] == "known false"
    assert any(line.startswith("T1 production") for line in capsys.readouterr().out.split("\n"))

    mixed = "KNOWN_FALSE, only for the batch jobs"
    _apply(tmp_path, "contains_customer_data", "KNOWN_FALSE", "none", mixed, ruling)
    assert states()["contains_customer_data"] is None
    assert [item["text"] for item in _findings_of(ruling)][-1] == mixed

    count = len(_findings_of(ruling))
    _apply(tmp_path, "service_criticality", OTHER, "see the ops doc", "it depends", ruling)
    assert states()["service_criticality"] is None
    last = _findings_of(ruling)[count:]
    assert [(item["kind"], item["text"]) for item in last] == [
        (KIND_OTHER, "it depends"),
        (KIND_OTHER, "see the ops doc"),
    ]

    before = ruling.read_bytes()
    capsys.readouterr()
    _apply(tmp_path, "ai_enabled", OTHER, "none", "", ruling)
    assert any(line.startswith("T2 ai_enabled") for line in capsys.readouterr().out.split("\n"))
    assert ruling.read_bytes() == before


def test_apply_answer_refuses_a_notes_file_that_is_not_exactly_none_or_text(
    tmp_path: Path,
) -> None:
    ruling = _temp_ruling(tmp_path)
    before = ruling.read_bytes()
    bad = (
        ("owner", "UNKNOWN", "none\n", "UNKNOWN"),
        ("tier", OTHER, "none\n", "it depends"),
        ("tier", OTHER, "", "it depends"),
        ("tier", OTHER, "  \n", "it depends"),
        ("owner", "UNKNOWN", " none", "UNKNOWN"),
    )
    for fact, selected, notes, answer in bad:
        with pytest.raises(ValueError, match="T3:"):
            _apply(tmp_path, fact, selected, notes, answer, ruling)
        assert ruling.read_bytes() == before, (fact, notes)
    _apply(tmp_path, "owner", "UNKNOWN", "none", "UNKNOWN", ruling)
    text = ruling.read_bytes().decode("utf-8")
    parsed = parse_ruling(text)
    owner = next(body for _h, name, _n, body in parsed["sections"] if name == "owner")
    assert _fields(owner)[0]["notes"] == "none"
    assert _findings_of(ruling) == []
    _apply(tmp_path, "internet_exposed", "UNKNOWN", "two owners", "UNKNOWN", ruling)
    parsed = parse_ruling(ruling.read_bytes().decode("utf-8"))
    body = next(body for _h, name, _n, body in parsed["sections"] if name == "internet_exposed")
    assert _fields(body)[0]["notes"] == "see Finding F60-02-1"
    found = _findings_of(ruling)
    assert [(item["kind"], item["text"]) for item in found] == [(KIND_NOTES, "two owners")]


def test_the_provenance_names_where_each_field_came_from() -> None:
    for part in ("apply_answer", "ask file", "question_for (rule R6)", "rules T1-T3", "typed"):
        assert part in PROVENANCE, part
    assert "from the tool's own strings" not in PROVENANCE


def _orphan_form() -> str:
    text = _all("UNKNOWN")
    lines = text.split("\n")[:-1]
    lines, _ordinal = _add_finding(
        lines, lines.index(FINDINGS_HEADING), "owner", KIND_NOTES, "the owner is X"
    )
    return "\n".join(lines) + "\n"


def _twice_form() -> str:
    text = _form(("owner", "UNKNOWN", "two owners"))
    block = section_block(text, "owner")
    return text.replace(block, block + block, 1)


def _r5_problems(text: str) -> list[str]:
    return [problem for problem in ruling_problems(text) if problem.startswith("R5:")]


def test_the_unreferenced_notes_half_of_r5_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    orphan, twice = _orphan_form(), _twice_form()
    orphan_problem = "R5: F60-05-1 is a notes finding no section references"
    twice_problem = "R5: F60-05-1 is referenced twice"
    assert _r5_problems(_with_findings()) == []
    assert _r5_problems(orphan) == [orphan_problem]
    assert twice_problem in _r5_problems(twice)
    with monkeypatch.context() as patch:
        patch.setitem(RULING_RULES, "R5", _r5_notes_lines)
        assert _r5_problems(orphan) == []
        assert _r5_problems(twice) == []
    assert _r5_problems(orphan) == [orphan_problem]
    assert twice_problem in _r5_problems(twice)


def test_an_unreferenced_notes_finding_fails_r5_and_render_record_refuses() -> None:
    orphan = _orphan_form()
    assert state_of(orphan) == "INVALID"
    assert "R5" in {problem.split(":")[0] for problem in ruling_problems(orphan)}
    with pytest.raises(ValueError):
        render_record(orphan)


# ---------------------------------------------------------------------------------------------
# Plan 60-12 (R60E-02, R60E-04): WR60R2-01 a typed none is recorded and an empty answer is
# re-asked, on both paths, and neither raises; WR60R2-02 one LF rule for the selected and answer
# files. Fixture-only: temp files; nothing here rules a fact or writes the committed record.
# ---------------------------------------------------------------------------------------------


def test_apply_answer_records_a_typed_none_and_re_asks_an_empty_answer(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    ruling = _temp_ruling(tmp_path)

    def run(fact: str, selected: str, answer: str) -> tuple[list[str], bytes]:
        before = ruling.read_bytes()
        capsys.readouterr()
        _apply(tmp_path, fact, selected, "none", answer, ruling)
        return capsys.readouterr().out.split("\n"), before

    def state(fact: str) -> str | None:
        return fact_states(ruling.read_bytes().decode("utf-8"))[fact]

    def last() -> tuple[str, str]:
        item = _findings_of(ruling)[-1]
        return item["kind"], item["text"]

    out, _ = run("owner", OTHER, "none")
    assert state("owner") is None
    assert last() == (KIND_OTHER, "none")
    assert "ANSWERED owner Other" in out

    out, _ = run("tier", "KNOWN_FALSE", "none")
    assert state("tier") is None
    assert last() == (KIND_OTHER, "none")
    t1 = [i for i, line in enumerate(out) if line.startswith("T1 tier")]
    done = [i for i, line in enumerate(out) if line == "ANSWERED tier Other"]
    assert len(t1) == 1 and len(done) == 1 and t1[0] < done[0]

    for fact, selected in (("production", OTHER), ("contains_customer_data", "KNOWN_FALSE")):
        out, before = run(fact, selected, "")
        assert ruling.read_bytes() == before
        assert state(fact) is None
        assert any(line.startswith(f"T2 {fact}") for line in out)
        assert not any(line.startswith(("T1 ", "ANSWERED")) for line in out)

    out, before = run("internet_exposed", OTHER, "\n")
    assert ruling.read_bytes() == before
    assert any(line.startswith("T2 internet_exposed") for line in out)

    for fact, selected in (("service_criticality", OTHER), ("data_classification", "KNOWN_TRUE")):
        run(fact, selected, "  ")
        assert state(fact) is None
        assert last() == (KIND_OTHER, "  ")


def test_apply_answer_reads_the_selected_and_answer_files_the_same_way(tmp_path: Path) -> None:
    ruling = _temp_ruling(tmp_path)
    _apply(tmp_path, "production", "KNOWN_FALSE", "none", "KNOWN_FALSE\n", ruling)
    assert fact_states(ruling.read_bytes().decode("utf-8"))["production"] == "KNOWN_FALSE"
    assert _findings_of(ruling) == []
    _apply(tmp_path, "owner", "KNOWN_FALSE", "none", "KNOWN_FALSE\n\n", ruling)
    assert fact_states(ruling.read_bytes().decode("utf-8"))["owner"] is None
    assert [(item["kind"], item["text"]) for item in _findings_of(ruling)] == [
        (KIND_OTHER, "KNOWN_FALSE\n")
    ]


def test_the_empty_answer_on_the_t1_path_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    control = ("KNOWN_FALSE", "none", "KNOWN_FALSE")
    mutant = ("KNOWN_FALSE", "none", "")

    def other_only(selected: str, notes: str, answer: str) -> list[str]:
        return _rule_t2(OTHER, notes, answer) if selected == OTHER else []

    assert not _has_tag(transcription_problems(*control), "T2")
    assert _has_tag(transcription_problems(*mutant), "T2")
    with monkeypatch.context() as patch:
        patch.setitem(TRANSCRIPTION_RULES, "T2", other_only)
        assert not _has_tag(transcription_problems(*mutant), "T2")
    assert _has_tag(transcription_problems(*mutant), "T2")
