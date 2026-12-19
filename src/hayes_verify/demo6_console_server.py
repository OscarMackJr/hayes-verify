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
1. Module name demo6_console_server.py and _ConsoleServer, a ThreadingHTTPServer subclass, so a
   busy start is reachable.
2. Cookie hv_console_token_<port> (cookie_name), so launches on different ports never
   share a cookie; token secrets.token_urlsafe(32); no Secure flag on loopback HTTP.
3. Host match is exact and case-sensitive; a duplicate Host header is refused.
4. The query token is honoured on GET only, as the single token parameter; a POST query is refused.
5. Every POST needs Origin equal to http://<its Host>, or, with no Origin, exactly one
   Sec-Fetch-Site: same-origin (D90-01, closing CR89-IN-12 for browser requests); when Origin is
   present it decides alone (agent pick), except that a single Origin: null counts as no Origin
   (R91-W03/W04). Referrer-Policy no-referrer is sent.
6. Body limits before routing: no Transfer-Encoding, one numeric Content-Length up to 8192, a
   non-empty body must be application/x-www-form-urlencoded.
7. Statuses: host 400, token 403, origin 403, route 404, method 405 or 501, form 400, body 413,
   malformed 400. A 405 carries Allow; HEAD gets headers and no body (D90-04).
8. The access log writes only a status number to stderr; nothing from the request is logged.
9. main is called in two tests, each with _ConsoleServer replaced in memory (by a raiser, and by
   a fake whose serve_forever raises KeyboardInterrupt), so nothing binds (amends the Phase 89
   pick); its composition is checked by AST.
10. A launch refusal writes one line to stderr and returns 2; there is no module exit constant.
    A bind failure is the one line "console refused: CONSOLE_BIND_FAILED" (D90-04). A Ctrl-C
    writes "console stopped" and returns 0 (R92-S4).
11. --port 80 is refused in any spelling: browsers omit :80 from Host, so the Host check could
    never pass (D90-04, CR89-IN-03).

Phase 90 plan 08: the inspection routes GET /runs, /runs/<run_id>, /runs/<run_id>/results and
/runs/<run_id>/controls/<control_id> serve the runs index, Run Status, Results and Control Detail
through the core reads and the views module (D90-05, D90-08). Each id is full-matched by its route
pattern before any store read, and every non-OK code renders the coded-refusal view (D90-10).
Agent picks (Q8), not rulings, Disclosures 1-6 of 90-08-PLAN.md: the route shapes held in
_RUN_ROUTE_PATTERN and _CONTROL_ROUTE_PATTERN; the route subjects (None, a review id, a run id or
a run and control pair) rebuilt by route_path only from full-matched ids; run or control unknown
404, a stage error 500, every other inspection code 409; _refuse_view for the inspection routes
while the review routes keep _refuse; the plants of the inspection tests; and a results-step
refusal shown inline on a 200 Run Status page.

Phase 90 plan 09: the Authorization and Start result pages show the review's run read from the
store ledger entry through console.review_run_id, never by a path and never held in memory
(D90-06); a Start whose envelope carries a well-formed run id redirects to Run Status, any other
keeps the result page (D90-07); GET /runs/<run_id>/export offers report.md and results.json, served
unaltered from the core as attachments with nothing written (D90-11, D90-13), a claim mismatch
refusing only the report (D90-12). Agent picks (Q8), not rulings, Disclosures 1-7 of
90-09-PLAN.md: the run line on those two pages only; the run_link and run_note keywords;
_redirect_run_id as the shape check; the runs-index link beside the run-listing sentence; the two
fixed download headers; the export route shapes; and the tests' write spy.

Phase 90 plan 10 (R90-C1): the Export page refuses with the results step's code whenever that
code is not CONSOLE_OK (CR90-WR-01, D90-11); Run Status of a run whose results step answers
CONSOLE_RUN_NOT_FIXTURE is the coded-refusal view, with no manifest and no recorded events, while
every other results code stays inline (CR90-WR-02, D90-08, D90-10). Agent picks (Q8), not
rulings, Disclosures 1-2 of 90-10-PLAN.md: both fixes sit in this adapter, and the core's
run_status answer is unchanged.

