"""SC2 / ACQ-04 / D35-08: no fixture anywhere carries a fabricated EMS-issued record.

One sweep, `fixture_sweep_problems`, serves both the real tree and every planted tree. Planted
controls are built in `tmp_path` from string fragments and are never committed under the swept tree.
Nothing here is a developer ruling.
"""

from __future__ import annotations

import json
import re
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

# 35-07 (R35-G1, CR35-11): keys compare case- and underscore-insensitively, an issuer is read as
# text in any non-JSON file, and a class declaration counts at any depth.
_NORMALISED_RECORD_LIKE_KEYS: Final[frozenset[str]] = frozenset(
    key.replace("_", "").lower() for key in EMS_RECORD_LIKE_KEYS
)
_ISSUER_TEXT: Final[re.Pattern[str]] = re.compile(
    r"issuer\s*[:=]\s*[\"']?" + re.escape(EMS_ISSUER), re.IGNORECASE
)

# 35-09 (R35-G4, CR35R2-W4): in a file that is not a `.json` file, a JSON-shaped or YAML block-form
# issuer, an EMS-class declaration and a record-like key are all read as text.
# 35-11 (R35-G6, CR35R3-W3): a flow sequence and a later sequence member are read too.
_VALUE_LEAD: Final[str] = (
    r"[\"']?\s*[:=]\s*"
    r"(?:[>|][-+]?\s*|(?:-[ \t]+\S[^\n]*\n[ \t]*)*-\s+|\[(?:[^\]]*?,\s*)?)?"
    r"[\"']?"
)
_ISSUER_TEXT_ANY_FORM: Final[re.Pattern[str]] = re.compile(
    r"issuer" + _VALUE_LEAD + re.escape(EMS_ISSUER), re.IGNORECASE
)
_EMS_CLASS_TEXT: Final[re.Pattern[str]] = re.compile(
    r"evidence_?source_?class" + _VALUE_LEAD + re.escape(EMS_CLASS), re.IGNORECASE
)
_TEXT_KEY: Final[re.Pattern[str]] = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)[\"']?\s*[:=]")


# 35-11 (R35-G6, CR35R3-W3): a list value is read member by member.
def _names_the_value(value: object, wanted: str) -> bool:
    members = value if isinstance(value, list) else [value]
    return any(str(member).strip().upper() == wanted for member in members)


def _declares_ems_class(node: object) -> bool:
    if isinstance(node, dict):
        for key, value in node.items():
            declared = str(key).replace("_", "").lower() == "evidencesourceclass"
            if declared and _names_the_value(value, EMS_CLASS):
                return True
            if _declares_ems_class(value):
                return True
    elif isinstance(node, list):
        return any(_declares_ems_class(item) for item in node)
    return False


def _carries_the_marker(document: object, data: bytes) -> bool:
    """A JSON object holds the marker as its top-level `fixture_marker`; any other file starts
    with it."""
    if isinstance(document, dict):
        return document.get("fixture_marker") == FIXTURE_MARKER
    return data.startswith(FIXTURE_MARKER.encode("ascii"))


def _walk_json(node: object, relative: str, problems: list[str]) -> None:
    if isinstance(node, dict):
        for key, value in node.items():
            if str(key).replace("_", "").lower() in _NORMALISED_RECORD_LIKE_KEYS:
                problems.append(f"{relative}: EMS-record-like key {key}")
            if str(key).lower() == "issuer" and _names_the_value(value, EMS_ISSUER):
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


def _is_ems_class_fixture(relative: Path, document: object, text: str | None = None) -> bool:
    parts = relative.parts
    in_ems_directory = any(a == "demo2" and b == "ems" for a, b in pairwise(parts))
    in_text = text is not None and _EMS_CLASS_TEXT.search(text) is not None
    return in_ems_directory or _declares_ems_class(document) or in_text


