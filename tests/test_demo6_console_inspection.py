"""Phase 90 plan 08: the console's inspection routes over a real fixture run (RCVIEW-01).

* SC1 (D90-05, D90-08): the runs index, Run Status, Results and Control Detail are served over a
  real clean fixture run, each 200 with the fixture-run label and the security headers once.
* D90-05: run and control ids are shape-checked by the route pattern before any store read; a
  control id outside the run manifest is refused without echo; a run the store refuses is listed
  with its code; no inspection GET changes the workspace; a `?token=` redirect keeps the path.
* D90-08: an unsealed run shows its manifest, its recorded event states and the coded notice;
  Results and Control Detail refuse it with that code.
* D90-09: Control Detail shows each citation, its origin and its resolved value; a citation that
  fails to resolve gets its own coded row while the page still answers 200.
* SC2 (D90-10): one planted refusal per class renders the coded-refusal view, with the code, its
  fixed explanation, the fixture-run label and the Run Status and runs-index links, and echoes
  nothing from the store.

Class-to-test map (90-08-PLAN.md): READ, ORIGIN, LABEL, SEMANTICS, STORE and CONSOLE in
`test_every_planted_refusal_renders_the_coded_view`; CITATION in
`test_control_detail_resolves_each_citation_over_http`; STORE also in
`test_the_runs_index_lists_every_run_and_refused_rows_by_code`; CONSOLE_RUN_NOT_SEALED in
`test_an_unsealed_run_shows_status_and_refuses_the_rest`; REPORT in plan 90-09
(`test_a_report_refusal_renders_the_coded_view`). Every in-memory
store plant is first proved to reach its code at the real demo5 function
(`test_each_store_plant_reaches_its_intended_code`, `plant_and_assert`); every injection plant
raises the real exception class built from the real constant.

Agent picks (Q8), not rulings: the 12 test names, the plants and the helpers below. Every run is a
real fixture run started through `console.start_run` in a `tempfile.TemporaryDirectory()`
workspace, outside the repository; every store-byte plant is applied in memory by a pass-through
wrapper on `store.read_sealed_files`; every disarm is in memory, through `monkeypatch`.

Phase 90 plan 09 (RCVIEW-01, RCVIEW-02): the Authorization and Start result pages link to the
review's run from the store ledger entry, across a restart (D90-06); a Start whose envelope carries
a well-formed run id redirects to Run Status, any other keeps the result page with a `/runs` link
(D90-07); the Export page offers two downloads served unaltered, with nothing written (D90-11),
a claim mismatch refusing only the report (D90-12), and the results JSON byte-equal across two
downloads (D90-13). Agent picks (Q8), not rulings: the nine test names, `_EnvelopeMain`, the write
spy and the REPORT plant (a backtick in the package's fixture statement, digest recomputed).

Phase 90 plan 10 (R90-C1): CR90-WR-01, the Export page refuses with the results step's code when
that step refuses (`test_the_export_page_refuses_when_the_results_step_refuses`); CR90-WR-02, Run
Status of a non-fixture run is the coded-refusal view without its manifest or events, while any
other results code stays inline (`test_a_non_fixture_run_status_is_refused_without_its_manifest`).
Agent picks (Q8), not rulings: the two test names and the `_install_unmatched_label` helper.

Phase 90 plan 11 (R90-C2, R90-C6): CR90G-WR-01, the Export page withholds only a refused report
link, showing the report step's code (and the mismatch count, never its lines) in its place, while
results.json stays offered (`test_the_export_page_withholds_a_refused_report_link`,
`test_the_export_page_shows_the_mismatch_count_in_place_of_the_report_link`). Agent picks (Q8),
not rulings: the two test names; the plants are the plan 09 ones and no helper is added.

Reproduction (never a bare interpreter name, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo6_console_inspection.py
"""

from __future__ import annotations

import builtins
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Final

import pytest
from test_demo6_console_server import (
    TOKEN,
    _core_approved,
    _MalformedMain,
    _red,
    _StubMain,
    bound,
    drive,
    header_values,
    location,
    parse_response,
    post,
    request_bytes,
)

from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_report as report
from hayes_verify import demo5_semantics as semantics
from hayes_verify import demo6_console as console
from hayes_verify import demo6_console_pages as pages
from hayes_verify import demo6_console_records as records
from hayes_verify import demo6_console_server as server
from hayes_verify import demo6_console_views as views
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_entry as entry
from hayes_verify import run_service_store as store

HTML_TYPE: Final[str] = "text/html; charset=utf-8"
ABSENT_RUN_ID: Final[str] = "SVC-" + "a" * 64
EMPTY_RUN_ID: Final[str] = "SVC-" + "b" * 64
COPIED_RUN_ID: Final[str] = "SVC-" + "c" * 64
UNSEALED_STATES: Final[tuple[str, ...]] = (
    "0001 RECEIVED",
    "0002 VALIDATED",
    "0003 AUTHORIZED",
    "0004 CONSUMED",
    "0005 ACQUIRING",
    "0006 EVALUATING",
)
PLANT_DETAIL: Final[str] = "planted"
UNREADABLE: Final[bytes] = b"not json"
BOGUS_SOURCE: Final[str] = "BOGUS_SOURCE"
UNMATCHED_CASE: Final[str] = "unmatched"
# The five demo5 refusal classes, each carrying `.code`.
REFUSALS: Final[tuple[type[Exception], ...]] = (
    read_model.ReadModelRefused,
    labels.LabelRefused,
    citations.CitationRefused,
    report.ReportRefused,
    semantics.UnknownToken,
)


# ---------------------------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------------------------


def _sealed(base: str):
    """A bound handler over a workspace holding one sealed clean fixture run started through the
    real core; returns (handler, ws, state, run_id)."""
    handler, ws, state = bound(base)
    review_id = _core_approved(ws)
    started = console.start_run(ws, review_id)
    assert started.code == records.CONSOLE_RUN_ANSWERED, started.code
    run_id = started.value["envelope"]["run_id"]
    assert type(run_id) is str
    return handler, ws, state, run_id


def _get(handler, path: str) -> tuple[int, list[tuple[str, str]], str]:
    status, headers, body = parse_response(drive(handler, request_bytes("GET", path)))
    return status, headers, body.decode("utf-8")


def _digest_listing(ws: console.Workspace) -> list[tuple[str, str]]:
    """The relative path and sha256 of every file under the workspace root, sorted."""
    return sorted(
        (path.relative_to(ws.root).as_posix(), hashlib.sha256(path.read_bytes()).hexdigest())
        for path in ws.root.rglob("*")
        if path.is_file()
    )


def _run_directory(ws: console.Workspace, run_id: str) -> Path:
    return ws.store / store.RUNS_DIRECTORY_NAME / run_id


def _unseal(ws: console.Workspace, run_id: str) -> None:
    """The run as a crash after EVALUATING leaves it: no terminal, no package, no SEALED event."""
    directory = _run_directory(ws, run_id)
    (directory / store.TERMINAL_FILE_NAME).unlink()
    (directory / store.PACKAGE_FILE_NAME).unlink()
    (directory / store.EVENTS_DIRECTORY_NAME / "0007-SEALED.json").unlink()


