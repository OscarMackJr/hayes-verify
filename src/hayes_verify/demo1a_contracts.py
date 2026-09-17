"""Loader and validator over this repository's own `schemas/demo1a_*` contract schemas.

Never the frozen Wave 2D `contracts/` bundle (D3-16, `aa4_evidence_contract.py`'s own module
docstring): this module reads and validates only the DEMO-1A contract schemas that live under
this repository's own top-level `schemas/` directory -- the shared `$defs` schema
(`demo1a_contract_defs.schema.json`) and each contract schema that `$ref`s it.

**The `$ref` vacuity trap.** `Draft202012Validator(schema).validate(record)` with no `registry=`
argument *raises* `_WrappedReferencingError: Unresolvable` for any record that reaches a `$ref`'d
key at all -- including a well-formed one -- while a record *missing* that key validates cleanly
under the same broken construction (`aa4_evidence_contract.py:28-34`). Every public validator
function in this module passes `registry=` explicitly, following that module's own precedent, so
no negative test here can silently pass against a validator that is structurally broken for every
well-formed document.

**Canonical JSON.** `canonical_json_bytes` delegates to `aa4_run_record_sink.serialize_record` --
one canonical-JSON definition in this repository, not two (D21-05). This module never restates
that function's `json.dumps` call. This is drafted against the D21-05a recommendation
(`sort_keys=True`, `indent=2`, one trailing LF), a choice ruled only at the Phase 21 checkpoint.

This module never writes to disk, never opens a network socket, never spawns a subprocess, and
never invokes git.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_target_contract_schema.py
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from hayes_verify.aa4_run_record_sink import serialize_record

SCHEMA_DIR: Final[Path] = Path(__file__).resolve().parents[2] / "schemas"

CONTRACT_DEFS_SCHEMA_NAME: Final[str] = "demo1a_contract_defs.schema.json"
TARGET_CONTRACT_SCHEMA_NAME: Final[str] = "demo1a_target_contract.schema.json"
SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME: Final[str] = "demo1a_supported_control_profile.schema.json"
ASSESSMENT_PACKAGE_SCHEMA_NAME: Final[str] = "demo1a_assessment_package.schema.json"

# The shared `$defs` file's own name is never appended here; it is read directly, but it is never
# validated against as a document schema itself.
CONTRACT_SCHEMA_NAMES: Final[tuple[str, ...]] = (
    CONTRACT_DEFS_SCHEMA_NAME,
    TARGET_CONTRACT_SCHEMA_NAME,
    SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME,
    ASSESSMENT_PACKAGE_SCHEMA_NAME,
)


class ContractSchemaPathError(RuntimeError):
    """Raised -- never swallowed -- when a schema name resolves outside `SCHEMA_DIR`, or does not
    start `demo1a_`.

    Raising here is deliberate, mirroring `SchemaPathOutsideContractsBundleError`
    (`aa4_evidence_contract.py:82-89`): a schema name escaping this module's own capability
    boundary is a programming error at that boundary, not a governance condition.
    """


def _read_schema_bytes(name: str) -> bytes:
    """Return the raw bytes of `SCHEMA_DIR / name`.

    Refuses (raises `ContractSchemaPathError`) a name that does not start `demo1a_`, or a path
    that resolves outside the resolved `SCHEMA_DIR`, before opening anything. The structural twin
    of `aa4_evidence_contract._read_schema_bytes`, applied at this module's own boundary.
    """
    if not name.startswith("demo1a_"):
        raise ContractSchemaPathError(f"schema name does not start 'demo1a_': {name!r}")
    resolved_dir = SCHEMA_DIR.resolve()
    candidate = (SCHEMA_DIR / name).resolve()
    if candidate != resolved_dir and resolved_dir not in candidate.parents:
        raise ContractSchemaPathError(
            f"schema name resolved outside the schema directory: {name!r} -> {candidate}"
        )
    return candidate.read_bytes()


def load_schema(name: str) -> dict:
    """Decode and parse the named schema, fresh from disk on every call."""
    return json.loads(_read_schema_bytes(name).decode("utf-8-sig"))


def load_contract_schemas() -> dict[str, dict]:
    """Every name in `CONTRACT_SCHEMA_NAMES`, mapped to its loaded schema, read from disk on
    every call -- never cached, following the frozen-schema loader's own convention."""
    return {name: load_schema(name) for name in CONTRACT_SCHEMA_NAMES}


