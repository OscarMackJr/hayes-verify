"""CONTRACT-01 negative controls: the target contract binds repository identity to an exact
40-hex commit SHA, resolved through a cross-file `$ref` against the shared `$defs` schema
(D21-06), with `additionalProperties: false` at every object level.

Every rejection test mutates a `copy.deepcopy` of the committed valid fixture by exactly one
targeted change -- never a hand-typed document -- so a passing test proves the SCHEMA rejects
that mutation, not that some hand-built object was already invalid. The positive control
(`test_the_valid_target_contract_fixture_validates_with_zero_errors`) is what makes every
rejection test meaningful: without it, every rejection test below could be passing because the
schema rejects everything.

The `_weakened_defs` legs are the load-bearing proof CLAUDE.md's threat-model rule requires: a
mitigation that removes its own constraint and observes the invalid document accepted, rather
than merely asserting that a constraint exists.

Plan 21-01 Task 2 appends the full CONTRACT-01 edge set (tag, short SHA, the 40-hex boundary, the
trailing-newline acceptance closed by `minLength`/`maxLength`, case and full-width-digit
encoding, empty/null/missing, a `branch` field beside the SHA), the every-object-level
undeclared-key controls (T-21-03) with their own load-bearing leg, the `$ref`-resolution proof
(T-21-04) and the shared-`$defs`-uniqueness sweep (D21-06), and the insertion-order-independence
proof for `document_sha256` (D21-05). The undeclared-key controls were observed RED against a
working copy of `schemas/demo1a_target_contract.schema.json` with `repository.additionalProperties`
removed by hand, then the schema was restored by hand -- see `21-RED-OBSERVATIONS.md` § 21-01 Task
2 for the quoted run.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_target_contract_schema.py
"""

from __future__ import annotations

import copy
import json
from collections.abc import Mapping
from pathlib import Path
from typing import Final

import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_contracts as c
from hayes_verify.aa4_run_record_sink import serialize_record

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SCHEMA_DIR: Final[Path] = REPO_ROOT / "schemas"
FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1a" / "contracts" / "target_contract.valid.json"
)

# Phase 20's own two `demo1a_` schemas, closed (CLAUDE.md § Repository overrides 15). Named here
# so the shared-`$defs` uniqueness sweep below can exclude them by pinned name rather than by an
# open-ended heuristic.
_PHASE_TWENTY_CLOSED_SCHEMAS: Final[tuple[str, ...]] = (
    "demo1a_reconciliation_record.schema.json",
    "demo1a_adoption_manifest.schema.json",
)

# The sentinel parametrize case for "the key is absent entirely" in
# `test_an_empty_null_or_missing_commit_sha_is_rejected` -- distinct from both `""` and `None`,
# which are themselves values a real `commit_sha` could (wrongly) hold.
_DELETE_KEY: Final[object] = object()


def _valid() -> dict:
    """A fresh `json.loads` of the committed valid fixture -- never a shared mutable object."""
    return json.loads(FIXTURE_PATH.read_bytes().decode("utf-8"))


def _weakened_defs(pointer_keys: tuple[str, ...]) -> dict[str, dict]:
    """A deep copy of `load_contract_schemas()` with the named keys deleted from
    `$defs.commit_sha` in the shared defs schema -- the seam the load-bearing legs use to prove a
    constraint is what makes a negative control fire, by removing it and observing the invalid
    document accepted."""
    schemas = copy.deepcopy(c.load_contract_schemas())
    commit_sha_def = schemas[c.CONTRACT_DEFS_SCHEMA_NAME]["$defs"]["commit_sha"]
    for key in pointer_keys:
        commit_sha_def.pop(key, None)
    return schemas


# ---------------------------------------------------------------------------------------------
# The positive control
# ---------------------------------------------------------------------------------------------


def test_the_valid_target_contract_fixture_validates_with_zero_errors() -> None:
    assert c.target_contract_errors(_valid()) == []


