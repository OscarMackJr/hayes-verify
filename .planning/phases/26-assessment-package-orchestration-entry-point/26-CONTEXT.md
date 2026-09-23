# Phase 26: Assessment Package & Orchestration Entry Point - Context

**Gathered:** 2026-09-23
**Status:** Ready for planning

<domain>
## Phase Boundary

A schema-valid assessment package is sealed atomically under a confined root, with the
package-writer defect classes closed by test, and one stable orchestration entry point runs the
whole transaction from target contract through sealed package with machine-readable JSON output
and proven deterministic replay.

Requirements: PACKAGE-01, PACKAGE-02, PACKAGE-03, ENTRY-01, ENTRY-02.

**Out of scope, do not let planning reopen:**
- Any change to `pyproject.toml`, `src/hayes_verify/cli.py` or `src/hayes_verify/orchestration.py`.
  ENTRY-01 requires a named check proving the latter two stay byte-unchanged, and a hook denies
  writes to `pyproject.toml`.
- Any change to the Phase 21 contracts (schemas and `demo1a_contracts.py`) or to the approved
  profile. The package schema is frozen input here, not a thing this phase edits.
- Any live run, network access, GitHub App use, workflow dispatch, push, merge or binding
  activation. Fixture and code-inspection evidence only (CLAUDE.md § Scope).
- Certification and the closing review gate — Phase 27.
</domain>

<decisions>
## Implementation Decisions

All four below were given by the developer on **2026-09-23**, each as a named option selection in
the orchestrator's own `AskUserQuestion` in the main session, **not relayed through any subagent**.
Option labels are quoted verbatim. These are developer rulings and are LOCKED.

### Golden package scenarios (PACKAGE-02)

- **D26-01:** Selected verbatim: **"Two runs + one refusal (Recommended)"**.
  A golden package per fixture target repository — `demo1a-fixture-repository` and
  `demo1a-substituted-repository` — **plus one golden for a deliberately refused run**, e.g. target
  resolution failing. The refusal golden pins the fail-closed package shape, which no
  successful-run golden exercises and which is the shape this project most cares about.
  `tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json` stays as-is: it is a Phase 21
  sweep-coverage fixture with a different job, and is not one of these three.
  Golden location is already fixed by D4 below.

### Orchestration entry point (ENTRY-01)

- **D26-02:** Selected verbatim: **"Library fn + python -m, JSON both (Recommended)"**.
  A **new module** (cli.py and orchestration.py are frozen) exposing both a callable function that
  tests drive directly and a `python -m hayes_verify.<module>` runnable surface. Machine-readable
  JSON is emitted to **stdout AND written under the run root**. Rationale carried from the
  discussion: the function keeps everything fixture-testable, the runnable surface is what Phase
  27's certification packet can cite, and the file is what the package seals.

### Replay semantics (ENTRY-02)

- **D26-03:** Selected verbatim: **"Re-execute from the manifest (Recommended)"**.
  Replay **re-runs collectors and evaluators from the manifest's recorded inputs** and compares the
  fresh results against the sealed ones under PACKAGE-03's byte rule. This is the strong claim —
  that the pipeline is deterministic — not merely that the package is internally self-consistent.
  Re-verifying stored results was offered and **not** selected; a later phase wanting that leg must
  obtain its own ruling.

### run_id derivation (PACKAGE-03)

- **D26-04:** Selected verbatim: **"Deterministic digest of inputs (Recommended)"**.
  `run_id` is a digest over the run's inputs (target tuple, EMS pin, profile, evidence digests).
  Two runs over unchanged fixtures therefore produce the **same** `run_id`.

### Derived consequences the planner must handle (orchestrator analysis, NOT developer rulings)

These follow from the four rulings above. They are recorded so the planner does not rediscover
them as surprises, and they are explicitly **orchestrator analysis**, not rulings:

- **The allowlist's non-vacuity now rests on the two timestamps.** PACKAGE-03 requires an "exactly
  pinned, **non-vacuous** volatile allowlist". D3 pinned three pointers — `/run_manifest/run_id`,
  `/run_manifest/started_at_utc`, `/run_manifest/finished_at_utc`. Under D26-04 `run_id` is
  reproducible, so it will **not** differ between two runs over unchanged fixtures. Non-vacuity must
  therefore be proven by `started_at_utc` / `finished_at_utc` genuinely differing. A named test must
  show at least one allowlisted pointer actually differs across two runs — otherwise the allowlist
  is vacuous in practice while reading non-vacuous on paper, which is exactly the class of defect
  CLAUDE.md's threat-model rule exists to catch.
- **D3's raise-on-unresolved cuts both ways.** `strip_volatile_fields` raises rather than no-oping
  on an unresolved pointer. If the sealed package ever omits one of the three pointers, replay
  raises instead of silently comparing. That is the wanted behaviour, but it means the package
  writer must always emit all three.
