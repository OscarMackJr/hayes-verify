"""D38 GATE-02 ruling-record builder tests (38-08): the builder is written and frozen before the
gate, and refuses what has not been performed.

Every ruled form below is a synthetic test input, built in memory by `apply_answers` on the
skeleton, dated 2026-01-01, and any typed text begins with the words TEST INPUT. No test writes a
ruling record and none states a developer ruling. The real checkpoint is unperformed and the
builder refuses it.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_run_request_ruling_builder.py
"""

from __future__ import annotations

import hashlib
import json
from functools import lru_cache
from typing import Final

import demo3_run_request_builder as builder
import demo3_run_request_draft as draft
import demo3_run_request_gate as g
import demo3_run_request_ruling_builder as rb
import pytest

TEST_INPUT: Final[str] = "TEST INPUT -- not a developer statement"
ASKED_ON: Final[str] = "2026-01-01"
PLACEHOLDER_SHA: Final[str] = "0" * 64
PLACEHOLDER_COMMIT: Final[str] = "0" * 40


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


@lru_cache(maxsize=1)
def _inputs() -> dict:
    """Citation inputs for a build: HEAD's files as test inputs, never a claim about a ruling."""
    request_raw = builder.REQUEST_PATH.read_bytes()
    draft_raw = draft.DRAFT_PATH.read_bytes()
    return {
        "packet_sha256": _sha(g.PACKET_PATH.read_bytes()),
        "request": json.loads(request_raw),
        "request_sha256": _sha(request_raw),
        "draft_text": draft_raw.decode("utf-8"),
        "draft_sha256": _sha(draft_raw),
    }


def _build(text: str) -> dict:
    return rb.build_ruling_record(
        text,
        ruling_commit=PLACEHOLDER_COMMIT,
        checkpoint_sha256=PLACEHOLDER_SHA,
        packet_commit=PLACEHOLDER_COMMIT,
        **_inputs(),
    )


def _skeleton() -> str:
    return g.render_checkpoint_skeleton()


def _answered(answers: dict, **keywords) -> str:
    return g.apply_answers(_skeleton(), answers, asked_on=ASKED_ON, **keywords)


def _refusal_of(text: str) -> str | None:
    try:
        _build(text)
    except Exception as error:  # noqa: BLE001 - the class name is the thing under test
        return type(error).__name__
    return None


def _entries(record: dict) -> dict[str, dict]:
    return {entry["item_id"]: entry for entry in record["items"]}


def _slots(record: dict) -> dict[str, dict]:
    return {row["slot"]: row for row in record["bound_draft"]["slots"]}


def _first_labels() -> dict:
    return {item: (g.OFFERED_OPTIONS[item][0], None) for item in g.ITEM_IDS}


def test_the_ruling_builder_refuses_an_unperformed_checkpoint() -> None:
    with pytest.raises(rb.CheckpointNotPerformedError):
        _build(_skeleton())
    committed = g.CHECKPOINT_PATH.read_bytes().decode("utf-8")
    if g.checkpoint_state(committed) == "NOT_PERFORMED":
        with pytest.raises(rb.CheckpointNotPerformedError):
            _build(committed)
    assert issubclass(rb.CheckpointNotPerformedError, ValueError)
    assert issubclass(rb.CheckpointMalformedError, ValueError)
    assert not issubclass(rb.CheckpointNotPerformedError, rb.CheckpointMalformedError)
    assert _refusal_of(_skeleton()) == "CheckpointNotPerformedError"
    assert _refusal_of(_answered({"REQUEST": ("Run A", None)})) is None


def _replace_line(text: str, start: str, new: str) -> str:
    lines = text.split("\n")
    at = next(index for index, line in enumerate(lines) if line.startswith(start))
    lines[at] = new
    return "\n".join(lines)


def _notes_label() -> str:
    return "**Free-text notes (verbatim):** "


