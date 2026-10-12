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

import copy
import hashlib
import json
from functools import lru_cache
from pathlib import Path
from typing import Final

import demo3_field_measurement as m
import demo3_run_request_builder as builder
import demo3_run_request_draft as draft
import demo3_run_request_gate as g
import demo3_run_request_imports as imports
import demo3_run_request_ruling_builder as rb
import demo3_schema_checks as checks
import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_git_reader as reader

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


# ---------------------------------------------------------------------------------------------
# The closed schema and the structural binding check (Task 2)
# ---------------------------------------------------------------------------------------------

_COMMIT = "MEASURED:ACCEPTANCE_RECORD:checkpoint.ruling_commit"
_DIGEST = "MEASURED:ACCEPTANCE_RECORD:checkpoint.sha256_at_ruling_commit"
_VERBATIM = "NO_REAL_EXEMPLAR:CHECKPOINT_VERBATIM_TEXT"
_ITEM = "/properties/items/prefixItems"
_SLOT = "/properties/bound_draft/properties/slots/prefixItems"
CAP_BASIS: Final[dict[str, str]] = {
    "/properties/checkpoint/properties/ruling_commit": _COMMIT,
    "/properties/checkpoint/properties/sha256_at_ruling_commit": _DIGEST,
    "/properties/review_packet/properties/commit": _COMMIT,
    "/properties/review_packet/properties/sha256": _DIGEST,
    "/properties/request_record/properties/sha256": _DIGEST,
    "/properties/draft_amendment/properties/sha256": _DIGEST,
    "/properties/bound_draft/properties/text_lines/items": _VERBATIM,
    **{
        f"{_ITEM}/{index}/properties/{field}": _VERBATIM
        for index in range(len(g.ITEM_IDS))
        for field in ("free_text_notes_verbatim", "provenance")
    },
    **{f"{_SLOT}/{index}/properties/value": _VERBATIM for index in range(len(draft.SLOTS))},
}


def _schema() -> dict:
    return rb.build_ruling_schema()


def _errors(document: object) -> list:
    return list(Draft202012Validator(_schema()).iter_errors(document))


def _five_forms() -> dict[str, str]:
    messy = TEST_INPUT + ' with "a quote", a ' + chr(92) + " backslash" + chr(10) + "and a line"
    carried = {item: ("Let stand", None) for item in g.CARRIED_ITEMS}
    return {
        "all first labels": _answered(_first_labels()),
        "request only": _answered({"REQUEST": ("Run B", None)}),
        "typed owner target sha": _answered(
            {"OWNER": ("Other", messy), "TARGET": ("Other", TEST_INPUT), "SHA": ("Other", "x")}
        ),
        "neither run and carried": _answered({"REQUEST": ("Neither run", None)} | carried),
        "not representable": _answered(
            {"SHA": ("Other", TEST_INPUT + chr(0x1B))}, not_representable=frozenset({"SHA"})
        ),
    }


def test_the_ruling_schema_is_closed_and_validates_every_built_form() -> None:
    schema = _schema()
    Draft202012Validator.check_schema(schema)
    forms = _five_forms()
    assert len(forms) == 5
    records = {name: _build(text) for name, text in forms.items()}
    for name, record in records.items():
        assert _errors(record) == [], name
        for path in checks.dict_node_paths(record):
            mutated = checks.inject_at(record, path, "undeclared_key", "x")
            assert _errors(mutated), f"{name}: no rejection at {path}"
    assert checks.open_object_problems(schema) == []
    assert checks.unconstrained_string_pointers(schema) == []
    assert checks.name_shape_problems(schema) == []
    assert checks.discovery_id_problems(schema) == []
    opened = copy.deepcopy(schema)
    del opened["properties"]["bound_draft"]["additionalProperties"]
    assert checks.open_object_problems(opened)
    assert schema["$id"] == rb.SCHEMA_ID


