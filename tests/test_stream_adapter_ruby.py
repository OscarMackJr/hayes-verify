"""Behavioural fixture suite for `hayes_verify.stream_adapter_ruby.build_ruby_stream_envelope`
(ADAPT-04).

Reaches git only through `StreamObjectSnapshotProvider` (07-02's real, impure provider) -- never
`subprocess` directly, keeping this file off the sanctioned network-capable-importer list
`tests/test_stream_phase_governance.py` pins.

Two halves, mirroring `tests/test_stream_adapter_aa4.py`'s own convention:

- **Positive path:** driven by the REAL provider against the REAL object store, no monkeypatch, no
  decoy repository -- this is what proves REF-01's central claim (both declared citations resolve,
  the cited blob's hash matches what the record states) against the committed objects, not a
  synthetic stand-in for them.
- **Blocked paths:** driven by hand-built snapshot dicts. The adapter is pure, so a plain dict is a
  complete, sufficient seam -- no decoy repository is needed for any of the ten reason codes.

No RB6G18 record content is pasted beyond the literal `counts` and `negative_invariants` values
needed to drive each synthetic scenario, matching the real record's own values so the synthetic
"good" baseline is not a fiction unrelated to what the adapter will actually see.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

from hayes_verify import stream_adapter_aa4 as aa4_module
from hayes_verify import stream_adapter_ruby as module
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
    `stream_adapter_ruby.build_ruby_stream_envelope`'s docstring names."""
    provider = StreamObjectSnapshotProvider(
        stream_id=module.STREAM_ID,
        commit=module.PINNED_COMMIT,
        artifact_paths=module.ARTIFACT_PATHS,
        citations=module.CITATIONS,
    )
    manifest_anchor = _manifest_data()["streams"]["ruby"]["anchor"]

    def _seam() -> dict:
        snapshot = provider()
        anchor = dict(snapshot["anchor"])
        anchor["anchoring_worktree"] = manifest_anchor["anchoring_worktree"]
        anchor["anchoring_worktree_measured_utc"] = manifest_anchor["measured_utc"]
        snapshot["anchor"] = anchor
        return snapshot

    return _seam


# ---- Hand-built synthetic snapshots (blocked paths, no decoy repository needed) ---------------

_RB_PARSED = {
    "certification_id": "RB6G18-FINAL-RUBY-INTEGRATION-CLOSURE-1.0.0",
    "counts": {
        "active_without_certified_result": 2,
        "blocked_no_governed_runtime_route": 6,
        "certified_executed_pass": 6,
        "governed_source_absent": 14,
        "total_applicable_controls": 28,
    },
    "negative_invariants": {
        "aa4_state_remains_frozen": True,
        "evidence_absence_treated_as_fail": False,
        "evidence_absence_treated_as_pass": False,
        "fabricated_evidence_count": 0,
        "generic_pass_fallback": False,
        "new_controlled_evaluator_invocations": 0,
        "new_control_results_created": 0,
        "new_observed_benchmark_runs": 0,
        "subject_substitution_occurred": False,
        "total_observed_controlled_benchmark_runs": 2,
        "unauthorized_control_executions": 0,
    },
    "published_closure": {
        "blob_oid": "19dea0ade119f5ae04f29240300bd2177493f38b",
        "commit": "60904eea4668a03259d6cbf2ce0e745f70bf6be8",
        "raw_git_blob_sha256": "cfd8b78daa134eec1b8e8ca9f1e8d4c96161c0ff6a8a91af418e077b6f75eb76",
    },
    "result": "PASS",
    "status": "CERTIFIED",
}


def _good_artifact(parsed: dict | None = None) -> dict:
    return {
        "commit": module.PINNED_COMMIT,
        "path": module.ARTIFACT_PATHS[0],
        "blob_present": True,
        "blob_sha256": "e" * 64,
        "blob_bytes_length": 975,
        "parsed": parsed,
        "parse_error": None,
        "provider_error": None,
    }


