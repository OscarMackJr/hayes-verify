# Phase 8: Identity Preservation & Non-Substitution - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-01
**Phase:** 8-Identity Preservation & Non-Substitution
**Areas discussed:** Phase scope (Phase 7 debt), Identity enumeration & byte-comparison, The
collapse negative control, Where non-substitution fires, Mutation proof (REF-02/REF-03)

**Areas offered and all selected:** Identity enumeration & byte-comparison; The collapse negative
control; Where non-substitution fires; Mutation proof (REF-02/REF-03).

---

## Phase scope — Phase 7's open debt

Asked because `07-VERIFICATION.md` closed with CR-01 open (the CPP3 citation-set divergence gate
cannot fire for `review_git_blob_oid`) plus three undriven warnings, and Phase 8's identity gates sit
directly on that surface.

| Option | Description | Selected |
|--------|-------------|----------|
| Fold CR-01 in, leave the warnings | CR-01 is a gate that cannot fire on the exact field Phase 8's citation-identity work depends on; the three warnings stay recorded Phase 7 debt | ✓ |
| Fold in CR-01 and all three warnings | Close the whole post-review set inside Phase 8; wider phase, no fail-open path underneath the identity gates | |
| Keep Phase 8 clean, handle the debt separately | Route CR-01 and the warnings to a quick task or lane against ADAPT-05, preserving the phase boundary | |

**User's choice:** Fold CR-01 in, leave the warnings.
**Notes:** Became D8-01. The repair is the one `07-VERIFICATION.md` § Disposition already specifies —
presence check at `stream_adapter_cpp3.py:473`, negative control extended to remove
`review_git_blob_oid` itself, observed RED before it is believed.

---

## Identity enumeration & byte-comparison (IDENT-01)

### Q1 — What is the identity surface IDENT-01 compares?

| Option | Description | Selected |
|--------|-------------|----------|
| Per-stream identity map, labels shared but never values | Five kinds as labels only, each bound to that stream's own `(artifact_path, field_path)`; adapter constants cross-checked against the manifest | ✓ |
| Whole-artifact byte identity only | Discharged by the source blob's sha256 matching the pinned object — the shipped D7-14 mechanism, no field-level enumeration | |
| Both — field map plus whole-artifact hash backstop | Strictly more proof; two mechanisms that could disagree, needing a defined precedence | |

**User's choice:** Per-stream identity map.
**Notes:** Became D8-02. Rejection reason recorded: "the artifact is unchanged" is strictly weaker
than "each identity is carried through unchanged", and whole-artifact-only leaves Phase 9 no
per-identity surface to cite.

### Q2 — How is each identity value proven byte-comparable to its source artifact?

| Option | Description | Selected |
|--------|-------------|----------|
| Independent re-read: value equality + containing-artifact hash | Gate re-reads the pinned blob's raw bytes directly through git, not through the adapter under test; asserts value equality AND blob sha256 against `detail.blob_sha256_by_artifact` | ✓ |
| Per-field raw byte slice carried in the envelope | Closest to IDENT-01's literal wording; needs a byte-level locator, and two AA4 artifacts are Markdown prose with no field path | |
| Value equality against an independent parse, no hash leg | Simpler; proves transcription is faithful but not that the artifact is the pinned one | |

**User's choice:** Independent re-read, two legs.
**Notes:** Became D8-03. The non-circularity was the framing point — a comparison that reads the
source back through the same adapter proves only that the adapter agrees with itself.

### Q3 — Where does the per-stream identity map live?

| Option | Description | Selected |
|--------|-------------|----------|
| Extend the portfolio envelope with a required `identity` field | Bump `schema_version` 1.0.0 → 1.1.0; all three adapters emit it. Measured: no golden fixture pins the envelope | ✓ |
| A separate Phase 8 identity record with its own `$id` | Follows the copy-and-scope convention literally; two records per stream for Phase 9 to correlate | |
| Gate-only — no new field anywhere | Smallest surface; IDENT-01 becomes a property of the test suite rather than of the layer's output | |

**User's choice:** Extend the envelope.
**Notes:** Became D8-04. Verified before asking that `schema_version: "1.0.0"` appears only as inline
fixture data at `tests/test_stream_portfolio_envelope_schema.py:41` and `:63` — no golden to break.
06-CONTEXT's "do not widen a prior phase's gate" convention was distinguished as applying to the v1.0
`aa4_governed_result` schema, not to this milestone's own.

### Q4 — How does the identity map record a kind a stream does not declare?

