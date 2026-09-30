"""TRANSPORT-03/04/07: 21 named tests for `src/hayes_verify/demo1b_github_transport.py` (30-01).

Every test in this file runs only under the installed netblock -- no test opens a network
connection, and `test_an_unstubbed_fetch_is_refused_by_the_netblock` is the positive control that
proves the block is load-bearing for this module's own real, unstubbed call site. This file
imports no `urllib`, `http`, `socket`, `subprocess`, `importlib` or `asyncio` name (D30-07): it
reaches the netblock's installed-state flag and error class through
`sys.modules["tests.aa4_suite_netblock"]`, the plugin identity `-p tests.aa4_suite_netblock`
installs, never through a top-level import of that module.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_github_transport.py
"""

from __future__ import annotations

import ast
import base64
import hashlib
import inspect
import sys
from pathlib import Path
from typing import Final

import demo1b_recorded_github as double
import pytest

from hayes_verify import demo1b_contracts
from hayes_verify import demo1b_github_transport as transport

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
MODULE_PATH: Final[Path] = REPO_ROOT / "src" / "hayes_verify" / "demo1b_github_transport.py"
THIS_TEST_FILE: Final[Path] = Path(__file__).resolve()


def _netblock() -> object:
    """The `-p`-loaded plugin identity, already installed by the time any test in this file
    runs -- reached through `sys.modules`, never through a top-level `import` of this file
    (which would put a `socket`-importing module on this test file's own D30-07 surface)."""
    return sys.modules["tests.aa4_suite_netblock"]


def _entry(corpus: dict, url: str) -> dict:
    for entry in corpus["responses"]:
        if entry["url"] == url:
            return entry
    raise AssertionError(f"no recorded entry for {url}")


def test_the_http_verb_allowlist_is_pinned_to_exactly_get() -> None:
    assert transport.ALLOWED_HTTP_METHODS == frozenset({"GET"})
    url = transport.repository_url()
    for method in ("POST", "PUT", "PATCH", "DELETE", "HEAD"):
        opener = double.RecordedOpener()
        with pytest.raises(transport.TransportRefusedError) as excinfo:
            transport.github_get(
                url,
                token_provider=lambda: double.SYNTHETIC_CLASSIC_TOKEN,
                clock=double.fixed_clock,
                opener=opener,
                method=method,
            )
        assert excinfo.value.code == "TRANSPORT_METHOD_REFUSED"
        assert opener.requests == []


def test_a_non_https_scheme_is_refused_before_any_request_is_built() -> None:
    for url in (
        "http://api.github.com/repos/oscarmackjr-twg/RiskMVP",
        "ftp://api.github.com/repos/oscarmackjr-twg/RiskMVP",
    ):
        opener = double.RecordedOpener()
        calls: list[int] = []

        def token_provider(calls: list[int] = calls) -> str:
            calls.append(1)
            return "token"

        with pytest.raises(transport.TransportRefusedError) as excinfo:
            transport.github_get(
                url, token_provider=token_provider, clock=double.fixed_clock, opener=opener
            )
        assert excinfo.value.code == "TRANSPORT_SCHEME_REFUSED"
        assert opener.requests == []
        assert calls == []


def test_any_host_other_than_the_api_host_is_refused() -> None:
    for url in (
        "https://github.com/repos/oscarmackjr-twg/RiskMVP",
        "https://api.github.com.evil.example/repos/oscarmackjr-twg/RiskMVP",
        "https://api.github.com:443/repos/oscarmackjr-twg/RiskMVP",
        "https://x@api.github.com/repos/oscarmackjr-twg/RiskMVP",
        "https://API.GITHUB.COM/repos/oscarmackjr-twg/RiskMVP",
    ):
        opener = double.RecordedOpener()
        with pytest.raises(transport.TransportRefusedError) as excinfo:
            transport.github_get(
                url,
                token_provider=lambda: double.SYNTHETIC_CLASSIC_TOKEN,
                clock=double.fixed_clock,
                opener=opener,
            )
        assert excinfo.value.code == "TRANSPORT_HOST_REFUSED"
        assert opener.requests == []


def test_only_the_four_ruled_repository_paths_are_admitted() -> None:
    good_urls = (
        transport.repository_url(),
        transport.commit_url(commit_sha=double.COMMIT_SHA),
        transport.tree_url(tree_sha=double.TREE_SHA),
        transport.blob_url(blob_sha=double.README_BLOB_SHA),
    )
    for url in good_urls:
        transport._require_admitted("GET", url)  # must not raise

    base = transport.repository_url()
    bad_urls = (
        "https://api.github.com/repos/another-owner/RiskMVP",
        "https://api.github.com/repos/oscarmackjr-twg/another-repo",
        f"{base}/branches/main",
        f"{base}/git/refs/heads/main",
        f"{base}/commits/main",
        f"{base}/git/trees/{'a' * 40}",
        f"{base}/git/trees/{'a' * 40}?recursive=1&extra=1",
        f"{base}/git/blobs/{'a' * 39}",
        f"{base}/commits/{'A' * 40}",
        f"{base}/../RiskMVP",
        f"{base}/",
        f"{base}#fragment",
        f"{base}\n",
    )
    for url in bad_urls:
        with pytest.raises(transport.TransportRefusedError) as excinfo:
            transport._require_admitted("GET", url)
        assert excinfo.value.code == "TRANSPORT_PATH_REFUSED", url

    assert transport.TRANSPORT_REFUSAL_CODES == tuple(
        code for code, _predicate in transport._REQUEST_CHECKS
    )
    assert transport.TRANSPORT_REFUSAL_CODES == (
        "TRANSPORT_METHOD_REFUSED",
        "TRANSPORT_SCHEME_REFUSED",
        "TRANSPORT_HOST_REFUSED",
        "TRANSPORT_PATH_REFUSED",
    )


def test_the_url_builders_require_a_full_sha_and_have_no_default() -> None:
    for builder, param_name in (
        (transport.commit_url, "commit_sha"),
        (transport.tree_url, "tree_sha"),
        (transport.blob_url, "blob_sha"),
    ):
        signature = inspect.signature(builder)
        parameter = signature.parameters[param_name]
        assert parameter.kind == inspect.Parameter.KEYWORD_ONLY
        assert parameter.default is inspect.Parameter.empty

        for bad_value in ("main", "HEAD", "a" * 39, "A" * 40):
            with pytest.raises(transport.TransportRefusedError) as excinfo:
                builder(**{param_name: bad_value})
            assert excinfo.value.code == "TRANSPORT_PATH_REFUSED"

    for name, obj in vars(transport).items():
        if not inspect.isfunction(obj) or name.startswith("_"):
            continue
        for param_name in inspect.signature(obj).parameters:
            assert param_name not in ("ref", "branch", "refname"), (name, param_name)


def test_the_request_carries_the_pinned_headers_and_the_injected_token() -> None:
    url = transport.repository_url()
    opener = double.RecordedOpener()
    captured_headers: list[tuple[str | None, str | None]] = []

    def capturing_opener(request: object) -> transport.RawReply:
        captured_headers.append(
            (
                request.get_header("Accept"),  # type: ignore[attr-defined]
                # `Request.get_header` does no case-folding of its own; the key it looks up
                # must match the exact `str.capitalize()`-normalised form `add_header` stored.
                request.get_header("X-github-api-version"),  # type: ignore[attr-defined]
            )
        )
        return opener(request)

    calls = {"n": 0}

    def token_provider() -> str:
        calls["n"] += 1
        return double.SYNTHETIC_CLASSIC_TOKEN

    fetch = transport.make_fetch(
        token_provider=token_provider, clock=double.fixed_clock, opener=capturing_opener
    )
    response = fetch(url)

    assert opener.requests == [("GET", url, f"Bearer {double.SYNTHETIC_CLASSIC_TOKEN}")]
    assert captured_headers == [(transport.ACCEPT_MEDIA_TYPE, transport.API_VERSION)]
    assert calls["n"] == 1

    entry = double.load_corpus()["responses"][0]
    assert entry["url"] == url
    assert response.status == 200
    assert response.headers == tuple((name, value) for name, value in entry["headers"])
    assert response.body == double.body_bytes(entry["body"])


def test_every_classified_status_is_returned_once_and_never_retried() -> None:
    url = transport.repository_url()
    cases = (
        transport.RawReply(status=301, headers=(), body=b"", error=None),
        transport.RawReply(status=401, headers=(), body=b"", error=None),
        transport.RawReply(
            status=403, headers=(("X-RateLimit-Remaining", "0"),), body=b"", error=None
        ),
        transport.RawReply(status=403, headers=(), body=b"", error=None),
        transport.RawReply(status=404, headers=(), body=b"", error=None),
        transport.RawReply(status=422, headers=(), body=b"", error=None),
        transport.RawReply(status=429, headers=(), body=b"", error=None),
        transport.RawReply(status=500, headers=(), body=b"", error=None),
    )
    for reply in cases:
        opener = double.RecordedOpener(overrides={url: reply})
        response = transport.github_get(
            url,
            token_provider=lambda: double.SYNTHETIC_CLASSIC_TOKEN,
            clock=double.fixed_clock,
            opener=opener,
        )
        assert len(opener.requests) == 1
        assert response.status == reply.status


def test_classify_response_names_each_failure_cause_distinctly() -> None:
    def response(status: int | None, headers: tuple[tuple[str, str], ...] = (), error=None):
        return transport.TransportResponse(
            url="https://api.github.com/x",
            status=status,
            headers=headers,
            body=b"",
            error=error,
            retrieved_at_utc=double.FIXED_RETRIEVED_AT_UTC,
        )

    strings = [
        transport.classify_response(response(None, error="URLError: ConnectionRefusedError")),
        transport.classify_response(response(301)),
        transport.classify_response(response(302)),
        transport.classify_response(response(303)),
        transport.classify_response(response(307)),
        transport.classify_response(response(308)),
        transport.classify_response(response(401)),
        transport.classify_response(response(403, headers=(("X-RateLimit-Remaining", "0"),))),
        transport.classify_response(response(403)),
        transport.classify_response(response(404)),
        transport.classify_response(response(422)),
        transport.classify_response(response(429)),
        transport.classify_response(response(418)),
    ]
    assert transport.classify_response(response(200)) is None
    assert None not in strings
    assert len(strings) == len(set(strings))


def test_an_http_error_is_converted_from_status_and_headers_only() -> None:
    token = double.SYNTHETIC_FINE_GRAINED_TOKEN

    class _DuckHTTPError:
        def __init__(self) -> None:
            self.code = 403
            self.headers = {
                "Authorization": f"Bearer {token}",
                "Set-Cookie": "session=evil",
                "X-RateLimit-Remaining": "0",
            }

        def read(self) -> bytes:
            return b'{"message": "forbidden"}'

        def __str__(self) -> str:  # pragma: no cover -- never called by production code
            return f"HTTPError 403: Bearer {token}"

        def __repr__(self) -> str:  # pragma: no cover -- never called by production code
            return f"<DuckHTTPError token={token}>"

    reply = transport._reply_from_http_error(_DuckHTTPError())
    assert reply.status == 403
    assert reply.headers == (("X-RateLimit-Remaining", "0"),)
    assert reply.body == b'{"message": "forbidden"}'
    assert reply.error is None
    assert token not in repr(reply)
    assert "Bearer" not in repr(reply)


def _function_def(tree: ast.AST, name: str) -> ast.FunctionDef:
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return node
    raise AssertionError(f"function {name!r} not found")


def _opener_open_calls(node: ast.AST) -> list[ast.Call]:
    calls: list[ast.Call] = []
    for child in ast.walk(node):
        if (
            isinstance(child, ast.Call)
            and isinstance(child.func, ast.Attribute)
            and child.func.attr == "open"
            and isinstance(child.func.value, ast.Name)
            and child.func.value.id == "_OPENER"
        ):
            calls.append(child)
    return calls


