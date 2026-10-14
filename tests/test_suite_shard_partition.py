"""The sharded full suite: the manifest partitions the test files, with planted controls.

Quick run:
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
    tests/test_suite_shard_partition.py

The manifest tests/suite_shards.json is the contract. Every decision lives in a module-level
pure predicate that the real assertions and the planted controls both call, so a disarmed
predicate disarms both. The file set is walked from disk by the pytest discovery rule and is
never taken from collection. Nothing here starts pytest.
"""

import ast
import fnmatch
import json
import os
import runpy
import shlex
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "tests" / "suite_shards.json"
TOOLS_PATH = ROOT / "scripts" / "suite_shard_tools.py"
PROCEDURE_PATH = ROOT / ".planning" / "suite-runtime" / "SUITE-SHARD-PROCEDURE.md"
TEMPLATE_PATH = ROOT / ".planning" / "suite-runtime" / "EXECUTOR-DISPATCH-TEMPLATE.md"

TOOLS = runpy.run_path(str(TOOLS_PATH))

CEILING_SECONDS = 3600
NORECURSE_PATTERNS = (".*", "build", "dist", "CVS", "_darcs", "{arch}", "*.egg", "venv")
MANIFEST_KEYS = {"manifest_version", "measured", "unsharded_collected", "shards"}
SHARD_KEYS = {"name", "files", "collected", "seconds"}
SHARD_NAMES = ["shard-1", "shard-2", "shard-3", "shard-4", "shard-5", "shard-6"]
INTERPRETER = "./.venv/Scripts/python.exe"
FENCE = "`" * 3
ALLOWED_PYTEST_TOKENS = {
    "-q",
    "-rA",
    "--no-fold-skipped",
    "--durations=0",
    "--collect-only",
    "-p",
    "tests.aa4_suite_netblock",
    "<FILES>",
    ">",
    ">>",
    "2>&1",
}
BASE_FLAG = "--base" + "temp=x"


def _raise(error):
    raise error


def _is_pruned_dir(name):
    if name == "__pycache__":
        return True
    return any(fnmatch.fnmatchcase(name, pattern) for pattern in NORECURSE_PATTERNS)


def discover_test_files(root):
    """Repository-relative paths of every test file under tests/, by the pytest default rule."""
    root = Path(root)
    found = set()
    for dirpath, dirnames, filenames in os.walk(root / "tests", onerror=_raise):
        dirnames[:] = sorted(d for d in dirnames if not _is_pruned_dir(d))
        for name in filenames:
            if fnmatch.fnmatchcase(name, "test_*.py") or fnmatch.fnmatchcase(name, "*_test.py"):
                found.add(Path(dirpath, name).relative_to(root).as_posix())
    return found


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _is_count(value):
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def manifest_shape_problems(manifest):
    """Problems with the exact shape of the manifest."""
    if not isinstance(manifest, dict):
        return ["manifest is not an object"]
    problems = []
    if set(manifest) != MANIFEST_KEYS:
        problems.append(f"top-level keys differ: {sorted(manifest)}")
        return problems
    if manifest["manifest_version"] != 1:
        problems.append("manifest_version is not 1")
    measured = manifest["measured"]
    if not isinstance(measured, bool):
        problems.append("measured is not a boolean")
        return problems
    shards = manifest["shards"]
    if not isinstance(shards, list) or [s.get("name") for s in shards] != SHARD_NAMES:
        problems.append("shards are not exactly shard-1 to shard-6")
        return problems
    if measured and not _is_count(manifest["unsharded_collected"]):
        problems.append("measured manifest lacks a positive unsharded_collected")
    if not measured and manifest["unsharded_collected"] is not None:
        problems.append("unmeasured manifest carries an unsharded_collected number")
    for shard in shards:
        if set(shard) != SHARD_KEYS:
            problems.append(f"{shard.get('name')} keys differ: {sorted(shard)}")
            continue
        if not isinstance(shard["files"], list):
            problems.append(f"{shard['name']} files is not a list")
        if measured and not (_is_count(shard["collected"]) and _is_number(shard["seconds"])):
            problems.append(f"{shard['name']} is measured but lacks numbers")
        if not measured and (shard["collected"] is not None or shard["seconds"] is not None):
            problems.append(f"{shard['name']} is unmeasured but carries a number")
    return problems


