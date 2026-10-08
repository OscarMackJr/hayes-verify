"""D36-01 ruled-criteria record tests (36-09): the record is bound to the ruling commit.

The record is built by code from the checkpoint record's blob at its ruling commit. These tests bind
it to that commit, check that it transcribes the checkpoint verbatim, that only an offered label
maps to a value, that the criteria object is a well-formed evaluator input, and that an unperformed
checkpoint is refused.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_criteria_ruling_record.py
"""

from __future__ import annotations

import copy
import hashlib
import json
import re
from typing import Final

import demo3_criteria_builder as cb
import demo3_criteria_gate as g
import demo3_field_measurement as m
import demo3_schema_checks as checks
import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo3_control_evaluators as ev

# 36-18's last commit (K3), as 36-18-SUMMARY.md records it.
PACKET_COMMIT_K: Final[str] = "1e27cfa3ee64f31d2134df396e3d5bd64db1ea63"

_COMMIT = "MEASURED:ACCEPTANCE_RECORD:checkpoint.ruling_commit"
_DIGEST = "MEASURED:ACCEPTANCE_RECORD:checkpoint.sha256_at_ruling_commit"
_NOTES = "NO_REAL_EXEMPLAR:CHECKPOINT_VERBATIM_TEXT"
CAP_BASIS: Final[dict[str, str]] = {
    "/properties/checkpoint/properties/ruling_commit": _COMMIT,
    "/properties/checkpoint/properties/sha256_at_ruling_commit": _DIGEST,
    "/properties/design_record/properties/sha256": _DIGEST,
    "/properties/review_packet/properties/commit": _COMMIT,
    "/properties/review_packet/properties/sha256": _DIGEST,
    **{
        f"/properties/items/prefixItems/{index}/properties/free_text_notes_verbatim": _NOTES
        for index in range(len(g.ITEM_IDS))
    },
}

_PLACEHOLDER_SHA: Final[str] = "0" * 64
_PLACEHOLDER_COMMIT: Final[str] = "0" * 40


def _raw_record() -> bytes:
    return cb.RECORD_PATH.read_bytes()


def _record() -> dict:
    return json.loads(_raw_record())


def _schema() -> dict:
    return json.loads(cb.SCHEMA_PATH.read_bytes())


def _errors(schema: dict, document: object) -> list:
    return list(Draft202012Validator(schema).iter_errors(document))


def _head() -> str:
    return reader.resolve_head_commit(repository_root=m.REPO_ROOT)


def _rows() -> list:
    return g.load_design_record()["rows"]


def _checkpoint_text_at(commit: str) -> str:
    return cb.blob_bytes_at(commit, g.CHECKPOINT_RELATIVE_PATH).decode("utf-8")


def _build(text: str) -> dict:
    return cb.build_criteria_record(
        text,
        ruling_commit=_PLACEHOLDER_COMMIT,
        checkpoint_sha256=_PLACEHOLDER_SHA,
        design_record_sha256=_PLACEHOLDER_SHA,
        packet_sha256=_PLACEHOLDER_SHA,
        packet_commit=_PLACEHOLDER_COMMIT,
        rows=_rows(),
    )


def test_criteria_record_binds_to_the_ruling_commit() -> None:
    raw = _raw_record()
    assert b"\r" not in raw
    record = json.loads(raw)
    ruling = record["checkpoint"]["ruling_commit"]
    assert reader.is_ancestor(ruling, _head(), repository_root=m.REPO_ROOT)
    parents = reader.read_commit(ruling, repository_root=m.REPO_ROOT)["parents"]
    assert len(parents) == 1
    changed = reader.diff_tree_blobs(parents[0], ruling, repository_root=m.REPO_ROOT)
    assert sorted(changed) == [g.CHECKPOINT_RELATIVE_PATH]
    blob_raw = cb.blob_bytes_at(ruling, g.CHECKPOINT_RELATIVE_PATH)
    digest = hashlib.sha256(blob_raw).hexdigest()
    assert digest == record["checkpoint"]["sha256_at_ruling_commit"]
    assert digest == hashlib.sha256(g.CHECKPOINT_PATH.read_bytes()).hexdigest()
    rebuilt = cb.build_from_commits(
        ruling_commit=ruling, packet_commit=record["review_packet"]["commit"]
    )
    assert raw == checks.canonical_text(rebuilt).encode("utf-8")
    drifted = copy.deepcopy(record)
    flipped = "1" if digest[0] == "0" else "0"
    drifted["checkpoint"]["sha256_at_ruling_commit"] = flipped + digest[1:]
    assert drifted["checkpoint"]["sha256_at_ruling_commit"] != digest
    assert raw != checks.canonical_text(drifted).encode("utf-8")