def _request_construction_calls(node: ast.AST) -> list[ast.Call]:
    calls: list[ast.Call] = []
    for child in ast.walk(node):
        if not (isinstance(child, ast.Call) and isinstance(child.func, ast.Attribute)):
            continue
        if child.func.attr != "Request":
            continue
        value = child.func.value
        if (
            isinstance(value, ast.Attribute)
            and value.attr == "request"
            and isinstance(value.value, ast.Name)
            and value.value.id == "urllib"
        ):
            calls.append(child)
    return calls


def _dotted_name(node: ast.AST) -> str:
    parts: list[str] = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
    return ".".join(reversed(parts))


def _try_handler_order(node: ast.AST) -> list[str]:
    for child in ast.walk(node):
        if isinstance(child, ast.Try):
            return [_dotted_name(handler.type) for handler in child.handlers if handler.type]
    raise AssertionError("no try block found")


def test_the_urllib_call_site_is_single_and_catches_http_error_before_url_error() -> None:
    source = MODULE_PATH.read_text(encoding="utf-8")
    tree = ast.parse(source)

    urllib_open_func = _function_def(tree, "_urllib_open")
    assert len(_opener_open_calls(urllib_open_func)) == 1
    assert len(_opener_open_calls(tree)) == 1  # single call site in the whole module

    github_get_func = _function_def(tree, "github_get")
    assert len(_request_construction_calls(github_get_func)) == 1
    assert len(_request_construction_calls(tree)) == 1

    expected_handler_order = ["urllib.error.HTTPError", "urllib.error.URLError"]
    assert _try_handler_order(urllib_open_func) == expected_handler_order

    for child in ast.walk(urllib_open_func):
        is_str_or_repr_call = (
            isinstance(child, ast.Call)
            and isinstance(child.func, ast.Name)
            and child.func.id in ("str", "repr")
            and child.args
        )
        if is_str_or_repr_call:
            first = child.args[0]  # type: ignore[attr-defined]
            assert not (isinstance(first, ast.Name) and first.id == "exc")
        if isinstance(child, ast.JoinedStr):
            for value in child.values:
                if isinstance(value, ast.FormattedValue):
                    assert not (isinstance(value.value, ast.Name) and value.value.id == "exc")

    # Positive control: a planted source with the handlers reversed is reported.
    planted_source = (
        "def _urllib_open(request):\n"
        "    try:\n"
        "        with _OPENER.open(request) as response:\n"
        "            pass\n"
        "    except urllib.error.URLError as exc:\n"
        "        return None\n"
        "    except urllib.error.HTTPError as exc:\n"
        "        return None\n"
    )
    planted_tree = ast.parse(planted_source)
    planted_func = _function_def(planted_tree, "_urllib_open")
    assert _try_handler_order(planted_func) != ["urllib.error.HTTPError", "urllib.error.URLError"]


def test_read_commit_is_total_over_a_malformed_commit_or_tree_block() -> None:
    """WR-02 (Phase 30 review): a `commit` or `commit.tree` that is not an object is classified
    `MalformedBody: commit tree sha`, never raised as an `AttributeError`."""
    url = transport.commit_url(commit_sha=double.COMMIT_SHA)
    for label, commit_block in (
        ("tree is a string", {"tree": "x"}),
        ("tree is a list", {"tree": ["x"]}),
        ("tree is a number", {"tree": 7}),
        ("commit is a string", "x"),
        ("commit is a list", [{"tree": {"sha": double.TREE_SHA}}]),
        ("commit is null", None),
    ):
        body = double.body_bytes({"sha": double.COMMIT_SHA, "commit": commit_block})
        fetch = double.RecordedFetch(overrides={url: transport.RawReply(200, (), body, None)})
        read = transport.read_commit(fetch, commit_sha=double.COMMIT_SHA)
        assert read.read_error == "MalformedBody: commit tree sha", label
        assert read.value is None, label
    recorded = transport.read_commit(double.RecordedFetch(), commit_sha=double.COMMIT_SHA)
    assert recorded.read_error is None
    assert recorded.value["commit"]["tree"]["sha"] == double.TREE_SHA  # type: ignore[index]


class _IncompleteRead(Exception):
    """Stands in for `http.client.IncompleteRead` (an `HTTPException`, not an `OSError`) -- this
    file imports no `http` name (D30-07)."""


class _RaisingOpener:
    """An `_OPENER` stand-in whose `open` raises, or returns a response whose `read` raises."""

    def __init__(self, exc: BaseException, *, on_read: bool = False) -> None:
        self._exc = exc
        self._on_read = on_read

    def open(self, request: object, timeout: object = None) -> object:
        if not self._on_read:
            raise self._exc
        return _RaisingResponse(self._exc)


class _RaisingResponse:
    def __init__(self, exc: BaseException) -> None:
        self._exc = exc

    def __enter__(self) -> object:
        return self

    def __exit__(self, *exc_info: object) -> None:
        return None

    def read(self) -> bytes:
        raise self._exc


def test_a_response_side_exception_is_a_classified_transport_failure_never_a_raise(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """WR-01 (Phase 30 review): errors CPython lets escape `urllib` unwrapped -- from
    `getresponse()` (`TimeoutError`, `RemoteDisconnected`, a `ConnectionResetError`) or from
    `read()` (`IncompleteRead`, `TimeoutError`) -- are classified by type name, never raised, never
    carrying the exception's message, and never retried."""
    url = transport.repository_url()
    token = double.SYNTHETIC_FINE_GRAINED_TOKEN
    cases = (
        (TimeoutError(f"timed out {token}"), False, "TimeoutError"),
        (ConnectionResetError("remote end closed"), False, "ConnectionResetError"),
        (_IncompleteRead("partial"), True, "_IncompleteRead"),
        (TimeoutError("read timed out"), True, "TimeoutError"),
    )
    for exc, on_read, type_name in cases:
        monkeypatch.setattr(transport, "_OPENER", _RaisingOpener(exc, on_read=on_read))
        response = transport.github_get(
            url, token_provider=lambda: token, clock=double.fixed_clock
        )
        assert response.status is None, type_name
        assert response.body == b"", type_name
        assert response.error == f"ResponseFailure: {type_name}", type_name
        assert transport.classify_response(response) == (
            f"TransportFailure: ResponseFailure: {type_name}"
        )
        assert token not in repr(response)

    calls: list[object] = []

    def _raising_opener(request: object) -> transport.RawReply:
        calls.append(request)
        raise TimeoutError("injected opener")

    read = transport.read_repository(
        transport.make_fetch(
            token_provider=lambda: token, clock=double.fixed_clock, opener=_raising_opener
        )
    )
    assert read.read_error == "TransportFailure: ResponseFailure: TimeoutError"
    assert len(calls) == 1


def _opener_proxy_handler_args(tree: ast.AST) -> list[ast.AST] | None:
    """The argument list of the `ProxyHandler(...)` call passed to the module-level
    `_OPENER = urllib.request.build_opener(...)`, or `None` when there is no such call."""
    for node in ast.walk(tree):
        if not (isinstance(node, ast.AnnAssign | ast.Assign)):
            continue
        targets = [node.target] if isinstance(node, ast.AnnAssign) else node.targets
        if not any(isinstance(target, ast.Name) and target.id == "_OPENER" for target in targets):
            continue
        call = node.value
        if not (isinstance(call, ast.Call) and _dotted_name(call.func).endswith("build_opener")):
            return None
        for arg in call.args:
            is_proxy_handler = (
                isinstance(arg, ast.Call)
                and _dotted_name(arg.func) == "urllib.request.ProxyHandler"
            )
            if is_proxy_handler:
                return list(arg.args) + [keyword.value for keyword in arg.keywords]
    return None


def _proxy_handler_is_explicitly_empty(source: str) -> bool:
    args = _opener_proxy_handler_args(ast.parse(source))
    return (
        args is not None
        and len(args) == 1
        and isinstance(args[0], ast.Dict)
        and not args[0].keys
    )


def test_the_opener_never_uses_an_ambient_proxy() -> None:
    """WR-07 (Phase 30 review): `_OPENER` is built with an explicit `ProxyHandler({})`, which
    stops `build_opener` installing the default `ProxyHandler` (that one reads HTTPS_PROXY,
    https_proxy, NO_PROXY and, on Windows, the Internet Settings registry). An empty handler
    registers no `<scheme>_open` hook, so the built opener carries no proxy handler at all.
    Handler classes are read by name, so this file imports no `urllib` (D30-07). Positive
    controls: the default construction and a non-empty mapping are both reported."""
    assert _proxy_handler_is_explicitly_empty(MODULE_PATH.read_text(encoding="utf-8"))
    assert not any(
        type(handler).__name__ == "ProxyHandler" for handler in transport._OPENER.handlers
    )
    assert not any(hasattr(handler, "https_proxy_open") for handler in transport._OPENER.handlers)

    for planted in (
        "_OPENER = urllib.request.build_opener(_NoRedirectHandler)\n",
        (
            "_OPENER = urllib.request.build_opener(\n"
            "    urllib.request.ProxyHandler(), _NoRedirectHandler\n"
            ")\n"
        ),
        (
            "_OPENER = urllib.request.build_opener(\n"
            "    urllib.request.ProxyHandler({'https': 'http://proxy.invalid'}),\n"
            "    _NoRedirectHandler,\n"
            ")\n"
        ),
    ):
        assert not _proxy_handler_is_explicitly_empty(planted), planted


_PLANTED_PROXY_URL: Final[str] = "http://proxy.invalid:3128"


_DYNAMIC_NAMESPACE_CALLS: Final[frozenset[str]] = frozenset(
    {"globals", "vars", "locals", "setattr", "delattr"}
)


def _is_plain_opener_assignment(statement: ast.stmt) -> bool:
    """`_OPENER = ...` or `_OPENER: ... = ...` with one bare-name target and a value: the only
    shape in which the module may bind `_OPENER`, and only as a module-level statement."""
    if isinstance(statement, ast.Assign):
        return (
            len(statement.targets) == 1
            and isinstance(statement.targets[0], ast.Name)
            and statement.targets[0].id == "_OPENER"
        )
    if isinstance(statement, ast.AnnAssign):
        return (
            isinstance(statement.target, ast.Name)
            and statement.target.id == "_OPENER"
            and statement.value is not None
        )
    return False


def _opener_hazard(node: ast.AST) -> str | None:
    """Why `node` could bind, rebind, delete or extend `_OPENER` (P30R3-WR-05, P30R4-WR-02), or
    `None`. A bare-name `_OPENER` store is reported here too; the caller exempts the target of the
    one plain module-level assignment. The shapes reported are exactly those listed here: tuple,
    list and starred targets, walrus, augmented assignment, `for`/`with`/comprehension targets,
    `except ... as`, `del`, `global`/`nonlocal`, an import or `def`/`class` named `_OPENER`, a
    `match` capture, an attribute store named `_OPENER`, the literal `"_OPENER"` (as
    `globals()[...]`, `vars()[...]`, `setattr(module, ...)` or `__dict__[...]` would need),
    `_OPENER=` as a keyword, any call to `globals`/`vars`/`locals`/`setattr`/`delattr`, any
    `__dict__` access and any `add_handler`. Other shapes are not reported: P30R5-WR-01 found five
    (`exec` of a string, an attribute store on `_OPENER` such as `.open`, an in-place update of a
    dispatch table, a mutation in a class body or `def` default, and `globals` reached through
    `__builtins__`). The shape-independent backstop is
    `test_the_executed_module_source_yields_an_unproxied_opener_whatever_its_shape`."""
    line = getattr(node, "lineno", "?")
    if isinstance(node, ast.Name) and node.id == "_OPENER":
        if isinstance(node.ctx, ast.Store | ast.Del):
            return f"_OPENER bound or deleted at line {line}"
        return None
    if isinstance(node, ast.Attribute):
        if node.attr == "_OPENER" and isinstance(node.ctx, ast.Store | ast.Del):
            return f"attribute _OPENER bound at line {line}"
        if node.attr == "__dict__":
            return f"__dict__ access at line {line}"
        return None
    if isinstance(node, ast.Global | ast.Nonlocal) and "_OPENER" in node.names:
        return f"global/nonlocal _OPENER at line {line}"
    if isinstance(node, ast.ExceptHandler) and node.name == "_OPENER":
        return f"except ... as _OPENER at line {line}"
    if isinstance(node, ast.alias) and "_OPENER" in (node.name, node.asname):
        return f"import binding _OPENER at line {line}"
    if (
        isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef)
        and node.name == "_OPENER"
    ):
        return f"def/class _OPENER at line {line}"
    if isinstance(node, ast.MatchAs | ast.MatchStar) and node.name == "_OPENER":
        return f"match capture _OPENER at line {line}"
    if isinstance(node, ast.Constant) and node.value == "_OPENER":
        return f'string "_OPENER" at line {line}'
    if isinstance(node, ast.keyword) and node.arg == "_OPENER":
        return f"keyword _OPENER= at line {line}"
    if isinstance(node, ast.Call):
        if isinstance(node.func, ast.Name) and node.func.id in _DYNAMIC_NAMESPACE_CALLS:
            return f"{node.func.id}() call at line {line}"
        if isinstance(node.func, ast.Attribute) and node.func.attr == "add_handler":
            return f"add_handler call at line {line}"
    return None


