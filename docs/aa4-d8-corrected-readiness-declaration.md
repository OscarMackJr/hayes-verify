# AA4 D8 Corrected Readiness Declaration

This is the GATE-03/GATE-04/GATE-05 corrected readiness declaration for milestone v1.0 of
hayes-verify. It is written for EMS governance and stands on its own; it does not require the
reader to open `.planning/`.

## What This Record Is, And What It Is Not

This is the GATE-03, GATE-04 and GATE-05 corrected readiness declaration for milestone v1.0. It is
a companion to `docs/aa4-d8-implementation-review.md`, which carries GATE-01 and GATE-02 — the
per-module static-only scope confirmation. This record does not repeat that confirmation; it marks
each prior D8 gap closed or explicitly still open, restates the authorization ledger, records the
genuine source conflicts this milestone has no authority to resolve, and enumerates what a
subsequent one-run request would require.

**What it is not.** It is not an authorization. It requests nothing and issues nothing. No live
run, live evidence acquisition, result persistence, GitHub App use against the target repository,
workflow dispatch, push, merge, or binding activation occurred at any point in producing it. It
does not settle either outstanding human ruling — D4-15 (the scope judgement on the write
capability in `aa4_run_record_sink.py`) and D5-13 (the reason-vocabulary completeness question) are
both re-presented, unruled, at this phase's GATE-02, in a later plan of this same phase. This
record neither authors, infers, nor records a ruling on either.

Its four gap dispositions and four ledger counters are pinned in
`schemas/aa4_d8_closure_record.json` and gated by
`tests/test_d8_closure_structural_map.py::test_the_committed_record_carries_the_expected_structural_properties`
and `tests/test_d8_closure_structural_map.py::test_pinned_counters_match_the_frozen_authorization_note`.
Every checkable claim in this record either names the executable check that enforces it or carries
`accept` as its disposition with a stated rationale, per `CLAUDE.md`'s standing rule that prose
asserting a control reads exactly like a control.

## The Prior D8 Gap List, Three Versus Four

`handoff.md:24`, quoted verbatim:

> D8 is the current implementation/readiness gate. Known gaps: no dedicated GitHub App launcher;
> CTRL-039 needs both a live environment source and a frozen local binding object while the
> collector supports GET only; persistence cannot seal a complete blocked run.

That sentence names **three** items. ROADMAP Phase 6 success criterion 3 names **four**: dedicated
launcher; CTRL-039 dual-source binding; GET-only evidence; blocked-run sealing. The mapping between
the two lists is explicit, not smoothed over:

| `handoff.md:24` item (3 total) | ROADMAP criterion 3 item (4 total) |
|---|---|
| 1. "no dedicated GitHub App launcher" | dedicated launcher |
| 2. "CTRL-039 needs both a live environment source and a frozen local binding object while the collector supports GET only" | splits into two: CTRL-039 dual-source binding; GET-only evidence |
| 3. "persistence cannot seal a complete blocked run" | blocked-run sealing |

The four-item list is the one used in this record's § Gap Dispositions below, because it is the
criterion this phase is verified against and is a strict decomposition of the three: item 2 splits
into its two constituent clauses, and nothing else is added or dropped.

**Why this record quotes `handoff.md` rather than citing it by line number.** `handoff.md` labels
itself, in its own first section, "a recovery and migration aid, not authority. Committed Git
objects, approved governance records, and the relevant GitHub records remain authoritative." It is
an untracked working-tree file that can disappear from the working tree at any time; a footnote by
filename would then break silently, so its sentence is quoted here in full instead. The genuinely
authoritative D8 capability reconciliation was merged in AA4 PRs #38 through #45, which live in the
EMS/Bluto Git history and are not present in this repository. Reconstructing that history is not
authorized in this milestone. GATE-03 is therefore answered against the best available local
sources, not against the authoritative EMS/Bluto record — a limitation restated in § Limitations Of
This Declaration below.

## Gap Dispositions

The disposition vocabulary is exhaustive and schema-enforced: `disposition` is constrained to
exactly `closed` or `explicitly still open` by `schemas/aa4_d8_closure_record.schema.json`'s
`enum`, so no gap can be marked with a third, softer word. A near-miss value (for example
`"Closed"`) is proved rejected by
`tests/test_d8_closure_structural_map.py::test_a_near_miss_disposition_is_rejected_by_the_schema`.

