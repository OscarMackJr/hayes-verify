"""Phase 68: the RiskMVP fetch command over a recorded opener, end to end (DFETCH-01, DE2E-01).

What this proves. `hayes_verify.riskmvp_fetch` issues only the six ruled GET requests, refuses
another repository, commit, scheme, host or method before any request is built or the token is
read (R68-01, D68-06 a), refuses a missing or malformed token before any opener call (D68-06 b),
error replies and redirects with no partial set left (D68-06 c), a blob whose bytes do not hash
to its sha with nothing written (D68-06 d), zero or several workflow blobs before any blob GET
(R68-04), an existing `--out` (D68-10) and any argument shape but the two absolute flags
(R68-03); reads its token once, in `main()`, from its own variable (D68-03, D68-09); prints the
set path and its digest and never the token (D68-11); is a `python -m` module only (D68-12).
Its output is byte-identical to the stage-1 retained set and accepted unchanged by the run
service's `--retained-set` flag (SC2), and that run seals offline with the pre-registered
package, the indirect binding chain and the existing "not a live assessment" sentence (SC4,
R68-02). Two rules are shown load-bearing by an in-memory disarm.

What this does not prove. Anything about the real GitHub API. The corpus under every
recording is the Phase 30 synthetic corpus (`tests/fixtures/demo1b/transport/`); nothing here
is a live capture, no test reaches the network (the netblock is asserted installed), and the
token is the synthetic one, set only through monkeypatch.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_riskmvp_fetch.py
"""

from __future__ import annotations

import ast
import hashlib
import json
import re
import sys
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Final

import demo1b_recorded_github as double
import pytest
import run_service_retained_stage1 as stage1
from demo3_fixture_run_corpus import CLEAN_DIRECTORY
from test_run_service_authorization import VALID_REQUEST
from test_run_service_command import _argv, _command_case, _envelope_of
from test_run_service_command import _main as _entry_main
from test_run_service_retained_entry import (
    BASE_CORPUS_SHA256,
    MATERIALISED_SHA256,
    RETAINED_PACKAGE_SHA256,
    SET_SHA256,
)
from test_run_service_retained_gates import SIX_RULED_URLS, UNRULED_URL

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_request as request_contract
import hayes_verify.run_service_store as store
from hayes_verify import demo1b_github_transport as transport
from hayes_verify import riskmvp_fetch
from hayes_verify import run_service_retained as retained

# Pre-registered ground truth (68-02-PLAN.md § Pre-registered facts), typed once.
TERMINAL_RECORD_SHA256: Final[str] = (
    "a5ae4e93999a249735d79290a15f4061e231a05cb57f098ae1ad1007f1ec5ca0"
)
TERMINAL_MANIFEST_SHA256: Final[str] = (
    "5130103da65b0ed6f152b4c07560b9764cbabf5a132ebb60669b5fd1000cb1f1"
)
EMS_COMMIT_2_0_3: Final[str] = "1544dc19ba235d732c832d1651895550ed5a265d"
PROFILE_DIGEST_2_0_3: Final[str] = (
    "7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c"
)
TOKEN: Final[str] = double.SYNTHETIC_CLASSIC_TOKEN
NOT_LIVE: Final[str] = "It is not a live assessment."
OTHER_COMMIT: Final[str] = "0" * 40
# The credential sweep's two token shapes.
TOKEN_SHAPE_RE: Final[re.Pattern[str]] = re.compile(
    r"gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{40,}"
)

REPOSITORY_URL: Final[str] = SIX_RULED_URLS[0]
TREE_URL: Final[str] = SIX_RULED_URLS[2]
BLOB_URL: Final[str] = SIX_RULED_URLS[3]
OTHER_REPOSITORY_URL: Final[str] = "https://api.github.com/repos/oscarmackjr-twg/OtherRepository"
PLAIN_HTTP_URL: Final[str] = "http://api.github.com/repos/oscarmackjr-twg/RiskMVP"
OTHER_HOST_URL: Final[str] = "https://example.com/repos/oscarmackjr-twg/RiskMVP"
RETAINED_RECORD_IDS: Final[tuple[str, ...]] = ("EV-0017", "EV-0019", "EV-0020")
RETAINED_FORMAT_CONSTANTS: Final[tuple[str, ...]] = (
    "RETAINED_RESPONSES_DIRNAME",
    "INDEX_NAME",
    "MATERIALISED_DIRNAME",
    "INDEX_RECORD_KIND",
    "SET_DIGEST_RECORD_KIND",
    "ORIGIN_RETAINED",
    "ORIGIN_FIXTURE",
    "RETAINED_SOURCE_PREFIX",
    "WORKFLOW_PATH_PATTERN",
)
BANNED_IMPORT_ROOTS: Final[frozenset[str]] = frozenset(
    {"subprocess", "runpy", "importlib", "socket", "urllib"}
)


# ---------------------------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------------------------


class _Recorded:
    """The opener and clock the armed fixture injects in place of main's own choice."""

    def __init__(self) -> None:
        self.opener: object = double.RecordedOpener()
        self.clock: Callable[[], str] = double.fixed_clock
        self.armed = False


@pytest.fixture
def recorded_fetch(monkeypatch: pytest.MonkeyPatch) -> Iterator[_Recorded]:
    recorded = _Recorded()
    real_make_fetch = riskmvp_fetch.make_fetch

    def _make_fetch(
        *,
        token_provider: Callable[[], str],
        clock: Callable[[], str],
        opener: object = None,
    ) -> Callable[[str], object]:
        assert opener is None, "main must not choose its own opener"
        return real_make_fetch(
            token_provider=token_provider, clock=recorded.clock, opener=recorded.opener
        )

    monkeypatch.setattr(riskmvp_fetch, "make_fetch", _make_fetch)
    monkeypatch.setenv(riskmvp_fetch.TOKEN_ENV_VAR_NAME, TOKEN)
    recorded.armed = True
    yield recorded


