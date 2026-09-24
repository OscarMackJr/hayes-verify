"""The confined, atomic assessment-package writer (PACKAGE-01).

This is a deliberately filesystem-capable module, in the shape `aa4_run_record_sink.py`
establishes as "the single deliberately-impure module": it owns exactly the seal root it is
given, creates directories nowhere else, and never deletes or overwrites a package it has
already sealed -- a second seal under the same relative path is refused
(`PACKAGE_ALREADY_SEALED`) rather than silently replacing the prior artifact.

The seal itself (plan 26-07) is: exclusive temporary creation, then fsync, then hard-link publish.
The temporary file is created by `tempfile.mkstemp` (`O_CREAT|O_EXCL`, an unpredictable name) in
the confined parent, whose realpath is re-confirmed inside the root immediately beforehand, so a
hard link or symlink planted at any predictable name is never opened or written through. Its bytes
are flushed and fsynced before `os.link` publishes them. `PACKAGE_ALREADY_SEALED` is therefore
enforced atomically at publish, not only by the existence pre-check: `os.link` fails when the
target already exists. A filesystem without hard-link support is refused `PACKAGE_WRITE_FAILED`
rather than falling back to an overwriting rename, and every other filesystem `OSError` raised
while sealing is `PACKAGE_WRITE_FAILED` as well, never an escaping exception.

What remains accepted is the directory-swap window between re-confirming the parent and
`mkstemp` creating the temporary file in it (T-26-21's lineage): a junction swapped into the
parent chain inside that window is not detected. Plan 26-12 discloses it in every real package.

The dedicated `os.path` junction-detection helper added in Python 3.12 is deliberately not used
anywhere in this module: it does not exist on Python 3.11, and `pyproject.toml` declares
`requires-python = ">=3.11"`. The reparse tag (`0xA0000003` for a mount point / directory
junction) is the portable form instead -- `os.path.islink()` alone is measured `False` for a
junction, so a predicate keyed on it alone would be vacuous for the junction leg.

`Path.resolve()` -- in either its default or its "raise on a missing path" mode -- is
deliberately not relied on for cycle detection. Measured on this exact build (Python 3.12.10,
win32): link traversals resolve cleanly under either resolution mode, at three hops and at forty
hops, with `RuntimeError` never raised, and `os.path.realpath()` returns without raising even for
a genuine mutual cycle. The walk below (plan 26-08, WR-03) instead follows each reparse point it
detects one level at a time, by `os.readlink`, normalising the target lexically and never
collapsing a link chain through realpath. It refuses `PATH_LINK_CYCLE` on a real resolution cycle
only: `os.stat` on the link failing with winerror 1921 (ERROR_CANT_RESOLVE_FILENAME) or `ELOOP`,
measured for a self-referential symlink, a mutual symlink pair and a mutual junction pair; or a
link's own `os.lstat` identity (`st_dev`, `st_ino`) recurring inside one segment's chain. Any
other `os.stat` failure, such as a dangling link to a missing target, is `PATH_LINK_UNRESOLVABLE`.
`PATH_LINK_HOP_LIMIT` counts every link followed across the whole walk, not every segment.
Containment is re-checked on the realpath of each hop's target, so an intermediate link inside the
target text cannot escape unexamined. Neither `os.path.realpath()` nor `Path.resolve()` strips
the `\\\\?\\` extended-length prefix either (measured); `_strip_extended_prefix` does that
explicitly, because a containment check comparing a prefixed path against an unprefixed root would
refuse everything as outside-root.

Reproduction: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_demo1a_assessment_package_writer.py` (T-1-28) -- never a bare `python`/`pytest`, which
would run against a sibling worktree that shadows this package on the system interpreter.
"""

from __future__ import annotations

import errno
import os
import tempfile
from pathlib import Path
from typing import Final

from hayes_verify import demo1a_contracts


