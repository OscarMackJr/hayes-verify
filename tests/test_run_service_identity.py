"""Phase 44 plan 01, SC1 / IDEM-01: the request identity is stable and bound to every member.

What this file proves:

* every member the run decision reads (the six of `REQUEST_FIELDS`, the EMS commit standing for
  the pin) moves the run id end to end through `run_id_for`, and the order of the control ids
  does not;
* two submissions of the same request at two different instants, each into a fresh store, give
  the same run id and byte-identical manifests through `run_service_entry.run`;
* a planted volatile member (an instant-carrying key returned by a rebound `identity_of`) makes
  the stability check fail, and the volatile-member detector is load-bearing: disarmed in memory
  through the `monkeypatch` fixture parameter, it misses the plant, and restored, it reports it.
* the production identity function (`request_contract.identity_of`), disarmed in memory with a
  volatile member through the `monkeypatch` fixture parameter, splits the run id and the
  manifest of two end-to-end submissions while the guard over its output reports the plant;
  restored, the baseline returns. The end-to-end leg is the stability evidence (R44-35).

What it does not prove: it does not change the identity model (D41-01 is carried forward, tested
not changed), and the per-member digest test stays in `tests/test_run_service_request.py`.

The module-level instant list is a plain list the tests append to; it is not a clock read. Every
store is a directory under `tmp_path`.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_identity.py
"""

from __future__ import annotations

import copy
import hashlib
import sys
from pathlib import Path
from typing import Final

import pytest
from test_run_service_authorization import NOW, VALID_REQUEST
from test_run_service_entry import _case, _run
from test_run_service_request import _VOLATILE_WORDS, _key_words

from hayes_verify import run_service_request as request_contract

BASELINE_RUN_ID: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
MANIFEST_SHA256: Final[str] = "33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57"
SECOND_INSTANT: Final[str] = "2026-10-17T12:00:07Z"
OTHER_COMMIT: Final[str] = "0123456789abcdef0123456789abcdef01234567"
OTHER_DIGEST: Final[str] = "00112233445566778899aabbccddeeff00112233445566778899aabbccddeeff"

# The instant of the submission under check, written by `identity_stable_across` before each
# identity is computed; a planted identity may read the last one. Not a clock.
SUBMISSION_INSTANTS: list[str] = []


def volatile_members(identity: object) -> set[str]:
    """Every key, at any depth, whose `_`-split words meet the volatile words."""
    found: set[str] = set()
    if isinstance(identity, dict):
        for key, value in identity.items():
            if set(str(key).split("_")) & _VOLATILE_WORDS:
                found.add(str(key))
            found.update(volatile_members(value))
    return found


def identity_is_free_of_volatile_members(identity: object) -> bool:
    """True when the detector, looked up by name now, reports no volatile member."""
    return not volatile_members(identity)


def identity_stable_across(instants: tuple[str, ...]) -> bool:
    """True when the run id of the request is the same at every instant in `instants`."""
    run_ids = set()
    for instant in instants:
        SUBMISSION_INSTANTS.append(instant)
        run_ids.add(request_contract.run_id_for(copy.deepcopy(VALID_REQUEST)))
    return len(run_ids) == 1


def _changed(path: tuple[str, ...], value: object) -> dict:
    request = copy.deepcopy(VALID_REQUEST)
    target = request
    for name in path[:-1]:
        target = target[name]
    target[path[-1]] = value
    return request


def test_each_bound_field_changes_the_identity_end_to_end() -> None:
    baseline = request_contract.run_id_for(copy.deepcopy(VALID_REQUEST))
    assert baseline == "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
    changes = {
        ("target_repository",): "https://github.com/oscarmackjr-twg/OtherRepository",
        ("commit_sha",): OTHER_COMMIT,
        ("profile_digest",): OTHER_DIGEST,
        ("control_ids",): list(VALID_REQUEST["control_ids"])[:-1],
        ("ems_authority_pin", "ems_commit"): OTHER_COMMIT,
        ("run_authorization_id",): "RSA-PHASE44-TEST-02",
    }
    assert {path[0] for path in changes} == request_contract.REQUEST_FIELDS
    run_ids = {
        path: request_contract.run_id_for(_changed(path, value)) for path, value in changes.items()
    }
    assert all(run_id != baseline for run_id in run_ids.values()), run_ids
    assert len({baseline, *run_ids.values()}) == 7
    reversed_ids = list(reversed(VALID_REQUEST["control_ids"]))
    assert reversed_ids != list(VALID_REQUEST["control_ids"])
    assert request_contract.run_id_for(_changed(("control_ids",), reversed_ids)) == baseline


def test_the_identity_is_the_same_across_two_submissions_at_different_times(
    tmp_path: Path,
) -> None:
    assert NOW == "2026-10-17T12:00:00Z"
    assert identity_stable_across(("2026-10-17T12:00:00Z", SECOND_INSTANT)) is True
    manifests = []
    for instant in ("2026-10-17T12:00:00Z", SECOND_INSTANT):
        store_root, repository_root = _case(tmp_path)
        envelope = _run(store_root, repository_root, now=instant)
        assert envelope["terminal_state"] == "SEALED", envelope
        assert envelope["run_id"] == BASELINE_RUN_ID
        manifest_path = store_root / "runs" / BASELINE_RUN_ID / "manifest.json"
        manifests.append(manifest_path.read_bytes())
    assert manifests[0] == manifests[1]
    assert hashlib.sha256(manifests[0]).hexdigest() == MANIFEST_SHA256


