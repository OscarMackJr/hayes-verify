import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = REPO_ROOT / "schemas" / "stream_portfolio_envelope.schema.json"
_CPP3_ARTIFACT_PATH = (
    "generated/cpp-benchmark/cpp3/roadmap-closeout-review/cpp3_roadmap_closeout_review.json"
)


def _schema() -> dict:
    return json.loads(SCHEMA.read_text(encoding="utf-8-sig"))


def _anchor_status(*, reachable: bool, anchoring_worktree: str | None) -> dict:
    return {
        "commit": (
            "c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b"
            if reachable
            else "b51c050f639b1c8dfe9440296021b928f6f8aec6"
        ),
        "reachable_from_ref": reachable,
        "containing_refs": ["refs/tags/v1.0.1"] if reachable else [],
        "is_ancestor_of_head": reachable,
        "anchoring_worktree": anchoring_worktree,
        "anchoring_worktree_measured_utc": "2026-09-01" if anchoring_worktree else None,
    }


def _detail(*, pinned_commit: str) -> dict:
    return {
        "pinned_commit": pinned_commit,
        "artifact_paths": ["schemas/aa4_one_run_authorization.json"],
        "transcribed_records": {"status": "expired"},
        "blob_sha256_by_artifact": {
            "schemas/aa4_one_run_authorization.json": "0" * 64,
        },
    }


def _identity() -> list[dict]:
    """Five-entry identity list in fixed label order, one representative of each of D8-05's
    three presence states so both fixtures exercise all three without extra plumbing."""
    return [
        {
            "label": "target",
            "declared_by": "schemas/aa4_one_run_authorization.json",
            "field_path": "target_id",
            "presence": "DECLARED",
            "value": "OscarMackJr/bluto",
        },
        {
            "label": "authorization",
            "declared_by": "schemas/aa4_one_run_authorization.json",
            "field_path": "authorization_id",
            "presence": "DECLARED",
            "value": "AA4-BLUTO-ONE-RUN-002",
        },
        {
            "label": "reviewer",
            "declared_by": "schemas/aa4_one_run_authorization.json",
            "field_path": "granted_by",
            "presence": "DECLARED_NULL",
            "value": None,
        },
        {
            "label": "evidence",
            "declared_by": None,
            "field_path": None,
            "presence": "NOT_DECLARED",
            "value": None,
        },
        {
            "label": "certification",
            "declared_by": "schemas/aa4_d8_closure_record.json",
            "field_path": "record_kind",
            "presence": "DECLARED",
            "value": "D8_CLOSURE_RECORD",
        },
    ]


def _resolved_record() -> dict:
    return {
        "schema_version": "1.1.0",
        "module": "stream_adapter_aa4",
        "stream_id": "aa4",
        "read_state": "RESOLVED",
        "stream_recorded_state": [
            {
                "declared_by": "schemas/aa4_one_run_authorization.json",
                "field_path": "status",
                "value": "expired",
            }
        ],
        "anchor_status": _anchor_status(reachable=True, anchoring_worktree=None),
        "citations": [],
        "cross_stream_assertions": [],
        "reasons": [],
        "primary_reason": None,
        "detail": _detail(pinned_commit="c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b"),
        "identity": _identity(),
    }


def _blocked_record() -> dict:
    return {
        "schema_version": "1.1.0",
        "module": "stream_adapter_cpp3",
        "stream_id": "cpp3",
        "read_state": "BLOCKED",
        "stream_recorded_state": [
            {
                "declared_by": _CPP3_ARTIFACT_PATH,
                "field_path": "status",
                "value": "COMPLETE",
            }
        ],
        "anchor_status": _anchor_status(
            reachable=False, anchoring_worktree="C:/temp/hayes-rb0-benchmark"
        ),
        "citations": [
            {
                "cited_by_field": "review_git_blob_oid",
                "recorded_form": "1dec42d374b48f81c0922cf2eb05290f43fe4291",
                "object_name": "1dec42d374b48f81c0922cf2eb05290f43fe4291",
                "object_type": "blob",
                "resolution_state": "AMBIGUOUS",
                "match_count": 2,
                "stated_sha256": None,
                "computed_sha256": None,
                "hash_verified": None,
            }
        ],
        "cross_stream_assertions": [],
        "reasons": [
            {
                "code": "PORT_CPP3_CITATION_AMBIGUOUS",
                "message": "review_git_blob_oid matched more than one object.",
                "detail": {},
            }
        ],
        "primary_reason": "PORT_CPP3_CITATION_AMBIGUOUS",
        "detail": _detail(pinned_commit="b51c050f639b1c8dfe9440296021b928f6f8aec6"),
        "identity": [],
    }


