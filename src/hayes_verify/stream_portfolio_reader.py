"""The Phase 7 composition root: manifest, three providers, three adapters, three envelopes.

This module is deliberately **NOT pure** -- it imports the phase's one deliberately impure
provider module and reads `schemas/stream_manifest.json` from disk.
`tests/test_stream_adapters_purity.py::test_the_purity_gate_rejects_the_reader` is what keeps that
impurity deliberate rather than accidental: it asserts `assert_pure` (imported verbatim from
`tests/test_aa4_launcher_purity.py`, the same function that holds all three stream adapters to
`{__future__, typing}`) RAISES for this module. Importing the three adapter modules' own
`ARTIFACT_PATHS` and `PRIMARY_REASON_PRECEDENCE` constants below (D8-09) is importing pure
siblings, not gaining new capability, and does not change that classification.

It is nevertheless not on the sanctioned network-capable-importer list: it reaches git only through
the injected provider seam, never directly. `tests/test_stream_phase_governance.py::
test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module` is the
enforcing check for that claim, and its pinned two-entry mapping does not include this module.

`STREAM_IDS` is a fixed three-element tuple declared here as a module constant, and `_ADAPTERS` maps
each of its three entries to its own `build_*_stream_envelope` function. D7-19 requires the
three-stream cardinality to be a property of THIS module, not of a test: a set derived from
whatever keys the manifest happens to carry would let a dropped stream become a silent absence
rather than a raised failure, which is exactly the outcome D7-19 exists to prevent. `load_manifest`
raises `PortfolioStreamSetError` the instant the manifest's own `streams` keys are not exactly
`set(STREAM_IDS)`, naming the symmetric difference; `read_all_streams` raises the same error if the
three envelopes it built do not carry three distinct adapter module names.

Every stream is addressed by exactly one mechanism: a pinned commit name plus artifact path,
resolved against one provider (D7-04). AA4 is read this same way, never by path at HEAD, even
though its four artifacts currently also exist at HEAD -- that is what keeps its envelope
reproducible as this milestone's branch advances through Phases 7-9, and what makes Phase 8's byte
comparison mean the same thing for all three streams.

The provider's own `anchor_status` seam derives only the two fields git can answer directly
(`reachable_from_ref`, `is_ancestor_of_head`, `containing_refs`); it does not, and by design cannot,
answer which worktree anchors a stream or when that was measured -- admitting the `worktree` verb
family to resolve that would bound the verb name without bounding the capability (the provider's own
docstring records this). This module closes that gap by reading the manifest's own pinned
`anchor.anchoring_worktree` and `anchor.measured_utc` for each stream and merging them into the
snapshot's `anchor` dict before the matching adapter ever sees it, so every adapter receives both
halves of anchor status through the one snapshot seam it already accepts, never by reading a file
itself.

**D8-09's provenance binding (Phase 8 Plan 04).** `PortfolioStreamProvenanceError` is raised at both
`read_stream` and `read_all_streams` when an envelope's `identity` entries or reason codes belong to
a stream other than the one that built it. Three legs are named by D8-06; this module enforces two
of them at reader runtime -- `declared_by` membership in the owning adapter's own `ARTIFACT_PATHS`,
and reason-code namespace membership in that stream's own `PORT_*_` prefix. The third leg, an
independent re-read of every declared value from that stream's own pinned commit, stays in the gate
layer (plan 08-03's per-adapter tests): performing it here would read every identity-bearing blob a
second time on every run, and its whole value is independence from the code being checked, which a
re-read performed inside this same module would not have (D8-09's own `<planner_ruling>`).
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Final, Protocol

from hayes_verify import stream_adapter_aa4, stream_adapter_cpp3, stream_adapter_ruby
from hayes_verify.stream_adapter_aa4 import build_aa4_stream_envelope
from hayes_verify.stream_adapter_cpp3 import build_cpp3_stream_envelope
from hayes_verify.stream_adapter_ruby import build_ruby_stream_envelope
from hayes_verify.stream_git_object_provider import StreamObjectSnapshotProvider

REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
STREAM_IDS: Final[tuple[str, str, str]] = ("aa4", "ruby", "cpp3")
MANIFEST_PATH: Final[Path] = REPOSITORY_ROOT / "schemas" / "stream_manifest.json"


class PortfolioStreamSetError(RuntimeError):
    """Raised, never swallowed, when the manifest or the adapter registry cannot produce exactly
    three envelopes.

    This is the same deliberate exception to D-05 that `UnsupportedGitVerbError` is: a structural
    programming error at a capability boundary, not a governance condition. An unresolvable
    *stream* is a governance condition and must appear as a BLOCKED envelope from its own adapter;
    a *missing stream* is neither, and D7-19 requires it to fail here regardless of cause.
    """


class PortfolioStreamProvenanceError(RuntimeError):
    """Raised, never swallowed, when an envelope carries an identity entry or a reason code
    belonging to a stream other than its own.

    This is the same deliberate exception to D-05 that `PortfolioStreamSetError` is (see that
    class's own docstring above, which this one does not restate): a structural programming error
    at a capability boundary, not a governance condition. Cross-stream contamination cannot arise
    from the data a stream's own record declares -- it can only arise from code that mislabels or
    misroutes a value -- so a `BLOCKED` reason code would mis-classify a code defect as a governed
    stop (D8-09). No adapter-level `PORT_*_IDENTITY_PROVENANCE_VIOLATION` code exists anywhere in
    this layer, and none should be added: every new `PORT_*` code needs its own dedicated driving
    test under the coverage analyser, and a contamination event is not a governed stop for the
    adapter that suffers it to classify -- it is this reader's own structural invariant to enforce.
    """


class _EnvelopeBuilder(Protocol):
    """The one contract every value in `_ADAPTERS` satisfies: a keyword-only builder taking the
    zero-argument snapshot seam and returning one envelope dict. The three adapters' own
    `StreamSnapshotSeam` protocols cannot be reused here -- each is declared inside its own pure
    module and they are three distinct types -- so the seam is spelled as its structural equivalent.

    Added by 08-REVIEW.md WR-10: `_ADAPTERS` was annotated `dict[str, object]`, and `object` is not
    callable, so `build_envelope(snapshot_seam=_snapshot_seam)` in `read_stream` is rejected by any
    static checker. The annotation also discarded the only contract that matters about these
    values. `tests/test_stream_portfolio_reader.py` monkeypatches entries of this mapping to inject
    D8-07's contaminating variants, and every one of those variants already has this signature.
    """

    def __call__(self, *, snapshot_seam: Callable[[], dict]) -> dict: ...


# stream_id -> the one build_*_stream_envelope function that owns it. A literal three-entry
# mapping, declared here rather than derived from the manifest, so a dropped stream_id can never
# silently shrink the set this module is willing to build (D7-19).
_ADAPTERS: Final[dict[str, _EnvelopeBuilder]] = {
    "aa4": build_aa4_stream_envelope,
    "ruby": build_ruby_stream_envelope,
    "cpp3": build_cpp3_stream_envelope,
}

# D7-07's reason-code namespace prefixes, one per stream, hand-declared here rather than derived
# at import time so this module keeps its existing import shape. Each entry is pinned `==` by
# tests/test_stream_portfolio_reader.py::
# test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes to a prefix derived
# twice and independently from that stream's own adapter's PRIMARY_REASON_PRECEDENCE -- a
# longest-common-prefix derivation and a structural
# `^(PORT_[A-Z0-9]+_)` extraction, themselves pinned `==` to each other before either is compared
# to this table. The pin's own capacity to fail is demonstrated, not merely claimed, by
# ::test_the_prefix_derivation_fires_on_a_mutated_adapter_reason_code. This table gates
# `_verify_envelope_provenance` below at runtime, so a drift here is a live control failure, not
# documentation hygiene.
# enforced-by: tests/test_stream_portfolio_reader.py::test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes
_REASON_PREFIX_BY_STREAM: Final[dict[str, str]] = {
    "aa4": "PORT_AA4_",
    "ruby": "PORT_RB_",
    "cpp3": "PORT_CPP3_",
}

# stream_id -> that stream's own adapter's ARTIFACT_PATHS, read directly from each pure adapter
# module rather than re-declared as a fourth literal copy here. An identity entry's declared_by
# must be a member of its own stream's set, never another stream's.
_ARTIFACT_PATHS_BY_STREAM: Final[dict[str, tuple[str, ...]]] = {
    "aa4": stream_adapter_aa4.ARTIFACT_PATHS,
    "ruby": stream_adapter_ruby.ARTIFACT_PATHS,
    "cpp3": stream_adapter_cpp3.ARTIFACT_PATHS,
}


def _verify_envelope_provenance(envelope: dict) -> None:
    """Enforce D8-06's first and third legs at reader runtime: every identity entry's `declared_by`
    belongs to its own stream's `ARTIFACT_PATHS`, and every reason code (plus a non-`None`
    `primary_reason`) belongs to its own stream's D7-07 namespace. The second leg -- an independent
    re-read of every declared value from that stream's own pinned commit -- stays in the gate layer
    (plan 08-03), per this module's own docstring.

    Raises `PortfolioStreamProvenanceError`, never returns a verdict: a contamination event is a
    structural programming error at a capability boundary (D8-09), not a governance condition.
    """
    stream_id = envelope.get("stream_id")
    if stream_id not in STREAM_IDS:
        raise PortfolioStreamProvenanceError(
            f"envelope carries stream_id {stream_id!r}, not one of the declared STREAM_IDS "
            f"{STREAM_IDS}"
        )

    own_artifact_paths = _ARTIFACT_PATHS_BY_STREAM[stream_id]
    for entry in envelope.get("identity") or []:
        declared_by = entry.get("declared_by")
        field_path = entry.get("field_path")

        # 08-REVIEW.md WR-06 made this leg symmetric. It previously tested only `declared_by is
        # None and field_path is not None`, so the mirror shape -- a `declared_by` with a null
        # `field_path` -- passed both this reader and the schema. The iff is what the per-adapter
        # tests already assert over each module's IDENTITY_SOURCES constants; this is the same
        # property asserted over a *produced* envelope, which is where a code defect would show up.
        if (declared_by is None) != (field_path is None):
            raise PortfolioStreamProvenanceError(
                f"{stream_id!r}: identity entry {entry.get('label')!r} carries a half-null "
                f"binding (declared_by={declared_by!r}, field_path={field_path!r}) -- provenance "
                "check failed on the declared_by/field_path co-nullity leg"
            )

        # T-8-07's own words: a NOT_DECLARED entry "must not smuggle evidence of an attempted
        # declaration". The schema's identity_entry allOf says so structurally, but this reader
        # never runs the schema, so until WR-06 the only layer that enforced it was one this code
        # path does not reach. `presence` was not compared against the two path fields at all.
        if entry.get("presence") == "NOT_DECLARED" and declared_by is not None:
            raise PortfolioStreamProvenanceError(
                f"{stream_id!r}: NOT_DECLARED identity entry {entry.get('label')!r} carries "
                f"declared_by={declared_by!r} -- it must not smuggle evidence of an attempted "
                "declaration (T-8-07)"
            )

        if declared_by is None:
            continue
        if declared_by not in own_artifact_paths:
            raise PortfolioStreamProvenanceError(
                f"{stream_id!r}: identity entry {entry.get('label')!r} declares declared_by="
                f"{declared_by!r}, which is not a member of {stream_id!r}'s own ARTIFACT_PATHS "
                f"{own_artifact_paths} -- provenance check failed on the declared_by-membership leg"
            )

    own_prefix = _REASON_PREFIX_BY_STREAM[stream_id]
    for reason in envelope.get("reasons") or []:
        code = reason.get("code")
        if not isinstance(code, str) or not code.startswith(own_prefix):
            raise PortfolioStreamProvenanceError(
                f"{stream_id!r}: reasons carries code {code!r}, which does not start with "
                f"{stream_id!r}'s own reason-code prefix {own_prefix!r} -- provenance check failed "
                "on the reason-code-namespace leg"
            )

    primary_reason = envelope.get("primary_reason")
    if primary_reason is not None and not (
        isinstance(primary_reason, str) and primary_reason.startswith(own_prefix)
    ):
        raise PortfolioStreamProvenanceError(
            f"{stream_id!r}: primary_reason is {primary_reason!r}, which does not start with "
            f"{stream_id!r}'s own reason-code prefix {own_prefix!r} -- provenance check failed on "
            "the reason-code-namespace leg"
        )


def load_manifest(*, repository_root: Path = REPOSITORY_ROOT) -> dict:
    """Read and parse the stream manifest under `repository_root`.

    Raises `PortfolioStreamSetError` when the parsed manifest's `streams` object's keys are not
    exactly `set(STREAM_IDS)` -- a drift in either direction (a stream lost, or an unexpected one
    gained) fails here rather than quietly producing the wrong number of envelopes downstream --
    and when any stream entry is not an object or is missing `commit` or `artifacts`.

    The per-entry shape check was added by 08-REVIEW.md WR-09. Only the key set was validated
    before, so `read_stream`'s `stream_entry["commit"]` and `tuple(stream_entry["artifacts"])`
    raised a bare `KeyError('commit')` for a manifest whose `aa4` entry had lost its commit --
    not the `PortfolioStreamSetError` this module's docstrings describe as the failure mode for
    manifest drift. `citations` and `anchor` were already read defensively with `.get`, so the
    inconsistency also read as an oversight rather than a decision. Validating here keeps the error
    type correct and keeps the check at the layer that owns the manifest's shape.
    """
    manifest_path = repository_root / "schemas" / "stream_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))

    streams = manifest.get("streams")
    if not isinstance(streams, dict):
        raise PortfolioStreamSetError(f"manifest at {manifest_path} carries no 'streams' object")

    manifest_stream_ids = set(streams)
    expected_stream_ids = set(STREAM_IDS)
    if manifest_stream_ids != expected_stream_ids:
        symmetric_difference = sorted(manifest_stream_ids ^ expected_stream_ids)
        raise PortfolioStreamSetError(
            f"manifest stream set {sorted(manifest_stream_ids)} does not match STREAM_IDS "
            f"{STREAM_IDS}: symmetric difference {symmetric_difference}"
        )

    for stream_id in STREAM_IDS:
        entry = streams[stream_id]
        if not isinstance(entry, dict):
            raise PortfolioStreamSetError(
                f"manifest stream {stream_id!r} is {type(entry).__name__}, not an object"
            )
        missing = [key for key in ("commit", "artifacts") if key not in entry]
        if missing:
            raise PortfolioStreamSetError(
                f"manifest stream {stream_id!r} is missing required key(s) {missing}"
            )

    return manifest


def read_stream(stream_id: str, *, repository_root: Path = REPOSITORY_ROOT) -> dict:
    """Build and return one portfolio envelope for `stream_id`.

    Constructs one `StreamObjectSnapshotProvider` bound at construction time to this stream's
    pinned commit, artifact paths, and pinned citations, then calls the matching adapter with a
    snapshot seam that wraps the provider's own call and merges in the manifest's pinned
    `anchor.anchoring_worktree` / `anchor.measured_utc` for this stream -- the one halves of anchor
    status the provider itself cannot derive (see module docstring).
    """
    if stream_id not in _ADAPTERS:
        raise PortfolioStreamSetError(
            f"{stream_id!r} is not one of the declared STREAM_IDS {STREAM_IDS}"
        )

    manifest = load_manifest(repository_root=repository_root)
    stream_entry = manifest["streams"][stream_id]

    commit = stream_entry["commit"]
    artifact_paths = tuple(stream_entry["artifacts"])
    citations = tuple(stream_entry.get("citations") or ())

    anchor_pin = stream_entry.get("anchor") or {}
    pinned_anchoring_worktree = anchor_pin.get("anchoring_worktree")
    pinned_measured_utc = anchor_pin.get("measured_utc")

    provider = StreamObjectSnapshotProvider(
        stream_id=stream_id,
        commit=commit,
        artifact_paths=artifact_paths,
        citations=citations,
        repository_root=repository_root,
    )

    def _snapshot_seam() -> dict:
        snapshot = provider()
        anchor_snapshot = snapshot.get("anchor")
        anchor_out = dict(anchor_snapshot) if isinstance(anchor_snapshot, dict) else {}
        anchor_out["anchoring_worktree"] = pinned_anchoring_worktree
        anchor_out["anchoring_worktree_measured_utc"] = pinned_measured_utc
        return {**snapshot, "anchor": anchor_out}

    build_envelope = _ADAPTERS[stream_id]
    envelope = build_envelope(snapshot_seam=_snapshot_seam)
    # D8-09: enforce the provenance binding at the single-stream entry point too, so a caller that
    # reads one stream at a time cannot bypass the check `read_all_streams` also performs below.
    _verify_envelope_provenance(envelope)
    return envelope


def read_all_streams(*, repository_root: Path = REPOSITORY_ROOT) -> tuple[dict, ...]:
    """Return exactly three envelopes, in `STREAM_IDS` order, one per named stream.

    Raises `PortfolioStreamSetError` if those entries' `module` values are not three distinct
    adapter module names, and `PortfolioStreamProvenanceError` if any envelope carries an identity
    entry or a reason code belonging to another stream. A stream that cannot be read still returns a
    BLOCKED envelope from its own adapter and still counts toward the distinctness check -- that
    check is about a stream vanishing or being served by the wrong adapter, never about a stream
    failing to resolve (D7-19).

    D7-19's cardinality itself is structural here rather than checked: `envelopes` is built by a
    generator over `STREAM_IDS`, so its length is `len(STREAM_IDS)` on every path that can reach
    the end of this function, and the shrinking-set case D7-19 is actually about is refused
    upstream -- `load_manifest` raises the instant the manifest's own `streams` keys are not
    exactly `set(STREAM_IDS)`, and `read_stream` raises for an id outside `_ADAPTERS`. A
    `len(envelopes) != len(STREAM_IDS)` check used to stand here and was removed by 08-REVIEW.md
    WR-02: it could not fire on any input, while this docstring led with it as though it were the
    function's primary protection. Per CLAUDE.md's threat-model rule, a check that cannot fire,
    documented as a control, reads exactly like a control until someone goes looking for it.
    """
    envelopes = tuple(
        read_stream(stream_id, repository_root=repository_root) for stream_id in STREAM_IDS
    )

    modules = {envelope.get("module") for envelope in envelopes}
    if len(modules) != len(STREAM_IDS):
        raise PortfolioStreamSetError(
            f"expected {len(STREAM_IDS)} distinct adapter module names, got {sorted(modules)}"
        )

    # D8-09: `read_stream` already ran this same check per envelope on the way in (line 255), so
    # this re-run adds no coverage for the envelopes built directly above -- it is defence in depth
    # against a future refactor that stops routing every envelope through `read_stream`, and that
    # is the whole of its value. It is deliberately NOT protection against "some other caller"
    # supplying already-verified envelopes: `envelopes` is constructed locally two statements above
    # and has no other provenance. That older comment was corrected by 08-REVIEW.md WR-02, which
    # found it describing a threat this function's own structure makes impossible.
    for envelope in envelopes:
        _verify_envelope_provenance(envelope)

    return envelopes