class PackageSealRefusedError(RuntimeError):
    """A named, governed refusal to seal a package. `code` is one of `SEAL_REFUSAL_CODES`;
    `str(self)` renders `f"{code}: {detail}"`."""

    def __init__(self, code: str, detail: str) -> None:
        self.code = code
        self.detail = detail
        super().__init__(code, detail)

    def __str__(self) -> str:
        return f"{self.code}: {self.detail}"


class SealRefusalCardinalityError(ValueError):
    """A declared refusal-code set whose size does not match its pin: an import-time invariant
    that does not hold, never a caller error (IN-06)."""


# The eight named refusal codes this writer can raise, each equal to its own name so a caller can
# compare `exc.code == PATH_TRAVERSAL_SEGMENT` without a second lookup table.
PATH_TRAVERSAL_SEGMENT: Final[str] = "PATH_TRAVERSAL_SEGMENT"
PATH_OUTSIDE_ROOT: Final[str] = "PATH_OUTSIDE_ROOT"
PATH_LINK_CYCLE: Final[str] = "PATH_LINK_CYCLE"
PATH_LINK_HOP_LIMIT: Final[str] = "PATH_LINK_HOP_LIMIT"
PATH_LINK_UNRESOLVABLE: Final[str] = "PATH_LINK_UNRESOLVABLE"
PACKAGE_ALREADY_SEALED: Final[str] = "PACKAGE_ALREADY_SEALED"
PACKAGE_SCHEMA_INVALID: Final[str] = "PACKAGE_SCHEMA_INVALID"
PACKAGE_WRITE_FAILED: Final[str] = "PACKAGE_WRITE_FAILED"

SEAL_REFUSAL_CODES: Final[tuple[str, ...]] = (
    PATH_TRAVERSAL_SEGMENT,
    PATH_OUTSIDE_ROOT,
    PATH_LINK_CYCLE,
    PATH_LINK_HOP_LIMIT,
    PATH_LINK_UNRESOLVABLE,
    PACKAGE_ALREADY_SEALED,
    PACKAGE_SCHEMA_INVALID,
    PACKAGE_WRITE_FAILED,
)


def _require_refusal_cardinality(name: str, codes: tuple[str, ...], expected: int) -> None:
    """Raise `SealRefusalCardinalityError` unless `codes` holds exactly `expected` members.

    A raise rather than an `assert`, because an assert statement is stripped under an optimised
    interpreter and this pin is load-bearing for the refusal vocabulary's soundness (IN-06).
    """
    if len(codes) != expected:
        raise SealRefusalCardinalityError(f"{name} holds {len(codes)} codes, expected {expected}")


_require_refusal_cardinality("SEAL_REFUSAL_CODES", SEAL_REFUSAL_CODES, 8)

# The bound on how many reparse-point hops a single confined-target walk may follow before
# refusing PATH_LINK_HOP_LIMIT, and the Windows mount-point (directory junction) reparse tag --
# see the module docstring for why this is checked instead of the 3.12-only helper.
_MAX_LINK_HOPS: Final[int] = 8
_WINDOWS_MOUNT_POINT_TAG: Final[int] = 0xA0000003
# ERROR_CANT_RESOLVE_FILENAME: `os.stat` on a link in a genuine resolution cycle (measured for a
# self-referential symlink, a mutual symlink pair and a mutual junction pair; plan 26-08).
_WINDOWS_CANT_RESOLVE_FILENAME: Final[int] = 1921

# A path segment containing any of these characters is refused as PATH_TRAVERSAL_SEGMENT before
# any filesystem call -- checked on the segment text alone.
_TRAVERSAL_FORBIDDEN_CHARACTERS: Final[str] = ":\\/"
_UNC_EXTENDED_PREFIX: Final[str] = "\\\\?\\UNC\\"
_EXTENDED_PREFIX: Final[str] = "\\\\?\\"


