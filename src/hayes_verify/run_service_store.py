"""The run store's impure half: root refusals, exclusive publishes, submit, append and read.

Decisions D42-01..D42-06, D42-17 and D42-19, and rulings R42-01, R42-02 and R42-03, are carried out
here. The pure half, `run_service_chain`, builds every record and verifies every log; this module
only places those bytes on disk and reads them back.

Layout below the injected store root:

* `<store_root>/runs/<run_id>/manifest.json`
* `<store_root>/runs/<run_id>/events/NNNN-<STATE>.json`
* `<store_root>/runs/<run_id>/package.json` and `terminal.json` (R43-01)
* `<store_root>/journal/NNNNNN-<REASON_CODE>.json`
* `<store_root>/consumed/<authorization_id>.json` (D44-01)

The store root must already exist; it is never created (D42-02). It is refused, before anything is
created, when it is at or under `evidence/` or `generated/` of the repository root, at or under
`.planning/`, equal to the repository root, absent, or itself a link or junction (D42-01). A
repository root that is not an existing directory containing `.git` refuses with
`STORE_ROOT_UNDER_PROTECTED_TREE`, because it cannot guard the protected trees (WR42-02). The
check runs as a first-match chain of `(CODE, predicate_name)` pairs whose predicates are looked up
by name at call time, and the protected-tree identity walk is copied from the demo3 fixture entry
and the certified package writer, never imported (D42-03). Below the root, every write and read
refuses with the same `STORE_ROOT_IS_A_LINK` when any existing component from the root down to the
record (`runs`, `runs/<run_id>`, `events`, `journal`, `consumed`, the record itself) is a link or
junction (review ruling CR42-01, "Reuse STORE_ROOT_IS_A_LINK").

`store_root` and `repository_root` are required keyword-only arguments of every public function.
Nothing is discovered from the environment, the module location or the working directory (D42-04,
T-1-28). Every instant and the Hayes code commit are injected too (D42-13).

A written record is never deleted or overwritten (D42-06, R42-01). Each record is published by
`tempfile.mkstemp` in the target directory, an `os.write` loop, `os.fsync`, `os.close`, then
`os.link` to its final name: an existing name refuses with `STORE_RECORD_EXISTS`, and there is no
rename or replace fallback and no existence pre-check, because the link is the enforcement. The
only removal in this module is of the temporary name `mkstemp` returned, in `_remove_temporary`.

An accepted request opens a run: its manifest, then RECEIVED, VALIDATED and AUTHORIZED, all at the
one injected `now` (D42-17). A refused request writes one journal entry and no run directory
(D42-19); the entry records the request's `run_authorization_id` when well formed (R42-03). An
invalid `now`, a ledger that is not a `frozenset`, a malformed Hayes commit and a malformed fixture
corpus digest are caller errors, raised before anything is written and never journaled (R42-02).

A read that fails is a `StoreRefusedError` carrying only the error's type name, never a raw
`OSError`: `STORE_LOG_NOT_INTACT` under `runs/<run_id>/` and `STORE_JOURNAL_NOT_INTACT` under
`journal/` (review rulings WR42-05 and Q4).
"""

from __future__ import annotations

import json
import os
import re
import tempfile
from pathlib import Path
from typing import Final

from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request_contract

PROTECTED_DIRECTORY_NAMES: Final[tuple[str, ...]] = ("evidence", "generated")
PLANNING_DIRECTORY_NAMES: Final[tuple[str, ...]] = (".planning",)

RUNS_DIRECTORY_NAME: Final[str] = "runs"
EVENTS_DIRECTORY_NAME: Final[str] = "events"
JOURNAL_DIRECTORY_NAME: Final[str] = "journal"
MANIFEST_FILE_NAME: Final[str] = "manifest.json"
PACKAGE_FILE_NAME: Final[str] = "package.json"
TERMINAL_FILE_NAME: Final[str] = "terminal.json"

# Copied from the certified package writer: the Windows mount-point (junction) reparse tag and the
# two extended-length prefixes that `os.path.realpath` never strips on its own.
_WINDOWS_MOUNT_POINT_TAG: Final[int] = 0xA0000003
_UNC_EXTENDED_PREFIX: Final[str] = "\\\\?\\UNC\\"
_EXTENDED_PREFIX: Final[str] = "\\\\?\\"

STORE_ROOT_UNDER_PROTECTED_TREE: Final[str] = "STORE_ROOT_UNDER_PROTECTED_TREE"
STORE_ROOT_UNDER_PLANNING: Final[str] = "STORE_ROOT_UNDER_PLANNING"
STORE_ROOT_IS_REPOSITORY_ROOT: Final[str] = "STORE_ROOT_IS_REPOSITORY_ROOT"
STORE_ROOT_ABSENT: Final[str] = "STORE_ROOT_ABSENT"
STORE_ROOT_IS_A_LINK: Final[str] = "STORE_ROOT_IS_A_LINK"

_ROOT_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (STORE_ROOT_UNDER_PROTECTED_TREE, "_root_outside_protected_trees"),
    (STORE_ROOT_UNDER_PLANNING, "_root_outside_planning"),
    (STORE_ROOT_IS_REPOSITORY_ROOT, "_root_is_not_the_repository_root"),
    (STORE_ROOT_ABSENT, "_root_exists"),
    (STORE_ROOT_IS_A_LINK, "_root_unlinked"),
)
ROOT_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _name in _ROOT_CHECKS)