def _manifest_controls(ws: console.Workspace, run_id: str) -> list[str]:
    found = console.read_run_records(ws, run_id)
    assert found.code == records.CONSOLE_OK
    return list(json.loads(found.value.manifest)["control_ids"])


def _edited(mutate):
    """A bytes-to-bytes plant: parse, mutate the document in place, re-serialise canonically."""

    def edit(raw: bytes) -> bytes:
        document = json.loads(raw)
        mutate(document)
        return chain.record_bytes(document)

    return edit


def _planted_bytes(found, mutate_package=None, mutate_terminal=None) -> tuple[bytes, bytes]:
    """The run's package and terminal with the plants applied; the terminal's package digest is
    recomputed whenever the package changes, in the run service's canonical form."""
    package = found.package
    terminal = found.terminal
    if mutate_package is not None:
        package = mutate_package(package)
        document = json.loads(terminal)
        document["package_sha256"] = chain.sha256_hex(package)
        terminal = chain.record_bytes(document)
    if mutate_terminal is not None:
        terminal = mutate_terminal(terminal)
    return package, terminal


def _store_plant(monkeypatch, found, mutate_package=None, mutate_terminal=None):
    """Install an in-memory pass-through on `store.read_sealed_files` that returns the real
    run's bytes with the plants applied (Disclosure 5); returns the planted (package, terminal)."""
    package, terminal = _planted_bytes(found, mutate_package, mutate_terminal)
    real = store.read_sealed_files

    def planted(*arguments, **keywords):
        real(*arguments, **keywords)
        return package, terminal

    monkeypatch.setattr(store, "read_sealed_files", planted)
    return package, terminal


def plant_and_assert(code: str, package, manifest, terminal, events, fixture) -> None:
    """The real `read_model.build_results` refuses the planted bytes with exactly `code`."""
    with pytest.raises(REFUSALS) as raised:
        read_model.build_results(
            package=package,
            manifest=manifest,
            terminal=terminal,
            events=events,
            fixture_manifest=fixture,
        )
    assert raised.value.code == code


def _raiser(error: Exception):
    def raise_it(*_arguments, **_keywords):
        raise error

    return raise_it


def _coded(body: str, code: str, run_id: str | None) -> None:
    """The coded-refusal view: the code, its fixed explanation, the label and the two links."""
    assert code in body, code
    assert pages.escape(views.explanation(code)) in body, code
    assert pages.escape(labels.RUN_LABEL_FIXTURE) in body
    if run_id is not None:
        assert 'href="/runs/' + run_id + '"' in body
    assert 'href="/runs"' in body


def _drop_last_accounting(document: dict) -> None:
    document["control_accounting"].pop()


def _no_citation(document: dict) -> None:
    document["controls"][0]["cited_records"] = []


def _bogus_source(document: dict) -> None:
    document["controls"][0]["evaluator_output"]["applicability_source"] = BOGUS_SOURCE


def _unreadable(_raw: bytes) -> bytes:
    return UNREADABLE


# (code, package mutator, terminal mutator): the in-memory store plants of the map.
STORE_PLANTS: Final[tuple[tuple[str, object, object], ...]] = (
    (read_model.READ_RECORDS_UNREADABLE, None, _unreadable),
    (read_model.READ_CONTROL_SET_DIFFERS, None, _edited(_drop_last_accounting)),
    (labels.ORIGIN_NO_EVIDENCE_CITED, _edited(_no_citation), None),
    (semantics.UNKNOWN_TOKEN_CODE, _edited(_bogus_source), None),
)


def _planted_answers(monkeypatch, handler, ws, run_id: str) -> list[tuple[str, str, int, str]]:
    """Each non-CITATION, non-REPORT plant of the map driven through its route; returns
    (code, run id linked, status, body). Each store plant is proved at build_results first."""
    found = console.read_run_records(ws, run_id).value
    first = json.loads(found.manifest)["control_ids"][0]
    answers: list[tuple[str, str, int, str]] = []

    for code, mutate_package, mutate_terminal in STORE_PLANTS:
        package, terminal = _planted_bytes(found, mutate_package, mutate_terminal)
        plant_and_assert(code, package, found.manifest, terminal, found.events, found.fixture)
        _store_plant(monkeypatch, found, mutate_package, mutate_terminal)
        status, _headers, body = _get(handler, "/runs/" + run_id + "/results")
        answers.append((code, run_id, status, body))
        monkeypatch.undo()

    # Injection: the origin mapping refuses (ORIGIN_FIXTURE_NOT_BOUND), on Control Detail.
    monkeypatch.setattr(
        labels,
        "cited_record_origins",
        _raiser(labels.LabelRefused(labels.ORIGIN_FIXTURE_NOT_BOUND, PLANT_DETAIL)),
    )
    status, _headers, body = _get(handler, "/runs/" + run_id + "/controls/" + first)
    answers.append((labels.ORIGIN_FIXTURE_NOT_BOUND, run_id, status, body))
    monkeypatch.undo()

    # Injection: the read model refuses with the LABEL class.
    monkeypatch.setattr(
        read_model,
        "build_results",
        _raiser(labels.LabelRefused(labels.LABEL_CONSUMPTION_TARGET_DIFFERS, PLANT_DETAIL)),
    )
    status, _headers, body = _get(handler, "/runs/" + run_id + "/results")
    answers.append((labels.LABEL_CONSUMPTION_TARGET_DIFFERS, run_id, status, body))
    monkeypatch.undo()

    # Injection: the results carry a run label that is not the fixture-run label.
    real_build = read_model.build_results

    def unmatched(**keywords):
        results = real_build(**keywords)
        results["run"]["run_label"]["case"] = UNMATCHED_CASE
        return results

    monkeypatch.setattr(read_model, "build_results", unmatched)
    status, _headers, body = _get(handler, "/runs/" + run_id + "/results")
    answers.append((records.CONSOLE_RUN_NOT_FIXTURE, run_id, status, body))
    monkeypatch.undo()

    # On disk, in the tempfile store: the real run copied under another well-formed id.
    shutil.copytree(_run_directory(ws, run_id), _run_directory(ws, COPIED_RUN_ID))
    status, _headers, body = _get(handler, "/runs/" + COPIED_RUN_ID)
    answers.append((store.STORE_LOG_NOT_INTACT, COPIED_RUN_ID, status, body))
    return answers


# ---------------------------------------------------------------------------------------------
# SC1, D90-05, D90-08: the four screens over a real run
# ---------------------------------------------------------------------------------------------