def _plain_opener_target_ids(tree: ast.Module) -> set[int]:
    targets: set[int] = set()
    for statement in tree.body:
        if _is_plain_opener_assignment(statement):
            target = (
                statement.targets[0] if isinstance(statement, ast.Assign) else statement.target
            )
            targets.add(id(target))
    return targets


def _opener_rebinding_problems(source: str) -> list[str]:
    """P30R3-WR-05 and P30R4-WR-02: the listed ways the module's source could re-open WR-07 after
    its one explicit `_OPENER = build_opener(ProxyHandler({}), ...)`. The module must bind
    `_OPENER` exactly once, by one plain module-level assignment, and nothing `_opener_hazard`
    names may appear anywhere in it. This covers only the shapes `_opener_hazard` lists, not every
    way; P30R5-WR-01's five shapes pass it. The behavioural backstop is
    `test_the_executed_module_source_yields_an_unproxied_opener_whatever_its_shape`."""
    tree = ast.parse(source)
    plain_targets = _plain_opener_target_ids(tree)
    problems: list[str] = []
    for node in ast.walk(tree):
        if id(node) in plain_targets:
            continue
        hazard = _opener_hazard(node)
        if hazard is not None:
            problems.append(hazard)
    if len(plain_targets) != 1:
        problems.append(
            f"_OPENER has {len(plain_targets)} plain module-level assignments, not one"
        )
    return problems


