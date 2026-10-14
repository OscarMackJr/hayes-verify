"""The D40-06 comparator: every touched pre-existing file and node must be on the signed list.

Decision D40-06. Plan 40-02 builds the comparator and its planted controls. The real assertion
against HEAD, or against a bound commit, is written by a later plan, because its target is the
developer's answer to D1.

How it works. `tree_facts` reads two commits through the git reader and returns three inputs:
the sorted list of touched paths under the watched directories, a mapping from each touched
path to the sorted list of its changed pre-existing top-level nodes, and the kind of the
manifest change. `completeness_problems` matches those inputs with the items of the signed
list and the set of approved item ids, by the three-step rule documented on that function.

Limits, stated. Only Python is parsed. A node is a top-level function, class or assignment
target, plus the two pseudo-nodes `<imports>` and `<module docstring>`. Nodes are compared by
`ast.dump`, so a comment-only edit is seen at file level only. Every other top-level statement
(a conditional block, a `del`, a bare call, an assignment with no plain-name target) is joined
into the one pseudo-node `<other statements>`, so an added, removed or edited one of them is
reported as a change to that node. A node added to a pre-existing file is not
compared node by node: the file must be on an approved item, and no test checks that an `added`
item names every new node. A listed item whose file did not change is not a problem.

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
    """
    touched = []
    for path, blob in before.items():
        if not path.startswith(WATCHED):
            continue
        if path not in after or after[path] != blob:
            touched.append(path)
    return sorted(touched)


def _target_names(node: ast.stmt) -> list[str]:
    names: list[str] = []
    if isinstance(node, ast.Assign):
        stack = list(node.targets)
    elif isinstance(node, ast.AnnAssign):
        stack = [node.target]
    else:
        return names
    while stack:
        target = stack.pop(0)
        if isinstance(target, ast.Name):
            names.append(target.id)
        elif isinstance(target, (ast.Tuple, ast.List)):
            stack = list(target.elts) + stack
    return names


def node_table(source: str) -> dict[str, str]:
    """Top-level node name to the `ast.dump` of its definition, plus the two pseudo-nodes."""
    tree = ast.parse(source)
    table: dict[str, str] = {}
    imports: list[str] = []
    other: list[str] = []
    for index, node in enumerate(tree.body):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            table[node.name] = table.get(node.name, "") + ast.dump(node)
        elif isinstance(node, (ast.Assign, ast.AnnAssign)) and _target_names(node):
            for name in _target_names(node):
                table[name] = table.get(name, "") + ast.dump(node)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            imports.append(ast.dump(node))
        elif (
            index == 0
            and isinstance(node, ast.Expr)
            and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, str)
        ):
            continue
        else:
            other.append(ast.dump(node))
    table[IMPORTS] = "".join(imports)
    table[DOCSTRING] = ast.get_docstring(tree, clean=False) or ""
    table[OTHER] = "".join(other)
    return table


def changed_nodes(old_source: str, new_source: str, path: str | None = None) -> list[str]:
    """The sorted names of pre-existing top-level nodes that changed or were removed.

    A new node is not named. When `path` is given and does not end in `.py`, nothing is read or
    parsed and the answer is empty; with `path` omitted or ending in `.py` both sources are
    parsed, and a source that does not parse raises `SyntaxError`.
    """
    if path is not None and not path.endswith(".py"):
        return []
    old = node_table(old_source)
    new = node_table(new_source)
    return sorted(name for name, dump in old.items() if new.get(name) != dump)


def manifest_change(old: dict, new: dict) -> str:
    """`none`, `rows` (only the `files` lists differ) or `content` (anything else differs)."""
    if old == new:
        return "none"

    def stripped(manifest: dict) -> dict:
        shards = [{k: v for k, v in s.items() if k != "files"} for s in manifest["shards"]]
        return {**{k: v for k, v in manifest.items() if k != "shards"}, "shards": shards}

    return "rows" if stripped(old) == stripped(new) else "content"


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
    file has no approved item`. (3) For every changed node `n` of that path, `C` is the items of
    `F` that are whole-file, or named with `n` in their nodes: none gives `changed node is named
    by no item`; no approved one gives `changed node's item is not approved`. An `added` item
    matches its file only and never signs a node. The result is ordered: the manifest, then the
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
                if i["kind"] == "whole-file" or (i["kind"] == "named" and name in i["nodes"])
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
        "a new function": (OLD_SOURCE + "\n\ndef added():\n    return 3\n", []),
        "a new constant": (OLD_SOURCE + "\nW = 5\n", []),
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
    # (b) a new additive node in a touched pre-existing file; an added item signs no node.
    assert _problems([TOOL], {TOOL: []}, "none", _approved("E7a")) == []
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
    assert nodes == {TOOL: [], MANIFEST: []} and all(OTHER not in v for v in nodes.values())