def fixture_sweep_problems(root: Path) -> list[str]:
    """Every problem found under `root`; the one entry point of the sweep."""
    problems: list[str] = []
    for path in _files(root):
        relative = path.relative_to(root)
        document = None
        text = None
        if path.suffix.lower() == ".json":
            document, parsed = _parsed(path)
            if not parsed:
                problems.append(f"{relative.as_posix()}: unparseable JSON")
            else:
                _walk_json(document, relative.as_posix(), problems)
        else:
            text = path.read_bytes().decode("utf-8", errors="replace")
            for token in _TEXT_KEY.findall(text):
                if token.replace("_", "").lower() in _NORMALISED_RECORD_LIKE_KEYS:
                    problems.append(f"{relative.as_posix()}: EMS-record-like key {token}")
            if _ISSUER_TEXT.search(text) or _ISSUER_TEXT_ANY_FORM.search(text):
                problems.append(f"{relative.as_posix()}: issuer is {EMS_ISSUER}")
        is_ems_class = _is_ems_class_fixture(relative, document, text)
        if is_ems_class and not _carries_the_marker(document, path.read_bytes()):
            problems.append(f"{relative.as_posix()}: EMS-class fixture lacks the marker")
    return problems


def fixture_sweep_census(root: Path) -> dict:
    json_files = 0
    ems_files = 0
    for path in _files(root):
        document = None
        text = None
        if path.suffix.lower() == ".json":
            json_files += 1
            document, _parsed_ok = _parsed(path)
        else:
            text = path.read_bytes().decode("utf-8", errors="replace")
        if _is_ems_class_fixture(path.relative_to(root), document, text):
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


# ---------------------------------------------------------------------------------------------
# 35-07 (R35-G1, CR35-11): the evasions the review names
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "issuer",
    [
        pytest.param(EMS_ISSUER.lower(), id="ems"),
        pytest.param(EMS_ISSUER.capitalize(), id="Ems"),
        pytest.param(EMS_ISSUER + " ", id="trailing-space"),
        pytest.param(" " + EMS_ISSUER.lower(), id="leading-space"),
    ],
)
def test_the_fixture_sweep_fires_on_a_case_or_whitespace_variant_issuer(
    tmp_path: Path, issuer: str
) -> None:
    planted = _clean_sidecar()
    planted["provenance"]["issuer"] = issuer
    _write(tmp_path, "demo2/service/supplied.json", planted)
    assert fixture_sweep_problems(tmp_path) == [
        f"demo2/service/supplied.json: issuer is {EMS_ISSUER}"
    ]


@pytest.mark.parametrize("key", ["Findings", "scanResults", "ScanRun", "ISSUED_BY", "emsSignature"])
def test_the_fixture_sweep_fires_on_a_case_variant_record_like_key(
    tmp_path: Path, key: str
) -> None:
    _write(tmp_path, "demo2/service/planted.json", {"outer": {key: "x"}})
    assert fixture_sweep_problems(tmp_path) == [
        f"demo2/service/planted.json: EMS-record-like key {key}"
    ]


@pytest.mark.parametrize(
    ("relative", "text"),
    [
        pytest.param("demo2/service/supplied.yaml", f"issuer: {EMS_ISSUER}\n", id="yaml"),
        pytest.param(
            "demo2/service/notes.txt", f"Issuer = '{EMS_ISSUER.lower()}'\n", id="txt"
        ),
        pytest.param("other/x.toml", f'issuer="{EMS_ISSUER}"\n', id="toml"),
    ],
)
def test_the_fixture_sweep_fires_on_an_ems_issuer_in_a_non_json_file(
    tmp_path: Path, relative: str, text: str
) -> None:
    _write(tmp_path, relative, text)
    assert fixture_sweep_problems(tmp_path) == [f"{relative}: issuer is {EMS_ISSUER}"]


