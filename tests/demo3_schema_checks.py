"""Shared schema, name-shape, discovery-token and cap checks for the Phase 34 design tests.

Not a test file itself. Pure: it imports only `copy`, `json`, `re` and `typing` and does no file
I/O. The first six helpers are copied (not imported) from the Phase 32 acceptance-packet test,
renamed public. `cap_problems` is the one cap gate (D34-03): a length or fixed-width cap is
admitted only when it names a measured field of a real source whose measured lengths it admits.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_field_measurement.py
"""

from __future__ import annotations

import copy
import json
import re
from collections.abc import Mapping
from typing import Final

STRUCTURAL_PATTERN: Final[str] = r"^\S(?:[^\r\n\t]*\S)?$"

FIELD_PATH_GRAMMAR: Final[str] = (
    r"^(?:\[\])*(?:[a-z_][a-z0-9_]*|\*)(?:\.(?:[a-z_][a-z0-9_]*|\*)|\[\])*$"
)

GRAMMAR_PATTERNS: Final[frozenset[str]] = frozenset({r"^[A-Z][A-Z0-9_]*$", FIELD_PATH_GRAMMAR})

MEASURED_PATTERNS: Final[dict[str, int]] = {
    r"^EMS-CTRL-[0-9]{3}$": 12,
    r"^[0-9a-f]{64}$": 64,
    r"^[0-9a-f]{40}$": 40,
}

NO_REAL_EXEMPLAR_KINDS: Final[tuple[str, ...]] = (
    "CRITERION_STATEMENT_PROSE",
    "CRITERION_EXPECTED_VALUE",
    "OBSERVATION_READ_PATH",
    "OBSERVATION_STATEMENT_PROSE",
    "UNSUPPORTED_REASON_NOTE_PROSE",
    "DISCLOSURE_NOTE_PROSE",
    "CHECKPOINT_VERBATIM_TEXT",
    "SERVICE_CLASS_EVIDENCE",
    "ORGANIZATIONAL_CLASS_EVIDENCE",
    "APPLICATION_CLASS_EVIDENCE",
    "EMS_CLASS_EVIDENCE",
)

NAME_SHAPE: Final[re.Pattern[str]] = re.compile(
    r"score|grade|rating|percent|pct|ratio|rate|compli|certif|verdict|summary|tally",
    re.IGNORECASE,
)

DISCOVERY_ID_TOKENS: Final[tuple[str, ...]] = ("result", "evidence")

_SYNTHETIC_KIND: Final[str] = "SYNTHETIC_COMMITTED_FIXTURE"
_MEASURED_PREFIX: Final[str] = "MEASURED:"
_NO_EXEMPLAR_PREFIX: Final[str] = "NO_REAL_EXEMPLAR:"


def canonical_text(document: object) -> str:
    return json.dumps(document, indent=2, sort_keys=True) + "\n"


def dict_node_paths(document: object) -> list[tuple[object, ...]]:
    paths: list[tuple[object, ...]] = []

    def _descend(node: object, path: tuple[object, ...]) -> None:
        if isinstance(node, dict):
            paths.append(path)
            for key, value in node.items():
                _descend(value, (*path, key))
        elif isinstance(node, list):
            for index, item in enumerate(node):
                _descend(item, (*path, index))

    _descend(document, ())
    return paths


def inject_at(document: dict, path: tuple[object, ...], key: str, value: object) -> dict:
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path:
        target = target[segment]
    target[key] = value
    return mutated


def schema_object_nodes(schema: object) -> list[dict]:
    nodes: list[dict] = []

    def _descend(node: object) -> None:
        if isinstance(node, dict):
            if node.get("type") == "object":
                nodes.append(node)
            for value in node.values():
                _descend(value)
        elif isinstance(node, list):
            for item in node:
                _descend(item)

    _descend(schema)
    return nodes


def open_object_problems(schema: dict) -> list[str]:
    """Every object node declares `additionalProperties: false` and a `required` list equal to
    its property names."""
    nodes = schema_object_nodes(schema)
    if not nodes:
        return ["no object node"]
    problems: list[str] = []
    for node in nodes:
        if node.get("additionalProperties") is not False:
            problems.append(f"object node without additionalProperties:false: {sorted(node)}")
        if sorted(node.get("required", [])) != sorted(node.get("properties", {})):
            problems.append(f"object node whose required differs from properties: {sorted(node)}")
    return problems


def _is_string_node(node: dict) -> bool:
    kind = node.get("type")
    return kind == "string" or (isinstance(kind, list) and "string" in kind)


def unconstrained_string_pointers(schema: object, pointer: str = "") -> list[str]:
    """Pointers of every string node with no `const`, `enum` or `pattern`."""
    found: list[str] = []
    if isinstance(schema, dict):
        constrained = any(key in schema for key in ("const", "enum", "pattern"))
        if _is_string_node(schema) and not constrained:
            found.append(pointer)
        for key, value in schema.items():
            found.extend(unconstrained_string_pointers(value, pointer + "/" + key))
    elif isinstance(schema, list):
        for index, value in enumerate(schema):
            found.extend(unconstrained_string_pointers(value, pointer + "/" + str(index)))
    return found


