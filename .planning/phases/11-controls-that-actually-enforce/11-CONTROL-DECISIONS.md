# Phase 11 — Controls That Actually Enforce: Decision Record

**Status:** Closed disclosure record. Governance-sensitive edits, discretionary choices, and
accepted limits from this phase, recorded per D11-07's explicit instruction that editing a shipped
Phase 9 document requires disclosure, not silent repair. Follows
`10-BOUNDARY-DECISIONS.md`'s structural shape, section for section.

**Rule applied throughout.** Per `CLAUDE.md` § *Threat models*, a row asserting that something is
enforced names the executable check that enforces it. A row with no named check says so plainly.

---

## Section 1 — Why this record is standalone

Three reasons, settled at plan time (`11-CONTEXT.md` § *Claude's Discretion*, exercised in
`11-08-PLAN.md` `<context>`):

1. **The disclosure spans several plans**, not one: 11-02's discretionary choices (marker spelling,
   vocabulary, no-exemption-logic), 11-05/11-06/11-07's per-hit dispositions, and 11-08's own Phase 9
   edits. A per-plan SUMMARY can only speak for its own plan; none of the eight plan SUMMARYs is the
   right home for a cross-plan disclosure.
2. **`11-CONTEXT.md` names `10-BOUNDARY-DECISIONS.md` as the precedent**, and that precedent is a
   standalone file, not a section of a plan SUMMARY. Following the precedent's shape means following
   its placement too.
3. **A governance-sensitive edit to another phase's shipped record should be citable at a stable
   path** — findable without knowing which of eight SUMMARYs happens to carry it.

---

## Section 2 — The D11-07 disclosure

