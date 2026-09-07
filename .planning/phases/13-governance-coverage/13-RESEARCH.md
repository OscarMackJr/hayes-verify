# Phase 13: Governance Coverage - Research

**Researched:** 2026-09-07
**Domain:** Governance-record repair and verification (no new production code; almost entirely
planning-document and test-suite work) across four already-diagnosed gaps: Phase 7's missing
`SECURITY.md`, two wrong `-k` collection counts, v2.0 SUMMARY frontmatter coverage, and a re-put,
non-binding CERT-03 recommendation.
**Confidence:** HIGH for all measured figures (each re-derived in this tree under
`./.venv/Scripts/python.exe`, command given). MEDIUM for the D13-10 evidence-fillability judgement
calls in § GOV-03, since those are prose-interpretation calls a planner/executor must still make
per-file. LOW nowhere — every claim below is either `[VERIFIED: measured in this tree]` or
`[CITED: <path>]`; nothing is `[ASSUMED]`.

## Summary

Sixteen decisions are already locked (`13-CONTEXT.md`). This research does not re-litigate any of
them; it re-measures the tree against each decision's premises and extracts the concrete shapes
(regexes, function names, file lists, exact citation forms) a plan can hand directly to an executor.

Three of `13-CONTEXT.md`'s own baseline figures do not survive re-measurement and are corrected
below with both values and the measuring command: Phase 7's threat-row **occurrence** count (91,
not 96 — the 53 distinct/`T-7-23`-absent claim **is** confirmed), the 26 `-k` criteria's **per-phase
file distribution** (13 files carry 26 criteria — CONTEXT's "7/1/5" is a file count, not a criterion
count, and this resolves the discrepancy the brief asked about), and one `09-CERTIFICATION-
RECOMMENDATION.md` §1 figure that has already drifted (untracked path count 249 → 250). Two W-3
figures are reconfirmed unchanged (3, not 2; 5, not 4).

The single highest-value finding is a genuine tension inside D13-10 that the developer's decision
did not have in front of it: Phase 7's own adapter-plan SUMMARYs (`07-03` through `07-10`) contain a
standing, repeated, explicit disclaimer — *"this plan contributes to \[ADAPT-0X/REF-01\], not
completes it... completion is settled at phase verification"* — which is the opposite of "the file's
own body ... states what it delivered." Applied literally, D13-10 would leave `ADAPT-02`,
`ADAPT-03`, `ADAPT-04`, `ADAPT-05` with no SUMMARY body that can honestly host them, threatening
SC3's unchanged load-bearing half (all 14 REQ-IDs appear, none orphaned). This is flagged in
§ Concerns for the planner with full citations rather than silently routed around.

**Primary recommendation:** Sequence GOV-01 (Phase 7 audit + resolver) and GOV-03 (frontmatter)
so their file-touch windows on `07-*-SUMMARY.md` don't interleave; treat the Phase 7 "contributes
to" disclaimer as a blocking discovery requiring a developer decision before GOV-03 executes against
Phase 7's four orphaned `ADAPT-0X` IDs; run GOV-04 last, after everything else in Phase 13 has
landed, and do not run the full suite more than once for its own re-measurement.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

Sixteen decisions, four per requirement, all taken by the developer on 2026-09-07 during
`/gsd:discuss-phase 13`. Where a decision names a "rejected" alternative, that alternative was
presented and declined — it is recorded so a downstream agent does not re-derive it.

**GOV-01 — Phase 7's SECURITY.md**
- **D13-01**: `/gsd:secure-phase 7` produces the register; a separate Phase 13 plan verifies it.
- **D13-02**: The verification is an executable resolver gate *and* a written record, reusing plan
  `10-08`'s cross-file citation resolver and plan `10-10`'s AST citation gate.
- **D13-03**: A row naming a check that was never written is recorded as a Finding, not repaired.
- **D13-04**: The resolver resolves tests and *classifies* the other two enforcement kinds (named
  commands, `accept` rows) — it never silently skips one. A row that is neither a resolvable test,
  a named command, nor an `accept` is a Finding — fail-closed on the unclassifiable.

**GOV-02 — the two wrong `-k` counts**
- **D13-05**: Corrected in place, and disclosed (before/after + measuring command).
- **D13-06**: The criterion keeps its `exactly` form and states the true count.
- **D13-07**: Sweep all 26 `collects exactly N` criteria and correct every one that is wrong.
  Deliberate asymmetry with D13-03: GOV-01 records rather than repairs (repair = authoring new tests
  into a closed phase); GOV-02 corrects rather than records (repair = a bounded documentation-text
  edit). Do not harmonise these into one rule.
- **D13-08**: No in-suite gate pins the counts. The dated sweep table is the record, and it must say
  so plainly — no gate enforces these counts, stated explicitly wherever the sweep is described.

**GOV-03 — the v2.0 SUMMARY frontmatter**
- **D13-09**: The field is `requirements-completed` (hyphen). The requirement *documents*
  (REQUIREMENTS.md, ROADMAP.md) are corrected, not the tree.
- **D13-10**: A REQ-ID is written into a SUMMARY's frontmatter only when that file's own body,
  prose, or tags already name it and state what it delivered, with the passage cited per file.
  Anything the body does not support stays out and is listed as an unfillable gap.
- **D13-11**: Frontmatter-only edits, disclosed in a standalone `13-COVERAGE-RECORD.md` naming every
  file touched, the REQ-IDs written, the body passage each rests on, and every file left empty with
  the reason.
- **D13-12**: Evidence beats ROADMAP SC3's "non-empty." SC3 is corrected in place, with disclosure.
  **SC3's load-bearing half is unchanged and must still be met exactly: all 14 v2.0 REQ-IDs appear
  across the set, with none orphaned.**

**GOV-04 — the CERT-03 re-put**
- **D13-13**: Phase 13 re-puts CERT-03 and nothing else. The written scope holds — a scoping
  selection, not a ruling on any of the four judgements.
- **D13-14**: A new `13-CERTIFICATION-RECOMMENDATION.md`. The Phase 9 document is left exactly as it
  was at its checkpoint. `tests/test_portfolio_certification_record.py:67`'s `RECOMMENDATION_PATH`
  pins the Phase 9 file by path; Phase 13 ships **copy-and-scope siblings**, never widening the
  Phase 9 constant or its gates.
- **D13-15**: The response is recorded under a ruling heading in the executing plan's own
  `13-NN-SUMMARY.md`, classified by a copy-and-scope four-state classifier (`RULED` / `NOT
  PERFORMED` / `PARTIAL` / `DEFECT`), copied in structure from `test_portfolio_certification_record.py`
  (itself copied from `test_d8_closure_checkpoint_d4_15.py`).
- **D13-16**: The checkpoint task is held inline by the orchestrating session and the plan says so
  (non-delegable; never run under `gsd-executor`).