def partition_problems(manifest, disk_files):
    """Problems with the manifest's files against the set of files found on disk."""
    problems = []
    if not disk_files:
        problems.append("the disk file set is empty")
    seen = {}
    for shard in manifest["shards"]:
        files = shard["files"]
        if files != sorted(files):
            problems.append(f"{shard['name']} is not sorted")
        if len(files) != len(set(files)):
            problems.append(f"{shard['name']} repeats a file")
        for path in set(files):
            if path in seen:
                problems.append(f"{path} is in {seen[path]} and {shard['name']}")
            seen.setdefault(path, shard["name"])
            if path not in disk_files:
                problems.append(f"{path} is listed but not on disk")
    for path in sorted(set(disk_files) - set(seen)):
        problems.append(f"{path} is on disk but unassigned")
    return problems


def ceiling_problems(manifest):
    """Problems with the recorded seconds against the sixty-minute ceiling."""
    problems = []
    for shard in manifest["shards"]:
        seconds = shard["seconds"]
        if manifest["measured"] is True:
            if not _is_number(seconds):
                problems.append(f"{shard['name']} is measured but has no number")
            elif not 0 < seconds < CEILING_SECONDS:
                problems.append(f"{shard['name']} seconds {seconds} not in (0, 3600)")
        elif seconds is not None:
            problems.append(f"{shard['name']} is unmeasured but has seconds")
    return problems


def _scope_floor(body, prefix_classes):
    names = {
        node.name
        for node in body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and node.name.startswith("test_")
    }
    total = len(names)
    if prefix_classes:
        for node in body:
            if isinstance(node, ast.ClassDef) and node.name.startswith("Test"):
                total += _scope_floor(node.body, False)
    return total


def ast_floor(paths, root):
    """Lower bound of collected items for the files, from the syntax tree alone."""
    total = 0
    for path in paths:
        tree = ast.parse((Path(root) / path).read_text(encoding="utf-8"))
        total += _scope_floor(tree.body, True)
    return total


def count_problems(manifest, floors):
    """Problems with the recorded collected counts against their sum and the AST floor."""
    problems = []
    shards = manifest["shards"]
    if manifest["measured"] is True:
        total = sum(shard["collected"] for shard in shards)
        if total != manifest["unsharded_collected"]:
            problems.append(f"shard counts sum to {total}, not {manifest['unsharded_collected']}")
        for shard, floor in zip(shards, floors, strict=True):
            if shard["collected"] < floor:
                problems.append(f"{shard['name']} records {shard['collected']} below floor {floor}")
    else:
        for shard, floor in zip(shards, floors, strict=True):
            if floor <= 0:
                problems.append(f"{shard['name']} has a non-positive AST floor")
    return problems


def config_problems(options):
    """Problems with the pytest options the disk discovery rule mirrors."""
    problems = []
    if options.get("testpaths") != ["tests"]:
        problems.append("testpaths is not exactly ['tests']")
    for key in ("python_files", "norecursedirs"):
        if key in options:
            problems.append(f"{key} is configured, so the mirrored rule is stale")
    return problems


def _fenced_commands(doc_text):
    commands = []
    inside = False
    pending = ""
    for raw in doc_text.splitlines():
        stripped = raw.strip()
        if stripped.startswith(FENCE):
            inside = not inside
            pending = ""
            continue
        if not inside or not stripped:
            continue
        if stripped.endswith("\\"):
            pending += stripped[:-1].rstrip() + " "
            continue
        commands.append(pending + stripped)
        pending = ""
    return commands


def _stem(token):
    name = token.replace("\\", "/").rsplit("/", 1)[-1]
    return (name.rsplit(".", 1)[0] if "." in name else name).lower()


def _pytest_index(tokens):
    for index in range(len(tokens) - 1):
        if tokens[index] == "-m" and tokens[index + 1] == "pytest":
            return index + 1
    return None


def pytest_command_count(doc_text):
    """How many fenced commands invoke pytest through -m."""
    count = 0
    for line in _fenced_commands(doc_text):
        try:
            tokens = shlex.split(line)
        except ValueError:
            continue
        if _pytest_index(tokens) is not None:
            count += 1
    return count


