"""D38 GATE-02 ruling-record builder (38-08): not a test file.

Builds the closed JSON record of the developer's GATE-02 ruling from the checkpoint record's bytes
at its ruling commit, the schema that closes it, and the structural check that binds the record to
that commit. It is written and frozen before the gate. It refuses a checkpoint that has not been
performed. Every question, label and note is transcribed verbatim; nothing is inferred, and typed
text is never mapped onto an option. The record authorizes no run and applies no amendment.

Sibling of `demo3_criteria_builder.py` (Phase 36). Nothing here writes a record at import time.

Writer, usable only after the checkpoint is performed (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe <scratch script calling write_outputs>
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Final

import demo3_run_request_builder as builder
import demo3_run_request_draft as draft
import demo3_run_request_gate as g

from hayes_verify import demo1a_git_reader as reader
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

REPO_ROOT: Final[Path] = g.REPO_ROOT
RECORD_RELATIVE_PATH: Final[str] = "docs/demo3/RUN_REQUEST_RULING_RECORD.json"
SCHEMA_RELATIVE_PATH: Final[str] = "docs/demo3/RUN_REQUEST_RULING_RECORD.schema.json"
RECORD_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "RUN_REQUEST_RULING_RECORD.json"
SCHEMA_PATH: Final[Path] = REPO_ROOT / "docs" / "demo3" / "RUN_REQUEST_RULING_RECORD.schema.json"
SCHEMA_ID: Final[str] = "https://hayes-verify.example/demo3/run_request_ruling.schema.json"

RECORD_KIND: Final[str] = "DEMO3_RUN_REQUEST_RULING_RECORD"
SCHEMA_VERSION: Final[str] = "1.0.0"
AUTHORIZATION_STATUS: Final[str] = "NO_RUN_AUTHORIZED"
RECORD_STATEMENT: Final[str] = (
    "This record transcribes the GATE-02 checkpoint as committed at its ruling commit. It is "
    "built by code. It authorizes no run, applies no amendment to CLAUDE.md, changes no "
    "allowlist and sends nothing."
)
BOUND_DRAFT_STATEMENT: Final[str] = (
    "Derived by code from the recorded answers. NOT APPLIED: this text is not part of CLAUDE.md "
    "and authorizes no run. Wording typed under SCOPE is recorded verbatim in its item and is "
    "not merged here."
)
BOUND_DRAFT_STATUS: Final[str] = "NOT_APPLIED"

STATE_RULED_OPTION: Final[str] = "BOUND_FROM_RULED_OPTION"
STATE_PROPOSAL: Final[str] = "BOUND_FROM_PROPOSAL"
STATE_TYPED: Final[str] = "BOUND_FROM_TYPED_TEXT"
STATE_UNBOUND: Final[str] = "UNBOUND"
STATE_REFUSED: Final[str] = "UNBOUND_VALUE_REFUSED"
SLOT_STATES: Final[tuple[str, ...]] = (
    STATE_RULED_OPTION,
    STATE_PROPOSAL,
    STATE_TYPED,
    STATE_UNBOUND,
    STATE_REFUSED,
)
BOUND_STATES: Final[tuple[str, ...]] = (STATE_RULED_OPTION, STATE_PROPOSAL, STATE_TYPED)

SELECTION_KINDS: Final[tuple[str, ...]] = (
    g.NOT_ASKED,
    g.ASKED_UNANSWERED,
    g.OFFERED_OPTION,
    g.KIND_NOT_RULING_NOW,
    g.OTHER_FREE_TEXT,
    g.OTHER_NOT_RULED,
    g.OTHER_NOT_REPRESENTABLE,
)

NOT_YET_ASKED: Final[str] = "NOT YET ASKED"
NOT_YET_RULED: Final[str] = "NOT YET RULED"
NOTES_NONE: Final[str] = "none"
PROVENANCE_LABEL: Final[str] = "**Provenance:** "
RUN_LABELS: Final[dict[str, str]] = {"REQUEST_RUN_A": "Run A", "REQUEST_RUN_B": "Run B"}
# A typed answer equal to one of these cannot be told from the no-notes and not-representable
# markers in the one-line form, so the builder refuses it instead of recording it ambiguously.
AMBIGUOUS_TYPED: Final[tuple[str, ...]] = (NOTES_NONE, g.NOT_REPRESENTABLE)
# The selection kinds whose typed text is bound into the draft's TARGET, SHA and OWNER slots.
TYPED_KINDS: Final[tuple[str, ...]] = (g.OTHER_FREE_TEXT,)
SLOT_LITERAL_PATTERN: Final[str] = "<(?:RUN|TARGET|SHA|OWNER) as ruled>"


class CheckpointNotPerformedError(ValueError):
    """The checkpoint record carries no ruling; nothing may be built from it."""


class CheckpointMalformedError(ValueError):
    """The checkpoint record is performed but an item does not parse against the pinned grammar."""


def _provenance(text: str, item: str) -> str:
    body = g._item_bodies(text).get(item, "")
    for line in g._body_lines(body):
        if g._PROVENANCE_LINE_RE.match(line):
            return line[len(PROVENANCE_LABEL) :]
    return NOT_YET_RULED


def _item_entry(text: str, item: str) -> dict:
    """One entry, every field read from the gate parser; no field has a stand-in default."""
    kind = g.selection_kind(text, item)
    question = g.asked_question(text, item)
    labels = g.offered_labels(text, item)
    selected = g.ruled_selection(text)[item]
    notes = g.free_text_notes(text, item)
    if g._notes_token(text, item) == g.NOT_REPRESENTABLE:
        notes_text = g.NOT_REPRESENTABLE
    elif notes is not None:
        notes_text = notes
    else:
        notes_text = NOTES_NONE
    ruled = selected is not None
    return {
        "item_id": item,
        "question_as_asked": question if question is not None else NOT_YET_ASKED,
        "options_offered": list(labels) if labels is not None and question is not None else [],
        "option_selected_verbatim": selected if ruled else NOT_YET_RULED,
        "free_text_notes_verbatim": notes_text if ruled else NOTES_NONE,
        "selection_kind": kind,
        "ruled_value": g.ruled_value(text, item),
        "provenance": _provenance(text, item) if ruled else NOT_YET_RULED,
    }


def _ambiguous_typed_problems(entries: list[dict]) -> list[str]:
    return [
        f"{entry['item_id']}: typed text equal to {entry['free_text_notes_verbatim']!r} is "
        "ambiguous in the one-line form"
        for entry in entries
        if entry["selection_kind"] in (g.OTHER_FREE_TEXT, g.OTHER_NOT_RULED)
        and entry["free_text_notes_verbatim"] in AMBIGUOUS_TYPED
    ]


def _bind_one(draft_text: str, slot: str, value: str) -> tuple[str, str]:
    """The state and value for a typed value, or the refusal when the draft refuses it."""
    try:
        draft.bind_slots(draft_text, {slot: value})
    except ValueError:
        return STATE_REFUSED, slot
    return STATE_TYPED, value


def _slot_row(slot: str, entry: dict, request: dict, draft_text: str) -> dict:
    item = draft.SLOT_ITEMS[slot]
    kind, value = entry["selection_kind"], entry["ruled_value"]
    proposal = request["target_proposal"]
    state, bound = STATE_UNBOUND, slot
    if slot == draft.SLOT_RUN and value in RUN_LABELS:
        state, bound = STATE_RULED_OPTION, RUN_LABELS[value]
    elif slot == draft.SLOT_TARGET and value == "PROPOSAL_CONFIRMED":
        state, bound = STATE_PROPOSAL, proposal["repository"]
    elif slot == draft.SLOT_SHA and value == "PROPOSAL_CONFIRMED":
        state, bound = STATE_PROPOSAL, proposal["commit"]
    elif slot != draft.SLOT_RUN and kind in TYPED_KINDS:
        state, bound = _bind_one(draft_text, slot, entry["free_text_notes_verbatim"])
    return {"slot": slot, "source_item": item, "state": state, "value": bound}


def _bound_draft(text: str, *, request: dict, draft_text: str) -> dict:
    entries = {item: _item_entry(text, item) for item in g.ITEM_IDS}
    slots = [
        _slot_row(slot, entries[draft.SLOT_ITEMS[slot]], request, draft_text)
        for slot in draft.SLOTS
    ]
    bound = {row["slot"]: row["value"] for row in slots if row["state"] in BOUND_STATES}
    rendered = draft.bind_slots(draft_text, bound)
    return {
        "status": BOUND_DRAFT_STATUS,
        "statement": BOUND_DRAFT_STATEMENT,
        "slots": slots,
        "text_lines": [line for line in rendered.split("\n") if line],
    }


def build_ruling_record(
    checkpoint_text: str,
    *,
    ruling_commit: str,
    checkpoint_sha256: str,
    packet_commit: str,
    packet_sha256: str,
    request: dict,
    request_sha256: str,
    draft_text: str,
    draft_sha256: str,
) -> dict:
    if g.checkpoint_state(checkpoint_text) == "NOT_PERFORMED":
        raise CheckpointNotPerformedError("the checkpoint carries no ruling; nothing is built")
    problems = g.asked_item_problems(checkpoint_text)
    if problems:
        raise CheckpointMalformedError("; ".join(problems))
    items = [_item_entry(checkpoint_text, item) for item in g.ITEM_IDS]
    ambiguous = _ambiguous_typed_problems(items)
    if ambiguous:
        raise CheckpointMalformedError("; ".join(ambiguous))
    asked = [e["item_id"] for e in items if e["selection_kind"] != g.NOT_ASKED]
    return {
        "record_kind": RECORD_KIND,
        "schema_version": SCHEMA_VERSION,
        "statement": RECORD_STATEMENT,
        "authorization_status": AUTHORIZATION_STATUS,
        "checkpoint": {
            "path": g.CHECKPOINT_RELATIVE_PATH,
            "ruling_commit": ruling_commit,
            "sha256_at_ruling_commit": checkpoint_sha256,
        },
        "review_packet": {
            "path": g.PACKET_RELATIVE_PATH,
            "commit": packet_commit,
            "sha256": packet_sha256,
        },
        "request_record": {"path": builder.REQUEST_RELATIVE_PATH, "sha256": request_sha256},
        "draft_amendment": {"path": draft.DRAFT_RELATIVE_PATH, "sha256": draft_sha256},
        "notes_encoding": g.NOTES_ENCODING,
        "items": items,
        "asked_items": asked,
        "unasked_items": [item for item in g.ITEM_IDS if item not in asked],
        "open_items": [e["item_id"] for e in items if e["ruled_value"] == g.NOT_RULED],
        "bound_draft": _bound_draft(checkpoint_text, request=request, draft_text=draft_text),
    }


def blob_bytes_at(commit: str, relative: str, *, repository_root: Path = REPO_ROOT) -> bytes:
    """The bytes of `relative` at `commit`, read only through the pure-Python git reader."""
    blob = blob_at_commit(commit, relative, repository_root=repository_root)
    if blob is None:
        raise ValueError(f"{relative} does not resolve to a blob at {commit}")
    return reader.read_blob_bytes(blob, repository_root=repository_root)


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def build_from_commits(
    *, ruling_commit: str, packet_commit: str, repository_root: Path = REPO_ROOT
) -> dict:
    """The record, built from blobs at the two named commits and nothing from the working tree."""
    raw = blob_bytes_at(ruling_commit, g.CHECKPOINT_RELATIVE_PATH, repository_root=repository_root)
    packet = blob_bytes_at(packet_commit, g.PACKET_RELATIVE_PATH, repository_root=repository_root)
    request_raw = blob_bytes_at(
        packet_commit, builder.REQUEST_RELATIVE_PATH, repository_root=repository_root
    )
    draft_raw = blob_bytes_at(
        packet_commit, draft.DRAFT_RELATIVE_PATH, repository_root=repository_root
    )
    return build_ruling_record(
        raw.decode("utf-8"),
        ruling_commit=ruling_commit,
        checkpoint_sha256=_sha(raw),
        packet_commit=packet_commit,
        packet_sha256=_sha(packet),
        request=json.loads(request_raw),
        request_sha256=_sha(request_raw),
        draft_text=draft_raw.decode("utf-8"),
        draft_sha256=_sha(draft_raw),
    )
