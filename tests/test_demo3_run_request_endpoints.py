"""Phase 38 plan 02 (D38-09): List A read from the certified transport's source text.

The allowlist is read by `ast` from the text of the transport and never by importing it. The reader
fails closed on any node it does not know. The helper modules this file loads are proven to reach no
network-capable module. Nothing here contacts a repository host; every plant lives under `tmp_path`.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_run_request_endpoints.py
"""

from __future__ import annotations

import collections
import copy
import hashlib
import json
from pathlib import Path
from typing import Final

import demo3_run_request_endpoints as e
import demo3_run_request_imports as imports
import pytest

from hayes_verify import demo1a_git_reader as reader
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

TRANSPORT_SHA256: Final[str] = "47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0"
EXPECTED_TEMPLATES: Final[list[str]] = [
    "<api_base>/repos/<owner>/<repo>",
    "<api_base>/repos/<owner>/<repo>/commits/<40-hex sha>",
    "<api_base>/repos/<owner>/<repo>/git/trees/<40-hex sha>\\?recursive=1",
    "<api_base>/repos/<owner>/<repo>/git/blobs/<40-hex sha>",
]
THIS_DIR: Final[Path] = Path(__file__).resolve().parent

BASE_LINES: Final[dict[str, str]] = {
    "API_HOST": 'API_HOST: Final[str] = "api.github.com"',
    "API_BASE_URL": 'API_BASE_URL: Final[str] = "https://api.github.com"',
    "REPOSITORY_OWNER": 'REPOSITORY_OWNER: Final[str] = "oscarmackjr-twg"',
    "REPOSITORY_NAME": 'REPOSITORY_NAME: Final[str] = "RiskMVP"',
    "ALLOWED_HTTP_METHODS": (
        "ALLOWED_HTTP_METHODS: Final[frozenset[str]] = frozenset({'GET'})"
    ),
    "_SHA_PATTERN": '_SHA_PATTERN: Final[str] = "[0-9a-f]{40}"',
    "_OWNER_REPO": (
        '_OWNER_REPO: Final[str] = f"{re.escape(REPOSITORY_OWNER)}/{re.escape(REPOSITORY_NAME)}"'
    ),
    "_API_BASE": "_API_BASE: Final[str] = re.escape(API_BASE_URL)",
}
BASE_PATTERNS: Final[list[str]] = [
    'rf"{_API_BASE}/repos/{_OWNER_REPO}"',
    'rf"{_API_BASE}/repos/{_OWNER_REPO}/commits/{_SHA_PATTERN}"',
    'rf"{_API_BASE}/repos/{_OWNER_REPO}/git/trees/{_SHA_PATTERN}\\?recursive=1"',
    'rf"{_API_BASE}/repos/{_OWNER_REPO}/git/blobs/{_SHA_PATTERN}"',
]


def _compile(body: str) -> str:
    return "re.compile(" + body + ")"


def _planted(
    *,
    replace: dict[str, str] | None = None,
    drop: tuple[str, ...] = (),
    extra_lines: tuple[str, ...] = (),
    patterns: list[str] | None = None,
) -> str:
    lines = {**BASE_LINES, **(replace or {})}
    body = [lines[name] for name in lines if name not in drop]
    elements = BASE_PATTERNS if patterns is None else patterns
    tuple_lines = ["    " + _compile(item) + "," for item in elements]
    parts = ["import re", "from typing import Final", *body, *extra_lines]
    parts += ["RULED_URL_PATTERNS = (", *tuple_lines, ")", ""]
    return "\n".join(parts)


def _real_text() -> str:
    return (e.REPO_ROOT / e.TRANSPORT_RELATIVE_PATH).read_bytes().decode("utf-8")


def _head_blob_sha256(relative: str) -> str:
    head = reader.resolve_head_commit(repository_root=e.REPO_ROOT)
    blob = blob_at_commit(head, relative, repository_root=e.REPO_ROOT)
    assert blob is not None, relative
    raw = reader.read_blob_bytes(blob, repository_root=e.REPO_ROOT)
    return hashlib.sha256(raw).hexdigest()