STORE_RECORD_EXISTS: Final[str] = "STORE_RECORD_EXISTS"
STORE_WRITE_FAILED: Final[str] = "STORE_WRITE_FAILED"
STORE_RUN_ABSENT: Final[str] = "STORE_RUN_ABSENT"
STORE_LOG_NOT_INTACT: Final[str] = "STORE_LOG_NOT_INTACT"
STORE_TRANSITION_ILLEGAL: Final[str] = "STORE_TRANSITION_ILLEGAL"
STORE_SEQUENCE_TAKEN: Final[str] = "STORE_SEQUENCE_TAKEN"
STORE_JOURNAL_NOT_INTACT: Final[str] = "STORE_JOURNAL_NOT_INTACT"
STORE_JOURNAL_SEQUENCE_TAKEN: Final[str] = "STORE_JOURNAL_SEQUENCE_TAKEN"

_APPEND_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (STORE_LOG_NOT_INTACT, "_log_intact"),
    (STORE_TRANSITION_ILLEGAL, "_step_legal"),
    (STORE_SEQUENCE_TAKEN, "_sequence_free"),
)
APPEND_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _name in _APPEND_CHECKS)

_JOURNAL_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (STORE_JOURNAL_NOT_INTACT, "_journal_intact"),
    (STORE_JOURNAL_SEQUENCE_TAKEN, "_journal_sequence_free"),
)
JOURNAL_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _name in _JOURNAL_CHECKS)

WRITE_REFUSAL_CODES: Final[tuple[str, ...]] = (
    STORE_RECORD_EXISTS,
    STORE_WRITE_FAILED,
    STORE_RUN_ABSENT,
    *APPEND_REFUSAL_CODES,
    *JOURNAL_REFUSAL_CODES,
)

SUBMISSION_RUN_OPENED: Final[str] = "RUN_OPENED"
SUBMISSION_JOURNALED: Final[str] = "REQUEST_JOURNALED"

_TEMPORARY_PREFIX: Final[str] = ".record-"
_TEMPORARY_SUFFIX: Final[str] = ".tmp"
_RECORD_SUFFIX: Final[str] = ".json"


class StoreRefusedError(RuntimeError):
    """A store refusal: `code` is one of this module's `STORE_*` codes.

    The detail never carries an operating-system error message, only its type name.
    """

    def __init__(self, code: str, *, detail: str = "") -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.detail = detail


def _write_failed(operation: str, exc: OSError) -> StoreRefusedError:
    return StoreRefusedError(STORE_WRITE_FAILED, detail=f"{operation}: {type(exc).__name__}")


# ---------------------------------------------------------------------------------------------
# Root refusal (D42-01..D42-04): helpers copied from the certified writer and the demo3 fixture
# entry, never imported (D42-03)
# ---------------------------------------------------------------------------------------------


def _is_path_like(value: object) -> bool:
    return isinstance(value, (str, Path))


def _strip_extended_prefix(text: str) -> str:
    """Map a leading extended UNC prefix to a share prefix and drop a leading extended prefix."""
    if text.startswith(_UNC_EXTENDED_PREFIX):
        return "\\\\" + text[len(_UNC_EXTENDED_PREFIX) :]
    if text.startswith(_EXTENDED_PREFIX):
        return text[len(_EXTENDED_PREFIX) :]
    return text


def _normalised(path: object) -> Path:
    """`os.path.realpath(path)` (non-strict), with the extended-length prefix stripped."""
    return Path(_strip_extended_prefix(os.path.realpath(path)))


def _is_reparse_link(path: object) -> bool:
    """True for a directory junction or a symlink; False, never raising, when it cannot be read.

    `os.path.islink` is False for a junction, so the mount-point reparse tag is checked too.
    """
    try:
        if os.path.islink(path):
            return True
        return getattr(os.lstat(path), "st_reparse_tag", 0) == _WINDOWS_MOUNT_POINT_TAG
    except OSError:
        return False


def _folded_parts(path: Path) -> tuple[str, ...]:
    """The parts of `path` after the writer's resolution, each folded for comparison."""
    return tuple(part.casefold() for part in _normalised(path).parts)


def _identity_of(path: Path) -> tuple[int, int] | None:
    """The (device, index) identity of what `path` names, links followed; None when absent."""
    try:
        found = path.stat()
    except FileNotFoundError:
        return None
    return (found.st_dev, found.st_ino)


def _identity_walk_forms(store_root: Path) -> tuple[Path, ...]:
    """The two forms whose ancestors are read for identity: absolute with links kept, and as the
    certified writer resolves it."""
    return (Path(store_root).absolute(), _normalised(Path(store_root)))


