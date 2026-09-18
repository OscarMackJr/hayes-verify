# Phase 22 — Context

**Written by the orchestrator (an agent), 2026-09-17.** Every decision below is an **agent
decision**, taken under the developer's standing ruling of 2026-09-17 that phases 22, 24, 25 and 26
run unattended and execution stops only at the blocking human gates in Phase 23 and Phase 27. None
of it is a developer ruling, and nothing here may be cited as one. Where a decision applies an
existing developer ruling, the ruling is quoted and its source named; where it goes beyond one, that
is stated plainly.

**Settled inputs, never re-opened:** the v4.0 milestone start rulings Q1-Q15; D20-17..D20-20;
D21-01..D21-16a; and the twenty checkpoint items the developer ruled on 2026-09-17, recorded in
`21-CHECKPOINT-CONTRACTS-REVIEW.md` at commit `683372fbed4ded42150f82d294af25c9ad0c803a`.

## Phase goal, restated

Repository classification and effective applicability for a declared fixture target resolve only
from the developer-confirmed EMS commit's committed objects, cite the rule sources they were derived
from, and never default to a supported or not-applicable outcome on missing or unresolvable input.

Requirements: APPLIC-01, APPLIC-02, APPLIC-03. Success criteria 1-3 as written in the ROADMAP.

## What the codebase already provides (measured at HEAD, 2026-09-17)

- **AUTH-02's source classifier** is `src/hayes_verify/demo0_source_classifier.py`: pure, no
  subprocess, no filesystem read. `classify_source` takes six already-resolved booleans and returns
  one of exactly four states (`PUBLISHED`, `CANDIDATE`, `ACTIVATED`, `UNRESOLVED`);
  `eligibility_authority_admission` admits only `PUBLISHED` and `ACTIVATED`, refusing the other two
  by named reason code. Its row 0 refuses any non-`bool` fact as a read failure — an unmeasured fact
  is never coerced by truthiness. That is the behaviour criterion 2 needs, already built.
- **No applicability resolver exists.** The only hits for applicability vocabulary in `src/` are the
  closed outcome enum in `demo1a_contracts.py` and an unrelated Markdown placeholder in
  `demo1a_reconciliation.py`.
- **The citation shape Phase 22 must feed already exists**, shipped by Phase 21:
  `schemas/demo1a_assessment_package.schema.json` requires, for a `NOT_APPLICABLE` outcome, at least
  one `applicability_rule_citations` entry and a null authority-gap reason (D21-02).
- **`demo1a_git_reader.py` cannot produce the classifier's input shape.** Its four-verb allowlist
  (`cat-file`, `rev-parse`, `for-each-ref`, `merge-base`) is pinned by equality and the module is a
  closed surface. It has no status/ls-files/check-ignore verb and no `path_git_state` equivalent.
  It can answer "does this path exist as a blob in this commit's tree" from the verbs it already has.
- **`demo0_git_reader.py` can**, with six verbs including `status`, `ls-files` and `check-ignore`,
  and it already targets `../ems`. `demo0_control_support_matrix._load_ems_source` composes it with
  the classifier against EMS today — but its classification step reads EMS's **live working tree**,
  not the pinned commit.

## Agent decisions

### D22-01 — Classification facts come from the pinned commit's committed objects only

**Decision.** Phase 22 derives its classification facts from the tree of the developer-confirmed EMS
commit, through `demo1a_git_reader`'s existing four verbs. It does **not** reuse
`demo0_git_reader.path_git_state`'s live working-tree read for the classification step, and it does
not widen any allowlist.

**Why this is application, not invention.** The decision record the developer approved on 2026-09-17
states, of the EMS pin: *"Only committed objects at the pinned commit would ever be read by any
DEMO-1A code consuming this pin; no DEMO-1A module reads `../ems`'s working tree"*
(`21-DECISION-RECORD.md` § D1). Phase 22 is DEMO-1A code consuming that pin. Reusing the Phase 16
live-state shape would make that recorded sentence false, and a phase whose whole subject is
"never resolve from unconfirmed authority" cannot begin by reading unconfirmed state.

**Consequence, stated rather than hidden.** `demo0_control_support_matrix`'s composition is a
structural precedent, not a liftable implementation. Phase 22 must build a small adapter that maps
"present as a blob in the pinned tree / absent / unreadable" onto `classify_source`'s six booleans.
`classify_source` and `eligibility_authority_admission` are **not** reimplemented, touched or
wrapped in new logic — that is what criterion 1's "rather than a reimplementation" protects, and the
adapter is the input producer, not a second classifier.

### D22-02 — Phase 22 mints its own EMS pin record rather than depending on a coincidence

