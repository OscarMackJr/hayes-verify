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
import hashlib
import os
import re
import subprocess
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
    assert WRITER_ALLOWED - OUTSIDE_ALLOWED == WRITER_ONLY
    assert OUTSIDE_ALLOWED & (WRITER_ONLY | IO_NAMES_NEVER_OUTSIDE) == frozenset()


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


NODE_TYPES_ALLOWED: Final[frozenset[str]] = frozenset(
    {
        "Add", "And", "AnnAssign", "Assign", "Attribute", "BinOp", "BitOr", "BoolOp", "Call",
        "ClassDef", "Compare", "Constant", "Continue", "Dict", "Div", "Eq", "Expr", "For",
        "FormattedValue", "FunctionDef", "Gt", "If", "Import", "ImportFrom", "In", "Is",
        "JoinedStr", "List", "ListComp", "Load", "Module", "Name", "Not", "NotEq", "NotIn", "Or",
        "Raise", "Return", "Store", "Subscript", "Tuple", "UnaryOp", "alias", "arg", "arguments",
        "comprehension", "keyword",
    }
)
WRITER_ONLY: Final[frozenset[str]] = frozenset(
    {
        "build_records_bytes", "data", "load_inputs", "replace", "repo_root", "target", "tmp",
        "with_name", "write_bytes",
    }
)
IO_NAMES_NEVER_OUTSIDE: Final[frozenset[str]] = frozenset(
    {"write_text", "rename", "absolute", "samefile"}
)
WRITE_LINE: Final[str] = "    tmp.write_bytes(data)\n"
REFUSAL_CLASS: Final[str] = "RunRecordsRefusal"


def _refusal_exempt_ids(tree: ast.Module) -> set[int]:
    """The ids of the nodes inside `RunRecordsRefusal.__init__` (a top-level ClassDef and its
    FunctionDef `__init__`), where the single `self.problems` store is the one exempt
    attribute store (D63-04, CR62R3-WR-02)."""
    exempt: set[int] = set()
    for top in tree.body:
        if isinstance(top, ast.ClassDef) and top.name == REFUSAL_CLASS:
            for item in top.body:
                if isinstance(item, ast.FunctionDef) and item.name == "__init__":
                    exempt.update(id(node) for node in ast.walk(item))
    return exempt


def _is_exempt_store(node: ast.Attribute, exempt: set[int]) -> bool:
    return (
        isinstance(node.value, ast.Name)
        and node.value.id == "self"
        and node.attr == "problems"
        and id(node) in exempt
    )


def _construct_refusal(node: ast.AST, in_writer: bool, exempt: set[int]) -> list[str]:
    """The per-node predicate of the construct gate (D63-04, CR62R3-WR-01/02): a node type not
    in NODE_TYPES_ALLOWED (so `match`, `global` and `nonlocal` are refused); a MatchClass
    `kwd_attrs` name the scope allowlist refuses; an Attribute in Store or Del context other
    than `self.problems` inside `RunRecordsRefusal.__init__`."""
    line = getattr(node, "lineno", 0)
    problems: list[str] = []
    kind = type(node).__name__
    if kind not in NODE_TYPES_ALLOWED:
        problems.append(f"scope: {kind} at line {line}")
    if isinstance(node, ast.MatchClass):
        problems.extend(
            f"scope: {attr} at line {line}"
            for attr in node.kwd_attrs
            if not _allowed(attr, in_writer)
        )
    if (
        isinstance(node, ast.Attribute)
        and isinstance(node.ctx, (ast.Store, ast.Del))
        and not _is_exempt_store(node, exempt)
    ):
        problems.append(f"scope: attribute-store at line {line}")
    return problems


def _construct_problems(source: str) -> list[str]:
    """The construct gate beside `_scope_problems` (D63-04, CR62R3-WR-01/02): the source is
    parsed, never executed, and every node is judged by `_construct_refusal`, looked up on this
    module at call time so a test can disarm it in memory."""
    tree = ast.parse(source)
    inside = _writer_body_ids(tree)
    exempt = _refusal_exempt_ids(tree)
    module = sys.modules[__name__]
    problems: list[str] = []
    for node in ast.walk(tree):
        problems.extend(module._construct_refusal(node, id(node) in inside, exempt))
    return problems


