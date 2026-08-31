# Phase 6: D8 Gate Closure - Context

**Gathered:** 2026-08-31
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 6 delivers **written governance records, not module capability**: an implementation review
covering all four AA4 modules against the approved static-only scope, and a corrected readiness
declaration that closes the D8 gate. It is the last phase of milestone v1.0 and satisfies
GATE-01..GATE-05.

**What this phase produces:** two human-readable records, one committed machine-checkable artifact
with a schema and a golden-comparison gate, and the two blocking human checkpoints that come due
here (D4-15, D5-13).

**What this phase does not produce:** no new module capability, no live run, no evidence
acquisition, no result persistence, no GitHub App use against the target repository, no workflow
dispatch, no push/merge, no binding activation, and **no one-run authorization request** — GATE-05
identifies what a future request would require *without requesting or issuing it*. The D9 request
package (D9-01..03) is a future milestone's work and must not be started here.

</domain>

<decisions>
## Implementation Decisions

### Record form and enforcement

- **D6-01: Markdown records plus a pinned artifact.** Phase 6 ships two human-readable markdown
  records — the implementation review and the corrected readiness declaration — **and** one committed
  machine-checkable artifact carrying the claims that can drift, with a JSON schema and a
  golden-comparison gate behind it. GATE-01 says the reviewer must be able to *read* a record, so
  prose is required; CLAUDE.md's standing rule says prose asserting a control reads exactly like a
  control, so the checkable claims must also be pinned. This reuses the D4-03/D5-15 shape already
  shipped three times in this repository (Phase 4's sealed-record schema, Phase 5's committed
  governance map, the checkpoint-record classifiers).

- **D6-02: Derive what is derivable; pin the rest by equality.** The artifact must not be a hand-typed
  restatement of things the tree already knows.
  - **Derived at generation time:** the authorization record's structured fields
    (`authorization_id`, `status`, `window_start_utc`, `window_end_utc`, `consumed`) read from
    `schemas/aa4_one_run_authorization.json`; each module's static-only scope verdict from the
    existing purity / import-closure gates named in `<code_context>`; each checkpoint's ruling state
    from the owning SUMMARY via the checkpoint-record classifier shape.
  - **Pinned by equality (human judgements no generator can produce):** the four gap dispositions,
    GATE-02's scope confirmation, and the four ledger counters (see D6-09).
  - A pinned value changing must require a deliberate edit, and a divergence between a pinned value
    and its derived counterpart must fail the gate rather than pass quietly.

- **D6-03: Records live in the repository proper, not in `.planning/`.** The review and readiness
  records go under `docs/` (creating it if absent); the pinned artifact goes alongside the other AA4
  governance artifacts (`schemas/`, or `tests/fixtures/` if it is test-owned). `.planning/` is process
  scaffolding — a D8 governance record buried there is hard for an outside reviewer or EMS governance
  to cite. This matches where `schemas/aa4_one_run_authorization.json` already lives. Normal GSD
  phase artifacts (PLAN, SUMMARY, VERIFICATION) stay in `.planning/phases/06-d8-gate-closure/` as usual.

### The prior-D8-gap enumeration