def build_registry(schemas: Mapping[str, dict] | None = None) -> Registry:
    """A `referencing.Registry` binding every schema in `schemas` under its own `$id` string.

    `schemas` defaults to `load_contract_schemas()`. Passing an explicit mapping is the seam every
    load-bearing negative-control leg uses to validate against a deliberately weakened in-memory
    copy of a schema, without touching the committed file on disk. Raises `ValueError` for any
    schema carrying no `$id`.
    """
    if schemas is None:
        schemas = load_contract_schemas()
    resources = []
    for schema in schemas.values():
        schema_id = schema.get("$id")
        if not schema_id:
            raise ValueError(f"schema has no $id: {schema!r}")
        resources.append((schema_id, Resource.from_contents(schema)))
    return Registry().with_resources(resources)


def schema_errors(
    schema_name: str,
    document: dict,
    *,
    schemas: Mapping[str, dict] | None = None,
) -> list[str]:
    """Validation messages for `document` against `schemas[schema_name]`.

    `schemas` resolves to `load_contract_schemas()` when omitted. Each message is
    `f"{error.json_path}: {error.message}"`, sorted -- the same shape
    `aa4_evidence_contract.py` established, extended with the JSON Pointer prefix so a caller can
    tell which field failed without parsing the message text.
    """
    resolved_schemas = load_contract_schemas() if schemas is None else schemas
    registry = build_registry(resolved_schemas)
    validator = Draft202012Validator(resolved_schemas[schema_name], registry=registry)
    return sorted(
        f"{error.json_path}: {error.message}" for error in validator.iter_errors(document)
    )


def target_contract_errors(
    document: dict, *, schemas: Mapping[str, dict] | None = None
) -> list[str]:
    """Validation messages for `document` against the target-contract schema (CONTRACT-01)."""
    return schema_errors(TARGET_CONTRACT_SCHEMA_NAME, document, schemas=schemas)


def definition_errors(
    schema_name: str,
    definition: str,
    document: object,
    *,
    schemas: Mapping[str, dict] | None = None,
) -> list[str]:
    """Validation messages for `document` against one named `$defs` entry of `schemas[schema_name]`
    (21-02, D21-07).

    Builds `{"$ref": f"{schemas[schema_name]['$id']}#/$defs/{definition}"}` and validates against
    that one-key wrapper schema through the same `registry=` seam `schema_errors` uses -- the
    `profile_consumption_gate` module's approval-block check validates only the `approval`
    sub-shape this way, without re-validating the whole profile.
    """
    resolved_schemas = load_contract_schemas() if schemas is None else schemas
    registry = build_registry(resolved_schemas)
    wrapper = {"$ref": f"{resolved_schemas[schema_name]['$id']}#/$defs/{definition}"}
    validator = Draft202012Validator(wrapper, registry=registry)
    return sorted(
        f"{error.json_path}: {error.message}" for error in validator.iter_errors(document)
    )


def supported_control_profile_errors(
    document: dict, *, schemas: Mapping[str, dict] | None = None
) -> list[str]:
    """Validation messages for `document` against the supported-control profile schema
    (CONTRACT-02)."""
    return schema_errors(SUPPORTED_CONTROL_PROFILE_SCHEMA_NAME, document, schemas=schemas)


# The closed set of semantic (post-schema) problem codes `profile_semantic_problems` can report,
# pinned so a test can assert the declared set never silently grows or shrinks (21-02 Task 2).
PROFILE_SEMANTIC_PROBLEM_CODES: Final[tuple[str, ...]] = (
    "PROFILE_CONTROL_ID_DUPLICATED",
    "PROFILE_CONTROLS_NOT_SORTED",
    "PROFILE_EVIDENCE_SOURCE_CLASS_UNDECLARED",
)


