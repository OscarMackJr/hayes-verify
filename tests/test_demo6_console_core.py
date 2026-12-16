"""Phase 88 plan 03: the console core's review, approval, start and listing.

* D88-08, D88-13: a review records its corpus and mints a fresh authorization id.
* D88-10, D88-12: the approval needs an approver, is stored as given and is written once.
* D88-04, D88-06: a start reaches `run_service_entry.main` with exactly fourteen tokens, under a
  single-flight lock; a start that finds the lock held is refused, never queued.
* D88-07: every stage turns an exception into the C7 form.
* D88-09, D88-11: a spent id and a late start are refused.
* D88-03: each of the six sandbox files is needed by `main`.
* D88-15: listing reads every run directory through `store.read_run`.
* RCBND-02: the sandbox is never the repository, and the real repository's refusal still fires.

Every workspace sits under `tempfile.TemporaryDirectory()`, outside the repository. A real `main`
runs only with console-minted ids in such a sandbox; any path that could reach `main` otherwise
replaces it with a recording stub that executes nothing.

Reproduction (never a bare interpreter name, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo6_console_core.py
"""

from __future__ import annotations

import json
import re
import sys
import tempfile
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Final

import pytest
from test_run_service_authorization import TARGET, TARGET_COMMIT

from hayes_verify import demo6_console as console
from hayes_verify import demo6_console_records as records
from hayes_verify import run_service_entry as entry
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request_contract
from hayes_verify import run_service_store as store

REPO_ROOT = Path(__file__).resolve().parents[1]

FLAGS: Final[tuple[str, ...]] = (
    "--request",
    "--authorization",
    "--fixture-dir",
    "--store-root",
    "--repository-root",
    "--now",
    "--hayes-commit",
)
APPROVER: Final[str] = "Ada Lovelace"
ZERO_RUN_ID: Final[str] = "SVC-" + "0" * 64
FIXED_MOMENT: Final[datetime] = datetime(2026, 12, 16, 10, 15, 0, tzinfo=UTC)
FIXED_HEX: Final[str] = "0A1B2C3D"
LEAK: Final[str] = "C:\\leak\\secret-value 42"


# ---------------------------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------------------------


def _workspace(base: str) -> console.Workspace:
    """A new console workspace under the outside temporary directory `base`."""
    result = console.open_workspace(str(Path(base) / "ws"))
    assert result.code == records.CONSOLE_OK
    return result.value


def _approved(ws: console.Workspace, corpus: str = "clean") -> dict:
    """A created and approved review; its record is returned."""
    created = console.create_review(
        ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus=corpus
    )
    assert created.code == records.CONSOLE_OK
    review = created.value
    approved = console.approve_review(ws, review["review_id"], approver=APPROVER)
    assert approved.code == records.CONSOLE_OK
    return review


def _review_files(ws: console.Workspace) -> list[str]:
    return sorted(child.name for child in ws.reviews.iterdir())


class _StubMain:
    """A recording stand-in for `entry.main`: it records the argv, writes one canned envelope
    line and returns 0. It executes nothing."""

    def __init__(self) -> None:
        self.calls: list[list[str]] = []

    def __call__(self, argv):
        self.calls.append(list(argv))
        sys.stdout.write(json.dumps({key: None for key in entry.ENVELOPE_KEYS}) + "\n")
        return 0


def _spy_run(real_run, calls: list[dict]):
    """A call-through spy for `entry.run` that records the keyword arguments."""

    def spy(request, authorization, **keywords):
        calls.append(keywords)
        return real_run(request, authorization, **keywords)

    return spy


def _raise_leak(*_arguments, **_keywords):
    raise OSError(LEAK)


def _flag_values(argv: list[str]) -> dict[str, str]:
    return dict(zip(argv[0::2], argv[1::2], strict=True))


