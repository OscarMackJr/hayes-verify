# Phase 8: Identity Preservation & Non-Substitution - Context

**Gathered:** 2026-09-01
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 8 delivers **proof, not new reading**. Phase 7 shipped the layer: three pure stream adapters,
one impure read-only Git object provider, one portfolio envelope schema, one pinned manifest, and
the composition root that produces exactly three envelopes. Phase 8 adds the surfaces and gates that
make four claims about that layer executable rather than stated — it satisfies IDENT-01, IDENT-02,
IDENT-03, REF-02 and REF-03.

**What this phase produces:** a per-stream identity map on the envelope (schema extended to
`1.1.0`); an independent-re-read byte comparison for every identity value; a runtime provenance
binding in the reader plus its three negative controls; one new pure module carrying the authority
predicate that makes non-substitution runnable; a before/after mutation proof over every object the
layer reads; and the repair of Phase 7's open CR-01.

**What this phase does not produce:** no coverage matrix and no portfolio certification gate
(Phase 9, CERT-01..03) — nothing in Phase 8 may assert a portfolio-level verdict or be shaped to
imply one; no re-derivation, re-run or re-certification of any stream result; no repair of the
D7-02 anchor fragility, which was presented at 07-10's blocking checkpoint on 2026-09-02 and
**declined terminally** — it is not re-opened here, and per `CLAUDE.md` § Never re-open a
genuinely-performed checkpoint it must not be re-ruled; no live run, no evidence acquisition, no
result persistence, no GitHub App use against the target repository, no workflow dispatch, no push,
no merge, no binding activation.

The standing scope constraint (`.planning/ROADMAP.md` § Standing Scope Constraint) carries into this
phase unchanged: every success criterion must be checkable by fixture test, code inspection, or
written record.

</domain>

<decisions>
## Implementation Decisions

### Phase scope

- **D8-01: Phase 7's CR-01 is repaired inside Phase 8; its three Warnings are not.** CR-01
  (`07-VERIFICATION.md` § Post-Review Corrections) is a gate that *cannot fire*:
  `src/hayes_verify/stream_adapter_cpp3.py:473` builds `declared_fields` as
  `{"review_git_blob_oid"} | {f"required_evidence_commits.{k}" for k in required_evidence_commits}`,
  where the first element is an unconditional literal never checked against the parsed record. A
  record that drops `review_git_blob_oid` entirely produces a byte-identical `declared_fields` set,
  so `PORT_CPP3_CITATION_SET_DIVERGED` cannot fire for that field. Phase 8's identity and citation
  work sits directly on top of that field, so IDENT-01 would inherit a fail-open arm. The repair is
  the one `07-VERIFICATION.md` § Disposition already specifies: add the presence check at
  `stream_adapter_cpp3.py:473`, and extend
  `test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges` to remove
  `review_git_blob_oid` itself — **observed RED before it is believed**.

  The three Warnings (fail-open citation classification shared by the Ruby and CPP3 adapters when
  `resolution_state` is unrecognised or missing; case-sensitive string-equality hash comparison in
  the Ruby adapter; the manifest's per-citation `object_type` cross-checked only by a pytest fixture
  rather than by the running composition root) stay recorded Phase 7 debt and are **not** in this
  phase's scope. They are listed under `<deferred>` so they are not lost.

### Identity enumeration and byte-comparison (IDENT-01)

- **D8-02: A per-stream identity map — the five labels are shared, the vocabulary and values never
  are.** IDENT-01 names five identity kinds (target, authorization, reviewer, evidence,
  certification). Each stream binds those five *labels* to its **own** `(artifact_path, field_path)`
  pairs; nothing else is shared. The pairs are declared as `Final` constants on each adapter — the
  adapters are pure and cannot read the manifest — and cross-checked against a manifest entry by a
  dedicated test. This is the shipped `RECORDED_STATE_SOURCES` shape
  (`src/hayes_verify/stream_adapter_aa4.py:150-162`) reapplied, with the same
  duplicate-then-cross-check discipline `PINNED_COMMIT` / `ARTIFACT_PATHS` already use.

  Note the distinction from what exists: `stream_recorded_state` today carries **recorded state**
  (AA4's five pairs are `status`, `consumed`, `authorization_ledger.pinned_counters.executions`,
  `record_kind`, and a gap disposition). None of those is an *identity*. This is a new surface, not
  a rename of an existing one.

  Whole-artifact hashing alone was rejected: "the artifact is unchanged" is a strictly weaker claim
  than "each identity is carried through unchanged", and it would leave Phase 9 no per-identity
  surface to cite.