def _identity_reaches(store_root: Path, repository_root: Path, names: tuple[str, ...]) -> bool:
    """True (refuse) when the store root is, or lies under, an existing directory `names` of the
    repository root by filesystem identity, or when identity cannot be decided."""
    namespace = globals()
    try:
        held: list[tuple[int, int]] = []
        for name in names:
            identity = namespace["_identity_of"](Path(repository_root) / name)
            if identity is not None:
                held.append(identity)
        if not held:
            return False
        if any(identity[1] == 0 for identity in held):
            return True
        for form in namespace["_identity_walk_forms"](store_root):
            for location in (form, *form.parents):
                found = namespace["_identity_of"](location)
                if found is None:
                    continue
                if found in held or found[1] == 0:
                    return True
    except (OSError, ValueError):
        return True
    return False


def _resolved_location_is_not_local(store_root: Path) -> bool:
    """True (refuse) unless the resolved path starts with one ASCII drive letter and a colon. A
    share, an extended share and a form with no drive cannot be decided by identity."""
    drive = _normalised(Path(store_root)).drive
    return not (len(drive) == 2 and drive[1] == ":" and drive[0].isascii() and drive[0].isalpha())


def _root_outside_named_trees(
    store_root: object, repository_root: object, names: tuple[str, ...]
) -> bool:
    """True when the store root is neither one of the `names` directories of the repository root
    nor inside one, by folded text, locality and identity. A non-path argument refuses."""
    if not _is_path_like(store_root) or not _is_path_like(repository_root):
        return False
    try:
        root = _folded_parts(Path(store_root))
        for name in names:
            named = _folded_parts(Path(repository_root) / name)
            if root[: len(named)] == named:
                return False
        if globals()["_resolved_location_is_not_local"](store_root):
            return False
        if globals()["_identity_reaches"](store_root, repository_root, names):
            return False
    except (OSError, ValueError):
        return False
    return True


def _is_repository_root(repository_root: object) -> bool:
    """True when the repository root is an existing directory containing `.git` (WR42-02)."""
    if not _is_path_like(repository_root):
        return False
    try:
        return Path(repository_root).is_dir() and (Path(repository_root) / ".git").exists()
    except (OSError, ValueError):
        return False


def _root_outside_protected_trees(store_root: object, repository_root: object) -> bool:
    """True when the store root is outside `evidence/` and `generated/` (D42-01). A repository
    root that is not an existing directory containing `.git` cannot guard those trees, so it
    refuses too (review ruling WR42-02)."""
    if not globals()["_is_repository_root"](repository_root):
        return False
    return _root_outside_named_trees(store_root, repository_root, PROTECTED_DIRECTORY_NAMES)


def _root_outside_planning(store_root: object, repository_root: object) -> bool:
    """True when the store root is outside `.planning/` (D42-01)."""
    return _root_outside_named_trees(store_root, repository_root, PLANNING_DIRECTORY_NAMES)


def _root_is_not_the_repository_root(store_root: object, repository_root: object) -> bool:
    """False when the store root is the repository root by folded resolved text or by identity."""
    if not _is_path_like(store_root) or not _is_path_like(repository_root):
        return False
    try:
        if _folded_parts(Path(store_root)) == _folded_parts(Path(repository_root)):
            return False
        mine = _identity_of(Path(store_root))
        theirs = _identity_of(Path(repository_root))
        if mine is not None and mine == theirs:
            return False
    except (OSError, ValueError):
        return False
    return True


def _root_exists(store_root: object, repository_root: object) -> bool:
    """True when the store root exists and is a directory. The store never creates it."""
    if not _is_path_like(store_root):
        return False
    try:
        return Path(store_root).is_dir()
    except (OSError, ValueError):
        return False


def _is_link(path: Path) -> bool:
    return path.is_symlink() or path.is_junction()


def _root_unlinked(store_root: object, repository_root: object) -> bool:
    """True when the store root, as given and made absolute, is not itself a link or junction."""
    if not _is_path_like(store_root):
        return False
    try:
        candidate = Path(store_root).absolute()
        return not _is_link(candidate) and not _is_reparse_link(candidate)
    except (OSError, ValueError):
        return False


def _first_refusal(checks: tuple[tuple[str, str], ...], *arguments: object) -> str | None:
    """The code of the first predicate in `checks` that does not hold, or None."""
    namespace = globals()
    for code, predicate_name in checks:
        if not namespace[predicate_name](*arguments):
            return code
    return None


def store_root_refusal(*, store_root: Path, repository_root: Path) -> str | None:
    """The first root refusal code, or None. Reads only; creates nothing (D42-01, D42-04)."""
    return globals()["_first_refusal"](_ROOT_CHECKS, store_root, repository_root)


def _require_root(store_root: Path, repository_root: Path) -> Path:
    code = store_root_refusal(store_root=store_root, repository_root=repository_root)
    if code is not None:
        raise StoreRefusedError(code, detail="the store root is refused")
    return Path(store_root)


def _link_free(store_root: object, path: object) -> bool:
    """True when no existing component of `path` below the store root, `path` itself included,
    is a link or junction; False when that cannot be decided (review ruling CR42-01)."""
    try:
        current = Path(store_root)
        for part in Path(path).relative_to(current).parts:
            current = current / part
            if os.path.lexists(current) and (_is_link(current) or _is_reparse_link(current)):
                return False
    except (OSError, TypeError, ValueError):
        return False
    return True


