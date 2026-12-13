"""The fail-closed exit codes of the Phase 78 one-render driver (CLDRV-01, Phase 82 plan 82-01).

The six CLDRV-01 tests close CR78-WR-01..04, CR78-IN-01 and CR78-IN-03 under D82-01..04 and
R82-P4: the driver checks everything before its one write (D82-01), counts an unexpected exception
as a hit printed by step and class name only (D82-02, R82-P4), counts absent figures as a hit
(D82-02), refuses an output directory inside an input root (D82-03), takes injectable roots
(D82-04), and reports a module with no file as shadowed (CR78-IN-03).

Every leg runs over `tmp_path` fixture stores built by the in-repo fixture run service and never
reads the real store: each `main` call passes the fixture roots, and two guards (T-82-07) prove by
AST over this file that no `main` call falls back to the driver's default roots and that no
module-constant root of the driver is read here.

The driver lives under scripts/, which tests cannot import, so it is loaded once with `runpy`;
loading it never renders, because its own `__name__` is not `__main__` there.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo5_real_render_driver.py
"""

from __future__ import annotations

import ast
import hashlib
import json
import runpy
import shutil
from pathlib import Path
from typing import Final, NamedTuple

import demo5_report_support as support
import demo5_run_fixtures as runs
import pytest
import test_demo5_report

from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_report as report
from hayes_verify import run_service_store as store

DRIVER_PATH: Final[Path] = Path(__file__).resolve().parents[1] / "scripts" / "demo5_real_render.py"
DRIVER: Final = runpy.run_path(str(DRIVER_PATH))
ROOT_CONSTANTS: Final = (
    "STORE_ROOT",
    "RETAINED_PARENT",
    "RETAINED_CHILD_NAME",
    "OUTPUT_DIR",
    "REPO_ROOT",
)
ROOT_KEYWORDS: Final = ("store_root", "retained_parent", "repository_root")
DEFAULTS_ATTRIBUTES: Final = frozenset({"__kwdefaults__", "__defaults__", "__globals__"})
SHADOWED: Final[str] = "hayes_verify is not the repository's src"
NOT_DRIVE_LETTER: Final[str] = "output directory is not a plain drive-letter path"


class DriverCase(NamedTuple):
    """One retained fixture run laid out as the driver's three roots, plus its render."""

    store_root: Path
    repository_root: Path
    retained_parent: Path
    retained_child_name: str
    run_id: str
    inputs: dict
    figures: dict
    text: str


def _driver_function(name: str):
    function = DRIVER.get(name)
    assert callable(function), f"driver.{name} is missing"
    return function


def _keyword_names(function) -> tuple[str, ...]:
    code = function.__code__
    return code.co_varnames[code.co_argcount : code.co_argcount + code.co_kwonlyargcount]


def _case_keywords(case: DriverCase) -> dict:
    return {
        "repository_root": case.repository_root,
        "store_root": case.store_root,
        "retained_parent": case.retained_parent,
        "retained_child_name": case.retained_child_name,
        "run_id": case.run_id,
        "figures": case.figures,
    }


def _run_main(output_dir: Path, case: DriverCase, **keywords) -> int:
    case_keywords = _case_keywords(case)
    accepted = set(_keyword_names(DRIVER["main"]))
    assert set(keywords) | set(case_keywords) <= accepted, sorted(accepted)
    return DRIVER["main"](["--output-dir", str(output_dir)], **{**case_keywords, **keywords})


def _outcome(call, *arguments, **keywords):
    try:
        return call(*arguments, **keywords)
    except Exception as error:  # noqa: BLE001 -- the class name is the outcome under test
        return type(error).__name__


def _error_lines(text: str) -> list[str]:
    return [line for line in text.splitlines() if line.startswith("error ")]


def _files(directory: Path) -> list[str]:
    """The names directly under `directory`, or none when it does not exist."""
    if not directory.exists():
        return []
    return sorted(path.name for path in directory.iterdir())


def _tree(root: Path) -> dict[str, bytes]:
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in root.rglob("*")
        if path.is_file()
    }


