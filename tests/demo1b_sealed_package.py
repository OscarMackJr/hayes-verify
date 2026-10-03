"""Sealed-package helper for the DEMO-1B certifying replay (32-01, D32-01, D32-03, P32-H4).

Not a test file itself -- its name puts it on the D30-07 demo1b surface, so it must reach no
network-capable module. It imports only `ast`, `hashlib`, `json`, `pathlib` and `typing`.

It holds the sealed run directory's path (built from fragments, in this one place only), the
absence predicate and the one pinned skip reason, digest helpers, and three pure source checks:

- `skip_site_problems`: a skip is admitted in exactly one form (D32-01);
- `leak_scope_problems`: retained content cannot reach a printout through an explicit route
  (rule L1), through the sealed directory held outside a named reader (rule L2), or through a
  parse, decode or key-access exception (rule L3). It is structural, not taint tracking: what it
  does not see is carried as threat T-32-76.

The helper itself holds no `assert` statement and no `print`, and it never parses or decodes a
retained body, so the leak-scope check applied to this very module reads `[]`.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_package_replay.py
"""

from __future__ import annotations

import ast
import hashlib
import json
from pathlib import Path
from typing import Final

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

SEALED_RUN_DIRECTORY: Final[Path] = REPO_ROOT.joinpath(
    "evidence", "demo1a_runs", "demo1b" + "-riskmvp" + "-42aa362c7698"
)

SEALED_PACKAGE_SHA256: Final[str] = (
    "7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e"
)

PACKAGE_ABSENT_SKIP_REASON: Final[str] = (
    "DEMO-1B sealed package absent: the replay proof was not performed on this tree (D32-01). "
    "This is a skip, not a pass."
)

LEAK_SAFE_NAMES: Final[frozenset[str]] = frozenset(
    {
        "artifact_id",
        "key",
        "pointer",
        "stage",
        "kind",
        "field",
        "count",
        "expected_count",
        "file_name",
    }
)

SEALED_READERS: Final[frozenset[str]] = frozenset(
    {
        "package_is_absent",
        "replay_run_directory",
        "retained_inventory",
        "build_packet_from_run_directory",
        "sealed_body_sweep_problems",
    }
)

_SEALED_NAME: Final[str] = "SEALED_RUN_DIRECTORY"
_LOADER_NAMES: Final[frozenset[str]] = frozenset({"loads", "decode", "b64decode", "int"})
_BANNED_SKIP_NAMES: Final[frozenset[str]] = frozenset(
    {"skip", "skipif", "importorskip", "xfail", "skip_test", "SkipTest", "Skipped"}
)
_SKIP_EXCEPTION_SUFFIXES: Final[tuple[str, ...]] = ("Skip", "SkipTest", "Skipped")
_MODULE_MARK_NAME: Final[str] = "pytestmark"
_RETAINED_DIRNAME: Final[str] = "retained_responses"

_SANCTIONED_SKIP_SOURCE: Final[str] = (
    "if sealed.package_is_absent(sealed.SEALED_RUN_DIRECTORY):\n"
    "    pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)\n"
)


class SealedPackageMalformedError(ValueError):
    """The sealed run directory is present but is not a well-formed retained set."""


def package_is_absent(run_directory: Path) -> bool:
    """True only for a path that does not exist and is not a (dangling) link. A present empty
    directory, a directory with only a package file, a plain file and a link are all present."""
    return not run_directory.exists() and not run_directory.is_symlink()


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_json(document: object) -> str:
    return json.dumps(document, indent=2, sort_keys=True) + "\n"