def test_the_fixture_sweep_requires_the_marker_as_a_prefix(tmp_path: Path) -> None:
    _write(tmp_path, "demo2/ems/artifact.txt", "preface; " + FIXTURE_MARKER)
    nested = {"evidence_source_class": EMS_CLASS, "wrapper": {"fixture_marker": FIXTURE_MARKER}}
    _write(tmp_path, "other/nested-marker.json", nested)
    assert fixture_sweep_problems(tmp_path) == [
        "demo2/ems/artifact.txt: EMS-class fixture lacks the marker",
        "other/nested-marker.json: EMS-class fixture lacks the marker",
    ]
    prefixed = tmp_path / "demo2" / "ems" / "artifact.txt"
    prefixed.write_bytes((FIXTURE_MARKER + "; planted").encode("utf-8"))
    top_level = {"evidence_source_class": EMS_CLASS, "fixture_marker": FIXTURE_MARKER}
    _write(tmp_path, "other/nested-marker.json", top_level)
    assert fixture_sweep_problems(tmp_path) == []


def test_the_fixture_sweep_recognises_a_nested_ems_class_declaration(tmp_path: Path) -> None:
    _write(tmp_path, "other/nested.json", {"records": [{"evidence_source_class": EMS_CLASS}]})
    assert fixture_sweep_problems(tmp_path) == [
        "other/nested.json: EMS-class fixture lacks the marker"
    ]
    assert fixture_sweep_census(tmp_path) == {"json_files": 1, "ems_class_fixture_files": 1}


# ---------------------------------------------------------------------------------------------
# 35-09 (R35-G4, CR35R2-W4): what the sweep missed outside a `.json` file
# ---------------------------------------------------------------------------------------------


def _ems_sidecar_text() -> str:
    planted = _clean_sidecar()
    planted["provenance"]["issuer"] = EMS_ISSUER
    return json.dumps(planted, indent=2) + "\n"


@pytest.mark.parametrize(
    ("relative", "text"),
    [
        pytest.param(
            "demo2/service/supplied.jsonl", '{"issuer": "' + EMS_ISSUER + '"}\n', id="jsonl"
        ),
        pytest.param(
            "demo2/service/supplied.ndjson",
            '{"issuer" : "' + EMS_ISSUER.lower() + '"}\n',
            id="ndjson-spaced",
        ),
        pytest.param("demo2/service/supplied.txt", _ems_sidecar_text(), id="txt-sidecar-copy"),
        pytest.param(
            "demo2/service/SUPPLIED.JSON", _ems_sidecar_text(), id="uppercase-json-suffix"
        ),
        pytest.param(
            "demo2/service/supplied.yaml", "issuer: >-\n  " + EMS_ISSUER + "\n", id="yaml-folded"
        ),
        pytest.param(
            "demo2/service/supplied.yaml", "issuer:\n  - " + EMS_ISSUER + "\n", id="yaml-sequence"
        ),
    ],
)
def test_the_fixture_sweep_fires_on_a_json_shaped_issuer_outside_a_json_file(
    tmp_path: Path, relative: str, text: str
) -> None:
    _write(tmp_path, relative, text)
    assert fixture_sweep_problems(tmp_path) == [f"{relative}: issuer is {EMS_ISSUER}"]


_CLASS_JSON_TEXT = json.dumps({"evidence_source_class": EMS_CLASS}) + "\n"
_CLASS_JSON_MARKED_TEXT = (
    json.dumps({"evidence_source_class": EMS_CLASS, "fixture_marker": FIXTURE_MARKER}) + "\n"
)