- **D8-03: Byte-comparability is proven by an independent re-read, with two legs.** The gate
  re-reads the pinned blob's raw bytes **directly through git — never through the adapter under
  test** — parses them independently, and asserts both:
  1. the envelope's identity value equals the independently-parsed value, and
  2. the blob's `sha256` equals the envelope's recorded `detail.blob_sha256_by_artifact` entry.

  Leg 1 catches a transcription error; leg 2 catches an artifact that changed underneath, and reuses
  the shipped D7-14 mechanism rather than reinventing it. The independence is the load-bearing part:
  a comparison that reads the source back through the same adapter proves only that the adapter
  agrees with itself.

  A per-field raw byte slice carried in the envelope was rejected: JSON parsing discards byte
  offsets, and two of AA4's four artifacts (`docs/aa4-d8-implementation-review.md`,
  `docs/aa4-d8-corrected-readiness-declaration.md`) are Markdown prose with no field path at all, so
  the mechanism does not generalise across a single stream's own artifact set.

- **D8-04: The portfolio envelope gains a required `identity` field; `schema_version` goes
  `1.0.0` → `1.1.0`.** `schemas/stream_portfolio_envelope.schema.json` is `additionalProperties:
  false` at the root with an 11-entry `required` list, so the field must be declared, and all three
  adapters must emit it. **Measured:** no golden fixture pins the envelope — `schema_version:
  "1.0.0"` appears only as inline test fixture data at
  `tests/test_stream_portfolio_envelope_schema.py:41` and `:63`.

  06-CONTEXT's "copy and scope to the phase, do not widen a prior phase's gate" convention was about
  the v1.0 `schemas/aa4_governed_result.schema.json`, whose golden comparison and D-15 claim had to
  survive. This is the same milestone's own schema, and the envelope is the layer's one shape; a
  parallel Phase 8 record would force Phase 9 to join two documents to cite one stream.

- **D8-05: Absence is recorded in three states, never omitted.** Every one of the five kinds always
  appears as an entry:
  - a **declared value** — carried verbatim;
  - **`DECLARED_NULL`** — the stream declares the field and its value is explicitly `null`. AA4's
    `schemas/aa4_one_run_authorization.json` carries `granted_to` / `granted_by` as an explicit
    `null` under D3-07; that is a deliberate governance statement, not an absence;
  - **`NOT_DECLARED`** — the stream never declares that kind at all.

  Two-state recording (null as just a value) was rejected because it conflates D3-07's deliberate
  null with JSON absence — the D-11 conflation class this project has now caught in four locations.
  Routing an undeclared kind to a `BLOCKED` reason code (the shipped
  `PORT_*_RECORDED_STATE_FIELD_ABSENT` shape) was also rejected: a stream legitimately carrying no
  reviewer identity is not a read failure, and it would put Ruby or CPP3 permanently in `BLOCKED`
  over a closed stream's record format — the same objection D7-17 raised against refusing
  abbreviated OIDs.

### The collapse negative control (IDENT-02)

- **D8-06: The gate is a provenance binding on the three envelopes — no portfolio aggregate is
  built.** IDENT-02 forbids collapsing into "a single portfolio identity", but nothing in Phase 8
  produces a combined object: `read_all_streams()` returns a tuple of three, and D7-19 already
  asserts three distinct adapter module names. So the gate binds each value to its own stream:
  - every identity entry's `declared_by` must be in that adapter's own `ARTIFACT_PATHS`;
  - every value must re-read from that stream's own pinned commit (D8-03's mechanism);
  - no envelope may carry a reason code from another stream's D7-07 namespace.

  Building the aggregate here was rejected: it is recognisably CERT-01's technical coverage matrix
  and would pull Phase 9's scope forward. Shipping a detector that "Phase 9 must call" was rejected
  as a consumer rule in prose — the objection D7-15 itself raised.

  **Known limit, stated so it is not discovered later:** provenance binding catches contamination;
  it does not catch a future consumer that fuses three individually-correct envelopes into one. That
  fusion is Phase 9's surface, and CERT-01 is where it must be gated.

