"""The one live, GET-only, ruled-path-only GitHub REST transport this milestone permits (D30-01).

This module holds the whole of Phase 30's network capability. `_urllib_open` is the single
`urllib` call site in this module and, by D30-07's demo1b-scoped import-confinement gate, in the
entire `demo1b_` surface -- every other `src/hayes_verify/demo1b_*` module and every
`tests/test_demo1b_*` file reaches the network only through `github_get`/`make_fetch`, never
`urllib` itself. `ALLOWED_HTTP_METHODS` is checked, together with the scheme, host and path
allowlist below, strictly before `urllib.request.Request` is ever constructed (TRANSPORT-03) --
mirroring `demo1a_git_reader.ALLOWED_GIT_VERBS`'s allowlist-before-argv-construction discipline,
ported from a subprocess argv to an HTTP request. The credential is injected only through a
zero-argument `token_provider` callable, read only inside `github_get`, never from this module's
own environment (D30-02, the transport half of TRANSPORT-04); `CREDENTIAL_ENV_VAR_NAME` names the
variable Phase 31's own entry script reads, but this module never calls `os.environ`. TRANSPORT-07
is proven by
`tests/test_demo1b_github_transport.py::test_an_unstubbed_fetch_is_refused_by_the_netblock`,
which drives this module's real, unstubbed low-level call under the installed netblock and
observes `URLError: NetworkAccessBlockedError` -- the netblock's existing socket-level block
already covers every `urllib` call by construction (it patches `socket.create_connection`, which
`http.client`'s own `.connect()` reaches internally), so no new coverage is added here.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_github_transport.py
"""

from __future__ import annotations

import base64
import hashlib
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Callable
from typing import Final, NamedTuple

API_HOST: Final[str] = "api.github.com"
API_BASE_URL: Final[str] = "https://api.github.com"
REPOSITORY_OWNER: Final[str] = "oscarmackjr-twg"
REPOSITORY_NAME: Final[str] = "RiskMVP"
# The ruled target contract's own host spelling (schemas/demo1b_live_target_contract.schema.json's
# `repository_host` const) -- distinct from API_HOST, which is the REST API's own hostname.
REPOSITORY_HOST: Final[str] = "github.com"

ALLOWED_HTTP_METHODS: Final[frozenset[str]] = frozenset({"GET"})
API_VERSION: Final[str] = "2022-11-28"
ACCEPT_MEDIA_TYPE: Final[str] = "application/vnd.github+json"
REQUEST_TIMEOUT_SECONDS: Final[int] = 30

# Named here so it is not re-invented per phase; read only by Phase 31's entry script. This
# module never reads the environment -- see test_the_credential_environment_variable_name_is_pinned.
CREDENTIAL_ENV_VAR_NAME: Final[str] = "HAYES_DEMO1B_GITHUB_TOKEN"

REQUIRED_TOKEN_PERMISSIONS: Final[tuple[str, ...]] = ("Contents: read", "Metadata: read")

# A small allowlist, never the full header block -- the full block could carry request-side data
# on some client shapes, and TRANSPORT-04's redaction claim would be false the moment a retained
# or classified response carried a request header.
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

# Four ruled RiskMVP API paths only, each applied with `fullmatch` to the whole URL. No function
# in this module takes a ref or branch parameter -- every SHA-shaped segment above is checked
# again, independently, by the URL builders below (D20-13's "full SHA, never a ref" discipline,
# ported from the git reader to HTTP).
RULED_URL_PATTERNS: Final[tuple[re.Pattern[str], ...]] = (
    re.compile(rf"{_API_BASE}/repos/{_OWNER_REPO}"),
    re.compile(rf"{_API_BASE}/repos/{_OWNER_REPO}/commits/{_SHA_PATTERN}"),
    re.compile(rf"{_API_BASE}/repos/{_OWNER_REPO}/git/trees/{_SHA_PATTERN}\?recursive=1"),
    re.compile(rf"{_API_BASE}/repos/{_OWNER_REPO}/git/blobs/{_SHA_PATTERN}"),
)

_FULL_SHA_RE: Final[re.Pattern[str]] = re.compile(rf"^{_SHA_PATTERN}$")


class TransportResponse(NamedTuple):
    """What `github_get` returns. No request field of any kind -- only response-side data ever
    reaches a retained artifact, a classification, or an exception message (TRANSPORT-04)."""

    url: str
    status: int | None
    headers: tuple[tuple[str, str], ...]
    body: bytes
    error: str | None
    retrieved_at_utc: str


