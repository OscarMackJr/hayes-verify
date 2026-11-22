"""
src/hayes_verify/ems_v2_decision_reader.py -- the EMS 2.0.3 decision reader (plan 61-01, EREAD-01).

It reads the vendored v2 authority copy and a target classification record as bytes and shows each
control's decision as published (E4): NO_RULE_WILL_BE_PUBLISHED is a decision (APPLICABLE for every
target), NOT_YET_DECIDED is undecided (APPLICABILITY_UNRESOLVED), and UNKNOWN never resolves to
NOT_APPLICABLE. Every result is looked up in the copy's own `not_applicable_semantics.resolution`
rows by (decision state, condition); no result is written here by hand. The per-control
`classification_prerequisites`, `classification_unknown_treatment` and
`default_applicability_result` are copied and shown, never applied (D61-01).

DR13 also refuses a copy whose five resolution rows differ from the 2.0.3 results held in its
check table, which is never used to build a result (R61G-01).

The core is a pure function over bytes (D61-04); only `load_inputs` touches the filesystem. On any
shape problem the whole read is refused with every problem listed, and no row is returned (D61-05).
The module is not wired into any evaluator, profile, run service or CLI (Q8). It rules on nothing.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Callable
from pathlib import Path
from typing import Final, NamedTuple

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

AUTHORITY_PATH: Final[str] = "docs/ems_v2/ems_v2_applicability_authority_2_0_3.json"
SIDECAR_PATH: Final[str] = AUTHORITY_PATH + ".git-blob"
RECORD_PATH: Final[str] = "docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json"
SCHEMA_PATH: Final[str] = "schemas/ems_v2_target_classification.schema.json"

DECISION_STATES: Final[tuple[str, ...]] = (
    "RULE_PUBLISHED",
    "NO_RULE_WILL_BE_PUBLISHED",
    "NOT_YET_DECIDED",
)
RULE_PUBLISHED: Final[str] = "RULE_PUBLISHED"
ALWAYS: Final[str] = "ALWAYS"
ALL_MET: Final[str] = "ALL_NAMED_FIELDS_KNOWN_AND_ALL_CONDITIONS_MET"
NOT_ALL_MET: Final[str] = "ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET"
ANY_UNKNOWN: Final[str] = "ANY_NAMED_FIELD_UNKNOWN"
REQUIRED_PAIRS: Final[tuple[tuple[str, str], ...]] = (
    ("NOT_YET_DECIDED", ALWAYS),
    ("NO_RULE_WILL_BE_PUBLISHED", ALWAYS),
    (RULE_PUBLISHED, ALL_MET),
    (RULE_PUBLISHED, NOT_ALL_MET),
    (RULE_PUBLISHED, ANY_UNKNOWN),
)
CONTROL_FIELDS: Final[tuple[str, ...]] = (
    "control_id",
    "control_name",
    "not_applicable_decision_state",
    "not_applicable_rule",
    "default_applicability_result",
    "classification_prerequisites",
    "classification_unknown_treatment",
)
STRING_CONTROL_FIELDS: Final[tuple[str, ...]] = (
    "control_id",
    "control_name",
    "default_applicability_result",
    "classification_unknown_treatment",
)
SEMANTICS_LISTS: Final[tuple[str, ...]] = (
    "decision_states",
    "resolution",
    "rule_condition_fields",
    "fields_not_usable_in_rules",
    "condition_states",
)
SEMANTICS_FLAGS: Final[tuple[str, ...]] = (
    "decision_state_governs_resolved_result",
    "unknown_is_never_not_applicable",
    "no_short_circuit",
    "unknown_is_not_not_applicable",
    "field_may_appear_once",
    "absence_of_evidence_is_not_not_applicable",
    "requires_explicit_controlled_rule",
    "per_control_default_describes_result_absent_a_decision",
)
CONDITION_STATES: Final[tuple[str, ...]] = ("KNOWN_TRUE", "KNOWN_FALSE")
CONDITION_COMBINATION: Final[str] = "ALL_CONDITIONS_MUST_MATCH"
RULE_KEYS: Final[tuple[str, ...]] = ("combination", "conditions")
# DR13's check table (R61G-01): the five 2.0.3 results, compared with the copy's rows by DR13 only.
# No result is ever built from it; every result is read from the copy's rows (D61-01).
EXPECTED_RESOLUTION: Final[dict[tuple[str, str], str]] = {
    ("NOT_YET_DECIDED", ALWAYS): "APPLICABILITY_UNRESOLVED",
    ("NO_RULE_WILL_BE_PUBLISHED", ALWAYS): "APPLICABLE",
    (RULE_PUBLISHED, ALL_MET): "NOT_APPLICABLE",
    (RULE_PUBLISHED, NOT_ALL_MET): "APPLICABLE",
    (RULE_PUBLISHED, ANY_UNKNOWN): "APPLICABILITY_UNRESOLVED",
}
HEX_DIGITS: Final[bytes] = b"0123456789abcdef"
# DR00 (WR61-06): the deepest nesting an input may have, the root value at level 1.
MAX_DEPTH: Final[int] = 32
# DR15 (CR61-03): the committed schema's own `$id` (a URL, not a result), and the reference
# keywords that must name a local `#` reference, so no validator ever retrieves anything.
SCHEMA_ID: Final[str] = (
    "https://hayes-verify.local/schemas/ems_v2_target_classification.schema.json"
)
REFERENCE_KEYS: Final[tuple[str, ...]] = ("$ref", "$dynamicRef", "$recursiveRef")


class DecisionReaderRefusal(ValueError):
    """The read is refused; `problems` lists every problem found (D61-05)."""

    def __init__(self, problems: list[str] | tuple[str, ...]) -> None:
        super().__init__("; ".join(problems))
        self.problems: tuple[str, ...] = tuple(problems)


class ReaderInputs(NamedTuple):
    authority_bytes: bytes
    sidecar_bytes: bytes
    record_bytes: bytes
    schema_bytes: bytes
    authority_path: str
    record_path: str


class Parsed(NamedTuple):
    inputs: ReaderInputs
    doc: dict
    record: dict
    schema: dict


class Decision(NamedTuple):
    control_id: str
    control_name: str
    decision_state: str
    result: str
    resolution_condition: str
    not_applicable_rule: str
    default_applicability_result: str


class DecisionRead(NamedTuple):
    authority_path: str
    authority_blob: str
    authority_id: str
    authority_version: str
    record_path: str
    target_repository: str
    target_commit: str
    facts: tuple[tuple[str, str], ...]
    prerequisites: tuple[str, ...]
    unknown_treatment: str
    state_counts: tuple[tuple[str, int], ...]
    result_counts: tuple[tuple[str, int], ...]
    decisions: tuple[Decision, ...]


def blob_id(data: bytes) -> str:
    """The git blob object id of `data` (sha1 over the `blob <len>\\0` header and the bytes)."""
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()


def _no_duplicate_keys(pairs: list[tuple[str, object]]) -> dict:
    """An object's pairs as a dict; a repeated key is refused, never collapsed (WR61-05)."""
    found: dict = {}
    for key, value in pairs:
        if key in found:
            raise ValueError(f"duplicate key {key!a}")
        found[key] = value
    return found


