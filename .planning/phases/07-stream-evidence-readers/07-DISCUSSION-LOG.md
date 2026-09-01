# Phase 7: Stream Evidence Readers - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-01
**Phase:** 7-stream-evidence-readers
**Areas discussed:** Stream anchoring & unreachable objects, Envelope shape & reason vocabulary, The
read-don't-recompute boundary, Citation resolution depth

---

## Stream anchoring & unreachable objects

### Q1 — How should the reader address the Ruby and C++ evidence chains?

| Option | Description | Selected |
|--------|-------------|----------|
| Full 40-char SHAs in a committed manifest | Manifest holds full object names; a gate asserts the abbreviated forms in the source records expand to exactly those. Follows D6-02's derive/pin discipline. | ✓ |
| Abbreviated OIDs as the records write them | Resolve short forms at read time, literally faithful to the source text. Risk: a 10-char prefix can become ambiguous in a 68,517-commit store. | |
| By path, resolved against whatever ref carries them | Closest to how `aa4_git_object_provider` works today — but measured, no ref contains either chain. | |

**User's choice:** Full 40-char SHAs in a committed manifest
**Notes:** → D7-01.

### Q2 — What should the layer do about the worktree-only anchor?

| Option | Description | Selected |
|--------|-------------|----------|
| Report anchor status; never create a ref | Envelope carries reachability as a first-class field; fragility is visible every run. Surfaces a named recommendation for a human. | ✓ |
| Layer creates local anchor tags | Makes the objects gc-safe — but it is the layer writing to the repository, needing a write verb the read-only allowlist excludes. | |
| Human creates the tags; the layer gates on them | Keeps the layer read-only and the evidence durable — but blocks Phase 7 on a human step and adds a prerequisite Phases 8–9 inherit. | |

**User's choice:** Report anchor status; never create a ref
**Notes:** → D7-02. The measurement behind the question: `git for-each-ref --contains` returns
nothing for either `b51c050f63` or `01954bdfa3`; neither is an ancestor of `HEAD`; their only anchor
is the detached HEAD of the sibling worktree at `C:/temp/hayes-rb0-benchmark`.

### Q3 — When a pinned stream object no longer resolves, what happens?

| Option | Description | Selected |
|--------|-------------|----------|
| Governed BLOCKED envelope, and a gate that fails | Adapter returns BLOCKED with its own code, plus a separate test asserting all three streams resolve against the live object store. | ✓ |
| Governed BLOCKED envelope only | Phase 7 stays purely a reader — but the suite stays green while the evidence base is gone. | |
| Hard failure at read time | Loudest signal — but violates D-05 (classify, never raise) and takes down the reader for the other two streams. | |

**User's choice:** Governed BLOCKED envelope, and a gate that fails
**Notes:** → D7-03. ROADMAP criteria 1 and 3 both need this pair.

### Q4 — Should the AA4 adapter read by pinned SHA too, or by path at HEAD?

| Option | Description | Selected |
|--------|-------------|----------|
| Pinned SHA, same as the other two | One addressing mechanism, one provider; makes IDENT-01's byte comparison mean the same thing for every stream. | ✓ |
| HEAD path for AA4, SHA for the others | Reflects the genuine open/closed difference and reuses the existing provider — but two addressing paths, and the AA4 envelope changes meaning as the branch moves. | |
| You decide | — | |

**User's choice:** Pinned SHA, same as the other two
**Notes:** → D7-04.

### Q5 — Which commit should the AA4 stream pin to?

| Option | Description | Selected |
|--------|-------------|----------|
| The v1.0.1 tag's commit | AA4's closed state is exactly what v1.0 shipped, and v1.0.1 is a real ref, so this anchor cannot be pruned. | ✓ |
| Whatever HEAD is when Phase 7 executes | Most current records — but an arbitrary mid-milestone planning commit rather than a governance boundary. | |
| You decide | — | |

**User's choice:** The v1.0.1 tag's commit
**Notes:** → D7-05. Resolved to `c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b` and verified to carry all
four AA4 governance records.

---

## Envelope shape & reason vocabulary

### Q1 — Reuse the shipped AA4 governed-result schema, or a new one?

| Option | Description | Selected |
|--------|-------------|----------|
| Its own schema, same structural shape | New `$id`, reusing `$defs`/`$ref` and the `if`/`then` state-reason coupling. Follows 06-CONTEXT's "copy and scope to the phase, do not widen a prior phase's gate". | ✓ |
| Reuse `aa4_governed_result.schema.json` unchanged | Zero new schema surface — but forces an `aa4_` prefix onto the Ruby and C++ adapters. | |
| Extend the v1.0 schema with portfolio values | One envelope everywhere — but edits a shipped artifact D-15 pins and breaks its golden comparison. | |