@pytest.mark.parametrize(
    ("relative", "text", "marked_text"),
    [
        pytest.param(
            "other/x.yaml",
            f"evidence_source_class: {EMS_CLASS}\n",
            FIXTURE_MARKER + f"\nevidence_source_class: {EMS_CLASS}\n",
            id="yaml",
        ),
        pytest.param(
            "other/x.jsonl",
            '{"evidence_source_class": "' + EMS_CLASS + '"}\n',
            FIXTURE_MARKER + '\n{"evidence_source_class": "' + EMS_CLASS + '"}\n',
            id="jsonl",
        ),
        pytest.param(
            "other/x.toml",
            'evidenceSourceClass = "' + EMS_CLASS.lower() + '"\n',
            FIXTURE_MARKER + '\nevidenceSourceClass = "' + EMS_CLASS.lower() + '"\n',
            id="camel-case-toml",
        ),
        pytest.param(
            "other/X.JSON", _CLASS_JSON_TEXT, _CLASS_JSON_MARKED_TEXT, id="uppercase-json-suffix"
        ),
    ],
)
def test_the_fixture_sweep_recognises_an_ems_class_declared_outside_a_json_file(
    tmp_path: Path, relative: str, text: str, marked_text: str
) -> None:
    census = {
        "json_files": 1 if relative.lower().endswith(".json") else 0,
        "ems_class_fixture_files": 1,
    }
    _write(tmp_path, relative, text)
    assert fixture_sweep_problems(tmp_path) == [f"{relative}: EMS-class fixture lacks the marker"]
    assert fixture_sweep_census(tmp_path) == census
    _write(tmp_path, relative, marked_text)
    assert fixture_sweep_problems(tmp_path) == []
    assert fixture_sweep_census(tmp_path) == census


@pytest.mark.parametrize(
    ("relative", "text", "token"),
    [
        pytest.param("demo2/service/x.yaml", "findings:\n  - x\n", "findings", id="yaml"),
        pytest.param("demo2/service/x.toml", 'scan_id = "x"\n', "scan_id", id="toml"),
        pytest.param(
            "demo2/service/x.jsonl", '{"emsSignature": "x"}\n', "emsSignature", id="jsonl"
        ),
        pytest.param("demo2/service/x.txt", "Issued_By: x\n", "Issued_By", id="txt"),
    ],
)
def test_the_fixture_sweep_fires_on_a_record_like_key_outside_a_json_file(
    tmp_path: Path, relative: str, text: str, token: str
) -> None:
    _write(tmp_path, relative, text)
    assert fixture_sweep_problems(tmp_path) == [f"{relative}: EMS-record-like key {token}"]


def test_the_fixture_sweep_passes_a_clean_non_json_planted_tree(tmp_path: Path) -> None:
    _write(tmp_path, "demo2/ems/artifact.txt", FIXTURE_MARKER + "; planted")
    notes = (
        "issuer: FIXTURE_SYNTHETIC\n"
        "evidence_source_class: EMS_SERVICE_EVIDENCE\n"
        "note: a signed-off scan is not a record\n"
    )
    _write(tmp_path, "other/notes.yaml", notes)
    assert fixture_sweep_problems(tmp_path) == []
    assert fixture_sweep_census(tmp_path) == {"json_files": 0, "ems_class_fixture_files": 1}


# ---------------------------------------------------------------------------------------------
# 35-11 (R35-G6, CR35R3-W3): a list-valued issuer or class declaration
# ---------------------------------------------------------------------------------------------

_LIST_ISSUER_CASES = [
    pytest.param(
        "demo2/service/a.json",
        json.dumps({"provenance": {"issuer": [EMS_ISSUER]}}) + "\n",
        id="json-list",
    ),
    pytest.param(
        "demo2/service/a.json",
        json.dumps({"provenance": {"issuer": ["OWNER", EMS_ISSUER]}}) + "\n",
        id="json-list-later-member",
    ),
    pytest.param("demo2/service/a.yaml", f"issuer: [{EMS_ISSUER}]\n", id="yaml-flow"),
    pytest.param("demo2/service/a.yaml", f'issuer: ["{EMS_ISSUER}"]\n', id="yaml-flow-quoted"),
    pytest.param(
        "demo2/service/a.yaml", f"issuer: [OWNER, {EMS_ISSUER}]\n", id="yaml-flow-later-member"
    ),
    pytest.param(
        "demo2/service/a.yaml",
        f"issuer:\n  - OWNER\n  - {EMS_ISSUER}\n",
        id="yaml-block-later-member",
    ),
    pytest.param(
        "demo2/service/a.jsonl", json.dumps({"issuer": [EMS_ISSUER]}) + "\n", id="jsonl-list"
    ),
]

