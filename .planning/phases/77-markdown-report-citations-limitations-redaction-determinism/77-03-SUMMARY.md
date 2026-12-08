---
phase: 77-markdown-report-citations-limitations-redaction-determinism
plan: 03
subsystem: demo5-report
tags: [D5TRACE-02, D5TRACE-01, D5RPT-01, D5GOV-01, D77-03, D77-13]
requires:
  - "77-02: hayes_verify.demo5_report (render_report, _derivations, the registry, claim_mismatches), tests/demo5_report_support.py"
  - "Phase 76: demo5_labels per-record rule (G76-01, R76-P3, GR76-01)"
provides:
  - "demo5_labels.cited_record_origins: one ruled origin per cited record, over the existing per-record rule"
  - "demo5_report: Control-detail evidence rows, derivations record_origin and source_class, D77-03 re-verification (REPORT_RETAINED_DIGEST_DIFFERS)"
  - "tests/test_demo5_report_trace.py: 7 tests; tests/test_demo5_labels.py: 2 appended tests"
affects: [77-04, 78]
tech-stack:
  added: []
  patterns: ["per-record label exposed by the labels module, never re-derived in the renderer", "re-verification before any text, so a refusal leaves no partial render"]
key-files:
  created:
    - tests/test_demo5_report_trace.py
  modified:
    - src/hayes_verify/demo5_labels.py
    - src/hayes_verify/demo5_report.py
    - tests/test_demo5_labels.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "one rule, refactored not forked: _fixture_kinds and _kinds_over split out of evidence_origins / _origins_over (agent pick (not a ruling))"
  - "cited_record_origins takes no retained set (agent pick (not a ruling))"
  - "re-verification covers target-fetched records only (agent pick (not a ruling))"
  - "a fetched record missing from the materialised manifest is refused with the same code (agent pick (not a ruling))"
  - "re-verification runs before any text (agent pick (not a ruling))"
  - "evidence row form and NO_EVIDENCE_CITED (agent pick (not a ruling))"
  - "the D77-03 strings held as literals in the trace test as well as in src (agent pick (not a ruling))"
requirements-completed: []  # none ticked by this plan; tracking is written by hand by the orchestrator
metrics:
  completed: 2026-12-08
  tasks: 3
  files: 6
---

# Phase 77 Plan 03: evidence rows, per-record origin and source class, D77-03 re-verification Summary

This plan completes D5RPT-01's evidence and provenance links and delivers D5TRACE-02 under the
developer's D77-03 rule. Each evaluated control's Control-detail block now lists every record it
cites. Each row carries the record's `evidence_record_id`, its `content_sha256`, its own origin and
its source class, and every one of those is a claim that re-resolves. A target-fetched record's
row also states whether it was re-verified against the retained set. If the set is supplied and a
cited digest is not the retained text's digest, the render is refused.

## Commits

| Task | Commit | Subject |
|---|---|---|
| 1+2+3 | `e9e8236505` | feat(77-03): evidence rows with per-record origin and source class; D77-03 retained re-verification (D5TRACE-02) |
| SUMMARY | this commit | docs(77-03): summary |

The plan's order is followed: Tasks 1 and 2 are committed together in Task 3, with the shard and
estimate entries, before the verify set runs. `git show --name-status --format= e9e8236505` lists
`A tests/test_demo5_report_trace.py` and `M` for `src/hayes_verify/demo5_labels.py`,
`src/hayes_verify/demo5_report.py`, `tests/test_demo5_labels.py`, `tests/suite_shards.json` and
`tests/suite_estimates.json`, and nothing else. Porcelain was 272 (PORC0 + 6) before the commit and
266 (PORC0) after it.

## Rulings implemented (verbatim selections)

- **D77-03**, selected "Refuse + state (Recommended)": "Mismatch refuses the render; passing records
  show 're-verified against the retained set'; without the set 'not re-verified: retained set not
  supplied'". The two states are `demo5_report.REVERIFIED` and `NOT_REVERIFIED`, verbatim. The
  trace test also holds them as literals, so a rewording in src fails the tests.
- **D77-13**, selected "Separate section (Recommended)": the evidence rows sit in each control's
  Control-detail block, in `manifest.control_ids` order, as the 77-02 detail already is.
