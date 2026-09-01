"""Reader-level integration gates for `hayes_verify.stream_portfolio_reader` (Phase 7 Plan 08).

Every other Phase 7 fixture suite proves its own module in isolation, against a hand-built snapshot
or a real seam it constructs itself. This file is the one that drives the assembled composition root
-- `read_all_streams()` -- against the live object store with nothing injected, and holds it to the
phase's actual ROADMAP success criteria: exactly three envelopes, all addressed by pinned commit,
every citation resolving, the carried payload proven transcribed rather than derived, and the anchor
asymmetry reported rather than flattened.

Never monkeypatch the provider anywhere in this file, and never import `subprocess` -- this file's
own stem starts with `test_stream_`, so `tests/test_stream_phase_governance.py`'s derived phase
surface already covers it, and it carries no sanctioned network-capable import of its own.

The module-scoped `envelopes` fixture below calls `read_all_streams()` exactly once per test session
for this file; every test that only needs to read the result shares that one real-git-backed call
rather than re-driving the object store per test.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from hayes_verify import stream_adapter_aa4 as aa4_module
from hayes_verify import stream_adapter_cpp3 as cpp3_module
from hayes_verify import stream_adapter_ruby as ruby_module
from hayes_verify.stream_git_object_provider import (
    ALLOWED_GIT_VERBS,
    REPOSITORY_ROOT,
    anchor_status,
    read_blob_bytes_at,
    resolve_object,
)
from hayes_verify.stream_portfolio_reader import (
    PortfolioStreamSetError,
    load_manifest,
    read_all_streams,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schemas" / "stream_portfolio_envelope.schema.json"


def _schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8-sig"))


def _validator() -> Draft202012Validator:
    return Draft202012Validator(_schema())


@pytest.fixture(scope="module")
def envelopes() -> tuple[dict, ...]:
    return read_all_streams()


# ---- Task 1: cardinality, addressing, the live-object-store gate -----------------------------


def test_reader_produces_exactly_three_named_envelopes(envelopes):
    """D7-19's assertion, at reader level. Set equality on `module`, ordered-tuple equality on
    `stream_id` -- both would be defeated by a silent reorder or a duplicate."""
    assert len(envelopes) == 3
    assert {envelope["module"] for envelope in envelopes} == {
        "stream_adapter_aa4",
        "stream_adapter_ruby",
        "stream_adapter_cpp3",
    }
    assert tuple(envelope["stream_id"] for envelope in envelopes) == ("aa4", "ruby", "cpp3")


def test_a_manifest_missing_a_stream_raises_rather_than_returning_two(tmp_path):
    """D7-19's 'fewer than three fails in Phase 7, regardless of cause', made executable. The
    scratch manifest lives only under `tmp_path`; no committed file is touched."""
    real_manifest = load_manifest()
    mutated = copy.deepcopy(real_manifest)
    del mutated["streams"]["cpp3"]

    scratch_schemas_dir = tmp_path / "schemas"
    scratch_schemas_dir.mkdir()
    (scratch_schemas_dir / "stream_manifest.json").write_text(
        json.dumps(mutated), encoding="utf-8"
    )

    with pytest.raises(PortfolioStreamSetError, match="cpp3"):
        load_manifest(repository_root=tmp_path)


def test_all_three_streams_resolve_from_committed_objects(envelopes):
    """D7-03's second half at reader level: a pruned or gc'd stream object turns this test red
    rather than letting the portfolio silently degrade to two streams. The failure message names
    the stream and its `primary_reason` explicitly, so a future reader of a red suite is told what
    it means without having to reconstruct it."""
    for envelope in envelopes:
        assert envelope["read_state"] == "RESOLVED", (
            f"stream {envelope['stream_id']!r} did not resolve: "
            f"primary_reason={envelope['primary_reason']!r}, reasons={envelope['reasons']!r}"
        )
        assert envelope["reasons"] == []


def test_every_stream_is_addressed_by_pinned_commit_not_by_head(envelopes):
    """D7-04: every stream is addressed by pinned commit, never by path at HEAD -- checkable here
    because `HEAD` is itself rejected as `MALFORMED` by `OBJECT_NAME_PATTERN`, so no pinned commit
    can ever equal it. The AA4 envelope's pinned commit is deliberately the `v1.0.1` tag's commit,
    not the branch tip, even though its records also exist at HEAD (D7-04/D7-05)."""
    head_result = resolve_object("HEAD", repository_root=REPOSITORY_ROOT)
    assert head_result["resolution_state"] == "MALFORMED"

    manifest = load_manifest()
    for envelope in envelopes:
        pinned = envelope["detail"]["pinned_commit"]
        assert len(pinned) == 40
        assert all(c in "0123456789abcdef" for c in pinned)
        assert pinned == manifest["streams"][envelope["stream_id"]]["commit"]

    aa4_envelope = next(e for e in envelopes if e["stream_id"] == "aa4")
    assert aa4_envelope["detail"]["pinned_commit"] == "c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b"


def test_all_three_envelopes_validate_against_the_portfolio_schema(envelopes):
    validator = _validator()
    for envelope in envelopes:
        errors = list(validator.iter_errors(envelope))
        assert errors == [], f"{envelope['stream_id']}: {[e.message for e in errors]}"


def test_recorded_abbreviations_expand_to_the_pinned_object_names(envelopes):
    """D7-01's derive/pin gate at reader level: a divergence between what the CPP3 record
    abbreviates and what the manifest pins fails rather than passing quietly."""
    manifest = load_manifest()
    cpp3_manifest_citations_by_field = {
        citation["cited_by_field"]: citation
        for citation in manifest["streams"]["cpp3"]["citations"]
    }

    cpp3_envelope = next(e for e in envelopes if e["stream_id"] == "cpp3")
    abbreviated = [
        citation for citation in cpp3_envelope["citations"] if len(citation["recorded_form"]) < 40
    ]
    assert abbreviated, "no abbreviated CPP3 citations found -- non-vacuity guard"

    for citation in abbreviated:
        object_name = citation["object_name"]
        assert len(object_name) == 40
        assert object_name.startswith(citation["recorded_form"])
        pinned = cpp3_manifest_citations_by_field[citation["cited_by_field"]]
        assert object_name == pinned["object_name"]


def test_the_reason_vocabularies_do_not_overlap_across_streams():
    """D7-07's namespace separation: a Ruby code appearing in an AA4 envelope becomes detectable
    by pattern rather than by inspection."""
    aa4_codes = set(aa4_module.PRIMARY_REASON_PRECEDENCE)
    ruby_codes = set(ruby_module.PRIMARY_REASON_PRECEDENCE)
    cpp3_codes = set(cpp3_module.PRIMARY_REASON_PRECEDENCE)

    assert aa4_codes.isdisjoint(ruby_codes)
    assert aa4_codes.isdisjoint(cpp3_codes)
    assert ruby_codes.isdisjoint(cpp3_codes)

    assert all(code.startswith("PORT_AA4_") for code in aa4_codes)
    assert all(code.startswith("PORT_RB_") for code in ruby_codes)
    assert all(code.startswith("PORT_CPP3_") for code in cpp3_codes)


# ---- Task 2: the transcribed-not-derived gate -------------------------------------------------


def _json_artifacts_by_stream() -> list[tuple[str, str, str]]:
    """`(stream_id, commit, artifact_path)` for every JSON artifact across the three streams,
    derived from the manifest so a manifest edit grows or shrinks this list rather than a
    hand-copied enumeration silently drifting from what it claims to describe."""
    manifest = load_manifest()
    return [
        (stream_id, stream["commit"], artifact_path)
        for stream_id, stream in manifest["streams"].items()
        for artifact_path in stream["artifacts"]
        if artifact_path.endswith(".json")
    ]


def _assert_key_sets_match(expected, actual, path: str = "$") -> None:
    """Recursively asserts that `expected` and `actual` carry the same key set at every dict node
    the comparison reaches -- additional to (never a substitute for) the deep-equality assertion
    each caller also performs, since a key added alongside an unrelated value change could in
    principle be masked by a coincidental value collision."""
    if isinstance(expected, dict) and isinstance(actual, dict):
        assert set(expected) == set(actual), (
            f"key sets differ at {path}: only-in-independent-parse={set(expected) - set(actual)}, "
            f"only-in-carried-payload={set(actual) - set(expected)}"
        )
        for key in expected:
            _assert_key_sets_match(expected[key], actual[key], f"{path}.{key}")
    elif isinstance(expected, list) and isinstance(actual, list):
        assert len(expected) == len(actual), f"list length differs at {path}"
        for index, (item_expected, item_actual) in enumerate(zip(expected, actual)):
            _assert_key_sets_match(item_expected, item_actual, f"{path}[{index}]")


def test_the_carried_payload_reproduces_the_pinned_object_bytes(envelopes):
    """The strongest available form of 'transcribed, not derived': any rename, reorder into a
    different structure, projection, curation or coercion between the object and the payload makes
    these two objects unequal. Also asserts no key was added: the two dicts' key sets match at
    every level the comparison reaches."""
    json_artifacts = _json_artifacts_by_stream()
    assert len(json_artifacts) == 4, "expected exactly four JSON artifacts across the three streams"

    envelope_by_stream = {envelope["stream_id"]: envelope for envelope in envelopes}
    for stream_id, commit, artifact_path in json_artifacts:
        raw_bytes = read_blob_bytes_at(commit, artifact_path, repository_root=REPOSITORY_ROOT)
        assert raw_bytes is not None, f"{stream_id}:{artifact_path} did not resolve"
        independently_parsed = json.loads(raw_bytes)

        carried = envelope_by_stream[stream_id]["detail"]["transcribed_records"][artifact_path]
        assert carried == independently_parsed
        _assert_key_sets_match(independently_parsed, carried)


def test_the_carried_hash_is_the_hash_of_the_raw_object_not_of_a_reserialization(envelopes):
    """`aa4_run_record_sink.py`'s `record_sha256` is the canonical-serialization precedent and is
    deliberately not followed here. The second assertion below is what makes the first one mean
    something: without it, a provider that hashed a canonical re-serialization would pass a test
    that recomputed the same re-serialization."""
    json_artifacts = _json_artifacts_by_stream()
    envelope_by_stream = {envelope["stream_id"]: envelope for envelope in envelopes}

    for stream_id, commit, artifact_path in json_artifacts:
        raw_bytes = read_blob_bytes_at(commit, artifact_path, repository_root=REPOSITORY_ROOT)
        assert raw_bytes is not None
        raw_sha256 = hashlib.sha256(raw_bytes).hexdigest()

        carried_hash = envelope_by_stream[stream_id]["detail"]["blob_sha256_by_artifact"][
            artifact_path
        ]
        assert carried_hash == raw_sha256

        parsed = json.loads(raw_bytes)
        reserialized_sha256 = hashlib.sha256(
            json.dumps(parsed, sort_keys=True).encode("utf-8")
        ).hexdigest()
        assert carried_hash != reserialized_sha256


def test_the_two_markdown_artifacts_carry_a_hash_and_no_parsed_payload(envelopes):
    """A document that is not JSON is not silently parsed into one (D7-11)."""
    manifest = load_manifest()
    md_artifacts = [
        artifact_path
        for artifact_path in manifest["streams"]["aa4"]["artifacts"]
        if artifact_path.endswith(".md")
    ]
    assert len(md_artifacts) == 2

    aa4_envelope = next(e for e in envelopes if e["stream_id"] == "aa4")
    for artifact_path in md_artifacts:
        assert artifact_path in aa4_envelope["detail"]["blob_sha256_by_artifact"]
        assert len(aa4_envelope["detail"]["blob_sha256_by_artifact"][artifact_path]) == 64
        assert artifact_path not in aa4_envelope["detail"]["transcribed_records"]


def test_every_cited_object_resolves_at_reader_level(envelopes):
    """REF-01's reader-level enforcing check: an unresolvable citation fails here, it is never
    skipped and never silently dropped."""
    manifest = load_manifest()
    expected_pairs = {
        (stream_id, citation["cited_by_field"])
        for stream_id, stream in manifest["streams"].items()
        for citation in stream["citations"]
    }
    assert len(expected_pairs) == 9

    collected = [
        (envelope["stream_id"], citation)
        for envelope in envelopes
        for citation in envelope["citations"]
    ]
    assert len(collected) == 9

    for stream_id, citation in collected:
        assert citation["resolution_state"] == "RESOLVED", (
            f"{stream_id}:{citation['cited_by_field']} did not resolve: {citation}"
        )

    collected_pairs = {(stream_id, citation["cited_by_field"]) for stream_id, citation in collected}
    assert collected_pairs == expected_pairs


def test_the_ruby_cited_hash_is_verified_end_to_end(envelopes):
    ruby_envelope = next(e for e in envelopes if e["stream_id"] == "ruby")
    blob_citation = next(c for c in ruby_envelope["citations"] if c["object_type"] == "blob")

    assert blob_citation["hash_verified"] is True
    assert blob_citation["stated_sha256"] == blob_citation["computed_sha256"]
    assert (
        blob_citation["computed_sha256"]
        == "cfd8b78daa134eec1b8e8ca9f1e8d4c96161c0ff6a8a91af418e077b6f75eb76"
    )


# ---- Task 3: anchor status reporting -----------------------------------------------------------


def test_the_aa4_stream_is_anchored_by_a_ref(envelopes):
    aa4_envelope = next(e for e in envelopes if e["stream_id"] == "aa4")
    anchor = aa4_envelope["anchor_status"]
    assert anchor["reachable_from_ref"] is True
    assert anchor["containing_refs"], "expected at least one containing ref"
    assert any(ref.endswith("v1.0.1") for ref in anchor["containing_refs"])
    assert anchor["anchoring_worktree"] is None


def test_the_ruby_and_cpp3_streams_are_reachable_from_no_ref(envelopes):
    """Removing or pruning `C:/temp/hayes-rb0-benchmark` makes the entire v2.0 evidence base
    eligible for `git gc`; this test is the run-time record of that fragility, not a defect report
    (D7-02). If this ever fails because a ref now contains either commit, the correct response is
    to STOP and report -- either the anchor situation genuinely changed, which Phase 8 and 9 must
    know about, or this layer created a ref, which D7-02 forbids absolutely."""
    manifest = load_manifest()
    for stream_id in ("ruby", "cpp3"):
        envelope = next(e for e in envelopes if e["stream_id"] == stream_id)
        anchor = envelope["anchor_status"]
        assert anchor["reachable_from_ref"] is False
        assert anchor["containing_refs"] == []
        assert anchor["is_ancestor_of_head"] is False
        assert (
            anchor["anchoring_worktree"]
            == manifest["streams"][stream_id]["anchor"]["anchoring_worktree"]
        )
        assert anchor["anchoring_worktree"] == "C:/temp/hayes-rb0-benchmark"


def test_the_anchor_asymmetry_is_reported_not_flattened(envelopes):
    """Flattening the three anchor statuses into a uniform shape is IDENT-02's collapse."""
    anchors = {envelope["stream_id"]: envelope["anchor_status"] for envelope in envelopes}
    assert not (anchors["aa4"] == anchors["ruby"] == anchors["cpp3"])

    reachable_flags = [anchor["reachable_from_ref"] for anchor in anchors.values()]
    assert reachable_flags.count(True) == 1

    worktree_pinned_count = sum(
        1 for anchor in anchors.values() if anchor["anchoring_worktree"] is not None
    )
    assert worktree_pinned_count == 2