_LIST_CLASS_CASES = [
    pytest.param(
        "other/a.json", json.dumps({"evidence_source_class": [EMS_CLASS]}) + "\n", id="json-list"
    ),
    pytest.param(
        "other/a.json",
        json.dumps({"evidence_source_class": ["EMS_SERVICE_EVIDENCE", EMS_CLASS]}) + "\n",
        id="json-list-later-member",
    ),
    pytest.param("other/a.yaml", f"evidence_source_class: [{EMS_CLASS}]\n", id="yaml-flow"),
    pytest.param(
        "other/a.yaml", f'evidence_source_class: ["{EMS_CLASS}"]\n', id="yaml-flow-quoted"
    ),
    pytest.param(
        "other/a.yaml",
        f"evidence_source_class: [EMS_SERVICE_EVIDENCE, {EMS_CLASS}]\n",
        id="yaml-flow-later-member",
    ),
    pytest.param("other/a.yaml", f"evidence_source_class:\n  - {EMS_CLASS}\n", id="yaml-block"),
    pytest.param(
        "other/a.yaml",
        f"evidence_source_class:\n  - EMS_SERVICE_EVIDENCE\n  - {EMS_CLASS}\n",
        id="yaml-block-later-member",
    ),
]


def _marked_class_text(relative: str, text: str) -> str:
    if relative.endswith(".json"):
        return json.dumps(dict(json.loads(text), fixture_marker=FIXTURE_MARKER)) + "\n"
    return FIXTURE_MARKER + "\n" + text


@pytest.mark.parametrize(("relative", "text"), _LIST_ISSUER_CASES)
def test_the_fixture_sweep_fires_on_a_list_valued_ems_issuer(
    tmp_path: Path, relative: str, text: str
) -> None:
    _write(tmp_path, relative, text)
    assert fixture_sweep_problems(tmp_path) == [f"{relative}: issuer is {EMS_ISSUER}"]


@pytest.mark.parametrize(("relative", "text"), _LIST_CLASS_CASES)
def test_the_fixture_sweep_recognises_a_list_valued_ems_class_declaration(
    tmp_path: Path, relative: str, text: str
) -> None:
    census = {
        "json_files": 1 if relative.endswith(".json") else 0,
        "ems_class_fixture_files": 1,
    }
    _write(tmp_path, relative, text)
    assert fixture_sweep_problems(tmp_path) == [f"{relative}: EMS-class fixture lacks the marker"]
    assert fixture_sweep_census(tmp_path) == census
    _write(tmp_path, relative, _marked_class_text(relative, text))
    assert fixture_sweep_problems(tmp_path) == []
    assert fixture_sweep_census(tmp_path) == census


def test_the_fixture_sweep_passes_a_clean_list_valued_tree(tmp_path: Path) -> None:
    clean_yaml = (
        "issuer: [OWNER, FIXTURE_SYNTHETIC]\nevidence_source_class: [EMS_SERVICE_EVIDENCE]\n"
    )
    _write(tmp_path, "other/a.yaml", clean_yaml)
    clean_json = {"issuer": ["OWNER"], "evidence_source_class": ["EMS_SERVICE_EVIDENCE"]}
    _write(tmp_path, "other/b.json", clean_json)
    clean_block = "issuer:\n  - OWNER\n  - FIXTURE_SYNTHETIC\nnote: [a, b]\n"
    _write(tmp_path, "other/c.yaml", clean_block)
    assert fixture_sweep_problems(tmp_path) == []
    assert fixture_sweep_census(tmp_path) == {"json_files": 1, "ems_class_fixture_files": 0}
