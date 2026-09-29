"""Q8's live-package replay safeguard, offline half: `RetainedResponseReplay` serves the
responses `demo1b_retained_response_writer.retain_response` retained back to a caller as a
`Fetch`-shaped callable, in the order they were retained, digest-checked against the provenance
each one carries -- with no network capability at all, so the live seams this milestone proves
offline rebuild byte-identical envelopes.

This module's whole import closure is stdlib and network-free by construction: it imports no
`hayes_verify` name at all, so `ReplayedResponse`'s six fields are declared directly here, pinned
in the same order as `demo1b_github_transport.TransportResponse._fields` --
`test_the_replayed_response_fields_equal_the_transport_response_fields` is the enforcing check,
and `test_replay_imports_no_network_capable_module_and_no_first_party_module` proves the import
closure itself.

`__call__` never raises: every classified condition -- a url out of sequence, a tampered body, an
exhausted or unreadable/malformed retained set -- is returned as a `ReplayedResponse` carrying a
named `error` string, exactly like `demo1b_github_transport.github_get` never raises for an HTTP
condition. Every artifact position is consumed exactly once, on the call that examines it,
whatever that call's outcome -- `unconsumed_artifact_ids` names what is left.

Import allowlist: `__future__`, `hashlib`, `json`, `pathlib`, `re`, `typing`. No `hayes_verify`
import at all.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_retained_response_replay_provider.py
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Final, NamedTuple

_RETAINED_RESPONSES_DIRNAME: Final[str] = "retained_responses"
_ARTIFACT_ID_PATTERN: Final[re.Pattern[str]] = re.compile(r"RESP-[0-9]{4}")


class ReplayedResponse(NamedTuple):
    """Fields identical, in order, to `demo1b_github_transport.TransportResponse._fields` --
    this module never imports that name, so the pin is proven by a test comparing the two
    `_fields` tuples, never by inheritance or a shared base."""

    url: str
    status: int | None
    headers: tuple[tuple[str, str], ...]
    body: bytes
    error: str | None
    retrieved_at_utc: str


class RetainedSetMalformed(ValueError):
    """Raised inside `_ensure_loaded` only, and classified there as
    `ReplayUnavailable: RetainedSetMalformed` -- never propagated (WR-03)."""


def _record_is_bound_to_its_file(record: object, stem: str) -> bool:
    """WR-03 (Phase 30 review): a provenance record is served only when its own `artifact_id` is
    its file's stem and its `body_file` is exactly the bare name `<artifact_id>.body` -- never a
    path, so no body outside the retained directory (and no other artifact's body) can be read."""
    return (
        isinstance(record, dict)
        and record.get("artifact_id") == stem
        and record.get("body_file") == f"{stem}.body"
    )


def _empty_reply(*, url: str, error: str, retrieved_at_utc: str = "") -> ReplayedResponse:
    return ReplayedResponse(
        url=url, status=None, headers=(), body=b"", error=error, retrieved_at_utc=retrieved_at_utc
    )


class RetainedResponseReplay:
    """`__call__(url) -> ReplayedResponse` seam serving retained artifacts back in recorded
    order, digest-checked, never raising and never touching the network.

    `__init__` does no I/O; the retained set under `root/retained_responses/RESP-*.json` is
    loaded once, on the first call, sorted by `artifact_id`; a record not bound to its own file
    (`_record_is_bound_to_its_file`) or a set that is not exactly `RESP-0001..RESP-n` refuses the
    whole set as `ReplayUnavailable: RetainedSetMalformed` (WR-03). Every call consumes the next
    artifact position exactly once, whatever the outcome -- `unconsumed_artifact_ids` names what
    has not yet been served.
    """

    def __init__(self, *, root: Path) -> None:
        self._root = Path(root)
        self._loaded = False
        self._artifacts: list[dict] = []
        self._load_error_type: str | None = None
        self._index = 0

    def _ensure_loaded(self) -> None:
        if self._loaded:
            return
        self._loaded = True
        try:
            directory = self._root / _RETAINED_RESPONSES_DIRNAME
            records: list[dict] = []
            if directory.is_dir():
                for path in directory.iterdir():
                    if (
                        path.is_file()
                        and path.suffix == ".json"
                        and _ARTIFACT_ID_PATTERN.fullmatch(path.stem)
                    ):
                        record = json.loads(path.read_text(encoding="utf-8"))
                        if not _record_is_bound_to_its_file(record, path.stem):
                            raise RetainedSetMalformed(path.name)
                        records.append(record)
            self._artifacts = sorted(records, key=lambda record: record["artifact_id"])
            # WR-03: the set must be exactly RESP-0001..RESP-n, with no gap -- a missing middle
            # artifact refuses the whole set rather than silently shifting what is served.
            served_ids = [record["artifact_id"] for record in self._artifacts]
            if served_ids != [f"RESP-{index:04d}" for index in range(1, len(served_ids) + 1)]:
                raise RetainedSetMalformed("retained set is not contiguous from RESP-0001")
        except Exception as exc:  # noqa: BLE001 -- classify the whole set, never propagate
            self._load_error_type = type(exc).__name__
            self._artifacts = []

    def __call__(self, url: str) -> ReplayedResponse:
        self._ensure_loaded()
        if self._load_error_type is not None:
            return _empty_reply(url=url, error=f"ReplayUnavailable: {self._load_error_type}")
        if self._index >= len(self._artifacts):
            return _empty_reply(url=url, error="ReplayExhausted: no retained artifact left")

        record = self._artifacts[self._index]
        self._index += 1
        recorded_at = record.get("retrieved_at_utc", "")

        if record.get("url") != url:
            return _empty_reply(
                url=url,
                error="ReplayMismatch: next retained artifact is for another url",
                retrieved_at_utc=recorded_at,
            )

        body_path = self._root / _RETAINED_RESPONSES_DIRNAME / str(record.get("body_file", ""))
        try:
            body_bytes = body_path.read_bytes()
        except OSError as exc:
            return _empty_reply(
                url=url,
                error=f"ReplayUnavailable: {type(exc).__name__}",
                retrieved_at_utc=recorded_at,
            )
        if hashlib.sha256(body_bytes).hexdigest() != record.get("body_sha256"):
            return _empty_reply(
                url=url,
                error="RetainedArtifactTampered: body digest mismatch",
                retrieved_at_utc=recorded_at,
            )

        headers = tuple(tuple(pair) for pair in record.get("headers", []))
        return ReplayedResponse(
            url=url,
            status=record.get("status"),
            headers=headers,
            body=body_bytes,
            error=record.get("error"),
            retrieved_at_utc=recorded_at,
        )

    def unconsumed_artifact_ids(self) -> tuple[str, ...]:
        self._ensure_loaded()
        return tuple(record["artifact_id"] for record in self._artifacts[self._index :])


# Each declared capability control paired with the test that gates it, checked by `ast` against
# the real top-level `def`s of `tests/test_demo1b_retained_response_replay_provider.py`:
# `test_every_declared_capability_control_names_a_gate_that_exists`.
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    (
        "RetainedResponseReplay.__call__",
        "test_replay_serves_the_seams_byte_identically",
    ),
    (
        "_ARTIFACT_ID_PATTERN",
        "test_an_exhausted_or_missing_retained_set_is_classified",
    ),
    (
        "RetainedResponseReplay.unconsumed_artifact_ids",
        "test_every_retained_artifact_is_consumed_exactly_once",
    ),
)
