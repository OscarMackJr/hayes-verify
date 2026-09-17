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

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_target_contract_schema.py
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1a_contracts as c
from hayes_verify.aa4_run_record_sink import serialize_record

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1a" / "contracts" / "target_contract.valid.json"
)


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
