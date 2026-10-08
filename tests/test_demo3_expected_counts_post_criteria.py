"""36-11 / D36-06: the post-criteria expected counts are computed, bound and in agreement.

The record is built by `demo3_post_criteria_builder` from the ruled-criteria record through the
unchanged derivation; these tests prove the binding to the criteria ruling commit, the rebuild,
the agreement with the evaluators, the sums and that the Phase 34 record is byte-unchanged.
"""

from __future__ import annotations

import copy
import hashlib
import json
import re
from typing import Final

import demo3_criteria_builder as crb
import demo3_criteria_gate as g
import demo3_degraded_matrix as dm
import demo3_field_measurement as m
import demo3_fixture_content as fx
import demo3_post_criteria_builder as pb
import demo3_schema_checks as checks
import pytest
from jsonschema import Draft202012Validator

from hayes_verify import demo1a_applicability_resolution as r
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo3_support_derivation as d
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

PHASE_34_DIGEST: Final[str] = "ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e"
EVALUATED: Final[tuple[str, ...]] = ("PASS", "FAIL", "HUMAN_REVIEW_REQUIRED")
_COMMIT = "MEASURED:ACCEPTANCE_RECORD:checkpoint.ruling_commit"
_DIGEST = "MEASURED:ACCEPTANCE_RECORD:packet.sha256"
_PIN = "MEASURED:APPROVED_PROFILE:ems_pin.ems_commit"
# Every non-const, non-enum string node and the measured field its cap rests on, named in
# docs/demo3/FIELD_LENGTH_MEASUREMENT.json and checked by the cap test below.
CAP_BASIS: Final[dict[str, str]] = {
    "/properties/applicability_basis/properties/authority_blob": _PIN,
    "/properties/applicability_basis/properties/ems_pin": _PIN,
    "/properties/controls/items/properties/control_id": (
        "MEASURED:APPROVED_PROFILE:controls[].control_id"
    ),
    "/properties/criteria_record/properties/ruling_commit": _COMMIT,
    "/properties/criteria_record/properties/sha256": _DIGEST,
    "/properties/design_record/properties/sha256": _DIGEST,
    "/properties/design_ruling_record/properties/ruling_commit": _COMMIT,
    "/properties/design_ruling_record/properties/sha256": _DIGEST,
}


def _raw() -> bytes:
    return pb.RECORD_PATH.read_bytes()


def _record() -> dict:
    return json.loads(_raw())


def _schema() -> dict:
    return json.loads(pb.SCHEMA_PATH.read_bytes())


def _criteria_record() -> dict:
    return json.loads(pb.CRITERIA_RECORD_PATH.read_bytes())


def _errors(schema: dict, document: object) -> list:
    return list(Draft202012Validator(schema).iter_errors(document))


def _head() -> str:
    return reader.resolve_head_commit(repository_root=m.REPO_ROOT)


def _flip(digest: str) -> str:
    return ("1" if digest[0] == "0" else "0") + digest[1:]


def test_post_criteria_counts_bind_to_the_criteria_ruling_commit() -> None:
    raw = _raw()
    assert b"\r" not in raw
    record, criteria = _record(), _criteria_record()
    commit = record["criteria_record"]["ruling_commit"]
    assert commit == criteria["checkpoint"]["ruling_commit"]
    assert reader.is_ancestor(commit, _head(), repository_root=m.REPO_ROOT)
    parents = reader.read_commit(commit, repository_root=m.REPO_ROOT)["parents"]
    assert len(parents) == 1
    changed = reader.diff_tree_blobs(parents[0], commit, repository_root=m.REPO_ROOT)
    assert sorted(changed) == [g.CHECKPOINT_RELATIVE_PATH]
    file_digest = hashlib.sha256(pb.CRITERIA_RECORD_PATH.read_bytes()).hexdigest()
    assert record["criteria_record"]["sha256"] == file_digest
    absent = blob_at_commit(commit, pb.RECORD_RELATIVE_PATH, repository_root=m.REPO_ROOT)
    assert absent is None
    drifted = copy.deepcopy(record)
    drifted["criteria_record"]["ruling_commit"] = _flip(commit)
    assert raw != checks.canonical_text(drifted).encode("utf-8")


