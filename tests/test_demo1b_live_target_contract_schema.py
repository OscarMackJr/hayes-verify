"""LCONTRACT-02 negative controls: the live target contract binds the ruled DEMO-1B repository
tuple -- `repository_host`, `repository_owner`, `repository_name` as three separate consts (never
a URL, D29-10), the ruled 40-hex `commit_sha`, and the owner-approval/run-authorization
references, which point at the Phase 27 gate record's own path, commit and item ids rather than
minting an authorization id (D29-08, D29-09) -- with `additionalProperties: false` at every
object level.

Every rejection test mutates a `copy.deepcopy` (or a fresh `json.loads`) of the committed valid
fixture by exactly one targeted change -- never a hand-typed document -- so a passing test proves
the SCHEMA rejects that mutation, not that some hand-built object was already invalid. The
positive control (`test_the_valid_live_target_contract_fixture_validates_with_zero_errors`) is
what makes every rejection test meaningful: without it, every rejection test below could be
passing because the schema rejects everything.

The load-bearing legs (`test_each_tuple_const_is_load_bearing`,
`test_the_reference_consts_are_load_bearing`, `test_the_undeclared_key_ban_is_load_bearing`,
`test_the_additional_properties_sweep_fires_on_a_planted_open_object`,
`test_the_ref_resolution_check_fires_on_an_unresolvable_ref`,
`test_the_pinned_value_check_fires_on_a_tampered_record_or_schema`) are the proof CLAUDE.md's
threat-model rule requires: a mitigation that removes its own constraint and observes the invalid
document accepted, rather than merely asserting that a constraint exists.

**Every pinned value is compared against the Phase 27 gate record, never typed from memory
(H15).** `_record_at_ruling_commit` reads
`.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` at
commit `e92a5c7ad69653a36d3b977fa19e79033edbba5c` through `blob_at_commit` and
`demo1a_git_reader.read_blob_bytes` -- never from a copy pasted into this file, and never from the
working tree, so a change to the committed record between the ruling commit and HEAD cannot go
unnoticed.

The undeclared-key and negative controls below were observed RED against a working copy of
`schemas/demo1b_live_target_contract.schema.json` weakened by hand (three tuple consts loosened
to bare strings, `commit_sha`'s tuple pin dropped, `repository`'s `additionalProperties` removed),
then the schema was restored to the full shape by hand -- see `29-RED-OBSERVATIONS.md`
§ "29-01 Task 2" for the quoted run.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_target_contract_schema.py
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

import pytest
from referencing.exceptions import Unresolvable
from test_demo1a_certification_gate_record import ruled_notes, ruled_selection

from hayes_verify import demo1a_contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1b_contracts as c
from hayes_verify.aa4_run_record_sink import serialize_record
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1b" / "contracts" / "live_target_contract.valid.json"
)
DEMO1A_FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1a" / "contracts" / "target_contract.valid.json"
)

RULING_COMMIT: Final[str] = "e92a5c7ad69653a36d3b977fa19e79033edbba5c"
RULING_RECORD_PATH: Final[str] = (
    ".planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md"
)
RULING_COMMIT_SUBJECT: Final[str] = (
    "docs(27-09): record the developer's rulings at the DEMO-1B closing review gate"
)

# The Phase 28 W1 gate record -- a real, but wrong, ruling_record citation used only to prove the
# owner_approval/run_authorization references admit exactly the ruled Phase 27 record and commit,
# never any other genuinely-committed ruling record (tests 11-13).
_PHASE_TWENTY_EIGHT_RECORD_PATH: Final[str] = (
    ".planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md"
)
_PHASE_TWENTY_EIGHT_RULING_COMMIT: Final[str] = "68e88ab4f38139dca5d61cc6b36e20ed6d67c1ef"

# JSON-pointer-style key/index tuples into the live target contract schema document.
HOST_POINTER: Final[tuple] = ("properties", "repository", "properties", "repository_host", "const")
OWNER_POINTER: Final[tuple] = (
    "properties",
    "repository",
    "properties",
    "repository_owner",
    "const",
)
NAME_POINTER: Final[tuple] = ("properties", "repository", "properties", "repository_name", "const")
KIND_POINTER: Final[tuple] = ("properties", "repository", "properties", "repository_kind", "const")
SHA_CONST_POINTER: Final[tuple] = (
    "properties",
    "repository",
    "properties",
    "commit_sha",
    "allOf",
    1,
    "const",
)
OWNER_ITEM_POINTER: Final[tuple] = (
    "properties",
    "owner_approval",
    "properties",
    "item_id",
    "const",
)
AUTHZ_ITEMS_POINTER: Final[tuple] = (
    "properties",
    "run_authorization",
    "properties",
    "item_ids",
    "const",
)
OWNER_RULING_PATH_POINTER: Final[tuple] = (
    "properties",
    "owner_approval",
    "properties",
    "ruling_record",
    "allOf",
    1,
    "properties",
    "path",
    "const",
)
OWNER_RULING_COMMIT_POINTER: Final[tuple] = (
    "properties",
    "owner_approval",
    "properties",
    "ruling_record",
    "allOf",
    1,
    "properties",
    "commit",
    "const",
)
AUTHZ_RULING_PATH_POINTER: Final[tuple] = (
    "properties",
    "run_authorization",
    "properties",
    "ruling_record",
    "allOf",
    1,
    "properties",
    "path",
    "const",
)
AUTHZ_RULING_COMMIT_POINTER: Final[tuple] = (
    "properties",
    "run_authorization",
    "properties",
    "ruling_record",
    "allOf",
    1,
    "properties",
    "commit",
    "const",
)

_MISSING: Final[object] = object()


def _valid() -> dict:
    """A fresh `json.loads` of the committed valid fixture -- never a shared mutable object."""
    return json.loads(FIXTURE_PATH.read_bytes().decode("utf-8"))


def _schemas() -> dict[str, dict]:
    """A `copy.deepcopy` of `load_contract_schemas()` -- the seam every load-bearing leg uses to
    validate against a deliberately weakened in-memory copy of a schema, without touching the
    committed file on disk."""
    return copy.deepcopy(c.load_contract_schemas())


def _at(node: object, pointer: tuple) -> object:
    """Walk `pointer` (a mix of dict keys and list indexes) over `node`, returning `_MISSING`
    instead of raising when any segment does not resolve."""
    current = node
    for segment in pointer:
        if isinstance(segment, int):
            if not isinstance(current, list) or segment >= len(current):
                return _MISSING
            current = current[segment]
        else:
            if not isinstance(current, dict) or segment not in current:
                return _MISSING
            current = current[segment]
    return current


def _del_at(node: dict, pointer: tuple) -> None:
    """Delete the key or list index named by `pointer`'s last segment from the node it resolves
    to -- the seam the load-bearing legs use to remove one constraint from an in-memory schema."""
    target = node
    for segment in pointer[:-1]:
        target = target[segment]
    if isinstance(pointer[-1], int):
        target.pop(pointer[-1])
    else:
        del target[pointer[-1]]


def _record_at_ruling_commit() -> str:
    """The Phase 27 gate record's text, read at the ruling commit through `blob_at_commit` and
    `read_blob_bytes` -- never from the working tree, and never typed into this file."""
    blob = blob_at_commit(RULING_COMMIT, RULING_RECORD_PATH, repository_root=REPO_ROOT)
    if blob is None:
        raise RuntimeError(
            f"{RULING_RECORD_PATH!r} does not resolve to a blob at {RULING_COMMIT!r}"
        )
    return reader.read_blob_bytes(blob, repository_root=REPO_ROOT).decode("utf-8")


def _pinned_value_problems(record_text: str, schema: dict) -> list[str]:
    """Every problem found comparing `schema`'s pinned consts against `record_text`'s own rulings.

    Reports `"record: no item sections"` when `ruled_selection` finds no item at all; a missing
    schema pointer names that pointer; every other check names the item id or pointer it failed.
    """
    selections = ruled_selection(record_text)
    if not selections:
        return ["record: no item sections"]
    notes = ruled_notes(record_text)

    problems: list[str] = []

    pointers: Final[tuple[tuple[str, tuple], ...]] = (
        ("HOST_POINTER", HOST_POINTER),
        ("OWNER_POINTER", OWNER_POINTER),
        ("NAME_POINTER", NAME_POINTER),
        ("KIND_POINTER", KIND_POINTER),
        ("SHA_CONST_POINTER", SHA_CONST_POINTER),
        ("OWNER_ITEM_POINTER", OWNER_ITEM_POINTER),
        ("AUTHZ_ITEMS_POINTER", AUTHZ_ITEMS_POINTER),
        ("OWNER_RULING_PATH_POINTER", OWNER_RULING_PATH_POINTER),
        ("OWNER_RULING_COMMIT_POINTER", OWNER_RULING_COMMIT_POINTER),
        ("AUTHZ_RULING_PATH_POINTER", AUTHZ_RULING_PATH_POINTER),
        ("AUTHZ_RULING_COMMIT_POINTER", AUTHZ_RULING_COMMIT_POINTER),
    )
    values = {name: _at(schema, pointer) for name, pointer in pointers}
    for name, value in values.items():
        if value is _MISSING:
            problems.append(f"schema: missing pointer {name}")

    target_selection = selections.get("TARGET")
    target_notes = notes.get("TARGET")
    if target_selection != "Other":
        problems.append(f"TARGET: selection is not Other: {target_selection!r}")
    elif not target_notes or not target_notes.startswith("https://"):
        problems.append(f"TARGET: notes do not start https://: {target_notes!r}")
    else:
        parts = target_notes[len("https://") :].split("/")
        if len(parts) != 3:
            problems.append(f"TARGET: notes do not split into exactly three parts: {parts!r}")
        else:
            derived_host, derived_owner, derived_name = parts
            if values["HOST_POINTER"] is not _MISSING and derived_host != values["HOST_POINTER"]:
                problems.append(f"TARGET: derived host {derived_host!r} disagrees with the schema")
            if (
                values["OWNER_POINTER"] is not _MISSING
                and derived_owner != values["OWNER_POINTER"]
            ):
                problems.append(
                    f"TARGET: derived owner {derived_owner!r} disagrees with the schema"
                )
            if values["NAME_POINTER"] is not _MISSING and derived_name != values["NAME_POINTER"]:
                problems.append(f"TARGET: derived name {derived_name!r} disagrees with the schema")

    sha_selection = selections.get("SHA")
    sha_notes = notes.get("SHA")
    if sha_selection != "Other":
        problems.append(f"SHA: selection is not Other: {sha_selection!r}")
    if values["SHA_CONST_POINTER"] is not _MISSING and sha_notes != values["SHA_CONST_POINTER"]:
        problems.append("SHA: notes disagree with the schema const")

    owner_selection = selections.get("OWNER")
    owner_notes = notes.get("OWNER")
    if owner_selection != "Other":
        problems.append(f"OWNER: selection is not Other: {owner_selection!r}")
    if not owner_notes or not owner_notes.strip():
        problems.append("OWNER: notes are empty")
    if values["OWNER_ITEM_POINTER"] is not _MISSING and values["OWNER_ITEM_POINTER"] != "OWNER":
        problems.append("OWNER: schema item const is not 'OWNER'")

    for item_id in ("AUTHZ", "SCOPE"):
        selection = selections.get(item_id)
        if selection != "Adopt as drafted":
            problems.append(f"{item_id}: selection is not 'Adopt as drafted': {selection!r}")
    if values["AUTHZ_ITEMS_POINTER"] is not _MISSING and values["AUTHZ_ITEMS_POINTER"] != [
        "AUTHZ",
        "SCOPE",
    ]:
        problems.append("AUTHZ/SCOPE: schema item_ids const is not ['AUTHZ', 'SCOPE']")

    for name in ("OWNER_RULING_PATH_POINTER", "AUTHZ_RULING_PATH_POINTER"):
        if values[name] is not _MISSING and values[name] != RULING_RECORD_PATH:
            problems.append(f"{name}: schema path const disagrees with the ruling record path")
    for name in ("OWNER_RULING_COMMIT_POINTER", "AUTHZ_RULING_COMMIT_POINTER"):
        if values[name] is not _MISSING and values[name] != RULING_COMMIT:
            problems.append(f"{name}: schema commit const disagrees with the ruling commit")

    return problems


def _dict_node_paths(document: dict) -> list[tuple[str, ...]]:
    """Every dict node in `document`, as a key-path tuple from the root (`()` for the root
    itself)."""
    paths: list[tuple[str, ...]] = []

    def _walk(node: object, path: tuple[str, ...]) -> None:
        if isinstance(node, dict):
            paths.append(path)
            for key, value in node.items():
                _walk(value, path + (key,))

    _walk(document, ())
    return paths


def _inject_at(document: dict, path: tuple[str, ...], key: str, value: object) -> dict:
    """A deep copy of `document` with `document[...path][key] = value` injected at `path`."""
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path:
        target = target[segment]
    target[key] = value
    return mutated


def _schema_object_nodes(schema: object) -> list[dict]:
    """Every dict node anywhere inside `schema` carrying `"type": "object"`."""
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


def _object_node_for_path(schema: dict, path: tuple[str, ...]) -> dict:
    node = schema
    for segment in path:
        node = node["properties"][segment]
    return node


# ---------------------------------------------------------------------------------------------
# The positive control
# ---------------------------------------------------------------------------------------------


def test_the_valid_live_target_contract_fixture_validates_with_zero_errors() -> None:
    assert c.live_target_contract_errors(_valid()) == []


def test_the_live_target_fixture_is_its_own_canonical_serialization() -> None:
    raw = FIXTURE_PATH.read_bytes()
    assert raw == serialize_record(json.loads(raw.decode("utf-8"))).encode("utf-8")
    assert b"\r" not in raw


# ---------------------------------------------------------------------------------------------
# H15: every pinned value equals the Phase 27 gate record at the ruling commit
# ---------------------------------------------------------------------------------------------


def test_every_pinned_value_equals_the_phase_27_gate_record_at_the_ruling_commit() -> None:
    record_text = _record_at_ruling_commit()
    schema = c.load_schema(c.LIVE_TARGET_CONTRACT_SCHEMA_NAME)
    assert _pinned_value_problems(record_text, schema) == []

    document = _valid()
    repository = document["repository"]
    assert repository["repository_host"] == _at(schema, HOST_POINTER)
    assert repository["repository_owner"] == _at(schema, OWNER_POINTER)
    assert repository["repository_name"] == _at(schema, NAME_POINTER)
    assert repository["commit_sha"] == _at(schema, SHA_CONST_POINTER)


def test_the_pinned_value_check_fires_on_a_tampered_record_or_schema() -> None:
    schema = c.load_schema(c.LIVE_TARGET_CONTRACT_SCHEMA_NAME)
    record_text = _record_at_ruling_commit()

    sha_notes = ruled_notes(record_text)["SHA"]
    tampered_sha_record = record_text.replace(f'"{sha_notes}"', f'"{sha_notes[:-1]}0"')
    problems = _pinned_value_problems(tampered_sha_record, schema)
    assert problems, "tampered SHA notes accepted"
    assert any(problem.startswith("SHA") for problem in problems), problems

    target_section_start = record_text.index("## TARGET")
    target_section_end = record_text.index("## SHA", target_section_start)
    no_target_record = record_text[:target_section_start] + record_text[target_section_end:]
    problems = _pinned_value_problems(no_target_record, schema)
    assert problems, "record missing the TARGET section accepted"
    assert any(problem.startswith("TARGET") for problem in problems), problems

    authz_body_start = record_text.index("### Developer Ruling", record_text.index("## AUTHZ"))
    authz_body_end = record_text.index("## SCOPE", authz_body_start)
    tampered_authz_record = (
        record_text[:authz_body_start] + "### Developer Ruling\n\nNOT YET RULED\n\n"
        + record_text[authz_body_end:]
    )
    problems = _pinned_value_problems(tampered_authz_record, schema)
    assert problems, "unruled AUTHZ body accepted"
    assert any(problem.startswith("AUTHZ") for problem in problems), problems

    assert _pinned_value_problems("", schema) == ["record: no item sections"]

    tampered_owner_schema = copy.deepcopy(schema)
    node = tampered_owner_schema
    for segment in OWNER_POINTER[:-1]:
        node = node[segment]
    node[OWNER_POINTER[-1]] = "someone-else"
    problems = _pinned_value_problems(record_text, tampered_owner_schema)
    assert problems, "schema with a tampered owner const accepted"

    deleted_sha_schema = copy.deepcopy(schema)
    _del_at(deleted_sha_schema, SHA_CONST_POINTER)
    problems = _pinned_value_problems(record_text, deleted_sha_schema)
    assert problems, "schema with the SHA const key deleted accepted"
    assert any("SHA_CONST_POINTER" in problem for problem in problems), problems


def test_the_ruling_commit_is_the_recorded_rulings_commit_and_an_ancestor_of_head() -> None:
    commit_info = reader.read_commit(RULING_COMMIT, repository_root=REPO_ROOT)
    assert commit_info["subject"] == RULING_COMMIT_SUBJECT
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    assert reader.is_ancestor(RULING_COMMIT, head, repository_root=REPO_ROOT)
    assert blob_at_commit(RULING_COMMIT, RULING_RECORD_PATH, repository_root=REPO_ROOT) is not None


# ---------------------------------------------------------------------------------------------
# T-29-02: any other tuple value is rejected, and each const is load bearing
# ---------------------------------------------------------------------------------------------


_OTHER_TUPLE_VALUE_CASES: Final[tuple[tuple[str, str], ...]] = (
    ("repository_host", "gitlab.com"),
    ("repository_host", "api.github.com"),
    ("repository_owner", "oscarmackjr"),
    ("repository_owner", "OscarMackJr-TWG"),
    ("repository_name", "riskmvp"),
    ("repository_name", "RiskMVP.git"),
    ("commit_sha", "0123456789abcdef0123456789abcdef01234567"),
    ("commit_sha", "42AA362C76980A934FBAA470E603B48C7EF4B0B7"),
    ("repository_kind", "FIXTURE_REPOSITORY"),
)


@pytest.mark.parametrize("field, value", _OTHER_TUPLE_VALUE_CASES)
def test_a_live_target_contract_with_any_other_tuple_value_is_rejected(
    field: str, value: str
) -> None:
    document = _valid()
    document["repository"][field] = value
    errors = c.live_target_contract_errors(document)
    assert errors, f"{field}={value!r} accepted"
    assert all(error.startswith(f"$.repository.{field}") for error in errors), errors


# (field, replacement value, schema pointer to delete -- None means the commit_sha allOf branch)
_LOAD_BEARING_TUPLE_CASES: Final[tuple[tuple[str, str, tuple | None], ...]] = (
    ("repository_host", "gitlab.com", HOST_POINTER),
    ("repository_owner", "oscarmackjr", OWNER_POINTER),
    ("repository_name", "riskmvp", NAME_POINTER),
    ("commit_sha", "0123456789abcdef0123456789abcdef01234567", None),
    ("repository_kind", "FIXTURE_REPOSITORY", KIND_POINTER),
)


@pytest.mark.parametrize("field, value, pointer", _LOAD_BEARING_TUPLE_CASES)
def test_each_tuple_const_is_load_bearing(field: str, value: str, pointer: tuple | None) -> None:
    document = _valid()
    document["repository"][field] = value
    schemas = _schemas()
    schema = schemas[c.LIVE_TARGET_CONTRACT_SCHEMA_NAME]
    if pointer is None:
        schema["properties"]["repository"]["properties"]["commit_sha"]["allOf"].pop(1)
    else:
        _del_at(schema, pointer)
    assert c.live_target_contract_errors(document, schemas=schemas) == []


def test_a_url_spelled_repository_is_rejected() -> None:
    document = _valid()
    document["repository"]["repository_host"] = "https://github.com/oscarmackjr-twg/RiskMVP"
    errors = c.live_target_contract_errors(document)
    assert errors, "URL-spelled repository_host accepted"
    assert any(error.startswith("$.repository.repository_host") for error in errors), errors

    document = _valid()
    document["repository"]["repository_url"] = "https://github.com/oscarmackjr-twg/RiskMVP"
    errors = c.live_target_contract_errors(document)
    assert errors, "an added repository_url key was accepted"


@pytest.mark.parametrize(
    "field", ["repository_host", "repository_owner", "repository_name", "commit_sha"]
)
def test_a_trailing_newline_in_a_tuple_value_is_rejected(field: str) -> None:
    document = _valid()
    document["repository"][field] = document["repository"][field] + "\n"
    errors = c.live_target_contract_errors(document)
    assert errors, f"trailing newline in {field} accepted"


@pytest.mark.parametrize(
    "mutate",
    [
        lambda d: d["repository"].__setitem__("commit_sha", "main"),
        lambda d: d["repository"].__setitem__("commit_sha", "refs/heads/main"),
        lambda d: d["repository"].__setitem__("branch", "main"),
    ],
)
def test_a_branch_or_ref_beside_or_instead_of_the_sha_is_rejected(mutate) -> None:
    document = _valid()
    mutate(document)
    errors = c.live_target_contract_errors(document)
    assert errors, "branch or ref accepted"


# ---------------------------------------------------------------------------------------------
# T-29-07/D29-08/D29-09: the reference objects admit only the ruled record, commit and item(s)
# ---------------------------------------------------------------------------------------------


_OWNER_APPROVAL_REJECTION_MUTATIONS: Final[tuple] = (
    lambda d: d["owner_approval"].__setitem__("item_id", "AUTHZ"),
    lambda d: d["owner_approval"].__setitem__("item_id", "owner"),
    lambda d: d["owner_approval"]["ruling_record"].__setitem__(
        "path", _PHASE_TWENTY_EIGHT_RECORD_PATH
    ),
    lambda d: d["owner_approval"]["ruling_record"].__setitem__(
        "commit", _PHASE_TWENTY_EIGHT_RULING_COMMIT
    ),
    lambda d: d["owner_approval"]["ruling_record"].__setitem__("path", "docs/demo1a/x.md"),
)


@pytest.mark.parametrize("mutate", _OWNER_APPROVAL_REJECTION_MUTATIONS)
def test_the_owner_approval_reference_admits_only_the_ruled_record_commit_and_item(
    mutate,
) -> None:
    document = _valid()
    mutate(document)
    errors = c.live_target_contract_errors(document)
    assert errors, "mutated owner_approval reference accepted"
    assert all(error.startswith("$.owner_approval") for error in errors), errors


_RUN_AUTHORIZATION_REJECTION_MUTATIONS: Final[tuple] = (
    lambda d: d["run_authorization"].__setitem__("item_ids", ["AUTHZ"]),
    lambda d: d["run_authorization"].__setitem__("item_ids", ["SCOPE", "AUTHZ"]),
    lambda d: d["run_authorization"].__setitem__("item_ids", ["AUTHZ", "SCOPE", "OWNER"]),
    lambda d: d["run_authorization"].__setitem__("item_ids", []),
    lambda d: d["run_authorization"]["ruling_record"].__setitem__(
        "path", _PHASE_TWENTY_EIGHT_RECORD_PATH
    ),
    lambda d: d["run_authorization"]["ruling_record"].__setitem__(
        "commit", _PHASE_TWENTY_EIGHT_RULING_COMMIT
    ),
)


@pytest.mark.parametrize("mutate", _RUN_AUTHORIZATION_REJECTION_MUTATIONS)
def test_the_run_authorization_reference_admits_only_the_ruled_record_commit_and_items(
    mutate,
) -> None:
    document = _valid()
    mutate(document)
    errors = c.live_target_contract_errors(document)
    assert errors, "mutated run_authorization reference accepted"
    assert all(error.startswith("$.run_authorization") for error in errors), errors


def _case_owner_item_const_removed() -> tuple[dict, dict]:
    document = _valid()
    document["owner_approval"]["item_id"] = "AUTHZ"
    schemas = _schemas()
    schema = schemas[c.LIVE_TARGET_CONTRACT_SCHEMA_NAME]
    del schema["properties"]["owner_approval"]["properties"]["item_id"]["const"]
    return document, schemas


def _case_item_ids_const_removed() -> tuple[dict, dict]:
    document = _valid()
    document["run_authorization"]["item_ids"] = ["AUTHZ"]
    schemas = _schemas()
    schema = schemas[c.LIVE_TARGET_CONTRACT_SCHEMA_NAME]
    del schema["properties"]["run_authorization"]["properties"]["item_ids"]["const"]
    return document, schemas


def _case_owner_ruling_record_pin_removed() -> tuple[dict, dict]:
    document = _valid()
    document["owner_approval"]["ruling_record"]["commit"] = _PHASE_TWENTY_EIGHT_RULING_COMMIT
    schemas = _schemas()
    schema = schemas[c.LIVE_TARGET_CONTRACT_SCHEMA_NAME]
    schema["properties"]["owner_approval"]["properties"]["ruling_record"]["allOf"].pop(1)
    return document, schemas


def _case_run_authorization_ruling_record_pin_removed() -> tuple[dict, dict]:
    document = _valid()
    document["run_authorization"]["ruling_record"]["path"] = _PHASE_TWENTY_EIGHT_RECORD_PATH
    schemas = _schemas()
    schema = schemas[c.LIVE_TARGET_CONTRACT_SCHEMA_NAME]
    schema["properties"]["run_authorization"]["properties"]["ruling_record"]["allOf"].pop(1)
    return document, schemas


@pytest.mark.parametrize(
    "build_case",
    [
        _case_owner_item_const_removed,
        _case_item_ids_const_removed,
        _case_owner_ruling_record_pin_removed,
        _case_run_authorization_ruling_record_pin_removed,
    ],
)
def test_the_reference_consts_are_load_bearing(build_case) -> None:
    document, schemas = build_case()
    assert c.live_target_contract_errors(document, schemas=schemas) == []


def test_no_authorization_id_or_approval_text_is_minted_or_copied() -> None:
    record_text = _record_at_ruling_commit()
    owner_notes = ruled_notes(record_text)["OWNER"]
    schema_text = (c.SCHEMA_DIR / c.LIVE_TARGET_CONTRACT_SCHEMA_NAME).read_text(encoding="utf-8")
    fixture_text = FIXTURE_PATH.read_text(encoding="utf-8")
    assert owner_notes not in schema_text
    assert owner_notes not in fixture_text

    schema = c.load_schema(c.LIVE_TARGET_CONTRACT_SCHEMA_NAME)
    owner_properties = set(schema["properties"]["owner_approval"]["properties"].keys())
    assert owner_properties == {"ruling_record", "item_id"}
    authz_properties = set(schema["properties"]["run_authorization"]["properties"].keys())
    assert authz_properties == {"ruling_record", "item_ids"}

    def _all_property_names(node: object) -> set[str]:
        names: set[str] = set()
        if isinstance(node, dict):
            for key, value in node.items():
                if key == "properties" and isinstance(value, dict):
                    names.update(value.keys())
                names.update(_all_property_names(value))
        elif isinstance(node, list):
            for item in node:
                names.update(_all_property_names(item))
        return names

    assert not any("authorization_id" in name for name in _all_property_names(schema))
    assert "github.com/" not in schema_text


# ---------------------------------------------------------------------------------------------
# Pitfall 3: additionalProperties: false at every object level
# ---------------------------------------------------------------------------------------------


def test_every_object_level_rejects_an_undeclared_key() -> None:
    base = _valid()
    paths = _dict_node_paths(base)
    raw = FIXTURE_PATH.read_bytes()
    assert len(paths) == raw.count(b"{"), (len(paths), raw.count(b"{"))
    assert len(paths) >= 6, paths

    for path in paths:
        mutated = _inject_at(base, path, "unexpected_extra_key", "intruder")
        errors = c.live_target_contract_errors(mutated)
        assert errors, f"undeclared key accepted at {path or ('<root>',)}"


def test_every_object_schema_declares_additional_properties_false() -> None:
    schema = c.load_schema(c.LIVE_TARGET_CONTRACT_SCHEMA_NAME)
    assert _open_object_problems(schema) == []
    nodes = _schema_object_nodes(schema)
    assert len(nodes) >= 4, nodes

    registry = c.build_registry()
    resolver = registry.resolver(base_uri=schema["$id"])
    resolved = resolver.lookup(
        "demo1a_contract_defs.schema.json#/$defs/ruling_record_citation"
    ).contents
    assert resolved.get("additionalProperties") is False


def test_the_additional_properties_sweep_fires_on_a_planted_open_object() -> None:
    schema = c.load_schema(c.LIVE_TARGET_CONTRACT_SCHEMA_NAME)

    without_repository_additional_properties = copy.deepcopy(schema)
    del without_repository_additional_properties["properties"]["repository"][
        "additionalProperties"
    ]
    assert _open_object_problems(without_repository_additional_properties) != []

    with_planted_open_object = copy.deepcopy(schema)
    with_planted_open_object["properties"]["planted"] = {"type": "object"}
    assert _open_object_problems(with_planted_open_object) != []

    assert _open_object_problems({}) == ["no object node"]


@pytest.mark.parametrize("path", [(), ("repository",), ("owner_approval",)])
def test_the_undeclared_key_ban_is_load_bearing(path: tuple[str, ...]) -> None:
    document = _inject_at(_valid(), path, "unexpected_extra_key", "intruder")
    schemas = _schemas()
    schema = schemas[c.LIVE_TARGET_CONTRACT_SCHEMA_NAME]
    node = _object_node_for_path(schema, path)
    del node["additionalProperties"]
    assert c.live_target_contract_errors(document, schemas=schemas) == []


# ---------------------------------------------------------------------------------------------
# T-29-06: every $ref resolves through the registry (the vacuity trap, closed)
# ---------------------------------------------------------------------------------------------


def test_every_ref_in_the_live_target_contract_resolves_through_the_registry() -> None:
    schema = c.load_schema(c.LIVE_TARGET_CONTRACT_SCHEMA_NAME)
    registry = c.build_registry()
    assert _unresolvable_refs(schema, registry) == []
    assert len(_collect_refs(schema)) >= 4


def test_the_ref_resolution_check_fires_on_an_unresolvable_ref() -> None:
    schema = copy.deepcopy(c.load_schema(c.LIVE_TARGET_CONTRACT_SCHEMA_NAME))
    schema["properties"]["planted"] = {
        "$ref": "demo1a_contract_defs.schema.json#/$defs/no_such_def"
    }
    registry = c.build_registry()
    assert _unresolvable_refs(schema, registry) != []

    ref_free_schema = {"$id": schema["$id"], "type": "object"}
    assert _unresolvable_refs(ref_free_schema, registry) == ["no $ref"]


# ---------------------------------------------------------------------------------------------
# T-29-04/LCONTRACT-02: the fixture contract still refuses a live tuple, in both directions
# ---------------------------------------------------------------------------------------------


def test_demo1a_refuses_live_target_tuple_by_its_own_unmodified_constants() -> None:
    errors = demo1a_contracts.target_contract_errors(_valid())
    assert errors
    prefixes = {error.split(":", 1)[0] for error in errors}
    for expected in ("$.authority_domain", "$.contract_kind", "$.repository.repository_kind"):
        assert expected in prefixes, (expected, prefixes)


_LIVE_CONST_GRAFT_CASES: Final[tuple[tuple[str, tuple[str, ...], tuple, tuple], ...]] = (
    (
        "authority_domain",
        ("authority_domain",),
        ("properties", "authority_domain", "const"),
        ("properties", "authority_domain", "const"),
    ),
    (
        "contract_kind",
        ("contract_kind",),
        ("properties", "contract_kind", "const"),
        ("properties", "contract_kind", "const"),
    ),
    (
        "repository.repository_kind",
        ("repository", "repository_kind"),
        KIND_POINTER,
        ("properties", "repository", "properties", "repository_kind", "const"),
    ),
)


@pytest.mark.parametrize("label, path, live_pointer, demo1a_pointer", _LIVE_CONST_GRAFT_CASES)
def test_demo1a_refuses_live_constants_one_at_a_time(
    label: str, path: tuple[str, ...], live_pointer: tuple, demo1a_pointer: tuple
) -> None:
    live_schema = c.load_schema(c.LIVE_TARGET_CONTRACT_SCHEMA_NAME)
    live_const = _at(live_schema, live_pointer)
    document = json.loads(DEMO1A_FIXTURE_PATH.read_bytes().decode("utf-8"))
    target = document
    for segment in path[:-1]:
        target = target[segment]
    target[path[-1]] = live_const

    errors = demo1a_contracts.target_contract_errors(document)
    assert len(errors) == 1, (label, errors)
    expected_prefix = "$." + ".".join(path)
    assert errors[0].startswith(expected_prefix), (label, errors)


@pytest.mark.parametrize("label, path, live_pointer, demo1a_pointer", _LIVE_CONST_GRAFT_CASES)
def test_demo1a_refuses_live_constants_because_of_its_consts(
    label: str, path: tuple[str, ...], live_pointer: tuple, demo1a_pointer: tuple
) -> None:
    live_schema = c.load_schema(c.LIVE_TARGET_CONTRACT_SCHEMA_NAME)
    live_const = _at(live_schema, live_pointer)
    document = json.loads(DEMO1A_FIXTURE_PATH.read_bytes().decode("utf-8"))
    target = document
    for segment in path[:-1]:
        target = target[segment]
    target[path[-1]] = live_const

    schemas = copy.deepcopy(demo1a_contracts.load_contract_schemas())
    demo1a_schema = schemas[demo1a_contracts.TARGET_CONTRACT_SCHEMA_NAME]
    _del_at(demo1a_schema, demo1a_pointer)
    errors = demo1a_contracts.target_contract_errors(document, schemas=schemas)
    assert errors == [], (label, errors)


def test_the_live_contract_refuses_the_demo1a_fixture_contract() -> None:
    demo1a_fixture = json.loads(DEMO1A_FIXTURE_PATH.read_bytes().decode("utf-8"))
    errors = c.live_target_contract_errors(demo1a_fixture)
    assert errors
    prefixes = {error.split(":", 1)[0] for error in errors}
    for expected in ("$.authority_domain", "$.contract_kind", "$.repository.repository_kind"):
        assert expected in prefixes, (expected, prefixes)
