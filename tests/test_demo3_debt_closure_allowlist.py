"""D39-06 (TD-02, CR38-W3): the Phase 38 builders' import closure equals an explicit allowlist.

The Phase 38 predicate (`tests/demo3_run_request_imports.py`) is a denylist of ten network heads,
scans dynamic calls only in the root module and does not see a new third-party package. This file
replaces that evidence with an allowlist. For each of the seven tests-side builders it walks the
whole import closure (bare-name siblings under `tests/`, `hayes_verify.*` modules and packages under
`src/hayes_verify/`, and relative imports at any level), in every file of the closure, at any depth
of the tree (function-local and conditional imports included), and requires the set of top-level
names reached to equal `ALLOWED_TOPS_BY_BUILDER[builder]` exactly. A name outside the list is
refused; a listed name the closure no longer reaches is refused too. Any reference to `__import__`,
`import_module`, `exec` or `eval` in any file of the closure is refused, so an alias is seen.

The walker is written here and does not import the denylist module. It parses text and never imports
what it inspects.

Limit (accepted, T-39-19): the insides of the third-party packages `jsonschema`, `referencing` and
`yaml` are not walked. The allowlist pins which third-party tops may appear at all; the run-time
network block loaded by every suite run is the defence behind that limit.

Not checked here: the denylist module itself, or anything a builder does at run time.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_debt_closure_allowlist.py
"""

from __future__ import annotations

import ast
import inspect
import sys
from pathlib import Path
from typing import Final

import pytest

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
BUILDERS: Final[tuple[str, ...]] = (
    "demo3_run_request_builder",
    "demo3_run_request_draft",
    "demo3_run_request_endpoints",
    "demo3_run_request_gate",
    "demo3_run_request_imports",
    "demo3_run_request_packet",
    "demo3_run_request_ruling_builder",
)
PACKAGE: Final[str] = "hayes_verify"
DYNAMIC_NAMES: Final[frozenset[str]] = frozenset({"__import__", "import_module", "exec", "eval"})
THIRD_PARTY_TOPS: Final[frozenset[str]] = frozenset({"jsonschema", "referencing", "yaml"})
NETWORK_CAPABLE_TOPS: Final[frozenset[str]] = frozenset(
    {
        "socket",
        "ssl",
        "http",
        "urllib",
        "urllib3",
        "requests",
        "httpx",
        "aiohttp",
        "ftplib",
        "smtplib",
        "xmlrpc",
        "ctypes",
        "multiprocessing",
        "asyncio",
    }
)
_SMALL: Final[frozenset[str]] = frozenset({"__future__", "ast", "pathlib", "typing"})
_DRAFT: Final[frozenset[str]] = _SMALL | frozenset(
    {"collections", "copy", "hashlib", "json", "re"}
)
_WIDE: Final[frozenset[str]] = _DRAFT | frozenset(
    {
        "argparse",
        "dataclasses",
        "datetime",
        "fnmatch",
        "glob",
        "itertools",
        "jsonschema",
        "os",
        "referencing",
        "subprocess",
        "sys",
        "yaml",
    }
)
ALLOWED_TOPS_BY_BUILDER: Final[dict[str, frozenset[str]]] = {
    "demo3_run_request_builder": _DRAFT,
    "demo3_run_request_draft": _DRAFT,
    "demo3_run_request_endpoints": frozenset({"__future__", "ast", "hashlib", "pathlib", "typing"}),
    "demo3_run_request_gate": _WIDE,
    "demo3_run_request_imports": _SMALL,
    "demo3_run_request_packet": _WIDE,
    "demo3_run_request_ruling_builder": _WIDE,
}


