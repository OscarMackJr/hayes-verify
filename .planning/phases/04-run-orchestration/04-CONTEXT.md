# Phase 4: Run Orchestration - Context

**Gathered:** 2026-08-29
**Status:** Ready for planning

> **Provenance of these decisions, stated plainly.** All sixteen decisions below were presented as
> Claude's recommendation and the developer selected the recommended option in each case. Unlike
> Phase 3's first pass — where the whole set was adopted under one blanket "go with recommended"
> instruction — each was presented and answered individually, with the measurement behind it stated
> before the question. That is a stronger provenance, but it is not a human ruling on any of them,
> and no decision here should be cited as one. The single genuine human ruling this phase asks for
> is D4-15's checkpoint, which has **not** been performed.

<domain>
## Phase Boundary

A single module family rooted at `aa4_run_orchestration.py` that seals a complete,
schema-conformant `EXECUTION_BLOCKED` run record: coverage/execution state kept structurally
distinct from assessment result status, the authorization identifier / window / consumed flag
attached, no aggregate `PASS` able to hide an `UNRESOLVED` or `EXECUTION_BLOCKED` underlying
result, reuse of the expired `AA4-BLUTO-ONE-RUN-002` refused with expiry named, and an auditable
trail naming the gate and the unmet prerequisite at every gate stop.

Requirements: ORCH-01 … ORCH-06.

**Four decisive scouting findings that shaped this phase.**

1. **`EXECUTION_BLOCKED` and `UNRESOLVED` exist nowhere in code, schemas, or contracts.** Measured
   by repository-wide grep across `*.py`, `*.json`, and `*.md`: every hit is narrative —
   `handoff.md:93`, `state_update.md:44`, `state_update.md:55`, plus this milestone's own planning
   files. `contracts/registry/evaluation_status_vocabulary.json` enumerates
   `result_states: [NOT_EVALUATED, PASS, WARNING, FAIL, NOT_APPLICABLE]` — neither word appears.
   This is the third occurrence of the pattern that preceded Phase 2 (the target tuple) and Phase 3
   (the authorization), and it is resolved the same way: see D4-05.

2. **The frozen Wave 2D layer already separates the two states ORCH-02 asks about — and is
   sha256-pinned against widening.** `contracts/schemas/wave2d_evaluation_result.schema.json`
   carries `evaluation_state` (`COMPLETE`/`BLOCKED`) and `evidence_state` distinct from
   `result_state`. But its `result_state` enum is `[PASS, WARNING, FAIL]`, structurally unable to
   express a blocked run, which is the same trap D3-16 named. And `contracts/contract_freeze.json`
   pins `status_vocabulary` and all four schemas by sha256, so widening either is closed off — Gate
   B-2 (`scripts/validate_contract_bundle.py --root .`) would fail. Phase 4 must own its run-state
   vocabulary and reach the frozen layer read-only.

3. **`evidence/` is a clean root; `generated/` is not.** Measured: `git ls-files generated/` returns
   **18 tracked files**, three of them currently-modified Wave 2D paths
   (`generated/wave2d/evaluator-expansion/priority2_remaining_*.json`) that `REQUIREMENTS.md` marks
   "preserved untouched." `git ls-files evidence/` returns **zero**, and `evidence/` does not exist
   on disk. Both are gitignored (`.gitignore:11,12`). This measurement reversed the obvious choice
   of the existing `generated/aa4/` convention — see D4-02.

4. **No launcher or runtime envelope fixtures exist.** `tests/fixtures/` holds exactly two
   directories: `aa4_evidence/` (six authorization fixtures under the `FIXTURE-NOT-A-GRANT-` prefix,
   two evidence records) and `aa4_purity/` (eight violators plus a clean control). Phase 4's
   underlying-result mapping (D4-06) consumes governed envelopes from all three upstream modules,
   and **it must author those fixtures itself.** This is real work the planner must budget for, not
   a reuse.

**Phase 4's `src/` surface is additive-only.** No existing `src/` file is modified. The only
shared-schema edit is the `checks[].check` enum widening in
`schemas/aa4_governed_result.schema.json` (13 → N), which D3-17's precedent requires to land in the
phase's **first** plan, before any module emits a record.

**Not this phase:** suite-wide test invariants (Phase 5, TEST-01…04); the D8 implementation review
and corrected readiness (Phase 6, GATE-01…05); the cross-stream result vocabulary and any
convergence-layer work (`state_update.md:44` roadmap items 2–9 — v2, PORT-01…04); a live run,
live evidence, or a real authorization of any kind.

</domain>

<decisions>
## Implementation Decisions

*Decision IDs continue the `D2-NN`/`D3-NN` convention as `D4-NN`. Note: the automated
decision-coverage gate does not detect phase-prefixed IDs — only the plan-checker verifies them
(carried forward from 03-CONTEXT.md).*

### What "persist" means (ORCH-01)

- **D4-01: The write capability lives in a separate impure module behind a seam — the D3-20 shape,
  third time.** Pure `src/hayes_verify/aa4_run_orchestration.py` builds and validates the sealed
  record and holds **no** write capability; an impure `aa4_run_record_sink.py` owns the write,
  reached only through a `RunRecordSink` Protocol. Tests inject a `tmp_path` sink and assert bytes
  actually landed on disk. This keeps ORCH-01 genuinely about persistence rather than reinterpreting
  its verb, while import closure still proves the decision module cannot write.
  `tests/fixtures/aa4_purity/violator_file_write.py` already exists as a violator control, so the
  purity gate discriminates on exactly this capability today — it does not need building.
  *Considered and rejected:* a seam with no shipped implementation (ORCH-01's "persists" would then
  be carried entirely by test-owned code); pure construction with no sink at all (reinterprets the
  requirement's verb, which Phase 6's review would have to defend).

