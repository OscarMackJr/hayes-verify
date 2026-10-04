"""Committed, re-runnable field-length measurement builder (34-01, DESIGN-04, D34-01..D34-04).

Not a test file itself. It measures, for each source, per string field: count, minimum and maximum
length and a character class, and the source's sha256. Only lengths, counts and the class are
retained; no value from any source is kept, returned, printed or raised.

Sources: committed records and the EMS git objects at `CONFIRMED_EMS_PIN` (read by object id only,
never the working tree), plus the sealed DEMO-1B package, which is read for lengths only.

Writer (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0, 'tests'); \\
        import demo1b_sealed_package as s, demo3_field_measurement as m; \\
        m.write_measurement(repository_root=m.REPO_ROOT, ems_root=m.EMS_ROOT, \\
        sealed_run_directory=s.SEALED_RUN_DIRECTORY)"
"""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Iterable
from pathlib import Path
from typing import Final

import demo1b_sealed_package as sealed
import yaml
from demo3_schema_checks import NO_REAL_EXEMPLAR_KINDS, STRUCTURAL_PATTERN, canonical_text

from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_profile_approval_gate as gate
from hayes_verify.demo1a_applicability_resolution import CONFIRMED_EMS_PIN

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
EMS_ROOT: Final[Path] = REPO_ROOT.parent / "ems"
MEASUREMENT_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "FIELD_LENGTH_MEASUREMENT.json"
MEASUREMENT_SCHEMA_PATH: Final[Path] = (
    REPO_ROOT / "docs" / "demo3" / "FIELD_LENGTH_MEASUREMENT.schema.json"
)

EMS_DOCUMENT_PATHS: Final[tuple[str, ...]] = (
    "registry/archive_assessment_applicability_authority.json",
    "registry/control_catalog.yaml",
    "registry/control_scope_registry.yaml",
)

_REAL_RECORD: Final[str] = "REAL_COMMITTED_RECORD"
_REAL_EMS: Final[str] = "REAL_EMS_AT_PIN"
_REAL_SEALED: Final[str] = "REAL_SEALED_RUN_LENGTHS_ONLY"
_SYNTHETIC: Final[str] = "SYNTHETIC_COMMITTED_FIXTURE"
_AT_HEAD: Final[str] = "COMMITTED_FILE_AT_HEAD"
_AT_PIN: Final[str] = "GIT_OBJECT_AT_EMS_PIN"
_SEALED_BASIS: Final[str] = "SEALED_PACKAGE_LENGTHS_ONLY"
_SEALED_ID: Final[str] = "DEMO1B_SEALED_PACKAGE"

SOURCES: Final[tuple[tuple[str, str, str, str], ...]] = (
    (
        "APPROVED_PROFILE",
        _REAL_RECORD,
        _AT_HEAD,
        "docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json",
    ),
    ("EMS_APPLICABILITY_AUTHORITY", _REAL_EMS, _AT_PIN, EMS_DOCUMENT_PATHS[0]),
    ("EMS_CONTROL_CATALOG", _REAL_EMS, _AT_PIN, EMS_DOCUMENT_PATHS[1]),
    ("EMS_SCOPE_REGISTRY", _REAL_EMS, _AT_PIN, EMS_DOCUMENT_PATHS[2]),
    ("DEMO0_REPORT_NARRATIVE", _REAL_RECORD, _AT_HEAD, "docs/demo/DEMO_0_REPORT_NARRATIVE.json"),
    ("W1_PREDICTION", _REAL_RECORD, _AT_HEAD, "docs/demo1b/DEMO_1B_W1_PREDICTION.json"),
    ("ACCEPTANCE_PACKET", _REAL_RECORD, _AT_HEAD, "docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json"),
    ("ACCEPTANCE_RECORD", _REAL_RECORD, _AT_HEAD, "docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json"),
    (
        "TRANSPORT_CORPUS",
        _SYNTHETIC,
        _AT_HEAD,
        "tests/fixtures/demo1b/transport/recorded_responses.json",
    ),
    (
        _SEALED_ID,
        _REAL_SEALED,
        _SEALED_BASIS,
        "tests/demo1b_sealed_package.py:SEALED_RUN_DIRECTORY/package.json",
    ),
)

