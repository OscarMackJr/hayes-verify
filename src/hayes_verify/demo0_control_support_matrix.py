"""Build the published-authority control support matrix (Phase 16, D16-01..D16-15).

Reads Phase 15's `generated/demo/demo_0_authority_record.json` for the validated 80-control
population -- this module never re-runs the population gate. For each control it classifies every
cited source through `demo0_source_classifier` (never a second classifier), evaluates the ten
spec section 7 conditions into an explicit `eligibility_conditions` map (D16-08), reduces that map
to one of the nine section 6 states through one pinned precedence constant (D16-12), derives
`demo_eligible` from the map, and writes an atomically replaced, schema-validated
`generated/demo/demo_0_control_support_matrix.json`.

Both modes declared by `MATRIX_MODES` run through the same functions (D16-04, "one code path, one
flag"). `build_control_support_matrix` invokes both: the published pass fixes `rows`, `validation`
and `derived_counts` first; the candidate pass then attaches a separately labelled
`candidate_classification` block per row plus the top-level `candidate_source_ledger` and
`candidate_delta_summary` keys. Nothing computed by the candidate pass is ever written into the
published rows, validation or counts -- `test_candidate_isolation_holds` polices this, observed
RED first against two leak mutants (M16-07, M16-08).

The published-authority classification computes whatever the ten conditions and the reduction
constant produce -- no count is a target. Under this branch's measured inputs (the catalog is
`PROVISIONAL` on every row, the evaluator code is untracked, and no demo target class exists) the
computed `demo_eligible_count` and `machine_ready_count` are very likely both zero; that is a
legitimate DEMO-0 result, not a defect.
"""

from __future__ import annotations

import argparse
import ast
import glob as glob_module
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Final

import yaml
from jsonschema import Draft202012Validator

from hayes_verify.demo0_git_reader import (
    path_git_state,
    read_blob_bytes_at,
    resolve_head_commit,
)
from hayes_verify.demo0_population_gate import EXPECTED_CONTROL_COUNT, EXPECTED_CONTROL_IDS
from hayes_verify.demo0_source_classifier import (
    ACTIVATED,
    CANDIDATE,
    PUBLISHED,
    classify_from_git_state,
    eligibility_authority_admission,
)

SCHEMA_VERSION: Final[str] = "1.0.0"

_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

SCHEMA_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "schemas" / "demo0_control_support_matrix.schema.json"
)
DEFAULT_OUTPUT_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "generated" / "demo" / "demo_0_control_support_matrix.json"
)
AUTHORITY_RECORD_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "generated" / "demo" / "demo_0_authority_record.json"
)

EXIT_MATRIX_INVALID: Final[int] = 3
EXIT_MATRIX_REFUSED: Final[int] = 4

# The two matrix modes (D16-04). Both run through the same evaluation functions; only source
# admission (`_admits`) reads this flag.
PUBLISHED_AUTHORITY_MODE: Final[str] = "PUBLISHED_AUTHORITY"
CANDIDATE_SHADOW_MODE: Final[str] = "CANDIDATE_SHADOW"
MATRIX_MODES: Final[frozenset[str]] = frozenset({PUBLISHED_AUTHORITY_MODE, CANDIDATE_SHADOW_MODE})

# The four EMS-side published sources this reconciliation cites, in declared order.
PUBLISHED_EMS_SOURCE_PATHS: Final[tuple[str, ...]] = (
    "registry/control_catalog.yaml",
    "registry/wave2d/scope.json",
    "registry/control_scope_registry.yaml",
    "registry/archive_assessment_applicability_authority.json",
)
PUBLISHED_REGISTRY_PATH: Final[str] = "registry/wave2d_evaluator_registry_v1_5.json"
CANDIDATE_REGISTRY_PATH: Final[str] = "registry/wave2d_evaluator_registry_v1_8.json"
CANDIDATE_DRAFT_REGISTRY_PATH: Final[str] = "registry/wave2d_evaluator_registry_v1_8_draft.json"
RULES_FILE_GLOB: Final[str] = "registry/*_rules*.json"
EVALUATOR_REGISTRY_MODULE_PATH: Final[str] = "src/hayes_verify/evaluator_registry.py"
EVALUATOR_FAMILIES_DIR: Final[str] = "src/hayes_verify/evaluator_families"

DEMONSTRATED: Final[str] = "DEMONSTRATED"
NOT_DEMONSTRATED: Final[str] = "NOT_DEMONSTRATED"
FAILED: Final[str] = "FAILED"
CONDITION_STATUSES: Final[frozenset[str]] = frozenset({DEMONSTRATED, NOT_DEMONSTRATED, FAILED})

# The ten spec section 7 condition keys, in declared numeric order (never `sorted(...)`, which
# would place "10" before "2").
CONDITION_KEYS: Final[tuple[str, ...]] = tuple(str(n) for n in range(1, 11))
# D16-13: the machine-side subset that defines MACHINE_READY.
MACHINE_SIDE_CONDITION_KEYS: Final[tuple[str, ...]] = ("3", "4", "5", "7", "8", "9")

# The nine spec section 6 machine-support states.
MACHINE_READY: Final[str] = "MACHINE_READY"
PARTIAL: Final[str] = "PARTIAL"
HUMAN_REVIEW_REQUIRED: Final[str] = "HUMAN_REVIEW_REQUIRED"
AUTHORITY_GAP: Final[str] = "AUTHORITY_GAP"
COLLECTOR_GAP: Final[str] = "COLLECTOR_GAP"
EVALUATOR_GAP: Final[str] = "EVALUATOR_GAP"
RUNTIME_ROUTE_GAP: Final[str] = "RUNTIME_ROUTE_GAP"
DETECTOR_QUALITY_GAP: Final[str] = "DETECTOR_QUALITY_GAP"
UNSUPPORTED: Final[str] = "UNSUPPORTED"
MACHINE_SUPPORT_STATES: Final[frozenset[str]] = frozenset(
    {
        MACHINE_READY,
        PARTIAL,
        HUMAN_REVIEW_REQUIRED,
        AUTHORITY_GAP,
        COLLECTOR_GAP,
        EVALUATOR_GAP,
        RUNTIME_ROUTE_GAP,
        DETECTOR_QUALITY_GAP,
        UNSUPPORTED,
    }
)

# D16-12's one pinned precedence order, most fundamental gap first. `select_machine_support_state`
# iterates this tuple; it never uses a hand-written if/elif chain.
MACHINE_SUPPORT_STATE_PRECEDENCE: Final[tuple[str, ...]] = (
    AUTHORITY_GAP,
    UNSUPPORTED,
    EVALUATOR_GAP,
    COLLECTOR_GAP,
    RUNTIME_ROUTE_GAP,
    DETECTOR_QUALITY_GAP,
    HUMAN_REVIEW_REQUIRED,
    PARTIAL,
    MACHINE_READY,
)

# Condition 1 (identity) reason codes.
IDENTITY_CONFIRMED: Final[str] = "IDENTITY_CONFIRMED"
IDENTITY_SOURCE_NOT_ADMITTED: Final[str] = "IDENTITY_SOURCE_NOT_ADMITTED"
IDENTITY_NAME_ABSENT: Final[str] = "IDENTITY_NAME_ABSENT"
IDENTITY_NAME_MISMATCH: Final[str] = "IDENTITY_NAME_MISMATCH"

# Condition 2 (applicability) reason codes.
APPLICABILITY_RESOLVABLE: Final[str] = "APPLICABILITY_RESOLVABLE"
APPLICABILITY_AUTHORITY_NOT_ADMITTED: Final[str] = "APPLICABILITY_AUTHORITY_NOT_ADMITTED"
APPLICABILITY_AUTHORITY_ENTRY_ABSENT: Final[str] = "APPLICABILITY_AUTHORITY_ENTRY_ABSENT"
APPLICABILITY_CLASSIFICATION_PROVISIONAL: Final[str] = "APPLICABILITY_CLASSIFICATION_PROVISIONAL"
APPLICABILITY_AUTHORITY_ARCHIVE_SCOPED: Final[str] = "APPLICABILITY_AUTHORITY_ARCHIVE_SCOPED"
APPLICABILITY_REQUIRES_TARGET_CLASSIFICATION: Final[str] = (
    "APPLICABILITY_REQUIRES_TARGET_CLASSIFICATION"
)

# Condition 3 (evidence authority agreement) reason codes.
EVIDENCE_AUTHORITY_AGREED: Final[str] = "EVIDENCE_AUTHORITY_AGREED"
EVIDENCE_AUTHORITY_SOURCE_NOT_ADMITTED: Final[str] = "EVIDENCE_AUTHORITY_SOURCE_NOT_ADMITTED"
EVIDENCE_AUTHORITY_ABSENT: Final[str] = "EVIDENCE_AUTHORITY_ABSENT"
EVIDENCE_AUTHORITY_SOURCES_DISAGREE: Final[str] = "EVIDENCE_AUTHORITY_SOURCES_DISAGREE"

# Condition 4 (route) reason codes.
ROUTE_RULES_ENTRY_PRESENT: Final[str] = "ROUTE_RULES_ENTRY_PRESENT"
ROUTE_FAMILY_UNKNOWN: Final[str] = "ROUTE_FAMILY_UNKNOWN"
ROUTE_NO_ADMITTED_RULES_FILE: Final[str] = "ROUTE_NO_ADMITTED_RULES_FILE"
ROUTE_NO_RULES_ENTRY: Final[str] = "ROUTE_NO_RULES_ENTRY"
ROUTE_RULES_ENTRY_UNSUPPORTED: Final[str] = "ROUTE_RULES_ENTRY_UNSUPPORTED"
ROUTE_RULES_ENTRY_INCOMPLETE: Final[str] = "ROUTE_RULES_ENTRY_INCOMPLETE"

# Condition 5 (evaluator) reason codes.
EVALUATOR_CONFIRMED: Final[str] = "EVALUATOR_CONFIRMED"
REGISTRY_SOURCE_NOT_ADMITTED: Final[str] = "REGISTRY_SOURCE_NOT_ADMITTED"
REGISTRY_SOURCE_MALFORMED: Final[str] = "REGISTRY_SOURCE_MALFORMED"
REGISTRY_ROW_ABSENT: Final[str] = "REGISTRY_ROW_ABSENT"
REGISTRY_DECLARES_UNSUPPORTED: Final[str] = "REGISTRY_DECLARES_UNSUPPORTED"
REGISTRY_ROW_NOT_IMPLEMENTED: Final[str] = "REGISTRY_ROW_NOT_IMPLEMENTED"
REGISTRY_HEADER_CONTRADICTS_ROWS: Final[str] = "REGISTRY_HEADER_CONTRADICTS_ROWS"
EVALUATOR_CODE_NOT_ADMITTED: Final[str] = "EVALUATOR_CODE_NOT_ADMITTED"
EVALUATOR_FAMILY_MODULE_ABSENT: Final[str] = "EVALUATOR_FAMILY_MODULE_ABSENT"

# Condition 6 (target technology) reason code.
TARGET_CLASS_UNDEFINED: Final[str] = "TARGET_CLASS_UNDEFINED"

# Conditions 7-10 (named-test evidence) reason codes.
NAMED_TEST_ADMITTED: Final[str] = "NAMED_TEST_ADMITTED"
NO_ADMITTED_NAMED_TEST: Final[str] = "NO_ADMITTED_NAMED_TEST"

