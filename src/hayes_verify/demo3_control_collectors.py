"""The Phase 36 collectors: one named, total collector per profiled control (D36-15, D36-16).

A collector reads only the Phase 35 per-class output and the injected `observed_content` map
`{evidence_record_id: {"slot_id": ..., "content": bytes}}` (R36-P1). It never opens a file, never
re-acquires and never decides an outcome: it records problems and a single observed fact, and the
evaluators module alone maps that to an outcome.

**Verify before use (R36-P1).** Every injected byte string is checked against the Phase 35 record
and observation digests before any byte is read. Bytes on a slot that carries any verification
problem are hashed only: they are never parsed, never decoded and never read for a fact, and the
control's observed fact is None. Only verified bytes of a published-shape slot are parsed as JSON,
and only the one verified workflow blob of control 042 is decoded as text.

**Record ids.** A class entry whose `records` or `observations` holds a member that is not an
object, or whose `evidence_record_id` is not of the frozen shape `EV-` and four ASCII digits, is
recorded as ACQUISITION_OUTPUT_MALFORMED for the whole class, and the bundle's
`evidence_record_ids` holds only well-formed ids.

**The four supplied artifacts.** The bytes of the owner, service, application and EMS supplied
artifacts are opaque (D35-05): this module hashes them and never parses or decodes them, so those
four controls always read an observed fact of None.

The module is pure and capability-free: its imports are exactly `__future__`, `hashlib`, `json`
and `typing`, and it never imports a `demo1a_*` or `demo2_*` module, so the binding table, the
slot table and the status tokens below are restated here and pinned to their sources by
`tests/test_demo3_module_surface.py`.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_module_surface.py
"""

from __future__ import annotations

import hashlib
import json
from typing import Final

MODULE_NAME: Final[str] = "demo3_control_collectors"
SCHEMA_VERSION: Final[str] = "1.0.0"

APPROVED_PROFILE_CONTROL_COUNT: Final[int] = 21

# The approved profile's 21 (control_id, collector_id, evaluator_id) triples in the profile's
# order, restated from docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json.
CONTROL_BINDINGS: Final[tuple[tuple[str, str, str], ...]] = (
    ("EMS-CTRL-009", "hayes.collector.ems_ctrl_009", "hayes.evaluator.ems_ctrl_009"),
    ("EMS-CTRL-010", "hayes.collector.ems_ctrl_010", "hayes.evaluator.ems_ctrl_010"),
    ("EMS-CTRL-011", "hayes.collector.ems_ctrl_011", "hayes.evaluator.ems_ctrl_011"),
    ("EMS-CTRL-012", "hayes.collector.ems_ctrl_012", "hayes.evaluator.ems_ctrl_012"),
    ("EMS-CTRL-013", "hayes.collector.ems_ctrl_013", "hayes.evaluator.ems_ctrl_013"),
    ("EMS-CTRL-014", "hayes.collector.ems_ctrl_014", "hayes.evaluator.ems_ctrl_014"),
    ("EMS-CTRL-015", "hayes.collector.ems_ctrl_015", "hayes.evaluator.ems_ctrl_015"),
    ("EMS-CTRL-017", "hayes.collector.ems_ctrl_017", "hayes.evaluator.ems_ctrl_017"),
    ("EMS-CTRL-018", "hayes.collector.ems_ctrl_018", "hayes.evaluator.ems_ctrl_018"),
    ("EMS-CTRL-019", "hayes.collector.ems_ctrl_019", "hayes.evaluator.ems_ctrl_019"),
    ("EMS-CTRL-020", "hayes.collector.ems_ctrl_020", "hayes.evaluator.ems_ctrl_020"),
    ("EMS-CTRL-021", "hayes.collector.ems_ctrl_021", "hayes.evaluator.ems_ctrl_021"),
    ("EMS-CTRL-022", "hayes.collector.ems_ctrl_022", "hayes.evaluator.ems_ctrl_022"),
    ("EMS-CTRL-030", "hayes.collector.ems_ctrl_030", "hayes.evaluator.ems_ctrl_030"),
    ("EMS-CTRL-033", "hayes.collector.ems_ctrl_033", "hayes.evaluator.ems_ctrl_033"),
    ("EMS-CTRL-039", "hayes.collector.ems_ctrl_039", "hayes.evaluator.ems_ctrl_039"),
    ("EMS-CTRL-042", "hayes.collector.ems_ctrl_042", "hayes.evaluator.ems_ctrl_042"),
    ("EMS-CTRL-052", "hayes.collector.ems_ctrl_052", "hayes.evaluator.ems_ctrl_052"),
    ("EMS-CTRL-062", "hayes.collector.ems_ctrl_062", "hayes.evaluator.ems_ctrl_062"),
    ("EMS-CTRL-075", "hayes.collector.ems_ctrl_075", "hayes.evaluator.ems_ctrl_075"),
    ("EMS-CTRL-079", "hayes.collector.ems_ctrl_079", "hayes.evaluator.ems_ctrl_079"),
)


class ControlBindingCardinalityError(ValueError):
    """The binding table's size does not match its pin: an import-time invariant that does not
    hold, never a caller error."""