def test_every_inspection_screen_shows_the_fixture_label() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        status_read = console.run_status(ws, run_id)
        assert status_read.code == records.CONSOLE_OK
        manifest = status_read.value["manifest"]
        controls = _manifest_controls(ws, run_id)
        assert len(controls) == 21
        paths = (
            "/runs",
            "/runs/" + run_id,
            "/runs/" + run_id + "/results",
            "/runs/" + run_id + "/controls/" + controls[0],
        )
        bodies: dict[str, str] = {}
        for path in paths:
            status, headers, body = _get(handler, path)
            assert status == 200, path
            assert header_values(headers, "Content-Type") == [HTML_TYPE], path
            assert pages.escape(labels.RUN_LABEL_FIXTURE) in body, path
            for name, value in server.SECURITY_HEADERS:
                assert header_values(headers, name) == [value], (path, name)
            bodies[path] = body
        results_page = bodies[paths[2]]
        for control_id in controls:
            assert 'href="/runs/' + run_id + "/controls/" + control_id + '"' in results_page
        status_page = bodies[paths[1]]
        assert pages.escape(manifest["target_repository"]) in status_page
        assert pages.escape(manifest["commit_sha"]) in status_page
        assert ">21<" in status_page
        assert 'href="/runs/' + run_id + '"' in bodies[paths[0]]


def test_the_runs_index_lists_every_run_and_refused_rows_by_code() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        runs = ws.store / store.RUNS_DIRECTORY_NAME
        (runs / EMPTY_RUN_ID).mkdir()
        shutil.copytree(runs / run_id, runs / COPIED_RUN_ID)
        (runs / "junk-dir").mkdir()

        status, _headers, body = _get(handler, "/runs")
        assert status == 200
        rows = body.split("<li>")[1:]

        def row_of(listed: str) -> str:
            found = [row for row in rows if 'href="/runs/' + listed + '"' in row]
            assert len(found) == 1, listed
            return found[0]

        assert store.STORE_RUN_ABSENT not in row_of(run_id)
        assert store.STORE_RUN_ABSENT in row_of(EMPTY_RUN_ID)
        assert store.STORE_LOG_NOT_INTACT in row_of(COPIED_RUN_ID)
        assert pages.escape(views.NOT_A_RUN_TEXT) in body
        assert "junk-dir" not in body
        assert len(rows) == 4

        status, _headers, body = _get(handler, "/runs/" + EMPTY_RUN_ID)
        assert status == 404
        assert records.CONSOLE_RUN_UNKNOWN in body


def test_a_malformed_run_or_control_id_never_reaches_the_store(monkeypatch) -> None:
    calls: dict[str, list] = {"read_run": [], "read_sealed_files": []}

    def through(target: str, real):
        def record(*arguments, **keywords):
            calls[target].append(keywords)
            return real(*arguments, **keywords)

        return record

    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state, run_id = _sealed(base)
        monkeypatch.setattr(store, "read_run", through("read_run", store.read_run))
        monkeypatch.setattr(
            store, "read_sealed_files", through("read_sealed_files", store.read_sealed_files)
        )
        status, _headers, body = _get(handler, "/runs/" + ABSENT_RUN_ID)
        assert status == 404
        assert records.CONSOLE_RUN_UNKNOWN in body
        assert len(calls["read_run"]) >= 1
        calls["read_run"].clear()
        calls["read_sealed_files"].clear()
        for path in (
            "/runs/SVC-xyz",
            "/runs/SVC-" + "A" * 64,
            "/runs/..%2Fx",
            "/runs/" + run_id + "/controls/EMS-CTRL-1",
            "/runs/" + run_id + "/controls/x",
            "/runs/" + run_id + "/results/extra",
        ):
            status, _headers, body = _get(handler, path)
            assert status == 404, path
            assert pages.CONSOLE_ROUTE_UNKNOWN in body, path
            for echo in ("xyz", "EMS-CTRL-1", "extra"):
                assert echo not in body, (path, echo)
        assert calls == {"read_run": [], "read_sealed_files": []}


def test_a_control_id_outside_the_manifest_is_refused_without_echo() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state, run_id = _sealed(base)
        status, _headers, body = _get(handler, "/runs/" + run_id + "/controls/EMS-CTRL-999")
        assert status == 404
        assert records.CONSOLE_CONTROL_UNKNOWN in body
        assert "EMS-CTRL-999" not in body
        _coded(body, records.CONSOLE_CONTROL_UNKNOWN, run_id)


def test_no_inspection_get_changes_state() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        first = _manifest_controls(ws, run_id)[0]
        before = _digest_listing(ws)
        for path, expected in (
            ("/runs", 200),
            ("/runs/" + run_id, 200),
            ("/runs/" + run_id + "/results", 200),
            ("/runs/" + run_id + "/controls/" + first, 200),
            ("/runs/" + ABSENT_RUN_ID, 404),
        ):
            status, _headers, _body = _get(handler, path)
            assert status == expected, path
        assert _digest_listing(ws) == before


def test_an_unsealed_run_shows_status_and_refuses_the_rest() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        first = _manifest_controls(ws, run_id)[0]
        manifest = console.run_status(ws, run_id).value["manifest"]
        _unseal(ws, run_id)

        status, _headers, body = _get(handler, "/runs/" + run_id)
        assert status == 200
        for state in UNSEALED_STATES:
            assert "<li>" + state + "</li>" in body, state
        assert "0007 SEALED" not in body
        assert records.CONSOLE_RUN_NOT_SEALED in body
        assert pages.escape(manifest["target_repository"]) in body
        assert pages.escape(manifest["commit_sha"]) in body
        assert ">21<" in body
        assert pages.escape(labels.RUN_LABEL_FIXTURE) in body

        for path in ("/runs/" + run_id + "/results", "/runs/" + run_id + "/controls/" + first):
            status, _headers, body = _get(handler, path)
            assert status == 409, path
            _coded(body, records.CONSOLE_RUN_NOT_SEALED, run_id)


# ---------------------------------------------------------------------------------------------
# SC2, D90-10: planted refusals and the coded-refusal view
# ---------------------------------------------------------------------------------------------


def test_each_store_plant_reaches_its_intended_code() -> None:
    with tempfile.TemporaryDirectory() as base:
        _handler, ws, _state, run_id = _sealed(base)
        found = console.read_run_records(ws, run_id).value
        assert found.terminal is not None and found.package is not None
        for code, mutate_package, mutate_terminal in STORE_PLANTS:
            package, terminal = _planted_bytes(found, mutate_package, mutate_terminal)
            plant_and_assert(code, package, found.manifest, terminal, found.events, found.fixture)

        package_path = citations.store_citation(run_id, "package.json").split("#", 1)[0]
        out_of_range = citations.store_citation(run_id, "package.json", "controls", 999)
        cases = (
            (out_of_range, {package_path: found.package}, citations.CITATION_POINTER_INVALID),
            (out_of_range, {}, citations.CITATION_NOT_IN_RUN_RECORDS),
            (out_of_range, {package_path: UNREADABLE}, citations.CITATION_RECORD_UNREADABLE),
            (package_path, {package_path: found.package}, citations.CITATION_FORM_INVALID),
        )
        for citation, run_records, code in cases:
            with pytest.raises(citations.CitationRefused) as raised:
                citations.resolve_store_citation(citation, run_records)
            assert raised.value.code == code