def test_the_committed_counts_equal_derive_over_the_transformed_rows() -> None:
    assert g.file_sha256() == g.FROZEN_DESIGN_RECORD_SHA256
    rebuilt = pb.build_post_criteria_counts(**pb.build_inputs())
    raw = _raw()
    assert b"\r" not in raw
    assert raw == checks.canonical_text(rebuilt).encode("utf-8")
    flipped = copy.deepcopy(rebuilt)
    flipped["controls"][0]["fixture_evaluable"]["value"] = not (
        flipped["controls"][0]["fixture_evaluable"]["value"]
    )
    assert raw != checks.canonical_text(flipped).encode("utf-8")


def test_post_criteria_counts_require_a_committed_criteria_record() -> None:
    inputs = pb.build_inputs()
    assert issubclass(pb.CriteriaRecordAbsentError, ValueError)
    with pytest.raises(pb.CriteriaRecordAbsentError):
        pb.build_post_criteria_counts(**{**inputs, "criteria_record": None})
    altered = copy.deepcopy(inputs["criteria_record"])
    altered["design_record"]["sha256"] = _flip(altered["design_record"]["sha256"])
    with pytest.raises(pb.CriteriaRecordAbsentError):
        pb.build_post_criteria_counts(**{**inputs, "criteria_record": altered})


def test_the_post_criteria_counts_agree_with_the_evaluators_under_the_ruled_record() -> None:
    record = _record()
    case = fx.clean_case(crb.load_ruled_criteria())
    assert [c["control_id"] for c in record["controls"]] == list(dm.CONTROL_IDS)
    for control in record["controls"]:
        result = dm.evaluate_case(case, control["control_id"])
        outcome = dm.outcome_of(result)
        state = control["fixture_evaluable"]
        assert state["value"] == (outcome in EVALUATED), control["control_id"]
        if outcome not in EVALUATED:
            assert (state["reason"],) == dm.codes_of(result), control["control_id"]
        assert control["live_reachable"] == {
            "reason": "EMS_NOT_APPLICABLE_RULE_ABSENT",
            "value": False,
        }, control["control_id"]


def test_the_phase_34_counts_are_byte_unchanged() -> None:
    path = m.REPO_ROOT / pb.PHASE_34_COUNTS_RELATIVE_PATH
    assert hashlib.sha256(path.read_bytes()).hexdigest() == PHASE_34_DIGEST
    head = reader.resolve_head_commit(repository_root=m.REPO_ROOT)
    blob = blob_at_commit(head, pb.PHASE_34_COUNTS_RELATIVE_PATH, repository_root=m.REPO_ROOT)
    # `blob_at_commit` answers the git object id, so the HEAD blob is compared by that id.
    raw = path.read_bytes()
    assert blob == hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    assert _record()["phase_34_counts"]["sha256"] == PHASE_34_DIGEST
    assert pb.PHASE_34_COUNTS_SHA256 == PHASE_34_DIGEST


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
    assert record["statement"] == pb.POST_CRITERIA_STATEMENT
    assert "not a measurement" in pb.POST_CRITERIA_STATEMENT
    assert pb.POST_CRITERIA_STATEMENT in pb.VIEW_PATH.read_bytes().decode("utf-8")
    mutated = copy.deepcopy(record)
    mutated["statement"] = "These figures are a measurement."
    assert _errors(_schema(), mutated)


