# Phase 15 — Authority Resolution & Discovery: Decision Record

**Status:** Closed decision record. Every choice below was already made by the developer in
`15-CONTEXT.md`, or by ruling during `/gsd:plan-phase 15`, before this document was written — this
is the written-record transcription CONTEXT.md § Specific Ideas requires ("write the reconciliation
down rather than silently picking"), not a recommendation awaiting a ruling. Each row below cites
`15-CONTEXT.md` for the decision's provenance, and no row here records a ruling that was not given.

**Genre note**, following `10-BOUNDARY-DECISIONS.md`'s own precedent: this document does not carry
an agent-prepared-recommendation banner, because every choice it records was already made. It is one
of two artifacts discharging CONTEXT.md § Specific Ideas' three written-record obligations — the
other is `15-COMPONENT-INVENTORY.md` §§ 2-3, cross-referenced rather than duplicated in § 6 below.

**Rule applied throughout.** Per `CLAUDE.md` § Threat models, a row asserting that something is
enforced names the executable check that enforces it. A row with no named check says so plainly.

**No checkpoint was performed in this phase.** Every plan in Phase 15, including this one, is
`autonomous: true`. Nothing in this document records a human ruling on a `checkpoint:human-verify`
or `checkpoint:decision` gate, because no such gate was reached. Where this document quotes a
developer ruling, it quotes `15-CONTEXT.md`'s own recorded text verbatim — a plan-time ruling given
during `/gsd:plan-phase 15`, not a checkpoint ruling given during execution.

---

## 1. Why this document exists

Phase 15 took several decisions during planning and execution that a later auditor, reading only the
shipped code, could plausibly read as an error or an omission: three items explicitly left to
Claude's discretion, a vocabulary substitution that swaps one allowlisted verb for another, three
items deliberately left undecided for a later phase, and a widening of a closed prior-phase gate.
`15-CONTEXT.md` § Specific Ideas names the general pattern — *"where two documents disagree, write
the reconciliation down rather than silently picking"* — and states plainly that this phase must not
settle Phase 16's headline number. This document is where each of those decisions is written down.

The three written-record obligations `15-CONTEXT.md` § Specific Ideas names are discharged across
this document and `15-COMPONENT-INVENTORY.md` §§ 2-3: the 17-vs-14 component reconciliation lives in
`15-COMPONENT-INVENTORY.md` § 2 (cross-referenced in § 6 below, not duplicated), the git-vs-draft-
naming override lives in § 6 below, and the `UNRESOLVED` fourth state lives in
`15-COMPONENT-INVENTORY.md` § 3 (cross-referenced in § 6 below).

---

## 2. The three Claude's-Discretion rulings

Provenance: `15-CONTEXT.md` § "Claude's Discretion" — *"The user explicitly left these three to me;
recording them so they are not silently decided."*

### 2.1 The dirty-path count's authoritative field

`../ems` carries `dirty_path_count_raw = 116` dirty paths at plan time and at this plan's own
execution time (measured fresh: `git -C ../ems status --porcelain | wc -l` returns `116`, unchanged
across the whole phase). Of those, `8` are `.pytest-*` scratch directories
(`git -C ../ems status --porcelain | grep -c "pytest"` returns `8`), giving
`dirty_path_count_filtered = 108`. Both numbers are recorded on every source-ledger's EMS row (per
`generated/demo/demo_0_authority_record.json`'s `ems` block, composed by plan `15-08`); the field
`authoritative_dirty_path_count_field` names `dirty_path_count_raw` as authoritative.

**Three reasons, per `15-CONTEXT.md`:**

1. Raw is a mechanical git fact requiring no judgement — it is exactly what `git status --porcelain`
   reports, with no filtering logic that could itself be wrong.
2. Research assumption A5 warns the `.pytest-*` category may not be exhaustive among the (at plan
   time) 114 untracked paths — a filtered figure as authority would rest on an unprovable
   exhaustiveness claim about what else might legitimately be filtered.
3. AUTH-01's stated purpose — *"so a reader can tell what was **not** included"* — is served by the
   maximal figure with the refinement recorded beside it, not by presenting only the smaller number.

**Enforcing check:** plan `15-08`'s
`tests/test_demo0_authority_record.py::test_both_dirty_counts_are_present_and_the_authoritative_one_is_named`.

### 2.2 Read failure versus genuine absence

A cited source path that cannot be read and a cited source path that genuinely does not exist are
two distinct reason codes under one classification, never conflated into a single state:
`SOURCE_READ_FAILED` and `SOURCE_PATH_ABSENT`, both `UNRESOLVED`-class per D15-11, with the
read-failure row outranking the absence row in precedence — so an unreadable `../ems` path can never
be silently recorded as "this source does not exist." On the component-discovery side the same
distinction is the `unresolved` status, never `absent`, per D15-16's own ruling that absence must be
measured, not inferred from a search budget.

**Enforcing checks, both named:**

- `tests/test_demo0_source_classifier.py::test_a_read_failure_and_a_missing_path_are_both_unresolved_with_distinct_reasons`
  (plan `15-02`).
- `tests/test_demo0_component_discovery.py::test_a_failed_search_is_unresolved_and_never_absent`
  (plan `15-06`).

### 2.3 The full-suite run budget

Exactly one full-suite run for the whole phase, taken at the phase gate — this plan's Task 3 (§ 7
below records the actual runtime observed). Suite runtime was measured between 8.5 and 30 minutes in
this same tree on the same day (`15-CONTEXT.md`, citing the same-day measurement history); plans
`15-01` through `15-08` each used targeted per-file runs and cited the standing baseline rather than
re-running the full suite, so no plan before this one spent any part of the budget. § 7 below records
this plan's own run.