- **D4-02: The sink's default root is `evidence/aa4_runs/`, bounded by a path-containment guard.**
  Driven by measurement, not convention: `generated/` carries 18 tracked files including three
  modified Wave 2D paths, so a sink rooted there sits one path-join bug away from T-1-11's protected
  surface. `evidence/` is gitignored, absent, and carries zero tracked files. The guard mirrors
  `aa4_fixture_evidence_provider.py`'s `_require_in_fixture_dir`, including the traversal-payload
  negative controls Phase 3 shipped (`test_schema_path_outside_the_frozen_bundle_is_refused`'s
  parametrized form). Sealed records are gitignored by construction and therefore never enter Git
  history.

- **D4-03: One committed golden sealed record, byte-compared, with the seal fully deterministic.**
  `run_id` is derived rather than random, every instant comes from the injected clock, and one fixed
  serializer is used (`sort_keys=True`, the determinism shape 03-04 already established for
  `evidence_id`). A committed `tests/fixtures/aa4_runs/` golden record is byte-compared against what
  the module produces from the committed `schemas/aa4_one_run_authorization.json`. **This is the
  D3-03 property carried into Phase 4:** the milestone's central claim stops being prose and becomes
  a file plus a command Phase 6 can cite. Non-vacuity is intrinsic — perturb any seam and the
  comparison fails.
  *Consequence the planner must carry:* determinism is a hard constraint on every field of the
  record, not a nice-to-have. Any non-derived value (a uuid, a wall-clock read, an unsorted set
  iteration) breaks the golden test, and the correct response is to make the value derived, never to
  weaken the comparison.

