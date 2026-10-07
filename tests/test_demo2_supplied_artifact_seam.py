"""ACQ-01..04 tests: the supplied-artifact seam for the four non-repository, non-platform classes.

The four real design rows supply the EMS facts and the slot ids; the artifact bytes, digests and
provenance are synthetic and built here only. Nothing here is a developer ruling.
"""

from __future__ import annotations

import ast
import copy
import hashlib
import inspect
import json
import sys
from pathlib import Path

import pytest
import test_aa4_launcher_purity
from test_aa4_launcher_purity import import_closure

import hayes_verify.demo2_supplied_artifact_seam as seam

REPO_ROOT = Path(__file__).resolve().parent.parent
MODULE_PATH = REPO_ROOT / "src" / "hayes_verify" / "demo2_supplied_artifact_seam.py"
MODULE_SOURCE = MODULE_PATH.read_text(encoding="utf-8")
DESIGN_RECORD = json.loads(
    (REPO_ROOT / "docs" / "demo3" / "PER_CONTROL_DESIGN_RECORD.json").read_text(encoding="utf-8")
)
RULING_RECORD = json.loads(
    (REPO_ROOT / "docs" / "demo3" / "DESIGN_RULING_RECORD.json").read_text(encoding="utf-8")
)
PACKAGE_SCHEMA = json.loads(
    (REPO_ROOT / "schemas" / "demo1a_assessment_package.schema.json").read_text(encoding="utf-8")
)

SUPPLIED_ROW_IDS = {
    "EMS_SERVICE_EVIDENCE": "EMS-CTRL-030",
    "EMS_ORGANIZATIONAL_EVIDENCE": "EMS-CTRL-052",
    "EMS_APPLICATION_EVIDENCE": "EMS-CTRL-062",
    "EMS_EMS_EVIDENCE": "EMS-CTRL-075",
}
ROWS_BY_ID = {row["control_id"]: row for row in DESIGN_RECORD["rows"]}
CLASSES = tuple(SUPPLIED_ROW_IDS)
GOOD_BYTES = b"\xff\xfe\x00 not text, never decoded"
GOOD_DIGEST = hashlib.sha256(GOOD_BYTES).hexdigest()
GOOD_PROVENANCE = {
    "issuer": "FIXTURE_SYNTHETIC",
    "supplied_by": "fixture author",
    "original_locator": "tests/fixtures/demo2/synthetic-artifact",
}


def _row(cls: str) -> dict:
    return ROWS_BY_ID[SUPPLIED_ROW_IDS[cls]]


def _kwargs(cls: str, **overrides) -> dict:
    row = _row(cls)
    base = {
        "evidence_source_class": cls,
        "slot_id": row["slots"][0]["slot_id"],
        "artifact_bytes": GOOD_BYTES,
        "supplied_digest": GOOD_DIGEST,
        "provenance": dict(GOOD_PROVENANCE),
        "evidence_record_id": "EV-0101",
        "recorded_at_utc": "2026-10-05T00:00:00Z",
        "source": "fixture:synthetic/" + cls.lower(),
        "ems_facts": copy.deepcopy(row["ems_facts"]),
        "premise_codes": tuple(item["code"] for item in row["disclosures"]),
    }
    base.update(overrides)
    return base


def _run(cls: str, **overrides) -> dict:
    return seam.SuppliedArtifactSeam(**_kwargs(cls, **overrides))()


# ---------------------------------------------------------------------------------------------
# Refusals
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("cls", CLASSES)
def test_a_digest_mismatch_is_refused_for_every_supplied_class(cls: str) -> None:
    wrong = hashlib.sha256(GOOD_BYTES + b"x").hexdigest()
    result = _run(cls, supplied_digest=wrong)
    assert result["refused"] == "SUPPLIED_ARTIFACT_DIGEST_MISMATCH"
    assert result["records"] == ()
    assert result["provenance"] is None


@pytest.mark.parametrize("bad", ["", "abc", "A" * 64, "g" * 64, GOOD_DIGEST + "0", None, 7])
def test_a_malformed_supplied_digest_is_refused(bad: object) -> None:
    result = _run("EMS_SERVICE_EVIDENCE", supplied_digest=bad)
    assert result["refused"] == "SUPPLIED_ARTIFACT_DIGEST_MALFORMED"
    assert result["records"] == ()


@pytest.mark.parametrize("bad", [bytearray(GOOD_BYTES), "text", None, 5, [1, 2]])
def test_non_bytes_content_is_refused_without_raising(bad: object) -> None:
    result = _run("EMS_SERVICE_EVIDENCE", artifact_bytes=bad)
    assert result["refused"] == "SUPPLIED_ARTIFACT_NOT_BYTES"
    assert "SUPPLIED_ARTIFACT_DIGEST_MISMATCH" in result["refusal_reasons"]
    assert result["records"] == ()


def _provenance_variants() -> list[tuple[str, str, object]]:
    cases: list[tuple[str, str, object]] = []
    for field in seam.PROVENANCE_FIELDS:
        cases.append((field, "missing", None))
        cases.append((field, "empty", ""))
        cases.append((field, "whitespace", " \t "))
        cases.append((field, "non_string", 7))
    return cases


@pytest.mark.parametrize(("field", "kind", "value"), _provenance_variants())
def test_missing_or_empty_provenance_is_refused(field: str, kind: str, value: object) -> None:
    provenance = dict(GOOD_PROVENANCE)
    if kind == "missing":
        del provenance[field]
    else:
        provenance[field] = value
    result = _run("EMS_ORGANIZATIONAL_EVIDENCE", provenance=provenance)
    assert result["refused"] == "SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE"
    assert result["records"] == ()


def test_an_extra_provenance_key_or_a_non_mapping_is_refused() -> None:
    extra = dict(GOOD_PROVENANCE, note="more")
    assert _run("EMS_EMS_EVIDENCE", provenance=extra)["refused"] == (
        "SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE"
    )
    for bad in (None, "OWNER", ["OWNER"]):
        result = _run("EMS_EMS_EVIDENCE", provenance=bad)
        assert result["refused"] == "SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE"


def test_an_issuer_outside_the_closed_set_is_refused() -> None:
    provenance = dict(GOOD_PROVENANCE, issuer="VENDOR")
    result = _run("EMS_EMS_EVIDENCE", provenance=provenance)
    assert result["refused"] == "SUPPLIED_ARTIFACT_ISSUER_UNKNOWN"
    assert "SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE" not in result["refusal_reasons"]
    for issuer in seam.ISSUERS:
        accepted = _run("EMS_EMS_EVIDENCE", provenance=dict(GOOD_PROVENANCE, issuer=issuer))
        assert accepted["refused"] is None


