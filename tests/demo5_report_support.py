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

import ast
import json
import re
import typing
from collections.abc import Sequence
from pathlib import Path
from typing import NamedTuple

import demo5_run_fixtures as runs
from test_aa4_launcher_purity import _KEY_MATERIAL_PATTERNS
from test_aa4_suite_credential_sweep import FINE_GRAINED_PATTERN, PEM_PATTERN, TOKEN_PATTERN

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


# ---------------------------------------------------------------------------------------------
# D5RED-01: the redaction detector (Phase 77, plan 04)
# ---------------------------------------------------------------------------------------------

# The token class: the locked six substrings (imported above, never retyped) plus the three
# shape-tightened regexes of the credential sweep, which also cover gho_, ghu_ and ghr_.
_TOKEN_REGEXES: typing.Final[tuple[tuple[str, re.Pattern[str]], ...]] = (
    ("TOKEN_PATTERN", TOKEN_PATTERN),
    ("FINE_GRAINED_PATTERN", FINE_GRAINED_PATTERN),
    ("PEM_PATTERN", PEM_PATTERN),
)

# The absolute-path class. The look-behinds keep a URL, a `#/pointer` and a `derive:x/y` clean.
ABSOLUTE_PATH_PATTERNS: typing.Final[tuple[tuple[str, re.Pattern[str]], ...]] = (
    ("drive letter", re.compile(r"(?i)(?<![a-z0-9])[a-z]:[\\/]")),
    ("double backslash", re.compile(r"\\\\")),
    ("file scheme", re.compile(r"(?i)\bfile:")),
    # One segment is enough (CR77-IN-06); the look-behinds keep URLs, `#/` pointers and
    # `derive:` citations clean.
    ("posix root", re.compile(r"(?<![\w#:/.~-])/[A-Za-z0-9._~-]+(?:/|\b|$)")),
    ("home tilde", re.compile(r"~/")),
)


def _root_forms(root: Path) -> tuple[str, ...]:
    native = str(root)
    return (native, root.as_posix(), json.dumps(native)[1:-1])


def redaction_problems(text: str, *, store_roots: Sequence[Path]) -> list[str]:
    """A token shape, any form of any full store root, or an absolute-path shape in `text`.

    Each problem names its class and pattern, never the matched text."""
    problems: list[str] = []
    for n, substring in enumerate(_KEY_MATERIAL_PATTERNS):
        if substring in text:
            problems.append(f"token shape: key material {n}")
    for name, pattern in _TOKEN_REGEXES:
        if pattern.search(text):
            problems.append(f"token shape: {name}")
    lowered = text.lower()
    forms = {form.lower() for root in store_roots for form in _root_forms(Path(root))}
    if any(form and form in lowered for form in forms):
        problems.append("store root")
    for name, pattern in ABSOLUTE_PATH_PATTERNS:
        if pattern.search(text):
            problems.append(f"absolute path: {name}")
    return problems


# ---------------------------------------------------------------------------------------------
# D76-14 / scope: the report-module source sweep (a sibling of store_read_problems)
# ---------------------------------------------------------------------------------------------

_PLANNING_NAME: typing.Final[str] = "." + "planning"
_V67_RUN_NAME: typing.Final[str] = "v67" + "-run"
_IMPORT_FRAGMENTS: typing.Final[tuple[str, ...]] = ("run_service_", "demo0_")
_FILE_CALLS: typing.Final[frozenset[str]] = frozenset(
    {"read_bytes", "read_text", "open", "Path", "write_bytes", "write_text"}
)


def report_source_problems(source: str) -> list[str]:
    """A planning-directory or v6.7 run-directory string, a run_service_ or demo0_ import, or a
    file read or write call, in `source`."""
    problems: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if _PLANNING_NAME in node.value:
                problems.append(f"planning string at line {node.lineno}")
            if _V67_RUN_NAME in node.value:
                problems.append(f"v67 run directory at line {node.lineno}")
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [node.module or ""] + [alias.name for alias in node.names]
        else:
            names = []
        problems.extend(
            f"forbidden import {name} at line {node.lineno}"  # type: ignore[attr-defined]
            for name in names
            if any(fragment in name for fragment in _IMPORT_FRAGMENTS)
        )
        if isinstance(node, ast.Call):
            func = node.func
            called = (
                func.attr
                if isinstance(func, ast.Attribute)
                else func.id
                if isinstance(func, ast.Name)
                else None
            )
            if called in _FILE_CALLS:
                problems.append(f"file call {called} at line {node.lineno}")
    return problems
