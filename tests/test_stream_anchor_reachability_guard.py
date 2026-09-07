"""Continuous anchor-reachability guard for the three portfolio evidence streams.

Two of v2.0's three evidence streams -- ruby `01954bdfa33b9413c1c279dd82eee15bc243d0ef` and cpp3
`b51c050f639b1c8dfe9440296021b928f6f8aec6` -- are reachable from **no ref**. Because the ruby
commit is an ancestor of the cpp3 commit, the single detached HEAD of the sibling worktree
`C:/temp/hayes-rb0-benchmark` is the only thing keeping both alive. Removing that worktree, or
running `git gc` after it is gone, would make both commits garbage-collection-eligible and leave
Phases 7, 8 and 9 with nothing to read for those two streams.

This file was created under the developer's 2026-09-03 re-opening of D7-02, selecting "Enforce,
don't repair -- create no ref". **No reason was stated by the developer for that selection, and
none is inferred here.** The 2026-09-02 decline recorded in
`.planning/phases/07-stream-evidence-readers/07-10-SUMMARY.md` stands unedited as the historical
record of what happened on that earlier date; this file does not revisit it, does not repair the
exposure it describes, and creates no ref. It only detects: it turns the suite red the day the
worktree disappears, the day either pinned commit stops resolving in the object store, or the day
`schemas/stream_manifest.json`'s recorded `anchor` block stops matching measured reality in either
direction (drift toward loss, or drift toward record staleness after someone else repairs it).

The one non-git observation this file makes is whether the anchoring worktree directory still
exists, checked with `pathlib.Path(...).is_dir()` -- a filesystem stat, not a git call. That
choice is deliberate: the `worktree` git verb is not on
`hayes_verify.stream_git_object_provider.ALLOWED_GIT_VERBS`, because it is a verb family
containing `add` and `remove` as subcommands, and admitting it would bound the verb name without
bounding the capability (the provider module's own docstring, and this manifest's own `note`
field, both record this). Directory presence is **necessary but not sufficient** for the worktree
still anchoring the commit -- it does not prove that worktree's HEAD still names the commit, which
would require the refused verb. This file does not claim otherwise.

Every git read below goes through the existing provider (`anchor_status`, `resolve_object`) --
this file writes no git invocation of its own and imports no `subprocess`.
"""

from __future__ import annotations

from pathlib import Path

from hayes_verify.stream_git_object_provider import (
    REPOSITORY_ROOT,
    anchor_status,
    resolve_object,
)
from hayes_verify.stream_portfolio_reader import load_manifest

REPO_ROOT = REPOSITORY_ROOT
_STREAM_IDS = ("aa4", "ruby", "cpp3")


