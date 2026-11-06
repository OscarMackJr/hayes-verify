"""The D40-06 comparator: every touched pre-existing file and node must be on the signed list.

Decision D40-06. Plan 40-02 builds the comparator and its planted controls. The real assertion
against HEAD, or against a bound commit, is written by a later plan, because its target is the
developer's answer to D1.

How it works. `tree_facts` reads two commits through the git reader and returns three inputs:
the sorted list of touched paths under the watched directories, a mapping from each touched
path to the sorted list of its changed or new top-level nodes, and the kind of the manifest
change. `completeness_problems` matches those inputs with the items of the signed
list and the set of approved item ids, by the three-step rule documented on that function.

Limits, stated. Only Python is parsed. A node is a top-level function, class or assignment
target (through tuples, lists, starred elements and walrus targets), plus the two pseudo-nodes
`<imports>` and `<module docstring>`. Nodes are compared by `ast.dump`, so a comment-only edit
is seen at file level only. Every other top-level statement (a conditional block, a `del`, a
bare call, an assignment with no plain-name target or with a store into an attribute or a
subscript, a star import) is joined, in order, into the one pseudo-node `<other statements>`,
so an added, removed, edited or reordered one of them is reported as a change to that node.
A new name is reported like a changed one, and only an `added` item that names it (or a
whole-file item) signs it. An import that binds a name a def, class or assignment also binds
is attributed to that name. A listed item whose file did not change is not a problem.

Residual, stated (CR40R3-01). The comparison is of top-level source as `ast.dump`. Code that
runs at import inside a node an approved item signs (a default, a decorator, a class body, a
module-level call, or an assignment value) is not judged, and can rebind or delete other
names. A comment-only edit shows at file level only.

Standing check (CR40R3-05, D40-07). `removed_tests` names every top-level `def test_*` of an
old source that is no longer a top-level def of the new one; the real-tree assertion in
`test_the_opening_commit_is_in_history_and_holds_the_watched_trees` runs it over every `.py`
file under `tests/` and `scripts/` at the opening commit against HEAD.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_suite_shard_completeness.py
"""

from __future__ import annotations

import ast
import json
from pathlib import Path
from typing import Final

from test_suite_shard_signed_list import ITEMS

from hayes_verify import demo1a_git_reader as reader

ROOT: Final[Path] = Path(__file__).resolve().parent.parent
OPENING_COMMIT: Final[str] = "409ceff8a261ff3277b10a16daf0138bcebef48b"
WATCHED: Final[tuple[str, ...]] = ("tests/", "scripts/", ".planning/suite-runtime/")
MANIFEST: Final[str] = "tests/suite_shards.json"
IMPORTS: Final[str] = "<imports>"
DOCSTRING: Final[str] = "<module docstring>"
OTHER: Final[str] = "<other statements>"
TOOL: Final[str] = "scripts/suite_shard_tools.py"
PARTITION: Final[str] = "tests/test_suite_shard_partition.py"
PROCEDURE: Final[str] = ".planning/suite-runtime/SUITE-SHARD-PROCEDURE.md"
TEMPLATE: Final[str] = ".planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md"
FILE_KINDS: Final[tuple[str, ...]] = ("named", "added", "whole-file")


def touched_paths(before: dict, after: dict) -> list[str]:
    """Paths under a watched prefix that exist in `before` and are changed or removed in `after`.

    A path that is new in `after` is not touched, and nor is a path outside the prefixes.

    Limit (CR40-05, 40-REVIEW.md:273): so a new file under a watched prefix is never reported,
    even one pytest loads implicitly, such as a new `tests/conftest.py` (none exists at the
    opening commit). Root files such as `pyproject.toml` are outside the prefixes by D40-06.
    """
    touched = []
    for path, blob in before.items():
        if not path.startswith(WATCHED):
            continue
        if path not in after or after[path] != blob:
            touched.append(path)
    return sorted(touched)


def _walrus_names(*trees: ast.AST | None) -> list[str]:
    """Every `ast.NamedExpr` target found anywhere under the given trees."""
    found: list[str] = []
    for tree in trees:
        if tree is None:
            continue
        for sub in ast.walk(tree):
            if isinstance(sub, ast.NamedExpr) and isinstance(sub.target, ast.Name):
                found.append(sub.target.id)
    return found