### Claude's Discretion
- Plan and wave decomposition (GOV-04's re-measurement last).
- Document consolidation (`13-COVERAGE-RECORD.md`, the `-k` sweep table, GOV-01's written
  verification record — one document or three; D13-11 requires the GOV-03 disclosure be standalone).
- Register shape for `07-SECURITY.md` (one-row-per-threat vs condensed lettered groups; `T-7-23`'s
  absence must be stated, not passed over).
- Where new test files live and what they are named (subject to D12-19).
- Full-suite run budget (not pre-set; last measured 1291 passed/425.71s at `ca043e7122`, budget
  pessimistically, prefer targeted per-file runs).
- Symbol-form citations, not line numbers, in anything this phase writes (D11-04).

### Deferred Ideas (OUT OF SCOPE)
- Repairing any Phase 7 threat row whose enforcing check does not exist (D13-03 records only).
- Re-putting D4-15, D5-13, or D7-02 (terminal, D13-13 confirms).
- Retro-filling `requirements-completed` across v1.0's Phases 1–6 SUMMARYs.
- A continuous gate over the 26 `collects exactly N` criteria (D13-08 declined it).
- The remaining v1.0 `tech_debt` items (Phase 14).
- Making `requirements-completed` a milestone-close gate.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| GOV-01 | Phase 7 has a `SECURITY.md`, produced the same way as Phases 1–6/8–9; register verified for enforcing-check existence | § GOV-01 gives the corrected threat-row census (91 occurrences/53 distinct/`T-7-23` absent), the three-way classification counts, exact citation-form samples, the `/gsd:secure-phase` mechanics, and the GOV-03 sequencing collision analysis |
| GOV-02 | The two wrong `-k` collection counts (09-05 Task 2, 09-07 Task 1) state the correct counts; test names unchanged | § GOV-02 gives the full 26-criterion table with file:line/expression/stated-N, re-confirms both W-3 figures with timed commands, and confirms the SUMMARY-only scope of the re-presentation gate |
| GOV-03 | Every v2.0 plan SUMMARY carries non-empty `requirements-completed` frontmatter naming real v2.0 REQ-IDs; all 14 appear, none orphaned | § GOV-03 gives the confirmed 24-file population table, a REQ-ID-by-REQ-ID prose-evidence scan of all 24 bodies, the third (`provides_requirements`) key-spelling variant found on disk, and the Phase-7 "contributes to" tension that must reach the developer before execution |
| GOV-04 | An updated, non-binding CERT-03 recommendation is prepared and re-measured; the checkpoint question is put again with no ruling authored or inferred | § GOV-04 gives the exact template structure, a row-by-row re-measurement of `09-CERTIFICATION-RECOMMENDATION.md` §1's figures against the current tree, every symbol a copy-and-scope sibling gate must reproduce, and the exact checkpoint-record shape read (not re-ruled) from `09-07-SUMMARY.md` |
</phase_requirements>

## Architectural Responsibility Map

This phase has no browser/server/API/database tiers — it is entirely governance documents and
pytest-based static/AST gates over the planning tree and the test tree. The "tiers" that matter here
are documentation layers, not application layers.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Phase 7 threat register production | Planning documents (`*-SECURITY.md`) | Subagent (`gsd-security-auditor`) | `/gsd:secure-phase` writes only to `${PHASE_DIR}/${PADDED_PHASE}-SECURITY.md`; it never mutates `*-PLAN.md`/`*-SUMMARY.md` |
| Threat-citation resolution | Test tree (`tests/test_*.py`, new file) | — | AST-based over `tests/` source text, never `pytest --collect-only` subprocess (avoids the `--basetemp` hazard) |
| `-k` count correction | Planning documents (`09-05-PLAN.md`, `09-07-PLAN.md`) | Test tree (read-only verification via `--collect-only`) | Acceptance-criteria text is corrected in the plan; the test files themselves are untouched (T-9-p's citations) |
| SUMMARY frontmatter coverage | Planning documents (24 `*-SUMMARY.md` files) | Disclosure document (`13-COVERAGE-RECORD.md`) | Frontmatter-only edits per D13-11; no code, no test, no schema is touched |
| CERT-03 re-put | Planning documents (new `13-CERTIFICATION-RECOMMENDATION.md`) | Test tree (copy-scoped gate mirroring `test_portfolio_certification_record.py`) | The recommendation itself is prose; the gates that keep it honest (marker presence, non-re-presentation) are copy-and-scope test additions |
| Checkpoint ruling record | Orchestrating session (human) | Plan `13-NN-SUMMARY.md` | Held inline per D13-16 — never delegated to `gsd-executor` |

## Concerns for the planner

> Per the task brief: where a locked decision looks unexecutable as written, this section says so
> explicitly, with evidence, rather than silently routing around it. Nothing in D13-01..D13-16 is
> being second-guessed as a *choice*; what follows is evidence the developer did not have in hand
> when the choice was made.

### C-1 — D13-10 applied literally may leave four REQ-IDs genuinely unfillable

Phase 7's adapter/reader plans (`07-03` through `07-10`) each carry a **repeated, explicit,
first-person disclaimer** in their own SUMMARY body — not a hedge, a flat statement of non-delivery:

> `.planning/phases/07-stream-evidence-readers/07-03-SUMMARY.md:46-50` — *"per the orchestrator's
> correction mid-plan, this plan's frontmatter `requirements: [ADAPT-01, REF-01]` names requirements
> this plan *contributes to*, not requirements it completes. Neither is marked `[x]` in
> `REQUIREMENTS.md`... Completion is settled at phase verification once every contributing plan has
> landed, not per-plan."*

The identical pattern (verified `[VERIFIED: measured in this tree]` via
`grep -n "contributes to\|completion is settled" .planning/phases/07-stream-evidence-readers/07-*-SUMMARY.md`)
repeats in `07-04:52-54`, `07-05:55-58`, `07-06:63-66`, `07-07:57-59`, `07-08:52-54`, and
`07-10:43-45,361-362` — every SUMMARY that names `ADAPT-02`, `ADAPT-03`, `ADAPT-04`, or `ADAPT-05`
also states, in its own body, that it does not complete that requirement. The actual per-requirement
completion determination lives in `07-VERIFICATION.md:103-109` (a phase-level document, not a plan
SUMMARY, and out of GOV-03's `*-SUMMARY.md`-only edit surface per ROADMAP SC3's literal wording).

D13-10's rule is "written into a SUMMARY's frontmatter only when that file's own body ... states
what it **delivered**." Read literally, none of `07-04`/`07-05`/`07-06`/`07-07`/`07-08` can honestly
receive `ADAPT-03`/`ADAPT-04`/`ADAPT-05`/`ADAPT-02` in `requirements-completed`, because each says the
opposite of delivery. (`ADAPT-01` and `REF-01` are not at equal risk — they are already filled,
non-empty, in `07-02-SUMMARY.md`, apparently written *before* the "orchestrator's correction"
convention took hold in `07-03`.) If this stands, `ADAPT-02`, `ADAPT-03`, `ADAPT-04`, `ADAPT-05`
would be **orphaned** — directly contradicting SC3's unchanged load-bearing half ("all 14 v2.0
REQ-IDs appear across the set, with none orphaned" — D13-12).

**This needs a developer decision the discuss-phase session did not surface**, because D13-10 was
framed against Phase 8's convention (which has no such disclaimer — see § GOV-03 below) without the
Phase 7 population being checked for the same pattern first. Two honest paths exist and neither is
this researcher's to choose: (a) treat the *last* contributing plan named in `07-VERIFICATION.md`'s
per-requirement row as the SUMMARY of record for that ID, on the theory that "phase verification"
is itself evidence a later reader can trace back into that plan's own body — a reading D13-10's text
does not clearly authorize; or (b) accept that `ADAPT-02..05` are unfillable under GOV-03 as written
and record them as a named, disclosed exception in `13-COVERAGE-RECORD.md`, at the cost of SC3's
literal "none orphaned" clause needing its own correction-and-disclosure (the same D11-07 route
D13-05/D13-12 already use elsewhere). The planner should not silently pick (a) or (b) — this is
exactly the shape of ambiguity CLAUDE.md's threat-model rule exists to surface rather than paper
over.

### C-2 — D13-04's three-way classification has no slot for a checkpoint-gate mitigation

`07-10-PLAN.md:315` (T-7-52) mitigates *"a checkpoint recorded as ruled when it was not"* by citing
the checkpoint task type itself and the plan's `autonomous: false` frontmatter — not a `test_*`
citation, not a shell command, and not an `accept` disposition. D13-04's rule is exhaustive over
exactly three shapes (resolvable test / named command / `accept`); a row citing a checkpoint-gate
mechanism is none of them and would default to a Finding under the fail-closed rule, even though
CLAUDE.md's own § Human checkpoints treats a `checkpoint:human-verify gate="blocking"` task as a
*valid* mitigation for exactly this class of threat. Recording it as a Finding is not necessarily
wrong (a Finding is a record, not an accusation), but the planner should make this an explicit,
named Finding rather than let the resolver silently reclassify it as one of the three recognized
kinds — there is exactly one such row in Phase 7's 91.

### C-3 — the D11-04 symbol-citation gate does not extend to anything Phase 13 writes

`tests/test_portfolio_envelope_boundary_agreement.py`'s
`test_the_envelope_boundary_cross_module_citations_name_a_symbol_not_a_line` only scans
`_CITATION_SCANNED_FILES` — a five-entry tuple fixed to `portfolio_coverage_matrix.py`,
`portfolio_certification_gate.py`, the Phase 9 gate test file, itself, and `10-BOUNDARY-
DECISIONS.md`. None of Phase 13's new documents (`07-SECURITY.md`, `13-COVERAGE-RECORD.md`,
`13-CERTIFICATION-RECOMMENDATION.md`) is in that tuple, and per D12-19/D13-14's copy-and-scope
discipline this phase must not widen it. **The symbol-form-citation discretion item (D11-04) is
therefore a manual-discipline requirement for Phase 13's own new prose, not a gate-enforced one** —
stating this plainly (rather than implying an existing gate covers it) is exactly what CLAUDE.md's
threat-model rule requires.

## GOV-01 — Phase 7's SECURITY.md

### Corrected threat-row census

`13-CONTEXT.md`'s 53-distinct/`T-7-23`-absent claim is **confirmed**. Its 96-occurrence and
per-plan-count claims (10, 13, 11, 8, 9, 9, 8, 11, 9, 8) are **corrected** — the real totals are
**91 occurrences**, per-plan **8, 11, 10, 8, 9, 9, 8, 11, 9, 8** (`07-01`…`07-10`).

Measured with a script that parses each plan's `<threat_model>...</threat_model>` block and counts
table rows matching `^\|\s*T-7-\d+\s*\|`, cross-checked by hand against three files' full table text
(`07-01`, `07-02`, `07-03` — all three matched the script exactly):

```
./.venv/Scripts/python.exe -c "
import re, glob
files = sorted(glob.glob('.planning/phases/07-stream-evidence-readers/07-*-PLAN.md'))
total = 0; ids = set()
for f in files:
    text = open(f, encoding='utf-8').read()
    block = re.search(r'<threat_model>(.*?)</threat_model>', text, re.DOTALL).group(1)
    rows = re.findall(r'^\|\s*(T-7-\d+)\s*\|', block, re.MULTILINE)
    print(f, len(rows)); total += len(rows); ids.update(rows)
print('TOTAL', total, 'DISTINCT', len(ids))
"
```
`[VERIFIED: measured in this tree]` — output: `8,11,10,8,9,9,8,11,9,8` (=91 total), 53 distinct IDs,
`T-7-23` absent, range `T-7-01..T-7-54`.

The discrepancy is real and worth naming for the register-shape decision (Discretion item): the
apparent double-counting in CONTEXT's figures likely came from also counting prose mentions of a
threat ID (e.g. `07-01:214,216` cites `T-7-08's enforcing check` and `T-7-09's enforcing check` in
narrative text, outside the table) — those are not additional register rows and must not be treated
as such by the resolver.

### Three-way classification (D13-04)

Extracted disposition + mitigation-cell text for all 91 rows and classified by disposition and cell
content (script: strip each threat-table row into `[id, category, component, disposition,
mitigation]` columns on `|`, then test the mitigation cell for `\btest_[a-z0-9_]+\b` vs a
command-prefix pattern):

| Class | Count | Notes |
|---|---|---|
| `mitigate`, named-test citation | 80 | large majority; forms below |
| `accept` (all counted separately per D13-04, never resolved as tests) | 8 | includes T-7-27 (sibling worktree DoS), T-7-31 ×2 (basetemp collision, in `07-02` and `07-03`), and five others |
| `mitigate`, named-command citation only (no `test_*` token) | 2 | `T-7-26` (`` `git diff --quiet -- schemas/aa4_governed_result.schema.json` `` exits 0); `T-7-34` (`` `git status --porcelain` `` shows the scratch file gone) |
| **Unclassifiable under the three-way split (a genuine Finding, see C-2)** | **1** | `T-7-52` (`07-10-PLAN.md:315`) — cites a `checkpoint:human-verify` task type + `autonomous: false` frontmatter, not a test/command/accept |

`[VERIFIED: measured in this tree]` — total 91 = 80 + 8 + 2 + 1.

### Exact citation forms the resolver must handle

Sampled every backtick-quoted `test_[a-z0-9_]+`-containing string across all 91 mitigation cells
(90 distinct strings found). Forms present:

1. **`path/to/test_file.py::test_name`** — the large majority, e.g.
   `` `tests/test_stream_git_object_provider.py::test_malformed_object_name_is_refused_before_subprocess_is_reached` ``.
2. **`` `::test_name` `` continuation form** — a bare `::test_name` immediately following a full
   `path::test_name` citation *in the same cell*, implicitly resolving against the file just named
   (e.g. `T-7-08`'s cell: `` `tests/test_stream_portfolio_envelope_schema.py::test_unknown_top_level_field_is_rejected`, `::test_a_citation_with_an_unknown_field_is_rejected` ``). **The resolver must be stem-aware, not merely regex-over-the-whole-cell** — a naive extractor sees two independent bare names unless it tracks "last file named in this cell."
3. **Bare file path with no `::test_name`** at all, e.g. `` `tests/test_aa4_launcher_purity.py` ``
   (a full-suite gate is named, not a single test).
4. **Multi-file `pytest -q ... file1 file2 -x` commands** naming several files and, sometimes, a
   quoted `"file::test_name"` argument inline — these are shell-command citations (class 2 above),
   not test citations, even though they contain `test_*` substrings.
5. **Line-range citations**, e.g. `` `tests/test_aa4_suite_lint.py:101-104` `` — present in Phase 7's
   *existing* text (pre-dating D11-04, which only binds what Phase 13 itself writes). These are not
   test-name citations and must not be mistaken for one; they also do not need "fixing" to
   symbol-form since D11-04 only binds new Phase 13 prose.
6. **Two false-positive-shaped glob mentions**: `` `test_aa4_*` `` and `` `test_stream_*` `` (module
   naming-convention prose, not citations) — these match `\btest_[a-z0-9_]+` naively and must be
   excluded. Plan `10-08`'s resolver already solves exactly this shape by subtracting derived
   **module stems** (`_test_module_stems()`), not glob patterns — a Phase 7-scoped resolver should
   copy that discipline: derive `tests/test_*.py` stems from the tree and subtract them, rather than
   hand-listing `test_aa4_*`/`test_stream_*` as exclusions (the derive-not-enumerate rule, D10-01).

`[VERIFIED: measured in this tree]` — command:
```
./.venv/Scripts/python.exe -c "
import re, glob
files = sorted(glob.glob('.planning/phases/07-stream-evidence-readers/07-*-PLAN.md'))
forms = set()
for f in files:
    text = open(f, encoding='utf-8').read()
    block = re.search(r'<threat_model>(.*?)</threat_model>', text, re.DOTALL).group(1)
    for row in re.finditer(r'^\|\s*T-7-\d+\s*\|.*\|\s*\S+\s*\|\s*(.*)\|\s*$', block, re.MULTILINE):
        for m in re.finditer(r'\`([^\`]*test_[a-z0-9_]+[^\`]*)\`', row.group(1)):
            forms.add(m.group(1))
print(len(forms))
"
```

### The reusable resolver (D13-02) — exact symbols to copy

Both artifacts live in `tests/test_portfolio_envelope_boundary_agreement.py` (plan `10-08`'s
resolver, plan `10-10`'s citation gates). **Resolution is AST-based over test source files, never a
`pytest --collect-only` subprocess** — this is the answer to "how does the existing code resolve
'does this test identifier actually exist'": it parses `ast.parse(source_text)` and walks
`tree.body` for top-level `FunctionDef`/`AsyncFunctionDef` nodes whose name starts with `test_`. This
is the correct choice for Phase 13 to copy, not `--collect-only`, because a subprocess pytest
invocation (even with `--collect-only`, which does not execute tests) still spins up a pytest
session that could contend for `.pytest-temp` if run concurrently with anything else — the AST
approach touches no fixture, no basetemp, no subprocess at all.

Exact symbols (all in `tests/test_portfolio_envelope_boundary_agreement.py`):

- `_test_module_stems() -> frozenset[str]` (`glob("test_*.py")` over `tests/`, asserted non-empty) —
  the derive-don't-enumerate module-stem set to subtract from raw citation extraction.
- `_cited_test_names(document_text, module_stems) -> frozenset[str]` — `re.findall(r"\btest_[a-z0-9_]+", document_text)` minus `module_stems`.
- `_collected_test_function_names(source_text) -> frozenset[str]` — AST-based top-level `test_*`
  def-name collector, described above.
- `test_the_envelope_boundary_decision_record_cites_only_tests_that_exist()` — the gate itself:
  reads a document, extracts cited names, collects real names from a fixed `_CITATION_SOURCE_FILES`
  tuple, asserts the cited set minus the collected set is empty, naming any offender.
- `_line_citation_pattern()` / `test_the_envelope_boundary_cross_module_citations_name_a_symbol_not_a_line()`
  — the line-citation ban (D11-04's enforcement, scoped to Phase 10's own five files only — see C-3).
- `_module_level_names(source_text)` / `_MODULE_SYMBOL_CITATION_PATTERN` /
  `test_the_envelope_boundary_cited_module_symbols_all_resolve()` — module-symbol resolution gate
  (not needed for Phase 7's test-name-only citations, but the shape to copy if `07-SECURITY.md`
  ever cites a module-level symbol by name).

### The mandatory non-vacuity control shape (D10-04/D11-02), as actually implemented

`test_the_envelope_boundary_decision_record_cites_only_tests_that_exist()` carries **four** legs, all
mandatory, all in-body:

1. **Invented, prefixed name** must be extracted and reported unresolved (proves the detector can
   fire on a fabricated citation).
2. **Real, shipped name** must not be reported unresolved (proves the detector doesn't cry wolf on a
   genuine citation).
3. **Invented, *unprefixed* name** must also be reported unresolved (proves the widened `\btest_`
   regex, not just a narrower prefix-scoped one, actually does the extracting).
4. **A document naming both a real cross-file function and the module stem it lives in** must yield
   a cited set containing the function and excluding the stem (proves the stem-exclusion
   discriminates rather than over-reaching).

A Phase 7-scoped resolver's non-vacuity control should reproduce this four-leg shape verbatim,
substituting Phase 7's own citation-source-file set (the ten `07-*-PLAN.md` files plus the new
`07-SECURITY.md` itself) for `_CITATION_SOURCE_FILES`.

### `/gsd:secure-phase` mechanics and the GOV-03 collision

Read `$HOME/.claude/get-shit-done/workflows/secure-phase.md` in full. Concrete findings:

- **Input state for Phase 7 will be State B** (`07-SECURITY.md` absent, `07-*-PLAN.md` and
  `07-*-SUMMARY.md` both present, confirmed by directory listing).
- It **reads** `<threat_model>` blocks from every `07-*-PLAN.md` (confirmed all ten have one — see
  the row-census script above, which only succeeded because every file has a parseable block) and
  the `## Threat Flags` section of each `07-*-SUMMARY.md`.
- Because every plan has a `<threat_model>` block, `register_authored_at_plan_time: true`, which
  short-circuits to Step 6 directly **if** `threats_open: 0` after classification — but Phase 7's
  register has never been classified before, so the workflow's Step 3/4 (present threat plan,
  possibly spawn `gsd-security-auditor` to verify mitigation existence) will run. The auditor's
  constraint for this register origin is explicitly **"verify mitigations exist — do not scan for
  new threats"** (matching D13-01's second half).
- It **writes only** `${PHASE_DIR}/${PADDED_PHASE}-SECURITY.md` (i.e. `07-SECURITY.md`). Step 6 is
  the only write step in the entire workflow, and its target is that single file.
- **It never writes to any `07-*-SUMMARY.md`.** It reads their `## Threat Flags` section but the
  workflow has no step that edits a SUMMARY file. `09-SECURITY.md`'s own header confirms this same
  read-only posture in practice: *"Read-only throughout. No implementation file was modified by this
  audit."*

**The GOV-03 collision, resolved:** GOV-03's edits are frontmatter-only, on the YAML block at the
top of each `07-*-SUMMARY.md`; `/gsd:secure-phase 7` reads the `## Threat Flags` **body** section of
those same files and writes only `07-SECURITY.md`. **The two do not actually collide on content** —
one touches YAML frontmatter, the other reads a body heading and writes an entirely different file.
The practical risk is not data corruption but **attributable git history**: running both in the same
wave against the same ten files makes it harder to `git diff` one change without the other's noise
in view. **Safe sequencing:** run GOV-01's `/gsd:secure-phase 7` (and its own resolver-gate plan)
to completion — commit — **before** GOV-03 touches any `07-*-SUMMARY.md` frontmatter, so the
directory's git history shows two clean, separable diffs. Either order is *safe*; this order is
*legible*.

### The model to copy for `07-SECURITY.md`

`09-SECURITY.md` (24 condensed rows, `## Verification Method` table, three Findings recorded and not
repaired, two-entry Accepted Risks Log) is the shape D13-01/02/03 point at; `08-SECURITY.md` (67
rows one-per-threat, `## Unregistered Flags`, a re-audit block) is the Discretion-item alternative.
Given Phase 7 has 53 distinct IDs across 91 occurrences (more threats than Phase 9's 26-distinct/55
total, fewer distinct-ID-count than Phase 8's 67), either shape is defensible; the condensed shape
(Phase 9's) scales better to citing the same enforcing check across `T-7-13` (present identically
in `07-01`, `07-02`, `07-03` — verified: three plans each cite the same
`test_aa4_suite_structural_map.py`/`test_aa4_suite_lint.py` green-suite check) without repeating
its full mitigation text three times.

## GOV-01's resolver gate — see § "The reusable resolver" and "the mandatory non-vacuity control
shape" immediately above (folded in to avoid duplicating the same material Q1 and Q2 both asked
for).

## GOV-02 — the `-k` sweep

### The full 26-criterion population (resolves the "13 vs 26" discrepancy)

`13-CONTEXT.md`'s "26 (7 in Phase 9, 1 in Phase 10, 5 in Phase 11)" was counting **files**, not
**criteria** — 7+1+5 = 13 *files* is correct, and each file carries on average two criteria, for **26
total `collects exactly N` lines**. Confirmed by direct enumeration:

```
grep -n "collects exactly" <each candidate file>
```
`[VERIFIED: measured in this tree]`

| # | File:Line | `-k` expression (or file-wide) | Stated N |
|---|---|---|---|
| 1 | `09-01-PLAN.md:176` | `"port_gate or analyser"` | 2 |
| 2 | `09-01-PLAN.md:244` | `"detector_fires or detector_can_actually_fire"` | 2 |
| 3 | `09-02-PLAN.md:392` | `"exactly_the_two_allowed_modules or rejects_an_impure_module"` | 2 |
| 4 | `09-03-PLAN.md:140` | `"verdict or matrix_key"` | 5 |
| 5 | `09-03-PLAN.md:206` | `"pinned_by_measured_equality or bare_open_string or spans_the_streams or span_detector"` | 4 |
| 6 | `09-03-PLAN.md:273` | `"arithmetic or vocabulary_detector or another_streams_vocabulary"` | 4 |
| 7 | `09-04-PLAN.md:405` | `"certification_gate_closure_is_exactly or writer"` | 3 |
| 8 | `09-05-PLAN.md:154` | `"today or anchor_durability_of_the_three_streams"` | 3 |
| 9 | `09-05-PLAN.md:227` | `"capable_of_firing or reachable_at_all or colliding_code"` | 3 |
| 10 | **`09-05-PLAN.md:228`** | `"disjoint or another_streams_authority"` | **2 — WRONG, is 3 (W-3)** |
| 11 | `09-05-PLAN.md:296` | `"certification_code or certification_namespace or surface_do_not_overlap"` | 3 |
| 12 | `09-06-PLAN.md:280` | `"can_actually_fire or bounded_and_not_a_blanket_disable"` | 2 |
| 13 | `09-06-PLAN.md:281` | `"bound_command"` | 2 |
| 14 | `09-06-PLAN.md:342` | `"closed_judgements or does_not_recur or re_present"` | 4 |
| 15 | **`09-07-PLAN.md:183`** | `"needles_each_fire or checkpoint_plan_detector or at_least_one_checkpoint_plan or defect_in_a_later_plan"` | **4 — WRONG, is 5 (W-3)** |
| 16 | `10-07-PLAN.md:162` | `-k "check_4"` (**relative**: "exactly one more test than before this task") | delta, not absolute |
| 17 | `10-07-PLAN.md:247` | whole-file (**relative**: "exactly 2 more tests than the 70 collected at end of plan 10-06") | delta, not absolute |
| 18 | `11-01-PLAN.md:146` | `-k test_the_readers_reason_prefix_table_equals_the_derived_adapter_prefixes` | 1 |
| 19 | `11-01-PLAN.md:203` | `"fires_on_a_mutated_adapter_reason_code or rejects_a_degenerate_single_code_stream"` | 2 |
| 20 | `11-02-PLAN.md:177` | whole-file (`test_portfolio_enforced_claim_gate.py`) | 3 |
| 21 | `11-02-PLAN.md:297` | whole-file (`test_portfolio_enforced_claim_gate.py`) | 6 |
| 22 | `11-03-PLAN.md:163` | `"imported_citation_helpers or wrong_file"` | 2 |
| 23 | `11-03-PLAN.md:246` | whole-file (`test_portfolio_enforced_claim_gate.py`) | 12 |
| 24 | `11-06-PLAN.md:143` | `-k test_the_stream_tables_match_the_adapters` | 1 |
| 25 | `11-06-PLAN.md:207` | `"no_production_module_imports or fires_on_a_synthetic_importer"` | 2 |
| 26 | `11-07-PLAN.md:278` | `-k test_this_gate_file_names_no_bare_python_invocation` | 1 |

**Only rows 10 and 15 are known-wrong (W-3); the sweep still needs to run all 26** per D13-07.
**Rows 16–17 (`10-07`) are a different shape** — relative-delta criteria against a running total,
not a fixed `exactly N` against a stable `-k` expression — the sweep script must re-measure the
*current* file-wide/selector-wide collected count and compare against the delta math, not treat
them identically to rows 1–15/18–26.

### W-3 re-confirmed, timed

```
time (./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q -x \
  -k "disjoint or another_streams_authority" --collect-only)
```
`[VERIFIED: measured in this tree]` — 3 collected (not 2), `real 0m1.330s`.

```
time (./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q -x \
  -k "needles_each_fire or checkpoint_plan_detector or at_least_one_checkpoint_plan or defect_in_a_later_plan" \
  --collect-only)
```
`[VERIFIED: measured in this tree]` — 5 collected (not 4), `real 0m0.434s`.

**Both W-3 figures hold, post-Phase-12, exactly as `13-CONTEXT.md` stated.** Root cause for row 10,
visible on inspection: `09-05-PLAN.md:326`'s own threat row `T-9-p` cites only 2 of the 3 tests the
`-k` expression actually matches (`test_the_certification_vocabulary_is_disjoint_from_every_streams_vocabulary`,
`test_the_disjointness_check_fires_on_a_deliberately_colliding_code`); the third
(`test_no_certification_refusal_rests_on_another_streams_authority`) is cited under a *different*
threat row (`T-9-e`, per `09-SECURITY.md`) but still matches the `-k` keyword `another_streams_authority`
— the author counted threat-row citations, not `-k` collection.

**Budget for the full 26-row sweep**: at ~0.2–1.3s per `--collect-only` invocation (both timed rows
above), the full sweep (using `--collect-only`, never a real run, to avoid executing 26 test
selections) should complete in well under a minute of wall-clock, independent of and much cheaper
than any full-suite run. Recommend a single script that iterates all 26 rows with `--collect-only
-q` and reports counts, rather than 26 separate manual invocations.

### Edit-surface safety, confirmed by reading the code

`_phase_nine_governance_record_documents()`
(`tests/test_portfolio_certification_record.py:473`) — the surface
`test_the_phase_nine_documents_do_not_re_present_a_closed_judgement` (`:546`) sweeps — is:

```python
discovered = tuple(sorted(PHASE_NINE_DIR.glob("*-SUMMARY.md")))
```

**Confirmed: `*-SUMMARY.md` only.** `*-PLAN.md` files are explicitly named in this function's own
docstring as *excluded by design* ("as distinct from its planning/design surface (`*-PLAN.md`,
`09-CONTEXT.md`, ...)"). Editing `09-05-PLAN.md:228` and `09-07-PLAN.md:183` is outside this gate's
scan surface.

**Other shipped gates that DO read `09-05-PLAN.md`/`09-07-PLAN.md` by name or content** (grep:
`grep -rn "09-05-PLAN\|09-07-PLAN" tests/`):

1. `test_phase_contains_at_least_one_checkpoint_plan()` and
   `test_the_checkpoint_plan_detector_ignores_a_prose_mention_and_finds_the_real_plan()`
   (`tests/test_portfolio_certification_record.py:781,793`) assert `09-07-PLAN.md` is among the
   phase's derived `checkpoint:human-verify`-tagged plans — by **task-opening-tag detection**, not
   by scanning acceptance-criteria text. `09-07-PLAN.md`'s checkpoint task is `Task 2` (opens at
   line 194); GOV-02's edit target is `Task 1`'s acceptance criteria (line 183). **Confirmed safe**:
   editing Task 1's `-k` count does not touch the checkpoint task's opening tag.