def _mutants(base: dict) -> dict[str, dict]:
    """Ten deep copies of a valid record, each with exactly one incoherent change."""
    rows: dict[str, dict] = {}

    def make(name: str) -> dict:
        rows[name] = copy.deepcopy(base)
        return rows[name]

    make("unasked with a ruled value")["items"][2]["ruled_value"] = "PROPOSAL_CONFIRMED"
    make("not ruling now beside an option value")["items"][0]["selection_kind"] = "NOT_RULING_NOW"
    make("free text recorded on request")["items"][0]["ruled_value"] = "FREE_TEXT_RECORDED"
    make("other with no notes")["items"][5]["free_text_notes_verbatim"] = "none"
    make("offered option with quoted notes")["items"][1]["free_text_notes_verbatim"] = "x"
    make("open item that is ruled")["open_items"].append("REQUEST")
    make("bound draft status changed")["bound_draft"]["status"] = "APPLIED"
    owner = make("owner slot bound without typed text")["bound_draft"]["slots"][3]
    owner["state"], owner["value"] = "BOUND_FROM_TYPED_TEXT", "x"
    make("authorization status changed")["authorization_status"] = "RUN_AUTHORIZED"
    make("a twelfth item")["items"].append(copy.deepcopy(base["items"][-1]))
    return rows


def _mutant_base() -> dict:
    return _build(
        _answered(
            {
                "REQUEST": ("Run A", None),
                "TARGET": ("Confirm the proposal", None),
                "OWNER": ("Decline to give approval", None),
                "W1": ("Other", TEST_INPUT),
            }
        )
    )


def test_the_ruling_schema_rejects_an_incoherent_item() -> None:
    base = _mutant_base()
    assert _errors(base) == []
    rows = _mutants(base)
    assert len(rows) == 10
    for row, document in rows.items():
        assert document != base, row
        assert _errors(document) != [], row


def test_the_ruling_item_shapes_are_load_bearing(monkeypatch) -> None:
    base = _mutant_base()
    mutant = _mutants(base)["not ruling now beside an option value"]
    assert _errors(mutant) != []

    def kind_only(kind: str, selected: object, notes: object, value: object, prov: object) -> dict:
        return {"properties": {"selection_kind": {"const": kind}}}

    monkeypatch.setattr(rb, "_shape", kind_only)
    assert _errors(mutant) == []
    monkeypatch.undo()
    assert _errors(mutant) != []


def _node(schema: object, pointer: str) -> dict:
    node = schema
    for segment in pointer.strip("/").split("/"):
        node = node[int(segment)] if isinstance(node, list) else node[segment]
    return node  # type: ignore[return-value]


def test_the_ruling_schema_caps_are_pinned_by_measured_values() -> None:
    schema = _schema()
    measurement = json.loads(m.MEASUREMENT_PATH.read_bytes())
    assert checks.cap_problems(schema, cap_basis=CAP_BASIS, measurement=measurement) == []
    wide = copy.deepcopy(schema)
    wide["properties"]["checkpoint"]["properties"]["ruling_commit"]["pattern"] = r"^[0-9a-f]{39}$"
    assert checks.cap_problems(wide, cap_basis=CAP_BASIS, measurement=measurement)
    invented = copy.deepcopy(schema)
    notes = invented["properties"]["items"]["prefixItems"][0]["properties"]
    notes["free_text_notes_verbatim"]["maxLength"] = 10
    assert checks.cap_problems(invented, cap_basis=CAP_BASIS, measurement=measurement)
    verbatim = [pointer for pointer, basis in CAP_BASIS.items() if basis == _VERBATIM]
    assert len(verbatim) == 11 * 2 + 4 + 1
    for pointer in verbatim:
        node = _node(schema, pointer)
        assert node["pattern"] == checks.STRUCTURAL_PATTERN, pointer
        assert "maxLength" not in node, pointer


def _record_state() -> tuple[str, bool, bool]:
    text = g.CHECKPOINT_PATH.read_bytes().decode("utf-8")
    return g.checkpoint_state(text), rb.RECORD_PATH.exists(), rb.SCHEMA_PATH.exists()


def test_no_ruling_record_exists_while_the_checkpoint_is_unperformed() -> None:
    state, record_present, schema_present = _record_state()
    if state == "NOT_PERFORMED":
        assert not record_present
        assert not schema_present
        return
    assert record_present == schema_present
    if record_present:
        record = json.loads(rb.RECORD_PATH.read_bytes())
        assert rb.binding_problems(record, repository_root=g.REPO_ROOT) == []