MATCH_ROUND3: Final[tuple[str, ...]] = ("Match", "match_case", "MatchClass", "MatchAs")
GLOBALS_CASE: Final[str] = (
    "        case object(__init__=object(__globals__={{'os': object({}=value)}})):\n"
)
ROUND3_PLANTS: Final[tuple[tuple[str, tuple[tuple[str, str], ...], frozenset[str]], ...]] = (
    (
        "match_home_in_translate",
        (
            (
                TRANSLATE_LINE,
                "    match Path:\n        case object(home=value):\n            value()\n"
                + TRANSLATE_LINE,
            ),
        ),
        frozenset({*MATCH_ROUND3, "home"}),
    ),
    (
        "match_write_in_translate",
        (
            (
                TRANSLATE_LINE,
                "    match Path('x'):\n        case object(write_bytes=value):\n"
                "            value(b'')\n" + TRANSLATE_LINE,
            ),
        ),
        frozenset({*MATCH_ROUND3, "write_bytes"}),
    ),
    (
        "match_os_environ_in_translate",
        (
            (
                TRANSLATE_LINE,
                "    match Path:\n" + GLOBALS_CASE.format("environ")
                + "            value.get('HOME')\n" + TRANSLATE_LINE,
            ),
        ),
        frozenset({*MATCH_ROUND3, "MatchMapping", "__globals__", "environ"}),
    ),
    (
        "match_os_system_in_translate",
        (
            (
                TRANSLATE_LINE,
                "    match Path:\n" + GLOBALS_CASE.format("system")
                + "            value('echo x')\n" + TRANSLATE_LINE,
            ),
        ),
        frozenset({*MATCH_ROUND3, "MatchMapping", "__globals__", "system"}),
    ),
    (
        "match_home_in_writer",
        (
            (
                TARGET_LINE,
                "    match Path:\n        case object(home=value):\n"
                "            target = value() / STAGED_PATH\n" + TARGET_LINE,
            ),
        ),
        frozenset({*MATCH_ROUND3, "home"}),
    ),
    (
        "smuggle_attr_store",
        (
            (WRITE_LINE, "    RunRecordsRefusal.found = load_inputs\n" + WRITE_LINE),
            (TRANSLATE_LINE, "    RunRecordsRefusal.found(Path('.'))\n" + TRANSLATE_LINE),
        ),
        frozenset({"attribute-store"}),
    ),
    (
        "smuggle_global",
        (
            (WRITE_LINE, "    global found\n    found = tmp.write_bytes\n" + WRITE_LINE),
            (TRANSLATE_LINE, "    found(b'')\n" + TRANSLATE_LINE),
        ),
        frozenset({"Global"}),
    ),
)


def test_the_builder_uses_only_allowlisted_constructs() -> None:
    assert _construct_problems(_mod_text()) == []
    kinds = {type(node).__name__ for node in ast.walk(ast.parse(_mod_text()))}
    assert kinds == NODE_TYPES_ALLOWED, sorted(kinds ^ NODE_TYPES_ALLOWED)


@pytest.mark.parametrize(
    "edits",
    [edits for _name, edits, _expected in ROUND3_PLANTS],
    ids=[name for name, _edits, _expected in ROUND3_PLANTS],
)
def test_the_round2_gate_misses_each_round3_plant(edits: tuple[tuple[str, str], ...]) -> None:
    assert _scope_problems(_planted(edits)) == []


@pytest.mark.parametrize(
    ("edits", "expected"),
    [(edits, expected) for _name, edits, expected in ROUND3_PLANTS],
    ids=[name for name, _edits, _expected in ROUND3_PLANTS],
)
def test_each_round3_plant_is_refused(
    edits: tuple[tuple[str, str], ...], expected: frozenset[str]
) -> None:
    problems = _construct_problems(_planted(edits))
    assert _named(problems) == expected, problems


def test_the_construct_gate_is_load_bearing() -> None:
    plants = [_planted(edits) for _name, edits, _expected in ROUND3_PLANTS]
    armed = [_construct_problems(plant) for plant in plants]
    assert all(result != [] for result in armed), armed
    assert _construct_problems(_mod_text()) == []
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(sys.modules[__name__], "_construct_refusal", lambda *_arguments: [])
        assert [_construct_problems(plant) for plant in plants] == [[]] * len(plants)
    assert [_construct_problems(plant) for plant in plants] == armed


def _disjointness_problems(outside: frozenset[str], writer: frozenset[str]) -> list[str]:
    """CR62R3-WR-03 (D63-04): the writer-only names are exactly WRITER_ONLY, and OUTSIDE_ALLOWED
    holds no writer-only or never-outside I/O name; neither set holds a forbidden name."""
    problems: list[str] = []
    if writer - outside != WRITER_ONLY:
        problems.append(f"writer-only: {sorted(writer - outside)}")
    problems.extend(
        f"outside holds: {name}"
        for name in sorted(outside & (WRITER_ONLY | IO_NAMES_NEVER_OUTSIDE))
    )
    problems.extend(
        f"forbidden: {name}" for name in sorted((outside | writer) & FORBIDDEN_SCOPE_NAMES)
    )
    return problems


def test_the_writer_only_disjointness_is_load_bearing() -> None:
    assert _disjointness_problems(OUTSIDE_ALLOWED, WRITER_ALLOWED) == []
    widened = WRITER_ONLY | IO_NAMES_NEVER_OUTSIDE
    assert len(widened) == 13
    for name in sorted(widened):
        problems = _disjointness_problems(OUTSIDE_ALLOWED | {name}, WRITER_ALLOWED)
        assert problems != [], name
    assert _disjointness_problems(OUTSIDE_ALLOWED, WRITER_ALLOWED) == []


WRITER_CALL_ONLY: Final[frozenset[str]] = frozenset(
    {"build_records_bytes", "load_inputs", "replace", "with_name", "write_bytes"}
)
STAMP_ANCHOR: Final[str] = "STAMP: Final[str]"
REFUSAL_DOC_LINE: Final[str] = (
    '    """The build is refused; `problems` lists every problem found (D62-02)."""\n'
)
INIT_LINE: Final[str] = '        super().__init__("; ".join(problems))\n'
CANONICAL_RETURN_LINE: Final[str] = (
    '    return (json.dumps(records, indent=2, sort_keys=True) + "\\n").encode("utf-8")\n'
)
CAPABILITY_RULES: Final[tuple[tuple[str, str], ...]] = (
    ("value", "_value_refusal"),
    ("self_rebind", "_rebind_refusal"),
    ("unpinned_store", "_store_refusal"),
    ("nested_def", "_nested_def_refusal"),
)
RULE_SIDS: Final[dict[str, str]] = {
    "self_rebind": "self-rebind",
    "unpinned_store": "unpinned-store",
    "nested_def": "nested-def",
}


