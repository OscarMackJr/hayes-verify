"""Phase 43 plan 03, re-bound by plan 63-04: the pinned applicability records (D63-01, SVC-02).

What this proves. `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` holds the 21 stamped
real-authority records as canonical bytes whose sha256 is `PINNED_RECORDS_SHA256`. Every record
carries the `EMS_AUTHORITY` stamp and cites exactly the 2.0.3 applicability triple (EMS commit,
authority path, authority blob) of the request module (D63-01), so the set yields the package kind
and the run service's own citation check (`run_service_entry._pinned_records_bound`) accepts it.
The installed file is byte-equal to the staged, builder-derived
`docs/ems_v2/ems_v2_run_records_2_0_3.json` (D62-03), so drift fails. The file lives outside
`evidence/`, `generated/` and `.planning/`.

What this does not prove. It does not prove the EMS authority itself, and it reads no EMS
checkout: the live-EMS resolution at the v1 pin is gone (D63-01). The fresh derivation of the
staged bytes is `tests/test_ems_v2_run_records.py::test_the_staged_records_equal_a_fresh_derivation`
(offline, from the vendored 2.0.3 copy). The `-m` command's own check of this file is plan 43-06's.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_applicability_pin.py
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Final

import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators
import hayes_verify.run_service_chain as chain
import hayes_verify.run_service_entry as entry
from hayes_verify import demo3_fixture_run
from hayes_verify.run_service_request import (
    APPLICABILITY_AUTHORITY_BLOB,
    APPLICABILITY_AUTHORITY_PATH,
    APPLICABILITY_EMS_COMMIT,
    APPROVED_CONTROL_IDS,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PINNED_RELATIVE_PARTS: Final[tuple[str, ...]] = (
    "docs",
    "run_service",
    "PINNED_APPLICABILITY_RECORDS.json",
)
PINNED_PATH: Final[Path] = REPO_ROOT.joinpath(*PINNED_RELATIVE_PARTS)
STAGED_PATH: Final[Path] = REPO_ROOT / "docs" / "ems_v2" / "ems_v2_run_records_2_0_3.json"
PINNED_RECORDS_SHA256: Final[str] = (
    "f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6"
)
PINNED_RECORDS_LENGTH: Final[int] = 15340


def _pinned_bytes() -> bytes:
    return PINNED_PATH.read_bytes()


def _pinned_records() -> dict:
    return json.loads(_pinned_bytes().decode("utf-8"))


def _wanted() -> list[dict[str, str]]:
    return [
        {
            "blob": APPLICABILITY_AUTHORITY_BLOB,
            "ems_commit": APPLICABILITY_EMS_COMMIT,
            "path": APPLICABILITY_AUTHORITY_PATH,
        }
    ]


def test_the_pinned_file_digest_is_the_constant() -> None:
    data = _pinned_bytes()
    assert hashlib.sha256(data).hexdigest() == PINNED_RECORDS_SHA256
    assert chain.sha256_hex(data) == PINNED_RECORDS_SHA256
    assert len(data) == PINNED_RECORDS_LENGTH
    assert b"\r" not in data
    assert chain.record_bytes(json.loads(data.decode("utf-8"))) == data
    # The digest is load-bearing: one changed byte, in memory only, gives another digest.
    changed = bytearray(data)
    changed[len(changed) // 2] ^= 0x01
    assert bytes(changed) != data
    assert hashlib.sha256(bytes(changed)).hexdigest() != PINNED_RECORDS_SHA256


def test_the_pinned_records_are_bound_to_the_confirmed_triple() -> None:
    """D63-01: the records cite the 2.0.3 applicability triple, and the run service's own
    citation check accepts them; the launcher's v1 check is no longer the reference."""
    records = _pinned_records()
    assert len(records) == 21
    assert sorted(records) == sorted(APPROVED_CONTROL_IDS)
    assert list(records) == [binding[0] for binding in collectors.CONTROL_BINDINGS]
    assert evaluators.EMS_AUTHORITY == "EMS_AUTHORITY"
    wanted = _wanted()
    for control_id, record in records.items():
        assert record["applicability_source"] == evaluators.EMS_AUTHORITY, control_id
        assert record["applicability_rule_citations"] == wanted, control_id
    assert demo3_fixture_run.document_kind_of(records) == demo3_fixture_run.PACKAGE_KIND
    assert entry._pinned_records_bound(_pinned_bytes()) is True
    # The binding check is load-bearing (D63-01): another blob on the first record, in memory only.
    other = copy.deepcopy(records)
    first = next(iter(other))
    other[first]["applicability_rule_citations"][0]["blob"] = "0" * 40
    assert entry._pinned_records_bound(chain.record_bytes(other)) is False


def test_the_pinned_records_equal_a_fresh_resolution() -> None:
    """The installed bytes equal the staged bytes, which are canonical. The fresh derivation is
    `tests/test_ems_v2_run_records.py::test_the_staged_records_equal_a_fresh_derivation`
    (offline, from the vendored 2.0.3 copy); no EMS checkout is read here (D63-01)."""
    assert _pinned_bytes() == STAGED_PATH.read_bytes()
    staged = json.loads(STAGED_PATH.read_bytes().decode("utf-8"))
    assert chain.record_bytes(staged) == _pinned_bytes()


def test_the_installed_records_equal_the_staged_records_byte_for_byte() -> None:
    """D62-03 on the installed file: staged in Phase 62, swapped in Phase 63, byte for byte."""
    installed = _pinned_bytes()
    assert installed == STAGED_PATH.read_bytes()
    records = json.loads(installed.decode("utf-8"))
    assert len(records) == 21
    assert sorted(records) == sorted(APPROVED_CONTROL_IDS)
    wanted = _wanted()
    for control_id, record in records.items():
        assert record["applicability_source"] == "EMS_AUTHORITY", control_id
        assert record["applicability_rule_citations"] == wanted, control_id


def test_the_pinned_file_is_outside_the_protected_trees() -> None:
    parts = PINNED_PATH.relative_to(REPO_ROOT).parts
    assert parts == ("docs", "run_service", "PINNED_APPLICABILITY_RECORDS.json")
    for protected in ("evidence", "generated", ".planning"):
        assert protected not in parts
    assert PINNED_PATH.is_file()
