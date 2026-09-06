"""Behavioural fixture suite for `hayes_verify.stream_adapter_aa4.build_aa4_stream_envelope`
(ADAPT-03).

Reaches git only through `StreamObjectSnapshotProvider` (07-02's real, impure provider) -- never
`subprocess` directly, keeping this file off the sanctioned network-capable-importer list
`tests/test_stream_phase_governance.py` pins.

Two halves, mirroring `tests/test_aa4_real_evidence.py`'s convention:

- **Positive path:** driven by the REAL provider against the REAL object store, no monkeypatch, no
  decoy repository -- this is what proves ADAPT-03's central claim (0 executions, an expired and
  unconsumed authorization, D8's own recorded dispositions) against the committed records, not a
  synthetic stand-in for them.
- **Blocked paths:** driven by hand-built snapshot dicts. The adapter is pure, so a plain dict is a
  complete, sufficient seam -- no decoy repository is needed for any of the six reason codes.

No AA4 record's full content is pasted here -- only the minimal named field values (`status`,
`consumed`, the pinned-counter `executions`, `record_kind`, and the one still-open gap
disposition) needed to drive each synthetic scenario, matching the real records' own values so the
synthetic "good" baseline is not a fiction unrelated to what the adapter will actually see.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

from hayes_verify import stream_adapter_aa4 as module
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


def _real_seam():
    """Wraps the real `StreamObjectSnapshotProvider` and injects the two manifest-pinned
    anchor fields the provider itself cannot derive (D7-02's own `worktree`-verb-exclusion
    rationale) -- exactly the "arrive through the snapshot" shape
    `stream_adapter_aa4.build_aa4_stream_envelope`'s docstring names."""
    provider = StreamObjectSnapshotProvider(
        stream_id=module.STREAM_ID,
        commit=module.PINNED_COMMIT,
        artifact_paths=module.ARTIFACT_PATHS,
        citations=(),
    )
    manifest_anchor = _manifest_data()["streams"]["aa4"]["anchor"]

    def _seam() -> dict:
        snapshot = provider()
        anchor = dict(snapshot["anchor"])
        anchor["anchoring_worktree"] = manifest_anchor["anchoring_worktree"]
        anchor["anchoring_worktree_measured_utc"] = manifest_anchor["measured_utc"]
        snapshot["anchor"] = anchor
        return snapshot

    return _seam


# ---- Hand-built synthetic snapshots (blocked paths, no decoy repository needed) ---------------

_ONE_RUN_PARSED = {"status": "expired", "consumed": False}
_D8_CLOSURE_PARSED = {
    "authorization_ledger": {"pinned_counters": {"executions": 0}},
    "record_kind": "D8_CLOSURE_RECORD",
    "gap_dispositions": {
        "sealed_blocked_record_persistence": {"disposition": "explicitly still open"}
    },
}


def _good_artifact(path: str, parsed: dict | None = None) -> dict:
    return {
        "commit": module.PINNED_COMMIT,
        "path": path,
        "blob_present": True,
        "blob_sha256": "d" * 64,
        "blob_bytes_length": 123,
        "parsed": parsed,
        "parse_error": None,
        "provider_error": None,
    }


def _good_snapshot() -> dict:
    return {
        "stream_id": "aa4",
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
            "schemas/aa4_one_run_authorization.json": _good_artifact(
                "schemas/aa4_one_run_authorization.json", copy.deepcopy(_ONE_RUN_PARSED)
            ),
            "schemas/aa4_d8_closure_record.json": _good_artifact(
                "schemas/aa4_d8_closure_record.json", copy.deepcopy(_D8_CLOSURE_PARSED)
            ),
            "docs/aa4-d8-implementation-review.md": _good_artifact(
                "docs/aa4-d8-implementation-review.md"
            ),
            "docs/aa4-d8-corrected-readiness-declaration.md": _good_artifact(
                "docs/aa4-d8-corrected-readiness-declaration.md"
            ),
        },
        "citations": [],
        "anchor": {
            "commit": module.PINNED_COMMIT,
            "reachable_from_ref": True,
            "containing_refs": ["refs/tags/v1.0.1"],
            "is_ancestor_of_head": False,
            "provider_error": None,
            "anchoring_worktree": None,
            "anchoring_worktree_measured_utc": "2026-09-01",
        },
        "repository_root_confirmed": True,
    }