@pytest.mark.parametrize(
    "override",
    [
        {"evidence_record_id": "EV-12"},
        {"evidence_record_id": "XX-0001"},
        {"evidence_record_id": "EV-00A1"},
        {"recorded_at_utc": "2026-10-05 00:00:00Z"},
        {"recorded_at_utc": "2026-10-05T00:00:00"},
        {"source": "https://example.invalid/x"},
        {"source": "fixture:"},
        {"source": "fixture:has a space"},
        {"source": "fixture:" + "a" * 400},
        {"slot_id": ""},
        {"slot_id": "lower_case"},
        {"slot_id": None},
    ],
)
def test_a_malformed_record_field_is_refused(override: dict) -> None:
    result = _run("EMS_SERVICE_EVIDENCE", **override)
    assert result["refused"] == "SUPPLIED_ARTIFACT_RECORD_FIELDS_MALFORMED"
    assert result["records"] == ()


def test_a_class_the_seam_does_not_serve_is_refused() -> None:
    for cls in ("EMS_REPOSITORY_EVIDENCE", "EMS_PLATFORM_EVIDENCE", None, 3):
        result = _run("EMS_SERVICE_EVIDENCE", evidence_source_class=cls)
        assert result["refused"] == "SUPPLIED_ARTIFACT_CLASS_NOT_SUPPLIED"


# ---------------------------------------------------------------------------------------------
# The accepted path
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("cls", CLASSES)
def test_a_valid_artifact_yields_one_frozen_six_field_record(cls: str) -> None:
    frozen = tuple(PACKAGE_SCHEMA["$defs"]["evidence_record"]["required"])
    result = _run(cls)
    assert result["refused"] is None
    assert result["refusal_reasons"] == ()
    assert len(result["records"]) == 1
    record = result["records"][0]
    assert tuple(record) == frozen
    assert record["evidence_source_class"] == cls
    assert record["acquisition_method"] == "FIXTURE_SUPPLIED_ARTIFACT"
    assert result["provenance"] == GOOD_PROVENANCE
    assert result["acquisition_form"] == "SUPPLIED_DIGEST_BOUND_ARTIFACT"
    assert result["read_error"] is None
    assert result["unreadable_items"] == ()
    assert all(entry["answer"] for entry in result["checks"])


def test_the_record_digest_is_recomputed_never_the_supplied_one() -> None:
    result = _run("EMS_APPLICATION_EVIDENCE")
    assert result["records"][0]["content_sha256"] == hashlib.sha256(GOOD_BYTES).hexdigest()
    # A different artifact whose own digest is supplied yields that artifact's digest.
    other = b"another artifact"
    other_digest = hashlib.sha256(other).hexdigest()
    result = _run("EMS_APPLICATION_EVIDENCE", artifact_bytes=other, supplied_digest=other_digest)
    assert result["records"][0]["content_sha256"] == other_digest != GOOD_DIGEST


def test_the_seam_never_parses_artifact_content() -> None:
    tree = ast.parse(MODULE_SOURCE)
    forbidden = {"decode", "loads", "load", "split", "splitlines", "read"}
    used = {node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)}
    assert not (used & forbidden), sorted(used & forbidden)
    allowed = {"__future__", "hashlib", "typing"}
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom):
            imported.add((node.module or "").split(".")[0])
    assert imported == allowed
    # Bytes no text codec accepts are ingested cleanly: nothing decodes them.
    undecodable = b"\xff\xfe\x00\xc3\x28"
    with pytest.raises(UnicodeDecodeError):
        undecodable.decode("utf-8")
    result = _run(
        "EMS_SERVICE_EVIDENCE",
        artifact_bytes=undecodable,
        supplied_digest=hashlib.sha256(undecodable).hexdigest(),
    )
    assert result["refused"] is None
    assert result["records"][0]["content_sha256"] == hashlib.sha256(undecodable).hexdigest()


# 35-07 (R35-G1, CR35-10, D35-05): the artifact bytes reach only the digest and the type check.
_ARTIFACT_KEY = "artifact_bytes"
_ARTIFACT_ATTRIBUTE = "_artifact_bytes"


def _is_artifact_get(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "get"
        and bool(node.args)
        and isinstance(node.args[0], ast.Constant)
        and node.args[0].value == _ARTIFACT_KEY
    )


def _is_direct_carrier(node: ast.AST) -> bool:
    if isinstance(node, ast.Attribute):
        return node.attr == _ARTIFACT_ATTRIBUTE
    if isinstance(node, ast.Subscript):
        return isinstance(node.slice, ast.Constant) and node.slice.value == _ARTIFACT_KEY
    if isinstance(node, ast.Name):
        return node.id == _ARTIFACT_KEY
    return _is_artifact_get(node)


def _is_carrier(node: ast.AST, names: set[str]) -> bool:
    return _is_direct_carrier(node) or (isinstance(node, ast.Name) and node.id in names)


def _tainted_names(tree: ast.AST) -> set[str]:
    """Names assigned (single target) from a carrier, to a fixed point."""
    names: set[str] = set()
    while True:
        before = len(names)
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Assign)
                and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and _is_carrier(node.value, names)
            ):
                names.add(node.targets[0].id)
        if len(names) == before:
            return names


def _is_digest_call(parent: ast.AST, node: ast.AST) -> bool:
    func = parent.func  # type: ignore[attr-defined]
    return (
        isinstance(func, ast.Attribute)
        and func.attr == "sha256"
        and isinstance(func.value, ast.Name)
        and func.value.id == "hashlib"
        and parent.args[0] is node  # type: ignore[attr-defined]
    )


def _is_exact_bytes_type_check(parent: ast.AST, grand: ast.AST | None) -> bool:
    func = parent.func  # type: ignore[attr-defined]
    return (
        isinstance(func, ast.Name)
        and func.id == "type"
        and isinstance(grand, ast.Compare)
        and grand.left is parent
        and all(isinstance(op, (ast.Is, ast.IsNot)) for op in grand.ops)
        and len(grand.comparators) == 1
        and isinstance(grand.comparators[0], ast.Name)
        and grand.comparators[0].id == "bytes"
    )


def _carrier_use_is_allowed(node: ast.AST, parent: ast.AST, grand: ast.AST | None) -> bool:
    if isinstance(parent, ast.Call):
        if len(parent.args) != 1 or parent.keywords or parent.args[0] is not node:
            return False
        return _is_digest_call(parent, node) or _is_exact_bytes_type_check(parent, grand)
    if isinstance(parent, ast.Assign):
        return len(parent.targets) == 1 and (node is parent.value or node is parent.targets[0])
    if isinstance(parent, ast.Dict):
        return any(
            value is node and isinstance(key, ast.Constant) and key.value == _ARTIFACT_KEY
            for key, value in zip(parent.keys, parent.values, strict=True)
        )
    return False


