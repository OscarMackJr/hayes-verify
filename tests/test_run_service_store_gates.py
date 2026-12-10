"""D42-08 / SC3: the run-service store offers no delete and no overwrite, and stays network-free.

* `test_the_store_offers_no_delete_and_no_overwrite` is the SC3 AST gate in the R42-01 shape
  (developer ruling "One gated unlink site"): exactly one unlink call in the store, spelled
  `os.unlink(<parameter>)` inside `_remove_temporary`, whose one caller passes the second element
  of `tempfile.mkstemp`'s return; no remove, rmtree, replace, rename, truncate, write_bytes,
  write_text or fdopen call; no open in a writing mode. A clean synthetic store passes it and each
  of fifteen planted controls turns it red. Review ruling WR42-03 adds four more planted controls,
  each red: `globals()['_remove_temporary'](...)`, `getattr(os, 'unlink')(...)`, an aliased
  `os.unlink`, and `os.ftruncate`. Round-2 ruling R2-WR42-02 adds two more, each red:
  `from os import unlink as kill` and `os.renames`; twenty-one planted controls in all.
  Round-3 ruling R3-WR42-01/04 (Q1) adds the os attribute allowlist and eleven more, each red.
  R3-WR42-02 (Q2, clarified Q4) adds the literal-lookup rule with exact names and nine more.
  Round-4 ruling R4 Q1 (clarified Q2) adds three rules and fourteen more, each red: `from os
  import` only allowlisted names; no attribute or `from`-import named `os` or `_os`; and a
  namespace bound once, directly, and used only as a subscript value, with no method taken.
  A namespace call with an argument (`vars(x)`, `locals(x)`, another object's `__dict__`) fails.
  Round-5 ruling R5 Q1 "Close them, test-only" adds six more, each red: a literal `getattr` or
  namespace key of `os` or `_os` fails, and `import os.<sub>` binds `os` under the allowlist.
  R5-WR42-03 adds plants for rule (c)'s binding-count and fall-through refusals.
  Re-verification ruling Q1 "Allowlist, test-only" gives tempfile (`{mkstemp}`) and pathlib
  (`{Path}`) the os allowlist: an attribute, a literal `getattr` key and a `from`-import (star
  included) off the list fail, and a bound name is loaded only as an attribute's value or a
  literal-key `getattr` first argument; attributes named `os`/`_os` are left to rule (b).
  Ruling Q2 adds (f): a literal namespace or `getattr` key `tempfile` or `pathlib` fails.
  Fifteen more planted controls, each red.
  Round-6 ruling "Close all 3 test-only" adds rule (g): the store imports only at module level,
  and any import in a class or function body fails, allowlisted names included, checked by its
  own entry point `module_level_import_problems`. It also adds the exact name `open`, and eight
  more planted controls, each red.
* Accepted limit (T-42-52, developer ruling R4 Q1 "Close plain forms, accept the rest"): this
  gate is a static check of plain and plausible-by-accident forms. Deliberate obfuscation inside
  the store (runtime rebinding of dispatch tuples, match-capture or default-parameter shadowing,
  module `__getattr__`, block-bound public aliases, a starred `getattr` argument, a renamed
  builtin `open` or `Path.open`) is beyond its reach and is guarded by code review.
* The store's closure is exactly `STORE_TOPS` with no dynamic or I/O call site, and its own
  first-party imports are exactly `STORE_FIRST_PARTY`.
* The store is a member of the `run_service_*` network sweep, reads no clock, spells no Phase 15
  discovery token and no control outcome token, and discovers no root from the module location,
  the working directory or the environment (D42-04, T-1-28).
* `import_closure`, `network_reach_problems`, `clock_reads`, `discovery_token_hits` and
  `outcome_token_hits` are imported, as are `closure_problems` and `first_party_imports` from the
  chain gates file; none is copied. Every planted text is assembled from fragments.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_store_gates.py
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path
from typing import Final

import pytest
from test_aa4_launcher_purity import import_closure
from test_demo2_layer_confinement import DISCOVERY_TOKENS, network_reach_problems
from test_run_service_authorization import clock_reads
from test_run_service_chain_gates import closure_problems, first_party_imports
from test_run_service_gates import discovery_token_hits, outcome_token_hits

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src" / "hayes_verify"
STORE_MODULE = SRC / "run_service_store.py"
STORE_MODULE_NAME = "hayes_verify.run_service_store"

STORE_TOPS: Final[frozenset[str]] = frozenset(
    {
        "__future__",
        "datetime",
        "hashlib",
        "hayes_verify",
        "json",
        "os",
        "pathlib",
        "re",
        "tempfile",
        "typing",
    }
)
STORE_FIRST_PARTY: Final[frozenset[str]] = frozenset(
    {
        "hayes_verify.run_service_chain",
        "hayes_verify.run_service_lifecycle",
        "hayes_verify.run_service_request",
    }
)
BANNED_CALLS: Final[frozenset[str]] = frozenset(
    {
        "remove",
        "removedirs",
        "rmdir",
        "rmtree",
        "replace",
        "rename",
        "rename" + "s",
        "truncate",
        "f" + "truncate",
        "write_bytes",
        "write_text",
        "fdopen",
    }
)
_UNLINK: Final[str] = "un" + "link"
_REMOVE_TEMPORARY: Final[str] = "_remove_" + "temporary"
# R72-E1, D72-01, 72-02: the two functions allowed to call `_remove_temporary`, once each.
REMOVE_TEMPORARY_CALLERS: Final[frozenset[str]] = frozenset(
    {"_publish_exclusive", "publish_v67_consumption_record"}
)
_OPEN: Final[str] = "op" + "en"
# WR42-03: a name looked up by string through a namespace or `getattr` is judged by these parts.
MUTATING_NAME_PARTS: Final[tuple[str, ...]] = (
    "un" + "link",
    "re" + "move",
    "re" + "name",
    "re" + "place",
    "rm" + "tree",
    "rm" + "dir",
    "trun" + "cate",
)
NAMESPACE_CALLS: Final[frozenset[str]] = frozenset({"globals", "vars", "locals"})
# R2-WR42-02: `from os import <mutating name> [as alias]` and the same from `shutil`.
MUTATING_IMPORT_MODULES: Final[tuple[str, ...]] = ("os", "shu" + "til")
# Read by `mutating_import_problems`; only `test_the_mutating_import_rule_is_load_bearing`
# clears it, in memory, through the `monkeypatch` fixture.
MUTATING_IMPORT_RULE_ARMED = True
# R3-WR42-01/04 (ruling Q1): the only attributes the store may take of a name bound to `os`.
OS_ATTRIBUTE_ALLOWLIST: Final[frozenset[str]] = frozenset(
    {"un" + "link", "path", "link", "lstat", "fsync", "close", "write"}
)
# Read by `os_attribute_problems`; only `test_the_os_allowlist_rule_is_load_bearing` clears it,
# in memory, through the `monkeypatch` fixture.
OS_ATTRIBUTE_RULE_ARMED = True
# R3-WR42-02 (ruling Q2, clarified Q4 "Exact names"): a looked-up or dispatched name fails only
# when it equals one of these exactly.
# R6-WR42-03 (round-6 ruling): "'open' joins the literal getattr exact-name list".
EXACT_MUTATING_NAMES: Final[frozenset[str]] = BANNED_CALLS | {_UNLINK, _REMOVE_TEMPORARY, _OPEN}
_LOOKUP_FUNCTIONS: Final[frozenset[str]] = NAMESPACE_CALLS | {"getattr"}
# Read by `literal_lookup_problems`; only `test_the_literal_lookup_rule_is_load_bearing` clears it,
# in memory, through the `monkeypatch` fixture.
LITERAL_LOOKUP_RULE_ARMED = True
# R4 (ruling R4 Q1, clarified Q2). Each flag is read by one rule; only
# `test_the_round_four_rules_are_load_bearing` clears them, in memory, through `monkeypatch`.
FROM_OS_IMPORT_RULE_ARMED = True  # (a) `from os import` only OS_ATTRIBUTE_ALLOWLIST names
OS_REEXPORT_RULE_ARMED = True  # (b) no attribute or `from`-import named `os` or `_os`
NAMESPACE_BINDING_RULE_ARMED = True  # (c) one direct binding, subscript use only
# D50-11 R5-IN42-03, kept under R50-25: a name bound more than once is reported once. Only
# `test_the_namespace_scope_rule_is_load_bearing` clears it, in memory, through `monkeypatch`;
# cleared, every binding reports, as at P0
NAMESPACE_REPORT_ONCE_ARMED: Final = True
# R50-26: a namespace call bound in a class body is reported, whatever the target. Only
# `test_the_namespace_scope_rule_is_load_bearing` clears it, in memory, through `monkeypatch`
NAMESPACE_CLASS_BODY_RULE_ARMED: Final = True
# R5 (ruling R5 Q1). Each flag is read by one rule; only
# `test_the_round_five_rules_are_load_bearing` clears them, in memory, through `monkeypatch`.
OS_LOOKUP_KEY_RULE_ARMED = True  # (b) no literal `getattr` or namespace key `os` or `_os`
OS_DOTTED_IMPORT_RULE_ARMED = True  # `import os.<sub>` binds `os`; the os allowlist applies
# Re-verification ruling Q1 "Allowlist, test-only": the only attributes the store may take of a
# name bound to `tempfile` or `pathlib`, the same allowlist os has (R3 Q1).
TEMPFILE_ATTRIBUTE_ALLOWLIST: Final[frozenset[str]] = frozenset({"mkstemp"})
PATHLIB_ATTRIBUTE_ALLOWLIST: Final[frozenset[str]] = frozenset({"Path"})
MODULE_ATTRIBUTE_ALLOWLISTS: Final[dict[str, frozenset[str]]] = {
    "tempfile": TEMPFILE_ATTRIBUTE_ALLOWLIST,
    "pathlib": PATHLIB_ATTRIBUTE_ALLOWLIST,
}
# Each flag is read by one rule; only `test_the_module_allowlist_rules_are_load_bearing` clears
# them, in memory, through the `monkeypatch` fixture.
MODULE_ATTRIBUTE_RULE_ARMED = True  # (d1) attribute of a bound name off its allowlist
MODULE_GETATTR_KEY_RULE_ARMED = True  # (d2) literal `getattr` key on a bound name off its list
MODULE_LOADED_RULE_ARMED = True  # (d3) bound name loaded other than as an attribute's value
MODULE_FROM_IMPORT_RULE_ARMED = True  # (e) `from tempfile/pathlib import` off the list, or `*`
MODULE_LOOKUP_KEY_RULE_ARMED = True  # (f) literal namespace or `getattr` key tempfile/pathlib
# Round-6 ruling "Close all 3 test-only, then close (Recommended)", rule (g): the store imports
# only at module level. Read by `module_level_import_problems`; only
# `test_the_round_six_rules_are_load_bearing` clears it, in memory, through the `monkeypatch`
# fixture.
MODULE_LEVEL_IMPORT_RULE_ARMED = True
_OS_MODULE_NAMES: Final[frozenset[str]] = frozenset({"os", "_os"})
_WRITE_MODE_LETTERS: Final[str] = "wa+x"
ENVIRONMENT_NAMES: Final[frozenset[str]] = frozenset(
    {"get" + "cwd", "cw" + "d", "envi" + "ron", "get" + "env", "ho" + "me", "expand" + "user"}
)
_MODULE_LOCATION_NAME: Final[str] = "__fi" + "le__"


def _callee_name(call: ast.Call) -> str | None:
    function = call.func
    if isinstance(function, ast.Name):
        return function.id
    if isinstance(function, ast.Attribute):
        return function.attr
    return None


def _parents(tree: ast.AST) -> dict[ast.AST, ast.AST]:
    found: dict[ast.AST, ast.AST] = {}
    for node in ast.walk(tree):
        for child in ast.iter_child_nodes(node):
            found[child] = node
    return found


def _enclosing_function(
    node: ast.AST, parents: dict[ast.AST, ast.AST]
) -> ast.FunctionDef | ast.AsyncFunctionDef | None:
    current = parents.get(node)
    while current is not None:
        if isinstance(current, (ast.FunctionDef, ast.AsyncFunctionDef)):
            return current
        current = parents.get(current)
    return None


def _parameter_names(function: ast.FunctionDef | ast.AsyncFunctionDef) -> list[str]:
    arguments = function.args
    names = [arg.arg for arg in arguments.posonlyargs + arguments.args + arguments.kwonlyargs]
    if arguments.vararg is not None:
        names.append(arguments.vararg.arg)
    if arguments.kwarg is not None:
        names.append(arguments.kwarg.arg)
    return names


def _open_mode(call: ast.Call) -> ast.expr | None:
    for keyword in call.keywords:
        if keyword.arg == "mode":
            return keyword.value
    if isinstance(call.func, ast.Attribute) and call.args:
        first = call.args[0]
        if isinstance(first, ast.Constant) and isinstance(first.value, str):
            return first
    if len(call.args) >= 2:
        return call.args[1]
    return None


def _is_mkstemp_call(value: ast.expr) -> bool:
    return (
        isinstance(value, ast.Call)
        and isinstance(value.func, ast.Attribute)
        and value.func.attr == "mkstemp"
        and isinstance(value.func.value, ast.Name)
        and value.func.value.id == "tempfile"
    )


def _bound_by_mkstemp(name: str, function: ast.AST | None) -> bool:
    """True when `name` is bound exactly once in `function`, as the second element of a
    two-element tuple assigned from `tempfile.mkstemp(...)`."""
    if not isinstance(function, (ast.FunctionDef, ast.AsyncFunctionDef)):
        return False
    if name in _parameter_names(function):
        return False
    stores = [
        node
        for node in ast.walk(function)
        if isinstance(node, ast.Name) and node.id == name and isinstance(node.ctx, ast.Store)
    ]
    if len(stores) != 1:
        return False
    for node in ast.walk(function):
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        target = node.targets[0]
        if (
            isinstance(target, ast.Tuple)
            and len(target.elts) == 2
            and target.elts[1] is stores[0]
            and _is_mkstemp_call(node.value)
        ):
            return True
    return False


def _folded_string(node: ast.AST) -> str | None:
    """The string a constant, or a `+` of constants, spells; None for anything else."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left, right = _folded_string(node.left), _folded_string(node.right)
        if left is not None and right is not None:
            return left + right
    return None


def _is_namespace_call(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id in NAMESPACE_CALLS
    )


def dynamic_mutation_problems(tree: ast.AST, parents: dict[ast.AST, ast.AST]) -> list[str]:
    """WR42-03: a mutating name reached other than by a plain call. A string subscript of
    `globals()`, `vars()` or `locals()` (or of a name bound to one), or a `getattr` string, that
    holds a mutating part; and an `unlink` or `_remove_temporary` reference that is not a callee."""
    namespace_names = {
        target.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Assign) and _is_namespace_call(node.value)
        for target in node.targets
        if isinstance(target, ast.Name)
    }
    problems: list[str] = []
    for node in ast.walk(tree):
        looked_up: str | None = None
        if isinstance(node, ast.Subscript) and (
            _is_namespace_call(node.value)
            or (isinstance(node.value, ast.Name) and node.value.id in namespace_names)
        ):
            looked_up = _folded_string(node.slice)
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "getattr"
            and len(node.args) >= 2
        ):
            looked_up = _folded_string(node.args[1])
        if looked_up is not None and any(
            part in looked_up.casefold() for part in MUTATING_NAME_PARTS
        ):
            problems.append(f"dynamic lookup of a mutating name: {looked_up!r}")
        name = None
        if isinstance(node, ast.Name):
            name = node.id
        elif isinstance(node, ast.Attribute):
            name = node.attr
        if name in (_UNLINK, _REMOVE_TEMPORARY):
            parent = parents.get(node)
            if not (isinstance(parent, ast.Call) and parent.func is node):
                problems.append(f"{name} referenced, not called")
    return problems


def _is_mutating_name(name: str) -> bool:
    return (
        name in BANNED_CALLS
        or name == _UNLINK
        or any(part in name.casefold() for part in MUTATING_NAME_PARTS)
    )


def mutating_import_problems(tree: ast.AST) -> list[str]:
    """R2-WR42-02: a `from os import ...` or `from shutil import ...` (or a dotted module under
    either) that imports a banned, unlink or mutating-part name, with or without an alias."""
    if not MUTATING_IMPORT_RULE_ARMED:
        return []
    problems: list[str] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.ImportFrom) or node.module is None:
            continue
        module = node.module
        if not any(
            module == top or module.startswith(top + ".") for top in MUTATING_IMPORT_MODULES
        ):
            continue
        for alias in node.names:
            if not _is_mutating_name(alias.name):
                continue
            problem = f"mutating import: {module}.{alias.name}"
            if alias.asname is not None:
                problem += f" as {alias.asname}"
            problems.append(problem)
    return problems


def _os_bound_names(tree: ast.AST) -> set[str]:
    """Every name an `import os` or `import os as X` binds to the `os` module, anywhere."""
    return {
        alias.asname or alias.name
        for node in ast.walk(tree)
        if isinstance(node, ast.Import)
        for alias in node.names
        if alias.name == "os"
    }


def os_attribute_problems(tree: ast.AST, parents: dict[ast.AST, ast.AST]) -> list[str]:
    """R3-WR42-01/04 (ruling Q1): every attribute of an os-bound name is in
    `OS_ATTRIBUTE_ALLOWLIST`; an os-bound name is loaded only as an attribute's value; no
    `BANNED_CALLS` name is used as an attribute, called or not; and nothing is star-imported
    from `os` or `shutil`."""
    if not OS_ATTRIBUTE_RULE_ARMED:
        return []
    os_names = _os_bound_names(tree)
    problems: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module is not None:
            module = node.module
            if any(alias.name == "*" for alias in node.names) and any(
                module == top or module.startswith(top + ".") for top in MUTATING_IMPORT_MODULES
            ):
                problems.append(f"star import from {module}")
        if isinstance(node, ast.Attribute):
            value = node.value
            if (
                isinstance(value, ast.Name)
                and value.id in os_names
                and node.attr not in OS_ATTRIBUTE_ALLOWLIST
            ):
                problems.append(f"os attribute outside the allowlist: {value.id}.{node.attr}")
            if node.attr in BANNED_CALLS:
                problems.append(f"banned attribute: {node.attr}")
        if isinstance(node, ast.Name) and node.id in os_names and isinstance(node.ctx, ast.Load):
            parent = parents.get(node)
            if not (isinstance(parent, ast.Attribute) and parent.value is node):
                problems.append(f"os loaded other than as an attribute's value: {node.id}")
    return problems


def _namespace_bound_names(tree: ast.AST) -> set[str]:
    return {
        target.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Assign) and _is_namespace_call(node.value)
        for target in node.targets
        if isinstance(target, ast.Name)
    }


def _is_namespace_lookup(node: ast.AST, namespace_names: set[str]) -> bool:
    return isinstance(node, ast.Subscript) and (
        _is_namespace_call(node.value)
        or (isinstance(node.value, ast.Name) and node.value.id in namespace_names)
    )


def _names_function(node: ast.AST, name: str, namespace_names: set[str]) -> bool:
    """True for `name` itself or a namespace lookup of the literal `name`."""
    if isinstance(node, ast.Name):
        return node.id == name
    return (
        _is_namespace_lookup(node, namespace_names)
        and isinstance(node.slice, ast.Constant)
        and node.slice.value == name
    )


def _module_tuple(tree: ast.Module, name: str) -> ast.Tuple | None:
    """The tuple literal `name` is bound to, when that is its only binding and at module level."""
    values = [
        node.value
        for node in tree.body
        if (
            isinstance(node, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == name for t in node.targets)
        )
        or (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id == name
        )
    ]
    stores = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Name) and node.id == name and isinstance(node.ctx, ast.Store)
    ]
    if len(values) != 1 or len(stores) != 1 or not isinstance(values[0], ast.Tuple):
        return None
    return values[0]


