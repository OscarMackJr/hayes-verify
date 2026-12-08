---
phase: 76-results-contract-schema-read-model-labels
verified: 2026-12-08T00:00:00Z
status: passed
score: 5/5 roadmap success criteria verified (SC1-SC5); D5SCH-02 partial by ruling R76-P4 (its Markdown clause is Phase 77 SC5)
overrides_applied: 0
re_verification:
  previous_status: gaps_found
  previous_score: "3/5 roadmap success criteria verified (SC2, SC3, SC5); SC1 partial, SC4 failed -- report committed at 1ffcc6a252"
  previous_report_commit: 1ffcc6a252
  gaps_closed:
    - "SC4 / D5LABEL-02 (CR-01): a partial retained set no longer labels synthetic-only controls target-fetched. Closed by G76-01 (per record, by digest), 76-07 ae2e2e1f28, and its follow-on GW-01 (malformed cited digest), GR76-01, 76-10 81b9e312c5"
    - "SC1 / D5SEM-03 (WR-02): every condition code resolves to its own ruled row; codes[0] of AUTHORITY_GAP / NOT_APPLICABLE is looked up. Closed by G76-02, 76-08 d23020dc58. Trailing codes ruled nowhere still go through R043, as ruled (GR76-03)"
    - "SC4 / D5LABEL-03 (WR-03): the fixture manifest is bound in every terminal state, and placeholders are cross-checked in every state per option-b. Closed by G76-03 and 76-CHECKPOINT-G03-PLACEHOLDERS.md option-b, 76-09 e3df2e8f54"
  gaps_remaining: []
  regressions: []
deferred:
  - truth: "D5SCH-02, rendered-Markdown clause (no percentage or score in the rendered report)"
    addressed_in: "Phase 77"
    evidence: "ROADMAP Phase 77 SC5: '(D5SCH-02, Markdown clause, carried from Phase 76 by ruling R76-P4, f4e4c33e8d)'"
---

# Phase 76: Results Contract -- Schema, Read Model & Labels Verification Report

**Phase Goal:** The ruled table becomes data the report reads. The canonical results schema refuses extra and
score-shaped properties. A pure read model over the run records (package, manifest, terminal, events, and optionally
the retained set and consumption record) carries every source value verbatim, in `manifest.control_ids` order. It
derives the run-level label without `fixture_statement`, an evidence origin for each control, and the placeholder
labels.
**Verified:** 2026-12-08, at HEAD 109469fd67 (re-verification). The initial verification was on 2026-12-07 at HEAD
da75b25096, and its report was committed at 1ffcc6a252.
**Status:** passed. D5SCH-02 is only partially Phase 76's: its Markdown clause is deferred to Phase 77 SC5 by
ruling R76-P4.
**Re-verification:** Yes, after gap closure by plans 76-07..76-10. The initial report's line read: "No. This is the
first verification; no earlier 76-VERIFICATION.md existed."

Phase commits: 7ba30fa71d (context) through da75b25096 (review), with the plan commits f021c7183c, 8009b1d4ec,
ff0fd01539, 4847ce7a97, 9df2e9af2d and e2cd9c0f1a. Gap closure:
- rulings G76-01..04 at 08741136e8 (76-GAP-RULINGS.md);
- the G76-03 placeholder checkpoint at 27101aed53 (option-b);
- the gap review at 3608a94590 (76-REVIEW-GAPS.md, GW/GI ids);
- gap-review rulings GR76-01..03 at a3a482ceb0;
- code commits ae2e2e1f28 (76-07), d23020dc58 (76-08), e3df2e8f54 (76-09) and 81b9e312c5 (76-10).

`git diff --stat 81b9e312c5 HEAD -- src tests docs` is empty, and no tracked file under src, tests or docs differs
from HEAD. The repository porcelain count is 266, the figure each gap plan recorded.

## Goal Achievement

### Observable Truths (roadmap success criteria)

