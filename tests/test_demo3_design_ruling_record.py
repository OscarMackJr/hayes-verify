"""DESIGN-03 ruling-record tests (34-07): the record is bound to the ruling commit.

The record is built by code from the checkpoint record's blob at its ruling commit. These tests
bind it to that commit, check that it transcribes the checkpoint verbatim, that only an offered
label maps to a fork value, and that an unperformed checkpoint is refused.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_design_ruling_record.py
"""

from __future__ import annotations

import copy
import hashlib
import json
import re
from typing import Final

import demo3_design_gate as g
import demo3_field_measurement as m
import demo3_ruling_builder as rb
import demo3_schema_checks as checks
import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo3_support_derivation as d

# 34-05's last commit, as 34-05-SUMMARY.md records it.
PACKET_COMMIT_K: Final[str] = "6e7974d7f93c974bd10740fcc8a56af32984f4d6"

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
    return rb.RECORD_PATH.read_bytes()


def _record() -> dict:
    return json.loads(_raw_record())


def _schema() -> dict:
    return json.loads(rb.SCHEMA_PATH.read_bytes())


def _errors(schema: dict, document: object) -> list:
    return list(Draft202012Validator(schema).iter_errors(document))


def _head() -> str:
    return reader.resolve_head_commit(repository_root=m.REPO_ROOT)


def _checkpoint_text_at(commit: str) -> str:
    return rb.blob_bytes_at(commit, g.CHECKPOINT_RELATIVE_PATH).decode("utf-8")


def _build(text: str) -> dict:
    return rb.build_ruling_record(
        text,
        ruling_commit=_PLACEHOLDER_COMMIT,
        checkpoint_sha256=_PLACEHOLDER_SHA,
        design_record_sha256=_PLACEHOLDER_SHA,
        packet_sha256=_PLACEHOLDER_SHA,
        packet_commit=_PLACEHOLDER_COMMIT,
    )


def test_ruling_record_binds_to_the_ruling_commit() -> None:
    raw = _raw_record()
    assert b"\r" not in raw
    record = json.loads(raw)
    ruling = record["checkpoint"]["ruling_commit"]
    assert reader.is_ancestor(ruling, _head(), repository_root=m.REPO_ROOT)
    parents = reader.read_commit(ruling, repository_root=m.REPO_ROOT)["parents"]
    assert len(parents) == 1
    changed = reader.diff_tree_blobs(parents[0], ruling, repository_root=m.REPO_ROOT)
    assert sorted(changed) == [g.CHECKPOINT_RELATIVE_PATH]
    blob_raw = rb.blob_bytes_at(ruling, g.CHECKPOINT_RELATIVE_PATH)
    digest = hashlib.sha256(blob_raw).hexdigest()
    assert digest == record["checkpoint"]["sha256_at_ruling_commit"]
    assert digest == hashlib.sha256(g.CHECKPOINT_PATH.read_bytes()).hexdigest()
    rebuilt = rb.build_from_commits(
        ruling_commit=ruling, packet_commit=record["review_packet"]["commit"]
    )
    assert raw == checks.canonical_text(rebuilt).encode("utf-8")
    drifted = copy.deepcopy(record)
    flipped = "1" if digest[0] == "0" else "0"
    drifted["checkpoint"]["sha256_at_ruling_commit"] = flipped + digest[1:]
    assert drifted["checkpoint"]["sha256_at_ruling_commit"] != digest
    assert raw != checks.canonical_text(drifted).encode("utf-8")


def test_the_ruling_record_is_judged_against_the_checkpoint_at_head() -> None:
    ruling = _record()["checkpoint"]["ruling_commit"]
    at_head = rb.blob_bytes_at(_head(), g.CHECKPOINT_RELATIVE_PATH)
    at_ruling = rb.blob_bytes_at(ruling, g.CHECKPOINT_RELATIVE_PATH)
    assert at_head == at_ruling
    assert at_head == g.CHECKPOINT_PATH.read_bytes()