def _rule_sids(rule_id: str, named: set[str] | frozenset[str]) -> set[str]:
    """The members of `named` that belong to the rule `rule_id`: the `value:` prefix for
    `value`, else exactly `self-rebind`, `unpinned-store` or `nested-def`."""
    if rule_id == "value":
        return {sid for sid in named if sid.startswith("value:")}
    return {sid for sid in named if sid == RULE_SIDS[rule_id]}


def _refusal_init(tree: ast.Module) -> ast.FunctionDef | None:
    """The FunctionDef `__init__` directly in the body of the top-level ClassDef REFUSAL_CLASS."""
    for top in tree.body:
        if isinstance(top, ast.ClassDef) and top.name == REFUSAL_CLASS:
            for item in top.body:
                if isinstance(item, ast.FunctionDef) and item.name == "__init__":
                    return item
    return None


def _pinned_store_ids(tree: ast.Module) -> tuple[set[int], str | None]:
    """RV1 (CR63-WR-02): the ids of the Attribute targets `<first>.problems` of the Assign and
    AnnAssign statements directly in `RunRecordsRefusal.__init__`'s body (not nested), where
    `<first>` is the Name of `__init__`'s first parameter; plus that parameter's name. It is
    `(set(), None)` when there is no `__init__` or no positional parameter."""
    init = _refusal_init(tree)
    if init is None or not init.args.args:
        return set(), None
    first = init.args.args[0].arg
    pinned: set[int] = set()
    for statement in init.body:
        if isinstance(statement, ast.Assign):
            targets = list(statement.targets)
        elif isinstance(statement, ast.AnnAssign):
            targets = [statement.target]
        else:
            continue
        for target in targets:
            if (
                isinstance(target, ast.Attribute)
                and isinstance(target.value, ast.Name)
                and target.value.id == first
                and target.attr == "problems"
            ):
                pinned.add(id(target))
    return pinned, first


def _top_def_ids(tree: ast.Module) -> set[int]:
    """RV4 (N1): the ids of every FunctionDef or ClassDef directly in the module body, plus
    `RunRecordsRefusal.__init__`'s id; every other def is nested."""
    tops = {
        id(top) for top in tree.body if isinstance(top, (ast.FunctionDef, ast.ClassDef))
    }
    init = _refusal_init(tree)
    if init is not None:
        tops.add(id(init))
    return tops


def _value_refusal(node: ast.AST, call_funcs: set[int], aliases: dict[str, str]) -> list[str]:
    """RV1 (CR63-WR-01): a writer-only callable as a value, not as the direct `func` of a Call."""
    if isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Load):
        name = node.attr
    elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
        name = aliases.get(node.id, node.id)
    else:
        return []
    if name in WRITER_CALL_ONLY and id(node) not in call_funcs:
        return [f"scope: value:{name} at line {getattr(node, 'lineno', 0)}"]
    return []


def _rebind_refusal(node: ast.AST, first: str | None) -> list[str]:
    """RV1 (CR63-WR-02): a Name in Store or Del context that rebinds `self` or `__init__`'s
    first parameter."""
    if (
        isinstance(node, ast.Name)
        and isinstance(node.ctx, (ast.Store, ast.Del))
        and (node.id == "self" or node.id == first)
    ):
        return [f"scope: self-rebind at line {getattr(node, 'lineno', 0)}"]
    return []


def _store_refusal(node: ast.AST, pinned: set[int]) -> list[str]:
    """RV1 (CR63-WR-02): an Attribute in Store or Del context other than the pinned store."""
    if (
        isinstance(node, ast.Attribute)
        and isinstance(node.ctx, (ast.Store, ast.Del))
        and id(node) not in pinned
    ):
        return [f"scope: unpinned-store at line {getattr(node, 'lineno', 0)}"]
    return []


def _nested_def_refusal(node: ast.AST, top_defs: set[int]) -> list[str]:
    """RV4 (N1): a FunctionDef or ClassDef that is neither at module top level nor
    `RunRecordsRefusal.__init__`. A structural, allowlist-shaped rule: the admitted defs are
    named by position, not by a list of refused names."""
    if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and id(node) not in top_defs:
        return [f"scope: nested-def at line {getattr(node, 'lineno', 0)}"]
    return []


def _capability_refusal(
    node: ast.AST,
    call_funcs: set[int],
    aliases: dict[str, str],
    pinned: set[int],
    first: str | None,
    top_defs: set[int],
) -> list[str]:
    """The per-node predicate of the capability gate (RV1, CR63-WR-01/02; RV4): the four
    sub-predicates in CAPABILITY_RULES order, each looked up on this module at call time so any
    one can be disarmed alone in memory."""
    module = sys.modules[__name__]
    arguments: dict[str, tuple[object, ...]] = {
        "_value_refusal": (call_funcs, aliases),
        "_rebind_refusal": (first,),
        "_store_refusal": (pinned,),
        "_nested_def_refusal": (top_defs,),
    }
    problems: list[str] = []
    for _rule_id, predicate in CAPABILITY_RULES:
        problems.extend(getattr(module, predicate)(node, *arguments[predicate]))
    return problems