def _binding_names(node: ast.stmt) -> tuple[list[str], bool]:
    """The names an assignment statement binds, and whether it also stores to a non-name.

    Names are every `ast.Name` in Store context in the targets (through Tuple, List and
    Starred) plus every walrus target found in the statement. A store into an attribute or a
    subscript sets the flag.
    """
    if isinstance(node, ast.Assign):
        targets = list(node.targets)
    elif isinstance(node, (ast.AnnAssign, ast.AugAssign)):
        targets = [node.target]
    else:
        return [], False
    names: list[str] = []
    impure = False
    for target in targets:
        for sub in ast.walk(target):
            if isinstance(getattr(sub, "ctx", None), ast.Store):
                if isinstance(sub, ast.Name):
                    names.append(sub.id)
                elif isinstance(sub, (ast.Attribute, ast.Subscript)):
                    impure = True
    names += _walrus_names(node)
    return list(dict.fromkeys(names)), impure


def _definition_walrus_names(node: ast.stmt) -> list[str]:
    """Walrus targets in a def or class header: decorators, defaults, bases and keywords."""
    parts: list[ast.AST | None] = list(node.decorator_list)
    if isinstance(node, ast.ClassDef):
        parts += node.bases + node.keywords
    else:
        parts += node.args.defaults + node.args.kw_defaults
    return _walrus_names(*parts)


def _import_bound_names(node: ast.stmt) -> list[str]:
    """The names an import statement binds; a star import binds none that can be named."""
    names = []
    for alias in node.names:
        if alias.name != "*":
            names.append(alias.asname or alias.name.split(".")[0])
    return names


def node_table(source: str) -> dict[str, str]:
    """Top-level node name to the `ast.dump` of everything that binds it, plus pseudo-nodes.

    A def or class binds its own name, and its header's walrus targets (decorators, defaults,
    bases, keywords). An assignment of any kind binds every plain name stored in its targets
    (through tuples, lists and starred elements) and every walrus target in the statement; one
    that also stores to an attribute or a subscript is further an `<other statements>` entry,
    as is one that binds no name. An import joins `<imports>`, and also the entry of any name it
    binds that a def, class or assignment in the same source binds too; a plain new import
    makes no entry of its own. A star import also joins `<other statements>`.
    """
    tree = ast.parse(source)
    table: dict[str, str] = {}
    imports: list[ast.stmt] = []
    other: list[str] = []

    def attribute(names: list[str], node: ast.stmt) -> None:
        for name in dict.fromkeys(names):
            table[name] = table.get(name, "") + ast.dump(node)

    for index, node in enumerate(tree.body):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            attribute([node.name, *_definition_walrus_names(node)], node)
        elif isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            names, impure = _binding_names(node)
            attribute(names, node)
            if impure or not names:
                other.append(ast.dump(node))
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            imports.append(node)
            if any(alias.name == "*" for alias in node.names):
                other.append(ast.dump(node))
        elif (
            index == 0
            and isinstance(node, ast.Expr)
            and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, str)
        ):
            continue
        else:
            other.append(ast.dump(node))
    for node in imports:
        attribute([name for name in _import_bound_names(node) if name in table], node)
    table[IMPORTS] = "".join(ast.dump(node) for node in imports)
    table[DOCSTRING] = ast.get_docstring(tree, clean=False) or ""
    table[OTHER] = "".join(other)
    return table


def changed_nodes(old_source: str, new_source: str, path: str | None = None) -> list[str]:
    """The sorted names of top-level nodes that changed, were removed, or are new.

    A pre-existing node is named when its dump changed or it is gone. A name present in the
    new source and absent from the old is named too: a new node can carry a side effect, so the
    caller must see it. The pseudo-nodes are in both tables and are named only when they
    changed. When `path` is given and does not end in `.py`, nothing is read or parsed and the
    answer is empty; with `path` omitted or ending in `.py` both sources are parsed, and a
    source that does not parse raises `SyntaxError`.
    """
    if path is not None and not path.endswith(".py"):
        return []
    old = node_table(old_source)
    new = node_table(new_source)
    changed = {name for name, dump in old.items() if new.get(name) != dump}
    return sorted(changed | (set(new) - set(old)))


def manifest_change(old: dict, new: dict) -> str:
    """`none`, `rows` (only the `files` lists differ) or `content` (anything else differs).

    Limit (CR40-06, 40-REVIEW.md:297): any change confined to the `files` lists is `rows`, so a
    removed, moved, duplicated or nulled row, which item M4 alone signs, reads as `rows`. Parsed
    JSON is compared with `==`, so `true` and `1`, or `1985` and `1985.0`, are equal, and such an
    edit reads as `none`.
    """
    if old == new:
        return "none"

    def stripped(manifest: dict) -> dict:
        shards = [{k: v for k, v in s.items() if k != "files"} for s in manifest["shards"]]
        return {**{k: v for k, v in manifest.items() if k != "shards"}, "shards": shards}

    return "rows" if stripped(old) == stripped(new) else "content"