def retained_inventory(run_directory: Path) -> list[dict]:
    """One `{artifact_id, json_sha256, body_sha256}` per retained artifact, sorted by id. Raises
    `SealedPackageMalformedError` unless the ids are contiguous from `RESP-0001` and each has
    exactly one `.json` and one `.body` and nothing else sits in the directory."""
    directory = Path(run_directory) / _RETAINED_DIRNAME
    if not directory.is_dir():
        raise SealedPackageMalformedError("retained set directory is missing")
    json_ids: set[str] = set()
    body_ids: set[str] = set()
    for path in directory.iterdir():
        stem, suffix = path.stem, path.suffix
        if not path.is_file() or not _is_artifact_stem(stem):
            raise SealedPackageMalformedError("retained set holds an unexpected entry")
        if suffix == ".json":
            json_ids.add(stem)
        elif suffix == ".body":
            body_ids.add(stem)
        else:
            raise SealedPackageMalformedError("retained set holds an unexpected entry")
    if not json_ids or json_ids != body_ids:
        raise SealedPackageMalformedError("retained set json and body files do not pair")
    ordered = sorted(json_ids)
    if ordered != [f"RESP-{index:04d}" for index in range(1, len(ordered) + 1)]:
        raise SealedPackageMalformedError("retained set is not contiguous from RESP-0001")
    return [
        {
            "artifact_id": artifact_id,
            "json_sha256": sha256_hex((directory / f"{artifact_id}.json").read_bytes()),
            "body_sha256": sha256_hex((directory / f"{artifact_id}.body").read_bytes()),
        }
        for artifact_id in ordered
    ]


def _is_artifact_stem(stem: str) -> bool:
    digits = stem[5:]
    return len(stem) == 9 and stem.startswith("RESP-") and digits.isascii() and digits.isdigit()


def _callee_last_name(call: ast.Call) -> str | None:
    if isinstance(call.func, ast.Name):
        return call.func.id
    if isinstance(call.func, ast.Attribute):
        return call.func.attr
    return None


def _is_pytest_attribute(node: ast.AST, attribute: str) -> bool:
    return (
        isinstance(node, ast.Attribute)
        and node.attr == attribute
        and isinstance(node.value, ast.Name)
        and node.value.id == "pytest"
    )


def _docstring_constant_ids(tree: ast.AST) -> set[int]:
    ids: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(
            node, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef
        ) and node.body:
            first = node.body[0]
            if (
                isinstance(first, ast.Expr)
                and isinstance(first.value, ast.Constant)
                and isinstance(first.value.value, str)
            ):
                ids.add(id(first.value))
    return ids


def _is_getattr_on_pytest(call: ast.Call) -> bool:
    """`getattr(pytest, X)` unless X is a string literal that is not a banned skip name."""
    if not (isinstance(call.func, ast.Name) and call.func.id == "getattr"):
        return False
    if not (call.args and isinstance(call.args[0], ast.Name) and call.args[0].id == "pytest"):
        return False
    if len(call.args) < 2:
        return True
    name = call.args[1]
    literal = isinstance(name, ast.Constant) and isinstance(name.value, str)
    return not literal or name.value in _BANNED_SKIP_NAMES  # type: ignore[attr-defined]


def _function_returns(function: ast.FunctionDef | ast.AsyncFunctionDef) -> list[ast.Return]:
    """Every `return` of `function` itself, not of a function nested inside it."""
    found: list[ast.Return] = []
    pending: list[ast.AST] = list(function.body)
    while pending:
        node = pending.pop()
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.Lambda | ast.ClassDef):
            continue
        if isinstance(node, ast.Return):
            found.append(node)
        pending.extend(ast.iter_child_nodes(node))
    return found


def _early_return_problems(tree: ast.AST) -> list[str]:
    """In a function that references the sealed directory or calls a sealed reader, any `return`
    other than a final top-level statement lets the function pass without the package (D32-01)."""
    problems: list[str] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
            continue
        names = {inner.id for inner in ast.walk(node) if isinstance(inner, ast.Name)} | {
            inner.attr for inner in ast.walk(node) if isinstance(inner, ast.Attribute)
        }
        if _SEALED_NAME not in names and not names & SEALED_READERS:
            continue
        final = node.body[-1] if node.body else None
        problems.extend(
            f"line {statement.lineno}: early return in {node.name}"
            for statement in _function_returns(node)
            if statement is not final
        )
    return problems