Phase 90 plan 11 (R90-C2, R90-C6): the Export page offers no download that would refuse. A
results-step refusal refuses the page; a report-step refusal replaces only the report link with
its code, and the mismatch count for CONSOLE_REPORT_MISMATCH, never its lines, while results.json
stays offered (CR90G-WR-01, D90-11, D90-12). Agent picks (Q8), not rulings, Disclosures 1-3 of
90-11-PLAN.md: the adapter asks console.report_download after the results check; the withheld
view's shape; and a race between the two reads shows whatever code the report step answers on a
200 page, the results.json download re-checking on its own.
"""

from __future__ import annotations

import re
import secrets
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Final
from urllib.parse import parse_qs, urlsplit

from hayes_verify import demo5_citations as citations
from hayes_verify import demo6_console as console
from hayes_verify import demo6_console_pages as pages
from hayes_verify import demo6_console_records as records
from hayes_verify import demo6_console_views as views
from hayes_verify import run_service_request as request_contract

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
# R91-W03/W04 Fail-fix: under Referrer-Policy no-referrer the Fetch standard serializes a
# non-GET request's origin as "null", so a browser form POST carries Origin: null.
NULL_ORIGIN: Final[str] = "null"
RESULTS_LIMIT: Final[int] = 64
BIND_FAILED_CODE: Final[str] = "CONSOLE_BIND_FAILED"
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
_REVIEW_ROUTE_PATTERN: Final[str] = (
    "/reviews/(" + records.REVIEW_ID_PATTERN + ")(/plan|/authorize|/approve|/start|/result)?"
)
_RUN_ROUTE_PATTERN: Final[str] = (
    "/runs/("
    + citations.RUN_ID_PATTERN
    + ")(/results|/export|/export/report\\.md|/export/results\\.json)?"
)
_CONTROL_ROUTE_PATTERN: Final[str] = (
    "/runs/("
    + citations.RUN_ID_PATTERN
    + ")/controls/("
    + request_contract.CONTROL_ID_PATTERN
    + ")"
)
_REVIEW_KEYS: Final[dict[str | None, str]] = {
    None: "target",
    "/plan": "plan",
    "/authorize": "authorize",
    "/approve": "approve",
    "/start": "start",
    "/result": "result",
}
_INSPECTION_KEYS: Final[tuple[str, ...]] = (
    "runs",
    "run_status",
    "run_results",
    "control_detail",
    "run_export",
    "report_download",
    "results_download",
)
# Phase 90 plan 09 (Disclosure 6): the run route's suffix of each run-subject key.
_RUN_SUFFIXES: Final[dict[str | None, str]] = {
    None: "run_status",
    "/results": "run_results",
    "/export": "run_export",
    "/export/report.md": "report_download",
    "/export/results.json": "results_download",
}
_RUN_KEY_SUFFIXES: Final[dict[str, str]] = {
    key: suffix or "" for suffix, key in _RUN_SUFFIXES.items()
}
_MARKDOWN: Final[str] = "text/markdown; charset=utf-8"
_JSON: Final[str] = "application/json"
_REPORT_FILENAME: Final[str] = "report.md"
_RESULTS_FILENAME: Final[str] = "results.json"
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
    records.CONSOLE_RUN_UNKNOWN: 404,
    records.CONSOLE_CONTROL_UNKNOWN: 404,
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


def post_origin_allowed(
    origins: list[str] | None, fetch_sites: list[str] | None, hosts: list[str] | None
) -> bool:
    """Whether a POST carries a same-origin signal (D90-01, CR89G-WR-01).

    When an Origin header is present it decides alone (agent pick); otherwise exactly one
    Sec-Fetch-Site header equal to same-origin is required. Exactly one Origin of null (a
    browser form POST under no-referrer, R91-W03/W04) counts as no Origin.
    """
    if origins == [NULL_ORIGIN]:
        origins = None
    if origins is not None:
        return _origin_matches(origins, hosts)
    return _fetch_site_same_origin(fetch_sites)


def _origin_matches(origins: list[str], hosts: list[str] | None) -> bool:
    """Exactly one Origin, equal to http:// and the one Host value (D90-01, CR89G-WR-01)."""
    if type(hosts) is not list or len(hosts) != 1 or type(hosts[0]) is not str:
        return False
    if type(origins) is not list or len(origins) != 1 or type(origins[0]) is not str:
        return False
    return origins[0] == "http://" + hosts[0]