def test_every_planted_refusal_renders_the_coded_view(monkeypatch) -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        answers = _planted_answers(monkeypatch, handler, ws, run_id)
        assert [code for code, _run, _status, _body in answers] == [
            read_model.READ_RECORDS_UNREADABLE,
            read_model.READ_CONTROL_SET_DIFFERS,
            labels.ORIGIN_NO_EVIDENCE_CITED,
            semantics.UNKNOWN_TOKEN_CODE,
            labels.ORIGIN_FIXTURE_NOT_BOUND,
            labels.LABEL_CONSUMPTION_TARGET_DIFFERS,
            records.CONSOLE_RUN_NOT_FIXTURE,
            store.STORE_LOG_NOT_INTACT,
        ]
        for code, linked, status, body in answers:
            assert status == 409, code
            _coded(body, code, linked)


def test_the_coded_view_echoes_nothing_from_the_store(monkeypatch) -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        answers = _planted_answers(monkeypatch, handler, ws, run_id)
        assert len(answers) == 8
        for code, _linked, status, body in answers:
            assert status == 409, code
            assert code in body, code
            for needle in (
                str(ws.root),
                str(ws.store),
                UNREADABLE.decode("ascii"),
                BOGUS_SOURCE,
                PLANT_DETAIL,
                UNMATCHED_CASE,
                "error ",
                "Traceback",
            ):
                assert needle not in body, (code, needle)


def test_control_detail_resolves_each_citation_over_http(monkeypatch) -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        chosen = None
        for control_id in _manifest_controls(ws, run_id):
            detail = console.control_detail(ws, run_id, control_id)
            assert detail.code == records.CONSOLE_OK
            if len(detail.value["citations"]) >= 2:
                chosen = (control_id, detail.value["citations"])
                break
        assert chosen is not None
        control_id, entries = chosen
        path = "/runs/" + run_id + "/controls/" + control_id

        status, _headers, body = _get(handler, path)
        assert status == 200
        for entry in entries:
            assert entry["code"] is None
            assert pages.escape(entry["citation"]) in body
            assert pages.escape(entry["origin"]) in body
            assert pages.escape(entry["value"]["evidence_record_id"]) in body
        assert citations.CITATION_POINTER_INVALID not in body

        real = citations.resolve_store_citation
        calls: list[str] = []

        def first_refused(citation, run_records):
            calls.append(citation)
            if len(calls) == 1:
                raise citations.CitationRefused(citations.CITATION_POINTER_INVALID, PLANT_DETAIL)
            return real(citation, run_records)

        monkeypatch.setattr(citations, "resolve_store_citation", first_refused)
        status, _headers, body = _get(handler, path)
        assert status == 200
        assert citations.CITATION_POINTER_INVALID in body
        assert pages.escape(views.explanation(citations.CITATION_POINTER_INVALID)) in body
        assert PLANT_DETAIL not in body
        for entry in entries:
            assert pages.escape(entry["citation"]) in body
        for entry in entries[1:]:
            assert pages.escape(entry["value"]["evidence_record_id"]) in body
        assert len(calls) == len(entries)


def test_the_route_shape_check_is_load_bearing(monkeypatch, capsys) -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state, run_id = _sealed(base)

        def answers(path: str, code: str) -> None:
            _status, _headers, body = _get(handler, path)
            assert code in body, (path, code)

        def armed() -> None:
            answers("/runs/" + ABSENT_RUN_ID, records.CONSOLE_RUN_UNKNOWN)
            answers("/runs/SVC-xyz", pages.CONSOLE_ROUTE_UNKNOWN)
            answers("/runs/" + run_id + "/controls/EMS-CTRL-1", pages.CONSOLE_ROUTE_UNKNOWN)

        armed()

        monkeypatch.setattr(server, "_RUN_ROUTE_PATTERN", "/runs/([^/]+)(/results)?")
        with pytest.raises(AssertionError):
            answers("/runs/SVC-xyz", pages.CONSOLE_ROUTE_UNKNOWN)
        _red(capsys, "route_shape")
        monkeypatch.undo()

        loose = "/runs/(" + citations.RUN_ID_PATTERN + ")" + "/controls/([^/]+)"
        monkeypatch.setattr(server, "_CONTROL_ROUTE_PATTERN", loose)
        with pytest.raises(AssertionError):
            answers("/runs/" + run_id + "/controls/EMS-CTRL-1", pages.CONSOLE_ROUTE_UNKNOWN)
        _red(capsys, "control_route_shape")
        monkeypatch.undo()

        armed()


def test_a_token_redirect_to_an_inspection_path_keeps_the_path() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        first = _manifest_controls(ws, run_id)[0]
        for path in (
            "/runs/" + run_id + "/results",
            "/runs",
            "/runs/" + run_id,
            "/runs/" + run_id + "/controls/" + first,
        ):
            raw = request_bytes("GET", path + "?token=" + TOKEN, token=None)
            status, headers, _body = parse_response(drive(handler, raw))
            assert status == 303, path
            assert header_values(headers, "Location") == [path], path


# ---------------------------------------------------------------------------------------------
# Phase 90 plan 09: the ledger run link (D90-06), the Start redirect (D90-07) and the export
# downloads (D90-11, D90-12, D90-13)
# ---------------------------------------------------------------------------------------------

MARKDOWN_TYPE: Final[str] = "text/markdown; charset=utf-8"
JSON_TYPE: Final[str] = "application/json"
REPORT_DISPOSITION: Final[str] = 'attachment; filename="report.md"'
RESULTS_DISPOSITION: Final[str] = 'attachment; filename="results.json"'
DOT_RUN_ID: Final[str] = "../x"
MISMATCH_LINES: Final[tuple[str, str]] = ("LINE-ONE-PLANT", "LINE-TWO-PLANT")
# CR90G2-IN-02 (D92-06): the exact adjacent pair `pages._definitions` renders for the count.
MISMATCH_PAIR: Final[str] = "<dt>Mismatched claims</dt>\n<dd>2</dd>"
PLANTED_REPORT_FAILURE: Final[str] = "planted report failure"
WRITE_MODE_CHARACTERS: Final[str] = "wax+"
WRITE_FLAGS: Final[int] = os.O_WRONLY | os.O_RDWR | os.O_CREAT
BACKTICK: Final[str] = "`"


class _EnvelopeMain:
    """A stand-in for `entry.main` shaped like `_StubMain`: it records the argv, writes one
    envelope line built from `entry.ENVELOPE_KEYS` carrying the chosen run id, and returns 0.
    It executes nothing."""

    def __init__(self, run_id: object) -> None:
        self.run_id = run_id
        self.calls: list[list[str]] = []

    def __call__(self, argv):
        self.calls.append(list(argv))
        envelope = {key: None for key in entry.ENVELOPE_KEYS}
        envelope["run_id"] = self.run_id
        sys.stdout.write(json.dumps(envelope) + "\n")
        return 0


def _review_path(review_id: str, action: str) -> str:
    return "/reviews/" + review_id + "/" + action


def _export_path(run_id: str, leaf: str = "") -> str:
    return "/runs/" + run_id + "/export" + leaf


