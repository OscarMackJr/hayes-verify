"""EVAL-03 / D36-12 / D36-13: the tests-only applicability seam is unreachable from the live path.

* `seam_reach_problems` walks the transitive first-party import closure of every
  `src/hayes_verify/demo3_*` module with the launcher's own `import_closure` and reports any
  top-level package that is a tests-only name and any dynamic-import call site. It is the single
  entry used by the real sweep and by every planted control.
* The planted transitive control reaches `subprocess` only through the REAL first-party module
  `hayes_verify.demo1a_git_reader`, because `import_closure` follows only first-party modules that
  `importlib.util.find_spec` can resolve. The forbidden set is widened for that one plant.
* The name sweep splits by position (developer ruling R36-E5): the four seam-module names are
  forbidden in every position across all of src; the word `tests` is forbidden in import positions
  across all of src and in every position inside the `demo3_*` modules.
* Planted text is built from fragments so this file never spells an import statement of a
  tests-only module contiguously.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_seam_isolation.py
"""

from __future__ import annotations

import ast
from collections.abc import Iterator
from pathlib import Path
from typing import Final

import demo3_fixture_content as fx
import pytest
import test_aa4_launcher_purity
from test_aa4_launcher_purity import import_closure

import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators

REPO_ROOT: Final[Path] = Path(__file__).resolve().parent.parent
SRC: Final[Path] = REPO_ROOT / "src" / "hayes_verify"
TESTS_DIR: Final[Path] = REPO_ROOT / "tests"

TEST_ONLY_TOPS: Final[frozenset[str]] = frozenset(
    {
        "demo3_applicability_seam",
        "demo3_synthetic_criteria",
        "demo3_fixture_content",
        "demo3_degraded_matrix",
        "tests",
    }
)
FORBIDDEN_DYNAMIC: Final[frozenset[str]] = frozenset(
    {"import_module", "__import__", "eval", "exec"}
)
TRANSITIVE_WIDENING: Final[frozenset[str]] = frozenset({"subprocess"})
MARKER: Final[str] = "TEST_ONLY_" + "SEAM"
EVALUATORS_NAME: Final[str] = "demo3_control_evaluators.py"
TESTS_WORD: Final[str] = "tests"


def seam_reach_problems(
    sources: list[tuple[Path, str]], forbidden: frozenset[str] | None = None
) -> list[str]:
    """Problems for every (path, module name): forbidden tops and forbidden dynamic call sites.

    The default set is read at call time, so a rebind of `TEST_ONLY_TOPS` is observed."""
    banned = TEST_ONLY_TOPS if forbidden is None else forbidden
    problems: list[str] = []
    for path, module_name in sources:
        tops, dynamic = import_closure(path, module_name)
        hit = sorted(tops & banned)
        if hit:
            problems.append(f"{module_name}: reaches {hit}")
        for site_module, call in dynamic:
            if call in FORBIDDEN_DYNAMIC:
                problems.append(f"{module_name}: dynamic call {call} in {site_module}")
    return problems


def demo3_modules() -> list[tuple[Path, str]]:
    return [(path, f"hayes_verify.{path.stem}") for path in sorted(SRC.glob("demo3_*.py"))]


def _plant(tmp_path: Path, text: str, name: str) -> list[tuple[Path, str]]:
    path = tmp_path / f"{name}.py"
    path.write_bytes(text.encode("utf-8"))
    return [(path, f"planted.{name}")]


IMP = "im" + "port "
PLANTS: Final[dict[str, str]] = {
    "direct": IMP + "demo3_applicability_seam\n",
    "aliased": "from demo3_synthetic_criteria " + IMP + "SENTINEL_PREFIX as prefix\n",
    "function_local": "def f():\n    " + IMP + "demo3_fixture_content\n",
    "from_tests": "from tests " + IMP + "demo3_degraded_matrix\n",
    "dynamic": 'x = __im' + 'port__("demo3_applicability_seam")\n',
    "transitive": "from hayes_verify " + IMP + "demo1a_git_reader\n",
}
EXPECTED_HIT: Final[dict[str, str]] = {
    "direct": "demo3_applicability_seam",
    "aliased": "demo3_synthetic_criteria",
    "function_local": "demo3_fixture_content",
    "from_tests": "'tests'",
    "dynamic": "__import__",
    "transitive": "subprocess",
}