def _textual_templates(text: str) -> list[str]:
    found: list[str] = []
    for line in text.splitlines():
        if not line.startswith('    re.compile(rf"{_API_BASE}'):
            continue
        body = line.split('re.compile(rf"', 1)[1].rsplit('")', 1)[0]
        for name, plain in e.PLACEHOLDERS.items():
            body = body.replace("{" + name + "}", plain)
        found.append(body)
    return found


def test_the_allowlist_is_read_from_the_transport_source_text() -> None:
    reading = e.read_allowlist(_real_text())
    assert reading["methods"] == ["GET"]
    assert reading["host"] == "api.github.com"
    assert reading["base_url"] == "https://api.github.com"
    assert reading["repository_owner"] == "oscarmackjr-twg"
    assert reading["repository_name"] == "RiskMVP"
    assert reading["path_templates"] == EXPECTED_TEMPLATES
    assert _textual_templates(_real_text()) == EXPECTED_TEMPLATES
    assert e.read_allowlist(_planted()) == reading


def test_a_planted_source_changes_the_reading() -> None:
    five = _planted(patterns=[*BASE_PATTERNS, 'rf"{_API_BASE}/repos/{_OWNER_REPO}/extra"'])
    templates = e.read_allowlist(five)["path_templates"]
    assert len(templates) == 5
    assert templates[:4] == EXPECTED_TEMPLATES
    line = "ALLOWED_HTTP_METHODS = frozenset({'GET', 'POST'})"
    post = _planted(replace={"ALLOWED_HTTP_METHODS": line})
    assert e.read_allowlist(post)["methods"] == ["GET", "POST"]


UNKNOWN_SOURCES: Final[dict[str, str]] = {
    "required name missing": _planted(drop=("REPOSITORY_NAME",)),
    "required name assigned twice": _planted(extra_lines=('API_HOST = "other.example"',)),
    "methods bound to a bare name": _planted(
        replace={"ALLOWED_HTTP_METHODS": "ALLOWED_HTTP_METHODS = _METHODS"}
    ),
    "method not a string": _planted(
        replace={"ALLOWED_HTTP_METHODS": "ALLOWED_HTTP_METHODS = frozenset({1})"}
    ),
    "element not re.compile of an f-string": _planted(patterns=['"abc"']),
    "f-string naming an unknown name": _planted(patterns=['rf"{_OTHER}/repos"']),
    "f-string conversion": _planted(patterns=['rf"{_API_BASE!r}/repos"']),
    "f-string format spec": _planted(patterns=['rf"{_API_BASE:>5}/repos"']),
    "sha pattern defined differently": _planted(
        replace={"_SHA_PATTERN": '_SHA_PATTERN = "[0-9a-f]{39}"'}
    ),
    "owner repo defined differently": _planted(replace={"_OWNER_REPO": '_OWNER_REPO = "x/y"'}),
    "api base defined differently": _planted(
        replace={"_API_BASE": '_API_BASE = "https://api.github.com"'}
    ),
}


def test_the_reader_fails_closed_on_an_unknown_node() -> None:
    assert len(UNKNOWN_SOURCES) == 11
    for label, text in UNKNOWN_SOURCES.items():
        with pytest.raises(e.AllowlistUnreadableError):
            e.read_allowlist(text)
        assert label


def test_the_transport_digest_is_bound() -> None:
    bound = e.list_a(e.REPO_ROOT)["transport_source"]
    raw = (e.REPO_ROOT / e.TRANSPORT_RELATIVE_PATH).read_bytes()
    assert bound == {
        "path": "src/hayes_verify/demo1b_github_transport.py",
        "sha256": hashlib.sha256(raw).hexdigest(),
    }
    assert bound["sha256"] == TRANSPORT_SHA256
    assert bound["sha256"] == _head_blob_sha256(e.TRANSPORT_RELATIVE_PATH)
    assert b"\r" not in raw