def _require_binding_cardinality(
    name: str, table: tuple[tuple[str, str, str], ...], expected: int
) -> None:
    """Raise `ControlBindingCardinalityError` unless `table` holds exactly `expected` entries.

    A raise and never an `assert`: an assert statement is stripped under an optimised interpreter
    and this pin is load-bearing, because a short table would silently drop controls."""
    if len(table) != expected:
        raise ControlBindingCardinalityError(
            f"{name} holds {len(table)} controls, expected {expected}"
        )


_require_binding_cardinality(
    "CONTROL_BINDINGS", CONTROL_BINDINGS, APPROVED_PROFILE_CONTROL_COUNT
)

# The six evidence classes, restated from the Phase 35 orchestrator.
EMS_REPOSITORY_EVIDENCE: Final[str] = "EMS_REPOSITORY_EVIDENCE"
EMS_PLATFORM_EVIDENCE: Final[str] = "EMS_PLATFORM_EVIDENCE"
EMS_SERVICE_EVIDENCE: Final[str] = "EMS_SERVICE_EVIDENCE"
EMS_ORGANIZATIONAL_EVIDENCE: Final[str] = "EMS_ORGANIZATIONAL_EVIDENCE"
EMS_APPLICATION_EVIDENCE: Final[str] = "EMS_APPLICATION_EVIDENCE"
EMS_EMS_EVIDENCE: Final[str] = "EMS_EMS_EVIDENCE"
SUPPLIED_CLASSES: Final[tuple[str, ...]] = (
    EMS_SERVICE_EVIDENCE,
    EMS_ORGANIZATIONAL_EVIDENCE,
    EMS_APPLICATION_EVIDENCE,
    EMS_EMS_EVIDENCE,
)

PUBLISHED_API_SHAPE: Final[str] = "PUBLISHED_API_SHAPE"
REPOSITORY_BLOB_CONTENT: Final[str] = "REPOSITORY_BLOB_CONTENT"
NO_REAL_EXEMPLAR: Final[str] = "NO_REAL_EXEMPLAR"

# Control -> its evidence class, restated from docs/demo3/PER_CONTROL_DESIGN_RECORD.json.
CONTROL_CLASS: Final[dict[str, str]] = {
    "EMS-CTRL-009": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-010": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-011": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-012": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-013": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-014": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-015": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-017": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-018": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-019": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-020": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-021": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-022": EMS_PLATFORM_EVIDENCE,
    "EMS-CTRL-030": EMS_SERVICE_EVIDENCE,
    "EMS-CTRL-033": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-039": EMS_REPOSITORY_EVIDENCE,
    "EMS-CTRL-042": EMS_PLATFORM_EVIDENCE,
    "EMS-CTRL-052": EMS_ORGANIZATIONAL_EVIDENCE,
    "EMS-CTRL-062": EMS_APPLICATION_EVIDENCE,
    "EMS-CTRL-075": EMS_EMS_EVIDENCE,
    "EMS-CTRL-079": EMS_REPOSITORY_EVIDENCE,
}

# Control -> its ordered (slot_id, shape_basis) pairs, restated from the design record (24 slots).
CONTROL_SLOTS: Final[dict[str, tuple[tuple[str, str], ...]]] = {
    "EMS-CTRL-009": (("S009_BRANCH_PROTECTION", PUBLISHED_API_SHAPE),),
    "EMS-CTRL-010": (("S010_BRANCH_PROTECTION", PUBLISHED_API_SHAPE),),
    "EMS-CTRL-011": (
        ("S011_CODEOWNERS_BLOB", REPOSITORY_BLOB_CONTENT),
        ("S011_BRANCH_PROTECTION", PUBLISHED_API_SHAPE),
    ),
    "EMS-CTRL-012": (("S012_BRANCH_PROTECTION", PUBLISHED_API_SHAPE),),
    "EMS-CTRL-013": (("S013_RULESETS", PUBLISHED_API_SHAPE),),
    "EMS-CTRL-014": (("S014_PULL_REQUESTS", PUBLISHED_API_SHAPE),),
    "EMS-CTRL-015": (("S015_REPOSITORY_METADATA", PUBLISHED_API_SHAPE),),
    "EMS-CTRL-017": (("S017_STANDARD_BLOB", REPOSITORY_BLOB_CONTENT),),
    "EMS-CTRL-018": (("S018_REPOSITORY_METADATA", PUBLISHED_API_SHAPE),),
    "EMS-CTRL-019": (("S019_VULNERABILITY_ALERTS", PUBLISHED_API_SHAPE),),
    "EMS-CTRL-020": (("S020_LICENSE", PUBLISHED_API_SHAPE),),
    "EMS-CTRL-021": (("S021_SBOM", PUBLISHED_API_SHAPE),),
    "EMS-CTRL-022": (
        ("S022_REPOSITORY_METADATA", PUBLISHED_API_SHAPE),
        ("S022_VULNERABILITY_ALERTS", PUBLISHED_API_SHAPE),
    ),
    "EMS-CTRL-030": (("S030_DR_TEST_RECORD", NO_REAL_EXEMPLAR),),
    "EMS-CTRL-033": (("S033_WORKFLOW_BLOB", REPOSITORY_BLOB_CONTENT),),
    "EMS-CTRL-039": (
        ("S039_ENVIRONMENTS", PUBLISHED_API_SHAPE),
        ("S039_WORKFLOW_BLOB", REPOSITORY_BLOB_CONTENT),
    ),
    "EMS-CTRL-042": (("S042_WORKFLOW_BLOB", REPOSITORY_BLOB_CONTENT),),
    "EMS-CTRL-052": (("S052_ATTRIBUTION_RECORD", NO_REAL_EXEMPLAR),),
    "EMS-CTRL-062": (("S062_SCHEMA_INVENTORY", NO_REAL_EXEMPLAR),),
    "EMS-CTRL-075": (("S075_EMS_SCAN_RECORD", NO_REAL_EXEMPLAR),),
    "EMS-CTRL-079": (("S079_COMMUNITY_PROFILE", PUBLISHED_API_SHAPE),),
}