def test_live_reachable_comes_from_the_real_resolution() -> None:
    record = _record()
    documents = m.ems_documents_at_pin(ems_root=m.EMS_ROOT)
    assert record["applicability_basis"]["authority_blob"] == documents[pb.AUTHORITY_PATH][0]
    assert record["applicability_basis"]["ems_pin"] == r.CONFIRMED_EMS_PIN
    inputs = pb.build_inputs()
    transformed = g.post_criteria_rows(
        inputs["design_record"]["rows"], inputs["criteria_record"]["criteria"]
    )
    derived = d.derive(
        transformed, inputs["design_ruling_record"]["ruling"], inputs["applicability_records"]
    )
    assert [c["live_reachable"] for c in record["controls"]] == [
        c["live_reachable"] for c in derived["controls"]
    ]
    assert record["live_reachable_count"] == derived["live_reachable_count"]


def test_open_items_follow_the_criteria_record() -> None:
    record, criteria = _record(), _criteria_record()
    assert [e["item_id"] for e in record["open_items"]] == criteria["open_items"]
    for entry in record["open_items"]:
        assert entry["control_id"] == pb._control_of(entry["item_id"])
    inputs = pb.build_inputs()
    planted = copy.deepcopy(inputs["criteria_record"])
    planted["open_items"] = ["CRITERION_009"]
    built = pb.build_post_criteria_counts(**{**inputs, "criteria_record": planted})
    assert built["open_items"] == [{"item_id": "CRITERION_009", "control_id": "EMS-CTRL-009"}]
    assert Draft202012Validator(pb.build_post_criteria_schema(built)).is_valid(built)


def test_the_counts_validate_against_their_closed_schema() -> None:
    schema, record = _schema(), _record()
    Draft202012Validator.check_schema(schema)
    assert _errors(schema, record) == []
    assert schema["$id"].endswith("demo3/expected_counts_post_criteria.schema.json")
    assert schema == pb.build_post_criteria_schema(record)
    assert pb.SCHEMA_PATH.read_bytes() == checks.canonical_text(schema).encode("utf-8")
    assert checks.open_object_problems(schema) == []
    assert checks.unconstrained_string_pointers(schema) == []
    assert checks.name_shape_problems(schema) == []
    assert checks.discovery_id_problems(schema) == []
    measurement = json.loads(m.MEASUREMENT_PATH.read_bytes())
    assert checks.cap_problems(schema, cap_basis=CAP_BASIS, measurement=measurement) == []
    capped = copy.deepcopy(schema)
    capped["properties"]["criteria_record"]["properties"]["ruling_commit"]["pattern"] = (
        r"^[0-9a-f]{64}$"
    )
    assert checks.cap_problems(capped, cap_basis=CAP_BASIS, measurement=measurement)
    short = copy.deepcopy(record)
    del short["controls"][0]
    assert _errors(schema, short)
    foreign = copy.deepcopy(record)
    foreign["controls"][0]["fixture_evaluable"]["reason"] = "INVENTED_REASON"
    assert _errors(schema, foreign)
    other = copy.deepcopy(record)
    other["phase_34_counts"]["sha256"] = _flip(PHASE_34_DIGEST)
    assert _errors(schema, other)


def test_every_object_level_rejects_an_undeclared_key() -> None:
    record, schema = _record(), _schema()
    paths = checks.dict_node_paths(record)
    # root and six nested objects; three per control; one per reason-count and open item.
    listed = ("fixture_evaluable_reason_counts", "live_reachable_reason_counts", "open_items")
    assert len(paths) == 7 + 21 * 3 + sum(len(record[key]) for key in listed)
    for path in paths:
        mutated = checks.inject_at(record, path, "undeclared_key", "x")
        assert _errors(schema, mutated), f"no rejection at {path}"