def _no_constant(name: str) -> object:
    """NaN, Infinity and -Infinity are not JSON; refused, never accepted (WR61-05)."""
    raise ValueError(f"the constant {name} is not JSON")


def _depth(value: object) -> int:
    """The nesting depth of a parsed value, the root at level 1 (an explicit stack, never
    recursion, WR61-06)."""
    deepest = 0
    stack: list[tuple[object, int]] = [(value, 1)]
    while stack:
        node, level = stack.pop()
        deepest = max(deepest, level)
        if isinstance(node, dict):
            stack.extend((child, level + 1) for child in node.values())
        elif isinstance(node, list):
            stack.extend((child, level + 1) for child in node)
    return deepest


def _parse_object(name: str, data: bytes) -> tuple[dict | None, list[str]]:
    try:
        text = data.decode("utf-8", errors="strict")
    except UnicodeDecodeError as error:
        return None, [f"DR00: {name}: not strict UTF-8 ({error.reason})"]
    try:
        value = json.loads(
            text, object_pairs_hook=_no_duplicate_keys, parse_constant=_no_constant
        )
    except RecursionError:
        return None, [f"DR00: {name}: nested too deeply to parse"]
    except ValueError as error:
        return None, [f"DR00: {name}: not JSON ({error})"]
    if not isinstance(value, dict):
        return None, [f"DR00: {name}: not a JSON object"]
    if _depth(value) > MAX_DEPTH:
        return None, [f"DR00: {name}: nested deeper than {MAX_DEPTH} levels"]
    return value, []


def _class_name_text(kind: type) -> str:
    """DR00 (WR61R4-01): the class of a refused argument, named in its problem as one ASCII line
    with no code of its metaclass run. For a class whose metaclass is exactly `type`, `type`'s own
    `__name__` is read, which no class can replace, and copied into an exact str with
    `str.__str__`, since it may be a str subclass whose `__repr__` raises or holds a line break.
    Any other metaclass decides what a read of a class attribute runs, so the class is named by
    `type.__repr__`, which reads the class's own slots, never the metaclass's `__name__` or
    `__repr__`; it returns an exact str, and `!a` escapes a line break its module or qualified
    name may hold."""
    if type(kind) is not type:
        return f"{type.__repr__(kind)!a}"
    return f"{str.__str__(kind.__name__)!a}"


def _input_container_problems(inputs: object) -> list[str]:
    """DR00 (WR61R3-01, CR61R3-01): the argument is exactly a `ReaderInputs`, checked before any
    field is read. An object of another type has no fields to read, and a subclass could define a
    field as a property that answers a later read differently: both are refused, never read.
    An exact `ReaderInputs` built with another number of slots (`tuple.__new__`) is refused too,
    since a field read would raise IndexError (WR61R3-01)."""
    if type(inputs) is not ReaderInputs:
        return [f"DR00: inputs is not a ReaderInputs ({_class_name_text(type(inputs))})"]
    if len(inputs) != len(ReaderInputs._fields):
        return [f"DR00: inputs holds {len(inputs)} fields, not {len(ReaderInputs._fields)}"]
    return []


def _input_type_problems(inputs: ReaderInputs) -> list[str]:
    """DR00 (WR61R2-03): the four byte fields are exactly bytes and the two paths exactly str.
    `ReaderInputs` is public and a NamedTuple checks no type, so this runs before anything is
    read: a path that is not a str could forge a header line, and other data could raise."""
    fields = (
        ("authority_bytes", inputs.authority_bytes, bytes),
        ("sidecar_bytes", inputs.sidecar_bytes, bytes),
        ("record_bytes", inputs.record_bytes, bytes),
        ("schema_bytes", inputs.schema_bytes, bytes),
        ("authority_path", inputs.authority_path, str),
        ("record_path", inputs.record_path, str),
    )
    return [
        f"DR00: {name} is not {kind.__name__}"
        for name, value, kind in fields
        if type(value) is not kind
    ]