def command_problems(doc_text):
    """Problems with the fenced commands: interpreter binding and the flag allowlist."""
    problems = []
    for line in _fenced_commands(doc_text):
        try:
            tokens = shlex.split(line)
        except ValueError:
            problems.append(f"unparseable command: {line[:80]}")
            continue
        for number, token in enumerate(tokens):
            if token != INTERPRETER and _stem(token) in ("python", "python3"):
                problems.append(f"interpreter token is not the bound one: {token}")
            if _stem(token) == "pytest" and not (number and tokens[number - 1] == "-m"):
                problems.append(f"bare pytest token: {token}")
        index = _pytest_index(tokens)
        if index is None:
            continue
        if tokens[0] != INTERPRETER:
            problems.append(f"pytest command lacks the bound interpreter: {line[:80]}")
        for number in range(index + 1, len(tokens)):
            token = tokens[number]
            if token in ALLOWED_PYTEST_TOKENS or token.startswith(("--junitxml=", "tests/")):
                continue
            if tokens[number - 1] in (">", ">>"):
                continue
            problems.append(f"token outside the allowlist: {token}")
    return problems


def _load_manifest():
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def _manifest(measured, shards, unsharded):
    return {
        "manifest_version": 1,
        "measured": measured,
        "unsharded_collected": unsharded,
        "shards": [
            {"name": f"shard-{i}", "files": files, "collected": c, "seconds": s}
            for i, (files, c, s) in enumerate(shards, start=1)
        ],
    }


def _raises(function, *args):
    try:
        function(*args)
    except TOOLS["RunOutputError"]:
        return True
    return False


def _run_text(passed=(), failed=(), skipped=()):
    lines = ["collected output", "== short test summary info =="]
    lines += [f"PASSED {node}" for node in passed]
    lines += [f"FAILED {node} - AssertionError: x" for node in failed]
    lines += [f"SKIPPED {node} - because" for node in skipped]
    summary = f"{len(failed)} failed, {len(passed)} passed, {len(skipped)} skipped in 1.50s"
    return "\n".join(lines + [summary + " (0:00:01)"]) + "\n"


def _doc(command):
    return f"prose\n{FENCE}\n{command}\n{FENCE}\n"


def test_the_manifest_has_the_pinned_shape_and_three_shards():
    manifest = _load_manifest()
    assert manifest_shape_problems(manifest) == []
    assert [s["name"] for s in manifest["shards"]] == SHARD_NAMES
    good = _manifest(False, [([], None, None)] * 6, None)
    assert manifest_shape_problems(good) == []
    extra_top = dict(good, extra=1)
    assert manifest_shape_problems(extra_top) != []
    extra_shard = _manifest(False, [([], None, None)] * 6, None)
    extra_shard["shards"][0]["note"] = "x"
    assert manifest_shape_problems(extra_shard) != []
    assert manifest_shape_problems(_manifest(False, [([], None, 5.0)] * 6, None)) != []
    assert manifest_shape_problems(_manifest(False, [([], None, None)] * 6, 10)) != []
    assert manifest_shape_problems(_manifest(True, [([], None, None)] * 6, 10)) != []
    assert manifest_shape_problems(_manifest(True, [([], 3, 5.0)] * 6, 18)) == []
    assert manifest_shape_problems(_manifest(True, [([], 3, 5.0)] * 5, 15)) != []


def test_every_test_file_is_assigned_to_exactly_one_shard():
    manifest = _load_manifest()
    disk = discover_test_files(ROOT)
    assert disk
    assert "tests/test_suite_shard_partition.py" in disk
    listed = [path for shard in manifest["shards"] for path in shard["files"]]
    for path in listed:
        assert (ROOT / path).is_file(), path
    assert partition_problems(manifest, disk) == []
    assert sorted(listed) == sorted(disk)
    assert len(listed) == len(set(listed))


