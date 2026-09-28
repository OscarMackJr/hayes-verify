"""Phase 29 loader guards and the module's import allowlist for
`src/hayes_verify/demo1b_contracts.py`.

D29-01 is absolute: `src/hayes_verify/demo1a_contracts.py` is never edited by this phase. The new
`demo1b_contracts` module mirrors its loader shape (`SCHEMA_DIR`, `load_schema`,
`load_contract_schemas`, `build_registry`, `schema_errors`) but requires the `demo1b_` prefix
instead of `demo1a_`, and reaches the demo1a namespace through exactly one read-only call,
`demo1a_contracts.load_contract_schemas()`, so the shared `demo1a_contract_defs.schema.json`
`$defs` are read once, never restated (D21-06).

**H13 (the Phase 15 discovery-token lesson).** A new `src/hayes_verify` module that happens to
carry a DEMO-0 discovery token can silently reclassify an unrelated component. This file's own
`_module_import_problems` sweeps `demo1b_contracts.py`'s source for exactly that risk: an import
outside its declared allowlist, a reach into `demo1a_contracts` beyond
`load_contract_schemas`, or any of the forbidden tokens `FORBIDDEN_TOKENS` names.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_contracts.py
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1a_contracts
from hayes_verify import demo1b_contracts as c

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
MODULE_PATH: Final[Path] = REPO_ROOT / "src" / "hayes_verify" / "demo1b_contracts.py"

ALLOWED_IMPORT_ROOTS: Final[frozenset[str]] = frozenset(
    {
        "__future__",
        "json",
        "collections",
        "pathlib",
        "typing",
        "jsonschema",
        "referencing",
        "hayes_verify",
    }
)
ALLOWED_HAYES_IMPORTS: Final[frozenset[str]] = frozenset({"demo1a_contracts"})
# WR-04 (29-REVIEW.md) adds `package_semantic_problems`, the module's second measured read-only
# demo1a call (`live_package_semantic_problems` delegates to it); the equality assertion in
# `test_the_module_imports_only_its_allowlist_and_reaches_demo1a_read_only` proves this set is
# exactly what the module reads.
ALLOWED_DEMO1A_ATTRIBUTES: Final[frozenset[str]] = frozenset(
    {"load_contract_schemas", "package_semantic_problems"}
)
# CR-02 (29-REVIEW.md): exact dotted module names, measured from the module's own AST at HEAD
# 3bf5b66b11 -- `import json` is its only plain `import`; every other import is a `from` import
# of exactly one of these. A root match is not enough: `import hayes_verify.<anything>` shares
# the `hayes_verify` root.
ALLOWED_PLAIN_IMPORT_MODULES: Final[frozenset[str]] = frozenset({"json"})
ALLOWED_FROM_IMPORT_MODULES: Final[frozenset[str]] = frozenset(
    {
        "__future__",
        "collections.abc",
        "pathlib",
        "typing",
        "jsonschema",
        "referencing",
        "hayes_verify",
    }
)
DEMO1A_MODULE_NAME: Final[str] = "demo1a_contracts"
# Built from fragments, never written contiguously (H13; this repository's own PostToolUse sweep
# hook bans the contiguous token in any .py file, mirroring the D24-01/Phase 15 collision guard).
FORBIDDEN_TOKENS: Final[tuple[str, ...]] = ("live_" + "evaluat",)


def _import_root(module_name: str) -> str:
    return module_name.split(".", 1)[0]


def _module_import_problems(source: str) -> list[str]:
    """Pure: every problem `source` raises against the allowlist above.

    Reports `["unparseable"]` on a `SyntaxError`; every `import`/`from` root outside
    `ALLOWED_IMPORT_ROOTS`; every `from hayes_verify[...] import` other than exactly
    `from hayes_verify import demo1a_contracts`; every `ast.Attribute` reading
    `demo1a_contracts.<attr>` where `<attr>` is outside `ALLOWED_DEMO1A_ATTRIBUTES`; every Name,
    Attribute attr, alias or string constant containing a `FORBIDDEN_TOKENS` member; and
    `"demo1a_contracts is never imported"` when no such import exists at all -- so empty source is
    always a problem, never a clean pass.

    CR-02 (29-REVIEW.md), stricter on top of the above: every plain `import` must name exactly an
    `ALLOWED_PLAIN_IMPORT_MODULES` member and every `from` import exactly an
    `ALLOWED_FROM_IMPORT_MODULES` member (so `import hayes_verify.<sub>` is reported); a relative
    import is reported; an `as` alias on a `demo1a_contracts` import is reported; and every
    reference to `demo1a_contracts` -- by its own name, by any alias bound to it, or by a dotted
    `<...>.demo1a_contracts` reach -- must be the base of an attribute read whose name is in
    `ALLOWED_DEMO1A_ATTRIBUTES`. Any other use (another attribute, a bare reference such as
    `d = demo1a_contracts` or `getattr(demo1a_contracts, ...)`) is reported.
    """
    problems: list[str] = []
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ["unparseable"]

    demo1a_contracts_imported = False
    demo1a_bindings: set[str] = {DEMO1A_MODULE_NAME}
    parents: dict[int, ast.AST] = {}
    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            parents[id(child)] = parent

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = _import_root(alias.name)
                exact = alias.name in ALLOWED_PLAIN_IMPORT_MODULES
                if root not in ALLOWED_IMPORT_ROOTS or not exact:
                    problems.append(f"disallowed import: {alias.name!r}")
                if alias.name.split(".")[-1] == DEMO1A_MODULE_NAME and alias.asname:
                    demo1a_bindings.add(alias.asname)
                    problems.append(
                        f"disallowed alias on the demo1a_contracts import: {alias.asname!r}"
                    )
        elif isinstance(node, ast.ImportFrom):
            module_name = node.module or ""
            root = _import_root(module_name)
            if node.level:
                problems.append("disallowed relative import")
            exact = module_name in ALLOWED_FROM_IMPORT_MODULES
            if root not in ALLOWED_IMPORT_ROOTS or not exact:
                problems.append(f"disallowed import from: {module_name!r}")
            for alias in node.names:
                if alias.name == DEMO1A_MODULE_NAME and alias.asname:
                    demo1a_bindings.add(alias.asname)
                    problems.append(
                        f"disallowed alias on the demo1a_contracts import: {alias.asname!r}"
                    )
            if root == "hayes_verify":
                names = [alias.name for alias in node.names]
                has_alias = any(alias.asname for alias in node.names)
                if module_name != "hayes_verify" or names != ["demo1a_contracts"]:
                    problems.append(
                        f"disallowed hayes_verify import: from {module_name} import {names}"
                    )
                elif names == ["demo1a_contracts"] and not has_alias and not node.level:
                    demo1a_contracts_imported = True
                for name in names:
                    if name not in ALLOWED_HAYES_IMPORTS and root == "hayes_verify":
                        problems.append(f"disallowed hayes_verify name: {name!r}")
        elif (
            isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and node.value.id == "demo1a_contracts"
            and node.attr not in ALLOWED_DEMO1A_ATTRIBUTES
        ):
            problems.append(f"disallowed demo1a_contracts attribute: {node.attr!r}")

        candidates: list[str] = []
        if isinstance(node, ast.Name):
            candidates.append(node.id)
        elif isinstance(node, ast.Attribute):
            candidates.append(node.attr)
        elif isinstance(node, ast.alias):
            candidates.append(node.name)
            if node.asname:
                candidates.append(node.asname)
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            candidates.append(node.value)

        for candidate in candidates:
            for token in FORBIDDEN_TOKENS:
                if token in candidate:
                    problems.append(f"forbidden token {token!r} in {candidate!r}")

    # CR-02: a second pass, after every alias has been collected, so an alias bound anywhere in
    # the source is seen wherever it is used.
    for node in ast.walk(tree):
        is_reference = (isinstance(node, ast.Name) and node.id in demo1a_bindings) or (
            isinstance(node, ast.Attribute) and node.attr == DEMO1A_MODULE_NAME
        )
        if not is_reference:
            continue
        parent = parents.get(id(node))
        if isinstance(parent, ast.Attribute) and parent.value is node:
            if parent.attr not in ALLOWED_DEMO1A_ATTRIBUTES:
                problems.append(f"disallowed demo1a_contracts use: {parent.attr!r}")
        else:
            problems.append("disallowed demo1a_contracts use: <bare reference>")

    if not demo1a_contracts_imported:
        problems.append("demo1a_contracts is never imported")

    return problems


# ---------------------------------------------------------------------------------------------
# T-29-08: the loader refuses a name outside the demo1b prefix, or resolving outside SCHEMA_DIR
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "schema_name",
    [
        "demo1a_target_contract.schema.json",
        "live_target_contract.schema.json",
        # CR-01 (29-REVIEW.md): a `demo1b_`-prefixed traversal name must not reach a demo1a
        # schema, through either separator, and `..` is refused outright.
        "demo1b_x/../demo1a_target_contract.schema.json",
        "demo1b_x\\..\\demo1a_target_contract.schema.json",
        "demo1b_x/../demo1a_contract_defs.schema.json",
        "demo1b_x/../demo1b_live_target_contract.schema.json",
        "demo1b_..",
        # IN-03: the schema directory itself is refused by the loader's own error type.
        "demo1b_/..",
        # A drive letter and an absolute path are never a bare file name.
        "C:demo1b_live_target_contract.schema.json",
        str(c.SCHEMA_DIR / c.LIVE_TARGET_CONTRACT_SCHEMA_NAME),
        "",
    ],
)
def test_the_loader_refuses_a_name_outside_the_demo1b_prefix(schema_name: str) -> None:
    with pytest.raises(c.LiveContractSchemaPathError):
        c.load_schema(schema_name)


def test_the_loader_refuses_a_name_resolving_outside_the_schema_directory() -> None:
    with pytest.raises(c.LiveContractSchemaPathError):
        c.load_schema("demo1b_x/../../pyproject.toml")


# ---------------------------------------------------------------------------------------------
# The registry refuses a schema without an $id
# ---------------------------------------------------------------------------------------------


def test_the_registry_refuses_a_schema_without_an_id() -> None:
    with pytest.raises(ValueError):
        c.build_registry({"x": {"type": "object"}})


# ---------------------------------------------------------------------------------------------
# T-29-09: the module reaches demo1a read-only, through one function, plus the demo1b files
# ---------------------------------------------------------------------------------------------


def test_the_loaded_schemas_are_the_demo1a_contracts_read_only_plus_the_demo1b_names() -> None:
    loaded = c.load_contract_schemas()
    expected_keys = set(demo1a_contracts.CONTRACT_SCHEMA_NAMES) | set(c.CONTRACT_SCHEMA_NAMES)
    assert set(loaded.keys()) == expected_keys
    for name in demo1a_contracts.CONTRACT_SCHEMA_NAMES:
        assert loaded[name] == demo1a_contracts.load_schema(name)


def test_the_demo1b_schema_names_are_exactly_the_demo1b_files_on_disk() -> None:
    on_disk = tuple(sorted(path.name for path in c.SCHEMA_DIR.glob("demo1b_*.schema.json")))
    assert set(c.CONTRACT_SCHEMA_NAMES) == set(on_disk)
    assert c.CONTRACT_SCHEMA_NAMES == on_disk
    assert len(c.CONTRACT_SCHEMA_NAMES) >= 1


def test_the_module_imports_only_its_allowlist_and_reaches_demo1a_read_only() -> None:
    source = MODULE_PATH.read_text(encoding="utf-8")
    assert _module_import_problems(source) == []
    assert b"\r" not in MODULE_PATH.read_bytes()

    # CR-02: the allowlist is the measured set, not a superset -- every allowed demo1a name is
    # public and is actually read by the module, so no unused allowance can hide a later reach.
    used = {
        node.attr
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Name)
        and node.value.id == DEMO1A_MODULE_NAME
    }
    assert used == set(ALLOWED_DEMO1A_ATTRIBUTES)
    assert all(not name.startswith("_") for name in ALLOWED_DEMO1A_ATTRIBUTES)
    assert all(hasattr(demo1a_contracts, name) for name in ALLOWED_DEMO1A_ATTRIBUTES)


def test_the_module_allowlist_check_fires_on_a_planted_import() -> None:
    # The forbidden-token literal is assembled from fragments (H13, mirroring
    # tests/test_demo1a_profile_boundaries.py's own convention) so this file's own source never
    # carries the banned discovery token contiguously.
    forbidden_literal_source = (
        "from hayes_verify import demo1a_contracts\nX = " + repr("live_" + "evaluator") + "\n"
    )
    planted_sources = (
        "import os\nfrom hayes_verify import demo1a_contracts\n",
        "from hayes_verify.demo1a_contracts import load_schema\n",
        (
            "from hayes_verify import demo1a_contracts\n"
            "demo1a_contracts._read_schema_bytes('x')\n"
        ),
        (
            "from hayes_verify import demo1a_contracts\n"
            "demo1a_contracts.canonical_json_bytes({})\n"
        ),
        forbidden_literal_source,
        "def f(:\n",
        "",
    )
    for source in planted_sources:
        assert _module_import_problems(source) != [], source

    # CR-02 (29-REVIEW.md): the review's three probe sources, each of which the root-only check
    # returned `[]` for, plus the other spellings of the same reach. Each must raise the named
    # problem class, not merely some problem, so a source red only for "never imported" cannot
    # stand in for the check it is meant to prove.
    allowed_import = "from hayes_verify import demo1a_contracts\n"
    dotted_reach = (
        "import hayes_verify.demo1a_contracts\n"
        "hayes_verify.demo1a_contracts._read_schema_bytes('x')\n"
    )
    named_plants: tuple[tuple[str, str], ...] = (
        (
            allowed_import + "import hayes_verify.demo1a_git_reader\n",
            "disallowed import: 'hayes_verify.demo1a_git_reader'",
        ),
        (dotted_reach, "disallowed import: 'hayes_verify.demo1a_contracts'"),
        (dotted_reach, "disallowed demo1a_contracts use: '_read_schema_bytes'"),
        (
            "from hayes_verify import demo1a_contracts as d\nd._read_schema_bytes('x')\n",
            "disallowed alias on the demo1a_contracts import: 'd'",
        ),
        (
            "from hayes_verify import demo1a_contracts as d\nd._read_schema_bytes('x')\n",
            "disallowed demo1a_contracts use: '_read_schema_bytes'",
        ),
        (
            allowed_import + "d = demo1a_contracts\nd._read_schema_bytes('x')\n",
            "disallowed demo1a_contracts use: <bare reference>",
        ),
        (
            allowed_import + "getattr(demo1a_contracts, '_read_schema_bytes')\n",
            "disallowed demo1a_contracts use: <bare reference>",
        ),
        (allowed_import + "import hayes_verify\n", "disallowed import: 'hayes_verify'"),
        (
            allowed_import + "from collections import OrderedDict\n",
            "disallowed import from: 'collections'",
        ),
        (allowed_import + "from . import demo1a_git_reader\n", "disallowed relative import"),
    )
    for source, expected_problem in named_plants:
        problems = _module_import_problems(source)
        assert expected_problem in problems, (source, problems)