The four fields below — ROADMAP wording, the `handoff.md:24` source item it decomposes from,
Disposition, Enforcing evidence, and Residuals — are transcribed **verbatim** from
`schemas/aa4_d8_closure_record.json`'s `gap_dispositions` section, in that artifact's own key
order. This record does not restate them from memory, paraphrase a disposition string, or
introduce a fifth gap.

> **Superseded 2026-09-01 — WR-04.** The paragraph above is **retained exactly as shipped and is
> false in three respects.** It is not corrected in place: the developer ruled on 2026-09-01 that
> WR-04 and WR-03's prose half be annotated as superseded rather than rewritten, so the original text
> of a shipped governance record stands unaltered and this note carries what is actually true.
>
> 1. **"Four fields" — there are five.** The sentence says four and then names five. Four is the
>    *gap* count, not the field count.
> 2. **"In that artifact's own key order" — false.** `schemas/aa4_d8_closure_record.json` is
>    serialized with `sort_keys=True`, so its own key order is alphabetical: `disposition`,
>    `enforcing_evidence`, `handoff_source_gap`, `residuals`, `roadmap_wording`. The order used below
>    is reordered for readability. The only way to make the original sentence true would have been to
>    change the serializer to `sort_keys=False`, rewriting a committed golden governance artifact to
>    satisfy a sentence.
> 3. **"Transcribed verbatim" — true of two fields, not five.** Re-measured 2026-09-01 across all
>    four gaps: `roadmap_wording` 4/4 verbatim, `disposition` 4/4, `residuals` 1/4 (only
>    `sealed_blocked_record_persistence`), `handoff_source_gap` 0/4, `enforcing_evidence` 0/4. Those
>    other three fields are **rendered, not transcribed** — the citation moves into the field label,
>    quote characters are normalised, and prose is re-wrapped — so they are faithful in content but
>    not character-for-character.
>
> **What is actually enforced.** `roadmap_wording` and `disposition` are the enforced subset:
> `tests/test_d8_closure_records.py::test_the_readiness_record_transcribes_every_pinned_disposition`
> requires each gap's `roadmap_wording` to appear inside that gap's own block and its `disposition`
> to match by equality there. Nothing enforces the other three. Read the paragraph above as claiming
> only what that gate measures. The final sentence of it — no restatement from memory, no paraphrased
> disposition string, no fifth gap — is true and unaffected. The finding is retained unedited at
> `.planning/phases/06-d8-gate-closure/06-REVIEW-FIX.md` § WR-04.

### `dedicated_launcher`

- **ROADMAP wording:** dedicated launcher
- **`handoff.md:24` source gap:** item 1 of 3: "no dedicated GitHub App launcher"
- **Disposition:** closed
- **Enforcing evidence:** `tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted`; `.planning/phases/01-github-app-launcher/01-VERIFICATION.md` at 5/5
- **Residuals:** Phase 1's checkpoint was fabricated by an executing agent and retracted in commit `055f37e936`, then later genuinely ruled on by the developer on 2026-08-28. `01-06-SUMMARY.md` and `01-VERIFICATION.md` still carry self-contradictory "NOT DELIVERED" / "Human half: ABSENT" text in other sections alongside the genuine ruling — flagged here, deliberately not edited as a side effect of this phase.

The disposition follows from the evidence because a dedicated launcher module exists, is
import-closure-pure by the cited gate (structurally excluding network capability), and its own
phase verification closed at 5/5 on a genuine — not fabricated — human ruling. The residual is a
recordkeeping defect in a closed phase's own documents, not a defect in the launcher itself, which
is why the gap disposition is `closed` while the residual is still named rather than omitted.

### `ctrl039_dual_source_binding`

- **ROADMAP wording:** CTRL-039 dual-source binding
- **`handoff.md:24` source gap:** item 2 of 3 (first half): "CTRL-039 needs both a live environment source and a frozen local binding object"
- **Disposition:** closed
- **Enforcing evidence:** `tests/test_aa4_live_runtime_purity.py::test_runtime_import_closure_is_allowlisted`; `tests/test_aa4_live_runtime.py::test_operator_reviewer_collision_blocks`; `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-VERIFICATION.md` at 5/5, round two after remediation
- **Residuals:** Still-open review findings WR-01, WR-03, WR-06, WR-07, WR-08 and IN-01 through IN-05; an unresolved conflict between the two recorded target revisions; and the `GitObjectSnapshotProvider` dead export, with no authorized live composition root to wire it into.

