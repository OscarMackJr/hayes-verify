"""WBLD-01 and ROADMAP 62-SC4 (plan 62-04): the run records builder is pure bytes-in.

It proves, about `src/hayes_verify/ems_v2_run_records.py`, each with a planted violator showing
the check can fail:

- import allowlist: the module's import closure, followed through first-party `hayes_verify`
  modules by `test_aa4_launcher_purity.import_closure`, is within the reader gate's allowlist plus
  `hayes_verify`, with no dynamic or I/O call site, and the module's own first-party import
  targets are exactly `hayes_verify.ems_v2_decision_reader` (a planted run-service import is
  refused);
- names: no environment, process or network name appears in the module at all;
- sweeps: the seven crash-matrix tracked-src sweep helpers (and `_first_refusal` lines) find
  nothing in the module;
- hygiene: no discovery token or symbol, exactly the two pinned 40-hex literals, ASCII, LF, no
  tab, lines at most 100 characters, no bypass token, the docstring first line, no seam string,
  no module-level `EXIT_` name;
- scope allowlist (plan 62-08, R62E-02, CR62R2-WR-01..03; it replaces the plan 62-07 name
  denylist): every Attribute and Name, import aliases resolved, is in OUTSIDE_ALLOWED, or, within
  a body statement of `write_staged`, in OUTSIDE_ALLOWED | WRITER_ALLOWED; neither set holds a
  FORBIDDEN_SCOPE_NAMES name;
- not wired (plan 62-07, CR62-WR-04): no other `src/hayes_verify` module names the builder.

It reuses the reader gate's helpers (`tests/test_ems_v2_decision_reader_purity.py`) and the
launcher gate's closure walk by module import, never by copy. Planted violators are written under
pytest's `tmp_path` or held in memory; the builder file is only read. It rules on nothing.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_ems_v2_run_records_purity.py
"""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path
from typing import Final

import pytest
import test_aa4_launcher_purity as purity
import test_ems_v2_decision_reader_purity as rp

import hayes_verify.ems_v2_run_records as rr

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
MOD: Final[str] = "src/hayes_verify/ems_v2_run_records.py"
MOD_PATH: Final[Path] = REPO_ROOT / MOD
MOD_NAME: Final[str] = "hayes_verify.ems_v2_run_records"
ALLOWED: Final[frozenset[str]] = rp.ALLOWED | {"hayes_verify"}
FIRST_PARTY: Final[str] = "hayes_verify"
FIRST_PARTY_ALLOWED: Final[frozenset[str]] = frozenset({"hayes_verify.ems_v2_decision_reader"})
PINNED_HEX: Final[frozenset[str]] = frozenset({rr.EMS_COMMIT, rr.EXPECTED_BLOB})
SEAM_TOKENS: Final[tuple[str, ...]] = ("run_" + "service", "demo3" + "_", "TEST_ONLY_" + "SEAM")
EXIT_PREFIX: Final[str] = "EX" + "IT_"
HEX40: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")


def _mod_text() -> str:
    return MOD_PATH.read_bytes().decode("utf-8")


def first_party_targets(tree: ast.AST) -> set[str]:
    """The `module` of each ImportFrom and the name of each Import that is `hayes_verify` or
    starts `hayes_verify.`; a relative import counts as first party, named by its level."""
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                targets.add(f"relative:{node.level}:{node.module or ''}")
                continue
            names = [node.module or ""]
        else:
            continue
        for name in names:
            if name == FIRST_PARTY or name.startswith(FIRST_PARTY + "."):
                targets.add(name)
    return targets


def _disallowed_problems(tops: set[str]) -> list[str]:
    if tops - ALLOWED:
        return [f"disallowed imports: {sorted(tops - ALLOWED)}"]
    return []


def _dynamic_problems(dynamic: list[tuple[str, str]]) -> list[str]:
    if dynamic:
        return [f"dynamic/IO call sites: {dynamic}"]
    return []


def _first_party_problems(targets: set[str]) -> list[str]:
    if not targets <= FIRST_PARTY_ALLOWED:
        return [f"first-party: {sorted(targets)}"]
    return []


def builder_allowlist_problems(source: Path, module_name: str) -> list[str]:
    """At most one problem per kind: disallowed imports, dynamic/IO call sites, first-party."""
    tops, dynamic = purity.import_closure(source, module_name)
    targets = first_party_targets(ast.parse(source.read_bytes().decode("utf-8")))
    return (
        _disallowed_problems(tops)
        + _dynamic_problems(dynamic)
        + _first_party_problems(targets)
    )