CONDITION_REASON_CODES: Final[frozenset[str]] = frozenset(
    {
        IDENTITY_CONFIRMED,
        IDENTITY_SOURCE_NOT_ADMITTED,
        IDENTITY_NAME_ABSENT,
        IDENTITY_NAME_MISMATCH,
        APPLICABILITY_RESOLVABLE,
        APPLICABILITY_AUTHORITY_NOT_ADMITTED,
        APPLICABILITY_AUTHORITY_ENTRY_ABSENT,
        APPLICABILITY_CLASSIFICATION_PROVISIONAL,
        APPLICABILITY_AUTHORITY_ARCHIVE_SCOPED,
        APPLICABILITY_REQUIRES_TARGET_CLASSIFICATION,
        EVIDENCE_AUTHORITY_AGREED,
        EVIDENCE_AUTHORITY_SOURCE_NOT_ADMITTED,
        EVIDENCE_AUTHORITY_ABSENT,
        EVIDENCE_AUTHORITY_SOURCES_DISAGREE,
        ROUTE_RULES_ENTRY_PRESENT,
        ROUTE_FAMILY_UNKNOWN,
        ROUTE_NO_ADMITTED_RULES_FILE,
        ROUTE_NO_RULES_ENTRY,
        ROUTE_RULES_ENTRY_UNSUPPORTED,
        ROUTE_RULES_ENTRY_INCOMPLETE,
        EVALUATOR_CONFIRMED,
        REGISTRY_SOURCE_NOT_ADMITTED,
        REGISTRY_SOURCE_MALFORMED,
        REGISTRY_ROW_ABSENT,
        REGISTRY_DECLARES_UNSUPPORTED,
        REGISTRY_ROW_NOT_IMPLEMENTED,
        REGISTRY_HEADER_CONTRADICTS_ROWS,
        EVALUATOR_CODE_NOT_ADMITTED,
        EVALUATOR_FAMILY_MODULE_ABSENT,
        TARGET_CLASS_UNDEFINED,
        NAMED_TEST_ADMITTED,
        NO_ADMITTED_NAMED_TEST,
    }
)

# The condition-5 reason codes that name a gap in the registry's own authority (D16-12's
# AUTHORITY_GAP arm) rather than a gap in the evaluator code beneath an admitted registry row.
REGISTRY_AUTHORITY_GAP_CODES: Final[frozenset[str]] = frozenset(
    {
        REGISTRY_SOURCE_NOT_ADMITTED,
        REGISTRY_SOURCE_MALFORMED,
        REGISTRY_ROW_ABSENT,
        REGISTRY_HEADER_CONTRADICTS_ROWS,
    }
)

# D16-05/D16-10's three settled string values, read from the EMS sources, never invented.
_ARCHIVE_ASSESSMENT_SEMANTICS: Final[str] = "CURRENT_POLICY_AGAINST_HISTORICAL_SNAPSHOT"
_UNKNOWN_TREATMENT_UNRESOLVED: Final[str] = "APPLICABILITY_UNRESOLVED"
_SETTLED_CLASSIFICATION_STATUS: Final[str] = "APPROVED"

# D16-11: conditions 7-10 read a named test's own function name for the behaviour it exercises.
# Each pattern is underscore-boundary anchored so it matches a whole token inside the name, not an
# arbitrary substring run.
CONDITION_TEST_NAME_PATTERNS: Final[dict[str, re.Pattern[str]]] = {
    "7": re.compile(r"(?:^|_)(?:fails?_closed|missing|malformed|absent)(?:_|$)"),
    "8": re.compile(r"(?:^|_)(?:provenance)(?:_|$)"),
    "9": re.compile(r"(?:^|_)(?:unsupported|never_pass|not_pass)(?:_|$)"),
    "10": re.compile(r"(?:^|_)(?:explain|explanation|rationale)(?:_|$)"),
}

# D16-15: seven closed, pairwise-disjoint concept vocabularies (the three run-dependent ones each
# carry a single "no run happened" token, never null and never absent).
APPLICABILITY_STATES: Final[frozenset[str]] = frozenset(
    {"APPLICABILITY_RESOLVABLE", "APPLICABILITY_UNRESOLVED"}
)
EVIDENCE_SUFFICIENCY_STATES: Final[frozenset[str]] = frozenset(
    {
        "EVIDENCE_REQUIREMENT_DEFINED",
        "EVIDENCE_REQUIREMENT_UNDETERMINED",
        "EVIDENCE_REQUIREMENT_CONFLICTED",
    }
)
MACHINE_RESULT_STATES: Final[frozenset[str]] = frozenset({"MACHINE_RESULT_NOT_PRODUCED_NO_RUN"})
HUMAN_REVIEW_STATES: Final[frozenset[str]] = frozenset(
    {"HUMAN_REVIEW_REQUIRED", "HUMAN_REVIEW_REQUIREMENT_UNDETERMINED"}
)
FINAL_ACCEPTANCE_STATES: Final[frozenset[str]] = frozenset(
    {"FINAL_ACCEPTANCE_NOT_PERFORMED_NO_RUN"}
)
EVIDENCE_PROMOTION_STATES: Final[frozenset[str]] = frozenset(
    {"EVIDENCE_PROMOTION_NOT_PERFORMED_NO_RUN"}
)
RUNTIME_EVIDENCE_STATES: Final[frozenset[str]] = frozenset(
    {"RUNTIME_EVIDENCE_REQUIRED", "RUNTIME_EVIDENCE_UNDETERMINED"}
)

# The seven D16-15 concepts, in declared order, paired with the row field that carries each one.
# Human Review is represented by the section 5 field `requires_human_review`, so no concept is
# carried by two fields.
LIFECYCLE_CONCEPT_FIELDS: Final[tuple[tuple[str, str], ...]] = (
    ("applicability", "applicability_classification"),
    ("machine_support", "machine_support_state"),
    ("evidence_sufficiency", "evidence_sufficiency_state"),
    ("machine_result", "machine_result_state"),
    ("human_review", "requires_human_review"),
    ("final_acceptance", "final_acceptance_state"),
    ("evidence_promotion", "evidence_promotion_state"),
)
LIFECYCLE_CONCEPT_VOCABULARIES: Final[dict[str, frozenset[str]]] = {
    "applicability": APPLICABILITY_STATES,
    "machine_support": MACHINE_SUPPORT_STATES,
    "evidence_sufficiency": EVIDENCE_SUFFICIENCY_STATES,
    "machine_result": MACHINE_RESULT_STATES,
    "human_review": HUMAN_REVIEW_STATES,
    "final_acceptance": FINAL_ACCEPTANCE_STATES,
    "evidence_promotion": EVIDENCE_PROMOTION_STATES,
}
# D16-14: the one documented, test-pinned token shared between two of the seven vocabularies above.
SHARED_TOKEN_EXCEPTIONS: Final[frozenset[tuple[str, str, str]]] = frozenset(
    {("machine_support", "human_review", "HUMAN_REVIEW_REQUIRED")}
)

# The nineteen spec section 5 row fields, in spec order.
SPEC_ROW_FIELDS: Final[tuple[str, ...]] = (
    "control_id",
    "control_name",
    "ems_authority_source",
    "applicability_authority_source",
    "measure_authority_source",
    "evidence_authority_source",
    "collector",
    "collector_version_or_identity",
    "evaluator",
    "evaluator_family",
    "evaluator_version_or_identity",
    "supported_technologies",
    "requires_runtime_evidence",
    "requires_human_review",
    "machine_support_state",
    "demo_eligible",
    "blocking_reason",
    "source_paths",
    "notes",
)
# D16-08's ten-key map plus D16-15's five added concept fields -- a field added beyond section 5's
# nineteen, following the D15-11 recorded-addition precedent.
RECORDED_ROW_ADDITIONS: Final[tuple[str, ...]] = (
    "eligibility_conditions",
    "applicability_classification",
    "evidence_sufficiency_state",
    "machine_result_state",
    "final_acceptance_state",
    "evidence_promotion_state",
)

CITED: Final[str] = "CITED"
CONFLICTED: Final[str] = "CONFLICTED"
NO_SOURCE: Final[str] = "NO_SOURCE"
RESOLVED: Final[str] = "RESOLVED"


class ControlSupportMatrixInvalidError(ValueError):
    """Raised by `write_control_support_matrix` when `matrix` fails schema validation or one of
    `_semantic_contradictions`' checks. A matrix that fails either check is never written."""


class ControlSupportMatrixRefusedError(ValueError):
    """Raised by `load_authority_population` when the authority record's population is not
    `READY_FOR_SPECIFICATION` with exactly the validated 80-control population, or its EMS commit
    is not a resolvable 40-hex object name. No matrix is built from an unresolved population."""


# ---------------------------------------------------------------------------------------------
# Loading
# ---------------------------------------------------------------------------------------------

_FULL_COMMIT_RE: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")


def load_authority_population(authority_record_path: Path) -> dict:
    """Read the Phase 15 authority record's validated 80-control population -- this function
    never calls `evaluate_population`/`evaluate_authoritative_population`. Returns
    `{"control_ids": tuple, "ems_commit": str}`. Raises `ControlSupportMatrixRefusedError`, naming
    the offending field, when the file is unreadable or not JSON, the population gate is not
    `READY_FOR_SPECIFICATION`, `VALIDATED_CONTROL_IDS` is not exactly `EXPECTED_CONTROL_IDS`, or
    `ems.resolved_commit` is not 40 lowercase hex."""
    try:
        text = Path(authority_record_path).read_text(encoding="utf-8")
    except OSError as exc:
        raise ControlSupportMatrixRefusedError(
            f"authority_record_path is unreadable: {exc}"
        ) from exc
    try:
        record = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ControlSupportMatrixRefusedError(
            f"authority_record_path is not valid JSON: {exc}"
        ) from exc
    if not isinstance(record, dict):
        raise ControlSupportMatrixRefusedError(
            "authority_record_path did not parse to a JSON object"
        )

    population = record.get("population_gate_result")
    if not isinstance(population, dict):
        raise ControlSupportMatrixRefusedError(
            "population_gate_result is missing or is not an object"
        )

    status = population.get("DEMO_0_STATUS")
    if status != "READY_FOR_SPECIFICATION":
        raise ControlSupportMatrixRefusedError(
            f"population_gate_result.DEMO_0_STATUS is not READY_FOR_SPECIFICATION "
            f"(observed {status!r})"
        )

    validated = population.get("VALIDATED_CONTROL_IDS")
    if not isinstance(validated, list) or validated != list(EXPECTED_CONTROL_IDS):
        raise ControlSupportMatrixRefusedError(
            "population_gate_result.VALIDATED_CONTROL_IDS does not equal EXPECTED_CONTROL_IDS"
        )

    ems = record.get("ems")
    if not isinstance(ems, dict):
        raise ControlSupportMatrixRefusedError("ems is missing or is not an object")

    ems_commit = ems.get("resolved_commit")
    if not isinstance(ems_commit, str) or not _FULL_COMMIT_RE.fullmatch(ems_commit):
        raise ControlSupportMatrixRefusedError(
            f"ems.resolved_commit is not 40 lowercase hex (observed {ems_commit!r})"
        )

    return {"control_ids": tuple(validated), "ems_commit": ems_commit}


def _classify_path(path: str, *, repository_root: Path) -> dict:
    git_state = path_git_state(path, repository_root=repository_root)
    return classify_from_git_state(path, git_state)


