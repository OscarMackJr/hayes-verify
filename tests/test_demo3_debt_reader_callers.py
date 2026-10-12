"""D39-07 (TD-02, G5): every direct caller of the certified reader's blob read binds a digest.

The certified git reader (`hayes_verify.demo1a_git_reader`) returns a blob through
`git cat-file blob`, and git applies `refs/replace/*` by default, so a planted replace ref makes the
reader return other bytes for a named blob id. Its child environment is rebuilt from an allowlist
that has no no-replace variable, so no caller can set one. This file therefore tests only the
bind-its-blob-digest branch of the decision wording; it does not, and cannot, assert that a
no-replace environment exists. That branch would need an edit to the certified reader, a ruled
change that is Deferred.

"Caller" here means a function that contains a direct call to `read_blob_bytes`, or any other
reference to it by name (an alias, an imported name, a `getattr` string; review fix CR39-W8), in the
`demo2_*` / `demo3_*` layers, the fixture launcher, and their tests-side helpers and tests. Each
caller is placed in exactly one of two literal tables. `BINDINGS` maps a caller to
`(hashing function, comparing function, pin)` triples: the hashing function holds a digest call and
is the reading function or calls it; the comparing function holds a comparison, is the hashing
function or calls it, and names the pin the digest is compared with. When one function hashes and
compares, the two names are the same. `RECORDS_ONLY` maps a caller that only records a digest to
`(hashing function, reason)`; such a caller is not claimed as bound.

The comparison check is structural: it shows a comparison and the pin name occur in the comparing
function, not that the comparison is of the digest with that pin. Limit: functions in another file
that consume a tests-side helper's return value are outside the table.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_debt_reader_callers.py
"""

from __future__ import annotations

import ast
import hashlib
from pathlib import Path
from typing import Final

import pytest
import test_demo3_fixture_run_launcher as launcher_tests

from hayes_verify import demo1a_git_reader as reader

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SCOPE_GLOBS: Final[tuple[str, ...]] = (
    "src/hayes_verify/demo2_*.py",
    "src/hayes_verify/demo3_*.py",
    "src/hayes_verify/fixture_package_launcher.py",
    "tests/demo2_*.py",
    "tests/demo3_*.py",
    "tests/test_demo2_*.py",
    "tests/test_demo3_*.py",
)
# Spelled in two parts so that this constant is not itself a reference to the read (CR39-W8).
READ_NAME: Final[str] = "read_blob" + "_bytes"
HASH_CALLEES: Final[frozenset[str]] = frozenset(
    {"sha256", "_sha", "_git_blob_id", "sha256_hex", "file_sha256"}
)
SITE_FLOOR: Final[int] = 11
THIS: Final[str] = "tests/test_demo3_debt_reader_callers.py"
LAUNCHER: Final[str] = "src/hayes_verify/fixture_package_launcher.py"
LAUNCHER_TEST: Final[str] = "tests/test_demo3_fixture_run_launcher.py"
RUN_REQUEST: Final[str] = "tests/test_demo3_run_request.py"
ENDPOINTS: Final[str] = "tests/test_demo3_run_request_endpoints.py"
W1_REQUEST: Final[str] = "tests/test_demo3_w1_request.py"
PLANTED_TEST: Final[str] = (
    "test_a_planted_replace_ref_substitutes_bytes_and_the_digest_binding_refuses_them"
)

