# Requirements: Hayes Verify — DEMO-0 Current Authority and Supported-Control Reconciliation

**Defined:** 2026-09-09
**Milestone:** v3.0 DEMO-0 — Current Authority and Supported-Control Reconciliation
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

## Where these come from

Every requirement below decomposes from a numbered section of the governing specification
`EMS-HAYES-DEMO-0-SPEC-1.0.0`, saved at the repository root as *DEMO-0 Current Authority and
Supported-Control Reconciliation Specification.md*. Section references are given per requirement.

| Source | What is drawn from it |
|---|---|
| `EMS-HAYES-DEMO-0-SPEC-1.0.0` (repo root) | **Normative.** Every requirement below |
| `LLM Prompt — Execute EMS-Hayes DEMO-0 from hayes-verify.md` (repo root) | The execution framing; consistent with the spec, adds no authority |
| `EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` | **Planning context only, explicitly non-normative** by its own Part 04. Its DEMO-0 conclusions must never be cited as evidence — REUSE-02 exists specifically to forbid that |
| Sibling EMS repository `../ems` @ `62a8955dc2`, committed objects | The authoritative control population and EMS-side authority |
| This repository's tree | The Hayes-side capability being reconciled |

**The organising principle.** DEMO-0 produces a *ledger*, not a capability. Its failure mode is not
a missing feature — it is a row that reads `MACHINE_READY` or `demo_eligible = true` because a
filename existed, a draft was mistaken for a publication, or a September roadmap sentence was read
as a measurement. This project has met that exact class five times in six phases under a different
name: *a cited enforcing check must actually enforce, and "nothing failed" is not evidence that it
does.* Several requirements below therefore demand not the classification but the **check that
would fire if the classification were unearned**.

## v3.0 Requirements

### Authority Resolution — spec §§ 3, 4, 5

- [x] **AUTH-01**: Both repository identities are recorded exactly and resolved from Git rather than
      transcribed from any document. `demo_0_summary.json` and the report carry the Hayes commit and
      the EMS commit, and record alongside them the EMS branch, its latest tag, and the count of
      dirty paths in its working tree — so a reader can tell what was *not* included
- [x] **AUTH-02**: Published, candidate, and activated authority are distinguishable and never
      conflated. Every source path the reconciliation cites carries a classification — `PUBLISHED`
      (a committed object), `CANDIDATE` (uncommitted, untracked, or `_draft`-named), or `ACTIVATED`
      — and a named test proves that a `CANDIDATE` source cannot be the authority that raises any
      row to `demo_eligible = true`. The test is observed RED against a candidate source before it
      is believed
- [x] **AUTH-03**: The 80-control population gate fails closed. No matrix is produced unless the
      authoritative EMS population is exactly 80 unique IDs, `EMS-CTRL-001` through `EMS-CTRL-080`,
      with `MISSING_CONTROL_IDS = []` and `DUPLICATE_CONTROL_IDS = []`. A short population, a long
      one, a duplicated ID, a missing endpoint, and a malformed catalog each produce
      `DEMO_0_STATUS = BLOCKED` with its own exact `BLOCKING_REASON`. Every refusal arm is observed
      firing — absence and emptiness of each field read, not only wrong values
- [x] **AUTH-04**: Current Hayes components are discovered, not assumed from historical paths. The
      inventory covers the CLI, orchestration, current-policy applicability, evaluator registry,
      evaluator families, generic collectors, the AA4 modules, evidence/result schemas, the
      evaluation status vocabulary, the consumer manifest, published AA4 authorities, AA4 candidates,
      readiness certifications, and the one-run authorization model — each recorded with the path it
      was actually found at, and each marked absent where it is absent

### Control Support Matrix — spec §§ 5, 6, 7, 12

- [x] **CTRL-01**: `demo_0_control_support_matrix.json` carries exactly one row per EMS control, each
      with all nineteen fields § 5 names. The six validation assertions
      (`EXPECTED_CONTROL_COUNT`, `DISCOVERED_CONTROL_COUNT`, `UNIQUE_CONTROL_IDS`,
      `EMS_CTRL_001_PRESENT`, `EMS_CTRL_080_PRESENT`, and the two empty ID lists) are computed and
      emitted, not asserted in prose
