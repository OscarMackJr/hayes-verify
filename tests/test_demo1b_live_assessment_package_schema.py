"""LCONTRACT-01 negative controls: the live assessment-package schema
(`schemas/demo1b_live_assessment_package.schema.json`) is a field-for-field mirror of
`schemas/demo1a_assessment_package.schema.json`, differing only at the seven declared pointers
D29-02 names (`$id`, `title`, `description`, `package_kind`'s `const`, the embedded target
contract's `$ref`, and the evidence-source `pattern`/`description` pair) -- admitting exactly the
`live_github_api:` marker under `fixture:`'s own rules (D29-04), covering both the repository and
platform providers with the one marker (D29-05), embedding only the live target contract from
29-01, and carrying its own closed `package_kind` (D29-07).

Every rejection test mutates a `copy.deepcopy` (or a fresh `json.loads`) of the committed valid
fixture, or a deep copy of a loaded schema, by exactly one targeted change -- never a hand-typed
document -- so a passing test proves the SCHEMA rejects that mutation, not that some hand-built
object was already invalid. The positive control
(`test_the_valid_live_package_fixture_validates_with_zero_errors`) is what makes every rejection
test meaningful. Every constraint that has a rejection test also has a paired load-bearing leg
that removes the constraint from an in-memory schema copy and observes the mutation accepted --
the proof CLAUDE.md's threat-model rule requires for a `mitigate` disposition.

**Both cross-marker directions are enforced by schema alone (D29-06): no code gate is added.** A
`fixture:`-marked record inside an otherwise-valid live package is refused by this module's own
`live_assessment_package_errors`; a `live_github_api:`-marked record inside an otherwise-valid
demo1a package is refused by the **unmodified** `demo1a_contracts.assessment_package_errors` --
proving the existing, untouched `pattern: "^fixture:..."` already refuses the new marker, with no
change to `demo1a_contracts.py` or any `schemas/demo1a_*` file.

**The fixture's evidence-record source tails are synthetic** (`demo1a-fixture-repository/README.md`,
`platform/branch_protection.json`, both inherited unchanged from the demo1a package fixture) --
they are not Phase 30 endpoints, and no live acquisition, transport or credential is exercised
anywhere in this file (CLAUDE.md Scope).

The undeclared-key, closure and `$ref`-resolution controls below were observed RED against a
working copy of `schemas/demo1b_live_assessment_package.schema.json` weakened by hand (the
`source` `pattern` key omitted, `package_kind` written as `{}`), then the schema was restored to
the full shape by hand -- see `29-RED-OBSERVATIONS.md` § "29-02 Task 1" for the quoted run.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_assessment_package_schema.py
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Final

import pytest
from referencing.exceptions import Unresolvable

from hayes_verify import demo1a_contracts
from hayes_verify import demo1b_contracts as c
from hayes_verify.aa4_run_record_sink import serialize_record

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1b" / "contracts" / "live_assessment_package.valid.json"
)
DEMO1A_FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1a" / "contracts" / "assessment_package.valid.json"
)
LIVE_TARGET_FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1b" / "contracts" / "live_target_contract.valid.json"
)
# Not one of 29-01's own names, but this file's own T-29-19 control needs the demo1a target
# contract fixture -- named here rather than re-derived inline at each call site.
DEMO1A_TARGET_FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1a" / "contracts" / "target_contract.valid.json"
)

FIXTURE_MARKER: Final[str] = "fixture:"
LIVE_MARKER: Final[str] = "live_github_api:"
LIVE_PACKAGE_KIND: Final[str] = "DEMO1B_LIVE_ASSESSMENT_PACKAGE"
LIVE_SOURCE_PATTERN: Final[str] = "^live_github_api:[^ \\t\\r\\n]+$"
FIXTURE_SOURCE_PATTERN: Final[str] = "^fixture:[^ \\t\\r\\n]+$"

# D29-02's exhaustive seven-pointer set, RFC 6901 pointers into the parsed schema document.
DECLARED_POINTERS: Final[tuple[str, ...]] = (
    "/$id",
    "/title",
    "/description",
    "/properties/package_kind/const",
    "/$defs/target_binding/properties/target_contract/$ref",
    "/$defs/evidence_record/properties/source/pattern",
    "/$defs/evidence_record/properties/source/description",
)


def _valid() -> dict:
    """A fresh `json.loads` of the committed live package valid fixture -- never a shared mutable
    object."""
    return json.loads(FIXTURE_PATH.read_bytes().decode("utf-8"))


def _demo1a_valid() -> dict:
    """A fresh `json.loads` of the committed demo1a package valid fixture -- never a shared
    mutable object, and never edited in place."""
    return json.loads(DEMO1A_FIXTURE_PATH.read_bytes().decode("utf-8"))


def _schemas() -> dict[str, dict]:
    """A `copy.deepcopy` of `c.load_contract_schemas()` -- the seam every load-bearing leg uses to
    validate against a deliberately weakened in-memory copy of a schema, without touching the
    committed file on disk."""
    return copy.deepcopy(c.load_contract_schemas())


def _document_with_demo1a_target_contract() -> dict:
    """A fresh live package document whose `target_binding.target_contract` is the demo1a target
    contract fixture instead of the live one, with `target_id` and `target_contract_sha256`
    recomputed to match -- the seam T-29-19's rejection and load-bearing tests share."""
    document = _valid()
    demo1a_target = json.loads(DEMO1A_TARGET_FIXTURE_PATH.read_bytes().decode("utf-8"))
    document["target_binding"]["target_contract"] = demo1a_target
    document["target_binding"]["target_id"] = demo1a_target["target_id"]
    document["target_binding"]["target_contract_sha256"] = hashlib.sha256(
        serialize_record(demo1a_target).encode("utf-8")
    ).hexdigest()
    return document


