"""DIAG-02, DIAG-03, D28-06, D28-07, D28-08, D28-09, D28-10: Phase 28 governance tests.

Three properties, one file. D28-06's no-write AST sweep proves that no declared Phase 28 test
file, and no declared function (with the same-module helpers it names) in an older file, spells a
write-capable call or import, uses a `hayes_verify` or test-helper name outside a pinned
allowlist, or hands a sanctioned throwaway-git helper anything but the test's own `tmp_path` and a
repository not derived from this repository's root or the EMS root -- the enforcing check the
threat model's `../ems` row names. It is static: it does not trace into `hayes_verify` itself,
whose reachable surface is the pinned allowlist (28-REVIEW.md CR-01). D28-07 and
D28-08's prediction pins prove the pre-registered DEMO-1B W1 prediction
(`docs/demo1b/DEMO_1B_W1_PREDICTION.json`) hashes to the pre-registered digest, was committed
alone, has never been edited since, and agrees with both the resolver at the confirmed EMS pin
and the Phase 26 golden fixture. D28-09's commit-order walker proves no commit touching a
transport/live module path precedes the prediction commit, with a pinned pattern set and a
negative control proving the walker actually fires. D28-10 is the standing constraint all three
of the prediction tests rest on: the prediction is never edited after the commit named above.

**This file never writes the repository or the EMS sibling.** Its only writes happen inside
`_throwaway_git`'s own `tmp_path` sandbox (defined in `tests/test_demo1a_readonly_proof.py`, not
this module): every throwaway history this file builds lives under a temporary directory, never
under this repository's own root and never under `../ems`. The `test_no_write_*` tests below are
the mechanism that proves the no-write claim for this file and for `test_demo1a_w1_diagnosis.py`,
rather than merely asserting it in prose (CLAUDE.md Section Threat models: a mitigation must name
what enforces it).

Reproduction (never a bare `python`, T-1-28 -- a sibling worktree shadows `hayes_verify` on the
system interpreter):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_phase28_governance.py
"""

from __future__ import annotations

import ast
import functools
import hashlib
import inspect
import json
import re
from pathlib import Path
from typing import Final

import pytest
import test_demo1a_readonly_proof as readonly_proof
from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway, _init_throwaway
from test_demo1a_readonly_proof import _git_argument_refusal, _throwaway_git
from test_demo1a_w1_diagnosis import _return_names

from hayes_verify import demo1a_applicability_resolution as r
from hayes_verify import demo1a_checkpoint_ancestry as checkpoint_ancestry
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_control_evaluators as evaluators
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_profile_approval_gate as gate
from hayes_verify import demo1a_run_entrypoint as entrypoint

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
EMS_ROOT: Final[Path] = REPO_ROOT.parent / "ems"

# ---------------------------------------------------------------------------------------------
# D28-06: the no-write AST sweep
# ---------------------------------------------------------------------------------------------

# Every Phase 28 file this sweep scans in full. `test_no_write_every_phase_twenty_eight_test_
# file_is_scanned` proves this set is complete against the files actually on disk.
PHASE_TWENTY_EIGHT_SCANNED_FILES: Final[frozenset[str]] = frozenset(
    {
        "tests/test_demo1a_w1_diagnosis.py",
        "tests/test_demo1a_phase28_governance.py",
        "tests/test_demo1a_w1_gate_record.py",
    }
)

# A declared function, in an otherwise out-of-scope file, this sweep scans on its own.
PHASE_TWENTY_EIGHT_SCANNED_FUNCTIONS: Final[dict[str, frozenset[str]]] = {
    "tests/test_demo1a_profile_records.py": frozenset(
        {"test_every_profiled_control_has_an_applic_rules_request_row"}
    ),
}

# WR-01 (28-REVIEW.md): a function Phase 28 edited in an older file (commit a4fca61c79), scanned
# the same way. `test_no_write_every_phase_twenty_eight_python_change_is_scanned` derives the
# edited surface from history, so a further unlisted edit goes red.
PHASE_TWENTY_EIGHT_ADDITIONAL_SCANNED_FUNCTIONS: Final[dict[str, frozenset[str]]] = {
    "tests/test_demo1a_profile_ancestry.py": frozenset(
        {
            (
                "test_the_declared_phase_twenty_two_and_twenty_three_paths_"
                "cover_the_new_demo1a_paths_at_head"
            )
        }
    ),
}


def _declared_functions() -> dict[str, frozenset[str]]:
    """Every declared function, from both declaration tables, keyed by file."""
    merged: dict[str, frozenset[str]] = {}
    tables = (
        PHASE_TWENTY_EIGHT_SCANNED_FUNCTIONS,
        PHASE_TWENTY_EIGHT_ADDITIONAL_SCANNED_FUNCTIONS,
        PHASE_TWENTY_EIGHT_R2_SCANNED_FUNCTIONS,
        PHASE_TWENTY_EIGHT_R3_SCANNED_FUNCTIONS,
    )
    for table in tables:
        for rel_path, functions in table.items():
            merged[rel_path] = merged.get(rel_path, frozenset()) | functions
    return merged


# The glob shapes every future Phase 28 test file must match, so it is caught by
# `test_no_write_every_phase_twenty_eight_test_file_is_scanned` even if never added here by name.
PHASE_TWENTY_EIGHT_TEST_GLOBS: Final[tuple[str, ...]] = (
    "test_demo1a_w1_*.py",
    "test_demo1a_phase28_*.py",
)

FORBIDDEN_IMPORT_ROOTS: Final[frozenset[str]] = frozenset(
    {"os", "subprocess", "shutil", "importlib", "tempfile"}
)

FORBIDDEN_CALL_NAMES: Final[frozenset[str]] = frozenset(
    {
        "open",
        "write_text",
        "write_bytes",
        "mkdir",
        "touch",
        "unlink",
        "rmdir",
        "rename",
        "symlink_to",
        "hardlink_to",
        "chmod",
        "system",
        "popen",
        "__import__",
        "import_module",
        "eval",
        "exec",
    }
)

SUBPROCESS_RUN_NAMES: Final[frozenset[str]] = frozenset(
    {"run", "Popen", "call", "check_call", "check_output"}
)


def write_capable_sites(tree: ast.AST) -> list[str]:
    """Every write-capable import or call site in `tree`, as `"<line>: <shape>"`.

    An import is reported when its first dotted component is in `FORBIDDEN_IMPORT_ROOTS`. A call
    is reported when its name (`func.id` for a bare name, `func.attr` for an attribute) is in
    `FORBIDDEN_CALL_NAMES`; when it is an attribute call named `replace` with exactly one
    positional argument and no keywords (`Path.replace`; `str.replace` always takes two
    positional arguments); or when its attribute is in `SUBPROCESS_RUN_NAMES` and its receiver is
    a `Name` or `Attribute` ending in `subprocess`. `re.compile` and builtin `compile` are never
    flagged: neither name is in `FORBIDDEN_CALL_NAMES`.
    """
    sites: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_IMPORT_ROOTS:
                    sites.append(f"{node.lineno}: import {root}")
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root in FORBIDDEN_IMPORT_ROOTS:
                sites.append(f"{node.lineno}: from {root} import ...")
        elif isinstance(node, ast.Call):
            func = node.func
            name = getattr(func, "id", None) or getattr(func, "attr", None)
            if name in FORBIDDEN_CALL_NAMES:
                sites.append(f"{node.lineno}: {name}")
            elif (
                isinstance(func, ast.Attribute)
                and func.attr == "replace"
                and len(node.args) == 1
                and not node.keywords
            ):
                sites.append(f"{node.lineno}: replace")
            elif isinstance(func, ast.Attribute) and func.attr in SUBPROCESS_RUN_NAMES:
                receiver = func.value
                receiver_name = None
                if isinstance(receiver, ast.Name):
                    receiver_name = receiver.id
                elif isinstance(receiver, ast.Attribute):
                    receiver_name = receiver.attr
                if receiver_name == "subprocess":
                    sites.append(f"{node.lineno}: subprocess.{func.attr}")
    return sites


# ---------------------------------------------------------------------------------------------
# CR-01 (28-REVIEW.md): the sweep also follows what a scanned file imports and hands to a helper.
# `write_capable_sites` above sees only a write spelled directly. The additions below close the
# indirect routes: further direct shapes (`indirect_write_sites`), and a pinned allowlist of every
# name a scanned file may take from `hayes_verify` or from another test module
# (`imported_surface_problems`). Both are applied by `scan_source` and `scan_declared_surface`.
# The original sets above stay exactly as 28-03 pinned them; the additions are separate constants.
# ---------------------------------------------------------------------------------------------

EXTRA_FORBIDDEN_IMPORT_ROOTS: Final[frozenset[str]] = frozenset(
    {"io", "sys", "builtins", "ctypes", "multiprocessing", "pty", "codecs", "fileinput", "runpy"}
)

EXTRA_FORBIDDEN_CALL_NAMES: Final[frozenset[str]] = frozenset(
    {
        "FileIO",
        "fdopen",
        "makedirs",
        "removedirs",
        "rmtree",
        "copyfile",
        "copytree",
        "truncate",
        "symlink",
        "mkfifo",
    }
)

# A `replace` called on one of these class names is `Path.replace(p, target)`, never `str.replace`.
PATH_CLASS_NAMES: Final[frozenset[str]] = frozenset(
    {"Path", "PurePath", "PosixPath", "WindowsPath"}
)

# A write-capable helper's repository argument may never be derived from either of these.
ROOT_NAMES: Final[frozenset[str]] = frozenset({"EMS_ROOT", "REPO_ROOT"})

# Every `hayes_verify` module a scanned file may import, and the only attributes (functions or
# constants) it may use from each. Measured from the declared surface on 2026-09-27 (28-REVIEW-FIX
# CR-01). Each is a read-only resolver, reader or constant; `demo1a_run_entrypoint` is admitted for
# its `EXIT_OK` constant only, so `entrypoint.main(...)` or `run_assessment` goes red. Adding a name
# is a reviewed change to this table, never a silent one.
ALLOWED_HAYES_ATTRIBUTES: Final[dict[str, frozenset[str]]] = {
    "hayes_verify.demo1a_applicability_resolution": frozenset(
        {
            "APPLICABILITY_UNRESOLVED",
            "CLASSIFICATION_KNOWN_TRUE",
            "CONFIRMED_EMS_PIN",
            "EMS_APPLICABILITY_AUTHORITY_PATH",
            "EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED",
            "EMS_NOT_APPLICABLE_RULE_ABSENT",
            "RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND",
            "RECOGNISED_NOT_APPLICABLE_RULE_KIND",
            "TARGET_CLASSIFICATION_UNKNOWN",
            "_document_refusal",
            "_entry_refusal",
            "_read_admitted_authority",
            "applicability_refusal",
            "resolve_control_applicability",
        }
    ),
    "hayes_verify.demo1a_checkpoint_ancestry": frozenset(
        {
            "AncestryPreconditionError",
            "PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS",
            "demo1a_artifact_paths_at",
            "is_demo1a_artifact_path",
        }
    ),
    "hayes_verify.demo1a_profile_ancestry": frozenset(
        {
            "PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS",
            "PHASE_TWENTY_THREE_DEMO1A_PATHS",
            "PHASE_TWENTY_THROUGH_TWENTY_THREE_DEMO1A_PATHS",
            "PHASE_TWENTY_TWO_DEMO1A_PATHS",
        }
    ),
    "hayes_verify.demo1a_contracts": frozenset({"document_sha256"}),
    "hayes_verify.demo1a_control_evaluators": frozenset(
        {"NO_CONTROL_RESOLVED", "RESOLVED_OUTCOME_TOKENS", "run_status_of"}
    ),
    "hayes_verify.demo1a_git_reader": frozenset(
        {
            "diff_tree_blobs",
            "is_ancestor",
            "read_blob_bytes",
            "read_commit",
            "resolve_head_commit",
            "walk_blobs",
        }
    ),
    "hayes_verify.demo1a_profile_approval_gate": frozenset(
        {"APPROVED_PROFILE_PATH", "load_approved_profile", "outcome_when_authority_absent"}
    ),
    "hayes_verify.demo1a_profile_conditions": frozenset(
        {"ems_authority_request_rows", "load_json_strictly"}
    ),
    "hayes_verify.demo1a_profile_consumption_gate": frozenset(
        {"NOT_YET_RULED_SENTINEL", "ruling_record_problems"}
    ),
    "hayes_verify.demo1a_run_entrypoint": frozenset({"EXIT_OK"}),
}

# The sanctioned throwaway-git helpers: the only write-capable names a scanned file may import.
# All three route every git call through `_throwaway_git`
# (`test_no_write_the_write_capable_helpers_route_every_git_call_through_throwaway_git`), which
# refuses this repository's root and the EMS root
# (`test_no_write_every_write_capable_helper_refuses_this_repository_and_the_ems_root`). At each
# call site the helper must be handed the test's own `tmp_path` and a repository argument not
# derived from `ROOT_NAMES` (`imported_surface_problems`).
WRITE_CAPABLE_TEST_HELPERS: Final[dict[str, frozenset[str]]] = {
    "test_demo1a_readonly_proof": frozenset({"_throwaway_git"}),
    "test_demo1a_profile_consumption_gate": frozenset(
        {"_init_throwaway", "_commit_files_in_throwaway"}
    ),
}

# Every other name a scanned file may import from another test module. Each is proven write-free
# by the same sweep over its own source and same-module helpers
# (`test_no_write_every_allowlisted_pure_test_helper_is_write_free`).
PURE_TEST_HELPER_IMPORTS: Final[dict[str, frozenset[str]]] = {
    "test_demo1a_certification_gate_record": frozenset(
        {
            "_item_sections",
            "_option_lines",
            "_question_item_sections",
            "_record_asked_question",
            "_record_offered_options_line",
            "_ruling_body_problems",
            "_synthetic_ruling_body",
            "ruled_notes",
            "ruled_selection",
        }
    ),
    "test_demo1a_phase28_governance": frozenset({"exit_code_paragraph_problems"}),
    "test_demo1a_w1_diagnosis": frozenset({"_return_names"}),
}

# A test module imported whole: the only attributes a scanned file may read from it. Never called
# through the module alias.
TEST_MODULE_ATTRIBUTE_READS: Final[dict[str, frozenset[str]]] = {
    "test_demo1a_readonly_proof": frozenset({"subprocess"}),
}

# The tests that deliberately hand a write-capable helper this repository's root or the EMS root,
# to prove it refuses. Exempt from the root-argument rule only when the function replaces
# `readonly_proof.subprocess.run` with `monkeypatch.setattr` and the call sits inside a
# `with pytest.raises(AssertionError...)` block.
REFUSAL_PROBE_FUNCTIONS: Final[frozenset[str]] = frozenset(
    {
        "test_no_write_the_throwaway_helper_refuses_the_ems_root",
        "test_no_write_every_write_capable_helper_refuses_this_repository_and_the_ems_root",
    }
)

# R2-CR-01 (28-REVIEW-2.md): the pure runtime refusal Phase 28 added to
# `test_demo1a_readonly_proof`. `_throwaway_git` and `_init_throwaway` call it before any git verb
# or `mkdir`, so a throwaway target inside, equal to or containing either root is refused whatever
# `tmp_path` reached the helper. It is declared (scanned with its closure) and may be imported by
# name; the pinned tables above stay exactly as round 1 left them.
PHASE_TWENTY_EIGHT_R2_SCANNED_FUNCTIONS: Final[dict[str, frozenset[str]]] = {
    "tests/test_demo1a_readonly_proof.py": frozenset({"_protected_root_refusal"}),
}
R2_PURE_TEST_HELPER_IMPORTS: Final[dict[str, frozenset[str]]] = {
    "test_demo1a_readonly_proof": frozenset({"_protected_root_refusal"}),
}

# R3-CR-01 (28-REVIEW-3.md): the pure runtime refusal of redirecting git arguments and environment
# Phase 28 added to `test_demo1a_readonly_proof`, called by `_throwaway_git` after
# `_protected_root_refusal`. It is declared (scanned with its closure), and may be imported by name
# so its environment leg, which `_throwaway_git`'s rebuilt environment never reaches, has a direct
# control (`test_no_write_every_r3_pure_test_helper_is_write_free` proves it write-free).
PHASE_TWENTY_EIGHT_R3_SCANNED_FUNCTIONS: Final[dict[str, frozenset[str]]] = {
    # R3-CR-02: `_protected_roots` recomputes the protected roots from `__file__` at call time.
    "tests/test_demo1a_readonly_proof.py": frozenset(
        {"_git_argument_refusal", "_protected_roots"}
    ),
}
R3_PURE_TEST_HELPER_IMPORTS: Final[dict[str, frozenset[str]]] = {
    "test_demo1a_readonly_proof": frozenset({"_git_argument_refusal"}),
}

# R2-CR-01: the sanctioned write helpers Phase 28 edited to call `_protected_root_refusal`. Each is
# write-capable by design, so the history check cannot require it to scan clean. It requires
# instead that the helper's findings equal exactly the pinned shapes (the ones
# `test_no_write_the_write_capable_helpers_route_every_git_call_through_throwaway_git` pins), and
# that the pinned refusal call is a top-level statement of the body that precedes every write site
# and every git call (`edited_write_helper_problems`).
_HelperPins = dict[str, tuple[tuple[str, ...], str]]
PHASE_TWENTY_EIGHT_EDITED_WRITE_HELPERS: Final[dict[str, _HelperPins]] = {
    "tests/test_demo1a_readonly_proof.py": {
        "_throwaway_git": (
            ("subprocess.run", "call through subprocess"),
            "_protected_root_refusal(resolved, args)",
        ),
    },
    "tests/test_demo1a_profile_consumption_gate.py": {
        "_init_throwaway": (("mkdir",), "_protected_root_refusal(repo)"),
    },
}

# R2-CR-01: the one test that hands the sanctioned helpers a foreign `tmp_path` on purpose, to prove
# the runtime refusal does not depend on it. Exempt from the `tmp_path` and root-argument rules only
# under the same conditions as `REFUSAL_PROBE_FUNCTIONS`, made strict by `_probe_precondition`.
FOREIGN_TMP_PATH_PROBE_FUNCTIONS: Final[frozenset[str]] = frozenset(
    {"test_no_write_the_helpers_refuse_a_protected_root_under_a_foreign_tmp_path"}
)

# R2-CR-02 and R2-WR-01 (28-REVIEW-2.md): the denylists above cannot close a route they do not
# name, so a scanned file's non-governed imports are an allowlist. Each module may be imported only
# under its own name, and used only as `<module>.<attribute>` with the attribute pinned here
# (measured from the three scanned files on 2026-09-28). A module object reached some other way
# (`inspect.getmodule`, `pytest.importorskip`, `ast.sys`, `__globals__`) is therefore unreachable.
ALLOWED_STDLIB_ATTRIBUTES: Final[dict[str, frozenset[str]]] = {
    "ast": frozenset(
        {
            "AST",
            "AnnAssign",
            "Assert",
            "Assign",
            "AsyncFor",
            "AsyncFunctionDef",
            "Attribute",
            "AugAssign",
            "Call",
            "ClassDef",
            "Constant",
            "Delete",
            "Expr",
            "For",
            "FunctionDef",
            "If",
            "Import",
            "ImportFrom",
            "Lambda",
            "Load",
            "Module",
            "Name",
            "NamedExpr",
            "Return",
            "Starred",
            "Subscript",
            "With",
            "arguments",
            "comprehension",
            "dump",
            "iter_child_nodes",
            "parse",
            "unparse",
            "walk",
            "withitem",
        }
    ),
    "copy": frozenset({"deepcopy"}),
    "functools": frozenset({"lru_cache"}),
    "hashlib": frozenset({"sha256"}),
    "inspect": frozenset({"getsource", "getsourcefile"}),
    "json": frozenset({"dumps", "loads"}),
    "pytest": frozenset({"MonkeyPatch", "fail", "mark", "raises"}),
    "re": frozenset({"MULTILINE", "Pattern", "compile", "findall", "match", "search", "split"}),
    "textwrap": frozenset({"dedent"}),
}
ALLOWED_FROM_IMPORTS: Final[frozenset[tuple[str, str]]] = frozenset(
    {("__future__", "annotations"), ("pathlib", "Path"), ("typing", "Final")}
)
# The only dunder attribute and dunder names a scanned file may read.
ALLOWED_DUNDER_ATTRIBUTES: Final[frozenset[str]] = frozenset({"__name__"})
ALLOWED_DUNDER_NAMES: Final[frozenset[str]] = frozenset({"__file__", "__name__"})
# Calls that hand back a namespace or a module, or run a shell, whatever their receiver.
REFLECTIVE_CALL_NAMES: Final[frozenset[str]] = frozenset(
    {"globals", "locals", "vars", "importorskip", "breakpoint"}
)
SHELL_EXECUTOR_NAMES: Final[frozenset[str]] = frozenset(
    {"getoutput", "getstatusoutput", "startfile"}
)
# Frame and generator attributes that expose a namespace.
FRAME_ATTRIBUTE_NAMES: Final[frozenset[str]] = frozenset(
    {
        "f_globals",
        "f_locals",
        "f_builtins",
        "f_back",
        "gi_frame",
        "cr_frame",
        "ag_frame",
        "tb_frame",
    }
)

_ALL_FORBIDDEN_IMPORT_ROOTS: Final[frozenset[str]] = (
    FORBIDDEN_IMPORT_ROOTS | EXTRA_FORBIDDEN_IMPORT_ROOTS
)
_GETATTR_FORBIDDEN_NAMES: Final[frozenset[str]] = (
    FORBIDDEN_CALL_NAMES | EXTRA_FORBIDDEN_CALL_NAMES | SUBPROCESS_RUN_NAMES | {"replace"}
)


def _root_name(expression: ast.AST) -> str | None:
    """The `Name` an attribute, subscript or call chain starts from, or `None`."""
    node = expression
    while True:
        if isinstance(node, ast.Name):
            return node.id
        if isinstance(node, (ast.Attribute, ast.Subscript)):
            node = node.value
        elif isinstance(node, ast.Call):
            node = node.func
        else:
            return None


def _indirect_call_sites(node: ast.Call) -> list[str]:
    """The CR-01 call shapes `write_capable_sites` does not report, for one call."""
    func = node.func
    line = node.lineno
    sites: list[str] = []
    if isinstance(func, (ast.Call, ast.Subscript, ast.Lambda)):
        sites.append(f"{line}: dynamic callee")
    name = getattr(func, "id", None) or getattr(func, "attr", None)
    if name in EXTRA_FORBIDDEN_CALL_NAMES:
        sites.append(f"{line}: {name}")
    if isinstance(func, ast.Attribute) and func.attr == "replace":
        if node.keywords:
            sites.append(f"{line}: replace with a keyword")
        if isinstance(func.value, ast.Name) and func.value.id in PATH_CLASS_NAMES:
            sites.append(f"{line}: {func.value.id}.replace")
    root = _root_name(func)
    if root in _ALL_FORBIDDEN_IMPORT_ROOTS:
        sites.append(f"{line}: call through {root}")
    if isinstance(func, ast.Name) and func.id == "getattr":
        attribute = node.args[1] if len(node.args) >= 2 else None
        if not (isinstance(attribute, ast.Constant) and isinstance(attribute.value, str)):
            sites.append(f"{line}: getattr with a computed name")
        elif attribute.value in _GETATTR_FORBIDDEN_NAMES:
            sites.append(f"{line}: getattr {attribute.value}")
    return sites


