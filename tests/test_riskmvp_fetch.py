"""Phase 68: the RiskMVP fetch command over a recorded opener, end to end (DFETCH-01, DE2E-01).

What this proves. `hayes_verify.riskmvp_fetch` issues only the six ruled GET requests, refuses
another repository, commit, scheme, host or method before any request is built or the token is
read (R68-01, D68-06 a), refuses a missing or malformed token before any opener call (D68-06 b),
error replies and redirects with no partial set left (D68-06 c), a blob whose bytes do not hash
to its sha with nothing written (D68-06 d), zero or several entries at
`.github/workflows/ci.yml` before any blob GET, selecting the blob at that exact path and
ignoring every other workflow file (R68-04 as amended by D74.1-01), an existing `--out`
(D68-10) and any argument shape but the two absolute flags (R68-03); reads its token once, in
`main()`, from its own variable (D68-03, D68-09); prints the set path and its digest and never
the token (D68-11); is a `python -m` module only (D68-12).
Its output is byte-identical to the stage-1 retained set and accepted unchanged by the run
service's `--retained-set` flag (SC2), and that run seals offline with the pre-registered
package, the indirect binding chain and the existing "not a live assessment" sentence (SC4,
R68-02). Two rules are shown load-bearing by an in-memory disarm. Gap plan 68-05 (R68-14) adds
every read refusal of the copied reads, a pin of the copies to their DEMO-1B origin, and the
Phase 30 TLS and redirect-dispatch gates over the fetch's own transport, each with an in-memory
disarm.

What this does not prove. Anything about the real GitHub API. The corpus under every
recording is the Phase 30 synthetic corpus (`tests/fixtures/demo1b/transport/`); nothing here
is a live capture, no test reaches the network (the netblock is asserted installed), and the
token is the synthetic one, set only through monkeypatch.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_riskmvp_fetch.py
"""

from __future__ import annotations

import ast
import base64
import hashlib
import io
import json
import re
import sys
import types
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Final, NamedTuple

import demo1b_recorded_github as double
import pytest
import run_service_retained_stage1 as stage1
from demo3_fixture_run_corpus import CLEAN_DIRECTORY
from test_demo1b_github_transport import (
    _FORBIDDEN_TLS_NAMES,
    _FOREIGN_REDIRECT_TARGET,
    _GITHUB_RECORDED_3XX_HEADERS,
    _REAL_SHAPE_REDIRECT_TARGETS,
    _REDIRECT_STATUSES,
    _CannedGitHubHttps,
    _drive_a_redirect,
    _names_and_attrs,
    _redirect_problems,
    _tls_problems,
)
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
    "fc9f6bbfa829d197b423e7b00176f85fe03922f6a563f7a8ecad58741c354bf4"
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
# D74.1-01 (amends R68-04): the one workflow file whose blob serves all three slots.
CI_YML_PATH: Final[str] = ".github/workflows/ci.yml"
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
        # D72-01 / D72-04 (plan 72-03): the redirected v6.7 record and close-marker paths.
        self.record_path: Path = Path()
        self.marker_paths: tuple[Path, ...] = ()


@pytest.fixture
def recorded_fetch(
    monkeypatch: pytest.MonkeyPatch, tmp_path_factory: pytest.TempPathFactory
) -> Iterator[_Recorded]:
    recorded = _Recorded()
    # Plan 72-03: the fetch's v6.7 guard paths point into a fresh temporary home, so no fetch
    # test depends on, or can reach, the real `.planning/` record or close markers.
    home = tmp_path_factory.mktemp("v67guard")
    recorded.record_path = home / "record.json"
    recorded.marker_paths = (home / "marker-a.md", home / "marker-b.md")
    monkeypatch.setattr(riskmvp_fetch, "V67_CONSUMPTION_RECORD_PATH", recorded.record_path)
    monkeypatch.setattr(riskmvp_fetch, "V67_CLOSE_MARKER_PATHS", recorded.marker_paths)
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
    """The real tree's shape: ci.yml plus validate.yml (D74.1-01). The validate.yml sha is
    unrecorded, so a wrong selection would request an unrecorded URL."""
    corpus = double.deep_copy_corpus()
    _tree_entries(corpus).append(
        {
            "mode": "100644",
            "path": ".github/workflows/validate.yml",
            "sha": "b4" * 20,
            "size": 1,
            "type": "blob",
        }
    )
    return corpus


def _ci_yml_entry(entries: list) -> dict:
    [entry] = [
        item for item in entries if item["type"] == "blob" and item["path"] == CI_YML_PATH
    ]
    return entry


def _corpus_with_only_validate_yml() -> dict:
    """The one ci.yml blob entry renamed to validate.yml, its sha kept."""
    corpus = double.deep_copy_corpus()
    _ci_yml_entry(_tree_entries(corpus))["path"] = ".github/workflows/validate.yml"
    return corpus


def _corpus_with_near_miss_paths() -> dict:
    """The ci.yml blob entry replaced by blob entries with its sha at near-miss paths, and a
    tree entry at exactly `.github/workflows/ci.yml`."""
    corpus = double.deep_copy_corpus()
    entries = _tree_entries(corpus)
    entry = _ci_yml_entry(entries)
    entries.remove(entry)
    for path in (
        ".github/workflows/ci.yaml",
        ".github/workflows/CI.yml",
        "nested/.github/workflows/ci.yml",
    ):
        entries.append({**entry, "path": path})
    entries.append({"mode": "040000", "path": CI_YML_PATH, "sha": "b6" * 20, "type": "tree"})
    return corpus