def _fetch_site_same_origin(values: list[str] | None) -> bool:
    """Exactly one Sec-Fetch-Site header, equal to same-origin (D90-01, CR89G-WR-01)."""
    return values == ["same-origin"]


def cookie_name(port: int) -> str:
    """The console cookie's name for one launch: the prefix and the bound port."""
    return COOKIE_NAME + "_" + str(port)


def cookie_token(values: list[str] | None, name: str) -> str | None:
    """The value of the one `name` pair in exactly one Cookie header, or None.

    Hand-written (CR89-WR-02): pieces split on ';', spaces and tabs stripped, a pair counts only
    when its name equals `name` exactly; a duplicate pair, a pair without '=' or an empty value
    yields None. Foreign pieces are never parsed, so they cannot hide the console's pair.

    The empty-value refusal is defence in depth: an empty value can never match a token, so that
    branch is an equivalent mutant (CR89G-IN-01). A quoted value keeps its quotes and fails to
    match, which fails closed; the console never sets a quoted value (CR89G-IN-03).
    """
    if values is None or len(values) != 1:
        return None
    found: list[tuple[str, str]] = []
    for piece in values[0].split(";"):
        key, equals, value = piece.strip(" \t").partition("=")
        if key == name:
            found.append((equals, value))
    if len(found) != 1:
        return None
    equals, value = found[0]
    if equals != "=" or value == "":
        return None
    return value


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
            if port > 65535 or port == 80:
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


def match_route(path: str) -> tuple[str, object] | None:
    """The route key and the validated subject of a path, or None.

    The subject is None, a review id, a run id, or a (run id, control id) pair for
    control_detail; both run patterns are read as module globals at call time (D90-05).
    """
    if path == "/":
        return ("new_review", None)
    if path == STYLESHEET_PATH:
        return ("stylesheet", None)
    if path == "/reviews":
        return ("reviews", None)
    if path == pages.RUNS_PATH:
        return ("runs", None)
    control = re.fullmatch(_CONTROL_ROUTE_PATTERN, path)
    if control is not None:
        return ("control_detail", (control.group(1), control.group(2)))
    run = re.fullmatch(_RUN_ROUTE_PATTERN, path)
    if run is not None:
        return (_RUN_SUFFIXES[run.group(2)], run.group(1))
    found = re.fullmatch(_REVIEW_ROUTE_PATTERN, path)
    if found is None:
        return None
    return (_REVIEW_KEYS[found.group(2)], found.group(1))


def _is_run_id(value: object) -> bool:
    return type(value) is str and re.fullmatch(citations.RUN_ID_PATTERN, value) is not None


def _is_control_id(value: object) -> bool:
    return (
        type(value) is str and re.fullmatch(request_contract.CONTROL_ID_PATTERN, value) is not None
    )


def _inspection_path(key: str, subject: object) -> str:
    """The path of an inspection route, rebuilt only from full-matched ids, else "/"."""
    if key == "runs":
        return pages.RUNS_PATH
    if key in _RUN_KEY_SUFFIXES and _is_run_id(subject):
        return "/runs/" + subject + _RUN_KEY_SUFFIXES[key]
    if (
        key == "control_detail"
        and type(subject) is tuple
        and len(subject) == 2
        and _is_run_id(subject[0])
        and _is_control_id(subject[1])
    ):
        return "/runs/" + subject[0] + "/controls/" + subject[1]
    return "/"