- **Replay under D26-03 + D26-04 can be stricter than PACKAGE-03 requires.** Because `run_id` is
  reproducible, a re-executed run should reproduce it too. The planner may assert that directly
  rather than stripping it — but PACKAGE-03's contract is the stripped comparison, so the stricter
  assertion is an addition, never a substitute.
- **The refusal golden needs a refusal the transaction can actually reach.** D26-01 names target
  resolution failing as the example. The planner must pick a refusal reachable through the real
  entry point on fixtures, and name it, rather than hand-constructing a package that no run
  produces.

### Claude's Discretion

- The atomic seal mechanism and confinement enforcement (PACKAGE-01's three named refusals: path
  traversal, case-variant junction escape, symlink cycle). Implementation detail with existing
  precedent in the tree — see `<code_context>`.
- Module naming, internal decomposition, and how the package writer is separated from the entry
  point.
- Whether the `python -m` surface and the library function share one implementation (expected) or
  diverge.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### The rulings this phase inherits (READ FIRST — these are closed, do not re-open)
- `.planning/phases/21-contracts-the-contracts-review-gate/21-CHECKPOINT-CONTRACTS-REVIEW.md` —
  the committed ruling record for Phase 21's blocking contracts review. Twenty of twenty items
  ruled APPROVING on 2026-09-17, none left NOT YET RULED. The four that bind this phase:
  **D3** "A1 — Exact pointer set (Recommended)" (the three-pointer RFC 6901 volatile allowlist,
  raise-on-unresolved); **D4** "A1 — tests/fixtures + evidence/ (Recommended)" (golden under
  `tests/fixtures/demo1a/golden/<scenario>/package.json`, run output under the gitignored
  `evidence/demo1a_runs/`); **D7** "A1 — sort_keys=True form (Recommended)" (canonical JSON);
  **D1** EMS pin re-measured HEAD. Also D2 (`fixture:` source prefix), D5 (reference no Wave 2D
  bundle), D6 (draw on no row).
- `.planning/phases/21-contracts-the-contracts-review-gate/21-DECISION-RECORD.md` §§ D3, D4, D7 —
  the alternatives, the measurements behind each, and the rationale the developer ruled on.
  § D3 records the `strip_volatile_fields` precedent and its raise-on-unresolved behaviour;
  § D4 records the `git check-ignore -v` measurements over all four candidate paths.

### The schema and contracts this phase seals against (frozen input)
- `schemas/demo1a_assessment_package.schema.json` — the package schema. Note `$defs/control_result`
  and the `allOf` conditionals; **RESULT-02** (`evidence_citations: {"minItems": 1}`) fires only
  under `if outcome in ["PASS","FAIL"]`, which DEMO-1A never emits, so it is structurally
  unreachable here — do not cite it as an active control.
- `src/hayes_verify/demo1a_contracts.py` — the contracts module and its vocabulary. Frozen.

### What this phase consumes from Phase 25
- `src/hayes_verify/demo1a_control_evaluators.py` — `evaluate_every_control`, `run_status_of`,
  `_ordered_results` (the determinism seam), and the frozen `control_result` builder.
- `src/hayes_verify/demo1a_control_collectors.py` — `assemble_control_evidence`, one acquisition
  seam call per run.
- `.planning/phases/25-deterministic-collectors-evaluators/25-VERIFICATION.md` — what Phase 25
  actually proved, and what it did not.
- `.planning/phases/25-deterministic-collectors-evaluators/deferred-items.md` — DI-25-01..05.
  **DI-25-04 and DI-25-05 are open and touch code this phase builds on.**

### Project governance
- `./CLAUDE.md` — the threat-model rule (every `mitigate` row must name the executable check that
  enforces it), the environment invariants (interpreter binding, protected worktree), and § Scope.
- `.planning/REQUIREMENTS.md` §§ "Assessment Package", "Orchestration Entry Point" — PACKAGE-01..03
  and ENTRY-01..02 in full.
- `.planning/ROADMAP.md` § "Phase 26" — the five success criteria.
</canonical_refs>

<code_context>
## Existing Code Insights

Measured 2026-09-23 at HEAD `2bca79e1a9`.

### Reusable Assets
- **`strip_volatile_fields`** in `src/hayes_verify/demo0_summary.py` (~:1589-1601) — the precedent
  D3's ruling was written against. Raises `Demo0SummaryInvalidError` on an unresolved pointer
  rather than silently no-oping on a stale allowlist entry. Reuse its shape.
