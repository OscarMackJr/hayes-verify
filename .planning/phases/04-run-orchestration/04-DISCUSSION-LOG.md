# Phase 4: Run Orchestration - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in `04-CONTEXT.md` — this log preserves the alternatives considered.

**Date:** 2026-08-29
**Phase:** 04-run-orchestration
**Areas discussed:** What "persist" means · Where `EXECUTION_BLOCKED` comes from · Sealed record vs.
governed envelope · Making ORCH-04 non-vacuous

**Provenance note.** Sixteen questions were asked, one at a time, each preceded by the measurement
behind it. The developer selected the option marked "(Recommended)" in all sixteen. Recorded here
because Phase 3's own update pass flagged blanket recommendation-adoption as a weakness in its first
pass; these were individually presented and individually answered, but none is a human ruling. The
one genuine human ruling this phase asks for is D4-15's checkpoint, which has **not** been performed.

**Areas offered but not separately discussed:** module split and purity surface, the `checks[]` enum
widening (13 → N), and the `ORCH_*` reason-code vocabulary — all judged settled by D3-20/D3-17/D-16
precedent and recorded as Claude's Discretion rather than asked about.

---

## What "persist" means

### Q1 — Where does the write capability live?

| Option | Description | Selected |
|--------|-------------|----------|
| Seam + impure sink module | Pure `aa4_run_orchestration.py` builds and validates; impure `aa4_run_record_sink.py` owns the write behind a `RunRecordSink` Protocol. Tests inject a `tmp_path` sink and assert bytes landed. | ✓ |
| Seam only, no shipped implementation | Protocol exists, every implementation in `tests/`. Strongest scope story; ORCH-01's "persists" carried entirely by test-owned code. | |
| Pure construction only, no sink | Returns a complete schema-conformant dict and stops. Reinterprets the requirement's verb. | |

**Notes:** `tests/fixtures/aa4_purity/violator_file_write.py` already exists, so the purity gate
discriminates on write capability today — no new control needed. → **D4-01**

### Q2 — Where does the sink write, and how is the destination bounded?

| Option | Description | Selected |
|--------|-------------|----------|
| `evidence/aa4_runs/` + containment guard | Gitignored, absent, **zero tracked files**. Guard mirrors `_require_in_fixture_dir` with its traversal controls. | ✓ |
| `generated/aa4/runs/` + containment guard | Follows existing convention, also gitignored — but `generated/` holds **18 tracked files, 3 of them modified Wave 2D paths**. | |
| Caller-supplied path, no default root | Nothing to collide with, but no single place a reviewer looks, and the guard's root becomes caller-controlled. | |

**Notes:** The measurement (`git ls-files generated/` → 18; `git ls-files evidence/` → 0) reversed
the option that convention favoured. Presented before the question was asked. → **D4-02**

### Q3 — Does the phase commit a golden sealed record, and how strongly is it pinned?

| Option | Description | Selected |
|--------|-------------|----------|
| Golden fixture, byte-for-byte, seal fully deterministic | Derived `run_id`, instants from the injected clock, one fixed serializer. Phase 6 cites a file *and* a command. | ✓ |
| Golden fixture, structural comparison only | Survives incidental serializer change; a silently dropped field is only caught if a test names it. | |
| No golden fixture | Nothing to drift, but "seals a complete record" stays a property of the suite rather than an artifact. | |

**Notes:** Makes determinism a hard constraint on every record field, not a preference. → **D4-03**

### Q4 — What happens when the sink itself fails?

| Option | Description | Selected |
|--------|-------------|----------|
| Build+validate first, then write; sink failure is a named tier-1 governed stop | No partial record possible; failed write reports its own could-not-verify code; complete record still returned in-memory. | ✓ |
| Sink failure raises out of the impure module | D-05's "no governance condition raises" would have a hole at exactly ORCH-01's verb. | |
| Fire-and-forget | An envelope reporting a sealed run when nothing was written is the silent default the core value forbids. | |