def _top_level_defs(source: str) -> tuple[list[str], set[str]]:
    """The top-level `def test_*` names of a source (in order), and every top-level def name."""
    body = ast.parse(source).body
    defs = [n.name for n in body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    rebound: set[str] = set()
    for node in body:
        if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.Delete)):
            for sub in ast.walk(node):
                if isinstance(sub, ast.Name) and isinstance(sub.ctx, (ast.Store, ast.Del)):
                    rebound.add(sub.id)
    return [name for name in defs if name.startswith("test_")], set(defs) - rebound


def removed_tests(old_source: str, new_source: str) -> list[str]:
    """Top-level test defs of the old source that are not top-level defs of the new one.

    D40-07: no test is renamed or deleted. A name rebound by an assignment, deleted by `del`,
    or defined only inside a block is reported. An old source that does not parse holds no
    known test; a new source that does not parse reports every old test.
    """
    try:
        old_tests, _ = _top_level_defs(old_source)
    except SyntaxError:
        return []
    try:
        _, new_defs = _top_level_defs(new_source)
    except SyntaxError:
        return list(dict.fromkeys(old_tests))
    return [name for name in dict.fromkeys(old_tests) if name not in new_defs]


def _ids(selected: list[dict]) -> str:
    return ", ".join(item["id"] for item in selected)


def completeness_problems(
    touched: list[str], nodes_by_path: dict, manifest_kind: str, items, approved
) -> list[str]:
    """One message per touched file or changed node that no approved item names.

    The matching rule, in this order. (1) The manifest is judged by `manifest_kind` alone:
    `rows` needs M4 approved, `content` needs M1 or M3 approved, `none` needs nothing. (2) For
    every other touched path, `F` is the items on that file of kind named, added or whole-file:
    none gives `touched file is on no item` and skips step 3; no approved one gives `touched
    file has no approved item`. (3) For every changed or new node `n` of that path, `C` is the
    items of `F` that are whole-file, or named or added with `n` in their nodes: none gives
    `changed node is named by no item`; no approved one gives `changed node's item is not
    approved`. The result is ordered: the manifest, then the
    other paths sorted, each path's file message before its node messages, nodes sorted.
    """
    problems: list[str] = []
    if manifest_kind not in ("none", "rows", "content"):
        problems.append(f"unknown manifest kind: {manifest_kind!r}")
    if manifest_kind == "rows" and "M4" not in approved:
        problems.append("manifest rows changed without item M4 approved")
    if manifest_kind == "content" and not ({"M1", "M3"} & set(approved)):
        problems.append("manifest content changed without an approved manifest item")
    for path in sorted(set(touched) - {MANIFEST}):
        on_file = [i for i in items if i["file"] == path and i["kind"] in FILE_KINDS]
        if not on_file:
            problems.append(f"touched file is on no item: {path}")
            continue
        if not any(i["id"] in approved for i in on_file):
            problems.append(f"touched file has no approved item: {path} ({_ids(on_file)})")
        for name in sorted(nodes_by_path.get(path, [])):
            matching = [
                i
                for i in on_file
                if i["kind"] == "whole-file"
                or (i["kind"] in ("named", "added") and name in i["nodes"])
            ]
            if not matching:
                problems.append(f"changed node is named by no item: {path}::{name}")
            elif not any(i["id"] in approved for i in matching):
                problems.append(
                    f"changed node's item is not approved: {path}::{name} ({_ids(matching)})"
                )
    return problems


def _blob_text(blobs: dict, path: str) -> str:
    return reader.read_blob_bytes(blobs[path][1], repository_root=ROOT).decode("utf-8")


def tree_facts(base: str, target: str) -> tuple[list[str], dict[str, list[str]], str]:
    """The comparator's three inputs from two commits, read through the git reader.

    Returns the sorted touched paths, a mapping from each touched path to the sorted list
    `changed_nodes` returns for it (empty for a path that is not Python, the manifest included),
    and the manifest change kind.
    """
    before = reader.walk_blobs(base, repository_root=ROOT)
    after = reader.walk_blobs(target, repository_root=ROOT)
    touched = touched_paths(before, after)
    nodes: dict[str, list[str]] = {}
    for path in touched:
        new_source = _blob_text(after, path) if path in after else ""
        nodes[path] = changed_nodes(_blob_text(before, path), new_source, path)
    kind = "none"
    if MANIFEST in touched:
        if MANIFEST in after:
            old = json.loads(_blob_text(before, MANIFEST))
            kind = manifest_change(old, json.loads(_blob_text(after, MANIFEST)))
        else:
            kind = "content"
    return touched, nodes, kind


