---
phase: 77-markdown-report-citations-limitations-redaction-determinism
plan: 02
subsystem: demo5-report
tags: [D5RPT-01, D5TRACE-01, D5LIM-01, D5GOV-01, D77-01, D77-02, D77-04, D77-05, D77-06, D77-07, D77-08, D77-09, D77-10, D77-11, D77-12, D77-13, D77-14, R77-P1]
requires:
  - "77-01: hayes_verify.demo5_citations (CLAIM_PATTERN_TEXT, render_claim, extract_claims, store_citation, derive_citation, parse_derivation, resolve_store_citation)"
  - "Phase 76: demo5_read_model.build_results, demo5_labels, demo5_semantics, tests/demo5_run_fixtures.py"
provides:
  - "hayes_verify.demo5_report: render_report (pure, bytes in, Markdown out), category_heading, the twelve-name derivation registry, the ruled limitation constants, run_inputs, claim_mismatches, ReportRefused and four codes"
  - "tests/demo5_report_support.py: six fixture renders, store-relative records maps read through run_service_store readers"
  - "tests/test_demo5_report.py: 18 tests, each with its planted control"
affects: [77-03, 77-04, 78]
tech-stack:
  added: []
  patterns: ["every printed value is a claim whose citation the checker re-resolves: store pointer or named derivation re-run through build_results", "ruled sentences held as constants; the D77-07 sentence as fragments around its cited counts"]
key-files:
  created:
    - src/hayes_verify/demo5_report.py
    - tests/demo5_report_support.py
    - tests/test_demo5_report.py
  modified:
    - tests/test_demo5_purity.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "layout and structural strings (agent pick (not a ruling))"
  - "the twelve derivation names (agent pick (not a ruling))"
  - "D77-07 sentence held as LIMIT_ORIGIN_COUNT_FRAGMENTS (agent pick (not a ruling))"
  - "<reason_code> filling and REPORT_DISPLAY_UNFILLED (agent pick (not a ruling))"
  - "REPORT_VALUE_UNSAFE in-code refusal (agent pick (not a ruling))"
  - "checker catches every exception per claim, reports offset/type/code only (agent pick (not a ruling))"
  - "AP77-01 scope: only fixture_statement is cited derive: on unsealed runs (agent pick (not a ruling))"
  - "index by control id for package and accounting pointers (agent pick (not a ruling))"
requirements-completed: []  # none ticked by this plan; tracking is written by hand by the orchestrator
metrics:
  completed: 2026-12-08
  tasks: 3
  files: 6
---

# Phase 77 Plan 02: demo5_report -- sections, self-resolving claims, ruled limitations, checker Summary

This plan adds `hayes_verify.demo5_report`, the DEMO-5 Markdown renderer over the Phase 76 read model,
and its checker. `render_report` is a pure function. It takes the same bytes `build_results` takes and
returns Markdown. It reads no clock, environment, file or network, and writes nothing. Every printed
value is an inline claim (D77-04). Each claim cites either a store-relative record and pointer
(D77-01) or one of twelve named derivations (D77-02). `claim_mismatches` re-resolves every claim
against a records map, re-running `build_results` over the same bytes for the derivations. The
limitations section carries the developer's four ruled sentences verbatim (D77-05..D77-08), then the
run record's own text, cited (D77-09). The per-record evidence rows and the D77-03 re-verification
are left to plan 77-03, as the plan scopes them.

## Commits

| Task | Commit | Subject |
|---|---|---|
| 1+2+3 | `44b5b80e32` | feat(77-02): demo5_report -- sections, self-resolving claims, ruled limitations, checker (D5RPT-01, D5TRACE-01, D5LIM-01) |
| SUMMARY | this commit | docs(77-02): summary |

The plan commits Task 1's and Task 2's files in Task 3, together with the shard and estimate entries
(commit-before-verify). `git show --name-status --format= 44b5b80e32` lists `A` for
`src/hayes_verify/demo5_report.py`, `tests/demo5_report_support.py` and `tests/test_demo5_report.py`,
and `M` for `tests/test_demo5_purity.py`, `tests/suite_shards.json` and `tests/suite_estimates.json`.
It lists nothing else.

## Rulings implemented (verbatim selections)

- D77-01 "Store record (Recommended)"; D77-02 "Named derivation (Recommended)"; D77-04 "Inline (Recommended)".
- D77-05 "Full (Recommended)"; D77-06 "Plain (Recommended)"; D77-07 "All four (Recommended)"; D77-08 "Phrase +
  reason (Recommended)"; D77-09 "Yes, verbatim (Recommended)".
