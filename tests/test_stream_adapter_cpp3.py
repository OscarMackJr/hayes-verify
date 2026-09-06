"""Behavioural fixture suite for `hayes_verify.stream_adapter_cpp3.build_cpp3_stream_envelope`
(ADAPT-05).

Reaches git only through `StreamObjectSnapshotProvider` (07-02's real, impure provider) -- never
`subprocess` directly, keeping this file off the sanctioned network-capable-importer list
`tests/test_stream_phase_governance.py` pins.

Two halves, mirroring `tests/test_stream_adapter_ruby.py`'s own convention:

- **Positive path:** driven by the REAL provider against the REAL object store, no monkeypatch, no
  decoy repository -- this is what proves REF-01's and ADAPT-05's central claims (all seven
  declared citations resolve, the six abbreviations expand to exactly one object each, and the
  citation set the adapter reports equals exactly what the record itself declares) against the
  committed objects, not a synthetic stand-in for them.
- **Blocked paths:** driven by hand-built snapshot dicts. The adapter is pure, so a plain dict is a
  complete, sufficient seam -- no decoy repository is needed for any of the ten reason codes.

The hand-built synthetic record below (`_CPP3_PARSED`) matches the real CPP3 record's shape and
values field-for-field, with one deliberate exception: `review_authorization.approver` carries a
placeholder, never the real record's personal identifier. `tests/test_stream_phase_governance.py::
test_no_phase_seven_file_carries_the_cpp3_approver_identifier` is the gate that would catch this
file restating that value, and this file's own synthetic data is written so as to never trip it.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

from hayes_verify import stream_adapter_cpp3 as module
from hayes_verify.stream_git_object_provider import (
    REPOSITORY_ROOT,
    StreamObjectSnapshotProvider,
    read_blob_bytes_at,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schemas" / "stream_portfolio_envelope.schema.json"
MANIFEST_PATH = REPO_ROOT / "schemas" / "stream_manifest.json"


# ---- Schema / manifest helpers --------------------------------------------------------------


def _schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8-sig"))


def _validator() -> Draft202012Validator:
    return Draft202012Validator(_schema())


def _manifest_data() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8-sig"))


# ---- Real-seam construction (positive path, no monkeypatch) ----------------------------------


def _real_provider() -> StreamObjectSnapshotProvider:
    return StreamObjectSnapshotProvider(
        stream_id=module.STREAM_ID,
        commit=module.PINNED_COMMIT,
        artifact_paths=module.ARTIFACT_PATHS,
        citations=module.CITATIONS,
    )


def _real_seam():
    """Wraps the real `StreamObjectSnapshotProvider` and injects the two manifest-pinned anchor
    fields the provider itself cannot derive (D7-02's own `worktree`-verb-exclusion rationale) --
    exactly the "arrive through the snapshot"
    shape `stream_adapter_cpp3.build_cpp3_stream_envelope`'s docstring names."""
    provider = _real_provider()
    manifest_anchor = _manifest_data()["streams"]["cpp3"]["anchor"]

    def _seam() -> dict:
        snapshot = provider()
        anchor = dict(snapshot["anchor"])
        anchor["anchoring_worktree"] = manifest_anchor["anchoring_worktree"]
        anchor["anchoring_worktree_measured_utc"] = manifest_anchor["measured_utc"]
        snapshot["anchor"] = anchor
        return snapshot

    return _seam


# ---- Hand-built synthetic snapshots (blocked paths, no decoy repository needed) ---------------

_CPP3_PARSED = {
    "artifact_type": "CPP3_ROADMAP_CLOSEOUT_REVIEW",
    "status": "COMPLETE",
    "review_authorization": {
        "approver": "reviewer@example.invalid",
        "timestamp": "2026-08-25T11:39:46.028-04:00",
        "decision": "AUTHORIZE_CPP3_ROADMAP_CLOSEOUT_REVIEW",
    },
    "review_git_blob_oid": "1dec42d374b48f81c0922cf2eb05290f43fe4291",
    "required_evidence_commits": {
        "controlled_evaluator_host_certification": "19bf5b699a",
        "controlled_evaluator_execution_certification": "7f857e512d",
        "demonstration_execution_authorization": "4de18ccf11",
        "demonstration_attestation": "b26268e772",
        "demonstration_certification": "0a08693442",
        "demonstration_handoff_acceptance": "a6e9f0fb2b",
    },
    "accepted_aggregate_result": {
        "active_controls": 22,
        "authorized_runs": 1,
        "observed_runs": 1,
        "expected_records": 22,
        "observed_records": 22,
        "all_pass": True,
        "failure_count": 0,
        "persistent_control_results": 0,
    },
    "remaining_mandatory_cpp3_demonstration_gates": 0,
    "new_authority_granted": False,
    "next_gate": "NONE_FOR_CURRENT_CPP3_DEMONSTRATION_ROADMAP",
}


def _good_artifact(parsed: dict | None = None) -> dict:
    return {
        "commit": module.PINNED_COMMIT,
        "path": module.ARTIFACT_PATHS[0],
        "blob_present": True,
        "blob_sha256": "e" * 64,
        "blob_bytes_length": 731,
        "parsed": parsed,
        "parse_error": None,
        "provider_error": None,
    }


def _manifest_cpp3_citations() -> list[dict]:
    entries = _manifest_data()["streams"]["cpp3"]["citations"]
    return [
        {
            "requested": entry["recorded_form"],
            "resolution_state": "RESOLVED",
            "object_name": entry["object_name"],
            "object_type": entry["object_type"],
            "match_count": 1,
            "provider_error": None,
            "cited_by_field": entry["cited_by_field"],
            "recorded_form": entry["recorded_form"],
            "stated_sha256": entry["stated_sha256_field"],
            "computed_sha256": "d" * 64 if entry["object_type"] == "blob" else "",
        }
        for entry in entries
    ]


def _good_snapshot() -> dict:
    return {
        "stream_id": "cpp3",
        "pinned_commit": module.PINNED_COMMIT,
        "commit_resolution": {
            "requested": module.PINNED_COMMIT,
            "resolution_state": "RESOLVED",
            "object_name": module.PINNED_COMMIT,
            "object_type": "commit",
            "match_count": 1,
            "provider_error": None,
        },
        "artifacts": {
            module.ARTIFACT_PATHS[0]: _good_artifact(copy.deepcopy(_CPP3_PARSED)),
        },
        "citations": _manifest_cpp3_citations(),
        "anchor": {
            "commit": module.PINNED_COMMIT,
            "reachable_from_ref": False,
            "containing_refs": [],
            "is_ancestor_of_head": False,
            "provider_error": None,
            "anchoring_worktree": "C:/temp/hayes-rb0-benchmark",
            "anchoring_worktree_measured_utc": "2026-09-01",
        },
        "repository_root_confirmed": True,
    }


# ---- Cross-check: this adapter's pinned constants match the manifest's own cpp3 entry ---------


def test_module_constants_match_the_manifest_pinned_values():
    cpp3_entry = _manifest_data()["streams"]["cpp3"]
    assert module.PINNED_COMMIT == cpp3_entry["commit"]
    assert list(module.ARTIFACT_PATHS) == cpp3_entry["artifacts"]
    assert [c["cited_by_field"] for c in module.CITATIONS] == [
        c["cited_by_field"] for c in cpp3_entry["citations"]
    ]
    assert [c["recorded_form"] for c in module.CITATIONS] == [
        c["recorded_form"] for c in cpp3_entry["citations"]
    ]
    assert [c["stated_sha256_field"] for c in module.CITATIONS] == [
        c["stated_sha256_field"] for c in cpp3_entry["citations"]
    ]


_IDENTITY_LABEL_ORDER = ["target", "authorization", "reviewer", "evidence", "certification"]


def test_the_identity_sources_match_the_manifest_identity_block():
    """D8-09's constant-level provenance half (D8-06): the adapter's duplicated IDENTITY_SOURCES
    must equal the manifest's own cpp3.identity block, by equality never containment, so a
    reordering is caught and not just a membership change.

    Asserts only field paths, never values -- in particular this test never reads or compares the
    value the reviewer field path (`review_authorization.approver`) resolves to, per this plan's
    personal-identifier rule."""
    manifest_identity = _manifest_data()["streams"]["cpp3"]["identity"]

    assert list(manifest_identity.keys()) == _IDENTITY_LABEL_ORDER

    module_labels = [entry[0] for entry in module.IDENTITY_SOURCES]
    assert module_labels == _IDENTITY_LABEL_ORDER

    for label, artifact_path, field_path in module.IDENTITY_SOURCES:
        manifest_entry = manifest_identity[label]
        assert manifest_entry["artifact_path"] == artifact_path
        assert manifest_entry["field_path"] == field_path
        # A half-null binding cannot be written: artifact_path is None iff field_path is None.
        assert (artifact_path is None) == (field_path is None)
        # The constant-level half of D8-06's provenance binding (plan 08-04 adds the runtime half):
        # every non-null artifact_path this adapter's identity map cites is one of its own
        # ARTIFACT_PATHS, never another stream's artifact.
        if artifact_path is not None:
            assert artifact_path in module.ARTIFACT_PATHS
    assert all(field is None for field in [c["stated_sha256_field"] for c in module.CITATIONS])


def test_every_identity_source_artifact_is_also_a_recorded_state_source():
    """08-REVIEW.md WR-05, first leg. The `identity = []; break` reset in
    `build_cpp3_stream_envelope` is safe only because every artifact named in `IDENTITY_SOURCES` is
    also named in `RECORDED_STATE_SOURCES`, so an unreadable identity artifact already forces
    PORT_CPP3_RECORD_ABSENT_AT_PINNED_COMMIT/PORT_CPP3_RECORD_MALFORMED and therefore a BLOCKED
    read_state. The adapter's own comment argues exactly that -- and nothing enforced the
    containment it rests on. Add one identity binding pointing at an artifact absent from
    `RECORDED_STATE_SOURCES` and the reset would produce a RESOLVED envelope with an empty identity
    list. This is that dependency, made executable."""
    identity_artifacts = {
        artifact_path
        for _label, artifact_path, _field_path in module.IDENTITY_SOURCES
        if artifact_path is not None
    }
    recorded_artifacts = {
        artifact_path for artifact_path, _field_path in module.RECORDED_STATE_SOURCES
    }
    assert identity_artifacts, "no identity-bearing artifact found -- vacuous containment check"
    assert identity_artifacts <= recorded_artifacts, sorted(
        identity_artifacts - recorded_artifacts
    )


def test_an_empty_identity_list_only_ever_accompanies_a_blocked_read_state():
    """08-REVIEW.md WR-05, second leg: the coupling the test above asserts over the constants,
    observed end to end through the adapter. The one identity-bearing artifact is made unparseable;
    the identity list resets to empty and the envelope must be BLOCKED, never RESOLVED."""
    snapshot = _good_snapshot()
    snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"] = None
    snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parse_error"] = "JSONDecodeError"

    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["identity"] == []
    assert envelope["read_state"] == "BLOCKED"
    _validator().validate(envelope)


# ---- D8-03: independent re-read byte comparison -----------------------------------------------


def _independent_walk(parsed: dict, field_path: str) -> tuple[Any, bool]:
    """Walk `field_path` (dot-separated) through `parsed`.

    Written fresh in this file (copied in shape, never imported) rather than the adapter's own
    equivalent dotted-field walker: a walk borrowed from the module under test would prove only
    that the adapter agrees with itself, not that its carried identity value matches an
    independently-parsed re-read of the pinned blob (D8-03). Returns `(value, present)` --
    `present` is decided by key membership, never by truthiness.
    """
    current: Any = parsed
    for part in field_path.split("."):
        if not isinstance(current, dict) or part not in current:
            return None, False
        current = current[part]
    return current, True


def test_the_independent_walk_can_distinguish_a_present_null_from_an_absent_key():
    """Non-vacuity control for `_independent_walk` itself, before it is trusted to drive the
    comparison tests below."""
    sample = {"a": None, "b": {"c": 1}, "d": "not_a_dict"}
    assert _independent_walk(sample, "a") == (None, True)
    assert _independent_walk(sample, "z") == (None, False)
    assert _independent_walk(sample, "d.e") == (None, False)


def test_every_declared_identity_value_equals_an_independent_reread():
    """D8-03 leg 1, CPP3's own three declared identity values (authorization, reviewer,
    evidence), re-read directly through git and parsed by this file's own walker -- never through
    the adapter under test. The reviewer entry's *value* is a personal e-mail address; this loop
    compares it (`envelope_value == independently_reread_value`) without either side ever being a
    literal written into this file."""
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_real_seam())
    compared = 0
    for entry in envelope["identity"]:
        if entry["presence"] == "NOT_DECLARED":
            assert entry["declared_by"] is None
            assert entry["field_path"] is None
            assert entry["value"] is None
            continue

        raw_bytes = read_blob_bytes_at(
            module.PINNED_COMMIT, entry["declared_by"], repository_root=REPOSITORY_ROOT
        )
        assert raw_bytes is not None
        independently_parsed = json.loads(raw_bytes)
        walked_value, present = _independent_walk(independently_parsed, entry["field_path"])
        assert present

        if entry["presence"] == "DECLARED_NULL":
            assert walked_value is None
            assert entry["value"] is None
        else:
            assert entry["presence"] == "DECLARED"
            assert walked_value == entry["value"]
            assert walked_value is not None
        compared += 1

    assert compared == 3


