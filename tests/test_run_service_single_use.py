"""Phase 44 plan 08, single use: expired, consumed and raced authorizations, and final runs.

What this proves.
* IDEM-03 / SC3 under the developer's scoped reading R44-03, quoted as ruled: "Refused-before-run
  cases: consumed/ and runs/ byte-identical, exactly one new journal entry. Ledger-race loser:
  consumed/ byte-identical and the loser's run sealed BLOCKED." An expired authorization and a
  consumed authorization are each journaled before a run, through `run` and (for the consumed
  one) through `main`, which reads the ledger itself. The loser of a ledger race (R44-06) is sealed
  BLOCKED SVC_RESUME_AUTHORIZATION_REFUSED with cause SVC_AUTHORIZATION_ALREADY_CONSUMED, exit 30,
  and the ledger is byte-identical; a second ledger publish for the id is STORE_RECORD_EXISTS. A
  run blocked before consumption consumes nothing.
* IDEM-04 / Q10: BLOCKED and FAILED are final for their request: the same request again, even with
  corrected inputs, is the duplicate with its original exit and a byte-identical store. A FAILED
  run's authorization stays in the ledger, so a further attempt needs a new authorization, which
  is a new identity and a new run id.

What this does not prove. Crash residues at each write boundary are the crash matrix
(`tests/test_run_service_crash_matrix.py`, plans 44-08 and 44-09). Every store lives under
`tmp_path`; expected codes, ids and file names are spelled out literally.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_single_use.py
"""

from __future__ import annotations

import copy
from pathlib import Path
from typing import Final

import pytest
from test_run_service_authorization import NOW, VALID_AUTHORIZATION, VALID_REQUEST
from test_run_service_command import _argv, _command_case, _envelope_of, _main
from test_run_service_entry import (
    STOPPED,
    _case,
    _drive,
    _first_call_then,
    _mismatch_manifest,
    _planted_unusable_corpus,
    _run,
    _sealed_state,
)
from test_run_service_store import _target_snapshot

import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request_contract

BASELINE_RUN_ID: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
OTHER_RUN_ID: Final[str] = "SVC-" + "0" * 64
EXPIRED_NOW: Final[str] = "2026-11-02T00:00:00Z"
NINE_STATES: Final[tuple[str, ...]] = (
    "RECEIVED",
    "VALIDATED",
    "AUTHORIZED",
    "CONSUMED",
    "ACQUIRING",
    "EVALUATING",
    "SEALED",
    "BLOCKED",
    "FAILED",
)


# ---------------------------------------------------------------------------------------------
# Helpers: the second authorization, a planted ledger record, store snapshots
# ---------------------------------------------------------------------------------------------


def _second_request() -> dict:
    request = copy.deepcopy(VALID_REQUEST)
    request["run_authorization_id"] = "RSA-PHASE44-TEST-02"
    return request


def _second_authorization() -> dict:
    authorization = copy.deepcopy(VALID_AUTHORIZATION)
    authorization["authorization_id"] = "RSA-PHASE44-TEST-02"
    return authorization


def _roots(store_root: Path, repository_root: Path) -> dict:
    return {"store_root": store_root, "repository_root": repository_root}


def _ledger_record(run_id: str) -> bytes:
    return chain.record_bytes(
        chain.consumption_record_for(
            authorization_id="RSA-PHASE44-TEST-02",
            run_id=run_id,
            manifest_sha256="0" * 64,
            consumed_at_utc=NOW,
        )
    )


def _plant_spent_second(store_root: Path, repository_root: Path) -> None:
    """A ledger record spending RSA-PHASE44-TEST-02 on a run that is not on disk."""
    name = store.publish_consumption(
        _ledger_record(OTHER_RUN_ID),
        authorization_id="RSA-PHASE44-TEST-02",
        **_roots(store_root, repository_root),
    )
    assert name == "RSA-PHASE44-TEST-02.json"


def _runs_and_ledger(store_root: Path) -> tuple[list, list]:
    return _target_snapshot(store_root / "runs"), _target_snapshot(store_root / "consumed")


def _journal_names(store_root: Path, repository_root: Path) -> list[str]:
    return [name for name, _data in store.read_journal(**_roots(store_root, repository_root))]


def _stale_read(**_keywords: object) -> frozenset:
    """F5 (D48-06): a ledger read made before the other run's ledger publish."""
    return frozenset()


def _assert_journaled(envelope: dict, code: str) -> None:
    assert envelope["submission"] == "REQUEST_JOURNALED"
    assert envelope["reason_code"] == code
    assert envelope["journal_entry"] == f"000001-{code}.json"
    assert envelope["run_id"] is None
    assert envelope["terminal_state"] is None
    assert entry.exit_code_of(envelope) == 32