# The twelve Phase 35 class statuses, restated from the Phase 35 orchestrator.
ACQUIRED: Final[str] = "ACQUIRED"
SOURCE_UNAVAILABLE: Final[str] = "SOURCE_UNAVAILABLE"
EVIDENCE_ARTIFACT_REFUSED: Final[str] = "EVIDENCE_ARTIFACT_REFUSED"
EVIDENCE_RECORD_NOT_FIXTURE_MARKED: Final[str] = "EVIDENCE_RECORD_NOT_FIXTURE_MARKED"
EVIDENCE_RECORD_MALFORMED: Final[str] = "EVIDENCE_RECORD_MALFORMED"
EVIDENCE_WRONG_CLASS: Final[str] = "EVIDENCE_WRONG_CLASS"
EVIDENCE_RECORD_ID_NOT_UNIQUE: Final[str] = "EVIDENCE_RECORD_ID_NOT_UNIQUE"
EVIDENCE_SUPPLIED_METADATA_MALFORMED: Final[str] = "EVIDENCE_SUPPLIED_METADATA_MALFORMED"
EVIDENCE_REPOSITORY_COMMIT_MISMATCH: Final[str] = "EVIDENCE_REPOSITORY_COMMIT_MISMATCH"
ACQUISITION_INCOMPLETE: Final[str] = "ACQUISITION_INCOMPLETE"
EVIDENCE_MISSING: Final[str] = "EVIDENCE_MISSING"
CLASS_NOT_WALKED_RUN_REFUSED: Final[str] = "CLASS_NOT_WALKED_RUN_REFUSED"
PHASE_35_STATUSES: Final[tuple[str, ...]] = (
    ACQUIRED,
    SOURCE_UNAVAILABLE,
    EVIDENCE_ARTIFACT_REFUSED,
    EVIDENCE_RECORD_NOT_FIXTURE_MARKED,
    EVIDENCE_RECORD_MALFORMED,
    EVIDENCE_WRONG_CLASS,
    EVIDENCE_RECORD_ID_NOT_UNIQUE,
    EVIDENCE_SUPPLIED_METADATA_MALFORMED,
    EVIDENCE_REPOSITORY_COMMIT_MISMATCH,
    ACQUISITION_INCOMPLETE,
    EVIDENCE_MISSING,
    CLASS_NOT_WALKED_RUN_REFUSED,
)
CONTENT_BEARING_STATUSES: Final[tuple[str, ...]] = (ACQUIRED, ACQUISITION_INCOMPLETE)

# Control -> the design record's `observation.reads` text, verbatim.
READ_DESCRIPTIONS: Final[dict[str, str]] = {
    "EMS-CTRL-009": "enforce_admins.enabled",
    "EMS-CTRL-010": "required_pull_request_reviews.required_approving_review_count",
    "EMS-CTRL-011": "CODEOWNERS blob path at the pinned SHA",
    "EMS-CTRL-012": "required_signatures.enabled",
    "EMS-CTRL-013": "rulesets[].target and rulesets[].conditions.ref_name.include",
    "EMS-CTRL-014": "closingIssuesReferences.totalCount over a pull request sample",
    "EMS-CTRL-015": "is_template",
    "EMS-CTRL-017": "declared standard document path at the pinned SHA",
    "EMS-CTRL-018": "security_and_analysis.secret_scanning.status",
    "EMS-CTRL-019": "HTTP status of the vulnerability-alerts endpoint",
    "EMS-CTRL-020": "license.spdx_id",
    "EMS-CTRL-021": "sbom.packages",
    "EMS-CTRL-022": "security_and_analysis.dependabot_security_updates.status",
    "EMS-CTRL-030": "supplied disaster recovery test record",
    "EMS-CTRL-033": "workflow file text at the pinned SHA",
    "EMS-CTRL-039": "environments[].protection_rules[].reviewers",
    "EMS-CTRL-042": "workflow file text at the pinned SHA",
    "EMS-CTRL-052": "supplied organization policy statement or attribution manifest",
    "EMS-CTRL-062": "supplied schema and migration inventory with versions",
    "EMS-CTRL-075": "supplied record of EMS scan runs against the target",
    "EMS-CTRL-079": "files.readme and files.security",
}

