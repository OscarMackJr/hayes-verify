"""Phase 88 plan 02: the console workspace, its sandbox repository root and the commit reader.

* D88-01: a workspace path that is empty, relative, a link, overlapping the real repository or
  without an existing parent is refused with its own code, and nothing is created.
* D88-02, D88-14: a new workspace is created and marked last; a marked workspace is reopened; an
  empty directory is adopted; anything else unmarked is refused and left untouched.
* D88-03: the sandbox holds exactly the directories and the six pinned files `main` reads.
* D88-05: the commit is read from `.git` as plain files.
* CR88-WR-01 (R88-C2): an 8.3 short name or an ancestor junction naming the real repository is
  refused by the path guard and by the sandbox guard; every alias test checks the pure guard
  before it could write.
* GC-01 (R88-C5, R88-C6): a UNC administrative-share alias of the real repository, or of its
  parent, is refused by file identity. Every alias is proved a true alias with `os.path.samefile`
  before use. No UNC alias is passed to the workspace opener.
* D89-01: a non-ASCII packed ref line is survived (CR88-IN-02); a half-built workspace gets its
  own detail (CR88-IN-03); the identity guard's legs are killed in memory (G2W-01, G2W-02,
  G2I-01); an invalid or over-long name has its own code (G2I-02).

Every workspace, junction and stand-in repository root sits under `tempfile.TemporaryDirectory()`,
outside the repository: pytest's own temporary base lives inside it, and D88-01 refuses that.
Junctions are removed with `os.rmdir`, never through a recursive delete.

Reproduction (never a bare interpreter name, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo6_console_workspace.py
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo6_console as console
from hayes_verify import demo6_console_records as records
from hayes_verify import run_service_entry as entry
from hayes_verify import run_service_store as store

REPO_ROOT = Path(__file__).resolve().parents[1]

SIX_FILES: Final[tuple[str, ...]] = (
    *entry.PINNED_BOUND_FILE_SHA256S,
    entry.PINNED_APPLICABILITY_RELATIVE_PATH,
)
SANDBOX_DIRECTORY_SET: Final[frozenset[str]] = frozenset(
    {".git", "docs", "docs/demo3", "docs/run_service", "evidence", "generated", ".planning"}
)
HEX_A: Final[str] = "a" * 40
HEX_B: Final[str] = "0123456789abcdef0123456789abcdef01234567"
HEX_C: Final[str] = "fedcba9876543210fedcba9876543210fedcba98"

_LINKS: list[Path] = []


# ---------------------------------------------------------------------------------------------
# Link registry and teardown (copied from tests/test_run_service_store.py, T-88-29)
# ---------------------------------------------------------------------------------------------


def _remove_registered_links(registry: list[Path]) -> None:
    """Remove every registered link that still exists with `os.rmdir`, which removes a junction
    and never its target, then empty the registry."""
    try:
        for link in registry:
            if os.path.lexists(link):
                os.rmdir(link)
    finally:
        registry.clear()


@pytest.fixture(autouse=True)
def _remove_links():
    yield
    _remove_registered_links(_LINKS)


def _make_junction(target: Path, link: Path, *, registry: list[Path]) -> Path:
    import _winapi

    try:
        _winapi.CreateJunction(str(target), str(link))
    except OSError as exc:
        pytest.fail(f"could not create a junction {link} -> {target}: {exc!r}")
    registry.append(link)
    return link


# ---------------------------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------------------------


def _listing(root: Path) -> dict[str, bytes | None]:
    """Every entry under `root` by relative POSIX path: its bytes, or None for a directory."""
    found: dict[str, bytes | None] = {}
    for current, directories, files in os.walk(root):
        base = Path(current)
        for name in directories:
            found[(base / name).relative_to(root).as_posix()] = None
        for name in files:
            found[(base / name).relative_to(root).as_posix()] = (base / name).read_bytes()
    return found


def _fake_root(base: Path) -> Path:
    """A stand-in repository root under `base`: an empty `.git/` and byte copies of the six
    files, read from the real repository."""
    fake = base / "fake-root"
    (fake / ".git").mkdir(parents=True)
    for relative in SIX_FILES:
        target = fake.joinpath(*relative.split("/"))
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(REPO_ROOT.joinpath(*relative.split("/")).read_bytes())
    return fake


def _workspace_of(root: Path) -> console.Workspace:
    return console.Workspace(root, root / "store", root / "sandbox", root / "reviews")


def _git(base: Path, name: str, files: dict[str, str]) -> Path:
    """A fabricated `.git` directory under `base / name`, holding `files` as ASCII text."""
    git_dir = base / name / ".git"
    git_dir.mkdir(parents=True)
    for relative, text in files.items():
        target = git_dir.joinpath(*relative.split("/"))
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(text.encode("ascii"))
    return git_dir


# ---------------------------------------------------------------------------------------------
# D88-01: workspace path refusals
# ---------------------------------------------------------------------------------------------

PATH_REFUSAL_IDS: Final[tuple[str, ...]] = (
    "empty",
    "relative",
    "drive_relative",
    "rooted_without_drive",
    "repository_root",
    "inside_repository",
    "ancestor_of_repository",
    "parent_missing",
)


@pytest.mark.parametrize("case", PATH_REFUSAL_IDS)
def test_workspace_path_refusals(case: str) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        outside = Path(tmp_dir)
        cases = {
            "empty": ("", records.CONSOLE_WORKSPACE_PATH_EMPTY),
            "relative": ("console-ws", records.CONSOLE_WORKSPACE_PATH_RELATIVE),
            "drive_relative": ("C:console-ws", records.CONSOLE_WORKSPACE_PATH_RELATIVE),
            "rooted_without_drive": ("\\console-ws", records.CONSOLE_WORKSPACE_PATH_RELATIVE),
            "repository_root": (str(REPO_ROOT), records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY),
            "inside_repository": (
                str(REPO_ROOT / "console-ws-never-created"),
                records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY,
            ),
            "ancestor_of_repository": (
                str(REPO_ROOT.parent),
                records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY,
            ),
            "parent_missing": (
                str(outside / "missing" / "ws"),
                records.CONSOLE_WORKSPACE_PARENT_MISSING,
            ),
        }
        path, expected = cases[case]
        result = console.open_workspace(path)
        assert result.code == expected
        assert result.value is None
        if case in ("inside_repository", "parent_missing"):
            assert not Path(path).exists()
        if case == "parent_missing":
            assert not (outside / "missing").exists()


def test_a_junction_workspace_is_refused() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        outside = Path(tmp_dir)
        target = outside / "target"
        target.mkdir()
        link = _make_junction(target, outside / "ws-link", registry=_LINKS)
        try:
            result = console.open_workspace(str(link))
            assert result.code == records.CONSOLE_WORKSPACE_PATH_LINK
            assert result.value is None
            assert list(target.iterdir()) == []
        finally:
            _remove_registered_links(_LINKS)


# ---------------------------------------------------------------------------------------------
# CR88-WR-01: an alias of the repository (R88-C2)
# ---------------------------------------------------------------------------------------------

ALIAS_NAME: Final[str] = "console-alias-ws-never-created"
ALIAS_MISSING_PARENT: Final[str] = "console-alias-missing-parent"

ALIAS_REFUSAL_IDS: Final[tuple[str, ...]] = (
    "short_name_of_repository",
    "short_name_parent_missing",
    "junction_at_ancestor",
    "unc_admin_share_of_repository",
    "unc_repository_parent",
    "unc_repository_root",
)
SANDBOX_ALIAS_IDS: Final[tuple[str, ...]] = (
    "short_name_root",
    "short_name_sandbox",
    "short_name_store",
    "junction_root",
    "junction_sandbox",
    "junction_store",
    "unc_root",
    "unc_sandbox",
    "unc_store",
)
UNC_ALIAS_IDS: Final[frozenset[str]] = frozenset(
    {"unc_admin_share_of_repository", "unc_repository_parent", "unc_repository_root"}
)


def _short_name(path: Path) -> str:
    """The 8.3 short form of `path` as the file system reports it, or "" when none is given."""
    import ctypes

    buffer = ctypes.create_unicode_buffer(1024)
    length = ctypes.windll.kernel32.GetShortPathNameW(str(path), buffer, 1024)
    if 0 < length < 1024:
        return buffer.value
    return ""


def _unc_alias_of(path: Path) -> Path:
    """`path` spelled through the administrative share of its drive: `\\\\localhost\\<drive>$`."""
    return Path("\\\\localhost\\" + path.drive[0] + "$" + str(path)[len(path.drive):])


def _alias_of_repository(kind: str, outside: Path) -> Path:
    """A path naming the real repository root through an alias that the text does not show.

    `short_name`: the 8.3 short form of the root. `junction`: a junction under `outside` (system
    temp) pointing at the root; creating it writes nothing inside the repository. `unc`: the root
    spelled through the administrative share of its drive (read only; nothing is written through
    it). Each alias is proved a true alias with `os.path.samefile` before it is returned.
    """
    if kind == "short_name":
        short = _short_name(REPO_ROOT)
        if short == "" or short.casefold() == str(REPO_ROOT).casefold():
            pytest.skip(
                "lost coverage (T-88-76): "
                "8.3 short-name generation yields no distinct short form of the repository root"
                " on this volume, so the short-name alias cannot be built"
            )
        alias = Path(short)
    elif kind == "unc":
        if len(REPO_ROOT.drive) != 2 or not _unc_alias_of(REPO_ROOT).is_dir():
            pytest.skip(
                "lost coverage (T-88-92, T-88-93, T-88-94): "
                "the administrative share of the repository's drive is not reachable from this"
                " account, so the UNC alias cannot be built"
            )
        alias = _unc_alias_of(REPO_ROOT)
    else:
        alias = _make_junction(REPO_ROOT, outside / "repo-alias", registry=_LINKS)
    assert os.path.samefile(alias, REPO_ROOT)
    return alias


def _never_overlaps(*arguments: object) -> bool:
    return False


def _raise_os_error(*arguments: object) -> Path:
    raise OSError("unresolvable")


@pytest.mark.parametrize("case", ALIAS_REFUSAL_IDS)
def test_an_alias_of_the_repository_is_refused(case: str) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        try:
            before = sorted(os.listdir(REPO_ROOT))
            kind = (
                "junction"
                if case == "junction_at_ancestor"
                else ("unc" if case in UNC_ALIAS_IDS else "short_name")
            )
            alias = _alias_of_repository(kind, Path(tmp_dir))
            if case == "short_name_parent_missing":
                path = alias / ALIAS_MISSING_PARENT / ALIAS_NAME
            elif case == "unc_repository_parent":
                path = alias.parent
                assert os.path.samefile(path, REPO_ROOT.parent)
            elif case == "unc_repository_root":
                path = alias
                assert os.path.samefile(path, REPO_ROOT)
            else:
                path = alias / ALIAS_NAME
            assert not entry.paths_overlap(str(path), str(REPO_ROOT))
            if case in UNC_ALIAS_IDS:
                assert not entry.paths_overlap(str(path.resolve()), str(REPO_ROOT))
            assert (
                console._workspace_path_problem(str(path), console._REAL_ROOT)
                == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
            )
            if case not in UNC_ALIAS_IDS:
                result = console.open_workspace(str(path))
                assert result.code == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
                assert result.value is None
            assert not (REPO_ROOT / ALIAS_NAME).exists()
            assert not (REPO_ROOT / ALIAS_MISSING_PARENT).exists()
            assert sorted(os.listdir(REPO_ROOT)) == before
        finally:
            _remove_registered_links(_LINKS)


@pytest.mark.parametrize("case", SANDBOX_ALIAS_IDS)
def test_the_sandbox_guard_sees_an_alias_of_the_repository(case: str) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        try:
            kind, member = case.rsplit("_", 1)
            alias = _alias_of_repository(kind, Path(tmp_dir))
            outside_ws = _workspace_of(Path(tmp_dir) / "ws")
            aliased = _workspace_of(alias / ALIAS_NAME)
            workspace = outside_ws._replace(**{member: getattr(aliased, member)})
            assert not entry.paths_overlap(str(getattr(workspace, member)), str(REPO_ROOT))
            if kind == "unc":
                resolved_member = str(getattr(workspace, member).resolve())
                assert not entry.paths_overlap(resolved_member, str(REPO_ROOT))
            assert console._sandbox_problem(workspace, console._REAL_ROOT) == (
                console._OVERLAP_DETAIL
            )
            assert not (REPO_ROOT / ALIAS_NAME).exists()
        finally:
            _remove_registered_links(_LINKS)


def test_an_unresolvable_workspace_path_fails_closed(monkeypatch) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        path = Path(tmp_dir) / "ws"
        monkeypatch.setattr(console, "_resolved", _raise_os_error)
        assert (
            console._workspace_path_problem(str(path), console._REAL_ROOT)
            == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        )
        assert console._sandbox_problem(_workspace_of(path), console._REAL_ROOT) == (
            console._OVERLAP_DETAIL
        )
        result = console.open_workspace(str(path))
        assert result.code == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        assert not path.exists()
        monkeypatch.undo()
        assert console._workspace_path_problem(str(path), console._REAL_ROOT) is None


def test_the_resolved_overlap_check_is_load_bearing(monkeypatch, capsys) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        try:
            alias = _alias_of_repository("junction", Path(tmp_dir))
            path = alias / ALIAS_NAME
            aliased = _workspace_of(path)
            assert (
                console._workspace_path_problem(str(path), console._REAL_ROOT)
                == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
            )
            assert console._sandbox_problem(aliased, console._REAL_ROOT) == console._OVERLAP_DETAIL

            # Disarmed in memory only; never reach the workspace opener while disarmed.
            monkeypatch.setattr(console, "_resolved_overlap", _never_overlaps)
            disarmed = console._workspace_path_problem(str(path), console._REAL_ROOT)
            with pytest.raises(AssertionError):
                assert disarmed == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
            assert disarmed is None
            with capsys.disabled():
                print("\nRED resolved_overlap_path_guard AssertionError")

            sandbox_disarmed = console._sandbox_problem(aliased, console._REAL_ROOT)
            with pytest.raises(AssertionError):
                assert sandbox_disarmed == console._OVERLAP_DETAIL
            assert sandbox_disarmed == console._MISSING_DETAIL
            with capsys.disabled():
                print("\nRED resolved_overlap_sandbox_guard AssertionError")

            monkeypatch.undo()
            assert (
                console._workspace_path_problem(str(path), console._REAL_ROOT)
                == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
            )
            assert console._sandbox_problem(aliased, console._REAL_ROOT) == console._OVERLAP_DETAIL
        finally:
            _remove_registered_links(_LINKS)


# ---------------------------------------------------------------------------------------------
# GC-01: file identity, both directions (R88-C5, R88-C6)
# ---------------------------------------------------------------------------------------------


def test_the_identity_overlap_check_is_load_bearing(monkeypatch, capsys) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        alias = _alias_of_repository("unc", Path(tmp_dir))
        path = alias / ALIAS_NAME
        parent = alias.parent
        aliased = _workspace_of(path)
        assert os.path.samefile(parent, REPO_ROOT.parent)
        assert not entry.paths_overlap(str(path.resolve()), str(REPO_ROOT))
        assert not entry.paths_overlap(str(parent.resolve()), str(REPO_ROOT))
        assert (
            console._workspace_path_problem(str(path), console._REAL_ROOT)
            == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        )
        assert (
            console._workspace_path_problem(str(parent), console._REAL_ROOT)
            == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        )
        assert console._sandbox_problem(aliased, console._REAL_ROOT) == console._OVERLAP_DETAIL

        # Disarmed in memory only; the workspace opener is never called in this test.
        monkeypatch.setattr(console, "_identity_overlap", _never_overlaps)
        disarmed = console._workspace_path_problem(str(path), console._REAL_ROOT)
        with pytest.raises(AssertionError):
            assert disarmed == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        assert disarmed is None
        with capsys.disabled():
            print("\nRED identity_overlap_path_guard AssertionError")

        parent_disarmed = console._workspace_path_problem(str(parent), console._REAL_ROOT)
        with pytest.raises(AssertionError):
            assert parent_disarmed == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        assert parent_disarmed is None
        with capsys.disabled():
            print("\nRED identity_overlap_reverse_guard AssertionError")

        sandbox_disarmed = console._sandbox_problem(aliased, console._REAL_ROOT)
        with pytest.raises(AssertionError):
            assert sandbox_disarmed == console._OVERLAP_DETAIL
        assert sandbox_disarmed == console._MISSING_DETAIL
        with capsys.disabled():
            print("\nRED identity_overlap_sandbox_guard AssertionError")

        monkeypatch.undo()
        assert (
            console._workspace_path_problem(str(path), console._REAL_ROOT)
            == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        )
        assert (
            console._workspace_path_problem(str(parent), console._REAL_ROOT)
            == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        )
        assert console._sandbox_problem(aliased, console._REAL_ROOT) == console._OVERLAP_DETAIL


def test_an_unidentifiable_workspace_path_fails_closed(monkeypatch) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        path = Path(tmp_dir) / "ws"
        monkeypatch.setattr(console, "_identity", _raise_os_error)
        assert (
            console._workspace_path_problem(str(path), console._REAL_ROOT)
            == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        )
        assert console._sandbox_problem(_workspace_of(path), console._REAL_ROOT) == (
            console._OVERLAP_DETAIL
        )
        result = console.open_workspace(str(path))
        assert result.code == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        assert not path.exists()
        monkeypatch.undo()
        assert console._workspace_path_problem(str(path), console._REAL_ROOT) is None


# ---------------------------------------------------------------------------------------------
# D88-02, D88-14: create, reopen, adopt, refuse
# ---------------------------------------------------------------------------------------------


def test_workspace_create_reopen_and_foreign_directory() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        outside = Path(tmp_dir)
        ws = outside / "ws"
        created = console.open_workspace(str(ws))
        assert created.code == records.CONSOLE_OK
        assert created.value == _workspace_of(ws)
        assert (ws / records.WORKSPACE_MARKER_NAME).read_bytes() == records.MARKER_BYTES

        before = _listing(ws)
        reopened = console.open_workspace(str(ws))
        assert reopened.code == records.CONSOLE_OK
        assert reopened.value == created.value
        assert _listing(ws) == before

        empty = outside / "empty"
        empty.mkdir()
        adopted = console.open_workspace(str(empty))
        assert adopted.code == records.CONSOLE_OK
        assert adopted.value == _workspace_of(empty)

        foreign = outside / "foreign"
        foreign.mkdir()
        (foreign / "notes.txt").write_bytes(b"mine\n")
        foreign_before = _listing(foreign)
        refused = console.open_workspace(str(foreign))
        assert refused.code == records.CONSOLE_WORKSPACE_FOREIGN
        assert refused.value is None
        assert _listing(foreign) == foreign_before

        plain = outside / "plain.txt"
        plain.write_bytes(b"plain\n")
        assert console.open_workspace(str(plain)).code == records.CONSOLE_WORKSPACE_FOREIGN
        assert plain.read_bytes() == b"plain\n"

        (ws / records.WORKSPACE_MARKER_NAME).write_bytes(b"{}")
        invalid = console.open_workspace(str(ws))
        assert invalid.code == records.CONSOLE_WORKSPACE_MARKER_INVALID
        assert invalid.value is None


def test_a_foreign_store_is_refused_and_left_untouched() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        foreign = Path(tmp_dir) / "foreign-store"
        run_dir = foreign / "runs" / ("SVC-" + "0" * 64)
        run_dir.mkdir(parents=True)
        (run_dir / "manifest.json").write_bytes(json.dumps({"run": 1}).encode("ascii"))
        (foreign / "consumed").mkdir()
        (foreign / "consumed" / "x.json").write_bytes(b"{}\n")
        before = _listing(foreign)
        result = console.open_workspace(str(foreign))
        assert result.code == records.CONSOLE_WORKSPACE_FOREIGN
        assert result.value is None
        assert _listing(foreign) == before


# ---------------------------------------------------------------------------------------------
# D88-03: the sandbox repository root
# ---------------------------------------------------------------------------------------------


def test_console_sandbox_holds_exactly_the_files_main_reads() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        result = console.open_workspace(str(Path(tmp_dir) / "ws"))
        assert result.code == records.CONSOLE_OK
        ws = result.value
        listing = _listing(ws.sandbox)
        directories = {name for name, data in listing.items() if data is None}
        files = {name for name, data in listing.items() if data is not None}
        assert directories == SANDBOX_DIRECTORY_SET
        for empty in (".git", "evidence", "generated", ".planning"):
            assert list((ws.sandbox / empty).iterdir()) == []
        expected_files = set(entry.PINNED_BOUND_FILE_SHA256S) | {
            entry.PINNED_APPLICABILITY_RELATIVE_PATH
        }
        assert files == expected_files
        for name in files:
            digest = hashlib.sha256(listing[name]).hexdigest()
            if name == entry.PINNED_APPLICABILITY_RELATIVE_PATH:
                assert digest == entry.PINNED_APPLICABILITY_SHA256
            else:
                assert digest == entry.PINNED_BOUND_FILE_SHA256S[name]
        assert set(console.SANDBOX_FILES) == expected_files
        assert len(console.SANDBOX_FILES) == 6
        assert store.store_root_refusal(store_root=ws.store, repository_root=ws.sandbox) is None


# ---------------------------------------------------------------------------------------------
# D88-05: the commit reader
# ---------------------------------------------------------------------------------------------


def test_the_commit_reader_cases() -> None:
    packed = (
        "# pack-refs with: peeled fully-peeled sorted\n"
        f"{HEX_C} refs/heads/other\n"
        f"{HEX_B} refs/heads/main\n"
        f"^{HEX_C}\n"
    )
    with tempfile.TemporaryDirectory() as tmp_dir:
        base = Path(tmp_dir)
        detached = _git(base, "detached", {"HEAD": HEX_A + "\n"})
        assert console.read_commit(detached) == HEX_A
        loose = _git(base, "loose", {"HEAD": "ref: refs/heads/main\n", "refs/heads/main": HEX_B})
        assert console.read_commit(loose) == HEX_B
        nested = _git(
            base,
            "nested",
            {"HEAD": "ref: refs/heads/planning/x\n", "refs/heads/planning/x": HEX_C + "\n"},
        )
        assert console.read_commit(nested) == HEX_C
        packed_only = _git(
            base, "packed", {"HEAD": "ref: refs/heads/main\n", "packed-refs": packed}
        )
        assert console.read_commit(packed_only) == HEX_B
        both = _git(
            base,
            "both",
            {
                "HEAD": "ref: refs/heads/main\n",
                "refs/heads/main": HEX_A + "\n",
                "packed-refs": packed,
            },
        )
        assert console.read_commit(both) == HEX_A

        assert console.read_commit(_git(base, "short", {"HEAD": "a" * 39 + "\n"})) is None
        assert console.read_commit(_git(base, "upper", {"HEAD": "A" * 40 + "\n"})) is None
        missing_ref = _git(base, "missing-ref", {"HEAD": "ref: refs/heads/none\n"})
        assert console.read_commit(missing_ref) is None
        (base / "worktree").mkdir()
        (base / "worktree" / ".git").write_bytes(b"gitdir: x\n")
        assert console.read_commit(base / "worktree" / ".git") is None
        traversal = _git(base, "traversal", {"HEAD": "ref: refs/../../x\n"})
        (base / "traversal" / "x").write_bytes((HEX_A + "\n").encode("ascii"))
        assert console.read_commit(traversal) is None
        outside_refs = _git(base, "head2", {"HEAD": "ref: HEAD2\n", "HEAD2": HEX_A + "\n"})
        assert console.read_commit(outside_refs) is None
        no_head = _git(base, "no-head", {"refs/heads/main": HEX_A + "\n"})
        assert console.read_commit(no_head) is None


def test_the_real_checkout_commit_reads() -> None:
    commit = console.read_commit(REPO_ROOT / ".git")
    assert type(commit) is str
    assert re.fullmatch("[0-9a-f]{40}", commit)


# ---------------------------------------------------------------------------------------------
# RCBND-02 groundwork: the path guard is load-bearing (in memory only)
# ---------------------------------------------------------------------------------------------


def _no_problem(*arguments: object) -> None:
    return None


def test_the_workspace_path_guard_is_load_bearing(monkeypatch, capsys) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        fake = _fake_root(Path(tmp_dir))
        armed = console.open_workspace(str(fake / "ws"), real_root=fake)
        assert armed.code == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        assert not (fake / "ws").exists()

        monkeypatch.setattr(console, "_workspace_path_problem", _no_problem)
        disarmed = console.open_workspace(str(fake / "ws2"), real_root=fake)
        with pytest.raises(AssertionError):
            assert disarmed.code == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        assert disarmed.code == records.CONSOLE_SANDBOX_REFUSED
        with capsys.disabled():
            print("RED workspace_path_guard AssertionError")

        monkeypatch.setattr(console, "_sandbox_problem", _no_problem)
        both = console.open_workspace(str(fake / "ws3"), real_root=fake)
        with pytest.raises(AssertionError):
            assert both.code == records.CONSOLE_SANDBOX_REFUSED
        assert both.code == records.CONSOLE_OK
        with capsys.disabled():
            print("RED sandbox_guard_on_open AssertionError")

        monkeypatch.undo()
        restored = console.open_workspace(str(fake / "ws4"), real_root=fake)
        assert restored.code == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        assert not (fake / "ws4").exists()


# ---------------------------------------------------------------------------------------------
# D88-14: a linked sandbox or store is refused on reopen
# ---------------------------------------------------------------------------------------------


def test_a_linked_sandbox_or_store_is_refused_on_reopen() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        ws = Path(tmp_dir) / "ws"
        created = console.open_workspace(str(ws))
        assert created.code == records.CONSOLE_OK
        try:
            for name in ("sandbox", "store"):
                real = ws / (name + "-real")
                (ws / name).rename(real)
                link = _make_junction(real, ws / name, registry=_LINKS)
                linked = console.open_workspace(str(ws))
                assert linked.code == records.CONSOLE_SANDBOX_REFUSED
                assert linked.value is None
                _remove_registered_links(_LINKS)
                assert not os.path.lexists(link)
                real.rename(ws / name)
                again = console.open_workspace(str(ws))
                assert again.code == records.CONSOLE_OK
        finally:
            _remove_registered_links(_LINKS)


# ---------------------------------------------------------------------------------------------
# D89-01: CR88-IN-02, the packed-refs reader survives a non-ASCII line
# ---------------------------------------------------------------------------------------------


def test_read_commit_survives_a_non_ascii_packed_ref_line() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        git_dir = _git(Path(tmp_dir), "non-ascii", {"HEAD": "ref: refs/heads/main\n"})
        (git_dir / "packed-refs").write_bytes(
            b"# pack-refs with: peeled\n"
            + HEX_B.encode("ascii")
            + b" refs/heads/caf\xc3\xa9\n"
            + HEX_A.encode("ascii")
            + b" refs/heads/main\n"
        )
        assert console.read_commit(git_dir) == HEX_A


# ---------------------------------------------------------------------------------------------
# D89-01: CR88-IN-03, a half-built workspace gets its own detail
# ---------------------------------------------------------------------------------------------


class _FailingWrite:
    """A handle whose `write` fails; `flush` and `close` reach the real handle."""

    def __init__(self, handle) -> None:
        self._handle = handle

    def write(self, data: bytes) -> int:
        raise OSError("disk")

    def flush(self) -> None:
        self._handle.flush()

    def close(self) -> None:
        self._handle.close()


def _fail_first_open(real):
    """An opener whose first handle fails on `write`; later handles are the real ones."""
    calls: list[Path] = []

    def opener(path: Path):
        handle = real(path)
        if calls:
            return handle
        calls.append(path)
        return _FailingWrite(handle)

    return opener


HALF_BUILT_ENTRY_SETS: Final[tuple[tuple[str, ...], ...]] = (
    ("store",),
    ("sandbox", "reviews"),
    ("store", "sandbox", "reviews"),
)


def test_a_half_built_workspace_gets_its_own_detail(monkeypatch) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        outside = Path(tmp_dir)
        for index, names in enumerate(HALF_BUILT_ENTRY_SETS):
            half = outside / f"half-{index}"
            half.mkdir()
            for name in names:
                (half / name).mkdir()
            before = _listing(half)
            result = console.open_workspace(str(half))
            assert result.code == records.CONSOLE_WORKSPACE_FOREIGN, names
            assert result.detail == records.HALF_BUILT_WORKSPACE_DETAIL, names
            assert result.value is None
            assert _listing(half) == before

        failed = outside / "failed-marker"
        monkeypatch.setattr(console, "_open_exclusive", _fail_first_open(console._open_exclusive))
        stopped = console.open_workspace(str(failed))
        assert stopped.code == records.CONSOLE_STAGE_ERROR
        monkeypatch.undo()
        assert not (failed / records.WORKSPACE_MARKER_NAME).exists()
        reopened = console.open_workspace(str(failed))
        assert reopened.code == records.CONSOLE_WORKSPACE_FOREIGN
        assert reopened.detail == records.HALF_BUILT_WORKSPACE_DETAIL
        assert reopened.value is None


def test_a_foreign_directory_keeps_the_foreign_detail() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        outside = Path(tmp_dir)
        for index, names in enumerate((("notes.txt",), ("store", "notes.txt"))):
            foreign = outside / f"foreign-{index}"
            foreign.mkdir()
            for name in names:
                if name == "notes.txt":
                    (foreign / name).write_bytes(b"mine\n")
                else:
                    (foreign / name).mkdir()
            before = _listing(foreign)
            result = console.open_workspace(str(foreign))
            assert result.code == records.CONSOLE_WORKSPACE_FOREIGN, names
            assert result.detail == "", names
            assert result.value is None
            assert _listing(foreign) == before


# ---------------------------------------------------------------------------------------------
# D89-01: G2W-01, G2W-02, G2I-01, the identity guard's legs (in memory, pure guards only)
# ---------------------------------------------------------------------------------------------


def _widened_identity(path: Path) -> tuple[int, int] | None:
    """A mutant of `console._identity` whose except is widened to every OSError."""
    try:
        status = path.stat()
    except OSError:
        return None
    return (status.st_dev, status.st_ino)


def _parents_only_overlap(candidate: Path, root: Path) -> bool:
    """A mutant of `console._identity_overlap` whose forward loop skips the candidate itself."""
    root_id = console._identity(root)
    if root_id is None:
        return True
    for ancestor in candidate.parents:
        if console._identity(ancestor) == root_id:
            return True
    candidate_id = console._identity(candidate)
    if candidate_id is None:
        return False
    return any(console._identity(ancestor) == candidate_id for ancestor in root.parents)


def _unidentified_root_admitted(candidate: Path, root: Path) -> bool:
    """A mutant of `console._identity_overlap` that admits a root it cannot identify."""
    root_id = console._identity(root)
    if root_id is None:
        return False
    for ancestor in (candidate, *candidate.parents):
        if console._identity(ancestor) == root_id:
            return True
    candidate_id = console._identity(candidate)
    if candidate_id is None:
        return False
    return any(console._identity(ancestor) == candidate_id for ancestor in root.parents)


def test_identity_failure_other_than_not_found_fails_closed(monkeypatch, capsys) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        target = Path(tmp_dir).resolve()
        path = target / "ws"
        real_stat = Path.stat

        def denying_stat(self, *, follow_symlinks=True):
            if follow_symlinks and str(self) == str(target):
                raise PermissionError(13, "denied")
            return real_stat(self, follow_symlinks=follow_symlinks)

        monkeypatch.setattr(Path, "stat", denying_stat)
        assert (
            console._workspace_path_problem(str(path), console._REAL_ROOT)
            == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        )
        assert console._resolved_overlap(str(path), console._REAL_ROOT) is True
        result = console.open_workspace(str(path))
        assert result.code == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        assert not path.exists()

        # Disarmed in memory only; only the pure function runs while disarmed.
        monkeypatch.setattr(console, "_identity", _widened_identity)
        with pytest.raises(AssertionError):
            assert console._resolved_overlap(str(path), console._REAL_ROOT) is True
        with capsys.disabled():
            print("\nRED identity_narrow_except AssertionError")
        monkeypatch.undo()

        monkeypatch.setattr(Path, "stat", denying_stat)
        assert console._resolved_overlap(str(path), console._REAL_ROOT) is True
        monkeypatch.undo()
        assert not path.exists()


def test_the_candidate_itself_identity_leg_is_load_bearing(monkeypatch, capsys) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        alias = _alias_of_repository("unc", Path(tmp_dir))
        assert (
            console._workspace_path_problem(str(alias), console._REAL_ROOT)
            == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        )

        # Disarmed in memory only; the workspace opener is never called in this test.
        monkeypatch.setattr(console, "_identity_overlap", _parents_only_overlap)
        with pytest.raises(AssertionError):
            assert (
                console._workspace_path_problem(str(alias), console._REAL_ROOT)
                == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
            )
        with capsys.disabled():
            print("\nRED identity_candidate_itself AssertionError")
        monkeypatch.undo()

        assert (
            console._workspace_path_problem(str(alias), console._REAL_ROOT)
            == records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
        )


def test_an_unidentifiable_root_counts_as_overlapping(monkeypatch, capsys) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        candidate = Path(tmp_dir) / "x"
        gone = Path(tmp_dir) / "gone"
        assert console._identity_overlap(candidate, gone) is True

        monkeypatch.setattr(console, "_identity_overlap", _unidentified_root_admitted)
        with pytest.raises(AssertionError):
            assert console._identity_overlap(candidate, gone) is True
        with capsys.disabled():
            print("\nRED unidentifiable_root_overlaps AssertionError")
        monkeypatch.undo()

        assert console._identity_overlap(candidate, gone) is True


# ---------------------------------------------------------------------------------------------
# D89-01: G2I-02, an invalid or over-long workspace name has its own code
# ---------------------------------------------------------------------------------------------

NAME_REFUSAL_CASES: Final[dict[str, str]] = {
    "lt": "bad<name",
    "gt": "bad>name",
    "colon": "bad:name",
    "quote": 'bad"name',
    "pipe": "bad|name",
    "question": "bad?name",
    "star": "bad*name",
    "control": "bad\x01name",
    "trailing_dot": "trailing.",
    "trailing_space": "trailing ",
    "over_long": "w" * 101,
    "reserved_con": "CON",
    "reserved_nul_ext": "nul.txt",
}
NAME_REFUSAL_IDS: Final[tuple[str, ...]] = tuple(NAME_REFUSAL_CASES)


@pytest.mark.parametrize("case", NAME_REFUSAL_IDS)
def test_an_invalid_or_overlong_workspace_name_is_refused_with_its_own_code(case: str) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        outside = Path(tmp_dir)
        name = NAME_REFUSAL_CASES[case]
        result = console.open_workspace(str(outside / name))
        assert result.code == records.CONSOLE_WORKSPACE_NAME_INVALID
        assert result.value is None
        assert os.listdir(outside) == []
        assert (
            console._workspace_path_problem(str(outside / name), console._REAL_ROOT)
            == records.CONSOLE_WORKSPACE_NAME_INVALID
        )


def _never_invalid(*arguments: object) -> bool:
    return False


def test_the_workspace_name_check_is_load_bearing(monkeypatch, capsys) -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        outside = Path(tmp_dir)
        assert (
            console._workspace_path_problem(str(outside / "bad<name"), console._REAL_ROOT)
            == records.CONSOLE_WORKSPACE_NAME_INVALID
        )
        longest = str(outside / ("w" * 100))
        assert console._workspace_path_problem(longest, console._REAL_ROOT) is None

        # Disarmed in memory only; only the pure guard runs while disarmed.
        monkeypatch.setattr(console, "_workspace_name_problem", _never_invalid)
        with pytest.raises(AssertionError):
            assert (
                console._workspace_path_problem(str(outside / "bad<name"), console._REAL_ROOT)
                == records.CONSOLE_WORKSPACE_NAME_INVALID
            )
        with capsys.disabled():
            print("\nRED workspace_name AssertionError")
        monkeypatch.undo()

        assert (
            console._workspace_path_problem(str(outside / "bad<name"), console._REAL_ROOT)
            == records.CONSOLE_WORKSPACE_NAME_INVALID
        )
        assert os.listdir(outside) == []