**Notes:** This ordering later forced the D4-12 question — the pure module cannot validate, since
`jsonschema` is outside `ALLOWED_IMPORTS`. → **D4-04**

---

## Where `EXECUTION_BLOCKED` comes from

### Q5 — How does the sealed record express `EXECUTION_BLOCKED`?

| Option | Description | Selected |
|--------|-------------|----------|
| Module-owned constants + schema enum + pinned mapping to the frozen vocabulary | AA4 owns the vocabulary; a named test asserts every run state maps to a value present in `evaluation_status_vocabulary.json`. Nothing frozen is touched. | ✓ |
| Module-owned constants + schema enum only | Simplest, but the relationship to EMS's `BLOCKED`/`NOT_EVALUATED` is asserted nowhere. | |
| Express blocked runs purely in frozen Wave 2D vocabulary | `evaluation_state: BLOCKED` + `result_state: NOT_EVALUATED` — semantically clean, but the literal `EXECUTION_BLOCKED` would have no referent in the code criterion 1 describes. | |

**Notes:** Framed by two measurements — the words exist only in `handoff.md:93` and
`state_update.md:44,55`, and `contract_freeze.json` pins the status vocabulary by sha256 so widening
it fails Gate B-2. Publishing the *cross-stream* vocabulary was identified as convergence work
(PORT-01…04, v2) and pushed to Deferred. → **D4-05**

### Q6 — What is an "underlying result," and how does one become `UNRESOLVED`?

| Option | Description | Selected |
|--------|-------------|----------|
| Upstream governed envelopes through a seam, mapped via D-11 tiers | Tier-1 → `UNRESOLVED`, tier-2 → `FAIL`, `BLOCKED` → `EXECUTION_BLOCKED`, `READY_STATIC` all-`PASS` → `PASS`. Orchestration never calls the upstream modules. | ✓ |
| Pre-formed fixture data | Aggregation trivially testable, but the derivation moves into fixtures where no code path proves it. | |
| Both, sharing one aggregation | Maximum coverage, but a second entry surface — the shape D3-01 refused. | |

**Notes:** The discussion's most useful finding: D-11's two tiers already *are* the
`UNRESOLVED`/`FAIL` distinction, enforced since Phase 1 and responsible for three caught bugs.
Consequence recorded: no launcher or runtime envelope fixtures exist; Phase 4 must author them.
→ **D4-06**

### Q7 — What makes an underlying result "required"?

| Option | Description | Selected |
|--------|-------------|----------|
| Frozen set of three, not caller-settable | Pinned by a test so the set cannot be narrowed. No bypass because there is no switch. Mirrors 01-02's schema-`const` ruling on `mode`. | ✓ |
| Derived from EMS applicability | Principled (`AUTHORITY.md` puts applicability outside Hayes Verify), but AA4 has one control — machinery for a distinction with no instance. | |
| A per-result field through the seam | Hands the seam's supplier a lever converting `EXECUTION_BLOCKED` into non-blocking — the hole ORCH-04 exists to close. | |

**Notes:** → **D4-07**

### Q8 — Does Phase 4 evaluate the authorization itself, or inherit Phase 3's verdict?

| Option | Description | Selected |
|--------|-------------|----------|
| Evaluates it, own codes, shared helper by import | `ORCH_AUTHORIZATION_EXPIRED` + distinct `ORCH_AUTHORIZATION_ALREADY_CONSUMED`; `normalize_utc_instant` imported, never reimplemented. | ✓ |
| Inherit the evidence envelope's verdict | ORCH-05's test would prove Phase 3's module; a run without an evidence envelope would carry no gate. | |
| Both, with a they-never-disagree test | Catches drift, but needs a governed stop for a disagreement the design itself creates. | |

