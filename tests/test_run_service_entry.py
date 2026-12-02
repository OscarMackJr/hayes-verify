"""Phase 43 plan 04, the run-service entry: SC1 stop paths, the single seal, the input checks.

* TERM-01 / SC1 / R43-11: every stop path of the pre-registered matrix is driven through `run`.
  Each post-acceptance stop ends in exactly one sealed terminal record that passes the R43-05
  cross-check `seal_problems`; each pre-run refusal leaves no run directory and either exactly one
  journal entry (exit 32) or no file at all (exits 33 and 35). A second seal is refused, and a path
  that exits without sealing is caught by the checker (the planted negative control).
* TERM-02 / R43-09: a clean run's package equals the committed `docs/demo3/FIXTURE_RUN_PACKAGE.json`
  byte for byte, and its terminal record has the digest built by hand at planning.
* TERM-03 / D43-11 / D43-12: BLOCKED stops at AUTHORIZED and FAILED at EVALUATING, derived from
  the event log; the final event's reason code equals the record's; causes are copied untouched.
* D43-10 / R43-03 / R43-04: each input check is load-bearing (disarmed in memory through the
  `monkeypatch` fixture parameter, then restored); an exception before CONSUMED is not caught and
  spends nothing; an interrupt after CONSUMED is not caught; a store refusal mid-run or while
  sealing is exit 33 with the run left unsealed (T-43-12, accepted).
* D43-17: the envelope has exactly eight keys and carries codes only; the exit table is the ruled
  one.

Every store is a directory under `tmp_path` beside a fake repository of its own holding byte
copies of the five bound demo3 files, so a broken path can never write into the real tree. The
fixture corpus is the committed clean corpus, read only, or a planted copy under `tmp_path`.
Expected codes, file names and digests are spelled out literally.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_entry.py
"""

from __future__ import annotations

import copy
import hashlib
import itertools
import json
import re
import shutil
from pathlib import Path
from typing import Final

import pytest
from demo3_applicability_seam import seam_applicability_records
from demo3_fixture_run_corpus import CLEAN_DIRECTORY, MISMATCH_DIRECTORY
from test_run_service_authorization import NOW, VALID_AUTHORIZATION, VALID_REQUEST
from test_run_service_store import leg_problems

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_request as request_contract
from hayes_verify import run_service_terminal as terminal
from hayes_verify.demo1a_contracts import is_success_shaped

REPO_ROOT = Path(__file__).resolve().parent.parent
PINNED_PATH = REPO_ROOT / "docs" / "run_service" / "PINNED_APPLICABILITY_RECORDS.json"
PACKAGE_GOLDEN_PATH = REPO_ROOT / "docs" / "ems_v2" / "ems_v2_run_service_package_golden.json"
PINNED_RECORDS: Final[dict] = json.loads(PINNED_PATH.read_bytes().decode("utf-8"))
HAYES_COMMIT: Final[str] = hashlib.sha1(b"phase 43 stand-in hayes commit").hexdigest()
BOUND_FILES: Final[tuple[str, ...]] = (
    "PER_CONTROL_DESIGN_RECORD.json",
    "DESIGN_RULING_RECORD.json",
    "CRITERIA_RULING_RECORD.json",
    "FIXTURE_RUN_PACKAGE.schema.json",
    "FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json",
)
TERMINAL_SHA256: Final[str] = "c039470a2ee3cc7d42b9c0a28f7743966f91d30672e9b7fc2aa769304344f259"
TERMINAL_LENGTH: Final[int] = 7649
SEALED_EVENT_NAMES: Final[list[str]] = [
    "0001-RECEIVED.json",
    "0002-VALIDATED.json",
    "0003-AUTHORIZED.json",
    "0004-CONSUMED.json",
    "0005-ACQUIRING.json",
    "0006-EVALUATING.json",
    "0007-SEALED.json",
]
ENVELOPE_KEYS: Final[set[str]] = {
    "journal_entry",
    "package_sha256",
    "reason_code",
    "record_kind",
    "run_id",
    "submission",
    "terminal_record_sha256",
    "terminal_state",
}
_ABSENT: Final[str] = "-"

# The pre-registered SC1 matrix (43-04-PLAN.md): case, submission, terminal_state, reason_code,
# cause_code, stopped_at, exit. `-` marks a field that has no record behind it.
MATRIX: Final[tuple[tuple, ...]] = (
    ("sealed", "RUN_OPENED", "SEALED", None, None, None, 0),
    (
        "blocked_applicability_miscited",
        "RUN_OPENED",
        "BLOCKED",
        "SVC_APPLICABILITY_NOT_BOUND",
        None,
        "AUTHORIZED",
        30,
    ),
    (
        "blocked_applicability_seam_stamped",
        "RUN_OPENED",
        "BLOCKED",
        "SVC_APPLICABILITY_NOT_BOUND",
        None,
        "AUTHORIZED",
        30,
    ),
    (
        "blocked_fixture_unreadable",
        "RUN_OPENED",
        "BLOCKED",
        "SVC_FIXTURE_MANIFEST_UNREADABLE",
        None,
        "AUTHORIZED",
        30,
    ),
    (
        "blocked_corpus_mismatch",
        "RUN_OPENED",
        "BLOCKED",
        "SVC_FIXTURE_CORPUS_MISMATCH",
        None,
        "AUTHORIZED",
        30,
    ),
    (
        "blocked_bound_file_not_pinned",
        "RUN_OPENED",
        "BLOCKED",
        "SVC_BOUND_FILES_NOT_PINNED",
        None,
        "AUTHORIZED",
        30,
    ),
    (
        "blocked_resume_input_changed",
        "RUN_OPENED",
        "BLOCKED",
        "SVC_RESUME_INPUT_CHANGED",
        "HAYES_CODE_COMMIT",
        "AUTHORIZED",
        30,
    ),
    (
        "blocked_resume_authorization_refused",
        "RUN_OPENED",
        "BLOCKED",
        "SVC_RESUME_AUTHORIZATION_REFUSED",
        "SVC_AUTHORIZATION_EXPIRED",
        "AUTHORIZED",
        30,
    ),
    (
        "failed_assembly_manifest_unusable",
        "RUN_OPENED",
        "FAILED",
        "SVC_FIXTURE_ASSEMBLY_REFUSED",
        "FIXTURE_MANIFEST_UNUSABLE",
        "EVALUATING",
        31,
    ),
    (
        "failed_assembly_bound_input_unreadable",
        "RUN_OPENED",
        "FAILED",
        "SVC_FIXTURE_ASSEMBLY_REFUSED",
        "BOUND_INPUT_UNREADABLE",
        "EVALUATING",
        31,
    ),
    (
        "failed_package_publish_refused",
        "RUN_OPENED",
        "FAILED",
        "SVC_PACKAGE_PUBLISH_REFUSED",
        "STORE_RECORD_EXISTS",
        "EVALUATING",
        31,
    ),
    (
        "failed_raised_unexpectedly",
        "RUN_OPENED",
        "FAILED",
        "SVC_RUN_RAISED_UNEXPECTEDLY",
        None,
        "EVALUATING",
        31,
    ),
    (
        "failed_bound_files_changed",
        "RUN_OPENED",
        "FAILED",
        "SVC_BOUND_FILES_CHANGED_DURING_RUN",
        None,
        "EVALUATING",
        31,
    ),
    (
        "failed_run_interrupted",
        "RUN_OPENED",
        "FAILED",
        "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION",
        None,
        "CONSUMED",
        31,
    ),
    (
        "journaled_request_refused",
        "REQUEST_JOURNALED",
        None,
        "SVC_REQUEST_NOT_AN_OBJECT",
        _ABSENT,
        _ABSENT,
        32,
    ),
    ("store_root_absent", None, None, "STORE_ROOT_ABSENT", _ABSENT, _ABSENT, 33),
    (
        "fixture_unreadable_before_run",
        None,
        None,
        "SVC_FIXTURE_MANIFEST_UNREADABLE",
        _ABSENT,
        _ABSENT,
        35,
    ),
    (
        "fixture_manifest_null_before_run",
        None,
        None,
        "SVC_FIXTURE_MANIFEST_UNREADABLE",
        _ABSENT,
        _ABSENT,
        35,
    ),
    (
        "applicability_miscited_before_run",
        None,
        None,
        "SVC_APPLICABILITY_NOT_BOUND",
        _ABSENT,
        _ABSENT,
        34,
    ),
    (
        "applicability_seam_stamped_before_run",
        None,
        None,
        "SVC_APPLICABILITY_NOT_BOUND",
        _ABSENT,
        _ABSENT,
        34,
    ),
)
POST_ACCEPTANCE: Final[tuple[tuple, ...]] = tuple(row for row in MATRIX if row[1] == "RUN_OPENED")
PRE_RUN: Final[tuple[tuple, ...]] = tuple(row for row in MATRIX if row[1] != "RUN_OPENED")
STOPPED: Final[tuple[tuple, ...]] = tuple(row for row in POST_ACCEPTANCE if row[2] != "SEALED")

