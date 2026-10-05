"""SC2 / ACQ-04 / D35-08: no fixture anywhere carries a fabricated EMS-issued record.

One sweep, `fixture_sweep_problems`, serves both the real tree and every planted tree. Planted
controls are built in `tmp_path` from string fragments and are never committed under the swept tree.
Nothing here is a developer ruling.
"""

from __future__ import annotations

import json
from itertools import pairwise
from pathlib import Path
from typing import Final

import pytest
from demo2_fixture_corpus import FIXTURE_MARKER, REPO_ROOT

FIXTURE_TREE = REPO_ROOT / "tests" / "fixtures"
EMS_CLASS = "EMS_" + "EMS_EVIDENCE"
EMS_ISSUER = "E" + "MS"

EMS_RECORD_LIKE_KEYS: Final[frozenset[str]] = frozenset(
    {
        "scan_run",
        "scan_runs",
        "scan_id",
        "scan_result",
        "scan_results",
        "scan_status",
        "findings",
        "ems_run_id",
        "ems_record_id",
        "ems_signature",
        "ems_attestation",
        "attestation",
        "signature",
        "issued_by",
        "issued_by_ems",
        "ems_issued",
    }
)
EXPECTED_CENSUS: Final[dict] = {"json_files": 34, "ems_class_fixture_files": 2}


def _walk_json(node: object, relative: str, problems: list[str]) -> None:
    if isinstance(node, dict):
        for key, value in node.items():
            if key in EMS_RECORD_LIKE_KEYS:
                problems.append(f"{relative}: EMS-record-like key {key}")
            if key == "issuer" and value == EMS_ISSUER:
                problems.append(f"{relative}: issuer is {EMS_ISSUER}")
            _walk_json(value, relative, problems)
    elif isinstance(node, list):
        for item in node:
            _walk_json(item, relative, problems)


def _files(root: Path) -> list[Path]:
    return sorted(
        path
        for path in root.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    )


def _parsed(path: Path) -> tuple[object, bool]:
    try:
        return json.loads(path.read_bytes().decode("utf-8")), True
    except (ValueError, UnicodeDecodeError):
        return None, False


def _is_ems_class_fixture(relative: Path, document: object) -> bool:
    parts = relative.parts
    in_ems_directory = any(a == "demo2" and b == "ems" for a, b in pairwise(parts))
    declared = isinstance(document, dict) and document.get("evidence_source_class") == EMS_CLASS
    return in_ems_directory or declared


def fixture_sweep_problems(root: Path) -> list[str]:
    """Every problem found under `root`; the one entry point of the sweep."""
    problems: list[str] = []
    for path in _files(root):
        relative = path.relative_to(root)
        document = None
        if path.suffix == ".json":
            document, parsed = _parsed(path)
            if not parsed:
                problems.append(f"{relative.as_posix()}: unparseable JSON")
            else:
                _walk_json(document, relative.as_posix(), problems)
        marker = FIXTURE_MARKER.encode("ascii")
        if _is_ems_class_fixture(relative, document) and marker not in path.read_bytes():
            problems.append(f"{relative.as_posix()}: EMS-class fixture lacks the marker")
    return problems


def fixture_sweep_census(root: Path) -> dict:
    json_files = 0
    ems_files = 0
    for path in _files(root):
        document = None
        if path.suffix == ".json":
            json_files += 1
            document, _parsed_ok = _parsed(path)
        if _is_ems_class_fixture(path.relative_to(root), document):
            ems_files += 1
    return {"json_files": json_files, "ems_class_fixture_files": ems_files}


def _write(root: Path, relative: str, content: object) -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    text = content if isinstance(content, str) else json.dumps(content, indent=2) + "\n"
    path.write_bytes(text.encode("utf-8"))


def _clean_sidecar(cls: str = "EMS_SERVICE_EVIDENCE") -> dict:
    return {
        "evidence_source_class": cls,
        "fixture_marker": FIXTURE_MARKER,
        "provenance": {"issuer": "FIXTURE_SYNTHETIC", "supplied_by": "x", "original_locator": "y"},
    }


def test_no_fixture_carries_an_ems_issued_record() -> None:
    assert fixture_sweep_problems(FIXTURE_TREE) == []
    assert fixture_sweep_census(FIXTURE_TREE) == EXPECTED_CENSUS


def test_the_fixture_sweep_fires_on_a_planted_ems_issued_fixture(tmp_path: Path) -> None:
    planted = _clean_sidecar()
    planted["provenance"]["issuer"] = EMS_ISSUER
    _write(tmp_path, "demo2/service/supplied.json", planted)
    problems = fixture_sweep_problems(tmp_path)
    assert problems == [f"demo2/service/supplied.json: issuer is {EMS_ISSUER}"]


@pytest.mark.parametrize("key", sorted(EMS_RECORD_LIKE_KEYS))
def test_the_fixture_sweep_fires_on_a_planted_ems_record_like_key(tmp_path: Path, key: str) -> None:
    planted = {"outer": {"inner": {key: "x"}}}
    _write(tmp_path, "demo2/service/planted.json", planted)
    assert fixture_sweep_problems(tmp_path) == [
        f"demo2/service/planted.json: EMS-record-like key {key}"
    ]


def test_the_fixture_sweep_fires_on_an_unmarked_ems_class_fixture(tmp_path: Path) -> None:
    _write(tmp_path, "demo2/ems/artifact.txt", "an artifact with no marker")
    unmarked = {"evidence_source_class": EMS_CLASS, "slot_id": "S_X"}
    _write(tmp_path, "other/declared.json", unmarked)
    assert fixture_sweep_problems(tmp_path) == [
        "demo2/ems/artifact.txt: EMS-class fixture lacks the marker",
        "other/declared.json: EMS-class fixture lacks the marker",
    ]
    _write(tmp_path, "unparseable.json", "{not json")
    assert "unparseable.json: unparseable JSON" in fixture_sweep_problems(tmp_path)


def test_the_fixture_sweep_passes_a_clean_planted_tree(tmp_path: Path) -> None:
    _write(tmp_path, "demo2/service/supplied.json", _clean_sidecar())
    _write(tmp_path, "demo2/ems/supplied.json", _clean_sidecar(EMS_CLASS))
    _write(tmp_path, "demo2/ems/artifact.txt", FIXTURE_MARKER + "; planted")
    assert fixture_sweep_problems(tmp_path) == []
    assert fixture_sweep_census(tmp_path) == {"json_files": 2, "ems_class_fixture_files": 2}
