"""Phase 43 plan 05, replay: a completed run's package and terminal record rebuild byte for byte.

* TERM-04 / SC4 / D43-05 / R43-09: a clean run replays to `()`, its package equals the committed
  `docs/demo3/FIXTURE_RUN_PACKAGE.json` and its terminal record equals the new terminal golden
  `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, both byte for byte; replay writes nothing.
* T-43-41: the terminal golden is checked independently of the code that produced it, against the
  demo3 golden, the hand-computed manifest digest and the digest pre-registered at planning.
* Each planted difference is reported with its own `REPLAY_*` code (exact tuples). The compound
  tuples are derived from the replay contract, not measured.
* R43-12: a BLOCKED or FAILED run rebuilds and compares only its terminal record; its stop is
  re-derived from the supplied inputs, and a non-reproduced stop is REPLAY_STOP_DIFFERS.
* R43-05: replay reads the named cross-check `seal_problems`.

Every store is a fresh fake repository under `tmp_path` (`_case`); every test-side file change
happens under `tmp_path`. Rebindings go through the `monkeypatch` fixture parameter and are undone
with `monkeypatch.undo()`.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_replay.py
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Final

import pytest
from demo3_applicability_seam import seam_applicability_records
from demo3_fixture_run_corpus import CLEAN_DIRECTORY, MISMATCH_DIRECTORY
from jsonschema import Draft202012Validator
from test_run_service_authorization import NOW, VALID_AUTHORIZATION, VALID_REQUEST
from test_run_service_entry import (
    HAYES_COMMIT,
    PACKAGE_GOLDEN_PATH,
    PINNED_RECORDS,
    REPO_ROOT,
    _case,
    _checker,
    _drive,
    _planted_unusable_corpus,
    _run,
    _sealed_state,
    _snapshot,
)

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as entry
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_request as request_contract
from hayes_verify import run_service_terminal as terminal
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES, is_success_shaped

TERMINAL_GOLDEN_PATH: Final[Path] = (
    REPO_ROOT / "docs" / "run_service" / "TERMINAL_RECORD_GOLDEN.json"
)
SCHEMA_PATH: Final[Path] = REPO_ROOT / "schemas" / "run_service_terminal_record.schema.json"
TERMINAL_LENGTH: Final[int] = 7649
TERMINAL_SHA256: Final[str] = "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
MANIFEST_SHA256: Final[str] = "fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f"
PACKAGE_SHA256: Final[str] = "500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704"
RUN_ID: Final[str] = "SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3"
CODE_NAMES: Final[tuple[str, ...]] = (
    "REPLAY_RECORDS_UNREADABLE",
    "REPLAY_SEAL_INCONSISTENT",
    "REPLAY_REQUEST_MISMATCH",
    "REPLAY_AUTHORIZATION_MISMATCH",
    "REPLAY_CORPUS_MISMATCH",
    "REPLAY_APPLICABILITY_NOT_BOUND",
    "REPLAY_BOUND_FILES_NOT_PINNED",
    "REPLAY_STOP_DIFFERS",
    "REPLAY_PACKAGE_ABSENT",
    "REPLAY_PACKAGE_UNREBUILDABLE",
    "REPLAY_PACKAGE_DIFFERS",
    "REPLAY_TERMINAL_UNREBUILDABLE",
    "REPLAY_TERMINAL_DIFFERS",
)


def _replay(store_root: Path, repository_root: Path, run_id: str, **overrides) -> tuple:
    arguments = {
        "request": copy.deepcopy(VALID_REQUEST),
        "authorization": copy.deepcopy(VALID_AUTHORIZATION),
        "applicability_records": copy.deepcopy(PINNED_RECORDS),
        "fixture_directory": CLEAN_DIRECTORY,
        "store_root": store_root,
        "repository_root": repository_root,
        **overrides,
    }
    return entry.replay(run_id, **arguments)


def _sealed_run(tmp_path: Path, **overrides) -> tuple[Path, Path, str]:
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root, **overrides)
    return store_root, repository_root, envelope["run_id"]


def _run_file(store_root: Path, run_id: str, *parts: str) -> Path:
    return store_root.joinpath("runs", run_id, *parts)


def _stored_package(store_root: Path, run_id: str) -> dict:
    return json.loads(_run_file(store_root, run_id, "package.json").read_bytes())


class _Counting:
    """A wrapper around the real `build_document` that records each call's demo3 refusal."""

    def __init__(self) -> None:
        self.original = fixture_run.build_document
        self.refusals: list[str | None] = []

    def __call__(self, **arguments: object) -> dict:
        try:
            document = self.original(**arguments)
        except fixture_run.FixtureRunRefusedError as exc:
            self.refusals.append(exc.code)
            raise
        self.refusals.append(None)
        return document


# ---------------------------------------------------------------------------------------------
# SC4: byte-for-byte replay and the independent golden
# ---------------------------------------------------------------------------------------------


