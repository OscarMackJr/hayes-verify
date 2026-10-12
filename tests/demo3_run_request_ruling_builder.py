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
import demo3_schema_checks as checks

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
# Characters a bound slot value may not hold: the draft is bound line by line.
LINE_BREAKS: Final[tuple[str, ...]] = ("\n", "\r", "\t")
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
    """The state and value for a typed value, or the refusal when the draft refuses it. A value
    that holds a line break or a tab cannot sit on one draft line, so it is refused too."""
    if any(char in value for char in LINE_BREAKS):
        return STATE_REFUSED, slot
    # The slot schema node needs a non-space first and last character; nothing is trimmed.
    if value[:1].isspace() or value[-1:].isspace():
        return STATE_REFUSED, slot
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
        # The draft carries the developer's typed text as typed (CR38-W1), never the stored
        # escaped form; the entry's field keeps the escaped form.
        typed_text = g.decode_notes(entry["free_text_notes_verbatim"])
        state, bound = _bind_one(draft_text, slot, typed_text)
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
    if g.checkpoint_state(checkpoint_text) == g.MALFORMED:
        raise CheckpointMalformedError(g.MALFORMED_PROBLEM)
    # record_problems holds asked_item_problems and also pins the header, the line endings and
    # every unruled block to the skeleton (CR38-W7). write_outputs reaches it through
    # build_from_commits, so the blob at the ruling commit is checked before anything is written.
    problems = g.record_problems(checkpoint_text)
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


# ---------------------------------------------------------------------------------------------
# The closed schema
# ---------------------------------------------------------------------------------------------


def _shape(kind: str, selected: object, notes: object, value: object, provenance: object) -> dict:
    """One admitted item shape. Untyped nodes only, so no walker sees a new string node."""
    return {
        "properties": {
            "selection_kind": {"const": kind},
            "option_selected_verbatim": selected,
            "free_text_notes_verbatim": notes,
            "ruled_value": {"const": value},
            "provenance": provenance,
        }
    }


def _item_shapes(item: str) -> list[dict]:
    none = {"const": NOTES_NONE}
    unruled = {"const": NOT_YET_RULED}
    answered = {"pattern": "AskUserQuestion"}
    typed_notes = {"not": {"enum": list(AMBIGUOUS_TYPED)}}
    other = {"const": g.OTHER_LABEL}
    shapes = [
        _shape(g.NOT_ASKED, unruled, none, g.NOT_RULED, unruled),
        _shape(g.ASKED_UNANSWERED, unruled, none, g.NOT_RULED, unruled),
        _shape(g.KIND_NOT_RULING_NOW, {"const": g.NOT_RULING_NOW}, none, g.NOT_RULED, answered),
        _shape(
            g.OTHER_NOT_REPRESENTABLE, other, {"const": g.NOT_REPRESENTABLE}, g.NOT_RULED, answered
        ),
    ]
    if item == "REQUEST":
        shapes.append(_shape(g.OTHER_NOT_RULED, other, typed_notes, g.NOT_RULED, answered))
    else:
        shapes.append(_shape(g.OTHER_FREE_TEXT, other, typed_notes, g.FREE_TEXT_RECORDED, answered))
    for label in g.OFFERED_OPTIONS[item]:
        if label != g.NOT_RULING_NOW:
            value = g.LABEL_TO_VALUE[item][label]
            shapes.append(_shape(g.OFFERED_OPTION, {"const": label}, none, value, answered))
    return shapes


def _item_values(item: str) -> list[str]:
    values = sorted(set(g.LABEL_TO_VALUE[item].values()))
    if item != "REQUEST":
        values.append(g.FREE_TEXT_RECORDED)
    return values