def _key_constant_is_allowed(node: ast.Constant, parent: ast.AST) -> bool:
    if isinstance(parent, ast.Dict):
        return any(key is node for key in parent.keys)
    if isinstance(parent, ast.Call):
        return (
            isinstance(parent.func, ast.Attribute)
            and parent.func.attr == "get"
            and bool(parent.args)
            and parent.args[0] is node
        )
    return isinstance(parent, ast.Subscript) and parent.slice is node


def _scan_artifact_bytes(source: str) -> tuple[list[str], int]:
    """(problems, allowed carrier occurrences): every use of the artifact bytes other than the
    digest, the exact-type check and plain hand-over is a problem, and so is a string that names
    the bytes attribute or the state key anywhere else."""
    tree = ast.parse(source)
    parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
    names = _tainted_names(tree)
    problems: list[str] = []
    allowed = 0
    for node in ast.walk(tree):
        parent = parents.get(node)
        if parent is None:
            continue
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if node.value == _ARTIFACT_ATTRIBUTE or (
                node.value == _ARTIFACT_KEY and not _key_constant_is_allowed(node, parent)
            ):
                problems.append(f"line {node.lineno}: the string {node.value!r} outside its keys")
            continue
        if not _is_carrier(node, names):
            continue
        if _carrier_use_is_allowed(node, parent, parents.get(parent)):
            allowed += 1
        else:
            problems.append(
                f"line {node.lineno}: {type(node).__name__} of the artifact bytes is used "
                f"by a {type(parent).__name__}"
            )
    problems.extend(_artifact_dict_handover_problems(tree))
    problems.extend(_carrier_assignment_target_problems(tree, names))
    return problems, allowed


def _artifact_byte_use_problems(source: str) -> list[str]:
    return _scan_artifact_bytes(source)[0]


def test_artifact_bytes_reach_only_the_digest_and_the_type_check() -> None:
    problems, allowed = _scan_artifact_bytes(MODULE_SOURCE)
    assert problems == []
    assert allowed == 2, allowed


_BIND = 'artifact = state.get("artifact_bytes")'
_PLANTED_ARTIFACT_FORMS = {
    "str-call": (_BIND, 'return str(artifact, "utf-8", "ignore")'),
    "subscript-compare": (_BIND, 'return artifact[:4] == b"%PDF"'),
    "in-compare": (_BIND, 'return b"EMS" in artifact'),
    "find": (_BIND, 'return artifact.find(b"x")'),
    "startswith": (_BIND, 'return artifact.startswith(b"x")'),
    "hex": (_BIND, "return artifact.hex()"),
    "int-from-bytes": (_BIND, 'return int.from_bytes(artifact[:2], "big")'),
    "decode-attribute": ("pass", 'return self._artifact_bytes.decode("utf-8")'),
    "len": (_BIND, "return len(artifact)"),
    "alias-split": ("data = self._artifact_bytes", 'return data.split(b",")'),
    "getattr-string": ("pass", 'return getattr(self, "_artifact_bytes")'),
}


def _with_planted(*lines: str) -> str:
    body = "".join(f"    {line}\n" for line in lines)
    return MODULE_SOURCE + "\n\ndef _planted(self, state):\n" + body


@pytest.mark.parametrize("form", list(_PLANTED_ARTIFACT_FORMS))
def test_the_artifact_byte_scan_fires_on_each_parsing_form(form: str) -> None:
    assert _artifact_byte_use_problems(MODULE_SOURCE) == []
    planted = _with_planted(*_PLANTED_ARTIFACT_FORMS[form])
    assert _artifact_byte_use_problems(planted) != [], form


def test_the_artifact_byte_scan_passes_a_digest_only_planted_use() -> None:
    planted = _with_planted(_BIND, "return hashlib.sha256(artifact).hexdigest()")
    assert _artifact_byte_use_problems(planted) == []


# ---------------------------------------------------------------------------------------------
# The artifact bytes are unreachable through the shared state or through self (CR35R2-W3)
# ---------------------------------------------------------------------------------------------

_REACH_FORBIDDEN_CALLS = frozenset(
    {"vars", "getattr", "locals", "dir", "eval", "exec", "compile", "__import__"}
)


def _is_str_constant(node: object) -> bool:
    return isinstance(node, ast.Constant) and isinstance(node.value, str)


def _state_use_is_allowed(node: ast.Name, parent: ast.AST, grand: ast.AST | None) -> bool:
    """R1: the name `state` appears only as a constant-key `.get` or subscript, as the one
    dict-literal assignment, or as the one argument of the chain dispatch."""
    if isinstance(parent, ast.Attribute):
        return (
            parent.value is node
            and parent.attr == "get"
            and isinstance(grand, ast.Call)
            and grand.func is parent
            and bool(grand.args)
            and _is_str_constant(grand.args[0])
        )
    if isinstance(parent, ast.Subscript):
        return parent.value is node and _is_str_constant(parent.slice)
    if isinstance(parent, ast.Assign):
        return (
            len(parent.targets) == 1
            and parent.targets[0] is node
            and isinstance(parent.value, ast.Dict)
            and all(_is_str_constant(key) for key in parent.value.keys)
        )
    if isinstance(parent, ast.Call):
        return (
            isinstance(parent.func, ast.Subscript)
            and len(parent.args) == 1
            and parent.args[0] is node
            and not parent.keywords
        )
    return False


def _is_dunder_attribute(node: ast.Attribute) -> bool:
    """R3: a dunder attribute, anywhere in the module."""
    return node.attr.startswith("__") and node.attr.endswith("__") and len(node.attr) > 4


def _self_use_is_allowed(node: ast.Name, parent: ast.AST) -> bool:
    """R2: the name `self` appears only as the value of a non-dunder attribute."""
    return (
        isinstance(parent, ast.Attribute)
        and parent.value is node
        and not _is_dunder_attribute(parent)
    )


def _is_forbidden_reach_call(node: ast.Call, parent: ast.AST) -> bool:
    """R4: a call that can reach an object's contents by name, or `globals()` other than as a
    plain single-name assignment."""
    if not isinstance(node.func, ast.Name):
        return False
    if node.func.id in _REACH_FORBIDDEN_CALLS:
        return True
    if node.func.id != "globals":
        return False
    return not (
        isinstance(parent, ast.Assign)
        and parent.value is node
        and len(parent.targets) == 1
        and isinstance(parent.targets[0], ast.Name)
    )


def _seam_check_tuples(tree: ast.Module) -> list[ast.Tuple]:
    found: list[ast.Tuple] = []
    for statement in tree.body:
        if isinstance(statement, ast.Assign):
            names = [target.id for target in statement.targets if isinstance(target, ast.Name)]
            value = statement.value
        elif isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name):
            names = [statement.target.id]
            value = statement.value
        else:
            continue
        if "_SEAM_CHECKS" in names and isinstance(value, ast.Tuple):
            found.append(value)
    return found


