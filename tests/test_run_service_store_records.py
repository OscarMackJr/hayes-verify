"""Phase 42 plan 03, run records: SC1 write-once manifest, acceptance order, append guards.

* SC1 / LIFE-02 / D42-06 / D42-18: a second manifest write for the same run is refused
  `STORE_RECORD_EXISTS`, the first manifest stays byte-identical, and no temporary name is left.
* D42-12 / D42-13 / D42-17: an accepted request writes the manifest, then RECEIVED, VALIDATED and
  AUTHORIZED, chained from the manifest digest and each at the injected `now`.
* LIFE-03 / RESEARCH Pitfall 1: an append extends the chain and refuses an illegal step, a log
  that does not verify and a sequence number already taken, writing nothing on a refusal. Each of
  the three append checks is load-bearing, disarmed in memory through the `monkeypatch` fixture
  parameter and restored.
* D42-14 / D42-15 / D41-10: a final event carries the stand-in terminal digest, BLOCKED and FAILED
  an `SVC_*` reason code; BLOCKED only before consumption, FAILED only after it, nothing after a
  final event. Every step driven here is one of the plan's pre-registered transitions.
* R42-02: an invalid `now`, a ledger that is not a frozenset and a malformed Hayes commit raise
  before anything is written, so a caller error is never journaled.

Every store here is a directory made by the test under `tmp_path`, beside a fake repository root
of its own (D42-04); nothing is written under the real repository. Expected codes and file names
are spelled out literally, never read from the constants the store uses.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_store_records.py
"""

from __future__ import annotations

import copy
import hashlib
import itertools
import json
from pathlib import Path
from typing import Final

import pytest
from jsonschema import Draft202012Validator
from test_run_service_authorization import NOW, VALID_AUTHORIZATION, VALID_REQUEST
from test_run_service_store import leg_problems

import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify.run_service_request import run_id_for

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_SCHEMA: Final[dict] = json.loads(
    (REPO_ROOT / "schemas" / "run_service_manifest.schema.json").read_text(encoding="utf-8")
)
EVENT_SCHEMA: Final[dict] = json.loads(
    (REPO_ROOT / "schemas" / "run_service_event.schema.json").read_text(encoding="utf-8")
)

HAYES_COMMIT: Final[str] = hashlib.sha1(b"phase 42 plan 03 stand-in hayes commit").hexdigest()
OTHER_HAYES_COMMIT: Final[str] = hashlib.sha1(b"phase 42 plan 03 another commit").hexdigest()
FIXTURE_CORPUS_SHA256: Final[str] = hashlib.sha256(
    b"phase 43 plan 01 stand-in corpus"
).hexdigest()
STAND_IN_TERMINAL: Final[str] = hashlib.sha256(b"stand-in terminal record bytes").hexdigest()
BLOCKED_REASON: Final[str] = "SVC_AUTHORIZATION_ALREADY_CONSUMED"
FAILED_REASON: Final[str] = "SVC_STAND_IN_REASON"

ACCEPTED_EVENT_NAMES: Final[list[str]] = [
    "0001-RECEIVED.json",
    "0002-VALIDATED.json",
    "0003-AUTHORIZED.json",
]
EXPECTED_APPEND_CODES: Final[list[str]] = [
    "STORE_LOG_NOT_INTACT",
    "STORE_TRANSITION_ILLEGAL",
    "STORE_SEQUENCE_TAKEN",
]

_UNIQUE = itertools.count()
# The saved originals a race driver's wrapper calls; taken once, so wrappers never stack.
_ORIGINAL_STEP_LEGAL = store._step_legal


# ---------------------------------------------------------------------------------------------
# Helpers: a store and a fake repository under tmp_path
# ---------------------------------------------------------------------------------------------


def _store(tmp_path: Path) -> tuple[Path, Path]:
    """A fresh `(store_root, repository_root)` pair in its own subdirectory of `tmp_path`. The
    fake repository has an empty `.git/` (WR42-02), `docs/`, `evidence/`, `generated/` and
    `.planning/`; the store root is a sibling of it, so it is outside every protected tree."""
    case = tmp_path / f"case{next(_UNIQUE)}"
    store_root = case / "store"
    repository_root = case / "repo"
    store_root.mkdir(parents=True)
    (repository_root / "docs").mkdir(parents=True)
    (repository_root / ".git").mkdir()
    for name in ("evidence", "generated", ".planning"):
        (repository_root / name).mkdir()
    return store_root, repository_root


def _roots(store_root: Path, repository_root: Path) -> dict:
    return {"store_root": store_root, "repository_root": repository_root}


def _request() -> dict:
    return copy.deepcopy(VALID_REQUEST)


def _authorization() -> dict:
    return copy.deepcopy(VALID_AUTHORIZATION)


def _manifest(hayes_code_commit: str = HAYES_COMMIT) -> dict:
    return chain.manifest_for(
        _request(),
        _authorization(),
        hayes_code_commit=hayes_code_commit,
        fixture_corpus_sha256=FIXTURE_CORPUS_SHA256,
    )


