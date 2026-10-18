"""D41-15 as extended by P41-02: the certified code is byte-unchanged since the v6.0 opening commit.

What this proves. The pinned set is every `src/hayes_verify/<prefix>*.py` file directly in that
directory for the prefixes `aa4_`, `demo1a_`, `demo1b_`, `demo2_` and `demo3_`, plus two files
named explicitly: the AA4 sealed-record schema and the fixture package launcher. That is 45 files.
Every one of them has, in the working tree, the git blob it had at the first v6.0 commit, and the
set on disk equals the set at that commit. A working-tree CRLF is read as LF only where the
committed blob holds no CR, so a checkout's line endings are not drift and a real CR change is.

What this does not prove. It pins no file outside the set; new `run_service_*` modules are
deliberately outside it. Blobs are read through the four-verb git reader only; this file holds no
literal blob list and starts no process of its own.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_pins.py
"""

from __future__ import annotations

import fnmatch
import functools
import hashlib
import re
from collections.abc import Iterable
from pathlib import Path, PurePosixPath
from typing import Final

from hayes_verify import demo1a_git_reader as reader

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
OPENING_COMMIT: Final[str] = "ba327723bc234c68ba6e935f6d896cd445424098"
PIN_PREFIXES: Final[tuple[str, ...]] = ("aa4_", "demo1a_", "demo1b_", "demo2_", "demo3_")
PIN_DIRECTORY: Final[str] = "src/hayes_verify"
PIN_NAMED: Final[tuple[str, ...]] = (
    "schemas/aa4_sealed_run_record.schema.json",
    "src/hayes_verify/fixture_package_launcher.py",
)
PINNED_COUNT: Final[int] = 45


