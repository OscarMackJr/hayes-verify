---
phase: 09-coverage-matrix-portfolio-certification-gate
verified: 2026-09-03T12:04:19Z
status: passed
score: 15/15 must-haves verified
overrides_applied: 0
head: 5841686f22
branch: planning/aa4-d8-milestone
verifier_measurements:
  full_suite: "1162 passed, 0 failed, 0 skipped in 534.27s — re-run independently by this verifier"
  phase_nine_tests: "112 passed across the 7 tests/test_portfolio_*.py files"
  certification_record_gate: "18 passed, no skip"
  arithmetic_cross_check: "1050 pre-phase baseline + 112 Phase 9 tests = 1162 — exact"
warnings:
  - id: W-1
    severity: warning
    title: "ROADMAP.md, REQUIREMENTS.md and STATE.md all lag the delivered work by exactly one plan"
    detail: >-
      09-07 is complete (SUMMARY at 5841686f22, all its tests green), but ROADMAP.md still
      carries `- [ ] Phase 9 ... (6/7 plans)` and `- [ ] 09-07-PLAN.md`; REQUIREMENTS.md carries
      CERT-03 as `- [ ]` / "Planned"; STATE.md carries `stopped_at: Completed 09-06-PLAN.md` and
      `completed_plans: 23`. Bookkeeping only — no deliverable is missing. Matches the known
      `phase.complete does not update ROADMAP` behaviour.
    action: "Orchestrator/developer to close the three checkboxes and the STATE counters."
  - id: W-2
    severity: warning
    title: "BLOCKING_RECORDED_STATUS maps ruby and cpp3 to empty tuples — check 4 can never fire for them"
    detail: >-
      Measured: with a synthetically durable anchor, ruby returns NO refusal for status values
      CERTIFIED / BLOCKED / FAILED / expired alike. The empty tuples are deliberate — writing
      ruby's literal token "CERTIFIED" into the module source would trip this phase's own
      verdict-vocabulary sweep. The risk is contained by two `==` pins that turn red the moment
      either precondition changes, so it cannot be reached silently. Disclosed, controlled, and
      not a gap — but the sharpest latent edge in the design.
    action: "Awareness item for future maintainers. No change required now."
  - id: W-3
    severity: info
    title: "Two plan acceptance criteria state -k collection counts that are arithmetically wrong"
    detail: >-
      09-05 Task 2 states 2, collects 3. 09-07 Task 1 states 4, collects 5. Both are substring
      over-collections. Every intended test exists and passes in both cases. Adjudicated below
      as acceptable documented deviations, not gaps.
---

# Phase 9: Coverage Matrix & Portfolio Certification Gate — Verification Report

**Phase Goal:** A technical coverage matrix and a distinct, fail-closed portfolio certification
gate that prepares a recommendation and never records a ruling.

**Verified:** 2026-09-03T12:04:19Z at HEAD `5841686f22` (branch `planning/aa4-d8-milestone`)
**Status:** passed
**Re-verification:** No — initial verification

---

## Method

Goal-backward. Every figure below was obtained by this verifier running the command itself under
`./.venv/Scripts/python.exe`, never by reading a SUMMARY claim. Interpreter binding was respected
throughout (T-1-28). No destructive git command and no repo-wide lint was run (T-1-11). Exactly one
file was written: this one.

Where a gate asserts an **absence**, this verifier did not accept the assertion — it drove the
gate's own detector against a synthetic offender in-process to prove the gate can actually fire,
then confirmed the real surface is clean. An absence gate whose detector was never shown to work is
a gate that cannot fail, and four of this phase's most load-bearing gates are absence gates.

---

## Goal Achievement

### Observable Truths