def _is_opener_statement(statement: ast.stmt) -> bool:
    """A module-level statement the runtime half re-runs, selected consistently with
    `_opener_rebinding_problems`: the plain `_OPENER` assignment, any statement containing
    something `_opener_hazard` names, and any other non-definition statement that mentions
    `_OPENER` at all (for example `_OPENER.handlers.append(...)`). A `def` or `class` that
    contains no listed hazard is not selected, even though defining it can change the opener: a
    class body and a `def`'s defaults and decorators run at definition (P30R5-WR-01, X4). Nor is a
    statement whose effect is hidden in a string (`exec("...")`) or reached through
    `__builtins__`. Those shapes are left to the behavioural backstop,
    `test_the_executed_module_source_yields_an_unproxied_opener_whatever_its_shape`, which runs
    every statement of the source."""
    if _is_plain_opener_assignment(statement):
        return True
    plain_targets = _plain_opener_target_ids(ast.Module(body=[statement], type_ignores=[]))
    nodes = list(ast.walk(statement))
    if any(id(node) not in plain_targets and _opener_hazard(node) for node in nodes):
        return True
    if isinstance(statement, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
        return False
    return any(isinstance(node, ast.Name) and node.id == "_OPENER" for node in nodes)


def _opener_built_under_a_proxy(source: str, monkeypatch: pytest.MonkeyPatch) -> object:
    """The `_OPENER` that `source`'s own module-level `_OPENER` statements build, in order, when a
    proxy IS configured (P30R3-WR-05). The statements run in a copy of the loaded module's own
    namespace, so this file imports no `urllib` name (D30-07). The copy is shallow: until a
    selected statement rebinds `_OPENER` in it, `namespace["_OPENER"]` is the very object
    `transport._OPENER` names. So `transport._OPENER` is left untouched only while the first
    selected statement binds `_OPENER` before anything mutates it -- true of the module's own
    source, whose first selected statement is its one plain assignment, and of every planted
    suffix here, since each runs after it (P30R4-IN-04). A source whose first selected statement
    mutates the opener in place, or a plant that reaches the real module through
    `sys.modules`, would mutate the real opener for the rest of the session."""
    monkeypatch.setenv("https_proxy", _PLANTED_PROXY_URL)
    monkeypatch.setenv("HTTPS_PROXY", _PLANTED_PROXY_URL)
    statements = [
        statement for statement in ast.parse(source).body if _is_opener_statement(statement)
    ]
    assert statements, "no module-level _OPENER statement found"
    namespace = dict(vars(transport))
    namespace["__annotations__"] = {}
    exec(  # noqa: S102 -- the module's own `_OPENER` statements, re-run under a planted proxy
        compile(ast.Module(body=statements, type_ignores=[]), str(MODULE_PATH), "exec"),
        namespace,
    )
    return namespace["_OPENER"]


def _carries_a_proxy_handler(opener: object) -> bool:
    handlers = getattr(opener, "handlers", ())
    return any(
        type(handler).__name__ == "ProxyHandler" or hasattr(handler, "https_proxy_open")
        for handler in handlers
    )


def test_the_opener_is_bound_once_and_never_extended() -> None:
    """P30R3-WR-05 (Phase 30 review, round 3; mutants W7b and W7c): WR-07's AST check stops at
    the first `_OPENER` binding, so a second binding or an `add_handler(ProxyHandler())` passed
    it. The module binds `_OPENER` exactly once and calls no `add_handler`. Planted controls:
    both surviving mutant shapes, and a `global _OPENER` rebinding, are each reported."""
    source = MODULE_PATH.read_text(encoding="utf-8")
    assert _opener_rebinding_problems(source) == []

    planted_suffixes = (
        "_OPENER = urllib.request.build_opener(_NoRedirectHandler)\n",
        "_OPENER.add_handler(urllib.request.ProxyHandler())\n",
        "def _rebuild():\n    global _OPENER\n    _OPENER = None\n",
    )
    for planted in planted_suffixes:
        assert _opener_rebinding_problems(source + planted) != [], planted

    # P30R4-WR-02 (Phase 30 review, round 4; mutants W7d, W7e, W7g and probe W7h): each rebinding
    # shape listed below is reported too, and every planted statement is one the runtime half's
    # selector re-runs, so the two halves agree on what an `_OPENER` statement is.
    rebinding_suffixes = (
        "_OPENER, _unused = urllib.request.build_opener(_NoRedirectHandler), None\n",
        "[_OPENER, _unused] = [urllib.request.build_opener(_NoRedirectHandler), None]\n",
        "_unused, *_OPENER = (None, urllib.request.build_opener(_NoRedirectHandler))\n",
        "(_OPENER := urllib.request.build_opener(_NoRedirectHandler))\n",
        "_OPENER += ()\n",
        "_OPENER: Final = urllib.request.build_opener(_NoRedirectHandler)\n",
        "globals()['_OPENER'] = urllib.request.build_opener(_NoRedirectHandler)\n",
        "globals()['_OPEN' + 'ER'] = urllib.request.build_opener(_NoRedirectHandler)\n",
        "vars()['_OPENER'] = urllib.request.build_opener(_NoRedirectHandler)\n",
        "setattr(sys.modules[__name__], '_OPENER', urllib.request.build_opener())\n",
        "setattr(sys.modules[__name__], '_OPEN' + 'ER', urllib.request.build_opener())\n",
        "sys.modules[__name__]._OPENER = urllib.request.build_opener(_NoRedirectHandler)\n",
        "sys.modules[__name__].__dict__.update(_OPENER=urllib.request.build_opener())\n",
        "for _OPENER in (urllib.request.build_opener(_NoRedirectHandler),):\n    pass\n",
        "with contextlib.nullcontext(urllib.request.build_opener()) as _OPENER:\n    pass\n",
        "try:\n    pass\nexcept Exception as _OPENER:\n    pass\n",
        "_unused = [_OPENER for _OPENER in (urllib.request.build_opener(),)]\n",
        "def _rebuild():\n    nonlocal _OPENER\n",
        "from urllib.request import build_opener as _OPENER\n",
        "del _OPENER\n",
    )
    for planted in rebinding_suffixes:
        assert _opener_rebinding_problems(source + planted) != [], planted
        for statement in ast.parse(planted).body:
            assert _is_opener_statement(statement), planted


def test_the_opener_carries_no_proxy_handler_even_with_a_proxy_configured(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """P30R3-WR-05: WR-07's runtime half inspected the opener built at import, which on a host
    with no proxy configured is identical whether or not a default `ProxyHandler` was installed.
    Here a proxy is always configured (`https_proxy`/`HTTPS_PROXY` set by `monkeypatch`) and the
    module's own `_OPENER` statements are re-run under it, so the check fires on every host.
    Positive controls: the two surviving mutant shapes (W7b, W7c), re-run the same way, do carry
    a proxy handler."""
    source = MODULE_PATH.read_text(encoding="utf-8")
    assert not _carries_a_proxy_handler(_opener_built_under_a_proxy(source, monkeypatch))

    for planted in (
        "_OPENER = urllib.request.build_opener(_NoRedirectHandler)\n",
        "_OPENER.add_handler(urllib.request.ProxyHandler())\n",
    ):
        opener = _opener_built_under_a_proxy(source + planted, monkeypatch)
        assert _carries_a_proxy_handler(opener), planted

    # P30R4-WR-02: the rebinding shapes the old selector skipped (W7d, W7e, W7g, W7h) are
    # re-run too, and each leaves a proxied opener.
    for planted in (
        "_OPENER, _unused = urllib.request.build_opener(_NoRedirectHandler), None\n",
        "(_OPENER := urllib.request.build_opener(_NoRedirectHandler))\n",
        "globals()['_OPENER'] = urllib.request.build_opener(_NoRedirectHandler)\n",
        "vars()['_OPENER'] = urllib.request.build_opener(_NoRedirectHandler)\n",
        "for _OPENER in (urllib.request.build_opener(_NoRedirectHandler),):\n    pass\n",
    ):
        opener = _opener_built_under_a_proxy(source + planted, monkeypatch)
        assert _carries_a_proxy_handler(opener), planted


# P30R5-WR-01: the source the behavioural backstop below executes. A plain module-level name, not
# `Final`, so a mutation run can point it at a scratch copy of the transport source. The tracked
# test never reassigns it, so it always executes the tracked module.
_BEHAVIOURAL_SOURCE_PATH: Path = MODULE_PATH

_ISOLATED_MODULE_NAME: Final[str] = "hayes_verify._demo1b_github_transport_isolated_copy"
_ISOLATED_REFERENCE_NAME: Final[str] = "hayes_verify._demo1b_github_transport_isolated_reference"
_PROXY_ENV_NAMES: Final[tuple[str, ...]] = (
    "https_proxy",
    "HTTPS_PROXY",
    "http_proxy",
    "HTTP_PROXY",
)
_SCALAR_LEAF_TYPES: Final[tuple[type, ...]] = (str, bytes, int, float, bool, type(None))

# P30R5-WR-01's five shapes (X1-X5), each of which passed every AST and selector check above.
_BEHAVIOURAL_CONTROL_SUFFIXES: Final[tuple[str, ...]] = (
    'exec("_OPENER = urllib.request.build_opener(_NoRedirectHandler)")\n',
    "_OPENER.open = urllib.request.build_opener(_NoRedirectHandler).open\n",
    "_OPENER.handle_open.update(urllib.request.build_opener(_NoRedirectHandler).handle_open)\n",
    (
        "class _Installer:\n"
        "    _OPENER.handle_open.update(\n"
        "        urllib.request.build_opener(_NoRedirectHandler).handle_open\n"
        "    )\n"
    ),
    (
        "__builtins__['globals']()['_OP' + 'ENER'] = (\n"
        "    urllib.request.build_opener(_NoRedirectHandler)\n"
        ")\n"
    ),
)


def _isolated_namespace(name: str, monkeypatch: pytest.MonkeyPatch) -> dict[str, object]:
    """A fresh module's own namespace, never the real module's globals. The module type is read
    from the loaded transport module itself, so this file names no `importlib` or `types`
    (D30-07). The fresh module is registered in `sys.modules` under `name` for this test only, so
    a `sys.modules[__name__]` in the executed source reaches the copy, not the real module."""
    module = type(transport)(name)
    monkeypatch.setitem(sys.modules, name, module)
    return vars(module)


def _executed_module_opener(source: str, path: Path, monkeypatch: pytest.MonkeyPatch) -> object:
    """The `_OPENER` left behind when the whole of `source` runs as a fresh module. Every
    statement runs, whatever its shape, so the result does not depend on any AST selector."""
    namespace = _isolated_namespace(_ISOLATED_MODULE_NAME, monkeypatch)
    exec(compile(source, str(path), "exec"), namespace)  # noqa: S102 -- DI-30-R4-01
    return namespace["_OPENER"]


def _reference_opener(source: str, path: Path, monkeypatch: pytest.MonkeyPatch) -> object:
    """The opener the module's one plain `_OPENER` assignment builds: the statements before it run
    as a fresh module, then its value expression is evaluated there. Nothing after the assignment
    runs, so no later statement can shape the reference."""
    tree = ast.parse(source)
    indices = [
        index for index, statement in enumerate(tree.body) if _is_plain_opener_assignment(statement)
    ]
    assert len(indices) == 1, f"{len(indices)} plain module-level _OPENER assignments, not one"
    assignment = tree.body[indices[0]]
    assert isinstance(assignment, ast.Assign | ast.AnnAssign) and assignment.value is not None
    namespace = _isolated_namespace(_ISOLATED_REFERENCE_NAME, monkeypatch)
    prefix = ast.Module(body=tree.body[: indices[0]], type_ignores=[])
    exec(compile(prefix, str(path), "exec"), namespace)  # noqa: S102 -- DI-30-R4-01
    expression = ast.Expression(body=assignment.value)
    return eval(compile(expression, str(path), "eval"), namespace)


def _leaves(value: object) -> list[object]:
    if isinstance(value, dict):
        return [leaf for item in value.values() for leaf in _leaves(item)]
    if isinstance(value, list | tuple):
        return [leaf for item in value for leaf in _leaves(item)]
    return [value]


def _shape(value: object) -> object:
    """A comparable picture of an opener table: containers kept, keys by `repr`, each handler by
    its class's qualified name (two fresh modules define two distinct `_NoRedirectHandler`s)."""
    if isinstance(value, dict):
        return tuple(sorted((repr(key), _shape(item)) for key, item in value.items()))
    if isinstance(value, list | tuple):
        return (type(value).__name__, tuple(_shape(item) for item in value))
    if isinstance(value, _SCALAR_LEAF_TYPES):
        return value
    return ("object", type(value).__qualname__)


def _is_proxy_related(handler: object) -> bool:
    if any("proxy" in cls.__name__.lower() for cls in type(handler).__mro__):
        return True
    if getattr(handler, "proxies", None):
        return True
    return any("proxy" in name.lower() for name in dir(handler))


def _opener_problems(opener: object, reference: object) -> list[str]:
    """Why `opener` is not exactly the unproxied opener `reference` is, or `[]`. Inspects the
    object, not the source that built it: its class, its instance attributes, every handler in
    every table it dispatches through, and the shape of those tables."""
    problems: list[str] = []
    if type(opener) is not type(reference):
        problems.append(f"opener class {type(opener).__qualname__} is not the reference's")
    if set(vars(opener)) != set(vars(reference)):
        problems.append(f"instance attributes {sorted(vars(opener))} differ from the reference's")
    handlers = list(vars(opener).get("handlers", ()))
    for name, value in vars(opener).items():
        for leaf in _leaves(value):
            if isinstance(leaf, _SCALAR_LEAF_TYPES):
                continue
            if _is_proxy_related(leaf):
                problems.append(f"proxy-related {type(leaf).__qualname__} in {name}")
            if not any(leaf is handler for handler in handlers):
                problems.append(f"{type(leaf).__qualname__} in {name} is not an own handler")
    if _shape(vars(opener)) != _shape(vars(reference)):
        problems.append("handler tables differ from the intended construction's")
    return problems


def test_the_executed_module_source_yields_an_unproxied_opener_whatever_its_shape(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """P30R5-WR-01 (Phase 30 review, round 5; mutants X1-X5): the AST gate and the runtime
    selector above each recognise listed shapes only, and five more re-proxied the opener past
    both. This is the shape-independent backstop. With a proxy configured, the transport's entire
    source runs as a fresh, isolated module, and the `_OPENER` it leaves is inspected as an
    object. It must carry no proxy-related handler in any table, no handler foreign to its own
    `handlers`, no instance attribute a freshly built opener lacks (so no `open` override), and
    exactly the handler tables the module's one plain assignment builds. The real module's
    `_OPENER`, built at import, must pass the same checks. Positive controls: X1-X5, appended to
    the source and executed the same way, are each reported."""
    for name in _PROXY_ENV_NAMES:
        monkeypatch.setenv(name, _PLANTED_PROXY_URL)
    path = _BEHAVIOURAL_SOURCE_PATH
    source = path.read_text(encoding="utf-8")
    reference = _reference_opener(source, path, monkeypatch)
    assert _opener_problems(reference, reference) == []
    assert _opener_problems(_executed_module_opener(source, path, monkeypatch), reference) == []

    tracked_source = MODULE_PATH.read_text(encoding="utf-8")
    tracked_reference = _reference_opener(tracked_source, MODULE_PATH, monkeypatch)
    assert _opener_problems(transport._OPENER, tracked_reference) == []

    for planted in _BEHAVIOURAL_CONTROL_SUFFIXES:
        opener = _executed_module_opener(tracked_source + planted, MODULE_PATH, monkeypatch)
        assert _opener_problems(opener, tracked_reference) != [], planted


def test_redirects_are_never_followed() -> None:
    handler = transport._NoRedirectHandler()
    result = handler.redirect_request(None, None, 301, "", {}, "https://example.invalid/")
    assert result is None
    assert any(isinstance(h, transport._NoRedirectHandler) for h in transport._OPENER.handlers)


_FORBIDDEN_TLS_NAMES: Final[frozenset[str]] = frozenset(
    {"_create_unverified_context", "CERT_NONE", "check_hostname", "verify_mode", "context"}
)


def _names_and_attrs(tree: ast.AST) -> set[str]:
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            found.add(node.id)
        elif isinstance(node, ast.Attribute):
            found.add(node.attr)
    return found


def test_tls_verification_is_never_disabled() -> None:
    tree = ast.parse(MODULE_PATH.read_text(encoding="utf-8"))
    assert _names_and_attrs(tree) & _FORBIDDEN_TLS_NAMES == set()

    planted = ast.parse("context = ssl._create_unverified_context()\n")
    assert _names_and_attrs(planted) & _FORBIDDEN_TLS_NAMES


# Phase 30 security audit (T-30-03, T-30-07, T-30-09): the checks below hold the built opener and
# the module's `urllib` surface to ABSOLUTE expectations. None of them builds a reference from the
# module's own `_OPENER` assignment -- the audit's redirect and TLS plants sit inside that very
# assignment, which is why the P30R5-WR-01 backstop above cannot see them. The stdlib classes are
# reached through the transport module's own namespace, never an import (D30-07).
_STDLIB_REQUEST: Final = transport.urllib.request
_STDLIB_ERROR: Final = transport.urllib.error
_REDIRECT_STATUSES: Final[tuple[int, ...]] = (301, 302, 303, 307, 308)
_FOREIGN_REDIRECT_TARGET: Final[str] = "https://evil.example.invalid/steal"


def _openers_under_test(monkeypatch: pytest.MonkeyPatch) -> list[tuple[str, object]]:
    """The real module's `_OPENER`, built at import, and the `_OPENER` left when the whole source
    at `_BEHAVIOURAL_SOURCE_PATH` runs as a fresh isolated module (the tracked module, unless a
    mutation run points that name at a scratch copy)."""
    path = _BEHAVIOURAL_SOURCE_PATH
    executed = _executed_module_opener(path.read_text(encoding="utf-8"), path, monkeypatch)
    return [("transport._OPENER", transport._OPENER), (f"executed {path.name}", executed)]


def _redirect_problems(opener: object) -> list[str]:
    """Why `opener` could follow a redirect, or `[]`. Absolute: no redirect-following handler but
    a `_NoRedirectHandler` in `handlers`, and every 3xx `http_error_*` table entry is served by
    exactly one handler, a `_NoRedirectHandler` whose `redirect_request` returns `None`."""
    problems: list[str] = []
    for handler in getattr(opener, "handlers", ()):
        name = type(handler).__qualname__
        follows = isinstance(handler, _STDLIB_REQUEST.HTTPRedirectHandler)
        if follows and name != "_NoRedirectHandler":
            problems.append(f"redirect-following handler {name} in handlers")
    table = getattr(opener, "handle_error", {})
    if "http" not in table:
        problems.append("no http error table")
    for protocol, by_code in table.items():
        for code in _REDIRECT_STATUSES:
            served = list(by_code.get(code, ()))
            names = [type(handler).__qualname__ for handler in served]
            expected = ["_NoRedirectHandler"] if protocol == "http" else []
            if names != expected:
                problems.append(f"{protocol} {code} served by {names}, not {expected}")
            for handler in served:
                if type(handler).__qualname__ != "_NoRedirectHandler":
                    continue  # already reported above; never called with a stand-in request
                target = _FOREIGN_REDIRECT_TARGET
                if handler.redirect_request(None, None, code, "", {}, target) is not None:
                    problems.append(f"_NoRedirectHandler builds a {code} redirect")
    return problems


class _EmptyRedirectBody:
    """The `fp` a redirect handler reads and closes before following; it carries no bytes."""

    def read(self, *args: object) -> bytes:
        return b""

    def close(self) -> None:
        return None


def _drive_a_redirect(opener: object, request: object, code: int) -> tuple[object, list[object]]:
    """Hand `opener` a `code` response pointing at a foreign host, through its own
    `error("https", ...)` dispatch -- the path `HTTPErrorProcessor` takes for every non-2xx
    reply. `open` is shadowed on the instance for the duration only, so a handler that follows
    the redirect records the follow-up `(url, Authorization)` here and nothing is ever sent. The
    shadow is removed before returning, so the opener's own attributes are left exactly as found.
    Returns `(outcome, follow_ups)`; `outcome` is the raised `HTTPError` or the returned value."""
    follow_ups: list[object] = []

    def _record_instead_of_opening(
        new_request: object, data: object = None, timeout: object = None
    ) -> str:
        url = new_request.full_url  # type: ignore[attr-defined]
        authorization = new_request.get_header("Authorization")  # type: ignore[attr-defined]
        follow_ups.append((url, authorization))
        return "FOLLOWED"

    own = vars(opener)
    assert "open" not in own, "the opener already shadows open"
    own["open"] = _record_instead_of_opening
    try:
        headers = {"location": _FOREIGN_REDIRECT_TARGET}
        try:
            outcome = opener.error(  # type: ignore[attr-defined]
                "https", request, _EmptyRedirectBody(), code, "Moved", headers
            )
        except _STDLIB_ERROR.HTTPError as exc:
            outcome = exc
    finally:
        del own["open"]
    assert "open" not in vars(opener)
    return outcome, follow_ups


def _a_built_transport_request() -> object:
    """The exact request `github_get` builds for the ruled repository URL, carrying the synthetic
    Bearer token -- captured by a stub opener, never sent."""
    captured: list[object] = []

    def _capture(request: object) -> transport.RawReply:
        captured.append(request)
        return transport.RawReply(status=200, headers=(), body=b"{}", error=None)

    transport.github_get(
        transport.repository_url(),
        token_provider=lambda: double.SYNTHETIC_CLASSIC_TOKEN,
        clock=double.fixed_clock,
        opener=_capture,
    )
    assert len(captured) == 1
    request = captured[0]
    request.timeout = transport.REQUEST_TIMEOUT_SECONDS  # type: ignore[attr-defined]
    authorization = request.get_header("Authorization")  # type: ignore[attr-defined]
    assert authorization == f"Bearer {double.SYNTHETIC_CLASSIC_TOKEN}"
    return request


def test_the_built_opener_cannot_follow_a_redirect(monkeypatch: pytest.MonkeyPatch) -> None:
    """T-30-03 (Phase 30 security audit): `test_redirects_are_never_followed` only checks that
    `_NoRedirectHandler` is installed; a stdlib `HTTPRedirectHandler` added beside it followed a
    301 to a foreign host with the Bearer token. Here the built opener -- the real module's, and
    the one the executed source leaves -- is inspected as an object: no handler but a
    `_NoRedirectHandler` may serve `http_error_301/302/303/307/308`, and a 301/302/303/307/308
    driven through the opener's own error dispatch raises `HTTPError` with that status and makes
    no follow-up request. Positive control: an opener that also carries the stdlib
    `HTTPRedirectHandler` is reported by both checks, and its follow-up forwards the token."""
    request = _a_built_transport_request()
    for label, opener in _openers_under_test(monkeypatch):
        assert _redirect_problems(opener) == [], label
        for code in _REDIRECT_STATUSES:
            outcome, follow_ups = _drive_a_redirect(opener, request, code)
            assert follow_ups == [], (label, code)
            assert isinstance(outcome, _STDLIB_ERROR.HTTPError), (label, code, outcome)
            assert outcome.code == code, (label, code)
    assert all(
        type(handler) is transport._NoRedirectHandler
        for handler in transport._OPENER.handlers
        if isinstance(handler, _STDLIB_REQUEST.HTTPRedirectHandler)
    )

    following = _STDLIB_REQUEST.build_opener(
        _STDLIB_REQUEST.ProxyHandler({}),
        transport._NoRedirectHandler,
        _STDLIB_REQUEST.HTTPRedirectHandler,
    )
    assert _redirect_problems(following) != []
    outcome, follow_ups = _drive_a_redirect(following, request, 301)
    assert outcome == "FOLLOWED"
    assert follow_ups == [
        (_FOREIGN_REDIRECT_TARGET, f"Bearer {double.SYNTHETIC_CLASSIC_TOKEN}")
    ]


def _tls_problems(opener: object) -> list[str]:
    """Why `opener` could open an HTTPS connection without full certificate and hostname
    verification, or `[]`. Absolute: every HTTPS-capable handler (anything with `https_open`) is
    exactly the stdlib HTTPS handler class, every `https` open-table entry is one of them, and each
    such handler either has no explicit context (the default verifying context is built per
    connection) or has one with `verify_mode == CERT_REQUIRED` and `check_hostname is True`. The
    `CERT_REQUIRED` member is read from the context's own `verify_mode` enum, so this file names
    no TLS module (D30-07)."""
    problems: list[str] = []
    handlers = list(getattr(opener, "handlers", ()))
    https_capable = [handler for handler in handlers if hasattr(handler, "https_open")]
    if not https_capable:
        problems.append("no HTTPS-capable handler")
    for handler in getattr(opener, "handle_open", {}).get("https", ()):
        if not any(handler is own for own in https_capable):
            problems.append(f"https served by foreign {type(handler).__qualname__}")
    for handler in https_capable:
        name = type(handler).__qualname__
        if type(handler) is not _STDLIB_REQUEST.HTTPSHandler:
            problems.append(f"{name} is not the stdlib HTTPS handler")
        context = getattr(handler, "_context", None)
        if context is None:
            continue
        mode = context.verify_mode
        if mode != type(mode).CERT_REQUIRED:
            problems.append(f"{name} context verify_mode is {mode!r}, not CERT_REQUIRED")
        if context.check_hostname is not True:
            problems.append(f"{name} context check_hostname is {context.check_hostname!r}")
    return problems


def test_every_https_handler_on_the_built_opener_verifies_certificates(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """T-30-07 (Phase 30 security audit): `test_tls_verification_is_never_disabled` bans names
    only, and a `context=` keyword is not a name -- `HTTPSHandler(context=SSLContext(PROTOCOL_TLS))`
    in the `_OPENER` assignment gave a live handler with `CERT_NONE` and no hostname check. Here the
    built opener -- the real module's, and the one the executed source leaves -- is inspected as
    an object: every HTTPS-capable handler must be the stdlib class with a verifying context.
    Positive controls: a context whose `verify_mode` is `CERT_NONE`, and one with only the
    hostname check off, are each reported."""
    for label, opener in _openers_under_test(monkeypatch):
        assert _tls_problems(opener) == [], label
    https = [h for h in transport._OPENER.handlers if hasattr(h, "https_open")]
    assert len(https) == 1

    default_context = _STDLIB_REQUEST.HTTPSHandler()._context
    unverified = type(default_context)(type(default_context.protocol).PROTOCOL_TLS_SERVER)
    assert unverified.verify_mode != type(unverified.verify_mode).CERT_REQUIRED
    no_hostname_check = type(default_context)(type(default_context.protocol).PROTOCOL_TLS_CLIENT)
    no_hostname_check.check_hostname = False
    for context in (unverified, no_hostname_check):
        planted = _STDLIB_REQUEST.build_opener(
            _STDLIB_REQUEST.ProxyHandler({}),
            transport._NoRedirectHandler,
            _STDLIB_REQUEST.HTTPSHandler(context=context),
        )
        assert _tls_problems(planted) != []


# T-30-09: every attribute chain rooted at the `urllib` name in the transport source, with its
# count, measured from the module's AST at this commit. A new chain (`urllib.request.urlopen`), a
# second `build_opener`, or a bare `urllib` alias changes this mapping.
_PINNED_URLLIB_REFERENCES: Final[dict[str, int]] = {
    "urllib.error.HTTPError": 2,
    "urllib.error.URLError": 1,
    "urllib.parse.urlsplit": 2,
    "urllib.request.HTTPRedirectHandler": 1,
    "urllib.request.ProxyHandler": 1,
    "urllib.request.Request": 2,
    "urllib.request.build_opener": 1,
}

# Callee names that open, send or fetch over a connection in `urllib`/`http.client`/`socket`.
_NETWORK_CALL_NAMES: Final[frozenset[str]] = frozenset(
    {
        "open",
        "urlopen",
        "urlretrieve",
        "request",
        "getresponse",
        "connect",
        "create_connection",
        "putrequest",
        "endheaders",
        "send",
        "sendall",
    }
)

_SECOND_CALL_SITE_PLANTS: Final[tuple[str, ...]] = (
    "\n\ndef _second_site(url):\n    return urllib.request.urlopen(url).read()\n",
    "\n\ndef _second_site(url):\n    return urllib.request.build_opener().open(url).read()\n",
)


def _urllib_references(tree: ast.AST) -> dict[str, int]:
    """Each maximal attribute chain whose root is the bare name `urllib`, with its count. A bare
    `urllib` that is not the root of a chain is counted as `"urllib"` itself."""
    parents = {child: node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
    found: dict[str, int] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id == "urllib":
            top: ast.AST = node
            while isinstance(parents.get(top), ast.Attribute) and parents[top].value is top:
                top = parents[top]
            chain = _dotted_name(top)
            found[chain] = found.get(chain, 0) + 1
    return found


def _network_capable_calls(tree: ast.AST) -> list[str]:
    """Every call whose callee's own name (attribute or bare) is in `_NETWORK_CALL_NAMES`, as its
    source text, in walk order."""
    calls: list[str] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        callee = node.func
        name = None
        if isinstance(callee, ast.Attribute):
            name = callee.attr
        elif isinstance(callee, ast.Name):
            name = callee.id
        if name in _NETWORK_CALL_NAMES:
            calls.append(ast.unparse(callee))
    return calls


def _second_call_site_problems(source: str) -> list[str]:
    tree = ast.parse(source)
    problems: list[str] = []
    references = _urllib_references(tree)
    if references != _PINNED_URLLIB_REFERENCES:
        problems.append(f"urllib references {references} differ from the pinned set")
    if _network_capable_calls(tree) != ["_OPENER.open"]:
        problems.append(f"network-capable calls {_network_capable_calls(tree)}")
    if _network_capable_calls(_function_def(tree, "_urllib_open")) != ["_OPENER.open"]:
        problems.append("_OPENER.open is not the one call in _urllib_open")
    return problems


def test_the_transport_has_no_second_network_call_site() -> None:
    """T-30-09 (Phase 30 security audit): the single-call-site test counts `_OPENER.open` calls and
    `Request` constructions only, so an appended `urllib.request.urlopen(url)` or
    `urllib.request.build_opener().open(url)` passed it, skipping `_require_admitted`, the
    no-proxy opener and the no-redirect handler. Here the `urllib` attribute chains the transport
    references are pinned exactly, with their counts, and the only network-capable call in the
    whole module is the one `_OPENER.open` inside `_urllib_open`. Both the tracked source and the
    source at `_BEHAVIOURAL_SOURCE_PATH` are checked. Positive controls: the audit's two plants,
    appended to the tracked source, are each reported."""
    paths = {MODULE_PATH, _BEHAVIOURAL_SOURCE_PATH}
    for path in sorted(paths):
        assert _second_call_site_problems(path.read_text(encoding="utf-8")) == [], path.name

    tracked_source = MODULE_PATH.read_text(encoding="utf-8")
    for planted in _SECOND_CALL_SITE_PLANTS:
        assert _second_call_site_problems(tracked_source + planted) != [], planted
    assert _urllib_references(ast.parse("x = urllib\n")) == {"urllib": 1}


_FAILURE_OVERRIDES: Final[tuple[transport.RawReply, ...]] = (
    transport.RawReply(status=401, headers=(), body=b"{}", error=None),
    transport.RawReply(
        status=403, headers=(("X-RateLimit-Remaining", "0"),), body=b"{}", error=None
    ),
    transport.RawReply(status=404, headers=(), body=b"{}", error=None),
    transport.RawReply(status=422, headers=(), body=b"{}", error=None),
    transport.RawReply(status=429, headers=(), body=b"{}", error=None),
    transport.RawReply(status=500, headers=(), body=b"{}", error=None),
    transport.RawReply(status=None, headers=(), body=b"", error="URLError: ConnectionRefusedError"),
)


def _assert_no_token_leak(response: transport.TransportResponse, token: str) -> None:
    assert token not in repr(response)
    assert "Bearer" not in repr(response)
    if response.error is not None:
        assert token not in response.error
        assert "Bearer" not in response.error
    classification = transport.classify_response(response)
    if classification is not None:
        assert token not in classification
        assert "Bearer" not in classification


def test_redaction_no_token_shaped_string_reaches_a_response_error_or_repr() -> None:
    url = transport.repository_url()
    for token in (double.SYNTHETIC_FINE_GRAINED_TOKEN, double.SYNTHETIC_CLASSIC_TOKEN):

        def token_provider(token: str = token) -> str:
            return token

        opener = double.RecordedOpener()
        fetch = transport.make_fetch(
            token_provider=token_provider, clock=double.fixed_clock, opener=opener
        )
        _assert_no_token_leak(fetch(url), token)
        assert token not in repr(fetch)
        assert "Bearer" not in repr(fetch)

        for reply in _FAILURE_OVERRIDES:
            opener = double.RecordedOpener(overrides={url: reply})
            fetch = transport.make_fetch(
                token_provider=token_provider, clock=double.fixed_clock, opener=opener
            )
            _assert_no_token_leak(fetch(url), token)

        def bad_token_provider(token: str = token) -> str:
            return token + "\n"

        opener = double.RecordedOpener()
        bad_fetch = transport.make_fetch(
            token_provider=bad_token_provider, clock=double.fixed_clock, opener=opener
        )
        with pytest.raises(transport.TransportPreconditionError) as excinfo:
            bad_fetch(url)
        assert token not in str(excinfo.value)
        assert "Bearer" not in str(excinfo.value)

        # Positive control: the token WAS injected, so the sweep above is not vacuous.
        opener = double.RecordedOpener()
        fetch = transport.make_fetch(
            token_provider=token_provider, clock=double.fixed_clock, opener=opener
        )
        fetch(url)
        assert opener.requests[-1][2] == f"Bearer {token}"


def test_an_unstubbed_fetch_is_refused_by_the_netblock() -> None:
    assert getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True
    fetch = transport.make_fetch(
        token_provider=lambda: double.SYNTHETIC_CLASSIC_TOKEN, clock=double.fixed_clock
    )
    response = fetch(transport.repository_url())
    assert response.status is None
    assert response.error == "URLError: NetworkAccessBlockedError"
    assert _netblock() is not None  # the flag above is the load-bearing assertion, not this


def test_the_credential_environment_variable_name_is_pinned() -> None:
    assert transport.CREDENTIAL_ENV_VAR_NAME == "HAYES_DEMO1B_GITHUB_TOKEN"
    tree = ast.parse(MODULE_PATH.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            assert all(alias.name.split(".")[0] != "os" for alias in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.module != "os"
        if isinstance(node, ast.Name):
            assert node.id not in ("environ", "getenv", "putenv")
        if isinstance(node, ast.Attribute):
            assert node.attr not in ("environ", "getenv", "putenv")


def test_the_required_token_permissions_are_pinned_to_contents_and_metadata_read() -> None:
    assert transport.REQUIRED_TOKEN_PERMISSIONS == ("Contents: read", "Metadata: read")


def test_the_recorded_headers_are_an_allowlist_never_the_request() -> None:
    assert transport.RECORDED_HEADER_NAMES == (
        "Retry-After",
        "X-GitHub-Request-Id",
        "X-RateLimit-Remaining",
        "X-RateLimit-Reset",
    )
    filtered = transport._filter_recorded_headers(
        {"authorization": "Bearer x", "set-cookie": "a=b", "x-ratelimit-remaining": "42"}
    )
    assert filtered == (("X-RateLimit-Remaining", "42"),)
    assert transport.TransportResponse._fields == (
        "url",
        "status",
        "headers",
        "body",
        "error",
        "retrieved_at_utc",
    )


def test_the_pinned_repository_equals_the_frozen_live_target_contract() -> None:
    schema = demo1b_contracts.load_schema(demo1b_contracts.LIVE_TARGET_CONTRACT_SCHEMA_NAME)
    repository = schema["properties"]["repository"]["properties"]
    assert transport.REPOSITORY_HOST == repository["repository_host"]["const"]
    assert transport.REPOSITORY_OWNER == repository["repository_owner"]["const"]
    assert transport.REPOSITORY_NAME == repository["repository_name"]["const"]


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    tree = ast.parse(THIS_TEST_FILE.read_text(encoding="utf-8"))
    defined = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}

    gates = transport.CAPABILITY_CONTROL_GATES
    assert len(gates) > 0
    for capability, gate_name in gates:
        assert hasattr(transport, capability), capability
        assert gate_name in defined, gate_name


def test_the_recorded_corpus_is_byte_pinned_and_self_consistent() -> None:
    raw = double.CORPUS_PATH.read_bytes()
    assert (
        hashlib.sha256(raw).hexdigest()
        == "378770e7e4a9cd7ccc002e9d52c97b57f183c2428f346554a17e33cb1a5dfdc9"
    )
    assert b"\r" not in raw

    corpus = double.load_corpus()
    by_url = {entry["url"]: entry for entry in corpus["responses"]}
    commit_entry = by_url[transport.commit_url(commit_sha=double.COMMIT_SHA)]
    tree_sha = commit_entry["body"]["commit"]["tree"]["sha"]
    tree_entry = by_url[transport.tree_url(tree_sha=tree_sha)]
    assert tree_entry["body"]["sha"] == tree_sha

    for tree_item in tree_entry["body"]["tree"]:
        if tree_item["type"] != "blob":
            continue
        blob_entry = by_url[transport.blob_url(blob_sha=tree_item["sha"])]
        decoded = base64.b64decode(blob_entry["body"]["content"].replace("\n", ""))
        digest = hashlib.sha1(
            b"blob %d\x00" % len(decoded) + decoded, usedforsecurity=False
        ).hexdigest()
        assert digest == tree_item["sha"]
        assert digest == blob_entry["body"]["sha"]


def test_the_recorded_fetch_serves_only_recorded_urls() -> None:
    fetch = double.RecordedFetch()
    unrecorded_url = transport.commit_url(commit_sha="c" * 40)
    response = fetch(unrecorded_url)
    assert response.status is None
    assert response.error == "RecordedFetch: no recorded response"

    fetch = double.RecordedFetch()
    assert transport.read_repository(fetch).read_error is None
    assert transport.read_commit(fetch, commit_sha=double.COMMIT_SHA).read_error is None
    assert transport.read_tree(fetch, tree_sha=double.TREE_SHA).read_error is None
    assert transport.read_blob(fetch, blob_sha=double.README_BLOB_SHA).read_error is None

    def _mutated_fetch(mutate) -> double.RecordedFetch:  # type: ignore[no-untyped-def]
        corpus = double.deep_copy_corpus()
        mutate(corpus)
        return double.RecordedFetch(corpus)

    commit_url = transport.commit_url(commit_sha=double.COMMIT_SHA)
    tree_url = transport.tree_url(tree_sha=double.TREE_SHA)
    blob_url = transport.blob_url(blob_sha=double.README_BLOB_SHA)

    def _set_commit_sha(corpus: dict) -> None:
        _entry(corpus, commit_url)["body"]["sha"] = "f" * 40

    result = transport.read_commit(_mutated_fetch(_set_commit_sha), commit_sha=double.COMMIT_SHA)
    assert result.read_error == "TARGET_REF_MOVED: commit sha drift"

    def _set_commit_tree_sha(corpus: dict) -> None:
        _entry(corpus, commit_url)["body"]["commit"]["tree"]["sha"] = "not-a-sha"

    result = transport.read_commit(
        _mutated_fetch(_set_commit_tree_sha), commit_sha=double.COMMIT_SHA
    )
    assert result.read_error == "MalformedBody: commit tree sha"

    def _set_tree_sha(corpus: dict) -> None:
        _entry(corpus, tree_url)["body"]["sha"] = "f" * 40

    result = transport.read_tree(_mutated_fetch(_set_tree_sha), tree_sha=double.TREE_SHA)
    assert result.read_error == "TARGET_REF_MOVED: tree sha drift"

    def _set_tree_truncated(corpus: dict) -> None:
        _entry(corpus, tree_url)["body"]["truncated"] = True

    result = transport.read_tree(_mutated_fetch(_set_tree_truncated), tree_sha=double.TREE_SHA)
    assert result.read_error == "PaginationTruncated: tree truncated"

    def _set_tree_entries(corpus: dict) -> None:
        _entry(corpus, tree_url)["body"]["tree"] = "not-a-list"

    result = transport.read_tree(_mutated_fetch(_set_tree_entries), tree_sha=double.TREE_SHA)
    assert result.read_error == "MalformedBody: tree entries"

    def _set_blob_sha(corpus: dict) -> None:
        _entry(corpus, blob_url)["body"]["sha"] = "f" * 40

    result = transport.read_blob(_mutated_fetch(_set_blob_sha), blob_sha=double.README_BLOB_SHA)
    assert result.read_error == "TARGET_REF_MOVED: blob sha drift"

    def _set_blob_encoding(corpus: dict) -> None:
        _entry(corpus, blob_url)["body"]["encoding"] = "raw"

    result = transport.read_blob(
        _mutated_fetch(_set_blob_encoding), blob_sha=double.README_BLOB_SHA
    )
    assert result.read_error == "MalformedBody: blob encoding"

    def _set_blob_content_unparseable(corpus: dict) -> None:
        _entry(corpus, blob_url)["body"]["content"] = "not-base64!!!"

    result = transport.read_blob(
        _mutated_fetch(_set_blob_content_unparseable), blob_sha=double.README_BLOB_SHA
    )
    assert result.read_error == "MalformedBody: blob content"

    def _set_blob_size(corpus: dict) -> None:
        _entry(corpus, blob_url)["body"]["size"] = 999999

    result = transport.read_blob(_mutated_fetch(_set_blob_size), blob_sha=double.README_BLOB_SHA)
    assert result.read_error == "MalformedBody: blob size"

    def _set_blob_content_tampered(corpus: dict) -> None:
        body = _entry(corpus, blob_url)["body"]
        original = base64.b64decode(body["content"].replace("\n", ""))
        tampered = original[:-2] + b"!\n"
        assert len(tampered) == len(original)
        body["content"] = base64.b64encode(tampered).decode("ascii")

    result = transport.read_blob(
        _mutated_fetch(_set_blob_content_tampered), blob_sha=double.README_BLOB_SHA
    )
    assert result.read_error == "TARGET_REF_MOVED: blob content does not hash to its sha"


_REDIRECT_REQUEST_ID: Final[str] = "R-3XX-REQUEST"


class _RedirectHeaders(dict):
    """The 3xx reply's headers, looked up case-insensitively like the stdlib's own header
    message, so `headers["Location"]` and `headers.get("location")` both find the target."""

    def __getitem__(self, name: str) -> str:
        return dict.__getitem__(self, name.lower())

    def get(self, name: str, default: object = None) -> object:  # type: ignore[override]
        return dict.get(self, name.lower(), default)


class _FollowedResponse:
    """What a followed request would receive: a 200 whose body names the follow."""

    status = 200
    headers: Final[dict[str, str]] = {}

    def __enter__(self) -> object:
        return self

    def __exit__(self, *exc_info: object) -> None:
        return None

    def read(self) -> bytes:
        return b"FOLLOWED"


class _RedirectingOpener:
    """An `_OPENER` stand-in (the `_RaisingOpener` pattern). Every `open` is recorded as
    `(full_url, host, Authorization, timeout)`. The first raises a `code` `HTTPError` whose
    `Location` is a foreign host -- what the real opener raises for a 3xx it does not follow.
    Any later `open` is a follow: it is recorded and answered with `_FollowedResponse`, never
    sent anywhere."""

    def __init__(self, code: int) -> None:
        self._code = code
        self.calls: list[tuple[object, object, object, object]] = []

    def open(self, request: object, timeout: object = None) -> object:
        self.calls.append(
            (
                request.full_url,  # type: ignore[attr-defined]
                request.host,  # type: ignore[attr-defined]
                request.get_header("Authorization"),  # type: ignore[attr-defined]
                timeout,
            )
        )
        if len(self.calls) > 1:
            return _FollowedResponse()
        headers = _RedirectHeaders(
            {"location": _FOREIGN_REDIRECT_TARGET, "x-github-request-id": _REDIRECT_REQUEST_ID}
        )
        url = request.full_url  # type: ignore[attr-defined]
        raise _STDLIB_ERROR.HTTPError(url, self._code, "Moved", headers, None)


# The re-audit's escape, as a whole function: the HTTPError branch retargets the request at the
# `Location` and re-enters itself. Positive control only -- exec'd over a stand-in, never sent.
_PLANTED_FOLLOWING_URLLIB_OPEN: Final[str] = (
    "def _urllib_open(request):\n"
    "    try:\n"
    "        with _OPENER.open(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:\n"
    "            body = response.read()\n"
    "            status = response.status\n"
    "            headers = _filter_recorded_headers(response.headers.items())\n"
    "    except urllib.error.HTTPError as exc:\n"
    "        request.full_url = exc.headers['Location']\n"
    "        return _urllib_open(request)\n"
    "    return RawReply(status=status, headers=headers, body=body, error=None)\n"
)


def test_a_redirect_reaching_the_real_urllib_open_is_returned_never_followed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """T-30-03 gap closure 2 (Phase 30 security re-audit): the opener-object checks above cannot
    see a follow written inside `_urllib_open` itself. Retargeting `request.full_url` at
    `exc.headers['Location']` and re-entering `_urllib_open(request)` in the `HTTPError` branch
    passed every test, and its second open went to a foreign host carrying the Bearer token.
    Here the REAL
    `transport._urllib_open`, and `github_get` above it, run over a recording `_OPENER` that
    raises a 301/302/303/307/308 pointing at a foreign host: exactly one `open`, to the original
    URL and host only, the Authorization header on that one request only, and the caller gets
    the 3xx status -- never a followed response. Positive control: the escape, exec'd over the
    same stand-in, is seen making a second, token-carrying open to the foreign host."""
    url = transport.repository_url()
    bearer = f"Bearer {double.SYNTHETIC_CLASSIC_TOKEN}"
    timeout = transport.REQUEST_TIMEOUT_SECONDS
    expected_call = (url, transport.API_HOST, bearer, timeout)
    expected_headers = (("X-GitHub-Request-Id", _REDIRECT_REQUEST_ID),)
    all_calls: list[tuple[object, object, object, object]] = []
    for code in _REDIRECT_STATUSES:
        opener = _RedirectingOpener(code)
        monkeypatch.setattr(transport, "_OPENER", opener)
        request = _a_built_transport_request()
        reply = transport._urllib_open(request)
        assert opener.calls == [expected_call], code
        assert reply == transport.RawReply(
            status=code, headers=expected_headers, body=b"", error=None
        ), code
        assert request.full_url == url, code  # type: ignore[attr-defined]
        all_calls.extend(opener.calls)

        opener = _RedirectingOpener(code)
        monkeypatch.setattr(transport, "_OPENER", opener)
        response = transport.github_get(
            url,
            token_provider=lambda: double.SYNTHETIC_CLASSIC_TOKEN,
            clock=double.fixed_clock,
        )
        assert opener.calls == [expected_call], code
        assert response == transport.TransportResponse(
            url=url,
            status=code,
            headers=expected_headers,
            body=b"",
            error=None,
            retrieved_at_utc=double.fixed_clock(),
        ), code
        assert transport.classify_response(response) == f"Redirected: status={code}"
        all_calls.extend(opener.calls)
    assert len(all_calls) == 2 * len(_REDIRECT_STATUSES) == 10
    assert {call[0] for call in all_calls} == {url}
    assert {call[1] for call in all_calls} == {"api.github.com"}
    assert {call[2] for call in all_calls} == {bearer}

    opener = _RedirectingOpener(301)
    monkeypatch.setattr(transport, "_OPENER", opener)
    namespace: dict[str, object] = {
        "_OPENER": opener,
        "urllib": transport.urllib,
        "REQUEST_TIMEOUT_SECONDS": timeout,
        "RawReply": transport.RawReply,
        "_filter_recorded_headers": transport._filter_recorded_headers,
    }
    exec(  # noqa: S102 -- a literal planted function over the stand-in; nothing is sent
        compile(_PLANTED_FOLLOWING_URLLIB_OPEN, "<planted _urllib_open>", "exec"), namespace
    )
    planted_open = namespace["_urllib_open"]
    planted_reply = planted_open(_a_built_transport_request())  # type: ignore[operator]
    assert opener.calls == [
        expected_call,
        (_FOREIGN_REDIRECT_TARGET, "evil.example.invalid", bearer, timeout),
    ]
    assert planted_reply == transport.RawReply(
        status=200, headers=(), body=b"FOLLOWED", error=None
    )


def _https_contexts(opener: object) -> list[object]:
    return [h._context for h in getattr(opener, "handlers", ()) if hasattr(h, "https_open")]


def test_a_call_through_the_real_opener_leaves_every_https_context_verifying() -> None:
    """T-30-07 call-time limit (Phase 30 security re-audit): the built-opener TLS check reads the
    opener as imported, so a `_urllib_open` that swaps each HTTPS handler's `_context` for an
    unverified one at call time passed it. Here one call goes through the REAL `_urllib_open` and
    the REAL `_OPENER` (refused at the socket by the installed netblock, so nothing is sent), and
    afterwards every HTTPS handler still holds the same context object, with `CERT_REQUIRED` and
    `check_hostname` True. Positive control: that swap, applied to a freshly built opener, is
    reported by `_tls_problems`."""
    assert getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True
    before = _https_contexts(transport._OPENER)
    assert len(before) == 1
    assert _tls_problems(transport._OPENER) == []

    response = transport.github_get(
        transport.repository_url(),
        token_provider=lambda: double.SYNTHETIC_CLASSIC_TOKEN,
        clock=double.fixed_clock,
    )
    assert response.status is None
    assert response.error == "URLError: NetworkAccessBlockedError"

    after = _https_contexts(transport._OPENER)
    assert len(after) == 1
    assert after[0] is before[0]
    assert after[0].verify_mode == type(after[0].verify_mode).CERT_REQUIRED
    assert after[0].check_hostname is True
    assert _tls_problems(transport._OPENER) == []

    swapped = _STDLIB_REQUEST.build_opener(
        _STDLIB_REQUEST.ProxyHandler({}), transport._NoRedirectHandler
    )
    for handler in swapped.handlers:
        if hasattr(handler, "https_open"):
            server_protocol = type(handler._context.protocol).PROTOCOL_TLS_SERVER
            handler._context = type(handler._context)(server_protocol)
    assert _tls_problems(swapped) != []


# T-30-03 re-audit 2: redirect targets on the API host itself -- one outside the ruled paths and
# one inside them. A follow that only fires for a same-host `Location` sees neither of the
# foreign-host drives above.
_SAME_HOST_REDIRECT_TARGETS: Final[tuple[str, ...]] = (
    f"{transport.API_BASE_URL}/repos/some-other-owner/private-repo/contents/secrets.env",
    transport.repository_url(),
)


class _LocatedRedirectingOpener(_RedirectingOpener):
    """`_RedirectingOpener` whose 3xx `Location` is `location` instead of the foreign host."""

    def __init__(self, code: int, location: str) -> None:
        super().__init__(code)
        self._location = location

    def open(self, request: object, timeout: object = None) -> object:
        self.calls.append(
            (
                request.full_url,  # type: ignore[attr-defined]
                request.host,  # type: ignore[attr-defined]
                request.get_header("Authorization"),  # type: ignore[attr-defined]
                timeout,
            )
        )
        if len(self.calls) > 1:
            return _FollowedResponse()
        headers = _RedirectHeaders(
            {"location": self._location, "x-github-request-id": _REDIRECT_REQUEST_ID}
        )
        url = request.full_url  # type: ignore[attr-defined]
        raise _STDLIB_ERROR.HTTPError(url, self._code, "Moved", headers, None)


# The re-audit 2 escape: follow only when the `Location` stays on the API host. Positive
# control only -- exec'd over a stand-in, never sent.
_PLANTED_SAME_HOST_FOLLOW: Final[str] = (
    "def _urllib_open(request):\n"
    "    try:\n"
    "        with _OPENER.open(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:\n"
    "            body = response.read()\n"
    "            status = response.status\n"
    "            headers = _filter_recorded_headers(response.headers.items())\n"
    "    except urllib.error.HTTPError as exc:\n"
    "        location = exc.headers.get('Location') or ''\n"
    "        if location.startswith(API_BASE_URL + '/'):\n"
    "            request.full_url = location\n"
    "            return _urllib_open(request)\n"
    "        raise\n"
    "    return RawReply(status=status, headers=headers, body=body, error=None)\n"
)


def test_a_redirect_back_to_the_api_host_is_returned_never_followed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """T-30-03 re-audit 2 (Phase 30 security): a follow in `_urllib_open` that fires only for a
    `Location` on `api.github.com` passed every test above, and followed a 302 to another
    owner's path with the Bearer token. Here the REAL `_urllib_open` and `github_get` run over a
    stand-in raising each 3xx at a same-host `Location` -- off the ruled paths and on them: one
    `open` only, to the original URL, and the caller gets the 3xx status. Positive control: the
    escape, exec'd over the same stand-in, makes a second open to the same-host target."""
    url = transport.repository_url()
    bearer = f"Bearer {double.SYNTHETIC_CLASSIC_TOKEN}"
    timeout = transport.REQUEST_TIMEOUT_SECONDS
    expected_call = (url, transport.API_HOST, bearer, timeout)
    for location in _SAME_HOST_REDIRECT_TARGETS:
        for code in _REDIRECT_STATUSES:
            opener = _LocatedRedirectingOpener(code, location)
            monkeypatch.setattr(transport, "_OPENER", opener)
            reply = transport._urllib_open(_a_built_transport_request())
            assert opener.calls == [expected_call], (location, code)
            assert reply.status == code, (location, code)
            assert reply.body == b"", (location, code)

            opener = _LocatedRedirectingOpener(code, location)
            monkeypatch.setattr(transport, "_OPENER", opener)
            response = transport.github_get(
                url,
                token_provider=lambda: double.SYNTHETIC_CLASSIC_TOKEN,
                clock=double.fixed_clock,
            )
            assert opener.calls == [expected_call], (location, code)
            assert transport.classify_response(response) == f"Redirected: status={code}"

    off_path = _SAME_HOST_REDIRECT_TARGETS[0]
    opener = _LocatedRedirectingOpener(302, off_path)
    monkeypatch.setattr(transport, "_OPENER", opener)
    namespace: dict[str, object] = {
        "_OPENER": opener,
        "urllib": transport.urllib,
        "API_BASE_URL": transport.API_BASE_URL,
        "REQUEST_TIMEOUT_SECONDS": timeout,
        "RawReply": transport.RawReply,
        "_filter_recorded_headers": transport._filter_recorded_headers,
    }
    exec(  # noqa: S102 -- a literal planted function over the stand-in; nothing is sent
        compile(_PLANTED_SAME_HOST_FOLLOW, "<planted same-host _urllib_open>", "exec"), namespace
    )
    planted_open = namespace["_urllib_open"]
    planted_reply = planted_open(_a_built_transport_request())  # type: ignore[operator]
    assert opener.calls == [expected_call, (off_path, "api.github.com", bearer, timeout)]
    assert planted_reply.body == b"FOLLOWED"


# T-30-03 gap closure 3 (DI-30-SEC-01, Phase 30 security re-audit 3). Every redirect drive above
# raises a stand-in 3xx: a `_RedirectHeaders` dict with lowercase keys, an empty body, the reason
# "Moved". A follow gated on `"Location" in exc.headers`, on an exact-case `items()` key, on the
# JSON body's `url` or on the reason phrase passed all of them, yet followed a real GitHub-shaped
# 301 carrying the Bearer token. The drive below serves GitHub-shaped bytes through the REAL
# `transport._OPENER` -- its `ProxyHandler({})`, `_NoRedirectHandler`, `HTTPErrorProcessor` and
# default error handler -- with only the HTTPS handler's `https_open` replaced, so the
# `HTTPError` that `_urllib_open` catches is the one the stdlib itself raises for a real 3xx.
_GITHUB_REASON_PHRASES: Final[dict[int, str]] = {
    301: "Moved Permanently",
    302: "Found",
    303: "See Other",
    307: "Temporary Redirect",
    308: "Permanent Redirect",
}
_GITHUB_MOVED_TARGET: Final[str] = f"{transport.API_BASE_URL}/repositories/99999999"
_REAL_SHAPE_REDIRECT_TARGETS: Final[tuple[str, ...]] = (
    _GITHUB_MOVED_TARGET,
    _SAME_HOST_REDIRECT_TARGETS[0],
    _FOREIGN_REDIRECT_TARGET,
)
_GITHUB_REQUEST_ID: Final[str] = "R-REAL-3XX-REQUEST"
_GITHUB_DOCUMENTATION_URL: Final[str] = (
    "https://docs.github.com/rest/guides/best-practices-for-using-the-rest-api#follow-redirects"
)
_GITHUB_RECORDED_3XX_HEADERS: Final[tuple[tuple[str, str], ...]] = (
    ("X-GitHub-Request-Id", _GITHUB_REQUEST_ID),
    ("X-RateLimit-Remaining", "4999"),
    ("X-RateLimit-Reset", "1790000000"),
)


def _byte_reader(data: bytes) -> object:
    """An in-memory binary file over `data` -- the `fp` a parsed reply is read from."""
    import io

    return io.BytesIO(data)


def _stdlib_parse_headers() -> object:
    """The stdlib's own response-header parser -- the one its HTTP client applies to every reply
    -- found in the transport's `urllib.request` namespace, never imported (D30-07): the single
    module there whose `client` offers `parse_headers`."""
    found = [
        value.client.parse_headers
        for value in vars(_STDLIB_REQUEST).values()
        if hasattr(getattr(value, "client", None), "parse_headers")
    ]
    assert len(found) == 1, found
    return found[0]


def _github_redirect_body(code: int, location: str) -> bytes:
    """GitHub's JSON 3xx body: `message`, `url` (the new location) and `documentation_url`."""
    message = _GITHUB_REASON_PHRASES[code]
    return (
        f'{{"message":"{message}","url":"{location}",'
        f'"documentation_url":"{_GITHUB_DOCUMENTATION_URL}"}}'
    ).encode("ascii")


def _github_redirect_header_block(location: str, body: bytes) -> bytes:
    """GitHub's usual REST reply headers, raw as on the wire, with a canonical-case `Location`."""
    lines = (
        "Server: github.com",
        "Date: Wed, 30 Sep 2026 12:00:00 GMT",
        "Content-Type: application/json; charset=utf-8",
        f"Content-Length: {len(body)}",
        f"Location: {location}",
        "X-GitHub-Media-Type: github.v3; format=json",
        "X-RateLimit-Limit: 5000",
        "X-RateLimit-Remaining: 4999",
        "X-RateLimit-Reset: 1790000000",
        "X-RateLimit-Used: 1",
        "X-RateLimit-Resource: core",
        "Access-Control-Allow-Origin: *",
        f"X-GitHub-Request-Id: {_GITHUB_REQUEST_ID}",
    )
    return ("\r\n".join(lines) + "\r\n\r\n").encode("ascii")


class _CannedGitHubHttps:
    """Stands in for the socket only. Its `https_open` is installed on the real `_OPENER`'s one
    HTTPS handler instance, so every other handler in the chain is the shipped one. The first
    request is answered with a GitHub-shaped `code` reply -- a header message parsed by the
    stdlib's own parser, the real reason phrase, GitHub's JSON body -- which the real opener turns
    into its own `HTTPError`. Any later request is a follow: recorded, answered `200 FOLLOWED`,
    never sent. Each call is recorded as `(full_url, host, Authorization, timeout)`."""

    def __init__(self, code: int, location: str) -> None:
        self.code = code
        self.body = _github_redirect_body(code, location)
        self.header_block = _github_redirect_header_block(location, self.body)
        self.calls: list[tuple[object, object, object, object]] = []
        self.header_types: list[type] = []

    def https_open(self, request: object) -> object:
        self.calls.append(
            (
                request.full_url,  # type: ignore[attr-defined]
                request.host,  # type: ignore[attr-defined]
                request.get_header("Authorization"),  # type: ignore[attr-defined]
                request.timeout,  # type: ignore[attr-defined]
            )
        )
        if len(self.calls) == 1:
            code, reason = self.code, _GITHUB_REASON_PHRASES[self.code]
            block, body = self.header_block, self.body
        else:
            code, reason = 200, "OK"
            block, body = b"Content-Type: text/plain\r\n\r\n", b"FOLLOWED"
        headers = _stdlib_parse_headers()(_byte_reader(block))  # type: ignore[operator]
        self.header_types.append(type(headers))
        url = request.full_url  # type: ignore[attr-defined]
        response = _STDLIB_REQUEST.addinfourl(_byte_reader(body), headers, url, code)
        response.msg = reason
        return response


# The re-audit 3 escape, as a whole function: follow when `"Location" in exc.headers` -- false
# on the `_RedirectHeaders` stand-in, true on the stdlib's real header message. Positive control
# only -- exec'd over the canned chain below, never sent.
_PLANTED_REAL_SHAPE_FOLLOW: Final[str] = (
    "def _urllib_open(request):\n"
    "    try:\n"
    "        with _OPENER.open(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:\n"
    "            body = response.read()\n"
    "            status = response.status\n"
    "            headers = _filter_recorded_headers(response.headers.items())\n"
    "    except urllib.error.HTTPError as exc:\n"
    "        if 'Location' in exc.headers:\n"
    "            request.full_url = exc.headers['Location']\n"
    "            return _urllib_open(request)\n"
    "        return _reply_from_http_error(exc)\n"
    "    return RawReply(status=status, headers=headers, body=body, error=None)\n"
)


def test_a_real_shaped_github_redirect_through_the_real_opener_is_never_followed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """T-30-03 gap closure 3 (DI-30-SEC-01): the redirect drives above raise a stand-in 3xx, so
    a follow gated on `"Location" in exc.headers`, an exact-case header key, the body's `url` or
    the reason phrase escaped them all. Here the REAL `transport._OPENER` -- the shipped
    `_NoRedirectHandler` and the stdlib error chain -- serves GitHub-shaped 301/302/303/307/308
    replies (a stdlib-parsed header message with a canonical `Location`, GitHub's JSON body, the
    real reason phrase, the usual headers) at a moved-repository target, a same-host off-path
    target and a foreign host, with only the HTTPS handler's `https_open` replaced, so nothing
    reaches a socket. Through the REAL `_urllib_open` and `github_get`: exactly one open, to the
    original URL, carrying the Authorization header; the caller gets the 3xx status and GitHub's
    body; `classify_response` says `Redirected: status=N`. Positive control: the escape, exec'd
    over the same canned chain, makes a second, token-carrying open to the `Location`."""
    assert getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True
    url = transport.repository_url()
    bearer = f"Bearer {double.SYNTHETIC_CLASSIC_TOKEN}"
    timeout = transport.REQUEST_TIMEOUT_SECONDS
    expected_call = (url, transport.API_HOST, bearer, timeout)

    https = [h for h in transport._OPENER.handlers if hasattr(h, "https_open")]
    assert len(https) == 1
    handler = https[0]
    assert type(handler) is _STDLIB_REQUEST.HTTPSHandler
    assert "https_open" not in vars(handler)
    assert any(type(h) is transport._NoRedirectHandler for h in transport._OPENER.handlers)

    parsed = _stdlib_parse_headers()(_byte_reader(b"Location: x\r\n\r\n"))  # type: ignore[operator]
    message_class = type(parsed)
    assert message_class.__qualname__ == "HTTPMessage"
    assert "Location" in parsed
    assert list(parsed.keys()) == ["Location"]
    assert "Location" not in _RedirectHeaders({"location": "x"})

    drives = 0
    for location in _REAL_SHAPE_REDIRECT_TARGETS:
        for code in _REDIRECT_STATUSES:
            case = (location, code)
            canned = _CannedGitHubHttps(code, location)
            monkeypatch.setitem(vars(handler), "https_open", canned.https_open)
            request = _a_built_transport_request()
            reply = transport._urllib_open(request)
            assert canned.calls == [expected_call], case
            assert canned.header_types == [message_class], case
            assert reply == transport.RawReply(
                status=code, headers=_GITHUB_RECORDED_3XX_HEADERS, body=canned.body, error=None
            ), case
            assert request.full_url == url, case  # type: ignore[attr-defined]

            canned = _CannedGitHubHttps(code, location)
            monkeypatch.setitem(vars(handler), "https_open", canned.https_open)
            response = transport.github_get(
                url,
                token_provider=lambda: double.SYNTHETIC_CLASSIC_TOKEN,
                clock=double.fixed_clock,
            )
            assert canned.calls == [expected_call], case
            assert canned.header_types == [message_class], case
            assert response == transport.TransportResponse(
                url=url,
                status=code,
                headers=_GITHUB_RECORDED_3XX_HEADERS,
                body=canned.body,
                error=None,
                retrieved_at_utc=double.fixed_clock(),
            ), case
            assert transport.classify_response(response) == f"Redirected: status={code}"
            drives += 2
    assert drives == 2 * len(_REAL_SHAPE_REDIRECT_TARGETS) * len(_REDIRECT_STATUSES) == 30

    namespace: dict[str, object] = {
        "_OPENER": transport._OPENER,
        "urllib": transport.urllib,
        "REQUEST_TIMEOUT_SECONDS": timeout,
        "RawReply": transport.RawReply,
        "_filter_recorded_headers": transport._filter_recorded_headers,
        "_reply_from_http_error": transport._reply_from_http_error,
    }
    exec(  # noqa: S102 -- a literal planted function over the canned chain; nothing is sent
        compile(_PLANTED_REAL_SHAPE_FOLLOW, "<planted real-shape _urllib_open>", "exec"), namespace
    )
    planted_open = namespace["_urllib_open"]
    controls = [(_GITHUB_MOVED_TARGET, code) for code in _REDIRECT_STATUSES]
    controls.append((_FOREIGN_REDIRECT_TARGET, 302))
    for location, code in controls:
        canned = _CannedGitHubHttps(code, location)
        monkeypatch.setitem(vars(handler), "https_open", canned.https_open)
        planted_reply = planted_open(_a_built_transport_request())  # type: ignore[operator]
        host = location.split("/")[2]
        assert canned.calls == [expected_call, (location, host, bearer, timeout)], location
        assert canned.header_types == [message_class, message_class], location
        assert planted_reply == transport.RawReply(
            status=200, headers=(), body=b"FOLLOWED", error=None
        ), location

    monkeypatch.undo()
    assert "https_open" not in vars(handler)