def profile_semantic_problems(profile: dict) -> list[str]:
    """Semantic problems in a schema-valid supported-control profile (CONTRACT-02).

    Called only on a document that has already passed `supported_control_profile_errors` with
    `[]` -- this function assumes `profile["controls"]` is a list of dicts each carrying
    `control_id` and `evidence_source_classes`, and `profile["evidence_source_classes"]` is a
    list of strings. Returns sorted `"<CODE>: <detail>"` strings, one per problem found: a
    repeated `control_id` (`PROFILE_CONTROL_ID_DUPLICATED`); `controls` not in ascending
    `control_id` order (`PROFILE_CONTROLS_NOT_SORTED`); a control naming an evidence-source class
    the root `evidence_source_classes` array does not declare
    (`PROFILE_EVIDENCE_SOURCE_CLASS_UNDECLARED`).
    """
    problems: list[str] = []
    controls = profile.get("controls", [])
    control_ids = [control.get("control_id") for control in controls]

    seen: set[object] = set()
    duplicated: set[object] = set()
    for control_id in control_ids:
        if control_id in seen:
            duplicated.add(control_id)
        seen.add(control_id)
    for control_id in sorted(duplicated):
        problems.append(f"PROFILE_CONTROL_ID_DUPLICATED: {control_id}")

    if control_ids != sorted(control_ids):
        problems.append(f"PROFILE_CONTROLS_NOT_SORTED: {control_ids}")

    declared_classes = set(profile.get("evidence_source_classes", []))
    for control in controls:
        control_id = control.get("control_id")
        for evidence_class in control.get("evidence_source_classes", []):
            if evidence_class not in declared_classes:
                problems.append(
                    f"PROFILE_EVIDENCE_SOURCE_CLASS_UNDECLARED: {control_id} names "
                    f"{evidence_class!r}, not declared in the profile's evidence_source_classes"
                )

    return sorted(problems)


def supported_control_profile_problems(document: dict) -> list[str]:
    """Schema errors if any, else semantic problems (CONTRACT-02).

    Never both: a schema-invalid document's semantic problems are not computed, because
    `profile_semantic_problems` assumes a schema-valid shape.
    """
    schema_problems = supported_control_profile_errors(document)
    if schema_problems:
        return schema_problems
    return profile_semantic_problems(document)


def assessment_package_errors(
    document: dict, *, schemas: Mapping[str, dict] | None = None
) -> list[str]:
    """Validation messages for `document` against the assessment-package schema (CONTRACT-03)."""
    return schema_errors(ASSESSMENT_PACKAGE_SCHEMA_NAME, document, schemas=schemas)


# The closed set of semantic (post-schema) problem codes `package_semantic_problems` can report,
# declaration-ordered so a test can assert the declared set never silently grows, shrinks or
# reorders (21-03 Task 2). 21-04 adds no code here -- its own two RESULT-05 count-coupling
# controls are layered over PER_STATE_COUNTS_DISAGREE_WITH_RESULTS and
# PER_STATE_COUNT_NOT_AN_INTEGER, which already exist below.
PACKAGE_SEMANTIC_PROBLEM_CODES: Final[tuple[str, ...]] = (
    "EMBEDDED_TARGET_CONTRACT_DIGEST_MISMATCH",
    "EMBEDDED_PROFILE_DIGEST_MISMATCH",
    "EMBEDDED_PROFILE_SEMANTIC_PROBLEM",
    "TARGET_ID_DISAGREES_WITH_EMBEDDED_CONTRACT",
    "EMS_COMMIT_DISAGREES_WITH_EMBEDDED_PROFILE",
    "EVIDENCE_RECORD_ID_DUPLICATED",
    "EVIDENCE_SOURCE_CLASS_UNDECLARED",
    "EVIDENCE_CITATION_UNRESOLVED",
    "CONTROL_RESULTS_NOT_SORTED_OR_UNIQUE",
    "CONTROL_RESULT_NOT_IN_PROFILE",
    "CONTROL_VERSION_DISAGREES_WITH_PROFILE",
    "CONDITION_NAMES_UNKNOWN_CONTROL",
    "UNRESOLVED_RESULT_WITHOUT_CONDITION",
    "HUMAN_REVIEW_RESULT_WITHOUT_CONDITION",
    "PER_STATE_COUNTS_DISAGREE_WITH_RESULTS",
    "PER_STATE_COUNT_NOT_AN_INTEGER",
)

