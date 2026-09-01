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
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from hayes_verify import stream_adapter_aa4 as aa4_module
from hayes_verify import stream_adapter_cpp3 as cpp3_module
from hayes_verify import stream_adapter_ruby as ruby_module
from hayes_verify.stream_git_object_provider import REPOSITORY_ROOT, resolve_object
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