Merged from the four ROADMAP success criteria (the contract) plus the plans' own `must_haves`
frontmatter. ROADMAP SCs are numbered 1–4 and were verified regardless of plan wording.

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | **SC1** — the matrix reports per-stream coverage and asserts no portfolio-level PASS | VERIFIED | Built over the three real envelopes: top-level keys are exactly `{schema_version, matrix_kind, streams}`; `streams` is keyed only by `aa4/ruby/cpp3`. No portfolio row, column or key exists. Each of the three columns, serialised, mentions no other stream's id. |
| 2 | **SC2** — the certification gate is distinct from every stream's gate and fails closed on incomplete / unreadable / blocked | VERIFIED | Separate module, separate schema, separate namespace. Measured intersection of the 5 `CERTIFICATION_*` codes with the 28 shipped `PORT_*` stream codes is **empty**; no cert code is `PORT_`-prefixed. Real portfolio returns `BLOCKED` with `aa4=CERTIFICATION_STREAM_BLOCKED`, `ruby=…EVIDENCE_INCOMPLETE`, `cpp3=…EVIDENCE_INCOMPLETE`. Fed six garbage shapes, every one returned `BLOCKED` — never a pass, never an exception. |
| 3 | **SC3** — where no ruling was given, the record says so in the `RULING NOT PERFORMED` v1.0 form | VERIFIED | `09-07-SUMMARY.md` carries the heading, the marker on its own line, and the developer's verbatim decline. This verifier ran the phase's own classifier against the file: returns `NOT PERFORMED`. Confirmed as one of the four permissible states; **not** re-ruled, re-verified or questioned. |
| 4 | **SC4** — a test proves the layer cannot write a ruling | VERIFIED | Structural, not policed: `CERTIFICATION_OUTCOMES == frozenset({'BLOCKED','RECOMMENDATION_PREPARED'})`. Swept for `PASS/CERTIFIED/APPROVED/OK/SUCCESS/GRANTED/VERIFIED/ACCEPTED/CLEARED/SIGNED` — **zero** affirmative tokens. Schema enum pins the same two members with bidirectional `if/then` outcome↔refusal coupling. |
| 5 | Matrix recomputes nothing; every cell keyed by `stream_id` with its own `declared_by` provenance | VERIFIED | All **15 cells** (3 streams × 5 keys) checked: each carries its own `stream_id` and `declared_by == MODULE_NAME_BY_STREAM[stream_id]`. No cell acquires a second stream's provenance. |
| 6 | Matrix never raises — malformed or version-drifted envelope returns `None` | VERIFIED | `build_coverage_matrix(None,None,None)` → `None`. Boundary checks are `isinstance`-guarded in a fixed order before any field read. |
| 7 | The three streams' genuine asymmetry survives the matrix | VERIFIED | Measured: AA4 `{pinned:0,resolved:0}` + durable anchor `(True,True)`; Ruby `{2,2}`; CPP3 `{7,7}`, both `(False,False)`. Five-kind identity presence is non-uniform across all three and distinguishable. The asymmetry was not tidied. |
| 8 | No portfolio-verdict token in the matrix's code, schema or structural keys, with a control proving the sweep can fire | VERIFIED | Drove `_contains_a_verdict_token` in-process: fires on `"PORTFOLIO PASS"`, silent on clean text. Real matrix output contains none of `PASS/FAIL/APPROVED/CERTIFIED`. Case-sensitivity is deliberate and documented (lowercase forms are legitimate prose and the Python `pass` keyword); tokens are fragment-assembled to solve the self-inclusion problem. |
| 9 | No matrix value derived by arithmetic or by merging two streams, proven by an AST gate with a pinned exemption map | VERIFIED | Drove `_scan_portfolio_arithmetic` in-process: fires on `a + b` → `{('f','Add'):1}` and `sum(x)` → `{('f','sum'):1}`; correctly silent on `len(x)`. Both real modules scan to `{}`. `_ARITHMETIC_EXEMPTIONS` is genuinely `{}` and asserted by **equality**, not containment. |
| 10 | Gate never raises — malformed / drifted envelope produces a typed refusal | VERIFIED | Six malformed shapes (`None`, `42`, `'x'`, `{}`, `[]`, drifted `9.9.9`) each returned a typed refusal. Drift correctly yields `CERTIFICATION_ENVELOPE_SCHEMA_VERSION_DRIFTED`, distinct from malformation. |
| 11 | Each of the five reason codes has its own dedicated driving test | VERIFIED | Five distinct driving tests present and green: `…refuses_aa4_as_blocked_by_its_own_recorded_status`, `…refuses_ruby_and_cpp3_as_incomplete…`, `…refuses_an_unreadable_stream`, `…refuses_a_malformed_envelope_with_its_own_code`, `…refuses_a_drifted_schema_version_with_its_own_code`. |
| 12 | Certification vocabulary disjoint from all three streams' vocabularies, both directions | VERIFIED | 28 `PORT_` codes vs 5 `CERTIFICATION_` codes, intersection empty. Test surfaces also disjoint: portfolio surface 7 files, stream surface 10, overlap empty. |
| 13 | No Phase 9 plan instructs a bare interpreter; the shipped `PORT_` gate is unwidened | VERIFIED | 7 plans detected (matches `_PHASE_NINE_EXPECTED_PLAN_COUNT`), **115** python invocations scanned, **0** unbound. `_declared_port_codes()` returns exactly **28**. |
| 14 | A prepared, explicitly non-binding recommendation exists and records no ruling, proven by a working detector | VERIFIED | `09-CERTIFICATION-RECOMMENDATION.md` opens `RECOMMENDATION ONLY` with an explicit no-ruling banner. Drove the detector: real text outside the bounded prior-judgements section carries **no** ruling marker; a planted token fires. The exclusion is bounded to 2,286 of 16,857 chars (13.6%) — a citation window, not a blanket disable. |
| 15 | The record is classified continuously into exactly one of four states, and that state is not `DEFECT` | VERIFIED | Classifier returns `NOT PERFORMED`. **Mutation-tested on the real document:** removing the marker → `DEFECT`; removing the reason paragraph after the marker → `DEFECT`. The gate genuinely discriminates. Detected checkpoint-plan count is exactly 1. |

