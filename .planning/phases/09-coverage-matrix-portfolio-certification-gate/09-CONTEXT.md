# Phase 9: Coverage Matrix & Portfolio Certification Gate - Context

**Gathered:** 2026-09-02
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 9 is **the first and only place in v2.0 where an aggregate over the three streams exists.**
Phase 7 shipped the readers (three pure adapters, one impure provider, one envelope schema, one
pinned manifest, one composition root returning a 3-tuple). Phase 8 shipped the proof (identity map,
independent re-read, provenance binding, the authority predicate, the 18-object mutation proof).
Phase 9 builds the one thing both phases deliberately refused to build: a technical coverage matrix
over all three streams, and a distinct fail-closed portfolio certification gate. It satisfies
CERT-01, CERT-02 and CERT-03, discharging anchor PORT-04 and closing milestone v2.0's requirement
set.

**What this phase produces:** one new pure module producing a stream-indexed coverage matrix, with
its own JSON Schema; a second new module carrying the portfolio certification gate, with its own
refusal-only outcome vocabulary and its own non-`PORT_` reason namespace; the gates that make
CERT-01's no-PASS prohibition and CERT-02's distinctness executable rather than stated; a prepared,
non-binding portfolio certification recommendation in `06-SIGNOFF-RECOMMENDATION.md`'s form; and one
blocking `checkpoint:human-verify` task presenting it.

**What this phase does not produce:** no re-derivation, re-run or re-certification of any stream
result — the layer references, it never adjudicates (D7-12/D7-13); no repair of Phase 7's three
post-review Warnings, which stay Phase 7 debt under D8-01; no re-presentation of D4-15, D5-13 or
D7-02, all three terminally declined and governed by `CLAUDE.md` § Never re-open a
genuinely-performed checkpoint; no PASS-capable aggregation of any kind; no live run, no evidence
acquisition, no result persistence, no GitHub App use against the target repository, no workflow
dispatch, no push, no merge, no binding activation.

**The fact that shapes this phase.** AA4's own recorded state is `BLOCKED` — 0 executions,
`AA4-BLUTO-ONE-RUN-002` expired unused. CERT-02's gate therefore fails closed on real data
permanently, and its non-blocked arm is exercisable by fixture only. That is not a defect to
engineer around; it is what fail-closed federation looks like when one stream is genuinely blocked,
and D9-01's decision below makes it an honest, tested account rather than an unnoticed vacuity.

The standing scope constraint (`.planning/ROADMAP.md` § Standing Scope Constraint) carries into this
phase unchanged: every success criterion must be checkable by fixture test, code inspection, or
written record.

</domain>

<decisions>
## Implementation Decisions

### The coverage matrix (CERT-01)

- **D9-01: A cell measures the envelope dimensions the layer already reads — nothing recomputed.**
  Each cell is derived from the shipped portfolio envelope: `identity` (the five kinds × the three
  presence states `DECLARED` / `DECLARED_NULL` / `NOT_DECLARED`), citations resolved vs pinned,
  `stream_recorded_state` entries present vs absent, `anchor_status`, and `read_state`. The matrix
  transcribes what Phases 7–8 already prove byte-faithful; it re-derives nothing.

  Reporting coverage of each stream's *own governance content* — CPP3's 22 controls and 0 persistent
  results, RB6G18's certification chain, AA4's D8 gap dispositions — was rejected. Forming a view
  about whether a stream's own numbers are complete or consistent is result adjudication, the
  boundary D7-12/D7-13 draws and `REQUIREMENTS.md` § Out of Scope forbids crossing. Reporting v2.0
  *requirement* coverage per stream was also rejected: that is coverage of this milestone's own work,
  not of the streams, and it duplicates REQUIREMENTS.md's traceability table and each phase's
  VERIFICATION.md.

- **D9-02: Anti-fusion is stream-indexed cells plus a matrix-layer provenance and
  vocabulary-disjointness gate.** Every cell is keyed by `stream_id` and carries its own
  `declared_by` provenance. A gate asserts that no cell's value derives from more than one stream,
  and that the three streams' vocabularies stay disjoint *inside the matrix*.

  This is D8-06's provenance binding and D8-08's COLLAPSED vocabulary-disjointness assertion
  re-applied one layer up, where the aggregate actually lives — reusing two shipped, already
  non-vacuous mechanisms rather than inventing a third. It is the direct discharge of D8-06's stated
  limit: *"provenance binding catches contamination; it does not catch a future consumer that fuses
  three individually-correct envelopes into one. That fusion is Phase 9's surface, and CERT-01 is
  where it must be gated."*

  Rendering from the 3-tuple at report time with no persisted aggregate was rejected: CERT-01 asks
  the matrix to *report*, which implies a citable artifact, and a report with no persisted shape
  gives Phase 9's own gates nothing to assert over — the objection D7-15 raised against consumer
  rules stated in prose. Schema enforcement alone was rejected because a schema constrains shape,
  not derivation: three per-stream cells whose values were computed by averaging would validate
  cleanly, which is the AVERAGED verb D8-08 needed an AST gate to catch.