def _require_link_free(store_root: Path, *paths: Path) -> None:
    """Refuse with `STORE_ROOT_IS_A_LINK` when a store-owned component of any path is a link.

    The check is not atomic with the write that follows it: a link swapped in between them by a
    same-host process racing the store is an accepted risk (threat T-42-44, round-2 ruling
    R2-WR42-01), the same class as T-42-07.
    """
    for path in paths:
        if not _link_free(store_root, path):
            raise StoreRefusedError(STORE_ROOT_IS_A_LINK, detail="a link below the store root")


# ---------------------------------------------------------------------------------------------
# Exclusive publish (D42-06, R42-01)
# ---------------------------------------------------------------------------------------------


def _remove_temporary(tmp_name: str) -> None:
    """Remove the temporary name `mkstemp` returned; the module's only removal. Never raises."""
    try:
        os.unlink(tmp_name)
    except OSError:
        return


def _publish_exclusive(data: bytes, *, record_path: Path) -> None:
    """Publish `data` at `record_path`, which must not exist. The link is the enforcement."""
    try:
        fd, tmp_name = tempfile.mkstemp(
            prefix=_TEMPORARY_PREFIX, suffix=_TEMPORARY_SUFFIX, dir=record_path.parent
        )
    except OSError as exc:
        raise _write_failed("create a temporary file", exc) from exc
    try:
        try:
            try:
                view = memoryview(data)
                while view:
                    view = view[os.write(fd, view) :]
                os.fsync(fd)
            finally:
                os.close(fd)
        except OSError as exc:
            raise _write_failed("write and fsync", exc) from exc
        try:
            os.link(tmp_name, record_path)
        except FileExistsError as exc:
            raise StoreRefusedError(STORE_RECORD_EXISTS, detail=record_path.name) from exc
        except OSError as exc:
            raise _write_failed("publish", exc) from exc
    finally:
        _remove_temporary(tmp_name)


# ---------------------------------------------------------------------------------------------
# Directories and listings
# ---------------------------------------------------------------------------------------------


def _run_directory(store_root: Path, run_id: object) -> Path:
    """The run directory; a run id that is not `SVC-` and 64 lowercase hex is refused first."""
    if type(run_id) is not str or re.fullmatch(chain.RUN_ID_PATTERN, run_id) is None:
        raise ValueError("run_id is not SVC- followed by 64 lowercase hex")
    return Path(store_root) / RUNS_DIRECTORY_NAME / run_id


def _is_record_name(name: str) -> bool:
    return not name.startswith(".") and name.endswith(_RECORD_SUFFIX)


def _read_failed(code: str, exc: OSError) -> StoreRefusedError:
    """A read failure as the log's own refusal code, carrying only the error's type name."""
    return StoreRefusedError(code, detail=f"read: {type(exc).__name__}")


def _records_in(directory: Path, *, store_root: Path, code: str) -> tuple[tuple[str, bytes], ...]:
    """The record files of `directory` as sorted `(name, bytes)` pairs; `()` when absent. A
    link anywhere from the store root down to a record refuses (CR42-01); a read failure
    refuses with `code` (WR42-05)."""
    _require_link_free(store_root, directory)
    try:
        if not directory.is_dir():
            return ()
        names = sorted(entry.name for entry in directory.iterdir() if _is_record_name(entry.name))
        records: list[tuple[str, bytes]] = []
        for name in names:
            _require_link_free(store_root, directory / name)
            records.append((name, (directory / name).read_bytes()))
    except OSError as exc:
        raise _read_failed(code, exc) from exc
    return tuple(records)


def _manifest_bytes(manifest_path: Path, run_id: str) -> bytes:
    """The manifest's bytes.

    Absent is `STORE_RUN_ABSENT`; present but not a file, or unreadable, is `STORE_LOG_NOT_INTACT`
    (R2-IN42-02, D49-04).
    """
    try:
        if not os.path.lexists(manifest_path):
            raise StoreRefusedError(STORE_RUN_ABSENT, detail=run_id)
        if not manifest_path.is_file():
            raise StoreRefusedError(STORE_LOG_NOT_INTACT, detail=run_id)
        return manifest_path.read_bytes()
    except OSError as exc:
        raise _read_failed(STORE_LOG_NOT_INTACT, exc) from exc


def _name_taken(directory: object, prefix: str) -> bool:
    """True when any name in `directory` starts with `prefix`, or the listing cannot be read."""
    try:
        return any(entry.name.startswith(prefix) for entry in Path(directory).iterdir())
    except (OSError, TypeError, ValueError):
        return True


# ---------------------------------------------------------------------------------------------
# Append checks (RESEARCH Pitfall 1): an exclusive name is not an exclusive sequence number
# ---------------------------------------------------------------------------------------------


def _manifest_names_run(manifest: object, run_id: object) -> bool:
    """True when `manifest` is a canonical, well-formed manifest naming `run_id` (CR42-02)."""
    document = chain.manifest_document(manifest)
    return document is not None and document["run_id"] == run_id


def _log_intact(
    events_directory: object, manifest: object, events: object, entered_state: object
) -> bool:
    """True when the manifest names the run directory and the run's log verifies with no
    finding (CR42-02)."""
    try:
        run_id = Path(events_directory).parent.name
    except TypeError:
        return False
    return _manifest_names_run(manifest, run_id) and chain.verify_chain(manifest, events) == ()