def parse_inputs(inputs: ReaderInputs) -> tuple[Parsed | None, list[str]]:
    """The container (`_input_container_problems`), then the field types (`_input_type_problems`),
    then strict UTF-8 and JSON object parse of the authority, record and schema bytes (DR00).

    Each field is read exactly once, into `snapshot`, a new exact `ReaderInputs`. Every later step,
    every rule and the read itself see only the snapshot, so no input can answer one way to a check
    and another way to the read (CR61R3-01)."""
    container_problems = _input_container_problems(inputs)
    if container_problems:
        return None, container_problems
    snapshot = ReaderInputs(
        authority_bytes=inputs.authority_bytes,
        sidecar_bytes=inputs.sidecar_bytes,
        record_bytes=inputs.record_bytes,
        schema_bytes=inputs.schema_bytes,
        authority_path=inputs.authority_path,
        record_path=inputs.record_path,
    )
    type_problems = _input_type_problems(snapshot)
    if type_problems:
        return None, type_problems
    doc, problems = _parse_object("authority", snapshot.authority_bytes)
    record, record_problems = _parse_object("record", snapshot.record_bytes)
    schema, schema_problems = _parse_object("schema", snapshot.schema_bytes)
    problems = problems + record_problems + schema_problems
    if doc is None or record is None or schema is None:
        return None, problems
    return Parsed(inputs=snapshot, doc=doc, record=record, schema=schema), []


def compact_rule(rule: object) -> str:
    """The copy's rule as compact JSON with sorted keys, or the word `none` for null."""
    if rule is None:
        return "none"
    return json.dumps(rule, sort_keys=True, separators=(",", ":"))


# --- shape helpers: each returns None when its shape is not met (the owning rule reports it) ---


def _semantics(parsed: Parsed) -> dict | None:
    value = parsed.doc.get("not_applicable_semantics")
    return value if isinstance(value, dict) else None


def _sem_list(parsed: Parsed, key: str) -> list | None:
    sem = _semantics(parsed)
    if sem is None:
        return None
    value = sem.get(key)
    return value if isinstance(value, list) else None


def _str_list(value: object) -> list[str] | None:
    if isinstance(value, list) and all(isinstance(item, str) for item in value):
        return value
    return None


def _controls(parsed: Parsed) -> list[dict] | None:
    """The controls, if they are a non-empty list of objects each holding the read fields typed."""
    controls = parsed.doc.get("controls")
    if not isinstance(controls, list) or not controls:
        return None
    for control in controls:
        if not isinstance(control, dict):
            return None
        if any(field not in control for field in CONTROL_FIELDS):
            return None
        if any(not isinstance(control[field], str) for field in STRING_CONTROL_FIELDS):
            return None
        if _str_list(control["classification_prerequisites"]) is None:
            return None
    return controls


def _conditions(rule: object) -> list[tuple[str, str]] | None:
    """The (field, state) pairs of a rule whose conditions are objects of exactly two strings."""
    if not isinstance(rule, dict):
        return None
    conditions = rule.get("conditions")
    if not isinstance(conditions, list):
        return None
    pairs: list[tuple[str, str]] = []
    for condition in conditions:
        if not isinstance(condition, dict) or sorted(condition) != ["field", "state"]:
            return None
        field, state = condition["field"], condition["state"]
        if not isinstance(field, str) or not isinstance(state, str):
            return None
        pairs.append((field, state))
    return pairs


def _published_rules(parsed: Parsed) -> list[tuple[str, list[tuple[str, str]]]]:
    """(control_id, conditions) for every RULE_PUBLISHED control whose rule has a readable shape."""
    controls = _controls(parsed)
    if controls is None:
        return []
    found: list[tuple[str, list[tuple[str, str]]]] = []
    for control in controls:
        if control["not_applicable_decision_state"] != RULE_PUBLISHED:
            continue
        pairs = _conditions(control["not_applicable_rule"])
        if pairs is not None:
            found.append((control["control_id"], pairs))
    return found


def _row_pair(row: object) -> tuple[str, str] | None:
    if not isinstance(row, dict):
        return None
    state, condition = row.get("decision_state"), row.get("condition")
    if isinstance(state, str) and isinstance(condition, str):
        return (state, condition)
    return None


def _reference_problems(schema: dict) -> list[str]:
    """Every reference keyword of the schema names a local `#` reference, and every `$id` is the
    committed schema's (CR61-03): walked with an explicit stack, sorted problems."""
    problems: list[str] = []
    stack: list[object] = [schema]
    while stack:
        node = stack.pop()
        if isinstance(node, list):
            stack.extend(node)
            continue
        if not isinstance(node, dict):
            continue
        for key, value in node.items():
            if key in REFERENCE_KEYS and not (isinstance(value, str) and value.startswith("#")):
                problems.append(
                    f"DR15: the schema holds {key} {value!a}, not a local '#' reference"
                )
            elif key == "$id" and value != SCHEMA_ID:
                problems.append(f"DR15: the schema holds $id {value!a}, not {SCHEMA_ID!a}")
            stack.append(value)
    return sorted(problems)