def _targets(tree: ast.AST) -> list[tuple[str, int]]:
    """Every dotted import target of a module at any depth, with its relative level."""
    found: list[tuple[str, int]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found.extend((alias.name, 0) for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if module:
                found.append((module, node.level))
            for alias in node.names:
                if alias.name != "*":
                    dotted = module + "." + alias.name if module else alias.name
                    found.append((dotted, node.level))
    return found


def _module_paths(base: Path, parts: list[str]) -> list[Path]:
    """Every file that importing `parts` below `base` would run: modules and package inits."""
    found: list[Path] = []
    for end in range(1, len(parts) + 1):
        stem = base.joinpath(*parts[: end - 1], parts[end - 1])
        for candidate in (stem.parent / (stem.name + ".py"), stem / "__init__.py"):
            if candidate.is_file():
                found.append(candidate)
    return found


def _resolve(dotted: str, level: int, here: Path, repository_root: Path) -> list[Path]:
    parts = dotted.split(".")
    if level > 0:
        base = here.parent
        for _ in range(level - 1):
            base = base.parent
        return _module_paths(base, parts) if parts[0] else []
    if parts[0] == PACKAGE:
        # CR39-C7: resolve from `src/`, so that the package's own `__init__.py`, which runs on
        # every `hayes_verify.*` import and on a bare `hayes_verify` import, is in the closure.
        return _module_paths(repository_root / "src", parts)
    return _module_paths(repository_root / "tests", parts)


def _walk(root_file: Path, repository_root: Path) -> tuple[list[Path], frozenset[str]]:
    """The closure files in visit order and the tops that did not resolve to a walked file."""
    queue = [root_file]
    seen: list[Path] = []
    tops: set[str] = set()
    while queue:
        here = queue.pop(0)
        if here in seen:
            continue
        seen.append(here)
        tree = ast.parse(here.read_bytes().decode("utf-8"))
        for dotted, level in _targets(tree):
            reached = _resolve(dotted, level, here, repository_root)
            queue.extend(reached)
            top = dotted.split(".")[0]
            if level == 0 and top != PACKAGE:
                first = _resolve(top, 0, here, repository_root)
                if not first:
                    tops.add(top)
    return seen, frozenset(tops)


def closure_files(root_file: Path, repository_root: Path) -> list[Path]:
    """Every file reached from `root_file`, each once, the root first."""
    return _walk(root_file, repository_root)[0]


def closure_tops(root_file: Path, repository_root: Path) -> frozenset[str]:
    """The top-level names imported anywhere in the closure that are not walked files."""
    return _walk(root_file, repository_root)[1]


def dynamic_import_sites(root_file: Path, repository_root: Path) -> list[tuple[str, str]]:
    """`(file name, name)` for each reference to a dynamic-import name in any closure file."""
    sites: set[tuple[str, str]] = set()
    for path in closure_files(root_file, repository_root):
        tree = ast.parse(path.read_bytes().decode("utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and node.id in DYNAMIC_NAMES:
                sites.add((path.name, node.id))
            elif isinstance(node, ast.Attribute) and node.attr in DYNAMIC_NAMES:
                sites.add((path.name, node.attr))
    return sorted(sites)


def function_local_import_sites(root_file: Path, repository_root: Path) -> list[tuple[str, int]]:
    """`(file name, line)` for each import statement nested inside a function body."""
    sites: list[tuple[str, int]] = []
    for path in closure_files(root_file, repository_root):
        tree = ast.parse(path.read_bytes().decode("utf-8"))
        for func in ast.walk(tree):
            if isinstance(func, (ast.FunctionDef, ast.AsyncFunctionDef)):
                for node in ast.walk(func):
                    if isinstance(node, (ast.Import, ast.ImportFrom)):
                        sites.append((path.name, node.lineno))
    return sorted(set(sites))


def allowlist_problems(
    root_file: Path, allowed: frozenset[str], repository_root: Path
) -> list[str]:
    """One message per top outside `allowed`, per listed top not reached, per dynamic site."""
    tops = closure_tops(root_file, repository_root)
    problems: list[str] = []
    for top in sorted(tops - allowed):
        problems.append(f"{root_file.name}: import outside the allowlist: {top}")
    for top in sorted(allowed - tops):
        problems.append(f"{root_file.name}: allowlisted top not reached: {top}")
    for file_name, name in dynamic_import_sites(root_file, repository_root):
        problems.append(f"{root_file.name}: dynamic reference {name} in {file_name}")
    return problems


def builder_path(builder: str) -> Path:
    return REPO_ROOT / "tests" / (builder + ".py")


@pytest.mark.parametrize("builder", BUILDERS)
def test_the_phase_38_builders_import_closure_is_allowlisted(builder: str) -> None:
    path = builder_path(builder)
    assert path.is_file()
    assert builder in ALLOWED_TOPS_BY_BUILDER
    assert allowlist_problems(path, ALLOWED_TOPS_BY_BUILDER[builder], REPO_ROOT) == []
    assert closure_tops(path, REPO_ROOT) == ALLOWED_TOPS_BY_BUILDER[builder]
    assert dynamic_import_sites(path, REPO_ROOT) == []


def test_the_allowlist_holds_no_network_capable_top() -> None:
    assert tuple(sorted(ALLOWED_TOPS_BY_BUILDER)) == tuple(sorted(BUILDERS))
    union: set[str] = set()
    for builder, tops in ALLOWED_TOPS_BY_BUILDER.items():
        assert tops & NETWORK_CAPABLE_TOPS == frozenset(), builder
        union |= tops
    stdlib = set(sys.stdlib_module_names)
    assert {top for top in union if top not in stdlib} == THIRD_PARTY_TOPS


def test_the_closure_walk_is_not_vacuous() -> None:
    widest = max(
        (closure_files(builder_path(b), REPO_ROOT) for b in BUILDERS), key=len
    )
    assert len(widest) >= 20
    tests_dir = REPO_ROOT / "tests"
    source_dir = REPO_ROOT / "src" / PACKAGE
    assert any(path.parent == tests_dir for path in widest[1:])
    assert any(source_dir in path.parents for path in widest)
    assert any(
        function_local_import_sites(builder_path(b), REPO_ROOT) for b in BUILDERS
    )


IMP: Final[str] = "im" + "port "
FRM: Final[str] = "fr" + "om "
DYN: Final[str] = "__im" + "port__"
CLEAN_ALLOWED: Final[frozenset[str]] = frozenset({"json", "os", "re"})
PKG_DIR: Final[str] = "src/hayes_verify"


def plant_tree(
    base: Path,
    *,
    root_extra: str = "",
    sibling_extra: str = "",
    module_extra: str = "",
    extra_files: dict[str, str] | None = None,
) -> tuple[Path, frozenset[str]]:
    """A repository-shaped tree under `base`; returns the root file and the clean allowlist."""
    files = {
        "tests/planted_root.py": (
            f"{IMP}json\n{FRM}planted_sibling {IMP}helper\n"
            f"{FRM}hayes_verify {IMP}planted_module\n" + root_extra
        ),
        "tests/planted_sibling.py": f"{IMP}os\n\n\ndef helper():\n    return 1\n" + sibling_extra,
        f"{PKG_DIR}/planted_module.py": f"{IMP}re\n" + module_extra,
    }
    files.update(extra_files or {})
    for relative, text in files.items():
        target = base / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(text.encode("utf-8"))
    return base / "tests" / "planted_root.py", CLEAN_ALLOWED


PLANT_FORMS: Final[dict[str, tuple[dict[str, object], str]]] = {
    "unlisted_network_head": ({"root_extra": IMP + "urllib3\n"}, "urllib3"),
    "function_local_in_sibling": (
        {"sibling_extra": "\n\ndef late():\n    " + IMP + "ctypes\n"},
        "ctypes",
    ),
    "dynamic_in_sibling": ({"sibling_extra": "\n" + DYN + '("sock' + 'et")\n'}, "__import__"),
    "hayes_side_module": ({"module_extra": IMP + "xmlrpc.client\n"}, "xmlrpc"),
    "relative_sibling": (
        {
            "sibling_extra": FRM + ". " + IMP + "planted_rel\n",
            "extra_files": {"tests/planted_rel.py": IMP + "multiprocessing\n"},
        },
        "multiprocessing",
    ),
    "new_third_party_top": ({"root_extra": FRM + "aiohttp.client " + IMP + "x\n"}, "aiohttp"),
    "package_directory": (
        {
            "module_extra": FRM + "hayes_verify " + IMP + "planted_pkg\n",
            "extra_files": {f"{PKG_DIR}/planted_pkg/__init__.py": IMP + "socket\n"},
        },
        "socket",
    ),
    "relative_level_two": (
        {
            "module_extra": FRM + "hayes_verify " + IMP + "planted_pkg2\n",
            "extra_files": {
                f"{PKG_DIR}/planted_pkg2/__init__.py": FRM + ". " + IMP + "inner\n",
                f"{PKG_DIR}/planted_pkg2/inner.py": FRM + ".. " + IMP + "planted_up\n",
                f"{PKG_DIR}/planted_up.py": IMP + "ssl\n",
            },
        },
        "ssl",
    ),
    "aliased_dynamic_reference": ({"sibling_extra": "\nfn = " + DYN + "\n"}, "__import__"),
    "aliased_importlib": (
        {"root_extra": FRM + "importlib " + IMP + "import_module as q\n"},
        "importlib",
    ),
    # CR39-C7
    "package_init": ({"extra_files": {f"{PKG_DIR}/__init__.py": IMP + "socket\n"}}, "socket"),
}


def test_a_clean_planted_tree_is_not_reported(tmp_path: Path) -> None:
    root, allowed = plant_tree(tmp_path)
    assert closure_tops(root, tmp_path) == CLEAN_ALLOWED
    assert len(closure_files(root, tmp_path)) == 3
    assert allowlist_problems(root, allowed, tmp_path) == []


@pytest.mark.parametrize("form", sorted(PLANT_FORMS))
def test_a_planted_import_outside_the_allowlist_is_refused(form: str, tmp_path: Path) -> None:
    kwargs, expected = PLANT_FORMS[form]
    root, allowed = plant_tree(tmp_path, **kwargs)  # type: ignore[arg-type]
    problems = allowlist_problems(root, allowed, tmp_path)
    assert problems != []
    assert any(expected in message for message in problems), (form, problems)


def test_the_allowlist_comparison_is_load_bearing(tmp_path: Path, monkeypatch) -> None:
    kwargs, expected = PLANT_FORMS["unlisted_network_head"]
    root, allowed = plant_tree(tmp_path, **kwargs)  # type: ignore[arg-type]
    module = sys.modules[__name__]
    assert any(expected in m for m in module.allowlist_problems(root, allowed, tmp_path))
    source = inspect.getsource(allowlist_problems)
    limb = "tops - allowed"
    assert source.count(limb) == 1
    namespace = dict(vars(module))
    exec(source.replace(limb, "frozenset()"), namespace)  # noqa: S102
    monkeypatch.setattr(module, "allowlist_problems", namespace["allowlist_problems"])
    blind = module.allowlist_problems(root, allowed, tmp_path)
    assert not any(expected in message for message in blind), blind
    monkeypatch.undo()
    restored = module.allowlist_problems(root, allowed, tmp_path)
    assert any(expected in message for message in restored), restored


# ---------------------------------------------------------------------------------------------
# Review fix CR39-C7 (39-REVIEW.md): the package's own init file is part of every closure.
# ---------------------------------------------------------------------------------------------

PACKAGE_INIT: Final[str] = f"{PKG_DIR}/__init__.py"


def test_the_package_init_is_walked_and_a_network_import_in_it_is_refused(
    tmp_path: Path,
) -> None:
    # The reviewer's input: the init file imports two network heads; nothing else is planted.
    text = IMP + "socket\n" + IMP + "urllib.request\n"
    root, allowed = plant_tree(tmp_path, extra_files={PACKAGE_INIT: text})
    files = [path.relative_to(tmp_path).as_posix() for path in closure_files(root, tmp_path)]
    assert PACKAGE_INIT in files
    assert len(files) == 4
    assert closure_tops(root, tmp_path) == CLEAN_ALLOWED | {"socket", "urllib"}
    assert allowlist_problems(root, allowed, tmp_path) == [
        "planted_root.py: import outside the allowlist: socket",
        "planted_root.py: import outside the allowlist: urllib",
    ]


@pytest.mark.parametrize("form", ["module_of_the_package", "bare_package", "dynamic_reference"])
def test_the_package_init_is_reached_by_every_way_of_importing_the_package(
    form: str, tmp_path: Path
) -> None:
    files = {
        "tests/planted_root.py": IMP + "json\n",
        f"{PKG_DIR}/planted_module.py": "",
        PACKAGE_INIT: IMP + "ssl\n",
    }
    expected = "planted_root.py: import outside the allowlist: ssl"
    if form == "module_of_the_package":
        files["tests/planted_root.py"] += IMP + "hayes_verify.planted_module\n"
    elif form == "bare_package":
        files["tests/planted_root.py"] += IMP + "hayes_verify\n"
    else:
        files["tests/planted_root.py"] += IMP + "hayes_verify\n"
        files[PACKAGE_INIT] = "fn = " + DYN + "\n"
        expected = "planted_root.py: dynamic reference __import__ in __init__.py"
    for relative, text in files.items():
        target = tmp_path / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(text.encode("utf-8"))
    root = tmp_path / "tests" / "planted_root.py"
    assert tmp_path / PACKAGE_INIT in closure_files(root, tmp_path)
    assert allowlist_problems(root, frozenset({"json"}), tmp_path) == [expected]


def test_the_real_package_init_is_in_every_real_closure_that_reaches_the_package() -> None:
    init = REPO_ROOT / "src" / PACKAGE / "__init__.py"
    assert init.is_file()
    source_dir = REPO_ROOT / "src" / PACKAGE
    reaching = 0
    for builder in BUILDERS:
        files = closure_files(builder_path(builder), REPO_ROOT)
        if any(source_dir in path.parents for path in files):
            reaching += 1
            assert init in files, builder
    assert reaching >= 1


def test_the_package_init_resolution_is_load_bearing(tmp_path: Path, monkeypatch) -> None:
    kwargs, expected = PLANT_FORMS["package_init"]
    root, allowed = plant_tree(tmp_path, **kwargs)  # type: ignore[arg-type]
    module = sys.modules[__name__]
    message = f"planted_root.py: import outside the allowlist: {expected}"
    assert message in module.allowlist_problems(root, allowed, tmp_path)
    source = inspect.getsource(_resolve)
    limb = '_module_paths(repository_root / "src", parts)'
    assert source.count(limb) == 1
    namespace = dict(vars(module))
    # The limb as it stood before the fix: resolve below the package directory.
    before = "_module_paths(repository_root / 'src' / PACKAGE, parts[1:])"
    exec(source.replace(limb, before), namespace)  # noqa: S102
    monkeypatch.setattr(module, "_resolve", namespace["_resolve"])
    assert module.allowlist_problems(root, allowed, tmp_path) == []
    monkeypatch.undo()
    assert message in module.allowlist_problems(root, allowed, tmp_path)
