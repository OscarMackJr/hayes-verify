"""Committed, re-runnable builder for the per-control design record (34-02, DESIGN-01).

Not a test file itself. It builds the 21-row Hayes-proposal design record from the approved
profile, the authored row specs and the EMS registries read at `CONFIRMED_EMS_PIN` by object id, and
it renders the one markdown view the developer reads at the design ruling. Every row is a Hayes
proposal; nothing here is a developer ruling or an EMS value.

Writer (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import demo3_design_builder as b; b.write_design_files()"
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Final

import demo3_field_measurement as m
import demo3_schema_checks as checks
import yaml
from demo3_design_row_specs import (
    COMPARISON_KINDS,
    DISCLOSURE_CODES,
    MINIMUM_COUNT_BASES,
    PRESENCE_COMPARISON_KINDS,
    PROPOSAL_LABEL,
    ROW_SPECS,
    SHAPE_BASES,
    SLOT_SOURCES,
    UNRULED_EXPECTED,
    UNRULED_THRESHOLD_KINDS,
    UNSUPPORTED_REASON_CODES,
)

from hayes_verify.demo1a_applicability_resolution import CONFIRMED_EMS_PIN

__all__ = [
    "COMPARISON_KINDS",
    "DISCLOSURE_CODES",
    "MINIMUM_COUNT_BASES",
    "PRESENCE_COMPARISON_KINDS",
    "PROPOSAL_LABEL",
    "ROW_SPECS",
    "SHAPE_BASES",
    "SLOT_SOURCES",
    "UNRULED_EXPECTED",
    "UNRULED_THRESHOLD_KINDS",
    "UNSUPPORTED_REASON_CODES",
]

RECORD_PATH: Final[Path] = m.REPO_ROOT / "docs" / "demo3" / "PER_CONTROL_DESIGN_RECORD.json"
SCHEMA_PATH: Final[Path] = m.REPO_ROOT / "docs" / "demo3" / "PER_CONTROL_DESIGN_RECORD.schema.json"
VIEW_PATH: Final[Path] = m.REPO_ROOT / "docs" / "demo3" / "PER_CONTROL_DESIGN_RECORD.md"
PROFILE_PATH: Final[str] = "docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json"
MEASUREMENT_RELATIVE_PATH: Final[str] = "docs/demo3/FIELD_LENGTH_MEASUREMENT.json"

FORK_IDS: Final[tuple[str, ...]] = (
    "SEAM",
    "CRITERIA_SOURCE",
    "NO_CRITERION_OUTCOME",
    "VOCABULARY",
    "PRESENCE_ONLY",
    "EMS_ACQUISITION",
    "CTRL_033",
)

FIXTURE_EVALUABLE_DEFINITION: Final[str] = (
    "A control is fixture-evaluable when, under the recorded design ruling, a Phase 36 evaluator "
    "could compare fixture-supplied observed content against an admitted criterion for it: its "
    "design row proposes a criterion rather than recording an unsupported reason, and every "
    "gating design fork the row depends on is ruled to a value that admits it. A fork that is "
    "not ruled never admits it."
)

LIVE_REACHABLE_DEFINITION: Final[str] = (
    "A control is live-reachable when real EMS applicability authority at the confirmed pin "
    "resolves it as applicable, its design row proposes a criterion, and every gating design "
    "fork the row depends on, other than the test-only applicability seam, is ruled to a value "
    "that admits it. A fork that is not ruled never admits it. Live-reachable states what a "
    "live run could reach; it authorizes no run."
)

RECORD_STATEMENT: Final[str] = (
    "Every row is a Hayes proposal. Nothing in this record is a developer ruling or an EMS value."
)

_CRITERION: Final[str] = "CRITERION"
_UNSUPPORTED: Final[str] = "UNSUPPORTED_REASON"
_DASH: Final[str] = chr(0x2014)
_AGREE: Final[str] = "AGREE"
_DISAGREE: Final[str] = "DISAGREE"


def proposal_kind_for_class(evidence_class: str) -> tuple[str, str | None]:
    """The fixed rule: a control whose real evidence shape is unknown is recorded with that reason.

    An EMS-issued record can only be issued by EMS (no fixture may fabricate one); service and
    organizational records are owner-issued with no published shape; an application inventory has
    no published shape; repository and platform evidence has a published API or blob shape."""
    if evidence_class == "EMS_EMS_EVIDENCE":
        return (_UNSUPPORTED, "EMS_ISSUED_RECORD_ONLY")
    if evidence_class in ("EMS_SERVICE_EVIDENCE", "EMS_ORGANIZATIONAL_EVIDENCE"):
        return (_UNSUPPORTED, "OWNER_ISSUED_RECORD_ONLY")
    if evidence_class == "EMS_APPLICATION_EVIDENCE":
        return (_UNSUPPORTED, "SHAPE_UNKNOWN")
    return (_CRITERION, None)


def required_fork_tags(row: dict) -> tuple[str, ...]:
    """The design forks a row depends on, in `FORK_IDS` order. Dependency, not count effect."""
    proposal = row["proposal"]
    is_criterion = proposal["kind"] == _CRITERION
    wanted = {"NO_CRITERION_OUTCOME"}
    if is_criterion:
        wanted |= {"SEAM", "CRITERIA_SOURCE", "VOCABULARY"}
        if proposal["comparison_kind"] in PRESENCE_COMPARISON_KINDS:
            wanted.add("PRESENCE_ONLY")
    if row["evidence_class"] == "EMS_EMS_EVIDENCE":
        wanted.add("EMS_ACQUISITION")
    if row["control_id"] == "EMS-CTRL-033":
        wanted.add("CTRL_033")
    return tuple(fork for fork in FORK_IDS if fork in wanted)


def shape_basis_for_source(source: str) -> str:
    if source == "SUPPLIED_DIGEST_BOUND_ARTIFACT":
        return "NO_REAL_EXEMPLAR"
    if source == "REPOSITORY_BLOB_AT_PINNED_SHA":
        return "REPOSITORY_BLOB_CONTENT"
    return "PUBLISHED_API_SHAPE"


def parse_ems_documents(documents: dict[str, tuple[str, bytes]]) -> dict[str, dict]:
    """Each document parsed once, keyed by control id: authority, catalog, scope registry."""
    authority_path, catalog_path, registry_path = m.EMS_DOCUMENT_PATHS
    authority = json.loads(documents[authority_path][1])
    catalog = yaml.safe_load(documents[catalog_path][1])
    registry = yaml.safe_load(documents[registry_path][1])
    return {
        "authority": {row["control_id"]: row for row in authority["controls"]},
        "catalog": {row["control_id"]: row for row in catalog["controls"]},
        "registry": {row["control_id"]: row for row in registry["controls"]},
    }


def ems_facts_for(control_id: str, parsed: dict[str, dict]) -> dict:
    """The facts of one control read from the parsed EMS documents; the agreement is computed."""
    authority = parsed["authority"][control_id]
    catalog = parsed["catalog"][control_id]
    registry = parsed["registry"][control_id]
    agrees = (
        catalog["scope"] == registry["scope"]
        and catalog["evidence_authority"] == registry["evidence_authority"]
    )
    return {
        "catalog_scope": catalog["scope"],
        "catalog_evidence_authority": catalog["evidence_authority"],
        "scope_registry_scope": registry["scope"],
        "scope_registry_evidence_authority": registry["evidence_authority"],
        "evidence_authority_agreement": _AGREE if agrees else _DISAGREE,
        "required_non_repository_authority": authority["required_non_repository_authority"],
        "archive_evidence_capability": authority["archive_evidence_capability"],
        "classification_status": catalog["classification_status"],
        "catalog_description_present": bool(catalog.get("description")),
        "not_applicable_rule_present": authority["not_applicable_rule"] is not None,
    }


def _slots_for(spec: dict, evidence_class: str) -> list[dict]:
    return [
        {
            "slot_id": slot["slot_id"],
            "evidence_class": evidence_class,
            "source": slot["source"],
            "shape_basis": shape_basis_for_source(slot["source"]),
            "minimum_count": slot["minimum_count"],
            "minimum_count_basis": "DECLARED",
        }
        for slot in spec["slots"]
    ]


def _proposal_for(spec: dict, kind: str, code: str | None) -> dict:
    if kind == _CRITERION:
        criterion = spec["criterion"]
        return {
            "kind": _CRITERION,
            "comparison_kind": criterion["comparison_kind"],
            "expected": criterion["expected"],
            "unruled_thresholds": list(criterion["unruled_thresholds"]),
            "statement": criterion["statement"],
        }
    return {"kind": _UNSUPPORTED, "code": code, "note": spec["unsupported_note"]}


def _disclosure_052(facts: dict) -> dict:
    note = (
        f"At pin {CONFIRMED_EMS_PIN} the control catalog and the scope registry carry the same "
        f"scope ({facts['catalog_scope']}) and the same evidence authority "
        f"({facts['catalog_evidence_authority']}). The v5.0 planning premise that they disagree "
        "was not reproduced at the pin. The class is recorded as profiled and is not remapped."
    )
    return {"code": DISCLOSURE_CODES[0], "note": note}


def _row_for(control: dict, parsed: dict[str, dict]) -> dict:
    control_id = control["control_id"]
    evidence_class = control["evidence_source_classes"][0]
    spec = ROW_SPECS[control_id]
    facts = ems_facts_for(control_id, parsed)
    kind, code = proposal_kind_for_class(evidence_class)
    row = {
        "control_id": control_id,
        "proposal_label": PROPOSAL_LABEL,
        "control_name": parsed["catalog"][control_id]["control_name"],
        "evidence_class": evidence_class,
        "ems_facts": facts,
        "slots": _slots_for(spec, evidence_class),
        "observation": dict(spec["observation"]),
        "proposal": _proposal_for(spec, kind, code),
        "disclosures": [],
    }
    row["fork_dependencies"] = list(required_fork_tags(row))
    if control_id == "EMS-CTRL-052":
        if facts["evidence_authority_agreement"] != _AGREE:
            raise ValueError("EMS-CTRL-052 evidence authority disagrees at the pin: stop")
        row["disclosures"] = [_disclosure_052(facts)]
    return row


def build_design_record(
    *,
    profile: dict,
    documents: dict[str, tuple[str, bytes]],
    measurement_sha256: str,
    profile_sha256: str,
) -> dict:
    parsed = parse_ems_documents(documents)
    ruling = profile["approval"]["ruling_record"]
    return {
        "record_kind": "DEMO3_PER_CONTROL_DESIGN_RECORD",
        "schema_version": "1",
        "statement": RECORD_STATEMENT,
        "profile": {
            "path": PROFILE_PATH,
            "sha256": profile_sha256,
            "approval_ruling_commit": ruling["commit"],
        },
        "ems_pin": CONFIRMED_EMS_PIN,
        "ems_sources": [
            {
                "path": path,
                "blob": documents[path][0],
                "sha256": hashlib.sha256(documents[path][1]).hexdigest(),
            }
            for path in m.EMS_DOCUMENT_PATHS
        ],
        "measurement": {"path": MEASUREMENT_RELATIVE_PATH, "sha256": measurement_sha256},
        "defined_terms": {
            "fixture_evaluable": FIXTURE_EVALUABLE_DEFINITION,
            "live_reachable": LIVE_REACHABLE_DEFINITION,
        },
        "fork_ids": list(FORK_IDS),
        "rows": [_row_for(control, parsed) for control in profile["controls"]],
    }


def _cell(value: object) -> str:
    return str(value).replace("|", "\\|")


def _table(headers: list[str], rows: list[list[object]]) -> list[str]:
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    lines.extend("| " + " | ".join(_cell(cell) for cell in row) + " |" for row in rows)
    return lines


def _row_section(row: dict) -> list[str]:
    facts = row["ems_facts"]
    proposal = row["proposal"]
    lines = [
        "",
        f"## {row['control_id']} {_DASH} {row['control_name']}",
        "",
        f"Label: {row['proposal_label']}",
        f"Evidence class: {row['evidence_class']}",
        "",
        "EMS facts at the pin:",
        "",
        *_table(["Fact", "Value"], [[key, facts[key]] for key in sorted(facts)]),
        "",
        "Slots:",
        "",
        *_table(
            ["Slot", "Class", "Source", "Shape basis", "Minimum", "Minimum basis"],
            [
                [
                    s["slot_id"],
                    s["evidence_class"],
                    s["source"],
                    s["shape_basis"],
                    s["minimum_count"],
                    s["minimum_count_basis"],
                ]
                for s in row["slots"]
            ],
        ),
        "",
        f"Observation reads: {row['observation']['reads']}",
        f"Observation: {row['observation']['statement']}",
        "",
    ]
    if proposal["kind"] == _CRITERION:
        thresholds = ", ".join(proposal["unruled_thresholds"]) or "none"
        lines += [
            f"Proposed criterion ({proposal['comparison_kind']}), expected: {proposal['expected']}",
            f"Unruled thresholds: {thresholds}",
            f"Statement: {proposal['statement']}",
        ]
    else:
        lines += [
            f"Unsupported reason: {proposal['code']}",
            f"Note: {proposal['note']}",
        ]
    lines += ["", "Fork dependencies: " + ", ".join(row["fork_dependencies"])]
    for disclosure in row["disclosures"]:
        lines += ["", f"Disclosure {disclosure['code']}: {disclosure['note']}"]
    return lines


def render_design_record_markdown(record: dict) -> str:
    """The one renderer. Lines are joined by LF and the text ends with one LF."""
    lines = [
        "# Per-control evidence design record",
        "",
        RECORD_STATEMENT,
        "",
        "## Defined terms",
        "",
        f"Fixture-evaluable: {record['defined_terms']['fixture_evaluable']}",
        "",
        f"Live-reachable: {record['defined_terms']['live_reachable']}",
        "",
        "## Pins and digests",
        "",
        f"EMS pin: {record['ems_pin']}",
        f"Profile: {record['profile']['path']}",
        f"Profile sha256: {record['profile']['sha256']}",
        f"Profile approval ruling commit: {record['profile']['approval_ruling_commit']}",
        f"Measurement: {record['measurement']['path']}",
        f"Measurement sha256: {record['measurement']['sha256']}",
        "",
        *_table(
            ["EMS source", "Blob", "sha256"],
            [[s["path"], s["blob"], s["sha256"]] for s in record["ems_sources"]],
        ),
        "",
        "## Design fork ids",
        "",
        ", ".join(record["fork_ids"]),
    ]
    for row in record["rows"]:
        lines += _row_section(row)
    return "\n".join(lines) + "\n"


def markdown_problems(view_text: str, record: dict) -> list[str]:
    """The first differing line, split on LF only, or `[]` when the view equals the renderer."""
    expected = render_design_record_markdown(record).split("\n")
    actual = view_text.split("\n")
    for index in range(max(len(expected), len(actual))):
        want = expected[index] if index < len(expected) else None
        have = actual[index] if index < len(actual) else None
        if want != have:
            return [f"line {index + 1} differs: expected {want!r}, found {have!r}"]
    return []


def _obj(properties: dict) -> dict:
    return {
        "type": "object",
        "additionalProperties": False,
        "required": sorted(properties),
        "properties": properties,
    }


def _prose() -> dict:
    return {"type": "string", "pattern": checks.STRUCTURAL_PATTERN}


def _const(value: str) -> dict:
    return {"type": "string", "const": value}


def _enum(values: object) -> dict:
    return {"type": "string", "enum": sorted(set(values))}


def _digest(width: int) -> dict:
    return {"type": "string", "pattern": f"^[0-9a-f]{{{width}}}$"}


def build_design_schema(record: dict) -> dict:
    """The closed schema; string enums list exactly the values the record's rows carry."""
    rows = record["rows"]
    fact_text = {
        key: _enum(row["ems_facts"][key] for row in rows)
        for key in rows[0]["ems_facts"]
        if isinstance(rows[0]["ems_facts"][key], str)
    }
    fact_flags = {
        key: {"type": "boolean"}
        for key in rows[0]["ems_facts"]
        if not isinstance(rows[0]["ems_facts"][key], str)
    }
    slots = [slot for row in rows for slot in row["slots"]]
    criterion = _obj(
        {
            "kind": _const(_CRITERION),
            "comparison_kind": {"type": "string", "enum": list(COMPARISON_KINDS)},
            "expected": _prose(),
            "unruled_thresholds": {
                "type": "array",
                "uniqueItems": True,
                "items": {"type": "string", "enum": list(UNRULED_THRESHOLD_KINDS)},
            },
            "statement": _prose(),
        }
    )
    unsupported = _obj(
        {
            "kind": _const(_UNSUPPORTED),
            "code": {"type": "string", "enum": list(UNSUPPORTED_REASON_CODES)},
            "note": _prose(),
        }
    )
    row_schema = _obj(
        {
            "control_id": {"type": "string", "pattern": "^EMS-CTRL-[0-9]{3}$"},
            "proposal_label": _const(PROPOSAL_LABEL),
            "control_name": _enum(row["control_name"] for row in rows),
            "evidence_class": _enum(row["evidence_class"] for row in rows),
            "ems_facts": _obj({**fact_text, **fact_flags}),
            "slots": {
                "type": "array",
                "minItems": 1,
                "items": _obj(
                    {
                        "slot_id": _enum(slot["slot_id"] for slot in slots),
                        "evidence_class": _enum(row["evidence_class"] for row in rows),
                        "source": _enum(slot["source"] for slot in slots),
                        "shape_basis": {"type": "string", "enum": list(SHAPE_BASES)},
                        "minimum_count": {"type": "integer", "minimum": 1},
                        "minimum_count_basis": {
                            "type": "string",
                            "enum": list(MINIMUM_COUNT_BASES),
                        },
                    }
                ),
            },
            "observation": _obj({"reads": _prose(), "statement": _prose()}),
            "proposal": {"oneOf": [criterion, unsupported]},
            "fork_dependencies": {
                "type": "array",
                "uniqueItems": True,
                "items": {"type": "string", "enum": list(FORK_IDS)},
            },
            "disclosures": {
                "type": "array",
                "items": _obj(
                    {
                        "code": {"type": "string", "enum": list(DISCLOSURE_CODES)},
                        "note": _prose(),
                    }
                ),
            },
        }
    )
    schema = _obj(
        {
            "record_kind": _const("DEMO3_PER_CONTROL_DESIGN_RECORD"),
            "schema_version": _const("1"),
            "statement": _const(RECORD_STATEMENT),
            "profile": _obj(
                {
                    "path": _const(PROFILE_PATH),
                    "sha256": _digest(64),
                    "approval_ruling_commit": _digest(40),
                }
            ),
            "ems_pin": _digest(40),
            "ems_sources": {
                "type": "array",
                "minItems": len(m.EMS_DOCUMENT_PATHS),
                "maxItems": len(m.EMS_DOCUMENT_PATHS),
                "items": _obj(
                    {
                        "path": {"type": "string", "enum": list(m.EMS_DOCUMENT_PATHS)},
                        "blob": _digest(40),
                        "sha256": _digest(64),
                    }
                ),
            },
            "measurement": _obj({"path": _const(MEASUREMENT_RELATIVE_PATH), "sha256": _digest(64)}),
            "defined_terms": _obj(
                {
                    "fixture_evaluable": _const(FIXTURE_EVALUABLE_DEFINITION),
                    "live_reachable": _const(LIVE_REACHABLE_DEFINITION),
                }
            ),
            "fork_ids": {"type": "array", "const": list(FORK_IDS)},
            "rows": {"type": "array", "minItems": 21, "maxItems": 21, "items": row_schema},
        }
    )
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "https://hayes-verify.example/demo3/per_control_design.schema.json",
        **schema,
    }


def write_design_files() -> None:
    """Rebuild the record, its schema and its view from the profile, specs and the EMS pin."""
    profile = m.approved_profile(repository_root=m.REPO_ROOT)
    profile_bytes = (m.REPO_ROOT / PROFILE_PATH).read_bytes()
    measurement_bytes = m.MEASUREMENT_PATH.read_bytes()
    record = build_design_record(
        profile=profile,
        documents=m.ems_documents_at_pin(ems_root=m.EMS_ROOT),
        measurement_sha256=hashlib.sha256(measurement_bytes).hexdigest(),
        profile_sha256=hashlib.sha256(profile_bytes).hexdigest(),
    )
    RECORD_PATH.write_bytes(checks.canonical_text(record).encode("utf-8"))
    SCHEMA_PATH.write_bytes(checks.canonical_text(build_design_schema(record)).encode("utf-8"))
    VIEW_PATH.write_bytes(render_design_record_markdown(record).encode("utf-8"))
