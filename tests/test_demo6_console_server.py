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

Phase 89 plan 05 adds 14 review-route tests (agent picks (Q8), not rulings, by name):
* RCPREP-01 (D89-10): create by POST, the Target screen, field errors beside the field.
* RCPREP-02 (D89-11): the Review Plan with the 21 controls and no choice.
* D89-13: approval and start are separate POSTs; a start needs an approval; a busy start.
* D89-08, D89-12: the malformed-envelope result and the result page after a restart.
* RCSRV-03 (D89-07): record values escaped; no GET changes the workspace; whitelisted forms;
  unknown ids refused without echo; method mismatches refused.
`entry.main` is replaced only through `monkeypatch.setattr(entry, "main", stub)`.

Reproduction (never a bare interpreter name, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo6_console_server.py
"""

from __future__ import annotations

import ast
import contextlib
import hmac
import io
import json
import re
import secrets
import sys
import tempfile
from datetime import UTC, datetime
from pathlib import Path
from typing import Final
from urllib.parse import quote, urlencode

import pytest
from test_run_service_authorization import TARGET, TARGET_COMMIT

from hayes_verify import demo6_console as console
from hayes_verify import demo6_console_pages as pages
from hayes_verify import demo6_console_records as records
from hayes_verify import demo6_console_server as server
from hayes_verify import run_service_entry as entry
from hayes_verify import run_service_request as request_contract

PORT: Final[int] = 8080
HOST: Final[str] = "127.0.0.1:8080"
TOKEN: Final[str] = "T" * 43
COOKIE_PAIR_NAME: Final[str] = "hv_console_token_8080"
PLANT: Final[str] = "<script>alert(1)</script>\"'&"
CLIENT: Final[tuple[str, int]] = ("127.0.0.1", 50000)
SERVER_SOURCE: Final[Path] = Path(server.__file__)
REVIEW_ID: Final[str] = "REVIEW-20261216T101500-0A1B2C3D"
COOKIE_LINE: Final[str] = COOKIE_PAIR_NAME + "=" + TOKEN + "; HttpOnly; SameSite=Strict; Path=/"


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
    origin: str | None = "",
) -> bytes:
    """An HTTP/1.1 request. A POST gets Content-Type and, unless a Content-Length or
    Transfer-Encoding header is given, a Content-Length of the body.

    Phase 90 plan 01 (D90-01): a POST also gets an Origin header. The default `origin=""` sends
    `Origin: http://<host>` when `host` is not None and `headers` holds neither Origin nor
    Sec-Fetch-Site; `origin=None` sends none; any other string is sent as the Origin value."""
    lines = [f"{method} {target} HTTP/1.1"]
    if host is not None:
        lines.append(f"Host: {host}")
    if token is not None:
        lines.append(f"Cookie: {COOKIE_PAIR_NAME}={token}")
    given = {name.lower() for name, _value in headers}
    if method == "POST":
        if content_type is not None:
            lines.append(f"Content-Type: {content_type}")
        if not given & {"content-length", "transfer-encoding"}:
            lines.append(f"Content-Length: {len(body)}")
        if origin:
            lines.append(f"Origin: {origin}")
        elif origin == "" and host is not None and not given & {"origin", "sec-fetch-site"}:
            lines.append(f"Origin: http://{host}")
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
        cookie = f"Cookie: {COOKIE_PAIR_NAME}={TOKEN}"
        no_length = (
            "POST / HTTP/1.1\r\nHost: " + HOST + "\r\n" + cookie + "\r\n"
            "Origin: http://" + HOST + "\r\n"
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
        "_ConsoleServer",
        "launch_line",
        "serve_forever",
        "server_close",
    ):
        assert name in called_in_main, name
    assert issubclass(server._ConsoleServer, server.ThreadingHTTPServer)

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
        ["--workspace", "a", "--port", "80"],
        ["--workspace", "a", "--port", "00080"],
    ):
        assert server.parse_arguments(argv) is None, argv
    # D90-04 / CR89-IN-03: only port 80 (any spelling) is refused; browsers omit :80 from Host.
    assert server.parse_arguments(["--workspace", "a", "--port", "08080"]) == ("a", 8080)
    assert server.parse_arguments(["--workspace", "a", "--port", "0"]) == ("a", 0)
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


# ---------------------------------------------------------------------------------------------
# Phase 89 plan 05: the review routes
# ---------------------------------------------------------------------------------------------

REVIEW_FORM: Final[dict[str, str]] = {
    "target_repository": TARGET,
    "commit_sha": TARGET_COMMIT,
    "corpus": "clean",
}
APPROVER: Final[str] = "Ada Lovelace"
UNKNOWN_REVIEW_ID: Final[str] = "REVIEW-20991231T235959-FFFFFFFF"


class _StubMain:
    """A recording stand-in for `entry.main` (the 88 core form): it records the argv, writes one
    canned envelope line and returns 0. It executes nothing."""

    def __init__(self) -> None:
        self.calls: list[list[str]] = []

    def __call__(self, argv):
        self.calls.append(list(argv))
        sys.stdout.write(json.dumps({key: None for key in entry.ENVELOPE_KEYS}) + "\n")
        return 0


class _MalformedMain:
    """A stand-in for `entry.main` whose capture is not an envelope; it returns 7."""

    def __call__(self, argv):
        sys.stdout.write("not an envelope")
        return 7


def form(**fields: str) -> bytes:
    return urlencode(fields).encode("ascii")


def post(handler, path: str, fields: dict[str, str] | None = None, *, body: bytes | None = None):
    if body is not None:
        sent = body
    elif fields is not None:
        sent = form(**fields)
    else:
        sent = b""
    return parse_response(drive(handler, request_bytes("POST", path, body=sent)))


def get(handler, path: str):
    return parse_response(drive(handler, request_bytes("GET", path)))


def location(headers: list[tuple[str, str]]) -> str:
    values = header_values(headers, "Location")
    assert len(values) == 1
    return values[0]


def listing(ws: console.Workspace) -> list[str]:
    """Every file and directory under the workspace root, as sorted relative paths."""
    return sorted(path.relative_to(ws.root).as_posix() for path in ws.root.rglob("*"))


def _review_path(review_id: str, action: str = "") -> str:
    return "/reviews/" + review_id + ("/" + action if action else "")


def _core_review(ws: console.Workspace) -> str:
    created = console.create_review(
        ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus="clean"
    )
    assert created.code == records.CONSOLE_OK
    return created.value["review_id"]


def _core_approved(ws: console.Workspace, approver: str = APPROVER) -> str:
    review_id = _core_review(ws)
    approved = console.approve_review(ws, review_id, approver=approver)
    assert approved.code == records.CONSOLE_OK
    return review_id


def _planted_surrogate_review(ws: console.Workspace) -> str:
    """CR91-WR-01 (D92-01): a created review whose approval file is planted by hand with an
    approver holding a lone surrogate (U+D800); `records.record_bytes` writes `\\ud800`."""
    created = console.create_review(
        ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus="clean"
    )
    assert created.code == records.CONSOLE_OK
    review = created.value
    approval = records.build_approval(
        approver="Ada" + chr(0xD800),
        approved_at=records.instant_text(datetime.now(UTC)),
        review_id=review["review_id"],
        authorization_id=review["authorization_id"],
    )
    path = ws.reviews / review["review_id"] / console.APPROVAL_FILE_NAME
    path.write_bytes(records.record_bytes(approval))
    return review["review_id"]


def _get_outcome(handler, path: str):
    """The parsed response of a GET, or the raised exception's type name, so a crash of the
    handler is a value a test compares, never an error of the test itself."""
    try:
        return get(handler, path)
    except Exception as error:  # noqa: BLE001 -- the crash is the compared outcome
        return type(error).__name__


def test_a_planted_lone_surrogate_approval_is_refused_not_a_dropped_connection() -> None:
    """CR91-WR-01 (D92-01): the Authorization page of a review whose stored approval holds a
    lone surrogate answers a coded 409 CONSOLE_APPROVAL_INVALID page; before the fix `_html`
    raised UnicodeEncodeError and the connection was dropped."""
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _planted_surrogate_review(ws)
        outcome = _get_outcome(handler, _review_path(review_id, "authorize"))
        assert type(outcome) is tuple, outcome
        status, _headers, body = outcome
        assert status == 409
        assert records.CONSOLE_APPROVAL_INVALID.encode("ascii") in body
        assert b"\\ud800" not in body
        assert chr(0xD800).encode("utf-8", "surrogatepass") not in body


def test_a_held_result_for_another_run_id_is_not_shown(capsys) -> None:
    """CR91-WR-02 (D92-04): `_held_result_path` names only a held start result whose run id is
    the one asked for, the latest such review winning; a run id no held result names gives None,
    and an entry that is not a 3-tuple is ignored. Two in-memory mutants (first held regardless
    of run id; the filter without its run-id equality) fail the unheld expectation."""
    run_a = "SVC-" + "a" * 64
    run_b = "SVC-" + "b" * 64
    run_c = "SVC-" + "c" * 64
    unheld = "SVC-" + "d" * 64
    review = "REVIEW-20261219T100000-0000000"
    answered = records.CONSOLE_RUN_ANSWERED
    with tempfile.TemporaryDirectory() as base:
        _handler, _ws, state = bound(base)
        state.results = {
            review + "A": (answered, 0, run_a),
            review + "B": (answered, 0, run_b),
            review + "C": (answered, 0, run_a),
            review + "D": (answered, 0),
            review + "E": [answered, 0, run_c],
            review + "F": (answered, 0, run_c, "extra"),
        }
        assert server._held_result_path(state, run_b) == server.route_path("result", review + "B")
        assert server._held_result_path(state, run_a) == server.route_path("result", review + "C")
        assert server._held_result_path(state, unheld) is None
        assert server._held_result_path(state, run_c) is None

        def unfiltered(state, run_id):
            with state.results_lock:
                held = [
                    review_id
                    for review_id, outcome in state.results.items()
                    if type(outcome) is tuple and len(outcome) == 3
                ]
            if not held:
                return None
            return server.route_path("result", held[-1])

        def first_held(state, run_id):
            return server.route_path("result", next(iter(state.results)))

        mutants = (("held_result_first_held", first_held), ("held_result_unfiltered", unfiltered))
        for label, mutant in mutants:
            with pytest.raises(AssertionError):
                assert mutant(state, unheld) is None
            _red(capsys, label)


def test_a_review_is_created_by_post_and_shown_on_the_target_screen() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        status, headers, _body = post(handler, "/reviews", REVIEW_FORM)
        assert status == 303
        target = location(headers)
        found = re.fullmatch("/reviews/(" + records.REVIEW_ID_PATTERN + ")", target)
        assert found is not None, target
        status, _headers, body = get(handler, target)
        assert status == 200
        text = body.decode("utf-8")
        for needle in (
            TARGET,
            TARGET_COMMIT,
            pages.PACKAGE_KIND,
            pages.escape(pages.FIXTURE_LABEL),
            pages.escape(pages.FIXTURE_CORPUS_NOTICE),
        ):
            assert needle in text, needle
        assert console.read_review(ws, found.group(1)).code == records.CONSOLE_OK


def test_a_bad_target_or_commit_shows_a_field_error_beside_the_field() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        cases = (
            (
                dict(REVIEW_FORM, target_repository=TARGET + ".git"),
                pages.TARGET_FIELD_ERROR,
                'id="target_repository-error"',
            ),
            (
                dict(REVIEW_FORM, commit_sha="ABC"),
                pages.COMMIT_FIELD_ERROR,
                'id="commit_sha-error"',
            ),
        )
        for fields, error, anchor in cases:
            before = listing(ws)
            status, _headers, body = post(handler, "/reviews", fields)
            assert status == 422, fields
            text = body.decode("utf-8")
            assert pages.escape(error) in text, fields
            assert anchor in text, fields
            assert listing(ws) == before, fields


def test_the_review_plan_is_served_with_the_21_controls_and_no_choice() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        status, headers, _body = post(handler, "/reviews", REVIEW_FORM)
        assert status == 303
        status, _headers, body = get(handler, location(headers) + "/plan")
        assert status == 200
        text = body.decode("utf-8")
        assert len(request_contract.APPROVED_CONTROL_IDS) == 21
        for control_id in request_contract.APPROVED_CONTROL_IDS:
            assert control_id in text, control_id
        assert request_contract.APPROVED_PROFILE_DIGEST in text
        assert request_contract.CONFIRMED_EMS_COMMIT in text
        for needle in ("<form", "<input", "<select"):
            assert needle not in text, needle


def test_approve_and_start_are_separate_posts(monkeypatch) -> None:
    stub = _StubMain()
    monkeypatch.setattr(entry, "main", stub)
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_review(ws)
        status, _headers, body = get(handler, _review_path(review_id, "authorize"))
        assert status == 200
        text = body.decode("utf-8")
        approve_action = 'action="' + _review_path(review_id, "approve") + '"'
        start_action = 'action="' + _review_path(review_id, "start") + '"'
        assert text.count("<form") == 2
        assert approve_action in text
        assert start_action in text
        status, headers, _body = post(
            handler, _review_path(review_id, "approve"), {"approver": APPROVER}
        )
        assert status == 303
        assert location(headers) == _review_path(review_id, "authorize")
        assert stub.calls == []
        status, _headers, body = get(handler, _review_path(review_id, "authorize"))
        assert status == 200
        text = body.decode("utf-8")
        assert APPROVER in text
        assert approve_action not in text
        status, headers, _body = post(handler, _review_path(review_id, "start"))
        assert status == 303
        assert location(headers) == _review_path(review_id, "result")
        assert len(stub.calls) == 1
        status, _headers, body = get(handler, _review_path(review_id, "result"))
        assert status == 200
        assert records.CONSOLE_RUN_ANSWERED in body.decode("utf-8")


def test_start_without_an_approval_is_refused_over_http(monkeypatch) -> None:
    stub = _StubMain()
    monkeypatch.setattr(entry, "main", stub)
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_review(ws)
        status, _headers, body = post(handler, _review_path(review_id, "start"))
        assert status == 409
        assert records.CONSOLE_APPROVAL_MISSING in body.decode("utf-8")
        assert stub.calls == []


def test_no_get_changes_state() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_approved(ws)
        before = listing(ws)
        paths = (
            "/",
            _review_path(review_id),
            _review_path(review_id, "plan"),
            _review_path(review_id, "authorize"),
            _review_path(review_id, "result"),
            server.STYLESHEET_PATH,
            _review_path(UNKNOWN_REVIEW_ID),
        )
        statuses = [get(handler, path)[0] for path in paths]
        assert statuses == [200, 200, 200, 200, 200, 200, 404]
        assert listing(ws) == before


def test_a_start_during_a_start_renders_the_busy_refusal(monkeypatch) -> None:
    stub = _StubMain()
    monkeypatch.setattr(entry, "main", stub)
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_approved(ws)
        console._START_LOCK.acquire()
        try:
            status, _headers, body = post(handler, _review_path(review_id, "start"))
            assert status == 409
            assert records.CONSOLE_BUSY in body.decode("utf-8")
            assert stub.calls == []
        finally:
            console._START_LOCK.release()


def test_the_malformed_envelope_page_shows_the_exit_code(monkeypatch) -> None:
    monkeypatch.setattr(entry, "main", _MalformedMain())
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_approved(ws)
        status, headers, _body = post(handler, _review_path(review_id, "start"))
        assert status == 303
        assert location(headers) == _review_path(review_id, "result")
        status, _headers, body = get(handler, _review_path(review_id, "result"))
        assert status == 200
        text = body.decode("utf-8")
        assert records.CONSOLE_ENVELOPE_MALFORMED in text
        assert ">7<" in text
        assert pages.escape(pages.RUN_LISTING_POINTER) in text
        assert "not an envelope" not in text


def test_the_result_page_after_a_restart_says_no_result_in_this_launch() -> None:
    with tempfile.TemporaryDirectory() as base:
        _handler, ws, _state = bound(base)
        review_id = _core_approved(ws)
        restarted = server.ConsoleState(ws, TOKEN)
        restarted.port = PORT
        fresh = server.make_handler(restarted)
        status, _headers, body = get(fresh, _review_path(review_id, "result"))
        assert status == 200
        text = body.decode("utf-8")
        assert pages.escape(pages.NO_RESULT_TEXT) in text
        assert pages.escape(pages.RUN_LISTING_POINTER) in text


def test_console_escapes_every_record_value() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_approved(ws, approver=PLANT)
        status, _headers, body = get(handler, _review_path(review_id, "authorize"))
        assert status == 200
        text = body.decode("utf-8")
        assert pages.escape(PLANT) in text
        assert PLANT not in text
        status, _headers, body = post(
            handler, "/reviews", dict(REVIEW_FORM, target_repository=PLANT)
        )
        assert status == 422
        text = body.decode("utf-8")
        assert pages.escape(PLANT) in text
        assert PLANT not in text


def test_a_form_with_unknown_duplicate_or_non_ascii_fields_is_refused() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_approved(ws)
        before = sorted(child.name for child in ws.reviews.iterdir())
        status, _headers, body = post(handler, "/reviews", dict(REVIEW_FORM, extra="1"))
        assert status == 400
        assert pages.CONSOLE_FORM_INVALID in body.decode("utf-8")
        without_corpus = {key: value for key, value in REVIEW_FORM.items() if key != "corpus"}
        cases = (
            ("/reviews", form(**REVIEW_FORM) + b"&corpus=clean"),
            ("/reviews", form(**without_corpus)),
            ("/reviews", form(**without_corpus) + b"&corpus=%FF"),
            (_review_path(review_id, "start"), form(x="1")),
        )
        for path, raw in cases:
            status, _headers, body = post(handler, path, body=raw)
            assert status == 400, raw
            assert pages.CONSOLE_FORM_INVALID in body.decode("utf-8"), raw
        status, _headers, body = post(
            handler, "/reviews", body=form(**without_corpus) + b"&corpus=%C3%A9"
        )
        assert status == 422
        assert pages.escape(pages.CORPUS_FIELD_ERROR) in body.decode("utf-8")
        assert sorted(child.name for child in ws.reviews.iterdir()) == before


def test_an_unknown_review_id_is_refused_without_echo() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        status, _headers, body = get(handler, _review_path(UNKNOWN_REVIEW_ID))
        assert status == 404
        text = body.decode("utf-8")
        assert records.CONSOLE_REVIEW_UNKNOWN in text
        assert UNKNOWN_REVIEW_ID not in text
        for path in ("/reviews/REVIEW-x", "/reviews/" + quote(PLANT, safe="")):
            status, _headers, body = get(handler, path)
            assert status == 404, path
            text = body.decode("utf-8")
            assert pages.CONSOLE_ROUTE_UNKNOWN in text, path
            for needle in (PLANT, pages.escape(PLANT), quote(PLANT, safe=""), "REVIEW-x"):
                assert needle not in text, (path, needle)


def test_get_on_a_post_route_and_post_on_a_get_route_are_refused() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_review(ws)
        for path in (
            _review_path(review_id, "approve"),
            _review_path(review_id, "start"),
            "/reviews",
        ):
            status, _headers, body = get(handler, path)
            assert status == 405, path
            assert pages.CONSOLE_METHOD_REFUSED in body.decode("utf-8"), path
        for action in ("plan", "authorize", "result"):
            status, _headers, body = post(handler, _review_path(review_id, action))
            assert status == 405, action
            assert pages.CONSOLE_METHOD_REFUSED in body.decode("utf-8"), action


def test_a_blank_approver_shows_a_field_error_beside_the_field() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_review(ws)
        status, _headers, body = post(handler, _review_path(review_id, "approve"), {"approver": ""})
        assert status == 422
        text = body.decode("utf-8")
        assert pages.escape(pages.APPROVER_FIELD_ERROR) in text
        assert 'id="approver-error"' in text
        read = console.read_review(ws, review_id)
        assert read.code == records.CONSOLE_OK
        assert read.value[1] is None


def test_an_approver_with_a_control_or_format_character_shows_a_field_error() -> None:
    """D90-03 (CR89G-IN-02, R90-P1): a Cc or Cf approver is a field error beside the input, and
    the refused value is not echoed back (agent pick (Q8))."""
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_review(ws)
        path = _review_path(review_id, "approve")
        for sent in (b"approver=Ada%E2%80%8BLovelace", b"approver=%01"):
            status, _headers, body = post(handler, path, body=sent)
            assert status == 422, sent
            text = body.decode("utf-8")
            assert pages.escape(pages.APPROVER_CHARACTER_ERROR) in text
            assert 'id="approver-error"' in text
            assert "\u200b" not in text
            assert "\x01" not in text
            read = console.read_review(ws, review_id)
            assert read.code == records.CONSOLE_OK
            assert read.value[1] is None


# ---------------------------------------------------------------------------------------------
# Phase 89 plan 06: CR89-WR-01..05 (agent picks (Q8), not rulings)
# ---------------------------------------------------------------------------------------------


def _with_cookie(method: str, target: str, *cookie_values: str, host: str = HOST) -> bytes:
    """A request carrying exactly the given Cookie header values and no helper cookie."""
    return request_bytes(
        method, target, host=host, token=None, headers=tuple(("Cookie", v) for v in cookie_values)
    )


def _corrupt_pinned_copy(ws: console.Workspace) -> None:
    copy = ws.sandbox.joinpath(*entry.PINNED_APPLICABILITY_RELATIVE_PATH.split("/"))
    copy.write_bytes(b"not json")


def test_the_cookie_name_carries_the_bound_port() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        status, headers, _body = parse_response(
            drive(handler, request_bytes("GET", "/?token=" + TOKEN, token=None))
        )
        assert status == 303
        assert header_values(headers, "Set-Cookie") == [
            COOKIE_PAIR_NAME + "=" + TOKEN + "; HttpOnly; SameSite=Strict; Path=/"
        ]
        assert _status(handler, _with_cookie("GET", "/", COOKIE_PAIR_NAME + "=" + TOKEN)) == 200
        status, _headers, body = parse_response(
            drive(handler, _with_cookie("GET", "/", "hv_console_token=" + TOKEN))
        )
        assert status == 403
        assert pages.CONSOLE_TOKEN_REFUSED in body.decode("utf-8")


def test_two_consoles_on_different_ports_keep_separate_cookies() -> None:
    token_b = "U" * 43
    host_b = "127.0.0.1:8081"
    with tempfile.TemporaryDirectory() as base_a, tempfile.TemporaryDirectory() as base_b:
        handler_a, _ws_a, _state_a = bound(base_a)
        opened = console.open_workspace(str(Path(base_b) / "ws"))
        assert opened.code == records.CONSOLE_OK
        state_b = server.ConsoleState(opened.value, token_b)
        state_b.port = 8081
        handler_b = server.make_handler(state_b)
        status, headers_a, _body = parse_response(
            drive(handler_a, request_bytes("GET", "/?token=" + TOKEN, token=None))
        )
        assert status == 303
        status, headers_b, _body = parse_response(
            drive(handler_b, request_bytes("GET", "/?token=" + token_b, host=host_b, token=None))
        )
        assert status == 303
        names = [
            header_values(headers, "Set-Cookie")[0].partition("=")[0]
            for headers in (headers_a, headers_b)
        ]
        assert names == ["hv_console_token_8080", "hv_console_token_8081"]
        pair_a = "hv_console_token_8080=" + TOKEN
        pair_b = "hv_console_token_8081=" + token_b
        both = pair_a + "; " + pair_b
        assert _status(handler_a, _with_cookie("GET", "/", both)) == 200
        assert _status(handler_b, _with_cookie("GET", "/", both, host=host_b)) == 200
        assert _status(handler_a, _with_cookie("GET", "/", pair_b)) == 403
        assert _status(handler_b, _with_cookie("GET", "/", pair_a, host=host_b)) == 403


def test_a_foreign_cookie_does_not_hide_the_console_cookie() -> None:
    pair = COOKIE_PAIR_NAME + "=" + TOKEN
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        for value in (
            'other={"a": 1}; ' + pair,
            "other=a b; " + pair,
            "path=/; " + pair,
            "theme=dark;" + pair,
        ):
            assert _status(handler, _with_cookie("GET", "/", value)) == 200, value


COOKIE_PAIR: Final[str] = COOKIE_PAIR_NAME + "=" + TOKEN
# Phase 90 plan 01 (D90-02, CR89G-WR-02) adds the reviewer's three cases: two Cookie headers
# with one console pair, the upper-cased name alone, and an upper-cased junk pair before the real
# pair (accepted). Shared with `_cookie_case_problems`.
COOKIE_REFUSED_CASES: Final[tuple[tuple[str, ...], ...]] = (
    (COOKIE_PAIR + "; " + COOKIE_PAIR,),
    (COOKIE_PAIR_NAME + "=",),
    (COOKIE_PAIR_NAME,),
    ("hv_console_token_80800=" + TOKEN,),
    ("x" + COOKIE_PAIR,),
    (COOKIE_PAIR, COOKIE_PAIR),
    (COOKIE_PAIR, "theme=dark"),
    (COOKIE_PAIR_NAME.upper() + "=" + TOKEN,),
)
COOKIE_ACCEPTED_CASES: Final[tuple[tuple[str, ...], ...]] = (
    (COOKIE_PAIR,),
    (COOKIE_PAIR_NAME.upper() + "=junk; " + COOKIE_PAIR,),
)


def _cookie_case_problems(handler) -> list[str]:
    """One line per cookie case whose status differs: refused cases expect 403, accepted 200."""
    problems: list[str] = []
    for expected, cases in ((403, COOKIE_REFUSED_CASES), (200, COOKIE_ACCEPTED_CASES)):
        for values in cases:
            status = _status(handler, _with_cookie("GET", "/", *values))
            if status != expected:
                problems.append(f"{values!r}: {status} != {expected}")
    return problems


def test_exactly_one_exact_name_cookie_pair_counts() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        for values in COOKIE_REFUSED_CASES:
            status, _headers, body = parse_response(
                drive(handler, _with_cookie("GET", "/", *values))
            )
            assert status == 403, values
            assert pages.CONSOLE_TOKEN_REFUSED in body.decode("utf-8"), values
        for values in COOKIE_ACCEPTED_CASES:
            assert _status(handler, _with_cookie("GET", "/", *values)) == 200, values


def test_a_non_ascii_approver_round_trips_and_invalid_utf8_is_refused() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_review(ws)
        status, headers, _body = post(
            handler, _review_path(review_id, "approve"), body=b"approver=Jos%C3%A9"
        )
        assert status == 303
        assert location(headers) == _review_path(review_id, "authorize")
        read = console.read_review(ws, review_id)
        assert read.code == records.CONSOLE_OK
        assert read.value[1]["approver"] == "José"
        status, _headers, body = get(handler, _review_path(review_id, "authorize"))
        assert status == 200
        assert pages.escape("José").encode("utf-8") in body
        second = _core_review(ws)
        status, _headers, body = post(
            handler, _review_path(second, "approve"), body=b"approver=%FF"
        )
        assert status == 400
        assert pages.CONSOLE_FORM_INVALID in body.decode("utf-8")
        read = console.read_review(ws, second)
        assert read.code == records.CONSOLE_OK
        assert read.value[1] is None


def test_an_unreadable_package_kind_is_refused_and_claims_no_kind() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_review(ws)
        status, _headers, body = get(handler, _review_path(review_id))
        assert status == 200
        assert pages.PACKAGE_KIND in body.decode("utf-8")
        _corrupt_pinned_copy(ws)
        status, _headers, body = get(handler, _review_path(review_id))
        assert status == 500
        text = body.decode("utf-8")
        assert records.CONSOLE_STAGE_ERROR in text
        for needle in (
            "fixture package kind",
            "another kind",
            "no recognised package kind",
            "JSONDecodeError",
            "not json",
        ):
            assert needle not in text, needle


CASE_KEYS: Final[tuple[tuple[str, str], ...]] = (
    ("GET", "new_review"),
    ("GET", "stylesheet"),
    ("POST", "reviews"),
    ("GET", "target"),
    ("GET", "plan"),
    ("GET", "authorize"),
    ("POST", "approve"),
    ("POST", "start"),
    ("GET", "result"),
    ("GET", "runs"),
    ("GET", "run_status"),
    ("GET", "run_results"),
    ("GET", "control_detail"),
    ("GET", "run_export"),
    ("GET", "report_download"),
    ("GET", "results_download"),
)


def test_every_route_response_carries_the_security_headers(monkeypatch) -> None:
    assert set(CASE_KEYS) == set(server.ROUTES)
    monkeypatch.setattr(entry, "main", _StubMain())
    driven: list[tuple[str, str]] = []
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)

        def check(key: tuple[str, str], raw: bytes, expected: int) -> list[tuple[str, str]]:
            assert key in CASE_KEYS, key
            status, headers, _body = parse_response(drive(handler, raw))
            assert status == expected, (key, expected)
            for name, value in server.SECURITY_HEADERS:
                assert header_values(headers, name) == [value], (key, name)
            driven.append(key)
            return headers

        def path(key: tuple[str, str], review_id: object = None) -> str:
            return server.route_path(key[1], review_id)

        new_review, stylesheet, reviews, target, plan, authorize, approve, start, result = (
            CASE_KEYS[:9]
        )
        runs, run_status, run_results, control_detail = CASE_KEYS[9:13]
        run_export, report_download, results_download = CASE_KEYS[13:]
        check(new_review, request_bytes("GET", path(new_review)), 200)
        check(stylesheet, request_bytes("GET", path(stylesheet)), 200)
        headers = check(
            reviews, request_bytes("POST", path(reviews), body=form(**REVIEW_FORM)), 303
        )
        review_id = location(headers).rsplit("/", 1)[1]
        bad = dict(REVIEW_FORM, target_repository=TARGET + ".git")
        check(reviews, request_bytes("POST", path(reviews), body=form(**bad)), 422)
        extra = dict(REVIEW_FORM, extra="1")
        check(reviews, request_bytes("POST", path(reviews), body=form(**extra)), 400)
        check(target, request_bytes("GET", path(target, review_id)), 200)
        check(plan, request_bytes("GET", path(plan, review_id)), 200)
        check(authorize, request_bytes("GET", path(authorize, review_id)), 200)
        check(start, request_bytes("POST", path(start, review_id)), 409)
        blank = form(approver="")
        check(approve, request_bytes("POST", path(approve, review_id), body=blank), 422)
        named = form(approver=APPROVER)
        check(approve, request_bytes("POST", path(approve, review_id), body=named), 303)
        check(start, request_bytes("POST", path(start, review_id)), 303)
        check(result, request_bytes("GET", path(result, review_id)), 200)
        check(target, request_bytes("GET", path(target, UNKNOWN_REVIEW_ID)), 404)
        # Phase 90 plan 08: the inspection routes, over an absent well-formed run id.
        absent = "SVC-" + "a" * 64
        check(runs, request_bytes("GET", path(runs)), 200)
        check(run_status, request_bytes("GET", path(run_status, absent)), 404)
        check(run_results, request_bytes("GET", path(run_results, absent)), 404)
        detail = path(control_detail, (absent, "EMS-CTRL-001"))
        check(control_detail, request_bytes("GET", detail), 404)
        # Phase 90 plan 09: the export page and its two downloads, over the same absent run id.
        check(run_export, request_bytes("GET", path(run_export, absent)), 404)
        check(report_download, request_bytes("GET", path(report_download, absent)), 404)
        check(results_download, request_bytes("GET", path(results_download, absent)), 404)
        # CR89G-IN-04 (D92-06): a start 500, a result page after a malformed-envelope start,
        # and an approve 400 carry the headers too.

        def raising_main(argv):
            raise RuntimeError("planted start failure")

        monkeypatch.setattr(entry, "main", raising_main)
        failing = _core_approved(ws)
        check(start, request_bytes("POST", path(start, failing)), 500)
        monkeypatch.setattr(entry, "main", _MalformedMain())
        malformed = _core_approved(ws)
        headers = check(start, request_bytes("POST", path(start, malformed)), 303)
        assert location(headers) == path(result, malformed)
        check(result, request_bytes("GET", path(result, malformed)), 200)
        monkeypatch.setattr(entry, "main", _StubMain())
        unapproved = _core_review(ws)
        surplus = form(approver=APPROVER, extra="1")
        check(approve, request_bytes("POST", path(approve, unapproved), body=surplus), 400)
        _corrupt_pinned_copy(ws)
        check(target, request_bytes("GET", path(target, review_id)), 500)
    assert set(driven) == set(CASE_KEYS)


# ---------------------------------------------------------------------------------------------
# Phase 90 plan 01: the same-origin rule on every POST (D90-01, CR89G-WR-01) and the cookie
# parser's mutants (D90-02, CR89G-WR-02). Agent picks (Q8), not rulings: the five test names;
# when an Origin header is present it decides alone (Origin wins over Sec-Fetch-Site).
# ---------------------------------------------------------------------------------------------


def _origin_refused(handler, raw: bytes) -> bool:
    """Whether the request got the 403 origin refusal page."""
    status, _headers, body = parse_response(drive(handler, raw))
    return status == 403 and pages.CONSOLE_ORIGIN_REFUSED.encode("ascii") in body


def test_a_post_without_a_same_origin_signal_is_refused() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        before = listing(ws)
        raw = request_bytes("POST", "/reviews", body=form(**REVIEW_FORM), origin=None)
        status, _headers, body = parse_response(drive(handler, raw))
        assert status == 403
        assert pages.CONSOLE_ORIGIN_REFUSED.encode("ascii") in body
        assert listing(ws) == before
        review_id = _core_review(ws)
        raw = request_bytes(
            "POST", _review_path(review_id, "approve"), body=form(approver=APPROVER), origin=None
        )
        status, _headers, body = parse_response(drive(handler, raw))
        assert status == 403
        assert pages.CONSOLE_ORIGIN_REFUSED.encode("ascii") in body
        read = console.read_review(ws, review_id)
        assert read.code == records.CONSOLE_OK
        assert read.value[1] is None


def test_a_post_with_the_console_origin_or_same_origin_fetch_site_is_accepted() -> None:
    body = form(**REVIEW_FORM)
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        for raw in (
            request_bytes("POST", "/reviews", body=body, origin="http://127.0.0.1:8080"),
            request_bytes(
                "POST",
                "/reviews",
                body=body,
                host="localhost:8080",
                origin="http://localhost:8080",
            ),
            request_bytes(
                "POST",
                "/reviews",
                body=body,
                origin=None,
                headers=(("Sec-Fetch-Site", "same-origin"),),
            ),
        ):
            assert _status(handler, raw) == 303, raw
        assert len(list(ws.reviews.iterdir())) == 3


def test_a_foreign_origin_or_a_cross_site_fetch_is_refused() -> None:
    body = form(**REVIEW_FORM)
    own = "http://127.0.0.1:8080"
    cases: list[bytes] = [
        request_bytes("POST", "/reviews", body=body, origin=value)
        for value in (
            "http://evil.example",
            "null",
            "http://localhost:8080",
            "http://127.0.0.1:8081",
            "http://127.0.0.1:8080/",
        )
    ]
    cases.append(
        request_bytes(
            "POST", "/reviews", body=body, origin=None, headers=(("Origin", own), ("Origin", own))
        )
    )
    for site in ("cross-site", "same-site", "none"):
        cases.append(
            request_bytes(
                "POST", "/reviews", body=body, origin=None, headers=(("Sec-Fetch-Site", site),)
            )
        )
    cases.append(
        request_bytes(
            "POST",
            "/reviews",
            body=body,
            origin=None,
            headers=(("Sec-Fetch-Site", "same-origin"), ("Sec-Fetch-Site", "same-origin")),
        )
    )
    cases.append(
        request_bytes(
            "POST",
            "/reviews",
            body=body,
            origin="http://evil.example",
            headers=(("Sec-Fetch-Site", "same-origin"),),
        )
    )
    assert len(cases) == 11
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        for raw in cases:
            status, _headers, page = parse_response(drive(handler, raw))
            assert status == 403, raw
            assert pages.CONSOLE_ORIGIN_REFUSED.encode("ascii") in page, raw
            assert list(ws.reviews.iterdir()) == [], raw


def test_the_same_origin_rule_is_load_bearing(monkeypatch, capsys) -> None:
    body = form(**REVIEW_FORM)
    no_signal = request_bytes("POST", "/reviews", body=body, origin=None)
    foreign = request_bytes("POST", "/reviews", body=body, origin="http://evil.example")
    cross_site = request_bytes(
        "POST", "/reviews", body=body, origin=None, headers=(("Sec-Fetch-Site", "cross-site"),)
    )

    def allow(*_args) -> bool:
        return True

    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)

        def refused(raw: bytes) -> bool:
            return _origin_refused(handler, raw)

        assert refused(no_signal)
        assert refused(foreign)
        assert refused(cross_site)
        monkeypatch.setattr(server, "post_origin_allowed", allow)
        with pytest.raises(AssertionError):
            assert refused(no_signal)
        _red(capsys, "same_origin_rule")
        monkeypatch.undo()
        monkeypatch.setattr(server, "_origin_matches", allow)
        with pytest.raises(AssertionError):
            assert refused(foreign)
        _red(capsys, "same_origin_origin")
        monkeypatch.undo()
        monkeypatch.setattr(server, "_fetch_site_same_origin", allow)
        with pytest.raises(AssertionError):
            assert refused(cross_site)
        _red(capsys, "same_origin_fetch_site")
        monkeypatch.undo()
        assert refused(no_signal)
        assert refused(foreign)
        assert refused(cross_site)


# Phase 91 plan 08 (R91-W03/W04 Fail-fix): under Referrer-Policy no-referrer a browser sends
# Origin: null on a form POST, beside Sec-Fetch-Site: same-origin.
BROWSER_POST_HEADERS: Final[tuple[tuple[str, str], ...]] = (
    ("Origin", "null"),
    ("Sec-Fetch-Site", "same-origin"),
)


def test_a_browser_post_with_a_null_origin_and_a_same_origin_fetch_site_is_accepted(
    monkeypatch,
) -> None:
    stub = _StubMain()
    monkeypatch.setattr(entry, "main", stub)
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        raw = request_bytes(
            "POST",
            "/reviews",
            body=form(**REVIEW_FORM),
            origin=None,
            headers=BROWSER_POST_HEADERS,
        )
        assert raw.count(b"\r\nOrigin: null\r\n") == 1
        assert raw.count(b"\r\nOrigin:") == 1
        assert raw.count(b"\r\nSec-Fetch-Site: same-origin\r\n") == 1
        assert raw.count(b"\r\nSec-Fetch-Site:") == 1
        status, headers, _body = parse_response(drive(handler, raw))
        assert status == 303
        assert location(headers).startswith("/reviews/REVIEW-")
        reviews = list(ws.reviews.iterdir())
        assert len(reviews) == 1
        review_id = location(headers).split("/")[2]
        raw = request_bytes(
            "POST",
            _review_path(review_id, "approve"),
            body=form(approver=APPROVER),
            origin=None,
            headers=BROWSER_POST_HEADERS,
        )
        status, headers, _body = parse_response(drive(handler, raw))
        assert status == 303
        assert location(headers) == _review_path(review_id, "authorize")
        assert stub.calls == []
        raw = request_bytes(
            "POST", _review_path(review_id, "start"), origin=None, headers=BROWSER_POST_HEADERS
        )
        status, headers, _body = parse_response(drive(handler, raw))
        assert status == 303
        assert location(headers) == _review_path(review_id, "result")
        assert len(stub.calls) == 1


def test_a_null_origin_without_one_same_origin_fetch_site_is_refused() -> None:
    body = form(**REVIEW_FORM)
    null = ("Origin", "null")
    same = ("Sec-Fetch-Site", "same-origin")
    cases: list[tuple[tuple[str, str], ...]] = [
        (null,),
        (null, ("Sec-Fetch-Site", "cross-site")),
        (null, ("Sec-Fetch-Site", "same-site")),
        (null, ("Sec-Fetch-Site", "none")),
        (null, same, same),
        (null, null),
        (null, null, same),
    ]
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        for extra in cases:
            raw = request_bytes("POST", "/reviews", body=body, origin=None, headers=extra)
            status, _headers, page = parse_response(drive(handler, raw))
            assert status == 403, raw
            assert pages.CONSOLE_ORIGIN_REFUSED.encode("ascii") in page, raw
            assert list(ws.reviews.iterdir()) == [], raw


def test_the_cookie_parser_mutants_are_killed(monkeypatch, capsys) -> None:
    def casefold(values: list[str] | None, name: str) -> str | None:
        """cookie_token with a case-insensitive name match (the casefold mutant)."""
        if values is None or len(values) != 1:
            return None
        found: list[tuple[str, str]] = []
        for piece in values[0].split(";"):
            key, equals, value = piece.strip(" \t").partition("=")
            if key.casefold() == name.casefold():
                found.append((equals, value))
        if len(found) != 1:
            return None
        equals, value = found[0]
        if equals != "=" or value == "":
            return None
        return value

    def multi_header_join(values: list[str] | None, name: str) -> str | None:
        """cookie_token that joins several Cookie headers into one (the join mutant)."""
        if values is None or len(values) == 0:
            return None
        joined = "; ".join(values) if len(values) > 1 else values[0]
        found: list[tuple[str, str]] = []
        for piece in joined.split(";"):
            key, equals, value = piece.strip(" \t").partition("=")
            if key == name:
                found.append((equals, value))
        if len(found) != 1:
            return None
        equals, value = found[0]
        if equals != "=" or value == "":
            return None
        return value

    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        assert _cookie_case_problems(handler) == []
        for label, mutant in (
            ("cookie_casefold", casefold),
            ("cookie_multi_header_join", multi_header_join),
        ):
            monkeypatch.setattr(server, "cookie_token", mutant)
            with pytest.raises(AssertionError):
                assert _cookie_case_problems(handler) == []
            _red(capsys, label)
            monkeypatch.undo()
        assert _cookie_case_problems(handler) == []


# ---------------------------------------------------------------------------------------------
# Phase 90 plan 02: D90-04 server edges (CR89-IN-01..04) and CR89G-IN-05 (agent picks (Q8))
# ---------------------------------------------------------------------------------------------


def test_head_gets_no_body() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, _ws, _state = bound(base)
        status, headers, body = parse_response(drive(handler, request_bytes("HEAD", "/")))
        assert status == 501
        assert body == b""
        for name, value in server.SECURITY_HEADERS:
            assert header_values(headers, name) == [value], name
        assert len(header_values(headers, "Content-Length")) == 1


def test_a_405_carries_an_allow_header() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_review(ws)
        for method, path, allowed in (
            ("GET", "/reviews", ["POST"]),
            ("POST", _review_path(review_id, "plan"), ["GET"]),
            ("POST", "/", ["GET"]),
        ):
            if method == "GET":
                status, headers, body = get(handler, path)
            else:
                status, headers, body = post(handler, path)
            assert status == 405, path
            assert header_values(headers, "Allow") == allowed, path
            assert pages.CONSOLE_METHOD_REFUSED in body.decode("utf-8"), path


def test_a_bind_failure_is_coded_and_non_zero(monkeypatch) -> None:
    def raiser(*arguments, **keywords):
        raise OSError("planted bind failure")

    monkeypatch.setattr(server, "_ConsoleServer", raiser)
    with tempfile.TemporaryDirectory() as base:
        out = io.StringIO()
        err = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = server.main(["--workspace", str(Path(base) / "ws"), "--port", "0"])
            except OSError:
                code = None
    assert code == 2
    assert err.getvalue() == "console refused: CONSOLE_BIND_FAILED\n"
    assert out.getvalue() == ""
    assert "planted bind failure" not in err.getvalue()


def test_the_console_server_class_refuses_address_reuse_and_waits_for_request_threads() -> None:
    """CR89-IN-05, CR89-IN-06 (R92-S4): no SO_REUSEADDR, and server_close joins request threads."""
    console_server = server._ConsoleServer
    assert issubclass(console_server, server.ThreadingHTTPServer)
    assert console_server.allow_reuse_address is False
    assert console_server.daemon_threads is False
    assert console_server.block_on_close is True
    tree = ast.parse(SERVER_SOURCE.read_text(encoding="utf-8"))
    main = next(
        node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "main"
    )
    called = [_called_name(node) for node in ast.walk(main) if isinstance(node, ast.Call)]
    assert called.count("_ConsoleServer") == 1
    assert "ThreadingHTTPServer" not in called


def test_a_ctrl_c_closes_the_server_once_and_exits_zero(monkeypatch) -> None:
    """R92-S4: a Ctrl-C prints the stop line, closes the server once and still returns 0."""
    closes = []

    class _InterruptedServer:
        server_address = ("127.0.0.1", 0)

        def __init__(self, address, handler_class) -> None:
            self.handler_class = handler_class

        def serve_forever(self) -> None:
            raise KeyboardInterrupt

        def server_close(self) -> None:
            closes.append(1)

    monkeypatch.setattr(server, "_ConsoleServer", _InterruptedServer)
    with tempfile.TemporaryDirectory() as base:
        out = io.StringIO()
        err = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = server.main(["--workspace", str(Path(base) / "ws"), "--port", "0"])
    assert code == 0
    assert err.getvalue() == "console stopped\n"
    assert closes == [1]
    lines = out.getvalue().splitlines()
    assert len(lines) == 1
    assert out.getvalue() == lines[0] + "\n"
    assert lines[0].startswith(server.launch_line(0, ""))
    assert len(lines[0]) > len(server.launch_line(0, ""))


def test_the_console_server_class_is_load_bearing(monkeypatch, capsys) -> None:
    """In memory: either class attribute set back to the stdlib value fails the class test."""
    test_the_console_server_class_refuses_address_reuse_and_waits_for_request_threads()
    monkeypatch.setattr(server._ConsoleServer, "daemon_threads", True)
    with pytest.raises(AssertionError):
        test_the_console_server_class_refuses_address_reuse_and_waits_for_request_threads()
    _red(capsys, "console_server_daemon_threads")
    monkeypatch.undo()
    monkeypatch.setattr(server._ConsoleServer, "allow_reuse_address", True)
    with pytest.raises(AssertionError):
        test_the_console_server_class_refuses_address_reuse_and_waits_for_request_threads()
    _red(capsys, "console_server_allow_reuse_address")
    monkeypatch.undo()
    test_the_console_server_class_refuses_address_reuse_and_waits_for_request_threads()


def test_the_target_refusal_page_links_onward() -> None:
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_review(ws)
        _corrupt_pinned_copy(ws)
        status, _headers, body = get(handler, _review_path(review_id))
        assert status == 500
        text = body.decode("utf-8")
        assert records.CONSOLE_STAGE_ERROR in text
        assert 'href="' + _review_path(review_id, "plan") + '"' in text
        assert 'href="' + _review_path(review_id, "authorize") + '"' in text
        assert 'href="/runs"' in text
        for needle in ("fixture package kind", "JSONDecodeError", "not json"):
            assert needle not in text, needle


def test_a_refused_approver_on_an_approved_review_answers_approval_exists() -> None:
    """CR90-WR-03 (D90-03, R90-C1): a refused approver posted to an approved review answers 409
    CONSOLE_APPROVAL_EXISTS with no approve form and no echo; the recorded approver stays shown."""
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_approved(ws)
        approval = ws.reviews / review_id / console.APPROVAL_FILE_NAME
        written = approval.read_bytes()
        for sent in (b"approver=", b"approver=%01", b"approver=Ada%E2%80%8BLovelace"):
            status, _headers, body = post(handler, _review_path(review_id, "approve"), body=sent)
            assert status == 409, sent
            text = body.decode("utf-8")
            assert records.CONSOLE_APPROVAL_EXISTS in text, sent
            explanation = pages.EXPLANATIONS[records.CONSOLE_APPROVAL_EXISTS]
            assert pages.escape(explanation) in text, sent
            assert 'name="approver"' not in text, sent
            assert "\x01" not in text, sent
            assert "\u200b" not in text, sent
            assert approval.read_bytes() == written, sent

        status, _headers, body = get(handler, _review_path(review_id, "authorize"))
        assert status == 200
        text = body.decode("utf-8")
        assert pages.escape(APPROVER) in text
        assert "<dt>Approved at</dt>" in text
        assert 'name="approver"' not in text


def test_a_refused_approver_on_an_approved_review_links_back_to_authorization() -> None:
    """CR90G-IN-02 (D91-11): the 409 CONSOLE_APPROVAL_EXISTS page of an approve posted to an
    approved review links to that review's Authorization page."""
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_approved(ws)
        authorization_link = 'href="' + _review_path(review_id, "authorize") + '"'
        sent_bodies = (
            b"approver=",
            b"approver=%01",
            b"approver=Ada%E2%80%8BLovelace",
            form(approver="Grace Hopper"),
        )
        for sent in sent_bodies:
            status, _headers, body = post(handler, _review_path(review_id, "approve"), body=sent)
            assert status == 409, sent
            text = body.decode("utf-8")
            assert records.CONSOLE_APPROVAL_EXISTS in text, sent
            assert authorization_link in text, sent


def test_a_just_read_approval_on_the_approver_refusal_path_answers_approval_exists(
    monkeypatch,
) -> None:
    """CR90G-IN-03 (D91-11): when the read after an approver refusal finds a stored approval,
    the answer is the 409 CONSOLE_APPROVAL_EXISTS page with the Authorization link, never the
    422 empty approve form."""
    with tempfile.TemporaryDirectory() as base:
        handler, ws, _state = bound(base)
        review_id = _core_approved(ws)

        def refused_approver(*_arguments, **_keywords) -> records.ConsoleResult:
            return records.ConsoleResult(records.CONSOLE_APPROVER_INVALID, "", None)

        monkeypatch.setattr(console, "approve_review", refused_approver)
        status, _headers, body = post(
            handler, _review_path(review_id, "approve"), body=b"approver=%01"
        )
        text = body.decode("utf-8")
        assert status == 409
        assert 'name="approver"' not in text
        assert records.CONSOLE_APPROVAL_EXISTS in text
        assert 'href="' + _review_path(review_id, "authorize") + '"' in text
        monkeypatch.undo()