def _admission_info(classification: object, *, source_path: str, mode: str) -> dict:
    """The one place a mode changes admission. `PUBLISHED_AUTHORITY_MODE` routes through
    `eligibility_authority_admission` unchanged; `CANDIDATE_SHADOW_MODE` additionally admits
    `CANDIDATE`. `UNRESOLVED` is refused in both modes."""
    if mode == PUBLISHED_AUTHORITY_MODE:
        return eligibility_authority_admission(classification, source_path=source_path)
    if mode == CANDIDATE_SHADOW_MODE:
        admitted = classification in {PUBLISHED, ACTIVATED, CANDIDATE}
        refusal_reason = (
            None if admitted else f"CANDIDATE_SHADOW_REFUSED_UNRESOLVED_SOURCE: {source_path}"
        )
        return {
            "admitted": admitted,
            "refusal_reason": refusal_reason,
            "classification": classification,
            "source_path": source_path,
        }
    raise ValueError(f"unknown matrix mode: {mode!r}")


def _admits(classification: object, *, source_path: str, mode: str) -> bool:
    """`True` when `classification` is admitted as eligibility authority under `mode`."""
    return bool(_admission_info(classification, source_path=source_path, mode=mode)["admitted"])


def _uniform_classification_status(parsed: object) -> str | None:
    """`None` unless `parsed["controls"]` is a non-empty list of dicts whose `classification_
    status` values are all identical, in which case that one value is returned."""
    if not isinstance(parsed, dict):
        return None
    controls = parsed.get("controls")
    if not isinstance(controls, list) or not controls:
        return None
    statuses = {
        entry.get("classification_status") for entry in controls if isinstance(entry, dict)
    }
    if len(statuses) == 1:
        value = next(iter(statuses))
        return value if isinstance(value, str) else None
    return None


def _ems_content_declared_status(path: str, parsed: object) -> str | None:
    if path in (PUBLISHED_EMS_SOURCE_PATHS[0], PUBLISHED_EMS_SOURCE_PATHS[2]):
        return _uniform_classification_status(parsed)
    if isinstance(parsed, dict):
        value = parsed.get("status")
        if isinstance(value, str):
            return value
    return None


def _load_ems_source(path: str, *, ems_repository_root: Path, ems_commit: str) -> dict:
    """One `PUBLISHED_EMS_SOURCE_PATHS` entry, classified via `path_git_state` +
    `classify_from_git_state` on the EMS root, admitted via `eligibility_authority_admission` in
    every mode (D16-04's candidate set is Hayes-side only), and read from the committed blob at
    `ems_commit` when admitted."""
    classified = _classify_path(path, repository_root=ems_repository_root)
    classification = classified["classification"]
    admission = eligibility_authority_admission(classification, source_path=path)

    parsed: object | None = None
    load_error: str | None = None
    if admission["admitted"]:
        blob = read_blob_bytes_at(ems_commit, path, repository_root=ems_repository_root)
        if blob is None:
            load_error = "BLOB_UNREADABLE"
        else:
            try:
                if path.endswith((".yaml", ".yml")):
                    parsed = yaml.safe_load(blob)
                else:
                    parsed = json.loads(blob)
            except (yaml.YAMLError, json.JSONDecodeError, UnicodeDecodeError):
                load_error = "PARSE_FAILED"
                parsed = None

    return {
        "repository": "ems",
        "path": path,
        "classification": classification,
        "classification_reason": classified["reason"],
        "admitted": admission["admitted"],
        "refusal_reason": admission["refusal_reason"],
        "read_mode": "blob",
        "content_declared_status": _ems_content_declared_status(path, parsed),
        "parsed": parsed,
        "load_error": load_error,
    }


def _load_registry_source(
    path: str, *, hayes_repository_root: Path, hayes_commit: str | None, mode: str
) -> dict:
    """The governing Hayes-side evaluator registry -- `PUBLISHED_REGISTRY_PATH` in published mode,
    `CANDIDATE_REGISTRY_PATH` in candidate mode. Published content is read from the committed blob
    at `hayes_commit`; candidate content is a deliberate read of on-disk content."""
    classified = _classify_path(path, repository_root=hayes_repository_root)
    classification = classified["classification"]
    info = _admission_info(classification, source_path=path, mode=mode)
    admitted = bool(info["admitted"])

    parsed: object | None = None
    load_error: str | None = None
    if mode == PUBLISHED_AUTHORITY_MODE:
        read_mode = "blob"
        if admitted:
            if hayes_commit is None:
                load_error = "BLOB_UNREADABLE"
            else:
                blob = read_blob_bytes_at(hayes_commit, path, repository_root=hayes_repository_root)
                if blob is None:
                    load_error = "BLOB_UNREADABLE"
                else:
                    try:
                        parsed = json.loads(blob)
                    except json.JSONDecodeError:
                        load_error = "PARSE_FAILED"
                        parsed = None
    else:
        read_mode = "working_tree"
        if admitted:
            full_path = Path(hayes_repository_root) / path
            try:
                parsed = json.loads(full_path.read_text(encoding="utf-8"))
            except OSError:
                load_error = "BLOB_UNREADABLE"
            except json.JSONDecodeError:
                load_error = "PARSE_FAILED"
                parsed = None

    content_declared_status = None
    if isinstance(parsed, dict) and isinstance(parsed.get("status"), str):
        content_declared_status = parsed["status"]

    return {
        "repository": "hayes-verify",
        "path": path,
        "classification": classification,
        "classification_reason": classified["reason"],
        "admitted": admitted,
        "refusal_reason": info["refusal_reason"],
        "read_mode": read_mode,
        "content_declared_status": content_declared_status,
        "parsed": parsed,
        "load_error": load_error,
    }


def registry_header_findings(parsed: object, *, source_path: str) -> list[dict]:
    """One `{"source_path", "field": "implementation_state_counts.<STATE>", "header_value",
    "row_count"}` per state where the registry's own header count and its row-derived count
    differ, sorted by field. The rows govern (D16-02); this comparison is the only use of the
    header count."""
    if not isinstance(parsed, dict):
        return []
    header = parsed.get("implementation_state_counts")
    controls = parsed.get("controls")
    if not isinstance(header, dict) or not isinstance(controls, dict):
        return []

    row_counts: dict[str, int] = {}
    for row in controls.values():
        if isinstance(row, dict):
            state = row.get("implementation_state")
            if isinstance(state, str):
                row_counts[state] = row_counts.get(state, 0) + 1

    findings: list[dict] = []
    for state in sorted(set(header) | set(row_counts)):
        header_value = header.get(state)
        row_count = row_counts.get(state, 0)
        if header_value != row_count:
            findings.append(
                {
                    "source_path": source_path,
                    "field": f"implementation_state_counts.{state}",
                    "header_value": header_value,
                    "row_count": row_count,
                }
            )
    return sorted(findings, key=lambda finding: finding["field"])


def _entry_for(parsed: object, control_id: str) -> dict | None:
    """The list-shaped EMS-side entry matching `control_id`, or `None`."""
    if not isinstance(parsed, dict):
        return None
    controls = parsed.get("controls")
    if not isinstance(controls, list):
        return None
    for entry in controls:
        if isinstance(entry, dict) and entry.get("control_id") == control_id:
            return entry
    return None


def _registry_row(parsed: object, control_id: str) -> dict | None:
    """The dict-shaped Hayes-side registry row matching `control_id` (Pitfall 1: `controls` is a
    dict keyed by control ID here, never a list)."""
    if not isinstance(parsed, dict):
        return None
    controls = parsed.get("controls")
    if not isinstance(controls, dict):
        return None
    row = controls.get(control_id)
    return row if isinstance(row, dict) else None


def _load_evaluator_code(
    families: list[str], *, hayes_repository_root: Path, mode: str
) -> dict:
    def entry_for(path: str) -> dict:
        exists = (Path(hayes_repository_root) / path).exists()
        classified = _classify_path(path, repository_root=hayes_repository_root)
        classification = classified["classification"]
        info = _admission_info(classification, source_path=path, mode=mode)
        return {
            "path": path,
            "exists": exists,
            "classification": classification,
            "classification_reason": classified["reason"],
            "admitted": bool(info["admitted"]),
            "refusal_reason": info["refusal_reason"],
        }

    registry_module = entry_for(EVALUATOR_REGISTRY_MODULE_PATH)
    package_init = entry_for(f"{EVALUATOR_FAMILIES_DIR}/__init__.py")
    family_modules = {
        family: entry_for(f"{EVALUATOR_FAMILIES_DIR}/{family}.py") for family in families
    }
    return {
        "registry_module": registry_module,
        "package_init": package_init,
        "family_modules": family_modules,
    }


_CANONICAL_RULES_PATH_RE: Final[re.Pattern[str]] = re.compile(
    r"^registry/([A-Za-z0-9_]+)_rules\.json$"
)