- [x] **CTRL-02**: Every row carries one of the nine § 6 machine-support states. A named check proves
      these values are never emitted as an EMS control assessment result — they are reconciliation
      classifications and are structurally kept out of any result-shaped artifact
- [x] **CTRL-03**: `demo_eligible = true` requires all ten § 7 conditions, and each row that is not
      eligible names which condition failed in `blocking_reason`. Two specific inversions are proven
      impossible by test: an unsupported evaluator cannot reach `MACHINE_READY`, and a control with
      no evidence authority cannot reach `demo_eligible`. Both are observed RED first
- [x] **CTRL-04**: The demo-eligible count is an output, never a target. No target count is encoded,
      defaulted, or tuned toward — a check proves the number is derived from the rows and that no
      literal 15, 20, 25, or 80 governs eligibility. A smaller defensible profile is the preferred
      outcome, and the record says so
- [x] **CTRL-05**: The published/candidate split on the Hayes side is reconciled in both directions
      and decided in one. Eligibility is computed **strictly against published authority** — the
      committed `wave2d_evaluator_registry_v1_5.json` and the tracked rules files. The matrix
      *additionally* records, per row and separately labelled, what the untracked candidate set
      (`v1_8` plus the ~50 untracked `registry/` files) would change. Publishing the delta is not
      in scope; measuring it is
- [x] **CTRL-06**: The seven § 12 concepts — Applicability, Machine Support, Evidence Sufficiency,
      Machine Result, Human Review, Final Acceptance, Evidence Promotion — are represented as
      distinct fields and never collapsed into a single status. A check proves no field carries two
      of them

### Generic Execution Path — spec § 8

- [x] **EXEC-01**: The current generic Hayes execution path is reconciled against six questions with
      cited evidence for each: does it use control-specific evaluator-registry bindings; does it
      still reach bootstrap evaluator behavior; does it acquire real evidence; does it use
      fixture or synthetic evidence; is repository collection incomplete; does it use current EMS
      applicability
- [x] **EXEC-02**: A single explicit conclusion states whether the generic CLI is currently suitable
      for an external-codebase demo, and where it is not, names the minimum integration gap. The CLI
      is **not** rewritten: a check proves `src/hayes_verify/cli.py`, the evaluator registry module,
      and every evaluator family module are byte-identical to their pre-milestone state

### AA4 Reuse and Runtime Gaps — spec §§ 9, 10

- [x] **REUSE-01**: All fourteen AA4 components § 9 names are classified `REUSE_AS_IS` /
      `GENERALIZE` / `REFERENCE_PATTERN_ONLY` / `SUPERSEDED` / `BLOCKED_PENDING_AUTHORITY` /
      `NOT_RELEVANT_TO_DEMO`, each with the source path and the evidence the classification rests
      on. A classification with no cited evidence is not permitted, and a check enforces that
- [x] **REUSE-02**: The three named runtime gaps — authorization-aware GitHub App launcher, mixed
      typed-source support, complete fail-closed blocked-run persistence — are each statused
      `RESOLVED` / `PARTIALLY_RESOLVED` / `UNRESOLVED` / `SUPERSEDED` **from current repository
      evidence**. The September roadmap's conclusions are not evidence, and a check proves no gap's
      status cites the roadmap as its source. No correction is implemented in this milestone
- [x] **REUSE-03**: AA4 candidate and proposed artifacts are not classified as published authority.
      This is AUTH-02 applied to the AA4 surface specifically, because that surface is where
      candidate and published artifacts sit closest together

### External Target Criteria — spec § 11

- [x] **TGT-01**: The eight § 11 eligibility criteria are written down as criteria. **No target is
      named as a candidate, evaluated, authorized, or accessed** — the milestone defines the filter
      and does not run it. Telerik, PBCONNECT, Hometown, and Bluto are explicitly recorded as *not*
      authorized by having appeared in roadmap material. That nothing external was contacted is
      proven by a check, not asserted