# ---------------------------------------------------------------------------------------------
# T-21-01: a branch, tag, ref or short SHA is rejected
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("branch_name", ["main", "feature/demo1a", "refs/heads/main"])
def test_a_target_contract_naming_a_branch_is_rejected(branch_name: str) -> None:
    document = _valid()
    document["repository"]["commit_sha"] = branch_name
    errors = c.target_contract_errors(document)
    assert errors, f"branch name accepted: {branch_name!r}"
    assert all(error.startswith("$.repository.commit_sha: ") for error in errors), errors


def test_the_commit_sha_constraint_is_load_bearing() -> None:
    """With `pattern`, `minLength` and `maxLength` removed from an in-memory copy of the shared
    defs schema, the same branch-name document validates with zero errors -- proving the
    rejection above fires because of that constraint, not for some unrelated reason."""
    document = _valid()
    document["repository"]["commit_sha"] = "main"
    weakened = _weakened_defs(("pattern", "minLength", "maxLength"))
    assert c.target_contract_errors(document, schemas=weakened) == []


# ---------------------------------------------------------------------------------------------
# T-21-05/D21-05: one canonical-JSON definition
# ---------------------------------------------------------------------------------------------


def test_canonical_json_bytes_equal_the_run_record_sink_serializer() -> None:
    document = {"b": 1, "a": "é", "c": {"z": None, "y": [2, 1]}}
    expected = serialize_record(document).encode("utf-8")
    actual = c.canonical_json_bytes(document)
    assert actual == expected
    assert actual.endswith(b"\n")
    assert not actual.endswith(b"\n\n")
    assert actual.count(b"\n") == expected.count(b"\n")
    # Array order is kept -- canonicalisation sorts object keys, never array elements.
    assert b'"y": [\n      2,\n      1\n    ]' in actual


# ---------------------------------------------------------------------------------------------
# T-21-01 (Task 2): a tag or a short SHA is rejected
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("tag_name", ["v3.0", "refs/tags/v3.0"])
def test_a_target_contract_naming_a_tag_is_rejected(tag_name: str) -> None:
    document = _valid()
    document["repository"]["commit_sha"] = tag_name
    errors = c.target_contract_errors(document)
    assert errors, f"tag accepted: {tag_name!r}"
    assert all(error.startswith("$.repository.commit_sha: ") for error in errors), errors


@pytest.mark.parametrize("short_sha", ["62a8955", "62a8955dc28d", "HEAD"])
def test_a_target_contract_naming_a_short_sha_is_rejected(short_sha: str) -> None:
    document = _valid()
    document["repository"]["commit_sha"] = short_sha
    errors = c.target_contract_errors(document)
    assert errors, f"short SHA accepted: {short_sha!r}"
    assert all(error.startswith("$.repository.commit_sha: ") for error in errors), errors


# ---------------------------------------------------------------------------------------------
# T-21-02 (Task 2): the 40-hex boundary, and the trailing-newline / encoding edges
# ---------------------------------------------------------------------------------------------


def test_a_forty_hex_sha_boundary_accepts_forty_and_rejects_thirty_nine_and_forty_one() -> None:
    document = _valid()

    document["repository"]["commit_sha"] = "a" * 40
    assert c.target_contract_errors(document) == []

    document["repository"]["commit_sha"] = "a" * 39
    errors_39 = c.target_contract_errors(document)
    assert errors_39, "39-hex accepted"
    assert all(error.startswith("$.repository.commit_sha: ") for error in errors_39), errors_39

    document["repository"]["commit_sha"] = "a" * 41
    errors_41 = c.target_contract_errors(document)
    assert errors_41, "41-hex accepted"
    assert all(error.startswith("$.repository.commit_sha: ") for error in errors_41), errors_41


def test_a_forty_hex_sha_followed_by_a_newline_is_rejected() -> None:
    """Measured 2026-09-17: `Draft202012Validator({"type": "string", "pattern":
    "^[0-9a-f]{40}$"})` reports **zero** errors for forty `a` characters followed by a newline,
    because Python `re` lets `$` match immediately before a trailing newline. The shared
    `commit_sha` definition's `minLength`/`maxLength` (both 40) are what close that acceptance --
    a 41-character string, trailing newline included, fails `maxLength` even though it still
    matches the pattern."""
    document = _valid()
    document["repository"]["commit_sha"] = "a" * 40 + "\n"
    errors = c.target_contract_errors(document)
    assert errors, "trailing-newline SHA accepted"
    assert all(error.startswith("$.repository.commit_sha: ") for error in errors), errors