def test_the_criteria_record_is_judged_against_the_checkpoint_at_head() -> None:
    ruling = _record()["checkpoint"]["ruling_commit"]
    at_head = cb.blob_bytes_at(_head(), g.CHECKPOINT_RELATIVE_PATH)
    at_ruling = cb.blob_bytes_at(ruling, g.CHECKPOINT_RELATIVE_PATH)
    assert at_head == at_ruling
    assert at_head == g.CHECKPOINT_PATH.read_bytes()


def test_the_built_record_transcribes_the_checkpoint_verbatim() -> None:
    record = _record()
    text = _checkpoint_text_at(record["checkpoint"]["ruling_commit"])
    selections = g.ruled_selection(text)
    assert [entry["item_id"] for entry in record["items"]] == list(g.ITEM_IDS)
    for entry in record["items"]:
        item = entry["item_id"]
        question = g.asked_question(text, item)
        labels = g.offered_labels(text, item)
        notes = g.free_text_notes(text, item)
        selected = selections[item]
        assert entry["question_as_asked"] == (question or cb.NOT_YET_ASKED)
        assert entry["options_offered"] == list(labels or ())
        assert entry["option_selected_verbatim"] == (selected or cb.NOT_YET_RULED)
        if question is None or selected is None:
            assert entry["free_text_notes_verbatim"] == cb.NOT_YET_RULED
        else:
            assert entry["free_text_notes_verbatim"] == (notes if notes is not None else "none")
    altered = copy.deepcopy(record)
    altered["items"][0]["question_as_asked"] += " "
    assert _errors(_schema(), altered)


def test_ruled_values_follow_the_label_map_and_never_map_free_text() -> None:
    for item in g.ITEM_IDS:
        assert cb.OTHER_LABEL not in g.LABEL_TO_VALUE[item], item
        assert g.mapped_value(item, cb.OTHER_LABEL) == ev.NOT_RULED, item
        assert g.mapped_value(item, "a condition typed by the developer") == ev.NOT_RULED, item
        assert g.mapped_value(item, None) == ev.NOT_RULED, item
        assert g.mapped_value(item, g.NOT_RULING_NOW) == ev.NOT_RULED, item
    record = _record()
    for entry in record["items"]:
        item = entry["item_id"]
        if entry["selection_kind"] == "OFFERED_OPTION":
            expected = g.LABEL_TO_VALUE[item][entry["option_selected_verbatim"]]
        else:
            expected = ev.NOT_RULED
        assert entry["ruled_value"] == expected, item
    skeleton = g.render_checkpoint_skeleton()
    variant = g.ruled_variant(
        skeleton,
        {
            "CRITERION_009": g.OFFERED_OPTIONS["CRITERION_009"][0],
            "CRITERION_010": cb.OTHER_LABEL,
            "CRITERION_011": g.NOT_RULING_NOW,
            "REVIEW_COUNT_010": g.OFFERED_OPTIONS["REVIEW_COUNT_010"][1],
        },
        {"CRITERION_010": "a condition typed by the developer"},
    )
    built = _build(variant)
    entries = {entry["item_id"]: entry for entry in built["items"]}
    assert entries["CRITERION_009"]["ruled_value"] == ev.ADMITTED
    assert entries["CRITERION_010"]["selection_kind"] == "OTHER_FREE_TEXT"
    assert entries["CRITERION_010"]["ruled_value"] == ev.NOT_RULED
    assert entries["CRITERION_010"]["free_text_notes_verbatim"] == (
        "a condition typed by the developer"
    )
    assert entries["CRITERION_011"]["selection_kind"] == "NOT_RULING_NOW"
    assert entries["CRITERION_011"]["ruled_value"] == ev.NOT_RULED
    assert entries["REVIEW_COUNT_010"]["ruled_value"] == g.offered_values("REVIEW_COUNT_010")[1]
    for unasked in ("CRITERION_012", "PATTERN_042", "READING_039"):
        assert entries[unasked]["selection_kind"] == "NOT_ASKED"
        assert entries[unasked]["ruled_value"] == ev.NOT_RULED
    assert built["criteria"]["EMS-CTRL-010"]["decision"] == ev.NOT_RULED
    assert built["criteria"]["EMS-CTRL-010"]["ruled_values"][ev.REVIEW_COUNT] == (
        g.offered_values("REVIEW_COUNT_010")[1]
    )
    assert built["ruled_items"] == ["CRITERION_009", "REVIEW_COUNT_010"]
    assert built["open_items"] == [
        item for item in g.ITEM_IDS if item not in ("CRITERION_009", "REVIEW_COUNT_010")
    ]


