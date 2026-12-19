"""Phase 88 console core, part 1: the workspace, the sandbox repository root and the commit.

This is the impure half of the DEMO-6 review console core. It serves no HTTP; it is driven by
direct calls and answers with `ConsoleResult` values. It never prints. It reads the checkout's
`.git` as plain files and starts no child process (D88-05).

Agent pick (Q8), not a ruling: the workspace layout names `store`, `sandbox` and `reviews`, and
the console marker `console-workspace.json` written last, so a half-built workspace stays
unmarked and is refused, never reopened.

Phase 89 (D89-01): every core entry re-checks its workspace first through one guard, the approval
and the marker are each written once through one exclusive handle, and the core offers the
guarded reads `read_review` and `pinned_package_kind` (agent picks (Q8), not rulings).

Phase 90 plan 05: the inspection reads `read_run_records`, `run_status`, `run_results`,
`results_download` and `report_download`. Each runs the workspace guard, shape-checks the run id
before any store read (D90-05), shows an unsealed run on Run Status only (D90-08), returns each
demo5 refusal class as its own code with no detail (D90-10), refuses only the report when a claim
does not re-resolve (D90-12) and serves the results as canonical bytes (D90-13). The read model
and the report are called with explicit keywords only: no replay set and no ledger entry value.
The module split, the five codes, the sealed rule, the store refusal codes, the fixture manifest
choice, the event states, the Run Status display, the records map, the two private checks and
the refusal tuple are Disclosures 1-10 of 90-05-PLAN.md, each an agent pick (Q8), not a ruling.

Phase 90 plan 06: `control_detail` gives the results row of one manifest control and, for each
cited record, its citation, its origin and the value it resolves to, with a coded entry for a
citation that fails to resolve (D90-09). `review_run_id` finds a review's run from the store's
ledger entry for its authorization id, read through the store reader and never by a path
(D90-06); that one read-only ledger call is the reach the RCBND-03 sweep exempts under developer
ruling R90-P2. The citation of each cited record, the origin mapping that refuses the whole
detail, and the ledger lookup after `read_review` are Disclosures 3-5 of 90-06-PLAN.md, each an
agent pick (Q8), not a ruling.
"""

from __future__ import annotations

import contextlib
import io
import json
import re
import secrets
import threading
from datetime import UTC, datetime
from pathlib import Path
from typing import Final, NamedTuple

from hayes_verify import demo3_fixture_run as fixture_run
from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_report as report
from hayes_verify import demo5_semantics as semantics
from hayes_verify import demo6_console_records as records
from hayes_verify import run_service_entry as entry
from hayes_verify import run_service_store as store

_REAL_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

# Agent pick (Q8): the workspace layout names.
STORE_DIRECTORY_NAME: Final[str] = "store"
SANDBOX_DIRECTORY_NAME: Final[str] = "sandbox"
REVIEWS_DIRECTORY_NAME: Final[str] = "reviews"
# CR88-IN-03 (D89-01), agent pick (Q8): the entry names of a half-built workspace.
_LAYOUT_NAMES: Final[frozenset[str]] = frozenset(
    {STORE_DIRECTORY_NAME, SANDBOX_DIRECTORY_NAME, REVIEWS_DIRECTORY_NAME}
)

# G2I-02 (D89-01), agent pick (Q8): the final workspace name rule.
_WORKSPACE_NAME_MAX_LENGTH: Final[int] = 100
_FORBIDDEN_NAME_CHARACTERS: Final[str] = '<>:"/\\|?*'
_RESERVED_NAMES: Final[frozenset[str]] = frozenset(
    {
        "CON",
        "PRN",
        "AUX",
        "NUL",
        "COM1",
        "COM2",
        "COM3",
        "COM4",
        "COM5",
        "COM6",
        "COM7",
        "COM8",
        "COM9",
        "LPT1",
        "LPT2",
        "LPT3",
        "LPT4",
        "LPT5",
        "LPT6",
        "LPT7",
        "LPT8",
        "LPT9",
    }
)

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
_NOT_A_RUN_DETAIL: Final[str] = "the directory name is not a run id"
_NOT_A_WORKSPACE_DETAIL: Final[str] = "not a console workspace"
_LAYOUT_DETAIL: Final[str] = "the workspace layout is not the one derived from its root"
_MARKER_DETAIL: Final[str] = "the workspace marker is missing or altered"
_APPROVAL_NOT_A_FILE_DETAIL: Final[str] = "the approval is not a plain file"
_NOT_THIS_APPROVAL_DETAIL: Final[str] = "the approval is not this review's approval"
_OUTPUT_LINK_DETAIL: Final[str] = "a review output file is a link"
_NOT_THIS_REVIEW_DETAIL: Final[str] = "the review record is not this review"

# Phase 90 plan 05 (D90-10), agent pick (Q8): the demo5 refusal classes, each returned as its code.
_REFUSALS: Final[tuple[type[Exception], ...]] = (
    read_model.ReadModelRefused,
    labels.LabelRefused,
    citations.CitationRefused,
    report.ReportRefused,
    semantics.UnknownToken,
)
_EVENT_NAME_PATTERN: Final[str] = "([0-9]{4})-([A-Z_]+)\\.json"


