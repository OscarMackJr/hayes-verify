"""Phase 89 console server: the stdlib HTTP adapter of the DEMO-6 review console.

Launch: ./.venv/Scripts/python.exe -m hayes_verify.demo6_console_server --workspace <absolute
path> [--port N]. The server binds 127.0.0.1 only, serves a request only when its Host header is
127.0.0.1:<port> or localhost:<port>, and only when it carries this launch's token; the token is
printed once in the launch line, moved from the address into a strict cookie on first use, and
compared in constant time. Every response, including stdlib error paths, carries the security
headers from one choke point, and no request value is echoed or logged.

Developer ruling R89-P1: the adapter's extra closure tops are pinned to exactly html, http and
urllib, departing from R88-C1/D89-03's two-top wording.
Developer ruling R89-P2: tokens are compared with secrets.compare_digest, the same function object
as the hmac module's compare_digest; hmac is not imported.

Agent picks (Q8), not rulings:
1. Module name demo6_console_server.py and ThreadingHTTPServer, so a busy start is reachable.
2. Cookie hv_console_token; token secrets.token_urlsafe(32); no Secure flag on loopback HTTP.
3. Host match is exact and case-sensitive; a duplicate Host header is refused.
4. The query token is honoured on GET only, as the single token parameter; a POST query is refused.
5. A POST Origin, when present, must be this console's origin; Referrer-Policy no-referrer is sent.
6. Body limits before routing: no Transfer-Encoding, one numeric Content-Length up to 8192, a
   non-empty body must be application/x-www-form-urlencoded.
7. Statuses: host 400, token 403, origin 403, route 404, method 405 or 501, form 400, body 413,
   malformed 400.
8. The access log writes only a status number to stderr; nothing from the request is logged.
9. main is never called in tests; its composition is checked by AST.
10. A launch refusal writes one line to stderr and returns 2; there is no module exit constant.
"""

from __future__ import annotations

import re
import secrets
import sys
import threading
from http import cookies
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Final
from urllib.parse import parse_qs, urlsplit

from hayes_verify import demo6_console as console
from hayes_verify import demo6_console_pages as pages
from hayes_verify import demo6_console_records as records

BIND_HOST: Final[str] = "127.0.0.1"
COOKIE_NAME: Final[str] = "hv_console_token"
TOKEN_PARAMETER: Final[str] = "token"
TOKEN_BYTES: Final[int] = 32
MAX_BODY_BYTES: Final[int] = 8192
FORM_CONTENT_TYPE: Final[str] = "application/x-www-form-urlencoded"
SERVER_NAME: Final[str] = "hayes-verify-console"
STYLESHEET_PATH: Final[str] = "/static/console.css"
CONTENT_SECURITY_POLICY: Final[str] = (
    "default-src 'none'; style-src 'self'; form-action 'self'; base-uri 'none'; "
    "frame-ancestors 'none'"
)
SECURITY_HEADERS: Final[tuple[tuple[str, str], ...]] = (
    ("Content-Security-Policy", CONTENT_SECURITY_POLICY),
    ("X-Frame-Options", "DENY"),
    ("Cache-Control", "no-store"),
    ("X-Content-Type-Options", "nosniff"),
    ("Referrer-Policy", "no-referrer"),
)
RESULTS_LIMIT: Final[int] = 64
USAGE: Final[str] = (
    "usage: python -m hayes_verify.demo6_console_server --workspace <absolute path> [--port N]"
)


class ConsoleState:
    """One launch's state: the workspace, the token, the bound port and the held results."""

    def __init__(self, workspace, token: str, *, real_root: Path = console._REAL_ROOT) -> None:
        self.workspace = workspace
        self.token = token
        self.real_root = real_root
        self.port: int | None = None
        self.results: dict = {}
        self.results_lock = threading.Lock()