def _strip_extended_prefix(text: str) -> str:
    """Map a leading `\\\\?\\UNC\\` to `\\\\` and a leading `\\\\?\\` to `""`; other text is
    returned unchanged. See the module docstring: this prefix is never stripped by
    `os.path.realpath()` or `Path.resolve()` on its own."""
    if text.startswith(_UNC_EXTENDED_PREFIX):
        return "\\\\" + text[len(_UNC_EXTENDED_PREFIX) :]
    if text.startswith(_EXTENDED_PREFIX):
        return text[len(_EXTENDED_PREFIX) :]
    return text


def _normalised(path: object) -> Path:
    """`os.path.realpath(path)` (non-strict; it never raises for a cycle -- see the module
    docstring), with the extended-length prefix stripped."""
    return Path(_strip_extended_prefix(os.path.realpath(path)))


def _is_reparse_link(path: object) -> bool:
    """True for a directory junction or a symlink; false for a plain directory or a regular
    file; false (never raising) if `path` cannot be stat'd at all.

    Measured: `os.path.islink()` is `False` for a junction, so the reparse tag
    (`_WINDOWS_MOUNT_POINT_TAG`) is checked too -- a predicate keyed on `is_symlink()` alone would
    be vacuous for the junction leg.
    """
    try:
        if os.path.islink(path):
            return True
        return getattr(os.lstat(path), "st_reparse_tag", 0) == _WINDOWS_MOUNT_POINT_TAG
    except OSError:
        return False


def _segment_is_malformed(segment: str) -> bool:
    """True for `""`, `"."`, `".."`, an absolute segment, or one containing `:`, `\\` or `/` --
    checked on the segment text alone, before any filesystem call."""
    if segment in ("", ".", ".."):
        return True
    if os.path.isabs(segment):
        return True
    return any(character in segment for character in _TRAVERSAL_FORBIDDEN_CHARACTERS)


def _require_confined(current: Path, *, root: Path) -> None:
    """Raise `PACKAGE_OUTSIDE_ROOT`-refusing `PackageSealRefusedError` unless `current` is `root`
    or `root` is among `current`'s parents -- `.parents` membership, never a string-prefix test
    (a case-variant sibling like `<root>SIBLING` would pass a prefix test wrongly)."""
    if current != root and root not in current.parents:
        raise PackageSealRefusedError(
            PATH_OUTSIDE_ROOT, f"{current} escapes the confined root {root}"
        )


def _is_resolution_cycle(exc: OSError) -> bool:
    """True when `exc`, raised by `os.stat` on a link, reports a genuine resolution cycle:
    winerror 1921 (ERROR_CANT_RESOLVE_FILENAME) on Windows, or `ELOOP` elsewhere."""
    return (
        getattr(exc, "winerror", None) == _WINDOWS_CANT_RESOLVE_FILENAME
        or exc.errno == errno.ELOOP
    )


def _one_link_level(link: Path) -> Path:
    """The target of `link`, read one level only by `os.readlink`: a relative target is joined to
    the link's parent, the extended-length prefix is stripped, and the result is normalised
    lexically with `os.path.normpath` -- never with realpath, which would collapse a whole link
    chain into a single hop."""
    target = _strip_extended_prefix(os.readlink(link))
    if not os.path.isabs(target):
        target = os.path.join(os.path.dirname(str(link)), target)
    return Path(os.path.normpath(target))