- **D8-07: The offender is a deliberately-contaminating adapter variant driven through the real
  provider.** A test-local variant of a real adapter that transcribes another stream's field path or
  emits another stream's namespace prefix, driven through the real `StreamObjectSnapshotProvider`
  against this repository's real object store. This follows D7-18 verbatim — a monkeypatched
  provider would prove only the gate's classification — and reuses the shipped precedent of
  `tests/test_stream_adapter_aa4.py::test_the_recorded_state_being_blocked_does_not_make_the_read_state_blocked`,
  which was observed red against "a deliberately conflating variant of this module".

  In-place mutation of a real adapter (the 07-08 / 07-10 precedent) was rejected here: the
  contaminating-variant route is clean, and it avoids touching a worktree carrying 7 modified / 248
  untracked Wave 2D paths (T-1-11).

- **D8-08: Each of IDENT-02's three verbs gets its own red observation.** The requirement and
  ROADMAP criterion 2 both say *merged, averaged, or collapsed*; verification will read it clause by
  clause.
  - **MERGED** — two streams' values in one envelope. Caught by D8-06's provenance binding.
  - **AVERAGED** — a computed value replacing a transcribed one. Caught by **the AST no-arithmetic
    gate D7-14 deferred**, whose own deferral note names this phase's shape: *"if a later phase
    wants derivation-proof from both ends, this is the second half."* Because it asserts an absence,
    it carries a **mandatory non-vacuity control** — the shape 07-10's anti-fabrication gate already
    uses over its five assembled ruling-marker tokens. Without that control it is exactly the
    claimed-but-never-written class `CLAUDE.md` records from Phase 1.
  - **COLLAPSED** — two streams' vocabularies mapped onto one shared enum. Caught by a
    vocabulary-disjointness assertion over `stream_recorded_state`, which D7-08 exists to protect
    (CPP3 records `status: COMPLETE`; RB6G18 records `status: CERTIFIED` / `result: PASS`; AA4
    records `expired` / `closed` — three vocabularies that must never be made to look like one).

  Collapsing to fewer controls was considered. It is true that D8-03's value-equality leg cannot
  pass on an averaged value, so "averaged" is *incidentally* covered — but incidental coverage
  leaves criterion 2's middle verb with no control named for it.

- **D8-09: The provenance binding is enforced at reader runtime, not only in the gates.**
  `read_all_streams` verifies each envelope's provenance and raises on contamination — a new sibling
  to `PortfolioStreamSetError`. That module's own docstring already justifies the classification:
  such an error is "a structural programming error at a capability boundary, not a governance
  condition". Cross-contamination cannot arise from the data, only from code, so raising is correct
  and a `BLOCKED` reason code would mis-classify a code defect as a governed stop. This is the same
  reasoning D7-19 used to put cardinality in the module rather than in a test.

  An additional adapter-level `PORT_*_IDENTITY_PROVENANCE_VIOLATION` code was rejected on that
  classification ground, and because every new code needs a dedicated driving test under the
  coverage analyser or it counts as `negative_only`.

### Where non-substitution fires (IDENT-03)

- **D8-10: A typed claim record plus a runnable authority predicate.** A *claim* is
  `(assertion, the stream whose authority it rests on, the envelope it was sourced from)`. The
  predicate fails any claim whose authority stream is not the stream that produced the cited
  envelope. This is the direct reading of criterion 3's *"made executable rather than stated"* —
  something runnable takes a claim and returns a verdict — and Phase 9's certification gate consumes
  it rather than reimplementing it.

  An envelope-level mark-and-refuse rule was rejected as shipping nothing a Phase 9 claim can be
  tested against. A pure import/AST confinement gate was rejected as the assert-an-absence class,
  and because it cannot see a substitution that happens in data rather than in imports.

- **D8-11: Authority is both declared and derived, and a divergence fails closed.** The claim
  declares its authority stream explicitly; the predicate **independently derives** one from the
  cited envelope's `stream_id` and the D7-07 namespace of the reason codes it carries; a divergence
  between declared and derived fails. This is D6-02's discipline that D7-01 already applied to
  commit names — *derive what is derivable, pin what can drift, and make a divergence between the
  two fail rather than pass quietly* — and it catches a mislabelled claim and a contaminated
  envelope with one mechanism.

- **D8-12: RB6G18's `aa4_state_remains_frozen: true` stays verbatim and becomes the canonical
  failing input.** The assertion is byte-faithful in the Ruby payload under D7-11 and flagged in
  `cross_stream_assertions` under D7-15 — it is content, and it is what the Ruby record genuinely
  says. IDENT-03's gate is driven **live against the real Ruby envelope**: a claim citing this
  assertion as AA4 authority **fails**, observed red. 07-CONTEXT states the intent in exactly these
  terms — *"Phase 7 makes it visible; Phase 8 makes it fail."*

  Quarantining cross-stream assertions into a separate envelope section was rejected: it edits what
  the Ruby record says on its way through the layer, which is D7-11's violation, and makes an
  omitted field indistinguishable from an absent one.