def _anchor_disagreements(
    *,
    stream_id: str,
    commit: str,
    recorded_anchor: dict,
    measured: dict,
    worktree_present: bool | None,
) -> tuple[str, ...]:
    """Pure detector: compare a manifest-recorded anchor block against a measured reality.

    Takes only dicts and a bool/None; calls no git, touches no filesystem. Returns an empty tuple
    when the record still matches reality, otherwise one human-readable disagreement string per
    rule that fired.
    """
    disagreements: list[str] = []

    # Rule 1 -- fail loud, never skip. An unmeasurable anchor is indistinguishable from a lost
    # one, so a provider error is itself a disagreement rather than a reason to pytest.skip.
    provider_error = measured.get("provider_error")
    if provider_error is not None:
        disagreements.append(
            f"anchor status could not be measured (provider_error={provider_error!r}) -- the "
            "guard fails loud rather than skipping, because an unmeasurable anchor is "
            "indistinguishable from a lost one"
        )
        return tuple(disagreements)

    kind = recorded_anchor.get("kind")

    if kind == "TAG":
        recorded_name = recorded_anchor.get("name")
        containing_refs = measured.get("containing_refs") or []
        expected_ref_fragment = f"refs/tags/{recorded_name}"
        if measured.get("reachable_from_ref") is not True:
            disagreements.append(
                f"recorded anchor kind is TAG (name={recorded_name!r}) but measured "
                "reachable_from_ref is not True -- the tag may have been deleted or moved"
            )
        if not any(expected_ref_fragment in line for line in containing_refs):
            disagreements.append(
                f"recorded anchor kind is TAG (name={recorded_name!r}) but no containing ref "
                f"line contains {expected_ref_fragment!r} -- measured containing_refs="
                f"{containing_refs!r}; the commit may be reachable, but not by the recorded ref"
            )
        if recorded_anchor.get("anchoring_worktree") is not None:
            disagreements.append(
                f"recorded anchor kind is TAG but anchoring_worktree is "
                f"{recorded_anchor.get('anchoring_worktree')!r}, not None -- a ref-anchored "
                "stream must not also claim a worktree anchor"
            )
        # Deliberately no assertion on is_ancestor_of_head for TAG kind: a tag may anchor a
        # commit that is off the current branch entirely, and ancestry-of-HEAD is not a claim a
        # TAG record makes.

    elif kind == "WORKTREE_DETACHED_HEAD":
        anchoring_worktree = recorded_anchor.get("anchoring_worktree")
        drift_note = (
            "if a ref now contains this commit, the exposure has been repaired by someone and "
            "the manifest's recorded kind/name/measured_utc are stale -- that is record drift, "
            "not evidence loss, and the fix is to update the manifest, never to delete the ref"
        )
        if measured.get("reachable_from_ref") is not False:
            disagreements.append(
                f"recorded anchor kind is WORKTREE_DETACHED_HEAD but measured "
                f"reachable_from_ref is not False (containing_refs="
                f"{measured.get('containing_refs')!r}) -- {drift_note}"
            )
        if measured.get("containing_refs") != []:
            disagreements.append(
                "recorded anchor kind is WORKTREE_DETACHED_HEAD but measured containing_refs is "
                f"not empty ({measured.get('containing_refs')!r}) -- {drift_note}"
            )
        if measured.get("is_ancestor_of_head") is not False:
            disagreements.append(
                "recorded anchor kind is WORKTREE_DETACHED_HEAD but measured "
                f"is_ancestor_of_head is not False ({measured.get('is_ancestor_of_head')!r}) -- "
                f"{drift_note}"
            )
        if not (isinstance(anchoring_worktree, str) and anchoring_worktree):
            disagreements.append(
                "recorded anchor kind is WORKTREE_DETACHED_HEAD but anchoring_worktree is "
                f"{anchoring_worktree!r}, not a non-empty string"
            )
        if worktree_present is not True:
            disagreements.append(
                f"recorded anchor kind is WORKTREE_DETACHED_HEAD (anchoring_worktree="
                f"{anchoring_worktree!r}) but the worktree directory is not present -- this is "
                "the alarm the developer's 2026-09-03 selection exists to raise: nothing anchors "
                f"stream {stream_id!r}'s commit {commit!r} any longer"
            )

    else:
        disagreements.append(f"unrecognised anchor kind {kind!r}")

    return tuple(disagreements)


def _alarm(stream_id: str, commit: str, disagreements: tuple[str, ...]) -> str:
    """Build the assertion message for a failed anchor check."""
    lines = [f"stream {stream_id!r}, commit {commit}:"]
    lines.extend(f"  - {d}" for d in disagreements)
    lines.append(
        "Phases 7, 8 and 9 read their evidence from this commit; with nothing anchoring it the "
        "object is eligible for garbage collection and that evidence base is lost."
    )
    lines.append(
        "Creating an anchor ref is not this test's remedy and must not be done to make it green "
        '-- D7-02, developer selection 2026-09-03, "Enforce, don\'t repair".'
    )
    return "\n".join(lines)


# ---- Non-vacuity control ------------------------------------------------------------------