class Workspace(NamedTuple):
    """One console workspace: its root, run store, sandbox repository root and reviews."""

    root: Path
    store: Path
    sandbox: Path
    reviews: Path


def _is_link(path: Path) -> bool:
    return path.is_symlink() or path.is_junction()


def _resolved(path: Path) -> Path:
    """The path as the file system sees it: 8.3 names expanded, junctions and symlinks followed,
    for the deepest existing part (CR88-WR-01).

    Agent pick (R88-C2 not ruled), not a ruling: `Path.resolve(strict=False)` rather than
    resolving the nearest existing ancestor by hand; on Python 3.12 non-strict resolve already
    resolves the existing prefix and keeps a missing tail.
    """
    return path.resolve(strict=False)


def _identity(path: Path) -> tuple[int, int] | None:
    """The file identity of `path` (links followed), or None when a part of it is missing.

    GC-01, R88-C5: the volume serial and file index the file system reports, which do not depend
    on how the path is spelled (a UNC administrative share, a mapped drive, an 8.3 name, a
    junction). Any other error propagates, so the caller fails closed.
    """
    try:
        status = path.stat()
    except (FileNotFoundError, NotADirectoryError):
        return None
    return (status.st_dev, status.st_ino)


def _identity_overlap(candidate: Path, root: Path) -> bool:
    """True when `candidate` and `root` are at or under one another by file identity.

    GC-01, R88-C5 ("st_dev/st_ino ... over the existing ancestors, both directions, fail
    closed"). Candidate under the root: some existing ancestor of the candidate (itself included)
    has the root's identity. Root under the candidate: the existing candidate has the identity of
    an ancestor of the root. Agent pick (R88-C5 not ruled), not a ruling: a root that cannot be
    identified counts as overlapping. Errors propagate to `_resolved_overlap`, which refuses.
    """
    root_id = _identity(root)
    if root_id is None:
        return True
    for ancestor in (candidate, *candidate.parents):
        if _identity(ancestor) == root_id:
            return True
    candidate_id = _identity(candidate)
    if candidate_id is None:
        return False
    return any(_identity(ancestor) == candidate_id for ancestor in root.parents)


def _resolved_overlap(path: str | Path, real_root: Path) -> bool:
    """True when `path` and `real_root`, both resolved, are at or under one another.

    CR88-WR-01, R88-C2: added to the lexical check, never replacing it. Agent pick (R88-C2 not
    ruled), not a ruling: a path that cannot be resolved is treated as overlapping, so it is
    refused (fail closed).

    GC-01, R88-C5: after the resolved text, the file identity is compared over the existing
    ancestors in both directions; an identity read that fails is refused the same way. Agent
    pick (R88-C5 not ruled), not a ruling: the lexical and resolved-text checks stay alongside it.
    """
    try:
        candidate = _resolved(Path(path))
        root = _resolved(real_root)
        if entry.paths_overlap(str(candidate), str(root)):
            return True
        return _identity_overlap(candidate, root)
    except (OSError, ValueError, RuntimeError):
        return True


def _workspace_name_problem(name: str) -> bool:
    """True when the final workspace name is invalid or over-long (G2I-02, D89-01).

    Agent pick (Q8), not a ruling: a forbidden character, a control character, a trailing dot or
    space, more than 100 characters, or a reserved device name with or without an extension. An
    empty name (a drive or share root) is not judged here.
    """
    if name == "":
        return False
    if any(character in _FORBIDDEN_NAME_CHARACTERS for character in name):
        return True
    if any(ord(character) < 32 for character in name):
        return True
    if name.endswith((".", " ")) or len(name) > _WORKSPACE_NAME_MAX_LENGTH:
        return True
    return name.split(".")[0].rstrip(" ").upper() in _RESERVED_NAMES


def _workspace_path_problem(path: object, real_root: Path) -> str | None:
    """The refusal code of a workspace path, or None (D88-01).

    The overlap with the real repository is checked on the text and on the resolved path
    (CR88-WR-01, R88-C2), so an 8.3 short name or an ancestor junction is refused. It is also
    checked by file identity (GC-01, R88-C5), so a UNC administrative-share alias is refused.

    Agent pick (Q8): links are checked on the workspace path and its created children only, not
    on every ancestor; the resolved check is what sees an ancestor junction.

    G2I-02 (D89-01): an invalid or over-long final name is refused with its own code before any
    link or overlap check, so it is never reported as overlapping the repository.
    """
    if type(path) is not str or path.strip() == "":
        return records.CONSOLE_WORKSPACE_PATH_EMPTY
    if not Path(path).is_absolute():
        return records.CONSOLE_WORKSPACE_PATH_RELATIVE
    if _workspace_name_problem(Path(path).name):
        return records.CONSOLE_WORKSPACE_NAME_INVALID
    if _is_link(Path(path)):
        return records.CONSOLE_WORKSPACE_PATH_LINK
    if entry.paths_overlap(path, str(real_root)):
        return records.CONSOLE_WORKSPACE_OVERLAPS_REPOSITORY
    if _resolved_overlap(path, real_root):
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
    """A fixed detail when the workspace's sandbox or store is unfit to run against, or None.

    CR88-WR-01, R88-C2: the root, the sandbox and the store are also checked resolved. Agent pick
    (R88-C2 not ruled), not a ruling: a root resolving into the repository is reported under the
    same fixed overlap detail. The overlap is also checked by file identity (GC-01, R88-C5), so a
    UNC administrative-share alias is refused.
    """
    for directory in (workspace.sandbox, workspace.store):
        if entry.paths_overlap(str(directory), str(real_root)):
            return _OVERLAP_DETAIL
    for directory in (workspace.root, workspace.sandbox, workspace.store):
        if _resolved_overlap(directory, real_root):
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


