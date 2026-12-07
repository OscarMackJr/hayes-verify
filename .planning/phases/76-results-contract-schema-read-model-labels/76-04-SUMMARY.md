---
phase: 76-results-contract-schema-read-model-labels
plan: 04
subsystem: demo5-labels
tags: [D5LABEL-01, D5LABEL-02, D5LABEL-03, D5READ-02, D5GOV-01, R76-P1, R76-P2, R76-P3]
requires:
  - "76-03: tests/test_demo5_purity.py (EXPECTED_MODULES, CLOSURE_PINS), demo5_semantics, the demo0 baseline"
provides:
  - "tests/demo5_run_fixtures.py: plain_run, retained_run, blocked_run, failed_run, write_matching_record, RunRecords"
  - "hayes_verify.demo5_labels: run_label, evidence_origins, placeholder_controls, placeholder_label_problems, LabelRefused, the ruled label texts"
  - "tests/test_demo5_labels.py: 16 tests"
affects: [76-05, 76-06, 77, 78]
tech-stack:
  added: []
  patterns: ["label derived from record digests only, never from fixture text", "origin gated on retained_set_sha256 (R76-P3)"]
key-files:
  created:
    - tests/demo5_run_fixtures.py
    - src/hayes_verify/demo5_labels.py
    - tests/test_demo5_labels.py
  modified:
    - tests/test_demo5_purity.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "R76-P3 applied: deviation from D76-17 recorded (workflow slot fetched only when retained_set_sha256 is non-null)"
  - "fixture manifest is an evidence_origins input, refused unless bound (agent pick (not a ruling))"
metrics:
  completed: 2026-12-07
  tasks: 3
  files: 6
---

# Phase 76 Plan 04: Run label, evidence origin and placeholder labels Summary

This plan adds `hayes_verify.demo5_labels`. It works out three things from the run records only:
- the run-level label, in the three ruled texts;
- each control's evidence origin (target-fetched, synthetic fixture, supplied placeholder or mixed);
- the placeholder cross-check against the terminal record's synthetic-controls label.

It runs over four in-repo fixture runs (plain, retained replay, BLOCKED and FAILED), which are
built by the new helper `tests/demo5_run_fixtures.py`.

BASE `e4c026f43d`. The plan's sha256 was
`a608055c906bfb056c269c6703bf4e2ec57064fc3b57ccf176d7163a60b83b5a` and matched at the start. PORC0 was 266.

## Commits

| Task | Commit | Content |
|------|--------|---------|
| 1-3 | `4847ce7a97` | `feat(76-04): run label, evidence origin and placeholder labels over in-repo fixture runs (D5LABEL-01..03, D76-04, D76-09..13, D76-15..18)`. Audit: `A` for `src/hayes_verify/demo5_labels.py`, `tests/demo5_run_fixtures.py` and `tests/test_demo5_labels.py`; `M` for `tests/suite_estimates.json`, `tests/suite_shards.json` and `tests/test_demo5_purity.py`. Nothing else is in the commit. Porcelain after it: 266. |
| -- | this commit | `docs(76-04): summary`, this file alone |

## Rulings applied (verbatim selections, 76-PLANNING-RULINGS.md)

- **R76-P1**, selected "Narrow + pin closure (Recommended)". `demo5_labels` was added to
  `EXPECTED_MODULES`, and its pre-registered closure pin was added to `CLOSURE_PINS`.
- **R76-P2**, selected "Literal D76-10 + refuse contradiction (Recommended)". A malformed or
  non-matching record gives case b. The only refusal is `LABEL_CONSUMPTION_TARGET_DIFFERS`. No
  malformed-record code exists, and the `MALFORMED` grep prints 0.
- **R76-P3**, selected "Keep deviation + contrast test (Recommended)". See the deviation below.
- The label words are unchanged from D76-11, D76-12 and D76-13 (76-DISCUSSION-LOG.md). Q7 is
  "Disclose + label per control (Recommended)", and Q11 is "Named list governs (Recommended)" (14 synthetic-only).

### Deviation from D76-17, recorded under R76-P3

- **What D76-17 says.** It derives the origin "by the same rule as the Phase 75 disclosure".
- **The rule applied here.** A cited record in a `run_service_retained.WORKFLOW_SLOTS` slot counts
  as fetched only when `manifest.retained_set_sha256` is non-null.
- **The reason.** D45-04 (`run_service_chain.py`) says the digest is "null for a fixture-only run",
  which means no target material was retained. Under the unchanged rule, synthetic records of a plain
  fixture run would read as findings about the target, and D5LABEL-02 forbids that.