def _good_commit_citation() -> dict:
    return {
        "requested": "60904eea4668a03259d6cbf2ce0e745f70bf6be8",
        "resolution_state": "RESOLVED",
        "object_name": "60904eea4668a03259d6cbf2ce0e745f70bf6be8",
        "object_type": "commit",
        "match_count": 1,
        "provider_error": None,
        "cited_by_field": "published_closure.commit",
        "recorded_form": "60904eea4668a03259d6cbf2ce0e745f70bf6be8",
        "stated_sha256": None,
        "computed_sha256": "",
    }


def _good_blob_citation() -> dict:
    return {
        "requested": "19dea0ade119f5ae04f29240300bd2177493f38b",
        "resolution_state": "RESOLVED",
        "object_name": "19dea0ade119f5ae04f29240300bd2177493f38b",
        "object_type": "blob",
        "match_count": 1,
        "provider_error": None,
        "cited_by_field": "published_closure.blob_oid",
        "recorded_form": "19dea0ade119f5ae04f29240300bd2177493f38b",
        "stated_sha256": "published_closure.raw_git_blob_sha256",
        "computed_sha256": "cfd8b78daa134eec1b8e8ca9f1e8d4c96161c0ff6a8a91af418e077b6f75eb76",
    }


def _good_snapshot() -> dict:
    return {
        "stream_id": "ruby",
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
            module.ARTIFACT_PATHS[0]: _good_artifact(copy.deepcopy(_RB_PARSED)),
        },
        "citations": [_good_commit_citation(), _good_blob_citation()],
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


# ---- Cross-check: this adapter's pinned constants match the manifest's own ruby entry ---------


def test_module_constants_match_the_manifest_pinned_values():
    ruby_entry = _manifest_data()["streams"]["ruby"]
    assert module.PINNED_COMMIT == ruby_entry["commit"]
    assert list(module.ARTIFACT_PATHS) == ruby_entry["artifacts"]
    # 08-REVIEW.md WR-08: the CPP3 twin of this test asserts all three citation fields; this one
    # asserted only the latter two. `cited_by_field` is the key the adapter correlates a citation
    # with the record's own declared evidence by -- and the key `CITED_FIELD_PATHS` and the
    # PORT_RB_CITATION_SET_DIVERGED gate are both derived from -- so a drift between
    # `stream_adapter_ruby.CITATIONS` and the manifest in that field would have gone unreported.
    assert [c["cited_by_field"] for c in module.CITATIONS] == [
        c["cited_by_field"] for c in ruby_entry["citations"]
    ]
    assert [c["recorded_form"] for c in module.CITATIONS] == [
        c["recorded_form"] for c in ruby_entry["citations"]
    ]
    assert [c["stated_sha256_field"] for c in module.CITATIONS] == [
        c["stated_sha256_field"] for c in ruby_entry["citations"]
    ]
    # 11-CLAIM-INVENTORY.md row 8 (STRENGTHEN-THEN-MARKER): `CITED_FIELD_PATHS` is a pure
    # derivation from `CITATIONS`, and the assertions above already pin `CITATIONS` to the
    # manifest -- but no assertion anywhere named `CITED_FIELD_PATHS` itself, so the module's own
    # gate's reference walk reported it unreferenced. Rather than retreat from a claim that is
    # actually true, this pins `CITED_FIELD_PATHS` directly, by `==` against a derivation built
    # fresh here from `CITATIONS` (never a restated literal copy of the paths), so a future change
    # to how the tuple comprehension itself is built -- not merely to the manifest data it traces
    # back to -- is caught too.
    expected_cited_field_paths = tuple(
        citation["cited_by_field"]
        for citation in module.CITATIONS
        if isinstance(citation["cited_by_field"], str)
    )
    assert module.CITED_FIELD_PATHS == expected_cited_field_paths


_IDENTITY_LABEL_ORDER = ["target", "authorization", "reviewer", "evidence", "certification"]