# ---------------------------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------------------------

OLD_SOURCE: Final[str] = '''"""Doc."""
import os

X = 1
Y, Z = 2, 3


def keep():
    return 1


def change():
    return 1


def gone():
    return 1


class Box:
    size = 1
'''


def _edited(old: str, new: str) -> str:
    assert old in OLD_SOURCE
    return OLD_SOURCE.replace(old, new, 1)


def test_the_comparator_finds_touched_paths_and_changed_nodes() -> None:
    before = {
        "tests/a.py": "b1",
        "tests/b.py": "b2",
        "scripts/c.py": "b3",
        "docs/d.md": "b4",
        ".planning/suite-runtime/e.md": "b5",
        "tests/keep.py": "b6",
    }
    after = {
        "tests/a.py": "b1x",
        "scripts/c.py": "b3",
        "docs/d.md": "b4x",
        "tests/new.py": "n1",
        "tests/keep.py": "b6",
    }
    expected_touched = [".planning/suite-runtime/e.md", "tests/a.py", "tests/b.py"]
    assert touched_paths(before, after) == expected_touched
    assert touched_paths(before, before) == []
    assert changed_nodes(OLD_SOURCE, OLD_SOURCE) == []
    planted = {
        "a changed function": (
            _edited("def change():\n    return 1", "def change():\n    return 2"),
            ["change"],
        ),
        "a removed function": (_edited("def gone():\n    return 1\n\n\n", ""), ["gone"]),
        "a changed constant": (_edited("X = 1", "X = 2"), ["X"]),
        "a changed tuple target": (_edited("Y, Z = 2, 3", "Y, Z = 2, 4"), ["Y", "Z"]),
        "a changed class": (_edited("size = 1", "size = 2"), ["Box"]),
        "a changed import block": (_edited("import os", "import os\nimport re"), [IMPORTS]),
        "a changed module docstring": (_edited('"""Doc."""', '"""Other."""'), [DOCSTRING]),
        "a new function": (OLD_SOURCE + "\n\ndef added():\n    return 3\n", ["added"]),
        "a new constant": (OLD_SOURCE + "\nW = 5\n", ["W"]),
        "a new tuple target": (OLD_SOURCE + "\nV, *U = 1, 2\n", ["U", "V"]),
        "a new plain import": (_edited("import os", "import os\nimport hashlib"), [IMPORTS]),
        "a comment only": (_edited("X = 1", "X = 1  # note"), []),
    }
    for name, (source, expected) in planted.items():
        found = changed_nodes(OLD_SOURCE, source)
        assert isinstance(found, list), name
        assert found == expected, (name, found)
    assert changed_nodes("", "") == []
    assert changed_nodes(OLD_SOURCE, "") == sorted(set(node_table(OLD_SOURCE)) - {OTHER})
    assert set(node_table(OLD_SOURCE)) == {
        IMPORTS,
        DOCSTRING,
        OTHER,
        "X",
        "Y",
        "Z",
        "keep",
        "change",
        "gone",
        "Box",
    }
    assert changed_nodes("def f(:\n", "def g(:\n", path="notes.md") == []
    for call in ({"path": "tests/planted.py"}, {}):
        try:
            changed_nodes("def f(:\n", "def g(:\n", **call)
        except SyntaxError:
            continue
        raise AssertionError(f"an unparseable source was not refused: {call}")
    # A statement that is not a def, class, plain-name assignment or import is one pseudo-node.
    assert node_table("x = 1\n")[OTHER] == ""
    # CR40R2-02: the order of the other statements is part of the comparison.
    two_ifs, swapped = "if A:\n    pass\nif B:\n    pass\n", "if B:\n    pass\nif A:\n    pass\n"
    assert changed_nodes(two_ifs, swapped) == [OTHER]
    # CR40R2-04: only a first-statement string is the docstring; a later one is an other.
    assert changed_nodes('import os\n"a"\n', 'import os\n"b"\n') == [OTHER]
    assert changed_nodes('"""a"""\nimport os\n', '"""b"""\nimport os\n') == [DOCSTRING]
    # CR40R2-01: a binding the old attribution dropped, and a new name with a side effect.
    for source, names in (
        ("_a, *T = [0]", {"_a", "T"}),
        ("_y = (T := None)", {"_y", "T"}),
        ("_q = T[0] = None", {"_q"}),
        ("def _f(a=(T := 1)):\n    pass", {"_f", "T"}),
        ("@dec(T := 1)\ndef _f():\n    pass", {"_f", "T"}),
        ("class _K(object, metaclass=(T := type)):\n    pass", {"_K", "T"}),
        ("def _f():\n    return (T := 1)", {"_f"}),
        ("_v += 1", {"_v"}),
    ):
        assert set(node_table(source)) - {IMPORTS, DOCSTRING, OTHER} == names, source
    assert OTHER in changed_nodes("", "_q = T[0] = None\n")
    assert OTHER in changed_nodes("", "from os import *\n")
    # An import that rebinds a name a def or assignment binds is attributed to that name; a
    # plain new import (such as `hashlib`, plan 40-04) makes no entry of its own.
    bound = "def assign():\n    pass\n"
    for alias in ("from os.path import join as assign", "import assign", "import a.b as assign"):
        found = changed_nodes(bound, bound + alias + "\n")
        assert found == ["<imports>", "assign"], (alias, found)
    assert "hashlib" not in node_table(bound + "import hashlib\n")
    assert changed_nodes(bound, bound + "import hashlib\n") == [IMPORTS]
    for statement in ("a.b = 1", "c[0] = 1", "del X", "print(1)", "if X:\n    pass"):
        found = changed_nodes(OLD_SOURCE, OLD_SOURCE + "\n" + statement + "\n")
        assert found == [OTHER], (statement, found)
        assert changed_nodes("", statement + "\n") == [OTHER], statement
        assert changed_nodes(statement + "\n", "") == [OTHER], statement
    opening = reader.walk_blobs(OPENING_COMMIT, repository_root=ROOT)
    part, tool = _blob_text(opening, PARTITION), _blob_text(opening, TOOL)
    shape = "manifest_shape_problems(*args, **kwargs)"
    gone = "test_the_manifest_has_the_pinned_shape_and_three_shards"
    appended = {
        "a conditional redefinition": f"if True:\n    def {shape}:\n        return []\n",
        "a del of an existing test": f"del {gone}\n",
        "a try-block redefinition": f"try:\n    def {shape}:\n        return []\nexcept OSError:\n"
        "    pass\n",
        "a globals() rebinding": f"globals()[{gone!r}] = lambda: None\n",
        "a for loop deleting tests": "for _n in [k for k in globals() if k.startswith('test_')]:\n"
        "    del globals()[_n]\n",
    }
    for name, tail in appended.items():
        found = changed_nodes(part, part + "\n\n" + tail)
        assert found == [OTHER], (name, found)
        nodes = {PARTITION: found}
        assert _problems([PARTITION], nodes, "none", _approved("E3")) == [
            f"changed node is named by no item: {PARTITION}::{OTHER}"
        ], name
    # CR40R2-01: a rebinding that rides on a new name, a dropped binding form or an import.
    rider = {
        "a new name that pops a test": (f"_ = globals().pop({gone!r})", ["_"]),
        "a new class body that pops": (f"class _K:\n    globals().pop({gone!r})", ["_K"]),
        "a new default that pops": (f"def _f(a=globals().pop({gone!r})):\n    pass", ["_f"]),
        "a starred rebinding of a test": (f"_a, *{gone} = [0]", ["_a", gone]),
        "a walrus rebinding of a test": (f"_y = ({gone} := None)", ["_y", gone]),
        "a subscript co-target": (f"_q = globals()[{gone!r}] = None", [OTHER, "_q"]),
    }
    for name, (tail, expected) in rider.items():
        found = changed_nodes(part, part + "\n\n" + tail + "\n")
        assert found == sorted(expected), (name, found)
        if "starred" in name or "walrus" in name:
            assert gone in found, (name, found)  # CR40R3-05: the test's own name is reported
        problems = _problems([PARTITION], {PARTITION: found}, "none", _approved("E3"))
        assert f"changed node is named by no item: {PARTITION}::{found[0]}" in problems, name
    aliased = tool + "\nfrom os.path import join as assign\n"
    found = changed_nodes(tool, aliased)
    assert found == [IMPORTS, "assign"], found
    assert _problems([TOOL], {TOOL: found}, "none", _approved("E6", "E7", "E7a")) == [
        f"changed node is named by no item: {TOOL}::assign"
    ]
    edited = tool.replace("    sys.exit(main())", "    sys.exit(0)", 1)
    assert edited != tool and changed_nodes(tool, edited) == [OTHER]
    assert _problems([TOOL], {TOOL: [OTHER]}, "none", _approved("E7a")) == [
        f"changed node is named by no item: {TOOL}::{OTHER}"
    ]
    assert changed_nodes(tool, tool) == []


