"""The RiskMVP fetch command: one retained set from the GitHub REST API (DFETCH-01, Phase 68).

Command (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m hayes_verify.riskmvp_fetch --out <absolute new dir> \\
        --fixture-dir <absolute base fixture dir>

The read-only credential is read from the environment variable named by `TOKEN_ENV_VAR_NAME`
(`HAYES_FETCH_GITHUB_TOKEN`), exactly once, inside `main()` (D68-03, D68-09); it reaches only
the Authorization header of each request and is never printed, written or raised.

CLAUDE.md § Scope forbids any run of this command in milestone v6.6. The module is proven only
against a recorded opener injected in place of the socket call; nothing here has been run
against the network.

Transport (R68-01). The module carries its own GET-only transport. Its method, scheme, host and
path checks, its four ruled URL patterns and their refusal codes are copied from the DEMO-1B
transport, which this module does not import, and one more check narrows the commit path to the
single ruled commit `COMMIT_SHA` (`FETCH_COMMIT_REFUSED`). Every check runs before any request
is built, and before the token is read. The fetch may only narrow that allowlist, never widen
it (D68-02).

Output (R68-03, R68-04, D68-10, D68-11). The six reads of the ruled order (the repository, the
commit, the tree, and the one workflow blob, the one at `.github/workflows/ci.yml` (D74.1-01),
three times, once per workflow slot) are retained under a temp sibling `<out>.partial`, with the
index and the materialised manifest in the exact layout the run service's retained-set verifier
accepts; one rename then moves the complete set to `--out`. An existing `--out` is refused, and
on any refusal the temp sibling is removed, the
removal retried over the rename waits (D70-03); if it is still present the refusal's detail
names it (`leftover <path>`), and a later fetch refuses it with `temp sibling exists: <path>`
(D70-04). Success prints `retained_set_directory: <out>` and
`retained_set_sha256: <hex>`; a refusal prints `refusal: <CODE>` and, when it has one,
`detail: <text>`.

Consumption (D72-03, D72-04): the fetch may be repeated until the run starts; it refuses once the
record exists, and after the v6.7 close (`FETCH_CONSUMPTION_RECORD_EXISTS`,
`FETCH_AUTHORIZATION_EXPIRED`, the close marker checked first, before any request).
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Callable
from datetime import datetime, timezone
from pathlib import Path
from typing import Final, NamedTuple

import hayes_verify.demo3_fixture_run as fixture_run
from hayes_verify import run_service_chain as chain

# ---------------------------------------------------------------------------------------------
# Transport constants (each equal to the DEMO-1B transport's value of the same name)
# ---------------------------------------------------------------------------------------------

API_HOST: Final[str] = "api.github.com"
API_BASE_URL: Final[str] = "https://api.github.com"
REPOSITORY_OWNER: Final[str] = "oscarmackjr-twg"
REPOSITORY_NAME: Final[str] = "RiskMVP"

ALLOWED_HTTP_METHODS: Final[frozenset[str]] = frozenset({"GET"})
API_VERSION: Final[str] = "2022-11-28"
ACCEPT_MEDIA_TYPE: Final[str] = "application/vnd.github+json"
REQUEST_TIMEOUT_SECONDS: Final[int] = 30

RECORDED_HEADER_NAMES: Final[tuple[str, ...]] = (
    "Retry-After",
    "X-GitHub-Request-Id",
    "X-RateLimit-Remaining",
    "X-RateLimit-Reset",
)
_RECORDED_HEADER_NAMES_LOWER: Final[dict[str, str]] = {
    name.lower(): name for name in RECORDED_HEADER_NAMES
}

_SHA_PATTERN: Final[str] = "[0-9a-f]{40}"
_OWNER_REPO: Final[str] = f"{re.escape(REPOSITORY_OWNER)}/{re.escape(REPOSITORY_NAME)}"
_API_BASE: Final[str] = re.escape(API_BASE_URL)

RULED_URL_PATTERNS: Final[tuple[re.Pattern[str], ...]] = (
    re.compile(rf"{_API_BASE}/repos/{_OWNER_REPO}"),
    re.compile(rf"{_API_BASE}/repos/{_OWNER_REPO}/commits/{_SHA_PATTERN}"),
    re.compile(rf"{_API_BASE}/repos/{_OWNER_REPO}/git/trees/{_SHA_PATTERN}\?recursive=1"),
    re.compile(rf"{_API_BASE}/repos/{_OWNER_REPO}/git/blobs/{_SHA_PATTERN}"),
)

_FULL_SHA_RE: Final[re.Pattern[str]] = re.compile(rf"^{_SHA_PATTERN}$")

# The narrowing (D68-02): the one ruled commit of the one ruled repository.
COMMIT_SHA: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"

# D68-09. Agent pick (not a ruling): the name.
TOKEN_ENV_VAR_NAME: Final[str] = "HAYES_FETCH_GITHUB_TOKEN"

# ---------------------------------------------------------------------------------------------
# Retained-set format (each equal to the run service's retained-set verifier's constant)
# ---------------------------------------------------------------------------------------------

RETAINED_RESPONSES_DIRNAME: Final[str] = "retained_responses"
INDEX_NAME: Final[str] = "retained_index.json"
MATERIALISED_DIRNAME: Final[str] = "materialised"
INDEX_RECORD_KIND: Final[str] = "RUN_SERVICE_RETAINED_INDEX"
SET_DIGEST_RECORD_KIND: Final[str] = "RUN_SERVICE_RETAINED_SET_DIGEST"
ORIGIN_RETAINED: Final[str] = "RETAINED_GITHUB_RESPONSE"
ORIGIN_FIXTURE: Final[str] = "FIXTURE_SUPPLIED"
RETAINED_SOURCE_PREFIX: Final[str] = "fixture:retained/"
WORKFLOW_PATH_PATTERN: Final[str] = "\\.github/workflows/[^/]+\\.ya?ml"
# D74.1-01 (74.1-DISCUSSION-LOG.md, "ci.yml by exact path") amends R68-04: the one blob at this
# exact path serves all three slots; other workflow files are ignored.
WORKFLOW_BLOB_PATH: Final[str] = ".github/workflows/ci.yml"

# Response number, workflow slot, evidence record id (R45 Q4): the ci.yml blob serves each slot.
BINDINGS: Final[tuple[tuple[str, str, str], ...]] = (
    ("RESP-0004", "S033_WORKFLOW_BLOB", "EV-0017"),
    ("RESP-0005", "S039_WORKFLOW_BLOB", "EV-0019"),
    ("RESP-0006", "S042_WORKFLOW_BLOB", "EV-0020"),
)

# R68-03 "the expected corpus": the fixture-run digest of the base fixture manifest.
BASE_FIXTURE_CORPUS_SHA256: Final[str] = (
    "37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31"
)

# D68-10. Agent pick (not a ruling): the suffix.
TEMP_SUFFIX: Final[str] = ".partial"

# Agent pick (not a ruling): the exit values, inside the measured set {0, 2..14, 20..27}.
EXIT_OK: Final[int] = 0
EXIT_USAGE: Final[int] = 2
EXIT_REFUSED: Final[int] = 3

# Agent pick (not a ruling): every refusal code name.
FETCH_ARGUMENTS_REFUSED: Final[str] = "FETCH_ARGUMENTS_REFUSED"
FETCH_OUTPUT_EXISTS: Final[str] = "FETCH_OUTPUT_EXISTS"
FETCH_OUTPUT_REFUSED: Final[str] = "FETCH_OUTPUT_REFUSED"
FETCH_FIXTURE_REFUSED: Final[str] = "FETCH_FIXTURE_REFUSED"
FETCH_TOKEN_ABSENT: Final[str] = "FETCH_TOKEN_ABSENT"
FETCH_TOKEN_REFUSED: Final[str] = "FETCH_TOKEN_REFUSED"
FETCH_REQUEST_REFUSED: Final[str] = "FETCH_REQUEST_REFUSED"
FETCH_READ_REFUSED: Final[str] = "FETCH_READ_REFUSED"
FETCH_WORKFLOW_BLOB_COUNT: Final[str] = "FETCH_WORKFLOW_BLOB_COUNT"
FETCH_FAILED: Final[str] = "FETCH_FAILED"
FETCH_COMMIT_REFUSED: Final[str] = "FETCH_COMMIT_REFUSED"
FETCH_AUTHORIZATION_EXPIRED: Final[str] = "FETCH_AUTHORIZATION_EXPIRED"
FETCH_CONSUMPTION_RECORD_EXISTS: Final[str] = "FETCH_CONSUMPTION_RECORD_EXISTS"

# D72-01 / D72-04 (plan 72-03). The repository root is derived from this module's own location
# (the fetch takes no repository-root argument), so a fresh store root cannot bypass the check.
# Agent pick (not a ruling): the names; the paths are the run service store's (72-02).
REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
V67_CONSUMPTION_RECORD_PATH: Final[Path] = (
    REPOSITORY_ROOT / ".planning" / "v6.7-RISKMVP-CONSUMPTION.json"
)
V67_CLOSE_MARKER_PATHS: Final[tuple[Path, Path]] = (
    REPOSITORY_ROOT / ".planning" / "v6.7-MILESTONE-AUDIT.md",
    REPOSITORY_ROOT / ".planning" / "milestones" / "v6.7-MILESTONE-AUDIT.md",
)


# ---------------------------------------------------------------------------------------------
# Types
# ---------------------------------------------------------------------------------------------


class TransportResponse(NamedTuple):
    """What `github_get` returns. No request field of any kind: only response-side data ever
    reaches a retained artifact, a classification, or an exception message."""

    url: str
    status: int | None
    headers: tuple[tuple[str, str], ...]
    body: bytes
    error: str | None
    retrieved_at_utc: str


class RawReply(NamedTuple):
    """The opener seam's own return type: one HTTP attempt's raw, unclassified result."""

    status: int | None
    headers: tuple[tuple[str, str], ...]
    body: bytes
    error: str | None


class Read(NamedTuple):
    """One typed read: the underlying response, the decoded value (or `None` on any failure),
    and a read-error string naming the cause distinctly (or `None` on success)."""

    response: TransportResponse
    value: object
    read_error: str | None


Fetch = Callable[[str], TransportResponse]
Opener = Callable[["urllib.request.Request"], RawReply]


class TransportRefusedError(RuntimeError):
    """Raised, never swallowed, when a request is refused by `_REQUEST_CHECKS` before any
    `urllib.request.Request` is built. Carries a code from `REFUSAL_CODES` and a detail string;
    neither ever carries the token, since refusal is decided before the token provider is
    called."""

    def __init__(self, code: str, *, detail: str = "") -> None:
        super().__init__(code)
        self.code = code
        self.detail = detail


class TransportPreconditionError(ValueError):
    """Raised for a malformed token or clock value. Never carries the token itself."""


class FetchRefusedError(RuntimeError):
    """A named refusal of the fetch command. `code` is one of the `FETCH_*` codes; `detail`
    never carries the token."""

    def __init__(self, code: str, *, detail: str = "") -> None:
        super().__init__(code)
        self.code = code
        self.detail = detail


# ---------------------------------------------------------------------------------------------
# Transport (the DEMO-1B transport's semantics and strings, narrowed to COMMIT_SHA)
# ---------------------------------------------------------------------------------------------


def _method_is_allowed(method: str, url: str) -> bool:
    return method in ALLOWED_HTTP_METHODS


def _scheme_is_https(method: str, url: str) -> bool:
    return urllib.parse.urlsplit(url).scheme == "https"


def _host_is_the_api_host(method: str, url: str) -> bool:
    return urllib.parse.urlsplit(url).netloc == API_HOST


def _path_is_ruled(method: str, url: str) -> bool:
    return any(pattern.fullmatch(url) for pattern in RULED_URL_PATTERNS)


def _commit_is_pinned(method: str, url: str) -> bool:
    """False only for a URL on the ruled commit path whose sha is not `COMMIT_SHA`."""
    if RULED_URL_PATTERNS[1].fullmatch(url) is None:
        return True
    return url.rsplit("/", 1)[1] == COMMIT_SHA


# First match wins; the four transport checks, then the narrowing.
_REQUEST_CHECKS: Final[tuple[tuple[str, Callable[[str, str], bool]], ...]] = (
    ("TRANSPORT_METHOD_REFUSED", _method_is_allowed),
    ("TRANSPORT_SCHEME_REFUSED", _scheme_is_https),
    ("TRANSPORT_HOST_REFUSED", _host_is_the_api_host),
    ("TRANSPORT_PATH_REFUSED", _path_is_ruled),
    (FETCH_COMMIT_REFUSED, _commit_is_pinned),
)

REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _predicate in _REQUEST_CHECKS)


def _require_admitted(method: str, url: str) -> None:
    """Refuse before any request is built. First-match-wins over `_REQUEST_CHECKS`."""
    for code, predicate in _REQUEST_CHECKS:
        if not predicate(method, url):
            raise TransportRefusedError(code, detail=f"{method} {url}")


def _require_full_sha(value: str, *, code: str = "TRANSPORT_PATH_REFUSED") -> str:
    if not isinstance(value, str) or not _FULL_SHA_RE.fullmatch(value):
        raise TransportRefusedError(code, detail=f"not a full 40-hex sha: {value!r}")
    return value


def repository_url() -> str:
    return f"{API_BASE_URL}/repos/{REPOSITORY_OWNER}/{REPOSITORY_NAME}"


def commit_url(*, commit_sha: str) -> str:
    sha = _require_full_sha(commit_sha)
    return f"{API_BASE_URL}/repos/{REPOSITORY_OWNER}/{REPOSITORY_NAME}/commits/{sha}"


def tree_url(*, tree_sha: str) -> str:
    sha = _require_full_sha(tree_sha)
    return f"{API_BASE_URL}/repos/{REPOSITORY_OWNER}/{REPOSITORY_NAME}/git/trees/{sha}?recursive=1"


def blob_url(*, blob_sha: str) -> str:
    sha = _require_full_sha(blob_sha)
    return f"{API_BASE_URL}/repos/{REPOSITORY_OWNER}/{REPOSITORY_NAME}/git/blobs/{sha}"


def _require_valid_token(token: object) -> str:
    """A non-empty `str` of printable ASCII `!`..`~`, no whitespace. The error message never
    contains the token."""
    if not isinstance(token, str) or not token:
        raise TransportPreconditionError("token_provider() must return a non-empty str")
    if not all("!" <= character <= "~" for character in token):
        raise TransportPreconditionError(
            "token_provider() returned a value containing whitespace or a non-printable character"
        )
    return token


def _require_valid_instant(instant: object) -> str:
    if not isinstance(instant, str) or not re.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", instant
    ):
        raise TransportPreconditionError("clock() must return a UTC instant of the pinned shape")
    return instant


def _filter_recorded_headers(headers: object) -> tuple[tuple[str, str], ...]:
    """Keep only headers whose name equals one of `RECORDED_HEADER_NAMES` case-insensitively,
    stored under the canonical spelling, sorted."""
    kept: dict[str, str] = {}
    items: list[tuple[str, str]]
    if hasattr(headers, "items"):
        items = list(headers.items())  # type: ignore[attr-defined]
    else:
        items = list(headers)  # type: ignore[arg-type]
    for name, value in items:
        canonical = _RECORDED_HEADER_NAMES_LOWER.get(str(name).lower())
        if canonical is not None:
            kept[canonical] = value
    return tuple(sorted(kept.items()))


def github_get(
    url: str,
    *,
    token_provider: Callable[[], str],
    clock: Callable[[], str],
    opener: Opener | None = None,
    method: str = "GET",
) -> TransportResponse:
    """Walk `_REQUEST_CHECKS` first; only then call `token_provider()` once, validate the token,
    build exactly one `urllib.request.Request`, call the opener exactly once, call `clock()` once,
    and return a `TransportResponse`. Nothing is retried."""
    _require_admitted(method, url)
    token = _require_valid_token(token_provider())
    request = urllib.request.Request(
        url,
        method="GET",
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": ACCEPT_MEDIA_TYPE,
            "X-GitHub-Api-Version": API_VERSION,
        },
    )
    try:
        raw = (opener or _urllib_open)(request)
    except Exception as exc:  # noqa: BLE001 -- response-side, classified, never raised
        raw = RawReply(
            status=None, headers=(), body=b"", error=f"ResponseFailure: {type(exc).__name__}"
        )
    instant = _require_valid_instant(clock())
    return TransportResponse(
        url=url,
        status=raw.status,
        headers=raw.headers,
        body=raw.body,
        error=raw.error,
        retrieved_at_utc=instant,
    )


def make_fetch(
    *,
    token_provider: Callable[[], str],
    clock: Callable[[], str],
    opener: Opener | None = None,
) -> Fetch:
    """A closure over `github_get`; its `repr` names no token (it is a plain function object)."""

    def fetch(url: str) -> TransportResponse:
        return github_get(url, token_provider=token_provider, clock=clock, opener=opener)

    return fetch


class _NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Never follows a redirect: a 3xx surfaces as an `HTTPError` carrying its own status."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


# An explicit empty `ProxyHandler` replaces the default one, which would read proxy settings
# from the ambient environment and could route the Bearer token through a proxy.
_OPENER: Final = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirectHandler)


def _reply_from_http_error(exc: urllib.error.HTTPError) -> RawReply:
    """Reads only `exc.code`, `exc.headers` (filtered to `RECORDED_HEADER_NAMES`) and `exc.read()`.
    `error` is `None`: the status carries the failure. Never `str(exc)`/`repr(exc)`."""
    return RawReply(
        status=exc.code,
        headers=_filter_recorded_headers(exc.headers),
        body=exc.read(),
        error=None,
    )


def _urllib_open(request: urllib.request.Request) -> RawReply:
    """The only `urllib` open call in this module."""
    try:
        with _OPENER.open(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            body = response.read()
            status = response.status
            headers = _filter_recorded_headers(response.headers.items())
    except urllib.error.HTTPError as exc:
        return _reply_from_http_error(exc)
    except urllib.error.URLError as exc:
        return RawReply(
            status=None, headers=(), body=b"", error=f"URLError: {type(exc.reason).__name__}"
        )
    return RawReply(status=status, headers=headers, body=body, error=None)


def classify_response(response: TransportResponse) -> str | None:
    """Exact strings, first match wins. Never raises."""
    status = response.status
    if status is None:
        return f"TransportFailure: {response.error}"
    if status == 200:
        return None
    if status in (301, 302, 303, 307, 308):
        return f"Redirected: status={status}"
    if status == 401:
        return "Unauthorized: status=401"
    if status == 403:
        headers = dict(response.headers)
        if headers.get("X-RateLimit-Remaining") == "0":
            return "RateLimited: status=403, X-RateLimit-Remaining=0"
        return "Forbidden: status=403"
    if status == 429:
        return "RateLimited: status=429"
    if status == 404:
        return "NotFound: status=404"
    if status == 422:
        return "Unprocessable: status=422"
    return f"HttpStatus: status={status}"


def _decode_json_object(response: TransportResponse) -> tuple[dict | None, str | None]:
    """`classify_response` first; then `MalformedBody: not a JSON object` when the body does not
    decode to a JSON object. Returns `(value, read_error)`."""
    classification = classify_response(response)
    if classification is not None:
        return None, classification
    try:
        decoded = json.loads(response.body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None, "MalformedBody: not a JSON object"
    if not isinstance(decoded, dict):
        return None, "MalformedBody: not a JSON object"
    return decoded, None


def read_repository(fetch: Fetch) -> Read:
    response = fetch(repository_url())
    value, read_error = _decode_json_object(response)
    return Read(response=response, value=value, read_error=read_error)


def read_commit(fetch: Fetch, *, commit_sha: str) -> Read:
    response = fetch(commit_url(commit_sha=commit_sha))
    value, read_error = _decode_json_object(response)
    if read_error is None and value is not None:
        if value.get("sha") != commit_sha:
            read_error = "TARGET_REF_MOVED: commit sha drift"
            value = None
        else:
            commit_block = value.get("commit")
            tree_block = commit_block.get("tree") if isinstance(commit_block, dict) else None
            tree_sha = tree_block.get("sha") if isinstance(tree_block, dict) else None
            if not isinstance(tree_sha, str) or not _FULL_SHA_RE.fullmatch(tree_sha):
                read_error = "MalformedBody: commit tree sha"
                value = None
    return Read(response=response, value=value, read_error=read_error)


def read_tree(fetch: Fetch, *, tree_sha: str) -> Read:
    response = fetch(tree_url(tree_sha=tree_sha))
    value, read_error = _decode_json_object(response)
    if read_error is None and value is not None:
        if value.get("sha") != tree_sha:
            read_error = "TARGET_REF_MOVED: tree sha drift"
            value = None
        elif value.get("truncated") is not False:
            read_error = "PaginationTruncated: tree truncated"
            value = None
        elif not isinstance(value.get("tree"), list):
            read_error = "MalformedBody: tree entries"
            value = None
    return Read(response=response, value=value, read_error=read_error)


def read_blob(fetch: Fetch, *, blob_sha: str) -> Read:
    response = fetch(blob_url(blob_sha=blob_sha))
    body_value, read_error = _decode_json_object(response)
    value: object = None
    if read_error is None and body_value is not None:
        if body_value.get("sha") != blob_sha:
            read_error = "TARGET_REF_MOVED: blob sha drift"
        elif body_value.get("encoding") != "base64":
            read_error = "MalformedBody: blob encoding"
        else:
            content = body_value.get("content")
            try:
                decoded_bytes = base64.b64decode(
                    str(content).replace("\n", ""), validate=True
                )
            except Exception:  # noqa: BLE001 -- any decode failure is one classified cause
                read_error = "MalformedBody: blob content"
            else:
                declared_size = body_value.get("size")
                if declared_size != len(decoded_bytes):
                    read_error = "MalformedBody: blob size"
                else:
                    digest = hashlib.sha1(
                        b"blob %d\x00" % len(decoded_bytes) + decoded_bytes, usedforsecurity=False
                    ).hexdigest()
                    if digest != blob_sha:
                        read_error = "TARGET_REF_MOVED: blob content does not hash to its sha"
                    else:
                        value = decoded_bytes
    return Read(response=response, value=value, read_error=read_error)


# ---------------------------------------------------------------------------------------------
# Retained-set writer
# ---------------------------------------------------------------------------------------------


def workflow_blob_sha(tree_value: dict) -> str:
    """The sha of the one blob at `WORKFLOW_BLOB_PATH`; zero or several such entries is a
    refusal raised before any blob is requested (R68-04 as amended by D74.1-01). Other workflow
    files are ignored."""
    entries = tree_value.get("tree") if isinstance(tree_value, dict) else None
    found = [
        entry["sha"]
        for entry in (entries if isinstance(entries, list) else [])
        if isinstance(entry, dict)
        and entry.get("type") == "blob"
        and isinstance(entry.get("sha"), str)
        and _FULL_SHA_RE.fullmatch(entry["sha"])
        and isinstance(entry.get("path"), str)
        and entry["path"] == WORKFLOW_BLOB_PATH
    ]
    if len(found) != 1:
        raise FetchRefusedError(
            FETCH_WORKFLOW_BLOB_COUNT, detail=f"{len(found)} blobs at {WORKFLOW_BLOB_PATH}"
        )
    return found[0]


def provenance_bytes(response: TransportResponse, artifact_id: str) -> tuple[dict, bytes]:
    """The provenance record of one retained response, and its bytes, in the retained-response
    writer's form; built only from the response's own fields."""
    body_bytes = response.body
    record = {
        "artifact_id": artifact_id,
        "body_byte_count": len(body_bytes),
        "body_file": f"{artifact_id}.body",
        "body_sha256": hashlib.sha256(body_bytes).hexdigest(),
        "error": response.error,
        "headers": [list(pair) for pair in response.headers],
        "method": "GET",
        "retrieved_at_utc": response.retrieved_at_utc,
        "status": response.status,
        "url": response.url,
    }
    return record, (json.dumps(record, indent=2, sort_keys=True) + "\n").encode("utf-8")


def build_index(base_manifest: dict, bodies: dict[str, str]) -> dict:
    """The index over every record id of the base manifest, sorted by id."""
    base_digest = fixture_run.fixture_corpus_sha256(base_manifest)
    bound = {record_id: (artifact_id, slot) for artifact_id, slot, record_id in BINDINGS}
    slots = {
        entry["evidence_record_id"]: entry["slot_id"]
        for key in ("records", "supplied")
        for entry in base_manifest[key]
    }
    records = []
    for record_id in sorted(slots):
        if record_id in bound:
            artifact_id = bound[record_id][0]
            records.append(
                {
                    "evidence_record_id": record_id,
                    "slot_id": slots[record_id],
                    "origin": ORIGIN_RETAINED,
                    "artifact_id": artifact_id,
                    "body_sha256": bodies[artifact_id],
                    "fixture_corpus_sha256": None,
                }
            )
        else:
            records.append(
                {
                    "evidence_record_id": record_id,
                    "slot_id": slots[record_id],
                    "origin": ORIGIN_FIXTURE,
                    "artifact_id": None,
                    "body_sha256": None,
                    "fixture_corpus_sha256": base_digest,
                }
            )
    return {
        "record_kind": INDEX_RECORD_KIND,
        "schema_version": 1,
        "target": {
            "repository_name": REPOSITORY_OWNER + "/" + REPOSITORY_NAME,
            "commit_sha": COMMIT_SHA,
        },
        "base_fixture_corpus_sha256": base_digest,
        "materialised_manifest_sha256": "0" * 64,
        "records": records,
    }


def materialise(base_manifest: dict, index: dict, texts: dict[str, str]) -> dict:
    """The base manifest with the index target and the retained records' text and source."""
    rebuilt = json.loads(json.dumps(base_manifest))
    rebuilt["target"] = {
        "repository_name": index["target"]["repository_name"],
        "commit_sha": index["target"]["commit_sha"],
    }
    entries = {entry["evidence_record_id"]: entry for entry in index["records"]}
    for record in rebuilt["records"]:
        entry = entries.get(record["evidence_record_id"])
        if entry is not None and entry["origin"] == ORIGIN_RETAINED:
            record["content_text"] = texts[record["evidence_record_id"]]
            record["source"] = (
                RETAINED_SOURCE_PREFIX + record["slot_id"].lower() + "/" + entry["artifact_id"]
            )
    return rebuilt