def _plant_volatile_identity(monkeypatch: pytest.MonkeyPatch) -> None:
    real_identity_of = request_contract.identity_of

    def planted(request: object) -> dict:
        identity = real_identity_of(request)
        identity["submitted_at_utc"] = SUBMISSION_INSTANTS[-1] if SUBMISSION_INSTANTS else ""
        return identity

    monkeypatch.setattr(request_contract, "identity_of", planted)


def test_a_planted_volatile_identity_member_is_detected(monkeypatch: pytest.MonkeyPatch) -> None:
    instants = ("2026-10-17T12:00:00Z", SECOND_INSTANT)
    assert identity_stable_across(instants) is True
    assert volatile_members(request_contract.identity_of(copy.deepcopy(VALID_REQUEST))) == set()

    _plant_volatile_identity(monkeypatch)
    assert identity_stable_across(instants) is False
    planted = request_contract.identity_of(copy.deepcopy(VALID_REQUEST))
    assert volatile_members(planted) == {"submitted_at_utc"}
    assert _key_words(planted) & _VOLATILE_WORDS == {"submitted", "at"}

    monkeypatch.undo()
    assert identity_stable_across(instants) is True
    restored = request_contract.identity_of(copy.deepcopy(VALID_REQUEST))
    assert volatile_members(restored) == set()
    assert request_contract.run_id_for(copy.deepcopy(VALID_REQUEST)) == BASELINE_RUN_ID


def test_the_volatile_member_detector_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    identity = request_contract.identity_of(copy.deepcopy(VALID_REQUEST))
    identity["submitted_at_utc"] = "2026-10-17T12:00:00Z"
    assert volatile_members(identity) == {"submitted_at_utc"}
    assert identity_is_free_of_volatile_members(identity) is False

    monkeypatch.setattr(sys.modules[__name__], "volatile_members", lambda identity: set())
    assert identity_is_free_of_volatile_members(identity) is True

    monkeypatch.undo()
    assert identity_is_free_of_volatile_members(identity) is False
    assert volatile_members(identity) == {"submitted_at_utc"}


def test_the_production_identity_is_load_bearing_end_to_end(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def submit(instant: str) -> tuple[str, bytes]:
        SUBMISSION_INSTANTS.append(instant)
        store_root, repository_root = _case(tmp_path)
        envelope = _run(store_root, repository_root, now=instant)
        assert envelope["terminal_state"] == "SEALED", envelope
        run_id = envelope["run_id"]
        return run_id, (store_root / "runs" / run_id / "manifest.json").read_bytes()

    instants = ("2026-10-17T12:00:00Z", SECOND_INSTANT)
    assert volatile_members(request_contract.identity_of(copy.deepcopy(VALID_REQUEST))) == set()
    armed = [submit(instant) for instant in instants]
    assert [run_id for run_id, _ in armed] == [BASELINE_RUN_ID, BASELINE_RUN_ID]
    assert armed[0][1] == armed[1][1]
    assert hashlib.sha256(armed[0][1]).hexdigest() == MANIFEST_SHA256

    _plant_volatile_identity(monkeypatch)
    planted = request_contract.identity_of(copy.deepcopy(VALID_REQUEST))
    assert volatile_members(planted) == {"submitted_at_utc"}
    disarmed = [submit(instant) for instant in instants]
    disarmed_ids = [run_id for run_id, _ in disarmed]
    assert all(run_id.startswith("SVC-") for run_id in disarmed_ids), disarmed_ids
    assert disarmed_ids[0] != disarmed_ids[1]
    assert BASELINE_RUN_ID not in disarmed_ids
    assert disarmed[0][1] != disarmed[1][1]

    monkeypatch.undo()
    restored_identity = request_contract.identity_of(copy.deepcopy(VALID_REQUEST))
    assert volatile_members(restored_identity) == set()
    restored_id, restored_manifest = submit(SECOND_INSTANT)
    assert restored_id == BASELINE_RUN_ID
    assert hashlib.sha256(restored_manifest).hexdigest() == MANIFEST_SHA256


def test_fixture_run_ids_do_not_move_under_the_target_rule() -> None:
    """ROADMAP Phase 49 criterion 1, D49-01: the `.git` target rule moves no fixture run id.

    Both literals are 49-PREREGISTRATION.md section A, measured before the rule was added.
    """
    second = _changed(("run_authorization_id",), "RSA-PHASE44-TEST-02")
    assert request_contract.run_id_for(copy.deepcopy(VALID_REQUEST)) == (
        "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
    )
    assert request_contract.run_id_for(second) == (
        "SVC-c4605e79ae3e44c7541e31f9aa053af6d7d39da5d08fc8cf758c122c6bf29fdb"
    )