def route_path(key: str, review_id: object) -> str:
    """The canonical path of a route, rebuilt from its key and validated subject only."""
    if key == "new_review":
        return "/"
    if key == "stylesheet":
        return STYLESHEET_PATH
    if key == "reviews":
        return "/reviews"
    if key in _INSPECTION_KEYS:
        return _inspection_path(key, review_id)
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
        if self.command != "HEAD":
            self.wfile.write(body)

    def _refuse(
        self,
        code: str,
        status: int | None = None,
        *,
        exit_code: object = None,
        links: tuple[tuple[str, str], ...] = (),
        extra: tuple[tuple[str, str], ...] = (),
    ) -> None:
        shown = STATUS_OF.get(code, _OTHER_STATUS) if status is None else status
        body = pages.render_refusal(code, exit_code=exit_code, links=links).encode("utf-8")
        self._respond(shown, body, _HTML, extra)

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
                encoding="utf-8",
                errors="strict",
                max_num_fields=8,
            )
        except (ValueError, UnicodeError):
            self._refuse(pages.CONSOLE_FORM_INVALID)
            return None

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
                location,
                set_cookie=cookie_name(state.port) + "=" + state.token + _COOKIE_ATTRIBUTES,
            )
            return
        if not token_matches(
            cookie_token(self.headers.get_all("Cookie"), cookie_name(state.port)), state.token
        ):
            self._refuse(pages.CONSOLE_TOKEN_REFUSED)
            return
        form: dict[str, list[str]] = {}
        if method == "POST":
            if "?" in self.path:
                self._refuse(pages.CONSOLE_REQUEST_MALFORMED)
                return
            if not post_origin_allowed(
                self.headers.get_all("Origin"),
                self.headers.get_all("Sec-Fetch-Site"),
                self.headers.get_all("Host"),
            ):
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
        key, subject = matched
        route = ROUTES.get((method, key))
        if route is not None:
            route(self, subject, form)
            return
        allowed = ", ".join(sorted(m for m, known in ROUTES if known == key))
        if allowed:
            self._refuse(pages.CONSOLE_METHOD_REFUSED, extra=(("Allow", allowed),))
            return
        self._refuse(pages.CONSOLE_ROUTE_UNKNOWN)


def _get_new_review(handler: ConsoleHandler, review_id: object, form: dict) -> None:
    handler._respond(200, pages.render_new_review().encode("utf-8"), _HTML)


def _get_stylesheet(handler: ConsoleHandler, review_id: object, form: dict) -> None:
    handler._respond(200, pages.STYLESHEET, _CSS)


# Phase 89 plan 05: the review routes. Agent picks (Q8), not rulings: the route shapes, the
# whitelisted forms, the statuses (field shape 422, any unlisted core code 409, a successful
# POST 303), the launch-held start result and the run id shown. Every route reaches the
# workspace only through the core (D89-01, D89-02); no ConsoleResult detail reaches a page.
_REVIEW_FIELDS: Final[tuple[str, ...]] = (
    pages.FIELD_TARGET,
    pages.FIELD_COMMIT,
    pages.FIELD_CORPUS,
)
_APPROVER_FIELDS: Final[tuple[str, ...]] = (pages.FIELD_APPROVER,)
_HELD_CODES: Final[tuple[str, ...]] = (
    records.CONSOLE_RUN_ANSWERED,
    records.CONSOLE_ENVELOPE_MALFORMED,
)


def _single_fields(form: dict, names: tuple[str, ...]) -> dict[str, str] | None:
    """The form's fields when its key set is exactly `names`, one value each; else None."""
    if set(form) != set(names):
        return None
    fields: dict[str, str] = {}
    for name in names:
        values = form[name]
        if len(values) != 1:
            return None
        fields[name] = values[0]
    return fields


def _html(handler: ConsoleHandler, status: int, page: str) -> None:
    handler._respond(status, page.encode("utf-8"), _HTML)