def test_the_identity_sources_match_the_manifest_identity_block():
    """D8-09's constant-level provenance half (D8-06): the adapter's duplicated IDENTITY_SOURCES
    must equal the manifest's own ruby.identity block, by equality never containment, so a
    reordering is caught and not just a membership change."""
    manifest_identity = _manifest_data()["streams"]["ruby"]["identity"]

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
    `build_ruby_stream_envelope` is safe only because every artifact named in `IDENTITY_SOURCES` is
    also named in `RECORDED_STATE_SOURCES`, so an unreadable identity artifact already forces
    PORT_RB_RECORD_ABSENT_AT_PINNED_COMMIT/PORT_RB_RECORD_MALFORMED and therefore a BLOCKED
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

    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)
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
    """D8-03 leg 1, Ruby's own two declared identity values (evidence, certification), re-read
    directly through git and parsed by this file's own walker -- never through the adapter under
    test."""
    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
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

    assert compared == 2


def test_every_declared_identity_value_sits_in_a_blob_whose_hash_the_envelope_records():
    """D8-03 leg 2: the blob containing each identity value hashes to the envelope's own
    `detail.blob_sha256_by_artifact` entry, and that hash is over raw bytes rather than a
    re-serialised parse (the shipped D7-14 non-circularity guard, kept here). Ruby carries only
    one artifact, so the distinct-artifact count is exactly 1 -- a run that only ever touched a
    second, nonexistent artifact fails here."""
    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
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
    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
    observed = [(entry["label"], entry["presence"]) for entry in envelope["identity"]]
    assert observed == [
        ("target", "NOT_DECLARED"),
        ("authorization", "NOT_DECLARED"),
        ("reviewer", "NOT_DECLARED"),
        ("evidence", "DECLARED"),
        ("certification", "DECLARED"),
    ]


def test_the_three_not_declared_identity_entries_carry_the_structural_null_triple():
    """Ruby records three NOT_DECLARED entries. Asserted explicitly here rather than only
    skipped inside the comparison loop above, so a future record that starts declaring a target,
    authorization or reviewer identity turns this test red and forces the binding table to be
    revisited rather than quietly under-reporting."""
    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
    not_declared_labels = {"target", "authorization", "reviewer"}
    checked = 0
    for entry in envelope["identity"]:
        if entry["label"] not in not_declared_labels:
            continue
        assert entry["presence"] == "NOT_DECLARED"
        assert entry["declared_by"] is None
        assert entry["field_path"] is None
        assert entry["value"] is None
        checked += 1
    assert checked == 3


def test_the_evidence_identity_is_the_blob_oid_the_record_declares_and_the_manifest_pins():
    """The one place a stream's identity and its own citation set name the same object: this
    binds them, so a future divergence between the two surfaces fails rather than passing
    quietly."""
    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
    evidence_entry = next(entry for entry in envelope["identity"] if entry["label"] == "evidence")
    assert evidence_entry["field_path"] == "published_closure.blob_oid"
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
        c for c in envelope["citations"] if c["cited_by_field"] == "published_closure.blob_oid"
    )
    assert citation["object_name"] == evidence_entry["value"]


# ---- Positive path: real provider, real object store, no monkeypatch -------------------------


def test_the_ruby_envelope_reads_resolved_against_the_committed_record():
    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
    assert envelope["read_state"] == "RESOLVED"
    assert envelope["reasons"] == []
    assert envelope["primary_reason"] is None
    assert envelope["module"] == "stream_adapter_ruby"
    assert envelope["stream_id"] == "ruby"


def test_the_ruby_envelope_validates_against_the_portfolio_schema():
    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
    _validator().validate(envelope)


def test_the_recorded_state_is_transcribed_from_three_named_fields():
    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
    entries = envelope["stream_recorded_state"]
    assert len(entries) == 3
    pairs = {(entry["declared_by"], entry["field_path"]) for entry in entries}
    assert pairs == set(module.RECORDED_STATE_SOURCES)

    by_field_path = {entry["field_path"]: entry["value"] for entry in entries}
    assert by_field_path["certification_id"] == "RB6G18-FINAL-RUBY-INTEGRATION-CLOSURE-1.0.0"
    assert by_field_path["status"] == "CERTIFIED"
    assert by_field_path["result"] == "PASS"


def test_the_ruby_stream_records_three_entries_where_aa4_records_five():
    assert len(module.RECORDED_STATE_SOURCES) == 3
    assert len(aa4_module.RECORDED_STATE_SOURCES) == 5


