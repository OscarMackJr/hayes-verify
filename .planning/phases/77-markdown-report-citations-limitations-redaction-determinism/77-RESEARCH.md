# Phase 77: Markdown Report -- Citations, Limitations, Redaction, Determinism - Research

**Researched:** 2026-12-08
**Domain:** Pure-Python Markdown rendering over the Phase 76 read model, self-resolving citations, test-side
redaction/determinism/percentage sweeps, repo governance gates.
**Confidence:** HIGH (every claim below was read from the current tree at `de7a7d34bf` or measured by a scratch
probe that wrote only under the session scratchpad; no repo file other than this one was written).

## Summary

The renderer has exactly one input path, `demo5_read_model.build_results`
(`src/hayes_verify/demo5_read_model.py:354-454`). It takes **bytes**, not a store root: `package`, `manifest`,
`terminal`, `events` (`(name, bytes)` pairs), `fixture_manifest`, optional `retained_set` (`(materialised, index)`)
and optional `consumption`. A run store holds `runs/<run_id>/manifest.json`, `package.json` (SEALED only),
`terminal.json` and `events/NNNN-<STATE>.json` (`run_service_store.py:64-69`, `:417-421`; measured in the
fixture stores). The fixture manifest, the retained set and the consumption record live **outside** the store. So
the D77-01 store citation is `runs/<run_id>/<file>.json#<RFC 6901 pointer>`, and everything that needs the
non-store inputs (source class, per-record origin, counts, category, label) is a D77-02 `derive:` citation that the
checker resolves by re-running `build_results` over the same bytes.

Importing `demo0_report` into a `demo5_` module is not possible. Measured: its closure brings in `subprocess`
(through `demo0_summary` → `demo0_git_reader`), so `test_demo5_purity.module_problems` reports
`network: forbidden top in closure ['subprocess']` and two `first-party import not allowed` problems. Copy the four
small claim helpers into a new pure leaf module and pin the copy to `demo0_report` with a parity test, which may
import `demo0_report` because test files are not purity-constrained.

No carried Phase 76 finding is turned into a break by a Phase 77 requirement, as long as the checker catches every
exception that `build_results` can raise and reports it as a mismatch, and the renderer adds its own coded
refusals. So 77-01 is a docs-only cleanup-list plan. The one real gap in the read model is that a **cited digest is
never compared with the retained set's record text**. A tamperer who rewrites `package.json` and
`terminal.package_sha256` passes `build_results`, because the read model does not re-verify the event chain
(`demo5_read_model.py:49-50`). D77-03's re-verification is therefore new renderer logic with a reachable planted
control. It is not redundant with the read model's binding.

**Primary recommendation:** add two modules: `demo5_citations` (a pure leaf for the claim form, pointer walk,
citation grammar and closed-set resolution over a `{store-relative path: bytes}` map) and `demo5_report`
(`render_report(...)`, the derivation registry and `claim_mismatches`). Also add one public per-record-kind function
to `demo5_labels`. Keep all redaction, percentage, banned-word and store-reading checks in tests, importing every
pattern rather than retyping it.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

Every decision below is the developer's answer, given through the orchestrator's own `AskUserQuestion` in this
discussion (2026-12-08). Each answer took the Recommended option. They are recorded verbatim in
`77-DISCUSSION-LOG.md`.

#### Citations (D5TRACE-01, D5TRACE-02)
- **D77-01: Store record target.** A printed store value is cited by a store-relative path and a JSON pointer into
  the run record the read model read. Examples are an outcome, a condition code, a digest, the terminal state, the
  reason code and `stopped_at`. A typical citation is `<run>/package.json#/controls/3/control_result/outcome`; the
  planner fixes the exact path form.
  - The checker resolves each citation against a store root it is given: `tmp_path` in the fixture tests, the real
    store in Phase 78.
  - The cited path itself never carries the store root. D5RED-01 forbids a store root anywhere in the render.
- **D77-02: Named derivation for derived values.** Some values are held by no single record:
  - counts per category and per origin;
  - a control's category;
  - its evidence origin;
  - the run label.

  Each such value cites a named derivation, for example `derive:origin_count/synthetic fixture`. The checker re-runs
  the Phase 76 read model over the cited store and compares the result. So one rule holds: every printed value
  re-resolves. A planted drift in a count must be caught (SC2 negative control). The planner fixes the derivation
  names and their grammar.
- **D77-03: Refuse on mismatch, and state the result.** When the retained set is supplied, each target-fetched
  record's digest is re-verified against it (D5TRACE-02).
  - A mismatch refuses the render. This fails closed, as the read model's `ORIGIN_RETAINED_DISAGREES` does.
  - When it passes, each target-fetched record shows "re-verified against the retained set".
  - Without the set, it shows "not re-verified: retained set not supplied".
- **D77-04: Inline form.** Citations use demo0_report's existing inline form, `**value** (source: `citation`)`.
  `render_claim`, `extract_claims` and the `claim_mismatches` pattern carry over, so every value is traceable where
  it is read. Footnotes and an appendix table were rejected.

#### Limitations wording (D5LIM-01): the developer's wording ruling
These answers are the wording ruling. They are recorded verbatim in `77-DISCUSSION-LOG.md`, so no separate
checkpoint is held. Any later change to the words goes back to the developer, as D76-14 required for the labels.

The limitations section always carries the following, in every render:
- **D77-05: Not-promoted statement:** "This report is not promoted evidence. Its run package stays outside this
  repository, and nothing it states has been entered as evidence of record."
- **D77-06: Keyless-chain limit (T-42-05):** "The run's event chain is tamper-evident, not tamper-proof: it carries
  no key, so anyone who controls the run files can recompute every digest."
- **D77-07: Synthetic-evidence counts.** All four origins are always stated, zeros included: "Of N controls, a rest
  only on synthetic fixture evidence, b on evidence fetched from the target, c on mixed evidence, and d are supplied
  placeholders." N, a, b, c and d are each a cited derived value (D77-02). The four origin labels are the ruled ones
  (C7), unchanged.
- **D77-08: The fixed phrase.** "Artifact presence is not operating effectiveness: a PASS here means the cited
  artifact matched its criterion, not that the control operates." The ruled phrase appears verbatim, followed by one
  clause that ties it to Q9's "PASS (criterion matched)".
- **D77-09: Record text.** After the four statements, a subsection titled "From the run record" quotes the record's
  `fixture_statement` and `known_limitations` verbatim, each one cited (D76-09: carried verbatim, never reworded).

#### Report layout (D5RPT-01)
- **D77-10: Section order.** The category sections follow the order of `categories` in
  `docs/demo5/SEMANTICS_TABLE.json`: unassessed, unsupported, unresolved, blocked, failed, criterion matched. The
  order is read from the data file and never retyped in code.
- **D77-11: Empty sections.** Every category gets its section in every render. An empty one says "No controls in
  this category." No ruled row maps to "blocked", so that section is always empty today. The executive summary lists
  every category's count, 0 included.
- **D77-12: "No category".** A control whose outcome row is "no category" goes into a seventh section, "No
  category", after the six. That is one control_outcome row in the table. The section is built by the same rule as
  the others: nothing is dropped, and nothing is forced into a category the ruling did not give it.
- **D77-13: Control detail.** The category sections list their controls: id, outcome display and origin, each
  cited. A separate "Control detail" section then gives each control's full detail once, in `manifest.control_ids`
  order. The detail covers:
  - the outcome display;
  - the support and applicability dimensions;
  - the condition codes;
  - the evidence rows, each with `evidence_record_id`, `content_sha256`, origin and source class (D5TRACE-02).
- **D77-14: Runs that did not seal.** Every terminal state the read model accepts gets the same structure. The run
  header states the terminal state, reason code and `stopped_at`, each cited, before the summary. Controls that were
  never evaluated fall into their ruled categories.

#### Carried debt (Q4 done rule)
- **D77-15: Cleanup list, with breakers folded in.** The carried Phase 76 findings go on a v7.0 cleanup list, per
  Q4. Those findings are GI-01..07 (`76-REVIEW-GAPS.md`), IN-01..07 (`76-REVIEW.md`), and GW-01/GW-02 as carried by
  GR76-01/02. Phase 77 fixes an item only when one of its own requirements would turn that item into a break. One
  example would be a renderer fail-closed test that needs a coded refusal where GI-01/IN-02 raises an uncoded
  exception. Each folded item is named in the plan that fixes it, with the requirement that forces it.