def _malformed_forms() -> dict[str, str]:
    ruled = _answered({"REQUEST": ("Run A", None)})
    other = _answered({"REQUEST": ("Other", TEST_INPUT)})
    question = g.QUESTIONS["REQUEST"]
    options = "; ".join(f"`{label}`" for label in g.OFFERED_OPTIONS["REQUEST"])
    reordered = "; ".join(f"`{label}`" for label in reversed(g.OFFERED_OPTIONS["REQUEST"]))
    lines = ruled.split("\n")
    heading = next(i for i, line in enumerate(lines) if line.startswith("## "))
    in_header = "\n".join(
        [*lines[:heading], '**Option selected (verbatim):** "Run A"', *lines[heading:]]
    )
    provenance = next(i for i, line in enumerate(lines) if line.startswith("**Provenance:**"))
    return {
        "altered question": ruled.replace(question, question[:-1] + "!", 1),
        "reordered options": ruled.replace(options, reordered, 1),
        "unoffered label": ruled.replace('"Run A"', '"Run Z"', 1),
        "Other with none": ruled.replace('"Run A"', '"Other"', 1),
        "quoted notes beside a label": _replace_line(ruled, _notes_label(), _notes_label() + '"x"'),
        "ruling line in the header": in_header,
        "unescaped inner quote": _replace_line(
            other, _notes_label(), _notes_label() + '"an "inner" quote"'
        ),
        "no provenance line": "\n".join(lines[:provenance] + lines[provenance + 1 :]),
    }


def test_the_ruling_builder_refuses_a_malformed_checkpoint() -> None:
    forms = _malformed_forms()
    assert len(forms) == 8
    for label, form in forms.items():
        assert form != _skeleton(), label
        assert g.checkpoint_state(form) == "PERFORMED", label
        assert _refusal_of(form) == "CheckpointMalformedError", label
    sound = _answered({"REQUEST": ("Other", TEST_INPUT)})
    assert _refusal_of(sound) is None
    for typed in rb.AMBIGUOUS_TYPED:
        ambiguous = _answered({"OWNER": ("Other", typed)})
        assert _refusal_of(ambiguous) == "CheckpointMalformedError", typed


def _compare_with_parser(text: str, record: dict) -> None:
    selections = g.ruled_selection(text)
    assert [entry["item_id"] for entry in record["items"]] == list(g.ITEM_IDS)
    for entry in record["items"]:
        item = entry["item_id"]
        question = g.asked_question(text, item)
        labels = g.offered_labels(text, item)
        notes = g.free_text_notes(text, item)
        selected = selections[item]
        assert entry["question_as_asked"] == (question or rb.NOT_YET_ASKED), item
        assert entry["options_offered"] == list(labels or ()), item
        assert entry["option_selected_verbatim"] == (selected or rb.NOT_YET_RULED), item
        if selected is None:
            assert entry["free_text_notes_verbatim"] == rb.NOTES_NONE, item
            assert entry["provenance"] == rb.NOT_YET_RULED, item
        else:
            assert entry["free_text_notes_verbatim"] == (notes or rb.NOTES_NONE), item
            body = g._item_bodies(text)[item]
            assert body.endswith(rb.PROVENANCE_LABEL + entry["provenance"]), item


def test_the_built_record_transcribes_the_checkpoint_verbatim() -> None:
    messy = TEST_INPUT + ' with "a quote", a ' + chr(92) + " backslash" + chr(10) + "and a line"
    full = _answered(_first_labels())
    typed = _answered({"OWNER": ("Other", messy), "TARGET": ("Other", " padded ")})
    for text in (full, typed):
        record = _build(text)
        _compare_with_parser(text, record)
    record = _build(typed)
    entry = _entries(record)["OWNER"]
    assert g.decode_notes(entry["free_text_notes_verbatim"]) == messy
    assert "\n" not in entry["free_text_notes_verbatim"]
    assert g.decode_notes(_entries(record)["TARGET"]["free_text_notes_verbatim"]) == " padded "
    assert entry["selection_kind"] == "OTHER_FREE_TEXT"
    assert _entries(record)["REQUEST"]["selection_kind"] == "NOT_ASKED"


