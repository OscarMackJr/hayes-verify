"""EREAD-01, D61-04 and Q8 (plan 61-02): the decision reader is pure, unwired and sweep-clean.

It proves three things about `src/hayes_verify/ems_v2_decision_reader.py`, each with a planted
violator showing the check can fail:

- purity (D61-04): the module's import closure, followed through first-party `hayes_verify`
  modules by `test_aa4_launcher_purity.import_closure`, is within the allowlist `__future__`,
  `typing`, `collections`, `json`, `hashlib`, `pathlib`, `jsonschema`, with no dynamic or I/O call
  site; and no environment, process or network name appears in the module at all (a second check
  the import allowlist cannot see, e.g. `pathlib.os.environ`);
- not wired (Q8, ROADMAP 61-SC4): no other `src/hayes_verify` file on disk names the module;
- hygiene (61-RESEARCH.md Trap T1, T2, T9): the seven crash-matrix tracked-src sweep helpers find
  nothing in the module, and it holds no discovery token or symbol, no 40-hex literal, and is
  ASCII, LF, tab-free with lines at most 100 characters.

Limit, stated as an agent reading (research assumption A4, put to the reviewer in plan 61-04): the
allowlist judges the module's own imports and its first-party closure only. It does not follow
`jsonschema` (third party) transitively, so jsonschema's own imports are not counted against
D61-04's "no network". The reader itself imports no network code, and `-p tests.aa4_suite_netblock`
blocks sockets in every run.

That A4 reading missed jsonschema's live retrieval path for a remote schema reference (CR61-03),
which `test_the_schema_reference_check_is_load_bearing` now covers.

Planted violators are written under pytest's `tmp_path` or held in memory. It reads no planning
record and rules on nothing.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_ems_v2_decision_reader_purity.py
"""

from __future__ import annotations

import ast
import json
import re
import urllib.request
from pathlib import Path
from typing import Final

import pytest
import test_aa4_launcher_purity as purity
import test_run_service_crash_matrix as crash

import hayes_verify.ems_v2_decision_reader as reader

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
MOD: Final[str] = "src/hayes_verify/ems_v2_decision_reader.py"
MOD_PATH: Final[Path] = REPO_ROOT / MOD
MOD_NAME: Final[str] = "hayes_verify.ems_v2_decision_reader"
ALLOWED: Final[frozenset[str]] = frozenset(
    {"__future__", "typing", "collections", "json", "hashlib", "pathlib", "jsonschema"}
)
ENV_NAMES: Final[frozenset[str]] = frozenset(
    {
        "environ",
        "getenv",
        "putenv",
        "unsetenv",
        "Popen",
        "check_output",
        "check_call",
        "system",
        "startfile",
        "urlopen",
        "create_connection",
        "socket",
    }
)
READER_TOKEN: Final[str] = "ems_v2_decision_reader"
DISCOVERY_TOKENS: Final[tuple[str, ...]] = ("applicability" + "_state", "live_" + "evaluat")
DISCOVERY_SYMBOLS: Final[frozenset[str]] = frozenset(
    {"run_" + "evaluation", "Evaluator" + "Registry", "collect_repository" + "_evidence"}
)
BYPASS_TOKEN: Final[str] = "sk" + "ip"
HEX40: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")


def _mod_text() -> str:
    return MOD_PATH.read_bytes().decode("utf-8")


def allowlist_problems(source: Path, module_name: str) -> list[str]:
    """The D61-04 allowlist over `source` and its first-party closure (never third party)."""
    tops, dynamic = purity.import_closure(source, module_name)
    problems: list[str] = []
    if tops - ALLOWED:
        problems.append(f"disallowed imports: {sorted(tops - ALLOWED)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {dynamic}")
    return problems