**Decision.** Phase 22 reads the pin from the supported-control profile's `ems_pin.ems_commit` field
(the shape Phase 21 shipped), and a named test asserts that value equals the pin the developer
confirmed at D1. It does not import `demo0_git_reader.RECORDED_EMS_PIN` as its source of truth.

**Why.** `RECORDED_EMS_PIN` is a Phase 15 constant that currently holds the same SHA the developer
confirmed at D1 — but only because `../ems` has not moved. Nothing in the tree asserts the two are
meant to be equal. A future Phase 15/16 re-measurement would then silently move what Phase 22
trusts, with no test failing. An equality the code depends on must be asserted, not inherited.

### D22-03 — No new schema; no new `demo1a_` module name reusing a discovery token

**Decision.** Phase 22 ships no new `schemas/demo1a_*.schema.json`. Its resolver returns data shaped
to the `applicability_rule_citations` contract the package schema already defines. New module and
field names avoid `applicability_state`, `run_evaluation`, `EvaluatorRegistry`,
`collect_repository_evidence` and `live_evaluat` entirely, and no new schema `$id` may contain
`result` or `evidence`.

**Why.** Those five tokens are pinned in `tests/test_demo1a_reconciliation.py`, and
`applicability_state` is matched as a bare substring anywhere in any `src/hayes_verify/demo1a_*.py`
file — a docstring mention is enough. A phase about applicability is the most likely phase in the
milestone to reach for that exact word. The collision has already happened once, in Phase 16. Adding
a schema whose `$id` contained `result` or `evidence` would likewise flip a discovery component from
`FOUND` to `MOVED`. Both failures surface only in the full reconciliation test file, not in a new
plan's own tests, so the cheapest defence is not to use the names.

### D22-04 — The resolver refuses in the house shape, with a closed ordered code tuple

**Decision.** The resolver exposes a closed, ordered tuple of refusal/resolution codes with
first-match-wins precedence, a terminal unresolved state that is never `NOT_APPLICABLE` and never
supported, a `raise` for caller precondition failure kept distinct from a returned refusal code, and
a `CAPABILITY_CONTROL_GATES`-style AST-checked binding of each declared control to the named test
that gates it.

**Why.** This is the shape `demo1a_profile_consumption_gate.py` already uses and that CLAUDE.md's
threat-model rule demands: a control named in a docstring but wired to no test must fail loudly. The
Phase 21 review found three fail-opens in a gate a value-probing verifier had passed 15/15, so the
structural binding is not ceremony.

### D22-05 — origin/main rows are not drawn on, as my decision rather than by extending D6

**Decision.** Phase 22's resolver draws on no `origin/main` row, and each considered row is recorded
with why.

**Scope note, deliberately narrow.** The developer's D6 ruling — verbatim `"A1 — Draw on no row
(Recommended)"` — was asked about **the contracts**. Reading it as also governing Phase 22's
implementation would widen a ruling beyond the question that was put. I am not doing that. I reach
the same conclusion on my own evidence: the nearest origin/main analogue,
`schemas/effective_applicability_snapshot.schema.json`, was judged `reference-only` in Phase 20 and
its Phase 21 row already reasons that DEMO-1A's applicability resolution is Phase 22's own work. If
a later phase wants to draw on an origin/main row, that is a fresh question for the developer, not
something this record settles.

### D22-06 — Every resolved applicability cites its rule sources, proven by a non-vacuous test

**Decision.** A resolution carries the EMS rule sources it was derived from, each cited by commit,
path and blob id, and a named test proves the citation set is non-empty for every resolved
applicability and that the check fires when a citation is removed.

**Why.** Criterion 3 otherwise passes vacuously on a resolver that resolves nothing. The Phase 21
pattern — every sweep paired with a planted-failure leg — is what makes the difference between a
check and a claim.

## Open for the developer, not decided here

- Whether a later phase may draw on an origin/main row for implementation (D22-05's scope note).
- Whether `RECORDED_EMS_PIN` should be retired in favour of a single milestone-wide pin record, which
  touches Phase 15/16 surfaces this phase does not own.

## Binding constraints carried into planning

`21-01-PLAN.md` § Repository overrides 1-18 bind every plan in this phase as they did in Phase 21:
the bound interpreter, the protected worktree and hand-revert path, no history operations, no live
access, one pytest process at a time with no `--basetemp`, the DEMO-0 regression after any module or
schema change, the full `tests/test_demo1a_*.py` glob at plan end, explicit-path commits, no
tracking helpers, and measurement wins over a pre-registered literal.

Known carried debt, not this phase's to fix: the line-length carve-out drift (developer ruling
"Carry as disclosed debt"), review Warnings WR-01 and WR-02, and `21-REVIEW-PACKET.md`'s
seven-versus-eight refusal-code divergence, which is deliberate.