def _corpus_with_two_ci_yml_blobs() -> dict:
    """One more blob entry at exactly `.github/workflows/ci.yml`."""
    corpus = double.deep_copy_corpus()
    _tree_entries(corpus).append(
        {"mode": "100644", "path": CI_YML_PATH, "sha": "b5" * 20, "size": 1, "type": "blob"}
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
    # D74.1-01 (amends R68-04): only blob entries at exactly `.github/workflows/ci.yml` count;
    # validate.yml, near-miss paths and a tree entry at that path count as none.
    cases = (
        ("zero", _corpus_without_workflow_blob(), 0),
        ("validate_only", _corpus_with_only_validate_yml(), 0),
        ("near_miss", _corpus_with_near_miss_paths(), 0),
        ("two_ci_yml", _corpus_with_two_ci_yml_blobs(), 2),
    )
    for name, corpus, count in cases:
        recorded_fetch.opener = double.RecordedOpener(corpus)
        parent = _outs(tmp_path, name)
        status, lines, _err = _run(recorded_fetch, capsys, _argv_for(parent / "set"))
        assert lines == [
            f"refusal: {riskmvp_fetch.FETCH_WORKFLOW_BLOB_COUNT}",
            f"detail: {count} blobs at {CI_YML_PATH}",
        ], name
        assert status == riskmvp_fetch.EXIT_REFUSED
        requested = [url for _method, url, _auth in recorded_fetch.opener.requests]
        assert requested == list(SIX_RULED_URLS[:3]), name
        assert _listing(parent) == [], name


def test_a_tree_with_ci_yml_and_validate_yml_retains_the_ci_yml_blob_in_each_slot(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    """D74.1-01: the real tree's shape (ci.yml plus validate.yml) is retained with the ci.yml
    blob in all three slots, and the run side accepts the set unchanged."""
    plain = _outs(tmp_path, "plain") / "set"
    status, lines, err = _run(recorded_fetch, capsys, _argv_for(plain))
    assert (status, err) == (riskmvp_fetch.EXIT_OK, ""), lines
    corpus = _corpus_with_two_workflow_blobs()
    recorded_fetch.opener = double.RecordedOpener(corpus)
    out = _outs(tmp_path, "two") / "set"
    status, lines, err = _run(recorded_fetch, capsys, _argv_for(out))
    assert (status, err) == (riskmvp_fetch.EXIT_OK, ""), lines
    assert recorded_fetch.opener.requests == [  # type: ignore[attr-defined]
        ("GET", url, "Bearer " + TOKEN) for url in SIX_RULED_URLS
    ]
    ci_sha = _ci_yml_entry(_tree_entries(corpus))["sha"]
    assert riskmvp_fetch.blob_url(blob_sha=ci_sha) == BLOB_URL
    requested = [url for _method, url, _auth in recorded_fetch.opener.requests]
    assert not [url for url in requested if "b4" * 20 in url]
    plain_files, two_files = _files_of(plain), _files_of(out)
    assert len(two_files) == 14
    assert sorted(two_files) == sorted(plain_files)
    for number in ("RESP-0004", "RESP-0005", "RESP-0006"):
        names = [
            name
            for name in two_files
            if name.startswith(f"{riskmvp_fetch.RETAINED_RESPONSES_DIRNAME}/{number}")
        ]
        assert len(names) >= 2, number
        for name in names:
            assert two_files[name] == plain_files[name], name
    tree_names = [
        name
        for name in two_files
        if name.startswith(f"{riskmvp_fetch.RETAINED_RESPONSES_DIRNAME}/RESP-0003")
    ]
    assert [name for name in tree_names if two_files[name] != plain_files[name]]
    base = fixture_run.load_fixture(CLEAN_DIRECTORY)
    assert retained.acceptance_problem(out, base, VALID_REQUEST) is None


def test_the_workflow_blob_path_is_the_ruled_ci_yml() -> None:
    """D74.1-01: the selected path is exactly `.github/workflows/ci.yml`, inside the run side's
    workflow path pattern."""
    assert getattr(riskmvp_fetch, "WORKFLOW_BLOB_PATH", None) == CI_YML_PATH
    assert re.fullmatch(riskmvp_fetch.WORKFLOW_PATH_PATTERN, CI_YML_PATH) is not None
    assert riskmvp_fetch.WORKFLOW_PATH_PATTERN == retained.WORKFLOW_PATH_PATTERN


def test_the_ci_yml_selection_is_load_bearing(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    """Disarm A restores the R68-04 one-blob pattern rule in memory: the two-file tree is then
    refused. Disarm B drops the several-check: two ci.yml entries are then retained."""
    runs = iter(range(1000))

    def fetch_once(corpus: dict) -> tuple[int, list[str], list[str]]:
        recorded_fetch.opener = double.RecordedOpener(corpus)
        out = _outs(tmp_path, f"run{next(runs)}") / "set"
        status, lines, _err = _run(recorded_fetch, capsys, _argv_for(out))
        requested = [url for _method, url, _auth in recorded_fetch.opener.requests]
        return status, lines, requested

    refused_two = [
        f"refusal: {riskmvp_fetch.FETCH_WORKFLOW_BLOB_COUNT}",
        f"detail: 2 blobs at {CI_YML_PATH}",
    ]

    def assert_armed() -> None:
        status, lines, _requested = fetch_once(_corpus_with_two_workflow_blobs())
        assert status == riskmvp_fetch.EXIT_OK, lines
        status, lines, requested = fetch_once(_corpus_with_two_ci_yml_blobs())
        assert (status, lines) == (riskmvp_fetch.EXIT_REFUSED, refused_two)
        assert requested == list(SIX_RULED_URLS[:3])

    before = _module_sha256()
    original = riskmvp_fetch.workflow_blob_sha
    assert_armed()
    one_blob_rule = _Mutant(
        "workflow_blob_sha",
        'entry["path"] == WORKFLOW_BLOB_PATH',
        're.fullmatch(WORKFLOW_PATH_PATTERN, entry["path"])',
        ("two_files",),
    )
    disarmed = _disarmed(one_blob_rule)
    with pytest.MonkeyPatch.context() as disarm:
        disarm.setattr(riskmvp_fetch, "workflow_blob_sha", disarmed)
        status, lines, requested = fetch_once(_corpus_with_two_workflow_blobs())
    assert (status, lines) == (riskmvp_fetch.EXIT_REFUSED, refused_two)
    assert requested == list(SIX_RULED_URLS[:3])
    with capsys.disabled():
        print("RED workflow_blob_sha one_blob_rule", lines[0])
    several_check = _Mutant(
        "workflow_blob_sha", "if len(found) != 1:", "if not found:", ("two_ci_yml",)
    )
    disarmed = _disarmed(several_check)
    with pytest.MonkeyPatch.context() as disarm:
        disarm.setattr(riskmvp_fetch, "workflow_blob_sha", disarmed)
        status, lines, _requested = fetch_once(_corpus_with_two_ci_yml_blobs())
    assert status == riskmvp_fetch.EXIT_OK, lines
    with capsys.disabled():
        print("RED workflow_blob_sha several_check", status)
    assert riskmvp_fetch.workflow_blob_sha is original
    assert_armed()
    assert _module_sha256() == before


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
    assert lines == [
        f"refusal: {riskmvp_fetch.FETCH_OUTPUT_REFUSED}",
        f"detail: temp sibling exists: {parent / ('set' + riskmvp_fetch.TEMP_SUFFIX)}",
    ]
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


# ---------------------------------------------------------------------------------------------
# CR68-WR-01 (R68-14): every read refusal of the copied reads, driven through main, and the copy
# pinned to its DEMO-1B origin
# ---------------------------------------------------------------------------------------------

COMMIT_URL: Final[str] = SIX_RULED_URLS[1]
# Every top-level function or class the fetch shares by name with the DEMO-1B transport (R68-01).
COPIED_FROM_TRANSPORT: Final[tuple[str, ...]] = (
    "RawReply",
    "Read",
    "TransportPreconditionError",
    "TransportRefusedError",
    "TransportResponse",
    "_NoRedirectHandler",
    "_decode_json_object",
    "_filter_recorded_headers",
    "_host_is_the_api_host",
    "_method_is_allowed",
    "_path_is_ruled",
    "_reply_from_http_error",
    "_require_admitted",
    "_require_full_sha",
    "_require_valid_instant",
    "_require_valid_token",
    "_scheme_is_https",
    "_urllib_open",
    "blob_url",
    "classify_response",
    "commit_url",
    "github_get",
    "make_fetch",
    "read_blob",
    "read_commit",
    "read_repository",
    "read_tree",
    "repository_url",
    "tree_url",
)
NOT_JSON: Final[str] = "MalformedBody: not a JSON object"
COMMIT_TREE_SHA: Final[str] = "MalformedBody: commit tree sha"
TREE_TRUNCATED: Final[str] = "PaginationTruncated: tree truncated"


class _ReadCase(NamedTuple):
    """One read refusal: a fresh recorded opener, the detail main must print, and the number of
    requests the opener sees before the refusal."""

    name: str
    opener: Callable[[], object]
    detail: str
    requests: int


class _Mutant(NamedTuple):
    """One refusal disarmed in memory: `old` replaced by `new` once in the named function's own
    source, and the cases that must then turn RED."""

    function: str
    old: str
    new: str
    cases: tuple[str, ...]


def _body_opener(url: str, body: bytes) -> object:
    return double.RecordedOpener(overrides={url: _reply(200, body=body)})


def _changed_body_opener(url: str, change: Callable[[dict], object]) -> object:
    """A recorded opener over a deep-copied corpus whose body at `url` is changed in memory."""
    corpus = double.deep_copy_corpus()
    [entry] = [item for item in corpus["responses"] if item["url"] == url]
    change(entry["body"])
    return double.RecordedOpener(corpus)


def _not_utf8_opener() -> object:
    """A corpus whose one workflow blob holds bytes that are not UTF-8, at their own git sha: the
    tree lists that sha, and its blob URL serves those bytes with the matching size."""
    data = b"name: ci\n\xff\xfe\n"
    sha = hashlib.sha1(b"blob %d\x00" % len(data) + data, usedforsecurity=False).hexdigest()
    corpus = double.deep_copy_corpus()
    [workflow] = [
        item
        for item in _tree_entries(corpus)
        if item["type"] == "blob" and item["path"].startswith(".github/workflows/")
    ]
    workflow["sha"] = sha
    [entry] = [item for item in corpus["responses"] if item["url"] == BLOB_URL]
    entry["url"] = riskmvp_fetch.blob_url(blob_sha=sha)
    entry["body"].update(sha=sha, content=base64.b64encode(data).decode("ascii"), size=len(data))
    return double.RecordedOpener(corpus)


JSON_CASES: Final[tuple[_ReadCase, ...]] = (
    _ReadCase("undecodable", lambda: _body_opener(REPOSITORY_URL, b"\xff\xfe"), NOT_JSON, 1),
    _ReadCase("not_json", lambda: _body_opener(REPOSITORY_URL, b"not json"), NOT_JSON, 1),
    _ReadCase("array", lambda: _body_opener(REPOSITORY_URL, b"[]"), NOT_JSON, 1),
)
COMMIT_CASES: Final[tuple[_ReadCase, ...]] = (
    _ReadCase(
        "commit_sha",
        lambda: _changed_body_opener(COMMIT_URL, lambda body: body.update(sha="f" * 40)),
        "TARGET_REF_MOVED: commit sha drift",
        2,
    ),
    _ReadCase(
        "tree_sha",
        lambda: _changed_body_opener(
            COMMIT_URL, lambda body: body["commit"]["tree"].update(sha="not-a-sha")
        ),
        COMMIT_TREE_SHA,
        2,
    ),
    _ReadCase(
        "commit_block",
        lambda: _changed_body_opener(COMMIT_URL, lambda body: body.update(commit="not-a-dict")),
        COMMIT_TREE_SHA,
        2,
    ),
)
TREE_CASES: Final[tuple[_ReadCase, ...]] = (
    _ReadCase(
        "tree_sha",
        lambda: _changed_body_opener(TREE_URL, lambda body: body.update(sha="f" * 40)),
        "TARGET_REF_MOVED: tree sha drift",
        3,
    ),
    _ReadCase(
        "truncated_true",
        lambda: _changed_body_opener(TREE_URL, lambda body: body.update(truncated=True)),
        TREE_TRUNCATED,
        3,
    ),
    _ReadCase(
        "truncated_missing",
        lambda: _changed_body_opener(TREE_URL, lambda body: body.pop("truncated")),
        TREE_TRUNCATED,
        3,
    ),
    _ReadCase(
        "entries",
        lambda: _changed_body_opener(TREE_URL, lambda body: body.update(tree="not-a-list")),
        "MalformedBody: tree entries",
        3,
    ),
)
BLOB_CASES: Final[tuple[_ReadCase, ...]] = (
    _ReadCase(
        "blob_sha",
        lambda: _changed_body_opener(BLOB_URL, lambda body: body.update(sha="f" * 40)),
        "TARGET_REF_MOVED: blob sha drift",
        4,
    ),
    _ReadCase(
        "encoding",
        lambda: _changed_body_opener(BLOB_URL, lambda body: body.update(encoding="utf-8")),
        "MalformedBody: blob encoding",
        4,
    ),
    _ReadCase(
        "content",
        lambda: _changed_body_opener(BLOB_URL, lambda body: body.update(content="not-base64!!!")),
        "MalformedBody: blob content",
        4,
    ),
    _ReadCase(
        "size",
        lambda: _changed_body_opener(BLOB_URL, lambda body: body.update(size=body["size"] + 1)),
        "MalformedBody: blob size",
        4,
    ),
)
UTF8_CASES: Final[tuple[_ReadCase, ...]] = (
    _ReadCase("not_utf8", _not_utf8_opener, "MalformedBody: blob is not UTF-8", 4),
)

JSON_MUTANTS: Final[tuple[_Mutant, ...]] = (
    _Mutant(
        "_decode_json_object",
        f'json.JSONDecodeError):\n        return None, "{NOT_JSON}"',
        "json.JSONDecodeError):\n        return {}, None",
        ("undecodable", "not_json"),
    ),
    _Mutant("_decode_json_object", "if not isinstance(decoded, dict):", "if False:", ("array",)),
)
COMMIT_MUTANTS: Final[tuple[_Mutant, ...]] = (
    _Mutant("read_commit", 'if value.get("sha") != commit_sha:', "if False:", ("commit_sha",)),
    _Mutant(
        "read_commit",
        "if not isinstance(tree_sha, str) or not _FULL_SHA_RE.fullmatch(tree_sha):",
        "if False:",
        ("tree_sha", "commit_block"),
    ),
)
TREE_MUTANTS: Final[tuple[_Mutant, ...]] = (
    _Mutant("read_tree", 'if value.get("sha") != tree_sha:', "if False:", ("tree_sha",)),
    # The review's mutation: `is True` lets a tree with no `truncated` key through.
    _Mutant(
        "read_tree",
        'value.get("truncated") is not False',
        'value.get("truncated") is True',
        ("truncated_missing",),
    ),
    _Mutant(
        "read_tree",
        'elif value.get("truncated") is not False:',
        "elif False:",
        ("truncated_true", "truncated_missing"),
    ),
    _Mutant(
        "read_tree", 'elif not isinstance(value.get("tree"), list):', "elif False:", ("entries",)
    ),
)
BLOB_MUTANTS: Final[tuple[_Mutant, ...]] = (
    _Mutant("read_blob", 'if body_value.get("sha") != blob_sha:', "if False:", ("blob_sha",)),
    _Mutant(
        "read_blob", 'elif body_value.get("encoding") != "base64":', "elif False:", ("encoding",)
    ),
    _Mutant(
        "read_blob",
        'read_error = "MalformedBody: blob content"',
        "read_error = None",
        ("content",),
    ),
    # The review's other mutation: the declared-size comparison removed.
    _Mutant("read_blob", "if declared_size != len(decoded_bytes):", "if False:", ("size",)),
)
UTF8_MUTANTS: Final[tuple[_Mutant, ...]] = (
    _Mutant(
        "_retain_into",
        'texts[record_id] = data.decode("utf-8")',
        'texts[record_id] = data.decode("utf-8", "replace")',
        ("not_utf8",),
    ),
)


def _module_sha256() -> str:
    return hashlib.sha256(Path(riskmvp_fetch.__file__).read_bytes()).hexdigest()


def _assert_read_refused(
    recorded: _Recorded, capsys: pytest.CaptureFixture, parent: Path, case: _ReadCase
) -> None:
    recorded.opener = case.opener()
    out = _outs(parent, case.name) / "set"
    status, lines, _err = _run(recorded, capsys, _argv_for(out))
    expected = [f"refusal: {riskmvp_fetch.FETCH_READ_REFUSED}", f"detail: {case.detail}"]
    assert lines == expected, f"{case.name}: expected {case.detail!r}, got {lines!r}"
    assert status == riskmvp_fetch.EXIT_REFUSED, case.name
    assert len(recorded.opener.requests) == case.requests, case.name  # type: ignore[attr-defined]
    assert _listing(out.parent) == [], case.name


def _disarmed(mutant: _Mutant) -> Callable[..., object]:
    """`mutant.function` compiled in memory from its own source with `mutant.old` replaced once
    by `mutant.new`, over a copy of the module's namespace. Nothing is written to disk."""
    segment = _function_segment(riskmvp_fetch.__file__, mutant.function)
    assert segment is not None
    assert segment.count(mutant.old) == 1, mutant
    namespace = dict(vars(riskmvp_fetch))
    mutated = segment.replace(mutant.old, mutant.new)
    code = compile(mutated, f"<disarmed {mutant.function}>", "exec")
    exec(code, namespace)  # noqa: S102 -- an in-memory disarm over a namespace copy
    return namespace[mutant.function]


def _assert_each_disarm_is_red(
    recorded: _Recorded,
    capsys: pytest.CaptureFixture,
    tmp_path: Path,
    cases: tuple[_ReadCase, ...],
    mutants: tuple[_Mutant, ...],
) -> None:
    """Armed, every case is refused. Each mutant, set in memory, makes each of its cases' checks
    raise AssertionError naming the case's detail; restored, every case is refused again."""
    before = _module_sha256()
    by_name = {case.name: case for case in cases}
    for case in cases:
        _assert_read_refused(recorded, capsys, tmp_path / "armed", case)
    for number, mutant in enumerate(mutants):
        original = getattr(riskmvp_fetch, mutant.function)
        disarmed = _disarmed(mutant)
        for name in mutant.cases:
            case = by_name[name]
            with pytest.MonkeyPatch.context() as disarm:
                disarm.setattr(riskmvp_fetch, mutant.function, disarmed)
                with pytest.raises(AssertionError) as red:
                    _assert_read_refused(recorded, capsys, tmp_path / f"disarmed{number}", case)
            with capsys.disabled():
                print("RED", mutant.function, name, type(red.value).__name__)
            assert repr(case.detail) in str(red.value), (mutant, name)
        assert getattr(riskmvp_fetch, mutant.function) is original
        for case in cases:
            _assert_read_refused(recorded, capsys, tmp_path / f"restored{number}", case)
    assert _module_sha256() == before


def test_a_body_that_is_not_a_json_object_is_refused_and_no_set_is_written(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    for case in JSON_CASES:
        _assert_read_refused(recorded_fetch, capsys, tmp_path, case)


def test_a_commit_body_off_its_sha_or_tree_is_refused_and_no_set_is_written(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    for case in COMMIT_CASES:
        _assert_read_refused(recorded_fetch, capsys, tmp_path, case)


def test_a_tree_body_off_its_sha_truncated_or_without_entries_is_refused(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    for case in TREE_CASES:
        _assert_read_refused(recorded_fetch, capsys, tmp_path, case)


def test_a_blob_body_off_its_sha_encoding_content_or_size_is_refused(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    for case in BLOB_CASES:
        _assert_read_refused(recorded_fetch, capsys, tmp_path, case)


def test_a_blob_that_is_not_utf8_is_refused_and_no_set_is_written(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    for case in UTF8_CASES:
        _assert_read_refused(recorded_fetch, capsys, tmp_path, case)


def test_the_json_object_refusal_is_load_bearing(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    _assert_each_disarm_is_red(recorded_fetch, capsys, tmp_path, JSON_CASES, JSON_MUTANTS)


def test_the_commit_refusals_are_load_bearing(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    _assert_each_disarm_is_red(recorded_fetch, capsys, tmp_path, COMMIT_CASES, COMMIT_MUTANTS)


def test_the_tree_refusals_are_load_bearing(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    _assert_each_disarm_is_red(recorded_fetch, capsys, tmp_path, TREE_CASES, TREE_MUTANTS)


def test_the_blob_refusals_are_load_bearing(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    _assert_each_disarm_is_red(recorded_fetch, capsys, tmp_path, BLOB_CASES, BLOB_MUTANTS)


def test_the_utf8_refusal_is_load_bearing(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    _assert_each_disarm_is_red(recorded_fetch, capsys, tmp_path, UTF8_CASES, UTF8_MUTANTS)


def _definitions(source: str) -> dict[str, str]:
    """Each top-level function or class of `source` as the `ast.dump` of its tree with every
    docstring dropped, so two copies that differ only in comments or docstrings dump the same."""
    found: dict[str, str] = {}
    for node in ast.parse(source).body:
        if not isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            continue
        for inner in ast.walk(node):
            if isinstance(inner, (ast.FunctionDef, ast.ClassDef)) and ast.get_docstring(inner):
                inner.body = inner.body[1:] or [ast.Pass()]
        found[node.name] = ast.dump(node)
    return found


def _assert_the_copies_equal_the_transport(fetch_source: str) -> None:
    fetch = _definitions(fetch_source)
    origin = _definitions(Path(transport.__file__).read_text(encoding="utf-8"))
    assert tuple(sorted(set(fetch) & set(origin))) == COPIED_FROM_TRANSPORT
    differ = [name for name in COPIED_FROM_TRANSPORT if fetch[name] != origin[name]]
    assert differ == [], "differs from the DEMO-1B source: " + ", ".join(differ)


def test_the_transport_copies_equal_the_demo1b_source() -> None:
    source = Path(riskmvp_fetch.__file__).read_text(encoding="utf-8")
    _assert_the_copies_equal_the_transport(source)
    # A docstring-only change is not a difference.
    docstring = '"""Exact strings, first match wins. Never raises."""'
    assert source.count(docstring) == 1
    _assert_the_copies_equal_the_transport(source.replace(docstring, '"""Changed."""'))


def test_the_transport_copy_pin_is_load_bearing() -> None:
    source = Path(riskmvp_fetch.__file__).read_text(encoding="utf-8")
    _assert_the_copies_equal_the_transport(source)
    mutants = [
        mutant
        for mutant in (*JSON_MUTANTS, *COMMIT_MUTANTS, *TREE_MUTANTS, *BLOB_MUTANTS)
        if mutant.function in COPIED_FROM_TRANSPORT
    ]
    assert len(mutants) == 12
    for mutant in mutants:
        segment = _function_segment(riskmvp_fetch.__file__, mutant.function)
        assert segment is not None and source.count(segment) == 1
        assert segment.count(mutant.old) == 1, mutant
        mutated = source.replace(segment, segment.replace(mutant.old, mutant.new), 1)
        with pytest.raises(AssertionError) as red:
            _assert_the_copies_equal_the_transport(mutated)
        print("RED pin", mutant.function, type(red.value).__name__)
        assert f"differs from the DEMO-1B source: {mutant.function}" in str(red.value), mutant
    _assert_the_copies_equal_the_transport(source)


# ---------------------------------------------------------------------------------------------
# CR68-WR-02 (R68-14): the Phase 30 TLS and redirect-dispatch gates, held to the fetch's own
# transport. The helpers are the DEMO-1B suite's own, imported unchanged; none reads `_OPENER`'s
# assignment, and every drive stays in process (a canned HTTPS reply, never a socket).
# ---------------------------------------------------------------------------------------------

FORBIDDEN_TLS_KEYWORDS: Final[frozenset[str]] = frozenset(
    {"context", "check_hostname", "cert_reqs", "verify_mode"}
)
TLS_PLANTS: Final[tuple[tuple[str, frozenset[str]], ...]] = (
    ("_OPENER.open(request, context=None)\n", frozenset({"context"})),
    ("urllib.request.HTTPSHandler(check_hostname=False)\n", frozenset({"check_hostname"})),
    ("ctx = ssl._create_unverified_context()\n", frozenset({"_create_unverified_context"})),
    ("ctx.verify_mode = ssl.CERT_NONE\n", frozenset({"CERT_NONE", "verify_mode"})),
)


def _tls_spellings(tree: ast.AST) -> set[str]:
    """The DEMO-1B gate's forbidden TLS names and attributes in `tree`, plus every call keyword in
    `FORBIDDEN_TLS_KEYWORDS` (a `context=` keyword is not a name, T-30-07)."""
    keywords = {
        keyword.arg
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        for keyword in node.keywords
        if keyword.arg in FORBIDDEN_TLS_KEYWORDS
    }
    return (_names_and_attrs(tree) & _FORBIDDEN_TLS_NAMES) | keywords


def _https_handler(opener: object) -> object:
    handlers = opener.handlers  # type: ignore[attr-defined]
    [handler] = [item for item in handlers if hasattr(item, "https_open")]
    return handler


def _following_opener() -> object:
    """The fetch's handlers plus the stdlib redirect handler, which follows."""
    request_module = riskmvp_fetch.urllib.request
    return request_module.build_opener(
        request_module.ProxyHandler({}),
        riskmvp_fetch._NoRedirectHandler,
        request_module.HTTPRedirectHandler,
    )


def _a_built_fetch_request() -> object:
    """The exact request `riskmvp_fetch.github_get` builds for the ruled repository URL, with the
    synthetic Bearer token -- captured by a stub opener, never sent."""
    captured: list[object] = []

    def _capture(request: object) -> riskmvp_fetch.RawReply:
        captured.append(request)
        return _reply(200)

    riskmvp_fetch.github_get(
        REPOSITORY_URL, token_provider=lambda: TOKEN, clock=double.fixed_clock, opener=_capture
    )
    [request] = captured
    request.timeout = riskmvp_fetch.REQUEST_TIMEOUT_SECONDS  # type: ignore[attr-defined]
    assert request.get_header("Authorization") == f"Bearer {TOKEN}"  # type: ignore[attr-defined]
    return request


def _assert_the_fetch_opener_verifies_tls() -> None:
    problems = _tls_problems(riskmvp_fetch._OPENER)
    assert problems == [], "tls: " + "; ".join(problems)
    _https_handler(riskmvp_fetch._OPENER)


def _assert_the_fetch_opener_refuses_redirects() -> None:
    problems = _redirect_problems(riskmvp_fetch._OPENER)
    assert problems == [], "redirect: " + "; ".join(problems)
    request = _a_built_fetch_request()
    for code in _REDIRECT_STATUSES:
        outcome, follow_ups = _drive_a_redirect(riskmvp_fetch._OPENER, request, code)
        assert follow_ups == [], f"redirect: {code} followed"
        assert isinstance(outcome, riskmvp_fetch.urllib.error.HTTPError), (code, outcome)
        assert outcome.code == code


def _assert_real_shaped_redirects_return_their_status() -> None:
    """Through the REAL fetch `_OPENER`, with only its HTTPS handler's `https_open` replaced by
    the DEMO-1B suite's canned GitHub-shaped reply: each 3xx at each target reaches
    `_urllib_open` as the stdlib's own `HTTPError` and comes back from `_reply_from_http_error`,
    and from `github_get`, as its own status, the three recorded headers and GitHub's body, after
    exactly one open; the HTTPS context is the same verifying object afterwards."""
    bearer = f"Bearer {TOKEN}"
    expected_call = (
        REPOSITORY_URL,
        riskmvp_fetch.API_HOST,
        bearer,
        riskmvp_fetch.REQUEST_TIMEOUT_SECONDS,
    )
    handler = _https_handler(riskmvp_fetch._OPENER)
    context = handler._context  # type: ignore[attr-defined]
    drives = 0
    for location in _REAL_SHAPE_REDIRECT_TARGETS:
        for code in _REDIRECT_STATUSES:
            case = (location, code)
            canned = _CannedGitHubHttps(code, location)
            with pytest.MonkeyPatch.context() as patch:
                patch.setitem(vars(handler), "https_open", canned.https_open)
                reply = riskmvp_fetch._urllib_open(_a_built_fetch_request())
            assert canned.calls == [expected_call], f"followed: {case}"
            expected = riskmvp_fetch.RawReply(
                status=code, headers=_GITHUB_RECORDED_3XX_HEADERS, body=canned.body, error=None
            )
            assert reply == expected, f"reply: {case}"

            canned = _CannedGitHubHttps(code, location)
            with pytest.MonkeyPatch.context() as patch:
                patch.setitem(vars(handler), "https_open", canned.https_open)
                response = riskmvp_fetch.github_get(
                    REPOSITORY_URL, token_provider=lambda: TOKEN, clock=double.fixed_clock
                )
            assert canned.calls == [expected_call], f"followed: {case}"
            assert response == riskmvp_fetch.TransportResponse(
                url=REPOSITORY_URL,
                status=code,
                headers=_GITHUB_RECORDED_3XX_HEADERS,
                body=canned.body,
                error=None,
                retrieved_at_utc=double.FIXED_RETRIEVED_AT_UTC,
            ), f"reply: {case}"
            assert riskmvp_fetch.classify_response(response) == f"Redirected: status={code}"
            drives += 2
    assert drives == 2 * len(_REAL_SHAPE_REDIRECT_TARGETS) * len(_REDIRECT_STATUSES) == 30
    assert "https_open" not in vars(handler)
    assert handler._context is context, "context swapped at call time"  # type: ignore[attr-defined]
    _assert_the_fetch_opener_verifies_tls()


def test_the_fetch_transport_never_disables_tls() -> None:
    assert _tls_spellings(_module_tree()) == set()
    for snippet, spelled in TLS_PLANTS:
        assert _tls_spellings(ast.parse(snippet)) == spelled, snippet
    _assert_the_fetch_opener_verifies_tls()

    request_module = riskmvp_fetch.urllib.request
    default_context = request_module.HTTPSHandler()._context
    unverified = type(default_context)(type(default_context.protocol).PROTOCOL_TLS_SERVER)
    no_hostname_check = type(default_context)(type(default_context.protocol).PROTOCOL_TLS_CLIENT)
    no_hostname_check.check_hostname = False
    for context in (unverified, no_hostname_check):
        planted = request_module.build_opener(
            request_module.ProxyHandler({}),
            riskmvp_fetch._NoRedirectHandler,
            request_module.HTTPSHandler(context=context),
        )
        assert _tls_problems(planted) != []


def test_the_fetch_opener_cannot_follow_a_redirect() -> None:
    _assert_the_fetch_opener_refuses_redirects()
    following = _following_opener()
    assert _redirect_problems(following) != []
    outcome, follow_ups = _drive_a_redirect(following, _a_built_fetch_request(), 301)
    assert outcome == "FOLLOWED"
    assert follow_ups == [(_FOREIGN_REDIRECT_TARGET, f"Bearer {TOKEN}")]


def test_a_real_shaped_redirect_through_the_fetch_opener_is_never_followed() -> None:
    assert getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True
    handler = _https_handler(riskmvp_fetch._OPENER)
    assert type(handler) is riskmvp_fetch.urllib.request.HTTPSHandler
    assert "https_open" not in vars(handler)
    _assert_real_shaped_redirects_return_their_status()


def test_the_fetch_transport_gates_are_load_bearing() -> None:
    _assert_the_fetch_opener_verifies_tls()
    _assert_the_fetch_opener_refuses_redirects()
    _assert_real_shaped_redirects_return_their_status()
    handler = _https_handler(riskmvp_fetch._OPENER)
    real_urllib_open = riskmvp_fetch._urllib_open
    request_module = riskmvp_fetch.urllib.request
    default_context = request_module.HTTPSHandler()._context
    unverified = type(default_context)(type(default_context.protocol).PROTOCOL_TLS_SERVER)
    unverified_opener = request_module.build_opener(
        request_module.ProxyHandler({}),
        riskmvp_fetch._NoRedirectHandler,
        request_module.HTTPSHandler(context=unverified),
    )

    def _status_200(exc: object) -> riskmvp_fetch.RawReply:
        body = exc.read()  # type: ignore[attr-defined]
        return riskmvp_fetch.RawReply(status=200, headers=(), body=body, error=None)

    def _swapping_urllib_open(request: object) -> riskmvp_fetch.RawReply:
        context = handler._context  # type: ignore[attr-defined]
        server = type(context.protocol).PROTOCOL_TLS_SERVER
        handler._context = type(context)(server)  # type: ignore[attr-defined]
        return real_urllib_open(request)  # type: ignore[arg-type]

    shaped = _assert_real_shaped_redirects_return_their_status
    refuses = _assert_the_fetch_opener_refuses_redirects
    verifies = _assert_the_fetch_opener_verifies_tls
    legs = (
        ("status", "_reply_from_http_error", _status_200, shaped, "reply: "),
        ("follow", "_OPENER", _following_opener(), shaped, "followed: "),
        ("context", "_urllib_open", _swapping_urllib_open, shaped, "context swapped"),
        ("redirect", "_OPENER", _following_opener(), refuses, "redirect: "),
        ("tls", "_OPENER", unverified_opener, verifies, "tls: "),
    )
    for name, attribute, replacement, check, tag in legs:
        original = getattr(riskmvp_fetch, attribute)
        with pytest.MonkeyPatch.context() as disarm:
            disarm.setattr(handler, "_context", handler._context)  # type: ignore[attr-defined]
            disarm.setattr(riskmvp_fetch, attribute, replacement)
            with pytest.raises(AssertionError) as red:
                check()
        print("RED", name, type(red.value).__name__)
        assert tag in str(red.value), name
        assert getattr(riskmvp_fetch, attribute) is original
        check()


# ---------------------------------------------------------------------------------------------
# R69-14 / R69-15 (4): the output rename retries a PermissionError only, within the ruled waits
# ---------------------------------------------------------------------------------------------

# R69-15 (4) "8 tries, ~3.6 s max (Recommended)", typed once from the ruling record, never read
# back from the module under test.
RULED_RENAME_WAITS: Final[tuple[float, ...]] = (0.05, 0.1, 0.2, 0.4, 0.8, 1.0, 1.0)


def test_the_output_rename_retries_only_a_permission_error_within_the_ruled_waits(
    recorded_fetch: _Recorded,
    capsys: pytest.CaptureFixture,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """R69-14 and R69-15 (4): the final `set.partial -> set` rename is retried on a
    PermissionError only, with the ruled waits between its eight attempts, and then refuses
    FETCH_OUTPUT_REFUSED with detail `rename` as before; any other OSError is not retried. Each
    leg plans the failures of the temp sibling's renames, and every wait is recorded through the
    module's `_sleep` seam, so nothing sleeps for real."""
    real_rename = Path.rename
    failures: list[OSError] = []
    attempts: list[str] = []
    waits: list[float] = []

    def planned_rename(self: Path, target: object) -> object:
        if self.name.endswith(riskmvp_fetch.TEMP_SUFFIX):
            attempts.append(self.name)
            if failures:
                raise failures.pop(0)
        return real_rename(self, target)

    monkeypatch.setattr(Path, "rename", planned_rename)
    monkeypatch.setattr(riskmvp_fetch, "_sleep", waits.append)

    def denied(count: int) -> list[OSError]:
        return [PermissionError(13, "injected: access is denied") for _ in range(count)]

    def leg(name: str, planned: list[OSError]) -> tuple[object, ...]:
        failures[:] = planned
        attempts.clear()
        waits.clear()
        recorded_fetch.opener = double.RecordedOpener()
        out = _outs(tmp_path, name) / "set"
        status, lines, err = _run(recorded_fetch, capsys, _argv_for(out))
        return status, lines, err, _listing(out.parent), len(attempts), list(waits), len(failures)

    def set_lines(name: str) -> list[str]:
        return [
            f"retained_set_directory: {tmp_path / name / 'set'}",
            f"retained_set_sha256: {SET_SHA256}",
        ]

    refused = [f"refusal: {riskmvp_fetch.FETCH_OUTPUT_REFUSED}", "detail: rename"]
    exit_ok, exit_refused = riskmvp_fetch.EXIT_OK, riskmvp_fetch.EXIT_REFUSED

    assert leg("clean", []) == (exit_ok, set_lines("clean"), "", ["set"], 1, [], 0)
    transient = leg("transient", denied(3))
    assert transient == (exit_ok, set_lines("transient"), "", ["set"], 4, [0.05, 0.1, 0.2], 0)
    assert _files_of(tmp_path / "transient" / "set") == _files_of(tmp_path / "clean" / "set")
    permanent = leg("permanent", denied(20))
    assert permanent == (exit_refused, refused, "", [], 8, list(RULED_RENAME_WAITS), 12)
    other = leg("other", [OSError("injected: not a permission error")])
    assert other == (exit_refused, refused, "", [], 1, [], 0)
    mixed = leg("mixed", [*denied(1), OSError("injected: not a permission error")])
    assert mixed == (exit_refused, refused, "", [], 2, [0.05], 0)
    assert getattr(riskmvp_fetch, "RENAME_RETRY_WAITS_SECONDS", None) == RULED_RENAME_WAITS
    assert sum(RULED_RENAME_WAITS) == pytest.approx(3.55)


# ---------------------------------------------------------------------------------------------
# D70-03 / D70-04 (RFIX-01): the cleanup of the temp sibling is retried and a leftover is named
# ---------------------------------------------------------------------------------------------

# Captured once at import, before any test patches them; `_cleanup_case` asserts by identity
# that each is back after its patches are undone (T-70-03-07).
_REAL_SHUTIL: Final[object] = riskmvp_fetch.shutil
_REAL_RMTREE: Final[Callable[..., object]] = riskmvp_fetch.shutil.rmtree
_REAL_SLEEP: Final[Callable[[float], None]] = riskmvp_fetch._sleep
_REAL_RENAME: Final[Callable[..., object]] = Path.rename


def _planned_rmtree(failures: int | None) -> tuple[types.SimpleNamespace, list[str]]:
    """A stand-in for the module's `shutil`. Its `rmtree` records the name of each path it is
    given and, while `failures` remain (`None`: always), raises PermissionError without touching
    disk; afterwards it delegates to the real `shutil.rmtree`. `.calls` is the call list."""
    calls: list[str] = []
    remaining: list[int | None] = [failures]

    def rmtree(path: Path, *args: object, **kwargs: object) -> object:
        calls.append(Path(path).name)
        left = remaining[0]
        if left is None or left > 0:
            if left is not None:
                remaining[0] = left - 1
            raise PermissionError(13, "injected: cleanup denied")
        return _REAL_RMTREE(path, *args, **kwargs)

    return types.SimpleNamespace(rmtree=rmtree, calls=calls), calls


def _cleanup_case(
    recorded: _Recorded,
    capsys: pytest.CaptureFixture,
    tmp_path: Path,
    name: str,
    *,
    rename_failures: int,
    rmtree_failures: int | None,
    opener: Callable[[], object] | None = None,
) -> tuple[int, list[str], str, list[str], int, list[float], int, Path, types.SimpleNamespace]:
    """One run of the fetch command on `<tmp_path>/<name>/set` with `rename_failures` planned
    PermissionErrors on the temp sibling's renames, a planned `rmtree` failing `rmtree_failures`
    times, and every wait recorded through `_sleep`. The patches are undone, and asserted undone
    by identity, before it returns `(status, lines, err, listing, rename attempts, waits, rmtree
    calls, the temp sibling's path, this case's own rmtree stand-in)`."""
    attempts: list[str] = []
    waits: list[float] = []
    failures = [PermissionError(13, "injected: access is denied") for _ in range(rename_failures)]

    def planned_rename(self: Path, target: object) -> object:
        if self.name.endswith(riskmvp_fetch.TEMP_SUFFIX):
            attempts.append(self.name)
            if failures:
                raise failures.pop(0)
        return _REAL_RENAME(self, target)

    planned, calls = _planned_rmtree(rmtree_failures)
    recorded.opener = double.RecordedOpener() if opener is None else opener()
    out = _outs(tmp_path, name) / "set"
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(Path, "rename", planned_rename, raising=True)
        patch.setattr(riskmvp_fetch, "_sleep", waits.append, raising=True)
        patch.setattr(riskmvp_fetch, "shutil", planned, raising=True)
        status, lines, err = _run(recorded, capsys, _argv_for(out))
    assert riskmvp_fetch.shutil is _REAL_SHUTIL
    assert riskmvp_fetch._sleep is _REAL_SLEEP
    assert Path.rename is _REAL_RENAME
    partial = out.with_name(out.name + riskmvp_fetch.TEMP_SUFFIX)
    listing = _listing(out.parent)
    return status, lines, err, listing, len(attempts), list(waits), len(calls), partial, planned


def _assert_cleanup_retried(
    recorded: _Recorded,
    capsys: pytest.CaptureFixture,
    base: Path,
    stand_ins: list[types.SimpleNamespace] | None = None,
) -> None:
    """D70-03: after the eight rename attempts are exhausted, a cleanup blocked twice is retried
    through `_sleep` over the first ruled waits, succeeds on its third call, and no
    `<out>.partial` is left; the refusal is `rename` as before."""
    *case, stand_in = _cleanup_case(
        recorded, capsys, base, "retried", rename_failures=20, rmtree_failures=2
    )
    if stand_ins is not None:
        stand_ins.append(stand_in)
    partial = base / "retried" / ("set" + riskmvp_fetch.TEMP_SUFFIX)
    refused = [f"refusal: {riskmvp_fetch.FETCH_OUTPUT_REFUSED}", "detail: rename"]
    waits = [*RULED_RENAME_WAITS, 0.05, 0.1]
    expected = (riskmvp_fetch.EXIT_REFUSED, refused, "", [], 8, waits, 3, partial)
    assert tuple(case) == expected, f"retried cleanup: got {case!r}"


def _assert_leftover_named_after_rename(
    recorded: _Recorded, capsys: pytest.CaptureFixture, base: Path
) -> None:
    """D70-03 and D70-04: a cleanup blocked on all eight calls after an exhausted rename leaves
    `<out>.partial`, and the refusal names it; the next fetch on the same `--out` refuses before
    any request with `temp sibling exists: <path>`."""
    *case, _stand_in = _cleanup_case(
        recorded, capsys, base, "blocked", rename_failures=20, rmtree_failures=None
    )
    partial = base / "blocked" / ("set" + riskmvp_fetch.TEMP_SUFFIX)
    refused = [
        f"refusal: {riskmvp_fetch.FETCH_OUTPUT_REFUSED}",
        f"detail: rename; leftover {partial}",
    ]
    waits = list(RULED_RENAME_WAITS) * 2
    expected = (riskmvp_fetch.EXIT_REFUSED, refused, "", [partial.name], 8, waits, 8, partial)
    assert tuple(case) == expected, f"blocked cleanup after rename: got {case!r}"
    recorded.opener = double.RecordedOpener()
    status, lines, err = _run(recorded, capsys, _argv_for(base / "blocked" / "set"))
    requests = recorded.opener.requests  # type: ignore[attr-defined]
    second = (status, lines, err, requests, _listing(partial.parent))
    next_refused = [
        f"refusal: {riskmvp_fetch.FETCH_OUTPUT_REFUSED}",
        f"detail: temp sibling exists: {partial}",
    ]
    expected_second = (riskmvp_fetch.EXIT_REFUSED, next_refused, "", [], [partial.name])
    assert second == expected_second, f"next fetch: got {second!r}"


def _assert_leftover_named_after_read_refusal(
    recorded: _Recorded, capsys: pytest.CaptureFixture, base: Path
) -> None:
    """Agent pick (not a ruling), Open Question 4: a cleanup blocked after a read refusal is
    named too; the refusal code and its detail are kept and the leftover is appended."""
    read = JSON_CASES[0]
    *case, _stand_in = _cleanup_case(
        recorded, capsys, base, "read", rename_failures=0, rmtree_failures=None, opener=read.opener
    )
    partial = base / "read" / ("set" + riskmvp_fetch.TEMP_SUFFIX)
    refused = [
        f"refusal: {riskmvp_fetch.FETCH_READ_REFUSED}",
        f"detail: {read.detail}; leftover {partial}",
    ]
    waits = list(RULED_RENAME_WAITS)
    expected = (riskmvp_fetch.EXIT_REFUSED, refused, "", [partial.name], 0, waits, 8, partial)
    assert tuple(case) == expected, f"blocked cleanup after a read refusal: got {case!r}"


def _assert_leftover_named_after_unexpected_error(
    recorded: _Recorded, capsys: pytest.CaptureFixture, base: Path
) -> None:
    """CR70-WR-04 (D71-09): a cleanup blocked on all eight calls after an unexpected error from
    inside the fetch leaves `<out>.partial`, and the refusal names it after the exception type."""

    def raising_build_index(*_args: object, **_kwargs: object) -> object:
        raise RuntimeError("injected")

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(riskmvp_fetch, "build_index", raising_build_index, raising=True)
        *case, _stand_in = _cleanup_case(
            recorded, capsys, base, "unexpected", rename_failures=0, rmtree_failures=None
        )
    partial = base / "unexpected" / ("set" + riskmvp_fetch.TEMP_SUFFIX)
    refused = [
        f"refusal: {riskmvp_fetch.FETCH_FAILED}",
        f"detail: RuntimeError; leftover {partial}",
    ]
    waits = list(RULED_RENAME_WAITS)
    expected = (riskmvp_fetch.EXIT_REFUSED, refused, "", [partial.name], 0, waits, 8, partial)
    assert tuple(case) == expected, f"blocked cleanup after an unexpected error: got {case!r}"


def _assert_interrupt_names_a_blocked_leftover(
    recorded: _Recorded, capsys: pytest.CaptureFixture, base: Path
) -> None:
    """CR70-IN-01: an interrupt (a BaseException) from inside the fetch is re-raised after the
    cleanup; a temp sibling the cleanup could not remove is named on stderr as
    `leftover <path>`, and nothing is written to stderr when the cleanup succeeds."""

    def interrupted_build_index(*_args: object, **_kwargs: object) -> object:
        raise KeyboardInterrupt

    def interrupted(name: str, rmtree_failures: int | None) -> tuple[str, Path, list[str]]:
        planned, _calls = _planned_rmtree(rmtree_failures)
        recorded.opener = double.RecordedOpener()
        out = _outs(base, name) / "set"
        with pytest.MonkeyPatch.context() as patch:
            patch.setattr(riskmvp_fetch, "build_index", interrupted_build_index, raising=True)
            patch.setattr(riskmvp_fetch, "_sleep", lambda _wait: None, raising=True)
            patch.setattr(riskmvp_fetch, "shutil", planned, raising=True)
            with pytest.raises(KeyboardInterrupt):
                _run(recorded, capsys, _argv_for(out))
        err = capsys.readouterr().err
        return err, out.with_name(out.name + riskmvp_fetch.TEMP_SUFFIX), _listing(out.parent)

    err, partial, listing = interrupted("blocked", None)
    assert f"leftover {partial}" in err, f"blocked interrupt: got {err!r}"
    assert listing == [partial.name], listing
    err, partial, listing = interrupted("removed", 0)
    assert err == "", f"removed interrupt: got {err!r}"
    assert listing == [], listing


def test_an_exhausted_rename_leaves_no_partial_sibling_when_a_retried_cleanup_succeeds(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    """D70-03 (RFIX-01, SC2): the cleanup is retried over the ruled waits through `_sleep`."""
    _assert_cleanup_retried(recorded_fetch, capsys, tmp_path)


def test_a_blocked_cleanup_after_an_exhausted_rename_names_the_leftover_and_the_next_fetch_names_it(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    """D70-03 and D70-04 (RFIX-01, SC2): a residue is never silent."""
    _assert_leftover_named_after_rename(recorded_fetch, capsys, tmp_path)


def test_a_blocked_cleanup_after_a_read_refusal_names_the_leftover(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    """Agent pick (not a ruling), Open Question 4: every refusal path names a leftover."""
    _assert_leftover_named_after_read_refusal(recorded_fetch, capsys, tmp_path)


def test_a_blocked_cleanup_after_an_unexpected_error_names_the_leftover(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    """CR70-WR-04 (D71-09, ratified): the generic branch names a leftover too."""
    _assert_leftover_named_after_unexpected_error(recorded_fetch, capsys, tmp_path)


def test_an_interrupted_fetch_names_a_blocked_leftover_on_stderr(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    """CR70-IN-01, agent pick (not a ruling): stderr is the channel for an interrupt."""
    _assert_interrupt_names_a_blocked_leftover(recorded_fetch, capsys, tmp_path)


def _live_mutant(fn: Callable[..., object]) -> Callable[[Path], object]:
    """`fn`, an in-memory mutant over a copy of the module's namespace, called with the
    then-current module `shutil` and `_sleep` copied into that namespace copy (never into the
    module), so a disarmed leg reaches the planned rmtree and the recording `_sleep`."""
    namespace = fn.__globals__  # type: ignore[attr-defined]

    def live(temp: Path) -> object:
        namespace["shutil"] = riskmvp_fetch.shutil
        namespace["_sleep"] = riskmvp_fetch._sleep
        return fn(temp)

    return live


def _assert_temp_sibling_named(
    recorded: _Recorded, capsys: pytest.CaptureFixture, parent: Path
) -> None:
    """D70-04: an existing `<out>.partial` is refused before any request, with its path named,
    and nothing is changed."""
    out = _outs(parent, "partial") / "set"
    partial = out.with_name(out.name + riskmvp_fetch.TEMP_SUFFIX)
    partial.mkdir()
    recorded.opener = double.RecordedOpener()
    status, lines, err = _run(recorded, capsys, _argv_for(out))
    requests = recorded.opener.requests  # type: ignore[attr-defined]
    got = (status, lines, err, requests, _listing(out.parent))
    refused = [
        f"refusal: {riskmvp_fetch.FETCH_OUTPUT_REFUSED}",
        f"detail: temp sibling exists: {partial}",
    ]
    expected = (riskmvp_fetch.EXIT_REFUSED, refused, "", [], [partial.name])
    assert got == expected, f"temp sibling: got {got!r}"


def test_the_cleanup_retry_is_load_bearing(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    """D70-03: with the retry clause removed in memory (one cleanup attempt only), the retried
    cleanup check is RED, naming the leftover and the single rmtree call."""
    before = _module_sha256()
    original = riskmvp_fetch._remove_temp
    _assert_cleanup_retried(recorded_fetch, capsys, tmp_path / "armed")
    stand_ins: list[types.SimpleNamespace] = []
    mutant = _Mutant("_remove_temp", "(*RENAME_RETRY_WAITS_SECONDS, None)", "(None,)", ())
    disarmed = _live_mutant(_disarmed(mutant))
    with pytest.MonkeyPatch.context() as disarm:
        disarm.setattr(riskmvp_fetch, "_remove_temp", disarmed, raising=True)
        with pytest.raises(AssertionError) as red:
            _assert_cleanup_retried(recorded_fetch, capsys, tmp_path / "disarmed", stand_ins)
    with capsys.disabled():
        print("RED", "_remove_temp", type(red.value).__name__)
    assert [stand_in.calls for stand_in in stand_ins] == [["set" + riskmvp_fetch.TEMP_SUFFIX]]
    assert "leftover" in str(red.value)
    assert riskmvp_fetch._remove_temp is original
    _assert_cleanup_retried(recorded_fetch, capsys, tmp_path / "restored")
    assert _module_sha256() == before


def test_the_leftover_naming_is_load_bearing(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    """D70-03 and the Open Question 4 agent pick (not a ruling): with `_with_leftover` disarmed
    in memory, all three paths (rename, read refusal, unexpected error) are RED, each printing its
    unchanged detail without the leftover."""
    before = _module_sha256()
    original = riskmvp_fetch._with_leftover
    legs = (
        (_assert_leftover_named_after_rename, "'detail: rename'"),
        (_assert_leftover_named_after_read_refusal, f"'detail: {NOT_JSON}'"),
        (_assert_leftover_named_after_unexpected_error, "'detail: RuntimeError'"),
    )
    for helper, _shown in legs:
        helper(recorded_fetch, capsys, tmp_path / "armed" / helper.__name__)
    for number, (helper, shown) in enumerate(legs):
        with pytest.MonkeyPatch.context() as disarm:
            disarm.setattr(
                riskmvp_fetch, "_with_leftover", lambda detail, _temp: detail, raising=True
            )
            with pytest.raises(AssertionError) as red:
                helper(recorded_fetch, capsys, tmp_path / f"disarmed{number}")
        with capsys.disabled():
            print("RED", "_with_leftover", type(red.value).__name__)
        assert shown in str(red.value), helper.__name__
        assert riskmvp_fetch._with_leftover is original
    for helper, _shown in legs:
        helper(recorded_fetch, capsys, tmp_path / "restored" / helper.__name__)
    assert _module_sha256() == before


def test_the_temp_sibling_detail_is_load_bearing(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    """D70-04: with the temp-sibling detail emptied in memory, the named refusal is RED."""
    before = _module_sha256()
    original = riskmvp_fetch._output_problem
    _assert_temp_sibling_named(recorded_fetch, capsys, tmp_path / "armed")
    mutant = _Mutant("_output_problem", 'f"temp sibling exists: {temp}"', '""', ())
    disarmed = _disarmed(mutant)
    with pytest.MonkeyPatch.context() as disarm:
        disarm.setattr(riskmvp_fetch, "_output_problem", disarmed, raising=True)
        with pytest.raises(AssertionError) as red:
            _assert_temp_sibling_named(recorded_fetch, capsys, tmp_path / "disarmed")
    with capsys.disabled():
        print("RED", "_output_problem", type(red.value).__name__)
    assert f"['refusal: {riskmvp_fetch.FETCH_OUTPUT_REFUSED}']" in str(red.value)
    assert riskmvp_fetch._output_problem is original
    _assert_temp_sibling_named(recorded_fetch, capsys, tmp_path / "restored")
    assert _module_sha256() == before


def test_the_interrupted_leftover_print_is_load_bearing(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    """CR70-IN-01: with the leftover print's stderr sunk in memory, the interrupted-fetch check
    is RED on its stderr assertion."""
    before = _module_sha256()
    _assert_interrupt_names_a_blocked_leftover(recorded_fetch, capsys, tmp_path / "armed")
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(riskmvp_fetch, "sys", types.SimpleNamespace(stderr=io.StringIO()))
        with pytest.raises(AssertionError) as red:
            _assert_interrupt_names_a_blocked_leftover(
                recorded_fetch, capsys, tmp_path / "disarmed"
            )
    with capsys.disabled():
        print("RED", "interrupted_leftover", type(red.value).__name__)
    assert "blocked interrupt" in str(red.value)
    assert riskmvp_fetch.sys is sys
    _assert_interrupt_names_a_blocked_leftover(recorded_fetch, capsys, tmp_path / "restored")
    assert _module_sha256() == before


# ---------------------------------------------------------------------------------------------
# Plan 72-03, RREC-01 (fetch side): the fetch may be repeated until the run starts (D72-03); it
# refuses once the v6.7 consumption record exists (D72-01), and after the v6.7 close, the close
# marker checked first (D72-04). Every path here is the fixture's redirected temporary one.
# ---------------------------------------------------------------------------------------------


def _guard_name(name: str) -> object:
    """The fetch module's `name`, asserted defined so a missing name is an AssertionError."""
    value = getattr(riskmvp_fetch, name, None)
    assert value is not None, f"riskmvp_fetch.{name} is not defined"
    return value


def _guard_problem() -> object:
    check = _guard_name("_consumption_problem")
    assert callable(check), "riskmvp_fetch._consumption_problem is not callable"
    return check()


def _assert_guard_refused(
    recorded: _Recorded,
    capsys: pytest.CaptureFixture,
    tmp_path: Path,
    code_name: str,
    detail: str,
) -> None:
    """A fetch is refused with `code_name` and `detail`, requests nothing and writes nothing."""
    code = _guard_name(code_name)
    parent = _outs(tmp_path)
    requests_before = len(recorded.opener.requests)  # type: ignore[attr-defined]
    status, lines, err = _run(recorded, capsys, _argv_for(parent / "set"))
    assert lines == [f"refusal: {code}", f"detail: {detail}"], lines
    assert (status, err) == (riskmvp_fetch.EXIT_REFUSED, "")
    assert len(recorded.opener.requests) == requests_before  # type: ignore[attr-defined]
    assert _listing(parent) == []


def _assert_record_refused(
    recorded: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    """With a file at the redirected record path the fetch is refused, naming the file only."""
    recorded.record_path.write_bytes(b"{}\n")
    try:
        _assert_guard_refused(
            recorded,
            capsys,
            tmp_path,
            "FETCH_CONSUMPTION_RECORD_EXISTS",
            "the v6.7 consumption record exists: " + recorded.record_path.name,
        )
    finally:
        recorded.record_path.unlink()


# T-72-22 / T-72-27


def test_fetch_refuses_when_the_v67_consumption_record_exists(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    _assert_record_refused(recorded_fetch, capsys, tmp_path / "first")
    recorded_fetch.record_path.write_bytes(b"{}\n")
    try:
        status, lines, _err = _run(recorded_fetch, capsys, _argv_for(_outs(tmp_path) / "set"))
    finally:
        recorded_fetch.record_path.unlink()
    assert status == riskmvp_fetch.EXIT_REFUSED
    home = recorded_fetch.record_path.parent
    for line in lines:
        for spelling in {str(home), home.as_posix(), str(tmp_path), tmp_path.as_posix()}:
            assert spelling not in line, line
    assert recorded_fetch.opener.requests == []  # type: ignore[attr-defined]


# T-72-23 / D72-04


@pytest.mark.parametrize("slot", [0, 1], ids=["planning", "archived"])
def test_fetch_refuses_after_the_v67_close(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path, slot: int
) -> None:
    marker = recorded_fetch.marker_paths[slot]
    marker.write_bytes(b"closed\n")
    _assert_guard_refused(
        recorded_fetch,
        capsys,
        tmp_path,
        "FETCH_AUTHORIZATION_EXPIRED",
        "the v6.7 close marker exists: " + marker.name,
    )
    assert recorded_fetch.opener.requests == []  # type: ignore[attr-defined]


def test_the_fetch_close_marker_is_checked_before_the_record(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    recorded_fetch.record_path.write_bytes(b"{}\n")
    for slot, marker in enumerate(recorded_fetch.marker_paths):
        marker.write_bytes(b"closed\n")
        _assert_guard_refused(
            recorded_fetch,
            capsys,
            tmp_path / f"slot{slot}",
            "FETCH_AUTHORIZATION_EXPIRED",
            "the v6.7 close marker exists: " + marker.name,
        )
        marker.unlink()
    assert recorded_fetch.opener.requests == []  # type: ignore[attr-defined]


# D72-03: repeatable until the run starts


def test_the_fetch_may_be_repeated_while_no_record_exists(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    assert _guard_problem() is None
    outs = [_outs(tmp_path, "first") / "set", _outs(tmp_path, "second") / "set"]
    for out in outs:
        status, lines, err = _run(recorded_fetch, capsys, _argv_for(out))
        assert (status, err) == (riskmvp_fetch.EXIT_OK, ""), lines
        assert lines == [f"retained_set_directory: {out}", f"retained_set_sha256: {SET_SHA256}"]
    assert outs[0] != outs[1]
    requests = recorded_fetch.opener.requests  # type: ignore[attr-defined]
    assert len(requests) == 2 * len(SIX_RULED_URLS)
    assert _guard_problem() is None


# T-72-25


def test_the_fixture_redirects_the_v67_guard_paths(recorded_fetch: _Recorded) -> None:
    assert _guard_problem() is None
    recorded_fetch.record_path.write_bytes(b"{}\n")
    problem = _guard_problem()
    recorded_fetch.record_path.unlink()
    assert isinstance(problem, tuple), problem
    assert problem[0] == _guard_name("FETCH_CONSUMPTION_RECORD_EXISTS")
    assert _guard_problem() is None
    for marker in recorded_fetch.marker_paths:
        marker.write_bytes(b"closed\n")
        problem = _guard_problem()
        marker.unlink()
        assert isinstance(problem, tuple), problem
        assert problem[0] == _guard_name("FETCH_AUTHORIZATION_EXPIRED")
    assert _guard_problem() is None


# T-72-24 / SC2


def test_the_fetch_consumption_refusal_is_load_bearing(
    recorded_fetch: _Recorded, capsys: pytest.CaptureFixture, tmp_path: Path
) -> None:
    _assert_record_refused(recorded_fetch, capsys, tmp_path / "armed")
    original = _guard_name("_consumption_problem")
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(riskmvp_fetch, "_consumption_problem", lambda: None)
        with pytest.raises(AssertionError) as caught:
            _assert_record_refused(recorded_fetch, capsys, tmp_path / "disarmed")
    with capsys.disabled():
        print("RED", "fetch_consumption_refusal", type(caught.value).__name__)
    assert _guard_name("_consumption_problem") is original
    _assert_record_refused(recorded_fetch, capsys, tmp_path / "restored")
