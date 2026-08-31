# Phase 6: D8 Gate Closure - Research

**Researched:** 2026-08-31
**Domain:** Governance-record authoring over an already-implemented, already-tested codebase (codebase archaeology, not library research)
**Confidence:** HIGH for everything that is a direct file read or an executed command; MEDIUM/LOW called out explicitly where a claim rests on cross-document narrative rather than an artifact this repository controls

## Summary

Phase 6 ships no new module capability. It ships two markdown records (`docs/`, per D6-03), one
pinned/derived JSON artifact with a schema and a golden-comparison gate, and re-presents (never
resolves) two blocking human checkpoints (D4-15, D5-13). Every reusable shape this phase needs
already exists and executes cleanly in this tree: the generator/golden-comparison pattern
(`tests/aa4_suite_structural_map.py` + `tests/test_aa4_suite_structural_map.py`), the schema+validator
pattern (`schemas/aa4_sealed_run_record.schema.json` + `aa4_run_record_sink.SealedRecordValidator`),
and the four-state checkpoint classifier (`tests/test_aa4_suite_checkpoint_record.py`,
`tests/test_aa4_run_orchestration_checkpoint_record.py`). All of these were read in full and their
cited functions verified to collect under pytest.

The single highest-risk finding is structural, not narrative: **any new test file Phase 6 names with
the `aa4_` / `test_aa4_` prefix under `tests/` is automatically swept into Phase 5's own
already-committed, already-closed golden artifact** (`tests/fixtures/aa4_suite/aa4_suite_governance_map.json`),
because `tests/test_aa4_suite_lint.py::_derive_aa4_lint_surface` and
`tests/aa4_suite_coverage_analyser.py::derive_test_surface` both glob broadly on that prefix with no
phase-scoping. This will silently turn Phase 5's own `test_structural_map_matches_the_golden_byte_for_byte`
red unless Phase 6 either (a) deliberately does not use the `aa4_`/`test_aa4_` prefix for its own new
`tests/*.py` files, or (b) budgets an explicit task to regenerate and re-commit that Phase-5-owned
golden file and re-verify it passes. This is a decision the plan must make explicitly; §G below gives
the exact commands and a recommended safe naming set.

The second highest-value finding is a genuine, previously unflagged three-way conflict among the four
untracked D8 source documents: the committed target-revision pin
(`schemas/aa4_ctrl039_target_binding.json`, `7d3e12a2f7804041efd2840268f4d3d46f4266f9`) is echoed by
`handoff.md` and `state_update_new.md`, but `EMS_HAYES_STATE_2026-08-25_AA4_HANDOFF.md` §2 states the
target was later subject to "bounded Bluto remediation" at a **different** revision
(`50cfb7b3f553dd6f22e79e23152ba1a4d3ae72e6`) — and that file's own date (2026-08-25) predates
`handoff.md`'s (2026-08-27), which reasserts only the original SHA with no mention of the remediation.
Neither document resolves this, and reconstructing the truth is explicitly out of this milestone's
authority (D6-04). The review record must state this conflict, not silently pick a side. A second,
smaller ledger conflict: `handoff.md:23` and `state_update_new.md:7` both list **five** run-`002`
counters ("Issued tokens: 0; Bluto content access: 0; evidence: 0; results: 0; executions: 0"), but
the committed `schemas/aa4_one_run_authorization.json` `note` field states only **four**
("issued tokens 0, evidence 0, results 0, executions 0") — "Bluto content access" is missing from the
frozen authorization-of-record note. GATE-04 headlines the four-counter form, so this is the form to
pin, but the five-vs-four discrepancy across sources is exactly the kind of thing D6-04's "do not
smooth over" instruction requires stating.

Third: GATE-02(c) ("no evidence promotion into the EMS authoritative set") has a **named enforcing
gate for Phase 3 and Phase 4 only** (`test_no_phase_three_file_reaches_a_promotion_surface`,
`test_phase_three_emits_no_evaluation_result`, `test_no_phase_four_file_reaches_a_promotion_surface`,
`test_phase_four_emits_no_evaluation_result`). Phase 1 and Phase 2 have **no** dedicated
"no-promotion-surface" or "no-evaluation-result" test by name — the property holds for them only as
an entailment of their `assert_pure` import-closure gate (their `ALLOWED_IMPORTS` is
`{"__future__", "typing"}`, which structurally forecloses any capability to reach a promotion API),
never as a directly-named check. This must be reported in the implementation review as "entailed by
purity, not directly tested" rather than cited as if an equivalent named gate exists.

**Primary recommendation:** build the Phase 6 artifact and gates as a direct structural copy of
`tests/aa4_suite_structural_map.py`'s generator/golden-comparison/volatility-guard triad, cite the
already-existing purity/checkpoint gates by exact name rather than re-deriving their claims, name new
`tests/*.py` files to avoid the `aa4_`/`test_aa4_` sweep (§G), and write GATE-02/GATE-03/GATE-04's
`Mitigation Plan`-equivalent claims against the gate list in §C/§D exactly, flagging the two
no-enforcing-gate residuals (Phase 1/2's promotion-surface claim; the ledger's five-vs-four counter
mismatch) as named limitations rather than silently completed claims.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

- **D6-01: Markdown records plus a pinned artifact.** Two human-readable markdown records — the
  implementation review and the corrected readiness declaration — **and** one committed
  machine-checkable artifact carrying the claims that can drift, with a JSON schema and a
  golden-comparison gate behind it. Reuses the D4-03/D5-15 shape shipped three times already.
- **D6-02: Derive what is derivable; pin the rest by equality.**
  - Derived at generation time: authorization record's structured fields
    (`authorization_id`, `status`, `window_start_utc`, `window_end_utc`, `consumed`); each module's
    static-only scope verdict from existing purity/import-closure gates; each checkpoint's ruling
    state from the owning SUMMARY via the checkpoint-record classifier shape.
  - Pinned by equality (human judgements no generator can produce): the four gap dispositions,
    GATE-02's scope confirmation, and the four ledger counters (D6-09).
  - A pinned value changing must require a deliberate edit; a divergence between a pinned value and
    its derived counterpart must fail the gate rather than pass quietly.
- **D6-03: Records live in the repository proper, not `.planning/`.** Review and readiness records
  go under `docs/` (creating it if absent); the pinned artifact goes alongside other AA4 governance
  artifacts (`schemas/`, or `tests/fixtures/` if test-owned). Normal GSD phase artifacts stay in
  `.planning/phases/06-d8-gate-closure/`.
