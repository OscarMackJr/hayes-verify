---
phase: 77-markdown-report-citations-limitations-redaction-determinism
plan: 01
subsystem: demo5-report-citations
tags: [D5TRACE-01, D5GOV-01, D77-01, D77-02, D77-04, D77-15, D77-16, D77-17, R77-E1]
requires:
  - "Phase 76: demo5_read_model, demo5_labels, tests/test_demo5_purity.py pins, the 76 review files"
provides:
  - ".planning/v7.0-CLEANUP-LIST.md: the v7.0 cleanup list, 17 carried rows (D77-15..17)"
  - "hayes_verify.demo5_citations: CLAIM_PATTERN_TEXT, render_claim_value, render_claim, extract_claims, store_citation, derive_citation, parse_derivation, walk_pointer, resolve_store_citation, CitationRefused and four codes"
  - "tests/test_demo5_citations.py: parity with demo0_report, grammar, refusal plants, load-bearing leg"
affects: [77-02, 77-03, 77-04, 78]
tech-stack:
  added: []
  patterns: ["closed-set resolution: a citation resolves only as a key of a caller-built records map", "claim pattern held as text (R77-E1), never compiled"]
key-files:
  created:
    - .planning/v7.0-CLEANUP-LIST.md
    - src/hayes_verify/demo5_citations.py
    - tests/test_demo5_citations.py
  modified:
    - tests/test_demo5_purity.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "R77-E1 (developer ruling, via the orchestrator's own AskUserQuestion; 77-PLANNING-RULINGS.md, 8c29b0b30b): \"Pattern as text (Recommended)\""
  - "plan order, cleanup list first (agent pick (not a ruling))"
  - "citation grammar (agent pick (not a ruling))"
  - "pointer strictness (agent pick (not a ruling))"
  - "refusal codes (agent pick (not a ruling))"
  - "empty path half refused CITATION_NOT_IN_RUN_RECORDS (agent pick (not a ruling))"
  - "shard placement in shard-1, seconds not edited (agent pick (not a ruling))"
requirements-completed: []  # none ticked by this plan; tracking is written by hand by the orchestrator
metrics:
  completed: 2026-12-08
  tasks: 3
  files: 7
---

# Phase 77 Plan 01: v7.0 cleanup list and demo5_citations (claim form, grammar, closed-set resolution) Summary

This plan did two things. First, it opened Phase 77 with the v7.0 cleanup list: 17 carried rows, none folded into any
Phase 77 plan. Second, it added `hayes_verify.demo5_citations`, a pure leaf module. It holds demo0_report's inline
claim form, with the pattern kept as text per R77-E1. It builds store citations only from a run-service run id and a
fixed record name. It walks RFC 6901 pointers strictly. It resolves a store citation only as a key of the caller's
records map. The test suite shows this closed-set rule is load-bearing.

## Commits

| Task | Commit | Subject |
|---|---|---|
| 1 | `8bfae9a077` | docs(77-01): v7.0 cleanup list (D77-15..17; 17 carried rows, none folded) |
| (ruling) | `8c29b0b30b` | docs(77): R77-E1 claim pattern as text; amend 77-01 plan (orchestrator's commit, not this executor's) |
| 2+3 | `5f8e0587a4` | feat(77-01): demo5_citations -- claim form, citation grammar, closed-set resolution (D5TRACE-01, D77-01/02/04) |
| SUMMARY | this commit | docs(77-01): summary |

The plan sets Task 2's code to be committed in Task 3 step 3, together with the shard and estimate entries
(commit-before-verify). `git show --name-status` for `5f8e0587a4` lists `A src/hayes_verify/demo5_citations.py`,
`A tests/test_demo5_citations.py` and `M` for `tests/test_demo5_purity.py`, `tests/suite_shards.json` and
`tests/suite_estimates.json`. It lists nothing else.

## Task 1: the cleanup list