def _submit(store_root: Path, repository_root: Path, request: object, **overrides) -> tuple:
    arguments = {
        "consumed_ids": frozenset(),
        "now": NOW,
        "hayes_code_commit": HAYES_COMMIT,
        "fixture_corpus_sha256": FIXTURE_CORPUS_SHA256,
        **_roots(store_root, repository_root),
        **overrides,
    }
    return store.submit_request(request, _authorization(), **arguments)


def _accept(store_root: Path, repository_root: Path) -> str:
    outcome, run_id = _submit(store_root, repository_root, _request())
    assert outcome == "RUN_OPENED", outcome
    return run_id


def _append(
    store_root: Path,
    repository_root: Path,
    run_id: str,
    entered_state: str,
    *,
    terminal: str | None = None,
    reason: str | None = None,
) -> str:
    return store.append_event(
        run_id=run_id,
        entered_state=entered_state,
        entered_at_utc=NOW,
        terminal_record_sha256=terminal,
        reason_code=reason,
        **_roots(store_root, repository_root),
    )


def _outcome(call) -> str:
    """The code of the `StoreRefusedError` that `call` raises, or what it returns."""
    try:
        return call()
    except store.StoreRefusedError as refused:
        return refused.code


def _events_directory(store_root: Path, run_id: str) -> Path:
    return store_root / "runs" / run_id / "events"


def _names(directory: Path) -> list[str]:
    return sorted(entry.name for entry in directory.iterdir())


def _listing(root: Path) -> list[str]:
    return sorted(path.relative_to(root).as_posix() for path in root.rglob("*"))


def _no_temporary_name(root: Path) -> bool:
    return not any(path.name.startswith(".record-") for path in root.rglob("*"))


def _state(store_root: Path, repository_root: Path, run_id: str) -> str | None:
    _manifest_bytes, events = store.read_run(run_id=run_id, **_roots(store_root, repository_root))
    return chain.current_state(events)


def _refused_and_unchanged(
    store_root: Path, repository_root: Path, run_id: str, expected: str, call
) -> None:
    """`call` refuses with `expected`, and the run's events listing is unchanged."""
    events_directory = _events_directory(store_root, run_id)
    before = _names(events_directory)
    assert _outcome(call) == expected
    assert _names(events_directory) == before
    assert _no_temporary_name(events_directory)


def _raises_value_error_and_unchanged(
    store_root: Path, repository_root: Path, run_id: str, call
) -> None:
    events_directory = _events_directory(store_root, run_id)
    before = _names(events_directory)
    with pytest.raises(ValueError, match="terminal_record_sha256"):
        call()
    assert _names(events_directory) == before
    assert _no_temporary_name(events_directory)


# ---------------------------------------------------------------------------------------------
# SC1: the manifest is written once (D42-06, D42-18)
# ---------------------------------------------------------------------------------------------