- **D77-16: demo0 timeout.** The demo0 terminal-determinism timeouts go on the cleanup list:
  - the cause, measured at 76-03, is the per-commit git walk in `demo0_summary.py`, about 8,341 subprocesses and
    600 s;
  - the fix, a batched walk, breaks no v7.0 requirement;
  - Phase 77's demo0 subset check keeps tolerating the two ids, as Phase 76 did.
- **D77-17: Where the list lives.** The list lives at `.planning/v7.0-CLEANUP-LIST.md`. Phase 77's first plan
  creates it, and later phases append to it. Each row gives the source id, file:line, and why the item breaks no
  requirement.

### Claude's Discretion
These are agent picks, not rulings. None of them changes a ruled word.
- Module and test names, within D5GOV-01: the `demo5_` prefix, no pinned prefix, no Phase 15 discovery token. Each
  new module gets its own `assert_pure` closure test and a closure pin, as for the 76 modules.
- The renderer is a pure function that returns text, with no clock, environment or write. Fixtures render into
  `tmp_path`. Writing the real render is Phase 78's job.
- Redaction (D5RED-01) is enforced by a named test over every fixture render, with one planted control per class:
  absolute path, store root, token shape. The token patterns are imported from
  `tests/test_aa4_launcher_purity.py::_KEY_MATERIAL_PATTERNS`, never retyped.
  - If the renderer also refuses in code, it may not retype those patterns. The planner decides whether an in-code
    refusal is needed and where its patterns come from. Refusing, not masking, is the default posture.
- The percentage check (SC5): its word list and pattern come from the ruled category words and the outcome display
  words. The planner fixes them, with a planted control.
- The derivation-name grammar, the exact store-relative path form, the Markdown heading levels and the wording of the
  structural lines. The structural lines are "No controls in this category." and the re-verification states in
  D77-03, and those exact strings are ruled here.
- The plan split. A suggested shape: 77-01 cleanup list and any folded breaker; then the citations module and
  checker; then the renderer and sections; then limitations, redaction, determinism and the percentage check.
- Shard placement for each new test file, from measured duration (P4).

### Deferred Ideas (OUT OF SCOPE)
- The carried Phase 76 findings that break no requirement: `.planning/v7.0-CLEANUP-LIST.md` (D77-15, D77-17). They
  are not fixed in v7.0.
- The demo0 batched git walk (D77-16): cleanup list.
- The one real render over the v6.7 store and retained set, and the check of the fixture against the real package:
  Phase 78.
- Review supplements, dispositions and finding owners: DEMO-7 (Q3).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| D5RPT-01 | Report has executive summary (counts per ruled category and per origin, no percentages), a section per category, control detail with support and applicability dimensions, evidence/provenance links, limitations; named section-presence test over every fixture render | §Architecture Pattern 3 (section skeleton); six fixture renders in §Validation; Open Question 1 (what "support dimension" means) |
| D5TRACE-01 | Every number or outcome is a citation into a store-relative record + JSON pointer that re-resolves; `claim_mismatches`-style test returns `[]` with a planted drift | Pattern 1 (grammar), Pattern 2 (pointer map), Pattern 4 (checker); the no-digit-outside-a-claim test |
| D5TRACE-02 | Every cited evidence record shows `evidence_record_id`, `content_sha256`, origin, source class; digest re-verified when the retained set is supplied | Source class is in the fixture manifest only (`evidence_source_class`), not the package; per-record origin needs a new public `demo5_labels` function; re-verification is Pattern 5 |
| D5LIM-01 | Limitations always states the not-promoted statement, "artifact presence is not operating effectiveness", the synthetic counts and the keyless-chain limit | D77-05..09 verbatim; Pitfall 6 (line length of ruled sentences); a test pinning the constants to the ruling record |
| D5RED-01 | No absolute path, store root or token shape in the render; patterns imported; one planted control per class | Pattern 6; `_KEY_MATERIAL_PATTERNS` at `tests/test_aa4_launcher_purity.py:320-327`; the URL and JSON-pointer false positives (Pitfall 4) |
| D5DET-01 | Two renders of the same inputs byte-identical; no clock, no environment | Purity pins (`CLOCK_ENV_ATTRS`, `tests/test_demo5_purity.py:85-87`); three-leg determinism test (same bytes, two independent stores, two hash seeds) |
| D5SCH-02 (Markdown clause, SC5) | No percentage beside an outcome or category word in the rendered Markdown; planted control | Reuse `percent_problems` from `tests/test_demo5_results_schema.py:145-160` (imported, not retyped) |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **Threat-model rule:** every `mitigate` row names an executable check (a test name, a schema constraint, or a
  command with its assertion), or the row is `accept` with a rationale. A gate the plan describes must be created by
  a task in the same plan. Human checkpoints are never auto-approved and never satisfied by agent text.
- **Interpreter binding (T-1-28):** always `./.venv/Scripts/python.exe`, never bare `python` or `pytest`.
- **Protected worktree (T-1-11):** never `git clean/reset/stash/checkout --`; never `ruff check --fix` or a
  repo-wide `ruff check src tests`. Lint only the files the task edits. The porcelain count is 266 at research time.
- **Scope:** no run, fetch, push, merge, dispatch, activation or evidence promotion. The v6.7 amendment expired.
  Phase 77 reads nothing under `C:/temp/v67-run`. Every success criterion is checkable by fixture test, code
  inspection or written record.
- **Anti-patterns:** substitute the bound interpreter into any workflow-emitted `python -m` command; scope the
  code-review file list explicitly (`--files`); use absolute paths in verification commands.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Results (categories, origins, label) | `demo5_read_model.build_results` (existing, pure) | `demo5_labels`, `demo5_semantics` | Already the single source; the renderer never recomputes a category or origin |
| Per-record origin kind (D5TRACE-02) | `demo5_labels` (new public function over the existing private helpers) | -- | The rule (G76-01, R76-P3, GR76-01) lives there; re-deriving it in the renderer would fork it |
| Claim form, pointer walk, citation grammar, closed-set resolution | new `demo5_citations` (pure leaf) | -- | Copied from `demo0_report` (cannot be imported, closure has `subprocess`) |
| Markdown text, derivation registry, re-verification, checker | new `demo5_report` (pure: bytes in, `str` out) | `demo5_citations` | Pure function; no clock, environment, write or `.planning` read |
| Reading a store from a root into `{path: bytes}` | tests support module (I/O) | `run_service_store.read_run` / `read_sealed_files` | Keeps `run_service_store` out of every demo5 closure (the closure-pin test treats it as a red-flag addition, `tests/test_demo5_purity.py:395-397`) |
| Redaction, percentage, banned word, determinism sweeps | tests | imported patterns | Patterns live in tests; src may not import tests |
| Writing the real render | Phase 78 | -- | Out of scope |

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python stdlib (`json`, `re`, `hashlib`, `typing`, `collections.abc`) | 3.12.10 (venv, measured) | Rendering, pointer walk, digests | Every one is already in `ALLOWED_TOPS` (`tests/test_demo5_purity.py:46-59`) |
| `jsonschema` | 4.26.0 (venv, measured) | Already used by `build_results` | No new use needed in Phase 77 |
| pytest | 8.4.2 (venv, measured) | Tests | Existing |