# The table's post-acceptance stop codes are exactly the terminal module's stop table (D43-12).
assert {row[3] for row in STOPPED} == set(terminal.STATE_OF_CODE)
assert (len(MATRIX), len(POST_ACCEPTANCE), len(PRE_RUN)) == (20, 14, 6)

# R43-16 / R43-20 (CR43-03): the case plants a foreign `package.json` before the real publish, so
# a package lies beside its FAILED record and the cross-check reports it.
SEAL_FINDINGS_OF_CASE: Final[dict[str, tuple[str, ...]]] = {
    "failed_package_publish_refused": ("TERMINAL_PACKAGE_PRESENCE_MISMATCH",)
}

_UNIQUE = itertools.count()


# ---------------------------------------------------------------------------------------------
# Helpers: a store, a fake repository and one driven run
# ---------------------------------------------------------------------------------------------


def _case(tmp_path: Path) -> tuple[Path, Path]:
    """A fresh `(store_root, repository_root)`: an empty `.git/`, `docs/`, `evidence/`,
    `generated/` and `.planning/`, plus byte copies of the five bound demo3 files."""
    case = tmp_path / f"case{next(_UNIQUE)}"
    store_root = case / "store"
    repository_root = case / "repo"
    store_root.mkdir(parents=True)
    (repository_root / "docs" / "demo3").mkdir(parents=True)
    for name in (".git", "evidence", "generated", ".planning"):
        (repository_root / name).mkdir()
    for name in BOUND_FILES:
        shutil.copyfile(
            REPO_ROOT / "docs" / "demo3" / name, repository_root / "docs" / "demo3" / name
        )
    return store_root, repository_root


def _records() -> dict:
    return copy.deepcopy(PINNED_RECORDS)


def _run(store_root: Path, repository_root: Path, **overrides) -> dict:
    arguments = {
        "request": copy.deepcopy(VALID_REQUEST),
        "authorization": copy.deepcopy(VALID_AUTHORIZATION),
        "applicability_records": _records(),
        "fixture_directory": CLEAN_DIRECTORY,
        "consumed_ids": frozenset(),
        "now": NOW,
        "hayes_code_commit": HAYES_COMMIT,
        "store_root": store_root,
        "repository_root": repository_root,
        **overrides,
    }
    request = arguments.pop("request")
    authorization = arguments.pop("authorization")
    return entry.run(request, authorization, **arguments)


def _only_run_id(store_root: Path) -> str:
    [run_directory] = sorted((store_root / "runs").iterdir())
    return run_directory.name


def _sealed_state(store_root: Path, repository_root: Path, run_id: str) -> dict:
    """The manifest, events and both sealed files of a run, through the store's public readers."""
    roots = {"store_root": store_root, "repository_root": repository_root}
    manifest_bytes, events = store.read_run(run_id=run_id, **roots)
    package, terminal_bytes = store.read_sealed_files(run_id=run_id, **roots)
    return {
        "manifest_bytes": manifest_bytes,
        "events": events,
        "package": package,
        "terminal": terminal_bytes,
        "record": None if terminal_bytes is None else json.loads(terminal_bytes),
        "names": [name for name, _data in events],
    }


def _checker(state: dict) -> tuple[str, ...]:
    return terminal.seal_problems(
        manifest_bytes=state["manifest_bytes"],
        events=state["events"],
        terminal_bytes=state["terminal"],
        package_bytes=state["package"],
    )


def _files_under(root: Path) -> list[Path]:
    return sorted(path for path in root.rglob("*") if path.is_file())


def _listing(root: Path) -> list[tuple[str, int]]:
    return [(path.relative_to(root).as_posix(), path.stat().st_size) for path in _files_under(root)]


def _snapshot(*roots: Path) -> list[tuple[str, int, int]]:
    """A sorted `(relative path, size, mtime_ns)` listing of every file under `roots`."""
    rows: list[tuple[str, int, int]] = []
    for root in roots:
        for path in _files_under(root):
            status = path.stat()
            rows.append(
                (path.relative_to(REPO_ROOT).as_posix(), status.st_size, status.st_mtime_ns)
            )
    return sorted(rows)


def _first_call_then(monkeypatch: pytest.MonkeyPatch, later) -> None:
    """Rebind the entry's fixture read: the clean manifest on its first call, then `later()`."""
    calls = itertools.count()

    def read(fixture_directory: object) -> dict:
        if next(calls) == 0:
            return fixture_run.load_fixture(CLEAN_DIRECTORY)
        return later()

    monkeypatch.setattr(entry, "_fixture_manifest", read)


def _raise_os_error() -> dict:
    raise OSError("planted unreadable fixture manifest")


def _mismatch_manifest() -> dict:
    return fixture_run.load_fixture(MISMATCH_DIRECTORY)


def _planted_unusable_corpus(tmp_path: Path) -> Path:
    """A copy of the clean corpus with its first `supplied` entry dropped (R43-02 (iii))."""
    directory = tmp_path / f"unusable{next(_UNIQUE)}"
    directory.mkdir()
    manifest = json.loads((CLEAN_DIRECTORY / "manifest.json").read_bytes().decode("utf-8"))
    manifest["supplied"] = manifest["supplied"][1:]
    (directory / "manifest.json").write_bytes(chain.record_bytes(manifest))
    return directory


def _skip_the_pre_run_applicability_check(monkeypatch: pytest.MonkeyPatch) -> None:
    """Bypass the pre-run applicability copy in memory, so the post-open check is reached
    (R43-17, R43-19). The caller undoes it."""
    monkeypatch.setattr(
        entry, "_pre_run_applicability_refusal", lambda *_arguments, **_keywords: None
    )