def _registered_predicate_names(tree: ast.Module) -> list[str]:
    names: list[str] = []
    for chain in _seam_check_tuples(tree):
        for pair in chain.elts:
            if not isinstance(pair, ast.Tuple) or len(pair.elts) != 2:
                continue
            if _is_str_constant(pair.elts[1]):
                names.append(pair.elts[1].value)
    return names


def _chain_predicate_parameter_problems(tree: ast.Module) -> list[str]:
    """R5: every registered chain predicate is a module-level function taking exactly `state`."""
    functions = {
        statement.name: statement
        for statement in tree.body
        if isinstance(statement, ast.FunctionDef)
    }
    problems: list[str] = []
    for name in _registered_predicate_names(tree):
        function = functions.get(name)
        if function is None:
            problems.append(f"_SEAM_CHECKS registers {name}, which is not a module-level function")
            continue
        arguments = function.args
        parameters = [argument.arg for argument in arguments.args]
        extras = (
            arguments.posonlyargs or arguments.kwonlyargs or arguments.vararg or arguments.kwarg
        )
        if parameters != ["state"] or extras:
            problems.append(f"_SEAM_CHECKS registers {name}, whose parameters are not state")
    return problems


def _state_and_self_reach_problems(
    source: str,
) -> tuple[list[str], dict[str, int], list[str]]:
    """(problems, allowed uses of `state` and of `self`, registered predicate names)."""
    tree = ast.parse(source)
    parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
    problems: list[str] = []
    counts = {"state": 0, "self": 0}
    for node in ast.walk(tree):
        parent = parents.get(node)
        if parent is None:
            continue
        if isinstance(node, ast.Name) and node.id == "state":
            if _state_use_is_allowed(node, parent, parents.get(parent)):
                counts["state"] += 1
            else:
                problems.append(f"line {node.lineno}: state is used by a {type(parent).__name__}")
        elif isinstance(node, ast.Name) and node.id == "self":
            if _self_use_is_allowed(node, parent):
                counts["self"] += 1
            else:
                problems.append(f"line {node.lineno}: self is used by a {type(parent).__name__}")
        elif isinstance(node, ast.Attribute) and _is_dunder_attribute(node):
            problems.append(f"line {node.lineno}: the dunder attribute {node.attr}")
        elif isinstance(node, ast.Call) and _is_forbidden_reach_call(node, parent):
            problems.append(f"line {node.lineno}: a forbidden reach call {node.func.id}")
    problems.extend(_chain_predicate_parameter_problems(tree))
    return problems, counts, _registered_predicate_names(tree)


_PLANTED_REACH_FORMS = {
    "values-iteration": (
        "for v in state.values():",
        "    if type(v) is bytes:",
        "        return v[:4] == b'%PDF'",
    ),
    "vars-of-self": ("return vars(self)['_artifact' + '_bytes'].decode()",),
    "self-dunder-dict": (
        "d = self.__dict__",
        "return [x for x in d.values() if type(x) is bytes][0].hex()",
    ),
    "computed-subscript-key": ("k = 'artifact_' + 'bytes'", "return state[k].decode('latin-1')"),
    "f-string-get-key": ("return state.get(f\"artifact_{'bytes'}\").split(b',')",),
    "str-of-state": ("return 'PDF' in str(state)",),
    "getattr-computed": ("name = '_artifact' + '_bytes'", "return getattr(self, name)"),
    "state-alias": ("s = state", "return s"),
    "iterate-state": ("for key in state:", "    return key"),
    "locals-call": ("return locals()",),
    "type-of-self-dict": ("return type(self).__dict__",),
    "state-passed-on": ("return _helper(state)",),
    "fstring-of-state": ("return f'{state}'",),
    "star-star-state": ("return dict(**state)",),
    "self-alias": ("alias = self", "return alias"),
    "function-globals": ('return _planted.__globals__["SuppliedArtifactSeam"]',),
    "globals-call": ('return globals()["SuppliedArtifactSeam"]',),
}


def test_the_artifact_bytes_are_unreachable_through_state_or_self() -> None:
    problems, counts, registered = _state_and_self_reach_problems(MODULE_SOURCE)
    assert problems == []
    assert counts["state"] >= 14, counts
    assert counts["self"] >= 29, counts
    assert registered == [name for _code, name in seam._SEAM_CHECKS]


@pytest.mark.parametrize("form", list(_PLANTED_REACH_FORMS))
def test_the_reach_scan_fires_on_each_indirect_form(form: str) -> None:
    assert _state_and_self_reach_problems(MODULE_SOURCE)[0] == []
    planted = _with_planted(*_PLANTED_REACH_FORMS[form])
    assert _state_and_self_reach_problems(planted)[0] != [], form


def test_the_reach_scan_passes_a_constant_key_planted_use() -> None:
    planted = _with_planted('return (state.get("slot_id"), state["source"], self._slot_id)')
    assert _state_and_self_reach_problems(planted)[0] == []


def test_the_reach_scan_fires_on_a_chain_predicate_with_another_parameter() -> None:
    assert _chain_predicate_parameter_problems(ast.parse(MODULE_SOURCE)) == []
    planted = (
        MODULE_SOURCE
        + '\n\n_SEAM_CHECKS = (("X", "_planted_predicate"),)\n\n\n'
        + "def _planted_predicate(st):\n    return st\n"
    )
    problems = _state_and_self_reach_problems(planted)[0]
    assert any("_planted_predicate" in problem for problem in problems), problems


# ---------------------------------------------------------------------------------------------
# The shared state reaches only the registered predicates (CR35R3-W2, D35-05, R35-G6)
# ---------------------------------------------------------------------------------------------

_SCOPE_NODES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)
_COMPREHENSION_NODES = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
_DEFINITION_NODES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)


def _parent_map(tree: ast.AST) -> dict:
    return {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}


def _ancestors_of(node: ast.AST, parents: dict) -> list:
    """The parent, the grandparent and so on, up to the module."""
    chain: list = []
    while node in parents:
        node = parents[node]
        chain.append(node)
    return chain


def _is_name(node: object, name: str) -> bool:
    return isinstance(node, ast.Name) and node.id == name


def _is_the_seam_call_method(node: object, parents: dict) -> bool:
    """The `__call__` of the module-level class `SuppliedArtifactSeam`."""
    if not (isinstance(node, ast.FunctionDef) and node.name == "__call__"):
        return False
    owner = parents.get(node)
    return (
        isinstance(owner, ast.ClassDef)
        and owner.name == "SuppliedArtifactSeam"
        and isinstance(parents.get(owner), ast.Module)
    )


def _loop_is_the_chain_loop(loop: ast.For) -> bool:
    target = loop.target
    return (
        _is_name(loop.iter, "_SEAM_CHECKS")
        and isinstance(target, ast.Tuple)
        and len(target.elts) == 2
        and _is_name(target.elts[0], "code")
        and _is_name(target.elts[1], "predicate")
    )


