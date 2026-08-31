---
phase: 06-d8-gate-closure
document: inspection recommendation
status: RECOMMENDATION ONLY — NOT A RULING
prepared: 2026-08-31
prepared_by: Claude (/gsd:execute-phase 06)
gate: 06-07-PLAN.md Task naming D4-15's checkpoint:human-verify (blocking, non-auto-approvable)
---

# D4-15 — Phase 4 Write Capability And PASS-Capable Aggregation: Recommendation

## What this document is, and what it is not

This is **preparation for** the blocking human gate in `06-07-PLAN.md`. It is not the gate, and it
does not close it. It must not be cited as the human half of ROADMAP Phase 6 success criterion 2,
and it must not be quoted as an approval. Where this document says "recommend", that is a reading
of the evidence offered to be checked and overridden — not a verdict. The gate stays open until a
developer reads the material below and responds.

This document re-presents the same judgement `04-09-SUMMARY.md` § Task 3 already asked and left
unperformed: does the write capability in `src/hayes_verify/aa4_run_record_sink.py` — the phase's
sole writer, per
`tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four` —
and the `PASS`-capable aggregation that feeds it, lie inside the approved static-only implementation
scope named in `handoff.md:25`? It is due formally at this phase's GATE-02, and this document exists
so the real ruling, whenever it is given, is a review of settled evidence rather than a cold read.

**D5-13 is a separate judgement, prepared in a separate document
(`06-D5-13-RECOMMENDATION.md`).** A response on this document settles nothing about D5-13, and
nothing here should be read as touching it.

## How I checked

I read `src/hayes_verify/aa4_run_record_sink.py`, `src/hayes_verify/aa4_run_orchestration.py`, and
`schemas/aa4_sealed_run_record.schema.json` as prepared by `04-09-SUMMARY.md` § Task 3's own
recommendation, and `docs/aa4-d8-implementation-review.md` § "Modules Beyond The Four Named In The
Approved Scope" and § "No persistence beyond sealed-blocked records", produced earlier in this same
phase. Everything cited below by `tests/<file>.py::<test_name>` was independently confirmed present
in the live tree, read-only, under `./.venv/Scripts/python.exe -m pytest --collect-only`; nothing
ran against a live installation, no secure-edit helper was invoked, and no network request was
issued. These citations are gated by
`tests/test_d8_closure_records.py::test_every_test_citation_in_the_records_resolves_to_a_defined_function`,
the same citation-integrity discipline the review record uses, applied here for consistency even
though this document is not itself swept by that gate.

## The five points

### 1. Is writing a sealed blocked record to disk inside the milestone's static-only scope?

The machine evidence is consistent with reading ROADMAP Phase 6 criterion 2's clause ("no
persistence beyond sealed-blocked records") as permitting exactly the one persistence this phase
ships: a sealed `EXECUTION_BLOCKED` record, proved schema-conformant against
`schemas/aa4_sealed_run_record.schema.json`, byte-comparable against a golden fixture, and confirmed
never to reach a promotion surface
(`tests/test_aa4_run_orchestration_purity.py::test_no_phase_four_file_reaches_a_promotion_surface`).
This reading is offered for the developer's own weighing, not as a substitute for it.

### 2. Is a `PASS`-capable aggregation inside scope?

The machine evidence shows the aggregation can compute `PASS` (the positive control this
repository's own history requires, per the WR-04/T-1-19 vacuity pattern this project has caught
repeatedly) and always refuses to seal it under its own named code
(`ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING`). Whether a module that can *compute* a value it will
never *persist* is the right trade, versus a vocabulary with no `PASS` at all, is the developer's
own call to make.

### 3. Is `evidence/aa4_runs/` the right shipped default, and is never exercising it the right discipline?

The machine evidence shows the constant is read but the full suite never writes there — the sink
module's own write capability is bounded by
`tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four` and
exercised only inside that module's own fixture-directory-scoped tests. Whether that is the right
trade against the alternative (a wrong shipped constant that IS exercised) is, again, a judgement
for the developer.

### 4. Do the committed all-clean fixtures carry enough marking?

The machine evidence shows every committed fixture and sealed record is double-marked
(`fixture_kind`/`record_kind`, filename, and directory) and that no committed sealed record depicts
a non-blocked state. Whether that marking is sufficient for a reader who encounters one of those
files out of context is the developer's own judgement to make.

### 5. Is `aa4_run_record_sink.py` itself — as a module, not merely its write behaviour — inside the approved scope?

This point is specific to GATE-02 and was not asked at Phase 4's own checkpoint. `handoff.md:25`'s
approved static-only implementation scope names exactly four modules —
`aa4_github_app_launcher.py`, `aa4_live_runtime.py`, `aa4_real_evidence.py`,
`aa4_run_orchestration.py` — and does not name `aa4_run_record_sink.py`. The sink module exists,
performs this phase's one sanctioned write, and is bounded by the sole-writer gate cited in point 1.
`docs/aa4-d8-implementation-review.md` § "Modules Beyond The Four Named In The Approved Scope"
records this as an open question rather than resolving it: the module's *existence* — a fifth
`src/hayes_verify/aa4_*.py` file, beyond the four named — is the same class of question as points 1
and 2 above, restated at the module level rather than the capability level. Whether a module that
implements one of the four named modules' own required capability (persisting the sealed record
`aa4_run_orchestration.py`'s own docstring commits to) is inside scope by implication, or must be
named explicitly to be in scope, is the developer's own call.

## What I recommend you do

1. **Read the three files yourself.** `aa4_run_record_sink.py`, `aa4_run_orchestration.py`, and the
   sealed-record schema are the entire surface this judgement concerns. My having read them does not
   discharge the gate.
2. **Rule on points 1 and 2 together** — they are the same scope question `04-09-SUMMARY.md`
   originally posed, re-verified here against the current tree.
3. **Rule on points 3 and 4** — the shipped-default discipline and the fixture-marking sufficiency,
   each a narrower judgement than 1 and 2.
4. **Rule on point 5 explicitly** — it is the one this phase's own implementation review adds, and
   the one GATE-02 specifically asks about module-level scope rather than capability-level scope.
5. Have the ruling recorded verbatim in `06-07-SUMMARY.md`, under the D4-15 ruling heading, per that
   plan's own acceptance criteria.

Until that ruling is recorded, this scope judgement stays open, `docs/aa4-d8-implementation-review.md`
§ Outstanding Human Rulings continues to report its currently recorded state as unperformed, and that
is the correct and expected state — not a defect in this phase's own completion.

**D4-15 and D5-13 are separate judgements.** A response recorded here settles nothing about D5-13,
prepared separately in `06-D5-13-RECOMMENDATION.md`.