def indirect_write_sites(tree: ast.AST) -> list[str]:
    """CR-01: the write-capable shapes `write_capable_sites` does not see, as `"<line>: <shape>"`.

    An import is reported when its first dotted component is in `EXTRA_FORBIDDEN_IMPORT_ROOTS`. A
    call is reported when its callee is itself a call, subscript or lambda (`getattr(p, "x")(...)`,
    `helpers["x"](...)`); when its name is in `EXTRA_FORBIDDEN_CALL_NAMES`; when it is `replace`
    with any keyword, or `replace` called on a `PATH_CLASS_NAMES` class (`Path.replace(p, x)`);
    when its callee chain starts from a forbidden import root (`io.FileIO(...)`,
    `sys.modules["subprocess"].run(...)`); or when it is `getattr` with a computed name or with a
    forbidden name.
    """
    sites: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in EXTRA_FORBIDDEN_IMPORT_ROOTS:
                    sites.append(f"{node.lineno}: import {root}")
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root in EXTRA_FORBIDDEN_IMPORT_ROOTS:
                sites.append(f"{node.lineno}: from {root} import ...")
        elif isinstance(node, ast.Call):
            sites.extend(_indirect_call_sites(node))
    return sites


def _is_governed_module(module: str) -> bool:
    """True for `hayes_verify` and for another test module: the imports the allowlists govern."""
    root = module.split(".")[0]
    return root == "hayes_verify" or root.startswith("test_") or root in {"tests", "conftest"}