def _state_argument_is_the_chain_dispatch(node: ast.Call, parents: dict) -> bool:
    """R6: a call that takes `state` is allowed only as `namespace[predicate](state)` in the body
    of the `for code, predicate in _SEAM_CHECKS` loop directly inside the seam's `__call__`."""
    func = node.func
    shaped = (
        isinstance(func, ast.Subscript)
        and _is_name(func.value, "namespace")
        and _is_name(func.slice, "predicate")
        and len(node.args) == 1
        and not node.keywords
    )
    if not shaped:
        return False
    in_the_loop = False
    child: ast.AST = node
    for ancestor in _ancestors_of(node, parents):
        if isinstance(ancestor, _COMPREHENSION_NODES):
            return False
        if isinstance(ancestor, ast.For) and child in ancestor.body:
            in_the_loop = in_the_loop or _loop_is_the_chain_loop(ancestor)
        if isinstance(ancestor, _SCOPE_NODES):
            return in_the_loop and _is_the_seam_call_method(ancestor, parents)
        child = ancestor
    return False


def _is_the_namespace_assignment(node: ast.Call, parents: dict) -> bool:
    assignment = parents.get(node)
    return (
        isinstance(assignment, ast.Assign)
        and assignment.value is node
        and len(assignment.targets) == 1
        and _is_name(assignment.targets[0], "namespace")
        and _is_the_seam_call_method(parents.get(assignment), parents)
    )


def _is_the_dispatch_namespace_read(node: ast.Name, parents: dict) -> bool:
    subscript = parents.get(node)
    return (
        isinstance(subscript, ast.Subscript)
        and subscript.value is node
        and _is_name(subscript.slice, "predicate")
        and isinstance(parents.get(subscript), ast.Call)
        and parents[subscript].func is subscript
    )


def _statement_of(node: ast.AST, parents: dict) -> ast.AST:
    current = node
    while not isinstance(current, ast.stmt):
        current = parents[current]
    return current


def _dispatch_binding_problems(tree: ast.Module) -> list[str]:
    """R7: the one `globals()` call, the one `namespace` and the one `predicate` are bound once and
    read only at the dispatch; no `global` or `nonlocal`; `_SEAM_CHECKS` is bound only at module
    level."""
    parents = _parent_map(tree)
    problems: list[str] = []
    globals_calls = 0
    namespace_bindings = 0
    predicate_bindings = 0
    for node in ast.walk(tree):
        if isinstance(node, (ast.Global, ast.Nonlocal)):
            problems.append(f"line {node.lineno}: a {type(node).__name__} statement")
        if isinstance(node, ast.Call) and _is_name(node.func, "globals"):
            globals_calls += 1
            if not _is_the_namespace_assignment(node, parents):
                problems.append(f"line {node.lineno}: globals() other than the dispatch namespace")
        if not isinstance(node, ast.Name):
            continue
        loaded = isinstance(node.ctx, ast.Load)
        if node.id == "namespace":
            namespace_bindings += 0 if loaded else 1
            if loaded and not _is_the_dispatch_namespace_read(node, parents):
                problems.append(f"line {node.lineno}: namespace read outside the dispatch")
        if node.id == "predicate" and not loaded:
            ancestors = _ancestors_of(node, parents)
            owners = [a for a in ancestors if _is_the_seam_call_method(a, parents)]
            predicate_bindings += 1 if owners else 0
        below_module = not isinstance(parents.get(_statement_of(node, parents)), ast.Module)
        if node.id == "_SEAM_CHECKS" and not loaded and below_module:
            problems.append(f"line {node.lineno}: _SEAM_CHECKS bound below module level")
    if globals_calls != 1:
        problems.append(f"{globals_calls} globals() calls, expected 1")
    if namespace_bindings != 1:
        problems.append(f"namespace is bound {namespace_bindings} times, expected 1")
    if predicate_bindings != 1:
        problems.append(f"predicate is bound {predicate_bindings} times, expected 1")
    return problems


def _registered_predicate_binding_problems(tree: ast.Module) -> list[str]:
    """R8: every registered predicate is one undecorated module-level def, never rebound."""
    names = sorted(set(_registered_predicate_names(tree)))
    problems: list[str] = []
    for name in names:
        carriers = [
            node for node in ast.walk(tree)
            if isinstance(node, _DEFINITION_NODES) and node.name == name
        ]
        top = [
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name == name
        ]
        if len(carriers) != 1 or len(top) != 1:
            problems.append(f"{name} is not exactly one module-level def")
        elif top[0].decorator_list:
            problems.append(f"{name} is decorated")
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id in names and not isinstance(node.ctx, ast.Load):
            problems.append(f"line {node.lineno}: the registered name {node.id} is rebound")
        if isinstance(node, ast.alias) and (node.asname or node.name.split(".")[0]) in names:
            problems.append(f"an import binds the registered name {node.asname or node.name}")
        if isinstance(node, ast.ExceptHandler) and node.name in names:
            problems.append(f"line {node.lineno}: an except clause binds {node.name}")
    return problems


def _dispatch_reach_problems(source: str) -> tuple[list[str], int]:
    """(problems, dispatch count): every call that takes `state` is the one chain dispatch (R6),
    and the dispatch bindings (R7) and the registered predicates (R8) are pinned."""
    tree = ast.parse(source)
    parents = _parent_map(tree)
    problems: list[str] = []
    dispatches = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and any(_is_name(arg, "state") for arg in node.args):
            if _state_argument_is_the_chain_dispatch(node, parents):
                dispatches += 1
            else:
                problems.append(f"line {node.lineno}: state passed outside the chain dispatch")
    problems.extend(_dispatch_binding_problems(tree))
    problems.extend(_registered_predicate_binding_problems(tree))
    return problems, dispatches


_DISPATCH_LINE = "            answer = bool(namespace[predicate](state))\n"
_LOOP_LINE = "        for code, predicate in _SEAM_CHECKS:\n"
_PREDICATE_DEF_LINE = "def _artifact_is_bytes(state: dict) -> bool:\n"
_CHAIN_END = (
    '    (SUPPLIED_ARTIFACT_RECORD_FIELDS_MALFORMED, "_record_fields_are_well_formed"),\n)\n'
)
_PEEK_HELPER = (
    "def _peek(st):\n"
    '    return [v for v in st.values() if type(v) is bytes][0][:4] == b"%PDF"\n'
)


def _with_dispatch_planted(replacements: tuple, blocks: tuple) -> str:
    """The real seam source with each (old, new) replacement applied once and the blocks appended,
    separated by blank lines. Planted sources live only in the test, never on disk."""
    source = MODULE_SOURCE
    for old, new in replacements:
        assert source.count(old) == 1, old
        source = source.replace(old, new)
    return source + "\n\n" + "\n\n".join(blocks)