- D77-10 "Ruled table order (Recommended)"; D77-11 "Always present (Recommended)"; D77-12 "Own section
  (Recommended)"; D77-13 "Separate section (Recommended)"; D77-14 "Render, state up top (Recommended)".
- R77-P1 "Read-model fields (Recommended)" (77-PLANNING-RULINGS.md): the support dimension is printed as the
  category (`derive:category/<id>`), the condition codes and `unresolved_condition`; the applicability dimension as
  `applicability_source`, `authority_gap_reason` and `input_problem`; each is cited. The renderer takes no input
  beyond the read model's.
- R77-E1 (77-01 execution ruling) respected: `demo5_report` uses `citations.CLAIM_PATTERN_TEXT` /
  `extract_claims` only. It has no `re` import and no `re.compile`.

Recorded agent picks from 77-PLANNING-RULINGS.md (not rulings), as recorded there:
- AP77-01: a null `fixture_statement` on an unsealed run is cited `derive:fixture_statement` (printed `null` on the
  blocked and failed renders).
- AP77-02: the summary lists all seven category counts, read from `SEMANTICS_TABLE.json`.
- AP77-03: the D77-07 sentence renders unchanged with zero counts on BLOCKED and FAILED runs.

## Agent picks of this plan (each an agent pick (not a ruling))

- **Layout and structural strings**, agent pick (not a ruling). These are `# Run report`, `## Run`,
  `## Executive summary` (with `Controls by category:` and `Controls by evidence origin:`), one `## <heading>` per
  table category (`category_heading(word)` = `word[:1].upper() + word[1:]`, so the seventh is `## No category`),
  `## Control detail` with `### Control <id claim>`, `## Limitations` and `### From the run record`. The
  structural lines `No evaluator output: this control was not evaluated.` and `no evidence origin: not evaluated`
  are agent picks. `No controls in this category.` is D77-11's ruled line. No structural text holds a digit, and
  the field labels say "digest", never "sha256".
- **Derivation names**, agent pick (not a ruling): `control_count`, `category_count/<word>`,
  `origin_count/<label>`, `category/<id>`, `outcome_display/<id>`, `origin/<id>`, `origin_display/<id>`,
  `accounting_display/<id>`, `run_label`, `run_state_display`, `placeholder_controls`, `fixture_statement`.
- **The D77-07 sentence** is held as `LIMIT_ORIGIN_COUNT_FRAGMENTS` (six literal fragments). a, b, c and d are the
  counts for `labels.ORIGIN_SYNTHETIC`, `ORIGIN_TARGET`, `ORIGIN_MIXED` and `ORIGIN_PLACEHOLDER`, in that order.
  Agent pick (not a ruling).
- **`<reason_code>` filling**, agent pick (not a ruling). The run state display is filled with the terminal's
  reason code, and a not-evaluated control's display with its accounting row's reason code. A display still
  holding `<` is refused `REPORT_DISPLAY_UNFILLED`.
- **In-code refusal**, agent pick (not a ruling): a claim value whose rendering holds a backtick or `**` is
  refused `REPORT_VALUE_UNSAFE`. The detail names only the claim kind (store or derive). Redaction of paths,
  roots and tokens stays test-side (77-04).
- **The checker** catches every exception per claim and reports `<offset>: refused: <ExceptionType> <code>`. It
  never echoes `str(exc)` or the citation of a refused claim. Agent pick (not a ruling).
- **AP77-01 scope**, agent pick (not a ruling): `known_limitations` is cited by terminal pointer in every state.
  Only `fixture_statement` is cited `derive:` when the run did not seal.
- **Index by id** (Pitfall 1), agent pick (not a ruling): the package index `k` and the accounting index `j`
  come from `control_id` maps, never from manifest positions.

## Task 1: renderer, registry, checker, support module, purity pin

- **Closure (measured before the pin was written):** tops equal the `demo5_read_model` pin's 14 names exactly.
  first_party has 19 names: the read model's 17 plus `hayes_verify.demo5_report` and
  `hayes_verify.demo5_citations`. dynamic is `{hayes_verify.aa4_run_record_sink:open}`. This equals the
  pre-registered pin, and `module_problems` returned `[]`. The pin entry is written out in full in the existing
  multi-line form. `tests/test_demo5_purity.py` changed by additions only (`removed=0`), and its count went from
  12 to 14.
- **Smoke** (under SCRATCH `77-02-smoke2`), name / mismatches / `## ` headings / `### Control ` headings /
  empty-category lines / CR:
  `plain 0 11 21 4 False`, `retained 0 11 21 3 False`, `retained_matching 0 11 21 3 False`,
  `partial 0 11 21 4 False`, `blocked 0 11 21 6 False`, `failed 0 11 21 6 False`.
