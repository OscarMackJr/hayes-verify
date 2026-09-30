"""ONERUN-03: the DEMO-1B one-run authorization's consumption record (D31-01) and the v4.1-close
refusal (D31-02). The record is published exclusively at a pinned `.planning` path, a second start
is refused whenever that file exists, and a start is refused once the pinned v4.1-close marker
exists. Both candidate "started" points (D31-01, "Not decided here") are pre-built and tested
here: `consume_before_any_request` and `consuming_fetch`.

Every test redirects the module's record and marker paths to pytest's `tmp_path` through the
autouse `_redirected_record_paths` fixture, which also asserts on teardown that the real paths are
exactly as they were before the test. No test here performs any network action.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_consumption_record.py
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1b_run

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

# Captured at import, before the autouse fixture redirects them for each test.
_REAL_RECORD_PATH: Final[Path] = demo1b_run.CONSUMPTION_RECORD_PATH
_REAL_MARKER_PATH: Final[Path] = demo1b_run.V41_CLOSE_MARKER_PATH

_INSTANT: Final[str] = "2026-10-01T00:00:00Z"

_RECORD_KEYS: Final[frozenset[str]] = frozenset(
    {
        "record_kind",
        "schema_version",
        "authorization",
        "go_no_go_record",
        "target",
        "started_point",
        "started_at_utc",
        "run_directory",
        "command",
    }
)
_TARGET_KEYS: Final[frozenset[str]] = frozenset(
    {
        "repository_url",
        "repository_host",
        "repository_owner",
        "repository_name",
        "repository_id",
        "commit_sha",
        "target_id",
        "profile",
        "evidence_source_classes",
    }
)


def _state_of(path: Path) -> bytes | None:
    return path.read_bytes() if path.exists() else None


@pytest.fixture(autouse=True)
def _redirected_record_paths(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Iterator[None]:
    record_before = _state_of(_REAL_RECORD_PATH)
    marker_before = _state_of(_REAL_MARKER_PATH)
    redirected = tmp_path / "redirected"
    redirected.mkdir()
    monkeypatch.setattr(demo1b_run, "CONSUMPTION_RECORD_PATH", redirected / "record.json")
    monkeypatch.setattr(demo1b_run, "V41_CLOSE_MARKER_PATH", redirected / "marker.md")
    yield
    assert _state_of(_REAL_RECORD_PATH) == record_before
    assert _state_of(_REAL_MARKER_PATH) == marker_before


class _SpyFetch:
    def __init__(self, record_path: Path | None = None) -> None:
        self.urls: list[str] = []
        self.record_seen: list[bytes | None] = []
        self._record_path = record_path

    def __call__(self, url: str) -> object:
        self.urls.append(url)
        if self._record_path is not None:
            self.record_seen.append(_state_of(self._record_path))
        return {"url": url}


def _clock() -> str:
    return _INSTANT


def _paths(tmp_path: Path) -> tuple[Path, Path]:
    return tmp_path / "record.json", tmp_path / "marker.md"


def _temporaries(directory: Path) -> list[Path]:
    return sorted(directory.glob(".consumption-*.tmp"))


def _raise_permission_error(*_args: object, **_kwargs: object) -> None:
    raise PermissionError("planted")


def test_the_record_names_the_authorization_the_target_and_the_start_instant() -> None:
    record = demo1b_run.consumption_record(
        started_point=demo1b_run.STARTED_BEFORE_ANY_REQUEST, started_at_utc=_INSTANT
    )
    assert set(record) == _RECORD_KEYS
    assert record["record_kind"] == "DEMO1B_ONE_RUN_AUTHORIZATION_CONSUMPTION"
    assert record["schema_version"] == "1.0.0"
    assert set(record["authorization"]) == {"scope_amendment", "ruling_record", "item_ids"}
    assert record["authorization"]["ruling_record"] == {
        "path": (
            ".planning/phases/27-certification-the-closing-review-gate/"
            "27-CHECKPOINT-DEMO1B-GATE.md"
        ),
        "commit": "e92a5c7ad69653a36d3b977fa19e79033edbba5c",
    }
    assert record["authorization"]["item_ids"] == ["AUTHZ", "SCOPE"]
    assert set(record["target"]) == _TARGET_KEYS
    target = record["target"]
    assert target["repository_id"] == 1147623580
    assert target["repository_url"] == "https://github.com/oscarmackjr-twg/RiskMVP"
    assert target["repository_host"] == "github.com"
    assert target["repository_owner"] == "oscarmackjr-twg"
    assert target["repository_name"] == "RiskMVP"
    assert target["commit_sha"] == "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
    assert target["profile"] == "Full profile: 21 controls"
    assert target["evidence_source_classes"] == "All six classes"
    assert record["started_point"] == "BEFORE_ANY_REQUEST"
    assert record["started_at_utc"] == _INSTANT
    assert record["run_directory"] == "evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698"
    assert record["command"] == demo1b_run.RUN_COMMAND

    for malformed in ("2026-10-01 00:00:00Z", "2026-10-01T00:00:00", "", "2026-10-01T00:00:00Z\n"):
        with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
            demo1b_run.consumption_record(
                started_point=demo1b_run.STARTED_BEFORE_ANY_REQUEST, started_at_utc=malformed
            )
        assert caught.value.code == "CONSUMPTION_INSTANT_INVALID"
    with pytest.raises(ValueError):
        demo1b_run.consumption_record(started_point="NOT_A_POINT", started_at_utc=_INSTANT)


def test_the_record_is_published_exclusively_as_canonical_lf_json(tmp_path: Path) -> None:
    record_path, _marker = _paths(tmp_path)
    record = demo1b_run.consumption_record(
        started_point=demo1b_run.STARTED_AT_FIRST_REQUEST, started_at_utc=_INSTANT
    )
    demo1b_run.write_consumption_record(record, record_path=record_path)
    written = record_path.read_bytes()
    assert written == demo1b_run.record_bytes(record)
    assert b"\r" not in written
    assert written.endswith(b"\n")
    assert json.loads(written.decode("ascii")) == record
    assert _temporaries(tmp_path) == []


def test_a_second_start_is_refused_when_the_record_exists(tmp_path: Path) -> None:
    record_path, marker_path = _paths(tmp_path)
    planted = b'{"planted": true}\n'
    record_path.write_bytes(planted)

    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
        demo1b_run.consume_before_any_request(
            record_path=record_path, close_marker_path=marker_path, clock=_clock
        )
    assert caught.value.code == "CONSUMPTION_RECORD_ALREADY_EXISTS"
    # Refused by the start check itself, not by the publish-time `os.link` backstop.
    assert caught.value.__cause__ is None

    spy = _SpyFetch()
    wrapped = demo1b_run.consuming_fetch(
        spy, record_path=record_path, close_marker_path=marker_path, clock=_clock
    )
    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught_fetch:
        wrapped("https://api.github.com/repos/x")
    assert caught_fetch.value.code == "CONSUMPTION_RECORD_ALREADY_EXISTS"
    assert caught_fetch.value.__cause__ is None

    assert record_path.read_bytes() == planted
    assert spy.urls == []
    assert _temporaries(tmp_path) == []


def test_a_start_after_v41_closes_is_refused(tmp_path: Path) -> None:
    record_path, marker_path = _paths(tmp_path)
    marker_path.write_bytes(b"# v4.1 closed\n")

    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
        demo1b_run.consume_before_any_request(
            record_path=record_path, close_marker_path=marker_path, clock=_clock
        )
    assert caught.value.code == "AUTHORIZATION_EXPIRED"

    spy = _SpyFetch()
    wrapped = demo1b_run.consuming_fetch(
        spy, record_path=record_path, close_marker_path=marker_path, clock=_clock
    )
    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught_fetch:
        wrapped("https://api.github.com/repos/x")
    assert caught_fetch.value.code == "AUTHORIZATION_EXPIRED"

    assert not record_path.exists()
    assert spy.urls == []
    assert _temporaries(tmp_path) == []


def test_the_close_marker_check_does_not_fire_when_the_marker_is_absent(tmp_path: Path) -> None:
    record_path, marker_path = _paths(tmp_path)
    assert (
        demo1b_run.require_authorization_unconsumed(
            record_path=record_path, close_marker_path=marker_path
        )
        is None
    )


def test_a_record_appearing_before_publish_is_refused_never_overwritten(tmp_path: Path) -> None:
    record_path, _marker = _paths(tmp_path)
    existing = b'{"already": "here"}\n'
    record_path.write_bytes(existing)
    record = demo1b_run.consumption_record(
        started_point=demo1b_run.STARTED_BEFORE_ANY_REQUEST, started_at_utc=_INSTANT
    )
    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
        demo1b_run.write_consumption_record(record, record_path=record_path)
    assert caught.value.code == "CONSUMPTION_RECORD_ALREADY_EXISTS"
    assert isinstance(caught.value.__cause__, FileExistsError)
    assert record_path.read_bytes() == existing
    assert _temporaries(tmp_path) == []


def test_a_record_write_failure_leaves_no_record_and_no_temporary_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    record_path, _marker = _paths(tmp_path)
    monkeypatch.setattr(demo1b_run.os, "link", _raise_permission_error)
    record = demo1b_run.consumption_record(
        started_point=demo1b_run.STARTED_BEFORE_ANY_REQUEST, started_at_utc=_INSTANT
    )
    with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
        demo1b_run.write_consumption_record(record, record_path=record_path)
    assert caught.value.code == "CONSUMPTION_RECORD_WRITE_FAILED"
    assert "PermissionError" in caught.value.detail
    assert "planted" not in caught.value.detail
    assert not record_path.exists()
    assert _temporaries(tmp_path) == []


def test_consume_before_any_request_writes_the_record_at_its_point(tmp_path: Path) -> None:
    record_path, marker_path = _paths(tmp_path)
    demo1b_run.consume_before_any_request(
        record_path=record_path, close_marker_path=marker_path, clock=_clock
    )
    record = json.loads(record_path.read_bytes().decode("ascii"))
    assert record["started_point"] == "BEFORE_ANY_REQUEST"
    assert record["started_at_utc"] == _INSTANT
    assert _temporaries(tmp_path) == []


def test_consuming_fetch_writes_the_record_immediately_before_the_first_request(
    tmp_path: Path,
) -> None:
    record_path, marker_path = _paths(tmp_path)
    spy = _SpyFetch(record_path)
    wrapped = demo1b_run.consuming_fetch(
        spy, record_path=record_path, close_marker_path=marker_path, clock=_clock
    )
    first = wrapped("https://api.github.com/first")
    written = record_path.read_bytes()
    second = wrapped("https://api.github.com/second")

    assert spy.record_seen[0] is not None
    seen = json.loads(spy.record_seen[0].decode("ascii"))
    assert seen["started_point"] == "AT_FIRST_REQUEST"
    assert seen["started_at_utc"] == _INSTANT
    assert record_path.read_bytes() == written
    assert spy.urls == ["https://api.github.com/first", "https://api.github.com/second"]
    assert first == {"url": "https://api.github.com/first"}
    assert second == {"url": "https://api.github.com/second"}


def test_consuming_fetch_never_requests_when_the_record_cannot_be_written(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    record_path, marker_path = _paths(tmp_path)
    monkeypatch.setattr(demo1b_run.os, "link", _raise_permission_error)
    spy = _SpyFetch()
    wrapped = demo1b_run.consuming_fetch(
        spy, record_path=record_path, close_marker_path=marker_path, clock=_clock
    )
    for url in ("https://api.github.com/first", "https://api.github.com/second"):
        with pytest.raises(demo1b_run.ConsumptionRefusedError) as caught:
            wrapped(url)
        assert caught.value.code == "CONSUMPTION_RECORD_WRITE_FAILED"
    assert spy.urls == []
    assert not record_path.exists()


def test_consuming_fetch_writes_nothing_when_no_request_is_made(tmp_path: Path) -> None:
    record_path, marker_path = _paths(tmp_path)
    spy = _SpyFetch()
    demo1b_run.consuming_fetch(
        spy, record_path=record_path, close_marker_path=marker_path, clock=_clock
    )
    assert not record_path.exists()
    assert list(tmp_path.iterdir()) == [tmp_path / "redirected"]
    assert spy.urls == []


def test_the_record_and_marker_paths_are_pinned() -> None:
    assert _REAL_RECORD_PATH == REPO_ROOT / ".planning" / ("v4.1-DEMO1B-" + "CONSUMPTION.json")
    assert _REAL_MARKER_PATH == REPO_ROOT / ".planning" / ("v4.1-MILESTONE-" + "AUDIT.md")


def test_the_started_points_are_exactly_the_two_pre_built_points() -> None:
    assert demo1b_run.STARTED_POINTS == ("BEFORE_ANY_REQUEST", "AT_FIRST_REQUEST")
    assert demo1b_run.STARTED_BEFORE_ANY_REQUEST == "BEFORE_ANY_REQUEST"
    assert demo1b_run.STARTED_AT_FIRST_REQUEST == "AT_FIRST_REQUEST"
    assert demo1b_run.STARTED_POINT is None or demo1b_run.STARTED_POINT in (
        demo1b_run.STARTED_POINTS
    )
