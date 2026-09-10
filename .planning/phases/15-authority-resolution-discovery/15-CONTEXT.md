# Phase 15: Authority Resolution & Discovery - Context

**Gathered:** 2026-09-09
**Status:** Ready for planning

<domain>
## Phase Boundary

The authority foundation the whole DEMO-0 ledger rests on. This phase delivers four things and
nothing else:

1. **AUTH-01** — both repository identities resolved *from Git*, never transcribed, with the EMS
   branch, latest tag, and dirty-path count recorded alongside so a reader can tell what was *not*
   included.
2. **AUTH-02** — every source path the reconciliation cites carries a publication classification,
   with a named test proving a `CANDIDATE` source cannot be the authority raising any row to
   `demo_eligible = true`, observed RED first.
3. **AUTH-03** — an 80-control population gate that fails closed, with each refusal arm producing
   its own exact `BLOCKING_REASON`.
4. **AUTH-04** — the current Hayes components discovered by signature, each recorded at the path it
   was actually found at, and marked absent where genuinely absent.

**Not this phase.** No matrix rows are classified (Phase 16), no CLI reconciliation (Phase 17), no
AA4 reuse classification (Phase 18), no report or terminal-state recording (Phase 19). This phase
produces the authority record those phases consume.

</domain>

<decisions>
## Implementation Decisions

### EMS read mode — working tree vs committed objects

- **D15-01: Dual read, blob is authority.** Every EMS source is read twice — the pinned blob via
  `git show <resolved_commit>:<path>`, and the working-tree file. Authority *always* comes from the
  blob. Tree content is recorded as `CANDIDATE` and never trusted as authority.

  **Why, and this is load-bearing:** AUTH-02 requires a named test proving a `CANDIDATE` source
  cannot raise a row to `demo_eligible = true`, *"observed RED against a candidate source before it
  is believed."* Under a blob-only reader, no candidate source is ever readable, so that test has
  nothing to be RED against — it becomes a control that cannot fire, which is this project's
  signature defect class (met five times in six phases). Dual read gives the control a real
  adversary. It also mirrors CTRL-05's already-decided shape on the Hayes side: measuring the
  published/candidate delta is in scope, publishing it is not.

- **D15-02: Blob/tree divergence blocks per-row, not per-run.** Any matrix row whose authority chain
  touches a path where blob and tree disagree gets `demo_eligible = false` with an exact
  `blocking_reason` naming the path and the divergence. The run continues and the ledger is still
  produced.

  **Live today:** `../ems/registry/adjudication_rules.json` and `../ems/registry/policy_decisions.json`
  are both tracked-and-modified right now. A whole-run `BLOCKED` rule would very likely terminate
  DEMO-0 on day one if either turns out to be cited authority — a legitimate terminal state per the
  ROADMAP, but it yields a stop rather than a ledger. Per-row puts the fail-closed bite exactly
  where the harm is.

- **D15-03: New git reader, copy-and-scope.** A new `demo0` git reader copies the hardening pattern
  from `src/hayes_verify/stream_git_object_provider.py` — verb allowlist checked *before*
  `subprocess.run`, argument-injection fence, no write verbs — with its own allowlist and a
  caller-supplied repository root.

  **Why not extend the existing provider:** its allowlist is exactly
  `{"cat-file", "rev-parse", "for-each-ref", "merge-base"}` (`stream_git_object_provider.py:97`),
  pinned by tests and governed by the CONTROL-03 enforced-claim gate. It *deliberately dropped*
  `status`. AUTH-01 needs `status` (dirty count), `tag`/`describe` (latest tag), and
  `rev-parse --abbrev-ref` (branch) — all outside that allowlist. Widening it is a weakening of a
  shipped v2.0 control, which TEST-03 forbids. Copy-and-scope is the established precedent here:
  plans `10-08`, `13-02` and `13-08` each did exactly this.

- **D15-04: EMS commit drift is resolved, recorded, and flagged — not refused.** Resolve whatever
  `../ems` HEAD actually is via spec § 3's source order, record it as the authority, and emit an
  explicit drift field naming both the recorded pin (`62a8955dc2`) and the resolved commit.

  **Why not pin-and-refuse:** spec § 3 states the agent *"SHALL NOT silently substitute historical
  EMS artifacts when a newer current authority exists."* Refusing to advance past the pin is exactly
  that substitution. The drift is a first-class emitted value, so a re-run can never be mistaken for
  a replay.