def _step_legal(
    events_directory: object, manifest: object, events: object, entered_state: object
) -> bool:
    """True when entering `entered_state` after the log's last state is a ruled transition."""
    try:
        if len(events) == 0:
            return entered_state == lifecycle.RECEIVED
        last = json.loads(events[-1][1].decode("utf-8"))
        return lifecycle.is_legal(last["entered_state"], entered_state) is True
    except (TypeError, ValueError, KeyError, IndexError, AttributeError, RecursionError):
        return False


def _sequence_free(
    events_directory: object, manifest: object, events: object, entered_state: object
) -> bool:
    """True when no name in the events directory already holds the next sequence number."""
    try:
        prefix = f"{len(events) + 1:04d}-"
    except TypeError:
        return False
    return not _name_taken(events_directory, prefix)


def _journal_intact(journal_directory: object, entries: object) -> bool:
    """True when the journal verifies with no finding."""
    return chain.verify_journal(entries) == ()


def _journal_sequence_free(journal_directory: object, entries: object) -> bool:
    """True when no name in the journal directory already holds the next sequence number."""
    try:
        prefix = f"{len(entries) + 1:06d}-"
        if not Path(journal_directory).is_dir():
            return True
    except (OSError, TypeError, ValueError):
        return False
    return not _name_taken(journal_directory, prefix)


# ---------------------------------------------------------------------------------------------
# Manifest publish: private, reached only through `submit_request` (round-2 ruling R2-WR42-03)
# ---------------------------------------------------------------------------------------------


def _write_manifest(manifest: dict, *, store_root: Path, repository_root: Path) -> str:
    """Publish a run manifest at `runs/<run_id>/manifest.json`; returns the run id.

    A manifest whose shape `manifest_for` could not have emitted, including one whose run id is
    not its own request digest, raises ValueError before anything is written (review ruling
    WR42-01). It does not check that the manifest belongs to any submitted request. That is why
    it is private and `submit_request`, which builds the manifest from the request itself, is the
    only public entry (round-2 ruling R2-WR42-03).
    """
    root = _require_root(store_root, repository_root)
    if type(manifest) is not dict or manifest.get("record_kind") != chain.MANIFEST_RECORD_KIND:
        raise ValueError("manifest is not a run-service manifest record")
    if not chain.manifest_is_well_formed(manifest):
        raise ValueError("manifest does not have the shape manifest_for emits")
    run_id = manifest.get("run_id")
    run_directory = _run_directory(root, run_id)
    events_directory = run_directory / EVENTS_DIRECTORY_NAME
    manifest_path = run_directory / MANIFEST_FILE_NAME
    data = chain.record_bytes(manifest)
    _require_link_free(root, events_directory, manifest_path)
    try:
        events_directory.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise _write_failed("create the run directory", exc) from exc
    _require_link_free(root, events_directory, manifest_path)
    _publish_exclusive(data, record_path=manifest_path)
    return run_id


# ---------------------------------------------------------------------------------------------
# Public functions: the roots are required keyword-only arguments of every one (D42-04)
# ---------------------------------------------------------------------------------------------


def append_event(
    *,
    run_id: str,
    entered_state: str,
    entered_at_utc: str,
    store_root: Path,
    repository_root: Path,
    terminal_record_sha256: str | None = None,
    reason_code: str | None = None,
) -> str:
    """Append the next event of a run after the fork guard; returns the event's file name.

    The link check is not atomic with the publish: a link swapped in between them by a same-host
    process racing the store is an accepted risk (threat T-42-44, round-2 ruling R2-WR42-01), the
    same class as T-42-07.
    """
    root = _require_root(store_root, repository_root)
    run_directory = _run_directory(root, run_id)
    manifest_path = run_directory / MANIFEST_FILE_NAME
    events_directory = run_directory / EVENTS_DIRECTORY_NAME
    _require_link_free(root, manifest_path, events_directory)
    manifest = _manifest_bytes(manifest_path, run_id)
    events = _records_in(events_directory, store_root=root, code=STORE_LOG_NOT_INTACT)
    code = _first_refusal(_APPEND_CHECKS, events_directory, manifest, events, entered_state)
    if code is not None:
        raise StoreRefusedError(code, detail=run_id)
    sequence = len(events) + 1
    previous = chain.sha256_hex(events[-1][1] if events else manifest)
    event = chain.event_for(
        run_id=run_id,
        sequence=sequence,
        entered_state=entered_state,
        entered_at_utc=entered_at_utc,
        previous_sha256=previous,
        terminal_record_sha256=terminal_record_sha256,
        reason_code=reason_code,
    )
    name = chain.event_name(sequence, entered_state)
    _require_link_free(root, events_directory)
    _publish_exclusive(chain.record_bytes(event), record_path=events_directory / name)
    return name