def test_ruled_values_follow_the_label_map_and_never_map_free_text() -> None:
    for item in g.ITEM_IDS:
        for label in g.OFFERED_OPTIONS[item]:
            record = _build(_answered({item: (label, None)}))
            entry = _entries(record)[item]
            assert entry["ruled_value"] == g.LABEL_TO_VALUE[item][label], (item, label)
            assert entry["selection_kind"] in ("OFFERED_OPTION", "NOT_RULING_NOW"), item
    for item in g.FREE_TEXT_ITEMS:
        entry = _entries(_build(_answered({item: ("Other", TEST_INPUT)})))[item]
        assert entry["ruled_value"] == g.FREE_TEXT_RECORDED, item
        assert entry["selection_kind"] == "OTHER_FREE_TEXT", item
        assert entry["ruled_value"] not in g.LABEL_TO_VALUE[item].values(), item
    request = _entries(_build(_answered({"REQUEST": ("Other", TEST_INPUT)})))["REQUEST"]
    assert request["ruled_value"] == g.NOT_RULED
    assert request["selection_kind"] == "OTHER_NOT_RULED"
    flagged = _answered(
        {"SHA": ("Other", TEST_INPUT + chr(0x1B))}, not_representable=frozenset({"SHA"})
    )
    sha = _entries(_build(flagged))["SHA"]
    assert (sha["ruled_value"], sha["free_text_notes_verbatim"]) == (
        g.NOT_RULED,
        "NOT REPRESENTABLE",
    )
    assert sha["selection_kind"] == "OTHER_NOT_REPRESENTABLE"
    neither = _build(_answered({"REQUEST": ("Neither run", None)}))
    assert _entries(neither)["REQUEST"]["ruled_value"] == "REQUEST_NEITHER"
    assert "REQUEST" not in neither["open_items"]
    assert "REQUEST" in neither["asked_items"]


def test_a_partly_performed_checkpoint_builds_with_the_rest_open() -> None:
    record = _build(_answered({"REQUEST": ("Run A", None)}))
    entries = _entries(record)
    for item in g.ITEM_IDS[1:]:
        assert entries[item] == {
            "item_id": item,
            "question_as_asked": "NOT YET ASKED",
            "options_offered": [],
            "option_selected_verbatim": "NOT YET RULED",
            "free_text_notes_verbatim": "none",
            "selection_kind": "NOT_ASKED",
            "ruled_value": "NOT_RULED",
            "provenance": "NOT YET RULED",
        }, item
    assert record["asked_items"] == ["REQUEST"]
    assert record["unasked_items"] == list(g.ITEM_IDS[1:])
    assert len(record["unasked_items"]) == 10
    assert record["open_items"] == list(g.ITEM_IDS[1:])
    assert entries["REQUEST"]["ruled_value"] == "REQUEST_RUN_A"
    assert record["authorization_status"] == "NO_RUN_AUTHORIZED"
    assert list(record) == [
        "record_kind",
        "schema_version",
        "statement",
        "authorization_status",
        "checkpoint",
        "review_packet",
        "request_record",
        "draft_amendment",
        "notes_encoding",
        "items",
        "asked_items",
        "unasked_items",
        "open_items",
        "bound_draft",
    ]


def _bound_forms() -> dict[str, str]:
    typed_target = TEST_INPUT + " target"
    typed_sha = TEST_INPUT + " sha"
    typed_owner = TEST_INPUT + " owner"
    return {
        "proposals": _answered(
            {"REQUEST": ("Run A", None), "TARGET": ("Confirm the proposal", None)}
            | {"SHA": ("Confirm the proposal", None)}
        ),
        "run b": _answered({"REQUEST": ("Run B", None)}),
        "typed": _answered(
            {
                "TARGET": ("Other", typed_target),
                "SHA": ("Other", typed_sha),
                "OWNER": ("Other", typed_owner),
                "SCOPE": ("Other", TEST_INPUT + " edited wording"),
            }
        ),
        "neither and declined": _answered(
            {"REQUEST": ("Neither run", None), "OWNER": ("Decline to give approval", None)}
        ),
        "not ruling now": _answered(
            {item: ("Not ruling now", None) for item in ("REQUEST", "TARGET", "SHA", "OWNER")}
        ),
        "refused": _answered({"OWNER": ("Other", TEST_INPUT + " <SHA as ruled> x")}),
        "all first labels": _answered(_first_labels()),
    }