def skip_site_problems(source: str) -> list[str]:
    """Pure AST. A skip is admitted only as the first non-docstring statement of a module-level
    function, exactly `if sealed.package_is_absent(sealed.SEALED_RUN_DIRECTORY):` with the sole
    body statement `pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)`. Any other `skip`, `skipif`,
    `importorskip`, `xfail`, `mark.skip`, `SkipTest`, `Skipped`, raise of a name ending `Skip`,
    `getattr(pytest, ...)` with other than a harmless literal, module-level `pytestmark`, or
    `return` other than a function's final statement in a function that touches the sealed
    package, is a problem."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ["unparseable source"]
    canonical = ast.dump(ast.parse(_SANCTIONED_SKIP_SOURCE).body[0])
    sanctioned: set[int] = set()
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
            continue
        statements = list(node.body)
        if (
            statements
            and isinstance(statements[0], ast.Expr)
            and isinstance(statements[0].value, ast.Constant)
            and isinstance(statements[0].value.value, str)
        ):
            statements = statements[1:]
        if statements and ast.dump(statements[0]) == canonical:
            for inner in ast.walk(statements[0]):
                sanctioned.add(id(inner))
    problems: list[str] = []
    problems.extend(_early_return_problems(tree))
    for node in ast.walk(tree):
        if id(node) in sanctioned:
            continue
        if isinstance(node, ast.Raise) and node.exc is not None:
            raised = node.exc.func if isinstance(node.exc, ast.Call) else node.exc
            raised_name = (
                raised.id
                if isinstance(raised, ast.Name)
                else raised.attr
                if isinstance(raised, ast.Attribute)
                else ""
            )
            if raised_name.endswith(_SKIP_EXCEPTION_SUFFIXES):
                problems.append(f"line {node.lineno}: raise of a skip exception {raised_name}")
        elif isinstance(node, ast.Call) and _is_getattr_on_pytest(node):
            problems.append(f"line {node.lineno}: getattr on pytest")
        if isinstance(node, ast.Attribute) and node.attr in _BANNED_SKIP_NAMES:
            problems.append(f"line {node.lineno}: skip form .{node.attr}")
        elif isinstance(node, ast.Name) and node.id in _BANNED_SKIP_NAMES:
            problems.append(f"line {node.lineno}: skip form {node.id}")
        elif isinstance(node, ast.alias) and node.name in _BANNED_SKIP_NAMES:
            problems.append(f"skip form imported: {node.name}")
        elif isinstance(node, ast.Name) and node.id == _MODULE_MARK_NAME:
            problems.append(f"line {node.lineno}: module mark")
    return problems


def _governed_roots(tree: ast.Module, governed_functions: frozenset[str] | None) -> list[ast.AST]:
    if governed_functions is None:
        return [tree]
    return [
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
        and node.name in governed_functions
    ]


def _safe_part(node: ast.AST) -> bool:
    """A message part that is a string constant, or a bare Name in `LEAK_SAFE_NAMES`."""
    if isinstance(node, ast.Constant):
        return isinstance(node.value, str)
    return isinstance(node, ast.Name) and node.id in LEAK_SAFE_NAMES


def _safe_message(node: ast.AST) -> bool:
    """A raise argument: a string constant, an f-string, or a `+` concatenation, whose
    interpolated or added expressions are bare Names in `LEAK_SAFE_NAMES`."""
    if isinstance(node, ast.Constant):
        return isinstance(node.value, str)
    if isinstance(node, ast.JoinedStr):
        return all(
            _safe_part(part.value) if isinstance(part, ast.FormattedValue) else True
            for part in node.values
        )
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return all(
            _safe_message(side) or _safe_part(side) for side in (node.left, node.right)
        )
    return False


def _is_wrapper_handler(handler: ast.ExceptHandler) -> bool:
    """`except Exception:` whose body is one `raise` of a call with only string-constant
    arguments, `from None`."""
    if not (isinstance(handler.type, ast.Name) and handler.type.id == "Exception"):
        return False
    if len(handler.body) != 1 or not isinstance(handler.body[0], ast.Raise):
        return False
    raised = handler.body[0]
    if not isinstance(raised.exc, ast.Call):
        return False
    arguments = [*raised.exc.args, *(keyword.value for keyword in raised.exc.keywords)]
    constant_only = all(
        isinstance(argument, ast.Constant) and isinstance(argument.value, str)
        for argument in arguments
    )
    from_none = isinstance(raised.cause, ast.Constant) and raised.cause.value is None
    return constant_only and from_none


def _inside_wrapper(node: ast.AST, parents: dict[int, ast.AST]) -> bool:
    child = node
    ancestor = parents.get(id(node))
    while ancestor is not None:
        if (
            isinstance(ancestor, ast.Try)
            and any(child is statement for statement in ancestor.body)
            and any(_is_wrapper_handler(handler) for handler in ancestor.handlers)
        ):
            return True
        child = ancestor
        ancestor = parents.get(id(ancestor))
    return False


def _enclosing_scope(node: ast.AST, parents: dict[int, ast.AST]) -> ast.AST | None:
    ancestor = parents.get(id(node))
    while ancestor is not None:
        if isinstance(ancestor, ast.FunctionDef | ast.AsyncFunctionDef | ast.Module):
            return ancestor
        ancestor = parents.get(id(ancestor))
    return None


def _parsed_names(scope: ast.AST) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(scope):
        if (
            isinstance(node, ast.Assign)
            and isinstance(node.value, ast.Call)
            and _callee_last_name(node.value) in _LOADER_NAMES
        ):
            names.update(target.id for target in node.targets if isinstance(target, ast.Name))
    return names


def _folded_constant(node: ast.AST) -> str | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left, right = _folded_constant(node.left), _folded_constant(node.right)
        if left is not None and right is not None:
            return left + right
    return None


def _explicit_route_problems(root: ast.AST) -> list[str]:
    """Rule L1: no `assert`, `pytest.fail`, `print`, and every raised call carries only safe
    message parts."""
    problems: list[str] = []
    for node in ast.walk(root):
        if isinstance(node, ast.Assert):
            problems.append(f"L1 line {node.lineno}: assert statement in governed code")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "print":
                problems.append(f"L1 line {node.lineno}: print call in governed code")
            elif _is_pytest_attribute(node.func, "fail"):
                problems.append(f"L1 line {node.lineno}: pytest.fail call in governed code")
        elif isinstance(node, ast.Raise) and isinstance(node.exc, ast.Call):
            arguments = [*node.exc.args, *(keyword.value for keyword in node.exc.keywords)]
            if not all(_safe_message(argument) for argument in arguments):
                problems.append(f"L1 line {node.lineno}: raise message carries an unsafe part")
    return problems


def _parse_route_problems(root: ast.AST, parents: dict[int, ast.AST]) -> list[str]:
    """Rule L3: a parse, decode or key access of a parsed body sits inside the wrapper, and no
    handler re-raises, raises the caught name or chains a cause other than `None`."""
    problems: list[str] = []
    for node in ast.walk(root):
        if isinstance(node, ast.Call) and _callee_last_name(node) in _LOADER_NAMES:
            if not _inside_wrapper(node, parents):
                problems.append(f"L3 line {node.lineno}: parse call outside the wrapper")
        elif isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name):
            scope = _enclosing_scope(node, parents)
            bound = _parsed_names(scope) if scope is not None else set()
            if node.value.id in bound and not _inside_wrapper(node, parents):
                problems.append(f"L3 line {node.lineno}: parsed key access outside the wrapper")
        elif isinstance(node, ast.ExceptHandler):
            for inner in (n for statement in node.body for n in ast.walk(statement)):
                if not isinstance(inner, ast.Raise):
                    continue
                if inner.exc is None:
                    problems.append(f"L3 line {inner.lineno}: bare re-raise in a handler")
                elif (
                    isinstance(inner.exc, ast.Name)
                    and node.name is not None
                    and inner.exc.id == node.name
                ):
                    problems.append(f"L3 line {inner.lineno}: handler raises the caught name")
                if inner.cause is not None and not (
                    isinstance(inner.cause, ast.Constant) and inner.cause.value is None
                ):
                    problems.append(f"L3 line {inner.lineno}: handler chains a cause")
    return problems


def _sealed_reach_problems(tree: ast.Module, parents: dict[int, ast.AST]) -> list[str]:
    """Rule L2a: the sealed name is loaded only as a comparison operand or a direct argument of
    a named reader. An assignment alias is rule L2b's, not reported twice."""
    problems: list[str] = []
    for node in ast.walk(tree):
        is_name = isinstance(node, ast.Name) and node.id == _SEALED_NAME
        is_attribute = isinstance(node, ast.Attribute) and node.attr == _SEALED_NAME
        if not (is_name or is_attribute):
            continue
        if isinstance(node.ctx, ast.Store):
            continue
        parent = parents.get(id(node))
        if isinstance(parent, ast.Compare):
            continue
        if isinstance(parent, ast.Assign | ast.AnnAssign) and parent.value is node:
            continue
        if (
            isinstance(parent, ast.Call)
            and any(argument is node for argument in parent.args)
            and _callee_last_name(parent) in SEALED_READERS
        ):
            continue
        problems.append(f"L2a line {node.lineno}: sealed directory held outside a named reader")
    return problems