BINDINGS: Final[dict[str, tuple[tuple[str, str, str], ...]]] = {
    f"{LAUNCHER}::_authority_bytes_bound": (
        ("_authority_bytes_bound", "_authority_bytes_bound", "BOUND_AUTHORITY_BLOB"),
    ),
    "tests/test_demo3_criteria_gate.py::test_design_record_digest_is_pinned": (
        (
            "test_design_record_digest_is_pinned",
            "test_design_record_digest_is_pinned",
            "PINNED_DIGEST",
        ),
    ),
    f"{LAUNCHER_TEST}::_genuine_authority_bytes": (
        (
            "test_the_bound_authority_blob_is_the_committed_basis",
            "test_the_bound_authority_blob_is_the_committed_basis",
            "BOUND_AUTHORITY_BLOB",
        ),
    ),
    f"{RUN_REQUEST}::_head_blob_sha256": (
        ("_head_blob_sha256", "test_request_digests_equal_committed_files", "digest"),
    ),
    f"{ENDPOINTS}::_head_blob_sha256": (
        ("_head_blob_sha256", "test_the_transport_digest_is_bound", "TRANSPORT_SHA256"),
    ),
    f"{W1_REQUEST}::_head_blob_sha256": (
        ("_head_blob_sha256", "test_request_digests_equal_committed_files", "digest"),
        ("_head_blob_sha256", "test_the_authority_register_is_byte_stable", "REGISTER_SHA256"),
    ),
    f"{THIS}::{PLANTED_TEST}": ((PLANTED_TEST, PLANTED_TEST, "original_id"),),
}
RECORDS_ONLY: Final[dict[str, tuple[str, str]]] = {
    "tests/demo3_criteria_builder.py::blob_bytes_at": (
        "build_from_commits",
        "records the checkpoint and packet digests into the record; compares none with a pin",
    ),
    "tests/demo3_ruling_builder.py::blob_bytes_at": (
        "build_from_commits",
        "records the checkpoint and packet digests into the record; compares none with a pin",
    ),
    "tests/demo3_run_request_ruling_builder.py::blob_bytes_at": (
        "build_from_commits",
        "records four digests into the record; compares none with a pin",
    ),
    "tests/demo3_field_measurement.py::ems_documents_at_pin": (
        "build_committed_sources_measurement",
        "records each source digest into the measurement; compares none with a pin",
    ),
}


def _callee_name(call: ast.Call) -> str | None:
    func = call.func
    if isinstance(func, ast.Name):
        return func.id
    if isinstance(func, ast.Attribute):
        return func.attr
    if isinstance(func, ast.Subscript) and isinstance(func.slice, ast.Constant):
        value = func.slice.value
        return value if isinstance(value, str) else None
    return None


def _functions(tree: ast.AST) -> dict[str, ast.AST]:
    found: dict[str, ast.AST] = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            found.setdefault(node.name, node)
    return found


def _names_the_read(node: ast.AST) -> bool:
    """Whether a node refers to the read by name without being a direct call of it (CR39-W8).

    A bare name, an attribute, an imported name (`from ... import <read> as x`) and a string
    constant equal to the name (as passed to `getattr`) each count: any of them lets the read
    be called later under another name.
    """
    if isinstance(node, ast.Name):
        return node.id == READ_NAME
    if isinstance(node, ast.Attribute):
        return node.attr == READ_NAME
    if isinstance(node, ast.alias):
        return node.name == READ_NAME or node.name.endswith("." + READ_NAME)
    return isinstance(node, ast.Constant) and node.value == READ_NAME


def blob_read_sites(source: str) -> set[str]:
    """The innermost enclosing function of every call of, or reference to, `read_blob_bytes`.

    A reference outside any function is a site named `<module>`.
    """
    found: set[str] = set()

    def visit(node: ast.AST, current: str) -> None:
        for child in ast.iter_child_nodes(node):
            scope = current
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                scope = child.name
            direct = isinstance(child, ast.Call) and _callee_name(child) == READ_NAME
            if direct or _names_the_read(child):
                found.add(scope)
            visit(child, scope)

    visit(ast.parse(source), "<module>")
    return found


def _called_names(node: ast.AST) -> set[str]:
    return {
        name
        for child in ast.walk(node)
        if isinstance(child, ast.Call)
        for name in [_callee_name(child)]
        if name
    }


def _has_hash_call(node: ast.AST) -> bool:
    return bool(_called_names(node) & HASH_CALLEES)


def _has_comparison(node: ast.AST) -> bool:
    return any(isinstance(child, ast.Compare) for child in ast.walk(node))


def _mentions(node: ast.AST, pin: str) -> bool:
    for child in ast.walk(node):
        if isinstance(child, ast.Name) and child.id == pin:
            return True
        if isinstance(child, ast.Attribute) and child.attr == pin:
            return True
        if isinstance(child, ast.Constant) and child.value == pin:
            return True
        if isinstance(child, ast.arg) and child.arg == pin:
            return True
    return False


def _split(site: str) -> tuple[str, str]:
    path, name = site.split("::")
    return path, name