Each row keeps the initial (1ffcc6a252) evidence verbatim, then gives the re-verification evidence.

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Named tests assert that every value has exactly one category, that an unknown token is refused, and that no output contains "compliant" (D5SEM-03). | VERIFIED (re-verified; initial status: PARTIAL (gap)) | **Initial (1ffcc6a252, carried):** The data file `docs/demo5/SEMANTICS_TABLE.json` has 68 rows and is read by `demo5_semantics.load_table`. `lookup` has no default branch and refuses both an unmatched key and an ambiguous one. Its named tests pass: `test_every_vocabulary_value_has_exactly_one_category`, `test_an_unknown_token_is_refused_not_defaulted`, `test_no_semantics_output_spells_the_banned_word`, `test_no_results_output_spells_the_banned_word` and `test_pass_is_displayed_as_criterion_matched`. **But** the read model, which is the report's actual consumer, lets unruled condition codes through (WR-02, reproduced; see gap 2). So the 76-06 must-have "an unknown token stops the read model" does not hold for condition codes. **Re-verification (2026-12-08):** `_resolve_condition_codes` (`demo5_read_model.py:273-288`) is called from `_evaluated_row` (:305). Every WR-02 plant from the initial report is now refused `SEMANTICS_UNKNOWN_TOKEN`: PASS `['CRITERION_MATCHED','EVIDENCE_TAMPERED']`, AUTHORITY_GAP `['UNRULED_FIRST_CODE']` and `['UNRULED_FIRST_CODE','ANOTHER_ONE']`, and NOT_APPLICABLE with the same two. PASS plus `EVIDENCE_MISSING` and PASS plus `ARTIFACT_NOT_OBSERVED` are also refused. Absent and empty codes are refused, coded, on PASS: `[]`, `None`, `[""]`, `[None]`, a bare string, a trailing `""` and a trailing `None`. Disarm control: with the pre-gap resolver restored in memory, the three original plants built; restored, they were refused again. A well-formed trailing code with no outcome row still builds through R043, as ruled under G76-02 and GR76-03 ("Keep as ruled"); it is pinned by `test_an_unruled_trailing_code_resolves_through_r043_as_ruled` and is not a defect. Named tests `test_each_condition_code_resolves_to_its_own_ruled_row` and `test_the_condition_code_rule_is_load_bearing` pass. |
| 2 | The schema has `additionalProperties: false` at every object level and no score-shaped property. Each rule has a planted negative control (D5SCH-01, D5SCH-02). | VERIFIED (D5SCH-02 partial by ruling R76-P4) | **Initial (1ffcc6a252, carried):** My own walk of `docs/demo5/RESULTS.schema.json` (Draft 2020-12) found 0 object nodes without `additionalProperties: false`, no `patternProperties`, and 0 property names matching score, grade, percent, ratio, rating, rank, aggregate, overall, coverage, complian or rate. The planted controls pass: `test_the_additional_properties_walk_is_load_bearing`, `test_the_score_property_ban_fires_on_planted_properties`, `test_each_conditional_rule_rejects_its_planted_instance`, `test_an_extra_key_at_every_instance_object_path_is_refused`, and in 76-06 `test_an_extra_key_at_every_output_object_path_is_refused` and `test_a_schema_failure_is_refused`. The rendered-Markdown percentage clause of D5SCH-02 is carried to Phase 77 SC5 under R76-P4 (f4e4c33e8d), so D5SCH-02 is **not** fully satisfied in this phase. **Re-verification:** `docs/` is unchanged since 1ffcc6a252. My walk was repeated at HEAD: 10 object nodes, 0 open, 0 `patternProperties`, 0 score-shaped names. `tests/test_demo5_results_schema.py` passes in the demo5 run below. |
| 3 | The read model's rows follow `manifest.control_ids` (reordered-package control), every source value round-trips verbatim over the measured-shape fixture, and an import-closure purity test passes (D5READ-01, D5READ-02). | VERIFIED (initial status: VERIFIED (with WR-03 caveat in SC4)) | **Initial (1ffcc6a252, carried):** `build_results` iterates `manifest_dict["control_ids"]` (`demo5_read_model.py:326`). The following pass: `test_rows_follow_manifest_control_ids`, `test_a_reordered_package_does_not_reorder_the_rows`, `test_the_rows_follow_a_reordered_manifest`, `test_the_manifest_order_rule_is_load_bearing`, `test_every_source_value_round_trips_verbatim` (type-exact, over 4 in-repo fixture runs per D76-15) with its load-bearing leg, and `test_each_demo5_module_is_pure[*]` / `test_each_demo5_module_closure_matches_its_pin[*]` (narrowed under R76-P1). The demo5 modules import only hashlib, json, re, pathlib, typing, collections.abc, jsonschema and first-party modules. Checking the fixture against the real v6.7 package belongs to Phase 78 (D76-15). The initial status carried a "with WR-03 caveat in SC4" note, now closed (see SC4). **Re-verification:** The iteration is now at `demo5_read_model.py:429`. The named tests pass in the demo5 run. The imports at HEAD (`demo5_read_model.py:85-94`, `demo5_labels.py:69-75`) add no stdlib or third-party module. 76-07 adds `run_service_request` to the purity allowlist only; it was already in both pinned closures, and `CLOSURE_PINS` is unchanged (76-07 SUMMARY; the purity tests pass). The fixture manifest is now bound for every terminal state (SC4), so the output is a function of bound records for non-SEALED runs too. |
| 4 | The live label passes its three-case test and load-bearing leg. The fixture reproducing the v6.7 split (14/2/1/4) yields the right origin label for each control. The placeholders cross-check against `synthetic_controls_label` (D5LABEL-01..03). | VERIFIED (re-verified; initial status: FAILED (gap)) | **Initial (1ffcc6a252, carried):** Holding: `test_the_run_label_has_three_cases`, `test_the_run_label_is_load_bearing`, `test_the_run_label_never_reads_fixture_statement` (AST check plus signature `[manifest, manifest_sha256, consumption]`), `test_the_measured_shape_fixture_reproduces_the_v67_origin_split` (14/2/1/4 with and without the retained set), and the SEALED-run placeholder cross-check. **Failing:** D5LABEL-02's prohibition, "a result resting only on synthetic records is never presented as a finding about the target". A run-service-legal partial retained set labels synthetic-only 033 and 042 "target-fetched" (CR-01, reproduced end to end; gap 1). **Partial:** the placeholder cross-check and the fixture binding are skipped for non-SEALED runs (WR-03, reproduced; gap 3). **Re-verification:** CR-01 is closed (G76-01). I built my own single-slot sets (S033-only, S039-only, S042-only) and a two-slot set (S033+S042) through `run_service_retained_stage1`, with `BINDINGS` narrowed in memory and restored. The run service SEALED each one. In every case only the replaced slot's controls are target-fetched or mixed: S039-only gives 033 and 042 `synthetic fixture` and 039 `mixed`, both with and without the set and with no ORIGIN_RETAINED_DISAGREES. A never-clause check passed over all five retained configurations and the plain run, with and without the set: every target-fetched control cites only index-retained ids, every mixed control cites at least one, and no synthetic or placeholder control cites one. The full set still gives 14/2/1/4. GW-01 is closed (GR76-01): 11 malformed or absent cited-digest plants are refused `ORIGIN_RECORD_UNKNOWN` (`None`, `""`, int, upper-case, missing key, `[]`, `{}`, 63 and 65 hex characters, a space-padded digest, `True`). They were tried on a workflow control (033) and a non-workflow control (009), over the full, S039-only and plain runs, through `evidence_origins` directly and through `build_results` with and without the set; none reads target-fetched. WR-03 is closed (G76-03, option-b): the FAILED run with the clean corpus manifest is refused `READ_RECORDS_NOT_BOUND`, and so is any foreign, `{}`, `null` or `[]` fixture manifest in any state. The FAILED run with its own manifest builds with `[052, 062, 075]` beside a label naming 030 as well. That is option-b's ruled over-disclosure carry, not a defect. A blocked or SEALED label that omits a placeholder is refused `READ_PLACEHOLDERS_DISAGREE`. WR-04 is closed (G76-04): every absent, null or empty key, wrong-type version, extra key, `LIVE` id, trailing-newline id and non-dict JSON gives case b. The committed v6.7 id shape passes. Disarm controls flipped CR-01, GW-01 and WR-03 both ways (below). |
| 5 | `test_run_service_pins.py`, the crash-matrix tests, `test_demo0_component_discovery.py` and `test_suite_shard_partition.py` pass with the new module and test files (D5GOV-01). | VERIFIED | **Initial (1ffcc6a252, carried):** My targeted run (below) passed all four, together with the phase test files. The new modules are `demo5_semantics`, `demo5_labels` and `demo5_read_model`; none has a pinned prefix. All 8 `test_demo5_*` files are assigned in `tests/suite_shards.json`. **Re-verification:** I re-ran the governance verify set myself at HEAD, in the background as one process; the result is in Behavioral Spot-Checks below. No new module was added by 76-07..10. |