**Score: 15/15 truths verified.**

---

### Required Artifacts

| Artifact | Expected | L1 exists | L2 substantive | L3 wired | L4 data flows | Status |
|---|---|---|---|---|---|---|
| `src/hayes_verify/portfolio_coverage_matrix.py` | CERT-01 reporting module | 238 lines | Real logic, no stubs, no debt markers | Imported by 3 test files + governance gates | Real envelopes → real matrix | VERIFIED |
| `schemas/portfolio_coverage_matrix.schema.json` | Matrix schema, `additionalProperties:false` | 301 lines | Valid Draft 2020-12; root `additionalProperties: false` | Loaded by `_load_matrix_schema` + schema tests | Real matrix validates against it | VERIFIED |
| `src/hayes_verify/portfolio_certification_gate.py` | CERT-02 deciding module | 243 lines | Five ordered checks, real logic | Imported by gate + governance tests | Real envelopes → `BLOCKED` + 3 refusals | VERIFIED |
| `schemas/portfolio_certification_outcome.schema.json` | Gate schema, refusal-only enum | 65 lines | Valid; bidirectional outcome↔refusal `if/then` coupling | Loaded by outcome schema tests | Real gate output validates against it | VERIFIED |
| `tests/test_portfolio_phase_governance.py` | Phase 9 governance surface | 1,175 lines | 25 tests; every absence gate paired with a firing control | Runs on every pytest invocation | Scans real tree | VERIFIED |
| `tests/test_portfolio_certification_gate.py` | CERT-02 behavioural gates | 667 lines | 22 tests incl. 5 driving tests | — | Reads real streams | VERIFIED |
| `tests/test_portfolio_certification_record.py` | CERT-03 four-state gate | 1,063 lines | 18 tests, no skip | Runs continuously per D3-29 | Classifies real SUMMARY | VERIFIED |
| `tests/test_portfolio_coverage_matrix.py` | Matrix behavioural gates | 153 lines | Substantive | — | Real envelopes | VERIFIED |
| `tests/test_portfolio_coverage_matrix_schema.py` | Schema round-trip + negatives | 227 lines | Substantive | — | — | VERIFIED |
| `tests/test_portfolio_certification_outcome_schema.py` | Outcome schema negatives | 128 lines | Substantive | — | — | VERIFIED |
| `tests/test_portfolio_purity.py` | Import-closure pins | 227 lines | Subset + exact-set halves both present | — | — | VERIFIED |
| `09-CERTIFICATION-RECOMMENDATION.md` | Non-binding recommendation | 16,857 chars | 7 sections, every § 1 row command-attributed | Swept by anti-fabrication gate | § 1 figures re-measured (below) | VERIFIED |
| `09-07-SUMMARY.md` | The certification record | Present | `RULING NOT PERFORMED` + verbatim decline | Classified by four-state gate | Classifier → `NOT PERFORMED` | VERIFIED |