- **D6-04: ROADMAP criterion 3's four-gap list binds; the three-vs-four discrepancy is recorded, not
  resolved silently.** Both must be stated as a limitation, not smoothed over:
  1. `handoff.md:24`'s three-item list vs. ROADMAP's four-item split, with the mapping made explicit.
  2. `handoff.md` labels itself non-authoritative; the genuinely authoritative D8 capability
     reconciliation (AA4 PRs #38–#45) lives in EMS/Bluto history not present in this repository, and
     reconstructing it is not authorized in this milestone. GATE-03 is answered against the best
     available local sources, and the record must say so.
- **D6-05: Binary disposition, but no verdict stands bare.** Each of the four gaps is marked exactly
  `closed` or `explicitly still open`. Each verdict must additionally carry enforcing evidence (named
  test/gate/record) and a residuals field (any known-open finding, even when `closed`). Gap 3 carries
  WR-02; gap 4 has ORCH-01..06 satisfied and golden test green but D4-15's scope judgement never given
  and WR-06's cited reach control never fires.
- **D6-06: Two separate blocking checkpoints. Never merged. Phase completes either way.** D4-15
  (scope judgement on write capability + PASS-capable aggregation) and D5-13 (reason-vocabulary
  coverage completeness) each get their own `checkpoint:human-verify` gate and own prepared,
  non-binding recommendation. Never satisfied by agent-authored text, never auto-approvable, partial
  ruling closes only the part ruled on. Completion semantics: if not ruled, record `RULING NOT
  PERFORMED` with a reason, phase still completes, GATE-03 carries the item `explicitly still open`.
  On 2026-08-30 the developer was presented with D5-13's prepared recommendation and explicitly chose
  to leave it unperformed — an acceptance of the recorded absence, not an approval of the substance.
- **D6-07: The eight-conditions question is a recorded determination, not a third gate.** The review
  record states a determination on whether ROADMAP.md line 175's eight-condition parenthetical is the
  complete governed-stop enumeration or an illustrative subset, with reasoning and consequence. No
  blocking checkpoint for this question.
- **D6-09: Derive the structured fields; pin the counters; leave the authorization record
  byte-unchanged.** `schemas/aa4_one_run_authorization.json`'s structured fields are derivable; the
  four counters GATE-04 headlines exist only as free text in the `note` field and are pinned in
  Phase 6's own artifact, with a gate asserting the pinned values still match the note's text. The
  authorization record must **not** be edited; `granted_to`/`granted_by` stay explicit `null` (D3-07).
- **D6-08: Prerequisite checklist with per-item status, plus an explicit non-goals section.**
  Enumerate each precondition a subsequent one-run request would need (fresh authorization; distinct
  eligible release-reviewer identity — CTRL-039 separation-of-duty; reconstructed exact AA4 target
  tuple; provisioned secure-edit helper), each with current status in this repository. A named
  non-goals section states what is deliberately not produced; **no request template or skeleton**
  (D9-01..03 territory).

### Claude's Discretion

The user selected the recommended option in all six questions across all four discussed areas; no
area was left to Claude's judgement at the decision level. Downstream agents retain normal latitude
on implementation shape — exact file and schema names, artifact key structure, test function names,
plan/wave decomposition — subject to the D5-16 name-marker collision rule and the no-`conftest.py`
convention.

### Deferred Ideas (OUT OF SCOPE)

- Adding structured counter fields to `schemas/aa4_one_run_authorization.json` — rejected; editing an
  `AUTHORIZATION_OF_RECORD` needs authority this milestone does not have.
- A blank one-run request template or skeleton — D9-01..03, future milestone.
- Reconstructing the authoritative D8 capability reconciliation from EMS/Bluto history — forbidden;
  recorded as a stated limitation instead.
- A third blocking checkpoint for the eight-conditions question — rejected; becomes a recorded
  determination (D6-07).
- Reconciling the self-contradictory checkpoint text in `01-06-SUMMARY.md`/`01-VERIFICATION.md` —
  flag in the review record; do not edit as a side effect.
- Composing `GitObjectSnapshotProvider` into a live seam — records the dead-export warning as a design
  consequence with an open question; does not fix it.

</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| GATE-01 | Reviewer can read an implementation review record covering all four modules against the approved scope | §A (record shape), §E (source material for the record's prose), D6-03 location |
| GATE-02 | Implementation review confirms no module exceeds the approved static-only scope | §C (per-module gate mapping, including the two residuals with no named Phase-1/2 promotion-surface gate) |
| GATE-03 | Corrected readiness declaration reflects actual implemented capability, marking each prior D8 gap closed or explicitly still open | §E (three-vs-four gap mapping, source conflicts), §F (per-module residual findings: WR-02, WR-06) |
| GATE-04 | D8 closure record restates the authorization ledger unchanged | §D (schema/note text, the five-vs-four counter conflict, what a pin-and-compare gate must do) |
| GATE-05 | D8 closure record identifies exactly what a subsequent one-run request would require, without requesting or issuing it | §E (EMS_HAYES_STATE §3, the un-published `aa4_release_approver_authority` schema), D6-08 |

</phase_requirements>

## Architectural Responsibility Map

This phase produces no code at any application tier. It produces governance artifacts that sit
*above* all four existing tiers and read them read-only.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Implementation review prose | Governance record (`docs/`) | Reads: launcher/runtime/evidence/orchestration modules (static analysis only) | GATE-01 requires a human-readable record; no code tier owns prose |
| Scope-confirmation claims (GATE-02) | Test suite (`tests/`, existing purity gates) | Governance record cites them | The claims must be *derived from* existing gates, never restated as new prose assertions |
| Gap-disposition artifact (GATE-03/04) | Pinned JSON artifact (`schemas/` or `tests/fixtures/`) + golden-comparison gate (`tests/`) | Governance record cites the artifact | D6-02's derive/pin split requires a machine-checkable substrate distinct from the prose |
| Checkpoint re-presentation (D4-15, D5-13) | Test suite (`tests/test_aa4_suite_checkpoint_record.py`-shape gate) + Plan `checkpoint:human-verify` task | Governance record notes their state | Human judgement; no application tier is involved |
| Future-request prerequisite checklist (GATE-05) | Governance record (`docs/`) | Reads: `schemas/aa4_release_approver_authority.schema.json` (no instance exists), EMS_HAYES_STATE §3 | Explicitly produces no artifact of its own; pure prose enumeration |

## Standard Stack

No new library, framework, or dependency is needed. Every mechanism this phase requires
(`jsonschema.Draft202012Validator`, `ast`, `json`, `pathlib`) is already imported and pinned
elsewhere in this tree. `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits `0`
(verified this session) and Phase 6 must keep it that way — no dependency addition, no pytest/ruff
config change.

### Core (already in the tree, reused, not newly installed)
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| `jsonschema` | already a dependency (`Draft202012Validator` imported throughout `tests/test_aa4_one_run_authorization_artifact.py`, `src/hayes_verify/aa4_run_record_sink.py`) | Schema conformance for the new pinned artifact | Matches every prior schema+validator precedent in this repo |
| stdlib `ast` | 3.12 (interpreter-pinned) | Reused, not reimplemented, from `tests/test_aa4_launcher_purity.py`'s `assert_pure`/`import_closure` | This repo's explicit convention: import the proved analyser, never paste a second copy (see `test_purity_analyser_is_the_launcher_gates_analyser` in each of the three sibling purity files) |
| stdlib `json` | 3.12 | `json.dumps(..., indent=2, sort_keys=True, ensure_ascii=False) + "\n"` — the one fixed serializer every golden comparison in this repo uses | `tests/aa4_suite_structural_map.py::serialize_structural_map` is the literal precedent to copy |

### Package Legitimacy Audit

Not applicable. Phase 6 adds zero third-party packages. `pyproject.toml` must not change
(`git diff --quiet -- pyproject.toml` is the D-01 pin, re-verified this session at exit `0`). No
slopcheck/registry step is required.

## Architecture Patterns

### System Architecture Diagram

```
 [Existing AA4 modules, already implemented & tested — Phases 1-4]
 aa4_github_app_launcher.py  aa4_live_runtime.py  aa4_real_evidence.py  aa4_run_orchestration.py
        |                        |                    |                       |
        |  (assert_pure / import_closure gates -- read-only, no new imports)  |
        v                        v                    v                       v
 +-----------------------------------------------------------------------------------+
 | Phase 6 GENERATOR (tests/<new>_structural_map.py, pattern-copy of                  |
 | tests/aa4_suite_structural_map.py): derives, from the live tree, module scope      |
 | verdicts (purity gate results), checkpoint states (SUMMARY classifier), and        |
 | authorization structured fields (schemas/aa4_one_run_authorization.json)           |
 +-----------------------------------------------------------------------------------+
        |                                              ^
        | serialize (fixed JSON form)                  | pinned-by-equality human judgements
        v                                              | (gap dispositions, GATE-02 scope
 +-----------------------------------------+            | confirmation, 4 ledger counters)
 | Committed golden artifact                |<----------+
 | schemas/ or tests/fixtures/<phase6>/...  |
 +-----------------------------------------+
        |
        | golden-comparison gate (byte-for-byte, first-diverging-line report)
        v
 +-----------------------------------------+
 | tests/test_<new>_structural_map.py       |  <- fails if pinned != derived, or if
 | (pattern-copy of                         |     re-derivation drifts from committed file
 |  test_aa4_suite_structural_map.py)       |
 +-----------------------------------------+
        |
        | cited by (never restated in prose)
        v
 +-----------------------------------------+      +----------------------------------------+
 | docs/<implementation-review>.md          | ---> | docs/<corrected-readiness-declaration>.md|
 | GATE-01/02: reads all 4 modules' scope   |      | GATE-03/04/05: gap dispositions, ledger, |
 | verdicts from the pinned artifact        |      | future-request prerequisites            |
 +-----------------------------------------+      +----------------------------------------+
        |
        v
 [Two re-presented checkpoints: D4-15, D5-13 -- own RULING_HEADING each, never merged,
  reusing the four-state classifier shape from tests/test_aa4_suite_checkpoint_record.py]
```

### Recommended Project Structure

```
docs/                                             # NEW directory (does not exist yet, confirmed)
├── aa4-d8-implementation-review.md               # GATE-01/02 record
└── aa4-d8-corrected-readiness-declaration.md     # GATE-03/04/05 record

schemas/
├── aa4_d8_closure_record.schema.json             # NEW -- safe: schemas/ is not swept by any
│                                                    lint/coverage-surface derivation (see §G)
└── aa4_d8_closure_record.json                    # NEW -- the pinned+derived artifact itself

tests/
├── d8_closure_structural_map.py                  # NEW generator -- deliberately NOT aa4_*.py
│                                                    (see §G: avoids Phase 5's lint/coverage sweep)
├── test_d8_closure_structural_map.py             # NEW golden-comparison gate -- deliberately NOT
│                                                    test_aa4_*.py, for the same reason
└── test_d8_closure_checkpoint_record.py          # NEW, own RULING_HEADING x2 (D4-15 re-presentation
                                                     text distinct from D5-13's own, both distinct from
                                                     the Phase 4/5 originals) -- see §B
```

Naming above is a recommendation, not a lock (Claude's Discretion per CONTEXT.md). The one hard
constraint is: whatever names are chosen, they must be checked against the 11 markers + fixture-dir
prefixes in §G before being committed, and the plan must state explicitly whether it is accepting or
avoiding the Phase-5 lint/coverage sweep.

### Pattern 1: Generator / golden-comparison / volatility-guard triad (copy from Phase 5)

**What:** A pure-derivation module (`build_structural_map()`-equivalent) with a fixed serializer, a
test file with (at minimum) three tests — byte-for-byte comparison against the committed file with a
first-diverging-line diagnostic, a second test asserting structural properties against the committed
file *directly* (no fresh build) so a reviewer running nothing else still has something to read, and a
volatility-guard test with a **mandatory non-vacuity control**.

**When to use:** For the derived half of Phase 6's artifact (D6-02).

**Example (the exact generation command to adapt, source: `tests/aa4_suite_structural_map.py` module
docstring):**
```
./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import <new_module> as m; m.GOLDEN_PATH.write_text(m.serialize_structural_map(m.build_structural_map()), encoding='utf-8')"
```

### Pattern 2: Pin-by-equality with a divergence gate (D6-02's second half — this is NEW design, not a copy)

**What:** Nothing in this repository's existing three precedents (structural map, sealed-record
schema, checkpoint classifier) pins a *human judgement* by equality against a value's own derivable
counterpart and fails on divergence. The closest analog is
`tests/test_aa4_one_run_authorization_artifact.py::test_committed_authorization_is_the_expired_002_window`,
which pins exact structured-field values from a committed record — but that record's fields are
uncontested facts, not judgements requiring a human disposition string like `closed` /
`explicitly still open`.

**What Phase 6 must design new:** a JSON key (e.g. `gap_dispositions`) whose four entries are
hand-authored (pinned) — `disposition` (exactly `"closed"` or `"explicitly still open"`),
`enforcing_evidence` (non-empty string naming a test/gate/record), `residuals` (string or list, may be
empty-but-present, per D6-05's "no verdict stands bare" even when `closed`) — plus a companion
structured/derived field the gate can *independently re-check* wherever a check is actually possible
(e.g., gap 4's "blocked-run sealing" disposition of `closed` can be cross-checked against
`tests/test_aa4_run_orchestration.py::test_sealed_record_matches_the_golden_fixture_byte_for_byte`
actually passing; there is no code-level cross-check for gap 1's "dedicated launcher exists" beyond
file existence, which is weak but real). Where no independent cross-check is possible, the pinned
value is asserted present, non-empty, and drawn from the exact two-value vocabulary — never silently
treated as verified.

### Pattern 3: The checkpoint-record classifier (copy from Phase 4/5, re-scope per D6-06)

**What:** Four-state classifier `RULED` / `NOT PERFORMED` / `PARTIAL` / `DEFECT`, driven by a unique
`RULING_HEADING` string per checkpoint. **Verified exact mechanism (not the mechanism CONTEXT.md's
prose implies — see the correction below):**

```python
# tests/test_aa4_run_orchestration_checkpoint_record.py:47
RULING_HEADING = "## Checkpoint — Phase 4 scope (blocking human ruling on two new capabilities)"
# tests/test_aa4_suite_checkpoint_record.py:54-56
RULING_HEADING = (
    "## Checkpoint — Phase 5 vocabulary completeness (blocking human ruling on the D5-01 residual)"
)
```

`_ruling_section(text)` slices from the exact `RULING_HEADING` string onward
(`tests/test_aa4_suite_checkpoint_record.py:83-87`). Because each phase's `RULING_HEADING` is a
distinct literal string, and `_checkpoint_plans()` globs `*-PLAN.md` **only inside that phase's own
`PHASE_DIR`** (`tests/test_aa4_suite_checkpoint_record.py:51,67-80`), the two gates are structurally
incapable of reading each other's SUMMARY. **Correction to the research brief's framing:** I searched
`tests/test_aa4_suite_checkpoint_record.py` for a literal "contains zero references to Phase 4's
plan" assertion and found none — no such assertion exists in that file. The separation is achieved by
**directory scoping + a distinct heading string**, not by a named negative-reference test. Cite the
mechanism this way; do not cite a nonexistent assertion by name.

**For Phase 6's two re-presentations (D4-15 and D5-13):** the same classifier shape must be
instantiated **twice**, each with:
- its own `PHASE_DIR` (or a documents list scoped to *this phase's* own re-presentation record, not
  Phase 4's or Phase 5's `*-PLAN.md`/`*-SUMMARY.md` files, which must not be re-scanned or re-scored
  by a Phase 6 gate — that would be "widening a prior phase's gate", the exact anti-pattern the D6-06
  convention (see `<code_context>` in 06-CONTEXT.md) prohibits),
- its own distinct `RULING_HEADING` (must differ textually from both `"## Checkpoint — Phase 4
  scope..."` and `"## Checkpoint — Phase 5 vocabulary completeness..."`, and from each other),
- the non-vacuity guard (`test_phase_contains_at_least_one_checkpoint_plan`-equivalent) so a deleted
  checkpoint task cannot silently pass an empty iteration.

**Concretely:** Phase 6 is *re-presenting*, not re-litigating, D4-15 and D5-13. The correct new
checkpoint tasks live in Phase 6's own plan (with their own gate `="blocking"` and prohibitions
list), asking the developer to rule now on the same two questions Phase 4 and Phase 5 already framed
non-bindingly. `RULING NOT PERFORMED` remains the only honest state absent a genuine ruling in this
session; per CONTEXT.md's own caveat, if D5-13 is presented and again left unperformed, that must not
be conflated with the 2026-08-30 decline (a distinct occasion) nor read as any answer to the
substance.

### Pattern 4: Inspection-recommendation document (copy the *format*, not the content, from Phase 1)

`.planning/phases/01-github-app-launcher/01-INSPECTION-RECOMMENDATION.md` is the format precedent
mandated for a prepared, non-binding recommendation:
- Frontmatter: `status: RECOMMENDATION ONLY — NOT A RULING`, `prepared_by`, `gate:` naming the exact
  checkpoint task it prepares for.
- An explicit "What this document is, and what it is not" section stating it must not be cited as the
  human half of any criterion and must not be quoted as an approval.
- Per-point verified evidence ("recommend CONFIRM", with the actual command/output shown), separated
  cleanly from the one genuinely-judgement point, which argues both sides before giving a
  recommendation the reader is told to expect to interrogate.
- A closing numbered "what I recommend you do" list ending in "have the ruling recorded verbatim... "
  and a statement of what stays BLOCKED until that happens.

Phase 6's plan should mandate this exact document shape for whatever prepared recommendation
accompanies each re-presented checkpoint (D4-15's own recommendation already exists in
`04-09-SUMMARY.md`'s Checkpoint section and can be largely reused/updated; D5-13's exists in
`05-06-SUMMARY.md`'s Checkpoint section, including the pre-built eight-condition coverage table —
see §Validation Architecture and the D6-07 note below for how that table feeds the eight-conditions
determination).

### Anti-Patterns to Avoid

- **Restating a purity gate's claim as new prose without citing the gate.** CLAUDE.md's own rule:
  every checkable claim needs a named enforcing check. The GATE-02 prose must say "confirmed by
  `test_launcher_import_closure_is_allowlisted`" (etc.), not merely "the launcher makes no network
  calls."
- **Widening a Phase 4/5 gate's scope from Phase 6.** The established convention (`<code_context>`)
  is copy-and-scope, never touch the original. Do not add Phase 6 material to
  `tests/test_aa4_run_orchestration_checkpoint_record.py` or `tests/test_aa4_suite_checkpoint_record.py`.
- **Treating "5/5 → 4/5 → 5/5" as noise to compress.** D6-04/"do not tidy the history" requires
  restating this exact sequence and why it happened (an agent's fabricated ruling, `055f37e936`), not
  just "Phase 1 passed 5/5."
- **Silently regenerating Phase 5's committed golden map as an incidental side effect.** If a new
  Phase 6 file forces `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` to change, that
  regeneration must be its own named, verified task — never an unlogged consequence discovered only
  when the suite goes red.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Byte-for-byte golden comparison with a useful diff | A bespoke `assert produced == golden` | Copy `_first_differing_line_index` / `_diverging_map_message` from `tests/aa4_suite_structural_map.py`/`tests/test_aa4_suite_structural_map.py` | Already handles the `zip_longest` ragged-length case and the trailing-newline/CRLF false-negative (WR-11/WR-G11) |
| Detecting a volatile (drift-prone) key or value in the committed artifact | A new key-name blocklist | Import `contains_volatile_measurement`/`VOLATILE_KEY_MARKERS` from `tests/aa4_suite_structural_map.py` (it is a plain importable module, not a test module) | Already widened twice (WR-10, WR-G10) against real misses (hex ids, ISO timestamps under innocuous keys); a fresh list would reintroduce those exact gaps |
| AST import-closure / forbidden-call purity check | A new analyser for a Phase 6 module (moot — Phase 6 adds no `src/` module) but potentially useful if Phase 6's own generator needs a purity claim | N/A — Phase 6's generator is a `tests/` support module, not a `src/hayes_verify/*` module; it is not subject to `assert_pure` and should not invent a purity claim for itself | Out of scope; do not manufacture a new purity requirement nowhere required |
| Checkpoint ruling-state detection | A bespoke regex over the SUMMARY text | Copy `_summary_state`/`_ruling_section`/`_has_nonempty_line_after` from `tests/test_aa4_suite_checkpoint_record.py`, re-pointed at a new `RULING_HEADING` | Already closes CR-03 (paragraph-scoping) and CR-06 (loop-skip) defects found the hard way in Phase 4/5 |
| Schema conformance | A hand-written key/type checker | `jsonschema.Draft202012Validator` (already imported repo-wide) | Consistent with every other schema in `schemas/`; `additionalProperties: false` is the repo's own convention for closing a governance record's shape |

**Key insight:** every mechanism this phase needs has already been built, proved non-vacuous against
a real defect, and hardened through at least one review round in this exact repository. The
implementation risk in Phase 6 is not "does the pattern work" — it is "does the plan correctly scope
which files a new gate reads, and does it avoid perturbing a closed prior phase's own committed
artifact."

## Common Pitfalls

### Pitfall 1: New `tests/aa4_*.py` / `tests/test_aa4_*.py` files silently break Phase 5's own closed golden gate

**What goes wrong:** `tests/test_aa4_suite_lint.py::_derive_aa4_lint_surface` (search dirs
`("src/hayes_verify", "tests")`, `_LINT_SEARCH_DIRS` at line 93) and
`tests/aa4_suite_coverage_analyser.py::derive_test_surface` (globs `tests/test_aa4_*.py`) both match
on the bare `aa4_*` / `test_aa4_*` filename pattern with **no phase-scoping**. Any new file matching
either pattern is automatically added to `file_surfaces.lint_surface` / `.coverage_test_surface` the
next time `build_structural_map()` runs, which diverges from the already-committed
`tests/fixtures/aa4_suite/aa4_suite_governance_map.json` and fails
`tests/test_aa4_suite_structural_map.py::test_structural_map_matches_the_golden_byte_for_byte` — a
Phase 5 test, not a Phase 6 one, going red because of a Phase 6 file.

**Why it happens:** the two derivation functions were written to be tree-derived (T-2-43's own
mitigation shape) specifically so they *cannot* be gamed by a stale hand-written list — but that same
property means they cannot distinguish "a legitimate Phase 5 file" from "a brand-new Phase 6 file
that happens to share the naming convention."

**How to avoid:** Name Phase 6's own `tests/*.py` generator and gate files **without** the `aa4_` /
`test_aa4_` prefix (e.g. `tests/d8_closure_structural_map.py`,
`tests/test_d8_closure_structural_map.py` — `test_*.py` alone is sufficient for pytest discovery
under `testpaths = ["tests"]`; the `aa4_` segment is not required). `schemas/` is **not** in
`_LINT_SEARCH_DIRS`, so `schemas/aa4_d8_closure_record.schema.json` is safe to name with the `aa4_`
prefix for consistency with every other file in that directory. If the plan instead *chooses* to use
the `aa4_` prefix under `tests/` for naming consistency, it must include an explicit task:
regenerate `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` via the documented command (see
Pattern 1) and re-run `tests/test_aa4_suite_structural_map.py` to green, as its own verified step —
never as an unplanned side effect discovered at suite-run time.

**Warning signs:** `./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_structural_map.py -q`
goes from green to red immediately after a new file lands, with a diff naming
`file_surfaces.lint_surface` or `file_surfaces.coverage_test_surface`.

### Pitfall 2: Colliding with one of the 11 existing name markers (D5-16)

See §G for the full verified list and the recommended safe naming set. A collision breaks a *prior*
phase's file-surface derivation test, not a Phase 6 test — the failure surfaces as "Phase 2/3/4
broke" mid-Phase-6-execution, which is confusing to diagnose if not anticipated.

### Pitfall 3: The credential sweep turning the record itself red (D6-08's real trap)

`tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`
sweeps **every tracked and untracked path** in the repository (via `git ls-files` and
`git ls-files --others --exclude-standard`) for three patterns: `TOKEN_PATTERN`
(`gh[pousr]_[A-Za-z0-9]{36,}`), `FINE_GRAINED_PATTERN` (`github_pat_[A-Za-z0-9_]{40,}`), and
`PEM_PATTERN` (a `-----BEGIN ... PRIVATE KEY...-----END...-----` block, case-insensitive). The
exclusion set is a **pinned 5-entry tuple** (`_PINNED_EXCLUDED_FILES` at
`tests/test_aa4_suite_credential_sweep.py:255`) — a new offending file is a hard failure, not an
auto-exemption. **Correction to the research brief's framing:** the "six patterns" language in
CLAUDE.md's own worked example (`test_no_key_material_in_repository sweeps the phase files for six
patterns`) refers to a *different, narrower* test — `tests/test_aa4_launcher_purity.py:342`'s
`test_no_key_material_in_repository`, which sweeps only Phase 1's own 13 owned files for six literal
substrings (`BEGIN RSA PRIVATE KEY`, `BEGIN PRIVATE KEY`, `BEGIN OPENSSH PRIVATE KEY`, `ghs_`, `ghp_`,
`github_pat_`). The repository-wide sweep relevant to Phase 6 (every new `docs/`, `schemas/`, `tests/`
file Phase 6 adds) is the **three-regex** version in `test_aa4_suite_credential_sweep.py`. Cite the
correct file for the correct claim.

**What Phase 6's prose must avoid:** any string matching the token/fine-grained-PAT shape (36+ or 40+
character suffix after the `gh[pousr]_`/`github_pat_` prefix) and any PEM `BEGIN/END ... PRIVATE
KEY` block, even as an illustrative example. The DPAPI blocker string itself
(`0x8009000B`/`NTE_BAD_KEY_STATE`, and its Win32 name `CryptUnprotectData failed: 2148073483`) does
**not** match any of the three patterns and is safe to quote verbatim (it already appears, unswept,
in the untracked `handoff.md`/`state_update_new.md`). The trap is a hypothetical illustrative token
or key example, not the blocker string itself.

### Pitfall 4: The four untracked D8 source documents cannot be cited as durable evidence on their own

`git status --porcelain -- handoff.md state_update.md state_update_new.md
EMS_HAYES_STATE_2026-08-25_AA4_HANDOFF.md` returns all four as `??` (untracked) — confirmed this
session. Because they are untracked, a future `git clean` (forbidden in this repo per CLAUDE.md, but
not everywhere) or a fresh clone would lose them entirely. If GATE-03's review record needs to state a
claim sourced from one of these four, the specific sentence must be **quoted into the committed
record**, not merely footnoted by filename — otherwise the review record's own authority chain breaks
the moment these files are gone.

## Runtime State Inventory

Not applicable — Phase 6 is not a rename/refactor/migration phase. It reads existing state and writes
new governance prose/artifacts; it renames nothing and moves no runtime-registered identifier.

## Code Examples

### The generator/golden-comparison convention to copy (verified present and green)

```python
# tests/aa4_suite_structural_map.py:251-255 — the one fixed serializer every golden comparison uses
def serialize_structural_map(mapping: dict[str, object]) -> str:
    return json.dumps(mapping, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
```

### The purity-analyser identity guard (copy, do not re-implement `assert_pure`)

```python
# tests/test_aa4_live_runtime_purity.py:51-59 — verified present, collects and passes
def test_purity_analyser_is_the_launcher_gates_analyser():
    assert assert_pure.__module__ == "test_aa4_launcher_purity"
    assert import_closure.__module__ == "test_aa4_launcher_purity"
    assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})
```

### The checkpoint classifier's four states (copy, re-point `RULING_HEADING`)

```python
# tests/test_aa4_suite_checkpoint_record.py:115-141 — verified present
def _summary_state(text: str) -> str:
    section = _ruling_section(text)
    if section is None:
        return "DEFECT"
    has_verbatim = VERBATIM_MARKER in section
    has_not_performed = NOT_PERFORMED_MARKER in section
    if has_verbatim and has_not_performed:
        return "PARTIAL" if PARTIAL_MARKER in section else "DEFECT"
    if has_verbatim:
        return "RULED" if _has_nonempty_line_after(section, VERBATIM_MARKER) else "DEFECT"
    if has_not_performed:
        return "NOT PERFORMED" if _has_nonempty_line_after(section, NOT_PERFORMED_MARKER) else "DEFECT"
    return "DEFECT"
```

## State of the Art

Not applicable in the usual "library evolved" sense — this is a closed, internally-consistent
codebase. The only "state of the art" axis that matters is this repository's own review history:

| Earlier shape | Corrected shape | When changed | Impact for Phase 6 |
|---------------|------------------|---------------|--------------------|
| Ad hoc `'RULING NOT PERFORMED' not in text'` checkpoint check (Phase 2) | Four-state classifier with named `DEFECT` state (Phase 3, D3-29) | Phase 3 | Phase 6's two re-presented checkpoints must use the four-state form, not the two-state predecessor |
| `pytest.skip` inside the classifying loop (pre-CR-06) | Collect `unexecuted`, classify everything, skip last (CR-06) | Phase 4→5 | Copy the post-CR-06 shape; the pre-fix shape silently hides a later DEFECT |
| Hand-written file-surface enumeration | Tree-derived re-check (T-2-43) | Phase 2 onward | Confirms the pattern to copy for Phase 6's own file surface, if it needs one |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | `EMS_HAYES_STATE_2026-08-25_AA4_HANDOFF.md`'s "later bounded Bluto remediation at `50cfb7b3f553...`" genuinely postdates the `handoff.md`-cited original SHA, despite the file's own 2026-08-25 date being *earlier* than `handoff.md`'s 2026-08-27 date | Summary, §E | If the chronology is reversed (i.e., the remediation commit was superseded before `handoff.md` was written, not after), the "conflict" is stale rather than live — but either reading still requires the record to state the discrepancy, not resolve it, so the risk is limited to over-stating urgency, not to the recommended action |
| A2 | The "no eligible release-reviewer identity has ever been published in this repository" inference (from the absence of any `schemas/aa4_release_approver_authority.json` instance file alongside the existing `.schema.json`) reflects real-world provisioning status, not merely this repository's own record-keeping gap | §E, D6-08 | If provisioning happened but was never recorded here, GATE-05's prerequisite-status table would understate readiness; low risk since GATE-05 explicitly must not request/issue anything regardless |
| A3 | The five-vs-four counter mismatch (handoff.md's "Bluto content access: 0" absent from the schema's `note`) is an intentional narrowing by the schema's author, not a drafting omission | §D | If it was an omission, GATE-04's pinned four-counter form is still correct (it must match the frozen `note` field, which the record must not edit either way), so risk is limited to how the discrepancy is *characterized* in prose, not to which values are pinned |

## Open Questions

1. **Does Phase 6 need a `src/hayes_verify/` module at all?**
   - What we know: D6-01/D6-02 describe a generator + pinned artifact + two markdown records. None
     of the reusable precedents (`aa4_suite_structural_map.py`, the checkpoint classifiers) live in
     `src/`; all are `tests/`-owned support modules.
   - What's unclear: whether GATE-04's pin-and-compare gate should live as a `tests/*.py` gate (like
     every existing precedent) or whether the plan intends any `src/` change at all.
   - Recommendation: no `src/` change is needed or implied by any locked decision; the plan should
     treat any proposed `src/` edit as out of scope unless a specific reason emerges during planning
     (there is none in the locked decisions).

2. **Does D6-07's determination require quoting Phase 5's full eight-condition coverage table, or
   summarizing it?**
   - What we know: `05-06-SUMMARY.md` (§ Checkpoint, lines 393-403) already built the complete
     eight-row table mapping each of ROADMAP.md line 175's named conditions to its code(s) and
     covering test, plus the explicit observation that the `ORCH_UNDERLYING_RESULT_*`/
     `ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING` family is a real governed-stop family with codes and
     coverage that is **not** among the eight named conditions.
   - What's unclear: whether GATE-03/D6-07's "recorded determination" should reproduce this table
     verbatim (strongest traceability) or reference it by file+line (shorter, but requires the reader
     to trust an untracked-nothing — this one *is* tracked, `.planning/` is versioned — cross-reference).
   - Recommendation: reproduce the table (or a close paraphrase with the same evidence columns) in the
     Phase 6 record itself, since GATE-01's "reviewer can read a single... record" argues for
     self-containment over cross-referencing into `.planning/`.

## Environment Availability

Skip — Phase 6 has no external dependency beyond the already-verified local interpreter and git.

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | every command in this research and every task in the plan | Yes (verified: `-m pytest`, `-m ruff` both ran) | Python (venv), ruff 0.16.3 | None needed; bare `python` is forbidden per CLAUDE.md (T-1-28) |
| `git` (via `git ls-files`, `git status`) | credential sweep, preservation attestations | Yes (verified: `git status --porcelain`, `git diff --quiet` both ran) | — | None needed |

**Missing dependencies with no fallback:** none.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest (via `pyproject.toml` `[tool.pytest.ini_options]`, unmodified: `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`) |
| Config file | `pyproject.toml` (must not change — D-01 pin, verified `git diff --quiet` exits 0) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest tests/test_<new-phase-6-files>.py -q` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest tests -q` (baseline **711 passed, 0 failed, 0 skipped**, verified this session; identical under `-p tests.aa4_suite_netblock`, also verified this session) |

### What is genuinely checkable here — per GATE criterion

| Criterion | Executable check exists today? | Kind |
|---|---|---|
| GATE-01 (reviewer can read a record) | No, and cannot be — "can a human read prose" is not machine-checkable. A *presence* check (file exists under `docs/`, non-empty, contains required section headings) is the ceiling. | Structural/presence only |
| GATE-02 (no module exceeds static-only scope) | Yes, per-module and per-claim, **except** the promotion-surface claim for Phase 1/2 (§C) | Mostly executable; one residual is "entailed, not directly tested" |
| GATE-03 (each prior gap closed/open, honestly) | Partially. The *disposition vocabulary* (`closed`/`explicitly still open`) can be schema-constrained to an enum; the *correctness* of which value is chosen for gap 1/2/3/4 is a judgement informed by, but not fully reducible to, the cited enforcing evidence (e.g., "dedicated launcher exists" has no test that says "and this is sufficient to call the gap closed" — that sufficiency judgement is D6-05's own point) | Structural constraint on shape; irreducibly human on substance |
| GATE-04 (ledger unchanged, four counters) | Yes for the structured fields (schema conformance, byte-identity of the untouched file); the four-counter pin-vs-note-text match is buildable and verifiable (see below) | Executable |
| GATE-05 (future-request prerequisites, no request made) | Only negatively — a check can assert the record contains no request/authorization-issuing JSON payload, no new `schemas/aa4_one_run_authorization*` file, and no populated `granted_to`/`granted_by`. The prerequisite *checklist's accuracy* (is the release-reviewer schema really unpublished?) is a point-in-time file-existence check, re-runnable, and therefore executable | Mostly executable |

### The sampling risk unique to a records phase, and the non-vacuous form

A presence check ("the record contains a section headed `## Gap Dispositions`") passes on an empty or
wrong-content section. The non-vacuous form for GATE-03's gap-disposition artifact must assert, at
minimum, **all four** of:
1. exactly 4 gap entries are present, keyed by a fixed, enumerable identifier set (no more, no fewer
   — `additionalProperties: false` at the schema root, mirroring every other schema in `schemas/`);
2. each entry's `disposition` is drawn from the exact two-value vocabulary `{"closed",
   "explicitly still open"}` (schema `enum`), never a free-text near-miss like `"Closed"` or
   `"resolved"`;
3. each entry's `enforcing_evidence` field is a non-empty string (schema `minLength: 1`) — presence
   alone is not enough, since an empty string would satisfy a bare `"required"` check; and
4. each entry's `residuals` field is present (may legitimately be an empty list/string for a
   genuinely clean gap, but the **key** must exist, per D6-05's "no verdict stands bare even when
   `closed`" — the field's *presence*, not its non-emptiness, is what a bare `closed` without a
   residuals key would violate).

This four-part shape is the concrete form of "asserting the pinned artifact's four gap dispositions
are drawn from the exact two-value vocabulary AND that each carries a non-empty enforcing-evidence
field AND a residuals field" the research brief asked for.

### The anti-vacuity guard each new gate needs (cite the concrete guard already in this tree)

The classifier tests already model this exactly:
`tests/test_aa4_suite_checkpoint_record.py::test_phase_contains_at_least_one_checkpoint_plan` —
"Without this assertion, deleting the checkpoint task from every plan in the phase would make
[the main gate] pass by iterating nothing." Phase 6's structural-map test and gap-disposition test
each need their own version: assert the derived collection (module list, gap-entry list, checkpoint
list) is non-empty *before* asserting properties about its members, exactly as
`tests/test_aa4_suite_structural_map.py::test_the_committed_map_carries_the_expected_structural_properties`
already asserts `set(reason_codes) == expected_codes` (never merely `len(reason_codes) > 0`) and
`assert exclusions, "credential_sweep_exclusions is empty -- vacuous exclusion list"`.

### Negative controls (name them, per this repo's own convention)

- **Golden-comparison gate:** `tests/test_aa4_suite_structural_map.py::test_a_trailing_byte_only_divergence_is_diagnosed_by_name`
  and `::test_a_diverging_line_divergence_names_the_line_and_shows_both_sides` are the exact negative
  controls to copy — construct two known-different strings and assert the diagnostic message names
  the actual divergence, not merely that inequality was detected.
- **Pin-vs-derived divergence gate (GATE-04's counter match):** the negative control is a synthetic
  record whose pinned counter (e.g. `"issued_tokens": 1`) does **not** match the frozen note text's
  `"issued tokens 0"` substring/parse, asserted to fail the comparison — mirroring
  `tests/test_aa4_suite_structural_map.py:269-271`'s pattern of driving the predicate against known
  offending input before trusting it against the real committed file.
- **Volatility guard reuse:** if Phase 6's artifact reuses `contains_volatile_measurement`, its
  existing non-vacuity controls (`tests/test_aa4_suite_structural_map.py:268-336`) already cover it;
  no new control is needed unless Phase 6 introduces a genuinely new volatile-shaped field.

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| GATE-01 | Record exists, is under `docs/`, non-empty, carries required section headings | structural/presence | `./.venv/Scripts/python.exe -m pytest tests/test_<new>_docs_presence.py -q` (new) | ❌ Wave 0 |
| GATE-02 | Each of the 4 modules' scope claims cites an existing, passing gate | citation-integrity (new gate, pattern-copy of `test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist`, `tests/test_aa4_run_orchestration_purity.py`) | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_launcher_purity.py tests/test_aa4_live_runtime_purity.py tests/test_aa4_real_evidence_purity.py tests/test_aa4_run_orchestration_purity.py tests/test_aa4_suite_offline.py -q` | ✅ (all cited gates already exist and pass, verified this session) |
| GATE-03 | Gap-disposition artifact shape + non-vacuous content | schema conformance + structural (new) | `./.venv/Scripts/python.exe -m pytest tests/test_<new>_structural_map.py -q` (new) | ❌ Wave 0 |
| GATE-04 | Ledger structured fields byte-unchanged; pinned counters match note text | conformance + new pin-vs-derived gate | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_one_run_authorization_artifact.py tests/test_<new>_structural_map.py -q` | Partial — authorization tests exist (✅); pin-vs-note gate is new (❌ Wave 0) |
| GATE-05 | Non-goals section present; no request payload written; prerequisite table reflects current file-existence facts | structural + file-existence assertions (new) | `./.venv/Scripts/python.exe -m pytest tests/test_<new>_docs_presence.py -q` (new) | ❌ Wave 0 |

### Sampling Rate
- **Per task commit:** the quick run command for the file(s) that task touched.
- **Per wave merge:** `./.venv/Scripts/python.exe -m pytest tests -q` (must stay at or above 711;
  a regression is never absorbed).
- **Phase gate:** full suite green, plus a scoped `ruff check` on exactly the new files, before
  `/gsd:verify-work`.

### Wave 0 Gaps
- [ ] `tests/d8_closure_structural_map.py` (or chosen non-`aa4_`-prefixed name) — the generator (§Pattern 1)
- [ ] `tests/test_d8_closure_structural_map.py` — golden-comparison + structural-property + volatility-guard tests
- [ ] `tests/test_d8_closure_checkpoint_record.py` (or two files, one per checkpoint) — D4-15/D5-13 re-presentation classifiers, each with its own `RULING_HEADING`
- [ ] A presence/structural test over the two `docs/*.md` records (headings, non-emptiness, required-section checks)
- [ ] The pin-vs-note-text comparison for GATE-04's four counters, with its negative control

*(No pytest framework install gap — pytest, ruff, and jsonschema are all already present and pinned.)*

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---|---|---|
| V2 Authentication | No | Phase 6 authenticates nothing; it is offline prose + a JSON artifact |
| V3 Session Management | No | N/A |
| V4 Access Control | No | N/A |
| V5 Input Validation | Yes, narrowly | `jsonschema.Draft202012Validator` with `additionalProperties: false` for the new artifact's schema, matching every existing AA4 schema |
| V6 Cryptography | No | Phase 6 must not touch DPAPI, key material, or any credential; see Pitfall 3 |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---|---|---|
| Agent fabricates a human ruling (the Phase 1 precedent, `055f37e936`) | Repudiation/Spoofing | The four-state classifier's `DEFECT` state + `test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker` (pattern to copy, `tests/test_aa4_suite_checkpoint_record.py:331-349`) — sweeps for approval-asserting prose without the `DEVELOPER RESPONSE (VERBATIM):` marker |
| A record asserts a control that does not exist | Tampering/Repudiation | CLAUDE.md's own rule: every `mitigate` row must name an existing or task-created check; the review record's every scope claim must cite a real, collected, passing test by exact name (§C) |
| Pinned counter/disposition value drifts from its derived or source-of-truth counterpart | Tampering | New pin-vs-derived divergence gate (§Pattern 2, §Validation Architecture negative control) |
| New file collides with one of the 11 name markers / 2 fixture-dir prefixes | Tampering (of a prior phase's gate, unintentional) | Name-collision check before commit (§G); re-run the prior-phase file-surface gates as part of the same commit |
| The record itself trips the credential sweep | Information Disclosure (false-positive direction: a control firing correctly, but blocking the phase) | Avoid writing any token/PAT/PEM-shaped string in prose (Pitfall 3); if illustration is unavoidable, add the new file to `_PINNED_EXCLUDED_FILES` in `tests/test_aa4_suite_credential_sweep.py` as its own explicit, reasoned task — never silently |
| Editing `schemas/aa4_one_run_authorization.json` | Tampering | D6-09 forbids it outright; `tests/test_aa4_one_run_authorization_artifact.py` already pins its structured fields — a plan task must include a "confirm byte-unchanged" verification step (`git diff --quiet -- schemas/aa4_one_run_authorization.json`) |
| Scope creep into a D9 request template/skeleton | Elevation of Privilege (governance sense — issuing something not authorized) | D6-08's explicit non-goals section + a structural check asserting no new `schemas/aa4_one_run_authorization*.json` instance and no populated `granted_to`/`granted_by` anywhere in the new artifact |

## Sources

### Primary (HIGH confidence — direct file reads and executed commands, this session)
- `tests/aa4_suite_structural_map.py`, `tests/test_aa4_suite_structural_map.py`,
  `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` — full read
- `schemas/aa4_sealed_run_record.schema.json`, `src/hayes_verify/aa4_run_record_sink.py` (class/def
  enumeration) — read
- `tests/test_aa4_suite_checkpoint_record.py` (full), `tests/test_aa4_run_orchestration_checkpoint_record.py`
  (RULING_HEADING + non-vacuity assertion spot-check) — read
- `.planning/phases/01-github-app-launcher/01-INSPECTION-RECOMMENDATION.md` — full read
- `tests/test_aa4_launcher_purity.py`, `tests/test_aa4_live_runtime_purity.py`,
  `tests/test_aa4_real_evidence_purity.py`, `tests/test_aa4_run_orchestration_purity.py`,
  `tests/test_aa4_suite_offline.py` — read + `pytest --collect-only` executed, all cited functions
  confirmed to exist and collect
- `schemas/aa4_one_run_authorization.json`, `schemas/aa4_one_run_authorization.schema.json`,
  `tests/test_aa4_one_run_authorization_artifact.py` — full read
- `handoff.md`, `state_update.md`, `state_update_new.md`, `EMS_HAYES_STATE_2026-08-25_AA4_HANDOFF.md`
  — full read; `git status --porcelain` confirms all four untracked
- `.planning/phases/0{1,2,3,4}-*/0{1,2,3,4}-VERIFICATION.md` — grepped and spot-read for scores,
  correction notices, WR-02/WR-06 exact text
- `.planning/phases/04-run-orchestration/04-09-SUMMARY.md`,
  `.planning/phases/05-fixture-test-suite-static-verification/05-06-SUMMARY.md` — Checkpoint sections
  read in full, including the eight-condition table
- `schemas/aa4_ctrl039_target_binding.json`, `schemas/aa4_release_approver_authority.schema.json` —
  full read; confirmed no `aa4_release_approver_authority.json` instance file exists (`ls schemas/`)
- `AUTHORITY.md` — read, confirms the "EMS authoritative set" language GATE-02(c) uses
- `.planning/ROADMAP.md`, `.planning/REQUIREMENTS.md`, `.planning/STATE.md`, `.planning/PROJECT.md`,
  `.planning/v1.0-MILESTONE-AUDIT.md`, `.planning/phases/06-d8-gate-closure/06-CONTEXT.md` — read
- Commands executed this session: `./.venv/Scripts/python.exe -m pytest tests -q` (711 passed),
  `./.venv/Scripts/python.exe -m pytest tests -q -p tests.aa4_suite_netblock` (711 passed),
  `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` (exit 0),
  `./.venv/Scripts/python.exe -m ruff --version` (0.16.3), `ls docs` (does not exist),
  `git status --porcelain -- handoff.md state_update.md state_update_new.md
  EMS_HAYES_STATE_2026-08-25_AA4_HANDOFF.md` (all four `??`)

### Secondary (MEDIUM confidence)
- None — every claim above was either a direct read of a committed/tracked file, a direct read of an
  untracked-but-present source document (with its untracked status itself verified), or an executed
  command's actual output.

### Tertiary (LOW confidence)
- None.

## Metadata

**Confidence breakdown:**
- Standard stack / reusable patterns: HIGH — every cited function was located, read, and (where a
  test) confirmed collectible via `pytest --collect-only`.
- Architecture: HIGH for the copy-pattern recommendations; MEDIUM for Pattern 2 (pin-vs-derived
  divergence gate) since it is genuinely new design, not a copy, and its exact shape is Claude's
  Discretion per CONTEXT.md.
- Pitfalls: HIGH — the name-marker collision mechanism and the credential-sweep mechanism were both
  read at the source-code level, not inferred from prose.
- Source-document conflicts (§E, target revision, ledger counters): MEDIUM — the conflict is real and
  directly quoted from both sides, but resolving *which* source is correct is explicitly out of this
  milestone's authority, so confidence is in "a conflict exists and must be stated," not in "here is
  the correct value."

**Research date:** 2026-08-31
**Valid until:** This is a closed-codebase archaeology research pass over a repository whose Phases
1-5 are complete and whose only remaining phase is this one. It does not go stale on a calendar; it
goes stale only if a plan or quick-task edits any of the cited files before Phase 6 executes. Re-grep
the cited function/line numbers immediately before planning if more than a few commits have landed
since 2026-08-31.