def _driver_case(base: Path) -> DriverCase:
    base = Path(base)
    records = runs.retained_run(base)
    store_root = min((base / "retained").glob("case*/store"))
    repository_root = store_root.parent / "repo"
    manifest = repository_root / "tests" / "demo3_run_fixtures" / "clean" / "manifest.json"
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_bytes(runs.CLEAN_MANIFEST_PATH.read_bytes())
    scratch = base / "record"
    scratch.mkdir()
    record = runs.write_matching_record(records, scratch, support.TEST_AUTHORIZATION)
    planning = repository_root / ".planning"
    planning.mkdir(parents=True, exist_ok=True)
    (planning / store.V67_CONSUMPTION_RECORD_NAME).write_bytes(record)
    retained_parent = base / "retained"
    run_id = json.loads(records.manifest)["run_id"]
    inputs = DRIVER["build_inputs"](
        store_root=store_root,
        retained_child=retained_parent / "set",
        repository_root=repository_root,
        run_id=run_id,
    )
    figures = DRIVER["derived_figures"](
        read_model.build_results(**inputs), DRIVER["reverified_rows"](inputs)
    )
    return DriverCase(
        store_root=store_root,
        repository_root=repository_root,
        retained_parent=retained_parent,
        retained_child_name="set",
        run_id=run_id,
        inputs=inputs,
        figures=figures,
        text=report.render_report(**inputs),
    )


@pytest.fixture(scope="module")
def driver_case(tmp_path_factory: pytest.TempPathFactory) -> DriverCase:
    return _driver_case(tmp_path_factory.mktemp("driver_case"))


def _roots(case: DriverCase) -> list[Path]:
    return [case.store_root, case.retained_parent, case.repository_root]


def _store_writer(case: DriverCase):
    calls: list[int] = []

    def render_fn(**inputs: object) -> str:
        calls.append(1)
        if len(calls) == 1:
            (case.store_root / "planted-during-render.bin").write_bytes(b"planted")
        return report.render_report(**inputs)

    return render_fn, calls


def test_the_output_dir_may_not_overlap_an_input_root(driver_case, tmp_path, capsys) -> None:
    overlap = _driver_function("output_overlap_problems")
    case = driver_case
    roots = _roots(case)
    for position, root in enumerate(roots):
        assert overlap(root, roots) != [], position
        assert overlap(root / "inside" / "deeper", roots) != [], position
        problems = overlap(root, [root])
        assert len(problems) == 1, position
        assert str(root) not in problems[0] and root.name not in problems[0], position
    upper = Path(str(case.store_root).upper() + "/x")
    assert overlap(upper, [case.store_root]) != []
    assert overlap(Path(str(case.store_root) + "x"), [case.store_root]) == []
    assert overlap(tmp_path / "out", roots) == []
    before = _tree(case.retained_parent)
    for position, root in enumerate(roots):
        output_dir = root / "out-not-yet"
        assert _run_main(output_dir, case) == 5, position
        printed = capsys.readouterr().out.splitlines()
        assert "refusal: OUTPUT_DIR_OVERLAPS_INPUT" in printed, position
        assert [line for line in printed if line.startswith("listing ")] == [], position
        assert not output_dir.exists(), position
    assert _tree(case.retained_parent) == before
    spellings: list[tuple[int, Path, str, str]] = []
    for position, root in enumerate(roots):
        target = root / "out-not-yet"
        assert len(target.drive) == 2, position
        plain = str(target)
        spellings.append((position, root, "verbatim", "\\\\?\\" + plain))
        spellings.append((position, root, "device", "\\\\.\\" + plain))
        unc = "\\\\localhost\\" + plain[0] + "$" + plain[2:]
        spellings.append((position, root, "unc", unc))
    missed = [
        (position, kind)
        for position, _root, kind, spelling in spellings
        if overlap(Path(spelling), roots) == []
    ]
    assert missed == []
    for position, root, kind, spelling in spellings:
        problems = overlap(Path(spelling), roots)
        assert NOT_DRIVE_LETTER in problems, (position, kind)
        for problem in problems:
            assert str(root) not in problem and root.name not in problem, (position, kind)
    assert Path.cwd().drive == case.store_root.drive
    rooted = Path(str(case.store_root / "out-not-yet")[2:])
    assert NOT_DRIVE_LETTER not in overlap(rooted, [case.store_root])
    assert overlap(rooted, [case.store_root]) == ["output directory overlaps input root 0"]
    original = Path.resolve

    def prefixed_resolve(self, strict=False):
        return Path("\\\\?\\" + str(original(self, strict=strict)))

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(Path, "resolve", prefixed_resolve)
        assert NOT_DRIVE_LETTER in overlap(tmp_path / "plain-out", [case.store_root])
    assert Path.resolve is original
    assert NOT_DRIVE_LETTER not in overlap(tmp_path / "plain-out", [case.store_root])
    junctions = tmp_path / "junctions"
    junctions.mkdir()
    link = junctions / "to-store"
    import _winapi

    try:
        _winapi.CreateJunction(str(case.store_root), str(link))
    except Exception as error:  # noqa: BLE001 -- reported through pytest.fail by class name
        pytest.fail("could not create a junction: " + type(error).__name__)
    try:
        inside_link = link / "out-not-yet"
        assert overlap(inside_link, [case.store_root]) == ["output directory overlaps input root 0"]
        assert overlap(inside_link, roots) != []
    finally:
        link.rmdir()
    assert not link.exists()
    assert list(junctions.iterdir()) == []