def test_every_declared_identity_value_sits_in_a_blob_whose_hash_the_envelope_records():
    """D8-03 leg 2: the blob containing each identity value hashes to the envelope's own
    `detail.blob_sha256_by_artifact` entry, and that hash is over raw bytes rather than a
    re-serialised parse (the shipped D7-14 non-circularity guard, kept here). CPP3 carries only
    one artifact, so the distinct-artifact count is exactly 1."""
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_real_seam())
    distinct_artifacts: set[str] = set()
    for entry in envelope["identity"]:
        if entry["presence"] == "NOT_DECLARED":
            continue

        artifact_path = entry["declared_by"]
        raw_bytes = read_blob_bytes_at(
            module.PINNED_COMMIT, artifact_path, repository_root=REPOSITORY_ROOT
        )
        assert raw_bytes is not None
        raw_sha256 = hashlib.sha256(raw_bytes).hexdigest()
        assert raw_sha256 == envelope["detail"]["blob_sha256_by_artifact"][artifact_path]

        parsed = json.loads(raw_bytes)
        reserialized_sha256 = hashlib.sha256(
            json.dumps(parsed, sort_keys=True).encode("utf-8")
        ).hexdigest()
        assert raw_sha256 != reserialized_sha256

        distinct_artifacts.add(artifact_path)

    assert len(distinct_artifacts) == 1