- The per-record rule (G76-01 "Per record, by digest (Recommended)", R76-P3 "Keep deviation +
  contrast test (Recommended)", GR76-01 "Fix in a gap plan (Recommended)") is unchanged. The
  Task 1 AST check printed `unchanged True` for `_cited_kind`, `_cited_digest_well_formed`,
  `_replaced_by_retained_set`, `_origin_of`, `_record_kinds`, `_supplied_kinds` and
  `_retained_origins`.

## Agent picks (each an agent pick (not a ruling))

- **One rule, refactored not forked**, agent pick (not a ruling). The preamble of `evidence_origins`
  is now `_fixture_kinds`. `_origins_over` folds `_kinds_over` with `_origin_of`, and its signature
  is unchanged. `cited_record_origins` is `_origin_of([kind])` per entry over `_kinds_over`. Every
  existing labels and read-model test passed unedited.
- **No retained set in `cited_record_origins`**, agent pick (not a ruling). `build_results` has
  already applied the set's cross-check refusals before the renderer makes this call.
- **Re-verification scope**, agent pick (not a ruling). Only rows whose own origin is
  target-fetched are re-verified. GI-05 stays carried.
- **A fetched record missing from the materialised manifest** is refused
  `REPORT_RETAINED_DIGEST_DIFFERS` with the detail `record <id> is not in the retained set`. Agent
  pick (not a ruling).
- **Re-verification runs before any text is built**, right after `_derivations`. Agent pick (not a
  ruling).
- **Evidence row form**, agent pick (not a ruling). Each row reads `- Evidence:`, then
  `  - Record <id>; content digest <digest>; origin <record origin>; source class <class>`, with
  `; <state>` appended on target-fetched rows only. A control that was not evaluated reads
  `- Evidence: No evidence record is cited.` (`NO_EVIDENCE_CITED`).
- **Return shape**: `_derivations` returns `(results, registry, record_origins)`. Its two callers,
  `render_report` and `claim_mismatches`, were updated; `claim_mismatches` still takes `[1]`. Per
  the plan.
- **The D77-03 strings as test-side literals**, agent pick (not a ruling). This also makes RED a
  real assertion failure rather than a collection-time AttributeError.

## Task 1: `demo5_labels.cited_record_origins`

- **Not RED:** the first run of the two new tests failed with
  `AttributeError: module 'hayes_verify.demo5_labels' has no attribute 'cited_record_origins'`,
  as the plan predicted. Per the plan this is recorded as not RED. The acceptance instead rests on
  the observed counts and the plant.
- **Observed per-record figures** (test assertions, and a probe at
  `<SCRATCH>/7703/probe7703.py`), as cited / target-fetched / synthetic / placeholder / pairs:
  - plain: `24 0 20 4 []`
  - retained: `24 3 17 4 [(EMS-CTRL-033, EV-0017), (EMS-CTRL-039, EV-0019), (EMS-CTRL-042, EV-0020)]`
  - partial: `24 1 19 4 [(EMS-CTRL-039, EV-0019)]`

  These equal § Pre-registered figures.
- **Agreement:** folded with `_origin_of`, the per-record labels equal `evidence_origins` for
  every control of all three runs. The plant flips EMS-CTRL-039's EV-0019 to synthetic fixture on
  the retained run, and `agreement_problems` reports exactly `["EMS-CTRL-039"]`.
- **Verify:** `exit=0`, `74 passed in 6.84s`; the definition grep printed `3`; `unchanged True`;
  `removed=0`; ruff `All checks passed!`.

## Task 2: evidence rows, D77-03, `tests/test_demo5_report_trace.py`

- **RED (real, against the 77-02 renderer):** `7 failed in 2.12s`. All are assertion failures; no
  ImportError, AttributeError or fixture error. The failing lines:
  - evidence rows: `AssertionError: plain` / `assert ['EMS-CTRL-00...'] == []` (all 21 controls
    lacking rows);
  - record origins and re-verification states: `AssertionError: EMS-CTRL-009` / `assert 0 == 1`
    (no rows);
  - Plant A, twice (the mismatch test and the load-bearing test):
    `Failed: DID NOT RAISE <class 'hayes_verify.demo5_report.ReportRefused'>`;
  - re-resolution: `assert '**"target-fetched"** (source: `derive:record_origin/EMS-CTRL-033/0`)' in ...`;
  - not evaluated: `AssertionError: blocked` / `assert 0 == 21`.
- **Order deviation (recorded):** I began the src edits before writing the trace tests. Before
  writing any test, I hand-reverted `demo5_report.py` to its `.before.bytes` copy, and
  `git diff --quiet` exited 0. I then wrote the tests and recorded the RED above against the 77-02
  renderer, then restored the partial edit from SCRATCH and finished it. No git verb was used.
- **Plant A** (retained package, EV-0017 on EMS-CTRL-033 set to `sha256(b"planted")`, re-serialised,
  `terminal.package_sha256` recomputed). With the set, the render is refused
  `REPORT_RETAINED_DIGEST_DIFFERS: record EV-0017 does not match the retained set`. The message
  holds none of the store root's or repository root's forms. Without the set it renders, and the
  EV-0017 row ends `; not re-verified: retained set not supplied`.
- **Load-bearing, in memory** (the `monkeypatch` parameter in the test, plus the throwaway probe
  process):
  - armed: refused `REPORT_RETAINED_DIGEST_DIFFERS`;
  - disarmed (`_retained_digest_matches` replaced by a stand-in returning True): it renders, and
    the EV-0017 row ends `re-verified against the retained set`;
  - restored (`monkeypatch.undo()`): refused `REPORT_RETAINED_DIGEST_DIFFERS` again.

  The disarm and the restore both flipped. No on-disk disarm was attempted.
- **Rows per render** (probe): rows / re-verified / not re-verified / none-lines:
  - plain `24 0 0 0`
  - retained `24 3 0 0`
  - retained_matching `24 3 0 0`
  - partial `24 1 0 0`
  - blocked `0 0 0 21`
  - failed `0 0 0 21`

  Rendered without the set, the retained run has 3 rows ending in the not-re-verified state.
- **Re-resolution:** `claim_mismatches` is `[]` over the six renders and the retained render
  without the set. A record-origin claim printed `"synthetic fixture"` where it resolves
  `"target-fetched"` (retained, EV-0017) gives exactly one line. A changed source-class claim gives
  exactly one line.
- **Verify:** `exit=0`, `39 passed in 4.80s`; `def test_` `7`; `labels.cited_record_origins(`
  `1`; `private_rule 0`; rebinding grep `0`; `report_tests_unedited=0`; ruff `All checks passed!`.

## Task 3: closures, shard, estimate, verify, demo0

- **Closures (step 0):** `closure_pin_problems` over `demo5_labels`, `demo5_report` and
  `demo5_citations` printed `[]`. Both pins are unchanged, and the only added import is `hashlib`
  in `demo5_report`.
- **Estimate:** the single-file run gave `7 passed in 1.95s`. The entry
  `{"path": "tests/test_demo5_report_trace.py", "seconds": 1.95, "summary_line": "7 passed in 1.95s"}`
  is in sorted position. The `tests/test_demo5_labels.py` estimate was not edited.
- **Shard:** `tests/test_demo5_report_trace.py` was inserted into shard-1 after
  `tests/test_demo5_report.py`. Collect-only over shard-1's whole list gave `275 tests collected`.
  Shard-1 went from 266 to 275 and `unsharded_collected` from 9922 to 9931. `seconds` stays
  2992.53. Both JSON files were written by code with LF (CR 0; round-trip True before the edit).
- **Per-plan verify set:** the exit file reads `0`; the summary line is
  `895 passed in 311.04s (0:05:11)` (886 at 77-02, plus 7 trace tests and 2 labels tests).
- **Demo0 after-run:** both baseline files were present with the pre-registered sha256
  (`9cfd758edf03e489362fe160c92841c975062361e129f07afb649e3552b88eb4`,
  `994776303119fad2ec49cdc04250dff847f05477f31cd5ea4ac296ea37529556`). The subset line was
  `4 failed, 1147 passed in 2713.98s (0:45:13)` (exit 1). The failing ids are:
  - `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`
    (baseline)
  - `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` (baseline)
  - `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`
    (baseline)
  - `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`.
    This one is a tolerated determinism id. Its failure is
    `subprocess.TimeoutExpired: ... hayes_verify.demo0_summary ... timed out after 780 seconds`, the
    allowed cause.

  The result was `new []` and `subset_exit=0`.
- **Task 3 verify one-liner:** the shard line printed `275 9931 2992.53 True True`; the estimates
  grep printed `1`; the closure line printed `[]`. Porcelain was 267 before the SUMMARY commit (PORC0
  plus this untracked SUMMARY).

## Deviations from Plan

- **[Order] The src edit began before the trace tests were written.** It was hand-reverted before
  any test was written, then restored after RED was recorded (Task 2 above). The committed result
  is unaffected.
- **The D77-03 strings and `NO_EVIDENCE_CITED`'s line are literals in the trace test**, not read
  from `report.*`. This keeps RED an assertion failure and pins the ruled words from the test
  side. Codes are still read through module constants.
- No forbidden command was attempted. One accidental, empty heredoc fed nothing to the venv
  interpreter (an interactive banner, no code run); no source or regex was written by heredoc. No
  gsd-sdk `state.`/`roadmap.`/`requirements.`/`phase.` helper was invoked. STATE.md, ROADMAP.md
  and REQUIREMENTS.md were not touched, and no requirement was ticked. Nothing under
  `C:/temp/v67-run` and no consumption record was read. `tests/test_v67_outcome_record.py` was
  collected only, in the shard-1 collect-only run.
- **No carried cleanup-list item was folded.** GI-05 stays carried.

## Known Stubs

None.

## Self-Check: PASSED

- `tests/test_demo5_report_trace.py`, `src/hayes_verify/demo5_labels.py` (`def cited_record_origins(`)
  and `src/hayes_verify/demo5_report.py` (`def _retained_digest_matches(`) exist. Commit `e9e8236505`
  is in `git log`.