**Notes:** Flagged in the question — 002 is `status: expired` with `consumed: false`, so
consumed-reuse needs its own synthetic fixture under the `FIXTURE-NOT-A-GRANT-` prefix; the committed
record cannot exercise it. → **D4-08**

---

## Sealed record vs. governed envelope

### Q9 — Two artifacts, or one?

| Option | Description | Selected |
|--------|-------------|----------|
| Two artifacts, envelope carries a digest reference | D-15 envelope returned as always; separate `aa4_sealed_run_record.schema.json` with its own `additionalProperties: false`; envelope `detail` carries `run_id` + sha256. | ✓ |
| Record nested in the envelope's `detail` | `detail` is unconstrained so it validates — but conformance would be checked inside a field with no protection, where a dropped key is invisible. | |
| The sealed record IS the return value | Breaks D-15, a stated cross-phase invariant Phase 6 reads all four modules against. | |

**Notes:** → **D4-09**

### Q10 — How is ORCH-02's separation enforced?

| Option | Description | Selected |
|--------|-------------|----------|
| Both: disjoint schema enums + field-disjoint frozen types | Zero-overlap test (non-vacuous by construction) plus 02-03's construct, which was built for Phase 2's criterion 2 — this criterion's exact shape. | ✓ |
| Schema only | Inside the module both values are strings; nothing stops a wrong-slot assignment unless the value falls outside the enum. | |
| Separation evident from the schema, no assertion | A mitigation described rather than enforced — the shape `CLAUDE.md` names directly. | |

**Notes:** → **D4-10**

### Q11 — Where does ORCH-06's auditable trail live?

| Option | Description | Selected |
|--------|-------------|----------|
| Ordered `gate_trail` in the sealed record, with `NOT_REACHED` | Every gate always present; outcome `ENTERED`/`PASSED`/`STOPPED`/`NOT_REACHED`; unmet prerequisite named on a stop. | ✓ |
| Reuse the envelope's `checks[]` | Zero new structure, but `PASS`/`FAIL` cannot say "not reached" — repeating the compromise D3-04 accepted only because widening the shared enum was worse. | |
| A separate trail log beside the record | Splits one run's evidence across two files with nothing binding them; ORCH-01's "complete record" would not be complete alone. | |

**Notes:** The question was framed by D3-04's explicit consider-and-reject of widening
`checks[].verdict`. → **D4-11**

### Q12 — Who validates the sealed record, and how is WR-04 avoided?

| Option | Description | Selected |
|--------|-------------|----------|
| A `RecordValidator` seam the pure module calls before the sink | Impure implementation loads the committed schema via `aa4_evidence_contract.py`'s loader; invalid record is a named tier-1 stop and is not written; D3-27 freeze-pin proves the schema is the committed one. | ✓ |
| The sink validates immediately before writing | Fewest moving parts and closes WR-04, but "invalid record" and "unwritable disk" share one channel — the D-11 conflation caught in CR-01, WR-05, and 02-04. | |
| Validation only in tests | This *is* WR-04 — a schema no runtime path references, the root cause that produced CR-01. | |

**Notes:** Asked because Q4's build→validate→write ordering collides with `jsonschema` being outside
`ALLOWED_IMPORTS`. → **D4-12**

---

## Making ORCH-04 non-vacuous

### Q13 — How does the phase make "never emits an aggregate PASS" a test that could fail?

| Option | Description | Selected |
|--------|-------------|----------|
| `PASS`-capable aggregation + const-pinned sealed record, refusal named | All-clean positive control makes the suppression matrix mean something; schema const is an independent backstop with its own rejection control; a `PASS` aggregate is refused by name, never silently downgraded. | ✓ |
| `PASS`-capable aggregation only | Tests exactly what the requirement says, but nothing stops a sealed record carrying an aggregate `PASS` if the aggregation later changes. | |
| Schema const — `PASS` structurally impossible | Strongest guarantee, but the test proves a schema constraint rather than the logic, and the suppression code would ship never having executed. | |