def test_the_identity_presence_classes_match_the_measured_record():
    """T-8-19's non-collapse control: the full ordered `(label, presence)` list, asserted by
    equality against an ordered list -- never a set -- so a change in either direction fails."""
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_real_seam())
    observed = [(entry["label"], entry["presence"]) for entry in envelope["identity"]]
    assert observed == [
        ("target", "NOT_DECLARED"),
        ("authorization", "DECLARED"),
        ("reviewer", "DECLARED"),
        ("evidence", "DECLARED"),
        ("certification", "NOT_DECLARED"),
    ]


def test_the_reviewer_identity_is_verified_without_writing_its_value():
    """CPP3's reviewer value is a personal e-mail address (T-8-18). Only relational facts about
    it are asserted here -- its field path, its presence, that it equals an independent re-read,
    that it is a non-empty string -- and this test additionally asserts, of its own source text,
    that the value is never a substring of this file. That last assertion is a self-check: it
    makes this file structurally unable to acquire the literal in a later edit without turning
    red, stronger than relying on the phase-wide sweep
    (`tests/test_stream_phase_governance.py::test_no_phase_seven_file_carries_the_cpp3_approver_
    identifier`) alone."""
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_real_seam())
    reviewer_entry = next(entry for entry in envelope["identity"] if entry["label"] == "reviewer")
    assert reviewer_entry["field_path"] == "review_authorization.approver"
    assert reviewer_entry["presence"] == "DECLARED"

    raw_bytes = read_blob_bytes_at(
        module.PINNED_COMMIT, reviewer_entry["declared_by"], repository_root=REPOSITORY_ROOT
    )
    assert raw_bytes is not None
    independently_parsed = json.loads(raw_bytes)
    walked_value, present = _independent_walk(independently_parsed, reviewer_entry["field_path"])
    assert present
    assert walked_value == reviewer_entry["value"]
    assert isinstance(reviewer_entry["value"], str)
    assert reviewer_entry["value"] != ""

    this_file_source = Path(__file__).read_text(encoding="utf-8")
    assert reviewer_entry["value"] not in this_file_source