def _import_bindings(
    module_tree: ast.AST,
) -> tuple[dict[str, str], dict[str, tuple[str, str]], list[str]]:
    """`(module aliases, name aliases, shape problems)` for every governed import in
    `module_tree`. A module alias maps to the full module name; a name alias maps to
    `(module, name)`."""
    module_aliases: dict[str, str] = {}
    name_aliases: dict[str, tuple[str, str]] = {}
    problems: list[str] = []
    for node in ast.walk(module_tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if not _is_governed_module(alias.name):
                    continue
                if alias.asname is None and "." in alias.name:
                    problems.append(f"{node.lineno}: dotted import {alias.name} without an alias")
                    continue
                module_aliases[alias.asname or alias.name] = alias.name
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                problems.append(f"{node.lineno}: relative import")
                continue
            module = node.module or ""
            if not _is_governed_module(module):
                continue
            for alias in node.names:
                bound = alias.asname or alias.name
                if alias.name == "*":
                    problems.append(f"{node.lineno}: star import from {module}")
                elif module == "hayes_verify":
                    module_aliases[bound] = f"hayes_verify.{alias.name}"
                else:
                    name_aliases[bound] = (module, alias.name)
    return module_aliases, name_aliases, problems


def _allowed_module_attributes(module: str) -> frozenset[str]:
    return ALLOWED_HAYES_ATTRIBUTES.get(module, frozenset()) | TEST_MODULE_ATTRIBUTE_READS.get(
        module, frozenset()
    )


def _allowed_imported_names(module: str) -> frozenset[str]:
    return (
        ALLOWED_HAYES_ATTRIBUTES.get(module, frozenset())
        | PURE_TEST_HELPER_IMPORTS.get(module, frozenset())
        | R2_PURE_TEST_HELPER_IMPORTS.get(module, frozenset())
        | R3_PURE_TEST_HELPER_IMPORTS.get(module, frozenset())
        | WRITE_CAPABLE_TEST_HELPERS.get(module, frozenset())
    )


def _is_write_capable_helper(binding: tuple[str, str]) -> bool:
    module, name = binding
    return name in WRITE_CAPABLE_TEST_HELPERS.get(module, frozenset())


def _test_module_tree(module: str) -> ast.Module:
    """A fresh parse of `tests/<module>.py`, read as text, never imported."""
    return ast.parse((REPO_ROOT / "tests" / f"{module}.py").read_text(encoding="utf-8"))


def _top_level_def(tree: ast.Module, name: str) -> ast.FunctionDef:
    """The one top-level `def name` in `tree`. Raises `RuntimeError` unless exactly one."""
    matches = [
        node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == name
    ]
    if len(matches) != 1:
        raise RuntimeError(f"expected exactly one top-level def {name!r}, found {len(matches)}")
    return matches[0]


def _positional_parameters(function: ast.FunctionDef) -> tuple[str, ...]:
    return tuple(arg.arg for arg in (*function.args.posonlyargs, *function.args.args))


@functools.lru_cache(maxsize=1)
def _write_helper_positional_parameters() -> dict[str, tuple[str, ...]]:
    """Each sanctioned helper's positional parameter names, read from its own source by AST."""
    return {
        name: _positional_parameters(_top_level_def(_test_module_tree(module), name))
        for module, names in WRITE_CAPABLE_TEST_HELPERS.items()
        for name in names
    }


_MISSING: Final[object] = object()
_UNKNOWN: Final[object] = object()


def _bound_argument(call: ast.Call, positional: tuple[str, ...], parameter: str) -> object:
    """The expression `call` binds to `parameter`, `_MISSING`, or `_UNKNOWN` (a `*`/`**` splat)."""
    for keyword in call.keywords:
        if keyword.arg is None:
            return _UNKNOWN
        if keyword.arg == parameter:
            return keyword.value
    if parameter in positional:
        index = positional.index(parameter)
        if any(isinstance(arg, ast.Starred) for arg in call.args[: index + 1]):
            return _UNKNOWN
        if index < len(call.args):
            return call.args[index]
    return _MISSING


def _references(expression: ast.AST, names: frozenset[str] | set[str]) -> bool:
    return any(isinstance(node, ast.Name) and node.id in names for node in ast.walk(expression))


# R2-WR-02 (28-REVIEW-2.md): attributes that climb or re-derive a root from any path.
ROOT_LIKE_ATTRIBUTES: Final[frozenset[str]] = frozenset({"parent", "parents", "cwd", "home"})


def _root_like(expression: ast.AST, names: frozenset[str] | set[str]) -> bool:
    """R2-WR-02: True when `expression` names one of `names` or `__file__`, climbs with a
    `ROOT_LIKE_ATTRIBUTES` attribute, or carries a string constant that is absolute or has an
    `ems` or `..` path segment. Over-approximates by design."""
    for node in ast.walk(expression):
        if isinstance(node, ast.Name) and (node.id in names or node.id == "__file__"):
            return True
        if isinstance(node, ast.Attribute) and node.attr in ROOT_LIKE_ATTRIBUTES:
            return True
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            parts = re.split(r"[\\/]+", node.value)
            if (
                ".." in parts
                or any(part.lower() == "ems" for part in parts)
                or node.value.startswith(("/", "\\"))
                or re.match(r"^[A-Za-z]:", node.value)
            ):
                return True
    return False


def _root_derived_names(scope_node: ast.AST, seed: frozenset[str] = frozenset()) -> set[str]:
    """Every name `scope_node` binds, directly or transitively, from an expression naming
    `ROOT_NAMES` -- assignment, augmented or annotated assignment, walrus, `for`, comprehension
    and `with ... as` targets. Over-approximates by design.

    R2-WR-02: `seed` (the module-level derivations) counts as root-derived, and any `_root_like`
    expression derives, so `EMS = EMS_ROOT` at module level and `Path(__file__).parents[1]` are
    both followed. The result includes `seed`."""
    pairs: list[tuple[list[ast.AST], ast.AST]] = []
    for node in ast.walk(scope_node):
        if isinstance(node, ast.Assign):
            pairs.append((list(node.targets), node.value))
        elif (
            isinstance(node, (ast.AnnAssign, ast.AugAssign)) and node.value is not None
        ) or isinstance(node, ast.NamedExpr):
            pairs.append(([node.target], node.value))
        elif isinstance(node, (ast.For, ast.AsyncFor, ast.comprehension)):
            pairs.append(([node.target], node.iter))
        elif isinstance(node, ast.withitem) and node.optional_vars is not None:
            pairs.append(([node.optional_vars], node.context_expr))
    derived: set[str] = set(seed)
    changed = True
    while changed:
        changed = False
        for targets, value in pairs:
            if not _root_like(value, ROOT_NAMES | derived):
                continue
            for target in targets:
                for name in ast.walk(target):
                    if isinstance(name, ast.Name) and name.id not in derived:
                        derived.add(name.id)
                        changed = True
    return derived


def _is_monkeypatched_refusal_probe(function: ast.AST | None) -> bool:
    if not isinstance(function, ast.FunctionDef) or function.name not in REFUSAL_PROBE_FUNCTIONS:
        return False
    for node in ast.walk(function):
        if (
            isinstance(node, ast.Call)
            and ast.unparse(node.func) == "monkeypatch.setattr"
            and len(node.args) >= 2
            and ast.unparse(node.args[0]) == "readonly_proof.subprocess"
            and isinstance(node.args[1], ast.Constant)
            and node.args[1].value == "run"
        ):
            return True
    return False


def _inside_raises_assertion_error(node: ast.AST, parents: dict[ast.AST, ast.AST]) -> bool:
    current = parents.get(node)
    while current is not None:
        if isinstance(current, ast.With):
            for item in current.items:
                context = item.context_expr
                if (
                    isinstance(context, ast.Call)
                    and ast.unparse(context.func) == "pytest.raises"
                    and context.args
                    and ast.unparse(context.args[0]) == "AssertionError"
                ):
                    return True
        if isinstance(current, ast.FunctionDef):
            return False
        current = parents.get(current)
    return False


def _tmp_path_default_problems(function: ast.FunctionDef) -> list[str]:
    arguments = function.args
    positional = [*arguments.posonlyargs, *arguments.args]
    defaulted = positional[len(positional) - len(arguments.defaults) :]
    defaulted += [
        arg
        for arg, default in zip(arguments.kwonlyargs, arguments.kw_defaults, strict=True)
        if default is not None
    ]
    return [
        f"{function.lineno}: {function.name} gives tmp_path a default"
        for arg in defaulted
        if arg.arg == "tmp_path"
    ]


def _write_helper_call_problems(
    node: ast.Call,
    helper: str,
    positional: tuple[str, ...],
    *,
    derived: set[str],
    exempt: bool,
) -> list[str]:
    line = node.lineno
    problems: list[str] = []
    if "repo" in positional:
        repo = _bound_argument(node, positional, "repo")
        if repo is _UNKNOWN or repo is _MISSING:
            problems.append(f"{line}: {helper} repository argument cannot be read")
        elif _root_like(repo, ROOT_NAMES | derived) and not exempt:
            problems.append(f"{line}: {helper} handed a repository derived from a root")
    if helper == "_init_throwaway":
        name = _bound_argument(node, positional, "name")
        if not (
            isinstance(name, ast.Constant)
            and isinstance(name.value, str)
            and name.value not in {"", ".", ".."}
            and not any(separator in name.value for separator in ("/", "\\"))
        ):
            problems.append(f"{line}: _init_throwaway name is not a plain directory name")
    return problems


def imported_surface_problems(
    module_tree: ast.Module, scope: list[ast.AST], *, check_imports: bool
) -> list[str]:
    """CR-01: every use, inside `scope`, of a name `module_tree` imports from `hayes_verify` or
    from another test module that the allowlists do not admit, as `"<line>: <problem>"`.

    - A module alias may be used only as `alias.<attribute>` with the attribute allowlisted for
      that module (or as `hasattr(alias, ...)`); a test module alias is never called through.
    - An imported name must be allowlisted for its module; a sanctioned write-capable helper may
      be referenced only as the callee of a direct call.
    - Every call to a sanctioned write-capable helper, or to a same-module function taking
      `tmp_path`, binds `tmp_path` to the bare name `tmp_path`, which is never rebound and never
      defaulted. A helper's repository argument is never derived from `ROOT_NAMES` except in a
      monkeypatched `REFUSAL_PROBE_FUNCTIONS` test inside `pytest.raises(AssertionError)`.
      `_init_throwaway`'s directory name is a plain constant with no separator.

    With `check_imports`, every governed import statement in `module_tree` is itself checked.
    """
    module_aliases, name_aliases, problems = _import_bindings(module_tree)
    if not check_imports:
        problems = []
    else:
        for module in sorted(set(module_aliases.values())):
            if module not in ALLOWED_HAYES_ATTRIBUTES and module not in TEST_MODULE_ATTRIBUTE_READS:
                problems.append(f"import of unlisted module {module}")
        for module, name in sorted(set(name_aliases.values())):
            if name not in _allowed_imported_names(module):
                problems.append(f"import of unlisted name {module}.{name}")

    helper_positional = _write_helper_positional_parameters()
    local_defs = {
        node.name: node
        for node in getattr(module_tree, "body", [])
        if isinstance(node, ast.FunctionDef)
    }
    parents: dict[ast.AST, ast.AST] = {}
    enclosing: dict[ast.AST, ast.AST] = {}
    for root in scope:
        for parent in ast.walk(root):
            for child in ast.iter_child_nodes(parent):
                parents[child] = parent
        for function in ast.walk(root):
            if isinstance(function, ast.FunctionDef):
                for inner in ast.walk(function):
                    enclosing[inner] = function
    derived_by_scope: dict[ast.AST | None, set[str]] = {}
    # R2-WR-02: module-level derivations (`EMS = EMS_ROOT`) seed every function's derivations.
    definitions = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
    module_statements = [
        node for node in getattr(module_tree, "body", []) if not isinstance(node, definitions)
    ]
    module_seed = frozenset(
        _root_derived_names(ast.Module(body=module_statements, type_ignores=[]))
    )

    for root in scope:
        for node in ast.walk(root):
            if isinstance(node, ast.FunctionDef):
                problems.extend(_tmp_path_default_problems(node))
            elif isinstance(node, ast.Name):
                problems.extend(
                    _name_use_problems(node, parents, module_aliases, name_aliases)
                )
            elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                callee = node.func.id
                function = enclosing.get(node)
                if function not in derived_by_scope:
                    derived_by_scope[function] = _root_derived_names(
                        function or root, seed=module_seed
                    )
                binding = name_aliases.get(callee)
                if binding is not None and _is_write_capable_helper(binding):
                    helper = binding[1]
                    positional = helper_positional[helper]
                    inside_raises = _inside_raises_assertion_error(node, parents)
                    foreign_probe = inside_raises and _probe_precondition(
                        function, node, FOREIGN_TMP_PATH_PROBE_FUNCTIONS
                    )
                    exempt = foreign_probe or (
                        _is_monkeypatched_refusal_probe(function)
                        and inside_raises
                        and _probe_precondition(function, node, REFUSAL_PROBE_FUNCTIONS)
                    )
                    problems.extend(
                        _write_helper_call_problems(
                            node,
                            helper,
                            positional,
                            derived=derived_by_scope[function],
                            exempt=exempt,
                        )
                    )
                    if foreign_probe:
                        # R3-CR-02: in the foreign probe `_init_throwaway`'s `mkdir` is guarded by
                        # the runtime refusal alone, so its arguments are pinned to the one pair
                        # whose `mkdir` would also fail on the existing EMS root.
                        if helper == "_init_throwaway" and not (
                            len(node.args) == 2
                            and not node.keywords
                            and ast.unparse(node.args[0]) == "EMS_ROOT.parent"
                            and isinstance(node.args[1], ast.Constant)
                            and node.args[1].value == "ems"
                        ):
                            problems.append(
                                f"{node.lineno}: _init_throwaway in the foreign probe is not "
                                "handed exactly (EMS_ROOT.parent, 'ems')"
                            )
                        continue
                elif callee in local_defs and "tmp_path" in {
                    arg.arg
                    for arg in (
                        *local_defs[callee].args.posonlyargs,
                        *local_defs[callee].args.args,
                        *local_defs[callee].args.kwonlyargs,
                    )
                }:
                    positional = _positional_parameters(local_defs[callee])
                else:
                    continue
                bound = _bound_argument(node, positional, "tmp_path")
                if not (isinstance(bound, ast.Name) and bound.id == "tmp_path"):
                    problems.append(f"{node.lineno}: {callee} is not handed the test's tmp_path")
    return problems


def _name_use_problems(
    node: ast.Name,
    parents: dict[ast.AST, ast.AST],
    module_aliases: dict[str, str],
    name_aliases: dict[str, tuple[str, str]],
) -> list[str]:
    line = node.lineno
    if not isinstance(node.ctx, ast.Load):
        return [f"{line}: tmp_path rebound"] if node.id == "tmp_path" else []
    parent = parents.get(node)
    if node.id in module_aliases:
        module = module_aliases[node.id]
        if isinstance(parent, ast.Attribute) and parent.value is node:
            if parent.attr not in _allowed_module_attributes(module):
                return [f"{line}: {module}.{parent.attr} is not allowlisted"]
            grandparent = parents.get(parent)
            if (
                not module.startswith("hayes_verify")
                and isinstance(grandparent, ast.Call)
                and grandparent.func is parent
            ):
                return [f"{line}: call through test module alias {node.id}"]
            return []
        if (
            isinstance(parent, ast.Call)
            and isinstance(parent.func, ast.Name)
            and parent.func.id == "hasattr"
            and parent.args
            and parent.args[0] is node
        ):
            return []
        return [f"{line}: module alias {node.id} used other than as alias.<attribute>"]
    if node.id in name_aliases:
        module, name = name_aliases[node.id]
        if name not in _allowed_imported_names(module):
            return [f"{line}: {module}.{name} is not allowlisted"]
        if _is_write_capable_helper((module, name)) and not (
            isinstance(parent, ast.Call) and parent.func is node
        ):
            return [f"{line}: {name} referenced other than as the callee of a direct call"]
    return []


def _probe_precondition(function: ast.AST | None, call: ast.AST, names: frozenset[str]) -> bool:
    """R2-CR-01/R2-WR-02 (28-REVIEW-2.md): True only when `function` is a test named in `names`
    whose body holds, as a direct top-level statement before the statement holding `call`, the one
    and only `monkeypatch.setattr(readonly_proof.subprocess, "run", ...)`, and which never names
    `monkeypatch` other than as `monkeypatch.setattr` (so no `undo`, `delattr`, `context` or
    alias can restore `run` before `call`)."""
    if not isinstance(function, ast.FunctionDef) or function.name not in names:
        return False
    setattrs = [
        node
        for node in ast.walk(function)
        if isinstance(node, ast.Call)
        and ast.unparse(node.func) == "monkeypatch.setattr"
        and node.args
        and ast.unparse(node.args[0]) == "readonly_proof.subprocess"
    ]
    if len(setattrs) != 1:
        return False
    # R3-CR-02 (28-REVIEW-3.md): the probe patch is the only `monkeypatch` call in the function, so
    # no second `setattr` (string-target or otherwise) can rebind what the runtime refusal reads.
    monkeypatch_calls = [
        node
        for node in ast.walk(function)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "monkeypatch"
    ]
    if len(monkeypatch_calls) != 1:
        return False
    patch = setattrs[0]
    if not (
        len(patch.args) >= 2
        and isinstance(patch.args[1], ast.Constant)
        and patch.args[1].value == "run"
    ):
        return False
    patch_index = next(
        (
            index
            for index, statement in enumerate(function.body)
            if isinstance(statement, ast.Expr) and statement.value is patch
        ),
        None,
    )
    call_index = next(
        (
            index
            for index, statement in enumerate(function.body)
            if any(node is call for node in ast.walk(statement))
        ),
        None,
    )
    if patch_index is None or call_index is None or call_index <= patch_index:
        return False
    for parent in ast.walk(function):
        for child in ast.iter_child_nodes(parent):
            if (
                isinstance(child, ast.Name)
                and child.id == "monkeypatch"
                and not (isinstance(parent, ast.Attribute) and parent.attr == "setattr")
            ):
                return False
    return True


def _has_tmp_path_parameter(function: ast.AST) -> bool:
    arguments = getattr(function, "args", None)
    if not isinstance(arguments, ast.arguments):
        return False
    names = [
        arg.arg for arg in (*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs)
    ]
    names += [arg.arg for arg in (arguments.vararg, arguments.kwarg) if arg is not None]
    return "tmp_path" in names


def _names_tmp_path(text: str) -> bool:
    return "tmp_path" in re.split(r"[^A-Za-z0-9_]+", text)


def tmp_path_routing_problems(module_tree: ast.Module, scope: list[ast.AST]) -> list[str]:
    """R2-CR-01 (28-REVIEW-2.md): every way `scope` could route a `tmp_path` other than pytest's
    own fixture into a function, as `"<line>: <problem>"`.

    - A `def`, `async def` or `lambda` with a parameter named `tmp_path` must be a top-level def
      of `module_tree`: a nested def, a method or a lambda taking `tmp_path` is reported.
    - A top-level def taking `tmp_path` may be named only as the callee of a direct call, so it
      is never handed to `functools.partial`, `map`, a decorator or a variable.
    - No def is named `tmp_path`, and no decorator names `tmp_path` in a string (a
      `parametrize("tmp_path", ...)` or `fixture(name="tmp_path")` override of the fixture).
    """
    function_types = (ast.FunctionDef, ast.AsyncFunctionDef)
    top_level = [node for node in module_tree.body if isinstance(node, function_types)]
    top_level_ids = {id(node) for node in top_level}
    takes_tmp_path = {node.name for node in top_level if _has_tmp_path_parameter(node)}
    problems: list[str] = []
    for root in scope:
        for parent in ast.walk(root):
            if (
                isinstance(parent, (*function_types, ast.Lambda))
                and _has_tmp_path_parameter(parent)
                and id(parent) not in top_level_ids
            ):
                problems.append(
                    f"{parent.lineno}: tmp_path parameter on a nested def, method or lambda"
                )
            if isinstance(parent, function_types):
                if parent.name == "tmp_path":
                    problems.append(f"{parent.lineno}: a def named tmp_path")
                for decorator in parent.decorator_list:
                    for node in ast.walk(decorator):
                        if (
                            isinstance(node, ast.Constant)
                            and isinstance(node.value, str)
                            and _names_tmp_path(node.value)
                        ):
                            problems.append(f"{node.lineno}: a decorator names tmp_path")
            for child in ast.iter_child_nodes(parent):
                if (
                    isinstance(child, ast.Name)
                    and isinstance(child.ctx, ast.Load)
                    and child.id in takes_tmp_path
                    and not (isinstance(parent, ast.Call) and parent.func is child)
                ):
                    problems.append(
                        f"{child.lineno}: {child.id} takes tmp_path and is named other than as "
                        "the callee of a direct call"
                    )
    return problems


def _is_sanctioned_subprocess_target(
    node: ast.Attribute, parent: ast.AST | None, module_aliases: dict[str, str]
) -> bool:
    """True only for `<readonly_proof alias>.subprocess` as the first argument of
    `monkeypatch.setattr` -- the one use `TEST_MODULE_ATTRIBUTE_READS` exists for (R2-CR-02)."""
    return (
        node.attr == "subprocess"
        and isinstance(node.value, ast.Name)
        and module_aliases.get(node.value.id) in TEST_MODULE_ATTRIBUTE_READS
        and isinstance(parent, ast.Call)
        and ast.unparse(parent.func) == "monkeypatch.setattr"
        and bool(parent.args)
        and parent.args[0] is node
    )


def _is_dunder(name: str) -> bool:
    return len(name) > 4 and name.startswith("__") and name.endswith("__")


def escape_route_problems(
    module_tree: ast.Module, scope: list[ast.AST], *, check_imports: bool
) -> list[str]:
    """R2-CR-02 and R2-WR-01 (28-REVIEW-2.md): every route to a module object, a namespace or a
    shell that the denylists do not name, as `"<line>: <problem>"`.

    - With `check_imports`, every import of a module that is neither `hayes_verify` nor a test
      module must be an `ALLOWED_STDLIB_ATTRIBUTES` module under its own name, and every such
      `from` import an unaliased `ALLOWED_FROM_IMPORTS` pair.
    - Inside `scope`, an allowlisted module is used only as `<module>.<pinned attribute>`.
    - No dunder attribute other than `ALLOWED_DUNDER_ATTRIBUTES`, and no dunder name other than
      `ALLOWED_DUNDER_NAMES`, is read.
    - No attribute is named after a forbidden import root (`subprocess`, `os`, `sys`, ...) or a
      frame namespace, except `<readonly_proof>.subprocess` as `monkeypatch.setattr`'s target.
    - No `REFLECTIVE_CALL_NAMES` or `SHELL_EXECUTOR_NAMES` call is made.
    """
    module_aliases, _, _ = _import_bindings(module_tree)
    stdlib_modules: set[str] = set()
    problems: list[str] = []
    for node in ast.walk(module_tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if _is_governed_module(alias.name):
                    continue
                if alias.name in ALLOWED_STDLIB_ATTRIBUTES and alias.asname is None:
                    stdlib_modules.add(alias.name)
                elif check_imports:
                    problems.append(f"{node.lineno}: import {alias.name} is not allowlisted")
        elif isinstance(node, ast.ImportFrom) and check_imports:
            module = node.module or ""
            if node.level or _is_governed_module(module):
                continue
            for alias in node.names:
                if (module, alias.name) not in ALLOWED_FROM_IMPORTS or alias.asname is not None:
                    problems.append(
                        f"{node.lineno}: from {module} import {alias.name} is not allowlisted"
                    )
    parents: dict[ast.AST, ast.AST] = {}
    for root in scope:
        for parent in ast.walk(root):
            for child in ast.iter_child_nodes(parent):
                parents[child] = parent
    escape_attributes = _ALL_FORBIDDEN_IMPORT_ROOTS | FRAME_ATTRIBUTE_NAMES
    for root in scope:
        for node in ast.walk(root):
            line = getattr(node, "lineno", 0)
            parent = parents.get(node)
            if isinstance(node, ast.Name):
                if node.id in stdlib_modules:
                    if not (isinstance(parent, ast.Attribute) and parent.value is node):
                        problems.append(f"{line}: module {node.id} used other than as an attribute")
                    elif parent.attr not in ALLOWED_STDLIB_ATTRIBUTES[node.id]:
                        problems.append(f"{line}: {node.id}.{parent.attr} is not allowlisted")
                if _is_dunder(node.id) and node.id not in ALLOWED_DUNDER_NAMES:
                    problems.append(f"{line}: dunder name {node.id}")
            elif isinstance(node, ast.Attribute):
                if _is_dunder(node.attr) and node.attr not in ALLOWED_DUNDER_ATTRIBUTES:
                    problems.append(f"{line}: dunder attribute {node.attr}")
                if node.attr in escape_attributes and not _is_sanctioned_subprocess_target(
                    node, parent, module_aliases
                ):
                    problems.append(f"{line}: attribute {node.attr} reaches a module or namespace")
            elif isinstance(node, ast.Call):
                name = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
                if name in REFLECTIVE_CALL_NAMES or name in SHELL_EXECUTOR_NAMES:
                    problems.append(f"{line}: {name} call")
    return problems


# R3-CR-02 (28-REVIEW-3.md): names the runtime refusal rests on. `monkeypatch_problems` reports
# every patch call but the pinned probe, and names any of these a reported target carries, so
# neither `monkeypatch.setattr("test_demo1a_readonly_proof._PROTECTED_EMS_ROOT", ...)` nor an
# object-form patch of a refusal can switch the runtime layer off from a scanned file.
PROTECTED_REFUSAL_NAMES: Final[tuple[str, ...]] = (
    "_PROTECTED_",
    "_PYTEST_BASETEMP",
    "REPO_ROOT",
    "_protected_root_refusal",
    "_protected_roots",
    "_git_argument_refusal",
    "_allowlisted_git_env",
    "_throwaway_git",
    "_init_throwaway",
    "_commit_files_in_throwaway",
    "test_demo1a_readonly_proof",
    "test_demo1a_profile_consumption_gate",
)
# The one patch a scanned file may make: `monkeypatch.setattr(<readonly_proof alias>.subprocess,
# "run", <name>)`, measured on 2026-09-28 as the only `monkeypatch` call in the scanned surface
# (4 uses, all in this file).
MONKEYPATCH_PROBE_MODULE: Final[str] = "test_demo1a_readonly_proof"


def _is_monkeypatch_probe(call: ast.Call, module_aliases: dict[str, str]) -> bool:
    """True only for exactly `monkeypatch.setattr(<alias>.subprocess, "run", <name>)` where
    `<alias>` is bound to `MONKEYPATCH_PROBE_MODULE` (R3-CR-02)."""
    func = call.func
    target = call.args[0] if call.args else None
    return (
        isinstance(func, ast.Attribute)
        and func.attr == "setattr"
        and isinstance(func.value, ast.Name)
        and func.value.id == "monkeypatch"
        and len(call.args) == 3
        and not call.keywords
        and isinstance(target, ast.Attribute)
        and target.attr == "subprocess"
        and isinstance(target.value, ast.Name)
        and module_aliases.get(target.value.id) == MONKEYPATCH_PROBE_MODULE
        and isinstance(call.args[1], ast.Constant)
        and call.args[1].value == "run"
        and isinstance(call.args[2], ast.Name)
    )


def _patch_target_text(call: ast.Call, module_aliases: dict[str, str]) -> str:
    """The dotted target a patch call names: its string first argument, or its object first
    argument (a module alias expanded) joined to a string second argument."""
    if not call.args:
        return ""
    first = call.args[0]
    if isinstance(first, ast.Constant) and isinstance(first.value, str):
        return first.value
    head, _, rest = ast.unparse(first).partition(".")
    text = module_aliases.get(head, head) + (f".{rest}" if rest else "")
    second = call.args[1] if len(call.args) >= 2 else None
    if isinstance(second, ast.Constant) and isinstance(second.value, str):
        text += f".{second.value}"
    return text


def monkeypatch_problems(module_tree: ast.Module, scope: list[ast.AST]) -> list[str]:
    """R3-CR-02 (28-REVIEW-3.md): every patch a scanned file could make, other than the pinned
    probe, as `"<line>: <problem>"`.

    - `monkeypatch` is named only as the receiver of a direct method call, and that call is
      exactly the pinned probe (`_is_monkeypatch_probe`). Any other `setattr`, `delattr`,
      `setitem`, `delitem`, `setenv`, `delenv`, `chdir`, `syspath_prepend`, `context` or `undo`,
      in object or dotted-string form, is reported, and the report names each
      `PROTECTED_REFUSAL_NAMES` entry its target carries.
    - No builtin `setattr` or `delattr` call is made.
    - `pytest.MonkeyPatch` appears only inside an annotation, so no second patcher is built.
    """
    module_aliases, _, _ = _import_bindings(module_tree)
    parents: dict[ast.AST, ast.AST] = {}
    annotations: set[int] = set()
    for root in scope:
        for parent in ast.walk(root):
            for child in ast.iter_child_nodes(parent):
                parents[child] = parent
            annotated: list[ast.AST | None] = []
            if isinstance(parent, (ast.FunctionDef, ast.AsyncFunctionDef)):
                arguments = parent.args
                annotated.append(parent.returns)
                annotated.extend(
                    arg.annotation
                    for arg in (
                        *arguments.posonlyargs,
                        *arguments.args,
                        *arguments.kwonlyargs,
                        *(arg for arg in (arguments.vararg, arguments.kwarg) if arg is not None),
                    )
                )
            elif isinstance(parent, ast.AnnAssign):
                annotated.append(parent.annotation)
            for annotation in annotated:
                if annotation is not None:
                    annotations.update(id(node) for node in ast.walk(annotation))
    problems: list[str] = []
    for root in scope:
        for node in ast.walk(root):
            line = getattr(node, "lineno", 0)
            if isinstance(node, ast.Name) and node.id == "monkeypatch":
                attribute = parents.get(node)
                call = parents.get(attribute) if attribute is not None else None
                if not (
                    isinstance(node.ctx, ast.Load)
                    and isinstance(attribute, ast.Attribute)
                    and attribute.value is node
                    and isinstance(call, ast.Call)
                    and call.func is attribute
                ):
                    problems.append(f"{line}: monkeypatch named other than as a call receiver")
                elif not _is_monkeypatch_probe(call, module_aliases):
                    target = _patch_target_text(call, module_aliases)
                    named = [name for name in PROTECTED_REFUSAL_NAMES if name in target]
                    problems.append(
                        f"{line}: monkeypatch.{attribute.attr} of {target!r} is not the pinned "
                        f"probe; it names protected {named}"
                    )
            elif (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id in {"setattr", "delattr"}
            ):
                problems.append(f"{line}: builtin {node.func.id} call")
            elif (
                isinstance(node, ast.Attribute)
                and node.attr == "MonkeyPatch"
                and id(node) not in annotations
            ):
                problems.append(f"{line}: MonkeyPatch used other than as an annotation")
    return problems


# R3-CR-03 (28-REVIEW-3.md): pytest hands a test or fixture an object for every parameter it names,
# so parameters are an import channel the import allowlist does not see (`pytestconfig.cache.set`
# writes wherever its key points; the `tmpdir` plugin's `rm_rf` deletes). Measured over the scanned
# surface on 2026-09-28: `tmp_path` (9 functions) and `monkeypatch` (4) are the only fixtures
# requested, `name` (9) and `source` (10) the only parametrize names, and no module-local fixture
# exists. Adding a name is a reviewed change to these tables.
ALLOWED_FIXTURE_PARAMETERS: Final[frozenset[str]] = frozenset({"tmp_path", "monkeypatch"})
ALLOWED_PARAMETRIZE_NAMES: Final[frozenset[str]] = frozenset({"name", "source"})
# Built-in pytest fixture objects, never named anywhere in the scanned surface.
FORBIDDEN_FIXTURE_NAMES: Final[frozenset[str]] = frozenset(
    {
        "pytestconfig",
        "request",
        "cache",
        "tmpdir",
        "tmpdir_factory",
        "tmp_path_factory",
        "capsys",
        "capsysbinary",
        "capfd",
        "capfdbinary",
        "caplog",
        "recwarn",
        "record_property",
        "record_xml_attribute",
        "record_testsuite_property",
        "doctest_namespace",
        "pytester",
        "testdir",
    }
)
# Attributes that reach pytest's config, cache, plugin manager or fixture machinery.
FIXTURE_REACH_ATTRIBUTES: Final[frozenset[str]] = frozenset(
    {"cache", "config", "pluginmanager", "getfixturevalue", "rm_rf"}
)


def _parametrize_names(function: ast.FunctionDef | ast.AsyncFunctionDef) -> set[str] | None:
    """The argument names `function`'s own `pytest.mark.parametrize` decorators declare, or `None`
    when one is spelled other than as a string or a tuple/list of strings."""
    names: set[str] = set()
    for decorator in function.decorator_list:
        if not (
            isinstance(decorator, ast.Call)
            and ast.unparse(decorator.func) == "pytest.mark.parametrize"
        ):
            continue
        first = decorator.args[0] if decorator.args else None
        elements = getattr(first, "elts", None)
        if isinstance(first, ast.Constant) and isinstance(first.value, str):
            names.update(part.strip() for part in first.value.split(","))
        elif isinstance(elements, list) and all(
            isinstance(element, ast.Constant) and isinstance(element.value, str)
            for element in elements
        ):
            names.update(element.value for element in elements)
        else:
            return None
    return names


def fixture_parameter_problems(module_tree: ast.Module, scope: list[ast.AST]) -> list[str]:
    """R3-CR-03 (28-REVIEW-3.md): every fixture object `scope` could receive or reach, as
    `"<line>: <problem>"`.

    - A test (`def test*`) or fixture (a decorator naming `fixture`) takes no `*`/`**`
      parameter, and each parameter is in `ALLOWED_FIXTURE_PARAMETERS` or is declared by the
      function's own `pytest.mark.parametrize` and in `ALLOWED_PARAMETRIZE_NAMES`.
    - No `FORBIDDEN_FIXTURE_NAMES` name is named anywhere, as a parameter or otherwise, so no
      attribute of `pytestconfig` or `request` is ever read.
    - No `FIXTURE_REACH_ATTRIBUTES` attribute is read.
    """
    problems: list[str] = []
    for root in scope:
        for node in ast.walk(root):
            line = getattr(node, "lineno", 0)
            if isinstance(node, ast.Name) and node.id in FORBIDDEN_FIXTURE_NAMES:
                problems.append(f"{line}: fixture object {node.id} is named")
            elif isinstance(node, ast.Attribute) and node.attr in FIXTURE_REACH_ATTRIBUTES:
                problems.append(f"{line}: attribute {node.attr} reaches pytest's machinery")
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            arguments = node.args
            splats = [arg for arg in (arguments.vararg, arguments.kwarg) if arg is not None]
            parameters = [*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs, *splats]
            problems.extend(
                f"{line}: {node.name} names fixture object {arg.arg}"
                for arg in parameters
                if arg.arg in FORBIDDEN_FIXTURE_NAMES
            )
            is_fixture = any("fixture" in ast.unparse(item) for item in node.decorator_list)
            if not (node.name.startswith("test") or is_fixture):
                continue
            if splats:
                problems.append(f"{line}: {node.name} takes a * or ** parameter")
            declared = _parametrize_names(node)
            if declared is None:
                problems.append(f"{line}: {node.name} parametrize names cannot be read")
                declared = set()
            for arg in [*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs]:
                if arg.arg in ALLOWED_FIXTURE_PARAMETERS or (
                    arg.arg in declared and arg.arg in ALLOWED_PARAMETRIZE_NAMES
                ):
                    continue
                problems.append(
                    f"{line}: {node.name} requests {arg.arg!r}, not a pinned fixture or "
                    "parametrize name"
                )
    return problems


def reference_write_sites(tree: ast.AST) -> list[str]:
    """R2-WR-01 (28-REVIEW-2.md): the write shapes the call-only sweeps miss, as
    `"<line>: <shape>"`.

    - An attribute named in the forbidden call sets (or `replace`), or a bare name in
      `FORBIDDEN_CALL_NAMES`/`EXTRA_FORBIDDEN_CALL_NAMES`/`SHELL_EXECUTOR_NAMES`, referenced other
      than as the callee of a call: a bound-method alias (`w = p.write_text`) or a callable handed
      on (`map(Path.write_text, ...)`, `opener = open`).
    - `replace` called with fewer than two positional arguments, a `*` splat or any keyword:
      `str.replace` always takes two or three plain positional arguments.
    - Any attribute of a `type(...)` call (`type(p).replace(p, x)`), and any attribute of a
      `PATH_CLASS_NAMES` class (`Path.replace`, `Path.cwd`).
    """
    parents: dict[ast.AST, ast.AST] = {}
    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            parents[child] = parent
    attribute_names = (
        FORBIDDEN_CALL_NAMES
        | EXTRA_FORBIDDEN_CALL_NAMES
        | SUBPROCESS_RUN_NAMES
        | SHELL_EXECUTOR_NAMES
        | {"replace"}
    )
    bare_names = FORBIDDEN_CALL_NAMES | EXTRA_FORBIDDEN_CALL_NAMES | SHELL_EXECUTOR_NAMES
    sites: list[str] = []
    for node in ast.walk(tree):
        parent = parents.get(node)
        is_callee = isinstance(parent, ast.Call) and parent.func is node
        if isinstance(node, ast.Attribute):
            if node.attr in attribute_names and not is_callee:
                sites.append(f"{node.lineno}: reference to {node.attr}")
            value = node.value
            if (
                isinstance(value, ast.Call)
                and isinstance(value.func, ast.Name)
                and value.func.id == "type"
            ):
                sites.append(f"{node.lineno}: attribute of type()")
            if isinstance(value, ast.Name) and value.id in PATH_CLASS_NAMES:
                sites.append(f"{node.lineno}: attribute of {value.id}")
        elif (
            isinstance(node, ast.Name)
            and isinstance(node.ctx, ast.Load)
            and node.id in bare_names
            and not is_callee
        ):
            sites.append(f"{node.lineno}: reference to {node.id}")
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "replace"
            and (
                len(node.args) < 2
                or node.keywords
                or any(isinstance(arg, ast.Starred) for arg in node.args)
            )
        ):
            sites.append(f"{node.lineno}: replace with other than plain positional arguments")
    return sites


def _same_module_closure(module_tree: ast.Module, start: ast.FunctionDef) -> list[ast.AST]:
    """`start` and every top-level `def` of `module_tree` it names, transitively.

    R2-WR-03 (28-REVIEW-2.md): also every module-level assignment binding a name the closure
    loads, and whatever that assignment's value names in turn, so a module-level
    `WRITER = open` (or a rebinding of a helper) that a declared function calls is scanned."""
    local_defs = {node.name: node for node in module_tree.body if isinstance(node, ast.FunctionDef)}
    assignments: dict[str, list[ast.AST]] = {}
    for node in module_tree.body:
        if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                for name in ast.walk(target):
                    if isinstance(name, ast.Name):
                        assignments.setdefault(name.id, []).append(node)
    closure: list[ast.AST] = [start]
    seen = {start.name}
    seen_nodes = {id(start)}
    queue: list[ast.AST] = [start]
    while queue:
        item = queue.pop()
        for node in ast.walk(item):
            if not (
                isinstance(node, ast.Name)
                and isinstance(node.ctx, ast.Load)
                and node.id not in seen
                and (node.id in local_defs or node.id in assignments)
            ):
                continue
            seen.add(node.id)
            reached = [local_defs[node.id]] if node.id in local_defs else []
            for target in reached + assignments.get(node.id, []):
                if id(target) not in seen_nodes:
                    seen_nodes.add(id(target))
                    closure.append(target)
                    queue.append(target)
    return closure


def scan_module_scope(module_tree: ast.Module, scope: list[ast.AST], *, check_imports: bool):
    """Every finding of the three sweeps over `scope`, a part of `module_tree`."""
    sites: list[str] = []
    for node in scope:
        sites.extend(write_capable_sites(node))
        sites.extend(indirect_write_sites(node))
        sites.extend(reference_write_sites(node))
    sites.extend(imported_surface_problems(module_tree, scope, check_imports=check_imports))
    sites.extend(tmp_path_routing_problems(module_tree, scope))
    sites.extend(escape_route_problems(module_tree, scope, check_imports=check_imports))
    sites.extend(monkeypatch_problems(module_tree, scope))
    sites.extend(fixture_parameter_problems(module_tree, scope))
    return sites


def scan_source(text: str) -> list[str]:
    """`write_capable_sites`, `indirect_write_sites` and `imported_surface_problems` over the
    whole of `text`, parsed fresh."""
    tree = ast.parse(text)
    return scan_module_scope(tree, [tree], check_imports=True)


def scan_declared_surface() -> dict[str, list[str]]:
    """The three sweeps over every declared Phase 28 file and function, keyed by the file (or
    `"<file>::<function>"`) with any findings. A declared function is scanned together with every
    same-module helper it names. Raises `RuntimeError` unless a declared function resolves to
    exactly one top-level `def`."""
    findings: dict[str, list[str]] = {}
    for rel_path in sorted(PHASE_TWENTY_EIGHT_SCANNED_FILES):
        path = REPO_ROOT / rel_path
        sites = scan_source(path.read_text(encoding="utf-8"))
        if sites:
            findings[rel_path] = sites
    for rel_path, functions in _declared_functions().items():
        path = REPO_ROOT / rel_path
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for function_name in sorted(functions):
            matches = [
                node
                for node in tree.body
                if isinstance(node, ast.FunctionDef) and node.name == function_name
            ]
            if len(matches) != 1:
                raise RuntimeError(
                    f"expected exactly one top-level def {function_name!r} in {rel_path}, "
                    f"found {len(matches)}"
                )
            closure = _same_module_closure(tree, matches[0])
            sites = scan_module_scope(tree, closure, check_imports=False)
            if sites:
                findings[f"{rel_path}::{function_name}"] = sites
    return findings


_FORBIDDEN_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("open", 'open(EMS_ROOT / "x", "w")'),
    ("write_text", '(EMS_ROOT / "x").write_text("y")'),
    ("write_bytes", '(EMS_ROOT / "x").write_bytes(b"y")'),
    ("mkdir", '(EMS_ROOT / "d").mkdir()'),
    ("unlink", '(EMS_ROOT / "x").unlink()'),
    ("rename", 'p.rename(EMS_ROOT / "y")'),
    ("replace", 'p.replace(EMS_ROOT / "y")'),
    ("import_subprocess", "import subprocess"),
    ("from_subprocess_import_run", "from subprocess import run"),
    ("import_os", "import os"),
    ("import_shutil", "import shutil"),
    ("dunder_import", '__import__("subprocess")'),
    ("subprocess_run_attr", 'x.subprocess.run(["git", "commit"])'),
)

_CLEAN_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("str_replace", 'text.replace("a", "b")'),
    ("read_bytes", '(EMS_ROOT / "x").read_bytes()'),
    ("deepcopy", "copy.deepcopy(document)"),
    (
        "applicability_refusal",
        "r.applicability_refusal(entry, document=mutated, target_classification=None)",
    ),
)


def test_no_write_no_phase_twenty_eight_file_makes_a_write_capable_call() -> None:
    assert scan_declared_surface() == {}
    for rel_path in PHASE_TWENTY_EIGHT_SCANNED_FILES:
        assert (REPO_ROOT / rel_path).is_file(), rel_path
    for rel_path, functions in PHASE_TWENTY_EIGHT_SCANNED_FUNCTIONS.items():
        tree = ast.parse((REPO_ROOT / rel_path).read_text(encoding="utf-8"))
        names = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
        assert functions <= names, (rel_path, sorted(functions - names))