def _token_problems(text: str, tree: ast.Module) -> list[str]:
    tokens = [token for token in rp.DISCOVERY_TOKENS if token in text]
    return [f"token: {tokens}"] if tokens else []


def _symbol_problems(text: str, tree: ast.Module) -> list[str]:
    symbols = sorted(
        top.name
        for top in tree.body
        if isinstance(top, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        and top.name in rp.DISCOVERY_SYMBOLS
    )
    return [f"symbol: {symbols}"] if symbols else []


def _hex_problems(text: str, tree: ast.Module) -> list[str]:
    found = set(HEX40.findall(text))
    if found != PINNED_HEX:
        return [f"hex: {sorted(found)}"]
    return []


def _ascii_problems(text: str, tree: ast.Module) -> list[str]:
    if any(ord(character) > 0x7E and character != "\n" for character in text):
        return ["ascii: a character above 0x7E"]
    return []


def _cr_problems(text: str, tree: ast.Module) -> list[str]:
    return ["cr: a CR"] if "\r" in text else []


def _tab_problems(text: str, tree: ast.Module) -> list[str]:
    return ["tab: a tab"] if "\t" in text else []


def _length_problems(text: str, tree: ast.Module) -> list[str]:
    long_lines = [n for n, line in enumerate(text.split("\n"), start=1) if len(line) > 100]
    return [f"length: lines {long_lines}"] if long_lines else []


def _bypass_problems(text: str, tree: ast.Module) -> list[str]:
    return ["bypass: the four-letter token"] if rp.BYPASS_TOKEN in text else []


def _docstring_problems(text: str, tree: ast.Module) -> list[str]:
    first = (ast.get_docstring(tree) or "").split("\n", 1)[0]
    if not first.startswith(MOD + " --"):
        return [f"docstring: first line {first!r}"]
    return []


def _seam_problems(text: str, tree: ast.Module) -> list[str]:
    seams = [token for token in SEAM_TOKENS if token in text]
    return [f"seam: {seams}"] if seams else []


def _exit_problems(text: str, tree: ast.Module) -> list[str]:
    names: list[str] = []
    for top in tree.body:
        if isinstance(top, ast.Assign):
            targets = top.targets
        elif isinstance(top, (ast.AnnAssign, ast.AugAssign)):
            targets = [top.target]
        else:
            continue
        for target in targets:
            for node in ast.walk(target):
                if isinstance(node, ast.Name) and node.id.startswith(EXIT_PREFIX):
                    names.append(node.id)
    return [f"exit: {sorted(names)}"] if names else []


def builder_hygiene_problems(text: str) -> list[str]:
    """At most one problem per kind, in this order: token, symbol, hex, ascii, cr, tab, length,
    bypass, docstring, seam, exit."""
    tree = ast.parse(text)
    return (
        _token_problems(text, tree)
        + _symbol_problems(text, tree)
        + _hex_problems(text, tree)
        + _ascii_problems(text, tree)
        + _cr_problems(text, tree)
        + _tab_problems(text, tree)
        + _length_problems(text, tree)
        + _bypass_problems(text, tree)
        + _docstring_problems(text, tree)
        + _seam_problems(text, tree)
        + _exit_problems(text, tree)
    )


def test_the_builder_import_closure_is_allowlisted() -> None:
    assert purity._require_in_repo(Path(rr.__file__), MOD_NAME) == MOD_PATH.resolve()
    assert builder_allowlist_problems(MOD_PATH, MOD_NAME) == []
    assert first_party_targets(ast.parse(_mod_text())) == set(FIRST_PARTY_ALLOWED)
    tops, dynamic = purity.import_closure(MOD_PATH, MOD_NAME)
    assert {"json", "hayes_verify"} <= tops, tops
    assert dynamic == []


FORBIDDEN_FIRST_PARTY: Final[str] = "import hayes_verify.run_service_chain\n"


def test_the_builder_import_allowlist_is_load_bearing(tmp_path: Path) -> None:
    for name, source, expected in rp.PLANTED_IMPORTS:
        path = tmp_path / f"plant_{name}.py"
        path.write_bytes(source.encode("ascii"))
        problems = builder_allowlist_problems(path, f"plant_{name}")
        assert len(problems) == 1, (name, problems)
        assert re.search(expected, problems[0]), (name, problems)
    chain = tmp_path / "plant_first_party.py"
    chain.write_bytes(FORBIDDEN_FIRST_PARTY.encode("ascii"))
    problems = builder_allowlist_problems(chain, "plant_first_party")
    first_party = [problem for problem in problems if problem.startswith("first-party:")]
    assert len(first_party) == 1, problems
    assert "hayes_verify.run_service_chain" in first_party[0], problems
    reader_plant = tmp_path / "plant_reader.py"
    reader_plant.write_bytes(b"import hayes_verify.ems_v2_decision_reader\n")
    problems = builder_allowlist_problems(reader_plant, "plant_reader")
    assert not any(problem.startswith("first-party:") for problem in problems), problems
    clean = tmp_path / "plant_clean.py"
    clean.write_bytes(b"import json\n")
    assert builder_allowlist_problems(clean, "plant_clean") == []


def test_the_builder_names_no_environment_process_or_network_access() -> None:
    assert rp.environment_reach(ast.parse(_mod_text())) == []


def test_the_builder_environment_name_check_is_load_bearing() -> None:
    plants = (
        "import pathlib\nE = pathlib.os.environ\n",
        "from os import getenv\n",
        'x = "Popen"\n',
    )
    for plant in plants:
        assert rp.environment_reach(ast.parse(plant)) != [], plant
    assert rp.environment_reach(ast.parse("import json\nX = json.dumps([])\n")) == []


SWEEP_KEYS: Final[frozenset[str]] = frozenset(
    {
        "dynamic_name_access",
        "builtins_reach",
        "resolution_reach",
        "entry_rebinding",
        "entry_reach",
        "frame_introspection",
        "seal_references",
        "first_refusal",
    }
)


def test_the_builder_passes_the_crash_matrix_sweeps() -> None:
    findings = rp.sweep_findings(_mod_text())
    assert set(findings) == SWEEP_KEYS
    assert {key: value for key, value in findings.items() if value} == {}


def test_the_builder_sweeps_see_a_planted_violator() -> None:
    assert {helper for helper, _plant in rp.PLANTED_SWEEPS} == SWEEP_KEYS
    for helper, plant in rp.PLANTED_SWEEPS:
        assert rp.sweep_findings(plant)[helper], (helper, plant)


def test_the_builder_hygiene_holds() -> None:
    assert builder_hygiene_problems(_mod_text()) == []


def test_the_builder_hygiene_check_is_load_bearing() -> None:
    text = _mod_text()
    first_line = MOD + " --"
    assert first_line in text
    variants = (
        ("token", text + "# " + rp.DISCOVERY_TOKENS[0] + "\n"),
        ("symbol", text + "\n\ndef run_" + "evaluation():\n    return None\n"),
        ("hex", text + 'X = "' + "a" * 40 + '"\n'),
        ("ascii", text + "# " + chr(0xE9) + "\n"),
        ("cr", text + "# x\r\n"),
        ("tab", text + "#\tx\n"),
        ("length", text + "#" + "x" * 100 + "\n"),
        ("bypass", text + "# " + rp.BYPASS_TOKEN + "\n"),
        ("docstring", text.replace(first_line, "src/hayes_verify/other.py --", 1)),
        ("seam", text + "# " + SEAM_TOKENS[0] + "\n"),
        ("exit", text + EXIT_PREFIX + "OK: Final[int] = 0\n"),
    )
    for kind, variant in variants:
        problems = builder_hygiene_problems(variant)
        assert len(problems) == 1, (kind, problems)
        assert problems[0].startswith(kind + ":"), (kind, problems)


OUTSIDE_ALLOWED: Final[frozenset[str]] = frozenset(
    {
        "APPLICABLE", "AUTHORITY_PATH_IN_EMS", "BASIS_KEYS", "COPIED_FIELDS", "Decision",
        "DecisionRead", "EMS_COMMIT", "EXPECTED_BLOB", "Final", "Mapping", "Path", "RESOLVED_CODE",
        "ReaderInputs", "RunRecordsRefusal", "STAGED_PATH", "STAMP", "ValueError", "__init__",
        "_blob_problems", "_copied_field_problems", "_name", "_non_applicable_problems",
        "_selection_problems", "append", "authority_blob", "bytes", "canonical_bytes",
        "control_id", "control_ids", "controls", "count", "counts", "decision", "decision_state",
        "decisions", "dict", "doc", "dumps", "encode", "entry", "field", "found", "fromkeys",
        "get", "inputs", "int", "isinstance", "items", "join", "json", "list", "name", "object",
        "parse_inputs", "parse_problems", "parsed", "problems", "read", "read_decisions",
        "record", "records", "resolution_condition", "result", "self", "setdefault", "str",
        "super", "translate", "tuple", "value",
    }
)
WRITER_ALLOWED: Final[frozenset[str]] = frozenset(
    {
        "STAGED_PATH", "build_records_bytes", "control_ids", "data", "load_inputs", "name",
        "replace", "repo_root", "target", "tmp", "with_name", "write_bytes",
    }
)
FORBIDDEN_SCOPE_NAMES: Final[frozenset[str]] = frozenset(
    {
        "home", "expanduser", "cwd", "environ", "getenv", "is_file", "lstat", "readlink", "stat",
        "exists", "resolve", "open", "unlink", "mkdir", "rmdir", "touch", "chmod", "symlink_to",
        "hardlink_to", "iterdir", "glob", "rglob", "walk", "read_bytes", "read_text",
    }
)
WRITER: Final[str] = "write_staged"


def _import_aliases(tree: ast.AST) -> dict[str, str]:
    """Each name bound by `import x as y` or `from m import a as b`, mapped to the imported name."""
    aliases: dict[str, str] = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                if alias.asname:
                    aliases[alias.asname] = alias.name
    return aliases


def _writer_body_ids(tree: ast.Module) -> set[int]:
    """The ids of the nodes within the body statements of the top-level `write_staged`. Its
    decorators, default values, annotations and signature are not in the body: they count as
    outside, because they run at import time."""
    inside: set[int] = set()
    for top in tree.body:
        if isinstance(top, ast.FunctionDef) and top.name == WRITER:
            for statement in top.body:
                inside.update(id(node) for node in ast.walk(statement))
    return inside


def _allowed(name: str, in_writer: bool) -> bool:
    if in_writer:
        return name in OUTSIDE_ALLOWED | WRITER_ALLOWED
    return name in OUTSIDE_ALLOWED


def _scope_problems(source: str) -> list[str]:
    """An allowlist, not a denylist (R62E-02, CR62R2-WR-01..03): one problem per Attribute
    attribute or Name id (import aliases resolved to their imported names) outside its set,
    OUTSIDE_ALLOWED | WRITER_ALLOWED within a body statement of `write_staged`, OUTSIDE_ALLOWED
    everywhere else."""
    tree = ast.parse(source)
    aliases = _import_aliases(tree)
    inside = _writer_body_ids(tree)
    problems: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute):
            name = node.attr
        elif isinstance(node, ast.Name):
            name = aliases.get(node.id, node.id)
        else:
            continue
        if not _allowed(name, id(node) in inside):
            problems.append(f"scope: {name} at line {node.lineno}")
    return problems