def _workspace_type_problem(workspace: object) -> bool:
    """True unless `workspace` is a `Workspace` whose root is a `Path`."""
    return not (type(workspace) is Workspace and isinstance(workspace.root, Path))


def _layout_problem(workspace: Workspace) -> bool:
    """True when the workspace's paths are not the ones derived from its root."""
    root = workspace.root
    derived = Workspace(
        root,
        root / STORE_DIRECTORY_NAME,
        root / SANDBOX_DIRECTORY_NAME,
        root / REVIEWS_DIRECTORY_NAME,
    )
    return workspace != derived


def _marker_problem(workspace: Workspace) -> bool:
    """True when the workspace marker is a link, is not a file or does not hold the marker bytes."""
    marker = workspace.root / records.WORKSPACE_MARKER_NAME
    return (
        _is_link(marker) or not marker.is_file() or marker.read_bytes() != records.MARKER_BYTES
    )


def _workspace_problem(workspace: object, real_root: Path) -> tuple[str, str] | None:
    """The refusal (code, fixed detail) of a workspace handed to a core entry, or None.

    CR88-WR-04, D89-01: every core entry re-checks the workspace it is given, in order: its type,
    its layout derived from its root, its marker bytes, then `_sandbox_problem`. A stale or
    hand-built `Workspace` is refused before any write or any call of `main`.
    """
    if _workspace_type_problem(workspace):
        return (records.CONSOLE_WORKSPACE_MARKER_INVALID, _NOT_A_WORKSPACE_DETAIL)
    if _layout_problem(workspace):
        return (records.CONSOLE_WORKSPACE_MARKER_INVALID, _LAYOUT_DETAIL)
    if _marker_problem(workspace):
        return (records.CONSOLE_WORKSPACE_MARKER_INVALID, _MARKER_DETAIL)
    detail = _sandbox_problem(workspace, real_root)
    if detail is not None:
        return (records.CONSOLE_SANDBOX_REFUSED, detail)
    return None


def _open_exclusive(path: Path) -> io.BufferedWriter:
    """A new file at `path`, created exclusively: an existing file is never opened."""
    return io.BufferedWriter(io.FileIO(path, "x"))


def _write_once(path: Path, data: bytes) -> None:
    """Create `path` and write `data` through one exclusive handle (CR88-WR-03).

    The create stays outside the `try`: a `FileExistsError` is another writer's file and is never
    unlinked. A write that fails removes the partial file, so a second attempt can succeed.
    """
    handle = _open_exclusive(path)
    try:
        handle.write(data)
        handle.flush()
        handle.close()
    except Exception:  # CR88-WR-03: any failure removes the partial file, then re-raises
        with contextlib.suppress(Exception):
            handle.close()
        path.unlink(missing_ok=True)
        raise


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
            entries = {child.name for child in root.iterdir()}
            if entries:
                # CR88-IN-03 (D89-01): only layout names means a half-built workspace.
                half_built = entries <= _LAYOUT_NAMES
                detail = records.HALF_BUILT_WORKSPACE_DETAIL if half_built else ""
                return _refused(records.CONSOLE_WORKSPACE_FOREIGN, detail)
        root.mkdir(exist_ok=True)
        build_sandbox(workspace.sandbox, real_root)
        workspace.store.mkdir()
        workspace.reviews.mkdir()
        _write_once(marker, records.MARKER_BYTES)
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
    """The value of `ref` in `packed-refs`, or None.

    CR88-IN-02 (D89-01): each line is read as bytes, so a non-ASCII line naming another ref no
    longer breaks the read; a non-ASCII matched value still raises `UnicodeDecodeError`.
    """
    packed = git_dir / "packed-refs"
    if not packed.is_file():
        return None
    wanted = ref.encode("ascii")
    for raw in packed.read_bytes().splitlines():
        if raw == b"" or raw.startswith((b"#", b"^")):
            continue
        value, _, name = raw.partition(b" ")
        if name.strip() == wanted:
            return value.strip().decode("ascii")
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