def _sealed(result: records.ConsoleResult) -> bool:
    return (
        result.code == records.CONSOLE_RUN_ANSWERED
        and result.value["exit_code"] == 0
        and result.value["envelope"]["terminal_state"] == lifecycle.SEALED
    )


# ---------------------------------------------------------------------------------------------
# D88-08, D88-13: review creation
# ---------------------------------------------------------------------------------------------


def test_create_review_records_the_corpus_choice_and_mints_fresh_ids(monkeypatch):
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        reviews = []
        for corpus in ("clean", "mismatch"):
            result = console.create_review(
                ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus=corpus
            )
            assert result.code == records.CONSOLE_OK
            review = result.value
            assert set(review) == records.REVIEW_FIELDS
            assert review["corpus"] == corpus
            assert re.fullmatch(records.REVIEW_ID_PATTERN, review["review_id"])
            assert re.fullmatch(records.CONSOLE_ID_PATTERN, review["authorization_id"])
            assert review["review_id"][len(records.REVIEW_ID_PREFIX) :] == (
                review["authorization_id"][len(records.CONSOLE_ID_PREFIX) :]
            )
            path = ws.reviews / review["review_id"] / console.REVIEW_FILE_NAME
            assert path.read_bytes() == records.record_bytes(review)
            reviews.append(review)
        assert reviews[0]["review_id"] != reviews[1]["review_id"]
        assert reviews[0]["authorization_id"] != reviews[1]["authorization_id"]

        monkeypatch.setattr(console, "_utc_now", lambda: FIXED_MOMENT)
        monkeypatch.setattr(console, "_mint_hex", lambda: FIXED_HEX)
        fixed = console.create_review(
            ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus="clean"
        )
        assert fixed.code == records.CONSOLE_OK
        assert fixed.value["review_id"] == "REVIEW-20261216T101500-0A1B2C3D"
        assert fixed.value["authorization_id"] == "RSA-CONSOLE-20261216T101500-0A1B2C3D"


def test_an_unknown_corpus_is_refused():
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        for corpus in ("Clean", "../clean", "", "fixtures"):
            result = console.create_review(
                ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus=corpus
            )
            assert result.code == records.CONSOLE_CORPUS_UNKNOWN
            assert result.value is None
        assert _review_files(ws) == []


def test_a_review_with_a_bad_target_or_commit_is_refused():
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        for target, commit in ((TARGET + ".git", TARGET_COMMIT), (TARGET, TARGET_COMMIT[:39])):
            result = console.create_review(
                ws, target_repository=target, commit_sha=commit, corpus="clean"
            )
            assert result.code == records.CONSOLE_REVIEW_INVALID
            assert result.value is None
        assert _review_files(ws) == []


# ---------------------------------------------------------------------------------------------
# D88-10, D88-12: the approval
# ---------------------------------------------------------------------------------------------


def test_approval_is_write_once_and_requires_an_approver():
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        created = console.create_review(
            ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus="clean"
        )
        assert created.code == records.CONSOLE_OK
        review_id = created.value["review_id"]
        approval_path = ws.reviews / review_id / console.APPROVAL_FILE_NAME
        for approver in ("", "   "):
            result = console.approve_review(ws, review_id, approver=approver)
            assert result.code == records.CONSOLE_APPROVER_MISSING
            assert not approval_path.exists()

        given = "  Ada <b>Lovelace</b> &amp; co  "
        result = console.approve_review(ws, review_id, approver=given)
        assert result.code == records.CONSOLE_OK
        assert result.value["approver"] == given
        assert result.value["review_id"] == review_id
        assert result.value["authorization_id"] == created.value["authorization_id"]
        written = approval_path.read_bytes()
        assert written == records.record_bytes(result.value)
        assert json.loads(written)["approver"] == given

        again = console.approve_review(ws, review_id, approver=APPROVER)
        assert again.code == records.CONSOLE_APPROVAL_EXISTS
        assert approval_path.read_bytes() == written

        for unknown in ("../x", "REVIEW-20261216T101500-0A1B2C3E", 5):
            result = console.approve_review(ws, unknown, approver=APPROVER)
            assert result.code == records.CONSOLE_REVIEW_UNKNOWN


