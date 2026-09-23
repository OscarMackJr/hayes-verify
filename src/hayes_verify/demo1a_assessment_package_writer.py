"""The confined, atomic assessment-package writer (PACKAGE-01).

This is a deliberately filesystem-capable module, in the shape `aa4_run_record_sink.py`
establishes as "the single deliberately-impure module": it owns exactly the seal root it is
given, creates directories nowhere else, and never deletes or overwrites a package it has
already sealed -- a second seal under the same relative path is refused
(`PACKAGE_ALREADY_SEALED`) rather than silently replacing the prior artifact.

The dedicated `os.path` junction-detection helper added in Python 3.12 is deliberately not used
anywhere in this module: it does not exist on Python 3.11, and `pyproject.toml` declares
`requires-python = ">=3.11"`. The reparse tag (`0xA0000003` for a mount point / directory
junction) is the portable form instead -- `os.path.islink()` alone is measured `False` for a
junction, so a predicate keyed on it alone would be vacuous for the junction leg.

`Path.resolve()` -- in either its default or its "raise on a missing path" mode -- is
deliberately not relied on for cycle detection. Measured on this exact build (Python 3.12.10,
win32): a two-node junction cycle and a two-node true symlink cycle both resolve cleanly under
either resolution mode, at three hops and at forty hops, with `RuntimeError` never raised. The
cycle refusal below is
instead a hop-bounded component walk whose visited set is `os.stat` identity (`st_dev`,
`st_ino`), keyed at each reparse point the walk itself detects and follows one hop at a time.
Neither `os.path.realpath()` nor `Path.resolve()` strips the `\\\\?\\` extended-length prefix
either (measured); `_strip_extended_prefix` does that explicitly, because a containment check
comparing a prefixed path against an unprefixed root would refuse everything as outside-root.

Reproduction: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
tests/test_demo1a_assessment_package_writer.py` (T-1-28) -- never a bare `python`/`pytest`, which
would run against a sibling worktree that shadows this package on the system interpreter.
"""

from __future__ import annotations

import os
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


# The seven named refusal codes this writer can raise, each equal to its own name so a caller can
# compare `exc.code == PATH_TRAVERSAL_SEGMENT` without a second lookup table.
PATH_TRAVERSAL_SEGMENT: Final[str] = "PATH_TRAVERSAL_SEGMENT"
PATH_OUTSIDE_ROOT: Final[str] = "PATH_OUTSIDE_ROOT"
PATH_LINK_CYCLE: Final[str] = "PATH_LINK_CYCLE"
PATH_LINK_HOP_LIMIT: Final[str] = "PATH_LINK_HOP_LIMIT"
PATH_LINK_UNRESOLVABLE: Final[str] = "PATH_LINK_UNRESOLVABLE"
PACKAGE_ALREADY_SEALED: Final[str] = "PACKAGE_ALREADY_SEALED"
PACKAGE_SCHEMA_INVALID: Final[str] = "PACKAGE_SCHEMA_INVALID"

SEAL_REFUSAL_CODES: Final[tuple[str, ...]] = (
    PATH_TRAVERSAL_SEGMENT,
    PATH_OUTSIDE_ROOT,
    PATH_LINK_CYCLE,
    PATH_LINK_HOP_LIMIT,
    PATH_LINK_UNRESOLVABLE,
    PACKAGE_ALREADY_SEALED,
    PACKAGE_SCHEMA_INVALID,
)


def _require_refusal_cardinality(name: str, codes: tuple[str, ...], expected: int) -> None:
    """Raise `SealRefusalCardinalityError` unless `codes` holds exactly `expected` members.

    A raise rather than an `assert`, because an assert statement is stripped under an optimised
    interpreter and this pin is load-bearing for the refusal vocabulary's soundness (IN-06).
    """
    if len(codes) != expected:
        raise SealRefusalCardinalityError(f"{name} holds {len(codes)} codes, expected {expected}")


