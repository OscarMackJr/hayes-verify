# Phase 7: Stream Evidence Readers - Context

**Gathered:** 2026-09-01
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 7 delivers **a read-only reader**: three stream adapters that resolve the AA4, Ruby and C++
evidence chains from committed Git objects in this repository's object store, and emit one governed
envelope per stream, with every citation proven to resolve. It is the first phase of milestone v2.0
and satisfies ADAPT-01..ADAPT-05 and REF-01.

**What this phase produces:** three per-stream adapters (pure), one impure read-only Git object
provider, one portfolio envelope schema, one committed pinned manifest of stream object names, and
the fixture tests and gates that prove all of it.

**What this phase does not produce:** no identity-preservation or non-substitution proof (Phase 8,
IDENT-01..03 / REF-02..03), no coverage matrix and no portfolio certification gate (Phase 9,
CERT-01..03), no re-derivation, re-run or re-certification of any stream result, no live run, no
evidence acquisition, no result persistence, no GitHub App use against the target repository, no
workflow dispatch, no push, no merge, no binding activation. The layer references. It creates
nothing.

The standing scope constraint (`.planning/ROADMAP.md` § Standing Scope Constraint) carries into this
phase unchanged: every success criterion must be checkable by fixture test, code inspection, or
written record.

</domain>

<decisions>
## Implementation Decisions

### Stream addressing and anchoring

- **D7-01: Address every stream by full 40-character commit name, pinned in a committed manifest.**
  The manifest carries the full object names for all three streams; a gate asserts that the
  abbreviated forms written inside the source records — `ADAPT-05`'s own `b51c050f63`, and the CPP3
  record's six 10-character `required_evidence_commits` — expand to exactly those names. This is
  D6-02's discipline applied to this phase: derive what is derivable, pin what can drift, and make a
  divergence between the two fail rather than pass quietly. It also gives Phases 8 and 9 a single
  place to cite.

  **Measured, not assumed** (2026-09-01, this repository):

  | Stream | Pinned commit | Artifact |
  |---|---|---|
  | AA4 | `c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b` (tag `v1.0.1`) | four records, see D7-05 |
  | Ruby | `01954bdfa33b9413c1c279dd82eee15bc243d0ef` ("Certify final Ruby integration closure") | `generated/ruby-benchmark/rb6g18/certification/rb6g18_final_closure_certification.json` |
  | C++ | `b51c050f639b1c8dfe9440296021b928f6f8aec6` ("Close CPP3 demonstration roadmap") | `generated/cpp-benchmark/cpp3/roadmap-closeout-review/cpp3_roadmap_closeout_review.json` |

- **D7-02: The Ruby and C++ objects are not reachable from any ref. Report that; never repair it.**
  This was measured, and it materially qualifies `PROJECT.md`'s claim that "all three evidence chains
  are in this repository's object store, verified rather than assumed". The claim is true — and
  weaker than it reads:

  - `git for-each-ref --contains b51c050f63` returns **nothing**. Same for `01954bdfa3`.
  - Neither is an ancestor of `HEAD`; `git merge-base --is-ancestor` exits 1 for both.
  - `01954bdfa3` **is** an ancestor of `b51c050f63` — both streams hang off one line of history.
  - That line's only anchor is the **detached HEAD of a sibling worktree** at
    `C:/temp/hayes-rb0-benchmark` (confirmed via `git worktree list`). That is why
    `git rev-list --all` finds them while no ref contains them.
  - Consequence: removing or pruning that worktree makes the entire v2.0 evidence base
    unreachable and eligible for `git gc`.

  The envelope therefore carries **anchor status as a first-class typed field** — whether the object
  is reachable from a ref, what anchors it, whether it is an ancestor of `HEAD`. The layer **does
  not** create tags, branches, or any other ref to make the objects durable. Creating a ref is a
  repository mutation, and this layer's entire identity is that it references and creates nothing.
  Phase 7 surfaces this as a **named recommendation for a human**, in the prepared-recommendation
  form v1.0 established — it does not act on it and does not rule on it.

- **D7-03: An unresolvable pinned object produces both a governed `BLOCKED` envelope and a red
  gate.** The adapter returns `BLOCKED` with its own reason code — never a silent omission from the
  portfolio (ADAPT-02) — **and** a separate test asserts the three streams resolve against the live
  object store, so a pruned object turns the suite red rather than quietly degrading the portfolio
  to two streams. ROADMAP criteria 1 and 3 both need this; the envelope alone satisfies neither,
  because a suite that stays green while the evidence base vanishes teaches nothing until Phase 9
  runs.