def test_a_prefixed_output_dir_inside_an_input_root_is_refused(tmp_path, capsys) -> None:
    own = _driver_case(tmp_path / "case")
    before = _tree(own.retained_parent)
    plain = own.store_root / "out-not-yet"
    output_dir = Path("\\\\?\\" + str(plain))
    assert _run_main(output_dir, own) == 5
    printed = capsys.readouterr().out.splitlines()
    assert "refusal: OUTPUT_DIR_OVERLAPS_INPUT" in printed
    assert [line for line in printed if line.startswith("listing ")] == []
    assert not plain.exists()
    assert _tree(own.retained_parent) == before


def test_a_failed_input_check_leaves_no_render(tmp_path, capsys) -> None:
    tree = ast.parse(DRIVER_PATH.read_text(encoding="utf-8"))
    main = next(
        node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "main"
    )
    deliver_lines: list[int] = []
    earlier_lines: list[int] = []
    for node in ast.walk(main):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "deliver":
                deliver_lines.append(node.lineno)
            if node.func.id == "listing":
                earlier_lines.append(node.lineno)
        if (
            isinstance(node, ast.Return)
            and isinstance(node.value, ast.Constant)
            and node.value.value in (2, 3, 4)
        ):
            earlier_lines.append(node.lineno)
    assert len(deliver_lines) == 1 and len(earlier_lines) >= 5
    assert deliver_lines[0] > max(earlier_lines), (deliver_lines, earlier_lines)
    case = _driver_case(tmp_path / "case")
    render_fn, calls = _store_writer(case)
    output_dir = tmp_path / "out"
    assert _run_main(output_dir, case, render_fn=render_fn) == 4
    assert calls == [1, 1]
    assert _files(output_dir) == []
    capsys.readouterr()


def test_an_unexpected_exception_is_a_hit_not_a_traceback(
    driver_case, tmp_path, capsys, monkeypatch
) -> None:
    secret = str(tmp_path) + " value-7319"

    class PlantedError(Exception):
        pass

    def raiser(*arguments, **keywords):
        raise PlantedError(secret)

    assert _outcome(DRIVER["_guarded"], raiser) == 1
    case = driver_case
    assert case.inputs["package"] is not None
    assert json.loads(case.inputs["terminal"])["terminal_state"] == read_model.SEALED

    def section_problems(*arguments, **keywords):
        raise PlantedError(secret)

    class RaisingFigures(dict):
        def get(self, *arguments, **keywords):
            raise PlantedError(secret)

    def leg(name: str, expected: str, **keywords) -> None:
        output_dir = tmp_path / ("out-" + name)
        assert _run_main(output_dir, case, **keywords) == 3, name
        captured = capsys.readouterr()
        assert _error_lines(captured.out) == [expected], name
        for text in (captured.out, captured.err):
            assert "Traceback" not in text, name
            assert str(tmp_path) not in text, name
            assert "value-7319" not in text, name
        assert _files(output_dir) == [], name

    monkeypatch.setattr(test_demo5_report, "section_problems", section_problems)
    leg("detector", "error section_problems: PlantedError")
    monkeypatch.undo()
    monkeypatch.setattr(read_model, "build_results", raiser)
    leg("results", "error results: PlantedError")
    monkeypatch.undo()
    leg("render", "error render: PlantedError", render_fn=raiser)
    monkeypatch.setattr(labels, "cited_record_origins", raiser)
    leg(
        "reverification",
        "error reverification: PlantedError",
        render_fn=lambda **inputs: case.text,
    )
    monkeypatch.undo()
    leg("figures", "error figures: PlantedError", figures=RaisingFigures(case.figures))