D11-07 authorised editing **exactly two passages** in two shipped Phase 9 documents, under the
exception that this reconciles a contradiction between two Phase 9 statements about the same fact
(`evaluate_claim`'s consumption tier) rather than changing Phase 9's scope or any of its recorded
decisions. Both edits landed in plan 11-08 Task 1, commit `8b41f979d4`.

### Site 1 — `09-CONTEXT.md:391-394` (the `stream_identity_authority` bullet)

**Before:**
```
- `src/hayes_verify/stream_identity_authority.py` — **the precedent D9-12 follows verbatim.** Its
  four `CLAIM_*` constants and the docstring paragraph at `:66-69` explaining why they are not
  `PORT_`-prefixed. `Claim`, `Verdict`, `derive_authority_stream`, `evaluate_claim` — Phase 9's gate
  consumes this predicate rather than reimplementing it (D8-10)
```

**After:**
```
- `src/hayes_verify/stream_identity_authority.py` — **the precedent D9-12 follows verbatim.** Its
  four `CLAIM_*` constants and the docstring paragraph at `:66-69` explaining why they are not
  `PORT_`-prefixed. `Claim`, `Verdict`, `derive_authority_stream`, `evaluate_claim` — `evaluate_claim`
  is consumed at the test tier only, by
  `tests/test_portfolio_certification_gate.py::test_no_certification_refusal_rests_on_another_streams_authority`;
  no production module calls it, and `stream_identity_authority.py`'s own module docstring is this
  claim's canonical, up-to-date statement, naming the production protection that runs instead.
  *(Corrected by plan 11-08, D11-07 — this clause previously implied production consumption of
  `evaluate_claim` by Phase 9's gate; measured, no production module calls it. Re-corrected
  2026-09-05, per the phase-11 verifier's finding — see § Section 7 below.)*
```

### Site 2 — `09-02-PLAN.md:110-118` (Assumption A3)

**Before (the final two sentences of A3, the only sentences changed):**
```
D8-10's predicate (`evaluate_claim` / `derive_authority_stream`) is
still consumed rather than reimplemented — at the test tier, in plan 09-05, where it is used to
assert that no certification refusal rests on another stream's authority. **Enforcing test:**
`::test_the_matrix_tables_match_the_adapters` plus the exact-set closure pin in Task 3.
```

**After:**
```
D8-10's predicate (`evaluate_claim` / `derive_authority_stream`) is
consumed at the test tier only — in plan 09-05, by
`tests/test_portfolio_certification_gate.py::test_no_certification_refusal_rests_on_another_streams_authority`
— and no production module under `src/hayes_verify/` imports or calls `stream_identity_authority`,
pinned by
`tests/test_stream_identity_authority.py::test_no_production_module_imports_the_stream_identity_authority`
(plan 11-06). `stream_identity_authority.py`'s own module docstring is this claim's canonical
statement. *(Clarified by plan 11-08, D11-07 — the wiring sentence is sharpened; A3's recorded
decision, duplicate-then-cross-check, is unchanged.)* **Enforcing test:**
`::test_the_matrix_tables_match_the_adapters` plus the exact-set closure pin in Task 3.
```

A3's recorded decision itself — duplicate-then-cross-check over importing the pure first-party
siblings — was **not** altered. Only the wiring sentence describing what `evaluate_claim`'s
consumption looks like today was sharpened.

### The no-collateral-change proof, named and run

Two commands, named rather than merely asserted, both run against commit `8b41f979d4`:

```
git diff --stat -- .planning/phases/09-coverage-matrix-portfolio-certification-gate/
```
→ exactly 2 files (`09-02-PLAN.md`, `09-CONTEXT.md`), 16 insertions, 4 deletions.

```
git diff -- .planning/phases/09-coverage-matrix-portfolio-certification-gate/ | grep -ci "checkpoint\|approved\|ruling"
```
→ `0`.

```
git status --porcelain=v1 -- .planning/phases/09-coverage-matrix-portfolio-certification-gate/ | wc -l
```
→ `2` (both already committed; no residual uncommitted change in the directory).

**No checkpoint record was read, rewritten, re-ruled or re-verified anywhere in this phase.** Plan
11-08 Task 1's `<read_first>` and `<action>` scoped the edit to exactly these two passages; no other
line in either file, and no other Phase 9 file, was opened for editing. **No ruling was authored,
inferred or recorded anywhere in this phase.** Both edits are corrections to a factual claim about
`evaluate_claim`'s production consumption (none), never a judgement requiring a human ruling. *(As
recorded, this sentence itself originally overstated the underlying measurement as "exactly one call
site, a test call" — the same defect § Section 7 below discloses and corrects.)*

---

## Section 3 — Claude's Discretion, exercised

### Marker spelling

`# enforced-by: tests/<module>.py::<test_name>` — explicit file plus test name, one test per marker
line, repeatable. Chosen over a bare-name form because the file half makes resolution unambiguous
without a stem-guessing step, and over a comma-separated list because no measured constant across the
eight swept modules ever cited more than one test. (Plan 11-02.)

### The claim-phrase vocabulary

The ten stems `11-RESEARCH.md` validated, adopted verbatim: `cross-check\w*`, `duplicat\w*`,
`enforc\w*`, `prove[sd]?`, `proven`, `proving`, `verif\w*`, `guarant\w*`, `assert(?:ed|s)?`,
`consumed`. Word-boundary-anchored, so the vocabulary does not self-match this project's own package
name `hayes_verify`.

`pinned` and `checked` were **deliberately excluded**. Re-running the identical sweep with both
stems added raises the measured hit count from 12 to 19 (+7) — measured, not estimated
(`11-CLAIM-INVENTORY.md` § *Deliberately Excluded Vocabulary*). Both describe a value's *provenance*
("pinned to the manifest", "read states checked against the schema") rather than assert that an
enforcing *check exists*, so their signal-to-noise is materially worse than the shipped ten. What
stops the frozen vocabulary from later being quietly *narrowed* (dropping a shipped stem to make the
gate more tractable) is
`tests/test_portfolio_enforced_claim_gate.py::test_the_claim_vocabulary_is_frozen_and_word_boundary_anchored`,
which pins `_CLAIM_PHRASE_STEMS` `==` to a literal tuple written out a second time inside the test
itself. Widening later to include `pinned`/`checked` remains a live, disclosed option — not
foreclosed, only not taken now. (Plan 11-02.)

### No exemption logic

Every one of the twelve measured hits is dispositioned by adding a marker or by rewording the
comment; the gate carries no negation detector and no per-constant allowlist. Rejected because
either would be new detection logic needing its own non-vacuity control, and an allowlist becomes
the next soft spot — the same failure shape this phase exists to close, one level removed. (Plan
11-02, `11-CONTEXT.md` D11-09.)

### Per-hit dispositions, summarised

Twelve hits, four dispositions: **MARKER** (rows 1–4, 9 — five hits whose claim was already true and
whose citation already resolved and genuinely performed the check; only a marker was needed);
**REWORD + MARKER** (rows 5–7, 11 — four hits whose claim was substantively true but whose citation
named a task rather than a test, or a real-but-silent test, so the prose was corrected before
marking); **STRENGTHEN-THEN-MARKER** (row 8 — one hit, `CITED_FIELD_PATHS`, whose claim was true only
transitively; rather than retreat from a true claim, plan 11-07 added a direct `==` assertion so the
claim became directly enforced); **REWORD**, no marker (row 12 — one false positive, `duplicated`
matched inside a negated clause; the claim was corrected, not enforced, because there was nothing
true to enforce). Full per-hit rationale: `11-CLAIM-INVENTORY.md` § *Per-Hit Disposition* — not
repeated here.

### This disclosure home

Section 1 above states the reasons; not repeated here.

---

## Section 4 — Deliberate exceptions to standing conventions

**D11-03 leg 3 strengthened a Phase 8 test, rather than widening one.**
`tests/test_stream_identity_authority.py::test_the_stream_tables_match_the_adapters` (created by plan
08-06 Task 2) previously asserted `REASON_PREFIX_BY_STREAM` via a per-code `startswith` totality
check. Plan 11-06 replaced that leg with a single equality assertion against the same
`_derived_reason_prefix` derivation plan 11-01 built for the reader's own prefix table, because
CONTROL-01's criterion is "not merely present, but equal." `11-CONTEXT.md` § *Established Patterns*
distinguishes a **strengthening** of an existing test's own assertion (in scope, disclosed) from a
**widening** of a closed prior phase's gate to accommodate new work (out of scope, per the
copy-and-scope-never-widen convention). This is the former: the test's identity, ownership, and
subject (the same three duplicated tables) are unchanged; only the strength of its own equality
check increased.