The disposition follows from the evidence because the live runtime module produces both a live
environment source and a frozen local binding object as structurally distinct constructs (the
reviewer/operator identity-collision gate is one of the properties that distinguishes them), and
Phase 2's verification reached 5/5 only on a second round, after an advisory review found and fixed
three critical defects in code that had already passed the first round. The residual list is long
precisely because that second-round history is real: WR-01/03/06/07/08 and IN-01..05 were left open
by explicit developer scope decision rather than silently dropped, and the target-revision conflict
this record itself records in § Source Conflicts Recorded, Not Resolved below is carried into this
gap's residuals too, since it is the same unresolved fact bearing on the same gap.

### `get_only_evidence`

- **ROADMAP wording:** GET-only evidence
- **`handoff.md:24` source gap:** item 2 of 3 (second half): "while the collector supports GET only"
- **Disposition:** closed
- **Enforcing evidence:** `tests/test_aa4_live_runtime.py::test_non_get_request_rejected`; `tests/test_aa4_real_evidence_purity.py::test_real_evidence_import_closure_is_allowlisted`; `.planning/phases/03-real-evidence-acquisition/03-VERIFICATION.md` at 4/4
- **Residuals:** WR-02: a whitespace-only `repository_path_or_url` passes both the provenance-stamp check and contract conformance. Left open by explicit developer scope decision (`03-REMEDIATION.md`).

This gap needs particular care and must not be softened. It is `closed`, and its residual WR-02 is
a real open finding, not a hedge: a whitespace-only `repository_path_or_url` passes both the
provenance-stamp check and contract conformance, left open by explicit developer scope decision.
That is stated here as an open finding against a closed gap, which is exactly what D6-05's
residuals field exists for — a bare `closed` with no residuals key would be the permissive-outcome
pattern this project has caught repeatedly, and this record does not repeat it.

### `sealed_blocked_record_persistence`

- **ROADMAP wording:** blocked-run sealing
- **`handoff.md:24` source gap:** item 3 of 3: "persistence cannot seal a complete blocked run"
- **Disposition:** explicitly still open
- **Enforcing evidence:** capability: `tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four`. The scope judgement's own record is `.planning/phases/04-run-orchestration/04-09-SUMMARY.md`, at `RULING NOT PERFORMED`.
- **Residuals:** D4-15's scope judgement on the write capability and the PASS-capable aggregation is unperformed and re-presented at Phase 6 GATE-02. WR-06 is escalated: its cited reach control never actually fires against the path-containment guard it names.

This gap needs particular care and must not be softened. The split is stated plainly: the
**capability** half is shipped and proved — ORCH-01 through ORCH-06 are satisfied, the golden
sealed-record comparison is green, and the cited gate proves the sink module is the only file in
this phase's own set that carries write capability. The **scope** half — whether that write
capability is inside the approved static-only scope — is D4-15's judgement, and that judgement has
not been given. WR-06 is escalated because its cited reach control, naming the sink's
path-containment guard, never actually fires. This disposition is `explicitly still open` because
the ruling has not been given, and it changes only if a developer's verbatim ruling is recorded,
never as an agent's inference.

## Authorization Ledger, Restated Unchanged

The authorization of record is `schemas/aa4_one_run_authorization.json`. It carries
`record_kind: AUTHORIZATION_OF_RECORD`. It has **not been edited by this phase**, and
`git diff --quiet -- schemas/aa4_one_run_authorization.json` exits 0.

**Structured fields**, transcribed from the artifact's `authorization_ledger.derived` section:

| Field | Value |
|---|---|
| `authorization_id` | `AA4-BLUTO-ONE-RUN-002` |
| `status` | `expired` |
| `window_start_utc` | `2026-08-27T16:29:37Z` |
| `window_end_utc` | `2026-08-27T17:29:37Z` |
| `consumed` | `false` |

**Ledger counters**, transcribed from the artifact's `authorization_ledger.pinned_counters` section:

| Counter | Value |
|---|---|
| issued tokens | 0 |
| evidence | 0 |
| results | 0 |
| executions | 0 |

These four counters exist only as free text inside the frozen `note` field of
`schemas/aa4_one_run_authorization.json` — no structured field on that record carries them, which
is why they are pinned in the closure artifact rather than derived. They are cross-checked against
that note's text by
`tests/test_d8_closure_structural_map.py::test_pinned_counters_match_the_frozen_authorization_note`,
which fails if the pinned values and the note's text diverge.

