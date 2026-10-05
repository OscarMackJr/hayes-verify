"""Expected-counts tests (34-08): the counts are computed, bound to the ruling, and sum to 21.

The counts record is built by `derive` from the frozen design record, the ruling record and the
real applicability records at the confirmed pin. These tests bind it to the ruling commit, rebuild
it, check the sums and the closed schema, and check that it says it is an expectation.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_expected_counts.py
"""

from __future__ import annotations

import copy
import hashlib
import json
import re
from typing import Final

import demo3_counts_builder as cb
import demo3_design_gate as g
import demo3_field_measurement as m
import demo3_ruling_builder as rb
import demo3_schema_checks as checks
import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_applicability_resolution as r
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo3_support_derivation as d
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

_COMMIT = "MEASURED:ACCEPTANCE_RECORD:checkpoint.ruling_commit"
_DIGEST = "MEASURED:ACCEPTANCE_RECORD:packet.sha256"
_PIN = "MEASURED:APPROVED_PROFILE:ems_pin.ems_commit"
CAP_BASIS: Final[dict[str, str]] = {
    "/properties/applicability_basis/properties/authority_blob": _PIN,
    "/properties/applicability_basis/properties/ems_pin": _PIN,
    "/properties/controls/items/properties/control_id": (
        "MEASURED:APPROVED_PROFILE:controls[].control_id"
    ),
    "/properties/design_record/properties/sha256": _DIGEST,
    "/properties/ruling_record/properties/ruling_commit": _COMMIT,
    "/properties/ruling_record/properties/sha256": _DIGEST,
}


def _raw() -> bytes:
    return cb.RECORD_PATH.read_bytes()


def _record() -> dict:
    return json.loads(_raw())


def _schema() -> dict:
    return json.loads(cb.SCHEMA_PATH.read_bytes())


def _ruling_record() -> dict:
    return json.loads(rb.RECORD_PATH.read_bytes())


def _errors(schema: dict, document: object) -> list:
    return list(Draft202012Validator(schema).iter_errors(document))


def _head() -> str:
    return reader.resolve_head_commit(repository_root=m.REPO_ROOT)


def _flip(digest: str) -> str:
    return ("1" if digest[0] == "0" else "0") + digest[1:]


def test_counts_record_binds_to_the_ruling_commit() -> None:
    raw = _raw()
    assert b"\r" not in raw
    record = _record()
    ruling = _ruling_record()
    commit = record["ruling_record"]["ruling_commit"]
    assert commit == ruling["checkpoint"]["ruling_commit"]
    assert reader.is_ancestor(commit, _head(), repository_root=m.REPO_ROOT)
    parents = reader.read_commit(commit, repository_root=m.REPO_ROOT)["parents"]
    assert len(parents) == 1
    changed = reader.diff_tree_blobs(parents[0], commit, repository_root=m.REPO_ROOT)
    assert sorted(changed) == [g.CHECKPOINT_RELATIVE_PATH]
    file_digest = hashlib.sha256(rb.RECORD_PATH.read_bytes()).hexdigest()
    assert record["ruling_record"]["sha256"] == file_digest
    assert blob_at_commit(commit, cb.RECORD_RELATIVE_PATH, repository_root=m.REPO_ROOT) is None
    drifted = copy.deepcopy(record)
    drifted["ruling_record"]["ruling_commit"] = _flip(commit)
    assert raw != checks.canonical_text(drifted).encode("utf-8")


def test_the_committed_counts_equal_derive_over_the_frozen_record_and_the_ruling() -> None:
    assert g.file_sha256() == g.FROZEN_DESIGN_RECORD_SHA256
    rebuilt = cb.build_expected_counts(**cb.build_inputs())
    raw = _raw()
    assert b"\r" not in raw
    assert raw == checks.canonical_text(rebuilt).encode("utf-8")
    flipped = copy.deepcopy(rebuilt)
    flipped["controls"][0]["fixture_evaluable"]["value"] = True
    assert raw != checks.canonical_text(flipped).encode("utf-8")


def test_counts_record_requires_a_committed_ruling_record() -> None:
    inputs = cb.build_inputs()
    assert issubclass(cb.RulingRecordAbsentError, ValueError)
    with pytest.raises(cb.RulingRecordAbsentError):
        cb.build_expected_counts(**{**inputs, "ruling_record": None})
    altered = copy.deepcopy(inputs["ruling_record"])
    altered["design_record"]["sha256"] = _flip(altered["design_record"]["sha256"])
    with pytest.raises(cb.RulingRecordAbsentError):
        cb.build_expected_counts(**{**inputs, "ruling_record": altered})