**Score:** 5/5 truths verified. Initial (1ffcc6a252): "**Score:** 3/5 truths verified"

### Re-verification reproductions (2026-12-08, my own process)

The scripts are `C:/Users/OMack/AppData/Local/Temp/claude/s/994934204877/scratchpad/rv76/probe_rv76.py` (output
`probe_stdout.txt`) and `disarm_rv76.py` (output `disarm_stdout.txt`). Both ran on the venv interpreter, from the
scratchpad, with an in-process socket block. They wrote only under that scratchpad, and the repository porcelain
count stayed at 266.

| Prior gap / finding | Original counterexample, re-run at HEAD | Now | Disarm control (pre-gap behaviour restored in memory) |
|---|---|---|---|
| Gap 1, CR-01 | S039-only retained set, SEALED, index retained ids `['EV-0019']` | 033 and 042 `synthetic fixture`, 039 `mixed`, with and without the set; no refusal | `_replaced_by_retained_set` returning True: 033 and 042 `target-fetched` without the set, `ORIGIN_RETAINED_DISAGREES` with it (both original symptoms); restored: `synthetic fixture` |
| Gap 1 follow-on, GW-01 | cited `content_sha256` null on 033, S039-only run | `ORIGIN_RECORD_UNKNOWN` (11 shapes, 3 runs, 2 controls, 3 paths) | shape check returning True: 033 `target-fetched`; restored: `ORIGIN_RECORD_UNKNOWN` |
| Gap 2, WR-02 | PASS + EVIDENCE_TAMPERED; AUTHORITY_GAP and NOT_APPLICABLE with an unruled first code | `SEMANTICS_UNKNOWN_TOKEN` for each | pre-gap resolver: all three BUILT; restored: all three refused |
| Gap 3, WR-03 | FAILED run plus the clean corpus manifest | `READ_RECORDS_NOT_BOUND` | `_check_fixture_binding` no-op: built with `[030, 052, 062, 075]` (the original symptom); restored: refused |
| WR-01 | `control_result` null | `READ_CONTROL_RESULT_ABSENT` (cites kept) or `ORIGIN_NO_EVIDENCE_CITED` (cites `[]`) | not disarmed by me; the 76-08 named test has the disarm leg and passes |
| WR-04 | 7-key record with kind `ANYTHING`, version 999, id with newline and Markdown | case b, via 76-07's named tests, which pass. My probe tried each key absent, None and `""`, plus wrong-type versions and LIVE ids: all case b. An empty `commit_sha` or `target_repository` in an otherwise-matching record is refused `LABEL_CONSUMPTION_TARGET_DIFFERS` (coded, as R76-P2 rules) | not disarmed by me; the 76-07 named test has three disarm legs and passes |

**Absent and empty probes that fail closed without a code.** Each raises an uncoded exception. None of them builds,
labels a control target-fetched, or lets an unruled code through. They are the GI-01 / IN-02 lineage, carried and
not ruled (G76-03 ruled a coded refusal for a *null* control result only):
- `cited_records`: None (TypeError), missing (KeyError), a non-dict entry (TypeError), an entry with no
  `evidence_record_id` (KeyError);
- `control_result`: `{}` (KeyError), `[]`, `0` or `"x"` (TypeError);
- `condition_codes`: given as a dict (KeyError), or the key missing (KeyError);
- `synthetic_controls_label`: None (TypeError) or missing (KeyError);
- the manifest's `fixture_corpus_sha256` key missing (KeyError);
- fixture manifest bytes `b""` (JSONDecodeError). The read-model docstring records this as carried, not ruled.

Duplicate condition codes, and `[None]` on NOT_APPLICABLE, are refused only by the output schema
(`READ_OUTPUT_INVALID`): GI-02. AUTHORITY_GAP with code `EVIDENCE_AUTHORITY_CANDIDATE_ONLY` and reason
`EVIDENCE_AUTHORITY_MISSING` builds R008: GI-04. A label naming `EMS-CTRL-0301` satisfies placeholder 030: GI-06 /
IN-05. PASS `['CRITERION_MATCHED','SEALED']` builds through R043: GI-03, kept as ruled by GR76-03.