def _capability_problems(source: str) -> list[str]:
    """The capability gate beside `_scope_problems` and `_construct_problems` (RV1,
    CR63-WR-01/02; RV4): a writer-only callable may exist only as the direct target of a call;
    the one admitted attribute store is `<first>.problems` directly in
    `RunRecordsRefusal.__init__`'s body, and rebinding `self` or that first parameter is
    refused; every def not at module top level (other than that `__init__`) is refused, a
    structural (allowlist-shaped) rule. This gate, not the unchanged `_is_exempt_store`,
    enforces the pin. The source is parsed, never executed."""
    tree = ast.parse(source)
    call_funcs = {id(node.func) for node in ast.walk(tree) if isinstance(node, ast.Call)}
    aliases = _import_aliases(tree)
    pinned, first = _pinned_store_ids(tree)
    top_defs = _top_def_ids(tree)
    module = sys.modules[__name__]
    problems: list[str] = []
    for node in ast.walk(tree):
        problems.extend(
            module._capability_refusal(node, call_funcs, aliases, pinned, first, top_defs)
        )
    return problems


ROUND4_PLANTS: Final[tuple[tuple[str, tuple[tuple[str, str], ...], frozenset[str]], ...]] = (
    (
        "module_list_append",
        (
            (STAMP_ANCHOR, "found: Final[list[object]] = []\n" + STAMP_ANCHOR),
            (WRITE_LINE, "    found.append(tmp.write_bytes)\n" + WRITE_LINE),
            (TRANSLATE_LINE, "    found[0](b'')\n" + TRANSLATE_LINE),
        ),
        frozenset({"value:write_bytes"}),
    ),
    (
        "module_dict_subscript_store",
        (
            (STAMP_ANCHOR, "found: Final[dict[str, object]] = {}\n" + STAMP_ANCHOR),
            (WRITE_LINE, "    found['w'] = load_inputs\n" + WRITE_LINE),
            (TRANSLATE_LINE, "    found['w'](Path('.'))\n" + TRANSLATE_LINE),
        ),
        frozenset({"value:load_inputs"}),
    ),
    (
        "setdefault_into_module_dict",
        (
            (STAMP_ANCHOR, "found: Final[dict[str, object]] = {}\n" + STAMP_ANCHOR),
            (WRITE_LINE, "    found.setdefault('w', tmp.write_bytes)\n" + WRITE_LINE),
            (TRANSLATE_LINE, "    found.get('w')(b'')\n" + TRANSLATE_LINE),
        ),
        frozenset({"value:write_bytes"}),
    ),
    (
        "class_attr_list_append",
        (
            (REFUSAL_DOC_LINE, REFUSAL_DOC_LINE + "\n    found: list[object] = []\n"),
            (WRITE_LINE, "    RunRecordsRefusal.found.append(tmp.replace)\n" + WRITE_LINE),
            (TRANSLATE_LINE, "    RunRecordsRefusal.found[0](Path('x'))\n" + TRANSLATE_LINE),
        ),
        frozenset({"value:replace"}),
    ),
    (
        "pass_capability_to_outside_fn",
        (
            (WRITE_LINE, "    canonical_bytes(tmp.write_bytes)\n" + WRITE_LINE),
            (
                CANONICAL_RETURN_LINE,
                "    if isinstance(records, bytes):\n        return records\n    records(b'')\n"
                + CANONICAL_RETURN_LINE,
            ),
        ),
        frozenset({"value:write_bytes"}),
    ),
    (
        "exempt_self_rebind",
        (
            (INIT_LINE, INIT_LINE + "        self = RunRecordsRefusal\n"),
            (WRITE_LINE, "    RunRecordsRefusal([tmp.write_bytes])\n" + WRITE_LINE),
            (TRANSLATE_LINE, "    RunRecordsRefusal.problems[0](b'')\n" + TRANSLATE_LINE),
        ),
        frozenset({"self-rebind", "value:write_bytes"}),
    ),
    (
        "unpinned_problems_store",
        (
            (
                INIT_LINE,
                INIT_LINE + "        if problems:\n            self.problems = tuple(problems)\n",
            ),
        ),
        frozenset({"unpinned-store"}),
    ),
    (
        "nested_def_closure_in_writer",
        (
            (
                WRITE_LINE,
                "    def record():\n        tmp.write_bytes(b'')\n    canonical_bytes(record)\n"
                + WRITE_LINE,
            ),
            (
                CANONICAL_RETURN_LINE,
                "    if not isinstance(records, dict):\n        return records()\n"
                + CANONICAL_RETURN_LINE,
            ),
        ),
        frozenset({"nested-def"}),
    ),
)
ROUND4_DISARMED: Final[dict[str, dict[str, frozenset[str]]]] = {
    "value": {
        "module_list_append": frozenset(),
        "module_dict_subscript_store": frozenset(),
        "setdefault_into_module_dict": frozenset(),
        "class_attr_list_append": frozenset(),
        "pass_capability_to_outside_fn": frozenset(),
        "exempt_self_rebind": frozenset({"self-rebind"}),
        "unpinned_problems_store": frozenset({"unpinned-store"}),
        "nested_def_closure_in_writer": frozenset({"nested-def"}),
    },
    "self_rebind": {
        "module_list_append": frozenset({"value:write_bytes"}),
        "module_dict_subscript_store": frozenset({"value:load_inputs"}),
        "setdefault_into_module_dict": frozenset({"value:write_bytes"}),
        "class_attr_list_append": frozenset({"value:replace"}),
        "pass_capability_to_outside_fn": frozenset({"value:write_bytes"}),
        "exempt_self_rebind": frozenset({"value:write_bytes"}),
        "unpinned_problems_store": frozenset({"unpinned-store"}),
        "nested_def_closure_in_writer": frozenset({"nested-def"}),
    },
    "unpinned_store": {
        "module_list_append": frozenset({"value:write_bytes"}),
        "module_dict_subscript_store": frozenset({"value:load_inputs"}),
        "setdefault_into_module_dict": frozenset({"value:write_bytes"}),
        "class_attr_list_append": frozenset({"value:replace"}),
        "pass_capability_to_outside_fn": frozenset({"value:write_bytes"}),
        "exempt_self_rebind": frozenset({"self-rebind", "value:write_bytes"}),
        "unpinned_problems_store": frozenset(),
        "nested_def_closure_in_writer": frozenset({"nested-def"}),
    },
    "nested_def": {
        "module_list_append": frozenset({"value:write_bytes"}),
        "module_dict_subscript_store": frozenset({"value:load_inputs"}),
        "setdefault_into_module_dict": frozenset({"value:write_bytes"}),
        "class_attr_list_append": frozenset({"value:replace"}),
        "pass_capability_to_outside_fn": frozenset({"value:write_bytes"}),
        "exempt_self_rebind": frozenset({"self-rebind", "value:write_bytes"}),
        "unpinned_problems_store": frozenset({"unpinned-store"}),
        "nested_def_closure_in_writer": frozenset(),
    },
}