`granted_to` and `granted_by` are an explicit `null` under the developer's D3-07 ruling. This is
not an oversight and they must not be filled in; see
`.planning/phases/03-real-evidence-acquisition/03-CONTEXT.md` § D3-07 for the grantee question
rather than naming any individual.

Restated in ROADMAP criterion 4's own terms: AA4 executions = 0, `AA4-BLUTO-ONE-RUN-002` = expired
and unused.

## Source Conflicts Recorded, Not Resolved

Two named conflicts. Both sides are quoted below; neither is resolved.

**Target revision.** `handoff.md:19` and the committed `schemas/aa4_ctrl039_target_binding.json`
both carry the revision `7d3e12a2f7804041efd2840268f4d3d46f4266f9`.
`EMS_HAYES_STATE_2026-08-25_AA4_HANDOFF.md` § 2 states:

> The historical handoff records an original immutable revision of
> `7d3e12a2f7804041efd2840268f4d3d46f4266f9`, then later bounded Bluto remediation at
> `50cfb7b3f553dd6f22e79e23152ba1a4d3ae72e6`.

There is a chronology oddity worth noting: the EMS state document is dated 2026-08-25, earlier than
`handoff.md`'s 2026-08-27, yet `handoff.md` reasserts only the original revision with no mention of
the remediation revision. Neither source resolves this. Resolving it requires the controlled EMS
and Hayes histories, and reconstructing them is outside this milestone's authority. The EMS
document's own instruction, quoted verbatim:

> Do not select, replace, or assess a target revision until the exact current AA4 target tuple is
> reconstructed from the controlled EMS and Hayes histories.

**Ledger counter count.** `handoff.md:23` and `state_update_new.md` both list **five** counters for
run `002`, including "Bluto content access: 0". `handoff.md:23`, quoted verbatim:

> The issued `AA4-BLUTO-ONE-RUN-002` window was `2026-08-27T16:29:37Z` through
> `2026-08-27T17:29:37Z`. It expired unused and cannot be reused. Issued tokens: 0; Bluto content
> access: 0; evidence: 0; results: 0; executions: 0.

`state_update_new.md`, quoted verbatim:

> Run `002` was issued for 60 minutes (`2026-08-27T16:29:37Z`–`2026-08-27T17:29:37Z`) but was not
> consumed and cannot be reused after expiry. Tokens issued: 0; Bluto content access: 0;
> evidence/results/executions: 0.

The frozen `note` field in `schemas/aa4_one_run_authorization.json` lists only **four**: "issued
tokens 0, evidence 0, results 0, executions 0" — no Bluto content access counter. The four-counter
form is the one pinned in § Authorization Ledger, Restated Unchanged above, because it is the form
GATE-04 headlines and the form the authorization of record actually carries. The fifth counter's
absence from the frozen note is recorded here as a discrepancy rather than corrected — amending an
`AUTHORIZATION_OF_RECORD` so a downstream record could be tidier is authority this milestone does
not have.

`handoff.md:84-88` states its own state-document precedence rule, quoted verbatim:

> When state documents conflict with a restored Git object or live governance record, prefer the
> authoritative object/record and update the migration notes with the observed discrepancy. The
> benchmark worktree's observed `b51c050f…` detached HEAD and protected dirty file are one such
> discrepancy already identified in this handoff.

This record applies that rule: where the state documents conflict, prefer the authoritative object
or record — the committed `schemas/aa4_ctrl039_target_binding.json` for the target revision, the
committed `schemas/aa4_one_run_authorization.json`'s frozen note for the counter count — and where
no authoritative object is reachable (the target-revision conflict has no single authoritative
resolver reachable from this repository), record the conflict rather than pick a side.

## What A Subsequent One-Run Request Would Require

Every status cell below is a fact a reader can re-derive by running something or opening a
committed file — not an assertion.