def test_a_sealed_run_replays_byte_for_byte(tmp_path: Path) -> None:
    store_root, repository_root, run_id = _sealed_run(tmp_path)
    assert run_id == RUN_ID
    package = _run_file(store_root, run_id, "package.json").read_bytes()
    terminal_bytes = _run_file(store_root, run_id, "terminal.json").read_bytes()
    assert package == PACKAGE_GOLDEN_PATH.read_bytes()
    assert terminal_bytes == TERMINAL_GOLDEN_PATH.read_bytes()
    before = _snapshot(store_root, repository_root)
    assert before
    assert _replay(store_root, repository_root, run_id) == ()
    assert _snapshot(store_root, repository_root) == before


def test_the_terminal_golden_is_independently_consistent() -> None:
    data = TERMINAL_GOLDEN_PATH.read_bytes()
    assert len(data) == TERMINAL_LENGTH
    assert hashlib.sha256(data).hexdigest() == TERMINAL_SHA256
    record = json.loads(data)
    assert chain.record_bytes(record) == data
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator(schema).validate(record)
    clean_digest = fixture_run.fixture_corpus_sha256(fixture_run.load_fixture(CLEAN_DIRECTORY))
    manifest = chain.manifest_for(
        copy.deepcopy(VALID_REQUEST),
        copy.deepcopy(VALID_AUTHORIZATION),
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=clean_digest,
    )
    assert terminal.terminal_record_problems(record, manifest) == ()
    assert record["record_kind"] == "RUN_SERVICE_TERMINAL_RECORD"
    assert record["terminal_state"] == "SEALED"
    manifest_sha256 = hashlib.sha256(chain.record_bytes(manifest)).hexdigest()
    assert record["manifest_sha256"] == manifest_sha256 == MANIFEST_SHA256
    package_bytes = PACKAGE_GOLDEN_PATH.read_bytes()
    assert record["package_sha256"] == hashlib.sha256(package_bytes).hexdigest() == PACKAGE_SHA256
    package = json.loads(package_bytes)
    expected = []
    for control in package["controls"]:
        output = control["evaluator_output"]
        result = output["control_result"]
        outcome = None if result is None else result["outcome"]
        expected.append((control["control_id"], outcome, output["unresolved_condition"]))
    rows = record["control_accounting"]
    assert len(rows) == 21
    assert [
        (row["control_id"], row["outcome"], row["unresolved_condition"]) for row in rows
    ] == expected
    assert [row["control_id"] for row in rows] == manifest["control_ids"]
    assert record["sealed_at_utc"] == NOW == "2026-10-17T12:00:00Z"
    assert record["run_id"] == request_contract.run_id_for(VALID_REQUEST) == RUN_ID


# ---------------------------------------------------------------------------------------------
# Planted differences, each with its own code
# ---------------------------------------------------------------------------------------------