def _round4_named() -> dict[str, set[str]]:
    return {
        name: _named(_capability_problems(_planted(edits)))
        for name, edits, _expected in ROUND4_PLANTS
    }


def _round4_expected() -> dict[str, set[str]]:
    return {name: set(expected) for name, _edits, expected in ROUND4_PLANTS}


def test_the_builder_holds_no_writer_capability_value() -> None:
    assert _capability_problems(_mod_text()) == []
    assert WRITER_CALL_ONLY <= WRITER_ONLY
    assert WRITER_ONLY - WRITER_CALL_ONLY == frozenset({"data", "repo_root", "target", "tmp"})
    tree = ast.parse(_mod_text())
    pinned, first = _pinned_store_ids(tree)
    assert len(pinned) == 1
    assert first == "self"
    defs = [node for node in ast.walk(tree) if isinstance(node, (ast.FunctionDef, ast.ClassDef))]
    assert len(_top_def_ids(tree)) == 10
    assert len(_top_def_ids(tree)) == len(defs)


@pytest.mark.parametrize(
    "edits",
    [edits for _name, edits, _expected in ROUND4_PLANTS],
    ids=[name for name, _edits, _expected in ROUND4_PLANTS],
)
def test_the_round3_gates_miss_each_round4_plant(edits: tuple[tuple[str, str], ...]) -> None:
    planted = _planted(edits)
    assert _scope_problems(planted) == []
    assert _construct_problems(planted) == []


@pytest.mark.parametrize(
    ("edits", "expected"),
    [(edits, expected) for _name, edits, expected in ROUND4_PLANTS],
    ids=[name for name, _edits, _expected in ROUND4_PLANTS],
)
def test_each_round4_plant_is_refused(
    edits: tuple[tuple[str, str], ...], expected: frozenset[str]
) -> None:
    problems = _capability_problems(_planted(edits))
    assert _named(problems) == expected, problems


def test_the_capability_gate_is_load_bearing() -> None:
    armed = _round4_named()
    assert armed == _round4_expected(), armed
    assert _capability_problems(_mod_text()) == []
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(sys.modules[__name__], "_capability_refusal", lambda *_arguments: [])
        assert _round4_named() == {name: set() for name in armed}
    assert _round4_named() == armed


@pytest.mark.parametrize(
    "rule",
    [rule for rule, _predicate in CAPABILITY_RULES],
    ids=[rule for rule, _predicate in CAPABILITY_RULES],
)
def test_each_capability_rule_is_load_bearing(rule: str) -> None:
    predicate = dict(CAPABILITY_RULES)[rule]
    expected = _round4_expected()
    assert _round4_named() == expected
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(sys.modules[__name__], predicate, lambda *_arguments: [])
        disarmed = _round4_named()
        for name, sids in expected.items():
            assert disarmed[name] == set(ROUND4_DISARMED[rule][name]), (name, disarmed[name])
            assert disarmed[name] == sids - _rule_sids(rule, sids), (name, disarmed[name])
        assert any(disarmed[name] != sids for name, sids in expected.items())
        assert _capability_problems(_mod_text()) == []
    assert _round4_named() == expected