def _leaf_pointers(node: object, path: str = "") -> dict[str, tuple]:
    """Every leaf reachable from `node`, keyed by its RFC 6901 pointer from the root (`~` and `/`
    escaped in every key segment), each leaf recorded as `(type(value).__name__, value)` so
    `True`, `1` and `1.0` are distinct leaves. A non-empty dict or list is descended into, never
    itself a leaf; an empty dict or list is recorded as its own leaf, by the same rule applied to
    every other value."""
    if isinstance(node, dict) and node:
        leaves: dict[str, tuple] = {}
        for key, value in node.items():
            escaped = key.replace("~", "~0").replace("/", "~1")
            leaves.update(_leaf_pointers(value, f"{path}/{escaped}"))
        return leaves
    if isinstance(node, list) and node:
        leaves = {}
        for index, item in enumerate(node):
            leaves.update(_leaf_pointers(item, f"{path}/{index}"))
        return leaves
    return {path: (type(node).__name__, node)}


def _declared_diff_problems(
    fixture_schema: object, live_schema: object, declared: tuple[str, ...]
) -> list[str]:
    """Every problem found comparing `live_schema` against `fixture_schema`, expecting them to
    differ at exactly the pointers in `declared` and nowhere else.

    Reports `"not a non-empty object"` for either side that is not a non-empty dict (and nothing
    else, since no leaf walk is possible); every pointer present on only one side, `added:` for a
    live-only pointer and `removed:` for a fixture-only one (including a declared one that
    disappeared instead of changing); every differing pointer not in `declared`
    (`undeclared change:`); and every declared pointer whose values are equal on both sides
    (`declared change absent:`)."""
    problems: list[str] = []
    if not isinstance(fixture_schema, dict) or not fixture_schema:
        problems.append("not a non-empty object: fixture_schema")
    if not isinstance(live_schema, dict) or not live_schema:
        problems.append("not a non-empty object: live_schema")
    if problems:
        return problems

    fixture_leaves = _leaf_pointers(fixture_schema)
    live_leaves = _leaf_pointers(live_schema)
    fixture_pointers = set(fixture_leaves)
    live_pointers = set(live_leaves)

    for pointer in sorted(live_pointers - fixture_pointers):
        problems.append(f"added: {pointer}")
    for pointer in sorted(fixture_pointers - live_pointers):
        problems.append(f"removed: {pointer}")

    for pointer in sorted(fixture_pointers & live_pointers):
        if fixture_leaves[pointer] != live_leaves[pointer]:
            if pointer not in declared:
                problems.append(f"undeclared change: {pointer}")
        elif pointer in declared:
            problems.append(f"declared change absent: {pointer}")

    return problems