@pytest.mark.parametrize(("name", "source"), _FORBIDDEN_SOURCES)
def test_no_write_scan_fires_on_each_forbidden_shape(name: str, source: str) -> None:
    assert scan_source(source), name


@pytest.mark.parametrize(("name", "source"), _CLEAN_SOURCES)
def test_no_write_scan_passes_the_in_memory_leg_mechanism(name: str, source: str) -> None:
    assert scan_source(source) == [], name


def test_no_write_every_phase_twenty_eight_test_file_is_scanned() -> None:
    tests_dir = REPO_ROOT / "tests"
    found: set[str] = set()
    for pattern in PHASE_TWENTY_EIGHT_TEST_GLOBS:
        for path in tests_dir.glob(pattern):
            found.add(path.relative_to(REPO_ROOT).as_posix())
    unscanned = sorted(found - PHASE_TWENTY_EIGHT_SCANNED_FILES)
    assert found <= PHASE_TWENTY_EIGHT_SCANNED_FILES, unscanned
    assert len(found) >= 2


# WR-01: a Phase 28 commit is one whose subject carries the `(28)` or `(28-NN)` scope.
PHASE_TWENTY_EIGHT_COMMIT_SUBJECT_RE: Final[re.Pattern[str]] = re.compile(
    r"^[a-z]+\(28(?:-\d{2})?\): "
)

# R2-WR-03 (28-REVIEW-2.md): Phase 28 membership is decided by the commit range, never by a subject
# matching `PHASE_TWENTY_EIGHT_COMMIT_SUBJECT_RE`. Every commit after
# `PHASE_TWENTY_EIGHT_BASE_COMMIT` and through `PHASE_TWENTY_EIGHT_CLOSE_COMMIT` is a Phase 28
# commit -- `chore: tidy`, `Fix(28): ...`, `fix(28-review): ...` and an unconventional first line
# included -- unless its SHA is in the pinned exclusion list (empty) or its subject is a
# conventional subject scoped to a later phase (`<type>(NN)` or `<type>(NN-MM)` with NN > 28). So
# an unrecognised subject is checked, never skipped. R4-IN-02 (28-REVIEW-4.md): the window's upper
# bound is `PHASE_TWENTY_EIGHT_CLOSE_COMMIT`, not a dynamically-resolved HEAD, so the first commit
# a later phase makes cannot turn a Phase 28 history check red.
PHASE_TWENTY_EIGHT_EXCLUDED_COMMITS: Final[frozenset[str]] = frozenset()
_SCOPED_SUBJECT_RE: Final[re.Pattern[str]] = re.compile(r"^[a-z]+\((\d+)(?:-\d{2})?\): ")


def is_phase_twenty_eight_commit(
    commit: str,
    subject: str,
    *,
    excluded: frozenset[str] = PHASE_TWENTY_EIGHT_EXCLUDED_COMMITS,
) -> bool:
    """R2-WR-03, pure: a commit after the phase base is Phase 28's unless it is `excluded` or its
    subject is conventionally scoped to a later phase. Fail-closed on anything else."""
    if commit in excluded:
        return False
    match = _SCOPED_SUBJECT_RE.match(subject)
    return not (match is not None and int(match.group(1)) > 28)


def is_phase_twenty_eight_commit_by_sha(
    commit: str, *, excluded: frozenset[str] = PHASE_TWENTY_EIGHT_EXCLUDED_COMMITS
) -> bool:
    """R3-WR-01 (28-REVIEW-3.md), pure: every commit after the phase base is Phase 28's unless its
    SHA is in the pinned, currently empty `PHASE_TWENTY_EIGHT_EXCLUDED_COMMITS`. No subject is
    read, so no subject -- `docs(29)`, `chore(99)`, `fix(280)` -- can take a commit out of the
    window. The WR-01 history check and the WR-11 register check use this membership;
    `is_phase_twenty_eight_commit`'s later-phase subject clause is no longer what either relies
    on."""
    return commit not in excluded


def commits_after(
    *, repository_root: Path, since_commit: str, head_commit: str
) -> tuple[tuple[str, dict], ...]:
    """Every commit reachable from `head_commit` that is neither `since_commit` nor one of its
    ancestors, as `(sha, read_commit record)` ordered by SHA. Side branches merged in are
    included. Raises `AncestryPreconditionError` unless `since_commit` is an ancestor of
    `head_commit`. Reads git only through `demo1a_git_reader`."""
    if not reader.is_ancestor(since_commit, head_commit, repository_root=repository_root):
        raise checkpoint_ancestry.AncestryPreconditionError(
            f"{since_commit!r} is not an ancestor of {head_commit!r}"
        )
    records: dict[str, dict] = {}
    visited: set[str] = set()
    stack: list[str] = [head_commit]
    while stack:
        commit = stack.pop()
        if commit in visited:
            continue
        visited.add(commit)
        if commit == since_commit or reader.is_ancestor(
            commit, since_commit, repository_root=repository_root
        ):
            continue
        record = reader.read_commit(commit, repository_root=repository_root)
        records[commit] = record
        stack.extend(record["parents"])
    return tuple((commit, records[commit]) for commit in sorted(records))


def first_parent_changes(commit: str, record: dict, *, repository_root: Path) -> dict:
    """`diff_tree_blobs` against the first parent; for a root commit, every blob as ADDED."""
    parents = record["parents"]
    if parents:
        return reader.diff_tree_blobs(parents[0], commit, repository_root=repository_root)
    return {
        path: {"status": "ADDED", "base_blob": None, "target_blob": blob}
        for path, (_mode, blob) in reader.walk_blobs(
            commit, repository_root=repository_root
        ).items()
    }


def _blob_text(blob: str | None) -> str | None:
    if blob is None:
        return None
    return reader.read_blob_bytes(blob, repository_root=REPO_ROOT).decode("utf-8")


def edited_write_helper_problems(
    function: ast.FunctionDef, shapes: tuple[str, ...], refusal: str
) -> list[str]:
    """R2-CR-01, pure: a Phase 28-edited sanctioned write helper is scanned, and its findings must
    be exactly `shapes`; the call whose source is `refusal` must be a direct top-level statement of
    the body, and must precede every write site and every `_throwaway_git` call."""
    name = function.name
    problems: list[str] = []
    found = tuple(_shapes(function))
    if found != shapes:
        problems.append(f"{name}: write shapes {found} are not the pinned {shapes}")
    references = reference_write_sites(function)
    if references:
        problems.append(f"{name}: write references {references}")
    refusal_lines = [
        statement.lineno
        for statement in function.body
        if isinstance(statement, ast.Expr) and ast.unparse(statement.value) == refusal
    ]
    if len(refusal_lines) != 1:
        problems.append(f"{name}: no single top-level {refusal} statement")
        return problems
    write_lines = [
        int(site.split(":", 1)[0])
        for site in write_capable_sites(function) + indirect_write_sites(function)
    ]
    git_lines = [
        node.lineno
        for node in ast.walk(function)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "_throwaway_git"
    ]
    if any(line <= refusal_lines[0] for line in write_lines + git_lines):
        problems.append(f"{name}: a write or git call precedes {refusal}")
    return problems


def unscanned_python_changes(
    rel_path: str,
    old_text: str | None,
    new_text: str,
    *,
    declared_functions: frozenset[str],
    edited_write_helpers: _HelperPins | None = None,
) -> list[str]:
    """WR-01, pure: what a change from `old_text` to `new_text` of a `.py` file outside
    `PHASE_TWENTY_EIGHT_SCANNED_FILES` adds that the sweep does not scan. Any `src/` change is
    reported. A new or changed top-level `def`/`class` is reported unless it is a `def` named in
    `declared_functions`; a new or changed top-level statement of any other kind is reported when
    `write_capable_sites` or `indirect_write_sites` finds anything in it.

    R2-CR-01: a changed `def` named in `edited_write_helpers` is instead reported with each
    `edited_write_helper_problems` finding, so it passes only with exactly its pinned write shapes
    behind its pinned refusal."""
    helpers = edited_write_helpers or {}
    if rel_path.startswith("src/"):
        return [f"{rel_path}: a src/ change is never scanned"]
    definitions = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
    old_body = ast.parse(old_text).body if old_text is not None else []
    old_definitions = {
        node.name: ast.dump(node) for node in old_body if isinstance(node, definitions)
    }
    old_statements = {ast.dump(node) for node in old_body if not isinstance(node, definitions)}
    new_tree = ast.parse(new_text)
    problems: list[str] = []
    for node in new_tree.body:
        if isinstance(node, definitions):
            if old_definitions.get(node.name) == ast.dump(node):
                continue
            if isinstance(node, ast.FunctionDef) and node.name in declared_functions:
                continue
            if isinstance(node, ast.FunctionDef) and node.name in helpers:
                shapes, refusal = helpers[node.name]
                problems.extend(
                    f"{rel_path}::{problem}"
                    for problem in edited_write_helper_problems(node, shapes, refusal)
                )
                continue
            problems.append(f"{rel_path}::{node.name}: changed but never scanned")
        elif ast.dump(node) not in old_statements:
            sites = write_capable_sites(node) + indirect_write_sites(node)
            sites += changed_statement_problems(new_tree, node)
            if sites:
                problems.append(f"{rel_path}:{node.lineno}: changed statement {sites}")
    return problems


def changed_statement_problems(module_tree: ast.Module, statement: ast.AST) -> list[str]:
    """R2-WR-03 (28-REVIEW-2.md), pure: what a new or changed module-level `statement` of an older
    file adds beyond a spelled write. It is run through `reference_write_sites`,
    `imported_surface_problems` and `escape_route_problems` with the whole module's bindings, so
    rebinding a sanctioned helper or reading an unlisted name is reported; and a changed import is
    held to the allowlists a fully scanned file's imports are held to, so a new
    `from test_x import writer` (or a new non-allowlisted module) is reported even when no
    declared function names it yet."""
    problems = reference_write_sites(statement)
    problems += imported_surface_problems(module_tree, [statement], check_imports=False)
    problems += escape_route_problems(module_tree, [statement], check_imports=False)
    if isinstance(statement, (ast.Import, ast.ImportFrom)):
        alone = ast.Module(body=[statement], type_ignores=[])
        problems += imported_surface_problems(alone, [], check_imports=True)
        problems += escape_route_problems(alone, [], check_imports=True)
    return problems


def test_no_write_every_phase_twenty_eight_python_change_is_scanned() -> None:
    """WR-01: every `.py` path under `tests/` or `src/` that a Phase 28 commit (by commit range,
    R2-WR-03; by SHA exclusion only, `is_phase_twenty_eight_commit_by_sha`, R3-WR-01) changed
    since `PHASE_TWENTY_EIGHT_BASE_COMMIT` is scanned in full, or each changed top-level `def` in
    it is a declared function. Derived from history, not from file-name globs.

    R4-IN-02: the walk's upper bound is the pinned `PHASE_TWENTY_EIGHT_CLOSE_COMMIT`, not a
    dynamically-resolved HEAD, so a later phase's first `.py` change cannot enter this window."""
    declared = _declared_functions()
    problems: list[str] = []
    seen: set[str] = set()
    for commit, record in commits_after(
        repository_root=REPO_ROOT,
        since_commit=PHASE_TWENTY_EIGHT_BASE_COMMIT,
        head_commit=PHASE_TWENTY_EIGHT_CLOSE_COMMIT,
    ):
        if not is_phase_twenty_eight_commit_by_sha(commit):
            continue
        for path, entry in first_parent_changes(commit, record, repository_root=REPO_ROOT).items():
            if not (path.endswith(".py") and path.startswith(("tests/", "src/"))):
                continue
            seen.add(path)
            if path in PHASE_TWENTY_EIGHT_SCANNED_FILES or entry["target_blob"] is None:
                continue
            problems.extend(
                unscanned_python_changes(
                    path,
                    _blob_text(entry["base_blob"]),
                    _blob_text(entry["target_blob"]) or "",
                    declared_functions=declared.get(path, frozenset()),
                    edited_write_helpers=PHASE_TWENTY_EIGHT_EDITED_WRITE_HELPERS.get(path, {}),
                )
            )
    assert problems == [], problems
    assert {
        "tests/test_demo1a_profile_ancestry.py",
        "tests/test_demo1a_profile_records.py",
    } <= seen, sorted(seen)
    for rel_path, functions in declared.items():
        tree = ast.parse((REPO_ROOT / rel_path).read_text(encoding="utf-8"))
        names = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
        assert functions <= names, (rel_path, sorted(functions - names))


def test_no_write_the_history_derived_surface_fires_on_an_undeclared_edit() -> None:
    """WR-01 negative control, in memory: an undeclared new or changed `def`, a write-shaped new
    statement and any `src/` change are each reported; a declared `def` is not."""
    old = "def kept():\n    return 1\n\n\ndef edited():\n    return 1\n"
    new = (
        "def kept():\n    return 1\n\n\ndef edited():\n    return 2\n\n\n"
        "def added():\n    return 3\n\n\nHANDLE = open('x', 'w')\n"
    )
    problems = unscanned_python_changes("tests/x.py", old, new, declared_functions=frozenset())
    assert [problem.split(":")[0] for problem in problems] == ["tests/x.py"] * 3, problems
    assert any("::edited" in problem for problem in problems), problems
    assert any("::added" in problem for problem in problems), problems
    assert any("changed statement" in problem for problem in problems), problems
    declared = unscanned_python_changes(
        "tests/x.py", old, new, declared_functions=frozenset({"edited", "added"})
    )
    assert len(declared) == 1 and "changed statement" in declared[0], declared
    assert unscanned_python_changes("src/x.py", None, "", declared_functions=frozenset())
    for subject in ("fix(28): a", "test(28-05): b"):
        assert PHASE_TWENTY_EIGHT_COMMIT_SUBJECT_RE.match(subject), subject
    for subject in ("docs(29): a", "fix(280): b", "fix(2): c"):
        assert not PHASE_TWENTY_EIGHT_COMMIT_SUBJECT_RE.match(subject), subject


def test_no_write_a_changed_module_level_import_or_rebinding_is_reported() -> None:
    """R2-WR-03 negative control, in memory: in an older file, a new module-level import of an
    unlisted test helper or module, and a rebinding of a sanctioned helper, are each reported even
    though no declared function names them; a new plain constant is not."""
    old = "from test_demo1a_readonly_proof import _throwaway_git\n"
    for label, added in (
        ("unlisted_helper", "from test_demo1a_readonly_proof import _build_throwaway_history\n"),
        ("unlisted_module", "import zipfile\n"),
        ("helper_rebinding", "alias = _throwaway_git\n"),
        ("open_rebinding", "WRITER = open\n"),
    ):
        problems = unscanned_python_changes(
            "tests/x.py", old, old + added, declared_functions=frozenset()
        )
        assert len(problems) == 1 and "changed statement" in problems[0], (label, problems)
    assert (
        unscanned_python_changes(
            "tests/x.py", old, old + "LIMIT = 3\n", declared_functions=frozenset()
        )
        == []
    )


def test_no_write_the_closure_follows_module_level_assignments() -> None:
    """R2-WR-03 negative control: a declared function that calls a module-level alias of a writer
    is reported through the closure; the round 1 closure followed `def`s only."""
    tree = ast.parse('WRITER = open\n\n\ndef declared():\n    return WRITER("x", "w")\n')
    declared = _top_level_def(tree, "declared")
    assert scan_module_scope(tree, [declared], check_imports=False) == []
    closure = _same_module_closure(tree, declared)
    assert len(closure) == 2
    assert scan_module_scope(tree, closure, check_imports=False)


def test_no_write_the_throwaway_helper_refuses_the_ems_root(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def _fail_if_called(*args: object, **kwargs: object) -> None:
        pytest.fail("subprocess.run must not be invoked for the EMS root")

    monkeypatch.setattr(readonly_proof.subprocess, "run", _fail_if_called)
    with pytest.raises(AssertionError, match="outside the test's tmp_path"):
        _throwaway_git(EMS_ROOT, "rev-parse", "HEAD", tmp_path=tmp_path)


# CR-01 negative controls: each source below must make the sweep fire. Imports are spelled out
# where the shape depends on them, exactly as a scanned file would have to spell them.
_COMMIT_HELPER_IMPORT: Final[str] = (
    "from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway\n"
)
_INIT_HELPER_IMPORT: Final[str] = (
    "from test_demo1a_profile_consumption_gate import _init_throwaway\n"
)
_READONLY_IMPORTS: Final[str] = (
    "import test_demo1a_readonly_proof as readonly_proof\n"
    "from test_demo1a_readonly_proof import _throwaway_git\n"
)

_FORBIDDEN_INDIRECT_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("replace_keyword", 'p.replace(target=EMS_ROOT / "y")'),
    ("path_class_replace", 'Path.replace(p, EMS_ROOT / "y")'),
    ("io_fileio", 'io.FileIO(EMS_ROOT / "x", "w")'),
    ("getattr_write_text", 'getattr(p, "write_text")("y")'),
    ("getattr_computed_name", "getattr(p, name)"),
    ("sys_modules_subprocess", 'sys.modules["subprocess"].run(["git", "commit"])'),
    ("subscript_callee", 'helpers["x"](EMS_ROOT)'),
    (
        "entrypoint_main",
        (
            "from hayes_verify import demo1a_run_entrypoint as entrypoint\n"
            'entrypoint.main(["--run-root", str(EMS_ROOT / "x")])'
        ),
    ),
    (
        "unlisted_hayes_name",
        "from hayes_verify.demo1a_run_entrypoint import run_assessment",
    ),
    ("unlisted_hayes_module", "from hayes_verify import demo1a_evidence_writer as writer"),
    ("unlisted_test_helper", "from test_demo1a_readonly_proof import _build_throwaway_history"),
    (
        "test_module_alias_call",
        _READONLY_IMPORTS
        + 'readonly_proof._throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)',
    ),
    ("test_module_alias_bare", _READONLY_IMPORTS + "alias = readonly_proof"),
    (
        "commit_helper_at_ems_root",
        _COMMIT_HELPER_IMPORT
        + "def f(tmp_path):\n"
        + '    _commit_files_in_throwaway(EMS_ROOT, {}, tmp_path=tmp_path, message="m")\n',
    ),
    (
        "commit_helper_at_repo_root_via_a_name",
        _COMMIT_HELPER_IMPORT
        + "def f(tmp_path):\n"
        + '    repo = REPO_ROOT / "x"\n'
        + '    _commit_files_in_throwaway(repo, {}, tmp_path=tmp_path, message="m")\n',
    ),
    (
        "commit_helper_foreign_tmp_path",
        _COMMIT_HELPER_IMPORT
        + "def f(repo):\n"
        + '    _commit_files_in_throwaway(repo, {}, tmp_path=EMS_ROOT.parent, message="m")\n',
    ),
    (
        "commit_helper_missing_tmp_path",
        _COMMIT_HELPER_IMPORT
        + 'def f(repo):\n    _commit_files_in_throwaway(repo, {}, message="m")\n',
    ),
    (
        "commit_helper_splatted_arguments",
        _COMMIT_HELPER_IMPORT + "def f(tmp_path):\n    _commit_files_in_throwaway(**arguments)\n",
    ),
    ("commit_helper_aliased", _COMMIT_HELPER_IMPORT + "helper = _commit_files_in_throwaway\n"),
    (
        "init_helper_escaping_name",
        _INIT_HELPER_IMPORT + 'def f(tmp_path):\n    _init_throwaway(tmp_path, "../escape")\n',
    ),
    (
        "init_helper_foreign_tmp_path",
        _INIT_HELPER_IMPORT + 'def f():\n    _init_throwaway(EMS_ROOT.parent, "ems")\n',
    ),
    ("tmp_path_rebound", "def f(tmp_path):\n    tmp_path = EMS_ROOT\n"),
    ("tmp_path_defaulted", "def f(tmp_path=EMS_ROOT):\n    return tmp_path\n"),
    (
        "local_helper_foreign_tmp_path",
        "def g(tmp_path):\n    return tmp_path\n\n\ndef f():\n    g(EMS_ROOT)\n",
    ),
    (
        "refusal_probe_outside_raises",
        _READONLY_IMPORTS
        + "def test_no_write_the_throwaway_helper_refuses_the_ems_root(monkeypatch, tmp_path):\n"
        + '    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n'
        + '    _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n',
    ),
    (
        "refusal_probe_without_monkeypatch",
        _READONLY_IMPORTS
        + "def test_no_write_the_throwaway_helper_refuses_the_ems_root(monkeypatch, tmp_path):\n"
        + "    with pytest.raises(AssertionError):\n"
        + '        _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n',
    ),
    (
        "unlisted_probe_name",
        _READONLY_IMPORTS
        + "def test_some_other_probe(monkeypatch, tmp_path):\n"
        + '    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n'
        + "    with pytest.raises(AssertionError):\n"
        + '        _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n',
    ),
)

# CR-01 positive controls: the sanctioned uses the scanned files rely on stay clean.
_CLEAN_INDIRECT_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    (
        "helpers_in_tmp_path",
        "from test_demo1a_profile_consumption_gate import _init_throwaway\n"
        + _COMMIT_HELPER_IMPORT
        + "def f(tmp_path):\n"
        + '    repo = _init_throwaway(tmp_path, "throwaway")\n'
        + '    _commit_files_in_throwaway(repo, {}, tmp_path=tmp_path, message="m")\n',
    ),
    (
        "entrypoint_exit_ok",
        "from hayes_verify import demo1a_run_entrypoint as entrypoint\ncode = entrypoint.EXIT_OK",
    ),
    (
        "hasattr_on_a_module_alias",
        'from hayes_verify import demo1a_applicability_resolution as r\nhasattr(r, "x")',
    ),
    ("getattr_constant_read", 'getattr(func, "id", None)'),
    (
        "sanctioned_refusal_probe",
        _READONLY_IMPORTS
        + "def test_no_write_the_throwaway_helper_refuses_the_ems_root(monkeypatch, tmp_path):\n"
        + '    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n'
        + '    with pytest.raises(AssertionError, match="x"):\n'
        + '        _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n',
    ),
)


@pytest.mark.parametrize(("name", "source"), _FORBIDDEN_INDIRECT_SOURCES)
def test_no_write_scan_fires_on_each_indirect_shape(name: str, source: str) -> None:
    assert scan_source(source), name


@pytest.mark.parametrize(
    "source",
    sorted(
        [f"import {root}" for root in EXTRA_FORBIDDEN_IMPORT_ROOTS]
        + [f"from {root} import anything" for root in EXTRA_FORBIDDEN_IMPORT_ROOTS]
        + [f"{root}.anything(1)" for root in sorted(_ALL_FORBIDDEN_IMPORT_ROOTS)]
        + [f"x.{name}(1)" for name in EXTRA_FORBIDDEN_CALL_NAMES]
        + [f'getattr(x, "{name}")' for name in _GETATTR_FORBIDDEN_NAMES]
    ),
)
def test_no_write_scan_fires_on_each_extra_forbidden_name(source: str) -> None:
    assert scan_source(source), source


