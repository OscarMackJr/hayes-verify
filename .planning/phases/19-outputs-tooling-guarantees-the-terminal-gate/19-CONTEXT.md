# Phase 19: Outputs, Tooling Guarantees & the Terminal Gate - Context

**Gathered:** 2026-09-12
**Status:** Ready for planning

<domain>
## Phase Boundary

The terminal phase of v3.0. Four things, and none of them produces a new capability:

- **OUT-01..04** — the spec's artifact set exists at its paths, the human-readable report carries all
  fifteen § 13 sections with every quantitative claim naming what it was measured from,
  `demo_0_summary.json` carries every § 13 key populated from measured values, and the terminal
  state is recorded honestly at `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW` — **reached and not
  performed**.
- **TEST-01..03** — the reconciliation tooling is proven deterministic, proven fail-closed on
  malformed and missing inputs with every arm observed RED first, and proven not to have weakened
  anything that already existed.
- **AUTH-01** — carried here from Phase 15 by developer ruling on 2026-09-10, because it needs
  `demo_0_summary.json` and the report to exist. See D19-18: it is added to this phase's
  requirements line and discharged here.

**Not this phase.** No ruling on the DEMO-0 reconciliation review. No DEMO-1 work. No CLI rewrite,
no runtime-gap correction, no publication of the untracked candidate set, no live run, no external
contact, nothing written to `../ems`. No re-derivation of a closed phase's output — Phases 15, 16
and 17 are consumed, not re-run (D19-17, D19-24).

**Sequencing.** Phase 19 depends on Phases 15, 16, 17 (all closed) **and 18 (not started)**. D19-15
places `demo_0_component_reuse_matrix.json` and `demo_0_runtime_gap_matrix.json` on Phase 18's side
of the line, so that decision must be carried into Phase 18's own discussion. D19-07 makes their
absence a governed stop rather than a partial assembly.

**Expected outcome, stated so it is not mistaken for a target.** Under D19-06 the predicate is § 17's
literal conditions, all of which currently hold, so the expected terminal state is
`DEMO_0_STATUS = READY_FOR_SPECIFICATION` **with 0 of 80 controls demo-eligible** — a complete,
defensible ledger, not a non-empty one. That is a computed result, not a goal. If a measurement
disagrees, the measurement wins and the difference is written down.

</domain>

<decisions>
## Implementation Decisions

### The human-readable report (OUT-02)

- **D19-01: Generated skeleton, authored narrative.** A `demo0_*` module emits all fifteen § 13
  section headers, every table and every number from the JSON artifacts. Authored prose is confined
  to designated narrative blocks that contain no digits. Structural rather than intentional, which
  is this project's pattern. Rejected: fully generated (§§ 13/14/15 — recommended profile, blockers,
  next specifications — are exactly the sections that want judgement); fully authored with a
  free-text claims gate (the weakest enforcement surface available, and the shape CLAUDE.md
  § threat models was written against). — **Reversibility:** costly — the generator owns every
  table and number in fifteen sections; re-homing them later touches the whole report surface.

- **D19-02: Narrative lives in a separate versioned source, merged at build.** Authored blocks live
  in a narrative source keyed by section; the generator merges them with the data-derived skeleton
  and writes the report. The committed report is therefore a **pure build output** and a round-trip
  test can prove it matches a fresh build. Rejected: in-place refresh between sentinel markers (a
  marker lost to an edit silently drops a generated region, and that is hard to make fail closed);
  generate-once-then-hand-maintain (an artifact change strands the report with no mechanical route
  back).

- **D19-03: Per-claim inline citation tokens.** Each quantitative claim carries its source inline —
  a repo-relative artifact path plus a JSON pointer
  (`generated/demo/demo_0_control_support_matrix.json#/validation/DISCOVERED_CONTROL_COUNT`), or the
  exact command. No indirection through a registry; every claim is self-resolving.

- **D19-04: Two named checks, both with RED controls, because they catch different things.**
  1. **Claim-resolution test** — every claim resolves to a live path/pointer whose *current* value
     equals the printed value. RED control: repoint one claim at a stale value, or change an
     artifact without regenerating. Catches drift, not merely absence.
  2. **Numeral-outside-generated-block test** — any digit appearing outside a generated region
     fails. RED control: inject a hand-typed number into a narrative block.

  Neither alone is sufficient: the first never looks where an ungoverned number would be typed; the
  second proves nothing about whether generated numbers are correct.

- **D19-05: § 13 item 13, "recommended demo control profile", is the empty set stated plainly.**
  Followed by the § 7 conditions failing across the population and what each would require. Derived
  from the matrix, not written. Consistent with CTRL-04 ("the count is an output, never a target")
  and § 17 ("do not fabricate missing information to avoid `BLOCKED`"). A nearest-miss ranking of
  controls was offered and **declined** — a ranking is a recommendation an agent would be authoring,
  and it edges toward the target profile CTRL-04 exists to prevent.

### The terminal verdict (OUT-04)