- **The contrast observed** by `test_the_phase_75_origin_rule_contrast`, over the plain fixture run:
  - The Phase 75 `test_demo5_disclosure_record.derive_origins` (imported) gives EMS-CTRL-033 =
    `target-fetched` and EMS-CTRL-042 = `target-fetched`. The plan's STOP condition does not apply.
  - The Phase 76 `evidence_origins` gives EMS-CTRL-033 = `synthetic fixture` and EMS-CTRL-042 =
    `synthetic fixture`.
  - Over the retained replay, `evidence_origins` gives both `target-fetched`, which agrees with Phase 75.
  - Setting the plain manifest's `retained_set_sha256` to a planted 64-hex digest in memory flips both to
    `target-fetched`. The digest gate alone decides.

## Pre-registered figures, reproduced

`test_the_fixture_runs_reproduce_the_pre_registered_shapes` passes, and every value equals § Pre-registered figures:

| Run | State / reason / cause / stopped_at | Manifest sha256 | retained_set_sha256 | Events | Package |
|---|---|---|---|---|---|
| plain | SEALED / None / None / None | `fdbff461...a48f` | None | 7, `0007-SEALED.json` | present |
| retained | SEALED / None / None / None | `5130103d...b1f1` | `97cf9d45...5180` | 7, `0007-SEALED.json` | `4c98135d...a85ee` |
| blocked | BLOCKED / SVC_BOUND_FILES_NOT_PINNED / None / AUTHORIZED | `fdbff461...a48f` | None | 4, `0004-BLOCKED.json` | None |
| failed | FAILED / SVC_FIXTURE_ASSEMBLY_REFUSED / FIXTURE_MANIFEST_UNUSABLE / EVALUATING | `503e09cd...c3e2` | None | 7, `0007-FAILED.json` | None |

- **Corpus digests.** Both sealed runs have manifest `fixture_corpus_sha256` `37ef4b68...3f31`. The
  retained package's `bindings.fixture_corpus_sha256` is `cd3baac8...8395`.
- **Terminal records.** Every terminal has 2 `known_limitations`, and its `synthetic_controls_label`
  equals `SYNTHETIC_CONTROLS_LABEL`.
- **Retained outcomes.** The v6.7 counterparts are in RESEARCH.md § 1.2.
  - PASS: 009, 010, 012, 013, 014, 015, 018, 019, 022, 039.
  - HUMAN_REVIEW_REQUIRED: 011, 017, 020, 021, 079.
  - UNSUPPORTED: 030 and 052 OWNER_ISSUED_RECORD_ONLY; 062 SHAPE_UNKNOWN; 075
    EMS_ISSUED_RECORD_ONLY; 033 CTRL_033_UNSUPPORTED_BY_DESIGN_RULED.
  - FAIL: 042 ARTIFACT_NOT_OBSERVED, with `mismatch_detail` keys expected, observed and read.
    `expected` is `["checkov"]`, `observed` is `sha256:e45d04b5...` and `read` is "workflow file
    text at the pinned SHA".
  - The plain run has the same outcomes except 042, which is HUMAN_REVIEW_REQUIRED.
- **Two-citation controls:** 011, 022 and 039.
- **Materialised manifest.** EV-0017, EV-0019 and EV-0020 have `fixture:retained/` sources. The other
  17 records are `fixture:synthetic/`. `supplied` holds EV-0016, EV-0021, EV-0022 and EV-0023.
- **Retained index.** 24 entries: 3 `RETAINED_GITHUB_RESPONSE` and 21 `FIXTURE_SUPPLIED`.
- **Committed consumption record.** Its key set equals `CONSUMPTION_KEYS`, the seven keys.

## Split (D5LABEL-02, SC4, D76-16)

Over the retained replay, with and without the retained set supplied, the split is 14 / 2 / 1 / 4:
- **synthetic fixture (14):** 009, 010, 011, 012, 013, 014, 015, 017, 018, 019, 020, 021, 022, 079;
- **target-fetched (2):** 033 and 042;
- **mixed (1):** 039;
- **supplied placeholder (4):** 030, 052, 062 and 075.

The plain run gives 17 `synthetic fixture` and the same 4 placeholders.

## Refusals and plants, with the code or case observed

- `ORIGIN_NO_EVIDENCE_CITED`: a control with `cited_records: []`.
- `ORIGIN_RECORD_UNKNOWN`: a cited `EV-9999`.
- `ORIGIN_SOURCE_NOT_SYNTHETIC`: EV-0001's source changed to `fixture:elsewhere/...`, with the
  manifest's corpus digest set to the planted digest in memory.