def _dict_node_paths(document: object) -> list[tuple[object, ...]]:
    """Every dict node reachable from `document`, as a key/index-path tuple from the root (`()`
    for the root itself). Descends through both dict values and list items -- this package's shape
    carries objects inside arrays (`control_results`, `evidence_records`, ...), mirroring
    `test_demo1a_assessment_package_schema.py`'s own array-aware walker."""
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
    """A deep copy of `document` with `[key] = value` injected at `path` (a dict-key/list-index
    tuple)."""
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path:
        target = target[segment]
    target[key] = value
    return mutated


def _schema_object_nodes(schema: object) -> list[dict]:
    """Every dict node anywhere inside `schema` that carries `"type": "object"`."""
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
    """Every `"type": "object"` node in `schema` lacking `additionalProperties: false`;
    `["no object node"]` when there is none at all."""
    nodes = _schema_object_nodes(schema)
    if not nodes:
        return ["no object node"]
    return [
        f"object node without additionalProperties:false: {node!r}"
        for node in nodes
        if node.get("additionalProperties") is not False
    ]


def _collect_refs(schema: object) -> list[str]:
    refs: list[str] = []

    def _walk(node: object) -> None:
        if isinstance(node, dict):
            ref = node.get("$ref")
            if isinstance(ref, str):
                refs.append(ref)
            for value in node.values():
                _walk(value)
        elif isinstance(node, list):
            for item in node:
                _walk(item)

    _walk(schema)
    return refs


def _unresolvable_refs(schema: dict, registry) -> list[str]:
    """Every `$ref` in `schema` whose `lookup` raises; `["no $ref"]` when there is none at all."""
    refs = _collect_refs(schema)
    if not refs:
        return ["no $ref"]
    resolver = registry.resolver(base_uri=schema["$id"])
    problems: list[str] = []
    for ref in refs:
        try:
            resolver.lookup(ref)
        except Unresolvable as error:
            problems.append(f"{ref}: {error}")
    return problems


# ---------------------------------------------------------------------------------------------
# The positive control
# ---------------------------------------------------------------------------------------------


def test_the_valid_live_package_fixture_validates_with_zero_errors() -> None:
    assert c.live_assessment_package_errors(_valid()) == []


def test_the_live_package_fixture_is_the_demo1a_fixture_with_exactly_the_declared_changes() -> None:
    rebuilt = _demo1a_valid()
    live_target_contract = json.loads(LIVE_TARGET_FIXTURE_PATH.read_bytes().decode("utf-8"))

    rebuilt["package_kind"] = LIVE_PACKAGE_KIND
    rebuilt["target_binding"]["target_contract"] = live_target_contract
    rebuilt["target_binding"]["target_id"] = live_target_contract["target_id"]
    rebuilt["target_binding"]["target_contract_sha256"] = hashlib.sha256(
        serialize_record(live_target_contract).encode("utf-8")
    ).hexdigest()
    for record in rebuilt["evidence_records"]:
        assert record["source"].startswith(FIXTURE_MARKER), record["source"]
        record["source"] = LIVE_MARKER + record["source"][len(FIXTURE_MARKER) :]

    assert rebuilt == _valid()

    raw = FIXTURE_PATH.read_bytes()
    assert raw == serialize_record(json.loads(raw.decode("utf-8"))).encode("utf-8")
    assert b"\r" not in raw

    document = _valid()
    assert document["target_binding"]["target_contract_sha256"] == hashlib.sha256(
        serialize_record(document["target_binding"]["target_contract"]).encode("utf-8")
    ).hexdigest()