_HTML: Final[str] = "text/html; charset=utf-8"
_CSS: Final[str] = "text/css; charset=utf-8"
_COOKIE_ATTRIBUTES: Final[str] = "; HttpOnly; SameSite=Strict; Path=/"
_PORT_PATTERN: Final[str] = "[0-9]{1,5}"
_LENGTH_PATTERN: Final[str] = "[0-9]{1,16}"
_REVIEW_ROUTE: Final[re.Pattern[str]] = re.compile(
    "/reviews/(" + records.REVIEW_ID_PATTERN + ")(/plan|/authorize|/approve|/start|/result)?"
)
_REVIEW_KEYS: Final[dict[str | None, str]] = {
    None: "target",
    "/plan": "plan",
    "/authorize": "authorize",
    "/approve": "approve",
    "/start": "start",
    "/result": "result",
}
_REVIEW_SUFFIXES: Final[dict[str, str]] = {
    "target": "",
    "plan": "/plan",
    "authorize": "/authorize",
    "approve": "/approve",
    "start": "/start",
    "result": "/result",
}

# Agent pick 7 (Q8): the HTTP status of each coded refusal; any other core code is 409.
STATUS_OF: Final[dict[str, int]] = {
    pages.CONSOLE_HOST_REFUSED: 400,
    pages.CONSOLE_TOKEN_REFUSED: 403,
    pages.CONSOLE_ORIGIN_REFUSED: 403,
    pages.CONSOLE_ROUTE_UNKNOWN: 404,
    pages.CONSOLE_METHOD_REFUSED: 405,
    pages.CONSOLE_FORM_INVALID: 400,
    pages.CONSOLE_BODY_TOO_LARGE: 413,
    pages.CONSOLE_REQUEST_MALFORMED: 400,
    records.CONSOLE_REVIEW_UNKNOWN: 404,
    records.CONSOLE_STAGE_ERROR: 500,
}
_OTHER_STATUS: Final[int] = 409


def _bind_host_allowed(host: object) -> bool:
    return type(host) is str and host == BIND_HOST


def bind_address(host: object, port: object) -> tuple[str, int]:
    """The bind address: 127.0.0.1 and a port in 0..65535, or ValueError (D89-06)."""
    if not _bind_host_allowed(host) or type(port) is not int or not 0 <= port <= 65535:
        raise ValueError("the console binds 127.0.0.1 only")
    return (host, port)


def host_allowed(values: list[str] | None, port: object) -> bool:
    """Exactly one Host value, equal to 127.0.0.1:<port> or localhost:<port> (D89-05)."""
    if type(port) is not int or values is None or len(values) != 1:
        return False
    return values[0] in (f"127.0.0.1:{port}", f"localhost:{port}")


def token_matches(supplied: object, expected: object) -> bool:
    """Constant-time comparison of two token strings (R89-P2)."""
    if type(supplied) is not str or type(expected) is not str:
        return False
    return secrets.compare_digest(supplied.encode("utf-8"), expected.encode("utf-8"))


def cookie_token(values: list[str] | None) -> str | None:
    """The console cookie's value from exactly one Cookie header, or None."""
    if values is None or len(values) != 1:
        return None
    jar: cookies.SimpleCookie = cookies.SimpleCookie()
    try:
        jar.load(values[0])
    except cookies.CookieError:
        return None
    morsel = jar.get(COOKIE_NAME)
    if morsel is None:
        return None
    return morsel.value


def query_token(query: str) -> str | None:
    """The token from a query that is exactly one token parameter, or None."""
    try:
        parsed = parse_qs(query, keep_blank_values=True, strict_parsing=True, max_num_fields=2)
    except ValueError:
        return None
    if list(parsed) != [TOKEN_PARAMETER] or len(parsed[TOKEN_PARAMETER]) != 1:
        return None
    return parsed[TOKEN_PARAMETER][0]


def parse_arguments(argv: list[str]) -> tuple[str, int] | None:
    """`--workspace <path>` once, `--port <N>` at most once; anything else is None."""
    if len(argv) % 2 != 0:
        return None
    workspace: str | None = None
    port: int | None = None
    for index in range(0, len(argv), 2):
        flag = argv[index]
        value = argv[index + 1]
        if flag == "--workspace" and workspace is None:
            workspace = value
        elif flag == "--port" and port is None:
            if type(value) is not str or re.fullmatch(_PORT_PATTERN, value) is None:
                return None
            port = int(value)
            if port > 65535:
                return None
        else:
            return None
    if type(workspace) is not str:
        return None
    return (workspace, 0 if port is None else port)


def launch_line(port: int, token: str) -> str:
    return f"http://{BIND_HOST}:{port}/?{TOKEN_PARAMETER}={token}"