def test_main_exit_codes_and_fail_closed_order(driver_case, tmp_path, capsys) -> None:
    case = driver_case
    name = DRIVER["OUTPUT_NAME"]
    clean = tmp_path / "out-0"
    assert _run_main(clean, case) == 0
    printed = capsys.readouterr().out.splitlines()
    assert _files(clean) == [name]
    digest = hashlib.sha256((clean / name).read_bytes()).hexdigest()
    assert "render_sha256: " + digest in printed
    calls: list[int] = []

    def unstable(**inputs: object) -> str:
        calls.append(1)
        return case.text + "x" * len(calls)

    unstable_dir = tmp_path / "out-2"
    assert _run_main(unstable_dir, case, render_fn=unstable) == 2
    assert _files(unstable_dir) == []
    hit_dir = tmp_path / "out-3"
    raised = {**case.figures, "controls": case.figures["controls"] + 1}
    assert _run_main(hit_dir, case, figures=raised) == 3
    assert _files(hit_dir) == []
    own = _driver_case(tmp_path / "case-4")
    render_fn, _calls = _store_writer(own)
    changed_dir = tmp_path / "out-4"
    assert _run_main(changed_dir, own, render_fn=render_fn) == 4
    assert _files(changed_dir) == []
    planted_dir = tmp_path / "out-5"
    planted_dir.mkdir()
    (planted_dir / "planted.md").write_bytes(b"planted")
    assert _run_main(planted_dir, case) == 5
    assert _files(planted_dir) == ["planted.md"]
    inside = case.store_root / "out-5-inside"
    assert _run_main(inside, case) == 5
    assert not inside.exists()
    shadow_dir = tmp_path / "out-6"
    elsewhere = str(tmp_path / "elsewhere" / "__init__.py")
    assert _run_main(shadow_dir, case, module_file=elsewhere) == 6
    assert _files(shadow_dir) == []
    capsys.readouterr()
    assert _run_main(planted_dir, case, module_file=elsewhere) == 6
    assert _files(planted_dir) == ["planted.md"]
    writer, writer_calls = _store_writer(case)
    before = _tree(case.retained_parent)
    overlap_dir = case.retained_parent / "out-order"
    assert _run_main(overlap_dir, case, render_fn=writer) == 5
    assert writer_calls == []
    printed = capsys.readouterr().out.splitlines()
    assert [line for line in printed if line.startswith("listing ")] == []
    assert _tree(case.retained_parent) == before


def test_absent_figures_are_not_a_clean_zero(driver_case, tmp_path, capsys) -> None:
    case = driver_case
    inputs = case.inputs
    rows = DRIVER["reverified_rows"](inputs)
    counts = DRIVER["check_counts"](
        case.text,
        results=read_model.build_results(**inputs),
        rows_reverified=rows,
        set_supplied=inputs["retained_set"] is not None,
        store_roots=_roots(case),
        figures=None,
    )
    assert counts["figures"] == 1
    result = DRIVER["render_checked"](inputs, store_roots=_roots(case), figures=None)
    assert result.counts["figures"] == 1
    output_dir = tmp_path / "out"
    assert _run_main(output_dir, case, figures=None) == 3
    assert _files(output_dir) == []
    capsys.readouterr()


def test_a_missing_module_file_is_shadowed(driver_case, tmp_path, capsys) -> None:
    assert _outcome(DRIVER["shadow_problems"], None, tmp_path) == [SHADOWED]
    output_dir = tmp_path / "out"
    assert _run_main(output_dir, driver_case, module_file=None) == 6
    assert capsys.readouterr().out.splitlines() == ["refusal: SHADOWED_PACKAGE"]
    assert _files(output_dir) == []


def _is_main_subscript(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Subscript)
        and isinstance(node.value, ast.Name)
        and node.value.id == "DRIVER"
        and isinstance(node.slice, ast.Constant)
        and node.slice.value == "main"
    )


def _parents(tree: ast.AST) -> dict[int, ast.AST]:
    return {
        id(child): node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)
    }


def _inside(tree: ast.AST, function_name: str) -> set[int]:
    return {
        id(inner)
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef) and node.name == function_name
        for inner in ast.walk(node)
    }