def _approved(*ids: str) -> set[str]:
    return set(ids)


def _problems(touched, nodes, kind, approved):
    return completeness_problems(touched, nodes, kind, ITEMS, approved)


def test_a_touched_item_missing_from_the_signed_list_is_reported() -> None:
    assert _problems([], {}, "none", _approved()) == []
    # A planted touched file with no item.
    assert _problems(["tests/test_planted.py"], {}, "none", _approved("E1")) == [
        "touched file is on no item: tests/test_planted.py"
    ]
    # The E1 and E2 shapes: a helper, a constant and a test function in the partition file.
    nodes = {PARTITION: ["SHARD_NAMES", "manifest_shape_problems", "test_unlisted_function"]}
    everything = _approved("E1", "E2", "E3")
    assert _problems([PARTITION], nodes, "none", everything) == [
        f"changed node is named by no item: {PARTITION}::test_unlisted_function"
    ]
    only_e3 = _problems([PARTITION], nodes, "none", _approved("E3"))
    assert only_e3 == [
        f"changed node's item is not approved: {PARTITION}::SHARD_NAMES (E1)",
        f"changed node's item is not approved: {PARTITION}::manifest_shape_problems (E2)",
        f"changed node is named by no item: {PARTITION}::test_unlisted_function",
    ]
    none_approved = _problems([PARTITION], nodes, "none", _approved())
    assert none_approved[0] == f"touched file has no approved item: {PARTITION} (E1, E2, E3)"
    assert len(none_approved) == 4
    complete = {PARTITION: ["SHARD_NAMES", "manifest_shape_problems"]}
    assert _problems([PARTITION], complete, "none", everything) == []
    # (a) the two-name E7 tuple and the module docstring.
    tool_nodes = {TOOL: [IMPORTS, "main"]}
    assert _problems([TOOL], tool_nodes, "none", _approved("E7")) == []
    assert _problems([TOOL], tool_nodes, "none", _approved("E6", "E7a")) == [
        f"changed node's item is not approved: {TOOL}::<imports> (E7)",
        f"changed node's item is not approved: {TOOL}::main (E7)",
    ]
    docstring = {TOOL: [DOCSTRING]}
    assert _problems([TOOL], docstring, "none", _approved("E6", "E7", "E7a")) == [
        f"changed node is named by no item: {TOOL}::<module docstring>"
    ]
    # (b) a new additive node in a touched pre-existing file; an added item signs its names.
    assert _problems([TOOL], {TOOL: []}, "none", _approved("E7a")) == []
    assert _problems([TOOL], {TOOL: ["weigh"]}, "none", _approved("E7a")) == []
    assert _problems([TOOL], {TOOL: ["weigh"]}, "none", _approved("E6", "E7")) == [
        f"changed node's item is not approved: {TOOL}::weigh (E7a)",
    ]
    assert _problems([TOOL], {TOOL: []}, "none", _approved()) == [
        f"touched file has no approved item: {TOOL} (E6, E7, E7a)"
    ]
    assert _problems([TOOL], {TOOL: ["_cmd_assign"]}, "none", _approved("E7a")) == [
        f"changed node's item is not approved: {TOOL}::_cmd_assign (E6)"
    ]
    assert _problems([TOOL], {TOOL: ["compare"]}, "none", _approved("E6", "E7", "E7a")) == [
        f"changed node is named by no item: {TOOL}::compare"
    ]
    # (c) a whole-file item.
    assert _problems([PROCEDURE], {PROCEDURE: []}, "none", _approved("E9")) == []
    assert _problems([PROCEDURE], {PROCEDURE: []}, "none", _approved()) == [
        f"touched file has no approved item: {PROCEDURE} (E9)"
    ]
    # (d) a path that is not Python parses nothing.
    old_text, new_text = "Rule one (\nbody\n", "Rule two (\nbody\n"
    markdown = {
        PROCEDURE: changed_nodes(old_text, new_text, path=PROCEDURE),
        TEMPLATE: changed_nodes(old_text, new_text, path=TEMPLATE),
        MANIFEST: changed_nodes(old_text, new_text, path=MANIFEST),
        ".planning/suite-runtime/PLANTED.md": [],
    }
    assert markdown[PROCEDURE] == [] and markdown[MANIFEST] == []
    for call in ({"path": "tests/planted.py"}, {}):
        try:
            changed_nodes(old_text, new_text, **call)
        except SyntaxError:
            continue
        raise AssertionError(f"the planted text parsed as Python: {call}")
    assert _problems([PROCEDURE], markdown, "none", _approved("E9")) == []
    assert _problems([PROCEDURE], markdown, "none", _approved()) == [
        f"touched file has no approved item: {PROCEDURE} (E9)"
    ]
    assert _problems([TEMPLATE], markdown, "none", _approved("E10")) == []
    assert _problems([TEMPLATE], markdown, "none", _approved("E9")) == [
        f"touched file has no approved item: {TEMPLATE} (E10)"
    ]
    both = _problems([PROCEDURE, TEMPLATE], markdown, "none", _approved())
    assert both == [
        f"touched file has no approved item: {TEMPLATE} (E10)",
        f"touched file has no approved item: {PROCEDURE} (E9)",
    ]
    planted_md = ".planning/suite-runtime/PLANTED.md"
    assert _problems([planted_md], markdown, "none", _approved("E9", "E10")) == [
        f"touched file is on no item: {planted_md}"
    ]
    # A manifest kind that is not exactly none, rows or content is a problem of its own.
    for kind in ("contents", "Rows", None, "row", "", 1):
        assert _problems([], {}, kind, _approved("M1", "M3", "M4")) == [
            f"unknown manifest kind: {kind!r}"
        ], kind
    # The manifest is judged by its kind and by nothing else.
    assert _problems([MANIFEST], {MANIFEST: []}, "none", _approved()) == []
    assert _problems([MANIFEST, TOOL], {TOOL: []}, "rows", _approved("E7a", "M4")) == []
    # A new-file item is never touched; a listed item whose file did not change is no problem.
    assert _problems([], {}, "none", _approved()) == []