def _raw_get(handler, path: str) -> tuple[int, list[tuple[str, str]], bytes]:
    return parse_response(drive(handler, request_bytes("GET", path)))


def _ledger_run_id(ws: console.Workspace, review_id: str) -> str:
    """The review's run id from the store ledger entry, through the core (D90-06)."""
    found = console.review_run_id(ws, review_id)
    assert found.code == records.CONSOLE_OK, found.code
    assert type(found.value) is str
    return found.value


def _started(ws: console.Workspace) -> tuple[str, str]:
    """An approved review started for real through the core; returns (review_id, run_id)."""
    review_id = _core_approved(ws)
    started = console.start_run(ws, review_id)
    assert started.code == records.CONSOLE_RUN_ANSWERED, started.code
    run_id = _ledger_run_id(ws, review_id)
    assert run_id == started.value["envelope"]["run_id"]
    return review_id, run_id


def _headers_once(headers: list[tuple[str, str]]) -> None:
    for name, value in server.SECURITY_HEADERS:
        assert header_values(headers, name) == [value], name


class _WriteSpy:
    """Pass-through wrappers on `builtins.open`, `io.open`, `pathlib.Path.open` and `os.open` that
    record every call opening a file for writing (Disclosure 7)."""

    def __init__(self) -> None:
        self.writes: list[str] = []

    def _note_mode(self, file: object, mode: object) -> None:
        if type(mode) is str and any(flag in mode for flag in WRITE_MODE_CHARACTERS):
            self.writes.append(str(file) + " " + mode)

    def install(self, monkeypatch) -> None:
        real_open = builtins.open
        real_path_open = Path.open
        real_os_open = os.open
        spy = self

        def spied_open(file, mode="r", *arguments, **keywords):
            spy._note_mode(file, mode)
            return real_open(file, mode, *arguments, **keywords)

        def spied_path_open(path, mode="r", *arguments, **keywords):
            spy._note_mode(path, mode)
            return real_path_open(path, mode, *arguments, **keywords)

        def spied_os_open(path, flags, *arguments, **keywords):
            if flags & WRITE_FLAGS:
                spy.writes.append(str(path) + " flags " + str(flags))
            return real_os_open(path, flags, *arguments, **keywords)

        monkeypatch.setattr(builtins, "open", spied_open)
        monkeypatch.setattr(io, "open", spied_open)
        monkeypatch.setattr(Path, "open", spied_path_open)
        monkeypatch.setattr(os, "open", spied_os_open)


def _backtick_statement(document: dict) -> None:
    document["fixture_statement"] = document["fixture_statement"] + BACKTICK


def test_the_authorize_page_links_to_its_run_from_the_ledger() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_approved(ws)
        status, _headers, body = _get(handler, _review_path(review_id, "authorize"))
        assert status == 200
        assert pages.escape(pages.RUN_NOT_STARTED_TEXT) in body
        assert 'href="/runs/' not in body

        started = console.start_run(ws, review_id)
        assert started.code == records.CONSOLE_RUN_ANSWERED, started.code
        run_id = _ledger_run_id(ws, review_id)
        status, _headers, body = _get(handler, _review_path(review_id, "authorize"))
        assert status == 200
        assert 'href="/runs/' + run_id + '"' in body
        assert pages.escape(pages.RUN_NOT_STARTED_TEXT) not in body


def test_a_review_links_to_its_run_after_a_restart() -> None:
    with tempfile.TemporaryDirectory() as base:
        _handler, ws, state = bound(base)
        review_id, run_id = _started(ws)
        restarted = server.ConsoleState(ws, TOKEN)
        restarted.port = state.port
        fresh = server.make_handler(restarted)
        status, _headers, body = _get(fresh, _review_path(review_id, "authorize"))
        assert status == 200
        assert 'href="/runs/' + run_id + '"' in body
        status, _headers, body = _get(fresh, _review_path(review_id, "result"))
        assert status == 200
        assert 'href="/runs/' + run_id + '"' in body
        assert pages.escape(pages.NO_RESULT_TEXT) in body


def test_a_start_with_a_run_id_redirects_to_run_status() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, state = bound(base)
        review_id = _core_approved(ws)
        status, headers, _body = post(handler, _review_path(review_id, "start"))
        assert status == 303
        run_id = _ledger_run_id(ws, review_id)
        assert location(headers) == "/runs/" + run_id
        assert state.results[review_id] == (records.CONSOLE_RUN_ANSWERED, 0, run_id)
        status, _headers, _body = _get(handler, location(headers))
        assert status == 200


def test_the_ledger_run_line_explains_a_refused_ledger_read(monkeypatch) -> None:
    """CR90-IN-06 (D91-11): a refused ledger read shows its code's fixed explanation beside the
    Run line on the Authorization and Start result pages; the not-started text is not explained."""
    explained = pages.escape(views.STORE_EXPLANATIONS[store.STORE_LEDGER_NOT_INTACT])
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_approved(ws)
        status, _headers, body = _get(handler, _review_path(review_id, "authorize"))
        assert status == 200
        assert pages.escape(pages.RUN_NOT_STARTED_TEXT) in body
        assert explained not in body
        assert pages.escape(views.FALLBACK_TEXT) not in body

        monkeypatch.setattr(
            store,
            "read_consumption",
            _raiser(store.StoreRefusedError(store.STORE_LEDGER_NOT_INTACT)),
        )
        for action in ("authorize", "result"):
            status, _headers, body = _get(handler, _review_path(review_id, action))
            assert status == 200, action
            assert store.STORE_LEDGER_NOT_INTACT in body, action
            assert explained in body, action
        monkeypatch.undo()


def test_run_status_links_back_to_the_held_start_result(monkeypatch) -> None:
    """CR90-IN-09 (D91-11): after a Start redirect, Run Status links to the start result this
    launch holds for that run, on its 200 answer and on its 409 coded view."""
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_approved(ws)
        status, headers, _body = post(handler, _review_path(review_id, "start"))
        assert status == 303
        result_link = 'href="' + _review_path(review_id, "result") + '"'
        status, _headers, body = _get(handler, location(headers))
        assert status == 200
        assert result_link in body

        monkeypatch.setattr(
            store, "read_run", _raiser(store.StoreRefusedError(store.STORE_LOG_NOT_INTACT))
        )
        status, _headers, body = _get(handler, location(headers))
        assert status == 409
        assert store.STORE_LOG_NOT_INTACT in body
        assert result_link in body
        monkeypatch.undo()


def test_run_status_does_not_link_another_runs_held_start_result(monkeypatch) -> None:
    """CR91-WR-02 (D92-04): after review A's start is held, Run Status of a second run B links
    no start result, on its 200 answer and on its 409 coded view, while Run Status of A still
    links A's held result."""
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_a = _core_approved(ws)
        status, headers, _body = post(handler, _review_path(review_a, "start"))
        assert status == 303
        run_a_path = location(headers)
        _review_b, run_b = _started(ws)
        run_b_path = server.route_path("run_status", run_b)
        assert run_b_path != run_a_path

        status, _headers, body = _get(handler, run_b_path)
        assert status == 200
        assert '/result"' not in body
        status, _headers, body = _get(handler, run_a_path)
        assert status == 200
        assert 'href="' + _review_path(review_a, "result") + '"' in body

        with monkeypatch.context() as patch:
            patch.setattr(
                store, "read_run", _raiser(store.StoreRefusedError(store.STORE_LOG_NOT_INTACT))
            )
            status, _headers, body = _get(handler, run_b_path)
            assert status == 409
            assert store.STORE_LOG_NOT_INTACT in body
            assert '/result"' not in body