def environment_reach(tree: ast.AST) -> list[str]:
    """Every name, attribute, import alias or string constant equal to a member of ENV_NAMES."""
    found: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id in ENV_NAMES:
            found.append(f"name:{node.id}:{node.lineno}")
        elif isinstance(node, ast.Attribute) and node.attr in ENV_NAMES:
            found.append(f"attribute:{node.attr}:{node.lineno}")
        elif isinstance(node, ast.alias):
            for text in (node.name, node.asname):
                if text in ENV_NAMES:
                    found.append(f"alias:{text}:{node.lineno}")
        elif (
            isinstance(node, ast.Constant)
            and isinstance(node.value, str)
            and node.value in ENV_NAMES
        ):
            found.append(f"string:{node.value}:{node.lineno}")
    return found


def files_naming_the_reader(src_root: Path) -> tuple[list[str], int]:
    """Files under `src_root` (on disk, `__pycache__` parts left out) whose bytes hold the token,
    as sorted posix paths relative to `src_root.parent`, and the number of files scanned."""
    token = READER_TOKEN.encode("ascii")
    hits: list[str] = []
    scanned = 0
    for path in src_root.rglob("*.py"):
        if "__pycache__" in path.parts:
            continue
        scanned += 1
        if token in path.read_bytes():
            hits.append(path.relative_to(src_root.parent).as_posix())
    return sorted(hits), scanned


def sweep_findings(text: str) -> dict[str, object]:
    """The seven crash-matrix tracked-src sweep helpers over `text`, plus `_first_refusal` lines."""
    tree = ast.parse(text)
    entry_names = crash._entry_global_names(
        Path(crash.entry.__file__).read_text(encoding="utf-8")
    )
    seals = crash._seal_references(tree)
    return {
        "dynamic_name_access": crash._dynamic_name_access(tree),
        "builtins_reach": crash._builtins_reach(tree),
        "resolution_reach": crash._resolution_reach(tree),
        "entry_rebinding": crash._entry_rebinding(tree),
        "entry_reach": crash._entry_reach(tree, entry_names),
        "frame_introspection": crash._frame_introspection(tree),
        "seal_references": sorted(kind for kind, lines in seals.items() if lines),
        "first_refusal": [
            number
            for number, line in enumerate(text.split("\n"), start=1)
            if "_first_refusal" in line
        ],
    }