def _item_schema(item: str) -> dict:
    labels = list(g.OFFERED_OPTIONS[item])
    return {
        "if": {"properties": {"selection_kind": {"const": g.NOT_ASKED}}},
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
                "enum": [NOT_YET_RULED, *labels, g.OTHER_LABEL],
                "type": "string",
            },
            "options_offered": {"enum": [[], labels], "type": "array"},
            "provenance": {"pattern": checks.STRUCTURAL_PATTERN, "type": "string"},
            "question_as_asked": {"enum": [NOT_YET_ASKED, g.QUESTIONS[item]], "type": "string"},
            "ruled_value": {"enum": _item_values(item)},
            "selection_kind": {"enum": list(SELECTION_KINDS), "type": "string"},
        },
        "required": [
            "item_id",
            "free_text_notes_verbatim",
            "option_selected_verbatim",
            "options_offered",
            "provenance",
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


def _slot_shapes(slot: str, proposal: dict) -> list[dict]:
    def state_shape(state: str, value: dict) -> dict:
        return {"properties": {"state": {"const": state}, "value": value}}

    literal = {"const": slot}
    typed = {"not": {"pattern": SLOT_LITERAL_PATTERN}}
    shapes = [state_shape(STATE_UNBOUND, literal), state_shape(STATE_REFUSED, literal)]
    if slot == draft.SLOT_RUN:
        shapes.append(state_shape(STATE_RULED_OPTION, {"enum": sorted(RUN_LABELS.values())}))
    if slot == draft.SLOT_TARGET:
        shapes.append(state_shape(STATE_PROPOSAL, {"const": proposal["repository"]}))
    if slot == draft.SLOT_SHA:
        shapes.append(state_shape(STATE_PROPOSAL, {"const": proposal["commit"]}))
    if slot != draft.SLOT_RUN:
        shapes.append(state_shape(STATE_TYPED, typed))
    return shapes


def _slot_schema(slot: str, proposal: dict) -> dict:
    properties = {
        "slot": {"const": slot, "type": "string"},
        "source_item": {"const": draft.SLOT_ITEMS[slot], "type": "string"},
        "state": {"enum": list(SLOT_STATES), "type": "string"},
        "value": {"pattern": checks.STRUCTURAL_PATTERN, "type": "string"},
    }
    return {
        "additionalProperties": False,
        "oneOf": _slot_shapes(slot, proposal),
        "properties": properties,
        "required": sorted(properties),
        "type": "object",
    }


def _bound_draft_schema(proposal: dict) -> dict:
    banner = {"const": draft.DRAFT_BANNER}
    properties = {
        "slots": {
            "items": False,
            "maxItems": len(draft.SLOTS),
            "minItems": len(draft.SLOTS),
            "prefixItems": [_slot_schema(slot, proposal) for slot in draft.SLOTS],
            "type": "array",
        },
        "statement": {"const": BOUND_DRAFT_STATEMENT, "type": "string"},
        "status": {"const": BOUND_DRAFT_STATUS, "type": "string"},
        "text_lines": {
            "items": {"pattern": checks.STRUCTURAL_PATTERN, "type": "string"},
            "minItems": 1,
            "prefixItems": [banner],
            "type": "array",
        },
    }
    return {
        "additionalProperties": False,
        "properties": properties,
        "required": sorted(properties),
        "type": "object",
    }


def _listing_coupling(item: str, *, asked: bool, open_: bool) -> dict:
    """One alternative of the root coupling: the item's entry and its three listings agree."""
    kind = {"const": g.NOT_ASKED}
    unruled = {"const": g.NOT_RULED}
    entry_then = {
        "properties": {
            "selection_kind": {"not": kind} if asked else kind,
            "ruled_value": unruled if open_ else {"not": unruled},
        }
    }
    listed = {"contains": {"const": item}}
    return {
        "properties": {
            "items": {
                "items": {
                    "if": {"properties": {"item_id": {"const": item}}},
                    "then": entry_then,
                }
            },
            "asked_items": listed if asked else {"not": listed},
            "unasked_items": {"not": listed} if asked else listed,
            "open_items": listed if open_ else {"not": listed},
        }
    }


def _owner_coupling() -> dict:
    """The OWNER slot is bound only when the OWNER entry is typed text."""
    owner_at = g.ITEM_IDS.index("OWNER")
    slot_at = draft.SLOTS.index(draft.SLOT_OWNER)

    def at(index: int, node: dict) -> list[dict]:
        return [{} for _ in range(index)] + [node]

    def alternative(kind_node: dict, state_node: dict) -> dict:
        return {
            "properties": {
                "items": {
                    "prefixItems": at(owner_at, {"properties": {"selection_kind": kind_node}})
                },
                "bound_draft": {
                    "properties": {
                        "slots": {"prefixItems": at(slot_at, {"properties": {"state": state_node}})}
                    }
                },
            }
        }

    typed_kind = {"const": g.OTHER_FREE_TEXT}
    return {
        "anyOf": [
            alternative(typed_kind, {"enum": [STATE_TYPED, STATE_REFUSED]}),
            alternative({"not": typed_kind}, {"const": STATE_UNBOUND}),
        ]
    }


def build_ruling_schema() -> dict:
    commit, digest = _sha_node(r"^[0-9a-f]{40}$"), _sha_node(r"^[0-9a-f]{64}$")
    proposal = g.load_request()["target_proposal"]
    item_enum = {"enum": list(g.ITEM_IDS), "type": "string"}
    items_array = {"items": item_enum, "type": "array", "uniqueItems": True}
    properties = {
        "asked_items": items_array,
        "authorization_status": {"const": AUTHORIZATION_STATUS, "type": "string"},
        "bound_draft": _bound_draft_schema(proposal),
        "checkpoint": _path_object(
            g.CHECKPOINT_RELATIVE_PATH,
            {"ruling_commit": commit, "sha256_at_ruling_commit": digest},
        ),
        "draft_amendment": _path_object(draft.DRAFT_RELATIVE_PATH, {"sha256": digest}),
        "items": {
            "items": False,
            "maxItems": len(g.ITEM_IDS),
            "minItems": len(g.ITEM_IDS),
            "prefixItems": [_item_schema(item) for item in g.ITEM_IDS],
            "type": "array",
        },
        "notes_encoding": {"const": g.NOTES_ENCODING, "type": "string"},
        "open_items": items_array,
        "record_kind": {"const": RECORD_KIND, "type": "string"},
        "request_record": _path_object(builder.REQUEST_RELATIVE_PATH, {"sha256": digest}),
        "review_packet": _path_object(g.PACKET_RELATIVE_PATH, {"commit": commit, "sha256": digest}),
        "schema_version": {"const": SCHEMA_VERSION, "type": "string"},
        "statement": {"const": RECORD_STATEMENT, "type": "string"},
        "unasked_items": items_array,
    }
    coupling = [
        {
            "anyOf": [
                _listing_coupling(item, asked=asked, open_=open_)
                for asked in (True, False)
                for open_ in (True, False)
            ]
        }
        for item in g.ITEM_IDS
    ]
    return {
        "$id": SCHEMA_ID,
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "allOf": [*coupling, _owner_coupling()],
        "additionalProperties": False,
        "properties": properties,
        "required": sorted(properties),
        "type": "object",
    }


# ---------------------------------------------------------------------------------------------
# The structural binding check
# ---------------------------------------------------------------------------------------------


def _cited(record: dict, *keys: str) -> object:
    node: object = record
    for key in keys:
        node = node[key]  # type: ignore[index]
    return node


def _other_paths(changed: list[str]) -> list[str]:
    """The changed paths that are not the checkpoint record."""
    return [path for path in changed if path != g.CHECKPOINT_RELATIVE_PATH]


def _history_problems(ruling: str, root: Path) -> tuple[list[str], list[str]]:
    """Problems of the ruling commit's place in history, and its parents (empty when unreadable)."""
    try:
        parents = list(reader.read_commit(ruling, repository_root=root)["parents"])
    except (reader.GitReadError, ValueError) as error:
        return [f"the ruling commit cannot be read: {type(error).__name__}"], []
    problems: list[str] = []
    try:
        head = reader.resolve_head_commit(repository_root=root)
        if not reader.is_ancestor(ruling, head, repository_root=root):
            problems.append("the ruling commit is not an ancestor of HEAD")
    except (reader.GitReadError, ValueError) as error:
        problems.append(f"ancestry of the ruling commit cannot be read: {type(error).__name__}")
    if len(parents) != 1:
        problems.append(f"the ruling commit has {len(parents)} parents, not exactly one")
    if parents:
        try:
            changed = sorted(reader.diff_tree_blobs(parents[0], ruling, repository_root=root))
        except (reader.GitReadError, ValueError) as error:
            problems.append(f"the ruling commit's changes cannot be read: {type(error).__name__}")
        else:
            others = _other_paths(changed)
            if others:
                problems.append(
                    f"the ruling commit changed a path other than the checkpoint record: {others}"
                )
            if g.CHECKPOINT_RELATIVE_PATH not in changed:
                problems.append("the ruling commit did not change the checkpoint record")
    return problems, parents


def _on_disk_matches_blob(on_disk: bytes, blob: bytes) -> bool:
    """D39-05: equal, or an LF-only blob equal to the on-disk bytes with CRLF mapped to LF."""
    if on_disk == blob:
        return True
    return b"\r" not in blob and on_disk.replace(b"\r\n", b"\n") == blob


def _digest_problems(record: dict, ruling: str, root: Path) -> list[str]:
    problems: list[str] = []
    try:
        at_ruling = blob_bytes_at(ruling, g.CHECKPOINT_RELATIVE_PATH, repository_root=root)
    except (reader.GitReadError, ValueError) as error:
        return [f"the checkpoint blob cannot be read at the ruling commit: {error}"]
    if _sha(at_ruling) != _cited(record, "checkpoint", "sha256_at_ruling_commit"):
        problems.append("the checkpoint sha256 at the ruling commit differs from the record's")
    try:
        head = reader.resolve_head_commit(repository_root=root)
        if blob_bytes_at(head, g.CHECKPOINT_RELATIVE_PATH, repository_root=root) != at_ruling:
            problems.append("the checkpoint blob at the ruling commit differs from the one at HEAD")
    except (reader.GitReadError, ValueError) as error:
        problems.append(f"the checkpoint blob at HEAD cannot be read: {error}")
    on_disk = root / g.CHECKPOINT_RELATIVE_PATH
    # D39-05: a CRLF checkout of an LF-only blob is the same content.
    if not on_disk.is_file() or not _on_disk_matches_blob(on_disk.read_bytes(), at_ruling):
        problems.append("the checkpoint file on disk differs from the blob at the ruling commit")
    return problems


def binding_problems(record: dict, *, repository_root: Path) -> list[str]:
    """One problem per failed condition, in a fixed order; it never raises."""
    try:
        ruling = str(_cited(record, "checkpoint", "ruling_commit"))
        packet = str(_cited(record, "review_packet", "commit"))
        _cited(record, "checkpoint", "sha256_at_ruling_commit")
    except (KeyError, TypeError, IndexError):
        return ["the record does not carry its checkpoint and packet citations"]
    problems, parents = _history_problems(ruling, repository_root)
    if any(p.startswith("the ruling commit cannot be read") for p in problems):
        return problems
    problems.extend(_digest_problems(record, ruling, repository_root))
    try:
        if (
            parents
            and packet != parents[0]
            and not reader.is_ancestor(packet, parents[0], repository_root=repository_root)
        ):
            problems.append("the packet commit is not the ruling commit's parent or its ancestor")
    except (reader.GitReadError, ValueError) as error:
        problems.append(f"the packet commit cannot be placed: {type(error).__name__}")
    try:
        rebuilt = build_from_commits(
            ruling_commit=ruling, packet_commit=packet, repository_root=repository_root
        )
    except (reader.GitReadError, ValueError, KeyError) as error:
        problems.append(f"the record cannot be rebuilt from the named commits: {error}")
    else:
        if checks.canonical_text(record) != checks.canonical_text(rebuilt):
            problems.append("the record differs from a rebuild from the blobs at the two commits")
    return problems


def write_outputs(*, ruling_commit: str, packet_commit: str) -> None:
    """Write the record and its schema as LF-only UTF-8 bytes, only after every check passes.

    Refuses an unperformed or malformed checkpoint (the builder raises), a record the schema does
    not admit, and a record whose binding check reports anything. Never called in plan 38-08."""
    from jsonschema import Draft202012Validator

    record = build_from_commits(ruling_commit=ruling_commit, packet_commit=packet_commit)
    schema = build_ruling_schema()
    errors = list(Draft202012Validator(schema).iter_errors(record))
    if errors:
        raise ValueError(f"the built record is refused by its schema: {errors[0].message}")
    problems = binding_problems(record, repository_root=REPO_ROOT)
    if problems:
        raise ValueError(
            "the built record is not bound to its ruling commit: " + "; ".join(problems)
        )
    g.write_lf(RECORD_PATH, checks.canonical_text(record))
    g.write_lf(SCHEMA_PATH, checks.canonical_text(schema))
