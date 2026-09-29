"""Test double: `RecordedFetch`/`RecordedOpener` serving the byte-pinned synthetic corpus (30-01).

Not a test file itself -- its name puts it on the D30-07 demo1b surface, so it must reach no
network-capable module (it does not: it imports only `hayes_verify.demo1b_github_transport`'s
public names, `copy`, `json`, `pathlib` and `typing`). `tests/test_demo1b_github_transport.py`
imports this module to drive `make_fetch`/`github_get` over the recorded corpus at
`tests/fixtures/demo1b/transport/recorded_responses.json` (sha256
378770e7e4a9cd7ccc002e9d52c97b57f183c2428f346554a17e33cb1a5dfdc9), never a live response.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_github_transport.py
"""

from __future__ import annotations

import copy
import json
from collections.abc import Mapping
from pathlib import Path
from typing import Final

from hayes_verify import demo1b_github_transport as transport

_FIXTURE_DIR: Final[Path] = Path(__file__).resolve().parent / "fixtures" / "demo1b" / "transport"
CORPUS_PATH: Final[Path] = _FIXTURE_DIR / "recorded_responses.json"

FIXED_RETRIEVED_AT_UTC: Final[str] = "2026-09-28T00:00:00Z"

COMMIT_SHA: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
TREE_SHA: Final[str] = "a1" * 20
README_BLOB_SHA: Final[str] = "f94eb130eca6e0ae477b1a0cf016b7ac5c201549"
CI_BLOB_SHA: Final[str] = "c7dc17de37b9fdee9a4c9662acea8c1cc3a614b3"
REPOSITORY_ID: Final[int] = 999999999

# Built from fragments, never written contiguously (H13); neither is a real credential.
SYNTHETIC_FINE_GRAINED_TOKEN: Final[str] = "github_pat_" + "SYNTHETIC0NOT0A0REAL0TOKEN0" + "0" * 55
SYNTHETIC_CLASSIC_TOKEN: Final[str] = "ghp_" + "SYNTHETIC0NOT0REAL0" + "0" * 17


def load_corpus() -> dict:
    """A fresh `json.loads` of the fixture bytes on every call -- never a module-level cache a
    test could mutate across cases."""
    return json.loads(CORPUS_PATH.read_bytes().decode("utf-8"))


def body_bytes(body: object) -> bytes:
    """The exact byte serialisation a recorded response's `body` entry represents."""
    return (json.dumps(body, indent=2, sort_keys=True) + "\n").encode("utf-8")


def fixed_clock() -> str:
    """A zero-argument clock returning a fixed, pre-registered instant."""
    return FIXED_RETRIEVED_AT_UTC


def _index_by_url(corpus: dict) -> dict[str, dict]:
    return {entry["url"]: entry for entry in corpus["responses"]}


class RecordedFetch:
    """A `Fetch`-shaped callable serving the recorded corpus, or a per-URL override.

    Never raises: an unrecorded URL (and no override) serves a `TransportResponse` carrying its
    own `RecordedFetch: no recorded response` error, so a test that reaches this double for an
    unexpected URL sees that as data, not a crash. Every requested URL is appended to
    `self.urls`, in call order, so a test can assert how many fetches -- and which -- occurred.
    """

    def __init__(
        self,
        corpus: dict | None = None,
        *,
        overrides: Mapping[str, transport.RawReply] | None = None,
    ) -> None:
        self._corpus = corpus if corpus is not None else load_corpus()
        self._by_url = _index_by_url(self._corpus)
        self._overrides = dict(overrides) if overrides is not None else {}
        self.urls: list[str] = []

    def __call__(self, url: str) -> transport.TransportResponse:
        self.urls.append(url)
        if url in self._overrides:
            reply = self._overrides[url]
            return transport.TransportResponse(
                url=url,
                status=reply.status,
                headers=reply.headers,
                body=reply.body,
                error=reply.error,
                retrieved_at_utc=FIXED_RETRIEVED_AT_UTC,
            )
        entry = self._by_url.get(url)
        if entry is None:
            return transport.TransportResponse(
                url=url,
                status=None,
                headers=(),
                body=b"",
                error="RecordedFetch: no recorded response",
                retrieved_at_utc=FIXED_RETRIEVED_AT_UTC,
            )
        return transport.TransportResponse(
            url=url,
            status=entry["status"],
            headers=tuple((name, value) for name, value in entry["headers"]),
            body=body_bytes(entry["body"]),
            error=None,
            retrieved_at_utc=FIXED_RETRIEVED_AT_UTC,
        )


class RecordedOpener:
    """An `Opener`-shaped callable serving the same lookup, for `make_fetch(opener=...)`.

    Reads only the three request accessors (`get_method`, `full_url`, `get_header`) -- it never
    imports an `urllib` name itself, keeping this file off D30-07's sanctioned-import list. Every
    call is recorded as `(method, url, authorization_header)` in `self.requests`, in call order.
    """

    def __init__(
        self,
        corpus: dict | None = None,
        *,
        overrides: Mapping[str, transport.RawReply] | None = None,
    ) -> None:
        self._corpus = corpus if corpus is not None else load_corpus()
        self._by_url = _index_by_url(self._corpus)
        self._overrides = dict(overrides) if overrides is not None else {}
        self.requests: list[tuple[str, str, str | None]] = []

    def __call__(self, request: object) -> transport.RawReply:
        method = request.get_method()  # type: ignore[attr-defined]
        url = request.full_url  # type: ignore[attr-defined]
        authorization = request.get_header("Authorization")  # type: ignore[attr-defined]
        self.requests.append((method, url, authorization))
        if url in self._overrides:
            return self._overrides[url]
        entry = self._by_url.get(url)
        if entry is None:
            return transport.RawReply(
                status=None, headers=(), body=b"", error="RecordedOpener: no recorded response"
            )
        return transport.RawReply(
            status=entry["status"],
            headers=tuple((name, value) for name, value in entry["headers"]),
            body=body_bytes(entry["body"]),
            error=None,
        )


def deep_copy_corpus() -> dict:
    """A deepcopy of the loaded corpus, for a test that mutates one entry in memory to drive a
    typed-read failure string without touching the pinned fixture bytes."""
    return copy.deepcopy(load_corpus())