def test_list_a_is_pinned_to_the_proposed_repository() -> None:
    a = e.list_a(e.REPO_ROOT)
    assert all("<owner>/<repo>" in template for template in a["path_templates"])
    expected = e.LIST_A_PINNED_STATEMENT.format(
        owner=a["repository_owner"], name=a["repository_name"]
    )
    assert a["pinned_statement"] == expected
    assert "oscarmackjr-twg/RiskMVP only" in expected
    assert a["path_names"] == ["repository", "commit", "recursive_tree", "blob"]
    assert a["scheme"] == "https"


def _plant(root: Path, name: str, text: str) -> Path:
    path = root / "tests" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    return path


def _problems(root: Path, text: str, *, strict: bool = True) -> list[str]:
    path = _plant(root, "planted.py", text)
    return imports.import_problems(path, repository_root=root, strict=strict)


def test_the_endpoint_modules_import_no_network_capable_module(tmp_path: Path) -> None:
    for name in ("demo3_run_request_imports.py", "demo3_run_request_endpoints.py"):
        found = imports.import_problems(THIS_DIR / name, repository_root=e.REPO_ROOT, strict=True)
        assert found == [], name
    own = imports.import_problems(
        Path(__file__).resolve(), repository_root=e.REPO_ROOT, strict=False
    )
    assert own == []
    network = ("import urllib.request\n", "import socket\n")
    for index, text in enumerate(network):
        assert _problems(tmp_path / f"n{index}", text), text
    transport = (
        "from hayes_verify import demo1b_github_transport\n",
        "import hayes_verify.demo1b_github_transport as t\n",
    )
    for index, text in enumerate(transport):
        assert _problems(tmp_path / f"t{index}", text), text
    transitive = tmp_path / "transitive"
    _plant(transitive, "sibling.py", "import http.client\n")
    assert _problems(transitive, "import sibling\n")
    call = 'importlib.import_module("hayes_verify.demo1b_github_transport")\n'
    found = _problems(tmp_path / "dyn", "import importlib\n" + call, strict=False)
    assert any("dynamic call" in item for item in found)
    assert _problems(tmp_path / "proc", "import subprocess\n", strict=True)
    assert _problems(tmp_path / "proc2", "import subprocess\n", strict=False) == []


def test_the_transport_reach_rule_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    text = "from hayes_verify import demo1b_github_transport\n"
    assert any("reaches" in item for item in _problems(tmp_path / "armed", text))
    monkeypatch.setattr(imports, "TRANSPORT_MODULE", "a_name_no_import_can_carry")
    assert _problems(tmp_path / "blind", text) == []
    monkeypatch.undo()
    assert any("reaches" in item for item in _problems(tmp_path / "again", text))


def _record() -> dict:
    return json.loads((e.REPO_ROOT / e.DESIGN_RECORD_RELATIVE_PATH).read_bytes())


def _entries() -> list[dict]:
    return e.source_entries(_record(), methods=["GET"])


def _independent_slots(record: dict) -> list[tuple[dict, dict]]:
    return [(row, slot) for row in record["rows"] for slot in row["slots"]]


def test_no_source_code_is_dropped() -> None:
    record = _record()
    pairs = _independent_slots(record)
    counter = collections.Counter(slot["source"] for _row, slot in pairs)
    entries = _entries()
    assert len(record["rows"]) == 21
    assert len(pairs) == 24
    assert len(counter) == 11
    assert {entry["source_code"] for entry in entries} == set(counter)
    assert len(entries) == len(counter)
    assert sum(entry["slot_count"] for entry in entries) == len(pairs)
    for entry in entries:
        assert entry["slot_count"] == counter[entry["source_code"]]