---

## 3. The `tag` → `describe` allowlist substitution

`15-RESEARCH.md` § Guidance #5 recommended a six-verb allowlist containing `tag`. **D15-18 rules
that "latest tag" means `git describe --tags --abbrev=0`** — the most recent tag reachable from
HEAD — not `git tag --sort=-creatordate`, which can name a tag on an unrelated branch with no
relationship to the commit being pinned as authority. `describe` therefore replaced `tag` in the
declared six-verb allowlist, keeping the verb count at six:
`{status, describe, rev-parse, cat-file, ls-files, check-ignore}`.

**Both commands return the same value.** Measured at plan time and re-measured fresh for this
document: `git -C ../ems describe --tags --abbrev=0` and `git -C ../ems tag --sort=-creatordate |
head -1` both return `ems-v0.6.0-wave2c`. A value assertion therefore cannot distinguish the D15-18
command from the rejected one — which is why plan `15-01`'s
`test_the_latest_tag_field_records_the_describe_command_that_produced_it` pins the captured
**argv**, not the returned value, and why the record carries an `ems.tag_command` field naming which
command actually ran.

**Secondary benefit.** `git tag <name>` (no further arguments) creates a tag — `tag` sits in plan
`15-01`'s declared `_WRITE_VERBS` set as a write-capable verb in its general form, even though the
specific read-only invocation `git tag --sort=-creatordate` used by this project is read-only.
`describe` has no write-capable form at all, making it the strictly read-only choice independent of
argument shape.

---

## 4. What this phase deliberately did not decide

Three items, each with the phase that owns it. `15-CONTEXT.md` § Specific Ideas states the general
rule this section follows: *"Phase 15 must not settle Phase 16's headline number."*

- **What `classification_status: PROVISIONAL` does to `demo_eligible`** — owned by **Phase 16
  (CTRL-03)**. D15-06 records the fact as its own distinctly-named field
  (`content_declared_status`, populated by plan `15-08`) and stops there. `15-CONTEXT.md` states
  plainly that ruling here would plausibly drive `demo_eligible_count` to zero across all 80 rows,
  since the entire control identity derives from the one file (`registry/control_catalog.yaml`)
  that declares `classification_status: PROVISIONAL` — that is Phase 16's headline number and must
  not be settled by a Phase 15 side effect.

  **Measured correction.** `classification_status` is a **per-control row field** inside
  `registry/control_catalog.yaml`'s `controls` list, not a file-level field, as `15-CONTEXT.md`'s
  phrasing (*"the primary source declares `classification_status: PROVISIONAL`"*) could be read to
  suggest. Plan `15-08`'s `_uniform_control_classification_status` helper reads all 80 per-control
  values and rolls them up to a single `content_declared_status` string only because they are
  measurably uniform today (all 80 agree on `PROVISIONAL`); the helper returns `None` rather than
  guessing if the 80 rows ever disagree, per `15-08-SUMMARY.md`'s own key-decisions record.