def _confined_target(segments: tuple[str, ...], *, root: Path) -> Path:
    """The confined, link-resolved target path for `segments` under `root`.

    Every segment is validated as plain text before any filesystem call; only then is `root`
    itself touched. The walk then proceeds one segment at a time. Whenever the accumulated
    location is a reparse link, it is followed one level at a time:

    1. the global hop counter increments once per link followed, refusing `PATH_LINK_HOP_LIMIT`
       above `_MAX_LINK_HOPS`;
    2. the link's own `os.lstat` identity is checked against this segment's chain
       (`PATH_LINK_CYCLE` on a repeat; `PATH_LINK_UNRESOLVABLE` if it cannot be read);
    3. `os.stat` through the link must succeed -- a resolution cycle is `PATH_LINK_CYCLE`, any
       other failure `PATH_LINK_UNRESOLVABLE`;
    4. one level is read by `_one_link_level`, and the realpath of that target is confirmed inside
       the root immediately.

    After each segment's links are followed, the location is normalised and confirmed again.
    """
    for segment in segments:
        if _segment_is_malformed(segment):
            raise PackageSealRefusedError(
                PATH_TRAVERSAL_SEGMENT, f"segment {segment!r} is malformed"
            )

    normalised_root = _normalised(root)
    current = normalised_root
    hops = 0

    for segment in segments:
        current = current / segment
        chain: set[tuple[int, int]] = set()
        while _is_reparse_link(current):
            hops += 1
            if hops > _MAX_LINK_HOPS:
                raise PackageSealRefusedError(
                    PATH_LINK_HOP_LIMIT, f"exceeded {_MAX_LINK_HOPS} link hops at {current}"
                )
            try:
                own = os.lstat(current)
            except OSError as exc:
                raise PackageSealRefusedError(
                    PATH_LINK_UNRESOLVABLE, f"{current}: {exc!r}"
                ) from exc
            key = (own.st_dev, own.st_ino)
            if key in chain:
                raise PackageSealRefusedError(PATH_LINK_CYCLE, f"link chain repeats at {current}")
            chain.add(key)

            try:
                os.stat(current)
            except OSError as exc:
                if _is_resolution_cycle(exc):
                    raise PackageSealRefusedError(
                        PATH_LINK_CYCLE, f"resolution cycle at {current}: {exc!r}"
                    ) from exc
                raise PackageSealRefusedError(
                    PATH_LINK_UNRESOLVABLE, f"{current}: {exc!r}"
                ) from exc

            current = _one_link_level(current)
            _require_confined(_normalised(current), root=normalised_root)

        current = _normalised(current)
        _require_confined(current, root=normalised_root)

    _require_confined(current, root=normalised_root)
    return current


def _write_failed(action: str, path: object, exc: OSError) -> PackageSealRefusedError:
    """The `PACKAGE_WRITE_FAILED` refusal for a filesystem `OSError` raised while `action` ran
    on `path` (WR-04, writer half)."""
    return PackageSealRefusedError(PACKAGE_WRITE_FAILED, f"could not {action} {path}: {exc!r}")


def _write_synced(fd: int, data: bytes, *, tmp_name: str) -> None:
    """`data` written through the already-open descriptor `fd`, then flushed and fsynced, so the
    bytes reach the disk before any name publishes them (IN-02). The descriptor is always closed;
    an `OSError` becomes `PACKAGE_WRITE_FAILED`."""
    try:
        handle = os.fdopen(fd, "wb")
    except OSError as exc:
        os.close(fd)
        raise _write_failed("open", tmp_name, exc) from exc
    try:
        with handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
    except OSError as exc:
        raise _write_failed("write and fsync", tmp_name, exc) from exc


def _publish(tmp_name: str, output_path: Path) -> None:
    """Publish the temporary file under `output_path` by hard link. `os.link` fails atomically
    when `output_path` already exists, so a package that appeared after the existence check is
    never overwritten (WR-01): that `FileExistsError` alone is `PACKAGE_ALREADY_SEALED`; any other
    `OSError` -- including a filesystem without hard-link support -- is `PACKAGE_WRITE_FAILED`,
    never a fallback to an overwriting rename."""
    try:
        os.link(tmp_name, output_path)
    except FileExistsError as exc:
        raise PackageSealRefusedError(
            PACKAGE_ALREADY_SEALED, f"{output_path} appeared before publish: {exc!r}"
        ) from exc
    except OSError as exc:
        raise _write_failed("publish", output_path, exc) from exc


def _remove_temporary(tmp_name: str) -> str | None:
    """Remove the temporary name, ignoring `FileNotFoundError`. Returns `None` on success, or a
    description of the named `OSError` that prevented removal -- never raising it, so a cleanup
    failure can never mask the seal's own outcome."""
    try:
        os.unlink(tmp_name)
    except FileNotFoundError:
        return None
    except OSError as exc:
        return f"could not remove the temporary file {tmp_name}: {exc!r}"
    return None


