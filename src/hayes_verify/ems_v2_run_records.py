"""
src/hayes_verify/ems_v2_run_records.py -- the EMS 2.0.3 run records builder (plan 62-03, WBLD-01).

It turns the v6.4 reader's decisions for the selected controls into the closed 8-key applicability
record the byte-pinned Gate 1 already accepts. Every record carries the stamp EMS_AUTHORITY
(D62-01) and cites the 2.0.3 triple: the EMS commit, the v2 authority path and the blob, the blob
taken from the reader's `authority_blob` and refused unless it equals the pinned literal. A
decision whose result is APPLICABLE becomes applicability APPLICABLE with code RESOLVED_APPLICABLE;
no code is assigned to any other result, and a selected decision that is not APPLICABLE refuses the
whole build (D62-02). `resolution_basis` holds exactly the decision state and the resolution
condition from the reader's Decision, and the two `ems_*` fields are copied from the 2.0.3 control
entry, read through the reader's public `parse_inputs` (D62-04).

The core is pure over the reader's output: no git, no process, no environment, no network. Only
`write_staged` touches the filesystem, through pathlib, and only after the whole build succeeded;
it writes a sibling temporary file and moves it over the staged file with `Path.replace`.
On any problem the whole build is refused with every problem listed, and nothing is written. The
control ids are a parameter; this module names no consumer of its output. It rules on nothing.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from pathlib import Path
from typing import Final

from hayes_verify.ems_v2_decision_reader import (
    Decision,
    DecisionRead,
    ReaderInputs,
    load_inputs,
    parse_inputs,
    read_decisions,
)

EMS_COMMIT: Final[str] = "1544dc19ba235d732c832d1651895550ed5a265d"
AUTHORITY_PATH_IN_EMS: Final[str] = "registry/archive_assessment_applicability_authority_v2.json"
EXPECTED_BLOB: Final[str] = "e8637ed0aa94f616be1edcb96edb65a4d5a6843e"
STAMP: Final[str] = "EMS_AUTHORITY"
APPLICABLE: Final[str] = "APPLICABLE"
RESOLVED_CODE: Final[str] = "RESOLVED_APPLICABLE"
BASIS_KEYS: Final[tuple[str, ...]] = ("decision_state", "resolution_condition")
STAGED_PATH: Final[str] = "docs/ems_v2/ems_v2_run_records_2_0_3.json"
COPIED_FIELDS: Final[tuple[tuple[str, str], ...]] = (
    ("ems_unresolved_reason", "unresolved_reason"),
    ("ems_required_non_repository_authority", "required_non_repository_authority"),
)


class RunRecordsRefusal(ValueError):
    """The build is refused; `problems` lists every problem found (D62-02)."""

    def __init__(self, problems: list[str] | tuple[str, ...]) -> None:
        super().__init__("; ".join(problems))
        self.problems: tuple[str, ...] = tuple(problems)


def _selection_problems(
    read: DecisionRead,
    controls: Mapping[str, Mapping[str, object]],
    control_ids: tuple[str, ...],
) -> list[str]:
    """No id selected; an id selected more than once; an id with no decision or more than one
    decision; an id with no control entry."""
    problems: list[str] = []
    if not control_ids:
        problems.append("no control id is selected")
    counts: dict[str, int] = {}
    for control_id in control_ids:
        counts[control_id] = counts.get(control_id, 0) + 1
    for control_id, count in counts.items():
        if count > 1:
            problems.append(f"{control_id}: selected more than once")
    found: dict[str, int] = {}
    for decision in read.decisions:
        found[decision.control_id] = found.get(decision.control_id, 0) + 1
    for control_id in counts:
        if found.get(control_id, 0) == 0:
            problems.append(f"{control_id}: no decision")
        elif found[control_id] > 1:
            problems.append(f"{control_id}: more than one decision")
        if control_id not in controls:
            problems.append(f"{control_id}: no control entry")
    return problems


def _blob_problems(read: DecisionRead) -> list[str]:
    """The cited blob is the reader's `authority_blob`, and it must be the pinned literal."""
    if read.authority_blob != EXPECTED_BLOB:
        return [f"authority blob {read.authority_blob!a} is not {EXPECTED_BLOB}"]
    return []