def test_the_evidence_identity_is_the_field_cr01_left_unguarded():
    """IDENT-01's CPP3 evidence arm rests on the divergence gate CR-01
    (`07-VERIFICATION.md` § Post-Review Corrections, repaired in plan 08-01) -- before that
    repair, `PORT_CPP3_CITATION_SET_DIVERGED` could not fire when the record dropped
    `review_git_blob_oid` (see
    `test_a_record_that_no_longer_declares_review_git_blob_oid_diverges` above)."""
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_real_seam())
    evidence_entry = next(entry for entry in envelope["identity"] if entry["label"] == "evidence")
    assert evidence_entry["field_path"] == "review_git_blob_oid"
    assert evidence_entry["presence"] == "DECLARED"

    raw_bytes = read_blob_bytes_at(
        module.PINNED_COMMIT, evidence_entry["declared_by"], repository_root=REPOSITORY_ROOT
    )
    assert raw_bytes is not None
    independently_parsed = json.loads(raw_bytes)
    walked_value, present = _independent_walk(independently_parsed, evidence_entry["field_path"])
    assert present
    assert walked_value == evidence_entry["value"]

    citation = next(
        c for c in envelope["citations"] if c["cited_by_field"] == "review_git_blob_oid"
    )
    assert citation["object_name"] == evidence_entry["value"]