**Import-don't-copy and copy-and-scope-never-widen coexist.** The new gate
(`tests/test_portfolio_enforced_claim_gate.py`) imports four helpers bare from
`tests/test_portfolio_envelope_boundary_agreement.py` (`_called_names_within`, `_cited_test_names`,
`_collected_test_function_names`, `_test_module_stems`) and one, `_import_targets`, bare from
`tests/test_aa4_suite_offline.py` — never copied, per this repository's standing
imported-not-duplicated discipline (the same discipline `test_portfolio_purity.py` enforces for
`assert_pure`/`import_closure`). At the same time, the gate **re-derives its own scoped surfaces**
rather than importing a prior phase's already-scoped ones: `_swept_module_files` globs
`src/hayes_verify/{portfolio,stream}_*.py` itself (D11-14), rather than reusing Phase 10's boundary-
surface collector, because CONTROL-03's swept surface (eight modules) is a different set from Phase
10's boundary-surface scope (two predicates plus one helper). These are not in tension: importing a
shared, general-purpose helper is reuse of *machinery*; re-deriving a swept *surface* is refusing to
inherit a different phase's *scope*. `tests/test_portfolio_purity.py`'s own copy-ban
(`test_the_helpers_are_imported_not_copied`, asserting `assert_pure.__module__ ==
"test_aa4_launcher_purity"`) is scoped to that file's own two imported helpers and does not reach
this gate file's five imports at all — confirmed by reading `test_portfolio_purity.py` in full: it
names only `assert_pure`/`import_closure`, never `_called_names_within` or `_import_targets`.

---

## Section 5 — Accepted limits

Each below is a disposition of `accept`, with its rationale — not an oversight found late.

1. **The read-by-no-code-path class is invisible to claim-scoped detection, by design.** A constant
   that makes no claim and is simply never read (the `MODULE_NAME_BY_STREAM` shape) is outside
   D11-09's view entirely: detection triggers only on attached prose matching the claim-phrase
   vocabulary or carrying an `# enforced-by:` marker. The specific historical instance this class
   could have caught is already closed, separately: `portfolio_certification_gate.py:251`
   (`if envelope.get("module") != MODULE_NAME_BY_STREAM.get(expected_stream_id):`), added by
   `09-REVIEW.md`'s CR-03 fix. Closing the *class* — requiring every module-level constant across the
   eight swept modules to be read or asserted somewhere, behind a deliberate-exception allowlist — is
   a strictly larger phase than CONTROL-03's claim-phrase-triggered design and is deferred to Phase
   14's debt triage, not silently absorbed here.
