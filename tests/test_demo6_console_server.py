"""Phase 89 plan 04: the console server's access layer, driven without a socket.

* RCSRV-01: the console is a new `-m` module on stdlib `http.server`; `main` is checked by AST
  and never called.
* RCSRV-02 (D89-04, D89-05, D89-06): loopback-only binding, the exact Host check, the per-launch
  token moved from the address into a strict cookie, coded refusals that echo no input.
* RCSRV-03, header half (D89-07): every response, including stdlib error paths, carries the
  security headers exactly once.

Agent picks (Q8), not rulings: the 16 test names below; the driver constructs the handler class
over an in-memory request object and a stub server, so no socket is ever bound and `main` is never
called. Every workspace sits under `tempfile.TemporaryDirectory()`, outside the repository; every
disarm is in memory, through the `monkeypatch` parameter, and is undone before the armed check
runs again.

The helpers `drive`, `request_bytes`, `parse_response`, `bound`, `TOKEN`, `HOST` and `PORT` are
public because plan 89-05's boundary journey imports them.

Reproduction (never a bare interpreter name, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo6_console_server.py
"""

from __future__ import annotations

import ast
import contextlib
import hmac
import io
import secrets
import tempfile
from pathlib import Path
from typing import Final
from urllib.parse import quote

import pytest

from hayes_verify import demo6_console as console
from hayes_verify import demo6_console_pages as pages
from hayes_verify import demo6_console_records as records
from hayes_verify import demo6_console_server as server

PORT: Final[int] = 8080
HOST: Final[str] = "127.0.0.1:8080"
TOKEN: Final[str] = "T" * 43
PLANT: Final[str] = "<script>alert(1)</script>\"'&"
CLIENT: Final[tuple[str, int]] = ("127.0.0.1", 50000)
SERVER_SOURCE: Final[Path] = Path(server.__file__)
REVIEW_ID: Final[str] = "REVIEW-20261216T101500-0A1B2C3D"
COOKIE_LINE: Final[str] = "hv_console_token=" + TOKEN + "; HttpOnly; SameSite=Strict; Path=/"


# ---------------------------------------------------------------------------------------------
# The socketless driver
# ---------------------------------------------------------------------------------------------


class FakeRequest:
    """Stands in for the accepted connection: reads come from bytes, writes are collected."""

    def __init__(self, raw: bytes) -> None:
        self._raw = raw
        self.sent = bytearray()

    def makefile(self, mode, bufsize=-1):
        return io.BytesIO(self._raw)

    def sendall(self, data) -> None:
        self.sent += bytes(data)


class StubServer:
    """The handler's server attribute; it has an address and nothing else."""

    server_address = ("127.0.0.1", PORT)
    server_name = "127.0.0.1"
    server_port = PORT


def drive_logged(handler_class, raw: bytes) -> tuple[bytes, str]:
    """One request through the handler class; stdout must stay empty. Returns the sent bytes
    and the stderr text."""
    request = FakeRequest(raw)
    out = io.StringIO()
    err = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        handler_class(request, CLIENT, StubServer())
    assert out.getvalue() == ""
    return bytes(request.sent), err.getvalue()


def drive(handler_class, raw: bytes) -> bytes:
    return drive_logged(handler_class, raw)[0]


def parse_response(raw: bytes) -> tuple[int, list[tuple[str, str]], bytes]:
    """The status, the header pairs in order and the body. A response with no head is status 0."""
    head, separator, body = raw.partition(b"\r\n\r\n")
    if not separator:
        return 0, [], raw
    lines = head.decode("latin-1").split("\r\n")
    words = lines[0].split(" ")
    status = int(words[1]) if len(words) > 1 and words[1].isdigit() else 0
    headers: list[tuple[str, str]] = []
    for line in lines[1:]:
        name, _colon, value = line.partition(":")
        headers.append((name, value.strip()))
    return status, headers, body


def header_values(headers: list[tuple[str, str]], name: str) -> list[str]:
    return [value for key, value in headers if key.lower() == name.lower()]