# ---- Positive path: real provider, real object store, no monkeypatch -------------------------


def test_the_cpp3_envelope_reads_resolved_against_the_committed_record():
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_real_seam())
    assert envelope["read_state"] == "RESOLVED"
    assert envelope["reasons"] == []
    assert envelope["primary_reason"] is None
    assert envelope["module"] == "stream_adapter_cpp3"
    assert envelope["stream_id"] == "cpp3"


def test_the_cpp3_envelope_validates_against_the_portfolio_schema():
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_real_seam())
    _validator().validate(envelope)


def test_the_recorded_state_is_transcribed_from_seven_named_fields():
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_real_seam())
    entries = envelope["stream_recorded_state"]
    assert len(entries) == 7
    pairs = {(entry["declared_by"], entry["field_path"]) for entry in entries}
    assert pairs == set(module.RECORDED_STATE_SOURCES)

    by_field_path = {entry["field_path"]: entry["value"] for entry in entries}

    assert by_field_path["artifact_type"] == "CPP3_ROADMAP_CLOSEOUT_REVIEW"
    assert isinstance(by_field_path["artifact_type"], str)
    assert by_field_path["status"] == "COMPLETE"
    assert isinstance(by_field_path["status"], str)

    assert by_field_path["accepted_aggregate_result.active_controls"] == 22
    assert type(by_field_path["accepted_aggregate_result.active_controls"]) is int
    assert by_field_path["accepted_aggregate_result.failure_count"] == 0
    assert type(by_field_path["accepted_aggregate_result.failure_count"]) is int
    assert by_field_path["accepted_aggregate_result.persistent_control_results"] == 0
    assert type(by_field_path["accepted_aggregate_result.persistent_control_results"]) is int
    assert by_field_path["remaining_mandatory_cpp3_demonstration_gates"] == 0
    assert type(by_field_path["remaining_mandatory_cpp3_demonstration_gates"]) is int

    assert by_field_path["new_authority_granted"] is False
    assert type(by_field_path["new_authority_granted"]) is bool


def test_persistent_control_results_is_transcribed_as_zero():
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_real_seam())
    entry = next(
        e
        for e in envelope["stream_recorded_state"]
        if e["field_path"] == "accepted_aggregate_result.persistent_control_results"
    )
    assert entry["value"] == 0
    assert type(entry["value"]) is int
    assert entry["declared_by"] == module.ARTIFACT_PATHS[0]


def test_the_citation_set_is_exactly_what_the_record_declares():
    raw_snapshot = _real_provider()()
    parsed = raw_snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]
    expected = {"review_git_blob_oid"} | {
        f"required_evidence_commits.{key}" for key in parsed["required_evidence_commits"]
    }
    assert len(expected) == 7

    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_real_seam())
    actual = {c["cited_by_field"] for c in envelope["citations"]}
    assert actual == expected


def test_all_six_abbreviations_expand_to_exactly_one_object():
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_real_seam())
    abbreviated = [c for c in envelope["citations"] if len(c["recorded_form"]) == 10]
    assert len(abbreviated) == 6
    for citation in abbreviated:
        assert citation["match_count"] == 1
        assert citation["resolution_state"] == "RESOLVED"
        assert len(citation["object_name"]) == 40
        assert citation["object_name"].startswith(citation["recorded_form"])