def hygiene_problems(text: str) -> list[str]:
    """At most one problem per kind: token, symbol, hex, ascii, cr, tab, length, bypass,
    docstring."""
    problems: list[str] = []
    tokens = [token for token in DISCOVERY_TOKENS if token in text]
    if tokens:
        problems.append(f"token: {tokens}")
    tree = ast.parse(text)
    symbols = sorted(
        top.name
        for top in tree.body
        if isinstance(top, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        and top.name in DISCOVERY_SYMBOLS
    )
    if symbols:
        problems.append(f"symbol: {symbols}")
    if HEX40.search(text):
        problems.append("hex: a 40-hex run")
    if any(ord(character) > 0x7E and character != "\n" for character in text):
        problems.append("ascii: a character above 0x7E")
    if "\r" in text:
        problems.append("cr: a CR")
    if "\t" in text:
        problems.append("tab: a tab")
    long_lines = [n for n, line in enumerate(text.split("\n"), start=1) if len(line) > 100]
    if long_lines:
        problems.append(f"length: lines {long_lines}")
    if BYPASS_TOKEN in text:
        problems.append("bypass: the four-letter token")
    docstring = ast.get_docstring(tree) or ""
    first = docstring.split("\n", 1)[0]
    if not first.startswith(MOD):
        problems.append(f"docstring: first line {first!r}")
    return problems


def test_the_import_allowlist_accepts_the_real_module() -> None:
    assert purity._require_in_repo(Path(reader.__file__), MOD_NAME) == MOD_PATH.resolve()
    assert allowlist_problems(MOD_PATH, MOD_NAME) == []
    tops, dynamic = purity.import_closure(MOD_PATH, MOD_NAME)
    assert {"json", "jsonschema"} <= tops, tops
    assert dynamic == []


PROCESS_MODULE: Final[str] = "sub" + "process"
PLANTED_IMPORTS: Final[tuple[tuple[str, str, str], ...]] = (
    ("toplevel_socket", "import socket\n", r"disallowed imports.*socket"),
    ("function_local_os", "def f():\n    import os\n    return os\n", r"disallowed imports.*os"),
    ("from_os_environ", "from os import environ\n", r"disallowed imports.*os"),
    ("process_module", f"import {PROCESS_MODULE}\n", r"disallowed imports.*" + PROCESS_MODULE),
    ("urllib_request", "import urllib.request\n", r"disallowed imports.*urllib"),
    ("importlib", "import importlib\n", r"disallowed imports.*importlib"),
    ("dunder_import", 'M = __import__("os")\n', r"dynamic/IO call sites.*__import__"),
    ("open_call", 'F = open("x")\n', r"dynamic/IO call sites.*open"),
)


def test_the_import_allowlist_is_load_bearing(tmp_path: Path) -> None:
    for name, source, expected in PLANTED_IMPORTS:
        path = tmp_path / f"plant_{name}.py"
        path.write_bytes(source.encode("ascii"))
        problems = allowlist_problems(path, f"plant_{name}")
        assert len(problems) == 1, (name, problems)
        assert re.search(expected, problems[0]), (name, problems)
    clean = tmp_path / "plant_clean.py"
    clean.write_bytes(b"import json\n")
    assert allowlist_problems(clean, "plant_clean") == []


def test_the_module_names_no_environment_process_or_network_access() -> None:
    assert environment_reach(ast.parse(_mod_text())) == []


def test_the_environment_name_check_is_load_bearing() -> None:
    plants = (
        "import pathlib\nE = pathlib.os.environ\n",
        "from os import getenv\n",
        'x = "Popen"\n',
    )
    for plant in plants:
        assert environment_reach(ast.parse(plant)) != [], plant
    assert environment_reach(ast.parse("import json\nX = json.dumps([])\n")) == []


def test_no_other_src_module_names_the_decision_reader() -> None:
    hits, scanned = files_naming_the_reader(REPO_ROOT / "src")
    assert hits == [MOD, "src/hayes_verify/ems_v2_run_records.py"], hits
    assert scanned >= 80, scanned


def test_the_not_wired_walk_is_load_bearing(tmp_path: Path) -> None:
    package = tmp_path / "src" / "hayes_verify"
    (package / "__pycache__").mkdir(parents=True)
    (package / "ems_v2_decision_reader.py").write_bytes(MOD_PATH.read_bytes())
    (package / "__pycache__" / "x.py").write_bytes(b"# ems_v2_decision_reader\n")
    importer = package / "cli_like.py"
    importer.write_bytes(b"from hayes_verify import ems_v2_decision_reader\n")
    hits, scanned = files_naming_the_reader(tmp_path / "src")
    assert hits == ["src/hayes_verify/cli_like.py", MOD], hits
    assert scanned == 2, scanned
    importer.unlink()
    hits, scanned = files_naming_the_reader(tmp_path / "src")
    assert hits == [MOD], hits
    assert scanned == 1, scanned


# WGATE-01, D63-05: the tests half of the not-wired gate is an exact path list (measured).
READER_NAMERS_TESTS: Final[tuple[str, ...]] = (
    "tests/test_demo1a_profile_boundaries.py",
    "tests/test_ems_v2_decision_reader.py",
    "tests/test_ems_v2_decision_reader_purity.py",
    "tests/test_ems_v2_decision_view.py",
    "tests/test_ems_v2_run_records.py",
    "tests/test_ems_v2_run_records_purity.py",
)
RUN_SERVICE_MODULE_GLOB: Final[str] = "run_service_*.py"


def not_wired_problems(hits: list[str], admitted: tuple[str, ...]) -> list[str]:
    """The hits against the admitted paths as an exact set: `extra: <path>` for each hit not
    admitted, then `missing: <path>` for each admitted path not hit."""
    extra = [f"extra: {path}" for path in hits if path not in admitted]
    missing = [f"missing: {path}" for path in admitted if path not in hits]
    return extra + missing


def test_no_other_test_module_names_the_decision_reader() -> None:
    hits, scanned = files_naming_the_reader(REPO_ROOT / "tests")
    assert not_wired_problems(hits, READER_NAMERS_TESTS) == [], hits
    assert hits == list(READER_NAMERS_TESTS)
    assert scanned >= 340, scanned


def test_the_test_side_not_wired_walk_is_load_bearing(tmp_path: Path) -> None:
    tests_root = tmp_path / "tests"
    (tests_root / "__pycache__").mkdir(parents=True)
    for admitted in READER_NAMERS_TESTS:
        (tmp_path / admitted).write_bytes(b"# ems_v2_decision_reader\n")
    (tests_root / "__pycache__" / "x.py").write_bytes(b"# ems_v2_decision_reader\n")
    planted = tests_root / "test_planted.py"
    planted.write_bytes(b"from hayes_verify import ems_v2_decision_reader\n")
    hits, scanned = files_naming_the_reader(tests_root)
    assert not_wired_problems(hits, READER_NAMERS_TESTS) == ["extra: tests/test_planted.py"]
    assert scanned == 7, scanned
    planted.unlink()
    hits, scanned = files_naming_the_reader(tests_root)
    assert not_wired_problems(hits, READER_NAMERS_TESTS) == [], hits
    assert scanned == 6, scanned
    dropped = READER_NAMERS_TESTS[2]
    (tmp_path / dropped).write_bytes(b"# no reader name here\n")
    hits, scanned = files_naming_the_reader(tests_root)
    assert not_wired_problems(hits, READER_NAMERS_TESTS) == [f"missing: {dropped}"], hits
    assert scanned == 6, scanned


def reader_closure_problems(closure_names: set[str]) -> list[str]:
    """One problem when the reader's module name is in `closure_names`, else none."""
    return [f"reader in closure: {MOD_NAME}"] if MOD_NAME in closure_names else []


def _run_service_module_names() -> list[str]:
    package = REPO_ROOT / "src" / "hayes_verify"
    return [
        f"hayes_verify.{path.stem}"
        for path in sorted(package.glob(RUN_SERVICE_MODULE_GLOB))
    ]


def test_the_reader_is_outside_every_run_service_import_closure() -> None:
    """The entry closure holds every `run_service_*` module, so it is a superset of each of
    their closures; the reader is outside it."""
    closure = crash._run_service_import_closure()
    modules = _run_service_module_names()
    assert len(modules) == 8, modules
    assert [name for name in modules if name not in closure] == [], sorted(closure)
    assert reader_closure_problems(set(closure)) == []
    assert tuple(sorted(closure)) == crash.RUN_SERVICE_IMPORT_CLOSURE


def test_the_closure_check_is_load_bearing() -> None:
    planted = crash._hayes_imports(
        ast.parse("from hayes_verify import ems_v2_decision_reader\n"), "hayes_verify"
    )
    assert MOD_NAME in planted, planted
    original = crash._hayes_imports

    def wired(tree: ast.Module, package: str) -> list[str]:
        names = original(tree, package)
        if package == "hayes_verify" and "hayes_verify.run_service_request" in names:
            return [*names, MOD_NAME]
        return names

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(crash, "_hayes_imports", wired)
        armed = crash._run_service_import_closure()
        assert MOD_NAME in armed, sorted(armed)
        assert reader_closure_problems(set(armed)) == [f"reader in closure: {MOD_NAME}"]
    restored = crash._run_service_import_closure()
    assert MOD_NAME not in restored, sorted(restored)
    assert reader_closure_problems(set(restored)) == []


def test_the_module_passes_the_crash_matrix_sweeps() -> None:
    findings = sweep_findings(_mod_text())
    assert set(findings) == {
        "dynamic_name_access",
        "builtins_reach",
        "resolution_reach",
        "entry_rebinding",
        "entry_reach",
        "frame_introspection",
        "seal_references",
        "first_refusal",
    }
    assert {key: value for key, value in findings.items() if value} == {}


PLANTED_SWEEPS: Final[tuple[tuple[str, str], ...]] = (
    ("dynamic_name_access", "def f(o, n):\n    return getattr(o, n)\n"),
    ("builtins_reach", 'X = "builtins"\n'),
    ("resolution_reach", "import inspect\n"),
    ("entry_rebinding", "import hayes_verify.run_service_entry as e\ne.X = 1\n"),
    ("entry_reach", "import hayes_verify.run_service_entry\n"),
    ("frame_introspection", "import sys\nF = sys._getframe()\n"),
    ("seal_references", "_seal = 1\n"),
    ("first_refusal", "# _first_refusal\n"),
)


def test_the_crash_matrix_sweeps_see_a_planted_violator() -> None:
    for helper, plant in PLANTED_SWEEPS:
        assert sweep_findings(plant)[helper], (helper, plant)


def test_the_module_hygiene_holds() -> None:
    assert hygiene_problems(_mod_text()) == []


def test_the_module_hygiene_check_is_load_bearing() -> None:
    text = _mod_text()
    first_line = "src/hayes_verify/ems_v2_decision_reader.py --"
    assert first_line in text
    variants = (
        ("token", text + "# " + DISCOVERY_TOKENS[0] + "\n"),
        ("symbol", text + "\n\ndef run_" + "evaluation():\n    return None\n"),
        ("hex", text + 'X = "' + "a" * 40 + '"\n'),
        ("ascii", text + "# " + chr(0xE9) + "\n"),
        ("cr", text + "# x\r\n"),
        ("tab", text + "#\tx\n"),
        ("length", text + "#" + "x" * 100 + "\n"),
        ("bypass", text + "# " + BYPASS_TOKEN + "\n"),
        ("docstring", text.replace(first_line, "src/hayes_verify/other.py --", 1)),
    )
    for kind, variant in variants:
        problems = hygiene_problems(variant)
        assert len(problems) == 1, (kind, problems)
        assert problems[0].startswith(kind + ":"), (kind, problems)


def test_the_schema_reference_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """CR61-03: no schema bytes make the reader fetch a reference (D61-04).

    The A4 reading of the module docstring missed jsonschema's live retrieval path: a validator
    built without a registry fetches a non-local reference through `urllib.request.urlopen`.
    Here `urlopen` is an in-memory recorder that raises, so no socket or URL is ever opened.
    Armed, a reference mutant is refused as DR15 with no recorded call; with
    `_reference_problems` disarmed in memory the call is recorded; restored, none again.
    """
    calls: list[str] = []

    def recorder(request: urllib.request.Request, *args: object, **kwargs: object) -> object:
        calls.append(request.full_url)
        raise OSError("no network in this test")

    monkeypatch.setattr(urllib.request, "urlopen", recorder)
    inputs = reader.load_inputs(REPO_ROOT)
    assert reader.reader_problems(inputs) == []
    assert calls == [], calls

    def with_facts(node: dict) -> reader.ReaderInputs:
        schema = json.loads(inputs.schema_bytes)
        schema["properties"]["facts"] = node
        return inputs._replace(schema_bytes=(json.dumps(schema) + "\n").encode("utf-8"))

    remote = with_facts({"$ref": "https://example.invalid/state.json"})
    mutants = (
        remote,
        with_facts({"$ref": "state.json"}),
        with_facts({"$dynamicRef": "https://example.invalid/d.json"}),
    )
    for mutant in mutants:
        problems = reader.reader_problems(mutant)
        assert calls == [], calls
        assert problems, problems
        assert all(problem.startswith("DR15:") for problem in problems), problems
        with pytest.raises(reader.DecisionReaderRefusal):
            reader.read_decisions(mutant)
        assert calls == [], calls
        calls.clear()
    with monkeypatch.context() as patch:
        patch.setattr(reader, "_reference_problems", lambda schema: [])
        reader.reader_problems(remote)
        assert calls == ["https://example.invalid/state.json"], calls
    calls.clear()
    problems = reader.reader_problems(remote)
    assert any(problem.startswith("DR15:") for problem in problems), problems
    assert calls == [], calls


def test_the_module_never_bypasses_a_check() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    tokens = ("pytest." + "sk" + "ip", "sk" + "ipif", "importorsk" + "ip", "x" + "fail")
    for token in tokens:
        assert token not in source, token