def _record_shape_problems(record: dict) -> list[str]:
    """The record shape the reader reads, whatever the schema says (WR61-03)."""
    problems: list[str] = []
    facts = record.get("facts")
    if not (
        isinstance(facts, dict)
        and all(isinstance(key, str) and isinstance(value, str) for key, value in facts.items())
    ):
        problems.append("DR15: the record's facts are not an object of string states")
    target = record.get("target")
    if not (
        isinstance(target, dict)
        and isinstance(target.get("repository"), str)
        and isinstance(target.get("commit"), str)
    ):
        problems.append("DR15: the record's target lacks a string repository and commit")
    return problems


def _schema_problems(schema: dict, record: dict) -> list[str]:
    """DR15 in three parts, every failure a DR15 problem: (1) the schema reference check
    `_reference_problems` first, and on any problem no validator is built, so jsonschema's
    remote-retrieving default registry is never reached (CR61-03); (2) the schema's own check,
    then the record against it; (3) the record shape `_record_shape_problems`, appended on every
    path so a permissive schema cannot let a malformed record through (WR61-03). Any exception
    the schema's own check raises, not only SchemaError, is a DR15 problem (WR61R2-01)."""
    shape = _record_shape_problems(record)
    references = _reference_problems(schema)
    if references:
        return references + shape
    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as error:
        return [f"DR15: the schema is not a valid 2020-12 schema ({error.message})"] + shape
    except Exception as error:  # noqa: BLE001 -- a rule is total: report, never raise
        return [f"DR15: the schema could not be checked ({type(error).__name__})"] + shape
    try:
        errors = sorted(
            Draft202012Validator(schema).iter_errors(record),
            key=lambda e: (str(list(e.path)), e.message),
        )
    except Exception as error:  # noqa: BLE001 -- a rule is total: report, never raise
        return [f"DR15: the record could not be validated ({type(error).__name__})"] + shape
    return [
        f"DR15: the record fails the schema at {list(error.path)!r}: {error.message}"
        for error in errors
    ] + shape


def _same(value: object, choices: list | tuple) -> bool:
    """Whole-value equality with one of `choices` (never a substring test)."""
    return any(value == choice for choice in choices)


# --- the refusal rules DR01..DR22 (each total: problems or [], never an exception) ---


def _dr01_semantics_keys(parsed: Parsed) -> list[str]:
    """The semantics keys the reader reads are present and typed."""
    problems: list[str] = []
    sem = _semantics(parsed)
    if sem is None:
        problems.append("DR01: not_applicable_semantics is not an object")
    else:
        problems.extend(
            f"DR01: not_applicable_semantics.{key} is not a list"
            for key in SEMANTICS_LISTS
            if not isinstance(sem.get(key), list)
        )
        if not isinstance(sem.get("condition_combination"), str):
            problems.append("DR01: not_applicable_semantics.condition_combination is not a string")
        minimum = sem.get("min_conditions")
        if isinstance(minimum, bool) or not isinstance(minimum, int) or minimum < 1:
            problems.append("DR01: not_applicable_semantics.min_conditions is not an int >= 1")
        problems.extend(
            f"DR01: not_applicable_semantics.{key} is not a boolean"
            for key in SEMANTICS_FLAGS
            if not isinstance(sem.get(key), bool)
        )
    vocabulary = _str_list(parsed.doc.get("applicability_vocabulary"))
    if vocabulary is None:
        problems.append("DR01: applicability_vocabulary is not a list of strings")
    else:
        # WR61-04: the view header lists one count per entry, so an entry may not repeat.
        repeated = sorted({entry for entry in vocabulary if vocabulary.count(entry) > 1})
        if repeated:
            problems.append(f"DR01: applicability_vocabulary repeats {repeated!a}")
    problems.extend(
        f"DR01: {key} is not a string"
        for key in ("authority_id", "version")
        if not isinstance(parsed.doc.get(key), str)
    )
    return problems


def _dr02_decision_states(parsed: Parsed) -> list[str]:
    """`decision_states` is exactly the three states the reader knows, and `condition_states`
    exactly the two known fact states (so UNKNOWN is never a known state, E4 rule 3)."""
    problems: list[str] = []
    states = _sem_list(parsed, "decision_states")
    if states is not None and states != list(DECISION_STATES):
        problems.append(f"DR02: decision_states is {states!r}, not {list(DECISION_STATES)!r}")
    known = _sem_list(parsed, "condition_states")
    if known is not None and known != list(CONDITION_STATES):
        problems.append(f"DR02: condition_states is {known!a}, not {list(CONDITION_STATES)!a}")
    return problems


def _dr03_state_outside_the_three(parsed: Parsed) -> list[str]:
    """Every control's decision state is one of `decision_states`."""
    states = _sem_list(parsed, "decision_states")
    controls = _controls(parsed)
    if states is None or controls is None:
        return []
    return [
        f"DR03: {control['control_id']} has not_applicable_decision_state "
        f"{control['not_applicable_decision_state']!a}, outside decision_states"
        for control in controls
        if not _same(control["not_applicable_decision_state"], states)
    ]