- **D7-04: All three adapters use one addressing mechanism against one provider.** AA4 reads by
  pinned commit name too, not by path at `HEAD`, even though its records currently live at `HEAD`.
  This keeps the AA4 envelope reproducible as `planning/aa4-d8-milestone` advances through Phases
  7–9, and it makes IDENT-01's byte comparison in Phase 8 mean the same thing for every stream.

- **D7-05: AA4 pins to the `v1.0.1` tag's commit, `c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b`.**
  AA4's closed state — `0` executions, an expired and unconsumed authorization, D8 closed — is
  exactly what v1.0 shipped, and `v1.0.1` is a real ref, so unlike the other two streams this anchor
  cannot be pruned. **Verified** that commit carries all four AA4 governance records:
  `schemas/aa4_one_run_authorization.json`, `schemas/aa4_d8_closure_record.json`,
  `docs/aa4-d8-implementation-review.md`, `docs/aa4-d8-corrected-readiness-declaration.md`.
  The asymmetry is deliberate and must be reported honestly: AA4's anchor is a tag, the other two
  streams' is a sibling worktree's detached HEAD.

### Envelope shape and reason vocabulary

- **D7-06: The portfolio envelope gets its own schema with its own `$id`, reusing the proven
  structure.** `$defs`/`$ref` for repeated shapes, and `allOf`/`if`/`then` coupling state to reasons
  so a silent-default record is invalid by construction — the two features
  `schemas/aa4_governed_result.schema.json` chose and that have held for four modules. But it is a
  **new** schema, not a widening: 06-CONTEXT records the convention explicitly — *copy and scope to
  the phase, do not widen a prior phase's gate*. The v1.0 schema stays byte-unchanged, along with
  D-15's claim that it is "the one envelope all four AA4 modules return", and its golden comparison
  survives.

  Note the concrete blocker on reuse: that schema pins `module` to `^aa4_[a-z0-9_]+$` and `mode` to
  a const `STATIC`. Reusing it would force an `aa4_` prefix onto the Ruby and C++ adapters, which is
  the stream-identity blurring IDENT-03 exists to prevent.

- **D7-07: A distinct reason-code namespace per stream — `PORT_AA4_*`, `PORT_RB_*`, `PORT_CPP3_*`.**
  A Ruby reason code appearing in an AA4 envelope becomes detectable by pattern rather than by
  inspection, which makes IDENT-03's non-substitution check structural a phase early. It also keeps
  Phase 5's coverage analyser honest: each code has exactly one stream's path that proves it, so
  "which path covered this code" is never ambiguous.

- **D7-08: Two typed top-level state fields, never one.**
  - `read_state` — `RESOLVED` / `BLOCKED`. This is the reader's own verdict **about reading**, and
    about nothing else.
  - `stream_recorded_state` — transcribed verbatim from that stream's own artifact, per stream,
    **never normalized into a shared enum**. CPP3 records `status: COMPLETE`; RB6G18 records
    `status: CERTIFIED` and `result: PASS`; AA4 records `expired` / `closed`. These are not the same
    vocabulary and must not be made to look like one.

  Folding both into a single field is the D-11 conflation this project has now caught in three
  separate locations. Here it would be especially destructive: AA4's recorded state **is** blocked
  by design, so every AA4 envelope would read identically to a total read failure.

- **D7-09: Pure adapters, one impure provider — the D2-07 shape, unchanged.** The three adapters are
  pure decision modules whose transitive import closure is exactly `{__future__, typing}`, provable
  by `assert_pure` **verbatim**. All git access and all JSON parsing happen in one auditable impure
  provider behind an injected Protocol. This is the only shape that lets ROADMAP criterion 4 cite
  `import_closure` / `assert_pure` as written rather than a weaker variant — the distinction Phase 4
  had to make when `assert_pure`'s blanket rule could not express D4-08's exception.