def test_both_declared_citations_resolve_with_their_recorded_types():
    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
    citations = envelope["citations"]
    assert len(citations) == 2
    by_field = {c["cited_by_field"]: c for c in citations}
    assert by_field["published_closure.commit"]["resolution_state"] == "RESOLVED"
    assert by_field["published_closure.commit"]["object_type"] == "commit"
    assert by_field["published_closure.blob_oid"]["resolution_state"] == "RESOLVED"
    assert by_field["published_closure.blob_oid"]["object_type"] == "blob"


def test_the_cited_blob_hash_is_verified_against_the_hash_the_record_states():
    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
    by_field = {c["cited_by_field"]: c for c in envelope["citations"]}

    blob_citation = by_field["published_closure.blob_oid"]
    expected_hash = "cfd8b78daa134eec1b8e8ca9f1e8d4c96161c0ff6a8a91af418e077b6f75eb76"
    assert blob_citation["stated_sha256"] == expected_hash
    assert blob_citation["computed_sha256"] == expected_hash
    assert blob_citation["hash_verified"] is True

    commit_citation = by_field["published_closure.commit"]
    assert commit_citation["hash_verified"] is None


def test_the_counts_and_negative_invariants_are_transcribed_intact():
    provider = StreamObjectSnapshotProvider(
        stream_id=module.STREAM_ID,
        commit=module.PINNED_COMMIT,
        artifact_paths=module.ARTIFACT_PATHS,
        citations=module.CITATIONS,
    )
    raw_snapshot = provider()
    raw_parsed = raw_snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]

    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
    transcribed = envelope["detail"]["transcribed_records"][module.ARTIFACT_PATHS[0]]

    assert set(transcribed["counts"]) == set(raw_parsed["counts"]) == {
        "active_without_certified_result",
        "blocked_no_governed_runtime_route",
        "certified_executed_pass",
        "governed_source_absent",
        "total_applicable_controls",
    }
    assert transcribed["counts"] == raw_parsed["counts"]

    assert len(transcribed["negative_invariants"]) == 11
    assert transcribed["negative_invariants"] == raw_parsed["negative_invariants"]


def test_the_aa4_claim_is_both_carried_verbatim_and_flagged():
    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
    assertions = envelope["cross_stream_assertions"]
    assert len(assertions) == 1
    assert assertions[0] == {
        "asserted_by_stream": "ruby",
        "about_stream": "aa4",
        "key": "negative_invariants.aa4_state_remains_frozen",
        "value": True,
    }

    transcribed = envelope["detail"]["transcribed_records"][module.ARTIFACT_PATHS[0]]
    assert transcribed["negative_invariants"]["aa4_state_remains_frozen"] is True


def test_no_unflagged_cross_stream_key_exists_in_the_ruby_record():
    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
    transcribed = envelope["detail"]["transcribed_records"][module.ARTIFACT_PATHS[0]]
    negative_invariants = transcribed["negative_invariants"]

    other_stream_tokens = ("aa4", "cpp3", "rb6g")
    cross_stream_keys = {
        key
        for key in negative_invariants
        if any(token in key.lower() for token in other_stream_tokens)
    }

    flagged_keys = {
        field_path.split(".", 1)[1]
        for field_path, _about_stream in module.CROSS_STREAM_ASSERTION_SOURCES
        if field_path.startswith("negative_invariants.")
    }

    assert cross_stream_keys == flagged_keys


# ---- Blocked paths: one test per code, exact primary_reason, schema still valid ----------------


def test_a_raising_seam_yields_provider_unavailable():
    def _seam():
        raise RuntimeError("synthetic seam failure")

    envelope = module.build_ruby_stream_envelope(snapshot_seam=_seam)
    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.PORT_RB_PROVIDER_UNAVAILABLE
    _validator().validate(envelope)


def test_a_malformed_pinned_commit_yields_pinned_commit_malformed():
    snapshot = _good_snapshot()
    snapshot["commit_resolution"]["resolution_state"] = "MALFORMED"
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_RB_PINNED_COMMIT_MALFORMED
    _validator().validate(envelope)