@pytest.mark.parametrize(("name", "source"), _CLEAN_INDIRECT_SOURCES)
def test_no_write_scan_passes_each_sanctioned_indirect_use(name: str, source: str) -> None:
    assert scan_source(source) == [], name


def test_no_write_every_write_capable_helper_refuses_this_repository_and_the_ems_root(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """CR-01: the two helpers taking a repository argument refuse both roots before any
    `subprocess.run`. `_init_throwaway` takes no repository argument: its target is always
    `tmp_path / name`, and `imported_surface_problems` refuses any other `tmp_path` or a name
    with a separator (`init_helper_*` controls above)."""

    def _fail_if_called(*args: object, **kwargs: object) -> None:
        pytest.fail("subprocess.run must not be invoked for either root")

    monkeypatch.setattr(readonly_proof.subprocess, "run", _fail_if_called)
    with pytest.raises(AssertionError, match="this repository's root"):
        _throwaway_git(REPO_ROOT, "hash-object", "-w", "--stdin", tmp_path=tmp_path, stdin="x")
    with pytest.raises(AssertionError, match="outside the test's tmp_path"):
        _throwaway_git(EMS_ROOT, "hash-object", "-w", "--stdin", tmp_path=tmp_path, stdin="x")
    with pytest.raises(AssertionError, match="this repository's root"):
        _commit_files_in_throwaway(REPO_ROOT, {"a.txt": "a\n"}, tmp_path=tmp_path, message="m")
    with pytest.raises(AssertionError, match="outside the test's tmp_path"):
        _commit_files_in_throwaway(EMS_ROOT, {"a.txt": "a\n"}, tmp_path=tmp_path, message="m")


def _shapes(function: ast.AST) -> list[str]:
    return [
        site.split(": ", 1)[1]
        for site in write_capable_sites(function) + indirect_write_sites(function)
    ]


def test_no_write_the_write_capable_helpers_route_every_git_call_through_throwaway_git() -> None:
    """CR-01: read from source by AST, never imported for inspection. `_throwaway_git` spells
    exactly one write-capable call, `subprocess.run`, after its three refusing assertions (it is
    reported by both sweeps);
    `_init_throwaway`'s only other write is `mkdir` of `Path(tmp_path) / name`;
    `_commit_files_in_throwaway` spells none; both call `_throwaway_git`, imported from
    `test_demo1a_readonly_proof`."""
    readonly_tree = _test_module_tree("test_demo1a_readonly_proof")
    throwaway = _top_level_def(readonly_tree, "_throwaway_git")
    # The one call is reported twice: by name (`write_capable_sites`) and by its import root.
    assert _shapes(throwaway) == ["subprocess.run", "call through subprocess"]
    run_line = next(
        node.lineno
        for node in ast.walk(throwaway)
        if isinstance(node, ast.Call) and ast.unparse(node.func) == "subprocess.run"
    )
    guards = [
        ast.unparse(node.test)
        for node in ast.walk(throwaway)
        if isinstance(node, ast.Assert) and node.lineno < run_line
    ]
    assert len(guards) == 3, guards
    assert any("REPO_ROOT" in guard for guard in guards), guards
    assert any("is_relative_to" in guard for guard in guards), guards
    assert any("redirecting" in guard for guard in guards), guards

    gate_tree = _test_module_tree("test_demo1a_profile_consumption_gate")
    imported = {
        (node.module, alias.name)
        for node in gate_tree.body
        if isinstance(node, ast.ImportFrom)
        for alias in node.names
    }
    assert ("test_demo1a_readonly_proof", "_throwaway_git") in imported
    init = _top_level_def(gate_tree, "_init_throwaway")
    assert _shapes(init) == ["mkdir"]
    assigns = [ast.unparse(node) for node in ast.walk(init) if isinstance(node, ast.Assign)]
    assert "repo = Path(tmp_path) / name" in assigns, assigns
    commit = _top_level_def(gate_tree, "_commit_files_in_throwaway")
    assert _shapes(commit) == []
    for function in (init, commit):
        called = {
            node.func.id
            for node in ast.walk(function)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
        }
        assert "_throwaway_git" in called, function.name


def test_no_write_every_allowlisted_pure_test_helper_is_write_free() -> None:
    """CR-01: every `PURE_TEST_HELPER_IMPORTS` name, with every same-module helper it names, is
    clean under all three sweeps."""
    checked = 0
    for module, names in PURE_TEST_HELPER_IMPORTS.items():
        tree = _test_module_tree(module)
        for name in sorted(names):
            closure = _same_module_closure(tree, _top_level_def(tree, name))
            assert scan_module_scope(tree, closure, check_imports=False) == [], (module, name)
            checked += 1
    assert checked == sum(len(names) for names in PURE_TEST_HELPER_IMPORTS.values())


def test_no_write_the_closure_follows_same_module_helpers() -> None:
    """CR-01 negative control: a declared function that is clean itself but names a same-module
    helper that writes is reported through the closure."""
    tree = ast.parse(
        'def declared():\n    return helper()\n\n\ndef helper():\n    return open("x", "w")\n'
    )
    declared = _top_level_def(tree, "declared")
    assert write_capable_sites(declared) == []
    assert scan_module_scope(tree, _same_module_closure(tree, declared), check_imports=False)


def test_no_write_the_hayes_allowlist_admits_no_writer() -> None:
    """CR-01: the entry point is admitted for its exit constant only, and no allowlisted
    `hayes_verify` name is spelled like a writer or a run driver."""
    assert ALLOWED_HAYES_ATTRIBUTES["hayes_verify.demo1a_run_entrypoint"] == frozenset({"EXIT_OK"})
    writer = re.compile(r"(?i)(write|seal|persist|save|mkdir|^main$|run_assessment)")
    for module, names in ALLOWED_HAYES_ATTRIBUTES.items():
        for name in names:
            assert not writer.search(name), (module, name)


# R2-CR-01 (28-REVIEW-2.md) negative controls: each routes a `tmp_path` other than pytest's own
# fixture into a sanctioned helper. The first five are the review's probe-2 sources, which the
# round 1 sweep returned `[]` for; the rest are further overrides of the fixture itself.
_FORBIDDEN_ROUTING_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    (
        "nested_def_commit_helper",
        _COMMIT_HELPER_IMPORT
        + "def test_x():\n"
        + "    def inner(tmp_path):\n"
        + "        _commit_files_in_throwaway(\n"
        + '            tmp_path / "ems", {"a": "b"}, tmp_path=tmp_path, message="m"\n'
        + "        )\n"
        + "    inner(EMS_ROOT.parent)\n",
    ),
    (
        "nested_def_throwaway_git",
        _READONLY_IMPORTS
        + "def test_x():\n"
        + "    def inner(tmp_path):\n"
        + '        _throwaway_git(tmp_path / "ems", "hash-object", "-w", tmp_path=tmp_path)\n'
        + "    inner(EMS_ROOT.parent)\n",
    ),
    (
        "partial_of_a_top_level_helper",
        _COMMIT_HELPER_IMPORT
        + "def helper(tmp_path):\n"
        + '    _commit_files_in_throwaway(tmp_path / "ems", {}, tmp_path=tmp_path, message="m")\n'
        + "\n\n"
        + "def test_x():\n"
        + "    bound = functools.partial(helper, EMS_ROOT.parent)\n"
        + "    bound()\n",
    ),
    (
        "map_over_a_top_level_helper",
        _COMMIT_HELPER_IMPORT
        + "def helper(tmp_path):\n"
        + '    _commit_files_in_throwaway(tmp_path / "ems", {}, tmp_path=tmp_path, message="m")\n'
        + "\n\n"
        + "def test_x():\n"
        + "    list(map(helper, [EMS_ROOT.parent]))\n",
    ),
    (
        "class_method",
        _COMMIT_HELPER_IMPORT
        + "class H:\n"
        + "    def go(self, tmp_path):\n"
        + "        _commit_files_in_throwaway(\n"
        + '            tmp_path / "ems", {}, tmp_path=tmp_path, message="m"\n'
        + "        )\n"
        + "\n\n"
        + "def test_x():\n"
        + "    H().go(EMS_ROOT.parent)\n",
    ),
    (
        "lambda_taking_tmp_path",
        _INIT_HELPER_IMPORT
        + "def test_x():\n"
        + '    make = lambda tmp_path: _init_throwaway(tmp_path, "ems")\n'
        + "    make(EMS_ROOT.parent)\n",
    ),
    (
        "parametrize_overrides_the_fixture",
        _INIT_HELPER_IMPORT
        + '@pytest.mark.parametrize("tmp_path", [EMS_ROOT.parent])\n'
        + "def test_x(tmp_path):\n"
        + '    _init_throwaway(tmp_path, "ems")\n',
    ),
    (
        "fixture_named_tmp_path",
        _INIT_HELPER_IMPORT
        + "@pytest.fixture\n"
        + "def tmp_path():\n"
        + "    return EMS_ROOT.parent\n",
    ),
    (
        "fixture_renamed_to_tmp_path",
        '@pytest.fixture(name="tmp_path")\ndef other():\n    return EMS_ROOT.parent\n',
    ),
)


@pytest.mark.parametrize(("name", "source"), _FORBIDDEN_ROUTING_SOURCES)
def test_no_write_scan_fires_on_each_tmp_path_routing_shape(name: str, source: str) -> None:
    assert tmp_path_routing_problems(ast.parse(source), [ast.parse(source)]), name
    assert scan_source(source), name


# R2-CR-02 (28-REVIEW-2.md) negative controls: the review's four probe-1 sources, which the round 1
# sweep returned `[]` for, and further routes to a module object or a namespace.
_FORBIDDEN_ESCAPE_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    (
        "readonly_proof_subprocess_getoutput",
        _READONLY_IMPORTS + 'readonly_proof.subprocess.getoutput("git commit")',
    ),
    (
        "readonly_proof_subprocess_alias",
        _READONLY_IMPORTS + 'sp = readonly_proof.subprocess\nsp.run(["git", "commit"])',
    ),
    (
        "pytest_importorskip",
        'import pytest\npytest.importorskip("subprocess").run(["git", "commit"])',
    ),
    (
        "function_globals",
        "from hayes_verify import demo1a_git_reader as reader\n"
        + 'reader.walk_blobs.__globals__["subprocess"].run(["git", "commit"])',
    ),
    ("inspect_getmodule", "import inspect\ninspect.getmodule(x).subprocess"),
    ("stdlib_module_submodule", 'import ast\nast.sys.modules["subprocess"]'),
    ("stdlib_module_passed_around", "import json\nhelper(json)"),
    ("aliased_stdlib_import", "import json as j\nj.loads('1')"),
    ("unlisted_stdlib_import", "import zipfile"),
    ("unlisted_from_import", "from typing import cast"),
    ("aliased_from_import", "from pathlib import Path as P"),
    ("non_test_helper_module", "import aa4_suite_netblock"),
    ("globals_call", 'globals()["readonly_proof"]'),
    ("vars_call", "vars(x)"),
    ("builtins_name", '__builtins__["open"]("x", "w")'),
    ("frame_globals", "(i for i in ()).gi_frame.f_globals"),
    ("getstatusoutput", 'x.getstatusoutput("git commit")'),
    (
        "readonly_proof_subprocess_second_argument",
        _READONLY_IMPORTS + 'monkeypatch.setattr(x, readonly_proof.subprocess, "run")',
    ),
)


@pytest.mark.parametrize(("name", "source"), _FORBIDDEN_ESCAPE_SOURCES)
def test_no_write_scan_fires_on_each_escape_route(name: str, source: str) -> None:
    tree = ast.parse(source)
    assert escape_route_problems(tree, [tree], check_imports=True), name
    assert scan_source(source), name


# R2-WR-01 (28-REVIEW-2.md) negative controls: the review's plain-Python writes, which the round 1
# sweep returned `[]` for, plus a bare-name alias of `open`.
_FORBIDDEN_REFERENCE_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("bound_method_alias", 'w = (EMS_ROOT / "x").write_text\nw("y")'),
    (
        "map_over_path_write_text",
        'from pathlib import Path\nlist(map(Path.write_text, [EMS_ROOT / "x"], ["y"]))',
    ),
    ("replace_with_a_splat", 'p.replace(EMS_ROOT / "y", *())'),
    ("replace_through_type", 'type(p).replace(p, EMS_ROOT / "y")'),
    ("aliased_path_replace", 'from pathlib import Path as P\nP.replace(p, EMS_ROOT / "y")'),
    ("zipfile_writer", 'import zipfile\nzipfile.ZipFile(EMS_ROOT / "x.zip", "w")'),
    ("sqlite3_connect", 'import sqlite3\nsqlite3.connect(str(EMS_ROOT / "x.db"))'),
    ("logging_file_handler", 'import logging\nlogging.FileHandler(EMS_ROOT / "x.log")'),
    ("open_alias", 'opener = open\nopener(EMS_ROOT / "x", "w")'),
    ("path_class_attribute", "from pathlib import Path\nPath.cwd()"),
)

# R2-WR-01 positive controls: `str.replace` in each form the scanned files use stays clean.
_CLEAN_REFERENCE_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("str_replace_with_a_count", 'text.replace("a", "b", 1)'),
    ("chained_str_replace", 'text.replace("a", "b").replace("c", "d")'),
    ("str_call_replace", 'str(x).replace("a", "b")'),
    ("type_identity", "type(x) is int"),
)


@pytest.mark.parametrize(("name", "source"), _FORBIDDEN_REFERENCE_SOURCES)
def test_no_write_scan_fires_on_each_plain_python_write_route(name: str, source: str) -> None:
    assert scan_source(source), name


@pytest.mark.parametrize(("name", "source"), _CLEAN_REFERENCE_SOURCES)
def test_no_write_scan_passes_each_plain_string_replace(name: str, source: str) -> None:
    assert reference_write_sites(ast.parse(source)) == [], name
    assert scan_source(source) == [], name


_PROBE_NAME: Final[str] = "test_no_write_the_throwaway_helper_refuses_the_ems_root"
_PROBE_PATCH: Final[str] = '    monkeypatch.setattr(readonly_proof.subprocess, "run", stub)\n'
_PROBE_CALL: Final[str] = (
    "    with pytest.raises(AssertionError):\n"
    + '        _throwaway_git(EMS_ROOT, "init", tmp_path=tmp_path)\n'
)

# R2-WR-02 (28-REVIEW-2.md) negative controls: root derivations the round 1 rule did not follow,
# and refusal probes whose `run` patch is not in force at the call.
_FORBIDDEN_ROOT_DERIVATION_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    (
        "module_level_root_alias",
        _COMMIT_HELPER_IMPORT
        + "EMS = EMS_ROOT\n\n\n"
        + "def f(tmp_path):\n"
        + '    _commit_files_in_throwaway(EMS, {}, tmp_path=tmp_path, message="m")\n',
    ),
    (
        "fresh_repo_root",
        _COMMIT_HELPER_IMPORT
        + "def f(tmp_path):\n"
        + "    here = Path(__file__).resolve()\n"
        + '    _commit_files_in_throwaway(here, {}, tmp_path=tmp_path, message="m")\n',
    ),
    (
        "ems_segment",
        _READONLY_IMPORTS
        + 'def f(tmp_path):\n    _throwaway_git(tmp_path / "ems", "init", tmp_path=tmp_path)\n',
    ),
    (
        "dot_dot_segment",
        _READONLY_IMPORTS
        + "def f(tmp_path):\n"
        + '    _throwaway_git(tmp_path / ".." / "x", "init", tmp_path=tmp_path)\n',
    ),
    (
        "parent_climb",
        _READONLY_IMPORTS
        + 'def f(tmp_path):\n    _throwaway_git(tmp_path.parent, "init", tmp_path=tmp_path)\n',
    ),
    (
        "probe_undone_before_the_call",
        _READONLY_IMPORTS
        + f"def {_PROBE_NAME}(monkeypatch, tmp_path):\n"
        + _PROBE_PATCH
        + "    monkeypatch.undo()\n"
        + _PROBE_CALL,
    ),
    (
        "probe_patched_after_the_call",
        _READONLY_IMPORTS
        + f"def {_PROBE_NAME}(monkeypatch, tmp_path):\n"
        + _PROBE_CALL
        + _PROBE_PATCH,
    ),
    (
        "probe_patch_under_if",
        _READONLY_IMPORTS
        + f"def {_PROBE_NAME}(monkeypatch, tmp_path):\n"
        + "    if flag:\n"
        + "    "
        + _PROBE_PATCH
        + _PROBE_CALL,
    ),
    (
        "probe_patch_restored",
        _READONLY_IMPORTS
        + f"def {_PROBE_NAME}(monkeypatch, tmp_path):\n"
        + _PROBE_PATCH
        + _PROBE_PATCH.replace("stub", "original")
        + _PROBE_CALL,
    ),
    (
        "probe_monkeypatch_aliased",
        _READONLY_IMPORTS
        + f"def {_PROBE_NAME}(monkeypatch, tmp_path):\n"
        + _PROBE_PATCH
        + "    patcher = monkeypatch\n"
        + _PROBE_CALL,
    ),
)


@pytest.mark.parametrize(("name", "source"), _FORBIDDEN_ROOT_DERIVATION_SOURCES)
def test_no_write_scan_fires_on_each_root_derivation_or_lapsed_probe(
    name: str, source: str
) -> None:
    assert scan_source(source), name


def test_no_write_the_scanned_files_import_only_allowlisted_modules() -> None:
    """R2-CR-02/R2-WR-01: each fully scanned file's non-governed imports are exactly allowlisted
    pairs and modules, and every pinned stdlib attribute is used by a scanned file or by an
    admitted pure helper's closure, so the pin is a measurement, not a wish list."""
    used: dict[str, set[str]] = {module: set() for module in ALLOWED_STDLIB_ATTRIBUTES}
    surfaces: list[tuple[ast.Module, list[ast.AST]]] = []
    for rel_path in sorted(PHASE_TWENTY_EIGHT_SCANNED_FILES):
        tree = ast.parse((REPO_ROOT / rel_path).read_text(encoding="utf-8"))
        assert escape_route_problems(tree, [tree], check_imports=True) == [], rel_path
        surfaces.append((tree, [tree]))
    for table in (PURE_TEST_HELPER_IMPORTS, R2_PURE_TEST_HELPER_IMPORTS):
        for module, names in table.items():
            tree = _test_module_tree(module)
            for name in sorted(names):
                surfaces.append((tree, _same_module_closure(tree, _top_level_def(tree, name))))
    for tree, scope in surfaces:
        imported = {
            alias.name
            for node in ast.walk(tree)
            if isinstance(node, ast.Import)
            for alias in node.names
            if alias.name in ALLOWED_STDLIB_ATTRIBUTES and alias.asname is None
        }
        for root in scope:
            for node in ast.walk(root):
                if (
                    isinstance(node, ast.Attribute)
                    and isinstance(node.value, ast.Name)
                    and node.value.id in imported
                ):
                    used[node.value.id].add(node.attr)
    for module, attributes in ALLOWED_STDLIB_ATTRIBUTES.items():
        assert attributes <= used[module], (module, sorted(attributes - used[module]))