def _review_or_refuse(handler: ConsoleHandler, review_id: str | None) -> tuple | None:
    """The review and its approval (or None), read through the core; a coded refusal otherwise."""
    state = handler.console_state
    read = console.read_review(state.workspace, review_id, real_root=state.real_root)
    if read.code != records.CONSOLE_OK:
        handler._refuse(read.code)
        return None
    return read.value


def _post_reviews(handler: ConsoleHandler, review_id: object, form: dict) -> None:
    state = handler.console_state
    fields = _single_fields(form, _REVIEW_FIELDS)
    if fields is None:
        handler._refuse(pages.CONSOLE_FORM_INVALID)
        return
    problems = pages.field_problems(
        target_repository=fields[pages.FIELD_TARGET],
        commit_sha=fields[pages.FIELD_COMMIT],
        corpus=fields[pages.FIELD_CORPUS],
    )
    if problems:
        _html(handler, 422, pages.render_new_review(values=fields, errors=problems))
        return
    created = console.create_review(
        state.workspace,
        target_repository=fields[pages.FIELD_TARGET],
        commit_sha=fields[pages.FIELD_COMMIT],
        corpus=fields[pages.FIELD_CORPUS],
        real_root=state.real_root,
    )
    if created.code != records.CONSOLE_OK:
        handler._refuse(created.code)
        return
    handler._redirect(route_path("target", created.value["review_id"]))


def _get_target(handler: ConsoleHandler, review_id: object, form: dict) -> None:
    state = handler.console_state
    found = _review_or_refuse(handler, review_id)
    if found is None:
        return
    review, _approval = found
    kind = console.pinned_package_kind(state.workspace, real_root=state.real_root)
    if kind.code != records.CONSOLE_OK:
        # CR89G-IN-05: still fails closed, and links onward (agent pick (Q8)).
        handler._refuse(
            kind.code,
            links=(
                (route_path("plan", review_id), "Review plan"),
                (route_path("authorize", review_id), "Authorization"),
                (pages.RUNS_PATH, "Runs"),
            ),
        )
        return
    _html(handler, 200, pages.render_target(review, kind.value))


def _get_plan(handler: ConsoleHandler, review_id: object, form: dict) -> None:
    found = _review_or_refuse(handler, review_id)
    if found is None:
        return
    review, _approval = found
    _html(handler, 200, pages.render_plan(review))


def _get_authorize(handler: ConsoleHandler, review_id: object, form: dict) -> None:
    found = _review_or_refuse(handler, review_id)
    if found is None:
        return
    review, approval = found
    line = _run_line(handler.console_state, review_id)
    page = pages.render_authorize(
        review,
        approval,
        run_link=line.get("run_link"),
        run_note=line.get("run_note"),
        run_explanation=line.get("run_explanation"),
    )
    _html(handler, 200, page)


def _refuse_approval_exists(handler: ConsoleHandler, review_id: object) -> None:
    """The 409 CONSOLE_APPROVAL_EXISTS page with a way back to the review's Authorization page
    (CR90G-IN-02, CR90G-IN-03, D91-11); `route_path` re-validates the review id."""
    handler._refuse(
        records.CONSOLE_APPROVAL_EXISTS,
        links=((route_path("authorize", review_id), "Authorization"),),
    )