def test_a_second_manifest_write_is_refused_and_the_first_is_unchanged(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    roots = _roots(store_root, repository_root)
    manifest = _manifest()
    run_id = store._write_manifest(manifest, **roots)
    run_directory = store_root / "runs" / run_id
    manifest_path = run_directory / "manifest.json"
    first = manifest_path.read_bytes()
    assert first == chain.record_bytes(manifest)
    other = _manifest(OTHER_HAYES_COMMIT)
    assert other["run_id"] == run_id
    assert other != manifest
    for candidate in (manifest, other):
        with pytest.raises(store.StoreRefusedError) as raised:
            store._write_manifest(candidate, **roots)
        assert raised.value.code == "STORE_RECORD_EXISTS"
        assert manifest_path.read_bytes() == first
        assert manifest_path.stat().st_nlink == 1
        assert _names(run_directory) == ["events", "manifest.json"]
        assert _names(run_directory / "events") == []
        assert _no_temporary_name(store_root)


# ---------------------------------------------------------------------------------------------
# Acceptance: write order and chain (D42-12, D42-13, D42-17)
# ---------------------------------------------------------------------------------------------


def test_an_accepted_request_writes_the_manifest_then_three_chained_events(
    tmp_path: Path,
) -> None:
    store_root, repository_root = _store(tmp_path)
    run_id = run_id_for(VALID_REQUEST)
    assert _submit(store_root, repository_root, _request()) == ("RUN_OPENED", run_id)
    prefix = f"runs/{run_id}"
    assert _listing(store_root) == sorted(
        [
            "runs",
            prefix,
            f"{prefix}/events",
            f"{prefix}/manifest.json",
            *(f"{prefix}/events/{name}" for name in ACCEPTED_EVENT_NAMES),
        ]
    )
    assert not (store_root / "journal").exists()
    manifest_bytes, events = store.read_run(run_id=run_id, **_roots(store_root, repository_root))
    assert manifest_bytes == chain.record_bytes(_manifest())
    assert [name for name, _data in events] == ACCEPTED_EVENT_NAMES
    documents = [json.loads(data.decode("utf-8")) for _name, data in events]
    cited = [hashlib.sha256(manifest_bytes).hexdigest()] + [
        hashlib.sha256(data).hexdigest() for _name, data in events[:-1]
    ]
    assert [document["previous_sha256"] for document in documents] == cited
    assert [document["entered_state"] for document in documents] == [
        "RECEIVED",
        "VALIDATED",
        "AUTHORIZED",
    ]
    assert [document["sequence"] for document in documents] == [1, 2, 3]
    assert all(document["entered_at_utc"] == NOW for document in documents)
    assert chain.verify_chain(manifest_bytes, events) == ()
    assert chain.current_state(events) == "AUTHORIZED"


def test_the_records_are_published_in_the_ruled_order(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root = _store(tmp_path)
    recorded: list[str] = []
    original = store._publish_exclusive

    def recording(data: bytes, *, record_path: Path) -> None:
        recorded.append(record_path.name)
        return original(data, record_path=record_path)

    monkeypatch.setattr(store, "_publish_exclusive", recording)
    _accept(store_root, repository_root)
    monkeypatch.undo()
    assert recorded == [
        "manifest.json",
        "0001-RECEIVED.json",
        "0002-VALIDATED.json",
        "0003-AUTHORIZED.json",
    ]


def test_a_publish_failure_is_reported_and_never_falls_back(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root = _store(tmp_path)
    message = "a private operating-system message"

    def refuse_link(*_arguments, **_keywords) -> None:
        raise PermissionError(message)

    monkeypatch.setattr(store.os, "link", refuse_link)
    with pytest.raises(store.StoreRefusedError) as raised:
        store._write_manifest(_manifest(), **_roots(store_root, repository_root))
    monkeypatch.undo()
    assert raised.value.code == "STORE_WRITE_FAILED"
    assert "PermissionError" in raised.value.detail
    assert message not in raised.value.detail
    assert message not in str(raised.value)
    run_directory = store_root / "runs" / _manifest()["run_id"]
    assert not (run_directory / "manifest.json").exists()
    assert _names(run_directory) == ["events"]
    assert _no_temporary_name(store_root)


def _malformed_manifests() -> dict[str, dict]:
    """WR42-01: manifests that `manifest_for` could never emit, each one defect from a real one."""
    cases: dict[str, dict] = {
        "binds_nothing": {
            "record_kind": "RUN_SERVICE_MANIFEST",
            "run_id": "SVC-" + "d" * 64,
            "anything": [1, 2],
        }
    }
    changes: dict[str, tuple[str, object]] = {
        "run_id_not_the_request_digest": ("run_id", "SVC-" + "e" * 64),
        "duplicated_control_ids": ("control_ids", [_manifest()["control_ids"][0]] * 21),
        "unapproved_control_ids": ("control_ids", [f"EMS-CTRL-{n}" for n in range(100, 121)]),
        "unsorted_control_ids": ("control_ids", list(reversed(_manifest()["control_ids"]))),
        "other_ems_commit": (
            "ems_authority_pin",
            {**_manifest()["ems_authority_pin"], "ems_commit": "1" * 40},
        ),
        "other_profile": ("profile_document_sha256", "f" * 64),
        "upper_hayes_commit": ("hayes_code_commit", HAYES_COMMIT.upper()),
        "short_request_record_sha256": ("request_record_sha256", "a" * 63),
        "target_with_newline": ("target_repository", _manifest()["target_repository"] + "\n"),
    }
    for label, (key, value) in changes.items():
        changed = _manifest()
        assert changed[key] != value, label
        changed[key] = value
        cases[label] = changed
    extra = _manifest()
    extra["status"] = "RECEIVED"
    cases["extra_field"] = extra
    missing = _manifest()
    del missing["commit_sha"]
    cases["missing_field"] = missing
    return cases


def test_write_manifest_refuses_a_manifest_the_builder_could_not_emit(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    roots = _roots(store_root, repository_root)
    validator = Draft202012Validator(MANIFEST_SCHEMA)
    assert validator.is_valid(_manifest())
    published = []
    for label, manifest in _malformed_manifests().items():
        try:
            store._write_manifest(manifest, **roots)
        except ValueError:
            continue
        published.append(label)
    assert published == []
    assert _listing(store_root) == []
    # The bogus run ids reserve nothing: the real request still opens its run.
    opened = _submit(store_root, repository_root, _request())
    assert opened == ("RUN_OPENED", run_id_for(VALID_REQUEST))


# ---------------------------------------------------------------------------------------------
# Appends: legal steps, refusals, final events (Pitfall 1, D42-14, D42-15, D41-10)
# ---------------------------------------------------------------------------------------------


def test_append_extends_the_chain_and_refuses_an_illegal_step(tmp_path: Path) -> None:
    # Run 1: AUTHORIZED -> CONSUMED -> FAILED, refusing SEALED and BLOCKED from CONSUMED.
    first_store, first_repository = _store(tmp_path)
    run = _accept(first_store, first_repository)
    ctx = (first_store, first_repository, run)
    assert _append(*ctx, "CONSUMED") == "0004-CONSUMED.json"
    _refused_and_unchanged(
        *ctx,
        "STORE_TRANSITION_ILLEGAL",
        lambda: _append(*ctx, "SEALED", terminal=STAND_IN_TERMINAL),
    )
    _refused_and_unchanged(
        *ctx,
        "STORE_TRANSITION_ILLEGAL",
        lambda: _append(*ctx, "BLOCKED", terminal=STAND_IN_TERMINAL, reason=BLOCKED_REASON),
    )
    _raises_value_error_and_unchanged(*ctx, lambda: _append(*ctx, "FAILED", reason=FAILED_REASON))
    assert (
        _append(*ctx, "FAILED", terminal=STAND_IN_TERMINAL, reason=FAILED_REASON)
        == "0005-FAILED.json"
    )
    assert _state(*ctx) == "FAILED"
    for entered_state, terminal, reason in (
        ("FAILED", STAND_IN_TERMINAL, FAILED_REASON),
        ("ACQUIRING", None, None),
    ):
        _refused_and_unchanged(
            *ctx,
            "STORE_TRANSITION_ILLEGAL",
            lambda s=entered_state, t=terminal, r=reason: _append(*ctx, s, terminal=t, reason=r),
        )
    assert _names(_events_directory(first_store, run)) == [
        *ACCEPTED_EVENT_NAMES,
        "0004-CONSUMED.json",
        "0005-FAILED.json",
    ]

    # Run 2: AUTHORIZED -> BLOCKED, then nothing.
    second_store, second_repository = _store(tmp_path)
    run = _accept(second_store, second_repository)
    ctx2 = (second_store, second_repository, run)
    _raises_value_error_and_unchanged(
        *ctx2, lambda: _append(*ctx2, "BLOCKED", reason=BLOCKED_REASON)
    )
    assert (
        _append(*ctx2, "BLOCKED", terminal=STAND_IN_TERMINAL, reason=BLOCKED_REASON)
        == "0004-BLOCKED.json"
    )
    assert _state(*ctx2) == "BLOCKED"
    _refused_and_unchanged(*ctx2, "STORE_TRANSITION_ILLEGAL", lambda: _append(*ctx2, "CONSUMED"))
    _refused_and_unchanged(
        *ctx2,
        "STORE_TRANSITION_ILLEGAL",
        lambda: _append(*ctx2, "FAILED", terminal=STAND_IN_TERMINAL, reason=FAILED_REASON),
    )

    # Run 3: CONSUMED, ACQUIRING, EVALUATING, SEALED.
    third_store, third_repository = _store(tmp_path)
    run = _accept(third_store, third_repository)
    ctx3 = (third_store, third_repository, run)
    assert _append(*ctx3, "CONSUMED") == "0004-CONSUMED.json"
    assert _append(*ctx3, "ACQUIRING") == "0005-ACQUIRING.json"
    assert _append(*ctx3, "EVALUATING") == "0006-EVALUATING.json"
    assert _append(*ctx3, "SEALED", terminal=STAND_IN_TERMINAL) == "0007-SEALED.json"
    assert _state(*ctx3) == "SEALED"
    manifest_bytes, events = store.read_run(run_id=run, **_roots(third_store, third_repository))
    assert chain.verify_chain(manifest_bytes, events) == ()
    sealed = json.loads(events[-1][1].decode("utf-8"))
    assert sealed["terminal_record_sha256"] == STAND_IN_TERMINAL
    assert "reason_code" not in sealed


def _plant_fork(store_root: Path, repository_root: Path, run_id: str) -> None:
    """A second event at sequence 2, valid builder bytes, written into the run's own events/."""
    _manifest_bytes, events = store.read_run(run_id=run_id, **_roots(store_root, repository_root))
    fork = chain.event_for(
        run_id=run_id,
        sequence=2,
        entered_state="BLOCKED",
        entered_at_utc=NOW,
        previous_sha256=hashlib.sha256(events[0][1]).hexdigest(),
        terminal_record_sha256=STAND_IN_TERMINAL,
        reason_code=BLOCKED_REASON,
    )
    (_events_directory(store_root, run_id) / "0002-BLOCKED.json").write_bytes(
        chain.record_bytes(fork)
    )


def _install_race(monkeypatch: pytest.MonkeyPatch, events_directory: Path) -> None:
    """Rebind `_step_legal` to a wrapper that writes `0004-FAILED.json` into the run's events/,
    then returns the saved original's result."""

    def racing(*arguments, **keywords) -> bool:
        (events_directory / "0004-FAILED.json").write_bytes(b"race plant\n")
        return _ORIGINAL_STEP_LEGAL(*arguments, **keywords)

    monkeypatch.setattr(store, "_step_legal", racing)


def test_append_refuses_a_broken_log_and_a_taken_sequence(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root = _store(tmp_path)
    run_id = _accept(store_root, repository_root)
    _plant_fork(store_root, repository_root, run_id)
    manifest_bytes, events = store.read_run(run_id=run_id, **_roots(store_root, repository_root))
    # In name order the fork `0002-BLOCKED` precedes `0002-VALIDATED`, so it is the first event
    # at sequence 2: event 3 then cites the wrong bytes, and BLOCKED -> AUTHORIZED is illegal.
    assert chain.verify_chain(manifest_bytes, events) == (
        ("CHAIN_EVENT_DUPLICATED", 2),
        ("CHAIN_EVENT_ALTERED", 2),
        ("CHAIN_TRANSITION_ILLEGAL", 3),
    )
    _refused_and_unchanged(
        store_root,
        repository_root,
        run_id,
        "STORE_LOG_NOT_INTACT",
        lambda: _append(store_root, repository_root, run_id, "CONSUMED"),
    )

    race_store, race_repository = _store(tmp_path)
    race_run = _accept(race_store, race_repository)
    events_directory = _events_directory(race_store, race_run)
    _install_race(monkeypatch, events_directory)
    code = _outcome(lambda: _append(race_store, race_repository, race_run, "CONSUMED"))
    monkeypatch.undo()
    assert code == "STORE_SEQUENCE_TAKEN"
    assert not (events_directory / "0004-CONSUMED.json").exists()
    assert _names(events_directory) == [*ACCEPTED_EVENT_NAMES, "0004-FAILED.json"]
    assert _no_temporary_name(events_directory)


# ---------------------------------------------------------------------------------------------
# Load-bearing append legs (in-memory disarm, rule 11)
# ---------------------------------------------------------------------------------------------


def _drive_store_log_not_intact(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> str:
    store_root, repository_root = _store(tmp_path)
    run_id = _accept(store_root, repository_root)
    _plant_fork(store_root, repository_root, run_id)
    return _outcome(lambda: _append(store_root, repository_root, run_id, "CONSUMED"))


def _drive_store_transition_illegal(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> str:
    store_root, repository_root = _store(tmp_path)
    run_id = _accept(store_root, repository_root)
    return _outcome(
        lambda: _append(store_root, repository_root, run_id, "SEALED", terminal=STAND_IN_TERMINAL)
    )


def _drive_store_sequence_taken(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> str:
    store_root, repository_root = _store(tmp_path)
    run_id = _accept(store_root, repository_root)
    _install_race(monkeypatch, _events_directory(store_root, run_id))
    return _outcome(lambda: _append(store_root, repository_root, run_id, "CONSUMED"))


APPEND_LEGS: Final[tuple] = tuple(
    (code, predicate_name, globals()["_drive_" + code.lower()])
    for code, predicate_name in store._APPEND_CHECKS
)


def _clean(problems: dict) -> bool:
    return all(not found for found in problems.values())


@pytest.mark.parametrize(
    ("code", "predicate_name", "driver"), APPEND_LEGS, ids=[leg[0] for leg in APPEND_LEGS]
)
def test_each_append_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, code: str, predicate_name: str, driver
) -> None:
    assert (code, predicate_name) in store._APPEND_CHECKS
    before = driver(tmp_path, monkeypatch)
    monkeypatch.setattr(store, predicate_name, lambda *_a, **_k: True)
    disarmed = driver(tmp_path, monkeypatch)
    monkeypatch.undo()
    restored = driver(tmp_path, monkeypatch)
    assert before == code, (before, code)
    assert disarmed != code, (disarmed, code)
    assert restored == code, (restored, code)


def test_every_append_code_has_exactly_one_leg(tmp_path: Path) -> None:
    declared = set(store._APPEND_CHECKS)
    problems = leg_problems(APPEND_LEGS, declared)
    assert _clean(problems), problems
    assert len(APPEND_LEGS) == 3
    assert [code for code, _predicate, _driver in APPEND_LEGS] == EXPECTED_APPEND_CODES
    duplicated = leg_problems(APPEND_LEGS + (APPEND_LEGS[0],), declared)
    assert duplicated["duplicated"] == [(APPEND_LEGS[0][0], APPEND_LEGS[0][1])], duplicated
    missing = leg_problems(APPEND_LEGS[1:], declared)
    assert missing["unlegged"] == [(APPEND_LEGS[0][0], APPEND_LEGS[0][1])], missing
    assert not _clean(duplicated)
    assert not _clean(missing)


# ---------------------------------------------------------------------------------------------
# Caller errors (R42-02) and read-back
# ---------------------------------------------------------------------------------------------


def test_caller_errors_raise_before_any_write(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    uppercase = HAYES_COMMIT.upper()
    assert uppercase != HAYES_COMMIT
    for request in (_request(), 42):
        for now in ("2026-02-30T00:00:00Z", "2026-10-17T12:00:00+00:00", "", None):
            with pytest.raises(ValueError, match="SVC_CLOCK_INSTANT_INVALID"):
                _submit(store_root, repository_root, copy.deepcopy(request), now=now)
            assert _listing(store_root) == []
        for ledger in ([], set(), None):
            with pytest.raises(TypeError):
                _submit(store_root, repository_root, copy.deepcopy(request), consumed_ids=ledger)
            assert _listing(store_root) == []
        for commit in (HAYES_COMMIT[:39], uppercase, 42):
            with pytest.raises(ValueError):
                _submit(
                    store_root, repository_root, copy.deepcopy(request), hayes_code_commit=commit
                )
            assert _listing(store_root) == []


def test_read_run_returns_the_manifest_and_events_in_name_order(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    roots = _roots(store_root, repository_root)
    run_id = _accept(store_root, repository_root)
    manifest_bytes, events = store.read_run(run_id=run_id, **roots)
    assert manifest_bytes == (store_root / "runs" / run_id / "manifest.json").read_bytes()
    assert [name for name, _data in events] == ACCEPTED_EVENT_NAMES
    events_directory = _events_directory(store_root, run_id)
    for name, data in events:
        assert data == (events_directory / name).read_bytes()
    (events_directory / ".record-x.tmp").write_bytes(b"not a record\n")
    (events_directory / "notes.txt").write_bytes(b"not a record\n")
    _again, replanted = store.read_run(run_id=run_id, **roots)
    assert replanted == events
    absent = "SVC-" + "a" * 64
    assert absent != run_id
    assert _outcome(lambda: store.read_run(run_id=absent, **roots)) == "STORE_RUN_ABSENT"
    assert _outcome(lambda: _append(store_root, repository_root, absent, "RECEIVED")) == (
        "STORE_RUN_ABSENT"
    )
    assert not (store_root / "runs" / absent).exists()


# ---------------------------------------------------------------------------------------------
# CR42-02 (review ruling Q2): the manifest names its own run directory
# ---------------------------------------------------------------------------------------------

TRANSPLANT_RUN_ID: Final[str] = "SVC-" + "b" * 64
UNBOUND_RUN_ID: Final[str] = "SVC-" + "d" * 64


def _transplant(store_root: Path, run_id: str, other_run_id: str) -> None:
    """Copy `runs/<run_id>/` to `runs/<other_run_id>/` by bytes, as an out-of-band edit would."""
    source = store_root / "runs" / run_id
    destination = store_root / "runs" / other_run_id
    (destination / "events").mkdir(parents=True)
    (destination / "manifest.json").write_bytes((source / "manifest.json").read_bytes())
    for entry in sorted((source / "events").iterdir()):
        (destination / "events" / entry.name).write_bytes(entry.read_bytes())


def test_a_run_copied_under_another_run_id_is_refused(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    roots = _roots(store_root, repository_root)
    run_id = _accept(store_root, repository_root)
    assert TRANSPLANT_RUN_ID != run_id
    _transplant(store_root, run_id, TRANSPLANT_RUN_ID)
    manifest_bytes, events = store.read_run(run_id=run_id, **roots)
    assert chain.verify_chain(manifest_bytes, events) == ()
    assert _outcome(lambda: store.read_run(run_id=TRANSPLANT_RUN_ID, **roots)) == (
        "STORE_LOG_NOT_INTACT"
    )
    _refused_and_unchanged(
        store_root,
        repository_root,
        TRANSPLANT_RUN_ID,
        "STORE_LOG_NOT_INTACT",
        lambda: _append(store_root, repository_root, TRANSPLANT_RUN_ID, "CONSUMED"),
    )
    assert _append(store_root, repository_root, run_id, "CONSUMED") == "0004-CONSUMED.json"


def test_a_manifest_that_binds_nothing_roots_no_chain(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    roots = _roots(store_root, repository_root)
    run_directory = store_root / "runs" / UNBOUND_RUN_ID
    (run_directory / "events").mkdir(parents=True)
    unbound = {"record_kind": "RUN_SERVICE_MANIFEST", "run_id": UNBOUND_RUN_ID, "anything": [1, 2]}
    (run_directory / "manifest.json").write_bytes(chain.record_bytes(unbound))
    assert chain.verify_chain(chain.record_bytes(unbound), ()) == (("CHAIN_MANIFEST_MISMATCH", 1),)
    assert _outcome(lambda: store.read_run(run_id=UNBOUND_RUN_ID, **roots)) == (
        "STORE_LOG_NOT_INTACT"
    )
    _refused_and_unchanged(
        store_root,
        repository_root,
        UNBOUND_RUN_ID,
        "STORE_LOG_NOT_INTACT",
        lambda: _append(store_root, repository_root, UNBOUND_RUN_ID, "RECEIVED"),
    )


def test_the_manifest_run_binding_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root = _store(tmp_path)
    roots = _roots(store_root, repository_root)
    run_id = _accept(store_root, repository_root)
    _transplant(store_root, run_id, TRANSPLANT_RUN_ID)

    def read() -> str:
        return _outcome(lambda: store.read_run(run_id=TRANSPLANT_RUN_ID, **roots) and "READ")

    def append() -> str:
        return _outcome(lambda: _append(store_root, repository_root, TRANSPLANT_RUN_ID, "CONSUMED"))

    before = (read(), append())
    monkeypatch.setattr(store, "_manifest_names_run", lambda *_a, **_k: True)
    disarmed = (read(), append())
    monkeypatch.undo()
    restored = (read(), append())
    assert before == ("STORE_LOG_NOT_INTACT", "STORE_LOG_NOT_INTACT")
    assert disarmed == ("READ", "0004-CONSUMED.json")
    assert restored == ("STORE_LOG_NOT_INTACT", "STORE_LOG_NOT_INTACT")
    # The disarmed append extended run A's history with an event naming B: the verifier sees it.
    manifest_bytes, events = store.read_run(run_id=run_id, **roots)
    transplanted = _events_directory(store_root, TRANSPLANT_RUN_ID)
    mixed = tuple((name, (transplanted / name).read_bytes()) for name in _names(transplanted))
    assert chain.verify_chain(manifest_bytes, mixed) == (("CHAIN_RUN_MISMATCH", 4),)
    assert len(events) == 3


# ---------------------------------------------------------------------------------------------
# WR42-05 (review rulings Q3, Q4): a read failure is a StoreRefusedError, never a raw OSError
# ---------------------------------------------------------------------------------------------


def _refusal_of(call) -> tuple[str, str]:
    """`(code, detail)` of the `StoreRefusedError` that `call` raises; any other outcome fails."""
    with pytest.raises(store.StoreRefusedError) as raised:
        call()
    return raised.value.code, raised.value.detail


def test_an_unreadable_event_entry_refuses_with_store_log_not_intact(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    roots = _roots(store_root, repository_root)
    run_id = _accept(store_root, repository_root)
    events_directory = _events_directory(store_root, run_id)
    (events_directory / "0009-X.json").mkdir()
    before = _names(events_directory)
    read = _refusal_of(lambda: store.read_run(run_id=run_id, **roots))
    append = _refusal_of(lambda: _append(store_root, repository_root, run_id, "CONSUMED"))
    for code, detail in (read, append):
        assert code == "STORE_LOG_NOT_INTACT"
        assert detail.startswith("read: ") and "Error" in detail, detail
        assert str(events_directory) not in detail and "0009" not in detail, detail
    assert _names(events_directory) == before
    assert _no_temporary_name(events_directory)


def test_an_unreadable_manifest_refuses_with_store_log_not_intact(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store_root, repository_root = _store(tmp_path)
    roots = _roots(store_root, repository_root)
    run_id = _accept(store_root, repository_root)
    message = "a private operating-system message"
    original = Path.read_bytes

    def refuse_manifest(self: Path) -> bytes:
        if self.name == "manifest.json":
            raise PermissionError(message)
        return original(self)

    monkeypatch.setattr(Path, "read_bytes", refuse_manifest)
    read = _refusal_of(lambda: store.read_run(run_id=run_id, **roots))
    append = _refusal_of(lambda: _append(store_root, repository_root, run_id, "CONSUMED"))
    monkeypatch.undo()
    assert read == append == ("STORE_LOG_NOT_INTACT", "read: PermissionError")
    assert _names(_events_directory(store_root, run_id)) == ACCEPTED_EVENT_NAMES


# ---------------------------------------------------------------------------------------------
# Schema agreement on disk (B1: reachable files only)
# ---------------------------------------------------------------------------------------------


def _variant_label(subschema: dict) -> str:
    entered = subschema["properties"]["entered_state"]
    if entered.get("const") == "SEALED":
        return "sealed"
    if sorted(entered.get("enum", [])) == ["BLOCKED", "FAILED"]:
        return "reason"
    return "non_final"


def test_the_manifest_and_events_agree_with_their_schemas_on_disk(tmp_path: Path) -> None:
    runs = []
    first = _store(tmp_path)
    run = _accept(*first)
    _append(*first, run, "CONSUMED")
    _append(*first, run, "FAILED", terminal=STAND_IN_TERMINAL, reason=FAILED_REASON)
    runs.append((first, run, "0005-FAILED.json"))
    second = _store(tmp_path)
    run = _accept(*second)
    _append(*second, run, "BLOCKED", terminal=STAND_IN_TERMINAL, reason=BLOCKED_REASON)
    runs.append((second, run, "0004-BLOCKED.json"))
    third = _store(tmp_path)
    run = _accept(*third)
    for entered_state in ("CONSUMED", "ACQUIRING", "EVALUATING"):
        _append(*third, run, entered_state)
    _append(*third, run, "SEALED", terminal=STAND_IN_TERMINAL)
    runs.append((third, run, "0007-SEALED.json"))

    manifest_validator = Draft202012Validator(MANIFEST_SCHEMA)
    event_validator = Draft202012Validator(EVENT_SCHEMA)
    variants = [
        (_variant_label(subschema), Draft202012Validator(subschema))
        for subschema in EVENT_SCHEMA["oneOf"]
    ]
    assert sorted(label for label, _validator in variants) == ["non_final", "reason", "sealed"]
    seen_labels: set[str] = set()
    for (store_root, repository_root), run_id, last_name in runs:
        manifest_bytes, events = store.read_run(
            run_id=run_id, **_roots(store_root, repository_root)
        )
        assert events[-1][0] == last_name
        assert manifest_validator.is_valid(json.loads(manifest_bytes.decode("utf-8")))
        for name, data in events:
            document = json.loads(data.decode("utf-8"))
            assert event_validator.is_valid(document), name
            matched = [label for label, validator in variants if validator.is_valid(document)]
            if name.endswith(("-FAILED.json", "-BLOCKED.json")):
                expected = ["reason"]
            elif name.endswith("-SEALED.json"):
                expected = ["sealed"]
            else:
                expected = ["non_final"]
            assert matched == expected, (name, matched)
            seen_labels.update(matched)
    assert seen_labels == {"non_final", "reason", "sealed"}


RETAINED_SET_SHA256: Final[str] = hashlib.sha256(b"stand-in retained set").hexdigest()


def test_submit_binds_the_retained_set_digest(tmp_path: Path) -> None:
    store_root, repository_root = _store(tmp_path)
    outcome, run_id = _submit(
        store_root, repository_root, _request(), retained_set_sha256=RETAINED_SET_SHA256
    )
    assert outcome == "RUN_OPENED", outcome
    stored = json.loads((store_root / "runs" / run_id / "manifest.json").read_bytes())
    assert stored["retained_set_sha256"] == RETAINED_SET_SHA256
    plain_root, plain_repository = _store(tmp_path)
    outcome, run_id = _submit(plain_root, plain_repository, _request())
    assert outcome == "RUN_OPENED", outcome
    plain = json.loads((plain_root / "runs" / run_id / "manifest.json").read_bytes())
    assert "retained_set_sha256" in plain
    assert plain["retained_set_sha256"] is None
    for bad in (RETAINED_SET_SHA256.upper(), RETAINED_SET_SHA256[:63], 42, ""):
        empty_root, empty_repository = _store(tmp_path)
        with pytest.raises(ValueError):
            _submit(empty_root, empty_repository, _request(), retained_set_sha256=bad)
        assert list(empty_root.rglob("*.json")) == []


# ---------------------------------------------------------------------------------------------
# R2-IN42-02 / D49-04: a non-file at `manifest.json` is not an absent run
# ---------------------------------------------------------------------------------------------


def _plant_manifest_directory(store_root: Path, run_id: str) -> Path:
    """Replace an opened run's `manifest.json` with a directory of the same name."""
    manifest_path = store_root / "runs" / run_id / "manifest.json"
    manifest_path.unlink()
    manifest_path.mkdir()
    return manifest_path


def _manifest_readers(store_root: Path, repository_root: Path, run_id: str) -> dict:
    """The five store functions that read a run's manifest through `_manifest_bytes`."""
    roots = _roots(store_root, repository_root)
    return {
        "append_event": lambda: _append(store_root, repository_root, run_id, "CONSUMED"),
        "read_run": lambda: store.read_run(run_id=run_id, **roots),
        "publish_package": lambda: store.publish_package(b"package", run_id=run_id, **roots),
        "publish_terminal_record": lambda: store.publish_terminal_record(
            b"terminal", run_id=run_id, **roots
        ),
        "read_sealed_files": lambda: store.read_sealed_files(run_id=run_id, **roots),
    }


def _head_manifest_bytes(manifest_path: Path, run_id: str) -> bytes:
    """The pre-D49-04 body of `_manifest_bytes`: any non-file reads as an absent run."""
    try:
        if not manifest_path.is_file():
            raise store.StoreRefusedError("STORE_RUN_ABSENT", detail=run_id)
        return manifest_path.read_bytes()
    except OSError as exc:
        raise store._read_failed("STORE_LOG_NOT_INTACT", exc) from exc


def test_a_non_file_at_manifest_json_is_not_intact(tmp_path: Path) -> None:
    """R2-IN42-02 / D49-04: a directory planted at an opened run's `manifest.json` answers
    `STORE_LOG_NOT_INTACT` from every reader of the manifest, never `STORE_RUN_ABSENT`, so the
    tampering is not hidden as "no run". An absent run still answers `STORE_RUN_ABSENT`, and
    `_write_manifest` over the plant still answers `STORE_RECORD_EXISTS`."""
    store_root, repository_root = _store(tmp_path)
    roots = _roots(store_root, repository_root)
    run_id = _accept(store_root, repository_root)
    manifest_path = _plant_manifest_directory(store_root, run_id)
    before = _listing(store_root)
    found = {
        name: _refusal_of(call)
        for name, call in _manifest_readers(store_root, repository_root, run_id).items()
    }
    assert found == {name: ("STORE_LOG_NOT_INTACT", run_id) for name in found}, found
    assert len(found) == 5
    absent = "SVC-" + "a" * 64
    assert absent != run_id
    found_absent = {
        name: _refusal_of(call)
        for name, call in _manifest_readers(store_root, repository_root, absent).items()
    }
    assert found_absent == {name: ("STORE_RUN_ABSENT", absent) for name in found}, found_absent
    assert _outcome(lambda: store._write_manifest(_manifest(), **roots)) == "STORE_RECORD_EXISTS"
    assert manifest_path.is_dir()
    assert _listing(store_root) == before
    assert _no_temporary_name(store_root)


def test_the_non_file_manifest_check_is_load_bearing(tmp_path: Path) -> None:
    """S9 / D49-04: with `_manifest_bytes` rebound in memory to its pre-D49-04 body, the planted
    directory reads as an absent run again; restored, it is `STORE_LOG_NOT_INTACT`."""
    store_root, repository_root = _store(tmp_path)
    run_id = _accept(store_root, repository_root)
    _plant_manifest_directory(store_root, run_id)
    read = _manifest_readers(store_root, repository_root, run_id)["read_run"]
    assert _refusal_of(read) == ("STORE_LOG_NOT_INTACT", run_id)
    original = store._manifest_bytes
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(store, "_manifest_bytes", _head_manifest_bytes)
        assert _refusal_of(read) == ("STORE_RUN_ABSENT", run_id)
    finally:
        disarm.undo()
    assert store._manifest_bytes is original
    assert _refusal_of(read) == ("STORE_LOG_NOT_INTACT", run_id)