def test_each_count_and_complement_sum_to_21() -> None:
    record = _record()
    assert record["control_total"] == 21
    assert len(record["controls"]) == 21
    for state in ("fixture_evaluable", "live_reachable"):
        count, complement = record[state + "_count"], record[state + "_complement"]
        assert count + complement == 21
        assert count == sum(1 for c in record["controls"] if c[state]["value"])
        reasons = record[state + "_reason_counts"]
        assert sum(entry["count"] for entry in reasons) == 21
        assert [e["reason"] for e in reasons] == sorted(e["reason"] for e in reasons)
        for entry in reasons:
            assert entry["count"] == sum(
                1 for c in record["controls"] if c[state]["reason"] == entry["reason"]
            )


def test_the_counts_state_they_are_an_expectation_not_a_measurement() -> None:
    record = _record()
    assert record["statement"] == cb.COUNTS_STATEMENT
    assert "not a measurement" in cb.COUNTS_STATEMENT
    view = cb.VIEW_PATH.read_bytes().decode("utf-8")
    assert cb.COUNTS_STATEMENT in view
    mutated = copy.deepcopy(record)
    mutated["statement"] = "These figures are a measurement."
    assert _errors(_schema(), mutated)


def test_open_forks_and_blocked_downstream_follow_the_ruling() -> None:
    record, ruling = _record(), _ruling_record()
    assert [e["fork_id"] for e in record["open_forks"]] == ruling["open_forks"]
    for entry in record["open_forks"]:
        assert entry["blocked_work"] == cb.BLOCKED_DOWNSTREAM[entry["fork_id"]]
    assert [e["fork_id"] for e in record["ruled_forks"]] == ruling["ruled_forks"]
    for entry in record["ruled_forks"]:
        assert entry["fork_value"] == ruling["ruling"][entry["fork_id"]]
    inputs = cb.build_inputs()
    consequences = {
        e["fork_id"]: e
        for e in d.fork_consequences(
            inputs["design_record"]["rows"], inputs["applicability_records"]
        )
    }
    for entry in [*record["ruled_forks"], *record["open_forks"]]:
        assert entry["moves_counts"] == (not g.moves_no_count(consequences[entry["fork_id"]]))
    moves = {e["fork_id"]: e["moves_counts"] for e in record["ruled_forks"]}
    assert moves["EMS_ACQUISITION"] is False
    assert moves["NO_CRITERION_OUTCOME"] is False
    # Planted control: a ruling with every fork open lists each fork with its blocked work.
    open_ruling = copy.deepcopy(inputs["ruling_record"])
    open_ruling["ruling"] = d.all_not_ruled()
    planted = cb.build_expected_counts(**{**inputs, "ruling_record": open_ruling})
    assert [e["fork_id"] for e in planted["open_forks"]] == list(d.FORK_IDS)
    assert planted["ruled_forks"] == []
    for entry in planted["open_forks"]:
        assert entry["blocked_work"] == cb.BLOCKED_DOWNSTREAM[entry["fork_id"]]
    # The schema enumerates this record's own reasons, so the planted record is not validated.
    assert Draft202012Validator(cb.build_counts_schema(planted)).is_valid(planted)


def test_live_reachable_comes_from_the_real_resolution() -> None:
    record = _record()
    documents = m.ems_documents_at_pin(ems_root=m.EMS_ROOT)
    assert record["applicability_basis"]["authority_blob"] == documents[cb.AUTHORITY_PATH][0]
    assert record["applicability_basis"]["ems_pin"] == r.CONFIRMED_EMS_PIN
    profile = m.approved_profile(repository_root=m.REPO_ROOT)
    fresh = g.real_applicability_records(profile)
    derived = d.derive(g.load_design_record()["rows"], _ruling_record()["ruling"], fresh)
    assert [c["live_reachable"] for c in record["controls"]] == [
        c["live_reachable"] for c in derived["controls"]
    ]
    assert record["live_reachable_count"] == derived["live_reachable_count"]