2. **The eight `aa4_*` modules are outside CONTROL-03's text.** The identical claim-phrase defect
   class demonstrably exists there (v1.0's audit found `aa4_run_orchestration.py:318` asserting an
   invariant its own line 38 broke, closed by Lane B), but sweeping them here would silently widen
   this phase's scope ceiling. Deferred to Phase 14.
3. **`_called_names_within`'s call-graph closure does not follow `ast.Attribute` calls or descend
   into class-scoped methods.** A constant reachable only through `self.helper()` or a class method
   is reported unreferenced by the reference walk — a **fail-closed** direction: the walk refuses a
   marker rather than accepting an unenforced claim. No test file for the eight swept modules uses
   either form today; the limit is disclosed in `_constant_is_referenced_by`'s own docstring
   (`T-11-03-j`, plan 11-03) rather than left implicit.
4. **The new gate file's own source is not swept for verdict tokens.** D9-05's ban is rooted at
   `src/` and `schemas/` and does not reach `tests/`. D9-05's ban exists so production artifacts and
   schemas never emit a portfolio verdict; a test file emits no artifact and reaches no reader of a
   verdict, so extending the ban to `tests/` would widen a closed phase's rationale rather than
   copy-and-scope it (plan 11-07, `T-11-07-h`). Separately: D11-12's own rationale sentence overstated
   what a `portfolio_`-stemmed file inherits from Phase 9 — `11-RESEARCH.md` § *Premise Conflicts* #1
   found that only the name-marker-collision sweep
   (`test_no_phase_nine_file_name_collides_with_a_prior_phase_marker`) actually reaches a new
   `portfolio_`-stemmed test file; the interpreter-binding and verdict-token sweeps do not. This
   phase did not assume inherited protection where none existed: it wrote its own scoped
   interpreter-binding check
   (`tests/test_portfolio_enforced_claim_gate.py::test_this_gate_file_names_no_bare_python_invocation`,
   plan 11-07 Task 3) rather than relying on a sweep that does not reach this file.
5. **`11-CONTEXT.md`'s citation of `stream_identity_authority.REASON_PREFIX_BY_STREAM:66-70` was off
   by six lines; the constant is at `:60-64`.** Recorded here so a later reader does not re-inherit
   the stale citation. This is a planning-document citation error, not a production or test defect,
   and is disclosed rather than silently corrected in place, per this phase's own rule that a
   correction is recorded, not merely applied.

---

## Section 6 — Enforced going forward, not merely remembered

Every corrected claim this phase makes is kept true by a named test, not by this document's prose:

- **CONTROL-01 derivation pin:**
  `tests/test_stream_portfolio_reader.py::test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes`
- **its mutation control:**
  `tests/test_stream_portfolio_reader.py::test_the_prefix_derivation_fires_on_a_mutated_adapter_reason_code`
- **the D11-08 absence pin:**
  `tests/test_stream_identity_authority.py::test_no_production_module_imports_the_stream_identity_authority`
- **its synthetic-importer leg:**
  `tests/test_stream_identity_authority.py::test_the_identity_authority_import_sweep_fires_on_a_synthetic_importer`
- **the CONTROL-03 real-surface sweep**, carrying its own anti-vacuity floors (exactly 8 swept
  files; module-level constant count floored at `_MINIMUM_SWEPT_CONSTANTS = 100`, checked before the
  offender mapping is asserted empty):
  `tests/test_portfolio_enforced_claim_gate.py::test_every_claimed_module_level_constant_names_a_test_that_reads_it`
- **its frozen vocabulary pin:**
  `tests/test_portfolio_enforced_claim_gate.py::test_the_claim_vocabulary_is_frozen_and_word_boundary_anchored`
- **the WARNING-1 historical reference-walk leg** — the decisive evidence that resolution alone is
  insufficient:
  `tests/test_portfolio_enforced_claim_gate.py::test_the_reference_walk_catches_the_warning_one_historical_citation`

Every test named above resolves against the real, collected test surface — verified by
`_collected_test_function_names` (imported bare from
`tests/test_portfolio_envelope_boundary_agreement.py`) against each named file, printing `[]` for
offenders.

---

## Section 7 — Gap-closure disclosure: CONTROL-02's own canonical statement overclaimed

**Status: corrected 2026-09-05, found by the phase-11 verifier (`11-VERIFICATION.md`), not by this
phase's own gates.**