# ---------------------------------------------------------------------------------------------
# D29-02: the two package schemas differ at exactly the seven declared pointers
# ---------------------------------------------------------------------------------------------


def test_the_live_and_fixture_package_schemas_differ_at_exactly_the_declared_paths() -> None:
    demo1a_schema = demo1a_contracts.load_schema(demo1a_contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME)
    live_schema = c.load_schema(c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME)
    assert _declared_diff_problems(demo1a_schema, live_schema, DECLARED_POINTERS) == []
    assert len(_leaf_pointers(demo1a_schema)) == len(_leaf_pointers(live_schema))


def test_the_declared_paths_diff_fires_on_an_undeclared_change() -> None:
    demo1a_schema = demo1a_contracts.load_schema(demo1a_contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME)

    max_length_changed = copy.deepcopy(c.load_schema(c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME))
    max_length_changed["$defs"]["evidence_record"]["properties"]["source"]["maxLength"] = 401
    problems = _declared_diff_problems(demo1a_schema, max_length_changed, DECLARED_POINTERS)
    assert problems, "maxLength change not detected"
    assert any(
        "/$defs/evidence_record/properties/source/maxLength" in problem for problem in problems
    ), problems

    minimum_bool_swap = copy.deepcopy(c.load_schema(c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME))
    minimum_bool_swap["$defs"]["per_state_counts"]["properties"]["PASS"]["minimum"] = False
    problems = _declared_diff_problems(demo1a_schema, minimum_bool_swap, DECLARED_POINTERS)
    assert problems, "bool/int swap not detected"
    assert any(
        "/$defs/per_state_counts/properties/PASS/minimum" in problem for problem in problems
    ), problems

    added_format_key = copy.deepcopy(c.load_schema(c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME))
    added_format_key["$defs"]["evidence_record"]["properties"]["source"]["format"] = "uri"
    problems = _declared_diff_problems(demo1a_schema, added_format_key, DECLARED_POINTERS)
    assert problems, "added key not detected"
    assert any(
        "/$defs/evidence_record/properties/source/format" in problem for problem in problems
    ), problems

    required_element_removed = copy.deepcopy(c.load_schema(c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME))
    required_element_removed["$defs"]["evidence_record"]["required"].pop()
    problems = _declared_diff_problems(demo1a_schema, required_element_removed, DECLARED_POINTERS)
    assert problems, "removed array element not detected"
    assert any(
        problem.startswith("removed: /$defs/evidence_record/required/") for problem in problems
    ), problems

    declared_change_reverted = copy.deepcopy(c.load_schema(c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME))
    declared_change_reverted["$defs"]["evidence_record"]["properties"]["source"]["pattern"] = (
        FIXTURE_SOURCE_PATTERN
    )
    problems = _declared_diff_problems(demo1a_schema, declared_change_reverted, DECLARED_POINTERS)
    assert problems, "reverted declared change not detected"
    assert any(
        problem == "declared change absent: /$defs/evidence_record/properties/source/pattern"
        for problem in problems
    ), problems

    assert _declared_diff_problems(demo1a_schema, [], DECLARED_POINTERS) != []
    assert _declared_diff_problems(demo1a_schema, {}, DECLARED_POINTERS) != []