### Supporting (existing in-repo assets, reused, not re-implemented)
| Asset | Location | Use |
|-------|----------|-----|
| `build_results` | `src/hayes_verify/demo5_read_model.py:354` | Renderer input and checker re-run |
| `SEMANTICS_TABLE.json` `categories` | `docs/demo5/SEMANTICS_TABLE.json` (7 entries, measured: unassessed, unsupported, unresolved, blocked, failed, criterion matched, no category) | Section order (D77-10/12), via `demo5_semantics.load_table()` |
| Origin label constants | `src/hayes_verify/demo5_labels.py:87-90` | D77-07 sentence words and the per-record origin labels; never retyped |
| `PASS_DISPLAY`, `outcome_display` | `src/hayes_verify/demo5_semantics.py:31-32`, `:82-86` | Already applied in rows (`outcome_display`) |
| `demo0_report` claim helpers | `src/hayes_verify/demo0_report.py:281` (`CLAIM_PATTERN`), `:284-286` (`render_claim_value`), `:289-291` (`render_claim`), `:294-300` (`extract_claims`), `:308-333` (`_walk_pointer`), `:383-400` (`claim_mismatches`) | Copied into `demo5_citations`, with a parity test |
| `_KEY_MATERIAL_PATTERNS` | `tests/test_aa4_launcher_purity.py:320-327` (six substrings) | D5RED-01 token class (locked source) |
| `TOKEN_PATTERN`, `FINE_GRAINED_PATTERN`, `PEM_PATTERN` | `tests/test_aa4_suite_credential_sweep.py:144-150` | Optional extra token coverage (`gho_`, `ghu_`, `ghr_`, which the six substrings miss); importable, no subprocess at import |
| `percent_problems` | `tests/test_demo5_results_schema.py:145-160` (words = `evaluators.OUTCOME_TOKENS` + table categories; `%` within 40 chars after a word, or any `\d+\s*%`) | SC5, imported |
| `banned_word_problems` | `tests/test_demo5_semantics_table.py:202-207` | D5SEM-03 "no rendered output contains compliant", extended to renders |
| `label_text_problems`, `store_read_problems` | `tests/test_demo5_read_model.py:899-915`, `:926-...` | Apply to the new modules: no ruled label text spelled, no "live", no `.planning` string, no `run_service` import |
| `module_problems`, `measured_closure`, `closure_pin_problems` | `tests/test_demo5_purity.py:209-297` | Purity and closure pins for the new modules |
| Fixture runs | `tests/demo5_run_fixtures.py:92-180` (plain, retained, partial, blocked, failed, `write_matching_record`) | All renders; fixtures take about 1.5 s for four runs (measured) |

**Installation:** none. No package is installed in this phase.

## Package Legitimacy Audit

No external package is installed or added. `jsonschema` and pytest are already in the venv and are not
re-recommended for installation. slopcheck was not run because there is nothing to check.

| Package | Registry | Age | Downloads | Source Repo | slopcheck | Disposition |
|---------|----------|-----|-----------|-------------|-----------|-------------|
| (none) | -- | -- | -- | -- | -- | -- |

**Packages removed due to slopcheck [SLOP] verdict:** none.
**Packages flagged as suspicious [SUS]:** none.

## Architecture Patterns

### System Architecture Diagram

```
 fixture run (tests/demo5_run_fixtures)            Phase 78: real store + retained set (not this phase)
        |  writes <tmp>/<name>/case<N>/store/runs/<run_id>/{manifest,package,terminal}.json, events/*.json
        v
 tests support: read the store through run_service_store.read_run / read_sealed_files
        |  -> records map {"runs/<id>/manifest.json": b..., ".../package.json": b..., ".../events/0001-RECEIVED.json": b...}
        |  + fixture_manifest bytes (+ retained (materialised, index) bytes) (+ consumption bytes)
        v
 demo5_report.render_report(package, manifest, terminal, events, fixture_manifest, retained_set?, consumption?)
        |--> build_results(...)  (refusals propagate: ReadModelRefused / LabelRefused / UnknownToken)
        |--> demo5_labels per-record kinds  (fetched / synthetic / placeholder per cited entry)
        |--> [retained set given?] re-verify each fetched record: sha256(materialised content_text) == cited digest
        |        mismatch -> ReportRefused(REPORT_RETAINED_DIGEST_DIFFERS)   (D77-03, fail closed)
        |--> sections: header -> executive summary -> 7 category sections (table order) -> control detail
        |              -> limitations (D77-05..08) -> "From the run record" (D77-09)
        |    every value = demo5_citations.render_claim(value, citation)
        v
 Markdown str (LF only)
        |
        +--> tests: claim_mismatches(text, records=..., fixture_manifest=..., ...) == []
        |       store citation -> walk pointer in records[path]   (closed set: no file system access)
        |       derive:<name>[/<arg>] -> re-run build_results once over the same bytes -> registry value
        +--> tests: redaction / percent / banned word / no-digit-outside-claim / determinism sweeps
```

### Recommended Project Structure
```
src/hayes_verify/
├── demo5_citations.py   # pure leaf: claim form (copied), citation grammar, pointer walk, resolve over records map
└── demo5_report.py      # render_report, derivation registry, re-verification, claim_mismatches
src/hayes_verify/demo5_labels.py  # + one public per-record kind function (no new import; closure pins unchanged)
tests/
├── demo5_report_support.py        # not a test file: store-root -> records map, render helpers, sweep helpers
├── test_demo5_citations.py        # grammar, parity with demo0_report, closed-set refusals
├── test_demo5_report.py           # sections, citations [], drift, evidence rows, re-verification
└── test_demo5_report_hygiene.py   # limitations, redaction, determinism, SC5 percentage, banned word
tests/test_demo5_purity.py         # EXPECTED_MODULES, ALLOWED_FIRST_PARTY, CLOSURE_PINS gain the 2 new modules
tests/suite_shards.json            # each new test_*.py assigned; collected/unsharded_collected updated
.planning/v7.0-CLEANUP-LIST.md     # 77-01
```
Names checked: no pinned prefix, and no discovery token (`applicability` + `_state`, `live_` + `evaluat`,
`run_` + `evaluation`, `Evaluator` + `Registry`, `collect_repository_` + `evidence`), per
`tests/test_demo2_layer_confinement.py:55-61`.

### Pattern 1: Citation grammar (agent pick; the planner fixes it)
**Store citation.** `runs/<run_id>/<file>#<pointer>`, where `<file>` is one of `manifest.json`, `package.json`,
`terminal.json` or `events/<NNNN-STATE>.json`. `<run_id>` is `SVC-` plus 64 lowercase hex. The pointer is RFC 6901
and starts with `/`. Use the literal run directory, not `<run>`: then the citation is exactly the store-relative
path the reader produced, and it resolves without any alias rule. The run id is already printed in the header.
The citation can never carry a store root because it is built only from `run_id` and fixed file names.