def test_the_criteria_builder_refuses_an_unperformed_checkpoint() -> None:
    with pytest.raises(cb.CheckpointNotPerformedError):
        _build(g.render_checkpoint_skeleton())
    assert issubclass(cb.CheckpointNotPerformedError, ValueError)
    assert issubclass(cb.CheckpointMalformedError, ValueError)


def _refusal_of(text: str) -> str | None:
    try:
        _build(text)
    except Exception as error:  # noqa: BLE001 - the class name is the thing under test
        return type(error).__name__
    return None


def _refusal_message(text: str) -> str:
    try:
        _build(text)
    except Exception as error:  # noqa: BLE001
        return str(error)
    return ""


def _with_raw_notes(text: str, item: str, raw: str) -> str:
    lines = g._normalise(text).split("\n")
    start, end = g._item_blocks(lines)[item]
    for index in range(start, end):
        if lines[index].startswith(g._NOTES_LABEL):
            lines[index] = g._NOTES_LABEL + raw
            return "\n".join(lines)
    raise AssertionError(f"{item}: no notes line to replace")


def test_notes_beside_an_offered_selection_are_refused() -> None:
    at_r = _checkpoint_text_at(_record()["checkpoint"]["ruling_commit"])
    note = "only if X"
    beside = "free-text notes beside a selection other than Other"
    admit = "Admit as proposed"
    item = "CRITERION_010"

    assert _refusal_of(at_r) is None
    assert _build(at_r)["checkpoint"]["ruling_commit"] == _PLACEHOLDER_COMMIT

    refused = {
        "offered_option_with_notes": (item, admit),
        "do_not_admit_with_notes": (item, "Do not admit"),
        "not_ruling_now_with_notes": (item, g.NOT_RULING_NOW),
        "value_item_with_notes": ("REVIEW_COUNT_010", g.OFFERED_OPTIONS["REVIEW_COUNT_010"][1]),
    }
    for row, (name, label) in refused.items():
        variant = g.ruled_variant(at_r, {name: label}, {name: note})
        assert _refusal_of(variant) == "CheckpointMalformedError", row
        assert f"{name}: {beside}" in _refusal_message(variant), row

    quoted_none = g.ruled_variant(at_r, {item: admit}, {item: "none"})
    assert _refusal_of(quoted_none) == "CheckpointMalformedError", "quoted_none"
    assert f"{item}: {beside}" in _refusal_message(quoted_none), "quoted_none"

    raw_texts = {
        "unquoted_note": "only if X",
        "inner_quote": '"only "if" X"',
        "quote_then_trailing_space": '"only if X" ',
        "single_quotes": "'only if X'",
        "none_then_text": "none, but only if X",
    }
    for row, raw in raw_texts.items():
        variant = _with_raw_notes(g.ruled_variant(at_r, {item: admit}), item, raw)
        assert _refusal_of(variant) == "CheckpointMalformedError", row
        assert f"{item}: {beside}" in _refusal_message(variant), row
        other = _with_raw_notes(g.ruled_variant(at_r, {item: cb.OTHER_LABEL}), item, raw)
        assert _refusal_of(other) == "CheckpointMalformedError", "other_" + row
        assert f"{item}: selection 'Other' without free-text notes" in _refusal_message(other)

    other_noted = g.ruled_variant(at_r, {item: cb.OTHER_LABEL}, {item: note})
    assert _refusal_of(other_noted) is None
    entry = {e["item_id"]: e for e in _build(other_noted)["items"]}[item]
    assert entry["selection_kind"] == "OTHER_FREE_TEXT"
    assert entry["free_text_notes_verbatim"] == note
    assert entry["ruled_value"] == ev.NOT_RULED
    assert item in _build(other_noted)["open_items"]

    plain = g.ruled_variant(at_r, {item: "Do not admit"})
    assert _refusal_of(plain) is None
    assert {e["item_id"]: e for e in _build(plain)["items"]}[item]["ruled_value"] == (
        g.LABEL_TO_VALUE[item]["Do not admit"]
    )

    assert _refusal_of(g.render_checkpoint_skeleton()) == "CheckpointNotPerformedError"