**Notes:** Framed by the tension between 01-02's schema-`const` ruling and D3-23(2)'s requirement
that a const only counts when its rejection control was measured. → **D4-13**

### Q14 — How are the synthetic all-clean fixtures kept unmistakable?

| Option | Description | Selected |
|--------|-------------|----------|
| Reserved id prefix (D3-26 extended) + self-describing `record_kind` | Both guard directions plus a field the record carries itself, so a record separated from its directory still says what it is. | ✓ |
| Reserved id prefix only | Proven pattern, already in the tree, but synthetic nature is inferable only by parsing an id. | |
| Directory separation only | D3-26 exists precisely because this was measured insufficient — sealing carries the id forward and leaves the path behind. | |

**Notes:** D3-26's stated rationale was quoted in the question; it was written for this phase.
→ **D4-14**

### Q15 — Does Phase 4 carry a blocking human checkpoint?

| Option | Description | Selected |
|--------|-------------|----------|
| Yes — one blocking checkpoint on the scope question | Ruled in the phase that introduces the capability rather than asserted in Phase 6 three phases later. 02-06's structure; D3-29's completion semantics, so an unruled checkpoint does not stall the phase. | ✓ |
| No — every criterion is fixture-testable as written | All five ROADMAP criteria say "a fixture test proves"; adding a gate the roadmap does not ask for invents one. | |
| A non-blocking prepared recommendation only | Phase 4 never stalls and the reviewer sees all four modules at once, but the judgement is made furthest from the code that prompted it. | |

**Notes:** Asked because Phase 4 crosses two capability lines no prior phase did — writing to disk,
and being able to express `PASS`. **The checkpoint has not been performed.** → **D4-15**

### Q16 — Does the suite ever write to the real `evidence/aa4_runs/` root?

| Option | Description | Selected |
|--------|-------------|----------|
| Never — every test injects a `tmp_path` sink, asserted | Default root is a constant tests read but never write to; a named test asserts a full run creates nothing under `evidence/` (the D3-31 analogue). | ✓ |
| Yes — tests exercise the shipped default | Closes the real gap of a wrong shipped constant, but records persist between runs and a stale one could make D4-03's golden comparison pass for the wrong reason. | |
| Yes, with cleanup | Puts recursive-delete code into the suite of a repository whose standing constraint is never clean/reset/stash/checkout, with 255 porcelain entries in reach. | |

**Notes:** → **D4-16**

---

## Claude's Discretion

Recorded in `04-CONTEXT.md` § Claude's Discretion. Summary: `ORCH_*` code spelling and the full
precedence tuple; the run-state and execution-state enum members beyond the four named; the new
`checks[]` enum names and count; the sealed-record schema and golden fixture filenames; the reserved
run-id prefix spelling and `record_kind` vocabulary; Protocol signatures beyond D3-18's constraint;
whether the sink and validator are one impure module or two; the record's non-required fields and
`run_id`'s derivation (subject to D4-03's determinism constraint); test organisation, fixture layout,
and plan/wave decomposition.

## Deferred Ideas

- The canonical **cross-stream** result vocabulary (`state_update.md:44`, roadmap item 3) —
  convergence-layer work, v2, PORT-01…04. Raised while settling D4-05 and explicitly excluded.
- Widening `FORBIDDEN_CALLS` with the filesystem verbs to close the D3-18 gap generally — carried
  from Phase 3, with the stakes raised because Phase 4's modules genuinely write.
- A live `RunRecordSink` and a live `AuthorizationProvider` — out of scope while no run is
  authorized; joins Phase 3's deferred live `EvidenceDispatcher`.
- A generated cross-module reason-code index — carried from Phases 1 and 3; Phase 6's review is the
  right place to judge it once four vocabularies exist.
- Amending the authorization artifact if a grantee of record is ever produced — carried unchanged
  from Phase 3. A future amendment path, **not** an open question.