- `ORIGIN_FIXTURE_NOT_BOUND`: the same planted fixture manifest against the real digest.
- `ORIGIN_RETAINED_WITHOUT_DIGEST`: the retained set supplied with the plain run.
- `ORIGIN_RETAINED_NOT_BOUND`: two plants, each refused:
  - the index `base_fixture_corpus_sha256` planted;
  - the package's `bindings.fixture_corpus_sha256` planted.
- `ORIGIN_RETAINED_DISAGREES`: two plants, each refused:
  - EV-0018's materialised source changed to `fixture:retained/...`, with the package binding
    following in memory;
  - EV-0018's index origin flipped to `RETAINED_GITHUB_RESPONSE`.
- R76-P2 case b, each giving `unmatched` / `Retained replay, not matched to an authorized run`,
  with the three record fields null and no exception:
  - an eighth key;
  - a missing `commit_sha`;
  - an int `run_id`;
  - a string `schema_version`;
  - `run_id` one character off;
  - `manifest_sha256` one character off;
  - an eighth key together with another commit;
  - a non-dict record.
- R76-P2 refusal: `LABEL_CONSUMPTION_TARGET_DIFFERS` for a matching record that names another
  `target_repository`, and for one that names another `commit_sha`.
- R76-P2 load-bearing legs, all in memory:
  - removing the eighth key turns b into c;
  - restoring the manifest's `commit_sha` turns the refusal into c;
  - one character of `run_id` turns the refusal into b.
- Run-label load-bearing legs, all in memory:
  - a null digest gives a, and a planted digest gives b;
  - `run_id` or `manifest_sha256` one character off gives b instead of c;
  - another authorization id changes the case-c text;
  - changing the package's fixture text and the terminal's limitations leaves both labels and the
    origins unchanged.
- D5LABEL-03 plants, each reported:
  - the label without `EMS-CTRL-030` gives `label omits placeholder EMS-CTRL-030`;
  - 052's issuer changed gives `label names non-placeholder EMS-CTRL-052`.

## RED evidence (assertion failures against a stub, not import errors)

The stub `demo5_labels` kept the real constants and imports. Its behaviour:
- `run_label` gave case a or b only;
- `evidence_origins` gave a default `synthetic fixture` with no refusal;
- `placeholder_controls` returned every supplied entry;
- `placeholder_label_problems` returned `[]`.

Result: `12 failed, 4 passed in 1.71s` (raw output `76-04-t2-red.txt` in SCRATCH). The 12 failures:
- `test_the_run_label_has_three_cases`: `AssertionError: assert {...None...} == {...}` (case c dict).
- `test_the_run_label_is_load_bearing`: `AssertionError: assert 'unmatched' == 'authorized'`.
- `test_the_committed_v67_consumption_record_has_the_label_shape`: `assert 'unmatched' == 'authorized'`.
- `test_the_measured_shape_fixture_reproduces_the_v67_origin_split`: the split dict differs.
- `test_no_synthetic_only_result_is_presented_as_about_the_target`: `assert 42 == (21 + 18)`.
- `test_a_control_citing_no_evidence_is_refused`, `test_a_retained_set_disagreement_is_refused`,
  `test_each_origin_refusal_fires`, `test_a_matching_record_contradicting_the_manifest_is_refused`:
  `Failed: DID NOT RAISE <class 'hayes_verify.demo5_labels.LabelRefused'>`.
- `test_the_consumption_record_rules_are_load_bearing`: `assert 'unmatched' == 'authorized'`.
- `test_the_phase_75_origin_rule_contrast`: `AssertionError: EMS-CTRL-033`.
- `test_the_placeholders_agree_with_the_terminal_synthetic_controls_label`: `assert [] == ['label omits...EMS-CTRL-030']`.

The 4 that passed against the stub:
- the fixture-shape test, which does not use the module;
- the AST no-fixture-text test;
- the no-"live" test;
- the case-b test. The stub gives b by construction. Its load-bearing counterpart, the
  consumption-rules test, failed.

The final module then replaced the stub, and the grep for `RED stub` printed 0. GREEN: `16 passed`.

## Measured closure pin (R76-P1)

`measured_closure("demo5_labels")` over the real module equals the pre-registered pin exactly:
- **tops (14):** `__future__ collections datetime errno hashlib hayes_verify json jsonschema os
  pathlib re referencing tempfile typing`;
- **first_party (15):** `hayes_verify`, plus `hayes_verify.` + each of `aa4_run_record_sink`,
  `demo1a_assessment_package_writer`, `demo1a_contracts`, `demo2_evidence_acquisition`,
  `demo2_supplied_artifact_seam`, `demo3_comparison_kinds`, `demo3_control_collectors`,
  `demo3_control_evaluators`, `demo3_fixture_run`, `demo5_labels`, `run_service_chain`,
  `run_service_lifecycle`, `run_service_request`, `run_service_retained`;