def _dr04_control_fields(parsed: Parsed) -> list[str]:
    """`controls` is a non-empty list of objects holding the seven read fields, typed."""
    controls = parsed.doc.get("controls")
    if not isinstance(controls, list):
        return ["DR04: controls is not a list"]
    if not controls:
        return ["DR04: controls is empty"]
    problems: list[str] = []
    for index, control in enumerate(controls):
        if not isinstance(control, dict):
            problems.append(f"DR04: controls[{index}] is not an object")
            continue
        missing = [field for field in CONTROL_FIELDS if field not in control]
        if missing:
            problems.append(f"DR04: controls[{index}] lacks {missing!r}")
        wrong = [
            field
            for field in STRING_CONTROL_FIELDS
            if field in control and not isinstance(control[field], str)
        ]
        prerequisites = control.get("classification_prerequisites")
        if "classification_prerequisites" in control and _str_list(prerequisites) is None:
            wrong.append("classification_prerequisites")
        if wrong:
            problems.append(f"DR04: controls[{index}] has ill-typed {wrong!r}")
    return problems


def _dr05_field_outside_condition_fields(parsed: Parsed) -> list[str]:
    """A published rule names only fields of `rule_condition_fields`."""
    fields = _sem_list(parsed, "rule_condition_fields")
    if fields is None:
        return []
    return [
        f"DR05: {control_id} names {field!a}, outside rule_condition_fields"
        for control_id, pairs in _published_rules(parsed)
        for field, _ in pairs
        if not _same(field, fields)
    ]


def _dr06_field_not_usable(parsed: Parsed) -> list[str]:
    """A published rule names no field of `fields_not_usable_in_rules`."""
    fields = _sem_list(parsed, "fields_not_usable_in_rules")
    if fields is None:
        return []
    return [
        f"DR06: {control_id} names {field!a}, which is not usable in rules"
        for control_id, pairs in _published_rules(parsed)
        for field, _ in pairs
        if _same(field, fields)
    ]


def _dr07_rule_shape(parsed: Parsed) -> list[str]:
    """A published rule is an object with the copy's combination and enough well-formed
    conditions."""
    sem = _semantics(parsed)
    controls = _controls(parsed)
    if sem is None or controls is None:
        return []
    combination = sem.get("condition_combination")
    minimum = sem.get("min_conditions")
    if not isinstance(combination, str) or isinstance(minimum, bool):
        return []
    if not isinstance(minimum, int):
        return []
    problems: list[str] = []
    if combination != CONDITION_COMBINATION:
        problems.append(
            f"DR07: condition_combination is {combination!a}, not {CONDITION_COMBINATION!a}"
        )
    for control in controls:
        if control["not_applicable_decision_state"] != RULE_PUBLISHED:
            continue
        control_id = control["control_id"]
        rule = control["not_applicable_rule"]
        if not isinstance(rule, dict):
            problems.append(f"DR07: {control_id} is RULE_PUBLISHED without a rule object")
            continue
        keys = sorted(rule)
        if keys != sorted(RULE_KEYS):
            problems.append(f"DR07: {control_id} rule has keys {keys!a}, not {list(RULE_KEYS)!a}")
        if rule.get("combination") != combination:
            problems.append(f"DR07: {control_id} has combination {rule.get('combination')!a}")
        pairs = _conditions(rule)
        if pairs is None:
            problems.append(
                f"DR07: {control_id} conditions are not a list of objects with exactly the "
                "string keys field and state"
            )
        elif len(pairs) < minimum:
            problems.append(f"DR07: {control_id} has {len(pairs)} conditions, fewer than {minimum}")
    return problems


def _dr08_repeated_field(parsed: Parsed) -> list[str]:
    """A field appears at most once within one rule."""
    problems: list[str] = []
    for control_id, pairs in _published_rules(parsed):
        names = [field for field, _ in pairs]
        repeated = sorted({field for field in names if names.count(field) > 1})
        if repeated:
            problems.append(f"DR08: {control_id} names {repeated!r} more than once")
    return problems


def _dr09_condition_state(parsed: Parsed) -> list[str]:
    """Every condition state is one of `condition_states`."""
    states = _sem_list(parsed, "condition_states")
    if states is None:
        return []
    return [
        f"DR09: {control_id} has condition state {state!a}, outside condition_states"
        for control_id, pairs in _published_rules(parsed)
        for _, state in pairs
        if not _same(state, states)
    ]


def _dr10_rule_without_publication(parsed: Parsed) -> list[str]:
    """Only a RULE_PUBLISHED control carries a rule."""
    controls = _controls(parsed)
    if controls is None:
        return []
    return [
        f"DR10: {control['control_id']} carries a rule without being RULE_PUBLISHED"
        for control in controls
        if control["not_applicable_decision_state"] != RULE_PUBLISHED
        and control["not_applicable_rule"] is not None
    ]


def _dr11_missing_resolution_row(parsed: Parsed) -> list[str]:
    """Each of the five required (decision_state, condition) pairs has a resolution row."""
    rows = _sem_list(parsed, "resolution")
    if rows is None:
        return []
    pairs = [_row_pair(row) for row in rows]
    return [
        f"DR11: no resolution row for {pair!r}"
        for pair in REQUIRED_PAIRS
        if not _same(pair, pairs)
    ]


def _dr12_extra_resolution_row(parsed: Parsed) -> list[str]:
    """No resolution pair is repeated, and every row's pair is one of the five required."""
    rows = _sem_list(parsed, "resolution")
    if rows is None:
        return []
    problems: list[str] = []
    seen: list[tuple[str, str]] = []
    for index, row in enumerate(rows):
        pair = _row_pair(row)
        if pair is None or not _same(pair, REQUIRED_PAIRS):
            problems.append(f"DR12: resolution[{index}] {pair!a} is not a required pair")
        elif _same(pair, seen):
            problems.append(f"DR12: resolution[{index}] repeats {pair!r}")
        else:
            seen.append(pair)
    return problems