def test_an_unresolvable_pinned_commit_yields_pinned_commit_unresolved():
    snapshot = _good_snapshot()
    snapshot["commit_resolution"]["resolution_state"] = "NOT_FOUND"
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_RB_PINNED_COMMIT_UNRESOLVED
    _validator().validate(envelope)


def test_an_absent_record_yields_record_absent_at_pinned_commit():
    snapshot = _good_snapshot()
    snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["blob_present"] = False
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_RB_RECORD_ABSENT_AT_PINNED_COMMIT
    _validator().validate(envelope)


def test_a_malformed_record_yields_record_malformed():
    snapshot = _good_snapshot()
    snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"] = None
    snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parse_error"] = "JSONDecodeError"
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_RB_RECORD_MALFORMED
    _validator().validate(envelope)


def test_an_absent_recorded_state_field_yields_recorded_state_field_absent():
    snapshot = _good_snapshot()
    del snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]["status"]
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_RB_RECORDED_STATE_FIELD_ABSENT
    _validator().validate(envelope)


def test_a_malformed_citation_yields_citation_malformed():
    snapshot = _good_snapshot()
    citation = snapshot["citations"][0]
    citation["resolution_state"] = "MALFORMED"
    citation["object_name"] = ""
    citation["object_type"] = ""
    citation["match_count"] = 0
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_RB_CITATION_MALFORMED
    assert len(envelope["citations"]) == 2
    _validator().validate(envelope)


def test_an_unresolvable_citation_blocks_and_is_still_listed():
    snapshot = _good_snapshot()
    citation = snapshot["citations"][0]
    citation["resolution_state"] = "NOT_FOUND"
    citation["object_name"] = ""
    citation["object_type"] = ""
    citation["match_count"] = 0
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.PORT_RB_CITATION_UNRESOLVED
    assert len(envelope["citations"]) == 2
    _validator().validate(envelope)


def test_an_ambiguous_citation_yields_citation_ambiguous():
    snapshot = _good_snapshot()
    citation = snapshot["citations"][0]
    citation["resolution_state"] = "AMBIGUOUS"
    citation["object_name"] = ""
    citation["object_type"] = ""
    citation["match_count"] = 2
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_RB_CITATION_AMBIGUOUS
    assert len(envelope["citations"]) == 2
    _validator().validate(envelope)


def test_a_cited_hash_mismatch_blocks_rather_than_reports():
    snapshot = _good_snapshot()
    blob_citation = snapshot["citations"][1]
    assert blob_citation["cited_by_field"] == "published_closure.blob_oid"
    # Differs from the record's stated hash by a single trailing character.
    blob_citation["computed_sha256"] = (
        "cfd8b78daa134eec1b8e8ca9f1e8d4c96161c0ff6a8a91af418e077b6f75eb77"
    )
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.PORT_RB_CITED_HASH_MISMATCH

    by_field = {c["cited_by_field"]: c for c in envelope["citations"]}
    mismatched = by_field["published_closure.blob_oid"]
    assert mismatched["hash_verified"] is False
    assert mismatched["stated_sha256"] is not None
    assert mismatched["computed_sha256"] is not None
    assert mismatched["stated_sha256"] != mismatched["computed_sha256"]
    _validator().validate(envelope)


def test_a_vanished_stated_hash_claim_blocks_rather_than_reading_as_no_claim():
    """08-REVIEW.md CR-01's driving test. The manifest pins this citation as hash-bearing
    (`stated_sha256_field: published_closure.raw_git_blob_sha256`). When the record stops stating
    that hash, the old adapter left `stated_value` at `None` and skipped verification, producing a
    `RESOLVED` envelope whose blob citation was byte-indistinguishable from the commit citation,
    which legitimately states no hash at all -- a *declared-then-vanished* claim rendered identical
    to a *never-declared* one. The paired assertion on the commit citation below is what makes that
    indistinguishability the thing under test rather than an aside."""
    snapshot = _good_snapshot()
    del snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]["published_closure"][
        "raw_git_blob_sha256"
    ]
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)

    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.PORT_RB_CITED_HASH_UNVERIFIABLE

    by_field = {c["cited_by_field"]: c for c in envelope["citations"]}
    unverifiable = by_field["published_closure.blob_oid"]
    assert unverifiable["stated_sha256"] is None
    assert unverifiable["hash_verified"] is None

    # The commit citation states no hash and never did: it must draw no code, so the new code
    # distinguishes a vanished claim from an absent one rather than firing on both.
    commit_citation = by_field["published_closure.commit"]
    assert commit_citation["stated_sha256"] is None
    assert commit_citation["hash_verified"] is None
    detail = next(
        reason["detail"]
        for reason in envelope["reasons"]
        if reason["code"] == module.PORT_RB_CITED_HASH_UNVERIFIABLE
    )
    assert detail["cited_by_field"] == ["published_closure.blob_oid"]

    _validator().validate(envelope)