def _control_record(ruling_commit: str) -> dict:
    record = copy.deepcopy(_mutant_base())
    record["checkpoint"]["ruling_commit"] = ruling_commit
    return record


def _ruling_commit_of(name: str) -> str:
    path = g.REPO_ROOT / "docs" / "demo3" / name
    return json.loads(path.read_bytes())["checkpoint"]["ruling_commit"]


def test_the_binding_check_refuses_a_commit_that_is_not_the_ruling_commit() -> None:
    other = "changed a path other than the checkpoint record"
    for name in ("CRITERIA_RULING_RECORD.json", "DESIGN_RULING_RECORD.json"):
        commit = _ruling_commit_of(name)
        problems = rb.binding_problems(_control_record(commit), repository_root=g.REPO_ROOT)
        assert problems, name
        assert any(other in problem for problem in problems), name
    unreadable = rb.binding_problems(_control_record("0" * 40), repository_root=g.REPO_ROOT)
    assert unreadable
    assert any("cannot be read" in problem for problem in unreadable)
    head = reader.resolve_head_commit(repository_root=g.REPO_ROOT)
    digest = _sha(g.CHECKPOINT_PATH.read_bytes())
    fine = _control_record(head)
    fine["checkpoint"]["sha256_at_ruling_commit"] = digest
    differs = "checkpoint sha256 at the ruling commit differs"
    assert not any(differs in p for p in rb.binding_problems(fine, repository_root=g.REPO_ROOT))
    drifted = copy.deepcopy(fine)
    flipped = "1" if digest[0] == "0" else "0"
    drifted["checkpoint"]["sha256_at_ruling_commit"] = flipped + digest[1:]
    reported = rb.binding_problems(drifted, repository_root=g.REPO_ROOT)
    assert any(differs in problem for problem in reported)
    assert rb.binding_problems({}, repository_root=g.REPO_ROOT)


def test_the_changed_path_comparison_is_load_bearing(monkeypatch) -> None:
    other = "changed a path other than the checkpoint record"
    record = _control_record(_ruling_commit_of("CRITERIA_RULING_RECORD.json"))
    root = g.REPO_ROOT
    assert any(other in p for p in rb.binding_problems(record, repository_root=root))
    monkeypatch.setattr(rb, "_other_paths", lambda changed: [])
    assert not any(other in p for p in rb.binding_problems(record, repository_root=root))
    monkeypatch.undo()
    assert any(other in p for p in rb.binding_problems(record, repository_root=root))


def test_the_ruling_builder_module_imports_no_network_capable_module(tmp_path: Path) -> None:
    module = Path(rb.__file__).resolve()
    assert imports.import_problems(module, repository_root=g.REPO_ROOT, strict=False) == []
    sibling = tmp_path / "tests" / "planted_sibling.py"
    sibling.parent.mkdir()
    sibling.write_bytes(b"import urllib.request\n")
    reached = imports.import_problems(sibling, repository_root=tmp_path, strict=False)
    assert reached == ["planted_sibling.py: network-capable import urllib"]


# ---------------------------------------------------------------------------------------------
# Pre-gate review-fix round (CR38-W1): the bound draft carries the typed text as typed
# ---------------------------------------------------------------------------------------------


def _typed_for(item: str) -> str:
    return TEST_INPUT + ' with "' + item + '" ' + chr(92) + " and  interior  spaces end"


def test_the_bound_draft_carries_each_typed_slot_text_as_typed() -> None:
    pairs = (("OWNER", draft.SLOT_OWNER), ("TARGET", draft.SLOT_TARGET), ("SHA", draft.SLOT_SHA))
    for item, slot in pairs:
        typed = _typed_for(item)
        record = _build(_answered({item: ("Other", typed)}))
        row = _slots(record)[slot]
        assert row["state"] == "BOUND_FROM_TYPED_TEXT", item
        assert row["value"] == typed, item
        lines = record["bound_draft"]["text_lines"]
        assert any(typed in line for line in lines), item
        assert not any(g.encode_notes(typed) in line for line in lines), item
        stored = _entries(record)[item]["free_text_notes_verbatim"]
        assert stored == g.encode_notes(typed), item