### Review findings probed against the code (76-REVIEW.md, committed da75b25096): initial record

This table is the initial verification's, carried forward verbatim. The scripts it names
(`C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/verify76/probe_review.py` and `probe_wr02.py`)
were **not re-run**. Their counterexamples were reproduced afresh against HEAD in the section above.

I reproduced each finding in my own process with
`C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/verify76/probe_review.py` and `probe_wr02.py`.
Both used the venv interpreter and wrote only under that scratchpad.

| Finding | Reproduced | Effect on must-haves | Re-verification (2026-12-08) |
|---------|------------|----------------------|------------------------------|
| CR-01 partial retained set | Yes. With stage-1 `BINDINGS` reduced to `(RESP-0004, S039_WORKFLOW_BLOB, EV-0019)`, the run service **SEALED** the run (retained_set_sha256 `3b0e8565...`, index retained ids `['EV-0019']`). Without the retained set, `build_results` labels 033 and 042 `target-fetched` / "Evidence fetched from the target repository", and 039 `mixed`. With it, the code is `ORIGIN_RETAINED_DISAGREES`. | **Falsifies** D5LABEL-02's never-clause, and so SC4. It fails open through a missing per-record check, not through a bad value. The real v6.7 retained set serves all three slots (74.1-CONTEXT: ci.yml serves each slot), so the one Phase 78 render is not affected as recorded. The requirement is general, though, and the read model's default (`retained_set=None`) is the fail-open path. | CLOSED (G76-01, 76-07; GW-01 follow-on GR76-01, 76-10) |
| WR-01 null `control_result` | Yes: `TypeError: 'NoneType' object is not subscriptable`, with no code. | Fails closed (a crash, not a mislabel), so no must-have is falsified. It weakens D76-04's coded-refusal promise (`ORIGIN_NO_EVIDENCE_CITED` is never reached), and R048 cannot be reached through the read model. WARNING. | CLOSED for null (G76-03, 76-08). R048 stays unreachable, as recorded in the read-model docstring. Non-null wrong shapes are GI-01, carried. |
| WR-02 R043 catch-all | Yes, wider than the review stated: codes[0] is also never resolved for AUTHORITY_GAP and NOT_APPLICABLE. | **Weakens** SC1 / D5SEM-03 "an unknown token is refused" at the read-model level (gap 2). | CLOSED (G76-02, 76-08); R043 breadth kept as ruled (GR76-03) |
| WR-03 FAILED/BLOCKED placeholders | Yes: the FAILED run gives `[052, 062, 075]` against a label naming 030; the clean manifest passed for the failed run is also accepted. | **Weakens** SC4's placeholder clause and D5READ-01's binding for non-SEALED runs (gap 3). | CLOSED (G76-03 option-b, 76-09). The FAILED run's `[052, 062, 075]` beside a label naming 030 is option-b's ruled over-disclosure carry. R018/R019 BLOCKED runs are refused `READ_RECORDS_NOT_BOUND`, accepted by GR76-02 and pinned by `test_a_run_blocked_on_its_fixture_corpus_is_refused_not_bound`. |
| WR-04 consumption-record kind and id | Yes: a 7-key record with `record_kind: "ANYTHING"`, `schema_version: 999` and `authorization_id: "X\n\n# Authorized live assessment"` gives case c, with that text verbatim, through both `run_label` and `build_results`. | Weakens D5LABEL-01 and D76-13 ("live" not used): case c can come from a record the run service never wrote. `test_no_label_uses_the_word_live` covers only the fixed texts and the test's own id. Not a gap, because R76-P2 ruled the well-formedness check as key set plus types, and the consumption record is a developer-held input. WARNING, for a developer decision on an allowlist of kinds and ids. | CLOSED (G76-04, 76-07; amends R76-P2) |

### Required Artifacts

| Artifact | Status | Details |
|----------|--------|---------|
| `docs/demo5/SEMANTICS_TABLE.json` | VERIFIED | 68 rows; equality with the ruled sittings pinned by `test_the_table_equals_the_ruled_rows_of_the_committed_sittings` |
| `src/hayes_verify/demo5_semantics.py` | VERIFIED | 87 lines; lookup with no default; read by the read model |
| `docs/demo5/RESULTS.schema.json` | VERIFIED | Closed at every level; `$id` names `READ_MODEL.schema.json` (IN-07, info) |
| `src/hayes_verify/demo5_labels.py` | VERIFIED (re-verified; was PARTIAL) | Initial: "Substantive and wired into the read model; the origin rule fails open on a partial retained set (CR-01)". Now 436 lines. The origin is decided per cited entry (`_cited_kind` :326-343, `_replaced_by_retained_set` :315-318), with the digest shape checked first (`_cited_digest_well_formed` :321-323). The consumption-record kind, version and id are checked (:142-172). |
| `src/hayes_verify/demo5_read_model.py` | VERIFIED (re-verified; was PARTIAL) | Initial: "Substantive, wired, and validates its own output against the schema; condition-code resolution has holes (WR-02); non-SEALED binding is incomplete (WR-03)". Now 454 lines. It has `_resolve_condition_codes` (:273-288), `_require_control_result` (:246-253), `_check_fixture_binding` (:213-218), and `_check_placeholders` (:221-235), which runs in every state. |
| `tests/demo5_run_fixtures.py` and `tests/test_demo5_{labels,read_model,results_schema,semantics_table,purity}.py` | VERIFIED (exist, pass) | Initial: "Coverage gaps: no partial-set, null-result or unruled-trailing-code plants"; these are now filled: `partial_retained_run`, the null-result plants, the condition-code plants, and the wrong-shape digest plants. 15 named gap tests were located by `def` in the demo5 files. |
| `tests/suite_shards.json` | VERIFIED | The 8 demo5 test files are assigned; the partition test passes. 76-10 recorded shard-1 `collected` 216 and `unsharded_collected` 9872. Shard-1 `seconds` was not re-measured (GI-07, carried). |