- **D7-10: The impure provider is a new sibling module; `aa4_git_object_provider.py` stays
  byte-unchanged.** It carries the same three capability controls **verbatim**, not by reference:
  `ALLOWED_GIT_VERBS` (whitelist, never denylist), `ALLOWED_GIT_ENV_NAMES`, `GIT_CONFIG_OVERRIDES`,
  and `repository_root_confirmed`. Rationale: the Phase 2 module's docstring, its five named gates,
  and its CR-02/CR-03 controls were all written around a fixed `BINDING_SOURCE_REF = "HEAD"`, and
  four shipped tests depend on it; parameterizing that ref would put a v1.0 module and its seven-key
  `GitObjectSnapshotProvider` contract at risk for no gain. The verbs Phase 7 needs (`cat-file`,
  `rev-parse`) are already on the Phase 2 allowlist, so this is a copy of a proven shape, not a
  widening of capability.

### The read-don't-recompute boundary

- **D7-11: Verbatim transcription of the source artifact — not projected, not curated.** The
  envelope's stream payload is the parsed source blob unmodified: CPP3's `accepted_aggregate_result`
  with `persistent_control_results: 0` intact (which is what stops ADAPT-05's implied-persistent-
  evidence failure), RB6G18's `counts` and `negative_invariants` intact. Nothing renamed, reordered,
  or summarized.
  - A **normalized projection** onto shared field names is the identity collapse IDENT-02 forbids,
    and every mapping decision would be an unreviewed judgement about equivalence.
  - A **curated subset** makes an omitted field indistinguishable from an absent one, and deciding
    which fields matter is the layer forming its own view of a certified result.

- **D7-12: Cited-hash verification is reference integrity and it fails closed.** RB6G18 carries
  `published_closure.raw_git_blob_sha256` and a `blob_oid`; CPP3 carries `review_git_blob_oid`.
  Confirming a cited object exists and hashes to what the record says is REF-01's job — it is not
  re-deriving the stream's result. A citation that resolves to *different bytes* is worse than one
  that fails to resolve, so a mismatch sets `read_state: BLOCKED` with its own reason code.

- **D7-13: The layer never adjudicates a stream's own numbers.** CPP3's record states
  `active_controls: 22`, `expected_records: 22`, `observed_records: 22`, `failure_count: 0`,
  `all_pass: true`. The adapter **transcribes and does not check that these agree.** Internal
  consistency of a closed stream's accepted aggregate is that stream's own business; asserting
  `22 == 22` is the layer re-deriving a certified result, which the milestone's hard boundary
  forbids and which would let this layer re-adjudicate a closed stream to `BLOCKED`.

  **The line D7-12 and D7-13 draw together, stated once so it is not re-litigated downstream:**
  confirming that a cited object exists and matches its stated hash is *reference integrity* and is
  in scope. Forming a view about whether a stream's own recorded numbers are coherent is *result
  adjudication* and is out of scope.

- **D7-14: "Transcribed, not derived" is proven by hash identity against the pinned object.** The
  impure provider computes the source blob's `sha256` from the raw bytes it read; the envelope
  carries it; a gate asserts it equals the hash of the object at the pinned commit. Any
  transformation between object and payload changes the hash, so the phase's central claim becomes
  checkable rather than intended. This is CLAUDE.md's standing rule — *prose asserting a control
  reads exactly like a control* — applied to the one claim Phase 7 most needs to be believed on.

  An AST gate asserting the adapters perform no arithmetic on transcribed values was considered and
  **not chosen**: gates asserting an absence are exactly the class CLAUDE.md records as having been
  claimed and never written in Phase 1, and criterion 4 already names two other gates this phase
  must satisfy.

- **D7-15: Cross-stream assertions are carried verbatim *and* flagged in a typed field.** RB6G18's
  `negative_invariants` includes `aa4_state_remains_frozen: true` — a Ruby artifact asserting
  something about AA4. Under D7-11 that claim stays byte-faithful in the Ruby payload; the adapter
  additionally names it in a typed `cross_stream_assertions` field recording the stream that made
  the claim, the stream it is about, and the key. Phase 8's IDENT-03 gate then has a concrete
  surface to fire on, rather than having to re-scan every payload for claims Phase 7 already had in
  hand. A stated consumer rule in prose was rejected: that is prose asserting a control.

### Citation resolution (REF-01)