def _drive(case: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> dict:
    """Drive one matrix case on a fresh fake repository and store; nothing is undone here."""
    store_root, repository_root = _case(tmp_path)
    overrides: dict = {}
    if case == "blocked_applicability_miscited":
        _skip_the_pre_run_applicability_check(monkeypatch)
        records = _records()
        first = min(records)
        records[first]["applicability_rule_citations"][0]["ems_commit"] = "1" * 40
        overrides["applicability_records"] = records
    elif case == "blocked_applicability_seam_stamped":
        _skip_the_pre_run_applicability_check(monkeypatch)
        overrides["applicability_records"] = seam_applicability_records(sorted(PINNED_RECORDS))
    elif case == "applicability_miscited_before_run":
        records = _records()
        first = min(records)
        records[first]["applicability_rule_citations"][0]["ems_commit"] = "1" * 40
        overrides["applicability_records"] = records
    elif case == "applicability_seam_stamped_before_run":
        overrides["applicability_records"] = seam_applicability_records(sorted(PINNED_RECORDS))
    elif case == "blocked_fixture_unreadable":
        _first_call_then(monkeypatch, _raise_os_error)
    elif case == "blocked_corpus_mismatch":
        _first_call_then(monkeypatch, _mismatch_manifest)
    elif case == "blocked_bound_file_not_pinned":
        criteria = repository_root / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"
        criteria.write_bytes(criteria.read_bytes() + b"\n")
    elif case == "failed_assembly_manifest_unusable":
        overrides["fixture_directory"] = _planted_unusable_corpus(tmp_path)
    elif case == "failed_assembly_bound_input_unreadable":
        monkeypatch.setattr(entry, "_bound_files_pinned", lambda *_arguments: True)
        (repository_root / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json").unlink()
    elif case == "failed_package_publish_refused":
        original = store.publish_package

        def publish(data: bytes, *, run_id: str, store_root: Path, repository_root: Path) -> str:
            planted = store_root / "runs" / run_id / "package.json"
            planted.write_bytes(b"planted package bytes\n")
            return original(
                data, run_id=run_id, store_root=store_root, repository_root=repository_root
            )

        monkeypatch.setattr(store, "publish_package", publish)
    elif case == "failed_raised_unexpectedly":

        def raising(**_arguments: object) -> dict:
            raise KeyError("planted uncoded error")

        monkeypatch.setattr(fixture_run, "build_document", raising)
    elif case == "failed_bound_files_changed":
        original_build = fixture_run.build_document

        def changing(**arguments: object) -> dict:
            demo3 = Path(arguments["repository_root"]) / "docs" / "demo3"
            criteria = demo3 / "CRITERIA_RULING_RECORD.json"
            criteria.write_bytes(criteria.read_bytes() + b"\n")
            return original_build(**arguments)

        monkeypatch.setattr(fixture_run, "build_document", changing)
    elif case == "journaled_request_refused":
        overrides["request"] = 42
    elif case == "store_root_absent":
        store_root = store_root.parent / "absent"
    elif case == "fixture_unreadable_before_run":
        empty = tmp_path / f"empty{next(_UNIQUE)}"
        empty.mkdir()
        overrides["fixture_directory"] = empty
    elif case == "fixture_manifest_null_before_run":
        null_manifest = tmp_path / f"null_manifest{next(_UNIQUE)}"
        null_manifest.mkdir()
        (null_manifest / "manifest.json").write_bytes(b"null\n")
        overrides["fixture_directory"] = null_manifest
    elif case == "failed_run_interrupted":
        # D44-13: a run opened and given its own ledger record, then never sealed; the driven
        # call is the next invocation of the same request.
        roots = {"store_root": store_root, "repository_root": repository_root}
        _submission, run_id = store.submit_request(
            copy.deepcopy(VALID_REQUEST),
            copy.deepcopy(VALID_AUTHORIZATION),
            consumed_ids=frozenset(),
            now=NOW,
            hayes_code_commit=HAYES_COMMIT,
            fixture_corpus_sha256=fixture_run.fixture_corpus_sha256(
                fixture_run.load_fixture(CLEAN_DIRECTORY)
            ),
            **roots,
        )
        manifest_bytes, _events = store.read_run(run_id=run_id, **roots)
        authorization_id = VALID_REQUEST["run_authorization_id"]
        ledger_record = chain.consumption_record_for(
            authorization_id=authorization_id,
            run_id=run_id,
            manifest_sha256=hashlib.sha256(manifest_bytes).hexdigest(),
            consumed_at_utc=NOW,
        )
        store.publish_consumption(
            chain.record_bytes(ledger_record), authorization_id=authorization_id, **roots
        )
    elif case == "blocked_resume_input_changed":
        # D44-09, D44-10: a run opened and never consumed; the driven call is its resume with
        # another Hayes commit, which is no identity member, so the probe finds the run.
        store.submit_request(
            copy.deepcopy(VALID_REQUEST),
            copy.deepcopy(VALID_AUTHORIZATION),
            consumed_ids=frozenset(),
            now=NOW,
            hayes_code_commit=HAYES_COMMIT,
            fixture_corpus_sha256=fixture_run.fixture_corpus_sha256(
                fixture_run.load_fixture(CLEAN_DIRECTORY)
            ),
            store_root=store_root,
            repository_root=repository_root,
        )
        overrides["hayes_code_commit"] = hashlib.sha1(b"phase 44 other hayes commit").hexdigest()
    elif case == "blocked_resume_authorization_refused":
        # D44-11, R44-04: the same unconsumed run, resumed after its authorization window.
        store.submit_request(
            copy.deepcopy(VALID_REQUEST),
            copy.deepcopy(VALID_AUTHORIZATION),
            consumed_ids=frozenset(),
            now=NOW,
            hayes_code_commit=HAYES_COMMIT,
            fixture_corpus_sha256=fixture_run.fixture_corpus_sha256(
                fixture_run.load_fixture(CLEAN_DIRECTORY)
            ),
            store_root=store_root,
            repository_root=repository_root,
        )
        overrides["now"] = "2026-11-02T00:00:00Z"
    else:
        assert case == "sealed", case
    envelope = _run(store_root, repository_root, **overrides)
    return {"envelope": envelope, "store_root": store_root, "repository_root": repository_root}


def _drive_all(rows: tuple, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> list[tuple]:
    """Each row with its driven result; every rebinding is undone after its own case."""
    results = []
    for row in rows:
        result = _drive(row[0], tmp_path, monkeypatch)
        monkeypatch.undo()
        if row[1] == "RUN_OPENED":
            run_id = result["envelope"]["run_id"]
            result["state"] = _sealed_state(result["store_root"], result["repository_root"], run_id)
        results.append((row, result))
    return results


# ---------------------------------------------------------------------------------------------
# A clean run
# ---------------------------------------------------------------------------------------------


def test_a_clean_run_is_sealed_with_21_evaluated_rows(tmp_path: Path) -> None:
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root)
    assert set(envelope) == ENVELOPE_KEYS
    assert envelope["record_kind"] == "RUN_SERVICE_RESULT_ENVELOPE"
    assert envelope["terminal_state"] == "SEALED"
    assert entry.exit_code_of(envelope) == 0
    run_directory = store_root / "runs" / envelope["run_id"]
    package = (run_directory / "package.json").read_bytes()
    terminal_bytes = (run_directory / "terminal.json").read_bytes()
    assert package == PACKAGE_GOLDEN_PATH.read_bytes()
    assert hashlib.sha256(terminal_bytes).hexdigest() == TERMINAL_SHA256
    assert len(terminal_bytes) == TERMINAL_LENGTH
    assert envelope["package_sha256"] == hashlib.sha256(package).hexdigest()
    assert envelope["terminal_record_sha256"] == TERMINAL_SHA256
    state = _sealed_state(store_root, repository_root, envelope["run_id"])
    assert state["names"] == SEALED_EVENT_NAMES
    rows = state["record"]["control_accounting"]
    assert len(rows) == 21
    # R64-02 (N01): with the 2.0.3 records every control reaches its evaluator; the outcome
    # multiset below was measured from the clean run.
    counts: dict[tuple, int] = {}
    for row in rows:
        condition = row["unresolved_condition"]
        code = None if condition is None else condition["condition_code"]
        key = (row["accounting_state"], row["outcome"], code)
        counts[key] = counts.get(key, 0) + 1
    assert counts == {
        ("EVALUATED", "HUMAN_REVIEW_REQUIRED", "PRESENCE_OBSERVED_HUMAN_REVIEW"): 6,
        ("EVALUATED", "PASS", None): 10,
        ("EVALUATED", "UNSUPPORTED", "CTRL_033_UNSUPPORTED_BY_DESIGN_RULED"): 1,
        ("EVALUATED", "UNSUPPORTED", "EMS_ISSUED_RECORD_ONLY"): 1,
        ("EVALUATED", "UNSUPPORTED", "OWNER_ISSUED_RECORD_ONLY"): 2,
        ("EVALUATED", "UNSUPPORTED", "SHAPE_UNKNOWN"): 1,
    }, counts
    assert _checker(state) == ()


# ---------------------------------------------------------------------------------------------
# SC1: every stop path, the sealing control, the second seal
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("row", MATRIX, ids=[row[0] for row in MATRIX])
def test_every_stop_path_seals_exactly_once(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, row: tuple
) -> None:
    case, submission, terminal_state, reason_code, cause_code, stopped_at, exit_code = row
    result = _drive(case, tmp_path, monkeypatch)
    monkeypatch.undo()
    envelope = result["envelope"]
    store_root = result["store_root"]
    assert set(envelope) == ENVELOPE_KEYS
    assert envelope["submission"] == submission
    assert envelope["terminal_state"] == terminal_state
    assert envelope["reason_code"] == reason_code
    assert entry.exit_code_of(envelope) == exit_code
    if submission == "RUN_OPENED":
        terminals = [path for path in _files_under(store_root) if path.name == "terminal.json"]
        assert len(terminals) == 1, terminals
        assert len(list((store_root / "runs").iterdir())) == 1
        state = _sealed_state(store_root, result["repository_root"], envelope["run_id"])
        assert _checker(state) == SEAL_FINDINGS_OF_CASE.get(case, ())
        record = state["record"]
        assert record["terminal_state"] == terminal_state
        assert record["reason_code"] == reason_code
        assert record["cause_code"] == cause_code
        assert record["stopped_at"] == stopped_at
        assert envelope["terminal_record_sha256"] == hashlib.sha256(state["terminal"]).hexdigest()
        return
    assert not (store_root / "runs").exists() or not list((store_root / "runs").iterdir())
    if exit_code == 32:
        entries = store.read_journal(
            store_root=store_root, repository_root=result["repository_root"]
        )
        assert [name for name, _data in entries] == ["000001-SVC_REQUEST_NOT_AN_OBJECT.json"]
        assert envelope["journal_entry"] == "000001-SVC_REQUEST_NOT_AN_OBJECT.json"
        assert _files_under(store_root) == [store_root / "journal" / entries[0][0]]
    else:
        assert not store_root.exists() or _files_under(store_root) == []


def test_the_sealing_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    def no_seal(**arguments: object) -> dict:
        return {
            "journal_entry": None,
            "package_sha256": None,
            "reason_code": None,
            "record_kind": "RUN_SERVICE_RESULT_ENVELOPE",
            "run_id": arguments["run_id"],
            "submission": "RUN_OPENED",
            "terminal_record_sha256": None,
            "terminal_state": "SEALED",
        }

    monkeypatch.setattr(entry, "_seal", no_seal)
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root)
    assert envelope["terminal_state"] == "SEALED"
    assert not [path for path in _files_under(store_root) if path.name == "terminal.json"]
    state = _sealed_state(store_root, repository_root, envelope["run_id"])
    assert state["names"][-1] == "0006-EVALUATING.json"
    assert _checker(state) == ("TERMINAL_RUN_UNSEALED",)
    monkeypatch.undo()
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root)
    state = _sealed_state(store_root, repository_root, envelope["run_id"])
    assert _checker(state) == ()
    assert state["names"] == SEALED_EVENT_NAMES


