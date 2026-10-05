"""Loaders and seam builders over the recorded synthetic fixture corpus (not a test file).

The four fixtures under `tests/fixtures/demo2/` are inert placeholders: they prove plumbing only.
The EMS facts and premise codes come from the design record, never from a literal here.
"""

from __future__ import annotations

import json
from pathlib import Path

from hayes_verify.demo2_supplied_artifact_seam import SuppliedArtifactSeam

REPO_ROOT = Path(__file__).resolve().parent.parent
FIXTURE_ROOT = REPO_ROOT / "tests" / "fixtures" / "demo2"
FIXTURE_MARKER = "synthetic fixture, not an issued record"
DESIGN_RECORD_PATH = REPO_ROOT / "docs" / "demo3" / "PER_CONTROL_DESIGN_RECORD.json"

CLASS_DIRECTORIES = {
    "EMS_SERVICE_EVIDENCE": "service",
    "EMS_ORGANIZATIONAL_EVIDENCE": "organizational",
    "EMS_APPLICATION_EVIDENCE": "application",
    "EMS_EMS_EVIDENCE": "ems",
}
SIDECAR_KEYS = tuple(
    sorted(
        (
            "control_id",
            "evidence_record_id",
            "evidence_source_class",
            "fixture_marker",
            "provenance",
            "recorded_at_utc",
            "slot_id",
            "source",
            "supplied_digest",
        )
    )
)
PROVIDER_KEYWORD_BY_CLASS = {
    "EMS_SERVICE_EVIDENCE": "service_evidence_provider",
    "EMS_ORGANIZATIONAL_EVIDENCE": "organizational_evidence_provider",
    "EMS_APPLICATION_EVIDENCE": "application_evidence_provider",
    "EMS_EMS_EVIDENCE": "ems_evidence_provider",
}


def artifact_path(cls: str) -> Path:
    return FIXTURE_ROOT / CLASS_DIRECTORIES[cls] / "artifact.txt"


def artifact_bytes(cls: str) -> bytes:
    return artifact_path(cls).read_bytes()


def sidecar(cls: str) -> dict:
    path = FIXTURE_ROOT / CLASS_DIRECTORIES[cls] / "supplied.json"
    return json.loads(path.read_bytes().decode("utf-8"))


def design_row(control_id: str) -> dict:
    record = json.loads(DESIGN_RECORD_PATH.read_bytes().decode("utf-8"))
    for row in record["rows"]:
        if row["control_id"] == control_id:
            return row
    raise KeyError(control_id)


def seam_for(cls: str, **overrides) -> SuppliedArtifactSeam:
    """A seam over the recorded fixture of `cls`; `overrides` replace any keyword."""
    sidecar_doc = sidecar(cls)
    row = design_row(sidecar_doc["control_id"])
    arguments = {
        "evidence_source_class": sidecar_doc["evidence_source_class"],
        "slot_id": sidecar_doc["slot_id"],
        "artifact_bytes": artifact_bytes(cls),
        "supplied_digest": sidecar_doc["supplied_digest"],
        "provenance": dict(sidecar_doc["provenance"]),
        "evidence_record_id": sidecar_doc["evidence_record_id"],
        "recorded_at_utc": sidecar_doc["recorded_at_utc"],
        "source": sidecar_doc["source"],
        "ems_facts": dict(row["ems_facts"]),
        "premise_codes": tuple(item["code"] for item in row["disclosures"]),
    }
    arguments.update(overrides)
    return SuppliedArtifactSeam(**arguments)


def recorded_fixture_seams() -> dict:
    """The four supplied keyword arguments of `acquire_six_class_evidence`."""
    return {keyword: seam_for(cls) for cls, keyword in PROVIDER_KEYWORD_BY_CLASS.items()}