def test_a_typed_slot_text_off_one_line_is_refused_not_bound() -> None:
    for item, slot in (("OWNER", draft.SLOT_OWNER), ("TARGET", draft.SLOT_TARGET)):
        for breaker in (chr(10), chr(9), chr(13)):
            typed = TEST_INPUT + " first" + breaker + "second"
            row = _slots(_build(_answered({item: ("Other", typed)})))[slot]
            assert (row["state"], row["value"]) == ("UNBOUND_VALUE_REFUSED", slot), (item, breaker)


def test_the_ruling_builder_refuses_a_malformed_record_state() -> None:
    skeleton = _skeleton()
    lines = skeleton.split("\n")
    cut = lines.index(g._heading_line(g.ITEM_IDS[3]))
    forms = {"empty text": "", "cut after the third item": "\n".join(lines[:cut])}
    for label, form in forms.items():
        assert g.checkpoint_state(form) == "MALFORMED", label
        assert _refusal_of(form) == "CheckpointMalformedError", label
        with pytest.raises(rb.CheckpointMalformedError):
            _build(form)
    assert _refusal_of(skeleton) == "CheckpointNotPerformedError"


# ---------------------------------------------------------------------------------------------
# Pre-gate review-fix round (CR38-W7): the build path runs record_problems
# ---------------------------------------------------------------------------------------------


def _record_edit_forms() -> dict[str, str]:
    ruled = _answered({"REQUEST": ("Run A", None)})
    header = g.checkpoint_header(ruled)
    target_presented = "**Presented in:** 38-REVIEW-PACKET.md " + g.SECTION + " TARGET"
    assert target_presented in ruled
    return {
        "altered question": ruled.replace(g.QUESTIONS["REQUEST"], g.QUESTIONS["REQUEST"] + "!", 1),
        "crlf line endings": ruled.replace("\n", "\r\n"),
        "edited header": ruled.replace(header, header + " An added sentence.", 1),
        "edited unruled block": ruled.replace(
            target_presented, target_presented + "\nAn added line in an unruled block.", 1
        ),
    }


def test_the_ruling_builder_runs_record_problems_before_building() -> None:
    sound = _answered({"REQUEST": ("Run A", None)})
    assert g.record_problems(sound) == []
    assert _refusal_of(sound) is None
    forms = _record_edit_forms()
    assert len(forms) == 4
    for label, form in forms.items():
        assert g.record_problems(form) != [], label
        assert g.checkpoint_state(form) == "PERFORMED", label
        assert _refusal_of(form) == "CheckpointMalformedError", label


# ---------------------------------------------------------------------------------------------
# Pre-gate review-fix round (CR38-W1 follow-up): values the slot schema cannot hold are refused
# ---------------------------------------------------------------------------------------------


def _owner_record(typed: str) -> dict:
    return _build(_answered({"OWNER": ("Other", typed)}))


def test_an_edge_whitespace_slot_value_is_refused_and_the_record_validates() -> None:
    forms = {
        "leading space": " " + TEST_INPUT + " with a leading space",
        "trailing space": TEST_INPUT + " with a trailing space ",
        "leading no-break space": chr(0xA0) + TEST_INPUT + " nbsp",
        "trailing ideographic space": TEST_INPUT + " wide" + chr(0x3000),
    }
    for label, typed in forms.items():
        if not (typed[0] == " " or typed[-1] == " "):
            # A non-ASCII edge space is refused at record time (CR38R2-C1).
            with pytest.raises(g.AnswerRefusedError):
                _answered({"OWNER": ("Other", typed)})
            continue
        text = _answered({"OWNER": ("Other", typed)})
        record = _build(text)
        row = _slots(record)[draft.SLOT_OWNER]
        assert (row["state"], row["value"]) == ("UNBOUND_VALUE_REFUSED", draft.SLOT_OWNER), label
        assert g.decoded_notes(text, "OWNER") == typed, label
        stored = _entries(record)["OWNER"]["free_text_notes_verbatim"]
        assert g.decode_notes(stored) == typed, label
        assert _errors(record) == [], label