def set_digest(directory: Path) -> str:
    """The set digest: one document of `[name, sha256]` over every file of the set, sorted by
    relative posix name, in the verifier's form."""
    root = Path(directory)
    names = [INDEX_NAME, MATERIALISED_DIRNAME + "/" + fixture_run.MANIFEST_NAME]
    names += [
        RETAINED_RESPONSES_DIRNAME + "/" + child.name
        for child in (root / RETAINED_RESPONSES_DIRNAME).iterdir()
    ]
    files = [
        [name, hashlib.sha256((root / name).read_bytes()).hexdigest()] for name in sorted(names)
    ]
    document = {"record_kind": SET_DIGEST_RECORD_KIND, "files": files}
    return hashlib.sha256(chain.record_bytes(document)).hexdigest()


def load_base_manifest(fixture_directory: Path) -> dict:
    """The base fixture manifest, refused unless the directory is absolute, exists, loads, has the
    expected corpus digest and carries each bound record under its slot (R68-03)."""
    directory = Path(fixture_directory)
    if not directory.is_absolute() or not directory.is_dir():
        raise FetchRefusedError(FETCH_FIXTURE_REFUSED, detail="not an absolute directory")
    try:
        base = fixture_run.load_fixture(directory)
        digest = fixture_run.fixture_corpus_sha256(base)
        slots = {entry["evidence_record_id"]: entry["slot_id"] for entry in base["records"]}
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        raise FetchRefusedError(FETCH_FIXTURE_REFUSED, detail="manifest unreadable") from exc
    if digest != BASE_FIXTURE_CORPUS_SHA256:
        raise FetchRefusedError(FETCH_FIXTURE_REFUSED, detail="not the expected corpus")
    for _artifact_id, slot_id, record_id in BINDINGS:
        if slots.get(record_id) != slot_id:
            raise FetchRefusedError(FETCH_FIXTURE_REFUSED, detail=f"{record_id} not {slot_id}")
    return base