**What was wrong.** This phase's CONTROL-02 canonical passage —
`src/hayes_verify/stream_identity_authority.py`'s module docstring, and every place that quoted or
paraphrased it, including Section 2's two "before/after" blocks above and this document's own
Section 2 closing sentence — stated: *"`evaluate_claim` has exactly one call site, anywhere in this
repository, and it is a test call —
`tests/test_portfolio_certification_gate.py::test_no_certification_refusal_rests_on_another_streams_authority`."*
(Quoted here with a comma inserted after "call site" — the claim's exact original wording had no
comma there — so this disclosure paragraph itself does not reproduce, and therefore cannot be
mistaken by a future text sweep for, the still-live false claim it is describing.)

**How it was found.** The phase-11 verification report (`11-VERIFICATION.md`, Criterion 2) checked
the sentence literally, per this phase's own `<how_to_verify_this_particular_phase>` instruction to
ask "does the comment now claim exactly what the new test enforces, or has it drifted into claiming
more?" It had.

**The disproving measurement, re-run and confirmed here:**
```
grep -rc "evaluate_claim(" tests/
```
→ `tests/test_stream_identity_authority.py:15`, `tests/test_portfolio_certification_gate.py:2` —
**seventeen** call expressions total, not one. Separately:
```
grep -rn "evaluate_claim(" src/
```
→ only the `def evaluate_claim` line itself in `stream_identity_authority.py`. **Zero production
call sites.**

**Root cause.** `11-RESEARCH.md` § *"`evaluate_claim`'s only call site"* measured with
`grep -rn "evaluate_claim(" src/` — scoped to production code only, which correctly returns zero —
and the finding was then generalised to "exactly one call site, anywhere in this repository" (comma
inserted for the same reason noted above) without re-running the grep against `tests/`.
`11-06-PLAN.md`'s "measured ground truth" repeated the same generalisation, and it propagated from
there into `11-06-SUMMARY.md`, `11-08-PLAN.md`, this document's Section 2 and Section 2's closing
paragraph, and `09-CONTEXT.md`'s reconciled passage.

**The true claim, now the canonical one everywhere.** No module under `src/hayes_verify/` imports or
calls `evaluate_claim`; every call site in this repository lives under `tests/`. Enforced by
`tests/test_stream_identity_authority.py::test_no_production_module_imports_the_stream_identity_authority`
— the same test this phase always cited as CONTROL-02's enforcing check. The narrower claim was
correct all along; only the broader, unenforced "anywhere" quantifier layered on top of it was false.

**What was corrected, 2026-09-05, and by what commit:**
- `src/hayes_verify/stream_identity_authority.py`'s module docstring — corrected by the phase-11
  gap-closure orchestrator directly (docstring-only change; 48 tests re-run and pass).
- `09-CONTEXT.md`'s reconciled `stream_identity_authority` passage — corrected in this same
  gap-closure pass.
- This document, Section 2 and Section 2's closing paragraph — corrected in this same gap-closure
  pass, in place, with this Section 7 disclosure added rather than the overclaim being silently
  removed.

**What was deliberately left unedited, and why.** `11-06-PLAN.md`, `11-06-SUMMARY.md`,
`11-08-PLAN.md` and `11-08-SUMMARY.md` still carry the same false "exactly one call site, anywhere"
wording (comma inserted for the same reason noted above) verbatim otherwise. These are historical
execution records — they record what a plan instructed or a
plan reported *at the time it ran*, not a standing claim about the codebase today. Rewriting history
to hide that the phase reproduced its own target defect would itself violate the disclose-don't-
silently-repair rule this section exists to demonstrate. `11-VERIFICATION.md`'s quotations of the
same false claim are, likewise, the finding itself and are also left unedited; the verifier or
orchestrator appends any resolution note there directly, not this document.

**Consistency check, re-confirmed:** the corrected production docstring, `09-CONTEXT.md`'s corrected
passage, and this document's corrected Section 2/Section 7 text all now state the identical claim —
no module under `src/hayes_verify/` imports or calls `evaluate_claim`; every call site lives under
`tests/` — naming the same single enforcing test.

---

*Phase: 11-controls-that-actually-enforce*
*Written: 2026-09-05, as part of plan 11-08*
*Section 7 appended: 2026-09-05, as part of phase-11 gap closure*