- **Task 1 verify:** purity `exit=0`, `14 passed in 2.11s`; AST check `forbidden 0`; `removed=0`; ruff
  `All checks passed!`. The first ruff run flagged one ISC004 (an implicitly concatenated f-string inside a
  list). I fixed it by hand by parenthesising the item (no `--fix`), then re-ran ruff.

## Task 2: tests/test_demo5_report.py

- **Verify:** `exit=0`, `18 passed in 1.96s`; `def test_` count `18`; `parametrize` `0`; rebinding grep `0`;
  `maxlen 100`; ruff `All checks passed!`.
- **RED: not applicable, with the reason.** The plan has Task 1 write the module before Task 2 writes the tests,
  so the first run of the file was against finished code. That first run (`77-02-t2-first.txt`) gave
  `18 passed in 2.08s` with no failing line. No ImportError, AttributeError or fixture error was counted as RED.
  Each of the 18 tests asserts its clean condition over the renders it names, then builds its plant in memory,
  asserts the plant differs from the original, and asserts the plant is reported. A pass therefore shows both
  that the clean condition held and that the plant fired.
- **Plants observed firing (each test passing):**
  1. `## Limitations` removed from the plain text -> `section_problems` == `["## Limitations"]`.
  2. The first two table categories swapped -> `order_problems` non-empty. The seventh heading is literally
     `## No category` in all six renders.
  3. The first `No controls in this category.` removed -> exactly one empty section. Empty counts 4, 3, 3, 4, 6, 6.
     `## Blocked` is exactly that line in every render, and every summary has seven category-count claims.
  4. Plant B (EMS-CTRL-009 -> NOT_APPLICABLE, codes `[]`, accounting outcome, `package_sha256` recomputed):
     EMS-CTRL-009 is under `## No category`; criterion matched `9`, no category `1`; `claim_mismatches` `[]`.
  5. The blocked `## Run` section moved after the summary -> `header_order_problems` non-empty. Terminal state,
     reason code and stopped_at match the pre-registered values in all six, as do `derive:run_state_display` and
     every `derive:accounting_display/<id>` on blocked and failed. Every blocked/failed control is `unassessed`.
  6. Retained `derive:category_count/criterion matched` printed 10 -> 11 -> `["criterion matched"]`.
  7. `support.mismatches` is `[]` for all six renders against the store maps read from their tmp store roots.
     Each render has store and derive claims.
  8. Drifts, each caught by exactly one line: (a) retained synthetic-fixture count 14 -> 15 gives
     `printed 15 resolved 14`; (b) plain EMS-CTRL-009 outcome `"PASS"` -> `"FAIL"`; (c) one hex character of the
     manifest digest claim; (d) `known_limitations[0]` changed in the store map's `terminal.json`, naming
     `#/known_limitations/0`.
  9. A bare `14` appended -> a digit found outside a claim. All six clean renders have none.
  10. The `- Input problem:` claim removed from one block -> `dimension_problems` ==
      `["/evaluator_output/input_problem"]`. Every EVALUATED control of plain and retained cites all five
      R77-P1 pointers and `derive:category/<id>`. Every blocked control cites `derive:category/<id>`,
      `/control_accounting/<j>/unresolved_condition` and both `NOT_EVALUATED_OUTPUT` lines.
  11. Plant C (package reversed, digest recomputed): the detail order is the manifest's, the EMS-CTRL-009 outcome
      cites `#/controls/20/evaluator_output/control_result/outcome`, and `claim_mismatches` is `[]`.
  12. Each of the four statements removed in turn -> `limitation_problems` names exactly that statement. All six
      renders carry the four in order, with N, a, b, c and d filled from the pre-registered figures (zeros on
      blocked and failed). The fixture statement uses the package pointer when SEALED and `derive:fixture_statement`
      printed `null` otherwise. Each render has two known-limitation claims.
  13. The discussion log's four ✓ rows (read by content) equal the src sentences, with the D77-07 fragments
      interleaved with `N`, `a`, `b`, `c` and `d`. A one-word change is not equal.
  14. `known_limitations[0]` planted `a` + backtick + `b`, and separately `a**b` -> `REPORT_VALUE_UNSAFE`.
  15. Load-bearing, observed in memory both through the `monkeypatch` parameter in the test and in a separate
      throwaway process that wrote only under SCRATCH:
      - armed: the backtick plant was refused `REPORT_VALUE_UNSAFE`;
      - disarmed (`_value_safe` replaced by a stand-in returning True): it rendered;
      - restored: it was refused `REPORT_VALUE_UNSAFE` again.
  16. `_filled_display("x <reason_code>", None)` -> `REPORT_DISPLAY_UNFILLED`; with `"CODE"` -> `"x CODE"`; None -> None.
  17. A claim citing the store root's posix form gives one `refused:` line. The drift (a) gives one line. None of
      the native, posix or JSON-escaped forms of either store root appears in any line.
  18. `derive:unknown_name` and `derive:category/EMS-CTRL-999` each give one `REPORT_DERIVATION_UNKNOWN` line.