def test_no_demo3_module_closure_reaches_the_seam() -> None:
    swept = demo3_modules()
    assert len(swept) >= 4
    assert seam_reach_problems(swept) == []


@pytest.mark.parametrize("name", sorted(PLANTS))
def test_the_seam_walk_fires_on_planted_imports(tmp_path: Path, name: str) -> None:
    forbidden = TEST_ONLY_TOPS | TRANSITIVE_WIDENING if name == "transitive" else None
    planted = _plant(tmp_path, PLANTS[name], name)
    if name == "transitive":
        own_tops = {PLANTS[name].split()[1]}
        assert not own_tops & (TEST_ONLY_TOPS | TRANSITIVE_WIDENING), own_tops
    problems = seam_reach_problems(planted, forbidden)
    assert problems, name
    assert EXPECTED_HIT[name] in problems[0], (name, problems)


def test_the_sweep_uses_the_launcher_analyser() -> None:
    assert import_closure is test_aa4_launcher_purity.import_closure


def test_the_seam_walk_is_not_vacuous() -> None:
    stems = {path.stem for path, _ in demo3_modules()}
    assert {
        "demo3_comparison_kinds",
        "demo3_control_collectors",
        "demo3_control_evaluators",
        "demo3_support_derivation",
    } <= stems, sorted(stems)
    tops, _dynamic = import_closure(SRC / EVALUATORS_NAME, "hayes_verify.demo3_control_evaluators")
    assert {"hayes_verify", "typing"} <= tops, sorted(tops)


SEAM_MODULE_NAMES: Final[frozenset[str]] = TEST_ONLY_TOPS - {TESTS_WORD}


def _import_spellings(node: ast.Import | ast.ImportFrom) -> list[str]:
    names: list[str] = []
    if isinstance(node, ast.ImportFrom):
        names.extend((node.module or "").split("."))
    for alias in node.names:
        names.extend(alias.name.split("."))
        if alias.asname:
            names.append(alias.asname)
    return names


def _spellings(tree: ast.AST) -> Iterator[tuple[int, str, bool]]:
    """(line, spelled name, in an import position) for every position the sweep reads."""
    for node in ast.walk(tree):
        line = getattr(node, "lineno", 0)
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            yield line, node.value, False
        elif isinstance(node, ast.Name):
            yield line, node.id, False
        elif isinstance(node, ast.Attribute):
            yield line, node.attr, False
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for spelled in _import_spellings(node):
                yield line, spelled, True
        elif isinstance(node, ast.Call):
            func = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
            first = node.args[0] if node.args else None
            if (
                func in {"import_module", "__import__"}
                and isinstance(first, ast.Constant)
                and isinstance(first.value, str)
            ):
                for spelled in first.value.split("."):
                    yield line, spelled, True


def name_spelling_problems(paths: list[Path]) -> list[str]:
    """R36-E5: seam-module names everywhere; `tests` in import positions, and everywhere in a
    `demo3_*` module."""
    problems: list[str] = []
    for path in paths:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        is_demo3 = path.name.startswith("demo3_")
        for line, spelled, in_import in _spellings(tree):
            if spelled in SEAM_MODULE_NAMES or (
                spelled == TESTS_WORD and (in_import or is_demo3)
            ):
                problems.append(f"{path.name}:{line}: spells {spelled}")
    return problems


def _write(tmp_path: Path, name: str, text: str) -> Path:
    path = tmp_path / name
    path.write_bytes(text.encode("utf-8"))
    return path