def _load_rules_files(*, hayes_repository_root: Path, mode: str) -> dict:
    """D16-03: the published rules-file set is derived from `git ls-files` at run time, never
    asserted. `by_family` is built only from the canonical `registry/<family>_rules.json` path; a
    `.patched` variant is classified in `on_disk` but never consulted."""
    raw_matches = glob_module.glob(str(Path(hayes_repository_root) / RULES_FILE_GLOB))
    on_disk_paths = sorted(
        Path(match).relative_to(hayes_repository_root).as_posix() for match in raw_matches
    )

    on_disk_entries: list[dict] = []
    published_paths: list[str] = []
    entries_by_path: dict[str, dict] = {}
    for rel_path in on_disk_paths:
        classified = _classify_path(rel_path, repository_root=hayes_repository_root)
        classification = classified["classification"]
        info = _admission_info(classification, source_path=rel_path, mode=mode)
        entry = {
            "path": rel_path,
            "classification": classification,
            "classification_reason": classified["reason"],
            "admitted": bool(info["admitted"]),
            "refusal_reason": info["refusal_reason"],
        }
        on_disk_entries.append(entry)
        entries_by_path[rel_path] = entry
        if classification == PUBLISHED:
            published_paths.append(rel_path)

    by_family: dict[str, dict] = {}
    for rel_path, entry in entries_by_path.items():
        match = _CANONICAL_RULES_PATH_RE.fullmatch(rel_path)
        if not match:
            continue
        family = match.group(1)
        parsed = None
        if entry["admitted"]:
            full_path = Path(hayes_repository_root) / rel_path
            try:
                parsed = json.loads(full_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                parsed = None
        by_family[family] = {**entry, "parsed": parsed}

    return {
        "on_disk": on_disk_entries,
        "published_paths": sorted(published_paths),
        "by_family": by_family,
    }


def _load_test_evidence(*, hayes_repository_root: Path, mode: str) -> dict:
    """Scans `tests/test_*.py` for a top-level import of an evaluator family module. Only
    matching modules are classified; `test_names` are the sorted top-level `def test_*` names.
    Admission is routed through `_admission_info(classification, source_path=rel_path, mode=mode)`
    -- the same mode-aware call every sibling loader (`_load_registry_source`,
    `_load_evaluator_code`, `_load_rules_files`) already makes -- so a real untracked candidate
    test module is admitted for conditions 7-10 under `CANDIDATE_SHADOW_MODE` (D16-04/D16-11) and
    never under `PUBLISHED_AUTHORITY_MODE` (CTRL-05). Fixes CR16-01: this loader previously always
    called the strict, published-only `eligibility_authority_admission` gate regardless of mode."""
    tests_dir = Path(hayes_repository_root) / "tests"
    by_family: dict[str, list[dict]] = {}
    scan_errors: list[str] = []

    for test_path in sorted(tests_dir.glob("test_*.py")):
        rel_path = test_path.relative_to(hayes_repository_root).as_posix()
        try:
            source = test_path.read_text(encoding="utf-8")
            tree = ast.parse(source)
        except (OSError, UnicodeDecodeError, SyntaxError) as exc:
            scan_errors.append(f"{rel_path}: {exc}")
            continue

        matched_families: set[str] = set()
        for node in tree.body:
            if isinstance(node, ast.ImportFrom) and node.module:
                if node.module.startswith("hayes_verify.evaluator_families."):
                    matched_families.add(node.module.rsplit(".", 1)[-1])
                elif node.module == "hayes_verify.evaluator_families":
                    matched_families.update(alias.name for alias in node.names)
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name.startswith("hayes_verify.evaluator_families."):
                        matched_families.add(alias.name.rsplit(".", 1)[-1])

        if not matched_families:
            continue

        test_names = sorted(
            node.name
            for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
        )
        classified = _classify_path(rel_path, repository_root=hayes_repository_root)
        classification = classified["classification"]
        admission = _admission_info(classification, source_path=rel_path, mode=mode)
        for family in matched_families:
            by_family.setdefault(family, []).append(
                {
                    "path": rel_path,
                    "classification": classification,
                    "classification_reason": classified["reason"],
                    "admitted": bool(admission["admitted"]),
                    "test_names": test_names,
                }
            )

    return {"by_family": by_family, "scan_errors": sorted(scan_errors)}


def load_matrix_sources(
    *,
    hayes_repository_root: Path,
    ems_repository_root: Path,
    authority_record_path: Path,
    mode: str,
) -> dict:
    """The only impure input to classification. Returns a "MatrixSources" dict:

    - `"mode"`, `"control_ids"`, `"ems_commit"`, `"hayes_commit"` (from `resolve_head_commit` on
      the Hayes root).
    - `"ems_sources"`: a dict keyed by each `PUBLISHED_EMS_SOURCE_PATHS` path, each value
      `{"repository": "ems", "path", "classification", "classification_reason", "admitted",
      "refusal_reason", "read_mode": "blob", "content_declared_status", "parsed", "load_error"}`.
    - `"registry"`: `{"repository": "hayes-verify", "path", "classification",
      "classification_reason", "admitted", "refusal_reason", "read_mode",
      "content_declared_status", "parsed", "load_error"}` for the mode's governing registry.
    - `"registry_header_findings"`: `registry_header_findings(registry["parsed"], ...)`.
    - `"evaluator_code"`: `{"registry_module", "package_init", "family_modules": {family: entry}}`,
      each entry `{"path", "exists", "classification", "classification_reason", "admitted",
      "refusal_reason"}`.
    - `"rules_files"`: `{"on_disk": [...], "published_paths": [...], "by_family": {family: entry
      plus "parsed"}}`.
    - `"test_evidence"`: `{"by_family": {family: [{"path", "classification",
      "classification_reason", "admitted", "test_names"}]}, "scan_errors": [...]}`.
    """
    if mode not in MATRIX_MODES:
        raise ValueError(f"unknown matrix mode: {mode!r}")

    population = load_authority_population(authority_record_path)
    control_ids = population["control_ids"]
    ems_commit = population["ems_commit"]

    hayes_head = resolve_head_commit(repository_root=hayes_repository_root)
    hayes_commit = hayes_head.get("commit")

    ems_sources = {
        path: _load_ems_source(path, ems_repository_root=ems_repository_root, ems_commit=ems_commit)
        for path in PUBLISHED_EMS_SOURCE_PATHS
    }

    registry_path = (
        PUBLISHED_REGISTRY_PATH if mode == PUBLISHED_AUTHORITY_MODE else CANDIDATE_REGISTRY_PATH
    )
    registry = _load_registry_source(
        registry_path,
        hayes_repository_root=hayes_repository_root,
        hayes_commit=hayes_commit,
        mode=mode,
    )
    findings = registry_header_findings(registry["parsed"], source_path=registry_path)

    families: list[str] = []
    registry_parsed = registry["parsed"]
    if isinstance(registry_parsed, dict) and isinstance(registry_parsed.get("controls"), dict):
        families = sorted(
            {
                row.get("family")
                for row in registry_parsed["controls"].values()
                if isinstance(row, dict) and isinstance(row.get("family"), str)
            }
        )

    evaluator_code = _load_evaluator_code(
        families, hayes_repository_root=hayes_repository_root, mode=mode
    )
    rules_files = _load_rules_files(hayes_repository_root=hayes_repository_root, mode=mode)
    test_evidence = _load_test_evidence(hayes_repository_root=hayes_repository_root, mode=mode)

    return {
        "mode": mode,
        "control_ids": control_ids,
        "ems_commit": ems_commit,
        "hayes_commit": hayes_commit,
        "ems_sources": ems_sources,
        "registry": registry,
        "registry_header_findings": findings,
        "evaluator_code": evaluator_code,
        "rules_files": rules_files,
        "test_evidence": test_evidence,
    }


# ---------------------------------------------------------------------------------------------
# The ten conditions
# ---------------------------------------------------------------------------------------------


def _evaluate_identity_condition(control_id: str, sources: dict) -> dict:
    """Condition 1 (D16-07). Never reads `classification_status` (D16-05)."""
    catalog_path = PUBLISHED_EMS_SOURCE_PATHS[0]
    scope_path = PUBLISHED_EMS_SOURCE_PATHS[1]
    catalog_src = sources["ems_sources"][catalog_path]
    scope_src = sources["ems_sources"][scope_path]

    if not catalog_src["admitted"] or not scope_src["admitted"]:
        return {
            "status": NOT_DEMONSTRATED,
            "reason_codes": [IDENTITY_SOURCE_NOT_ADMITTED],
            "evidence": [f"ems:{catalog_path}", f"ems:{scope_path}"],
        }

    catalog_entry = _entry_for(catalog_src["parsed"], control_id)
    scope_entry = _entry_for(scope_src["parsed"], control_id)
    catalog_name = catalog_entry.get("control_name") if isinstance(catalog_entry, dict) else None
    scope_name = scope_entry.get("control_name") if isinstance(scope_entry, dict) else None

    def usable(name: object) -> bool:
        return isinstance(name, str) and name.strip() != ""

    if not usable(catalog_name) or not usable(scope_name):
        return {
            "status": NOT_DEMONSTRATED,
            "reason_codes": [IDENTITY_NAME_ABSENT],
            "evidence": [f"ems:{catalog_path}", f"ems:{scope_path}"],
        }

    if catalog_name != scope_name:
        return {
            "status": FAILED,
            "reason_codes": [IDENTITY_NAME_MISMATCH],
            "evidence": [
                f"ems:{catalog_path}=control_name={catalog_name!r}",
                f"ems:{scope_path}=control_name={scope_name!r}",
            ],
        }

    return {
        "status": DEMONSTRATED,
        "reason_codes": [IDENTITY_CONFIRMED],
        "evidence": [f"ems:{catalog_path}", f"ems:{scope_path}"],
    }


def _evaluate_applicability_condition(control_id: str, sources: dict) -> dict:
    """Condition 2 (D16-05, D16-10). Never returns `FAILED`."""
    catalog_path = PUBLISHED_EMS_SOURCE_PATHS[0]
    archive_path = PUBLISHED_EMS_SOURCE_PATHS[3]
    catalog_src = sources["ems_sources"][catalog_path]
    archive_src = sources["ems_sources"][archive_path]

    reason_codes: list[str] = []
    evidence: list[str] = []

    archive_entry: dict | None = None
    if not archive_src["admitted"]:
        reason_codes.append(APPLICABILITY_AUTHORITY_NOT_ADMITTED)
        evidence.append(f"ems:{archive_path}: {archive_src['refusal_reason']}")
    else:
        archive_entry = _entry_for(archive_src["parsed"], control_id)
        if archive_entry is None:
            reason_codes.append(APPLICABILITY_AUTHORITY_ENTRY_ABSENT)
            evidence.append(f"ems:{archive_path}: no entry for {control_id}")

    catalog_entry = (
        _entry_for(catalog_src["parsed"], control_id) if catalog_src["admitted"] else None
    )
    classification_status = (
        catalog_entry.get("classification_status") if isinstance(catalog_entry, dict) else None
    )
    if classification_status != _SETTLED_CLASSIFICATION_STATUS:
        reason_codes.append(APPLICABILITY_CLASSIFICATION_PROVISIONAL)
        evidence.append(f"ems:{catalog_path}=classification_status={classification_status!r}")

    authority_id = None
    if isinstance(archive_src["parsed"], dict):
        authority_id = archive_src["parsed"].get("authority_id")

    if archive_entry is not None:
        semantics = archive_entry.get("assessment_semantics")
        if semantics is None and isinstance(archive_src["parsed"], dict):
            semantics = archive_src["parsed"].get("assessment_semantics")
        if semantics == _ARCHIVE_ASSESSMENT_SEMANTICS:
            reason_codes.append(APPLICABILITY_AUTHORITY_ARCHIVE_SCOPED)
            evidence.append(
                f"ems:{archive_path}=assessment_semantics={semantics!r}, "
                f"authority_id={authority_id!r}"
            )
        unknown_treatment = archive_entry.get("classification_unknown_treatment")
        if unknown_treatment == _UNKNOWN_TREATMENT_UNRESOLVED:
            reason_codes.append(APPLICABILITY_REQUIRES_TARGET_CLASSIFICATION)
            evidence.append(
                f"ems:{archive_path}=classification_unknown_treatment={unknown_treatment!r}"
            )

    if reason_codes:
        return {"status": NOT_DEMONSTRATED, "reason_codes": reason_codes, "evidence": evidence}
    return {
        "status": DEMONSTRATED,
        "reason_codes": [APPLICABILITY_RESOLVABLE],
        "evidence": [f"ems:{archive_path}, authority_id={authority_id!r}"],
    }


def _evaluate_evidence_condition(control_id: str, sources: dict) -> dict:
    """Condition 3 (D16-06)."""
    catalog_path = PUBLISHED_EMS_SOURCE_PATHS[0]
    scope_registry_path = PUBLISHED_EMS_SOURCE_PATHS[2]
    catalog_src = sources["ems_sources"][catalog_path]
    scopereg_src = sources["ems_sources"][scope_registry_path]

    if not catalog_src["admitted"] or not scopereg_src["admitted"]:
        return {
            "status": NOT_DEMONSTRATED,
            "reason_codes": [EVIDENCE_AUTHORITY_SOURCE_NOT_ADMITTED],
            "evidence": [f"ems:{catalog_path}", f"ems:{scope_registry_path}"],
        }

    catalog_entry = _entry_for(catalog_src["parsed"], control_id)
    scopereg_entry = _entry_for(scopereg_src["parsed"], control_id)

    def field(entry: object, name: str) -> object | None:
        return entry.get(name) if isinstance(entry, dict) else None

    def usable(value: object) -> bool:
        return isinstance(value, str) and value.strip() != ""

    scope1, scope2 = field(catalog_entry, "scope"), field(scopereg_entry, "scope")
    evid1 = field(catalog_entry, "evidence_authority")
    evid2 = field(scopereg_entry, "evidence_authority")

    if not all(usable(v) for v in (scope1, scope2, evid1, evid2)):
        return {
            "status": NOT_DEMONSTRATED,
            "reason_codes": [EVIDENCE_AUTHORITY_ABSENT],
            "evidence": [f"ems:{catalog_path}", f"ems:{scope_registry_path}"],
        }

    disagreements = []
    if scope1 != scope2:
        disagreements.append(("scope", scope1, scope2))
    if evid1 != evid2:
        disagreements.append(("evidence_authority", evid1, evid2))

    if disagreements:
        evidence = [
            f"{name}: ems:{catalog_path}={v1} vs ems:{scope_registry_path}={v2}"
            for name, v1, v2 in disagreements
        ]
        return {
            "status": FAILED,
            "reason_codes": [EVIDENCE_AUTHORITY_SOURCES_DISAGREE],
            "evidence": evidence,
        }

    return {
        "status": DEMONSTRATED,
        "reason_codes": [EVIDENCE_AUTHORITY_AGREED],
        "evidence": [f"ems:{catalog_path}", f"ems:{scope_registry_path}"],
    }


def _evaluate_route_condition(control_id: str, sources: dict) -> dict:
    """Condition 4 (D16-03)."""
    registry_src = sources["registry"]
    registry_row = (
        _registry_row(registry_src["parsed"], control_id) if registry_src["admitted"] else None
    )
    family = registry_row.get("family") if isinstance(registry_row, dict) else None
    if not isinstance(family, str) or not family:
        return {
            "status": NOT_DEMONSTRATED,
            "reason_codes": [ROUTE_FAMILY_UNKNOWN],
            "evidence": [f"hayes-verify:{registry_src['path']}: no resolvable family"],
        }

    canonical_rules_path = f"registry/{family}_rules.json"
    rules_entry = sources["rules_files"]["by_family"].get(family)
    published_list = sources["rules_files"]["published_paths"]

    if rules_entry is None or not rules_entry.get("admitted"):
        refusal = (
            rules_entry.get("refusal_reason") if rules_entry else "no on-disk match for path"
        )
        return {
            "status": NOT_DEMONSTRATED,
            "reason_codes": [ROUTE_NO_ADMITTED_RULES_FILE],
            "evidence": [
                f"hayes-verify:{canonical_rules_path}: {refusal}",
                f"published rules-file set derived at run time: {published_list}",
            ],
        }

    rules = rules_entry.get("parsed")
    rules_map = rules.get("rules") if isinstance(rules, dict) else None
    entry = rules_map.get(control_id) if isinstance(rules_map, dict) else None
    if not isinstance(entry, dict):
        return {
            "status": NOT_DEMONSTRATED,
            "reason_codes": [ROUTE_NO_RULES_ENTRY],
            "evidence": [f"hayes-verify:{canonical_rules_path}: no rules entry for {control_id}"],
        }

    if entry.get("supported") is not True:
        entry_supported = entry.get("supported")
        return {
            "status": FAILED,
            "reason_codes": [ROUTE_RULES_ENTRY_UNSUPPORTED],
            "evidence": [f"hayes-verify:{canonical_rules_path}=supported={entry_supported!r}"],
        }

    evidence_type = entry.get("evidence_type")
    checks = entry.get("checks")
    if not (isinstance(evidence_type, str) and evidence_type) or not (
        isinstance(checks, list) and checks
    ):
        return {
            "status": NOT_DEMONSTRATED,
            "reason_codes": [ROUTE_RULES_ENTRY_INCOMPLETE],
            "evidence": [f"hayes-verify:{canonical_rules_path}: incomplete rules entry"],
        }

    return {
        "status": DEMONSTRATED,
        "reason_codes": [ROUTE_RULES_ENTRY_PRESENT],
        "evidence": [f"hayes-verify:{canonical_rules_path}"],
    }


def _evaluate_evaluator_condition(control_id: str, sources: dict) -> dict:
    """Condition 5 (D16-01, D16-02)."""
    registry_src = sources["registry"]
    registry_path = registry_src["path"]

    if not registry_src["admitted"]:
        return {
            "status": NOT_DEMONSTRATED,
            "reason_codes": [REGISTRY_SOURCE_NOT_ADMITTED],
            "evidence": [f"hayes-verify:{registry_path}: {registry_src['refusal_reason']}"],
        }

    parsed = registry_src["parsed"]
    controls = parsed.get("controls") if isinstance(parsed, dict) else None
    if not isinstance(controls, dict):
        return {
            "status": NOT_DEMONSTRATED,
            "reason_codes": [REGISTRY_SOURCE_MALFORMED],
            "evidence": [f"hayes-verify:{registry_path}: controls is not a mapping"],
        }

    row = controls.get(control_id)
    if not isinstance(row, dict):
        return {
            "status": NOT_DEMONSTRATED,
            "reason_codes": [REGISTRY_ROW_ABSENT],
            "evidence": [f"hayes-verify:{registry_path}: no row for {control_id}"],
        }

    supported = row.get("supported")
    implementation_state = row.get("implementation_state")
    state_evidence = f"hayes-verify:{registry_path}=implementation_state={implementation_state!r}"
    if supported is not True:
        return {
            "status": FAILED,
            "reason_codes": [REGISTRY_DECLARES_UNSUPPORTED],
            "evidence": [state_evidence],
        }
    if implementation_state != "IMPLEMENTED":
        return {
            "status": NOT_DEMONSTRATED,
            "reason_codes": [REGISTRY_ROW_NOT_IMPLEMENTED],
            "evidence": [state_evidence],
        }

    reason_codes: list[str] = []
    evidence: list[str] = []

    matching_findings = [
        finding
        for finding in sources["registry_header_findings"]
        if finding["field"] == f"implementation_state_counts.{implementation_state}"
    ]
    if matching_findings:
        finding = matching_findings[0]
        reason_codes.append(REGISTRY_HEADER_CONTRADICTS_ROWS)
        evidence.append(
            f"hayes-verify:{registry_path}: {finding['field']} header={finding['header_value']} "
            f"rows={finding['row_count']}"
        )

    evaluator_code = sources["evaluator_code"]
    family = row.get("family")
    code_not_admitted: list[str] = []
    for entry in (evaluator_code["registry_module"], evaluator_code["package_init"]):
        if not entry["admitted"]:
            code_not_admitted.append(f"hayes-verify:{entry['path']}: {entry['refusal_reason']}")
    family_entry = evaluator_code["family_modules"].get(family) if isinstance(family, str) else None
    if family_entry is not None and not family_entry["admitted"]:
        code_not_admitted.append(
            f"hayes-verify:{family_entry['path']}: {family_entry['refusal_reason']}"
        )
    if code_not_admitted:
        reason_codes.append(EVALUATOR_CODE_NOT_ADMITTED)
        evidence.extend(code_not_admitted)

    if family_entry is not None and not family_entry["exists"]:
        reason_codes.append(EVALUATOR_FAMILY_MODULE_ABSENT)
        evidence.append(f"hayes-verify:{family_entry['path']}: file does not exist")

    if reason_codes:
        return {"status": NOT_DEMONSTRATED, "reason_codes": reason_codes, "evidence": evidence}
    return {
        "status": DEMONSTRATED,
        "reason_codes": [EVALUATOR_CONFIRMED],
        "evidence": [f"hayes-verify:{registry_path}"],
    }


def _evaluate_target_technology_condition(control_id: str, sources: dict) -> dict:
    """Condition 6 (D16-09). Always `NOT_DEMONSTRATED`; no demo target class is assumed."""
    return {
        "status": NOT_DEMONSTRATED,
        "reason_codes": [TARGET_CLASS_UNDEFINED],
        "evidence": [
            "no demo target class is defined; Phase 17 (TGT-01) writes target criteria only"
        ],
    }


def _evaluate_test_evidence_condition(condition_key: str, control_id: str, sources: dict) -> dict:
    """Conditions 7-10 (D16-11). `DEMONSTRATED` only via a named test in an admitted test module
    importing the row's evaluator family module."""
    registry_src = sources["registry"]
    registry_row = (
        _registry_row(registry_src["parsed"], control_id) if registry_src["admitted"] else None
    )
    family = registry_row.get("family") if isinstance(registry_row, dict) else None
    if not isinstance(family, str) or not family:
        return {
            "status": NOT_DEMONSTRATED,
            "reason_codes": [NO_ADMITTED_NAMED_TEST],
            "evidence": ["no evaluator family resolved for this control"],
        }

    entries = sources["test_evidence"]["by_family"].get(family, [])
    pattern = CONDITION_TEST_NAME_PATTERNS[condition_key]

    node_ids: set[str] = set()
    any_admitted_module = False
    for entry in entries:
        if not entry["admitted"]:
            continue
        any_admitted_module = True
        for name in entry["test_names"]:
            if pattern.search(name):
                node_ids.add(f"{entry['path']}::{name}")

    if node_ids:
        return {
            "status": DEMONSTRATED,
            "reason_codes": [NAMED_TEST_ADMITTED],
            "evidence": sorted(node_ids),
        }

    if not any_admitted_module:
        evidence = [f"no admitted test module imports hayes_verify.evaluator_families.{family}"]
    else:
        evidence = [f"no admitted test name matches condition {condition_key}"]
    return {
        "status": NOT_DEMONSTRATED,
        "reason_codes": [NO_ADMITTED_NAMED_TEST],
        "evidence": evidence,
    }


def evaluate_conditions(control_id: str, sources: dict) -> dict:
    """The ten D16-08 conditions, keyed `CONDITION_KEYS` in that declared insertion order."""
    conditions: dict[str, dict] = {}
    conditions["1"] = _evaluate_identity_condition(control_id, sources)
    conditions["2"] = _evaluate_applicability_condition(control_id, sources)
    conditions["3"] = _evaluate_evidence_condition(control_id, sources)
    conditions["4"] = _evaluate_route_condition(control_id, sources)
    conditions["5"] = _evaluate_evaluator_condition(control_id, sources)
    conditions["6"] = _evaluate_target_technology_condition(control_id, sources)
    for key in ("7", "8", "9", "10"):
        conditions[key] = _evaluate_test_evidence_condition(key, control_id, sources)
    return conditions


# ---------------------------------------------------------------------------------------------
# Derivations
# ---------------------------------------------------------------------------------------------


def derive_demo_eligible(conditions: dict) -> bool:
    """`True` iff every `CONDITION_KEYS` entry is present with status `DEMONSTRATED`."""
    for key in CONDITION_KEYS:
        entry = conditions.get(key)
        if not isinstance(entry, dict) or entry.get("status") != DEMONSTRATED:
            return False
    return True


def select_machine_support_state(
    conditions: dict, *, requires_human_review: str, requires_runtime_evidence: str
) -> str:
    """D16-12's one pinned precedence reduction. Every non-`MACHINE_READY` arm implies some
    machine-side condition is not `DEMONSTRATED` (D16-13)."""
    human = requires_human_review == "HUMAN_REVIEW_REQUIRED"
    runtime = requires_runtime_evidence == "RUNTIME_EVIDENCE_REQUIRED"
    six = all(
        conditions.get(key, {}).get("status") == DEMONSTRATED
        for key in MACHINE_SIDE_CONDITION_KEYS
    )

    c3 = conditions.get("3", {})
    c4 = conditions.get("4", {})
    c5 = conditions.get("5", {})
    c7 = conditions.get("7", {})
    c8 = conditions.get("8", {})
    c9 = conditions.get("9", {})
    c5_reason_codes = set(c5.get("reason_codes", []))

    arms: dict[str, bool] = {
        AUTHORITY_GAP: (
            c3.get("status") != DEMONSTRATED or bool(c5_reason_codes & REGISTRY_AUTHORITY_GAP_CODES)
        ),
        UNSUPPORTED: c5.get("status") == FAILED and not human,
        EVALUATOR_GAP: c5.get("status") == NOT_DEMONSTRATED and not human,
        COLLECTOR_GAP: c4.get("status") != DEMONSTRATED and not runtime and not human,
        RUNTIME_ROUTE_GAP: c4.get("status") != DEMONSTRATED and runtime and not human,
        DETECTOR_QUALITY_GAP: (
            any(c.get("status") == FAILED for c in (c7, c8, c9)) and not human
        ),
        HUMAN_REVIEW_REQUIRED: human and not six,
        PARTIAL: not six,
        MACHINE_READY: six,
    }

    for state in MACHINE_SUPPORT_STATE_PRECEDENCE:
        if arms[state]:
            return state
    raise RuntimeError("no machine_support_state arm fired")


def render_blocking_reason(conditions: dict) -> str | None:
    """`None` when `derive_demo_eligible`. Otherwise every non-`DEMONSTRATED` condition, in
    `CONDITION_KEYS` declared order (never `sorted(...)`)."""
    if derive_demo_eligible(conditions):
        return None
    parts: list[str] = []
    for key in CONDITION_KEYS:
        entry = conditions.get(key, {})
        status = entry.get("status")
        if status == DEMONSTRATED:
            continue
        codes = ", ".join(entry.get("reason_codes", []))
        evid = "; ".join(entry.get("evidence", []))
        parts.append(f"#{key} {status}: {codes} [{evid}]")
    return " | ".join(parts)


# ---------------------------------------------------------------------------------------------
# Rows
# ---------------------------------------------------------------------------------------------


def _sourced_value(state: str, value: object, source_paths: list[str], detail: str) -> dict:
    return {"state": state, "value": value, "source_paths": source_paths, "detail": detail}


def _source_citation(state: str, source_paths: list[str], detail: str) -> dict:
    return {"state": state, "source_paths": source_paths, "detail": detail}


def build_control_row(control_id: str, sources: dict) -> dict:
    """One row, keys in the order `SPEC_ROW_FIELDS` then `RECORDED_ROW_ADDITIONS`."""
    conditions = evaluate_conditions(control_id, sources)

    catalog_path = PUBLISHED_EMS_SOURCE_PATHS[0]
    scope_path = PUBLISHED_EMS_SOURCE_PATHS[1]
    scope_registry_path = PUBLISHED_EMS_SOURCE_PATHS[2]
    archive_path = PUBLISHED_EMS_SOURCE_PATHS[3]

    catalog_src = sources["ems_sources"][catalog_path]
    scope_src = sources["ems_sources"][scope_path]
    archive_src = sources["ems_sources"][archive_path]
    registry_src = sources["registry"]

    catalog_entry = (
        _entry_for(catalog_src["parsed"], control_id) if catalog_src["admitted"] else None
    )
    registry_row = (
        _registry_row(registry_src["parsed"], control_id) if registry_src["admitted"] else None
    )

    catalog_name = catalog_entry.get("control_name") if isinstance(catalog_entry, dict) else None
    if isinstance(catalog_name, str) and catalog_name.strip():
        control_name = _sourced_value(
            RESOLVED,
            catalog_name,
            [f"ems:{catalog_path}"],
            "resolved from the admitted catalog entry",
        )
    else:
        control_name = _sourced_value(
            NO_SOURCE, None, [f"ems:{catalog_path}"], "catalog not admitted or entry/name absent"
        )

    id_path_candidates = ((catalog_path, catalog_src), (scope_path, scope_src))
    admitted_id_paths = [path for path, src in id_path_candidates if src["admitted"]]
    if admitted_id_paths:
        ems_authority_source = _source_citation(
            CITED,
            [f"ems:{p}" for p in admitted_id_paths],
            "control identity sourced from the admitted identity source(s)",
        )
    else:
        ems_authority_source = _source_citation(
            NO_SOURCE,
            [f"ems:{catalog_path}", f"ems:{scope_path}"],
            "neither identity source is admitted",
        )

    archive_parsed = archive_src["parsed"]
    authority_id = archive_parsed.get("authority_id") if isinstance(archive_parsed, dict) else None
    archive_entry = (
        _entry_for(archive_parsed, control_id) if archive_src["admitted"] else None
    )
    semantics = (
        archive_entry.get("assessment_semantics") if isinstance(archive_entry, dict) else None
    )
    if semantics is None and isinstance(archive_parsed, dict):
        semantics = archive_parsed.get("assessment_semantics")
    if archive_src["admitted"] and archive_entry is not None:
        applicability_authority_source = _source_citation(
            CITED,
            [f"ems:{archive_path}"],
            f"authority_id={authority_id!r}, assessment_semantics={semantics!r}",
        )
    else:
        applicability_authority_source = _source_citation(
            NO_SOURCE,
            [f"ems:{archive_path}"],
            "archive applicability authority not admitted or entry absent",
        )

    measure_candidates: list[str] = []
    for path, src in sources["ems_sources"].items():
        if src["admitted"]:
            entry = _entry_for(src["parsed"], control_id)
            if isinstance(entry, dict) and any("measure" in str(k).lower() for k in entry):
                measure_candidates.append(f"ems:{path}")
    if isinstance(registry_row, dict) and any("measure" in str(k).lower() for k in registry_row):
        measure_candidates.append(f"hayes-verify:{registry_src['path']}")
    all_searched = [f"ems:{p}" for p in PUBLISHED_EMS_SOURCE_PATHS] + [
        f"hayes-verify:{registry_src['path']}"
    ]
    if measure_candidates:
        measure_authority_source = _source_citation(
            CITED, sorted(set(measure_candidates)), "carries a key naming a measure"
        )
    else:
        measure_authority_source = _source_citation(
            NO_SOURCE, all_searched, "no admitted source carries a key naming a measure"
        )

    c3 = conditions["3"]
    if c3["status"] == DEMONSTRATED:
        evidence_authority_source = _source_citation(
            CITED,
            [f"ems:{catalog_path}", f"ems:{scope_registry_path}"],
            "catalog and scope registry agree",
        )
    elif c3["status"] == FAILED:
        evidence_authority_source = _source_citation(
            CONFLICTED,
            [f"ems:{catalog_path}", f"ems:{scope_registry_path}"],
            "; ".join(c3["evidence"]),
        )
    else:
        evidence_authority_source = _source_citation(
            NO_SOURCE,
            [f"ems:{catalog_path}", f"ems:{scope_registry_path}"],
            "one or both evidence-authority sources are not admitted or usable",
        )

    def resolved_registry_field(field_name: str) -> dict:
        value = registry_row.get(field_name) if isinstance(registry_row, dict) else None
        if isinstance(value, str) and value.strip():
            return _sourced_value(
                RESOLVED,
                value,
                [f"hayes-verify:{registry_src['path']}"],
                f"resolved from governing registry row field {field_name}",
            )
        return _sourced_value(
            NO_SOURCE,
            None,
            [f"hayes-verify:{registry_src['path']}"],
            f"governing registry row carries no {field_name} key",
        )

    collector = resolved_registry_field("collector")
    collector_version_or_identity = resolved_registry_field("collector_version_or_identity")
    evaluator = resolved_registry_field("evaluator")
    evaluator_version_or_identity = resolved_registry_field("evaluator_version_or_identity")

    family = registry_row.get("family") if isinstance(registry_row, dict) else None
    if isinstance(family, str) and family.strip():
        evaluator_family = _sourced_value(
            RESOLVED,
            family,
            [f"hayes-verify:{registry_src['path']}"],
            "resolved from the governing registry row's family",
        )
    else:
        evaluator_family = _sourced_value(
            NO_SOURCE,
            None,
            [f"hayes-verify:{registry_src['path']}"],
            "governing registry row carries no family",
        )

    tech_candidates: list[tuple[str, object]] = []
    for path, src in sources["ems_sources"].items():
        if src["admitted"]:
            entry = _entry_for(src["parsed"], control_id)
            if isinstance(entry, dict):
                for key, value in entry.items():
                    if "technolog" in str(key).lower():
                        tech_candidates.append((f"ems:{path}", value))
    if isinstance(registry_row, dict):
        for key, value in registry_row.items():
            if "technolog" in str(key).lower():
                tech_candidates.append((f"hayes-verify:{registry_src['path']}", value))
    if tech_candidates:
        supported_technologies = _sourced_value(
            RESOLVED,
            [value for _, value in tech_candidates],
            sorted({p for p, _ in tech_candidates}),
            "resolved from an admitted source key naming a technology",
        )
    else:
        supported_technologies = _sourced_value(
            NO_SOURCE, None, all_searched, "no admitted source carries a key naming a technology"
        )

    requires_runtime_evidence = "RUNTIME_EVIDENCE_UNDETERMINED"
    implementation_state = (
        registry_row.get("implementation_state") if isinstance(registry_row, dict) else None
    )
    if registry_src["admitted"] and implementation_state == "HUMAN_EVIDENCE_REQUIRED":
        requires_human_review = "HUMAN_REVIEW_REQUIRED"
    else:
        requires_human_review = "HUMAN_REVIEW_REQUIREMENT_UNDETERMINED"

    machine_support_state = select_machine_support_state(
        conditions,
        requires_human_review=requires_human_review,
        requires_runtime_evidence=requires_runtime_evidence,
    )
    demo_eligible = derive_demo_eligible(conditions)
    blocking_reason = render_blocking_reason(conditions)

    source_paths = sorted(
        {f"ems:{p}" for p in PUBLISHED_EMS_SOURCE_PATHS} | {f"hayes-verify:{registry_src['path']}"}
    )

    row_supported = registry_row.get("supported") if isinstance(registry_row, dict) else None
    row_decision_source = (
        registry_row.get("decision_source") if isinstance(registry_row, dict) else None
    )
    notes = "; ".join(
        [
            f"governing_registry={registry_src['path']}",
            f"registry_content_declared_status={registry_src.get('content_declared_status')}",
            f"implementation_state={implementation_state}",
            f"supported={row_supported}",
            f"decision_source={row_decision_source}",
            "DEMO-0 executes no run",
        ]
    )

    condition_2_demonstrated = conditions["2"]["status"] == DEMONSTRATED
    applicability_classification = (
        "APPLICABILITY_RESOLVABLE" if condition_2_demonstrated else "APPLICABILITY_UNRESOLVED"
    )
    if c3["status"] == DEMONSTRATED:
        evidence_sufficiency_state = "EVIDENCE_REQUIREMENT_DEFINED"
    elif c3["status"] == NOT_DEMONSTRATED:
        evidence_sufficiency_state = "EVIDENCE_REQUIREMENT_UNDETERMINED"
    else:
        evidence_sufficiency_state = "EVIDENCE_REQUIREMENT_CONFLICTED"

    return {
        "control_id": control_id,
        "control_name": control_name,
        "ems_authority_source": ems_authority_source,
        "applicability_authority_source": applicability_authority_source,
        "measure_authority_source": measure_authority_source,
        "evidence_authority_source": evidence_authority_source,
        "collector": collector,
        "collector_version_or_identity": collector_version_or_identity,
        "evaluator": evaluator,
        "evaluator_family": evaluator_family,
        "evaluator_version_or_identity": evaluator_version_or_identity,
        "supported_technologies": supported_technologies,
        "requires_runtime_evidence": requires_runtime_evidence,
        "requires_human_review": requires_human_review,
        "machine_support_state": machine_support_state,
        "demo_eligible": demo_eligible,
        "blocking_reason": blocking_reason,
        "source_paths": source_paths,
        "notes": notes,
        "eligibility_conditions": conditions,
        "applicability_classification": applicability_classification,
        "evidence_sufficiency_state": evidence_sufficiency_state,
        "machine_result_state": "MACHINE_RESULT_NOT_PRODUCED_NO_RUN",
        "final_acceptance_state": "FINAL_ACCEPTANCE_NOT_PERFORMED_NO_RUN",
        "evidence_promotion_state": "EVIDENCE_PROMOTION_NOT_PERFORMED_NO_RUN",
    }


# ---------------------------------------------------------------------------------------------
# Matrix
# ---------------------------------------------------------------------------------------------


def classify_control_rows(sources: dict) -> list[dict]:
    """Rows in `EXPECTED_CONTROL_IDS` order, over `sources["control_ids"]`."""
    return [build_control_row(control_id, sources) for control_id in sources["control_ids"]]


def compute_validation_block(rows: list[dict]) -> dict:
    """The seven spec section 13 keys, computed from `rows` against `EXPECTED_CONTROL_IDS` and
    `EXPECTED_CONTROL_COUNT`."""
    ids = [row["control_id"] for row in rows]
    id_set = set(ids)
    counts = Counter(ids)
    duplicate_ids = sorted(value for value, count in counts.items() if count > 1)
    missing_ids = sorted(set(EXPECTED_CONTROL_IDS) - id_set)
    return {
        "EXPECTED_CONTROL_COUNT": EXPECTED_CONTROL_COUNT,
        "DISCOVERED_CONTROL_COUNT": len(ids),
        "UNIQUE_CONTROL_IDS": len(id_set),
        "EMS_CTRL_001_PRESENT": "EMS-CTRL-001" in id_set,
        "EMS_CTRL_080_PRESENT": "EMS-CTRL-080" in id_set,
        "MISSING_CONTROL_IDS": missing_ids,
        "DUPLICATE_CONTROL_IDS": duplicate_ids,
    }


def compute_derived_counts(rows: list[dict]) -> dict:
    """`{"demo_eligible_count", "machine_ready_count", "machine_support_state_counts",
    "demo_eligible_control_ids"}`, integers only."""
    eligible_rows = [row for row in rows if row["demo_eligible"]]
    state_counts = {state: 0 for state in MACHINE_SUPPORT_STATE_PRECEDENCE}
    for row in rows:
        state = row["machine_support_state"]
        state_counts[state] = state_counts.get(state, 0) + 1
    return {
        "demo_eligible_count": len(eligible_rows),
        "machine_ready_count": state_counts.get(MACHINE_READY, 0),
        "machine_support_state_counts": {
            state: state_counts[state] for state in MACHINE_SUPPORT_STATE_PRECEDENCE
        },
        "demo_eligible_control_ids": sorted(row["control_id"] for row in eligible_rows),
    }


def _ledger_entry_from(
    repository: str,
    path: str,
    classification: str,
    classification_reason: str,
    content_declared_status: str | None,
    read_mode: str,
    admitted: bool,
    refusal_reason: str | None,
) -> dict:
    return {
        "repository": repository,
        "path": path,
        "classification": classification,
        "classification_reason": classification_reason,
        "content_declared_status": content_declared_status,
        "read_mode": read_mode,
        "authority_admitted": admitted,
        "authority_refusal_reason": refusal_reason,
    }


def _build_published_source_ledger(sources: dict) -> list[dict]:
    """One entry per consulted published source: the four EMS sources, the governing registry,
    the evaluator code files, the canonical rules paths actually consulted (`by_family`, never
    `on_disk`'s `.patched` variants), and any admitted test module -- sorted by
    `(repository, path)`."""
    ledger: list[dict] = []

    for path in PUBLISHED_EMS_SOURCE_PATHS:
        src = sources["ems_sources"][path]
        ledger.append(
            _ledger_entry_from(
                "ems",
                path,
                src["classification"],
                src["classification_reason"],
                src["content_declared_status"],
                src["read_mode"],
                src["admitted"],
                src["refusal_reason"],
            )
        )

    registry_src = sources["registry"]
    ledger.append(
        _ledger_entry_from(
            "hayes-verify",
            registry_src["path"],
            registry_src["classification"],
            registry_src["classification_reason"],
            registry_src.get("content_declared_status"),
            registry_src["read_mode"],
            registry_src["admitted"],
            registry_src["refusal_reason"],
        )
    )

    evaluator_code = sources["evaluator_code"]
    code_entries = [evaluator_code["registry_module"], evaluator_code["package_init"]]
    code_entries.extend(evaluator_code["family_modules"].values())
    for entry in code_entries:
        ledger.append(
            _ledger_entry_from(
                "hayes-verify",
                entry["path"],
                entry["classification"],
                entry["classification_reason"],
                None,
                "working_tree",
                entry["admitted"],
                entry["refusal_reason"],
            )
        )

    for entry in sources["rules_files"]["by_family"].values():
        ledger.append(
            _ledger_entry_from(
                "hayes-verify",
                entry["path"],
                entry["classification"],
                entry["classification_reason"],
                None,
                "working_tree",
                entry["admitted"],
                entry["refusal_reason"],
            )
        )

    seen_test_paths: set[str] = set()
    for entries in sources["test_evidence"]["by_family"].values():
        for entry in entries:
            if entry["admitted"] and entry["path"] not in seen_test_paths:
                seen_test_paths.add(entry["path"])
                ledger.append(
                    _ledger_entry_from(
                        "hayes-verify",
                        entry["path"],
                        entry["classification"],
                        entry["classification_reason"],
                        None,
                        "working_tree",
                        entry["admitted"],
                        None,
                    )
                )

    return sorted(ledger, key=lambda entry: (entry["repository"], entry["path"]))


# ---------------------------------------------------------------------------------------------
# D16-04: the candidate shadow pass
# ---------------------------------------------------------------------------------------------

# The fixed field iteration order for a row's candidate diff: SPEC_ROW_FIELDS then
# RECORDED_ROW_ADDITIONS, excluding control_id (the pairing key, never itself diffed).
_CANDIDATE_DIFF_FIELDS: Final[tuple[str, ...]] = tuple(
    field for field in SPEC_ROW_FIELDS + RECORDED_ROW_ADDITIONS if field != "control_id"
)


def _attach_candidate_classification(
    published_row: dict, candidate_row: dict, *, candidate_registry_path: str
) -> dict:
    """D16-04: a new dict carrying every `published_row` key and value unchanged, in the same
    order, plus one final key `"candidate_classification"`. Never mutates `published_row` or
    `candidate_row`. `candidate_field_diffs` iterates `_CANDIDATE_DIFF_FIELDS` in that declared
    order, emitting an entry only where the published and candidate values differ."""
    field_diffs: list[dict] = []
    for field in _CANDIDATE_DIFF_FIELDS:
        published_value = published_row.get(field)
        candidate_value = candidate_row.get(field)
        if published_value != candidate_value:
            field_diffs.append(
                {
                    "field": field,
                    "published_value": published_value,
                    "candidate_value": candidate_value,
                }
            )

    candidate_classification = {
        "candidate_registry_path": candidate_registry_path,
        "candidate_machine_support_state": candidate_row["machine_support_state"],
        "candidate_demo_eligible": candidate_row["demo_eligible"],
        "candidate_blocking_reason": candidate_row["blocking_reason"],
        "candidate_eligibility_conditions": candidate_row["eligibility_conditions"],
        "candidate_requires_human_review": candidate_row["requires_human_review"],
        "candidate_field_diffs": field_diffs,
    }
    return {**published_row, "candidate_classification": candidate_classification}


def _load_candidate_json_source(path: str, *, hayes_repository_root: Path) -> dict:
    """A candidate-mode JSON source read directly from the working tree (RESEARCH Pitfall 7),
    classified via `_classify_path` (`path_git_state` + `classify_from_git_state`, never a second
    classifier) and admitted under `CANDIDATE_SHADOW_MODE`. Used for `CANDIDATE_DRAFT_REGISTRY_
    PATH`, which is measured for `candidate_registry_comparison` but never consulted for rows
    (D16-04) -- the governing candidate registry itself is already loaded by `load_matrix_sources`
    as `sources["registry"]` and is not re-read here."""
    classified = _classify_path(path, repository_root=hayes_repository_root)
    classification = classified["classification"]
    info = _admission_info(classification, source_path=path, mode=CANDIDATE_SHADOW_MODE)
    admitted = bool(info["admitted"])

    parsed: object | None = None
    if admitted:
        full_path = Path(hayes_repository_root) / path
        try:
            parsed = json.loads(full_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            parsed = None

    content_declared_status = None
    if isinstance(parsed, dict) and isinstance(parsed.get("status"), str):
        content_declared_status = parsed["status"]

    return {
        "path": path,
        "classification": classification,
        "classification_reason": classified["reason"],
        "admitted": admitted,
        "content_declared_status": content_declared_status,
        "parsed": parsed,
    }


def _registry_comparison_entry(
    path: str, *, classification: str, content_declared_status: str | None, parsed: object
) -> dict:
    """One `candidate_registry_comparison` entry. `supported_row_count` counts rows whose
    `supported` is exactly `True` in `parsed["controls"]` (a dict keyed by control ID, Pitfall
    1)."""
    supported_row_count = 0
    if isinstance(parsed, dict) and isinstance(parsed.get("controls"), dict):
        supported_row_count = sum(
            1
            for row in parsed["controls"].values()
            if isinstance(row, dict) and row.get("supported") is True
        )
    return {
        "path": path,
        "classification": classification,
        "content_declared_status": content_declared_status,
        "supported_row_count": supported_row_count,
    }


def _build_candidate_source_ledger(candidate_sources: dict, draft_registry: dict) -> list[dict]:
    """D16-04's candidate source ledger, sorted by path. Every classification comes from a value
    already produced by `_classify_path` (`path_git_state` + `classify_from_git_state`) inside
    `load_matrix_sources`'s `CANDIDATE_SHADOW_MODE` call or `_load_candidate_json_source` above --
    never a second classifier. Since the CR16-01 fix, `candidate_sources["test_evidence"]` entries
    already carry the `CANDIDATE_SHADOW_MODE`-aware admission `load_matrix_sources` computed them
    with (`_load_test_evidence` is mode-aware); `admitted_in_candidate_mode` is nonetheless
    recomputed here under `CANDIDATE_SHADOW_MODE` explicitly, as a self-consistency backstop
    rather than the ledger's own source of truth."""
    ledger: list[dict] = []

    registry_src = candidate_sources["registry"]
    ledger.append(
        {
            "repository": "hayes-verify",
            "path": registry_src["path"],
            "classification": registry_src["classification"],
            "classification_reason": registry_src["classification_reason"],
            "content_declared_status": registry_src.get("content_declared_status"),
            "read_mode": "working_tree",
            "admitted_in_candidate_mode": bool(registry_src["admitted"]),
        }
    )
    ledger.append(
        {
            "repository": "hayes-verify",
            "path": draft_registry["path"],
            "classification": draft_registry["classification"],
            "classification_reason": draft_registry["classification_reason"],
            "content_declared_status": draft_registry["content_declared_status"],
            "read_mode": "working_tree",
            "admitted_in_candidate_mode": bool(draft_registry["admitted"]),
        }
    )

    for entry in candidate_sources["rules_files"]["on_disk"]:
        ledger.append(
            {
                "repository": "hayes-verify",
                "path": entry["path"],
                "classification": entry["classification"],
                "classification_reason": entry["classification_reason"],
                "content_declared_status": None,
                "read_mode": "working_tree",
                "admitted_in_candidate_mode": bool(entry["admitted"]),
            }
        )

    evaluator_code = candidate_sources["evaluator_code"]
    code_entries = [evaluator_code["registry_module"], evaluator_code["package_init"]]
    code_entries.extend(evaluator_code["family_modules"].values())
    for entry in code_entries:
        ledger.append(
            {
                "repository": "hayes-verify",
                "path": entry["path"],
                "classification": entry["classification"],
                "classification_reason": entry["classification_reason"],
                "content_declared_status": None,
                "read_mode": "working_tree",
                "admitted_in_candidate_mode": bool(entry["admitted"]),
            }
        )

    seen_test_paths: set[str] = set()
    for entries in candidate_sources["test_evidence"]["by_family"].values():
        for entry in entries:
            if entry["path"] in seen_test_paths:
                continue
            seen_test_paths.add(entry["path"])
            info = _admission_info(
                entry["classification"], source_path=entry["path"], mode=CANDIDATE_SHADOW_MODE
            )
            ledger.append(
                {
                    "repository": "hayes-verify",
                    "path": entry["path"],
                    "classification": entry["classification"],
                    "classification_reason": entry["classification_reason"],
                    "content_declared_status": None,
                    "read_mode": "working_tree",
                    "admitted_in_candidate_mode": bool(info["admitted"]),
                }
            )

    return sorted(ledger, key=lambda entry: entry["path"])


# ---------------------------------------------------------------------------------------------
# Matrix (continued)
# ---------------------------------------------------------------------------------------------


def build_control_support_matrix(
    *,
    hayes_repository_root: Path,
    ems_repository_root: Path,
    authority_record_path: Path = AUTHORITY_RECORD_PATH,
) -> dict:
    """Pure composition (given `load_matrix_sources`'s two impure calls, one per mode) into the
    published matrix plus its candidate shadow (D16-04). There is no wall-clock timestamp, so the
    output is deterministic."""
    sources = load_matrix_sources(
        hayes_repository_root=hayes_repository_root,
        ems_repository_root=ems_repository_root,
        authority_record_path=authority_record_path,
        mode=PUBLISHED_AUTHORITY_MODE,
    )
    rows = classify_control_rows(sources)
    validation = compute_validation_block(rows)
    derived_counts = compute_derived_counts(rows)
    published_source_ledger = _build_published_source_ledger(sources)
    lifecycle_concept_fields = [
        {"concept": concept, "field": field} for concept, field in LIFECYCLE_CONCEPT_FIELDS
    ]

    # D16-04: the candidate shadow pass, run only after the published rows/validation/
    # derived_counts above are already fixed -- nothing computed below may be written into them.
    candidate_sources = load_matrix_sources(
        hayes_repository_root=hayes_repository_root,
        ems_repository_root=ems_repository_root,
        authority_record_path=authority_record_path,
        mode=CANDIDATE_SHADOW_MODE,
    )
    candidate_rows = classify_control_rows(candidate_sources)
    candidate_rows_by_id = {row["control_id"]: row for row in candidate_rows}
    candidate_registry_path = candidate_sources["registry"]["path"]
    rows_with_candidate = [
        _attach_candidate_classification(
            row,
            candidate_rows_by_id[row["control_id"]],
            candidate_registry_path=candidate_registry_path,
        )
        for row in rows
    ]
    draft_registry = _load_candidate_json_source(
        CANDIDATE_DRAFT_REGISTRY_PATH, hayes_repository_root=hayes_repository_root
    )
    candidate_source_ledger = _build_candidate_source_ledger(candidate_sources, draft_registry)
    candidate_derived_counts = compute_derived_counts(candidate_rows)
    candidate_rows_with_field_diffs = sum(
        1
        for row in rows_with_candidate
        if row["candidate_classification"]["candidate_field_diffs"]
    )
    candidate_registry_comparison = [
        _registry_comparison_entry(
            PUBLISHED_REGISTRY_PATH,
            classification=sources["registry"]["classification"],
            content_declared_status=sources["registry"].get("content_declared_status"),
            parsed=sources["registry"]["parsed"],
        ),
        _registry_comparison_entry(
            CANDIDATE_REGISTRY_PATH,
            classification=candidate_sources["registry"]["classification"],
            content_declared_status=candidate_sources["registry"].get("content_declared_status"),
            parsed=candidate_sources["registry"]["parsed"],
        ),
        _registry_comparison_entry(
            CANDIDATE_DRAFT_REGISTRY_PATH,
            classification=draft_registry["classification"],
            content_declared_status=draft_registry["content_declared_status"],
            parsed=draft_registry["parsed"],
        ),
    ]
    candidate_delta_summary = {
        "candidate_registry_path": candidate_registry_path,
        "candidate_demo_eligible_count": candidate_derived_counts["demo_eligible_count"],
        "candidate_machine_ready_count": candidate_derived_counts["machine_ready_count"],
        "candidate_machine_support_state_counts": (
            candidate_derived_counts["machine_support_state_counts"]
        ),
        "candidate_rows_with_field_diffs": candidate_rows_with_field_diffs,
        "candidate_registry_header_findings": candidate_sources["registry_header_findings"],
        "candidate_registry_comparison": candidate_registry_comparison,
    }

    try:
        relative_authority_record_path = (
            Path(authority_record_path)
            .resolve()
            .relative_to(Path(hayes_repository_root).resolve())
            .as_posix()
        )
    except ValueError:
        relative_authority_record_path = Path(authority_record_path).as_posix()

    return {
        "schema_version": SCHEMA_VERSION,
        "hayes_verify_commit": sources["hayes_commit"],
        "ems_commit": sources["ems_commit"],
        "authority_record_path": relative_authority_record_path,
        "published_source_ledger": published_source_ledger,
        "published_rules_files": {
            "glob": RULES_FILE_GLOB,
            "derived_by": (
                "per-path path_git_state (git ls-files --error-unmatch, status --porcelain, "
                "check-ignore)"
            ),
            "published_paths": sources["rules_files"]["published_paths"],
        },
        "registry_header_findings": sources["registry_header_findings"],
        "lifecycle_concept_fields": lifecycle_concept_fields,
        "validation": validation,
        "derived_counts": derived_counts,
        "rows": rows_with_candidate,
        "candidate_source_ledger": candidate_source_ledger,
        "candidate_delta_summary": candidate_delta_summary,
    }


# ---------------------------------------------------------------------------------------------
# Writer
# ---------------------------------------------------------------------------------------------


def _semantic_contradictions(matrix: dict) -> list[str]:
    """Runs in fixed order: (1) row control_ids exactly `EXPECTED_CONTROL_IDS` in order; (2)
    `validation` recomputes; (3) `derived_counts` recomputes; (4) per row, `demo_eligible`,
    `machine_support_state` and `blocking_reason` recompute from the row's own fields; (5)
    `candidate_delta_summary`'s three counts recompute from the rows' `candidate_classification`
    blocks (D16-04); (6) per row, `candidate_demo_eligible` recomputes from `candidate_
    eligibility_conditions`."""
    problems: list[str] = []
    rows = matrix.get("rows")
    if not isinstance(rows, list):
        return ["rows is not a list"]

    ids = [row.get("control_id") for row in rows]
    if ids != list(EXPECTED_CONTROL_IDS):
        problems.append(
            "row control_ids are not exactly EXPECTED_CONTROL_IDS in order "
            f"(observed {ids})"
        )
        return problems

    recomputed_validation = compute_validation_block(rows)
    if matrix.get("validation") != recomputed_validation:
        problems.append("validation disagrees with a recomputation from the rows")

    recomputed_counts = compute_derived_counts(rows)
    if matrix.get("derived_counts") != recomputed_counts:
        problems.append("derived_counts disagrees with a recomputation from the rows")

    for row in rows:
        control_id = row.get("control_id")
        conditions = row.get("eligibility_conditions")
        if not isinstance(conditions, dict):
            problems.append(f"{control_id}: eligibility_conditions is missing or malformed")
            continue

        recomputed_eligible = derive_demo_eligible(conditions)
        if row.get("demo_eligible") != recomputed_eligible:
            problems.append(f"{control_id}: demo_eligible disagrees with a re-derivation")

        recomputed_state = select_machine_support_state(
            conditions,
            requires_human_review=row.get("requires_human_review"),
            requires_runtime_evidence=row.get("requires_runtime_evidence"),
        )
        if row.get("machine_support_state") != recomputed_state:
            problems.append(f"{control_id}: machine_support_state disagrees with a re-derivation")

        recomputed_blocking = render_blocking_reason(conditions)
        if row.get("blocking_reason") != recomputed_blocking:
            problems.append(f"{control_id}: blocking_reason disagrees with a re-derivation")

    candidate_summary = matrix.get("candidate_delta_summary")
    if not isinstance(candidate_summary, dict):
        problems.append("candidate_delta_summary is missing or is not an object")
    else:
        candidate_view = [
            {
                "control_id": row.get("control_id"),
                "demo_eligible": row.get("candidate_classification", {}).get(
                    "candidate_demo_eligible"
                ),
                "machine_support_state": row.get("candidate_classification", {}).get(
                    "candidate_machine_support_state"
                ),
            }
            for row in rows
        ]
        recomputed_candidate = compute_derived_counts(candidate_view)
        count_field_pairs = (
            ("demo_eligible_count", "candidate_demo_eligible_count"),
            ("machine_ready_count", "candidate_machine_ready_count"),
            ("machine_support_state_counts", "candidate_machine_support_state_counts"),
        )
        for recomputed_key, summary_key in count_field_pairs:
            if candidate_summary.get(summary_key) != recomputed_candidate.get(recomputed_key):
                problems.append(
                    f"candidate_delta_summary.{summary_key} disagrees with a "
                    f"recomputation from the rows"
                )

    for row in rows:
        control_id = row.get("control_id")
        candidate_block = row.get("candidate_classification")
        if not isinstance(candidate_block, dict):
            problems.append(f"{control_id}: candidate_classification is missing or malformed")
            continue
        candidate_conditions = candidate_block.get("candidate_eligibility_conditions")
        if not isinstance(candidate_conditions, dict):
            problems.append(f"{control_id}: candidate_eligibility_conditions is malformed")
            continue
        recomputed_candidate_eligible = derive_demo_eligible(candidate_conditions)
        if candidate_block.get("candidate_demo_eligible") != recomputed_candidate_eligible:
            problems.append(
                f"{control_id}: candidate_demo_eligible disagrees with a re-derivation"
            )

    return problems


def write_control_support_matrix(matrix: dict, *, output_path: Path) -> None:
    """Schema validation, then `_semantic_contradictions`, then an atomic `.tmp` write plus
    `os.replace` with unlink-on-failure -- the same three-guard shape
    `demo0_authority_record.write_authority_record` uses."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(matrix), key=lambda error: list(error.path))
    if errors:
        first = errors[0]
        raise ControlSupportMatrixInvalidError(f"{first.json_path}: {first.message}")

    contradictions = _semantic_contradictions(matrix)
    if contradictions:
        raise ControlSupportMatrixInvalidError(contradictions[0])

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="\n") as fh:
            json.dump(matrix, fh, indent=2, sort_keys=False, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise


def main(argv: list[str] | None = None) -> int:
    """Builds against `_REPOSITORY_ROOT` and its sibling `../ems`. `--output` defaults to
    `DEFAULT_OUTPUT_PATH`. Reproduction command (never a bare `python`, T-1-28):
    `./.venv/Scripts/python.exe -m hayes_verify.demo0_control_support_matrix`."""
    parser = argparse.ArgumentParser(
        description="Build and write generated/demo/demo_0_control_support_matrix.json."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output path (default: generated/demo/demo_0_control_support_matrix.json).",
    )
    args = parser.parse_args(argv)
    output_path = Path(args.output) if args.output is not None else DEFAULT_OUTPUT_PATH

    hayes_root = _REPOSITORY_ROOT
    ems_root = _REPOSITORY_ROOT.parent / "ems"

    try:
        matrix = build_control_support_matrix(
            hayes_repository_root=hayes_root,
            ems_repository_root=ems_root,
            authority_record_path=AUTHORITY_RECORD_PATH,
        )
    except ControlSupportMatrixRefusedError as exc:
        print(f"ControlSupportMatrixRefusedError: {exc}", file=sys.stderr)
        return EXIT_MATRIX_REFUSED

    try:
        write_control_support_matrix(matrix, output_path=output_path)
    except ControlSupportMatrixInvalidError as exc:
        print(f"ControlSupportMatrixInvalidError: {exc}", file=sys.stderr)
        return EXIT_MATRIX_INVALID
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