def request_bytes(
    method: str,
    target: str,
    *,
    host: str | None = HOST,
    token: str | None = TOKEN,
    headers: tuple[tuple[str, str], ...] = (),
    body: bytes = b"",
    content_type: str | None = server.FORM_CONTENT_TYPE,
) -> bytes:
    """An HTTP/1.1 request. A POST gets Content-Type and, unless a Content-Length or
    Transfer-Encoding header is given, a Content-Length of the body."""
    lines = [f"{method} {target} HTTP/1.1"]
    if host is not None:
        lines.append(f"Host: {host}")
    if token is not None:
        lines.append(f"Cookie: {server.COOKIE_NAME}={token}")
    given = {name.lower() for name, _value in headers}
    if method == "POST":
        if content_type is not None:
            lines.append(f"Content-Type: {content_type}")
        if not given & {"content-length", "transfer-encoding"}:
            lines.append(f"Content-Length: {len(body)}")
    lines.extend(f"{name}: {value}" for name, value in headers)
    return ("\r\n".join(lines) + "\r\n\r\n").encode("latin-1") + body


def bound(base: str):
    """A handler class bound to a new workspace under the outside temporary directory `base`."""
    opened = console.open_workspace(str(Path(base) / "ws"))
    assert opened.code == records.CONSOLE_OK
    ws = opened.value
    state = server.ConsoleState(ws, TOKEN)
    state.port = PORT
    return server.make_handler(state), ws, state


def _status(handler_class, raw: bytes) -> int:
    return parse_response(drive(handler_class, raw))[0]


def _red(capsys, label: str) -> None:
    """Print the leg's RED line on a line of its own, never after pytest's progress dots."""
    with capsys.disabled():
        print(f"\nRED {label} AssertionError")


def _header_cases() -> tuple[tuple[str, bytes, int], ...]:
    """The eleven header cases: label, raw request, expected status."""
    return (
        ("new_review", request_bytes("GET", "/"), 200),
        ("stylesheet", request_bytes("GET", server.STYLESHEET_PATH), 200),
        ("token_redirect", request_bytes("GET", "/?token=" + TOKEN, token=None), 303),
        ("foreign_host", request_bytes("GET", "/", host="evil.example"), 400),
        ("no_cookie", request_bytes("GET", "/", token=None), 403),
        ("unknown_route", request_bytes("GET", "/nowhere"), 404),
        ("wrong_method", request_bytes("POST", "/"), 405),
        ("unsupported_method", request_bytes("PUT", "/"), 501),
        ("garbage_line", b"GARBAGE\r\n\r\n", 400),
        ("http09_shape", b"GET /\r\n\r\n", 400),
        (
            "body_too_large",
            request_bytes("POST", "/", headers=(("Content-Length", "9000"),)),
            413,
        ),
    )


# ---------------------------------------------------------------------------------------------
# D89-06: loopback only
# ---------------------------------------------------------------------------------------------


def test_console_binds_loopback_only() -> None:
    assert server.bind_address("127.0.0.1", 0) == ("127.0.0.1", 0)
    assert server.bind_address("127.0.0.1", 8080) == ("127.0.0.1", 8080)
    assert server.bind_address("127.0.0.1", 65535) == ("127.0.0.1", 65535)
    for host in ("0.0.0.0", "", "localhost", "::1", "192.168.1.10", "127.0.0.2", None):
        with pytest.raises(ValueError):
            server.bind_address(host, 0)
    for port in (-1, 65536, True, "80"):
        with pytest.raises(ValueError):
            server.bind_address("127.0.0.1", port)


def _bind_refuses_any_address() -> bool:
    try:
        server.bind_address("0.0.0.0", 0)
    except ValueError:
        return True
    return False


def test_the_bind_policy_is_load_bearing(monkeypatch, capsys) -> None:
    assert _bind_refuses_any_address()
    monkeypatch.setattr(server, "_bind_host_allowed", lambda host: True)
    with pytest.raises(AssertionError):
        assert _bind_refuses_any_address()
    _red(capsys, "bind_loopback")
    monkeypatch.undo()
    assert _bind_refuses_any_address()


# ---------------------------------------------------------------------------------------------
# D89-05: the Host check
# ---------------------------------------------------------------------------------------------