def _dr13_resolution_result(parsed: Parsed) -> list[str]:
    """Every resolution row's result is one of `applicability_vocabulary`, and each required
    row's result is the 2.0.3 result of the check table `EXPECTED_RESOLUTION` (R61G-01). Every
    vocabulary entry a view header key can carry is one of those results too (WR61R2-02), so
    the header holds no `result_` line a row can never produce; an entry it cannot carry is
    DR20's."""
    rows = _sem_list(parsed, "resolution")
    vocabulary = _str_list(parsed.doc.get("applicability_vocabulary"))
    if rows is None or vocabulary is None:
        return []
    problems: list[str] = []
    for row in rows:
        pair = _row_pair(row)
        if pair is None:
            continue
        result = row.get("result")
        if not _same(result, vocabulary):
            problems.append(
                f"DR13: the {pair!r} row has result {result!a}, "
                "outside applicability_vocabulary"
            )
        if _same(pair, REQUIRED_PAIRS) and result != EXPECTED_RESOLUTION[pair]:
            problems.append(
                f"DR13: the {pair!r} row has result {result!a}, "
                f"not the 2.0.3 result {EXPECTED_RESOLUTION[pair]!a}"
            )
    expected = set(EXPECTED_RESOLUTION.values())
    problems.extend(
        f"DR13: applicability_vocabulary entry {entry!a} is not a 2.0.3 result"
        for entry in vocabulary
        if _header_key_ok(entry) and entry not in expected
    )
    return problems


def _dr14_semantics_flags(parsed: Parsed) -> list[str]:
    """The flags the reader relies on are exactly true."""
    sem = _semantics(parsed)
    if sem is None:
        return []
    return [
        f"DR14: not_applicable_semantics.{flag} is not true"
        for flag in SEMANTICS_FLAGS
        if isinstance(sem.get(flag), bool) and sem.get(flag) is not True
    ]


def _dr15_record_schema(parsed: Parsed) -> list[str]:
    """The record is valid against the target classification schema, itself a valid schema, in
    three parts: the schema reference check (no retrieval, CR61-03), the schema's own check and
    the record against it, and the record shape whatever the schema (WR61-03)."""
    return _schema_problems(parsed.schema, parsed.record)


def _dr16_control_order(parsed: Parsed) -> list[str]:
    """`control_id`s are strictly ascending (no repeat, no out-of-order pair)."""
    controls = _controls(parsed)
    if controls is None:
        return []
    ids = [control["control_id"] for control in controls]
    return [
        f"DR16: {first!a} is followed by {second!a}, not strictly ascending"
        for first, second in [(ids[i - 1], ids[i]) for i in range(1, len(ids))]
        if not first < second
    ]


def _sidecar_form(data: bytes) -> bool:
    """Exactly 40 lowercase hex characters then one LF."""
    return (
        len(data) == 41
        and data[40:] == b"\n"
        and all(HEX_DIGITS.count(byte) == 1 for byte in data[:40])
    )


def _dr17_sidecar_form(parsed: Parsed) -> list[str]:
    """The sidecar is exactly 40 lowercase hex characters then one LF."""
    if _sidecar_form(parsed.inputs.sidecar_bytes):
        return []
    return ["DR17: the sidecar is not exactly 40 lowercase hex characters then one LF"]


def _dr18_blob(parsed: Parsed) -> list[str]:
    """The blob id of the authority bytes is the one the sidecar names (DR17's form only)."""
    data = parsed.inputs.sidecar_bytes
    if not _sidecar_form(data):
        return []
    recorded = data[:40].decode("ascii")
    actual = blob_id(parsed.inputs.authority_bytes)
    if actual == recorded:
        return []
    return [f"DR18: the authority bytes are blob {actual}, the sidecar names {recorded}"]


def _dr19_uniform_prerequisites(parsed: Parsed) -> list[str]:
    """Every control carries the same prerequisites and the same unknown treatment."""
    controls = _controls(parsed)
    if controls is None:
        return []
    first = controls[0]
    problems: list[str] = []
    for control in controls[1:]:
        for field in ("classification_prerequisites", "classification_unknown_treatment"):
            if control[field] != first[field]:
                problems.append(
                    f"DR19: {control['control_id']} {field} differs from "
                    f"{first['control_id']}'s"
                )
    return problems


def _cell_text_ok(value: str) -> bool:
    return all(0x20 <= ord(char) <= 0x7E and char != "|" for char in value)


def _header_key_ok(value: str) -> bool:
    """A view header key: cell text that holds no ': ' either (DR20; DR13 leaves the rest to it)."""
    return _cell_text_ok(value) and ": " not in value