def test_an_explicitly_null_stated_hash_is_also_unverifiable():
    """A record that declares the hash field as `null` has stated no hash to compare against. The
    manifest still pins the citation as hash-bearing, so this fails closed exactly as a vanished
    field does -- `present` alone is not enough to trust the claim."""
    snapshot = _good_snapshot()
    snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]["published_closure"][
        "raw_git_blob_sha256"
    ] = None
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.PORT_RB_CITED_HASH_UNVERIFIABLE
    _validator().validate(envelope)


def test_a_resolved_citation_with_no_computed_hash_blocks_rather_than_reading_as_no_claim():
    """The other half of CR-01: the record states its hash, the citation resolved, and the
    provider computed nothing to compare it against. `computed_sha256`'s `or None` coercion turned
    an empty string into "no computed hash" and the whole verification path evaporated."""
    snapshot = _good_snapshot()
    blob_citation = snapshot["citations"][1]
    assert blob_citation["cited_by_field"] == "published_closure.blob_oid"
    assert blob_citation["resolution_state"] == "RESOLVED"
    blob_citation["computed_sha256"] = ""

    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.PORT_RB_CITED_HASH_UNVERIFIABLE

    by_field = {c["cited_by_field"]: c for c in envelope["citations"]}
    assert by_field["published_closure.blob_oid"]["computed_sha256"] is None
    assert by_field["published_closure.blob_oid"]["hash_verified"] is None
    _validator().validate(envelope)


def test_an_unresolved_citation_does_not_additionally_report_an_unverifiable_hash():
    """The guard that keeps the new code specific: a citation that never resolved produced no
    bytes to hash, so `PORT_RB_CITATION_UNRESOLVED` is the whole cause and
    `PORT_RB_CITED_HASH_UNVERIFIABLE` must not pile on. Without this the coarser code would attach
    itself to every unresolved hash-bearing citation and stop meaning anything specific."""
    snapshot = _good_snapshot()
    blob_citation = snapshot["citations"][1]
    assert blob_citation["cited_by_field"] == "published_closure.blob_oid"
    blob_citation["resolution_state"] = "NOT_FOUND"
    blob_citation["object_name"] = ""
    blob_citation["match_count"] = 0
    blob_citation["computed_sha256"] = ""

    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_RB_CITATION_UNRESOLVED
    reported = {reason["code"] for reason in envelope["reasons"]}
    assert module.PORT_RB_CITED_HASH_UNVERIFIABLE not in reported
    _validator().validate(envelope)


def test_dropping_every_citation_diverges_rather_than_reading_resolved():
    """08-REVIEW.md CR-02's driving test, the coarsest direction: a provider or manifest that loses
    both of RB6G18's declared citations used to produce a fully RESOLVED, fully schema-valid
    envelope carrying zero citations. Ruby's `evidence` identity binding *is*
    `published_closure.blob_oid` -- the very object whose citation vanished here."""
    snapshot = _good_snapshot()
    snapshot["citations"] = []
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)

    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.PORT_RB_CITATION_SET_DIVERGED
    assert envelope["citations"] == []

    detail = next(
        reason["detail"]
        for reason in envelope["reasons"]
        if reason["code"] == module.PORT_RB_CITATION_SET_DIVERGED
    )
    assert detail["declared_only"] == [
        ["published_closure.blob_oid", "published_closure.commit"]
    ]
    assert detail["manifest_only"] == [[]]
    _validator().validate(envelope)