- **D8-13: The predicate ships as a new pure module.** A sibling to the three adapters, transitive
  import closure exactly `{__future__, typing}`, held by `assert_pure` **imported verbatim** from
  `tests/test_aa4_launcher_purity.py` — the same function ROADMAP criterion 4 names and that
  `tests/test_stream_adapters_purity.py` already applies to all three adapters. Phase 9 then
  consumes a pure predicate rather than inheriting the composition root's impurity, and the
  predicate is testable without git, a provider, or the object store. This is D7-09's shape
  unchanged: pure decision modules, one impure provider.

### Mutation proof (REF-02, REF-03)

- **D8-14: Two comparison legs — object hashes and a repository attestation.** Around a full
  `read_all_streams()` run:
  1. recompute the `sha256` of every object the layer reads, before and after;
  2. attest the repository surface — ref count, `git status --porcelain` line counts against the
     7-modified / 248-untracked Wave 2D baseline, and `git diff --quiet` on tracked paths.

  The two fail differently, and that is the point: hashing catches a *mutated* artifact, attestation
  catches a *created* one. Hashing alone cannot see a new ref, branch or loose object — and creating
  a ref is precisely the mutation D7-02's declined recommendation would have made, so it is the one
  this layer is most at risk of. Attestation alone says nothing specific about the Ruby and C++
  artifacts, which exist only as unreachable git objects and appear nowhere in the working tree.

  **Baseline discipline:** the 7 / 248 / refs-77 / suite-946 figures are quoted from Phase 7.
  Re-measure them before editing rather than quoting them (07-CONTEXT § Integration Points).

- **D8-15: "Every stream artifact" is all 18 objects the layer reads.** Three pinned stream commits
  + six artifact blobs (four AA4, one Ruby, one CPP3) + nine cited objects (two Ruby, seven CPP3;
  AA4 declares none) = **18**. This is deliberately the same enumeration REF-01's resolution gate
  already walks, so REF-01 and REF-03 share one list rather than drifting apart.

  **Count correction, recorded so a downstream agent builds the right set:** `07-VERIFICATION.md`
  says "all 12 objects resolve to their declared types". That 12 counts the three pinned commits
  plus the nine citations and **excludes the six artifact blobs**. Phase 7's figure is correct for
  what it measured; Phase 8's set is 18.

- **D8-16: REF-02 is proven twice — the layer *cannot* write, and *did not*.**
  - **Capability leg:** `ALLOWED_GIT_VERBS` is a whitelist admitting only `cat-file`, `rev-parse`
    and `status`, and the pure modules' import closure is `{__future__, typing}` — proven by the
    shipped gates, not by inspection.
  - **Observation leg:** D8-14's before/after comparison shows no write occurred on a real run.

  They fail differently: the capability leg catches a widened allowlist at review time; the
  observation leg catches a write through a path nobody thought to allowlist. Capability alone
  proves the git seam is closed but not the filesystem — `stream_portfolio_reader.py` already reads
  `schemas/stream_manifest.json` from disk. Observation alone is evidence about one run, which is
  the durability distinction CR-01 was written about.

- **D8-17: The REF-03 comparator is observed red against a real throwaway git repository under
  `tmp_path`.** `git init` a scratch repository, commit fixture artifacts into it, run the
  comparator, mutate, observe red. Confinement holds because it **is** a git repository — which is
  exactly what 07-08's *non-git* `tmp_path` failed, so the objection that forced in-place mutation
  there does not apply here. The protected worktree is never touched, consistent with D8-07.

  **Caveat the plan must carry:** `pyproject.toml` pins `--basetemp=.pytest-temp`, a fixed path. Two
  pytest runs in this tree delete each other's live `tmp_path`. If the scratch repository vanishes
  mid-test, check for a second pytest process before blaming the test.

  A fabricated "after" snapshot fed to the comparator was rejected: it proves the comparator's
  arithmetic, not that a real mutation to a real object would be caught — the classification-only
  weakness D7-18 rejected, and the shape CR-01 turned out to be.

### Claude's Discretion

