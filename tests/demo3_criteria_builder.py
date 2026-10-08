"""D36-05 stage 4 ruled-criteria record builder (36-09): not a test file.

Builds the closed JSON record of the developer's D36-01 ruling from the checkpoint record's bytes at
its ruling commit, and the schema that closes it. Every question, label and note is transcribed
verbatim from the checkpoint record; nothing is inferred, and free text is never mapped onto an
option. The builder refuses a checkpoint that has not been performed. The record's `criteria`
object is the evaluators' criteria argument (36-01 contract) for the 16 asked controls.

Writer (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe <scratch script calling write_outputs>
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Final

import demo3_criteria_gate as g
import demo3_schema_checks as checks

from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo3_control_evaluators as ev
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

REPO_ROOT: Final[Path] = g.REPO_ROOT
RECORD_RELATIVE_PATH: Final[str] = "docs/demo3/CRITERIA_RULING_RECORD.json"
SCHEMA_RELATIVE_PATH: Final[str] = "docs/demo3/CRITERIA_RULING_RECORD.schema.json"
RECORD_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"
SCHEMA_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "CRITERIA_RULING_RECORD.schema.json"
SCHEMA_ID: Final[str] = "https://hayes-verify.example/demo3/criteria_ruling.schema.json"

SELECTION_KINDS: Final[tuple[str, ...]] = (
    "OFFERED_OPTION",
    "NOT_RULING_NOW",
    "OTHER_FREE_TEXT",
    "ASKED_UNANSWERED",
    "NOT_ASKED",
)

RECORD_STATEMENT: Final[str] = (
    "Built by code from the D36-01 checkpoint record at its ruling commit. Every question, label "
    "and note is transcribed verbatim; nothing is inferred, and free text is never mapped onto an "
    "option."
)

NOT_YET_ASKED: Final[str] = "NOT YET ASKED"
NOT_YET_RULED: Final[str] = "NOT YET RULED"
OTHER_LABEL: Final[str] = "Other"
NOTES_NONE: Final[str] = "none"


class CheckpointNotPerformedError(ValueError):
    """The checkpoint record carries no ruling; nothing may be built from it."""


class CheckpointMalformedError(ValueError):
    """The checkpoint record is performed but an item does not parse against the pinned grammar."""


def _item_entry(text: str, item: str, selected: str | None) -> dict:
    question = g.asked_question(text, item)
    labels = g.offered_labels(text, item)
    notes = g.free_text_notes(text, item)
    if question is None:
        return {
            "item_id": item,
            "selection_kind": "NOT_ASKED",
            "question_as_asked": NOT_YET_ASKED,
            "options_offered": [],
            "option_selected_verbatim": NOT_YET_RULED,
            "free_text_notes_verbatim": NOT_YET_RULED,
            "ruled_value": ev.NOT_RULED,
        }
    if selected is None:
        kind, shown, notes_text = "ASKED_UNANSWERED", NOT_YET_RULED, NOT_YET_RULED
    else:
        notes_text = NOTES_NONE if notes is None else notes
        shown = selected
        if selected == OTHER_LABEL:
            kind = "OTHER_FREE_TEXT"
        elif selected == g.NOT_RULING_NOW:
            kind = "NOT_RULING_NOW"
        else:
            kind = "OFFERED_OPTION"
    value = g.LABEL_TO_VALUE[item][shown] if kind == "OFFERED_OPTION" else ev.NOT_RULED
    return {
        "item_id": item,
        "selection_kind": kind,
        "question_as_asked": question,
        "options_offered": list(labels or ()),
        "option_selected_verbatim": shown,
        "free_text_notes_verbatim": notes_text,
        "ruled_value": value,
    }


def _notes_beside_selection_problems(text: str, selections: dict) -> list[str]:
    """Items whose selection is not Other yet whose notes line is not exactly the no-notes line."""
    no_notes = g._NOTES_LABEL + NOTES_NONE
    bodies = g._item_bodies(text)
    problems: list[str] = []
    for item in g.ITEM_IDS:
        selected = selections[item]
        if selected is None or selected == OTHER_LABEL:
            continue
        if g._body_lines(bodies[item])[1] != no_notes:
            problems.append(f"{item}: free-text notes beside a selection other than Other")
    return problems


def build_criteria_record(
    checkpoint_text: str,
    *,
    ruling_commit: str,
    checkpoint_sha256: str,
    design_record_sha256: str,
    packet_sha256: str,
    packet_commit: str,
    rows: list,
) -> dict:
    if g.checkpoint_state(checkpoint_text) == "NOT_PERFORMED":
        raise CheckpointNotPerformedError("the checkpoint carries no ruling; nothing is built")
    problems = g.asked_item_problems(checkpoint_text)
    if problems:
        raise CheckpointMalformedError("; ".join(problems))
    selections = g.ruled_selection(checkpoint_text)
    beside = _notes_beside_selection_problems(checkpoint_text, selections)
    if beside:
        raise CheckpointMalformedError("; ".join(beside))
    items = [_item_entry(checkpoint_text, item, selections[item]) for item in g.ITEM_IDS]
    values = {entry["item_id"]: entry["ruled_value"] for entry in items}
    return {
        "record_kind": "DEMO3_CRITERIA_RULING_RECORD",
        "schema_version": "1",
        "statement": RECORD_STATEMENT,
        "checkpoint": {
            "path": g.CHECKPOINT_RELATIVE_PATH,
            "ruling_commit": ruling_commit,
            "sha256_at_ruling_commit": checkpoint_sha256,
        },
        "design_record": {"path": g.DESIGN_RECORD_RELATIVE_PATH, "sha256": design_record_sha256},
        "review_packet": {
            "path": g.PACKET_RELATIVE_PATH,
            "sha256": packet_sha256,
            "commit": packet_commit,
        },
        "items": items,
        "criteria": g.criteria_from_values(values, rows),
        "ruled_items": [item for item in g.ITEM_IDS if values[item] != ev.NOT_RULED],
        "open_items": [item for item in g.ITEM_IDS if values[item] == ev.NOT_RULED],
    }


def blob_bytes_at(commit: str, relative: str) -> bytes:
    """The bytes of `relative` at `commit`, read only through the pure-Python git reader."""
    blob = blob_at_commit(commit, relative, repository_root=REPO_ROOT)
    if blob is None:
        raise ValueError(f"{relative} does not resolve to a blob at {commit}")
    return reader.read_blob_bytes(blob, repository_root=REPO_ROOT)


def build_from_commits(*, ruling_commit: str, packet_commit: str) -> dict:
    """The record, built from the checkpoint and packet blobs at the two named commits."""
    if g.file_sha256() != g.FROZEN_DESIGN_RECORD_SHA256:
        raise ValueError("the design record does not hash to its frozen digest")
    raw = blob_bytes_at(ruling_commit, g.CHECKPOINT_RELATIVE_PATH)
    packet = blob_bytes_at(packet_commit, g.PACKET_RELATIVE_PATH)
    return build_criteria_record(
        raw.decode("utf-8"),
        ruling_commit=ruling_commit,
        checkpoint_sha256=hashlib.sha256(raw).hexdigest(),
        design_record_sha256=g.FROZEN_DESIGN_RECORD_SHA256,
        packet_sha256=hashlib.sha256(packet).hexdigest(),
        packet_commit=packet_commit,
        rows=g.load_design_record()["rows"],
    )


def load_ruled_criteria() -> dict:
    """The committed record's `criteria` object (driver-layer loader; src reads no file)."""
    return dict(json.loads(RECORD_PATH.read_bytes())["criteria"])