- **D19-06: The READY predicate is § 17's literal conditions and nothing else.**
  `CONTROL_POPULATION = 80_OF_80` plus the five zero counters. `demo_eligible_count` **never gates**
  — 0 of 80 is a reported finding, and § 18's next specifications are precisely what would close it.
  DEMO-0's deliverable is a complete, defensible ledger, not a non-empty one. — **Reversibility:**
  costly — it defines the milestone's terminal state and the shape of the § 17 block every
  downstream reader consumes.

- **D19-07: Inputs-complete is a load-time refusal, not a predicate conjunct.** A missing,
  unparseable, schema-invalid or semantically contradictory required input raises the builder's own
  `...RefusedError` and **writes nothing** — the same shape as `demo0_control_support_matrix`'s
  refusal path and AUTH-03's population gate. The predicate therefore never sees a partial input
  set, which is what reconciles this with D19-06. No artifact exists for a careless reader to cite
  as "the reconciliation".

- **D19-08: The predicate is proven non-inert by mutation kill per conjunct.** Flip each input,
  assert the status or the `BLOCKING_REASON` changes. Every arm observed RED before the predicate is
  believed. Same shape as D17-12 for `generic_cli_demo_ready`; D15-08's "prove by mutation kill,
  never by a count of forms".

- **D19-09: `BLOCKING_REASON` is the first failure under a pinned precedence order.** One ordered
  constant, most-severe first — the D16-12 mechanism. Satisfies § 17's "an *exact* reason" (singular)
  and stays deterministic under TEST-01. The ordering itself is inspectable and testable.

### The five counters and the gate record (OUT-04)

- **D19-10: A three-rung evidence ladder per counter; never a bare 0.** For each of
  `SOURCE_CONTROL_SEMANTICS_CHANGED`, `LIVE_ASSESSMENTS_EXECUTED`, `EXTERNAL_REPOSITORIES_MODIFIED`,
  `PUSHES`, `MERGES`: name an existing enforcing check that would have to fail for it to be nonzero;
  failing that, a command over repository facts with its output cited; failing both, record
  D15-11's `UNRESOLVED`. A counter whose 0 rests on nothing is the exact defect this project has met
  five times — a 0 that reads like a measurement and is really a belief.

