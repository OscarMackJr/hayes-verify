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
import os
import re
import sys
import tempfile
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Final

import pytest
from test_run_service_authorization import TARGET, TARGET_COMMIT

from hayes_verify import demo3_fixture_run
from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_report as report
from hayes_verify import demo5_semantics as semantics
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


_LINKS: list[Path] = []


def _make_junction(target: Path, link: Path) -> Path:
    """A junction `link -> target`, registered for `_remove_links` (the workspace file's form)."""
    import _winapi

    try:
        _winapi.CreateJunction(str(target), str(link))
    except OSError as exc:
        pytest.fail(f"could not create a junction {link} -> {target}: {exc!r}")
    _LINKS.append(link)
    return link


def _remove_links() -> None:
    """Remove every registered junction that still exists with `os.rmdir`, never its target."""
    try:
        for link in _LINKS:
            if os.path.lexists(link):
                os.rmdir(link)
    finally:
        _LINKS.clear()


def _tree(root: Path) -> list[tuple[str, bytes]]:
    """Every file under `root`: its relative path and bytes, sorted."""
    found = []
    for directory, _directories, files in os.walk(root):
        for name in files:
            path = Path(directory) / name
            found.append((path.relative_to(root).as_posix(), path.read_bytes()))
    return sorted(found)


class _FailingHandle:
    """Wraps a real handle: `write` raises, `flush` and `close` delegate."""

    def __init__(self, real) -> None:
        self._real = real

    def write(self, _data):
        raise OSError(LEAK)

    def flush(self):
        return self._real.flush()

    def close(self):
        return self._real.close()


class _FailFirstOpen:
    """A stand-in for `_open_exclusive`: the first handle it returns fails its write."""

    def __init__(self, real) -> None:
        self._real = real
        self.calls = 0

    def __call__(self, path):
        self.calls += 1
        handle = self._real(path)
        if self.calls == 1:
            return _FailingHandle(handle)
        return handle


def _fail_first_open(real) -> _FailFirstOpen:
    return _FailFirstOpen(real)


class _TwoLineMain:
    """A recording stand-in for `entry.main` that writes two lines and returns 7."""

    def __init__(self) -> None:
        self.calls: list[list[str]] = []

    def __call__(self, argv):
        self.calls.append(list(argv))
        sys.stdout.write("one\n")
        sys.stdout.write("two\n")
        return 7


def _named_workspace(base: str, name: str) -> console.Workspace:
    result = console.open_workspace(str(Path(base) / name))
    assert result.code == records.CONSOLE_OK
    return result.value


def _foreign_store(base: str) -> tuple[console.Workspace, console.Workspace]:
    """Workspace A, and a hand-built workspace with A's root and B's store."""
    a = _named_workspace(base, "a")
    b = _named_workspace(base, "b")
    return a, console.Workspace(a.root, b.store, a.sandbox, a.reviews)


def _no_layout_problem(*_arguments) -> bool:
    return False


def _no_leg_problem(*_arguments) -> bool:
    return False


def _no_workspace_problem(*_arguments):
    return None