# Problem tokens, each equal to its own name.
ACQUISITION_OUTPUT_MALFORMED: Final[str] = "ACQUISITION_OUTPUT_MALFORMED"
CLASS_ENTRY_ABSENT: Final[str] = "CLASS_ENTRY_ABSENT"
OBSERVED_CONTENT_MALFORMED: Final[str] = "OBSERVED_CONTENT_MALFORMED"
SLOT_CONTENT_ABSENT: Final[str] = "SLOT_CONTENT_ABSENT"
SLOT_CONTENT_DUPLICATED: Final[str] = "SLOT_CONTENT_DUPLICATED"
SLOT_CLASS_MISMATCH: Final[str] = "SLOT_CLASS_MISMATCH"
SUPPLIED_SLOT_MISMATCH: Final[str] = "SUPPLIED_SLOT_MISMATCH"
SLOT_RECORD_MISMATCH: Final[str] = "SLOT_RECORD_MISMATCH"
RECORD_ID_NOT_UNIQUE: Final[str] = "RECORD_ID_NOT_UNIQUE"
CONTENT_RECORD_UNKNOWN: Final[str] = "CONTENT_RECORD_UNKNOWN"
RECORD_OBSERVATION_DIGEST_MISMATCH: Final[str] = "RECORD_OBSERVATION_DIGEST_MISMATCH"
CONTENT_DIGEST_MISMATCH: Final[str] = "CONTENT_DIGEST_MISMATCH"
CONTENT_NOT_JSON: Final[str] = "CONTENT_NOT_JSON"
CONTENT_NOT_TEXT: Final[str] = "CONTENT_NOT_TEXT"
READ_PATH_ABSENT: Final[str] = "READ_PATH_ABSENT"
COLLECTOR_PROBLEMS: Final[tuple[str, ...]] = (
    ACQUISITION_OUTPUT_MALFORMED,
    CLASS_ENTRY_ABSENT,
    OBSERVED_CONTENT_MALFORMED,
    SLOT_CONTENT_ABSENT,
    SLOT_CONTENT_DUPLICATED,
    SLOT_CLASS_MISMATCH,
    SUPPLIED_SLOT_MISMATCH,
    SLOT_RECORD_MISMATCH,
    RECORD_ID_NOT_UNIQUE,
    CONTENT_RECORD_UNKNOWN,
    RECORD_OBSERVATION_DIGEST_MISMATCH,
    CONTENT_DIGEST_MISMATCH,
    CONTENT_NOT_JSON,
    CONTENT_NOT_TEXT,
    READ_PATH_ABSENT,
)

# The seven checks that must hold before any byte is read; a slot carrying one of them is never
# parsed, decoded or read for a fact (R36-P1).
VERIFICATION_PROBLEMS: Final[tuple[str, ...]] = (
    CONTENT_RECORD_UNKNOWN,
    SLOT_CLASS_MISMATCH,
    SUPPLIED_SLOT_MISMATCH,
    SLOT_RECORD_MISMATCH,
    RECORD_OBSERVATION_DIGEST_MISMATCH,
    CONTENT_DIGEST_MISMATCH,
    SLOT_CONTENT_DUPLICATED,
)
_BLOCKING_PROBLEMS: Final[tuple[str, ...]] = VERIFICATION_PROBLEMS + (
    CONTENT_NOT_JSON,
    CONTENT_NOT_TEXT,
)

# Where each control's fact is read. A control absent here reads no fact (observed is None).
_FACT_SLOT: Final[dict[str, str]] = {
    "EMS-CTRL-009": "S009_BRANCH_PROTECTION",
    "EMS-CTRL-010": "S010_BRANCH_PROTECTION",
    "EMS-CTRL-011": "S011_CODEOWNERS_BLOB",
    "EMS-CTRL-012": "S012_BRANCH_PROTECTION",
    "EMS-CTRL-013": "S013_RULESETS",
    "EMS-CTRL-014": "S014_PULL_REQUESTS",
    "EMS-CTRL-015": "S015_REPOSITORY_METADATA",
    "EMS-CTRL-017": "S017_STANDARD_BLOB",
    "EMS-CTRL-018": "S018_REPOSITORY_METADATA",
    "EMS-CTRL-019": "S019_VULNERABILITY_ALERTS",
    "EMS-CTRL-020": "S020_LICENSE",
    "EMS-CTRL-021": "S021_SBOM",
    "EMS-CTRL-022": "S022_REPOSITORY_METADATA",
    "EMS-CTRL-039": "S039_ENVIRONMENTS",
    "EMS-CTRL-042": "S042_WORKFLOW_BLOB",
    "EMS-CTRL-079": "S079_COMMUNITY_PROFILE",
}

# The path of the one scalar a control reads (a read path, not a criterion value).
_SCALAR_PATHS: Final[dict[str, tuple[str, ...]]] = {
    "EMS-CTRL-009": ("enforce_admins", "enabled"),
    "EMS-CTRL-010": ("required_pull_request_reviews", "required_approving_review_count"),
    "EMS-CTRL-012": ("required_signatures", "enabled"),
    "EMS-CTRL-015": ("is_template",),
    "EMS-CTRL-018": ("security_and_analysis", "secret_scanning", "status"),
    "EMS-CTRL-019": ("status",),
    "EMS-CTRL-022": ("security_and_analysis", "dependabot_security_updates", "status"),
}
_BLOB_PRESENCE_CONTROLS: Final[tuple[str, ...]] = ("EMS-CTRL-011", "EMS-CTRL-017")
_TEXT_CONTROL: Final[str] = "EMS-CTRL-042"
_TEXT_SLOT: Final[str] = "S042_WORKFLOW_BLOB"
_RULESET_TARGET: Final[str] = "tag"
_COLLECTOR_ID_PREFIX: Final[str] = "hayes.collector."