No artifact is a stub. No artifact is orphaned. **Zero** `TODO / TBD / FIXME / XXX / HACK /
PLACEHOLDER` markers exist anywhere on the Phase 9 surface — the debt-marker gate is clean.

---

### Key Link Verification

| From | To | Via | Status |
|---|---|---|---|
| `portfolio_coverage_matrix.py` | envelope schema 1.1.0 | `ENVELOPE_SCHEMA_VERSION` pin, checked before every field read | WIRED |
| `portfolio_certification_gate.py` | envelope schema 1.1.0 | same pin, cross-checked against adapters' own constants | WIRED |
| `test_portfolio_purity.py` | `test_aa4_launcher_purity.py` | verbatim import of `ALLOWED_IMPORTS/assert_pure/import_closure` | WIRED |
| `test_portfolio_phase_governance.py` | `test_d8_closure_interpreter_binding.py` | imports `Invocation/_python_invocations` — imported, never copied | WIRED |
| `test_portfolio_phase_governance.py` | `test_stream_phase_governance.py` | read-only import of `_declared_port_codes/_phase_test_surface` | WIRED |
| `test_portfolio_certification_gate.py` | `stream_identity_authority.py` | consumes `evaluate_claim`, not a reimplementation | WIRED |
| `test_portfolio_certification_record.py` | `09-07-SUMMARY.md` | `_summary_state` four-state classification, bounded at next `##` | WIRED |
| `test_portfolio_certification_record.py` | `09-CERTIFICATION-RECOMMENDATION.md` | ruling-marker sweep, bounded to exclude § 3 only | WIRED |

**Import closure (both modules):** measured exactly `{__future__, typing}` — the strong "exactly"
form, not merely the `assert_pure` subset half. Both halves ship together.

---

### Data-Flow Trace (Level 4)

The decisive check against hollow wiring. Ran the real reader → both modules → both schemas.

| Artifact | Data source | Produces real data | Status |
|---|---|---|---|
| `build_coverage_matrix` | `read_all_streams()` over committed git objects | Yes — three distinct, asymmetric columns; real citation counts 0/2/7 | FLOWING |
| `evaluate_portfolio_certification` | same three envelopes | Yes — `BLOCKED` with three per-stream refusal codes, each traceable to a named check | FLOWING |
| Both schemas | the real outputs above | Yes — both real outputs validate against their own schemas | FLOWING |

No hardcoded empty return, no static fallback, no disconnected prop. The gate's `BLOCKED` is
derived from actual measured stream state, not a constant.

---

### Behavioural Spot-Checks

| Behavior | Result | Status |
|---|---|---|
| Full suite | `1162 passed, 0 failed, 0 skipped` in 534.27s | PASS |
| Phase 9's 7 test files | `112 passed` in 63.27s | PASS |
| Certification record gate | `18 passed`, no skip | PASS |
| Refusal-only vocabulary | 2 members, 0 affirmative tokens | PASS |
| Fail-closed on garbage | 6/6 shapes → `BLOCKED` | PASS |
| Never-raises contract | 0 exceptions across all probes | PASS |
| Arithmetic AST gate fires | fires on `a+b` and `sum()`, silent on `len()` | PASS |
| Verdict sweep fires | fires on planted token, real surface clean | PASS |
| Anti-fabrication sweep fires | fires on planted token, real doc clean | PASS |
| Four-state classifier discriminates | real → `NOT PERFORMED`; 2 mutations → `DEFECT` | PASS |
| Interpreter binding | 115 invocations, 0 bare | PASS |
| `PORT_` gate unwidened | exactly 28 codes | PASS |

**Independent arithmetic cross-check:** 09-01-SUMMARY records a pre-phase baseline of 1050. This
verifier measured 112 Phase 9 tests. 1050 + 112 = **1162** — exactly the full-suite figure measured
independently. The claimed headline number reconciles.