### The 80-control population source

- **D15-05: Primary plus corroborator.** `../ems/registry/control_catalog.yaml` is the primary
  population authority — it is the only 80-ID source carrying real control names, which § 5's
  `control_name` field requires. `../ems/registry/wave2d/scope.json` corroborates. **Disagreement on
  the exact ID set is `DEMO_0_STATUS = BLOCKED`** with an exact reason.

  **Why a corroborator at all:** 15+ files in `../ems` carry all 80 IDs. Binding to one path
  silently would make "which file" an implicit constant rather than a recorded decision, with
  nothing able to notice if that file drifts from the rest of EMS.

  **Why `wave2d/scope.json` specifically:** it is the most recent authority (`defined_at_utc:
  2026-08-13`, against the catalog's `version: 2A-1.0`), which is where § 3's newer-authority rule
  points. It also carries a self-declared `scope_count: 80`, giving the gate a declared-count-vs-
  derived-count comparison for free — the "computed and emitted, not asserted in prose" shape CTRL-01
  will demand. It carries real control names too, so a name mismatch against the catalog is a
  detectable bonus signal.

  **Why the catalog stays primary despite being older:** it is a *definition* artifact (description,
  scope, scope owner, evidence authority, `classification_status`), whereas `scope.json` is a
  wave-scoped INCLUDE/EXCLUDE *decision* list. Recency governs corroboration; definitional richness
  governs primacy.

- **D15-06: `PUBLISHED` is a git fact. Content-declared status is a separate field.** A committed,
  clean object is `PUBLISHED`, exactly as AUTH-02 words it, so the classification is derivable
  mechanically from git with nothing to argue about. EMS-side `classification_status` (e.g.
  `PROVISIONAL` on `control_catalog.yaml`, `APPROVED` on `control_scope_registry.yaml`) is recorded
  as its own distinctly-named field on every row citing that source.

  **Why this matters and what it defers:** the primary source declares
  `classification_status: PROVISIONAL` while a sibling declares `APPROVED` with placeholder control
  names — git state and self-declared state point opposite ways. Keeping them as two fields is the
  same non-collapsing discipline CTRL-06 will demand of the seven § 12 concepts. **Phase 16 decides
  what `PROVISIONAL` does to eligibility, with the fact already on the record.** Deliberately not
  decided here: making `PROVISIONAL` block eligibility would very likely drive
  `demo_eligible_count` to zero across all 80 rows, since the entire control identity derives from
  that one file — that is Phase 16's headline number and should not be settled by a Phase 15
  side effect.

- **D15-07: Draft-naming demotes to `CANDIDATE`, overriding the git rule.** AUTH-02 names three
  `CANDIDATE` triggers — uncommitted, untracked, **or draft-named** — and the third is honoured.
  This is following the requirement, not extending it, and it stays mechanically derivable from path
  plus git with no content parsing, so `PUBLISHED` remains testable.

  **The matcher must catch both `_draft` and `.draft` forms.** Exactly one file collides today:
  `../ems/config/license_compliance_policy.draft.yaml` is tracked and clean (so `PUBLISHED` by git)
  and draft-named (so `CANDIDATE` by this rule). It is `.draft.yaml`, not `_draft`, so a matcher
  written to AUTH-02's literal `_draft` wording would miss it silently. **Pin that filename by name
  in the test** so the rule is provably non-vacuous. On the Hayes side there is no collision: all
  nine `_draft` registries are untracked, `CANDIDATE` under both rules.

- **D15-08: The population gate is proved by mutation kill over the real catalog.** Take the real
  `control_catalog.yaml`, apply programmatic mutants — drop an ID, duplicate one, drop `EMS-CTRL-001`,
  drop `EMS-CTRL-080`, empty the `controls` list, remove the `controls` key, corrupt the YAML — and
  assert each kills the gate with its own exact reason. SC3's five named cases become *instances in
  the mutant registry*, not a hand-written fixture list. Field-absence and field-emptiness are
  mutation operators, which is how SC3's "absence and emptiness of the fields it reads, not only
  wrong values" gets satisfied structurally.

  **Why, in this project's own words:** plan `14-14`'s record states the guarantee rests on
  **"mutation kill and on two structural gates, never on a count of delimiter forms"** — reached
  after a count-of-forms proof overclaimed three consecutive times (`14-09`, `14-10`, `14-12`) and
  one leg was found to pass identically with the feature under test fully disabled. A mutant that
  fails to kill is a gate hole found automatically; a fixture nobody wrote is a gate hole found by
  the next reviewer.

### `ACTIVATED` semantics and source classification

- **D15-09: `ACTIVATED` is defined, and provably unoccupied.** Define it as *"a source whose
  authority has been activated by a published activation record."* Record in writing that no such
  published record exists today, and back it with a named test asserting the `ACTIVATED` partition
  is empty — a test that fails the moment anything claims the state.

  **The measurement behind this.** `ACTIVATED` appears nowhere in `src/` or `schemas/` (zero hits).
  It *does* have EMS precedent — `APPROVED_PROCESS_NOT_YET_ACTIVATED`, `EVIDENCE_ACCESS_ACTIVATION`,
  `CREDENTIAL_BOUNDARY_ACTIVATION` — but **both files carrying that vocabulary are untracked**
  (`../ems/registry/real_repository_onboarding_pilot_authority.json`,
  `../ems/registry/real_repository_onboarding_pilot_execution_prerequisites.json`), therefore
  `CANDIDATE`. Spec § 6's escape hatch requires an *"already-published"* EMS/Hayes vocabulary, so it
  does not open. Adopting that vocabulary would treat a `CANDIDATE` source as published authority —
  the precise inversion AUTH-02 and REUSE-03 exist to forbid, committed inside the definition of the
  vocabulary that forbids it.

- **D15-10: Those two untracked EMS files are AUTH-02's RED fixture.** They are a *real* candidate
  source offering a *real* authority definition. AUTH-02's mandated RED observation uses them rather
  than a synthetic stand-in.

- **D15-11: A deliberate fourth state, `UNRESOLVED`, blocking per-row.** A cited source path fitting
  none of `PUBLISHED` / `CANDIDATE` / `ACTIVATED` — a `.gitignore`d file, a path fetched via § 3's
  read-only GitHub option, a cited path that does not exist — is classified `UNRESOLVED` and blocks
  `demo_eligible` for every row citing it, naming the path in `blocking_reason`. It does not
  terminate the run, consistent with D15-02.

  **Why not default to `CANDIDATE`:** that conflates "unknown" with "candidate", and *"distinguishable
  and never conflated"* is AUTH-02's literal first sentence. **This is a fourth state added to a
  three-state requirement — it must be written down as a recorded addition**, with the precedent
  cited (plan `13-02`'s enforcement-kind classifier, built fail-closed on the unclassifiable).

### Tooling and output home

- **D15-12: `src/hayes_verify/demo0_*.py`, and the enforced-claim gate is widened to cover it.**
  Flat `demo0_*.py` modules beside the existing ones.

  **What each location inherits, measured:**
  - `tests/test_lint_line_length_regression.py` sweeps every tracked `.py` under `src/` and `tests/`,
    derived live from `git ls-files "src/*.py" "tests/*.py"` (see its `_tracked_python_surface`).
    New modules there are **auto-enrolled at 100 columns with no action needed.**
  - `tests/test_portfolio_enforced_claim_gate.py` globs **only** `portfolio_*.py` and `stream_*.py`
    (`_SWEPT_MODULE_STEM_GLOBS`, line 99). A `demo0_*.py` module would sit *outside* the one gate
    that catches docstrings claiming enforcement that does not exist — in a milestone whose entire
    thesis is that claims must be enforced. **A task in this phase must widen
    `_SWEPT_MODULE_STEM_GLOBS` to include `demo0_*.py`.**
  - `scripts/` lands in the ungated 137-file remainder where `ruff check .` already fails, and would
    disturb Phase 12's pinned ungated-file floor. Rejected.

  **On widening the pinned tuple:** `_SWEPT_MODULE_STEM_GLOBS` carries a drift assertion pinning its
  exact value (line 126), so widening it is a deliberate edit requiring its own test update.
  Widening *coverage* is strengthening; TEST-03 forbids weakening, not strengthening. The change
  should be recorded as such.

- **D15-13: Phase 15 writes a standalone precursor, `generated/demo/demo_0_authority_record.json`.**
  Complete and self-contained at phase close, carrying both repository identities, the EMS
  branch/tag/dirty-count, the classified source ledger, the population-gate result, and the
  component inventory. Phase 19 reads it to build `demo_0_summary.json` fresh.

  **Why not write `demo_0_summary.json` directly:** OUT-03 requires *"a check proves no field was
  left at its template default."* A partially-populated summary sitting in the tree for four phases
  is precisely the placeholder state OUT-03 exists to forbid, and it reads as authoritative to
  anyone browsing mid-milestone. `generated/demo/` fits the existing convention
  (`generated/aa4/`, `generated/wave2d/…`) so OUT-01's deviation clause is not needed.

- **D15-14: The inventory carries the spec's 17 components, not AUTH-04's 14.** Spec § 4 lists 17;
  AUTH-04 and ROADMAP SC4 list 14, collapsing four AA4 entries (real-evidence support, live runtime,
  live evaluator, run orchestration) into a single "the AA4 modules". The arithmetic checks out
  (17 − 4 + 1 = 14), so it is deliberate summarisation, not a dropped item.

  **Why expand back:** the spec is normative and REQUIREMENTS.md decomposes from it, so where the
  decomposition is lossy the spec wins. Those four are distinct modules at distinct paths with
  genuinely different statuses; one "absent" or "found" cannot honestly stand for four answers, and
  Phase 18's REUSE-01 needs them separated regardless. **The 17-vs-14 reconciliation must be written
  down** so the count difference never reads to a later auditor as a dropped item.

- **D15-15: Components are found by declared signature, discovered independently, then compared.**
  Each component declares what it *is* — an exported entry point, a schema `$id`, a registry key, a
  module symbol — not where it lives. Discovery searches the tree for that signature independently,
  and the result is pinned `==` against a declared expected path. Agreement is `found`; a mismatch is
  recorded as `moved` with **both** paths; no match is `absent`.

  **Why not a path ledger plus `exists()`:** SC4 requires each component *"marked absent where it is
  genuinely absent rather than assumed present at a historical path."* A ledger-plus-existence-check
  assumes a historical path and confirms the assumption — a component that moved reads as absent,
  and a same-named replacement reads as found. The declared-then-discovered-then-pinned shape is
  this repo's established house pattern: `test_portfolio_enforced_claim_gate.py` glob-derives the
  real surface and pins it `==` to a declared constant, failing on drift in both directions;
  `test_lint_line_length_regression.py` derives from `git ls-files` and pins a floor.

### Rulings taken at plan time — 2026-09-09

Three questions the research surfaced and could not settle. Each was put to the developer during
`/gsd:plan-phase 15` and ruled on before the planner was spawned. Recorded here because they are
decisions, not findings, and would otherwise survive only in a session transcript.

- **D15-16: "Absent" must be measured, not inferred from a search budget.** Research found spec § 4
  component 9 ("AA4 live evaluator") nowhere — no `*live_evaluat*` file under `src/hayes_verify/`,
  no `.py` there containing the substring — and component 12 ("evaluation status vocabulary") not
  found by a narrow search. **Ruling: neither may be recorded `absent` on the strength of that
  search.** The discovery task must open `aa4_live_runtime.py` in full and run a broader search for
  the status vocabulary, then record `found` / `moved` / `folded-into-sibling` / `absent` from what
  it actually finds.

  **Why:** SC4's wording is *"marked absent where it is genuinely absent rather than assumed present
  at a historical path."* Recording absence from a narrow search inverts the same failure it forbids
  — assumption standing in for measurement, pointing the other way. Research already found exactly
  this shape once (component 3, applicability, folded into a sibling), so the folded case is known to
  occur in this tree, not hypothetical.

- **D15-17: Corroborator disagreement is a sixth named refusal arm.** D15-05 makes primary/
  corroborator disagreement on the exact 80-ID set `DEMO_0_STATUS = BLOCKED`, but ROADMAP SC3
  enumerates five arms (short, long, duplicated ID, missing endpoint ID, malformed catalog) and does
  not name it. **Ruling: it gets its own distinct `BLOCKING_REASON` and its own mutant (PM-09), not
  shared text on the malformed-catalog reason.**

  **Why:** D15-05's own sentence — *"Disagreement on the exact ID set is `DEMO_0_STATUS = BLOCKED`
  with an exact reason"* — reads as a requirement in its own right, independent of SC3's
  enumeration. Leaving a real `BLOCKED` path with no named test of its own is the gap this
  milestone exists to close; over-covering SC3 costs one mutant.

- **D15-18: "Latest tag" means most recent tag reachable from HEAD.** `git describe --tags
  --abbrev=0`, not `git tag --sort=-creatordate`. These differ if EMS ever tagged out of order.
  **Ruling: the reachable-from-HEAD reading, and the plan must record which command produced the
  field.**

  **Why:** the tag is recorded alongside the commit being pinned as authority, so it should describe
  that commit. A newest-anywhere tag can name something on an unrelated branch with no relationship
  to the recorded EMS commit. Resolves research assumption A4; agrees with the measured value
  `ems-v0.6.0-wave2c`.

### Rulings taken at gap closure — 2026-09-10

One question 15-REVIEW.md's CR-06 finding left open — the ruling-dependent half of where
`ACTIVATED` may sit relative to the `CANDIDATE` rows — was put to the developer as plan 15-11's
Task 1 `checkpoint:decision` before any CR-06 code was written. Recorded here, ruled by the
developer at the plan 15-11 checkpoint.

- **D15-19: A published activation record activates only what would otherwise be `PUBLISHED`.**
  Option C of the three the checkpoint presented. The developer's response, verbatim:

  > go with option C for D15-19

  This settles all three `CANDIDATE` rows the checkpoint named: a draft-named source, an untracked
  source, and a tracked-but-modified source can never be raised to `ACTIVATED` by any activation
  record, however it names or self-declares itself — an activation record can only turn what the
  git-derived rows would already classify `PUBLISHED` into `ACTIVATED` instead.

### Claude's Discretion

The user explicitly left these three to me; recording them so they are not silently decided:

- **Dirty-path count filtering.** `../ems` has 116 dirty paths, of which 8 are `.pytest-*` scratch
  directories. Planner's call whether AUTH-01's count is raw-116 or filtered, but **whichever it is
  must be stated in the artifact and both numbers recorded** — the point of the field is telling a
  reader what was not included.
- **Read failure vs genuine absence.** Distinguishing "could not read `../ems`" from "this source
  does not exist" — these must not collapse into one state. A read failure is an `UNRESOLVED`-class
  condition (D15-11), not an `absent` finding.
- **Full-suite run budget.** Whether Phase 15 needs its own full-suite run. Suite runtime has been
  measured between 8.5 and 30 minutes in this same tree on the same day, so any run must be
  explicitly budgeted in the plan, as Phases 12–14 each did. Prefer targeted per-file runs and cite
  standing evidence where possible.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Normative — the governing specification

- `DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md` (repository root)
  — `EMS-HAYES-DEMO-0-SPEC-1.0.0`. **Normative for every requirement in this milestone.**
  Phase 15 rests on § 3 (Inputs — EMS source order, exact Git identities, the no-silent-substitution
  rule), § 4 (the 17 Hayes components to reconcile, and *"Do not assume these exact paths still
  exist"*), § 5 (the 80-control population and the nineteen row fields), § 6 (machine-support
  vocabulary and its *"already-published"* escape hatch), § 15 (Prohibited Actions), § 16 (Worktree
  Safety), § 17 (Completion States).
- `.planning/REQUIREMENTS.md` — AUTH-01 through AUTH-04 in full, plus the Out of Scope list. Note
  its § "Where these come from" table, which ranks source authority.

### Planning — this milestone

- `.planning/ROADMAP.md` § "Phase 15: Authority Resolution & Discovery" — the four success criteria
  this phase is graded against. Note SC4's *"rather than assumed present at a historical path."*
- `.planning/ROADMAP.md` § "Phase 16: Control Support Matrix" — the consumer of this phase's output;
  read to understand what the authority record must carry.
- `.planning/STATE.md` — the `62a8955dc2` pin and the Deferred Items list.
- `LLM Prompt — Execute EMS-Hayes DEMO-0 from hayes-verify.md` (repository root) — execution framing,
  consistent with the spec, **adds no authority.**

### Explicitly non-normative — must never be cited as evidence

- `EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` (repository root) —
  **planning context only, non-normative by its own Part 04.** Its DEMO-0 conclusions must never be
  cited as evidence. REUSE-02 exists specifically to forbid that. Listed here so downstream agents
  recognise it and know to exclude it, not so they read it as authority.

### Project constraints — binding on every task

- `CLAUDE.md` — the interpreter binding rule (`./.venv/Scripts/python.exe`, never bare `python`,
  T-1-28), the protected-worktree rule (no `clean`/`reset`/`stash`/`checkout --`, no repo-wide
  `ruff`, T-1-11), the threat-model rule (every `mitigate` row names an executable check), and the
  human-checkpoint rules in both directions.

### Hayes-side code this phase copies from or extends

- `src/hayes_verify/stream_git_object_provider.py` — the hardened read-only git reader D15-03 copies.
  Its allowlist is at line 97; the argument-injection fence rationale is in the module docstring
  around line 71.
- `tests/test_portfolio_enforced_claim_gate.py` — `_SWEPT_MODULE_STEM_GLOBS` (line 99) is the
  constant D15-12 widens; its drift assertion is at line 126; `_discovery_drift` (line 151) is the
  declared-vs-discovered pattern D15-15 follows.
- `tests/test_lint_line_length_regression.py` — `_tracked_python_surface` (line ~134) shows the
  `git ls-files` surface derivation and why new `src/` modules are auto-enrolled.

### EMS-side sources, with their measured publication state

All paths below are relative to the sibling repository `../ems`, resolved at
`62a8955dc28d9458cd1167fad314926e057c31fc` (branch `feature/ems-aa3-archive-applicability-authority`,
latest tag `ems-v0.6.0-wave2c`, 116 dirty paths).

- `registry/control_catalog.yaml` — **TRACKED, clean.** The D15-05 primary population authority. 80
  IDs, real control names, `version: 2A-1.0`, `classification_status: PROVISIONAL`.
- `registry/wave2d/scope.json` — **TRACKED, clean.** The D15-05 corroborator. 80 IDs, real names,
  `defined_at_utc: 2026-08-13`, self-declared `scope_count: 80`.
- `registry/control_scope_registry.yaml` — **TRACKED, clean.** 80 IDs, `classification_status:
  APPROVED`, but placeholder control names ("Control 001"). Carries scope / scope owner / evidence
  authority. Not the population authority; relevant to Phase 16's field sourcing.
- `registry/archive_assessment_applicability_authority.json` — **TRACKED, clean.** 80 IDs.
  Applicability vocabulary (`APPLICABLE` / `NOT_APPLICABLE` / `APPLICABILITY_UNRESOLVED`), governance
  decision IDs, semantics `CURRENT_POLICY_AGAINST_HISTORICAL_SNAPSHOT`. The likely
  `applicability_authority_source`.
- `registry/adjudication_rules.json` — **TRACKED and MODIFIED.** One of exactly two live D15-02
  divergence cases.
- `registry/policy_decisions.json` — **TRACKED and MODIFIED.** The other.
- `registry/real_repository_onboarding_pilot_authority.json` — **UNTRACKED.** Carries
  `APPROVED_PROCESS_NOT_YET_ACTIVATED`. D15-10's RED fixture.
- `registry/real_repository_onboarding_pilot_execution_prerequisites.json` — **UNTRACKED.** Carries
  `EVIDENCE_ACCESS_ACTIVATION` and `CREDENTIAL_BOUNDARY_ACTIVATION`. D15-10's RED fixture.
- `config/license_compliance_policy.draft.yaml` — **TRACKED, clean, draft-named.** The single live
  D15-07 rule collision. Pin this filename by name in the test.

</canonical_refs>

<code_context>
## Existing Code Insights

### Measurements taken during this discussion — use these, do not re-derive blindly

| Fact | Value |
|---|---|
| `../ems` HEAD | `62a8955dc28d9458cd1167fad314926e057c31fc` — matches the STATE.md pin |
| `../ems` branch | `feature/ems-aa3-archive-applicability-authority` |
| `../ems` latest tag | `ems-v0.6.0-wave2c` |
| `../ems` dirty paths | 116 total: 2 tracked-and-modified, 114 untracked (8 of which are `.pytest-*` dirs) |
| Files in `../ems` carrying all 80 control IDs | 15+ |
| Hayes `registry/` | 70 files: 20 tracked, 50 untracked — matches CTRL-05's "~50 untracked" exactly |
| `wave2d_evaluator_registry_v1_5.json` | **tracked** — the published registry CTRL-05 names |
| `wave2d_evaluator_registry_v1_8_draft.json` | **untracked** — the `v1_8` candidate CTRL-05 names |
| `PUBLISHED`/`CANDIDATE`/`ACTIVATED` in `src/` or `tests/` | **zero occurrences** — this vocabulary is new |
| `activat*` in `src/` or `schemas/` | **zero occurrences** |
| Tracked draft-named files, Hayes | none |
| Tracked draft-named files, EMS | exactly one: `config/license_compliance_policy.draft.yaml` |

### Reusable Assets

- **`src/hayes_verify/stream_git_object_provider.py`** — the hardened read-only git reader pattern.
  Verb allowlist checked before `subprocess.run`, argument-injection fence, `repository_root`
  already parameterized. D15-03 copies this rather than extending it.
- **`src/hayes_verify/aa4_git_object_provider.py`** — the sibling reader, whose allowlist *does*
  include `status` (line 57). Worth reading for how `status` was fenced there before dropping it
  from the stream variant.
- **`src/hayes_verify/provenance.py`** — already shells `git rev-parse HEAD` against a
  caller-supplied repository (line 10). Smallest existing precedent for cross-repository resolution.

### Established Patterns

- **Copy-and-scope over extend.** Plans `10-08`, `13-02`, `13-08` each copied a hardened component
  and scoped the copy rather than widening the original's pinned surface. D15-03 follows this.
- **Declare, discover independently, pin `==`, fail on drift both ways.** The enforced-claim gate's
  `_discovery_drift` and the line-length gate's `git ls-files` derivation. D15-15 follows this.
- **Prove by mutation kill, never by a count of forms.** Plan `14-14`'s explicit conclusion after
  three consecutive overclaims. D15-08 follows this.
- **Every plan owns its own wave.** Concurrent pytest is unsafe in this tree — the fixed
  `--basetemp=.pytest-temp` collides. Phases 12, 13 and 14 all ran fully sequential.
- **Full-suite runs are explicitly budgeted.** Measured 8.5–30 minutes in this same tree on the same
  day. Phases 12–14 each declared a run budget in the ROADMAP entry and honoured it per-plan.

### Integration Points

- `tests/test_portfolio_enforced_claim_gate.py:99` — `_SWEPT_MODULE_STEM_GLOBS` must be widened to
  include `demo0_*.py`, with its drift assertion at line 126 updated in the same edit.
- `tests/test_lint_line_length_regression.py` — no action needed; new `src/` modules enroll
  automatically. Do not touch its pinned ungated-file floor.
- `generated/demo/` — new directory, consistent with the `generated/<workstream>/` convention.
- `docs/demo/` — new directory (Phase 19's concern, not this phase's).

</code_context>

<specifics>
## Specific Ideas

- **AUTH-02's RED observation uses real artifacts, not synthetic ones.** The two untracked EMS
  onboarding files genuinely offer an authority definition while genuinely being candidates. Prefer
  them over a staged fixture — a control proved against the real adversary is worth more than one
  proved against a fixture written to be caught.
- **Where two documents disagree, write the reconciliation down rather than silently picking.**
  Applied three times in this phase: 17-vs-14 components (D15-14), git-vs-draft-naming (D15-07), and
  the `UNRESOLVED` fourth state added to a three-state requirement (D15-11). Each is a place a later
  auditor would otherwise read a deliberate choice as an error or an omission.
- **Phase 15 must not settle Phase 16's headline number.** D15-06 deliberately stops short of ruling
  on what `PROVISIONAL` does to eligibility, because that ruling plausibly zeroes
  `demo_eligible_count` across all 80 rows. Record the fact; leave the consequence to Phase 16.

</specifics>

<deferred>
## Deferred Ideas

- **What `classification_status: PROVISIONAL` does to `demo_eligible`** — Phase 16 (CTRL-03). The
  fact is recorded here as a distinct field; the eligibility consequence is deliberately not decided.
- **Reconciling the Hayes published/candidate registry split in both directions** — Phase 16
  (CTRL-05). This phase classifies sources; it does not measure the `v1_5`-vs-`v1_8` delta.
- **Whether a control-name mismatch between `control_catalog.yaml` and `wave2d/scope.json` is
  itself a finding** — raised during discussion, not pursued. The population gate compares ID sets
  only. Name comparison is available as a bonus signal if Phase 16 wants it.
- **Extracting a shared hardened git-reader core** — offered and declined for this phase. The repo
  will carry the copy-and-scope duplication three times over after D15-03. A genuine refactor
  candidate, but out of scope in a milestone whose thesis is measuring rather than changing.

</deferred>

---

*Phase: 15-Authority Resolution & Discovery*
*Context gathered: 2026-09-09*
