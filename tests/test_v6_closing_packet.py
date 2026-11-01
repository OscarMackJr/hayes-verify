"""Phase 46 review packet tests (46-05): every quote and derived block equals its committed source,
and the packet opens as agent-prepared (SGATE-01, D46-07, D46-09).

Every test reads `render_review_packet(repository_root=ROOT)` in memory; no packet file is written.
Nothing here states a developer ruling. The sources are re-read here by an independent route:
`git log` for the commits and the repository's own read-only git reader for the blobs.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v6_closing_packet.py
"""

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Final

import pytest
import v6_closing_packet as p

import hayes_verify.run_service_lifecycle as lifecycle
from hayes_verify import demo1a_git_reader as reader

ROOT: Final[Path] = p.REPO_ROOT
PLANTED_QUOTE: Final[tuple[str, str, str]] = (
    "src/hayes_verify/run_service_retained.py",
    "What it decides.",
    "What it touches.",
)
LIFECYCLE_PATH: Final[str] = "src/hayes_verify/run_service_lifecycle.py"
STATES_LOCATOR: Final[str] = "hayes_verify.run_service_lifecycle.STATES"


def _git(*args: str) -> str:
    completed = subprocess.run(
        ["git", "-C", str(ROOT), *args], capture_output=True, check=True, timeout=120
    )
    return completed.stdout.decode("utf-8")


def _entry(tree: str, name: str, mode: str) -> str:
    for entry in reader.read_tree(tree, repository_root=ROOT):
        if entry.name == name and entry.mode == mode:
            return entry.object_id
    raise KeyError(name)


def _blob_at(commit: str, path: str) -> str:
    """The committed text of `path` at the full commit `commit`, walked one tree at a time."""
    tree = reader.read_commit(commit, repository_root=ROOT)["tree"]
    *directories, name = path.split("/")
    for part in directories:
        tree = _entry(tree, part, "40000")
    raw = reader.read_blob_bytes(_entry(tree, name, "100644"), repository_root=ROOT)
    assert b"\r" not in raw, path
    return raw.decode("utf-8")


def _earliest(path: str, marker: str) -> str:
    return _git("log", f"-S{marker}", "--format=%H", "--reverse", "--", path).split()[0]


def _head() -> str:
    return reader.resolve_head_commit(repository_root=ROOT)


def _rendered() -> str:
    return p.render_review_packet(repository_root=ROOT)


def _check_quote(block: p.Block, path: str, start: str, end: str | None) -> None:
    commit = _earliest(path, start)
    assert block.commit == commit[:10], block.ident
    source = _blob_at(commit, path)
    lines = source.split("\n")
    starts = [index for index, line in enumerate(lines) if line.startswith(start)]
    assert len(starts) == 1 and block.where == str(starts[0] + 1), block.ident
    body = p.unquote(block.lines)
    assert body == p.slice_quote(source, start, end), block.ident
    assert body == p.slice_quote(_blob_at(_head(), path), start, end), block.ident


def test_every_quote_block_equals_its_source() -> None:
    rendered = _rendered()
    assert p.block_problems(rendered, repository_root=ROOT) == []
    for block in p.find_quote_blocks(rendered):
        if block.kind == "quote":
            _check_quote(block, *p.QUOTES[block.ident])

    planted_quote = p.quote_block("PLANTED-Q", *PLANTED_QUOTE, repository_root=ROOT)
    planted_derived = p.derived_block(
        "PLANTED-D", LIFECYCLE_PATH, "py", STATES_LOCATOR, repository_root=ROOT
    )
    text = rendered + "\n" + "\n".join(planted_quote) + "\n\n" + "\n".join(planted_derived) + "\n"
    blocks = {block.ident: block for block in p.find_quote_blocks(text)}
    assert {"PLANTED-Q", "PLANTED-D"} <= set(blocks)
    _check_quote(blocks["PLANTED-Q"], *PLANTED_QUOTE)
    derived = blocks["PLANTED-D"]
    assert derived.kind == "derived" and derived.where == f"py:{STATES_LOCATOR}"
    assert derived.commit == _git("log", "-1", "--format=%H", "--", LIFECYCLE_PATH)[:10]
    assert p.unquote(derived.lines).split("\n") == list(lifecycle.STATES)
    table = {"PLANTED-Q": PLANTED_QUOTE}
    assert p.block_problems(text, repository_root=ROOT, quotes=table) == []

    scanned = p.scannable_text(text).split("\n")
    for block in blocks.values():
        assert block.lines[0] in scanned and block.lines[-1] in scanned
        assert not any(line in scanned for line in block.lines[1:-1]), block.ident

    altered = text.replace("> " + lifecycle.STATES[0], "> " + lifecycle.STATES[0] + "X", 1)
    assert p.block_problems(altered, repository_root=ROOT, quotes=table) == [
        "derived PLANTED-D: body differs from its recomputation"
    ]
    moved = text.replace(planted_quote[0], planted_quote[0].replace(" line ", " line 1"), 1)
    assert any("is not its start marker's line" in problem
               for problem in p.block_problems(moved, repository_root=ROOT, quotes=table))

    source = "alpha\nbeta\nalpha\ngamma\n"
    with pytest.raises(p.QuoteMarkerError, match="occurs 2 times"):
        p.slice_quote(source, "alpha", None)
    with pytest.raises(p.QuoteMarkerError, match="does not follow"):
        p.slice_quote("one\ntwo\nthree\n", "three", "one")
    with pytest.raises(p.QuoteMarkerError, match="occurs 0 times"):
        p.slice_quote("one\ntwo\n", "absent", None)
    with pytest.raises(p.QuoteMarkerError, match="carriage return"):
        p.slice_quote("one\r\ntwo\r\n", "one", None)


def _opening_problems(text: str) -> list[str]:
    lines = text.split("\n")
    problems: list[str] = []
    headings = [line for line in lines if line.startswith("#")]
    if not headings or headings[0] != p.TITLE:
        problems.append("the first heading is not TITLE")
    head = text.split("\n## ")[0].split("\n")
    for statement in (p.PACKET_OPENING, *p.OPENING_STATEMENTS):
        if statement not in head:
            problems.append(f"missing before the first section: {statement}")
    return problems


def test_the_packet_opens_as_agent_prepared() -> None:
    rendered = _rendered()
    assert p.PACKET_OPENING == "Prepared by an agent. It rules on nothing."
    assert len(p.OPENING_STATEMENTS) == 3
    assert _opening_problems(rendered) == []
    without = rendered.replace(p.PACKET_OPENING + "\n", "", 1)
    assert _opening_problems(without) == [f"missing before the first section: {p.PACKET_OPENING}"]
    late = rendered.replace(p.OPENING_STATEMENTS[0] + "\n", "", 1)
    late += "\n## Planted section\n\n" + p.OPENING_STATEMENTS[0] + "\n"
    assert _opening_problems(late) == [
        f"missing before the first section: {p.OPENING_STATEMENTS[0]}"
    ]