def test_the_criteria_object_is_a_well_formed_evaluator_input() -> None:
    criteria = _record()["criteria"]
    assert list(criteria) == list(g.ASKED_CONTROLS)
    assert len(criteria) == 16
    by_control = {row["control_id"]: row for row in _rows()}
    for control_id, entry in criteria.items():
        assert sorted(entry) == ["comparison_kind", "decision", "expected", "ruled_values"]
        assert entry["decision"] in ev.CRITERION_DECISIONS
        proposal = by_control[control_id]["proposal"]
        assert entry["comparison_kind"] == proposal["comparison_kind"]
        assert entry["expected"] == proposal["expected"]
        assert sorted(entry["ruled_values"]) == sorted(ev.REQUIRED_VALUE_IDS.get(control_id, ()))
        assert ev.criterion_availability_code(control_id, entry) != "CRITERIA_MALFORMED"
    assert ev.criterion_availability_code("EMS-CTRL-009", {"decision": "ADMITTED"}) == (
        "CRITERIA_MALFORMED"
    )


def test_every_ruled_value_is_an_offered_value_of_its_item() -> None:
    raw = _raw_record()
    assert b"SYNTHETIC_ONLY_" not in raw
    record = json.loads(raw)
    for entry in record["items"]:
        item = entry["item_id"]
        allowed = [*g.offered_values(item), ev.NOT_RULED]
        if item in g.CRITERION_ITEMS:
            allowed = list(ev.CRITERION_DECISIONS)
        assert entry["ruled_value"] in allowed, item
    for item in g.VALUE_ITEMS:
        control_id, value_id = g.ITEM_TARGETS[item]
        value = record["criteria"][control_id]["ruled_values"][value_id]
        assert value in [*g.offered_values(item), ev.NOT_RULED], item
    invented = copy.deepcopy(record)
    invented["criteria"]["EMS-CTRL-042"]["ruled_values"][ev.PATTERN] = "SYNTHETIC_ONLY_literal"
    assert _errors(_schema(), invented)


def test_the_record_cites_the_frozen_design_record_and_the_packet_at_k() -> None:
    record = _record()
    design = record["design_record"]
    assert design["path"] == g.DESIGN_RECORD_RELATIVE_PATH
    assert design["sha256"] == g.FROZEN_DESIGN_RECORD_SHA256
    assert design["sha256"] == g.file_sha256()
    packet = record["review_packet"]
    assert packet["path"] == g.PACKET_RELATIVE_PATH
    assert packet["commit"] == PACKET_COMMIT_K
    assert reader.is_ancestor(
        PACKET_COMMIT_K, record["checkpoint"]["ruling_commit"], repository_root=m.REPO_ROOT
    )
    at_k = cb.blob_bytes_at(PACKET_COMMIT_K, g.PACKET_RELATIVE_PATH)
    assert packet["sha256"] == hashlib.sha256(at_k).hexdigest()
    assert packet["sha256"] == hashlib.sha256(g.PACKET_PATH.read_bytes()).hexdigest()


def test_the_criteria_record_validates_against_its_closed_schema() -> None:
    schema, record = _schema(), _record()
    Draft202012Validator.check_schema(schema)
    assert _errors(schema, record) == []
    assert schema["$id"].endswith("demo3/criteria_ruling.schema.json")
    assert schema == cb.build_criteria_schema()
    assert cb.SCHEMA_PATH.read_bytes() == checks.canonical_text(schema).encode("utf-8")
    foreign = copy.deepcopy(record)
    foreign["items"][0]["ruled_value"] = "ADMIT_EVERYTHING"
    assert _errors(schema, foreign)
    reordered = copy.deepcopy(record)
    reordered["items"] = list(reversed(reordered["items"]))
    assert _errors(schema, reordered)
    unoffered = copy.deepcopy(record)
    unoffered["criteria"]["EMS-CTRL-010"]["decision"] = "ADMIT_EVERYTHING"
    assert _errors(schema, unoffered)
    short = copy.deepcopy(record)
    del short["criteria"]["EMS-CTRL-079"]
    assert _errors(schema, short)


def test_every_object_level_rejects_an_undeclared_key() -> None:
    record, schema = _record(), _schema()
    paths = checks.dict_node_paths(record)
    assert len(paths) == 1 + 3 + len(g.ITEM_IDS) + 1 + len(g.ASKED_CONTROLS) * 2
    for path in paths:
        mutated = checks.inject_at(record, path, "undeclared_key", "x")
        assert _errors(schema, mutated), f"no rejection at {path}"
    assert checks.open_object_problems(schema) == []
    opened = copy.deepcopy(schema)
    del opened["properties"]["criteria"]["additionalProperties"]
    assert checks.open_object_problems(opened)