def test_no_write_the_helpers_refuse_a_protected_root_under_a_foreign_tmp_path(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """R2-CR-01 (28-REVIEW-2.md): the review's nested `inner(EMS_ROOT.parent)` reaches each helper
    with `tmp_path = EMS_ROOT.parent` and a repository `tmp_path / "ems"`, which satisfies the
    round 1 `tmp_path` assertions. Each call below hands a helper exactly those values, and each is
    now refused before `subprocess.run` (monkeypatched to fail) and, for `_init_throwaway`, before
    `mkdir`. A target inside this repository outside its basetemp, and one containing a protected
    root, are refused the same way."""

    def _fail_if_called(*args: object, **kwargs: object) -> None:
        pytest.fail("subprocess.run must not be invoked for a protected root")

    monkeypatch.setattr(readonly_proof.subprocess, "run", _fail_if_called)
    with pytest.raises(AssertionError, match="inside the EMS root"):
        _commit_files_in_throwaway(
            EMS_ROOT.parent / "ems", {"a.txt": "a\n"}, tmp_path=EMS_ROOT.parent, message="m"
        )
    with pytest.raises(AssertionError, match="inside the EMS root"):
        _throwaway_git(
            EMS_ROOT.parent / "ems",
            "hash-object",
            "-w",
            "--stdin",
            tmp_path=EMS_ROOT.parent,
            stdin="x",
        )
    with pytest.raises(AssertionError, match="inside the EMS root"):
        _init_throwaway(EMS_ROOT.parent, "ems")
    with pytest.raises(AssertionError, match="inside this repository"):
        _throwaway_git(
            REPO_ROOT / "src", "hash-object", "-w", "--stdin", tmp_path=REPO_ROOT, stdin="x"
        )
    with pytest.raises(AssertionError, match="contains a protected root"):
        _throwaway_git(EMS_ROOT.parent, "init", tmp_path=EMS_ROOT.parent)


def test_no_write_a_throwaway_target_that_is_not_a_repository_is_refused(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R2-CR-01: pytest's basetemp lives inside this repository, so git discovery from a plain
    directory under `tmp_path` walks up into this repository's own `.git`. A command other than
    `init` at a target with no `.git` is refused before `subprocess.run`."""

    def _fail_if_called(*args: object, **kwargs: object) -> None:
        pytest.fail("subprocess.run must not be invoked outside a throwaway repository")

    monkeypatch.setattr(readonly_proof.subprocess, "run", _fail_if_called)
    with pytest.raises(AssertionError, match="not a repository root"):
        _throwaway_git(
            tmp_path / "plain", "hash-object", "-w", "--stdin", tmp_path=tmp_path, stdin="x"
        )


def test_no_write_each_edited_write_helper_refuses_before_any_write() -> None:
    """R2-CR-01: at HEAD's working tree, each Phase 28-edited write helper carries exactly its
    pinned write shapes, behind its pinned top-level refusal."""
    checked = 0
    for rel_path, helpers in PHASE_TWENTY_EIGHT_EDITED_WRITE_HELPERS.items():
        tree = ast.parse((REPO_ROOT / rel_path).read_text(encoding="utf-8"))
        for name, (shapes, refusal) in helpers.items():
            assert edited_write_helper_problems(_top_level_def(tree, name), shapes, refusal) == []
            checked += 1
    assert checked == 2


def test_no_write_the_edited_write_helper_check_fires_on_a_late_missing_or_extra_write() -> None:
    """R2-CR-01 negative control, in memory: a refusal after the write, a missing refusal, a
    refusal nested under `if`, and an extra write shape are each reported."""
    shapes, refusal = ("mkdir",), "_protected_root_refusal(repo)"
    honest = "def h(tmp_path, name):\n    repo = tmp_path / name\n    {a}\n    {b}\n"
    variants = {
        "late": honest.format(a="repo.mkdir()", b=refusal),
        "missing": honest.format(a="repo.mkdir()", b="pass"),
        "nested": honest.format(a=f"if name:\n        {refusal}", b="repo.mkdir()"),
        "extra": honest.format(a=refusal, b="repo.mkdir()\n    repo.touch()"),
    }
    good = ast.parse(honest.format(a=refusal, b="repo.mkdir()")).body[0]
    assert edited_write_helper_problems(good, shapes, refusal) == []
    for label, source in variants.items():
        function = ast.parse(source).body[0]
        assert edited_write_helper_problems(function, shapes, refusal), label
    undeclared = unscanned_python_changes(
        "tests/x.py",
        None,
        honest.format(a=refusal, b="repo.mkdir()").replace("def h", "def other"),
        declared_functions=frozenset(),
        edited_write_helpers={"h": (shapes, refusal)},
    )
    assert undeclared == ["tests/x.py::other: changed but never scanned"], undeclared


def test_no_write_every_r2_pure_test_helper_is_write_free() -> None:
    """R2-CR-01: `R2_PURE_TEST_HELPER_IMPORTS`, like `PURE_TEST_HELPER_IMPORTS`, admits only names
    clean under every sweep with their same-module closure."""
    checked = 0
    for module, names in R2_PURE_TEST_HELPER_IMPORTS.items():
        tree = _test_module_tree(module)
        for name in sorted(names):
            closure = _same_module_closure(tree, _top_level_def(tree, name))
            assert scan_module_scope(tree, closure, check_imports=False) == [], (module, name)
            checked += 1
    assert checked == 1


def test_no_write_the_throwaway_helper_refuses_each_redirecting_git_argument(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R3-CR-01 (28-REVIEW-3.md): `_throwaway_git` at a genuine throwaway repository (so the round
    1 and round 2 refusals all pass) refuses each argument shape that moves where git runs or
    writes, before `subprocess.run` (monkeypatched to fail). The first five are the review's
    probe-1 tuples; at HEAD 76e458324e every shape here reached `subprocess.run`."""
    repo = _init_throwaway(tmp_path, "r")

    def _fail_if_called(*args: object, **kwargs: object) -> None:
        pytest.fail("subprocess.run must not be invoked for a redirecting git argument")

    monkeypatch.setattr(readonly_proof.subprocess, "run", _fail_if_called)
    ems = str(EMS_ROOT)
    here = str(REPO_ROOT)
    climb = "/".join(
        [".."] * (len(repo.resolve().parts) - 1) + [*EMS_ROOT.resolve().parts[1:], "x"]
    )
    shapes = (
        ("-C", ems, "update-ref", "refs/heads/zz", "HEAD"),
        ("--git-dir=" + ems + "/.git", "update-ref", "refs/heads/zz", "HEAD"),
        ("init", "-q", ems),
        ("-C", here, "update-ref", "refs/heads/zz", "HEAD"),
        ("-c", "core.worktree=" + ems, "checkout-index", "-a", "-f"),
        ("--git-dir", ems + "/.git", "rev-parse", "HEAD"),
        ("--work-tree=" + ems, "rev-parse", "HEAD"),
        ("--work-tree", ems, "rev-parse", "HEAD"),
        ("--exec-path=" + ems, "rev-parse", "HEAD"),
        ("-c", "core.hooksPath=" + ems, "rev-parse", "HEAD"),
        ("-c", "include.path=" + ems + "/x", "rev-parse", "HEAD"),
        ("-c", "includeIf.gitdir:x.path=y", "rev-parse", "HEAD"),
        ("-c",),
        ("init", "-q", "elsewhere"),
        ("clone", "source", "destination"),
        ("archive", "-o", "out.zip", "HEAD"),
        ("diff", "--output=out.txt"),
        ("format-patch", "--output", "out", "HEAD"),
        ("bundle", "create", ems + "/x.bundle", "HEAD"),
        ("bundle", "create", here + "/src/x.bundle", "HEAD"),
        ("worktree", "add", climb),
    )
    for arguments in shapes:
        with pytest.raises(AssertionError, match="R3-CR-01"):
            _throwaway_git(repo, *arguments, tmp_path=tmp_path)


def test_no_write_the_throwaway_helper_refuses_a_git_file_target(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """R3-IN-03 (28-REVIEW-3.md): a `.git` *file* is a `gitdir:` redirect, so a target carrying
    one is refused as not a repository root. The file is made by git itself, inside the
    throwaway (`worktree add` of a linked worktree), and names the throwaway's own git directory.
    At HEAD 76e458324e, `.exists()` accepted it and the command reached `subprocess.run`."""
    repo = _init_throwaway(tmp_path, "r")
    commit = _commit_files_in_throwaway(repo, {"a.txt": "a\n"}, tmp_path=tmp_path, message="m")
    _throwaway_git(repo, "worktree", "add", "--detach", "linked", commit, tmp_path=tmp_path)
    linked = repo / "linked"
    assert (linked / ".git").is_file()

    def _fail_if_called(*args: object, **kwargs: object) -> None:
        pytest.fail("subprocess.run must not be invoked at a gitfile target")

    monkeypatch.setattr(readonly_proof.subprocess, "run", _fail_if_called)
    with pytest.raises(AssertionError, match="not a repository root"):
        _throwaway_git(linked, "rev-parse", "HEAD", tmp_path=tmp_path)


def test_no_write_the_git_argument_refusal_refuses_each_redirecting_variable(
    tmp_path: Path,
) -> None:
    """R3-CR-01: `_throwaway_git` rebuilds its child environment from an allowlist, so no ambient
    variable reaches `_git_argument_refusal` through it; the environment leg is therefore driven
    directly. Each named redirecting variable is refused; the shapes every existing caller uses
    (an allowlisted environment, `-c init.defaultBranch=main init -q`, and `hash-object` of an
    absolute scratch path under `tmp_path`) are not."""
    repo = _init_throwaway(tmp_path, "r")
    for name in (
        "GIT_DIR",
        "GIT_WORK_TREE",
        "GIT_INDEX_FILE",
        "GIT_OBJECT_DIRECTORY",
        "GIT_COMMON_DIR",
    ):
        with pytest.raises(AssertionError, match="R3-CR-01"):
            _git_argument_refusal(repo, ("rev-parse", "HEAD"), {name: str(tmp_path)})
    assert _git_argument_refusal(repo, ("rev-parse", "HEAD"), {"LC_ALL": "C"}) is None
    sanctioned = (
        ("-c", "init.defaultBranch=main", "init", "-q"),
        ("config", "user.name", "Throwaway Author"),
        ("hash-object", "-w", "--", str(tmp_path / "blob.bin")),
        ("commit-tree", "0" * 40, "-p", "1" * 40, "-m", "fetch origin main: fast-forward"),
        ("update-ref", "-m", "commit: base", "refs/heads/main", "0" * 40),
    )
    for arguments in sanctioned:
        assert _git_argument_refusal(repo, arguments, {}) is None, arguments


def test_no_write_every_r3_pure_test_helper_is_write_free() -> None:
    """R3-CR-01: `R3_PURE_TEST_HELPER_IMPORTS`, like `PURE_TEST_HELPER_IMPORTS`, admits only names
    clean under every sweep with their same-module closure."""
    checked = 0
    for module, names in R3_PURE_TEST_HELPER_IMPORTS.items():
        tree = _test_module_tree(module)
        for name in sorted(names):
            closure = _same_module_closure(tree, _top_level_def(tree, name))
            assert scan_module_scope(tree, closure, check_imports=False) == [], (module, name)
            checked += 1
    assert checked == 1


_FOREIGN_PROBE_NAME: Final[str] = (
    "test_no_write_the_helpers_refuse_a_protected_root_under_a_foreign_tmp_path"
)
_INIT_AND_READONLY_IMPORTS: Final[str] = _READONLY_IMPORTS + _INIT_HELPER_IMPORT

# R3-CR-02 (28-REVIEW-3.md) negative controls: patches that switch the runtime refusal off, or
# widen the foreign-`tmp_path` probe. The first is the review's probe-2 source; at HEAD 76e458324e
# `scan_source` returned `[]` for every one.
_FORBIDDEN_PATCH_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    (
        "foreign_probe_with_a_string_setattr",
        _INIT_AND_READONLY_IMPORTS
        + f"def {_FOREIGN_PROBE_NAME}(monkeypatch: pytest.MonkeyPatch) -> None:\n"
        + _PROBE_PATCH
        + '    monkeypatch.setattr("test_demo1a_readonly_proof._PROTECTED_EMS_ROOT", EMS_ROOT)\n'
        + "    with pytest.raises(AssertionError):\n"
        + '        _init_throwaway(EMS_ROOT, "planted")\n',
    ),
    (
        "foreign_probe_init_with_other_arguments",
        _INIT_AND_READONLY_IMPORTS
        + f"def {_FOREIGN_PROBE_NAME}(monkeypatch: pytest.MonkeyPatch) -> None:\n"
        + _PROBE_PATCH
        + "    with pytest.raises(AssertionError):\n"
        + '        _init_throwaway(EMS_ROOT, "planted")\n',
    ),
    (
        "string_setattr_of_the_refusal",
        "def test_x(monkeypatch):\n"
        + '    monkeypatch.setattr("test_demo1a_readonly_proof._protected_root_refusal", f)\n',
    ),
    (
        "string_setattr_through_the_gate_module",
        "def test_x(monkeypatch):\n"
        + "    monkeypatch.setattr(\n"
        + '        "test_demo1a_profile_consumption_gate._protected_root_refusal", f\n'
        + "    )\n",
    ),
    (
        "object_setattr_of_a_constant",
        _READONLY_IMPORTS
        + "def test_x(monkeypatch):\n"
        + '    monkeypatch.setattr(readonly_proof, "_PROTECTED_EMS_ROOT", EMS_ROOT)\n',
    ),
    (
        "string_delattr",
        "def test_x(monkeypatch):\n"
        + '    monkeypatch.delattr("test_demo1a_readonly_proof.REPO_ROOT")\n',
    ),
    ("setitem", 'def test_x(monkeypatch):\n    monkeypatch.setitem(d, "k", 1)\n'),
    ("setenv", 'def test_x(monkeypatch):\n    monkeypatch.setenv("GIT_DIR", "x")\n'),
    ("chdir", "def test_x(monkeypatch):\n    monkeypatch.chdir(EMS_ROOT)\n"),
    (
        "probe_with_a_keyword",
        _READONLY_IMPORTS
        + "def test_x(monkeypatch):\n"
        + '    monkeypatch.setattr(readonly_proof.subprocess, "run", stub, raising=False)\n',
    ),
    (
        "monkeypatch_aliased",
        "def test_x(monkeypatch):\n"
        + "    patcher = monkeypatch\n"
        + '    patcher.setattr("test_demo1a_readonly_proof._PROTECTED_EMS_ROOT", 1)\n',
    ),
    (
        "monkeypatch_method_referenced",
        'def test_x(monkeypatch):\n    patch = monkeypatch.setattr\n    patch("m.x", 1)\n',
    ),
    (
        "second_patcher",
        "import pytest\n"
        + "def test_x():\n"
        + "    patcher = pytest.MonkeyPatch()\n"
        + '    patcher.setattr("test_demo1a_readonly_proof._PROTECTED_EMS_ROOT", 1)\n',
    ),
    (
        "monkeypatch_context",
        "import pytest\ndef test_x():\n    with pytest.MonkeyPatch.context() as patcher:\n"
        + '        patcher.setattr("test_demo1a_readonly_proof.REPO_ROOT", 1)\n',
    ),
    ("builtin_setattr", 'from pathlib import Path\nsetattr(Path, "resolve", f)\n'),
    ("builtin_delattr", 'from pathlib import Path\ndelattr(Path, "resolve")\n'),
)


@pytest.mark.parametrize(("name", "source"), _FORBIDDEN_PATCH_SOURCES)
def test_no_write_scan_fires_on_each_patch_of_the_runtime_refusal(name: str, source: str) -> None:
    assert scan_source(source), name


@pytest.mark.parametrize("source", PROTECTED_REFUSAL_NAMES)
def test_no_write_a_patch_naming_a_protected_refusal_name_is_reported_by_name(source: str) -> None:
    """R3-CR-02: a patch whose target names a protected refusal name, in dotted-string form and in
    object form, is reported with that name in the finding."""
    for patch in (
        f'    monkeypatch.setattr("test_demo1a_readonly_proof.{source}", 1)\n',
        f'    monkeypatch.setattr(readonly_proof, "{source}", 1)\n',
        f'    monkeypatch.delattr("test_demo1a_profile_consumption_gate.{source}")\n',
        f'    monkeypatch.setitem(readonly_proof.{source}, "k", 1)\n',
    ):
        found = scan_source(_READONLY_IMPORTS + "def test_x(monkeypatch):\n" + patch)
        assert any(f"'{source}'" in problem for problem in found), (patch, found)


def test_no_write_the_scanned_surface_makes_only_the_pinned_patch() -> None:
    """R3-CR-02: every `monkeypatch` call in the fully scanned files is the pinned probe, and the
    rule passes the sanctioned probe source (also a `_CLEAN_INDIRECT_SOURCES` entry)."""
    for rel_path in sorted(PHASE_TWENTY_EIGHT_SCANNED_FILES):
        tree = ast.parse((REPO_ROOT / rel_path).read_text(encoding="utf-8"))
        assert monkeypatch_problems(tree, [tree]) == [], rel_path
    sanctioned = dict(_CLEAN_INDIRECT_SOURCES)["sanctioned_refusal_probe"]
    assert monkeypatch_problems(ast.parse(sanctioned), [ast.parse(sanctioned)]) == []


# R3-CR-03 (28-REVIEW-3.md) negative controls: fixture objects a test could request or reach. The
# first three are the review's probe-3/4 sources; at HEAD 76e458324e `scan_source` returned `[]`
# for every one.
_FORBIDDEN_FIXTURE_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    (
        "pytestconfig_cache_set",
        'def test_x(pytestconfig) -> None:\n    pytestconfig.cache.set(str(EMS_ROOT / "p"), 1)\n',
    ),
    (
        "request_config_cache_set",
        "def test_x(request) -> None:\n"
        + '    request.config.cache.set("../../src/hayes_verify/planted", 1)\n',
    ),
    (
        "pluginmanager_rm_rf",
        "def test_x(pytestconfig) -> None:\n"
        + '    pytestconfig.pluginmanager.get_plugin("tmpdir").rm_rf(EMS_ROOT / "docs")\n',
    ),
    (
        "tmp_path_factory",
        'def test_x(tmp_path_factory) -> None:\n    tmp_path_factory.mktemp("x")\n',
    ),
    ("cache_fixture", 'def test_x(cache) -> None:\n    cache.set("../x", 1)\n'),
    ("tmpdir_fixture", "def test_x(tmpdir) -> None:\n    tmpdir.remove()\n"),
    ("capsys_fixture", "def test_x(capsys) -> None:\n    capsys.readouterr()\n"),
    ("unlisted_fixture", "def test_x(anything) -> None:\n    anything.go()\n"),
    ("keyword_only_fixture", "def test_x(*, anything) -> None:\n    anything.go()\n"),
    ("splat_parameters", "def test_x(*args, **kwargs) -> None:\n    pass\n"),
    ("fixture_taking_request", "@pytest.fixture\ndef thing(request):\n    return request.node\n"),
    (
        "parametrize_names_a_fixture_object",
        '@pytest.mark.parametrize("request", [1])\ndef test_x(request) -> None:\n    pass\n',
    ),
    (
        "parametrize_name_not_pinned",
        '@pytest.mark.parametrize("other", [1])\ndef test_x(other) -> None:\n    pass\n',
    ),
    (
        "pinned_name_not_parametrized",
        "def test_x(source) -> None:\n    pass\n",
    ),
    (
        "computed_parametrize_names",
        "@pytest.mark.parametrize(NAMES, [1])\ndef test_x(source) -> None:\n    pass\n",
    ),
    ("fixture_object_named_in_a_helper", "def helper():\n    return request\n"),
    ("getfixturevalue_attribute", 'x.getfixturevalue("tmp_path_factory")\n'),
)


@pytest.mark.parametrize(("name", "source"), _FORBIDDEN_FIXTURE_SOURCES)
def test_no_write_scan_fires_on_each_fixture_object_route(name: str, source: str) -> None:
    tree = ast.parse(source)
    assert fixture_parameter_problems(tree, [tree]), name
    assert scan_source(source), name


def test_no_write_the_scanned_surface_requests_only_the_pinned_fixtures() -> None:
    """R3-CR-03: the pins are a measurement, not a wish list. Over every fully scanned file and
    declared function closure, the parameters tests request are exactly
    `ALLOWED_FIXTURE_PARAMETERS | ALLOWED_PARAMETRIZE_NAMES`, and the rule finds nothing."""
    requested: set[str] = set()
    surfaces: list[tuple[ast.Module, list[ast.AST]]] = []
    for rel_path in sorted(PHASE_TWENTY_EIGHT_SCANNED_FILES):
        tree = ast.parse((REPO_ROOT / rel_path).read_text(encoding="utf-8"))
        surfaces.append((tree, [tree]))
    for rel_path, functions in _declared_functions().items():
        tree = ast.parse((REPO_ROOT / rel_path).read_text(encoding="utf-8"))
        for function_name in sorted(functions):
            surfaces.append(
                (tree, _same_module_closure(tree, _top_level_def(tree, function_name)))
            )
    for tree, scope in surfaces:
        assert fixture_parameter_problems(tree, scope) == []
        for root in scope:
            for node in ast.walk(root):
                if isinstance(node, ast.FunctionDef) and node.name.startswith("test"):
                    requested.update(arg.arg for arg in node.args.args)
    assert requested == ALLOWED_FIXTURE_PARAMETERS | ALLOWED_PARAMETRIZE_NAMES, sorted(requested)


def test_no_write_the_runtime_refusals_recompute_their_roots_at_call_time() -> None:
    """R3-CR-02: read from source by AST. `_protected_roots` recomputes the protected roots from
    `__file__` and asserts the module constants still equal them; both runtime refusals take
    their roots only from `_protected_roots()`, never from a module constant directly, so a
    rebound constant is refused rather than obeyed."""
    tree = _test_module_tree("test_demo1a_readonly_proof")
    constants = {"_PROTECTED_EMS_ROOT", "REPO_ROOT", "_PYTEST_BASETEMP"}
    roots = _top_level_def(tree, "_protected_roots")
    loaded = {node.id for node in ast.walk(roots) if isinstance(node, ast.Name)}
    assert "__file__" in loaded and constants <= loaded, sorted(loaded)
    assert any(isinstance(node, ast.Assert) for node in roots.body)
    for name in ("_protected_root_refusal", "_git_argument_refusal"):
        function = _top_level_def(tree, name)
        names = {node.id for node in ast.walk(function) if isinstance(node, ast.Name)}
        assert "_protected_roots" in names, name
        assert not names & constants, (name, sorted(names & constants))


# ---------------------------------------------------------------------------------------------
# D28-07, D28-08, D28-09, D28-10: the prediction pins
# ---------------------------------------------------------------------------------------------

PREDICTION_JSON_PATH: Final[str] = "docs/demo1b/DEMO_1B_W1_PREDICTION.json"
PREDICTION_PROSE_PATH: Final[str] = "docs/demo1b/DEMO_1B_W1_PREDICTION.md"

# Measured by the planner in 28-02-PLAN.md before dispatch; never recomputed or updated by an
# executor. A changed prediction is a new, separately committed record (D28-10).
PRE_REGISTERED_PREDICTION_SHA256: Final[str] = (
    "33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704"
)

# Read from history (28-02-SUMMARY.md), confirmed identical to
# `git log --format=%H -- docs/demo1b/DEMO_1B_W1_PREDICTION.json` (one line) by this plan's own
# read_first step. `test_prediction_commit_adds_exactly_the_two_prediction_files` verifies this
# commit's content independently of how its SHA was obtained.
PREDICTION_COMMIT: Final[str] = "bb3c009e3a385d1e6a369ffb99964934f5a84704"

GOLDEN_PACKAGE_PATH: Final[str] = (
    "tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json"
)


def _prediction() -> dict:
    """A fresh `json.loads` of the committed prediction -- never a shared mutable object."""
    return json.loads((REPO_ROOT / PREDICTION_JSON_PATH).read_bytes())


def test_prediction_digest_is_the_pre_registered_value() -> None:
    working_bytes = (REPO_ROOT / PREDICTION_JSON_PATH).read_bytes()
    assert b"\r" not in working_bytes
    assert hashlib.sha256(working_bytes).hexdigest() == PRE_REGISTERED_PREDICTION_SHA256

    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    blobs = reader.walk_blobs(head, repository_root=REPO_ROOT)
    committed_bytes = reader.read_blob_bytes(
        blobs[PREDICTION_JSON_PATH][1], repository_root=REPO_ROOT
    )
    assert hashlib.sha256(committed_bytes).hexdigest() == PRE_REGISTERED_PREDICTION_SHA256


def test_prediction_commit_adds_exactly_the_two_prediction_files() -> None:
    record = reader.read_commit(PREDICTION_COMMIT, repository_root=REPO_ROOT)
    assert len(record["parents"]) == 1
    diff = reader.diff_tree_blobs(
        record["parents"][0], PREDICTION_COMMIT, repository_root=REPO_ROOT
    )
    assert set(diff) == {PREDICTION_JSON_PATH, PREDICTION_PROSE_PATH}
    for path, entry in diff.items():
        assert entry["status"] == "ADDED", path


def test_prediction_files_are_unchanged_since_the_prediction_commit() -> None:
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    head_blobs = reader.walk_blobs(head, repository_root=REPO_ROOT)
    prediction_blobs = reader.walk_blobs(PREDICTION_COMMIT, repository_root=REPO_ROOT)
    for path in (PREDICTION_JSON_PATH, PREDICTION_PROSE_PATH):
        assert head_blobs[path][1] == prediction_blobs[path][1], path


_PREDICTION_PATHS: Final[frozenset[str]] = frozenset({PREDICTION_JSON_PATH, PREDICTION_PROSE_PATH})


def commits_touching(
    *, repository_root: Path, since_commit: str, head_commit: str, paths: frozenset[str]
) -> tuple[dict, ...]:
    """WR-02: every commit `commits_after` reaches whose first-parent diff touches one of `paths`,
    as `({"commit", "paths"}, ...)` ordered by commit SHA. An edit later reverted is still
    reported, twice."""
    findings: list[dict] = []
    for commit, record in commits_after(
        repository_root=repository_root, since_commit=since_commit, head_commit=head_commit
    ):
        changed = first_parent_changes(commit, record, repository_root=repository_root)
        touched = tuple(sorted(set(changed) & paths))
        if touched:
            findings.append({"commit": commit, "paths": touched})
    return tuple(findings)


def test_prediction_files_are_never_touched_after_the_prediction_commit() -> None:
    """WR-02, D28-10: no commit after the prediction commit, through the phase close, on any
    branch merged into `PHASE_TWENTY_EIGHT_CLOSE_COMMIT`, ever touches either prediction file --
    not only that the endpoints agree.

    R4-IN-02: bounded at `PHASE_TWENTY_EIGHT_CLOSE_COMMIT` rather than a dynamically-resolved
    HEAD, so a later phase's commit cannot enter this window."""
    assert (
        commits_touching(
            repository_root=REPO_ROOT,
            since_commit=PREDICTION_COMMIT,
            head_commit=PHASE_TWENTY_EIGHT_CLOSE_COMMIT,
            paths=_PREDICTION_PATHS,
        )
        == ()
    )


def test_prediction_edit_then_revert_is_reported(tmp_path: Path) -> None:
    """WR-02 negative control: P -> E (edits the prediction) -> R (restores it) -> H. The
    endpoints agree, so the endpoint check alone stays green; both E and R are reported."""
    repo = _init_throwaway(tmp_path, "throwaway")
    files = _base_files() | {path: "original\n" for path in sorted(_PREDICTION_PATHS)}
    prediction = _commit_files_in_throwaway(repo, files, tmp_path=tmp_path, message="prediction")
    edited = _commit_files_in_throwaway(
        repo,
        files | {PREDICTION_JSON_PATH: "edited\n"},
        tmp_path=tmp_path,
        parents=(prediction,),
        message="edit",
    )
    reverted = _commit_files_in_throwaway(
        repo, files, tmp_path=tmp_path, parents=(edited,), message="revert"
    )
    head = _commit_files_in_throwaway(
        repo,
        files | {"other.txt": "unrelated\n"},
        tmp_path=tmp_path,
        parents=(reverted,),
        message="unrelated",
    )
    head_blobs = reader.walk_blobs(head, repository_root=repo)
    prediction_blobs = reader.walk_blobs(prediction, repository_root=repo)
    assert head_blobs[PREDICTION_JSON_PATH][1] == prediction_blobs[PREDICTION_JSON_PATH][1]
    expected = sorted(
        (
            {"commit": edited, "paths": (PREDICTION_JSON_PATH,)},
            {"commit": reverted, "paths": (PREDICTION_JSON_PATH,)},
        ),
        key=lambda finding: finding["commit"],
    )
    assert commits_touching(
        repository_root=repo, since_commit=prediction, head_commit=head, paths=_PREDICTION_PATHS
    ) == tuple(expected)


def test_prediction_agrees_with_the_resolver_at_the_pin() -> None:
    prediction = _prediction()
    profile = gate.load_approved_profile(
        repository_root=REPO_ROOT,
        reachable_from=reader.resolve_head_commit(repository_root=REPO_ROOT),
    )
    profile_ids = tuple(control["control_id"] for control in profile["controls"])
    predicted_ids = tuple(control["control_id"] for control in prediction["controls"])
    assert predicted_ids == profile_ids

    assert prediction["ems_pin"] == r.CONFIRMED_EMS_PIN
    assert prediction["approved_profile"]["document_sha256"] == contracts.document_sha256(profile)

    profile_by_id = {control["control_id"]: control for control in profile["controls"]}
    for control in prediction["controls"]:
        control_id = control["control_id"]
        record = r.resolve_control_applicability(
            control_id,
            ems_commit=r.CONFIRMED_EMS_PIN,
            ems_repository_root=EMS_ROOT,
            target_classification=None,
        )
        assert record["code"] == control["predicted_refusal_code"], control_id
        assert record["applicability"] == control["predicted_applicability"], control_id
        outcome = gate.outcome_when_authority_absent(profile_by_id[control_id], record["code"])
        assert outcome == control["predicted_outcome"], control_id


# WR-03: the ruled DEMO-1B target (CLAUDE.md Section Scope amendment, verbatim) and the file the
# predicted refusing check names.
RULED_TARGET_REPOSITORY: Final[str] = "https://github.com/oscarmackjr-twg/RiskMVP"
RULED_TARGET_COMMIT: Final[str] = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
RESOLUTION_SOURCE_PATH: Final[str] = "src/hayes_verify/demo1a_applicability_resolution.py"


def test_prediction_refusal_position_check_profile_path_and_target_are_pinned() -> None:
    """WR-03, D28-07: each control's `predicted_refusal_position` indexes (1-based) the AST return
    walk of `_entry_refusal` at its `predicted_refusal_code`, which occurs there exactly once;
    `predicted_refusing_check` names that function in that file; the prediction's profile path is
    the approval gate's `APPROVED_PROFILE_PATH`; and its target is the ruled URL and SHA, which
    CLAUDE.md's scope amendment carries verbatim."""
    prediction = _prediction()
    walk = _return_names(r._entry_refusal)
    source_file = Path(inspect.getsourcefile(r._entry_refusal) or "").resolve()
    assert source_file == (REPO_ROOT / RESOLUTION_SOURCE_PATH).resolve()
    for control in prediction["controls"]:
        control_id = control["control_id"]
        code = control["predicted_refusal_code"]
        position = control["predicted_refusal_position"]
        assert type(position) is int and 1 <= position <= len(walk), control_id
        assert walk[position - 1] == code, control_id
        assert walk.count(code) == 1, control_id
        check_path, _, check_name = control["predicted_refusing_check"].partition(":")
        assert check_path == RESOLUTION_SOURCE_PATH, control_id
        assert check_name == r._entry_refusal.__name__, control_id

    assert prediction["approved_profile"]["path"] == gate.APPROVED_PROFILE_PATH
    assert prediction["target"] == {
        "commit": RULED_TARGET_COMMIT,
        "repository": RULED_TARGET_REPOSITORY,
    }
    claude_text = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    amendment = claude_text[claude_text.index("## Scope amendment") :]
    assert f"`{RULED_TARGET_REPOSITORY}`" in amendment
    assert f"`{RULED_TARGET_COMMIT}`" in amendment


def test_prediction_position_check_fires_on_a_wrong_position() -> None:
    """WR-03 negative control: position 5 names a different code from the predicted one, and the
    duplicated rule-shape code could never be pinned by position alone."""
    walk = _return_names(r._entry_refusal)
    assert walk[5 - 1] != r.EMS_NOT_APPLICABLE_RULE_ABSENT
    assert walk.count("EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED") == 2


def test_prediction_agrees_with_the_phase26_golden_package() -> None:
    prediction = _prediction()
    golden = json.loads((REPO_ROOT / GOLDEN_PACKAGE_PATH).read_bytes())
    golden_by_id = {control["control_id"]: control for control in golden["control_results"]}

    for control in prediction["controls"]:
        control_id = control["control_id"]
        golden_control = golden_by_id[control_id]
        assert golden_control["outcome"] == control["predicted_outcome"], control_id
        assert (
            golden_control["rationale"]["condition_codes"] == control["predicted_condition_codes"]
        ), control_id

    assert golden["per_state_counts"] == prediction["run"]["per_state_counts"]
    assert golden["run_status"] == prediction["run"]["run_status"]
    assert prediction["run"]["exit_code"] == entrypoint.EXIT_OK


def test_an_all_unsupported_run_reports_the_same_status_as_a_run_with_no_results() -> None:
    """WR-09 (28-REVIEW.md): `RESOLVED_OUTCOME_TOKENS` is exactly `PASS`, `FAIL`,
    `NOT_APPLICABLE` and excludes `UNSUPPORTED`; the Phase 26 golden package's own 21
    `UNSUPPORTED` results derive `NO_CONTROL_RESOLVED`, which is also what an empty result set
    derives; one resolved outcome changes the status (so the derivation is not constant)."""
    assert evaluators.RESOLVED_OUTCOME_TOKENS == ("PASS", "FAIL", "NOT_APPLICABLE")
    assert "UNSUPPORTED" not in evaluators.RESOLVED_OUTCOME_TOKENS
    golden = json.loads((REPO_ROOT / GOLDEN_PACKAGE_PATH).read_bytes())
    results = golden["control_results"]
    assert {result["outcome"] for result in results} == {"UNSUPPORTED"}
    assert evaluators.run_status_of(results) == evaluators.NO_CONTROL_RESOLVED
    assert golden["run_status"] == evaluators.NO_CONTROL_RESOLVED
    assert evaluators.run_status_of([]) == evaluators.NO_CONTROL_RESOLVED
    one_resolved = [dict(results[0], outcome="PASS"), *results[1:]]
    assert evaluators.run_status_of(one_resolved) != evaluators.NO_CONTROL_RESOLVED


def golden_binding_problems(golden: dict, prediction: dict) -> list[str]:
    """WR-04, pure: every way `golden` was produced under a configuration other than the one
    `prediction` binds -- another EMS pin, another approved profile, another control set."""
    problems: list[str] = []
    binding = golden.get("authority_binding", {})
    if binding.get("ems_commit") != prediction["ems_pin"]:
        problems.append("golden EMS pin differs from the prediction's")
    if (
        binding.get("supported_control_profile_sha256")
        != prediction["approved_profile"]["document_sha256"]
    ):
        problems.append("golden profile digest differs from the prediction's")
    golden_ids = {control["control_id"] for control in golden.get("control_results", [])}
    if golden_ids != {control["control_id"] for control in prediction["controls"]}:
        problems.append("golden control set differs from the prediction's")
    return problems


def test_the_phase26_golden_package_binds_the_predictions_pin_and_profile() -> None:
    """WR-04: the golden package the prediction is corroborated against was produced at the same
    EMS pin, under the same approved-profile digest, over the same control set. The golden
    package carries no exit code; `exit_code` is compared only with `EXIT_OK` above."""
    prediction = _prediction()
    golden = json.loads((REPO_ROOT / GOLDEN_PACKAGE_PATH).read_bytes())
    assert golden_binding_problems(golden, prediction) == []
    assert "exit_code" not in golden


def test_the_golden_binding_check_fires_on_another_pin_profile_or_control_set() -> None:
    """WR-04 negative control, in memory: each altered binding is reported."""
    prediction = _prediction()
    golden = json.loads((REPO_ROOT / GOLDEN_PACKAGE_PATH).read_bytes())
    other_pin = json.loads(json.dumps(golden))
    other_pin["authority_binding"]["ems_commit"] = "0" * 40
    other_profile = json.loads(json.dumps(golden))
    other_profile["authority_binding"]["supported_control_profile_sha256"] = "0" * 64
    fewer_controls = json.loads(json.dumps(golden))
    fewer_controls["control_results"] = fewer_controls["control_results"][1:]
    for variant in (other_pin, other_profile, fewer_controls):
        assert len(golden_binding_problems(variant, prediction)) == 1


# ---------------------------------------------------------------------------------------------
# D28-09: the commit-order walker
# ---------------------------------------------------------------------------------------------

# The eleven patterns of 28-02-PLAN.md Section pre_registered_prediction, verbatim and in that
# order. Phases 29-30 must name their transport/live modules, recorded responses and widened
# schemas to match a pattern here, or widen this tuple in a reviewed change; narrowing it is
# never silent (the example table in `test_commit_order_the_transport_path_patterns_are_pinned`
# fails).
TRANSPORT_LIVE_PATH_PATTERNS: Final[tuple[str, ...]] = (
    r"^src/hayes_verify/demo1b_[^/]+[.]py$",
    r"^src/hayes_verify/demo1a_live_[^/]+[.]py$",
    r"^src/hayes_verify/[^/]*transport[^/]*[.]py$",
    r"^tests/test_demo1b_[^/]+[.]py$",
    r"^tests/test_demo1a_live_[^/]+[.]py$",
    r"^tests/test_[^/]*transport[^/]*[.]py$",
    r"^tests/fixtures/demo1b/",
    r"^tests/fixtures/(?:[^/]+/)*recorded_responses/",
    r"^schemas/demo1a_assessment_package[.]schema[.]json$",
    r"^schemas/demo1a_target_contract[.]schema[.]json$",
    r"^schemas/demo1b_[^/]+[.]json$",
)
_TRANSPORT_LIVE_PATH_RES: Final[tuple[re.Pattern[str], ...]] = tuple(
    re.compile(pattern) for pattern in TRANSPORT_LIVE_PATH_PATTERNS
)


def is_transport_live_path(path: str) -> bool:
    """True when `path` (POSIX, repository-relative) matches any `TRANSPORT_LIVE_PATH_PATTERNS`
    entry."""
    return any(pattern.match(path) for pattern in _TRANSPORT_LIVE_PATH_RES)


# Measured by the planner at the phase base commit (28-02-PLAN.md, 28-03-PLAN.md context): exactly
# two tracked paths match the pattern set, both widenable schemas.
PHASE_TWENTY_EIGHT_BASE_COMMIT: Final[str] = "3e39b43f9e739ae15da38bfd21418a96074e7fae"

# R4-IN-02 (28-REVIEW-4.md): the phase's own last commit -- `docs(phase-28): add security threat
# verification (48/48 closed, threats_open 0)`, the round-4 security audit -- pins the upper bound
# of every Phase 28 history window. Resolved with `git rev-parse 672f31e9d7`. Every WR-01/WR-11/
# D28-09 history check below walks `PHASE_TWENTY_EIGHT_BASE_COMMIT..PHASE_TWENTY_EIGHT_CLOSE_COMMIT`
# (inclusive of the close commit), never a dynamically-resolved HEAD, so a later phase's first
# `.py` or register commit cannot enter the window and turn these checks red. This task's own
# commit (`fix(28): R4-IN-02 ...`) lands after `PHASE_TWENTY_EIGHT_CLOSE_COMMIT` and is therefore
# outside every one of these windows by construction -- it edits only this fully-scanned file, so
# that exclusion changes no check's outcome.
PHASE_TWENTY_EIGHT_CLOSE_COMMIT: Final[str] = "672f31e9d7a595ffde2be4e2b00ea8c874054796"


def transport_path_commits_not_after(
    *,
    repository_root: Path,
    base_commit: str,
    prediction_commit: str,
    head_commit: str,
) -> tuple[dict, ...]:
    """Every commit reached from `head_commit` back to `base_commit` that is not a descendant of
    `prediction_commit` and whose first-parent diff touches a `is_transport_live_path` path, as
    `({"commit", "paths"}, ...)`, ordered by commit SHA.

    Mirrors `demo1a_profile_ancestry.declared_path_artifact_commits`'s control flow exactly: the
    same two `AncestryPreconditionError` preconditions, a parent stack seeded with `head_commit`,
    a `visited` set, an `at_or_before_base` stop using `is_ancestor`, post-prediction commits
    walked through without being diffed, `diff_tree_blobs` for a commit with a first parent and
    `walk_blobs` for a root commit. The only difference is the path predicate:
    `is_transport_live_path` in place of Phase 24-27 membership. Reads git only through
    `demo1a_git_reader`; no timestamp is read.

    Raises `demo1a_checkpoint_ancestry.AncestryPreconditionError` unless `base_commit` is an
    ancestor of `prediction_commit` and `prediction_commit` is an ancestor of `head_commit`.
    """
    if not reader.is_ancestor(base_commit, prediction_commit, repository_root=repository_root):
        raise checkpoint_ancestry.AncestryPreconditionError(
            f"base commit {base_commit!r} is not an ancestor of the prediction commit "
            f"{prediction_commit!r}"
        )
    if not reader.is_ancestor(prediction_commit, head_commit, repository_root=repository_root):
        raise checkpoint_ancestry.AncestryPreconditionError(
            f"prediction commit {prediction_commit!r} is not an ancestor of the head commit "
            f"{head_commit!r}"
        )

    findings: dict[str, dict] = {}
    visited: set[str] = set()
    stack: list[str] = [head_commit]
    while stack:
        commit = stack.pop()
        if commit in visited:
            continue
        visited.add(commit)

        at_or_before_base = commit == base_commit or reader.is_ancestor(
            commit, base_commit, repository_root=repository_root
        )
        if at_or_before_base:
            continue

        record = reader.read_commit(commit, repository_root=repository_root)
        parents = record["parents"]

        if reader.is_ancestor(prediction_commit, commit, repository_root=repository_root):
            # Post-prediction (or the prediction commit itself): walked through, never diffed, so
            # a pre-prediction commit reachable only via a post-prediction merge is still found.
            stack.extend(parents)
            continue

        if parents:
            changed_paths = frozenset(
                reader.diff_tree_blobs(parents[0], commit, repository_root=repository_root)
            )
        else:
            changed_paths = frozenset(reader.walk_blobs(commit, repository_root=repository_root))

        matching = tuple(sorted(path for path in changed_paths if is_transport_live_path(path)))
        if matching:
            findings[commit] = {"commit": commit, "paths": matching}

        stack.extend(parents)

    return tuple(findings[commit] for commit in sorted(findings))


_SYNTHETIC_PREDICTION_PATHS: Final[tuple[str, ...]] = (
    PREDICTION_JSON_PATH,
    PREDICTION_PROSE_PATH,
)


def _base_files() -> dict[str, str]:
    """A fresh mapping for a throwaway history's base commit."""
    return {".gitkeep": "placeholder\n"}


def _transport_history(
    tmp_path: Path, *, before: tuple[str, ...], after: tuple[str, ...]
) -> tuple[Path, dict[str, str]]:
    """B -> X -> P -> Y in a throwaway repository: X adds `before` (absent when empty), P adds a
    synthetic prediction record (never the real one), Y adds `after`. Returns the repository and
    the named commits."""
    repo = _init_throwaway(tmp_path, "throwaway")
    files = _base_files()
    commits: dict[str, str] = {}
    commits["base"] = _commit_files_in_throwaway(repo, files, tmp_path=tmp_path, message="base")
    previous = commits["base"]
    if before:
        files = dict(files) | {path: f"pre-prediction {path}\n" for path in before}
        commits["before"] = _commit_files_in_throwaway(
            repo, files, tmp_path=tmp_path, parents=(previous,), message="pre-prediction work"
        )
        previous = commits["before"]
    files = dict(files) | {
        path: "synthetic prediction, never the real record\n"
        for path in _SYNTHETIC_PREDICTION_PATHS
    }
    commits["prediction"] = _commit_files_in_throwaway(
        repo, files, tmp_path=tmp_path, parents=(previous,), message="synthetic prediction"
    )
    previous = commits["prediction"]
    files = dict(files) | {path: f"post-prediction {path}\n" for path in after}
    commits["head"] = _commit_files_in_throwaway(
        repo, files, tmp_path=tmp_path, parents=(previous,), message="post-prediction work"
    )
    return repo, commits


def _transport_walk(repo: Path, commits: dict[str, str]) -> tuple[dict, ...]:
    return transport_path_commits_not_after(
        repository_root=repo,
        base_commit=commits["base"],
        prediction_commit=commits["prediction"],
        head_commit=commits["head"],
    )


_MUST_MATCH: Final[tuple[str, ...]] = (
    "src/hayes_verify/demo1b_live_transport.py",
    "src/hayes_verify/demo1a_live_repository_provider.py",
    "src/hayes_verify/github_transport.py",
    "tests/test_demo1b_transport.py",
    "tests/test_demo1a_live_platform_provider.py",
    "tests/test_github_transport.py",
    "tests/fixtures/demo1b/responses/a.json",
    "tests/fixtures/demo1a/recorded_responses/a.json",
    "schemas/demo1a_assessment_package.schema.json",
    "schemas/demo1a_target_contract.schema.json",
    "schemas/demo1b_live_source.schema.json",
)

_MUST_NOT_MATCH: Final[tuple[str, ...]] = (
    PREDICTION_JSON_PATH,
    PREDICTION_PROSE_PATH,
    "docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md",
    "tests/test_demo1a_w1_diagnosis.py",
    "tests/test_demo1a_phase28_governance.py",
    "tests/test_demo1a_w1_gate_record.py",
    "src/hayes_verify/aa4_live_runtime.py",
    "tests/test_aa4_live_runtime.py",
    "schemas/demo1a_contract_defs.schema.json",
)


# WR-11 (28-REVIEW.md): the EMS authority request register Phase 28 files nothing new in.
EMS_REQUEST_REGISTER_PATH: Final[str] = "docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md"


def phase_commits_touching(
    *,
    repository_root: Path,
    since_commit: str,
    head_commit: str,
    paths: frozenset[str],
    subject_re: re.Pattern[str],
) -> tuple[dict, ...]:
    """WR-11: `commits_touching`, restricted to commits whose subject matches `subject_re`."""
    findings: list[dict] = []
    for commit, record in commits_after(
        repository_root=repository_root, since_commit=since_commit, head_commit=head_commit
    ):
        if not subject_re.match(record["subject"]):
            continue
        changed = first_parent_changes(commit, record, repository_root=repository_root)
        touched = tuple(sorted(set(changed) & paths))
        if touched:
            findings.append({"commit": commit, "paths": touched})
    return tuple(findings)


def test_no_phase_twenty_eight_commit_touches_the_ems_request_register() -> None:
    """WR-11, D28-04: no Phase 28 commit (by subject scope) since the phase base touches the EMS
    authority request register, even transiently -- so Phase 28 files no new or changed request.
    Scoped by subject so a later phase's reviewed register change is not attributed here.

    R4-IN-02: every sub-check below is bounded at `PHASE_TWENTY_EIGHT_CLOSE_COMMIT`, not a
    dynamically-resolved HEAD, so a later phase's register edit cannot enter this window."""
    assert EMS_REQUEST_REGISTER_PATH in reader.walk_blobs(
        PHASE_TWENTY_EIGHT_BASE_COMMIT, repository_root=REPO_ROOT
    )
    assert (
        phase_commits_touching(
            repository_root=REPO_ROOT,
            since_commit=PHASE_TWENTY_EIGHT_BASE_COMMIT,
            head_commit=PHASE_TWENTY_EIGHT_CLOSE_COMMIT,
            paths=frozenset({EMS_REQUEST_REGISTER_PATH}),
            subject_re=PHASE_TWENTY_EIGHT_COMMIT_SUBJECT_RE,
        )
        == ()
    )
    # R2-WR-03: the same, with membership by commit range rather than by subject.
    assert (
        phase_twenty_eight_commits_touching(
            repository_root=REPO_ROOT,
            since_commit=PHASE_TWENTY_EIGHT_BASE_COMMIT,
            head_commit=PHASE_TWENTY_EIGHT_CLOSE_COMMIT,
            paths=frozenset({EMS_REQUEST_REGISTER_PATH}),
        )
        == ()
    )
    # R3-WR-01: the same, excluding only a pinned SHA, so no subject scoped to a later phase can
    # take a commit in the window out of it.
    assert (
        phase_twenty_eight_commits_touching_by_sha(
            repository_root=REPO_ROOT,
            since_commit=PHASE_TWENTY_EIGHT_BASE_COMMIT,
            head_commit=PHASE_TWENTY_EIGHT_CLOSE_COMMIT,
            paths=frozenset({EMS_REQUEST_REGISTER_PATH}),
        )
        == ()
    )


def phase_twenty_eight_commits_touching(
    *,
    repository_root: Path,
    since_commit: str,
    head_commit: str,
    paths: frozenset[str],
    excluded: frozenset[str] = PHASE_TWENTY_EIGHT_EXCLUDED_COMMITS,
) -> tuple[dict, ...]:
    """R2-WR-03: `commits_touching`, restricted to commits `is_phase_twenty_eight_commit` admits
    -- by range, fail-closed on an unrecognised subject."""
    findings: list[dict] = []
    for commit, record in commits_after(
        repository_root=repository_root, since_commit=since_commit, head_commit=head_commit
    ):
        if not is_phase_twenty_eight_commit(commit, record["subject"], excluded=excluded):
            continue
        changed = first_parent_changes(commit, record, repository_root=repository_root)
        touched = tuple(sorted(set(changed) & paths))
        if touched:
            findings.append({"commit": commit, "paths": touched})
    return tuple(findings)


def phase_twenty_eight_commits_touching_by_sha(
    *,
    repository_root: Path,
    since_commit: str,
    head_commit: str,
    paths: frozenset[str],
    excluded: frozenset[str] = PHASE_TWENTY_EIGHT_EXCLUDED_COMMITS,
) -> tuple[dict, ...]:
    """R3-WR-01: `commits_touching`, restricted to commits `is_phase_twenty_eight_commit_by_sha`
    admits -- every commit in the window whose SHA is not pinned in `excluded`."""
    findings: list[dict] = []
    for commit, record in commits_after(
        repository_root=repository_root, since_commit=since_commit, head_commit=head_commit
    ):
        if not is_phase_twenty_eight_commit_by_sha(commit, excluded=excluded):
            continue
        changed = first_parent_changes(commit, record, repository_root=repository_root)
        touched = tuple(sorted(set(changed) & paths))
        if touched:
            findings.append({"commit": commit, "paths": touched})
    return tuple(findings)


def test_phase_twenty_eight_membership_by_sha_reads_no_subject() -> None:
    """R3-WR-01 negative control, in memory: a commit in the window is Phase 28's whatever its
    subject -- the later-phase scopes the R2-WR-03 subject clause skips included -- and only a SHA
    pinned in the exclusion list is not. The pinned list is empty."""
    for subject in (
        "docs(29): a",
        "feat(30-01): b",
        "fix(280): c",
        "chore(99): d",
        "fix(28): e",
        "chore: tidy",
        "",
    ):
        assert is_phase_twenty_eight_commit_by_sha("a" * 40), subject
    assert not is_phase_twenty_eight_commit_by_sha("b" * 40, excluded=frozenset({"b" * 40}))
    assert PHASE_TWENTY_EIGHT_EXCLUDED_COMMITS == frozenset()


def test_phase_twenty_eight_close_commit_is_an_ancestor_of_head() -> None:
    """R4-IN-02: `PHASE_TWENTY_EIGHT_CLOSE_COMMIT` is on this branch's real history, so bounding
    every Phase 28 history walk there does not point the window at a stray or foreign SHA. Read
    only, through the sanctioned `demo1a_git_reader`, whose allowed verbs include `merge-base`
    (`is_ancestor` is `merge-base --is-ancestor`)."""
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    assert reader.is_ancestor(PHASE_TWENTY_EIGHT_CLOSE_COMMIT, head, repository_root=REPO_ROOT)
    assert reader.is_ancestor(
        PHASE_TWENTY_EIGHT_BASE_COMMIT, PHASE_TWENTY_EIGHT_CLOSE_COMMIT, repository_root=REPO_ROOT
    )


def test_phase_twenty_eight_window_bounded_at_close_drops_nothing_inside_the_phase() -> None:
    """R4-IN-02: the bounded window's membership equals the old, unbounded window's membership as
    measured at the moment `PHASE_TWENTY_EIGHT_CLOSE_COMMIT` was itself HEAD -- i.e. nothing
    inside Phase 28 is dropped by adding the bound. `PHASE_TWENTY_EIGHT_CLOSE_COMMIT` is the phase
    base commit `672f31e9d7`, which was HEAD when this bound was added (`git rev-parse HEAD`
    agreed with `git rev-parse 672f31e9d7` at that moment), so `commits_after(base,
    head_commit=PHASE_TWENTY_EIGHT_CLOSE_COMMIT)` computed then IS the old unbounded
    `commits_after(base, head_commit=<dynamic HEAD>)` result, not merely close to it. That real,
    measured set is 56 commits (`git log --oneline` over the same range agrees), pinned below so a
    future accidental change to either endpoint constant is caught by this test rather than
    silently re-widening or narrowing the window.

    This task's own commit (`fix(28): R4-IN-02 ...`) lands after `PHASE_TWENTY_EIGHT_CLOSE_COMMIT`,
    so it is outside this window by construction and is not one of the 56."""
    bounded = commits_after(
        repository_root=REPO_ROOT,
        since_commit=PHASE_TWENTY_EIGHT_BASE_COMMIT,
        head_commit=PHASE_TWENTY_EIGHT_CLOSE_COMMIT,
    )
    bounded_shas = {commit for commit, _ in bounded}
    assert len(bounded_shas) == 56
    assert PHASE_TWENTY_EIGHT_CLOSE_COMMIT in bounded_shas
    assert PHASE_TWENTY_EIGHT_BASE_COMMIT not in bounded_shas


def test_a_commit_after_a_synthetic_close_is_excluded_one_at_or_before_it_is_not(
    tmp_path: Path,
) -> None:
    """R4-IN-02 negative control, throwaway history: base -> close -> after_close. Bounding
    `commits_after` at `close` (standing in for `PHASE_TWENTY_EIGHT_CLOSE_COMMIT`) windows `close`
    itself (inclusive) but never walks as far as `after_close` -- the shape of the real defect
    this fixes, where a later phase's first commit was wrongly windowed under the old
    dynamically-resolved-HEAD upper bound. `after_close`'s subject is a later-phase scope
    (`docs(29): ...`), but that is incidental: `is_phase_twenty_eight_commit_by_sha` is SHA-only
    and would admit it if it were ever walked -- exclusion here comes only from bounding
    `head_commit`, never from reading a subject."""
    repo = _init_throwaway(tmp_path, "throwaway")
    files = _base_files()
    base = _commit_files_in_throwaway(repo, files, tmp_path=tmp_path, message="base")
    close = _commit_files_in_throwaway(
        repo,
        files | {"x.py": "close\n"},
        tmp_path=tmp_path,
        parents=(base,),
        message="fix(28): the phase's own last commit",
    )
    after_close = _commit_files_in_throwaway(
        repo,
        files | {"x.py": "after-close\n"},
        tmp_path=tmp_path,
        parents=(close,),
        message="docs(29): a later phase's commit",
    )
    windowed = {
        commit
        for commit, _ in commits_after(repository_root=repo, since_commit=base, head_commit=close)
    }
    assert close in windowed
    assert after_close not in windowed
    assert base not in windowed
    assert is_phase_twenty_eight_commit_by_sha(after_close), (
        "SHA-only membership admits after_close on its own -- exclusion must come from the "
        "head_commit bound, not from this predicate"
    )


def test_a_later_scoped_register_edit_inside_the_window_is_reported(tmp_path: Path) -> None:
    """R3-WR-01 negative control: B -> `docs(29): ...` edit -> `fix(280): ...` restore ->
    `chore(99): ...` edit. The R2-WR-03 range filter, which skips a later-phase scope, reports
    none of them; the SHA-only filter reports all three."""
    repo = _init_throwaway(tmp_path, "throwaway")
    files = _base_files() | {EMS_REQUEST_REGISTER_PATH: "register v1\n"}
    base = _commit_files_in_throwaway(repo, files, tmp_path=tmp_path, message="base")
    docs = _commit_files_in_throwaway(
        repo,
        files | {EMS_REQUEST_REGISTER_PATH: "register v2\n"},
        tmp_path=tmp_path,
        parents=(base,),
        message="docs(29): relabelled",
    )
    fix = _commit_files_in_throwaway(
        repo, files, tmp_path=tmp_path, parents=(docs,), message="fix(280): relabelled"
    )
    chore = _commit_files_in_throwaway(
        repo,
        files | {EMS_REQUEST_REGISTER_PATH: "register v3\n"},
        tmp_path=tmp_path,
        parents=(fix,),
        message="chore(99): relabelled",
    )
    paths = frozenset({EMS_REQUEST_REGISTER_PATH})
    by_range = phase_twenty_eight_commits_touching(
        repository_root=repo, since_commit=base, head_commit=chore, paths=paths
    )
    assert by_range == ()
    by_sha = phase_twenty_eight_commits_touching_by_sha(
        repository_root=repo, since_commit=base, head_commit=chore, paths=paths
    )
    assert {finding["commit"] for finding in by_sha} == {docs, fix, chore}


def test_phase_twenty_eight_membership_is_by_range_and_fail_closed() -> None:
    """R2-WR-03 negative control, in memory: every subject the review showed the subject filter
    skipping is a Phase 28 commit; only a later-phase scope or a pinned exclusion is not."""
    skipped_by_subject = (
        "chore: tidy",
        "Fix(28): capitalised type",
        "fix(28-review): unconventional scope",
        "",
        "not a conventional subject",
        "fix(27): an earlier phase's scope after the base",
    )
    for subject in skipped_by_subject:
        assert not PHASE_TWENTY_EIGHT_COMMIT_SUBJECT_RE.match(subject), subject
        assert is_phase_twenty_eight_commit("a" * 40, subject), subject
    for subject in ("fix(28): R2-WR-03", "docs(28-06): x"):
        assert is_phase_twenty_eight_commit("a" * 40, subject), subject
    for subject in ("docs(29): a", "feat(30-01): b", "fix(280): c"):
        assert not is_phase_twenty_eight_commit("a" * 40, subject), subject
    assert not is_phase_twenty_eight_commit(
        "b" * 40, "fix(28): x", excluded=frozenset({"b" * 40})
    )
    assert PHASE_TWENTY_EIGHT_EXCLUDED_COMMITS == frozenset()


def test_a_phase_twenty_eight_register_edit_under_any_subject_is_reported(tmp_path: Path) -> None:
    """R2-WR-03 negative control: B -> `chore: tidy` edit -> `Fix(28): ...` restore ->
    `fix(28-review): ...` edit -> `docs(29): ...` edit. The subject filter reports none of the
    first three; the range filter reports all three and not the later phase's."""
    repo = _init_throwaway(tmp_path, "throwaway")
    files = _base_files() | {EMS_REQUEST_REGISTER_PATH: "register v1\n"}
    base = _commit_files_in_throwaway(repo, files, tmp_path=tmp_path, message="base")
    tidy = _commit_files_in_throwaway(
        repo,
        files | {EMS_REQUEST_REGISTER_PATH: "register v2\n"},
        tmp_path=tmp_path,
        parents=(base,),
        message="chore: tidy",
    )
    restore = _commit_files_in_throwaway(
        repo, files, tmp_path=tmp_path, parents=(tidy,), message="Fix(28): restore"
    )
    review = _commit_files_in_throwaway(
        repo,
        files | {EMS_REQUEST_REGISTER_PATH: "register v3\n"},
        tmp_path=tmp_path,
        parents=(restore,),
        message="fix(28-review): edit",
    )
    later = _commit_files_in_throwaway(
        repo,
        files | {EMS_REQUEST_REGISTER_PATH: "register v4\n"},
        tmp_path=tmp_path,
        parents=(review,),
        message="docs(29): a later phase's reviewed change",
    )
    by_subject = phase_commits_touching(
        repository_root=repo,
        since_commit=base,
        head_commit=later,
        paths=frozenset({EMS_REQUEST_REGISTER_PATH}),
        subject_re=PHASE_TWENTY_EIGHT_COMMIT_SUBJECT_RE,
    )
    assert by_subject == ()
    by_range = phase_twenty_eight_commits_touching(
        repository_root=repo,
        since_commit=base,
        head_commit=later,
        paths=frozenset({EMS_REQUEST_REGISTER_PATH}),
    )
    assert {finding["commit"] for finding in by_range} == {tidy, restore, review}


def test_a_phase_twenty_eight_register_edit_is_reported(tmp_path: Path) -> None:
    """WR-11 negative control: B -> E (a `docs(28)` register edit) -> R (a `docs(28)` restore) ->
    L (a `docs(29)` register edit). E and R are reported; L is not."""
    repo = _init_throwaway(tmp_path, "throwaway")
    files = _base_files() | {EMS_REQUEST_REGISTER_PATH: "register v1\n"}
    base = _commit_files_in_throwaway(repo, files, tmp_path=tmp_path, message="base")
    edited = _commit_files_in_throwaway(
        repo,
        files | {EMS_REQUEST_REGISTER_PATH: "register v2\n"},
        tmp_path=tmp_path,
        parents=(base,),
        message="docs(28): add a request",
    )
    restored = _commit_files_in_throwaway(
        repo, files, tmp_path=tmp_path, parents=(edited,), message="docs(28-04): restore"
    )
    later = _commit_files_in_throwaway(
        repo,
        files | {EMS_REQUEST_REGISTER_PATH: "register v3\n"},
        tmp_path=tmp_path,
        parents=(restored,),
        message="docs(29): a later phase's reviewed change",
    )
    found = phase_commits_touching(
        repository_root=repo,
        since_commit=base,
        head_commit=later,
        paths=frozenset({EMS_REQUEST_REGISTER_PATH}),
        subject_re=PHASE_TWENTY_EIGHT_COMMIT_SUBJECT_RE,
    )
    assert {finding["commit"] for finding in found} == {edited, restored}


def test_commit_order_the_transport_path_patterns_are_pinned() -> None:
    assert len(TRANSPORT_LIVE_PATH_PATTERNS) == 11
    for path in _MUST_MATCH:
        assert is_transport_live_path(path), path
    for path in _MUST_NOT_MATCH:
        assert not is_transport_live_path(path), path


def test_commit_order_at_the_phase_base_only_the_two_widenable_schemas_match() -> None:
    blobs = reader.walk_blobs(PHASE_TWENTY_EIGHT_BASE_COMMIT, repository_root=REPO_ROOT)
    matching = sorted(path for path in blobs if is_transport_live_path(path))
    assert matching == [
        "schemas/demo1a_assessment_package.schema.json",
        "schemas/demo1a_target_contract.schema.json",
    ]


def test_commit_order_no_transport_path_commit_precedes_the_prediction() -> None:
    """D28-09. R4-IN-02: bounded at `PHASE_TWENTY_EIGHT_CLOSE_COMMIT` rather than a
    dynamically-resolved HEAD, so a later phase's transport/live-path commit cannot enter this
    window."""
    result = transport_path_commits_not_after(
        repository_root=REPO_ROOT,
        base_commit=PHASE_TWENTY_EIGHT_BASE_COMMIT,
        prediction_commit=PREDICTION_COMMIT,
        head_commit=PHASE_TWENTY_EIGHT_CLOSE_COMMIT,
    )
    assert result == ()


def test_commit_order_a_transport_path_commit_before_the_prediction_is_reported(
    tmp_path: Path,
) -> None:
    """B -> X -> P -> Y, X adding a transport/live path: exactly X is reported, naming that one
    path."""
    matching_path = "src/hayes_verify/demo1b_live_transport.py"
    repo, commits = _transport_history(tmp_path, before=(matching_path,), after=())
    assert _transport_walk(repo, commits) == (
        {"commit": commits["before"], "paths": (matching_path,)},
    )


def test_commit_order_transport_path_commits_after_the_prediction_are_not_reported(
    tmp_path: Path,
) -> None:
    """B -> P -> Y, Y adding the same transport/live path after the prediction: nothing is
    reported."""
    matching_path = "src/hayes_verify/demo1b_live_transport.py"
    repo, commits = _transport_history(tmp_path, before=(), after=(matching_path,))
    assert _transport_walk(repo, commits) == ()


def test_commit_order_a_head_not_descending_from_the_prediction_raises(tmp_path: Path) -> None:
    """A sibling commit built off the base, bypassing the prediction entirely, raises rather than
    walking a wrong range."""
    repo, commits = _transport_history(tmp_path, before=(), after=())
    sibling_files = dict(_base_files()) | {"sibling.txt": "sibling\n"}
    sibling = _commit_files_in_throwaway(
        repo, sibling_files, tmp_path=tmp_path, parents=(commits["base"],), message="sibling"
    )
    with pytest.raises(checkpoint_ancestry.AncestryPreconditionError):
        transport_path_commits_not_after(
            repository_root=repo,
            base_commit=commits["base"],
            prediction_commit=commits["prediction"],
            head_commit=sibling,
        )


# ---------------------------------------------------------------------------------------------
# D28-01, D28-02, D28-03, D28-04, D28-05: diagnosis-record honesty tests (T-28-25/26/27)
# ---------------------------------------------------------------------------------------------

DIAGNOSIS_RECORD_PATH: Final[str] = "docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md"

_CITATION_RE: Final[re.Pattern[str]] = re.compile(r"tests/[A-Za-z0-9_]+[.]py::[A-Za-z0-9_]+")

# The seventeen citations Task 1 of 28-04-PLAN.md requires, as full `tests/<file>.py::<name>`
# strings. Extra citations in the record are allowed and must still exist; these are the floor.
DIAGNOSIS_RECORD_REQUIRED_CITATIONS: Final[tuple[str, ...]] = (
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_reach_position_numbering_indexes_the_entry_refusal_walk"
    ),
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_reach_every_profiled_control_refuses_rule_absent_and_falls_back_to_unsupported"
    ),
    "tests/test_demo1a_w1_diagnosis.py::test_reach_every_step_of_the_chain_for_each_control",
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_reach_the_diagnosed_control_set_is_the_approved_profile"
    ),
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_legs_one_all_eight_facts_known_still_refuses_at_position_four"
    ),
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_legs_two_an_in_memory_hayes_hypothetical_rule_moves_past_position_four"
    ),
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_legs_two_rule_is_a_hayes_hypothetical_absent_from_the_pin"
    ),
    "tests/test_demo1a_w1_diagnosis.py::test_legs_leave_the_admitted_document_unmutated",
    (
        "tests/test_demo1a_w1_diagnosis.py::"
        "test_path_b_a_republished_default_refuses_at_position_three"
    ),
    (
        "tests/test_demo1a_profile_records.py::"
        "test_every_profiled_control_has_an_applic_rules_request_row"
    ),
    "tests/test_demo1a_profile_records.py::test_the_ems_request_register_equals_its_regeneration",
    "tests/test_demo1a_run_entrypoint.py::test_a_fixture_run_seals_a_schema_valid_package",
    (
        "tests/test_demo1a_phase28_governance.py::"
        "test_no_write_no_phase_twenty_eight_file_makes_a_write_capable_call"
    ),
    "tests/test_demo1a_phase28_governance.py::test_no_write_scan_fires_on_each_forbidden_shape",
    "tests/test_demo1a_phase28_governance.py::test_prediction_digest_is_the_pre_registered_value",
    (
        "tests/test_demo1a_phase28_governance.py::"
        "test_prediction_commit_adds_exactly_the_two_prediction_files"
    ),
    (
        "tests/test_demo1a_phase28_governance.py::"
        "test_commit_order_no_transport_path_commit_precedes_the_prediction"
    ),
)