def _first_held_result_path(state, run_id):
    """Mutant of `server._held_result_path`: the first held result, whatever its run id."""
    return server.route_path("result", next(iter(state.results)))


def _unfiltered_held_result_path(state, run_id):
    """Mutant of `server._held_result_path`: its filter without the run-id equality."""
    with state.results_lock:
        held = [
            review_id
            for review_id, outcome in state.results.items()
            if type(outcome) is tuple and len(outcome) == 3
        ]
    if not held:
        return None
    return server.route_path("result", held[-1])


def test_the_held_result_run_filter_is_load_bearing(monkeypatch, capsys) -> None:
    """CR91-WR-02 (D92-04): either in-memory mutant of `server._held_result_path` links A's held
    result on Run Status of B, so the Run Status negative test turns red."""
    for label, mutant in (
        ("held_result_run_status_first_held", _first_held_result_path),
        ("held_result_run_status_unfiltered", _unfiltered_held_result_path),
    ):
        monkeypatch.setattr(server, "_held_result_path", mutant)
        with pytest.raises(AssertionError):
            test_run_status_does_not_link_another_runs_held_start_result(monkeypatch)
        _red(capsys, label)
        monkeypatch.undo()
    test_run_status_does_not_link_another_runs_held_start_result(monkeypatch)


def test_a_start_without_a_run_id_keeps_the_result_page_with_a_runs_link(
    monkeypatch, capsys
) -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)

        monkeypatch.setattr(entry, "main", _MalformedMain())
        review_id = _core_approved(ws)
        status, headers, _body = post(handler, _review_path(review_id, "start"))
        assert status == 303
        assert location(headers) == _review_path(review_id, "result")
        status, _headers, body = _get(handler, _review_path(review_id, "result"))
        assert status == 200
        assert records.CONSOLE_ENVELOPE_MALFORMED in body
        assert ">7<" in body
        assert pages.escape(pages.RUN_LISTING_POINTER) in body
        assert 'href="/runs"' in body
        monkeypatch.undo()

        def dot_start_location() -> tuple[str, str]:
            monkeypatch.setattr(entry, "main", _EnvelopeMain(DOT_RUN_ID))
            dotted = _core_approved(ws)
            status, headers, _body = post(handler, _review_path(dotted, "start"))
            assert status == 303
            return location(headers), _review_path(dotted, "result")

        def armed() -> None:
            shown, expected = dot_start_location()
            assert shown == expected

        armed()
        monkeypatch.undo()

        monkeypatch.setattr(server, "_redirect_run_id", server._run_id_of)
        with pytest.raises(AssertionError):
            armed()
        _red(capsys, "redirect_shape")
        monkeypatch.undo()

        armed()


def test_the_export_page_offers_two_downloads() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        status, _headers, body = _get(handler, _export_path(run_id))
        assert status == 200
        assert pages.escape(labels.RUN_LABEL_FIXTURE) in body
        report_href = 'href="' + _export_path(run_id, "/report.md") + '"'
        results_href = 'href="' + _export_path(run_id, "/results.json") + '"'
        assert body.count(report_href) == 1
        assert body.count(results_href) == 1
        assert body.count('href="' + _export_path(run_id, "/")) == 2

        _unseal(ws, run_id)
        status, _headers, body = _get(handler, _export_path(run_id))
        assert status == 409
        _coded(body, records.CONSOLE_RUN_NOT_SEALED, run_id)


def test_the_downloads_are_served_unaltered_with_attachment_headers() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, state, run_id = _sealed(base)
        status, headers, body = _raw_get(handler, _export_path(run_id, "/report.md"))
        assert status == 200
        expected = console.report_download(ws, run_id, real_root=state.real_root)
        assert expected.code == records.CONSOLE_OK
        assert body == expected.value.encode("utf-8")
        assert header_values(headers, "Content-Type") == [MARKDOWN_TYPE]
        assert header_values(headers, "Content-Disposition") == [REPORT_DISPOSITION]
        _headers_once(headers)

        status, headers, body = _raw_get(handler, _export_path(run_id, "/results.json"))
        assert status == 200
        expected = console.results_download(ws, run_id, real_root=state.real_root)
        assert expected.code == records.CONSOLE_OK
        assert body == expected.value
        assert header_values(headers, "Content-Type") == [JSON_TYPE]
        assert header_values(headers, "Content-Disposition") == [RESULTS_DISPOSITION]
        _headers_once(headers)

        status, _headers, again = _raw_get(handler, _export_path(run_id, "/results.json"))
        assert status == 200
        assert again == body


def test_no_file_is_written_during_a_download(monkeypatch) -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        before = _digest_listing(ws)
        spy = _WriteSpy()
        spy.install(monkeypatch)
        Path(base, "control.txt").write_text("x", encoding="ascii")
        assert spy.writes != []
        spy.writes.clear()

        for leaf in ("/report.md", "/results.json"):
            status, _headers, _body = _raw_get(handler, _export_path(run_id, leaf))
            assert status == 200, leaf
        assert spy.writes == []
        monkeypatch.undo()
        assert _digest_listing(ws) == before


def test_a_claim_mismatch_refuses_only_the_report_download(monkeypatch) -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state, run_id = _sealed(base)
        monkeypatch.setattr(report, "claim_mismatches", lambda *_a, **_k: list(MISMATCH_LINES))
        status, _headers, body = _get(handler, _export_path(run_id, "/report.md"))
        assert status == 409
        _coded(body, records.CONSOLE_REPORT_MISMATCH, run_id)
        assert ">2<" in body
        for line in MISMATCH_LINES:
            assert line not in body, line
        status, _headers, _body = _raw_get(handler, _export_path(run_id, "/results.json"))
        assert status == 200


def test_a_report_refusal_renders_the_coded_view(monkeypatch) -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        found = console.read_run_records(ws, run_id).value
        mutate = _edited(_backtick_statement)
        package, terminal = _planted_bytes(found, mutate)
        built = read_model.build_results(
            package=package,
            manifest=found.manifest,
            terminal=terminal,
            events=found.events,
            fixture_manifest=found.fixture,
        )
        assert type(built) is dict
        with pytest.raises(report.ReportRefused) as raised:
            report.render_report(
                package=package,
                manifest=found.manifest,
                terminal=terminal,
                events=found.events,
                fixture_manifest=found.fixture,
            )
        assert raised.value.code == report.REPORT_VALUE_UNSAFE

        _store_plant(monkeypatch, found, mutate)
        status, _headers, body = _get(handler, _export_path(run_id, "/report.md"))
        assert status == 409
        _coded(body, report.REPORT_VALUE_UNSAFE, run_id)
        assert BACKTICK not in body
        status, _headers, _body = _raw_get(handler, _export_path(run_id, "/results.json"))
        assert status == 200