- **D9-03: The matrix carries no portfolio-level row or column at all.** Three stream-indexed columns
  and nothing that spans them. Criterion 1's *"asserts no portfolio-level PASS"* then becomes
  trivially checkable: there is no portfolio-level anything in the matrix to inspect. Any set-level
  statement lives exclusively in CERT-02's gate object, which reinforces the separation CERT-02
  already demands — the matrix reports, the gate decides, and they are two artifacts.

  A counts-only summary (`read_state: {RESOLVED: 2, BLOCKED: 1}`) was considered and rejected. A
  count is defensibly a fact about the set rather than a verdict about it, but it needs its own
  policing gate (no verdict vocabulary, no boolean, no ratio), and "2 of 3 RESOLVED" reads like a
  score even when it is not — one edit away from the thing criterion 1 forbids. A summary naming the
  gate outcome was rejected on its face: it merges CERT-01's reporting surface with CERT-02's
  deciding surface, and CERT-02's whole requirement is that the certification gate be *distinct*.

- **D9-04: The matrix ships as a pure module plus its own JSON Schema.** A new pure module —
  transitive import closure exactly `{__future__, typing}`, held by `assert_pure` **imported
  verbatim** from `tests/test_aa4_launcher_purity.py` — takes the three envelopes as plain arguments
  and returns a matrix dict, validated by a new `schemas/portfolio_coverage_matrix.schema.json` with
  `additionalProperties: false` at the root. This is D7-09/D8-13's shape unchanged: pure decision
  modules, one impure provider. The human-readable record is a separate CERT-03 artifact (D9-13).

  Adding a `coverage` block to `stream_portfolio_envelope.schema.json` and bumping to `1.2.0` was
  rejected: coverage of a stream is a *derived view over* that stream's envelope, and putting it
  inside the envelope makes the derived and the transcribed indistinguishable — the D-11 conflation
  class this project has now caught in five locations. A written governance document alone was
  rejected because a document cannot be gated for provenance or fusion, leaving D9-02 nothing
  executable to run against and criterion 1 resting on prose.

### The no-PASS prohibition made executable (CERT-01)

- **D9-05: Two legs — a positive vocabulary pin and an absence sweep — because they fail
  differently.**
  - **Positive:** the matrix schema pins each cell's permitted values by **measured equality**
    (`enum` sets asserted with `==`, never with `in` or containment), so no verdict token can
    validate. This is 08-05's `_ARITHMETIC_EXEMPTIONS` discipline and the `ALLOWED_GIT_VERBS ==`
    discipline `test_the_git_verb_allowlist_admits_no_write_verb` already ships.
  - **Absence:** a token/AST gate sweeps the Phase 9 surface for portfolio-verdict vocabulary
    (`PASS`, `FAIL`, `APPROVED`, `CERTIFIED`, and the assembled ruling markers 07-10 already pins),
    carrying a **mandatory non-vacuity control**.

  Schema enum pin alone was rejected: it constrains only what *validates*, and says nothing about a
  module that computes and returns a verdict on a path that never reaches the validator — which is
  exactly how CR-04's five-kind coverage went unenforced in the envelope schema until 08-REVIEW found
  it. Absence alone was rejected: an absence proves nothing about what the matrix *does* emit, so a
  cell carrying a boolean `complete: true` would pass a vocabulary sweep untouched while asserting
  precisely the portfolio-level judgement criterion 1 forbids.

- **D9-06: The certification gate's outcome vocabulary is refusal-only — no affirmative value
  exists.** The enum is of the shape `{BLOCKED, RECOMMENDATION_PREPARED}`. Even with all three
  streams `RESOLVED`, the best value the gate can hold is *"a recommendation is prepared; no ruling
  has been performed."*

  This makes ROADMAP criterion 4 **structural rather than policed**: there is no affirmative verdict
  value for the layer to write, so "the layer cannot write a ruling" is a property of the type, not
  of a check someone must remember to run.

  A PASS-capable outcome guarded by a non-null human-ruling field was rejected on governance grounds,
  not aesthetic ones: that object is a *PASS-capable aggregation*, the exact subject of D4-15's scope
  judgement, which was re-presented at Phase 6's GATE-02 on 2026-08-31 and **terminally declined**.
  Building one here would walk into an open question the developer chose not to rule on. A
  three-valued `BLOCKED / INCOMPLETE / READY_FOR_RULING` enum was considered and rejected as a third
  state whose boundary against the other two needs its own driving test, and whose
  `READY_FOR_RULING` value is unreachable on real data while AA4 is blocked. **Note:** the
  three *refusal conditions* are still distinguished — see D9-08; it is the *outcome enum* that stays
  two-valued.