def unguarded_main_calls(source: str) -> list[int]:
    """Each `DRIVER["main"]` outside `_run_main` that is not called with the three root keywords.

    A call counts when it does not pass `store_root`, `retained_parent` and `repository_root`
    (presence only, never values); a load that is not the called function (passed uncalled or
    aliased) counts as well.
    """
    tree = ast.parse(source)
    parents = _parents(tree)
    guarded = _inside(tree, "_run_main")
    found: list[int] = []
    for node in ast.walk(tree):
        if not _is_main_subscript(node) or id(node) in guarded:
            continue
        parent = parents.get(id(node))
        if isinstance(parent, ast.Call) and parent.func is node:
            passed = {keyword.arg for keyword in parent.keywords}
            if not set(ROOT_KEYWORDS) <= passed:
                found.append(parent.lineno)
        else:
            found.append(node.lineno)
    return sorted(found)


def module_root_reads(source: str) -> list[int]:
    """One line per read of a driver module-constant root, or any route around that check."""
    tree = ast.parse(source)
    parents = _parents(tree)
    getter = _inside(tree, "_driver_function")
    allowed_run_path = {
        id(statement.value)
        for statement in tree.body
        if (
            isinstance(statement, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == "DRIVER" for t in statement.targets)
        )
        or (
            isinstance(statement, ast.AnnAssign)
            and isinstance(statement.target, ast.Name)
            and statement.target.id == "DRIVER"
        )
    }
    found: list[int] = []
    for node in ast.walk(tree):
        on_driver = isinstance(getattr(node, "value", None), ast.Name) and node.value.id == "DRIVER"
        if isinstance(node, ast.Subscript) and on_driver:
            constant = isinstance(node.slice, ast.Constant)
            if not constant or node.slice.value in ROOT_CONSTANTS:
                found.append(node.lineno)
        fetched_outside = id(node) not in getter
        if isinstance(node, ast.Attribute) and on_driver and node.attr == "get" and fetched_outside:
            found.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "DRIVER" and isinstance(node.ctx, ast.Load):
            parent = parents.get(id(node))
            subscripted = isinstance(parent, ast.Subscript) and parent.value is node
            fetched = (
                isinstance(parent, ast.Attribute) and parent.value is node and parent.attr == "get"
            )
            if not (subscripted or fetched):
                found.append(node.lineno)
        if isinstance(node, ast.Attribute) and node.attr in DEFAULTS_ATTRIBUTES:
            found.append(node.lineno)
        if isinstance(node, ast.Call) and id(node) not in allowed_run_path:
            func = node.func
            named = isinstance(func, ast.Name) and func.id == "run_path"
            attributed = isinstance(func, ast.Attribute) and func.attr == "run_path"
            if named or attributed:
                found.append(node.lineno)
    return sorted(found)


def _own_source() -> str:
    return Path(__file__).read_text(encoding="utf-8")


def test_no_driver_main_call_reads_the_real_store() -> None:
    own = _own_source()
    assert unguarded_main_calls(own) == []
    main = "DRIVER[" + '"main"' + "]"
    called = "\ndef _planted():\n    return " + main + "([])\n"
    assert len(unguarded_main_calls(own + called)) == 1
    uncalled = "\n_planted = _outcome(" + main + ", [])\n"
    assert len(unguarded_main_calls(own + uncalled)) == 1


def test_no_driver_test_reads_a_module_root() -> None:
    own = _own_source()
    assert module_root_reads(own) == []
    plants: list[str] = ["\n_planted = DRIVER[" + repr(name) + "]\n" for name in ROOT_CONSTANTS]
    plants += [
        "\n_key = 'main'\n_planted = DRIVER[_key]\n",
        "\n_planted = DRIVER.get('main')\n",
        "\n_alias = DRIVER\n",
        "\n_planted = print.__kwdefaults__\n",
        "\n_planted = print.__globals__\n",
        "\n_planted = runpy.run_path('x')\n",
    ]
    assert len(plants) == 11
    for n, plant in enumerate(plants):
        assert len(module_root_reads(own + plant)) == 1, n

    def root(name: str) -> str:
        return "DRIVER[" + repr(name) + "]"

    explicit = (
        "\n_planted = DRIVER[" + repr("main") + "]([], store_root=" + root("STORE_ROOT")
        + ", retained_parent=" + root("RETAINED_PARENT")
        + ", repository_root=" + root("REPO_ROOT") + ")\n"
    )
    assert unguarded_main_calls(own + explicit) == []
    assert len(module_root_reads(own + explicit)) == 3
    built = "\n_planted = DRIVER[" + repr("build_inputs") + "](store_root=" + root("STORE_ROOT")
    assert len(module_root_reads(own + built + ")\n")) == 1