def test_console_rejects_a_foreign_host_header() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        for host in ("127.0.0.1:8080", "localhost:8080"):
            assert _status(handler, request_bytes("GET", "/", host=host)) == 200, host
        foreign = [
            request_bytes("GET", "/", host=None),
            request_bytes("GET", "/", host="evil.example"),
            request_bytes("GET", "/", host="127.0.0.1"),
            request_bytes("GET", "/", host="127.0.0.1:8081"),
            request_bytes("GET", "/", host="127.0.0.1:8080.evil.example"),
            request_bytes("GET", "/", host="LOCALHOST:8080"),
            request_bytes("GET", "/", host="[::1]:8080"),
            request_bytes("GET", "/", headers=(("Host", "localhost:8080"),)),
        ]
        for raw in foreign:
            status, _headers, body = parse_response(drive(handler, raw))
            assert status == 400, raw
            assert pages.CONSOLE_HOST_REFUSED.encode("ascii") in body, raw
        assert sorted(ws.reviews.iterdir()) == []


def test_host_check_is_load_bearing(monkeypatch, capsys) -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        raw = request_bytes("GET", "/", host="evil.example")
        assert _status(handler, raw) == 400
        monkeypatch.setattr(server, "host_allowed", lambda values, port: True)
        with pytest.raises(AssertionError):
            assert _status(handler, raw) == 400
        _red(capsys, "host_check")
        monkeypatch.undo()
        assert _status(handler, raw) == 400


# ---------------------------------------------------------------------------------------------
# D89-04 with R89-P2: the token
# ---------------------------------------------------------------------------------------------


def test_console_rejects_a_missing_or_wrong_token() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        refused = [
            request_bytes("GET", "/", token=None),
            request_bytes("GET", "/", token="U" * 43),
            request_bytes("GET", "/", token=TOKEN[:42]),
            request_bytes(
                "GET", "/", token=None, headers=(("Cookie", 'hv_console_token="unterminated'),)
            ),
            request_bytes("GET", "/", headers=(("Cookie", server.COOKIE_NAME + "=" + TOKEN),)),
            request_bytes("GET", "/?token=wrong", token=None),
            request_bytes("POST", "/?token=" + TOKEN, token=None),
        ]
        for raw in refused:
            status, _headers, body = parse_response(drive(handler, raw))
            assert status == 403, raw
            assert pages.CONSOLE_TOKEN_REFUSED.encode("ascii") in body, raw
        assert _status(handler, request_bytes("GET", "/")) == 200


def test_token_check_is_load_bearing(monkeypatch, capsys) -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        raw = request_bytes("GET", "/", token="U" * 43)
        assert _status(handler, raw) == 403
        monkeypatch.setattr(server, "token_matches", lambda supplied, expected: True)
        with pytest.raises(AssertionError):
            assert _status(handler, raw) == 403
        _red(capsys, "token_check")
        monkeypatch.undo()
        assert _status(handler, raw) == 403


def test_the_refusal_page_echoes_no_input() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        cases = (
            (request_bytes("GET", "/", host=PLANT), 400, pages.CONSOLE_HOST_REFUSED),
            (request_bytes("GET", "/", token=PLANT), 403, pages.CONSOLE_TOKEN_REFUSED),
            (
                request_bytes("GET", "/" + quote(PLANT, safe="")),
                404,
                pages.CONSOLE_ROUTE_UNKNOWN,
            ),
            (
                request_bytes("GET", "/?token=" + quote(PLANT, safe=""), token=None),
                403,
                pages.CONSOLE_TOKEN_REFUSED,
            ),
        )
        forbidden = (PLANT, pages.escape(PLANT), quote(PLANT), quote(PLANT, safe=""))
        for raw, expected, code in cases:
            status, _headers, body = parse_response(drive(handler, raw))
            assert status == expected, raw
            text = body.decode("utf-8")
            assert code in text, raw
            for needle in forbidden:
                assert needle not in text, (raw, needle)


def test_the_first_valid_token_sets_the_cookie_and_redirects_clean() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        cases = (
            ("/?token=" + TOKEN, "/"),
            (server.STYLESHEET_PATH + "?token=" + TOKEN, server.STYLESHEET_PATH),
            (
                "/reviews/" + REVIEW_ID + "/plan?token=" + TOKEN,
                "/reviews/" + REVIEW_ID + "/plan",
            ),
            ("/nowhere?token=" + TOKEN, "/"),
        )
        for target, location in cases:
            status, headers, _body = parse_response(
                drive(handler, request_bytes("GET", target, token=None))
            )
            assert status == 303, target
            assert header_values(headers, "Location") == [location], target
            assert header_values(headers, "Set-Cookie") == [COOKIE_LINE], target