- **D4-04: Build and validate first, then write. A sink failure is a named tier-1 governed stop.**
  The record is constructed and schema-validated before the sink is ever called, so a write failure
  can never yield a partial or half-written record. A failed write reports its own could-not-verify
  code (D-11 shape, mirroring Phase 3's `EVIDENCE_*_PROVIDER_UNAVAILABLE` family) in the envelope,
  and the complete record is still returned in-memory — the seal attempt stays auditable even when
  persistence did not happen.
  *Considered and rejected:* letting the sink raise (D-05's "no governance condition raises" would
  then have a hole at precisely ORCH-01's verb); fire-and-forget (an envelope reporting a sealed run
  when nothing was written is the silent default this project's core value forbids).

### Where `EXECUTION_BLOCKED` comes from (ORCH-01, ORCH-04, ORCH-05)

- **D4-05: AA4 owns its run-state vocabulary as D-16 frozen constants, pinned by the new
  sealed-record schema's enums, plus a named test mapping every AA4 run state onto a value that
  actually exists in the frozen Wave 2D vocabulary.** Nothing frozen is touched — the mapping test
  reads `contracts/registry/evaluation_status_vocabulary.json` and asserts membership, so Gate B-2
  stays green. The requirement's own word (`EXECUTION_BLOCKED`) appears in the code that claims it;
  EMS's vocabulary stays authoritative; and the compatibility claim Phase 6 will want to make becomes
  an executable check rather than prose.
  *Considered and rejected:* module-owned constants with no mapping (the relationship to EMS's
  `BLOCKED`/`NOT_EVALUATED` would be asserted nowhere, leaving Phase 6 to claim compatibility with
  nothing behind it); expressing blocked runs purely as `evaluation_state: BLOCKED` +
  `result_state: NOT_EVALUATED` (semantically clean and uses only frozen terms, but the literal
  `EXECUTION_BLOCKED` would then have no referent in the code ROADMAP criterion 1 describes).
  *Explicitly out of scope:* publishing the canonical **cross-stream** vocabulary
  (`PASS/FAIL/UNRESOLVED/EXECUTION_BLOCKED/NOT_APPLICABLE`). `state_update.md:44` lists that as
  convergence-layer work — PORT-01…04, deferred to v2.

- **D4-06: Underlying results are the three upstream governed envelopes, arriving through a
  zero-argument seam, and D-11's two tiers are what distinguishes `UNRESOLVED` from `FAIL`.**
  Orchestration never calls `aa4_github_app_launcher`, `aa4_live_runtime`, or `aa4_real_evidence`
  and never supplies their seams; their envelopes arrive as already-read data through a Protocol
  (D-04 / D3-18). The mapping:
  - any tier-1 could-not-verify reason present → `UNRESOLVED`
  - tier-2 verified-failure reasons only → `FAIL`
  - `BLOCKED` with neither classification resolvable → `EXECUTION_BLOCKED`
  - `READY_STATIC` with every check `PASS` → `PASS`

  **Why this is the strong choice:** the tier-1/tier-2 boundary is not invented here. All three
  upstream modules already encode it (`aa4_real_evidence.py:61-92` and its
  `PRIMARY_REASON_PRECEDENCE` at `:94`) and already test it. `UNRESOLVED` maps onto a distinction
  the codebase has been enforcing since Phase 1's D-11, rather than onto a new one.
  *Consequence:* Phase 4 must author governed-envelope fixtures for all three upstream modules —
  none exist (finding 4). A malformed or missing upstream envelope is itself a tier-1 stop; its
  exact code is Claude's discretion under D-16.

- **D4-07: The required set is exactly three (launcher, runtime, evidence), frozen and not
  caller-settable.** Hard-coded as a frozen constant and pinned by a test so the set cannot be
  narrowed. "Required" describes the AA4 model rather than filtering it, so no bypass exists —
  there is no switch to flip. Same discipline as 01-02's ruling that `mode` be a schema `const`
  rather than a function parameter: a caller-settable value implies the shape of a live code path
  even when unimplemented.
  *Considered and rejected:* deriving requiredness from EMS applicability (principled, and
  `AUTHORITY.md` does put applicability outside Hayes Verify's control — but it builds machinery for
  a distinction AA4 has no instance of, since this milestone assesses exactly one control);
  requiredness as a per-result field through the seam (hands whoever supplies the seam a lever that
  converts an `EXECUTION_BLOCKED` result into a non-blocking one — precisely the hole ORCH-04 exists
  to close).

- **D4-08: Orchestration evaluates the authorization itself, under its own reason codes, importing
  the shared helper rather than reimplementing it.** It reads the authorization through its own seam
  regardless — ORCH-03 requires the id, window, and consumed flag on the sealed record — so it
  evaluates too, emitting `ORCH_AUTHORIZATION_EXPIRED` and a **distinct**
  `ORCH_AUTHORIZATION_ALREADY_CONSUMED`. `normalize_utc_instant`
  (`aa4_real_evidence.py:337`, already public and non-underscored) is **imported, never
  reimplemented** — the same rule that governs `assert_pure` (D3-24, F-1). ORCH-05's fixture test
  then exercises Phase 4's code rather than Phase 3's.
  **Note for the planner:** the committed 002 record is `status: "expired"` with `consumed: false`,
  so expiry and consumed-reuse are *different* fixtures. The consumed-reuse path needs its own
  synthetic authorization under the `FIXTURE-NOT-A-GRANT-` prefix; the committed record cannot
  exercise it. ROADMAP criterion 5 requires **expiry** named as the block reason for 002.
  *Considered and rejected:* inheriting the evidence envelope's verdict (ORCH-05's test would prove
  Phase 3's module, and a run sealed without an evidence envelope would carry no authorization gate
  at all); evaluating both with a they-never-disagree test (catches drift directly, but needs a
  defined governed stop for the disagreement case, which is new code for a condition that only
  exists because the design created it).

### The sealed record's shape (ORCH-01, ORCH-02, ORCH-03, ORCH-06)

- **D4-09: Two artifacts. The envelope carries a digest reference, not the record body.**
  `seal_blocked_run()` returns the D-15 governed envelope like all four modules do; the sealed
  record is a separate object validated against its own
  `schemas/aa4_sealed_run_record.schema.json` with `additionalProperties: false` at **its** root.
  The envelope's `detail` carries the `run_id` and the record's sha256 — so a reviewer can verify
  the envelope describes the exact bytes in `evidence/aa4_runs/`. D-15 stays intact and the record
  is independently validatable.
  *Considered and rejected:* nesting the record in `detail` (which is an unconstrained
  `{"type": "object"}`, so it *would* validate — but ORCH-01's "schema-conformant" would then be
  checked by reaching inside `detail`, where the envelope's `additionalProperties: false` offers no
  protection and a dropped field is invisible); returning the record instead of an envelope (breaks
  D-15, a stated cross-phase invariant Phase 6 reads all four modules against).

- **D4-10: ORCH-02 is enforced twice — disjoint schema enums *and* field-disjoint frozen types.**
  Two required fields in the sealed-record schema whose enums are pinned disjoint by a named test
  asserting zero overlap (non-vacuous by construction: a shared member fails it), **plus** 02-03's
  field-disjoint frozen types in the pure module so no code path can read one for the other or
  silently substitute. ROADMAP criterion 2's "structurally distinct" is the same shape as Phase 2's
  criterion 2 "never conflated," which 02-03 answered with exactly this construct — reuse it rather
  than invent a third variant.
  *Considered and rejected:* schema-only (inside the module both values are just strings, so nothing
  stops an assignment into the wrong slot unless the value happens to fall outside the enum);
  separation evident from the schema with no assertion (a mitigation described rather than enforced
  — the shape `CLAUDE.md` names directly).

- **D4-11: ORCH-06's trail is an ordered `gate_trail` array in the sealed record, with a
  `NOT_REACHED` outcome.** One entry per gate, **always all of them**, each naming the gate, its
  outcome (`ENTERED` / `PASSED` / `STOPPED` / `NOT_REACHED`) and, on a stop, the unmet prerequisite.
  Completeness over brevity per D-07/D-17: the record is written for the D8 reviewer, and in a
  blocked run the gates that were never reached are the most informative entries.
  **Why not reuse `checks[]`:** its `verdict` enum is `PASS`/`FAIL` only, and D3-04 **considered and
  explicitly rejected** widening it — routing "never reached" through the reason code
  `EVIDENCE_ACQUISITION_NOT_ATTEMPTED` instead. A `gate_trail` lets ordering and not-reached both be
  expressible without repeating that compromise or making a cross-phase schema change.
  *Also rejected:* a separate trail log beside the record (splits one run's evidence across two
  files with nothing binding them, and ORCH-01's "complete record" would not be complete on its own).

- **D4-12: A `RecordValidator` seam the pure module calls before the sink — WR-04's answer.**
  Validation is an injected callable that returns a verdict dict and never raises, implemented in an
  impure module that loads `schemas/aa4_sealed_run_record.schema.json` through
  `aa4_evidence_contract.py`'s existing loader pattern. This resolves the tension D4-04 creates: the
  pure module cannot validate (`jsonschema` is outside `ALLOWED_IMPORTS`, measured in Phase 3), but
  it must own the build → validate → write ordering. A schema-invalid record is a named tier-1 stop
  and is **not** written. A D3-27-style freeze-pin test proves the loaded schema is the committed
  one rather than a local copy.
  *Considered and rejected:* the sink validating immediately before writing (fewest moving parts and
  it does close WR-04 — but "the record was invalid" and "the disk was unwritable" would reach the
  envelope through one channel, collapsing a verified failure into a could-not-verify seam, the D-11
  conflation caught in CR-01, WR-05, and 02-04); validating only in tests (this **is** WR-04 — a
  schema no runtime path references, whose value constraints are inert, the root cause that produced
  CR-01).

### Making ORCH-04 non-vacuous, and keeping the synthetic fixtures unmistakable

- **D4-13: The aggregation is genuinely `PASS`-capable and tested as such, *and* the sealed record's
  result field is const-pinned, with the refusal named.** Two independent, individually non-vacuous
  backstops:
  1. **Behavioural.** The aggregation function returns `PASS` on an all-clean synthetic fixture set.
     That positive control is what makes the suppression matrix mean anything; a parametrized test
     then flips each underlying result to `UNRESOLVED` / `EXECUTION_BLOCKED` / `FAIL` and asserts
     `PASS` is gone.
  2. **Structural.** The sealed-record schema pins the result field to the blocked vocabulary, with
     a negative control proving rejection fires — the `promotion_state: const NOT_PROMOTED` pattern
     (D3-23(2)), which `CLAUDE.md` admits as a schema constraint **because** the rejection control
     was measured.

  **The consequence, stated so the planner does not treat it as a bug:** a `PASS` aggregate is
  refused at sealing under **its own named stop**, never silently downgraded to `EXECUTION_BLOCKED`.
  That refusal is correct for this milestone — no authorization exists under which a `PASS` run
  could be sealed — and it needs its own reason code and its own test.
  *Considered and rejected:* behavioural only (nothing then stops a sealed record carrying an
  aggregate `PASS` if the aggregation is later changed); structural only (ORCH-04's test would prove
  a schema constraint rather than orchestration's logic, and the suppression code would ship never
  having been executed).

- **D4-14: Synthetic run fixtures are marked twice — a reserved id prefix and a self-describing
  `record_kind`.** The reserved-prefix mechanism already exists and is named:
  `RESERVED_FIXTURE_ID_PREFIX = "FIXTURE-NOT-A-GRANT-"` at
  `tests/test_aa4_one_run_authorization_artifact.py:24`, with `_contains_reserved_prefix` at `:64`
  and both guard directions at `:134` and `:154`. Extend it to `run_id`s and upstream-envelope
  fixture ids, keeping both assertions and the non-vacuity control. **Plus** the sealed record
  carries its own `record_kind`, so a record separated from its directory still says what it is —
  which is exactly the failure mode D3-26 was written to anticipate: *"Phase 4 seals these records,
  and a sealed record carries the authorization id, not the path the fixture came from. Directory
  separation alone does not survive sealing."*
  **Why this matters more here than in Phase 3:** the all-clean positive control D4-13 requires
  means shipping fixtures that depict all three modules as `READY_STATIC` — a synthetic picture of a
  successful AA4 run, in a milestone whose ledger reads `executions = 0`. Nothing about that set may
  be mistakable for a real result.

- **D4-15: Phase 4 carries one `checkpoint:human-verify gate="blocking"` on the scope question. It
  has NOT been performed.** None of Phase 4's five ROADMAP criteria say "code inspection confirms" —
  all five say "a fixture test proves" — so this checkpoint is not derived from the criteria. It is
  added because Phase 4 introduces **two capabilities no prior phase had**: it writes files to disk
  (D4-01/D4-02), and its aggregation can express `PASS` (D4-13). Phase 6's GATE-02 will have to
  assert that neither exceeds the approved static-only scope; that judgement is better made in the
  phase that introduces the capability than three phases later.
  **Structure — 02-06's, unchanged:** `autonomous: false` in the plan frontmatter, numbered
  prohibitions on agent-authored rulings in the `<action>`, and the load-bearing element, acceptance
  criteria admitting exactly **two** permissible SUMMARY contents — the developer's verbatim
  response, or the literal line `RULING NOT PERFORMED` with a reason — plus a **Phase 4 sibling** of
  D3-29's suite-level gate asserting every checkpoint-bearing SUMMARY in this phase is in a
  permissible state. `tests/test_aa4_real_evidence_checkpoint_record.py` is Phase-3-scoped by
  function name and by the directory its file surface derives from; copy it rather than widening it,
  and carry over its non-vacuity guard (`test_phase_contains_at_least_one_checkpoint_plan:145`) so
  the gate cannot pass over an empty set.
  **Completion semantics — D3-29's, unchanged:** if the ruling is never given, Phase 4 **completes**
  with the `RULING NOT PERFORMED` record and `04-VERIFICATION.md` reports the criterion honestly.
  Phase 5 is not blocked.
  **Non-negotiable, from `CLAUDE.md`:** never satisfied by agent-authored text, never auto-approvable
  regardless of `workflow.auto_advance`, and a partial ruling closes only the part ruled on. An agent
  may prepare the recommendation; it may not rule, and it may not record a ruling that was not given.

- **D4-16: The test suite never writes to the real `evidence/aa4_runs/` root.** The default root
  exists as a module constant that tests read but never write to; every sink test injects `tmp_path`.
  A named test asserts a full suite run creates nothing under `evidence/` — the D3-31 analogue,
  measured rather than assumed. No cleanup code goes anywhere near the protected worktree.
  *Considered and rejected:* exercising the shipped default (it would close the real gap — a wrong
  shipped constant with every test passing — but records would persist between runs, and a stale one
  is exactly what could make D4-03's golden byte-comparison pass for the wrong reason); cleaning up
  after the suite (puts recursive-delete code into the test suite of a repository whose standing
  constraint is never clean/reset/stash/checkout, with 255 `git status --porcelain` entries of
  unrelated work in reach).

### Carried forward from Phases 1–3 — locked, not re-litigated

- **D-01** zero new dependencies; `pyproject.toml` byte-unchanged. `jsonschema` and `referencing`
  are already present. **D3-28** extends the named command to `src/hayes_verify/contracts.py`; Phase
  4 should extend it again to any file it must prove unchanged.
- **D-02 / capability-by-absence** — prefer "cannot happen" over "is prevented from happening," and
  prove it with an import-closure test.
- **D-04 / D2-05 / D3-18** — external capability arrives as a zero-argument `Protocol` returning
  already-read data. **Never `(path: Path)`**: an injected `Path` with `.read_text()` passes
  `assert_pure` today because `read_text` is not among the nine `FORBIDDEN_CALLS`. The gate bounds
  the import, not the capability.
- **D-05** no governance condition raises; every path returns a governed dict.
- **D-07 / D-17** evaluate all checks, report all failures, record every verdict including passes.
- **D-11** each "could not verify" seam is named distinctly and outranks every "verified and failed"
  code in the precedence tuple. This is the distinction D4-06 maps `UNRESOLVED` onto.
- **D-15** the shared envelope `schemas/aa4_governed_result.schema.json`, `additionalProperties:
  false` at the root.
- **D-16** module-owned, `ORCH_`-prefixed frozen reason vocabulary where each value equals its own
  name. No shared cross-module registry.
- **D3-16** never enter `contracts/schemas/wave2d_evaluation_result.schema.json`. Its `result_state`
  is required and enumerated `[PASS, WARNING, FAIL]`; entering it structurally forces the inferred
  verdict this project exists to prevent. Carried into Phase 4 by Gate B-1's forbidden-call list.
- **D3-17** the `checks[].check` enum widening lands in the phase's **first** plan, before any module
  emits a record. Non-regression is already proven: `tests/test_aa4_governed_result_schema.py:146`
  asserts a **subset** (`<=`) relation, not equality.
- **CR-02(b)** additive per-code detail keyed by check name — never last-write-wins.
- **Non-vacuity controls are mandatory.** Every gate ships with a control proving it fires, and a
  regression test must be **observed failing** against the pre-fix defect (PROJECT.md Key Decisions).
- **Derivation over enumeration.** Derive the phase's file surface from the tree; assert the
  derivation found something; exclude `.pytest-temp/` (`test_aa4_live_runtime_purity.py:265`).
- **`CLAUDE.md`** — every `mitigate` row names its executable check or is marked `accept`; always
  `./.venv/Scripts/python.exe`, never bare `python`; never `git clean`/`reset`/`stash`/`checkout --`;
  never `ruff check --fix` or repo-wide `ruff check src tests`.

### Claude's Discretion

- Exact `ORCH_*` reason-code spelling and the full `PRIMARY_REASON_PRECEDENCE` ordering, within
  D-11's two-tier structure.
- The exact AA4 run-state and execution-state enum members beyond `EXECUTION_BLOCKED`, `UNRESOLVED`,
  `PASS`, and `FAIL` — including whether `WARNING` and `NOT_APPLICABLE` appear at all.
- The new check names appended to the shared enum (13 → N) and their count; the sealed-record
  schema's filename and placement under `schemas/`; the golden fixture's filename.
- The reserved run-id prefix's exact spelling and the `record_kind` value vocabulary (D4-14).
- Protocol signatures for the seams beyond D3-18's zero-argument-returning-already-read-data
  constraint: `RunRecordSink`, `RecordValidator`, `AuthorizationProvider`, `ClockProvider`, and the
  upstream-envelope provider.
- Whether `aa4_run_record_sink.py` and the `RecordValidator` implementation are one impure module or
  two, and how the `referencing.Registry` is constructed.
- The sealed record's non-required fields; `run_id`'s exact derivation, subject to D4-03's
  determinism constraint.
- Test file organisation, fixture layout, and plan/wave decomposition.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Phase scope and requirements
- `.planning/ROADMAP.md` § Phase 4 (lines 133-143) — the goal and the five success criteria
- `.planning/REQUIREMENTS.md` — ORCH-01 … ORCH-06 (lines 45-50), plus the standing static-only
  constraint prefixing every requirement (lines 8-12) and the "preserved untouched" marking on the
  Wave 2D workstream (line 97)

### Prior phase context — read Phase 3's in full
- `.planning/phases/03-real-evidence-acquisition/03-CONTEXT.md` — D3-01 … D3-31. **D3-26 was written
  for this phase** and states why directory separation does not survive sealing; D3-04's rejection of
  widening `checks[].verdict` is the reason D4-11 exists; D3-27, D3-29, D3-30, D3-31 all carry
  forward directly
- `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-CONTEXT.md` — D2-01 … D2-15
- `.planning/phases/01-github-app-launcher/01-CONTEXT.md` — D-01 … D-20
- `CLAUDE.md` § Critical anti-patterns → "Never re-open a genuinely-performed checkpoint" —
  **blocking anti-pattern: never re-rule or discard a genuinely-performed human checkpoint.**
  Applies to D4-15
- `.planning/STATE.md` — the CR-01/CR-02/CR-03/WR-04/WR-05 remediation narrative and the review
  findings still deliberately open (WR-01/02/03/06/07/08, IN-01..05)

### Governance and authority — these bound what may be built
- `CLAUDE.md` — the mitigation-enforcement rule, the interpreter-binding invariant (T-1-28), the
  protected-worktree prohibitions (T-1-11), and the human-checkpoint rules D4-15 depends on
- `AUTHORITY.md` — 19 lines, read in full. Line 16 forbids promoting evidence into the EMS
  authoritative set; it also puts applicability outside Hayes Verify's control (relevant to D4-07)
- `handoff.md:93` — *"No aggregate PASS may hide an `UNRESOLVED` or `EXECUTION_BLOCKED` required
  underlying result"* and *"Keep coverage/execution state distinct from assessment result status."*
  **These two lines are the entire textual origin of ORCH-02 and ORCH-04**
- `handoff.md:23` — the `AA4-BLUTO-ONE-RUN-002` window verbatim: `2026-08-27T16:29:37Z` through
  `2026-08-27T17:29:37Z`, expired unused
- `handoff.md:19` — James O'Meara (`jo2082`) is the CTRL-039 **reviewer**, not the grantee. D3-07's
  ruling and D3-25's identifier sweep apply to anything Phase 4 writes
- `state_update.md:44` — the canonical cross-stream vocabulary is **convergence-layer work**
  (roadmap item 3), not this milestone. `state_update.md:55` restates the no-aggregate-PASS rule
- `.planning/PROJECT.md` — Constraints and Out of Scope are binding; the authorization ledger is in
  the Context section (`:89-95`)

### The frozen contracts layer — read-only for this phase
- `contracts/registry/evaluation_status_vocabulary.json` — `evaluation_states`, `evidence_states`,
  `result_states`, `promotion_states`, and the five `fail_closed_rules`. **D4-05's mapping test
  reads this file**
- `contracts/schemas/wave2d_evaluation_result.schema.json` — **the schema Phase 4 must not enter**
  (D3-16): `result_state` required and enumerated `[PASS, WARNING, FAIL]`. Note it *does* separate
  `evaluation_state`/`evidence_state` from `result_state` — the ORCH-02 shape, worth reading as a
  model even though it cannot be used
- `contracts/contract_freeze.json` — sha256 pins over all four schemas **and the status vocabulary**;
  this is why widening the frozen vocabulary is closed off
- `scripts/validate_contract_bundle.py:42-49` — Gate B-2, returns PASS today
- `src/hayes_verify/contracts.py` — `ContractBundle`. **Read-only**; D3-28 pins it byte-unchanged and
  notes `validate_result` loads the forbidden schema

### AA4 artifacts this phase reads or extends
- `schemas/aa4_governed_result.schema.json` — the D-15 envelope. `$defs/provenance:92-109`; the
  `checks[].check` enum at `:84` (currently 13 values, widened by this phase's first plan); the
  `allOf`/`if`/`then` state coupling at `:42-67`; `detail` is an unconstrained `{"type": "object"}`
- `schemas/aa4_one_run_authorization.json` — the committed authorization of record. Already carries
  `authorization_id`, `window_start_utc`, `window_end_utc`, and `consumed: false` — **ORCH-03's three
  fields exist as committed data**. `status: "expired"`, `granted_to: null`
- `schemas/aa4_one_run_authorization.schema.json` — its schema
- `schemas/aa4_ctrl039_target_binding.json` — the frozen target tuple

### Phase 1–3 code this phase reuses by import or by shape
- `src/hayes_verify/aa4_real_evidence.py` — the pure-module shape. `normalize_utc_instant:337`
  (**import it, do not reimplement** — D4-08); the two-tier reason vocabulary at `:61-92` and its
  tier-boundary comment; `PRIMARY_REASON_PRECEDENCE:94`; the `_CheckOutcome` NamedTuple idiom;
  `acquire_governed_evidence:723` and its D3-04 not-invoked branch at `:753-759`
- `src/hayes_verify/aa4_fixture_evidence_provider.py` — the impure-provider shape D4-01 mirrors;
  `EVIDENCE_FIXTURE_DIR` and `_require_in_fixture_dir`, the containment guard D4-02 copies
- `src/hayes_verify/aa4_evidence_contract.py` — the frozen-schema **loader** pattern D4-12 follows
  (179 lines); its `referencing.Registry` construction
- `src/hayes_verify/aa4_live_runtime.py` — field-disjoint frozen types (D4-10); the character
  predicates at `:363-402`; `state = "READY_STATIC" if not reasons else "BLOCKED"` at `:747`
- `src/hayes_verify/orchestration.py` — 16 lines, the **pre-existing Wave 2D** `run_evaluation`.
  **Do not import, do not modify.** It calls `bundle.validate_result` and `collect_repository_evidence`
  — both on Gate B-1's forbidden list. Named here so no one mistakes it for the module to extend
- `tests/test_aa4_launcher_purity.py` — `assert_pure` / `import_closure`, `ALLOWED_IMPORTS:50`,
  `FORBIDDEN_CALLS:51-63`. **Import, never reimplement.** Note
  `tests/fixtures/aa4_purity/violator_file_write.py` already exists as the write-capability control
- `tests/test_aa4_live_runtime_purity.py:51-59` — the analyser-identity pin; `:141-163` the
  sole-importer sweep with its inline control; `:234-240` the T-2-43 derivation lesson; `:265` the
  `.pytest-temp/` exclusion lesson
- `tests/test_aa4_one_run_authorization_artifact.py:24` — `RESERVED_FIXTURE_ID_PREFIX =
  "FIXTURE-NOT-A-GRANT-"`; `:64` `_contains_reserved_prefix`; `:134` and `:154` the two guard
  directions. **D4-14 extends exactly this**
- `tests/test_aa4_governed_result_schema.py:146` — the subset (`<=`) assertion that makes D3-17's
  enum widening provably non-regressing; `:131-135` and `:138-168` the tests to mirror
- `tests/test_aa4_real_evidence_checkpoint_record.py` — D3-29's suite-level two-permissible-states
  gate. Read its module docstring in full: it recounts the Phase 1 fabrication, Phase 2's structural
  rebuild, and the fourth explicit `"DEFECT"` state it adds for a SUMMARY carrying neither marker.
  **It is Phase-3-scoped** — `test_every_phase_three_checkpoint_summary_is_in_a_permissible_state:162`
  derives its surface from Phase 3's directory, so Phase 4 needs its **own sibling**, not a widened
  version of this one. Copy the structure, including
  `test_phase_contains_at_least_one_checkpoint_plan:145`, which is the non-vacuity guard that stops
  the gate passing over an empty set, and `:236`'s no-ruling-without-the-verbatim-marker assertion

### The human-checkpoint precedent — read all of these before writing D4-15's task
- `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-PLAN.md:277` — the
  `checkpoint:human-verify gate="blocking"` task; `:501` — the two-permissible-states threat row.
  **The structural template**
- `.planning/phases/03-real-evidence-acquisition/03-08-SUMMARY.md` — a genuinely discharged
  checkpoint, ruled 2026-08-29, recorded under `DEVELOPER RESPONSE (VERBATIM):`
- `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md:51` — the same, ruled
  2026-08-28
- `.planning/phases/01-github-app-launcher/01-06-SUMMARY.md:106-141` — the Correction Notice
  recording a **fabricated** ruling and its retraction. Read this to understand what the structure
  above is defending against
- `.planning/phases/01-github-app-launcher/01-VERIFICATION.md:33,80` — how a half-satisfied criterion
  is correctly reported
- `.planning/phases/01-github-app-launcher/01-INSPECTION-RECOMMENDATION.md` — the
  "RECOMMENDATION ONLY — NOT A RULING" framing to keep

</canonical_refs>

<code_context>
## Existing Code Insights

### Measured baseline — run, not assumed
- **421 tests pass in 6.58s** at HEAD `2c6680a5f7` (`./.venv/Scripts/python.exe -m pytest -q`).
  This is the floor Phase 4 must hold, extending D3-30's policy: every plan's `verify` runs the full
  suite and must show 421 plus that plan's own new tests. **Any pre-existing test going red is a hard
  stop for the plan that caused it — never absorbed, never explained away in a SUMMARY.**
- **`git status --porcelain` is at 255 entries.** The protected baseline (T-1-11). Never clean,
  reset, stash, or bulk-format. Note this differs from Phase 3's recorded 248/249/256 figures; the
  worktree has drifted with ongoing Wave 2D work, so **re-measure at plan time rather than citing
  this number**.
- **`evidence/` does not exist and holds zero tracked files. `generated/` holds 18 tracked files,
  three of them modified.** The measurement behind D4-02.

### Reusable Assets
- **`assert_pure` / `import_closure`** with nine violator fixtures including
  `violator_file_write.py` — the write-capability control D4-01 needs already exists and already
  discriminates. Import it; never reimplement it.
- **`normalize_utc_instant`** (`aa4_real_evidence.py:337`) — public, non-underscored, handles the
  `Z` vs `+00:00` hazard D3-09 documented. D4-08 imports it.
- **`_require_in_fixture_dir`** in `aa4_fixture_evidence_provider.py` — the containment-guard shape
  D4-02 copies, with its traversal negative controls.
- **`aa4_evidence_contract.py`'s loader** — a proven pattern for reaching a committed schema without
  authoring a parallel one. D4-12 follows it; D3-27's freeze-pin test is the shape to mirror.
- **`RESERVED_FIXTURE_ID_PREFIX` and `_contains_reserved_prefix`** — module-level predicates so the
  real assertion and its synthetic control call the identical code path. D4-14 extends them.
- **02-06's checkpoint task structure** — a proven artifact shape for D4-15. Copy it; do not invent
  a fourth variant.

### Established Patterns
- **Capability-by-absence, proved by import closure** (D-02). The pure module's closure should be
  exactly `{__future__, typing}`, as `aa4_real_evidence.py` and `aa4_live_runtime.py` both are.
- **Every gate ships with its control**, and a regression test must be *observed failing* against
  the pre-fix defect.
- **Derivation over enumeration** for any file-surface gate. A gate comparing a hand-written list to
  itself is T-2-43.
- **Network-capable confinement can be asserted outright.** Phase 3 took the stronger claim (Gate
  F-2: no Phase 3 file imports any of ten network-capable modules) because its impure modules were
  filesystem- and schema-only. **Phase 4 is in the same position** — sink, validator, and
  orchestration need none of them. Take the stronger claim again.

### Integration Points
- **The `checks[].check` enum widening (13 → N) is the phase's only shared-schema edit** and must
  land in the first plan (D3-17). Provably non-regressing via the subset assertion at
  `tests/test_aa4_governed_result_schema.py:146`.
- **No existing `src/` file is modified.** All new modules are additive. `contracts.py` stays pinned
  by D3-28's command; extend that command rather than writing a new one.
- **Phase 4 must author governed-envelope fixtures for the launcher and runtime** — none exist.
  `tests/fixtures/` currently holds only `aa4_evidence/` and `aa4_purity/`.
- **`src/hayes_verify/orchestration.py` is Wave 2D, not AA4.** Sixteen lines, calls
  `bundle.validate_result` and `collect_repository_evidence`. Do not import, extend, or modify it.
- **No `conftest.py` and no `tests/__init__.py` exist anywhere**, and pytest prepend-mode is
  load-bearing for the cross-file `assert_pure` import. Do not add either.
- **Ruff is `line-length 100`, defaults otherwise.** Lint only the files the task edits (T-1-11).

</code_context>

<specifics>
## Specific Ideas

- **The sentence that settles the persistence tension:** a sealed blocked record is the *one*
  permitted persistence, and ROADMAP Phase 6 criterion 2 says so in its own words — "no persistence
  beyond sealed-blocked records." ORCH-01 and PROJECT.md's "no result persistence" are not in
  conflict once that clause is read; what makes it safe is that the record can only ever say
  `EXECUTION_BLOCKED` (D4-13's const), so the permitted persistence cannot widen into result
  persistence by accident.

- **D-11's two tiers turn out to already be the `UNRESOLVED`/`FAIL` distinction.** This is the most
  useful thing this discussion found. The project has been enforcing "could not verify" versus
  "verified and failed" since Phase 1, has caught three real bugs with it (02-04, CR-01, WR-05), and
  `handoff.md:93`'s `UNRESOLVED` is that same line drawn in EMS's vocabulary. Phase 4 should say so
  explicitly where Phase 6's reviewer will read it — it means ORCH-04 rests on a distinction with
  three years of tests behind it rather than one invented for the requirement.

- **The vacuity trap in ORCH-04 is the sharpest risk in this phase, and it fails in the safe-looking
  direction.** "Orchestration never emits an aggregate PASS" passes trivially against a module whose
  vocabulary has no PASS. The test would be green, the requirement would read as satisfied, and
  nothing would have been proven — the exact WR-04 / T-1-19 shape, now for the fourth time in this
  repository. D4-13's positive control is the whole defence: **`PASS` must be reachable for its
  absence to mean anything.**

- **D4-02 is a case of the obvious answer being the wrong one, caught only by counting.**
  `generated/aa4/` was the established convention and it is gitignored, so it looked safe. It holds
  18 tracked files, three of them live Wave 2D work. `evidence/` was the unglamorous choice and is
  strictly safer. Worth generalizing in Phase 6's review: *"gitignored" is a property of a pattern,
  not of the files under it.*

- **The most valuable property of D4-03**, like D3-03 before it, is that it converts a claim into an
  artifact plus a command. Phase 6's GATE-04 restates the ledger — executions 0, run 002 expired and
  unused. With a byte-pinned golden record, the reviewer does not read that; they run it.

- **D4-15 is being added where the roadmap does not require it, and that should be said out loud.**
  All five Phase 4 criteria are fixture-testable as written. The checkpoint exists because this phase
  crosses two capability lines — writing to disk and being able to express `PASS` — and a scope
  judgement about new capability is precisely the class `CLAUDE.md` says no test can settle. If it is
  never ruled, D3-29's semantics apply and the phase completes with the absence recorded honestly.

</specifics>

<deferred>
## Deferred Ideas

- **The canonical cross-stream result vocabulary** — `PASS`, `FAIL`, `UNRESOLVED`,
  `EXECUTION_BLOCKED`, `NOT_APPLICABLE` published for AA4, Ruby, and C++ together
  (`state_update.md:44`, roadmap item 3). This is convergence-layer work, v2, PORT-01…04. Phase 4
  defines AA4's own run vocabulary and maps it to the frozen Wave 2D one (D4-05) — it does not
  publish a cross-stream standard, and an agent must not treat D4-05 as licence to.
- **Widening `FORBIDDEN_CALLS`** with `read_text`/`read_bytes`/`write_text`/`write_bytes`/`iterdir`/
  `glob`/`rglob` to close the D3-18 gap generally. Carried unchanged from Phase 3's deferred list.
  **Phase 4 raises the stakes on it** — this is the first phase whose modules genuinely write — so
  the note that an injected `Path` holds full filesystem capability while passing `assert_pure` must
  appear in Phase 4's threat register as the narrower true claim, not as a reason to widen the shared
  allowlist mid-phase.
- **A live `RunRecordSink` writing to an authoritative location, and a live `AuthorizationProvider`.**
  Out of scope while no run is authorized; the seams are what they would eventually plug into.
  Joins Phase 3's deferred live `EvidenceDispatcher`.
- **A generated cross-module reason-code index.** Raised in Phase 1 (D-16 rejected a shared
  registry), carried through Phase 3. With four modules' vocabularies in the tree after this phase,
  Phase 6's review is the right place to judge whether the codes are auditable as a set.
- **Amending the authorization artifact if a grantee of record is ever produced** — carried unchanged
  from Phase 3. A future amendment path, **not an open question**. An agent must not treat it as
  licence to fill `granted_to`.

</deferred>

---

*Phase: 04-run-orchestration*
*Context gathered: 2026-08-29*