def test_an_uppercase_or_full_width_digit_sha_is_rejected() -> None:
    document = _valid()

    document["repository"]["commit_sha"] = "A" * 40
    errors_upper = c.target_contract_errors(document)
    assert errors_upper, "uppercase SHA accepted"
    assert all(
        error.startswith("$.repository.commit_sha: ") for error in errors_upper
    ), errors_upper

    full_width_zero = chr(0xFF10)  # U+FF10 FULLWIDTH DIGIT ZERO
    document["repository"]["commit_sha"] = full_width_zero * 40
    errors_full_width = c.target_contract_errors(document)
    assert errors_full_width, "full-width-digit SHA accepted"
    assert all(
        error.startswith("$.repository.commit_sha: ") for error in errors_full_width
    ), errors_full_width


# ---------------------------------------------------------------------------------------------
# T-21-01 (Task 2): empty, null or missing commit_sha, and an empty document
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "commit_sha_value", ["", None, _DELETE_KEY], ids=["empty_string", "null", "missing_key"]
)
def test_an_empty_null_or_missing_commit_sha_is_rejected(commit_sha_value: object) -> None:
    document = _valid()
    if commit_sha_value is _DELETE_KEY:
        del document["repository"]["commit_sha"]
    else:
        document["repository"]["commit_sha"] = commit_sha_value
    errors = c.target_contract_errors(document)
    assert errors, f"accepted: {commit_sha_value!r}"

    empty_errors = c.target_contract_errors({})
    assert empty_errors
    for key in ("schema_version", "contract_kind", "authority_domain", "target_id", "repository"):
        assert any(key in error for error in empty_errors), (key, empty_errors)


# ---------------------------------------------------------------------------------------------
# T-21-03: an undeclared field is rejected everywhere, and the ban is load-bearing
# ---------------------------------------------------------------------------------------------


def test_a_branch_field_beside_the_sha_is_rejected() -> None:
    document = _valid()
    document["repository"]["branch"] = "main"
    errors = c.target_contract_errors(document)
    assert errors, "undeclared branch field accepted beside a valid SHA"


def _dict_node_paths(document: dict) -> list[tuple[str, ...]]:
    """Every dict node in `document`, as a key-path tuple from the root (`()` for the root
    itself). Walks only dict values -- no array in this contract's shape ever carries an object
    this schema constrains with `additionalProperties`."""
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


def test_every_object_level_rejects_an_undeclared_key() -> None:
    base = _valid()
    paths = _dict_node_paths(base)
    assert len(paths) == 2, paths  # the root document, and `repository`

    for path in paths:
        mutated = _inject_at(base, path, "unexpected_extra_key", "intruder")
        errors = c.target_contract_errors(mutated)
        assert errors, f"undeclared key accepted at {path or ('<root>',)}"


def _schema_object_nodes(schema: object) -> list[dict]:
    """Every dict node anywhere inside `schema` (recursing through `properties`, `$defs`, and
    any other nested mapping or list) that carries `"type": "object"`.

    Narrowed from `"properties" in node or ...` to `"type": "object"` alone (21-02 Task 2, Rule 1
    fix): this walker runs over every schema `c.load_contract_schemas()` returns, and 21-02 added
    `demo1a_supported_control_profile.schema.json`, whose `$defs.approval` carries two `if`
    conditionals that each have their own `properties` key (matching only `approval_kind`'s value)
    without being a full object schema of their own -- neither `if` block declares, or should
    declare, `additionalProperties`. A bare `"properties" in node` match flagged both and failed
    this test for the wrong reason; matching on `"type": "object"` alone does not, and every real
    object node this test itself was written against (`demo1a_target_contract.schema.json`'s root
    and `repository`, `demo1a_contract_defs.schema.json`'s `ruling_record_citation`) already
    declares `"type": "object"` explicitly, so no true positive is lost."""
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


def test_every_object_schema_declares_additional_properties_false() -> None:
    schemas = c.load_contract_schemas()
    nodes: list[dict] = []
    for schema in schemas.values():
        nodes.extend(_schema_object_nodes(schema))
    assert len(nodes) >= 2, nodes
    for node in nodes:
        assert node.get("additionalProperties") is False, node