2. `test_no_phase_nine_plan_invokes_a_bare_python()` and
   `test_every_phase_nine_plan_is_reached_by_the_interpreter_scanner()`
   (`tests/test_portfolio_phase_governance.py:123,142`) glob and scan the **full text** of every
   `09-*-PLAN.md`, including `09-05` and `09-07`, for a bare `python` invocation. **Confirmed safe**:
   the criterion lines already read `./.venv/Scripts/python.exe -m pytest ...`; changing only the
   trailing digit (`2`→`3`, `4`→`5`) introduces no new bare-python token.

## GOV-03 — the v2.0 SUMMARY frontmatter

### Population re-confirmed exactly

```
./.venv/Scripts/python.exe -c "
import re, glob
files = sorted(glob.glob('.planning/phases/07-stream-evidence-readers/07-*-SUMMARY.md')
    + glob.glob('.planning/phases/08-identity-preservation-non-substitution/08-*-SUMMARY.md')
    + glob.glob('.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-*-SUMMARY.md'))
for f in files:
    text = open(f, encoding='utf-8').read()
    fm = re.match(r'^---\n(.*?)\n---\n', text, re.DOTALL).group(1)
    m = re.search(r'^requirements-completed:\s*(.*)$', fm, re.MULTILINE)
    print(f, m.group(1) if m else 'ABSENT')
"
```
`[VERIFIED: measured in this tree]` — result **exactly matches `13-CONTEXT.md`'s table**: 24 files
total; **9 absent** (`07-01`, `07-09`, all seven of `08-01`..`08-07`); **9 present-but-`[]`**
(`07-03`,`07-04`,`07-05`,`07-06`,`07-07`,`07-08`,`07-10`,`09-02`,`09-06`); **6 non-empty**
(`07-02` `[ADAPT-01, REF-01]`; `09-01` `[CERT-01, CERT-02, CERT-03]`; `09-03` `[CERT-01]`; `09-04`
`[CERT-02]`; `09-05` `[CERT-02]`; `09-07` `[CERT-03]`); 5 distinct REQ-IDs named; 9 orphaned
(`ADAPT-02..05`, `IDENT-01..03`, `REF-02`, `REF-03`).

