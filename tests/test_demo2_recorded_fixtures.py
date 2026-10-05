"""ACQ-01..04 on recorded fixtures: four inert placeholders, each ingested by its seam.

The fixtures prove plumbing only (D35-07). Nothing here is a developer ruling.
"""

from __future__ import annotations

import hashlib
import inspect
import json
from pathlib import Path

import pytest
from demo2_fixture_corpus import (
    CLASS_DIRECTORIES,
    FIXTURE_MARKER,
    FIXTURE_ROOT,
    REPO_ROOT,
    SIDECAR_KEYS,
    artifact_bytes,
    design_row,
    recorded_fixture_seams,
    seam_for,
    sidecar,
)
from test_demo2_evidence_acquisition import _seams_with

import hayes_verify.demo2_evidence_acquisition as acquisition
import hayes_verify.demo2_supplied_artifact_seam as seam

CLASSES = tuple(CLASS_DIRECTORIES)
ORGANIZATIONAL = "EMS_ORGANIZATIONAL_EVIDENCE"
RULING_RECORD = json.loads(
    (REPO_ROOT / "docs" / "demo3" / "DESIGN_RULING_RECORD.json").read_bytes().decode("utf-8")
)
PINNED_SEAM_KEYWORDS = (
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
FORBIDDEN_PARAMETER_WORDS = ("url", "endpoint", "transport", "client", "session", "token", "host")
DISCLOSURE_VALUE_FIELDS = (
    "catalog_evidence_authority",
    "scope_registry_evidence_authority",
    "catalog_scope",
    "scope_registry_scope",
)


@pytest.mark.parametrize("cls", CLASSES)
def test_each_recorded_fixture_is_ingested_by_its_class_seam(cls: str) -> None:
    envelope = seam_for(cls)()
    meta = sidecar(cls)
    assert envelope["refused"] is None
    assert envelope["evidence_source_class"] == cls
    assert len(envelope["records"]) == 1
    record = envelope["records"][0]
    assert record["evidence_source_class"] == cls
    assert record["evidence_record_id"] == meta["evidence_record_id"]
    digest = hashlib.sha256(artifact_bytes(cls)).hexdigest()
    assert record["content_sha256"] == digest
    assert record["content_sha256"] == meta["supplied_digest"]
    assert envelope["provenance"]["issuer"] == "FIXTURE_SYNTHETIC"


@pytest.mark.parametrize("cls", CLASSES)
def test_a_tampered_recorded_fixture_is_refused_for_every_class(cls: str) -> None:
    envelope = seam_for(cls, artifact_bytes=artifact_bytes(cls) + b"x")()
    assert envelope["refused"] == "SUPPLIED_ARTIFACT_DIGEST_MISMATCH"
    assert envelope["records"] == ()


@pytest.mark.parametrize("value", ["__remove__", ""])
@pytest.mark.parametrize("field", seam.PROVENANCE_FIELDS)
@pytest.mark.parametrize("cls", CLASSES)
def test_a_recorded_fixture_without_provenance_is_refused(cls: str, field: str, value: str) -> None:
    provenance = dict(sidecar(cls)["provenance"])
    if value == "__remove__":
        del provenance[field]
    else:
        provenance[field] = value
    envelope = seam_for(cls, provenance=provenance)()
    assert envelope["refused"] == "SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE"
    assert envelope["records"] == ()


def test_the_organizational_fixture_discloses_the_measured_agreement() -> None:
    row = design_row("EMS-CTRL-052")
    envelope = seam_for(ORGANIZATIONAL)()
    disclosure = envelope["disclosure"]
    for field in DISCLOSURE_VALUE_FIELDS:
        assert disclosure[field] == row["ems_facts"][field]
    assert disclosure["evidence_authority_agreement"] == "AGREE"
    assert disclosure["evidence_authority_agreement"] == row["ems_facts"][
        "evidence_authority_agreement"
    ]
    codes = tuple(item["code"] for item in row["disclosures"])
    assert codes and disclosure["premise_codes"] == codes
    assert envelope["evidence_source_class"] == ORGANIZATIONAL
    assert envelope["records"][0]["evidence_source_class"] == ORGANIZATIONAL


@pytest.mark.parametrize("cls", CLASSES)
def test_every_recorded_fixture_carries_the_disclosure(cls: str) -> None:
    envelope = seam_for(cls)()
    disclosure = envelope["disclosure"]
    row = design_row(sidecar(cls)["control_id"])
    assert set(disclosure) == set(DISCLOSURE_VALUE_FIELDS) | {
        "evidence_authority_agreement",
        "premise_codes",
    }
    for field in DISCLOSURE_VALUE_FIELDS:
        assert disclosure[field] == row["ems_facts"][field]
    assert disclosure["evidence_authority_agreement"] in (seam.AGREE, seam.DISAGREE)


@pytest.mark.parametrize("cls", CLASSES)
def test_every_recorded_fixture_is_an_inert_synthetic_placeholder(cls: str) -> None:
    data = artifact_bytes(cls)
    assert data.startswith(FIXTURE_MARKER.encode("ascii"))
    data.decode("ascii")
    assert b"\n" not in data and b"\r" not in data
    assert len(data) < 200
    meta = sidecar(cls)
    assert tuple(sorted(meta)) == SIDECAR_KEYS
    assert meta["fixture_marker"] == FIXTURE_MARKER
    assert meta["provenance"]["issuer"] == "FIXTURE_SYNTHETIC"
    own = f"tests/fixtures/demo2/{CLASS_DIRECTORIES[cls]}/artifact.txt"
    assert meta["source"] == "fixture:" + own
    assert meta["provenance"]["original_locator"] == own
    assert (REPO_ROOT / own).is_file()
    assert (FIXTURE_ROOT / CLASS_DIRECTORIES[cls] / "supplied.json").is_file()


def test_the_ems_seam_takes_only_the_ruled_supplied_artifact_form() -> None:
    ems_seam = seam_for("EMS_EMS_EVIDENCE")
    assert isinstance(ems_seam, seam.SuppliedArtifactSeam)
    envelope = ems_seam()
    assert envelope["acquisition_form"] == RULING_RECORD["ruling"]["EMS_ACQUISITION"]
    parameters = inspect.signature(seam.SuppliedArtifactSeam.__init__).parameters
    keyword_only = tuple(
        name for name, p in parameters.items() if p.kind is inspect.Parameter.KEYWORD_ONLY
    )
    assert keyword_only == PINNED_SEAM_KEYWORDS
    for name in keyword_only:
        for word in FORBIDDEN_PARAMETER_WORDS:
            assert word not in name, (name, word)
    public_classes = [
        name
        for name, member in vars(seam).items()
        if inspect.isclass(member)
        and member.__module__ == seam.__name__
        and not name.startswith("_")
    ]
    assert public_classes == ["SuppliedArtifactSeam"]


def test_a_six_class_acquisition_over_the_recorded_fixtures() -> None:
    result = acquisition.acquire_six_class_evidence(**_seams_with(**recorded_fixture_seams()))
    for cls in CLASSES:
        entry = result["classes"][cls]
        assert entry["status"] == "ACQUIRED", (cls, entry["status"])
        assert len(entry["records"]) == 1
        assert len(entry["observations"]) == 1
    assert acquisition.observation_binding_problems(result) == []


def test_the_fixture_directory_holds_exactly_the_eight_files() -> None:
    found = sorted(
        p.relative_to(FIXTURE_ROOT).as_posix() for p in Path(FIXTURE_ROOT).rglob("*") if p.is_file()
    )
    names = ("artifact.txt", "supplied.json")
    expected = sorted(f"{d}/{n}" for d in CLASS_DIRECTORIES.values() for n in names)
    assert found == expected