def _post_approve(handler: ConsoleHandler, review_id: object, form: dict) -> None:
    state = handler.console_state
    fields = _single_fields(form, _APPROVER_FIELDS)
    if fields is None:
        handler._refuse(pages.CONSOLE_FORM_INVALID)
        return
    value = fields[pages.FIELD_APPROVER]
    approved = console.approve_review(
        state.workspace, review_id, approver=value, real_root=state.real_root
    )
    if approved.code == records.CONSOLE_OK:
        handler._redirect(route_path("authorize", review_id))
        return
    if approved.code == records.CONSOLE_APPROVAL_EXISTS:
        _refuse_approval_exists(handler, review_id)
        return
    if approved.code not in (records.CONSOLE_APPROVER_MISSING, records.CONSOLE_APPROVER_INVALID):
        handler._refuse(approved.code)
        return
    read = console.read_review(state.workspace, review_id, real_root=state.real_root)
    if read.code != records.CONSOLE_OK:
        handler._refuse(read.code)
        return
    review, _approval = read.value
    if _approval is not None:
        # CR90G-IN-03, CR91-IN-04: an approval stored since the refusal is answered by a 409
        # CONSOLE_APPROVAL_EXISTS page with the Authorization link, never the empty form.
        _refuse_approval_exists(handler, review_id)
        return
    if approved.code == records.CONSOLE_APPROVER_INVALID:
        # D90-03, agent pick (Q8): the refused value is not echoed back into the field.
        shown, error = "", pages.APPROVER_CHARACTER_ERROR
    else:
        shown, error = value, pages.APPROVER_FIELD_ERROR
    page = pages.render_authorize(review, None, approver_value=shown, approver_error=error)
    _html(handler, 422, page)


def _run_id_of(envelope: object) -> str | None:
    """The envelope's run id when the envelope is a dict holding a str there (agent pick)."""
    if type(envelope) is not dict:
        return None
    run_id = envelope.get("run_id")
    return run_id if type(run_id) is str else None


def _redirect_run_id(envelope: object) -> str | None:
    """The envelope's run id only when it full-matches the run id shape (D90-07, Disclosure 3)."""
    run_id = _run_id_of(envelope)
    return run_id if _is_run_id(run_id) else None


def _run_line(state: ConsoleState, review_id: object) -> dict:
    """The review's run from its store ledger entry, through the core (D90-06, R90-P2).

    A well-formed run id is a link; no entry is the not-started text; a refusal is its code,
    with the code's fixed explanation (CR90-IN-06, D91-11); the not-started text is never
    explained.
    """
    found = console.review_run_id(state.workspace, review_id, real_root=state.real_root)
    if found.code != records.CONSOLE_OK:
        return {"run_note": found.code, "run_explanation": views.explanation(found.code)}
    if found.value is None:
        return {"run_note": pages.RUN_NOT_STARTED_TEXT}
    if _is_run_id(found.value):
        return {"run_link": found.value}
    # CR91-IN-03: unreachable while the core's `_run_id_problem` and this module's `_is_run_id`
    # use the same `citations.RUN_ID_PATTERN` (the core refuses a bad id as CONSOLE_RUN_UNKNOWN
    # first); kept as a defensive answer, so its wording is the generic code explanation.
    return {
        "run_note": records.CONSOLE_RUN_UNKNOWN,
        "run_explanation": views.explanation(records.CONSOLE_RUN_UNKNOWN),
    }


def _post_start(handler: ConsoleHandler, review_id: object, form: dict) -> None:
    state = handler.console_state
    if form != {}:
        handler._refuse(pages.CONSOLE_FORM_INVALID)
        return
    result = console.start_run(state.workspace, review_id, real_root=state.real_root)
    if result.code not in _HELD_CODES:
        handler._refuse(result.code)
        return
    outcome = (result.code, result.value["exit_code"], _run_id_of(result.value["envelope"]))
    with state.results_lock:
        state.results.pop(review_id, None)
        state.results[review_id] = outcome
        while len(state.results) > RESULTS_LIMIT:
            del state.results[next(iter(state.results))]
    # D90-07: a well-formed run id lands on Run Status; any other keeps the result page.
    run_id = _redirect_run_id(result.value["envelope"])
    if run_id is not None:
        handler._redirect(route_path("run_status", run_id))
        return
    handler._redirect(route_path("result", review_id))


def _get_result(handler: ConsoleHandler, review_id: object, form: dict) -> None:
    state = handler.console_state
    found = _review_or_refuse(handler, review_id)
    if found is None:
        return
    with state.results_lock:
        outcome = state.results.get(review_id)
    line = _run_line(state, review_id)
    page = pages.render_result(
        review_id,
        outcome,
        run_link=line.get("run_link"),
        run_note=line.get("run_note"),
        run_explanation=line.get("run_explanation"),
    )
    _html(handler, 200, page)


