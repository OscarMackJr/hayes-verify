# Phase 77: Markdown Report -- Citations, Limitations, Redaction, Determinism - Context

**Gathered:** 2026-12-08
**Status:** Ready for planning

<domain>
## Phase Boundary

The Markdown report renders from the Phase 76 read model (`demo5_read_model.build_results`). It contains:
- an executive summary, with counts per ruled category and per evidence origin and no percentages;
- a section for each ruled category;
- control detail, with the support and applicability dimensions;
- the evidence and provenance trace;
- limitations.

Every printed value is a citation that re-resolves to its source. The render contains no absolute path, no store
root and no token shape, and two renders of the same inputs are byte-identical.

Requirements: D5RPT-01, D5TRACE-01, D5TRACE-02, D5LIM-01, D5RED-01, D5DET-01, and D5SCH-02's Markdown clause
(ROADMAP Phase 77 SC5, carried from Phase 76 by ruling R76-P4, `f4e4c33e8d`).

The scope is fixture-only (CLAUDE.md § Scope; v7.0 Q2/Q10). Phase 77 reads nothing under `C:/temp/v67-run`. The one
real render is Phase 78's job.

</domain>

<decisions>
## Implementation Decisions

Every decision below is the developer's answer, given through the orchestrator's own `AskUserQuestion` in this
discussion (2026-12-08). Each answer took the Recommended option. They are recorded verbatim in
`77-DISCUSSION-LOG.md`.

### Citations (D5TRACE-01, D5TRACE-02)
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

### Limitations wording (D5LIM-01): the developer's wording ruling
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

### Report layout (D5RPT-01)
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

### Carried debt (Q4 done rule)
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

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Binding rulings and requirements
- `CLAUDE.md`: the threat-model rule (every mitigate row names its check), interpreter binding
  (`./.venv/Scripts/python.exe`), the protected worktree, and § Scope.
- `.planning/REQUIREMENTS.md`: D5RPT-01, D5TRACE-01/02, D5LIM-01, D5RED-01, D5DET-01, D5SCH-02 (Markdown clause),
  D5GOV-01, and the Out of Scope table.
- `.planning/ROADMAP.md`, § Phase 77: the goal and SC1-SC5.
- `.planning/v7.0-MILESTONE-START-RULINGS.md`: Q2/Q10 (read scope), Q3 (outputs; review supplements out), Q4 (the
  done rule and the cleanup list), Q7 (disclosure and origin labels), Q9 ("PASS (criterion matched)", never
  "compliant").
- `.planning/phases/76-results-contract-schema-read-model-labels/76-CONTEXT.md`: D76-09..14 (run-label wording,
  ruled) and D76-17 (as amended by G76-01).
- `.planning/phases/76-results-contract-schema-read-model-labels/76-PLANNING-RULINGS.md`: R76-P4 (D5SCH-02's
  Markdown clause is carried to 77 SC5).
- `.planning/phases/76-results-contract-schema-read-model-labels/76-GAP-RULINGS.md`,
  `76-CHECKPOINT-G03-PLACEHOLDERS.md` (option-b) and `76-REVIEW-GAPS-RULINGS.md` (GR76-01..03): the current
  read-model behaviour that the report sits on.

### Carried findings, the source of the cleanup list
- `.planning/phases/76-results-contract-schema-read-model-labels/76-REVIEW.md`: IN-01..07. This file must stay
  byte-unchanged, because the rulings cite its ids.
- `.planning/phases/76-results-contract-schema-read-model-labels/76-REVIEW-GAPS.md`: GW-01/02 and GI-01..07.
- `.planning/phases/76-results-contract-schema-read-model-labels/76-VERIFICATION.md`: the re-verification's list of
  absent and empty fields that raise uncoded errors (the GI-01/IN-02 lineage).
- `.planning/phases/76-results-contract-schema-read-model-labels/76-03-SUMMARY.md`: the demo0 baseline ids and the
  measured cause of the determinism timeout.

### Research (agent-written, not binding)
- `.planning/research/v7.0/RESEARCH.md` §4: traceability, the keyless chain and the applicability gap. Line ~500
  holds the candidate limitations checks.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `src/hayes_verify/demo0_report.py`:
  - `CLAIM_PATTERN`, `render_claim_value` and `render_claim` (:281-291), `extract_claims`, and
    `claim_mismatches` (:383). This is the inline citation form and checker that D77-04 adopts.
  - `resolve_citation` resolves against `repository_root`. Phase 77 needs a store-root resolver plus the
    derivation resolver (D77-01/02).
  - Before importing a demo0 module into a `demo5_` module, check the import closure, the purity pins and the Phase
    15 discovery tokens. Copying the pure helper may be the cleaner choice; the planner decides.
- `src/hayes_verify/demo5_read_model.py`: `build_results` is the renderer's only input path. Its rows are in
  `manifest.control_ids` order, its output is schema-validated, and it uses the `FIELD_*` constants for source field
  names.
- `src/hayes_verify/demo5_labels.py`: the run label (D76-11..13 wording), evidence origins, and placeholders.
- `src/hayes_verify/demo5_semantics.py` and `docs/demo5/SEMANTICS_TABLE.json`: the categories list (section order,
  D77-10) and the display words.
- `docs/demo5/RESULTS.schema.json`: the read-model output contract.
- `tests/test_aa4_launcher_purity.py::_KEY_MATERIAL_PATTERNS`: the token-shape patterns that D5RED-01 imports. Other
  purity tests already import it this way.
- `tests/demo5_run_fixtures.py`: the measured-shape fixture runs: clean SEALED with the 14/2/1/4 split, plus FAILED
  and BLOCKED variants.
- `src/hayes_verify/run_service_terminal.py` (:30-40): the source of the T-42-05 keyless-chain wording.
  `FIXTURE_LIMITATION` (:156) is record text, never edited (pick P1).

### Established Patterns
- `assert_pure` import-closure tests with a pinned closure set per `demo5_` module (R76-P1).
- Refusals are coded exceptions that fail closed. Planted negative controls prove each refusal fires. Disarm legs
  are in memory (`test_<rule>_is_load_bearing`), never on-disk mutation.
- Code never reads `.planning/`.
- Every new test file is assigned to a shard in `tests/suite_shards.json` by the plan that creates it.

### Integration Points
- Renderer input: `build_results(...)` output, plus the store records for citation resolution.
- Phase 78 calls the renderer on the real v6.7 store and retained set, and writes the result outside the repo.

</code_context>

<specifics>
## Specific Ideas

- The ruled limitation sentences in D77-05..08 are exact strings. The D5LIM-01 presence test should assert them
  verbatim.
- The run header comes before the executive summary and carries the D76-11..13 run label, cited.
- "PASS (criterion matched)" is the PASS display (Q9). "compliant" never appears; the existing ruled
  SUCCESS_SHAPED_WORDS still applies.

</specifics>

<deferred>
## Deferred Ideas

- The carried Phase 76 findings that break no requirement: `.planning/v7.0-CLEANUP-LIST.md` (D77-15, D77-17). They
  are not fixed in v7.0.
- The demo0 batched git walk (D77-16): cleanup list.
- The one real render over the v6.7 store and retained set, and the check of the fixture against the real package:
  Phase 78.
- Review supplements, dispositions and finding owners: DEMO-7 (Q3).

</deferred>

---

*Phase: 77-markdown-report-citations-limitations-redaction-determinism*
*Context gathered: 2026-12-08*