The user selected the recommended option in all seventeen questions across the scope ruling and all
four discussed areas; no decision was left to Claude's judgement. Downstream agents retain normal
latitude on implementation shape — module and file names, the identity map's key structure, the
claim record's field names, test function names, and plan/wave decomposition — subject to the
constraints in `<code_context>`, notably the D5-16 name-marker collision rule, the no-`conftest.py`
convention, the credential-sweep rule about synthetic controls, and the reason-code coverage
requirement that every new `PORT_*` code have a dedicated driving test.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Phase scope and requirements
- `.planning/ROADMAP.md` § Phase 8: Identity Preservation & Non-Substitution — the goal and the four
  success criteria this phase is verified against
- `.planning/ROADMAP.md` § Standing Scope Constraint — carried into this phase unchanged
- `.planning/REQUIREMENTS.md:47-55` — IDENT-01, IDENT-02, IDENT-03 full text; `:60-64` REF-02,
  REF-03; traceability rows at `:114-119`
- `.planning/REQUIREMENTS.md:87-103` — § Out of Scope, including the two boundaries this phase's
  shape makes newly tempting to cross: re-deriving a stream result, and substituting one stream's
  authority for another's ("IDENT-03 is what enforces it")
- `.planning/REQUIREMENTS.md:8-24` — the PORT-01..04 anchors and the decomposition rule. Phase 8
  discharges **PORT-02 in full** (IDENT-01..03) and **completes PORT-03** (REF-02..03; REF-01 landed
  in Phase 7)
- `.planning/PROJECT.md` § Current Milestone — the hard boundary carried from v1.0: *a CPP3 or
  RB-6G18 result is **not** AA4 authority*. Criterion 3 is that sentence made executable
- `CLAUDE.md` — **binding**: the mitigation-must-name-its-enforcing-check rule, the human-checkpoint
  rules, the interpreter-binding (T-1-28) and protected-worktree (T-1-11) invariants, and the four
  critical anti-patterns — including § Never re-open a genuinely-performed checkpoint, which governs
  the D7-02 anchor question this phase must leave closed

### Phase 7 — what this phase builds directly on
- `.planning/phases/07-stream-evidence-readers/07-CONTEXT.md` — the full D7-01..D7-19 decision set.
  Load-bearing for Phase 8: **D7-07** (per-stream reason namespaces, laid a phase early for exactly
  this), **D7-08** (two typed state fields, never one), **D7-11** (verbatim transcription),
  **D7-14** (hash identity against the pinned object), **D7-15** (`cross_stream_assertions`, the
  surface IDENT-03 fires on), **D7-16** (the nine-citation bound), **D7-19** (fixed three-stream
  cardinality as a property of the module)
- `.planning/phases/07-stream-evidence-readers/07-CONTEXT.md` § Deferred Ideas — three of its
  entries are now Phase 8 scope: REF-03 byte comparison, IDENT-02's collapse control, IDENT-03's
  wrong-authority failure. A fourth, the AST no-arithmetic gate, is folded in by D8-08
- `.planning/phases/07-stream-evidence-readers/07-VERIFICATION.md:134-176` § Post-Review
  Corrections — **CR-01's full text and its stated disposition**, which D8-01 adopts verbatim as the
  repair, plus the three Warnings D8-01 leaves as debt
- `.planning/phases/07-stream-evidence-readers/07-REVIEW.md` — the review that found CR-01
- `.planning/STATE.md` § Accumulated Context — the per-plan decision log including Phase 7's
  entries at `:255-269`; § Blockers/Concerns `:277-287` — the D7-02 live operational exposure,
  presented and declined 2026-09-02, terminal not pending

### The three stream evidence chains (all measured 2026-09-01, unchanged)
- `schemas/stream_manifest.json` — the pinned commits, artifact paths, anchor pins and the nine
  citations. The single place Phase 8's identity map is cross-checked against
- `schemas/aa4_one_run_authorization.json` @ `c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b` — the
  authorization of record. **Byte-unchanged; do not edit.** `granted_to` / `granted_by` are an
  explicit `null` under D3-07 — the case D8-05's `DECLARED_NULL` state exists for
- `schemas/aa4_d8_closure_record.json` @ same — gap dispositions, derived authorization fields,
  pinned counters
- `docs/aa4-d8-implementation-review.md`, `docs/aa4-d8-corrected-readiness-declaration.md` @ same —
  the two D8 closure records. **Markdown prose, no field paths** — the reason D8-03 rejected
  per-field byte slices