def test_the_anchor_disagreement_detector_fires_on_synthetic_offenders():
    """Mandatory non-vacuity control (D9-08). Every input below is a literal dict built in this
    test body -- never on disk, never by mutating a tracked file, and never by creating or
    deleting a real ref or worktree."""
    synthetic_commit = "a" * 40

    # (a) recorded TAG, tag vanished.
    offender_a = _anchor_disagreements(
        stream_id="synthetic-a",
        commit=synthetic_commit,
        recorded_anchor={"kind": "TAG", "name": "v9.9", "anchoring_worktree": None},
        measured={
            "reachable_from_ref": False,
            "containing_refs": [],
            "is_ancestor_of_head": False,
            "provider_error": None,
        },
        worktree_present=None,
    )
    assert offender_a != ()

    # (b) recorded TAG named v1.0.1, reachable but only by a branch, not the recorded tag.
    offender_b = _anchor_disagreements(
        stream_id="synthetic-b",
        commit=synthetic_commit,
        recorded_anchor={"kind": "TAG", "name": "v1.0.1", "anchoring_worktree": None},
        measured={
            "reachable_from_ref": True,
            "containing_refs": ["deadbeef commit\trefs/heads/some-branch"],
            "is_ancestor_of_head": True,
            "provider_error": None,
        },
        worktree_present=None,
    )
    assert offender_b != ()

    # (c) recorded WORKTREE_DETACHED_HEAD, but measured reachable from a ref -- record drift.
    offender_c = _anchor_disagreements(
        stream_id="synthetic-c",
        commit=synthetic_commit,
        recorded_anchor={
            "kind": "WORKTREE_DETACHED_HEAD",
            "name": None,
            "anchoring_worktree": "C:/temp/some-worktree",
        },
        measured={
            "reachable_from_ref": True,
            "containing_refs": ["deadbeef tag\trefs/tags/v9.9"],
            "is_ancestor_of_head": True,
            "provider_error": None,
        },
        worktree_present=True,
    )
    assert offender_c != ()

    # (d) recorded WORKTREE_DETACHED_HEAD, worktree gone -- the alarm the 2026-09-03 selection
    # exists to raise.
    offender_d = _anchor_disagreements(
        stream_id="synthetic-d",
        commit=synthetic_commit,
        recorded_anchor={
            "kind": "WORKTREE_DETACHED_HEAD",
            "name": None,
            "anchoring_worktree": "C:/temp/some-worktree",
        },
        measured={
            "reachable_from_ref": False,
            "containing_refs": [],
            "is_ancestor_of_head": False,
            "provider_error": None,
        },
        worktree_present=False,
    )
    assert offender_d != ()

    # Two clean controls -- must yield exactly ().
    clean_tag = _anchor_disagreements(
        stream_id="synthetic-clean-tag",
        commit=synthetic_commit,
        recorded_anchor={"kind": "TAG", "name": "v1.0.1", "anchoring_worktree": None},
        measured={
            "reachable_from_ref": True,
            "containing_refs": [
                "deadbeef commit\trefs/heads/some-branch",
                "deadbeef tag\trefs/tags/v1.0.1",
            ],
            "is_ancestor_of_head": False,
            "provider_error": None,
        },
        worktree_present=None,
    )
    assert clean_tag == ()

    clean_worktree = _anchor_disagreements(
        stream_id="synthetic-clean-worktree",
        commit=synthetic_commit,
        recorded_anchor={
            "kind": "WORKTREE_DETACHED_HEAD",
            "name": None,
            "anchoring_worktree": "C:/temp/some-worktree",
        },
        measured={
            "reachable_from_ref": False,
            "containing_refs": [],
            "is_ancestor_of_head": False,
            "provider_error": None,
        },
        worktree_present=True,
    )
    assert clean_worktree == ()

    # The message builder itself must be exercised, and must name the synthetic stream id and
    # the full 40-character synthetic commit.
    message = _alarm("synthetic-d", synthetic_commit, offender_d)
    assert "synthetic-d" in message
    assert synthetic_commit in message


# ---- The terminal alarm: object gone entirely -----------------------------------------------


def test_every_pinned_stream_commit_is_still_present_in_the_object_store():
    """The terminal alarm -- the object itself is gone, not merely unanchored."""
    manifest = load_manifest()
    for stream_id in manifest["stream_order"]:
        commit = manifest["streams"][stream_id]["commit"]
        resolution = resolve_object(commit, repository_root=REPO_ROOT)
        assert resolution["resolution_state"] == "RESOLVED", (
            f"stream {stream_id!r}'s pinned evidence commit {commit} no longer resolves "
            f"(resolution_state={resolution['resolution_state']!r}) -- the evidence Phases 7-9 "
            "read is gone, not merely unanchored"
        )
        assert resolution["object_type"] == "commit", (
            f"stream {stream_id!r}'s pinned evidence commit {commit} resolved to object_type "
            f"{resolution['object_type']!r}, not 'commit'"
        )


# ---- The main guard -----------------------------------------------------------------------