def test_the_counts_validate_against_their_closed_schema() -> None:
    schema, record = _schema(), _record()
    Draft202012Validator.check_schema(schema)
    assert _errors(schema, record) == []
    assert schema["$id"].endswith("demo3/expected_counts.schema.json")
    assert schema == cb.build_counts_schema(record)
    assert cb.SCHEMA_PATH.read_bytes() == checks.canonical_text(schema).encode("utf-8")
    short = copy.deepcopy(record)
    del short["controls"][0]
    assert _errors(schema, short)
    foreign = copy.deepcopy(record)
    foreign["controls"][0]["fixture_evaluable"]["reason"] = "INVENTED_REASON"
    assert _errors(schema, foreign)


def test_every_object_level_rejects_an_undeclared_key() -> None:
    record, schema = _record(), _schema()
    paths = checks.dict_node_paths(record)
    # root, applicability_basis, defined_terms, design_record, ruling_record; three per control.
    listed = ("ruled_forks", "open_forks", "fixture_evaluable_reason_counts")
    listed += ("live_reachable_reason_counts",)
    assert len(paths) == 5 + 21 * 3 + sum(len(record[key]) for key in listed)
    for path in paths:
        mutated = checks.inject_at(record, path, "undeclared_key", "x")
        assert _errors(schema, mutated), f"no rejection at {path}"


def test_the_counts_schema_is_closed_and_tightly_constrained() -> None:
    schema = _schema()
    assert checks.open_object_problems(schema) == []
    assert checks.unconstrained_string_pointers(schema) == []
    assert checks.name_shape_problems(schema) == []
    assert checks.discovery_id_problems(schema) == []
    controls = schema["properties"]["controls"]
    assert (controls["minItems"], controls["maxItems"]) == (21, 21)
    assert schema["properties"]["control_total"]["const"] == 21
    opened = copy.deepcopy(schema)
    del opened["properties"]["design_record"]["additionalProperties"]
    assert checks.open_object_problems(opened)


def test_the_counts_schema_caps_are_pinned_by_measured_values() -> None:
    schema = _schema()
    measurement = json.loads(m.MEASUREMENT_PATH.read_bytes())
    assert checks.cap_problems(schema, cap_basis=CAP_BASIS, measurement=measurement) == []
    capped = copy.deepcopy(schema)
    capped["properties"]["ruling_record"]["properties"]["ruling_commit"]["pattern"] = (
        r"^[0-9a-f]{64}$"
    )
    assert checks.cap_problems(capped, cap_basis=CAP_BASIS, measurement=measurement)
    invented = copy.deepcopy(schema)
    invented["properties"]["controls"]["items"]["properties"]["control_id"]["maxLength"] = 5
    assert checks.cap_problems(invented, cap_basis=CAP_BASIS, measurement=measurement)


def test_reason_enums_are_exactly_this_records_values() -> None:
    schema, record = _schema(), _record()
    for state in ("fixture_evaluable", "live_reachable"):
        values = sorted({c[state]["reason"] for c in record["controls"]})
        node = schema["properties"]["controls"]["items"]["properties"][state]["properties"]
        assert node["reason"]["enum"] == values
        listed = schema["properties"][state + "_reason_counts"]["items"]["properties"]
        assert listed["reason"]["enum"] == values
    blocked = schema["properties"]["open_forks"]["items"]["properties"]["blocked_work"]
    assert blocked["enum"] == sorted(cb.BLOCKED_DOWNSTREAM.values())
    widened = copy.deepcopy(schema)
    widened["properties"]["controls"]["items"]["properties"]["live_reachable"]["properties"][
        "reason"
    ]["enum"].append("EXTRA_REASON")
    assert widened != schema


def test_the_committed_view_is_the_renderers_output() -> None:
    record = _record()
    raw = cb.VIEW_PATH.read_bytes()
    assert b"\r" not in raw
    view = raw.decode("utf-8")
    assert view == cb.render_expected_counts_markdown(record)
    assert cb.markdown_problems(view, record) == []
    lines = view.split("\n")
    lines[3] = lines[3] + " altered"
    assert cb.markdown_problems("\n".join(lines), record)
    assert cb.markdown_problems(view + "extra\n", record)


def test_no_bare_supported_word() -> None:
    for path in (cb.RECORD_PATH, cb.SCHEMA_PATH, cb.VIEW_PATH):
        text = path.read_bytes().decode("utf-8")
        assert re.search(r"(?i)\bsupported\b", text) is None, path.name
    builder = (m.REPO_ROOT / "tests" / "demo3_counts_builder.py").read_bytes().decode("utf-8")
    assert re.search(r"(?i)\bsupported\b", builder) is None
    assert re.search(r"(?i)\bsupported\b", "a supported claim") is not None