- **D19-11: `SOURCE_CONTROL_SEMANTICS_CHANGED` is measured by Phase 17's two existing checks,
  re-run and recorded.** The tracked-closure byte-identity test against the `v2.1` blobs (D17-02),
  and the `--manifest-check` re-run that **D17-03 already schedules for Phase 19 close**. A reported
  `DIFFERENT` is recorded as found, never "fixed". No new mechanism. Rejected: widening to the whole
  tracked `src/` surface (a new exclusion list, and exclusion lists are where fail-open hides) and
  extending to `contracts/` and the Wave 2D registry (risks a DEMO-0 test going red on someone
  else's legitimate change — the hazard D17-03 exists to avoid).

- **D19-12: The no-ruling guard is two independent surfaces, structure and content.**
  1. The gate record's schema is `additionalProperties: false` with **no field a ruling could
     occupy**. Negative control: an added `ruling` key is rejected.
  2. A named test sweeps every string in the artifact for a ruling vocabulary — approved / rejected
     / accepted / ruled / signed-off. Observed RED by injecting one.

  Schema alone is insufficient: nothing stops a ruling being written into an allowed free-text
  field, which is exactly how Phase 1's invented ruling got recorded. Content sweep alone is
  insufficient: a field added later sits outside whatever the sweep enumerates.

- **D19-13: The gate record carries a clearly-labelled prepared recommendation.** The CERT-03
  precedent exactly: `RECOMMENDATION_PREPARED` states only that a recommendation is *prepared*,
  never that one was performed. The human reviewer arrives at the gate with the analysis done. **The
  labelling is load-bearing** — a prepared recommendation sits one careless read away from being
  mistaken for a ruling.

### Artifacts, paths, and the Phase 18 boundary (OUT-01)

- **D19-14: The report goes at the spec's own path.**
  `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md`, creating the directory. OUT-01 permits a
  convention-based deviation, but using the spec path means the `.md` needs no deviation note at
  all, leaving only the `generated/` JSON set to explain.

- **D19-15: Phase 18 emits the reuse and runtime-gap matrices; Phase 19 reads them.**
  `demo_0_component_reuse_matrix.json` and `demo_0_runtime_gap_matrix.json` are REUSE-01 and
  REUSE-02's natural outputs, and the classifying phase owning its artifact and schema is the
  pattern Phases 15/16/17 each followed. Phase 19 validates and consumes. **A backfill-if-absent
  fallback was explicitly rejected** — it would contradict D19-07 and quietly move REUSE-01/02 into
  Phase 19's surface. *This decision constrains Phase 18's own discussion and must be carried into
  it.*

- **D19-16: An artifact-inventory subsection in the report discharges OUT-01's deviation clause.**
  Every file in `generated/demo/` listed with its status — spec-named, or repository-convention
  precursor — the requirement it serves, and the phase that emitted it. Covers the four artifacts the
  spec never names (`demo_0_authority_record.json`,
  `demo_0_execution_path_reconciliation.json`, `demo_0_external_target_criteria.json`,
  `demo_0_evaluator_code_manifest.json`) in one place a reader can check.

- **D19-17: Phase 16's matrix is consumed as-is.** Re-validated against
  `schemas/demo0_control_support_matrix.schema.json`, with its SHA-256 recorded in the summary so
  the report's numbers are pinned to exact input bytes. Phase 19 does not re-derive a closed phase's
  output. Rejected: rebuilding it as part of the determinism proof (expensive, and a divergence
  would put Phase 19 in the position of adjudicating a verified phase).

### The summary and AUTH-01 (OUT-03, AUTH-01)

- **D19-18: AUTH-01 is added to Phase 19's requirements and discharged here.** Both the ROADMAP's
  Phase 19 requirements line and REQUIREMENTS.md's Traceability row are updated to name Phase 19.
  The deferral ruling of 2026-09-10 already routed it here; leaving the ROADMAP silent leaves a live
  requirement with **no owning phase** — the shape that let Phase 13.1 execute with no roadmap entry
  at all. See code_context for the line-ending hazard on those two edits.

- **D19-19: Population is proven by a per-key provenance map, not a sentinel sweep.** Every § 13 key
  records the artifact path plus JSON pointer, or the command, it was derived from. A test asserts
  every key has a resolvable provenance entry whose current value equals the emitted value, and that
  no key resolves to a literal in the builder. **Rationale, and it is decisive:** the spec's own
  template defaults are `""`, `0`, `[]` and `false` — and `0` (machine-ready count), `[]`
  (demo-eligible IDs) and `false` (`generic_cli_demo_ready`) are all *legitimate measured values
  here*. A sentinel sweep structurally cannot tell a measured 0 from an unpopulated one.

- **D19-20: AUTH-01's EMS state is re-measured at build time, both values recorded, divergence
  flagged.** Resolve `../ems`'s current branch, latest tag and dirty-path count; record them
  alongside Phase 15's pinned values; flag any divergence as a finding. D15-04's shape exactly —
  resolve, record, flag; **never refuse**. The summary states what was true at Phase 19 build time
  and what was true when Phase 15 measured, so a reader sees drift rather than inheriting it
  silently. Rejected: refuse-on-divergence (contradicts D15-04 and makes the terminal state hostage
  to an unrelated sibling repository's working tree).

- **D19-21: Summary shape.** The § 13 keys and the § 17 completion block (`DEMO_0_STATUS`,
  `CONTROL_POPULATION`, the five counters, `NEXT_GATE`) as top-level values; per-key provenance and
  input digests under **one clearly-separated namespace key**. A consumer reading the spec's keys
  sees exactly the spec's shape; the evidence sits beside it, not mixed into it.

### The summary's control-ID lists — the partition

*Measured this session from `generated/demo/demo_0_control_support_matrix.json` (see code_context).
This category exists because the nine-state vocabulary does **not** map cleanly onto § 13's three
list keys, and the mapping had to be decided rather than invented by the planner.*

- **D19-30: `human_review_control_ids` is drawn from the § 12 Human Review concept field.**
  `requires_human_review` — **5 controls** measured — not from `machine_support_state`
  (`HUMAN_REVIEW_REQUIRED`, 4 controls). The § 12 field is the one that *means* "this control needs
  human review", which is what a reader of that key will assume. The machine-support value is a
  statement about the machine path.

- **D19-31: `unsupported_for_demo` takes both `UNSUPPORTED` (41) and `AUTHORITY_GAP` (35), via a
  declared state→list mapping.** Neither is usable for the demo. The distinction is **preserved in
  the matrix** — each row's `machine_support_state` and `blocking_reason` — and the report's § 6
  (partial/unsupported controls) carries the 41/35 split. The summary answers "which controls"; the
  matrix answers "why".

- **D19-32: The partition is enforced over a declared *total* mapping from all nine § 6 states,
  tested three ways.** (a) the mapping is total over the nine states, including the six currently at
  0; (b) the emitted lists are exactly the mapping applied to the rows; (c) the lists are pairwise
  disjoint and cover all 80. RED controls: drop a state from the mapping; duplicate an ID across two
  lists. Testing the emitted lists alone was rejected — it says nothing about *why* an ID landed
  where it did, and the gap between a correct declaration and correct behaviour is where this
  project's fail-opens have lived.

- **D19-33: The partition is over TWO lists; the human-review list is cross-cutting.**
  `demo_eligible_control_ids` and `unsupported_for_demo` partition all 80 disjointly from the state
  mapping. `human_review_control_ids` is **explicitly cross-cutting** — a subset of the 80 that may
  overlap either, checked as a subset and stated as such in the report. This is forced by D19-30:
  the 5th human-review control is `AUTHORITY_GAP` by machine state, so a three-way disjoint
  partition is arithmetically impossible. Preserves CTRL-06 exactly — Machine Support and Human
  Review are different concepts and are **not** forced into one ordering. A precedence rule that
  removed the 5 from `unsupported_for_demo` was offered and declined for that reason.

- **D19-34: A `MACHINE_READY` row that is not `demo_eligible` maps to `unsupported_for_demo`.**
  Legitimate under D16-13 (machine conditions met, a non-machine § 7 condition failing), currently
  unreachable at 0. Its row's `blocking_reason` names the failing condition. Refusing it was
  rejected as a false fail-closed on a state the design deliberately allows. The mapping stays total
  over all nine states so a currently-empty state cannot become occupied and land nowhere.

- **D19-35: The Machine Support `HUMAN_REVIEW_REQUIRED` projection (4) is emitted under its own
  key.** Beside the § 12-derived 5, with the report naming the one control that differs and why.
  § 13 permits keys beyond its minimum. The 4-vs-5 discrepancy becomes visible data rather than a
  choice buried in a builder.

### Determinism (TEST-01)

- **D19-22: Equivalence modulo a pinned volatile-field allowlist.** An explicitly-declared set —
  build timestamp, EMS dirty-path count, measured-at stamps — may differ between runs; everything
  else must compare equal. **A second test asserts the allowlist is exactly that set**, so a field
  cannot be quietly added to escape comparison. The allowlist is itself a mitigation and carries its
  own RED control. (Byte-identity was rejected because it would require dropping D19-20's
  re-measurement and the drift detection it exists for.)

- **D19-23: Non-vacuity proven two ways.** Two subprocess builds under different `PYTHONHASHSEED`
  values, compared — exercising real hash randomization; **plus** a deliberately-unsorted branch
  introduced once and the test observed failing against it. Seed variation alone can pass forever
  without ever having been seen to fail; a RED control alone never varies the seed.

- **D19-24: Scope — Phase 19's outputs rebuilt, prior artifacts swept for ordering.** The summary
  and report are rebuilt and compared. Every prior `generated/demo/` artifact gets a cheap
  ordering-invariant check over its already-written bytes. No prior builder is re-run (cost, and
  D19-17's closed-phase boundary).

- **D19-25: One pinned ordering rule, enforced by a walker.** Every array in every Phase 19 output
  is sorted by a declared key (control ID, path, criterion ID), and a test walks the emitted JSON
  asserting each array is sorted under its declared key — so a newly-added collection is covered the
  day it appears, not the day someone remembers to add a case. Per-field ordering tables were
  rejected: a new collection with no table entry is fail-open by omission.

### Fail-closed arms (TEST-02)

- **D19-26: Re-prove against Phase 19's own builder, and audit every cited prior test in writing.**
  All four § 14 arms — malformed registry, missing required source, unknown control ID, unparseable
  catalog — are observed RED against Phase 19's assembler, which is a new input surface. Separately,
  each prior test being cited (the population gate's mutation kills, the matrix's refusal paths) is
  audited for whether it asserts what TEST-02 needs, and **the audit is written down**. Guards the
  project's most-repeated defect: *existence is not sufficiency — T-9-j's check existed, passed, and
  still let three fail-opens through.*

- **D19-27: Refusal arms are per-input × per-defect.** Each required input artifact gets arms for
  missing, unparseable, schema-invalid, and semantically contradictory — each with its own exact
  reason. Tests **absence and emptiness** of every field the decision reads, not just wrong values;
  the standing rule adopted after "never raises ≠ fails closed". An empty-but-parseable artifact is
  the arm that historically slips through.

- **D19-28: Control-ID integrity is membership + coverage + disjointness.** Three checks, three RED
  controls: inject `EMS-CTRL-081`; drop an ID so the 80 are not covered; duplicate an ID across two
  lists. Membership alone says nothing about a control vanishing from the ledger — and with 0
  eligible, the lists a dropped ID would hide in are the ones that matter most. Scoped by D19-33:
  disjointness is asserted over the two partition lists; the human-review list is checked as a
  subset.

- **D19-29: Every RED observation goes in a dedicated phase artifact.** Each arm, the defect
  injected, the command run, and the verbatim failure output — the shape Phases 12 and 13 used for
  their gap-closure rounds. One place a reviewer checks, surviving independently of frozen PLAN.md
  documents. `SECURITY.md`'s `mitigate` rows cite it (CLAUDE.md § threat models).

### Baseline and budget (TEST-03)

- **D19-36: Baseline comparison = passed ≥ 1305 AND every failure inside the recorded accepted
  residual.** Suite size must not shrink below the v2.1 close baseline (1305 passed, 0 failed, per
  `13.1-02-SUMMARY.md`), and the failure set must be a subset of the explicitly-named accepted
  residual. Any failure outside it is investigated and recorded as a finding, **never absorbed** —
  PROJECT.md's own Key Decision from Phase 17, applied as the gate rather than as a habit. Rejected:
  a strict 0-failed reading (reopens the developer's D2 acceptance of the two permanently-red tests
  and imports v2.1 debt this milestone excludes) and re-basing onto Phase 17's 1936/3 (ratchets the
  criterion the wrong way).

- **D19-37: Phase 17's third failure is an environment precondition, not a residual member.** The
  qualifying run is performed only after confirming no stray `.pytest-temp-*` directories and zero
  concurrent python processes, **both recorded with their check commands**. It was an artefact of
  run conditions, not a property of the suite. The accepted residual stays at exactly its two named
  node IDs. Fixing the sweep was rejected: it would mean widening a credential sweep's allowlist to
  quiet a failure, named in PROJECT.md as precisely the pattern deliberately not taken.

- **D19-38: Exactly one full-suite run, at the phase gate, plus per-file discipline.** Phase 17's
  pattern. Per-file runs during development, and **always every `tests/test_demo0_*.py`** after
  adding a module — the only thing that caught Phase 16's discovery-token regression.

- **D19-39: "No existing test relaxed or deleted" is proven two ways.** Node-ID survival — collect
  node IDs at the `v2.1` baseline and assert every one still collects (a deleted or renamed test
  fails immediately) — **plus** a git diff over `tests/` showing additions only, any modification to
  an existing test file requiring a recorded justification. Node-ID survival alone misses an
  assertion gutted behind a surviving ID; the diff alone would need an exception list for
  legitimate strengthening (Phase 13.1 strengthened seven tests under authorisation), and exception
  lists are where fail-open hides.

### Claude's Discretion

- **Module split** — one Phase 19 module producing both the summary and the report, or a
  summary-builder and a report-generator as separate modules. Either is consistent with the
  `demo0_*` precedent.
- **Exact key names and token vocabularies**, within D19-21's shape and D19-32's declared mapping.
- **The provenance namespace key name** (D19-21) and the claim-citation token format (D19-03).
- **Schema placement and file names under `schemas/`**, following the `demo0_authority_record`
  precedent.
- **The narrative source file's format and location** (D19-02).
- **The exact ranking inside D19-09's precedence constant** — that it is a single pinned, ordered
  constant is decided; its ordering is the planner's.
- **Whether the state→list mapping (D19-32) lives in data or in Python source** — subject to the
  discovery-token hazard in code_context.
- **Whether the report's `docs/demo/` directory carries anything besides the report.**

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Normative — the governing specification

- `DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md` (repository
  root), `EMS-HAYES-DEMO-0-SPEC-1.0.0`. The sections this phase rests on:
  - § 13 (lines 315–388) — the five output paths, the fifteen report sections, the
    `demo_0_control_support_matrix.json` validation block, and the `demo_0_summary.json` key set
    with its template defaults ("Populate actual values from the repositories")
  - § 14 (lines 392–410) — the required validations, and "Do not change existing evaluator semantics
    merely to make DEMO-0 tests pass"
  - § 15 (lines 414–436) — prohibited actions
  - § 16 (lines 440–454) — worktree safety
  - § 17 (lines 458–481) — the completion states, the five counters, and "Do not fabricate missing
    information to avoid `BLOCKED`"
  - § 18 (lines 485–503) — `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW` and the nine next
    specifications
  - § 6 / § 7 / § 12 — for the nine-state vocabulary, the ten eligibility conditions, and the seven
    lifecycle concepts D19-30..D19-35 depend on
- `.planning/REQUIREMENTS.md` — OUT-01..04, TEST-01..03 in full, **AUTH-01** (and its Traceability
  row recording the 2026-09-10 deferral to Phase 19), and the Out of Scope list.

### Planning — this milestone

- `.planning/ROADMAP.md` § "Phase 19: Outputs, Tooling Guarantees & the Terminal Gate" — the five
  success criteria, including SC5's named v2.1 baseline.
- `.planning/PROJECT.md` — the EMS authority binding at `62a8955dc2`, the two stated assumptions and
  their 2026-09-11 amendments, and the Key Decisions table. Four rows bear directly on this phase:
  "A new full-suite failure is recorded as a finding, never smoothed into the accepted residual";
  "An unsatisfiable success criterion is substituted openly"; "A re-check command may be
  deliberately excluded from the permanent suite"; "A stale verification is refreshed by re-running
  the verifier" and its narrowing.
- `.planning/phases/17-execution-path-external-target-reconciliation/17-CONTEXT.md` — D17-01..D17-17.
  **D17-03 is binding on this phase**: the `--manifest-check` is re-run at Phase 19 close and its
  result recorded. D17-09/D17-12 supply `generic_cli_demo_ready`; D17-15 supplies
  `external_target_class`.
- `.planning/phases/16-control-support-matrix/16-CONTEXT.md` — D16-01..D16-15. Especially D16-08
  (the ten § 7 conditions), D16-12 (the pinned precedence constant D19-09 mirrors), D16-13
  (`MACHINE_READY`'s definition, which D19-34 turns on), D16-14 (`HUMAN_REVIEW_REQUIRED` as a
  Machine Support value), D16-15 (the seven § 12 fields with pairwise-disjoint vocabularies, which
  D19-30 and D19-33 preserve).
- `.planning/phases/15-authority-resolution-discovery/15-CONTEXT.md` — D15-01..D15-19. Especially
  D15-04 (resolve, record, flag — never refuse, which D19-20 applies), D15-08 (mutation kill),
  D15-11 (`UNRESOLVED`, which D19-10 applies), D15-12 (`demo0_*` modules auto-enrolled in the
  enforced-claim and line-length gates), D15-13 (standalone precursor artifact).
- `.planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md` — the discovery
  signatures a new module must not perturb.
- `.planning/phases/13.1-anchor-durability/13.1-02-SUMMARY.md` — the v2.1 close baseline D19-36
  compares against: **1305 passed, 0 failed, 412.12s**.
- `.planning/phases/17-execution-path-external-target-reconciliation/17-06-SUMMARY.md` — the most
  recent full-suite measurement (**3 failed, 1936 passed, 706.00s**) and the investigation of the
  third failure that D19-37 rests on.
- `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md` § *Task 2 — Checkpoint
  Status* — **read in full before touching; never re-rule, never re-verify, never rewrite.**

### Explicitly non-normative — never cite as evidence

- `EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` — planning context
  only, non-normative by its own Part 04. REUSE-02 exists to forbid citing its conclusions.

### Project constraints — binding on every task

- `CLAUDE.md`:
  - **Threat models** — every `mitigate` row names the executable check that enforces it, or carries
    `accept` with a rationale. A gate the plan describes but does not create must be created by a
    task in that same plan.
  - **Human checkpoints** — never satisfied by agent-authored text, never auto-approvable regardless
    of `workflow.auto_advance`, a partial ruling closes only the part ruled on. **If a checkpoint has
    not been performed, the correct record is that it has not been performed.**
  - **Never re-open a genuinely-performed checkpoint** (severity: blocking) — the converse rule.
  - **Interpreter binding** — `./.venv/Scripts/python.exe`, never bare `python` (T-1-28). The GSD
    workflow's own default build/test sniff emits bare `python`; substitute it every time.
  - **Protected worktree** — no `clean` / `reset` / `stash` / `checkout --`, no `ruff check --fix`,
    no repo-wide `ruff check src tests`. Lint only the files the current task edits (T-1-11).
  - **Code-review git-diff fallback** — scope explicitly; do not accept the fallback's file list.
  - **Bash cwd persistence** — use absolute paths in verification commands.
  - **Scope** — no live run, live evidence acquisition, result persistence, GitHub App use, workflow
    dispatch, push, merge, or binding activation is authorized in any phase of this milestone.

### Phase 15/16/17 outputs this phase consumes

- `generated/demo/demo_0_authority_record.json` — component inventory and classified source ledger;
  AUTH-01's Phase 15 pinned values (D19-20).
- `generated/demo/demo_0_control_support_matrix.json` — 80 rows, `derived_counts`, `validation`;
  consumed as-is with a recorded digest (D19-17).
- `generated/demo/demo_0_execution_path_reconciliation.json` — `generic_cli_demo_ready`, the six § 8
  answers, the ordered minimum gap; report § 9.
- `generated/demo/demo_0_external_target_criteria.json` — the eight criteria, `candidates: []`,
  `external_target_class: BLOCKED`; report § 12.
- `generated/demo/demo_0_evaluator_code_manifest.json` — the D17-03 manifest re-checked at Phase 19
  close (D19-11).
- `schemas/demo0_{authority_record,control_support_matrix,execution_path_reconciliation,external_target_criteria}.schema.json`
  and their negative-control test files — the schema-with-negative-controls precedent.
- `src/hayes_verify/demo0_git_reader.py` — the only sanctioned `subprocess` route, with its verb
  allowlist (no `fetch` / `clone` / `ls-remote` / `pull` / `push`). D19-20's EMS re-measurement goes
  through it.
- `src/hayes_verify/demo0_source_classifier.py` — every cited path's publication classification.
- `src/hayes_verify/demo0_component_discovery.py` — the discovery signatures a new module must not
  perturb.
- `tests/aa4_suite_netblock.py` — the socket-blocking plugin; **must be passed explicitly** as
  `-p tests.aa4_suite_netblock`, it is not installed under the baseline test command.

</canonical_refs>

<code_context>
## Existing Code Insights

### Measurements taken during this discussion (2026-09-12). Use these; don't re-derive them blindly.

Read from `generated/demo/demo_0_control_support_matrix.json` with
`./.venv/Scripts/python.exe`, 80 rows:

| Field | Distribution |
|---|---|
| `machine_support_state` | `UNSUPPORTED` 41 · `AUTHORITY_GAP` 35 · `HUMAN_REVIEW_REQUIRED` 4 |
| `machine_support_state` at 0 | `EVALUATOR_GAP`, `COLLECTOR_GAP`, `RUNTIME_ROUTE_GAP`, `DETECTOR_QUALITY_GAP`, `PARTIAL`, `MACHINE_READY` |
| `demo_eligible` | `false` × 80 |
| `requires_human_review` (§ 12) | `HUMAN_REVIEW_REQUIRED` **5** · `HUMAN_REVIEW_REQUIREMENT_UNDETERMINED` 75 |
| the 4-vs-5 overlap | the 4 machine-state rows, **plus one `AUTHORITY_GAP` row** |
| `requires_runtime_evidence` | `RUNTIME_EVIDENCE_UNDETERMINED` × 80 |
| `evidence_sufficiency_state` | `EVIDENCE_REQUIREMENT_DEFINED` 66 · `EVIDENCE_REQUIREMENT_CONFLICTED` 14 |
| `machine_result_state` | `MACHINE_RESULT_NOT_PRODUCED_NO_RUN` × 80 |
| `final_acceptance_state` | `FINAL_ACCEPTANCE_NOT_PERFORMED_NO_RUN` × 80 |
| `evidence_promotion_state` | `EVIDENCE_PROMOTION_NOT_PERFORMED_NO_RUN` × 80 |
| `applicability_classification` | `APPLICABILITY_UNRESOLVED` × 80 |
| `derived_counts` | `demo_eligible_count: 0`, `machine_ready_count: 0`, `demo_eligible_control_ids: []` |
| matrix top-level keys | `schema_version`, `hayes_verify_commit`, `ems_commit`, `authority_record_path`, `published_source_ledger`, `published_rules_files`, `registry_header_findings`, `lifecycle_concept_fields`, `validation`, `derived_counts`, `rows`, `candidate_source_ledger`, `candidate_delta_summary` |
| matrix size | 2.7 MB |
| `generated/demo/` contents | 5 JSON artifacts; `docs/demo/` does **not** exist |
| existing `demo0_*` modules | 8 under `src/hayes_verify/`; 17 `tests/test_demo0_*.py` files |
| v2.1 close baseline | 1305 passed, 0 failed, 412.12s |
| most recent full suite | 3 failed, 1936 passed, 706.00s (Phase 17 gate) |

### Reusable Assets

- **`demo0_authority_record.py` / `demo0_external_target_criteria.py`** — the `argparse` `main(argv)`
  + `build_*` + `write_*` + `_semantic_contradictions` shape every Phase 19 builder should follow.
  `demo0_external_target_criteria.py` at 600 lines is the closest-sized analog.
- **`demo0_external_target_criteria.name_confinement_violations` / `_walk_json_strings`** — an
  existing recursive walk over every string in an emitted artifact. D19-12's ruling-vocabulary sweep
  and D19-25's ordering walker are both the same shape.
- **`demo0_execution_path_reconciliation.check_evaluator_code_manifest` / `compare_manifest_to_tree`**
  — the named `--manifest-check` command D19-11 re-runs at Phase 19 close.
- **`demo0_git_reader.resolve_branch` / `resolve_latest_tag` / `resolve_dirty_paths` /
  `resolve_repository_identity`** — exactly the four AUTH-01 needs for D19-20, already built and
  allowlisted.
- **`demo0_control_support_matrix.ControlSupportMatrixRefusedError`** — the refusal-class precedent
  D19-07's load-time refusal copies.
- **`tests/test_demo0_*_mutation_kills.py`** (population gate, matrix, execution path) — the
  mutation-kill file naming and structure D19-08 and D19-32 follow.
- **`schemas/demo0_*.schema.json` + `tests/test_demo0_*_schema.py`** — schema with a negative
  control per structural constraint; D19-12's `additionalProperties: false` guard goes here.

### Established Patterns

- **Observed RED first.** Binding on D19-04 (both checks), D19-08, D19-12 (both surfaces), D19-22
  (the allowlist), D19-23, D19-26, D19-27, D19-28, D19-32.
- **Prove by mutation kill, never by a count of forms** (D15-08) — most important where live data
  never exercises an arm. Today's data exercises *none* of D19-34's six empty states, and never
  produces a non-empty `demo_eligible_control_ids`.
- **Derived, never written** (CTRL-04, D17-12) — `DEMO_0_STATUS`, every counter, every list, and
  every number in the report.
- **Where two documents disagree, write the reconciliation down.** In this phase: § 13's "four
  artifacts" naming five paths (D19-16); the spec's template defaults colliding with legitimate
  measured values (D19-19); the 4-vs-5 human-review discrepancy (D19-35); OUT-01's `docs/demo/` path
  against a repository with no `docs/demo/` (D19-14).
- **An unsatisfiable criterion is substituted openly, never claimed satisfied and never marked
  failed** (PROJECT.md Key Decisions; Phase 17's EXEC-02). If any Phase 19 criterion turns out
  unsatisfiable, that is the route — routed to a human adequacy ruling, not resolved by an agent.

### Integration Points and hazards

- **Discovery-token hazard.** Phase 15's `demo0_component_discovery.py` matches source-code
  signatures across `src/`: the `applicability_state` token (component 3), `main()` via
  `pyproject.toml` (1), a `run_evaluation` import in `cli.py` (2), `EvaluatorRegistry` (4),
  `collect_repository_evidence` (6). A Phase 19 module that names these tokens can silently
  reclassify an AUTH-04 component — exactly what Phase 16's `applicability_state` field did. Keeping
  cited identifiers in **data rather than Python source** is one option (bears on D19-32's mapping
  placement). Any fix goes on the Phase 19 side, never in Phase 15's closed module. Guard precedent:
  `test_matrix_module_does_not_perturb_phase_fifteen_component_discovery`. **Run every
  `tests/test_demo0_*.py` after adding a module.**
- **New `demo0_*` modules are auto-enrolled** in the enforced-claim gate (D15-12) and the
  line-length regression gate. A ruff-clean long string literal still goes red in
  `tests/test_lint_line_length_regression.py` — that gate pins an exact E501 carve-out set, so run
  it after lint, not just `ruff check`.
- **`pytest` uses a fixed `--basetemp`; concurrent runs delete each other's live `tmp_path`.**
  Confirm zero running python processes before the D19-38 gate run — this is the same check D19-37
  records as a precondition.
- **Never judge pass/fail from a piped pytest command's exit code** — `| tail` reports tail's exit
  status, and has reported 0 on a `2 failed` regression gate.
- **D19-18 edits `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md`.** Both carry mixed line
  endings; the `Edit` tool has silently normalised unrelated CRLF lines to LF in this repository, and
  `awk`/`sed`/`cmp`/`git diff` strip CRs and cannot see it. Compare raw bytes in Python before and
  after. Do not use `roadmap.update-plan-progress` (7/7 calls injected a bare LF). Prefer a hand
  edit with a byte-level before/after check.
- **Commit with explicit `--files` paths only.** An argument-less `--files` has swept other phases'
  untracked files into history; audit `git show --name-status` after each commit.
- **`generated/demo/` and `docs/demo/`** are the only output homes. `docs/demo/` must be created.
- **Nothing in `../ems` is written, staged, or configured** — D19-20 reads it through
  `demo0_git_reader`'s allowlist only.

</code_context>

<specifics>
## Specific Ideas

- **`READY_FOR_SPECIFICATION` with zero eligible controls is the expected terminal state, and it is
  a result.** The developer chose the strict reading at every fork in Phases 15, 16 and 17, and
  chose the *literal* reading here: § 17's READY arm names a complete population and five zero
  counters, not a non-empty demo profile. The ledger's value is that every one of the 80 rows names
  exactly what is missing and cites where. Do not tune anything toward a non-zero count, and do not
  round a zero profile down to `BLOCKED` either — § 17's "do not fabricate" cuts in both directions.

- **The partition problem is the phase's sharpest technical decision and it was decided from
  measurement, not from the spec's prose.** § 13's three list keys imply a partition the nine-state
  vocabulary cannot supply once the § 12 Human Review field is the source (D19-30). The resolution
  — two partition lists plus one explicitly cross-cutting list (D19-33) — preserves CTRL-06 rather
  than quietly collapsing two concepts to make the arithmetic work. The report must **state** that
  the human-review list is cross-cutting, or a reader will try to add three numbers to 80.

- **Two checks that look redundant are not.** D19-04 and D19-12 each pair a structural check with a
  content check, because in this project's history the structural one has repeatedly been satisfied
  while the thing it was supposed to prevent happened in free text. That is the Phase 1 lesson and
  the Phase 9 lesson in one.

- **The gate is the point of the milestone.** Everything else is inputs to a human judgement that
  this phase reaches and does not make. A prepared recommendation is welcome; a ruling is not, and
  the absence of a ruling is the correct record.

</specifics>

<deferred>
## Deferred Ideas

Nothing raised in discussion strayed outside phase scope. Three options were **offered and
declined**, recorded so the planner does not resurrect them:

- **A nearest-miss ranking of controls** (D19-05) — declined: a ranking is a recommendation an agent
  would be authoring, and it edges toward the target profile CTRL-04 exists to prevent.
- **A fourth summary list for machine-ready-but-ineligible controls** (D19-34) — declined: empty
  today, and creating a key for a currently-unreachable state is the same move as the ranking.
- **Closing the two permanently-red tests to reach a literal 0-failed baseline** (D19-36) —
  declined: they are red under the developer's explicit D2 acceptance, and reopening that imports
  v2.1 debt this milestone's scope excludes.

Standing exclusions that bear directly on this phase, restated so the planner does not drift:

- **Ruling on the DEMO-0 reconciliation review** — the gate is reached and not performed. DEMO-1 and
  everything after it sit behind it.
- **Closing the integration gap, correcting any runtime gap, or publishing the untracked candidate
  set** — DEMO-2+ work and separate authorized acts.
- **Sweeping v2.1's carried debt** — the two permanently red tests, Phase 11's unevidenced
  `nyquist_compliant: false`, the `T-<phase>-<n>` ID collisions, and the incomplete `14-UAT.md`.
  Recorded in STATE.md § Deferred Items and left there.

**Carried into Phase 18's discussion, not deferred:** D19-15 places
`demo_0_component_reuse_matrix.json` and `demo_0_runtime_gap_matrix.json` on Phase 18's side of the
boundary, with their own schemas. Phase 18's context gathering should start from that.

</deferred>

---

*Phase: 19-Outputs, Tooling Guarantees & the Terminal Gate*
*Context gathered: 2026-09-12*