The list is at `.planning/v7.0-CLEANUP-LIST.md` (LF, UTF-8, 0 CR). Its line numbers were re-measured at BASE
`bef03936ef`. All of them hold, because `git diff --stat de7a7d34bf HEAD -- src tests docs` is empty. The verify
one-liner printed `rows 17 True True True True cr 0` and `list_exit=0`.

| Row | Status |
|---|---|
| IN-01, IN-02, IN-03, IN-04, IN-05, IN-06, IN-07 | carried |
| GI-01, GI-02, GI-04, GI-05, GI-06, GI-07 | carried |
| GI-03 | ruled (GR76-03 "Keep as ruled (Recommended)") |
| GW-01 | closed (76-10, 81b9e312c5, GR76-01) |
| GW-02 | accepted (GR76-02 "Accept; correct the record (Recommended)") |
| DEMO0-TIMEOUT | carried (`src/hayes_verify/demo0_summary.py:1181` `_run_walk_git`, `:1212`, `:1234`, `:1252`) |

**No item was folded.** The design is the one 77-RESEARCH.md recommends: the checker catches every exception and
reports it as a mismatch, and the renderer adds its own coded refusals. Under that design no Phase 77 requirement turns
any item into a break (77-RESEARCH.md § Carried Findings, Conclusion).

The two 76 review files are byte-unchanged:
- `76-REVIEW.md` sha256 `94e451160a14f2abf9e3400d193a3e5a22b5dba09da5b2eb7971a4df62a16560`
- `76-REVIEW-GAPS.md` sha256 `6325ab0a0afd3fff1e3869436cb79462c35eff01e65411e6ef75836e9c72f399`

## Task 2: demo5_citations

- **The first attempt stopped, and the developer ruled it (R77-E1).** The plan as written had
  `CLAIM_PATTERN = re.compile(...)`. Measured, that gave dynamic `{hayes_verify.demo5_citations:compile}` against the
  pinned `{}`, because `FORBIDDEN_CALLS` contains `compile` and the check matches a call's attribute name. The
  executor stopped, deleted the draft and returned the tree to porcelain 266. The developer then ruled R77-E1,
  "Pattern as text (Recommended)", and the plan was amended at `8c29b0b30b`. The module now holds
  `CLAIM_PATTERN_TEXT: Final[str]`, and `extract_claims` uses `re.finditer(CLAIM_PATTERN_TEXT, text)`. The pin and
  every purity check are unchanged.
- **Closure measurement (after R77-E1):** tops `{__future__, collections, json, re, typing}`; first_party
  `{hayes_verify.demo5_citations}`; dynamic `{}`. This equals the pre-registered pin. `closure_pin_problems` printed
  `[]` and `module_problems` returned `[]`.
- **Task 2 verify:** `exit=0`, `40 passed` (28 citations + 12 purity), `forbidden 0`, rebinding grep `0`, closure
  `[]`, `removed=0`, `maxlen 99`, ruff `All checks passed!`. A first ruff run flagged two problems in the new test
  file: E501 on the reproduction line and I001 on import order. I fixed both by hand (no `--fix`) and re-ran the
  checks.
- **Load-bearing leg** (`test_the_closed_set_rule_is_load_bearing`, run in memory with the `monkeypatch` parameter,
  and observed separately in a throwaway process):
  - armed: the `..` plant was refused `CITATION_NOT_IN_RUN_RECORDS`;
  - disarmed (`_record_bytes` replaced by a stand-in): the `..` plant resolved to the run id (`True`);
  - restored (`monkeypatch.undo()`): it was refused `CITATION_NOT_IN_RUN_RECORDS` again.
- **No RED step.** This is a new module, so there is no failing-test commit; ImportError is never RED. Instead, every
  refusal test asserts its valid form first (the positive control). The parity test's planted control
  (`"X" + CLAIM_PATTERN_TEXT[1:]`) is shown to differ from both texts.
- `tests/test_demo5_purity.py` changed by additions only: `demo5_citations` was added to `EXPECTED_MODULES`,
  `ALLOWED_FIRST_PARTY` and `CLOSURE_PINS`. Its collected count went from 10 to 12.

## Task 3: shard, estimate, verify, demo0