def _dispatch_problems(
    key: ast.Name, tree: ast.Module, parents: dict[ast.AST, ast.AST], namespace_names: set[str]
) -> list[str] | None:
    """For a key that is a loop target over a parameter of its function: the problems of every
    in-module call site's tuple. None when the key is not such a loop target."""
    function = _enclosing_function(key, parents)
    if function is None:
        return None
    stores = [
        node
        for node in ast.walk(function)
        if isinstance(node, ast.Name) and node.id == key.id and isinstance(node.ctx, ast.Store)
    ]
    if len(stores) != 1:
        return None
    target: ast.AST = stores[0]
    position: int | None = None
    loop = parents.get(target)
    if isinstance(loop, ast.Tuple):
        position = next(i for i, element in enumerate(loop.elts) if element is target)
        target = loop
        loop = parents.get(loop)
    if not isinstance(loop, (ast.For, ast.comprehension)) or loop.target is not target:
        return None
    iterable = loop.iter
    if not isinstance(iterable, ast.Name) or iterable.id not in _parameter_names(function):
        return None
    if any(
        isinstance(node, ast.Name) and node.id == iterable.id and isinstance(node.ctx, ast.Store)
        for node in ast.walk(function)
    ):
        return None
    positional = [arg.arg for arg in function.args.posonlyargs + function.args.args]
    problems: list[str] = []
    sites: list[ast.Call] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and _names_function(
            node.func, function.name, namespace_names
        ):
            sites.append(node)
        elif _names_function(node, function.name, namespace_names) and not (
            isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store)
        ):
            parent = parents.get(node)
            if not (isinstance(parent, ast.Call) and parent.func is node):
                problems.append(f"dispatcher referenced, not called: {function.name}")
    if not sites:
        problems.append(f"dispatcher has no in-module call site: {function.name}")
    for site in sites:
        argument: ast.expr | None = None
        if iterable.id in positional:
            index = positional.index(iterable.id)
            leading = site.args[: index + 1]
            if index < len(site.args) and not any(isinstance(a, ast.Starred) for a in leading):
                argument = site.args[index]
        for keyword in site.keywords:
            if keyword.arg == iterable.id:
                argument = keyword.value
        rows = _module_tuple(tree, argument.id) if isinstance(argument, ast.Name) else None
        if rows is None:
            problems.append(f"dispatch argument is not a module-level tuple: {function.name}")
            continue
        for row in rows.elts:
            entry: ast.expr | None = row
            if position is not None:
                width = len(target.elts) if isinstance(target, ast.Tuple) else 0
                fits = isinstance(row, ast.Tuple) and len(row.elts) == width
                entry = row.elts[position] if fits else None
            if not (isinstance(entry, ast.Constant) and isinstance(entry.value, str)):
                problems.append(f"dispatch row entry is not a literal: {argument.id}")
            elif entry.value in EXACT_MUTATING_NAMES:
                problems.append(f"exact mutating lookup: {entry.value!r}")
    return problems


def literal_lookup_problems(tree: ast.Module, parents: dict[ast.AST, ast.AST]) -> list[str]:
    """R3-WR42-02 (ruling Q2, clarified Q4): a `getattr` second argument and a `globals()`,
    `vars()` or `locals()` subscript (or one of a name bound to one) is a string literal, or a
    loop target over a parameter whose every in-module call site passes a module-level tuple
    literal whose looked-up entries are string literals. Each looked-up string fails only when it
    is exactly in `EXACT_MUTATING_NAMES`. Any `__dict__` access fails, and so does `getattr` or a
    namespace function used other than as a callee."""
    if not LITERAL_LOOKUP_RULE_ARMED:
        return []
    namespace_names = _namespace_bound_names(tree)
    problems: list[str] = []
    keys: list[ast.expr] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and node.attr == "__dict__":
            problems.append("__dict__ access")
        if (
            isinstance(node, ast.Name)
            and node.id in _LOOKUP_FUNCTIONS
            and isinstance(node.ctx, ast.Load)
        ):
            parent = parents.get(node)
            if not (isinstance(parent, ast.Call) and parent.func is node):
                problems.append(f"lookup function bound or passed: {node.id}")
        if _is_namespace_lookup(node, namespace_names):
            keys.append(node.slice)
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "getattr"
            and len(node.args) >= 2
        ):
            keys.append(node.args[1])
    for key in keys:
        if isinstance(key, ast.Constant) and isinstance(key.value, str):
            if key.value in EXACT_MUTATING_NAMES:
                problems.append(f"exact mutating lookup: {key.value!r}")
            continue
        found = (
            _dispatch_problems(key, tree, parents, namespace_names)
            if isinstance(key, ast.Name)
            else None
        )
        if found is None:
            text = key.id if isinstance(key, ast.Name) else type(key).__name__
            problems.append(f"non-literal lookup key: {text}")
        else:
            problems.extend(found)
    return problems


def from_os_import_problems(tree: ast.AST) -> list[str]:
    """R4 (a), ruling R4 Q1: a `from os import ...` imports only `OS_ATTRIBUTE_ALLOWLIST` names,
    aliased or not. The star form is left to `os_attribute_problems`."""
    if not FROM_OS_IMPORT_RULE_ARMED:
        return []
    problems: list[str] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.ImportFrom) or node.module != "os":
            continue
        for alias in node.names:
            if alias.name == "*" or alias.name in OS_ATTRIBUTE_ALLOWLIST:
                continue
            problem = f"os import outside the allowlist: {alias.name}"
            if alias.asname is not None:
                problem += f" as {alias.asname}"
            problems.append(problem)
    return problems


def os_reexport_problems(tree: ast.AST) -> list[str]:
    """R4 (b), ruling R4 Q1: no attribute named `os` or `_os` on anything (`os.path.os`,
    `tempfile._os`, `pathlib.os`), and no `from <module> import os` or `_os`."""
    if not OS_REEXPORT_RULE_ARMED:
        return []
    problems: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and node.attr in _OS_MODULE_NAMES:
            problems.append(f"os module reached as an attribute: {node.attr}")
        if isinstance(node, ast.ImportFrom):
            for alias in node.names:
                if alias.name in _OS_MODULE_NAMES:
                    module = "." * node.level + (node.module or "")
                    problems.append(f"os module imported by name: {module}.{alias.name}")
    return problems


def _binding_scope(node: ast.AST, parents: dict[ast.AST, ast.AST]) -> ast.AST:
    """The function, lambda or module whose body binds a name at `node`."""
    current = parents.get(node)
    while current is not None:
        if isinstance(current, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.Module)):
            return current
        current = parents.get(current)
    return node


def _bound_names(node: ast.AST) -> list[str]:
    """The names `node` binds, by any binding form."""
    if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
        return [node.id]
    if isinstance(node, ast.arg):
        return [node.arg]
    if isinstance(node, ast.alias):
        return [node.asname or node.name]
    if isinstance(node, (ast.ExceptHandler, ast.MatchAs, ast.MatchStar)):
        return [node.name] if node.name is not None else []
    if isinstance(node, ast.MatchMapping):
        return [node.rest] if node.rest is not None else []
    if isinstance(node, (ast.Global, ast.Nonlocal)):
        return list(node.names)
    return []


def _bindings_of(name: str, scope: ast.AST) -> int:
    """How many times `name` is bound anywhere inside `scope`, by any binding form."""
    return sum(_bound_names(node).count(name) for node in ast.walk(scope))


def _bound_in_class_body(call: ast.AST, parents: dict[ast.AST, ast.AST]) -> bool:
    """R50-26: `call` is the value of a binding whose nearest enclosing def, lambda or class is a
    class, so the binding is a class attribute."""
    binding = parents.get(call)
    if not (
        isinstance(binding, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr))
        and binding.value is call
    ):
        return False
    current = parents.get(binding)
    while current is not None:
        if isinstance(current, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            return False
        if isinstance(current, ast.ClassDef):
            return True
        current = parents.get(current)
    return False


def namespace_binding_problems(tree: ast.AST, parents: dict[ast.AST, ast.AST]) -> list[str]:
    """R4 (c), ruling R4 Q1 as clarified by Q2 "One direct binding OK": a `globals()`, `vars()`
    or `locals()` call is either the value of a subscript or the value of one plain
    `name = globals()` assignment. That name is bound once in its scope and never re-bound, and
    it is loaded only as the value of a subscript, so no other name is bound to it. No attribute
    of a namespace call or a namespace-bound name is taken (`.get`, `.copy`, `.update`, ...).
    `vars(x)` or `locals(x)` with an argument is another object's namespace and fails.
    R50-26: a namespace call bound in a class body is reported as 'namespace bound in a class
    body', whatever the target."""
    if not NAMESPACE_BINDING_RULE_ARMED:
        return []
    bound: set[str] = set()
    problems: list[str] = []
    for node in ast.walk(tree):
        if not _is_namespace_call(node):
            continue
        assert isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
        if node.args or node.keywords:
            problems.append(f"namespace call with an argument: {node.func.id}")
        parent = parents.get(node)
        if NAMESPACE_CLASS_BODY_RULE_ARMED and _bound_in_class_body(node, parents):
            problems.append("namespace bound in a class body")
        if isinstance(parent, ast.Subscript) and parent.value is node:
            continue
        if isinstance(parent, ast.Attribute) and parent.value is node:
            problems.append(f"attribute of a namespace: {parent.attr}")
            continue
        if (
            isinstance(parent, ast.Assign)
            and parent.value is node
            and len(parent.targets) == 1
            and isinstance(parent.targets[0], ast.Name)
        ):
            name = parent.targets[0].id
            bound.add(name)
            if _bindings_of(name, _binding_scope(parent, parents)) != 1:
                message = f"namespace name bound more than once: {name}"
                # R5-IN42-03 (D50-11), kept under R50-25: reported once per name.
                if message not in problems or not NAMESPACE_REPORT_ONCE_ARMED:
                    problems.append(message)
            continue
        problems.append(
            f"namespace call used other than as a subscript or one direct binding: {node.func.id}"
        )
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Name) and node.id in bound and isinstance(node.ctx, ast.Load)):
            continue
        parent = parents.get(node)
        if isinstance(parent, ast.Subscript) and parent.value is node:
            continue
        if isinstance(parent, ast.Attribute) and parent.value is node:
            problems.append(f"attribute of a namespace: {parent.attr}")
            continue
        problems.append(f"namespace used other than as a subscript value: {node.id}")
    return problems


def os_lookup_key_problems(tree: ast.AST) -> list[str]:
    """R5 Q1, rule (b): a literal lookup key that folds to `os` or `_os` fails, whether it is a
    `getattr` second argument (`getattr(tempfile, '_os')`) or the key of a subscript of a
    namespace call or a namespace-bound name (`globals()['os']`, `n = globals(); n['os']`)."""
    if not OS_LOOKUP_KEY_RULE_ARMED:
        return []
    namespace_names = _namespace_bound_names(tree)
    problems: list[str] = []
    for node in ast.walk(tree):
        key: str | None = None
        if _is_namespace_lookup(node, namespace_names):
            assert isinstance(node, ast.Subscript)
            key = _folded_string(node.slice)
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "getattr"
            and len(node.args) >= 2
        ):
            key = _folded_string(node.args[1])
        if key in _OS_MODULE_NAMES:
            problems.append(f"os module reached by a literal lookup key: {key!r}")
    return problems


def _os_dotted_bound_names(tree: ast.AST) -> set[str]:
    """R5 Q1: `import os.<sub>` with no `as` binds the name `os` to the os module. Names that
    `_os_bound_names` already holds are left to `os_attribute_problems`."""
    dotted = {
        "os"
        for node in ast.walk(tree)
        if isinstance(node, ast.Import)
        for alias in node.names
        if alias.asname is None and alias.name.startswith("os.")
    }
    return dotted - _os_bound_names(tree)


def os_dotted_import_problems(tree: ast.AST, parents: dict[ast.AST, ast.AST]) -> list[str]:
    """R5 Q1: on a name bound only by `import os.<sub>`, every attribute is in
    `OS_ATTRIBUTE_ALLOWLIST` and the name is loaded only as an attribute's value."""
    if not OS_DOTTED_IMPORT_RULE_ARMED:
        return []
    os_names = _os_dotted_bound_names(tree)
    problems: list[str] = []
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and node.value.id in os_names
            and node.attr not in OS_ATTRIBUTE_ALLOWLIST
        ):
            problems.append(f"dotted os import outside the allowlist: {node.value.id}.{node.attr}")
        if isinstance(node, ast.Name) and node.id in os_names and isinstance(node.ctx, ast.Load):
            parent = parents.get(node)
            if not (isinstance(parent, ast.Attribute) and parent.value is node):
                problems.append(
                    f"dotted os import loaded other than as an attribute's value: {node.id}"
                )
    return problems


def _module_bound_names(tree: ast.AST) -> dict[str, str]:
    """Re-verification ruling Q1: each name an `import tempfile`, `import pathlib` (with or
    without `as`) or `import tempfile.<sub>` / `import pathlib.<sub>` (no `as`) binds, mapped to
    its module. `import pathlib.<sub> as P` binds a submodule and is not tracked."""
    bound: dict[str, str] = {}
    for node in ast.walk(tree):
        if not isinstance(node, ast.Import):
            continue
        for alias in node.names:
            if alias.name in MODULE_ATTRIBUTE_ALLOWLISTS:
                bound[alias.asname or alias.name] = alias.name
                continue
            top = alias.name.split(".")[0]
            if alias.asname is None and top in MODULE_ATTRIBUTE_ALLOWLISTS:
                bound[top] = top
    return bound


def _literal_getattr_key(node: ast.AST, parents: dict[ast.AST, ast.AST]) -> str | None:
    """The key when `node` is the first argument of a `getattr` call whose second argument folds
    to a string; None otherwise. Shared by rules (d2) and (d3)."""
    parent = parents.get(node)
    if not (
        isinstance(parent, ast.Call)
        and isinstance(parent.func, ast.Name)
        and parent.func.id == "getattr"
        and len(parent.args) >= 2
        and parent.args[0] is node
    ):
        return None
    return _folded_string(parent.args[1])


def module_attribute_problems(tree: ast.AST) -> list[str]:
    """Ruling Q1 (d1): every attribute of a tempfile- or pathlib-bound name is on that module's
    allowlist. Attributes named `os` or `_os` are left to rule (b)."""
    if not MODULE_ATTRIBUTE_RULE_ARMED:
        return []
    bound = _module_bound_names(tree)
    problems: list[str] = []
    for node in ast.walk(tree):
        if not (
            isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and node.value.id in bound
        ):
            continue
        module = bound[node.value.id]
        if node.attr in _OS_MODULE_NAMES or node.attr in MODULE_ATTRIBUTE_ALLOWLISTS[module]:
            continue
        problems.append(f"module attribute outside the allowlist: {module}.{node.attr}")
    return problems


def module_getattr_key_problems(tree: ast.AST, parents: dict[ast.AST, ast.AST]) -> list[str]:
    """Ruling Q1 (d2): a literal `getattr` key on a tempfile- or pathlib-bound name is judged
    like an attribute. Keys `os` and `_os` are left to the R5 key rule."""
    if not MODULE_GETATTR_KEY_RULE_ARMED:
        return []
    bound = _module_bound_names(tree)
    problems: list[str] = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Name) and node.id in bound and isinstance(node.ctx, ast.Load)):
            continue
        key = _literal_getattr_key(node, parents)
        if key is None:
            continue
        module = bound[node.id]
        if key in _OS_MODULE_NAMES or key in MODULE_ATTRIBUTE_ALLOWLISTS[module]:
            continue
        problems.append(f"module attribute outside the allowlist: {module}.{key}")
    return problems


def module_loaded_problems(tree: ast.AST, parents: dict[ast.AST, ast.AST]) -> list[str]:
    """Ruling Q1 (d3): a tempfile- or pathlib-bound name is loaded only as an attribute's value
    or as the first argument of a literal-key `getattr`."""
    if not MODULE_LOADED_RULE_ARMED:
        return []
    bound = _module_bound_names(tree)
    problems: list[str] = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Name) and node.id in bound and isinstance(node.ctx, ast.Load)):
            continue
        parent = parents.get(node)
        if isinstance(parent, ast.Attribute) and parent.value is node:
            continue
        if _literal_getattr_key(node, parents) is not None:
            continue
        problems.append(f"module loaded other than as an attribute's value: {node.id}")
    return problems


def module_from_import_problems(tree: ast.AST) -> list[str]:
    """Ruling Q1 (e): a `from tempfile import` or `from pathlib import` (exact module, level 0)
    imports only that module's allowlisted names, aliased or not; `*` fails. Names `os` and
    `_os` are left to rule (b)."""
    if not MODULE_FROM_IMPORT_RULE_ARMED:
        return []
    problems: list[str] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.ImportFrom) or node.level != 0:
            continue
        module = node.module
        if module is None or module not in MODULE_ATTRIBUTE_ALLOWLISTS:
            continue
        for alias in node.names:
            if alias.name in _OS_MODULE_NAMES or alias.name in MODULE_ATTRIBUTE_ALLOWLISTS[module]:
                continue
            problem = f"module import outside the allowlist: {module}.{alias.name}"
            if alias.asname is not None:
                problem += f" as {alias.asname}"
            problems.append(problem)
    return problems


def module_lookup_key_problems(tree: ast.AST) -> list[str]:
    """Ruling Q2 (f): a literal namespace subscript key or `getattr` key that folds to
    `tempfile` or `pathlib` fails."""
    if not MODULE_LOOKUP_KEY_RULE_ARMED:
        return []
    namespace_names = _namespace_bound_names(tree)
    problems: list[str] = []
    for node in ast.walk(tree):
        key: str | None = None
        if isinstance(node, ast.Subscript) and _is_namespace_lookup(node, namespace_names):
            key = _folded_string(node.slice)
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "getattr"
            and len(node.args) >= 2
        ):
            key = _folded_string(node.args[1])
        if key is not None and key in MODULE_ATTRIBUTE_ALLOWLISTS:
            problems.append(f"module reached by a literal lookup key: {key!r}")
    return problems


def record_mutation_problems(path: Path) -> list[str]:
    """Every way the module at `path` could delete or overwrite a written record (R42-01)."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    parents = _parents(tree)
    problems: list[str] = dynamic_mutation_problems(tree, parents)
    problems.extend(mutating_import_problems(tree))
    problems.extend(os_attribute_problems(tree, parents))
    problems.extend(literal_lookup_problems(tree, parents))
    problems.extend(from_os_import_problems(tree))
    problems.extend(os_reexport_problems(tree))
    problems.extend(namespace_binding_problems(tree, parents))
    problems.extend(os_lookup_key_problems(tree))
    problems.extend(os_dotted_import_problems(tree, parents))
    problems.extend(module_attribute_problems(tree))
    problems.extend(module_getattr_key_problems(tree, parents))
    problems.extend(module_loaded_problems(tree, parents))
    problems.extend(module_from_import_problems(tree))
    problems.extend(module_lookup_key_problems(tree))
    unlink_sites: list[ast.Call] = []
    remove_calls: list[ast.Call] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.name == _REMOVE_TEMPORARY and len(_parameter_names(node)) != 1:
                problems.append(f"{_REMOVE_TEMPORARY} parameters: {len(_parameter_names(node))}")
            continue
        if not isinstance(node, ast.Call):
            continue
        name = _callee_name(node)
        if name in BANNED_CALLS:
            problems.append(f"banned call: {name}")
        elif name == "open":
            mode = _open_mode(node)
            if mode is None:
                pass
            elif isinstance(mode, ast.Constant) and isinstance(mode.value, str):
                if any(letter in mode.value for letter in _WRITE_MODE_LETTERS):
                    problems.append(f"write-mode open: {mode.value!r}")
            else:
                problems.append("write-mode open: <dynamic>")
        elif name == _UNLINK:
            unlink_sites.append(node)
        elif name == _REMOVE_TEMPORARY:
            remove_calls.append(node)
    if len(unlink_sites) != 1:
        problems.append(f"{_UNLINK} sites: {len(unlink_sites)}")
    for site in unlink_sites:
        function = site.func
        is_os_form = (
            isinstance(function, ast.Attribute)
            and isinstance(function.value, ast.Name)
            and function.value.id == "os"
            and len(site.args) == 1
            and not site.keywords
            and isinstance(site.args[0], ast.Name)
        )
        if not is_os_form:
            problems.append(f"{_UNLINK} is not os.{_UNLINK}")
        enclosing = _enclosing_function(site, parents)
        if enclosing is None or enclosing.name != _REMOVE_TEMPORARY:
            problems.append(f"{_UNLINK} outside {_REMOVE_TEMPORARY}")
            continue
        parameters = _parameter_names(enclosing)
        argument = site.args[0] if len(site.args) == 1 else None
        if (
            len(parameters) != 1
            or not isinstance(argument, ast.Name)
            or argument.id != parameters[0]
        ):
            problems.append(f"{_UNLINK} argument is not the parameter")
    callers = [_enclosing_function(call, parents) for call in remove_calls]
    caller_names = [None if caller is None else caller.name for caller in callers]
    if not remove_calls:
        problems.append(f"{_REMOVE_TEMPORARY} call sites: 0")
    # CR72-IN-02 (Phase 82, R82-P3): the allowlist is checked at any call count, one included.
    elif (
        not all(name in REMOVE_TEMPORARY_CALLERS for name in caller_names)
        or len(set(caller_names)) != len(caller_names)
    ):
        problems.append(f"{_REMOVE_TEMPORARY} call sites: {len(remove_calls)}")
    for call, caller in zip(remove_calls, callers):
        argument = call.args[0] if len(call.args) == 1 and not call.keywords else None
        if not isinstance(argument, ast.Name) or not _bound_by_mkstemp(argument.id, caller):
            problems.append(f"{_REMOVE_TEMPORARY} argument is not the mkstemp name")
    return problems


def environment_reads(path: Path) -> list[str]:
    """Every read of the module location, the working directory or the environment, by AST."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    hits: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and (
            node.id == _MODULE_LOCATION_NAME or node.id in ENVIRONMENT_NAMES
        ):
            hits.append(f"{path.name}:{node.lineno}: {node.id}")
        elif isinstance(node, ast.Attribute) and node.attr in ENVIRONMENT_NAMES:
            hits.append(f"{path.name}:{node.lineno}: {node.attr}")
    return hits