- `generated/ruby-benchmark/rb6g18/certification/rb6g18_final_closure_certification.json`
  @ `01954bdfa33b9413c1c279dd82eee15bc243d0ef` — carries `negative_invariants.aa4_state_remains_frozen`,
  D8-12's canonical failing input
- `generated/cpp-benchmark/cpp3/roadmap-closeout-review/cpp3_roadmap_closeout_review.json`
  @ `b51c050f639b1c8dfe9440296021b928f6f8aec6` — `review_git_blob_oid` is the field CR-01's gate
  cannot fire for

*(The Ruby and C++ paths do **not** exist at `HEAD` and are on no ref — D7-02. Read them by pinned
commit name only. `git show <commit>:<path>` resolves; `git show HEAD:<path>` does not.)*

### The Phase 7 surface Phase 8 extends
- `schemas/stream_portfolio_envelope.schema.json` — 11 required properties, `additionalProperties:
  false`, six `$defs` (`recorded_state_entry`, `anchor_status`, `citation`,
  `cross_stream_assertion`, `reason`, `detail`). D8-04 adds `identity` and bumps to `1.1.0`
- `src/hayes_verify/stream_adapter_aa4.py` — `RECORDED_STATE_SOURCES` at `:150-162` is the shape
  D8-02 copies; `_walk_dotted_field` at `:165` is the traversal it reuses
- `src/hayes_verify/stream_adapter_ruby.py` — carries `PORT_RB_CITED_HASH_MISMATCH`, the only
  hash-comparison arm in the layer
- `src/hayes_verify/stream_adapter_cpp3.py:473` — **CR-01's defect site**, repaired by D8-01
- `src/hayes_verify/stream_portfolio_reader.py` — `STREAM_IDS`, `_ADAPTERS`,
  `PortfolioStreamSetError`, `read_stream`, `read_all_streams`. D8-09 adds the runtime provenance
  check here; read the module docstring in full — it states the raise-vs-classify rule D8-09 relies on
- `src/hayes_verify/stream_git_object_provider.py` — `ALLOWED_GIT_VERBS` (`cat-file`, `rev-parse`,
  `status`), `ALLOWED_GIT_ENV_NAMES`, `GIT_CONFIG_OVERRIDES`, `repository_root_confirmed`.
  D8-16's capability leg cites this
- `tests/test_stream_adapters_purity.py` — applies `assert_pure` to the three adapters and asserts
  it **raises** for the reader. D8-13's new pure module joins the former set
- `tests/test_aa4_launcher_purity.py` — `ALLOWED_IMPORTS = {"__future__", "typing"}`,
  `import_closure`, `assert_pure`. Import verbatim, never copy
- `tests/test_stream_portfolio_envelope_schema.py:41,:63` — the only two places `schema_version:
  "1.0.0"` is pinned; both are inline fixture data, not a golden
- `tests/test_stream_adapter_aa4.py::test_the_recorded_state_being_blocked_does_not_make_the_read_state_blocked`
  — the conflating-variant precedent D8-07 reuses
- `tests/test_stream_phase_governance.py` — Phase 7's governance gates, including the
  interpreter-binding gate and the anti-fabrication gate whose non-vacuity-control shape D8-08 copies

### Suite-wide gates any new file must clear
- `tests/test_aa4_suite_offline.py` — suite-wide import confinement and the sanctioned
  network-capable-import map. Phase 8's new module is pure, so it must **not** be added
- `tests/test_aa4_suite_credential_sweep.py` — repository-wide over tracked **and** untracked paths.
  Phase 8's fixtures must *describe* any synthetic control, never reproduce a credential-shaped one
- `tests/aa4_suite_coverage_analyser.py` + `tests/test_aa4_suite_coverage.py` — every reason code
  needs a dedicated driving test; a code named only under a negated assert counts as
  `negative_only`, never covered
- `tests/aa4_suite_structural_map.py` + `tests/test_aa4_suite_structural_map.py` — the D5-16
  name-marker surface every new file is checked against

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets

- **`RECORDED_STATE_SOURCES` + `_walk_dotted_field`** (`stream_adapter_aa4.py:150-162`, `:165`) —
  the exact shape D8-02's identity map takes: a frozen tuple of `(artifact_path, field_path)` pairs
  declared as adapter constants, walked with a `(value, present)` return. `present` is already the
  two-state distinction D8-05 extends to three.