def _output_problem(out: Path) -> tuple[str, str] | None:
    """`(code, detail)` for an unusable `--out`, else None (D68-10). An existing temp sibling
    `<out>.partial` is refused with a detail naming its path, `temp sibling exists: <path>`
    (D70-04); the other refusals carry no detail."""
    out = Path(out)
    if os.path.lexists(out) or out.is_junction():
        return FETCH_OUTPUT_EXISTS, ""
    if not out.is_absolute() or not out.parent.is_dir():
        return FETCH_OUTPUT_REFUSED, ""
    temp = out.with_name(out.name + TEMP_SUFFIX)
    if os.path.lexists(temp):
        return FETCH_OUTPUT_REFUSED, f"temp sibling exists: {temp}"
    return None


def _consumption_problem() -> tuple[str, str] | None:
    """`(code, detail)` once the v6.7 run has consumed or the v6.7 milestone has closed, else
    None (D72-01, D72-03, D72-04). Either close marker, as a file or a link, comes first, then
    the consumption record. Each detail names the file, never its absolute path. The module
    globals are read at call time."""
    for marker in V67_CLOSE_MARKER_PATHS:
        if marker.exists() or marker.is_symlink():
            return FETCH_AUTHORIZATION_EXPIRED, f"the v6.7 close marker exists: {marker.name}"
    record = V67_CONSUMPTION_RECORD_PATH
    if record.exists() or record.is_symlink():
        detail = f"the v6.7 consumption record exists: {record.name}"
        return FETCH_CONSUMPTION_RECORD_EXISTS, detail
    return None