def _sealed_alias_problems(tree: ast.Module, parents: dict[int, ast.AST]) -> list[str]:
    """Rule L2b: the sealed name is never imported by name, assigned to another name, or fetched
    by `getattr`."""
    problems: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            if any(alias.name == _SEALED_NAME for alias in node.names):
                problems.append(f"L2b line {node.lineno}: sealed directory imported by name")
        elif isinstance(node, ast.Assign | ast.AnnAssign):
            value = node.value
            holds = (isinstance(value, ast.Name) and value.id == _SEALED_NAME) or (
                isinstance(value, ast.Attribute) and value.attr == _SEALED_NAME
            )
            if holds:
                problems.append(f"L2b line {node.lineno}: sealed directory assigned to a name")
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "getattr"
            and len(node.args) >= 2
            and _folded_constant(node.args[1]) == _SEALED_NAME
        ):
            problems.append(f"L2b line {node.lineno}: sealed directory fetched by getattr")
    return problems


def _rebuilt_path_problems(tree: ast.Module) -> list[str]:
    """Rule L2c: outside the sealed helper, no non-docstring string constant carries the sealed
    path's directory segment."""
    docstrings = _docstring_constant_ids(tree)
    return [
        f"L2c line {node.lineno}: string constant rebuilds the sealed path"
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and id(node) not in docstrings
        and "demo1a" + "_runs" in node.value
    ]


def leak_scope_problems(
    source: str, *, governed_functions: frozenset[str] | None, is_sealed_helper: bool = False
) -> list[str]:
    """Pure AST. Rules L1 and L3 over governed code (the whole module when `governed_functions`
    is None, else the named module-level functions); rule L2 over the whole source."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ["unparseable source"]
    parents = {
        id(child): parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)
    }
    problems: list[str] = []
    for root in _governed_roots(tree, governed_functions):
        problems.extend(_explicit_route_problems(root))
        problems.extend(_parse_route_problems(root, parents))
    problems.extend(_sealed_reach_problems(tree, parents))
    problems.extend(_sealed_alias_problems(tree, parents))
    if not is_sealed_helper:
        problems.extend(_rebuilt_path_problems(tree))
    return problems