def _review_directory(workspace: Workspace, review_id: object) -> Path | None:
    """The review's directory, or None. Only a well-formed review id reaches a path join."""
    if type(review_id) is not str or re.fullmatch(records.REVIEW_ID_PATTERN, review_id) is None:
        return None
    directory = workspace.reviews / review_id
    if _is_link(directory) or not directory.is_dir():
        return None
    return directory


def _review_problem_for(review: object, review_id: object) -> str | None:
    """The review record's problem, or a fixed detail when it is stored under another id.

    CR89-IN-10 (D90-04). Agent pick (Q8), not a ruling: used by `read_review`,
    `approve_review` and the start alike.
    """
    problem = records.review_problem(review)
    if problem is None and review["review_id"] != review_id:
        return _NOT_THIS_REVIEW_DETAIL
    return problem


def create_review(
    workspace: Workspace,
    *,
    target_repository: str,
    commit_sha: str,
    corpus: str,
    real_root: Path = _REAL_ROOT,
) -> records.ConsoleResult:
    """Create one review with a freshly minted authorization id (D88-08, D88-13).

    One clock read and one entropy draw give both ids, so they share stamp and suffix.
    """
    try:
        refusal = _workspace_problem(workspace, real_root)
        if refusal is not None:
            return _refused(*refusal)
        if type(corpus) is not str or corpus not in records.CORPUS_NAMES:
            return _refused(records.CONSOLE_CORPUS_UNKNOWN)
        moment = _utc_now()
        suffix = _mint_hex()
        stamp = records.stamp_text(moment)
        review_id = records.review_id_for(stamp, suffix)
        review = records.build_review(
            review_id=review_id,
            authorization_id=records.console_authorization_id(stamp, suffix),
            target_repository=target_repository,
            commit_sha=commit_sha,
            corpus=corpus,
            created_at=records.instant_text(moment),
        )
        problem = records.review_problem(review)
        if problem is not None:
            return _refused(records.CONSOLE_REVIEW_INVALID, problem)
        directory = workspace.reviews / review_id
        directory.mkdir()
        try:
            _write_once(directory / REVIEW_FILE_NAME, records.record_bytes(review))
        except Exception:  # CR89-IN-09: no partial review directory survives
            with contextlib.suppress(OSError):
                directory.rmdir()
            raise
        return records.ConsoleResult(records.CONSOLE_OK, "", review)
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("review", error))


def approve_review(
    workspace: Workspace, review_id: str, *, approver: str, real_root: Path = _REAL_ROOT
) -> records.ConsoleResult:
    """Record the write-once console approval of a review (D88-10, D88-11, D88-12).

    The approver is stored exactly as given. Agent pick (Q8): approving does not check spent
    ids; the start does. An approver with a Cc, Cf or Cs character is refused
    CONSOLE_APPROVER_INVALID (D90-03, R90-P1, D92-01). A recorded approval is checked before the
    approver, so a refused approver on an approved review answers CONSOLE_APPROVAL_EXISTS
    (CR90-WR-03, R90-C1).
    """
    try:
        refusal = _workspace_problem(workspace, real_root)
        if refusal is not None:
            return _refused(*refusal)
        directory = _review_directory(workspace, review_id)
        if directory is None:
            return _refused(records.CONSOLE_REVIEW_UNKNOWN)
        review = json.loads((directory / REVIEW_FILE_NAME).read_bytes())
        problem = _review_problem_for(review, review_id)
        if problem is not None:
            return _refused(records.CONSOLE_REVIEW_INVALID, problem)
        path = directory / APPROVAL_FILE_NAME
        if path.is_symlink() or path.exists():
            return _refused(records.CONSOLE_APPROVAL_EXISTS)
        approver_code = records.approver_problem(approver)
        if approver_code is not None:
            return _refused(approver_code)
        approval = records.build_approval(
            approver=approver,
            approved_at=records.instant_text(_utc_now()),
            review_id=review["review_id"],
            authorization_id=review["authorization_id"],
        )
        problem = records.approval_problem(approval)
        if problem is not None:
            return _refused(records.CONSOLE_APPROVAL_INVALID, problem)
        try:
            _write_once(path, records.record_bytes(approval))
        except FileExistsError:  # CR89-IN-07: another writer's approval won the race
            return _refused(records.CONSOLE_APPROVAL_EXISTS)
        return records.ConsoleResult(records.CONSOLE_OK, "", approval)
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("approval", error))


def _spent_id_problem(workspace: Workspace, authorization_id: object) -> str | None:
    """The spent-id detail of an authorization id, or None (D88-09)."""
    ledger = store.read_consumed_ids(store_root=workspace.store, repository_root=workspace.sandbox)
    return records.spent_id_problem(
        authorization_id, v67_id=entry.V67_RUN_AUTHORIZATION_ID, ledger=ledger
    )


def _envelope_of(text: str) -> dict | None:
    """The one envelope line `main` wrote, or None when the capture is not exactly that."""
    lines = text.splitlines()
    if len(lines) != 1:
        return None
    try:
        envelope = json.loads(lines[0])
    except ValueError:
        return None
    if type(envelope) is not dict or set(envelope) != set(entry.ENVELOPE_KEYS):
        return None
    return envelope