def _create(ws: console.Workspace) -> records.ConsoleResult:
    return console.create_review(
        ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus="clean"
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
    """CR88-WR-04: the layout leg now refuses this hand-built workspace first, so it is held off
    in memory and the sandbox leg stays the one under test."""
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review = _approved(ws)
        review_id = review["review_id"]
        overlapping = ws._replace(sandbox=REPO_ROOT)
        stub = _StubMain()
        monkeypatch.setattr(entry, "main", stub)

        monkeypatch.setattr(console, "_layout_problem", _no_layout_problem)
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
        monkeypatch.setattr(console, "_layout_problem", _no_layout_problem)
        again = console.start_run(overlapping, review_id)
        assert again.code == records.CONSOLE_SANDBOX_REFUSED
        assert fresh.calls == []
        monkeypatch.undo()
        last = _StubMain()
        monkeypatch.setattr(entry, "main", last)
        assert console.start_run(overlapping, review_id).code == (
            records.CONSOLE_WORKSPACE_MARKER_INVALID
        )
        assert last.calls == []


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


# ---------------------------------------------------------------------------------------------
# D89-01: CR88-WR-02, a malformed capture still reports the exit code
# ---------------------------------------------------------------------------------------------


def test_a_malformed_capture_still_reports_the_exit_code(monkeypatch):
    two_lines = _TwoLineMain()
    monkeypatch.setattr(entry, "main", two_lines)
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review = _approved(ws)
        result = console.start_run(ws, review["review_id"])
        assert result.code == records.CONSOLE_ENVELOPE_MALFORMED
        assert result.detail == ""
        assert result.value == {"exit_code": 7, "envelope": None}
        assert len(two_lines.calls) == 1


# ---------------------------------------------------------------------------------------------
# D89-01: CR88-WR-03, the approval and the marker are written once
# ---------------------------------------------------------------------------------------------


def test_a_failed_approval_write_leaves_no_file_and_a_second_approve_succeeds(monkeypatch):
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        created = _create(ws)
        assert created.code == records.CONSOLE_OK
        review_id = created.value["review_id"]
        approval_path = ws.reviews / review_id / console.APPROVAL_FILE_NAME
        failing = _fail_first_open(console._open_exclusive)
        monkeypatch.setattr(console, "_open_exclusive", failing)
        first = console.approve_review(ws, review_id, approver=APPROVER)
        assert first.code == records.CONSOLE_STAGE_ERROR
        assert first.detail == "error approval: OSError"
        assert failing.calls == 1
        assert not approval_path.exists()
        second = console.approve_review(ws, review_id, approver=APPROVER)
        assert second.code == records.CONSOLE_OK
        assert approval_path.read_bytes() == records.record_bytes(second.value)


def test_a_failed_marker_write_leaves_no_marker(monkeypatch):
    with tempfile.TemporaryDirectory() as base:
        path = str(Path(base) / "ws")
        failing = _fail_first_open(console._open_exclusive)
        monkeypatch.setattr(console, "_open_exclusive", failing)
        result = console.open_workspace(path)
        assert result.code == records.CONSOLE_STAGE_ERROR
        assert result.detail == "error workspace: OSError"
        assert not (Path(path) / records.WORKSPACE_MARKER_NAME).exists()
        assert failing.calls == 1
        monkeypatch.undo()
        assert console.open_workspace(path).code == records.CONSOLE_WORKSPACE_FOREIGN


# ---------------------------------------------------------------------------------------------
# D89-01: CR88-WR-04, the workspace guard on every core entry
# ---------------------------------------------------------------------------------------------


def test_reviews_junction_swap_is_refused_by_create_and_approve():
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        created = _create(ws)
        assert created.code == records.CONSOLE_OK
        review_id = created.value["review_id"]
        review_path = ws.reviews / review_id / console.REVIEW_FILE_NAME
        kept = review_path.read_bytes()
        outside = Path(base) / "outside"
        (outside / review_id).mkdir(parents=True)
        (outside / review_id / console.REVIEW_FILE_NAME).write_bytes(kept)
        review_path.unlink()
        os.rmdir(ws.reviews / review_id)
        os.rmdir(ws.reviews)
        try:
            _make_junction(outside, ws.reviews)
            before = _tree(outside)
            refused = _create(ws)
            assert refused.code == records.CONSOLE_SANDBOX_REFUSED
            assert refused.detail == console._LINK_DETAIL
            approved = console.approve_review(ws, review_id, approver=APPROVER)
            assert approved.code == records.CONSOLE_SANDBOX_REFUSED
            assert approved.detail == console._LINK_DETAIL
            after = _tree(outside)
            assert after == before
            assert all(Path(name).name != console.APPROVAL_FILE_NAME for name, _ in after)
        finally:
            _remove_links()


def test_a_foreign_store_workspace_is_refused_by_start_run_and_list_runs(monkeypatch):
    stub = _StubMain()
    monkeypatch.setattr(entry, "main", stub)
    with tempfile.TemporaryDirectory() as base:
        a, hand = _foreign_store(base)
        review_id = _approved(a)["review_id"]
        started = console.start_run(hand, review_id)
        assert started.code == records.CONSOLE_WORKSPACE_MARKER_INVALID
        assert started.detail == console._LAYOUT_DETAIL
        assert stub.calls == []
        assert console.list_runs(hand).code == records.CONSOLE_WORKSPACE_MARKER_INVALID
        assert console.read_review(hand, review_id).code == (
            records.CONSOLE_WORKSPACE_MARKER_INVALID
        )


def test_workspace_guard_is_load_bearing(monkeypatch, capsys):
    with tempfile.TemporaryDirectory() as base:
        a, hand = _foreign_store(base)
        review_id = _approved(a)["review_id"]
        stub = _StubMain()
        monkeypatch.setattr(entry, "main", stub)

        armed = console.start_run(hand, review_id)
        assert armed.code == records.CONSOLE_WORKSPACE_MARKER_INVALID
        assert stub.calls == []

        monkeypatch.setattr(console, "_workspace_problem", _no_workspace_problem)
        with pytest.raises(AssertionError):
            assert console.start_run(hand, review_id).code == (
                records.CONSOLE_WORKSPACE_MARKER_INVALID
            )
        with capsys.disabled():
            print("RED workspace_guard AssertionError")
        monkeypatch.undo()

        fresh = _StubMain()
        monkeypatch.setattr(entry, "main", fresh)
        again = console.start_run(hand, review_id)
        assert again.code == records.CONSOLE_WORKSPACE_MARKER_INVALID
        assert fresh.calls == []


def test_the_workspace_guard_legs_are_load_bearing(monkeypatch, capsys):
    with tempfile.TemporaryDirectory() as base:
        _a, hand = _foreign_store(base)
        armed = _create(hand)
        assert armed.code == records.CONSOLE_WORKSPACE_MARKER_INVALID
        monkeypatch.setattr(console, "_layout_problem", _no_leg_problem)
        with pytest.raises(AssertionError):
            assert _create(hand).code == records.CONSOLE_WORKSPACE_MARKER_INVALID
        with capsys.disabled():
            print("RED workspace_guard_layout AssertionError")
        monkeypatch.undo()

        c = _named_workspace(base, "c")
        (c.root / records.WORKSPACE_MARKER_NAME).write_bytes(b"{}")
        marked = _create(c)
        assert marked.code == records.CONSOLE_WORKSPACE_MARKER_INVALID
        assert marked.detail == console._MARKER_DETAIL
        assert _review_files(c) == []
        monkeypatch.setattr(console, "_marker_problem", _no_leg_problem)
        with pytest.raises(AssertionError):
            assert _create(c).code == records.CONSOLE_WORKSPACE_MARKER_INVALID
        with capsys.disabled():
            print("RED workspace_guard_marker AssertionError")
        monkeypatch.undo()
        assert _create(c).code == records.CONSOLE_WORKSPACE_MARKER_INVALID


# ---------------------------------------------------------------------------------------------
# Agent picks (Q8): the guarded read paths
# ---------------------------------------------------------------------------------------------


def test_read_review_returns_the_review_and_its_approval():
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        created = _create(ws)
        assert created.code == records.CONSOLE_OK
        review = created.value
        review_id = review["review_id"]
        first = console.read_review(ws, review_id)
        assert first.code == records.CONSOLE_OK
        assert first.value == (review, None)
        approved = console.approve_review(ws, review_id, approver=APPROVER)
        assert approved.code == records.CONSOLE_OK
        second = console.read_review(ws, review_id)
        assert second.code == records.CONSOLE_OK
        assert second.value == (review, approved.value)
        absent = console.read_review(ws, "REVIEW-20261216T101500-0A1B2C3E")
        assert absent.code == records.CONSOLE_REVIEW_UNKNOWN
        assert console.read_review(ws, "../x").code == records.CONSOLE_REVIEW_UNKNOWN
        (ws.reviews / review_id / console.APPROVAL_FILE_NAME).write_bytes(b"{}")
        assert console.read_review(ws, review_id).code == records.CONSOLE_APPROVAL_INVALID


def test_pinned_package_kind_reads_the_sandbox_copy():
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        kind = console.pinned_package_kind(ws)
        assert kind.code == records.CONSOLE_OK
        assert kind.value == demo3_fixture_run.PACKAGE_KIND
        copy = ws.sandbox.joinpath(*entry.PINNED_APPLICABILITY_RELATIVE_PATH.split("/"))
        copy.write_bytes(b"{}")
        altered = console.pinned_package_kind(ws)
        assert altered.code == records.CONSOLE_OK
        assert altered.value is None


def test_the_type_leg_refuses_a_non_workspace_and_a_subclass(monkeypatch, capsys):
    """CR89-WR-06 (D89-01): the type leg of the workspace guard is load-bearing."""
    with tempfile.TemporaryDirectory() as base:
        ws = _named_workspace(base, "a")
        subclass = type("W", (console.Workspace,), {})(*ws)
        for bad in (None, tuple(ws), subclass):
            for refused in (_create(bad), console.list_runs(bad)):
                assert refused.code == records.CONSOLE_WORKSPACE_MARKER_INVALID, bad
                assert refused.detail == console._NOT_A_WORKSPACE_DETAIL, bad

        monkeypatch.setattr(console, "_workspace_type_problem", lambda workspace: False)
        with pytest.raises(AssertionError):
            assert _create(subclass).code == records.CONSOLE_WORKSPACE_MARKER_INVALID
        with capsys.disabled():
            print("RED type_leg AssertionError")
        monkeypatch.undo()

        again = _create(subclass)
        assert again.code == records.CONSOLE_WORKSPACE_MARKER_INVALID
        assert again.detail == console._NOT_A_WORKSPACE_DETAIL


def test_pinned_package_kind_refuses_a_foreign_store_workspace(monkeypatch, capsys):
    """CR89-WR-06: the guard call in `pinned_package_kind` is load-bearing."""
    with tempfile.TemporaryDirectory() as base:
        a, hand = _foreign_store(base)
        assert console.pinned_package_kind(hand).code == records.CONSOLE_WORKSPACE_MARKER_INVALID
        assert console.pinned_package_kind(a).code == records.CONSOLE_OK

        monkeypatch.setattr(console, "_workspace_problem", _no_workspace_problem)
        with pytest.raises(AssertionError):
            assert console.pinned_package_kind(hand).code == (
                records.CONSOLE_WORKSPACE_MARKER_INVALID
            )
        with capsys.disabled():
            print("RED kind_guard AssertionError")
        monkeypatch.undo()

        assert console.pinned_package_kind(hand).code == records.CONSOLE_WORKSPACE_MARKER_INVALID


def _no_control_or_format(_text: str) -> bool:
    return False


def test_an_approver_with_a_control_or_format_character_is_refused():
    """D90-03 (CR89G-IN-02, R90-P1): a Cc or Cf approver is refused and nothing is written."""
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review_id = _core_review_id(ws)
        approval_path = ws.reviews / review_id / console.APPROVAL_FILE_NAME
        for approver in ("Ada\u200bLovelace", "Ada\x01"):
            result = console.approve_review(ws, review_id, approver=approver)
            assert result.code == records.CONSOLE_APPROVER_INVALID, approver
            assert not approval_path.exists()
        result = console.approve_review(ws, review_id, approver=APPROVER)
        assert result.code == records.CONSOLE_OK
        assert approval_path.exists()


def test_the_approver_character_check_is_load_bearing(monkeypatch, capsys):
    """D90-03: disarming `records._has_control_or_format` in memory lets the approver through."""
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        approver = "Ada\u200bLovelace"
        armed = console.approve_review(ws, _core_review_id(ws), approver=approver)
        assert armed.code == records.CONSOLE_APPROVER_INVALID

        monkeypatch.setattr(records, "_has_control_or_format", _no_control_or_format)
        with pytest.raises(AssertionError):
            disarmed = console.approve_review(ws, _core_review_id(ws), approver=approver)
            assert disarmed.code == records.CONSOLE_APPROVER_INVALID
        with capsys.disabled():
            print("\nRED approver_cc_cf AssertionError")
        monkeypatch.undo()

        again = console.approve_review(ws, _core_review_id(ws), approver=approver)
        assert again.code == records.CONSOLE_APPROVER_INVALID


def _planted_format_approval(ws: console.Workspace) -> str:
    """CR90-IN-05: a created review with an approval file planted by hand whose approver holds
    a Cf character (U+200B); the approval is built and serialised by the records module."""
    created = console.create_review(
        ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus="clean"
    )
    assert created.code == records.CONSOLE_OK
    review = created.value
    approval = records.build_approval(
        approver="Ada" + chr(0x200B) + "Lovelace",
        approved_at=records.instant_text(datetime.now(UTC)),
        review_id=review["review_id"],
        authorization_id=review["authorization_id"],
    )
    path = ws.reviews / review["review_id"] / console.APPROVAL_FILE_NAME
    path.write_bytes(records.record_bytes(approval))
    return review["review_id"]


def test_a_planted_approval_with_a_format_character_is_refused_by_the_start(monkeypatch):
    """CR90-IN-05 (D91-11): the start refuses a stored approval whose approver holds a Cc or
    Cf character, before `main` is called."""
    stub = _StubMain()
    monkeypatch.setattr(entry, "main", stub)
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review_id = _planted_format_approval(ws)
        result = console.start_run(ws, review_id)
        assert result.code == records.CONSOLE_APPROVAL_INVALID
        assert stub.calls == []


def test_the_stored_approval_character_check_is_load_bearing(monkeypatch, capsys):
    """CR90-IN-05: disarming `records._has_control_or_format` in memory lets the planted
    approval past the start's approval check."""
    stub = _StubMain()
    monkeypatch.setattr(entry, "main", stub)
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        armed = console.start_run(ws, _planted_format_approval(ws))
        assert armed.code == records.CONSOLE_APPROVAL_INVALID

        monkeypatch.setattr(records, "_has_control_or_format", _no_control_or_format)
        with pytest.raises(AssertionError):
            disarmed = console.start_run(ws, _planted_format_approval(ws))
            assert disarmed.code == records.CONSOLE_APPROVAL_INVALID
        with capsys.disabled():
            print("\nRED stored_approval_cc_cf AssertionError")
        monkeypatch.undo()


def _planted_surrogate_approval(ws: console.Workspace) -> str:
    """CR91-WR-01 (D92-01): a created review with an approval file planted by hand whose
    approver holds a lone surrogate (U+D800, category Cs); `records.record_bytes` writes it as
    the ASCII escape `\\ud800`, which `json.loads` decodes back to the lone surrogate."""
    created = console.create_review(
        ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus="clean"
    )
    assert created.code == records.CONSOLE_OK
    review = created.value
    approval = records.build_approval(
        approver="Ada" + chr(0xD800),
        approved_at=records.instant_text(datetime.now(UTC)),
        review_id=review["review_id"],
        authorization_id=review["authorization_id"],
    )
    path = ws.reviews / review["review_id"] / console.APPROVAL_FILE_NAME
    path.write_bytes(records.record_bytes(approval))
    return review["review_id"]


def test_a_planted_approval_with_a_lone_surrogate_is_refused_by_the_start_and_the_read(
    monkeypatch,
):
    """CR91-WR-01 (D92-01): the read and the start both refuse a stored approval whose approver
    holds a lone surrogate, and the start refuses it before `main` is called."""
    stub = _StubMain()
    monkeypatch.setattr(entry, "main", stub)
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review_id = _planted_surrogate_approval(ws)
        read = console.read_review(ws, review_id)
        assert read.code == records.CONSOLE_APPROVAL_INVALID
        result = console.start_run(ws, review_id)
        assert result.code == records.CONSOLE_APPROVAL_INVALID
        assert stub.calls == []


def test_the_stored_surrogate_check_is_load_bearing(monkeypatch, capsys):
    """CR91-WR-01 (D92-01): with `Cs` taken out of `records._REFUSED_CATEGORIES` in memory, the
    planted lone-surrogate approval passes the read and the start, so the Cs entry is what
    refuses it."""
    monkeypatch.setattr(records, "_REFUSED_CATEGORIES", frozenset({"Cc", "Cf"}))
    with pytest.raises(AssertionError):
        test_a_planted_approval_with_a_lone_surrogate_is_refused_by_the_start_and_the_read(
            monkeypatch
        )
    _red(capsys, "stored_surrogate_check")
    monkeypatch.undo()
    test_a_planted_approval_with_a_lone_surrogate_is_refused_by_the_start_and_the_read(
        monkeypatch
    )
    monkeypatch.undo()


def _core_review_id(ws: console.Workspace) -> str:
    """A fresh created review's id."""
    created = console.create_review(
        ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus="clean"
    )
    assert created.code == records.CONSOLE_OK
    return created.value["review_id"]


# ---------------------------------------------------------------------------------------------
# D90-04: CR89-IN-07..10, the core records
# ---------------------------------------------------------------------------------------------


def test_two_concurrent_approvals_give_approval_exists(monkeypatch):
    """CR89-IN-07: the approval file appearing between the check and the create is EXISTS."""
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review_id = _core_review_id(ws)
        real = console._write_once

        def other_writer_first(path: Path, data: bytes) -> None:
            path.write_bytes(b"{}")
            real(path, data)

        monkeypatch.setattr(console, "_write_once", other_writer_first)
        result = console.approve_review(ws, review_id, approver=APPROVER)
        assert result.code == records.CONSOLE_APPROVAL_EXISTS
        assert (ws.reviews / review_id / console.APPROVAL_FILE_NAME).read_bytes() == b"{}"


def test_start_refuses_a_linked_approval_or_output_file(monkeypatch):
    """CR89-IN-08: the start refuses the links that `read_review` refuses."""
    stub = _StubMain()
    monkeypatch.setattr(entry, "main", stub)
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        outsides = []
        try:
            review_id = _approved(ws)["review_id"]
            outside = Path(base) / "outside-approval"
            outside.mkdir()
            outsides.append(outside)
            (ws.reviews / review_id / console.APPROVAL_FILE_NAME).unlink()
            _make_junction(outside, ws.reviews / review_id / console.APPROVAL_FILE_NAME)
            result = console.start_run(ws, review_id)
            assert result.code == records.CONSOLE_APPROVAL_INVALID
            assert result.detail == console._APPROVAL_NOT_A_FILE_DETAIL
            for name in (console.REQUEST_FILE_NAME, console.AUTHORIZATION_FILE_NAME):
                review_id = _approved(ws)["review_id"]
                outside = Path(base) / ("outside-" + name)
                outside.mkdir()
                outsides.append(outside)
                _make_junction(outside, ws.reviews / review_id / name)
                result = console.start_run(ws, review_id)
                assert result.code == records.CONSOLE_REVIEW_INVALID
                assert result.detail == console._OUTPUT_LINK_DETAIL
            assert stub.calls == []
            assert [sorted(os.listdir(outside)) for outside in outsides] == [[], [], []]
        finally:
            _remove_links()


def test_a_failed_review_write_leaves_no_review_directory(monkeypatch):
    """CR89-IN-09: review.json is written once; a failed write leaves no review directory."""
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        failing = _fail_first_open(console._open_exclusive)
        monkeypatch.setattr(console, "_open_exclusive", failing)
        first = _create(ws)
        assert first.code == records.CONSOLE_STAGE_ERROR
        assert first.detail == "error review: OSError"
        assert list(ws.reviews.iterdir()) == []
        assert failing.calls == 1
        second = _create(ws)
        assert second.code == records.CONSOLE_OK


def test_a_review_copied_under_another_id_is_refused(monkeypatch):
    """CR89-IN-10: a review record stored under another id is refused by read, approve, start."""
    stub = _StubMain()
    monkeypatch.setattr(entry, "main", stub)
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        a = _core_review_id(ws)
        b = "REVIEW-20991231T235959-FFFFFFFF"
        (ws.reviews / b).mkdir()
        (ws.reviews / b / console.REVIEW_FILE_NAME).write_bytes(
            (ws.reviews / a / console.REVIEW_FILE_NAME).read_bytes()
        )
        read = console.read_review(ws, b)
        assert read.code == records.CONSOLE_REVIEW_INVALID
        assert read.detail == console._NOT_THIS_REVIEW_DETAIL
        approved = console.approve_review(ws, b, approver="Ada Lovelace")
        assert approved.code == records.CONSOLE_REVIEW_INVALID
        assert approved.detail == console._NOT_THIS_REVIEW_DETAIL
        assert not (ws.reviews / b / console.APPROVAL_FILE_NAME).exists()
        started = console.start_run(ws, b)
        assert started.code == records.CONSOLE_REVIEW_INVALID
        assert started.detail == console._NOT_THIS_REVIEW_DETAIL
        assert stub.calls == []
        assert console.read_review(ws, a).code == records.CONSOLE_OK


# ---------------------------------------------------------------------------------------------
# Phase 90 plan 05: the guarded inspection reads (D90-05, D90-08, D90-10, D90-12, D90-13)
# ---------------------------------------------------------------------------------------------

_SEALED_STATES: Final[tuple[tuple[str, str], ...]] = (
    ("0001", "RECEIVED"),
    ("0002", "VALIDATED"),
    ("0003", "AUTHORIZED"),
    ("0004", "CONSUMED"),
    ("0005", "ACQUIRING"),
    ("0006", "EVALUATING"),
    ("0007", "SEALED"),
)
_INSPECTIONS: Final[tuple[str, ...]] = (
    "read_run_records",
    "run_status",
    "run_results",
    "results_download",
    "report_download",
)
_PLANTED_LINES: Final[list[str]] = ["LINE-ONE-PLANT", "LINE-TWO-PLANT"]


def _red(capsys, label: str) -> None:
    """Print the leg's RED line on a line of its own, never after pytest's progress dots."""
    with capsys.disabled():
        print(f"\nRED {label} AssertionError")


def _sealed_run(base: str) -> tuple[console.Workspace, str]:
    """A workspace holding one sealed clean fixture run started through the real `main`."""
    ws = _workspace(base)
    review = _approved(ws)
    result = console.start_run(ws, review["review_id"])
    assert _sealed(result)
    return ws, result.value["envelope"]["run_id"]


def _run_directory(ws: console.Workspace, run_id: str) -> Path:
    return ws.store / store.RUNS_DIRECTORY_NAME / run_id


def _planted_mismatches(*_arguments, **_keywords) -> list[str]:
    return list(_PLANTED_LINES)


def _no_claim_problem(_mismatches) -> None:
    return None


def _no_label_problem(_results) -> bool:
    return False


def _raiser(error: Exception):
    def raise_it(*_arguments, **_keywords):
        raise error

    return raise_it


def test_run_inspection_reads_a_sealed_run_through_the_store():
    with tempfile.TemporaryDirectory() as base:
        ws, run_id = _sealed_run(base)
        status = console.run_status(ws, run_id)
        assert status.code == records.CONSOLE_OK
        assert tuple(status.value["event_states"]) == _SEALED_STATES
        assert status.value["sealed"] is True
        assert status.value["results_code"] == records.CONSOLE_OK
        assert status.value["run_label"]["case"] == labels.RUN_CASE_FIXTURE
        assert status.value["run_label"]["text"] == labels.RUN_LABEL_FIXTURE
        assert status.value["manifest"]["run_id"] == run_id

        results = console.run_results(ws, run_id)
        assert results.code == records.CONSOLE_OK
        assert len(results.value["controls"]) == 21
        assert results.value["run"]["run_id"] == run_id

        first = console.results_download(ws, run_id)
        assert first.code == records.CONSOLE_OK
        assert first.value == records.record_bytes(results.value)
        assert first.value.isascii()
        second = console.results_download(ws, run_id)
        assert second.code == records.CONSOLE_OK
        assert second.value == first.value

        text = console.report_download(ws, run_id)
        assert text.code == records.CONSOLE_OK
        assert type(text.value) is str
        assert text.value != ""


def test_an_unsealed_run_reads_as_status_and_refuses_the_rest():
    with tempfile.TemporaryDirectory() as base:
        ws, run_id = _sealed_run(base)
        directory = _run_directory(ws, run_id)
        (directory / store.TERMINAL_FILE_NAME).unlink()
        (directory / store.PACKAGE_FILE_NAME).unlink()
        (directory / store.EVENTS_DIRECTORY_NAME / "0007-SEALED.json").unlink()

        status = console.run_status(ws, run_id)
        assert status.code == records.CONSOLE_OK
        assert tuple(status.value["event_states"]) == _SEALED_STATES[:6]
        assert status.value["sealed"] is False
        assert status.value["results_code"] == records.CONSOLE_RUN_NOT_SEALED
        assert status.value["run_label"] is None
        assert type(status.value["manifest"]) is dict
        assert status.value["manifest"]["run_id"] == run_id
        for read in (console.run_results, console.results_download, console.report_download):
            refused = read(ws, run_id)
            assert refused.code == records.CONSOLE_RUN_NOT_SEALED, read.__name__
            assert refused.value is None


def test_a_malformed_or_absent_run_id_is_unknown_before_any_store_read(monkeypatch):
    calls: dict[str, list] = {"read_run": [], "read_sealed_files": []}

    def through(target: str, real):
        def record(*arguments, **keywords):
            calls[target].append(keywords)
            return real(*arguments, **keywords)

        return record

    monkeypatch.setattr(store, "read_run", through("read_run", store.read_run))
    monkeypatch.setattr(
        store, "read_sealed_files", through("read_sealed_files", store.read_sealed_files)
    )
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        for run_id in ("SVC-xyz", "../x", "SVC-" + "A" * 64, 7):
            for name in _INSPECTIONS:
                result = getattr(console, name)(ws, run_id)
                assert result.code == records.CONSOLE_RUN_UNKNOWN, (name, run_id)
                assert result.value is None
        assert calls == {"read_run": [], "read_sealed_files": []}

        for name in _INSPECTIONS:
            absent = getattr(console, name)(ws, "SVC-" + "a" * 64)
            assert absent.code == records.CONSOLE_RUN_UNKNOWN, name
        assert len(calls["read_run"]) >= 1


def test_a_claim_mismatch_refuses_only_the_report(monkeypatch):
    with tempfile.TemporaryDirectory() as base:
        ws, run_id = _sealed_run(base)
        monkeypatch.setattr(report, "claim_mismatches", _planted_mismatches)
        refused = console.report_download(ws, run_id)
        assert refused.code == records.CONSOLE_REPORT_MISMATCH
        assert refused.detail == ""
        assert refused.value == 2
        offered = console.results_download(ws, run_id)
        assert offered.code == records.CONSOLE_OK


def test_the_claim_check_is_load_bearing(monkeypatch, capsys):
    with tempfile.TemporaryDirectory() as base:
        ws, run_id = _sealed_run(base)
        monkeypatch.setattr(report, "claim_mismatches", _planted_mismatches)
        armed = console.report_download(ws, run_id)
        assert armed.code == records.CONSOLE_REPORT_MISMATCH

        monkeypatch.setattr(console, "_claim_problem", _no_claim_problem)
        with pytest.raises(AssertionError):
            assert console.report_download(ws, run_id).code == records.CONSOLE_REPORT_MISMATCH
        _red(capsys, "claim_check")
        monkeypatch.undo()

        monkeypatch.setattr(report, "claim_mismatches", _planted_mismatches)
        again = console.report_download(ws, run_id)
        assert again.code == records.CONSOLE_REPORT_MISMATCH


def test_every_demo5_refusal_class_is_returned_as_its_code(monkeypatch):
    planted = (
        read_model.ReadModelRefused(read_model.READ_OUTPUT_INVALID, "planted C:/x"),
        labels.LabelRefused(labels.LABEL_CONSUMPTION_TARGET_DIFFERS, "planted C:/x"),
        citations.CitationRefused(citations.CITATION_FORM_INVALID, "planted C:/x"),
        report.ReportRefused(report.REPORT_VALUE_UNSAFE, "planted C:/x"),
        semantics.UnknownToken(("planted", None, None), "planted"),
    )
    expected = (
        read_model.READ_OUTPUT_INVALID,
        labels.LABEL_CONSUMPTION_TARGET_DIFFERS,
        citations.CITATION_FORM_INVALID,
        report.REPORT_VALUE_UNSAFE,
        semantics.UNKNOWN_TOKEN_CODE,
    )
    with tempfile.TemporaryDirectory() as base:
        ws, run_id = _sealed_run(base)
        real_build = read_model.build_results
        for error, code in zip(planted, expected, strict=True):
            monkeypatch.setattr(read_model, "build_results", _raiser(error))
            result = console.run_results(ws, run_id)
            assert result.code == code, type(error).__name__
            assert result.detail == ""
            assert result.value is None

        monkeypatch.setattr(read_model, "build_results", _raiser(RuntimeError("C:/planted/path")))
        failed = console.run_results(ws, run_id)
        assert failed.code == records.CONSOLE_STAGE_ERROR
        assert failed.detail == "error inspection: RuntimeError"
        assert failed.value is None

        monkeypatch.setattr(read_model, "build_results", real_build)
        unfilled = report.ReportRefused(report.REPORT_DISPLAY_UNFILLED, "planted C:/x")
        monkeypatch.setattr(report, "render_report", _raiser(unfilled))
        refused = console.report_download(ws, run_id)
        assert refused.code == report.REPORT_DISPLAY_UNFILLED
        assert refused.detail == ""
        assert refused.value is None


def _relabelled(real):
    """A pass-through of the real `build_results` whose run label is not the fixture label."""

    def build(*arguments, **keywords):
        results = real(*arguments, **keywords)
        results["run"]["run_label"]["case"] = labels.RUN_CASE_UNMATCHED
        results["run"]["run_label"]["text"] = labels.RUN_LABEL_UNMATCHED
        return results

    return build


def test_a_non_fixture_run_label_is_refused(monkeypatch, capsys):
    with tempfile.TemporaryDirectory() as base:
        ws, run_id = _sealed_run(base)
        real_build = read_model.build_results
        monkeypatch.setattr(read_model, "build_results", _relabelled(real_build))
        for read in (console.run_results, console.results_download, console.report_download):
            refused = read(ws, run_id)
            assert refused.code == records.CONSOLE_RUN_NOT_FIXTURE, read.__name__
            assert refused.value is None
        status = console.run_status(ws, run_id)
        assert status.code == records.CONSOLE_OK
        assert status.value["results_code"] == records.CONSOLE_RUN_NOT_FIXTURE
        assert status.value["run_label"] is None

        monkeypatch.setattr(console, "_label_problem", _no_label_problem)
        with pytest.raises(AssertionError):
            assert console.run_results(ws, run_id).code == records.CONSOLE_RUN_NOT_FIXTURE
        _red(capsys, "fixture_label")
        monkeypatch.undo()

        monkeypatch.setattr(read_model, "build_results", _relabelled(real_build))
        again = console.run_results(ws, run_id)
        assert again.code == records.CONSOLE_RUN_NOT_FIXTURE


# ---------------------------------------------------------------------------------------------
# Phase 90 plan 06: Control Detail (D90-09) and the review's ledger entry (D90-06)
# ---------------------------------------------------------------------------------------------

_ORIGIN_LABELS: Final[frozenset[str]] = frozenset(
    {labels.ORIGIN_TARGET, labels.ORIGIN_SYNTHETIC, labels.ORIGIN_PLACEHOLDER, labels.ORIGIN_MIXED}
)
_LEDGER_KEYWORDS: Final[frozenset[str]] = frozenset(
    {"authorization_id", "store_root", "repository_root"}
)


def _control_ids(ws: console.Workspace, run_id: str) -> list[str]:
    status = console.run_status(ws, run_id)
    assert status.code == records.CONSOLE_OK
    return list(status.value["manifest"]["control_ids"])


def _fail_first_resolve(real):
    calls: list[int] = []

    def resolve(citation, run_records):
        calls.append(1)
        if len(calls) == 1:
            raise citations.CitationRefused(citations.CITATION_POINTER_INVALID, "planted")
        return real(citation, run_records)

    return resolve


def _recording_reader(real, calls: list[dict]):
    def read(**keywords):
        calls.append(keywords)
        return real(**keywords)

    return read


def test_control_detail_resolves_each_cited_record():
    with tempfile.TemporaryDirectory() as base:
        ws, run_id = _sealed_run(base)
        control_ids = _control_ids(ws, run_id)
        assert len(control_ids) == 21
        total = 0
        for control_id in control_ids:
            detail = console.control_detail(ws, run_id, control_id)
            assert detail.code == records.CONSOLE_OK, control_id
            assert detail.value["row"]["control_id"] == control_id
            for cited in detail.value["citations"]:
                assert cited["code"] is None, control_id
                assert cited["citation"].startswith("runs/" + run_id + "/package.json#")
                assert cited["origin"] in _ORIGIN_LABELS
                assert type(cited["value"]) is dict
                assert set(cited["value"]) == {"content_sha256", "evidence_record_id"}
                total += 1
        assert total == 24
        unknown = console.control_detail(ws, run_id, "EMS-CTRL-999")
        assert unknown.code == records.CONSOLE_CONTROL_UNKNOWN
        assert console.control_detail(ws, "SVC-xyz", control_ids[0]).code == (
            records.CONSOLE_RUN_UNKNOWN
        )


def test_a_citation_that_fails_to_resolve_gets_its_own_code(monkeypatch):
    with tempfile.TemporaryDirectory() as base:
        ws, run_id = _sealed_run(base)
        counts = {}
        for control_id in _control_ids(ws, run_id):
            detail = console.control_detail(ws, run_id, control_id)
            assert detail.code == records.CONSOLE_OK, control_id
            counts[control_id] = len(detail.value["citations"])
        chosen = [control_id for control_id, count in counts.items() if count >= 2]
        if not chosen:
            chosen = [control_id for control_id, count in counts.items() if count >= 1]
        assert chosen
        control_id = chosen[0]

        real_resolve = citations.resolve_store_citation
        monkeypatch.setattr(citations, "resolve_store_citation", _fail_first_resolve(real_resolve))
        detail = console.control_detail(ws, run_id, control_id)
        assert detail.code == records.CONSOLE_OK
        entries = detail.value["citations"]
        assert len(entries) == counts[control_id]
        assert entries[0]["code"] == citations.CITATION_POINTER_INVALID
        assert entries[0]["value"] is None
        for cited in entries[1:]:
            assert cited["code"] is None
            assert set(cited["value"]) == {"content_sha256", "evidence_record_id"}
        monkeypatch.undo()

        refusal = labels.LabelRefused(labels.ORIGIN_FIXTURE_NOT_BOUND, "planted")
        monkeypatch.setattr(labels, "cited_record_origins", _raiser(refusal))
        refused = console.control_detail(ws, run_id, control_id)
        assert refused.code == labels.ORIGIN_FIXTURE_NOT_BOUND
        assert refused.detail == ""
        assert refused.value is None


def test_review_run_id_reads_the_ledger_entry(monkeypatch):
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        calls: list[dict] = []
        real_read = store.read_consumption
        monkeypatch.setattr(store, "read_consumption", _recording_reader(real_read, calls))
        review = _approved(ws)
        before = console.review_run_id(ws, review["review_id"])
        assert before.code == records.CONSOLE_OK
        assert before.value is None

        started = console.start_run(ws, review["review_id"])
        assert _sealed(started)
        run_id = started.value["envelope"]["run_id"]
        after = console.review_run_id(ws, review["review_id"])
        assert after.code == records.CONSOLE_OK
        assert after.value == run_id

        other = _approved(ws)
        unstarted = console.review_run_id(ws, other["review_id"])
        assert unstarted.code == records.CONSOLE_OK
        assert unstarted.value is None

        assert calls
        for keywords in calls:
            assert set(keywords) == _LEDGER_KEYWORDS
        assert calls[0]["authorization_id"] == review["authorization_id"]
        unknown = console.review_run_id(ws, "REV-" + "0" * 32)
        assert unknown.code == records.CONSOLE_REVIEW_UNKNOWN


def test_a_recorded_approval_wins_over_a_refused_approver():
    """CR90-WR-03 (D90-03, R90-C1): a blank, whitespace, Cc or Cf approver posted to an approved
    review answers CONSOLE_APPROVAL_EXISTS, and the approval bytes are unchanged."""
    with tempfile.TemporaryDirectory() as base:
        ws = _workspace(base)
        review_id = _core_review_id(ws)
        approved = console.approve_review(ws, review_id, approver=APPROVER)
        assert approved.code == records.CONSOLE_OK
        path = ws.reviews / review_id / console.APPROVAL_FILE_NAME
        written = path.read_bytes()

        again = console.approve_review(ws, review_id, approver=APPROVER)
        assert again.code == records.CONSOLE_APPROVAL_EXISTS

        for approver in ("", "   ", "Ada\x01", "Ada\u200bLovelace"):
            refused = console.approve_review(ws, review_id, approver=approver)
            assert refused.code == records.CONSOLE_APPROVAL_EXISTS, repr(approver)
            assert path.read_bytes() == written, repr(approver)

        read = console.read_review(ws, review_id)
        assert read.code == records.CONSOLE_OK
        assert read.value[1]["approver"] == APPROVER