- **D7-16: The citation set is the layer's direct citations plus one level inside the transcribed
  artifacts.** That is the three pinned stream commits and their artifacts, plus the citations those
  artifacts themselves declare as required evidence — **nine objects**, all measured to resolve on
  2026-09-01:

  | Cited by | Citation | Full name | Type |
  |---|---|---|---|
  | CPP3 | `review_git_blob_oid` | `1dec42d374b48f81c0922cf2eb05290f43fe4291` | blob |
  | CPP3 | `controlled_evaluator_host_certification` | `19bf5b699a2c85ed001672829dfdf56dc02f6c04` | commit |
  | CPP3 | `controlled_evaluator_execution_certification` | `7f857e512df684ac7966c9feab9655e10efa1580` | commit |
  | CPP3 | `demonstration_execution_authorization` | `4de18ccf11bcb04ffdec815cc78f8c8b213c6584` | commit |
  | CPP3 | `demonstration_attestation` | `b26268e7729a0afac5fbe602f58a93d276e0cf62` | commit |
  | CPP3 | `demonstration_certification` | `0a08693442c2891275b1e85d7ba2e134f47780ca` | commit |
  | CPP3 | `demonstration_handoff_acceptance` | `a6e9f0fb2bfc5941697892e7d5407bc34da2e73e` | commit |
  | RB6G18 | `published_closure.commit` | `60904eea4668a03259d6cbf2ce0e745f70bf6be8` | commit |
  | RB6G18 | `published_closure.blob_oid` | `19dea0ade119f5ae04f29240300bd2177493f38b` | blob |

  Direct citations only was rejected as near-vacuous — the three artifacts are pinned by full SHA,
  so asserting they resolve proves almost nothing, while the evidence the records themselves call
  *required* would go unchecked. Full transitive closure was rejected as unbounded across a 68,517-
  commit object store, with no termination guarantee against records this milestone does not
  control.

- **D7-17: Abbreviated OIDs are expanded to full names and the expansion is pinned; ambiguity is its
  own `BLOCKED` reason code.** A prefix matching more than one object blocks with a distinct code —
  which is what makes ADAPT-02's "ambiguous" clause a real path rather than a hypothetical one.
  **Measured 2026-09-01:** all six CPP3 abbreviations currently disambiguate to exactly one object
  (`git rev-parse --disambiguate` returns 1 for each). Refusing abbreviated OIDs outright was
  rejected: it would block the CPP3 stream permanently over a closed stream's record format, which
  is re-adjudicating a certified result on a technicality.

- **D7-18: The `BLOCKED` path is observed red through the real adapter and the real provider.** All
  nine citations resolve today, so the negative control must be synthesized: a fixture stream record
  citing a deliberately non-existent OID, plus an ambiguous-prefix case, driven through the real
  adapter and the real provider against this repository, asserting the **exact** `BLOCKED` reason
  code each time. A monkeypatched provider would prove only the adapter's classification and leave
  the provider's own not-found and ambiguity handling untested — and the subprocess boundary is
  precisely where Phase 2's own gates found their defects.

- **D7-19: A fixed, named three-stream set, asserted by the reader itself.** The reader declares
  exactly three streams by name; a run producing fewer than three envelopes fails in **Phase 7**,
  regardless of cause. An unresolvable stream must appear as a `BLOCKED` envelope, never as an
  absence. Deferring the cardinality check to Phase 9's gate was rejected — a dropped stream would
  travel two phases before anything noticed.

### Claude's Discretion

The user selected the recommended option in all seventeen questions across all four discussed areas;
no decision was left to Claude's judgement. Downstream agents retain normal latitude on
implementation shape — module and schema file names, manifest key structure, envelope field names
beyond the ones named above, test function names, and plan/wave decomposition — subject to the
constraints in `<code_context>`, notably the D5-16 name-marker collision rule, the no-`conftest.py`
convention, and the credential-sweep rule about synthetic controls.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Phase scope and requirements
- `.planning/ROADMAP.md` § Phase 7: Stream Evidence Readers — the goal and the four success criteria
  this phase is verified against
- `.planning/ROADMAP.md` § Standing Scope Constraint — carried into this milestone unchanged
- `.planning/REQUIREMENTS.md:30-42` — ADAPT-01..ADAPT-05 full text; `:56-57` REF-01; traceability
  rows at `:106-114`
- `.planning/REQUIREMENTS.md:84-101` — § Out of Scope, including the two boundaries this phase's
  shape makes newly tempting to cross (re-deriving a stream result; reaching outside this repository)
- `.planning/REQUIREMENTS.md:8-24` — the PORT-01..04 anchors and the decomposition rule: an anchor is
  discharged only when every requirement decomposing from it is verified