def new_token() -> str:
    return secrets.token_urlsafe(TOKEN_BYTES)


def match_route(path: str) -> tuple[str, str | None] | None:
    """The route key and the validated review id of a path, or None."""
    if path == "/":
        return ("new_review", None)
    if path == STYLESHEET_PATH:
        return ("stylesheet", None)
    if path == "/reviews":
        return ("reviews", None)
    found = _REVIEW_ROUTE.fullmatch(path)
    if found is None:
        return None
    return (_REVIEW_KEYS[found.group(2)], found.group(1))


def route_path(key: str, review_id: str | None) -> str:
    """The canonical path of a route, rebuilt from its key and validated id only."""
    if key == "new_review":
        return "/"
    if key == "stylesheet":
        return STYLESHEET_PATH
    if key == "reviews":
        return "/reviews"
    suffix = _REVIEW_SUFFIXES.get(key)
    if (
        suffix is None
        or type(review_id) is not str
        or re.fullmatch(records.REVIEW_ID_PATTERN, review_id) is None
    ):
        return "/"
    return "/reviews/" + review_id + suffix


class ConsoleHandler(BaseHTTPRequestHandler):
    """The request handler: one access layer and one header choke point for every response."""

    console_state: ConsoleState | None = None

    def version_string(self) -> str:
        return SERVER_NAME

    def end_headers(self) -> None:
        for name, value in SECURITY_HEADERS:
            self.send_header(name, value)
        super().end_headers()

    def send_error(self, code, message=None, explain=None) -> None:
        """A coded refusal page; the stdlib message and explanation are never used."""
        if self.request_version == "HTTP/0.9":
            self.request_version = "HTTP/1.0"
        self.close_connection = True
        if code == 501:
            refusal = pages.CONSOLE_METHOD_REFUSED
        else:
            refusal = pages.CONSOLE_REQUEST_MALFORMED
        self._refuse(refusal, int(code))

    def log_request(self, code="-", size="-") -> None:
        if isinstance(code, int):
            sys.stderr.write("console " + str(int(code)) + "\n")
        else:
            sys.stderr.write("console -\n")

    def log_message(self, format, *args) -> None:
        sys.stderr.write("console message\n")

    def _respond(
        self,
        status: int,
        body: bytes,
        content_type: str,
        extra: tuple[tuple[str, str], ...] = (),
    ) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        for name, value in extra:
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)

    def _refuse(self, code: str, status: int | None = None, *, exit_code: object = None) -> None:
        shown = STATUS_OF.get(code, _OTHER_STATUS) if status is None else status
        body = pages.render_refusal(code, exit_code=exit_code).encode("utf-8")
        self._respond(shown, body, _HTML)

    def _redirect(self, location: str, *, set_cookie: str | None = None) -> None:
        extra: tuple[tuple[str, str], ...] = (("Location", location),)
        if set_cookie is not None:
            extra = extra + (("Set-Cookie", set_cookie),)
        self._respond(303, pages.render_continue(location).encode("utf-8"), _HTML, extra)

    def do_GET(self) -> None:
        self._handle("GET")

    def do_POST(self) -> None:
        self._handle("POST")

    def _read_form(self) -> dict[str, list[str]] | None:
        """The urlencoded form of a POST body, or None after a coded refusal (agent pick 6)."""
        if self.headers.get_all("Transfer-Encoding") is not None:
            self._refuse(pages.CONSOLE_FORM_INVALID)
            return None
        lengths = self.headers.get_all("Content-Length")
        if (
            lengths is None
            or len(lengths) != 1
            or re.fullmatch(_LENGTH_PATTERN, lengths[0]) is None
        ):
            self._refuse(pages.CONSOLE_FORM_INVALID)
            return None
        size = int(lengths[0])
        if size > MAX_BODY_BYTES:
            self._refuse(pages.CONSOLE_BODY_TOO_LARGE)
            return None
        if size == 0:
            return {}
        if self.headers.get_all("Content-Type") != [FORM_CONTENT_TYPE]:
            self._refuse(pages.CONSOLE_FORM_INVALID)
            return None
        raw = self.rfile.read(size)
        if len(raw) != size:
            self._refuse(pages.CONSOLE_FORM_INVALID)
            return None
        try:
            return parse_qs(
                raw.decode("ascii"),
                keep_blank_values=True,
                strict_parsing=True,
                encoding="ascii",
                errors="strict",
                max_num_fields=8,
            )
        except (ValueError, UnicodeError):
            self._refuse(pages.CONSOLE_FORM_INVALID)
            return None

    def _origin_allowed(self, port: object) -> bool:
        origins = self.headers.get_all("Origin")
        if origins is None:
            return True
        return len(origins) == 1 and origins[0] in (
            f"http://127.0.0.1:{port}",
            f"http://localhost:{port}",
        )

    def _handle(self, method: str) -> None:
        if self.request_version == "HTTP/0.9":
            self.request_version = "HTTP/1.0"
            self.close_connection = True
            self._refuse(pages.CONSOLE_REQUEST_MALFORMED)
            return
        state = self.console_state
        if state is None or not host_allowed(self.headers.get_all("Host"), state.port):
            self._refuse(pages.CONSOLE_HOST_REFUSED)
            return
        if not self.path.startswith("/"):
            self._refuse(pages.CONSOLE_REQUEST_MALFORMED)
            return
        try:
            parts = urlsplit(self.path)
        except ValueError:
            self._refuse(pages.CONSOLE_REQUEST_MALFORMED)
            return
        if method == "GET" and parts.query:
            if not token_matches(query_token(parts.query), state.token):
                self._refuse(pages.CONSOLE_TOKEN_REFUSED)
                return
            matched = match_route(parts.path)
            location = "/" if matched is None else route_path(matched[0], matched[1])
            self._redirect(
                location, set_cookie=COOKIE_NAME + "=" + state.token + _COOKIE_ATTRIBUTES
            )
            return
        if not token_matches(cookie_token(self.headers.get_all("Cookie")), state.token):
            self._refuse(pages.CONSOLE_TOKEN_REFUSED)
            return
        form: dict[str, list[str]] = {}
        if method == "POST":
            if "?" in self.path:
                self._refuse(pages.CONSOLE_REQUEST_MALFORMED)
                return
            if not self._origin_allowed(state.port):
                self._refuse(pages.CONSOLE_ORIGIN_REFUSED)
                return
            read = self._read_form()
            if read is None:
                return
            form = read
        matched = match_route(parts.path)
        if matched is None:
            self._refuse(pages.CONSOLE_ROUTE_UNKNOWN)
            return
        key, review_id = matched
        route = ROUTES.get((method, key))
        if route is not None:
            route(self, review_id, form)
            return
        if any(known == key for _method, known in ROUTES):
            self._refuse(pages.CONSOLE_METHOD_REFUSED)
            return
        self._refuse(pages.CONSOLE_ROUTE_UNKNOWN)