BUILDER_AST_SHA256: Final[str] = "ca9abfc83bc50bd3efea4c34daba43deacecc314f10d7c1ba54bc3ccc033dc9e"
BUILDER_AST_PYTHON: Final[tuple[int, int]] = (3, 12)
REFUSAL_CLASS_ANCHOR: Final[str] = "class RunRecordsRefusal("
INIT_DEF_LINE: Final[str] = (
    "    def __init__(self, problems: list[str] | tuple[str, ...]) -> None:\n"
)
PINNED_STORE_LINE: Final[str] = "        self.problems: tuple[str, ...] = tuple(problems)\n"
UNBOUND_INIT_CALL: Final[str] = "    RunRecordsRefusal.__init__(json, ['p'])\n"
ROUND4_EDITS: Final[dict[str, tuple[tuple[str, str], ...]]] = {
    name: edits for name, edits, _expected in ROUND4_PLANTS
}
PIN_ROUTES: Final[tuple[tuple[str, tuple[tuple[str, str], ...]], ...]] = (
    ("cr63_wr01_module_list_append", ROUND4_EDITS["module_list_append"]),
    ("cr63_wr02_exempt_self_rebind", ROUND4_EDITS["exempt_self_rebind"]),
    ("rv4_nested_def_closure", ROUND4_EDITS["nested_def_closure_in_writer"]),
    (
        "cr63r2_wr01_import_as_self",
        (
            (
                PINNED_STORE_LINE,
                PINNED_STORE_LINE
                + "        import json as self\n        self.problems = tuple(problems)\n",
            ),
        ),
    ),
    (
        "cr63r2_wr02_posonly_before_self",
        (
            (
                INIT_DEF_LINE,
                "    def __init__(inst, /, self: object, problems: object = ()) -> None:\n",
            ),
        ),
    ),
    (
        "u1_unbound_init_without_super",
        ((INIT_LINE, ""), (TRANSLATE_LINE, UNBOUND_INIT_CALL + TRANSLATE_LINE)),
    ),
    (
        "u2_shadowed_super",
        (
            (
                REFUSAL_CLASS_ANCHOR,
                "def super() -> object:\n    return json\n\n\n" + REFUSAL_CLASS_ANCHOR,
            ),
            (TRANSLATE_LINE, UNBOUND_INIT_CALL + TRANSLATE_LINE),
        ),
    ),
)
PIN_COMMENT_EDITS: Final[tuple[tuple[str, str], ...]] = (
    (REFUSAL_CLASS_ANCHOR, "# RV15 acceptance leg: a comment line\n" + REFUSAL_CLASS_ANCHOR),
    (TRANSLATE_LINE, "    # an indented comment\n\n" + TRANSLATE_LINE),
    (WRITE_LINE, WRITE_LINE[:-1] + "   # trailing comment\n"),
    (CANONICAL_RETURN_LINE, CANONICAL_RETURN_LINE.replace("records, indent", "records,  indent")),
)
RULINGS_RECORD: Final[str] = (
    ".planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/"
    "63-REVIEW-RULINGS.md"
)
RULED_PIN_PREFIX: Final[str] = "**Ruled pin value:** `"


def _builder_ast_sha256() -> str:
    """RV15: sha256 of `ast.dump` of the builder's parsed code, without line or column
    attributes, so a comment or whitespace edit keeps it and any code edit changes it. The text
    comes from `_mod_text()`, looked up on this module at call time."""
    tree = ast.parse(sys.modules[__name__]._mod_text())
    dump = ast.dump(tree, annotate_fields=True, include_attributes=False)
    return hashlib.sha256(dump.encode("utf-8")).hexdigest()


def _rulings_text() -> str:
    """RV16: the ruling record RULINGS_RECORD committed at HEAD of the repository `--git-dir`
    names, replace refs ignored, read via `git cat-file blob`, UTF-8 (RV19, RV20, RV24)."""
    # RV19 (CR63R3-WR-03): the blob at HEAD, read through git plumbing, so a line that is only
    # in the working tree never counts. `cat-file blob` applies no textconv and no line-ending
    # filter, so these are the committed bytes.
    # RV20 (CR63R4-WR-01): `--git-dir` overrides an environment GIT_DIR; `--no-replace-objects`
    # ignores refs/replace. RV24: this is this repository's committed record only while the test's
    # environment and `.git` object store are not controlled by an adversary (RV18/RV22/RV24 class).
    blob = subprocess.run(
        [
            "git",
            f"--git-dir={REPO_ROOT / '.git'}",
            "--no-replace-objects",
            "cat-file",
            "blob",
            f"HEAD:{RULINGS_RECORD}",
        ],
        capture_output=True,
        check=True,
    ).stdout
    return blob.decode("utf-8")


def _ruled_pin_lines(digest: str) -> int:
    """RV16: the number of lines of the ruling record that begin with the ruled-pin prefix and
    `digest` in backticks. A line prefix, not a substring: a digest quoted inside a question
    does not count. The text comes from `_rulings_text()`, looked up at call time."""
    head = RULED_PIN_PREFIX + digest + "`"
    text = sys.modules[__name__]._rulings_text()
    return sum(1 for line in text.split("\n") if line.startswith(head))