def read_run(
    *, run_id: str, store_root: Path, repository_root: Path
) -> tuple[bytes, tuple[tuple[str, bytes], ...]]:
    """The manifest bytes and the sorted `(name, bytes)` events of a run."""
    root = _require_root(store_root, repository_root)
    run_directory = _run_directory(root, run_id)
    manifest_path = run_directory / MANIFEST_FILE_NAME
    events_directory = run_directory / EVENTS_DIRECTORY_NAME
    _require_link_free(root, manifest_path, events_directory)
    manifest = _manifest_bytes(manifest_path, run_id)
    if not _manifest_names_run(manifest, run_id):
        raise StoreRefusedError(STORE_LOG_NOT_INTACT, detail=run_id)
    return manifest, _records_in(events_directory, store_root=root, code=STORE_LOG_NOT_INTACT)


def read_journal(*, store_root: Path, repository_root: Path) -> tuple[tuple[str, bytes], ...]:
    """The sorted `(name, bytes)` entries of the rejected-request journal; `()` when none.

    This is the operator and test read side of the journal; by design no service code consumes
    it (W2, D49-05).
    """
    root = _require_root(store_root, repository_root)
    return _records_in(
        root / JOURNAL_DIRECTORY_NAME, store_root=root, code=STORE_JOURNAL_NOT_INTACT
    )


def _terminal_record_present(run_directory: Path) -> bool:
    """True when the run already holds `terminal.json` (T-43-64, D49-03)."""
    return os.path.lexists(run_directory / TERMINAL_FILE_NAME)


def _publish_run_file(
    data: bytes, file_name: str, *, run_id: str, store_root: Path, repository_root: Path
) -> str:
    """Publish `data` once at `runs/<run_id>/<file_name>` of an opened run (R43-01).

    A package is refused `STORE_RECORD_EXISTS` once the run holds a terminal record (T-43-64,
    D49-03). The check and the exclusive publish are not one atomic step, so a terminal record
    published between them is a residual race, accepted as threat row T-49-04 because one entry
    process writes a run and `seal_problems` flags a package that wins it.
    """
    if type(data) is not bytes:
        raise TypeError("data must be bytes, not " + type(data).__name__)
    root = _require_root(store_root, repository_root)
    run_directory = _run_directory(root, run_id)
    manifest_path = run_directory / MANIFEST_FILE_NAME
    record_path = run_directory / file_name
    _require_link_free(root, manifest_path, record_path)
    _manifest_bytes(manifest_path, run_id)
    if file_name == PACKAGE_FILE_NAME and _terminal_record_present(run_directory):
        raise StoreRefusedError(STORE_RECORD_EXISTS, detail=run_id)
    _publish_exclusive(data, record_path=record_path)
    return file_name


def publish_package(data: bytes, *, run_id: str, store_root: Path, repository_root: Path) -> str:
    """Publish the run's package once as `package.json`; a second publish is refused (R43-01)."""
    return _publish_run_file(
        data,
        PACKAGE_FILE_NAME,
        run_id=run_id,
        store_root=store_root,
        repository_root=repository_root,
    )


def publish_terminal_record(
    data: bytes, *, run_id: str, store_root: Path, repository_root: Path
) -> str:
    """Publish the run's terminal record once as `terminal.json` (R43-01, TERM-01)."""
    return _publish_run_file(
        data,
        TERMINAL_FILE_NAME,
        run_id=run_id,
        store_root=store_root,
        repository_root=repository_root,
    )


def read_sealed_files(
    *, run_id: str, store_root: Path, repository_root: Path
) -> tuple[bytes | None, bytes | None]:
    """The `(package, terminal)` bytes of an opened run, each None when not yet published."""
    root = _require_root(store_root, repository_root)
    run_directory = _run_directory(root, run_id)
    manifest_path = run_directory / MANIFEST_FILE_NAME
    package_path = run_directory / PACKAGE_FILE_NAME
    terminal_path = run_directory / TERMINAL_FILE_NAME
    _require_link_free(root, manifest_path, package_path, terminal_path)
    _manifest_bytes(manifest_path, run_id)
    try:
        package = package_path.read_bytes() if package_path.is_file() else None
        terminal = terminal_path.read_bytes() if terminal_path.is_file() else None
    except OSError as exc:
        raise _read_failed(STORE_LOG_NOT_INTACT, exc) from exc
    return package, terminal