def test_the_partition_check_fires_on_an_unassigned_and_a_doubly_assigned_file():
    a, b, c = "tests/test_a.py", "tests/test_b.py", "tests/test_c.py"
    none = (None, None)
    good = _manifest(False, [([a], *none), ([b], *none), ([c], *none)], None)
    assert partition_problems(good, {a, b, c}) == []
    unassigned = _manifest(False, [([a], *none), ([b], *none), ([], *none)], None)
    assert partition_problems(unassigned, {a, b, c}) != []
    doubly = _manifest(False, [([a], *none), ([a, b], *none), ([c], *none)], None)
    assert partition_problems(doubly, {a, b, c}) != []
    repeated = _manifest(False, [([a, a], *none), ([b], *none), ([c], *none)], None)
    assert partition_problems(repeated, {a, b, c}) != []
    missing = _manifest(False, [([a], *none), ([b], *none), ([c, "tests/test_z.py"], *none)], None)
    assert partition_problems(missing, {a, b, c}) != []
    unsorted = _manifest(False, [([b, a], *none), ([], *none), ([c], *none)], None)
    assert partition_problems(unsorted, {a, b, c}) != []


def test_the_discovery_rule_matches_the_pytest_configuration(tmp_path):
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    options = data["tool"]["pytest"]["ini_options"]
    assert config_problems(options) == []
    assert config_problems({"testpaths": ["tests"], "python_files": ["x.py"]}) != []
    assert config_problems({"testpaths": ["tests"], "norecursedirs": ["x"]}) != []
    assert config_problems({"testpaths": ["elsewhere"]}) != []
    layout = [
        "tests/test_top.py",
        "tests/sub/deeper/test_nested.py",
        "tests/helper_test.py",
        "tests/helper.py",
        "tests/__pycache__/test_cached.py",
        "tests/.hidden/test_hidden.py",
        "tests/venv/test_venv.py",
    ]
    for relative in layout:
        target = tmp_path / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("", encoding="utf-8")
    expected = {"tests/test_top.py", "tests/sub/deeper/test_nested.py", "tests/helper_test.py"}
    assert discover_test_files(tmp_path) == expected


def test_the_recorded_collected_counts_sum_and_clear_the_ast_floor():
    manifest = _load_manifest()
    floors = [ast_floor(shard["files"], ROOT) for shard in manifest["shards"]]
    assert all(floor > 0 for floor in floors)
    assert count_problems(manifest, floors) == []
    good = _manifest(True, [([], 10, 1.0), ([], 20, 1.0), ([], 30, 1.0)], 60)
    assert count_problems(good, [5, 5, 5]) == []
    off_by_one = _manifest(True, [([], 10, 1.0), ([], 20, 1.0), ([], 30, 1.0)], 61)
    assert count_problems(off_by_one, [5, 5, 5]) != []
    assert count_problems(good, [5, 21, 5]) != []
    unmeasured = _manifest(False, [([], None, None)] * 3, None)
    assert count_problems(unmeasured, [1, 1, 1]) == []
    assert count_problems(unmeasured, [1, 0, 1]) != []


def test_every_measured_shard_is_under_the_sixty_minute_ceiling():
    assert ceiling_problems(_load_manifest()) == []
    row = ([], 1, 100.0)
    assert ceiling_problems(_manifest(True, [row] * 3, 3)) == []
    assert ceiling_problems(_manifest(True, [([], 1, 3600.0)] * 3, 3)) != []
    assert ceiling_problems(_manifest(True, [([], 1, 3599.9)] * 3, 3)) == []
    assert ceiling_problems(_manifest(True, [([], 1, None)] * 3, 3)) != []
    assert ceiling_problems(_manifest(True, [([], 1, 0.0)] * 3, 3)) != []
    assert ceiling_problems(_manifest(False, [([], None, 5.0)] * 3, None)) != []
    assert ceiling_problems(_manifest(False, [([], None, None)] * 3, None)) == []


def test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id():
    compare = TOOLS["compare"]
    p1, p2, p3, p4 = (f"tests/test_a.py::test_p{i}" for i in (1, 2, 3, 4))
    f1, s1 = "tests/test_a.py::test_f1", "tests/test_a.py::test_s1"
    base = _run_text(passed=[p1, p2, p3], failed=[f1], skipped=[s1])
    shard_a = _run_text(passed=[p1, p2])
    shard_b = _run_text(passed=[p3], failed=[f1], skipped=[s1])
    assert compare(base, [shard_a, shard_b], (f1,)) == []
    dropped = _run_text(failed=[f1], skipped=[s1])
    assert any("missing" in p for p in compare(base, [shard_a, dropped], (f1,)))
    added = _run_text(passed=[p3, p4], failed=[f1], skipped=[s1])
    assert any("extra" in p for p in compare(base, [shard_a, added], (f1,)))
    moved_a = _run_text(passed=[p1])
    moved_b = _run_text(passed=[p3], failed=[f1, p2], skipped=[s1])
    assert any("moved" in p for p in compare(base, [moved_a, moved_b], (f1, p2)))
    other = ("tests/test_a.py::test_other",)
    assert any("failed set differs" in p for p in compare(base, [shard_a, shard_b], other))
    assert any("two shard runs" in p for p in compare(base, [shard_a, shard_a, shard_b], (f1,)))
    assert compare(base, [shard_a, "no summary here\n"], (f1,)) != []