### Key Link Verification

| From | To | Via | Status |
|------|----|-----|--------|
| demo5_read_model | SEMANTICS_TABLE.json | `semantics.load_table` / `lookup` | WIRED. Initial: "WIRED (bypassed for condition codes, gap 2)"; now every code is resolved through `_resolve_condition_codes` (R043 only for codes ruled nowhere, as ruled) |
| demo5_read_model | RESULTS.schema.json | `results_problems`, refused as READ_OUTPUT_INVALID | WIRED |
| demo5_read_model | demo5_labels | `run_label`, `evidence_origins`, `placeholder_controls`, `fixture_manifest_bound`, `placeholders_the_label_omits` | WIRED. Initial: "WIRED (placeholder check SEALED-only, gap 3)"; now every state (`build_results` :382, :393) |
| demo5_labels | run_service_retained.WORKFLOW_SLOTS | import | WIRED. Initial: "WIRED (applied per run, not per record, gap 1)"; now a necessary condition beside the per-record digest rule (agent pick, disclosed in the module docstring) |

### Data-Flow Trace (Level 4)

| Artifact | Data | Source | Real data | Status |
|----------|------|--------|-----------|--------|
| build_results rows | outcome, codes, mismatch, origin | store records read back through `run_service_store` readers from real run-service runs | Yes | FLOWING (re-confirmed over 9 run-service runs in my probe: plain, full, 4 partial sets, blocked, failed, and a second S039-only run in the disarm probe) |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Phase tests and the D5GOV-01 governance set (initial, carried forward, not re-run in this form) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_semantics_table.py tests/test_demo5_results_schema.py tests/test_demo5_read_model.py tests/test_demo5_labels.py tests/test_demo5_purity.py tests/test_run_service_pins.py tests/test_run_service_crash_matrix.py tests/test_demo0_component_discovery.py tests/test_suite_shard_partition.py` (one background process, after the venv-python count printed 0) | `793 passed in 883.41s` | PASS |
| Independent schema walk (initial) | venv python over RESULTS.schema.json | 0 open objects, 0 score-shaped names | PASS |
| CR-01 partial set (initial) | probe_review.py | 033 and 042 labelled target-fetched | FAIL (initial); closed, see the re-verification rows |
| WR-02 unruled codes (initial) | probe_review.py, probe_wr02.py | accepted on PASS, AUTHORITY_GAP and NOT_APPLICABLE | FAIL (initial); closed |
| WR-03 FAILED-run placeholders (initial) | probe_review.py | output contradicts its own label, and an unbound manifest is accepted | FAIL (initial); closed |
| All 8 demo5 test files (re-verification) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_disclosure_record.py tests/test_demo5_labels.py tests/test_demo5_purity.py tests/test_demo5_read_model.py tests/test_demo5_results_schema.py tests/test_demo5_semantics_checkpoint.py tests/test_demo5_semantics_draft.py tests/test_demo5_semantics_table.py` (background, one process; exit read from pytest's own exit code, not a pipe) | `156 passed in 16.40s`, exit 0 | PASS |
| Governance verify set (re-verification) | 76-07 Task 3 step 2 command without `tests/test_run_service_retained_gaps.py`, the form 76-08/09/10 ran (background, one process, after the venv-python count printed 0) | `940 passed in 449.78s (0:07:29)`, exit 0 (equal to 76-10's 940 at 81b9e312c5) | PASS |
| Independent schema walk (re-verification) | `rv76/schema_walk.py` over RESULTS.schema.json | 10 object nodes, 0 open, 0 patternProperties, 0 score-shaped | PASS |
| CR-01, GW-01, WR-02, WR-03 counterexamples (re-verification) | `rv76/probe_rv76.py` | each refused or correctly labelled (see the table above) | PASS |
| Disarm controls (re-verification) | `rv76/disarm_rv76.py` | each pre-gap behaviour reproduced the original defect; each restore refused again | PASS |

### Regression scope (partial)

The full suite (about 5.5 h) was **not** run, by the orchestrator or by me, so regression coverage is partial. The
evidence, which I read in the raw outputs under `C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/76{03,04,05,06}/`:
- **Verify sets:** 76-03 had 910 passed, 76-04 had 886 passed, 76-05 had 861 passed and 76-06 had 905 passed.
- **demo0 after-runs:** the 3-id baseline is `test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` and two `test_demo0_summary` provenance ids.
  - 76-04 and 76-06: 3 failed, 1148 passed; the failing ids equal the baseline.
  - 76-03: 5 failed. The two extra ids are the `tests/test_demo0_terminal_determinism.py` subprocess builds timing out at 780 s, which the developer ruled environment-bound debt ("Commit 76-03; carry as env-bound debt (Recommended)").

I did not run `tests/test_v67_outcome_record.py` or anything under the v6.7 store.

**Gap plans 76-07..10 (cited, not re-run by me).** In this re-verification I read the raw summary lines under
`C:/Users/OMack/AppData/Local/Temp/claude/s/883216480345/scratchpad/76{07,08,09,10}/`:
- **Verify sets** (each exit file `0`): 76-07 had 947 passed (with `test_run_service_retained_gaps.py`), 76-08 had
  932, 76-09 had 936, and 76-10 had 940.
- **demo0 after-runs:**
  - 76-07: 5 failed, 1146 passed. The failures were the 3 baseline ids plus the two
    `test_demo0_terminal_determinism.py` ids, each by `TimeoutExpired` (6 occurrences in the output), which is
    ruled env-bound debt.
  - 76-08, 76-09 and 76-10: each 3 failed, 1148 passed. The failing ids are exactly the 3 baseline ids, with 0
    `TimeoutExpired`.

I did not re-run any demo0 after-run. I did not run `tests/test_v67_outcome_record.py` or anything under the v6.7
store in this re-verification either.

### Requirements Coverage

| Requirement | Source plans | Status | Evidence |
|-------------|--------------|--------|----------|
| D5SEM-03 | 76-01, 02, 03, 06, 08 | SATISFIED (re-verified; was PARTIAL) | Initial: "Data file and lookup tests sound; read-model condition-code resolution has holes (gap 2)". Now every code resolves to its own row (G76-02); R043 reach as ruled (GR76-03) |
| D5SCH-01 | 76-05, 06 | SATISFIED | Schema closed at every level; planted extra keys refused |
| D5SCH-02 | 76-05, 06 | PARTIAL BY RULING (R76-P4) | Schema and read-model clauses closed; Markdown clause carried to Phase 77 SC5. Not fully satisfied. |
| D5READ-01 | 76-06, 09, 10 | SATISFIED (re-verified; was "SATISFIED for SEALED runs; binding weakened for non-SEALED (gap 3)") | Manifest order, reorder controls and purity tests pass; fixture manifest bound in every terminal state. R018/R019 BLOCKED runs are unreadable through the read model unless the original corpus bytes are kept, accepted under GR76-02 and pinned. |
| D5READ-02 | 76-04, 06 | SATISFIED | Verbatim round trip over 4 fixture runs; option-b kept the FAILED run readable, so its non-null cause_code stays covered |
| D5LABEL-01 | 76-04, 06, 07 | SATISFIED (initial: SATISFIED (WARNING WR-04); WR-04 closed by G76-04) | Three-case test and load-bearing leg; no fixture_statement read; kind, version and id shape checked |
| D5LABEL-02 | 76-01, 04, 06, 07, 10 | SATISFIED (re-verified; was BLOCKED) | Initial: "The v6.7 split holds, but the never-clause fails on a legal partial retained set (gap 1)". Now per record by digest, plus a digest shape check; never-clause holds over 4 partial sets |
| D5LABEL-03 | 76-04, 06, 09 | SATISFIED (re-verified; was PARTIAL) | Initial: "Holds for SEALED runs; non-SEALED runs are unchecked (gap 3)". Now every state, per option-b |
| D5GOV-01 | 76-03, 04, 05, 06 (initial); 76-07..10 (gap plans) | SATISFIED | Governance tests pass; no pinned prefix; shards assigned |

All 9 phase IDs appear in plan frontmatter. REQUIREMENTS.md maps no other ID to Phase 76, so there are no orphaned
requirements. REQUIREMENTS.md was not edited and no box was ticked.

### Ruled items (not treated as defects)

The three label strings (D76-11..13, D76-14); R76-P3 (fixture-only runs never target-fetched); WR-07's fix and the T1
plant change (76-CHECKPOINT-WR07.md, recorded verbatim at dcc9ac8f4f before the edit 8009b1d4ec); R76-P4; and the two
`test_demo0_terminal_determinism.py` ids as environment-bound debt.

Added at re-verification:
- **G76-01..04** (76-GAP-RULINGS.md). G76-01 amends D76-17 (origin decided per record by digest). G76-04 amends
  R76-P2 (consumption kind, version and id tightened).
- **The 76-09 checkpoint ruling, option-b** (76-CHECKPOINT-G03-PLACEHOLDERS.md). A FAILED or BLOCKED run's label
  naming a non-placeholder control is carried. The FAILED fixture run shows `[052, 062, 075]` beside a label
  naming 030, and Phase 77 renders both.
- **GR76-01** (GW-01 fixed).
- **GR76-02** (GW-02 accepted). R018/R019 BLOCKED runs are refused `READ_RECORDS_NOT_BOUND`, the docstring is
  corrected, and the refusal is pinned.
- **GR76-03** (R043 kept as ruled). An unruled, well-formed trailing code after any first code builds through R043.
  This is pinned by `test_an_unruled_trailing_code_resolves_through_r043_as_ruled` and is **not** a defect.

### Carried, not ruled (information; for the next phase)

None of these falsifies a must-have. Each fails closed (uncoded, or under the output schema's code), or concerns a
shape no evaluator emits today.
- **76-REVIEW.md (da75b25096) info items.** IN-01 (retained index barely bound), IN-02 (malformed inputs fail
  uncoded), IN-03 (`schema`/`table` overrides can bypass fail-closed validation), IN-04 (a retained set is
  silently ignored for non-SEALED runs), IN-05 (placeholder regex prefix match), IN-06 (mixed-origin displays) and
  IN-07 (schema hygiene). No question was asked about them (76-GAP-RULINGS.md "Not ruled here").
- **76-REVIEW-GAPS.md (3608a94590) info items.**
  - GI-01: uncoded wrong-type and empty shapes. Re-measured above.
  - GI-02: null or duplicate condition codes are caught only by `READ_OUTPUT_INVALID`. Re-measured.
  - GI-04: AUTHORITY_GAP / NOT_APPLICABLE first-code keying. Re-measured.
  - GI-05: a differing well-formed digest off the fetched path reads synthetic silently; GR76-01 checks shape only.
  - GI-06: the placeholder prefix match now carries more reach. Re-measured.
  - GI-07: shard-1 `seconds` is not re-measured, and `ORIGIN_FIXTURE_NOT_BOUND` is shadowed through the read model.

  GR76-01..03 say GI-01, GI-02 and GI-04..07 were not asked.
- **demo0 debt.** The env-bound `test_demo0_terminal_determinism.py` timeouts are ruled debt. The 3 baseline demo0
  failures are pre-existing.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| src/hayes_verify/demo5_labels.py | 222 | fetched-ness per run, not per record | BLOCKER (initial) | CR-01. **Resolved:** per cited entry by digest, `_cited_kind` :326-343 |
| src/hayes_verify/demo5_read_model.py | 175-198 | open pattern used as a catch-all; codes[0] unresolved for AUTHORITY_GAP/NOT_APPLICABLE | WARNING (gap) (initial) | WR-02. **Resolved:** `_resolve_condition_codes` :273-288 |
| src/hayes_verify/demo5_read_model.py | 166 | uncoded TypeError on null control_result | WARNING (initial) | WR-01. **Resolved** for null: `_require_control_result` :246-253, `_package_outcome` :238-243 |
| src/hayes_verify/demo5_read_model.py | 284-316 | SEALED-only binding of the fixture manifest | WARNING (gap) (initial) | WR-03. **Resolved:** `_check_fixture_binding` :213-218 and `_check_placeholders` :221-235, called for every state |
| src/hayes_verify/demo5_labels.py | 108-114 | no kind, version or id check on the consumption record | WARNING (initial) | WR-04. **Resolved:** `_kind_and_version_match` / `_authorization_id_well_formed` :142-158 |
| src/hayes_verify/demo5_read_model.py, demo5_labels.py | various | uncoded KeyError/TypeError/JSONDecodeError on absent or wrong-type fields | INFO (re-verification) | GI-01 / IN-02 lineage, carried, not ruled; fails closed |

There are no TBD, FIXME, XXX, TODO or HACK markers in any phase file. This was re-checked at HEAD over both demo5
modules, the fixture module and the two demo5 gap test files.

### Human Verification Required

Initial (1ffcc6a252): "None that can be tested. The developer must make decisions on the gaps (see below)."

Now: none. Every developer decision the initial report asked for has been made (G76-01..04, option-b, GR76-01..03), and
no item needs a human test.

### Gaps Summary

All three gaps from the initial report (1ffcc6a252) are closed, and I reproduced each original counterexample
against HEAD:
- A legal partial retained set now labels only the records it replaced as target-fetched. This was checked over
  four partial sets, with and without the set, by a never-clause check. A malformed or absent cited digest is
  refused, coded, and never read as replaced.
- Every condition code resolves to its own ruled row. R043's breadth is as the developer kept it.
- The fixture manifest is bound for every terminal state, and placeholders are cross-checked in every state under
  the ruled option-b.

Disarm controls show that the reproductions detect the old behaviour. The remaining items are ruled (option-b's
over-disclosure carry, GR76-02's R018/R019 refusal, GR76-03's R043 reach) or carried information that fails closed
(GI-01/02/04..07, IN-01..07). D5SCH-02 stays partial by ruling R76-P4; its Markdown clause is deferred to Phase 77
SC5.

#### Initial gaps record (1ffcc6a252), carried verbatim

The initial report's frontmatter `gaps:` block, kept here because the frontmatter now carries no open gap:

```yaml
gaps:
  - truth: "SC4 / D5LABEL-02: each control shows its evidence origin, and a result resting only on synthetic records is never presented as a finding about the target"
    status: failed
    reason: "76-REVIEW CR-01, reproduced by a real run-service run. demo5_labels._record_kinds marks every WORKFLOW_SLOTS record 'fetched' whenever manifest.retained_set_sha256 is non-null. It never asks whether the retained set served that slot, and run_service_retained._set_serves_a_record accepts a set that serves one record (len > 0). A SEALED run over a retained set serving only S039 (EV-0019) gives EMS-CTRL-033 (cites EV-0017) and EMS-CTRL-042 (cites EV-0020) the origin 'target-fetched', with the display 'Evidence fetched from the target repository'. Both rest only on synthetic records. If the retained set is supplied, build_results raises ORIGIN_RETAINED_DISAGREES, so this legal run never gets a correct label. The fixture split test passes only because stage 1 serves all 3 of 3 slots."
    artifacts:
      - path: "src/hayes_verify/demo5_labels.py"
        issue: "_record_kinds (:213-224) and evidence_origins (:304-307) decide fetched-ness per run, not per record"
      - path: "tests/test_demo5_labels.py"
        issue: "There is no partial-retained-set plant. test_no_synthetic_only_result_is_presented_as_about_the_target checks only the display text of rows already labelled synthetic or placeholder. It never checks that a synthetic-only control is not labelled target-fetched."
    missing:
      - "A developer ruling, because the fix touches D76-17 ('same rule as the Phase 75 disclosure'), as R76-P3 did. The choice is per-record fetched-ness (cited digest differs from the base content digest), or a coded refusal such as ORIGIN_RETAINED_SET_REQUIRED when retained_set_sha256 is non-null and no retained set is given."
      - "A negative control built from a single-slot retained set through run_service_retained_stage1 (BINDINGS reduced to one entry): 033 and 042 must not read target-fetched."
  - truth: "SC1 / D5SEM-03 (76-06 must-have): every carried token is resolved through demo5_semantics.lookup with no default, so a token the ruling never categorised stops the read model"
    status: partial
    reason: "76-REVIEW WR-02, reproduced. demo5_read_model._evaluated_row resolves every condition code after the first through R043, the open pattern [A-Z][A-Z0-9_]{2,63}. R043 was ruled only for 'the applicability record's own code follows the Gate-1 code'. Plants that build with no refusal: a PASS row with codes ['CRITERION_MATCHED','EVIDENCE_TAMPERED']; AUTHORITY_GAP (R008/R009/R010) and NOT_APPLICABLE (R011) rows with codes ['UNRULED_FIRST_CODE'] or ['UNRULED_FIRST_CODE','ANOTHER_ONE']. For AUTHORITY_GAP and NOT_APPLICABLE, codes[0] is never resolved at all. The lookup layer and its named tests (test_every_vocabulary_value_has_exactly_one_category, test_an_unknown_token_is_refused_not_defaulted) are sound. The read model's wiring bypasses them for condition codes, so the 76-06 SUMMARY claim 'every carried token resolved through the ruled table with no default' is false."
    artifacts:
      - path: "src/hayes_verify/demo5_read_model.py"
        issue: "_category_qualifier (:175-180) and the trailing-code loop (:197-198)"
      - path: "tests/test_demo5_read_model.py"
        issue: "The only trailing-code unknown-token plant (:542-550) uses a lowercase token, which the pattern rejects anyway, so it proves nothing about R043's reach"
    missing:
      - "Admit trailing codes only after a Gate-1 applicability first code; otherwise refuse len(codes) > 1 with SEMANTICS_UNKNOWN_TOKEN"
      - "Resolve codes[0] for AUTHORITY_GAP and NOT_APPLICABLE rows, or record a developer ruling that they are uncategorised by design"
      - "A plant of a well-formed but unruled second code on a PASS row, and an unruled first code on an AUTHORITY_GAP or NOT_APPLICABLE row"
  - truth: "SC4 / D5LABEL-03: the placeholders cross-check against synthetic_controls_label, and the read model's output is a function of bound run records (D5READ-01)"
    status: partial
    reason: "76-REVIEW WR-03, reproduced. The fixture manifest is checked against manifest.fixture_corpus_sha256 only inside evidence_origins, which runs only for SEALED runs. placeholder_label_problems also runs only when SEALED. For the FAILED fixture run, results.run.placeholder_controls is [052, 062, 075], while the same results' synthetic_controls_label names 030 as well: placeholder_label_problems returns ['label names non-placeholder EMS-CTRL-030'] and nothing refuses. Passing the clean corpus manifest instead of the failed run's own corpus is also accepted, giving [030, 052, 062, 075]. So for a non-SEALED run the output depends on an unbound caller input. test_the_placeholders_agree_with_the_terminal_synthetic_controls_label hides this by checking every run against the clean corpus's placeholders."
    artifacts:
      - path: "src/hayes_verify/demo5_read_model.py"
        issue: "The placeholder check (:284-290) and the fixture binding (via evidence_origins, :312-316) are SEALED-only"
    missing:
      - "Bind fixture_manifest to manifest.fixture_corpus_sha256 for every terminal state (READ_RECORDS_NOT_BOUND), or emit placeholder_controls only for SEALED runs"
      - "Change the cross-check test to use each run's own fixture_manifest"
```

How each was resolved: gap 1 by G76-01 (the per-record option; the "require the set" refusal and the override were
not chosen), plus GR76-01. Gap 2 by G76-02 ("Every code exact; R043 only for unruled trailing"; the initial
suggestion to admit trailing codes only after a Gate-1 first code was not adopted, and GR76-03 kept that). Gap 3 by
G76-03 and option-b (bind for every state; refuse only undisclosed placeholders outside SEALED). The cross-check test
now uses each run's own fixture manifest.

#### Initial escalation text (1ffcc6a252), carried verbatim; superseded

The developer chose to fix CR-01 (G76-01), not to override it, so the override below was never applied
(`overrides_applied: 0`).

The table-as-data, the closed schema, manifest-ordered verbatim rows, the run label and the governance pins are real
and pass their named tests. The goal is not fully met on evidence origin. With the default inputs, the read model
presents synthetic-only controls as fetched from the target whenever a legal partial retained set was used (CR-01).
That is the exact outcome D5LABEL-02 and the R76-P3 rationale forbid. The fixtures cannot show it because stage 1
always serves all three slots.

Two secondary holes have the same root cause, checks applied only on the paths the fixtures exercise:
- condition codes outside the first PASS, FAIL or UNSUPPORTED code are not resolved against the ruling (WR-02);
- non-SEALED runs are not bound to their fixture manifest or cross-checked against their own label (WR-03).

**Escalation:** CR-01's fix changes D76-17's "same rule as the Phase 75 disclosure", and WR-02 depends on the reach
of R043's ruled reason. Both need a developer ruling before a gap plan is written. If the developer accepts CR-01 on
the ground that the only render this milestone (Phase 78) supplies the full v6.7 retained set, which serves all three
slots, the acceptance should be recorded as an override:

```yaml
overrides:
  - must_have: "SC4 / D5LABEL-02: each control shows its evidence origin, and a result resting only on synthetic records is never presented as a finding about the target"
    reason: "<developer's reason>"
    accepted_by: "<developer>"
    accepted_at: "<ISO timestamp>"
```

---

_Verified: 2026-12-07 (initial, 1ffcc6a252); re-verified 2026-12-08 at HEAD 109469fd67_
_Verifier: Claude (gsd-verifier)_