def test_a_record_that_no_longer_declares_a_cited_field_diverges():
    """The other direction, and the one CPP3's twin gate exists to catch: the manifest still pins
    two citations, but the record itself stopped declaring one of the fields they are cited by. A
    divergence in either direction fails closed, never only the direction that happens to be
    convenient."""
    snapshot = _good_snapshot()
    del snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]["published_closure"]["commit"]
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)

    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.PORT_RB_CITATION_SET_DIVERGED

    detail = next(
        reason["detail"]
        for reason in envelope["reasons"]
        if reason["code"] == module.PORT_RB_CITATION_SET_DIVERGED
    )
    assert detail["declared_only"] == [[]]
    assert detail["manifest_only"] == [["published_closure.commit"]]
    _validator().validate(envelope)


def test_a_non_dict_citation_entry_is_recorded_rather_than_silently_dropped():
    """08-REVIEW.md CR-02's narrower half. The comment above the citation loop reads *"never drop
    an unresolvable citation from the array (REF-01)"*, and directly underneath it a bare
    `continue` discarded any malformed entry with no reason code at all. A garbled entry now draws
    PORT_RB_CITATION_MALFORMED, and -- because it contributes no `cited_by_field` to the pinned set
    -- the set-divergence gate as well."""
    snapshot = _good_snapshot()
    snapshot["citations"] = [snapshot["citations"][0], "not-a-mapping"]
    envelope = module.build_ruby_stream_envelope(snapshot_seam=lambda: snapshot)

    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == module.PORT_RB_CITATION_MALFORMED

    reported = {reason["code"] for reason in envelope["reasons"]}
    assert module.PORT_RB_CITATION_SET_DIVERGED in reported

    detail = next(
        reason["detail"]
        for reason in envelope["reasons"]
        if reason["code"] == module.PORT_RB_CITATION_MALFORMED
    )
    assert detail["entry_type"] == ["str"]
    _validator().validate(envelope)


def test_the_pinned_citation_field_paths_are_derived_from_the_citation_table():
    """`CITED_FIELD_PATHS` is what the divergence gate probes the record for. Deriving it from
    `CITATIONS` (which `test_module_constants_match_the_manifest_pinned_values` above ties to the
    manifest) is what stops the gate keying on a field this stream does not actually pin."""
    assert module.CITED_FIELD_PATHS == (
        "published_closure.commit",
        "published_closure.blob_oid",
    )
    assert list(module.CITED_FIELD_PATHS) == [c["cited_by_field"] for c in module.CITATIONS]


# ---- Every declared code named, at least once, in a positive equality assertion (self-check) ---


def test_every_declared_reason_code_is_named_in_this_file():
    """Renamed from `test_all_ten_reason_codes_are_named_in_this_file` by 08-REVIEW.md CR-01: the
    count is no longer in the function name, so a deliberate change to the vocabulary size does not
    have to rename the test each time. The enumeration below stays hand-written -- deriving it from
    `PRIMARY_REASON_PRECEDENCE` would make the equality tautological and this file's coverage of
    each code unprovable."""
    expected = {
        module.PORT_RB_PROVIDER_UNAVAILABLE,
        module.PORT_RB_PINNED_COMMIT_MALFORMED,
        module.PORT_RB_PINNED_COMMIT_UNRESOLVED,
        module.PORT_RB_RECORD_ABSENT_AT_PINNED_COMMIT,
        module.PORT_RB_RECORD_MALFORMED,
        module.PORT_RB_RECORDED_STATE_FIELD_ABSENT,
        module.PORT_RB_CITATION_MALFORMED,
        module.PORT_RB_CITATION_UNRESOLVED,
        module.PORT_RB_CITATION_AMBIGUOUS,
        module.PORT_RB_CITATION_SET_DIVERGED,
        module.PORT_RB_CITED_HASH_MISMATCH,
        module.PORT_RB_CITED_HASH_UNVERIFIABLE,
    }
    assert expected == set(module.PRIMARY_REASON_PRECEDENCE)
    assert len(expected) == 12
