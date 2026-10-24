"""Phase 44 plan 01, D44-04: the consumption ledger record, its builder, checker and schema.

What this file proves:

* D44-04: the record is exactly six members (`record_kind`, `schema_version`,
  `authorization_id`, `run_id`, `manifest_sha256`, `consumed_at_utc`), every value injected; it
  names no authorization window or scope, so the authorization body is never stored (D42-20).
  Its canonical bytes are the length and digest computed by hand at planning.
* The builder refuses every malformed input with ValueError, before building; the checker is
  total and reports one code per defect class; `consumption_document` reads back only canonical,
  well-formed bytes; the ledger file name is the authorization id.
* D41-14: the schema is closed, every string is constrained, the file is canonical text and its
  `$id` names neither `result` nor `evidence`. The builder's checker and the schema agree over a
  named mutation list, apart from the declared hand-stricter calendar-invalid instant.
* The finding codes equal their names, are outside the outcomes and the chain and journal code
  tuples, and the AA4 sealed-run-record schema rejects the record.

What it does not prove: the store's publish and read of the record are plan 44-02.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_consumption.py
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Final

import pytest
from demo3_schema_checks import (
    canonical_text as schema_canonical_text,
)
from demo3_schema_checks import (
    discovery_id_problems,
    name_shape_problems,
    open_object_problems,
    unconstrained_string_pointers,
)
from jsonschema import Draft202012Validator
from test_run_service_terminal import AA4_SCHEMA

import hayes_verify.run_service_chain as chain
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES, is_success_shaped

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schemas" / "run_service_consumption_record.schema.json"
SCHEMA_TEXT: Final[str] = SCHEMA_PATH.read_text(encoding="utf-8")
SCHEMA: Final[dict] = json.loads(SCHEMA_TEXT)

AUTHORIZATION_ID: Final[str] = "RSA-PHASE41-TEST-01"
RUN_ID: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
MANIFEST_SHA256: Final[str] = "570ccc194a2e90bba4ada184c51f9f6a09a1c7dca26a3da25d5cea8a104e0687"
CONSUMED_AT_UTC: Final[str] = "2026-10-17T12:00:00Z"
RECORD_SHA256: Final[str] = "beb795d130af5b62ae9914ef2c07acfb03afa7eacce7426f5c8078dcdb2fa9d6"
RECORD_LENGTH: Final[int] = 342
SIX_MEMBERS: Final[set[str]] = {
    "record_kind",
    "schema_version",
    "authorization_id",
    "run_id",
    "manifest_sha256",
    "consumed_at_utc",
}

# The longest well-formed id has 63 characters after `RSA-`; one more is over-long.
LONGEST_ID: Final[str] = "RSA-" + "A" * 63
MALFORMED: Final[dict[str, tuple[tuple[str, object], ...]]] = {
    "authorization_id": (
        ("lower_case", "RSA-a"),
        ("traversal", "..\\x"),
        ("over_long", "RSA-" + "A" * 64),
        ("trailing_dot", "RSA-PHASE41-TEST-01."),
        ("none", None),
    ),
    "run_id": (("hex_63", "SVC-" + "f" * 63),),
    "manifest_sha256": (("upper_case", MANIFEST_SHA256.upper()),),
    "consumed_at_utc": (
        ("offset_form", "2026-10-17T12:00:00+00:00"),
        ("calendar_invalid", "2026-02-30T12:00:00Z"),
        ("none", None),
    ),
}
HAND_STRICTER: Final[set[str]] = {"consumed_at_utc:calendar_invalid"}


def _inputs() -> dict:
    return {
        "authorization_id": AUTHORIZATION_ID,
        "run_id": RUN_ID,
        "manifest_sha256": MANIFEST_SHA256,
        "consumed_at_utc": CONSUMED_AT_UTC,
    }


def _record() -> dict:
    return chain.consumption_record_for(**_inputs())


def test_the_consumption_record_is_the_six_ruled_members() -> None:
    record = _record()
    assert set(record) == SIX_MEMBERS
    assert record["record_kind"] == "RUN_SERVICE_CONSUMPTION_RECORD"
    assert record["schema_version"] == "1"
    for name, value in _inputs().items():
        assert record[name] == value
    data = chain.record_bytes(record)
    assert len(data) == 342
    assert hashlib.sha256(data).hexdigest() == RECORD_SHA256
    assert len(data) == RECORD_LENGTH
    for key in record:
        words = set(key.split("_"))
        assert not words & {"window", "scope", "start", "end", "previous"}, key


def test_the_consumption_builder_refuses_what_it_must_not_record() -> None:
    assert chain.consumption_record_for(**{**_inputs(), "authorization_id": LONGEST_ID})
    refused = []
    for name, cases in MALFORMED.items():
        for label, value in cases:
            with pytest.raises(ValueError):
                chain.consumption_record_for(**{**_inputs(), name: value})
            refused.append(f"{name}:{label}")
    assert len(refused) == 10


def test_the_consumption_checker_is_total() -> None:
    record = _record()
    assert chain.consumption_record_problems(record) == ()
    extra = copy.deepcopy(record)
    extra["window_end_utc"] = "2026-11-01T00:00:00Z"
    missing = copy.deepcopy(record)
    del missing["consumed_at_utc"]
    for shape in (extra, missing, None, [record], 42, "record", {}):
        assert chain.consumption_record_problems(shape) == ("CONSUMPTION_FIELDS_MISMATCH",)
    for name, cases in MALFORMED.items():
        for label, value in cases:
            planted = {**record, name: value}
            found = chain.consumption_record_problems(planted)
            assert found == ("CONSUMPTION_VALUE_MALFORMED",), (name, label)
    for name in ("record_kind", "schema_version"):
        for value in ("2", None, 1, ["RUN_SERVICE_CONSUMPTION_RECORD"], {"a": 1}):
            planted = {**record, name: value}
            found = chain.consumption_record_problems(planted)
            assert found == ("CONSUMPTION_VALUE_MALFORMED",), (name, value)
    odd_keys = {1: 1, (2, 3): None, None: [], "run_id": object()}
    assert chain.consumption_record_problems(odd_keys) == ("CONSUMPTION_FIELDS_MISMATCH",)


def test_consumption_document_reads_only_canonical_well_formed_bytes() -> None:
    record = _record()
    data = chain.record_bytes(record)
    assert chain.consumption_document(data) == record
    compact = (json.dumps(record, sort_keys=True) + "\n").encode("utf-8")
    narrow = (json.dumps(record, indent=1, sort_keys=True) + "\n").encode("utf-8")
    trailing_space = data + b" "
    utf16 = (json.dumps(record, indent=2, sort_keys=True) + "\n").encode("utf-16")
    problem = chain.record_bytes({**record, "schema_version": "2"})
    for refused in (compact, narrow, trailing_space, utf16, b"null\n", b"\xff", problem, None):
        assert chain.consumption_document(refused) is None, refused


def test_the_consumption_name_is_the_authorization_id() -> None:
    assert chain.consumption_name("RSA-PHASE41-TEST-01") == "RSA-PHASE41-TEST-01.json"
    for _label, value in MALFORMED["authorization_id"]:
        with pytest.raises(ValueError):
            chain.consumption_name(value)


def test_the_consumption_schema_is_closed_and_every_string_is_constrained() -> None:
    assert open_object_problems(SCHEMA) == []
    assert unconstrained_string_pointers(SCHEMA) == []
    assert name_shape_problems(SCHEMA) == []
    assert discovery_id_problems(SCHEMA) == []
    assert SCHEMA_TEXT == schema_canonical_text(SCHEMA)
    assert SCHEMA["$id"] == (
        "https://hayes-verify.local/schemas/run_service_consumption_record.schema.json"
    )
    assert "result" not in SCHEMA["$id"]
    assert "evidence" not in SCHEMA["$id"]
    assert SCHEMA["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert SCHEMA["additionalProperties"] is False
    Draft202012Validator.check_schema(SCHEMA)
    assert sorted(SCHEMA["required"]) == sorted(SIX_MEMBERS)
    assert len(SCHEMA["required"]) == 6
    assert SCHEMA["properties"]["record_kind"]["const"] == "RUN_SERVICE_CONSUMPTION_RECORD"
    assert SCHEMA["properties"]["schema_version"]["const"] == "1"


def test_the_consumption_builder_agrees_with_its_schema() -> None:
    validator = Draft202012Validator(SCHEMA)
    record = _record()
    assert validator.is_valid(record)
    assert chain.consumption_record_problems(record) == ()
    mutations: list[tuple[str, dict]] = []
    extra = copy.deepcopy(record)
    extra["scope"] = {"commit_sha": "0" * 40}
    mutations.append(("extra_key", extra))
    for key in sorted(SIX_MEMBERS):
        removed = copy.deepcopy(record)
        del removed[key]
        mutations.append((f"removed:{key}", removed))
    for name, cases in MALFORMED.items():
        for label, value in cases:
            mutations.append((f"{name}:{label}", {**record, name: value}))
    mutations.append(("schema_version:2", {**record, "schema_version": "2"}))
    mutations.append(("record_kind:manifest", {**record, "record_kind": "RUN_SERVICE_MANIFEST"}))
    assert len(mutations) == 1 + 6 + 10 + 2
    schema_accepted = {label for label, mutated in mutations if validator.is_valid(mutated)}
    hand_accepted = {
        label for label, mutated in mutations if chain.consumption_record_problems(mutated) == ()
    }
    assert hand_accepted == set()
    assert schema_accepted == HAND_STRICTER == {"consumed_at_utc:calendar_invalid"}


def test_the_consumption_codes_equal_their_names() -> None:
    codes = chain.CONSUMPTION_FINDING_CODES
    assert codes == ("CONSUMPTION_FIELDS_MISMATCH", "CONSUMPTION_VALUE_MALFORMED")
    for code in codes:
        assert getattr(chain, code) == code
        assert code not in CONTROL_OUTCOMES
        assert not is_success_shaped(code)
        assert code not in chain.CHAIN_FINDING_CODES
        assert code not in chain.JOURNAL_FINDING_CODES


def test_the_aa4_sealed_run_record_schema_rejects_the_consumption_record() -> None:
    quarantine = Draft202012Validator(AA4_SCHEMA)
    assert Draft202012Validator(SCHEMA).is_valid(_record()) is True
    assert quarantine.is_valid(_record()) is False