# Phase 83 plan 04 (D83-03): R83-25, R83-13, R83-23 and R83-14, each RED first.


def test_a_non_plain_root_spelling_is_refused_by_the_overlap_check(tmp_path) -> None:
    overlap = _driver_function("output_overlap_problems")
    root = (tmp_path / "root").resolve()
    out = root / "out"
    plain = str(root)
    assert NOT_DRIVE_LETTER not in overlap(out, [root])
    assert overlap(out, [root]) == ["output directory overlaps input root 0"]
    verbatim = "\\\\?\\" + plain
    unc = "\\\\localhost\\" + plain[0] + "$" + plain[2:]
    for spelling in (verbatim, unc):
        problems = overlap(out, [Path(spelling)])
        assert NOT_DRIVE_LETTER in problems, spelling
        for problem in problems:
            assert str(root) not in problem and root.name not in problem, spelling


def test_a_failing_deliver_or_a_file_output_dir_exits_5_without_a_traceback(
    driver_case, tmp_path, capsys, monkeypatch
) -> None:
    case = driver_case
    a_file = tmp_path / "a-file"
    a_file.write_bytes(b"x")
    assert _outcome(_run_main, a_file, case) == 5
    assert "refusal: OUTPUT_DIR_NOT_EMPTY" in capsys.readouterr().out.splitlines()

    def failing_replace(self, target):
        raise OSError(str(tmp_path))

    out = tmp_path / "out"
    monkeypatch.setattr(Path, "replace", failing_replace)
    assert _outcome(_run_main, out, case) == 5
    monkeypatch.undo()
    captured = capsys.readouterr()
    assert _error_lines(captured.out) == ["error deliver: OSError"]
    for text in (captured.out, captured.err):
        assert "Traceback" not in text
        assert str(tmp_path) not in text
    assert _files(out) == []



class PlantedError(Exception):
    pass


def test_a_claim_values_failure_is_a_hit_not_a_traceback(
    driver_case, tmp_path, capsys, monkeypatch
) -> None:
    secret = str(tmp_path) + " value-7319"

    def raiser(*arguments, **keywords):
        raise PlantedError(secret)

    out = tmp_path / "out"
    monkeypatch.setattr(support, "claim_values", raiser)
    assert _outcome(_run_main, out, driver_case) == 3
    monkeypatch.undo()
    captured = capsys.readouterr()
    assert _error_lines(captured.out) == ["error _limitation_hits: PlantedError"]
    for text in (captured.out, captured.err):
        assert "Traceback" not in text
        assert str(tmp_path) not in text
        assert "value-7319" not in text
    assert _files(out) == []



def test_a_malformed_result_in_the_checks_is_a_hit_not_a_traceback(
    driver_case, tmp_path, capsys, monkeypatch
) -> None:
    case = driver_case
    original = read_model.build_results
    calls: list[int] = []

    def malformed_first(**inputs):
        calls.append(1)
        if len(calls) == 1:
            return {"controls": [{}]}
        return original(**inputs)

    first_dir = tmp_path / "out-checks"
    monkeypatch.setattr(read_model, "build_results", malformed_first)
    assert _outcome(_run_main, first_dir, case) == 3
    monkeypatch.undo()
    captured = capsys.readouterr()
    assert _error_lines(captured.out) == ["error checks: KeyError"]
    for text in (captured.out, captured.err):
        assert "Traceback" not in text
        assert str(tmp_path) not in text
    assert _files(first_dir) == []
    second_dir = tmp_path / "out-render"
    assert _outcome(_run_main, second_dir, case, render_fn=lambda **inputs: 7) == 3
    captured = capsys.readouterr()
    assert _error_lines(captured.out) == ["error render: AttributeError"]
    for text in (captured.out, captured.err):
        assert "Traceback" not in text
        assert str(tmp_path) not in text
    assert _files(second_dir) == []


# Phase 83 plan 05 (D83-03): R83-15 and R83-16, each RED first.