def submit_request(
    request: object,
    authorization: object,
    *,
    consumed_ids: frozenset,
    now: str,
    hayes_code_commit: str,
    fixture_corpus_sha256: str,
    store_root: Path,
    repository_root: Path,
    retained_set_sha256: str | None = None,
) -> tuple[str, str]:
    """Open a run for an accepted request, or journal a refused one (D42-17, D42-19).

    Returns `(SUBMISSION_RUN_OPENED, run_id)` or `(SUBMISSION_JOURNALED, entry_name)`. The
    authorization record is never written anywhere, and nothing is consumed here. The optional
    `retained_set_sha256` (null by default) is bound into the manifest (D45-04).
    """
    root = _require_root(store_root, repository_root)
    if not request_contract.is_utc_instant(now):
        raise ValueError(f"{request_contract.SVC_CLOCK_INSTANT_INVALID}: now is not a Z instant")
    if type(consumed_ids) is not frozenset:
        raise TypeError(
            "consumed_ids must be a frozenset of consumed authorization ids, not "
            + type(consumed_ids).__name__
        )
    if (
        type(hayes_code_commit) is not str
        or re.fullmatch(request_contract.COMMIT_SHA_PATTERN, hayes_code_commit) is None
    ):
        raise ValueError("hayes_code_commit must be a 40-hex lowercase commit")
    if (
        type(fixture_corpus_sha256) is not str
        or re.fullmatch(request_contract.DIGEST_PATTERN, fixture_corpus_sha256) is None
    ):
        raise ValueError("fixture_corpus_sha256 must be 64 lowercase hex")
    if retained_set_sha256 is not None and (
        type(retained_set_sha256) is not str
        or re.fullmatch(request_contract.DIGEST_PATTERN, retained_set_sha256) is None
    ):
        raise ValueError("retained_set_sha256 must be null or 64 lowercase hex")
    code = request_contract.evaluate_request(request, authorization, consumed_ids, now)
    if code is None:
        manifest = chain.manifest_for(
            request,
            authorization,
            hayes_code_commit=hayes_code_commit,
            fixture_corpus_sha256=fixture_corpus_sha256,
            retained_set_sha256=retained_set_sha256,
        )
        run_id = _write_manifest(manifest, store_root=root, repository_root=repository_root)
        for state in (lifecycle.RECEIVED, lifecycle.VALIDATED, lifecycle.AUTHORIZED):
            append_event(
                run_id=run_id,
                entered_state=state,
                entered_at_utc=now,
                store_root=root,
                repository_root=repository_root,
            )
        return (SUBMISSION_RUN_OPENED, run_id)
    journal_directory = root / JOURNAL_DIRECTORY_NAME
    entries = _records_in(journal_directory, store_root=root, code=STORE_JOURNAL_NOT_INTACT)
    refusal = _first_refusal(_JOURNAL_CHECKS, journal_directory, entries)
    if refusal is not None:
        raise StoreRefusedError(refusal, detail=code)
    previous = chain.sha256_hex(entries[-1][1]) if entries else chain.JOURNAL_GENESIS_SHA256
    sequence = len(entries) + 1
    entry = chain.journal_entry_for(
        sequence=sequence,
        reason_code=code,
        submitted=request,
        entered_at_utc=now,
        previous_sha256=previous,
    )
    data = chain.record_bytes(entry)
    name = chain.journal_entry_name(sequence, code)
    try:
        journal_directory.mkdir(exist_ok=True)
    except OSError as exc:
        raise _write_failed("create the journal directory", exc) from exc
    _require_link_free(root, journal_directory)
    _publish_exclusive(data, record_path=journal_directory / name)
    return (SUBMISSION_JOURNALED, name)


# ---------------------------------------------------------------------------------------------
# Consumption ledger (D44-01..D44-03)
# ---------------------------------------------------------------------------------------------

CONSUMED_DIRECTORY_NAME: Final[str] = "consumed"
STORE_LEDGER_NOT_INTACT: Final[str] = "STORE_LEDGER_NOT_INTACT"
LEDGER_REFUSAL_CODES: Final[tuple[str, ...]] = (STORE_LEDGER_NOT_INTACT,)


def _require_authorization_id(authorization_id: object) -> str:
    """The id itself; ValueError unless it is a well-formed authorization id (before any path)."""
    if (
        type(authorization_id) is not str
        or re.fullmatch(request_contract.AUTHORIZATION_ID_PATTERN, authorization_id) is None
    ):
        raise ValueError("authorization_id is not a well-formed authorization id")
    return authorization_id


def _consumption_path(root: Path, authorization_id: object) -> Path:
    """`<root>/consumed/<authorization_id>.json`; a malformed id is refused before any path."""
    checked = _require_authorization_id(authorization_id)
    return Path(root) / CONSUMED_DIRECTORY_NAME / chain.consumption_name(checked)


def publish_consumption(
    data: bytes, *, authorization_id: str, store_root: Path, repository_root: Path
) -> str:
    """Publish the ledger record of `authorization_id` once; returns its file name (D44-01).

    The bytes must be the canonical consumption record naming that id. A second publish for the
    same id, whichever run attempts it, is `STORE_RECORD_EXISTS` from the exclusive link: there
    is no existence pre-check, because the link is the enforcement (R42-01).
    """
    if type(data) is not bytes:
        raise TypeError("data must be bytes, not " + type(data).__name__)
    _require_authorization_id(authorization_id)
    document = chain.consumption_document(data)
    if document is None or document["authorization_id"] != authorization_id:
        raise ValueError("data is not the consumption record of authorization_id")
    root = _require_root(store_root, repository_root)
    consumed_directory = root / CONSUMED_DIRECTORY_NAME
    record_path = _consumption_path(root, authorization_id)
    _require_link_free(root, consumed_directory, record_path)
    try:
        consumed_directory.mkdir(exist_ok=True)
    except OSError as exc:
        raise _write_failed("create the ledger directory", exc) from exc
    _require_link_free(root, consumed_directory, record_path)
    _publish_exclusive(data, record_path=record_path)
    return record_path.name


