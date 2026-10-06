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
    return problems, allowed


def _artifact_byte_use_problems(source: str) -> list[str]:
    return _scan_artifact_bytes(source)[0]


def test_artifact_bytes_reach_only_the_digest_and_the_type_check() -> None:
    problems, allowed = _scan_artifact_bytes(MODULE_SOURCE)
    assert problems == []
    assert allowed >= 6, allowed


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