def test_the_bound_draft_is_derived_and_marked_not_applied() -> None:
    forms = _bound_forms()
    records = {name: _build(text) for name, text in forms.items()}
    request = _inputs()["request"]["target_proposal"]
    for name, record in records.items():
        bound = record["bound_draft"]
        assert bound["status"] == "NOT_APPLIED", name
        assert bound["statement"] == rb.BOUND_DRAFT_STATEMENT, name
        assert bound["text_lines"][0] == draft.DRAFT_BANNER, name
        assert [row["slot"] for row in bound["slots"]] == list(draft.SLOTS), name
        assert builder.authorizing_text_problems(json.dumps(record, sort_keys=True)) == [], name
    run, target, sha, owner = (draft.SLOTS[i] for i in range(4))
    rows = _slots(records["proposals"])
    assert (rows[run]["state"], rows[run]["value"]) == ("BOUND_FROM_RULED_OPTION", "Run A")
    assert (rows[target]["state"], rows[target]["value"]) == (
        "BOUND_FROM_PROPOSAL",
        request["repository"],
    )
    assert (rows[sha]["state"], rows[sha]["value"]) == ("BOUND_FROM_PROPOSAL", request["commit"])
    assert (rows[owner]["state"], rows[owner]["value"]) == ("UNBOUND", owner)
    assert _slots(records["run b"])[run]["value"] == "Run B"
    typed = _slots(records["typed"])
    for slot, suffix in ((target, "target"), (sha, "sha"), (owner, "owner")):
        assert typed[slot]["state"] == "BOUND_FROM_TYPED_TEXT", slot
        assert typed[slot]["value"] == TEST_INPUT + " " + suffix, slot
    assert typed[run]["state"] == "UNBOUND"
    lines = records["typed"]["bound_draft"]["text_lines"]
    assert any(TEST_INPUT + " owner" in line for line in lines)
    assert not any("edited wording" in line for line in lines)
    assert "edited wording" in _entries(records["typed"])["SCOPE"]["free_text_notes_verbatim"]
    for name in ("neither and declined", "not ruling now"):
        for slot, row in _slots(records[name]).items():
            assert (row["state"], row["value"]) == ("UNBOUND", slot), (name, slot)
    refused = _slots(records["refused"])[owner]
    assert (refused["state"], refused["value"]) == ("UNBOUND_VALUE_REFUSED", owner)
    unbound_lines = records["neither and declined"]["bound_draft"]["text_lines"]
    assert any(owner in line for line in unbound_lines)
    assert _slots(records["all first labels"])[owner]["state"] == "UNBOUND"


def test_the_unperformed_refusal_is_load_bearing(monkeypatch) -> None:
    skeleton = _skeleton()
    with pytest.raises(rb.CheckpointNotPerformedError):
        _build(skeleton)
    monkeypatch.setattr(g, "checkpoint_state", lambda text: "PERFORMED")
    built = _build(skeleton)
    assert built["asked_items"] == []
    monkeypatch.undo()
    with pytest.raises(rb.CheckpointNotPerformedError):
        _build(skeleton)


def test_the_owner_binding_rule_is_load_bearing(monkeypatch) -> None:
    declined = _answered({"OWNER": ("Decline to give approval", None)})
    owner = draft.SLOT_OWNER
    assert _slots(_build(declined))[owner]["state"] == "UNBOUND"
    monkeypatch.setattr(rb, "TYPED_KINDS", (g.OTHER_FREE_TEXT, g.OFFERED_OPTION))
    assert _slots(_build(declined))[owner]["state"] != "UNBOUND"
    monkeypatch.undo()
    assert _slots(_build(declined))[owner]["state"] == "UNBOUND"


def test_the_free_text_mapping_rule_is_load_bearing(monkeypatch) -> None:
    typed = _answered({"CARRIED_CODE": ("Other", TEST_INPUT)})
    mapped = set(g.LABEL_TO_VALUE["CARRIED_CODE"].values())
    assert _entries(_build(typed))["CARRIED_CODE"]["ruled_value"] not in mapped
    monkeypatch.setattr(g, "FREE_TEXT_RECORDED", g.LABEL_TO_VALUE["CARRIED_CODE"]["Let stand"])
    assert _entries(_build(typed))["CARRIED_CODE"]["ruled_value"] in mapped
    monkeypatch.undo()
    assert _entries(_build(typed))["CARRIED_CODE"]["ruled_value"] not in mapped