### Outputs and the Terminal Gate — spec §§ 13, 17, 18

- [x] **OUT-01**: The four artifacts exist at the spec's paths —
      `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` and
      `generated/demo/demo_0_{control_support_matrix,component_reuse_matrix,runtime_gap_matrix,summary}.json`
      — or at repository-convention paths with the deviation explained in the report
- [x] **OUT-02**: The human-readable report carries all fifteen § 13 sections, and every quantitative
      claim in it names the command or file it was measured from, so a reader can re-derive it
- [x] **OUT-03**: `demo_0_summary.json` carries every key § 13 lists, populated from actual measured
      values. No key is present with a placeholder, and a check proves no field was left at its
      template default
- [x] **OUT-04**: The terminal state is recorded honestly. Either `DEMO_0_STATUS =
      READY_FOR_SPECIFICATION` with `CONTROL_POPULATION = 80_OF_80` and the five zero counters
      (`SOURCE_CONTROL_SEMANTICS_CHANGED`, `LIVE_ASSESSMENTS_EXECUTED`,
      `EXTERNAL_REPOSITORIES_MODIFIED`, `PUSHES`, `MERGES`), or `DEMO_0_STATUS = BLOCKED` with an
      exact `BLOCKING_REASON`. `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW` is recorded as
      **reached and not performed** — no agent rules on it, and no ruling that was not given is
      recorded. The five counters are measured, not asserted

### Reconciliation Tooling and Its Tests — spec § 14

- [x] **TEST-01**: Output is deterministic. Repeated execution over unchanged inputs produces
      semantically equivalent output, and ordering is deterministic rather than incidentally stable
      — proven by a test that would fail under set or dict iteration order
- [x] **TEST-02**: Malformed and missing inputs fail closed, each with its own governed refusal: a
      malformed registry, a missing required source, an unknown control ID, an unparseable catalog.
      Every arm is observed RED against the defect it is meant to catch before it is trusted
- [x] **TEST-03**: Nothing existing is weakened to make DEMO-0 pass. No evaluator or control
      semantics change, no existing test is relaxed or deleted, and the full suite is no smaller and
      no less green than the v2.1 close baseline. Proven by measurement against that baseline, not
      by assertion

## Future Requirements

### DEMO-1 and beyond — deferred behind the human review gate

- **DEMO-1 External Target and Assessment Scope** — freeze an external target, its classification,
  control population, and permitted access. Deferred because the governing spec's final line
  forbids continuing into DEMO-1, and because DEMO-1 consumes an acceptance that has not been given.
- **DEMO-2..9** — runtime recovery and reusable acquisition, supported control execution profile,
  generalized run service, results and reporting contract, review console, human review and
  disposition, independent external pilot, release baseline. All deferred behind DEMO-0's
  reconciliation and the same absent acceptance.

### D9 Request Package — still deferred

- **D9-01..03**: Assemble the artifact set a fresh one-run authorization request requires, bound to
  a reconstructed and verified target tuple, with submission remaining a human governance action.
  Unmoved by this milestone: all four prerequisites remain outside this repository's power.

## Out of Scope

Every v1.0, v2.0, and v2.1 exclusion carries forward unchanged. These are the ones this milestone's
shape makes it newly tempting to cross:

- **Continuing into DEMO-1 or implementing the external review product** — the spec's closing line.
  The milestone stops at the human review gate
- **Ruling on the DEMO-0 reconciliation review** — an agent may prepare a recommendation; it may not
  rule, and it may not record a ruling that was not given. The gate is recorded as reached and not
  performed
- **Rewriting the generic CLI** — § 8 says report the gap, do not fix it. EXEC-02's byte-identity
  check is what makes that structural rather than intended
- **Implementing a correction for any of the three runtime gaps** — § 10 says determine status, do
  not correct. REUSE-02 states this