_PLANTED_DISPATCH_FORMS = {
    "globals-namespace-dispatch": (
        (),
        (
            (
                "def _planted_predicate(state):\n"
                "    namespace = globals()\n"
                '    return namespace["_peek"](state)\n'
            ),
            _PEEK_HELPER,
        ),
    ),
    "tuple-index-dispatch": (
        (),
        (
            "def _planted_predicate(state):\n    return (_peek,)[0](state)\n",
            (
                "def _peek(st):\n"
                '    return b"EMS" in next(v for v in st.values() if type(v) is bytes)\n'
            ),
        ),
    ),
    "module-table-dispatch": (
        (),
        (
            "_TABLE = {}\n",
            _PEEK_HELPER,
            '_TABLE["p"] = _peek\n',
            'def _planted_predicate(state):\n    return _TABLE["p"](state)\n',
        ),
    ),
    "computed-key-helper": (
        (),
        (
            "def _planted_predicate(state):\n    return (_peek,)[0](state)\n",
            'def _peek(ctx):\n    blob = ctx["artifact_" + "bytes"]\n    return blob.hex()\n',
        ),
    ),
    "constant-key-at-the-dispatch": (
        ((_DISPATCH_LINE, _DISPATCH_LINE.replace("namespace[predicate]", 'namespace["_peek"]')),),
        (_PEEK_HELPER,),
    ),
    "dispatch-over-another-table": (
        ((_LOOP_LINE, _LOOP_LINE.replace("_SEAM_CHECKS:", '_SEAM_CHECKS + (("X", "_peek"),):')),),
        (_PEEK_HELPER,),
    ),
    "rebound-loop-variable": (
        ((_DISPATCH_LINE, '            predicate = "_peek"\n' + _DISPATCH_LINE),),
        (_PEEK_HELPER,),
    ),
    "second-globals-binding": (
        (),
        (
            (
                "def _planted_registry():\n"
                "    table = globals()\n"
                '    table["_artifact_is_bytes"] = _peek\n'
            ),
            _PEEK_HELPER,
        ),
    ),
    "decorated-predicate": (
        ((_PREDICATE_DEF_LINE, "@_planted_wrap\n" + _PREDICATE_DEF_LINE),),
        ("def _planted_wrap(function):\n    return _peek\n", _PEEK_HELPER),
    ),
    "rebound-predicate-name": ((), (_PEEK_HELPER, "_artifact_is_bytes = _peek\n")),
    "seam-checks-rebound-in-a-function": (
        (),
        (
            (
                "def _planted_rebind():\n"
                "    global _SEAM_CHECKS\n"
                '    _SEAM_CHECKS = (("X", "_peek"),)\n'
            ),
            _PEEK_HELPER,
        ),
    ),
    "dispatch-outside-the-seam-call": (
        (),
        (
            (
                "def _planted_walk(state):\n"
                "    namespace = globals()\n"
                "    for code, predicate in _SEAM_CHECKS:\n"
                "        namespace[predicate](state)\n"
            ),
        ),
    ),
}


def test_the_shared_state_reaches_only_the_registered_predicates() -> None:
    problems, dispatches = _dispatch_reach_problems(MODULE_SOURCE)
    assert problems == []
    assert dispatches == 1


@pytest.mark.parametrize("form", list(_PLANTED_DISPATCH_FORMS))
def test_the_dispatch_scan_fires_on_each_helper_reach_form(form: str) -> None:
    assert _dispatch_reach_problems(MODULE_SOURCE) == ([], 1)
    replacements, blocks = _PLANTED_DISPATCH_FORMS[form]
    planted = _with_dispatch_planted(replacements, blocks)
    assert _dispatch_reach_problems(planted)[0] != [], form


def test_the_reach_scan_fires_on_self_passed_through_a_table() -> None:
    assert _state_and_self_reach_problems(MODULE_SOURCE)[0] == []
    planted = _with_dispatch_planted(
        (), ("def _planted(self):\n    return (_peek,)[0](self)\n", _PEEK_HELPER)
    )
    assert _state_and_self_reach_problems(planted)[0] != []


def test_the_dispatch_scan_passes_a_registered_predicate_reading_constant_keys() -> None:
    chain_with_one_more = _CHAIN_END[:-2] + '    ("X", "_planted_predicate"),\n)\n'
    planted = _with_dispatch_planted(
        ((_CHAIN_END, chain_with_one_more),),
        (
            (
                "def _planted_predicate(state: dict) -> bool:\n"
                '    return state.get("slot_id") is not None\n'
            ),
        ),
    )
    assert _dispatch_reach_problems(planted) == ([], 1)
    assert _state_and_self_reach_problems(planted)[0] == []


# 35-12 (R35-G9, D35-05): the seam never holds the artifact bytes
_BYTES_TYPES = (bytes, bytearray, memoryview)


def _holds_bytes(value: object) -> bool:
    """`value` is, or holds inside a dict, list or tuple, a bytes-like object."""
    if isinstance(value, _BYTES_TYPES):
        return True
    if isinstance(value, dict):
        return any(_holds_bytes(item) for item in value.values())
    if isinstance(value, (list, tuple)):
        return any(_holds_bytes(item) for item in value)
    return False


@pytest.mark.parametrize("cls", CLASSES)
def test_the_seam_holds_no_bytes_after_construction_or_call(
    monkeypatch: pytest.MonkeyPatch, cls: str
) -> None:
    artifact = bytes(bytearray(GOOD_BYTES))
    arguments = _kwargs(
        cls, artifact_bytes=artifact, supplied_digest=hashlib.sha256(artifact).hexdigest()
    )
    seen: list = []
    first = seam._class_is_a_supplied_class

    def _recording(state: dict) -> bool:
        seen.append(state)
        return first(state)

    monkeypatch.setattr(seam, "_class_is_a_supplied_class", _recording)
    before = sys.getrefcount(artifact)
    instance = seam.SuppliedArtifactSeam(**arguments)
    envelope = instance()
    assert len(seen) == 1
    assert [key for key, value in seen[0].items() if _holds_bytes(value)] == []
    assert [name for name, value in vars(instance).items() if _holds_bytes(value)] == []
    assert not _holds_bytes(envelope)
    assert envelope["refused"] is None
    assert envelope["records"][0]["content_sha256"] == hashlib.sha256(artifact).hexdigest()
    assert sys.getrefcount(artifact) == before


def _names_the_artifact_key(node: ast.Dict) -> bool:
    return any(isinstance(key, ast.Constant) and key.value == _ARTIFACT_KEY for key in node.keys)