def test_no_citation_claims_a_verified_hash():
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_real_seam())
    assert len(envelope["citations"]) == 7
    for citation in envelope["citations"]:
        assert citation["stated_sha256"] is None
        assert citation["computed_sha256"] is None
        assert citation["hash_verified"] is None


def test_the_aggregate_result_is_transcribed_intact():
    raw_snapshot = _real_provider()()
    raw_parsed = raw_snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]

    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_real_seam())
    transcribed = envelope["detail"]["transcribed_records"][module.ARTIFACT_PATHS[0]]

    assert set(transcribed["accepted_aggregate_result"]) == set(
        raw_parsed["accepted_aggregate_result"]
    ) == {
        "active_controls",
        "authorized_runs",
        "observed_runs",
        "expected_records",
        "observed_records",
        "all_pass",
        "failure_count",
        "persistent_control_results",
    }
    assert transcribed["accepted_aggregate_result"] == raw_parsed["accepted_aggregate_result"]


def test_the_adapter_does_not_assert_internal_consistency():
    raw_snapshot = _real_provider()()
    mutated_snapshot = copy.deepcopy(raw_snapshot)
    parsed = mutated_snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]
    assert parsed["accepted_aggregate_result"]["expected_records"] == 22
    parsed["accepted_aggregate_result"]["observed_records"] = 21

    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: mutated_snapshot)
    assert envelope["read_state"] == "RESOLVED"
    assert envelope["reasons"] == []
    transcribed = envelope["detail"]["transcribed_records"][module.ARTIFACT_PATHS[0]]
    assert transcribed["accepted_aggregate_result"]["observed_records"] == 21
    assert transcribed["accepted_aggregate_result"]["expected_records"] == 22


# ---- Blocked paths: one test per code, exact primary_reason, schema still valid ----------------


def test_a_raising_seam_yields_provider_unavailable():
    def _seam():
        raise RuntimeError("synthetic seam failure")

    envelope = module.build_cpp3_stream_envelope(snapshot_seam=_seam)
    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.PORT_CPP3_PROVIDER_UNAVAILABLE
    _validator().validate(envelope)


def test_a_malformed_pinned_commit_yields_pinned_commit_malformed():
    snapshot = _good_snapshot()
    snapshot["commit_resolution"]["resolution_state"] = "MALFORMED"
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_CPP3_PINNED_COMMIT_MALFORMED
    _validator().validate(envelope)


def test_an_unresolvable_pinned_commit_yields_pinned_commit_unresolved():
    snapshot = _good_snapshot()
    snapshot["commit_resolution"]["resolution_state"] = "NOT_FOUND"
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_CPP3_PINNED_COMMIT_UNRESOLVED
    _validator().validate(envelope)


def test_an_absent_record_yields_record_absent_at_pinned_commit():
    snapshot = _good_snapshot()
    snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["blob_present"] = False
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_CPP3_RECORD_ABSENT_AT_PINNED_COMMIT
    _validator().validate(envelope)


def test_a_malformed_record_yields_record_malformed():
    snapshot = _good_snapshot()
    snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"] = None
    snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parse_error"] = "JSONDecodeError"
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_CPP3_RECORD_MALFORMED
    _validator().validate(envelope)


def test_an_absent_recorded_state_field_yields_recorded_state_field_absent():
    snapshot = _good_snapshot()
    del snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]["status"]
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_CPP3_RECORDED_STATE_FIELD_ABSENT
    _validator().validate(envelope)


def test_a_malformed_citation_yields_citation_malformed():
    snapshot = _good_snapshot()
    citation = snapshot["citations"][1]
    assert len(citation["recorded_form"]) == 10
    citation["resolution_state"] = "MALFORMED"
    citation["object_name"] = ""
    citation["object_type"] = ""
    citation["match_count"] = 0
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_CPP3_CITATION_MALFORMED
    assert len(envelope["citations"]) == 7
    _validator().validate(envelope)


def test_an_unresolvable_citation_blocks_and_is_still_listed():
    snapshot = _good_snapshot()
    citation = snapshot["citations"][1]
    citation["resolution_state"] = "NOT_FOUND"
    citation["object_name"] = ""
    citation["object_type"] = ""
    citation["match_count"] = 0
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.PORT_CPP3_CITATION_UNRESOLVED
    assert len(envelope["citations"]) == 7
    _validator().validate(envelope)