# Phase 90 plan 08: the inspection routes (D90-05, D90-08, D90-10). Each reads only through the
# core with the launch's workspace; a non-OK code renders the coded-refusal view.
def _refuse_view(
    handler: ConsoleHandler,
    code: str,
    run_id: object,
    *,
    count: int | None = None,
    links: tuple[tuple[str, str], ...] = (),
    self_link: bool = True,
) -> None:
    """The coded-refusal view of an inspection code, at its status (Disclosures 3, 4)."""
    shown = STATUS_OF.get(code, _OTHER_STATUS)
    page = views.render_coded_refusal(
        code, run_id, count=count, links=links, self_link=self_link
    )
    _html(handler, shown, page)


def _held_result_path(state: ConsoleState, run_id: object) -> str | None:
    """The Start result path of the review whose start result this launch holds for `run_id`,
    or None (CR90-IN-09, D91-11). It reads launch memory only, never the store or the ledger
    (R90-P2); the most recently held match wins (agent pick)."""
    with state.results_lock:
        held = [
            review_id
            for review_id, outcome in state.results.items()
            if type(outcome) is tuple and len(outcome) == 3 and outcome[2] == run_id
        ]
    if not held:
        return None
    return route_path("result", held[-1])


def _get_runs(handler: ConsoleHandler, subject: object, form: dict) -> None:
    state = handler.console_state
    listed = console.list_runs(state.workspace, real_root=state.real_root)
    if listed.code != records.CONSOLE_OK:
        _refuse_view(handler, listed.code, None)
        return
    _html(handler, 200, views.render_runs_index(listed.value))


def _get_run_status(handler: ConsoleHandler, subject: object, form: dict) -> None:
    state = handler.console_state
    status = console.run_status(state.workspace, subject, real_root=state.real_root)
    result_path = _held_result_path(state, subject)
    links = ((result_path, "Start result"),) if result_path is not None else ()
    if status.code != records.CONSOLE_OK:
        _refuse_view(handler, status.code, subject, links=links)
        return
    if status.value["results_code"] == records.CONSOLE_RUN_NOT_FIXTURE:
        # CR90G-IN-01 (ruling R91-F01 option a): this refusal does not link to its own page.
        _refuse_view(
            handler, records.CONSOLE_RUN_NOT_FIXTURE, subject, links=links, self_link=False
        )
        return
    # Disclosure 6, amended by CR90-WR-02: every results code other than the label code is shown
    # inline on a 200 Run Status page.
    _html(handler, 200, views.render_run_status(status.value, result_path=result_path))


def _get_run_results(handler: ConsoleHandler, subject: object, form: dict) -> None:
    state = handler.console_state
    results = console.run_results(state.workspace, subject, real_root=state.real_root)
    if results.code != records.CONSOLE_OK:
        _refuse_view(handler, results.code, subject)
        return
    _html(handler, 200, views.render_results(subject, results.value))


def _get_control_detail(handler: ConsoleHandler, subject: object, form: dict) -> None:
    state = handler.console_state
    run_id, control_id = subject
    detail = console.control_detail(state.workspace, run_id, control_id, real_root=state.real_root)
    if detail.code != records.CONSOLE_OK:
        _refuse_view(handler, detail.code, run_id)
        return
    _html(handler, 200, views.render_control_detail(run_id, detail.value))


# Phase 90 plan 09: the Export page and its two downloads (D90-11, D90-12, D90-13). The bytes
# are the core's, served unaltered; nothing is written and no filename comes from the request.
def _download(handler: ConsoleHandler, body: bytes, content_type: str, filename: str) -> None:
    """A 200 attachment of one of the two fixed filenames (Disclosure 5)."""
    disposition = 'attachment; filename="' + filename + '"'
    handler._respond(200, body, content_type, extra=(("Content-Disposition", disposition),))


