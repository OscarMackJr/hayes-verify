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
BASE_COMMIT: Final[str] = "87b5711700d9c5446c81c4686210d3860d4d17b8"
PHASE_PREFIXES: Final[tuple[str, ...]] = (
    ".planning/phases/33-governed-suite-runtime-sharded-full-suite/",
    ".planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/",
    ".planning/phases/35-acquisition-for-the-four-classes/",
    ".planning/phases/36-collectors-evaluators-21-controls/",
    ".planning/phases/37-fixture-end-to-end-package/",
    ".planning/phases/38-closing-gate-run-request-blocking-ruling/",
)
BASE_RECORD_COUNT: Final[int] = 210
UAT_PATH: Final[str] = ".planning/phases/35-acquisition-for-the-four-classes/35-UAT.md"
UAT_BLOB: Final[str] = "b676614dc317b1b1cf6023f4cfcaae127b1ed18c"
MANIFEST_PATH: Final[str] = "tests/suite_shards.json"
RECORDED_FIGURES: Final[tuple] = (
    1,
    True,
    4995,
    (("shard-1", 1985, 2375.44), ("shard-2", 1443, 2321.62), ("shard-3", 1567, 2423.84)),
)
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


def shipped_record_problems(
    base_map: dict[str, str], head_map: dict[str, str], allowed_additions: frozenset[str]
) -> list[str]:
    """Differences between two path-to-blob maps; a shipped record is superseded, never edited."""
    problems: list[str] = []
    for path, blob in sorted(base_map.items()):
        if path not in head_map:
            problems.append(f"shipped record removed: {path}")
        elif head_map[path] != blob:
            problems.append(f"shipped record edited in place: {path} {blob} -> {head_map[path]}")
    for path in sorted(set(head_map) - set(base_map)):
        if path not in allowed_additions:
            problems.append(f"unexpected added path: {path}")
    for path in sorted(allowed_additions - set(head_map)):
        problems.append(f"expected addition missing: {path}")
    return problems


def _phase_map(commit: str) -> dict[str, str]:
    blobs = reader.walk_blobs(commit, repository_root=REPO_ROOT)
    return {p: b for p, (_mode, b) in blobs.items() if p.startswith(PHASE_PREFIXES)}


def test_the_shipped_records_of_phases_33_to_38_are_unchanged() -> None:
    head = _head()
    assert reader.is_ancestor(BASE_COMMIT, head, repository_root=REPO_ROOT)
    base_map = _phase_map(BASE_COMMIT)
    head_map = _phase_map(head)
    assert len(base_map) == BASE_RECORD_COUNT
    assert all(path.endswith(".md") for path in base_map)
    assert set(head_map) - set(base_map) == {UAT_PATH}
    problems = shipped_record_problems(base_map, head_map, frozenset({UAT_PATH}))
    assert problems == [], "a shipped record is superseded, never edited: " + repr(problems)


@pytest.mark.parametrize("form", ["changed_blob", "removed_path", "extra_path"])
def test_a_changed_shipped_record_is_reported(form: str) -> None:
    base_map = {"a/one.md": "1" * 40, "a/two.md": "2" * 40}
    allowed = frozenset({"a/new.md"})
    head_map = dict(base_map, **{"a/new.md": "3" * 40})
    assert shipped_record_problems(base_map, head_map, allowed) == []
    if form == "changed_blob":
        head_map["a/one.md"] = "9" * 40
    elif form == "removed_path":
        del head_map["a/two.md"]
    else:
        head_map["a/stray.md"] = "4" * 40
    assert shipped_record_problems(base_map, head_map, allowed) != []


def test_the_uat_record_is_tracked_and_unchanged() -> None:
    head = _head()
    blobs = reader.walk_blobs(head, repository_root=REPO_ROOT)
    assert blobs[UAT_PATH][1] == UAT_BLOB, "the Phase 35 acceptance record was edited after commit"
    committed = rb.blob_bytes_at(head, UAT_PATH, repository_root=REPO_ROOT)
    on_disk = (REPO_ROOT / UAT_PATH).read_bytes()
    if b"\r" not in committed:
        on_disk = on_disk.replace(b"\r\n", b"\n")
    assert on_disk == committed


def recorded_figures(manifest: dict) -> tuple:
    """The manifest's figures, without any `files` list."""
    shards = tuple((s["name"], s["collected"], s["seconds"]) for s in manifest["shards"])
    return (
        manifest["manifest_version"],
        manifest["measured"],
        manifest["unsharded_collected"],
        shards,
    )


def recorded_figure_problems(base_manifest: dict, current_manifest: dict) -> list[str]:
    base, current = recorded_figures(base_manifest), recorded_figures(current_manifest)
    if base == current:
        return []
    return [f"manifest recorded figures moved (a Phase 33 snapshot): {base} -> {current}"]


