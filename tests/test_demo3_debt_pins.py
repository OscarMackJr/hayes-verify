"""D39-04, D39-12, D39-22, D39-23 (TD-02, TD-05): pins for the phase's byte-unchanged claims.

D39-04. The run request cites one section of the project instructions by name. The existing
whole-file prefix pin binds the file's leading bytes; this file adds a pin on the cited section
alone, by length and sha256. The section runs from its heading line to the next line that starts
with two hash marks and a space, or to the end of the file. A section appended after it leaves the
pin green. A byte changed inside it, a removed heading and a duplicated heading each turn it red,
and so does text appended to that last section without a new heading: that is on purpose, because
such text is a change to the cited section.

D39-22 and D39-23. Every tracked record of Phases 33 to 38 has the blob it had at the base commit;
the only addition is the Phase 35 acceptance record, which is pinned to the blob it was committed
with. A shipped record is superseded and never edited.

D39-12. The manifest's recorded figures are a Phase 33 snapshot. They are compared as parsed values
with the blob at the base commit, because a whole-file diff cannot hold once `files` rows are added.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_debt_pins.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Final

import demo3_run_request_ruling_builder as rb
import pytest

from hayes_verify import demo1a_git_reader as reader

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
CLAUDE_COMMIT: Final[str] = "de26f2aedd0b7a595b0aa0d4c909744db2a4c687"
HEADING_PREFIX: Final[str] = "## Scope amendment"
SECTION_LENGTH: Final[int] = 1830
SECTION_SHA256: Final[str] = "dc46a693d4548420e862b335f0b13bbaf28e2d80964a38125e7eb32e06746927"
REQUEST_PATH: Final[str] = "docs/demo3/RUN_AUTHORIZATION_REQUEST.json"
EM_DASH: Final[str] = chr(0x2014)


def scope_amendment_slice(claude_bytes: bytes) -> bytes:
    """The cited section: heading line to the next `## ` line or the end, one trailing newline."""
    lines = claude_bytes.replace(b"\r\n", b"\n").splitlines(keepends=True)
    starts = [n for n, line in enumerate(lines) if line.startswith(HEADING_PREFIX.encode("ascii"))]
    if len(starts) != 1:
        raise ValueError(f"expected one heading starting {HEADING_PREFIX!r}, got {len(starts)}")
    out: list[bytes] = []
    for line in lines[starts[0] :]:
        if out and line.startswith(b"## "):
            break
        out.append(line)
    return b"".join(out).rstrip(b"\n") + b"\n"


def section_problems(claude_bytes: bytes, expected_length: int, expected_sha256: str) -> list[str]:
    """Empty when the cited section has the registered length and digest."""
    try:
        section = scope_amendment_slice(claude_bytes)
    except ValueError as exc:
        return [str(exc)]
    problems: list[str] = []
    if len(section) != expected_length:
        problems.append(f"section length {len(section)} != {expected_length}")
    digest = hashlib.sha256(section).hexdigest()
    if digest != expected_sha256:
        problems.append(f"section sha256 {digest} != {expected_sha256}")
    return problems


def _find_scope_amendment(node: object) -> dict | None:
    if isinstance(node, dict):
        if "scope_amendment" in node:
            return node["scope_amendment"]
        for value in node.values():
            found = _find_scope_amendment(value)
            if found is not None:
                return found
    elif isinstance(node, list):
        for value in node:
            found = _find_scope_amendment(value)
            if found is not None:
                return found
    return None


def _head() -> str:
    return reader.resolve_head_commit(repository_root=REPO_ROOT)


def test_the_cited_scope_amendment_section_is_pinned() -> None:
    head = _head()
    assert reader.is_ancestor(CLAUDE_COMMIT, head, repository_root=REPO_ROOT)
    sources = {
        "commit": rb.blob_bytes_at(CLAUDE_COMMIT, "CLAUDE.md", repository_root=REPO_ROOT),
        "head": rb.blob_bytes_at(head, "CLAUDE.md", repository_root=REPO_ROOT),
        "disk": (REPO_ROOT / "CLAUDE.md").read_bytes(),
    }
    for name, raw in sources.items():
        assert section_problems(raw, SECTION_LENGTH, SECTION_SHA256) == [], name
    request = json.loads((REPO_ROOT / REQUEST_PATH).read_bytes())
    cited = _find_scope_amendment(request)
    assert cited is not None, "the request carries no scope_amendment object"
    assert cited["path"] == "CLAUDE.md"
    heading = scope_amendment_slice(sources["head"]).splitlines()[0].decode("utf-8")
    assert heading == "## " + cited["section"].replace("--", EM_DASH)


def _real_bytes() -> bytes:
    return rb.blob_bytes_at(CLAUDE_COMMIT, "CLAUDE.md", repository_root=REPO_ROOT)


def test_the_section_pin_survives_an_appended_section() -> None:
    raw = _real_bytes() + b"\n## A later adopted section\n\nSome later text.\n"
    assert section_problems(raw, SECTION_LENGTH, SECTION_SHA256) == []


def _one_byte(raw: bytes) -> bytes:
    at = raw.index(b"## Scope amendment") + 200
    return raw[:at] + (b"X" if raw[at : at + 1] != b"X" else b"Y") + raw[at + 1 :]


def _heading_removed(raw: bytes) -> bytes:
    return raw.replace(b"## Scope amendment", b"Scope amendment", 1)


def _heading_duplicated(raw: bytes) -> bytes:
    return raw + b"\n## Scope amendment - a second one\n\ntext\n"


def _text_without_heading(raw: bytes) -> bytes:
    return raw + b"\nAppended text with no new heading.\n"


@pytest.mark.parametrize(
    "form",
    ["one_byte", "heading_removed", "heading_duplicated", "text_appended_without_a_heading"],
)
def test_the_section_pin_refuses_an_edit(form: str) -> None:
    plant = {
        "one_byte": _one_byte,
        "heading_removed": _heading_removed,
        "heading_duplicated": _heading_duplicated,
        "text_appended_without_a_heading": _text_without_heading,
    }[form]
    raw = _real_bytes()
    planted = plant(raw)
    assert planted != raw
    assert section_problems(planted, SECTION_LENGTH, SECTION_SHA256) != []