def caller_binding_problems(
    sites: set[str],
    bindings: dict[str, tuple[tuple[str, str, str], ...]],
    records_only: dict[str, tuple[str, str]],
    sources: dict[str, str],
) -> list[str]:
    """One message per defect in the two tables, measured against `sources` (path to text)."""
    problems: list[str] = []
    for site in sorted(sites - set(bindings) - set(records_only)):
        problems.append(f"{site}: read site in neither table")
    for site in sorted(set(bindings) & set(records_only)):
        problems.append(f"{site}: in both tables")
    for site in sorted((set(bindings) | set(records_only)) - sites):
        problems.append(f"{site}: table entry with no read site")
    trees: dict[str, dict[str, ast.AST]] = {}

    def table(path: str) -> dict[str, ast.AST]:
        if path not in trees:
            trees[path] = _functions(ast.parse(sources[path])) if path in sources else {}
        return trees[path]

    for site, triples in sorted(bindings.items()):
        path, reading = _split(site)
        functions = table(path)
        for hasher, comparer, pin in triples:
            label = f"{site} -> {hasher}/{comparer}/{pin}"
            if hasher not in functions or comparer not in functions:
                problems.append(f"{label}: named function missing")
                continue
            if not _has_hash_call(functions[hasher]):
                problems.append(f"{label}: binding_without_a_hash_call")
            if hasher != reading and reading not in _called_names(functions[hasher]):
                problems.append(f"{label}: hashing function does not reach the read")
            if not _has_comparison(functions[comparer]):
                problems.append(f"{label}: binding_without_a_comparison")
            if comparer != hasher and hasher not in _called_names(functions[comparer]):
                problems.append(f"{label}: comparing function does not call the hasher")
            if not _mentions(functions[comparer], pin):
                problems.append(f"{label}: pin name does not occur")
    for site, (hasher, reason) in sorted(records_only.items()):
        path, _reading = _split(site)
        functions = table(path)
        if hasher not in functions:
            problems.append(f"{site} -> {hasher}: named function missing")
        elif not _has_hash_call(functions[hasher]):
            problems.append(f"{site} -> {hasher}: records_only_without_a_hash_call")
        if not reason.strip():
            problems.append(f"{site}: records_only_without_a_reason")
    return problems


def _scan() -> tuple[set[str], dict[str, str]]:
    sites: set[str] = set()
    sources: dict[str, str] = {}
    for pattern in SCOPE_GLOBS:
        for path in sorted(REPO_ROOT.glob(pattern)):
            relative = path.relative_to(REPO_ROOT).as_posix()
            text = path.read_text(encoding="utf-8")
            sources[relative] = text
            if READ_NAME not in text:
                continue
            for name in blob_read_sites(text):
                sites.add(f"{relative}::{name}")
    return sites, sources


def _git_blob_id(data: bytes) -> str:
    """The 40-hex git blob object id of `data`."""
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + bytes(1) + data).hexdigest()


def test_every_reader_caller_binds_its_blob_digest() -> None:
    sites, sources = _scan()
    assert len(sites) >= SITE_FLOOR, sorted(sites)
    assert set(BINDINGS).isdisjoint(RECORDS_ONLY)
    assert sites == set(BINDINGS) | set(RECORDS_ONLY), sorted(sites)
    assert caller_binding_problems(sites, BINDINGS, RECORDS_ONLY, sources) == []
    assert all(reason.strip() for _hasher, reason in RECORDS_ONLY.values())


GOOD_SOURCE: Final[str] = (
    "def reader_fn(blob):\n"
    "    return reader.read_blob_bytes(blob, repository_root=root)\n"
    "def check(blob):\n"
    "    digest = _git_blob_id(reader_fn(blob))\n"
    "    return digest == PIN\n"
)
PLANTED_FORMS: Final[dict[str, tuple[str, dict, dict, str]]] = {
    "read_without_a_hash": (
        "def reader_fn(blob):\n    return reader.read_blob_bytes(blob, repository_root=root)\n",
        {"x.py::reader_fn": (("reader_fn", "reader_fn", "PIN"),)},
        {},
        "binding_without_a_hash_call",
    ),
    "table_entry_names_a_missing_function": (
        GOOD_SOURCE,
        {"x.py::reader_fn": (("absent_fn", "check", "PIN"),)},
        {},
        "named function missing",
    ),
    "read_site_absent_from_both_tables": (GOOD_SOURCE, {}, {}, "in neither table"),
    "binding_without_a_comparison": (
        (
            "def reader_fn(blob):\n"
            "    return _git_blob_id(reader.read_blob_bytes(blob, repository_root=root))\n"
        ),
        {"x.py::reader_fn": (("reader_fn", "reader_fn", "PIN"),)},
        {},
        "binding_without_a_comparison",
    ),
}


