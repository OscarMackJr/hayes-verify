# Phase 11: Controls That Actually Enforce - Context

**Gathered:** 2026-09-04
**Status:** Ready for planning

<domain>
## Phase Boundary

Three claimed-but-unenforced controls on the v2.0 portfolio surface are made real, and the class is
generalized into a continuous gate so it does not get found by hand a third time.

- **CONTROL-01** — `stream_portfolio_reader._REASON_PREFIX_BY_STREAM` (`src/hayes_verify/stream_portfolio_reader.py:128-132`)
  is genuinely cross-checked against the adapters' own constants, and its comment describes what the
  check actually does. This is a live control: the table gates `_verify_envelope_provenance` at
  `:198` in production.
- **CONTROL-02** — IDENT-03's production wiring is resolved in exactly one direction and stated once,
  with `09-CONTEXT.md` and `09-02-PLAN.md` reconciled.
- **CONTROL-03** — a continuous check proves that every module-level constant a `portfolio_*` or
  `stream_*` module documents as enforced is genuinely read or asserted.

**Not in this phase.** Lint enforcement (Phase 12), governance coverage and CERT-03 (Phase 13),
v1.0 debt triage (Phase 14). No live run, evidence acquisition, result persistence, GitHub App use,
workflow dispatch, push, merge, or binding activation. No ruling authored, inferred, or recorded.
D7-02, D4-15, and D5-13 stay closed and are not re-presented.

</domain>

<decisions>
## Implementation Decisions

### CONTROL-01 — the prefix cross-check

- **D11-01: The cross-check derives the prefix from each adapter's own `PRIMARY_REASON_PRECEDENCE`.**
  Rejected: adding a `REASON_PREFIX` constant to each of the three adapters (creates a *fourth*
  declared copy of the same fact, which then needs its own cross-check or becomes the next
  WARNING-1); and pinning the reader's table to `stream_identity_authority.REASON_PREFIX_BY_STREAM`
  (the mutation observation would land one hop away, in a different test).
  Deriving means mutating any adapter `PORT_*` code constant moves the derived value directly, so
  the success criterion's *"observed to fail when an adapter's prefix constant is mutated"* is
  satisfied by the new test itself.

- **D11-02: Two independent derivations, pinned `==` to each other before either is compared to the
  table.** (a) longest common prefix over the stream's codes; (b) a structural extraction
  `^(PORT_[A-Z0-9]+_)` that every code in the tuple must agree on. Assert (a) == (b), then assert
  both == the reader's table entry. This follows 10-06's house pattern — an independently derived
  oracle pinned `==` to the declared value — and makes the derivation's one fragility explicit: a
  stream that ever dropped to a single reason code would make common-prefix derivation return a
  whole code, and the structural derivation catches that loudly instead.
  Rejected: a single derivation plus a non-degeneracy precondition (a claim about the data rather
  than a second measurement of it); and common prefix alone (a mitigation with no enforcing check —
  the pattern this phase exists to close).

- **D11-03: All three declared or hard-coded copies of the prefix fact are pinned to that one
  derivation.**
  1. `src/hayes_verify/stream_portfolio_reader.py:128-132` — the table, plus its comment corrected.
  2. `tests/test_stream_portfolio_reader.py:221-223` — three hard-coded literals (`"PORT_AA4_"`,
     `"PORT_RB_"`, `"PORT_CPP3_"`) inside `test_the_reason_vocabularies_do_not_overlap_across_streams`,
     the very test the false comment cited. Re-pointed at the derived prefixes.
  3. `tests/test_stream_identity_authority.py:173-181` — `test_the_stream_tables_match_the_adapters`
     currently checks `startswith` + cross-stream disjointness. Strengthened to equality against the
     same derivation, since CONTROL-01's criterion says *"not merely present, but equal"*.