def _item_values(item: str) -> list:
    if item in g.CRITERION_ITEMS:
        return list(ev.CRITERION_DECISIONS)
    return [*g.offered_values(item), ev.NOT_RULED]


def _shape(kind: str, selected: str, notes: dict | str, value: object) -> dict:
    """One admitted item shape (CR36-W2): const properties only, so no walker sees a new node."""
    return {
        "properties": {
            "selection_kind": {"const": kind},
            "option_selected_verbatim": {"const": selected},
            "free_text_notes_verbatim": {"const": notes} if isinstance(notes, str) else notes,
            "ruled_value": {"const": value},
        }
    }


def _item_shapes(item: str) -> list[dict]:
    labels = list(g.OFFERED_OPTIONS[item])
    shapes = [
        _shape("NOT_ASKED", NOT_YET_RULED, NOT_YET_RULED, ev.NOT_RULED),
        _shape("ASKED_UNANSWERED", NOT_YET_RULED, NOT_YET_RULED, ev.NOT_RULED),
        _shape("NOT_RULING_NOW", g.NOT_RULING_NOW, NOTES_NONE, ev.NOT_RULED),
        _shape("OTHER_FREE_TEXT", OTHER_LABEL, {}, ev.NOT_RULED),
    ]
    for label in labels:
        if label != g.NOT_RULING_NOW:
            value = g.LABEL_TO_VALUE[item][label]
            shapes.append(_shape("OFFERED_OPTION", label, NOTES_NONE, value))
    return shapes


def _item_schema(item: str) -> dict:
    labels = list(g.OFFERED_OPTIONS[item])
    return {
        "if": {"properties": {"selection_kind": {"const": "NOT_ASKED"}}},
        "then": {
            "properties": {
                "question_as_asked": {"const": NOT_YET_ASKED},
                "options_offered": {"const": []},
            }
        },
        "else": {
            "properties": {
                "question_as_asked": {"const": g.QUESTIONS[item]},
                "options_offered": {"const": labels},
            }
        },
        "oneOf": _item_shapes(item),
        "additionalProperties": False,
        "properties": {
            "item_id": {"const": item, "type": "string"},
            "free_text_notes_verbatim": {"pattern": checks.STRUCTURAL_PATTERN, "type": "string"},
            "option_selected_verbatim": {
                "enum": [NOT_YET_RULED, *labels, OTHER_LABEL],
                "type": "string",
            },
            "options_offered": {"enum": [[], labels], "type": "array"},
            "question_as_asked": {"enum": [NOT_YET_ASKED, g.QUESTIONS[item]], "type": "string"},
            "ruled_value": {"enum": _item_values(item)},
            "selection_kind": {"enum": list(SELECTION_KINDS), "type": "string"},
        },
        "required": [
            "item_id",
            "free_text_notes_verbatim",
            "option_selected_verbatim",
            "options_offered",
            "question_as_asked",
            "ruled_value",
            "selection_kind",
        ],
        "type": "object",
    }