def test_the_undeclared_key_ban_is_load_bearing() -> None:
    """With root `additionalProperties` deleted from an in-memory copy of the target schema, the
    root-level undeclared-key injection validates with zero errors -- proving the rejection above
    fires because of that constraint."""
    document = _valid()
    document["unexpected_extra_key"] = "intruder"

    schemas = copy.deepcopy(c.load_contract_schemas())
    del schemas[c.TARGET_CONTRACT_SCHEMA_NAME]["additionalProperties"]
    assert c.target_contract_errors(document, schemas=schemas) == []


# ---------------------------------------------------------------------------------------------
# T-21-04: every `$ref` resolves through the registry (the vacuity trap, closed)
# ---------------------------------------------------------------------------------------------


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


def test_every_ref_in_the_contract_schemas_resolves_through_the_registry() -> None:
    schemas = c.load_contract_schemas()
    registry = c.build_registry(schemas)
    collected = 0
    for schema in schemas.values():
        resolver = registry.resolver(base_uri=schema["$id"])
        for ref in _collect_refs(schema):
            resolver.lookup(ref)  # raises if the $ref does not resolve
            collected += 1
    assert collected >= 2, collected


# ---------------------------------------------------------------------------------------------
# D21-05/D21-06: insertion-order independence, and the shared-defs uniqueness sweep
# ---------------------------------------------------------------------------------------------


def _reversed_order(node: object) -> object:
    """`node` rebuilt with every dict's key insertion order reversed, recursively. Values
    themselves are unchanged; only iteration order at each dict level differs."""
    if isinstance(node, dict):
        return {key: _reversed_order(node[key]) for key in reversed(list(node.keys()))}
    if isinstance(node, list):
        return [_reversed_order(item) for item in node]
    return node


def test_document_sha256_is_independent_of_key_insertion_order() -> None:
    base = _valid()
    reversed_document = _reversed_order(base)
    assert list(reversed_document.keys()) != list(base.keys())  # sanity: order really differs

    assert c.document_sha256(base) == c.document_sha256(reversed_document)
    assert c.canonical_json_bytes(base) == c.canonical_json_bytes(reversed_document)


def test_the_commit_sha_pattern_is_defined_once_in_the_shared_defs() -> None:
    pattern_literal = "[0-9a-f]{40}"

    defs_text = (SCHEMA_DIR / c.CONTRACT_DEFS_SCHEMA_NAME).read_text(encoding="utf-8")
    assert defs_text.count(pattern_literal) == 1, defs_text.count(pattern_literal)

    excluded = {c.CONTRACT_DEFS_SCHEMA_NAME, *_PHASE_TWENTY_CLOSED_SCHEMAS}
    checked = 0
    for path in sorted(SCHEMA_DIR.glob("demo1a_*.schema.json")):
        if path.name in excluded:
            continue
        checked += 1
        text = path.read_text(encoding="utf-8")
        assert pattern_literal not in text, path.name
    assert checked >= 1, "no non-excluded demo1a_*.schema.json file was checked"


# ---------------------------------------------------------------------------------------------
# CR-01 (21-10 Task 1): the trailing-newline pattern-acceptance bug, generalised. Measured
# 2026-09-17 over all four `schemas/demo1a_*.schema.json` contract schemas: sixteen nodes declare
# both `type: string` and a `pattern`; seven pin `minLength` equal to `maxLength` and reject a
# trailing newline (`commit_sha`, `sha256_hex`, `calendar_date`, `control_id`, `utc_timestamp`,
# `run_id`, `evidence_record_id`); the other nine did not, before this task's fix: `target_id`,
# `semantic_version`, `evidence_source_class`, `condition_code`, `binding_id`,
# `repository_relative_path`, the target contract's inline `repository.repository_name`, the
# profile's inline `profile_id`, and the package's inline `evidence_record.source`.
# ---------------------------------------------------------------------------------------------