def test_the_criteria_schema_caps_are_pinned_by_measured_values() -> None:
    schema = _schema()
    measurement = json.loads(m.MEASUREMENT_PATH.read_bytes())
    assert checks.cap_problems(schema, cap_basis=CAP_BASIS, measurement=measurement) == []
    capped = copy.deepcopy(schema)
    capped["properties"]["checkpoint"]["properties"]["ruling_commit"]["pattern"] = (
        r"^[0-9a-f]{64}$"
    )
    assert checks.cap_problems(capped, cap_basis=CAP_BASIS, measurement=measurement)
    invented = copy.deepcopy(schema)
    note = invented["properties"]["items"]["prefixItems"][0]["properties"]
    note["free_text_notes_verbatim"]["maxLength"] = 10
    assert checks.cap_problems(invented, cap_basis=CAP_BASIS, measurement=measurement)


def test_no_bare_supported_word_in_the_criteria_record() -> None:
    word = re.compile(r"(?i)\b" + "support" + "ed" + r"\b")
    for path in (cb.RECORD_PATH, cb.SCHEMA_PATH):
        text = path.read_bytes().decode("utf-8")
        assert word.search(text) is None, path.name
    builder = (m.REPO_ROOT / "tests" / "demo3_criteria_builder.py").read_bytes().decode("utf-8")
    assert word.search(builder) is None
    assert word.search("a " + "support" + "ed claim") is not None


def _incoherent_rows(record: dict) -> dict[str, dict]:
    """CR36-W2: ten deep copies of the record, each with exactly one incoherent change."""
    first, second = "CRITERION_009", "CRITERION_010"
    review = g.offered_values("REVIEW_COUNT_010")
    current = record["criteria"]["EMS-CTRL-010"]["ruled_values"][ev.REVIEW_COUNT]
    other_count = next(v for v in review if v != current)
    rows: dict[str, dict] = {}

    def make(name: str) -> dict:
        rows[name] = copy.deepcopy(record)
        return rows[name]

    def unasked(entry: dict) -> None:
        entry["selection_kind"] = "NOT_ASKED"
        entry["option_selected_verbatim"] = cb.NOT_YET_RULED
        entry["free_text_notes_verbatim"] = cb.NOT_YET_RULED

    entry = make("unasked_with_ruled_value")["items"][0]
    unasked(entry)
    entry["question_as_asked"], entry["options_offered"] = cb.NOT_YET_ASKED, []
    make("not_ruling_now_beside_a_selection")["items"][0]["selection_kind"] = "NOT_RULING_NOW"
    contradicting = make("value_contradicts_selection")
    contradicting["items"][0]["ruled_value"] = "NOT_ADMITTED"
    contradicting["criteria"]["EMS-CTRL-009"]["decision"] = "NOT_ADMITTED"
    make("notes_beside_an_offered_option")["items"][0]["free_text_notes_verbatim"] = "only if X"
    entry = make("other_with_a_value")["items"][0]
    entry["selection_kind"], entry["option_selected_verbatim"] = "OTHER_FREE_TEXT", cb.OTHER_LABEL
    entry["free_text_notes_verbatim"] = "x"
    make("criteria_decision_contradicts_item")["criteria"]["EMS-CTRL-009"]["decision"] = (
        "NOT_ADMITTED"
    )
    make("criteria_value_contradicts_item")["criteria"]["EMS-CTRL-010"]["ruled_values"][
        ev.REVIEW_COUNT
    ] = other_count
    make("listed_open_and_ruled")["open_items"] = [first]
    make("ruled_but_listed_nowhere")["ruled_items"].remove(first)
    quiet = make("unasked_kind_with_a_recorded_question")
    unasked(quiet["items"][0])
    quiet["items"][0]["ruled_value"] = ev.NOT_RULED
    quiet["criteria"]["EMS-CTRL-009"]["decision"] = ev.NOT_RULED
    quiet["ruled_items"].remove(first)
    quiet["open_items"] = [first]
    assert second in quiet["ruled_items"]
    return rows


def test_the_criteria_schema_rejects_an_incoherent_item() -> None:
    schema, record = _schema(), _record()
    assert _errors(schema, record) == []
    variant = g.ruled_variant(
        g.render_checkpoint_skeleton(),
        {
            "CRITERION_009": g.OFFERED_OPTIONS["CRITERION_009"][0],
            "CRITERION_010": cb.OTHER_LABEL,
            "CRITERION_011": g.NOT_RULING_NOW,
            "REVIEW_COUNT_010": g.OFFERED_OPTIONS["REVIEW_COUNT_010"][1],
        },
        {"CRITERION_010": "a condition typed by the developer"},
    )
    assert _errors(schema, _build(variant)) == []
    rows = _incoherent_rows(record)
    assert len(rows) == 10
    for row, document in rows.items():
        assert _errors(schema, document) != [], row