_CLASS_ORDER: Final[tuple[tuple[str, str | None], ...]] = (
    ("DIGITS", r"[0-9]+"),
    ("LOWER_HEX", r"[0-9a-f]+"),
    ("UPPER_SNAKE", r"[A-Z][A-Z0-9_]*"),
    ("UPPER_HYPHENATED_ID", r"[A-Z0-9]+(?:-[A-Z0-9]+)+"),
    ("LOWER_SNAKE", r"[a-z][a-z0-9_]*"),
    ("UTC_TIMESTAMP", r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z"),
    ("PRINTABLE_ASCII_TEXT", r"[\x20-\x7e]*"),
    ("NON_ASCII_TEXT", None),
)
_KEY_SHAPE: Final[re.Pattern[str]] = re.compile(r"[a-z_][a-z0-9_]*")


def _matching_classes(value: str) -> frozenset[str]:
    return frozenset(
        name
        for name, pattern in _CLASS_ORDER
        if pattern is None or re.fullmatch(pattern, value) is not None
    )


def _first_class(shared: frozenset[str]) -> str:
    for name, _pattern in _CLASS_ORDER:
        if name in shared:
            return name
    return _CLASS_ORDER[-1][0]


def character_class(values: Iterable[str]) -> str:
    """The first class, in the pinned order, that every value matches."""
    shared = frozenset(name for name, _pattern in _CLASS_ORDER)
    for value in values:
        shared = shared & _matching_classes(value)
    return _first_class(shared)


def field_statistics(document: object) -> list[dict]:
    """One entry per string-leaf path, sorted by path: count, min and max length, class. A key
    that is not a plain lower-case name is written `*`. No value is kept or returned."""
    seen: dict[str, list] = {}

    def _record(path: str, text: str) -> None:
        size = len(text)
        classes = _matching_classes(text)
        if path not in seen:
            seen[path] = [0, size, size, classes]
        slot = seen[path]
        slot[0] += 1
        slot[1] = min(slot[1], size)
        slot[2] = max(slot[2], size)
        slot[3] = slot[3] & classes

    def _descend(node: object, path: str) -> None:
        if isinstance(node, str):
            _record(path, node)
        elif isinstance(node, dict):
            for key, value in node.items():
                named = isinstance(key, str) and _KEY_SHAPE.fullmatch(key) is not None
                segment = key if named else "*"
                _descend(value, f"{path}.{segment}" if path else segment)
        elif isinstance(node, list):
            for item in node:
                _descend(item, path + "[]")

    _descend(document, "")
    return [
        {
            "field": path,
            "count": slot[0],
            "min_length": slot[1],
            "max_length": slot[2],
            "character_class": _first_class(slot[3]),
        }
        for path, slot in sorted(seen.items())
    ]


def approved_profile(*, repository_root: Path) -> dict:
    """The developer-approved profile, reachable from this repository's own HEAD."""
    return gate.load_approved_profile(
        repository_root=repository_root,
        reachable_from=reader.resolve_head_commit(repository_root=repository_root),
    )


def ems_documents_at_pin(*, ems_root: Path) -> dict[str, tuple[str, bytes]]:
    """Each EMS document as `(blob_id, bytes)` at `CONFIRMED_EMS_PIN`, by object id only."""
    blobs = reader.walk_blobs(CONFIRMED_EMS_PIN, repository_root=ems_root)
    documents: dict[str, tuple[str, bytes]] = {}
    for path in EMS_DOCUMENT_PATHS:
        blob_id = blobs[path][1]
        documents[path] = (blob_id, reader.read_blob_bytes(blob_id, repository_root=ems_root))
    return documents


def _row(source_id: str) -> tuple[str, str, str, str]:
    return next(row for row in SOURCES if row[0] == source_id)


def _source_entry(source_id: str, digest: str, fields: list[dict]) -> dict:
    _id, kind, basis, locator = _row(source_id)
    return {
        "source_id": source_id,
        "exemplar_kind": kind,
        "read_basis": basis,
        "locator": locator,
        "sha256": digest,
        "fields": fields,
    }


def _parse(locator: str, raw: bytes) -> object:
    if locator.endswith(".yaml"):
        return yaml.safe_load(raw)
    return json.loads(raw)


def build_committed_sources_measurement(*, repository_root: Path, ems_root: Path) -> list[dict]:
    """One entry per non-sealed source, in table order."""
    ems = ems_documents_at_pin(ems_root=ems_root)
    entries: list[dict] = []
    for source_id, _kind, basis, locator in SOURCES:
        if basis == _SEALED_BASIS:
            continue
        raw = ems[locator][1] if basis == _AT_PIN else (repository_root / locator).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        entries.append(_source_entry(source_id, digest, field_statistics(_parse(locator, raw))))
    return entries


def build_sealed_source_measurement(run_directory: Path) -> dict:
    """Lengths of `package.json` only; never the retained responses."""
    try:
        raw = (Path(run_directory) / "package.json").read_bytes()
        document = json.loads(raw)
        fields = field_statistics(document)
        digest = sealed.sha256_hex(raw)
    except Exception:  # noqa: BLE001
        raise sealed.SealedPackageMalformedError("sealed package unreadable") from None
    return _source_entry(_SEALED_ID, digest, fields)


def assemble_measurement(committed_sources: list[dict], sealed_source: dict) -> dict:
    by_id = {entry["source_id"]: entry for entry in [*committed_sources, sealed_source]}
    return {
        "measurement_kind": "DEMO3_FIELD_LENGTH_MEASUREMENT",
        "schema_version": "1",
        "ems_pin": CONFIRMED_EMS_PIN,
        "statement": (
            "Lengths, character classes and counts only. "
            "No value from any source is recorded here."
        ),
        "sources": [by_id[row[0]] for row in SOURCES],
        "no_real_exemplar": [
            {
                "field_kind": kind,
                "basis": "STRUCTURAL_NOT_MEASURED",
                "structural_pattern": STRUCTURAL_PATTERN,
            }
            for kind in NO_REAL_EXEMPLAR_KINDS
        ],
    }


def write_measurement(*, repository_root: Path, ems_root: Path, sealed_run_directory: Path) -> None:
    """Refuses, never fabricates, when the sealed package is absent."""
    if sealed.package_is_absent(sealed_run_directory):
        raise RuntimeError("sealed package absent: measurement not written")
    document = assemble_measurement(
        build_committed_sources_measurement(repository_root=repository_root, ems_root=ems_root),
        build_sealed_source_measurement(sealed_run_directory),
    )
    MEASUREMENT_PATH.parent.mkdir(parents=True, exist_ok=True)
    MEASUREMENT_PATH.write_bytes(canonical_text(document).encode("utf-8"))