def _sha_node(pattern: str) -> dict:
    return {"pattern": pattern, "type": "string"}


def _path_object(relative: str, extra: dict) -> dict:
    properties = {"path": {"const": relative, "type": "string"}, **extra}
    return {
        "additionalProperties": False,
        "properties": properties,
        "required": sorted(properties),
        "type": "object",
    }


def _criterion_schema(control_id: str, row: dict) -> dict:
    value_nodes = {
        value_id: {"enum": _item_values(item)}
        for item in g.value_items_of(control_id)
        for value_id in [g.ITEM_TARGETS[item][1]]
    }
    ruled_values = {
        "additionalProperties": False,
        "properties": value_nodes,
        "required": sorted(value_nodes),
        "type": "object",
    }
    proposal = row["proposal"]
    properties = {
        "comparison_kind": {"const": proposal["comparison_kind"], "type": "string"},
        "decision": {"enum": list(ev.CRITERION_DECISIONS), "type": "string"},
        "expected": {"const": proposal["expected"], "type": "string"},
        "ruled_values": ruled_values,
    }
    return {
        "additionalProperties": False,
        "properties": properties,
        "required": sorted(properties),
        "type": "object",
    }


def _coupling(item: str, value: object) -> dict:
    """One alternative of the root coupling: the item, its criterion and its listing agree."""
    if item in g.CRITERION_ITEMS:
        criterion = {"decision": {"const": value}}
    else:
        criterion = {"ruled_values": {"properties": {g.ITEM_TARGETS[item][1]: {"const": value}}}}
    unruled = value == ev.NOT_RULED
    listed = {"contains": {"const": item}}
    return {
        "properties": {
            "items": {
                "items": {
                    "if": {"properties": {"item_id": {"const": item}}},
                    "then": {"properties": {"ruled_value": {"const": value}}},
                }
            },
            "criteria": {"properties": {g.control_of(item): {"properties": criterion}}},
            "open_items": listed if unruled else {"not": listed},
            "ruled_items": {"not": listed} if unruled else listed,
        }
    }


def build_criteria_schema() -> dict:
    commit, digest = _sha_node(r"^[0-9a-f]{40}$"), _sha_node(r"^[0-9a-f]{64}$")
    item_enum = {"enum": list(g.ITEM_IDS), "type": "string"}
    items_array = {"items": item_enum, "type": "array", "uniqueItems": True}
    by_control = {row["control_id"]: row for row in g.load_design_record()["rows"]}
    criteria_properties = {
        control_id: _criterion_schema(control_id, by_control[control_id])
        for control_id in g.ASKED_CONTROLS
    }
    properties = {
        "checkpoint": _path_object(
            g.CHECKPOINT_RELATIVE_PATH,
            {"ruling_commit": commit, "sha256_at_ruling_commit": digest},
        ),
        "criteria": {
            "additionalProperties": False,
            "properties": criteria_properties,
            "required": sorted(criteria_properties),
            "type": "object",
        },
        "design_record": _path_object(g.DESIGN_RECORD_RELATIVE_PATH, {"sha256": digest}),
        "items": {
            "items": False,
            "maxItems": len(g.ITEM_IDS),
            "minItems": len(g.ITEM_IDS),
            "prefixItems": [_item_schema(item) for item in g.ITEM_IDS],
            "type": "array",
        },
        "open_items": items_array,
        "record_kind": {"const": "DEMO3_CRITERIA_RULING_RECORD", "type": "string"},
        "review_packet": _path_object(g.PACKET_RELATIVE_PATH, {"commit": commit, "sha256": digest}),
        "ruled_items": items_array,
        "schema_version": {"const": "1", "type": "string"},
        "statement": {"const": RECORD_STATEMENT, "type": "string"},
    }
    coupling = [
        {"anyOf": [_coupling(item, value) for value in _item_values(item)]}
        for item in g.ITEM_IDS
    ]
    return {
        "$id": SCHEMA_ID,
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "allOf": coupling,
        "additionalProperties": False,
        "properties": properties,
        "required": sorted(properties),
        "type": "object",
    }


def write_outputs(*, ruling_commit: str, packet_commit: str) -> None:
    """Write the record and its schema as LF-only UTF-8 bytes (S6)."""
    record = build_from_commits(ruling_commit=ruling_commit, packet_commit=packet_commit)
    g.write_lf(RECORD_PATH, checks.canonical_text(record))
    g.write_lf(SCHEMA_PATH, checks.canonical_text(build_criteria_schema()))
