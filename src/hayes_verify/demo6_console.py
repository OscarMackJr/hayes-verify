"""Phase 88 console core, part 1: the workspace, the sandbox repository root and the commit.

This is the impure half of the DEMO-6 review console core. It serves no HTTP; it is driven by
direct calls and answers with `ConsoleResult` values. It never prints. It reads the checkout's
`.git` as plain files and starts no child process (D88-05).

Agent pick (Q8), not a ruling: the workspace layout names `store`, `sandbox` and `reviews`, and
the console marker `console-workspace.json` written last, so a half-built workspace stays
unmarked and is refused, never reopened.
"""

from __future__ import annotations

import re
import secrets
import threading
from datetime import UTC, datetime
from pathlib import Path
from typing import Final, NamedTuple

from hayes_verify import demo6_console_records as records
from hayes_verify import run_service_entry as entry
from hayes_verify import run_service_store as store

_REAL_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

# Agent pick (Q8): the workspace layout names.
STORE_DIRECTORY_NAME: Final[str] = "store"
SANDBOX_DIRECTORY_NAME: Final[str] = "sandbox"
REVIEWS_DIRECTORY_NAME: Final[str] = "reviews"

# D88-03: the directories of the sandbox repository root.
SANDBOX_DIRECTORIES: Final[tuple[str, ...]] = (".git", "docs", "evidence", "generated", ".planning")
# D88-03: the six files `main` reads under the root, single-sourced from the run service.
SANDBOX_FILES: Final[tuple[str, ...]] = (
    *entry.PINNED_BOUND_FILE_SHA256S,
    entry.PINNED_APPLICABILITY_RELATIVE_PATH,
)

# Agent pick (Q8): the file names inside one review's directory.
REVIEW_FILE_NAME: Final[str] = "review.json"
APPROVAL_FILE_NAME: Final[str] = "approval.json"
REQUEST_FILE_NAME: Final[str] = "request.json"
AUTHORIZATION_FILE_NAME: Final[str] = "authorization.json"

# D88-06: one start at a time; a start that finds it held is refused, never queued.
_START_LOCK: Final[threading.Lock] = threading.Lock()

_COMMIT_PATTERN: Final[str] = "[0-9a-f]{40}"
_REF_PREFIX: Final[str] = "ref: "

_OVERLAP_DETAIL: Final[str] = "the sandbox or the store overlaps the repository"
_LINK_DETAIL: Final[str] = "a workspace directory is a link"
_MISSING_DETAIL: Final[str] = "the store or the reviews directory is missing"
_NO_GIT_DETAIL: Final[str] = "the sandbox holds no .git directory"


class Workspace(NamedTuple):
    """One console workspace: its root, run store, sandbox repository root and reviews."""

    root: Path
    store: Path
    sandbox: Path
    reviews: Path


def _is_link(path: Path) -> bool:
    return path.is_symlink() or path.is_junction()


def _workspace_path_problem(path: object, real_root: Path) -> str | None:
    """The refusal code of a workspace path, or None (D88-01).

    Agent pick (Q8): links are checked on the workspace path and its created children only, not
    on every ancestor.
    """
    if type(path) is not str or path.strip() == "":
        return records.CONSOLE_WORKSPACE_PATH_EMPTY
    if not Path(path).is_absolute():
        return records.CONSOLE_WORKSPACE_PATH_RELATIVE
    if _is_link(Path(path)):
        return records.CONSOLE_WORKSPACE_PATH_LINK
    if entry.paths_overlap(path, str(real_root)):
        return records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
    if not Path(path).parent.is_dir():
        return records.CONSOLE_WORKSPACE_PARENT_MISSING
    return None