# ---- Cross-check: this adapter's pinned constants match the manifest's own aa4 entry ---------


def test_module_constants_match_the_manifest_pinned_values():
    aa4_entry = _manifest_data()["streams"]["aa4"]
    assert module.PINNED_COMMIT == aa4_entry["commit"]
    assert list(module.ARTIFACT_PATHS) == aa4_entry["artifacts"]


_IDENTITY_LABEL_ORDER = ["target", "authorization", "reviewer", "evidence", "certification"]


def test_the_identity_sources_match_the_manifest_identity_block():
    """D8-09's constant-level provenance half (D8-06): the adapter's duplicated IDENTITY_SOURCES
    must equal the manifest's own aa4.identity block, by equality never containment, so a
    reordering is caught and not just a membership change."""
    manifest_identity = _manifest_data()["streams"]["aa4"]["identity"]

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


def test_every_identity_source_artifact_is_also_a_recorded_state_source():
    """08-REVIEW.md WR-05, first leg. The `identity = []; break` reset in
    `build_aa4_stream_envelope` is safe only because every artifact named in `IDENTITY_SOURCES` is
    also named in `RECORDED_STATE_SOURCES`, so an unreadable identity artifact already forces
    PORT_AA4_RECORD_ABSENT_AT_PINNED_COMMIT/PORT_AA4_RECORD_MALFORMED and therefore a BLOCKED
    read_state. The adapter's own comment argues exactly that -- and nothing enforced the
    containment it rests on. Add one identity binding pointing at an artifact absent from
    `RECORDED_STATE_SOURCES` -- entirely plausible for a stream whose identity lives in a document
    it does not transcribe state from, and AA4 carries two such `.md` artifacts today -- and the
    reset would produce a RESOLVED envelope with an empty identity list. This is that dependency,
    made executable."""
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
    observed end to end through the adapter. An identity-bearing artifact is made unparseable; the
    identity list resets to empty and the envelope must be BLOCKED, never RESOLVED."""
    identity_artifact = "schemas/aa4_d8_closure_record.json"
    assert identity_artifact in {
        artifact_path
        for _label, artifact_path, _field_path in module.IDENTITY_SOURCES
        if artifact_path is not None
    }

    snapshot = _good_snapshot()
    snapshot["artifacts"][identity_artifact]["parsed"] = None
    snapshot["artifacts"][identity_artifact]["parse_error"] = "JSONDecodeError"

    envelope = module.build_aa4_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["identity"] == []
    assert envelope["read_state"] == "BLOCKED"
    _validator().validate(envelope)


# ---- D8-03: independent re-read byte comparison -----------------------------------------------


def _independent_walk(parsed: dict, field_path: str) -> tuple[Any, bool]:
    """Walk `field_path` (dot-separated) through `parsed`.

    Written fresh in this file rather than importing the adapter's own equivalent dotted-field
    walker: a walk borrowed from the module under test would prove only that the adapter agrees
    with itself, not that its carried identity value matches an independently-parsed re-read of
    the pinned blob (D8-03). Returns `(value, present)` -- `present` is decided by key
    membership, never by truthiness, so a legitimately falsy value is never misclassified as
    absent.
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
    """D8-03 leg 1: the envelope's identity value equals a value re-read directly through git and
    parsed by this file's own walker -- never through the adapter under test. The trailing count
    assertion is what stops this loop from passing on an empty comparison; Task 1's own
    non-vacuity demonstration (recorded in 08-03-SUMMARY.md) confirmed that removing it lets a
    tautological comparison pass silently."""
    envelope = module.build_aa4_stream_envelope(snapshot_seam=_real_seam())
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

    assert compared == 4


