"""Build `generated/demo/demo_0_summary.json`, the section 13 summary plus the section 17
completion block and the section 18 gate record (Phase 19 plans 19-01/19-03, OUT-03, OUT-04,
AUTH-01).

This module reads the seven artifacts Phases 15-18 already produced, re-measures both repository
identities through `demo0_git_reader`, re-runs Phase 17's two existing checks for
`SOURCE_CONTROL_SEMANTICS_CHANGED`, and derives every list, count and the terminal status from
that data. It never re-derives a closed phase's own output (D19-17), never writes to `../ems`,
never rules on `HUMAN_DEMO_0_RECONCILIATION_REVIEW`, and never fabricates a value to avoid
`BLOCKED` (spec section 17). A missing, unparseable or non-object required input is a refusal that
writes nothing (D19-07) -- the predicate never sees a partial input set. `control_id_integrity`
refuses a repeated, unknown or missing control ID before any derivation over the matrix rows runs
(D19-28).

D19-12's no-ruling guard is two independent surfaces, both enforced before `write_summary` ever
writes a byte: (1) `SCHEMA_PATH`'s schema has no field a ruling could occupy inside
`next_gate_record` -- every string-typed property there carries `const`, `enum` or `pattern`
(`tests/test_demo0_summary_schema.py`); (2) `ruling_vocabulary_hits` walks every string in the
built record for the declared `RULING_VOCABULARY`, proven non-vacuous by injecting a violation
before it is trusted on clean data (`.planning/phases/19-outputs-tooling-guarantees-the-terminal-
gate/19-RED-OBSERVATIONS.md`; `tests/test_demo0_terminal_gate_no_ruling.py`). `write_summary`
also refuses a record whose `DEMO_0_STATUS`/`BLOCKING_REASON` disagrees with
`derive_terminal_status` re-applied to its own counters, or whose partition/human-review lists
fail `partition_integrity` (`_semantic_contradictions`).

D19-19's per-key provenance declaration (`KEY_PROVENANCE_SOURCES`) names, for every emitted key
except `PROVENANCE_EXEMPT_KEYS`, the artifact pointer, named derivation, Git read, spec section or
predicate it came from. `provenance_mismatches` re-reads every citation against current bytes and
live repository state and reports any key whose resolved value has drifted from what the summary
emits -- so a measured `0`, `[]` or `false` is distinguished from an unpopulated field by where it
resolves to, never by comparison with a template default.

Reproduction command (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m hayes_verify.demo0_summary
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import re
import sys
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator

from hayes_verify import stream_git_object_provider
from hayes_verify.demo0_control_support_matrix import (
    CONDITION_KEYS,
    DEMONSTRATED,
    HUMAN_REVIEW_REQUIRED,
    MACHINE_READY,
    MACHINE_SUPPORT_STATES,
)
from hayes_verify.demo0_execution_path_reconciliation import (
    BASELINE_COMMIT,
    BYTE_IDENTICAL,
    EVALUATE_CLOSURE_PATHS,
    EVALUATOR_CODE_MANIFEST_PATH,
    MANIFEST_FILE_KEYS,
    MANIFEST_KEYS,
    SPEC_PATH,
    check_evaluator_code_manifest,
    compare_tracked_closure_to_baseline,
    derive_generic_cli_demo_ready,
)
from hayes_verify.demo0_git_reader import (
    RECORDED_EMS_PIN,
    resolve_branch,
    resolve_head_commit,
    resolve_repository_identity,
)
from hayes_verify.demo0_population_gate import EXPECTED_CONTROL_COUNT, EXPECTED_CONTROL_IDS
from hayes_verify.demo0_runtime_gap_matrix import GAP_STATUSES
from hayes_verify.stream_git_object_provider import anchor_status, repository_root_confirmed

SCHEMA_VERSION: Final[str] = "1.0.0"

_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
DEFAULT_INPUTS_DIR: Final[Path] = _REPOSITORY_ROOT / "generated" / "demo"
DEFAULT_OUTPUT_PATH: Final[Path] = DEFAULT_INPUTS_DIR / "demo_0_summary.json"
DEFAULT_EMS_REPOSITORY_ROOT: Final[Path] = _REPOSITORY_ROOT.parent / "ems"
SCHEMA_PATH: Final[Path] = _REPOSITORY_ROOT / "schemas" / "demo0_summary.schema.json"

EXIT_SUMMARY_INVALID: Final[int] = 3
EXIT_SUMMARY_REFUSED: Final[int] = 6


class Demo0SummaryRefusedError(ValueError):
    """Raised when a required input, the spec text, or a repository identity cannot be read as
    expected -- never rounds an unusable input up to a usable one."""


class Demo0SummaryInvalidError(ValueError):
    """Raised when a built record fails schema validation or its own semantic self-checks."""


# ---------------------------------------------------------------------------------------------
# A.-1 The single sorting helper (D19-22, D19-23, plan 19-07). Every builder-emitted list in this
# module routes through this one function -- so a list's order can never depend on interpreter
# hash randomization or set/dict iteration, and a repeated key is caught rather than silently
# collapsed. `terminal_precedence` is the one builder value deliberately NOT routed through it: it
# is a single object, never a list.
# ---------------------------------------------------------------------------------------------


def _sorted_unique(items, *, key: Callable[[object], object] | None = None) -> list:
    """Returns `items` sorted -- by `key` when given, else by natural order -- raising
    `Demo0SummaryInvalidError` on a duplicate key (or a duplicate item, when `key` is `None`).
    Never mutates `items`; always returns a fresh list."""
    materialized = list(items)
    keys = [key(item) for item in materialized] if key is not None else materialized

    counts: dict = {}
    for candidate in keys:
        counts[candidate] = counts.get(candidate, 0) + 1
    duplicates = sorted(str(candidate) for candidate, count in counts.items() if count > 1)
    if duplicates:
        raise Demo0SummaryInvalidError(f"_sorted_unique: duplicate key(s): {duplicates}")

    return sorted(materialized, key=key) if key is not None else sorted(materialized)


# ---------------------------------------------------------------------------------------------
# A. Required inputs and their load order (D19-07's refusal order).
# ---------------------------------------------------------------------------------------------

REQUIRED_INPUTS: Final[tuple[tuple[str, str], ...]] = (
    ("authority_record", "demo_0_authority_record.json"),
    ("control_support_matrix", "demo_0_control_support_matrix.json"),
    ("execution_path_reconciliation", "demo_0_execution_path_reconciliation.json"),
    ("external_target_criteria", "demo_0_external_target_criteria.json"),
    ("evaluator_code_manifest", "demo_0_evaluator_code_manifest.json"),
    ("component_reuse_matrix", "demo_0_component_reuse_matrix.json"),
    ("runtime_gap_matrix", "demo_0_runtime_gap_matrix.json"),
)

INPUT_MISSING: Final[str] = "INPUT_MISSING"
INPUT_UNPARSEABLE: Final[str] = "INPUT_UNPARSEABLE"
EMS_REPOSITORY_UNRESOLVED: Final[str] = "EMS_REPOSITORY_UNRESOLVED"
HAYES_REPOSITORY_UNRESOLVED: Final[str] = "HAYES_REPOSITORY_UNRESOLVED"
SPEC_SOURCE_UNPARSEABLE: Final[str] = "SPEC_SOURCE_UNPARSEABLE"

# Plan 19-06 (TEST-02, T-19-38, T-19-39): every required input's remaining defect classes, beyond
# the missing/unparseable pair already checked above. `INPUT_DEFECT_ORDER` is the per-input order
# `load_summary_inputs` applies them in -- also the tie-break when one input carries two defects.
INPUT_ROOT_NOT_OBJECT: Final[str] = "INPUT_ROOT_NOT_OBJECT"
INPUT_REQUIRED_FIELD_ABSENT: Final[str] = "INPUT_REQUIRED_FIELD_ABSENT"
INPUT_REQUIRED_FIELD_EMPTY: Final[str] = "INPUT_REQUIRED_FIELD_EMPTY"
INPUT_SCHEMA_INVALID: Final[str] = "INPUT_SCHEMA_INVALID"

# D19-28: the three control-ID integrity refusal reasons, checked in this order by
# `control_id_integrity` -- repeated ids first, then ids outside the population, then ids the
# population expects but the rows do not carry.
CONTROL_ID_DUPLICATED: Final[str] = "CONTROL_ID_DUPLICATED"
CONTROL_ID_UNKNOWN: Final[str] = "CONTROL_ID_UNKNOWN"
CONTROL_ID_NOT_COVERED: Final[str] = "CONTROL_ID_NOT_COVERED"

# D19-31/D19-34: a row whose (machine_support_state, demo_eligible) pair maps to the
# state-to-list mapping's contradiction sentinel. Reused below as the reason every input-level
# `INPUT_CONTRADICTION_CHECKS` entry raises under too (T-19-38).
INPUT_SEMANTICALLY_CONTRADICTORY: Final[str] = "INPUT_SEMANTICALLY_CONTRADICTORY"

# Plan 19-06: the per-input defect order `load_summary_inputs` applies -- also the declared
# tie-break when one input carries two defects at once (edge TEST-02 adjacency), and the reason
# an input reports first when two inputs are both defective is decided by `REQUIRED_INPUTS`'
# order, never by file-system listing order (edge TEST-02 ordering).
INPUT_DEFECT_ORDER: Final[tuple[str, ...]] = (
    INPUT_MISSING,
    INPUT_UNPARSEABLE,
    INPUT_ROOT_NOT_OBJECT,
    INPUT_REQUIRED_FIELD_ABSENT,
    INPUT_REQUIRED_FIELD_EMPTY,
    INPUT_SCHEMA_INVALID,
    INPUT_SEMANTICALLY_CONTRADICTORY,
)

# ---------------------------------------------------------------------------------------------
# A.1 Per-input schema validation (plan 19-06). No schema exists for the evaluator code manifest
# (`None`); its structural check is `demo0_execution_path_reconciliation.MANIFEST_KEYS` and
# `MANIFEST_FILE_KEYS` key-shape equality, mirroring `compare_manifest_to_tree`'s own guard.
# ---------------------------------------------------------------------------------------------

INPUT_SCHEMAS: Final[dict[str, str | None]] = {
    "authority_record": "demo0_authority_record.schema.json",
    "control_support_matrix": "demo0_control_support_matrix.schema.json",
    "execution_path_reconciliation": "demo0_execution_path_reconciliation.schema.json",
    "external_target_criteria": "demo0_external_target_criteria.schema.json",
    "evaluator_code_manifest": None,
    "component_reuse_matrix": "demo0_component_reuse_matrix.schema.json",
    "runtime_gap_matrix": "demo0_runtime_gap_matrix.schema.json",
}


def _evaluator_code_manifest_structure_problems(record: dict) -> list[str]:
    """Returns one message per structural violation of `evaluator_code_manifest` (no JSON schema
    declared): key-shape equality against `MANIFEST_KEYS`/`MANIFEST_FILE_KEYS`, and -- plan 19-10,
    CR-02, the 2026-09-15 ruling -- a `files` value that is not a list (a string or object whose
    length equals `file_count`, an integer, a boolean) is itself a structural violation and is
    refused before any per-entry check runs. Extracted from `_validate_input_schema`'s former
    schema-less branch so `_validate_input_schema` can delegate to it by module-global name."""
    problems: list[str] = []
    if list(record.keys()) != list(MANIFEST_KEYS):
        problems.append(
            f"top-level keys {sorted(record.keys())} do not equal the declared "
            f"MANIFEST_KEYS {list(MANIFEST_KEYS)}"
        )
        return problems
    files = record.get("files")
    if not isinstance(files, list):
        problems.append(f"files is not a list (observed {type(files).__name__})")
        return problems
    for index, entry in enumerate(files):
        if not isinstance(entry, dict) or list(entry.keys()) != list(MANIFEST_FILE_KEYS):
            problems.append(
                f"files[{index}] keys do not equal the declared MANIFEST_FILE_KEYS "
                f"{list(MANIFEST_FILE_KEYS)}"
            )
    return problems


def _validate_input_schema(record: dict, *, input_name: str) -> list[str]:
    """Returns one message per schema violation, empty when `record` validates. For
    `evaluator_code_manifest` (no JSON schema declared), the structural check is delegated to
    `_evaluator_code_manifest_structure_problems` by module-global name."""
    schema_filename = INPUT_SCHEMAS[input_name]
    if schema_filename is None:
        return _evaluator_code_manifest_structure_problems(record)

    schema_path = _REPOSITORY_ROOT / "schemas" / schema_filename
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(record), key=lambda error: list(error.path))
    return [f"{error.json_path}: {error.message}" for error in errors]


# ---------------------------------------------------------------------------------------------
# A.2 Required-field declarations (plan 19-06): every JSON pointer a Phase 19 derivation or
# report section reads out of each input, paired with whether an empty (but present) value is a
# legitimate measured result (`True`) or a refusal (`False`). Derived by reading every indexed
# access into a loaded input in `demo0_summary.py` and `demo0_report.py` -- never guessed. A
# pointer whose parent is ALSO declared here is deliberately never itself checked for emptiness
# in isolation by test code; removing/emptying the parent already covers it.
# ---------------------------------------------------------------------------------------------

INPUT_REQUIRED_FIELDS: Final[dict[str, tuple[tuple[str, bool], ...]]] = {
    "authority_record": (
        ("/ems", False),
        ("/ems/resolved_commit", False),
        ("/ems/branch", False),
        ("/ems/latest_tag", False),
        ("/ems/dirty_path_count_raw", False),
        ("/ems/dirty_path_count_filtered", False),
        ("/source_ledger", False),
        ("/component_inventory", False),
        ("/population_gate_result", False),
        ("/population_gate_result/DEMO_0_STATUS", False),
        ("/population_gate_result/VALIDATED_CONTROL_IDS", False),
    ),
    "control_support_matrix": (
        ("/validation", False),
        ("/validation/UNIQUE_CONTROL_IDS", False),
        ("/validation/DISCOVERED_CONTROL_COUNT", False),
        ("/rows", False),
        ("/derived_counts", False),
        ("/derived_counts/demo_eligible_count", False),
        ("/derived_counts/machine_ready_count", False),
        ("/derived_counts/machine_support_state_counts", False),
        # D19-27: demo_eligible_control_ids may legitimately be empty -- 0 is an OUTPUT, not a
        # target (PROJECT.md); an empty-but-present list is a measured result, not a refusal.
        ("/derived_counts/demo_eligible_control_ids", True),
    ),
    "execution_path_reconciliation": (
        ("/generic_cli_demo_ready", False),
        ("/answers", False),
    ),
    "external_target_criteria": (
        ("/external_target_class", False),
        ("/criteria", False),
        # D19-27: no target is ever authorized this milestone (TGT-01) -- an empty candidates
        # list is the expected, legitimate measured result, never a refusal.
        ("/candidates", True),
    ),
    "evaluator_code_manifest": (
        ("/file_count", False),
        ("/files", False),
    ),
    "component_reuse_matrix": (
        ("/component_count", False),
        ("/components", False),
    ),
    "runtime_gap_matrix": (
        ("/gap_count", False),
        ("/gaps", False),
    ),
}

# Plan 19-10 (CR-02, T-19-38, T-19-39): the pointers, across the seven inputs, where a present
# null is a legitimate measured value rather than a refusal -- see
# 19-RECONCILIATION-DECISIONS.md section 5.1 for the pointer-by-pointer audit this constant is
# built from. `/ems/latest_tag` is a tagless repository (D15-18), not an unmeasured field.
INPUT_NULL_PERMITTED_POINTERS: Final[dict[str, frozenset[str]]] = {
    "authority_record": frozenset({"/ems/latest_tag"}),
}


def _is_empty_value(value: object) -> bool:
    """Plan 19-10 (CR-02, the 2026-09-15 ruling): `None` is now empty. `""`, `[]` or `{}` are also
    empty; every other type (including `0` and `False`) is never treated as empty -- "empty" is a
    meaningful concept for str/list/dict and for the absence a null represents."""
    if value is None:
        return True
    if isinstance(value, (str, list, dict)):
        return len(value) == 0
    return False


def _required_field_defects(record: dict, *, input_name: str) -> list[str]:
    """One `"<REASON>: <pointer>"` entry per declared field of `input_name` that is absent from
    `record`, or present but empty when emptiness is not declared permitted. A present null is
    skipped only at a pointer declared in `INPUT_NULL_PERMITTED_POINTERS`; everywhere else a null
    is refused even where `empty_permitted` is `True` -- an empty container is a measured result,
    a null never is (plan 19-10, CR-02). Every absent-field entry precedes every empty-field
    entry, regardless of declared field order (D19-27's absent-before-empty ranking,
    `INPUT_DEFECT_ORDER`)."""
    absent: list[str] = []
    empty: list[str] = []
    null_permitted = INPUT_NULL_PERMITTED_POINTERS.get(input_name, frozenset())
    for pointer, empty_permitted in INPUT_REQUIRED_FIELDS.get(input_name, ()):
        try:
            value = _resolve_json_pointer(record, pointer)
        except (KeyError, IndexError, TypeError, ValueError):
            absent.append(f"{INPUT_REQUIRED_FIELD_ABSENT}: {pointer}")
            continue
        if value is None and pointer in null_permitted:
            continue
        if (value is None or not empty_permitted) and _is_empty_value(value):
            empty.append(f"{INPUT_REQUIRED_FIELD_EMPTY}: {pointer}")
    return absent + empty


# ---------------------------------------------------------------------------------------------
# A.3 Per-input semantic contradiction checks (plan 19-06): one function per input, each
# returning a list of problem strings (empty means no contradiction). Every check reads only
# `record`'s own already-loaded fields -- never a second input, never a live re-measurement.
# ---------------------------------------------------------------------------------------------


def _authority_record_contradictions(record: dict) -> list[str]:
    problems: list[str] = []
    population = record.get("population_gate_result") or {}
    status = population.get("DEMO_0_STATUS")
    if status != "READY_FOR_SPECIFICATION":
        problems.append(
            "population_gate_result.DEMO_0_STATUS is not READY_FOR_SPECIFICATION "
            f"(observed {status!r})"
        )
    validated = population.get("VALIDATED_CONTROL_IDS")
    if validated != list(EXPECTED_CONTROL_IDS):
        problems.append(
            "population_gate_result.VALIDATED_CONTROL_IDS does not equal EXPECTED_CONTROL_IDS"
        )
    return problems


def _control_support_matrix_contradictions(record: dict) -> list[str]:
    problems: list[str] = []
    rows = record.get("rows") or []
    validation = record.get("validation") or {}
    derived_counts = record.get("derived_counts") or {}

    if validation.get("DISCOVERED_CONTROL_COUNT") != len(rows):
        problems.append("validation.DISCOVERED_CONTROL_COUNT does not equal len(rows)")

    computed_state_counts = _value_counts(row.get("machine_support_state") for row in rows)
    state_counts = derived_counts.get("machine_support_state_counts") or {}
    for state in MACHINE_SUPPORT_STATES:
        if state_counts.get(state, 0) != computed_state_counts.get(state, 0):
            problems.append(
                f"derived_counts.machine_support_state_counts[{state!r}] disagrees with rows"
            )

    if derived_counts.get("machine_ready_count") != computed_state_counts.get(MACHINE_READY, 0):
        problems.append("derived_counts.machine_ready_count disagrees with rows")

    computed_eligible_ids = sorted(
        row["control_id"] for row in rows if bool(row.get("demo_eligible"))
    )
    if derived_counts.get("demo_eligible_count") != len(computed_eligible_ids):
        problems.append("derived_counts.demo_eligible_count disagrees with rows")
    if sorted(derived_counts.get("demo_eligible_control_ids") or []) != computed_eligible_ids:
        problems.append("derived_counts.demo_eligible_control_ids disagrees with rows")
    return problems


def _execution_path_reconciliation_contradictions(record: dict) -> list[str]:
    problems: list[str] = []
    answers = record.get("answers") or []
    recomputed = derive_generic_cli_demo_ready(answers)
    if record.get("generic_cli_demo_ready") != recomputed:
        problems.append(
            "generic_cli_demo_ready disagrees with derive_generic_cli_demo_ready(answers)"
        )
    return problems


def _external_target_criteria_contradictions(record: dict) -> list[str]:
    """`class BLOCKED with non-empty candidates` or `CANDIDATE_DEFINED with empty candidates`.
    Under the committed `demo0_external_target_criteria.schema.json` (`external_target_class`
    `const: BLOCKED`, `candidates` `maxItems: 0` -- TGT-01's no-target guarantee), no schema-valid
    record can ever trip this: `_validate_input_schema` refuses first (`INPUT_SCHEMA_INVALID`
    outranks `INPUT_SEMANTICALLY_CONTRADICTORY` in `INPUT_DEFECT_ORDER`). Kept for defense in
    depth against a future schema loosening; see `tests/test_demo0_terminal_refusals.py`'s module
    docstring for the disclosed grid consequence."""
    problems: list[str] = []
    target_class = record.get("external_target_class")
    candidates = record.get("candidates") or []
    if target_class == "BLOCKED" and candidates:
        problems.append("external_target_class is BLOCKED but candidates is non-empty")
    if target_class == "CANDIDATE_DEFINED" and not candidates:
        problems.append("external_target_class is CANDIDATE_DEFINED but candidates is empty")
    return problems


def _evaluator_code_manifest_contradictions(record: dict) -> list[str]:
    problems: list[str] = []
    files = record.get("files") or []
    if record.get("file_count") != len(files):
        problems.append("file_count does not equal len(files)")
    return problems


def _component_reuse_matrix_contradictions(record: dict) -> list[str]:
    problems: list[str] = []
    components = record.get("components") or []
    if record.get("component_count") != len(components):
        problems.append("component_count does not equal len(components)")
    seen: set = set()
    duplicates: set = set()
    for component in components:
        spec_item = component.get("spec_item")
        if spec_item in seen:
            duplicates.add(spec_item)
        seen.add(spec_item)
    if duplicates:
        problems.append(f"components has a duplicate spec_item: {sorted(duplicates)}")
    return problems


def _runtime_gap_matrix_contradictions(record: dict) -> list[str]:
    problems: list[str] = []
    gaps = record.get("gaps") or []
    if record.get("gap_count") != len(gaps):
        problems.append("gap_count does not equal len(gaps)")
    seen: set = set()
    duplicates: set = set()
    for gap in gaps:
        gap_number = gap.get("gap_number")
        if gap_number in seen:
            duplicates.add(gap_number)
        seen.add(gap_number)
    if duplicates:
        problems.append(f"gaps has a duplicate gap_number: {sorted(duplicates)}")
    return problems


INPUT_CONTRADICTION_CHECKS: Final[dict[str, Callable[[dict], list[str]]]] = {
    "authority_record": _authority_record_contradictions,
    "control_support_matrix": _control_support_matrix_contradictions,
    "execution_path_reconciliation": _execution_path_reconciliation_contradictions,
    "external_target_criteria": _external_target_criteria_contradictions,
    "evaluator_code_manifest": _evaluator_code_manifest_contradictions,
    "component_reuse_matrix": _component_reuse_matrix_contradictions,
    "runtime_gap_matrix": _runtime_gap_matrix_contradictions,
}


def _parse_input_bytes(data: bytes, *, input_name: str) -> object:
    """Decodes `data` as UTF-8 and parses it as JSON, raising `Demo0SummaryRefusedError`
    (`INPUT_UNPARSEABLE`) on either failure. Extracted as its own named function -- not inlined
    into `load_summary_inputs` -- so plan 19-06's mutation-kill M19-28 can swap exactly this one
    branch without swapping `load_summary_inputs` wholesale."""
    try:
        return json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise Demo0SummaryRefusedError(f"{input_name}: {INPUT_UNPARSEABLE}: {exc}") from exc


def load_summary_inputs(*, inputs_dir: Path) -> dict:
    """Reads each of `REQUIRED_INPUTS` in declared order, applying `INPUT_DEFECT_ORDER`'s full
    sequence to one input before moving to the next -- so when two inputs are both defective, the
    refusal names the first in `REQUIRED_INPUTS` order (edge TEST-02 ordering), and when one
    input carries two defects, the refusal names the first in `INPUT_DEFECT_ORDER` (edge TEST-02
    adjacency). Never backfills a missing, unparseable, non-object, incomplete, schema-invalid or
    contradictory input (D19-07, D19-15, D19-27, D19-28, plan 19-06). Returns
    `{input_name: {"record", "path", "sha256", "size_bytes"}}`, `path` repository-relative."""
    inputs_dir = Path(inputs_dir)
    result: dict[str, dict] = {}
    for input_name, filename in REQUIRED_INPUTS:
        path = inputs_dir / filename
        if not path.is_file():
            raise Demo0SummaryRefusedError(f"{input_name}: {INPUT_MISSING}: {path}")
        data = path.read_bytes()
        record = _parse_input_bytes(data, input_name=input_name)
        if not isinstance(record, dict):
            raise Demo0SummaryRefusedError(
                f"{input_name}: {INPUT_ROOT_NOT_OBJECT}: top-level JSON value is not an object"
            )

        defects = _required_field_defects(record, input_name=input_name)
        if defects:
            raise Demo0SummaryRefusedError(f"{input_name}: {defects[0]}")

        # D19-28's control-ID integrity check is more specific than a generic row-count schema
        # error (a dropped or duplicated row also changes `len(rows)` away from 80, which the
        # matrix schema also enforces) -- run it first, but only when every row is well-shaped
        # enough to read `control_id` from; a genuinely malformed row falls through to the
        # schema check below instead of a KeyError here.
        if input_name == "control_support_matrix":
            rows_candidate = record.get("rows")
            if isinstance(rows_candidate, list) and all(
                isinstance(row, dict) and "control_id" in row for row in rows_candidate
            ):
                control_id_integrity(rows_candidate)

        schema_errors = _validate_input_schema(record, input_name=input_name)
        if schema_errors:
            raise Demo0SummaryRefusedError(
                f"{input_name}: {INPUT_SCHEMA_INVALID}: {schema_errors[0]}"
            )

        contradiction_check = INPUT_CONTRADICTION_CHECKS.get(input_name)
        if contradiction_check is not None:
            contradictions = contradiction_check(record)
            if contradictions:
                raise Demo0SummaryRefusedError(
                    f"{input_name}: {INPUT_SEMANTICALLY_CONTRADICTORY}: {contradictions[0]}"
                )

        result[input_name] = {
            "record": record,
            "path": f"generated/demo/{filename}",
            "sha256": hashlib.sha256(data).hexdigest(),
            "size_bytes": len(data),
        }
    return result


def control_id_integrity(rows: list[dict]) -> None:
    """Refuses -- `Demo0SummaryRefusedError`, never a silent pass-through -- on a control-ID
    problem in `rows`, checked in this order: (1) a `control_id` appearing more than once
    (`CONTROL_ID_DUPLICATED`); (2) a `control_id` outside `EXPECTED_CONTROL_IDS`
    (`CONTROL_ID_UNKNOWN`); (3) an `EXPECTED_CONTROL_IDS` member with no row
    (`CONTROL_ID_NOT_COVERED`). `build_summary` calls this before any derivation over the rows
    runs (D19-28)."""
    ids = [row["control_id"] for row in rows]

    seen: set[str] = set()
    repeated: list[str] = []
    for control_id in ids:
        if control_id in seen and control_id not in repeated:
            repeated.append(control_id)
        seen.add(control_id)
    if repeated:
        raise Demo0SummaryRefusedError(
            f"control_id_integrity: {CONTROL_ID_DUPLICATED}: {sorted(repeated)}"
        )

    expected = set(EXPECTED_CONTROL_IDS)
    unknown = sorted(set(ids) - expected)
    if unknown:
        raise Demo0SummaryRefusedError(f"control_id_integrity: {CONTROL_ID_UNKNOWN}: {unknown}")

    not_covered = sorted(expected - set(ids))
    if not_covered:
        raise Demo0SummaryRefusedError(
            f"control_id_integrity: {CONTROL_ID_NOT_COVERED}: {not_covered}"
        )


# ---------------------------------------------------------------------------------------------
# B. Repository identities (AUTH-01, D19-20).
# ---------------------------------------------------------------------------------------------


def measure_repository_identities(
    *, hayes_repository_root: Path, ems_repository_root: Path
) -> dict:
    """Resolves this repository's own HEAD commit and branch, and `../ems`'s full identity
    through `resolve_repository_identity` with `recorded_pin=RECORDED_EMS_PIN`. An unreadable
    required source fails closed: a `None` commit or a `provider_error` on either side raises
    `Demo0SummaryRefusedError` (D19-20's divergence is not itself a refusal)."""
    hayes_commit = resolve_head_commit(repository_root=hayes_repository_root)
    if hayes_commit["commit"] is None or hayes_commit["provider_error"] is not None:
        raise Demo0SummaryRefusedError(
            f"hayes_verify_commit: {HAYES_REPOSITORY_UNRESOLVED}: "
            f"{hayes_commit['provider_error']}"
        )
    hayes_branch = resolve_branch(repository_root=hayes_repository_root)
    if hayes_branch["branch"] is None or hayes_branch["provider_error"] is not None:
        raise Demo0SummaryRefusedError(
            f"hayes_verify_branch: {HAYES_REPOSITORY_UNRESOLVED}: "
            f"{hayes_branch['provider_error']}"
        )

    ems_identity = resolve_repository_identity(
        repository_root=ems_repository_root, recorded_pin=RECORDED_EMS_PIN
    )
    if ems_identity["commit"] is None or ems_identity["provider_error"] is not None:
        raise Demo0SummaryRefusedError(
            f"ems_commit: {EMS_REPOSITORY_UNRESOLVED}: {ems_identity['provider_error']}"
        )

    return {
        "hayes": {"commit": hayes_commit["commit"], "branch": hayes_branch["branch"]},
        "ems": ems_identity,
    }


def ems_identity_comparison(build_time: dict, phase_fifteen: dict) -> dict:
    """`{"commit", "branch", "latest_tag", "dirty_path_count_raw", "dirty_path_count_filtered"}`,
    each `{"build_time", "phase_fifteen", "diverged"}` by exact equality -- `commit` compares
    against `phase_fifteen`'s own `resolved_commit` key, every other field by the same name. A
    plain `!=` already gives the no-normalisation precision AUTH-01 needs: a 39-character prefix
    or an uppercase copy of the same 40-hex commit differs from the full lowercase string and so
    always reads `diverged: true`."""
    fields = (
        "commit",
        "branch",
        "latest_tag",
        "dirty_path_count_raw",
        "dirty_path_count_filtered",
    )
    result: dict[str, dict] = {}
    for field in fields:
        phase_fifteen_key = "resolved_commit" if field == "commit" else field
        build_value = build_time.get(field)
        phase_fifteen_value = phase_fifteen.get(phase_fifteen_key)
        result[field] = {
            "build_time": build_value,
            "phase_fifteen": phase_fifteen_value,
            "diverged": build_value != phase_fifteen_value,
        }
    return result


def _ems_identity_for_evidence(identity: dict) -> dict:
    """Drops the raw `dirty_paths` porcelain-line tuple before the identity is embedded in the
    summary -- `demo_0_authority_record.json`'s own `ems` block establishes this precedent
    (counts are recorded, the raw line list is not). `filtered_path_patterns` is listified: the
    git reader returns it as a `tuple`, which is a valid JSON array once serialized but is not
    itself a `list`, so it fails a Python-side schema `type: array` check before serialization
    ever happens. `filtered_path_patterns` is deliberately NOT routed through `_sorted_unique`: it
    is `demo0_git_reader`'s own declared, hand-authored pattern list (not something this builder
    derives from a hash-ordered set or dict), and re-sorting it would silently change what it
    documents (the order the git reader applies the patterns in, not an alphabetical listing)."""
    result = {key: value for key, value in identity.items() if key != "dirty_paths"}
    if isinstance(result.get("filtered_path_patterns"), tuple):
        result["filtered_path_patterns"] = list(result["filtered_path_patterns"])
    return result


# ---------------------------------------------------------------------------------------------
# C. Spec sections 7 and 18 (the demo-eligibility condition list, and NEXT_GATE / the next
#    specifications).
# ---------------------------------------------------------------------------------------------

_NUMBERED_ITEM_PATTERN: Final[re.Pattern[str]] = re.compile(r"^(\d+)\.\s+(.+?)[;.]$")

_SECTION_SEVEN_HEADING: Final[str] = "## 7. Demo Eligibility"


def parse_section_seven_conditions(spec_text: str) -> tuple[dict, ...]:
    """The ten numbered condition sentences under spec section 7 ("Demo Eligibility"), each
    `{"ordinal", "title"}` with the trailing `;`/`.` stripped -- the same shape `_load_section_18`
    uses for section 18. Raises `Demo0SummaryRefusedError` on a missing heading, no numbered list
    found after it, or a non-contiguous ordinal starting from 1."""
    lines = spec_text.splitlines()
    heading_index = next(
        (index for index, line in enumerate(lines) if line.strip() == _SECTION_SEVEN_HEADING),
        None,
    )
    if heading_index is None:
        raise Demo0SummaryRefusedError(
            f"section_7: {SPEC_SOURCE_UNPARSEABLE}: heading {_SECTION_SEVEN_HEADING!r} not found"
        )

    index = heading_index + 1
    while index < len(lines) and not _NUMBERED_ITEM_PATTERN.match(lines[index].strip()):
        index += 1

    items: list[dict] = []
    expected_ordinal = 1
    while index < len(lines):
        match = _NUMBERED_ITEM_PATTERN.match(lines[index].strip())
        if not match:
            break
        found_ordinal = int(match.group(1))
        if found_ordinal != expected_ordinal:
            raise Demo0SummaryRefusedError(
                f"section_7: {SPEC_SOURCE_UNPARSEABLE}: non-contiguous ordinal "
                f"{found_ordinal} (expected {expected_ordinal})"
            )
        items.append({"ordinal": expected_ordinal, "title": match.group(2)})
        expected_ordinal += 1
        index += 1

    if not items:
        raise Demo0SummaryRefusedError("section_7: no numbered condition items found")
    return tuple(items)


_NEXT_GATE_HEADING: Final[str] = "## 18. Next Gate"
_NEXT_GATE_LINE_PATTERN: Final[re.Pattern[str]] = re.compile(r"^NEXT_GATE\s*=\s*(\S+)$")
_NEXT_SPECIFICATIONS_MARKER: Final[str] = (
    "After human acceptance, the next specifications should be:"
)


def _load_section_18(spec_text: str) -> tuple[str, tuple[dict, ...]]:
    lines = spec_text.splitlines()
    heading_index = next(
        (index for index, line in enumerate(lines) if line.strip() == _NEXT_GATE_HEADING), None
    )
    if heading_index is None:
        raise Demo0SummaryRefusedError(
            f"section_18: {SPEC_SOURCE_UNPARSEABLE}: heading {_NEXT_GATE_HEADING!r} not found"
        )

    gate: str | None = None
    list_start: int | None = None
    for index in range(heading_index, len(lines)):
        stripped = lines[index].strip()
        match = _NEXT_GATE_LINE_PATTERN.match(stripped)
        if match:
            gate = match.group(1)
        if stripped == _NEXT_SPECIFICATIONS_MARKER:
            list_start = index + 1

    if gate is None:
        raise Demo0SummaryRefusedError(
            f"section_18: {SPEC_SOURCE_UNPARSEABLE}: no NEXT_GATE line found"
        )
    if list_start is None:
        raise Demo0SummaryRefusedError(
            f"section_18: {SPEC_SOURCE_UNPARSEABLE}: no next-specifications list found"
        )

    index = list_start
    while index < len(lines) and not lines[index].strip():
        index += 1

    items: list[dict] = []
    expected_ordinal = 1
    while index < len(lines):
        match = _NUMBERED_ITEM_PATTERN.match(lines[index].strip())
        if not match:
            break
        found_ordinal = int(match.group(1))
        if found_ordinal != expected_ordinal:
            raise Demo0SummaryRefusedError(
                f"section_18: {SPEC_SOURCE_UNPARSEABLE}: non-contiguous ordinal "
                f"{found_ordinal} (expected {expected_ordinal})"
            )
        items.append({"ordinal": expected_ordinal, "title": match.group(2)})
        expected_ordinal += 1
        index += 1

    if not items:
        raise Demo0SummaryRefusedError(
            f"section_18: {SPEC_SOURCE_UNPARSEABLE}: no numbered items found"
        )
    return gate, tuple(items)


def parse_next_gate(spec_text: str) -> str:
    """The `NEXT_GATE = <token>` line under spec section 18."""
    return _load_section_18(spec_text)[0]


def parse_next_specifications(spec_text: str) -> tuple[dict, ...]:
    """The nine numbered items under spec section 18's next-specifications list, each
    `{"ordinal", "title"}` with the trailing `;`/`.` stripped."""
    return _load_section_18(spec_text)[1]


# ---------------------------------------------------------------------------------------------
# D. Derivations -- each a named pure function over already-loaded input records.
# ---------------------------------------------------------------------------------------------


def derive_control_population(matrix: dict) -> str:
    """`f"{unique}_OF_{EXPECTED_CONTROL_COUNT}"` from `validation.UNIQUE_CONTROL_IDS` -- never a
    population literal (override 12)."""
    unique = matrix["validation"]["UNIQUE_CONTROL_IDS"]
    return f"{unique}_OF_{EXPECTED_CONTROL_COUNT}"


def derive_human_review_control_ids(rows: list[dict]) -> list[str]:
    """D19-30: rows whose `requires_human_review` -- the spec section 12 field -- equals
    `HUMAN_REVIEW_REQUIRED`, sorted ascending via `_sorted_unique` (D19-22)."""
    return _sorted_unique(
        row["control_id"] for row in rows if row["requires_human_review"] == HUMAN_REVIEW_REQUIRED
    )


def derive_machine_support_human_review_control_ids(rows: list[dict]) -> list[str]:
    """D19-35: rows whose `machine_support_state` equals `HUMAN_REVIEW_REQUIRED`, sorted
    ascending via `_sorted_unique` (D19-22) -- the machine-support projection, distinct from the
    section 12 field above."""
    return _sorted_unique(
        row["control_id"] for row in rows if row["machine_support_state"] == HUMAN_REVIEW_REQUIRED
    )


# D19-31/D19-32/D19-34: a total mapping over MACHINE_SUPPORT_STATES x (True, False). Only
# (MACHINE_READY, True) is a real list target; every other (state, True) is a contradiction a
# real row must never occupy (demo_eligible=true with a non-MACHINE_READY machine state); every
# (state, False) feeds the single unsupported_for_demo list (D19-31 preserves the why in the
# matrix's own machine_support_state/blocking_reason, not by splitting this list).
_REFUSE_CONTRADICTION: Final[str] = "REFUSE_CONTRADICTION"
SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY: Final[dict[tuple[str, bool], str]] = {
    **{(state, True): _REFUSE_CONTRADICTION for state in MACHINE_SUPPORT_STATES},
    **{(state, False): "unsupported_for_demo" for state in MACHINE_SUPPORT_STATES},
    (MACHINE_READY, True): "demo_eligible_control_ids",
}

# D19-32: the only values `SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY` may carry.
_SUMMARY_LIST_TARGETS: Final[frozenset[str]] = frozenset(
    {"demo_eligible_control_ids", "unsupported_for_demo", _REFUSE_CONTRADICTION}
)


def partition_mapping_gaps(mapping: dict) -> list[str]:
    """One `"<STATE>|<bool>"` string per `MACHINE_SUPPORT_STATES x (True, False)` combination
    missing from `mapping`, plus one for every present key whose value is outside
    `_SUMMARY_LIST_TARGETS`. Empty means `mapping` is total over the nine states and both
    eligibility values, and every value is one of the three sanctioned targets (D19-32a)."""
    gaps: set[str] = set()
    for state in MACHINE_SUPPORT_STATES:
        for eligible in (True, False):
            if (state, eligible) not in mapping:
                gaps.add(f"{state}|{eligible}")
    for (state, eligible), value in mapping.items():
        if value not in _SUMMARY_LIST_TARGETS:
            gaps.add(f"{state}|{eligible}")
    return sorted(gaps)


def derive_partition_lists(rows: list[dict]) -> dict:
    """`{"demo_eligible_control_ids", "unsupported_for_demo"}`, both sorted ascending, built by
    applying `SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY` to every row. Raises
    `Demo0SummaryInvalidError` first if the mapping itself is not total (D19-32a); then raises
    `Demo0SummaryRefusedError` with `INPUT_SEMANTICALLY_CONTRADICTORY`, naming the control ID, on
    a row landing on the contradiction sentinel -- never silently reassigns."""
    gaps = partition_mapping_gaps(SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY)
    if gaps:
        raise Demo0SummaryInvalidError(
            f"SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY is not total over the nine states and both "
            f"eligibility values: {gaps}"
        )

    demo_eligible_ids: list[str] = []
    unsupported_ids: list[str] = []
    for row in rows:
        key = (row["machine_support_state"], bool(row["demo_eligible"]))
        target = SUMMARY_LIST_BY_STATE_AND_ELIGIBILITY[key]
        if target == _REFUSE_CONTRADICTION:
            raise Demo0SummaryRefusedError(
                f"control_id: {INPUT_SEMANTICALLY_CONTRADICTORY}: control "
                f"{row['control_id']} is {row['machine_support_state']!r} with "
                "demo_eligible=True, which the state-to-list mapping refuses as a contradiction"
            )
        if target == "demo_eligible_control_ids":
            demo_eligible_ids.append(row["control_id"])
        else:
            unsupported_ids.append(row["control_id"])
    return {
        "demo_eligible_control_ids": _sorted_unique(demo_eligible_ids),
        "unsupported_for_demo": _sorted_unique(unsupported_ids),
    }


def partition_integrity(lists: dict, *, expected_ids) -> list[str]:
    """Checks `lists` -- `{"demo_eligible_control_ids", "unsupported_for_demo",
    "human_review_control_ids"}` -- against `expected_ids`. Returns one string per failure: an
    overlap between the two partition lists, their union not equal to `expected_ids`, a repeated
    control ID inside either partition list, or a `human_review_control_ids` member outside
    `expected_ids`. Deliberately never compares `human_review_control_ids` against either
    partition list (D19-33) -- it is explicitly cross-cutting and may overlap either."""
    problems: list[str] = []
    expected = set(expected_ids)
    demo_eligible = list(lists.get("demo_eligible_control_ids") or [])
    unsupported = list(lists.get("unsupported_for_demo") or [])
    human_review = list(lists.get("human_review_control_ids") or [])

    demo_eligible_set = set(demo_eligible)
    unsupported_set = set(unsupported)

    overlap = sorted(demo_eligible_set & unsupported_set)
    if overlap:
        problems.append(f"demo_eligible_control_ids and unsupported_for_demo overlap: {overlap}")

    union = demo_eligible_set | unsupported_set
    if union != expected:
        missing = sorted(expected - union)
        extra = sorted(union - expected)
        problems.append(
            "demo_eligible_control_ids and unsupported_for_demo do not exactly cover "
            f"expected_ids: missing={missing} extra={extra}"
        )

    for name, ids in (
        ("demo_eligible_control_ids", demo_eligible),
        ("unsupported_for_demo", unsupported),
    ):
        seen: set[str] = set()
        repeated: list[str] = []
        for control_id in ids:
            if control_id in seen and control_id not in repeated:
                repeated.append(control_id)
            seen.add(control_id)
        if repeated:
            problems.append(f"{name} carries a repeated control id: {sorted(repeated)}")

    outside = sorted(set(human_review) - expected)
    if outside:
        problems.append(f"human_review_control_ids has members outside expected_ids: {outside}")

    return problems


def _partition_mapping_entries(rows: list[dict]) -> list[dict]:
    """The observability table behind `derive_partition_lists`: one entry per
    `machine_support_state` x `demo_eligible` combination (18 total), each carrying the actual
    control IDs landing in that bucket today -- so a reader can see the total mapping applied to
    real data, not only its two collapsed list outputs."""
    buckets: dict[tuple[str, bool], list[str]] = {
        (state, eligible): [] for state in MACHINE_SUPPORT_STATES for eligible in (True, False)
    }
    for row in rows:
        key = (row["machine_support_state"], bool(row["demo_eligible"]))
        buckets[key].append(row["control_id"])

    entries = [
        {
            "key": f"{state}|{'true' if eligible else 'false'}",
            "machine_support_state": state,
            "demo_eligible": eligible,
            "list": _sorted_unique(ids),
        }
        for (state, eligible), ids in buckets.items()
    ]
    return _sorted_unique(entries, key=lambda entry: entry["key"])


REUSABLE_AA4_CLASSIFICATIONS: Final[frozenset[str]] = frozenset({"REUSE_AS_IS", "GENERALIZE"})


def derive_reusable_aa4_components(components: list[dict]) -> list[dict]:
    """Components whose `classification` is in `REUSABLE_AA4_CLASSIFICATIONS`, projected to
    `{"spec_item", "spec_phrase", "classification"}`, sorted by `spec_item` via `_sorted_unique`
    (D19-22)."""
    filtered = [
        {
            "spec_item": component["spec_item"],
            "spec_phrase": component["spec_phrase"],
            "classification": component["classification"],
        }
        for component in components
        if component["classification"] in REUSABLE_AA4_CLASSIFICATIONS
    ]
    return _sorted_unique(filtered, key=lambda item: item["spec_item"])


# A total mapping over the four spec section 10 statuses (`GAP_STATUSES`): `UNRESOLVED` and
# `PARTIALLY_RESOLVED` are still open and belong in the summary's closing list; `RESOLVED` and
# `SUPERSEDED` do not. Built from `GAP_STATUSES` rather than as a second, independently-typed
# tuple, so the two can never silently drift apart.
_GAP_STATUS_TO_CLOSE_BY_NAME: Final[dict[str, bool]] = {
    "UNRESOLVED": True,
    "PARTIALLY_RESOLVED": True,
    "RESOLVED": False,
    "SUPERSEDED": False,
}
RUNTIME_GAP_STATUS_TO_CLOSE: Final[dict[str, bool]] = {
    status: _GAP_STATUS_TO_CLOSE_BY_NAME[status] for status in GAP_STATUSES
}


def derive_runtime_gaps_to_close(gaps: list[dict]) -> list[dict]:
    """Gaps whose `status` maps `True` under `RUNTIME_GAP_STATUS_TO_CLOSE`, projected to
    `{"gap_number", "phrase", "status"}`, sorted by `gap_number` via `_sorted_unique` (D19-22).
    Raises `Demo0SummaryInvalidError` -- never silently drops it -- on a status outside the
    mapping."""
    filtered: list[dict] = []
    for gap in gaps:
        status = gap["status"]
        if status not in RUNTIME_GAP_STATUS_TO_CLOSE:
            raise Demo0SummaryInvalidError(
                f"gap {gap.get('gap_number')!r} has status {status!r}, outside "
                "RUNTIME_GAP_STATUS_TO_CLOSE"
            )
        if RUNTIME_GAP_STATUS_TO_CLOSE[status]:
            filtered.append(
                {"gap_number": gap["gap_number"], "phrase": gap["phrase"], "status": status}
            )
    return _sorted_unique(filtered, key=lambda item: item["gap_number"])


# ---------------------------------------------------------------------------------------------
# E. The five-counter evidence ladder (D19-10, D19-11).
# ---------------------------------------------------------------------------------------------

COUNTER_NAMES: Final[tuple[str, ...]] = (
    "SOURCE_CONTROL_SEMANTICS_CHANGED",
    "LIVE_ASSESSMENTS_EXECUTED",
    "EXTERNAL_REPOSITORIES_MODIFIED",
    "PUSHES",
    "MERGES",
)
COUNTER_UNRESOLVED: Final[str] = "UNRESOLVED"

# D19-10: never a bare 0 -- the reason a still-UNRESOLVED counter carries, naming the plan whose
# rung-1 evidence audit is deferred.
COUNTER_EVIDENCE_NOT_YET_AUDITED: Final[str] = (
    "COUNTER_EVIDENCE_NOT_YET_AUDITED: rung-1 evidence audit deferred to plan 19-02"
)

_MANIFEST_CHECK_COMMAND: Final[str] = (
    "./.venv/Scripts/python.exe -m hayes_verify."
    "demo0_execution_path_reconciliation --manifest-check"
)
_TRACKED_CLOSURE_ENFORCING_TEST: Final[str] = (
    "tests/test_demo0_execution_path_reconciliation.py::"
    "test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1"
)


def measure_source_control_semantics_changed(*, repository_root: Path) -> dict:
    """D19-11: re-runs Phase 17's two existing checks -- the tracked-closure byte-identity
    comparison against the `v2.1` baseline, and the `--manifest-check` re-run D17-03 already
    schedules for Phase 19 close. `value` is the count of closure files not `BYTE_IDENTICAL` plus
    every added, changed or removed evaluator-code file the manifest check reports. A `DIFFERENT`
    manifest status is recorded as found, never fixed."""
    rows = compare_tracked_closure_to_baseline(
        EVALUATE_CLOSURE_PATHS, repository_root=repository_root, baseline_commit=BASELINE_COMMIT
    )
    manifest_check = check_evaluator_code_manifest(
        manifest_path=EVALUATOR_CODE_MANIFEST_PATH, repository_root=repository_root
    )
    non_identical = sum(1 for row in rows if row["state"] != BYTE_IDENTICAL)
    value = (
        non_identical
        + len(manifest_check["added"])
        + len(manifest_check["changed"])
        + len(manifest_check["removed"])
    )
    return {
        "counter": "SOURCE_CONTROL_SEMANTICS_CHANGED",
        "value": value,
        "rung": 1,
        "enforcing_checks": _sorted_unique([_TRACKED_CLOSURE_ENFORCING_TEST]),
        "commands": _sorted_unique(
            [{"command": _MANIFEST_CHECK_COMMAND, "measured_status": manifest_check["status"]}],
            key=lambda entry: entry["command"],
        ),
        "limitation": None,
        "reason": None,
    }


# D19-10 (plan 19-02 audit): no candidate satisfies rung 1 and the developer's 2026-09-13 ruling
# forbids a rung-2 check for this counter -- rung 3, UNRESOLVED, is the honest terminal audit
# result, not a placeholder awaiting a later plan.
NO_CHECK_MEETS_THE_RUNG_ONE_CRITERION: Final[str] = (
    "NO_CHECK_MEETS_THE_RUNG_ONE_CRITERION: no existing test reads a repository fact a nonzero "
    "LIVE_ASSESSMENTS_EXECUTED value would necessarily change and fail on, and the developer's "
    "2026-09-13 ruling forbids a rung-2 check for this counter -- see "
    ".planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/"
    "19-RECONCILIATION-DECISIONS.md section 1.2"
)


def measure_live_assessments_executed(*, repository_root: Path) -> dict:
    """D19-10 (plan 19-02 audit): all four candidate tests evaluated were found not rung 1 -- each
    either proves the tooling *cannot* cause a live assessment, or is orthogonal to whether one
    happened. No rung-2 check is built, per the developer's 2026-09-13 ruling. `repository_root`
    is accepted for signature parity with the other counter measurements; this counter's evidence
    is the audit record itself, not a live repository read."""
    del repository_root
    return {
        "counter": "LIVE_ASSESSMENTS_EXECUTED",
        "value": COUNTER_UNRESOLVED,
        "rung": 3,
        "enforcing_checks": _sorted_unique([]),
        "commands": _sorted_unique([], key=lambda entry: entry["command"]),
        "limitation": None,
        "reason": NO_CHECK_MEETS_THE_RUNG_ONE_CRITERION,
    }


def measure_external_repositories_modified(
    *, repository_root: Path, identities: dict, inputs: dict
) -> dict:
    """D19-10 (plan 19-02 audit): rung 2. `identities` is `measure_repository_identities`'s
    return value; `inputs` is `load_summary_inputs`'s return value. `value` is the count of
    diverged fields in a fresh `ems_identity_comparison` between `identities["ems"]` and the
    committed authority record's own `ems` block -- the only classes this comparison can see
    (a new EMS commit, branch, tag, or a previously-clean/-dirty path flipping). The `no_contact`
    citations are supporting context (they prove the tooling cannot itself write to `../ems`, not
    that `../ems` was not modified some other way) and are recorded alongside, never in place of,
    the comparison."""
    authority_record = inputs["authority_record"]["record"]
    external_target = inputs["external_target_criteria"]["record"]
    comparison = ems_identity_comparison(identities["ems"], authority_record["ems"])
    diverged_fields = sorted(field for field, entry in comparison.items() if entry["diverged"])
    value = len(diverged_fields)
    no_contact = external_target.get("no_contact", {})
    commands = [
        {
            "command": (
                "no_contact citations (supporting context -- prove the tooling cannot itself "
                f"reach ../ems, not that ../ems was not modified): {no_contact!r}"
            ),
            "measured_status": "MATCH",
        },
        {
            "command": (
                "ems_identity_comparison(build_time, phase_fifteen) over commit/branch/"
                "latest_tag/dirty_path_count_raw/dirty_path_count_filtered at "
                f"repository_root={repository_root}; diverged fields: {diverged_fields}"
            ),
            "measured_status": "DIFFERENT" if value else "MATCH",
        },
    ]
    return {
        "counter": "EXTERNAL_REPOSITORIES_MODIFIED",
        "value": value,
        "rung": 2,
        "enforcing_checks": _sorted_unique([]),
        "commands": _sorted_unique(commands, key=lambda entry: entry["command"]),
        "limitation": (
            "cannot see an edit to an already-dirty path's content (both dirty-path counts stay "
            "unchanged because the path was already counted as dirty before the edit); cannot see "
            "a modification made and then reverted between two demo0_summary builds"
        ),
        "reason": None,
    }


# ---------------------------------------------------------------------------------------------
# E.1 The PUSHES/MERGES walk (D19-10, developer route `walk-with-phase-seven-private-helper`,
# 19-RECONCILIATION-DECISIONS.md section 2). Reads commit parent lines and ancestry only through
# `stream_git_object_provider`'s module-private `_run_git` -- the module and its allowlist are
# never modified (override 9).
# ---------------------------------------------------------------------------------------------

_WALK_COMMIT_SHA_RE: Final[re.Pattern[str]] = re.compile(r"^[0-9a-f]{40}$")


def _require_walk_sha(sha: str) -> str:
    if not _WALK_COMMIT_SHA_RE.match(sha):
        raise Demo0SummaryRefusedError(f"walk_milestone_commits: malformed sha: {sha!r}")
    return sha


WALK_GIT_TIMEOUT: Final[str] = "WALK_GIT_TIMEOUT"
WALK_GIT_TIMEOUT_ATTEMPTS: Final[int] = 3
_WALK_GIT_TIMEOUT_ERRORS: Final[tuple[type[BaseException], ...]] = (
    stream_git_object_provider.subprocess.TimeoutExpired,
)


def _run_walk_git(verb: str, *args: str, repository_root: Path) -> tuple[int, bytes, str]:
    """One read-only walk git call through the provider's private runner, re-issued with the same
    arguments when it times out, up to `WALK_GIT_TIMEOUT_ATTEMPTS` attempts in all (R51-106 fix
    1). When every attempt timed out it raises `Demo0SummaryRefusedError` naming
    `WALK_GIT_TIMEOUT` (fix 2). A non-zero return code is not a timeout: it is returned from the
    first attempt and never re-issued."""
    for _attempt in range(WALK_GIT_TIMEOUT_ATTEMPTS):
        try:
            return stream_git_object_provider._run_git(
                verb, *args, repository_root=repository_root
            )
        except _WALK_GIT_TIMEOUT_ERRORS:
            continue
    raise Demo0SummaryRefusedError(
        f"walk_milestone_commits: {WALK_GIT_TIMEOUT}: git {verb} {' '.join(args)} timed out "
        f"on each of {WALK_GIT_TIMEOUT_ATTEMPTS} attempts"
    )


def _walk_root_confirmed(repository_root: Path) -> bool:
    """`repository_root_confirmed(repository_root)`, with a timeout of its git call turned into
    the `WALK_GIT_TIMEOUT` refusal (R51-110). A conversion only: the call is not re-issued."""
    try:
        return repository_root_confirmed(repository_root)
    except _WALK_GIT_TIMEOUT_ERRORS as exc:
        raise Demo0SummaryRefusedError(
            f"walk_milestone_commits: {WALK_GIT_TIMEOUT}: "
            f"repository_root_confirmed({repository_root}) timed out"
        ) from exc


def _read_commit_parents(sha: str, *, repository_root: Path) -> tuple[str, ...]:
    """The parent lines of the commit object named `sha`, read via
    `stream_git_object_provider._run_git("cat-file", "commit", sha, ...)` and parsed up to the
    first blank line (the end of the commit header)."""
    _require_walk_sha(sha)
    returncode, stdout, stderr = _run_walk_git(
        "cat-file", "commit", sha, repository_root=repository_root
    )
    if returncode != 0:
        raise Demo0SummaryRefusedError(
            f"walk_milestone_commits: cat-file commit {sha} failed (rc={returncode}): {stderr}"
        )
    text = stdout.decode("utf-8", errors="replace")
    parents: list[str] = []
    for line in text.splitlines():
        if line == "":
            break
        if line.startswith("parent "):
            parents.append(line[len("parent ") :].strip())
    return tuple(parents)


def _is_ancestor_of(a: str, b: str, *, repository_root: Path) -> bool:
    """`stream_git_object_provider._run_git("merge-base", "--is-ancestor", a, b, ...)`: exit 0 is
    True, exit 1 is False, anything else raises `Demo0SummaryRefusedError`."""
    _require_walk_sha(a)
    _require_walk_sha(b)
    returncode, _stdout, stderr = _run_walk_git(
        "merge-base", "--is-ancestor", a, b, repository_root=repository_root
    )
    if returncode == 0:
        return True
    if returncode == 1:
        return False
    raise Demo0SummaryRefusedError(
        f"walk_milestone_commits: merge-base --is-ancestor {a} {b} failed (rc={returncode}): "
        f"{stderr}"
    )


def walk_milestone_commits(
    *, head_commit: str, baseline_commit: str, read_parents, is_ancestor
) -> dict:
    """A pure traversal over injected callables -- `read_parents(sha) -> tuple[str, ...]` and
    `is_ancestor(a, b) -> bool` -- from `head_commit` back over every parent, with a visited set.
    A parent equal to `baseline_commit`, or for which `is_ancestor(parent, baseline_commit)` is
    true, is never entered; the child recording that parent is a boundary commit. Any commit with
    two or more parents is a merge commit. Returns `{"commits", "merge_commits",
    "boundary_commits"}` as sorted tuples."""
    visited: set[str] = set()
    commits: set[str] = set()
    merge_commits: set[str] = set()
    boundary_commits: set[str] = set()
    pending: list[str] = [head_commit]

    while pending:
        current = pending.pop()
        if current in visited:
            continue
        visited.add(current)
        commits.add(current)

        parents = tuple(read_parents(current))
        if len(parents) >= 2:
            merge_commits.add(current)

        for parent in parents:
            if parent == baseline_commit or is_ancestor(parent, baseline_commit):
                boundary_commits.add(current)
                continue
            if parent not in visited:
                pending.append(parent)

    return {
        "commits": tuple(sorted(commits)),
        "merge_commits": tuple(sorted(merge_commits)),
        "boundary_commits": tuple(sorted(boundary_commits)),
    }


def remote_tracking_refs(containing_refs) -> tuple[str, ...]:
    """Parses `for-each-ref --contains` lines (`<sha> <type>\\t<refname>`) and keeps only
    refnames beginning `refs/remotes/`, sorted and unique."""
    refnames: set[str] = set()
    for line in containing_refs:
        _sha_and_type, sep, refname = line.partition("\t")
        if not sep:
            continue
        refname = refname.strip()
        if refname.startswith("refs/remotes/"):
            refnames.add(refname)
    return tuple(sorted(refnames))


_WALK_MEMO: dict[tuple, dict] = {}


def _copy_walk(walk: dict) -> dict:
    """A copy of a walk dict in which each value is converted with `tuple()` (R51-124). A
    `walk_milestone_commits` substitute must return flat sequences of str (R51-145); for those,
    the copy shares no mutable container with `walk`. `tuple()` copies one level only, and it
    turns a str into its characters and a dict into its keys."""
    return {k: tuple(v) for k, v in walk.items()}


def _walk_memo_key(*, repository_root: Path, head_commit: str, baseline_commit: str) -> tuple:
    """The `_WALK_MEMO` key (R51-106 fix 4, R51-122). It holds the resolved root, `head_commit`
    and `baseline_commit`; the walk's callables (`walk_milestone_commits`,
    `_read_commit_parents`, `_is_ancestor_of`, `_run_walk_git`, the provider's `_run_git` and
    the provider's `subprocess.run`); this module's sha check and timeout bindings
    (`_require_walk_sha`, `_WALK_COMMIT_SHA_RE`, `WALK_GIT_TIMEOUT_ATTEMPTS`,
    `_WALK_GIT_TIMEOUT_ERRORS`); the provider's verb allowlist, `-c` overrides, per-call timeout
    and `_git_env`; and a snapshot of the environment `_git_env()` builds for the child git. All
    are read at call time. Equality is by value, so rebinding a name to an equal value keeps the
    key, including an equal value of another type (`3.0` or `True` for `3` or `1`). Every covered
    name must stay hashable: an unhashable rebinding makes the lookup raise `TypeError` (R51-144).

    It does not hold `repository_root_confirmed`, which runs on every call before the lookup;
    `Demo0SummaryRefusedError`, which only shapes a refusal, and a refusal is never stored;
    `ALLOWED_GIT_ENV_NAMES`, whose effect is in the snapshot; or `refs/replace` and grafts,
    repository state that no test writes and that the memo, living one process, does not track."""
    return (
        str(Path(repository_root).resolve()),
        head_commit,
        baseline_commit,
        walk_milestone_commits,
        _read_commit_parents,
        _is_ancestor_of,
        _run_walk_git,
        stream_git_object_provider._run_git,
        stream_git_object_provider.subprocess.run,
        _require_walk_sha,
        _WALK_COMMIT_SHA_RE,
        WALK_GIT_TIMEOUT_ATTEMPTS,
        _WALK_GIT_TIMEOUT_ERRORS,
        stream_git_object_provider.ALLOWED_GIT_VERBS,
        stream_git_object_provider.GIT_CONFIG_OVERRIDES,
        stream_git_object_provider.GIT_SUBPROCESS_TIMEOUT_SECONDS,
        stream_git_object_provider._git_env,
        tuple(sorted(stream_git_object_provider._git_env().items())),
    )


def _default_walk(*, repository_root: Path, head_commit: str, baseline_commit: str) -> dict:
    """`repository_root_confirmed` is checked once here -- the one call site both
    `measure_merges` and `measure_pushes` share via `measure_counters`'s single walk.
    After that check, a walk is served as a copy from `_WALK_MEMO` under `_walk_memo_key` when
    present, and otherwise walked and stored, so one process walks each key once
    (R51-106 fix 4)."""
    if not _walk_root_confirmed(repository_root):
        raise Demo0SummaryRefusedError(
            f"walk_milestone_commits: repository_root_confirmed({repository_root}) is False"
        )
    key = _walk_memo_key(
        repository_root=repository_root, head_commit=head_commit, baseline_commit=baseline_commit
    )
    if key in _WALK_MEMO:
        return _copy_walk(_WALK_MEMO[key])
    walk = walk_milestone_commits(
        head_commit=head_commit,
        baseline_commit=baseline_commit,
        read_parents=lambda sha: _read_commit_parents(sha, repository_root=repository_root),
        is_ancestor=lambda a, b: _is_ancestor_of(a, b, repository_root=repository_root),
    )
    _WALK_MEMO[key] = _copy_walk(walk)
    return _copy_walk(walk)


_PUSHES_LIMITATION: Final[str] = (
    "valid as of this clone's last fetch or push-updated remote-tracking refs; a push to a URL "
    "with no remote-tracking ref leaves no trace here"
)
_MERGES_LIMITATION: Final[str] = (
    "sees only commits reachable from head_commit back to baseline_commit's ancestry; a merge "
    "made and then reset or rebased away before this build leaves no trace here"
)


def measure_merges(
    *, repository_root: Path, head_commit: str, baseline_commit: str, walk: dict | None = None
) -> dict:
    """D19-10 (developer route `walk-with-phase-seven-private-helper`): `value` is
    `len(merge_commits)` from `walk_milestone_commits`, rung 2. `walk` lets `measure_counters`
    share one walk between this function and `measure_pushes`; when `None`, a fresh walk runs
    with the production callables bound to `repository_root`."""
    if walk is None:
        walk = _default_walk(
            repository_root=repository_root,
            head_commit=head_commit,
            baseline_commit=baseline_commit,
        )
    value = len(walk["merge_commits"])
    command = (
        f"walk_milestone_commits(head_commit={head_commit}, baseline_commit={baseline_commit}) "
        "via stream_git_object_provider._run_git(cat-file commit / merge-base --is-ancestor): "
        f"{len(walk['commits'])} commits walked, {value} merge commits"
    )
    return {
        "counter": "MERGES",
        "value": value,
        "rung": 2,
        "enforcing_checks": _sorted_unique([]),
        "commands": _sorted_unique(
            [{"command": command, "measured_status": "DIFFERENT" if value else "MATCH"}],
            key=lambda entry: entry["command"],
        ),
        "limitation": _MERGES_LIMITATION,
        "reason": None,
    }


def measure_pushes(
    *, repository_root: Path, head_commit: str, baseline_commit: str, walk: dict | None = None
) -> dict:
    """D19-10 (developer route `walk-with-phase-seven-private-helper`): `value` is the number of
    distinct `refs/remotes/*` refs across `anchor_status(boundary)` for every boundary commit
    `walk_milestone_commits` found, plus `anchor_status(head_commit)`, rung 2. `walk` lets
    `measure_counters` share one walk with `measure_merges`; when `None`, a fresh walk runs with
    the production callables bound to `repository_root`."""
    if walk is None:
        walk = _default_walk(
            repository_root=repository_root,
            head_commit=head_commit,
            baseline_commit=baseline_commit,
        )
    anchor_targets = tuple(sorted(walk["boundary_commits"])) + (head_commit,)
    refs: set[str] = set()
    for commit in anchor_targets:
        status = anchor_status(commit, repository_root=repository_root)
        if status["provider_error"] is not None:
            raise Demo0SummaryRefusedError(
                f"measure_pushes: anchor_status({commit}) failed: {status['provider_error']}"
            )
        refs.update(remote_tracking_refs(status["containing_refs"]))
    value = len(refs)
    command = (
        f"anchor_status(boundary_commits + head_commit={head_commit}) via "
        "stream_git_object_provider, remote_tracking_refs filtered to refs/remotes/*: "
        f"{value} distinct refs across {len(anchor_targets)} anchor points"
    )
    return {
        "counter": "PUSHES",
        "value": value,
        "rung": 2,
        "enforcing_checks": _sorted_unique([]),
        "commands": _sorted_unique(
            [{"command": command, "measured_status": "DIFFERENT" if value else "MATCH"}],
            key=lambda entry: entry["command"],
        ),
        "limitation": _PUSHES_LIMITATION,
        "reason": None,
    }


def measure_counters(*, repository_root: Path) -> dict[str, dict]:
    """All five counters, each fresh-measured against `repository_root` -- D19-10's audited
    ladder as settled by the developer's route decision (19-RECONCILIATION-DECISIONS.md section
    2): `SOURCE_CONTROL_SEMANTICS_CHANGED` rung 1, `LIVE_ASSESSMENTS_EXECUTED` rung 3
    `UNRESOLVED`, `EXTERNAL_REPOSITORIES_MODIFIED`/`PUSHES`/`MERGES` rung 2. `PUSHES` and
    `MERGES` share one walk from this repository's live HEAD back to `BASELINE_COMMIT`."""
    inputs_dir = repository_root / "generated" / "demo"
    inputs = load_summary_inputs(inputs_dir=inputs_dir)
    identities = measure_repository_identities(
        hayes_repository_root=repository_root,
        ems_repository_root=repository_root.parent / "ems",
    )
    head = resolve_head_commit(repository_root=repository_root)
    if head["commit"] is None or head["provider_error"] is not None:
        raise Demo0SummaryRefusedError(
            f"measure_counters: {HAYES_REPOSITORY_UNRESOLVED}: {head['provider_error']}"
        )
    walk = _default_walk(
        repository_root=repository_root, head_commit=head["commit"], baseline_commit=BASELINE_COMMIT
    )
    return {
        "SOURCE_CONTROL_SEMANTICS_CHANGED": measure_source_control_semantics_changed(
            repository_root=repository_root
        ),
        "LIVE_ASSESSMENTS_EXECUTED": measure_live_assessments_executed(
            repository_root=repository_root
        ),
        "EXTERNAL_REPOSITORIES_MODIFIED": measure_external_repositories_modified(
            repository_root=repository_root, identities=identities, inputs=inputs
        ),
        "PUSHES": measure_pushes(
            repository_root=repository_root,
            head_commit=head["commit"],
            baseline_commit=BASELINE_COMMIT,
            walk=walk,
        ),
        "MERGES": measure_merges(
            repository_root=repository_root,
            head_commit=head["commit"],
            baseline_commit=BASELINE_COMMIT,
            walk=walk,
        ),
    }


# ---------------------------------------------------------------------------------------------
# F. The terminal predicate (D19-06, D19-09).
# ---------------------------------------------------------------------------------------------

DEMO_0_STATUS_READY: Final[str] = "READY_FOR_SPECIFICATION"
DEMO_0_STATUS_BLOCKED: Final[str] = "BLOCKED"

# D19-09: one pinned, ordered constant -- most severe first. `derive_terminal_status` iterates
# this tuple; its order IS the precedence order and must not be silently reordered.
TERMINAL_BLOCKING_REASONS: Final[tuple[str, ...]] = (
    "CONTROL_POPULATION_INCOMPLETE",
    *(f"{name}_NONZERO" for name in COUNTER_NAMES),
    *(f"{name}_UNRESOLVED" for name in COUNTER_NAMES),
)


def derive_terminal_status(*, control_population: str, counters: dict[str, object]) -> dict:
    """`{"DEMO_0_STATUS", "BLOCKING_REASON"}`. Every counter is validated first -- a non-negative
    `int` or the exact string `UNRESOLVED`, anything else raises `Demo0SummaryInvalidError` (a
    `bool` is never read as an `int`, D19-06). The first arm of `TERMINAL_BLOCKING_REASONS` that
    fires wins; all clear gives `READY_FOR_SPECIFICATION` with `BLOCKING_REASON` `None`.
    `demo_eligible_count` is never a parameter here (D19-06)."""
    for name in COUNTER_NAMES:
        value = counters.get(name)
        is_valid_int = type(value) is int and value >= 0
        if not (is_valid_int or value == COUNTER_UNRESOLVED):
            raise Demo0SummaryInvalidError(
                f"counter {name!r} has an invalid value {value!r}: must be a non-negative int "
                f"or {COUNTER_UNRESOLVED!r}"
            )

    expected_population = f"{EXPECTED_CONTROL_COUNT}_OF_{EXPECTED_CONTROL_COUNT}"
    for reason in TERMINAL_BLOCKING_REASONS:
        if reason == "CONTROL_POPULATION_INCOMPLETE":
            if control_population != expected_population:
                return {"DEMO_0_STATUS": DEMO_0_STATUS_BLOCKED, "BLOCKING_REASON": reason}
            continue
        fired = False
        for name in COUNTER_NAMES:
            if reason == f"{name}_NONZERO":
                value = counters[name]
                fired = type(value) is int and value > 0
                break
            if reason == f"{name}_UNRESOLVED":
                fired = counters[name] == COUNTER_UNRESOLVED
                break
        else:
            raise AssertionError(f"unrecognized blocking reason {reason!r}")
        if fired:
            return {"DEMO_0_STATUS": DEMO_0_STATUS_BLOCKED, "BLOCKING_REASON": reason}

    return {"DEMO_0_STATUS": DEMO_0_STATUS_READY, "BLOCKING_REASON": None}


# ---------------------------------------------------------------------------------------------
# G. The gate record (D19-12, D19-13).
# ---------------------------------------------------------------------------------------------

GATE_STATE_REACHED_NOT_PERFORMED: Final[str] = "REACHED_NOT_PERFORMED"
GATE_PERFORMABLE_BY_HUMAN_REVIEWER_ONLY: Final[str] = "HUMAN_REVIEWER_ONLY"
RECOMMENDATION_PREPARED_LABEL: Final[str] = "PREPARED_FOR_THE_HUMAN_REVIEWER_NOT_PERFORMED"

REVIEW_ITEM_SUBJECTS: Final[tuple[str, ...]] = (
    "TERMINAL_STATUS",
    "CONTROL_POPULATION",
    "COUNTER_EVIDENCE",
    "HUMAN_REVIEW_PARTITION",
    "EMS_IDENTITY_DIVERGENCE",
    "EMPTY_DEMO_PROFILE",
    "INPUT_DIGESTS",
)

# D19-13: a prepared recommendation is welcome, a ruling is not. Every `evidence` pointer is a
# JSON pointer into the committed summary -- no free-text field exists here (D19-12).
PREPARED_REVIEW_ITEMS: Final[tuple[dict[str, str], ...]] = (
    {
        "item_id": "terminal-status",
        "subject": "TERMINAL_STATUS",
        "evidence": "generated/demo/demo_0_summary.json#/DEMO_0_STATUS",
    },
    {
        "item_id": "control-population",
        "subject": "CONTROL_POPULATION",
        "evidence": "generated/demo/demo_0_summary.json#/CONTROL_POPULATION",
    },
    {
        "item_id": "counter-evidence",
        "subject": "COUNTER_EVIDENCE",
        "evidence": "generated/demo/demo_0_summary.json#/reconciliation_evidence/counter_evidence",
    },
    {
        "item_id": "human-review-partition",
        "subject": "HUMAN_REVIEW_PARTITION",
        "evidence": "generated/demo/demo_0_summary.json#/human_review_control_ids",
    },
    {
        "item_id": "ems-identity-divergence",
        "subject": "EMS_IDENTITY_DIVERGENCE",
        "evidence": (
            "generated/demo/demo_0_summary.json#/reconciliation_evidence/ems_identity/comparison"
        ),
    },
    {
        "item_id": "empty-demo-profile",
        "subject": "EMPTY_DEMO_PROFILE",
        "evidence": "generated/demo/demo_0_summary.json#/demo_eligible_control_ids",
    },
    {
        "item_id": "input-digests",
        "subject": "INPUT_DIGESTS",
        "evidence": "generated/demo/demo_0_summary.json#/reconciliation_evidence/input_digests",
    },
)


def build_next_gate_record(*, gate: str) -> dict:
    """`{"gate", "gate_state", "performable_by", "RECOMMENDATION_PREPARED"}` -- structurally
    reached-and-not-performed. `RECOMMENDATION_PREPARED.label` states only that a recommendation
    is prepared, never that a review was performed. `review_items` is routed through
    `_sorted_unique` (D19-22), sorted ascending by `item_id`."""
    return {
        "gate": gate,
        "gate_state": GATE_STATE_REACHED_NOT_PERFORMED,
        "performable_by": GATE_PERFORMABLE_BY_HUMAN_REVIEWER_ONLY,
        "RECOMMENDATION_PREPARED": {
            "label": RECOMMENDATION_PREPARED_LABEL,
            "review_items": [
                dict(item)
                for item in _sorted_unique(
                    PREPARED_REVIEW_ITEMS, key=lambda item: item["item_id"]
                )
            ],
        },
    }


# ---------------------------------------------------------------------------------------------
# H. Volatile fields (D19-22's allowlist, populated here so plan 19-07 has a home to widen).
# ---------------------------------------------------------------------------------------------

VOLATILE_FIELD_POINTERS: Final[frozenset[str]] = frozenset(
    {
        "/reconciliation_evidence/built_at_utc",
        "/ems_dirty_path_count",
        "/reconciliation_evidence/ems_identity/build_time/dirty_path_count_raw",
        "/reconciliation_evidence/ems_identity/build_time/dirty_path_count_filtered",
        "/reconciliation_evidence/ems_identity/comparison/dirty_path_count_raw/build_time",
        "/reconciliation_evidence/ems_identity/comparison/dirty_path_count_raw/diverged",
        "/reconciliation_evidence/ems_identity/comparison/dirty_path_count_filtered/build_time",
        "/reconciliation_evidence/ems_identity/comparison/dirty_path_count_filtered/diverged",
    }
)


def _delete_json_pointer(node: object, pointer: str) -> None:
    """Deletes the value `pointer` resolves to from `node` in place. Raises `KeyError`,
    `IndexError`, `TypeError` or `ValueError` -- caught by the caller -- when the pointer does not
    resolve to a real, present location."""
    if pointer in ("", "/"):
        raise ValueError("cannot delete the document root")
    if not pointer.startswith("/"):
        raise ValueError(f"invalid JSON pointer: {pointer!r}")
    tokens = [
        raw_token.replace("~1", "/").replace("~0", "~") for raw_token in pointer.split("/")[1:]
    ]
    target = node
    for token in tokens[:-1]:
        target = target[int(token)] if isinstance(target, list) else target[token]
    last = tokens[-1]
    if isinstance(target, list):
        del target[int(last)]
    else:
        del target[last]


def strip_volatile_fields(record: dict, pointers=VOLATILE_FIELD_POINTERS) -> dict:
    """A deep copy of `record` with each pointer in `pointers` (a JSON pointer, RFC 6901) removed
    from the copy. Raises `Demo0SummaryInvalidError` if a pointer does not resolve to a present
    location -- an allowlist entry can never silently point at nothing (D19-22)."""
    stripped = copy.deepcopy(record)
    for pointer in pointers:
        try:
            _delete_json_pointer(stripped, pointer)
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            raise Demo0SummaryInvalidError(
                f"strip_volatile_fields: pointer does not resolve: {pointer!r}: {exc}"
            ) from exc
    return stripped


# ---------------------------------------------------------------------------------------------
# H.1 Departures (D19-10, plan 19-04): a documented gap between 19-CONTEXT.md's sole-subprocess-
# route statement (only `demo0_git_reader`) and this build, which also reads PUSHES/MERGES
# through `stream_git_object_provider`'s private `_run_git` per the developer's route decision.
# Neither module nor its allowlist is changed (override 9); recorded here so the human reviewer
# sees the departure in the artifact rather than only in planning prose.
# ---------------------------------------------------------------------------------------------

DEPARTURES: Final[tuple[dict[str, str], ...]] = (
    {
        "key": "subprocess_route",
        "statement": (
            "PUSHES and MERGES are read through hayes_verify.stream_git_object_provider (verbs "
            "cat-file, merge-base, for-each-ref), not hayes_verify.demo0_git_reader, per the "
            "developer's plan-phase selection of the Phase 7 reader and the plan 19-02 decision "
            "record; neither module nor its allowlist is changed."
        ),
    },
)


# ---------------------------------------------------------------------------------------------
# I. Per-key provenance and derived figures (D19-19, plan 19-03).
# ---------------------------------------------------------------------------------------------

PROVENANCE_SOURCE_KINDS: Final[tuple[str, ...]] = (
    "ARTIFACT_POINTER",
    "DERIVED",
    "GIT_READ",
    "SPEC_SECTION",
    "PREDICATE",
)

# D19-19: the only top-level keys with no provenance entry -- the schema-version marker and the
# two evidence-carrying containers that provenance itself lives inside.
PROVENANCE_EXEMPT_KEYS: Final[frozenset[str]] = frozenset(
    {"schema_version", "next_gate_record", "reconciliation_evidence"}
)

# D19-19/D19-25: the summary's list-valued top-level keys, read directly off `summary` for
# `derive_figures`'s `list_lengths` member rather than re-derived a second time.
LIST_VALUED_SUMMARY_KEYS: Final[tuple[str, ...]] = (
    "demo_eligible_control_ids",
    "human_review_control_ids",
    "unsupported_for_demo",
    "reusable_aa4_components",
    "runtime_gaps_to_close",
    "next_specifications",
    "machine_support_human_review_control_ids",
)

_MATRIX_FILENAME: Final[str] = "demo_0_control_support_matrix.json"
_REUSE_MATRIX_FILENAME: Final[str] = "demo_0_component_reuse_matrix.json"
_EXECUTION_PATH_FILENAME: Final[str] = "demo_0_execution_path_reconciliation.json"
_EXTERNAL_TARGET_FILENAME: Final[str] = "demo_0_external_target_criteria.json"
_GAP_MATRIX_FILENAME: Final[str] = "demo_0_runtime_gap_matrix.json"

_ROWS_CITATION: Final[str] = f"generated/demo/{_MATRIX_FILENAME}#/rows"

# D19-19's declaration: one entry per emitted key except `PROVENANCE_EXEMPT_KEYS`, plus one per
# `derived_figures` member (keyed `"derived_figures.<name>"`). `citation` is a `generated/demo/
# <file>#<pointer>` for `ARTIFACT_POINTER`/`DERIVED`, a dotted function call for `GIT_READ`, the
# spec filename with a section marker for `SPEC_SECTION`, and the dotted predicate function for
# `PREDICATE`. `derivation` names a `demo0_summary` function for `DERIVED`/`PREDICATE`, else
# `None`. `resolve_provenance_value` reads both fields at resolution time.
KEY_PROVENANCE_SOURCES: Final[tuple[dict, ...]] = (
    {
        "key": "demo_profile_status",
        "source_kind": "PREDICATE",
        "citation": "hayes_verify.demo0_summary.derive_terminal_status",
        "derivation": "derive_terminal_status",
    },
    {
        "key": "ems_commit",
        "source_kind": "GIT_READ",
        "citation": (
            "hayes_verify.demo0_git_reader.resolve_repository_identity("
            "repository_root=ems, recorded_pin=RECORDED_EMS_PIN)"
        ),
        "derivation": None,
    },
    {
        "key": "hayes_verify_commit",
        "source_kind": "GIT_READ",
        "citation": "hayes_verify.demo0_git_reader.resolve_head_commit(repository_root=hayes)",
        "derivation": None,
    },
    {
        "key": "control_population",
        "source_kind": "ARTIFACT_POINTER",
        "citation": (
            f"generated/demo/{_MATRIX_FILENAME}#/validation/DISCOVERED_CONTROL_COUNT"
        ),
        "derivation": None,
    },
    {
        "key": "machine_ready_count",
        "source_kind": "ARTIFACT_POINTER",
        "citation": f"generated/demo/{_MATRIX_FILENAME}#/derived_counts/machine_ready_count",
        "derivation": None,
    },
    {
        "key": "demo_eligible_count",
        "source_kind": "ARTIFACT_POINTER",
        "citation": f"generated/demo/{_MATRIX_FILENAME}#/derived_counts/demo_eligible_count",
        "derivation": None,
    },
    {
        "key": "demo_eligible_control_ids",
        "source_kind": "DERIVED",
        "citation": _ROWS_CITATION,
        "derivation": "derive_partition_lists",
    },
    {
        "key": "human_review_control_ids",
        "source_kind": "DERIVED",
        "citation": _ROWS_CITATION,
        "derivation": "derive_human_review_control_ids",
    },
    {
        "key": "unsupported_for_demo",
        "source_kind": "DERIVED",
        "citation": _ROWS_CITATION,
        "derivation": "derive_partition_lists",
    },
    {
        "key": "reusable_aa4_components",
        "source_kind": "DERIVED",
        "citation": f"generated/demo/{_REUSE_MATRIX_FILENAME}#/components",
        "derivation": "derive_reusable_aa4_components",
    },
    {
        "key": "runtime_gaps_to_close",
        "source_kind": "DERIVED",
        "citation": f"generated/demo/{_GAP_MATRIX_FILENAME}#/gaps",
        "derivation": "derive_runtime_gaps_to_close",
    },
    {
        "key": "generic_cli_demo_ready",
        "source_kind": "ARTIFACT_POINTER",
        "citation": f"generated/demo/{_EXECUTION_PATH_FILENAME}#/generic_cli_demo_ready",
        "derivation": None,
    },
    {
        "key": "external_target_class",
        "source_kind": "ARTIFACT_POINTER",
        "citation": f"generated/demo/{_EXTERNAL_TARGET_FILENAME}#/external_target_class",
        "derivation": None,
    },
    {
        "key": "next_specifications",
        "source_kind": "SPEC_SECTION",
        "citation": f"{SPEC_PATH.name}#section-18",
        "derivation": None,
    },
    {
        "key": "machine_support_human_review_control_ids",
        "source_kind": "DERIVED",
        "citation": _ROWS_CITATION,
        "derivation": "derive_machine_support_human_review_control_ids",
    },
    {
        "key": "hayes_verify_branch",
        "source_kind": "GIT_READ",
        "citation": "hayes_verify.demo0_git_reader.resolve_branch(repository_root=hayes)",
        "derivation": None,
    },
    {
        "key": "ems_branch",
        "source_kind": "GIT_READ",
        "citation": (
            "hayes_verify.demo0_git_reader.resolve_repository_identity("
            "repository_root=ems, recorded_pin=RECORDED_EMS_PIN)"
        ),
        "derivation": None,
    },
    {
        "key": "ems_latest_tag",
        "source_kind": "GIT_READ",
        "citation": (
            "hayes_verify.demo0_git_reader.resolve_repository_identity("
            "repository_root=ems, recorded_pin=RECORDED_EMS_PIN)"
        ),
        "derivation": None,
    },
    {
        "key": "ems_dirty_path_count",
        "source_kind": "GIT_READ",
        "citation": (
            "hayes_verify.demo0_git_reader.resolve_repository_identity("
            "repository_root=ems, recorded_pin=RECORDED_EMS_PIN)"
        ),
        "derivation": None,
    },
    {
        "key": "DEMO_0_STATUS",
        "source_kind": "PREDICATE",
        "citation": "hayes_verify.demo0_summary.derive_terminal_status",
        "derivation": "derive_terminal_status",
    },
    {
        "key": "BLOCKING_REASON",
        "source_kind": "PREDICATE",
        "citation": "hayes_verify.demo0_summary.derive_terminal_status",
        "derivation": "derive_terminal_status",
    },
    {
        "key": "CONTROL_POPULATION",
        "source_kind": "DERIVED",
        "citation": f"generated/demo/{_MATRIX_FILENAME}#/",
        "derivation": "derive_control_population",
    },
    {
        "key": "DEMO_ELIGIBLE_CONTROL_COUNT",
        "source_kind": "ARTIFACT_POINTER",
        "citation": f"generated/demo/{_MATRIX_FILENAME}#/derived_counts/demo_eligible_count",
        "derivation": None,
    },
    {
        "key": "RUNTIME_GAP_COUNT",
        "source_kind": "DERIVED",
        "citation": f"generated/demo/{_GAP_MATRIX_FILENAME}#/gaps",
        "derivation": "derive_runtime_gaps_to_close",
    },
    {
        "key": "NEXT_GATE",
        "source_kind": "SPEC_SECTION",
        "citation": f"{SPEC_PATH.name}#section-18",
        "derivation": None,
    },
    *(
        {
            "key": name,
            "source_kind": "GIT_READ",
            "citation": "hayes_verify.demo0_summary.measure_counters(repository_root=hayes)",
            "derivation": None,
        }
        for name in COUNTER_NAMES
    ),
    {
        "key": "derived_figures.condition_not_demonstrated_counts",
        "source_kind": "DERIVED",
        "citation": _ROWS_CITATION,
        "derivation": "derive_figures",
    },
    {
        "key": "derived_figures.section_seven_conditions",
        "source_kind": "DERIVED",
        "citation": f"{SPEC_PATH.name}#section-7",
        "derivation": "derive_figures",
    },
    {
        "key": "derived_figures.requires_human_review_counts",
        "source_kind": "DERIVED",
        "citation": _ROWS_CITATION,
        "derivation": "derive_figures",
    },
    {
        "key": "derived_figures.requires_runtime_evidence_counts",
        "source_kind": "DERIVED",
        "citation": _ROWS_CITATION,
        "derivation": "derive_figures",
    },
    {
        "key": "derived_figures.reuse_classification_counts",
        "source_kind": "DERIVED",
        "citation": f"generated/demo/{_REUSE_MATRIX_FILENAME}#/components",
        "derivation": "derive_figures",
    },
    {
        "key": "derived_figures.gap_status_counts",
        "source_kind": "DERIVED",
        "citation": f"generated/demo/{_GAP_MATRIX_FILENAME}#/gaps",
        "derivation": "derive_figures",
    },
    {
        "key": "derived_figures.blocking_reason_counts",
        "source_kind": "DERIVED",
        "citation": _ROWS_CITATION,
        "derivation": "derive_figures",
    },
    {
        "key": "derived_figures.human_review_difference_control_ids",
        "source_kind": "DERIVED",
        "citation": _ROWS_CITATION,
        "derivation": "derive_figures",
    },
    {
        "key": "derived_figures.list_lengths",
        "source_kind": "DERIVED",
        "citation": "generated/demo/demo_0_summary.json#/",
        "derivation": "derive_figures",
    },
)


def _value_counts(values) -> dict[str, int]:
    """`{value: occurrence_count}` over an iterable of hashable values, insertion order."""
    counts: dict[str, int] = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    return counts


def derive_figures(inputs: dict) -> dict:
    """Builds `reconciliation_evidence.derived_figures` from `inputs` -- a bag carrying
    `"matrix_rows"`, `"spec_text"`, `"reuse_matrix"`, `"gap_matrix"` and
    `"list_valued_summary_fields"` (the summary's own already-computed list values, keyed by
    their own top-level key, read only for `list_lengths`). Every member is read from these
    already-loaded sources, never typed in as a literal."""
    rows = inputs["matrix_rows"]
    spec_text = inputs["spec_text"]
    reuse_matrix = inputs["reuse_matrix"]
    gap_matrix = inputs["gap_matrix"]
    list_valued_summary_fields = inputs["list_valued_summary_fields"]

    condition_not_demonstrated_counts = {
        key: sum(
            1 for row in rows if row["eligibility_conditions"][key]["status"] != DEMONSTRATED
        )
        for key in CONDITION_KEYS
    }
    section_seven_conditions = [dict(item) for item in parse_section_seven_conditions(spec_text)]
    requires_human_review_counts = _value_counts(row["requires_human_review"] for row in rows)
    requires_runtime_evidence_counts = _value_counts(
        row["requires_runtime_evidence"] for row in rows
    )
    reuse_classification_counts = _value_counts(
        component["classification"] for component in reuse_matrix["components"]
    )
    gap_status_counts = _value_counts(gap["status"] for gap in gap_matrix["gaps"])
    blocking_reason_counts = _value_counts(
        row["blocking_reason"] for row in rows if row.get("blocking_reason") is not None
    )
    human_review_difference_control_ids = sorted(
        set(derive_human_review_control_ids(rows))
        - set(derive_machine_support_human_review_control_ids(rows))
    )
    list_lengths = {key: len(value) for key, value in list_valued_summary_fields.items()}

    return {
        "condition_not_demonstrated_counts": condition_not_demonstrated_counts,
        "section_seven_conditions": section_seven_conditions,
        "requires_human_review_counts": requires_human_review_counts,
        "requires_runtime_evidence_counts": requires_runtime_evidence_counts,
        "reuse_classification_counts": reuse_classification_counts,
        "gap_status_counts": gap_status_counts,
        "blocking_reason_counts": blocking_reason_counts,
        "human_review_difference_control_ids": human_review_difference_control_ids,
        "list_lengths": list_lengths,
    }


# Sentinel `resolve_provenance_value` returns for a `GIT_READ` entry; `provenance_mismatches`
# checks these keys separately, against a fresh repository re-read, rather than through the
# generic pointer/derivation path below.
LIVE_GIT_READ: Final[str] = "LIVE_GIT_READ"

_COMMIT_SHA_PATTERN: Final[re.Pattern[str]] = re.compile(r"^[0-9a-f]{40}$")

# The four EMS identity fields resolved by the same `resolve_repository_identity` call, plus the
# one Hayes-side field resolved by `resolve_branch` -- read straight off the live `identities`
# bag `provenance_mismatches` measures once per call, rather than re-resolved per key.
_IDENTITY_GIT_READ_FIELD_BY_KEY: Final[dict[str, tuple[str, str]]] = {
    "hayes_verify_branch": ("hayes", "branch"),
    "ems_commit": ("ems", "commit"),
    "ems_branch": ("ems", "branch"),
    "ems_latest_tag": ("ems", "latest_tag"),
}


def _resolve_json_pointer(record: object, pointer: str) -> object:
    """Decodes an RFC 6901 JSON pointer (`~1` -> `/`, `~0` -> `~`) against an already-loaded JSON
    value. `""` or `"/"` returns `record` itself."""
    if pointer in ("", "/"):
        return record
    if not pointer.startswith("/"):
        raise ValueError(f"invalid JSON pointer: {pointer!r}")
    node = record
    for raw_token in pointer.split("/")[1:]:
        token = raw_token.replace("~1", "/").replace("~0", "~")
        node = node[int(token)] if isinstance(node, list) else node[token]
    return node


def _citation_pointer(citation: str) -> tuple[str, str]:
    """Splits a `generated/demo/<file>#<pointer>` citation into `(filename, pointer)`."""
    file_part, _, pointer = citation.partition("#")
    filename = file_part.rsplit("/", 1)[-1]
    return filename, pointer or "/"


def resolve_provenance_value(entry: dict, *, inputs: dict, spec_text: str, summary: dict) -> object:
    """Resolves one `KEY_PROVENANCE_SOURCES` entry by `source_kind`. `inputs` is a
    `{filename: record}` map of the already-loaded input artifacts (keyed by basename, not by
    `REQUIRED_INPUTS`' input name). `ARTIFACT_POINTER` decodes the citation's pointer against
    `inputs`; `DERIVED` applies the module function named by `derivation` to that pointer's value
    (`derive_partition_lists` and `RUNTIME_GAP_COUNT` need one further, key-specific projection;
    `derive_figures` reassembles its own input bag instead of reading a single pointer value);
    `SPEC_SECTION` re-parses `spec_text`; `PREDICATE` re-applies `derive_terminal_status` to
    `summary`'s own population and counters. `GIT_READ` returns the `LIVE_GIT_READ` sentinel --
    `provenance_mismatches` checks those keys separately, against a live repository re-read."""
    kind = entry["source_kind"]
    key = entry["key"]

    if kind == "GIT_READ":
        return LIVE_GIT_READ

    if kind == "SPEC_SECTION":
        if key == "NEXT_GATE":
            return parse_next_gate(spec_text)
        return [dict(item) for item in parse_next_specifications(spec_text)]

    if kind == "PREDICATE":
        counters = {name: summary.get(name) for name in COUNTER_NAMES}
        terminal = derive_terminal_status(
            control_population=summary.get("CONTROL_POPULATION"), counters=counters
        )
        if key == "BLOCKING_REASON":
            return terminal["BLOCKING_REASON"]
        return terminal["DEMO_0_STATUS"]

    if kind not in ("ARTIFACT_POINTER", "DERIVED"):
        raise ValueError(f"unresolvable provenance source_kind: {kind!r}")

    filename, pointer = _citation_pointer(entry["citation"])
    if kind == "ARTIFACT_POINTER":
        return _resolve_json_pointer(inputs[filename], pointer)

    derivation = entry["derivation"]
    if derivation == "derive_figures":
        figures = derive_figures(
            {
                "matrix_rows": inputs[_MATRIX_FILENAME]["rows"],
                "spec_text": spec_text,
                "reuse_matrix": inputs[_REUSE_MATRIX_FILENAME],
                "gap_matrix": inputs[_GAP_MATRIX_FILENAME],
                "list_valued_summary_fields": {
                    field: summary[field] for field in LIST_VALUED_SUMMARY_KEYS
                },
            }
        )
        return figures[key.split(".", 1)[1]]

    pointer_value = _resolve_json_pointer(inputs[filename], pointer)
    function = globals()[derivation]
    result = function(pointer_value)
    if derivation == "derive_partition_lists":
        return result[key]
    if key == "RUNTIME_GAP_COUNT":
        return len(result)
    return result


def _emitted_provenance_value(summary: dict, key: str) -> object:
    """The value `summary` itself carries at `key` -- a top-level key, or, for a `"derived_
    figures.<name>"` key, the matching `reconciliation_evidence.derived_figures` member."""
    if key.startswith("derived_figures."):
        return summary["reconciliation_evidence"]["derived_figures"][key.split(".", 1)[1]]
    return summary[key]


def _git_read_mismatch(
    key: str,
    emitted: object,
    *,
    identities: dict,
    live_counters: dict[str, dict],
    hayes_repository_root: Path,
) -> str | None:
    """The committed-artifact comparison rule for one `GIT_READ` key. `ems_dirty_path_count` is
    volatile and checked for type only; `hayes_verify_commit` allows ancestor-or-equal to live
    HEAD (the summary is committed after it is built, so live HEAD always moves past it); each of
    the five counters compares against a fresh `measure_counters` call; every other `GIT_READ`
    key compares by exact equality against `identities`, the one live re-measurement
    `provenance_mismatches` takes per call."""
    if key == "ems_dirty_path_count":
        return None if type(emitted) is int else key

    if key == "hayes_verify_commit":
        if not (isinstance(emitted, str) and _COMMIT_SHA_PATTERN.match(emitted)):
            return key
        anchor = anchor_status(emitted, repository_root=hayes_repository_root)
        if anchor["provider_error"] is not None or not anchor["is_ancestor_of_head"]:
            return key
        return None

    identity_field = _IDENTITY_GIT_READ_FIELD_BY_KEY.get(key)
    if identity_field is not None:
        repo, field = identity_field
        return None if emitted == identities[repo][field] else key

    if key in COUNTER_NAMES:
        return None if emitted == live_counters[key]["value"] else key

    raise ValueError(f"unhandled GIT_READ key: {key!r}")


def provenance_mismatches(
    summary: dict,
    *,
    inputs_dir: Path,
    hayes_repository_root: Path,
    ems_repository_root: Path,
) -> list[str]:
    """Re-reads every `KEY_PROVENANCE_SOURCES` citation against current input bytes, the live
    spec text, and (for `GIT_READ` keys) live repository state, and returns one string per key
    whose resolved value disagrees with what `summary` itself emits at that key. Empty means
    every key's provenance resolves to its emitted value."""
    inputs = load_summary_inputs(inputs_dir=inputs_dir)
    inputs_by_filename = {Path(entry["path"]).name: entry["record"] for entry in inputs.values()}

    if not SPEC_PATH.is_file():
        raise Demo0SummaryRefusedError(
            f"spec_source: {SPEC_SOURCE_UNPARSEABLE}: {SPEC_PATH} not found"
        )
    spec_text = SPEC_PATH.read_text(encoding="utf-8")

    identities = measure_repository_identities(
        hayes_repository_root=hayes_repository_root, ems_repository_root=ems_repository_root
    )
    live_counters = measure_counters(repository_root=hayes_repository_root)

    mismatches: list[str] = []
    for entry in KEY_PROVENANCE_SOURCES:
        key = entry["key"]
        emitted = _emitted_provenance_value(summary, key)
        if entry["source_kind"] == "GIT_READ":
            mismatch = _git_read_mismatch(
                key,
                emitted,
                identities=identities,
                live_counters=live_counters,
                hayes_repository_root=hayes_repository_root,
            )
            if mismatch is not None:
                mismatches.append(mismatch)
            continue
        resolved = resolve_provenance_value(
            entry, inputs=inputs_by_filename, spec_text=spec_text, summary=summary
        )
        if resolved != emitted:
            mismatches.append(key)
    return mismatches


# ---------------------------------------------------------------------------------------------
# J. The complete artifact.
# ---------------------------------------------------------------------------------------------


def build_summary(
    *, inputs_dir: Path, hayes_repository_root: Path, ems_repository_root: Path
) -> dict:
    """Assembles the full `demo_0_summary.json` record in its declared key order. Refuses --
    via `load_summary_inputs`, `control_id_integrity`, or a missing/unparseable spec -- rather
    than proceeding, if any required input, the matrix's own control IDs, or the spec text
    cannot be read as expected."""
    inputs = load_summary_inputs(inputs_dir=inputs_dir)
    authority_record = inputs["authority_record"]["record"]
    matrix = inputs["control_support_matrix"]["record"]
    execution_path = inputs["execution_path_reconciliation"]["record"]
    external_target = inputs["external_target_criteria"]["record"]
    reuse_matrix = inputs["component_reuse_matrix"]["record"]
    gap_matrix = inputs["runtime_gap_matrix"]["record"]

    identities = measure_repository_identities(
        hayes_repository_root=hayes_repository_root, ems_repository_root=ems_repository_root
    )

    if not SPEC_PATH.is_file():
        raise Demo0SummaryRefusedError(
            f"spec_source: {SPEC_SOURCE_UNPARSEABLE}: {SPEC_PATH} not found"
        )
    spec_text = SPEC_PATH.read_text(encoding="utf-8")
    next_gate = parse_next_gate(spec_text)
    next_specifications = [
        dict(item)
        for item in _sorted_unique(
            parse_next_specifications(spec_text), key=lambda item: item["ordinal"]
        )
    ]

    rows = matrix["rows"]
    control_id_integrity(rows)
    control_population_int = matrix["validation"]["DISCOVERED_CONTROL_COUNT"]
    control_population_str = derive_control_population(matrix)
    partition = derive_partition_lists(rows)
    human_review_ids = derive_human_review_control_ids(rows)
    machine_support_human_review_ids = derive_machine_support_human_review_control_ids(rows)
    reusable_components = derive_reusable_aa4_components(reuse_matrix["components"])
    runtime_gaps = derive_runtime_gaps_to_close(gap_matrix["gaps"])

    counters = measure_counters(repository_root=hayes_repository_root)
    counter_values = {name: counters[name]["value"] for name in COUNTER_NAMES}
    terminal = derive_terminal_status(
        control_population=control_population_str, counters=counter_values
    )

    gate_record = build_next_gate_record(gate=next_gate)
    ems_comparison = ems_identity_comparison(identities["ems"], authority_record["ems"])

    input_digests = _sorted_unique(
        (
            {"path": entry["path"], "sha256": entry["sha256"], "size_bytes": entry["size_bytes"]}
            for entry in inputs.values()
        ),
        key=lambda item: item["path"],
    )

    if terminal["BLOCKING_REASON"] is not None:
        terminal_precedence = {
            "ordinal": TERMINAL_BLOCKING_REASONS.index(terminal["BLOCKING_REASON"]),
            "reason": terminal["BLOCKING_REASON"],
        }
    else:
        terminal_precedence = {"ordinal": None, "reason": None}

    demo_eligible_count = matrix["derived_counts"]["demo_eligible_count"]
    machine_ready_count = matrix["derived_counts"]["machine_ready_count"]
    built_at_utc = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")

    summary: dict = {
        "schema_version": SCHEMA_VERSION,
        "demo_profile_status": terminal["DEMO_0_STATUS"],
        "ems_commit": identities["ems"]["commit"],
        "hayes_verify_commit": identities["hayes"]["commit"],
        "control_population": control_population_int,
        "machine_ready_count": machine_ready_count,
        "demo_eligible_count": demo_eligible_count,
        "demo_eligible_control_ids": partition["demo_eligible_control_ids"],
        "human_review_control_ids": human_review_ids,
        "unsupported_for_demo": partition["unsupported_for_demo"],
        "reusable_aa4_components": reusable_components,
        "runtime_gaps_to_close": runtime_gaps,
        "generic_cli_demo_ready": execution_path["generic_cli_demo_ready"],
        "external_target_class": external_target["external_target_class"],
        "next_specifications": next_specifications,
        "machine_support_human_review_control_ids": machine_support_human_review_ids,
        "hayes_verify_branch": identities["hayes"]["branch"],
        "ems_branch": identities["ems"]["branch"],
        "ems_latest_tag": identities["ems"]["latest_tag"],
        "ems_dirty_path_count": identities["ems"]["dirty_path_count_raw"],
        "DEMO_0_STATUS": terminal["DEMO_0_STATUS"],
        "BLOCKING_REASON": terminal["BLOCKING_REASON"],
        "CONTROL_POPULATION": control_population_str,
        "DEMO_ELIGIBLE_CONTROL_COUNT": demo_eligible_count,
        "RUNTIME_GAP_COUNT": len(runtime_gaps),
    }
    for name in COUNTER_NAMES:
        summary[name] = counter_values[name]
    summary["NEXT_GATE"] = next_gate

    list_valued_fields = {key: summary[key] for key in LIST_VALUED_SUMMARY_KEYS}
    figures = derive_figures(
        {
            "matrix_rows": rows,
            "spec_text": spec_text,
            "reuse_matrix": reuse_matrix,
            "gap_matrix": gap_matrix,
            "list_valued_summary_fields": list_valued_fields,
        }
    )
    key_provenance = [
        dict(source)
        for source in _sorted_unique(KEY_PROVENANCE_SOURCES, key=lambda source: source["key"])
    ]

    summary["next_gate_record"] = gate_record
    summary["reconciliation_evidence"] = {
        "built_at_utc": built_at_utc,
        "hayes_identity": dict(identities["hayes"]),
        "ems_identity": {
            "build_time": _ems_identity_for_evidence(identities["ems"]),
            "phase_fifteen_record": authority_record["ems"],
            "comparison": ems_comparison,
        },
        "input_digests": input_digests,
        "counter_evidence": _sorted_unique(
            [counters[name] for name in COUNTER_NAMES], key=lambda entry: entry["counter"]
        ),
        "partition_mapping": _partition_mapping_entries(rows),
        # `terminal_precedence` is a single object, never a list -- it is not routed through
        # `_sorted_unique` because there is nothing to sort.
        "terminal_precedence": terminal_precedence,
        "volatile_field_pointers": _sorted_unique(VOLATILE_FIELD_POINTERS),
        "key_provenance": key_provenance,
        "derived_figures": figures,
        "departures": [
            dict(departure) for departure in _sorted_unique(DEPARTURES, key=lambda d: d["key"])
        ],
    }
    return summary


# ---------------------------------------------------------------------------------------------
# J.1 The one pinned ordering rule (D19-25, plan 19-07). `ordering_violations` walks every array
# reachable from a built record, so a collection added later is covered the day it appears rather
# than the day a table entry is remembered for it.
# ---------------------------------------------------------------------------------------------

# The single ordering key priority: an object array's declared key is the first entry here
# present in EVERY element. Order matters -- it is the tie-break when more than one candidate key
# is present.
ORDERING_KEY_PRIORITY: Final[tuple[str, ...]] = (
    "control_id",
    "key",
    "counter",
    "field",
    "path",
    "item_id",
    "ordinal",
    "spec_item",
    "gap_number",
    "command",
)

NO_DECLARED_ORDERING_KEY: Final[str] = "NO_DECLARED_ORDERING_KEY"

_SCALAR_TYPES: Final[tuple[type, ...]] = (str, int, float, bool, type(None))


def _is_scalar(value: object) -> bool:
    return isinstance(value, _SCALAR_TYPES)


def _array_violation(items: list, path: str) -> str | None:
    """The one ordering rule applied to a single array `items` at `path`. Arrays of length 0 or 1
    are trivially ordered -- there is no adjacent pair to compare, regardless of element type
    (D19-25's `[]`/`[[]]` non-violation edge). Returns the violation reason, or `None`."""
    if len(items) <= 1:
        return None

    if all(_is_scalar(item) for item in items):
        try:
            ascending = all(items[index] < items[index + 1] for index in range(len(items) - 1))
        except TypeError:
            return "mixed-type array"
        return None if ascending else "scalar array is not strictly ascending"

    if all(isinstance(item, dict) for item in items):
        declared_key = next(
            (
                candidate
                for candidate in ORDERING_KEY_PRIORITY
                if all(candidate in item for item in items)
            ),
            None,
        )
        if declared_key is None:
            return NO_DECLARED_ORDERING_KEY
        keys = [item[declared_key] for item in items]
        try:
            ascending = all(keys[index] < keys[index + 1] for index in range(len(keys) - 1))
        except TypeError:
            return "mixed-type array"
        if ascending:
            return None
        return f"object array is not strictly ascending by {declared_key!r}"

    return "mixed-type array"


def ordering_violations(record: object) -> list[str]:
    """Recurses through every object and array reachable from `record`, returning
    `"<json-path>: <reason>"` for each array that fails `_array_violation`. Empty and single-
    element arrays are visited (their nested contents are still walked) but are never violations
    themselves."""
    violations: list[str] = []

    def _walk(node: object, path: str) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                _walk(value, f"{path}/{key}")
        elif isinstance(node, list):
            reason = _array_violation(node, path)
            if reason is not None:
                violations.append(f"{path}: {reason}")
            for index, item in enumerate(node):
                _walk(item, f"{path}/{index}")

    _walk(record, "$")
    return violations


# ---------------------------------------------------------------------------------------------
# K. Writer guards (D19-12, D19-13, T-19-04, D19-25): schema validation, cross-field
# re-derivation, the ruling-vocabulary sweep, and the ordering walker -- all four must be empty
# before a byte is written.
# ---------------------------------------------------------------------------------------------


def _semantic_contradictions(summary: dict) -> list[str]:
    """Re-derives values already present in `summary` from its own other fields and reports every
    disagreement -- never silently trusts a field that could have drifted from what produced it."""
    problems: list[str] = []

    if summary.get("demo_profile_status") != summary.get("DEMO_0_STATUS"):
        problems.append("demo_profile_status does not equal DEMO_0_STATUS")

    counter_values = {name: summary.get(name) for name in COUNTER_NAMES}
    try:
        recomputed = derive_terminal_status(
            control_population=summary.get("CONTROL_POPULATION"), counters=counter_values
        )
    except Demo0SummaryInvalidError as exc:
        problems.append(f"counters are not re-derivable by derive_terminal_status: {exc}")
        recomputed = None
    if recomputed is not None:
        if summary.get("DEMO_0_STATUS") != recomputed["DEMO_0_STATUS"]:
            problems.append(
                "DEMO_0_STATUS disagrees with derive_terminal_status re-applied to its own "
                "counters"
            )
        if summary.get("BLOCKING_REASON") != recomputed["BLOCKING_REASON"]:
            problems.append(
                "BLOCKING_REASON disagrees with derive_terminal_status re-applied to its own "
                "counters"
            )

    demo_eligible_ids = summary.get("demo_eligible_control_ids") or []
    if not (
        summary.get("DEMO_ELIGIBLE_CONTROL_COUNT")
        == summary.get("demo_eligible_count")
        == len(demo_eligible_ids)
    ):
        problems.append(
            "DEMO_ELIGIBLE_CONTROL_COUNT, demo_eligible_count and "
            "len(demo_eligible_control_ids) disagree"
        )

    runtime_gaps = summary.get("runtime_gaps_to_close") or []
    if summary.get("RUNTIME_GAP_COUNT") != len(runtime_gaps):
        problems.append("RUNTIME_GAP_COUNT does not equal len(runtime_gaps_to_close)")

    evidence = (summary.get("reconciliation_evidence") or {}).get("counter_evidence") or []
    evidence_by_name = {entry.get("counter"): entry.get("value") for entry in evidence}
    for name in COUNTER_NAMES:
        if summary.get(name) != evidence_by_name.get(name):
            problems.append(
                f"top-level counter {name!r} does not equal its counter_evidence value"
            )

    gate_record = summary.get("next_gate_record") or {}
    if summary.get("NEXT_GATE") != gate_record.get("gate"):
        problems.append("NEXT_GATE does not equal next_gate_record.gate")

    problems.extend(
        partition_integrity(
            {
                "demo_eligible_control_ids": demo_eligible_ids,
                "unsupported_for_demo": summary.get("unsupported_for_demo") or [],
                "human_review_control_ids": summary.get("human_review_control_ids") or [],
            },
            expected_ids=EXPECTED_CONTROL_IDS,
        )
    )

    return problems


# D19-12: the declared ruling vocabulary -- word-boundary, case-insensitive. A hit anywhere in the
# committed summary means a ruling was recorded, which this record must never carry.
RULING_VOCABULARY: Final[tuple[str, ...]] = (
    "approved",
    "approve",
    "rejected",
    "reject",
    "accepted",
    "accept",
    "ruled",
    "signed-off",
    "sign-off",
)
_RULING_TERM_PATTERNS: Final[dict[str, re.Pattern[str]]] = {
    term: re.compile(rf"\b{re.escape(term)}\b", re.IGNORECASE) for term in RULING_VOCABULARY
}


def ruling_vocabulary_hits(record: object) -> list[str]:
    """Walks every string leaf and every object key reachable from `record`, matching each
    against `RULING_VOCABULARY` case-insensitively with word boundaries. Returns one
    `"<json-path>: <term>"` entry per hit -- a fresh recursion, not a copy of any other module's
    walker, per this task's own instruction."""
    hits: list[str] = []

    def _check(text: str, path: str) -> None:
        for term in RULING_VOCABULARY:
            if _RULING_TERM_PATTERNS[term].search(text):
                hits.append(f"{path}: {term}")

    def _walk(node: object, path: str) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                if isinstance(key, str):
                    _check(key, f"{path}.<key:{key}>")
                _walk(value, f"{path}.{key}")
        elif isinstance(node, list):
            for index, value in enumerate(node):
                _walk(value, f"{path}[{index}]")
        elif isinstance(node, str):
            _check(node, path)

    _walk(record, "$")
    return hits


def write_summary(summary: dict, *, output_path: Path) -> None:
    """Runs, in order, schema validation against `SCHEMA_PATH`, `_semantic_contradictions`,
    `ruling_vocabulary_hits`, and `ordering_violations`. Writes only when all four are empty --
    atomic `.tmp` write plus `os.replace`, unlink on failure, this module family's standard writer
    shape."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    schema_errors = sorted(validator.iter_errors(summary), key=lambda error: list(error.path))
    if schema_errors:
        first = schema_errors[0]
        raise Demo0SummaryInvalidError(f"{first.json_path}: {first.message}")

    contradictions = _semantic_contradictions(summary)
    if contradictions:
        raise Demo0SummaryInvalidError(contradictions[0])

    hits = ruling_vocabulary_hits(summary)
    if hits:
        raise Demo0SummaryInvalidError(f"ruling vocabulary detected: {hits[0]}")

    ordering_problems = ordering_violations(summary)
    if ordering_problems:
        raise Demo0SummaryInvalidError(f"ordering violation: {ordering_problems[0]}")

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="\n") as handle:
            json.dump(summary, handle, indent=2, sort_keys=False, ensure_ascii=False)
            handle.write("\n")
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise


# ---------------------------------------------------------------------------------------------
# CLI entry point.
# ---------------------------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    """Builds and writes the summary artifact. Returns `EXIT_SUMMARY_REFUSED` (6) if a required
    input, the spec, or a repository identity cannot be read as expected,
    `EXIT_SUMMARY_INVALID` (3) if the built record fails its own checks, else 0. Reproduction
    (never a bare `python`, T-1-28) is always via
    `./.venv/Scripts/python.exe -m hayes_verify.demo0_summary`."""
    parser = argparse.ArgumentParser(
        description="Build the DEMO-0 summary artifact (OUT-03, OUT-04, AUTH-01)."
    )
    parser.add_argument(
        "--inputs-dir", default=None, help="Directory holding the seven input artifacts."
    )
    parser.add_argument("--output", default=None, help="Summary output path.")
    parser.add_argument(
        "--ems-repository-root", default=None, help="Path to the sibling ems repository."
    )
    args = parser.parse_args(argv)

    inputs_dir = Path(args.inputs_dir) if args.inputs_dir is not None else DEFAULT_INPUTS_DIR
    output_path = Path(args.output) if args.output is not None else DEFAULT_OUTPUT_PATH
    ems_repository_root = (
        Path(args.ems_repository_root)
        if args.ems_repository_root is not None
        else DEFAULT_EMS_REPOSITORY_ROOT
    )

    try:
        summary = build_summary(
            inputs_dir=inputs_dir,
            hayes_repository_root=_REPOSITORY_ROOT,
            ems_repository_root=ems_repository_root,
        )
    except Demo0SummaryRefusedError as exc:
        print(f"Demo0SummaryRefusedError: {exc}", file=sys.stderr)
        return EXIT_SUMMARY_REFUSED
    try:
        write_summary(summary, output_path=output_path)
    except Demo0SummaryInvalidError as exc:
        print(f"Demo0SummaryInvalidError: {exc}", file=sys.stderr)
        return EXIT_SUMMARY_INVALID
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
