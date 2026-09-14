"""Node-ID survival of the `v2.1` test baseline against the live tree (Phase 19 plan 19-08,
D19-39, TEST-03): a deleted or renamed test in the committed baseline list is observed, not
absorbed. `survival_failures` uses `ast` only -- no subprocess, no import of the test modules
themselves -- so a syntactically-present function is confirmed present without executing any test
code or collecting via pytest a second time.

Reproduction:
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo0_suite_baseline_survival.py --basetemp=.pytest-temp-19
"""

from __future__ import annotations

import ast
import re
import shutil
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

BASELINE_NODE_IDS_PATH: Path = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "19-outputs-tooling-guarantees-the-terminal-gate"
    / "19-V2_1-NODE-IDS.txt"
)

_CLOSE_MEASUREMENTS_PATH: Path = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "19-outputs-tooling-guarantees-the-terminal-gate"
    / "19-CLOSE-MEASUREMENTS.md"
)

_COLLECTED_COUNT_PATTERN = re.compile(
    r"\*\*v2\.1 collected count against the 1305 baseline\.\*\* `(\d+) tests collected in"
)


def parse_node_id(node_id: str) -> tuple[str, str | None, str]:
    """Splits a pytest node ID into `(file, class_or_None, function)`, dropping any trailing
    `[...]` parametrize suffix from the function segment. Resolves `file::function`,
    `file::function[param]` and `file::Class::method` (with or without `[param]`) forms. Raises
    `ValueError` on a node ID with no `::` separator or with more than two segments after the
    file part -- neither of which any real pytest node ID produces."""
    if "::" not in node_id:
        raise ValueError(f"not a node id (no '::'): {node_id!r}")
    parts = node_id.split("::")
    file_part = parts[0]
    rest = parts[1:]
    if len(rest) == 1:
        class_name: str | None = None
        function_name = rest[0]
    elif len(rest) == 2:
        class_name, function_name = rest
    else:
        raise ValueError(f"unsupported node id shape (too many '::' segments): {node_id!r}")
    bracket_index = function_name.find("[")
    if bracket_index != -1 and function_name.endswith("]"):
        function_name = function_name[:bracket_index]
    return (file_part, class_name, function_name)


def _defines_function(container: ast.AST, function_name: str) -> bool:
    """`True` if `container` (a module or a class body) directly defines a `def` or `async def`
    named `function_name` among its immediate children -- never recursing into nested scopes,
    which is what "module-level and class-level" means here."""
    for node in ast.iter_child_nodes(container):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == function_name:
            return True
    return False


def _node_survives(tree: ast.Module, class_name: str | None, function_name: str) -> bool:
    if class_name is None:
        return _defines_function(tree, function_name)
    for node in ast.iter_child_nodes(tree):
        if (
            isinstance(node, ast.ClassDef)
            and node.name == class_name
            and _defines_function(node, function_name)
        ):
            return True
    return False


def survival_failures(node_ids, *, repository_root: Path) -> list[str]:
    """For each node ID in `node_ids`, resolves its file relative to `repository_root` and
    confirms, by `ast` parse alone (no subprocess, no import), that the module-level or
    class-level function it names still exists. Returns one formatted string per failing node
    ID -- `[]` means every node survives. A missing file, an unparseable file, or an absent
    function are each their own failure, so a deleted file and a deleted function inside a
    present file are both caught. Files are parsed at most once per call regardless of how many
    node IDs share them."""
    failures: list[str] = []
    parsed_cache: dict[str, ast.Module | None] = {}
    for node_id in node_ids:
        try:
            file_part, class_name, function_name = parse_node_id(node_id)
        except ValueError as exc:
            failures.append(f"{node_id}: UNPARSEABLE_NODE_ID: {exc}")
            continue
        if file_part not in parsed_cache:
            candidate = Path(repository_root) / file_part
            if not candidate.is_file():
                parsed_cache[file_part] = None
            else:
                try:
                    source = candidate.read_text(encoding="utf-8")
                    parsed_cache[file_part] = ast.parse(source, filename=str(candidate))
                except (OSError, SyntaxError):
                    parsed_cache[file_part] = None
        tree = parsed_cache[file_part]
        if tree is None:
            candidate = Path(repository_root) / file_part
            if not candidate.is_file():
                failures.append(f"{node_id}: FILE_NOT_FOUND: {file_part}")
            else:
                failures.append(f"{node_id}: FILE_UNPARSEABLE: {file_part}")
            continue
        if not _node_survives(tree, class_name, function_name):
            label = f"{class_name}::{function_name}" if class_name else function_name
            failures.append(f"{node_id}: FUNCTION_NOT_FOUND: {label}")
    return failures


