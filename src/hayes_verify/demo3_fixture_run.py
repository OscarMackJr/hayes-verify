"""The fixture entry for the 21-control run (D37-02, D37-06). Assembly half only.

`build_document` takes a fixture directory, the applicability records and a repository root. It
checks the manifest and the bound records, runs acquisition, the collectors and the evaluators over
the fixture content, and returns one schema-valid document. It writes nothing; the document kind
follows the stamps on the applicability records, never a flag the caller passes. A run over real
authority records gives the package kind. A run over stand-in records gives the test-only kind.
The stand-in itself lives outside this layer and reaches this module only as an argument.

Every refusal is a `FixtureRunRefusedError` whose `code` is one of `ASSEMBLY_REFUSAL_CODES`. Each
check is a module-level predicate looked up by name at call time, in the order of
`_ASSEMBLY_CHECKS`. A result's outcome is stored untouched inside the evaluator wrapper and is
never read, compared or spelled here.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

import hayes_verify.demo2_evidence_acquisition as acquisition
import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators
from hayes_verify.aa4_run_record_sink import serialize_record
from hayes_verify.demo2_supplied_artifact_seam import SuppliedArtifactSeam

MODULE_NAME: Final[str] = "demo3_fixture_run"
SCHEMA_VERSION: Final[str] = "1"
PACKAGE_KIND: Final[str] = "DEMO3_FIXTURE_RUN_PACKAGE"
TEST_ONLY_ARTIFACT_KIND: Final[str] = "DEMO3_FIXTURE_RUN_TEST_ONLY_ARTIFACT"
FIXTURE_STATEMENT: Final[str] = (
    "This document was produced by a fixture run over committed fixtures. It is not a live "
    "assessment. It carries no aggregate score and no compliance claim."
)
TEST_ONLY_STATEMENT: Final[str] = (
    "This artifact was produced under the test-only applicability stand-in. It is not a package "
    "and it is not an assessment of any target."
)
MANIFEST_NAME: Final[str] = "manifest.json"
DESIGN_RECORD_RELATIVE_PATH: Final[str] = "docs/demo3/PER_CONTROL_DESIGN_RECORD.json"
DESIGN_RULING_RELATIVE_PATH: Final[str] = "docs/demo3/DESIGN_RULING_RECORD.json"
CRITERIA_RECORD_RELATIVE_PATH: Final[str] = "docs/demo3/CRITERIA_RULING_RECORD.json"
PACKAGE_SCHEMA_RELATIVE_PATH: Final[str] = "docs/demo3/FIXTURE_RUN_PACKAGE.schema.json"
TEST_ONLY_SCHEMA_RELATIVE_PATH: Final[str] = "docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json"

FIXTURE_MANIFEST_UNUSABLE: Final[str] = "FIXTURE_MANIFEST_UNUSABLE"
BOUND_INPUT_UNREADABLE: Final[str] = "BOUND_INPUT_UNREADABLE"
APPLICABILITY_STAMPS_NOT_UNIFORM: Final[str] = "APPLICABILITY_STAMPS_NOT_UNIFORM"
SOURCE_NAMES_NO_SINGLE_SLOT: Final[str] = "SOURCE_NAMES_NO_SINGLE_SLOT"
OBSERVATION_BINDING_BROKEN: Final[str] = "OBSERVATION_BINDING_BROKEN"
RESULT_COUNT_UNEXPECTED: Final[str] = "RESULT_COUNT_UNEXPECTED"
DOCUMENT_SCHEMA_INVALID: Final[str] = "DOCUMENT_SCHEMA_INVALID"

_ASSEMBLY_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (FIXTURE_MANIFEST_UNUSABLE, "_manifest_usable"),
    (BOUND_INPUT_UNREADABLE, "_bound_inputs_readable"),
    (APPLICABILITY_STAMPS_NOT_UNIFORM, "_stamps_uniform"),
    (SOURCE_NAMES_NO_SINGLE_SLOT, "_sources_name_one_slot"),
    (OBSERVATION_BINDING_BROKEN, "_observations_bound"),
    (RESULT_COUNT_UNEXPECTED, "_result_count_expected"),
    (DOCUMENT_SCHEMA_INVALID, "_document_valid"),
)
ASSEMBLY_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _name in _ASSEMBLY_CHECKS)

_MANIFEST_KEYS: Final[frozenset[str]] = frozenset(
    {"fixture_id", "fixture_marker", "target", "minimum_counts", "records", "supplied"}
)
_TARGET_KEYS: Final[frozenset[str]] = frozenset({"commit_sha", "repository_name"})
_RECORD_KEYS: Final[frozenset[str]] = frozenset(
    {
        "evidence_record_id",
        "evidence_source_class",
        "slot_id",
        "source",
        "acquisition_method",
        "recorded_at_utc",
        "content_text",
    }
)
_SUPPLIED_KEYS: Final[frozenset[str]] = frozenset(
    {
        "evidence_source_class",
        "slot_id",
        "control_id",
        "evidence_record_id",
        "recorded_at_utc",
        "source",
        "supplied_digest",
        "provenance",
        "artifact_text",
    }
)
_PROVIDER_KEYWORDS: Final[tuple[str, ...]] = (
    "repository_evidence_provider",
    "platform_evidence_provider",
    "service_evidence_provider",
    "organizational_evidence_provider",
    "application_evidence_provider",
    "ems_evidence_provider",
)
_BOUND_RECORD_PATHS: Final[tuple[tuple[str, str], ...]] = (
    ("design_record", DESIGN_RECORD_RELATIVE_PATH),
    ("design_ruling_record", DESIGN_RULING_RELATIVE_PATH),
    ("criteria_record", CRITERIA_RECORD_RELATIVE_PATH),
)


class FixtureRunRefusedError(RuntimeError):
    """A refusal of the fixture run. `detail` is a fixed phrase plus ids, slot ids or counts; it
    never carries a filesystem path."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.detail = detail