_require_refusal_cardinality("SEAL_REFUSAL_CODES", SEAL_REFUSAL_CODES, 7)

# The bound on how many reparse-point hops a single confined-target walk may follow before
# refusing PATH_LINK_HOP_LIMIT, and the Windows mount-point (directory junction) reparse tag --
# see the module docstring for why this is checked instead of the 3.12-only helper.
_MAX_LINK_HOPS: Final[int] = 8
_WINDOWS_MOUNT_POINT_TAG: Final[int] = 0xA0000003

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


def _confined_target(segments: tuple[str, ...], *, root: Path) -> Path:
    """The confined, link-resolved target path for `segments` under `root`.

    Every segment is validated as plain text before any filesystem call; only then is `root`
    itself touched. The walk then proceeds one segment at a time; whenever the accumulated
    location is a reparse link, it is followed one hop at a time (bounded by `_MAX_LINK_HOPS`),
    with each hop's `os.stat` identity checked against a visited set to catch a cycle, and
    containment re-checked immediately after each hop.
    """
    for segment in segments:
        if _segment_is_malformed(segment):
            raise PackageSealRefusedError(
                PATH_TRAVERSAL_SEGMENT, f"segment {segment!r} is malformed"
            )

    normalised_root = _normalised(root)
    current = normalised_root
    visited: set[tuple[int, int]] = set()
    hops = 0

    for segment in segments:
        current = current / segment
        while _is_reparse_link(current):
            hops += 1
            if hops > _MAX_LINK_HOPS:
                raise PackageSealRefusedError(
                    PATH_LINK_HOP_LIMIT, f"exceeded {_MAX_LINK_HOPS} link hops at {current}"
                )
            try:
                identity = os.stat(current)
            except OSError as exc:
                raise PackageSealRefusedError(
                    PATH_LINK_UNRESOLVABLE, f"{current}: {exc!r}"
                ) from exc
            key = (identity.st_dev, identity.st_ino)
            if key in visited:
                raise PackageSealRefusedError(PATH_LINK_CYCLE, f"cycle detected at {current}")
            visited.add(key)

            link_target = os.readlink(current)
            if os.path.isabs(link_target):
                joined = link_target
            else:
                joined = os.path.join(os.path.dirname(str(current)), link_target)
            current = _normalised(joined)
            _require_confined(current, root=normalised_root)

    _require_confined(current, root=normalised_root)
    return current


def _atomic_write_bytes(data: bytes, *, output_path: Path) -> None:
    """`data` written atomically: a `.tmp` sibling, `os.replace`, and the temporary file unlinked
    (never left behind) on any failure. Copied in shape from
    `demo1a_reconciliation.write_markdown`, binary mode throughout so Windows newline translation
    never touches the sealed bytes."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("wb") as handle:
            handle.write(data)
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise


def seal_package(package: dict, *, segments: tuple[str, ...], root: Path) -> dict:
    """Validate, confine, and atomically seal `package` under `root` at `segments` (PACKAGE-01).

    Order: schema/semantic validation (never touches the filesystem) before the confined target
    is computed; the confined target before any existence check; the existence check before any
    write. A schema-invalid document or a confined-path refusal therefore never reaches the
    filesystem, and an already-sealed package is never silently overwritten.
    """
    problems = demo1a_contracts.assessment_package_problems(package)
    if problems:
        raise PackageSealRefusedError(PACKAGE_SCHEMA_INVALID, "; ".join(problems))

    target = _confined_target(segments, root=root)

    if target.exists():
        raise PackageSealRefusedError(PACKAGE_ALREADY_SEALED, f"{target} is already sealed")

    data = demo1a_contracts.canonical_json_bytes(package)
    _atomic_write_bytes(data, output_path=target)

    return {
        "written": True,
        "relative_path": target.relative_to(_normalised(root)).as_posix(),
        "package_sha256": demo1a_contracts.document_sha256(package),
        "byte_count": len(data),
    }