def _start_checked(
    workspace: Workspace, review_id: object, real_root: Path
) -> records.ConsoleResult:
    """The start's checks, then the one call of `main`; the caller holds the lock.

    A malformed capture still means `main` was called: the start may have run; consult
    `list_runs` (CR88-WR-02, correcting T-88-45).
    """
    refusal = _workspace_problem(workspace, real_root)
    if refusal is not None:
        return _refused(*refusal)
    directory = _review_directory(workspace, review_id)
    if directory is None:
        return _refused(records.CONSOLE_REVIEW_UNKNOWN)
    review = json.loads((directory / REVIEW_FILE_NAME).read_bytes())
    problem = _review_problem_for(review, review_id)
    if problem is not None:
        return _refused(records.CONSOLE_REVIEW_INVALID, problem)
    approval_path = directory / APPROVAL_FILE_NAME
    if approval_path.is_symlink() or approval_path.exists():
        if _is_link(approval_path) or not approval_path.is_file():
            return _refused(records.CONSOLE_APPROVAL_INVALID, _APPROVAL_NOT_A_FILE_DETAIL)
    else:
        return _refused(records.CONSOLE_APPROVAL_MISSING)
    approval = json.loads(approval_path.read_bytes())
    problem = records.approval_problem(approval)
    if problem is None and (
        approval["review_id"] != review["review_id"]
        or approval["authorization_id"] != review["authorization_id"]
    ):
        problem = "the approval is not this review's approval"
    if problem is not None:
        return _refused(records.CONSOLE_APPROVAL_INVALID, problem)
    detail = _sandbox_problem(workspace, real_root)
    if detail is not None:
        return _refused(records.CONSOLE_SANDBOX_REFUSED, detail)
    detail = _spent_id_problem(workspace, review["authorization_id"])
    if detail is not None:
        return _refused(records.CONSOLE_AUTHORIZATION_SPENT, detail)
    commit = read_commit(real_root / ".git")
    if commit is None:
        return _refused(records.CONSOLE_COMMIT_UNREADABLE)
    request_path = directory / REQUEST_FILE_NAME
    authorization_path = directory / AUTHORIZATION_FILE_NAME
    if _is_link(request_path) or _is_link(authorization_path):  # CR89-IN-08
        return _refused(records.CONSOLE_REVIEW_INVALID, _OUTPUT_LINK_DETAIL)
    request_path.write_bytes(records.record_bytes(records.build_request(review)))
    authorization_path.write_bytes(
        records.record_bytes(records.build_authorization(review, approval))
    )
    argv = [
        "--request",
        str(request_path),
        "--authorization",
        str(authorization_path),
        "--fixture-dir",
        str(real_root.joinpath("tests", "demo3_run_fixtures", review["corpus"])),
        "--store-root",
        str(workspace.store),
        "--repository-root",
        str(workspace.sandbox),
        "--now",
        records.instant_text(_utc_now()),
        "--hayes-commit",
        commit,
    ]
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = entry.main(argv)
    envelope = _envelope_of(buffer.getvalue())
    if envelope is None:
        return records.ConsoleResult(
            records.CONSOLE_ENVELOPE_MALFORMED, "", {"exit_code": code, "envelope": None}
        )
    return records.ConsoleResult(
        records.CONSOLE_RUN_ANSWERED, "", {"exit_code": code, "envelope": envelope}
    )


def start_run(
    workspace: Workspace, review_id: str, *, real_root: Path = _REAL_ROOT
) -> records.ConsoleResult:
    """Start one fixture run of an approved review through the run service (D88-04, D88-06).

    A start that finds another in progress is refused CONSOLE_BUSY; nothing is queued. Every
    pre-check of the run itself stays in service code.
    """
    if not _START_LOCK.acquire(blocking=False):
        return _refused(records.CONSOLE_BUSY)
    try:
        return _start_checked(workspace, review_id, real_root)
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("start", error))
    finally:
        _START_LOCK.release()


def list_runs(workspace: Workspace, *, real_root: Path = _REAL_ROOT) -> records.ConsoleResult:
    """List the workspace store's runs, each read through the store (D88-15).

    A directory the store refuses is listed with its refusal, never hidden.
    """
    try:
        refusal = _workspace_problem(workspace, real_root)
        if refusal is not None:
            return _refused(*refusal)
        runs = workspace.store / store.RUNS_DIRECTORY_NAME
        if not runs.is_dir():
            return records.ConsoleResult(records.CONSOLE_OK, "", ())
        rows = []
        # By the name's text: a Windows path sorts without case, which would not be by name.
        for child in sorted(runs.iterdir(), key=lambda path: path.name):
            try:
                manifest, events = store.read_run(
                    run_id=child.name,
                    store_root=workspace.store,
                    repository_root=workspace.sandbox,
                )
            except store.StoreRefusedError as exc:
                rows.append({"run_id": child.name, "refusal": exc.code})
            except ValueError:
                rows.append({"run_id": child.name, "refusal": _NOT_A_RUN_DETAIL})
            else:
                rows.append(
                    {
                        "run_id": child.name,
                        "manifest": json.loads(manifest),
                        "event_count": len(events),
                    }
                )
        return records.ConsoleResult(records.CONSOLE_OK, "", tuple(rows))
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("listing", error))