def read_consumption(
    *, authorization_id: str, store_root: Path, repository_root: Path
) -> bytes | None:
    """The ledger record of one authorization id, or None when it was never consumed (D44-03).

    A record that is not the canonical consumption record of that id, or a read that fails, is
    `STORE_LEDGER_NOT_INTACT`.
    """
    _require_authorization_id(authorization_id)
    root = _require_root(store_root, repository_root)
    consumed_directory = root / CONSUMED_DIRECTORY_NAME
    record_path = _consumption_path(root, authorization_id)
    _require_link_free(root, consumed_directory, record_path)
    try:
        if not record_path.is_file():
            return None
        data = record_path.read_bytes()
    except OSError as exc:
        raise _read_failed(STORE_LEDGER_NOT_INTACT, exc) from exc
    document = chain.consumption_document(data)
    if document is None or document["authorization_id"] != authorization_id:
        raise StoreRefusedError(STORE_LEDGER_NOT_INTACT, detail=authorization_id)
    return data


def read_consumed_ids(*, store_root: Path, repository_root: Path) -> frozenset[str]:
    """Every consumed authorization id, from the ledger's file names (D44-03).

    Each record must be the canonical consumption record naming its own file; any other record
    file refuses the whole read with `STORE_LEDGER_NOT_INTACT` and is never skipped. An absent
    ledger is the empty set, and nothing is created.
    """
    root = _require_root(store_root, repository_root)
    records = _records_in(
        root / CONSUMED_DIRECTORY_NAME, store_root=root, code=STORE_LEDGER_NOT_INTACT
    )
    consumed: list[str] = []
    for name, data in records:
        stem = name[: -len(_RECORD_SUFFIX)]
        document = chain.consumption_document(data)
        if (
            re.fullmatch(request_contract.AUTHORIZATION_ID_PATTERN, stem) is None
            or document is None
            or document["authorization_id"] != stem
        ):
            raise StoreRefusedError(STORE_LEDGER_NOT_INTACT, detail=name)
        consumed.append(stem)
    return frozenset(consumed)


# ---------------------------------------------------------------------------------------------
# v6.7 repository consumption record (D72-01, D72-02, D72-04)
# ---------------------------------------------------------------------------------------------

V67_CONSUMPTION_RECORD_NAME: Final[str] = "v6.7-RISKMVP-CONSUMPTION.json"
V67_CLOSE_MARKER_RELATIVE_PATHS: Final[tuple[str, ...]] = (
    ".planning/v6.7-MILESTONE-AUDIT.md",
    ".planning/milestones/v6.7-MILESTONE-AUDIT.md",
)


def v67_close_marker_exists(*, repository_root: Path) -> bool:
    """True when either v6.7 close marker exists, or is a link, under the repository root.

    D72-04: a new run start is refused after the v6.7 close; the marker is the milestone audit
    file at `.planning/` or archived under `.planning/milestones/`, so no clock is read."""
    root = Path(repository_root)
    return any(
        (root / relative).exists() or (root / relative).is_symlink()
        for relative in V67_CLOSE_MARKER_RELATIVE_PATHS
    )


def v67_consumption_record_exists(*, repository_root: Path) -> bool:
    """True when the v6.7 repository consumption record exists, or is a link (D72-01, D72-02).

    The record at `<repository_root>/.planning/` is the repository-wide mark that the one v6.7
    run was consumed; a fresh store root cannot hide it."""
    path = Path(repository_root) / ".planning" / V67_CONSUMPTION_RECORD_NAME
    return path.exists() or path.is_symlink()


def publish_v67_consumption_record(data: bytes, *, repository_root: Path) -> None:
    """Publish the v6.7 record once at `<repository_root>/.planning/` (D72-01, D72-02, D72-04).

    The same exclusive publish as `_publish_exclusive` (mkstemp in the target directory, an
    `os.write` loop, `os.fsync`, `os.close`, `os.link`), written separately and never routed
    through it. The same bytes again return None (a resumed run of the same id); other bytes are
    `STORE_RECORD_EXISTS` and the record keeps its first bytes. Any other failure is
    `STORE_WRITE_FAILED`, and the temporary name is always removed."""
    directory = Path(repository_root) / ".planning"
    record_path = directory / V67_CONSUMPTION_RECORD_NAME
    try:
        fd, tmp_name = tempfile.mkstemp(
            prefix=_TEMPORARY_PREFIX, suffix=_TEMPORARY_SUFFIX, dir=directory
        )
    except OSError as exc:
        raise _write_failed("create a temporary file", exc) from exc
    try:
        try:
            try:
                view = memoryview(data)
                while view:
                    view = view[os.write(fd, view) :]
                os.fsync(fd)
            finally:
                os.close(fd)
        except OSError as exc:
            raise _write_failed("write and fsync", exc) from exc
        try:
            os.link(tmp_name, record_path)
        except FileExistsError as exc:
            try:
                existing = record_path.read_bytes()
            except OSError as read_exc:
                raise _write_failed("read the existing record", read_exc) from read_exc
            if existing != data:
                raise StoreRefusedError(
                    STORE_RECORD_EXISTS, detail=V67_CONSUMPTION_RECORD_NAME
                ) from exc
        except OSError as exc:
            raise _write_failed("publish", exc) from exc
    finally:
        _remove_temporary(tmp_name)