- `.planning/PROJECT.md` § Current Milestone — the sequencing decision, why v2.0 is buildable now,
  and the hard boundary carried from v1.0 (a CPP3 or RB-6G18 result is **not** AA4 authority)
- `CLAUDE.md` — **binding**: the mitigation-must-name-its-enforcing-check rule, the human-checkpoint
  rules, the interpreter-binding (T-1-28) and protected-worktree (T-1-11) invariants, and the
  four critical anti-patterns

### Prior-phase decisions this phase inherits
- `.planning/phases/06-d8-gate-closure/06-CONTEXT.md` § D6-01, § D6-02, § D6-03 — the
  record-plus-pinned-artifact shape, derive/pin discipline, and repo-proper location precedent
- `.planning/phases/06-d8-gate-closure/06-CONTEXT.md` § Established Patterns — the D5-16 name-marker
  collision rule and the "copy and scope to the phase, do not widen a prior phase's gate" convention
- `.planning/STATE.md` § Accumulated Context — the 40-plan decision log; § Blockers/Concerns — D4-15
  and D5-13, both re-presented and declined at GATE-02, terminal not pending
- `.planning/milestones/v1.0-MILESTONE-AUDIT.md` — the `tech_debt` close and its remaining items,
  including the `GitObjectSnapshotProvider` dead-export warning this phase is the natural consumer of

### The three stream evidence chains (all measured 2026-09-01)
- `schemas/aa4_d8_closure_record.json` @ `c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b` — AA4's gap
  dispositions, derived authorization fields, and pinned counters
- `schemas/aa4_one_run_authorization.json` @ same — the authorization of record.
  **Byte-unchanged; do not edit.** `granted_to`/`granted_by` are an explicit `null` under D3-07
- `docs/aa4-d8-implementation-review.md` and `docs/aa4-d8-corrected-readiness-declaration.md`
  @ same — the two D8 closure records, both carrying dated `Superseded 2026-09-01` notes on WR-04
  and WR-03's prose half
- `generated/ruby-benchmark/rb6g18/certification/rb6g18_final_closure_certification.json`
  @ `01954bdfa33b9413c1c279dd82eee15bc243d0ef` — `RB6G18-FINAL-RUBY-INTEGRATION-CLOSURE-1.0.0`,
  `status: CERTIFIED`, `result: PASS`, with `counts` and `negative_invariants`
- `generated/cpp-benchmark/cpp3/roadmap-closeout-review/cpp3_roadmap_closeout_review.json`
  @ `b51c050f639b1c8dfe9440296021b928f6f8aec6` — `status: COMPLETE`, `accepted_aggregate_result`
  with 22 active controls, `failure_count: 0`, `persistent_control_results: 0`
- `generated/cpp-benchmark/cpp3/roadmap-closeout-review/CPP3_ROADMAP_CLOSEOUT_REVIEW.md` @ same —
  the human-readable companion

*(The Ruby and C++ paths do **not** exist at `HEAD` and are not on any ref — see D7-02. Read them by
pinned commit name only. `git show <commit>:<path>` resolves; `git show HEAD:<path>` does not.)*

### Existing engine surface this phase builds on
- `src/hayes_verify/aa4_git_object_provider.py` — the D2-07 impure-provider shape D7-10 copies:
  verb allowlist (`cat-file`, `rev-parse`, `status`), `ALLOWED_GIT_ENV_NAMES`,
  `GIT_CONFIG_OVERRIDES`, `repository_root_confirmed`, the 30s subprocess timeout, and the
  no-memoization rule. Read the module docstring in full — it explains why each control exists.
- `tests/test_aa4_git_object_provider.py` — the three gates naming those controls:
  `test_ambient_git_dir_cannot_redirect_the_binding`,
  `test_injected_fsmonitor_config_cannot_execute_a_program`,
  `test_confinement_failure_yields_a_governed_snapshot_never_a_binding`
- `tests/test_aa4_launcher_purity.py` — `ALLOWED_IMPORTS = {"__future__", "typing"}`,
  `import_closure`, `assert_pure`. ROADMAP criterion 4 names these two by name.
- `schemas/aa4_governed_result.schema.json` — the envelope structure D7-06 reuses and the two
  constraints (`module` pattern, `mode` const) that make literal reuse impossible