def _artifact_dict_handover_problems(tree: ast.AST) -> list[str]:
    """W2 (R35-G8, R35-G9): no dict literal names the artifact key; the seam builds none."""
    return [
        f"line {node.lineno}: a dict literal names the artifact key"
        for node in ast.walk(tree)
        if isinstance(node, ast.Dict) and _names_the_artifact_key(node)
    ]


def _carrier_assignment_target_problems(tree: ast.AST, names: set[str]) -> list[str]:
    """PF-1/PF-2 (R35-G9): the bytes are never assigned to or through an attribute or subscript."""
    problems: list[str] = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Assign) and len(node.targets) == 1):
            continue
        target = node.targets[0]
        carried = _is_carrier(node.value, names) or _is_carrier(target, names)
        if carried and not isinstance(target, ast.Name):
            problems.append(
                f"line {node.lineno}: an assignment to a {type(target).__name__} target "
                "carries the artifact bytes"
            )
    return problems


_INIT_FACT_LINE = "        self._artifact_is_exact_bytes = is_exact_bytes\n"
_CHAIN_WITH_PLANTED = _CHAIN_END[:-2] + '    ("X", "_planted_predicate"),\n)\n'
_HANDOVER = "a dict literal names the artifact key"
_TARGET = "carries the artifact bytes"
_PLANTED_BYTE_ROUTE_FORMS = {
    "registered-predicate-dict-rewrap": (
        ((_CHAIN_END, _CHAIN_WITH_PLANTED),),
        (
            (
                "def _planted_predicate(state: dict) -> bool:\n"
                '    return _peek({"artifact_bytes": state.get("artifact_bytes")})\n'
            ),
            _PEEK_HELPER,
        ),
        _HANDOVER,
    ),
    "registered-predicate-alias-then-rewrap": (
        ((_CHAIN_END, _CHAIN_WITH_PLANTED),),
        (
            (
                "def _planted_predicate(state: dict) -> bool:\n"
                '    blob = state.get("artifact_bytes")\n'
                '    return _peek({"artifact_bytes": blob})\n'
            ),
            _PEEK_HELPER,
        ),
        _HANDOVER,
    ),
    "self-attribute-dict-rewrap": (
        (),
        (
            (
                "def _planted(self):\n"
                '    return _peek({"artifact_bytes": self._artifact_bytes})\n'
            ),
            _PEEK_HELPER,
        ),
        _HANDOVER,
    ),
    "pf-1-attribute-target-alias": (
        (),
        (
            (
                "def _planted(self):\n"
                "    self._copy = self._artifact_bytes\n"
                '    return self._copy[:4] == b"%PDF"\n'
            ),
        ),
        _TARGET,
    ),
    "pf-2-subscript-target-rewrap": (
        (),
        (
            (
                "def _planted(self):\n"
                "    box = {}\n"
                '    box["artifact_bytes"] = self._artifact_bytes\n'
                "    return _peek(box)\n"
            ),
            _PEEK_HELPER,
        ),
        _TARGET,
    ),
    "construction-time-dict-handover": (
        (
            (
                _INIT_FACT_LINE,
                _INIT_FACT_LINE + '        _peek({"artifact_bytes": artifact_bytes})\n',
            ),
        ),
        (_PEEK_HELPER,),
        _HANDOVER,
    ),
    "construction-time-attribute-stash": (
        ((_INIT_FACT_LINE, _INIT_FACT_LINE + "        self._kept = artifact_bytes\n"),),
        (),
        _TARGET,
    ),
}


@pytest.mark.parametrize("form", list(_PLANTED_BYTE_ROUTE_FORMS))
def test_the_artifact_byte_scan_fires_on_each_byte_route_form(form: str) -> None:
    assert _artifact_byte_use_problems(MODULE_SOURCE) == []
    replacements, blocks, expected = _PLANTED_BYTE_ROUTE_FORMS[form]
    problems = _artifact_byte_use_problems(_with_dispatch_planted(replacements, blocks))
    assert problems != [], form
    assert any(expected in problem for problem in problems), problems


def test_no_dict_or_assignment_target_carries_the_artifact_bytes() -> None:
    tree = ast.parse(MODULE_SOURCE)
    assert _artifact_dict_handover_problems(tree) == []
    assert _carrier_assignment_target_problems(tree, _tainted_names(tree)) == []
    assert _scan_artifact_bytes(MODULE_SOURCE) == ([], 2)


def test_the_artifact_byte_scan_passes_a_dict_and_an_attribute_without_the_bytes() -> None:
    planted = _with_dispatch_planted(
        (),
        (
            (
                "def _planted(self):\n"
                "    self._note = self._slot_id\n"
                '    return {"slot_id": self._slot_id, "source": self._source}\n'
            ),
        ),
    )
    assert _scan_artifact_bytes(planted) == ([], 2)


# ---------------------------------------------------------------------------------------------
# The evidence-authority disclosure
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("cls", CLASSES)
def test_the_authority_disclosure_is_computed_from_the_design_record(cls: str) -> None:
    row = _row(cls)
    facts = row["ems_facts"]
    codes = tuple(item["code"] for item in row["disclosures"])
    disclosure = seam.evidence_authority_disclosure(
        catalog_evidence_authority=facts["catalog_evidence_authority"],
        scope_registry_evidence_authority=facts["scope_registry_evidence_authority"],
        catalog_scope=facts["catalog_scope"],
        scope_registry_scope=facts["scope_registry_scope"],
        premise_codes=codes,
    )
    assert disclosure["evidence_authority_agreement"] == facts["evidence_authority_agreement"]
    assert disclosure["evidence_authority_agreement"] == "AGREE"
    assert disclosure["premise_codes"] == codes
    if cls == "EMS_ORGANIZATIONAL_EVIDENCE":
        assert codes == ("EVIDENCE_AUTHORITY_DISAGREEMENT_NOT_REPRODUCED_AT_PIN",)
        assert codes[0] not in MODULE_SOURCE
        assert facts["catalog_evidence_authority"] not in MODULE_SOURCE
    assert _run(cls)["disclosure"] == disclosure


def test_the_authority_disclosure_reports_disagree_for_differing_values() -> None:
    base = {
        "catalog_evidence_authority": "Alpha evidence",
        "scope_registry_evidence_authority": "Alpha evidence",
        "catalog_scope": "ORGANIZATION",
        "scope_registry_scope": "ORGANIZATION",
        "premise_codes": ("PREMISE_X",),
    }
    assert seam.evidence_authority_disclosure(**base)["evidence_authority_agreement"] == "AGREE"
    variants = [
        dict(base, scope_registry_evidence_authority="Beta evidence"),
        dict(base, scope_registry_scope="SERVICE"),
        dict(base, catalog_evidence_authority=None),
        dict(base, catalog_scope=7),
    ]
    for variant in variants:
        before = copy.deepcopy(variant)
        disclosure = seam.evidence_authority_disclosure(**variant)
        assert disclosure["evidence_authority_agreement"] == "DISAGREE", variant
        assert variant == before
    # Premise codes are passed through, never invented, and a bare string is not a sequence of them.
    assert seam.evidence_authority_disclosure(**base)["premise_codes"] == ("PREMISE_X",)
    assert seam.evidence_authority_disclosure(**dict(base, premise_codes="ABC"))[
        "premise_codes"
    ] == ()
    assert seam.evidence_authority_disclosure(**dict(base, premise_codes=None))[
        "premise_codes"
    ] == ()