def _atomic_write_bytes(data: bytes, *, output_path: Path, root: Path) -> str | None:
    """`data` sealed at `output_path` under the normalised `root`, never through a planted name.

    1. The parent is created (`PACKAGE_WRITE_FAILED` on `OSError`), then its realpath is
       re-confirmed inside `root` immediately before anything is created in it.
    2. The temporary file is created by `tempfile.mkstemp` in that parent: `O_CREAT|O_EXCL`, so an
       existing name -- a planted hard link or symlink included -- is refused rather than opened,
       and the name is not predictable (CR-02).
    3. Its bytes are written, flushed and fsynced (IN-02), then published by `os.link` (WR-01).
    4. The temporary name is always removed afterwards.

    Returns `None`, or -- when the publish succeeded but the temporary name could not be removed
    -- that leftover's root-relative POSIX path, which `seal_package` reports as
    `temporary_residue`. When the publish failed, the refusal still propagates, with any cleanup
    failure appended to its detail. Binary mode throughout, so Windows newline translation never
    touches the sealed bytes.
    """
    output_path = Path(output_path)
    parent = output_path.parent
    try:
        parent.mkdir(parents=True, exist_ok=True)
        confirmed_parent = _normalised(parent)
    except OSError as exc:
        raise _write_failed("create the directory", parent, exc) from exc
    _require_confined(confirmed_parent, root=root)
    try:
        fd, tmp_name = tempfile.mkstemp(prefix=".package-", suffix=".tmp", dir=parent)
    except OSError as exc:
        raise _write_failed("create a temporary file in", parent, exc) from exc

    refusal: PackageSealRefusedError | None = None
    cleanup_problem: str | None = None
    try:
        try:
            _write_synced(fd, data, tmp_name=tmp_name)
            _publish(tmp_name, output_path)
        except PackageSealRefusedError as exc:
            refusal = exc
    finally:
        cleanup_problem = _remove_temporary(tmp_name)

    if refusal is not None:
        if cleanup_problem is not None:
            refusal.detail = f"{refusal.detail}; {cleanup_problem}"
        raise refusal
    if cleanup_problem is None:
        return None
    return Path(tmp_name).relative_to(root).as_posix()


def seal_package(package: dict, *, segments: tuple[str, ...], root: Path) -> dict:
    """Validate, confine, and atomically seal `package` under `root` at `segments` (PACKAGE-01).

    Order: schema/semantic validation (never touches the filesystem) before the confined target
    is computed; the confined target before the existence check; the existence check -- a fast
    path only -- before any write. `PACKAGE_ALREADY_SEALED` is enforced atomically at publish by
    `_atomic_write_bytes`, so a package that appears after the check is never overwritten. Any
    filesystem `OSError` raised along the way is refused `PACKAGE_WRITE_FAILED`, never propagated
    bare.
    """
    problems = demo1a_contracts.assessment_package_problems(package)
    if problems:
        raise PackageSealRefusedError(PACKAGE_SCHEMA_INVALID, "; ".join(problems))

    try:
        target = _confined_target(segments, root=root)
        normalised_root = _normalised(root)
        already_sealed = target.exists()
    except OSError as exc:
        raise _write_failed("resolve the seal target under", root, exc) from exc

    if already_sealed:
        raise PackageSealRefusedError(PACKAGE_ALREADY_SEALED, f"{target} is already sealed")

    data = demo1a_contracts.canonical_json_bytes(package)
    residue = _atomic_write_bytes(data, output_path=target, root=normalised_root)

    result = {
        "written": True,
        "relative_path": target.relative_to(normalised_root).as_posix(),
        "package_sha256": demo1a_contracts.document_sha256(package),
        "byte_count": len(data),
    }
    if residue is not None:
        result["temporary_residue"] = residue
    return result