- **dynamic:** `hayes_verify.aa4_run_record_sink:open`.

`module_problems` on the real module returns `[]`.

## Shard and estimates

- **Lightest shard.** `suite_shard_tools.lightest_shard` gives `shard-1`, the pre-registered one.
- **Estimate.** From the file's own single-file run: `tests/test_demo5_labels.py`,
  `16 passed in 1.60s`.
- **Recount.** A collect-only over shard-1's file list gives 144 -> **162**. That is 16 new tests
  plus the 2 new `[demo5_labels]` purity cases. `unsharded_collected` moved by the same delta,
  9800 -> **9818**, and the sum check prints `True`.
- **Greps.** The labels grep lines end `:1`, and the helper grep in `suite_shards.json` prints 0.
- **Collect-only and the outcome record.** The collect-only covers shard-1's whole file list,
  including `tests/test_v67_outcome_record.py`. That file is collected but not run, as in 76-03.

## Verify

- Task 1: `exit=0`, `1 passed in 1.37s`. The fragment grep prints `:0` for both files, and ruff
  prints `All checks passed!`.
- Task 2: `exit=0`, `16 passed in 1.30s`. The other checks:
  - the test-def grep prints `16`;
  - the discovery/fixture-text grep prints 0;
  - the hardcoded-target grep prints `:0` for both files;
  - the `MALFORMED` grep prints 0;
  - ruff prints `All checks passed!`.
- Governance verify set (step 3), one background process: exit `0`, `886 passed in 367.27s (0:06:07)`.
- Byte check: none of the three new files contains U+2028, U+2029, U+0085 or CR.

## demo0 after-run (step 3b, checker warning 4)

- **Baseline files.** The 76-03 files are unedited, and their sha256 values match the 76-03 SUMMARY:
  - `76-03-demo0-before-ids.txt`: `9cfd758e...8eb4`;
  - `76-03-demo0-files.txt`: `99477630...9556`.
- **After-run result:** exit `1`, `3 failed, 1148 passed in 2721.20s (0:45:21)`.
- **Failing ids**, the same three as the baseline:
  - `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`
  - `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`
  - `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`
- **Subset check:** `before 3 after 3 new []`, `subset_exit=0`.
- **Env-bound timeout ids.** Neither of the two ids named under the 76-03 STOP 3 ruling ("Commit
  76-03; carry as env-bound debt (Recommended)") failed in this run. Both determinism tests passed,
  so the TimeoutExpired allowance was not used, and no failure line exists to quote.

## Deviations from Plan

1. **Ruff format.** `ruff format` was run on the three new files. No `--fix` was used, and only the
   plan's files were linted or formatted.
2. **Helper.** The helper takes `failed_run`'s corpus parent as its own subdirectory (`failed/corpus`)
   before `_planted_unusable_corpus`, as the plan requires ("creates the directory it passes ... first").

## Agent picks (not rulings)

- **The fixture manifest as an `evidence_origins` input.** It is refused with `ORIGIN_FIXTURE_NOT_BOUND`
  unless its canonical digest equals `manifest.fixture_corpus_sha256`. Agent pick (not a ruling),
  as the plan states.
- **The order of the consumption checks.** Well-formedness comes first (giving b), then the match,
  then the contradiction. Agent pick (not a ruling), as the plan states.
- **An ill-formed materialised source** is refused with `ORIGIN_SOURCE_NOT_SYNTHETIC`. The index-id
  check and the second-map comparison share `ORIGIN_RETAINED_DISAGREES`. Agent pick (not a ruling).
- **Supplied entries that are not synthetic-issued** count as not fetched. No fixture has one.
  Agent pick (not a ruling).
- **The extra helper `manifest_digest`** in the module. Agent pick (not a ruling).
- **A non-dict consumption record** is treated as ill-formed and gives b, as the plan wording states.
- **Names.** The module, helper, test and code names, and the refusal-message wording. Agent picks
  (not rulings).

## Known Stubs

None. The RED stub was replaced before the commit.

## Threat Flags

None. `demo5_labels` reads only its arguments, which the purity test enforces. The committed v6.7
record is read once and read-only by `test_the_committed_v67_consumption_record_has_the_label_shape`,
named only through `store.V67_CONSUMPTION_RECORD_NAME`. Both consumption sweeps pass in the verify set.

## Self-Check: PASSED

- All three created files exist, and `4847ce7a97` lists them as `A`, with the three modified files as `M`.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not written. No state, roadmap, requirements or phase
  SDK call was made.