def test_every_recorded_stream_anchor_still_matches_measured_reality():
    """The main guard: for each of the three streams, the manifest's recorded anchor block must
    still match measured reality. Accumulates across all three streams and asserts once at the
    end, so a run reports every broken stream rather than only the first."""
    manifest = load_manifest()
    failures: list[str] = []

    for stream_id in manifest["stream_order"]:
        stream_entry = manifest["streams"][stream_id]
        commit = stream_entry["commit"]
        recorded_anchor = stream_entry["anchor"]
        measured = anchor_status(commit, repository_root=REPO_ROOT)

        anchoring_worktree = recorded_anchor.get("anchoring_worktree")
        if isinstance(anchoring_worktree, str):
            worktree_present = Path(anchoring_worktree).is_dir()
        else:
            worktree_present = None

        disagreements = _anchor_disagreements(
            stream_id=stream_id,
            commit=commit,
            recorded_anchor=recorded_anchor,
            measured=measured,
            worktree_present=worktree_present,
        )
        if disagreements != ():
            failures.append(_alarm(stream_id, commit, disagreements))

    assert failures == [], "\n\n".join(failures)


# ---- The asymmetry control ------------------------------------------------------------------


def test_the_aa4_stream_passes_for_a_different_measured_reason_than_ruby_and_cpp3():
    """Updated 2026-09-07 per
    `.planning/phases/13.1-anchor-durability/13.1-D7-02-SUPERSESSION-RECORD.md` (D7-02 superseded
    prospectively by a new dated developer ruling, not re-opened, not re-verified). Before that
    ruling this test proved the guard distinguished ref-anchored (aa4) from worktree-held
    (ruby/cpp3) rather than passing everything for the same reason. The developer's 2026-09-07
    authorisation created two annotated evidence tags for ruby and cpp3
    (`evidence/ruby-rb6g18-final-closure`, `evidence/cpp3-roadmap-closeout`), so all three streams
    are now ref-anchored -- pinning `reachable_from_ref is False` for ruby/cpp3 would now pin a
    falsehood, not a stronger invariant, and worktree-held no longer exists as a state any stream is
    in.

    The measured reason that now distinguishes aa4 from ruby/cpp3, asserted below by exact tag name
    for all three streams: aa4 is reachable via the pre-existing release tag `v1.0.1` and *is* an
    ancestor of HEAD -- it is part of this repository's own mainline history. Ruby and cpp3 are
    reachable only via their own dedicated evidence tag, created specifically to anchor them, and
    are *not* ancestors of HEAD -- they remain off-branch evidence, durable solely because of their
    own standalone tag rather than because they ever became part of this repository's history. If
    this test ever passes with all three streams sharing the same `is_ancestor_of_head` value, or
    with ruby/cpp3 reachable via any ref other than their own named evidence tag, the guard above is
    no longer measuring the asymmetry it claims to measure.

    Deliberately overlaps
    `tests/test_stream_portfolio_reader.py::test_the_layer_created_no_ref_naming_any_pinned_stream_commit`
    on the ruby/cpp3 half -- that gate proves the *layer* created no ref (only a human did, under
    the authorisation above), this one proves the *record's asymmetry* still holds; two claims, one
    shared measurement.
    """
    manifest = load_manifest()

    aa4_commit = manifest["streams"]["aa4"]["commit"]
    aa4_measured = anchor_status(aa4_commit, repository_root=REPO_ROOT)
    assert aa4_measured["reachable_from_ref"] is True
    assert any("refs/tags/v1.0.1" in line for line in aa4_measured["containing_refs"])
    assert aa4_measured["is_ancestor_of_head"] is True

    expected_tag_by_stream = {
        "ruby": "evidence/ruby-rb6g18-final-closure",
        "cpp3": "evidence/cpp3-roadmap-closeout",
    }
    for stream_id, expected_tag in expected_tag_by_stream.items():
        commit = manifest["streams"][stream_id]["commit"]
        measured = anchor_status(commit, repository_root=REPO_ROOT)
        assert measured["reachable_from_ref"] is True
        assert measured["is_ancestor_of_head"] is False
        expected_ref = f"refs/tags/{expected_tag}"
        assert any(expected_ref in line for line in measured["containing_refs"]), (
            f"{stream_id}'s commit {commit} is reachable but not via its own expected evidence "
            f"tag {expected_ref!r}; measured containing_refs={measured['containing_refs']!r}"
        )
