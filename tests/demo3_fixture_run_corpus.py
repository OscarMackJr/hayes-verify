"""Builder for the two Phase 37 fixture manifests (D37-04, R37-P4). Not a test file.

The clean manifest is the Phase 36 clean content for 18 plain slots, the two ruled slots (013 and
042) authored to the values in the committed criteria ruling record, and the four recorded Phase 35
supplied placeholders. The mismatch manifest replaces exactly three slots. Every instant is the
fixture constant. Nothing here imports the synthetic criteria module or writes a synthetic value.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

import demo2_fixture_corpus as corpus
import demo3_fixture_content as content

REPO_ROOT = Path(__file__).resolve().parent.parent
FIXTURE_ROOT = REPO_ROOT / "tests" / "demo3_run_fixtures"
CLEAN_DIRECTORY = FIXTURE_ROOT / "clean"
MISMATCH_DIRECTORY = FIXTURE_ROOT / "mismatch"
MANIFEST_NAME = "manifest.json"
CLEAN_FIXTURE_ID = "DEMO3_FIXTURE_RUN_CLEAN"
MISMATCH_FIXTURE_ID = "DEMO3_FIXTURE_RUN_MISMATCH"
RULED_SLOTS = ("S013_RULESETS", "S042_WORKFLOW_BLOB")
MISMATCH_SLOTS = ("S009_BRANCH_PROTECTION", "S013_RULESETS", "S042_WORKFLOW_BLOB")
MISMATCH_TAG_INCLUDE = "refs/tags/release-*"
CRITERIA_RECORD_PATH = REPO_ROOT / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"
RECORDED_AT_UTC = "2026-10-05T00:00:00Z"
REPOSITORY_NAME = "owner/repo"


def ruled_values() -> dict:
    """The two ruled values, read from the committed criteria ruling record."""
    record = json.loads(CRITERIA_RECORD_PATH.read_bytes().decode("utf-8"))
    criteria = record["criteria"]
    return {
        "TAG_PATTERN": criteria["EMS-CTRL-013"]["ruled_values"]["TAG_PATTERN"],
        "PATTERN": criteria["EMS-CTRL-042"]["ruled_values"]["PATTERN"],
    }


def _workflow_with_step(pattern: str) -> bytes:
    text = content._WORKFLOW_TEXT + "    steps:\n      - run: " + pattern + "\n"
    return text.encode("utf-8")


def clean_contents() -> dict[str, bytes]:
    ruled = ruled_values()
    contents = {slot: content.CLEAN_CONTENT[slot] for slot in content.SLOT_ORDER
                if content.CLASS_BY_SLOT[slot] not in content.SUPPLIED}
    contents["S013_RULESETS"] = content._rulesets_bytes(ruled["TAG_PATTERN"])
    contents["S042_WORKFLOW_BLOB"] = _workflow_with_step(ruled["PATTERN"])
    return contents


def mismatch_contents() -> dict[str, bytes]:
    contents = clean_contents()
    contents["S009_BRANCH_PROTECTION"] = content._json_bytes({"enforce_admins": {"enabled": False}})
    contents["S013_RULESETS"] = content._rulesets_bytes(MISMATCH_TAG_INCLUDE)
    contents["S042_WORKFLOW_BLOB"] = content._WORKFLOW_TEXT.encode("utf-8")
    return contents


def _text(data: bytes) -> str:
    text = data.decode("utf-8")
    if text.encode("utf-8") != data:
        raise ValueError("content does not round-trip through UTF-8")
    return text


def _plain_entry(slot: str, data: bytes) -> dict:
    record_id = content.RECORD_ID_BY_SLOT[slot]
    return {
        "evidence_record_id": record_id,
        "evidence_source_class": content.CLASS_BY_SLOT[slot],
        "slot_id": slot,
        "source": f"fixture:synthetic/{slot.lower()}/{record_id}",
        "acquisition_method": "FIXTURE_PUBLISHED_REPLY",
        "recorded_at_utc": RECORDED_AT_UTC,
        "content_text": _text(data),
    }


def _supplied_entries() -> list[dict]:
    by_slot = {}
    for cls in corpus.CLASS_DIRECTORIES:
        sidecar = corpus.sidecar(cls)
        by_slot[sidecar["slot_id"]] = (cls, sidecar)
    entries = []
    for slot in content.SLOT_ORDER:
        if slot not in by_slot:
            continue
        cls, sidecar = by_slot[slot]
        entries.append(
            {
                "evidence_source_class": sidecar["evidence_source_class"],
                "slot_id": sidecar["slot_id"],
                "control_id": sidecar["control_id"],
                "evidence_record_id": content.RECORD_ID_BY_SLOT[slot],
                "recorded_at_utc": sidecar["recorded_at_utc"],
                "source": sidecar["source"],
                "supplied_digest": sidecar["supplied_digest"],
                "provenance": copy.deepcopy(sidecar["provenance"]),
                "artifact_text": _text(corpus.artifact_bytes(cls)),
            }
        )
    return entries


def _manifest(fixture_id: str, contents: dict[str, bytes]) -> dict:
    plain = [
        _plain_entry(slot, contents[slot])
        for slot in content.SLOT_ORDER
        if content.CLASS_BY_SLOT[slot] not in content.SUPPLIED
    ]
    return {
        "fixture_id": fixture_id,
        "fixture_marker": corpus.FIXTURE_MARKER,
        "target": {"commit_sha": content.COMMIT, "repository_name": REPOSITORY_NAME},
        "minimum_counts": dict.fromkeys(content.CLASSES, 1),
        "records": plain,
        "supplied": _supplied_entries(),
    }


def build_clean_manifest() -> dict:
    return _manifest(CLEAN_FIXTURE_ID, clean_contents())


def build_mismatch_manifest() -> dict:
    return _manifest(MISMATCH_FIXTURE_ID, mismatch_contents())


def canonical_bytes(manifest: dict) -> bytes:
    return (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8")


def corpus_sha256(manifest: dict) -> str:
    return hashlib.sha256(canonical_bytes(manifest)).hexdigest()


def load_manifest(directory: Path) -> dict:
    return json.loads((Path(directory) / MANIFEST_NAME).read_bytes().decode("utf-8"))


def write_fixtures() -> None:
    for directory, manifest in (
        (CLEAN_DIRECTORY, build_clean_manifest()),
        (MISMATCH_DIRECTORY, build_mismatch_manifest()),
    ):
        directory.mkdir(parents=True, exist_ok=True)
        (directory / MANIFEST_NAME).write_bytes(canonical_bytes(manifest))