## Developer rulings, 2026-09-18

**These two are the developer's own**, obtained through the orchestrator's own AskUserQuestion in
the main session and recorded verbatim; nothing was relayed through a subagent. They are not agent
decisions and are not covered by the standing unattended ruling — they were put to the developer
because the first touches a contract approved at the Phase 21 blocking checkpoint, which no agent
may re-open on its own judgement.

### D22-07 — The milestone proceeds; unresolved is the honest result

**Question as asked:** At the pinned EMS commit, every control is schema-locked to
APPLICABILITY_UNRESOLVED, so DEMO-1A would resolve nothing for any target. How should the milestone
proceed?

**Options offered, in order:** `Build it; unresolved is the honest result`; `Re-open the target
contract at a checkpoint`; `Build it, and plan the resolution path`

**Option selected (verbatim):** "Build it; unresolved is the honest result"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-18;
not relayed through any subagent.

**What this settles.** Phases 22-27 proceed as specified. The C1-approved target contract is NOT
re-opened and no amendment checkpoint is raised. DEMO-1A's expected demonstration is a correct
governed stop — zero resolved controls, a run status of `NO_CONTROL_RESOLVED`, and every refusal
citing the EMS reason it was derived from. A later phase that finds itself wanting to change this
must ask the developer afresh; this ruling authorises building, not re-opening.

**Measured basis, verified by the orchestrator at the pinned commit
`62a8955dc28d9458cd1167fad314926e057c31fc`, not taken from the research report:** EMS's own
`schemas/archive_assessment_applicability_authority.schema.json` declares
`default_applicability_result` as `{"const": "APPLICABILITY_UNRESOLVED"}` and `not_applicable_rule`
as `{"type": "null"}`; the substring `APPLICABLE"` does not occur in that schema at all. All 80
control entries carry those values. Each entry names eight `classification_prerequisites`
(production, internet_exposed, contains_customer_data, ai_enabled, owner, tier,
service_criticality, data_classification), sets `classification_unknown_treatment` to
`APPLICABILITY_UNRESOLVED`, and gives `unresolved_reason`
`CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED`. The frozen
`schemas/demo1a_target_contract.schema.json` carries none of those eight fields and sets
`additionalProperties: false`, so no target can supply them without a contract change.

### D22-08 — Non-vacuity is proven by a synthetic reachability fixture

**Question as asked:** The researcher warns that a resolver which ignores its input entirely would
pass every test written against the real EMS data, since the honest answer is always 'unresolved'.
How should the plan defend against that?

**Options offered, in order:** `Throwaway fixture proving reachability`; `Mutation tests on the real
data`; `Both`

**Option selected (verbatim):** "Throwaway fixture proving reachability"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-09-18;
not relayed through any subagent.

**What this settles.** Every Phase 22 plan must carry a synthetic fixture, built in a throwaway
repository through the established helper whose refusal of this repository's root is already proven
by a named test, demonstrating that the resolver reaches `APPLICABLE` and `NOT_APPLICABLE` when a
hypothetical rule supports them. "Always unresolved" must be a measured outcome of reading the real
data, never a constant the resolver could return without reading anything. Mutation controls on
copied real data were offered and not selected; a plan may not silently substitute them for the
synthetic fixture.

## Correction to D22-05's cited basis, measured 2026-09-18

**The decision stands; one fact cited in support of it was wrong, and the wrong text is left above
rather than silently rewritten.**

D22-05 above states that "the nearest origin/main analogue,
`schemas/effective_applicability_snapshot.schema.json`, was judged `reference-only` in Phase 20."
That is false. Measured from `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` by the
orchestrator, reading `rows[].outcome.final_state`:

- `schemas/effective_applicability_snapshot.schema.json` — `final_state` **adapt**
  (`technical_state` adapt). It is one of the 41 adapt rows, and it appears in
  `21-DECISION-RECORD.md` § D6's own adapt table.
- `schemas/classification_snapshot.schema.json` — `final_state` **reference-only**. That is the
  reference-only row in this family, and the one the original sentence should have named.

The error was the orchestrator's, introduced when writing D22-05, and was caught by the Phase 22
planner re-reading Phase 20's own table rather than trusting this document. The decision itself is
unchanged and rests on the two grounds that do hold: the row's Phase 21 disposition reasons that
DEMO-1A's applicability resolution is Phase 22's own work, and the schema's payload field is named
with a banned discovery token, so drawing on it would trip the component-discovery sweep.

The scope note in D22-05 also stands unchanged and is the more important half: D6 was asked about
the contracts, extending it to this phase's implementation would widen a developer ruling past the
question that was put, and this remains the orchestrator's own decision rather than D6's reach.