# ---------------------------------------------------------------------------------------------
# Reading
# ---------------------------------------------------------------------------------------------


def load_fixture(fixture_directory: Path) -> dict:
    """The parsed manifest of one fixture directory."""
    raw = (Path(fixture_directory) / MANIFEST_NAME).read_bytes()
    return json.loads(raw.decode("utf-8"))


def fixture_corpus_sha256(manifest: dict) -> str:
    """The digest of the canonical serialisation of the manifest."""
    return hashlib.sha256(serialize_record(manifest).encode("utf-8")).hexdigest()


def _read_json(path: Path) -> tuple[bytes, object]:
    raw = path.read_bytes()
    return raw, json.loads(raw.decode("utf-8"))


def _ruling_commit_of(record: object) -> str:
    return record["checkpoint"]["ruling_commit"]  # type: ignore[index]


def _read_bound_inputs(repository_root: Path) -> dict:
    """The three bound records with their digests, parsed. Raises on any unreadable input."""
    root = Path(repository_root)
    bound: dict = {}
    for name, relative in _BOUND_RECORD_PATHS:
        raw, parsed = _read_json(root / relative)
        bound[name] = {"sha256": hashlib.sha256(raw).hexdigest(), "parsed": parsed}
    for relative in (PACKAGE_SCHEMA_RELATIVE_PATH, TEST_ONLY_SCHEMA_RELATIVE_PATH):
        _read_json(root / relative)
    design = bound["design_record"]["parsed"]
    rows = design["rows"]
    if not isinstance(rows, list) or not isinstance(design["ems_pin"], str):
        raise TypeError("the design record has no rows list or no pin")
    for name in ("design_ruling_record", "criteria_record"):
        if not isinstance(_ruling_commit_of(bound[name]["parsed"]), str):
            raise TypeError("a ruling record has no ruling commit")
    if not isinstance(bound["criteria_record"]["parsed"]["criteria"], dict):
        raise TypeError("the criteria record has no criteria object")
    return bound