def test_every_declared_identity_value_sits_in_a_blob_whose_hash_the_envelope_records():
    """D8-03 leg 2: the blob containing each identity value hashes to the envelope's own
    `detail.blob_sha256_by_artifact` entry, and that hash is over raw bytes rather than a
    re-serialised parse (the shipped D7-14 non-circularity guard, kept here)."""
    envelope = module.build_aa4_stream_envelope(snapshot_seam=_real_seam())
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

    assert len(distinct_artifacts) == 2


def test_the_identity_presence_classes_match_the_measured_record():
    """T-8-19's non-collapse control: the full ordered `(label, presence)` list, asserted by
    equality against an ordered list -- never a set -- so a change in either direction fails."""
    envelope = module.build_aa4_stream_envelope(snapshot_seam=_real_seam())
    observed = [(entry["label"], entry["presence"]) for entry in envelope["identity"]]
    assert observed == [
        ("target", "DECLARED"),
        ("authorization", "DECLARED"),
        ("reviewer", "DECLARED_NULL"),
        ("evidence", "NOT_DECLARED"),
        ("certification", "DECLARED"),
    ]


# ---- Positive path: real provider, real object store, no monkeypatch -------------------------


def test_the_aa4_envelope_reads_resolved_against_the_committed_records():
    envelope = module.build_aa4_stream_envelope(snapshot_seam=_real_seam())
    assert envelope["read_state"] == "RESOLVED"
    assert envelope["reasons"] == []
    assert envelope["primary_reason"] is None
    assert envelope["module"] == "stream_adapter_aa4"
    assert envelope["stream_id"] == "aa4"


def test_the_aa4_envelope_validates_against_the_portfolio_schema():
    envelope = module.build_aa4_stream_envelope(snapshot_seam=_real_seam())
    _validator().validate(envelope)


def test_the_recorded_state_is_transcribed_from_five_named_artifact_fields():
    envelope = module.build_aa4_stream_envelope(snapshot_seam=_real_seam())
    entries = envelope["stream_recorded_state"]
    assert len(entries) == 5
    pairs = {(entry["declared_by"], entry["field_path"]) for entry in entries}
    assert pairs == set(module.RECORDED_STATE_SOURCES)

    by_field_path = {entry["field_path"]: entry["value"] for entry in entries}
    assert by_field_path["status"] == "expired"
    assert by_field_path["consumed"] is False
    assert by_field_path["authorization_ledger.pinned_counters.executions"] == 0
    assert by_field_path["record_kind"] == "D8_CLOSURE_RECORD"
    assert (
        by_field_path["gap_dispositions.sealed_blocked_record_persistence.disposition"]
        == "explicitly still open"
    )


def test_the_still_open_disposition_is_not_flattened():
    envelope = module.build_aa4_stream_envelope(snapshot_seam=_real_seam())
    entries = envelope["stream_recorded_state"]
    disposition_entry = next(
        entry
        for entry in entries
        if entry["field_path"] == "gap_dispositions.sealed_blocked_record_persistence.disposition"
    )
    assert disposition_entry["value"] != "closed"
    assert disposition_entry["value"] == "explicitly still open"

    values = [entry["value"] for entry in entries]
    assert {type(value) for value in values} == {str, bool, int}


def test_the_recorded_state_being_blocked_does_not_make_the_read_state_blocked():
    envelope = module.build_aa4_stream_envelope(snapshot_seam=_real_seam())
    status_entry = next(
        entry for entry in envelope["stream_recorded_state"] if entry["field_path"] == "status"
    )
    assert status_entry["value"] == "expired"
    assert envelope["read_state"] == "RESOLVED"