def test_schema_is_itself_valid():
    Draft202012Validator.check_schema(_schema())


def test_resolved_record_validates():
    Draft202012Validator(_schema()).validate(_resolved_record())


def test_blocked_record_validates():
    Draft202012Validator(_schema()).validate(_blocked_record())


def test_unknown_top_level_field_is_rejected():
    record = copy.deepcopy(_resolved_record())
    record["stray_field"] = "should not be here"
    with pytest.raises(ValidationError, match="Additional properties are not allowed"):
        Draft202012Validator(_schema()).validate(record)


def test_blocked_record_without_reasons_is_rejected():
    record = copy.deepcopy(_blocked_record())
    record["reasons"] = []
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_resolved_record_carrying_a_primary_reason_is_rejected():
    record = copy.deepcopy(_resolved_record())
    record["primary_reason"] = "PORT_AA4_STRAY_REASON"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_resolved_record_with_no_recorded_state_is_rejected():
    record = copy.deepcopy(_resolved_record())
    record["stream_recorded_state"] = []
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_an_aa4_prefixed_module_name_is_rejected():
    record = copy.deepcopy(_resolved_record())
    record["module"] = "aa4_real_evidence"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_citation_with_an_unknown_field_is_rejected():
    record = copy.deepcopy(_blocked_record())
    record["citations"][0]["extra_field"] = "should not be here"
    with pytest.raises(ValidationError, match="Additional properties are not allowed"):
        Draft202012Validator(_schema()).validate(record)


def test_an_identity_entry_with_an_unknown_field_is_rejected():
    record = copy.deepcopy(_resolved_record())
    record["identity"][0]["extra_field"] = "should not be here"
    with pytest.raises(ValidationError, match="Additional properties are not allowed"):
        Draft202012Validator(_schema()).validate(record)


def test_an_identity_entry_missing_presence_is_rejected():
    record = copy.deepcopy(_resolved_record())
    del record["identity"][0]["presence"]
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_an_identity_entry_with_an_out_of_enum_label_is_rejected():
    record = copy.deepcopy(_resolved_record())
    record["identity"][0]["label"] = "not_a_real_label"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_an_identity_entry_with_an_out_of_enum_presence_is_rejected():
    record = copy.deepcopy(_resolved_record())
    record["identity"][0]["presence"] = "NOT_A_REAL_STATE"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_not_declared_identity_entry_with_a_non_null_value_is_rejected():
    record = copy.deepcopy(_resolved_record())
    not_declared = record["identity"][3]
    assert not_declared["presence"] == "NOT_DECLARED"
    not_declared["value"] = "should be null"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_not_declared_identity_entry_with_a_non_null_declared_by_is_rejected():
    record = copy.deepcopy(_resolved_record())
    not_declared = record["identity"][3]
    assert not_declared["presence"] == "NOT_DECLARED"
    not_declared["declared_by"] = "some/artifact.json"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_not_declared_identity_entry_with_a_non_null_field_path_is_rejected():
    """08-REVIEW.md WR-07. CLAUDE.md is explicit that a structural constraint counts as a
    mitigation only "with the negative control that proves rejection fires". The sibling
    `declared_by` arm and the `value` arm each had one; this one did not, so the suite would not
    have noticed if it were removed -- and the adapters' inline comments cite it by name as the
    reason NOT_DECLARED entries carry nulls."""
    record = copy.deepcopy(_resolved_record())
    not_declared = record["identity"][3]
    assert not_declared["presence"] == "NOT_DECLARED"
    not_declared["field_path"] = "some.field"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_declared_null_identity_entry_with_a_non_null_value_is_rejected():
    """08-REVIEW.md WR-07's second arm, which no test drove at all. DECLARED_NULL means the record
    declares the field and states its value as null; an entry carrying both that presence and a
    value is claiming two contradictory things, and the leaked value is the one that would be read
    downstream."""
    record = copy.deepcopy(_resolved_record())
    declared_null = record["identity"][2]
    assert declared_null["presence"] == "DECLARED_NULL"
    declared_null["value"] = "leaked"
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_declared_identity_entry_with_a_null_declared_by_is_rejected():
    """08-REVIEW.md WR-06. An entry whose presence records that a declaration was made must name
    where it was made. This shape was accepted by the schema and caught only by the reader's
    co-nullity leg -- which the reader runs and the schema layer did not."""
    record = copy.deepcopy(_resolved_record())
    declared = record["identity"][0]
    assert declared["presence"] == "DECLARED"
    declared["declared_by"] = None
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_declared_identity_entry_with_a_null_field_path_is_rejected():
    """The mirror shape, and the one WR-06 measured as passing *both* layers: the schema had no arm
    for it and the reader's check was one-directional."""
    record = copy.deepcopy(_resolved_record())
    declared = record["identity"][0]
    assert declared["presence"] == "DECLARED"
    declared["field_path"] = None
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_declared_null_identity_entry_with_a_null_field_path_is_rejected():
    """DECLARED_NULL is a deliberate governance statement that the field exists and its value is
    null -- so it names both paths exactly as DECLARED does. Only its `value` is required null."""
    record = copy.deepcopy(_resolved_record())
    declared_null = record["identity"][2]
    assert declared_null["presence"] == "DECLARED_NULL"
    declared_null["field_path"] = None
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_resolved_record_carrying_four_identity_entries_is_rejected():
    record = copy.deepcopy(_resolved_record())
    record["identity"] = record["identity"][:4]
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_resolved_record_carrying_six_identity_entries_is_rejected():
    """Read quickly this looks like a uniqueness control -- it appends a duplicate `target` entry.
    It is not: it is a *cardinality* control, and it proves only that `maxItems: 5` fires. The
    uniqueness control is `test_a_resolved_record_with_a_duplicated_identity_label_is_rejected`
    below, which keeps the list at five (08-REVIEW.md CR-04)."""
    record = copy.deepcopy(_resolved_record())
    record["identity"].append(copy.deepcopy(record["identity"][0]))
    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_resolved_record_with_a_duplicated_identity_label_is_rejected():
    """CR-04's negative control, and the one CLAUDE.md's "structural constraint ... with the
    negative control that proves rejection fires" rule requires before the new `contains` arms
    count as a mitigation at all. The list stays exactly five entries long, so `minItems`/`maxItems`
    cannot be what rejects it: `certification` is gone and `target` appears twice, which is a stream
    whose certification identity has been silently dropped and whose target identity has been
    duplicated."""
    record = copy.deepcopy(_resolved_record())
    assert record["identity"][4]["label"] == "certification"
    record["identity"][4]["label"] = "target"
    assert len(record["identity"]) == 5

    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_a_resolved_record_missing_one_identity_kind_is_rejected_even_at_five_entries():
    """The complementary half of the control above, driven through a different label so a
    `contains` arm that was accidentally written five times for the same kind would still fail
    here. `reviewer` is dropped and `evidence` duplicated; the count stays five."""
    record = copy.deepcopy(_resolved_record())
    assert record["identity"][2]["label"] == "reviewer"
    record["identity"][2] = copy.deepcopy(record["identity"][3])
    assert record["identity"][2]["label"] == "evidence"
    assert len(record["identity"]) == 5

    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)