- **Confinement / write-refusal precedent** — `GC-WR-01` is cited in four existing modules:
  `demo1a_applicability_resolution.py`, `demo0_component_reuse_matrix.py`,
  `demo0_authority_record.py`, `demo0_population_gate.py`. PACKAGE-01 explicitly asks to close
  "the GC-WR-01 pattern for this new writer", so read those before inventing a new guard.
- **`src/hayes_verify/aa4_run_record_sink.py`** — an existing filesystem-capable sink. Note that
  Phase 25's OQ1 deliberately kept it out of the collectors'/evaluators' import closure; importing
  it here is fine, but do not drag it back into those modules.
- **`tests/test_aa4_launcher_purity.py`** — `import_closure` (:104) and `assert_pure` (:144), reused
  by identity rather than copied in Phase 25's tests. Same trick applies if this phase pins an
  import boundary.
- **`tests/test_aa4_suite_credential_sweep.py`** — PACKAGE-02 needs a named test proving the sweep
  covers the golden directory. `tests/test_demo1a_golden_package_sweep_coverage.py` already exists
  and contains `test_a_marker_under_the_ignored_run_root_is_off_the_sweep_surface`.

### Established Patterns
- **Raise, never `assert`, for load-bearing pins (IN-06).** `_require_cardinality` in
  `demo1a_profile_ancestry.py` and `_require_binding_cardinality` in
  `demo1a_control_collectors.py`. A standing test
  (`test_no_phase_twenty_five_module_carries_a_bare_assert`) pins zero `ast.Assert` nodes in the
  Phase 25 modules; consider extending it rather than duplicating it.
- **A pin with no negative control is not a control.** Both cardinality errors above are proven to
  fire by tests driving a short and a long input. Do the same for this phase's confinement refusals.
- **Append-only RED ledger.** `25-RED-OBSERVATIONS.md` is the model: dated sections at the end,
  never editing an earlier one, each commit's deleted-lines column reading 0. A correction is
  appended, not edited in.
- **Declared-paths widening.** Every Phase 25 plan had to widen
  `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` in `demo1a_profile_ancestry.py` (13 -> 18
  across three plans). It now reads **18**. Each new tracked file this phase adds needs the same
  widening; that module's docstring sanctions it. Expect it and plan for it rather than hitting it
  as a governance failure on the full-glob run.

### Integration Points
- The package writer consumes Phase 25's `evaluate_every_control` output and `run_status_of`.
- The entry point runs target contract -> profile -> acquisition -> collectors -> evaluators ->
  sealed package. Phases 22-25 own every stage before the seal.
- `evidence/demo1a_runs/` is gitignored (`.gitignore:12`, matched by `evidence/`);
  `tests/fixtures/demo1a/golden/` is not ignored. Both measured in Phase 21 by
  `git check-ignore -v`.

### Line endings, and why it matters here
`.gitignore`-adjacent: `core.autocrlf` is **false**, so bytes on disk are bytes in the blob. Every
`src/hayes_verify/demo1a_*.py` module is pure LF, and Phase 25 shipped one CRLF module that had to
be normalised (`e16852cadb`). A phase that byte-compares JSON packages is especially exposed —
`.gitattributes` documents three prior incidents (WR-02, N1, N2) of byte assertions passing or
failing spuriously on line endings. Pin the golden packages' endings deliberately.
</code_context>

<specifics>
## Specific Ideas

- The refusal golden should come from a refusal the real entry point can reach on fixtures
  (D26-01's example: target resolution failing), not a hand-constructed package.
- Phase 25's CR-01 is worth carrying as a review lens: a **per-control value derived from a
  provider-wide one** silently generalised. It survived three executors and 1337 passing tests
  because every fixture set the field empty. This phase aggregates per-control results into one
  package — the same shape of error is available, in the other direction (a package-level value
  derived from one control's).
</specifics>

<deferred>
## Deferred Ideas

- **Re-verifying stored results as a second replay leg.** Offered as an option for D26-03 and not
  selected. If a later phase wants package self-consistency proven independently of re-execution,
  it needs its own ruling.
- **DI-25-04** (`_usable_records` does not de-duplicate by `evidence_record_id`) and **DI-25-05**
  (an `EVIDENCE_MISSING` result can carry non-empty citations) — both open, both in
  `demo1a_control_evaluators.py`, which this phase consumes. Deferred by developer ruling
  2026-09-23; DI-25-05's deferral is an orchestrator decision, not a developer ruling. Neither is
  Phase 26's to fix, but a package sealing those results inherits their shape.
- **DI-25-03** (`.claude/hooks/*.py` ungated, failing the lint gate surface) — ruled to stand
  2026-09-22. Phase 26's full-suite runs will read it as a failure; it is not Phase 26's.
</deferred>

---

*Phase: 26-Assessment Package & Orchestration Entry Point*
*Context gathered: 2026-09-23*