# ---------------------------------------------------------------------------------------------
# D88-04, D88-06, D88-12: the start
# ---------------------------------------------------------------------------------------------


def test_start_without_approval_is_refused(monkeypatch):
    stub = _StubMain()
    monkeypatch.setattr(entry, "main", stub)
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        created = console.create_review(
            ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus="clean"
        )
        assert created.code == records.CONSOLE_OK
        review_id = created.value["review_id"]
        result = console.start_run(ws, review_id)
        assert result.code == records.CONSOLE_APPROVAL_MISSING
        assert stub.calls == []
        assert not (ws.reviews / review_id / console.REQUEST_FILE_NAME).exists()


def test_start_uses_main_with_fourteen_tokens(monkeypatch):
    stub = _StubMain()
    monkeypatch.setattr(entry, "main", stub)
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review = _approved(ws)
        result = console.start_run(ws, review["review_id"])
        assert result.code == records.CONSOLE_RUN_ANSWERED
        assert result.value == {
            "exit_code": 0,
            "envelope": {key: None for key in entry.ENVELOPE_KEYS},
        }
        assert len(stub.calls) == 1
        argv = stub.calls[0]
        assert len(argv) == 14
        assert tuple(argv[0::2]) == FLAGS
        assert "--retained-set" not in argv
        values = _flag_values(argv)
        for flag in ("--request", "--authorization", "--fixture-dir", "--store-root"):
            assert Path(values[flag]).is_absolute()
        assert Path(values["--repository-root"]).is_absolute()
        assert Path(values["--fixture-dir"]) == REPO_ROOT / "tests" / "demo3_run_fixtures" / "clean"
        assert Path(values["--store-root"]) == ws.store
        assert Path(values["--repository-root"]) == ws.sandbox
        assert values["--hayes-commit"] == console.read_commit(REPO_ROOT / ".git")
        assert re.fullmatch(request_contract.UTC_INSTANT_PATTERN, values["--now"])
        review_directory = ws.reviews / review["review_id"]
        approval = json.loads((review_directory / console.APPROVAL_FILE_NAME).read_bytes())
        assert Path(values["--request"]) == review_directory / console.REQUEST_FILE_NAME
        assert json.loads(Path(values["--request"]).read_bytes()) == records.build_request(review)
        assert json.loads(Path(values["--authorization"]).read_bytes()) == (
            records.build_authorization(review, approval)
        )


def test_start_is_busy_while_the_lock_is_held(monkeypatch):
    stub = _StubMain()
    monkeypatch.setattr(entry, "main", stub)
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review = _approved(ws)
        console._START_LOCK.acquire()
        try:
            result = console.start_run(ws, review["review_id"])
            assert result.code == records.CONSOLE_BUSY
            assert stub.calls == []
        finally:
            console._START_LOCK.release()
        after = console.start_run(ws, "REVIEW-20261216T101500-0A1B2C3E")
        assert after.code == records.CONSOLE_REVIEW_UNKNOWN
        assert stub.calls == []


# ---------------------------------------------------------------------------------------------
# D88-07: the C7 form at every stage
# ---------------------------------------------------------------------------------------------


def _assert_c7(result: records.ConsoleResult, stage: str) -> None:
    assert result.code == records.CONSOLE_STAGE_ERROR
    assert result.detail == "error " + stage + ": OSError"
    assert result.value is None
    for fragment in ("leak", "secret", "42"):
        assert fragment not in result.detail