- **Changing EMS control definitions or applicability, adding control IDs, publishing or approving
  authority, activating collectors, promoting evidence, or issuing a compliance conclusion** — § 15
- **Modifying anything in the sibling EMS repository** — it is read at a pinned commit. Nothing is
  written, committed, staged, or configured there
- **Publishing the untracked Hayes candidate set** — CTRL-05 *measures* the published/candidate
  delta. Committing `v1_8` or the ~50 untracked `registry/` files to close it is a separate
  authorized act, not a DEMO-0 deliverable
- **Wave 2D evaluator registry work** — the registry is read to see the control/evaluator binding
  and is never modified. Unrelated pre-existing workstream in this same worktree
- **Naming, evaluating, contacting, or authorizing an external target** — TGT-01 defines criteria
  only
- **Any live run, evidence acquisition, result persistence, GitHub App use, workflow dispatch, push,
  merge, or binding activation** — the standing scope constraint, carried into every milestone until
  a fresh human authorization changes it
- **Repo-wide lint or format** — the protected-worktree rule (T-1-11) holds. Lint only the files a
  task edits; no `ruff check --fix`, no bulk reformat reaching the untracked Wave 2D paths
- **Sweeping v2.1's carried debt** — the two permanently red tests, Phase 11's unevidenced
  `nyquist_compliant: false`, the systemic `T-<phase>-<n>` ID collisions, and the incomplete
  `14-UAT.md`. Recorded in STATE.md § Deferred Items and left there

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| AUTH-01 | 19 | Complete 2026-09-14 -- demo_0_summary.json and report § 1 carry the Hayes and EMS commits, EMS branch, latest tag and dirty-path count, resolved from Git at build; tests/test_demo0_summary.py green in the Wave 8 DEMO-0 gate (1085 passed). Previously pending: carried from Phase 15 to Phase 19 by developer ruling 2026-09-10 (needs demo_0_summary.json + report); owning phase named per D19-18 |
| AUTH-02 | 15 | Complete |
| AUTH-03 | 15 | Complete |
| AUTH-04 | 15 | Complete |
| CTRL-01 | 16 | Complete |
| CTRL-02 | 16 | Complete |
| CTRL-03 | 16 | Complete |
| CTRL-04 | 16 | Complete |
| CTRL-05 | 16 | Complete |
| CTRL-06 | 16 | Complete |
| EXEC-01 | 17 | Complete -- SC1 verified 2026-09-12: six answers Q1..Q6, each with a resolving citation, schema-valid with 0 errors |
| EXEC-02 | 17 | Complete with a disclosed substitution -- the conclusion half and the *tracked* closure's byte-identity are fully verified (`git diff --quiet 85ddb928...` exit 0). The evaluator registry and family modules are untracked, so no committed pre-milestone state exists to compare against; Phase 17 substitutes a SHA-256 snapshot at `735d7fc7` with `pre_milestone_identity: UNRESOLVED` and the named `--manifest-check`. The developer ruled `pass` on the adequacy of that substitution in `17-UAT.md` test 1 (2026-09-12). Not a literal satisfaction of the clause; ticked on that ruling |
| REUSE-01 | 18 | Complete -- SC1 verified 2026-09-13: fourteen § 9 rows in spec_item order, every classification the predicate's own output, zero uncited rows; the empty-citation refusal is enforced at demo0_component_reuse_matrix.py ComponentReuseMatrixRefusedError and pinned by 13 mutants (M18-01..M18-13) |
| REUSE-02 | 18 | Complete -- SC2 verified 2026-09-13: three gaps statused over the yardstick pre-registered at c548e0769c, digest 14dbab78 byte-unchanged from pre-registration through close; the September roadmap document is cited only under named_in, never as evidence; no correction implemented. CR-1 (a tautological G2-C3 fact function) was found by code review and corrected under developer authorization 2026-09-13; gap 2 re-derived unchanged at RESOLVED |
| REUSE-03 | 18 | Complete -- SC3 verified 2026-09-13: the five-member AA4 candidate surface carries authority_admitted false for every member, asserted through AUTH-02's own demo0_source_classifier rather than a reimplementation, per the developer ruling on D18-15 recorded 2026-09-12 |
| TGT-01 | 17 | Complete -- SC3 verified 2026-09-12: 8 criteria, `candidates: []`, `external_target_class: BLOCKED`, the four roadmap names recorded as not authorized, roadmap citation counts independently re-derived |
| OUT-01 | 19 | Complete 2026-09-14 -- the report and the four JSON artifacts are tracked at the spec § 13 paths (git ls-files) |
| OUT-02 | 19 | Complete 2026-09-14 -- report sections ## 1 to ## 15; every claim cites its source (19-05: 135 claims, 0 mismatches); tests/test_demo0_report.py green in the Wave 8 gate. CR-01 citation-confinement bypass (19-REVIEW.md) closed 2026-09-15 by gap-closure plan 19-11; residual GC-WR-01/GC-WR-02 carried as disclosed debt by developer selection (19-CHECKPOINT-GAPCLOSURE-REVIEW.md Q1), not part of this requirement |
| OUT-03 | 19 | Complete 2026-09-14 -- all fourteen § 13 keys present (tests/test_demo0_summary_schema.py pins the set); every emitted key has one provenance entry that resolves to the emitted value (tests/test_demo0_summary.py::test_every_top_level_key_has_exactly_one_provenance_entry, ::test_every_provenance_entry_resolves_to_the_emitted_value, RED leg ::test_a_stale_provenance_value_is_detected); no § 13 key is a builder literal (::test_no_section_thirteen_key_resolves_to_a_literal_in_the_builder); all green in the Wave 8 gate. Mechanism is per-key provenance (D19-19), not a template-default comparison |
| OUT-04 | 19 | Complete 2026-09-14 -- DEMO_0_STATUS BLOCKED with BLOCKING_REASON LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED; NEXT_GATE recorded REACHED_NOT_PERFORMED; five counters audited against one criterion (19-RECONCILIATION-DECISIONS.md § 1) |
| TEST-01 | 19 | Complete 2026-09-14 -- tests/test_demo0_terminal_determinism.py (seeded equivalence with an unsorted-branch RED leg) 14 passed run alone in the Wave 8 gate |
| TEST-02 | 19 | Complete 2026-09-15 -- the four named arms are covered by the 19-06 refusal grid, and CR-02 is closed by gap-closure plan 19-10 (developer-authorized 2026-09-15): a present null at any of the 31 declared required-field pointers and a non-list evaluator_code_manifest files are refused before anything is written, each observed RED first (19-RED-OBSERVATIONS.md: 32 failed, 104 passed) and mutation-proven (M19-32..M19-34); tests/test_demo0_terminal_refusals.py green in the orchestrator gate at 0e71aa447e (14 + 1119 passed) and in run 2. Previously not complete (2026-09-14, CR-02). Carried as disclosed debt by developer selection, not part of this tick: GC-WR-03 nested nulls below the declared pointers of the schema-less manifest (19-CHECKPOINT-GAPCLOSURE-REVIEW.md Q2) |
| TEST-03 | 19 | Complete 2026-09-15 -- run 2 (19-13, authorized by the developer's 2026-09-15 amendment of D19-38) measured 2 failed, 2481 passed in 927.23s with no --basetemp; both failures are the two accepted-residual node IDs of 16-MATRIX-DECISIONS.md section 11, collected 2483 as pre-registered, R2_D19_36_VERDICT MET (19-CLOSE-MEASUREMENTS.md section N; both verifies re-run by the orchestrator, exit 0). No evaluator or control semantics changed (section I: --manifest-check MATCH, closure diff exit 0); no existing test relaxed or deleted (19-08 section D audit; gap-closure diffs remove no asserting line beyond the planned match= strengthening and registry counts). 19-09's run and its D19_36_VERDICT UNMET stand unchanged beside run 2 |

*Phase column filled by the roadmapper. "Planned" reflects that no plan has executed yet.*