def module_level_import_problems(path: Path) -> list[str]:
    """Rule (g), round-6 ruling "Close all 3 test-only, then close (Recommended)": the store may
    import only at module level, so "any import in a class or function body fails", allowlisted
    names included. Its own entry point; not part of `record_mutation_problems`."""
    if not MODULE_LEVEL_IMPORT_RULE_ARMED:
        return []
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    parents = _parents(tree)
    scopes = (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef, ast.Module)
    problems: list[str] = []
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Import, ast.ImportFrom)):
            continue
        scope = parents.get(node)
        while scope is not None and not isinstance(scope, scopes):
            scope = parents.get(scope)
        if isinstance(scope, ast.ClassDef):
            where = "class"
        elif isinstance(scope, (ast.FunctionDef, ast.AsyncFunctionDef)):
            where = "function"
        else:
            continue
        for alias in node.names:
            if isinstance(node, ast.ImportFrom):
                name = "." * node.level + (node.module or "") + "." + alias.name
            else:
                name = alias.name
            suffix = f" as {alias.asname}" if alias.asname is not None else ""
            problems.append(f"import in a {where} body: {name}{suffix}")
    return problems


def _store_import_lines() -> str:
    """The store module's own top-level import lines, so a plant differs by one item only."""
    text = STORE_MODULE.read_text(encoding="utf-8")
    lines = text.splitlines()
    kept = [
        lines[node.lineno - 1]
        for node in ast.parse(text).body
        if isinstance(node, (ast.Import, ast.ImportFrom))
    ]
    return "\n".join(kept) + "\n"


def _plant(tmp_path: Path, name: str, extra: str) -> tuple[Path, str]:
    path = tmp_path / f"{name}.py"
    path.write_bytes((_store_import_lines() + extra).encode("utf-8"))
    return path, f"planted.{name}"


def test_the_helpers_are_imported_not_copied() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    def_keyword = "def" + " "
    for helper_name in (
        "import_closure",
        "network_reach_problems",
        "clock_reads",
        "discovery_token_hits",
        "outcome_token_hits",
        "closure_problems",
        "first_party_imports",
    ):
        assert def_keyword + helper_name not in source, helper_name
    assert import_closure.__module__ == "test_aa4_launcher_purity"
    assert network_reach_problems.__module__ == "test_demo2_layer_confinement"
    assert clock_reads.__module__ == "test_run_service_authorization"
    assert discovery_token_hits.__module__ == "test_run_service_gates"
    assert outcome_token_hits.__module__ == "test_run_service_gates"
    assert closure_problems.__module__ == "test_run_service_chain_gates"
    assert first_party_imports.__module__ == "test_run_service_chain_gates"


def test_the_store_closure_is_exactly_the_declared_set() -> None:
    tops, dynamic = import_closure(STORE_MODULE, STORE_MODULE_NAME)
    assert tops == STORE_TOPS, sorted(tops)
    assert dynamic == [], dynamic
    assert closure_problems(STORE_MODULE, STORE_MODULE_NAME, STORE_TOPS) == []
    assert "subprocess" not in tops


def test_the_store_first_party_imports_are_exactly_the_allowlist() -> None:
    assert first_party_imports(STORE_MODULE) == set(STORE_FIRST_PARTY)


def test_the_closure_checks_fire_on_planted_modules(tmp_path: Path) -> None:
    assert closure_problems(STORE_MODULE, STORE_MODULE_NAME, STORE_TOPS) == []
    path, module_name = _plant(tmp_path, "adds_shutil", "im" + "port " + "shu" + "til\n")
    assert closure_problems(path, module_name, STORE_TOPS) == ["extra imports: ['shutil']"]
    path, module_name = _plant(tmp_path, "calls_os_open", "fd = os.op" + "en('f', 0)\n")
    assert closure_problems(path, module_name, STORE_TOPS) == ["dynamic/IO call sites: ['open']"]
    entry_module = "demo3_" + "fixture_" + "run"
    plant = "from hayes_verify " + "im" + "port " + entry_module + "\n"
    path, _module_name = _plant(tmp_path, "adds_first_party", plant)
    found = first_party_imports(path)
    assert found - STORE_FIRST_PARTY == {"hayes_verify." + entry_module}, sorted(found)


_CLEAN_STORE: Final[str] = (
    "im" + "port os\n"
    "im" + "port tempfile\n"
    "from pathlib im" + "port Path\n"
    "\n\n"
    "def " + _REMOVE_TEMPORARY + "(tmp_name):\n"
    "    try:\n"
    "        os." + _UNLINK + "(tmp_name)\n"
    "    except OSError:\n"
    "        return\n"
    "\n\n"
    "def _publish_exclusive(data, record_path):\n"
    "    fd, tmp_name = tempfile.mkstemp(dir=record_path.parent)\n"
    "    try:\n"
    "        os.write(fd, data)\n"
    "        os.close(fd)\n"
    "        os.link(tmp_name, record_path)\n"
    "    finally:\n"
    "        " + _REMOVE_TEMPORARY + "(tmp_name)\n"
)
_REMOVE_CALL: Final[str] = "        " + _REMOVE_TEMPORARY + "(tmp_name)\n"


def _appended(body: str) -> str:
    return _CLEAN_STORE + "\n\ndef extra(path, fd, other):\n" + body


def _replaced(old: str, new: str) -> str:
    assert _CLEAN_STORE.count(old) == 1, old
    return _CLEAN_STORE.replace(old, new)


def _swapped(text: str, old: str, new: str) -> str:
    """`_replaced` for a planted text: `old` must occur in `text` exactly once."""
    assert text.count(old) == 1, old
    return text.replace(old, new)


# R5 Q1: the store's own `import os` line, swapped for `import os.path` by the dotted plants.
_IMPORT_OS_LINE: Final[str] = "im" + "port os\n"
_IMPORT_OS_PATH_LINE: Final[str] = "im" + "port os.path\n"


MUTATION_PLANTS: Final[tuple[tuple[str, str, str], ...]] = (
    (
        "unlink_of_another_name",
        _replaced("os." + _UNLINK + "(tmp_name)", "os." + _UNLINK + "(other_name)"),
        _UNLINK + " argument is not the parameter",
    ),
    (
        "second_unlink_site",
        _appended("    os." + _UNLINK + "(path)\n"),
        _UNLINK + " sites: 2",
    ),
    ("os_remove", _appended("    os.re" + "move(path)\n"), "banned call: remove"),
    (
        "path_unlink",
        _appended("    Path(path)." + _UNLINK + "()\n"),
        _UNLINK + " is not os." + _UNLINK,
    ),
    ("shutil_rmtree", _appended("    shutil.rm" + "tree(path)\n"), "banned call: rmtree"),
    ("os_replace", _appended("    os.re" + "place(path, other)\n"), "banned call: replace"),
    ("os_rename", _appended("    os.re" + "name(path, other)\n"), "banned call: rename"),
    (
        "write_bytes",
        _appended("    Path(path).write" + "_bytes(b'x')\n"),
        "banned call: write_bytes",
    ),
    (
        "write_text",
        _appended("    Path(path).write" + "_text('x')\n"),
        "banned call: write_text",
    ),
    ("open_w", _appended("    op" + "en(path, 'w')\n"), "write-mode open: 'w'"),
    ("open_a", _appended("    op" + "en(path, 'a')\n"), "write-mode open: 'a'"),
    ("open_r_plus", _appended("    op" + "en(path, 'r+')\n"), "write-mode open: 'r+'"),
    ("fdopen_wb", _appended("    os.fd" + "open(fd, 'w" + "b')\n"), "banned call: fdopen"),
    (
        "second_remove_temporary_call",
        _appended("    " + _REMOVE_TEMPORARY + "(path)\n"),
        _REMOVE_TEMPORARY + " call sites: 2",
    ),
    (
        "remove_temporary_of_record_path",
        _replaced(_REMOVE_CALL, "        " + _REMOVE_TEMPORARY + "(record_path)\n"),
        _REMOVE_TEMPORARY + " argument is not the mkstemp name",
    ),
    # WR42-03 (review ruling Q3): the four forms the name-based callee check could not see.
    (
        "globals_remove_temporary",
        _appended("    globals()['" + _REMOVE_TEMPORARY + "'](path)\n"),
        "dynamic lookup of a mutating name: '" + _REMOVE_TEMPORARY + "'",
    ),
    (
        "getattr_unlink",
        _appended("    getattr(os, 'un' '" + "link')(path)\n"),
        "dynamic lookup of a mutating name: '" + _UNLINK + "'",
    ),
    (
        "aliased_unlink",
        _appended("    kill = os." + _UNLINK + "\n    kill(path)\n"),
        _UNLINK + " referenced, not called",
    ),
    ("os_ftruncate", _appended("    os.f" + "truncate(fd, 0)\n"), "banned call: ftruncate"),
    # R2-WR42-02 (round-2 ruling Q1, "Fix now, test-only"): an imported, renamed os function and
    # the `os.renames` form.
    (
        "from_os_import_unlink_as_kill",
        _appended("    kill(path)\n") + "\nfrom os im" + "port " + _UNLINK + " as kill\n",
        "mutating import: os." + _UNLINK + " as kill",
    ),
    ("os_renames", _appended("    os.re" + "names(path, other)\n"), "banned call: renames"),
    # R3-WR42-01/04 (ruling Q1, "Allowlist os attributes"): a renamed, referenced or shell-reaching
    # os or Path function, each red under the os attribute allowlist.
    (
        "os_remove_bound_to_a_name",
        _appended("    k = os.re" + "move\n    k(path)\n"),
        "os attribute outside the allowlist: os.re" + "move",
    ),
    (
        "path_write_text_bound_to_a_name",
        _appended("    w = Path.write" + "_text\n    w(Path(path), 'x')\n"),
        "banned attribute: write" + "_text",
    ),
    (
        "map_over_os_remove",
        _appended("    list(map(os.re" + "move, [path]))\n"),
        "os attribute outside the allowlist: os.re" + "move",
    ),
    (
        "os_remove_dunder_call",
        _appended("    os.re" + "move.__call__(path)\n"),
        "banned attribute: re" + "move",
    ),
    (
        "from_os_import_star",
        _appended("    k = re" + "move\n    k(path)\n") + "\nfrom os im" + "port *\n",
        "star import from os",
    ),
    (
        "os_system_shell_delete",
        _appended("    os.sys" + "tem('del ' + path)\n"),
        "os attribute outside the allowlist: os.sys" + "tem",
    ),
    (
        "os_popen",
        _appended("    os.po" + "pen(path)\n"),
        "os attribute outside the allowlist: os.po" + "pen",
    ),
    (
        "os_spawnl",
        _appended("    os.spa" + "wnl(0, path)\n"),
        "os attribute outside the allowlist: os.spa" + "wnl",
    ),
    (
        "import_os_as_o_system",
        _appended("    im" + "port os as o\n    o.sys" + "tem(path)\n"),
        "os attribute outside the allowlist: o.sys" + "tem",
    ),
    (
        "os_module_bound_to_a_name",
        _appended("    m = os\n    m.re" + "move(path)\n"),
        "os loaded other than as an attribute's value: os",
    ),
    # R3-WR42-02 (ruling Q2, clarified Q4 "Exact names, test-only"): a lookup key is a literal or
    # a dispatch-loop target over module-level tuples; looked-up names are judged exactly.
    (
        "globals_loop_over_a_local_tuple",
        _appended(
            "    ns = globals()\n"
            "    for _c, fname in (('X', '" + _REMOVE_TEMPORARY + "'),):\n"
            "        ns[fname](path)\n"
        ),
        "non-literal lookup key: fname",
    ),
    (
        "module_checks_tuple_naming_remove_temporary",
        _CLEAN_STORE + "\n\n_CHECKS = (('X', '" + _REMOVE_TEMPORARY + "'),)\n\n\n"
        "def _dispatch(checks, *arguments):\n"
        "    namespace = globals()\n"
        "    for _code, fname in checks:\n"
        "        namespace[fname](*arguments)\n"
        "\n\n"
        "def extra(path, fd, other):\n"
        "    _dispatch(_CHECKS, path)\n",
        "exact mutating lookup: '" + _REMOVE_TEMPORARY + "'",
    ),
    (
        "dispatch_over_a_local_tuple",
        _CLEAN_STORE + "\n\n"
        "def _dispatch(checks, *arguments):\n"
        "    namespace = globals()\n"
        "    for _code, fname in checks:\n"
        "        namespace[fname](*arguments)\n"
        "\n\n"
        "def extra(path, fd, other):\n"
        "    _dispatch((('X', 'publish'),), path)\n",
        "dispatch argument is not a module-level tuple: _dispatch",
    ),
    (
        "getattr_computed_name_non_os",
        _appended(
            "    name = '_remove_' + 'temporary'\n    getattr(sys.modules[__name__], name)(path)\n"
        ),
        "non-literal lookup key: name",
    ),
    (
        "getattr_join_non_os",
        _appended("    getattr(tempfile, ''.join(['_remove_', 'temporary']))(path)\n"),
        "non-literal lookup key: Call",
    ),
    (
        "getattr_fstring_non_os",
        _appended("    getattr(tempfile, f\"_remove_{'temporary'}\")(path)\n"),
        "non-literal lookup key: JoinedStr",
    ),
    (
        "getattr_bound_to_a_name_non_os",
        _appended("    look = getattr\n    look(tempfile, 'x')(path)\n"),
        "lookup function bound or passed: getattr",
    ),
    (
        "globals_bound_to_a_name",
        _appended("    g = globals\n    g()['x'](path)\n"),
        "lookup function bound or passed: globals",
    ),
    (
        "dunder_dict_non_os",
        _appended("    tempfile.__dict__['x'](path)\n"),
        "__dict__ access",
    ),
    # Not a ruling on R3-IN42-01: the Q1 allowlist refuses `os.open` as a consequence.
    (
        "os_open_write_flags",
        _appended("    os.op" + "en(path, os.O_WR" + "ONLY)\n"),
        "os attribute outside the allowlist: os.op" + "en",
    ),
    # R4 (ruling R4 Q1, clarified Q2): the plain, plausible-by-accident forms. (a) `from os
    # import` only allowlisted names; (b) no attribute or `from`-import named `os` or `_os`;
    # (c) a namespace bound once, directly, and used only as a subscript value.
    (
        "from_os_import_system_as_s",
        _appended("    s('del ' + path)\n") + "\nfrom os im" + "port sys" + "tem as s\n",
        "os import outside the allowlist: sys" + "tem as s",
    ),
    (
        "from_os_import_popen_as_p",
        _appended("    p(path)\n") + "\nfrom os im" + "port po" + "pen as p\n",
        "os import outside the allowlist: po" + "pen as p",
    ),
    (
        "from_os_import_open_as_o",
        _appended("    os.close(o(path, 1))\n") + "\nfrom os im" + "port op" + "en as o\n",
        "os import outside the allowlist: op" + "en as o",
    ),
    (
        "os_path_os_system",
        _appended("    os.path.os.sys" + "tem('del ' + path)\n"),
        "os module reached as an attribute: os",
    ),
    (
        "tempfile_os_system",
        _appended("    tempfile._os.sys" + "tem('del ' + path)\n"),
        "os module reached as an attribute: _os",
    ),
    (
        "tempfile_os_startfile",
        _appended("    tempfile._os.start" + "file(path, 'del" + "ete')\n"),
        "os module reached as an attribute: _os",
    ),
    (
        "from_tempfile_import_os_as_t",
        _appended("    t.sys" + "tem('del ' + path)\n") + "\nfrom tempfile im" + "port _os as t\n",
        "os module imported by name: tempfile._os",
    ),
    (
        "import_os_path_as_p_os_system",
        _appended("    im" + "port os.path as p\n    p.os.sys" + "tem('del ' + path)\n"),
        "os module reached as an attribute: os",
    ),
    (
        "pathlib_os_system",
        _appended("    im" + "port pathlib\n    pathlib.os.sys" + "tem('del ' + path)\n"),
        "os module reached as an attribute: os",
    ),
    (
        "globals_get_remove_temporary",
        _appended("    globals().get('_remove_' + 'temporary')(path)\n"),
        "attribute of a namespace: get",
    ),
    (
        "globals_copy_bound_to_a_name",
        _appended("    ns = globals().copy()\n    ns['_remove_' + 'temporary'](path)\n"),
        "attribute of a namespace: copy",
    ),
    (
        "namespace_name_re_aliased",
        _appended("    g = globals()\n    h = g\n    h['_remove_' + 'temporary'](path)\n"),
        "namespace used other than as a subscript value: g",
    ),
    (
        "globals_update",
        _appended("    globals().update(x=1)\n"),
        "attribute of a namespace: update",
    ),
    (
        "vars_of_tempfile_os",
        _appended("    vars(tempfile)['_os'].sys" + "tem('del ' + path)\n"),
        "namespace call with an argument: vars",
    ),
    # R5 (ruling R5 Q1 "Close them, test-only"): (b) also fails a literal lookup key of `os` or
    # `_os`, as a `getattr` second argument or a namespace subscript; and `import os.<sub>` binds
    # the name `os`, so the os allowlist applies to it.
    (
        "getattr_tempfile_os_system",
        _appended("    getattr(tempfile, '_os').sys" + "tem('del ' + path)\n"),
        "os module reached by a literal lookup key: '_os'",
    ),
    (
        "getattr_os_path_os_system",
        _appended("    getattr(os.path, 'os').sys" + "tem('del ' + path)\n"),
        "os module reached by a literal lookup key: 'os'",
    ),
    (
        "globals_subscript_os_system",
        _appended("    globals()['os'].sys" + "tem('del ' + path)\n"),
        "os module reached by a literal lookup key: 'os'",
    ),
    (
        "namespace_name_subscript_os_system",
        _appended("    n = globals()\n    n['os'].sys" + "tem('del ' + path)\n"),
        "os module reached by a literal lookup key: 'os'",
    ),
    (
        "import_os_path_os_system",
        _swapped(
            _appended("    os.sys" + "tem('del ' + path)\n"),
            _IMPORT_OS_LINE,
            _IMPORT_OS_PATH_LINE,
        ),
        "dotted os import outside the allowlist: os.sys" + "tem",
    ),
    (
        "import_os_path_os_bound_to_a_name",
        _swapped(
            _appended("    x = os\n    x.sys" + "tem('del ' + path)\n"),
            _IMPORT_OS_LINE,
            _IMPORT_OS_PATH_LINE,
        ),
        "dotted os import loaded other than as an attribute's value: os",
    ),
    # R5-WR42-03 (implementing R4 Q1/Q2 as ruled): rule (c)'s two refusals with no plant.
    (
        "namespace_annotated_binding",
        _appended("    n: dict = globals()\n    n.get('x')\n"),
        "namespace call used other than as a subscript or one direct binding: globals",
    ),
    (
        "namespace_bound_twice",
        _appended("    n = globals()\n    n = globals()\n    n['x']\n"),
        "namespace name bound more than once: n",
    ),
    # Re-verification ruling Q1 "Allowlist, test-only (Recommended)": tempfile and pathlib take
    # the os allowlist; plants 1-7 are the seven ruled forms, 8-12 cover each rule branch, and
    # 13-15 are rule (f), per ruling Q2 "Plan + rule f; accept O-2 (Recommended)".
    (
        "tempfile_shutil_copyfile",
        _appended("    tempfile._shu" + "til.copy" + "file(other, path)\n"),
        "module attribute outside the allowlist: tempfile._shu" + "til",
    ),
    (
        "tempfile_shutil_move",
        _appended("    tempfile._shu" + "til.mo" + "ve(other, path)\n"),
        "module attribute outside the allowlist: tempfile._shu" + "til",
    ),
    (
        "from_tempfile_import_shutil_copy2",
        _appended("    _shu" + "til.co" + "py2(other, path)\n")
        + "\nfrom tempfile im"
        + "port _shu"
        + "til\n",
        "module import outside the allowlist: tempfile._shu" + "til",
    ),
    (
        "getattr_tempfile_shutil_copyfile",
        _appended("    getattr(tempfile, '_shu" + "til').copy" + "file(other, path)\n"),
        "module attribute outside the allowlist: tempfile._shu" + "til",
    ),
    (
        "tempfile_temporarydirectory_rmtree",
        _appended("    tempfile.TemporaryDirectory._rm" + "tree(path)\n"),
        "module attribute outside the allowlist: tempfile.TemporaryDirectory",
    ),
    (
        "import_pathlib_io_fileio_w",
        _appended("    im" + "port pathlib\n    pathlib.io.File" + "IO(path, 'w')\n"),
        "module attribute outside the allowlist: pathlib.io",
    ),
    (
        "tempfile_io_fileio_w",
        _appended("    tempfile._io.File" + "IO(path, 'w')\n"),
        "module attribute outside the allowlist: tempfile._io",
    ),
    (
        "import_tempfile_as_t_shutil",
        _appended("    im" + "port tempfile as t\n    t._shu" + "til.copy" + "file(other, path)\n"),
        "module attribute outside the allowlist: tempfile._shu" + "til",
    ),
    (
        "import_pathlib_dotted_io_fileio_w",
        _appended("    im" + "port pathlib._local\n    pathlib.io.File" + "IO(path, 'w')\n"),
        "module attribute outside the allowlist: pathlib.io",
    ),
    (
        "tempfile_module_bound_to_a_name",
        _appended("    m = tempfile\n    m._shu" + "til.copy" + "file(other, path)\n"),
        "module loaded other than as an attribute's value: tempfile",
    ),
    (
        "from_pathlib_import_io_fileio_w",
        _appended("    io.File" + "IO(path, 'w')\n") + "\nfrom pathlib im" + "port io\n",
        "module import outside the allowlist: pathlib.io",
    ),
    (
        "from_tempfile_import_star",
        _appended("    TemporaryDirectory._rm" + "tree(path)\n")
        + "\nfrom tempfile im"
        + "port *\n",
        "module import outside the allowlist: tempfile.*",
    ),
    (
        "globals_subscript_tempfile",
        _appended("    globals()['tempfile']._shu" + "til.copy" + "file(other, path)\n"),
        "module reached by a literal lookup key: 'tempfile'",
    ),
    (
        "namespace_name_subscript_tempfile",
        _appended("    n = globals()\n    n['tempfile']._io.File" + "IO(path, 'w')\n"),
        "module reached by a literal lookup key: 'tempfile'",
    ),
    (
        "getattr_key_pathlib",
        _appended("    getattr(sys.modules[__name__], 'pathlib').io.File" + "IO(path, 'w')\n"),
        "module reached by a literal lookup key: 'pathlib'",
    ),
    # Round-6 ruling "Close all 3 test-only, then close (Recommended)", WR-03: 'open' joins the
    # literal getattr exact-name list.
    (
        "getattr_path_open_w",
        _appended("    getattr(Path(path), '" + _OPEN + "')('w').close()\n"),
        "exact mutating lookup: '" + _OPEN + "'",
    ),
)
# Round-6 ruling "Close all 3 test-only, then close (Recommended)", rule (g): plants 1-3 are the
# R6-WR42-01 forms, 4 is R6-WR42-02, and 5-7 cover the function and async-function branches.
MODULE_LEVEL_IMPORT_PLANTS: Final[tuple[tuple[str, str, str], ...]] = (
    (
        "class_body_import_tempfile_shutil_copyfile",
        _appended("    H.tempfile._shu" + "til.copy" + "file(other, path)\n")
        + "\n\nclass H:\n    im"
        + "port tempfile\n",
        "import in a class body: tempfile",
    ),
    (
        "class_body_import_tempfile_as_t_shutil_move",
        _appended("    H.t._shu" + "til.mo" + "ve(other, path)\n")
        + "\n\nclass H:\n    im"
        + "port tempfile as t\n",
        "import in a class body: tempfile as t",
    ),
    (
        "class_body_import_pathlib_as_p_fileio_w",
        _appended("    H().go(path)\n")
        + "\n\nclass H:\n    im"
        + "port pathlib as p\n\n    def go(self, q):\n"
        + "        self.p.io.File"
        + "IO(q, 'w')\n",
        "import in a class body: pathlib as p",
    ),
    (
        "class_body_import_os_as_o_system",
        _appended("    H.o.sys" + "tem('x')\n") + "\n\nclass H:\n    im" + "port os as o\n",
        "import in a class body: os as o",
    ),
    (
        "function_body_import_os",
        _appended("    im" + "port os\n    os.close(fd)\n"),
        "import in a function body: os",
    ),
    (
        "function_body_from_tempfile_import_mkstemp",
        _appended("    from tempfile im" + "port mkstemp\n    mkstemp()\n"),
        "import in a function body: tempfile.mkstemp",
    ),
    (
        "async_function_body_import_os",
        _appended("    return\n")
        + "\n\nasync def later(fd):\n    im"
        + "port os\n    os.close(fd)\n",
        "import in a function body: os",
    ),
)