- **D9-07: The no-verdict sweep covers code, schema, and matrix keys/labels — never transcribed
  values.** RB6G18's own record says `result: PASS` and `status: CERTIFIED`, carried verbatim under
  D7-11. The sweep therefore covers Phase 9's own module source, its schemas, and the matrix's
  structural keys and labels; transcribed cell values are out of scope **by construction**.

  This is defensible because a transcribed value is already protected by three shipped mechanisms: it
  is stream-indexed with `declared_by`, provenance-bound at the matrix layer under D9-02, and
  byte-comparable against its source by IDENT-01's independent re-read. A fabricated `PASS` cannot
  reach a cell without failing a gate that already exists and already passes.

  Sweeping values with a measured exemption map (08-05's shape) was considered — strictly stronger,
  but it needs re-measuring whenever a stream's transcribed surface changes, and turns the gate red
  whenever it does. Sweeping everything with no exemptions was rejected on its face: Ruby's record
  genuinely says `PASS`, so it fires on correct behaviour, and the only ways to green it are to stop
  transcribing the value or to escape it — both of which edit what the record says on its way through
  the layer, D7-11's violation and the reason D8-12 rejected quarantining cross-stream assertions.

- **D9-08: The absence gate's non-vacuity offender is built in-test from fragments assembled at call
  time.** The control concatenates module-level fragments into a verdict-bearing source string at
  call time and asserts the sweep fires on it.

  This is T-7-18's shipped answer to exactly this self-inclusion problem — 07-06 assembled its
  scanned domain token the same way *"since the gate's own file legitimately participates in the
  surface it sweeps"* — and 07-10's anti-fabrication gate carries the same control over five
  assembled ruling-marker tokens. The Phase 9 gate's own test file will contain the very tokens it
  sweeps for, so this is not optional. No filesystem, no `--basetemp` exposure.

  A scratch copy under `tmp_path` was rejected because `pyproject.toml` pins
  `--basetemp=.pytest-temp`, a fixed path — two pytest runs in this tree delete each other's live
  `tmp_path`, the hazard 08-CONTEXT already carried as a caveat. Neutralise-and-restore against the
  real module in place was rejected because it mutates a tracked path in a worktree carrying 7
  modified / 248 untracked Wave 2D paths (T-1-11) — the reason D8-07 moved away from it.

### Fail-closed behaviour with a permanently-blocked stream (CERT-02)

- **D9-09: The permanently-blocked arm is accepted and disclosed in writing, with a
  turns-red-on-change control.** Three parts, all following 08-06's shipped and verified shape:
  1. a **written ruling in the module's own docstring** naming the non-blocked arm as fixture-only
     and stating why;
  2. a **non-vacuity test** proving the fixture arm is *capable* of firing;
  3. a test asserting that **AA4's recorded state is `BLOCKED` today** — so the day that changes, the
     gate turns red rather than leaving stale prose behind.

  Part 3 is `test_neither_cpp3_nor_aa4_declares_a_cross_stream_assertion_today`'s shape exactly,
  already shipped, verified, and cited in `08-VERIFICATION.md` § Known, Explicitly-Accepted
  Limitation as the honest account rather than a fabricated live input.

  Narrowing the gate's blocked condition to *unreadable* only — making the non-blocked arm live,
  since all three streams read cleanly — was rejected. It is D7-08's two-typed-state distinction
  (`read_state` vs `stream_recorded_state`) applied at the gate, which is technically coherent, but
  CERT-02's own words are *"incomplete, unreadable, **or blocked**"*, and reading them as only
  "unreadable" narrows the requirement rather than implementing it.

- **D9-10: One reason code per CERT-02 condition, each with its own dedicated driving test.** Three
  distinct codes for *incomplete*, *unreadable* and *blocked*. A reader learns *why* the portfolio is
  not certifiable — AA4 blocked by its own record is a materially different fact from AA4 unreadable,
  and D7-08 exists precisely to keep those two apart. Verification will read CERT-02's text clause by
  clause, the same way ROADMAP criterion 2's three verbs each needed their own red observation under
  D8-08.

  A single refusal code with a detail field naming the offending streams was rejected: the three
  conditions would then differ only by a value inside a payload (the D-11 conflation class), and a
  test asserting "the gate refused" would pass identically whichever condition fired, leaving two of
  CERT-02's three clauses with no control named for them. No differentiation at all was rejected as
  discarding the distinction CERT-02's own wording draws.

- **D9-11: Distinctness is proven by its own module, its own reason namespace, and a bidirectional
  disjointness test.** The gate is its own module with its own reason-code prefix, and a test asserts
  disjointness **in both directions**: no certification code appears in any stream's
  `PRIMARY_REASON_PRECEDENCE`, and no stream code can be a certification outcome.

  This is `tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_across_streams`
  — already shipped and passing for the three streams — extended to a fourth vocabulary, so the
  mechanism proving distinctness is one the layer already runs.

  Purity-as-distinctness (the gate consumes only envelopes, never the object store) was considered
  and is worth having on its own merits, but it proves the gate is *downstream* of the stream gates,
  not that its verdict vocabulary is *separate* from theirs — which is what CERT-02's word "distinct"
  is about. Separate schema and separate artifact alone was rejected because two schemas can carry
  the same enum values: nothing there stops a certification outcome from being spelled `RESOLVED`.

- **D9-12: Certification codes carry a non-`PORT_` prefix, with Phase 9 owning its own coverage
  assertion.** This follows `src/hayes_verify/stream_identity_authority.py`'s shipped precedent
  verbatim — its four `CLAIM_*` constants are deliberately un-prefixed because *"a `PORT_`-prefixed
  constant in a `stream_`-stemmed file would fall inside the reach of this phase's reason-code
  coverage and namespace gates, which this module must not join — it is not a stream adapter and
  emits no envelope."* The certification gate emits no envelope either.

  Phase 9 therefore owns a coverage assertion over its own namespace: every certification code needs
  a dedicated driving test, and a code named only under a negated assert counts as `negative_only`,
  never covered. Prefer reusing `tests/aa4_suite_coverage_analyser.py` parameterised on prefix if
  that is clean; otherwise copy-and-scope per 06-CONTEXT's convention. **Do not widen the shipped
  `PORT_` gate** to cover a non-adapter module.

  Spelling the codes in whichever stream's namespace caused the refusal was rejected on its face: a
  certification refusal is the portfolio gate's own judgement about the set, not a stream's report
  about itself, and putting it in a stream's namespace is the authority substitution IDENT-03 exists
  to refuse.

### The certification record and the ruling checkpoint (CERT-03)

- **D9-13: The record is v1.0's shipped `RULING NOT PERFORMED` form, copied and scoped to Phase 9.** A
  markdown record carrying the literal `RULING NOT PERFORMED` marker under its own distinct heading,
  policed by a **four-state gate** copied and scoped from `tests/test_d8_closure_checkpoint_d4_15.py`:
  a verbatim developer response, `RULING NOT PERFORMED` with a reason, `PARTIAL RULING`, or an
  explicit **`DEFECT`** for a record carrying neither. D3-29 made that check continuous — it runs on
  every pytest invocation rather than only when someone remembers a reporting command.

  This is literally *"the form v1.0 established"* that criterion 3 names, already shipped four times
  (Phases 4, 5, 6, 7), and copy-and-scope is 06-CONTEXT's convention. **Carry Phase 4's CR-06
  loop-skip fix**: a `pytest.skip` raised inside a `for` loop aborts the entire test, which once
  suppressed every later plan's DEFECT check.

  A JSON record with a `ruling` field was rejected: criterion 3 names the *form* specifically, not
  just the words, and a JSON field is a different artifact making the same claim. A prose record plus
  a machine mirror was rejected as a second place the same governance fact lives, needing its own
  divergence gate — and a divergence gate passes happily when both copies are wrong.

- **D9-14: Phase 9 presents a real blocking human checkpoint.** A task carrying
  `type="checkpoint:human-verify" gate="blocking"` with `autonomous: false` in the plan frontmatter,
  presenting a prepared, **non-binding** recommendation in `06-SIGNOFF-RECOMMENDATION.md`'s form:
  a `RECOMMENDATION ONLY` header, facts **re-measured rather than restated**, and proposed
  replacement text the developer may adopt, amend, or decline. Whatever the developer says —
  including "Decline to rule now" — is recorded **verbatim**, with nothing inferred and no ruling
  authored.

  Shipping `RULING NOT PERFORMED` from the start with no checkpoint task was rejected: it decides on
  the developer's behalf that the question is not worth asking, and the record shows this developer
  wants these presented — D3-29 was ruled on, D4-15, D5-13 and D7-02 were each presented and
  declined. Presenting it *is* CERT-03. A checkpoint made conditional on the gate not refusing was
  rejected because the gate always refuses while AA4 is blocked, so "conditional" resolves to
  "never" — a checkpoint that structurally cannot fire, documented as a checkpoint, the
  claimed-but-never-written class `CLAUDE.md` records from Phase 1.

- **D9-15: Criterion 4 is proven by three legs that fail differently.**
  - **Capability leg** — the certification module is pure, closure exactly `{__future__, typing}`
    under `assert_pure`, and no writer exists anywhere in the Phase 9 surface. Catches a widened
    capability at review time. (`aa4_run_record_sink.py` remains the layer's only sink and Phase 9
    does not touch it.)
  - **Anti-fabrication leg** — 07-10's token gate over the certification record, with D9-08's
    mandatory non-vacuity control over assembled ruling-marker tokens. Catches a ruling that was
    *authored* rather than given.
  - **Four-state record gate** — D9-13's copy. Catches a record in neither permissible state, as an
    explicit `DEFECT`.

  Capability alone was rejected: capability says nothing about the *record*, and a ruling fabricated
  into a markdown SUMMARY by an agent needs no write capability in the layer at all — which is
  precisely how Phase 1's checkpoint was defeated. The four-state gate alone was rejected: it
  validates the record's *state*, not its authorship, and has no view on whether the layer's code
  could write one.

- **D9-16: One new, strictly-scoped question; D4-15, D5-13 and D7-02 stay closed and are named as
  closed.** The checkpoint asks **only** about portfolio certification. The recommendation document
  names all three prior judgements as **terminally declined** under D3-29/D4-15 completion semantics
  and does not re-present, re-rule, or re-open any of them — `CLAUDE.md` § Never re-open a
  genuinely-performed checkpoint is binding here.

  It also records **why D4-15 is not re-raised** even though Phase 9 builds an aggregate: D9-06 makes
  the gate refusal-only, so Phase 9 builds no PASS-capable aggregation and D4-15's subject does not
  recur. Re-presenting D4-15 as "newly relevant" was rejected — it was genuinely presented and
  explicitly declined on 2026-08-31, and re-presenting a declined question is re-opening it whatever
  the framing; the declining is itself a governance record. Mentioning none of them was rejected
  because silence invites a future agent to re-raise the aggregation question, which is the failure
  mode the explicit naming prevents.

### Claude's Discretion

The user selected the recommended option in all sixteen questions across all four discussed areas; no
decision was left to Claude's judgement. Downstream agents retain normal latitude on implementation
shape — module and file names, the matrix's key structure, the exact spelling of the two outcome
enum members and the three refusal codes, test function names, and plan/wave decomposition — subject
to the constraints in `<code_context>`, notably the D5-16 name-marker collision rule, the
no-`conftest.py` convention, the credential-sweep rule about synthetic controls, and D9-12's
coverage requirement that every certification code have a dedicated driving test.

Two questions were raised during discussion and deliberately left as planner-level calls; both are
recorded in `<specifics>` rather than decided here.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Phase scope and requirements
- `.planning/ROADMAP.md` § Phase 9: Coverage Matrix & Portfolio Certification Gate — the goal and the
  four success criteria this phase is verified against
- `.planning/ROADMAP.md` § Standing Scope Constraint — carried into this phase unchanged
- `.planning/REQUIREMENTS.md:69-76` — CERT-01, CERT-02, CERT-03 full text; traceability rows at
  `:123-125`
- `.planning/REQUIREMENTS.md:8-24` — the PORT-01..04 anchors and the decomposition rule. Phase 9
  discharges **PORT-04 in full** (CERT-01..03) and is the last requirement work in v2.0
- `.planning/REQUIREMENTS.md:90-106` — § Out of Scope. Two entries bear directly on this phase:
  *"Portfolio certification recorded by an agent — CERT-03. An agent may prepare a recommendation; it
  may not rule"*, and *"Re-deriving, re-running, or re-certifying any stream result"*
- `.planning/PROJECT.md` § Current Milestone — the hard boundary carried from v1.0, and § Key
  Decisions, whose row *"An agent may prepare a recommendation but never rule, and never record a
  ruling not given"* is what D9-14/D9-15 discharge
- `CLAUDE.md` — **binding**: the mitigation-must-name-its-enforcing-check rule; § Human checkpoints
  (never satisfied by agent-authored text, never auto-approvable regardless of
  `workflow.auto_advance`, a partial ruling closes only the part ruled on); § Never re-open a
  genuinely-performed checkpoint, which governs D9-16; the interpreter-binding (T-1-28) and
  protected-worktree (T-1-11) invariants

### Phases 7 and 8 — what this phase builds directly on
- `.planning/phases/08-identity-preservation-non-substitution/08-CONTEXT.md` — the D8-01..D8-17
  decision set. Load-bearing for Phase 9: **D8-06** (its stated limit *is* CERT-01's mandate — read
  the "Known limit" paragraph), **D8-08** (the COLLAPSED vocabulary-disjointness assertion D9-02
  reuses), **D8-10/D8-11** (the authority predicate Phase 9 consumes rather than reimplements),
  **D8-13** (the pure-module shape D9-04 copies)
- `.planning/phases/08-identity-preservation-non-substitution/08-CONTEXT.md` § Deferred Ideas — two of
  its entries are now Phase 9 scope: gating the fusion of three individually-correct envelopes, and
  the coverage matrix / certification gate themselves
- `.planning/phases/08-identity-preservation-non-substitution/08-VERIFICATION.md` § Known,
  Explicitly-Accepted Limitation — **the shape D9-09 copies**: a fixture-only arm disclosed in
  writing, proven capable of firing, and paired with a test that turns red the day real data changes
- `.planning/phases/07-stream-evidence-readers/07-CONTEXT.md` — D7-07 (per-stream reason namespaces),
  D7-08 (two typed state fields, never one — the distinction D9-10 rests on), D7-11 (verbatim
  transcription, the reason D9-07 exempts transcribed values), D7-12/D7-13 (reference integrity, not
  result adjudication — the boundary D9-01 stays inside), D7-15, D7-19
- `.planning/STATE.md` § Accumulated Context `:278-289` (Phase 8's per-plan decision log);
  § Blockers/Concerns `:295-346` — the D7-02 live operational exposure and the three terminally
  declined checkpoints D9-16 names as closed

### The v1.0 governance forms this phase copies
- `.planning/phases/06-d8-gate-closure/06-SIGNOFF-RECOMMENDATION.md` — **the form D9-14's prepared
  recommendation takes.** 165 lines: `RECOMMENDATION ONLY` header, § 1 *what is actually true today,
  re-measured rather than restated*, § 4 Recommendation, § 5 proposed replacement text, § 6 *what I
  did not do*
- `tests/test_d8_closure_checkpoint_d4_15.py` — **the four-state gate D9-13 copies and scopes.** Read
  its module docstring in full: it records the Phase 1 fabrication, Phase 2's structural rebuild,
  D3-29's continuous form, and Phase 4's CR-06 loop-skip fix
- `tests/test_d8_closure_checkpoint_d5_13.py` — the sibling instance, proving two judgements are kept
  in two files so a response on one settles nothing about the other
- `.planning/phases/06-d8-gate-closure/06-CONTEXT.md` — the copy-and-scope convention D9-12 and D9-13
  both invoke: *do not widen a prior phase's gate*

### The Phase 7/8 code surface Phase 9 consumes
- `src/hayes_verify/stream_portfolio_reader.py` — `STREAM_IDS`, `read_all_streams` (returns a
  3-tuple, never a merged object), `PortfolioStreamSetError`, `PortfolioStreamProvenanceError`,
  `_verify_envelope_provenance`, `_REASON_PREFIX_BY_STREAM`. Read the module docstring in full: it
  states the raise-vs-classify rule and D8-09's binding
- `src/hayes_verify/stream_identity_authority.py` — **the precedent D9-12 follows verbatim.** Its
  four `CLAIM_*` constants and the docstring paragraph at `:66-69` explaining why they are not
  `PORT_`-prefixed. `Claim`, `Verdict`, `derive_authority_stream`, `evaluate_claim` — `evaluate_claim`
  is consumed at the test tier only, by
  `tests/test_portfolio_certification_gate.py::test_no_certification_refusal_rests_on_another_streams_authority`;
  no production module calls it, and `stream_identity_authority.py`'s own module docstring is this
  claim's canonical, up-to-date statement, naming the production protection that runs instead.
  *(Corrected by plan 11-08, D11-07 — this clause previously implied production consumption of
  `evaluate_claim` by Phase 9's gate; measured, no production module calls it. Re-corrected
  2026-09-05, per the phase-11 verifier's finding — the intervening text here additionally claimed
  "exactly one call site, anywhere [in this repository]" (comma inserted so this correction does not
  itself reproduce the false claim's exact wording), which is checkably false:
  `evaluate_claim` is called seventeen times across `tests/`, fifteen of them inside its own
  dedicated unit-test file, `tests/test_stream_identity_authority.py`. The claim this repository
  actually enforces, restated above, is narrower: no module under `src/hayes_verify/` imports or
  calls `evaluate_claim`, and every call site lives under `tests/` — pinned by
  `tests/test_stream_identity_authority.py::
  test_no_production_module_imports_the_stream_identity_authority`. Full disclosure:
  `11-CONTROL-DECISIONS.md` § Section 7.)*
- `schemas/stream_portfolio_envelope.schema.json` — schema_version `1.1.0`, twelve required
  properties, `additionalProperties: false`, `$defs.identity_covering_the_five_kinds` with five
  `contains`/`minContains: 1`/`maxContains: 1` arms. D9-01's cells derive from `identity`,
  `citations`, `stream_recorded_state`, `anchor_status`, `read_state`
- `schemas/stream_manifest.json` — the pinned commits, artifact paths, anchor pins, nine citations,
  and the per-stream identity block
- `src/hayes_verify/stream_adapter_{aa4,ruby,cpp3}.py` — `ARTIFACT_PATHS`, `IDENTITY_SOURCES`,
  `PRIMARY_REASON_PRECEDENCE`. D9-11's bidirectional disjointness test reads the third
- `tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_across_streams`
  — **the shipped mechanism D9-11 extends to a fourth vocabulary**
- `tests/test_stream_adapters_purity.py` — applies `assert_pure` to the three adapters plus
  `stream_identity_authority`, and asserts it **raises** for the reader. D9-04's and D9-15's modules
  join the former set
- `tests/test_aa4_launcher_purity.py` — `ALLOWED_IMPORTS = {"__future__", "typing"}`,
  `import_closure`, `assert_pure`. **Import verbatim, never copy** — ROADMAP criterion 4 names both
- `tests/test_stream_phase_governance.py` — Phase 7/8's governance gates: the interpreter-binding
  gate, the anti-fabrication gate whose non-vacuity shape D9-08 copies, and 08-05's
  `_ArithmeticVisitor` / `_TranscriptionValueVisitor` with the measured-equality
  `_ARITHMETIC_EXEMPTIONS` map D9-05 cites
- `tests/test_stream_mutation_proof.py` — the 18-object enumeration and
  `test_the_git_verb_allowlist_admits_no_write_verb`'s measured-equality discipline

### Suite-wide gates any new file must clear
- `tests/test_aa4_suite_offline.py` — suite-wide import confinement and the sanctioned
  network-capable-import map. Phase 9's modules are pure, so they must **not** be added
- `tests/test_aa4_suite_credential_sweep.py` — repository-wide over tracked **and** untracked paths.
  Phase 9's fixtures must *describe* any synthetic control, never reproduce a credential-shaped one
- `tests/aa4_suite_coverage_analyser.py` + `tests/test_aa4_suite_coverage.py` — the `PORT_`-scoped
  reason-code coverage gate. D9-12 says **do not widen it**; parameterise on prefix or copy-and-scope
- `tests/aa4_suite_structural_map.py` + `tests/test_aa4_suite_structural_map.py` — the D5-16
  name-marker surface every new file is checked against

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets

- **`read_all_streams()`** (`stream_portfolio_reader.py:315`) — returns a 3-tuple in `STREAM_IDS`
  order, provenance-verified twice. Phase 9's matrix module takes those three envelopes as plain
  arguments; it never calls git, never reads the manifest, and never constructs a provider.
- **`test_the_reason_vocabularies_do_not_overlap_across_streams`** — the shipped three-way
  disjointness test. D9-11 extends it to a fourth vocabulary rather than writing a new mechanism.
- **`_REASON_PREFIX_BY_STREAM`** (`stream_portfolio_reader.py:128`) and the identical table in
  `stream_identity_authority.py:60` — the duplicate-then-cross-check discipline Phase 9's own
  namespace table should follow.
- **`evaluate_claim` / `derive_authority_stream`** (`stream_identity_authority.py`) — D8-10 built
  these explicitly so *"Phase 9's certification gate consumes it rather than reimplementing it"*.
  `derive_authority_stream` returns `None` rather than raising on a malformed envelope (CR-03's fix).
- **07-10's anti-fabrication gate + its five-token non-vacuity control** — the shipped model D9-08
  copies, and the one that already solved the gate-sweeps-its-own-file problem (T-7-18).
- **`06-SIGNOFF-RECOMMENDATION.md`** — a complete, shipped worked example of the prepared-but-
  non-binding recommendation form D9-14 requires. Follow its section shape.
- **`tests/test_d8_closure_checkpoint_d4_15.py`** — the four-state checkpoint gate, in its most
  corrected form (Phase 6's, which is Phase 5's, which carries Phase 4's CR-06 fix).

### Established Patterns

- **Purity is structural, not intended.** Every pure module's transitive import closure is exactly
  `{__future__, typing}`, and `assert_pure` checks a **subset** relation — so a claim of "exactly"
  needs its own exact-set pin, the correction 08-REVIEW WR-03 made to
  `stream_identity_authority`'s docstring. Phase 9's two new modules need both assertions if they
  claim "exactly".
- **D-05: classify, never raise** — every provider exception is caught at the consuming seam and
  converted to a governed stop with a named reason code. The three deliberate exceptions
  (`UnsupportedGitVerbError`, `PortfolioStreamSetError`, `PortfolioStreamProvenanceError`) are all
  structural programming errors at a capability boundary. Phase 9 must decide which side its gate
  sits on — see `<specifics>`.
- **A regression test must be observed failing against the pre-fix defect**, and an absence gate is
  never believed without a non-vacuity control. Applies to D9-05's absence sweep, D9-09's fixture arm,
  and D9-11's disjointness test.
- **Measured equality, never containment.** `ALLOWED_GIT_VERBS == {...}`, `_ARITHMETIC_EXEMPTIONS`
  equality-checked, `compared == 4`. Phase 9's enum pins and coverage assertions follow.
- **Derive what is derivable, pin what can drift, make the divergence fail** (D6-02 → D7-01 → D8-11).
- **D5-16 name-marker collision rule** — every new file is checked against 11 name markers plus 2
  fixture-directory prefixes. A collision breaks a *prior* phase's gate and surfaces as "Phase N
  broke" mid-execution. This phase adds several new files, including two new `schemas/` entries.
- **No `tests/conftest.py`, no `tests/__init__.py`** (D-20) — helpers stay module-local; both are
  currently absent and asserted so.
- **Environment invariants (`CLAUDE.md`, both measured):** always `./.venv/Scripts/python.exe`, never
  bare `python` (T-1-28). Never `git clean` / `reset` / `stash` / `checkout --`; never
  `ruff check --fix` or repo-wide `ruff check src tests` (T-1-11). Lint only the files the task edits.
- **The code-review Tier-3 git-diff fallback returns far more than the phase surface** in this
  repository. Scope explicitly or pass `--files`.

### Integration Points

- **Phase 9 adds two new modules and (at least) one new schema, and modifies no Phase 7/8 artifact.**
  Unlike Phase 8 — which edited `stream_portfolio_envelope.schema.json` and forced careful wave
  ordering — D9-04 deliberately keeps the envelope untouched, so the schema gate cannot turn red
  between plans.
- **Test baseline is 1048 passed, 0 failed** at Phase 8 close (`08-VERIFICATION.md` § Method).
  Re-measure before editing rather than quoting it; a regression is never absorbed. The full suite
  takes roughly 8 minutes.
- **`git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0** — the D-01 pin.
  Phase 9 adds no dependency and must not modify pytest or ruff configuration.
- **`pyproject.toml` pins `--basetemp=.pytest-temp`.** Two pytest runs in this tree delete each
  other's live `tmp_path`. D9-08 avoids `tmp_path` entirely; anything else that uses it inherits the
  hazard.
- **The protected worktree baseline is 7 modified tracked / 248 untracked** Wave 2D paths. Stage by
  explicit path.
- **Ruff 0.16.3**; the AA4 lint surface is a derived file set with a pinned suppression set. Adding
  files changes that derivation — re-derive, do not assume.
- **Waves are strictly sequential in this repository.** Two plans running pytest concurrently collide
  on the fixed `--basetemp`, so no two plans may share a wave — the Phase 7/8 constraint carries
  forward unchanged.
- **The blocking checkpoint (D9-14) means `autonomous: false` in that plan's frontmatter**, and it is
  never auto-approvable regardless of `workflow.auto_advance`. Phase 9 does not close on ROADMAP
  criterion 3 until a developer's genuine response — or an explicit non-ruling — is recorded.

</code_context>

<specifics>
## Specific Ideas

- **"The matrix reports; the gate decides."** D9-03's one-line justification, and the sentence that
  most compactly states Phase 9's shape. Two artifacts, two purposes, and CERT-02's word *distinct*
  is what forbids merging them. If a downstream agent finds itself putting a portfolio-level value
  into the matrix, that is the line being crossed.

- **Criterion 4 should be true by type, not by test.** D9-06's refusal-only enum means there is no
  affirmative verdict value in the layer at all. The three legs of D9-15 then confirm a property that
  is already structural, rather than policing one that is merely intended — the difference `CLAUDE.md`
  draws between a mitigation and a description of an intention.

- **Do not tidy the asymmetry** — carried forward from 07-CONTEXT and 08-CONTEXT, and still
  load-bearing. AA4's recorded state is blocked, Ruby's and C++'s are certified closed; AA4 declares
  four artifacts and no citations, Ruby one and two, CPP3 one and seven; the five identity kinds are
  not declared uniformly. **A coverage matrix is the single most tempting place in this milestone to
  flatten all of that into a uniform grid, and flattening it *is* the collapse IDENT-02 exists to
  catch.** D9-01's three-state presence values and D9-02's stream-indexed cells are what let the
  asymmetry be recorded rather than smoothed.

- **Open question left to the planner — what "incomplete" means, precisely.** CERT-02 names three
  refusal conditions and D9-10 gives each its own code, but *incomplete* is the one with no shipped
  definition. Does a stream that reads cleanly, resolves every citation, and declares
  `NOT_DECLARED` for two of its five identity kinds count as incomplete? Under D7-12/D7-13 a stream
  legitimately carrying no reviewer identity is **recorded, never judged** — so "incomplete" probably
  cannot mean "does not declare all five", or the gate starts adjudicating stream records. The
  planner should define it explicitly, in the plan, and name the test that fires on it.

- **Second open question — raise or classify, under D-05.** The certification gate takes three
  envelopes as arguments. If one is malformed, is that a governance condition (classify to a refusal
  code) or a structural programming error at a capability boundary (raise, like
  `PortfolioStreamProvenanceError`)? `stream_identity_authority`'s own docstring § *Which side of
  D-05 this module sits on* is the precedent to follow, and CR-03 is what happened when the answer
  was written down but not enforced. Neither this nor the question above changes any decision above.

- **A third, smaller one, raised in 08-CONTEXT and still open:** whether the matrix pins the envelope
  `schema_version` at `1.1.0` and fails closed on drift. D6-02's *derive what is derivable, pin what
  can drift* suggests yes; it is a planner-level call.

</specifics>

<deferred>
## Deferred Ideas

- **Phase 7's three post-review Warnings** — still recorded Phase 7 debt, deliberately not folded
  into Phase 8 by D8-01 and not folded into Phase 9 either: (1) fail-open citation classification
  shared by the Ruby and CPP3 adapters when `resolution_state` is unrecognised or missing;
  (2) case-sensitive string-equality hash comparison in the Ruby adapter; (3) the manifest's
  per-citation `object_type` cross-checked only by a pytest fixture rather than by the running
  composition root. All three are `07-VERIFICATION.md:160-164`. They belong to ADAPT-04/ADAPT-05 and
  route to a quick task or a lane.

- **08-REVIEW.md's four Info-level findings (IN-01..04)** — correctly left out of Phase 8's fix scope
  and not adopted here.

- **Creating local anchor tags for the Ruby and C++ commits** — D7-02's prepared recommendation,
  presented at 07-10's blocking checkpoint on 2026-09-02 and **declined ("Decline to rule now")**.
  Terminal, not pending. Phase 9 does **not** re-present, re-rule, or re-open it. The exposure stands
  reported and unguarded, and the sibling worktree `C:/temp/hayes-rb0-benchmark` remains load-bearing
  for two of three streams.

- **D4-15 (the write capability and the PASS-capable aggregation) and D5-13 (reason-vocabulary
  completeness)** — both re-presented at Phase 6's GATE-02 on 2026-08-31 and separately declined.
  Terminal. D9-16 names them as closed in Phase 9's recommendation document and does not re-present
  them. D9-06 additionally removes the reason D4-15 might have seemed to recur: Phase 9's gate is
  refusal-only and builds no PASS-capable aggregation.

- **A counts-only summary row on the coverage matrix** — considered under D9-03 and rejected, but a
  defensible shape if a future consumer genuinely needs set-level counts. It would need its own
  policing gate (integers and stream-id lists only; no verdict vocabulary, no boolean, no ratio).

- **Sweeping transcribed values for verdict vocabulary with a measured exemption map** — considered
  under D9-07 and rejected as strictly stronger but higher-maintenance. If the layer ever stops
  provenance-binding cells, this becomes necessary rather than optional.

- **The milestone-level discharge of anchors PORT-01..04** — raised and not selected for discussion.
  Phase 9 discharges PORT-04's requirements; whether the anchor set is formally retired belongs to
  `/gsd:complete-milestone`, not to a phase plan. `REQUIREMENTS.md:23-24` states the rule: *an anchor
  is discharged when every requirement decomposing from it is verified.*

- **D9-01..03, the one-run request package** — still deferred behind v2.0; all four of its
  prerequisites remain outside this repository's power to change. *(Note the id collision with this
  phase's own decision numbering — the D9-NN decisions above are Phase 9 discussion decisions, not
  the D9-01..03 milestone requirements.)*

</deferred>

---

*Phase: 9-Coverage Matrix & Portfolio Certification Gate*
*Context gathered: 2026-09-02*