- **`detail.blob_sha256_by_artifact`** — D7-14's shipped hash-identity mechanism. D8-03's second leg
  and D8-14's first leg both consume it rather than recomputing a parallel one.
- **`cross_stream_assertions`** (`$defs.cross_stream_assertion`: `asserted_by_stream`,
  `about_stream`, `key`, `value`) — built by D7-15 explicitly so Phase 8 "has a concrete surface to
  fire on, rather than having to re-scan every payload". D8-12 is that firing.
- **`PortfolioStreamSetError`** and its docstring — the precedent and the written justification for
  D8-09's raise-rather-than-classify decision. Do not restate the reasoning; cite it.
- **`assert_pure` / `import_closure`** — imported verbatim by `test_stream_adapters_purity.py`.
  D8-13's module joins that gate's subject list; ROADMAP criterion 4 names both functions.
- **07-10's anti-fabrication gate's non-vacuity control** — five assembled marker tokens, asserted
  to fire. D8-08's AST no-arithmetic gate needs the same shape, and this is the shipped model.

### Established Patterns

- **Purity is structural, not intended.** The three adapters' transitive import closure is exactly
  `{__future__, typing}`. D8-13 holds the new predicate module to the same bar.
- **D-05: classify, never raise** — every provider exception is caught at the consuming seam and
  converted to a governed stop with a named reason code. The deliberate exceptions are
  `UnsupportedGitVerbError` and `PortfolioStreamSetError`, both structural programming errors at a
  capability boundary. D8-09 adds a third under the same rule.
- **A regression test must be observed failing against the pre-fix defect.** Applies to five
  controls in this phase: CR-01's extended divergence test (D8-01), the three IDENT-02 offenders
  (D8-08), and the REF-03 comparator (D8-17). None may be believed unobserved.
- **Derive what is derivable, pin what can drift, make the divergence fail** (D6-02 → D7-01 →
  D8-11). Applied here to authority binding, not to commit names.
- **D5-16 name-marker collision rule** — every new file is checked against 11 name markers plus 2
  fixture-directory prefixes before being added. A collision breaks a *prior* phase's gate and
  surfaces as "Phase N broke" mid-execution. This phase adds several new files.
- **No `tests/conftest.py`, no `tests/__init__.py`** (D-20) — helpers stay module-local; both are
  currently absent and asserted so.
- **Environment invariants (`CLAUDE.md`, both measured):** always `./.venv/Scripts/python.exe`,
  never bare `python` (T-1-28) — a sibling worktree at
  `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on the system
  interpreter. Never `git clean` / `reset` / `stash` / `checkout --`; never `ruff check --fix` or
  repo-wide `ruff check src tests` (T-1-11). Lint only the files the task edits.
- **The code-review Tier-3 git-diff fallback returns far more than the phase surface** in this
  repository. Scope explicitly or pass `--files`.

### Integration Points

- **`schemas/stream_portfolio_envelope.schema.json` is edited by this phase** (D8-04) — the first
  time a Phase 7 artifact is modified rather than extended around. All three adapters must emit
  `identity` in the same plan that adds the required field, or the schema gate turns red between
  plans. Wave ordering must account for that.
- **Test baseline is 946 passed** (0 failed) at Phase 7 close. Re-measure before editing rather than
  quoting it; a regression is never absorbed.
- **`git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0** — the D-01 pin.
  Phase 8 adds no dependency and must not modify pytest or ruff configuration.
- **`pyproject.toml` pins `--basetemp=.pytest-temp`.** D8-17 builds a scratch git repository under
  it. Two pytest runs in this tree delete each other's live `tmp_path` — check for a second pytest
  process before blaming the test.
- **The protected worktree baseline is 7 modified tracked / 248 untracked** Wave 2D paths, refs 77.
  D8-14's attestation leg measures exactly this surface. Stage by explicit path; attest before and
  after.
- **Ruff 0.16.3**; the AA4 lint surface is a derived file set with a pinned suppression set. Adding
  files changes that derivation — re-derive, do not assume.
- **Waves are strictly sequential in this repository.** Two plans running pytest concurrently
  collide on the fixed `--basetemp`, so no two plans may share a wave — the Phase 7 constraint
  carries forward unchanged.

</code_context>

<specifics>
## Specific Ideas

- **"Phase 7 makes it visible; Phase 8 makes it fail."** 07-CONTEXT wrote that about RB6G18's
  `aa4_state_remains_frozen: true`. It is the single sentence that most compactly states what this
  phase is for, and D8-12 is its discharge. A Ruby record's claim about AA4 is *content*, carried
  faithfully because it is what the record says — and a claim resting on it as AA4 authority must
  fail, live, observed red, against the real envelope.