def test_the_builder_is_pinned_by_its_parsed_code() -> None:
    """RV15, "Pin the builder (Recommended)" (63-REVIEW-RULINGS.md, section RV15): the
    builder's parsed code is pinned by BUILDER_AST_SHA256. Each of the seven leak routes
    (CR63-WR-01, CR63-WR-02, the RV4 nested-def route, CR63R2-WR-01, CR63R2-WR-02, U1, U2) needs
    an edit to the builder, and any code edit changes the digest, so this one pin closes them
    all. The 63-07 gates stay as committed.

    A re-pin is never an agent's call: any edit fails here until the developer rules a re-pin,
    and the existing builder gates (`_scope_problems`, `_construct_problems`,
    `_capability_problems`, the hygiene, sweep and allowlist checks) are re-run as a review aid
    for that ruling. RV16, "Mitigate via ruling record (Recommended)": the pinned value must
    also begin a `**Ruled pin value:**` line of the committed ruling record, so a re-pin needs
    a new committed ruling carrying the new digest. That raises the bar for a re-pin; it does
    not prove that a human ruled it. The `ast.dump` text can change between Python versions,
    so moving the venv off Python 3.12 can change the digest and needs a re-pin ruling too;
    BUILDER_AST_PYTHON makes that trip explicit.

    Load-bearing in memory: with `_mod_text` patched to the builder text carrying each route,
    every digest differs from the pin and from each other; with it patched to a comment and
    whitespace only variant, the digest is the pin (the acceptance leg); with `_rulings_text`
    patched to drop the ruled-pin line, the record check fails although the digest is still
    quoted in the record; restored, both hold again."""
    version = sys.version_info[:3]
    assert sys.version_info[:2] == BUILDER_AST_PYTHON, ("re-pin ruling needed (RV15)", version)
    assert _builder_ast_sha256() == BUILDER_AST_SHA256, (
        "builder edited: re-pin ruling needed (RV15)",
        _builder_ast_sha256(),
        version,
    )
    assert _ruled_pin_lines(BUILDER_AST_SHA256) == 1, ("no ruled pin line (RV16)", RULINGS_RECORD)
    module = sys.modules[__name__]
    planted = {name: _planted(edits) for name, edits in PIN_ROUTES}
    commented = _planted(PIN_COMMENT_EDITS) + "\n\n# a trailing comment\n"
    head = RULED_PIN_PREFIX + BUILDER_AST_SHA256 + "`"
    unruled = "\n".join(
        line for line in _rulings_text().split("\n") if not line.startswith(head)
    )
    assert len(PIN_ROUTES) == 7
    assert commented != _mod_text()
    digests: dict[str, str] = {}
    with pytest.MonkeyPatch.context() as patch:
        for name, text in planted.items():
            patch.setattr(module, "_mod_text", lambda text=text: text)
            digests[name] = _builder_ast_sha256()
        assert all(digest != BUILDER_AST_SHA256 for digest in digests.values()), digests
        assert len(set(digests.values())) == len(PIN_ROUTES), digests
        patch.setattr(module, "_mod_text", lambda: commented)
        assert _builder_ast_sha256() == BUILDER_AST_SHA256
        patch.setattr(module, "_rulings_text", lambda: unruled)
        assert BUILDER_AST_SHA256 in _rulings_text()
        assert _ruled_pin_lines(BUILDER_AST_SHA256) == 0
    assert _builder_ast_sha256() == BUILDER_AST_SHA256
    assert _ruled_pin_lines(BUILDER_AST_SHA256) == 1


BUILDER_BYTE_SHA256: Final[str] = "bedd48b579c7ff20d7759d5a2a4f7d23e8d3568f3a79274c6cbb8250e48ce9d3"
RULED_BYTE_PREFIX: Final[str] = "**Ruled builder byte sha256:** `"
CODING_SMUGGLE_HEAD: Final[bytes] = b"# coding: raw_unicode_escape\n"
CODING_SMUGGLE_TAIL: Final[bytes] = b"# trailer \\u000aSTAMP = 'SMUGGLED'  # noqa\n"
SMUGGLED_VALUE: Final[str] = "SMUGGLED"


def _mod_bytes() -> bytes:
    """RV17: the builder source file's raw bytes, which the source loader compiles. A cached
    .pyc the interpreter may load instead is RV18's carried route (CR63R3-WR-01)."""
    return MOD_PATH.read_bytes()


def _builder_byte_sha256() -> str:
    """RV17: sha256 of the builder's raw bytes, with no decoding and no normalisation, so any
    edit changes it. The bytes come from `_mod_bytes()`, looked up on this module at call time."""
    return hashlib.sha256(sys.modules[__name__]._mod_bytes()).hexdigest()


def _ruled_byte_lines(digest: str) -> int:
    """RV17: the number of lines of the committed ruling record that begin with the ruled-byte
    prefix and `digest` in backticks. A line prefix, not a substring. The text comes from
    `_rulings_text()`, looked up at call time."""
    head = RULED_BYTE_PREFIX + digest + "`"
    text = sys.modules[__name__]._rulings_text()
    return sum(1 for line in text.split("\n") if line.startswith(head))


def _smuggled_constants(source: str | bytes) -> int:
    """The number of SMUGGLED_VALUE constants in `ast.parse(source)`. Bytes are parsed as the
    interpreter compiles them, honouring a coding declaration; text is parsed as the pin reads
    it, ignoring one."""
    return sum(
        1
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Constant) and node.value == SMUGGLED_VALUE
    )