def test_the_declared_path_values_are_the_pinned_live_values() -> None:
    live_schema = c.load_schema(c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME)
    demo1a_schema = demo1a_contracts.load_schema(demo1a_contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME)

    assert live_schema["$id"].endswith("/" + c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME)
    assert live_schema["properties"]["package_kind"]["const"] == LIVE_PACKAGE_KIND
    assert (
        live_schema["$defs"]["target_binding"]["properties"]["target_contract"]["$ref"]
        == c.LIVE_TARGET_CONTRACT_SCHEMA_NAME
    )
    assert (
        live_schema["$defs"]["evidence_record"]["properties"]["source"]["pattern"]
        == LIVE_SOURCE_PATTERN
    )

    assert demo1a_schema["properties"]["package_kind"]["const"] == "DEMO1A_ASSESSMENT_PACKAGE"
    assert (
        demo1a_schema["$defs"]["target_binding"]["properties"]["target_contract"]["$ref"]
        == "demo1a_target_contract.schema.json"
    )
    assert (
        demo1a_schema["$defs"]["evidence_record"]["properties"]["source"]["pattern"]
        == FIXTURE_SOURCE_PATTERN
    )

    assert "demo1a_assessment_package.schema.json" in live_schema["description"]
    assert "Phase 29" in live_schema["description"]
    live_source_description = live_schema["$defs"]["evidence_record"]["properties"]["source"][
        "description"
    ]
    assert LIVE_MARKER in live_source_description
    assert "Phase 29" in live_source_description


# ---------------------------------------------------------------------------------------------
# D29-06: cross-marker refusal, in both directions, by schema alone
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("index", [0, 1])
def test_cross_marker_a_fixture_marked_record_in_a_live_package_is_refused(index: int) -> None:
    document = _valid()
    source = document["evidence_records"][index]["source"]
    assert source.startswith(LIVE_MARKER), source
    document["evidence_records"][index]["source"] = FIXTURE_MARKER + source[len(LIVE_MARKER) :]
    errors = c.live_assessment_package_errors(document)
    assert len(errors) == 1, errors
    assert errors[0].startswith(f"$.evidence_records[{index}].source: "), errors


@pytest.mark.parametrize("index", [0, 1])
def test_cross_marker_against_demo1a_a_live_marked_record_in_a_fixture_package_is_refused(
    index: int,
) -> None:
    document = _demo1a_valid()
    source = document["evidence_records"][index]["source"]
    assert source.startswith(FIXTURE_MARKER), source
    document["evidence_records"][index]["source"] = LIVE_MARKER + source[len(FIXTURE_MARKER) :]
    errors = demo1a_contracts.assessment_package_errors(document)
    assert len(errors) == 1, errors
    assert errors[0].startswith(f"$.evidence_records[{index}].source: "), errors


@pytest.mark.parametrize("direction", ["live", "fixture"])
def test_cross_marker_refusal_is_load_bearing_in_both_directions(direction: str) -> None:
    if direction == "live":
        document = _valid()
        source = document["evidence_records"][0]["source"]
        document["evidence_records"][0]["source"] = FIXTURE_MARKER + source[len(LIVE_MARKER) :]
        schemas = _schemas()
        del schemas[c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME]["$defs"]["evidence_record"][
            "properties"
        ]["source"]["pattern"]
        assert c.live_assessment_package_errors(document, schemas=schemas) == []
    else:
        document = _demo1a_valid()
        source = document["evidence_records"][0]["source"]
        document["evidence_records"][0]["source"] = LIVE_MARKER + source[len(FIXTURE_MARKER) :]
        schemas = copy.deepcopy(demo1a_contracts.load_contract_schemas())
        del schemas[demo1a_contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME]["$defs"]["evidence_record"][
            "properties"
        ]["source"]["pattern"]
        assert demo1a_contracts.assessment_package_errors(document, schemas=schemas) == []


# ---------------------------------------------------------------------------------------------
# D29-04: the live marker keeps fixture:'s own rules
# ---------------------------------------------------------------------------------------------