def _collector_function_name(collector_id: object) -> str | None:
    """Map `hayes.collector.ems_ctrl_NNN` to `collector_ems_ctrl_NNN`, and anything else to
    None. Total."""
    if not isinstance(collector_id, str) or not collector_id.startswith(_COLLECTOR_ID_PREFIX):
        return None
    suffix = collector_id[len(_COLLECTOR_ID_PREFIX) :]
    return f"collector_{suffix}" if suffix else None


def _walk(document: object, path: tuple[str, ...]) -> tuple[bool, object]:
    """`(True, value)` when every key of `path` is present down the mappings, else
    `(False, None)`."""
    current = document
    for key in path:
        if not isinstance(current, dict) or key not in current:
            return (False, None)
        current = current[key]
    return (True, current)


def _by_record_id(items: object) -> dict[str, dict]:
    found: dict[str, dict] = {}
    if isinstance(items, (list, tuple)):
        for item in items:
            if isinstance(item, dict) and isinstance(item.get("evidence_record_id"), str):
                found.setdefault(item["evidence_record_id"], item)
    return found


def _repeated_record_id(items: object) -> bool:
    """True when a string `evidence_record_id` occurs more than once in `items`, whatever the
    bodies are. First-wins lookup would shadow the later record."""
    if not isinstance(items, (list, tuple)):
        return False
    seen: set[str] = set()
    for item in items:
        if isinstance(item, dict) and isinstance(item.get("evidence_record_id"), str):
            record_id = item["evidence_record_id"]
            if record_id in seen:
                return True
            seen.add(record_id)
    return False


def _record_id_is_well_formed(record_id: object) -> bool:
    """True only for a string of exactly seven characters: `EV-` and four of the ASCII digits
    `0123456789`. It restates the frozen `evidence_record_id` definition (`^EV-[0-9]{4}$`, length
    7) with string methods only, so a non-ASCII digit and a trailing newline both fail. Total."""
    return (
        isinstance(record_id, str)
        and len(record_id) == 7
        and record_id[:3] == "EV-"
        and all(char in "0123456789" for char in record_id[3:])
    )


def _record_ids_malformed(items: object) -> bool:
    """True when `items` is a list or tuple holding a member that is not an object, or whose
    `evidence_record_id` is not well formed. Any other `items` is not judged here. Total."""
    if not isinstance(items, (list, tuple)):
        return False
    return any(
        not isinstance(item, dict) or not _record_id_is_well_formed(item.get("evidence_record_id"))
        for item in items
    )


def _class_entry_of(output: object, evidence_class: object) -> tuple[dict | None, set[str]]:
    if not isinstance(output, dict) or not isinstance(output.get("classes"), dict):
        return (None, {ACQUISITION_OUTPUT_MALFORMED})
    entry = output["classes"].get(evidence_class) if isinstance(evidence_class, str) else None
    if not isinstance(entry, dict):
        return (None, {CLASS_ENTRY_ABSENT})
    return (entry, set())


def _status_in_contract(status: object) -> bool:
    """True only for a string that is one of the twelve Phase 35 class statuses."""
    return isinstance(status, str) and status in PHASE_35_STATUSES


def _ids_in_other_classes(output: object, evidence_class: object) -> set[str]:
    ids: set[str] = set()
    classes = output.get("classes") if isinstance(output, dict) else None
    if not isinstance(classes, dict):
        return ids
    for name, entry in classes.items():
        if name != evidence_class and isinstance(entry, dict):
            ids.update(_by_record_id(entry.get("records")))
    return ids


def _select_entries(
    observed_content: object, slot_ids: tuple[str, ...], supplied: tuple[str | None, set[str]]
) -> tuple[dict[str, list[tuple[str, bytes, bool]]], bool]:
    """The injected entries that name one of `slot_ids`, by slot id, as `(record id, bytes,
    mismatched)`. A supplied control also takes an entry whose record id belongs to its class
    entry but whose slot id differs, marked mismatched. The second answer is True when an entry
    that cannot be attributed, or that is not well formed, was met."""
    selected: dict[str, list[tuple[str, bytes, bool]]] = {slot_id: [] for slot_id in slot_ids}
    if not isinstance(observed_content, dict):
        return (selected, True)
    supplied_slot, supplied_ids = supplied
    malformed = False
    for record_id, item in observed_content.items():
        if not isinstance(record_id, str) or not isinstance(item, dict):
            malformed = True
            continue
        slot_id = item.get("slot_id")
        if not isinstance(slot_id, str):
            malformed = True
            continue
        target = None
        if slot_id in selected:
            target = slot_id
        elif supplied_slot is not None and record_id in supplied_ids:
            target = supplied_slot
        if target is None:
            continue
        content = item.get("content")
        if not isinstance(content, bytes):
            malformed = True
            continue
        selected[target].append((record_id, content, slot_id != target))
    return (selected, malformed)


_DESIGN_SLOT_IDS: Final[tuple[str, ...]] = tuple(
    sorted({slot_id for slots in CONTROL_SLOTS.values() for slot_id, _shape in slots})
)
_SOURCE_PREFIX: Final[str] = "fixture:"