def test_the_anchoring_worktree_is_pinned_and_dated_not_derived(envelopes):
    """`for-each-ref` and `merge-base` are on `ALLOWED_GIT_VERBS`, `worktree` is not -- so the
    reason the worktree identity is pinned rather than derived is checkable from this test rather
    than only argued in a docstring."""
    manifest = load_manifest()
    for stream_id in ("ruby", "cpp3"):
        envelope = next(e for e in envelopes if e["stream_id"] == stream_id)
        anchor = envelope["anchor_status"]
        pinned_anchor = manifest["streams"][stream_id]["anchor"]
        assert anchor["anchoring_worktree"] == pinned_anchor["anchoring_worktree"]
        assert anchor["anchoring_worktree_measured_utc"] == pinned_anchor["measured_utc"]

    assert "for-each-ref" in ALLOWED_GIT_VERBS
    assert "merge-base" in ALLOWED_GIT_VERBS
    assert "worktree" not in ALLOWED_GIT_VERBS


def test_the_layer_created_no_ref_naming_any_pinned_stream_commit():
    """D7-02 forbids the layer creating a ref to make the objects durable absolutely: an agent may
    prepare the recommendation, it may not act on it. If a future run of this layer ever created a
    tag or branch to make the objects durable, this test goes red."""
    manifest = load_manifest()
    for stream_id in ("ruby", "cpp3"):
        commit = manifest["streams"][stream_id]["commit"]
        result = anchor_status(commit, repository_root=REPOSITORY_ROOT)
        assert result["containing_refs"] == [], (
            f"{stream_id}'s pinned commit {commit} is now contained by a ref: "
            f"{result['containing_refs']!r} -- either the anchor situation genuinely changed or "
            "this layer created one, which D7-02 forbids absolutely"
        )
