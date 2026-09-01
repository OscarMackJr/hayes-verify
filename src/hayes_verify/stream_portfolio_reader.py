"""The Phase 7 composition root: manifest, three providers, three adapters, three envelopes.

This module is deliberately **NOT pure** -- it imports the phase's one deliberately impure
provider module and reads `schemas/stream_manifest.json` from disk.
`tests/test_stream_adapters_purity.py::test_the_purity_gate_rejects_the_reader` is what keeps that
impurity deliberate rather than accidental: it asserts `assert_pure` (imported verbatim from
`tests/test_aa4_launcher_purity.py`, the same function that holds all three stream adapters to
`{__future__, typing}`) RAISES for this module.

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
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Final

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


# stream_id -> the one build_*_stream_envelope function that owns it. A literal three-entry
# mapping, declared here rather than derived from the manifest, so a dropped stream_id can never
# silently shrink the set this module is willing to build (D7-19).
_ADAPTERS: Final[dict[str, object]] = {
    "aa4": build_aa4_stream_envelope,
    "ruby": build_ruby_stream_envelope,
    "cpp3": build_cpp3_stream_envelope,
}


def load_manifest(*, repository_root: Path = REPOSITORY_ROOT) -> dict:
    """Read and parse the stream manifest under `repository_root`.

    Raises `PortfolioStreamSetError` when the parsed manifest's `streams` object's keys are not
    exactly `set(STREAM_IDS)` -- a drift in either direction (a stream lost, or an unexpected one
    gained) fails here rather than quietly producing the wrong number of envelopes downstream.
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
    return build_envelope(snapshot_seam=_snapshot_seam)


def read_all_streams(*, repository_root: Path = REPOSITORY_ROOT) -> tuple[dict, ...]:
    """Return exactly three envelopes, in `STREAM_IDS` order, one per named stream.

    Raises `PortfolioStreamSetError` if the result does not have exactly three entries, or if those
    entries' `module` values are not three distinct adapter module names. A stream that cannot be
    read still returns a BLOCKED envelope from its own adapter and still counts toward this check --
    the cardinality check is about a stream vanishing entirely, never about a stream failing to
    resolve (D7-19).
    """
    envelopes = tuple(
        read_stream(stream_id, repository_root=repository_root) for stream_id in STREAM_IDS
    )

    if len(envelopes) != len(STREAM_IDS):
        raise PortfolioStreamSetError(
            f"expected {len(STREAM_IDS)} envelopes, got {len(envelopes)}"
        )

    modules = {envelope.get("module") for envelope in envelopes}
    if len(modules) != len(STREAM_IDS):
        raise PortfolioStreamSetError(
            f"expected {len(STREAM_IDS)} distinct adapter module names, got {sorted(modules)}"
        )

    return envelopes