def test_every_identity_kind_is_individually_required_by_the_resolved_branch():
    """Drops each of the five kinds in turn -- by relabelling it as a duplicate of its neighbour,
    so the count never changes -- and asserts each omission is rejected on its own. A single
    `contains` arm quietly deleted from the schema would leave the other four passing and this test
    is what turns that red."""
    labels = ["target", "authorization", "reviewer", "evidence", "certification"]
    for index, label in enumerate(labels):
        record = copy.deepcopy(_resolved_record())
        assert record["identity"][index]["label"] == label
        stand_in = 0 if index != 0 else 1
        record["identity"][index]["label"] = labels[stand_in]
        assert len(record["identity"]) == 5
        with pytest.raises(ValidationError, match="identity|contains|label"):
            Draft202012Validator(_schema()).validate(record)


def test_a_blocked_record_with_an_empty_identity_list_still_validates():
    record = _blocked_record()
    assert record["identity"] == []
    Draft202012Validator(_schema()).validate(record)


def test_a_blocked_record_carrying_the_full_five_identity_kinds_still_validates():
    """The positive half of WR-05's BLOCKED arm: a stream can be BLOCKED on a citation while its
    record parsed perfectly well, and such an envelope legitimately carries all five identity
    kinds. Without this, the negative control below would be satisfied by a schema that simply
    banned identity entries on BLOCKED envelopes."""
    record = copy.deepcopy(_blocked_record())
    record["identity"] = _identity()
    assert len(record["identity"]) == 5
    Draft202012Validator(_schema()).validate(record)


def test_a_blocked_record_with_a_partial_identity_list_is_rejected():
    """08-REVIEW.md WR-05's negative control. All three adapters either build the full five-entry
    identity list or reset it to `[]` and break -- the all-or-nothing rule each of their inline
    comments states. Nothing enforced it: a BLOCKED envelope carrying two entries validated
    cleanly, so the half-populated shape D8-05 exists to prevent was admissible by the phase's own
    contract document."""
    record = copy.deepcopy(_blocked_record())
    record["identity"] = _identity()[:2]
    assert len(record["identity"]) == 2

    with pytest.raises(ValidationError):
        Draft202012Validator(_schema()).validate(record)