def test_the_good_plant_is_not_reported() -> None:
    sources = {"x.py": GOOD_SOURCE}
    sites = {f"x.py::{name}" for name in blob_read_sites(GOOD_SOURCE)}
    assert sites == {"x.py::reader_fn"}
    bindings = {"x.py::reader_fn": (("check", "check", "PIN"),)}
    assert caller_binding_problems(sites, bindings, {}, sources) == []


@pytest.mark.parametrize("form", sorted(PLANTED_FORMS))
def test_a_caller_without_a_binding_is_reported(form: str) -> None:
    text, bindings, records, expected = PLANTED_FORMS[form]
    sources = {"x.py": text}
    sites = {f"x.py::{name}" for name in blob_read_sites(text)}
    assert sites, form
    problems = caller_binding_problems(sites, bindings, records, sources)
    assert any(expected in problem for problem in problems), (form, problems)


def test_a_planted_replace_ref_substitutes_bytes_and_the_digest_binding_refuses_them(
    tmp_path: Path,
) -> None:
    repo = launcher_tests.builders._init_throwaway(tmp_path, "replace_scratch")
    original = b"the original blob bytes\n"
    replacement = b"the substituted blob bytes\n"
    original_id = launcher_tests._store_blob(repo, tmp_path, "original", original)
    replacement_id = launcher_tests._store_blob(repo, tmp_path, "replacement", replacement)
    assert original_id != replacement_id
    launcher_tests._replace_ref(repo, original_id, replacement_id, tmp_path)
    returned = reader.read_blob_bytes(original_id, repository_root=repo)
    assert returned == replacement
    assert _git_blob_id(returned) != original_id
    assert hashlib.sha256(returned).hexdigest() != hashlib.sha256(original).hexdigest()


def test_no_caller_can_set_a_no_replace_environment() -> None:
    assert not [name for name in reader.ALLOWED_GIT_ENV_NAMES if "REPLACE" in name.upper()]
    assert not [entry for entry in reader.GIT_CONFIG_OVERRIDES if "replace" in entry.lower()]


# ---------------------------------------------------------------------------------------------
# Review fix CR39-W8 (39-REVIEW.md): a renamed reference to the read is a read site too.
# ---------------------------------------------------------------------------------------------

_READER_MODULE: Final[str] = "hayes_verify.demo1a_git_reader"
RENAMED_READS: Final[dict[str, tuple[str, str]]] = {
    "alias": (
        f"read = reader.{READ_NAME}\ndef f(b):\n    return read(b, repository_root=r)\n",
        "<module>",
    ),
    "import_as": (
        (
            f"from {_READER_MODULE} import {READ_NAME} as rbb\n"
            "def f(b):\n    return rbb(b, repository_root=r)\n"
        ),
        "<module>",
    ),
    "getattr": (
        f"def f(b):\n    return getattr(reader, '{READ_NAME}')(b, repository_root=r)\n",
        "f",
    ),
    "partial": (
        (
            "import functools\ndef f(b):\n"
            f"    return functools.partial(reader.{READ_NAME}, repository_root=r)(b)\n"
        ),
        "f",
    ),
    "alias_inside_a_function": (
        f"def f(b):\n    read = reader.{READ_NAME}\n    return read(b, repository_root=r)\n",
        "f",
    ),
    "passed_as_an_argument": (f"def f(b):\n    return apply(reader.{READ_NAME}, b)\n", "f"),
}


@pytest.mark.parametrize("form", sorted(RENAMED_READS))
def test_a_renamed_reference_to_the_read_is_a_read_site(form: str) -> None:
    # The reviewer's four inputs and two more. Before, each gave no site and no problem.
    text, scope = RENAMED_READS[form]
    assert ast.parse(text).body
    sites = {f"x.py::{name}" for name in blob_read_sites(text)}
    assert sites == {f"x.py::{scope}"}
    problems = caller_binding_problems(sites, {}, {}, {"x.py": text})
    assert problems == [f"x.py::{scope}: read site in neither table"]


def test_a_mention_that_is_not_a_reference_is_not_a_site() -> None:
    # A docstring or message that only mentions the name is text, not a way to call the read.
    mention = f'"""Reads through {READ_NAME} of the reader."""\ndef f(b):\n    return b\n'
    assert blob_read_sites(mention) == set()
    assert blob_read_sites("def f(b):\n    return reader.read_tree(b)\n") == set()
    # This file's own constant is spelled in parts, so the real scan gains no site from it.
    own = Path(__file__).read_text(encoding="utf-8")
    assert "<module>" not in blob_read_sites(own)
    assert hasattr(reader, READ_NAME)