def git_blob_id(data: bytes) -> str:
    """Git's object id for a blob holding `data` (an object id, not a security control)."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def pinned_paths_in(paths: Iterable[str]) -> set[str]:
    """The members of the pinned set among repo-relative posix `paths`."""
    kept: set[str] = set()
    for path in paths:
        if path in PIN_NAMED:
            kept.add(path)
            continue
        pure = PurePosixPath(path)
        if str(pure.parent) != PIN_DIRECTORY:
            continue
        if any(fnmatch.fnmatchcase(pure.name, f"{prefix}*.py") for prefix in PIN_PREFIXES):
            kept.add(path)
    return kept


def pin_problems(
    pinned: dict[str, str], committed: dict[str, bytes], working: dict[str, bytes]
) -> list[str]:
    """One message per pinned path whose working bytes do not hash to its committed blob."""
    problems: list[str] = []
    for path in sorted(pinned):
        if path not in working:
            problems.append(f"{path}: missing from the working tree")
            continue
        data = working[path]
        if b"\r" not in committed[path]:
            data = data.replace(b"\r\n", b"\n")
        if git_blob_id(data) != pinned[path]:
            problems.append(f"{path}: blob differs from the one at {OPENING_COMMIT}")
    return problems


def completeness_problems(on_disk: set[str], at_commit: set[str]) -> list[str]:
    """Paths added to or removed from the pinned set since the opening commit."""
    added = [f"added since the opening commit: {path}" for path in sorted(on_disk - at_commit)]
    removed = [f"removed since the opening commit: {path}" for path in sorted(at_commit - on_disk)]
    return added + removed


def on_disk_pinned() -> set[str]:
    """The pinned set as found in the working tree."""
    directory = REPO_ROOT / PIN_DIRECTORY
    listed = [f"{PIN_DIRECTORY}/{entry.name}" for entry in directory.iterdir() if entry.is_file()]
    listed += [path for path in PIN_NAMED if (REPO_ROOT / path).is_file()]
    return pinned_paths_in(listed)


@functools.cache
def _opening_blobs() -> dict[str, tuple[str, str]]:
    return reader.walk_blobs(OPENING_COMMIT, repository_root=REPO_ROOT)


def committed_map() -> tuple[dict[str, str], dict[str, bytes]]:
    """Blob ids and bytes of the pinned set at the opening commit."""
    blobs = _opening_blobs()
    pinned = {path: blobs[path][1] for path in pinned_paths_in(blobs)}
    committed = {
        path: reader.read_blob_bytes(blob, repository_root=REPO_ROOT)
        for path, blob in pinned.items()
    }
    return pinned, committed


def test_the_pinned_set_is_enumerated_by_glob_and_is_not_vacuous() -> None:
    members = on_disk_pinned()
    assert len(members) == PINNED_COUNT, sorted(members)
    for prefix in PIN_PREFIXES:
        hits = [m for m in members if PurePosixPath(m).name.startswith(prefix)]
        assert hits, f"no pinned file for the prefix {prefix}"
    for path in PIN_NAMED:
        assert path in members, path
    for path in members - set(PIN_NAMED):
        assert str(PurePosixPath(path).parent) == PIN_DIRECTORY, path


def test_every_pinned_file_has_its_blob_at_the_v6_opening_commit() -> None:
    pinned, committed = committed_map()
    working = {
        path: (REPO_ROOT / path).read_bytes()
        for path in pinned
        if (REPO_ROOT / path).is_file()
    }
    assert pin_problems(pinned, committed, working) == []


def test_the_glob_set_equals_the_set_at_the_v6_opening_commit() -> None:
    on_disk = on_disk_pinned()
    at_commit = pinned_paths_in(_opening_blobs())
    assert completeness_problems(on_disk, at_commit) == []
    for path in PIN_NAMED:
        assert path in on_disk and path in at_commit, path


def test_a_planted_drift_is_reported() -> None:
    lf_path = f"{PIN_DIRECTORY}/aa4_planted.py"
    cr_path = f"{PIN_DIRECTORY}/demo3_planted.py"
    committed = {lf_path: b"a\n", cr_path: b"b\r\nc\r\n"}
    pinned = {path: git_blob_id(data) for path, data in committed.items()}
    clean = {lf_path: b"a\n", cr_path: b"b\r\nc\r\n"}
    assert pin_problems(pinned, committed, clean) == []

    crlf_only = dict(clean)
    crlf_only[lf_path] = b"a\r\n"
    assert pin_problems(pinned, committed, crlf_only) == []

    changed_byte = dict(clean)
    changed_byte[lf_path] = b"z\n"
    assert pin_problems(pinned, committed, changed_byte) == [
        f"{lf_path}: blob differs from the one at {OPENING_COMMIT}"
    ]

    cr_changed = dict(clean)
    cr_changed[cr_path] = b"b\nc\r\n"
    assert pin_problems(pinned, committed, cr_changed) == [
        f"{cr_path}: blob differs from the one at {OPENING_COMMIT}"
    ]

    missing = dict(clean)
    del missing[lf_path]
    assert pin_problems(pinned, committed, missing) == [
        f"{lf_path}: missing from the working tree"
    ]

    at_commit = {lf_path, cr_path}
    added_path = f"{PIN_DIRECTORY}/demo2_planted.py"
    assert completeness_problems(at_commit | {added_path}, at_commit) == [
        f"added since the opening commit: {added_path}"
    ]
    assert completeness_problems(at_commit - {cr_path}, at_commit) == [
        f"removed since the opening commit: {cr_path}"
    ]
    assert pinned_paths_in([f"{PIN_DIRECTORY}/nested/aa4_x.py", "src/run_service_x.py"]) == set()


def test_the_opening_commit_is_an_ancestor_of_head() -> None:
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    assert reader.is_ancestor(OPENING_COMMIT, head, repository_root=REPO_ROOT)


def test_the_pin_file_holds_no_literal_blob_list_and_spawns_no_process() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    assert re.findall(r"\b[0-9a-f]{40}\b", source) == [OPENING_COMMIT]
    assert ("sub" + "process") not in source