# The guard's own pointer. Its inner `not` subschema itself declares `type: string` beside a
# `pattern` (the C0/DEL character class) -- which is exactly what the sweep below looks for -- but
# it is the enforcement mechanism, not a contract field the mechanism protects, and it can never
# carry an `allOf` reference to itself. `_pattern_bearing_string_nodes` never recurses into it, so
# the guard is never swept as an unprotected field of its own making.
_GUARD_DEFINITION_POINTER: Final[str] = "#/$defs/no_control_characters"


def _pattern_bearing_string_nodes(
    schemas: Mapping[str, dict] | None = None,
) -> list[tuple[str, str, dict]]:
    """Every `(schema_name, json_pointer, node)` in `schemas` (default `load_contract_schemas()`)
    whose node is a dict declaring `type: string` together with a string `pattern`. Walks dict
    values and list items alike, so a pattern-bearing node nested inside an array would still be
    found. `json_pointer` is a `#`-prefixed fragment usable directly against the node's own
    schema `$id` (e.g. `#/$defs/target_id`). Never recurses into the shared guard's own
    definition (see `_GUARD_DEFINITION_POINTER`)."""
    resolved = c.load_contract_schemas() if schemas is None else schemas
    found: list[tuple[str, str, dict]] = []

    def _walk(schema_name: str, node: object, pointer: str) -> None:
        if schema_name == c.CONTRACT_DEFS_SCHEMA_NAME and pointer == _GUARD_DEFINITION_POINTER:
            return
        if isinstance(node, dict):
            if node.get("type") == "string" and isinstance(node.get("pattern"), str):
                found.append((schema_name, pointer, node))
            for key, value in node.items():
                _walk(schema_name, value, f"{pointer}/{key}")
        elif isinstance(node, list):
            for index, item in enumerate(node):
                _walk(schema_name, item, f"{pointer}/{index}")

    for schema_name, schema in resolved.items():
        _walk(schema_name, schema, "#")

    return found


def _is_protected(node: dict) -> bool:
    """True if `node` pins `minLength` equal to `maxLength` (both present, an exact length pin
    that a trailing-newline value falls outside of), or carries an `allOf` entry whose `$ref`
    ends with the shared guard's own pointer (a local or cross-file reference both end the same
    way: `.../$defs/no_control_characters`)."""
    min_length = node.get("minLength")
    max_length = node.get("maxLength")
    if min_length is not None and max_length is not None and min_length == max_length:
        return True
    for entry in node.get("allOf", []):
        ref = entry.get("$ref") if isinstance(entry, dict) else None
        if isinstance(ref, str) and ref.endswith("#/$defs/no_control_characters"):
            return True
    return False


# One value matching each pattern literal found by the sweep, pinned so a newly-added
# pattern-bearing field cannot go untested by accident (the covering test below names the
# missing pattern explicitly rather than silently skipping it).
_PATTERN_SAMPLES: Final[dict[str, str]] = {
    "^[0-9a-f]{40}$": "a" * 40,
    "^[0-9a-f]{64}$": "a" * 64,
    "^TARGET-[a-z0-9][a-z0-9-]{0,62}$": "TARGET-demo1a-fixture",
    "^[0-9]{4}-[0-9]{2}-[0-9]{2}$": "2026-09-17",
    "^EMS-CTRL-[0-9]{3}$": "EMS-CTRL-901",
    "^(0|[1-9][0-9]*)[.](0|[1-9][0-9]*)[.](0|[1-9][0-9]*)$": "1.0.0",
    "^[A-Z][A-Z0-9_]{2,63}$": "FIXTURE_REPOSITORY_CONTENT",
    "^[a-z][a-z0-9_.]{2,127}$": "fixture.collector.repository_content",
    "^[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*$": "demo1a-fixture-repository/README.md",
    "^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$": "2026-09-17T00:00:00Z",
    "^RUN-[0-9]{8}T[0-9]{6}Z-[0-9a-f]{8}$": "RUN-20260917T000000Z-0a1b2c3d",
    "^EV-[0-9]{4}$": "EV-0001",
    "^[a-z0-9][a-z0-9._-]{0,99}$": "demo1a-fixture-repository",
    "^PROFILE-[a-z0-9][a-z0-9-]{0,62}$": "PROFILE-demo1a-fixture",
    "^fixture:[^ \\t\\r\\n]+$": "fixture:demo1a-fixture-repository/README.md",
}