- **Estimate:** the single-file run gave `28 passed in 0.25s`. Entry `{"path": "tests/test_demo5_citations.py",
  "seconds": 0.25, "summary_line": "28 passed in 0.25s"}` was inserted in sorted position.
- **Shard:** the file was placed in shard-1, between `test_demo0_summary_mutation_kills.py` and
  `test_demo5_disclosure_record.py`. Collect-only over shard-1 gave `246 tests collected`. Shard-1 `collected` went
  from 216 to 246 and `unsharded_collected` from 9872 to 9902. `seconds` stayed at 2992.53 and was not edited. The
  shard line printed `246 9902 2992.53 True True`, and the estimates grep printed `1`.
- **Per-plan verify set:** the exit file reads `0` and the summary line is `866 passed in 422.30s (0:07:02)`.
- **Demo0 after-run:** both baseline files were present with the pre-registered sha256
  (`9cfd758edf03e489362fe160c92841c975062361e129f07afb649e3552b88eb4`,
  `994776303119fad2ec49cdc04250dff847f05477f31cd5ea4ac296ea37529556`). The subset line was
  `3 failed, 1148 passed in 3385.45s (0:56:25)` (exit 1). The failing ids are exactly the baseline three:
  - `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`
  - `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`
  - `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`

  The result was `new []` and `subset_exit=0`. Neither tolerated determinism id failed in this run, so no
  `TimeoutExpired` needed to be shown.
- **Porcelain** was 266 (PORC0) after `8bfae9a077` and after `5f8e0587a4`. It was 271 (PORC0 + 5) just before the
  code commit.

## Agent picks (not rulings)

- Plan order, cleanup list first; plans 77-01 -> 77-04 strictly in sequence: agent pick (not a ruling).
- Citation grammar: `runs/<run_id>/<file>#<pointer>`. The file is `manifest.json`, `package.json`, `terminal.json` or
  `events/NNNN-STATE.json`, and the run id matches `SVC-[0-9a-f]{64}`. Derivations take the form
  `derive:<name>[/<arg>...]`. This is an agent pick (not a ruling).
- Pointer strictness: `""` is the whole document and `"/"` is the key `""`; list indexes must match `0|[1-9][0-9]*`
  and be in range. Agent pick (not a ruling).
- Refusal codes `CITATION_FORM_INVALID`, `CITATION_NOT_IN_RUN_RECORDS`, `CITATION_POINTER_INVALID` and
  `CITATION_RECORD_UNREADABLE`, raised as `CitationRefused(ValueError)` with `.code`: agent pick (not a ruling).
- An empty path half is refused `CITATION_NOT_IN_RUN_RECORDS`: agent pick (not a ruling).
- Shard placement in the lightest shard (shard-1) without editing `seconds`: agent pick (not a ruling).

## Developer ruling

- **R77-E1**, "Pattern as text (Recommended)": a developer ruling asked by the orchestrator's own AskUserQuestion,
  recorded in 77-PLANNING-RULINGS.md § Execution rulings and committed at `8c29b0b30b`. It is not an agent pick.

## Deviations from Plan

- **STOP, then resumed under R77-E1.** See Task 2 above. Nothing from the stopped attempt was committed.
- **[Rule 1 - lint] Two ruff findings in the new test file, fixed by hand.** E501: the reproduction line is no longer
  indented. I001: `demo0_report` and `run_service_chain` are now imported on one line. The key_link pattern
  `from hayes_verify import demo0_report` still matches.
- No forbidden command was attempted. No gsd-sdk `state.`/`roadmap.`/`requirements.`/`phase.` helper was invoked.
  STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched, and no requirement was ticked (D5TRACE-01 is left to
  the orchestrator). Nothing under `C:/temp/v67-run` and no consumption record was read.
  `tests/test_v67_outcome_record.py` was collected only, inside the shard-1 collect-only run.

## Known Stubs

None.

## Self-Check: PASSED

- The three created files exist, and commits `8bfae9a077` and `5f8e0587a4` are in `git log`.