# The six D21-01 outcome tokens, declaration-ordered -- the same order the shared
# `control_outcome` enum declares them in (21-04). Public (21-03 kept this as a private
# `_SIX_OUTCOMES`; 21-04 promotes it to the one public source of truth every RESULT-01/03 test and
# this module's own tally-construction both read, rather than keeping two tuples in sync by hand).
CONTROL_OUTCOMES: Final[tuple[str, ...]] = (
    "PASS",
    "FAIL",
    "UNSUPPORTED",
    "HUMAN_REVIEW_REQUIRED",
    "AUTHORITY_GAP",
    "NOT_APPLICABLE",
)

# D21-04: "resolved" means PASS, FAIL or NOT_APPLICABLE -- the shared `run_status` definition's
# own description states this sentence verbatim. UNRESOLVED_OUTCOMES is the complement within
# CONTROL_OUTCOMES (three tokens) -- distinct from the narrower, pre-existing `_UNRESOLVED_OUTCOMES`
# below (two tokens: only the outcomes RESULT-04 requires an `unresolved_conditions` entry for).
RESOLVED_OUTCOMES: Final[frozenset[str]] = frozenset({"PASS", "FAIL", "NOT_APPLICABLE"})
UNRESOLVED_OUTCOMES: Final[frozenset[str]] = frozenset(
    {"UNSUPPORTED", "HUMAN_REVIEW_REQUIRED", "AUTHORITY_GAP"}
)

# D21-04: the run-level terminal status, its own closed enum, declaration-ordered to match the
# shared `run_status` definition's own `enum`.
RUN_STATUSES: Final[tuple[str, ...]] = (
    "NO_CONTROL_RESOLVED",
    "ALL_SCOPED_CONTROLS_RESOLVED",
    "SOME_SCOPED_CONTROLS_UNRESOLVED",
)

# RESULT-03: no run_status token may read as success-shaped. The thirteen-word substring ban
# measured against the pre-registered facts in 21-04-PLAN.md's <objective> -- the three run-status
# tokens match nothing, while RUN_COMPLETE, ALL_CONTROLS_PASSED and SUCCESS each match.
SUCCESS_SHAPED_WORDS: Final[frozenset[str]] = frozenset(
    {
        "PASS",
        "SUCCESS",
        "SUCCEED",
        "OK",
        "COMPLETE",
        "DONE",
        "GREEN",
        "COMPLIANT",
        "CERTIFIED",
        "APPROVED",
        "READY",
        "CLEAN",
        "VALID",
    }
)


def is_success_shaped(token: str) -> bool:
    """True if any `SUCCESS_SHAPED_WORDS` member is a substring of `token.upper()`."""
    upper = token.upper()
    return any(word in upper for word in SUCCESS_SHAPED_WORDS)


# D21-03: the outcomes RESULT-04 requires an `unresolved_conditions` entry for -- narrower than
# the public `UNRESOLVED_OUTCOMES` above (that one also includes HUMAN_REVIEW_REQUIRED, which is
# tracked through `human_review_conditions` instead).
_UNRESOLVED_OUTCOMES: Final[frozenset[str]] = frozenset({"UNSUPPORTED", "AUTHORITY_GAP"})