def test_replay_reports_each_planted_difference(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root, run_id = _sealed_run(tmp_path)
    shuffled = copy.deepcopy(VALID_REQUEST)
    shuffled["control_ids"] = list(reversed(shuffled["control_ids"]))
    assert shuffled["control_ids"] != VALID_REQUEST["control_ids"]
    other_window = copy.deepcopy(VALID_AUTHORIZATION)
    other_window["window_end_utc"] = "2026-10-31T00:00:00Z"
    assert other_window["window_end_utc"] != VALID_AUTHORIZATION["window_end_utc"]
    seam = seam_applicability_records(sorted(PINNED_RECORDS))
    input_cases = (
        ({"request": shuffled}, ("REPLAY_REQUEST_MISMATCH",)),
        ({"authorization": other_window}, ("REPLAY_AUTHORIZATION_MISMATCH",)),
        ({"fixture_directory": MISMATCH_DIRECTORY}, ("REPLAY_CORPUS_MISMATCH",)),
        ({"applicability_records": seam}, ("REPLAY_APPLICABILITY_NOT_BOUND",)),
    )
    for overrides, expected in input_cases:
        assert _replay(store_root, repository_root, run_id, **overrides) == expected, overrides
    assert _replay(store_root, repository_root, run_id) == ()

    # The stored package bytes overwritten with a planted, re-canonicalised copy.
    store_root, repository_root, run_id = _sealed_run(tmp_path)
    planted = _stored_package(store_root, run_id)
    planted["controls"][0]["cited_records"].append("EV-9999")
    _run_file(store_root, run_id, "package.json").write_bytes(chain.record_bytes(planted))
    # D49-06, R49-01 F2: replay reports the seal cross-check before any rebuild.
    assert _replay(store_root, repository_root, run_id) == ("REPLAY_SEAL_INCONSISTENT",)

    # The stored package removed.
    store_root, repository_root, run_id = _sealed_run(tmp_path)
    _run_file(store_root, run_id, "package.json").unlink()
    assert _replay(store_root, repository_root, run_id) == ("REPLAY_PACKAGE_ABSENT",)

    # `build_document` rebound during replay only.
    store_root, repository_root, run_id = _sealed_run(tmp_path)
    real = _stored_package(store_root, run_id)

    def refusing(**_arguments: object) -> dict:
        raise fixture_run.FixtureRunRefusedError("FIXTURE_MANIFEST_UNUSABLE", "planted refusal")

    def detail_changed(**_arguments: object) -> dict:
        document = copy.deepcopy(real)
        # R64-02 (N06): controls[0] now carries no unresolved condition; plant the detail
        # into the first control whose condition is a dict (measured: index 2).
        [condition, *_rest] = [
            control["evaluator_output"]["unresolved_condition"]
            for control in document["controls"]
            if type(control["evaluator_output"]["unresolved_condition"]) is dict
        ]
        condition["detail"] = "planted detail"
        return document

    def test_only_kind(**_arguments: object) -> dict:
        document = copy.deepcopy(real)
        document["record_kind"] = "DEMO3_FIXTURE_RUN_TEST_ONLY_ARTIFACT"
        return document

    rebound_cases = (
        (refusing, ("REPLAY_PACKAGE_UNREBUILDABLE",)),
        (detail_changed, ("REPLAY_PACKAGE_DIFFERS", "REPLAY_TERMINAL_DIFFERS")),
        (test_only_kind, ("REPLAY_PACKAGE_DIFFERS", "REPLAY_TERMINAL_UNREBUILDABLE")),
    )
    for rebound, expected in rebound_cases:
        monkeypatch.setattr(fixture_run, "build_document", rebound)
        found = _replay(store_root, repository_root, run_id)
        monkeypatch.undo()
        assert found == expected, rebound.__name__
    assert _replay(store_root, repository_root, run_id) == ()

    # An uncoded exception inside `build_document` propagates and leaves the store unchanged.
    def raising(**_arguments: object) -> dict:
        raise KeyError("planted uncoded error")

    before = _snapshot(store_root, repository_root)
    monkeypatch.setattr(fixture_run, "build_document", raising)
    with pytest.raises(KeyError):
        _replay(store_root, repository_root, run_id)
    monkeypatch.undo()
    assert _snapshot(store_root, repository_root) == before


# ---------------------------------------------------------------------------------------------
# R43-12: BLOCKED and FAILED runs replay their terminal record only
# ---------------------------------------------------------------------------------------------


def test_a_blocked_or_failed_run_replays_its_terminal_record_only(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    seam = seam_applicability_records(sorted(PINNED_RECORDS))
    monkeypatch.setattr(
        entry, "_pre_run_applicability_refusal", lambda *_arguments, **_keywords: None
    )
    blocked = _sealed_run(tmp_path, applicability_records=seam)
    monkeypatch.undo()
    unusable = _planted_unusable_corpus(tmp_path)
    failed = _sealed_run(tmp_path, fixture_directory=unusable)
    for (store_root, repository_root, run_id), state, reason in (
        (blocked, "BLOCKED", "SVC_APPLICABILITY_NOT_BOUND"),
        (failed, "FAILED", "SVC_FIXTURE_ASSEMBLY_REFUSED"),
    ):
        record = _sealed_state(store_root, repository_root, run_id)["record"]
        assert (record["terminal_state"], record["reason_code"]) == (state, reason)

    counting = _Counting()
    monkeypatch.setattr(fixture_run, "build_document", counting)
    store_root, repository_root, run_id = blocked
    assert _replay(store_root, repository_root, run_id, applicability_records=seam) == ()
    assert counting.refusals == []
    store_root, repository_root, run_id = failed
    assert _replay(store_root, repository_root, run_id, fixture_directory=unusable) == ()
    assert counting.refusals == ["FIXTURE_MANIFEST_UNUSABLE"]
    monkeypatch.undo()

    # A planted package beside a BLOCKED or FAILED record breaks the seal (R43-16, CR43-03).
    for (store_root, repository_root, run_id), overrides in (
        (blocked, {"applicability_records": seam}),
        (failed, {"fixture_directory": unusable}),
    ):
        assert not _run_file(store_root, run_id, "package.json").exists()
        _run_file(store_root, run_id, "package.json").write_bytes(b"planted package bytes\n")
        assert _replay(store_root, repository_root, run_id, **overrides) == (
            "REPLAY_SEAL_INCONSISTENT",
        )
        _run_file(store_root, run_id, "package.json").unlink()
        assert _replay(store_root, repository_root, run_id, **overrides) == ()

    # Planted-mismatch controls: the stop is not reproduced by these inputs.
    store_root, repository_root, run_id = blocked
    assert _replay(store_root, repository_root, run_id) == ("REPLAY_STOP_DIFFERS",)
    store_root, repository_root, run_id = failed
    assert _replay(store_root, repository_root, run_id) == ("REPLAY_STOP_DIFFERS",)

    # The BLOCKED record rewritten with another stopped_at and its final event re-cited.
    store_root, repository_root, run_id = blocked
    rewritten = _sealed_state(store_root, repository_root, run_id)["record"]
    rewritten["stopped_at"] = "VALIDATED"
    data = chain.record_bytes(rewritten)
    _run_file(store_root, run_id, "terminal.json").write_bytes(data)
    event_path = _run_file(store_root, run_id, "events", "0004-BLOCKED.json")
    event = json.loads(event_path.read_bytes())
    event["terminal_record_sha256"] = hashlib.sha256(data).hexdigest()
    event_path.write_bytes(chain.record_bytes(event))
    assert _checker(_sealed_state(store_root, repository_root, run_id)) == (
        "TERMINAL_STOPPED_AT_MISMATCH",
    )
    found = _replay(store_root, repository_root, run_id, applicability_records=seam)
    assert found == ("REPLAY_SEAL_INCONSISTENT",)

    # A raised-unexpectedly FAILED run replays from the stored record (T-43-50).
    def raising(**_arguments: object) -> dict:
        raise KeyError("planted uncoded error")

    monkeypatch.setattr(fixture_run, "build_document", raising)
    store_root, repository_root, run_id = _sealed_run(tmp_path)
    monkeypatch.undo()
    record = _sealed_state(store_root, repository_root, run_id)["record"]
    assert (record["reason_code"], record["cause_code"]) == ("SVC_RUN_RAISED_UNEXPECTEDLY", None)
    counting = _Counting()
    monkeypatch.setattr(fixture_run, "build_document", counting)
    assert _replay(store_root, repository_root, run_id) == ()
    assert counting.refusals == []
    monkeypatch.undo()


def test_an_interrupted_failed_run_replays_from_its_stored_record(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-01 (d): SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION is in the non-reproducible FAILED class;
    replay re-derives no stop for it and calls `build_document` 0 times."""
    result = _drive("failed_run_interrupted", tmp_path, monkeypatch)
    monkeypatch.undo()
    store_root = result["store_root"]
    repository_root = result["repository_root"]
    run_id = result["envelope"]["run_id"]
    assert run_id == RUN_ID
    record = _sealed_state(store_root, repository_root, run_id)["record"]
    assert (record["terminal_state"], record["reason_code"], record["cause_code"]) == (
        "FAILED",
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
        None,
    )
    assert record["stopped_at"] == "CONSUMED"
    counting = _Counting()
    monkeypatch.setattr(fixture_run, "build_document", counting)
    assert _replay(store_root, repository_root, run_id) == ()
    assert counting.refusals == []
    # A planted package beside the FAILED record breaks the seal (R43-16).
    _run_file(store_root, run_id, "package.json").write_bytes(b"planted package bytes\n")
    assert _replay(store_root, repository_root, run_id) == ("REPLAY_SEAL_INCONSISTENT",)
    assert counting.refusals == []
    monkeypatch.undo()


def _replays_from_its_stored_record(
    case: str, expected: tuple, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """Drive `case` as its MATRIX driver does; replay binds the stored stop and its cause, calls
    `build_document` 0 times, and a planted package beside the record breaks the seal."""
    result = _drive(case, tmp_path, monkeypatch)
    monkeypatch.undo()
    store_root = result["store_root"]
    repository_root = result["repository_root"]
    run_id = result["envelope"]["run_id"]
    assert run_id == RUN_ID
    record = _sealed_state(store_root, repository_root, run_id)["record"]
    assert (record["terminal_state"], record["reason_code"], record["cause_code"]) == expected
    assert record["stopped_at"] == "AUTHORIZED"
    counting = _Counting()
    monkeypatch.setattr(fixture_run, "build_document", counting)
    assert _replay(store_root, repository_root, run_id) == ()
    assert counting.refusals == []
    _run_file(store_root, run_id, "package.json").write_bytes(b"planted package bytes\n")
    assert _replay(store_root, repository_root, run_id) == ("REPLAY_SEAL_INCONSISTENT",)
    assert counting.refusals == []
    monkeypatch.undo()


def test_a_drift_blocked_run_replays_from_its_stored_record(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-01 (d): no supplied input reproduces a resume-time drift; replay re-derives no stop
    for SVC_RESUME_INPUT_CHANGED and binds the stored cause."""
    _replays_from_its_stored_record(
        "blocked_resume_input_changed",
        ("BLOCKED", "SVC_RESUME_INPUT_CHANGED", "HAYES_CODE_COMMIT"),
        monkeypatch,
        tmp_path,
    )


def test_a_resume_authorization_blocked_run_replays_from_its_stored_record(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R44-01 (d): no supplied input reproduces a resume-time authorization refusal; replay
    re-derives no stop for SVC_RESUME_AUTHORIZATION_REFUSED and binds the stored cause."""
    _replays_from_its_stored_record(
        "blocked_resume_authorization_refused",
        ("BLOCKED", "SVC_RESUME_AUTHORIZATION_REFUSED", "SVC_AUTHORIZATION_EXPIRED"),
        monkeypatch,
        tmp_path,
    )


def test_a_bound_file_blocked_run_replays_its_terminal_record_only(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R43-18 (CR43-02): replay re-derives the bound-file stop from the supplied tree."""
    store_root, repository_root = _case(tmp_path)
    criteria = repository_root / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"
    original = criteria.read_bytes()
    criteria.write_bytes(original + b"\n")
    run_id = _run(store_root, repository_root)["run_id"]
    record = _sealed_state(store_root, repository_root, run_id)["record"]
    assert (record["terminal_state"], record["reason_code"]) == (
        "BLOCKED",
        "SVC_BOUND_FILES_NOT_PINNED",
    )
    assert _replay(store_root, repository_root, run_id) == ()
    criteria.write_bytes(original)
    assert _replay(store_root, repository_root, run_id) == ("REPLAY_STOP_DIFFERS",)
    criteria.write_bytes(original + b"\n")
    assert _replay(store_root, repository_root, run_id) == ()
    monkeypatch.setattr(entry, "_bound_files_pinned", lambda *_arguments: True)
    assert _replay(store_root, repository_root, run_id) == ("REPLAY_STOP_DIFFERS",)
    monkeypatch.undo()
    assert _replay(store_root, repository_root, run_id) == ()


def test_the_sealed_replay_bound_file_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R43-22 (GC43-WR-01): a SEALED run replayed over a supplied root whose bound files fail the
    bound-file chain is REPLAY_BOUND_FILES_NOT_PINNED, before any rebuild. With the check disarmed
    in memory, the review's probe PA reappears: a package schema of `{}` replays `()`."""
    # The five bound files in `test_run_service_entry.BOUND_FILES` order, spelled out.
    bound_files = (
        "PER_CONTROL_DESIGN_RECORD.json",
        "DESIGN_RULING_RECORD.json",
        "CRITERIA_RULING_RECORD.json",
        "FIXTURE_RUN_PACKAGE.schema.json",
        "FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json",
    )
    store_root, repository_root, run_id = _sealed_run(tmp_path)
    demo3 = repository_root / "docs" / "demo3"

    def appended(data: bytes) -> bytes:
        return data + b"\n"

    def emptied(_data: bytes) -> bytes:
        return b"{}"

    variants = [(name, appended) for name in bound_files]
    variants.append(("FIXTURE_RUN_PACKAGE.schema.json", emptied))
    variants.append(("FIXTURE_RUN_PACKAGE.schema.json", lambda _data: b"{}\n"))
    variants.append(("FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json", emptied))
    assert len(variants) == 8

    def replayed_with(name: str, data_of) -> tuple:
        path = demo3 / name
        original = path.read_bytes()
        path.write_bytes(data_of(original))
        found = _replay(store_root, repository_root, run_id)
        path.write_bytes(original)
        return found

    # Leg 1: each changed tree is REPLAY_BOUND_FILES_NOT_PINNED; each restored tree replays `()`.
    for name, data_of in variants:
        assert replayed_with(name, data_of) == ("REPLAY_BOUND_FILES_NOT_PINNED",), name
        assert _replay(store_root, repository_root, run_id) == (), name
    # Leg 2: disarmed in memory, `{}` replays `()` (PA) and the criteria change is a rebuild diff.
    monkeypatch.setattr(entry, "_bound_files_unchanged", lambda *_arguments: True)
    schema_emptied = replayed_with("FIXTURE_RUN_PACKAGE.schema.json", emptied)
    criteria_appended = replayed_with("CRITERIA_RULING_RECORD.json", appended)
    monkeypatch.undo()
    assert schema_emptied == ()
    assert criteria_appended == ("REPLAY_PACKAGE_DIFFERS", "REPLAY_TERMINAL_DIFFERS")
    # Leg 3: restored, `{}` is REPLAY_BOUND_FILES_NOT_PINNED again.
    assert replayed_with("FIXTURE_RUN_PACKAGE.schema.json", emptied) == (
        "REPLAY_BOUND_FILES_NOT_PINNED",
    )
    # Leg 4: the PF run, sealed with the run's recheck disarmed, then replayed armed.
    store_root, repository_root = _case(tmp_path)
    criteria = repository_root / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"
    pinned = criteria.read_bytes()
    original_build = fixture_run.build_document

    def changing(**arguments: object) -> dict:
        criteria.write_bytes(criteria.read_bytes() + b"\n")
        return original_build(**arguments)

    monkeypatch.setattr(entry, "_bound_files_unchanged", lambda *_arguments: True)
    monkeypatch.setattr(entry, "_document_bindings_pinned", lambda *_arguments: True)
    monkeypatch.setattr(fixture_run, "build_document", changing)
    envelope = _run(store_root, repository_root)
    monkeypatch.undo()
    assert envelope["terminal_state"] == "SEALED", envelope
    assert envelope["package_sha256"] == (
        "afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"
    )
    changed_tree = _replay(store_root, repository_root, envelope["run_id"])
    criteria.write_bytes(pinned)
    pinned_tree = _replay(store_root, repository_root, envelope["run_id"])
    assert changed_tree == ("REPLAY_BOUND_FILES_NOT_PINNED",)
    assert pinned_tree == ("REPLAY_PACKAGE_DIFFERS", "REPLAY_TERMINAL_DIFFERS")


def test_a_bound_file_changed_failed_run_replays_its_terminal_record_only(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R43-22 and R43-24: a FAILED SVC_BOUND_FILES_CHANGED_DURING_RUN run depends on a mid-run
    change no supplied input reproduces. Over the pinned tree its terminal record is rebuilt from
    the stored cause and `build_document` is not called; over the changed tree the stop differs."""
    store_root, repository_root = _case(tmp_path)
    criteria = repository_root / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"
    pinned = criteria.read_bytes()
    original_build = fixture_run.build_document

    def changing(**arguments: object) -> dict:
        criteria.write_bytes(criteria.read_bytes() + b"\n")
        return original_build(**arguments)

    monkeypatch.setattr(fixture_run, "build_document", changing)
    run_id = _run(store_root, repository_root)["run_id"]
    monkeypatch.undo()
    record = _sealed_state(store_root, repository_root, run_id)["record"]
    assert (record["terminal_state"], record["reason_code"], record["cause_code"]) == (
        "FAILED",
        "SVC_BOUND_FILES_CHANGED_DURING_RUN",
        None,
    )
    criteria.write_bytes(pinned)
    counting = _Counting()
    monkeypatch.setattr(fixture_run, "build_document", counting)
    assert _replay(store_root, repository_root, run_id) == ()
    assert counting.refusals == []
    monkeypatch.undo()
    criteria.write_bytes(pinned + b"\n")
    assert _replay(store_root, repository_root, run_id) == ("REPLAY_STOP_DIFFERS",)


def test_a_restored_bound_record_failed_run_replays_its_terminal_record_only(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R43-25 (GC43B-WR-01): the run sealed FAILED SVC_BOUND_FILES_CHANGED_DURING_RUN by the
    bindings check (criteria changed before demo3 reads it, restored before the recheck) replays
    `()` over the pinned tree without calling `build_document`, and REPLAY_STOP_DIFFERS over the
    changed tree."""
    store_root, repository_root = _case(tmp_path)
    criteria = repository_root / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"
    pinned = criteria.read_bytes()
    original_read = fixture_run._read_bound_inputs

    def restoring(root: object) -> dict:
        criteria.write_bytes(pinned + b"\n")
        try:
            return original_read(root)
        finally:
            criteria.write_bytes(pinned)

    monkeypatch.setattr(fixture_run, "_read_bound_inputs", restoring)
    run_id = _run(store_root, repository_root)["run_id"]
    monkeypatch.undo()
    record = _sealed_state(store_root, repository_root, run_id)["record"]
    assert (record["terminal_state"], record["reason_code"], record["cause_code"]) == (
        "FAILED",
        "SVC_BOUND_FILES_CHANGED_DURING_RUN",
        None,
    )
    assert criteria.read_bytes() == pinned
    counting = _Counting()
    monkeypatch.setattr(fixture_run, "build_document", counting)
    assert _replay(store_root, repository_root, run_id) == ()
    assert counting.refusals == []
    monkeypatch.undo()
    criteria.write_bytes(pinned + b"\n")
    assert _replay(store_root, repository_root, run_id) == ("REPLAY_STOP_DIFFERS",)


def test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R43-26 (GC43B-WR-02): a bound file changed inside `build_document` so that demo3 itself
    refuses seals FAILED SVC_BOUND_FILES_CHANGED_DURING_RUN with a null cause, not the assembly
    refusal; it replays `()` over the pinned tree and REPLAY_STOP_DIFFERS over the changed tree.
    With the handler's recheck disarmed in memory, the review's table reappears: FAILED
    SVC_FIXTURE_ASSEMBLY_REFUSED with demo3's cause, REPLAY_STOP_DIFFERS over the pinned tree. A
    demo3 refusal over unchanged files is still the assembly refusal. Legs 5-6 carry T-43-95, the
    ruled residual (assembly refusal over a tree restored inside demo3's reads), and leg 6 shows
    leg 5 would go red if the handler saw the change."""
    original_build = fixture_run.build_document
    # (file, the bytes written inside the build or None to delete it, demo3's cause today)
    variants = (
        ("CRITERIA_RULING_RECORD.json", b"{}", "BOUND_INPUT_UNREADABLE"),
        ("CRITERIA_RULING_RECORD.json", b"not json", "BOUND_INPUT_UNREADABLE"),
        ("CRITERIA_RULING_RECORD.json", None, "BOUND_INPUT_UNREADABLE"),
        ("FIXTURE_RUN_PACKAGE.schema.json", b'{"type": "array"}', "DOCUMENT_SCHEMA_INVALID"),
    )

    def refused_run(name: str, payload, *, disarmed: bool) -> tuple:
        store_root, repository_root = _case(tmp_path)
        path = repository_root / "docs" / "demo3" / name
        pinned = path.read_bytes()

        def changing(**arguments: object) -> dict:
            if payload is None:
                path.unlink()
            else:
                path.write_bytes(payload)
            return original_build(**arguments)

        if disarmed:
            monkeypatch.setattr(entry, "_bound_files_unchanged", lambda *_arguments: True)
        monkeypatch.setattr(fixture_run, "build_document", changing)
        envelope = _run(store_root, repository_root)
        monkeypatch.undo()
        state = _sealed_state(store_root, repository_root, envelope["run_id"])
        return envelope, state, store_root, repository_root, path, pinned

    # Leg 1: each refusal over a changed tree is the bound-file stop, and replays as R43-24 says.
    for name, payload, _cause in variants:
        envelope, state, store_root, repository_root, path, pinned = refused_run(
            name, payload, disarmed=False
        )
        assert envelope["terminal_state"] == "FAILED", (name, payload, envelope)
        assert envelope["reason_code"] == "SVC_BOUND_FILES_CHANGED_DURING_RUN", (name, payload)
        assert entry.exit_code_of(envelope) == 31, (name, payload)
        assert state["record"]["cause_code"] is None, (name, payload)
        assert state["record"]["stopped_at"] == "EVALUATING", (name, payload)
        assert state["names"][-1] == "0007-FAILED.json", (name, payload, state["names"])
        assert state["package"] is None, (name, payload)
        assert _checker(state) == (), (name, payload)
        run_id = envelope["run_id"]
        assert _replay(store_root, repository_root, run_id) == ("REPLAY_STOP_DIFFERS",), name
        path.write_bytes(pinned)
        counting = _Counting()
        monkeypatch.setattr(fixture_run, "build_document", counting)
        assert _replay(store_root, repository_root, run_id) == (), (name, payload)
        assert counting.refusals == [], (name, payload)
        monkeypatch.undo()
    # Leg 2: the handler's recheck disarmed in memory: the review's GC43B-WR-02 table.
    for name, payload, cause in variants:
        envelope, state, store_root, repository_root, path, pinned = refused_run(
            name, payload, disarmed=True
        )
        assert envelope["reason_code"] == "SVC_FIXTURE_ASSEMBLY_REFUSED", (name, payload)
        assert state["record"]["cause_code"] == cause, (name, payload)
        path.write_bytes(pinned)
        run_id = envelope["run_id"]
        assert _replay(store_root, repository_root, run_id) == ("REPLAY_STOP_DIFFERS",), name
    # Leg 3: restored, the first variant is the bound-file stop again.
    envelope, state, *_rest = refused_run("CRITERIA_RULING_RECORD.json", b"{}", disarmed=False)
    assert envelope["reason_code"] == "SVC_BOUND_FILES_CHANGED_DURING_RUN", envelope
    # Leg 4: a demo3 refusal over unchanged bound files is still the assembly refusal.
    unusable = _planted_unusable_corpus(tmp_path)
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root, fixture_directory=unusable)
    record = _sealed_state(store_root, repository_root, envelope["run_id"])["record"]
    assert (envelope["terminal_state"], envelope["reason_code"], record["cause_code"]) == (
        "FAILED",
        "SVC_FIXTURE_ASSEMBLY_REFUSED",
        "FIXTURE_MANIFEST_UNUSABLE",
    )
    found = _replay(store_root, repository_root, envelope["run_id"], fixture_directory=unusable)
    assert found == ()
    # Leg 5 (R43-30; T-43-95 accepts it, GC43C-WR-01): a change made inside demo3's own read and
    # restored before the handler's recheck, or a transient read failure, leaves the tree pinned,
    # so the run seals demo3's assembly refusal, and that record replays REPLAY_STOP_DIFFERS over
    # the pinned tree and over the changed tree. Pinned so that any change of behaviour is seen.
    original_read = fixture_run._read_bound_inputs
    original_valid = fixture_run._document_valid

    def restoring(path: Path, payload: bytes, original):
        def call(*arguments: object):
            pinned = path.read_bytes()
            path.write_bytes(payload)
            try:
                return original(*arguments)
            finally:
                path.write_bytes(pinned)

        return call

    def transient(*_arguments: object) -> dict:
        raise PermissionError("a transient sharing violation")

    def residual_run(name, payload, seam: str, counting=None, **disarm) -> tuple:
        store_root, repository_root = _case(tmp_path)
        path = None if name is None else repository_root / "docs" / "demo3" / name
        if path is None:
            wrapper = transient
        else:
            original = original_read if seam == "_read_bound_inputs" else original_valid
            wrapper = restoring(path, payload, original)
        monkeypatch.setattr(fixture_run, seam, wrapper)
        for predicate_name, stand_in in disarm.items():
            monkeypatch.setattr(entry, predicate_name, stand_in)
        if counting is not None:
            monkeypatch.setattr(fixture_run, "build_document", counting)
        envelope = _run(store_root, repository_root)
        monkeypatch.undo()
        state = _sealed_state(store_root, repository_root, envelope["run_id"])
        return envelope, state, store_root, repository_root, path

    # (file or None for the transient failure, bytes read in its place, demo3 seam, the cause)
    criteria, schema = "CRITERIA_RULING_RECORD.json", "FIXTURE_RUN_PACKAGE.schema.json"
    residuals = (
        (criteria, b"{}", "_read_bound_inputs", "BOUND_INPUT_UNREADABLE"),
        (criteria, b"not json", "_read_bound_inputs", "BOUND_INPUT_UNREADABLE"),
        ("PER_CONTROL_DESIGN_RECORD.json", b"{}", "_read_bound_inputs", "BOUND_INPUT_UNREADABLE"),
        (None, None, "_read_bound_inputs", "BOUND_INPUT_UNREADABLE"),
        (schema, b'{"type": "array"}', "_document_valid", "DOCUMENT_SCHEMA_INVALID"),
    )
    for name, payload, seam, cause in residuals:
        envelope, state, store_root, repository_root, path = residual_run(name, payload, seam)
        assert envelope["terminal_state"] == "FAILED", (name, payload, envelope)
        assert envelope["reason_code"] == "SVC_FIXTURE_ASSEMBLY_REFUSED", (name, payload)
        assert entry.exit_code_of(envelope) == 31, (name, payload)
        assert state["record"]["cause_code"] == cause, (name, payload)
        assert state["record"]["stopped_at"] == "EVALUATING", (name, payload)
        assert state["names"][-1] == "0007-FAILED.json", (name, payload, state["names"])
        assert state["package"] is None, (name, payload)
        assert _checker(state) == (), (name, payload)
        # The tree reads pinned after the run, so the handler's recheck saw no change.
        assert entry._bound_files_pinned(repository_root), (name, payload)
        assert entry._bound_files_unchanged(repository_root), (name, payload)
        run_id = envelope["run_id"]
        assert _replay(store_root, repository_root, run_id) == ("REPLAY_STOP_DIFFERS",), name
        if path is not None:
            pinned = path.read_bytes()
            path.write_bytes(payload)
            assert _replay(store_root, repository_root, run_id) == ("REPLAY_STOP_DIFFERS",), name
            path.write_bytes(pinned)
    # Leg 6: leg 5 tells the residual apart. With the handler made to see a change in memory
    # (`_bound_files_unchanged` rebound to False), the same runs seal the bound-file stop with a
    # null cause and replay `()` over the pinned tree, so leg 5 would go red on that behaviour.
    # All five residuals (GC43D-IN-02), and `_Counting` shows demo3 refused with the residual's
    # cause (GC43D-IN-01).
    for name, payload, seam, cause in residuals:
        counting = _Counting()
        envelope, state, store_root, repository_root, _path = residual_run(
            name,
            payload,
            seam,
            counting=counting,
            _bound_files_unchanged=lambda *_arguments: False,
        )
        assert (envelope["reason_code"], state["record"]["cause_code"]) == (
            "SVC_BOUND_FILES_CHANGED_DURING_RUN",
            None,
        ), (name, payload)
        assert _replay(store_root, repository_root, envelope["run_id"]) == (), (name, payload)
        assert counting.refusals == [cause], (name, payload)


# ---------------------------------------------------------------------------------------------
# R43-05: the cross-check, and the codes themselves
# ---------------------------------------------------------------------------------------------


def test_replay_reads_the_cross_check(tmp_path: Path) -> None:
    store_root, repository_root, run_id = _sealed_run(tmp_path)
    _run_file(store_root, run_id, "events", "0007-SEALED.json").unlink()
    assert _checker(_sealed_state(store_root, repository_root, run_id)) == (
        "TERMINAL_RECORD_ORPHANED",
    )
    assert _replay(store_root, repository_root, run_id) == ("REPLAY_SEAL_INCONSISTENT",)

    store_root, repository_root, run_id = _sealed_run(tmp_path)
    altered = _sealed_state(store_root, repository_root, run_id)["record"]
    altered["sealed_at_utc"] = "2026-10-18T12:00:00Z"
    _run_file(store_root, run_id, "terminal.json").write_bytes(chain.record_bytes(altered))
    assert _checker(_sealed_state(store_root, repository_root, run_id)) == (
        "TERMINAL_CITATION_MISMATCH",
        "TERMINAL_INSTANT_MISMATCH",
    )
    assert _replay(store_root, repository_root, run_id) == ("REPLAY_SEAL_INCONSISTENT",)

    unknown = "SVC-" + "0" * 64
    assert _replay(store_root, repository_root, unknown) == ("REPLAY_RECORDS_UNREADABLE",)
    assert _replay(store_root, repository_root, "not a run id") == ("REPLAY_RECORDS_UNREADABLE",)


def test_the_replay_codes_equal_their_names() -> None:
    values = [getattr(entry, name) for name in CODE_NAMES]
    assert values == list(CODE_NAMES)
    assert len(set(values)) == 13
    for value in values:
        assert not is_success_shaped(value), value
        assert value not in CONTROL_OUTCOMES, value
    assert entry.REPLAY_FINDING_CODES == CODE_NAMES