def test_the_builder_stays_within_its_scope_allowlist() -> None:
    assert _scope_problems(_mod_text()) == []
    writer = [
        top for top in ast.parse(_mod_text()).body
        if isinstance(top, ast.FunctionDef) and top.name == WRITER
    ]
    assert len(writer) == 1


def test_no_scope_allowlist_admits_a_forbidden_name() -> None:
    assert OUTSIDE_ALLOWED & FORBIDDEN_SCOPE_NAMES == frozenset()
    assert WRITER_ALLOWED & FORBIDDEN_SCOPE_NAMES == frozenset()


PLANT_OUTSIDE: Final[str] = (
    "from pathlib import Path\n\n\ndef translate():\n    Path('x').write_bytes(b'')\n\n\n"
    "def write_staged():\n    return None\n"
)
PLANT_INSIDE: Final[str] = (
    "from pathlib import Path\n\n\ndef translate():\n    return None\n\n\n"
    "def write_staged():\n    Path('x').write_bytes(b'')\n"
)
WRITER_DEF: Final[str] = (
    "def write_staged(repo_root: Path, control_ids: tuple[str, ...]) -> bytes:\n"
)
TRANSLATE_LINE: Final[str] = "    decisions: dict[str, Decision] = {}\n"
TARGET_LINE: Final[str] = "    target = repo_root / STAGED_PATH\n"
WRITE_DEFAULT: Final[str] = "Path('x').write_bytes(b'')"
ALIAS_IMPORT: Final[str] ="from hayes_verify.ems_v2_decision_reader import load_inputs as li\n"
ROUND2_PLANTS: Final[tuple[tuple[str, tuple[tuple[str, str], ...], frozenset[str]], ...]] = (
    (
        "decorator_on_writer",
        ((WRITER_DEF, "@(lambda f: (Path('x').write_bytes(b''), f)[1])\n" + WRITER_DEF),),
        frozenset({"write_bytes"}),
    ),
    (
        "default_on_writer",
        ((WRITER_DEF, WRITER_DEF.replace("...]) ->", f"...], _h: object = {WRITE_DEFAULT}) ->")),),
        frozenset({"write_bytes"}),
    ),
    (
        "alias_load_inputs_in_translate",
        (
            (TRANSLATE_LINE, "    li(Path('.'))\n" + TRANSLATE_LINE),
            ("\n\nEMS_COMMIT", "\n" + ALIAS_IMPORT + "\nEMS_COMMIT"),
        ),
        frozenset({"load_inputs"}),
    ),
    (
        "home_inside_writer",
        ((TARGET_LINE, TARGET_LINE.replace("repo_root /", "Path.home().expanduser() /")),),
        frozenset({"home", "expanduser"}),
    ),
    (
        "is_file_in_translate",
        (
            (
                TRANSLATE_LINE,
                "    Path('x').is_file()\n    Path('x').lstat()\n    Path('x').readlink()\n"
                + TRANSLATE_LINE,
            ),
        ),
        frozenset({"is_file", "lstat", "readlink"}),
    ),
)