- **The Hayes published/candidate registry delta in both directions** — owned by **Phase 16
  (CTRL-05)**. This phase classifies sources (`PUBLISHED`/`CANDIDATE`/`ACTIVATED`/`UNRESOLVED`); it
  does not measure the `wave2d_evaluator_registry_v1_5.json`-versus-`v1_8`-family delta. Orchestrator
  finding B (carried into `15-08-SUMMARY.md`'s Deviations) additionally disclosed that
  `registry/wave2d_evaluator_registry_v1_8.json` itself — not only its `_draft` variants — is
  untracked on this branch and therefore would classify `CANDIDATE`/`SOURCE_UNTRACKED` if ever
  added to the cited-source ledger; it was not added, per instruction not to widen the ledger
  unilaterally. Left for Phase 16 to reconcile.

- **Whether a control-name mismatch between `registry/control_catalog.yaml` and
  `registry/wave2d/scope.json` is itself a finding** — the population gate (plan `15-04`) compares
  ID sets only, never control names. Available as a bonus signal if Phase 16 wants it; not pursued
  here.

---

## 5. The enforced-claim gate widening (D15-12), recorded as a strengthening

This plan's Task 1 widened `tests/test_portfolio_enforced_claim_gate.py::_SWEPT_MODULE_STEM_GLOBS`
from a 2-tuple (`("portfolio_*.py", "stream_*.py")`) to a 3-tuple
(`("portfolio_*.py", "stream_*.py", "demo0_*.py")`), bringing `src/hayes_verify/demo0_*.py` inside
CONTROL-03's continuous enforced-claim gate for the first time. `_SWEPT_MODULE_STEMS` gained the
five `demo0_*` stems (`demo0_git_reader`, `demo0_source_classifier`, `demo0_population_gate`,
`demo0_component_discovery`, `demo0_authority_record`), and the swept-module count literal moved
from its Phase-11 value of `8` to the tree-derived value of `13` (8 + 5) in every place it appeared
— including a fifth edit locus this plan's own PLAN.md did not enumerate; see the Deviations section
of `15-09-SUMMARY.md` for the measurement that found it.

All edits landed in one commit (`30afb959a0`), per D15-12's own stated risk that the declared
constant and the actual discovery code must never move independently or they silently diverge.

The cited test function name, `test_the_swept_module_surface_equals_the_declared_eight_modules`, was
**deliberately preserved, not renamed** — it is cited by identifier in five closed Phase 11
documents (`11-02-PLAN.md`, twice, including the T-11-02-a threat register row;
`11-CLAIM-INVENTORY.md`; `11-SECURITY.md`, the T-11-02-a mitigation cell; `11-VALIDATION.md`;
`11-VERIFICATION.md`). Renaming it would invalidate five closed citations — the same class of
breakage the Lane E append-only rule exists to avoid. Its own docstring now states why the "eight"
in its name no longer matches the 13-module surface it checks.

**The TEST-03 position, stated explicitly:** widening *coverage* is strengthening; TEST-03 forbids
weakening an existing test, not strengthening it. No assertion in
`tests/test_portfolio_enforced_claim_gate.py` was deleted, relaxed, skipped, or xfailed by this
widening — every changed assertion line replaces one literal value with a larger one that reflects
the correctly widened surface (a 2-tuple with a 3-tuple; `== 8` with `== 13`, twice). The widened
gate then caught two real offenders on its first run against `demo0_source_classifier.py` — its
`ADMISSIBLE_AUTHORITY_CLASSIFICATIONS` and `_DRAFT_NAME_RE` constants both carried attached comments
using claim-phrase vocabulary (`duplicated`, `hand-verified`) with no resolvable `# enforced-by:`
marker. Per this plan's own action text, the module's comments were reworded rather than the gate
weakened; see `15-09-SUMMARY.md` for the fix.

---

## 6. Cross-references, not duplicates

- **The 17-vs-14 component reconciliation** — `15-COMPONENT-INVENTORY.md` § 2 (D15-14). Not
  duplicated here: two copies of the same arithmetic would be two things to keep in sync.
- **The `UNRESOLVED` fourth state and the six component statuses** —
  `15-COMPONENT-INVENTORY.md` § 3 (D15-11).
- **The four signature resolutions** (components 2, 9, 12, 16) — `15-COMPONENT-INVENTORY.md` § 1.
- **The PM-01..PM-09 mutant registry** — `15-MUTATION-LEDGER.md`.
- **AUTH-02's RED capture** — `15-RED-OBSERVATIONS.md` (plan `15-03`'s mandated RED-first
  observation against the two real, untracked D15-10 fixtures).

**The `_draft`/`.draft` matcher override (D15-07), and why it exists.** AUTH-02's literal wording
names only the `_draft` naming convention as a `CANDIDATE`-demoting trigger. D15-07 requires the
matcher to also catch the `.draft` form, because the single live collision in `../ems` —
`config/license_compliance_policy.draft.yaml` — is tracked and clean (so `PUBLISHED` by the git
rule) and is a `.draft.yaml` form, not `_draft`. A matcher written to AUTH-02's literal `_draft`-only
wording would have missed this file silently, demoting nothing when D15-07 requires a demotion. The
override is enforced by plan `15-02`'s
`tests/test_demo0_source_classifier.py::test_the_draft_matcher_demotes_the_real_ems_collision_by_name`,
which pins `../ems/config/license_compliance_policy.draft.yaml` by name, not by a synthetic
stand-in.

---

*§ 7, "The phase's full-suite measurement", is written by this plan's Task 3, after the phase's one
budgeted full-suite run completes — not before. It is appended below once that run has been taken and
reconciled arithmetically.*