def _write_new(path: Path, data: bytes) -> None:
    with path.open("xb") as handle:
        handle.write(data)


def _require_read(read: Read) -> object:
    if read.read_error is not None:
        raise FetchRefusedError(FETCH_READ_REFUSED, detail=read.read_error)
    return read.value


def _retain_into(temp: Path, fetch: Fetch, base_manifest: dict) -> str:
    responses = temp / RETAINED_RESPONSES_DIRNAME
    responses.mkdir()
    bodies: dict[str, str] = {}

    def retaining(url: str) -> TransportResponse:
        response = fetch(url)
        artifact_id = f"RESP-{len(bodies) + 1:04d}"
        record, data = provenance_bytes(response, artifact_id)
        _write_new(responses / record["body_file"], response.body)
        _write_new(responses / f"{artifact_id}.json", data)
        bodies[artifact_id] = record["body_sha256"]
        return response

    try:
        _require_read(read_repository(retaining))
        commit = _require_read(read_commit(retaining, commit_sha=COMMIT_SHA))
        tree_sha = commit["commit"]["tree"]["sha"]  # type: ignore[index]
        tree = _require_read(read_tree(retaining, tree_sha=tree_sha))
        blob_sha = workflow_blob_sha(tree)  # type: ignore[arg-type]
        texts: dict[str, str] = {}
        for _artifact_id, _slot_id, record_id in BINDINGS:
            data = _require_read(read_blob(retaining, blob_sha=blob_sha))
            try:
                texts[record_id] = data.decode("utf-8")  # type: ignore[union-attr]
            except UnicodeDecodeError as exc:
                raise FetchRefusedError(
                    FETCH_READ_REFUSED, detail="MalformedBody: blob is not UTF-8"
                ) from exc
    except TransportRefusedError as exc:
        raise FetchRefusedError(FETCH_REQUEST_REFUSED, detail=f"{exc.code} {exc.detail}") from exc
    except TransportPreconditionError as exc:
        raise FetchRefusedError(FETCH_TOKEN_REFUSED, detail=str(exc)) from exc
    index = build_index(base_manifest, bodies)
    materialised = materialise(base_manifest, index, texts)
    materialised_bytes = chain.record_bytes(materialised)
    index["materialised_manifest_sha256"] = chain.sha256_hex(materialised_bytes)
    (temp / MATERIALISED_DIRNAME).mkdir()
    _write_new(temp / MATERIALISED_DIRNAME / fixture_run.MANIFEST_NAME, materialised_bytes)
    _write_new(temp / INDEX_NAME, chain.record_bytes(index))
    return set_digest(temp)