- `src/hayes_verify/aa4_run_record_sink.py` + `schemas/aa4_sealed_run_record.schema.json` — the
  schema-plus-runtime-validator precedent for a committed governance record
- `tests/aa4_suite_structural_map.py` + `tests/test_aa4_suite_structural_map.py` +
  `tests/fixtures/aa4_suite/aa4_suite_governance_map.json` — the generator / golden-comparison /
  volatility-predicate shape a pinned manifest should follow
- `tests/test_aa4_suite_offline.py` — suite-wide import confinement and the sanctioned
  network-capable-import map (20 entries) any new impure module must be added to
- `tests/test_aa4_suite_credential_sweep.py` — repository-wide over tracked **and** untracked paths,
  exclusion set pinned at 5 entries. Phase 7's fixtures must **describe** any synthetic control,
  never reproduce a credential-shaped one.
- `tests/aa4_suite_coverage_analyser.py` + `tests/test_aa4_suite_coverage.py` — every reason code
  needs a dedicated driving test; a code named only under a negated assert counts as
  `negative_only`, never covered

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets

- **`aa4_git_object_provider.py`'s three capability controls** — copied verbatim into the new
  provider under D7-10, not imported. The verbs Phase 7 needs are already on its allowlist, so this
  is a proven shape reapplied, not a widened capability.
- **`GitObjectSnapshotProvider`** — the milestone audit's dead export, flagged since v1.0 with no
  authorized live composition root to wire it into. Phase 7 is its natural first real consumer, or
  at minimum the direct model for the new provider's zero-argument Protocol contract with everything
  bound at construction time.
- **`schemas/aa4_governed_result.schema.json`'s `allOf`/`if`/`then` state-reason coupling** — the
  mechanism that makes a silent-default record invalid by construction. Reproduce the mechanism in
  the new schema; do not `$ref` across to it.
- **The four-state checkpoint classifier shape** (`tests/test_aa4_suite_checkpoint_record.py`,
  `tests/test_d8_closure_checkpoint_d4_15.py`) — if D7-02's anchor recommendation needs a prepared
  non-binding recommendation, this is the shipped precedent, along with
  `.planning/phases/01-github-app-launcher/01-INSPECTION-RECOMMENDATION.md` for the document form.

### Established Patterns

- **Purity is structural, not intended.** The four v1.0 decision modules have a transitive import
  closure of exactly `{__future__, typing}`. D7-09 holds Phase 7's adapters to the same bar so
  criterion 4 can cite `assert_pure` verbatim rather than a variant.
- **D-05: classify, never raise.** Every provider exception is caught at the consuming seam and
  converted to a governed stop with a named reason code. The one deliberate exception is
  `UnsupportedGitVerbError`, raised at the capability boundary because it is a programming error,
  not a governance condition — and even that surfaces as a governed stop downstream.
- **D5-16 name-marker collision rule** — every new file must be checked against the full 11 name
  markers plus 2 fixture-directory prefixes before being added. A collision breaks a *prior* phase's
  gate and surfaces as "Phase N broke" mid-execution. Re-run the prior surface gates before
  committing any new file. This phase adds several new files and is unusually exposed to it.
- **No `tests/conftest.py`, no `tests/__init__.py`** (D-20) — helpers stay module-local; both are
  currently absent and asserted so.
- **A regression test must be observed failing against the pre-fix defect.** A test never seen to
  fail proves nothing — the same class as a mitigation naming a gate that was never written. D7-18
  is this rule applied to the phase's central negative control.
- **Environment invariants (CLAUDE.md, both measured):** always `./.venv/Scripts/python.exe`, never
  bare `python` (T-1-28) — a sibling worktree shadows `hayes_verify` on the system interpreter.
  Never `git clean` / `reset` / `stash` / `checkout --`; never `ruff check --fix` or repo-wide
  `ruff check src tests` (T-1-11). Lint only the files the task edits.
- **The code-review Tier-3 git-diff fallback returns far more than the phase surface** in this
  repository. Scope explicitly or pass `--files`.

### Integration Points

- **Test baseline is 778 passed** (0 failed, 0 skipped) at `v1.0.1`, identical under
  `-p tests.aa4_suite_netblock`. That is the floor Phase 7 inherits; a regression is never absorbed.
  Re-measure before editing rather than quoting this number.