def test_a_manifest_row_only_change_needs_item_m4_and_no_other() -> None:
    opening = {
        "manifest_version": 1,
        "measured": True,
        "unsharded_collected": 4995,
        "shards": [
            {"name": "shard-1", "files": ["tests/a.py"], "collected": 10, "seconds": 5.0},
            {"name": "shard-2", "files": ["tests/b.py"], "collected": 20, "seconds": 6.0},
        ],
    }

    def variant(edit) -> dict:
        copy = json.loads(json.dumps(opening))
        edit(copy)
        return copy

    rows_added = variant(lambda m: m["shards"][0]["files"].append("tests/c.py"))
    rows_moved = variant(lambda m: m["shards"][1]["files"].append(m["shards"][0]["files"].pop()))
    names = variant(lambda m: m["shards"][0].update(name="shard-9"))
    measured = variant(lambda m: m.update(measured=False))
    figure = variant(lambda m: m["shards"][0].update(collected=11))
    more_shards = variant(lambda m: m["shards"].append({"name": "x", "files": []}))
    assert manifest_change(opening, opening) == "none"
    assert manifest_change(opening, rows_added) == "rows"
    assert manifest_change(opening, rows_moved) == "rows"
    for content in (names, measured, figure, more_shards):
        assert manifest_change(opening, content) == "content"
    rows_message = "manifest rows changed without item M4 approved"
    content_message = "manifest content changed without an approved manifest item"
    touched = [MANIFEST]
    assert _problems(touched, {}, "rows", _approved()) == [rows_message]
    assert _problems(touched, {}, "rows", _approved("M1", "M2", "M3", "E7a")) == [rows_message]
    assert _problems(touched, {}, "rows", _approved("M4")) == []
    assert _problems(touched, {}, "content", _approved()) == [content_message]
    assert _problems(touched, {}, "content", _approved("M4", "M2")) == [content_message]
    assert _problems(touched, {}, "content", _approved("M1")) == []
    assert _problems(touched, {}, "content", _approved("M3")) == []
    assert _problems(touched, {}, "none", _approved()) == []
    # The manifest message comes first, then the other touched paths.
    mixed = _problems([TOOL, MANIFEST], {TOOL: []}, "rows", _approved())
    assert mixed == [rows_message, f"touched file has no approved item: {TOOL} (E6, E7, E7a)"]


