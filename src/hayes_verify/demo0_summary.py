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

Reproduction command (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m hayes_verify.demo0_summary
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator

from hayes_verify.demo0_control_support_matrix import (
    HUMAN_REVIEW_REQUIRED,
    MACHINE_READY,
    MACHINE_SUPPORT_STATES,
)
from hayes_verify.demo0_execution_path_reconciliation import (
    BASELINE_COMMIT,
    BYTE_IDENTICAL,
    EVALUATE_CLOSURE_PATHS,
    EVALUATOR_CODE_MANIFEST_PATH,
    SPEC_PATH,
    check_evaluator_code_manifest,
    compare_tracked_closure_to_baseline,
)
from hayes_verify.demo0_git_reader import (
    RECORDED_EMS_PIN,
    resolve_branch,
    resolve_head_commit,
    resolve_repository_identity,
)
from hayes_verify.demo0_population_gate import EXPECTED_CONTROL_COUNT, EXPECTED_CONTROL_IDS
from hayes_verify.demo0_runtime_gap_matrix import GAP_STATUSES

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

# D19-28: the three control-ID integrity refusal reasons, checked in this order by
# `control_id_integrity` -- repeated ids first, then ids outside the population, then ids the
# population expects but the rows do not carry.
CONTROL_ID_DUPLICATED: Final[str] = "CONTROL_ID_DUPLICATED"
CONTROL_ID_UNKNOWN: Final[str] = "CONTROL_ID_UNKNOWN"
CONTROL_ID_NOT_COVERED: Final[str] = "CONTROL_ID_NOT_COVERED"

# D19-31/D19-34: a row whose (machine_support_state, demo_eligible) pair maps to the
# state-to-list mapping's contradiction sentinel.
INPUT_SEMANTICALLY_CONTRADICTORY: Final[str] = "INPUT_SEMANTICALLY_CONTRADICTORY"


def load_summary_inputs(*, inputs_dir: Path) -> dict:
    """Reads each of `REQUIRED_INPUTS` in declared order, refusing -- never backfilling -- on a
    missing file (`INPUT_MISSING`) or bytes that do not decode and parse to a JSON object
    (`INPUT_UNPARSEABLE`, D19-15). Returns `{input_name: {"record", "path", "sha256",
    "size_bytes"}}`, `path` repository-relative."""
    inputs_dir = Path(inputs_dir)
    result: dict[str, dict] = {}
    for input_name, filename in REQUIRED_INPUTS:
        path = inputs_dir / filename
        if not path.is_file():
            raise Demo0SummaryRefusedError(f"{input_name}: {INPUT_MISSING}: {path}")
        data = path.read_bytes()
        try:
            record = json.loads(data.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise Demo0SummaryRefusedError(
                f"{input_name}: {INPUT_UNPARSEABLE}: {exc}"
            ) from exc
        if not isinstance(record, dict):
            raise Demo0SummaryRefusedError(
                f"{input_name}: {INPUT_UNPARSEABLE}: top-level JSON value is not an object"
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
    ever happens."""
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
    `HUMAN_REVIEW_REQUIRED`, sorted ascending."""
    return sorted(
        row["control_id"] for row in rows if row["requires_human_review"] == HUMAN_REVIEW_REQUIRED
    )


def derive_machine_support_human_review_control_ids(rows: list[dict]) -> list[str]:
    """D19-35: rows whose `machine_support_state` equals `HUMAN_REVIEW_REQUIRED`, sorted
    ascending -- the machine-support projection, distinct from the section 12 field above."""
    return sorted(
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
        "demo_eligible_control_ids": sorted(demo_eligible_ids),
        "unsupported_for_demo": sorted(unsupported_ids),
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
            "list": sorted(ids),
        }
        for (state, eligible), ids in buckets.items()
    ]
    entries.sort(key=lambda entry: entry["key"])
    return entries


REUSABLE_AA4_CLASSIFICATIONS: Final[frozenset[str]] = frozenset({"REUSE_AS_IS", "GENERALIZE"})


def derive_reusable_aa4_components(components: list[dict]) -> list[dict]:
    """Components whose `classification` is in `REUSABLE_AA4_CLASSIFICATIONS`, projected to
    `{"spec_item", "spec_phrase", "classification"}`, sorted by `spec_item`."""
    filtered = [
        {
            "spec_item": component["spec_item"],
            "spec_phrase": component["spec_phrase"],
            "classification": component["classification"],
        }
        for component in components
        if component["classification"] in REUSABLE_AA4_CLASSIFICATIONS
    ]
    filtered.sort(key=lambda item: item["spec_item"])
    return filtered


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
    `{"gap_number", "phrase", "status"}`, sorted by `gap_number`. Raises
    `Demo0SummaryInvalidError` -- never silently drops it -- on a status outside the mapping."""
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
    filtered.sort(key=lambda item: item["gap_number"])
    return filtered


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
        "enforcing_checks": [_TRACKED_CLOSURE_ENFORCING_TEST],
        "commands": [
            {"command": _MANIFEST_CHECK_COMMAND, "measured_status": manifest_check["status"]}
        ],
        "limitation": None,
        "reason": None,
    }


def measure_counters(*, repository_root: Path) -> dict[str, dict]:
    """`SOURCE_CONTROL_SEMANTICS_CHANGED`'s rung-1 measurement plus, for the other four counters,
    `UNRESOLVED` at rung 3 with no enforcing checks or commands -- D15-11's honest record of a
    counter with no audited evidence yet, not a stub (plan `19-02` fills these rungs)."""
    counters: dict[str, dict] = {
        "SOURCE_CONTROL_SEMANTICS_CHANGED": measure_source_control_semantics_changed(
            repository_root=repository_root
        )
    }
    for name in COUNTER_NAMES:
        if name in counters:
            continue
        counters[name] = {
            "counter": name,
            "value": COUNTER_UNRESOLVED,
            "rung": 3,
            "enforcing_checks": [],
            "commands": [],
            "limitation": None,
            "reason": COUNTER_EVIDENCE_NOT_YET_AUDITED,
        }
    return counters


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
    is prepared, never that a review was performed."""
    return {
        "gate": gate,
        "gate_state": GATE_STATE_REACHED_NOT_PERFORMED,
        "performable_by": GATE_PERFORMABLE_BY_HUMAN_REVIEWER_ONLY,
        "RECOMMENDATION_PREPARED": {
            "label": RECOMMENDATION_PREPARED_LABEL,
            "review_items": [dict(item) for item in PREPARED_REVIEW_ITEMS],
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


# ---------------------------------------------------------------------------------------------
# I. The complete artifact.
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
    next_specifications = [dict(item) for item in parse_next_specifications(spec_text)]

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

    input_digests = sorted(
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
        "counter_evidence": [counters[name] for name in sorted(COUNTER_NAMES)],
        "partition_mapping": _partition_mapping_entries(rows),
        "terminal_precedence": terminal_precedence,
        "volatile_field_pointers": sorted(VOLATILE_FIELD_POINTERS),
        "departures": [],
    }
    return summary


# ---------------------------------------------------------------------------------------------
# K. Writer guards (D19-12, D19-13, T-19-04): schema validation, cross-field re-derivation, and
# the ruling-vocabulary sweep -- all three must be empty before a byte is written.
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
    """Runs, in order, schema validation against `SCHEMA_PATH`, `_semantic_contradictions`, and
    `ruling_vocabulary_hits`. Writes only when all three are empty -- atomic `.tmp` write plus
    `os.replace`, unlink on failure, this module family's standard writer shape."""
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