# ---------------------------------------------------------------------------------------------
# SC3 under R44-03
# ---------------------------------------------------------------------------------------------


def test_an_expired_authorization_cannot_start_a_run(tmp_path: Path) -> None:
    store_root, repository_root = _case(tmp_path)
    roots = _roots(store_root, repository_root)
    sealed = _run(store_root, repository_root)
    assert sealed["terminal_state"] == "SEALED"
    assert store.read_consumed_ids(**roots) == frozenset({"RSA-PHASE41-TEST-01"})
    before = _runs_and_ledger(store_root)
    assert before[0] and before[1]
    journal_before = _journal_names(store_root, repository_root)
    assert journal_before == []
    envelope = _run(
        store_root,
        repository_root,
        request=_second_request(),
        authorization=_second_authorization(),
        consumed_ids=store.read_consumed_ids(**roots),
        now=EXPIRED_NOW,
    )
    _assert_journaled(envelope, "SVC_AUTHORIZATION_EXPIRED")
    assert _runs_and_ledger(store_root) == before
    assert _journal_names(store_root, repository_root) == ["000001-SVC_AUTHORIZATION_EXPIRED.json"]


def test_a_consumed_authorization_cannot_start_a_run(
    capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    # Through `run`, with the consumed set read from the ledger just before, as `main` does.
    store_root, repository_root = _case(tmp_path)
    roots = _roots(store_root, repository_root)
    _plant_spent_second(store_root, repository_root)
    consumed = store.read_consumed_ids(**roots)
    assert consumed == frozenset({"RSA-PHASE44-TEST-02"})
    before = _runs_and_ledger(store_root)
    envelope = _run(
        store_root,
        repository_root,
        request=_second_request(),
        authorization=_second_authorization(),
        consumed_ids=consumed,
    )
    _assert_journaled(envelope, "SVC_AUTHORIZATION_ALREADY_CONSUMED")
    assert _runs_and_ledger(store_root) == before
    assert not (store_root / "runs").exists()
    assert _journal_names(store_root, repository_root) == [
        "000001-SVC_AUTHORIZATION_ALREADY_CONSUMED.json"
    ]

    # Through `main`, which reads the ledger itself (D44-03).
    case = _command_case(tmp_path, request=_second_request(), authorization=_second_authorization())
    _plant_spent_second(case["store_root"], case["repository_root"])
    before = _runs_and_ledger(case["store_root"])
    status, out, err = _main(capsys, _argv(case))
    assert (status, err) == (32, "")
    _assert_journaled(_envelope_of(out), "SVC_AUTHORIZATION_ALREADY_CONSUMED")
    assert _runs_and_ledger(case["store_root"]) == before
    assert _journal_names(case["store_root"], case["repository_root"]) == [
        "000001-SVC_AUTHORIZATION_ALREADY_CONSUMED.json"
    ]


def test_sc3_a_second_consumption_attempt_leaves_the_ledger_byte_identical(
    tmp_path: Path,
) -> None:
    store_root, repository_root = _case(tmp_path)
    roots = _roots(store_root, repository_root)
    _plant_spent_second(store_root, repository_root)
    ledger_before = _target_snapshot(store_root / "consumed")
    # An injected empty consumed set: stage 3 passes and the run opens, then loses the race.
    # F5 (D48-06): the race is simulated by a stale ledger read for this invocation only.
    stale = pytest.MonkeyPatch()
    try:
        stale.setattr(store, "read_consumed_ids", _stale_read)
        envelope = _run(
            store_root,
            repository_root,
            request=_second_request(),
            authorization=_second_authorization(),
            consumed_ids=frozenset(),
        )
    finally:
        stale.undo()
    assert envelope["submission"] == "RUN_OPENED"
    assert envelope["terminal_state"] == "BLOCKED"
    assert envelope["reason_code"] == "SVC_RESUME_AUTHORIZATION_REFUSED"
    assert entry.exit_code_of(envelope) == 30
    run_id = envelope["run_id"]
    assert run_id == request_contract.run_id_for(_second_request())
    state = _sealed_state(store_root, repository_root, run_id)
    assert state["record"]["cause_code"] == "SVC_AUTHORIZATION_ALREADY_CONSUMED"
    assert state["record"]["reason_code"] == "SVC_RESUME_AUTHORIZATION_REFUSED"
    assert not any(name.endswith("-CONSUMED.json") for name in state["names"])
    assert _target_snapshot(store_root / "consumed") == ledger_before

    # The store itself refuses a second ledger publish for the id, whichever run attempts it.
    with pytest.raises(store.StoreRefusedError) as raised:
        store.publish_consumption(
            _ledger_record(run_id), authorization_id="RSA-PHASE44-TEST-02", **roots
        )
    assert raised.value.code == "STORE_RECORD_EXISTS"
    assert _target_snapshot(store_root / "consumed") == ledger_before


def _spent_second_run(store_root: Path, repository_root: Path) -> dict:
    return _run(
        store_root,
        repository_root,
        request=_second_request(),
        authorization=_second_authorization(),
        consumed_ids=frozenset(),
    )


def test_a_stale_consumed_set_journals_a_spent_authorization(tmp_path: Path) -> None:
    """HSEAL-06 (D48-06, W1): `run()` unions a stale frozenset with a fresh ledger read, so a
    spent authorization is journaled (exit 32) and no run opens."""
    store_root, repository_root = _case(tmp_path)
    _plant_spent_second(store_root, repository_root)
    ledger_before = _target_snapshot(store_root / "consumed")
    envelope = _spent_second_run(store_root, repository_root)
    assert envelope["submission"] == "REQUEST_JOURNALED", envelope
    assert envelope["reason_code"] == "SVC_AUTHORIZATION_ALREADY_CONSUMED", envelope
    assert entry.exit_code_of(envelope) == 32
    run_id = request_contract.run_id_for(_second_request())
    assert not (store_root / "runs" / run_id).exists()
    assert _target_snapshot(store_root / "consumed") == ledger_before


def test_the_ledger_union_is_load_bearing(tmp_path: Path) -> None:
    """Armed: journaled, exit 32. Disarmed in memory (a stale ledger read): the run opens and
    loses the race, BLOCKED SVC_RESUME_AUTHORIZATION_REFUSED, exit 30, as before D48-06.
    Restored: journaled, exit 32."""
    outcomes = []
    for disarmed in (False, True, False):
        store_root, repository_root = _case(tmp_path)
        _plant_spent_second(store_root, repository_root)
        patch = pytest.MonkeyPatch()
        try:
            if disarmed:
                patch.setattr(store, "read_consumed_ids", _stale_read)
            envelope = _spent_second_run(store_root, repository_root)
        finally:
            patch.undo()
        if disarmed:
            state = _sealed_state(store_root, repository_root, envelope["run_id"])
            cause = state["record"]["cause_code"]
        else:
            cause = None
        outcomes.append(
            (envelope["submission"], envelope["reason_code"], cause, entry.exit_code_of(envelope))
        )
    journaled = ("REQUEST_JOURNALED", "SVC_AUTHORIZATION_ALREADY_CONSUMED", None, 32)
    assert outcomes == [
        journaled,
        (
            "RUN_OPENED",
            "SVC_RESUME_AUTHORIZATION_REFUSED",
            "SVC_AUTHORIZATION_ALREADY_CONSUMED",
            30,
        ),
        journaled,
    ], outcomes


def test_a_ledger_refusal_in_run_answers_33_and_writes_nothing(tmp_path: Path) -> None:
    """D48-06: a ledger that is not intact refuses `run()` as it refuses `main`: exit 33,
    STORE_LEDGER_NOT_INTACT, no run id and nothing written."""
    store_root, repository_root = _case(tmp_path)
    consumed = store_root / "consumed"
    consumed.mkdir()
    (consumed / "RSA-PHASE41-TEST-01.json").write_bytes(b"{}\n")
    before = _target_snapshot(store_root)
    envelope = _run(store_root, repository_root)
    assert envelope["reason_code"] == "STORE_LEDGER_NOT_INTACT", envelope
    assert envelope["run_id"] is None, envelope
    assert entry.exit_code_of(envelope) == 33
    assert _target_snapshot(store_root) == before


def test_a_run_blocked_before_consumption_consumes_nothing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    blocked = [row for row in STOPPED if row[2] == "BLOCKED"]
    assert len(blocked) == 7
    for row in blocked:
        result = _drive(row[0], tmp_path, monkeypatch)
        monkeypatch.undo()
        envelope = result["envelope"]
        assert (envelope["terminal_state"], envelope["reason_code"]) == ("BLOCKED", row[3])
        assert entry.exit_code_of(envelope) == 30
        store_root, repository_root = result["store_root"], result["repository_root"]
        assert store.read_consumed_ids(**_roots(store_root, repository_root)) == frozenset()
        state = _sealed_state(store_root, repository_root, envelope["run_id"])
        assert state["names"][-1].endswith("-BLOCKED.json"), row[0]
        assert not any(name.endswith("-CONSUMED.json") for name in state["names"]), row[0]


# ---------------------------------------------------------------------------------------------
# IDEM-04: final runs stay final; a further attempt is a new request
# ---------------------------------------------------------------------------------------------


def test_a_failed_run_spends_its_authorization_and_a_further_attempt_is_a_new_request(
    tmp_path: Path,
) -> None:
    store_root, repository_root = _case(tmp_path)
    roots = _roots(store_root, repository_root)
    failed = _run(store_root, repository_root, fixture_directory=_planted_unusable_corpus(tmp_path))
    assert (failed["terminal_state"], failed["reason_code"]) == (
        "FAILED",
        "SVC_FIXTURE_ASSEMBLY_REFUSED",
    )
    assert entry.exit_code_of(failed) == 31
    assert store.read_consumed_ids(**roots) == frozenset({"RSA-PHASE41-TEST-01"})

    snapshot = _target_snapshot(store_root)
    again = _run(store_root, repository_root, consumed_ids=store.read_consumed_ids(**roots))
    assert again["submission"] == "RUN_EXISTS"
    assert again["run_id"] == failed["run_id"] == BASELINE_RUN_ID
    assert again["terminal_state"] == "FAILED"
    assert entry.exit_code_of(again) == 31
    assert _target_snapshot(store_root) == snapshot

    further = _run(
        store_root,
        repository_root,
        request=_second_request(),
        authorization=_second_authorization(),
        consumed_ids=store.read_consumed_ids(**roots),
    )
    assert further["submission"] == "RUN_OPENED"
    assert further["terminal_state"] == "SEALED"
    assert entry.exit_code_of(further) == 0
    assert further["run_id"] != failed["run_id"]
    assert further["run_id"] == request_contract.run_id_for(_second_request())
    assert store.read_consumed_ids(**roots) == frozenset(
        {"RSA-PHASE41-TEST-01", "RSA-PHASE44-TEST-02"}
    )


def test_blocked_and_failed_are_final_for_their_request(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # BLOCKED: a corpus mismatch, then the same request with the clean corpus.
    store_root, repository_root = _case(tmp_path)
    _first_call_then(monkeypatch, _mismatch_manifest)
    blocked = _run(store_root, repository_root)
    monkeypatch.undo()
    assert (blocked["terminal_state"], blocked["reason_code"]) == (
        "BLOCKED",
        "SVC_FIXTURE_CORPUS_MISMATCH",
    )
    snapshot = _target_snapshot(store_root)
    again = _run(store_root, repository_root)
    assert again["submission"] == "RUN_EXISTS"
    assert (again["run_id"], again["terminal_state"]) == (blocked["run_id"], "BLOCKED")
    assert again["terminal_record_sha256"] == blocked["terminal_record_sha256"]
    assert entry.exit_code_of(again) == 30
    assert _target_snapshot(store_root) == snapshot

    # FAILED: an unusable corpus, then the same request with the clean corpus.
    store_root, repository_root = _case(tmp_path)
    roots = _roots(store_root, repository_root)
    failed = _run(store_root, repository_root, fixture_directory=_planted_unusable_corpus(tmp_path))
    assert failed["terminal_state"] == "FAILED"
    snapshot = _target_snapshot(store_root)
    again = _run(store_root, repository_root, consumed_ids=store.read_consumed_ids(**roots))
    assert again["submission"] == "RUN_EXISTS"
    assert (again["run_id"], again["terminal_state"]) == (failed["run_id"], "FAILED")
    assert again["terminal_record_sha256"] == failed["terminal_record_sha256"]
    assert entry.exit_code_of(again) == 31
    assert _target_snapshot(store_root) == snapshot

    # No transition leaves a final state.
    assert lifecycle.STATES == NINE_STATES
    assert lifecycle.FINAL_STATES == frozenset({"SEALED", "BLOCKED", "FAILED"})
    for final in ("SEALED", "BLOCKED", "FAILED"):
        for state in NINE_STATES:
            assert lifecycle.is_legal(final, state) is False, (final, state)


def test_a_new_authorization_is_a_new_identity() -> None:
    first = copy.deepcopy(VALID_REQUEST)
    second = _second_request()
    assert set(first) == set(second)
    assert {key for key in first if first[key] != second[key]} == {"run_authorization_id"}
    assert request_contract.run_id_for(first) == BASELINE_RUN_ID
    assert request_contract.run_id_for(second) != BASELINE_RUN_ID
    assert request_contract.run_id_for(second).startswith("SVC-")
