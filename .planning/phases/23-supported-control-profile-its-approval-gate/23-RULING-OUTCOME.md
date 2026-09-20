# Phase 23 -- The ruling's outcome, derived mechanically

**What this document is, and what it is not.** This is a mechanical derivation, written by an agent
(plan 23-08, Task 1) from the committed ruling record
`.planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md`
as it stands at the ruling-record commit
`3c8e899f0cc489028e50396e6c0dd38f7355289a`. **It is not a ruling.** It decides nothing, adds
nothing to what the developer selected, softens nothing, extends nothing, and infers approval of no
item that was not asked or not answered. Every cell below is copied from, or computed from, that
record; if this document and the record ever disagree, the record is right and this document is
wrong.

**How the commit was pinned.** `git log --format=%H -- <the record path>` lists exactly two
commits. The newest is the one named above and is pinned in
`tests/test_demo1a_profile_ancestry.py` as `PROFILE_RULING_RECORD_COMMIT`. It is not taken on
trust: `tests/test_demo1a_profile_ancestry.py::test_the_pinned_profile_ruling_commit_is_the_first_ruled_version_of_the_record`
proves that at that commit the record carries verbatim selections, that at its first parent
(`cac9dfe77fd76d79d8dc133025dadd5689f63d2d`) every one of the seven items reads unruled and the
Phase 21 parser reports seven `RULING_SECTION_NOT_YET_RULED` sections, and that the commit's diff
against that parent touches exactly the record and nothing else.

**How the branch was derived.** By the bound one-liner

    ./.venv/Scripts/python.exe -c 'from pathlib import Path; from hayes_verify import demo1a_profile_approval_gate as g; print(g.profile_branch(Path(g.PHASE_TWENTY_THREE_RULING_RECORD_PATH).read_text(encoding="utf-8")))'

over the committed record. The line below is what it printed, and
`tests/test_demo1a_profile_checkpoint_record.py::test_the_ruling_outcome_record_matches_the_mechanical_branch`
fails if this document's line, or any row's selection or disposition, stops agreeing with what the
record derives.

**Branch (mechanical):** PROFILE_APPROVED

## Items, selections and dispositions

Each selection is the verbatim label the record carries under that item's `### Developer Ruling`.
The approving options are the ones pinned in `23-07-PLAN.md`'s objective table and in
`demo1a_profile_approval_gate.APPROVING_OPTIONS`; "approving" means only that a profile may be
built from that content, and is not a recommendation.

| Item | Selected option (verbatim, from the record) | Pinned approving option(s) | Disposition |
|------|---------------------------------------------|----------------------------|-------------|
| O6 | "Accept: Phase 27 owns it" | "Accept: Phase 27 owns it" | APPROVING |
| M1 | "A non-empty rule" | "A non-empty rule" | APPROVING |
| M2 | "R1: 21 controls" | any of "R1: 21 controls", "R2: 17 controls", "R2P: 15 controls", "R3: 66 controls" | APPROVING |
| V1 | "Hayes-local 1.0.0" | "Hayes-local 1.0.0" | APPROVING |
| E1 | "Approve" | "Approve" | APPROVING |
| F1 | "Approve" | "Approve" | APPROVING |
| B1 | "Approve" | "Approve" | APPROVING |

All seven items were asked and answered; none reads `NOT ASKED`. No stop rule fired: O6 did not
select `Reject: it excludes`, and M1 did not select an empty rule. The Phase 21 parser reports no
problem over the committed record, so no item is partially ruled.

## Profile to be produced

The branch is PROFILE_APPROVED, so exactly one profile is authorised, and Task 2 of this plan
writes it. Nothing else follows from this document.

- **Membership rule:** `R1` -- `RULE_BY_M2_OPTION["R1: 21 controls"]`, taken from M2's verbatim
  selection, not chosen here.
- **Member count:** 21 controls. Measured from `docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json`'s `R1`
  entry: `member_count` 21, `controls` 21 elements, `excluded` 59 elements.
- **Controls digest:** `sha256:fc4ba0cc30bd509127f917e77bc855f39874b0a4ab529d2ac8ed8a83aa6f51ff`.
  This is the digest the committed candidate carries for `R1` and the digest M2's question carried
  for `R1` when it was asked; the Phase 23 gate refuses any profile whose controls do not hash to
  it.
- **Version fill:** the Hayes-local `1.0.0` V1 selected, for `profile_version` and for every
  control's `control_version`. It is a Hayes profile-local version, never an EMS version.
- **EMS pin:** `62a8955dc28d9458cd1167fad314926e057c31fc`, carried through from the candidate
  record.
- **Approval date:** `2026-09-19`, read from the date in M2's own provenance line in the record.
- **Path:** `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, cited back to this
  ruling through `approval.ruling_record` naming the record's path and
  `3c8e899f0cc489028e50396e6c0dd38f7355289a`.

The projection is `demo1a_profile_approval_gate.approved_profile_from_candidate`, which copies the
candidate's admitted controls and fills only the ruled version. It adds no control, drops none, and
pads nothing: an empty rule raises rather than producing a profile (D23-09, D23-10).

**Not asked here, and not answered here.** The empty-candidate milestone-level question does not
arise on this branch. Nothing in this document re-opens, re-asks, re-interprets or extends the
developer's ruling; an item's approval covers that item's content and no other.