def test_every_stage_returns_the_c7_form(monkeypatch):
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)

        monkeypatch.setattr(console, "build_sandbox", _raise_leak)
        _assert_c7(console.open_workspace(str(Path(base) / "other")), "workspace")
        monkeypatch.undo()

        monkeypatch.setattr(console, "_mint_hex", _raise_leak)
        _assert_c7(
            console.create_review(
                ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus="clean"
            ),
            "review",
        )
        monkeypatch.undo()

        created = console.create_review(
            ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus="clean"
        )
        assert created.code == records.CONSOLE_OK
        monkeypatch.setattr(console, "_utc_now", _raise_leak)
        _assert_c7(
            console.approve_review(ws, created.value["review_id"], approver=APPROVER), "approval"
        )
        monkeypatch.undo()

        review = _approved(ws)
        monkeypatch.setattr(entry, "main", _raise_leak)
        _assert_c7(console.start_run(ws, review["review_id"]), "start")
        assert console._START_LOCK.locked() is False
        monkeypatch.undo()

        (ws.store / store.RUNS_DIRECTORY_NAME / ZERO_RUN_ID).mkdir(parents=True)
        monkeypatch.setattr(store, "read_run", _raise_leak)
        _assert_c7(console.list_runs(ws), "listing")
        monkeypatch.undo()


# ---------------------------------------------------------------------------------------------
# D88-13, D88-11, D88-03: real fixture runs in an outside sandbox
# ---------------------------------------------------------------------------------------------


def test_corpus_choice_clean_and_mismatch_both_seal():
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        for corpus in ("clean", "mismatch"):
            review = _approved(ws, corpus)
            result = console.start_run(ws, review["review_id"])
            assert result.code == records.CONSOLE_RUN_ANSWERED
            assert result.value["exit_code"] == 0
            assert result.value["envelope"]["terminal_state"] == lifecycle.SEALED


def test_a_late_start_is_refused_by_the_service_window(monkeypatch):
    opened = datetime(2026, 12, 16, 10, 0, 0, tzinfo=UTC)
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        monkeypatch.setattr(console, "_utc_now", lambda: opened)
        review = _approved(ws)
        monkeypatch.setattr(console, "_utc_now", lambda: opened + timedelta(hours=1))
        result = console.start_run(ws, review["review_id"])
        assert result.code == records.CONSOLE_RUN_ANSWERED
        reason = result.value["envelope"]["reason_code"]
        assert reason == request_contract.SVC_AUTHORIZATION_EXPIRED
        assert store.v67_close_marker_exists(repository_root=ws.sandbox) is False
        assert store.v67_consumption_record_exists(repository_root=ws.sandbox) is False


def test_each_sandbox_file_is_needed_by_main():
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review = _approved(ws)
        for relative in console.SANDBOX_FILES:
            path = ws.sandbox.joinpath(*relative.split("/"))
            saved = path.read_bytes()
            try:
                path.unlink()
                result = console.start_run(ws, review["review_id"])
                assert result.code == records.CONSOLE_RUN_ANSWERED
                assert result.value["exit_code"] == 34
                reason = result.value["envelope"]["reason_code"]
                if relative == entry.PINNED_APPLICABILITY_RELATIVE_PATH:
                    assert reason == entry.SVC_APPLICABILITY_FILE_UNREADABLE
                else:
                    assert reason.startswith("SVC_BOUND_FILE_")
            finally:
                path.write_bytes(saved)
        assert _sealed(console.start_run(ws, review["review_id"]))


# ---------------------------------------------------------------------------------------------
# D88-15: listing
# ---------------------------------------------------------------------------------------------


