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
import re
from pathlib import Path
from typing import Final

import pytest
from jsonschema import Draft202012Validator

from hayes_verify import stream_adapter_aa4 as aa4_module
from hayes_verify import stream_adapter_cpp3 as cpp3_module
from hayes_verify import stream_adapter_ruby as ruby_module
from hayes_verify import stream_portfolio_reader as reader_module
from hayes_verify.stream_git_object_provider import (
    ALLOWED_GIT_VERBS,
    MALFORMED_OBJECT_NAME,
    REPOSITORY_ROOT,
    StreamObjectSnapshotProvider,
    anchor_status,
    read_blob_bytes_at,
    resolve_object,
)
from hayes_verify.stream_portfolio_reader import (
    PortfolioStreamProvenanceError,
    PortfolioStreamSetError,
    load_manifest,
    read_all_streams,
    read_stream,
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


@pytest.mark.parametrize("missing_key", ["commit", "artifacts"])
def test_a_manifest_entry_missing_a_required_key_raises_the_set_error(tmp_path, missing_key):
    """08-REVIEW.md WR-09. `load_manifest` validated only the `streams` key set, so `read_stream`'s
    `stream_entry["commit"]` produced a bare `KeyError('commit')` rather than the
    `PortfolioStreamSetError` this module's docstrings name as the failure mode for manifest drift.
    The scratch manifest lives only under `tmp_path`; no committed file is touched."""
    real_manifest = load_manifest()
    mutated = copy.deepcopy(real_manifest)
    del mutated["streams"]["aa4"][missing_key]

    scratch_schemas_dir = tmp_path / "schemas"
    scratch_schemas_dir.mkdir()
    (scratch_schemas_dir / "stream_manifest.json").write_text(
        json.dumps(mutated), encoding="utf-8"
    )

    with pytest.raises(PortfolioStreamSetError, match=missing_key):
        load_manifest(repository_root=tmp_path)


def test_a_manifest_entry_that_is_not_an_object_raises_the_set_error(tmp_path):
    """The shape check's other half: a stream entry that is not a mapping at all cannot be missing
    a key, so a `key not in entry` test alone would raise `TypeError` on it."""
    real_manifest = load_manifest()
    mutated = copy.deepcopy(real_manifest)
    mutated["streams"]["ruby"] = "not-an-object"

    scratch_schemas_dir = tmp_path / "schemas"
    scratch_schemas_dir.mkdir()
    (scratch_schemas_dir / "stream_manifest.json").write_text(
        json.dumps(mutated), encoding="utf-8"
    )

    with pytest.raises(PortfolioStreamSetError, match="not an object"):
        load_manifest(repository_root=tmp_path)


def test_the_real_manifest_passes_the_per_entry_shape_check():
    """The positive control for the two tests above: the shipped manifest is not rejected by the
    new arm, so those refusals come from the mutation rather than from a check that refuses
    everything."""
    manifest = load_manifest()
    for stream_id in reader_module.STREAM_IDS:
        entry = manifest["streams"][stream_id]
        assert isinstance(entry, dict)
        assert "commit" in entry
        assert "artifacts" in entry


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
    by pattern rather than by inspection.

    D11-03 leg 2: the three prefixes below are now derived via `::_derived_reason_prefix` from
    each stream's own `PRIMARY_REASON_PRECEDENCE`, not hand-typed literals -- so a mutated adapter
    code moves both sides of the assertion together instead of leaving a stale literal that
    silently keeps passing. See
    `::test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes` for the
    corresponding pin against the reader module's own dict-literal prefix table.

    Load-bearing: this function reads only the adapters and must keep doing so -- it is plan
    11-03's real historical fixture proving a resolution-only citation gate would have certified
    WARNING-1 satisfied even though the cited test never read the table it claimed to check. If a
    future author ever needs this function to read that reader table directly, plan 11-03's
    `::test_the_reference_walk_catches_the_warning_one_historical_citation` must be re-pointed in
    the same change, or it will silently stop testing what it claims to."""
    aa4_codes = set(aa4_module.PRIMARY_REASON_PRECEDENCE)
    ruby_codes = set(ruby_module.PRIMARY_REASON_PRECEDENCE)
    cpp3_codes = set(cpp3_module.PRIMARY_REASON_PRECEDENCE)

    assert aa4_codes.isdisjoint(ruby_codes)
    assert aa4_codes.isdisjoint(cpp3_codes)
    assert ruby_codes.isdisjoint(cpp3_codes)

    assert all(
        code.startswith(_derived_reason_prefix(aa4_module.PRIMARY_REASON_PRECEDENCE))
        for code in aa4_codes
    )
    assert all(
        code.startswith(_derived_reason_prefix(ruby_module.PRIMARY_REASON_PRECEDENCE))
        for code in ruby_codes
    )
    assert all(
        code.startswith(_derived_reason_prefix(cpp3_module.PRIMARY_REASON_PRECEDENCE))
        for code in cpp3_codes
    )


# ---- Phase 11 Plan 01 (CONTROL-01): the two-derivation reason-prefix oracle -------------------


def _common_prefix_of(codes: tuple[str, ...]) -> str:
    """Derivation (a) per D11-02: the longest common prefix over `codes`. A single-code tuple would
    make this return the whole code as its "prefix", which is not a derivation of anything -- so
    `len(codes) >= 2` is asserted first, and a shorter tuple raises `AssertionError` rather than
    returning silently."""
    assert len(codes) >= 2, (
        f"common-prefix derivation needs at least 2 codes to be meaningful, got {codes!r} -- a "
        "single-code tuple would make this return that whole code as its 'prefix'"
    )
    shortest = min(codes, key=len)
    for index, character in enumerate(shortest):
        if any(code[index] != character for code in codes):
            return shortest[:index]
    return shortest


_STRUCTURAL_PREFIX_PATTERN: Final[re.Pattern[str]] = re.compile(r"^(PORT_[A-Z0-9]+_)")


def _structural_prefix_of(codes: tuple[str, ...]) -> str:
    """Derivation (b) per D11-02: extract each code's structural `PORT_<TOKEN>_` prefix via
    `_STRUCTURAL_PREFIX_PATTERN` and assert every code in `codes` agrees on the same captured
    group. The character class `[A-Z0-9]` excludes `_`, so the greedy match necessarily stops at
    the first underscore after `PORT_` -- this is what lets the structural derivation survive a
    degenerate single-code tuple where `_common_prefix_of` cannot (it needs no second code to
    disagree with)."""
    matches: dict[str, re.Match[str]] = {}
    for code in codes:
        match = _STRUCTURAL_PREFIX_PATTERN.match(code)
        assert match, f"code {code!r} does not match the structural PORT_<TOKEN>_ prefix pattern"
        matches[code] = match

    groups = {match.group(1) for match in matches.values()}
    assert len(groups) == 1, (
        f"structural prefix extraction disagrees across codes: {sorted(groups)} (from {codes!r})"
    )
    return next(iter(groups))


def _derived_reason_prefix(codes: tuple[str, ...]) -> str:
    """D11-01/D11-02's independent oracle: derive the stream's reason-code prefix twice, by two
    unrelated methods -- `_common_prefix_of` and `_structural_prefix_of` -- and pin the two
    derivations `==` to each other before either is compared to anything else (D11-02: "pinned `==`
    to each other before either is compared to the table"). Raises `AssertionError` if they
    disagree. Mutation control:
    `::test_the_prefix_derivation_fires_on_a_mutated_adapter_reason_code`. Degeneracy control:
    `::test_the_structural_prefix_derivation_rejects_a_degenerate_single_code_stream`."""
    common = _common_prefix_of(codes)
    structural = _structural_prefix_of(codes)
    assert common == structural, (
        f"the two independent prefix derivations disagree: common-prefix={common!r}, "
        f"structural={structural!r} (from {codes!r}) -- an adapter's PORT_* code constants may "
        "have drifted"
    )
    return common


def test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes():
    """CONTROL-01 (D11-01, D11-02): `reader_module._REASON_PREFIX_BY_STREAM` is pinned by `==` to a
    prefix derived twice, independently, from each stream's own adapter's
    `PRIMARY_REASON_PRECEDENCE` -- not merely present, but equal -- rather than restating the same
    hand-typed literal WARNING-1 shipped. Also asserts the table's key set is exactly the three
    stream ids, so a table that lost an entry cannot pass by having its remaining entries agree.
    Non-vacuity legs, both required per D11-10's directional rule:
    `::test_the_prefix_derivation_fires_on_a_mutated_adapter_reason_code` (the equality pin itself
    is observed capable of firing) and
    `::test_the_structural_prefix_derivation_rejects_a_degenerate_single_code_stream` (D11-02's
    named degeneracy fragility, demonstrated rather than merely claimed)."""
    adapters_by_stream = {"aa4": aa4_module, "ruby": ruby_module, "cpp3": cpp3_module}

    assert set(reader_module._REASON_PREFIX_BY_STREAM) == {"aa4", "ruby", "cpp3"}, (
        "the reader's prefix table lost or gained a stream entry"
    )

    for stream_id, adapter in adapters_by_stream.items():
        derived = _derived_reason_prefix(adapter.PRIMARY_REASON_PRECEDENCE)
        table_value = reader_module._REASON_PREFIX_BY_STREAM[stream_id]
        assert table_value == derived, (
            f"stream {stream_id!r}: reader table prefix {table_value!r} != derived prefix "
            f"{derived!r}"
        )


def test_the_prefix_derivation_fires_on_a_mutated_adapter_reason_code():
    """D11-02's mutation control and ROADMAP criterion 1's literal "observed to fail when an
    adapter's prefix constant is mutated". This leg must be observed to fire in two directions,
    backing `::test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes`. The
    mutated input is built here, in the test body, as a synthetic tuple derived from the real
    `aa4_module.PRIMARY_REASON_PRECEDENCE` -- never by editing a real module (D11-13; T-1-11
    forbids mutating tracked files in this protected worktree).

    Leg 1: a single mutated code (first element re-prefixed PORT_AA4_ -> PORT_AA5_) makes the two
    internal derivations disagree -- the common prefix collapses to "PORT_AA" while the structural
    extraction finds two distinct groups ("PORT_AA5_" and "PORT_AA4_") -- so
    `_derived_reason_prefix` itself raises `AssertionError`.

    Leg 2: a uniformly re-prefixed synthetic tuple (every element PORT_AA4_ -> PORT_AA5_) makes the
    two internal derivations still agree with each other, so `_derived_reason_prefix` returns
    cleanly -- but the returned value is `!=` the reader's real table entry for "aa4", proving the
    *equality pin itself*, not merely the internal agreement assert, is observed capable of
    failing."""
    real_codes = aa4_module.PRIMARY_REASON_PRECEDENCE

    singly_mutated = (real_codes[0].replace("PORT_AA4_", "PORT_AA5_", 1),) + real_codes[1:]
    with pytest.raises(AssertionError):
        _derived_reason_prefix(singly_mutated)

    uniformly_mutated = tuple(code.replace("PORT_AA4_", "PORT_AA5_", 1) for code in real_codes)
    mutated_prefix = _derived_reason_prefix(uniformly_mutated)
    assert mutated_prefix != reader_module._REASON_PREFIX_BY_STREAM["aa4"], (
        "the uniformly-mutated derivation unexpectedly matched the real table entry -- the "
        "equality pin in the positive test would not have been observed to fire"
    )


def test_the_structural_prefix_derivation_rejects_a_degenerate_single_code_stream():
    """D11-02's stated one fragility, made explicit and demonstrated rather than merely claimed,
    backing `::test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes`. A stream
    that ever degenerated to a single reason code would make `_common_prefix_of` return that whole
    code as its "prefix" -- caught loudly here by its own `len(codes) >= 2` assertion -- while
    `_structural_prefix_of` needs no second code to disagree with and still returns the correct
    prefix. This is the property that makes the structural derivation the one that survives
    degeneracy."""
    single_code = ("PORT_AA4_PROVIDER_UNAVAILABLE",)

    with pytest.raises(AssertionError):
        _common_prefix_of(single_code)

    assert _structural_prefix_of(single_code) == "PORT_AA4_"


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
    """Updated 2026-09-07 per
    `.planning/phases/13.1-anchor-durability/13.1-D7-02-SUPERSESSION-RECORD.md`. This test's own
    prior docstring anticipated exactly this day: "If this ever fails because a ref now contains
    either commit, the correct response is to STOP and report -- either the anchor situation
    genuinely changed... or this layer created a ref, which D7-02 forbids absolutely." That STOP
    happened (`.planning/phases/13.1-anchor-durability/13.1-ANCHOR-DURABILITY-RECORD.md` § 4), and
    it was reported rather than silently repaired. The developer ruled, on 2026-09-07, that the
    anchor situation genuinely changed by their own explicit, dated authorisation -- two annotated
    tags created outside this reader layer, not by this layer creating a ref. D7-02's constraint on
    the *layer* -- it creates no refs -- is untouched and is enforced separately by
    `test_the_layer_created_no_ref_naming_any_pinned_stream_commit` below.

    This test now pins the new reality as tightly as it pinned the old one: both commits are
    reachable, each via its own specific authorised evidence tag (checked by exact ref name, not
    merely "some ref"), and neither is an ancestor of HEAD -- both remain off-branch evidence,
    durable only because of their own dedicated tag. A regression to `reachable_from_ref is False`
    would mean a tag was deleted or moved (T-14-01 in `13.1-01-PLAN.md`'s threat register), and this
    test would go red for that reason."""
    manifest = load_manifest()
    expected_tag_by_stream = {
        "ruby": "evidence/ruby-rb6g18-final-closure",
        "cpp3": "evidence/cpp3-roadmap-closeout",
    }
    for stream_id, expected_tag in expected_tag_by_stream.items():
        envelope = next(e for e in envelopes if e["stream_id"] == stream_id)
        anchor = envelope["anchor_status"]
        assert anchor["reachable_from_ref"] is True
        expected_ref = f"refs/tags/{expected_tag}"
        assert any(expected_ref in line for line in anchor["containing_refs"]), (
            f"{stream_id}'s commit is reachable but not via its own expected evidence tag "
            f"{expected_ref!r}; measured containing_refs={anchor['containing_refs']!r}"
        )
        assert anchor["is_ancestor_of_head"] is False
        assert anchor["anchoring_worktree"] is None
        assert (
            anchor["anchoring_worktree"]
            == manifest["streams"][stream_id]["anchor"]["anchoring_worktree"]
        )
        assert manifest["streams"][stream_id]["anchor"]["kind"] == "TAG"
        assert manifest["streams"][stream_id]["anchor"]["name"] == expected_tag


def test_the_anchor_asymmetry_is_reported_not_flattened(envelopes):
    """Flattening the three anchor statuses into a uniform shape is IDENT-02's collapse.

    Updated 2026-09-07 per
    `.planning/phases/13.1-anchor-durability/13.1-D7-02-SUPERSESSION-RECORD.md`. Before the
    developer's 2026-09-07 tag authorisation, the asymmetry measured here was
    `reachable_from_ref` (1 True of 3) and `anchoring_worktree` (2 pinned of 3). Both axes are now
    flat -- all three streams are `reachable_from_ref` True, and none carries a worktree pin any
    longer, because ruby and cpp3 were migrated from `WORKTREE_DETACHED_HEAD` to `TAG`. That
    flatness is asserted explicitly below as the new measured truth, not silently dropped, and the
    test is strengthened by pinning the axis that survives the migration: `is_ancestor_of_head`
    (still exactly one `True`, aa4's) and each stream's exact containing ref, which the mere counts
    above could never distinguish (they'd pass even if ruby and cpp3 wrongly shared aa4's tag)."""
    anchors = {envelope["stream_id"]: envelope["anchor_status"] for envelope in envelopes}
    assert not (anchors["aa4"] == anchors["ruby"] == anchors["cpp3"])

    reachable_flags = [anchor["reachable_from_ref"] for anchor in anchors.values()]
    assert reachable_flags.count(True) == 3, (
        "all three streams are TAG-anchored after the 2026-09-07 migration; a count below 3 "
        "would mean a tag was deleted or moved, or a manifest entry reverted to "
        "WORKTREE_DETACHED_HEAD"
    )

    worktree_pinned_count = sum(
        1 for anchor in anchors.values() if anchor["anchoring_worktree"] is not None
    )
    assert worktree_pinned_count == 0, (
        "no stream should carry a worktree pin after the 2026-09-07 TAG migration; a nonzero "
        "count would mean a stream reverted to WORKTREE_DETACHED_HEAD"
    )

    ancestor_flags = [anchor["is_ancestor_of_head"] for anchor in anchors.values()]
    assert ancestor_flags.count(True) == 1, (
        "aa4's tag anchors mainline history; ruby's and cpp3's evidence tags anchor off-branch "
        "commits that are not ancestors of HEAD -- this is the asymmetry that survives the TAG "
        "migration, and a different count would mean that changed"
    )
    assert anchors["aa4"]["is_ancestor_of_head"] is True
    assert anchors["ruby"]["is_ancestor_of_head"] is False
    assert anchors["cpp3"]["is_ancestor_of_head"] is False

    assert any("refs/tags/v1.0.1" in line for line in anchors["aa4"]["containing_refs"])
    assert any(
        "refs/tags/evidence/ruby-rb6g18-final-closure" in line
        for line in anchors["ruby"]["containing_refs"]
    )
    assert any(
        "refs/tags/evidence/cpp3-roadmap-closeout" in line
        for line in anchors["cpp3"]["containing_refs"]
    )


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


_AUTHORISED_EVIDENCE_TAGS: Final = (
    "refs/tags/evidence/ruby-rb6g18-final-closure",
    "refs/tags/evidence/cpp3-roadmap-closeout",
)


def test_the_layer_created_no_ref_naming_any_pinned_stream_commit():
    """D7-02 forbids the layer creating a ref to make the objects durable absolutely: an agent may
    prepare the recommendation, it may not act on it. If a future run of this layer ever created a
    tag or branch to make the objects durable, this test goes red.

    Updated 2026-09-07 per
    `.planning/phases/13.1-anchor-durability/13.1-D7-02-SUPERSESSION-RECORD.md` -- a strengthening
    of this invariant, not a weakening or a deletion of it. D7-02's constraint on the *layer*
    (`src/hayes_verify/...`) is untouched: nothing in `src/` changed, and this test still proves
    the constraint by construction -- it calls only the read-only `anchor_status` provider, never a
    mutating git verb, so it cannot itself create the ref it is checking for.

    What changed is that a HUMAN, not this layer, created two refs on 2026-09-07 under an explicit,
    dated authorisation (`13-09-SUMMARY.md`, exercised in
    `13.1-D7-02-SUPERSESSION-RECORD.md`). Pinning `containing_refs == []` is now pinning a
    falsehood, not a stronger invariant, so the replacement is the *stronger* invariant the
    developer selected: exactly these two authorised evidence tags name either pinned commit, and
    nothing else does. An unauthorised third ref naming either commit, or a rename/deletion of
    either authorised tag, must still turn this test red -- both are checked explicitly below,
    never merely implied by an unqualified equality against today's two-tag set."""
    manifest = load_manifest()
    expected_ref_by_stream = {
        "ruby": "refs/tags/evidence/ruby-rb6g18-final-closure",
        "cpp3": "refs/tags/evidence/cpp3-roadmap-closeout",
    }
    all_containing_refs: set[str] = set()
    for stream_id, expected_ref in expected_ref_by_stream.items():
        commit = manifest["streams"][stream_id]["commit"]
        result = anchor_status(commit, repository_root=REPOSITORY_ROOT)
        containing_ref_names = {
            line.split("\t", 1)[1] for line in result["containing_refs"] if "\t" in line
        }
        all_containing_refs |= containing_ref_names

        unauthorised = containing_ref_names - set(_AUTHORISED_EVIDENCE_TAGS)
        assert unauthorised == set(), (
            f"{stream_id}'s pinned commit {commit} is contained by an unauthorised ref: "
            f"{sorted(unauthorised)!r} -- this layer creates no refs (D7-02), so either the "
            "anchor situation changed again without a new dated authorisation, or this layer "
            "created one, which D7-02 forbids absolutely"
        )
        assert expected_ref in containing_ref_names, (
            f"{stream_id}'s own authorised evidence tag {expected_ref!r} is missing from "
            f"measured containing_refs={result['containing_refs']!r} -- the tag may have been "
            "deleted or moved, which this test must catch"
        )

    assert all_containing_refs == set(_AUTHORISED_EVIDENCE_TAGS), (
        f"the refs naming ruby's or cpp3's pinned commit are {sorted(all_containing_refs)!r}, "
        f"not exactly the two authorised evidence tags "
        f"{sorted(_AUTHORISED_EVIDENCE_TAGS)!r}"
    )


# ---- Task 1 (plan 07-09): D7-18's negative controls through the real provider -----------------
#
# Every test below constructs a REAL `StreamObjectSnapshotProvider` against `REPOSITORY_ROOT` --
# real git, real object store -- differing from the manifest only in the synthetic citation
# entries it is constructed with, and passes it to the REAL adapter. No patched-in test double,
# no stub seam, and no throwaway repository anywhere in this section (D7-18's explicit rejection
# of a patched-in provider): a provider swapped out for a test double would prove only the
# adapter's classification and leave the provider's own not-found and ambiguity handling
# untested. The record is synthetic; the repository is not.
#
# Three synthetic citation values, measured against this repository on 2026-09-01 and re-confirmed
# at planning time (07-09-PLAN.md <interfaces>):
#   - 40 hex `f`s: no such object -> NOT_FOUND -> PORT_*_CITATION_UNRESOLVED
#   - "0000": matches many objects (>1 at planning time; asserted as "greater than 1", never the
#     count, since it will drift as the object store grows) -> AMBIGUOUS
#     -> PORT_*_CITATION_AMBIGUOUS
#   - "--upload-pack=x": refused by `_require_object_name` before it ever reaches git's argv
#     -> MALFORMED -> PORT_*_CITATION_MALFORMED

_NONEXISTENT_OID = "f" * 40
_AMBIGUOUS_PREFIX = "0000"
_MALFORMED_CITATION = "--upload-pack=x"


def test_a_nonexistent_cited_oid_yields_a_governed_blocked_envelope():
    """The Ruby stream's blob citation, resolved through the real provider against a citation
    replaced with a deliberately non-existent 40-hex object name.

    Observed RED before being believed: this test was first written asserting
    `PORT_RB_CITATION_MALFORMED` (the wrong code -- the code a malformed string produces, not a
    well-formed-but-absent one). Run against the real provider and real adapter, that wrong
    expectation failed with the actual `primary_reason` measured as
    `PORT_RB_CITATION_UNRESOLVED` -- recorded in 07-09-SUMMARY.md -- and only then was this
    assertion corrected to the code actually produced.
    """
    mutated_citations = tuple(
        {**citation, "recorded_form": _NONEXISTENT_OID}
        if citation["object_type"] == "blob"
        else dict(citation)
        for citation in ruby_module.CITATIONS
    )
    provider = StreamObjectSnapshotProvider(
        stream_id="ruby",
        commit=ruby_module.PINNED_COMMIT,
        artifact_paths=ruby_module.ARTIFACT_PATHS,
        citations=mutated_citations,
        repository_root=REPOSITORY_ROOT,
    )
    envelope = ruby_module.build_ruby_stream_envelope(snapshot_seam=provider)

    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == "PORT_RB_CITATION_UNRESOLVED"
    blob_citation = next(c for c in envelope["citations"] if c["recorded_form"] == _NONEXISTENT_OID)
    assert blob_citation["resolution_state"] == "NOT_FOUND"


def test_an_ambiguous_cited_prefix_yields_its_own_distinct_code():
    """The C++ stream's `controlled_evaluator_host_certification` citation, resolved through the
    real provider against a citation replaced with the `"0000"` prefix -- an abbreviation short
    enough to match many objects in this repository's own object store today.

    Observed RED before being believed: this test was first written asserting
    `PORT_CPP3_CITATION_UNRESOLVED` (the code a genuinely absent object produces). Run against the
    real provider and real adapter, that wrong expectation failed with the actual `primary_reason`
    measured as `PORT_CPP3_CITATION_AMBIGUOUS` and `match_count` measured as 17 -- recorded in
    07-09-SUMMARY.md -- and only then was this assertion corrected to the code actually produced.
    """
    target_field = "required_evidence_commits.controlled_evaluator_host_certification"
    mutated_citations = tuple(
        {**citation, "recorded_form": _AMBIGUOUS_PREFIX}
        if citation["cited_by_field"] == target_field
        else dict(citation)
        for citation in cpp3_module.CITATIONS
    )
    provider = StreamObjectSnapshotProvider(
        stream_id="cpp3",
        commit=cpp3_module.PINNED_COMMIT,
        artifact_paths=cpp3_module.ARTIFACT_PATHS,
        citations=mutated_citations,
        repository_root=REPOSITORY_ROOT,
    )
    envelope = cpp3_module.build_cpp3_stream_envelope(snapshot_seam=provider)

    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == "PORT_CPP3_CITATION_AMBIGUOUS"
    assert envelope["primary_reason"] != "PORT_CPP3_CITATION_UNRESOLVED"
    ambiguous_citation = next(
        c for c in envelope["citations"] if c["cited_by_field"] == target_field
    )
    assert ambiguous_citation["match_count"] > 1


def test_a_malformed_cited_oid_yields_a_third_distinct_code():
    """The Ruby stream's commit citation, resolved through the real provider against a citation
    replaced with a leading-dash string shaped to be read as a git option rather than an object
    name.

    Observed RED before being believed: this test was first written asserting
    `PORT_RB_CITATION_UNRESOLVED` (the code an absent-but-well-formed object produces). Run
    against the real provider and real adapter, that wrong expectation failed with the actual
    `primary_reason` measured as `PORT_RB_CITATION_MALFORMED` -- recorded in 07-09-SUMMARY.md --
    and only then was this assertion corrected to the code actually produced.

    The envelope's own `citations` array carries no `provider_error` field --
    `schemas/stream_portfolio_envelope.schema.json`'s `citation` $def is `additionalProperties:
    false` with no such property, so that half of the plan's acceptance text is checked directly
    against the real provider's own `resolve_object` return instead, which is where
    `MALFORMED_OBJECT_NAME` actually appears. This divergence between plan text and the shipped
    schema is recorded in 07-09-SUMMARY.md rather than silently reconciled.
    """
    mutated_citations = tuple(
        {**citation, "recorded_form": _MALFORMED_CITATION}
        if citation["object_type"] == "commit"
        else dict(citation)
        for citation in ruby_module.CITATIONS
    )
    provider = StreamObjectSnapshotProvider(
        stream_id="ruby",
        commit=ruby_module.PINNED_COMMIT,
        artifact_paths=ruby_module.ARTIFACT_PATHS,
        citations=mutated_citations,
        repository_root=REPOSITORY_ROOT,
    )
    envelope = ruby_module.build_ruby_stream_envelope(snapshot_seam=provider)

    assert envelope["read_state"] == "BLOCKED"
    assert envelope["primary_reason"] == "PORT_RB_CITATION_MALFORMED"

    direct_resolution = resolve_object(_MALFORMED_CITATION, repository_root=REPOSITORY_ROOT)
    assert direct_resolution["resolution_state"] == "MALFORMED"
    assert direct_resolution["provider_error"] == MALFORMED_OBJECT_NAME


def _build_envelope_from_manifest_entry(stream_id: str, manifest: dict) -> dict:
    """Compose one envelope exactly as `stream_portfolio_reader.read_stream` does internally --
    same real `StreamObjectSnapshotProvider`, same real `build_*_stream_envelope`, same
    anchor-merge shape -- except the stream entry is supplied from an already-loaded manifest
    dict rather than re-read from `repository_root`.

    `read_stream`/`read_all_streams` share a single `repository_root` parameter for both manifest
    location and git confinement; passing a scratch directory as that one parameter would
    correctly make `repository_root_confirmed` (CR-02) refuse, since the scratch directory is not
    this repository's own toplevel. This helper keeps every git read against the real
    `REPOSITORY_ROOT` while letting the manifest data come from a scratch copy, so the test above
    it can prove ADAPT-02's "never a silent omission from the portfolio" using the same real
    provider and real adapter D7-18 requires, without needing a change to
    `stream_portfolio_reader.py` (outside this plan's `files_modified`).
    """
    stream_entry = manifest["streams"][stream_id]
    commit = stream_entry["commit"]
    artifact_paths = tuple(stream_entry["artifacts"])
    citations = tuple(stream_entry.get("citations") or ())
    anchor_pin = stream_entry.get("anchor") or {}

    provider = StreamObjectSnapshotProvider(
        stream_id=stream_id,
        commit=commit,
        artifact_paths=artifact_paths,
        citations=citations,
        repository_root=REPOSITORY_ROOT,
    )

    def _snapshot_seam() -> dict:
        snapshot = provider()
        anchor_snapshot = snapshot.get("anchor")
        anchor_out = dict(anchor_snapshot) if isinstance(anchor_snapshot, dict) else {}
        anchor_out["anchoring_worktree"] = anchor_pin.get("anchoring_worktree")
        anchor_out["anchoring_worktree_measured_utc"] = anchor_pin.get("measured_utc")
        return {**snapshot, "anchor": anchor_out}

    build_envelope = {
        "aa4": aa4_module.build_aa4_stream_envelope,
        "ruby": ruby_module.build_ruby_stream_envelope,
        "cpp3": cpp3_module.build_cpp3_stream_envelope,
    }[stream_id]
    return build_envelope(snapshot_seam=_snapshot_seam)


def test_the_blocked_stream_is_still_present_in_the_portfolio(tmp_path):
    """ADAPT-02's 'never a silent omission from the portfolio', proven at full-reader scope: the
    Ruby stream's blob citation carries a deliberately non-existent OID via a scratch manifest
    under `tmp_path`, while every git read still targets `REPOSITORY_ROOT` (see
    `_build_envelope_from_manifest_entry` for why the two roots must differ). The only file
    written under `tmp_path` is the scratch manifest JSON; no git repository is built there."""
    real_manifest = load_manifest()
    mutated = copy.deepcopy(real_manifest)
    for citation in mutated["streams"]["ruby"]["citations"]:
        if citation["object_type"] == "blob":
            citation["recorded_form"] = _NONEXISTENT_OID

    scratch_schemas_dir = tmp_path / "schemas"
    scratch_schemas_dir.mkdir()
    (scratch_schemas_dir / "stream_manifest.json").write_text(json.dumps(mutated), encoding="utf-8")

    reloaded_manifest = load_manifest(repository_root=tmp_path)

    envelopes = tuple(
        _build_envelope_from_manifest_entry(stream_id, reloaded_manifest)
        for stream_id in ("aa4", "ruby", "cpp3")
    )
    assert len(envelopes) == 3

    triples = [
        (envelope["stream_id"], envelope["read_state"], envelope["primary_reason"])
        for envelope in envelopes
    ]
    blocked = [t for t in triples if t[1] == "BLOCKED"]
    resolved = [t for t in triples if t[1] == "RESOLVED"]
    assert len(blocked) == 1
    assert len(resolved) == 2
    assert blocked[0][0] == "ruby"
    assert blocked[0][2] == "PORT_RB_CITATION_UNRESOLVED"
    assert {t[0] for t in resolved} == {"aa4", "cpp3"}
    assert all(t[2] is None for t in resolved)


def test_the_ambiguous_prefix_control_is_still_ambiguous_today():
    """Precondition guard, following the positive-control-or-skip discipline
    `tests/test_aa4_git_object_provider.py:230-236` establishes: a control that silently stops
    controlling is worse than one that announces it. If `"0000"` ever disambiguates to one object
    or none, this skips with an explicit message rather than passing, since
    `test_an_ambiguous_cited_prefix_yields_its_own_distinct_code` above would then be exercising a
    condition that can no longer occur."""
    result = resolve_object(_AMBIGUOUS_PREFIX, repository_root=REPOSITORY_ROOT)
    if result["match_count"] <= 1:
        pytest.skip(
            f"the {_AMBIGUOUS_PREFIX!r} ambiguity control is no longer reproducible against this "
            f"object store (match_count={result['match_count']!r}); the ambiguous-prefix gate is "
            "unprovable, not passing"
        )
    assert result["resolution_state"] == "AMBIGUOUS"
    assert result["match_count"] > 1


# ---- Plan 08-04 Task 2: D8-07's contaminating-variant offenders (IDENT-02's MERGED verb) --------
#
# Each variant below delegates to the REAL build_ruby_stream_envelope -- so the REAL
# StreamObjectSnapshotProvider reads this repository's real object store on the real pinned Ruby
# commit -- and then contaminates exactly one thing in the RETURNED envelope. D8-07 rejects both a
# monkeypatched provider (which would prove only the gate's classification, D7-18) and an in-place
# edit of a tracked adapter file (which would touch a worktree already carrying 7 modified / 248
# untracked Wave 2D paths, T-1-11). Delegating to the real builder and mutating only the returned
# envelope keeps the real provider and the real object store in the path while leaving every
# tracked source file untouched -- confirmed by this task's own `git status --porcelain` acceptance
# criterion on `stream_adapter_ruby.py`.


def _ruby_variant_declaring_an_aa4_artifact(*, snapshot_seam) -> dict:
    """IDENT-02's MERGED verb in its most literal form: one stream's value attributed to another
    stream's artifact. Rewrites the evidence identity entry's `declared_by` to an artifact path
    that is valid for AA4 and foreign to Ruby."""
    envelope = copy.deepcopy(ruby_module.build_ruby_stream_envelope(snapshot_seam=snapshot_seam))
    for entry in envelope["identity"]:
        if entry["label"] == "evidence":
            entry["declared_by"] = aa4_module.ARTIFACT_PATHS[0]
    return envelope


def _ruby_variant_emitting_an_aa4_reason_code(*, snapshot_seam) -> dict:
    """MERGED via a reason code from another stream's D7-07 namespace. The code is imported from
    the AA4 adapter module rather than written as a string literal, so this offender cannot drift
    from the real vocabulary it is impersonating."""
    envelope = copy.deepcopy(ruby_module.build_ruby_stream_envelope(snapshot_seam=snapshot_seam))
    foreign_reason = {
        "code": aa4_module.PORT_AA4_PROVIDER_UNAVAILABLE,
        "message": "synthetic contamination for D8-07's offender construction, never a real cause",
        "detail": {},
    }
    envelope["reasons"] = [*envelope["reasons"], foreign_reason]
    envelope["primary_reason"] = aa4_module.PORT_AA4_PROVIDER_UNAVAILABLE
    return envelope


def _ruby_variant_claiming_another_stream_id(*, snapshot_seam) -> dict:
    """MERGED at the coarsest level: an envelope claiming another stream's `stream_id`, so its own
    identity entries and reason codes become foreign relative to the id it now claims."""
    envelope = copy.deepcopy(ruby_module.build_ruby_stream_envelope(snapshot_seam=snapshot_seam))
    envelope["stream_id"] = "aa4"
    return envelope


def test_the_artifact_declaring_variant_raises_a_provenance_error(monkeypatch):
    monkeypatch.setitem(reader_module._ADAPTERS, "ruby", _ruby_variant_declaring_an_aa4_artifact)
    with pytest.raises(PortfolioStreamProvenanceError, match="ruby") as exc_info:
        read_all_streams()
    assert aa4_module.ARTIFACT_PATHS[0] in str(exc_info.value)


def test_the_reason_code_emitting_variant_raises_a_provenance_error(monkeypatch):
    monkeypatch.setitem(reader_module._ADAPTERS, "ruby", _ruby_variant_emitting_an_aa4_reason_code)
    with pytest.raises(PortfolioStreamProvenanceError, match="ruby") as exc_info:
        read_all_streams()
    assert aa4_module.PORT_AA4_PROVIDER_UNAVAILABLE in str(exc_info.value)


def test_the_stream_id_claiming_variant_raises_a_provenance_error(monkeypatch):
    monkeypatch.setitem(reader_module._ADAPTERS, "ruby", _ruby_variant_claiming_another_stream_id)
    with pytest.raises(PortfolioStreamProvenanceError, match="ruby") as exc_info:
        read_all_streams()
    assert ruby_module.ARTIFACT_PATHS[0] in str(exc_info.value)


def _ruby_variant_with_a_declared_by_and_no_field_path(*, snapshot_seam) -> dict:
    """08-REVIEW.md WR-06's offender: the half-null shape that passed both the reader and the
    schema. The reader's co-nullity leg tested only the `declared_by is None` direction, so an
    entry naming an artifact but no field within it was admissible at every layer."""
    envelope = copy.deepcopy(ruby_module.build_ruby_stream_envelope(snapshot_seam=snapshot_seam))
    for entry in envelope["identity"]:
        if entry["label"] == "evidence":
            entry["field_path"] = None
    return envelope


def _ruby_variant_smuggling_a_declaration_into_a_not_declared_entry(*, snapshot_seam) -> dict:
    """T-8-07's own named shape, which the reader never checked: an entry claiming
    `presence: NOT_DECLARED` while carrying a valid own-stream `declared_by`. It is own-stream, so
    the declared_by-membership leg cannot catch it, and it was stopped only by the schema -- which
    the reader does not run."""
    envelope = copy.deepcopy(ruby_module.build_ruby_stream_envelope(snapshot_seam=snapshot_seam))
    for entry in envelope["identity"]:
        if entry["presence"] == "NOT_DECLARED":
            entry["declared_by"] = ruby_module.ARTIFACT_PATHS[0]
            entry["field_path"] = "published_closure.blob_oid"
            break
    return envelope


def test_a_half_null_identity_binding_raises_a_provenance_error(monkeypatch):
    monkeypatch.setitem(
        reader_module._ADAPTERS, "ruby", _ruby_variant_with_a_declared_by_and_no_field_path
    )
    with pytest.raises(PortfolioStreamProvenanceError, match="co-nullity") as exc_info:
        read_all_streams()
    assert "evidence" in str(exc_info.value)


def test_a_not_declared_entry_smuggling_a_declaration_raises_a_provenance_error(monkeypatch):
    monkeypatch.setitem(
        reader_module._ADAPTERS,
        "ruby",
        _ruby_variant_smuggling_a_declaration_into_a_not_declared_entry,
    )
    with pytest.raises(PortfolioStreamProvenanceError, match="T-8-07") as exc_info:
        read_all_streams()
    assert ruby_module.ARTIFACT_PATHS[0] in str(exc_info.value)


def test_the_uncontaminated_reader_raises_no_provenance_error():
    """Positive control (T-8-26): the three negative tests above are demonstrably not passing
    because the check fires on everything -- an unmodified, real `read_all_streams()` call raises
    nothing and returns all three envelopes."""
    envelopes = read_all_streams()
    assert len(envelopes) == 3


def test_a_single_stream_read_is_also_provenance_checked(monkeypatch):
    """D8-09/T-8-27: `read_stream` is not a bypass of the binding `read_all_streams` enforces."""
    monkeypatch.setitem(reader_module._ADAPTERS, "ruby", _ruby_variant_declaring_an_aa4_artifact)
    with pytest.raises(PortfolioStreamProvenanceError, match="ruby"):
        read_stream("ruby")


# ---- Plan 08-04 Task 3: the COLLAPSED control (IDENT-02's third verb) --------------------------


def _collapse_offenders(envelope_by_stream: dict[str, dict]) -> list[str]:
    """Return a list of human-readable offender strings, empty when nothing is collapsed, covering
    three distinct ways two streams' `stream_recorded_state` / `identity` surfaces could be made to
    look like one shared vocabulary rather than three independent ones (IDENT-02's COLLAPSED verb):

    1. **Shared string vocabulary** -- any `stream_recorded_state` entry `value` that is an
       instance of `str` and appears in two or more streams' own value sets. Non-string values are
       deliberately excluded from this comparison: AA4's `consumed` and CPP3's
       `new_authority_granted` are both measured `False`, and AA4's `executions` and CPP3's
       `failure_count` are both measured `0` -- two independent measurements that happen to coincide
       are not a shared vocabulary, and asserting disjointness over them would manufacture a false
       collision this function must not report.
    2. **Flattened cardinality** -- any two streams whose `stream_recorded_state` lengths are equal.
       The measured triple is AA4 5, Ruby 3, CPP3 7; each adapter's own `RECORDED_STATE_SOURCES`
       comment already records that the inequality is deliberate.
    3. **Flattened identity profile** -- any two streams whose ordered tuples of
       `(label, presence)` from `identity` are equal.
    """
    offenders: list[str] = []
    stream_ids = sorted(envelope_by_stream)

    string_values_by_stream = {
        stream_id: {
            entry["value"]
            for entry in envelope_by_stream[stream_id]["stream_recorded_state"]
            if isinstance(entry["value"], str)
        }
        for stream_id in stream_ids
    }
    lengths_by_stream = {
        stream_id: len(envelope_by_stream[stream_id]["stream_recorded_state"])
        for stream_id in stream_ids
    }
    profiles_by_stream = {
        stream_id: tuple(
            (entry["label"], entry["presence"])
            for entry in envelope_by_stream[stream_id]["identity"]
        )
        for stream_id in stream_ids
    }

    for i, stream_a in enumerate(stream_ids):
        for stream_b in stream_ids[i + 1 :]:
            shared_strings = string_values_by_stream[stream_a] & string_values_by_stream[stream_b]
            if shared_strings:
                offenders.append(
                    f"shared string vocabulary between {stream_a!r} and {stream_b!r}: "
                    f"{sorted(shared_strings)}"
                )
            if lengths_by_stream[stream_a] == lengths_by_stream[stream_b]:
                offenders.append(
                    f"flattened cardinality between {stream_a!r} and {stream_b!r}: both "
                    f"{lengths_by_stream[stream_a]}"
                )
            if profiles_by_stream[stream_a] == profiles_by_stream[stream_b]:
                offenders.append(
                    f"flattened identity profile between {stream_a!r} and {stream_b!r}: "
                    f"{profiles_by_stream[stream_a]}"
                )

    return offenders


def test_the_three_streams_do_not_collapse_onto_one_vocabulary(envelopes):
    envelope_by_stream = {envelope["stream_id"]: envelope for envelope in envelopes}
    assert _collapse_offenders(envelope_by_stream) == []

    recorded_state_lengths = tuple(
        len(envelope_by_stream[stream_id]["stream_recorded_state"])
        for stream_id in reader_module.STREAM_IDS
    )
    assert recorded_state_lengths == (5, 3, 7)

    aa4_strings = {
        entry["value"]
        for entry in envelope_by_stream["aa4"]["stream_recorded_state"]
        if isinstance(entry["value"], str)
    }
    ruby_strings = {
        entry["value"]
        for entry in envelope_by_stream["ruby"]["stream_recorded_state"]
        if isinstance(entry["value"], str)
    }
    cpp3_strings = {
        entry["value"]
        for entry in envelope_by_stream["cpp3"]["stream_recorded_state"]
        if isinstance(entry["value"], str)
    }
    assert aa4_strings.isdisjoint(ruby_strings)
    assert aa4_strings.isdisjoint(cpp3_strings)
    assert ruby_strings.isdisjoint(cpp3_strings)


def test_the_collapse_detector_fires_on_a_synthetic_collapsed_trio():
    """Mandatory non-vacuity control: a detector that fires on nothing real is worthless unless it
    is also shown to fire on something synthetic and deliberately broken. Three synthetic envelope
    dicts, built here in the test body and never by mutating a real envelope, share exactly one
    surface each: `synth_a`/`synth_b` share a recorded-state string value, `synth_a`/`synth_c`
    share a recorded-state length, and `synth_b`/`synth_c` share an identity presence profile --
    three distinct pairs, so a detector that only ever notices one shape still fails this test."""
    synthetic_envelope_by_stream = {
        "synth_a": {
            "stream_recorded_state": [
                {"declared_by": "x", "field_path": "f1", "value": "SHARED_STRING"},
            ],
            "identity": [
                {
                    "label": "target",
                    "declared_by": None,
                    "field_path": None,
                    "presence": "NOT_DECLARED",
                    "value": None,
                },
            ],
        },
        "synth_b": {
            "stream_recorded_state": [
                {"declared_by": "y", "field_path": "f2", "value": "SHARED_STRING"},
                {"declared_by": "y2", "field_path": "f3", "value": "OTHER"},
            ],
            "identity": [
                {
                    "label": "evidence",
                    "declared_by": "p",
                    "field_path": "q",
                    "presence": "DECLARED",
                    "value": "irrelevant",
                },
            ],
        },
        "synth_c": {
            "stream_recorded_state": [
                {"declared_by": "z", "field_path": "f4", "value": "UNIQUE"},
            ],
            "identity": [
                {
                    "label": "evidence",
                    "declared_by": "p",
                    "field_path": "q",
                    "presence": "DECLARED",
                    "value": "irrelevant",
                },
            ],
        },
    }

    offenders = _collapse_offenders(synthetic_envelope_by_stream)

    assert any("shared string vocabulary" in offender for offender in offenders)
    assert any("flattened cardinality" in offender for offender in offenders)
    assert any("flattened identity profile" in offender for offender in offenders)