def _is_text(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        value.encode("utf-8")
    except UnicodeError:
        return False
    return True


def _record_entry_usable(entry: object) -> bool:
    return (
        isinstance(entry, dict)
        and set(entry) == _RECORD_KEYS
        and all(_is_text(value) for value in entry.values())
    )


def _supplied_entry_usable(entry: object) -> bool:
    if not isinstance(entry, dict) or set(entry) != _SUPPLIED_KEYS:
        return False
    return all(
        _is_text(value) for key, value in entry.items() if key != "provenance"
    ) and isinstance(entry["provenance"], dict)


def _manifest_shape_usable(manifest: object) -> bool:
    if not isinstance(manifest, dict) or set(manifest) != _MANIFEST_KEYS:
        return False
    if not _is_text(manifest["fixture_id"]) or not _is_text(manifest["fixture_marker"]):
        return False
    target = manifest["target"]
    if not isinstance(target, dict) or set(target) != _TARGET_KEYS:
        return False
    if not all(_is_text(value) for value in target.values()):
        return False
    counts = manifest["minimum_counts"]
    classes = acquisition.SIX_EVIDENCE_SOURCE_CLASSES
    if not isinstance(counts, dict) or set(counts) != set(classes):
        return False
    if not all(type(value) is int for value in counts.values()):
        return False
    records, supplied = manifest["records"], manifest["supplied"]
    if not isinstance(records, list) or not isinstance(supplied, list):
        return False
    if not all(_record_entry_usable(entry) for entry in records):
        return False
    if not all(_supplied_entry_usable(entry) for entry in supplied):
        return False
    supplied_classes = [entry["evidence_source_class"] for entry in supplied]
    return sorted(supplied_classes) == sorted(acquisition.SUPPLIED_EVIDENCE_SOURCE_CLASSES)


# ---------------------------------------------------------------------------------------------
# The seven predicates; each returns True when its condition holds
# ---------------------------------------------------------------------------------------------


def _manifest_usable(fixture_directory: Path) -> bool:
    try:
        manifest = load_fixture(fixture_directory)
    except (OSError, ValueError):
        return False
    return _manifest_shape_usable(manifest)


def _bound_inputs_readable(repository_root: Path) -> bool:
    try:
        _read_bound_inputs(repository_root)
    except (OSError, ValueError, KeyError, TypeError):
        return False
    return True


def document_kind_of(applicability_records: object) -> str | None:
    """`PACKAGE_KIND` when all 21 records are stamped with real authority, the test-only kind when
    all 21 carry the stand-in stamp, and `None` for anything else."""
    if not isinstance(applicability_records, dict):
        return None
    stamps: list[object] = []
    for binding in collectors.CONTROL_BINDINGS:
        record = applicability_records.get(binding[0])
        if not isinstance(record, dict):
            return None
        stamps.append(record.get("applicability_source"))
    if all(stamp == evaluators.EMS_AUTHORITY for stamp in stamps):
        return PACKAGE_KIND
    if all(stamp == evaluators.TEST_ONLY_SEAM for stamp in stamps):
        return TEST_ONLY_ARTIFACT_KIND
    return None


def _stamps_uniform(applicability_records: object) -> bool:
    return document_kind_of(applicability_records) is not None


def source_slot_problems(manifest: dict) -> list[str]:
    """One problem per plain record whose `source` does not name exactly its own design slot."""
    design_ids = {
        slot_id.lower() for slots in collectors.CONTROL_SLOTS.values() for slot_id, _shape in slots
    }
    prefix = acquisition.FIXTURE_SOURCE_PREFIX
    problems: list[str] = []
    for entry in manifest.get("records", []):
        record_id = entry.get("evidence_record_id") if isinstance(entry, dict) else None
        source = entry.get("source") if isinstance(entry, dict) else None
        slot_id = entry.get("slot_id") if isinstance(entry, dict) else None
        named: set[str] = set()
        if isinstance(source, str) and source.startswith(prefix) and isinstance(slot_id, str):
            segments = {segment.lower() for segment in source[len(prefix) :].split("/")}
            named = segments & design_ids
        if not (isinstance(slot_id, str) and named == {slot_id.lower()}):
            problems.append(f"record {record_id} source does not name exactly its own slot")
    return problems


def _sources_name_one_slot(manifest: dict) -> bool:
    return source_slot_problems(manifest) == []


def _observations_bound(acquisition_output: dict) -> bool:
    return acquisition.observation_binding_problems(acquisition_output) == []


def _result_count_expected(wrappers: list) -> bool:
    expected = [binding[0] for binding in collectors.CONTROL_BINDINGS]
    if not isinstance(wrappers, list) or len(wrappers) != len(expected):
        return False
    found = [
        wrapper.get("control_id") if isinstance(wrapper, dict) else None for wrapper in wrappers
    ]
    return found == expected


def _document_valid(document: dict, repository_root: Path) -> bool:
    kind = document.get("record_kind") if isinstance(document, dict) else None
    paths = {
        PACKAGE_KIND: PACKAGE_SCHEMA_RELATIVE_PATH,
        TEST_ONLY_ARTIFACT_KIND: TEST_ONLY_SCHEMA_RELATIVE_PATH,
    }
    relative = paths.get(kind) if isinstance(kind, str) else None
    if relative is None:
        return False
    try:
        _raw, schema = _read_json(Path(repository_root) / relative)
        validator = Draft202012Validator(schema)
        return next(iter(validator.iter_errors(document)), None) is None
    except (OSError, ValueError, TypeError, SchemaError):
        return False


# ---------------------------------------------------------------------------------------------
# Wiring
# ---------------------------------------------------------------------------------------------


def _stub(value: object):
    def _seam() -> object:
        return value

    return _seam


def _design_rows(bound_inputs: dict) -> list[dict]:
    return list(bound_inputs["design_record"]["parsed"]["rows"])


def _plain_record(entry: dict) -> dict:
    data = entry["content_text"].encode("utf-8")
    return {
        "evidence_record_id": entry["evidence_record_id"],
        "evidence_source_class": entry["evidence_source_class"],
        "source": entry["source"],
        "acquisition_method": entry["acquisition_method"],
        "recorded_at_utc": entry["recorded_at_utc"],
        "content_sha256": hashlib.sha256(data).hexdigest(),
    }


def _supplied_seam(entry: dict, rows: list[dict]) -> SuppliedArtifactSeam:
    row = next((item for item in rows if item.get("control_id") == entry["control_id"]), {})
    return SuppliedArtifactSeam(
        evidence_source_class=entry["evidence_source_class"],
        slot_id=entry["slot_id"],
        artifact_bytes=entry["artifact_text"].encode("utf-8"),
        supplied_digest=entry["supplied_digest"],
        provenance=dict(entry["provenance"]),
        evidence_record_id=entry["evidence_record_id"],
        recorded_at_utc=entry["recorded_at_utc"],
        source=entry["source"],
        ems_facts=dict(row.get("ems_facts", {})),
        premise_codes=tuple(item["code"] for item in row.get("disclosures", [])),
    )


def _acquire(manifest: dict, rows: list[dict]) -> dict:
    classes = acquisition.SIX_EVIDENCE_SOURCE_CLASSES
    commit = manifest["target"]["commit_sha"]
    plain: dict[str, list] = {name: [] for name in classes}
    for entry in manifest["records"]:
        plain.setdefault(entry["evidence_source_class"], []).append(_plain_record(entry))
    supplied = {entry["evidence_source_class"]: entry for entry in manifest["supplied"]}
    profile = {
        "controls": [
            {"control_id": row["control_id"], "evidence_source_classes": [row["evidence_class"]]}
            for row in rows
        ]
    }
    target = {
        "refusal": None,
        "repository_name": manifest["target"]["repository_name"],
        "commit_sha": commit,
    }
    arguments: dict = {
        "profile_provider": _stub(profile),
        "target_provider": _stub(target),
        "minimum_counts": dict(manifest["minimum_counts"]),
    }
    for index, (name, keyword) in enumerate(zip(classes, _PROVIDER_KEYWORDS)):
        if name in supplied:
            arguments[keyword] = _supplied_seam(supplied[name], rows)
        elif index == 0:
            arguments[keyword] = _stub(
                {
                    "records": tuple(plain[name]),
                    "missing_paths": (),
                    "read_error": None,
                    "commit_sha": commit,
                }
            )
        else:
            arguments[keyword] = _stub({"records": tuple(plain[name]), "read_error": None})
    return acquisition.acquire_six_class_evidence(**arguments)


def _observed_content(manifest: dict) -> dict:
    observed: dict = {}
    for entry in manifest["records"]:
        observed[entry["evidence_record_id"]] = {
            "slot_id": entry["slot_id"],
            "content": entry["content_text"].encode("utf-8"),
        }
    for entry in manifest["supplied"]:
        observed[entry["evidence_record_id"]] = {
            "slot_id": entry["slot_id"],
            "content": entry["artifact_text"].encode("utf-8"),
        }
    return observed


def _record_digests(acquisition_output: dict) -> dict:
    found: dict = {}
    for held in acquisition_output["classes"].values():
        for record in held["records"]:
            found[record["evidence_record_id"]] = record["content_sha256"]
    return found


def _assemble(
    *,
    manifest: dict,
    bound_inputs: dict,
    acquisition_output: dict,
    wrappers: list,
    document_kind: str,
) -> dict:
    """The one place the document mapping is built, from parts already computed."""
    digests = _record_digests(acquisition_output)
    controls = []
    for wrapper in wrappers:
        result = wrapper["control_result"]
        cited = [] if result is None else list(result["evidence_citations"])
        controls.append(
            {
                "control_id": wrapper["control_id"],
                "evaluator_output": wrapper,
                "cited_records": [
                    {"evidence_record_id": record_id, "content_sha256": digests[record_id]}
                    for record_id in cited
                ],
            }
        )
    document = {
        "record_kind": document_kind,
        "schema_version": SCHEMA_VERSION,
        "fixture_statement": FIXTURE_STATEMENT,
        "bindings": {
            "design_record": {
                "path": DESIGN_RECORD_RELATIVE_PATH,
                "sha256": bound_inputs["design_record"]["sha256"],
            },
            "design_ruling_record": {
                "path": DESIGN_RULING_RELATIVE_PATH,
                "sha256": bound_inputs["design_ruling_record"]["sha256"],
                "ruling_commit": _ruling_commit_of(bound_inputs["design_ruling_record"]["parsed"]),
            },
            "criteria_record": {
                "path": CRITERIA_RECORD_RELATIVE_PATH,
                "sha256": bound_inputs["criteria_record"]["sha256"],
                "ruling_commit": _ruling_commit_of(bound_inputs["criteria_record"]["parsed"]),
            },
            "ems_pin": bound_inputs["design_record"]["parsed"]["ems_pin"],
            "fixture_corpus_sha256": fixture_corpus_sha256(manifest),
        },
        "controls": controls,
    }
    if document_kind == TEST_ONLY_ARTIFACT_KIND:
        document["test_only_statement"] = TEST_ONLY_STATEMENT
    return document


def _refuse_unless(code: str, *arguments: object, detail: str) -> None:
    """Run the predicate named for `code` in `_ASSEMBLY_CHECKS`, looked up at call time."""
    namespace = globals()
    for chain_code, predicate_name in _ASSEMBLY_CHECKS:
        if chain_code == code and not namespace[predicate_name](*arguments):
            raise FixtureRunRefusedError(code, detail)


def build_document(
    *, fixture_directory: Path, applicability_records, repository_root: Path
) -> dict:
    """Run the chain and return the document. Writes nothing."""
    _refuse_unless(
        FIXTURE_MANIFEST_UNUSABLE, fixture_directory, detail="the fixture manifest is unusable"
    )
    _refuse_unless(
        BOUND_INPUT_UNREADABLE, repository_root, detail="a bound record or schema is unreadable"
    )
    _refuse_unless(
        APPLICABILITY_STAMPS_NOT_UNIFORM,
        applicability_records,
        detail="the 21 stamps are not all one recognised kind",
    )
    manifest = load_fixture(fixture_directory)
    problems = source_slot_problems(manifest)
    _refuse_unless(
        SOURCE_NAMES_NO_SINGLE_SLOT,
        manifest,
        detail="; ".join(problems[:5]) + f" ({len(problems)} in all)",
    )
    bound_inputs = _read_bound_inputs(repository_root)
    rows = _design_rows(bound_inputs)
    acquisition_output = _acquire(manifest, rows)
    _refuse_unless(
        OBSERVATION_BINDING_BROKEN,
        acquisition_output,
        detail="the observations do not bind their records",
    )
    bundles = collectors.collect_every_control(acquisition_output, _observed_content(manifest))
    criteria = dict(bound_inputs["criteria_record"]["parsed"]["criteria"])
    wrappers = evaluators.evaluate_every_control(bundles, applicability_records, criteria)
    _refuse_unless(
        RESULT_COUNT_UNEXPECTED,
        wrappers,
        detail=f"expected {len(collectors.CONTROL_BINDINGS)} results in binding order",
    )
    document = globals()["_assemble"](
        manifest=manifest,
        bound_inputs=bound_inputs,
        acquisition_output=acquisition_output,
        wrappers=wrappers,
        document_kind=document_kind_of(applicability_records),
    )
    _refuse_unless(
        DOCUMENT_SCHEMA_INVALID,
        document,
        repository_root,
        detail="the assembled document is invalid under its committed schema",
    )
    return document