def _slot_is_bound(slot_id: str, record: dict, entry: dict, supplied: bool) -> bool:
    """True when Phase 35's own data says the record belongs to `slot_id`, never the injector's
    claim. A supplied class names its slot in the class entry's `slot_id`. Any other class can
    name it only in the record's `source`: the text after `fixture:`, split on `/`, must carry
    exactly one design slot id, compared in lower case, and it must be `slot_id`."""
    if supplied:
        named = entry.get("slot_id")
        return isinstance(named, str) and named == slot_id
    source = record.get("source")
    if not isinstance(source, str) or not source.startswith(_SOURCE_PREFIX):
        return False
    segments = {segment.lower() for segment in source[len(_SOURCE_PREFIX) :].split("/")}
    named_slots = {design for design in _DESIGN_SLOT_IDS if design.lower() in segments}
    return named_slots == {slot_id}


def _entry_problems(
    record_id: str,
    content: bytes,
    mismatched: bool,
    records: dict[str, dict],
    observations: dict[str, dict],
    elsewhere: set[str],
    binding: tuple[str, dict, bool],
) -> set[str]:
    """The verification problems of one injected entry against the Phase 35 class entry.
    `binding` is `(slot id, class entry, class is supplied)`."""
    problems: set[str] = set()
    if mismatched:
        problems.add(SUPPLIED_SLOT_MISMATCH)
    record = records.get(record_id)
    if record is None:
        problems.add(SLOT_CLASS_MISMATCH if record_id in elsewhere else CONTENT_RECORD_UNKNOWN)
        return problems
    slot_id, entry, supplied = binding
    if not _slot_is_bound(slot_id, record, entry, supplied):
        problems.add(SLOT_RECORD_MISMATCH)
    observation = observations.get(record_id)
    observed_digest = observation.get("content_sha256") if observation is not None else None
    if record.get("content_sha256") != observed_digest:
        problems.add(RECORD_OBSERVATION_DIGEST_MISMATCH)
    if hashlib.sha256(content).hexdigest() != observed_digest:
        problems.add(CONTENT_DIGEST_MISMATCH)
    return problems


def _tag_includes_of(document: object) -> tuple[object, bool]:
    """Control 013's fact: every include name of every tag-target ruleset, and whether the read
    path was absent. A reply that is not a list, a member that is not an object, a member whose
    target is absent or not a string, and a tag-target ruleset whose include is absent, empty, not
    a list or holds anything but a non-empty string, are all read-path absent: a tag-target
    ruleset is never dropped. A ruleset aimed at another target contributes nothing. Total."""
    if not isinstance(document, list):
        return (None, True)
    included: list[str] = []
    for ruleset in document:
        if not isinstance(ruleset, dict) or not isinstance(ruleset.get("target"), str):
            return (None, True)
        if ruleset["target"] != _RULESET_TARGET:
            continue
        found, names = _walk(ruleset, ("conditions", "ref_name", "include"))
        if not found or not isinstance(names, list) or not names:
            return (None, True)
        if not all(isinstance(name, str) and name for name in names):
            return (None, True)
        included.extend(names)
    return (included, False)


def _file_presence(value: object) -> bool | None:
    """True for a non-empty object, False for an explicit null, and None (read-path absent) for
    every other value, the empty object included."""
    if value is None:
        return False
    if isinstance(value, dict) and value:
        return True
    return None


def _presence_of(control_id: str, document: object) -> tuple[object, bool]:
    """The presence fact of control 020 or 021 (a boolean) or 079 (a two-item list of booleans),
    and whether the read path was absent. Only a reply of the published shape is read: a root that
    is not an object, a missing key and a value of the wrong type are read-path absent. The only
    readings of "not observed" are an explicit null at `license`, `spdx_id`, `files.readme` or
    `files.security`, and an empty `sbom.packages` list. Total."""
    if not isinstance(document, dict):
        return (None, True)
    if control_id == "EMS-CTRL-020":
        if "license" not in document:
            return (None, True)
        license_object = document["license"]
        if license_object is None:
            return (False, False)
        if not isinstance(license_object, dict) or "spdx_id" not in license_object:
            return (None, True)
        spdx_id = license_object["spdx_id"]
        if spdx_id is None:
            return (False, False)
        if isinstance(spdx_id, str) and spdx_id:
            return (True, False)
        return (None, True)
    if control_id == "EMS-CTRL-021":
        found, sbom = _walk(document, ("sbom",))
        if not found or not isinstance(sbom, dict) or "packages" not in sbom:
            return (None, True)
        packages = sbom["packages"]
        if not isinstance(packages, list):
            return (None, True)
        if not packages:
            return (False, False)
        if all(isinstance(package, dict) for package in packages):
            return (True, False)
        return (None, True)
    if control_id == "EMS-CTRL-079":
        found, files = _walk(document, ("files",))
        if not found or not isinstance(files, dict):
            return (None, True)
        if "readme" not in files or "security" not in files:
            return (None, True)
        pair = [_file_presence(files["readme"]), _file_presence(files["security"])]
        if None in pair:
            return (None, True)
        return (pair, False)
    return (None, True)