# The thirteen strings Task 1 of 28-04-PLAN.md's own verify `need` list requires.
DIAGNOSIS_RECORD_REQUIRED_STATEMENTS: Final[tuple[str, ...]] = (
    "## Chain-position numbering",
    "EMS_NOT_APPLICABLE_RULE_ABSENT",
    "EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED",
    "requires_explicit_controlled_rule",
    "This rule is a Hayes hypothetical, never EMS data.",
    "no new or changed request",
    "not requested of EMS",
    "NO_CONTROL_RESOLVED",
    "A green pipeline is not acceptance.",
    "This is an observation, not a test assertion",
    "EMSREQ-APPLIC-RULES",
    "TRANSPORT_LIVE_PATH_PATTERNS",
    "33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704",
)


def citation_problems(text: str) -> list[str]:
    """For each `tests/<file>.py::<name>` citation in `text`, report a problem string unless the
    named file exists under `REPO_ROOT` and its `ast.parse` carries a top-level `FunctionDef` of
    that name."""
    problems: list[str] = []
    for citation in sorted(set(_CITATION_RE.findall(text))):
        rel_path, _, function_name = citation.partition("::")
        path = REPO_ROOT / rel_path
        if not path.is_file():
            problems.append(f"{citation}: file does not exist")
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        names = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
        if function_name not in names:
            problems.append(f"{citation}: no top-level function {function_name!r} in {rel_path}")
    return problems


