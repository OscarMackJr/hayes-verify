# Phase 11: Controls That Actually Enforce - Research

**Researched:** 2026-09-04
**Domain:** Static-analysis governance gates (Python `ast`-based test-tier tooling) over a fixed
eight-module production surface; no new runtime capability, no new external dependency.
**Confidence:** HIGH (every claim below is either `[VERIFIED: read against the live tree]` via
direct file read, grep, AST inspection, or a real pytest run, or explicitly marked `[ASSUMED]`
where verification was not exhaustive.)

## Summary

This phase has no new library to select, no new architecture tier to design, and no new external
package to vet — its entire "stack" is the Python 3.12 stdlib `ast`/`re`/`pathlib` modules and
pytest 8.4.2, both already in use for exactly this purpose throughout `tests/`. The real research
task was to verify CONTEXT.md's factual premises against the live tree and hand the planner the
raw, quoted, file:line-cited material its decisions (D11-01..D11-14) presuppose.

Every canonical-refs citation in 11-CONTEXT.md was checked. Almost all resolve exactly; two do not
(see `## Premise Conflicts`). The reusable machinery D11-10 names (`_called_names_within`, the
10-08 citation resolver) is real, has the shape CONTEXT.md describes, and — critically — this
repository's test files already import from each other by bare module name as a working, repeated
convention (11 confirmed cross-file imports across 8 files), so D11-10's new gate can *import*
these helpers rather than re-derive them, and `test_portfolio_purity.py:39-50`'s copy-ban does not
reach a new file (it is a self-scoped check of that one file's own source).

The retrofit blast radius (CONTEXT.md's most plan-shaping open question) is now measured: a
word-boundary-anchored sweep of the eight modules' module-level constants finds **12** claim-phrase
hits, not ~70. Of those, 6 already cite a specific, verified-real, verified-correct enforcing test
(need only a marker); 3 cite a real test but only by vague reference ("Task 2's own fixture suite")
and should be reworded to name it; 1 is the WARNING-1 defect itself
(`_REASON_PREFIX_BY_STREAM`, CONTROL-01's own subject); and 2 are false positives a naive ban would
wrongly flag, both demonstrated below. This is a bounded, single-task-sized retrofit, not a
task-per-hit undertaking.

One premise conflict is significant enough to change task-level planning: D11-12's claim that
"Phase 9's existing sweeps (interpreter binding, verdict tokens, name-marker collision) already
reach" a new `test_portfolio_*.py` file is only **one-third true** — only the name-marker-collision
sweep actually reaches a new file (via a live glob over `tests/test_portfolio_*.py`); the
interpreter-binding and verdict-token sweeps are hard-scoped elsewhere and do not.

**Primary recommendation:** Build CONTROL-03's gate by importing 10-06's and 10-08's helpers by
bare module name from `test_portfolio_envelope_boundary_agreement.py` (proven convention, not a
new pattern), derive the eight-module surface by glob exactly as D11-14 specifies (confirmed to
yield exactly 8 files today), and word-boundary-anchor any claim-phrase regex — a naive `verif`
root silently self-matches the project's own package name `hayes_verify`.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

**CONTROL-01 — the prefix cross-check**
- **D11-01**: The cross-check derives the prefix from each adapter's own `PRIMARY_REASON_PRECEDENCE`. Rejected: a fourth `REASON_PREFIX` constant per adapter; pinning to `stream_identity_authority.REASON_PREFIX_BY_STREAM`.
- **D11-02**: Two independent derivations pinned `==` to each other before either is compared to the table: (a) longest common prefix over the stream's codes; (b) structural extraction `^(PORT_[A-Z0-9]+_)`. Rejected: single derivation plus non-degeneracy precondition; common prefix alone.
- **D11-03**: All three declared/hard-coded copies pinned to that one derivation: (1) `stream_portfolio_reader.py:128-132`'s table + comment; (2) `test_stream_portfolio_reader.py:221-223`'s three hard-coded literals; (3) `test_stream_identity_authority.py:173-181`'s `startswith`+disjointness check strengthened to equality.
- **D11-04** (Claude's discretion, derived from precedent): corrected comment cites by symbol, not by line.

**CONTROL-02 — IDENT-03's production wiring**
- **D11-05**: Direction chosen — `evaluate_claim`'s test-tier-only consumption is the deliberate design, recorded once, naming the production protection that *does* run (`_verify_envelope_provenance`'s two legs plus the certification gate's own checks). Rejected: wiring a caller into the reader (possible, but manufactures a `Claim` at read time into a shipped fail-closed layer); wiring into the certification gate (breaks its exact `{__future__, typing}` closure pin).
- **D11-06**: `stream_identity_authority.py`'s module docstring is the canonical home.
- **D11-07**: Both Phase 9 passages rewritten in place (`09-CONTEXT.md:391-394`, `09-02-PLAN.md:110-118`), disclosed in a Phase 11 decision record — following Phase 10's precedent of editing two Phase 9 files and disclosing in `10-BOUNDARY-DECISIONS.md` § Section 6. Rejected: appending dated correction notes and leaving original prose; making a new decision record canonical.
- **D11-08**: The absence of a production caller carries its own named enforcing test — a named test asserts no production module under `src/hayes_verify/` imports or calls `stream_identity_authority`. Rejected: a softer "statement and reality agree" formulation; leaving the statement unpinned.

**CONTROL-03 — the continuous gate**
- **D11-09**: Detection is a `# enforced-by: tests/...::test_name` marker convention **plus** a claim-phrase ban (cross-check, duplicated, enforced, proven by, asserted, and siblings) on any unmarked module-level constant. Rejected: phrase detector alone; requiring every constant be read/asserted (wider, catches the `MODULE_NAME_BY_STREAM`-read-by-no-path class, but noted as deferred).
- **D11-10**: A marker is satisfied only when its named test resolves **and** references the constant by name. Resolution reuses 10-08's citation resolver; the name-reference walk must follow helpers the test calls, reusing 10-06's `_called_names_within`. Non-vacuity legs required in **both** directions. Rejected: resolution-only; requiring every claimed constant to appear in a mutation-driven test.
- **D11-11**: Swept surface is the eight `portfolio_*.py`/`stream_*.py` modules: `portfolio_certification_gate`, `portfolio_coverage_matrix`, `stream_adapter_{aa4,ruby,cpp3}`, `stream_git_object_provider`, `stream_identity_authority`, `stream_portfolio_reader`. Rejected: extending to the eight `aa4_*` modules; sweeping test files too.

**Gate packaging**
- **D11-12**: A new test file under the `portfolio_` stem (e.g. `test_portfolio_enforced_claim_gate.py`). Check the chosen name against Phase 9's `test_no_phase_nine_file_name_collides_with_a_prior_phase_marker` first. Rejected: a neutral stem; extending the Phase 10 boundary file.
- **D11-13**: The synthetic false-claim offender is an in-test Python source string parsed by the gate's own analyser — the idiom already used four times in `test_portfolio_phase_governance.py`. Rejected: a `tmp_path` module (basetemp collision hazard); neutralise-and-restore of a real module (mutates tracked files in a protected worktree).
- **D11-14**: Discovery is pinned by a derived oracle asserted `==` — glob over `src/hayes_verify/{portfolio,stream}_*.py`, plus a non-vacuity leg (10-08's pattern). Rejected: floor-plus-named-superset (10-09's shape); leaving discovery unpinned.

### Claude's Discretion
- Exact spelling of the marker (`# enforced-by:` vs. a variant), and whether it takes a single test or a list.
- The precise claim-phrase vocabulary the ban matches, and how it is derived rather than hand-listed.
- Whether the phrase ban's hits are resolved by adding a marker or by rewording the comment — per hit, both legitimate, record which was chosen and why.
- Test naming, plan decomposition, and wave ordering.
- Whether the Phase 11 decision record (D11-07's disclosure home) is a standalone `11-*-DECISIONS.md` or a section of the phase SUMMARY.

### Deferred Ideas (OUT OF SCOPE)
- Extend the CONTROL-03 sweep to the eight `aa4_*` modules (natural home: Phase 14).
- The read-by-no-code-path class (e.g. the historical `MODULE_NAME_BY_STREAM` shape) — D11-09's claim-scoped detection does not see a constant that makes no claim and is simply never read.
- Retrofit blast radius as a first-class question — **this research discharges that measurement** (see `## Retrofit Blast Radius`, below).
- A documented spelling rule for the `# enforced-by:` marker — raised, not opened.

**Not in this phase:** Lint enforcement (Phase 12), governance coverage/CERT-03 (Phase 13), v1.0 debt triage (Phase 14). No live run, evidence acquisition, result persistence, GitHub App use, workflow dispatch, push, merge, or binding activation. No ruling authored, inferred, or recorded. D7-02, D4-15, D5-13 stay closed, not re-presented.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| CONTROL-01 | `_REASON_PREFIX_BY_STREAM` genuinely cross-checked against adapter constants; comment corrected | Prefix-derivation hand computation (`## Prefix Derivation (Part D)`) confirms D11-02's two derivations agree and equal the table for all three streams today, with no degenerate (<2-code) stream. Exact citations verified (`## Citation Verification`). |
| CONTROL-02 | IDENT-03 wiring resolved once; two Phase 9 passages reconciled | Both passages read verbatim and quoted (`## The Two Passages CONTROL-02 Reconciles`); ground truth confirmed — no production module imports `stream_identity_authority` today (`## CONTROL-02 Absence Pin (Part E)`); reusable "who imports X" pattern identified. |
| CONTROL-03 | Continuous gate proves every claimed constant is read or asserted | Reusable machinery characterised with exact signatures (`## Reusable Machinery (Part B)`); retrofit blast radius measured at 12 hits, classified (`## Retrofit Blast Radius (Part C)`); non-vacuity/regression design specified (`## Validation Architecture`). |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

Directives extracted from `./CLAUDE.md` that this phase's plan must honor. Treat with the same
authority as a locked CONTEXT.md decision.

1. **A `mitigate` STRIDE row must name the executable check that enforces it** (test function
   name, schema constraint, or a runnable command), or carry `accept` as its disposition with a
   stated rationale. A row asserting a control with no named, existing (or plan-created) enforcing
   check is not a mitigation and must not be written. This is the rule this entire phase exists to
   satisfy for `_REASON_PREFIX_BY_STREAM` (CONTROL-01) and IDENT-03's wiring (CONTROL-02), and the
   rule CONTROL-03's own gate must itself obey when it ships.
2. **Interpreter binding.** Always invoke Python as `./.venv/Scripts/python.exe`, never bare
   `python` (T-1-28) — a sibling worktree shadows `hayes_verify` on the system interpreter.
   Confirmed in this research: every command run used the bound interpreter; the full-suite baseline
   run (1263 passed) and the collection-only run were both invoked this way.
3. **Protected worktree.** Never run `git clean`, `git reset`, `git stash`, or
   `git checkout --`; never run `ruff check --fix` or a repo-wide `ruff check src tests` — this
   tree carries 7 modified tracked / 249 untracked Wave 2D paths that must survive untouched (T-1-11,
   confirmed unchanged before and after this research's full test run). Lint only files a task edits.
4. **Scope.** No live run, evidence acquisition, result persistence, GitHub App use, workflow
   dispatch, push, merge, or binding activation is authorized in any phase of this milestone. Every
   success criterion must be checkable by fixture test, code inspection, or written record — this
   phase's own three success criteria already satisfy that shape.
5. **Never re-open a genuinely-performed checkpoint**, and never author, infer, or record a human
   ruling that was not given. Not directly triggered by this phase's scope (no checkpoint is planned
   here per CONTEXT.md), but binding on any plan task that might touch governance records.
6. **Do not trust the code-review git-diff fallback.** If a later code-review step scopes this
   phase's surface via commit-message grep, scope explicitly instead (enumerate the phase surface or
   pass `--files`) — this repository's vendored history produces large false-positive file lists.
7. **Bash cwd persistence.** Use absolute paths in verification commands; a `cd` in one compound
   command can persist into a later call.


## Architectural Responsibility Map

This phase has no browser, API, or database tier — its entire surface is static analysis over the
repository's own source tree, run inside the test process.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Prefix cross-check (CONTROL-01) | Test tier (pytest, `ast`) | Production comment text | The derivation and equality pin live entirely in test files; the only production-tier change is comment/docstring text on `_REASON_PREFIX_BY_STREAM` (values unchanged) |
| IDENT-03 wiring statement (CONTROL-02) | Documentation/production docstring | Test tier (absence pin) | D11-05 deliberately keeps this a documentation fact, not a new code path; the only executable artifact is the new absence-asserting test |
| Continuous claim-enforcement gate (CONTROL-03) | Test tier (new pytest file, AST static analysis) | — | Entirely new test-tier tooling; touches no production module's behavior or import closure |
| Constant/marker discovery (D11-14) | Test tier (`pathlib.Path.glob`) | — | Filesystem read-only discovery, mirrors `_portfolio_module_files()`'s existing pattern |

## Premise Conflicts

Per the research brief's constraint: these contradict a locked decision's *factual premise*, not
the decision itself. Reported, not silently planned around.

### 1. D11-12's "Phase 9's existing sweeps... already reach it" is only 1/3 true

D11-12 states: *"the `portfolio_` stem means Phase 9's existing sweeps (interpreter binding,
verdict tokens, name-marker collision) already reach it."* Measured against the live tree:

| Sweep | Test | Scope (measured) | Reaches a new `tests/test_portfolio_*.py` file? |
|---|---|---|---|
| Name-marker collision | `test_no_phase_nine_file_name_collides_with_a_prior_phase_marker` (`tests/test_portfolio_phase_governance.py:268`) | `_phase_nine_file_surface()` (`:239-259`) globs `tests/test_portfolio_*.py` live, at collection time — not scoped to files Phase 9 itself created | **YES** — confirmed; any new `test_portfolio_*.py` file's *name* is checked against the eleven `aa4_*` markers (`_PRIOR_PHASE_NAME_MARKERS`, `tests/test_aa4_suite_lint.py:673-685`) |
| Interpreter binding | `test_no_phase_nine_plan_invokes_a_bare_python` (`tests/test_portfolio_phase_governance.py:123`) | `_phase_nine_plan_files()` globs `09-*-PLAN.md` **under Phase 9's own planning directory only** (`:99`) | **NO** — scans plan documents, not test files, and only Phase 9's own dir. Every prior phase (`test_d8_closure_interpreter_binding.py`'s `PLAN_GLOB = "06-*-PLAN.md"`) confirms this is a deliberately copy-and-scope-per-phase pattern, never a repo-wide sweep |
| Verdict tokens | `test_no_portfolio_module_source_carries_a_verdict_token` / `test_no_portfolio_schema_carries_a_verdict_token` (`:460`, `:475`) | `_portfolio_module_files()` globs `src/hayes_verify/portfolio_*.py`; `_portfolio_schema_files()` globs `schemas/portfolio_*.json` (`:444-457`) | **NO** — both globs are rooted at `src/` and `schemas/`, never `tests/` |

**Impact on planning:** a new Phase 11 gate file's own source is **not** automatically checked for
bare `python` invocations or verdict-token leakage by any existing sweep. If the plan wants that
coverage, it must write its own scoped checks (the established "copy-and-scope, never widen"
convention this repo already follows everywhere else) — this is consistent with, not a deviation
from, the repository's own pattern; it just means D11-12's rationale sentence overstates what is
free. The **name-collision check is real and does apply** — `test_portfolio_enforced_claim_gate.py`
contains none of the eleven `aa4_*` markers, so the proposed name in D11-12's own example passes it
today `[VERIFIED]`.

### 2. `11-CONTEXT.md`'s own citation for `stream_identity_authority.py`'s `REASON_PREFIX_BY_STREAM` is off by 6 lines

`11-CONTEXT.md` (canonical_refs) states: *"note `REASON_PREFIX_BY_STREAM:66-70` is a third copy of
the prefix fact."* Measured: `REASON_PREFIX_BY_STREAM` is declared at **lines 60-64**, not 66-70.
Lines 66-69 are a *different* constant's comment (the one explaining why the four `CLAIM_*`
constants are not `PORT_`-prefixed) — that citation, separately made in `09-CONTEXT.md:392` and
`portfolio_certification_gate.py:41`, **is** correct at 66-69. The 11-CONTEXT.md canonical_refs
line simply reused the wrong line range for a different constant in the same file. Corrected
citation table below (`## Citation Verification`). This does not affect any locked decision's
substance — D11-03's own leg 3 citation (`test_stream_identity_authority.py:173-181`) is unaffected
and separately verified correct.

## Citation Verification

Every `file:line` citation in `11-CONTEXT.md` `<canonical_refs>` and `<research_questions>` § A,
checked directly against the live tree.

| Citation in 11-CONTEXT.md | Verified? | Correction |
|---|---|---|
| `stream_portfolio_reader.py:120-141` (two by-stream tables) | **Exact** — `_REASON_PREFIX_BY_STREAM` at 128-132, `_ARTIFACT_PATHS_BY_STREAM` at 137-141 | none |
| `stream_portfolio_reader.py:128-132` (`_REASON_PREFIX_BY_STREAM`) | **Exact** | none |
| `stream_portfolio_reader.py:144-216` (`_verify_envelope_provenance`) | **Exact** — function spans 144-216 precisely | none |
| `stream_portfolio_reader.py:198` (table gates production) | **Exact** — `own_prefix = _REASON_PREFIX_BY_STREAM[stream_id]` is literally line 198 | none |
| `stream_identity_authority.py:1-70` (module docstring) | **Loose** — the docstring itself is lines 1-39; lines 41-75 are imports + module constants (`STREAM_IDS`, `MODULE_NAME_BY_STREAM`, `REASON_PREFIX_BY_STREAM`, `CLAIM_*`) | Read as "module docstring plus the constant block that follows it," not literally "docstring" |
| `stream_identity_authority.py:66-70` (`REASON_PREFIX_BY_STREAM`) | **Wrong** | Actual: `REASON_PREFIX_BY_STREAM` is **60-64**. Lines 66-69 are the `CLAIM_*` no-`PORT_`-prefix comment (a different, correctly-cited fact elsewhere) |
| `stream_identity_authority.py:193` (`evaluate_claim`) | **Exact** | none |
| `stream_adapter_aa4.py:82-94` (`PORT_*` + `PRIMARY_REASON_PRECEDENCE`) | **Partial** — codes are 82-87, comment 89-93, but the tuple itself is 94-101 | Full range is 82-101 |
| `stream_adapter_ruby.py:132-164` (`PORT_*` + `PRIMARY_REASON_PRECEDENCE`) | **Partial** — codes 132-143, comment 145-163, tuple 164-177 | Full range is 132-177 |
| `stream_adapter_cpp3.py:148-167` (`PORT_*` + `PRIMARY_REASON_PRECEDENCE`) | **Partial** — codes 148-157, comment 159-166, tuple 167-178 | Full range is 148-178 |
| `test_stream_portfolio_reader.py:210-223` | **Exact** — `test_the_reason_vocabularies_do_not_overlap_across_streams` is 210-223, three literals at 221-223 | none |
| `test_stream_identity_authority.py:159-181` | **Exact** — `test_the_stream_tables_match_the_adapters` is 159-181; the `startswith` legs D11-03 strengthens are 173-181 as separately cited | none |
| `test_portfolio_purity.py:40-50` (copy ban) | **Close** — function is 39-50 (def at 39) | off by one line |
| `test_portfolio_purity.py:53-81` (closure pins + non-vacuity) | **Exact** — exact-set pin 59-69, real-impure-module control 72-80, both inside range | none |
| `test_portfolio_certification_gate.py:890-929` (`evaluate_claim`'s only consumer) | **Exact** — `evaluate_claim` import/call inside `test_no_certification_refusal_rests_on_another_streams_authority` (885-935ish), the cited window covers the call site | none |
| `test_portfolio_phase_governance.py:1-16` | **Exact** | none |
| `test_portfolio_phase_governance.py:294/509/695/825` (synthetic-offender idiom) | **Exact, all four** — `test_the_name_marker_detector_fires_on_a_synthetic_colliding_name` (294), `test_the_matrix_key_walker_finds_a_planted_key` (509), `test_the_span_detector_fires_on_a_synthetic_portfolio_row` (695), `test_the_arithmetic_visitor_fires_on_synthetic_offenders` (825) | none |
| `09-CONTEXT.md:391-394` | **Exact** — the `stream_identity_authority.py` bullet, verbatim quoted below | none |
| `09-02-PLAN.md:110-118` | **Exact** — Assumption A3, verbatim quoted below | none |

## The Two Passages CONTROL-02 Reconciles

**`09-CONTEXT.md:391-394`** (verbatim):
> `src/hayes_verify/stream_identity_authority.py` — **the precedent D9-12 follows verbatim.** Its
> four `CLAIM_*` constants and the docstring paragraph at `:66-69` explaining why they are not
> `PORT_`-prefixed. `Claim`, `Verdict`, `derive_authority_stream`, `evaluate_claim` — Phase 9's gate
> consumes this predicate rather than reimplementing it (D8-10)

**`09-02-PLAN.md:110-118`** (Assumption A3, verbatim):
> **Assumption A3 — duplicate-then-cross-check, or import the pure first-party siblings. Decision:
> duplicate, then cross-check.** Both Phase 9 modules re-declare `STREAM_IDS`,
> `MODULE_NAME_BY_STREAM` and `ENVELOPE_SCHEMA_VERSION` locally and import no first-party module at
> all, exactly as `stream_identity_authority.py:44-64` does. This keeps the exact-set closure claim
> `{__future__, typing}` literally true rather than true by transitivity, which is the weaker claim
> 08-REVIEW.md WR-03 objected to. D8-10's predicate (`evaluate_claim` / `derive_authority_stream`)
> is still consumed rather than reimplemented — **at the test tier**, in plan 09-05, where it is
> used to assert that no certification refusal rests on another stream's authority.

**The contradiction, precisely:** `09-CONTEXT.md` says unqualified *"Phase 9's gate consumes this
predicate"* — read naturally, this implies `portfolio_certification_gate.py` (the gate module)
calls `evaluate_claim` in production. `09-02-PLAN.md`'s own Assumption A3 immediately qualifies the
identical claim with *"at the test tier, in plan 09-05"* — i.e., only a *test file* calls it.
Measured against the live tree `[VERIFIED]`: `evaluate_claim` is called exactly once anywhere in
this repository, and it is a test call —
`tests/test_portfolio_certification_gate.py:890-929`'s
`test_no_certification_refusal_rests_on_another_streams_authority`. `grep -rn "evaluate_claim("
src/` returns only its own `def` at `stream_identity_authority.py:193`; no production module calls
it. `09-02-PLAN.md`'s qualified statement is the one that matches reality; `09-CONTEXT.md`'s
unqualified one does not.

## Reusable Machinery (Part B)

### 10-06's `_called_names_within`

`tests/test_portfolio_envelope_boundary_agreement.py:989-1015`

```python
def _called_names_within(tree: ast.Module, roots: frozenset[str]) -> frozenset[str]:
    """Build the module-level function/async-function def table from `tree.body`, then walk the
    transitive closure of names reachable from `roots`, following an `ast.Call` only when
    `node.func` is an `ast.Name` whose `id` is itself in the def table. Returns the visited-name
    frozenset (including the roots)."""
```

- **Takes:** a parsed `ast.Module` and a `frozenset[str]` of root function names.
- **Returns:** a `frozenset[str]` of every module-level function name transitively reachable by
  `ast.Call` from those roots (roots included).
- **Bounds recursion:** a `visited: set[str]` guard plus a `frontier: list[str]` worklist — a name
  already visited is never re-queued, so the walk terminates in at most `len(def_table)` steps; no
  explicit depth limit is needed because the def table is finite and the guard prevents cycles.
- **Limitation relevant to D11-10:** it only follows `ast.Call` nodes whose `func` is a bare
  `ast.Name` present in the *same module's* top-level def table — it does **not** follow
  `ast.Attribute` calls (`self.foo()`, `module.foo()`) and does **not** descend into nested/class
  method defs (only `tree.body`-level `FunctionDef`/`AsyncFunctionDef`). For D11-10's
  name-*reference* walk (does a test's body — or anything it calls — mention the constant by name
  at all), this closure function is the right shape to adapt: swap "is the constant's name an
  `ast.Name`/`ast.Attribute` reference anywhere inside the closure's function bodies" for "is
  `node.func.id` in the def table."
- **Reuse or re-derive?** It is a private, non-`Final`, module-level function (leading underscore)
  in a test file — Python has no import restriction on this, and the convention in this repo is to
  import test helpers by bare module name across files (11 confirmed instances, see below). It can
  be imported directly: `from test_portfolio_envelope_boundary_agreement import
  _called_names_within`. **`tests/test_portfolio_purity.py:39-50`'s copy-ban does not reach this** —
  that test does `Path(__file__).read_text()`, which resolves to `test_portfolio_purity.py`'s own
  source only; it is a self-check of that one file, not a repo-wide sweep, and it only bans
  `assert_pure`/`import_closure` by name, not `_called_names_within`.

### 10-08's cross-file citation resolver

`tests/test_portfolio_envelope_boundary_agreement.py:2377-2554` (function definitions at
2387, 2398, 2407; the gate itself at 2421)

- `_CITATION_SOURCE_FILES: Final[tuple[Path, ...]]` (2377-2380) — a **hard-coded two-file tuple**
  (`Path(__file__).resolve()`, the Phase 9 gate test file). This tuple itself is *not* generically
  reusable — it names two specific files chosen because that is where the Phase 10 decision
  record's citations happened to resolve. D11-10 must build its **own** equivalent tuple naming
  wherever its own gate's citations should resolve (likely the new gate file itself plus the eight
  production-adjacent test files, or a glob-derived set).
- `_test_module_stems() -> frozenset[str]` (2387-2395) — every real `tests/test_*.py` module stem,
  glob-derived, non-vacuity-asserted non-empty. **Directly reusable, no parameters needed.**
- `_cited_test_names(document_text: str, module_stems: frozenset[str]) -> frozenset[str]`
  (2398-2404) — regex `\btest_[a-z0-9_]+` over `document_text`, minus `module_stems`. **Directly
  reusable** — takes plain strings, no file-path coupling.
- `_collected_test_function_names(source_text: str) -> frozenset[str]` (2407-2418) — AST-parses
  `source_text`, returns every top-level `def test_...`/`async def test_...` name. **Directly
  reusable.**
- **Four non-vacuity legs**, all inside `test_the_envelope_boundary_decision_record_cites_only_tests_that_exist`
  (2421-2554):
  1. **Leg 1** (2501-2511): an invented, *prefixed* (`test_the_envelope_boundary_...`) name must be
     reported unresolved.
  2. **Leg 2** (2513-2523): a real, shipped, prefixed name must **not** be reported unresolved.
  3. **Leg 3** (2525-2538): an invented **unprefixed** name must still be extracted and reported
     unresolved — proves the widening from a prefixed-only regex to `\btest_` is real.
  4. **Leg 4** (2540-2553): a document naming both a real cross-file function and the module stem it
     lives in must discriminate — function kept, stem dropped.
- **Existence-only, confirmed** `[VERIFIED]`: this resolver's entire job is "does a name with this
  spelling exist as a collected `def test_...`?" It never inspects what the named test's body does.
  This is precisely the insufficiency D11-10 flags — see `## Regression Case: WARNING-1`, below.

### 10-09's floor-plus-superset pin (rejected shape, for contrast)

`tests/test_portfolio_envelope_boundary_agreement.py:791-802`,
`test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_both_portfolio_test_files`.
Floors a count at 5 (not pinned by equality, so a legitimate 6th literal doesn't force an unrelated
edit) and separately asserts the *set* of enclosing function names is a **superset** of three named
repair sites — "survives a legitimate ninth module but a narrowing that still leaves the eight
present goes unnoticed," exactly as D11-14's own rejection reasoning states.

### Cross-file test imports: a proven, repeated convention

`[VERIFIED]` — 11 confirmed instances of `from test_X import name` (bare module name, not a
package-qualified path) across 8 test files, including the exact file D11-10 needs to draw from:

```python
# tests/test_portfolio_envelope_boundary_agreement.py:76-92
from test_portfolio_certification_gate import (
    _citations, _durable_anchor, _identity_covering,
    _permissive_refusal_skipping_the_read_state_check, _status_entry,
)
from test_portfolio_phase_governance import (
    _VERDICT_TOKEN_FOUR_FRAGMENTS, ..., _portfolio_module_files, _portfolio_schema_files,
)
```

Other instances: `test_stream_adapters_purity.py` / `test_portfolio_purity.py` both import
`assert_pure`/`import_closure` from `test_aa4_launcher_purity`; `test_stream_phase_governance.py`
imports `_import_targets`/`_NETWORK_CAPABLE_MODULES` from `test_aa4_suite_offline`;
`test_portfolio_phase_governance.py` imports `_PRIOR_PHASE_NAME_MARKERS` from `test_aa4_suite_lint`
and `_declared_port_codes`/`_phase_test_surface` from `test_stream_phase_governance`. **This
answers Part B's convention question directly: test modules in this repo routinely import from each
other by bare name; nothing must be re-derived that already exists elsewhere as an importable
helper.**

## CONTROL-02 Absence Pin (Part E)

**Ground truth, measured `[VERIFIED]`:**
```
$ grep -n "evaluate_claim(" src/ -r
src\hayes_verify\stream_identity_authority.py:193:def evaluate_claim(claim: Claim) -> Verdict:
```
Zero production call sites. `stream_portfolio_reader.py`'s own import block (lines 53-64) imports
`json`, `Callable`, `Path`, `Final`/`Protocol`, the three adapters, and
`StreamObjectSnapshotProvider` — **not** `stream_identity_authority`. `[VERIFIED]` this confirms
CONTEXT.md's premise that the reader is a genuinely *possible* (not merely rejected-in-theory)
wiring site — it does not import the module today, so adding an import would not collide with
anything, and (per D11-05's own rejected-but-considered path) the reader is already the module
`test_portfolio_purity.py`'s real-impure-module non-vacuity control uses (line 72-80, confirmed:
`assert_pure(READER, ...)` raises "disallowed imports" — the reader is deliberately impure already,
so GAP-2's purity objection genuinely does not apply there, exactly as D11-05 states).
`portfolio_certification_gate.py`'s own imports (line 68: `from typing import Any, Final`) confirm
its own exact `{__future__, typing}` closure independently.

**How the absence should be asserted:** **Not** `assert_pure`/`import_closure` — those check a
*given* module's own forward import closure against an allowlist (the wrong direction for "does
anything else import X?"). The right-shaped, already-proven precedent is
`test_stream_phase_governance.py:141-161`'s
`test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module`, which:

```python
# tests/test_aa4_suite_offline.py:459-479 (imported bare into test_stream_phase_governance.py)
def _import_targets(source_text: str) -> set[str]:
    """Parse `source_text` and return every `Import`/`ImportFrom` target string ...
    For `import a.b` this returns {"a.b"}. For `from a.b import c` this returns {"a.b", "a.b.c"}."""
```

reused via `from test_aa4_suite_offline import _NETWORK_CAPABLE_MODULES, _import_targets`
(`test_stream_phase_governance.py:70`), then swept over a derived file surface and intersected
against a forbidden set. D11-08's own non-vacuity precedent for this exact helper is inline at
`test_stream_phase_governance.py:144`: `assert "subprocess" in _import_targets("import subprocess\n")`.
**Recommendation for the planner:** import `_import_targets` bare from `test_aa4_suite_offline`,
sweep every `src/hayes_verify/*.py` file except `stream_identity_authority.py` itself, and assert
`"hayes_verify.stream_identity_authority"` never appears as, or as a dotted prefix of, any returned
target — mirroring the working precedent exactly, with its own non-vacuity leg (a synthetic source
string that *does* import it, confirmed detected) proving the sweep can fire.

## Prefix Derivation (Part D)

All three adapters' `PRIMARY_REASON_PRECEDENCE` tuples, transcribed in full `[VERIFIED]`:

| Stream | Codes (count) | (a) longest common prefix | (b) `^(PORT_[A-Z0-9]+_)` structural match | Reader's table entry | Agree? | Degenerate (<2 codes)? |
|---|---|---|---|---|---|---|
| aa4 | 6 (`PORT_AA4_PROVIDER_UNAVAILABLE` … `PORT_AA4_RECORDED_STATE_FIELD_ABSENT`) | `PORT_AA4_` | `PORT_AA4_` | `PORT_AA4_` | Yes | No |
| ruby | 12 (`PORT_RB_PROVIDER_UNAVAILABLE` … `PORT_RB_CITED_HASH_UNVERIFIABLE`, `PORT_RB_CITATION_SET_DIVERGED`) | `PORT_RB_` | `PORT_RB_` | `PORT_RB_` | Yes | No |
| cpp3 | 10 (`PORT_CPP3_PROVIDER_UNAVAILABLE` … `PORT_CPP3_CITATION_SET_DIVERGED`) | `PORT_CPP3_` | `PORT_CPP3_` | `PORT_CPP3_` | Yes | No |

Hand computation: for (a), the six/twelve/ten codes per stream diverge immediately after the
stream token (e.g. aa4's codes split `PROVIDER_...` vs `PINNED_...` vs `RECORD_...` right after
`PORT_AA4_`), so the longest common prefix is exactly the stream token with trailing underscore in
every case. For (b), the regex `^(PORT_[A-Z0-9]+_)` is greedy but the character class `[A-Z0-9]`
excludes `_`, so it necessarily stops at the *first* underscore after `PORT_` — mechanically
identical to (a)'s result here because none of the three stream tokens (`AA4`, `RB`, `CPP3`)
themselves contain an underscore. **No stream is within one code of the single-code degeneracy
D11-02 names** (minimum is aa4 at 6 codes). `PRIMARY_REASON_PRECEDENCE` is confirmed the
**complete** PORT_* vocabulary for each adapter, not a subset: aa4 declares 6 `PORT_AA4_*` module
constants and the precedence tuple has exactly 6 entries; ruby declares 12 and the tuple has 12;
cpp3 declares 10 and the tuple has 10 — counts match exactly in all three files, so there is no
wider code set the derivation should prefer instead.

## Retrofit Blast Radius (Part C)

**Method** `[VERIFIED, tool-derived]`: an AST walk (`ast.parse`, walking `tree.body` for
`AnnAssign`/`Assign` targets whose name is `UPPER_SNAKE` or `_leading_underscore`) over all eight
in-scope modules, extracting the contiguous `#`-comment block immediately preceding each constant,
then matching a word-boundary-anchored claim-phrase regex
(`cross-check\w*|duplicat\w*|enforc\w*|prove[sd]?\b|proven\b|proving\b|verif\w*|guarant\w*|assert(?:ed|s)?\b|consumed\b`)
against the de-hyphenated joined text. Full module-level constant inventory (all names, all
file:line) was enumerated first; see raw tool output referenced in Sources.

**Total hits: 12**, not "up to ~70" (the module-level constant count across all eight files).

| # | File:Line | Constant | Comment cites | Classification |
|---|---|---|---|---|
| 1 | `portfolio_certification_gate.py:82` | `ENVELOPE_SCHEMA_VERSION` | `tests/test_portfolio_certification_gate.py::test_the_certification_gate_tables_match_the_adapters` | **True claim, real & correct test** — verified: test asserts `adapter.SCHEMA_VERSION == ENVELOPE_SCHEMA_VERSION` per stream. Needs marker only. |
| 2 | `portfolio_certification_gate.py:108` | `READ_STATES` | `::test_the_gates_read_state_enum_matches_the_matrix_and_the_envelope_schema` | **True claim, real & correct** — verified: asserts equality against schema enum and the matrix's own copy. Needs marker only. |
| 3 | `portfolio_coverage_matrix.py:76` | `ENVELOPE_SCHEMA_VERSION` | `tests/test_portfolio_coverage_matrix.py::test_the_matrix_tables_match_the_adapters` | **True claim, real & correct** — verified at `test_portfolio_coverage_matrix.py:147-153`. Needs marker only. |
| 4 | `portfolio_coverage_matrix.py:110` | `RECORDED_STATUS_FIELD_PATH` | `tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_duplicated_constants_match_across_both_modules` | **True claim, real & correct** — verified: `assert matrix.RECORDED_STATUS_FIELD_PATH == gate.RECORDED_STATUS_FIELD_PATH` at line 666 of that file. Needs marker only. |
| 5 | `stream_adapter_aa4.py:56` | `PINNED_COMMIT` | "Task 2's own fixture suite cross-checks these constants against the manifest" (no test named) | **True claim, real test exists but unnamed** — `test_module_constants_match_the_manifest_pinned_values` (`test_stream_adapter_aa4.py:155`) genuinely does this. Should be reworded to name it (independently a CLAUDE.md issue — "name the check," not "the fixture suite"). |
| 6 | `stream_adapter_ruby.py:83` | `PINNED_COMMIT` | same vague phrasing | Same as #5 — real test is `test_stream_adapter_ruby.py:196`. |
| 7 | `stream_adapter_cpp3.py:80` | `PINNED_COMMIT` | same vague phrasing | Same as #5 — real test is `test_stream_adapter_cpp3.py:192`. |
| 8 | `stream_adapter_ruby.py:114` | `CITED_FIELD_PATHS` | `tests/test_stream_adapter_ruby.py::test_module_constants_match_the_manifest_pinned_values` | **True claim, real test** — verified the test compares `CITATIONS`'s `cited_by_field`/`recorded_form`/`stated_sha256_field` against the manifest; `CITED_FIELD_PATHS` is a pure derivation *from* `CITATIONS` (not a separate duplicate), so this is verified transitively, not directly re-asserted. Needs marker only. |
| 9 | `stream_adapter_ruby.py:164` | `PRIMARY_REASON_PRECEDENCE` | mentions "hash verification"/"unverifiable claim" twice | **Likely false positive** — the comment explains what the *reason codes mean* (a hash-integrity domain concept), not a claim that the *ordering* is cross-checked or tested. No test is named because none is being claimed. Reword candidate, or exempt "verification"/"verify" used as domain vocabulary rather than as an enforcement assertion. |
| 10 | `stream_identity_authority.py:54` | `MODULE_NAME_BY_STREAM` | `test_the_stream_tables_match_the_adapters` (`tests/test_stream_identity_authority.py:159`) | **True claim, real & correct** — verified: asserts `MODULE_NAME_BY_STREAM == {...adapter.MODULE_NAME...}`. Needs marker only. |
| 11 | `stream_portfolio_reader.py:128` | `_REASON_PREFIX_BY_STREAM` | "is asserted and shipped as `tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_across_streams` -- this module reuses that already-proven prefix table" | **The WARNING-1 defect itself** — the named test is real, collected, and passing, but (measured, see `## Regression Case: WARNING-1` below) it never reads `_REASON_PREFIX_BY_STREAM` at all; it hardcodes three prefix literals and checks `PRIMARY_REASON_PRECEDENCE` disjointness/`startswith`. This is CONTROL-01's own subject and is fixed by D11-01..D11-04, not by a marker alone. |
| 12 | `stream_portfolio_reader.py:137` | `_ARTIFACT_PATHS_BY_STREAM` | "read directly from each pure adapter module rather than **duplicated** as a fourth literal copy here" | **False positive** — "duplicated" appears in **negated** context: the whole point of the sentence is that this constant is *not* a duplicate, it is a live dict comprehension over each adapter's own `ARTIFACT_PATHS` (`_ARTIFACT_PATHS_BY_STREAM: Final[...] = {"aa4": stream_adapter_aa4.ARTIFACT_PATHS, ...}`, `stream_portfolio_reader.py:137-141`). A naive substring ban would incorrectly flag genuinely non-duplicative, self-evidently-correct code. |

**Read-by-no-code-path spot check** `[VERIFIED, not exhaustive]`: the historical
`MODULE_NAME_BY_STREAM`-unread-by-`portfolio_certification_gate.py` shape CONTEXT.md's Deferred
Ideas names as the accepted-out-of-scope class is **already closed today** — 09-REVIEW.md's CR-03
fix added the read at `portfolio_certification_gate.py:251`
(`if envelope.get("module") != MODULE_NAME_BY_STREAM.get(expected_stream_id):`), confirmed present.
All three live `MODULE_NAME_BY_STREAM` copies (certification gate, coverage matrix at line 159,
identity authority in `derive_authority_stream`) are read by their own module today. **No other
constant among the eight modules was exhaustively checked for read-reachability** — that remains
correctly out of D11-09's scope (claim-phrase-triggered, not universal), and the deferred class
should be understood as a *design limit*, not a currently-known live gap.

**False-positive risk generalised** `[VERIFIED, demonstrated]`: a naive claim-phrase regex using
the bare root `verif` (no word-boundary anchor) matches every occurrence of this project's own
package name, because `hayes_verify` contains the literal substring `verif`
(`hayes_ve` + `rif` + `y`). Demonstrated directly: an unanchored sweep produced false CLAIM hits on
`stream_git_object_provider.py`'s `ALLOWED_GIT_ENV_NAMES`/`GIT_CONFIG_OVERRIDES` (whose comments
say only "Copied verbatim from `src/hayes_verify/aa4_git_object_provider.py`") purely because the
file path string contains `hayes_verify`. Anchoring with `\bverif\w*` eliminates this, because `_`
is a word character in regex `\w`, so there is no boundary between `hayes_` and `verify`. **Any
claim-phrase regex the planner writes must be word-boundary-anchored, and should be spot-checked
against every occurrence of the literal string `hayes_verify` in the swept modules before being
trusted.**

## Regression Case: WARNING-1

`[VERIFIED]` — the cited test's full body (`tests/test_stream_portfolio_reader.py:210-223`):

```python
def test_the_reason_vocabularies_do_not_overlap_across_streams():
    """D7-07's namespace separation: a Ruby code appearing in an AA4 envelope becomes detectable
    by pattern rather than by inspection."""
    aa4_codes = set(aa4_module.PRIMARY_REASON_PRECEDENCE)
    ruby_codes = set(ruby_module.PRIMARY_REASON_PRECEDENCE)
    cpp3_codes = set(cpp3_module.PRIMARY_REASON_PRECEDENCE)

    assert aa4_codes.isdisjoint(ruby_codes)
    assert aa4_codes.isdisjoint(cpp3_codes)
    assert ruby_codes.isdisjoint(cpp3_codes)

    assert all(code.startswith("PORT_AA4_") for code in aa4_codes)
    assert all(code.startswith("PORT_RB_") for code in ruby_codes)
    assert all(code.startswith("PORT_CPP3_") for code in cpp3_codes)
```

This function never references `_REASON_PREFIX_BY_STREAM` (the dict in
`stream_portfolio_reader.py`) at all — by name, by attribute, or transitively through any helper it
calls (it calls no helpers). It hardcodes the three prefix strings as literals and checks the
*adapters'* own codes against those literals — a real, passing, collected test that is completely
silent about the reader's own table. **This is D11-10's organising design constraint made
concrete**: a resolver that only asks "does a test with this name exist and get collected?" (10-08's
resolver, exactly as built) would mark this marker fully satisfied — because the test *does*
exist and *is* collected. Only a name-*reference* walk (does the test's own AST, or anything it
calls, mention `_REASON_PREFIX_BY_STREAM` by name?) would catch this, and it must — that is what
distinguishes D11-10 from a bare citation-resolution port of 10-08.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---|---|---|---|
| Call-graph closure over a test's helpers | A fresh AST call-graph walker | `_called_names_within` (`test_portfolio_envelope_boundary_agreement.py:989-1015`), imported bare | Proven, already has a working non-vacuity harness (`:1718-1850`) to model new legs on |
| Citation/name resolution against real test files | A fresh regex-and-glob resolver | `_test_module_stems`, `_cited_test_names`, `_collected_test_function_names` (`test_portfolio_envelope_boundary_agreement.py:2387-2418`), imported bare | Already has four working non-vacuity legs (2501-2553) to model D11-10's two additional legs on |
| "Does anything import X?" sweep | A new import-closure checker built on `assert_pure`/`import_closure` | `_import_targets` (`test_aa4_suite_offline.py:459-479`), imported bare, swept over `src/hayes_verify/*.py` | `assert_pure`/`import_closure` check the *wrong direction* — a module's own forward closure, not who imports it. `_import_targets` + a derived file surface is the actually-precedented "who imports X" pattern (`test_stream_phase_governance.py:141-161`) |
| Module surface discovery | A hand-maintained list of the eight module names | `Path.glob("portfolio_*.py")` / `Path.glob("stream_*.py")` under `src/hayes_verify/`, mirroring `_portfolio_module_files()` (`test_portfolio_phase_governance.py:444-449`) | Confirmed to yield exactly the 8 named modules today; self-updating if a 9th is ever added |
| Synthetic offender for the phrase-ban / marker-resolution non-vacuity control | A `tmp_path`-written fixture module | An in-test Python source string parsed by the gate's own analyser | Matches all four existing precedents (`test_portfolio_phase_governance.py:294,509,695,825`) and avoids the fixed-`--basetemp` collision hazard this repo has already hit |

**Key insight:** every piece of machinery D11-10 needs already exists, tested, and importable in
this repository. The task is composition (import, adapt the closure's target from "function names"
to "does the constant's name appear as a reference anywhere in the closure"), not invention.

## Common Pitfalls

### Pitfall 1: Unanchored claim-phrase regex self-matches the package name
**What goes wrong:** A ban using bare roots like `verif` flags every file whose comments mention
`hayes_verify` (the package name itself appears in nearly every module and test docstring in this
codebase), producing dozens of false positives having nothing to do with claimed enforcement.
**Why it happens:** `hayes_verify` literally contains the substring `verif`, and `_` counts as a
word character in Python's `re` module, so a naive `\bverif` still fails to create a boundary
inside `hayes_verify`... actually a `\b`-anchored pattern *does* correctly avoid this (verified
above) — the danger is specifically an **un-anchored** substring match.
**How to avoid:** Always compile the ban with `\b`-anchored word boundaries; spot-check against
every literal occurrence of `hayes_verify` in the swept modules before trusting a green run.
**Warning signs:** A first pass flags `stream_git_object_provider.py` comments that plainly discuss
copying constants "verbatim" from a sibling module — none of which claim anything about a check.

### Pitfall 2: Negated claim-phrase language reads as a claim
**What goes wrong:** `_ARTIFACT_PATHS_BY_STREAM`'s comment says "read directly... rather than
duplicated as a fourth literal copy here" — containing the word "duplicated" while asserting the
*opposite*.
**Why it happens:** Substring/keyword bans cannot distinguish assertion from negation.
**How to avoid:** Treat every hit as a lead for human/agent judgment during the retrofit pass, not
as an automatic marker-or-fail outcome — D11-09's own vocabulary section already anticipates this
("resolved by adding a marker or by rewording the comment — decide per hit").
**Warning signs:** The matched sentence contains "rather than," "never," "not," or similar negation
within a few words of the matched phrase.

### Pitfall 3: A cited-but-unnamed test still counts as a real control, but violates CLAUDE.md's letter
**What goes wrong:** Three `PINNED_COMMIT` comments (aa4/ruby/cpp3 adapters) say "Task 2's own
fixture suite cross-checks these constants" without naming `test_module_constants_match_the_
manifest_pinned_values` specifically.
**Why it happens:** The claim is substantively true (the test exists and does the work) but the
citation is to a task, not a named check — exactly the gap CLAUDE.md's threat-model rule targets
independent of D11-09.
**How to avoid:** Treat these three as reword candidates during the retrofit pass (name the test
explicitly), not as false claims requiring new tests.
**Warning signs:** Comment language like "Task N's own [suite/tests/harness]" instead of a
`module::test_name` citation.

### Pitfall 4: Existence-only resolution silently passes the WARNING-1 shape unchanged
**What goes wrong:** A marker resolver that only checks "does a test with this name exist and get
collected" (10-08's resolver, verbatim) would certify `_REASON_PREFIX_BY_STREAM`'s marker as
satisfied, because `test_the_reason_vocabularies_do_not_overlap_across_streams` genuinely exists,
is collected, and passes — while never reading the constant at all.
**Why it happens:** Existence and reference are different properties; 10-08 was built to answer
"does this cited name resolve," a document-integrity question, not "does this test actually check
this constant," a coverage-sufficiency question.
**How to avoid:** D11-10's two-part check (resolution **and** name-reference walk) is precisely the
fix; do not ship resolution alone even temporarily.
**Warning signs:** A gate that turns green the moment a marker's named test is added, without ever
inspecting that test's own AST body.

### Pitfall 5: Assuming Phase 9's sweeps reach a new test file more broadly than they do
**What goes wrong:** Planning on the premise that a new `test_portfolio_*.py` file automatically
gets bare-`python` and verdict-token coverage "for free."
**Why it happens:** D11-12's own prose overstates this (see `## Premise Conflicts` above) — plausible
but not measured.
**How to avoid:** Only the name-marker-collision sweep is confirmed to reach a new file
automatically; write scoped checks for anything else the plan wants covered, following this
repository's own copy-and-scope convention.
**Warning signs:** A plan acceptance criterion asserting "existing sweeps already cover this" for
interpreter binding or verdict tokens without a citation to the actual glob scope.

### Pitfall 6: pytest's fixed `--basetemp` and bare `python`
Already documented in `CLAUDE.md`; restated here because D11-13 explicitly avoids `tmp_path` for
exactly this reason, and any verification command this phase's plan writes must use
`./.venv/Scripts/python.exe`, never bare `python` (T-1-28).

## Code Examples

### The `# boundary-fixture:` marker precedent — the model for D11-09's `# enforced-by:` marker

```python
# tests/test_portfolio_envelope_boundary_agreement.py:736
_BOUNDARY_FIXTURE_EXEMPTION_MARKER: Final[str] = "# boundary-fixture: intentionally-malformed"

# tests/test_portfolio_envelope_boundary_agreement.py:781-788
def _literal_is_exempt(node: ast.Dict, source_lines: list[str]) -> bool:
    """`True` when `_BOUNDARY_FIXTURE_EXEMPTION_MARKER` appears on the literal's own `lineno`
    source line (1-indexed) or on the line immediately above it."""
    own_index = node.lineno - 1
    candidate_indices = (
        index for index in (own_index - 1, own_index) if 0 <= index < len(source_lines)
    )
    return any(_BOUNDARY_FIXTURE_EXEMPTION_MARKER in source_lines[index] for index in candidate_indices)
```

An already-shipped, already-tested string-marker-on-adjacent-line convention. D11-09's
`# enforced-by: tests/...::test_name` marker should follow this exact shape (substring match on
the constant's own line or the immediately preceding lines), adjusted to scan the whole contiguous
comment block above a constant (existing claim comments in this codebase routinely span 5-9 lines,
confirmed above), not just one line.

### `evaluate_claim`'s only call site (confirms CONTROL-02's ground truth)

```python
# tests/test_portfolio_certification_gate.py:895-900, 909-915
from hayes_verify.stream_identity_authority import (
    CLAIM_DECLARED_AUTHORITY_DIVERGES_FROM_DERIVED,
    CLAIM_RESTS_ON_ANOTHER_STREAMS_ASSERTION,
    Claim,
    evaluate_claim,
)
...
claim = Claim(
    assertion_key="synthetic_test_09_05_own_authority_claim",
    assertion_value=None,
    declared_authority_stream=stream_id,
    sourced_envelope=envelopes[stream_id],
)
verdict = evaluate_claim(claim)
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|---|---|---|---|
| `startswith` + cross-stream-disjointness prefix check (`test_stream_identity_authority.py:173-181`) | Equality against a two-derivation-pinned oracle | This phase (D11-03 leg 3) | Strengthening within the same test — an explicitly sanctioned exception to "copy-and-scope, never widen" |
| Existence-only citation resolution (10-08) | Existence **and** name-reference resolution (D11-10) | This phase | Closes exactly the WARNING-1 shape a resolution-only gate would pass unchanged |
| `MODULE_NAME_BY_STREAM` declared-but-unread in `portfolio_certification_gate.py` | Read at line 251 (`_certification_refusal_for_stream`) | 09-REVIEW.md's CR-03 fix, 2026-09-03 | Already closed; not a live Phase 11 target, but the exact shape CONTROL-03 generalises against |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The word-boundary-anchored regex demonstrated in this research (`\b(cross-check\w*|duplicat\w*|enforc\w*|prove[sd]?\b|proven\b|proving\b|verif\w*|guarant\w*|assert(?:ed\|s)?\b|consumed\b)`) is offered as a validated **starting point**, not a mandated final vocabulary — CONTEXT.md leaves the precise phrase list to the planner's/Claude's discretion (D11-09's own text). | `## Retrofit Blast Radius` | Low — if the planner derives a different vocabulary, the 12-hit count and classifications above may shift by a few items; the false-positive lessons (Pitfalls 1-2) remain valid regardless of exact wordlist |
| A2 | The "read-by-no-code-path" spot check covered only the three known `MODULE_NAME_BY_STREAM` instances, not all ~70 module-level constants across the eight files, for read-reachability. | `## Retrofit Blast Radius` | Low — this class is explicitly out of D11-09's scope per CONTEXT.md's own Deferred Ideas; an unaudited instance would not block CONTROL-03's claim-phrase-triggered design, only widen a future phase's scope |

**If this table is sparse:** nearly every other claim in this document was verified directly
against the live tree (grep, AST inspection, direct file reads, or an actual pytest run) rather
than assumed from training knowledge — this is a code-archaeology research task, not a
library/ecosystem one, so the usual "training data is stale" risk barely applies.

## Open Questions (RESOLVED)

Both questions were open at research time and are settled by phase-11 planning artifacts.
Only resolution status is added below — no finding, measurement or citation in this
document is altered.

1. **(RESOLVED)** **Which of the two false-positive candidates (#9 `PRIMARY_REASON_PRECEDENCE`, #12
   `_ARTIFACT_PATHS_BY_STREAM`) does the planner choose to exempt vs. reword?**
   - What we know: both are demonstrated false positives under the word-boundary-anchored
     vocabulary this research validated.
   - What's unclear: whether the planner's own chosen vocabulary (Claude's Discretion) will
     produce the same two hits, and whether it prefers a vocabulary-level exemption (e.g., treat
     "duplicated" only when not preceded by "rather than"/"never") or a per-constant reword.
   - Recommendation: reword is lower-risk (no new exemption-detection logic to itself get wrong);
     `_ARTIFACT_PATHS_BY_STREAM`'s comment already reads correctly and needs no substantive change,
     only avoiding the trigger word if the chosen vocabulary is that blunt.
   - **RESOLVED, and the recommendation was taken.** Reword-vs-marker is decided **per hit**,
     per 11-CONTEXT.md § *Claude's Discretion* ("decide per hit; both are legitimate
     outcomes"). 11-02-PLAN.md § `<context>` adopts **no exemption logic** — no negation
     detector, no per-constant allowlist — so the vocabulary-level exemption this question
     raised is ruled out, for the reason this question itself gave. 11-04-PLAN.md's inventory
     records both hits with rationales: #9 `PRIMARY_REASON_PRECEDENCE` → **MARKER** (the
     constant genuinely is asserted, so marking is more honest than mutilating domain prose),
     applied by plan 11-07; #12 `_ARTIFACT_PATHS_BY_STREAM` → **REWORD**, no marker,
     applied by plan 11-05. The chosen vocabulary did reproduce both hits: it is this
     document's ten stems adopted verbatim, re-measured at 12 hits over 115 constants on
     2026-09-04.

2. **(RESOLVED)** **Exact marker syntax and whether it accepts a list of tests.**
   - What we know: the `# boundary-fixture:` precedent is a single-value, substring-matched marker.
   - What's unclear: whether any of the 9 true-claim constants above ever need to cite more than one
     enforcing test (spot check: none of the 9 currently cite more than one test each, so a
     single-value marker appears sufficient for the current retrofit).
   - Recommendation: single-value marker unless a specific constant is found needing more during
     implementation.
   - **RESOLVED, and the recommendation was taken.** 11-02-PLAN.md § `<context>` fixes the
     spelling as `# enforced-by: tests/<module>.py::<test_name>` — explicit file plus test
     name, one test per marker line, the line repeatable if a constant ever needs more than
     one. The single-value form is adopted (the spot check held: no constant in the measured
     retrofit cites more than one test); the file half is added so resolution is
     unambiguous. 11-02-PLAN.md Task 2 declares `_ENFORCED_BY_PATTERN` accordingly, and
     11-03-PLAN.md Task 1 resolves both halves against the tree — with
     `::test_a_marker_naming_a_real_test_in_the_wrong_file_is_not_resolved` proving the file
     half is load-bearing rather than decorative.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|---|---|---|---|---|
| Python (bound) | All test/gate code | Yes | 3.12.10 (`./.venv/Scripts/python.exe`) | — |
| pytest | Test execution | Yes | 8.4.2 | — |
| `ast`/`re`/`pathlib` (stdlib) | All new gate logic | Yes | bundled with 3.12.10 | — |

No external/third-party dependency is introduced by this phase. No missing dependency exists.

## Validation Architecture

### Test Framework
| Property | Value |
|---|---|
| Framework | pytest 8.4.2 |
| Config file | `pyproject.toml` (`addopts = ...--basetemp=.pytest-temp`, confirmed pinned — do not use `tmp_path` casually) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -q` (or whatever stem the planner selects, checked against the collision sweep) |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q` |

### Observable Signals
This is a test-tier-only phase; the three observable signal classes are:
1. **Test outcomes** (pass/fail) of the new and modified tests themselves.
2. **Discovered-set equality** — D11-14's glob-derived 8-module oracle compared `==` to the gate's
   own discovered surface.
3. **Marker resolution results** — per marked constant, a three-valued outcome: (a) marker absent
   and a claim-phrase present → ban fires; (b) marker present, named test does not resolve
   (doesn't exist/isn't collected) → resolution failure; (c) marker present, named test resolves but
   does not reference the constant → reference-walk failure; (d) marker present, resolves, and
   references the constant (directly or via a called helper) → pass.

### Non-Vacuity Requirements, By Direction

| Gate component | Leg | Direction | Precedent to model on |
|---|---|---|---|
| D11-02 two-derivation pin | Values agree today | Positive (all 3 streams pass) | Hand-computed above; encode as three parametrized assertions |
| D11-02 mutation control | A mutated adapter `PORT_*` constant turns the new test red | Negative (must fire) | ROADMAP criterion 1's literal text: "observed to fail when an adapter's prefix constant is mutated" — model on `test_portfolio_phase_governance.py:294`'s synthetic-offender idiom, applied to a synthetically mutated code string, not a real file edit |
| D11-08 absence pin | Sweep finds zero real importers today | Positive | `grep`-confirmed ground truth above |
| D11-08 absence pin, non-vacuity | Sweep fires on a synthetic offender that *does* import the module | Negative (must fire) | `test_stream_phase_governance.py:144`'s inline `assert "subprocess" in _import_targets(...)` self-check, adapted to a synthetic source string naming `stream_identity_authority` |
| D11-09/10 citation resolution | 4 legs (invented-prefixed unresolved; real-prefixed resolved; invented-unprefixed unresolved; stem-vs-function discriminates) | Both | Reuse 10-08's four legs verbatim (`test_portfolio_envelope_boundary_agreement.py:2501-2553`) — either by import or structural mirror |
| D11-09/10 name-reference walk | **2 additional legs**: (a) a marker naming a real, resolved test that does **not** reference the constant must be caught; (b) a marker naming a real test that **does** reference the constant (directly or via a called helper, exercising `_called_names_within`'s closure) must pass | Both, explicitly required by D11-10's own text | Leg (a)'s ready-made historical instance is `test_the_reason_vocabularies_do_not_overlap_across_streams` itself (see `## Regression Case: WARNING-1`) — using the real historical test as the negative-leg fixture is stronger evidence than a synthetic one, and is available today without waiting for CONTROL-01 to land |
| D11-13 synthetic false-claim offender | Fires on synthetic source carrying an unmarked claim-phrase before ever pointed at real modules | Negative (must fire), then positive (real modules pass) | The four existing idiom instances, `test_portfolio_phase_governance.py:294,509,695,825` |
| D11-14 discovered-set pin | Glob == hand-declared 8-name set today | Positive | Confirmed: `ls src/hayes_verify/{portfolio,stream}_*.py` yields exactly the 8 named files |
| D11-14 discovered-set pin, non-vacuity | Comparison is not vacuous (10-08's pattern: prove a shrunk/mutated copy is actually caught) | Negative (must fire) | Model on 10-08's leg 1/3 shape — assert a deliberately narrowed in-test copy of the expected set does **not** equal a broader mock discovery, rather than touching the filesystem |

### Historical Regression Cases

1. **Would this design have caught WARNING-1?** Yes, and only because of the name-reference walk,
   not resolution alone — demonstrated directly above (`## Regression Case: WARNING-1`).
   Resolution-only (10-08 verbatim, unmodified) would **not** have caught it; the cited test is
   real and resolves.
2. **Would this design have caught the historical `MODULE_NAME_BY_STREAM`-unread shape?**
   CONTEXT.md accepts **no** — D11-09's claim-scoped detection only fires on constants carrying an
   unmarked claim-phrase; a constant that makes no claim at all and is simply unread is invisible to
   it by design. Recorded here as a **known, accepted limit**, not a defect in this phase's design
   — consistent with CONTEXT.md's own Deferred Ideas framing. (The specific historical instance is,
   separately, already closed — see `## Retrofit Blast Radius`'s spot check.)

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|---|---|---|---|---|
| CONTROL-01 | Two-derivation prefix pin equals the reader's table for all 3 streams; fails on mutation | unit | `./.venv/Scripts/python.exe -m pytest tests/test_stream_portfolio_reader.py tests/test_stream_identity_authority.py -q` | Existing files, new test functions — ❌ Wave 0 (new tests) |
| CONTROL-02 | No production module imports/calls `stream_identity_authority`; two Phase 9 passages agree | unit + written record | `./.venv/Scripts/python.exe -m pytest tests/test_stream_phase_governance.py -k stream_identity_authority -q` (or wherever the planner places the new absence-pin test) | ❌ Wave 0 (new test + doc edits) |
| CONTROL-03 | Every claimed constant across the 8 modules is marker-resolved & reference-verified; synthetic offender caught pre-real-modules | unit | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -q` (name pending planner's D11-12 check) | ❌ Wave 0 (new file) |

### Sampling Rate
- **Per task commit:** the new/modified test file(s) only (`pytest <file> -q`).
- **Per wave merge:** `./.venv/Scripts/python.exe -m pytest -q` (full suite, measured baseline
  510s/1263 tests — see `## Baseline`).
- **Phase gate:** full suite green before `/gsd:verify-work`, plus the worktree preservation check
  (`git status --porcelain | grep -c ...` unchanged at 7 modified / 249 untracked).

### Wave 0 Gaps
- [ ] New assertions in `tests/test_stream_portfolio_reader.py` and/or
      `tests/test_stream_identity_authority.py` for D11-02's two-derivation pin + mutation control
      (CONTROL-01).
- [ ] A new absence-pin test (file TBD by planner) for D11-08 (CONTROL-02).
- [ ] `tests/test_portfolio_enforced_claim_gate.py` (or planner-chosen, collision-checked name) —
      the entire CONTROL-03 gate.
- [ ] No new fixtures or conftest changes anticipated — this phase's tests are self-contained static
      analysis over `src/` and read no external fixture data beyond the real three envelopes already
      built via `read_all_streams()` (used only incidentally, if at all, by CONTROL-03).

## Baseline

`[VERIFIED, full run]` — `./.venv/Scripts/python.exe -m pytest -q` (not collection-only):
```
1263 passed in 510.50s (0:08:30)
```
Exactly matches CONTEXT.md's stated `1263 passed, 0 failed`. Collection-only confirms the same
count (`1263 tests collected in 1.28s`).

Worktree baseline, measured before and after the full run (unchanged):
```
$ git status --porcelain=v1 | grep -c "^ M"   # 7
$ git status --porcelain=v1 | grep -c "^??"   # 249
```
Exactly matches CONTEXT.md's stated 7 modified tracked / 249 untracked.

## Security Domain

### Applicable ASVS Categories

This phase adds no runtime attack surface (no new HTTP endpoint, no new authentication, no new
persisted data, no new external network call) — it is entirely test-tier static analysis over this
repository's own trusted source files, plus two documentation-passage edits. Most ASVS categories
do not apply.

| ASVS Category | Applies | Standard Control |
|---|---|---|
| V2 Authentication | No | No new auth surface |
| V3 Session Management | No | No new session surface |
| V4 Access Control | No | No new access boundary |
| V5 Input Validation | Marginal | The new AST parsers (`ast.parse`) operate only on this repository's own committed source files, never on untrusted external input — standard web input-validation controls do not transfer. The relevant discipline instead is CLAUDE.md's own rule: a `mitigate` disposition needs a named, existing enforcing check |
| V6 Cryptography | No | No cryptographic operation introduced |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---|---|---|
| A comment/docstring asserts an enforcing check that does not exist or does not do what it claims (this phase's own defect class) | Tampering / Repudiation | The gate this phase builds is itself the mitigation; its own non-vacuity legs (above) are what keep it from becoming the next instance of the same defect |
| Bare `python` silently analyses the wrong repository (T-1-28) | Tampering | `./.venv/Scripts/python.exe` in every command this phase's plan writes; no existing sweep enforces this for a new test file's own source (see Premise Conflict #1) — if the plan wants this covered, it must write its own scoped check, following the copy-and-scope convention |
| A false-positive-prone claim-phrase ban silently mis-flags negated or domain-vocabulary prose, training authors to add markers reflexively rather than think about what's actually claimed | Tampering (of the governance signal itself) | Human/agent judgment per hit during the retrofit pass (D11-09's own text already anticipates this); the word-boundary lesson and the two demonstrated false positives above are the concrete evidence to plan against |

## Sources

### Primary (HIGH confidence — direct tree inspection)
- `src/hayes_verify/stream_portfolio_reader.py`, `stream_identity_authority.py`,
  `stream_adapter_{aa4,ruby,cpp3}.py`, `stream_git_object_provider.py`,
  `portfolio_certification_gate.py`, `portfolio_coverage_matrix.py` — read in full or by targeted
  offset/AST walk
- `tests/test_stream_portfolio_reader.py`, `test_stream_identity_authority.py`,
  `test_portfolio_certification_gate.py`, `test_portfolio_coverage_matrix.py`,
  `test_portfolio_purity.py`, `test_portfolio_envelope_boundary_agreement.py`,
  `test_portfolio_phase_governance.py`, `test_stream_phase_governance.py`,
  `test_stream_adapter_{aa4,ruby,cpp3}.py`, `test_aa4_suite_offline.py`,
  `test_aa4_launcher_purity.py`, `test_aa4_suite_lint.py`, `test_d8_closure_interpreter_binding.py`
  — grepped and read at cited line ranges
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-CONTEXT.md`,
  `09-02-PLAN.md`, `09-SECURITY.md` — read at cited ranges
- A live `./.venv/Scripts/python.exe -m pytest -q` run (1263 passed, 510.50s) and a collection-only
  run (1263 collected, 1.28s)
- `git status --porcelain=v1` (worktree baseline, run twice)
- An in-process `./.venv/Scripts/python.exe -c "..."` AST-walk script (read-only, no file writes) to
  enumerate module-level constants and match claim-phrase vocabulary

### Secondary / Tertiary
None used — no WebSearch, Context7, or external-package research was needed for this phase; every
finding traces to a direct, cited read of this repository's own tree.

## Metadata

**Confidence breakdown:**
- Citation accuracy: HIGH — every canonical-refs citation individually verified; two corrections
  documented rather than silently fixed.
- Reusable machinery characterisation: HIGH — exact signatures, line ranges, and non-vacuity legs
  read directly from source.
- Retrofit blast radius: HIGH for the count and per-hit classification produced by the demonstrated
  method; MEDIUM for whether the planner's own eventual vocabulary (Claude's Discretion) produces
  the identical 12 — the method and false-positive lessons transfer regardless.
- Baseline: HIGH — confirmed by a real, complete pytest run, not inferred from a prior record.

**Research date:** 2026-09-04
**Valid until:** Until the tree changes under CONTROL-01/02/03's own edits (i.e., this research is
current-state input to planning this phase, not a stable external fact — expect it to be
superseded by the phase's own SUMMARY once executed). No externally-versioned dependency to expire.