| Prerequisite | What it means | Current status in this repository | How that status is re-checkable |
|---|---|---|---|
| A fresh attributable one-run authorization | A new `AUTHORIZATION_OF_RECORD` naming an attributable grantee, replacing the expired `AA4-BLUTO-ONE-RUN-002`, which cannot be reused | None exists. `schemas/aa4_one_run_authorization.json` carries `status: expired`, `consumed: false`, and an explicit `null` for both `granted_to` and `granted_by`. `AA4-BLUTO-ONE-RUN-002` expired unused and cannot be reused. | Read those four fields directly in `schemas/aa4_one_run_authorization.json`; gated by `tests/test_d8_closure_records.py::test_the_one_run_prerequisite_statuses_match_the_repository`, created by plan 06-05 |
| A distinct eligible release-reviewer identity | The CTRL-039 separation-of-duty constraint, in the source's own terms: "The original operator must not self-review, and repository ownership/admin status must not be substituted for approved reviewer authority" (`EMS_HAYES_STATE_2026-08-25_AA4_HANDOFF.md` § 3). No individual is named here. | The schema `schemas/aa4_release_approver_authority.schema.json` exists but **no instance record exists** in this repository. The absence of an instance file is evidence about this repository's record-keeping; it is consistent with, but does not by itself prove, the real-world provisioning state. | List `schemas/` and confirm no `aa4_release_approver_authority.json` (or similarly named instance) is present, only the `.schema.json` |
| The reconstructed exact AA4 target tuple | The exact current AA4 target revision, resolved from the controlled EMS and Hayes histories rather than either recorded value alone | Not reconstructed. `schemas/aa4_ctrl039_target_binding.json` pins `7d3e12a2f7804041efd2840268f4d3d46f4266f9`; the EMS state document names a second, `50cfb7b3f553dd6f22e79e23152ba1a4d3ae72e6`; § Source Conflicts Recorded, Not Resolved above records the unresolved conflict; the EMS document's own instruction is not to select, replace, or assess a target revision until the exact current tuple is reconstructed from the controlled histories. | Read the committed binding artifact `schemas/aa4_ctrl039_target_binding.json` and § Source Conflicts Recorded, Not Resolved of this record |
| A provisioned secure-edit helper | The DPAPI-backed local secret-provisioning helper this machine's GitHub App credential flow depends on | `not verifiable from this repository`. The helper intermittently raised `CryptUnprotectData failed: 2148073483` (`0x8009000B`, `NTE_BAD_KEY_STATE`). `handoff.md`'s own instruction is to re-provision the helper's secret through its intended setup path on the new machine — never to copy DPAPI keys, delete profile-protection data, or store private-key material in Git. No committed artifact in this repository records helper provisioning state, and asserting otherwise would be a claim with nothing behind it. Phase 1 nevertheless proves this failure mode is handled as a governed `BLOCKED` state (LAUNCH-06) via a simulated failure: `tests/test_aa4_github_app_launcher.py::test_dpapi_failure_blocks`. | Run `tests/test_aa4_github_app_launcher.py::test_dpapi_failure_blocks` to confirm the simulated-failure path; helper provisioning itself has no committed artifact and is `not verifiable from this repository` |

None of these four prerequisites is inside this repository's power to change — a fresh
authorization, a distinct reviewer's provisioning, the controlled-history reconstruction, and the
local machine's DPAPI helper state are all facts about the world outside this repository, or human
governance actions this milestone has no authority to perform. This record therefore enumerates
and does not advance any of them.

## Non-Goals

This record deliberately does not produce the following. Each line states why.

- **It does not request a one-run authorization, and it does not issue one.** GATE-05 identifies
  what a future request would require; producing the request itself is out of this phase's
  authority.
- **It contains no request template, no request skeleton, no blank authorization form, and no JSON
  payload shaped like an authorization.** That is D9-01, D9-02 and D9-03 — deferred to a future
  milestone — and D6/D7 templates for `AA4-BLUTO-ONE-RUN-002` were already merged upstream in AA4
  PRs #38–#45.
- **It creates no new `schemas/aa4_one_run_authorization*` file** and populates `granted_to` or
  `granted_by` nowhere.
- **It performs no live run, no live evidence acquisition, no result persistence, no GitHub App use
  against the target repository, no workflow dispatch, no push, no merge, no binding activation,
  and no assessment.** Producing this record involved reading committed files and running fixture
  tests only.
- **It does not reconstruct the authoritative D8 capability reconciliation from EMS/Bluto history.**
  That reconciliation lives in AA4 PRs #38–#45, which are not present in this repository, and
  reconstructing them is not authorized in this milestone.
