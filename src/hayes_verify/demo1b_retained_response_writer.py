"""TRANSPORT-06's retained-response writer: every raw response a wrapped fetch serves is retained
with its own response-side provenance under the caller's run directory, and the live package is
written only once it validates against the frozen live schema (Q8's write-side half).

Fits alongside `demo1a_assessment_package_writer.py`'s confinement discipline (copied by pattern,
never imported: this module's confinement is deliberately much smaller in scope than that
module's link-hop walk and atomic hard-link publish, because every write here is a brand-new
artifact under a directory the caller already owns for this one run, never a re-sealed package).
`RetainingFetch` wraps any `Fetch`; every response it serves is retained once, in call order,
before being returned unchanged. The provenance record never carries the request -- no header the
caller sent, no Authorization value, no token-shaped string -- because it is built only from the
response object's own fields (TRANSPORT-04, the retention half).

Import allowlist: `__future__`, `hashlib`, `json`, `pathlib`, `re`, `typing`, and `from
hayes_verify import demo1b_contracts` (reading only `live_assessment_package_problems`) and `from
hayes_verify import demo1b_github_transport` (reading only `Fetch` and `TransportResponse`). No
`os`, no `demo1a_` import: the confinement discipline of `demo1a_assessment_package_writer.py` is
copied by pattern, not imported.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_retained_response_writer.py
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Final

from hayes_verify import demo1b_contracts, demo1b_github_transport

RETAINED_RESPONSES_DIRNAME: Final[str] = "retained_responses"
LIVE_PACKAGE_FILENAME: Final[str] = "package.json"
ARTIFACT_ID_PATTERN: Final[re.Pattern[str]] = re.compile(r"RESP-[0-9]{4}")

# The exact key set of every provenance record (PROVENANCE_FIELDS): `method` is always "GET";
# `headers` is the response's allowlisted pairs as lists; `body_file` is
# `f"{artifact_id}.body"`; `body_sha256` is recomputed from the bytes written.
PROVENANCE_FIELDS: Final[tuple[str, ...]] = (
    "artifact_id",
    "body_byte_count",
    "body_file",
    "body_sha256",
    "error",
    "headers",
    "method",
    "retrieved_at_utc",
    "status",
    "url",
)

WRITE_REFUSAL_CODES: Final[tuple[str, ...]] = (
    "PATH_SEGMENT_MALFORMED",
    "PATH_OUTSIDE_ROOT",
    "PATH_IS_LINK",
    "ARTIFACT_ALREADY_EXISTS",
    "LIVE_PACKAGE_INVALID",
)

_MALFORMED_CHARACTERS: Final[str] = "/\\:\x00"


class RetainedWriteRefusedError(RuntimeError):
    """A named, governed refusal to retain a response or write the live package. `code` is one
    of `WRITE_REFUSAL_CODES`; `detail` never embeds file content."""

    def __init__(self, code: str, detail: str) -> None:
        self.code = code
        self.detail = detail
        super().__init__(code, detail)

    def __str__(self) -> str:
        return f"{self.code}: {self.detail}"


def _segment_is_malformed(segment: object) -> bool:
    """True for a non-`str`, `""`, `"."`, `".."`, an absolute segment (`PurePosixPath` or
    `PureWindowsPath` absolute), or one containing `/`, `\\`, `:` or `\\x00` -- checked on the
    segment text alone, before any filesystem call."""
    if not isinstance(segment, str) or segment in ("", ".", ".."):
        return True
    if PurePosixPath(segment).is_absolute() or PureWindowsPath(segment).is_absolute():
        return True
    return any(character in segment for character in _MALFORMED_CHARACTERS)


def _joined_target(root: Path, segments: tuple[str, ...]) -> Path:
    """The segment-by-segment join of `segments` onto `root`, unresolved -- a seam a test can
    monkeypatch to exercise `PATH_OUTSIDE_ROOT` deterministically, without needing a real
    escaping filesystem layout."""
    target = root
    for segment in segments:
        target = target / segment
    return target


def _confined_target(root: Path, segments: tuple[str, ...]) -> Path:
    """The confined target path for `segments` under `root`.

    Every segment is validated as plain text before any filesystem call; only then is `root`
    itself touched. The joined, resolved target must be `root.resolve()` itself or have it among
    its `.parents` -- `.parents` membership, never a string-prefix test (a sibling directory whose
    name merely starts with the root's would pass a prefix test wrongly). `root` and every
    existing path component between `root` and the target must not be a link.
    """
    for segment in segments:
        if _segment_is_malformed(segment):
            raise RetainedWriteRefusedError(
                "PATH_SEGMENT_MALFORMED", f"segment {segment!r} is malformed"
            )
    resolved_root = root.resolve()
    resolved_target = _joined_target(root, segments).resolve()
    if resolved_target != resolved_root and resolved_root not in resolved_target.parents:
        raise RetainedWriteRefusedError(
            "PATH_OUTSIDE_ROOT", f"{resolved_target} escapes the confined root {resolved_root}"
        )
    if root.is_symlink():
        raise RetainedWriteRefusedError("PATH_IS_LINK", f"{root} is a link")
    current = root
    for segment in segments:
        current = current / segment
        if current.is_symlink():
            raise RetainedWriteRefusedError("PATH_IS_LINK", f"{current} is a link")
    return resolved_target


def _write_new_file(path: Path, data: bytes) -> None:
    """Create `path`'s parents, then create `path` exclusively (`"xb"`): an existing file is
    `ARTIFACT_ALREADY_EXISTS`, never overwritten."""
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("xb") as handle:
            handle.write(data)
    except FileExistsError as exc:
        raise RetainedWriteRefusedError(
            "ARTIFACT_ALREADY_EXISTS", f"{path} already exists"
        ) from exc


def retain_response(
    response: demo1b_github_transport.TransportResponse,
    *,
    artifact_id: str,
    root: Path,
) -> dict:
    """Write `root/retained_responses/<artifact_id>.body` (the raw response body) and
    `<artifact_id>.json` (the provenance record), and return the record.

    The record is built only from `response`'s own fields -- never from a request the caller
    might have sent -- so no header, Authorization value or token-shaped string is ever written
    (TRANSPORT-04, the retention half).
    """
    root = Path(root)
    body_bytes = response.body
    body_file = f"{artifact_id}.body"
    record = {
        "artifact_id": artifact_id,
        "body_byte_count": len(body_bytes),
        "body_file": body_file,
        "body_sha256": hashlib.sha256(body_bytes).hexdigest(),
        "error": response.error,
        "headers": [list(pair) for pair in response.headers],
        "method": "GET",
        "retrieved_at_utc": response.retrieved_at_utc,
        "status": response.status,
        "url": response.url,
    }
    body_target = _confined_target(root, (RETAINED_RESPONSES_DIRNAME, body_file))
    json_target = _confined_target(root, (RETAINED_RESPONSES_DIRNAME, f"{artifact_id}.json"))
    _write_new_file(body_target, body_bytes)
    _write_new_file(
        json_target, (json.dumps(record, indent=2, sort_keys=True) + "\n").encode("utf-8")
    )
    return record


class RetainingFetch:
    """Wraps any `Fetch` so that every raw response it serves is retained with its own
    provenance, once per call and in order, before being returned unchanged.

    A retention failure raises `RetainedWriteRefusedError` -- never silent; the caller's seams
    classify it. `artifact_ids` lists what has been written, in call order.
    """

    def __init__(self, fetch: demo1b_github_transport.Fetch, *, root: Path) -> None:
        self._fetch = fetch
        self._root = Path(root)
        self._next_index = 1
        self.artifact_ids: list[str] = []

    def __call__(self, url: str) -> demo1b_github_transport.TransportResponse:
        response = self._fetch(url)
        artifact_id = f"RESP-{self._next_index:04d}"
        self._next_index += 1
        retain_response(response, artifact_id=artifact_id, root=self._root)
        self.artifact_ids.append(artifact_id)
        return response


def write_live_package(package: dict, *, root: Path) -> dict:
    """Write `root/package.json`, but only when `package` validates against
    `demo1b_contracts.live_assessment_package_problems`; otherwise raise `LIVE_PACKAGE_INVALID`
    before writing anything."""
    problems = demo1b_contracts.live_assessment_package_problems(package)
    if problems:
        raise RetainedWriteRefusedError("LIVE_PACKAGE_INVALID", "; ".join(problems))
    root = Path(root)
    target = _confined_target(root, (LIVE_PACKAGE_FILENAME,))
    data = (json.dumps(package, indent=2, sort_keys=True) + "\n").encode("utf-8")
    _write_new_file(target, data)
    return {
        "relative_path": LIVE_PACKAGE_FILENAME,
        "package_sha256": hashlib.sha256(data).hexdigest(),
        "byte_count": len(data),
    }


# Each declared capability control paired with the test that gates it, checked by `ast` against
# the real top-level `def`s of `tests/test_demo1b_retained_response_writer.py`:
# `test_every_declared_capability_control_names_a_gate_that_exists`.
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    ("WRITE_REFUSAL_CODES", "test_the_write_refusal_codes_are_the_pinned_tuple"),
    (
        "_confined_target",
        "test_the_confinement_uses_parents_membership_never_a_string_prefix",
    ),
    ("_write_new_file", "test_an_existing_artifact_is_never_overwritten"),
    ("write_live_package", "test_write_live_package_refuses_an_invalid_package"),
)