def _run(
    recorded: _Recorded, capsys: pytest.CaptureFixture, argv: list[str]
) -> tuple[int, list[str], str]:
    """The file's only call of the fetch command's `main`."""
    assert recorded.armed
    capsys.readouterr()
    status = riskmvp_fetch.main(argv)
    captured = capsys.readouterr()
    return status, captured.out.splitlines(), captured.err


def _argv_for(out: Path, fixture: Path = CLEAN_DIRECTORY) -> list[str]:
    return ["--out", str(out), "--fixture-dir", str(fixture)]


def _outs(tmp_path: Path, name: str = "outs") -> Path:
    """A fresh empty directory under `tmp_path` that holds one `--out` and nothing else."""
    parent = tmp_path / name
    parent.mkdir(parents=True)
    return parent


def _listing(directory: Path) -> list[str]:
    return sorted(child.name for child in Path(directory).iterdir())


def _files_of(root: Path) -> dict[str, bytes]:
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in sorted(Path(root).rglob("*"))
        if path.is_file()
    }


def _token_findings(text: str) -> list[str]:
    findings: list[str] = []
    if TOKEN in text:
        findings.append("token")
    if TOKEN_SHAPE_RE.search(text):
        findings.append("token shape")
    return findings


def _refusal(call: Callable[[], object]) -> str | None:
    try:
        call()
    except riskmvp_fetch.TransportRefusedError as exc:
        return exc.code
    return None


def _fetch_refusal(method: str, url: str) -> str | None:
    try:
        riskmvp_fetch._require_admitted(method, url)
    except riskmvp_fetch.TransportRefusedError as exc:
        return exc.code
    return None


def _transport_refusal(method: str, url: str) -> str | None:
    try:
        transport._require_admitted(method, url)
    except transport.TransportRefusedError as exc:
        return exc.code
    return None


def _reply(
    status: int | None,
    headers: tuple[tuple[str, str], ...] = (),
    body: bytes = b"{}",
    error: str | None = None,
) -> riskmvp_fetch.RawReply:
    return riskmvp_fetch.RawReply(status=status, headers=headers, body=body, error=error)


def _transport_classification(url: str, reply: riskmvp_fetch.RawReply) -> str | None:
    return transport.classify_response(
        transport.TransportResponse(
            url=url,
            status=reply.status,
            headers=reply.headers,
            body=reply.body,
            error=reply.error,
            retrieved_at_utc=double.FIXED_RETRIEVED_AT_UTC,
        )
    )


class _RaisingOpener(double.RecordedOpener):
    """Records every request, then raises on the blob URL as a reset connection would."""

    def __call__(self, request: object) -> object:
        reply = super().__call__(request)
        if request.full_url == BLOB_URL:  # type: ignore[attr-defined]
            raise ConnectionResetError("connection reset")
        return reply


def _tree_entries(corpus: dict) -> list:
    [entry] = [item for item in corpus["responses"] if item["url"] == TREE_URL]
    return entry["body"]["tree"]


def _corpus_without_workflow_blob() -> dict:
    corpus = double.deep_copy_corpus()
    entries = _tree_entries(corpus)
    entries[:] = [
        item
        for item in entries
        if not (item["type"] == "blob" and item["path"].startswith(".github/workflows/"))
    ]
    return corpus


def _corpus_with_two_workflow_blobs() -> dict:
    corpus = double.deep_copy_corpus()
    _tree_entries(corpus).append(
        {
            "mode": "100644",
            "path": ".github/workflows/second.yaml",
            "sha": "b4" * 20,
            "size": 1,
            "type": "blob",
        }
    )
    return corpus


def _corpus_with_altered_blob() -> dict:
    corpus = double.deep_copy_corpus()
    [entry] = [item for item in corpus["responses"] if item["url"] == BLOB_URL]
    content = entry["body"]["content"]
    entry["body"]["content"] = ("B" if content[0] == "A" else "A") + content[1:]
    assert entry["body"]["content"] != content
    return corpus


def _enclosing_top_level(tree: ast.Module, node: ast.AST) -> str | None:
    for statement in tree.body:
        if isinstance(statement, (ast.FunctionDef, ast.ClassDef)) and any(
            child is node for child in ast.walk(statement)
        ):
            return statement.name
    return None


def _opener_less_make_fetch_calls(source: str) -> list[str | None]:
    """The enclosing top-level name of every `make_fetch(...)` call passing no `opener=`."""
    tree = ast.parse(source)
    found: list[str | None] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        name = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", None)
        if name == "make_fetch" and not any(k.arg == "opener" for k in node.keywords):
            found.append(_enclosing_top_level(tree, node))
    return sorted(found, key=str)


def _fetch_main_calls(source: str) -> list[str | None]:
    """The enclosing top-level name of every `riskmvp_fetch.main(...)` call."""
    tree = ast.parse(source)
    found: list[str | None] = []
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "main"
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "riskmvp_fetch"
        ):
            found.append(_enclosing_top_level(tree, node))
    return sorted(found, key=str)