def test_the_manifest_recorded_figures_equal_the_base_blob() -> None:
    base = json.loads(rb.blob_bytes_at(BASE_COMMIT, MANIFEST_PATH, repository_root=REPO_ROOT))
    current = json.loads((REPO_ROOT / MANIFEST_PATH).read_bytes())
    assert recorded_figures(base) == RECORDED_FIGURES
    assert recorded_figures(current) == RECORDED_FIGURES
    assert recorded_figure_problems(base, current) == []


@pytest.mark.parametrize("form", ["seconds", "collected", "unsharded_collected"])
def test_a_moved_recorded_figure_is_reported(form: str) -> None:
    base = json.loads(rb.blob_bytes_at(BASE_COMMIT, MANIFEST_PATH, repository_root=REPO_ROOT))
    added = json.loads(json.dumps(base))
    added["shards"][0]["files"].append("tests/test_zz_added_row.py")
    assert recorded_figure_problems(base, added) == []
    moved = json.loads(json.dumps(base))
    if form == "seconds":
        moved["shards"][1]["seconds"] += 1.0
    elif form == "collected":
        moved["shards"][2]["collected"] += 1
    else:
        moved["unsharded_collected"] += 1
    assert recorded_figure_problems(base, moved) != []


# ---------------------------------------------------------------------------------------------
# Nyquist gap fill (39-VALIDATION.md G-1, G-2, G-3). Added after the measured commit d0667e2278.
# ---------------------------------------------------------------------------------------------
# The milestone audit's path is built from fragments so that no string constant names the file.
AUDIT_PATH: Final[str] = ".planning/" + "v5.0-MILESTONE-" + "AUDIT" + ".md"
AUDIT_BLOB: Final[str] = "a43fe761465f7a35cca3fbf6696511f9d1a14e9a"
CHECKPOINT_PATH: Final[str] = (
    ".planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md"
)
SINGLE_FILE_COMMITS: Final[tuple[tuple[str, str, str], ...]] = (
    ("checkpoint ruling", "ac4940634d5f80a7b71095f336d69a8ca6329503", CHECKPOINT_PATH),
    ("milestone audit", "a5fa4d30c6877956920c68ae233140cc9f13a18e", AUDIT_PATH),
    ("Phase 35 acceptance record", "4d513112819fcb21d9eebad0811b31c69cd61e1c", UAT_PATH),
)
# The goldens, from ROADMAP Phase 39 criterion 1 and D39-09: the two Phase 37 goldens and the four
# Phase 21 and 26 golden packages, beside the reader and the GATE-02 ruling record.
PINNED_PATHS: Final[tuple[str, ...]] = (
    "src/hayes_verify/demo1a_git_reader.py",
    "docs/demo3/RUN_REQUEST_RULING_RECORD.json",
    "docs/demo3/FIXTURE_RUN_PACKAGE.json",
    "docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json",
)
PINNED_PREFIX: Final[str] = "tests/fixtures/demo1a/golden/"
PINNED_COUNT: Final[int] = 8


def record_unchanged_problems(
    path: str, head_blob: str | None, pinned_blob: str, committed: bytes, on_disk: bytes
) -> list[str]:
    """Empty when a tracked record has its pinned blob at HEAD and the same bytes on disk."""
    problems: list[str] = []
    if head_blob is None:
        problems.append(f"{path} is not tracked at HEAD")
    elif head_blob != pinned_blob:
        problems.append(f"{path} blob {head_blob} != pinned {pinned_blob}")
    if b"\r" not in committed:
        on_disk = on_disk.replace(b"\r\n", b"\n")
    if on_disk != committed:
        problems.append(f"{path} on disk differs from its blob at HEAD")
    return problems


def test_the_milestone_audit_is_tracked_and_unchanged() -> None:
    head = _head()
    blobs = reader.walk_blobs(head, repository_root=REPO_ROOT)
    head_blob = blobs[AUDIT_PATH][1] if AUDIT_PATH in blobs else None
    committed = rb.blob_bytes_at(head, AUDIT_PATH, repository_root=REPO_ROOT)
    on_disk = (REPO_ROOT / AUDIT_PATH).read_bytes()
    assert record_unchanged_problems(AUDIT_PATH, head_blob, AUDIT_BLOB, committed, on_disk) == []
    # Controls, in memory: an untracked file, a changed blob, a changed byte on disk, and a
    # CRLF checkout that must not be reported.
    assert record_unchanged_problems(AUDIT_PATH, None, AUDIT_BLOB, committed, on_disk) == [
        f"{AUDIT_PATH} is not tracked at HEAD"
    ]
    other = "0" * 40
    assert record_unchanged_problems(AUDIT_PATH, other, AUDIT_BLOB, committed, on_disk) == [
        f"{AUDIT_PATH} blob {other} != pinned {AUDIT_BLOB}"
    ]
    changed = committed[:-1] + (b"X" if committed[-1:] != b"X" else b"Y")
    assert record_unchanged_problems(AUDIT_PATH, AUDIT_BLOB, AUDIT_BLOB, committed, changed) == [
        f"{AUDIT_PATH} on disk differs from its blob at HEAD"
    ]
    crlf = committed.replace(b"\n", b"\r\n")
    assert record_unchanged_problems(AUDIT_PATH, AUDIT_BLOB, AUDIT_BLOB, committed, crlf) == []