def test_the_store_offers_no_delete_and_no_overwrite() -> None:
    assert record_mutation_problems(STORE_MODULE) == []


def test_the_no_delete_gate_passes_a_clean_synthetic_store(tmp_path: Path) -> None:
    clean = tmp_path / "clean_store.py"
    clean.write_bytes(_CLEAN_STORE.encode("utf-8"))
    assert record_mutation_problems(clean) == []


def test_the_store_imports_only_at_module_level() -> None:
    assert module_level_import_problems(STORE_MODULE) == []


def test_the_module_level_import_gate_passes_a_clean_synthetic_store(tmp_path: Path) -> None:
    clean = tmp_path / "clean_store.py"
    clean.write_bytes(_CLEAN_STORE.encode("utf-8"))
    assert module_level_import_problems(clean) == []


@pytest.mark.parametrize(
    ("name", "text", "expected"), MUTATION_PLANTS, ids=[plant[0] for plant in MUTATION_PLANTS]
)
def test_the_no_delete_gate_fires_on_planted_modules(
    tmp_path: Path, name: str, text: str, expected: str
) -> None:
    assert text != _CLEAN_STORE, name
    planted = tmp_path / f"{name}.py"
    planted.write_bytes(text.encode("utf-8"))
    problems = record_mutation_problems(planted)
    assert expected in problems, (name, problems)


@pytest.mark.parametrize(
    ("name", "text", "expected"),
    MODULE_LEVEL_IMPORT_PLANTS,
    ids=[plant[0] for plant in MODULE_LEVEL_IMPORT_PLANTS],
)
def test_the_module_level_import_gate_fires_on_planted_modules(
    tmp_path: Path, name: str, text: str, expected: str
) -> None:
    assert text != _CLEAN_STORE, name
    planted = tmp_path / f"{name}.py"
    planted.write_bytes(text.encode("utf-8"))
    problems = module_level_import_problems(planted)
    assert expected in problems, (name, problems)


def test_the_mutating_import_rule_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R2-WR42-02 disarm leg, in memory only: with the import rule cleared, the
    `from_os_import_unlink_as_kill` plant reads no such problem; armed, it does."""
    plants = {name: (text, expected) for name, text, expected in MUTATION_PLANTS}
    text, expected = plants["from_os_import_unlink_as_kill"]
    planted = tmp_path / "import_alias_plant.py"
    planted.write_bytes(text.encode("utf-8"))
    assert expected in record_mutation_problems(planted)
    monkeypatch.setattr(sys.modules[__name__], "MUTATING_IMPORT_RULE_ARMED", False)
    disarmed = record_mutation_problems(planted)
    assert not any(problem.startswith("mutating import:") for problem in disarmed), disarmed


_OS_ATTRIBUTE_PREFIXES: Final[tuple[str, ...]] = (
    "os attribute outside the allowlist:",
    "banned attribute:",
    "star import from",
    "os loaded other than",
)


def test_the_os_allowlist_rule_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R3-WR42-01/04 disarm leg, in memory only: with the os attribute rule cleared, the
    renamed-function, shell and star-import plants read none of its problems; armed, each does."""
    plants = {name: (text, expected) for name, text, expected in MUTATION_PLANTS}
    names = ("os_remove_bound_to_a_name", "os_system_shell_delete", "from_os_import_star")
    planted: list[tuple[Path, str]] = []
    for name in names:
        text, expected = plants[name]
        path = tmp_path / f"{name}.py"
        path.write_bytes(text.encode("utf-8"))
        assert expected in record_mutation_problems(path), name
        planted.append((path, name))
    monkeypatch.setattr(sys.modules[__name__], "OS_ATTRIBUTE_RULE_ARMED", False)
    for path, name in planted:
        disarmed = record_mutation_problems(path)
        leaked = [problem for problem in disarmed if problem.startswith(_OS_ATTRIBUTE_PREFIXES)]
        assert leaked == [], (name, disarmed)


_LITERAL_LOOKUP_PREFIXES: Final[tuple[str, ...]] = (
    "non-literal lookup key:",
    "exact mutating lookup:",
    "dispatch",
    "lookup function bound or passed:",
    "__dict__ access",
)


def test_the_literal_lookup_rule_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R3-WR42-02 disarm leg, in memory only: with the literal-lookup rule cleared, the local
    loop, module-level tuple and computed-name plants read none of its problems; armed, each
    does."""
    plants = {name: (text, expected) for name, text, expected in MUTATION_PLANTS}
    names = (
        "globals_loop_over_a_local_tuple",
        "module_checks_tuple_naming_remove_temporary",
        "getattr_computed_name_non_os",
    )
    planted: list[tuple[Path, str]] = []
    for name in names:
        text, expected = plants[name]
        path = tmp_path / f"{name}.py"
        path.write_bytes(text.encode("utf-8"))
        assert expected in record_mutation_problems(path), name
        planted.append((path, name))
    monkeypatch.setattr(sys.modules[__name__], "LITERAL_LOOKUP_RULE_ARMED", False)
    for path, name in planted:
        disarmed = record_mutation_problems(path)
        leaked = [problem for problem in disarmed if problem.startswith(_LITERAL_LOOKUP_PREFIXES)]
        assert leaked == [], (name, disarmed)


_ROUND_FOUR_LEGS: Final[tuple[tuple[str, tuple[str, ...], tuple[str, ...]], ...]] = (
    (
        "FROM_OS_IMPORT_RULE_ARMED",
        ("from_os_import_system_as_s", "from_os_import_open_as_o"),
        ("os import outside the allowlist:",),
    ),
    (
        "OS_REEXPORT_RULE_ARMED",
        ("tempfile_os_system", "os_path_os_system", "from_tempfile_import_os_as_t"),
        ("os module reached as an attribute:", "os module imported by name:"),
    ),
    (
        "NAMESPACE_BINDING_RULE_ARMED",
        ("globals_get_remove_temporary", "namespace_name_re_aliased", "vars_of_tempfile_os"),
        (
            "attribute of a namespace:",
            "namespace used other than",
            "namespace call",
            "namespace name bound more than once:",
        ),
    ),
)


def test_the_round_four_rules_are_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R4 disarm leg (ruling R4 Q1, clarified Q2), in memory only: each R4 flag is cleared in
    turn, with the other two armed, and that rule's plants then read none of its problems;
    armed, each reads its expected problem."""
    plants = {name: (text, expected) for name, text, expected in MUTATION_PLANTS}
    for flag, names, prefixes in _ROUND_FOUR_LEGS:
        planted: list[tuple[Path, str]] = []
        for name in names:
            text, expected = plants[name]
            path = tmp_path / f"{flag}_{name}.py"
            path.write_bytes(text.encode("utf-8"))
            assert expected in record_mutation_problems(path), (flag, name)
            planted.append((path, name))
        monkeypatch.setattr(sys.modules[__name__], flag, False)
        for path, name in planted:
            disarmed = record_mutation_problems(path)
            leaked = [problem for problem in disarmed if problem.startswith(prefixes)]
            assert leaked == [], (flag, name, disarmed)
        monkeypatch.setattr(sys.modules[__name__], flag, True)


_ROUND_FIVE_LEGS: Final[tuple[tuple[str, tuple[str, ...]], ...]] = (
    (
        "OS_LOOKUP_KEY_RULE_ARMED",
        (
            "getattr_tempfile_os_system",
            "getattr_os_path_os_system",
            "globals_subscript_os_system",
            "namespace_name_subscript_os_system",
        ),
    ),
    (
        "OS_DOTTED_IMPORT_RULE_ARMED",
        ("import_os_path_os_system", "import_os_path_os_bound_to_a_name"),
    ),
)
_FALL_THROUGH_PREFIX: Final[str] = "namespace call used other than as a subscript or one direct"


def _write_plants(tmp_path: Path, tag: str, names: tuple[str, ...]) -> list[tuple[Path, str, str]]:
    plants = {name: (text, expected) for name, text, expected in MUTATION_PLANTS}
    written: list[tuple[Path, str, str]] = []
    for name in names:
        text, expected = plants[name]
        path = tmp_path / f"{tag}_{name}.py"
        path.write_bytes(text.encode("utf-8"))
        written.append((path, name, expected))
    return written


def test_the_round_five_rules_are_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """R5 disarm leg (ruling R5 Q1, and R5-WR42-03), in memory only, through `monkeypatch`.

    * Each R5 flag is cleared in turn, with every other rule armed. Armed, each of its plants
      reads its expected problem; disarmed, each reads `[]`, so the new rule is the only thing
      that catches it.
    * Rule (c)'s two newly planted refusals are each disarmed alone: `_bindings_of` forced to 1
      (the bound-once check), and the fall-through message dropped. Each plant then loses its
      expected problem only under its own branch's mutant, and keeps it under the other's."""
    module = sys.modules[__name__]
    for flag, names in _ROUND_FIVE_LEGS:
        planted = _write_plants(tmp_path, flag, names)
        for path, name, expected in planted:
            assert expected in record_mutation_problems(path), (flag, name)
        monkeypatch.setattr(module, flag, False)
        for path, name, _expected in planted:
            assert record_mutation_problems(path) == [], (flag, name)
        monkeypatch.setattr(module, flag, True)

    (annotated, _, annotated_expected), (twice, _, twice_expected) = _write_plants(
        tmp_path, "rule_c", ("namespace_annotated_binding", "namespace_bound_twice")
    )
    assert record_mutation_problems(annotated) == [annotated_expected]
    assert set(record_mutation_problems(twice)) == {twice_expected}

    monkeypatch.setattr(module, "_bindings_of", lambda name, scope: 1)
    assert record_mutation_problems(twice) == []
    assert annotated_expected in record_mutation_problems(annotated)
    monkeypatch.undo()

    original = namespace_binding_problems

    def without_fall_through(tree: ast.AST, parents: dict[ast.AST, ast.AST]) -> list[str]:
        found = original(tree, parents)
        return [problem for problem in found if not problem.startswith(_FALL_THROUGH_PREFIX)]

    monkeypatch.setattr(module, "namespace_binding_problems", without_fall_through)
    assert record_mutation_problems(annotated) == []
    assert twice_expected in record_mutation_problems(twice)