**User's choice:** Its own schema, same structural shape
**Notes:** → D7-06.

### Q2 — How should the reason vocabulary be namespaced?

| Option | Description | Selected |
|--------|-------------|----------|
| A distinct namespace per stream | `PORT_AA4_*` / `PORT_RB_*` / `PORT_CPP3_*` — a cross-stream leak becomes detectable by pattern, making IDENT-03 structural a phase early. | ✓ |
| One shared `PORT_*` vocabulary | Fewer codes — but "which stream's path proved this code" becomes ambiguous under the coverage analyser. | |
| Reuse the existing AA4 reason codes | Continuity with v1.0 — but puts AA4-authored codes into Ruby and C++ envelopes. | |

**User's choice:** A distinct namespace per stream
**Notes:** → D7-07.

### Q3 — How to separate "could not read" from "read it, and the stream says blocked"?

| Option | Description | Selected |
|--------|-------------|----------|
| Two typed top-level fields | `read_state` (the reader's verdict about reading) and `stream_recorded_state` (verbatim per stream, never normalized). | ✓ |
| One state field folding both | Simplest input to Phase 9 — but AA4's recorded state is blocked by design, so it would read identically to a total read failure. | |
| One state field; stream state lives in `detail` | Keeps the verdict about reading — but leaves the stream's state ungated. | |

**User's choice:** Two typed top-level fields
**Notes:** → D7-08. Named as the D-11 conflation class this project has caught three times.

### Q4 — What purity standard applies?

| Option | Description | Selected |
|--------|-------------|----------|
| Pure adapters + one impure provider | Closure exactly `{__future__, typing}`, provable by `assert_pure` verbatim; git and JSON parsing behind an injected Protocol. Mirrors D2-07. | ✓ |
| Phase-scoped allowlist with a constructive gate | Adapters may import `json`, proven by a check built on `import_closure` (Phase 4's shape) — but criterion 4's citation becomes weaker. | |
| You decide | — | |

**User's choice:** Pure adapters + one impure provider
**Notes:** → D7-09.

### Q5 — Where does the impure provider live?

| Option | Description | Selected |
|--------|-------------|----------|
| New sibling module, same disciplines | Same three capability controls verbatim; `aa4_git_object_provider.py` stays byte-unchanged with its five Phase 2 gates intact. | ✓ |
| Extend `aa4_git_object_provider.py` | One impure file to audit — but edits a v1.0 module written around a fixed `BINDING_SOURCE_REF = HEAD` that four shipped tests depend on. | |
| You decide | — | |

**User's choice:** New sibling module, same disciplines
**Notes:** → D7-10.

---

## The read-don't-recompute boundary

### Q1 — Verbatim, projected, or curated?

| Option | Description | Selected |
|--------|-------------|----------|
| Verbatim transcription of the source artifact | Parsed source blob unmodified, plus the raw blob's hash. Nothing renamed, reordered or summarized. | ✓ |
| Normalized projection into common field names | Uniform matrix in Phase 9 — but mapping three streams onto one vocabulary is the identity collapse IDENT-02 forbids. | |
| A curated subset of fields per stream | Smaller envelopes — but an omitted field is indistinguishable from an absent one. | |

**User's choice:** Verbatim transcription of the source artifact
**Notes:** → D7-11.

### Q2 — Should the layer verify cited hashes?

| Option | Description | Selected |
|--------|-------------|----------|
| Verify; a mismatch blocks the read | A citation resolving to different bytes is worse than one that fails to resolve, so `read_state` goes BLOCKED with its own code. | ✓ |
| Verify; a mismatch is reported, not ruled on | Preserves "reports, never adjudicates" — but a corrupted citation still contributes a RESOLVED stream. | |
| Transcribe without verifying | Maximally hands-off — but makes REF-01 vacuous for exactly the citations carrying their own integrity proof. | |

**User's choice:** Verify; a mismatch blocks the read
**Notes:** → D7-12.

### Q3 — May the adapter check CPP3's internal consistency (22 == 22)?

| Option | Description | Selected |
|--------|-------------|----------|
| No — transcribe only | Adjudicating a closed stream's accepted aggregate is re-derivation, which the hard boundary forbids. | ✓ |
| Yes, as a reported check that changes nothing | Catches a corrupted record — but gives the layer an opinion about a certified result's coherence. | |
| Yes, and an inconsistency blocks | Strongest fail-closed — but lets this layer re-adjudicate a certified stream to BLOCKED. | |

**User's choice:** No — transcribe only
**Notes:** → D7-13, with the reference-integrity vs result-adjudication line stated once so it is
not re-litigated downstream.

### Q4 — How is "no recomputation" proven?

| Option | Description | Selected |
|--------|-------------|----------|
| Hash identity against the pinned object | Provider computes the source blob's sha256; a gate asserts it equals the hash of the object at the pinned commit. Any transformation changes the hash. | ✓ |
| An AST gate over the adapter modules | Catches derivation at the source — but absence-asserting AST gates are the class CLAUDE.md records as claimed-but-never-written in Phase 1. | |
| Both — hash identity plus the AST gate | Strongest coverage at roughly double the gate-writing cost. | |

**User's choice:** Hash identity against the pinned object
**Notes:** → D7-14. The AST gate is preserved as a deferred idea.

### Q5 — How to handle RB6G18's `aa4_state_remains_frozen: true`?

| Option | Description | Selected |
|--------|-------------|----------|
| Carry verbatim, and flag it in a typed field | Byte-faithful in the payload, plus a typed `cross_stream_assertions` field Phase 8's IDENT-03 gate can fire on. | ✓ |
| Carry verbatim, no special treatment | Pure reader — but Phase 8 would re-scan every payload for claims Phase 7 already had in hand. | |
| Carry verbatim, with a stated consumer rule | Honest and cheap — but it is prose asserting a control, which CLAUDE.md forbids. | |

**User's choice:** Carry verbatim, and flag it in a typed field
**Notes:** → D7-15.

---

## Citation resolution depth

### Q1 — What citation set does REF-01 cover?

| Option | Description | Selected |
|--------|-------------|----------|
| Direct citations plus one level inside them | Three pinned stream commits and their artifacts, plus the citations those artifacts declare as required evidence — nine objects, all measured to resolve. | ✓ |
| Direct citations only | Smallest surface — but near-vacuous, since the artifacts are already pinned by full SHA. | |
| Full transitive closure | Strongest reading — but unbounded across a 68,517-commit store with no termination guarantee. | |

**User's choice:** Direct citations plus one level inside them
**Notes:** → D7-16, with the nine objects enumerated and expanded to full names in CONTEXT.md.

### Q2 — How to treat CPP3's 10-character abbreviated OIDs?

| Option | Description | Selected |
|--------|-------------|----------|
| Expand and pin the full names | Expansion pinned in the manifest; a prefix matching more than one object gets its own BLOCKED code, making ADAPT-02's "ambiguous" clause a real path. | ✓ |
| Accept the short forms, resolve at read time | Literally faithful — but the citation's meaning depends on the store's contents at read time. | |
| Refuse abbreviated OIDs outright | Unambiguous — but blocks the CPP3 stream permanently over a closed stream's record format. | |

**User's choice:** Expand and pin the full names
**Notes:** → D7-17. Measured: all six currently disambiguate to exactly one object.

### Q3 — How should the BLOCKED path be observed red?

| Option | Description | Selected |
|--------|-------------|----------|
| Synthetic record through the real adapter and provider | Fixture record citing a non-existent OID plus an ambiguous-prefix case, exercising the whole path including the subprocess boundary. | ✓ |
| Monkeypatched provider returning not-found | Fast and hermetic — but proves only the adapter's classification. | |
| A throwaway git repository in `tmp_path` | Most realistic isolation — but `--basetemp=.pytest-temp` means concurrent runs delete each other's `tmp_path`. | |

**User's choice:** Synthetic record through the real adapter and provider
**Notes:** → D7-18.

### Q4 — How is "no silent omission" proven?

| Option | Description | Selected |
|--------|-------------|----------|
| Fixed, named stream set asserted by the reader | Exactly three streams declared by name; fewer than three envelopes fails in Phase 7 itself. | ✓ |
| Phase 9's gate counts the streams | Keeps Phase 7 free of portfolio assertions — but a dropped stream travels two phases unnoticed. | |
| You decide | — | |

**User's choice:** Fixed, named stream set asserted by the reader
**Notes:** → D7-19.

---

## Claude's Discretion

None at the decision level — the user selected the recommended option in all seventeen questions
across all four areas. Downstream agents retain normal latitude on implementation shape: module and
schema file names, manifest key structure, envelope field names beyond those named in CONTEXT.md,
test function names, and plan/wave decomposition.

## Deferred Ideas

Recorded in full in `07-CONTEXT.md` `<deferred>`. In brief: creating local anchor tags for the Ruby
and C++ commits (a human governance decision, not the layer's); the AST derivation gate considered
under D7-14; full transitive citation closure; and the Phase 8 (IDENT-01..03, REF-02..03) and
Phase 9 (CERT-01..03) work this phase deliberately stops short of.

## Closing check

Asked whether any gray areas remained unclear, offering three further candidates — how the AA4
stream transcribes across four separate records rather than one artifact, what provenance the
portfolio envelope carries, and where the manifest and schema files live given D6-03's repo-proper
precedent and the D5-16 collision rule. The user chose **"I'm ready for context."** Those three are
left to research and planning under the constraints locked above.
