# Phase 8: Identity Preservation & Non-Substitution - Research

**Researched:** 2026-09-01
**Domain:** Python governance/verification layer — pure decision modules + AST-based structural
gates + fixture-driven negative controls, over a read-only git object store
**Confidence:** HIGH

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

All seventeen decisions below are locked — CONTEXT.md is 37KB and read in full; this is the
complete decision set, copied verbatim in substance (condensed only where CONTEXT.md itself
condenses). The planner must not re-derive alternatives already rejected here.

**Phase scope**
- **D8-01:** Phase 7's CR-01 (`stream_adapter_cpp3.py:473`'s `declared_fields` literal for
  `review_git_blob_oid` is never checked against the parsed record, so the divergence gate cannot
  fire if that field is dropped) is repaired inside Phase 8. Repair = add the presence check at
  that line, extend `test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges`
  to remove `review_git_blob_oid` itself, observed RED before believed. Phase 7's three post-review
  **Warnings** (fail-open citation classification, case-sensitive Ruby hash comparison, fixture-only
  `object_type` cross-check) stay recorded Phase 7 debt — **not** in scope.

**Identity enumeration and byte-comparison (IDENT-01)**
- **D8-02:** A per-stream identity map. Five labels (target, authorization, reviewer, evidence,
  certification) are shared; the `(artifact_path, field_path)` pairs bound to each label are each
  stream's own, declared as `Final` adapter constants (the `RECORDED_STATE_SOURCES` shape), never
  read from the manifest by the pure adapters, cross-checked against the manifest by a dedicated
  test. This is a **new** surface — distinct from existing `stream_recorded_state`.
- **D8-03:** Byte-comparability = independent re-read, two legs: (1) value equality against an
  independently-parsed value read **directly through git, never through the adapter under test**;
  (2) the containing blob's `sha256` equals `detail.blob_sha256_by_artifact`. Never a per-field raw
  byte slice (JSON parsing discards offsets; two AA4 artifacts are Markdown prose with no field
  path).
- **D8-04:** The envelope gains a required `identity` field; `schema_version` bumps `1.0.0` →
  `1.1.0`. This is the **first time a Phase 7 artifact is edited rather than extended around** — no
  golden fixture pins `1.0.0` (confirmed: only inline fixture literals at
  `tests/test_stream_portfolio_envelope_schema.py:41,63`). All three adapters must emit `identity`
  in the **same plan** that adds the required field, or the schema gate goes red between plans.