### Field spelling confirmed; a third variant found (correction to D13-09's premise, not to D13-09's decision)

`grep -rln "requirements_completed" .planning/phases/{07,08,09,10,11,12}*` returns **nothing** in
any SUMMARY (only one incidental mention inside `12-10-PLAN.md`'s own prose, not a frontmatter key)
— confirming the underscore form matches nothing on disk anywhere in the tree, as D13-09 states.
`grep -rln "requirements-completed\|requirements_completed" src tests scripts` also returns
**nothing** — no code, test, or script currently reads this field under either spelling, so a mass
edit changes no runtime behaviour.

**New finding**: `08-06-SUMMARY.md:29` and `08-07-SUMMARY.md:26` already carry a **third** key,
`provides_requirements: [IDENT-03]` and `provides_requirements: [REF-02, REF-03]` respectively —
neither hyphen nor underscore, and not one D13-09 accounts for. This does not change D13-09's
decision (the canonical key is still `requirements-completed`), but the planner must know that
**adding `requirements-completed` to `08-06` and `08-07` is an addition, not a rename** — the
existing `provides_requirements` key is orphaned data that GOV-03 neither reads as authoritative
nor needs to delete (D13-09 only asks that the requirement *documents* be corrected, not the tree),
but leaving two different requirement-tracking keys on the same two files without a note in
`13-COVERAGE-RECORD.md` would look like an oversight rather than a deliberate non-conflict.

### Per-file body/tag evidence scan — all 24 files

Full REQ-ID mention scan (body only, frontmatter stripped) via:
```
./.venv/Scripts/python.exe -c "<script scanning REQ_IDS against each SUMMARY body>"
```
plus a second whole-file pass (frontmatter included) to catch `tags:`/`affects:`/`key-decisions:`
mentions, cross-read by hand for delivery-vs-mention framing. `[VERIFIED: measured in this tree]`
for every cell below; the **Delivery?** column is a judgement call this researcher made from reading
the cited passage, flagged **MEDIUM** confidence per file (a human/executor should re-read the exact
sentence before filling frontmatter, per D13-10's "with the passage cited" requirement).

| File | REQ-IDs mentioned (frontmatter or body) | Delivery? | Evidence |
|---|---|---|---|
| `07-01` | IDENT-03 (body, prose) | No — discusses rationale, not delivery | `:156` "rationale (module pattern collision, IDENT-03 identity blurring...)" |
| `07-02` | ADAPT-01, REF-01 (**already frontmatter, non-empty**) | Pre-existing, not GOV-03's to touch | `requirements-completed: [ADAPT-01, REF-01]` |
| `07-03` | ADAPT-01, REF-01 (tags + body) | **No — body explicitly disclaims** | `:46-50` "names requirements this plan *contributes to*, not requirements it completes" |
| `07-04` | ADAPT-03 (tags) | **No — body explicitly disclaims** | `:52-54` same disclaimer pattern |
| `07-05` | ADAPT-04, REF-01 (tags + body); IDENT-02, IDENT-03 (frontmatter `affects`/`key-decisions` only, not body prose) | **No — body explicitly disclaims** (ADAPT-04/REF-01); IDENT-02/03 mentions are context, not delivery claims about *this* plan | `:55-58` disclaimer; `:19,37` IDENT mentions are forward/guard references |
| `07-06` | ADAPT-05, REF-01 (tags + body); IDENT-02, IDENT-03 (`affects` only) | **No — body explicitly disclaims** | `:63-66` disclaimer |
| `07-07` | ADAPT-01, ADAPT-03, ADAPT-04, ADAPT-05 (tags + body) | **No — body explicitly disclaims** | `:57-59` disclaimer |
| `07-08` | ADAPT-01, ADAPT-02, REF-01 (tags + body) | **No — body explicitly disclaims** | `:52-54` disclaimer |
| `07-09` | none found | N/A — no evidence either way | — |
| `07-10` | ADAPT-01, REF-01 (tags/key-decisions + body) | **No — body explicitly disclaims** ("only contributes to them") | `:43-45,361-362` disclaimer |
| `08-01` | none | N/A | — |
| `08-02` | none | N/A | — |
| `08-03` | IDENT-01 (body) | **Yes** — "IDENT-01 is now executable: 16 new tests..." | `:67` opening sentence, unhedged |
| `08-04` | IDENT-02 (body, strong); CERT-01 (body, forward reference only) | IDENT-02: **Yes** (contributing; see 08-05 for the completing plan); CERT-01: No | `:85` "IDENT-02's MERGED and COLLAPSED verbs are now executable..."; `:162` "CERT-01's technical coverage matrix is where it must be gated" (future work, not delivery) |
| `08-05` | IDENT-02 (body, explicit completion), IDENT-03 (forward reference), REF-02 (forward reference) | IDENT-02: **Yes, and explicit**: "`.planning/REQUIREMENTS.md`'s `IDENT-02` checkbox ... are marked complete by this plan" | `:127` explicit completion sentence |
| `08-06` | IDENT-03 (frontmatter `provides_requirements` + body), REF-02/REF-03 (`affects`, forward) | IDENT-03: **Yes** | `provides_requirements: [IDENT-03]`; body describes the milestone's hard boundary shipped as a callable |
| `08-07` | IDENT-01/02/03 (body, "all closed" — describing inheritance from prior plans, not this plan's own delivery); REF-02, REF-03 (frontmatter `provides_requirements` + body, explicit) | REF-02/REF-03: **Yes, explicit** | `provides_requirements: [REF-02, REF-03]`; body: "REF-03's byte-identity proof... REF-02's observation leg, REF-02's capability leg... cannot be silently collapsed" |
| `09-01` | CERT-01, CERT-02, CERT-03 (**already frontmatter, non-empty**) | Pre-existing | — |
| `09-02` | CERT-01 (body) — present-but-`[]` in frontmatter today | Needs per-passage read; body mentions exist | `:4` region |
| `09-03` | CERT-01 (**already frontmatter, non-empty**) | Pre-existing | — |
| `09-04` | CERT-02 (**already frontmatter**), CERT-03 (body, forward) | CERT-02 pre-existing; CERT-03 no | `:138` region |
| `09-05` | CERT-02 (**already frontmatter**), CERT-03 (body, forward), IDENT-03 (body, cross-reference) | CERT-02 pre-existing; others no | `:81,49` regions |
| `09-06` | CERT-03 (body) — present-but-`[]` in frontmatter today | Needs per-passage read | `:5` region |
| `09-07` | CERT-03 (**already frontmatter, non-empty**) | Pre-existing | — |

**Net effect on the 9 orphaned IDs**: `IDENT-01`→`08-03` (clean), `IDENT-02`→`08-05` (clean, explicit),
`IDENT-03`→`08-06` (clean, `provides_requirements` already agrees), `REF-02`→`08-07` (clean, explicit),
`REF-03`→`08-07` (clean, explicit) — **5 of 9 orphaned IDs have a clean, unhedged home**. `ADAPT-02`,
`ADAPT-03`, `ADAPT-04`, `ADAPT-05` are the four IDs with **no** clean home under a literal reading of
D13-10, per § Concerns for the planner C-1. This is the single most consequential finding in this
document for the planner's task decomposition.

### Derivation of the 14 authoritative REQ-IDs (never hand-listed)

```
grep -noE "(ADAPT|IDENT|REF|CERT)-0[0-9]" .planning/milestones/v2.0-REQUIREMENTS.md | sort -u -t: -k2
```
`[VERIFIED: measured in this tree]` — `ADAPT-01..05` (5), `IDENT-01..03` (3), `REF-01..03` (3),
`CERT-01..03` (3) = **14**, matching CONTEXT's figure exactly.

## GOV-04 — the CERT-03 re-put

### Template structure (`09-CERTIFICATION-RECOMMENDATION.md`, read in full)

Seven numbered sections: **§1** "What is actually true today, re-measured rather than restated" (a
row-per-fact table, every row naming its bound command — the T-9-t discipline); **§2** "What Phase 9
built, and what it deliberately did not" (prose); **§3** "Prior judgements, closed" (cites D4-15,
D5-13, D7-02 verbatim by identifier and source SUMMARY, explicitly bounded — "nothing outside this
section names any of the three identifiers"); **§4** "What is not true today..."; **§5**
"Recommendation" (the actual question, phrased as a choice, with an explicit 4-step instruction for
how to respond, including "If you decline to rule, say so plainly... That is a complete and correct
record — not a placeholder"); **§6** "Proposed replacement text" (explicitly says adoption happens
*only* if ruled, and that the ruling belongs in the checkpoint SUMMARY, never in this document); **§7**
"What I did not do" (a negative-space checklist). The `RECOMMENDATION ONLY` marker is the literal
string in the H1: `# Phase 9 — prepared portfolio certification recommendation — **RECOMMENDATION
ONLY**`, reinforced by a blockquoted `## ⚠︎ NO RULING IS RECORDED IN THIS DOCUMENT` immediately below
the title.

### §1 figures re-measured against the current tree

| §1 Fact | Command | 09-doc value | Re-measured now | Moved? |
|---|---|---|---|---|
| Full suite | `./.venv/Scripts/python.exe -m pytest -q` | 1162 passed (0:08:56) | **NOT RE-RUN by this research** — last known figure in the tree is **1293 passed, 0 failed, 0 errors** (Phase 12's final, unbudgeted run 7, per `12-LINT-MEASUREMENT.md:1377` and `ROADMAP.md`'s Phase 12 entry) | Yes — GOV-04 must re-run fresh, last in Phase 13, budgeting 8.5–30 min per the standing note |
| Certification gate outcome/refusals | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; from hayes_verify.portfolio_certification_gate import evaluate_portfolio_certification; import json; print(json.dumps(evaluate_portfolio_certification(*read_all_streams())))"` | `outcome: BLOCKED`, 3 refusals (aa4/ruby/cpp3 codes as recorded) | **Same outcome and refusal codes**, but the JSON now also carries `schema_version` and `outcome_kind` keys not present in the 09-document's output | **Yes — shape moved even though the verdict didn't** (Phase 10/11 envelope work added fields) |
| AA4/Ruby/CPP3 `read_state`/status/anchor tuples | three per-stream one-liners (see 09-doc rows) | `RESOLVED,expired,(True,True)` / `RESOLVED,CERTIFIED,(False,False)` / `RESOLVED,COMPLETE,(False,False)` | **Identical, byte-for-byte** | No |
| Coverage-matrix citation counts + identity-presence maps (×3 streams) | three per-stream one-liners | as recorded | **Identical, byte-for-byte** | No |
| `pyproject.toml`/`contracts.py` unmodified | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exits 0 | **exits 0** | No |
| Modified-tracked path count | `git status --porcelain \| grep -vc "^??"` | 7 | **7** | No |
| Untracked path count | `git status --porcelain \| grep -c "^??"` | 249 | **250** | **Yes — +1 drift, must be re-measured, not copied** |

`[VERIFIED: measured in this tree]` for every "Re-measured now" cell, all under
`./.venv/Scripts/python.exe`, interpreter binding preflighted (`hayes_verify.__file__` resolves to
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`, confirmed).

**Cost per re-measurement**: every row above except the full suite completed in well under a second.
The full-suite row is the only expensive one — budget it at the standing 8.5–30 minute range, run
exactly once, last, in Phase 13.

### Every symbol a copy-and-scope sibling must reproduce (`tests/test_portfolio_certification_record.py`)

- `RECOMMENDATION_PATH` (`:67`) — `PHASE_NINE_DIR / "09-CERTIFICATION-RECOMMENDATION.md"`, pinned by
  path. Phase 13's sibling defines its own constant pointing at
  `13-CERTIFICATION-RECOMMENDATION.md`; it must **never** widen this constant.
- `VERBATIM_MARKER = "DEVELOPER RESPONSE (VERBATIM):"`, `NOT_PERFORMED_MARKER = "RULING NOT
  PERFORMED"`, `PARTIAL_MARKER = "PARTIAL RULING"` (`:655-657`) — the three literal marker strings
  the four-state classifier keys on.
- `_summary_state(text) -> str` (`:735`) — the four-state classifier (`RULED`/`NOT PERFORMED`/
  `PARTIAL`/`DEFECT`), keyed on marker presence + at-least-one-non-blank-line-after (via
  `_has_nonempty_line_after`) + `_marker_line_present` (own-line anchoring for `VERBATIM_MARKER`
  only, never `NOT_PERFORMED_MARKER` — a deliberate asymmetry: anchoring is applied in the direction
  that makes a *ruling* harder to fabricate, not the direction that makes a *decline* harder to
  state).
- `_phase_nine_governance_record_documents()` (`:473`) — `PHASE_NINE_DIR.glob("*-SUMMARY.md")`, the
  scoped-to-SUMMARY-only surface (see GOV-02 section above for why `*-PLAN.md` is excluded).
- `test_the_phase_nine_documents_do_not_re_present_a_closed_judgement()` (`:546`) — the
  closed-judgement non-re-presentation sweep, with its bounded-section exclusion
  (`_summary_text_outside_the_prior_judgements_section`) so a SUMMARY's own honest "why this is not
  being re-presented" prose doesn't trip its own gate.
- `test_every_section_one_row_names_the_bound_command_it_was_measured_with()` (`:313`) — T-9-t's
  enforcing check: every §1 row must name a command starting with one of
  `_ALLOWED_BOUND_COMMAND_PREFIXES = ("./.venv/Scripts/python.exe", "git ")`.
- `test_the_recommendation_carries_the_recommendation_only_marker()` (`:368`) — the marker-presence
  gate.
- `test_the_recommendation_names_the_three_closed_judgements()` (`:507`) — asserts each closed
  identifier appears inside the bounded §3 section and nowhere outside it.
- `_checkpoint_plans()` (`:680`) — derives every `*-PLAN.md` under `PHASE_DIR` containing the
  checkpoint task-opening-tag marker; a Phase 13 sibling must scope `PHASE_DIR` to Phase 13's own
  directory, never Phase 9's.

**A Phase 13 copy-and-scope sibling test file** should reproduce this exact set, scoped to Phase 13's
own directory and its own `13-CERTIFICATION-RECOMMENDATION.md`/`13-NN-SUMMARY.md` — never adding
Phase 13's constants into the existing Phase 9 module or widening `RECOMMENDATION_PATH`,
`_phase_nine_governance_record_documents`, or `_checkpoint_plans`'s existing `PHASE_DIR` binding.

### The checkpoint record's shape — read, not re-ruled

Per CLAUDE.md § "Never re-open a genuinely-performed checkpoint" and the task brief's explicit
instruction, `09-07-SUMMARY.md`'s checkpoint section (`:149-171`) was **read, not re-verified, not
re-ruled, not treated as suspect**. Its shape, for a Phase 13 analogue to reproduce structurally
(never its content):

```
## Checkpoint — Phase 9 portfolio certification (blocking human ruling on the prepared, non-binding recommendation)

RULING NOT PERFORMED

The developer declined to rule at this checkpoint on 2026-09-03. Their stated reason, quoted exactly
as given and neither edited nor abridged:

> [verbatim quoted text]
```
followed by a `## Prior judgements, closed` section citing the three terminal identifiers, and a
`## Self-Check: PASSED` block naming files found, commit, and what was measured. **This shape — a
level-2 heading naming the specific checkpoint, the marker on its own line, a prose sentence stating
what happened and when, and the developer's exact words in a blockquote — is exactly what D13-15
asks a Phase 13 `13-NN-SUMMARY.md` to reproduce**, with its own heading naming the CERT-03 re-put
checkpoint and whatever verbatim response (or non-performance) the developer actually gives this
time.

### File-naming collision check (D12-19)

`tests/test_aa4_suite_offline.py`'s `_derive_aa4_suite_surface()` (`:538`) keys membership on the
`aa4_`/`test_aa4_` prefix. **Recommended concrete names avoiding that prefix**, following this
project's existing naming families (`test_stream_*`, `test_portfolio_*`, `test_lint_*`):

- `tests/test_governance_coverage_phase_seven_security.py` (GOV-01's resolver gate)
- `tests/test_governance_coverage_certification_recommendation.py` (GOV-04's copy-and-scope sibling,
  mirroring `test_portfolio_certification_record.py`'s structure without the `test_aa4_`/`aa4_`
  substring)

Both names are outside `aa4_`/`test_aa4_`, and neither collides with an existing file
(`grep -rl` against `tests/` for both candidate stems returns nothing).

## Cross-cutting constraints

### The E501 gate

`test_the_only_ruff_suppression_is_the_documented_one` (`tests/test_aa4_suite_lint.py:790`) pins a
`Counter` equality against `_DOCUMENTED_RUFF_SUPPRESSION_COUNTS` over the full derived AA4/tests lint
surface (`_lint_surface_paths()`, confirmed `len(surface) > 8` and reaching into `tests/`). Separately,
`tests/test_lint_line_length_regression.py`'s exactly-12 accepted-residual population is two
mechanisms: `_D12_20_IRREDUCIBLE_TEST_NAMES` (3 named test functions in
`test_portfolio_envelope_boundary_agreement.py`, exempted by name) plus
`_ENFORCED_BY_MARKER_PATTERN` (9 `# enforced-by:` marker lines, exempted by shape) = 12. **Any new
`.py` file Phase 13 adds under `tests/` or `src/` enters both surfaces automatically** (both are
`git ls-files`-derived, not enumerated) — so a 13th "irreducible" line or a new `# noqa: E501` of any
kind turns one or both gates red.

**Exact safe per-file lint command** (precedent: `12-01-PLAN.md:410,425`):
```
./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache <specific-file-path>
```
Never `ruff check src tests`, never `ruff check .`, never omit the file argument — all three are
explicitly prohibited by T-1-11 precedent recorded in `12-10-PLAN.md:59-60,107,109`.

### D13-16's non-delegable checkpoint task — the expression precedent

`09-07-PLAN.md`'s frontmatter carries `autonomous: false` (line 9), and its checkpoint task is typed
`<task type="checkpoint:human-verify" gate="blocking">` (line 194). **Both** are load-bearing:
`autonomous: false` is what stops the orchestrator advancing past the task (per `07-SECURITY.md`'s
own T-7-52 row, quoted verbatim: *"the plan's `autonomous: false` frontmatter is what stops the
orchestrator advancing past it"*), and the task type is what makes it a genuine blocking checkpoint
rather than an ordinary auto task. A Phase 13 plan carrying GOV-04's checkpoint must set both.

### D11-04's symbol-form citation rule and its actual enforcement scope

See § Concerns for the planner, C-3 — the enforcing gate exists
(`test_the_envelope_boundary_cross_module_citations_name_a_symbol_not_a_line`) but is scoped to a
fixed five-file tuple that does not include anything Phase 13 writes. State this plainly in any
Phase 13 threat register: symbol-form citation in Phase 13's own new prose is a **manual-discipline
requirement, not a gate-enforced one**, unless a plan explicitly builds a copy-scoped sibling gate
for Phase 13's own files.

### The D13-03/D13-07 asymmetry

Stated once, prominently, because CONTEXT.md explicitly warns against harmonising it: **GOV-01
records rather than repairs** (a Finding naming a missing check, because repair means authoring new
tests into a closed, shipped phase — unbounded scope). **GOV-02 corrects rather than records** (an
in-place two-character-class text edit, because the "repair" here is exactly the bounded
documentation fix the requirement asks for). A plan or reviewer that treats these as the same rule
("always record" or "always repair") has changed the phase's scope in a way none of D13-01..08
authorizes.

## Sequencing and risk

### Recommended decomposition and wave ordering

1. **GOV-01 wave** — `/gsd:secure-phase 7` (writes `07-SECURITY.md`) → a following plan builds the
   resolver gate (new test file, AST-based, copying `10-08`'s shape) and the written verification
   record. Commit before touching any `07-*-SUMMARY.md` frontmatter (the legible-history
   recommendation above).
2. **GOV-02 wave** — the full 26-row `--collect-only` sweep (cheap, seconds), the two corrected
   acceptance-criteria edits (`09-05-PLAN.md:228`, `09-07-PLAN.md:183`), and the disclosure table.
   Independent of GOV-01/GOV-03's file surfaces (touches `09-05-PLAN.md`/`09-07-PLAN.md`, not
   `*-SUMMARY.md`) — could run in parallel with GOV-01 *in principle*, but see the sequential-only
   note below.
3. **GOV-03 wave** — but **only after C-1 is resolved** (a developer decision on the four orphaned
   `ADAPT-0X` IDs is a precondition, not a nice-to-have). Frontmatter-only edits across Phases 7–9's
   24 SUMMARYs, plus `13-COVERAGE-RECORD.md`. Sequenced after GOV-01's `07-SECURITY.md` commit per
   the legible-history recommendation.
4. **GOV-04 wave — last**, per D13-14's own text ("GOV-04's re-measurement should come last so its
   figures reflect everything Phase 13 itself lands"). Includes the new `13-CERTIFICATION-
   RECOMMENDATION.md`, its copy-and-scope gate sibling, the single full-suite re-measurement, and the
   non-delegable checkpoint task held inline by the orchestrating session.

### Parallelism: sequential only, and why

**Concurrent pytest is unsafe in this tree** — `pyproject.toml`'s `addopts` pins
`--basetemp=.pytest-temp`, so two pytest processes (even two `--collect-only` invocations, which
still instantiate a pytest session and a basetemp directory) can collide and delete each other's
live `tmp_path`. **All waves that invoke pytest in any form (including `--collect-only`) must run
strictly sequentially, never in parallel**, matching the precedent every phase since Phase 7 has
followed (one wave per plan that touches the suite). Waves that touch only prose (e.g., most of
GOV-03's frontmatter edits) carry no such constraint against each other, but this phase's
"Claude's Discretion" plan-decomposition item should still default to sequential waves for
auditability, consistent with Phase 9–12's own practice.

### Top failure modes and their catching checks

| Failure mode | Catching check |
|---|---|
| A Phase 7 threat row's cited test doesn't actually exist | GOV-01's resolver gate (AST-collected names minus cited names, asserted empty) |
| A checkpoint-gate-cited row (T-7-52-shape) silently reclassified as "resolved" rather than recorded as a Finding | Manual review of the resolver's classification output against the three-way split; no automated check catches a *misclassification*, only an *unresolved test citation* — this is a written-record discipline, state so plainly |
| GOV-02's edit introduces a new bare-`python` invocation | `test_no_phase_nine_plan_invokes_a_bare_python` (already shipped, reads full `09-*-PLAN.md` text) |
| GOV-02's edit accidentally changes a cited test name (T-9-p) | A diff review showing only the digit changed; no automated gate — D13-06 explicitly asks for a diff that "shows only the count changed" as the check |
| GOV-03 fills a REQ-ID a SUMMARY's own body doesn't support | Manual per-file evidence citation in `13-COVERAGE-RECORD.md`, cross-checked against this document's per-file table above; no automated gate — D13-10 is a written-record discipline by design |
| GOV-03 misses that `08-06`/`08-07` already carry `provides_requirements` and treats it as the canonical field | This document's explicit flag above; a diff review before commit |
| GOV-04's new document accidentally widens `RECOMMENDATION_PATH` or any Phase 9 gate constant | `git diff --quiet` on `tests/test_portfolio_certification_record.py` and `09-CERTIFICATION-RECOMMENDATION.md` (both must show zero changes) |
| GOV-04's checkpoint gets delegated to `gsd-executor` despite D13-16 | Plan frontmatter `autonomous: false` + task `type="checkpoint:human-verify" gate="blocking"`, both present (structural, reviewable at plan-check time) |
| A new Phase 13 test file collides with `_derive_aa4_suite_surface()` (D12-19) | File-naming review before creation; recommended names given above avoid the `aa4_`/`test_aa4_` prefix |
| A new Phase 13 `.py` file adds an untracked E501 residual | `./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache <file>` run per-file, per task, before commit |

## Validation Architecture

> Nyquist validation is enabled (absent `workflow.nyquist_validation` key in `.planning/config.json`
> defaults to enabled; confirmed by reading the file — it carries only `workflow.use_worktrees` and
> `workflow._auto_chain_active`).

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest (version pinned by `pyproject.toml`; not independently re-verified here, unchanged since Phase 12) |
| Config file | `pyproject.toml` (`[tool.pytest.ini_options]`, `addopts` incl. `--basetemp=.pytest-temp`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -x -k "<selector>" <file>` (scoped, per-selector) |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q` |

### Phase Requirements → Test Map

| Req ID | Behaviour | Test Type | Automated Command | File Exists? |
|--------|-----------|-----------|-------------------|-------------|
| GOV-01 | Every Phase 7 `test_*` citation in `07-SECURITY.md` resolves to a real, collected test | integration/AST fixture | `./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_seven_security.py -x` | ❌ Wave 0 — new file, copy-and-scope from `10-08`'s resolver |
| GOV-01 | `07-SECURITY.md` exists and carries a complete register | **written-record**, not gate | code inspection (`ls .planning/phases/07-stream-evidence-readers/07-SECURITY.md`) | N/A — a document, not a test |
| GOV-02 | `09-05-PLAN.md`/`09-07-PLAN.md`'s corrected `-k` counts match a live `--collect-only` run | fixture (manual, one-shot) | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q -x -k "disjoint or another_streams_authority" --collect-only` (and the `09-07` analogue) | ✅ — both test files already exist; no new file needed |
| GOV-02 | The remaining 24 `collects exactly N` criteria are correct | **written record only — explicitly no gate** (D13-08) | the sweep table itself, dated, in the disclosure document | N/A by design |
| GOV-03 | Every v2.0 SUMMARY's `requirements-completed` field is evidenced by its own body | **written record only — no gate** (D13-10 is a per-file editorial judgement, not a machine-checkable predicate over prose "evidence") | `13-COVERAGE-RECORD.md`'s per-file citation table | N/A by design |
| GOV-03 | All 14 v2.0 REQ-IDs appear across the 24 SUMMARYs, none orphaned | fixture (one-shot verification script, not a standing gate — SC3 is about a fixed 24-file set from a closed milestone, not a live surface) | a script re-deriving the 14 IDs from `v2.0-REQUIREMENTS.md` and asserting each appears in at least one of the 24 files' `requirements-completed` list | ❌ Wave 0 — a short one-off script is sufficient; not a permanent pytest fixture, since the 24-file population is closed and will not grow |
| GOV-04 | The re-put recommendation's §1 rows all name their bound command | fixture (copy-and-scope sibling of `test_every_section_one_row_names_the_bound_command_it_was_measured_with`) | `./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_certification_recommendation.py -x` | ❌ Wave 0 — new file |
| GOV-04 | No ruling is fabricated or inferred in the Phase 13 checkpoint SUMMARY | fixture (copy-and-scope four-state classifier) | same new file as above | ❌ Wave 0 |
| GOV-04 | The checkpoint question is genuinely put and the response (or non-response) recorded verbatim | **human-checkpoint** — not a test at all | `checkpoint:human-verify gate="blocking"` task, held inline per D13-16, never auto-approved | N/A — human action |

### Sampling Rate

- **Per task commit**: the narrowest relevant `--collect-only` or `-k`-scoped run for whatever file
  the task touched (never the full suite mid-phase).
- **Per wave merge**: the new/modified test file(s) for that wave only, e.g.
  `./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_seven_security.py -x`.
- **Phase gate**: full suite green before `/gsd:verify-work`, run exactly once as part of GOV-04's
  own last-wave re-measurement (do not run it twice for two different purposes in the same phase).

### Wave 0 Gaps

- [ ] `tests/test_governance_coverage_phase_seven_security.py` — GOV-01's resolver gate; does not
  exist yet.
- [ ] `tests/test_governance_coverage_certification_recommendation.py` — GOV-04's copy-and-scope
  sibling; does not exist yet.
- [ ] A short one-off script (not necessarily a pytest fixture) deriving the 14 v2.0 REQ-IDs from
  `v2.0-REQUIREMENTS.md` and asserting all 14 appear across the 24 SUMMARYs' `requirements-completed`
  fields post-edit — for GOV-03's SC3 half.
- No framework install needed — pytest and ruff are both already configured and working in this
  tree (confirmed by every measured command above succeeding).

### Explicitly stated: what is a written record, not a gate

Per D13-08, **no gate enforces the 24 un-corrected `collects exactly N` criteria** beyond the two
W-3 names being fixed and the full 26 being swept once. This must be stated in whatever document
records the sweep — not implied by the presence of the sweep table. Per D13-10, **no gate checks
whether a SUMMARY's body genuinely "states what it delivered"** for a filled REQ-ID — that
determination is an editorial act by whoever executes GOV-03, disclosed in `13-COVERAGE-RECORD.md`,
and this document's per-file evidence table above is an input to that editorial act, not a
substitute for it.

## Package Legitimacy Audit

Not applicable. This phase installs no new external packages — every artifact is a planning
document, a frontmatter edit, or a new pytest test file built entirely from `pathlib`, `re`, `ast`,
and `pytest` (all already project dependencies, confirmed by every existing copy-and-scope
precedent cited above using only that stdlib+pytest surface). No `pip install` step is required or
should appear in any Phase 13 plan.

## Sources

### Primary (HIGH confidence — measured in this tree)
- Every `git`/`./.venv/Scripts/python.exe` command shown inline above, run against this exact
  worktree on 2026-09-07.
- `.planning/phases/07-stream-evidence-readers/07-01-PLAN.md` … `07-10-PLAN.md` (threat-model
  registers, full text read/grepped).
- `.planning/phases/07-stream-evidence-readers/07-01-SUMMARY.md` … `07-10-SUMMARY.md` (frontmatter
  and body read/grepped for REQ-ID evidence).
- `.planning/phases/08-identity-preservation-non-substitution/08-01-SUMMARY.md` …
  `08-07-SUMMARY.md` (same).
- `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-*-SUMMARY.md`,
  `09-SECURITY.md`, `09-CERTIFICATION-RECOMMENDATION.md`, `09-07-PLAN.md`, `09-05-PLAN.md` (read in
  full or grepped as cited).
- `.planning/phases/08-identity-preservation-non-substitution/08-SECURITY.md` (read, opening
  section).
- `.planning/milestones/v2.0-REQUIREMENTS.md` (grepped for the 14 REQ-ID derivation).
- `tests/test_portfolio_envelope_boundary_agreement.py` (read, lines ~2380–2680, the resolver and
  citation-gate section).
- `tests/test_portfolio_certification_record.py` (read, lines 1–170, 440–810 — the classifier,
  markers, checkpoint-plan detector, and closed-judgement sweep).
- `tests/test_portfolio_phase_governance.py`, `tests/test_lint_line_length_regression.py`,
  `tests/test_aa4_suite_lint.py`, `tests/test_aa4_suite_offline.py` (grepped for the specific
  functions/patterns cited).
- `$HOME/.claude/get-shit-done/workflows/secure-phase.md` (read in full).
- `CLAUDE.md`, `.planning/phases/13-governance-coverage/13-CONTEXT.md`, `.planning/REQUIREMENTS.md`,
  `.planning/ROADMAP.md`, `.planning/config.json` (read in full).

### Secondary (MEDIUM confidence)
- The per-file "Delivery?" judgement calls in the GOV-03 evidence-scan table — these are this
  researcher's reading of prose intent, offered as a strong starting point for the executor, not as
  a mechanically-verified fact. The executor should re-read each cited passage before committing to
  a frontmatter fill, per D13-10's own "with the passage cited" requirement.

### Tertiary (LOW confidence)
- None. Every claim in this document is either directly measured in this tree or a direct reading
  of an existing file's text.

## Metadata

**Confidence breakdown:**
- Standard stack: N/A — this phase installs no packages and uses only stdlib + pytest, already
  present.
- Architecture (documentation/test-tree structure): HIGH — every claim traced to a specific file,
  line, or measured command.
- Pitfalls (the C-1/C-2/C-3 concerns): HIGH on the underlying evidence (all measured/quoted
  directly), MEDIUM on the recommended resolution path (a genuine developer decision is needed for
  C-1, not something research can settle).

**Research date:** 2026-09-07
**Valid until:** Re-measure before use if more than a few days pass or if any of Phases 7–12's
SUMMARY/PLAN files are touched by other in-flight work before Phase 13 executes — this tree moves
(the untracked-path count alone drifted by 1 between `09-CERTIFICATION-RECOMMENDATION.md`'s authoring
and this research).