# R69-15 (4), developer selection "8 tries, ~3.6 s max (Recommended)": the waits between the
# eight attempts of the output rename. Only a PermissionError is retried (R69-14).
RENAME_RETRY_WAITS_SECONDS: Final[tuple[float, ...]] = (0.05, 0.1, 0.2, 0.4, 0.8, 1.0, 1.0)

# Agent pick (not a ruling): the wait between rename attempts is this module-level seam, so a
# test can record the waits without sleeping.
_sleep: Callable[[float], None] = time.sleep


def _rename_into_place(temp: Path, out: Path) -> None:
    """Rename the complete temp sibling to `out` (R69-14). A PermissionError, on Windows typically
    a scanner or indexer briefly holding a just-written file, is retried after each wait of
    `RENAME_RETRY_WAITS_SECONDS`; the eighth attempt's PermissionError, and any other OSError at
    once, propagates unchanged."""
    for wait in RENAME_RETRY_WAITS_SECONDS:
        try:
            temp.rename(out)
        except PermissionError:
            _sleep(wait)
        else:
            return
    temp.rename(out)


def _remove_temp(temp: Path) -> bool:
    """Remove the temp sibling, True once it is gone (D70-03). A failed removal, on Windows
    typically a scanner still holding a file, is retried after each wait of
    `RENAME_RETRY_WAITS_SECONDS` through `_sleep` (eight attempts, about 3.6 s at most); no wait
    when the first attempt succeeds. False if the temp sibling is still present afterwards."""
    for wait in (*RENAME_RETRY_WAITS_SECONDS, None):
        if not os.path.lexists(temp):
            return True
        try:
            shutil.rmtree(temp)
        except OSError:
            pass
        if not os.path.lexists(temp):
            return True
        if wait is not None:
            _sleep(wait)
    return False