def _reviewer_totals_of(document: object) -> tuple[object, bool]:
    """Control 039's fact: the number of `reviewers` entries of each environment, and whether the
    read path was absent. An environment without `protection_rules` counts 0 and a rule without
    `reviewers` adds 0. An `environments` value that is not a list, an environment or a rule that
    is not an object, a `protection_rules` or `reviewers` value that is present and not a list,
    and a `reviewers` member that is not an object carrying an object `reviewer`, are read-path
    absent. A repeated well-formed entry still counts once per entry. Total."""
    found, environments = _walk(document, ("environments",))
    if not found or not isinstance(environments, list):
        return (None, True)
    totals: list[int] = []
    for environment in environments:
        if not isinstance(environment, dict):
            return (None, True)
        total = 0
        if "protection_rules" in environment:
            rules = environment["protection_rules"]
            if not isinstance(rules, list):
                return (None, True)
            for rule in rules:
                if not isinstance(rule, dict):
                    return (None, True)
                if "reviewers" not in rule:
                    continue
                reviewers = rule["reviewers"]
                if not isinstance(reviewers, list):
                    return (None, True)
                for entry in reviewers:
                    if not isinstance(entry, dict) or not isinstance(entry.get("reviewer"), dict):
                        return (None, True)
                total += len(reviewers)
        totals.append(total)
    return (totals, False)


def _link_counts_of(document: object) -> tuple[object, bool]:
    """Control 014's fact: one member per recorded pull request node, in recorded order, and
    whether the read path was absent. A `nodes` value that is absent or not a list is read-path
    absent. Otherwise a member is the node's `closingIssuesReferences.totalCount` when that is a
    genuine integer (never a bool) of 0 or more, else None. No node refuses here: the evaluators
    know the ruled sample size, take the first N members and refuse an unreadable member within
    it. No value of another JSON type enters the bundle. Total."""
    found, nodes = _walk(document, ("data", "repository", "pullRequests", "nodes"))
    if not found or not isinstance(nodes, list):
        return (None, True)
    counts: list[int | None] = []
    for node in nodes:
        found, count = _walk(node, ("closingIssuesReferences", "totalCount"))
        counts.append(count if found and type(count) is int and count >= 0 else None)
    return (counts, False)


def _read_fact(
    control_id: str, documents: dict[str, object], verified: dict[str, bytes], text: str | None
) -> tuple[object, bool]:
    """The control's fact from verified bytes, and whether its read path was absent."""
    slot_id = _FACT_SLOT.get(control_id)
    if slot_id is None:
        return (None, False)
    if control_id in _BLOB_PRESENCE_CONTROLS:
        return (slot_id in verified and len(verified[slot_id]) > 0, False)
    if control_id == _TEXT_CONTROL:
        return (text, False)
    if slot_id not in documents:
        return (None, False)
    document = documents[slot_id]
    if control_id in _SCALAR_PATHS:
        found, value = _walk(document, _SCALAR_PATHS[control_id])
        return (value, False) if found else (None, True)
    if control_id in ("EMS-CTRL-020", "EMS-CTRL-021", "EMS-CTRL-079"):
        return _presence_of(control_id, document)
    if control_id == "EMS-CTRL-013":
        return _tag_includes_of(document)
    if control_id == "EMS-CTRL-014":
        return _link_counts_of(document)
    if control_id == "EMS-CTRL-039":
        return _reviewer_totals_of(document)
    return (None, False)


def _collect(control_id: object, acquisition_output: object, observed_content: object) -> dict:
    slots = CONTROL_SLOTS.get(control_id, ()) if isinstance(control_id, str) else ()
    evidence_class = CONTROL_CLASS.get(control_id) if isinstance(control_id, str) else None
    entry, class_problems = _class_entry_of(acquisition_output, evidence_class)
    status = entry.get("status") if entry is not None else None
    class_status = status if isinstance(status, str) else None
    if entry is not None and not _status_in_contract(status):
        class_problems.add(ACQUISITION_OUTPUT_MALFORMED)
    if entry is not None and (
        _repeated_record_id(entry.get("records")) or _repeated_record_id(entry.get("observations"))
    ):
        class_problems.add(RECORD_ID_NOT_UNIQUE)
    if entry is not None and (
        _record_ids_malformed(entry.get("records"))
        or _record_ids_malformed(entry.get("observations"))
    ):
        class_problems.add(ACQUISITION_OUTPUT_MALFORMED)
    records = _by_record_id(entry.get("records")) if entry is not None else {}
    observations = _by_record_id(entry.get("observations")) if entry is not None else {}
    elsewhere = _ids_in_other_classes(acquisition_output, evidence_class)

    slot_ids = tuple(slot_id for slot_id, _shape in slots)
    supplied_slot = slot_ids[0] if evidence_class in SUPPLIED_CLASSES and slot_ids else None
    selected, malformed = _select_entries(
        observed_content, slot_ids, (supplied_slot, set(records) if supplied_slot else set())
    )
    if malformed:
        class_problems.add(OBSERVED_CONTENT_MALFORMED)
    content_bearing = class_status in CONTENT_BEARING_STATUSES

    slot_problems: dict[str, set[str]] = {slot_id: set() for slot_id in slot_ids}
    verified: dict[str, bytes] = {}
    for slot_id in slot_ids:
        entries = selected[slot_id]
        if not entries:
            slot_problems[slot_id].add(SLOT_CONTENT_ABSENT)
        elif content_bearing:
            for record_id, content, mismatched in entries:
                slot_problems[slot_id] |= _entry_problems(
                    record_id,
                    content,
                    mismatched,
                    records,
                    observations,
                    elsewhere,
                    (slot_id, entry if entry is not None else {}, supplied_slot is not None),
                )
            if len(entries) > 1:
                slot_problems[slot_id].add(SLOT_CONTENT_DUPLICATED)
            if not slot_problems[slot_id] & set(VERIFICATION_PROBLEMS):
                verified[slot_id] = entries[0][1]

    documents: dict[str, object] = {}
    text: str | None = None
    for slot_id, shape in slots:
        if slot_id not in verified:
            continue
        if shape == PUBLISHED_API_SHAPE:
            try:
                documents[slot_id] = json.loads(verified[slot_id])
            except (ValueError, RecursionError):
                slot_problems[slot_id].add(CONTENT_NOT_JSON)
        elif slot_id == _TEXT_SLOT:
            try:
                text = verified[slot_id].decode("utf-8")
            except UnicodeDecodeError:
                slot_problems[slot_id].add(CONTENT_NOT_TEXT)

    blocked = (
        bool(class_problems)
        or not content_bearing
        or any(set(_BLOCKING_PROBLEMS) & problems for problems in slot_problems.values())
    )
    observed: object = None
    if not blocked:
        observed, path_absent = _read_fact(control_id, documents, verified, text)
        if path_absent:
            observed = None
            slot_problems[_FACT_SLOT[control_id]].add(READ_PATH_ABSENT)

    record_ids = sorted(
        record_id
        for record_id in {
            record_id for entries in selected.values() for record_id, _c, _m in entries
        }
        & set(records)
        if _record_id_is_well_formed(record_id)
    )
    bundle_problems = set(class_problems)
    for problems in slot_problems.values():
        bundle_problems |= problems
    return {
        "control_id": control_id,
        "evidence_class": evidence_class,
        "class_status": class_status,
        "slots": [
            {
                "slot_id": slot_id,
                "record_ids": sorted(record_id for record_id, _c, _m in selected[slot_id]),
                "has_content": len(selected[slot_id]) > 0,
                "problems": sorted(slot_problems[slot_id]),
            }
            for slot_id in slot_ids
        ],
        "observed": observed,
        "evidence_record_ids": record_ids,
        "problems": sorted(bundle_problems),
    }