def _planted(edits: tuple[tuple[str, str], ...]) -> str:
    """The builder text with each edit applied in memory; each `old` must occur exactly once."""
    text = _mod_text()
    for old, new in edits:
        assert text.count(old) == 1, old
        text = text.replace(old, new, 1)
    return text


def _named(problems: list[str]) -> set[str]:
    return {problem.split(" ")[1] for problem in problems}


@pytest.mark.parametrize(
    ("edits", "expected"),
    [(edits, expected) for _name, edits, expected in ROUND2_PLANTS],
    ids=[name for name, _edits, _expected in ROUND2_PLANTS],
)
def test_each_round2_plant_is_refused(
    edits: tuple[tuple[str, str], ...], expected: frozenset[str]
) -> None:
    problems = _scope_problems(_planted(edits))
    assert expected <= _named(problems), problems


def test_the_scope_allowlist_is_load_bearing() -> None:
    assert _scope_problems(PLANT_OUTSIDE) == ["scope: write_bytes at line 5"]
    assert _scope_problems(PLANT_INSIDE) == []
    plants = [_planted(edits) for _name, edits, _expected in ROUND2_PLANTS]
    assert all(_scope_problems(plant) != [] for plant in plants)
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(sys.modules[__name__], "_allowed", lambda name, in_writer: True)
        assert _scope_problems(PLANT_OUTSIDE) == []
        assert [_scope_problems(plant) for plant in plants] == [[]] * len(plants)
    assert len(_scope_problems(PLANT_OUTSIDE)) == 1
    assert all(_scope_problems(plant) != [] for plant in plants)