def read_review(
    workspace: Workspace, review_id: str, *, real_root: Path = _REAL_ROOT
) -> records.ConsoleResult:
    """The review and its approval (or None), read under the workspace guard.

    Agent pick (Q8), not a ruling: this read lives in the core so the adapter never reads
    `reviews/` itself and so never bypasses the guard (CR88-WR-04).
    """
    try:
        refusal = _workspace_problem(workspace, real_root)
        if refusal is not None:
            return _refused(*refusal)
        directory = _review_directory(workspace, review_id)
        if directory is None:
            return _refused(records.CONSOLE_REVIEW_UNKNOWN)
        review = json.loads((directory / REVIEW_FILE_NAME).read_bytes())
        problem = _review_problem_for(review, review_id)
        if problem is not None:
            return _refused(records.CONSOLE_REVIEW_INVALID, problem)
        approval = None
        approval_path = directory / APPROVAL_FILE_NAME
        if approval_path.is_symlink() or approval_path.exists():
            if _is_link(approval_path) or not approval_path.is_file():
                return _refused(records.CONSOLE_APPROVAL_INVALID, _APPROVAL_NOT_A_FILE_DETAIL)
            approval = json.loads(approval_path.read_bytes())
            problem = records.approval_problem(approval)
            if problem is None and (
                approval["review_id"] != review["review_id"]
                or approval["authorization_id"] != review["authorization_id"]
            ):
                problem = _NOT_THIS_APPROVAL_DETAIL
            if problem is not None:
                return _refused(records.CONSOLE_APPROVAL_INVALID, problem)
        return records.ConsoleResult(records.CONSOLE_OK, "", (review, approval))
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("review", error))


def pinned_package_kind(
    workspace: Workspace, *, real_root: Path = _REAL_ROOT
) -> records.ConsoleResult:
    """The document kind of the sandbox copy of the pinned applicability records.

    Agent pick (Q8), not a ruling: the sandbox byte copy is read, the copy `main` itself reads
    (D88-03), under the workspace guard; an altered copy answers None.
    """
    try:
        refusal = _workspace_problem(workspace, real_root)
        if refusal is not None:
            return _refused(*refusal)
        copy = workspace.sandbox.joinpath(*entry.PINNED_APPLICABILITY_RELATIVE_PATH.split("/"))
        data = json.loads(copy.read_bytes().decode("utf-8"))
        return records.ConsoleResult(records.CONSOLE_OK, "", fixture_run.document_kind_of(data))
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("workspace", error))


class RunRecords(NamedTuple):
    """One run's bytes as the store gives them, with the fixture manifest the run binds."""

    run_id: str
    manifest: bytes
    events: tuple[tuple[str, bytes], ...]
    package: bytes | None
    terminal: bytes | None
    fixture: bytes


def _run_id_problem(run_id: object) -> bool:
    """True unless `run_id` is a str of the run-service run id shape (D90-05)."""
    return not (type(run_id) is str and re.fullmatch(citations.RUN_ID_PATTERN, run_id))


def _fixture_for(manifest: dict, real_root: Path) -> bytes:
    """The bytes of the corpus manifest the run binds by digest, else the first corpus's.

    Agent pick (Q8), not a ruling: an unbound first corpus is passed on so that the read model
    itself refuses it READ_RECORDS_NOT_BOUND.
    """
    candidates = [
        real_root.joinpath("tests", "demo3_run_fixtures", name, "manifest.json").read_bytes()
        for name in records.CORPUS_NAMES
    ]
    for data in candidates:
        if labels.fixture_manifest_bound(manifest, json.loads(data)):
            return data
    return candidates[0]


def _read_run(workspace: Workspace, run_id: object, real_root: Path) -> records.ConsoleResult:
    """A run's records read through the store; callers run the workspace guard first."""
    if _run_id_problem(run_id):
        return _refused(records.CONSOLE_RUN_UNKNOWN)
    try:
        manifest, events = store.read_run(
            run_id=run_id, store_root=workspace.store, repository_root=workspace.sandbox
        )
        package, terminal = store.read_sealed_files(
            run_id=run_id, store_root=workspace.store, repository_root=workspace.sandbox
        )
    except store.StoreRefusedError as refused:
        if refused.code == store.STORE_RUN_ABSENT:
            return _refused(records.CONSOLE_RUN_UNKNOWN)
        return _refused(refused.code)
    except ValueError:
        return _refused(records.CONSOLE_RUN_UNKNOWN)
    fixture = _fixture_for(json.loads(manifest), real_root)
    found = RunRecords(run_id, manifest, tuple(events), package, terminal, fixture)
    return records.ConsoleResult(records.CONSOLE_OK, "", found)