def _with_leftover(detail: str, temp: Path) -> str:
    """`detail` with the path of a temp sibling the cleanup could not remove appended (D70-03)."""
    if detail:
        return f"{detail}; leftover {temp}"
    return f"leftover {temp}"


def fetch_retained_set(fetch: Fetch, base_manifest: dict, out: Path) -> str:
    """Fetch and write one retained set at `out` through the temp sibling and one rename, and
    return its digest. On any exception the temp sibling is removed, the removal retried over the
    rename waits (D70-03); if it is still present the refusal's detail names it (`leftover
    <path>`), and a later fetch refuses it with `temp sibling exists: <path>` (D70-04). An
    interrupt re-raises after the cleanup, and a temp sibling the cleanup could not remove is named
    on stderr as `leftover <path>` (D70-03, CR70-IN-01)."""
    out = Path(out)
    problem = _output_problem(out)
    if problem is not None:
        raise FetchRefusedError(problem[0], detail=problem[1])
    temp = out.with_name(out.name + TEMP_SUFFIX)
    try:
        temp.mkdir()
    except OSError as exc:
        raise FetchRefusedError(FETCH_OUTPUT_REFUSED, detail="temp sibling") from exc
    try:
        digest = _retain_into(temp, fetch, base_manifest)
        try:
            _rename_into_place(temp, out)
        except OSError as exc:
            raise FetchRefusedError(FETCH_OUTPUT_REFUSED, detail="rename") from exc
    except FetchRefusedError as refusal:
        if not _remove_temp(temp):
            raise FetchRefusedError(
                refusal.code, detail=_with_leftover(refusal.detail, temp)
            ) from refusal
        raise
    except Exception as exc:
        if not _remove_temp(temp):
            raise FetchRefusedError(
                FETCH_FAILED, detail=_with_leftover(type(exc).__name__, temp)
            ) from exc
        raise
    except BaseException:
        if not _remove_temp(temp):
            print(f"leftover {temp}", file=sys.stderr)
        raise
    return digest