- **It does not resolve the target-revision conflict.** § Source Conflicts Recorded, Not Resolved
  records both sides; resolving it requires the controlled EMS and Hayes histories.
- **It settles neither outstanding human ruling.** D4-15 and D5-13 are both re-presented, unruled,
  at this phase's GATE-02 in a later plan of this same phase.

These non-goals are gated, not merely declared, by
`tests/test_d8_closure_records.py::test_no_one_run_request_artifact_was_produced`, created by plan
06-05.

> **Superseded 2026-09-01 — WR-03, prose half.** The sentence above is **retained exactly as shipped
> and over-claims for four of the seven bullets.** It is not corrected in place, under the same
> 2026-09-01 developer ruling that governs WR-04. The cited test is real and, since `03f457631f`,
> genuinely covers bullets 1–3 — but it never reached bullets 4, 5 or 6 and reached bullet 7 only
> indirectly, so one citation was carrying all seven bullets. The **gate half** of WR-03 was fixed at
> `03f457631f`; this is the prose half, which that fix deliberately flagged rather than repaired.
> These seven non-goals are not uniformly gated. The accurate per-bullet attribution:
>
> - **Bullets 1–3** — no request or issuance, no request template, no new
>   `schemas/aa4_one_run_authorization*` file and no populated grantee — **are** gated by the cited
>   test, widened under WR-03. Each asserts the absence of an artifact, which is what that test
>   measures: it pins the `aa4_one_run_authorization*` set to exactly two files, sweeps the repository
>   for one-run-named paths against an explicit allowlist, checks both shipped records for a fenced
>   block shaped like an authorization request, and asserts `granted_to` and `granted_by` appear
>   nowhere in the closure record and that neither record names a populated grantee.
> - **Bullet 7** — settles neither outstanding human ruling — is gated, but by a different test:
>   `tests/test_d8_closure_checkpoint_d4_15.py::test_the_real_phase_six_summary_records_no_ruling_on_this_judgement`
>   and its `d5_13` twin, which read the committed summary and require `RULING NOT PERFORMED`.
> - **Bullets 4–6** — no live run, acquisition, persistence, dispatch, push, merge or activation; no
>   EMS/Bluto reconstruction; no resolution of the target-revision conflict — are **declared, not
>   gated.** Disposition `accept`. No test asserts them and none can: they are claims about what
>   producing this record did *not* do, and the absence of a past action is not a property a fixture
>   suite can measure. They rest on the standing scope constraint, on `AA4 executions = 0` in the
>   authorization of record, and on every gate in this phase reading committed files only. The risk
>   taken is that a reader treats them as enforced when they are attested; naming them here is the
>   mitigation.
>
> The finding is retained unedited at `.planning/phases/06-d8-gate-closure/06-REVIEW-FIX.md` § WR-03.

## Limitations Of This Declaration

| Limitation | Disposition | Rationale |
|---|---|---|
| The *choice* of disposition per gap is a human judgement | accept | Only its shape, its `enforcing_evidence`, and its `residuals` are gated — schema-enforced vocabulary, non-empty evidence, and a mandatory residuals key. Which of the two vocabulary values is correct for a given gap is a judgement informed by, but not reducible to, the cited evidence. |
| GATE-03 is answered against the best available local sources | accept | The authoritative D8 capability reconciliation (AA4 PRs #38–#45) lives in EMS/Bluto history not reachable from this repository, and reconstructing it is not authorized in this milestone. |
| Four of the D8 source documents are untracked working-tree files that label themselves non-authoritative | accept | `handoff.md`, `state_update.md`, `state_update_new.md`, and `EMS_HAYES_STATE_2026-08-25_AA4_HANDOFF.md` can disappear from the working tree at any time. Every claim relied upon from them is quoted into this committed text, so the claim survives if the untracked file is later removed. |
| The prerequisite statuses in § What A Subsequent One-Run Request Would Require are point-in-time file-existence facts | accept | They are re-runnable against the live tree, but they are not a statement about the world outside this repository — the secure-edit helper's real provisioning state and the reviewer identity's real provisioning state are both explicitly recorded as unverifiable from here. |
| One gap, `sealed_blocked_record_persistence`, is `explicitly still open` pending a human ruling | accept | This record does not solicit an answer to D4-15 and must not infer one. The ruling, when given, is recorded exactly as given or as `RULING NOT PERFORMED`, in a later plan of this same phase. |

This record is not a human ruling and must never be cited as one.