def build_sandbox(sandbox: Path, real_root: Path) -> None:
    """Build the sandbox repository root: the directories and byte copies of the six files."""
    sandbox.mkdir()
    for name in SANDBOX_DIRECTORIES:
        (sandbox / name).mkdir()
    for relative in SANDBOX_FILES:
        parts = relative.split("/")
        target = sandbox.joinpath(*parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(real_root.joinpath(*parts).read_bytes())


def _sandbox_problem(workspace: Workspace, real_root: Path) -> str | None:
    """A fixed detail when the workspace's sandbox or store is unfit to run against, or None."""
    for directory in (workspace.sandbox, workspace.store):
        if entry.paths_overlap(str(directory), str(real_root)):
            return _OVERLAP_DETAIL
    for directory in workspace:
        if _is_link(directory):
            return _LINK_DETAIL
    if not workspace.store.is_dir() or not workspace.reviews.is_dir():
        return _MISSING_DETAIL
    if not (workspace.sandbox / ".git").is_dir():
        return _NO_GIT_DETAIL
    return store.store_root_refusal(store_root=workspace.store, repository_root=workspace.sandbox)


def _refused(code: str, detail: str = "") -> records.ConsoleResult:
    return records.ConsoleResult(code, detail, None)


def open_workspace(path: str, *, real_root: Path = _REAL_ROOT) -> records.ConsoleResult:
    """Create, reopen or refuse the workspace at `path` (D88-01, D88-02, D88-14).

    Agent pick (Q8): an existing empty directory is adopted; the marker is written last.
    """
    try:
        problem = _workspace_path_problem(path, real_root)
        if problem is not None:
            return _refused(problem)
        root = Path(path)
        workspace = Workspace(
            root,
            root / STORE_DIRECTORY_NAME,
            root / SANDBOX_DIRECTORY_NAME,
            root / REVIEWS_DIRECTORY_NAME,
        )
        marker = root / records.WORKSPACE_MARKER_NAME
        if root.exists():
            if not root.is_dir():
                return _refused(records.CONSOLE_WORKSPACE_FOREIGN)
            if marker.is_symlink() or marker.exists():
                if (
                    _is_link(marker)
                    or not marker.is_file()
                    or marker.read_bytes() != records.MARKER_BYTES
                ):
                    return _refused(records.CONSOLE_WORKSPACE_MARKER_INVALID)
                detail = _sandbox_problem(workspace, real_root)
                if detail is not None:
                    return _refused(records.CONSOLE_SANDBOX_REFUSED, detail)
                return records.ConsoleResult(records.CONSOLE_OK, "", workspace)
            if any(root.iterdir()):
                return _refused(records.CONSOLE_WORKSPACE_FOREIGN)
        root.mkdir(exist_ok=True)
        build_sandbox(workspace.sandbox, real_root)
        workspace.store.mkdir()
        workspace.reviews.mkdir()
        marker.touch(exist_ok=False)
        marker.write_bytes(records.MARKER_BYTES)
        detail = _sandbox_problem(workspace, real_root)
        if detail is not None:
            return _refused(records.CONSOLE_SANDBOX_REFUSED, detail)
        return records.ConsoleResult(records.CONSOLE_OK, "", workspace)
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("workspace", error))


def _ref_is_safe(ref: str) -> bool:
    """True for a ref under `refs/` with no empty, `.` or `..` part and no `\\` or `:`."""
    if not ref.startswith("refs/") or "\\" in ref or ":" in ref:
        return False
    return all(part not in ("", ".", "..") for part in ref.split("/"))


def _packed_value(git_dir: Path, ref: str) -> str | None:
    packed = git_dir / "packed-refs"
    if not packed.is_file():
        return None
    for line in packed.read_bytes().decode("ascii").splitlines():
        if line == "" or line.startswith(("#", "^")):
            continue
        value, _, name = line.partition(" ")
        if name.strip() == ref:
            return value.strip()
    return None


def read_commit(git_dir: Path) -> str | None:
    """The 40 lowercase hex commit of HEAD, read from `.git` as plain files, or None (D88-05).

    Agent pick (Q8): a `.git` file (a linked worktree's pointer) is refused, and a symbolic ref
    must sit under `refs/`.
    """
    try:
        if not git_dir.is_dir():
            return None
        head = (git_dir / "HEAD").read_bytes().decode("ascii").strip()
        if head.startswith(_REF_PREFIX):
            ref = head[len(_REF_PREFIX) :].strip()
            if not _ref_is_safe(ref):
                return None
            loose = git_dir.joinpath(*ref.split("/"))
            if loose.is_file():
                value: str | None = loose.read_bytes().decode("ascii").strip()
            else:
                value = _packed_value(git_dir, ref)
        else:
            value = head
        if value is not None and re.fullmatch(_COMMIT_PATTERN, value):
            return value
        return None
    except (OSError, UnicodeDecodeError):
        return None


def _utc_now() -> datetime:
    """The core's only clock: the current UTC instant, whole seconds."""
    return datetime.now(UTC).replace(microsecond=0)


def _mint_hex() -> str:
    """The core's only entropy: eight uppercase hex characters (D88-08)."""
    return secrets.token_hex(4).upper()


def create_review(
    workspace: Workspace, *, target_repository: str, commit_sha: str, corpus: str
) -> records.ConsoleResult:
    """Create one review with a freshly minted authorization id (D88-08, D88-13)."""
    return records.ConsoleResult("CONSOLE_SKELETON", "", None)  # 88-03 skeleton


def approve_review(workspace: Workspace, review_id: str, *, approver: str) -> records.ConsoleResult:
    """Record the write-once console approval of a review (D88-10, D88-11, D88-12)."""
    return records.ConsoleResult("CONSOLE_SKELETON", "", None)  # 88-03 skeleton


def _spent_id_problem(workspace: Workspace, authorization_id: object) -> str | None:
    """The spent-id detail of an authorization id, or None (D88-09)."""
    return None  # 88-03 skeleton


def start_run(
    workspace: Workspace, review_id: str, *, real_root: Path = _REAL_ROOT
) -> records.ConsoleResult:
    """Start one fixture run of an approved review through the run service (D88-04, D88-06)."""
    return records.ConsoleResult("CONSOLE_SKELETON", "", None)  # 88-03 skeleton


def list_runs(workspace: Workspace) -> records.ConsoleResult:
    """List the workspace store's runs, each read through the store (D88-15)."""
    return records.ConsoleResult("CONSOLE_SKELETON", "", None)  # 88-03 skeleton