def _property_names(schema: object) -> list[str]:
    names: list[str] = []
    if isinstance(schema, dict):
        properties = schema.get("properties")
        if isinstance(properties, dict):
            names.extend(properties)
        for value in schema.values():
            names.extend(_property_names(value))
    elif isinstance(schema, list):
        for value in schema:
            names.extend(_property_names(value))
    return names


def name_shape_problems(schema: object) -> list[str]:
    """Every property name that matches the reserved-vocabulary shape."""
    return sorted(
        f"property name matches the reserved shape: {name}"
        for name in _property_names(schema)
        if NAME_SHAPE.search(name)
    )


def discovery_id_problems(schema: object) -> list[str]:
    schema_id = schema.get("$id", "") if isinstance(schema, dict) else ""
    return [f"$id carries {token}" for token in DISCOVERY_ID_TOKENS if token in schema_id]


def _string_nodes(schema: object, pointer: str = "") -> dict[str, dict]:
    found: dict[str, dict] = {}
    if isinstance(schema, dict):
        if _is_string_node(schema):
            found[pointer] = schema
        for key, value in schema.items():
            found.update(_string_nodes(value, pointer + "/" + key))
    elif isinstance(schema, list):
        for index, value in enumerate(schema):
            found.update(_string_nodes(value, pointer + "/" + str(index)))
    return found


def _measured_field(measurement: Mapping, source_id: str, field: str) -> tuple[Mapping, Mapping]:
    for source in measurement.get("sources", []):
        if source.get("source_id") != source_id:
            continue
        for entry in source.get("fields", []):
            if entry.get("field") == field:
                return source, entry
    return {}, {}


def _measured_basis_problems(
    pointer: str, node: dict, basis: str, measurement: Mapping
) -> list[str]:
    parts = basis[len(_MEASURED_PREFIX) :].split(":", 1)
    if len(parts) != 2:
        return [f"{pointer}: malformed MEASURED basis"]
    source, entry = _measured_field(measurement, parts[0], parts[1])
    if not entry:
        return [f"{pointer}: MEASURED basis names a source or field absent from the measurement"]
    problems: list[str] = []
    if source.get("exemplar_kind") == _SYNTHETIC_KIND:
        problems.append(f"{pointer}: MEASURED basis on a synthetic fixture source")
    longest, shortest = entry.get("max_length"), entry.get("min_length")
    if isinstance(node.get("maxLength"), int) and node["maxLength"] < longest:
        problems.append(f"{pointer}: maxLength is below the measured maximum length")
    if isinstance(node.get("minLength"), int) and node["minLength"] > shortest:
        problems.append(f"{pointer}: minLength is above the measured minimum length")
    fixed = MEASURED_PATTERNS.get(node.get("pattern", ""))
    if fixed is not None and (fixed != shortest or fixed != longest):
        problems.append(f"{pointer}: pattern fixed width differs from the measured length")
    return problems


def _no_exemplar_basis_problems(
    pointer: str, node: dict, basis: str, measurement: Mapping
) -> list[str]:
    kind = basis[len(_NO_EXEMPLAR_PREFIX) :]
    listed = {entry.get("field_kind") for entry in measurement.get("no_real_exemplar", [])}
    problems: list[str] = []
    if kind not in listed:
        problems.append(f"{pointer}: NO_REAL_EXEMPLAR kind is not in the measurement list")
    if "maxLength" in node or node.get("minLength", 0) > 1:
        problems.append(f"{pointer}: an invented cap on a field with no real exemplar")
    return problems


def cap_problems(
    schema: object, *, cap_basis: Mapping[str, str], measurement: Mapping
) -> list[str]:
    """The one cap gate (D34-03). Returns `[]` only when clean; uses no `assert`."""
    nodes = _string_nodes(schema)
    problems: list[str] = [
        f"{key}: basis names no schema node" for key in cap_basis if key not in nodes
    ]
    for pointer, node in nodes.items():
        pattern = node.get("pattern")
        if pattern is not None and pattern not in (
            {STRUCTURAL_PATTERN} | GRAMMAR_PATTERNS | set(MEASURED_PATTERNS)
        ):
            problems.append(f"{pointer}: pattern is in no pinned pattern set")
        if "const" in node or "enum" in node:
            continue
        if pattern in GRAMMAR_PATTERNS and "maxLength" not in node and "minLength" not in node:
            continue
        basis = cap_basis.get(pointer)
        if basis is None:
            problems.append(f"{pointer}: string node has no cap basis")
        elif basis.startswith(_MEASURED_PREFIX):
            problems.extend(_measured_basis_problems(pointer, node, basis, measurement))
        elif basis.startswith(_NO_EXEMPLAR_PREFIX):
            problems.extend(_no_exemplar_basis_problems(pointer, node, basis, measurement))
        else:
            problems.append(f"{pointer}: unrecognised cap basis form")
    return sorted(problems)
