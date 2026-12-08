"""The fixture renders of the DEMO-5 Markdown report (Phase 77, plan 02). Not a test file.

It builds the five Phase 76 fixture runs of tests/demo5_run_fixtures.py under the directory it
is given, plus a synthetic matching authorization record for the retained run, and renders each
run through `demo5_report.render_report`: six renders, `plain`, `retained`, `retained_matching`,
`partial`, `blocked` and `failed`. Each run's store-relative records map is read back through the
store's public readers (`read_run`, `read_sealed_files`) from the store root the fixture wrote,
never from the real repository root and never from any store outside the given directory. The
store root is held here and in the tests only; `demo5_report` never receives it.

It reads only in-repo files (through the fixture builders) and the records it wrote, and writes
only under the directory it is given, with `write_bytes`. Nothing outside the repository is read.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo5_report.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import NamedTuple

import demo5_run_fixtures as runs

import hayes_verify.run_service_store as store
from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_report as report

FIXTURE_NAMES: tuple[str, ...] = (
    "plain",
    "retained",
    "retained_matching",
    "partial",
    "blocked",
    "failed",
)
TEST_AUTHORIZATION = "RSA-DEMO5-TEST-01"
_DIRECTORIES: dict[str, str] = {
    "plain": "plain",
    "retained": "retained",
    "retained_matching": "retained",
    "partial": "partial",
    "blocked": "blocked",
    "failed": "failed",
}


class FixtureRender(NamedTuple):
    """One fixture run, its store, and its rendered report."""

    name: str
    records: runs.RunRecords
    store_root: Path
    repository_root: Path
    consumption: bytes | None
    store_map: dict[str, bytes]
    text: str


def _path(run_id: str, file_name: str) -> str:
    return citations.store_citation(run_id, file_name).split("#", 1)[0]


def _map(
    run_id: str,
    package: bytes | None,
    manifest: bytes,
    terminal: bytes | None,
    events: tuple[tuple[str, bytes], ...],
) -> dict[str, bytes]:
    records: dict[str, bytes] = {_path(run_id, "manifest.json"): manifest}
    if terminal is not None:
        records[_path(run_id, "terminal.json")] = terminal
    if package is not None:
        records[_path(run_id, "package.json")] = package
    for name, data in events:
        records[_path(run_id, "events/" + name)] = data
    return records


def store_records(store_root: Path, repository_root: Path, run_id: str) -> dict[str, bytes]:
    """The store-relative records map of one run, read through the store's public readers."""
    roots = {"run_id": run_id, "store_root": store_root, "repository_root": repository_root}
    manifest, events = store.read_run(**roots)
    package, terminal = store.read_sealed_files(**roots)
    return _map(run_id, package, manifest, terminal, tuple(events))


def records_map(records: runs.RunRecords) -> dict[str, bytes]:
    """The same map from a RunRecords' bytes, for in-memory plants."""
    run_id = json.loads(records.manifest)["run_id"]
    return _map(run_id, records.package, records.manifest, records.terminal, records.events)


def render(records: runs.RunRecords, consumption: bytes | None = None) -> str:
    return report.render_report(
        package=records.package,
        manifest=records.manifest,
        terminal=records.terminal,
        events=records.events,
        fixture_manifest=records.fixture_manifest,
        retained_set=records.retained,
        consumption=consumption,
    )


def mismatches(
    text: str,
    store_map: dict[str, bytes],
    records: runs.RunRecords,
    consumption: bytes | None = None,
) -> list[str]:
    return report.claim_mismatches(
        text,
        records=store_map,
        fixture_manifest=records.fixture_manifest,
        retained_set=records.retained,
        consumption=consumption,
    )


def build_fixture_renders(base: Path) -> dict[str, FixtureRender]:
    """The six fixture renders, each run built under `base`."""
    base = Path(base)
    built = {
        "plain": runs.plain_run(base),
        "retained": runs.retained_run(base),
        "partial": runs.partial_retained_run(base),
        "blocked": runs.blocked_run(base),
        "failed": runs.failed_run(base),
    }
    matching = runs.write_matching_record(built["retained"], base, TEST_AUTHORIZATION)
    renders: dict[str, FixtureRender] = {}
    for name in FIXTURE_NAMES:
        directory = _DIRECTORIES[name]
        records = built[directory]
        consumption = matching if name == "retained_matching" else None
        hits = sorted((base / directory).glob("case*/store"))
        assert len(hits) == 1, (name, len(hits))
        store_root = hits[0]
        repository_root = store_root.parent / "repo"
        run_id = json.loads(records.manifest)["run_id"]
        store_map = store_records(store_root, repository_root, run_id)
        assert store_map == records_map(records), name
        renders[name] = FixtureRender(
            name=name,
            records=records,
            store_root=store_root,
            repository_root=repository_root,
            consumption=consumption,
            store_map=store_map,
            text=render(records, consumption),
        )
    return renders


def claim_free(text: str) -> str:
    """`text` with every claim removed."""
    return re.sub(citations.CLAIM_PATTERN_TEXT, "", text)


def claim_values(text: str) -> str:
    """`text` with every claim replaced by its printed value."""
    return re.sub(citations.CLAIM_PATTERN_TEXT, lambda match: match.group(1), text)


def headings(text: str) -> list[str]:
    """Every heading line, in order."""
    return [line for line in text.split("\n") if line.startswith("#")]


def _level(line: str) -> int:
    return len(line) - len(line.lstrip("#"))


def section(text: str, heading: str) -> list[str]:
    """The lines after `heading`, up to the next heading of the same or a higher level."""
    lines = text.split("\n")
    start = lines.index(heading)
    level = _level(heading)
    body: list[str] = []
    for line in lines[start + 1 :]:
        if line.startswith("#") and _level(line) <= level:
            break
        body.append(line)
    return body