def test_the_summary_parser_refuses_a_cut_off_run_and_an_unparseable_line():
    parse = TOOLS["parse_run_output"]
    ids = ["tests/test_a.py::test_p1", "tests/test_a.py::test_p2"]
    parsed = parse(_run_text(passed=ids))
    assert parsed["counts"]["passed"] == 2
    assert parsed["passed"] == set(ids)
    cut_off = "\n".join(_run_text(passed=ids).splitlines()[:-1]) + "\n"
    assert _raises(parse, cut_off)
    assert _raises(parse, "PASSED tests/test_a.py::test_p1\n2 passed in 1.00s\n")
    assert _raises(parse, _run_text(passed=["not_an_id"]))
    mismatched = _run_text(passed=ids).replace("2 passed", "3 passed")
    assert _raises(parse, mismatched)


def test_the_collection_partition_check_reports_an_overlap_and_a_gap():
    check = TOOLS["collection_partition_problems"]
    whole = ["tests/test_a.py::t1", "tests/test_a.py::t2", "tests/test_b.py::t1"]
    assert check(whole, [[whole[0]], [whole[1], whole[2]]]) == []
    assert check(whole, [[whole[0], whole[1]], [whole[1], whole[2]]]) != []
    assert check(whole, [[whole[0]], [whole[2]]]) != []
    assert check(whole, [[whole[0], "tests/test_z.py::t1"], [whole[1], whole[2]]]) != []


def test_the_assignment_is_longest_first_with_a_path_tie_break():
    assign = TOOLS["assign"]
    table = {f"tests/test_{k}.py": s for k, s in zip("abcdef", (10.0, 10.0, 4.0, 3.0, 3.0, 1.0))}
    shards, loads = assign(table, 3)
    expected = [["tests/test_a.py", "tests/test_f.py"], ["tests/test_b.py"]]
    expected.append(["tests/test_c.py", "tests/test_d.py", "tests/test_e.py"])
    assert shards == expected
    assert loads == [11.0, 10.0, 10.0]
    assert assign(table, 3) == (shards, loads)
    tied, _ = assign({"tests/test_b.py": 5.0, "tests/test_a.py": 5.0}, 2)
    assert tied == [["tests/test_a.py"], ["tests/test_b.py"]]
    known = ["tests/test_a.py", "tests/test_b.py"]
    xml = (
        "<testsuites><testsuite>"
        '<testcase classname="tests.test_a" name="t1" time="0.5"/>'
        '<testcase classname="tests.test_a.TestX" name="t2" time="1.25"/>'
        "</testsuite></testsuites>"
    )
    seconds = TOOLS["file_seconds_from_xml"](xml, known)
    assert seconds == {"tests/test_a.py": 1.75, "tests/test_b.py": 0.0}
    stray = xml.replace("tests.test_a.TestX", "tests.test_zzz")
    assert _raises(TOOLS["file_seconds_from_xml"], stray, known)


def test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags():
    procedure = PROCEDURE_PATH.read_text(encoding="utf-8")
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    assert command_problems(procedure) == []
    assert command_problems(template) == []
    assert pytest_command_count(procedure) >= 3
    head = f"{INTERPRETER} -m pytest -q -p tests.aa4_suite_netblock tests/test_a.py"
    assert command_problems(_doc(head)) == []
    assert command_problems(_doc(head + " -k name")) != []
    assert command_problems(_doc(head + " --deselect tests/test_a.py::t")) != []
    assert command_problems(_doc(head + " -x")) != []
    assert command_problems(_doc(head + " " + BASE_FLAG)) != []
    assert command_problems(_doc("python -m pytest -q tests/test_a.py")) != []