| Option | Description | Selected |
|--------|-------------|----------|
| Three states: value / `DECLARED_NULL` / `NOT_DECLARED` | Refuses the D-11 conflation of "deliberately null" with "not there"; AA4's D3-07 `granted_to`/`granted_by` is the driving case | ✓ |
| Two states: value (null is just a value) / `NOT_DECLARED` | Faithful to D7-11 since null is what the record says; a consumer cannot tell AA4's deliberate null from JSON null | |
| Absent kinds raise the existing reason-code path | Reuses the shipped `PORT_*_RECORDED_STATE_FIELD_ABSENT` shape; would put Ruby or CPP3 permanently in BLOCKED over a record format | |

**User's choice:** Three states.
**Notes:** Became D8-05. The third option's rejection reuses D7-17's own objection to refusing
abbreviated OIDs — re-adjudicating a certified result on a technicality.

**Continue check:** offered more questions (which field paths each stream's five kinds bind to;
manifest cross-check vs adapter-only; whether the identity gate needs its own control separate from
IDENT-02's). User chose **Next area**.

---

## The collapse negative control (IDENT-02)

Framed by a structural finding surfaced before the first question: IDENT-02 forbids collapsing into
"a single portfolio identity", but nothing in Phase 8 produces a combined object — `read_all_streams()`
returns a tuple of three, and D7-19 already asserts three distinct module names.

### Q1 — Where does the collapse gate fire?

| Option | Description | Selected |
|--------|-------------|----------|
| Provenance binding on the three envelopes | `declared_by` in the adapter's own `ARTIFACT_PATHS`; values re-read from that stream's pinned commit; no foreign D7-07 namespace prefix. Fires on shipped code, no new aggregate | ✓ |
| Build the portfolio aggregate in Phase 8 so there is something to collapse | Fires on the real thing; the aggregate is recognizably CERT-01 and pulls Phase 9 scope forward | |
| Ship a reusable collapse-detector Phase 9 must call, proven on a fixture aggregate | Mirrors D7-15's build-the-surface-a-phase-early move; "Phase 9 must call it" is a consumer rule in prose | |

**User's choice:** Provenance binding.
**Notes:** Became D8-06. Its stated limit — provenance binding cannot catch a consumer that fuses
three individually-correct envelopes — is recorded in CONTEXT.md and deferred to CERT-01.

### Q2 — What synthetic offender is the gate observed RED against?

| Option | Description | Selected |
|--------|-------------|----------|
| A deliberately-contaminating adapter variant, driven through the real provider | D7-18's rule verbatim; reuses the shipped conflating-variant precedent from `test_stream_adapter_aa4.py` | ✓ |
| A hand-built contaminated envelope dict fed to the gate as data | Fastest; proves the predicate but not that any real adapter path could be caught — the classification-only weakness D7-18 rejected | |
| Mutate a real adapter in place, observe red, restore byte-identical | The 07-08 / 07-10 precedent; in-place mutation of tracked files in a worktree carrying 7 modified / 248 untracked paths (T-1-11) | |

**User's choice:** Contaminating adapter variant.
**Notes:** Became D8-07. This choice was later cited back when picking the REF-03 offender, for
consistency.

### Q3 — Does each of IDENT-02's three verbs get its own red observation?

| Option | Description | Selected |
|--------|-------------|----------|
| Three offenders, one per verb | MERGED via provenance binding; AVERAGED via the AST no-arithmetic gate D7-14 deferred, with a mandatory non-vacuity control; COLLAPSED via vocabulary-disjointness over `stream_recorded_state` | ✓ |
| Two offenders — contamination and normalization | "Averaged" is incidentally covered because D8-03's value-equality leg cannot pass on a computed value; coverage would be unnamed | |
| One offender — the three verbs describe one failure | Smallest surface; rests on an interpretation of the requirement's wording rather than its literal terms | |

**User's choice:** Three offenders.
**Notes:** Became D8-08. Surfaced during the question that 07-CONTEXT's deferred AST no-arithmetic
gate names this phase's shape directly — "if a later phase wants derivation-proof from both ends,
this is the second half."

### Q4 — Runtime in the reader, or gate-only?

| Option | Description | Selected |
|--------|-------------|----------|
| Runtime in the reader, plus the gates | New sibling to `PortfolioStreamSetError`; cross-contamination cannot arise from data, only from code, so raising is the correct classification | ✓ |
| Gate-only — the envelopes are data | Reader stays a thin composition root; the property holds only while the gates are run, the weakness D7-19 rejected for cardinality | |
| Adapter-level BLOCKED code as well | Most defence in depth; classifies a code defect as a governance stop, and each new code needs a dedicated driving test | |

**User's choice:** Runtime in the reader, plus the gates.
**Notes:** Became D8-09. The reader's own docstring already carries the raise-vs-classify
justification, so the decision cites it rather than restating it.

**Continue check:** offered more questions (what vocabulary-disjointness compares; whether the AST
gate covers all three adapters or only transcription paths; subclass vs sibling for the new error).
User chose **Next area**.

---

## Where non-substitution fires (IDENT-03)

### Q1 — What is a "portfolio claim", and what does the gate reject?

| Option | Description | Selected |
|--------|-------------|----------|
| A typed claim record with a runnable authority predicate | Claim = (assertion, authority stream, sourced envelope); predicate fails any claim whose authority stream is not the stream that produced the cited envelope | ✓ |
| Envelope-level rule only — mark and refuse | Non-authoritative marker plus a no-derivation gate; ships nothing a Phase 9 claim can be tested against | |
| Confinement gate — prove no consumer reads another stream's envelope | AST/import gate with a non-vacuity control; the assert-an-absence class, and blind to substitution in data | |

**User's choice:** Typed claim record with a runnable predicate.
**Notes:** Became D8-10. Chosen as the direct reading of criterion 3's "made executable rather than
stated" — something runnable takes a claim and returns a verdict.

### Q2 — How does a claim's authority stream get established?

| Option | Description | Selected |
|--------|-------------|----------|
| Declared and derived, with divergence failing | Claim declares it; predicate independently derives it from `stream_id` + D7-07 namespace; divergence fails closed. D6-02/D7-01's derive-and-pin discipline | ✓ |
| Derived only, from `stream_id` and reason-code namespace | Nothing to mislabel; a claim cannot express the authority it intended, so citing the wrong envelope stays internally consistent | |
| Declared only, checked against the cited envelope's `stream_id` | Simple and sufficient literally; blind to an envelope whose `stream_id` is right but whose contents came from elsewhere | |

**User's choice:** Declared and derived.
**Notes:** Became D8-11. Catches a mislabelled claim and a contaminated envelope with one mechanism.

### Q3 — What does IDENT-03 do with RB6G18's `aa4_state_remains_frozen: true`?

| Option | Description | Selected |
|--------|-------------|----------|
| Leave it verbatim; make it the canonical failing input | Stays byte-faithful under D7-11, flagged under D7-15; a claim citing it as AA4 authority FAILS, driven live against the real Ruby envelope | ✓ |
| Also mark it non-authoritative with a typed field | More self-describing; a marker a consumer can ignore is prose in a typed costume unless something checks consumers honour it | |
| Quarantine cross-stream assertions into a separate envelope section | Strongest separation; edits what the Ruby record says on its way through the layer, violating D7-11 | |

**User's choice:** Leave it verbatim, make it the canonical failing input.
**Notes:** Became D8-12. 07-CONTEXT's own phrasing was quoted in the framing — "Phase 7 makes it
visible; Phase 8 makes it fail."

### Q4 — Where does the authority predicate live, and is it pure?

| Option | Description | Selected |
|--------|-------------|----------|
| A new pure module, import closure `{__future__, typing}` | Held by `assert_pure` imported verbatim; Phase 9 consumes a pure predicate; testable without git or the object store. D7-09's shape unchanged | ✓ |
| A function on the reader composition root | No new module or purity gate; drags the impure import into any Phase 9 consumer, and cannot be tested in isolation | |
| A test-local helper | Smallest surface; nothing ships, and IDENT-03 becomes a property of the suite | |

**User's choice:** A new pure module.
**Notes:** Became D8-13.

**Continue check:** offered more questions (claim schema vs in-memory type; whether IDENT-03 needs a
second failing input given CPP3 declares none, making its arm fixture-only — the same partly-vacuous
shape CR-01 landed on; predicate behaviour on a claim citing a BLOCKED envelope). User chose **Next
area**. The CPP3 fixture-only concern was carried into CONTEXT.md `<specifics>` as an open concern
flagged for the researcher and planner rather than dropped.

---

## Mutation proof (REF-02 / REF-03)

Framed by two facts surfaced first: for Ruby and C++ the artifacts do not exist at `HEAD`, so
"byte-identical" means the git object, not a working-tree file; and artifact hashing cannot see the
layer *creating* something, which is what D7-02's declined recommendation would have done.

### Q1 — What surface is compared before and after a full run?

| Option | Description | Selected |
|--------|-------------|----------|
| Both — object hashes and a repository attestation | Hashing catches a mutated artifact; attestation (refs, `git status --porcelain` against the 7/248 baseline, `git diff --quiet`) catches a created one | ✓ |
| Object hashes only | REF-03's literal wording and nothing more; a new tag, branch or loose object would leave every hash matching | |
| Repository attestation only | Catches creation and mutation of anything tracked; says nothing specific about two streams that exist only as unreachable objects | |

**User's choice:** Both.
**Notes:** Became D8-14. The two legs fail differently, which was the deciding argument.

### Q2 — Which objects does "every stream artifact" cover?

| Option | Description | Selected |
|--------|-------------|----------|
| All objects the layer reads | 3 pinned commits + 6 artifact blobs + 9 citations; shares one enumeration with REF-01's resolution gate so the two cannot drift | ✓ |
| The 6 artifact blobs only | Narrowest and cleanest; leaves the cited objects the records themselves call required uncompared | |
| Artifacts plus the pinned commits, not the citations | 9 objects; drops the set D7-16 argued was the only non-vacuous part of REF-01's check | |

**User's choice:** All objects the layer reads.
**Notes:** Became D8-15. **Correction issued to the user immediately after the answer:** the option
was labelled "12 objects" but its own enumeration is **18** (3 + 6 + 9). Phase 7's "12 objects"
figure in `07-VERIFICATION.md` counted commits plus citations only, excluding the six artifact blobs.
The selection stands as worded — everything the layer reads — and CONTEXT.md records the count as 18
so a downstream agent builds the right enumeration.

### Q3 — Is REF-02 a capability proof or an observation?

| Option | Description | Selected |
|--------|-------------|----------|
| Both — cannot, and did not | `ALLOWED_GIT_VERBS` whitelist + `{__future__, typing}` import closure, plus the before/after comparison. Capability catches a widened allowlist at review; observation catches a write through an unallowlisted path | ✓ |
| Capability only — structural, by allowlist and import closure | Strongest single form of proof, no new machinery; proves the git seam is closed, not the filesystem — the reader already reads the manifest from disk | |
| Observation only — compare and see | Directly answers the wording; evidence about one run, which is the durability distinction CR-01 was written about | |

**User's choice:** Both.
**Notes:** Became D8-16.

### Q4 — Where does the mutation happen that turns the REF-03 comparator red?

| Option | Description | Selected |
|--------|-------------|----------|
| A real throwaway git repository under `tmp_path` | Confinement holds because it IS a git repo — what 07-08's non-git `tmp_path` failed; never touches the protected worktree; consistent with D8-07 | ✓ |
| Mutate the tracked manifest in place, restore byte-identical | The exact 07-08 precedent, highest fidelity; in-place mutation of the T-1-11 surface, and reverses the D8-07 choice | |
| Feed the comparator a fabricated after-snapshot | Zero risk; proves the comparator's arithmetic, not that a real mutation would be caught — the shape CR-01 turned out to be | |

**User's choice:** Real throwaway git repository under `tmp_path`.
**Notes:** Became D8-17. The framing carried the two facts that bear on it: 07-08 found a *non-git*
`tmp_path` breaks provider confinement for all three streams at once, and `pyproject.toml` pins a
fixed `--basetemp=.pytest-temp` so two pytest runs in this tree delete each other's live `tmp_path`.
The second is recorded in CONTEXT.md as a caveat the plan must carry.

---

## Final check

**Question:** Which gray areas remain unclear?
**User's choice:** I'm ready for context.

Additional areas offered and not taken: whether the `schema_version` bump to 1.1.0 needs a
compatibility statement for Phase 9; how Phase 8's new files clear the D5-16 name-marker collision
rule; whether the AST no-arithmetic gate covers all three adapters or only their transcription paths.
The first and third are recorded in CONTEXT.md `<specifics>` as planner-level calls; the second is
covered by `<code_context>` § Established Patterns.

---

## Claude's Discretion

None delegated. The user selected the recommended option in all seventeen questions — the scope
ruling plus sixteen across four areas. Downstream agents retain normal implementation latitude
(module and file names, identity-map key structure, claim-record field names, test function names,
plan/wave decomposition) subject to CONTEXT.md `<code_context>`.

## Deferred Ideas

- Phase 7's three post-review Warnings (`07-VERIFICATION.md:160-164`) — fail-open citation
  classification in the Ruby and CPP3 adapters, case-sensitive hash comparison in the Ruby adapter,
  manifest `object_type` cross-checked only by a fixture. Left as Phase 7 debt by D8-01; they belong
  to ADAPT-04 / ADAPT-05 and route to a quick task or lane.
- Gating the fusion of three individually-correct envelopes into one — D8-06's stated limit, deferred
  to CERT-01 where an aggregate first exists.
- The technical coverage matrix and portfolio certification gate — CERT-01..03, Phase 9.
- Creating local anchor tags for the Ruby and C++ commits — D7-02, presented at 07-10's blocking
  checkpoint on 2026-09-02 and declined. Terminal, not pending. Not re-opened by this phase.
- Full transitive closure of citations — rejected under D7-16 as unbounded; D8-15 stays at the
  nine-citation bound.
- D9-01..03, the one-run request package — still deferred behind v2.0.