---

### Re-measured SUMMARY Claims

Every § 1 row of `09-CERTIFICATION-RECOMMENDATION.md` was re-run by this verifier. **All matched
byte-for-byte.**

| Claim | Verifier measurement | Match |
|---|---|---|
| Full suite `1162 passed, 0 failed, 0 skipped` | `1162 passed` in 534.27s | YES |
| Gate outcome `BLOCKED` + 3 refusal codes | identical | YES |
| AA4 `RESOLVED, expired, (True, True)` | identical | YES |
| Ruby `RESOLVED, CERTIFIED, (False, False)` | identical | YES |
| CPP3 `RESOLVED, COMPLETE, (False, False)` | identical | YES |
| AA4 citations `{0,0}` + identity map | identical | YES |
| Ruby citations `{2,2}` + identity map | identical | YES |
| CPP3 citations `{7,7}` + identity map | identical | YES |
| `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0 | exits 0, clean | YES |
| Modified tracked paths `7` | 7 | YES |
| Untracked paths `249` | 249 at start | YES |
| `09-07-SUMMARY.md`: record gate `18 passed`, no skip | identical | YES |
| `09-07-SUMMARY.md`: classification `NOT PERFORMED` | identical | YES |

---

### Requirements Coverage

| Requirement | Description | Status | Evidence |
|---|---|---|---|
| CERT-01 | Coverage matrix reports per-stream coverage without asserting a portfolio-level PASS | SATISFIED | Truths 1, 5–9 |
| CERT-02 | Gate distinct from every stream's gate; fails closed on incomplete / unreadable / blocked | SATISFIED | Truths 2, 10–12 |
| CERT-03 | Layer prepares a recommendation, never records a ruling; where no ruling given, the record says so | SATISFIED | Truths 3, 4, 14, 15 |

No orphaned requirements: REQUIREMENTS.md maps only CERT-01..03 to Phase 9, and all three are
claimed by plans and delivered.

**Note:** REQUIREMENTS.md's own checkbox for CERT-03 still reads `- [ ]` / "Planned". That is stale
bookkeeping (W-1), not a missing deliverable — the substance is present and verified.

---

## The Three Carried Items — Adjudicated

### 1. Plan 09-05 shipped one acceptance criterion documented as not-satisfied

**Adjudication: ACCEPTABLE DOCUMENTED DEVIATION — not a gap.**

Measured: `-k "disjoint or another_streams_authority"` collects **3**, all passing; the criterion
states 2. The cause is a substring collision — "disjointness" contains "disjoint" — so the filter
matches both mandated test names plus the third clause's test.

The decisive point is the **direction** of the mismatch. This is an over-collection, not an
under-collection. Both tests that plan 09-05's threat-model row T-9-p cites *by exact name* exist
and pass:

- `test_the_certification_vocabulary_is_disjoint_from_every_streams_vocabulary`
- `test_the_disjointness_check_fires_on_a_deliberately_colliding_code`

Nothing is missing. The only defect is arithmetic in the criterion's own expected count. Renaming
either test to satisfy the count would have broken the T-9-p citation, and CLAUDE.md's threat-model
rule makes a named enforcing check more load-bearing than a literal `-k` tally. The executor chose
correctly, and recorded what actually is rather than forcing the number. That is the behaviour this
repository's rules ask for.

### 2. Plan 09-07 Task 1's `-k` criterion states 4; measured 5

**Adjudication: NO COVERAGE GAP. Same class as item 1.**

Measured: the filter collects **5**. The fifth is `test_the_re_presentation_needles_each_fire`, a
pre-existing plan-09-06 test that `needles_each_fire` also matches. All four intended tests are
present, collected and passing:

1. `test_the_approval_needles_each_fire`
2. `test_the_checkpoint_plan_detector_ignores_a_prose_mention_and_finds_the_real_plan`
3. `test_phase_contains_at_least_one_checkpoint_plan`
4. `test_a_defect_in_a_later_plan_is_caught_even_when_an_earlier_plan_has_no_summary`

Again an over-collection. Confirmed there is nothing hiding behind the count: the whole file is
18 passed / 0 skipped, and the four-state classifier that these tests guard was independently
mutation-tested by this verifier and shown to discriminate correctly.

Both items 1 and 2 are recorded as W-3 (info): two plan criteria contain wrong expected counts. The
right fix is to correct the criteria text, never the test names.

### 3. The one-off `test_the_counts_and_negative_invariants_are_transcribed_intact` failure

**Adjudication: THE ATTRIBUTION HOLDS, and this verifier can strengthen it with a mechanism.**

The documented attribution is the D7-02 exposure — the Ruby stream's commit reachable from no ref,
dependent on sibling worktree `C:/temp/hayes-rb0-benchmark`. Verified directly:

- Ruby pinned commit `01954bdfa3…` — `git for-each-ref --contains` returns **nothing**. Unreachable
  from every ref.
- CPP3 pinned commit `b51c050f63…` — likewise unreachable, **and it is exactly the detached HEAD of
  the `hayes-rb0-benchmark` worktree** (confirmed in `git worktree list`).
- Ruby's commit is an **ancestor** of `b51c050f63`.

So that one worktree's detached HEAD is the sole reachability root keeping *both* streams' evidence
alive in the shared object store. That is a precise, load-bearing dependency, not a hand-wave.

Mechanism: `StreamObjectSnapshotProvider` shells out to `git cat-file` via `subprocess.run` on
every call with **no caching**, so it is fully exposed to transient object-store state. 09-03-SUMMARY
records that one flake occurred during a run with concurrent `git add`/`git commit` in the same tree
— exactly the operation that can trigger an auto-repack, and a `cat-file` racing a repack of
loose objects is the known failure shape. The observed symptom, a `KeyError` on a
`transcribed_records` artifact path, is what an unresolved read would produce downstream.

**Competing hypothesis ruled out.** The fixed-`--basetemp` collision hazard cannot explain this one:
`tests/test_stream_adapter_ruby.py` contains no `tmp_path`, no `TemporaryDirectory` and no
`mkdtemp` usage at all, so it has no temp-directory surface to collide on.

**Non-recurrence confirmed independently.** This verifier's own full-suite run at HEAD produced
1162 passed / 0 failed, with zero failures for that test. Combined with the six prior clean runs,
the flake has not recurred.

The attribution is sound. The condition is real, disclosed in § 4 of the recommendation and in
STATE.md, was genuinely presented to the developer as D7-02 and terminally declined. Not a Phase 9
defect — and Phase 9's gate reports it correctly as `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE`,
which is the gate working.

---

## Disconfirmation Pass

Run deliberately after the verification passed, to counter confirmation bias. Three findings:

**A partially-met item.** `BLOCKING_RECORDED_STATUS` maps `ruby` and `cpp3` to empty tuples, so the
gate's check 4 (the stream's own recorded status) is structurally unable to fire for two of the
three streams. Measured directly: given a synthetically durable anchor, ruby produces **no refusal**
whether its status reads `CERTIFIED`, `BLOCKED`, `FAILED` or `expired`. Today this is masked because
check 5 refuses both streams on anchor durability anyway.

Chesterton's Fence applied before flagging: the emptiness is deliberate and documented. Ruby's
literal status token is `CERTIFIED`, which is one of the four verdict tokens this phase's own sweep
forbids in module source — so the table *cannot* spell it without the module failing its own gate.
The containment is real: `test_the_measured_recorded_status_tokens_are_the_ones_the_streams_declare`
pins the exact triple by `==`, and `test_the_measured_anchor_durability_of_the_three_streams_is_pinned`
pins the durability pairs by `==`. Either precondition changing turns a test red first. Recorded as
**W-2 (warning)**, not a gap — but a future maintainer should know this edge exists.

**A test that could pass without testing its stated behaviour — searched for, not found.** This was
the most likely place for a hollow gate, so every absence gate was driven against a synthetic
offender in-process rather than trusted. All four fired correctly (verdict sweep, arithmetic AST
gate, anti-fabrication sweep, four-state classifier). The phase's own discipline of pairing every
absence sweep with a named non-vacuity control is real and enforced, not decorative.

**An uncovered error path — searched for, not found in the phase's own surface.** Both modules'
never-raise contracts were probed with six malformed shapes each; every path returned a typed
refusal. The genuinely uncovered paths are the two *disclosed* fixture-only arms
(`RECOMMENDATION_PREPARED` and `CERTIFICATION_STREAM_UNREADABLE`), which are unreachable on real
data today. Both are proven capable of firing by fixture, and both are disclosed in the module
docstring and § 4 of the recommendation rather than narrated away. That is correct handling.

---

## Anti-Patterns Found

| File | Pattern | Severity | Impact |
|---|---|---|---|
| — | none | — | Zero debt markers, zero stubs, zero orphaned artifacts across the entire Phase 9 surface |

Phase surface isolation confirmed: `git diff --name-only` across all 27 Phase 9 commits touched
**no** file under `.planning/phases/06-*`, `07-*`, `08-*`, and neither
`tests/test_d8_closure_checkpoint_d4_15.py` nor `_d5_13.py`. The copy-and-scope convention was
honoured; no prior phase's gate was widened.

---

## Human Verification Required

**None.**

CERT-03's blocking checkpoint was genuinely held on 2026-09-03 and produced a terminal outcome: the
developer declined to rule, and the decline is recorded verbatim under
`## Checkpoint — Phase 9 portfolio certification` as `RULING NOT PERFORMED` with the stated reason.

