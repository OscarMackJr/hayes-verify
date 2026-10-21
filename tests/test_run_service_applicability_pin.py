"""Phase 43 plan 03: the pinned real-authority applicability records (D43-04, SVC-02).

What this proves. `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` holds the 21 stamped
real-authority records as canonical bytes whose sha256 is `PINNED_RECORDS_SHA256`. Every record
carries the `EMS_AUTHORITY` stamp and cites exactly the confirmed triple (EMS commit, authority
path, authority blob), so the set yields the package kind and the launcher's own citation check
accepts it. A fresh resolution through `fixture_package_launcher.resolve_real_applicability` at
the confirmed pin, read locally from the sibling EMS checkout, gives the same bytes, so drift
fails. The file lives outside `evidence/`, `generated/` and `.planning/`.

What this does not prove. It does not prove the EMS authority itself: it proves only that the
committed bytes equal what the certified resolver reads at the pin. If the sibling EMS checkout's
HEAD moves, the DEMO-0 provenance failures already listed in `EXPECTED_FAILED_IDS` recur; the
resolution here reads the pinned commit, not HEAD. The `-m` command's own check of this file is
plan 43-06's.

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

import pytest

import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators
import hayes_verify.run_service_chain as chain
from hayes_verify import demo3_fixture_run, fixture_package_launcher
from hayes_verify.run_service_request import (
    APPROVED_CONTROL_IDS,
    AUTHORITY_PATH,
    CONFIRMED_AUTHORITY_BLOB,
    CONFIRMED_EMS_COMMIT,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PINNED_RELATIVE_PARTS: Final[tuple[str, ...]] = (
    "docs",
    "run_service",
    "PINNED_APPLICABILITY_RECORDS.json",
)
PINNED_PATH: Final[Path] = REPO_ROOT.joinpath(*PINNED_RELATIVE_PARTS)
PINNED_RECORDS_SHA256: Final[str] = (
    "149c4187faf3df6f8d30adefb2ebc1adfb686e0461eb5cc21845727ef53ed61d"
)
PINNED_RECORDS_LENGTH: Final[int] = 13711


def _pinned_bytes() -> bytes:
    return PINNED_PATH.read_bytes()


def _pinned_records() -> dict:
    return json.loads(_pinned_bytes().decode("utf-8"))


@pytest.fixture(scope="module")
def resolved_records() -> dict:
    """One resolution per module (about 62 s), read locally from the sibling EMS checkout."""
    return fixture_package_launcher.resolve_real_applicability(
        ems_repository_root=REPO_ROOT.parent / "ems"
    )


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
    records = _pinned_records()
    assert len(records) == 21
    assert sorted(records) == sorted(APPROVED_CONTROL_IDS)
    assert list(records) == [binding[0] for binding in collectors.CONTROL_BINDINGS]
    assert evaluators.EMS_AUTHORITY == "EMS_AUTHORITY"
    wanted = [
        {
            "blob": CONFIRMED_AUTHORITY_BLOB,
            "ems_commit": CONFIRMED_EMS_COMMIT,
            "path": AUTHORITY_PATH,
        }
    ]
    for control_id, record in records.items():
        assert record["applicability_source"] == evaluators.EMS_AUTHORITY, control_id
        assert record["applicability_rule_citations"] == wanted, control_id
    assert demo3_fixture_run.document_kind_of(records) == demo3_fixture_run.PACKAGE_KIND
    assert fixture_package_launcher._citations_bound(records) is True
    # The binding check is load-bearing: another blob on the first record, in memory only.
    other = copy.deepcopy(records)
    first = next(iter(other))
    other[first]["applicability_rule_citations"][0]["blob"] = "0" * 40
    assert fixture_package_launcher._citations_bound(other) is False


def test_the_pinned_records_equal_a_fresh_resolution(resolved_records: dict) -> None:
    assert chain.record_bytes(resolved_records) == _pinned_bytes()


def test_the_pinned_file_is_outside_the_protected_trees() -> None:
    parts = PINNED_PATH.relative_to(REPO_ROOT).parts
    assert parts == ("docs", "run_service", "PINNED_APPLICABILITY_RECORDS.json")
    for protected in ("evidence", "generated", ".planning"):
        assert protected not in parts
    assert PINNED_PATH.is_file()