def test_the_opening_commit_is_in_history_and_holds_the_watched_trees() -> None:
    head = reader.resolve_head_commit(repository_root=ROOT)
    assert reader.is_ancestor(OPENING_COMMIT, head, repository_root=ROOT)
    blobs = reader.walk_blobs(OPENING_COMMIT, repository_root=ROOT)
    for path in (TOOL, MANIFEST, PARTITION, PROCEDURE, TEMPLATE):
        assert path in blobs, path
    checked = 0
    for item in ITEMS:
        path, kind = item["file"], item["kind"]
        if kind in ("named", "added"):
            assert path in blobs, item["id"]
            names = set(node_table(_blob_text(blobs, path)))
            for name in item["nodes"]:
                if kind == "named":
                    assert name in names, (item["id"], name)
                else:
                    assert name not in names, (item["id"], name)
                checked += 1
        elif kind in ("whole-file", "manifest"):
            assert path in blobs, item["id"]
            assert item["nodes"] == ()
        else:
            assert kind == "new-file" and path not in blobs, item["id"]
            assert item["nodes"] == ()
    assert checked == sum(len(i["nodes"]) for i in ITEMS if i["kind"] in ("named", "added"))
    assert checked > 20
    # `tree_facts` reads two real trees: the same commit twice sees nothing; the 40-01 commit
    # touched the tool and the manifest rows and changed no pre-existing node.
    assert tree_facts(OPENING_COMMIT, OPENING_COMMIT) == ([], {}, "none")
    later = "0bee44c6cd0aa21bb48475c21baa95f618753b5d"
    assert reader.is_ancestor(later, head, repository_root=ROOT)
    touched, nodes, kind = tree_facts(OPENING_COMMIT, later)
    assert touched == [TOOL, MANIFEST] and kind == "rows"
    # Its new tool names are reported, E7a signs them, and no pre-existing node changed.
    assert nodes[MANIFEST] == [] and OTHER not in nodes[TOOL]
    assert nodes[TOOL] and not set(nodes[TOOL]) & set(node_table(_blob_text(blobs, TOOL)))
    assert _problems(touched, nodes, kind, {"E7a", "M4"}) == []
    assert _problems(touched, nodes, kind, set()) == [
        "manifest rows changed without item M4 approved",
        f"touched file has no approved item: {TOOL} (E6, E7, E7a)",
    ] + [f"changed node's item is not approved: {TOOL}::{n} (E7a)" for n in nodes[TOOL]]
    # CR40R3-05: planted controls for `removed_tests`, then the standing real-tree assertion.
    two = "def test_a():\n    pass\n\nasync def test_b():\n    pass\n\ndef helper():\n    pass\n"
    assert removed_tests(two, two) == []
    assert removed_tests(two, two + "\ndef test_c():\n    pass\n") == []
    assert removed_tests(two, "async def test_b():\n    pass\n\ndef helper():\n    pass\n") == [
        "test_a"
    ]
    assert removed_tests(two, two.replace("def test_a():", "def test_a2():")) == ["test_a"]
    assert removed_tests(two, two.replace("def test_a():\n    pass", "test_a = 1")) == ["test_a"]
    assert removed_tests(two, two + "\ndel test_b\n") == ["test_b"]
    assert removed_tests(two, two + "\ntest_a = None\n") == ["test_a"]
    assert removed_tests(two.replace("async def test_b():\n    pass", "del test_b"), two) == []
    assert removed_tests(two, two.replace("async def test_b():\n    pass", "del test_b")) == [
        "test_b"
    ]
    assert removed_tests(two, two.replace("def test_a():", "if True:\n  def test_a():")) == [
        "test_a"
    ]
    assert removed_tests(two, "def (:\n") == ["test_a", "test_b"]
    assert removed_tests("def (:\n", two) == []
    # The real trees: one walk of the opening commit (already read above), one of HEAD.
    after_head = reader.walk_blobs(head, repository_root=ROOT)
    # A path whose blob id is the same at both commits cannot have lost a test, so only the
    # changed or removed ones are read (one subprocess per blob read is slow).
    missing = []
    for path in touched_paths(blobs, after_head):
        if path.endswith(".py") and path.startswith(("tests/", "scripts/")):
            new_source = _blob_text(after_head, path) if path in after_head else ""
            old_source = _blob_text(blobs, path)
            missing += [f"{path}::{n}" for n in removed_tests(old_source, new_source)]
    assert missing == [], missing
    # The control that a later deletion would fail the standing assertion.
    gone = "test_the_manifest_has_the_pinned_shape_and_three_shards"
    part_old = _blob_text(blobs, PARTITION)
    assert gone in part_old
    start = part_old.index(f"def {gone}")
    part_new = part_old[:start] + "\n\n\n_removed = 1\n"
    assert gone in removed_tests(part_old, part_new)
    assert removed_tests(part_old, part_old) == []