Per this repository's own D3-29/D4-15 semantics, **a decline is terminal, not pending** — it closes
ROADMAP criterion 3 exactly as an affirmative ruling would. This verifier confirmed only that the
record exists in one of the four permissible states (`NOT PERFORMED`) and that the classifier
genuinely discriminates. It did not re-rule, re-verify, question or "confirm" the ruling itself, per
CLAUDE.md § Never re-open a genuinely-performed checkpoint.

The absence of an affirmative ruling is **not** reported as an unmet criterion.

---

## Gaps Summary

**No gaps.** All 15 must-haves verified against the codebase, not against SUMMARY claims.

The phase goal — *"a technical coverage matrix and a distinct, fail-closed portfolio certification
gate that prepares a recommendation and never records a ruling"* — is achieved in all four of its
clauses:

- **technical coverage matrix** — exists, pure, reports five dimensions per stream, preserves the
  three streams' real asymmetry, and contains no portfolio-level anything.
- **distinct** — separate module, separate schema, disjoint reason namespace, disjoint test surface,
  all measured rather than asserted.
- **fail-closed** — every malformed, drifted, unreadable, blocked or incomplete input produces
  `BLOCKED`. Six garbage shapes, six refusals. No partial credit path exists.
- **prepares a recommendation and never records a ruling** — this is the strongest part of the
  phase. It is not policed by a test that could be bypassed; it is a **property of the type**. There
  is no affirmative member in the outcome vocabulary for any consumer, present or future, to write.
  The best value the gate can hold is *"a recommendation is prepared; no ruling has been performed."*