- **Do not tidy the asymmetry.** Carried forward from 07-CONTEXT and now load-bearing: AA4 anchors
  to a tag, Ruby and C++ to a sibling worktree's detached HEAD; AA4's records are four files, the
  other two streams' are one each; AA4's recorded state is blocked, the other two are certified
  closed. Phase 8 adds a fifth asymmetry — AA4 declares no citations, Ruby two, CPP3 seven — and a
  sixth, since the five identity kinds will not be declared uniformly across the three streams.
  Every one of these is information the portfolio needs, and flattening any of them into a uniform
  shape **is** the collapse IDENT-02 exists to catch. D8-05's three-state recording is what lets the
  asymmetry be recorded rather than smoothed.

- **Reference integrity is not result adjudication** (D7-12 / D7-13, restated because Phase 8's
  identity work sits right on the line). Confirming that an identity value in an envelope equals the
  bytes of the object it was transcribed from is *reference integrity*. Forming a view about whether
  a stream's identity is *correct*, *complete*, or *consistent with its own numbers* is result
  adjudication, and the milestone's hard boundary forbids it. A stream declaring `NOT_DECLARED` for
  reviewer identity is recorded, never judged.

- **Open concern, raised and not selected for discussion — flagged for the researcher and
  planner.** CPP3's record declares **no cross-stream assertion**, and AA4 declares none either. So
  IDENT-03's only *live* failing input is RB6G18's single assertion; the CPP3 and AA4 arms of the
  authority predicate would be exercised by fixture only. That is structurally the same shape CR-01
  turned out to be — an arm that cannot fire on real data, passing because nothing drives it. The
  planner should decide explicitly whether a fixture-only arm is acceptable here, and if it is, say
  so in the plan rather than leaving it implicit. It is not a reason to fabricate a cross-stream
  assertion into any stream's record.

- **Two other open questions I would have raised, recorded so they are not lost:** whether the
  `schema_version` bump to `1.1.0` needs a written compatibility statement for Phase 9 to rely on;
  and whether D8-08's AST no-arithmetic gate covers all three adapters in full or only their
  transcription paths. Both are planner-level calls, neither changes a decision above.

</specifics>

<deferred>
## Deferred Ideas

- **Phase 7's three post-review Warnings** — deliberately left as recorded Phase 7 debt by D8-01,
  not folded into this phase:
  1. fail-open citation classification shared by the Ruby and CPP3 adapters — an unrecognised or
     missing `resolution_state` produces no `BLOCKED` code;
  2. case-sensitive string-equality hash comparison in the Ruby adapter;
  3. the manifest's per-citation `object_type` cross-checked only by a pytest fixture rather than by
     the running composition root.

  All three are `07-VERIFICATION.md:160-164`. They belong to Phase 7's own requirements
  (ADAPT-04 / ADAPT-05) and route to a quick task or a lane, not to Phase 8.

- **Gating the fusion of three individually-correct envelopes into one** — D8-06's stated limit.
  Provenance binding catches contamination, not fusion. Fusion can only happen where an aggregate
  exists, which is Phase 9's coverage matrix; CERT-01 is where it must be gated.

- **The technical coverage matrix and the portfolio certification gate** — CERT-01..03, Phase 9.
  Nothing in Phase 8 may assert a portfolio-level verdict, and no output may be shaped to imply one.

- **Creating local anchor tags for the Ruby and C++ commits** — D7-02's prepared recommendation.
  **Presented at 07-10's blocking checkpoint on 2026-09-02 and declined ("Decline to rule now").**
  Terminal under D3-29/D4-15 completion semantics, not pending. Phase 8 does **not** re-present,
  re-rule, or re-open it; the exposure stands reported and unguarded, and the sibling worktree
  `C:/temp/hayes-rb0-benchmark` remains load-bearing for two of three streams.

- **Full transitive closure of citations** — rejected under D7-16 as unbounded with no termination
  guarantee across a 68,517-commit object store. D8-15 stays at the nine-citation bound.

- **D9-01..03, the one-run request package** — still deferred behind v2.0; all four of its
  prerequisites remain outside this repository's power to change.

</deferred>

---

*Phase: 8-Identity Preservation & Non-Substitution*
*Context gathered: 2026-09-01*