# ---------------------------------------------------------------------------------------------
# Phase 90 plan 10 (R90-C1): CR90-WR-01 and CR90-WR-02
# ---------------------------------------------------------------------------------------------


def _install_unmatched_label(monkeypatch) -> None:
    """An in-memory pass-through on `read_model.build_results` whose results carry a run label
    that is not the fixture-run label (Disclosure 4)."""
    real_build = read_model.build_results

    def unmatched(**keywords):
        results = real_build(**keywords)
        results["run"]["run_label"]["case"] = UNMATCHED_CASE
        return results

    monkeypatch.setattr(read_model, "build_results", unmatched)


def test_the_export_page_refuses_when_the_results_step_refuses(monkeypatch) -> None:
    """CR90-WR-01 (D90-11, R90-C1): the Export page offers no download that would refuse."""
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        export = "/runs/" + run_id + "/export"
        status, _headers, body = _get(handler, export)
        assert status == 200
        assert 'href="/runs/' + run_id + '/export/report.md"' in body

        for plant in ("store", "label"):
            if plant == "store":
                code, mutate_package, mutate_terminal = STORE_PLANTS[1]
                assert code == read_model.READ_CONTROL_SET_DIFFERS
                found = console.read_run_records(ws, run_id).value
                package, terminal = _planted_bytes(found, mutate_package, mutate_terminal)
                plant_and_assert(
                    code, package, found.manifest, terminal, found.events, found.fixture
                )
                _store_plant(monkeypatch, found, mutate_package, mutate_terminal)
            else:
                _install_unmatched_label(monkeypatch)
                code = records.CONSOLE_RUN_NOT_FIXTURE
            precondition = console.run_status(ws, run_id)
            assert precondition.code == records.CONSOLE_OK
            assert precondition.value["sealed"] is True
            assert precondition.value["results_code"] == code

            status, _headers, body = _get(handler, export)
            assert status == 409, plant
            _coded(body, code, run_id)
            assert "/export/report.md" not in body
            assert "/export/results.json" not in body
            for leaf in ("/report.md", "/results.json"):
                status, _headers, body = _get(handler, export + leaf)
                assert status == 409, leaf
                assert code in body, leaf
            _status, _headers, body = _get(handler, "/runs/" + run_id)
            assert 'href="/runs/' + run_id + '/export"' not in body
            monkeypatch.undo()


def test_a_non_fixture_run_status_is_refused_without_its_manifest(monkeypatch) -> None:
    """CR90-WR-02 (D90-08, D90-10, R90-C1): a non-fixture run's manifest and events are not shown
    under the fixture-run label; any other results code stays inline (Disclosure 2)."""
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        path = "/runs/" + run_id
        manifest = console.run_status(ws, run_id).value["manifest"]
        needles = (
            "<dt>Target repository</dt>",
            "<dt>Commit</dt>",
            "Recorded events",
            pages.escape(manifest["commit_sha"]),
        )
        status, _headers, body = _get(handler, path)
        assert status == 200
        for needle in needles:
            assert needle in body, needle

        code, mutate_package, mutate_terminal = STORE_PLANTS[1]
        assert code == read_model.READ_CONTROL_SET_DIFFERS
        found = console.read_run_records(ws, run_id).value
        package, terminal = _planted_bytes(found, mutate_package, mutate_terminal)
        plant_and_assert(code, package, found.manifest, terminal, found.events, found.fixture)
        _store_plant(monkeypatch, found, mutate_package, mutate_terminal)
        status, _headers, body = _get(handler, path)
        assert status == 200
        assert code in body
        assert "<dt>Target repository</dt>" in body
        monkeypatch.undo()

        _install_unmatched_label(monkeypatch)
        assert console.run_status(ws, run_id).value["results_code"] == (
            records.CONSOLE_RUN_NOT_FIXTURE
        )
        status, _headers, body = _get(handler, path)
        assert status == 409
        _coded(body, records.CONSOLE_RUN_NOT_FIXTURE, None)
        assert 'href="/runs/' + run_id + '"' not in body  # CR90G-IN-01, ruled R91-F01 (a)
        for needle in needles:
            assert needle not in body, needle
        assert manifest["target_repository"] not in body
        assert UNMATCHED_CASE not in body
        monkeypatch.undo()


# ---------------------------------------------------------------------------------------------
# Phase 90 plan 11 (R90-C2, R90-C6): CR90G-WR-01
# ---------------------------------------------------------------------------------------------


def test_the_export_page_withholds_a_refused_report_link(monkeypatch) -> None:
    """CR90G-WR-01 (D90-11, D90-12; R90-C2 per R90-C6): when only the report step refuses, the
    Export page stays 200, shows the report code in place of the report link, and still offers
    results.json."""
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        export = _export_path(run_id)
        report_href = 'href="' + _export_path(run_id, "/report.md") + '"'
        results_href = 'href="' + _export_path(run_id, "/results.json") + '"'
        status, _headers, body = _get(handler, export)
        assert status == 200
        assert body.count(report_href) == 1

        found = console.read_run_records(ws, run_id).value
        mutate = _edited(_backtick_statement)
        package, terminal = _planted_bytes(found, mutate)
        built = read_model.build_results(
            package=package,
            manifest=found.manifest,
            terminal=terminal,
            events=found.events,
            fixture_manifest=found.fixture,
        )
        assert type(built) is dict
        with pytest.raises(report.ReportRefused) as raised:
            report.render_report(
                package=package,
                manifest=found.manifest,
                terminal=terminal,
                events=found.events,
                fixture_manifest=found.fixture,
            )
        assert raised.value.code == report.REPORT_VALUE_UNSAFE

        before = _digest_listing(ws)
        _store_plant(monkeypatch, found, mutate)
        precondition = console.run_status(ws, run_id)
        assert precondition.code == records.CONSOLE_OK
        assert precondition.value["sealed"] is True
        assert precondition.value["results_code"] == records.CONSOLE_OK
        assert console.report_download(ws, run_id).code == report.REPORT_VALUE_UNSAFE

        status, _headers, body = _get(handler, export)
        assert status == 200
        assert report_href not in body, "report link offered"
        assert "/export/report.md" not in body
        assert body.count(results_href) == 1
        _coded(body, report.REPORT_VALUE_UNSAFE, run_id)
        assert BACKTICK not in body

        status, _headers, raw = _raw_get(handler, _export_path(run_id, "/report.md"))
        assert status == 409
        assert report.REPORT_VALUE_UNSAFE in raw.decode("utf-8")
        status, _headers, _raw = _raw_get(handler, _export_path(run_id, "/results.json"))
        assert status == 200

        monkeypatch.undo()
        assert _digest_listing(ws) == before
        status, _headers, body = _get(handler, export)
        assert status == 200
        assert body.count(report_href) == 1