def _get_run_export(handler: ConsoleHandler, subject: object, form: dict) -> None:
    state = handler.console_state
    status = console.run_status(state.workspace, subject, real_root=state.real_root)
    if status.code != records.CONSOLE_OK:
        _refuse_view(handler, status.code, subject)
        return
    if status.value["sealed"] is not True:
        _refuse_view(handler, records.CONSOLE_RUN_NOT_SEALED, subject)
        return
    # CR90-WR-01 (D90-11): no download is offered while the results step refuses.
    if status.value["results_code"] != records.CONSOLE_OK:
        _refuse_view(handler, status.value["results_code"], subject)
        return
    # CR90G-WR-01 (D90-12, R90-C6): a refusing report step replaces only the report link;
    # results.json stays offered.
    report_answer = console.report_download(state.workspace, subject, real_root=state.real_root)
    if report_answer.code == records.CONSOLE_OK:
        _html(handler, 200, views.render_export(subject))
        return
    count = report_answer.value if report_answer.code == records.CONSOLE_REPORT_MISMATCH else None
    page = views.render_export(subject, report_code=report_answer.code, count=count)
    _html(handler, 200, page)


def _get_report_download(handler: ConsoleHandler, subject: object, form: dict) -> None:
    state = handler.console_state
    found = console.report_download(state.workspace, subject, real_root=state.real_root)
    if found.code != records.CONSOLE_OK:
        count = found.value if found.code == records.CONSOLE_REPORT_MISMATCH else None
        _refuse_view(handler, found.code, subject, count=count)
        return
    _download(handler, found.value.encode("utf-8"), _MARKDOWN, _REPORT_FILENAME)


def _get_results_download(handler: ConsoleHandler, subject: object, form: dict) -> None:
    state = handler.console_state
    found = console.results_download(state.workspace, subject, real_root=state.real_root)
    if found.code != records.CONSOLE_OK:
        _refuse_view(handler, found.code, subject)
        return
    _download(handler, found.value, _JSON, _RESULTS_FILENAME)


ROUTES: Final[dict[tuple[str, str], object]] = {
    ("GET", "new_review"): _get_new_review,
    ("GET", "stylesheet"): _get_stylesheet,
    ("POST", "reviews"): _post_reviews,
    ("GET", "target"): _get_target,
    ("GET", "plan"): _get_plan,
    ("GET", "authorize"): _get_authorize,
    ("POST", "approve"): _post_approve,
    ("POST", "start"): _post_start,
    ("GET", "result"): _get_result,
    ("GET", "runs"): _get_runs,
    ("GET", "run_status"): _get_run_status,
    ("GET", "run_results"): _get_run_results,
    ("GET", "control_detail"): _get_control_detail,
    ("GET", "run_export"): _get_run_export,
    ("GET", "report_download"): _get_report_download,
    ("GET", "results_download"): _get_results_download,
}


def make_handler(state: ConsoleState) -> type[BaseHTTPRequestHandler]:
    """A handler class bound to one launch's state."""

    class _Bound(ConsoleHandler):
        console_state = state

    return _Bound


class _ConsoleServer(ThreadingHTTPServer):
    """The console's HTTP server (CR89-IN-05, CR89-IN-06, developer ruling R92-S4).

    allow_reuse_address is False, so no SO_REUSEADDR is set: on Windows it would let another
    process bind the same port. daemon_threads is False and block_on_close stays True, so
    server_close joins an in-flight request thread and a Ctrl-C no longer kills a start mid-way.
    The exit code after a Ctrl-C stays 0 (R92-S4); that part of CR89-IN-06 is not changed.
    """

    allow_reuse_address = False
    daemon_threads = False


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
    try:
        httpd = _ConsoleServer(address, make_handler(state))
    except OSError:
        sys.stderr.write("console refused: " + BIND_FAILED_CODE + "\n")
        return 2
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