def test_the_source_entries_equal_an_independent_walk() -> None:
    pairs = _independent_slots(_record())
    for entry in _entries():
        mine = [(row, slot) for row, slot in pairs if slot["source"] == entry["source_code"]]
        assert entry["controls"] == sorted({row["control_id"] for row, _s in mine})
        assert entry["slot_ids"] == sorted({slot["slot_id"] for _r, slot in mine})
        assert entry["slot_classes"] == sorted({slot["evidence_class"] for _r, slot in mine})
        assert entry["row_classes"] == sorted({row["evidence_class"] for row, _s in mine})
    assert len(e.class_names(_record())) == 6


def test_every_source_code_is_in_exactly_one_pinned_group() -> None:
    assert len(e.SOURCE_GROUPS) == 11
    sizes = collections.Counter(e.SOURCE_GROUPS.values())
    assert [sizes[group] for group in e.GROUP_ORDER] == [1, 1, 9]
    by_code = {entry["source_code"]: entry for entry in _entries()}
    assert by_code["REPOSITORY_BLOB_AT_PINNED_SHA"]["group"] == "SERVED_BY_LIST_A"
    assert by_code["SUPPLIED_DIGEST_BOUND_ARTIFACT"]["group"] == "DEVELOPER_SUPPLIED_ARTIFACT"
    for code, entry in by_code.items():
        if code.startswith("GITHUB_"):
            assert entry["group"] == "LIST_B_NOT_BUILT"
            assert entry["status"] == "NOT_BUILT"


def test_an_unknown_or_missing_source_code_is_refused() -> None:
    renamed = copy.deepcopy(_record())
    renamed["rows"][0]["slots"][0]["source"] = "A_CODE_THE_RECORD_NEVER_HAD"
    with pytest.raises(e.UnknownSourceCodeError):
        e.source_entries(renamed, methods=["GET"])
    stripped = copy.deepcopy(_record())
    for row in stripped["rows"]:
        row["slots"] = [s for s in row["slots"] if s["source"] != "GITHUB_REST_LICENSE"]
    with pytest.raises(e.UnknownSourceCodeError):
        e.source_entries(stripped, methods=["GET"])


def test_the_graphql_source_carries_the_named_exception() -> None:
    by_code = {entry["source_code"]: entry for entry in _entries()}
    entry = by_code["GITHUB_GRAPHQL_PULL_REQUESTS"]
    assert e.GRAPHQL_NOTE in entry["notes"]
    for phrase in (
        "ALLOWED_HTTP_METHODS is exactly GET",
        "not a gate item",
        "would have to say so explicitly",
    ):
        assert phrase in e.GRAPHQL_NOTE
    others = [c for c, item in by_code.items() if e.GRAPHQL_NOTE in item["notes"]]
    assert others == ["GITHUB_GRAPHQL_PULL_REQUESTS"]
    with pytest.raises(e.UnknownSourceCodeError):
        e.source_entries(_record(), methods=["GET", "POST"])


def _strings(value: object) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for k, v in value.items() for s in [k, *_strings(v)]]
    if isinstance(value, list):
        return [s for item in value for s in _strings(item)]
    return []


def test_list_b_asserts_no_path() -> None:
    listed = [entry for entry in _entries() if entry["group"] == "LIST_B_NOT_BUILT"]
    assert len(listed) == 9
    for entry in listed:
        for banned in ("/repos/", "api.github.com", "https://"):
            assert not [s for s in _strings(entry) if banned in s], (entry["source_code"], banned)
        assert not {"path", "url", "method", "methods"} & set(entry)
        assert e.PATHS_NOT_DESIGNED in entry["notes"]
        assert e.NEEDS_GROWTH in entry["notes"]


def test_the_grouping_is_labelled_an_interpretation() -> None:
    assert "AGENT INTERPRETATION OF D38-10" in e.GROUPING_LABEL
    assert "the developer can correct it" in e.GROUPING_LABEL
    by_code = {entry["source_code"]: entry for entry in _entries()}
    assert e.METADATA_NOTE in by_code["GITHUB_REST_REPOSITORY_METADATA"]["notes"]