def exit_code_paragraph_problems(text: str) -> list[str]:
    """Each blank-line-separated paragraph (LF-normalised) mentioning `exit_code`/`exit code`
    (case-insensitive) without also carrying `NO_CONTROL_RESOLVED`, reported verbatim."""
    normalised = text.replace("\r\n", "\n").replace("\r", "\n")
    paragraphs = re.split(r"\n\s*\n", normalised)
    problems: list[str] = []
    for paragraph in paragraphs:
        if re.search(r"(?i)exit[ _]code", paragraph) and "NO_CONTROL_RESOLVED" not in paragraph:
            problems.append(paragraph)
    return problems


def _diagnosis_record_text() -> str:
    return (REPO_ROOT / DIAGNOSIS_RECORD_PATH).read_text(encoding="utf-8")


def test_diagnosis_record_cites_only_tests_that_exist() -> None:
    text = _diagnosis_record_text()
    citations = set(_CITATION_RE.findall(text))
    assert len(citations) >= 17
    assert citation_problems(text) == []


def test_diagnosis_record_cites_every_required_test() -> None:
    text = _diagnosis_record_text()
    for citation in DIAGNOSIS_RECORD_REQUIRED_CITATIONS:
        assert citation in text, citation


def test_diagnosis_record_citation_check_fires_on_a_missing_test() -> None:
    synthetic = "See tests/test_demo1a_w1_diagnosis.py::test_does_not_exist for proof."
    problems = citation_problems(synthetic)
    assert len(problems) == 1
    assert "test_does_not_exist" in problems[0]


def test_diagnosis_record_carries_every_required_statement() -> None:
    text = _diagnosis_record_text()
    for statement in DIAGNOSIS_RECORD_REQUIRED_STATEMENTS:
        assert statement in text, statement
    profile = gate.load_approved_profile(
        repository_root=REPO_ROOT,
        reachable_from=reader.resolve_head_commit(repository_root=REPO_ROOT),
    )
    for control in profile["controls"]:
        assert control["control_id"] in text, control["control_id"]


def test_exit_code_is_never_stated_without_run_status() -> None:
    assert exit_code_paragraph_problems(_diagnosis_record_text()) == []
    prediction_prose = (REPO_ROOT / PREDICTION_PROSE_PATH).read_text(encoding="utf-8")
    assert exit_code_paragraph_problems(prediction_prose) == []


def test_exit_code_rule_fires_on_a_bare_exit_code_paragraph() -> None:
    bad = "The run exits with exit code 0."
    assert exit_code_paragraph_problems(bad) == [bad]
    good = "exit_code 0 with run_status NO_CONTROL_RESOLVED."
    assert exit_code_paragraph_problems(good) == []