def package_semantic_problems(package: dict) -> list[str]:
    """Semantic problems in a schema-valid assessment package (CONTRACT-03, D21-05).

    Called only on a document that has already passed `assessment_package_errors` with `[]` --
    this function assumes the twelve-section shape schema-valid documents already carry. Returns
    sorted `"<CODE>: <detail>"` strings, one per problem found. Both embedded-copy digests are
    recomputed with `document_sha256` -- called as a bare module-level name so a test that
    monkeypatches this module's own `document_sha256` attribute observes the recomputation
    change, proving the check is load-bearing rather than trusting the package's own declared
    digest.
    """
    problems: list[str] = []

    target_binding = package.get("target_binding", {})
    embedded_contract = target_binding.get("target_contract", {})
    recomputed_contract_digest = document_sha256(embedded_contract)
    declared_contract_digest = target_binding.get("target_contract_sha256")
    if recomputed_contract_digest != declared_contract_digest:
        problems.append(
            "EMBEDDED_TARGET_CONTRACT_DIGEST_MISMATCH: declared "
            f"{declared_contract_digest!r}, recomputed {recomputed_contract_digest!r}"
        )

    authority_binding = package.get("authority_binding", {})
    embedded_profile = authority_binding.get("supported_control_profile", {})
    recomputed_profile_digest = document_sha256(embedded_profile)
    declared_profile_digest = authority_binding.get("supported_control_profile_sha256")
    if recomputed_profile_digest != declared_profile_digest:
        problems.append(
            "EMBEDDED_PROFILE_DIGEST_MISMATCH: declared "
            f"{declared_profile_digest!r}, recomputed {recomputed_profile_digest!r}"
        )

    for profile_problem in profile_semantic_problems(embedded_profile):
        problems.append(f"EMBEDDED_PROFILE_SEMANTIC_PROBLEM: {profile_problem}")

    target_id = target_binding.get("target_id")
    embedded_target_id = embedded_contract.get("target_id")
    if target_id != embedded_target_id:
        problems.append(
            "TARGET_ID_DISAGREES_WITH_EMBEDDED_CONTRACT: target_binding.target_id="
            f"{target_id!r}, embedded target_contract.target_id={embedded_target_id!r}"
        )

    ems_commit = authority_binding.get("ems_commit")
    embedded_ems_commit = embedded_profile.get("ems_pin", {}).get("ems_commit")
    if ems_commit != embedded_ems_commit:
        problems.append(
            "EMS_COMMIT_DISAGREES_WITH_EMBEDDED_PROFILE: authority_binding.ems_commit="
            f"{ems_commit!r}, embedded profile ems_pin.ems_commit={embedded_ems_commit!r}"
        )

    evidence_records = package.get("evidence_records", [])
    evidence_ids = [record.get("evidence_record_id") for record in evidence_records]
    seen_evidence_ids: set[object] = set()
    duplicated_evidence_ids: set[object] = set()
    for evidence_id in evidence_ids:
        if evidence_id in seen_evidence_ids:
            duplicated_evidence_ids.add(evidence_id)
        seen_evidence_ids.add(evidence_id)
    for evidence_id in sorted(duplicated_evidence_ids, key=repr):
        problems.append(f"EVIDENCE_RECORD_ID_DUPLICATED: {evidence_id}")

    declared_evidence_classes = set(embedded_profile.get("evidence_source_classes", []))
    for record in evidence_records:
        evidence_class = record.get("evidence_source_class")
        if evidence_class not in declared_evidence_classes:
            problems.append(
                f"EVIDENCE_SOURCE_CLASS_UNDECLARED: {record.get('evidence_record_id')!r} names "
                f"{evidence_class!r}, not declared in the embedded profile's "
                "evidence_source_classes"
            )

    known_evidence_ids = set(evidence_ids)
    control_results = package.get("control_results", [])
    for result in control_results:
        control_id = result.get("control_id")
        for citation in result.get("evidence_citations", []):
            if citation not in known_evidence_ids:
                problems.append(
                    f"EVIDENCE_CITATION_UNRESOLVED: control {control_id!r} cites {citation!r}, "
                    "not carried in evidence_records"
                )

    result_control_ids = [result.get("control_id") for result in control_results]
    if result_control_ids != sorted(result_control_ids, key=repr) or len(
        set(result_control_ids)
    ) != len(result_control_ids):
        problems.append(f"CONTROL_RESULTS_NOT_SORTED_OR_UNIQUE: {result_control_ids}")

    profile_controls_by_id = {
        control.get("control_id"): control for control in embedded_profile.get("controls", [])
    }
    for result in control_results:
        control_id = result.get("control_id")
        profile_control = profile_controls_by_id.get(control_id)
        if profile_control is None:
            problems.append(f"CONTROL_RESULT_NOT_IN_PROFILE: {control_id!r}")
            continue
        result_version = result.get("control_version")
        profile_version = profile_control.get("control_version")
        if result_version != profile_version:
            problems.append(
                f"CONTROL_VERSION_DISAGREES_WITH_PROFILE: {control_id!r} result version "
                f"{result_version!r}, profile version {profile_version!r}"
            )

    known_control_ids = set(result_control_ids)
    for condition_kind, conditions in (
        ("unresolved_conditions", package.get("unresolved_conditions", [])),
        ("human_review_conditions", package.get("human_review_conditions", [])),
    ):
        for condition in conditions:
            condition_control_id = condition.get("control_id")
            if condition_control_id not in known_control_ids:
                problems.append(
                    f"CONDITION_NAMES_UNKNOWN_CONTROL: {condition_kind} names "
                    f"{condition_control_id!r}, not a control_results control_id"
                )

    unresolved_control_ids = {
        condition.get("control_id") for condition in package.get("unresolved_conditions", [])
    }
    human_review_control_ids = {
        condition.get("control_id") for condition in package.get("human_review_conditions", [])
    }
    for result in control_results:
        control_id = result.get("control_id")
        outcome = result.get("outcome")
        if outcome in _UNRESOLVED_OUTCOMES and control_id not in unresolved_control_ids:
            problems.append(
                f"UNRESOLVED_RESULT_WITHOUT_CONDITION: {control_id!r} is {outcome}, but no "
                "unresolved_conditions entry names it"
            )
        if outcome == "HUMAN_REVIEW_REQUIRED" and control_id not in human_review_control_ids:
            problems.append(
                f"HUMAN_REVIEW_RESULT_WITHOUT_CONDITION: {control_id!r} is "
                "HUMAN_REVIEW_REQUIRED, but no human_review_conditions entry names it"
            )

    per_state_counts = package.get("per_state_counts", {})
    tally: dict[str, int] = {outcome: 0 for outcome in CONTROL_OUTCOMES}
    for result in control_results:
        outcome = result.get("outcome")
        if outcome in tally:
            tally[outcome] += 1

    disagreeing_outcomes: list[str] = []
    for outcome in CONTROL_OUTCOMES:
        if outcome not in per_state_counts:
            continue
        declared_count = per_state_counts[outcome]
        # A `float` such as `1.0` passes JSON Schema `type: integer` (measured 2026-09-17), and
        # `bool` is a Python `int` subclass -- `type(x) is int` alone, not `isinstance`, is what
        # excludes both.
        if type(declared_count) is not int:
            problems.append(
                f"PER_STATE_COUNT_NOT_AN_INTEGER: {outcome!r} is {declared_count!r} "
                f"({type(declared_count).__name__})"
            )
            continue
        if declared_count != tally[outcome]:
            disagreeing_outcomes.append(outcome)
    if disagreeing_outcomes:
        problems.append(f"PER_STATE_COUNTS_DISAGREE_WITH_RESULTS: {disagreeing_outcomes}")

    return sorted(problems)


def assessment_package_problems(document: dict) -> list[str]:
    """Schema errors if any, else semantic problems (CONTRACT-03).

    Never both: a schema-invalid document's semantic problems are not computed, because
    `package_semantic_problems` assumes a schema-valid twelve-section shape.
    """
    schema_problems = assessment_package_errors(document)
    if schema_problems:
        return schema_problems
    return package_semantic_problems(document)


def canonical_json_bytes(document: dict) -> bytes:
    """The canonical-JSON bytes of `document`.

    Delegates to `aa4_run_record_sink.serialize_record` (D21-05) -- this module never restates
    its `json.dumps` call, so the contracts and the sealed run records share one canonicalisation.
    """
    return serialize_record(document).encode("utf-8")


def document_sha256(document: dict) -> str:
    """The sha256 hex digest of `canonical_json_bytes(document)`.

    Insertion-order independent, because it is derived from the sorted-key serialization, never
    from `document`'s own dict iteration order (D21-06 edge: ordering).
    """
    return hashlib.sha256(canonical_json_bytes(document)).hexdigest()