def _get_new_review(handler: ConsoleHandler, review_id: str | None, form: dict) -> None:
    handler._respond(200, pages.render_new_review().encode("utf-8"), _HTML)


def _get_stylesheet(handler: ConsoleHandler, review_id: str | None, form: dict) -> None:
    handler._respond(200, pages.STYLESHEET, _CSS)


ROUTES: Final[dict[tuple[str, str], object]] = {
    ("GET", "new_review"): _get_new_review,
    ("GET", "stylesheet"): _get_stylesheet,
}


def make_handler(state: ConsoleState) -> type[BaseHTTPRequestHandler]:
    """A handler class bound to one launch's state."""

    class _Bound(ConsoleHandler):
        console_state = state

    return _Bound


def main(argv: list[str]) -> int:
    """Parse, bind 127.0.0.1, open the workspace, print the launch line once, serve."""
    parsed = parse_arguments(argv)
    if parsed is None:
        sys.stderr.write(USAGE + "\n")
        return 2
    path, port = parsed
    address = bind_address(BIND_HOST, port)
    opened = console.open_workspace(path)
    if opened.code != records.CONSOLE_OK:
        sys.stderr.write("console refused: " + opened.code + " " + str(opened.detail) + "\n")
        return 2
    state = ConsoleState(opened.value, new_token())
    httpd = ThreadingHTTPServer(address, make_handler(state))
    try:
        state.port = httpd.server_address[1]
        sys.stdout.write(launch_line(state.port, state.token) + "\n")
        sys.stdout.flush()
        httpd.serve_forever()
    except KeyboardInterrupt:
        sys.stderr.write("console stopped\n")
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