**Derivation citation.** `derive:<name>` or `derive:<name>/<arg>`. `<name>` matches `[a-z][a-z_]*` and must be in a
fixed registry. `<arg>` is one of: a table category word (may contain a space, e.g. `criterion matched`), a ruled
origin label, a control id `EMS-CTRL-[0-9]{3}`, an evidence id `EV-[0-9]{4}`, or `<control_id>/<index>`. No
backtick, `#` or `**` may appear in either form, because `CLAIM_PATTERN` captures `` ([^`]+) ``.

**Value → citation map** (measured field names; `k` is the control's index in `package.controls`, found by
`control_id`, never assumed to equal the manifest index; `j` is its index in `terminal.control_accounting`):

| Printed value | Citation |
|---|---|
| run id, target repository, commit sha, retained set digest | `runs/<id>/manifest.json#/run_id`, `#/target_repository`, `#/commit_sha`, `#/retained_set_sha256` |
| terminal state, reason code, stopped_at, cause code (D77-14) | `runs/<id>/terminal.json#/terminal_state`, `#/reason_code`, `#/stopped_at`, `#/cause_code` |
| manifest digest | `runs/<id>/terminal.json#/manifest_sha256` (the read model checks equality, `demo5_read_model.py:173-176`) |
| each event state | `runs/<id>/events/<name>#/entered_state` |
| known_limitations[i] (D77-09) | `runs/<id>/terminal.json#/known_limitations/<i>` |
| fixture_statement (D77-09, SEALED) | `runs/<id>/package.json#/fixture_statement` |
| synthetic_controls_label | `runs/<id>/terminal.json#/synthetic_controls_label` |
| control id | `runs/<id>/manifest.json#/control_ids/<i>` |
| outcome (evaluated) | `runs/<id>/package.json#/controls/<k>/evaluator_output/control_result/outcome` |
| condition codes | `.../control_result/rationale/condition_codes` |
| authority_gap_reason | `.../control_result/authority_gap_reason` |
| unresolved_condition, mismatch_detail, input_problem, applicability_source | `runs/<id>/package.json#/controls/<k>/evaluator_output/<field>` |
| evidence id and digest (row m) | `runs/<id>/package.json#/controls/<k>/cited_records/<m>/evidence_record_id`, `.../content_sha256` |
| accounting state, accounting reason code, not-evaluated outcome | `runs/<id>/terminal.json#/control_accounting/<j>/<field>` |
| category of a control | `derive:category/<control_id>` |
| outcome display ("PASS (criterion matched)") | `derive:outcome_display/<control_id>` |
| control origin, origin display | `derive:origin/<control_id>`, `derive:origin_display/<control_id>` |
| per-record origin (D5TRACE-02) | `derive:record_origin/<control_id>/<m>` |
| source class (D5TRACE-02) | `derive:source_class/<evidence_record_id>` (from the fixture manifest's `records[]`/`supplied[]` `evidence_source_class`) |
| filled not-evaluated display (D77-14) | `derive:accounting_display/<control_id>` (row `category.display` with `<reason_code>` filled) |
| run label (D76-11..13) | `derive:run_label` (`results.run.run_label.text`) |
| run state display | `derive:run_state_display` (`run_state.display`, with `<reason_code>` filled) |
| placeholder controls | `derive:placeholder_controls` |
| N (D77-07) | `derive:control_count` (`len(results.controls)`) |
| a/b/c/d (D77-07), summary origin counts | `derive:origin_count/<ruled origin label>` |
| summary category counts | `derive:category_count/<table category>` |

### Pattern 2: Resolve against a closed records map, never a file path
**What:** `resolve_store_citation(citation, records: Mapping[str, bytes])` splits on the first `#`, looks the path up
**as a dict key** in the map the caller built, parses the JSON and walks the pointer.
**Why:** a path that is not a key is refused (`CITATION_NOT_IN_RUN_RECORDS`). This includes `..`, a drive letter, a
leading `/`, a backslash, an unknown file and a second run id. `demo0_report`'s directory-confinement logic
(`:336-380`, plan 19-11 CR-01) is then unnecessary, and the src module opens no file. This is also why the store
read sits in the tests support module.
**Example:**
```python
# Source: adapted from src/hayes_verify/demo0_report.py:308-333 (_walk_pointer), coded refusal instead of Demo0ReportRefusedError
def walk_pointer(document: object, pointer: str) -> object:
    if pointer == "":
        return document
    if not pointer.startswith("/"):
        raise CitationRefused(CITATION_POINTER_INVALID, "pointer must start with '/'")
    node = document
    for raw in pointer.split("/")[1:]:
        segment = raw.replace("~1", "/").replace("~0", "~")
        if isinstance(node, list):
            if not segment.isdigit() or int(segment) >= len(node):  # also refuses "-1", " 1", "01"? decide
                raise CitationRefused(CITATION_POINTER_INVALID, f"segment {raw!r} invalid for a list")
            node = node[int(segment)]
        elif isinstance(node, dict) and segment in node:
            node = node[segment]
        else:
            raise CitationRefused(CITATION_POINTER_INVALID, f"segment {raw!r} not found")
    return node
```
Note: `demo0_report` treats `"/"` as the whole document (`:309`). RFC 6901 says `"/"` is the key `""`. Pick one
and test it. Nothing here needs `"/"`.

### Pattern 3: Section skeleton (D5RPT-01, D77-10..14)
```
# <title, structural>
## Run                       -> run id, target, commit, run label, terminal state, reason code, stopped_at (cited)
## Executive summary         -> one line per table category (7, 0 included) + 4 origin counts, each cited
## <category> x 7            -> from table["categories"] in order; "No controls in this category." when empty;
                                each control: id, outcome display (or filled accounting display), origin, cited
## Control detail            -> manifest.control_ids order; outcome display, support dimension, applicability
                                dimension, condition codes, evidence rows (id, digest, record origin, source class,
                                re-verification state on fetched records)
## Limitations               -> D77-05, D77-06, D77-07 (N,a,b,c,d cited), D77-08, in that order
### From the run record      -> fixture_statement (cited), each known_limitations[i] (cited)
```
Section headings are structural and carry no number. The category heading text is the table's category word, read
from data. Write the seventh one ("no category") with the same rule (D77-12).

### Pattern 4: The checker (D5TRACE-01)
```python
# Source: shape of src/hayes_verify/demo0_report.py:383-400
def claim_mismatches(text, *, records, fixture_manifest, retained_set=None, consumption=None) -> list[str]:
    mismatches, derived = [], None
    for claim in extract_claims(text):
        try:
            if claim["citation"].startswith(DERIVE_PREFIX):
                if derived is None:            # build_results once, from the same bytes the records map holds
                    derived = _derivations(records, fixture_manifest, retained_set, consumption)
                resolved = resolve_derivation(claim["citation"], derived)
            else:
                resolved = resolve_store_citation(claim["citation"], records)
        except Exception as exc:  # any refusal, coded or not (GI-01/IN-02 lineage), is a reported mismatch
            mismatches.append(f"{claim['offset']}: {claim['citation']}: refused: {type(exc).__name__}")
            continue
        if render_claim_value(resolved) != claim["printed"]:
            mismatches.append(f"{claim['offset']}: {claim['citation']}: printed ... resolved ...")
    return mismatches
```
Catching broadly is what keeps GI-01/IN-02 from becoming a Phase 77 break. Report only the exception type and code,
never `str(exc)` with a path, so no mismatch line can echo a root.

### Pattern 5: Re-verification against the retained set (D77-03, D5TRACE-02)
For every cited entry whose per-record kind is fetched, when `retained_set` is given:
1. Parse the materialised manifest. Its binding to the package is already enforced by
   `demo5_labels._retained_origins` (`demo5_labels.py:382-388`, ORIGIN_RETAINED_NOT_BOUND).
2. Find the record with the same `evidence_record_id` in `records[]`.
3. Require `hashlib.sha256(record["content_text"].encode("utf-8")).hexdigest() == cited content_sha256`. This is the
   same rule as `run_service_retained._content_digest_matches` (`run_service_retained.py:318-320`), equality 2 of
   the retained verifier.
4. On a miss, raise `ReportRefused(REPORT_RETAINED_DIGEST_DIFFERS, "record EV-nnnn")`, with no path in the message.

**Reachability (measured by reading the code):** because the materialised manifest's canonical digest is bound to
`package.bindings.fixture_corpus_sha256`, editing the materialised text alone is refused earlier, by the read model.
The planted control that reaches D77-03 is: rewrite one fetched record's `content_sha256` in the package bytes and
recompute `terminal.package_sha256`. `build_results` checks only `sha256(package) == terminal.package_sha256`
(`:177-181`) and never the event chain (`:49-50`), and the G76-01 rule still reads a differing digest as fetched. So
the render proceeds to re-verification and must refuse there. Build this plant in memory, from bytes.

**Per-record kind source:** add a public function to `demo5_labels`, for example
`cited_record_kinds(package, manifest, fixture_manifest) -> dict[str, tuple[str, ...]]`. It is built from the
existing `_record_kinds` (`:284-295`), `_supplied_kinds` (`:273-281`) and `_cited_kind` (`:326-343`), and adds no
import, so the closure pins do not change. Pin it with a test that `_origin_of(kinds[c]) == evidence_origins(...)[c]`
for every control of every fixture. Map kinds to the ruled labels through the constants at `:87-90`, never through
literals.

### Pattern 6: Redaction is test-side; the renderer refuses only what it can judge alone
- **In code (recommended):** a coded refusal `REPORT_VALUE_UNSAFE` for any rendered claim value containing a
  backtick or `**`. Such a value could forge or split a claim. `json.dumps` already escapes newlines. This needs no
  token pattern, so nothing is retyped.
- **In tests:** `redaction_problems(text, *, store_roots)` in `tests/demo5_report_support.py` checks three classes:
  1. **Token shape:** `any(p in text for p in _KEY_MATERIAL_PATTERNS)`, imported. Optionally also the sweep's three
     regexes, imported.
  2. **Store root:** for every root, `str(root)`, `root.as_posix()` and `json.dumps(str(root))[1:-1]`, compared
     case-insensitively.
  3. **Absolute path:** a drive letter `(?i)(?<![a-z0-9])[a-z]:[\\/]`, a double backslash `\\\\`, a `file:` scheme, a
     POSIX root `(?<![\w#:/.~-])/[A-Za-z0-9._~-]+/`, and `~/`.
- Plants are built at run time from the imported tuple (e.g. `_KEY_MATERIAL_PATTERNS[3] + "x" * 36`), so no test
  source holds a literal token shape that the repo-wide credential sweep would flag.

### Anti-Patterns to Avoid
- **Importing `demo0_report` (or any `demo0_*`) into a demo5 module:** this was measured. The closure gains
  `subprocess`, and purity fails with four problems.
- **Passing `store_root` into `render_report`:** the renderer would then hold the one value D5RED-01 forbids in
  output. It needs only `run_id`, which is in the manifest.
- **Re-deriving per-record origin in the renderer:** that forks G76-01/R76-P3/GR76-01. Expose it from
  `demo5_labels`.
- **Hard-coding the category order, origin labels or label texts:** this breaks D77-10, C7 and D76-14
  (`label_text_problems` catches the label texts).
- **Iterating a `set` to emit text:** the order can vary with `PYTHONHASHSEED` across processes, and a
  within-process double render cannot see it.
- **`Path.write_text` for a render in tests:** on Windows it translates `\n` to `\r\n`. Use
  `write_bytes(text.encode("utf-8"))`.
- **Leaving `<reason_code>` unfilled:** displays R015/R016/R036/R037 carry the placeholder (measured from the table).
  Markdown would treat it as an HTML tag and hide it.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Category / origin / label derivation | renderer logic | `build_results` output fields | Single source; the checker re-runs the same function |
| Per-record fetched/synthetic decision | a renderer predicate | new public fn in `demo5_labels` over `_cited_kind` | G76-01 + R76-P3 + GR76-01 subtleties (digest shape, slot, retained digest) |
| Claim form and extraction | a new format | copy of `demo0_report` `CLAIM_PATTERN`/`render_claim_value`/`render_claim`/`extract_claims` + parity test | D77-04 locks the form |
| Token patterns | new regexes in src or tests | import `_KEY_MATERIAL_PATTERNS` (and optionally the sweep's three) | D5RED-01 and the 74.1 precedent: never retype |
| Percentage detector | a new regex | import `percent_problems` | Already the D5SCH-02 schema-clause detector, word list from data |
| Banned word | a new check | import `banned_word_problems` | D5SEM-03 sweep |
| Store reading | `os.walk` + open | `run_service_store.read_run` / `read_sealed_files` (in tests) | Link-free checks and root refusals (`run_service_store.py:620-716`) |
| Digest of a materialised record | new formula | `sha256(content_text.encode("utf-8"))`, the `_plain_record` rule (`demo3_fixture_run.py:357-366`) | Must equal what the run cited |

**Key insight:** every value the report prints already exists, either in a store record or as a field of
`build_results`. The renderer only arranges values and attaches citations. Any computation it adds is a second
source of truth that the checker cannot re-run.

## Carried Findings: verdict per item (input to `.planning/v7.0-CLEANUP-LIST.md`, D77-15/17)

Current line numbers at `de7a7d34bf`. The review files cite earlier line numbers. "Forced?" asks whether a Phase 77
requirement turns the item into a break under the recommended design.

| Id | Current file:line | What | Forced? | Why it breaks no Phase 77 requirement |
|---|---|---|---|---|
| IN-01 | `src/hayes_verify/demo5_labels.py:370-402` (index bound only by base digest at `:378`) | Retained index not checked against its `materialised_manifest_sha256` or the run's `retained_set_sha256` | No | D77-03 re-verifies against the **materialised** manifest, which is bound to the package (`:382-388`); the index is used only for origin agreement |
| IN-02 | `demo5_read_model.py:368-373` (parse), `:246-253`, `:238-243`; `demo5_labels.py:230`, `:243`, `:247-249` | Malformed inputs raise uncoded exceptions | No | The renderer propagates them, which fails closed. The checker catches every exception and reports a mismatch. No Phase 77 test needs a code on a malformed input |
| IN-03 | `demo5_read_model.py:363-364`, `:375-376` | `table`/`schema` overrides bypass validation | No | `render_report` and the checker do not expose or pass the overrides |
| IN-04 | `demo5_read_model.py:415-419` | Retained set ignored for non-SEALED runs | No | Non-SEALED rows cite no records (`cited_records: []`, measured), so no re-verification state is shown |
| IN-05 | `demo5_labels.py:130`, `:230`, `:243` | `EMS-CTRL-\d{3}` prefix match | No | The renderer does not parse labels; `synthetic_controls_label` is printed verbatim and cited |
| IN-06 | `demo5_labels.py:252-261` | Mixed-origin edge displays | No | Ruled words unchanged; per-record origins (D5TRACE-02) make the edge case visible; neither shape occurs in fixtures |
| IN-07 | `docs/demo5/RESULTS.schema.json:3` (`$id` READ_MODEL), `:231-232` (category enum); `demo5_read_model.py:310` vs `:390-391` | Schema hygiene | No | The renderer reads the order from the table (D77-10); `outcome_display` is cited as a derivation, so its value is re-checked |
| GI-01 | as IN-02 plus `demo5_labels.py:230`/`:243` (`re.findall` on a non-str label) | Wrong-type and empty shapes uncoded | No | Same as IN-02 |
| GI-02 | `demo5_read_model.py:273-288`, `:264-270` | Null and duplicate codes are caught only by `READ_OUTPUT_INVALID` | No | Still fails closed, coded |
| GI-03 | `demo5_read_model.py:287-288` (R043 branch) | R043 breadth | No: **ruled** GR76-03 "Keep as ruled" | Record as ruled, not as debt |
| GI-04 | `demo5_read_model.py:256-261`, `:277-278` | AUTHORITY_GAP/NOT_APPLICABLE first-code keying | No | No evaluator emits either outcome (research §1.1); the renderer cites the read model's category |
| GI-05 | `demo5_labels.py:315-318`, `:326-343` | A differing digest off the fetched path reads synthetic silently | No (by D77-03's wording: "each target-fetched record") | Agent-pick option: re-verify **every** cited record against the materialised manifest when the set is given. This costs one loop and would partly close GI-05, but showing the state on non-fetched records goes beyond D77-03's display rule. Recommend carry |
| GI-06 | `demo5_labels.py:130`, `:239-244` | Omit-only check inherits IN-05 | No | As IN-05 |
| GI-07 | `tests/suite_shards.json:21` (shard-1 `seconds` 2992.53); `demo5_labels.py:412-415` shadowed by `demo5_read_model.py:382`/`:213-218` | Unmeasured seconds; shadowed `ORIGIN_FIXTURE_NOT_BOUND` | No, but **touch**: Phase 77 re-measures any shard it adds to (P4) | If the new files go to shard-1, its `seconds` is re-measured then, which closes GI-07's first point as a side effect |
| GW-01 | `demo5_labels.py:321-323`, `:331-335` | Malformed cited digest read as fetched | Closed in 76-10 (GR76-01) | List as closed, with commit |
| GW-02 | `demo5_read_model.py:61-77` (docstring), pinned by `tests/test_demo5_read_model.py::test_a_run_blocked_on_its_fixture_corpus_is_refused_not_bound` | R018/R019 BLOCKED runs unreadable | No: **accepted** (GR76-02) | D77-14 covers "every terminal state the read model accepts"; R018/R019 are not accepted |
| demo0 timeout (D77-16) | `src/hayes_verify/demo0_summary.py:1181` (`_run_walk_git`), `:1212` (`_read_commit_parents`), `:1234` (`_is_ancestor_of`), `:1252` (`walk_milestone_commits`) | ~8,341 git subprocesses, ~600 s per build | No | Tolerated ids, only as `subprocess.TimeoutExpired`: `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` and `::test_a_non_volatile_or_sibling_difference_between_builds_is_detected` (76-03-SUMMARY.md:186-191). Known baseline failures: `test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`, `test_demo0_summary.py::test_a_stale_provenance_value_is_detected`, `::test_every_provenance_entry_resolves_to_the_emitted_value` (76-03-SUMMARY.md:179-181) |

**Conclusion:** no item is folded under the recommended design. 77-01 is the cleanup list alone. If the planner
instead chooses a renderer test asserting a **coded** refusal for malformed store input, IN-02/GI-01 become forced
and must be named in that plan (D77-15).

## Common Pitfalls

### Pitfall 1: Package index ≠ manifest index
**What goes wrong:** the pointer `/controls/<i>` uses the manifest order, but the package can be reordered (76 has a
reordered-package test). **How to avoid:** build `k` from `{c["control_id"]: k for k, c in enumerate(package["controls"])}`.
Do the same for `j` in `terminal.control_accounting`. **Warning sign:** the checker passes on fixtures only because
both orders coincide. Plant a reordered package (bytes + recomputed `terminal.package_sha256`).

### Pitfall 2: Phase 15 discovery-token collision
Any string in a `src/hayes_verify` module containing `applicability` + `_state` or `live_` + `evaluat` reclassifies a
DEMO-0 component silently. "Applicability dimension" is safe. A field or literal `applicability_state` is not.
`test_demo5_purity.module_problems` checks the tokens. Also run `tests/test_demo0_component_discovery.py`.

### Pitfall 3: New demo5 module turns `test_demo5_purity` red until three constants change
`test_the_demo5_module_set_is_the_expected_one` (`:317-320`) asserts `glob("demo5_*.py") == EXPECTED_MODULES`. A new
module needs `EXPECTED_MODULES`, `ALLOWED_FIRST_PARTY` (`:60-70`) and a `CLOSURE_PINS` entry. Pin comment: "Never
edited to fit a measurement; a difference is a STOP". Pre-register the pins in the plan (below), then measure.

**Pre-registered closure pins (measured with the test's own functions on stand-in modules in the scratchpad):**
- `demo5_citations` (imports `__future__`, `json`, `re`, `collections.abc`, `typing` only): tops
  `{__future__, collections, json, re, typing}`; first_party `{hayes_verify.demo5_citations}`; dynamic `{}`.
  If it adds `hashlib`, add that top.
- `demo5_report` (imports `demo5_labels`, `demo5_read_model`, `demo5_semantics`, `demo5_citations`, `hashlib`,
  `json`, `re`, `collections.abc`, `typing`): tops are exactly the `demo5_read_model` pin
  (`tests/test_demo5_purity.py:150-167`); first_party is the `demo5_read_model` pin (`:168-188`) plus
  `hayes_verify.demo5_report` and `hayes_verify.demo5_citations`; dynamic `{hayes_verify.aa4_run_record_sink:open}`.
- `demo5_labels` gaining a public function with no new import: pin unchanged.

### Pitfall 4: Redaction false positives on URLs and pointers
The case-c label and the manifest carry `https://github.com/...`. Citations carry `#/controls/...` and
`derive:x/y`. A naive `/\w+/` absolute-path regex flags all of these. Use the look-behind in Pattern 6. Check that
the pattern passes all six clean renders **before** asserting the plants (the "rehearse over a real render" lesson).

### Pitfall 5: Store-root check by basename
The fixture root's last component is `store`, and structural text may say "store". Compare the **full** root (native,
posix and JSON-escaped forms), never its basename.

### Pitfall 6: Ruled sentences exceed 100 characters
D77-05..08 are each over 100 characters. `tests/test_lint_line_length_regression.py` pins the exact set of single-token
carve-out lines, so ruff-clean is not enough. Split each constant into implicitly concatenated literals of at most
100 characters per line. Assert the joined value in the test, and run the line-length gate after ruff.

### Pitfall 7: Consumption-record sweeps in shard 2
`tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` refuses a rebinding of
`monkeypatch` or `inspect` (`with ... as monkeypatch` counts), and refuses dynamic constructs in files naming
`demo1b_run`. `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record` refuses the v6.7
record or marker name as any string. In-memory load-bearing legs must take `monkeypatch` as a **parameter** only.
Put both nodes in every plan that adds a test file.

### Pitfall 8: The D77-07 sentence on runs that did not seal
For BLOCKED and FAILED fixtures, every row has `evidence_origin: None` (measured: FAILED 21 unassessed, origins
`{None: 21}`). So a=b=c=d=0 with N=21. That is true under the counting rule ("rest only on ..."), and the sentence
wording is ruled. Do not reword it or add a clause. If the planner thinks it reads ambiguously, that goes to the
developer (D77-05..09: "changes go back to the developer").

### Pitfall 9: `fixture_statement` is null when the run did not seal
`run.fixture_statement` is `None` without a package (`demo5_read_model.py:405`). D77-09 says "each one cited". For
BLOCKED and FAILED there is no `package.json` to point into. Cite `derive:fixture_statement`, printed `null`, or use a
structural line. This is the planner's pick (structural wording is discretion). The checker must still resolve
whatever is printed.

### Pitfall 10: Verification subsets hide full-suite gates
The line-length gate, both consumption sweeps, the credential sweep (repo-wide, untracked included), the shard
partition test and the demo0 set all fail only outside a per-plan subset. Name them in every plan's verify set.

## Code Examples

### Claim helpers to copy (verbatim behaviour)
```python
# Source: src/hayes_verify/demo0_report.py:281-300
CLAIM_PATTERN = re.compile(r"\*\*(.+?)\*\* \(source: `([^`]+)`\)")
def render_claim_value(value):  # compact, sorted-key JSON
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(", ", ": "))
def render_claim(value, citation):
    return f"**{render_claim_value(value)}** (source: `{citation}`)"
def extract_claims(text):
    return tuple({"printed": m.group(1), "citation": m.group(2), "offset": m.start()}
                 for m in CLAIM_PATTERN.finditer(text))
```
The parity test asserts `demo5_citations.CLAIM_PATTERN.pattern == demo0_report.CLAIM_PATTERN.pattern`, and the same
output from both `render_claim` functions over a value list (str, int, None, list, dict, a non-ASCII str).

### Reading a fixture store into the records map (tests support)
```python
# Source: tests/demo5_run_fixtures.py:61-83 and src/hayes_verify/run_service_store.py:620-716
def store_records(store_root: Path, repository_root: Path, run_id: str) -> dict[str, bytes]:
    manifest, events = store.read_run(run_id=run_id, store_root=store_root, repository_root=repository_root)
    package, terminal = store.read_sealed_files(run_id=run_id, store_root=store_root, repository_root=repository_root)
    base = f"runs/{run_id}"
    records = {f"{base}/manifest.json": manifest, f"{base}/terminal.json": terminal}
    if package is not None:
        records[f"{base}/package.json"] = package
    records.update({f"{base}/events/{name}": data for name, data in events})
    return records
```
`RunRecords` does not keep the store root. The fixtures write `<base>/<name>/case<N>/store` and `.../repo`, where
`N` is a module-global counter (`tests/test_run_service_entry.py:279-293`). The support module finds them with
`sorted((base / name).glob("case*/store"))` and asserts exactly one, or adds a field without editing
`demo5_run_fixtures.py`. Leaving the 76 helper untouched is preferred.

### Determinism legs (D5DET-01)
1. The same bytes rendered twice in one process: `a == b`, and `"\r" not in a`.
2. Two independent fixture runs in two `tmp_path_factory` directories give byte-identical renders. The run id is
   deterministic: `SVC-5777b22f…` in every fixture run, measured. So no temp path can leak in.
3. Optional: render the same record bytes (written under `tmp_path` with `write_bytes`) in two child processes via
   `sys.executable` with `PYTHONHASHSEED` 0 and 1, and compare sha256. Precedent:
   `tests/test_demo0_terminal_determinism.py:57-71`, `:236`. Rendering is fast, unlike the demo0 build.

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| Citations confined to `generated/demo/` by path resolution (`demo0_report.py:336-380`) | Citations resolved only as keys of a caller-built records map | This phase (recommended) | No file-system traversal surface in src |
| Origin by slot (D76-17) | Origin per record, by digest (G76-01, GR76-01) | 76-07/76-10 | The renderer must take per-record kinds from `demo5_labels`, not recompute them |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | "Support dimension" means the read model's outcome category, condition codes and `unresolved_condition`; "applicability dimension" means `applicability_source`, `authority_gap_reason` and `input_problem` | Open Question 1 | If the developer meant `demo3_support_derivation`'s fixture_evaluable/live_reachable (research §1.1 row "Support dimension (inputs)"), a new input (docs/demo3 design records) and its citation root would be needed |
| A2 | D5TRACE-02 "origin" means the per-record origin label (not only the control's) | Pattern 5 | If only control origin is meant, the new `demo5_labels` function is optional |
| A3 | The sentences in `77-DISCUSSION-LOG.md` table rows equal the CONTEXT.md D77-05..08 text (checked by eye) | Validation | A test pinning the constants to one source fails if they differ by a character; the test will show it |

## Open Questions (RESOLVED)

1. **What are "the support and applicability dimensions" (D5RPT-01, D77-13)?**
   - What we know: the read model has no `support` field. The package keeps only `applicability_source`, and
     `applicability_rule_citations` is `[]` on all rows (research §4 "Applicability gap").
   - What's unclear: whether the developer expects the DEMO-3 support derivation (not in the package).
   - Recommendation: treat it as an agent pick, recorded as such. The support dimension is the category, the
     condition codes and `unresolved_condition`; the applicability dimension is `applicability_source`,
     `authority_gap_reason` and `input_problem`, all cited by store pointer. If the orchestrator judges this a real
     divergence, ask before planning.
   - RESOLVED: developer ruling R77-P1 "Read-model fields (Recommended)" (77-PLANNING-RULINGS.md).
2. **The D77-09 citation of a null `fixture_statement` on non-SEALED runs** (Pitfall 9). This is the planner's
   pick. Recommend `derive:fixture_statement`.
   - RESOLVED: agent pick AP77-01 (77-PLANNING-RULINGS.md); applied in 77-02 to `fixture_statement` only.
3. **Does the summary list 7 category counts (including "no category") or 6?** D77-11 says "every category's
   count". The table's `categories` has 7 entries. Recommend 7, read from the table.
   - RESOLVED: agent pick AP77-02 (77-PLANNING-RULINGS.md); seven counts, read from the table.
4. **Where the store-root wrapper lives for Phase 78.** Recommend `tests/demo5_report_support.py`, which Phase 78's
   skip-when-absent test imports. The src checker stays pure over bytes.
   - RESOLVED: planner pick in 77-02 (`tests/demo5_report_support.py::store_records`; src stays pure). The
     related zero-count question for the D77-07 sentence on BLOCKED/FAILED runs is AP77-03 (the ruled sentence
     renders unchanged with zeros).

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12.10 | -- |
| jsonschema | read model | yes | 4.26.0 | -- |
| pytest | tests | yes | 8.4.2 | -- |
| git (read-only `ls-files`) | credential sweep, line-length gate | yes | -- | -- |

**Missing dependencies:** none. The v6.7 store is deliberately **not** used (scope).

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 with the `tests.aa4_suite_netblock` plugin |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]`; shards in `tests/suite_shards.json` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_citations.py tests/test_demo5_report.py tests/test_demo5_report_hygiene.py` |
| Full suite command | 6 shards of ~50-60 min each (hours); never in a plan; background only |

### Phase Requirements → Test Map (each with its planted negative control)
| Req / SC | Behavior | Test (proposed name) | Planted control | File Exists? |
|---|---|---|---|---|
| D5RPT-01 / SC1 | every section present in every fixture render (plain, retained, retained+matching record, partial, blocked, failed) | `test_every_fixture_render_has_every_section` | the render with one heading removed is reported | ❌ Wave 0 |
| D77-10/12 | sections follow `table["categories"]`, 7 of them | `test_the_category_sections_follow_the_table_order` | a table copy with two categories swapped gives a different order (in memory) | ❌ |
| D77-11 | empty section says "No controls in this category."; summary lists every count including 0 | `test_an_empty_category_says_so` | -- (the blocked section is always empty: non-vacuous) | ❌ |
| D77-12 | a "no category" control lands in the seventh section | `test_a_no_category_control_has_its_own_section` | crafted NOT_APPLICABLE row (package + terminal accounting + recomputed digest, in memory) | ❌ |
| D5TRACE-01 / SC2 | `claim_mismatches == []` over every render | `test_every_printed_value_re_resolves` | `test_a_planted_drift_is_caught`: a count (`derive:origin_count/...`), an outcome, a digest and a store byte, each reported | ❌ |
| D5TRACE-01 | no digit outside a claim span | `test_no_number_stands_outside_a_claim` | an inserted bare `14` is reported | ❌ |
| D5TRACE-01 | citations resolve only inside the run records | `test_a_citation_outside_the_run_records_is_refused` | `..`, a drive path, a leading `/`, a backslash, an unknown file, a second run id | ❌ |
| D77-04 | claim form equals demo0_report's | `test_the_claim_form_is_demo0_reports` | a pattern with one changed character differs | ❌ |
| D5TRACE-02 / SC2 | each cited record shows id, digest, record origin, source class | `test_every_cited_evidence_record_shows_id_digest_origin_and_source_class` | a render with one source-class claim removed is reported | ❌ |
| D5TRACE-02 | per-record kinds agree with control origins | `test_the_record_kinds_agree_with_the_control_origins` | in memory, a kind flipped is reported | ❌ |
| D77-03 | states shown on fetched records, with and without the set | `test_each_fetched_record_states_its_reverification` | -- | ❌ |
| D77-03 | mismatch refuses the render | `test_a_retained_digest_mismatch_refuses_the_render` | `test_the_retained_reverification_is_load_bearing` (predicate blinded via the `monkeypatch` parameter: the plant renders) | ❌ |
| D77-14 | header states terminal state, reason code and stopped_at, cited, before the summary, for every state | `test_the_run_header_precedes_the_summary_in_every_state` | -- | ❌ |
| D5LIM-01 / SC3 | four statements verbatim + "From the run record" with cited record text | `test_the_limitations_carry_the_four_ruled_statements` (after replacing each claim by its value) | each statement removed in turn is reported | ❌ |
| D5LIM-01 | src constants equal the ruling record | `test_the_limitation_sentences_are_the_ruled_ones` (reads the `77-DISCUSSION-LOG.md` option rows, as `q9_selected_display` reads the rulings file) | a one-word change is reported | ❌ |
| D5RED-01 / SC4 | no absolute path, store root or token shape in any render | `test_no_render_carries_a_path_a_store_root_or_a_token` | one plant per class (built at run time) | ❌ |
| D5DET-01 / SC4 | byte-identical renders; no clock or environment | `test_two_renders_of_the_same_inputs_are_byte_identical` (+ two stores, + two hash seeds) and `test_each_demo5_module_is_pure[demo5_report]` | an in-memory renderer that appends a counter differs | ❌ |
| D5SCH-02 / SC5 | no percentage beside an outcome or category word | `test_no_percentage_sits_beside_an_outcome_in_a_render` (imports `percent_problems`) | `"criterion matched 48%"` and `"PASS 50%"` inserted, each reported | ❌ |
| D5SEM-03 (renders) | no render contains "compliant" | `test_no_render_spells_the_banned_word` (imports `banned_word_problems`) | planted fragment-built word | ❌ |
| D5GOV-01 | purity and closure pins for the new modules | `tests/test_demo5_purity.py` (edited) | existing load-bearing tests | ✅ (edit) |
| D76-14 / Q-scope | no label text, "live", `.planning` or run_service import in the new modules | `test_the_report_modules_never_spell_a_label_or_read_planning` (imports `label_text_problems`, `store_read_problems`) | planted source strings | ❌ |

### Sampling Rate
- **Per task commit:** the quick run plus `tests/test_demo5_purity.py`.
- **Per plan (verify set):** the quick run, `tests/test_demo5_purity.py`, `tests/test_demo5_read_model.py`,
  `tests/test_demo5_labels.py`, `tests/test_run_service_pins.py`, `tests/test_run_service_crash_matrix.py`,
  `tests/test_demo0_component_discovery.py`, `tests/test_suite_shard_partition.py`,
  `tests/test_lint_line_length_regression.py`, `tests/test_aa4_suite_credential_sweep.py`,
  `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`,
  `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`. Run them as one background
  process (Phase 76's set took 883 s). Check the venv-python count is 0 first.
- **Phase gate:** the demo0 subset before/after (`tests/test_demo0_*.py`, 31 files), tolerating only the two
  timeout ids as `TimeoutExpired` and the three baseline ids above. Then the full sharded suite, background.

### Wave 0 Gaps
- [ ] `tests/demo5_report_support.py`: store-root reading, the six fixture renders, `redaction_problems`,
  claim-stripping helper
- [ ] `tests/test_demo5_citations.py`, `tests/test_demo5_report.py`, `tests/test_demo5_report_hygiene.py`
- [ ] `tests/test_demo5_purity.py`: three constants edited with the pre-registered pins
- [ ] `tests/suite_shards.json`: each file assigned (sorted), with `collected` (from `--collect-only`) and
  `unsharded_collected` updated, and `seconds` re-measured for the receiving shard (< 3600; shard-1 has the most
  headroom at 2992.53)

## Security Domain

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | -- (no credential is handled; no network) |
| V3 Session Management | no | -- |
| V4 Access Control | no | -- |
| V5 Input Validation | yes | `build_results` schema validation (existing); closed-set citation resolution; `REPORT_VALUE_UNSAFE` refusal |
| V6 Cryptography | yes (integrity only) | sha256 via `hashlib`; no hand-rolled crypto; the keyless-chain limit is disclosed (D77-06), not solved |
| V7 Error handling / logging | yes | refusal messages carry codes and ids, never a path (the `ReadModelRefused`/`LabelRefused` convention) |
| V8 Data protection | yes | D5RED-01 test-side redaction |

### Threat inputs for the plans' STRIDE registers (each mitigation names an executable check)
| Threat | STRIDE | Mitigation → enforcing check |
|---|---|---|
| A printed value drifts from its record | Tampering / Repudiation | `test_every_printed_value_re_resolves` + `test_a_planted_drift_is_caught` |
| A number printed without a citation | Repudiation | `test_no_number_stands_outside_a_claim` |
| A fetched record's digest is not the retained text | Tampering | `test_a_retained_digest_mismatch_refuses_the_render` + `test_the_retained_reverification_is_load_bearing` |
| Synthetic evidence shown as target evidence | Spoofing (misrepresentation) | `test_the_record_kinds_agree_with_the_control_origins`; existing `tests/test_demo5_labels.py::test_no_synthetic_only_result_is_presented_as_about_the_target` |
| Citation path escapes the run records | Tampering / Info disclosure | `test_a_citation_outside_the_run_records_is_refused` |
| Record text forges or splits a claim (backtick, `**`) | Tampering | `test_a_value_that_could_forge_a_claim_is_refused` (`REPORT_VALUE_UNSAFE`) |
| Absolute path, store root or token in the render | Info disclosure | `test_no_render_carries_a_path_a_store_root_or_a_token` |
| A refusal message echoes the store root | Info disclosure | `test_no_refusal_or_mismatch_line_carries_the_store_root` (planted mismatch and refusal under `tmp_path`, assert the root is absent) |
| Percentage or "compliant" makes a compliance claim | Spoofing (misrepresentation) | `test_no_percentage_sits_beside_an_outcome_in_a_render`, `test_no_render_spells_the_banned_word` |
| Ruled wording reworded | Repudiation | `test_the_limitation_sentences_are_the_ruled_ones`; `label_text_problems` over the new modules |
| Nondeterministic output | Tampering (unverifiable) | `test_two_renders_of_the_same_inputs_are_byte_identical` |
| Renderer reads clock/env/network or writes | Elevation / Info disclosure | `test_each_demo5_module_is_pure[demo5_report]`, `[demo5_citations]`, `test_each_demo5_module_closure_matches_its_pin[...]` |
| A test reads the real v6.7 store | Scope | `test_the_report_tests_name_no_v67_run_path` (fragment-built needle over the new test files), or `accept` with rationale if the planner judges the consumption sweeps sufficient |
| Discovery-token collision (DEMO-0 inventory falsified) | Tampering | `module_problems` (tokens) + `tests/test_demo0_component_discovery.py` |
| Bare interpreter analyses the sibling worktree (T-1-28) | Tampering | `scripts/claude_hooks/guard.py` denies bare `python`/`pytest`; every verify command starts `./.venv/Scripts/python.exe` |
| Protected worktree disturbed (T-1-11) | Tampering | `git status --porcelain \| wc -l` equal before and after each plan (266 at research time, plus the plan's own new paths) |
| Keyless chain: a forger recomputes every digest | Tampering | **accept**: disclosed by D77-06 (T-42-05); no key exists to verify |

## Recommended Plan Split

| Plan | Wave | Content | Requirements | Files |
|---|---|---|---|---|
| 77-01 | 1 | `.planning/v7.0-CLEANUP-LIST.md` from the verdict table above (17 rows + demo0 timeout); no code | D77-15..17 | the list |
| 77-02 | 1 | `demo5_citations` (copied claim form + parity, pointer walk, grammar, closed-set store resolution, derivation parse) + purity pin + shard | D5TRACE-01 (mechanism) | `src/hayes_verify/demo5_citations.py`, `tests/test_demo5_citations.py`, `tests/test_demo5_purity.py`, `tests/suite_shards.json` |
| 77-03 | 2 | `demo5_labels` per-record kinds; `demo5_report.render_report` (header, summary, 7 sections, control detail, evidence rows, re-verification), derivation registry, `claim_mismatches`; support module | D5RPT-01, D5TRACE-01, D5TRACE-02, D77-03/10..14 | `src/hayes_verify/demo5_report.py`, `src/hayes_verify/demo5_labels.py`, `tests/demo5_report_support.py`, `tests/test_demo5_report.py`, `tests/test_demo5_labels.py` (one test), purity, shards |
| 77-04 | 3 | limitations section (D77-05..09) in the renderer; hygiene tests: limitations, redaction, determinism, SC5 percentage, banned word | D5LIM-01, D5RED-01, D5DET-01, D5SCH-02 (Markdown) | `src/hayes_verify/demo5_report.py`, `tests/test_demo5_report_hygiene.py`, shards |

77-02 and 77-03 both edit `tests/test_demo5_purity.py` and `tests/suite_shards.json`, so they must run in
sequence, never in parallel. 77-01 can run beside 77-02.

## Sources

### Primary (HIGH confidence, read in the current tree)
- `src/hayes_verify/demo5_read_model.py` (whole file), `demo5_labels.py` (whole), `demo5_semantics.py` (whole)
- `src/hayes_verify/demo0_report.py:1-80`, `:276-402`; `demo0_summary.py:1181-1252`
- `src/hayes_verify/run_service_store.py:61-69`, `:415-450`, `:620-716`, `:911`; `run_service_retained.py:1-145`,
  `:315-320`; `demo3_fixture_run.py:155-157`, `:357-366`, `:440-470`; `run_service_terminal.py:36-39`, `:150-170`
- `tests/demo5_run_fixtures.py`, `tests/test_demo5_purity.py`, `tests/test_demo5_semantics_table.py:185-225`,
  `tests/test_demo5_results_schema.py:58-160`, `tests/test_demo5_read_model.py:20-155`, `:865-940`,
  `tests/test_aa4_launcher_purity.py:51-63`, `:320-340`, `tests/test_aa4_suite_credential_sweep.py:128-160`,
  `tests/test_demo2_layer_confinement.py:34-76`, `:159-166`, `tests/test_suite_shard_partition.py`,
  `tests/suite_shards.json`, `tests/test_run_service_entry.py:279-394`
- `docs/demo5/SEMANTICS_TABLE.json` (68 rows, 7 categories, measured), `docs/demo5/RESULTS.schema.json:3`, `:231`
- Planning: 77-CONTEXT, 77-DISCUSSION-LOG, REQUIREMENTS, ROADMAP §77, v7.0 start rulings, 76-REVIEW, 76-REVIEW-GAPS,
  76-REVIEW-GAPS-RULINGS, 76-PLANNING-RULINGS (R76-P4), 76-VERIFICATION, 76-03-SUMMARY, research/v7.0/RESEARCH.md
  §1, §4, §7, §8
- Scratch probes (written only under the session scratchpad): four fixture runs through `build_results` (shapes,
  counts 14/2/1/4, no path leakage in store records, deterministic run id); closure measurement of stand-in modules,
  and of a module importing `demo0_report`

### Secondary / Tertiary
- None. No web source was needed (codebase-only phase, as the v7.0 Q6 ruling framed it).

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH. No new package; versions measured.
- Architecture: HIGH for inputs, layout and closures (measured). MEDIUM for the grammar and module split
  (agent picks inside the discretion area).
- Pitfalls: HIGH. Each is tied to a file:line or a measured probe.
- Carried-finding verdicts: HIGH for the code facts. The "not forced" verdicts depend on the recommended checker
  design (broad catch), as stated.

**Research date:** 2026-12-08
**Valid until:** the next commit touching `src/hayes_verify/demo5_*`, `tests/test_demo5_purity.py` or
`tests/suite_shards.json`. Re-check line numbers then.