def _dr20_cell_text(parsed: Parsed) -> list[str]:
    """Every string `render_decision_view` writes is printable ASCII without `|`, refused and
    never escaped or normalised (WR61-04): each row cell; each header value (the two loader
    paths, `authority_id`, `version`, the target repository and commit, each fact state, the
    unknown treatment and each prerequisite, which may not hold ', ' as the header joins the
    list with it); and each header key (each fact name, and each `applicability_vocabulary`
    entry, which is also the result cell), which may not hold ': ' either. Each part reads only
    what it needs; a value that is not a string is left to DR00 (the two paths), DR01, DR04 or
    DR15."""
    controls = _controls(parsed)
    problems: list[str] = []
    for control in controls if controls is not None else []:
        cells = (
            ("control_id", control["control_id"]),
            ("control_name", control["control_name"]),
            ("decision_state", control["not_applicable_decision_state"]),
            ("default_applicability_result", control["default_applicability_result"]),
            ("not_applicable_rule", compact_rule(control["not_applicable_rule"])),
        )
        problems.extend(
            f"DR20: {control['control_id']!a} {name} holds a character a view cell "
            "cannot carry"
            for name, value in cells
            if isinstance(value, str) and not _cell_text_ok(value)
        )
    target = parsed.record.get("target")
    target = target if isinstance(target, dict) else {}
    facts = parsed.record.get("facts")
    facts = facts if isinstance(facts, dict) else {}
    values: list[tuple[str, object]] = [
        ("the authority path", parsed.inputs.authority_path),
        ("the record path", parsed.inputs.record_path),
        ("authority_id", parsed.doc.get("authority_id")),
        ("version", parsed.doc.get("version")),
        ("the target repository", target.get("repository")),
        ("the target commit", target.get("commit")),
    ]
    values.extend((f"the fact {name!a} state", state) for name, state in facts.items())
    keys: list[tuple[str, object]] = [("the fact name", name) for name in facts]
    vocabulary = _str_list(parsed.doc.get("applicability_vocabulary"))
    keys.extend(
        ("the applicability_vocabulary entry", entry)
        for entry in (vocabulary if vocabulary is not None else [])
    )
    if controls is not None:
        # DR19 makes the treatment and the prerequisites uniform; the header shows the first's.
        first = controls[0]
        values.append(
            ("classification_unknown_treatment", first["classification_unknown_treatment"])
        )
        prerequisites = first["classification_prerequisites"]
        values.extend(("a classification prerequisite", element) for element in prerequisites)
        problems.extend(
            f"DR20: the prerequisite {element!a} holds ', '"
            for element in prerequisites
            if ", " in element
        )
    problems.extend(
        f"DR20: {what} holds a character the view cannot carry"
        for what, value in values
        if isinstance(value, str) and not _cell_text_ok(value)
    )
    problems.extend(
        f"DR20: {what} {value!a} cannot be a view header key"
        for what, value in keys
        if isinstance(value, str) and not _header_key_ok(value)
    )
    return problems


def _dr21_cr_byte(parsed: Parsed) -> list[str]:
    """Neither the authority nor the record bytes hold a CR byte (refused, never normalised)."""
    problems: list[str] = []
    if parsed.inputs.authority_bytes.count(b"\r"):
        problems.append("DR21: the authority bytes hold a CR byte")
    if parsed.inputs.record_bytes.count(b"\r"):
        problems.append("DR21: the record bytes hold a CR byte")
    return problems


def _dr22_fact_presence(parsed: Parsed) -> list[str]:
    """Every rule condition field a published rule names is a fact of the record."""
    fields = _sem_list(parsed, "rule_condition_fields")
    facts = parsed.record.get("facts")
    if fields is None or not isinstance(facts, dict):
        return []
    return [
        f"DR22: {control_id} names {field!a}, which the record's facts do not hold"
        for control_id, pairs in _published_rules(parsed)
        for field, _ in pairs
        if _same(field, fields) and field not in facts
    ]


REFUSAL_RULES: dict[str, Callable[[Parsed], list[str]]] = {
    "DR01": _dr01_semantics_keys,
    "DR02": _dr02_decision_states,
    "DR03": _dr03_state_outside_the_three,
    "DR04": _dr04_control_fields,
    "DR05": _dr05_field_outside_condition_fields,
    "DR06": _dr06_field_not_usable,
    "DR07": _dr07_rule_shape,
    "DR08": _dr08_repeated_field,
    "DR09": _dr09_condition_state,
    "DR10": _dr10_rule_without_publication,
    "DR11": _dr11_missing_resolution_row,
    "DR12": _dr12_extra_resolution_row,
    "DR13": _dr13_resolution_result,
    "DR14": _dr14_semantics_flags,
    "DR15": _dr15_record_schema,
    "DR16": _dr16_control_order,
    "DR17": _dr17_sidecar_form,
    "DR18": _dr18_blob,
    "DR19": _dr19_uniform_prerequisites,
    "DR20": _dr20_cell_text,
    "DR21": _dr21_cr_byte,
    "DR22": _dr22_fact_presence,
}


def _checked(inputs: ReaderInputs) -> tuple[Parsed | None, list[str]]:
    """One parse of `inputs`, then every rule of `REFUSAL_RULES` over that parse, none masking
    another. The parse is returned only when no problem was found, so a read built from it uses
    the very snapshot the rules checked (CR61R3-01)."""
    parsed, problems = parse_inputs(inputs)
    if parsed is None:
        return None, problems
    for tag in sorted(REFUSAL_RULES):
        problems.extend(REFUSAL_RULES[tag](parsed))
    return (None if problems else parsed), problems


def reader_problems(inputs: ReaderInputs) -> list[str]:
    """DR00 problems if parsing fails; else every rule of `REFUSAL_RULES`, none masking another."""
    return _checked(inputs)[1]


def resolution_table(doc: dict) -> dict[tuple[str, str], str]:
    """The copy's resolution rows keyed by (decision_state, condition)."""
    rows = doc["not_applicable_semantics"]["resolution"]
    return {(row["decision_state"], row["condition"]): row["result"] for row in rows}