BUILDER_TOKEN: Final[str] = "ems_v2_run_records"
SRC_PACKAGE: Final[str] = "src/hayes_verify"


def _builder_name_problems(root: Path) -> list[str]:
    """One problem per `<root>/src/hayes_verify/**/*.py`, other than the builder itself, whose
    text names the builder module (by import or in a string)."""
    problems: list[str] = []
    for path in sorted((root / SRC_PACKAGE).rglob("*.py")):
        relative = path.relative_to(root).as_posix()
        if relative == MOD:
            continue
        if BUILDER_TOKEN in path.read_bytes().decode("utf-8"):
            problems.append(f"names the builder: {relative}")
    return problems


def test_no_other_src_module_names_the_builder() -> None:
    assert MOD_PATH.is_file()
    assert BUILDER_TOKEN in _mod_text()
    assert _builder_name_problems(REPO_ROOT) == []


def test_the_builder_name_walk_is_load_bearing(tmp_path: Path) -> None:
    package = tmp_path / SRC_PACKAGE
    package.mkdir(parents=True)
    (tmp_path / MOD).write_bytes(MOD_PATH.read_bytes())
    (package / "clean.py").write_bytes(b"import json\n")
    (package / "importer.py").write_bytes(b"import hayes_verify." + BUILDER_TOKEN.encode() + b"\n")
    problems = _builder_name_problems(tmp_path)
    assert problems == [f"names the builder: {SRC_PACKAGE}/importer.py"], problems
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(sys.modules[__name__], "BUILDER_TOKEN", "\x00")
        assert _builder_name_problems(tmp_path) == []
    assert len(_builder_name_problems(tmp_path)) == 1


def test_the_module_never_bypasses_a_check() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    tokens = ("pytest." + "sk" + "ip", "sk" + "ipif", "importorsk" + "ip", "x" + "fail")
    for token in tokens:
        assert token not in source, token