def _sibling_case(base: Path) -> DriverCase:
    """The fixture case with its retained parent copied beside the store, so no root is nested."""
    case = _driver_case(base / "base")
    sibling = base / "sibling-retained"
    shutil.copytree(
        case.retained_parent / case.retained_child_name, sibling / case.retained_child_name
    )
    return case._replace(retained_parent=sibling)


def test_each_root_alone_overlapping_is_refused_by_main(tmp_path, capsys) -> None:
    case = _sibling_case(tmp_path)
    clean = tmp_path / "clean-out"
    assert _run_main(clean, case) == 0
    capsys.readouterr()
    assert len(_files(clean)) == 1
    roots = [case.store_root, case.retained_parent, case.repository_root]
    for left in roots:
        for right in roots:
            assert left == right or left not in right.parents, (left, right)
    for keyword in ROOT_KEYWORDS:
        output_dir = getattr(case, keyword) / "out-not-yet"
        assert _outcome(_run_main, output_dir, case) == 5, keyword
        printed = capsys.readouterr().out.splitlines()
        assert "refusal: OUTPUT_DIR_OVERLAPS_INPUT" in printed, keyword
        assert [line for line in printed if line.startswith("listing ")] == [], keyword
        assert _files(output_dir) == [], keyword
        assert not output_dir.exists(), keyword
        # The disarm leg: with this root's keyword pointed at an unrelated empty sibling, the
        # output dir overlaps nothing, so the refusal is not what ends the run.
        elsewhere = tmp_path / ("elsewhere-" + keyword)
        elsewhere.mkdir()
        disarmed = _outcome(_run_main, output_dir, case, **{keyword: elsewhere})
        assert disarmed != 5, keyword
        capsys.readouterr()
        assert _files(output_dir) == [], keyword


def _no_unlink(self, missing_ok=False):
    return None


def _failing_replace(self, target):
    raise OSError("planted")


def test_deliver_leaves_no_partial_on_failure(driver_case, tmp_path, monkeypatch) -> None:
    case = driver_case
    result = DRIVER["render_checked"](case.inputs, store_roots=_roots(case), figures=case.figures)
    assert result.refusal is None and result.text is not None
    assert not any(result.counts.values()) and result.errors == ()
    deliver = DRIVER["deliver"]
    out_a = tmp_path / "out-a"
    assert deliver(result._replace(errors=("planted",)), out_a, "r.md") == "refused: not clean"
    assert _files(out_a) == []
    out_b = tmp_path / "out-b"
    monkeypatch.setattr(Path, "replace", _failing_replace)
    assert _outcome(deliver, result, out_b, "r.md") == "OSError"
    assert _files(out_b) == []
    monkeypatch.undo()
    out_c = tmp_path / "out-c"
    mismatched = result._replace(sha256="0" * 64)
    assert _outcome(deliver, mismatched, out_c, "r.md") == "RuntimeError"
    assert _files(out_c) == []
    # The disarm leg: with unlink a no-op, the temporary name outlives a failed write.
    out_d = tmp_path / "out-d"
    monkeypatch.setattr(Path, "unlink", _no_unlink)
    monkeypatch.setattr(Path, "replace", _failing_replace)
    assert _outcome(deliver, result, out_d, "r.md") == "OSError"
    assert _files(out_d) == [".r.md.partial"]
    monkeypatch.undo()
    # The restore leg: with the real unlink, a failed write leaves nothing.
    out_e = tmp_path / "out-e"
    monkeypatch.setattr(Path, "replace", _failing_replace)
    assert _outcome(deliver, result, out_e, "r.md") == "OSError"
    assert _files(out_e) == []


# Phase 85 plan 03 (CDFIX-03; D85-05, D85-06, D85-07): each stage fails closed, each RED first.


def _assert_quiet(captured, tmp_path: Path) -> None:
    for text in (captured.out, captured.err):
        assert "Traceback" not in text
        assert str(tmp_path) not in text


def test_a_resolve_failure_exits_7_without_a_traceback(
    driver_case, tmp_path, capsys, monkeypatch
) -> None:
    def failing_resolve(self, strict=False):
        raise OSError(str(tmp_path))

    out = tmp_path / "out"
    monkeypatch.setattr(Path, "resolve", failing_resolve)
    outcome = _outcome(_run_main, out, driver_case)
    monkeypatch.undo()
    captured = capsys.readouterr()
    assert outcome == 7
    assert _error_lines(captured.out) == ["error resolve: OSError"]
    assert _files(out) == []
    _assert_quiet(captured, tmp_path)