# ---------------------------------------------------------------------------------------------
# Command
# ---------------------------------------------------------------------------------------------


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")  # noqa: UP017


def _parse_arguments(argv: list[str]) -> tuple[Path, Path] | None:
    """`(out, fixture_dir)` from exactly `--out <v> --fixture-dir <v>` in either order, each
    once, each value absolute and not a flag; else None."""
    if len(argv) != 4:
        return None
    values: dict[str, str] = {}
    for flag, value in ((argv[0], argv[1]), (argv[2], argv[3])):
        if flag not in ("--out", "--fixture-dir") or flag in values:
            return None
        if value.startswith("--") or not Path(value).is_absolute():
            return None
        values[flag] = value
    return Path(values["--out"]), Path(values["--fixture-dir"])


def _refuse(code: str, detail: str, status: int) -> int:
    print(f"refusal: {code}")
    if detail:
        print(f"detail: {detail}")
    return status


def main(argv: list[str] | None = None) -> int:
    """The fetch command. Exit `EXIT_OK` with two lines, or a refusal line and its exit value.

    The fetch may be repeated until the run starts; it refuses once the record exists, and after
    the v6.7 close (D72-03, D72-04), checked after the arguments and before `--out`."""
    try:
        arguments = _parse_arguments(sys.argv[1:] if argv is None else list(argv))
        if arguments is None:
            return _refuse(FETCH_ARGUMENTS_REFUSED, "", EXIT_USAGE)
        out, fixture_directory = arguments
        problem = _consumption_problem()
        if problem is not None:
            raise FetchRefusedError(problem[0], detail=problem[1])
        problem = _output_problem(out)
        if problem is not None:
            raise FetchRefusedError(problem[0], detail=problem[1])
        base_manifest = load_base_manifest(fixture_directory)
        token = os.environ.get(TOKEN_ENV_VAR_NAME)
        if not token:
            raise FetchRefusedError(FETCH_TOKEN_ABSENT)
        fetch = make_fetch(token_provider=lambda: token, clock=_utc_now)
        digest = fetch_retained_set(fetch, base_manifest, out)
    except FetchRefusedError as refusal:
        return _refuse(refusal.code, refusal.detail, EXIT_REFUSED)
    except Exception as exc:  # noqa: BLE001 -- one named failure, by type name only
        return _refuse(FETCH_FAILED, type(exc).__name__, EXIT_REFUSED)
    print(f"retained_set_directory: {out}")
    print(f"retained_set_sha256: {digest}")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