def _non_applicable_problems(
    decisions: Mapping[str, Decision], control_ids: tuple[str, ...]
) -> list[str]:
    """D62-02: one problem per selected id whose decision result is not APPLICABLE."""
    return [
        f"{control_id}: decision result {decisions[control_id].result!a} is not APPLICABLE"
        for control_id in dict.fromkeys(control_ids)
        if control_id in decisions and decisions[control_id].result != APPLICABLE
    ]


def _copied_field_problems(
    controls: Mapping[str, Mapping[str, object]], control_ids: tuple[str, ...]
) -> list[str]:
    """D62-04: each copied field of a selected control entry is a non-empty str."""
    problems: list[str] = []
    for control_id in dict.fromkeys(control_ids):
        entry = controls.get(control_id)
        if entry is None:
            continue
        for _name, field in COPIED_FIELDS:
            value = entry.get(field)
            if not isinstance(value, str) or value == "":
                problems.append(f"{control_id}: {field} is not a non-empty str")
    return problems


def translate(
    read: DecisionRead,
    controls: Mapping[str, Mapping[str, object]],
    control_ids: tuple[str, ...],
) -> dict[str, dict[str, object]]:
    """The records keyed by id in `control_ids` order; refused whole on any problem."""
    decisions: dict[str, Decision] = {}
    for decision in read.decisions:
        decisions.setdefault(decision.control_id, decision)
    problems = (
        _selection_problems(read, controls, control_ids)
        + _blob_problems(read)
        + _non_applicable_problems(decisions, control_ids)
        + _copied_field_problems(controls, control_ids)
    )
    if problems:
        raise RunRecordsRefusal(problems)
    records: dict[str, dict[str, object]] = {}
    for control_id in control_ids:
        decision = decisions[control_id]
        entry = controls[control_id]
        record: dict[str, object] = {
            "applicability": APPLICABLE,
            "applicability_rule_citations": [
                {
                    "blob": read.authority_blob,
                    "ems_commit": EMS_COMMIT,
                    "path": AUTHORITY_PATH_IN_EMS,
                }
            ],
            "applicability_source": STAMP,
            "code": RESOLVED_CODE,
            "control_id": control_id,
            "resolution_basis": {
                "decision_state": decision.decision_state,
                "resolution_condition": decision.resolution_condition,
            },
        }
        for name, field in COPIED_FIELDS:
            record[name] = entry[field]
        records[control_id] = record
    return records


def canonical_bytes(records: object) -> bytes:
    """`json.dumps(indent=2, sort_keys=True)` plus one LF, as UTF-8."""
    return (json.dumps(records, indent=2, sort_keys=True) + "\n").encode("utf-8")


def build_records_bytes(inputs: ReaderInputs, control_ids: tuple[str, ...]) -> bytes:
    """The reader's decisions (its own refusal on any DR rule), then the control entries from one
    parse, then the records as canonical bytes."""
    read = read_decisions(inputs)
    parsed, parse_problems = parse_inputs(inputs)
    if parse_problems or parsed is None:
        raise RunRecordsRefusal(list(parse_problems) or ["the inputs did not parse"])
    controls: dict[str, Mapping[str, object]] = {}
    problems: list[str] = []
    for entry in parsed.doc["controls"]:
        control_id = entry["control_id"]
        if control_id in controls:
            problems.append(f"{control_id}: more than one control entry")
        controls[control_id] = entry
    if problems:
        raise RunRecordsRefusal(problems)
    return canonical_bytes(translate(read, controls, control_ids))


def write_staged(repo_root: Path, control_ids: tuple[str, ...]) -> bytes:
    """Build the whole file first, then write it to a sibling temporary file and move that over
    `STAGED_PATH` under `repo_root`, so a failed write never leaves a truncated staged file."""
    data = build_records_bytes(load_inputs(repo_root), control_ids)
    target = repo_root / STAGED_PATH
    tmp = target.with_name(target.name + ".tmp")
    tmp.write_bytes(data)
    tmp.replace(target)
    return data