def test_no_src_file_spells_a_test_only_module_name(tmp_path: Path) -> None:
    swept = sorted(SRC.rglob("*.py"))
    assert len(swept) > 50
    assert name_spelling_problems(swept) == []

    # R36-E5 case 1: a non-demo3 source importing the tests package fires.
    imported = _write(tmp_path, "planted_import.py", IMP + "tests\n")
    assert name_spelling_problems([imported]), "import of the tests package"
    # Case 2, the ruled boundary: a non-demo3 source holding only a path-segment constant does not.
    segment = _write(tmp_path, "planted_segment.py", 'ROOT = base / "tests" / "fixtures"\n')
    assert name_spelling_problems([segment]) == []
    # Case 3: a demo3-named source holding the word as a constant fires.
    inside = _write(tmp_path, "demo3_planted.py", 'ROOT = base / "tests"\n')
    assert name_spelling_problems([inside]), "tests inside a demo3 module"
    # Case 4: a non-demo3 source holding a seam-module name as a string constant fires.
    named = _write(tmp_path, "planted_name.py", 'NAME = "demo3_' + 'applicability_seam"\n')
    assert name_spelling_problems([named]), "seam name as a string"

    # The other import forms the ruling lists, and the dynamic first argument.
    forms = {
        "dotted": IMP + "tests.helpers\n",
        "from_tests": "from tests " + IMP + "helpers\n",
        "from_dotted": "from tests.helpers " + IMP + "x\n",
        "alias": IMP + "os as tests\n",
        "dynamic": 'm = __im' + 'port__("tests.helpers")\n',
    }
    for label, text in forms.items():
        assert name_spelling_problems([_write(tmp_path, f"p_{label}.py", text)]), label


def test_the_seam_lives_under_tests_only() -> None:
    assert not (SRC / "demo3_applicability_seam.py").exists()
    seam_file = TESTS_DIR / "demo3_applicability_seam.py"
    assert seam_file.is_file()
    assert "fixtures" not in seam_file.relative_to(TESTS_DIR).parts
    assert seam_file.parent == TESTS_DIR


def marker_problems(paths: list[Path]) -> list[str]:
    """The marker literal may appear in src only as the value of the evaluators' own constant."""
    problems: list[str] = []
    for path in paths:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        allowed: set[int] = set()
        for node in ast.walk(tree):
            target = None
            if isinstance(node, ast.AnnAssign):
                target = node.target
            elif isinstance(node, ast.Assign) and len(node.targets) == 1:
                target = node.targets[0]
            if (
                path.name == EVALUATORS_NAME
                and isinstance(target, ast.Name)
                and target.id == MARKER
                and isinstance(node.value, ast.Constant)
            ):
                allowed.add(id(node.value))
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and node.value == MARKER and id(node) not in allowed:
                problems.append(f"{path.name}:{node.lineno}: stamps the marker")
        if path.name == EVALUATORS_NAME and len(allowed) != 1:
            problems.append(f"{path.name}: {len(allowed)} constant definitions")
    return problems


def test_no_src_module_stamps_the_seam_marker(tmp_path: Path) -> None:
    swept = sorted(SRC.rglob("*.py"))
    assert (SRC / EVALUATORS_NAME) in swept
    assert marker_problems(swept) == []

    real = (SRC / EVALUATORS_NAME).read_text(encoding="utf-8")
    clean_copy = _write(tmp_path, EVALUATORS_NAME, real)
    assert marker_problems([clean_copy]) == []
    second = '\nSECOND_STAMP = "' + MARKER + '"\n'
    other = tmp_path / "second"
    other.mkdir()
    doubled = _write(other, EVALUATORS_NAME, real + second)
    assert marker_problems([doubled]), "a second occurrence in the evaluators"
    stray = _write(tmp_path, "planted_stamp.py", second)
    assert marker_problems([stray]), "the marker in another module"


def test_every_seam_supplied_result_is_stamped() -> None:
    case = fx.clean_case()
    bundles = collectors.collect_every_control(case["acquisition_output"], case["observed_content"])
    results = evaluators.evaluate_every_control(bundles, case["applicability"], case["criteria"])
    assert len(results) == 21
    assert evaluators.TEST_ONLY_SEAM == MARKER
    for wrapper in results:
        assert wrapper["applicability_source"] == MARKER, wrapper["control_id"]