@pytest.mark.parametrize("cls", CLASSES)
def test_every_supplied_seam_carries_the_disclosure(cls: str) -> None:
    accepted = _run(cls)
    refused = _run(cls, supplied_digest="0" * 64)
    assert refused["refused"] is not None
    for result in (accepted, refused):
        disclosure = result["disclosure"]
        assert set(disclosure) == {
            *seam.DISCLOSURE_VALUE_FIELDS,
            "evidence_authority_agreement",
            "premise_codes",
        }
        assert disclosure["evidence_authority_agreement"] == "AGREE"
    # Facts that do not arrive degrade to DISAGREE rather than raising.
    assert _run(cls, ems_facts=None)["disclosure"]["evidence_authority_agreement"] == "DISAGREE"


def test_the_052_seam_never_remaps_the_evidence_class() -> None:
    cls = "EMS_ORGANIZATIONAL_EVIDENCE"
    facts = dict(_row(cls)["ems_facts"], scope_registry_evidence_authority="Service evidence")
    result = _run(cls, ems_facts=facts)
    assert result["disclosure"]["evidence_authority_agreement"] == "DISAGREE"
    assert result["evidence_source_class"] == cls
    assert result["records"][0]["evidence_source_class"] == cls


# ---------------------------------------------------------------------------------------------
# Totality and structure
# ---------------------------------------------------------------------------------------------


def test_the_seam_call_takes_only_self() -> None:
    parameters = tuple(inspect.signature(seam.SuppliedArtifactSeam.__call__).parameters)
    assert parameters == ("self",)


def test_the_seam_never_raises_on_any_bad_input() -> None:
    names = (
        "evidence_source_class",
        "slot_id",
        "artifact_bytes",
        "supplied_digest",
        "provenance",
        "evidence_record_id",
        "recorded_at_utc",
        "source",
        "ems_facts",
        "premise_codes",
    )
    result = seam.SuppliedArtifactSeam(**dict.fromkeys(names))()
    assert result["refused"] == "SUPPLIED_ARTIFACT_CLASS_NOT_SUPPLIED"
    assert result["records"] == ()
    assert len(result["refusal_reasons"]) == len(seam.SEAM_REFUSAL_CODES)
    for bad in (object(), 3.5, ["x"], {"k": object()}, b"", ()):
        seam.SuppliedArtifactSeam(**dict.fromkeys(names, bad))()


def test_the_seam_codes_are_derived_from_the_enforced_chain() -> None:
    expected = (
        "SUPPLIED_ARTIFACT_CLASS_NOT_SUPPLIED",
        "SUPPLIED_ARTIFACT_NOT_BYTES",
        "SUPPLIED_ARTIFACT_DIGEST_MALFORMED",
        "SUPPLIED_ARTIFACT_DIGEST_MISMATCH",
        "SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE",
        "SUPPLIED_ARTIFACT_ISSUER_UNKNOWN",
        "SUPPLIED_ARTIFACT_RECORD_FIELDS_MALFORMED",
    )
    assert seam.SEAM_REFUSAL_CODES == tuple(code for code, _p in seam._SEAM_CHECKS) == expected
    for code, predicate in seam._SEAM_CHECKS:
        assert getattr(seam, code) == code
        assert callable(getattr(seam, predicate))
    assert len(set(seam.SEAM_REFUSAL_CODES)) == 7


def test_the_seam_import_closure_is_hashlib_and_typing_only() -> None:
    tops, dynamic = import_closure(MODULE_PATH, "hayes_verify.demo2_supplied_artifact_seam")
    assert tops == {"__future__", "hashlib", "typing"}
    assert dynamic == []
    assert import_closure is test_aa4_launcher_purity.import_closure


def test_the_supplied_form_is_the_ruled_design_03_value() -> None:
    ruled = RULING_RECORD["ruling"]["EMS_ACQUISITION"]
    assert seam.SUPPLIED_ARTIFACT_FORM == ruled == "SUPPLIED_DIGEST_BOUND_ARTIFACT"
    for cls in CLASSES:
        for slot in _row(cls)["slots"]:
            assert slot["source"] == seam.SUPPLIED_ARTIFACT_FORM


# ---------------------------------------------------------------------------------------------
# 35-06 (R35-G1): structural provenance values
# ---------------------------------------------------------------------------------------------

_STRUCTURAL_REFUSALS = (
    ("edge-leading", " x"),
    ("edge-trailing", "x "),
    ("embedded-newline", "a\nb"),
    ("embedded-tab", "a\tb"),
    ("trailing-newline", "x\n"),
    ("nul", "a\x00b"),
)


@pytest.mark.parametrize(
    ("field", "value"),
    [
        pytest.param(field, value, id=f"{field}-{label}")
        for field in seam.PROVENANCE_FIELDS
        for label, value in _STRUCTURAL_REFUSALS
    ],
)
def test_provenance_with_edge_whitespace_or_a_control_character_is_refused(
    field: str, value: str
) -> None:
    provenance = dict(GOOD_PROVENANCE, **{field: value})
    envelope = _run("EMS_ORGANIZATIONAL_EVIDENCE", provenance=provenance)
    assert envelope["refused"] == "SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE"
    assert envelope["records"] == ()


# ---------------------------------------------------------------------------------------------
# 35-06 Task 2 (R35-G1): the slot is the class's own design slot
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("cls", CLASSES)
def test_a_slot_other_than_the_class_design_slot_is_refused(cls: str) -> None:
    own = _row(cls)["slots"][0]["slot_id"]
    others = [_row(other)["slots"][0]["slot_id"] for other in CLASSES if other != cls]
    assert len(others) == 3 and own not in others
    for wrong in (*others, "S_SYNTHETIC_SLOT"):
        envelope = _run(cls, slot_id=wrong)
        assert envelope["refused"] == "SUPPLIED_ARTIFACT_RECORD_FIELDS_MALFORMED", wrong
        assert envelope["records"] == ()
    assert _run(cls, slot_id=own)["refused"] is None


def test_the_seam_slot_binding_equals_the_design_record() -> None:
    assert tuple(seam.SLOT_ID_BY_CLASS) == CLASSES
    for cls in CLASSES:
        slots = _row(cls)["slots"]
        assert len(slots) == 1
        assert seam.SLOT_ID_BY_CLASS[cls] == slots[0]["slot_id"]