def test_list_runs_reads_through_store_read_run(monkeypatch):
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        empty = console.list_runs(ws)
        assert empty.code == records.CONSOLE_OK
        assert empty.value == ()

        review = _approved(ws)
        started = console.start_run(ws, review["review_id"])
        assert _sealed(started)
        run_id = started.value["envelope"]["run_id"]

        counted: list[str] = []
        real_read_run = store.read_run

        def counting_read_run(**keywords):
            counted.append(keywords["run_id"])
            return real_read_run(**keywords)

        monkeypatch.setattr(store, "read_run", counting_read_run)
        one = console.list_runs(ws)
        assert one.code == records.CONSOLE_OK
        assert len(one.value) == 1
        assert one.value[0]["run_id"] == run_id
        assert type(one.value[0]["manifest"]) is dict

        runs = ws.store / store.RUNS_DIRECTORY_NAME
        (runs / ZERO_RUN_ID).mkdir()
        (runs / "not-a-run").mkdir()
        counted.clear()
        three = console.list_runs(ws)
        assert three.code == records.CONSOLE_OK
        rows = three.value
        assert [row["run_id"] for row in rows] == sorted([ZERO_RUN_ID, run_id, "not-a-run"])
        by_id = {row["run_id"]: row for row in rows}
        assert by_id[ZERO_RUN_ID]["refusal"] == store.STORE_RUN_ABSENT
        assert type(by_id["not-a-run"]["refusal"]) is str
        assert "refusal" not in by_id[run_id]
        assert by_id[run_id] == one.value[0]
        assert len(counted) == 3


# ---------------------------------------------------------------------------------------------
# RCBND-02: the sandbox is never the repository
# ---------------------------------------------------------------------------------------------


def test_console_sandbox_root_is_never_the_repository(monkeypatch):
    assert entry._v67_start_refusal(REPO_ROOT) == entry.SVC_AUTHORIZATION_EXPIRED
    assert store.v67_close_marker_exists(repository_root=REPO_ROOT) is True
    calls: list[dict] = []
    monkeypatch.setattr(entry, "run", _spy_run(entry.run, calls))
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review = _approved(ws)
        assert _sealed(console.start_run(ws, review["review_id"]))
        assert len(calls) == 1
        assert Path(calls[0]["repository_root"]) == ws.sandbox
        assert Path(calls[0]["store_root"]) == ws.store
        assert entry.paths_overlap(str(ws.sandbox), str(REPO_ROOT)) is False
        assert store.v67_consumption_record_exists(repository_root=ws.sandbox) is False
        assert store.v67_close_marker_exists(repository_root=ws.sandbox) is False
        assert sorted((ws.sandbox / ".planning").iterdir()) == []


def test_console_sandbox_guard_is_load_bearing(monkeypatch, capsys):
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review = _approved(ws)
        review_id = review["review_id"]
        overlapping = ws._replace(sandbox=REPO_ROOT)
        stub = _StubMain()
        monkeypatch.setattr(entry, "main", stub)

        armed = console.start_run(overlapping, review_id)
        assert armed.code == records.CONSOLE_SANDBOX_REFUSED
        assert stub.calls == []

        monkeypatch.setattr(console, "_sandbox_problem", lambda *_arguments: None)
        with pytest.raises(AssertionError):
            assert console.start_run(overlapping, review_id).code == (
                records.CONSOLE_SANDBOX_REFUSED
            )
        assert len(stub.calls) == 1
        assert _flag_values(stub.calls[0])["--repository-root"] == str(REPO_ROOT)
        with capsys.disabled():
            print("RED sandbox_guard_on_start AssertionError")
        monkeypatch.undo()

        fresh = _StubMain()
        monkeypatch.setattr(entry, "main", fresh)
        again = console.start_run(overlapping, review_id)
        assert again.code == records.CONSOLE_SANDBOX_REFUSED
        assert fresh.calls == []


# ---------------------------------------------------------------------------------------------
# D88-09: a sealed review's id is spent
# ---------------------------------------------------------------------------------------------


def test_a_second_start_of_a_review_is_refused_as_spent(monkeypatch):
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review = _approved(ws)
        assert _sealed(console.start_run(ws, review["review_id"]))
        stub = _StubMain()
        monkeypatch.setattr(entry, "main", stub)
        second = console.start_run(ws, review["review_id"])
        assert second.code == records.CONSOLE_AUTHORIZATION_SPENT
        assert second.detail == records.LEDGERED_DETAIL
        assert stub.calls == []