Three warnings are recorded in the frontmatter. W-1 (stale ROADMAP/REQUIREMENTS/STATE bookkeeping)
is the only one requiring action, and it is clerical. W-2 and W-3 are awareness items.

---

## Verifier Compliance

- Interpreter: `./.venv/Scripts/python.exe` exclusively. Bare `python` never invoked.
- pytest: never more than one process at a time; three runs total, strictly sequential.
- Destructive git (`clean`/`reset`/`stash`/`checkout --`): never invoked.
- `ruff check --fix` / repo-wide `ruff check`: never invoked.
- Files written: exactly one — this file. No source, test, schema or other planning document
  altered; nothing under `.planning/phases/06-*`, `07-*`, `08-*` touched.
- No live run, evidence acquisition, result persistence, GitHub App use, workflow dispatch, push,
  merge or binding activation was attempted. All verification was by fixture test, code inspection,
  read-only git query, and in-process execution of already-shipped pure functions.
- Worktree at completion: **7 modified tracked paths** (unchanged). Untracked moved 249 → 250; the
  single addition is `09-REVIEW.md`, written by the concurrently-running code-reviewer, not by this
  verifier. This file will make 251.

---

_Verified: 2026-09-03T12:04:19Z at HEAD 5841686f22_
_Verifier: Claude (gsd-verifier)_