def test_an_ambiguous_abbreviation_yields_its_own_code():
    snapshot = _good_snapshot()
    citation = snapshot["citations"][1]
    assert len(citation["recorded_form"]) == 10
    citation["resolution_state"] = "AMBIGUOUS"
    citation["object_name"] = ""
    citation["object_type"] = ""
    citation["match_count"] = 2
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_CPP3_CITATION_AMBIGUOUS
    assert len(envelope["citations"]) == 7
    _validator().validate(envelope)


def test_a_citation_the_record_declares_but_the_manifest_omits_diverges():
    snapshot = _good_snapshot()
    parsed = snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]
    # The record now declares an eighth required-evidence citation; the manifest-pinned citation
    # list (snapshot["citations"]) still carries only the original seven.
    parsed["required_evidence_commits"]["a_newly_added_demonstration_gate"] = "abcdef0123"
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_CPP3_CITATION_SET_DIVERGED
    reason = next(
        r for r in envelope["reasons"] if r["code"] == module.PORT_CPP3_CITATION_SET_DIVERGED
    )
    declared_only = reason["detail"]["declared_only"]
    assert any(
        "required_evidence_commits.a_newly_added_demonstration_gate" in entry
        for entry in declared_only
    )
    _validator().validate(envelope)


def test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges():
    snapshot = _good_snapshot()
    parsed = snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]
    # The manifest-pinned citation list (snapshot["citations"]) still carries all seven original
    # citations, but the record no longer declares one of the six required-evidence keys.
    del parsed["required_evidence_commits"]["demonstration_handoff_acceptance"]
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_CPP3_CITATION_SET_DIVERGED
    reason = next(
        r for r in envelope["reasons"] if r["code"] == module.PORT_CPP3_CITATION_SET_DIVERGED
    )
    manifest_only = reason["detail"]["manifest_only"]
    assert any(
        "required_evidence_commits.demonstration_handoff_acceptance" in entry
        for entry in manifest_only
    )
    _validator().validate(envelope)


def test_a_record_that_no_longer_declares_review_git_blob_oid_diverges():
    """CR-01 (`07-VERIFICATION.md` § Post-Review Corrections). Before plan 08-01 Task 2's repair,
    `declared_fields` unions the parsed record's `required_evidence_commits` keys with the
    unconditional literal `{"review_git_blob_oid"}` -- never checked against the record itself. A
    record that drops `review_git_blob_oid` entirely still produces a byte-identical
    `declared_fields`
    set, so `PORT_CPP3_CITATION_SET_DIVERGED` was measured structurally incapable of firing for that
    field. This test was observed RED against the unrepaired adapter before plan 08-01 Task 2
    landed;
    that RED observation is recorded verbatim in `08-01-SUMMARY.md` § RED Observation. Do not soften
    this docstring's wording later -- it is the durable record."""
    snapshot = _good_snapshot()
    parsed = snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]
    del parsed["review_git_blob_oid"]
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_CPP3_CITATION_SET_DIVERGED
    reason = next(
        r for r in envelope["reasons"] if r["code"] == module.PORT_CPP3_CITATION_SET_DIVERGED
    )
    manifest_only = reason["detail"]["manifest_only"]
    assert any("review_git_blob_oid" in entry for entry in manifest_only)
    _validator().validate(envelope)


# ---- All ten codes named, at least once each, in a positive equality assertion (self-check) ---


def test_all_ten_reason_codes_are_named_in_this_file():
    expected = {
        module.PORT_CPP3_PROVIDER_UNAVAILABLE,
        module.PORT_CPP3_PINNED_COMMIT_MALFORMED,
        module.PORT_CPP3_PINNED_COMMIT_UNRESOLVED,
        module.PORT_CPP3_RECORD_ABSENT_AT_PINNED_COMMIT,
        module.PORT_CPP3_RECORD_MALFORMED,
        module.PORT_CPP3_RECORDED_STATE_FIELD_ABSENT,
        module.PORT_CPP3_CITATION_MALFORMED,
        module.PORT_CPP3_CITATION_UNRESOLVED,
        module.PORT_CPP3_CITATION_AMBIGUOUS,
        module.PORT_CPP3_CITATION_SET_DIVERGED,
    }
    assert expected == set(module.PRIMARY_REASON_PRECEDENCE)
    assert len(expected) == 10