def test_a_listing_failure_before_render_exits_8(
    driver_case, tmp_path, capsys, monkeypatch
) -> None:
    def failing_rglob(self, pattern, *arguments, **keywords):
        raise OSError(str(tmp_path))

    out = tmp_path / "out"
    monkeypatch.setattr(Path, "rglob", failing_rglob)
    outcome = _outcome(_run_main, out, driver_case)
    monkeypatch.undo()
    captured = capsys.readouterr()
    assert outcome == 8
    assert _error_lines(captured.out) == ["error listing: OSError"]
    assert _files(out) == []
    _assert_quiet(captured, tmp_path)


def test_a_listing_failure_after_render_exits_8(
    driver_case, tmp_path, capsys, monkeypatch
) -> None:
    case = driver_case
    original = Path.rglob
    armed: list[int] = []
    roots = {case.store_root, case.retained_parent}

    def armed_rglob(self, pattern, *arguments, **keywords):
        if armed and self in roots:
            raise OSError(str(tmp_path))
        return original(self, pattern, *arguments, **keywords)

    def arming_render(**inputs: object) -> str:
        text = report.render_report(**inputs)
        armed.append(1)
        return text

    out = tmp_path / "out"
    monkeypatch.setattr(Path, "rglob", armed_rglob)
    outcome = _outcome(_run_main, out, case, render_fn=arming_render)
    monkeypatch.undo()
    captured = capsys.readouterr()
    assert outcome == 8
    assert _error_lines(captured.out) == ["error listing: OSError"]
    assert _files(out) == []
    _assert_quiet(captured, tmp_path)
    assert armed != []


def test_a_build_inputs_failure_exits_9(driver_case, tmp_path, capsys) -> None:
    case = driver_case
    empty = tmp_path / "empty-repository"
    empty.mkdir()
    raised = _outcome(
        DRIVER["build_inputs"],
        store_root=case.store_root,
        retained_child=case.retained_parent / case.retained_child_name,
        repository_root=empty,
        run_id=case.run_id,
    )
    assert isinstance(raised, str), raised
    out = tmp_path / "out"
    outcome = _outcome(_run_main, out, case, repository_root=empty)
    captured = capsys.readouterr()
    assert outcome == 9
    assert _error_lines(captured.out) == ["error build_inputs: " + raised]
    assert _files(out) == []
    _assert_quiet(captured, tmp_path)


def test_a_manifest_parse_failure_exits_10(driver_case, tmp_path, capsys) -> None:
    case = driver_case
    document = json.loads(case.inputs["manifest"])
    assert "retained_set_sha256" in document
    keyless = {key: value for key, value in document.items() if key != "retained_set_sha256"}
    calls: list[int] = []

    def keyless_inputs(**keywords: object) -> dict:
        calls.append(1)
        inputs = dict(case.inputs)
        inputs["manifest"] = json.dumps(keyless).encode("utf-8")
        return inputs

    out = tmp_path / "out"
    outcome = _outcome(_run_main, out, case, build_inputs_fn=keyless_inputs)
    captured = capsys.readouterr()
    assert outcome == 10
    assert _error_lines(captured.out) == ["error manifest: KeyError"]
    assert _files(out) == []
    _assert_quiet(captured, tmp_path)
    assert calls == [1]


# Phase 85 plan 10 (CDFIX-03; CR85-WR-03, R85-E3, D82-02): the output-dir probe fails closed.


def test_an_unlistable_output_dir_exits_7_without_a_traceback(
    driver_case, tmp_path, capsys, monkeypatch
) -> None:
    out = tmp_path / "out"
    out.mkdir()
    original = Path.iterdir

    def failing_iterdir(self):
        if self == out:
            raise PermissionError(str(tmp_path))
        return original(self)

    monkeypatch.setattr(Path, "iterdir", failing_iterdir)
    outcome = _outcome(_run_main, out, driver_case)
    monkeypatch.undo()
    captured = capsys.readouterr()
    assert outcome == 7
    assert _error_lines(captured.out) == ["error resolve: PermissionError"]
    assert _files(out) == []
    _assert_quiet(captured, tmp_path)
