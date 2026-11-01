"""D45-03, T-45-26: stage 2 is the one src path from a retained directory to the demo3 build.

What this proves, by AST over the shipped source.
* Every function of the entry that calls `fixture_run.build_document` is one of
  `_acquire_document`, `_rebuild_document` or `replay`, and each of those passes `**` of
  `globals()["_stage_two_arguments"](...)` to it, so a retained directory is verified and swapped
  for the materialised one before any build.
* `run_service_retained.py` calls no `build_document`, and no other `src/hayes_verify/*.py` module
  imports `run_service_retained`.
* The checker `retained_path_problems` fires, by function name, on a planted module whose `_sneak`
  builds without `_stage_two_arguments` (`test_the_retained_path_gate_fires_on_a_planted_caller`),
  and a checker collapsed to `lambda _tree: []` on a second `pytest.MonkeyPatch()` reads that
  plant as clean (`test_the_retained_path_gate_is_load_bearing`, S10); it is restored in `finally`.
  No tracked file is edited to disarm anything.

What this does not prove. Plan 45-05 adds the LIVE-04 gates to this file. It does not prove what
the verified set contains (`test_run_service_retained*.py`).

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_retained_gates.py
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

import pytest

import hayes_verify.run_service_entry as entry

SOURCE_DIRECTORY: Final[Path] = Path(entry.__file__).resolve().parent
RETAINED_MODULE: Final[str] = "run_service_retained"
ALLOWED_CALLERS: Final[frozenset[str]] = frozenset(
    {"_acquire_document", "_rebuild_document", "replay"}
)
STAGE_TWO: Final[str] = "_stage_two_arguments"


def _is_build_call(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "build_document"
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "fixture_run"
    )


def _through_stage_two(call: ast.Call) -> bool:
    """True when the call passes `**globals()["_stage_two_arguments"](...)`."""
    for keyword in call.keywords:
        value = keyword.value
        if keyword.arg is not None or not isinstance(value, ast.Call):
            continue
        target = value.func
        if (
            isinstance(target, ast.Subscript)
            and isinstance(target.value, ast.Call)
            and isinstance(target.value.func, ast.Name)
            and target.value.func.id == "globals"
            and isinstance(target.slice, ast.Constant)
            and target.slice.value == STAGE_TWO
        ):
            return True
    return False


def retained_path_problems(tree: ast.Module) -> list[str]:
    """One line per top-level function that builds the demo3 document off the retained path."""
    problems: list[str] = []
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        for inner in ast.walk(node):
            if not _is_build_call(inner):
                continue
            if node.name not in ALLOWED_CALLERS:
                problems.append(f"{node.name}: builds the demo3 document, not an allowed caller")
            elif not _through_stage_two(inner):
                problems.append(f"{node.name}: builds without {STAGE_TWO}")
    return problems


def _problems_of(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return globals()["retained_path_problems"](tree)


def _callers_of_the_build(tree: ast.Module) -> set[str]:
    return {
        node.name
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and any(_is_build_call(i) for i in ast.walk(node))
    }


def _imports_retained(tree: ast.Module) -> bool:
    for node in ast.walk(tree):
        if isinstance(node, ast.Import | ast.ImportFrom):
            named = [alias.name for alias in node.names]
            if isinstance(node, ast.ImportFrom):
                named.append(node.module or "")
            if any(RETAINED_MODULE in name for name in named):
                return True
    return False


def _planted(tmp_path: Path) -> Path:
    # Fragments, so this file's own text carries no build call for another sweep to read.
    call = "fixture_run." + "build_document" + "(fixture_directory=directory)"
    path = tmp_path / "planted_module.py"
    path.write_text("def _sneak(directory):\n    return " + call + "\n", encoding="utf-8")
    return path


def test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path() -> None:
    entry_tree = ast.parse(Path(entry.__file__).read_text(encoding="utf-8"))
    assert globals()["retained_path_problems"](entry_tree) == []
    assert _callers_of_the_build(entry_tree) == ALLOWED_CALLERS

    retained_tree = ast.parse((SOURCE_DIRECTORY / (RETAINED_MODULE + ".py")).read_text("utf-8"))
    assert _callers_of_the_build(retained_tree) == set()
    assert not any(
        isinstance(node, ast.Call)
        and (
            (isinstance(node.func, ast.Attribute) and node.func.attr == "build_document")
            or (isinstance(node.func, ast.Name) and node.func.id == "build_document")
        )
        for node in ast.walk(retained_tree)
    )

    importers = sorted(
        path.name
        for path in SOURCE_DIRECTORY.glob("*.py")
        if path.name not in (RETAINED_MODULE + ".py", Path(entry.__file__).name)
        and _imports_retained(ast.parse(path.read_text(encoding="utf-8")))
    )
    assert importers == []


def test_the_retained_path_gate_fires_on_a_planted_caller(tmp_path: Path) -> None:
    found = _problems_of(_planted(tmp_path))
    assert len(found) == 1, found
    assert found[0].startswith("_sneak:"), found


def test_the_retained_path_gate_is_load_bearing(tmp_path: Path) -> None:
    planted = _planted(tmp_path)
    assert _problems_of(planted) != []
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setitem(globals(), "retained_path_problems", lambda _tree: [])
        disarmed = _problems_of(planted)
    finally:
        disarm.undo()
    assert disarmed == []
    assert _problems_of(planted) != []