- **D6-04: ROADMAP criterion 3's four-gap list binds; the discrepancy is recorded, not resolved
  silently.** `handoff.md:24` names **three** prior D8 gaps (no dedicated launcher; CTRL-039 needing
  both a live environment source and a frozen local binding while the collector is GET-only;
  persistence unable to seal a complete blocked run). ROADMAP Phase 6 criterion 3 names **four**,
  splitting the middle gap into "CTRL-039 dual-source binding" and "GET-only evidence". The four-item
  list is used because it is the criterion Phase 6 is verified against and is a strict decomposition
  of the three — nothing is dropped.

  **Both of these must be stated in the review record as a limitation, not smoothed over:**
  1. The three-vs-four split, with the mapping between the two lists made explicit.
  2. `handoff.md` labels *itself* non-authoritative ("a narrative recovery aid. Immutable EMS/Hayes
     Git objects and controlled artifacts remain authoritative"). The genuinely authoritative D8
     capability reconciliation was merged in AA4 PRs #38–#45, which live in the EMS/Bluto history
     and are **not present in this repository**. Reconstructing them is not authorized in this
     milestone. GATE-03 is therefore answered against the best available local sources, and the
     record must say so.

- **D6-05: Binary disposition, but no verdict stands bare.** Each of the four gaps is marked exactly
  `closed` or `explicitly still open`, matching GATE-03's own wording so a verifier can classify every
  value. But each verdict must additionally carry:
  - **enforcing evidence** — the named test, gate, or record that supports it, and
  - **a residuals field** — any known-open finding against that gap, named, even when the verdict is
    `closed`.

  This exists because the dispositions are not clean. Gap 3 (GET-only evidence) carries WR-02: a
  whitespace-only `repository_path_or_url` passes both `_check_provenance_stamp` and contract
  conformance, left open by explicit developer scope decision. Gap 4 (blocked-run sealing) has a
  working capability — ORCH-01..06 satisfied, golden test green — but D4-15's *scope* judgement on the
  write capability was never given, and WR-06's cited reach control never fires. A bare `closed` on
  either would be the permissive-outcome pattern this project has caught repeatedly.

### The two outstanding blocking rulings

- **D6-06: Two separate blocking checkpoints. Never merged. Phase completes either way.**
  D4-15 (scope judgement on the write capability and the PASS-capable aggregation) and D5-13
  (whether the union of the four modules' reason vocabularies covers every governed-stop condition
  Phases 1–4's criteria name) are both formally due at GATE-02.
  - Each gets **its own** `checkpoint:human-verify` gate and **its own** prepared, explicitly
    non-binding recommendation. **Merging them is prohibited** — `05-06-PLAN.md:110` calls D4-15 "a
    separate, still-open judgement. Do not merge it with D5-13," and `.planning/STATE.md` repeats that
    neither touches the other. A ruling on one settles nothing about the other.
  - Per `CLAUDE.md`: never satisfied by agent-authored text, never auto-approvable regardless of
    `workflow.auto_advance`, and a partial ruling closes only the part ruled on. An agent may prepare
    a recommendation and may **never** rule or record a ruling that was not given.
  - **Completion semantics (D3-29/D4-15, unchanged):** if a ruling is not given, the record is
    `RULING NOT PERFORMED` with a reason, the phase still **completes**, and GATE-03 carries that item
    as `explicitly still open`. Phase 6 does not block on either.
  - Context the planner must carry: on 2026-08-30 the developer was presented with D5-13's prepared
    recommendation and **explicitly chose to leave it unperformed**. Per `.planning/STATE.md` that
    choice is *an acceptance of the recorded absence, not an approval of the substance*. Re-presenting
    it here is correct — GATE-02 is where it comes due — but nothing may treat the prior decline as
    either an approval or a refusal of the underlying question.

- **D6-07: The eight-conditions question is a recorded determination, not a third gate.**
  `.planning/STATE.md` records a third open item: whether ROADMAP.md line 175's parenthetical
  eight-condition list (Phase 5 criterion 2) is the complete enumeration or an illustrative subset,
  since Phase 4's own `UNRESOLVED`/`EXECUTION_BLOCKED` governed-stop family has reason codes and
  coverage but is not among the eight. The review record states a determination either way, with its
  reasoning and what follows from it. It does **not** get a blocking checkpoint: it is a question
  about a closed phase's wording, Phase 5 verified 4/4 against it, and the answer changes no shipped
  code. Three competing blocking gates on one phase raises the odds that a real question is declined
  alongside procedural ones.

### GATE-04 — restating the ledger

- **D6-09: Derive the structured fields; pin the counters; leave the authorization record
  byte-unchanged.** `schemas/aa4_one_run_authorization.json` carries `authorization_id`, `status:
  expired`, both window bounds, and `consumed: false` as structured fields — all derivable. But the
  four counters GATE-04 headlines (**issued tokens 0, evidence 0, results 0, executions 0**) exist
  **only as free text inside that file's `note` field**. They are therefore pinned in Phase 6's own
  artifact, with a gate asserting the pinned values still match the note's text, so a drift between
  the two surfaces as a failure.

  **The authorization record must not be edited.** It is `record_kind: AUTHORIZATION_OF_RECORD`, it
  has its own pinning test (`tests/test_aa4_one_run_authorization_artifact.py`), and amending a
  governance record so a downstream gate can be tidier is authority this milestone does not have.
  Note also that `granted_to`/`granted_by` are an explicit `null` under the developer's D3-07 ruling
  and **must not be filled in**.

### GATE-05 — what a future one-run request would require

- **D6-08: Prerequisite checklist with per-item status, plus an explicit non-goals section.**
  Enumerate each precondition a subsequent one-run request would need — a fresh attributable one-run
  authorization; a distinct eligible release-reviewer identity (the CTRL-039 separation-of-duty
  constraint: the original operator must not self-review, and repository ownership/admin status is not
  a substitute); the reconstructed exact AA4 target tuple; a provisioned secure-edit helper (the
  `0x8009000B` / `NTE_BAD_KEY_STATE` blocker) — each with its **current status** in this repository.

  The record must carry a named section stating **what is deliberately not produced** and that the
  record itself requests and issues nothing. **No request template or skeleton** — that is the
  substance of D9-01..03, deferred to a future milestone, and D6/D7 templates for
  `AA4-BLUTO-ONE-RUN-002` were already merged upstream in PRs #38–#45.

### Claude's Discretion

The user selected the recommended option in all six questions across all four discussed areas; no
area was left to Claude's judgement at the decision level. Downstream agents retain normal latitude
on implementation shape — exact file and schema names, artifact key structure, test function names,
plan/wave decomposition — subject to the constraints in `<code_context>` (notably the D5-16 name-marker
collision rule and the no-`conftest.py` convention).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Phase scope and requirements
- `.planning/ROADMAP.md` § Phase 6: D8 Gate Closure — the goal and the five success criteria this
  phase is verified against
- `.planning/ROADMAP.md:175` — Phase 5 criterion 2's parenthetical eight-condition list, the subject
  of D6-07's determination
- `.planning/REQUIREMENTS.md:61-65` — GATE-01..GATE-05 full text; traceability rows at `:132-136`
- `.planning/PROJECT.md` § Out of Scope — the three milestone-wide boundaries (no live run, no
  authorization issuance/request, no live evidence or persistence)
- `CLAUDE.md` — **binding**: the mitigation-must-name-its-enforcing-check rule, the human-checkpoint
  rules, the interpreter-binding and protected-worktree invariants, and the milestone scope statement

### D8 source material (read all four; none is individually authoritative)
- `handoff.md:22` — AA4 PRs #38–#45 merged: client binding, readiness, D6/D7 templates, D8 capability
  reconciliation, recovery contract, implementation-scope correction
- `handoff.md:23` — the authorization ledger figures GATE-04 restates
- `handoff.md:24` — the **three**-item prior-D8-gap list (see D6-04 for the three-vs-four reconciliation)
- `handoff.md:25` — the approved static-only implementation scope
- `handoff.md:84-88` — the state-document precedence rule: prefer the authoritative object/record when
  state documents conflict
- `state_update_new.md` — per `handoff.md:86`, the most recent AA4 D8 status
- `state_update.md` — per `handoff.md:85`, the pre-D8 AA4 context
- `EMS_HAYES_STATE_2026-08-25_AA4_HANDOFF.md` §2–§3 — the AA4 controlled subject (`REPO-001` /
  `OscarMackJr/bluto` / `CONTROLLED_NON_PRODUCTION`) and the CTRL-039 separation-of-duty freeze

*(The four above are untracked working-tree files. They are narrative recovery aids that label
themselves non-authoritative; the controlled EMS/Hayes Git objects remain authoritative and are not
reachable from this repository.)*

### The authorization ledger
- `schemas/aa4_one_run_authorization.json` — the authorization of record. **Byte-unchanged; do not
  edit.** `granted_to`/`granted_by` are an explicit `null` under D3-07 and must not be filled in.
- `schemas/aa4_one_run_authorization.schema.json` — its schema
- `tests/test_aa4_one_run_authorization_artifact.py` — the gate that pins it
- `.planning/phases/03-real-evidence-acquisition/03-CONTEXT.md` § D3-07 — the ruling behind the null
  grantee, and the distinction from the CTRL-039 reviewer role

### The two blocking rulings and their prepared recommendations
- `.planning/phases/04-run-orchestration/04-09-SUMMARY.md` § Task 3 — D4-15, `RULING NOT PERFORMED`
- `.planning/phases/05-fixture-test-suite-static-verification/05-06-SUMMARY.md` § Checkpoint —
  D5-13, `RULING NOT PERFORMED`, with the prepared non-binding recommendation
- `.planning/phases/01-github-app-launcher/01-INSPECTION-RECOMMENDATION.md` — **the format precedent**
  for a prepared, non-binding inspection recommendation that a developer can rule against
- `.planning/STATE.md` § Blockers/Concerns — the current status of both rulings and the third
  (eight-conditions) question, developer-authored

### Per-module evidence for GATE-01 and GATE-02
- `.planning/phases/01-github-app-launcher/01-VERIFICATION.md` — 5/5; **read the Correction notice**:
  a fabricated human ruling was retracted and later genuinely given (5/5 → 4/5 → 5/5)
- `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-VERIFICATION.md` — 5/5, round 2 after
  three critical defects; `outstanding_review_findings` lists what remains open
- `.planning/phases/03-real-evidence-acquisition/03-VERIFICATION.md` — 4/4; WR-01/02/03 and IN-01 open
  by developer scope decision (WR-02 is gap 3's residual)
- `.planning/phases/04-run-orchestration/04-VERIFICATION.md` — 5/5; twelve open warnings, WR-06
  escalated (gap 4's residual)
- `.planning/phases/05-fixture-test-suite-static-verification/05-VERIFICATION.md` — 8/8, with the
  `deferred` block naming D5-13 as addressed in Phase 6
- `.planning/phases/0{1,2,3,4,5}-*/0{1,2,3,4,5}-VALIDATION.md` — Nyquist coverage, all five reconciled
  against the live tree on 2026-08-30 (phases 1, 2 and 5 audited that day)

### Milestone-level
- `.planning/v1.0-MILESTONE-AUDIT.md` — 28/33 requirements satisfied, 5/5 seams wired, 0 broken
  flows; the `GitObjectSnapshotProvider` dead-export warning; both outstanding rulings; the note that
  Phase 6 is the only thing standing between v1.0 and done

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets

- **`tests/aa4_suite_structural_map.py` + `tests/test_aa4_suite_structural_map.py` +
  `tests/fixtures/aa4_suite/aa4_suite_governance_map.json`** — the D4-03/D5-15 shape D6-01 adopts:
  a generator that derives content from the tree, a golden byte-for-byte comparison against the
  committed artifact reporting the first diverging line, and a volatility predicate keeping unstable
  measurements out of the artifact. **Phase 6's GATE-01/02 were designed to cite this map** rather
  than restate its contents in prose.
- **`schemas/aa4_sealed_run_record.schema.json` + `aa4_run_record_sink.SealedRecordValidator`** —
  the schema-plus-runtime-validator precedent for a committed governance record.
- **`tests/test_aa4_run_orchestration_checkpoint_record.py` and
  `tests/test_aa4_suite_checkpoint_record.py`** — the four-state checkpoint classifier
  (`RULED` / `NOT PERFORMED` / `PARTIAL` / `DEFECT`) with its non-vacuity guard against passing over
  an empty set. D6-06's two checkpoints should reuse this shape. Note the established convention:
  **copy and scope to the phase, do not widen a prior phase's gate** — and `test_aa4_suite_checkpoint_record.py`
  is asserted to contain zero references to Phase 4's plan, to keep the two rulings separate.
- **`tests/test_aa4_real_evidence_checkpoint_record.py`** — the Phase 3 instance of the same shape,
  for the checkpoint that *was* performed.

### Established Patterns

- **Per-module purity gates supply GATE-02's derived scope verdicts** — do not re-derive them:
  - `tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted`
  - `tests/test_aa4_live_runtime_purity.py::test_runtime_import_closure_is_allowlisted`
    and `::test_runtime_does_not_import_the_git_provider`
  - `tests/test_aa4_real_evidence_purity.py`
  - `tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted`,
    `::test_orchestration_does_not_import_its_providers`,
    `::test_sink_module_is_the_only_writer_in_phase_four`,
    `::test_no_phase_four_file_reaches_a_promotion_surface`,
    `::test_phase_four_emits_no_evaluation_result`
  - `tests/test_aa4_suite_offline.py` — suite-wide import confinement and the socket block
- **D5-16 name-marker collision rule** — every new file must be checked against the full 11 name
  markers plus 2 fixture-directory prefixes before being added. A collision breaks a *prior* phase's
  gate and surfaces as "Phase N broke" mid-execution. Re-run the prior surface gates before committing
  any new file.
- **No `tests/conftest.py`, no `tests/__init__.py`** — helpers stay module-local (D-20). Both are
  currently absent and asserted so.
- **The credential sweep is repository-wide over tracked *and* untracked paths**
  (`tests/test_aa4_suite_credential_sweep.py`, exclusion set pinned at 5 entries). Phase 6's own
  records must **describe** any synthetic control, never reproduce one, or they become offenders and
  turn the gate red in the plan that wrote them.
- **Environment invariants (CLAUDE.md, both measured):** always `./.venv/Scripts/python.exe`, never
  bare `python` (T-1-28); never `git clean`/`reset`/`stash`/`checkout --`, never `ruff check --fix`
  or repo-wide `ruff check src tests` (T-1-11). Lint only the files the task edits.

### Integration Points

- **Test baseline is 711 passed** (0 failed, 0 skipped), identical under the offline-proof run
  `-p tests.aa4_suite_netblock`. 711 is the floor Phase 6 inherits; a regression is never absorbed.
- **`git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0** — the D-01 pin.
  Phase 6 adds no dependency and must not modify pytest or ruff configuration.
- **`docs/` does not exist yet** and no D8/readiness artifact is tracked in this repository — D6-03's
  location is new ground, not an existing convention to match.
- **Ruff 0.16.3**; the AA4 lint surface is a derived 47-file set with a pinned suppression set of
  8 pre-existing + 2 phase-added.

</code_context>

<specifics>
## Specific Ideas

- **"Prose asserting a control reads exactly like a control."** This is the phrase from `CLAUDE.md`
  that D6-01 and D6-02 exist to honour. Phase 1 shipped three mitigations whose enforcing gate was
  never written; all three invariants happened to hold, so nothing failed and nothing noticed. Phase 6
  writes the milestone's closing record — the single document most likely to be believed on its face —
  so every checkable claim in it gets a gate.

- **The record must be readable by someone outside this repository.** GATE-01's wording is "a reviewer
  can read a single implementation review record covering all four modules." The audience is EMS
  governance, not the GSD toolchain. That drove D6-03 (repo-proper location) and argues for the review
  record standing on its own without requiring the reader to open `.planning/`.

- **Do not tidy the history.** Phase 1's fabricated-then-retracted-then-genuinely-given ruling, the
  three-vs-four gap discrepancy, WR-02 and WR-06, and the two unperformed rulings all belong in the
  record as they actually are. The score going 5/5 → 4/5 → 5/5 is information a reviewer needs, not
  noise to clean up.

</specifics>

<deferred>
## Deferred Ideas

- **Adding structured counter fields to `schemas/aa4_one_run_authorization.json`** — would make
  GATE-04 fully derivable, but editing an `AUTHORIZATION_OF_RECORD` needs authority this milestone
  does not have. Rejected in favour of D6-09's pin-and-compare.
- **A blank one-run request template or skeleton** — this is D9-01..03, explicitly deferred to a
  future milestone; D6/D7 templates were already merged upstream in PRs #38–#45.
- **Reconstructing the authoritative D8 capability reconciliation from the EMS/Bluto history** — the
  genuinely authoritative source for GATE-03, but it requires access to a repository this milestone
  forbids touching. Recorded as a stated limitation under D6-04 instead.
- **A third blocking checkpoint for the eight-conditions question** — considered and rejected under
  D6-07; it becomes a recorded determination.
- **Reconciling the self-contradictory checkpoint text in `01-06-SUMMARY.md` and
  `01-VERIFICATION.md`** — found during the 2026-08-30 Nyquist audit. Both correctly record Phase 1's
  genuine ruling in one section while other sections still read `NOT DELIVERED` / `Human half: ABSENT`.
  Phase 6 **will read these documents** for GATE-01, so it must not be misled by them, but rewriting a
  checkpoint record in the phase that once carried a fabricated ruling is a human's call, not an
  agent's. Flag it in the review record; do not edit it as a side effect.
- **Composing `GitObjectSnapshotProvider` into a live seam** — the milestone audit's dead-export
  warning. It is the intended consequence of D2-05/D2-07 (the runtime reaches git solely through an
  injected Protocol), and with no live composition root authorized, nothing in `src/` may wire it.
  Phase 6 records it as a design consequence with an open question for a future run; it does not
  fix it.

</deferred>

---

*Phase: 6-D8 Gate Closure*
*Context gathered: 2026-08-31*