def condition_key(rule: dict, facts: dict, condition_states: list) -> str:
    """The resolution condition of a RULE_PUBLISHED control's rule for these facts.

    Every named field is checked for a state outside `condition_states` before any condition is
    compared (statement 6, `no_short_circuit`); comparison is whole-value equality only.
    """
    named = [condition["field"] for condition in rule["conditions"]]
    unknown = [field for field in named if not _same(facts[field], condition_states)]
    if unknown:
        return ANY_UNKNOWN
    if all(facts[c["field"]] == c["state"] for c in rule["conditions"]):
        return ALL_MET
    return NOT_ALL_MET


def read_decisions(inputs: ReaderInputs) -> DecisionRead:
    """Every control's decision, resolved through the copy's rows; refuse on any problem.

    The decisions and the header are built only from the one parse the rules checked; `inputs`
    is never read again (CR61R3-01)."""
    parsed, problems = _checked(inputs)
    if problems or parsed is None:
        raise DecisionReaderRefusal(problems)
    doc, record = parsed.doc, parsed.record
    sem = doc["not_applicable_semantics"]
    table = resolution_table(doc)
    facts = record["facts"]
    decisions: list[Decision] = []
    for control in doc["controls"]:
        state = control["not_applicable_decision_state"]
        rule = control["not_applicable_rule"]
        if state == RULE_PUBLISHED:
            condition = condition_key(rule, facts, sem["condition_states"])
        else:
            condition = ALWAYS
        decisions.append(
            Decision(
                control_id=control["control_id"],
                control_name=control["control_name"],
                decision_state=state,
                result=table[(state, condition)],
                resolution_condition=condition,
                not_applicable_rule=compact_rule(rule),
                default_applicability_result=control["default_applicability_result"],
            )
        )
    first = doc["controls"][0]
    state_counts = tuple(
        (name, sum(1 for c in doc["controls"] if c["not_applicable_decision_state"] == name))
        for name in sem["decision_states"]
    )
    result_counts = tuple(
        (name, sum(1 for d in decisions if d.result == name))
        for name in doc["applicability_vocabulary"]
    )
    return DecisionRead(
        authority_path=parsed.inputs.authority_path,
        authority_blob=parsed.inputs.sidecar_bytes[:40].decode("ascii"),
        authority_id=doc["authority_id"],
        authority_version=doc["version"],
        record_path=parsed.inputs.record_path,
        target_repository=record["target"]["repository"],
        target_commit=record["target"]["commit"],
        facts=tuple((name, value) for name, value in facts.items()),
        prerequisites=tuple(first["classification_prerequisites"]),
        unknown_treatment=first["classification_unknown_treatment"],
        state_counts=state_counts,
        result_counts=result_counts,
        decisions=tuple(decisions),
    )


VIEW_COLUMNS: Final[tuple[str, ...]] = (
    "control_id",
    "control_name",
    "decision_state",
    "result",
    "resolution_condition",
    "not_applicable_rule",
    "default_applicability_result",
)


def render_decision_view(read: DecisionRead) -> bytes:
    """The decision view (D61-03, D61-06): ASCII, LF only, one trailing LF."""
    lines: list[str] = [
        f"# EMS {read.authority_version} decision view (Hayes)",
        "",
        (
            "Written by code (render_decision_view in src/hayes_verify/ems_v2_decision_reader.py) "
            "from the vendored copy and the target record named below. It rules on nothing."
        ),
        "",
        f"authority_copy: {read.authority_path}",
        f"authority_blob: {read.authority_blob}",
        f"authority_id: {read.authority_id}",
        f"authority_version: {read.authority_version}",
        f"target_record: {read.record_path}",
        f"target_repository: {read.target_repository}",
        f"target_commit: {read.target_commit}",
    ]
    lines.extend(f"fact_{name}: {state}" for name, state in read.facts)
    lines.append("classification_prerequisites: " + ", ".join(read.prerequisites))
    lines.append(f"classification_unknown_treatment: {read.unknown_treatment}")
    lines.append(f"controls: {len(read.decisions)}")
    lines.extend(f"decision_state_{name}: {count}" for name, count in read.state_counts)
    lines.extend(f"result_{name}: {count}" for name, count in read.result_counts)
    lines.append("")
    lines.append(
        "classification_prerequisites, classification_unknown_treatment and "
        "default_applicability_result are copied from the copy and are not applied (D61-01)."
    )
    lines.append("")
    lines.append("| " + " | ".join(VIEW_COLUMNS) + " |")
    lines.append("|" + "---|" * len(VIEW_COLUMNS))
    for decision in read.decisions:
        lines.append("| " + " | ".join(decision) + " |")
    return ("\n".join(lines) + "\n").encode("ascii")


def load_inputs(repo_root: Path) -> ReaderInputs:
    """The thin loader (D61-04): the four files' bytes, read through pathlib only."""
    return ReaderInputs(
        authority_bytes=(repo_root / AUTHORITY_PATH).read_bytes(),
        sidecar_bytes=(repo_root / SIDECAR_PATH).read_bytes(),
        record_bytes=(repo_root / RECORD_PATH).read_bytes(),
        schema_bytes=(repo_root / SCHEMA_PATH).read_bytes(),
        authority_path=AUTHORITY_PATH,
        record_path=RECORD_PATH,
    )