def test_other_plausible_typed_values_bind_and_validate_against_the_slot_schema() -> None:
    forms = {
        "accented": TEST_INPUT + " caf" + chr(0xE9),
        "curly quotes": TEST_INPUT + " " + chr(0x201C) + "quoted" + chr(0x201D),
        "very long": TEST_INPUT + " " + "word " * 2000 + "end",
        "interior no-break space": TEST_INPUT + " a" + chr(0xA0) + "b",
    }
    for label, typed in forms.items():
        record = _owner_record(typed)
        row = _slots(record)[draft.SLOT_OWNER]
        assert (row["state"], row["value"]) == ("BOUND_FROM_TYPED_TEXT", typed), label
        assert _errors(record) == [], label


# ---------------------------------------------------------------------------------------------
# Round 2 (CR38R2-C1): what apply_answers records must build and validate against the schema
# ---------------------------------------------------------------------------------------------

NON_ASCII_EDGE_SPACES: Final[tuple[int, ...]] = (
    0xA0,
    0x1680,
    *range(0x2000, 0x200B),
    0x202F,
    0x205F,
    0x3000,
)
EDGE_ITEMS: Final[tuple[str, ...]] = ("OWNER", "TARGET", "CARRIED_CODE")


def test_a_non_ascii_edge_space_is_refused_at_record_time_not_after_the_ruling() -> None:
    for code in NON_ASCII_EDGE_SPACES:
        space = chr(code)
        assert space.isspace() and space != " ", hex(code)
        for edge, typed in (("leading", space + TEST_INPUT), ("trailing", TEST_INPUT + space)):
            with pytest.raises(g.NotesNotRepresentableError):
                g.encode_notes(typed)
            for item in EDGE_ITEMS:
                label = (hex(code), edge, item)
                with pytest.raises(g.AnswerRefusedError) as caught:
                    _answered({item: ("Other", typed)})
                assert isinstance(caught.value.__cause__, g.NotesNotRepresentableError), label
                flagged = _answered({item: ("Other", typed)}, not_representable=frozenset({item}))
                assert g.selection_kind(flagged, item) == "OTHER_NOT_REPRESENTABLE", label
                assert g.ruled_value(flagged, item) == "NOT_RULED", label
                assert g.record_problems(flagged) == [], label
                record = _build(flagged)
                assert _errors(record) == [], label
                assert item in record["open_items"], label


def test_an_interior_no_break_space_is_recorded_builds_and_validates() -> None:
    typed = TEST_INPUT + " a" + chr(0xA0) + "b"
    for item in EDGE_ITEMS:
        text = _answered({item: ("Other", typed)})
        assert g.record_problems(text) == [], item
        assert g.decoded_notes(text, item) == typed, item
        assert _errors(_build(text)) == [], item


def _typed_classes(item: str) -> dict[str, str]:
    backslash = chr(92)
    return {
        "double quotes": TEST_INPUT + ' says "yes" and "no"',
        "backslash": TEST_INPUT + " a " + backslash + " b " + backslash + backslash,
        "interior newline": TEST_INPUT + " one" + chr(10) + "two",
        "interior tab": TEST_INPUT + " one" + chr(9) + "two",
        "ASCII leading space": " " + TEST_INPUT + " lead",
        "ASCII trailing space": TEST_INPUT + " trail ",
        "accented": TEST_INPUT + " caf" + chr(0xE9) + " na" + chr(0xEF) + "ve",
        "curly quotes": TEST_INPUT + " " + chr(0x201C) + "q" + chr(0x201D) + " " + chr(0x2019),
        "5000 characters": (TEST_INPUT + " ").ljust(4999, "x") + "z",
        "offered label": g.OFFERED_OPTIONS[item][0],
        "literal backslash s": TEST_INPUT + " " + backslash + "s literal",
        "literal backslash n": TEST_INPUT + " " + backslash + "n literal",
        "interior no-break space": TEST_INPUT + " a" + chr(0xA0) + "b",
    }


def test_every_recorded_typed_text_class_builds_and_validates_against_the_schema() -> None:
    for item in ("REQUEST", "TARGET", "SHA", "OWNER", "SCOPE", "CARRIED_CODE"):
        classes = _typed_classes(item)
        assert len(classes) == 13
        for label, typed in classes.items():
            text = _answered({item: ("Other", typed)})
            assert g.record_problems(text) == [], (item, label)
            assert g.decoded_notes(text, item) == typed, (item, label)
            record = _build(text)
            assert _errors(record) == [], (item, label)