def test_a_sealed_builder_refusal_leaves_no_package_beside_a_failed_record(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R43-16 (CR43-03, P6): the SEALED record is built before the package is published."""
    original = terminal.terminal_record_for

    def refusing(**arguments: object) -> dict:
        if arguments["terminal_state"] == "SEALED":
            raise ValueError("planted SEALED builder refusal")
        return original(**arguments)

    def failed_state() -> dict:
        store_root, repository_root = _case(tmp_path)
        envelope = _run(store_root, repository_root)
        assert envelope["terminal_state"] == "FAILED"
        assert envelope["reason_code"] == "SVC_RUN_RAISED_UNEXPECTEDLY"
        assert entry.exit_code_of(envelope) == 31
        state = _sealed_state(store_root, repository_root, envelope["run_id"])
        assert state["names"][-1] == "0007-FAILED.json"
        return state

    monkeypatch.setattr(terminal, "terminal_record_for", refusing)
    state = failed_state()
    assert state["package"] is None
    assert _checker(state) == ()
    monkeypatch.setattr(entry, "_sealed_record_for", lambda **_arguments: None)
    # D48-03 half 1: the SEALED builder refusal now escapes `run()`, never sealed RAISED.
    store_root, repository_root = _case(tmp_path)
    with pytest.raises(ValueError):
        _run(store_root, repository_root)
    names = {path.name: path for path in _files_under(store_root)}
    assert names["package.json"].read_bytes() == PACKAGE_GOLDEN_PATH.read_bytes()
    assert "terminal.json" not in names
    events = sorted(name for name in names if name[:4].isdigit() and name[4] == "-")
    assert events[-1] == "0006-EVALUATING.json", events
    monkeypatch.undo()
    monkeypatch.setattr(terminal, "terminal_record_for", refusing)
    state = failed_state()
    assert state["package"] is None
    assert _checker(state) == ()
    monkeypatch.undo()


# D48-03 half 1 (CR43-07, R48-04 Design B): each coded `_run_opened` seal, by its
# `(terminal_state, reason_code)`.
CODED_SEAL_TARGETS: Final[dict[str, tuple[str, str | None]]] = {
    "assembly_changed": ("FAILED", "SVC_BOUND_FILES_CHANGED_DURING_RUN"),
    "assembly_refused": ("FAILED", "SVC_FIXTURE_ASSEMBLY_REFUSED"),
    "bound_changed": ("FAILED", "SVC_BOUND_FILES_CHANGED_DURING_RUN"),
    "package_refused": ("FAILED", "SVC_PACKAGE_PUBLISH_REFUSED"),
    "sealed": ("SEALED", None),
}


def _coded_seal_condition(seal: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> dict:
    """The condition that reaches `seal`, as the crash matrix's fresh-failed faults set it up;
    returns the run's overrides. The caller undoes the rebinding."""
    original_build = fixture_run.build_document

    def criteria(arguments: dict) -> Path:
        return Path(arguments["repository_root"]) / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"

    if seal == "assembly_changed":

        def building_over_a_changed_tree(**arguments: object) -> object:
            criteria(arguments).write_bytes(b"{}")
            return original_build(**arguments)

        monkeypatch.setattr(fixture_run, "build_document", building_over_a_changed_tree)
    elif seal == "assembly_refused":
        return {"fixture_directory": _planted_unusable_corpus(tmp_path)}
    elif seal == "bound_changed":

        def building_then_changed(**arguments: object) -> object:
            criteria(arguments).write_bytes(criteria(arguments).read_bytes() + b"\n")
            return original_build(**arguments)

        monkeypatch.setattr(fixture_run, "build_document", building_then_changed)
    elif seal == "package_refused":

        def refusing(*_arguments: object, **_keywords: object) -> str:
            raise store.StoreRefusedError("STORE_WRITE_FAILED")

        monkeypatch.setattr(store, "publish_package", refusing)
    return {}


@pytest.mark.parametrize("seal", tuple(CODED_SEAL_TARGETS))
def test_a_failure_in_each_coded_seal_is_never_recoded_raised(
    seal: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """HSEAL-03 half 1: a failure planted in a coded seal, before it writes, escapes `run()`;
    no seal carries SVC_RUN_RAISED_UNEXPECTEDLY and no terminal record is written."""
    store_root, repository_root = _case(tmp_path)
    overrides = _coded_seal_condition(seal, monkeypatch, tmp_path)
    target = CODED_SEAL_TARGETS[seal]
    original = entry._seal
    calls: list[tuple] = []

    def sealing(**keywords: object) -> dict:
        key = (keywords["terminal_state"], keywords["reason_code"])
        calls.append(key)
        if key == target:
            raise KeyError("planted seal failure")
        return original(**keywords)

    monkeypatch.setattr(entry, "_seal", sealing)
    with pytest.raises(KeyError):
        _run(store_root, repository_root, **overrides)
    monkeypatch.undo()
    assert calls.count(target) == 1, calls
    assert all(reason != "SVC_RUN_RAISED_UNEXPECTEDLY" for _state, reason in calls), calls
    names = [path.name for path in _files_under(store_root)]
    assert "terminal.json" not in names, names
    events = sorted(name for name in names if name[:4].isdigit() and name[4] == "-")
    assert events[-1] == "0006-EVALUATING.json", events
    assert ("package.json" in names) == (seal == "sealed"), names


def test_a_second_seal_is_refused(tmp_path: Path) -> None:
    store_root, repository_root = _case(tmp_path)
    roots = {"store_root": store_root, "repository_root": repository_root}
    envelope = _run(store_root, repository_root)
    run_id = envelope["run_id"]
    state = _sealed_state(store_root, repository_root, run_id)
    before = _listing(store_root)
    for data in (state["terminal"], state["terminal"] + b" "):
        with pytest.raises(store.StoreRefusedError) as refused:
            store.publish_terminal_record(data, run_id=run_id, **roots)
        assert refused.value.code == "STORE_RECORD_EXISTS"
    for entered_state, reason in (("SEALED", None), ("FAILED", "SVC_RUN_RAISED_UNEXPECTEDLY")):
        with pytest.raises(store.StoreRefusedError) as refused:
            store.append_event(
                run_id=run_id,
                entered_state=entered_state,
                entered_at_utc=NOW,
                terminal_record_sha256=TERMINAL_SHA256,
                reason_code=reason,
                **roots,
            )
        assert refused.value.code == "STORE_TRANSITION_ILLEGAL"
    with pytest.raises(store.StoreRefusedError) as refused:
        entry._seal(
            run_id=run_id,
            manifest=chain.manifest_document(state["manifest_bytes"]),
            manifest_bytes=state["manifest_bytes"],
            terminal_state="SEALED",
            reason_code=None,
            cause_code=None,
            package=json.loads(state["package"]),
            now=NOW,
            **roots,
        )
    assert refused.value.code == "STORE_RECORD_EXISTS"
    again = _run(store_root, repository_root)
    assert again["submission"] == "RUN_EXISTS", again
    assert again["terminal_state"] == "SEALED", again
    assert again["run_id"] == run_id, again
    assert again["terminal_record_sha256"] == TERMINAL_SHA256, again
    assert entry.exit_code_of(again) == 0
    assert _listing(store_root) == before
    assert _sealed_state(store_root, repository_root, run_id)["terminal"] == state["terminal"]


def test_stopped_at_is_derived_from_the_event_log(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    for row, result in _drive_all(STOPPED, tmp_path, monkeypatch):
        state = result["state"]
        record = state["record"]
        assert record["stopped_at"] == chain.current_state(state["events"][:-1]), row[0]
        assert record["stopped_at"] == row[5], row[0]
        final_event = json.loads(state["events"][-1][1])
        assert final_event["reason_code"] == record["reason_code"] == row[3], row[0]
        assert final_event["entered_state"] == row[2], row[0]


# ---------------------------------------------------------------------------------------------
# D43-10: one load-bearing leg per input check
# ---------------------------------------------------------------------------------------------


def _leg_outcome(envelope: dict, store_root: Path) -> tuple:
    names = sorted(path.name for path in (store_root / "runs").glob("*/events/*.json"))
    return envelope["reason_code"], "0004-CONSUMED.json" in names


def _drive_svc_applicability_not_bound(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple:
    result = _drive("blocked_applicability_miscited", tmp_path, monkeypatch)
    return _leg_outcome(result["envelope"], result["store_root"])


def _drive_svc_fixture_manifest_unreadable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> tuple:
    result = _drive("blocked_fixture_unreadable", tmp_path, monkeypatch)
    return _leg_outcome(result["envelope"], result["store_root"])


def _drive_svc_fixture_corpus_mismatch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple:
    result = _drive("blocked_corpus_mismatch", tmp_path, monkeypatch)
    return _leg_outcome(result["envelope"], result["store_root"])


INPUT_LEGS: Final[tuple] = (
    ("SVC_APPLICABILITY_NOT_BOUND", "_applicability_bound", _drive_svc_applicability_not_bound),
    (
        "SVC_FIXTURE_MANIFEST_UNREADABLE",
        "_fixture_readable",
        _drive_svc_fixture_manifest_unreadable,
    ),
    ("SVC_FIXTURE_CORPUS_MISMATCH", "_corpus_matches", _drive_svc_fixture_corpus_mismatch),
)
# What follows when each check alone is disarmed: the next check refuses, or the run seals.
LEG_FOLLOW_ONS: Final[dict[str, tuple]] = {
    "SVC_APPLICABILITY_NOT_BOUND": (None, True),
    "SVC_FIXTURE_MANIFEST_UNREADABLE": ("SVC_FIXTURE_CORPUS_MISMATCH", False),
    "SVC_FIXTURE_CORPUS_MISMATCH": (None, True),
}


def test_every_input_check_has_exactly_one_leg(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    declared = set(entry._INPUT_CHECKS)
    problems = leg_problems(INPUT_LEGS, declared)
    assert all(not found for found in problems.values()), problems
    assert [code for code, _predicate, _driver in INPUT_LEGS] == [
        code for code, _predicate in entry._INPUT_CHECKS
    ]
    for code, predicate_name, driver in INPUT_LEGS:
        before = driver(tmp_path, monkeypatch)
        monkeypatch.undo()
        monkeypatch.setattr(entry, predicate_name, lambda *_arguments: True)
        follow_on = driver(tmp_path, monkeypatch)
        monkeypatch.undo()
        restored = driver(tmp_path, monkeypatch)
        monkeypatch.undo()
        assert before == (code, False), (code, before)
        assert follow_on == LEG_FOLLOW_ONS[code], (code, follow_on)
        assert follow_on != before, code
        assert restored == (code, False), (code, restored)
    duplicated = leg_problems(INPUT_LEGS + (INPUT_LEGS[0],), declared)
    assert duplicated["duplicated"] == [(INPUT_LEGS[0][0], INPUT_LEGS[0][1])], duplicated
    missing = leg_problems(INPUT_LEGS[1:], declared)
    assert missing["unlegged"] == [(INPUT_LEGS[0][0], INPUT_LEGS[0][1])], missing


# ---------------------------------------------------------------------------------------------
# R43-18 (CR43-02): the five bound files read from the repository root are pinned
# ---------------------------------------------------------------------------------------------

# Pre-registered at planning (43-13-PLAN.md): the package the review's probe A2 (one
# criterion removed before demo3 reads the criteria ruling, restored after) seals when the
# R43-25 bindings check is disarmed.
A2_PACKAGE_SHA256: Final[str] = "6318554de26887c10ba8b97338d5acbb9eade6776507658c13d371d52526491e"

# Pre-registered at planning (43-09-PLAN.md): the package a criteria ruling with one appended
# newline seals when the pin check is disarmed (the CR43-02 defect).
DISARMED_PACKAGE_SHA256: Final[str] = (
    "afa44cfd114bd161f56cc3e4259b6f0c39d92734e7d2c24064154ced74ea9c98"
)


def test_a_substituted_bound_file_blocks_the_run_before_consumption(tmp_path: Path) -> None:
    plants = [(name, "appended") for name in BOUND_FILES]
    plants.append(("CRITERIA_RULING_RECORD.json", "deleted"))
    assert len(plants) == 6
    for name, plant in plants:
        store_root, repository_root = _case(tmp_path)
        copied = repository_root / "docs" / "demo3" / name
        if plant == "appended":
            copied.write_bytes(copied.read_bytes() + b"\n")
        else:
            copied.unlink()
        envelope = _run(store_root, repository_root)
        assert envelope["terminal_state"] == "BLOCKED", (name, plant, envelope)
        assert envelope["reason_code"] == "SVC_BOUND_FILES_NOT_PINNED", (name, plant, envelope)
        assert entry.exit_code_of(envelope) == 30, (name, plant)
        state = _sealed_state(store_root, repository_root, envelope["run_id"])
        assert state["record"]["stopped_at"] == "AUTHORIZED", (name, plant)
        assert state["record"]["cause_code"] is None, (name, plant)
        assert state["names"][-1] == "0004-BLOCKED.json", (name, plant, state["names"])
        assert "0004-CONSUMED.json" not in state["names"], (name, plant)
        assert state["package"] is None, (name, plant)
        assert _checker(state) == (), (name, plant)


def _drive_svc_bound_files_not_pinned(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, seen: list | None = None
) -> tuple:
    result = _drive("blocked_bound_file_not_pinned", tmp_path, monkeypatch)
    if seen is not None:
        seen.append(result["envelope"])
    return _leg_outcome(result["envelope"], result["store_root"])


RUN_BOUND_FILE_LEGS: Final[tuple] = (
    ("SVC_BOUND_FILES_NOT_PINNED", "_bound_files_pinned", _drive_svc_bound_files_not_pinned),
)


def test_the_run_bound_file_check_has_one_load_bearing_leg(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    declared = set(entry._RUN_BOUND_FILE_CHECKS)
    problems = leg_problems(RUN_BOUND_FILE_LEGS, declared)
    assert all(not found for found in problems.values()), problems
    assert [code for code, _predicate, _driver in RUN_BOUND_FILE_LEGS] == [
        code for code, _predicate in entry._RUN_BOUND_FILE_CHECKS
    ]
    [(code, predicate_name, driver)] = RUN_BOUND_FILE_LEGS
    before = driver(tmp_path, monkeypatch)
    monkeypatch.undo()
    disarmed: list = []
    monkeypatch.setattr(entry, predicate_name, lambda *_arguments: True)
    monkeypatch.setattr(entry, "_document_bindings_pinned", lambda *_arguments: True)
    follow_on = driver(tmp_path, monkeypatch, disarmed)
    monkeypatch.undo()
    restored = driver(tmp_path, monkeypatch)
    monkeypatch.undo()
    assert before == ("SVC_BOUND_FILES_NOT_PINNED", False), before
    assert follow_on == (None, True), follow_on
    assert disarmed[0]["terminal_state"] == "SEALED", disarmed
    assert disarmed[0]["package_sha256"] == DISARMED_PACKAGE_SHA256, disarmed
    assert restored == before, restored
    missing = leg_problems((), declared)
    assert missing["unlegged"] == [(code, predicate_name)], missing


def test_the_bound_file_recheck_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R43-22 and R43-24 (GC43-WR-01): a bound file changed inside `build_document` seals FAILED
    SVC_BOUND_FILES_CHANGED_DURING_RUN at EVALUATING, with a null cause and no package. With the
    recheck disarmed in memory, the review's probe PF reappears: SEALED with the CR43-02 package."""
    original = fixture_run.build_document

    def changing(name: str, data_of):
        def build(**arguments: object) -> dict:
            path = Path(arguments["repository_root"]) / "docs" / "demo3" / name
            path.write_bytes(data_of(path.read_bytes()))
            return original(**arguments)

        return build

    def appended(data: bytes) -> bytes:
        return data + b"\n"

    variants = [(name, appended) for name in BOUND_FILES]
    variants.append(("FIXTURE_RUN_PACKAGE.schema.json", lambda _data: b"{}"))
    variants.append(("FIXTURE_RUN_PACKAGE.schema.json", lambda _data: b"{}\n"))
    variants.append(("FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json", lambda _data: b"{}"))
    assert len(variants) == 8

    def changed_run(name: str, data_of) -> tuple[dict, dict]:
        store_root, repository_root = _case(tmp_path)
        monkeypatch.setattr(fixture_run, "build_document", changing(name, data_of))
        envelope = _run(store_root, repository_root)
        monkeypatch.undo()
        return envelope, _sealed_state(store_root, repository_root, envelope["run_id"])

    def assert_failed(envelope: dict, state: dict, name: str) -> None:
        assert envelope["terminal_state"] == "FAILED", (name, envelope)
        assert envelope["reason_code"] == "SVC_BOUND_FILES_CHANGED_DURING_RUN", (name, envelope)
        assert entry.exit_code_of(envelope) == 31, name
        assert state["record"]["cause_code"] is None, name
        assert state["record"]["stopped_at"] == "EVALUATING", name
        assert state["names"][-1] == "0007-FAILED.json", (name, state["names"])
        assert "0004-CONSUMED.json" in state["names"], (name, state["names"])
        assert state["package"] is None, name
        assert _checker(state) == (), name

    # Leg 1: each of the eight changes made inside the build is FAILED, with no package.
    for name, data_of in variants:
        envelope, state = changed_run(name, data_of)
        assert_failed(envelope, state, name)
    # Leg 2: disarmed in memory, the criteria change seals SEALED with the defect package (PF).
    # Leg 2 disarms both checks, so it proves the pair is load-bearing; the recheck in isolation
    # is carried by leg 1's schema variants, which the bindings cannot see (GC43C-IN-03).
    store_root, repository_root = _case(tmp_path)
    monkeypatch.setattr(entry, "_bound_files_unchanged", lambda *_arguments: True)
    monkeypatch.setattr(entry, "_document_bindings_pinned", lambda *_arguments: True)
    monkeypatch.setattr(
        fixture_run, "build_document", changing("CRITERIA_RULING_RECORD.json", appended)
    )
    disarmed = _run(store_root, repository_root)
    monkeypatch.undo()
    assert disarmed["terminal_state"] == "SEALED", disarmed
    assert entry.exit_code_of(disarmed) == 0
    assert disarmed["package_sha256"] == DISARMED_PACKAGE_SHA256, disarmed
    # Leg 3: restored, the criteria change is FAILED again.
    envelope, state = changed_run("CRITERIA_RULING_RECORD.json", appended)
    assert_failed(envelope, state, "CRITERIA_RULING_RECORD.json")
    # Leg 4: a pinned tree does not fire the recheck; the clean run is the terminal golden.
    store_root, repository_root = _case(tmp_path)
    clean = _run(store_root, repository_root)
    assert clean["terminal_state"] == "SEALED", clean
    assert clean["terminal_record_sha256"] == TERMINAL_SHA256


def test_the_document_bindings_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R43-25 (GC43B-WR-01): a bound record changed before demo3 reads it and restored before the
    post-build recheck seals FAILED SVC_BOUND_FILES_CHANGED_DURING_RUN, because the document's own
    bindings carry the digest of the bytes demo3 read. With the bindings check disarmed in memory,
    the review's probes A and A2 reappear (SEALED, exit 0). A schema swapped and restored the same
    way is not in the bindings and seals the clean package (ruled residual, R43-25)."""
    original = fixture_run._read_bound_inputs

    def restoring(name: str, data_of):
        def read(repository_root: object) -> dict:
            path = Path(repository_root) / "docs" / "demo3" / name
            pinned = path.read_bytes()
            path.write_bytes(data_of(pinned))
            try:
                return original(repository_root)
            finally:
                path.write_bytes(pinned)

        return read

    def appended(data: bytes) -> bytes:
        return data + b"\n"

    def one_criterion_removed(data: bytes) -> bytes:
        record = json.loads(data)
        record["criteria"].pop(min(record["criteria"]))
        return json.dumps(record, indent=2).encode("utf-8")

    variants = [(name, appended) for name in BOUND_FILES[:3]]
    variants.append(("CRITERIA_RULING_RECORD.json", one_criterion_removed))
    assert len(variants) == 4

    def restored_run(name: str, data_of, *, disarmed: bool) -> tuple[dict, dict, Path]:
        store_root, repository_root = _case(tmp_path)
        if disarmed:
            monkeypatch.setattr(entry, "_document_bindings_pinned", lambda *_arguments: True)
        monkeypatch.setattr(fixture_run, "_read_bound_inputs", restoring(name, data_of))
        envelope = _run(store_root, repository_root)
        monkeypatch.undo()
        state = _sealed_state(store_root, repository_root, envelope["run_id"])
        return envelope, state, repository_root

    def assert_failed(envelope: dict, state: dict, repository_root: Path, name: str) -> None:
        assert envelope["terminal_state"] == "FAILED", (name, envelope)
        assert envelope["reason_code"] == "SVC_BOUND_FILES_CHANGED_DURING_RUN", (name, envelope)
        assert entry.exit_code_of(envelope) == 31, name
        assert state["record"]["cause_code"] is None, name
        assert state["record"]["stopped_at"] == "EVALUATING", name
        assert state["names"][-1] == "0007-FAILED.json", (name, state["names"])
        assert state["package"] is None, name
        assert _checker(state) == (), name
        # The tree is pinned again, so the recheck alone passes: the bindings check fired.
        assert entry._bound_files_pinned(repository_root), name

    # Leg 1: each restored change is FAILED with no package.
    for name, data_of in variants:
        envelope, state, repository_root = restored_run(name, data_of, disarmed=False)
        assert_failed(envelope, state, repository_root, name)
    # Leg 2: disarmed in memory, probes A and A2 seal SEALED, exit 0.
    sealed = []
    for name, data_of in variants[2:]:
        envelope, state, _repository_root = restored_run(name, data_of, disarmed=True)
        assert envelope["terminal_state"] == "SEALED", (name, envelope)
        assert entry.exit_code_of(envelope) == 0, name
        sealed.append(envelope["package_sha256"])
    assert sealed == [DISARMED_PACKAGE_SHA256, A2_PACKAGE_SHA256], sealed
    # Leg 3: restored, probe A is FAILED again.
    envelope, state, repository_root = restored_run(
        "CRITERIA_RULING_RECORD.json", appended, disarmed=False
    )
    assert_failed(envelope, state, repository_root, "CRITERIA_RULING_RECORD.json")
    # Leg 4: the package schema as `{}` only while demo3 validates the document (probe B) is not
    # in the bindings; the run seals the clean package (the residual R43-25 leaves to replay).
    store_root, repository_root = _case(tmp_path)
    schema = repository_root / "docs" / "demo3" / "FIXTURE_RUN_PACKAGE.schema.json"
    schema_bytes = schema.read_bytes()
    original_valid = fixture_run._document_valid

    def valid_while_emptied(document: dict, root: Path) -> bool:
        schema.write_bytes(b"{}")
        try:
            return original_valid(document, root)
        finally:
            schema.write_bytes(schema_bytes)

    monkeypatch.setattr(fixture_run, "_document_valid", valid_while_emptied)
    envelope = _run(store_root, repository_root)
    monkeypatch.undo()
    assert envelope["terminal_state"] == "SEALED", envelope
    golden = hashlib.sha256(PACKAGE_GOLDEN_PATH.read_bytes()).hexdigest()
    assert envelope["package_sha256"] == golden
    # Leg 5: the predicate over the committed package golden and planted shapes.
    package = json.loads(PACKAGE_GOLDEN_PATH.read_bytes())
    assert entry._document_bindings_pinned(package) is True
    for key in ("design_record", "design_ruling_record", "criteria_record"):
        planted = copy.deepcopy(package)
        planted["bindings"][key]["sha256"] = "0" * 64
        assert entry._document_bindings_pinned(planted) is False, key
        planted["bindings"].pop(key)
        assert entry._document_bindings_pinned(planted) is False, key
        # GC43C-IN-01 (D49-08 C-01): a non-dict binding and a non-str sha256 are each refused.
        planted = copy.deepcopy(package)
        planted["bindings"][key] = "x"
        assert entry._document_bindings_pinned(planted) is False, key
        planted = copy.deepcopy(package)
        planted["bindings"][key]["sha256"] = 0
        assert entry._document_bindings_pinned(planted) is False, key
    for shape in (None, [], {}, {"bindings": None}, {"bindings": []}):
        assert entry._document_bindings_pinned(shape) is False, shape
    # GC43C-IN-01 (D49-08 C-01): an emptied pin table refuses the committed golden too.
    monkeypatch.setattr(entry, "PINNED_BOUND_FILE_SHA256S", {})
    assert entry._document_bindings_pinned(package) is False
    monkeypatch.undo()
    assert entry._document_bindings_pinned(package) is True


def test_a_fixture_manifest_that_is_not_an_object_is_refused_before_a_run(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def _manifest_directory(tmp_path: Path, data: bytes) -> Path:
        directory = tmp_path / f"manifest{next(_UNIQUE)}"
        directory.mkdir()
        (directory / "manifest.json").write_bytes(data)
        return directory

    for data in (b"null\n", b"[]\n", b"42\n"):
        directory = _manifest_directory(tmp_path, data)
        store_root, repository_root = _case(tmp_path)
        assert entry._acceptance_digest(directory) is None, data
        envelope = _run(store_root, repository_root, fixture_directory=directory)
        assert (envelope["submission"], envelope["run_id"], envelope["terminal_state"]) == (
            None,
            None,
            None,
        ), (data, envelope)
        assert envelope["reason_code"] == "SVC_FIXTURE_MANIFEST_UNREADABLE", (data, envelope)
        assert entry.exit_code_of(envelope) == 35, data
        assert _files_under(store_root) == [], data
    monkeypatch.setattr(entry, "_manifest_is_object", lambda manifest: True)
    directory = _manifest_directory(tmp_path, b"null\n")
    store_root, repository_root = _case(tmp_path)
    disarmed = _run(store_root, repository_root, fixture_directory=directory)
    assert disarmed["terminal_state"] == "BLOCKED", disarmed
    assert disarmed["reason_code"] == "SVC_FIXTURE_MANIFEST_UNREADABLE", disarmed
    assert entry.exit_code_of(disarmed) == 30
    assert len(list((store_root / "runs").iterdir())) == 1
    names = sorted(path.name for path in (store_root / "runs").glob("*/events/*.json"))
    assert names[-1] == "0004-BLOCKED.json", names
    monkeypatch.undo()
    directory = _manifest_directory(tmp_path, b"null\n")
    store_root, repository_root = _case(tmp_path)
    restored = _run(store_root, repository_root, fixture_directory=directory)
    assert restored["reason_code"] == "SVC_FIXTURE_MANIFEST_UNREADABLE", restored
    assert restored["submission"] is None and restored["run_id"] is None, restored
    assert entry.exit_code_of(restored) == 35
    assert _files_under(store_root) == []


def test_the_pre_run_applicability_check_is_load_bearing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R43-17 and R43-19 (CR43-05): unbound records are refused before a run, exit 34, nothing
    written, so a corrected retry with the same authorization seals in the same store. With the
    pre-run copy disarmed in memory, the review's P7 reappears: BLOCKED 30, then the retry is the
    duplicate of the BLOCKED run, exit 30 (D44-17)."""

    def miscited() -> dict:
        records = _records()
        records[min(records)]["applicability_rule_citations"][0]["ems_commit"] = "1" * 40
        return records

    # Leg 1: refused before a run, nothing written.
    store_root, repository_root = _case(tmp_path)
    refused = _run(store_root, repository_root, applicability_records=miscited())
    assert refused["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND", refused
    assert entry.exit_code_of(refused) == 34, refused
    assert (refused["submission"], refused["run_id"], refused["terminal_state"]) == (
        None,
        None,
        None,
    ), refused
    assert _files_under(store_root) == []
    # Leg 2: the corrected retry in the same store seals; the authorization is still usable.
    retried = _run(store_root, repository_root)
    assert retried["terminal_state"] == "SEALED", retried
    assert entry.exit_code_of(retried) == 0
    assert retried["terminal_record_sha256"] == TERMINAL_SHA256
    # Leg 3: disarmed in memory, the mis-cited run opens and BLOCKs, and the retry is now the
    # duplicate of the BLOCKED run, exit 30, writing nothing (P7, D44-17).
    monkeypatch.setattr(
        entry, "_pre_run_applicability_refusal", lambda *_arguments, **_keywords: None
    )
    store_root, repository_root = _case(tmp_path)
    blocked = _run(store_root, repository_root, applicability_records=miscited())
    assert blocked["terminal_state"] == "BLOCKED", blocked
    assert blocked["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND", blocked
    assert entry.exit_code_of(blocked) == 30
    assert len(list((store_root / "runs").iterdir())) == 1
    before_occupied = _listing(store_root)
    occupied = _run(store_root, repository_root)
    assert occupied["submission"] == "RUN_EXISTS", occupied
    assert occupied["terminal_state"] == "BLOCKED", occupied
    assert occupied["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND", occupied
    assert entry.exit_code_of(occupied) == 30
    assert _listing(store_root) == before_occupied
    # Leg 4: restored, the mis-cited run is refused before a run again.
    monkeypatch.undo()
    store_root, repository_root = _case(tmp_path)
    restored = _run(store_root, repository_root, applicability_records=miscited())
    assert restored["reason_code"] == "SVC_APPLICABILITY_NOT_BOUND", restored
    assert restored["run_id"] is None and restored["terminal_state"] is None, restored
    assert entry.exit_code_of(restored) == 34
    assert _files_under(store_root) == []
    # Leg 5: a request the contract refuses is still journaled; the check runs only when accepted.
    store_root, repository_root = _case(tmp_path)
    journaled = _run(store_root, repository_root, request=42, applicability_records=miscited())
    assert journaled["submission"] == "REQUEST_JOURNALED", journaled
    assert journaled["reason_code"] == "SVC_REQUEST_NOT_AN_OBJECT", journaled
    assert entry.exit_code_of(journaled) == 32


# ---------------------------------------------------------------------------------------------
# R43-04 and T-43-12: exceptions and store refusals
# ---------------------------------------------------------------------------------------------


def test_an_exception_before_consumption_is_not_caught(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def raising(*_arguments: object) -> bool:
        raise KeyError("planted error before consumption")

    monkeypatch.setattr(entry, "_applicability_bound", raising)
    _skip_the_pre_run_applicability_check(monkeypatch)
    store_root, repository_root = _case(tmp_path)
    with pytest.raises(KeyError):
        _run(store_root, repository_root)
    monkeypatch.undo()
    state = _sealed_state(store_root, repository_root, _only_run_id(store_root))
    assert state["names"][-1] == "0003-AUTHORIZED.json"
    assert "0004-CONSUMED.json" not in state["names"]
    assert state["terminal"] is None
    assert state["package"] is None


def test_a_base_exception_after_consumption_is_not_caught(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def interrupted(**_arguments: object) -> dict:
        raise KeyboardInterrupt

    monkeypatch.setattr(fixture_run, "build_document", interrupted)
    store_root, repository_root = _case(tmp_path)
    with pytest.raises(KeyboardInterrupt):
        _run(store_root, repository_root)
    monkeypatch.undo()
    state = _sealed_state(store_root, repository_root, _only_run_id(store_root))
    assert state["names"][-1] == "0006-EVALUATING.json"
    assert _checker(state) == ("TERMINAL_RUN_UNSEALED",)


def test_a_store_refusal_mid_run_leaves_the_run_unsealed_with_exit_33(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    original = store.append_event

    def append(**arguments: object) -> str:
        if arguments["entered_state"] == "ACQUIRING":
            raise store.StoreRefusedError("STORE_WRITE_FAILED")
        return original(**arguments)

    monkeypatch.setattr(store, "append_event", append)
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root)
    monkeypatch.undo()
    run_id = _only_run_id(store_root)
    assert envelope["run_id"] == run_id
    assert envelope["terminal_state"] is None
    assert envelope["reason_code"] == "STORE_WRITE_FAILED"
    assert entry.exit_code_of(envelope) == 33
    state = _sealed_state(store_root, repository_root, run_id)
    assert state["names"][-1] == "0004-CONSUMED.json"
    assert _checker(state) == ("TERMINAL_RUN_UNSEALED",)


def test_a_store_refusal_while_sealing_reaches_exit_33(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def raising(**_arguments: object) -> dict:
        raise KeyError("planted uncoded error")

    def refuse_terminal(*_arguments: object, **_keywords: object) -> str:
        raise store.StoreRefusedError("STORE_WRITE_FAILED")

    legs = (
        ({}, "0006-EVALUATING.json"),
        (
            {"applicability_records": seam_applicability_records(sorted(PINNED_RECORDS))},
            "0003-AUTHORIZED.json",
        ),
    )
    for overrides, last_event in legs:
        monkeypatch.setattr(fixture_run, "build_document", raising)
        monkeypatch.setattr(store, "publish_terminal_record", refuse_terminal)
        _skip_the_pre_run_applicability_check(monkeypatch)
        store_root, repository_root = _case(tmp_path)
        envelope = _run(store_root, repository_root, **overrides)
        monkeypatch.undo()
        run_id = _only_run_id(store_root)
        assert set(envelope) == ENVELOPE_KEYS
        assert envelope["run_id"] == run_id
        assert envelope["terminal_state"] is None
        assert envelope["reason_code"] == "STORE_WRITE_FAILED"
        assert entry.exit_code_of(envelope) == 33
        state = _sealed_state(store_root, repository_root, run_id)
        assert state["names"][-1] == last_event
        assert _checker(state) == ("TERMINAL_RUN_UNSEALED",)
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root)
    assert envelope["terminal_state"] == "SEALED"
    assert _checker(_sealed_state(store_root, repository_root, envelope["run_id"])) == ()


# ---------------------------------------------------------------------------------------------
# D43-12 and D43-17: causes, envelope and exits
# ---------------------------------------------------------------------------------------------


def test_the_causes_are_copied_untouched(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    allowed = (
        set(fixture_run.ASSEMBLY_REFUSAL_CODES)
        | set(store.WRITE_REFUSAL_CODES)
        | {"STORE_ROOT_IS_A_LINK"}
    )
    for row, result in _drive_all(STOPPED, tmp_path, monkeypatch):
        cause = result["state"]["record"]["cause_code"]
        assert cause == row[4], row[0]
        if row[2] == "BLOCKED" and row[3] not in (
            "SVC_RESUME_INPUT_CHANGED",
            "SVC_RESUME_AUTHORIZATION_REFUSED",
        ):
            assert cause is None, row[0]
        elif row[2] == "BLOCKED":
            assert cause is not None, row[0]
            assert re.fullmatch("[A-Z][A-Z0-9_]{2,63}", cause) is not None, row[0]
        else:
            assert cause is None or cause in allowed, row[0]


def test_the_envelope_carries_codes_only(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    for row, result in _drive_all(MATRIX, tmp_path, monkeypatch):
        envelope = result["envelope"]
        assert set(envelope) == ENVELOPE_KEYS, row[0]
        assert len(envelope) == 8, row[0]
        for value in envelope.values():
            if value is None:
                continue
            assert type(value) is str, (row[0], value)
            assert "/" not in value and "\\" not in value, (row[0], value)
            assert str(tmp_path) not in value, (row[0], value)
        assert envelope["submission"] in ("RUN_OPENED", "REQUEST_JOURNALED", None), row[0]


def test_the_exit_code_table_is_the_ruled_one() -> None:
    def synthetic(**fields: object) -> dict:
        return {key: fields.get(key) for key in sorted(ENVELOPE_KEYS)}

    cases = (
        (synthetic(terminal_state="SEALED", submission="RUN_OPENED"), 0),
        (synthetic(terminal_state="BLOCKED", reason_code="SVC_APPLICABILITY_NOT_BOUND"), 30),
        (synthetic(terminal_state="FAILED", reason_code="SVC_RUN_RAISED_UNEXPECTEDLY"), 31),
        (synthetic(submission="REQUEST_JOURNALED", reason_code="SVC_REQUEST_NOT_AN_OBJECT"), 32),
        (synthetic(reason_code="STORE_ROOT_ABSENT"), 33),
        (synthetic(reason_code="SVC_APPLICABILITY_FILE_NOT_BOUND"), 34),
        (synthetic(reason_code="SVC_BOUND_FILE_DIGEST_MISMATCH"), 34),
        (synthetic(reason_code="SVC_APPLICABILITY_NOT_BOUND"), 34),
        (synthetic(reason_code="SVC_ARGUMENTS_REFUSED"), 35),
        (synthetic(reason_code="SVC_COMMAND_RAISED_UNEXPECTEDLY"), 36),
    )
    assert [entry.exit_code_of(envelope) for envelope, _exit in cases] == [
        exit_code for _envelope, exit_code in cases
    ]
    assert [
        entry.EXIT_RUN_SEALED,
        entry.EXIT_RUN_BLOCKED,
        entry.EXIT_RUN_FAILED,
        entry.EXIT_REQUEST_JOURNALED,
        entry.EXIT_STORE_REFUSED,
        entry.EXIT_APPLICABILITY_FILE_REFUSED,
        entry.EXIT_ARGUMENTS_REFUSED,
        entry.EXIT_COMMAND_RAISED,
    ] == [0, 30, 31, 32, 33, 34, 35, 36]
    with pytest.raises(ValueError):
        entry.exit_code_of(synthetic(reason_code="SVC_NOT_A_KNOWN_CODE"))
    entry_codes = {
        "SVC_APPLICABILITY_FILE_UNREADABLE": entry.SVC_APPLICABILITY_FILE_UNREADABLE,
        "SVC_APPLICABILITY_FILE_DIGEST_MISMATCH": entry.SVC_APPLICABILITY_FILE_DIGEST_MISMATCH,
        "SVC_APPLICABILITY_FILE_NOT_BOUND": entry.SVC_APPLICABILITY_FILE_NOT_BOUND,
        "SVC_ARGUMENTS_REFUSED": entry.SVC_ARGUMENTS_REFUSED,
        "SVC_BOUND_FILE_DIGEST_MISMATCH": entry.SVC_BOUND_FILE_DIGEST_MISMATCH,
        "SVC_COMMAND_RAISED_UNEXPECTEDLY": entry.SVC_COMMAND_RAISED_UNEXPECTEDLY,
    }
    for name, value in entry_codes.items():
        assert value == name
        assert not is_success_shaped(value), value
    others = (
        set(terminal.STATE_OF_CODE)
        | set(request_contract.REFUSAL_CODES)
        | set(chain.JOURNAL_REASON_CODES)
    )
    assert set(entry_codes).isdisjoint(others)
    assert entry.APPLICABILITY_FILE_CODES == (
        "SVC_APPLICABILITY_FILE_UNREADABLE",
        "SVC_APPLICABILITY_FILE_DIGEST_MISMATCH",
        "SVC_APPLICABILITY_FILE_NOT_BOUND",
    )
    assert entry.BOUND_FILE_CODES == ("SVC_BOUND_FILE_DIGEST_MISMATCH",)


def test_the_entry_writes_nothing_into_the_real_tree(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    watched = (REPO_ROOT / "docs", REPO_ROOT / "tests" / "demo3_run_fixtures")
    before = _snapshot(*watched)
    assert before
    sealed = _drive("sealed", tmp_path, monkeypatch)
    failed = _drive("failed_raised_unexpectedly", tmp_path, monkeypatch)
    monkeypatch.undo()
    assert sealed["envelope"]["terminal_state"] == "SEALED"
    assert failed["envelope"]["terminal_state"] == "FAILED"
    assert _snapshot(*watched) == before
