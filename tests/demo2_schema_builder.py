"""ACQ-05 output-contract builder (35-04): not a test file.

Builds the closed JSON schema that Phase 36 collectors consume, from the six-class orchestrator's
own constants. Every enum and const is read from `hayes_verify.demo2_evidence_acquisition`,
`hayes_verify.demo2_supplied_artifact_seam` and the design record, never retyped. The embedded
six-field evidence record is the frozen `$defs/evidence_record`, copied with one reference-prefix
rewrite and never amended. Every string cap cites the frozen Phase 34 measurement through
`CAP_BASIS`; a field with no real exemplar carries a structural bound only (D34-02). Every
structural and code node reuses the frozen `no_control_characters` guard, because `re.search` lets
`$` match before a trailing newline (CR35-09, the CR-01 21-10 precedent).

Writer (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe <scratch script calling write_acquisition_schema>
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Final

from demo3_schema_checks import STRUCTURAL_PATTERN, canonical_text

import hayes_verify.demo2_evidence_acquisition as acquisition
import hayes_verify.demo2_supplied_artifact_seam as seam

REPO_ROOT: Final[Path] = Path(__file__).resolve().parent.parent
SCHEMA_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "ACQUISITION_OUTPUT.schema.json"
DESIGN_RECORD_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "PER_CONTROL_DESIGN_RECORD.json"
PACKAGE_SCHEMA_PATH: Final[Path] = REPO_ROOT / "schemas" / "demo1a_assessment_package.schema.json"
DEFS_SCHEMA_PATH: Final[Path] = REPO_ROOT / "schemas" / "demo1a_contract_defs.schema.json"
SCHEMA_ID: Final[str] = "https://hayes-verify.example/demo3/acquisition_output.schema.json"
DRAFT: Final[str] = "https://json-schema.org/draft/2020-12/schema"

FROZEN_COPY_DEFS: Final[tuple[str, ...]] = (
    "evidence_record",
    "evidence_record_id",
    "evidence_source_class",
    "no_control_characters",
    "condition_code",
    "utc_timestamp",
    "sha256_hex",
)
_DEFS_REFERENCE_PREFIX: Final[str] = "demo1a_contract_defs.schema.json#/$defs/"
_CODE_PATTERN: Final[str] = r"^[A-Z][A-Z0-9_]*$"
_DIGEST_PATTERN: Final[str] = r"^[0-9a-f]{64}$"
_CLASS_POINTER: Final[str] = "/properties/classes/properties/"
_CONTROL_GUARD_REF: Final[str] = "#/$defs/no_control_characters"


def _guarded(node: dict) -> dict:
    """A copy of `node` that also reuses the frozen control-character guard (CR35-09)."""
    return {**node, "allOf": [{"$ref": _CONTROL_GUARD_REF}]}

# The control whose design-record row holds each supplied class's slot id, and the measurement
# kind that stands in for the class's real evidence (no real exemplar exists for any of them).
_CONTROL_OF_CLASS: Final[dict[str, str]] = {
    "EMS_SERVICE_EVIDENCE": "EMS-CTRL-030",
    "EMS_ORGANIZATIONAL_EVIDENCE": "EMS-CTRL-052",
    "EMS_APPLICATION_EVIDENCE": "EMS-CTRL-062",
    "EMS_EMS_EVIDENCE": "EMS-CTRL-075",
}
_KIND_OF_CLASS: Final[dict[str, str]] = {
    "EMS_SERVICE_EVIDENCE": "SERVICE_CLASS_EVIDENCE",
    "EMS_ORGANIZATIONAL_EVIDENCE": "ORGANIZATIONAL_CLASS_EVIDENCE",
    "EMS_APPLICATION_EVIDENCE": "APPLICATION_CLASS_EVIDENCE",
    "EMS_EMS_EVIDENCE": "EMS_CLASS_EVIDENCE",
}


def _cap_basis() -> dict[str, str]:
    basis: dict[str, str] = {}
    for name in acquisition.SIX_EVIDENCE_SOURCE_CLASSES:
        root = _CLASS_POINTER + name + "/properties/"
        basis[root + "unreadable_items/items"] = "NO_REAL_EXEMPLAR:OBSERVATION_READ_PATH"
        basis[root + "observations/items/properties/content_sha256"] = (
            "MEASURED:ACCEPTANCE_RECORD:packet.sha256"
        )
        if name not in _KIND_OF_CLASS:
            continue
        no_exemplar = "NO_REAL_EXEMPLAR:" + _KIND_OF_CLASS[name]
        provenance = root + "provenance/anyOf/1/properties/"
        basis[provenance + "supplied_by"] = no_exemplar
        basis[provenance + "original_locator"] = no_exemplar
        disclosure = root + "disclosure/anyOf/1/properties/"
        basis[disclosure + "catalog_evidence_authority"] = (
            "MEASURED:EMS_CONTROL_CATALOG:controls[].evidence_authority"
        )
        basis[disclosure + "scope_registry_evidence_authority"] = (
            "MEASURED:EMS_SCOPE_REGISTRY:controls[].evidence_authority"
        )
        basis[disclosure + "catalog_scope"] = "MEASURED:EMS_CONTROL_CATALOG:controls[].scope"
        basis[disclosure + "scope_registry_scope"] = (
            "MEASURED:EMS_SCOPE_REGISTRY:controls[].scope"
        )
    return basis


CAP_BASIS: Final[dict[str, str]] = _cap_basis()
STRUCTURAL_ONLY_FIELDS: Final[tuple[str, ...]] = tuple(
    sorted(pointer for pointer, basis in CAP_BASIS.items() if basis.startswith("NO_REAL_EXEMPLAR:"))
)


def _rewrite_references(node: object) -> object:
    """The single permitted change to a frozen copy: contract-defs references become local."""
    if isinstance(node, dict):
        return {
            key: (
                "#/$defs/" + value[len(_DEFS_REFERENCE_PREFIX) :]
                if key == "$ref" and isinstance(value, str) and value.startswith(
                    _DEFS_REFERENCE_PREFIX
                )
                else _rewrite_references(value)
            )
            for key, value in node.items()
        }
    if isinstance(node, list):
        return [_rewrite_references(item) for item in node]
    return node


def _load(path: Path) -> dict:
    return json.loads(path.read_bytes().decode("utf-8"))


def frozen_copy_defs() -> dict:
    """The seven frozen `$defs`, each copied from its certified schema with one prefix rewrite."""
    package = _load(PACKAGE_SCHEMA_PATH)["$defs"]
    contract = _load(DEFS_SCHEMA_PATH)["$defs"]
    copies = {"evidence_record": _rewrite_references(copy.deepcopy(package["evidence_record"]))}
    for name in FROZEN_COPY_DEFS[1:]:
        copies[name] = _rewrite_references(copy.deepcopy(contract[name]))
    return copies


def schema_without_frozen_copies(schema: dict) -> dict:
    """A deep copy with exactly the seven frozen `$defs` removed, for the cap and string sweeps."""
    stripped = copy.deepcopy(schema)
    for name in FROZEN_COPY_DEFS:
        del stripped["$defs"][name]
    return stripped


def _nullable(schema: dict) -> dict:
    return {"anyOf": [{"type": "null"}, schema]}


def _enum(values: tuple[str, ...]) -> dict:
    return {"type": "string", "enum": list(values)}


def _const(value: str) -> dict:
    return {"type": "string", "const": value}


def _closed(properties: dict) -> dict:
    return {
        "type": "object",
        "additionalProperties": False,
        "required": sorted(properties),
        "properties": properties,
    }


def _checks_schema(chain: tuple[tuple[str, str], ...]) -> dict:
    return {
        "type": "array",
        "items": _closed(
            {
                "code": _enum(tuple(code for code, _predicate in chain)),
                "predicate": _enum(tuple(predicate for _code, predicate in chain)),
                "answer": {"type": "boolean"},
            }
        ),
    }


def _slot_id_of(class_name: str) -> str:
    wanted = _CONTROL_OF_CLASS[class_name]
    for row in _load(DESIGN_RECORD_PATH)["rows"]:
        if row["control_id"] == wanted:
            slots = [slot["slot_id"] for slot in row["slots"]]
            assert len(slots) == 1, (wanted, slots)
            return slots[0]
    raise KeyError(wanted)


def _provenance_schema() -> dict:
    return _nullable(
        _closed(
            {
                "issuer": _enum(seam.ISSUERS),
                "supplied_by": _guarded({"type": "string", "pattern": STRUCTURAL_PATTERN}),
                "original_locator": _guarded({"type": "string", "pattern": STRUCTURAL_PATTERN}),
            }
        )
    )


def _disclosure_schema() -> dict:
    return _nullable(
        _closed(
            {
                "catalog_evidence_authority": _guarded(
                    {
                        "type": "string",
                        "pattern": STRUCTURAL_PATTERN,
                        "minLength": 1,
                        "maxLength": 23,
                    }
                ),
                "scope_registry_evidence_authority": _guarded(
                    {
                        "type": "string",
                        "pattern": STRUCTURAL_PATTERN,
                        "minLength": 1,
                        "maxLength": 23,
                    }
                ),
                "catalog_scope": _guarded(
                    {
                        "type": "string",
                        "pattern": STRUCTURAL_PATTERN,
                        "minLength": 1,
                        "maxLength": 12,
                    }
                ),
                "scope_registry_scope": _guarded(
                    {
                        "type": "string",
                        "pattern": STRUCTURAL_PATTERN,
                        "minLength": 1,
                        "maxLength": 12,
                    }
                ),
                "evidence_authority_agreement": _enum((acquisition.AGREE, acquisition.DISAGREE)),
                "premise_codes": {
                    "type": "array",
                    "items": _guarded({"type": "string", "pattern": _CODE_PATTERN}),
                },
            }
        )
    )


def _record_schema(class_name: str) -> dict:
    fields = acquisition.EVIDENCE_RECORD_REQUIRED_FIELDS
    properties: dict = {field: {} for field in fields}
    properties["evidence_source_class"] = _const(class_name)
    return {"allOf": [{"$ref": "#/$defs/evidence_record"}, _closed(properties)]}


def _observation_schema() -> dict:
    return _closed(
        {
            "evidence_record_id": {"$ref": "#/$defs/evidence_record_id"},
            "content_sha256": {
                "type": "string",
                "pattern": _DIGEST_PATTERN,
                "minLength": 64,
                "maxLength": 64,
            },
            "observation_kind": _const(acquisition.OBSERVATION_KIND_OPAQUE_DIGEST_REFERENCE),
        }
    )


def _class_entry_schema(class_name: str) -> dict:
    supplied = class_name in acquisition.SUPPLIED_EVIDENCE_SOURCE_CLASSES
    null_only = {"type": "null"}
    return _closed(
        {
            "evidence_source_class": _const(class_name),
            "status": _enum(acquisition.CLASS_STATUSES),
            "primary_reason": _nullable(_enum(acquisition.CLASS_REFUSAL_CODES)),
            "reasons": {"type": "array", "items": _enum(acquisition.CLASS_REFUSAL_CODES)},
            "checks": _checks_schema(acquisition._CLASS_CHECKS),
            "records": {"type": "array", "items": _record_schema(class_name)},
            "observations": {"type": "array", "items": _observation_schema()},
            "unreadable_items": {
                "type": "array",
                "items": _guarded({"type": "string", "pattern": STRUCTURAL_PATTERN}),
            },
            "source_failure": _nullable(_enum(acquisition.SOURCE_FAILURE_KINDS)),
            "seam_refusal": _nullable(_guarded({"type": "string", "pattern": _CODE_PATTERN})),
            "slot_id": _nullable(_const(_slot_id_of(class_name))) if supplied else null_only,
            "provenance": _provenance_schema() if supplied else null_only,
            "disclosure": _disclosure_schema() if supplied else null_only,
            "minimum_count": _nullable({"type": "integer", "minimum": 1}),
        }
    )


def _run_schema() -> dict:
    return _closed(
        {
            "state": _enum((acquisition.RUN_ACCEPTED, acquisition.RUN_REFUSED)),
            "primary_reason": _nullable(_enum(acquisition.RUN_REFUSAL_CODES)),
            "reasons": {"type": "array", "items": _enum(acquisition.RUN_REFUSAL_CODES)},
            "checks": _checks_schema(acquisition._RUN_CHECKS),
        }
    )


def build_acquisition_schema() -> dict:
    classes = {
        name: _class_entry_schema(name) for name in acquisition.SIX_EVIDENCE_SOURCE_CLASSES
    }
    root = _closed(
        {
            "module": _const(acquisition.MODULE_NAME),
            "schema_version": _const(acquisition.SCHEMA_VERSION),
            "mode": _const(acquisition.MODE),
            "run": _run_schema(),
            "classes": _closed(classes),
        }
    )
    return {"$schema": DRAFT, "$id": SCHEMA_ID, **root, "$defs": frozen_copy_defs()}


def write_acquisition_schema() -> None:
    SCHEMA_PATH.write_bytes(canonical_text(build_acquisition_schema()).encode("utf-8"))