- **`git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0** — the D-01 pin.
  Phase 7 adds no dependency and must not modify pytest or ruff configuration.
- **The new impure module must be added to `tests/test_aa4_suite_offline.py`'s sanctioned
  network-capable-import map** (currently 20 entries) or the offline gate turns red. That map's
  closure is transitive — adding one edge can pull in files importing the new module for unrelated
  reasons; widen to match the derivation, never narrow it.
- **`pyproject.toml` pins `--basetemp=.pytest-temp`.** Two pytest runs in this tree delete each
  other's live `tmp_path`. If any test builds a throwaway repository, check for a second pytest
  process before blaming the test.
- **The protected worktree baseline is 7 modified tracked / 248 untracked** Wave 2D paths. Stage by
  explicit path; attest the baseline before and after.
- **Ruff 0.16.3**; the AA4 lint surface is a derived file set with a pinned suppression set of
  8 pre-existing + 2 phase-added. Adding files changes that derivation — re-derive, do not assume.

</code_context>

<specifics>
## Specific Ideas

- **"All three evidence chains are in this repository's object store, verified rather than
  assumed."** `PROJECT.md` says this, and it is true. Phase 7's first job is to record what it does
  *not* say: two of the three chains are reachable from no ref at all, and are held alive only by a
  sibling worktree's detached HEAD. This is not a defect to be fixed quietly — it is the single most
  load-bearing fact about v2.0's evidence base, and D7-02 exists to make it visible in every run
  rather than discovered later.

- **Reference integrity is not result adjudication.** The distinction D7-12 and D7-13 draw is the
  one downstream agents are most likely to blur. Verifying that RB6G18's cited blob hashes to the
  sha256 the record states is checking a citation. Checking that CPP3's `expected_records` equals
  its `observed_records` is forming an opinion about a certified result. The first is REF-01's whole
  point; the second is the re-derivation the milestone's hard boundary forbids.

- **A stream's claim about another stream is content, not authority.** RB6G18 asserting
  `aa4_state_remains_frozen: true` is a Ruby record's claim, carried faithfully because it is what
  the record says — and flagged, because a consumer reading it as AA4 authority is exactly the
  substitution IDENT-03 exists to stop. Phase 7 makes it visible; Phase 8 makes it fail.

- **Do not tidy the asymmetry.** AA4 anchors to a tag; Ruby and C++ anchor to a worktree's detached
  HEAD. AA4's records are four files; the other two streams' are one each. AA4's recorded state is
  blocked; the other two are certified closed. Every one of these differences is information the
  portfolio needs, and flattening any of them into a uniform shape is IDENT-02's collapse.

</specifics>

<deferred>
## Deferred Ideas

- **Creating local anchor tags for the Ruby and C++ commits** — would make v2.0's evidence base
  ref-reachable and gc-safe, which is genuinely valuable. Rejected for Phase 7 under D7-02 because
  it is the layer mutating the repository, and would require a write verb the read-only allowlist
  deliberately excludes. Phase 7 surfaces it as a prepared, non-binding recommendation; whether to
  act on it is a human governance decision.
- **Byte-comparing every stream artifact before and after a full layer run** — REF-03, Phase 8.
  Phase 7's hash-identity gate (D7-14) is a prerequisite for it, not a substitute.
- **Detecting merged, averaged, or collapsed stream identities** — IDENT-02, Phase 8. D7-11's
  verbatim-transcription rule is what makes that detectable; the negative control belongs there.
- **Failing a portfolio claim that rests on the wrong stream's authority** — IDENT-03, Phase 8.
  D7-15's `cross_stream_assertions` field is the surface it fires on.
- **The technical coverage matrix and the portfolio certification gate** — CERT-01..03, Phase 9.
  Nothing in Phase 7 may assert a portfolio-level verdict, and no reader output may be shaped to
  imply one.
- **An AST gate asserting the adapters perform no arithmetic on transcribed values** — considered
  under D7-14 and not chosen, because gates asserting an absence are the class CLAUDE.md records as
  claimed-but-never-written. If a later phase wants derivation-proof from both ends, this is the
  second half.
- **Full transitive closure of citations** — rejected under D7-16 as unbounded with no termination
  guarantee. If a future phase needs deeper reach, it needs a bound and a termination proof first.
- **D9-01..03, the one-run request package** — still deferred behind v2.0; all four of its
  prerequisites remain outside this repository's power to change.

</deferred>

---

*Phase: 7-Stream Evidence Readers*
*Context gathered: 2026-09-01*