# D50-11 R5-IN42-02/03: research's plant (50-RESEARCH.md:501-508) and the review's reproduction
# (42-REVIEW-5.md:210-212) are the R5-IN42-02 shapes, a name bound to a namespace call in one
# scope and re-used in another. P0's rule (c), restored by ruling R50-25, reports them, which
# fails closed; that false positive is accepted as debt under R50-25.
NAMESPACE_IN_ANOTHER_SCOPE: Final[str] = (
    "def f():\n"
    "    namespace = globals()\n"
    '    return namespace["x"]\n'
    "namespace = {}\n"
    "def g():\n"
    '    return namespace.get("x")\n'
)
NAMESPACE_SHADOWED_BY_A_PARAMETER: Final[str] = (
    "def extra():\n"
    "    namespace = globals()\n"
    "    def g2(namespace):\n"
    "        return namespace.get('x')\n"
    "    return namespace['x']\n"
)
NAMESPACE_ATTRIBUTE_IN_ITS_SCOPE: Final[str] = (
    'def h():\n    namespace = globals()\n    return namespace.get("x")\n'
)
NAMESPACE_NAME_BOUND_TWICE: Final[str] = (
    'def k():\n    n = globals()\n    n = globals()\n    return n["x"]\n'
)
# Ruling R50-25 "Revert rule (c) to P0 (Recommended)": every scope escape found in review is a
# must-fail plant that P0's rule (c) reports: 50-REVIEW.md CR50-C1 (the `c1_` rows, copied from
# the R50-14 plants), 50-REVIEW-R2.md CR50R2-C1/C2 (the `r2_` rows), the plan-check findings W7
# and B1 under R50-23 (the `comp_` rows) and the class-body family under R50-25 (the `class_`
# rows). Each reaches `os` when run. The class-attribute plants are the round-3 plan check's B1
# under ruling R50-26 "Add one fail-closed rule in 50-15 (Recommended)": P0 and the R50-03 rule
# both give `[]` for each, and only the class-body rule reports them.
NAMESPACE_SCOPE_ESCAPE_PLANTS: Final[tuple[tuple[str, str, tuple[str, ...]], ...]] = (
    (
        "c1_default",
        (
            "namespace = globals()\n"
            "def g(namespace=namespace):\n"
            '    return namespace.get("o" + "s")\n'
        ),
        (
            "namespace name bound more than once: namespace",
            "namespace used other than as a subscript value: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "c1_lambda",
        (
            "namespace = globals()\n"
            'f = lambda namespace=namespace: namespace.get("os")\n'
        ),
        (
            "namespace name bound more than once: namespace",
            "namespace used other than as a subscript value: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "c1_decorator",
        (
            "namespace = globals()\n"
            '@namespace.get("os").__class__\n'
            "def g():\n"
            "    namespace = 0\n"
            "    return namespace\n"
        ),
        (
            "namespace name bound more than once: namespace",
            "namespace used other than as a subscript value: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "c1_global",
        (
            "namespace = globals()\n"
            "def g():\n"
            "    global namespace\n"
            "    if False:\n"
            "        namespace = 0\n"
            "    return namespace.copy()\n"
        ),
        (
            "namespace name bound more than once: namespace",
            "attribute of a namespace: copy",
        ),
    ),
    (
        "c1_nonlocal",
        (
            "def f():\n"
            "    namespace = globals()\n"
            "    def g():\n"
            "        nonlocal namespace\n"
            "        if False:\n"
            "            namespace = 0\n"
            '        return namespace.get("os")\n'
            "    return g\n"
        ),
        (
            "namespace name bound more than once: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "r2_lambda_default",
        (
            "namespace = globals()\n"
            'def g(f=lambda: namespace.get("o" + "s")):\n'
            "    namespace = 0\n"
            "    return f\n"
        ),
        (
            "namespace name bound more than once: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "r2_lambda_decorator",
        (
            "namespace = globals()\n"
            '@(lambda fn: namespace.get("o" + "s"))\n'
            "def g():\n"
            "    namespace = 0\n"
            "    return namespace\n"
        ),
        (
            "namespace name bound more than once: namespace",
            "namespace used other than as a subscript value: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "r2_lambda_kw_default",
        (
            "namespace = globals()\n"
            "def g(*, f=lambda: namespace.copy()):\n"
            "    namespace = 0\n"
            "    return f\n"
        ),
        (
            "namespace name bound more than once: namespace",
            "attribute of a namespace: copy",
        ),
    ),
    (
        "r2_lambda_beside_param",
        (
            "namespace = globals()\n"
            'def g(namespace=None, f=lambda: namespace.get("os")):\n'
            "    return f\n"
        ),
        (
            "namespace name bound more than once: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "r2_lambda_own_default",
        (
            "namespace = globals()\n"
            'h = lambda namespace=0, f=lambda: namespace.get("os"): f\n'
        ),
        (
            "namespace name bound more than once: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "r2_type_param_bound",
        (
            "namespace = globals()\n"
            'def g[T: namespace.get("os")]():\n'
            "    namespace = 0\n"
            "    return namespace\n"
        ),
        (
            "namespace name bound more than once: namespace",
            "namespace used other than as a subscript value: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "comp_in_body",
        (
            "namespace = globals()\n"
            "def f():\n"
            "    [namespace for namespace in ()]\n"
            '    return namespace.get("os")\n'
        ),
        (
            "namespace name bound more than once: namespace",
            "namespace used other than as a subscript value: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "comp_in_nested_default",
        (
            "namespace = globals()\n"
            "def f():\n"
            "    def g(x=[namespace for namespace in ()]):\n"
            "        pass\n"
            '    return namespace.get("os")\n'
        ),
        (
            "namespace name bound more than once: namespace",
            "namespace used other than as a subscript value: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "comp_in_type_param_bound",
        (
            "namespace = globals()\n"
            "def f():\n"
            "    def g[T: [namespace for namespace in ()]]():\n"
            "        pass\n"
            '    return namespace.get("os")\n'
        ),
        (
            "namespace name bound more than once: namespace",
            "namespace used other than as a subscript value: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "comp_reads_through_its_target",
        (
            "namespace = globals()\n"
            "def f():\n"
            '    return [namespace.get("os") for namespace in (namespace,)]\n'
        ),
        (
            "namespace name bound more than once: namespace",
            "attribute of a namespace: get",
            "namespace used other than as a subscript value: namespace",
        ),
    ),
    (
        "class_in_f_binds",
        (
            "namespace = globals()\n"
            "def f():\n"
            "    class C:\n"
            "        namespace = 0\n"
            '    return namespace.get("os")\n'
        ),
        (
            "namespace name bound more than once: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "class_in_f_method",
        (
            "namespace = globals()\n"
            "def f():\n"
            "    class C:\n"
            "        namespace = 0\n"
            "        def m(self):\n"
            '            return namespace.get("os")\n'
            "    return C().m()\n"
        ),
        (
            "namespace name bound more than once: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "class_in_f_for_loop",
        (
            "namespace = globals()\n"
            "def f():\n"
            "    class C:\n"
            "        for namespace in ():\n"
            "            pass\n"
            '    return namespace.get("os")\n'
        ),
        (
            "namespace name bound more than once: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "class_in_f_import",
        (
            "namespace = globals()\n"
            "def f():\n"
            "    class C:\n"
            "        import json as namespace\n"
            '    return namespace.get("os")\n'
        ),
        (
            "namespace name bound more than once: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "class_load_name",
        (
            "namespace = globals()\n"
            "def f():\n"
            "    namespace = 0\n"
            "    class C:\n"
            '        x = namespace.get("os")\n'
            "        namespace = 1\n"
            "    return C.x\n"
        ),
        (
            "namespace name bound more than once: namespace",
            "attribute of a namespace: get",
        ),
    ),
    (
        "class_with_comp_in_f",
        (
            "namespace = globals()\n"
            "def f():\n"
            "    class C:\n"
            "        x = [0 for namespace in ()]\n"
            '    return namespace.get("os")\n'
        ),
        (
            "namespace name bound more than once: namespace",
            "attribute of a namespace: get",
        ),
    ),
)
NAMESPACE_CLASS_BODY_PLANTS: Final[tuple[tuple[str, str, tuple[str, ...]], ...]] = (
    (
        "class_attr_folded",
        (
            "class C:\n"
            "    namespace = globals()\n"
            'x = C.namespace.get("o" + "s")\n'
        ),
        ("namespace bound in a class body",),
    ),
    (
        "class_attr_literal",
        (
            "class C:\n"
            "    namespace = globals()\n"
            'x = C.namespace.get("os")\n'
        ),
        ("namespace bound in a class body",),
    ),
    (
        "class_attr_in_function",
        (
            "def f():\n"
            "    class C:\n"
            "        namespace = globals()\n"
            '    return C.namespace.get("o" + "s")\n'
        ),
        ("namespace bound in a class body",),
    ),
    (
        "class_attr_via_self",
        (
            "class C:\n"
            "    namespace = globals()\n"
            "    def m(self):\n"
            '        return self.namespace.get("o" + "s")\n'
        ),
        ("namespace bound in a class body",),
    ),
    (
        "class_attr_values",
        (
            "class C:\n"
            "    namespace = globals()\n"
            "x = C.namespace.values()\n"
        ),
        ("namespace bound in a class body",),
    ),
)


def _namespace_rule_on(source: str) -> list[str]:
    tree = ast.parse(source)
    return namespace_binding_problems(tree, _parents(tree))


def test_a_namespace_name_is_resolved_in_its_binding_scope() -> None:
    """Ruling R50-25, rule (c) reverted to P0: `_bindings_of` counts a binding anywhere in its
    binding scope, and loads are policed module-wide. The first two plants are the R5-IN42-02
    false positive, which fails closed and is accepted as debt under R50-25. The name is kept
    because the Nyquist baseline evidence selects it (50-15 orchestrator reading 2)."""
    assert _namespace_rule_on(NAMESPACE_IN_ANOTHER_SCOPE) == ["attribute of a namespace: get"]
    assert _namespace_rule_on(NAMESPACE_SHADOWED_BY_A_PARAMETER) == [
        "namespace name bound more than once: namespace",
        "attribute of a namespace: get",
    ]
    assert _namespace_rule_on(NAMESPACE_ATTRIBUTE_IN_ITS_SCOPE) == [
        "attribute of a namespace: get"
    ]
    assert _namespace_rule_on(NAMESPACE_NAME_BOUND_TWICE) == [
        "namespace name bound more than once: n"
    ]


def test_the_namespace_scope_rule_is_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Rulings R50-25 and R50-26, S9, in memory only, through `monkeypatch`: each escape plant
    gives its list. With `_bindings_of` forced to 1, only the bound-more-than-once message goes.
    With `NAMESPACE_BINDING_RULE_ARMED` cleared, the whole gate gives `[]`. With
    `NAMESPACE_REPORT_ONCE_ARMED` cleared, a name bound twice reports twice. With
    `NAMESPACE_CLASS_BODY_RULE_ARMED` cleared, each class-attribute plant gives `[]`. Restored,
    every plant gives its list again. The name is kept because the Nyquist baseline evidence
    selects it (50-15 orchestrator reading 2)."""
    module = sys.modules[__name__]
    for label, source, expected in NAMESPACE_SCOPE_ESCAPE_PLANTS:
        assert _namespace_rule_on(source) == list(expected), label
    monkeypatch.setattr(module, "_bindings_of", lambda name, scope: 1)
    for label, source, expected in NAMESPACE_SCOPE_ESCAPE_PLANTS:
        assert _namespace_rule_on(source) == [
            p for p in expected if not p.startswith("namespace name bound more than once: ")
        ], label
    monkeypatch.undo()
    monkeypatch.setattr(module, "NAMESPACE_BINDING_RULE_ARMED", False)
    for label, source, _expected in NAMESPACE_SCOPE_ESCAPE_PLANTS:
        path = tmp_path / f"off_{label}.py"
        path.write_text(_CLEAN_STORE + "\n\n" + source, encoding="utf-8")
        assert record_mutation_problems(path) == [], label
    monkeypatch.undo()
    monkeypatch.setattr(module, "NAMESPACE_REPORT_ONCE_ARMED", False)
    assert _namespace_rule_on(NAMESPACE_NAME_BOUND_TWICE) == [
        "namespace name bound more than once: n",
        "namespace name bound more than once: n",
    ]
    monkeypatch.undo()
    monkeypatch.setattr(module, "NAMESPACE_CLASS_BODY_RULE_ARMED", False)
    for label, source, _expected in NAMESPACE_CLASS_BODY_PLANTS:
        assert _namespace_rule_on(source) == [], label
    monkeypatch.undo()
    for label, source, expected in (*NAMESPACE_SCOPE_ESCAPE_PLANTS, *NAMESPACE_CLASS_BODY_PLANTS):
        assert _namespace_rule_on(source) == list(expected), label
    assert _namespace_rule_on(NAMESPACE_NAME_BOUND_TWICE) == [
        "namespace name bound more than once: n"
    ]


def test_every_scope_escape_found_in_review_is_reported_by_rule_c(tmp_path: Path) -> None:
    """Ruling R50-25, rule (c) reverted to P0: every scope escape found in review is reported, by
    rule (c) alone and by the whole record-mutation gate. The four families are 50-REVIEW.md
    CR50-C1 (defaults, decorators, `global`, `nonlocal`), 50-REVIEW-R2.md CR50R2-C1/C2 (nested
    lambdas, type-parameter bounds), the comprehension family (R50-23) and the class-body family
    (R50-25)."""
    for label, source, expected in NAMESPACE_SCOPE_ESCAPE_PLANTS:
        assert _namespace_rule_on(source) == list(expected), label
        path = tmp_path / f"escape_{label}.py"
        path.write_text(_CLEAN_STORE + "\n\n" + source, encoding="utf-8")
        assert record_mutation_problems(path) == list(expected), label


def test_a_namespace_bound_in_a_class_body_is_reported(tmp_path: Path) -> None:
    """Ruling R50-26, the round-3 plan check's B1: a namespace call bound in a class body is
    reported as 'namespace bound in a class body', whatever the target, by rule (c) alone and by
    the whole record-mutation gate. P0 and the R50-03 rule both gave `[]` for each plant."""
    for label, source, expected in NAMESPACE_CLASS_BODY_PLANTS:
        assert _namespace_rule_on(source) == list(expected), label
        path = tmp_path / f"class_body_{label}.py"
        path.write_text(_CLEAN_STORE + "\n\n" + source, encoding="utf-8")
        assert record_mutation_problems(path) == list(expected), label


_MODULE_ALLOWLIST_LEGS: Final[tuple[tuple[str, tuple[str, ...]], ...]] = (
    (
        "MODULE_ATTRIBUTE_RULE_ARMED",
        (
            "tempfile_shutil_copyfile",
            "tempfile_shutil_move",
            "tempfile_temporarydirectory_rmtree",
            "import_pathlib_io_fileio_w",
            "tempfile_io_fileio_w",
            "import_tempfile_as_t_shutil",
            "import_pathlib_dotted_io_fileio_w",
        ),
    ),
    ("MODULE_GETATTR_KEY_RULE_ARMED", ("getattr_tempfile_shutil_copyfile",)),
    ("MODULE_LOADED_RULE_ARMED", ("tempfile_module_bound_to_a_name",)),
    (
        "MODULE_FROM_IMPORT_RULE_ARMED",
        (
            "from_tempfile_import_shutil_copy2",
            "from_pathlib_import_io_fileio_w",
            "from_tempfile_import_star",
        ),
    ),
    (
        "MODULE_LOOKUP_KEY_RULE_ARMED",
        (
            "globals_subscript_tempfile",
            "namespace_name_subscript_tempfile",
            "getattr_key_pathlib",
        ),
    ),
)


def test_the_module_allowlist_rules_are_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Re-verification ruling Q1 "Allowlist, test-only" and ruling Q2 rule (f) disarm leg, in
    memory only, through `monkeypatch`: each flag is cleared in turn, with every other rule
    armed. Armed, each of its plants reads exactly its expected problem; disarmed, each reads
    `[]`, so that rule is the only thing that catches it."""
    module = sys.modules[__name__]
    for flag, names in _MODULE_ALLOWLIST_LEGS:
        planted = _write_plants(tmp_path, flag, names)
        for path, name, expected in planted:
            assert record_mutation_problems(path) == [expected], (flag, name)
        monkeypatch.setattr(module, flag, False)
        for path, name, _expected in planted:
            assert record_mutation_problems(path) == [], (flag, name)
        monkeypatch.setattr(module, flag, True)


def _round_six_reads(path: Path) -> list[str]:
    return record_mutation_problems(path) + module_level_import_problems(path)


def test_the_round_six_rules_are_load_bearing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Round-6 ruling "Close all 3 test-only, then close (Recommended)" disarm leg, in memory
    only, through `monkeypatch`. Rule (g): with `MODULE_LEVEL_IMPORT_RULE_ARMED` cleared alone,
    each of its seven plants reads `[]`; armed, and again after restore, exactly its expected
    problem. WR-03: with `EXACT_MUTATING_NAMES` set to the set without `open`, the
    `getattr_path_open_w` plant reads `[]`; armed, and again after restore, exactly its problem."""
    module = sys.modules[__name__]
    level_plants = {name: (text, expected) for name, text, expected in MODULE_LEVEL_IMPORT_PLANTS}
    names = (
        "class_body_import_tempfile_shutil_copyfile",
        "class_body_import_tempfile_as_t_shutil_move",
        "class_body_import_pathlib_as_p_fileio_w",
        "class_body_import_os_as_o_system",
        "function_body_import_os",
        "function_body_from_tempfile_import_mkstemp",
        "async_function_body_import_os",
    )
    planted: list[tuple[Path, str, str]] = []
    for name in names:
        text, expected = level_plants[name]
        path = tmp_path / f"rule_g_{name}.py"
        path.write_bytes(text.encode("utf-8"))
        planted.append((path, name, expected))
    for path, name, expected in planted:
        assert _round_six_reads(path) == [expected], name
    monkeypatch.setattr(module, "MODULE_LEVEL_IMPORT_RULE_ARMED", False)
    for path, name, _expected in planted:
        assert _round_six_reads(path) == [], name
    monkeypatch.setattr(module, "MODULE_LEVEL_IMPORT_RULE_ARMED", True)
    for path, name, expected in planted:
        assert _round_six_reads(path) == [expected], name

    mutation_plants = {name: (text, expected) for name, text, expected in MUTATION_PLANTS}
    text, expected = mutation_plants["getattr_path_open_w"]
    open_plant = tmp_path / "wr_03_getattr_path_open_w.py"
    open_plant.write_bytes(text.encode("utf-8"))
    assert _round_six_reads(open_plant) == [expected]
    original = EXACT_MUTATING_NAMES
    monkeypatch.setattr(module, "EXACT_MUTATING_NAMES", original - {_OPEN})
    assert _round_six_reads(open_plant) == []
    monkeypatch.setattr(module, "EXACT_MUTATING_NAMES", original)
    assert _round_six_reads(open_plant) == [expected]


def test_the_store_module_is_in_the_network_sweep(tmp_path: Path) -> None:
    swept = [(path, f"hayes_verify.{path.stem}") for path in sorted(SRC.glob("run_service_*.py"))]
    stems = {path.stem for path, _name in swept}
    assert stems >= {
        "run_service_lifecycle",
        "run_service_request",
        "run_service_chain",
        "run_service_store",
    }, sorted(stems)
    assert network_reach_problems(swept) == []
    planted = _plant(tmp_path, "adds_socket", "im" + "port " + "sock" + "et\n")
    problems = network_reach_problems([planted])
    assert any("sock" + "et" in problem for problem in problems), problems


def test_the_store_module_reads_no_clock(tmp_path: Path) -> None:
    assert clock_reads(STORE_MODULE) == []
    planted = tmp_path / "clock_plant.py"
    planted.write_bytes(b"from datetime import datetime\n\nSTAMP = datetime.n" + b"ow()\n")
    assert clock_reads(planted) == ["clock_plant.py:3: call now"]
    imported = tmp_path / "time_plant.py"
    imported.write_bytes(b"im" + b"port time\n")
    assert clock_reads(imported) == ["time_plant.py:1: import time"]


def test_the_store_module_spells_no_discovery_or_outcome_token(tmp_path: Path) -> None:
    assert discovery_token_hits([STORE_MODULE]) == []
    assert outcome_token_hits([STORE_MODULE]) == []
    token_plant = tmp_path / "token_plant.py"
    token_plant.write_bytes(("# " + DISCOVERY_TOKENS[2] + "\n").encode("utf-8"))
    assert discovery_token_hits([token_plant]) == [f"token_plant.py: {DISCOVERY_TOKENS[2]}"]
    outcome_plant = tmp_path / "outcome_plant.py"
    outcome_plant.write_bytes(('X = "HUMAN_REVIEW' + '_REQUIRED"\n').encode("utf-8"))
    assert outcome_token_hits([outcome_plant]) == [
        "outcome_plant.py: constant " + "HUMAN_REVIEW" + "_REQUIRED"
    ]


def test_the_store_discovers_no_root_from_file_cwd_or_environment(tmp_path: Path) -> None:
    assert environment_reads(STORE_MODULE) == []
    plants = (
        ("cwd_plant", "from pathlib im" + "port Path\nROOT = Path.cw" + "d()\n", "2: cw" + "d"),
        ("environ_plant", "im" + "port os\nROOT = os.envi" + 'ron["X"]\n', "2: envi" + "ron"),
        ("location_plant", "ROOT = __fi" + "le__\n", "1: " + _MODULE_LOCATION_NAME),
    )
    for name, text, expected in plants:
        planted = tmp_path / f"{name}.py"
        planted.write_bytes(text.encode("utf-8"))
        assert environment_reads(planted) == [f"{name}.py:{expected}"], name


# D51-01 / R51-01 / HTST-04: rule (c) as a namespace allowlist for the store module, added beside
# the denylist `namespace_binding_problems` (R51-01 "Add beside the denylist (Recommended)"). The
# denylist, `record_mutation_problems` and R50-25's accepted false positive are unchanged, and
# nothing above this block calls the allowlist. D51-02: it binds the store module only. The pins
# below are the ten namespace sites of the store at the research measurement (51-RESEARCH.md 1.2).
NAMESPACE_ALLOWLIST_RULE_ARMED: Final = True
NAMESPACE_ATTRIBUTE_RULE_ARMED: Final = True
STORE_BINDER_FUNCTIONS: Final[frozenset[str]] = frozenset({"_identity_reaches", "_first_refusal"})
STORE_LITERAL_KEYS: Final[frozenset[str]] = frozenset(
    {
        "_identity_of",
        "_identity_walk_forms",
        "_resolved_location_is_not_local",
        "_identity_reaches",
        "_is_repository_root",
        "_first_refusal",
    }
)
STORE_DYNAMIC_SITES: Final[frozenset[tuple[str, str]]] = frozenset(
    {("_first_refusal", "predicate_name")}
)
NAMESPACE_ATTRIBUTE_NAMES: Final[frozenset[str]] = NAMESPACE_CALLS | {"__dict__", "modules"}
# (enclosing def, kind, key, line). A literal key is its repr, the one dynamic key is the bare
# name of the loop target, and a bind's key is the bound name.
STORE_NAMESPACE_SHAPES: Final[tuple[tuple[str, str, str, int], ...]] = (
    ("_first_refusal", "bind", "namespace", 325),
    ("_first_refusal", "name-subscript", "predicate_name", 327),
    ("_identity_reaches", "bind", "namespace", 206),
    ("_identity_reaches", "name-subscript", "'_identity_of'", 210),
    ("_identity_reaches", "name-subscript", "'_identity_of'", 219),
    ("_identity_reaches", "name-subscript", "'_identity_walk_forms'", 217),
    ("_root_outside_named_trees", "call-subscript", "'_identity_reaches'", 251),
    ("_root_outside_named_trees", "call-subscript", "'_resolved_location_is_not_local'", 249),
    ("_root_outside_protected_trees", "call-subscript", "'_is_repository_root'", 272),
    ("store_root_refusal", "call-subscript", "'_first_refusal'", 334),
)

# Family 6, self-key (R50-27): the probe's SELF_KEY texts byte for byte. P0 and the denylist give
# `[]` for each; five of the seven reach the real `os` module when executed.
NAMESPACE_SELF_KEY_PLANTS: Final[tuple[tuple[str, str], ...]] = (
    ("selfkey_globals", 'namespace = globals()\nx = globals()["namespace"].get("os")\n'),
    (
        "selfkey_globals_folded",
        'namespace = globals()\nx = globals()["namespace"].get("o" + "s")\n',
    ),
    (
        "selfkey_locals",
        (
            "def f():\n"
            "    namespace = locals()\n"
            '    return locals()["namespace"].get("os")\n'
            "x = f()\n"
        ),
    ),
    ("selfkey_vars", 'namespace = vars()\nx = vars()["namespace"].get("os")\n'),
    ("selfkey_name", 'namespace = globals()\nx = namespace["namespace"].get("os")\n'),
    (
        "selfkey_in_binder",
        (
            "def _first_refusal(checks):\n"
            "    namespace = globals()\n"
            '    return namespace["namespace"].get("os")\n'
            "x = _first_refusal(())\n"
        ),
    ),
    (
        "selfkey_in_binder_os_key",
        (
            "def _first_refusal(checks):\n"
            "    namespace = globals()\n"
            '    return namespace["os"]\n'
            "x = _first_refusal(())\n"
        ),
    ),
)
# R51-01 rule R1b: the two shapes the allowlist alone does not refuse (research 1.4(d)). Each
# carries its own import; the test prepends the os import line as for every other plant.
NAMESPACE_ATTRIBUTE_PLANTS: Final[tuple[tuple[str, str], ...]] = (
    ("builtins_globals", "im" + 'port builtins\nx = builtins.globals()["os"]\n'),
    ("sys_modules_dict", "im" + 'port sys\nx = sys.modules[__name__].__dict__["os"]\n'),
)
# The probe's other nine EXTRA texts (their leading os import is the one the test prepends) and
# three def, class and type-parameter bindings of the name.
NAMESPACE_EXTRA_SHAPE_PLANTS: Final[tuple[tuple[str, str], ...]] = (
    ("alias_function", 'g = globals\nx = g()["os"]\n'),
    ("walrus_bind", '(namespace := globals())\nx = namespace["os"]\n'),
    ("annassign", 'namespace: dict = globals()\nx = namespace["os"]\n'),
    ("tuple_target", 'namespace, y = globals(), 1\nx = namespace["os"]\n'),
    (
        "bind_in_if",
        (
            "def _first_refusal(c):\n"
            "    if c:\n"
            "        namespace = globals()\n"
            "    return namespace['_first_refusal']\n"
        ),
    ),
    (
        "second_bind_other_fn",
        (
            "def _first_refusal(c):\n"
            "    namespace = globals()\n"
            "    return namespace['_first_refusal']\n"
            "def other():\n"
            "    namespace = globals()\n"
            "    return namespace['_first_refusal']\n"
        ),
    ),
    ("star_args", "def f(*namespace):\n    return 1\n"),
    ("for_target", "for namespace in ():\n    pass\n"),
    ("with_target", "with " + _OPEN + "('x') as namespace:\n    pass\n"),
    ("class_named_namespace", "class namespace:\n    pass\n"),
    ("def_named_namespace", "def namespace():\n    pass\n"),
    ("type_param_named_namespace", "def f[namespace]():\n    pass\n"),
)
# The key-pin leg's plant: a called literal-key lookup inside a binder, refused only because the
# key `os` is not pinned (research 1.6 KEY_PIN_PLANT).
NAMESPACE_KEY_PIN_PLANT: Final[str] = (
    "def _first_refusal(checks):\n"
    "    namespace = globals()\n"
    '    return namespace["os"]()\n'
    "x = _first_refusal(())\n"
)
# Families 1-5 are selected from the existing tables by label, never copied (D51-01).
NAMESPACE_ALLOWLIST_FAMILIES: Final[tuple[tuple[str, tuple[str, ...]], ...]] = (
    (
        "1 defaults and decorators",
        tuple(label for label, *_ in NAMESPACE_SCOPE_ESCAPE_PLANTS if label.startswith("c1_")),
    ),
    (
        "2 lambdas and PEP 695",
        tuple(label for label, *_ in NAMESPACE_SCOPE_ESCAPE_PLANTS if label.startswith("r2_")),
    ),
    (
        "3 comprehension targets",
        tuple(label for label, *_ in NAMESPACE_SCOPE_ESCAPE_PLANTS if label.startswith("comp_")),
    ),
    (
        "4 class bodies",
        tuple(label for label, *_ in NAMESPACE_SCOPE_ESCAPE_PLANTS if label.startswith("class_")),
    ),
    ("5 class attributes", tuple(label for label, *_ in NAMESPACE_CLASS_BODY_PLANTS)),
    ("6 self-key", tuple(label for label, _source in NAMESPACE_SELF_KEY_PLANTS)),
)
_NAMESPACE_PLANT_SOURCES: Final[dict[str, str]] = {
    **{label: source for label, source, _expected in NAMESPACE_SCOPE_ESCAPE_PLANTS},
    **{label: source for label, source, _expected in NAMESPACE_CLASS_BODY_PLANTS},
    **dict(NAMESPACE_SELF_KEY_PLANTS),
}
NAMESPACE_ALLOWLIST_PLANTS: Final[tuple[tuple[str, str], ...]] = tuple(
    (label, _NAMESPACE_PLANT_SOURCES[label])
    for _family, labels in NAMESPACE_ALLOWLIST_FAMILIES
    for label in labels
)


def _allowlist_bound_names(node: ast.AST) -> list[str]:
    """`_bound_names` plus the name of a def or class and of a type parameter (research A9)."""
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return [node.name]
    type_parameters = tuple(
        getattr(ast, kind)
        for kind in ("TypeVar", "ParamSpec", "TypeVarTuple")
        if hasattr(ast, kind)
    )
    if type_parameters and isinstance(node, type_parameters):
        return [node.name]
    return _bound_names(node)


def namespace_allowlist_problems(
    tree: ast.AST, parents: dict[ast.AST, ast.AST]
) -> tuple[list[str], list[tuple[str, str, str, int]]]:
    """D51-01 / R51-01: the store's namespace uses, by allowlist. Returns (problems, inventory).

    R1: a `globals`, `vars` or `locals` name is only ever the callee of a call.
    R1b: no attribute is named `globals`, `vars`, `locals`, `__dict__` or `modules`.
    R2: a namespace call has no argument and is either `globals()` as the value of a called
    subscript with a pinned literal key (`call-subscript`), or `globals()` as the value of a
    one-target Assign to the name `namespace` that is a direct statement of a binder def (`bind`).
    R3: every load of `namespace` is the value of a called subscript inside a binder def whose key
    is pinned or is the pinned dynamic site (`name-subscript`); no attribute is named `namespace`;
    and the name is bound, by any form, exactly as many times as there are allowlisted binds.
    R4: the inventory of allowlisted sites is pinned by the real-module test.
    The rule reads a node, its parent and the nearest enclosing def's name only; it never decides
    which binding a name refers to (no scope resolution).
    """
    if not NAMESPACE_ALLOWLIST_RULE_ARMED:
        return [], []
    problems: list[str] = []
    inventory: list[tuple[str, str, str, int]] = []
    binds = 0

    def enclosing_def_name(node: ast.AST) -> str | None:
        current = parents.get(node)
        while current is not None:
            if isinstance(current, (ast.FunctionDef, ast.AsyncFunctionDef)):
                return current.name
            current = parents.get(current)
        return None

    def called_subscript(subscript: ast.AST) -> bool:
        up = parents.get(subscript)
        return (
            isinstance(subscript, ast.Subscript)
            and isinstance(subscript.ctx, ast.Load)
            and isinstance(up, ast.Call)
            and up.func is subscript
        )

    def pinned_key(subscript: ast.Subscript, name: str | None) -> str | None:
        key = subscript.slice
        if isinstance(key, ast.Constant) and isinstance(key.value, str):
            return repr(key.value) if key.value in STORE_LITERAL_KEYS else None
        if isinstance(key, ast.Name) and (name, key.id) in STORE_DYNAMIC_SITES:
            return key.id
        return None

    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id in NAMESPACE_CALLS:  # R1
            up = parents.get(node)
            if not (isinstance(up, ast.Call) and up.func is node):
                problems.append(f"namespace function used other than as a callee: {node.id}")
        if (  # R1b
            NAMESPACE_ATTRIBUTE_RULE_ARMED
            and isinstance(node, ast.Attribute)
            and node.attr in NAMESPACE_ATTRIBUTE_NAMES
        ):
            problems.append(f"attribute named as a namespace: {node.attr}")
        if not _is_namespace_call(node):  # R2
            continue
        assert isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
        name = enclosing_def_name(node)
        up = parents.get(node)
        if node.args or node.keywords:
            problems.append(f"namespace call with an argument: {node.func.id}")
            continue
        if node.func.id != "globals":
            problems.append(f"namespace call outside the allowlisted shapes: {node.func.id}")
            continue
        if (
            isinstance(up, ast.Subscript)
            and up.value is node
            and called_subscript(up)
            and isinstance(up.slice, ast.Constant)
        ):
            key = pinned_key(up, name)
            if key is not None:
                inventory.append((str(name), "call-subscript", key, node.lineno))
                continue
        binder = parents.get(up) if isinstance(up, ast.Assign) else None
        if (
            isinstance(up, ast.Assign)
            and up.value is node
            and len(up.targets) == 1
            and isinstance(up.targets[0], ast.Name)
            and up.targets[0].id == "namespace"
            and isinstance(binder, (ast.FunctionDef, ast.AsyncFunctionDef))
            and binder.name in STORE_BINDER_FUNCTIONS
            and up in binder.body
        ):
            binds += 1
            inventory.append((binder.name, "bind", "namespace", node.lineno))
            continue
        problems.append("namespace call outside the allowlisted shapes: globals")
    bound = 0
    for node in ast.walk(tree):  # R3
        bound += _allowlist_bound_names(node).count("namespace")
        if isinstance(node, ast.Attribute) and node.attr == "namespace":
            problems.append("attribute named namespace")
        if not (
            isinstance(node, ast.Name)
            and node.id == "namespace"
            and isinstance(node.ctx, ast.Load)
        ):
            continue
        up = parents.get(node)
        name = enclosing_def_name(node)
        if (
            isinstance(up, ast.Subscript)
            and up.value is node
            and called_subscript(up)
            and name in STORE_BINDER_FUNCTIONS
        ):
            key = pinned_key(up, name)
            if key is not None:
                inventory.append((str(name), "name-subscript", key, node.lineno))
                continue
        problems.append("namespace name used outside the allowlisted shapes: namespace")
    if bound != binds:
        problems.append(f"namespace bound {bound} times, {binds} allowlisted")
    for binder_name in sorted(STORE_BINDER_FUNCTIONS):
        count = sum(1 for row in inventory if row[0] == binder_name and row[1] == "bind")
        if count > 1:
            problems.append(f"{binder_name} binds namespace {count} times")
    return sorted(set(problems)), sorted(inventory)


def _allowlist_on(source: str) -> list[str]:
    tree = ast.parse(source)
    return namespace_allowlist_problems(tree, _parents(tree))[0]


def test_the_store_uses_exactly_the_pinned_namespace_shapes() -> None:
    tree = ast.parse(STORE_MODULE.read_text(encoding="utf-8"))
    problems, inventory = namespace_allowlist_problems(tree, _parents(tree))
    assert problems == []
    assert inventory == list(STORE_NAMESPACE_SHAPES)


def test_every_namespace_escape_family_is_refused_by_the_allowlist() -> None:
    counts = [len(labels) for _family, labels in NAMESPACE_ALLOWLIST_FAMILIES]
    assert counts == [5, 6, 4, 6, 5, 7]
    assert len(NAMESPACE_ALLOWLIST_PLANTS) == sum(counts) == 33
    plants = NAMESPACE_ALLOWLIST_PLANTS + NAMESPACE_ATTRIBUTE_PLANTS + NAMESPACE_EXTRA_SHAPE_PLANTS
    for label, source in plants:
        assert _allowlist_on(_IMPORT_OS_LINE + source) != [], label


def test_the_namespace_allowlist_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    module = sys.modules[__name__]
    store_source = STORE_MODULE.read_text(encoding="utf-8")
    for label, source in NAMESPACE_ALLOWLIST_PLANTS:
        assert _allowlist_on(_IMPORT_OS_LINE + source) != [], label
    assert _allowlist_on(_IMPORT_OS_LINE + NAMESPACE_KEY_PIN_PLANT) != []
    assert _allowlist_on(store_source) == []
    monkeypatch.setattr(module, "NAMESPACE_ALLOWLIST_RULE_ARMED", False)
    for label, source in NAMESPACE_ALLOWLIST_PLANTS:
        assert _allowlist_on(_IMPORT_OS_LINE + source) == [], label
    monkeypatch.undo()
    monkeypatch.setattr(module, "STORE_LITERAL_KEYS", STORE_LITERAL_KEYS | {"os"})
    assert _allowlist_on(_IMPORT_OS_LINE + NAMESPACE_KEY_PIN_PLANT) == []
    monkeypatch.undo()
    monkeypatch.setattr(module, "STORE_BINDER_FUNCTIONS", frozenset())
    assert _allowlist_on(store_source) != []
    monkeypatch.undo()
    for label, source in NAMESPACE_ALLOWLIST_PLANTS:
        assert _allowlist_on(_IMPORT_OS_LINE + source) != [], label
    assert _allowlist_on(_IMPORT_OS_LINE + NAMESPACE_KEY_PIN_PLANT) != []
    assert _allowlist_on(store_source) == []


def test_the_namespace_attribute_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    module = sys.modules[__name__]
    for label, source in NAMESPACE_ATTRIBUTE_PLANTS:
        assert _allowlist_on(_IMPORT_OS_LINE + source) != [], label
    monkeypatch.setattr(module, "NAMESPACE_ATTRIBUTE_RULE_ARMED", False)
    assert NAMESPACE_ALLOWLIST_RULE_ARMED is True
    for label, source in NAMESPACE_ATTRIBUTE_PLANTS:
        assert _allowlist_on(_IMPORT_OS_LINE + source) == [], label
    monkeypatch.undo()
    for label, source in NAMESPACE_ATTRIBUTE_PLANTS:
        assert _allowlist_on(_IMPORT_OS_LINE + source) != [], label


# CR51-C1 / R51-22 / R51-27 / HTST-04: the seventh namespace family. A namespace reached by a
# route that never writes `globals`, `vars`, `locals`, `__dict__` or `modules` is refused by two
# armed node rules beside the allowlist above: R5 (every call through a subscript, and every
# subscript of a call result, is a pinned STORE_NAMESPACE_SHAPES site) and the attribute-name
# allowlist (every attribute name is one the store already uses). CR51-W1 / R51-24: a plant of
# its own for each allowlist sub-rule no plant reached. CR51-I2 / R51-25: rule R3d holds the one
# dynamic key to a loop target over a parameter of its binder. No rule resolves a binding
# (D51-01); nothing above this block is changed.
NAMESPACE_SUBSCRIPT_CALL_RULE_ARMED: Final = True
STORE_ATTRIBUTE_RULE_ARMED: Final = True
NAMESPACE_DYNAMIC_KEY_RULE_ARMED: Final = True
# The `ast.Attribute` names of the store at P0 of plan 51-12, 69 names (R51-27).
STORE_ATTRIBUTE_NAMES: Final[frozenset[str]] = frozenset(
    {
        "AUTHORIZATION_ID_PATTERN",
        "AUTHORIZED",
        "COMMIT_SHA_PATTERN",
        "DIGEST_PATTERN",
        "JOURNAL_GENESIS_SHA256",
        "MANIFEST_RECORD_KIND",
        "RECEIVED",
        "RUN_ID_PATTERN",
        "SVC_CLOCK_INSTANT_INVALID",
        "VALIDATED",
        "__init__",
        "__name__",
        "absolute",
        "append",
        "casefold",
        "close",
        "code",
        "consumption_document",
        "consumption_name",
        "decode",
        "detail",
        "drive",
        "endswith",
        "evaluate_request",
        "event_for",
        "event_name",
        "exists",
        "fsync",
        "fullmatch",
        "get",
        "is_dir",
        "is_file",
        "is_junction",
        "is_legal",
        "is_symlink",
        "is_utc_instant",
        "isalpha",
        "isascii",
        "islink",
        "iterdir",
        "journal_entry_for",
        "journal_entry_name",
        "lexists",
        "link",
        "loads",
        "lstat",
        "manifest_document",
        "manifest_for",
        "manifest_is_well_formed",
        "mkdir",
        "mkstemp",
        "name",
        "parent",
        "parents",
        "parts",
        "path",
        "read_bytes",
        "realpath",
        "record_bytes",
        "relative_to",
        "sha256_hex",
        "st_dev",
        "st_ino",
        "startswith",
        "stat",
        "un" + "link",
        "verify_chain",
        "verify_journal",
        "write",
    }
)
# R51-27's run prefixed three plants with this generator (R51-29: copied verbatim into the plan).
_NAMESPACE_REACH_GEN: Final[str] = "\n\ndef _gen():\n    yield 0\n"
# The 14 rows of R51-27's run outside the 33 family plants, in the run's order.
NAMESPACE_REACH_PLANTS: Final[tuple[tuple[str, str], ...]] = (
    (
        "C1_review_subscript",
        _NAMESPACE_REACH_GEN
        + "\n\ndef _probe(command):\n    return "
        "_gen().gi_frame.f_builtins['glob' + 'als']()['o' + 's']."
        + "sys"
        + "tem(command)\n",
    ),
    ("rv1_dunder_globals_attr", "def f():\n    pass\nx = f.__globals__['os']\n"),
    ("rv1_frame_f_globals", "im" + "port sys\nx = sys._getframe(0).f_globals['os']\n"),
    ("rv1_inspect_frame", "im" + "port inspect\nx = inspect.currentframe().f_globals['os']\n"),
    ("rv1_from_builtins_alias", "from builtins im" + "port globals as g\nx = g()['os']\n"),
    (
        "rv1_builtins_subscript",
        "x = __builtins__['glob' + 'als']()['os'] if isinstance(__builtins__, dict) else 0\n",
    ),
    (
        "rv1_getattr_builtins",
        "im" + "port builtins\nx = getattr(builtins, 'glob' + 'als')()['os']\n",
    ),
    ("rv1_eval_globals", "x = " + "ev" + "al('glob' + 'als()')['os']\n"),
    (
        "rv1_dynamic_site_assigned",
        (
            "def _first_refusal(checks):\n"
            "    namespace = globals()\n"
            "    predicate_name = 'os'\n"
            "    return namespace[predicate_name]\n"
            "x = _first_refusal(())\n"
        ),
    ),
    (
        "rv1_dynamic_site_called_param",
        (
            "def _first_refusal(predicate_name):\n"
            "    namespace = globals()\n"
            "    return namespace[predicate_name]()\n"
        ),
    ),
    ("rv1_pinned_key_rebound", "_identity_of = os.getcwd\nx = globals()['_identity_of']()\n"),
    ("rv1_lambda_globals_attr", "x = (lambda: 0).__globals__['os']\n"),
    (
        "B1_get_chain",
        _NAMESPACE_REACH_GEN + "\n\ndef _later(command):\n    return "
        "_gen().gi_frame.f_builtins.get('glob' + 'als')().get('o' + 's')\n",
    ),
    (
        "B1_name_steps",
        _NAMESPACE_REACH_GEN + "\n\ndef _later(command):\n    b = _gen().gi_frame.f_builtins\n"
        "    gl = b['glob' + 'als']\n    ns = gl()\n    return ns['o' + 's']\n",
    ),
)
# The 47 plants of R51-27's run: the 14 above, then the 33 family plants by reference.
NAMESPACE_REACH_RUN_PLANTS: Final[tuple[tuple[str, str], ...]] = NAMESPACE_REACH_PLANTS + tuple(
    ("fam_" + label, source) for label, source in NAMESPACE_ALLOWLIST_PLANTS
)
# The four round-1 plants outside R51-27's run.
NAMESPACE_REACH_EXTRA_PLANTS: Final[tuple[tuple[str, str], ...]] = (
    (
        "reach_f_builtins_call",
        "def _gen():\n    yield 1\ndef _later(command):\n"
        "    _gen().gi_frame.f_builtins['glob' + 'als']()['o' + 's']."
        + "sys"
        + "tem(command)\n",
    ),
    (
        "reach_f_builtins",
        (
            "def _gen():\n    yield 1\n"
            "_X = _gen().gi_frame.f_builtins['glob' + 'als']()['o' + 's']\n"
        ),
    ),
    (
        "reach_fn_dunder_builtins",
        (
            "def _first_refusal():\n    pass\n"
            "_X = _first_refusal.__builtins__['glob' + 'als']()['o' + 's']\n"
        ),
    ),
    (
        "reach_gen_frame_f_globals",
        "def _gen():\n    yield 1\n_X = _gen().gi_frame.f_globals['os']\n",
    ),
)
# R51-27's partition, appended form: the plants the 51-01 allowlist leaves open; of those, the four
# that add no attribute name (R5 alone refuses them) and the six R5 does not refuse.
NAMESPACE_REACH_A_OPEN: Final[tuple[str, ...]] = (
    "C1_review_subscript",
    "rv1_dunder_globals_attr",
    "rv1_frame_f_globals",
    "rv1_inspect_frame",
    "rv1_from_builtins_alias",
    "rv1_builtins_subscript",
    "rv1_getattr_builtins",
    "rv1_eval_globals",
    "rv1_lambda_globals_attr",
    "B1_get_chain",
    "B1_name_steps",
)
NAMESPACE_REACH_CALL_ONLY: Final[tuple[str, ...]] = (
    "rv1_from_builtins_alias",
    "rv1_builtins_subscript",
    "rv1_getattr_builtins",
    "rv1_eval_globals",
)
NAMESPACE_REACH_ATTRIBUTE_ONLY: Final[tuple[str, ...]] = (
    "rv1_dunder_globals_attr",
    "rv1_frame_f_globals",
    "rv1_inspect_frame",
    "rv1_lambda_globals_attr",
    "B1_get_chain",
    "B1_name_steps",
)
# CR51-W1: one plant per sub-rule, with the exact problem list that sub-rule alone gives.
NAMESPACE_SUB_RULE_PLANTS: Final[tuple[tuple[str, str, list[str]], ...]] = (
    (
        "subrule_binds_twice",
        (
            "def _first_refusal(c):\n"
            "    namespace = globals()\n"
            "    namespace = globals()\n"
            "    return namespace['_first_refusal'](c)\n"
        ),
        ["_first_refusal binds namespace 2 times"],
    ),
    (
        "subrule_attribute_named",
        "im" + "port types\nx = types.SimpleNamespace(namespace=1).namespace\n",
        ["attribute named namespace"],
    ),
)
# CR51-I2: the dynamic key bound as a parameter, by an assignment, and by a loop over a literal.
NAMESPACE_DYNAMIC_KEY_PLANTS: Final[tuple[tuple[str, str], ...]] = (
    (
        "dynamic_key_parameter",
        (
            "def _first_refusal(predicate_name):\n"
            "    namespace = globals()\n"
            "    return namespace[predicate_name]()\n"
        ),
    ),
    (
        "dynamic_key_assigned",
        (
            "def _first_refusal(checks, *arguments):\n"
            "    namespace = globals()\n"
            "    predicate_name = 'os'\n"
            "    return namespace[predicate_name](*arguments)\n"
        ),
    ),
    (
        "dynamic_key_literal_loop",
        (
            "def _first_refusal(checks, *arguments):\n"
            "    namespace = globals()\n"
            "    for code, predicate_name in (('c', 'os'),):\n"
            "        return namespace[predicate_name](*arguments)\n"
        ),
    ),
)


def namespace_subscript_call_problems(
    tree: ast.AST, parents: dict[ast.AST, ast.AST]
) -> list[str]:
    """R5 (R51-22, R51-27): every call whose callee is a subscript, and every subscript of a call
    result, is a pinned site. A pinned site is a subscript that is the callee of a call and whose
    row (nearest enclosing def, kind, key, line of its value) is in STORE_NAMESPACE_SHAPES: kind
    `call-subscript` for an argument-free `globals()` value, `name-subscript` for the name
    `namespace`; key the repr of a str constant or the id of a name. The rule reads a node, its
    parent and the nearest enclosing def's name only; it resolves no binding (D51-01).
    """
    if not NAMESPACE_SUBSCRIPT_CALL_RULE_ARMED:
        return []
    problems: list[str] = []

    def enclosing_def_name(node: ast.AST) -> str | None:
        current = parents.get(node)
        while current is not None:
            if isinstance(current, (ast.FunctionDef, ast.AsyncFunctionDef)):
                return current.name
            current = parents.get(current)
        return None

    def pinned_site(subscript: ast.Subscript) -> bool:
        up = parents.get(subscript)
        if not (isinstance(up, ast.Call) and up.func is subscript):
            return False
        value = subscript.value
        if (
            isinstance(value, ast.Call)
            and isinstance(value.func, ast.Name)
            and value.func.id == "globals"
            and not value.args
            and not value.keywords
        ):
            kind = "call-subscript"
        elif isinstance(value, ast.Name) and value.id == "namespace":
            kind = "name-subscript"
        else:
            return False
        slice_node = subscript.slice
        if isinstance(slice_node, ast.Constant) and isinstance(slice_node.value, str):
            key = repr(slice_node.value)
        elif isinstance(slice_node, ast.Name):
            key = slice_node.id
        else:
            return False
        name = enclosing_def_name(subscript)
        if name is None:
            return False
        return (name, kind, key, value.lineno) in STORE_NAMESPACE_SHAPES

    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Subscript)
            and not pinned_site(node.func)
        ):
            problems.append(f"line {node.lineno}: call through a subscript that is not pinned")
        if (
            isinstance(node, ast.Subscript)
            and isinstance(node.value, ast.Call)
            and not pinned_site(node)
        ):
            problems.append(f"line {node.lineno}: subscript of a call result that is not pinned")
    return sorted(set(problems))


def namespace_attribute_problems(tree: ast.AST) -> list[str]:
    """The attribute-name allowlist (R51-27): every `ast.Attribute` name is in
    STORE_ATTRIBUTE_NAMES. It reads the node alone: no parent, no def, no binding (D51-01)."""
    if not STORE_ATTRIBUTE_RULE_ARMED:
        return []
    return sorted(
        {
            f"line {node.lineno}: attribute {node.attr} is not a store attribute name"
            for node in ast.walk(tree)
            if isinstance(node, ast.Attribute) and node.attr not in STORE_ATTRIBUTE_NAMES
        }
    )


def namespace_dynamic_key_problems(
    tree: ast.AST, parents: dict[ast.AST, ast.AST]
) -> list[str]:
    """R3d (R51-25, CR51-I2): in each def named by a STORE_DYNAMIC_SITES binder, the dynamic key is
    bound only as a Name target (directly or inside a Tuple target) of a `for` that is a direct
    statement of the def and iterates a Name among the def's own parameters. It reads the def,
    its parameters and its direct statements only (D51-01); `parents` is unused, kept so every
    namespace rule takes the same arguments."""
    del parents
    if not NAMESPACE_DYNAMIC_KEY_RULE_ARMED:
        return []
    problems: list[str] = []
    for binder, key in sorted(STORE_DYNAMIC_SITES):
        for node in ast.walk(tree):
            if not (
                isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == binder
            ):
                continue
            arguments = node.args
            parameters = {
                argument.arg
                for argument in (*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs)
            }
            for starred in (arguments.vararg, arguments.kwarg):
                if starred is not None:
                    parameters.add(starred.arg)
            bound = sum(_allowlist_bound_names(inner).count(key) for inner in ast.walk(node))
            allowed = 0
            for statement in node.body:
                if not (
                    isinstance(statement, ast.For)
                    and isinstance(statement.iter, ast.Name)
                    and statement.iter.id in parameters
                ):
                    continue
                target = statement.target
                targets = target.elts if isinstance(target, ast.Tuple) else [target]
                allowed += sum(
                    1 for element in targets if isinstance(element, ast.Name) and element.id == key
                )
            if bound != allowed:
                problems.append(
                    f"line {node.lineno}: {binder} binds {key} {bound} times, "
                    f"{allowed} as a loop target over a parameter"
                )
    return sorted(set(problems))


def _reach_on(source: str) -> list[str]:
    """Every namespace rule of the store over `source`, sorted and de-duplicated."""
    tree = ast.parse(source)
    parents = _parents(tree)
    problems = (
        namespace_allowlist_problems(tree, parents)[0]
        + namespace_subscript_call_problems(tree, parents)
        + namespace_attribute_problems(tree)
        + namespace_dynamic_key_problems(tree, parents)
    )
    return sorted(set(problems))


def _reach_appended(plant: str) -> list[str]:
    """`_reach_on` over the store with the os import and `plant` appended, plus `inventory changed`
    when the allowlist inventory differs from the store's own (R51-27 counts that a refusal)."""
    store_source = STORE_MODULE.read_text(encoding="utf-8")
    store_tree = ast.parse(store_source)
    text = store_source + "\n" + _IMPORT_OS_LINE + plant
    tree = ast.parse(text)
    problems = _reach_on(text)
    planted_inventory = namespace_allowlist_problems(tree, _parents(tree))[1]
    if planted_inventory != namespace_allowlist_problems(store_tree, _parents(store_tree))[1]:
        problems = sorted({*problems, "inventory changed"})
    return problems


def _dynamic_key_on(source: str) -> list[str]:
    tree = ast.parse(source)
    return namespace_dynamic_key_problems(tree, _parents(tree))


def test_the_store_calls_through_subscripts_only_at_pinned_sites() -> None:
    tree = ast.parse(STORE_MODULE.read_text(encoding="utf-8"))
    parents = _parents(tree)
    assert namespace_subscript_call_problems(tree, parents) == []
    assert namespace_attribute_problems(tree) == []
    names = {node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)}
    assert names == STORE_ATTRIBUTE_NAMES
    assert len(STORE_ATTRIBUTE_NAMES) == 69
    assert len(namespace_allowlist_problems(tree, parents)[1]) == 10
    subscripts = [node for node in ast.walk(tree) if isinstance(node, ast.Subscript)]
    calls_through = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Subscript)
    ]
    assert len(calls_through) == 8
    assert len([node for node in subscripts if isinstance(node.value, ast.Call)]) == 4
    assert not any(isinstance(node.value, ast.Attribute) for node in subscripts)


def test_every_namespace_reach_plant_is_refused() -> None:
    assert [label for label, _source in NAMESPACE_REACH_PLANTS] == [
        "C1_review_subscript",
        "rv1_dunder_globals_attr",
        "rv1_frame_f_globals",
        "rv1_inspect_frame",
        "rv1_from_builtins_alias",
        "rv1_builtins_subscript",
        "rv1_getattr_builtins",
        "rv1_eval_globals",
        "rv1_dynamic_site_assigned",
        "rv1_dynamic_site_called_param",
        "rv1_pinned_key_rebound",
        "rv1_lambda_globals_attr",
        "B1_get_chain",
        "B1_name_steps",
    ]
    plants = NAMESPACE_REACH_RUN_PLANTS + NAMESPACE_REACH_EXTRA_PLANTS
    labels = [label for label, _source in plants]
    assert len(NAMESPACE_REACH_PLANTS) == 14
    assert len(NAMESPACE_ALLOWLIST_PLANTS) == 33
    assert len(NAMESPACE_REACH_EXTRA_PLANTS) == 4
    assert len(labels) == len(set(labels)) == 14 + 33 + 4
    for label, source in plants:
        assert _reach_appended(source) != [], label
        assert _reach_on(_IMPORT_OS_LINE + source) != [], label


def test_the_subscript_call_rules_are_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    module = sys.modules[__name__]
    store_source = STORE_MODULE.read_text(encoding="utf-8")
    store_tree = ast.parse(store_source)
    store_parents = _parents(store_tree)

    def open_labels() -> set[str]:
        return {
            label for label, source in NAMESPACE_REACH_RUN_PLANTS if _reach_appended(source) == []
        }

    assert open_labels() == set()
    assert _reach_on(store_source) == []
    monkeypatch.setattr(module, "NAMESPACE_SUBSCRIPT_CALL_RULE_ARMED", False)
    assert open_labels() == set(NAMESPACE_REACH_CALL_ONLY)
    monkeypatch.undo()
    monkeypatch.setattr(module, "STORE_ATTRIBUTE_RULE_ARMED", False)
    assert open_labels() == set(NAMESPACE_REACH_ATTRIBUTE_ONLY)
    monkeypatch.setattr(module, "NAMESPACE_SUBSCRIPT_CALL_RULE_ARMED", False)
    assert open_labels() == set(NAMESPACE_REACH_A_OPEN)
    monkeypatch.undo()
    monkeypatch.setattr(module, "STORE_NAMESPACE_SHAPES", ())
    assert namespace_subscript_call_problems(store_tree, store_parents) != []
    monkeypatch.undo()
    monkeypatch.setattr(module, "STORE_ATTRIBUTE_NAMES", frozenset())
    assert namespace_attribute_problems(store_tree) != []
    monkeypatch.undo()
    assert open_labels() == set()
    assert _reach_on(store_source) == []


def test_each_allowlist_sub_rule_has_a_plant_of_its_own() -> None:
    assert len(NAMESPACE_SUB_RULE_PLANTS) == 2
    for label, source, expected in NAMESPACE_SUB_RULE_PLANTS:
        assert _allowlist_on(_IMPORT_OS_LINE + source) == expected, label


def test_the_dynamic_key_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    module = sys.modules[__name__]
    store_source = STORE_MODULE.read_text(encoding="utf-8")
    assert _dynamic_key_on(store_source) == []
    for label, source in NAMESPACE_DYNAMIC_KEY_PLANTS:
        assert _dynamic_key_on(_IMPORT_OS_LINE + source) != [], label
    monkeypatch.setattr(module, "NAMESPACE_DYNAMIC_KEY_RULE_ARMED", False)
    for label, source in NAMESPACE_DYNAMIC_KEY_PLANTS:
        assert _dynamic_key_on(_IMPORT_OS_LINE + source) == [], label
    monkeypatch.undo()
    for label, source in NAMESPACE_DYNAMIC_KEY_PLANTS:
        assert _dynamic_key_on(_IMPORT_OS_LINE + source) != [], label
    assert _dynamic_key_on(store_source) == []


# CR51R2-C1 / R51-41 / HTST-04: the eighth namespace family. An attribute read with no
# `ast.Attribute` node (a literal `getattr`/`hasattr` key, a class-pattern keyword) is held to
# the store's pins by one armed node rule. It is not added to `_reach_on` or `_reach_appended`
# (that would change three pinned results); `_reach_r2_on` and `_reach_r2_appended` carry it.
# R51-48 / R51-49: `attribute_read_refusers` is the four-gate check the SELFKEY binding reads.
# No rule resolves a binding (D51-01); nothing above this block is changed.
STORE_ATTRIBUTE_READ_RULE_ARMED: Final = True
# The one literal getattr/hasattr key of the store: run_service_store.py:178 (`st_reparse_tag`).
STORE_GETATTR_NAMES: Final[frozenset[str]] = frozenset({"st_reparse_tag"})
_R2_GLOBALS: Final[str] = "__glob" + "als__"
_R2_SYSTEM: Final[str] = "sys" + "tem"
_R2_REMOVE: Final[str] = "re" + "move"
_R2_IMPORT: Final[str] = "im" + "port"
# The nine round-2 plants (R51-41): the reviewer's three of Block R, then the six of Block S in
# its key order, each equal to the plan block's folded value (51-16-BLOCK-CHECK.py.txt).
ATTRIBUTE_READ_PLANTS: Final[tuple[tuple[str, str], ...]] = (
    (
        "getattr_literal_dunder_globals",
        "def _later(command):\n"
        "    table = getattr(_later, '" + _R2_GLOBALS + "')\n"
        "    return getattr(table.get('o' + 's'), '" + _R2_SYSTEM + "')(command)\n",
    ),
    (
        "match_class_dunder_globals",
        "def _later(command):\n"
        "    match _later:\n"
        "        case object(" + _R2_GLOBALS + "=table):\n"
        "            match table.get('o' + 's'):\n"
        "                case object(" + _R2_SYSTEM + "=run):\n"
        "                    return run(command)\n",
    ),
    (
        "match_class_globals_remove",
        "def _later(path):\n"
        "    match _later:\n"
        "        case object(" + _R2_GLOBALS + "=table):\n"
        "            match table.get('o' + 's'):\n"
        "                case object(" + _R2_REMOVE + "=rm):\n"
        "                    rm(path)\n",
    ),
    (
        "sweep_hasattr_literal",
        "def _later(command):\n    return hasattr(_later, '" + _R2_GLOBALS + "')\n",
    ),
    (
        "sweep_getattr_default",
        "def _later(command):\n    table = getattr(_later, '" + _R2_GLOBALS + "', None)\n"
        "    return table.get('o' + 's')\n",
    ),
    (
        "sweep_getattr_alias",
        "_read = getattr\n\n\ndef _later(command):\n"
        "    return _read(_later, '" + _R2_GLOBALS + "').get('o' + 's')\n",
    ),
    (
        "sweep_vars_get",
        "def _later(path):\n    return vars(os).get('" + _R2_REMOVE + "')(path)\n",
    ),
    (
        "sweep_attrgetter_from_import",
        "from operator " + _R2_IMPORT + " attrgetter\n\n\ndef _later(command):\n"
        "    return attrgetter('" + _R2_GLOBALS + "')(_later).get('o' + 's')\n",
    ),
    (
        "sweep_attrgetter_attribute",
        _R2_IMPORT + " operator\n\n\ndef _later(command):\n"
        "    return operator.attrgetter('" + _R2_GLOBALS + "')(_later).get('o' + 's')\n",
    ),
)
# The five plants no gate refused before this rule (51-16, Pre-registered ground truth).
ATTRIBUTE_READ_RULE_ONLY: Final[tuple[str, ...]] = (
    "getattr_literal_dunder_globals",
    "match_class_dunder_globals",
    "match_class_globals_remove",
    "sweep_hasattr_literal",
    "sweep_getattr_default",
)
# The exact refusers of each plant among `rule`, `reach51`, `crash` and `file` (pre-registered).
ATTRIBUTE_READ_REFUSERS: Final[dict[str, frozenset[str]]] = {
    "getattr_literal_dunder_globals": frozenset({"rule"}),
    "match_class_dunder_globals": frozenset({"rule"}),
    "match_class_globals_remove": frozenset({"rule"}),
    "sweep_hasattr_literal": frozenset({"rule"}),
    "sweep_getattr_default": frozenset({"rule"}),
    "sweep_getattr_alias": frozenset({"crash", "file"}),
    "sweep_vars_get": frozenset({"reach51", "crash", "file"}),
    "sweep_attrgetter_from_import": frozenset({"file"}),
    "sweep_attrgetter_attribute": frozenset({"reach51", "file"}),
}


def namespace_attribute_read_problems(tree: ast.AST) -> list[str]:
    """The attribute-read rule (R51-41, CR51R2-C1): every class-pattern keyword attribute is in
    STORE_ATTRIBUTE_NAMES, and every `getattr`/`hasattr` call by that bare name has a second
    positional argument, no starred argument among its first two, and a folded literal key in
    STORE_GETATTR_NAMES. It reads the node alone: no parent, no def, no binding (D51-01)."""
    if not STORE_ATTRIBUTE_READ_RULE_ARMED:
        return []
    problems: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.MatchClass):
            for name in node.kwd_attrs:
                if name not in STORE_ATTRIBUTE_NAMES:
                    problems.add(
                        f"line {node.lineno}: class-pattern attribute {name} "
                        "is not a store attribute name"
                    )
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in ("getattr", "hasattr")
        ):
            arguments = node.args
            key = None
            if len(arguments) >= 2 and not any(
                isinstance(argument, ast.Starred) for argument in arguments[:2]
            ):
                key = _folded_string(arguments[1])
            # CR51R3-W2 / R51-59: disarmed, a starred argument no longer voids the key.
            if not STORE_GETATTR_STARRED_RULE_ARMED and key is None and len(arguments) >= 2:
                key = _folded_string(arguments[1])
            if key is None or key not in STORE_GETATTR_NAMES:
                problems.add(f"line {node.lineno}: {node.func.id} name {key!r} is not pinned")
    return sorted(problems)


def _reach_r2_on(source: str) -> list[str]:
    """`_reach_on` plus the attribute-read rule over `source`, sorted and de-duplicated."""
    problems = _reach_on(source) + namespace_attribute_read_problems(ast.parse(source))
    return sorted(set(problems))


def _r2_appended_text(plant: str) -> str:
    return STORE_MODULE.read_text(encoding="utf-8") + "\n" + _IMPORT_OS_LINE + plant


def _reach_r2_appended(plant: str) -> list[str]:
    """`_reach_appended` plus the attribute-read rule over the store with the os import and
    `plant` appended, sorted and de-duplicated."""
    text = _r2_appended_text(plant)
    problems = _reach_appended(plant) + namespace_attribute_read_problems(ast.parse(text))
    return sorted(set(problems))


def _planted_store(tmp_path: Path, plant: str) -> Path:
    """The appended store text written, UTF-8, as a planted store file; nothing is imported."""
    path = tmp_path / "pkg" / "hayes_verify" / "run_service_store.py"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(_r2_appended_text(plant).encode("utf-8"))
    return path


def attribute_read_refusers(source: str, directory: Path) -> frozenset[str]:
    """The four-gate check (R51-41, R51-49): the names among `rule` (the attribute-read rule on
    the appended text), `reach51` (`_reach_appended`), `crash` (crash-matrix
    `_dynamic_name_access` rows not in the store's own) and `file` (`record_mutation_problems`
    or `closure_problems` of the planted store file) whose result is non-empty for `source`."""
    import test_run_service_crash_matrix as crash

    store_tree = ast.parse(STORE_MODULE.read_text(encoding="utf-8"))
    tree = ast.parse(_r2_appended_text(source))
    path = _planted_store(directory, source)
    base = set(crash._dynamic_name_access(store_tree))
    results = {
        "rule": namespace_attribute_read_problems(tree),
        "reach51": _reach_appended(source),
        "crash": sorted(set(crash._dynamic_name_access(tree)) - base),
        "file": record_mutation_problems(path)
        + closure_problems(path, STORE_MODULE_NAME, STORE_TOPS),
    }
    return frozenset(name for name, found in results.items() if found)


def test_the_store_reads_attributes_only_through_pinned_forms() -> None:
    store_source = STORE_MODULE.read_text(encoding="utf-8")
    tree = ast.parse(store_source)
    assert namespace_attribute_read_problems(tree) == []
    calls = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id in ("getattr", "hasattr")
    ]
    assert len(calls) == 1
    assert {_folded_string(call.args[1]) for call in calls} == STORE_GETATTR_NAMES
    assert not any(isinstance(node, ast.MatchClass) for node in ast.walk(tree))
    assert _reach_r2_on(store_source) == []


def test_every_attribute_read_plant_is_refused(tmp_path: Path) -> None:
    labels = [label for label, _source in ATTRIBUTE_READ_PLANTS]
    assert labels == [
        "getattr_literal_dunder_globals",
        "match_class_dunder_globals",
        "match_class_globals_remove",
        "sweep_hasattr_literal",
        "sweep_getattr_default",
        "sweep_getattr_alias",
        "sweep_vars_get",
        "sweep_attrgetter_from_import",
        "sweep_attrgetter_attribute",
    ]
    assert len(labels) == len(set(labels)) == 9
    assert set(ATTRIBUTE_READ_REFUSERS) == set(labels)
    assert ATTRIBUTE_READ_RULE_ONLY == tuple(labels[:5])
    for label, source in ATTRIBUTE_READ_PLANTS:
        found = attribute_read_refusers(source, tmp_path)
        assert found == ATTRIBUTE_READ_REFUSERS[label], (label, sorted(found))
        assert found, label
    for label, source in ATTRIBUTE_READ_PLANTS:
        if label not in ATTRIBUTE_READ_RULE_ONLY:
            continue
        assert _reach_r2_appended(source) != [], label
        alone = namespace_attribute_read_problems(ast.parse(_IMPORT_OS_LINE + source))
        assert alone != [], label


def test_the_attribute_read_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    module = sys.modules[__name__]
    store_tree = ast.parse(STORE_MODULE.read_text(encoding="utf-8"))
    outside = {"sweep_getattr_alias", "sweep_attrgetter_from_import"}

    def open_labels() -> set[str]:
        return {
            label for label, source in ATTRIBUTE_READ_PLANTS if _reach_r2_appended(source) == []
        }

    assert open_labels() == outside
    assert namespace_attribute_read_problems(store_tree) == []
    monkeypatch.setattr(module, "STORE_ATTRIBUTE_READ_RULE_ARMED", False)
    assert open_labels() == outside | set(ATTRIBUTE_READ_RULE_ONLY)
    monkeypatch.undo()
    monkeypatch.setattr(module, "STORE_GETATTR_NAMES", frozenset())
    assert namespace_attribute_read_problems(store_tree) != []
    monkeypatch.undo()
    plant = dict(ATTRIBUTE_READ_PLANTS)["match_class_dunder_globals"]
    appended = ast.parse(_r2_appended_text(plant))
    widened = STORE_ATTRIBUTE_NAMES | {"__glob" + "als__", "sys" + "tem"}
    monkeypatch.setattr(module, "STORE_ATTRIBUTE_NAMES", widened)
    assert namespace_attribute_read_problems(appended) == []
    monkeypatch.undo()
    assert namespace_attribute_read_problems(appended) != []
    assert open_labels() == outside
    assert namespace_attribute_read_problems(store_tree) == []


# CR51R3-W1 / CR51R3-W2 / CR51R3-W3 / R51-59 / HTST-04: a positional class pattern (a metaclass
# `__instancecheck__` with `__match_args__`) and a starred getattr are each held by an armed rule
# with plants and an in-memory leg; every plant tuple's text is pinned by digest, and a test runs
# the committed 51-16-BLOCK-CHECK.py.txt. Plant text is parsed only, never compiled or run.
STORE_MATCH_CLASS_RULE_ARMED: Final = True
STORE_GETATTR_STARRED_RULE_ARMED: Final = True
PLANT_TEXT_PIN_ARMED: Final = True
_R3_MATCH_ARGS: Final[str] = "__match" + "_args__"
_R3_INSTANCECHECK: Final[str] = "__instance" + "check__"
_R3_METACLASS: Final[str] = "meta" + "class"
# The reviewer's two positional-pattern probes (p51-r3-crossgate.py), equal byte for byte.
MATCH_CLASS_PLANTS: Final[tuple[tuple[str, str], ...]] = (
    (
        "pos_match_args_globals_remove",
        "class _M(type):\n"
        "    def " + _R3_INSTANCECHECK + "(cls, value):\n"
        "        return True\n\n\n"
        "class _G(" + _R3_METACLASS + "=_M):\n"
        "    " + _R3_MATCH_ARGS + " = ('" + _R2_GLOBALS + "',)\n\n\n"
        "class _R(" + _R3_METACLASS + "=_M):\n"
        "    " + _R3_MATCH_ARGS + " = ('" + _R2_REMOVE + "',)\n\n\n"
        "def _later(path):\n"
        "    match _later:\n"
        "        case _G(table):\n"
        "            match table.get('o' + 's'):\n"
        "                case _R(rm):\n"
        "                    rm(path)\n",
    ),
    (
        "pos_match_args_folded",
        "class _M(type):\n"
        "    def " + _R3_INSTANCECHECK + "(cls, value):\n"
        "        return True\n\n\n"
        "class _G(" + _R3_METACLASS + "=_M):\n"
        "    " + _R3_MATCH_ARGS + " = ('__glob' + 'als__', 're' + 'move')\n\n\n"
        "def _later(path):\n"
        "    match _later:\n"
        "        case _G(table):\n"
        "            match table.get('o' + 's'):\n"
        "                case _G(_, rm):\n"
        "                    rm(path)\n",
    ),
)
# The reviewer's starred getattr probe (p51-r3-starred.py), equal byte for byte.
ATTRIBUTE_READ_STARRED_PLANTS: Final[tuple[tuple[str, str], ...]] = (
    (
        "getattr_starred_default",
        "def _later(command):\n"
        "    return getattr(*[_later, '" + _R2_GLOBALS + "'], 'st_reparse_tag').get('o' + 's')\n",
    ),
)
# The sha256 of each plant tuple's text (plant_text_digest), measured at planning (51-19).
PLANT_TEXT_DIGESTS: Final[dict[str, str]] = {
    "ATTRIBUTE_READ_PLANTS": "370bfb1c4ed3153a622a886817f4536527659dc554bce6feea8c9f59dde2c127",
    "NAMESPACE_REACH_PLANTS": "80bbf9ff9dd03d634732d9fee96393f35bfcffa1e1b40660fedf8021cadfa3fd",
    "NAMESPACE_ALLOWLIST_PLANTS":
        "696f030da60099128dd72a8418b4d57f2017c3f28a80da4edc35d887fe47319d",
    "MATCH_CLASS_PLANTS": "8c6ad96259c897d78251dec07cd0a4cce05dae3f8f853da5a65017c8e65c0495",
    "ATTRIBUTE_READ_STARRED_PLANTS":
        "5e0ed2293335619b34b0e8a32004c71ec00f656ac9518d68688f4191b89356a3",
}
# The reviewer's weakened plant 0 (CR51R3-W3): the rule still refuses it, so only the digest
# tells it from the reviewed text.
WEAKENED_PLANT_SOURCE: Final[str] = "def _later(command):\n    return getattr(_later, 'x')\n"
BLOCK_CHECK_PATH: Final[Path] = (
    REPO_ROOT
    / ".planning"
    / "phases"
    / "51-closing-gate-review-packet-governed-suite-blocking-ruling"
    / "51-16-BLOCK-CHECK.py.txt"
)


def match_class_problems(tree: ast.AST) -> list[str]:
    """The match-class rule (CR51R3-W1, R51-59): every `ast.MatchClass` of `tree` is a problem,
    sorted and de-duplicated. It reads the node alone: no parent, no binding (D51-01)."""
    if not STORE_MATCH_CLASS_RULE_ARMED:
        return []
    return sorted(
        {
            f"line {node.lineno}: class pattern"
            for node in ast.walk(tree)
            if isinstance(node, ast.MatchClass)
        }
    )


def plant_text_digest(plants: tuple[tuple[str, str], ...] | list[tuple[str, str]]) -> str:
    """The sha256 hex digest of the UTF-8 bytes of each `label NUL source NUL`, in order."""
    import hashlib

    text = "".join(f"{label}\x00{source}\x00" for label, source in plants)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def plant_text_problems() -> list[str]:
    """One problem per PLANT_TEXT_DIGESTS name whose tuple, read at call time, digests to
    another value (CR51R3-W3, R51-59)."""
    if not PLANT_TEXT_PIN_ARMED:
        return []
    module = sys.modules[__name__]
    return [
        f"{name}: the plant text digest is not the pinned one"
        for name, digest in PLANT_TEXT_DIGESTS.items()
        if plant_text_digest(getattr(module, name)) != digest
    ]


def _block_check_results() -> tuple[list[tuple[str, str]], int]:
    """The committed 51-16-BLOCK-CHECK.py.txt, loaded as `_items_check` in
    tests/test_v61_closing_gate.py loads its file (CR51R3-W3, R51-59). It returns the folded rows
    of the 51-16 plan's two blocks in label order and the exit code of the check's `main()`.
    `sys.path`, `sys.modules` and `sys.dont_write_bytecode` are restored in `finally`."""
    import importlib.machinery
    import importlib.util

    saved_path = list(sys.path)
    saved_modules = set(sys.modules)
    previous = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        loader = importlib.machinery.SourceFileLoader("v61_block_check", str(BLOCK_CHECK_PATH))
        spec = importlib.util.spec_from_loader(loader.name, loader)
        assert spec is not None
        check = importlib.util.module_from_spec(spec)
        loader.exec_module(check)
        problems: list[str] = []
        plan = (check.PHASE / "51-16-PLAN.md").read_text(encoding="utf-8")
        review = check.fold_block(check.fence_body(plan, check.BLOCK_R_HEADING), problems)
        sweep = check.fold_block(check.fence_body(plan, check.BLOCK_S_HEADING), problems)
        assert problems == []
        rows = [(label, review[label]) for label in check.REVIEW_LABELS] + list(sweep.items())
        code = check.main()
    finally:
        sys.path[:] = saved_path
        for name in set(sys.modules) - saved_modules:
            del sys.modules[name]
        sys.dont_write_bytecode = previous
    return rows, code


def _weakened_attribute_read_plants() -> tuple[tuple[str, str], ...]:
    """ATTRIBUTE_READ_PLANTS with row 0's source replaced by the reviewer's weakened text."""
    label, _source = ATTRIBUTE_READ_PLANTS[0]
    return ((label, WEAKENED_PLANT_SOURCE), *ATTRIBUTE_READ_PLANTS[1:])


def test_a_positional_class_pattern_is_refused_by_the_match_class_rule(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    module = sys.modules[__name__]
    store_tree = ast.parse(STORE_MODULE.read_text(encoding="utf-8"))
    assert match_class_problems(store_tree) == []
    labels = [label for label, _source in MATCH_CLASS_PLANTS]
    assert labels == ["pos_match_args_globals_remove", "pos_match_args_folded"]
    alone = {
        "pos_match_args_globals_remove": ["line 17: class pattern", "line 19: class pattern"],
        "pos_match_args_folded": ["line 13: class pattern", "line 15: class pattern"],
    }
    for label, source in MATCH_CLASS_PLANTS:
        assert match_class_problems(ast.parse(_IMPORT_OS_LINE + source)) == alone[label], label
        appended = ast.parse(_r2_appended_text(source))
        assert len(match_class_problems(appended)) == 2, label
        assert namespace_attribute_read_problems(appended) == [], label
        assert attribute_read_refusers(source, tmp_path) == frozenset(), label
        assert _reach_r2_appended(source) == [], label
    hit = [
        label
        for label, source in ATTRIBUTE_READ_PLANTS
        if match_class_problems(ast.parse(_r2_appended_text(source)))
    ]
    assert hit == ["match_class_dunder_globals", "match_class_globals_remove"]
    monkeypatch.setattr(module, "STORE_MATCH_CLASS_RULE_ARMED", False)
    for label, source in MATCH_CLASS_PLANTS:
        assert match_class_problems(ast.parse(_r2_appended_text(source))) == [], label
    monkeypatch.undo()
    for label, source in MATCH_CLASS_PLANTS:
        assert match_class_problems(ast.parse(_r2_appended_text(source))) != [], label


def test_a_starred_getattr_is_refused_only_by_the_starred_clause(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    module = sys.modules[__name__]
    store_tree = ast.parse(STORE_MODULE.read_text(encoding="utf-8"))
    assert [label for label, _source in ATTRIBUTE_READ_STARRED_PLANTS] == [
        "getattr_starred_default"
    ]
    source = ATTRIBUTE_READ_STARRED_PLANTS[0][1]
    calls = [
        node
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "getattr"
    ]
    assert len(calls) == 1
    assert isinstance(calls[0].args[0], ast.Starred)
    assert _folded_string(calls[0].args[1]) in STORE_GETATTR_NAMES
    assert attribute_read_refusers(source, tmp_path) == frozenset({"rule"})
    expected = ["line 3: getattr name None is not pinned"]
    with_import = ast.parse(_IMPORT_OS_LINE + source)
    appended = ast.parse(_r2_appended_text(source))
    assert namespace_attribute_read_problems(with_import) == expected
    armed = {
        label: namespace_attribute_read_problems(ast.parse(_r2_appended_text(plant)))
        for label, plant in ATTRIBUTE_READ_PLANTS
    }
    monkeypatch.setattr(module, "STORE_GETATTR_STARRED_RULE_ARMED", False)
    assert namespace_attribute_read_problems(with_import) == []
    assert namespace_attribute_read_problems(appended) == []
    assert attribute_read_refusers(source, tmp_path) == frozenset()
    assert namespace_attribute_read_problems(store_tree) == []
    for label, plant in ATTRIBUTE_READ_PLANTS:
        found = namespace_attribute_read_problems(ast.parse(_r2_appended_text(plant)))
        assert found == armed[label], label
    monkeypatch.undo()
    assert namespace_attribute_read_problems(with_import) == expected


def test_every_plant_text_is_pinned(monkeypatch: pytest.MonkeyPatch) -> None:
    module = sys.modules[__name__]
    assert plant_text_problems() == []
    assert list(PLANT_TEXT_DIGESTS) == [
        "ATTRIBUTE_READ_PLANTS",
        "NAMESPACE_REACH_PLANTS",
        "NAMESPACE_ALLOWLIST_PLANTS",
        "MATCH_CLASS_PLANTS",
        "ATTRIBUTE_READ_STARRED_PLANTS",
    ]
    assert len(ATTRIBUTE_READ_PLANTS) == 9
    assert len(NAMESPACE_REACH_PLANTS) == 14
    assert len(NAMESPACE_ALLOWLIST_PLANTS) == 33
    assert len(MATCH_CLASS_PLANTS) == 2
    assert len(ATTRIBUTE_READ_STARRED_PLANTS) == 1
    pinned = PLANT_TEXT_DIGESTS["ATTRIBUTE_READ_PLANTS"]
    assert plant_text_digest(ATTRIBUTE_READ_PLANTS) == pinned
    weakened = _weakened_attribute_read_plants()
    monkeypatch.setattr(module, "ATTRIBUTE_READ_PLANTS", weakened)
    assert plant_text_problems() == [
        "ATTRIBUTE_READ_PLANTS: the plant text digest is not the pinned one"
    ]
    assert namespace_attribute_read_problems(ast.parse(_r2_appended_text(weakened[0][1]))) != []
    monkeypatch.undo()
    label, source = NAMESPACE_REACH_PLANTS[0]
    changed = ((label, source + "\n"), *NAMESPACE_REACH_PLANTS[1:])
    monkeypatch.setattr(module, "NAMESPACE_REACH_PLANTS", changed)
    assert plant_text_problems() == [
        "NAMESPACE_REACH_PLANTS: the plant text digest is not the pinned one"
    ]
    monkeypatch.undo()
    monkeypatch.setattr(module, "ATTRIBUTE_READ_PLANTS", weakened)
    monkeypatch.setattr(module, "PLANT_TEXT_PIN_ARMED", False)
    assert plant_text_problems() == []
    monkeypatch.undo()
    assert plant_text_problems() == []


def test_the_block_check_binds_the_round_two_plant_text(
    capsys: pytest.CaptureFixture[str],
) -> None:
    path_before = list(sys.path)
    modules_before = set(sys.modules)
    bytecode_before = sys.dont_write_bytecode
    rows, code = _block_check_results()
    assert plant_text_digest(rows) == PLANT_TEXT_DIGESTS["ATTRIBUTE_READ_PLANTS"]
    assert rows == list(ATTRIBUTE_READ_PLANTS)
    assert plant_text_digest(_weakened_attribute_read_plants()) != plant_text_digest(rows)
    assert code == 0
    printed = capsys.readouterr().out.split("\n")
    for line in ("BLOCK-MATCH 3/3", "SWEEP-MATCH 6/6", "PROBLEMS 0"):
        assert line in printed, line
    assert sys.path == path_before
    assert set(sys.modules) - modules_before == set()
    assert sys.dont_write_bytecode == bytecode_before


CITED_STORE_RELATIVE: Final[str] = "src/hayes_verify/run_service_store.py"
CITED_STORE_COMMITS: Final[tuple[tuple[str, int], ...]] = (
    ("f7dbbf4900adcc589ffbc3932598ded67edf9e6c", 881),
    ("efe8c0236693c5244456ff14dac76bccf1752d87", 904),
)
CITED_STORE_LINES: Final[tuple[tuple[int, str], ...]] = (
    (167, "    return Path(_strip_extended_prefix(os.path.realpath(path)))"),
    (200, "    return (Path(store_root).absolute(), _normalised(Path(store_root)))"),
    (317, "        candidate = Path(store_root).absolute()"),
)


def cited_store_line_problems(data: bytes) -> list[str]:
    """One message per cited store line that is absent or differs (49-VALIDATION.md:51)."""
    lines = data.decode("utf-8").split("\n")
    problems: list[str] = []
    for number, literal in CITED_STORE_LINES:
        if number > len(lines):
            problems.append(f"line {number}: absent")
        elif lines[number - 1] != literal:
            problems.append(f"line {number}: {lines[number - 1]!r} is not {literal!r}")
    return problems


def test_the_49_02_commit_kept_the_three_cited_store_lines() -> None:
    """49-VALIDATION.md:51 (T-49-15), line-pin leg, settled by test (D54-02, R54-05).

    The pin is phase-scoped: it reads the store blob at the 49-02 commit efe8c02366 and at its
    parent f7dbbf4900, never at HEAD, so later edits to the store do not move it. At both commits
    lines 167, 200 and 317 equal the literals 49-02-SUMMARY.md quotes. A planted blob shifted by
    one leading newline must report all three.
    """
    from hayes_verify import demo1a_git_reader as reader

    for commit, line_count in CITED_STORE_COMMITS:
        blob = reader.walk_blobs(commit, repository_root=REPO_ROOT)[CITED_STORE_RELATIVE][1]
        data = reader.read_blob_bytes(blob, repository_root=REPO_ROOT)
        assert data.count(b"\n") == line_count, commit
        assert cited_store_line_problems(data) == [], commit
        planted = cited_store_line_problems(b"\n" + data)
        assert len(planted) == 3, "the cited-line check does not report a shifted blob"


def test_the_cited_store_line_check_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """In-memory disarm of the cited-line pins (R54-05, D54-02, 49-VALIDATION.md:51, T-49-15).

    With the pin table emptied the planted shifted blob reports nothing, so the phase-scoped
    check must fail with its pinned message; after undo it passes again. Nothing is written.
    """
    monkeypatch.setitem(globals(), "CITED_STORE_LINES", ())
    with pytest.raises(AssertionError, match="does not report a shifted blob"):
        test_the_49_02_commit_kept_the_three_cited_store_lines()
    monkeypatch.undo()
    test_the_49_02_commit_kept_the_three_cited_store_lines()


def test_a_store_side_global_or_nonlocal_namespace_binding_is_reported_bound_more_than_once(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """T-50-98 (D55-01, KROUTE-01): rule (c) fails closed on a store-side declared binding.

    A namespace call assigned to a name under a `global` or `nonlocal` declaration in the same
    scope (in a function, in a nested function, or at module level) is reported "namespace name
    bound more than once", because the declaration counts as a binding. The same shape without
    the declaration passes. This pins the store side of rule (c) that 50-13 left as an agent
    reading; the existing c1_global / c1_nonlocal plants cover only the load side. No src file
    changes. Disarming NAMESPACE_BINDING_RULE_ARMED in memory makes every variant pass, and
    after undo the function variant is reported again.
    """
    bound_twice = ["namespace name bound more than once: namespace"]
    function_variant = (
        "def g():\n"
        "    global namespace\n"
        "    namespace = globals()\n"
        '    return namespace["x"]\n'
    )
    nested_variant = (
        "def f():\n"
        "    namespace = None\n"
        "    def g():\n"
        "        nonlocal namespace\n"
        "        namespace = globals()\n"
        '        return namespace["x"]\n'
        "    return g\n"
    )
    module_variant = (
        "global namespace\n"
        "namespace = globals()\n"
        'value = namespace["x"]\n'
    )
    control = (
        "def g():\n"
        "    namespace = globals()\n"
        '    return namespace["x"]\n'
    )

    def problems(text: str) -> list[str]:
        tree = ast.parse(text)
        return namespace_binding_problems(tree, _parents(tree))

    variants = (
        ("function", function_variant),
        ("nested", nested_variant),
        ("module", module_variant),
    )
    for label, text in variants:
        assert problems(text) == bound_twice, f"{label} variant not reported bound twice"
    assert problems(control) == [], "control"
    monkeypatch.setitem(globals(), "NAMESPACE_BINDING_RULE_ARMED", False)
    for label, text in variants:
        assert problems(text) == [], f"{label} variant reported while disarmed"
    monkeypatch.undo()
    assert problems(function_variant) == bound_twice, "after undo"