def test_the_builder_is_pinned_by_its_bytes() -> None:
    """RV17, "Add a byte pin (Recommended)" (63-REVIEW-RULINGS.md, section RV17), for
    CR63R3-CR-01: the builder's raw bytes are pinned by BUILDER_BYTE_SHA256, alongside the
    parsed-code pin of RV15, which stays. The parsed-code pin reads the builder decoded as
    UTF-8, but the interpreter honours a coding declaration: `# coding: raw_unicode_escape` plus
    an escaped line feed inside a comment runs code that the parsed-code pin and every 63-07 gate
    read as a comment. The byte pin leaves no normalisation to exploit.

    The accepted cost under RV17: any edit to the builder, including a comment or whitespace
    only edit, now fails here until the developer rules a re-pin. The pinned value must also
    begin a `**Ruled builder byte sha256:**` line of the committed ruling record (section RV17),
    read from HEAD through git (RV19), so a re-pin needs a new committed ruling carrying the new
    value. That raises the bar for a re-pin; it does not prove that a human ruled it.

    Load-bearing in memory: with the builder patched to the CR63R3-CR-01 smuggle, the
    parsed-code digest is still the pin while the interpreter's parse holds the smuggled value,
    and the byte digest differs; with it patched to a comment and whitespace only variant, the
    parsed-code digest is the pin and the byte digest differs; with `_rulings_text` patched to
    drop the ruled-byte line, the record check fails although the value is still quoted in the
    record; with `subprocess.run` patched to return that text as the committed blob, it fails
    too, so the record is read through git and not from the working tree (RV19); restored, all
    hold again.

    RV20 (CR63R4-WR-01, CR63R4-WR-02): the fake `subprocess.run` records each argv and its
    keywords, and the test asserts that both record reads ran exactly `git --git-dir=<this
    repository's .git> --no-replace-objects cat-file blob HEAD:<record>`, with `capture_output`
    and `check`, so an index read, a working-tree read through a subprocess, or a read open to
    a GIT_DIR or a replace ref fails it. With GIT_DIR set to a path that does not exist, the
    real read still returns the same record; a read that honoured GIT_DIR would raise. RV21
    (CR63R4-IN-01): the restores of `_mod_text` and of GIT_DIR are asserted."""
    module = sys.modules[__name__]
    raw = _mod_bytes()
    assert raw.decode("utf-8") == _mod_text()
    assert _builder_byte_sha256() == BUILDER_BYTE_SHA256, (
        "builder edited: re-pin ruling needed (RV17)",
        _builder_byte_sha256(),
    )
    assert _ruled_byte_lines(BUILDER_BYTE_SHA256) == 1, (
        "no ruled byte line (RV17)",
        RULINGS_RECORD,
    )
    assert sys.version_info[:2] == BUILDER_AST_PYTHON, (
        "re-pin ruling needed (RV15)",
        sys.version,
    )
    smuggled = CODING_SMUGGLE_HEAD + raw + CODING_SMUGGLE_TAIL
    commented = (_planted(PIN_COMMENT_EDITS) + "\n\n# a trailing comment\n").encode("utf-8")
    head = RULED_BYTE_PREFIX + BUILDER_BYTE_SHA256 + "`"
    unruled = "\n".join(
        line for line in _rulings_text().split("\n") if not line.startswith(head)
    )
    assert smuggled.isascii()
    assert _smuggled_constants(smuggled) == 1
    assert _smuggled_constants(smuggled.decode("utf-8")) == 0
    assert commented != raw
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(module, "_mod_bytes", lambda: smuggled)
        patch.setattr(module, "_mod_text", lambda: smuggled.decode("utf-8"))
        assert _builder_ast_sha256() == BUILDER_AST_SHA256
        assert _builder_byte_sha256() != BUILDER_BYTE_SHA256
        patch.setattr(module, "_mod_bytes", lambda: commented)
        patch.setattr(module, "_mod_text", lambda: commented.decode("utf-8"))
        assert _builder_ast_sha256() == BUILDER_AST_SHA256
        assert _builder_byte_sha256() != BUILDER_BYTE_SHA256
        patch.setattr(module, "_rulings_text", lambda: unruled)
        assert BUILDER_BYTE_SHA256 in _rulings_text()
        assert _ruled_byte_lines(BUILDER_BYTE_SHA256) == 0
        assert _ruled_pin_lines(BUILDER_AST_SHA256) == 1
    committed = unruled.encode("utf-8")
    real_run = subprocess.run
    seen: list[tuple[list[str], dict[str, object]]] = []

    def fake_run(args: list[str], **kwargs: object) -> subprocess.CompletedProcess[bytes]:
        seen.append((list(args), kwargs))
        return subprocess.CompletedProcess(args, 0, committed, b"")

    head_read = [
        "git",
        f"--git-dir={REPO_ROOT / '.git'}",
        "--no-replace-objects",
        "cat-file",
        "blob",
        f"HEAD:{RULINGS_RECORD}",
    ]
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(
            subprocess,
            "run",
            fake_run,
        )
        assert _ruled_byte_lines(BUILDER_BYTE_SHA256) == 0
        assert _ruled_pin_lines(BUILDER_AST_SHA256) == 1
    assert subprocess.run is real_run
    assert seen == [(head_read, {"capture_output": True, "check": True})] * 2, seen
    text = _rulings_text()
    git_dir = os.environ.get("GIT_DIR")
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("GIT_DIR", str(REPO_ROOT / "no-such-git-dir"))
        assert _rulings_text() == text
        assert _ruled_byte_lines(BUILDER_BYTE_SHA256) == 1
    assert os.environ.get("GIT_DIR") == git_dir
    assert _mod_bytes() == raw
    assert _mod_text() == raw.decode("utf-8")
    assert _builder_byte_sha256() == BUILDER_BYTE_SHA256
    assert _ruled_byte_lines(BUILDER_BYTE_SHA256) == 1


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