def test_the_built_record_transcribes_the_checkpoint_verbatim() -> None:
    record = _record()
    text = _checkpoint_text_at(record["checkpoint"]["ruling_commit"])
    selections = g.ruled_selection(text)
    assert [entry["fork_id"] for entry in record["items"]] == list(g.ITEM_IDS)
    for entry in record["items"]:
        item = entry["fork_id"]
        question = g.asked_question(text, item)
        labels = g.offered_labels(text, item)
        notes = g.free_text_notes(text, item)
        selected = selections[item]
        assert entry["question_as_asked"] == (question or rb.NOT_YET_ASKED)
        assert entry["options_offered"] == list(labels or ())
        assert entry["option_selected_verbatim"] == (selected or rb.NOT_YET_RULED)
        if question is None or selected is None:
            assert entry["free_text_notes_verbatim"] == rb.NOT_YET_RULED
        else:
            assert entry["free_text_notes_verbatim"] == (notes if notes is not None else "none")
    altered = copy.deepcopy(record)
    altered["items"][0]["question_as_asked"] += " "
    assert _errors(_schema(), altered)


def test_ruling_input_follows_the_label_map_and_never_maps_free_text() -> None:
    record = _record()
    for entry in record["items"]:
        item = entry["fork_id"]
        if entry["selection_kind"] == "OFFERED_OPTION":
            expected = g.LABEL_TO_FORK_VALUE[item][entry["option_selected_verbatim"]]
        else:
            expected = d.NOT_RULED
        assert entry["fork_value"] == expected, item
    skeleton = g.render_checkpoint_skeleton()
    variant = g.ruled_variant(
        skeleton,
        {
            "SEAM": g.OFFERED_OPTIONS["SEAM"][0],
            "CRITERIA_SOURCE": "Other",
            "NO_CRITERION_OUTCOME": g.NOT_RULING_NOW,
            "VOCABULARY": g.OFFERED_OPTIONS["VOCABULARY"][1],
        },
        {"CRITERIA_SOURCE": "a condition typed by the developer"},
    )
    built = _build(variant)
    values = {entry["fork_id"]: entry for entry in built["items"]}
    assert values["SEAM"]["fork_value"] == d.ADMITTED_VALUES["SEAM"][0]
    assert values["CRITERIA_SOURCE"]["selection_kind"] == "OTHER_FREE_TEXT"
    assert values["CRITERIA_SOURCE"]["fork_value"] == d.NOT_RULED
    assert values["CRITERIA_SOURCE"]["free_text_notes_verbatim"] == (
        "a condition typed by the developer"
    )
    assert values["NO_CRITERION_OUTCOME"]["selection_kind"] == "NOT_RULING_NOW"
    assert values["NO_CRITERION_OUTCOME"]["fork_value"] == d.NOT_RULED
    assert values["VOCABULARY"]["fork_value"] == d.ADMITTED_VALUES["VOCABULARY"][1]
    for unasked in ("PRESENCE_ONLY", "EMS_ACQUISITION", "CTRL_033"):
        assert values[unasked]["selection_kind"] == "NOT_ASKED"
        assert values[unasked]["fork_value"] == d.NOT_RULED
    assert built["ruled_forks"] == ["SEAM", "VOCABULARY"]
    assert built["open_forks"] == [
        "CRITERIA_SOURCE",
        "NO_CRITERION_OUTCOME",
        "PRESENCE_ONLY",
        "EMS_ACQUISITION",
        "CTRL_033",
    ]


def test_the_ruling_builder_refuses_an_unperformed_checkpoint() -> None:
    with pytest.raises(rb.CheckpointNotPerformedError):
        _build(g.render_checkpoint_skeleton())
    assert issubclass(rb.CheckpointNotPerformedError, ValueError)


def test_the_ruling_input_is_admitted_by_derive() -> None:
    record = _record()
    d.validate_ruling(record["ruling"])
    unruled = [fork for fork in d.FORK_IDS if record["ruling"][fork] == d.NOT_RULED]
    assert record["open_forks"] == unruled
    assert record["ruled_forks"] == [fork for fork in d.FORK_IDS if fork not in unruled]
    unadmitted = copy.deepcopy(record["ruling"])
    unadmitted["SEAM"] = "ADMIT_EVERYTHING"
    with pytest.raises(d.DerivationInputError):
        d.validate_ruling(unadmitted)