def _records_map(found: RunRecords) -> dict[str, bytes]:
    """The store-relative records map of one run, for the report's claim check."""

    def path(file_name: str) -> str:
        return citations.store_citation(found.run_id, file_name).split("#", 1)[0]

    run_records: dict[str, bytes] = {path("manifest.json"): found.manifest}
    if found.terminal is not None:
        run_records[path("terminal.json")] = found.terminal
    if found.package is not None:
        run_records[path("package.json")] = found.package
    for name, data in found.events:
        run_records[path("events/" + name)] = data
    return run_records


def _event_states(found: RunRecords) -> tuple[tuple[str, str], ...]:
    """The (sequence, state) pair of each event file name; an unknown name is never shown."""
    states = []
    for name, _data in found.events:
        match = re.fullmatch(_EVENT_NAME_PATTERN, name)
        if match is None:
            states.append(("----", "UNRECOGNISED"))
        else:
            states.append((match.group(1), match.group(2)))
    return tuple(states)


def _claim_problem(mismatches: list) -> int | None:
    """The mismatch count when the report's claims do not all re-resolve, else None (D90-12)."""
    if mismatches:
        return len(mismatches)
    return None


def _label_problem(results: dict) -> bool:
    """True when the results' run label is not the fixture-run label (SC1)."""
    return results["run"]["run_label"]["case"] != labels.RUN_CASE_FIXTURE


def _build_results(found: RunRecords) -> records.ConsoleResult:
    """The read model's results of a sealed fixture run, each refusal returned as its code."""
    if found.terminal is None:
        return _refused(records.CONSOLE_RUN_NOT_SEALED)
    try:
        results = read_model.build_results(
            package=found.package,
            manifest=found.manifest,
            terminal=found.terminal,
            events=found.events,
            fixture_manifest=found.fixture,
        )
    except _REFUSALS as refused:
        return _refused(refused.code)
    if _label_problem(results):
        return _refused(records.CONSOLE_RUN_NOT_FIXTURE)
    return records.ConsoleResult(records.CONSOLE_OK, "", results)


def _guarded_read(workspace: object, run_id: object, real_root: Path) -> records.ConsoleResult:
    """The workspace guard, then the store read of the run."""
    refusal = _workspace_problem(workspace, real_root)
    if refusal is not None:
        return _refused(*refusal)
    return _read_run(workspace, run_id, real_root)


def read_run_records(
    workspace: Workspace, run_id: str, *, real_root: Path = _REAL_ROOT
) -> records.ConsoleResult:
    """A run's manifest, events, package, terminal and fixture manifest, read through the store.

    D90-05: the run id is shape-checked before any store read, under the workspace guard.
    """
    try:
        return _guarded_read(workspace, run_id, real_root)
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("inspection", error))


def run_status(
    workspace: Workspace, run_id: str, *, real_root: Path = _REAL_ROOT
) -> records.ConsoleResult:
    """Run Status data: the manifest, the recorded event states and the results step's code.

    D90-05, D90-08: an unsealed run is shown with its recorded events and a coded notice; the
    event list is the store's, not a verified chain.
    """
    try:
        read = _guarded_read(workspace, run_id, real_root)
        if read.code != records.CONSOLE_OK:
            return read
        found = read.value
        built = _build_results(found)
        label = None
        if built.code == records.CONSOLE_OK:
            label = built.value["run"]["run_label"]
        status = {
            "run_id": found.run_id,
            "manifest": json.loads(found.manifest),
            "event_states": _event_states(found),
            "sealed": found.terminal is not None,
            "results_code": built.code,
            "run_label": label,
        }
        return records.ConsoleResult(records.CONSOLE_OK, "", status)
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("inspection", error))


def run_results(
    workspace: Workspace, run_id: str, *, real_root: Path = _REAL_ROOT
) -> records.ConsoleResult:
    """The read model's results of a sealed run, each refusal returned as its code (D90-10)."""
    try:
        read = _guarded_read(workspace, run_id, real_root)
        if read.code != records.CONSOLE_OK:
            return read
        return _build_results(read.value)
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("inspection", error))


def results_download(
    workspace: Workspace, run_id: str, *, real_root: Path = _REAL_ROOT
) -> records.ConsoleResult:
    """The canonical results JSON bytes of a sealed run (D90-13)."""
    try:
        read = _guarded_read(workspace, run_id, real_root)
        if read.code != records.CONSOLE_OK:
            return read
        built = _build_results(read.value)
        if built.code != records.CONSOLE_OK:
            return built
        return records.ConsoleResult(records.CONSOLE_OK, "", records.record_bytes(built.value))
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("inspection", error))