## Pre-registered figures observed

Every figure the tests and the smoke run reach matched § Pre-registered figures:
- category counts (plain `0,5,6,0,0,10,0`; retained and retained_matching `0,5,5,0,1,10,0`; partial
  `0,5,6,0,0,10,0`; blocked and failed `21,0,0,0,0,0,0`);
- origin counts (`17,0,0,4`; `14,2,1,4`; `16,0,1,4`; `0,0,0,0`); N = 21;
- empty-category lines 4, 3, 3, 4, 6, 6;
- terminal state, reason code and stopped_at per state, run-state displays and accounting displays;
- events: SEALED runs 7 ending `0007-SEALED.json`, blocked 4 ending `0004-BLOCKED.json`, failed 7 ending
  `0007-FAILED.json` (measured by a separate fixture build under SCRATCH `77-02-events`); no package on blocked
  or failed;
- the fixture statement null on blocked and failed; known_limitations 2 entries in all six;
- Plant B (criterion matched 9, no category 1); Plant C (EMS-CTRL-009 at package index 20);
- both forging plants accepted by `build_results` and refused by the renderer;
- run id `SVC-5777b22fdd29...` (68 characters);
- the demo5_report closure; purity 12 -> 14; 18 tests; shard-1 246 -> 266; unsharded 9902 -> 9922.

No figure differed.

## Task 3: shard, estimate, verify, demo0

- **Estimate:** the single-file run gave `18 passed in 1.96s`. The entry `{"path": "tests/test_demo5_report.py",
  "seconds": 1.96, "summary_line": "18 passed in 1.96s"}` was inserted between `test_demo5_read_model.py` and
  `test_demo5_results_schema.py`.
- **Shard:** `tests/test_demo5_report.py` went into shard-1 in sorted position (after `test_demo5_read_model.py`,
  before `test_demo5_results_schema.py`). `tests/demo5_report_support.py` is not listed. Collect-only over
  shard-1 gave `266 tests collected`. Shard-1 `collected` went from 246 to 266 and `unsharded_collected` from 9902
  to 9922. `seconds` stayed at 2992.53, not edited. Both JSON files were written by code with LF; their diffs are
  additions plus the two count lines.
- **Porcelain:** 272 (PORC0 + 6) just before the code commit; 266 (PORC0) after `44b5b80e32`.
- **Per-plan verify set:** the exit file reads `0`; the summary line is `886 passed in 301.25s (0:05:01)`.
- **Demo0 after-run:** both baseline files were present with the pre-registered sha256
  (`9cfd758edf03e489362fe160c92841c975062361e129f07afb649e3552b88eb4`,
  `994776303119fad2ec49cdc04250dff847f05477f31cd5ea4ac296ea37529556`). The subset line was
  `3 failed, 1148 passed in 2276.38s (0:37:56)` (exit 1). The failing ids are exactly the baseline three:
  - `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`
  - `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`
  - `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`

  The result was `new []` and `subset_exit=0`. Neither tolerated determinism id failed.
- **Shard line** (verify one-liner): `266 9922 2992.53 True True False`; the estimates grep printed `1`.

## Deviations from Plan

- **[Rule 1 - lint] One ruff ISC004 in `demo5_report.py`**, fixed by hand (parenthesised list item), before the
  commit.
- **RED not applicable**, as recorded in Task 2. The tests were first run against finished code, by the plan's
  task order.
- No forbidden command was attempted. No gsd-sdk `state.`/`roadmap.`/`requirements.`/`phase.` helper was invoked.
  STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched, and no requirement was ticked. Nothing under the v6.7
  run directory and no consumption record was read. `tests/test_v67_outcome_record.py` was collected only, in the
  shard-1 collect-only run. No `table` or `schema` argument is passed to `build_results`.
- **No carried cleanup-list item was folded.** The checker's per-claim broad catch keeps GI-01 / IN-02 off the
  fold list (77-RESEARCH.md § Carried Findings, Conclusion). No `demo5_labels`, `demo5_read_model`,
  `demo5_semantics` or `demo5_citations` edit was made.

## Known Stubs

None. The evidence rows of Control detail are 77-03's scope by plan, not a stub.

## Self-Check: PASSED

- The three created files exist, and commit `44b5b80e32` is in `git log`.