def test_the_export_page_shows_the_mismatch_count_in_place_of_the_report_link(
    monkeypatch,
) -> None:
    """CR90G-WR-01 (D90-12; R90-C2 per R90-C6): under a claim mismatch the Export page stays 200,
    shows the code and the mismatch count, never a line, in place of the report link, and still
    offers results.json."""
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state, run_id = _sealed(base)
        export = _export_path(run_id)
        report_href = 'href="' + _export_path(run_id, "/report.md") + '"'
        results_href = 'href="' + _export_path(run_id, "/results.json") + '"'
        status, _headers, body = _get(handler, export)
        assert status == 200
        assert body.count(report_href) == 1

        monkeypatch.setattr(report, "claim_mismatches", lambda *_a, **_k: list(MISMATCH_LINES))
        precondition = console.run_status(ws, run_id)
        assert precondition.code == records.CONSOLE_OK
        assert precondition.value["sealed"] is True
        assert precondition.value["results_code"] == records.CONSOLE_OK
        answer = console.report_download(ws, run_id)
        assert answer.code == records.CONSOLE_REPORT_MISMATCH
        assert answer.value == len(MISMATCH_LINES) == 2

        status, _headers, body = _get(handler, export)
        assert status == 200
        assert report_href not in body, "report link offered"
        assert "/export/report.md" not in body
        assert body.count(results_href) == 1
        _coded(body, records.CONSOLE_REPORT_MISMATCH, run_id)
        assert "<dt>Mismatched claims</dt>" in body
        assert ">2<" in body
        assert MISMATCH_PAIR in body  # CR90G2-IN-02 (D92-06): the count beside its term
        for line in MISMATCH_LINES:
            assert line not in body, line

        status, _headers, body = _get(handler, _export_path(run_id, "/report.md"))
        assert status == 409
        assert records.CONSOLE_REPORT_MISMATCH in body
        assert ">2<" in body
        assert MISMATCH_PAIR in body  # CR90G2-IN-02 (D92-06)
        for line in MISMATCH_LINES:
            assert line not in body, line
        status, _headers, _raw = _raw_get(handler, _export_path(run_id, "/results.json"))
        assert status == 200

        monkeypatch.undo()
        status, _headers, body = _get(handler, export)
        assert status == 200
        assert body.count(report_href) == 1


# ---------------------------------------------------------------------------------------------
# Phase 92 plan 04 (D92-06): CR91-IN-01, CR91-IN-02, CR90G2-IN-02
# ---------------------------------------------------------------------------------------------


def test_a_non_fixture_run_status_keeps_the_held_start_result_link(monkeypatch) -> None:
    """CR91-IN-01 (D92-06): after a Start redirect, the non-fixture Run Status refusal (409)
    still links to the start result this launch holds, and never to its own page (R91-F01 a)."""
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_approved(ws)
        status, headers, _body = post(handler, _review_path(review_id, "start"))
        assert status == 303
        run_path = location(headers)
        assert run_path == "/runs/" + _ledger_run_id(ws, review_id)
        result_link = 'href="' + _review_path(review_id, "result") + '"'

        with monkeypatch.context() as patch:
            _install_unmatched_label(patch)
            status, _headers, body = _get(handler, run_path)
            assert status == 409
            assert records.CONSOLE_RUN_NOT_FIXTURE in body
            assert result_link in body
            assert 'href="' + run_path + '"' not in body


def test_the_non_fixture_refusal_links_are_load_bearing(monkeypatch, capsys) -> None:
    """CR91-IN-01 (D92-06): an in-memory `server._refuse_view` that drops its `links` keyword
    turns the non-fixture Run Status test red."""
    real_refuse_view = server._refuse_view

    def linkless(handler, code, run_id, *, links=(), **keywords):
        return real_refuse_view(handler, code, run_id, **keywords)

    monkeypatch.setattr(server, "_refuse_view", linkless)
    with pytest.raises(AssertionError):
        test_a_non_fixture_run_status_keeps_the_held_start_result_link(monkeypatch)
    _red(capsys, "non_fixture_refusal_links")
    monkeypatch.undo()
    test_a_non_fixture_run_status_keeps_the_held_start_result_link(monkeypatch)


def test_the_start_result_page_explains_a_refused_ledger_read_after_a_start(monkeypatch) -> None:
    """CR91-IN-02 (D92-06): with a start result held, a refused ledger read on the Start result
    page shows its code's fixed explanation beside the Run line."""
    code = store.STORE_LEDGER_NOT_INTACT
    explanation = views.explanation(code)
    assert type(explanation) is str
    explained = pages.escape(explanation)
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        with monkeypatch.context() as patch:
            patch.setattr(entry, "main", _StubMain())
            review_id = _core_approved(ws)
            status, headers, _body = post(handler, _review_path(review_id, "start"))
            assert status == 303
            assert location(headers) == _review_path(review_id, "result")
            status, _headers, body = _get(handler, location(headers))
            assert status == 200
            assert "<dt>Result code</dt>" in body
            assert explained not in body

            patch.setattr(store, "read_consumption", _raiser(store.StoreRefusedError(code)))
            status, _headers, body = _get(handler, _review_path(review_id, "result"))
            assert status == 200
            assert "<dt>Result code</dt>" in body
            assert code in body
            assert explained in body


def test_the_start_result_explanation_is_load_bearing(monkeypatch, capsys) -> None:
    """CR91-IN-02 (D92-06): an in-memory `pages._run_line` that drops the explanation argument
    turns the Start result explanation test red."""
    real_run_line = pages._run_line

    def unexplained(run_link, run_note, run_explanation=None):
        return real_run_line(run_link, run_note)

    monkeypatch.setattr(pages, "_run_line", unexplained)
    with pytest.raises(AssertionError):
        test_the_start_result_page_explains_a_refused_ledger_read_after_a_start(monkeypatch)
    _red(capsys, "start_result_explanation")
    monkeypatch.undo()
    test_the_start_result_page_explains_a_refused_ledger_read_after_a_start(monkeypatch)


def test_the_export_page_withholds_the_report_on_a_generic_report_step_error(monkeypatch) -> None:
    """CR90G2-IN-02 (D92-06): a generic exception in the report step keeps the Export page 200,
    shows CONSOLE_STAGE_ERROR in place of the report link, never the exception text, and still
    offers results.json."""
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state, run_id = _sealed(base)
        export = _export_path(run_id)
        report_href = 'href="' + _export_path(run_id, "/report.md") + '"'
        results_href = 'href="' + _export_path(run_id, "/results.json") + '"'
        status, _headers, body = _get(handler, export)
        assert status == 200
        assert body.count(report_href) == 1

        with monkeypatch.context() as patch:
            patch.setattr(report, "render_report", _raiser(RuntimeError(PLANTED_REPORT_FAILURE)))
            status, _headers, body = _get(handler, export)
            assert status == 200
            assert records.CONSOLE_STAGE_ERROR in body
            assert PLANTED_REPORT_FAILURE not in body
            assert report_href not in body, "report link offered"
            assert body.count(results_href) == 1

        status, _headers, body = _get(handler, export)
        assert status == 200
        assert body.count(report_href) == 1