def _read_baseline_node_ids() -> list[str]:
    text = BASELINE_NODE_IDS_PATH.read_text(encoding="utf-8")
    return [line for line in text.splitlines() if line.strip()]


def test_every_v2_1_test_node_still_exists_in_the_live_tree() -> None:
    """Observed GREEN against the committed baseline and the live tree (1318 node IDs, `[]`
    failures) before this test was trusted -- see `19-CLOSE-MEASUREMENTS.md` § C."""
    node_ids = _read_baseline_node_ids()
    failures = survival_failures(node_ids, repository_root=REPO_ROOT)
    assert failures == [], f"v2.1 node(s) no longer survive in the live tree: {failures}"


def test_the_survival_check_reports_a_deleted_or_renamed_test() -> None:
    """The RED leg, in its own function per this task's instruction. Three synthetic cases, each
    run uncaught (directly, not wrapped in this test) before being trusted -- see
    `19-CLOSE-MEASUREMENTS.md` § C for that verbatim RED observation. Re-run here as the
    permanent regression control."""
    non_existent_function_id = "tests/test_demo0_summary.py::test_this_function_does_not_exist"
    non_existent_file_id = "tests/test_file_that_does_not_exist.py::test_x"
    two_case_failures = survival_failures(
        [non_existent_function_id, non_existent_file_id], repository_root=REPO_ROOT
    )
    assert len(two_case_failures) == 2, (
        f"expected both synthetic cases to fail survival, got: {two_case_failures}"
    )
    assert any(non_existent_function_id in failure for failure in two_case_failures)
    assert any(non_existent_file_id in failure for failure in two_case_failures)

    tmp_root = Path(tempfile.mkdtemp())
    try:
        (tmp_root / "tests").mkdir()
        source_path = REPO_ROOT / "tests" / "test_demo0_summary.py"
        target_function = (
            "def test_the_summary_module_does_not_perturb_phase_fifteen_component_discovery"
        )
        source_text = source_path.read_text(encoding="utf-8")
        assert target_function in source_text, (
            "fixture assumption broken: the real function this RED case renames is no longer "
            "present in tests/test_demo0_summary.py -- update the fixture, do not delete the case"
        )
        renamed_text = source_text.replace(target_function, target_function + "_renamed", 1)
        (tmp_root / "tests" / "test_demo0_summary.py").write_text(renamed_text, encoding="utf-8")

        renamed_node_id = (
            "tests/test_demo0_summary.py::"
            "test_the_summary_module_does_not_perturb_phase_fifteen_component_discovery"
        )
        renamed_case_failures = survival_failures([renamed_node_id], repository_root=tmp_root)
        assert len(renamed_case_failures) == 1, (
            f"expected the renamed-function case to fail survival, got: {renamed_case_failures}"
        )
        assert renamed_node_id in renamed_case_failures[0]
    finally:
        shutil.rmtree(tmp_root, ignore_errors=True)


def test_the_baseline_list_matches_the_recorded_v2_1_collection() -> None:
    """The committed baseline's line count must equal the v2.1 collected count § C records --
    parsed from `19-CLOSE-MEASUREMENTS.md` itself, never retyped as a literal here."""
    close_measurements_text = _CLOSE_MEASUREMENTS_PATH.read_text(encoding="utf-8")
    match = _COLLECTED_COUNT_PATTERN.search(close_measurements_text)
    assert match is not None, (
        "19-CLOSE-MEASUREMENTS.md does not carry the expected "
        "'v2.1 collected count against the 1305 baseline' sentence with an inline "
        "'`N tests collected in`' figure"
    )
    recorded_count = int(match.group(1))
    baseline_line_count = len(_read_baseline_node_ids())
    assert baseline_line_count == recorded_count, (
        f"19-V2_1-NODE-IDS.txt has {baseline_line_count} lines, but "
        f"19-CLOSE-MEASUREMENTS.md § C records {recorded_count} v2.1 collected tests"
    )
