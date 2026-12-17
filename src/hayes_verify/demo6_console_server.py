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


# 89-04 skeleton: keeps the final import block live
_SKELETON_SEAMS = (cookies, ThreadingHTTPServer, parse_qs, urlsplit, re, secrets, pages, records)


def bind_address(host: object, port: object) -> tuple[str, int]:
    return ("", 0)  # 89-04 skeleton


def _bind_host_allowed(host: object) -> bool:
    return False  # 89-04 skeleton


def host_allowed(values: list[str] | None, port: object) -> bool:
    return False  # 89-04 skeleton


def token_matches(supplied: object, expected: object) -> bool:
    return False  # 89-04 skeleton


def cookie_token(values: list[str] | None) -> str | None:
    return None  # 89-04 skeleton


def query_token(query: str) -> str | None:
    return None  # 89-04 skeleton


def parse_arguments(argv: list[str]) -> tuple[str, int] | None:
    return None  # 89-04 skeleton


def launch_line(port: int, token: str) -> str:
    return ""  # 89-04 skeleton


def new_token() -> str:
    return ""  # 89-04 skeleton


def match_route(path: str) -> tuple[str, str | None] | None:
    return None  # 89-04 skeleton


def route_path(key: str, review_id: str | None) -> str:
    return "/"  # 89-04 skeleton


def make_handler(state: ConsoleState) -> type[BaseHTTPRequestHandler]:
    class _Bound(BaseHTTPRequestHandler):  # 89-04 skeleton
        console_state = state

    return _Bound


def main(argv: list[str]) -> int:
    return 2  # 89-04 skeleton


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