def _errors_for_pointer(
    schema_name: str,
    pointer: str,
    instance: object,
    *,
    schemas: Mapping[str, dict] | None = None,
) -> list[str]:
    """Validation messages for `instance` against the node at `pointer` (a `#`-prefixed JSON
    Pointer fragment) inside `schemas[schema_name]`, resolved through the same `registry=` seam
    every public validator in `demo1a_contracts` uses -- the generalisation of
    `c.definition_errors` to any pointer, not only an immediate `$defs` entry, needed because two
    of the sixteen nodes (`repository.repository_name`, `evidence_record.source`) are inline
    `properties` nodes rather than `$defs` entries."""
    resolved = c.load_contract_schemas() if schemas is None else schemas
    registry = c.build_registry(resolved)
    wrapper = {"$ref": f"{resolved[schema_name]['$id']}{pointer}"}
    validator = Draft202012Validator(wrapper, registry=registry)
    return sorted(
        f"{error.json_path}: {error.message}" for error in validator.iter_errors(instance)
    )


def test_the_pattern_sample_map_covers_every_pattern_bearing_definition() -> None:
    nodes = _pattern_bearing_string_nodes()
    assert len(nodes) >= 16, len(nodes)
    for schema_name, pointer, node in nodes:
        pattern = node["pattern"]
        assert pattern in _PATTERN_SAMPLES, (
            f"no sample pinned for pattern {pattern!r} at {schema_name}{pointer} -- add an entry "
            "to _PATTERN_SAMPLES matching this pattern before adding the field"
        )
        sample = _PATTERN_SAMPLES[pattern]
        errors = _errors_for_pointer(schema_name, pointer, sample)
        assert errors == [], (schema_name, pointer, sample, errors)


def test_every_pattern_bearing_string_definition_is_protected() -> None:
    nodes = _pattern_bearing_string_nodes()
    assert len(nodes) >= 16, len(nodes)
    unprotected = [
        f"{schema_name}{pointer}" for schema_name, pointer, node in nodes if not _is_protected(node)
    ]
    assert unprotected == [], unprotected


def test_the_protection_sweep_fires_on_a_planted_unprotected_definition() -> None:
    """Non-vacuity: the same computation, run over a deep copy of the loaded schemas carrying one
    planted definition that declares a type and a pattern and nothing else, reports exactly that
    planted pointer as unprotected. Withholding the protection, never renaming a real field, is
    what a reader must see fail."""
    schemas = copy.deepcopy(c.load_contract_schemas())
    schemas[c.CONTRACT_DEFS_SCHEMA_NAME]["$defs"]["planted_unprotected_field"] = {
        "type": "string",
        "pattern": "^PLANTED-[a-z]+$",
    }
    nodes = _pattern_bearing_string_nodes(schemas)
    unprotected = {
        f"{schema_name}{pointer}" for schema_name, pointer, node in nodes if not _is_protected(node)
    }
    planted_pointer = f"{c.CONTRACT_DEFS_SCHEMA_NAME}#/$defs/planted_unprotected_field"
    assert planted_pointer in unprotected, unprotected


def test_every_pattern_bearing_string_definition_rejects_a_trailing_newline_value() -> None:
    """The empirical leg: the structural test above proves the guard is declared; this one proves
    it bites. For each of the sixteen nodes, the pinned sample validates cleanly while the same
    sample with a newline appended produces at least one error."""
    nodes = _pattern_bearing_string_nodes()
    assert len(nodes) >= 16, len(nodes)
    unprotected_against_newline: list[str] = []
    for schema_name, pointer, node in nodes:
        sample = _PATTERN_SAMPLES[node["pattern"]]
        clean_errors = _errors_for_pointer(schema_name, pointer, sample)
        assert clean_errors == [], (schema_name, pointer, sample, clean_errors)
        newline_errors = _errors_for_pointer(schema_name, pointer, sample + "\n")
        if not newline_errors:
            unprotected_against_newline.append(f"{schema_name}{pointer}")
    assert unprotected_against_newline == [], unprotected_against_newline