def test_redirect_location_is_built_from_the_matched_route() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        for target in (
            "//evil.example/?token=" + TOKEN,
            "/%0d%0aSet-Cookie:%20x=1?token=" + TOKEN,
        ):
            status, headers, _body = parse_response(
                drive(handler, request_bytes("GET", target, token=None))
            )
            assert status == 303, target
            assert header_values(headers, "Location") == ["/"], target
            assert len(header_values(headers, "Set-Cookie")) == 1, target


# ---------------------------------------------------------------------------------------------
# D89-07: the security headers; the access log
# ---------------------------------------------------------------------------------------------


def test_every_response_carries_the_security_headers() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        for label, raw, expected in _header_cases():
            sent = drive(handler, raw)
            status, headers, body = parse_response(sent)
            assert status == expected, label
            assert sent.startswith(f"HTTP/1.0 {expected} ".encode("ascii")), label
            for name, value in server.SECURITY_HEADERS:
                assert header_values(headers, name) == [value], (label, name)
            assert header_values(headers, "Server") == [server.SERVER_NAME], label
            if label == "new_review":
                assert header_values(headers, "Content-Type") == ["text/html; charset=utf-8"]
            if label == "stylesheet":
                assert header_values(headers, "Content-Type") == ["text/css; charset=utf-8"]
                assert body == pages.STYLESHEET


def test_no_route_writes_to_stdout_or_logs_the_token() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        for label, raw, _expected in _header_cases():
            _sent, logged = drive_logged(handler, raw)
            assert logged != "", label
            for needle in (TOKEN, "/static", "evil", "GARBAGE", "8080", "127.0.0.1"):
                assert needle not in logged, (label, needle)


# ---------------------------------------------------------------------------------------------
# Body limits and the Origin rule (agent picks 5 and 6)
# ---------------------------------------------------------------------------------------------


def test_an_oversized_or_malformed_body_is_refused() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        cookie = f"Cookie: {server.COOKIE_NAME}={TOKEN}"
        no_length = (
            "POST / HTTP/1.1\r\nHost: " + HOST + "\r\n" + cookie + "\r\n"
            "Content-Type: " + server.FORM_CONTENT_TYPE + "\r\n\r\n"
        ).encode("latin-1")
        cases = (
            (
                request_bytes("POST", "/", headers=(("Content-Length", "9000"),)),
                413,
                pages.CONSOLE_BODY_TOO_LARGE,
            ),
            (no_length, 400, pages.CONSOLE_FORM_INVALID),
            (
                request_bytes("POST", "/", headers=(("Content-Length", "x"),)),
                400,
                pages.CONSOLE_FORM_INVALID,
            ),
            (
                request_bytes(
                    "POST", "/", headers=(("Content-Length", "0"), ("Content-Length", "0"))
                ),
                400,
                pages.CONSOLE_FORM_INVALID,
            ),
            (
                request_bytes("POST", "/", headers=(("Transfer-Encoding", "chunked"),)),
                400,
                pages.CONSOLE_FORM_INVALID,
            ),
            (
                request_bytes("POST", "/", body=b"a=b&c", content_type="text/plain"),
                400,
                pages.CONSOLE_FORM_INVALID,
            ),
        )
        for raw, expected, code in cases:
            status, _headers, body = parse_response(drive(handler, raw))
            assert status == expected, raw
            assert code.encode("ascii") in body, raw


def test_a_post_from_a_foreign_origin_is_refused() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        for origin in ("http://evil.example", "null"):
            raw = request_bytes("POST", "/", headers=(("Origin", origin),))
            status, _headers, body = parse_response(drive(handler, raw))
            assert status == 403, origin
            assert pages.CONSOLE_ORIGIN_REFUSED.encode("ascii") in body, origin
        raw = request_bytes("POST", "/", headers=(("Origin", "http://127.0.0.1:8080"),))
        status, _headers, body = parse_response(drive(handler, raw))
        assert status == 405
        assert pages.CONSOLE_METHOD_REFUSED.encode("ascii") in body