_INVALID_LIVE_SOURCE_VALUES: Final[tuple[str, ...]] = (
    LIVE_MARKER,
    LIVE_MARKER + " spaced",
    LIVE_MARKER + "a\tb",
    LIVE_MARKER + "x\n",
    "LIVE_GITHUB_API:x",
    LIVE_MARKER + "x" * 385,
    "live_github_api",
    "https://api.github.com/repos/x",
)


@pytest.mark.parametrize("value", _INVALID_LIVE_SOURCE_VALUES)
def test_a_live_source_marker_keeps_the_fixture_marker_rules(value: str) -> None:
    document = _valid()
    document["evidence_records"][0]["source"] = value
    errors = c.live_assessment_package_errors(document)
    assert errors, value
    assert all(error.startswith("$.evidence_records[0].source") for error in errors), errors


def test_a_live_source_at_the_length_bound_is_admitted() -> None:
    document = _valid()
    value = LIVE_MARKER + "x" * 384
    assert len(value) == 400, len(value)
    document["evidence_records"][0]["source"] = value
    assert c.live_assessment_package_errors(document) == []


@pytest.mark.parametrize("key", ["maxLength", "allOf"])
def test_the_live_marker_length_and_control_character_guards_are_load_bearing(key: str) -> None:
    document = _valid()
    if key == "maxLength":
        document["evidence_records"][0]["source"] = LIVE_MARKER + "x" * 385
    else:
        document["evidence_records"][0]["source"] = LIVE_MARKER + "x\n"
    schemas = _schemas()
    del schemas[c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME]["$defs"]["evidence_record"]["properties"][
        "source"
    ][key]
    assert c.live_assessment_package_errors(document, schemas=schemas) == []


# ---------------------------------------------------------------------------------------------
# D29-07: package_kind is closed
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "value",
    ["DEMO1A_ASSESSMENT_PACKAGE", "DEMO1B_ASSESSMENT_PACKAGE", "demo1b_live_assessment_package"],
)
def test_the_live_package_kind_is_closed(value: str) -> None:
    document = _valid()
    document["package_kind"] = value
    errors = c.live_assessment_package_errors(document)
    assert errors, value
    assert all(error.startswith("$.package_kind") for error in errors), errors


def test_the_live_package_kind_const_is_load_bearing() -> None:
    document = _valid()
    document["package_kind"] = "DEMO1A_ASSESSMENT_PACKAGE"
    schemas = _schemas()
    del schemas[c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME]["properties"]["package_kind"]["const"]
    assert c.live_assessment_package_errors(document, schemas=schemas) == []


# ---------------------------------------------------------------------------------------------
# T-29-19: the live package embeds only a live target contract
# ---------------------------------------------------------------------------------------------


def test_the_live_package_embeds_only_a_live_target_contract() -> None:
    document = _document_with_demo1a_target_contract()
    errors = c.live_assessment_package_errors(document)
    assert errors, "demo1a target contract accepted inside the live package"
    assert all(
        error.startswith("$.target_binding.target_contract") for error in errors
    ), errors


def test_the_live_target_contract_ref_is_load_bearing() -> None:
    document = _document_with_demo1a_target_contract()
    schemas = _schemas()
    schemas[c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME]["$defs"]["target_binding"]["properties"][
        "target_contract"
    ]["$ref"] = "demo1a_target_contract.schema.json"
    assert c.live_assessment_package_errors(document, schemas=schemas) == []


# ---------------------------------------------------------------------------------------------
# D29-07/D29-06: no whole-package cross-validation, in either direction
# ---------------------------------------------------------------------------------------------