def test_the_anchor_status_reports_the_aa4_stream_as_ref_reachable():
    envelope = module.build_aa4_stream_envelope(snapshot_seam=_real_seam())
    assert envelope["anchor_status"]["reachable_from_ref"] is True
    assert envelope["anchor_status"]["anchoring_worktree"] is None


def test_the_transcribed_records_are_byte_faithful():
    provider = StreamObjectSnapshotProvider(
        stream_id=module.STREAM_ID,
        commit=module.PINNED_COMMIT,
        artifact_paths=module.ARTIFACT_PATHS,
        citations=(),
    )
    raw_snapshot = provider()
    envelope = module.build_aa4_stream_envelope(snapshot_seam=_real_seam())

    for path in (
        "schemas/aa4_one_run_authorization.json",
        "schemas/aa4_d8_closure_record.json",
    ):
        assert (
            envelope["detail"]["transcribed_records"][path]
            == raw_snapshot["artifacts"][path]["parsed"]
        )

    assert set(envelope["detail"]["blob_sha256_by_artifact"]) == set(module.ARTIFACT_PATHS)


# ---- Blocked paths: one test per code, exact primary_reason, schema still valid ----------------


def test_a_raising_seam_yields_provider_unavailable():
    def _seam():
        raise RuntimeError("synthetic seam failure")

    envelope = module.build_aa4_stream_envelope(snapshot_seam=_seam)
    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.PORT_AA4_PROVIDER_UNAVAILABLE
    _validator().validate(envelope)


def test_a_malformed_pinned_commit_yields_its_own_code():
    snapshot = _good_snapshot()
    snapshot["commit_resolution"]["resolution_state"] = "MALFORMED"
    envelope = module.build_aa4_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_AA4_PINNED_COMMIT_MALFORMED
    _validator().validate(envelope)


def test_an_unresolvable_pinned_commit_yields_its_own_code():
    snapshot = _good_snapshot()
    snapshot["commit_resolution"]["resolution_state"] = "NOT_FOUND"
    envelope = module.build_aa4_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_AA4_PINNED_COMMIT_UNRESOLVED
    _validator().validate(envelope)


def test_an_absent_record_yields_its_own_code():
    snapshot = _good_snapshot()
    snapshot["artifacts"]["docs/aa4-d8-implementation-review.md"]["blob_present"] = False
    envelope = module.build_aa4_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_AA4_RECORD_ABSENT_AT_PINNED_COMMIT
    _validator().validate(envelope)


def test_a_malformed_record_yields_its_own_code():
    snapshot = _good_snapshot()
    snapshot["artifacts"]["schemas/aa4_d8_closure_record.json"]["parsed"] = None
    snapshot["artifacts"]["schemas/aa4_d8_closure_record.json"]["parse_error"] = "JSONDecodeError"
    envelope = module.build_aa4_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_AA4_RECORD_MALFORMED
    _validator().validate(envelope)


def test_an_absent_recorded_state_field_yields_its_own_code():
    snapshot = _good_snapshot()
    del snapshot["artifacts"]["schemas/aa4_one_run_authorization.json"]["parsed"]["consumed"]
    envelope = module.build_aa4_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_AA4_RECORDED_STATE_FIELD_ABSENT
    _validator().validate(envelope)


# ---- All six codes named, at least once each, in a positive equality assertion (self-check) ---


def test_all_six_reason_codes_are_named_in_this_file():
    expected = {
        module.PORT_AA4_PROVIDER_UNAVAILABLE,
        module.PORT_AA4_PINNED_COMMIT_MALFORMED,
        module.PORT_AA4_PINNED_COMMIT_UNRESOLVED,
        module.PORT_AA4_RECORD_ABSENT_AT_PINNED_COMMIT,
        module.PORT_AA4_RECORD_MALFORMED,
        module.PORT_AA4_RECORDED_STATE_FIELD_ABSENT,
    }
    assert expected == set(module.PRIMARY_REASON_PRECEDENCE)
    assert len(expected) == 6