def test_the_ruling_record_cites_the_frozen_design_record_and_the_packet_at_k() -> None:
    record = _record()
    design = record["design_record"]
    assert design["path"] == g.DESIGN_RECORD_RELATIVE_PATH
    assert design["sha256"] == g.FROZEN_DESIGN_RECORD_SHA256
    assert design["sha256"] == g.file_sha256()
    packet = record["review_packet"]
    assert packet["commit"] == PACKET_COMMIT_K
    assert reader.is_ancestor(
        PACKET_COMMIT_K, record["checkpoint"]["ruling_commit"], repository_root=m.REPO_ROOT
    )
    at_k = rb.blob_bytes_at(PACKET_COMMIT_K, rb.PACKET_RELATIVE_PATH)
    assert packet["sha256"] == hashlib.sha256(at_k).hexdigest()
    assert packet["sha256"] == hashlib.sha256(g.PACKET_PATH.read_bytes()).hexdigest()


def test_the_ruling_record_validates_against_its_closed_schema() -> None:
    schema, record = _schema(), _record()
    Draft202012Validator.check_schema(schema)
    assert _errors(schema, record) == []
    assert schema["$id"].endswith("demo3/design_ruling.schema.json")
    assert schema == rb.build_ruling_schema()
    assert rb.SCHEMA_PATH.read_bytes() == checks.canonical_text(schema).encode("utf-8")
    foreign = copy.deepcopy(record)
    foreign["items"][0]["fork_value"] = d.ADMITTED_VALUES["CTRL_033"][0]
    assert _errors(schema, foreign)
    reordered = copy.deepcopy(record)
    reordered["items"] = list(reversed(reordered["items"]))
    assert _errors(schema, reordered)


def test_every_object_level_rejects_an_undeclared_key() -> None:
    record, schema = _record(), _schema()
    paths = checks.dict_node_paths(record)
    assert len(paths) == 1 + 3 + len(g.ITEM_IDS) + 1
    for path in paths:
        mutated = checks.inject_at(record, path, "undeclared_key", "x")
        assert _errors(schema, mutated), f"no rejection at {path}"


def test_the_ruling_schema_is_closed_and_tightly_constrained() -> None:
    schema = _schema()
    assert checks.open_object_problems(schema) == []
    assert checks.unconstrained_string_pointers(schema) == []
    assert checks.name_shape_problems(schema) == []
    assert checks.discovery_id_problems(schema) == []
    items = schema["properties"]["items"]
    assert items["items"] is False
    assert (items["minItems"], items["maxItems"]) == (7, 7)
    assert len(items["prefixItems"]) == 7
    for index, item in enumerate(g.ITEM_IDS):
        node = items["prefixItems"][index]["properties"]
        assert node["fork_id"]["const"] == item
        assert node["question_as_asked"]["enum"] == [rb.NOT_YET_ASKED, g.QUESTIONS[item]]
        assert node["options_offered"]["enum"] == [[], list(g.OFFERED_OPTIONS[item])]
        assert node["fork_value"]["enum"] == [*d.ADMITTED_VALUES[item], d.NOT_RULED]
    opened = copy.deepcopy(schema)
    del opened["properties"]["ruling"]["additionalProperties"]
    assert checks.open_object_problems(opened)


def test_the_ruling_schema_caps_are_pinned_by_measured_values() -> None:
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


def test_no_bare_supported_word() -> None:
    for path in (rb.RECORD_PATH, rb.SCHEMA_PATH):
        text = path.read_bytes().decode("utf-8")
        assert re.search(r"(?i)\bsupported\b", text) is None, path.name
    builder = (m.REPO_ROOT / "tests" / "demo3_ruling_builder.py").read_bytes().decode("utf-8")
    assert re.search(r"(?i)\bsupported\b", builder) is None
    assert re.search(r"(?i)\bsupported\b", "a supported claim") is not None