- **D11-04 (Claude's discretion, derived from precedent): the corrected comment cites by symbol, not
  by line.** 10-10 converted eighteen line citations to symbol form and shipped an AST gate banning
  reintroduction. That gate scopes to the Phase 10 test file, not to `src/`, so this is convention
  rather than enforcement — follow it anyway.

### CONTROL-02 — IDENT-03's production wiring

- **D11-05: Direction chosen — `evaluate_claim`'s test-tier-only consumption is the deliberate
  design, recorded once.** The single statement must name the protection that *does* run in
  production: `_verify_envelope_provenance`'s declared_by-membership and reason-code-namespace legs
  in the reader, plus the certification gate's own checks.
  Rejected: wiring a caller into `stream_portfolio_reader` — measured as *possible* (the reader
  already imports all three adapters and the git provider, and is the module
  `tests/test_portfolio_purity.py:79-81` uses as its genuinely-impure non-vacuity control, so GAP-2's
  stated purity objection does not apply there), but it would require manufacturing a `Claim` at read
  time and would land a new refusal path in a shipped fail-closed layer whose recorded `BLOCKED`
  outcome is load-bearing. A contrived caller is a worse control than an honest note.
  Also rejected: wiring into `portfolio_certification_gate` — most faithful to D8-10's original
  intent, but it breaks the gate's exact `{__future__, typing}` closure pin, itself a shipped, named,
  passing test that would have to be deliberately re-dispositioned.

- **D11-06: `src/hayes_verify/stream_identity_authority.py`'s module docstring is the canonical
  home.** It is where a reader actually lands; the planning tier is one hop away, which is how GAP-2
  became invisible.

- **D11-07: Both Phase 9 passages are rewritten in place, and the edits are disclosed in a Phase 11
  decision record.** Targets: `09-CONTEXT.md:391-394` (the `stream_identity_authority` bullet
  claiming *"Phase 9's gate consumes this predicate rather than reimplementing it (D8-10)"*) and
  `09-02-PLAN.md:110-118` (Assumption A3, which states the predicate *"is still consumed rather than
  reimplemented — at the test tier"*). This follows Phase 10's precedent exactly: it edited two Phase
  9 files and disclosed them in `10-BOUNDARY-DECISIONS.md` § Section 6.
  Rejected: appending dated correction notes and leaving the original prose (Phase 6's
  never-edit-the-record precedent) — it resolves the contradiction by supersession but leaves a
  reader needing two documents for one answer; and making a new decision record canonical.
  **Note for the planner:** editing shipped planning documents is governance-sensitive. Disclosure is
  not optional, and only these two passages are in scope.

- **D11-08: The absence of a production caller carries its own named enforcing test.** *"Test-tier-only
  consumption is deliberate"* is a claim about an absence — the exact shape this phase closes. A named
  test asserts no production module under `src/hayes_verify/` imports or calls
  `stream_identity_authority`, so a later caller turns the suite red and forces the canonical
  statement to be updated with it, rather than the docstring quietly becoming false.
  Rejected: a softer "statement and reality agree" formulation, and leaving the statement unpinned.

### CONTROL-03 — the continuous gate

- **D11-09: Detection is a `# enforced-by:` marker convention plus a claim-phrase ban.** Any
  module-level constant claiming enforcement carries `# enforced-by: tests/...::test_name`; the gate
  resolves every marker; **and** it bans claim-phrases (*cross-check*, *duplicated*, *enforced*,
  *proven by*, *asserted*, and siblings) appearing near a module-level constant that carries no
  marker. The ban is load-bearing — without it an unmarked false claim is invisible, which is the
  whole defect.
  Rejected: a phrase detector alone (silent false negatives from unanticipated phrasing — the exact
  failure mode the gate exists to prevent); and dropping claim-detection to require *every*
  module-level constant be read or asserted (wider, and the deliberate-exception allowlist becomes
  the new soft spot — though it would also catch the `MODULE_NAME_BY_STREAM`-read-by-no-code-path
  class, noted as a deferred idea below).

- **D11-10: A marker is satisfied only when its named test resolves AND references the constant by
  name.** Resolution reuses 10-08's cross-file citation resolver; the name-reference walk must follow
  helpers the test calls, reusing 10-06's call-graph-closure pattern (`_called_names_within`). This
  is the decision the phase turns on: WARNING-1 cited
  `test_the_reason_vocabularies_do_not_overlap_across_streams`, which is real, collected, passing, and
  never reads the table. Existence-only resolution would have passed it unchanged, and `PROJECT.md`
  records the same lesson from Phase 9 — *"existence is not sufficiency: T-9-j's check existed,
  passed, and still let three fail-opens through."*
  Rejected: resolution-only; and additionally requiring every claimed constant to appear in a
  mutation-driven test (right in principle, likely intractable across eight modules, and a gate later
  weakened to become tractable is worse than a narrower honest one).
  The name-reference walk needs non-vacuity legs in **both** directions — a marker naming a real test
  that does not reference the constant must be caught, and a genuinely-referencing marker must pass.

- **D11-11: The swept surface is the eight `portfolio_*.py` / `stream_*.py` modules** —
  `portfolio_certification_gate`, `portfolio_coverage_matrix`, `stream_adapter_{aa4,ruby,cpp3}`,
  `stream_git_object_provider`, `stream_identity_authority`, `stream_portfolio_reader`.
  Rejected: extending to the eight `aa4_*` modules (widens beyond CONTROL-03's text, with unknown
  blast radius until the gate first runs — see deferred ideas); and sweeping test files too (test
  docstrings carry far more prose, so the ban would produce many more hits to triage).

### Gate packaging

- **D11-12: A new test file under the `portfolio_` stem** (e.g.
  `tests/test_portfolio_enforced_claim_gate.py`). It keeps a cross-cutting gate out of the
  2,739-line `tests/test_portfolio_envelope_boundary_agreement.py` and out of the two phase-scoped
  governance files, and the `portfolio_` stem means Phase 9's existing sweeps (interpreter binding,
  verdict tokens, name-marker collision) already reach it — the late-discovered gap Phase 8 hit and
  `tests/test_portfolio_phase_governance.py:1-16` warns about.
  **Before naming the file, check it against Phase 9's `test_no_phase_nine_file_name_collides_with_a_prior_phase_marker`.**
  Rejected: a neutral stem (no existing sweep reaches it); extending the Phase 10 boundary file.

- **D11-13: The synthetic false-claim offender is an in-test Python source string** parsed by the
  gate's own analyser — the idiom already used by `test_the_span_detector_fires_on_a_synthetic_portfolio_row`
  and `test_the_arithmetic_visitor_fires_on_synthetic_offenders`. No file written, protected worktree
  untouched.
  Rejected: a temp module under `tmp_path` (pytest's fixed `--basetemp=.pytest-temp` means two
  concurrent runs in this tree collide — a hazard already recorded here); and neutralise-and-restore
  of a real module (mutates tracked files in a protected worktree; a crashed run leaves the tree
  dirty — T-1-11).

- **D11-14: Discovery is pinned by a derived oracle asserted `==`.** The in-test offender proves the
  *analyser* fires, not that discovery reached the right eight modules. Derive the expected set by
  glob over `src/hayes_verify/{portfolio,stream}_*.py`, assert the gate's discovered set equals it,
  and add a leg proving that comparison is not vacuous — 10-08's pattern. Without this the swept
  surface could silently shrink to zero and still pass green.
  Rejected: a floor-plus-named-superset (10-09's shape — survives a legitimate ninth module, but a
  narrowing that still leaves the eight present goes unnoticed); and leaving discovery unpinned.

### Claude's Discretion

- Exact spelling of the marker (`# enforced-by:` vs. a variant), and whether it takes a single test
  or a list.
- The precise claim-phrase vocabulary the ban matches, and how it is derived rather than hand-listed.
- Whether the phrase ban's hits are resolved by adding a marker or by rewording the comment — decide
  per hit; both are legitimate outcomes and the record should say which was chosen and why.
- Test naming, plan decomposition, and wave ordering.
- Whether the Phase 11 decision record (D11-07's disclosure home) is a standalone
  `11-*-DECISIONS.md` in the shape of `10-BOUNDARY-DECISIONS.md`, or a section of the phase SUMMARY.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Governing rules — read first
- `CLAUDE.md` — § *Threat models: a mitigation must name what enforces it* (a `mitigate` row names
  an executable check or carries `accept`); § *Environment invariants* (always
  `./.venv/Scripts/python.exe`, never bare `python` — T-1-28; protected worktree, never
  `git clean/reset/stash/checkout --`, never repo-wide `ruff check --fix` — T-1-11); § *Critical
  anti-patterns* (never re-open a genuinely-performed checkpoint; do not trust the code-review
  git-diff fallback; Bash cwd persistence)
- `.planning/ROADMAP.md` § *Phase 11: Controls That Actually Enforce* — the three success criteria
  this phase is measured against, plus § *Standing Scope Constraint* and § *Standing Operational
  Hazard*
- `.planning/REQUIREMENTS.md` — CONTROL-01/02/03 verbatim, and § *Out of Scope* (which exclusions
  this milestone's shape makes newly tempting to cross)
- `.planning/PROJECT.md` § *Key Decisions* — in particular the two rows marked ⚠️ Revisit (the
  matrix/gate split, and Phase 9's no-first-party-imports purity choice that cost IDENT-03 its
  production caller), and *"never raises" and "fails closed" are different properties*

### The findings this phase discharges
- `.planning/milestones/v2.0-MILESTONE-AUDIT.md` — WARNING-1 (CONTROL-01) and GAP-2 (CONTROL-02) in
  their original wording
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-SECURITY.md` Finding 1 — the
  existence-is-not-sufficiency lesson D11-10 is built on
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-REVIEW.md` — the review that
  opened the still-open warning set

### The two passages CONTROL-02 must reconcile
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-CONTEXT.md:391-394` — the
  `stream_identity_authority` bullet in § *The Phase 7/8 code surface Phase 9 consumes*
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-02-PLAN.md:110-118` —
  Assumption A3, *duplicate-then-cross-check, or import the pure first-party siblings*
- `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` § Section 6 — the
  precedent for editing a Phase 9 file and disclosing it

### Production surface
- `src/hayes_verify/stream_portfolio_reader.py:120-141` (the two by-stream tables) and `:144-216`
  (`_verify_envelope_provenance`, which the prefix table gates at `:198`)
- `src/hayes_verify/stream_identity_authority.py:1-70` (module docstring — CONTROL-02's canonical
  home; note `REASON_PREFIX_BY_STREAM:66-70` is a third copy of the prefix fact) and `:193`
  (`evaluate_claim`)
- `src/hayes_verify/stream_adapter_aa4.py:82-94`, `stream_adapter_ruby.py:132-164`,
  `stream_adapter_cpp3.py:148-167` — the `PORT_*` code constants and `PRIMARY_REASON_PRECEDENCE`
  tuples the derivation reads

### Test surface and reusable machinery
- `tests/test_stream_portfolio_reader.py:210-223` —
  `test_the_reason_vocabularies_do_not_overlap_across_streams`, the test WARNING-1's false comment
  cited and the home of the three hard-coded literals D11-03 re-points
- `tests/test_stream_identity_authority.py:159-181` — `test_the_stream_tables_match_the_adapters`,
  the startswith check D11-03 strengthens to equality
- `tests/test_portfolio_envelope_boundary_agreement.py` — 10-06's `_called_names_within`
  call-graph closure and 10-08's cross-file citation resolver (`_CITATION_SOURCE_FILES`,
  glob-derived stems), both reused by D11-10
- `tests/test_portfolio_phase_governance.py:1-16` — why a phase writes its own stem-scoped gate
  rather than widening a prior phase's, and `:294`/`:509`/`:695`/`:825` for the synthetic-offender
  idiom D11-13 follows
- `tests/test_portfolio_purity.py:53-81` — the exact-set closure pins and the real-impure-module
  non-vacuity control, which is what establishes that the reader (not the gate) could host a caller
- `tests/test_portfolio_certification_gate.py:890-929` — `evaluate_claim`'s only current consumer

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- **10-06's `_called_names_within`** — call-graph closure over a declared entry-point set, pinned
  `==` to a hand-declared surface. D11-10's helper-following name-reference walk is the same shape.
- **10-08's citation resolver** — resolves bare `test_[a-z0-9_]+` names across files, minus a
  glob-derived stem set, with four non-vacuity legs. D11-10's marker resolution reuses it; D11-14's
  derived-oracle pin is the same pattern applied to module discovery.
- **10-09's floor-plus-superset pin** — considered and rejected for D11-14, but the right shape if a
  ninth module is ever added.
- **The synthetic-offender idiom** — four working examples in
  `tests/test_portfolio_phase_governance.py`; D11-13 follows them.
- **`assert_pure` / `import_closure`** — imported verbatim, never copied
  (`tests/test_portfolio_purity.py:40-50` bans the copy). D11-08's absence pin should reuse them if
  it needs import analysis rather than rolling its own.

### Established Patterns
- **Copy-and-scope, never widen.** A phase writes its own stem-scoped gate rather than extending a
  closed prior phase's. D11-12 obeys this; D11-03's strengthening of a Phase 8 test is a deliberate
  exception (strengthening, not widening to accommodate new work) and should be disclosed as such.
- **Derive an independent oracle, pin it `==` to the declared value.** D11-02 and D11-14 both.
- **Every gate carries a non-vacuity control, observed to fire.** A test never seen to fail proves
  nothing.
- **Duplicate-then-cross-check** — the discipline `PINNED_COMMIT` / `ARTIFACT_PATHS` /
  `SCHEMA_VERSION` already carry. CONTROL-01 makes the prefix table honour it too.
- **Pure modules keep a transitive import closure of exactly `{__future__, typing}`**, pinned by both
  a subset check and an exact-set check. Nothing in this phase may break those pins — which is
  precisely why D11-05 chose documentation over a gate-side caller.

### Integration Points
- `_verify_envelope_provenance` at `stream_portfolio_reader.py:198` is where the prefix table is
  live in production. CONTROL-01 changes what is *checked about* the table, not the table's values or
  the function's behaviour — the three real envelopes' outcomes must be byte-identical afterwards.
- The new gate is test-tier only. **No production module's behaviour or import closure changes in
  this phase**, with the single exception of comment/docstring text.

</code_context>

<specifics>
## Specific Ideas

- The organising test for whether CONTROL-03 is strong enough: **would it have caught WARNING-1?**
  The cited test was real, collected, and passing, and simply never read the table. Any design that
  passes that historical case unchanged is the wrong design (D11-10).
- The second organising test: **would it have caught `MODULE_NAME_BY_STREAM`?** It would not, unless
  that constant carries a claim-phrase — a known and accepted limit of D11-09, recorded as a deferred
  idea rather than silently absorbed.
- Suite baseline going in: **1263 passed, 0 failed**. Protected-worktree baseline: **7 modified
  tracked / 249 untracked** Wave 2D paths, which must be unchanged at phase close.

</specifics>

<deferred>
## Deferred Ideas

- **Extend the CONTROL-03 sweep to the eight `aa4_*` modules.** The same defect class demonstrably
  exists there — v1.0's audit found `aa4_run_orchestration.py:318` asserting an invariant its own
  line 38 broke (closed by Lane B). Out of CONTROL-03's text and of unknown blast radius; the natural
  home is Phase 14's debt triage.
- **The read-by-no-code-path class**, e.g. `MODULE_NAME_BY_STREAM`. D11-09's claim-scoped detection
  does not see a constant that makes no claim and is simply never read. Closing it means requiring
  every module-level constant to be read or asserted, with a deliberate-exception allowlist — a
  strictly larger phase.
- **Retrofit blast radius as a first-class question.** How many existing claims the phrase ban
  surfaces across the eight modules is unknown until the detector first runs. The planner should
  treat measuring it as an early task with its own findings record, not as a step inside a fix task.
- **A documented spelling rule for the `# enforced-by:` marker** so it survives future authors —
  raised, not opened.

</deferred>

---

*Phase: 11-controls-that-actually-enforce*
*Context gathered: 2026-09-04*