def report_download(
    workspace: Workspace, run_id: str, *, real_root: Path = _REAL_ROOT
) -> records.ConsoleResult:
    """The report text of a sealed run, refused when a claim does not re-resolve (D90-12).

    The report is rendered once and checked once; a mismatch answers its count, never its lines.
    """
    try:
        read = _guarded_read(workspace, run_id, real_root)
        if read.code != records.CONSOLE_OK:
            return read
        found = read.value
        built = _build_results(found)
        if built.code != records.CONSOLE_OK:
            return built
        try:
            text = report.render_report(
                package=found.package,
                manifest=found.manifest,
                terminal=found.terminal,
                events=found.events,
                fixture_manifest=found.fixture,
            )
            mismatches = report.claim_mismatches(
                text, records=_records_map(found), fixture_manifest=found.fixture
            )
        except _REFUSALS as refused:
            return _refused(refused.code)
        count = _claim_problem(mismatches)
        if count is not None:
            return records.ConsoleResult(records.CONSOLE_REPORT_MISMATCH, "", count)
        return records.ConsoleResult(records.CONSOLE_OK, "", text)
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("inspection", error))


def control_detail(
    workspace: Workspace, run_id: str, control_id: str, *, real_root: Path = _REAL_ROOT
) -> records.ConsoleResult:
    """Control Detail data: the results row and each cited record resolved (D90-09).

    The control id must be one of the run manifest's controls (D90-05). Each cited record of the
    control carries its citation, its origin and the value the citation resolves to inside this
    run's own records; a citation that fails to resolve gets its own code and a None value while
    the other entries still resolve. A refused origin mapping refuses the whole detail.
    """
    try:
        read = _guarded_read(workspace, run_id, real_root)
        if read.code != records.CONSOLE_OK:
            return read
        found = read.value
        manifest = json.loads(found.manifest)
        if type(control_id) is not str or control_id not in manifest["control_ids"]:
            return _refused(records.CONSOLE_CONTROL_UNKNOWN)
        built = _build_results(found)
        if built.code != records.CONSOLE_OK:
            return built
        row = next(
            control for control in built.value["controls"] if control["control_id"] == control_id
        )
        if found.package is None:
            return records.ConsoleResult(records.CONSOLE_OK, "", {"row": row, "citations": ()})
        return _cited_entries(found, manifest, control_id, row)
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("inspection", error))


def review_run_id(
    workspace: Workspace, review_id: str, *, real_root: Path = _REAL_ROOT
) -> records.ConsoleResult:
    """The run id of a review's ledger entry, or None with no ledger entry (D90-06).

    The review is read under the guard first; the ledger entry of its authorization id is then
    read through the store reader, never by a path, and nothing is held in memory. A run id that
    is not of the run-service shape answers CONSOLE_RUN_UNKNOWN; a store refusal answers its
    code with no detail.
    """
    try:
        found = read_review(workspace, review_id, real_root=real_root)
        if found.code != records.CONSOLE_OK:
            return found
        review = found.value[0]
        try:
            ledger_entry = store.read_consumption(
                authorization_id=review["authorization_id"],
                store_root=workspace.store,
                repository_root=workspace.sandbox,
            )
        except store.StoreRefusedError as refused:
            return _refused(refused.code)
        if ledger_entry is None:
            return records.ConsoleResult(records.CONSOLE_OK, "", None)
        entry_record = json.loads(ledger_entry)
        run_id = entry_record.get("run_id") if type(entry_record) is dict else None
        if _run_id_problem(run_id):
            return _refused(records.CONSOLE_RUN_UNKNOWN)
        return records.ConsoleResult(records.CONSOLE_OK, "", run_id)
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("inspection", error))


def _cited_entries(
    found: RunRecords, manifest: dict, control_id: str, row: dict
) -> records.ConsoleResult:
    """The Control Detail value of a packaged run: the row and one entry per cited record.

    Agent picks (Q8), not rulings: the control is found in the package by its id, never by its
    manifest position; an origin refusal refuses the whole detail with its code.

    CR90-IN-04: each citation is resolved against a records map holding the same package bytes
    it was built from, so the per-citation coded row is reachable only by monkeypatching
    `citations.resolve_store_citation`; the value shown is the package's cited-record
    descriptor, not the evidence record itself.
    """
    package = json.loads(found.package)
    position = next(
        index
        for index, control in enumerate(package["controls"])
        if control["control_id"] == control_id
    )
    try:
        origins = labels.cited_record_origins(
            package=package, manifest=manifest, fixture_manifest=json.loads(found.fixture)
        )
    except labels.LabelRefused as refused:
        return _refused(refused.code)
    run_records = _records_map(found)
    entries = []
    for index in range(len(package["controls"][position]["cited_records"])):
        citation = citations.store_citation(
            found.run_id, "package.json", "controls", position, "cited_records", index
        )
        cited = {
            "citation": citation,
            "origin": origins[control_id][index],
            "code": None,
            "value": None,
        }
        try:
            cited["value"] = citations.resolve_store_citation(citation, run_records)
        except citations.CitationRefused as refused:
            cited["code"] = refused.code
        entries.append(cited)
    return records.ConsoleResult(records.CONSOLE_OK, "", {"row": row, "citations": tuple(entries)})