def test_a_fixture_package_and_a_live_package_do_not_cross_validate() -> None:
    live_document = _valid()
    fixture_document = _demo1a_valid()

    fixture_errors = demo1a_contracts.assessment_package_errors(live_document)
    assert fixture_errors
    fixture_prefixes = {error.split(":", 1)[0] for error in fixture_errors}
    assert "$.package_kind" in fixture_prefixes, fixture_prefixes
    assert any(prefix.startswith("$.evidence_records[") for prefix in fixture_prefixes), (
        fixture_prefixes
    )

    live_errors = c.live_assessment_package_errors(fixture_document)
    assert live_errors
    live_prefixes = {error.split(":", 1)[0] for error in live_errors}
    assert "$.package_kind" in live_prefixes, live_prefixes
    assert any(prefix.startswith("$.evidence_records[") for prefix in live_prefixes), (
        live_prefixes
    )


# ---------------------------------------------------------------------------------------------
# T-29-20: an undeclared key at a nested level, and an unresolved $ref, never fail open
# ---------------------------------------------------------------------------------------------


def test_every_object_level_rejects_an_undeclared_key() -> None:
    base = _valid()
    paths = _dict_node_paths(base)
    expected_count = serialize_record(base).encode("utf-8").count(b"{")
    assert len(paths) == expected_count, (len(paths), expected_count)
    assert len(paths) >= 45, paths

    for path in paths:
        mutated = _inject_at(base, path, "unexpected_extra_key", "intruder")
        errors = c.live_assessment_package_errors(mutated)
        assert errors, f"undeclared key accepted at {path or ('<root>',)}"


def test_every_object_schema_declares_additional_properties_false() -> None:
    live_schema = c.load_schema(c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME)
    assert _open_object_problems(live_schema) == []
    live_nodes = _schema_object_nodes(live_schema)
    demo1a_schema = demo1a_contracts.load_schema(demo1a_contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME)
    demo1a_nodes = _schema_object_nodes(demo1a_schema)
    assert len(live_nodes) == len(demo1a_nodes), (len(live_nodes), len(demo1a_nodes))
    assert len(live_nodes) >= 11, live_nodes

    without_additional_properties = copy.deepcopy(live_schema)
    del without_additional_properties["$defs"]["run_manifest"]["additionalProperties"]
    assert _open_object_problems(without_additional_properties) != []

    with_planted_open_object = copy.deepcopy(live_schema)
    with_planted_open_object["properties"]["planted"] = {"type": "object"}
    assert _open_object_problems(with_planted_open_object) != []

    assert _open_object_problems({}) == ["no object node"]


def test_every_ref_in_the_live_package_schema_resolves_through_the_registry() -> None:
    live_schema = c.load_schema(c.LIVE_ASSESSMENT_PACKAGE_SCHEMA_NAME)
    registry = c.build_registry()
    assert _unresolvable_refs(live_schema, registry) == []
    live_refs = _collect_refs(live_schema)
    demo1a_schema = demo1a_contracts.load_schema(demo1a_contracts.ASSESSMENT_PACKAGE_SCHEMA_NAME)
    demo1a_refs = _collect_refs(demo1a_schema)
    assert len(live_refs) == len(demo1a_refs), (len(live_refs), len(demo1a_refs))
    assert len(live_refs) >= 44, live_refs

    planted = copy.deepcopy(live_schema)
    planted["properties"]["planted"] = {
        "$ref": "demo1a_contract_defs.schema.json#/$defs/no_such_def"
    }
    assert _unresolvable_refs(planted, registry) != []

    ref_free_schema = {"$id": live_schema["$id"], "type": "object"}
    assert _unresolvable_refs(ref_free_schema, registry) == ["no $ref"]


# ---------------------------------------------------------------------------------------------
# T-29-21: no demo1b schema $id reclassifies DEMO-0 discovery component 11
# ---------------------------------------------------------------------------------------------


def test_no_demo1b_schema_id_names_result_or_evidence() -> None:
    names = c.CONTRACT_SCHEMA_NAMES
    assert len(names) >= 2, names
    for name in names:
        schema_id = c.load_schema(name)["$id"]
        assert "result" not in schema_id, (name, schema_id)
        assert "evidence" not in schema_id, (name, schema_id)