def test_reason_enums_are_exactly_this_records_values() -> None:
    schema, record = _schema(), _record()
    for state in ("fixture_evaluable", "live_reachable"):
        values = sorted({c[state]["reason"] for c in record["controls"]})
        node = schema["properties"]["controls"]["items"]["properties"][state]["properties"]
        assert set(values) < set(pb.REASON_VOCABULARY[state])
        assert node["reason"]["enum"] == sorted(pb.REASON_VOCABULARY[state])
        listed = schema["properties"][state + "_reason_counts"]["items"]["properties"]
        assert listed["reason"]["enum"] == sorted(pb.REASON_VOCABULARY[state])
    widened = copy.deepcopy(schema)
    widened["properties"]["controls"]["items"]["properties"]["live_reachable"]["properties"][
        "reason"
    ]["enum"].append("EXTRA_REASON")
    assert widened != schema
    assert _errors(widened, record) == []
    foreign = copy.deepcopy(record)
    foreign["controls"][0]["live_reachable"]["reason"] = "EXTRA_REASON"
    assert _errors(schema, foreign)
    assert not _errors(widened, foreign)


def test_the_counts_schema_rejects_an_incoherent_record() -> None:
    schema, record = _schema(), _record()
    assert _errors(schema, record) == []

    def _control(document: dict, control_id: str) -> dict:
        return next(c for c in document["controls"] if c["control_id"] == control_id)

    duplicated = copy.deepcopy(record)
    duplicated["controls"][1]["control_id"] = duplicated["controls"][0]["control_id"]
    swapped = copy.deepcopy(record)
    swapped["controls"][0], swapped["controls"][1] = (
        swapped["controls"][1],
        swapped["controls"][0],
    )
    count_5 = copy.deepcopy(record)
    count_5["fixture_evaluable_count"] = 5
    complement_off = copy.deepcopy(record)
    complement_off["fixture_evaluable_complement"] = 4
    false_true_reason = copy.deepcopy(record)
    false_true_reason["controls"][0]["fixture_evaluable"]["value"] = False
    false_true_reason["fixture_evaluable_count"] = 15
    false_true_reason["fixture_evaluable_complement"] = 6
    true_blocking = copy.deepcopy(record)
    _control(true_blocking, "EMS-CTRL-030")["fixture_evaluable"]["value"] = True
    true_blocking["fixture_evaluable_count"] = 17
    true_blocking["fixture_evaluable_complement"] = 4
    live_true = copy.deepcopy(record)
    live_true["controls"][0]["live_reachable"]["value"] = True
    live_true["live_reachable_count"] = 1
    live_true["live_reachable_complement"] = 20
    rows = (
        ("duplicated_control_id", duplicated),
        ("swapped_controls", swapped),
        ("count_5", count_5),
        ("complement_off", complement_off),
        ("false_with_the_true_reason", false_true_reason),
        ("true_with_a_blocking_reason", true_blocking),
        ("live_true_with_a_blocking_reason", live_true),
    )
    for label, document in rows:
        assert _errors(schema, document) != [], label
    zeros = copy.deepcopy(record)
    zeros["criteria_record"]["ruling_commit"] = "0" * 40
    assert _errors(schema, zeros) == [], "forty_zero_ruling_commit"


def test_the_committed_view_is_the_renderers_output() -> None:
    record = _record()
    raw = pb.VIEW_PATH.read_bytes()
    assert b"\r" not in raw
    view = raw.decode("utf-8")
    assert view == pb.render_post_criteria_markdown(record)
    assert pb.markdown_problems(view, record) == []
    lines = view.split("\n")
    lines[3] = lines[3] + " altered"
    assert pb.markdown_problems("\n".join(lines), record)
    assert pb.markdown_problems(view + "extra\n", record)


def test_no_bare_supported_word_in_the_post_criteria_record() -> None:
    for path in (pb.RECORD_PATH, pb.SCHEMA_PATH, pb.VIEW_PATH):
        text = path.read_bytes().decode("utf-8")
        assert re.search(r"(?i)\bsupported\b", text) is None, path.name
    builder = (m.REPO_ROOT / "tests" / "demo3_post_criteria_builder.py").read_bytes()
    assert re.search(r"(?i)\bsupported\b", builder.decode("utf-8")) is None
    assert re.search(r"(?i)\bsupported\b", "a " + "sup" + "ported" + " claim") is not None