def collect_control_evidence(
    control_id: object, acquisition_output: object, observed_content: object
) -> dict:
    """One control's evidence bundle. Total: no input shape makes this raise. It always records
    problems and never decides an outcome."""
    try:
        return _collect(control_id, acquisition_output, observed_content)
    except Exception:  # noqa: BLE001 -- a collector must never propagate an exception
        return {
            "control_id": control_id,
            "evidence_class": None,
            "class_status": None,
            "slots": [],
            "observed": None,
            "evidence_record_ids": [],
            "problems": [ACQUISITION_OUTPUT_MALFORMED],
        }


def collect_every_control(acquisition_output: object, observed_content: object) -> dict:
    """The 21 bundles keyed by control id, each from its own named collector resolved through
    `globals()` at call time from `CONTROL_BINDINGS`."""
    namespace = globals()
    bundles: dict[str, dict] = {}
    for control_id, collector_id, _evaluator_id in CONTROL_BINDINGS:
        function_name = _collector_function_name(collector_id)
        function = namespace.get(function_name) if function_name else None
        if callable(function):
            bundles[control_id] = function(acquisition_output, observed_content)
        else:
            bundles[control_id] = collect_control_evidence(
                control_id, acquisition_output, observed_content
            )
    return bundles


# ---------------------------------------------------------------------------------------------
# The 21 collector functions: one small named function per control.
# ---------------------------------------------------------------------------------------------


def collector_ems_ctrl_009(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-009", acquisition_output, observed_content)


def collector_ems_ctrl_010(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-010", acquisition_output, observed_content)


def collector_ems_ctrl_011(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-011", acquisition_output, observed_content)


def collector_ems_ctrl_012(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-012", acquisition_output, observed_content)


def collector_ems_ctrl_013(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-013", acquisition_output, observed_content)


def collector_ems_ctrl_014(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-014", acquisition_output, observed_content)


def collector_ems_ctrl_015(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-015", acquisition_output, observed_content)


def collector_ems_ctrl_017(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-017", acquisition_output, observed_content)


def collector_ems_ctrl_018(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-018", acquisition_output, observed_content)


def collector_ems_ctrl_019(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-019", acquisition_output, observed_content)


def collector_ems_ctrl_020(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-020", acquisition_output, observed_content)


def collector_ems_ctrl_021(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-021", acquisition_output, observed_content)


def collector_ems_ctrl_022(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-022", acquisition_output, observed_content)


def collector_ems_ctrl_030(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-030", acquisition_output, observed_content)


def collector_ems_ctrl_033(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-033", acquisition_output, observed_content)


def collector_ems_ctrl_039(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-039", acquisition_output, observed_content)


def collector_ems_ctrl_042(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-042", acquisition_output, observed_content)


def collector_ems_ctrl_052(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-052", acquisition_output, observed_content)


def collector_ems_ctrl_062(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-062", acquisition_output, observed_content)


def collector_ems_ctrl_075(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-075", acquisition_output, observed_content)


def collector_ems_ctrl_079(acquisition_output: object, observed_content: object) -> dict:
    return collect_control_evidence("EMS-CTRL-079", acquisition_output, observed_content)