class RawReply(NamedTuple):
    """The opener seam's own return type -- one HTTP attempt's raw, unclassified result."""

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
    """Raised -- never swallowed -- when a request is refused by `_REQUEST_CHECKS` before any
    `urllib.request.Request` is built. Carries a code from `TRANSPORT_REFUSAL_CODES` and a detail
    string; neither ever carries the token, since refusal is decided before the token provider is
    ever called."""

    def __init__(self, code: str, *, detail: str = "") -> None:
        super().__init__(code)
        self.code = code
        self.detail = detail


class TransportPreconditionError(ValueError):
    """Raised for a malformed token or clock value -- a caller error at construction/call time,
    distinct from a `TransportRefusedError` refusal. Never carries the token itself."""


def _method_is_allowed(method: str, url: str) -> bool:
    return method in ALLOWED_HTTP_METHODS


def _scheme_is_https(method: str, url: str) -> bool:
    return urllib.parse.urlsplit(url).scheme == "https"


def _host_is_the_api_host(method: str, url: str) -> bool:
    return urllib.parse.urlsplit(url).netloc == API_HOST


def _path_is_ruled(method: str, url: str) -> bool:
    return any(pattern.fullmatch(url) for pattern in RULED_URL_PATTERNS)


# First match wins; derived, never hand-duplicated (IN-01 precedent,
# `demo1a_target_resolution.TARGET_RESOLUTION_REFUSAL_CODES`).
_REQUEST_CHECKS: Final[tuple[tuple[str, Callable[[str, str], bool]], ...]] = (
    ("TRANSPORT_METHOD_REFUSED", _method_is_allowed),
    ("TRANSPORT_SCHEME_REFUSED", _scheme_is_https),
    ("TRANSPORT_HOST_REFUSED", _host_is_the_api_host),
    ("TRANSPORT_PATH_REFUSED", _path_is_ruled),
)

TRANSPORT_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(
    code for code, _predicate in _REQUEST_CHECKS
)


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
    """A non-empty `str` of printable ASCII `!`..`~`, no whitespace. Never logs or echoes the
    candidate itself in a wholesale form beyond what `TransportPreconditionError`'s message
    already omits (the message never contains the token)."""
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
    stored under the canonical spelling, sorted. Accepts anything offering `.items()` (a `dict`,
    an `http.client.HTTPMessage`, or a duck-typed test double) or a plain iterable of pairs."""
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
    except Exception as exc:  # noqa: BLE001 -- WR-01: response-side, classified, never raised
        # `_urllib_open` catches `HTTPError`/`URLError` only; CPython lets errors from
        # `getresponse()`/`read()` (`TimeoutError`, `RemoteDisconnected`, `IncompleteRead`, ...)
        # escape raw. Each becomes a classified `TransportFailure`, by type name only, never
        # the exception's message (TRANSPORT-04).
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
    """Never follows a redirect: `redirect_request` returns `None` unconditionally, so a 3xx
    surfaces to the caller as an `HTTPError` carrying its own status, exactly like any other
    non-2xx response."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


# WR-07 (Phase 30 review): an explicit empty `ProxyHandler` replaces the default one, which reads
# HTTPS_PROXY/https_proxy/NO_PROXY (and, on Windows, the Internet Settings registry) and would
# route the Bearer token through whatever proxy the ambient environment names.
_OPENER: Final = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirectHandler)


def _reply_from_http_error(exc: urllib.error.HTTPError) -> RawReply:
    """Reads only `exc.code`, `exc.headers` (filtered to `RECORDED_HEADER_NAMES`) and `exc.read()`.
    `error` is `None` -- the status carries the failure. Never `str(exc)`/`repr(exc)`."""
    return RawReply(
        status=exc.code,
        headers=_filter_recorded_headers(exc.headers),
        body=exc.read(),
        error=None,
    )


def _urllib_open(request: urllib.request.Request) -> RawReply:
    """The only `urllib` call site in this module -- and, by D30-07, in the whole demo1b surface."""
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
            # WR-02 (Phase 30 review): total over a malformed body -- a `commit` or `commit.tree`
            # that is not an object is `MalformedBody`, never an `AttributeError`.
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


CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    ("ALLOWED_HTTP_METHODS", "test_the_http_verb_allowlist_is_pinned_to_exactly_get"),
    ("TRANSPORT_REFUSAL_CODES", "test_only_the_four_ruled_repository_paths_are_admitted"),
    ("RECORDED_HEADER_NAMES", "test_the_recorded_headers_are_an_allowlist_never_the_request"),
    ("CREDENTIAL_ENV_VAR_NAME", "test_the_credential_environment_variable_name_is_pinned"),
    ("_urllib_open", "test_an_unstubbed_fetch_is_refused_by_the_netblock"),
    ("_NoRedirectHandler", "test_redirects_are_never_followed"),
)
