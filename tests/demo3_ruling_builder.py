"""DESIGN-03 ruling-record builder (34-07): not a test file.

Builds the closed JSON ruling record from the checkpoint record's bytes at its ruling commit and
the schema that closes it. Every question, label and note is transcribed verbatim from the
checkpoint record; nothing is inferred, and free text is never mapped onto an option (D34-11,
D34-20). The builder refuses a checkpoint that has not been performed.

Writer (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe <scratch script calling write_outputs>
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Final

import demo3_design_gate as g
import demo3_schema_checks as checks

from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo3_support_derivation as d
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

REPO_ROOT: Final[Path] = g.REPO_ROOT
RECORD_RELATIVE_PATH: Final[str] = "docs/demo3/DESIGN_RULING_RECORD.json"
SCHEMA_RELATIVE_PATH: Final[str] = "docs/demo3/DESIGN_RULING_RECORD.schema.json"
RECORD_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "DESIGN_RULING_RECORD.json"
SCHEMA_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "DESIGN_RULING_RECORD.schema.json"
PACKET_RELATIVE_PATH: Final[str] = (
    ".planning/phases/34-per-control-evidence-design-w1-request-blocking-design-rulin/"
    "34-REVIEW-PACKET.md"
)
SCHEMA_ID: Final[str] = "https://hayes-verify.example/demo3/design_ruling.schema.json"

SELECTION_KINDS: Final[tuple[str, ...]] = (
    "OFFERED_OPTION",
    "NOT_RULING_NOW",
    "OTHER_FREE_TEXT",
    "ASKED_UNANSWERED",
    "NOT_ASKED",
)

RECORD_STATEMENT: Final[str] = (
    "Built by code from the checkpoint record at its ruling commit. Every question, label and "
    "note is transcribed verbatim; nothing is inferred, and free text is never mapped onto an "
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
    asked = question is not None
    if not asked:
        return {
            "fork_id": item,
            "selection_kind": "NOT_ASKED",
            "question_as_asked": NOT_YET_ASKED,
            "options_offered": [],
            "option_selected_verbatim": NOT_YET_RULED,
            "free_text_notes_verbatim": NOT_YET_RULED,
            "fork_value": d.NOT_RULED,
        }
    offered = list(labels or ())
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
    value = d.NOT_RULED
    if kind == "OFFERED_OPTION":
        value = g.LABEL_TO_FORK_VALUE[item][shown]
    return {
        "fork_id": item,
        "selection_kind": kind,
        "question_as_asked": question,
        "options_offered": offered,
        "option_selected_verbatim": shown,
        "free_text_notes_verbatim": notes_text,
        "fork_value": value,
    }


def build_ruling_record(
    checkpoint_text: str,
    *,
    ruling_commit: str,
    checkpoint_sha256: str,
    design_record_sha256: str,
    packet_sha256: str,
    packet_commit: str,
) -> dict:
    if g.checkpoint_state(checkpoint_text) == "NOT_PERFORMED":
        raise CheckpointNotPerformedError("the checkpoint carries no ruling; nothing is built")
    problems = g.asked_item_problems(checkpoint_text)
    if problems:
        raise CheckpointMalformedError("; ".join(problems))
    selections = g.ruled_selection(checkpoint_text)
    items = [_item_entry(checkpoint_text, item, selections[item]) for item in g.ITEM_IDS]
    ruling = {entry["fork_id"]: entry["fork_value"] for entry in items}
    return {
        "record_kind": "DEMO3_DESIGN_RULING_RECORD",
        "schema_version": "1",
        "statement": RECORD_STATEMENT,
        "checkpoint": {
            "path": g.CHECKPOINT_RELATIVE_PATH,
            "ruling_commit": ruling_commit,
            "sha256_at_ruling_commit": checkpoint_sha256,
        },
        "design_record": {"path": g.DESIGN_RECORD_RELATIVE_PATH, "sha256": design_record_sha256},
        "review_packet": {
            "path": PACKET_RELATIVE_PATH,
            "sha256": packet_sha256,
            "commit": packet_commit,
        },
        "items": items,
        "ruling": ruling,
        "ruled_forks": [fork for fork in d.FORK_IDS if ruling[fork] != d.NOT_RULED],
        "open_forks": [fork for fork in d.FORK_IDS if ruling[fork] == d.NOT_RULED],
    }


def blob_bytes_at(commit: str, relative: str) -> bytes:
    """The bytes of `relative` at `commit`, read only through the pure-Python git reader."""
    blob = blob_at_commit(commit, relative, repository_root=REPO_ROOT)
    if blob is None:
        raise ValueError(f"{relative} does not resolve to a blob at {commit}")
    return reader.read_blob_bytes(blob, repository_root=REPO_ROOT)


def build_from_commits(*, ruling_commit: str, packet_commit: str) -> dict:
    """The record, built from the checkpoint and packet blobs at the two named commits."""
    raw = blob_bytes_at(ruling_commit, g.CHECKPOINT_RELATIVE_PATH)
    packet = blob_bytes_at(packet_commit, PACKET_RELATIVE_PATH)
    return build_ruling_record(
        raw.decode("utf-8"),
        ruling_commit=ruling_commit,
        checkpoint_sha256=hashlib.sha256(raw).hexdigest(),
        design_record_sha256=g.FROZEN_DESIGN_RECORD_SHA256,
        packet_sha256=hashlib.sha256(packet).hexdigest(),
        packet_commit=packet_commit,
    )


def _item_schema(item: str, position: int) -> dict:
    labels = list(g.OFFERED_OPTIONS[item])
    values = list(d.ADMITTED_VALUES[item]) + [d.NOT_RULED]
    return {
        "additionalProperties": False,
        "properties": {
            "fork_id": {"const": item, "type": "string"},
            "fork_value": {"enum": values, "type": "string"},
            "free_text_notes_verbatim": {"pattern": checks.STRUCTURAL_PATTERN, "type": "string"},
            "option_selected_verbatim": {
                "enum": [NOT_YET_RULED, *labels, OTHER_LABEL],
                "type": "string",
            },
            "options_offered": {"enum": [[], labels], "type": "array"},
            "question_as_asked": {"enum": [NOT_YET_ASKED, g.QUESTIONS[item]], "type": "string"},
            "selection_kind": {"enum": list(SELECTION_KINDS), "type": "string"},
        },
        "required": [
            "fork_id",
            "fork_value",
            "free_text_notes_verbatim",
            "option_selected_verbatim",
            "options_offered",
            "question_as_asked",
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


def build_ruling_schema() -> dict:
    commit, digest = _sha_node(r"^[0-9a-f]{40}$"), _sha_node(r"^[0-9a-f]{64}$")
    fork_enum = {"enum": list(d.FORK_IDS), "type": "string"}
    ruling_properties = {
        item: {"enum": list(d.ADMITTED_VALUES[item]) + [d.NOT_RULED], "type": "string"}
        for item in d.FORK_IDS
    }
    forks_array = {"items": fork_enum, "type": "array", "uniqueItems": True}
    properties = {
        "checkpoint": _path_object(
            g.CHECKPOINT_RELATIVE_PATH,
            {"ruling_commit": commit, "sha256_at_ruling_commit": digest},
        ),
        "design_record": _path_object(g.DESIGN_RECORD_RELATIVE_PATH, {"sha256": digest}),
        "items": {
            "items": False,
            "maxItems": len(g.ITEM_IDS),
            "minItems": len(g.ITEM_IDS),
            "prefixItems": [_item_schema(item, i) for i, item in enumerate(g.ITEM_IDS)],
            "type": "array",
        },
        "open_forks": forks_array,
        "record_kind": {"const": "DEMO3_DESIGN_RULING_RECORD", "type": "string"},
        "review_packet": _path_object(PACKET_RELATIVE_PATH, {"commit": commit, "sha256": digest}),
        "ruled_forks": forks_array,
        "ruling": {
            "additionalProperties": False,
            "properties": ruling_properties,
            "required": sorted(ruling_properties),
            "type": "object",
        },
        "schema_version": {"const": "1", "type": "string"},
        "statement": {"const": RECORD_STATEMENT, "type": "string"},
    }
    return {
        "$id": SCHEMA_ID,
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "additionalProperties": False,
        "properties": properties,
        "required": sorted(properties),
        "type": "object",
    }


def write_outputs(*, ruling_commit: str, packet_commit: str) -> None:
    """Write the record and its schema as LF-only UTF-8 bytes (S6)."""
    record = build_from_commits(ruling_commit=ruling_commit, packet_commit=packet_commit)
    g.write_lf(RECORD_PATH, checks.canonical_text(record))
    g.write_lf(SCHEMA_PATH, checks.canonical_text(build_ruling_schema()))