def single_file_commit_problems(
    label: str, facts: tuple[bool, int, list[str]], expected_path: str
) -> list[str]:
    """Empty when a commit is an ancestor of HEAD, has one parent and changed only one path."""
    is_ancestor, parent_count, changed = facts
    problems: list[str] = []
    if not is_ancestor:
        problems.append(f"{label}: commit is not an ancestor of HEAD")
    if parent_count != 1:
        problems.append(f"{label}: expected one parent, got {parent_count}")
    elif changed != [expected_path]:
        problems.append(f"{label}: expected only {expected_path} changed, got {changed}")
    return problems


def _single_file_facts(commit: str) -> tuple[bool, int, list[str]]:
    head = _head()
    ancestor = reader.is_ancestor(commit, head, repository_root=REPO_ROOT)
    parents = reader.read_commit(commit, repository_root=REPO_ROOT)["parents"]
    if len(parents) != 1:
        return ancestor, len(parents), []
    changed = reader.diff_tree_blobs(parents[0], commit, repository_root=REPO_ROOT)
    return ancestor, 1, sorted(changed)


def test_the_single_file_commits_changed_one_path_each() -> None:
    for label, commit, path in SINGLE_FILE_COMMITS:
        facts = _single_file_facts(commit)
        assert single_file_commit_problems(label, facts, path) == [], label
    label, _commit, path = SINGLE_FILE_COMMITS[0]
    good = (True, 1, [path])
    assert single_file_commit_problems(label, good, path) == []
    assert single_file_commit_problems(label, (True, 2, []), path) == [
        f"{label}: expected one parent, got 2"
    ]
    assert single_file_commit_problems(label, (True, 1, [path, "a/b.md"]), path) == [
        f"{label}: expected only {path} changed, got {[path, 'a/b.md']}"
    ]
    assert single_file_commit_problems(label, (True, 1, ["a/b.md"]), path) == [
        f"{label}: expected only {path} changed, got {['a/b.md']}"
    ]
    assert single_file_commit_problems(label, (False, 1, [path]), path) == [
        f"{label}: commit is not an ancestor of HEAD"
    ]


def _is_pinned(path: str) -> bool:
    return path in PINNED_PATHS or path.startswith(PINNED_PREFIX)


def pinned_since_base_problems(base_map: dict[str, str], head_map: dict[str, str]) -> list[str]:
    """Differences, over the pinned paths only, between two path-to-blob maps."""
    base = {p: b for p, b in base_map.items() if _is_pinned(p)}
    head = {p: b for p, b in head_map.items() if _is_pinned(p)}
    problems: list[str] = []
    for path, blob in sorted(base.items()):
        if path not in head:
            problems.append(f"pinned file removed since base: {path}")
        elif head[path] != blob:
            problems.append(f"pinned file changed since base: {path} {blob} -> {head[path]}")
    for path in sorted(set(head) - set(base)):
        problems.append(f"pinned path added since base: {path}")
    return problems


def _blob_map(commit: str) -> dict[str, str]:
    blobs = reader.walk_blobs(commit, repository_root=REPO_ROOT)
    return {p: b for p, (_mode, b) in blobs.items()}


def test_the_reader_the_bound_record_and_the_goldens_are_unchanged_since_base() -> None:
    head = _head()
    assert reader.is_ancestor(BASE_COMMIT, head, repository_root=REPO_ROOT)
    base_map = _blob_map(BASE_COMMIT)
    head_map = _blob_map(head)
    pinned_at_base = [p for p in base_map if _is_pinned(p)]
    assert len(pinned_at_base) == PINNED_COUNT, sorted(pinned_at_base)
    assert set(PINNED_PATHS) <= set(pinned_at_base)
    assert pinned_since_base_problems(base_map, head_map) == []
    first = PINNED_PATHS[0]
    changed = dict(head_map, **{first: "9" * 40})
    assert pinned_since_base_problems(base_map, changed) == [
        f"pinned file changed since base: {first} {base_map[first]} -> {'9' * 40}"
    ]
    removed = {p: b for p, b in head_map.items() if p != PINNED_PATHS[1]}
    assert pinned_since_base_problems(base_map, removed) == [
        f"pinned file removed since base: {PINNED_PATHS[1]}"
    ]
    added = dict(head_map, **{PINNED_PREFIX + "planted/package.json": "5" * 40})
    assert pinned_since_base_problems(base_map, added) == [
        f"pinned path added since base: {PINNED_PREFIX}planted/package.json"
    ]
    unrelated = dict(head_map, **{"docs/demo3/UNRELATED.md": "5" * 40})
    assert pinned_since_base_problems(base_map, unrelated) == []