def test_the_new_review_screen_is_served_behind_the_token() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        status, _headers, body = parse_response(drive(handler, request_bytes("GET", "/")))
        assert status == 200
        assert body == pages.render_new_review().encode("utf-8")


# ---------------------------------------------------------------------------------------------
# RCSRV-01: main, by AST only; the launch arguments, line and token
# ---------------------------------------------------------------------------------------------


def _called_name(call: ast.Call) -> str | None:
    if isinstance(call.func, ast.Name):
        return call.func.id
    if isinstance(call.func, ast.Attribute):
        return call.func.attr
    return None


def _is_stdout_write(call: ast.Call) -> bool:
    func = call.func
    return (
        isinstance(func, ast.Attribute)
        and func.attr == "write"
        and isinstance(func.value, ast.Attribute)
        and func.value.attr == "stdout"
        and isinstance(func.value.value, ast.Name)
        and func.value.value.id == "sys"
    )


def test_the_server_module_defines_main_and_a_main_guard() -> None:
    tree = ast.parse(SERVER_SOURCE.read_text(encoding="utf-8"))
    mains = [
        node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "main"
    ]
    assert len(mains) == 1
    main = mains[0]
    assert [argument.arg for argument in main.args.args] == ["argv"]
    guard = ast.dump(ast.parse('if __name__ == "__main__":\n    pass\n').body[0].test)
    guards = [
        node for node in tree.body if isinstance(node, ast.If) and ast.dump(node.test) == guard
    ]
    assert len(guards) == 1
    expected_body = ast.dump(ast.parse("raise SystemExit(main(sys.argv[1:]))").body[0])
    assert [ast.dump(statement) for statement in guards[0].body] == [expected_body]

    called_in_main = {_called_name(node) for node in ast.walk(main) if isinstance(node, ast.Call)}
    for name in (
        "parse_arguments",
        "bind_address",
        "open_workspace",
        "new_token",
        "make_handler",
        "ThreadingHTTPServer",
        "launch_line",
        "serve_forever",
        "server_close",
    ):
        assert name in called_in_main, name

    all_writes = [
        node for node in ast.walk(tree) if isinstance(node, ast.Call) and _is_stdout_write(node)
    ]
    main_writes = [
        node for node in ast.walk(main) if isinstance(node, ast.Call) and _is_stdout_write(node)
    ]
    assert len(all_writes) == 1
    assert len(main_writes) == 1

    banned_calls = {"print", "open", "getattr", "setattr", "hasattr", "vars", "locals", "globals"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, node.func.id
    banned_imports = {"argparse", "hmac", "os", "socket", "subprocess"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] not in banned_imports, alias.name
        elif isinstance(node, ast.ImportFrom) and node.module is not None:
            assert node.module.split(".")[0] not in banned_imports, node.module


def test_the_launch_arguments_line_and_token() -> None:
    assert server.parse_arguments(["--workspace", "C:\\x\\ws"]) == ("C:\\x\\ws", 0)
    assert server.parse_arguments(["--workspace", "C:\\x\\ws", "--port", "8080"]) == (
        "C:\\x\\ws",
        8080,
    )
    assert server.parse_arguments(["--port", "8080", "--workspace", "C:\\x\\ws"]) == (
        "C:\\x\\ws",
        8080,
    )
    for argv in (
        [],
        ["--port", "8080"],
        ["--workspace"],
        ["--workspace", "a", "--workspace", "b"],
        ["--workspace", "a", "--port", "x"],
        ["--workspace", "a", "--port", "-1"],
        ["--workspace", "a", "--port", "65536"],
        ["--workspace", "a", "--host", "0.0.0.0"],
    ):
        assert server.parse_arguments(argv) is None, argv
    assert server.launch_line(54321, "abc") == "http://127.0.0.1:54321/?token=abc"
    first = server.new_token()
    second = server.new_token()
    assert len(first) >= 43
    assert first != second
    # R89-P2: secrets.compare_digest is hmac.compare_digest.
    assert secrets.compare_digest is hmac.compare_digest
    assert server.token_matches(TOKEN, TOKEN) is True
    assert server.token_matches(TOKEN, "U" * 43) is False
    assert server.token_matches(None, TOKEN) is False