# Every control character the guard must reject, built from its code point rather than written
# into this file as a literal escape (LF, TAB, NUL, DEL).
_GUARD_REJECTED_CODE_POINTS: Final[tuple[int, ...]] = (0x0A, 0x09, 0x00, 0x7F)


def test_the_control_character_guard_admits_clean_strings_and_every_non_string_instance() -> None:
    schemas = c.load_contract_schemas()
    defs_node = schemas[c.CONTRACT_DEFS_SCHEMA_NAME].get("$defs", {})
    assert "no_control_characters" in defs_node, (
        "guard $defs.no_control_characters is missing from "
        f"{c.CONTRACT_DEFS_SCHEMA_NAME}"
    )

    registry = c.build_registry(schemas)
    wrapper = {
        "$ref": (
            f"{schemas[c.CONTRACT_DEFS_SCHEMA_NAME]['$id']}#/$defs/no_control_characters"
        )
    }
    validator = Draft202012Validator(wrapper, registry=registry)

    for clean_instance in ("token", 42, None, []):
        assert list(validator.iter_errors(clean_instance)) == [], clean_instance

    for code_point in _GUARD_REJECTED_CODE_POINTS:
        offending_instance = "token" + chr(code_point)
        errors = list(validator.iter_errors(offending_instance))
        assert errors, hex(code_point)


@pytest.mark.parametrize(
    "field_path",
    [("target_id",), ("repository", "repository_name")],
    ids=["target_id", "repository_repository_name"],
)
def test_a_trailing_newline_in_a_pattern_only_target_field_is_rejected(
    field_path: tuple[str, ...],
) -> None:
    document = _valid()
    target = document
    for segment in field_path[:-1]:
        target = target[segment]
    target[field_path[-1]] = target[field_path[-1]] + "\n"

    errors = c.target_contract_errors(document)
    assert errors, field_path
    dotted = ".".join(field_path)
    assert any(error.startswith(f"$.{dotted}: ") for error in errors), errors


def test_the_trailing_newline_guard_is_load_bearing() -> None:
    """With the `allOf` guard removed from `$defs.target_id` in a deep copy of
    `load_contract_schemas()`, the same trailing-newline document validates with `[]` through the
    `schemas=` seam -- proving the rejection above fires because of that constraint."""
    document = _valid()
    document["target_id"] = document["target_id"] + "\n"

    schemas = copy.deepcopy(c.load_contract_schemas())
    schemas[c.CONTRACT_DEFS_SCHEMA_NAME]["$defs"]["target_id"].pop("allOf", None)
    assert c.target_contract_errors(document, schemas=schemas) == []


def _all_pattern_literals() -> list[str]:
    """Every `pattern` string literal anywhere in the four loaded contract schemas -- broader than
    `_pattern_bearing_string_nodes`, which only counts nodes carrying `type: string` beside the
    pattern: this also reaches `not`-only patterns (`repository_relative_path`'s dot-segment
    guard) and the composite `ruling_record_citation.path` prefix pattern."""
    patterns: list[str] = []

    def _walk(node: object) -> None:
        if isinstance(node, dict):
            pattern = node.get("pattern")
            if isinstance(pattern, str):
                patterns.append(pattern)
            for value in node.values():
                _walk(value)
        elif isinstance(node, list):
            for item in node:
                _walk(item)

    for schema in c.load_contract_schemas().values():
        _walk(schema)
    return patterns


def test_no_contract_schema_pattern_uses_a_non_portable_anchor() -> None:
    """No `pattern` string anywhere in the four contract schemas uses either end-of-string anchor
    Python's `re` adds beyond ECMA-262. Both anchors are built here from fragments so this file's
    own source never carries the offending shape contiguously, following the precedent
    `tests/test_demo1a_phase21_governance.py::test_the_bare_python_sweep_fires_on_an_injected_line`
    sets."""
    backslash = chr(0x5C)
    non_portable_anchors = (f"{backslash}Z", f"{backslash}A")
    patterns = _all_pattern_literals()
    assert len(patterns) >= 16, len(patterns)
    for pattern in patterns:
        for anchor in non_portable_anchors:
            assert anchor not in pattern, (pattern, anchor)