- **D8-05:** Absence recorded in three states, never omitted: a declared value; `DECLARED_NULL`
  (field present, value explicitly `null` — AA4's `granted_to`/`granted_by` under D3-07); or
  `NOT_DECLARED` (kind never appears in that stream's record at all). Never route an undeclared kind
  to `BLOCKED` — that would permanently block Ruby/CPP3 over their own record format.

**The collapse negative control (IDENT-02)**
- **D8-06:** Gate = provenance binding on the three (already-separate) envelopes, no aggregate
  built: every identity entry's `declared_by` must be in that adapter's own `ARTIFACT_PATHS`; every
  value re-reads from that stream's own pinned commit (D8-03's mechanism); no envelope may carry a
  reason code from another stream's D7-07 namespace. **Known limit, stated so it is not discovered
  later:** this catches contamination, not a future consumer fusing three correct envelopes into
  one — that is CERT-01, Phase 9.
- **D8-07:** The offender is a deliberately-contaminating **adapter variant** (test-local, driven
  through the **real** `StreamObjectSnapshotProvider` against this repository's real object store) —
  never a monkeypatched provider (proves only classification), never in-place mutation of a real
  adapter (the 07-08/07-10 precedent, rejected here to avoid touching the T-1-11 worktree).
- **D8-08:** Each of IDENT-02's three verbs gets its own red observation:
  - **MERGED** → D8-06's provenance binding.
  - **AVERAGED** → a new **AST no-arithmetic gate** (D7-14 deferred this explicitly: *"if a later
    phase wants derivation-proof from both ends, this is the second half"*), with a **mandatory
    non-vacuity control** (fire against a synthetic offender first).
  - **COLLAPSED** → a vocabulary-disjointness assertion over `stream_recorded_state` (extends the
    shipped `test_the_reason_vocabularies_do_not_overlap_across_streams` pattern to recorded-state
    vocabulary, not just reason codes).
- **D8-09:** Provenance binding is enforced at **reader runtime**, not gate-only: `read_all_streams`
  raises a new sibling to `PortfolioStreamSetError` on contamination (same D-05 classification:
  cross-contamination can only arise from code, never from data, so raise rather than emit a
  `BLOCKED` reason code).

**Where non-substitution fires (IDENT-03)**
- **D8-10:** A typed **claim** record `(assertion, authority_stream, sourced_envelope)` plus a
  runnable predicate that fails any claim whose authority stream is not the stream that produced the
  cited envelope. Never envelope-level mark-and-refuse (nothing a Phase 9 claim can be tested
  against); never a pure import/AST confinement gate (assert-an-absence class, blind to
  data-level substitution).
- **D8-11:** Authority is **declared and derived**, divergence fails closed: the claim declares its
  authority stream; the predicate independently derives one from the cited envelope's `stream_id`
  plus the D7-07 reason-code namespace it carries; a mismatch fails. D6-02→D7-01's discipline
  ("derive what is derivable, pin what can drift, make divergence fail") applied to authority
  binding.
- **D8-12:** RB6G18's `negative_invariants.aa4_state_remains_frozen: true` stays byte-verbatim and
  becomes the **canonical failing input**, driven **live against the real Ruby envelope**: a claim
  citing this assertion as AA4 authority **fails**, observed red. *"Phase 7 makes it visible; Phase
  8 makes it fail."* Never quarantine cross-stream assertions into a separate section — that edits
  what the Ruby record says (D7-11 violation).
- **D8-13:** The predicate ships as a **new pure module**, sibling to the three adapters, import
  closure exactly `{__future__, typing}`, held by `assert_pure` **imported verbatim** from
  `tests/test_aa4_launcher_purity.py` (ROADMAP criterion 4 names both `assert_pure` and
  `import_closure` by name). Testable without git, a provider, or the object store.

**Mutation proof (REF-02, REF-03)**
- **D8-14:** Two comparison legs around a full `read_all_streams()` run: (1) recompute `sha256` of
  every object the layer reads, before/after; (2) attest the repository surface — ref count,
  `git status --porcelain` line counts against the **7-modified/248-untracked** baseline, `git diff
  --quiet` on tracked paths. They fail differently: hashing catches mutation, attestation catches
  creation (a new ref, branch, or loose object — precisely what D7-02's declined recommendation
  would have made). **Re-measure the baseline before editing; do not quote Phase 7's figures.**
- **D8-15:** "Every stream artifact" = **all 18 objects** the layer reads: 3 pinned commits + 6
  artifact blobs (4 AA4, 1 Ruby, 1 CPP3) + 9 cited objects (2 Ruby, 7 CPP3, AA4 declares none).
  **Correction the planner must carry:** `07-VERIFICATION.md` says "12 objects" — that figure
  excludes the six artifact blobs. Phase 8's set is 18, deliberately the same enumeration REF-01
  already walks, so REF-01 and REF-03 share one list.
- **D8-16:** REF-02 is proven **twice**: capability leg (`ALLOWED_GIT_VERBS` whitelist admits only
  `cat-file`/`rev-parse`/`for-each-ref`/`merge-base`, no write verb; pure-module import closure
  `{__future__, typing}` — both already shipped, proven by existing gates) + observation leg
  (D8-14's before/after comparison on a real run). They fail differently: capability catches a
  widened allowlist at review time; observation catches a write through a path nobody allowlisted.
- **D8-17:** The REF-03 comparator is observed red against a **real throwaway git repository under
  `tmp_path`** (`git init`, commit fixture artifacts, run comparator, mutate, observe red) — never a
  fabricated after-snapshot (proves arithmetic, not real-mutation detection), never in-place
  mutation of the protected worktree. Confinement holds because it **is** a git repo (07-08's
  non-git `tmp_path` failure does not apply). **Caveat: `pyproject.toml` pins
  `--basetemp=.pytest-temp` — two concurrent pytest runs in this tree delete each other's live
  `tmp_path`.**

### Claude's Discretion

None delegated — the user selected the recommended option in all seventeen questions. Downstream
agents retain normal implementation latitude: module/file names, the identity map's key structure,
the claim record's field names, test function names, and plan/wave decomposition — subject to the
D5-16 name-marker collision rule, the no-`conftest.py` convention (D-20), the credential-sweep rule
about synthetic controls, and the requirement that every new `PORT_*` code have a dedicated driving
test.

### Deferred Ideas (OUT OF SCOPE)

- Phase 7's three post-review Warnings (`07-VERIFICATION.md:160-164`) — routed to ADAPT-04/05 debt,
  not this phase.
- Gating the fusion of three individually-correct envelopes into one aggregate — D8-06's stated
  limit; belongs to CERT-01, Phase 9 (no aggregate exists yet).
- The technical coverage matrix and portfolio certification gate — CERT-01..03, Phase 9. **Nothing
  in Phase 8 may assert a portfolio-level verdict or be shaped to imply one.**
- Creating local anchor tags for Ruby/C++ commits — D7-02's recommendation, presented and
  **declined terminally** at 07-10's checkpoint 2026-09-02. Per CLAUDE.md § Never re-open a
  genuinely-performed checkpoint, **do not re-present, re-rule, or re-open this.**
- Full transitive closure of citations — rejected under D7-16 as unbounded; stays at the
  nine-citation bound.
- D9-01..03, the one-run request package — deferred behind v2.0.

</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|-------------------|
| IDENT-01 | Each stream's target, authorization, reviewer, evidence, certification identity is carried through unchanged and byte-comparable to its source artifact | § Architecture Patterns (identity map shape, `RECORDED_STATE_SOURCES` precedent); § Code Examples (independent re-read pattern, hash-identity precedent already shipped at `tests/test_stream_portfolio_reader.py:230-249`) |
| IDENT-02 | The layer cannot merge, average, or collapse two streams' identities into one portfolio identity, proven by a negative control | § Code Examples (AST no-arithmetic gate sketch — genuinely new, no precedent exists); § Common Pitfalls (non-vacuity requirement, conflating-variant technique) |
| IDENT-03 | One stream's authority is never substituted for another's; a portfolio claim resting on the wrong stream's authority fails the gate | § Architecture Patterns (typed claim + predicate module); § Code Examples (RB6G18's live failing input, already present in the object store) |
| REF-02 | The layer writes no stream evidence, approval, or certification into any stream's record | § Don't Hand-Roll (capability leg already shipped — `ALLOWED_GIT_VERBS`); § Code Examples (observation-leg pattern) |
| REF-03 | Running the layer leaves every stream artifact byte-identical, proven by comparison | § Code Examples (18-object enumeration, throwaway-git-repo comparator pattern); § Common Pitfalls (`--basetemp` collision) |

</phase_requirements>

## Summary

Phase 8 adds no new external dependency and touches no new technology — it is pure extension of
Phase 7's own shipped patterns, applied to four new claims. The whole phase is Python stdlib
(`hashlib`, `ast`, `json`, `subprocess` already isolated in the one impure provider) plus the
project's existing `jsonschema` dependency for the envelope schema. Everything the planner needs
already exists as a **precedent** somewhere in `src/hayes_verify/stream_*.py` or
`tests/test_stream_*.py`, with exactly one exception: **the AST no-arithmetic gate has no precedent
anywhere in this codebase.** Two AST-walking gates exist (`test_the_adapters_do_not_import_the_
provider`'s import-target walk, and `test_stream_phase_governance.py`'s `_PortCodePolarityVisitor`
for reason-code polarity), and both are strong shape precedents, but neither inspects `ast.BinOp` /
arithmetic operators. This is a genuinely new gate this phase must design from primitives — flagged
as the phase's one LOW-confidence implementation area (see Assumptions Log).

Everything else is a direct application of shipped mechanisms: the identity map is
`RECORDED_STATE_SOURCES` + `_walk_dotted_field` reapplied under a new field name; the byte-
comparison leg reuses `detail.blob_sha256_by_artifact` and the raw-bytes-read pattern already
proven at `tests/test_stream_portfolio_reader.py:230-249`; the provenance-binding negative control
reuses the D7-18/`test_the_recorded_state_being_blocked_does_not_make_the_read_state_blocked`
technique of driving a deliberately-broken module variant through the real provider; the pure
predicate module reuses the exact zero-argument-seam, `assert_pure`-verbatim shape all three
adapters already use; and the REF-03 mutation proof reuses `tmp_path` + a real `git init`, a
pattern this repository has not shipped yet in this exact form but that follows directly from the
provider's existing `repository_root_confirmed` confinement discipline.

**Primary recommendation:** Do not invent new mechanisms. For each of the five requirements, locate
the cited shipped precedent, copy its shape, and scope it to the new claim — exactly as Phase 7 did
at every one of its own extension points. The one place this breaks down (the AST no-arithmetic
gate) should still start from the two existing AST-walker precedents' shape (fragment-derived
target set, non-vacuity control via synthetic offender, mandatory `assert discovered` before
scanning) rather than being designed from scratch.

## Architectural Responsibility Map

This is not a web application; there is no browser/server/CDN tier split. The project's own
architecture already defines its tiers, and Phase 8's capabilities map onto them directly:

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Per-stream identity map (D8-02) | Pure adapter (`stream_adapter_*.py`) | Schema (`stream_portfolio_envelope.schema.json`) | Adapters are the only place `(artifact_path, field_path)` constants are declared (D7-09's shape); the schema is the contract the adapters' output must satisfy |
| Byte-comparison gate (D8-03) | Test/gate layer (`tests/test_stream_*.py`) | Impure provider (`stream_git_object_provider.py`) | The independent re-read must bypass the adapter under test — it calls the provider's raw-bytes seam (`read_blob_bytes_at`) directly, from a test, never from adapter code |
| Collapse negative control (D8-06/07/08) | Test/gate layer | Reader composition root (`stream_portfolio_reader.py`) | The provenance check fires at reader runtime (D8-09) as well as in gates — the reader is impure and is the one place three streams' envelopes are seen together |
| Authority predicate (D8-10/11/13) | New pure module (sibling to adapters) | Test/gate layer | Must be importable and testable without git/provider/object store — same tier as the three adapters, never the reader |
| Mutation proof (D8-14..17) | Test/gate layer | Impure provider | The comparator drives `read_all_streams()` (impure) and hashes objects via the provider's own raw-bytes functions; the proof itself lives in tests, not in shipped runtime code |

## Standard Stack

### Core

| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python stdlib `hashlib` | 3.12.10 (measured, `./.venv/Scripts/python.exe --version`) | `sha256` for byte-identity legs (D8-03, D8-14) | Already the sole hashing mechanism in the codebase (`stream_git_object_provider.py:382`) — no reason to introduce a second one |
| Python stdlib `ast` | 3.12.10 | AST no-arithmetic gate (D8-08), import-closure checks | Already the sole static-analysis mechanism (`test_stream_adapters_purity.py`, `test_stream_phase_governance.py`, `test_aa4_launcher_purity.py`) |
| Python stdlib `subprocess` | 3.12.10 | Confined inside `stream_git_object_provider.py` only | Unchanged from Phase 7 — Phase 8 adds no new subprocess call site outside that one sanctioned module |
| `jsonschema` (Draft 2020-12) | Already a project dependency — `tests/test_stream_portfolio_envelope_schema.py` uses `Draft202012Validator` | Envelope schema validation after the `identity` field is added | Already the shipped validator; D-01 pins dependencies and Phase 8 must not modify `pyproject.toml` |

**Version verification:** No new packages. `./.venv/Scripts/python.exe --version` measured this
session: `Python 3.12.10`. `pyproject.toml` is pinned (D-01); Phase 8 "adds no dependency and must
not modify pytest or ruff configuration" (CONTEXT.md § Integration Points, verified: `git diff
--quiet -- pyproject.toml src/hayes_verify/contracts.py` must exit 0 both before and after this
phase).

### Supporting

None. This phase introduces no new library dependency of any kind.

### Alternatives Considered

Not applicable — CONTEXT.md's seventeen decisions already resolved every implementation-shape
choice this phase has (see `<user_constraints>` above); there is no remaining library-selection
question for this research to adjudicate.

**Installation:** None required — no new packages.

## Package Legitimacy Audit

**Not applicable.** This phase installs no external package. `pyproject.toml` is pinned under D-01
and CONTEXT.md's own Integration Points section states explicitly that Phase 8 "adds no dependency
and must not modify pytest or ruff configuration." The Package Legitimacy Gate protocol (slopcheck,
registry verification) has no subject to run against. If a downstream planner or executor finds
they need a package this research did not anticipate, that is itself a signal to stop and re-open
this question with the user before installing anything — it would be an undisclosed scope change
against a locked decision.

## Architecture Patterns

### System Architecture Diagram

```
                     schemas/stream_manifest.json (pinned commits, artifact
                     paths, citations — the one place identity constants are
                     cross-checked, never read by the pure adapters)
                                    |
                                    v  (read by, disk I/O)
        +-------------------------------------------------+
        |     stream_portfolio_reader.py  (IMPURE,         |
        |     composition root)                            |
        |  - load_manifest()                               |
        |  - read_stream(stream_id) -> one envelope         |
        |  - read_all_streams() -> exactly 3 envelopes      |
        |  [D8-09: NEW — provenance check on each envelope, |
        |   raises new sibling to PortfolioStreamSetError   |
        |   on contamination]                               |
        +-------------------------------------------------+
              |  constructs, injects zero-arg seam
              v
        +-------------------------------------------------+
        |  stream_git_object_provider.py  (IMPURE, the      |
        |  ONLY module in Phases 7-9 allowed to touch git)  |
        |  ALLOWED_GIT_VERBS = {cat-file, rev-parse,        |
        |    for-each-ref, merge-base}  <- REF-02 capability |
        |  read_blob_bytes_at() <- D8-03's independent-      |
        |    re-read leg 1 calls this directly, bypassing   |
        |    the adapter under test                          |
        |  read_blob_at() -> blob_sha256_by_artifact <-      |
        |    D8-03 leg 2 / D8-14 leg 1 both reuse this        |
        +-------------------------------------------------+
              |  snapshot dict, via injected seam (never import)
              v
   +------------------+  +------------------+  +------------------+
   | stream_adapter_   |  | stream_adapter_   |  | stream_adapter_   |
   | aa4.py (PURE)     |  | ruby.py (PURE)    |  | cpp3.py (PURE)    |
   | RECORDED_STATE_   |  | RECORDED_STATE_   |  | RECORDED_STATE_   |
   | SOURCES (5 pairs) |  | SOURCES (3 pairs) |  | SOURCES (7 pairs) |
   | [D8-02: NEW —     |  | [D8-02: NEW —     |  | [D8-02: NEW —     |
   |  IDENTITY_SOURCES |  |  IDENTITY_SOURCES |  |  IDENTITY_SOURCES |
   |  (5 labeled pairs,|  |  (5 labeled pairs,|  |  (5 labeled pairs,|
   |  this stream's    |  |  this stream's    |  |  this stream's    |
   |  own field paths)]|  |  own field paths)]|  |  own field paths)]|
   |                   |  | cross_stream_     |  | [D8-01: CR-01     |
   |                   |  | assertions:       |  |  repair — presence |
   |                   |  | aa4_state_remains_|  |  check on          |
   |                   |  | frozen: true      |  |  declared_fields]  |
   +------------------+  +------------------+  +------------------+
              \                  |                    /
               \                 |                   /
                v                v                  v
        each returns one envelope conforming to
        schemas/stream_portfolio_envelope.schema.json
        [D8-04: NEW required "identity" field, schema_version 1.1.0]
                                |
                                v
        +-------------------------------------------------+
        |  stream_identity_authority.py  (NEW, PURE)        |
        |  sibling module, import closure {__future__,      |
        |  typing}, held by assert_pure imported verbatim   |
        |  [D8-13]                                          |
        |  - Claim = (assertion, authority_stream,           |
        |    sourced_envelope)  [D8-10]                      |
        |  - predicate: derive authority from envelope's     |
        |    stream_id + reason-code namespace; declared vs  |
        |    derived divergence fails closed  [D8-11]        |
        |  Fires LIVE against the real Ruby envelope's       |
        |  cross_stream_assertions[0]                         |
        |  ("aa4_state_remains_frozen": true)  [D8-12]        |
        +-------------------------------------------------+
                                |
                                v
        Test/gate layer (tests/test_stream_*.py) — NEVER shipped runtime:
          - IDENT-01: independent re-read, 2 legs (value + hash)  [D8-03]
          - IDENT-02: 3 offenders, 1 per verb — contaminating adapter
            variant (MERGED), AST no-arithmetic gate + non-vacuity
            control (AVERAGED), vocabulary-disjointness (COLLAPSED) [D8-07/08]
          - IDENT-03: predicate driven against real RB6G18 envelope,
            observed to fail  [D8-12]
          - REF-02: capability leg (already shipped, re-cited) +
            observation leg (before/after comparison on a real run) [D8-16]
          - REF-03: 18-object hash comparison + repository attestation,
            observed red against a real throwaway git repo under
            tmp_path  [D8-14/15/17]
```

### Recommended Project Structure

No new directories. New/touched files, all siblings of existing Phase 7 files:

```
src/hayes_verify/
├── stream_adapter_aa4.py          # touched: add IDENTITY_SOURCES-shaped constant, emit `identity`
├── stream_adapter_ruby.py         # touched: same, plus its own 3-entry field-path set
├── stream_adapter_cpp3.py         # touched: CR-01 repair (D8-01) at :473, plus identity constant
├── stream_portfolio_reader.py     # touched: D8-09's new provenance check + new sibling exception
├── stream_git_object_provider.py  # UNCHANGED — REF-02's capability leg already shipped here
└── stream_identity_authority.py   # NEW (name is planner's discretion) — D8-13's pure predicate module

schemas/
└── stream_portfolio_envelope.schema.json  # touched: add required "identity" $def, bump 1.1.0

tests/
├── test_stream_adapter_aa4.py             # touched: identity-map tests, D8-03's re-read gate
├── test_stream_adapter_ruby.py            # touched: same, plus D8-12's live-failing-input test
├── test_stream_adapter_cpp3.py            # touched: CR-01 regression extension (D8-01)
├── test_stream_portfolio_reader.py        # touched: D8-06/07/08/09 collapse controls, D8-14/15/17 mutation proof
├── test_stream_portfolio_envelope_schema.py  # touched: schema_version 1.1.0, identity $def negative controls
├── test_stream_phase_governance.py        # touched: extend derived-surface globs if new module doesn't match `stream_` stem (it will — no change needed)
└── test_stream_identity_authority.py      # NEW — D8-13's predicate module's own test file
```

### Pattern 1: Identity map as a duplicated, cross-checked constant (D8-02)

**What:** A `Final` tuple of labeled `(artifact_path, field_path)` pairs declared on each adapter,
never derived from the manifest (adapters are pure and cannot read files).

**When to use:** Any time a pure adapter needs to assert something about a specific field's
provenance that a downstream consumer must be able to trust independent of the manifest.

**Example (the exact shipped shape this phase reapplies, from `stream_adapter_aa4.py:150-162`):**
```python
# Source: src/hayes_verify/stream_adapter_aa4.py:145-162 (shipped Phase 7 code)
RECORDED_STATE_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("schemas/aa4_one_run_authorization.json", "status"),
    ("schemas/aa4_one_run_authorization.json", "consumed"),
    (
        "schemas/aa4_d8_closure_record.json",
        "authorization_ledger.pinned_counters.executions",
    ),
    ("schemas/aa4_d8_closure_record.json", "record_kind"),
    (
        "schemas/aa4_d8_closure_record.json",
        "gap_dispositions.sealed_blocked_record_persistence.disposition",
    ),
)
```
D8-02's identity map is this same shape with a **label** (target/authorization/reviewer/evidence/
certification) attached to each pair, and with D8-05's three-state presence encoding
(`value` / `DECLARED_NULL` / `NOT_DECLARED`) replacing the existing two-state `(value, present)`
`_walk_dotted_field` returns today (line 165 in every adapter). `_walk_dotted_field` itself needs a
small extension: today it returns `(value, present)`; D8-05 needs a third state distinguishing
"present with value `None`" from "present with any other value" from "absent entirely" — the
existing function already returns `present=True` for an explicit JSON `null` (membership-based, not
truthiness-based, per its own docstring), so the only new logic needed is classifying
`value is None and present` as `DECLARED_NULL` versus `present` as a declared value versus
`not present` as `NOT_DECLARED`.

### Pattern 2: Independent re-read, never through the adapter under test (D8-03)

**What:** A gate that reads the pinned blob's raw bytes through the provider's own raw-bytes seam
directly, parses independently, and compares against the envelope's carried value/hash.

**Example (the exact shipped precedent this phase's IDENT-01 gate extends, from
`tests/test_stream_portfolio_reader.py:220-249`):**
```python
# Source: tests/test_stream_portfolio_reader.py (shipped Phase 7 test, D7-14's mechanism)
raw_bytes = read_blob_bytes_at(commit, artifact_path, repository_root=REPOSITORY_ROOT)
assert raw_bytes is not None
raw_sha256 = hashlib.sha256(raw_bytes).hexdigest()

carried_hash = envelope_by_stream[stream_id]["detail"]["blob_sha256_by_artifact"][artifact_path]
assert carried_hash == raw_sha256

# Non-circularity / non-vacuity: a re-serialization must NOT produce the same hash, proving the
# hash is over raw bytes, not a re-derived parse.
parsed = json.loads(raw_bytes)
reserialized_sha256 = hashlib.sha256(
    json.dumps(parsed, sort_keys=True).encode("utf-8")
).hexdigest()
assert carried_hash != reserialized_sha256
```
D8-03 leg 2 is exactly this pattern, reused verbatim. D8-03 leg 1 (value equality) adds: walk
`raw_parsed` with the same `field_path` the adapter used, and assert the walked value equals the
envelope's carried identity value for that label — never comparing the envelope's value to itself
through the adapter's own re-invocation.

### Pattern 3: A deliberately-broken variant module driven through the real provider (D8-07)

**What:** A test-local variant of a real adapter's logic — never a monkeypatched provider, never
in-place mutation of a tracked file — that is driven through the **real**
`StreamObjectSnapshotProvider` against the real object store, so the negative control proves the
gate would catch the failure mode against real data, not just against a synthetic dict.

**Precedent (D7-18's own conflating-variant discipline, `07-04-SUMMARY.md`'s RED Observation):**
The Phase 7 precedent for "observed red before believed" actually used a temporary in-place `Edit`
+ restore against the real adapter file (not a separate variant module) — this is the
**07-08/07-10 precedent D8-07 explicitly rejects** for Phase 8, precisely because it touches a
tracked file in the T-1-11 protected worktree. The planner should build D8-07's offender as a
**second, test-local function** (e.g., a copy of `build_ruby_stream_envelope` with one field-path
constant deliberately pointed at another stream's namespace) defined inside the test file itself,
never edited into the shipped adapter file even temporarily. This is a documented deviation from
the literal shipped precedent's mechanics, made explicitly by the user in D8-07 for a stated reason
(worktree safety) — follow D8-07's text, not `07-04-SUMMARY.md`'s mechanics.

### Pattern 4: AST-based static gate with mandatory non-vacuity (multiple precedents; no arithmetic-specific precedent exists)

**What:** Walk a module's AST, collect a set, assert a property with a synthetic-offender control
proving the detector can fire before trusting it to assert an absence.

**Two existing shape precedents (neither inspects arithmetic operators — closest available
models):**
```python
# Source: tests/test_stream_adapters_purity.py:111-130 (import-target walker — closest shape
# precedent for "walk an AST, collect a typed set of nodes")
def _import_targets(source_text: str) -> set[str]:
    tree = ast.parse(source_text)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                targets.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            targets.add(node.module)
            for alias in node.names:
                if alias.name != "*":
                    targets.add(f"{node.module}.{alias.name}")
    return targets
```
```python
# Source: tests/test_stream_phase_governance.py's _PortCodePolarityVisitor (closest shape
# precedent for "an ast.NodeVisitor with mandatory non-vacuity via synthetic source")
class _PortCodePolarityVisitor(ast.NodeVisitor):
    def visit_Compare(self, node: ast.Compare) -> None:
        ...  # classify positive/negative, walk children
```
**No existing gate anywhere in this repository inspects `ast.BinOp` / arithmetic operators.** D8-08
requires a genuinely new gate. Suggested shape, following both precedents' conventions (walk the
adapter's AST, assert `ast.BinOp` nodes with arithmetic operators — `ast.Add`, `ast.Sub`,
`ast.Mult`, `ast.Div`, etc. — never appear anywhere the transcribed values flow, with a synthetic
offender constructed at test time proving the visitor fires before trusting it against the real
three adapters):
```python
# SKETCH — not shipped anywhere; planner/executor must design and drive this, non-vacuity first
class _ArithmeticVisitor(ast.NodeVisitor):
    _ARITHMETIC_OPS = (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)

    def __init__(self) -> None:
        self.found: list[ast.BinOp] = []

    def visit_BinOp(self, node: ast.BinOp) -> None:
        if isinstance(node.op, self._ARITHMETIC_OPS):
            self.found.append(node)
        self.generic_visit(node)

# Non-vacuity FIRST: prove it fires against a synthetic string built in the test body.
synthetic_offender = "computed = declared_value_one + declared_value_two\n"
visitor = _ArithmeticVisitor()
visitor.visit(ast.parse(synthetic_offender))
assert visitor.found  # detector proven live before trusted against real adapter source
```
This is the phase's one LOW-confidence area (see Assumptions Log, A1) — the exact scope (all three
adapters in full, or only their transcription code paths — CONTEXT.md's own § Specific Ideas flags
this as an open planner-level call) must be resolved during planning, not assumed here.

### Pattern 5: Throwaway git repository under `tmp_path`, never the protected worktree (D8-17)

**What:** `git init` a scratch repository under pytest's own `tmp_path`, commit fixture artifacts
into it, drive the mutation comparator, mutate a tracked file, observe red — never touch the real
repository's tracked files.

**No exact shipped precedent** for building a scratch git repo under `tmp_path` exists in this
codebase yet (Phase 7's `test_a_manifest_missing_a_stream_raises_rather_than_returning_two` writes
a scratch **manifest file** under `tmp_path`, but not a scratch git repository). The closest
available precedent for git subprocess invocation conventions is
`stream_git_object_provider.py`'s own `_run_git` — reuse its confinement discipline (repository
root passed explicitly, no ambient `GIT_DIR`) when driving `git init`/`git commit` against the
scratch repo, so the scratch repo's own git invocations are confined exactly the way the real
provider's are. **Caveat, carried verbatim from CONTEXT.md:** `pyproject.toml` pins
`--basetemp=.pytest-temp` (a **fixed** path, not the pytest default of a fresh temp dir per run) —
running two pytest sessions in this tree concurrently deletes each other's live `tmp_path`. If the
scratch repository vanishes mid-test, check for a second `pytest` process before treating it as a
test defect.

### Anti-Patterns to Avoid

- **Reading the source back through the adapter under test to "prove" byte-comparability.** D8-03's
  entire point is independence — a comparison that reads through the same adapter proves only
  self-agreement.
- **Building a portfolio aggregate to give IDENT-02 something to collapse.** D8-06 explicitly
  rejected this as pulling Phase 9's CERT-01 scope forward.
- **Fabricating a cross-stream assertion into any stream's record to give IDENT-03 more than one
  live failing input.** CONTEXT.md's own § Specific Ideas states this explicitly: the CPP3/AA4 arms
  of the predicate may legitimately be fixture-only; that is not license to invent real data.
- **Mutating a real tracked adapter file in place**, even temporarily with restore, for any of this
  phase's new negative controls — D8-07 and D8-17 both explicitly choose the non-mutating
  alternative for T-1-11 safety, a deliberate reversal from the exact mechanics `07-04-SUMMARY.md`
  and `07-08`/`07-10` used.
- **A gate asserting an absence with no non-vacuity control.** CLAUDE.md's own rule, restated by
  D8-08 for the AST no-arithmetic gate specifically: "without that control it is exactly the
  claimed-but-never-written class CLAUDE.md records from Phase 1."

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Hashing an object's raw bytes | A new hashing helper or a different digest | `hashlib.sha256` exactly as `stream_git_object_provider.py:382,446` already do | One hashing mechanism across the whole layer; a second one invites a precedence question D8-14 does not need |
| Reading a git blob's raw bytes for independent comparison | A second git-invocation helper | `read_blob_bytes_at` — already exists precisely for this purpose (its own docstring: "a fixture test that wants to compute a hash or a parse over the pinned object with its own code... calls this function directly") | Confinement (allowlisted verbs, `repository_root_confirmed`, malformed-object-name refusal) is already proven for this exact seam; a parallel git-reading helper would need to reprove all three controls independently |
| Import-closure purity proof for the new predicate module | A local reimplementation of `assert_pure`/`import_closure` | Import verbatim from `tests/test_aa4_launcher_purity.py`, exactly as `test_stream_adapters_purity.py` already does | `test_the_helpers_are_imported_not_copied` already exists as a gate against exactly this hand-roll; ROADMAP criterion 4 names both functions by name, "as written" |
| Detecting reason-code namespace collisions across streams | A new disjointness checker | `test_the_reason_vocabularies_do_not_overlap_across_streams`'s pattern (`isdisjoint` over `frozenset`s derived from each adapter's `PRIMARY_REASON_PRECEDENCE`) — extend it, don't replace it | Already shipped, already proven, already the D7-07 namespace-separation mechanism D8-06's provenance binding depends on |
| Manifest/adapter constant cross-checking | A new comparison helper | The existing pattern every adapter's own docstring names ("Task 2's own fixture suite cross-checks these constants against the manifest") | Already the shipped discipline for `PINNED_COMMIT`/`ARTIFACT_PATHS`; D8-02 extends the same discipline to the new identity constants |

**Key insight:** Every mechanism this phase needs except the AST no-arithmetic gate is already
shipped somewhere in Phase 7's surface, proven non-vacuous, and documented in the module or test it
lives in. The discipline this phase most needs to hand-roll-avoid is not a library — it is the
temptation to invent a *new* proof mechanism when an existing one, scoped to a new field or a new
claim, already does the job.

## Common Pitfalls

### Pitfall 1: Golden-fixture drift when bumping `schema_version`
**What goes wrong:** Bumping `1.0.0` → `1.1.0` in `stream_portfolio_envelope.schema.json` while a
golden fixture elsewhere still expects `1.0.0`, turning an unrelated test red.
**Why it happens:** Schema version strings are easy to miss in fixture literals.
**How to avoid:** CONTEXT.md's D8-04 already measured this — the only two occurrences of
`schema_version: "1.0.0"` are **inline fixture data**, not a golden comparison, at
`tests/test_stream_portfolio_envelope_schema.py:41` and `:63`. Update both inline literals in the
same commit as the schema edit.
**Warning signs:** `test_stream_portfolio_envelope_schema.py` failing on schema-version mismatch
after the `$id`/`const` edit but before the fixture literals are updated.

### Pitfall 2: Adding the required `identity` field to the schema before all three adapters emit it
**What goes wrong:** `additionalProperties: false` at the schema root with an (11→12-entry)
`required` list means any envelope missing `identity` fails validation the instant the schema is
committed. If the schema edit and the three adapters' emission land in different plans/waves, the
schema gate goes red for the intervening period.
**Why it happens:** The natural task decomposition (schema first, then adapters) creates exactly
this window.
**How to avoid:** CONTEXT.md states this explicitly under Integration Points: "All three adapters
must emit `identity` in the same plan that adds the required field, or the schema gate turns red
between plans. Wave ordering must account for that." Sequence a single plan (or tightly-coupled
task set within one plan) that edits the schema and all three adapters together.
**Warning signs:** `test_stream_portfolio_envelope_schema.py` or `test_stream_portfolio_reader.py`
failing schema validation mid-wave.

### Pitfall 3: `pytest --basetemp=.pytest-temp` collision across concurrent sessions
**What goes wrong:** D8-17's scratch git repository lives under `tmp_path`, which resolves under
the fixed `--basetemp=.pytest-temp` this repository's `pyproject.toml` pins. A second concurrent
pytest process (this developer's own session, or an unrelated Wave 2D test run in the same
worktree) can delete the first session's live `tmp_path` mid-test.
**Why it happens:** `--basetemp` is a fixed path, not pytest's per-run default; two runs collide on
the same directory tree.
**How to avoid:** Never assume two plans in the same wave both run pytest — CONTEXT.md's own
Integration Points restate: "Waves are strictly sequential in this repository... no two plans may
share a wave." If a scratch-repo test fails with a missing/corrupted `tmp_path` mid-run, check for
a second `pytest` process before treating it as a test defect (per this project's own MEMORY.md
entry on this exact failure mode).
**Warning signs:** A previously-passing `tmp_path`-based test suddenly reports a missing directory
or unexpected git state with no code change to explain it.

### Pitfall 4: An absence-asserting gate with no non-vacuity control
**What goes wrong:** A gate asserting "X never happens" (AST no-arithmetic; provenance-binding
non-contamination; the REF-03 comparator's "no mutation") passes trivially if it is never observed
to fail against a genuine offender — this is the exact CLAUDE.md Phase-1 failure class this whole
project's threat-model rule exists to prevent.
**Why it happens:** Absence gates are easy to write and easy to leave unproven — they pass by
construction on a clean tree even if the detector logic is broken.
**How to avoid:** Every one of D8-07's, D8-08's, and D8-17's controls is explicitly required to be
"observed RED before it is believed" — write the offender first, run it, confirm the expected
failure message/code, only then commit the passing state. This project's own established pattern
(`_ArithmeticVisitor` sketch above; `07-04-SUMMARY.md`'s RED Observation section) is to record the
literal red output in the plan's own SUMMARY.
**Warning signs:** A plan-checker or verifier finding a `mitigate` disposition in a threat-model row
with no named test that was ever shown to fail.

### Pitfall 5: Structurally-vacuous fixture-only arms in the IDENT-03 predicate
**What goes wrong:** CPP3's record declares no cross-stream assertion, and AA4's declares none
either — so IDENT-03's only *live* failing input against real data is RB6G18's single assertion.
The CPP3 and AA4 arms of the predicate can only be exercised by a constructed fixture, which is
structurally the same shape CR-01 turned out to be (an arm that cannot fire on real data).
**Why it happens:** The three streams' records are genuinely asymmetric — this is information, not
a gap to smooth over (see CONTEXT.md's "Do not tidy the asymmetry" note in `<specifics>`).
**How to avoid:** CONTEXT.md flags this explicitly as an open concern for the planner: decide
explicitly whether a fixture-only arm is acceptable, and if so, **say so in the plan rather than
leaving it implicit.** It is not a reason to fabricate a cross-stream assertion into any stream's
record.
**Warning signs:** A verifier or reviewer finding the CPP3/AA4 predicate arms untested against real
data with no explicit acknowledgment in the plan of why that is acceptable.

## Code Examples

Verified patterns from the shipped Phase 7 codebase (all read directly this session):

### Three-state presence classification, extending the existing two-state `_walk_dotted_field`
```python
# Source: src/hayes_verify/stream_adapter_aa4.py:165-174 (shipped, all three adapters carry an
# identical copy of this function)
def _walk_dotted_field(parsed: dict, field_path: str) -> tuple[Any, bool]:
    """Walk `field_path` (dot-separated) through `parsed`. Returns `(value, present)` -- `present`
    is decided by key membership, never by truthiness, so a legitimately falsy value (`False`,
    `0`, `""`) is never misclassified as absent."""
    current: Any = parsed
    for part in field_path.split("."):
        if not isinstance(current, dict) or part not in current:
            return None, False
        current = current[part]
    return current, True

# D8-05's three-state classification is a thin wrapper over the existing return:
def _classify_identity_presence(parsed: dict, field_path: str) -> tuple[Any, str]:
    value, present = _walk_dotted_field(parsed, field_path)
    if not present:
        return None, "NOT_DECLARED"
    if value is None:
        return None, "DECLARED_NULL"
    return value, "DECLARED"
```

### The shipped hash-identity gate D8-03 leg 2 and D8-14 leg 1 both reuse
```python
# Source: src/hayes_verify/stream_git_object_provider.py:343-355 (shipped)
result["blob_sha256"] = hashlib.sha256(blob_out).hexdigest()
result["blob_bytes_length"] = len(blob_out)
# blob_sha256 is hashlib.sha256 over the RAW bytes read, never over a re-serialized parse (D7-14)
# -- the module's central claim, "transcribed, not derived," is checkable exactly here.
```

### The RB6G18 canonical failing input (D8-12) — confirmed present in the object store this session
```python
# Source: generated/ruby-benchmark/rb6g18/certification/rb6g18_final_closure_certification.json
# @ 01954bdfa33b9413c1c279dd82eee15bc243d0ef (measured this session, read via the shipped adapter)
"negative_invariants": {
    "aa4_state_remains_frozen": True,   # <- D8-12's canonical failing input, byte-verbatim
    ...
}
# Already flagged in the typed field by the shipped Ruby adapter:
# tests/test_stream_adapter_ruby.py::test_the_aa4_claim_is_both_carried_verbatim_and_flagged
# confirms: envelope["cross_stream_assertions"] == [{
#     "asserted_by_stream": "ruby", "about_stream": "aa4",
#     "key": "negative_invariants.aa4_state_remains_frozen", "value": True,
# }]
```

### CR-01's exact defect site (D8-01's repair target)
```python
# Source: src/hayes_verify/stream_adapter_cpp3.py:469-476 (shipped, the CR-01 defect)
if isinstance(primary_record, dict):
    required_evidence_commits = primary_record.get("required_evidence_commits")
    if not isinstance(required_evidence_commits, dict):
        required_evidence_commits = {}
    declared_fields = {"review_git_blob_oid"} | {
        f"required_evidence_commits.{key}" for key in required_evidence_commits
    }
    if declared_fields != pinned_fields:
        _record(codes, detail_by_code, PORT_CPP3_CITATION_SET_DIVERGED, ...)
# THE DEFECT: "review_git_blob_oid" is an unconditional literal in the set-union, never checked
# for presence in `primary_record`. A record that drops that key entirely still produces the same
# `declared_fields` set. The repair (D8-01) makes this conditional on the field's actual presence
# in `primary_record`, mirroring how `required_evidence_commits` keys are already derived from the
# record rather than assumed.
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|---------------|--------|
| `stream_portfolio_envelope.schema.json` at `schema_version: "1.0.0"`, 11 required properties | `schema_version: "1.1.0"`, 12 required properties (adds `identity`) | This phase (D8-04) | First edit-in-place of a Phase 7 artifact rather than an extension-around; every envelope-producing code path (all three adapters) must be updated in the same plan |
| Two-state field presence (`value`, `present: bool`) | Three-state (`DECLARED` / `DECLARED_NULL` / `NOT_DECLARED`) for the new identity map only — `stream_recorded_state`'s existing two-state shape is untouched | This phase (D8-05), scoped to `identity` only | Existing `stream_recorded_state` entries keep their current shape; only the new `identity` field uses three states |
| CPP3's citation-set divergence check has one fail-open arm (`review_git_blob_oid`) | Same check, both arms live | This phase (D8-01) | `PORT_CPP3_CITATION_SET_DIVERGED` becomes fully non-vacuous for the first time |

**Deprecated/outdated:** Nothing in this phase deprecates a shipped mechanism — every change is
additive (new field, new module, new gates) except the one in-place CR-01 repair, which corrects a
defect rather than deprecating a design.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The AST no-arithmetic gate's exact shape (which AST node types to flag, whether it scopes to all three adapters in full or only their transcription code paths) is a genuinely new design with no shipped precedent — the sketch in § Code Examples/Pattern 4 is `[ASSUMED]`, built by extrapolating from the two existing AST-walker precedents' *conventions*, not from any existing arithmetic-detection code. | Architecture Patterns § Pattern 4 | If the sketch's scope choice is wrong (e.g., it should also catch string concatenation or comparison-as-derivation, not only `ast.BinOp`), the gate could pass vacuously against a real averaging bug that doesn't use a literal `+`/`*` operator (e.g., `statistics.mean(...)` or `sum(...) / len(...)`) — CONTEXT.md's own `<specifics>` flags the scope question as an open planner-level call, unresolved by this research |
| A2 | The identity map's exact field-path bindings for the five labels (target, authorization, reviewer, evidence, certification) per stream were not enumerated in this research — CONTEXT.md's Discussion Log records that "which field paths each stream's five kinds bind to" was offered as a follow-up question and the user chose **Next area** instead of answering it. | User Constraints § D8-02; Architecture Patterns § Pattern 1 | The planner/executor must derive these bindings directly from each stream's own artifact content (already read this session: AA4's `aa4_one_run_authorization.json`/`aa4_d8_closure_record.json`, Ruby's `rb6g18_final_closure_certification.json`, CPP3's `cpp3_roadmap_closeout_review.json`) — this is legitimate downstream discretion per CONTEXT.md, not a gap, but it is unresolved by this document |

**If this table is empty:** N/A — two items above.

## Open Questions (RESOLVED)

*All three were planner-level calls, and all three were ruled on during Phase 8 planning
(2026-09-01). Each carries its resolution inline below. The rulings themselves live in the plans;
this section records where.*

1. **Does the `schema_version` bump to `1.1.0` need a written compatibility statement for Phase 9
   to rely on?**

   **RESOLVED — plan `08-02` Task 1.** No separate compatibility document. All three adapters are
   the only envelope-producing code paths and are edited in the same plan as the schema, and no
   golden fixture or stored artifact carries a `1.0.0` envelope. The reasoning is written into the
   schema's own `description` field so it travels with the artifact rather than living only in a
   planning doc — which is the "record that reasoning explicitly" the recommendation below asked
   for.
   - What we know: CONTEXT.md's Discussion Log records this was offered as a follow-up and not
     selected for discussion; it is explicitly named as a "planner-level call" in `<specifics>`.
   - What's unclear: whether Phase 9's CERT-01..03 gates will need to distinguish "envelope carries
     `identity`" from "envelope predates it" at read time, or whether Phase 9 can simply assume
     every envelope it reads is post-Phase-8.
   - Recommendation: Since Phase 8 produces the only envelope-building code path (all three
     adapters are edited together, per Pitfall 2), there is no live envelope anywhere that carries
     `1.0.0` after this phase lands — a compatibility statement is likely unnecessary, but the
     planner should record that reasoning explicitly rather than silently omitting the statement.

2. **Does the AST no-arithmetic gate cover all three adapters in full, or only their transcription
   code paths?**

   **RESOLVED — plan `08-05` `<planner_ruling>`.** Whole module, and wider than this question
   assumed: the gate applies to a *derived* surface of pure `stream_*` modules, not an enumerated
   list of the three adapters, so `08-06`'s new pure module is covered the moment it exists.
   `stream_portfolio_reader.py` and `stream_git_object_provider.py` are a pinned exception asserted
   by equality. Planning also measured something this research did not: `stream_adapter_cpp3.py`
   already carries two `ast.BinOp`/`ast.Sub` nodes — set differences (`declared_fields -
   pinned_fields`), which Python's AST cannot distinguish from arithmetic. A naive gate would have
   gone red on shipped code on day one. The plan handles this with an occurrence-counted exemption
   map keyed on `(path, enclosing function, operator)` — never line numbers — plus a second,
   sharper leg (`_TranscriptionValueVisitor`) asserting that in every dict literal carrying
   `declared_by` and `field_path`, the node bound to `"value"` is a bare `ast.Name` or an explicit
   `None`.
   - What we know: CONTEXT.md names this as an open planner-level call in `<specifics>`, distinct
     from the design-shape question in Assumption A1.
   - What's unclear: whether scanning the adapter's whole module (including its `_record`/
     `_walk_dotted_field` helper functions, which contain no arithmetic today but could in a future
     edit) is more defensible than scanning only the code that builds `stream_recorded_state` and
     the new `identity` field.
   - Recommendation: Scan the whole adapter module. A narrower scope (transcription paths only)
     requires defining "transcription path" precisely enough to exclude it from drifting, and the
     whole-module scan is both simpler and strictly more conservative — it can only ever be
     narrowed later if a legitimate arithmetic use case is found elsewhere in an adapter (none
     exists today, confirmed by reading all three adapters in full this session).

3. **Is a fixture-only IDENT-03 predicate arm for CPP3 and AA4 acceptable, given neither stream's
   record declares any cross-stream assertion?**

   **RESOLVED — plan `08-06` `<planner_ruling>`.** Accepted, but under three conditions the plan
   implements as executable tests rather than asserts in prose: the Ruby arm is live; each
   fixture-only arm is proven capable of firing against a deliberately permissive predicate variant
   (`test_the_fixture_only_arms_are_capable_of_firing`); and
   `test_neither_cpp3_nor_aa4_declares_a_cross_stream_assertion_today` asserts both real envelopes
   carry `cross_stream_assertions == []`, so "no live input exists" turns red the day that stops
   being true instead of decaying into stale prose. The "unclear" below — whether the plan-checker
   would accept this — was answered directly: it did, having verified all three conditions exist as
   tests.
   - What we know: RB6G18 is the only stream with a live cross-stream assertion in the object store
     today (confirmed this session). CONTEXT.md flags this explicitly and forbids fabricating a
     cross-stream assertion into any stream's record to manufacture a second live input.
   - What's unclear: whether the plan-checker or verifier will accept "fixture-only, explicitly
     stated as such" as satisfying the phase's own "observed RED before believed" discipline for
     those two arms specifically.
   - Recommendation: State explicitly in the plan (per CONTEXT.md's own instruction) that the
     CPP3/AA4 arms are fixture-only because those streams' records genuinely declare no
     cross-stream assertion, and that this is the same "not every arm can be driven by real data"
     situation this project has already accepted elsewhere (e.g., CPP3's own hash-integrity
     vocabulary has no live case because CPP3 states no hash for anything it cites).

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|--------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | All Python execution (CLAUDE.md T-1-28 binding) | ✓ | 3.12.10 (measured this session) | None — bare `python` must never be used; a sibling worktree shadows `hayes_verify` on the system interpreter |
| `git` (via the confined provider only) | `stream_git_object_provider.py`, all read paths | ✓ | Confined to the four-verb allowlist already shipped; not independently version-probed (the provider does not depend on a specific git version beyond `cat-file`/`rev-parse`/`for-each-ref`/`merge-base` support, all long-standard) | None needed |
| `jsonschema` (Draft 2020-12) | Envelope schema validation | ✓ | Already imported and working in `tests/test_stream_portfolio_envelope_schema.py` (measured this session by reading the file) | None — already a project dependency, D-01 pinned |
| Full pytest suite, measured this session | Baseline for regression comparison | ✓ | `946 tests collected` (matches Phase 7's close-of-phase baseline exactly — no drift since Phase 7 finished) | None |
| Protected-worktree invariants | Baseline for D8-14's attestation leg | ✓ measured this session | `git status --porcelain \| wc -l` = 255; `git for-each-ref \| wc -l` = 77 (both match the figures CONTEXT.md and `07-VERIFICATION.md` already recorded — no drift) | **Re-measure again immediately before editing**, per CONTEXT.md's own explicit instruction — do not trust this document's numbers as current at execution time |

**Missing dependencies with no fallback:** None.

**Missing dependencies with fallback:** None.

## Validation Architecture

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest (version not independently probed this session; already the sole framework across 946 collected tests) |
| Config file | `pyproject.toml` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest tests/test_stream_<touched_file>.py -x` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q` |

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|--------------------|--------------|
| IDENT-01 | Every identity value is byte-comparable to its source artifact via independent re-read (2 legs) | unit/integration, driven against real git objects | `./.venv/Scripts/python.exe -m pytest tests/test_stream_adapter_aa4.py tests/test_stream_adapter_ruby.py tests/test_stream_adapter_cpp3.py -k identity -x` | ❌ Wave 0 — new tests to add to existing files |
| IDENT-02 | Negative control fails on MERGED/AVERAGED/COLLAPSED identity | unit, 3 offenders each observed RED first | `./.venv/Scripts/python.exe -m pytest tests/test_stream_portfolio_reader.py -k "collapse or provenance or arithmetic or vocabulary" -x` | ❌ Wave 0 — new tests |
| IDENT-03 | A claim citing RB6G18's `aa4_state_remains_frozen` as AA4 authority fails, live | unit, driven against real Ruby envelope | `./.venv/Scripts/python.exe -m pytest tests/test_stream_identity_authority.py -x` | ❌ Wave 0 — new file (module doesn't exist yet) |
| REF-02 | Layer writes nothing into any stream's record — capability + observation legs | unit (capability, already shipped, re-cite) + integration (observation, new) | `./.venv/Scripts/python.exe -m pytest tests/test_stream_git_object_provider.py -k allowed_verbs -x` (capability, existing) plus a new before/after test (observation) | Capability: ✓ shipped. Observation: ❌ Wave 0 |
| REF-03 | All 18 objects byte-identical after a full run; comparator observed red against a real mutation | integration, throwaway git repo under `tmp_path` | `./.venv/Scripts/python.exe -m pytest tests/test_stream_portfolio_reader.py -k mutation_proof -x` | ❌ Wave 0 — new test, new scratch-repo fixture helper |

### Sampling Rate
- **Per task commit:** the touched file's own test module, in isolation, `-x`.
- **Per wave merge:** the phase's derived surface (`tests/test_stream_*.py` plus
  `tests/test_stream_phase_governance.py`'s derived-surface sweeps) plus the four Phase-5 suite-wide
  gates (`test_aa4_suite_structural_map.py`, `test_aa4_suite_lint.py`, `test_aa4_suite_offline.py`,
  `test_aa4_suite_credential_sweep.py`) — the same set Phase 7 re-ran at every wave boundary.
- **Phase gate:** Full suite green (`./.venv/Scripts/python.exe -m pytest -q`, expect ≥946 passed,
  0 failed — re-measure the exact new total once Phase 8's tests exist) before `/gsd:verify-work`.

### Wave 0 Gaps
- [ ] `tests/test_stream_identity_authority.py` — new file, covers IDENT-03 (D8-10/11/12/13); no
      module `stream_identity_authority.py` (or planner-chosen name) exists yet either
- [ ] Identity-map tests in `tests/test_stream_adapter_{aa4,ruby,cpp3}.py` — covers IDENT-01
      (D8-02/03/05)
- [ ] Collapse-control tests in `tests/test_stream_portfolio_reader.py` — covers IDENT-02
      (D8-06/07/08/09), including the AST no-arithmetic gate (no shipped precedent, see Assumption
      A1) and the vocabulary-disjointness extension
- [ ] Schema `identity` `$def` and its negative controls in
      `tests/test_stream_portfolio_envelope_schema.py` — covers D8-04
- [ ] CR-01 regression extension in `tests/test_stream_adapter_cpp3.py` — covers D8-01
- [ ] Mutation-proof scratch-repo fixture helper + tests in `tests/test_stream_portfolio_reader.py`
      (or a new sibling test file) — covers REF-02 observation leg and REF-03 in full (D8-14/15/16/17)
- [ ] Framework install: none — pytest and jsonschema are already installed and working

*(No existing test infrastructure covers any of this phase's five requirements — every gap above is
genuinely new, though every one of them extends an existing test file's established conventions
rather than introducing a new testing pattern.)*

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|----------------|---------|-------------------|
| V1 Architecture | yes | Pure/impure separation (D7-09's shape) — the new `stream_identity_authority.py` module must hold `{__future__, typing}` import closure exactly, proven by `assert_pure` imported verbatim, never reimplemented |
| V5 Input Validation | yes | Already shipped: `_require_object_name`/`OBJECT_NAME_PATTERN` in `stream_git_object_provider.py` refuses any malformed object name before it reaches `subprocess.run`'s argv — Phase 8 introduces no new untrusted-input boundary beyond what Phase 7 already confines (identity values are read from already-validated, already-hashed artifact content) |
| V6 Cryptography | yes, narrow | `hashlib.sha256` for byte-identity — never hand-rolled, already the sole mechanism (see § Don't Hand-Roll) |
| V8 Data Integrity | yes | This is the phase's central concern: byte-comparison (IDENT-01/REF-03) and provenance binding (IDENT-02) are both data-integrity controls in ASVS terms — every one must be a named, non-vacuous, observed-red-first check per CLAUDE.md's own threat-model rule |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|-----------------------|
| A portfolio claim substitutes one stream's authority for another's (e.g., treating RB6G18's `aa4_state_remains_frozen` as if it were AA4's own record) | Spoofing | D8-10/11's typed claim + declared-vs-derived divergence predicate, driven live against the real Ruby envelope (D8-12) |
| Two streams' identity values are merged, averaged, or their vocabularies mapped onto a shared enum | Tampering | D8-06's provenance binding (declared_by / commit / namespace all bound to the originating stream), D8-08's three-offender negative control set |
| A repository write occurs during a "read-only" layer run — a new ref, a mutated tracked file, a written blob | Tampering / Repudiation | D8-16's two-leg proof: capability (`ALLOWED_GIT_VERBS` whitelist, already shipped) + observation (before/after comparison over all 18 objects the layer reads, D8-14/15) |
| An enforcing gate is claimed but structurally cannot fire (CR-01's own shape) | Repudiation (the claim of protection is false) | CLAUDE.md's own binding rule — every `mitigate` disposition in this phase's threat model must name the enforcing test, and CR-01's specific repair (D8-01) is the phase's own worked example of this exact failure class caught and closed |
| Absence-asserting AST gates (no-arithmetic, no-import-of-provider) pass vacuously on a clean tree without ever being shown to detect a real violation | Repudiation | Mandatory non-vacuity controls — every absence gate this phase adds must first be driven against a synthetic offender proven to trigger it, before being trusted against real adapter source (see § Common Pitfalls, Pitfall 4) |

## Sources

### Primary (HIGH confidence — direct source read this session)
- `src/hayes_verify/stream_adapter_aa4.py`, `stream_adapter_ruby.py`, `stream_adapter_cpp3.py`,
  `stream_portfolio_reader.py`, `stream_git_object_provider.py` — read in full
- `schemas/stream_portfolio_envelope.schema.json`, `schemas/stream_manifest.json` — read in full
- `tests/test_stream_adapters_purity.py`, `tests/test_stream_phase_governance.py` (full),
  `tests/test_aa4_launcher_purity.py` (assert_pure/import_closure definitions),
  `tests/test_stream_portfolio_reader.py` (cardinality, hash-identity, reason-vocabulary sections),
  `tests/test_stream_adapter_cpp3.py` (CR-01's own tests), `tests/test_stream_adapter_aa4.py`
  (conflating-variant precedent), `tests/test_stream_adapter_ruby.py` (cross-stream assertion test),
  `tests/test_stream_portfolio_envelope_schema.py` (fixture literals), `tests/aa4_suite_structural_
  map.py` (D5-16 name-marker list), `tests/aa4_suite_coverage_analyser.py` (`MODULE_REASON_
  PREFIXES` — confirmed Phase 7 not present, no widening needed)
- `.planning/phases/08-identity-preservation-non-substitution/08-CONTEXT.md` (full, 543 lines) and
  `08-DISCUSSION-LOG.md` (full) — the phase's own locked decision set
- `.planning/phases/07-stream-evidence-readers/07-VERIFICATION.md` (full, including Post-Review
  Corrections § on CR-01), `07-CONTEXT.md` (D7-01..19 full text), `07-04-SUMMARY.md` (RED
  Observation section)
- `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md` (Phase 7/8/9 sections, Standing Scope
  Constraint), `.planning/STATE.md`, `.planning/PROJECT.md` (hard-boundary quote)
- `CLAUDE.md` — the mitigation-must-name-its-enforcing-check rule, environment invariants, critical
  anti-patterns
- Live measurements this session: `./.venv/Scripts/python.exe --version` → `Python 3.12.10`;
  `git status --porcelain | wc -l` → `255`; `git for-each-ref | wc -l` → `77`; `pytest -q
  --collect-only` → `946 tests collected` (all matching CONTEXT.md's and `07-VERIFICATION.md`'s
  own recorded figures — no drift detected)

### Secondary (MEDIUM confidence)
None — every claim in this document traces to a directly-read source file or a live measurement
taken this session.

### Tertiary (LOW confidence)
- The AST no-arithmetic gate's design sketch (§ Architecture Patterns Pattern 4, § Assumptions Log
  A1) — no shipped precedent exists to verify against; flagged explicitly throughout this document.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — no new dependencies, every mechanism already shipped and read directly
- Architecture: HIGH — every pattern except the AST no-arithmetic gate reuses a directly-read,
  already-proven shipped mechanism
- Pitfalls: HIGH — all five pitfalls are either directly stated in CONTEXT.md (and independently
  confirmed by reading the cited files) or drawn from this project's own MEMORY.md/CLAUDE.md
- The one exception: the AST no-arithmetic gate's exact implementation shape — LOW, explicitly
  flagged as Assumption A1

**Research date:** 2026-09-01
**Valid until:** This research is tied to specific commit-pinned object content (three stream
commits, 18 objects) and specific line numbers in shipped source files. It should be treated as
valid only until the next commit touches any file under `src/hayes_verify/stream_*.py`,
`schemas/stream_*.json`, or `tests/test_stream_*.py` — re-verify line numbers and figures (946
tests, 255/77 worktree baseline) immediately before planning or executing if any time has passed
since this research was written.