def _banned_imports(source: str) -> list[str]:
    """Every imported module root of `source` that can spawn a process or open a socket."""
    found: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            roots = [alias.name.split(".")[0] for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            roots = [(node.module or "").split(".")[0]]
        else:
            continue
        found.extend(root for root in roots if root in BANNED_IMPORT_ROOTS)
    return found


def _module_tree() -> ast.Module:
    return ast.parse(Path(riskmvp_fetch.__file__).read_text(encoding="utf-8"))


def _opener_proxy_arguments() -> list[str] | None:
    """The unparsed arguments of the `ProxyHandler(...)` call inside the module-level
    `_OPENER = urllib.request.build_opener(...)`, or None when there is none."""
    for statement in _module_tree().body:
        if not (
            isinstance(statement, ast.AnnAssign)
            and isinstance(statement.target, ast.Name)
            and statement.target.id == "_OPENER"
            and isinstance(statement.value, ast.Call)
        ):
            continue
        for argument in statement.value.args:
            if (
                isinstance(argument, ast.Call)
                and ast.unparse(argument.func) == "urllib.request.ProxyHandler"
            ):
                return [ast.unparse(value) for value in argument.args] + [
                    ast.unparse(keyword) for keyword in argument.keywords
                ]
    return None


def _function_segment(path: str, name: str) -> str | None:
    source = Path(path).read_text(encoding="utf-8")
    tree = ast.parse(source)
    [node] = [
        item for item in tree.body if isinstance(item, ast.FunctionDef) and item.name == name
    ]
    return ast.get_source_segment(source, node)


def _success(recorded: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path) -> Path:
    out = _outs(tmp_path) / "set"
    status, lines, err = _run(recorded, capsys, _argv_for(out))
    assert (status, err) == (riskmvp_fetch.EXIT_OK, ""), lines
    return out


# ---------------------------------------------------------------------------------------------
# SC1 / DFETCH-01: the requests, the refusals and the token
# ---------------------------------------------------------------------------------------------


def test_the_fetch_issues_only_get_requests_on_the_ruled_paths(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    _success(recorded_fetch, capsys, tmp_path)
    assert recorded_fetch.opener.requests == [  # type: ignore[attr-defined]
        ("GET", url, "Bearer " + TOKEN) for url in SIX_RULED_URLS
    ]


def test_an_off_allowlist_request_is_refused_before_any_request(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    built: list[str] = []
    real_request = riskmvp_fetch.urllib.request.Request

    def counting_request(*args: object, **kwargs: object) -> object:
        built.append("request")
        return real_request(*args, **kwargs)

    monkeypatch.setattr(riskmvp_fetch.urllib.request, "Request", counting_request)
    provided: list[str] = []

    def provider() -> str:
        provided.append("token")
        return TOKEN

    opener = double.RecordedOpener()
    cases = (
        ("GET", OTHER_REPOSITORY_URL, "TRANSPORT_PATH_REFUSED"),
        ("GET", riskmvp_fetch.commit_url(commit_sha=OTHER_COMMIT), "FETCH_COMMIT_REFUSED"),
        ("GET", UNRULED_URL, "TRANSPORT_PATH_REFUSED"),
        ("GET", PLAIN_HTTP_URL, "TRANSPORT_SCHEME_REFUSED"),
        ("GET", OTHER_HOST_URL, "TRANSPORT_HOST_REFUSED"),
        *(
            (method, REPOSITORY_URL, "TRANSPORT_METHOD_REFUSED")
            for method in ("POST", "PUT", "DELETE", "PATCH")
        ),
    )
    for method, url, code in cases:

        def call(method: str = method, url: str = url) -> object:
            return riskmvp_fetch.github_get(
                url,
                method=method,
                token_provider=provider,
                clock=double.fixed_clock,
                opener=opener,
            )

        assert _refusal(call) == code, (method, url)
    assert provided == []
    assert opener.requests == []
    assert built == []

    # Positive control: the same counter counts one admitted GET exactly once.
    def admitted() -> object:
        return riskmvp_fetch.github_get(
            REPOSITORY_URL, token_provider=provider, clock=double.fixed_clock, opener=opener
        )

    assert _refusal(admitted) is None
    assert built == ["request"]
    assert len(opener.requests) == 1
    assert provided == ["token"]

    fetch = riskmvp_fetch.make_fetch(
        token_provider=provider, clock=double.fixed_clock, opener=opener
    )
    refused = _refusal(lambda: riskmvp_fetch.read_commit(fetch, commit_sha=OTHER_COMMIT))
    assert refused == riskmvp_fetch.FETCH_COMMIT_REFUSED
    assert len(opener.requests) == 1
    assert built == ["request"]
    assert provided == ["token"]


def test_a_missing_or_empty_token_is_refused_before_any_opener_call(
    recorded_fetch: _Recorded,
    capsys: pytest.CaptureFixture,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    name = riskmvp_fetch.TOKEN_ENV_VAR_NAME
    monkeypatch.delenv(name)
    parent = _outs(tmp_path, "deleted")
    status, lines, _err = _run(recorded_fetch, capsys, _argv_for(parent / "set"))
    assert lines == [f"refusal: {riskmvp_fetch.FETCH_TOKEN_ABSENT}"]
    assert status == riskmvp_fetch.EXIT_REFUSED
    assert recorded_fetch.opener.requests == []  # type: ignore[attr-defined]
    assert _listing(parent) == []

    monkeypatch.setenv(name, "")
    parent = _outs(tmp_path, "empty")
    status, lines, _err = _run(recorded_fetch, capsys, _argv_for(parent / "set"))
    assert lines == [f"refusal: {riskmvp_fetch.FETCH_TOKEN_ABSENT}"]
    assert status == riskmvp_fetch.EXIT_REFUSED
    assert recorded_fetch.opener.requests == []  # type: ignore[attr-defined]
    assert _listing(parent) == []

    monkeypatch.setenv(name, "with a space")
    parent = _outs(tmp_path, "spaced")
    status, lines, _err = _run(recorded_fetch, capsys, _argv_for(parent / "set"))
    assert lines[0] == f"refusal: {riskmvp_fetch.FETCH_TOKEN_REFUSED}"
    assert status == riskmvp_fetch.EXIT_REFUSED
    assert recorded_fetch.opener.requests == []  # type: ignore[attr-defined]
    assert _listing(parent) == []


def test_error_replies_are_refused_and_leave_no_set(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    rate_limited = (("X-RateLimit-Remaining", "0"),)
    cases: tuple[tuple[str, riskmvp_fetch.RawReply], ...] = (
        (BLOB_URL, _reply(401)),
        (BLOB_URL, _reply(403)),
        (BLOB_URL, _reply(403, rate_limited)),
        (BLOB_URL, _reply(404)),
        (BLOB_URL, _reply(429)),
        (BLOB_URL, _reply(500)),
        (BLOB_URL, _reply(503)),
        (BLOB_URL, _reply(302, body=b"")),
        (BLOB_URL, _reply(None, body=b"", error="URLError: TimeoutError")),
        (REPOSITORY_URL, _reply(404)),
    )
    for number, (url, reply) in enumerate(cases):
        recorded_fetch.opener = double.RecordedOpener(overrides={url: reply})
        parent = _outs(tmp_path, f"reply{number}")
        status, lines, _err = _run(recorded_fetch, capsys, _argv_for(parent / "set"))
        expected = _transport_classification(url, reply)
        assert expected is not None
        assert lines == [
            f"refusal: {riskmvp_fetch.FETCH_READ_REFUSED}",
            f"detail: {expected}",
        ], (url, reply)
        assert status == riskmvp_fetch.EXIT_REFUSED
        assert len(recorded_fetch.opener.requests) == (4 if url == BLOB_URL else 1)
        assert _listing(parent) == [], (url, reply)

    recorded_fetch.opener = _RaisingOpener()
    parent = _outs(tmp_path, "raising")
    status, lines, _err = _run(recorded_fetch, capsys, _argv_for(parent / "set"))
    assert lines == [
        f"refusal: {riskmvp_fetch.FETCH_READ_REFUSED}",
        "detail: TransportFailure: ResponseFailure: ConnectionResetError",
    ]
    assert status == riskmvp_fetch.EXIT_REFUSED
    assert len(recorded_fetch.opener.requests) == 4
    assert _listing(parent) == []


def test_a_blob_not_matching_its_sha_is_refused_and_no_set_is_written(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    recorded_fetch.opener = double.RecordedOpener(_corpus_with_altered_blob())
    parent = _outs(tmp_path)
    status, lines, _err = _run(recorded_fetch, capsys, _argv_for(parent / "set"))
    assert lines == [
        f"refusal: {riskmvp_fetch.FETCH_READ_REFUSED}",
        "detail: TARGET_REF_MOVED: blob content does not hash to its sha",
    ]
    assert status == riskmvp_fetch.EXIT_REFUSED
    assert _listing(parent) == []


def test_zero_or_several_workflow_blobs_are_refused(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    cases = (
        ("zero", _corpus_without_workflow_blob(), "0 workflow blobs"),
        ("two", _corpus_with_two_workflow_blobs(), "2 workflow blobs"),
    )
    for name, corpus, detail in cases:
        recorded_fetch.opener = double.RecordedOpener(corpus)
        parent = _outs(tmp_path, name)
        status, lines, _err = _run(recorded_fetch, capsys, _argv_for(parent / "set"))
        assert lines == [
            f"refusal: {riskmvp_fetch.FETCH_WORKFLOW_BLOB_COUNT}",
            f"detail: {detail}",
        ], name
        assert status == riskmvp_fetch.EXIT_REFUSED
        requested = [url for _method, url, _auth in recorded_fetch.opener.requests]
        assert requested == list(SIX_RULED_URLS[:3]), name
        assert _listing(parent) == [], name


def test_the_token_is_read_only_in_main_from_the_named_variable() -> None:
    tree = _module_tree()
    parents: dict[int, ast.AST] = {}
    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            parents[id(child)] = parent

    environ_names = [
        node for node in ast.walk(tree) if isinstance(node, ast.Name) and node.id == "environ"
    ]
    environ_attributes = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Attribute) and node.attr == "environ"
    ]
    assert environ_names == []
    assert len(environ_attributes) == 1
    environ = environ_attributes[0]
    assert _enclosing_top_level(tree, environ) == "main"
    get = parents[id(environ)]
    assert isinstance(get, ast.Attribute) and get.attr == "get"
    call = parents[id(get)]
    assert isinstance(call, ast.Call) and call.func is get
    assert call.keywords == []
    assert len(call.args) == 1
    argument = call.args[0]
    assert isinstance(argument, ast.Name)
    assert argument.id == "TOKEN_ENV_VAR_NAME"

    for banned in ("getenv", "putenv"):
        references = [
            node
            for node in ast.walk(tree)
            if (isinstance(node, ast.Name) and node.id == banned)
            or (isinstance(node, ast.Attribute) and node.attr == banned)
        ]
        assert references == [], banned
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            assert all(alias.name.split(".")[0] != "logging" for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            assert (node.module or "").split(".")[0] != "logging"


def test_the_token_variable_name_is_pinned() -> None:
    assert riskmvp_fetch.TOKEN_ENV_VAR_NAME == "HAYES_FETCH_GITHUB_TOKEN"
    assert riskmvp_fetch.TOKEN_ENV_VAR_NAME != transport.CREDENTIAL_ENV_VAR_NAME


def test_an_existing_output_directory_is_refused(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    parent = _outs(tmp_path, "directory")
    out = parent / "set"
    out.mkdir()
    (out / "keep.txt").write_bytes(b"keep\n")
    before = _files_of(parent)
    status, lines, _err = _run(recorded_fetch, capsys, _argv_for(out))
    assert lines == [f"refusal: {riskmvp_fetch.FETCH_OUTPUT_EXISTS}"]
    assert status == riskmvp_fetch.EXIT_REFUSED
    assert recorded_fetch.opener.requests == []  # type: ignore[attr-defined]
    assert _files_of(parent) == before
    assert _listing(parent) == ["set"]
    assert _listing(out) == ["keep.txt"]

    parent = _outs(tmp_path, "file")
    out = parent / "set"
    out.write_bytes(b"keep\n")
    status, lines, _err = _run(recorded_fetch, capsys, _argv_for(out))
    assert lines == [f"refusal: {riskmvp_fetch.FETCH_OUTPUT_EXISTS}"]
    assert status == riskmvp_fetch.EXIT_REFUSED
    assert recorded_fetch.opener.requests == []  # type: ignore[attr-defined]
    assert out.read_bytes() == b"keep\n"
    assert _listing(parent) == ["set"]

    parent = _outs(tmp_path, "partial")
    out = parent / "set"
    (parent / ("set" + riskmvp_fetch.TEMP_SUFFIX)).mkdir()
    status, lines, _err = _run(recorded_fetch, capsys, _argv_for(out))
    assert lines == [f"refusal: {riskmvp_fetch.FETCH_OUTPUT_REFUSED}"]
    assert status == riskmvp_fetch.EXIT_REFUSED
    assert recorded_fetch.opener.requests == []  # type: ignore[attr-defined]
    assert _listing(parent) == ["set" + riskmvp_fetch.TEMP_SUFFIX]


def test_main_prints_the_set_path_and_its_sha256(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    out = _outs(tmp_path) / "set"
    status, lines, err = _run(recorded_fetch, capsys, _argv_for(out))
    assert status == riskmvp_fetch.EXIT_OK
    assert lines == [f"retained_set_directory: {out}", f"retained_set_sha256: {SET_SHA256}"]
    assert err == ""
    assert retained.retained_set_sha256(out) == SET_SHA256


def test_no_exit_path_prints_or_writes_the_token(
    recorded_fetch: _Recorded,
    capsys: pytest.CaptureFixture,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert _token_findings("x" + TOKEN) == ["token", "token shape"]
    texts: list[str] = []
    codes: list[str] = []

    def run(name: str, opener: object, prepare: Callable[[Path], object] | None = None) -> None:
        recorded_fetch.opener = opener
        out = _outs(tmp_path, name) / "set"
        if prepare is not None:
            prepare(out)
        _status, lines, err = _run(recorded_fetch, capsys, _argv_for(out))
        texts.extend(["\n".join(lines), err])
        codes.append(lines[0])

    run("success", double.RecordedOpener())
    name = riskmvp_fetch.TOKEN_ENV_VAR_NAME
    monkeypatch.delenv(name)
    run("deleted", double.RecordedOpener())
    monkeypatch.setenv(name, "")
    run("empty", double.RecordedOpener())
    monkeypatch.setenv(name, "with a space")
    run("spaced", double.RecordedOpener())
    monkeypatch.setenv(name, TOKEN)
    run("not_found", double.RecordedOpener(overrides={BLOB_URL: _reply(404)}))
    run("raising", _RaisingOpener())
    run("blob", double.RecordedOpener(_corpus_with_altered_blob()))
    run("workflow", double.RecordedOpener(_corpus_without_workflow_blob()))
    run("existing", double.RecordedOpener(), lambda out: out.mkdir())

    def raising_build_index(*_args: object, **_kwargs: object) -> object:
        raise RuntimeError(TOKEN)

    monkeypatch.setattr(riskmvp_fetch, "build_index", raising_build_index)
    run("failed", double.RecordedOpener())

    assert codes == [
        f"retained_set_directory: {tmp_path / 'success' / 'set'}",
        f"refusal: {riskmvp_fetch.FETCH_TOKEN_ABSENT}",
        f"refusal: {riskmvp_fetch.FETCH_TOKEN_ABSENT}",
        f"refusal: {riskmvp_fetch.FETCH_TOKEN_REFUSED}",
        f"refusal: {riskmvp_fetch.FETCH_READ_REFUSED}",
        f"refusal: {riskmvp_fetch.FETCH_READ_REFUSED}",
        f"refusal: {riskmvp_fetch.FETCH_READ_REFUSED}",
        f"refusal: {riskmvp_fetch.FETCH_WORKFLOW_BLOB_COUNT}",
        f"refusal: {riskmvp_fetch.FETCH_OUTPUT_EXISTS}",
        f"refusal: {riskmvp_fetch.FETCH_FAILED}",
    ]
    assert texts[-2] == f"refusal: {riskmvp_fetch.FETCH_FAILED}\ndetail: RuntimeError"
    assert _listing(tmp_path / "failed") == []
    for text in texts:
        assert _token_findings(text) == [], text
    written = [path for path in sorted(tmp_path.rglob("*")) if path.is_file()]
    assert written, "vacuous: the success run wrote no file"
    for path in written:
        text = path.read_bytes().decode("utf-8", errors="replace")
        assert _token_findings(text) == [], path.name


def test_the_command_is_a_python_m_module() -> None:
    tree = _module_tree()
    guards = [
        node
        for node in tree.body
        if isinstance(node, ast.If)
        and isinstance(node.test, ast.Compare)
        and isinstance(node.test.left, ast.Name)
        and node.test.left.id == "__name__"
        and len(node.test.ops) == 1
        and isinstance(node.test.ops[0], ast.Eq)
        and len(node.test.comparators) == 1
        and isinstance(node.test.comparators[0], ast.Constant)
        and node.test.comparators[0].value == "__main__"
    ]
    assert len(guards) == 1
    [guard] = guards
    assert guard.orelse == []
    assert [ast.unparse(statement) for statement in guard.body] == ["sys.exit(main())"]
    docstring = ast.get_docstring(tree)
    assert docstring is not None
    assert "-m hayes_verify.riskmvp_fetch --out" in docstring
    pyproject = Path(riskmvp_fetch.__file__).resolve().parents[2] / "pyproject.toml"
    assert "riskmvp" not in pyproject.read_text(encoding="utf-8")


def test_the_arguments_are_two_absolute_flags(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    parent = _outs(tmp_path)
    out = parent / "set"
    fixture = str(CLEAN_DIRECTORY)
    bad: dict[str, list[str]] = {
        "no_arguments": [],
        "out_only": ["--out", str(out)],
        "fixture_dir_only": ["--fixture-dir", fixture],
        "relative_out": ["--out", "relative/set", "--fixture-dir", fixture],
        "relative_fixture_dir": ["--out", str(out), "--fixture-dir", "relative/fixture"],
        "flag_twice": ["--out", str(out), "--out", str(parent / "other")],
        "unknown_flag": ["--out", str(out), "--other", fixture],
        "flag_equals_value": ["--out=" + str(out), "--fixture-dir", fixture],
        "value_starting_with_dashes": ["--out", "--fixture-dir", "--fixture-dir", fixture],
    }
    for name, argv in bad.items():
        status, lines, _err = _run(recorded_fetch, capsys, argv)
        assert status == riskmvp_fetch.EXIT_USAGE, name
        assert lines[:1] == [f"refusal: {riskmvp_fetch.FETCH_ARGUMENTS_REFUSED}"], name
        assert recorded_fetch.opener.requests == [], name  # type: ignore[attr-defined]
        assert _listing(parent) == [], name
    reordered = ["--fixture-dir", fixture, "--out", str(out)]
    status, lines, _err = _run(recorded_fetch, capsys, reordered)
    assert status == riskmvp_fetch.EXIT_OK
    assert lines == [f"retained_set_directory: {out}", f"retained_set_sha256: {SET_SHA256}"]


def test_the_fixture_directory_must_be_the_expected_corpus(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    assert riskmvp_fetch.BASE_FIXTURE_CORPUS_SHA256 == BASE_CORPUS_SHA256
    missing = tmp_path / "missing"
    without_manifest = tmp_path / "without_manifest"
    without_manifest.mkdir()
    changed = tmp_path / "changed"
    changed.mkdir()
    manifest = json.loads((CLEAN_DIRECTORY / fixture_run.MANIFEST_NAME).read_bytes())
    manifest["records"][0]["content_text"] += " changed"
    (changed / fixture_run.MANIFEST_NAME).write_bytes(json.dumps(manifest).encode("utf-8"))
    for name, fixture in (
        ("missing", missing),
        ("without_manifest", without_manifest),
        ("changed", changed),
    ):
        parent = _outs(tmp_path / "outs", name)
        status, lines, _err = _run(recorded_fetch, capsys, _argv_for(parent / "set", fixture))
        assert lines[:1] == [f"refusal: {riskmvp_fetch.FETCH_FIXTURE_REFUSED}"], name
        assert status == riskmvp_fetch.EXIT_REFUSED, name
        assert recorded_fetch.opener.requests == [], name  # type: ignore[attr-defined]
        assert _listing(parent) == [], name


def test_no_phase_68_test_opens_a_socket() -> None:
    # (a) the netblock is installed for this session.
    assert getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True
    # (b) the file's one opener-less make_fetch call: the real opener is blocked.
    response = riskmvp_fetch.make_fetch(token_provider=lambda: TOKEN, clock=double.fixed_clock)(
        riskmvp_fetch.repository_url()
    )
    assert response.status is None
    assert response.error == "URLError: NetworkAccessBlockedError"
    source = Path(__file__).read_text(encoding="utf-8")
    # (c) every other make_fetch call of this file passes an opener; a planted one is reported.
    this_test = "test_no_phase_68_test_opens_a_socket"
    assert _opener_less_make_fetch_calls(source) == [this_test]
    planted_fetch = (
        "\ndef _sneak():\n    return riskmvp_fetch.make_fetch(token_provider=None, clock=None)\n"
    )
    assert _opener_less_make_fetch_calls(source + planted_fetch) == ["_sneak", this_test]
    # (d) main is called only through the fixture-armed `_run`; a planted call is reported.
    assert _fetch_main_calls(source) == ["_run"]
    planted_main = "\ndef _sneak():\n    return riskmvp_fetch.main([])\n"
    assert _fetch_main_calls(source + planted_main) == ["_run", "_sneak"]
    # (e) no process or network module is imported; a planted import is reported.
    assert _banned_imports(source) == []
    assert _banned_imports(source + "\nimport socket\n") == ["socket"]


# ---------------------------------------------------------------------------------------------
# SC2, R68-01: the output is the set the run service accepts; the fetch only narrows
# ---------------------------------------------------------------------------------------------


def test_the_fetch_output_is_accepted_unchanged_by_the_retained_set_flag(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    out = _success(recorded_fetch, capsys, tmp_path)
    base = fixture_run.load_fixture(CLEAN_DIRECTORY)
    view = retained.verify_retained_set(out, base)
    assert view["retained_set_sha256"] == SET_SHA256
    assert retained.acceptance_problem(out, base, VALID_REQUEST) is None
    built = stage1.build_retained_set(tmp_path / "stage1")
    fetched, stage_one = _files_of(out), _files_of(built["root"])
    assert len(fetched) == 14
    assert sorted(fetched) == sorted(stage_one)
    for name in sorted(fetched):
        assert fetched[name] == stage_one[name], name


def test_the_fetch_allowlist_only_narrows_the_transport(monkeypatch: pytest.MonkeyPatch) -> None:
    other_commit_url = riskmvp_fetch.commit_url(commit_sha=OTHER_COMMIT)
    urls = (
        *dict.fromkeys(SIX_RULED_URLS),
        other_commit_url,
        OTHER_REPOSITORY_URL,
        UNRULED_URL,
        REPOSITORY_URL + "/contents/README.md",
        TREE_URL.removesuffix("?recursive=1"),
        PLAIN_HTTP_URL,
        OTHER_HOST_URL,
        REPOSITORY_URL + "/",
        REPOSITORY_URL.replace("oscarmackjr-twg", "OSCARMACKJR-TWG"),
    )
    admitted: list[tuple[str, str]] = []
    narrowed: list[tuple[str, str, str]] = []
    for method in ("GET", "POST", "HEAD"):
        for url in urls:
            fetch_code = _fetch_refusal(method, url)
            transport_code = _transport_refusal(method, url)
            if fetch_code is None:
                assert transport_code is None, (method, url)
                admitted.append((method, url))
            if transport_code is not None:
                assert fetch_code == transport_code, (method, url)
            elif fetch_code is not None:
                narrowed.append((method, url, fetch_code))
    assert admitted == [("GET", url) for url in dict.fromkeys(SIX_RULED_URLS)]
    assert narrowed == [("GET", other_commit_url, riskmvp_fetch.FETCH_COMMIT_REFUSED)]

    assert riskmvp_fetch.REFUSAL_CODES[:4] == transport.TRANSPORT_REFUSAL_CODES
    assert [pattern.pattern for pattern in riskmvp_fetch.RULED_URL_PATTERNS] == [
        pattern.pattern for pattern in transport.RULED_URL_PATTERNS
    ]
    assert riskmvp_fetch.ALLOWED_HTTP_METHODS == transport.ALLOWED_HTTP_METHODS
    assert riskmvp_fetch.RECORDED_HEADER_NAMES == transport.RECORDED_HEADER_NAMES
    assert riskmvp_fetch.API_VERSION == transport.API_VERSION
    assert riskmvp_fetch.ACCEPT_MEDIA_TYPE == transport.ACCEPT_MEDIA_TYPE

    rate_limited = (("X-RateLimit-Remaining", "0"),)
    statuses = (
        (200, ()),
        (301, ()),
        (302, ()),
        (303, ()),
        (307, ()),
        (308, ()),
        (401, ()),
        (403, ()),
        (403, rate_limited),
        (404, ()),
        (422, ()),
        (429, ()),
        (500, ()),
        (None, ()),
    )
    for status, headers in statuses:
        fields = {
            "url": REPOSITORY_URL,
            "status": status,
            "headers": headers,
            "body": b"{}",
            "error": "URLError: TimeoutError" if status is None else None,
            "retrieved_at_utc": double.FIXED_RETRIEVED_AT_UTC,
        }
        assert riskmvp_fetch.classify_response(
            riskmvp_fetch.TransportResponse(**fields)
        ) == transport.classify_response(transport.TransportResponse(**fields)), status

    # An explicit `ProxyHandler({})` replaces the default one; registering no `<scheme>_open`
    # hook, it is dropped by `add_handler`, so the built opener carries no proxy handler at all.
    assert _opener_proxy_arguments() == ["{}"]
    handlers = riskmvp_fetch._OPENER.handlers
    assert not any(
        isinstance(handler, riskmvp_fetch.urllib.request.ProxyHandler) for handler in handlers
    )
    assert not any(hasattr(handler, "https_proxy_open") for handler in handlers)
    redirects = [
        handler
        for handler in handlers
        if isinstance(handler, riskmvp_fetch.urllib.request.HTTPRedirectHandler)
    ]
    assert len(redirects) == 1
    assert redirects[0].redirect_request(None, None, 302, "Found", {}, REPOSITORY_URL) is None


def test_the_materialise_copy_equals_the_verifier_s() -> None:
    fetch_segment = _function_segment(riskmvp_fetch.__file__, "materialise")
    verifier_segment = _function_segment(retained.__file__, "materialise")
    assert fetch_segment is not None
    assert fetch_segment == verifier_segment
    for name in RETAINED_FORMAT_CONSTANTS:
        assert getattr(riskmvp_fetch, name) == getattr(retained, name), name

    opener = double.RecordedOpener()
    fetch = riskmvp_fetch.make_fetch(
        token_provider=lambda: TOKEN, clock=double.fixed_clock, opener=opener
    )
    blob = riskmvp_fetch.read_blob(fetch, blob_sha=double.CI_BLOB_SHA)
    assert blob.read_error is None
    text = blob.value.decode("utf-8")  # type: ignore[union-attr]
    body_sha256 = hashlib.sha256(blob.response.body).hexdigest()
    base = fixture_run.load_fixture(CLEAN_DIRECTORY)
    bodies = {artifact_id: body_sha256 for artifact_id, _slot, _record in riskmvp_fetch.BINDINGS}
    index = riskmvp_fetch.build_index(base, bodies)
    texts = {record_id: text for _artifact, _slot, record_id in riskmvp_fetch.BINDINGS}
    fetched = riskmvp_fetch.materialise(base, index, texts)
    assert fetched == retained.materialise(base, index, texts)
    assert fetched != base


# ---------------------------------------------------------------------------------------------
# DE2E-01 / SC4 / R68-02: the fetched set seals offline through the run service
# ---------------------------------------------------------------------------------------------


def test_the_fetch_output_seals_offline_through_the_run_service(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    out = _outs(tmp_path) / "set"
    status, lines, _err = _run(recorded_fetch, capsys, _argv_for(out))
    assert status == riskmvp_fetch.EXIT_OK
    printed = lines[1].removeprefix("retained_set_sha256: ")
    before = _files_of(out)

    case = _command_case(tmp_path)
    status, text, _err = _entry_main(capsys, [*_argv(case), "--retained-set", str(out)])
    envelope = _envelope_of(text)
    assert (status, envelope["terminal_state"]) == (0, "SEALED"), envelope
    roots = {"store_root": case["store_root"], "repository_root": case["repository_root"]}
    manifest_bytes, _events = store.read_run(run_id=envelope["run_id"], **roots)
    package, terminal_bytes = store.read_sealed_files(run_id=envelope["run_id"], **roots)
    assert package is not None and terminal_bytes is not None
    assert hashlib.sha256(package).hexdigest() == RETAINED_PACKAGE_SHA256
    assert hashlib.sha256(terminal_bytes).hexdigest() == TERMINAL_RECORD_SHA256
    manifest = json.loads(manifest_bytes)
    terminal = json.loads(terminal_bytes)
    package_document = json.loads(package)
    assert manifest["ems_authority_pin"]["ems_commit"] == EMS_COMMIT_2_0_3
    assert manifest["profile_document_sha256"] == PROFILE_DIGEST_2_0_3
    assert PROFILE_DIGEST_2_0_3 == request_contract.APPROVED_PROFILE_DIGEST

    # The indirect chain: set sha -> manifest -> terminal record, and the package's corpus digest.
    assert terminal["manifest_sha256"] == hashlib.sha256(manifest_bytes).hexdigest()
    assert terminal["manifest_sha256"] == TERMINAL_MANIFEST_SHA256
    assert manifest["retained_set_sha256"] == printed == SET_SHA256
    index = json.loads((out / riskmvp_fetch.INDEX_NAME).read_bytes())
    corpus_digest = package_document["bindings"]["fixture_corpus_sha256"]
    assert corpus_digest == index["materialised_manifest_sha256"] == MATERIALISED_SHA256
    assert corpus_digest != BASE_CORPUS_SHA256
    materialised = json.loads(
        (out / riskmvp_fetch.MATERIALISED_DIRNAME / fixture_run.MANIFEST_NAME).read_bytes()
    )
    sources = {
        record["evidence_record_id"]: record["source"] for record in materialised["records"]
    }
    origins = {entry["evidence_record_id"]: entry["origin"] for entry in index["records"]}
    for record_id in RETAINED_RECORD_IDS:
        assert sources[record_id].startswith("fixture:retained/"), record_id
        assert origins[record_id] == "RETAINED_GITHUB_RESPONSE", record_id

    # Recorded, not live (R68-02): the existing sentence, and no other "live" anywhere.
    for document in (package.decode("utf-8"), terminal_bytes.decode("utf-8")):
        assert NOT_LIVE in document
        assert document.lower().count("live") == 1
    assert _files_of(out) == before


# ---------------------------------------------------------------------------------------------
# Load-bearing: each rule check is RED (AssertionError) with its rule disarmed in memory
# ---------------------------------------------------------------------------------------------


def _assert_other_commit_refused() -> None:
    opener = double.RecordedOpener()

    def call() -> object:
        return riskmvp_fetch.github_get(
            riskmvp_fetch.commit_url(commit_sha=OTHER_COMMIT),
            token_provider=lambda: TOKEN,
            clock=double.fixed_clock,
            opener=opener,
        )

    assert _refusal(call) == riskmvp_fetch.FETCH_COMMIT_REFUSED
    assert opener.requests == []


def test_the_commit_narrowing_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_other_commit_refused()
    with monkeypatch.context() as disarm:
        disarm.setattr(riskmvp_fetch, "_REQUEST_CHECKS", riskmvp_fetch._REQUEST_CHECKS[:4])
        assert len(riskmvp_fetch._REQUEST_CHECKS) == 4
        with pytest.raises(AssertionError) as red:
            _assert_other_commit_refused()
    print("RED", type(red.value).__name__, str(red.value).splitlines()[0])
    assert riskmvp_fetch.FETCH_COMMIT_REFUSED in str(red.value)
    assert len(riskmvp_fetch._REQUEST_CHECKS) == 5
    _assert_other_commit_refused()


def _assert_existing_out_refused(
    recorded: _Recorded, capsys: pytest.CaptureFixture, parent: Path
) -> None:
    out = _outs(parent) / "set"
    out.mkdir()
    (out / "keep.txt").write_bytes(b"keep\n")
    before = _files_of(out.parent)
    recorded.opener = double.RecordedOpener()
    status, lines, _err = _run(recorded, capsys, _argv_for(out))
    assert lines[:1] == [f"refusal: {riskmvp_fetch.FETCH_OUTPUT_EXISTS}"]
    assert status == riskmvp_fetch.EXIT_REFUSED
    assert recorded.opener.requests == []  # type: ignore[attr-defined]
    assert _files_of(out.parent) == before
    assert _listing(out.parent) == ["set"]


def test_the_existing_output_refusal_is_load_bearing(
    recorded_fetch: _Recorded,
    capsys: pytest.CaptureFixture,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _assert_existing_out_refused(recorded_fetch, capsys, tmp_path / "armed")
    with monkeypatch.context() as disarm:
        disarm.setattr(riskmvp_fetch, "_output_problem", lambda _out: None)
        with pytest.raises(AssertionError) as red:
            _assert_existing_out_refused(recorded_fetch, capsys, tmp_path / "disarmed")
    with capsys.disabled():
        print("RED", type(red.value).__name__, str(red.value).splitlines()[0])
    assert riskmvp_fetch.FETCH_OUTPUT_EXISTS in str(red.value)
    _assert_existing_out_refused(recorded_fetch, capsys, tmp_path / "restored")
