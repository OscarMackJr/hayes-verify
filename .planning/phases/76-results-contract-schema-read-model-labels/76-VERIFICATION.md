---
phase: 76-results-contract-schema-read-model-labels
verified: 2026-12-07T00:00:00Z
status: gaps_found
score: 3/5 roadmap success criteria verified (SC2, SC3, SC5); SC1 partial, SC4 failed
overrides_applied: 0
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
---

# Phase 76: Results Contract -- Schema, Read Model & Labels Verification Report

**Phase Goal:** The ruled table becomes data the report reads. The canonical results schema refuses extra and
score-shaped properties. A pure read model over the run records (package, manifest, terminal, events, and optionally
the retained set and consumption record) carries every source value verbatim, in `manifest.control_ids` order. It
derives the run-level label without `fixture_statement`, an evidence origin for each control, and the placeholder
labels.
**Verified:** 2026-12-07, at HEAD da75b25096
**Status:** gaps_found
**Re-verification:** No. This is the first verification; no earlier 76-VERIFICATION.md existed.

Phase commits: 7ba30fa71d (context) through da75b25096 (review), with the plan commits f021c7183c, 8009b1d4ec,
ff0fd01539, 4847ce7a97, 9df2e9af2d and e2cd9c0f1a.

## Goal Achievement

### Observable Truths (roadmap success criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Named tests assert that every value has exactly one category, that an unknown token is refused, and that no output contains "compliant" (D5SEM-03). | PARTIAL (gap) | The data file `docs/demo5/SEMANTICS_TABLE.json` has 68 rows and is read by `demo5_semantics.load_table`. `lookup` has no default branch and refuses both an unmatched key and an ambiguous one. Its named tests pass: `test_every_vocabulary_value_has_exactly_one_category`, `test_an_unknown_token_is_refused_not_defaulted`, `test_no_semantics_output_spells_the_banned_word`, `test_no_results_output_spells_the_banned_word` and `test_pass_is_displayed_as_criterion_matched`. **But** the read model, which is the report's actual consumer, lets unruled condition codes through (WR-02, reproduced; see gap 2). So the 76-06 must-have "an unknown token stops the read model" does not hold for condition codes. |
| 2 | The schema has `additionalProperties: false` at every object level and no score-shaped property. Each rule has a planted negative control (D5SCH-01, D5SCH-02). | VERIFIED (D5SCH-02 partial by ruling R76-P4) | My own walk of `docs/demo5/RESULTS.schema.json` (Draft 2020-12) found 0 object nodes without `additionalProperties: false`, no `patternProperties`, and 0 property names matching score, grade, percent, ratio, rating, rank, aggregate, overall, coverage, complian or rate. The planted controls pass: `test_the_additional_properties_walk_is_load_bearing`, `test_the_score_property_ban_fires_on_planted_properties`, `test_each_conditional_rule_rejects_its_planted_instance`, `test_an_extra_key_at_every_instance_object_path_is_refused`, and in 76-06 `test_an_extra_key_at_every_output_object_path_is_refused` and `test_a_schema_failure_is_refused`. The rendered-Markdown percentage clause of D5SCH-02 is carried to Phase 77 SC5 under R76-P4 (f4e4c33e8d), so D5SCH-02 is **not** fully satisfied in this phase. |
| 3 | The read model's rows follow `manifest.control_ids` (reordered-package control), every source value round-trips verbatim over the measured-shape fixture, and an import-closure purity test passes (D5READ-01, D5READ-02). | VERIFIED (with WR-03 caveat in SC4) | `build_results` iterates `manifest_dict["control_ids"]` (`demo5_read_model.py:326`). The following pass: `test_rows_follow_manifest_control_ids`, `test_a_reordered_package_does_not_reorder_the_rows`, `test_the_rows_follow_a_reordered_manifest`, `test_the_manifest_order_rule_is_load_bearing`, `test_every_source_value_round_trips_verbatim` (type-exact, over 4 in-repo fixture runs per D76-15) with its load-bearing leg, and `test_each_demo5_module_is_pure[*]` / `test_each_demo5_module_closure_matches_its_pin[*]` (narrowed under R76-P1). The demo5 modules import only hashlib, json, re, pathlib, typing, collections.abc, jsonschema and first-party modules. Checking the fixture against the real v6.7 package belongs to Phase 78 (D76-15). |
| 4 | The live label passes its three-case test and load-bearing leg. The fixture reproducing the v6.7 split (14/2/1/4) yields the right origin label for each control. The placeholders cross-check against `synthetic_controls_label` (D5LABEL-01..03). | FAILED (gap) | Holding: `test_the_run_label_has_three_cases`, `test_the_run_label_is_load_bearing`, `test_the_run_label_never_reads_fixture_statement` (AST check plus signature `[manifest, manifest_sha256, consumption]`), `test_the_measured_shape_fixture_reproduces_the_v67_origin_split` (14/2/1/4 with and without the retained set), and the SEALED-run placeholder cross-check. **Failing:** D5LABEL-02's prohibition, "a result resting only on synthetic records is never presented as a finding about the target". A run-service-legal partial retained set labels synthetic-only 033 and 042 "target-fetched" (CR-01, reproduced end to end; gap 1). **Partial:** the placeholder cross-check and the fixture binding are skipped for non-SEALED runs (WR-03, reproduced; gap 3). |
| 5 | `test_run_service_pins.py`, the crash-matrix tests, `test_demo0_component_discovery.py` and `test_suite_shard_partition.py` pass with the new module and test files (D5GOV-01). | VERIFIED | My targeted run (below) passed all four, together with the phase test files. The new modules are `demo5_semantics`, `demo5_labels` and `demo5_read_model`; none has a pinned prefix. All 8 `test_demo5_*` files are assigned in `tests/suite_shards.json`. |

**Score:** 3/5 truths verified

### Review findings probed against the code (76-REVIEW.md, committed da75b25096)

I reproduced each finding in my own process with
`C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/verify76/probe_review.py` and `probe_wr02.py`.
Both used the venv interpreter and wrote only under that scratchpad.

| Finding | Reproduced | Effect on must-haves |
|---------|------------|----------------------|
| CR-01 partial retained set | Yes. With stage-1 `BINDINGS` reduced to `(RESP-0004, S039_WORKFLOW_BLOB, EV-0019)`, the run service **SEALED** the run (retained_set_sha256 `3b0e8565...`, index retained ids `['EV-0019']`). Without the retained set, `build_results` labels 033 and 042 `target-fetched` / "Evidence fetched from the target repository", and 039 `mixed`. With it, the code is `ORIGIN_RETAINED_DISAGREES`. | **Falsifies** D5LABEL-02's never-clause, and so SC4. It fails open through a missing per-record check, not through a bad value. The real v6.7 retained set serves all three slots (74.1-CONTEXT: ci.yml serves each slot), so the one Phase 78 render is not affected as recorded. The requirement is general, though, and the read model's default (`retained_set=None`) is the fail-open path. |
| WR-01 null `control_result` | Yes: `TypeError: 'NoneType' object is not subscriptable`, with no code. | Fails closed (a crash, not a mislabel), so no must-have is falsified. It weakens D76-04's coded-refusal promise (`ORIGIN_NO_EVIDENCE_CITED` is never reached), and R048 cannot be reached through the read model. WARNING. |
| WR-02 R043 catch-all | Yes, wider than the review stated: codes[0] is also never resolved for AUTHORITY_GAP and NOT_APPLICABLE. | **Weakens** SC1 / D5SEM-03 "an unknown token is refused" at the read-model level (gap 2). |
| WR-03 FAILED/BLOCKED placeholders | Yes: the FAILED run gives `[052, 062, 075]` against a label naming 030; the clean manifest passed for the failed run is also accepted. | **Weakens** SC4's placeholder clause and D5READ-01's binding for non-SEALED runs (gap 3). |
| WR-04 consumption-record kind and id | Yes: a 7-key record with `record_kind: "ANYTHING"`, `schema_version: 999` and `authorization_id: "X\n\n# Authorized live assessment"` gives case c, with that text verbatim, through both `run_label` and `build_results`. | Weakens D5LABEL-01 and D76-13 ("live" not used): case c can come from a record the run service never wrote. `test_no_label_uses_the_word_live` covers only the fixed texts and the test's own id. Not a gap, because R76-P2 ruled the well-formedness check as key set plus types, and the consumption record is a developer-held input. WARNING, for a developer decision on an allowlist of kinds and ids. |

### Required Artifacts

| Artifact | Status | Details |
|----------|--------|---------|
| `docs/demo5/SEMANTICS_TABLE.json` | VERIFIED | 68 rows; equality with the ruled sittings pinned by `test_the_table_equals_the_ruled_rows_of_the_committed_sittings` |
| `src/hayes_verify/demo5_semantics.py` | VERIFIED | 87 lines; lookup with no default; read by the read model |
| `docs/demo5/RESULTS.schema.json` | VERIFIED | Closed at every level; `$id` names `READ_MODEL.schema.json` (IN-07, info) |
| `src/hayes_verify/demo5_labels.py` | PARTIAL | Substantive and wired into the read model; the origin rule fails open on a partial retained set (CR-01) |
| `src/hayes_verify/demo5_read_model.py` | PARTIAL | Substantive, wired, and validates its own output against the schema; condition-code resolution has holes (WR-02); non-SEALED binding is incomplete (WR-03) |
| `tests/demo5_run_fixtures.py` and `tests/test_demo5_{labels,read_model,results_schema,semantics_table,purity}.py` | VERIFIED (exist, pass) | Coverage gaps: no partial-set, null-result or unruled-trailing-code plants |
| `tests/suite_shards.json` | VERIFIED | The 8 demo5 test files are assigned; the partition test passes |

### Key Link Verification

| From | To | Via | Status |
|------|----|-----|--------|
| demo5_read_model | SEMANTICS_TABLE.json | `semantics.load_table` / `lookup` | WIRED (bypassed for condition codes, gap 2) |
| demo5_read_model | RESULTS.schema.json | `results_problems`, refused as READ_OUTPUT_INVALID | WIRED |
| demo5_read_model | demo5_labels | `run_label`, `evidence_origins`, `placeholder_controls` | WIRED (placeholder check SEALED-only, gap 3) |
| demo5_labels | run_service_retained.WORKFLOW_SLOTS | import | WIRED (applied per run, not per record, gap 1) |

### Data-Flow Trace (Level 4)

| Artifact | Data | Source | Real data | Status |
|----------|------|--------|-----------|--------|
| build_results rows | outcome, codes, mismatch, origin | store records read back through `run_service_store` readers from real run-service runs | Yes | FLOWING |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Phase tests and the D5GOV-01 governance set | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_semantics_table.py tests/test_demo5_results_schema.py tests/test_demo5_read_model.py tests/test_demo5_labels.py tests/test_demo5_purity.py tests/test_run_service_pins.py tests/test_run_service_crash_matrix.py tests/test_demo0_component_discovery.py tests/test_suite_shard_partition.py` (one background process, after the venv-python count printed 0) | `793 passed in 883.41s` | PASS |
| Independent schema walk | venv python over RESULTS.schema.json | 0 open objects, 0 score-shaped names | PASS |
| CR-01 partial set | probe_review.py | 033 and 042 labelled target-fetched | FAIL |
| WR-02 unruled codes | probe_review.py, probe_wr02.py | accepted on PASS, AUTHORITY_GAP and NOT_APPLICABLE | FAIL |
| WR-03 FAILED-run placeholders | probe_review.py | output contradicts its own label, and an unbound manifest is accepted | FAIL |

### Regression scope (partial)

The full suite (about 5.5 h) was **not** run, by the orchestrator or by me, so regression coverage is partial. The
evidence, which I read in the raw outputs under `C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/76{03,04,05,06}/`:
- **Verify sets:** 76-03 had 910 passed, 76-04 had 886 passed, 76-05 had 861 passed and 76-06 had 905 passed.
- **demo0 after-runs:** the 3-id baseline is `test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` and two `test_demo0_summary` provenance ids.
  - 76-04 and 76-06: 3 failed, 1148 passed; the failing ids equal the baseline.
  - 76-03: 5 failed. The two extra ids are the `tests/test_demo0_terminal_determinism.py` subprocess builds timing out at 780 s, which the developer ruled environment-bound debt ("Commit 76-03; carry as env-bound debt (Recommended)").

I did not run `tests/test_v67_outcome_record.py` or anything under the v6.7 store.

### Requirements Coverage

| Requirement | Source plans | Status | Evidence |
|-------------|--------------|--------|----------|
| D5SEM-03 | 76-01, 02, 03, 06 | PARTIAL | Data file and lookup tests sound; read-model condition-code resolution has holes (gap 2) |
| D5SCH-01 | 76-05, 06 | SATISFIED | Schema closed at every level; planted extra keys refused |
| D5SCH-02 | 76-05, 06 | PARTIAL BY RULING (R76-P4) | Schema and read-model clauses closed; Markdown clause carried to Phase 77 SC5. Not fully satisfied. |
| D5READ-01 | 76-06 | SATISFIED for SEALED runs; binding weakened for non-SEALED (gap 3) | Manifest order, reorder controls and purity tests pass |
| D5READ-02 | 76-04, 06 | SATISFIED | Verbatim round trip over 4 fixture runs |
| D5LABEL-01 | 76-04, 06 | SATISFIED (WARNING WR-04) | Three-case test and load-bearing leg; no fixture_statement read |
| D5LABEL-02 | 76-01, 04, 06 | BLOCKED | The v6.7 split holds, but the never-clause fails on a legal partial retained set (gap 1) |
| D5LABEL-03 | 76-04, 06 | PARTIAL | Holds for SEALED runs; non-SEALED runs are unchecked (gap 3) |
| D5GOV-01 | 76-03, 04, 05, 06 | SATISFIED | Governance tests pass; no pinned prefix; shards assigned |

All 9 phase IDs appear in plan frontmatter. REQUIREMENTS.md maps no other ID to Phase 76, so there are no orphaned
requirements.

### Ruled items (not treated as defects)

The three label strings (D76-11..13, D76-14); R76-P3 (fixture-only runs never target-fetched); WR-07's fix and the T1
plant change (76-CHECKPOINT-WR07.md, recorded verbatim at dcc9ac8f4f before the edit 8009b1d4ec); R76-P4; and the two
`test_demo0_terminal_determinism.py` ids as environment-bound debt.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| src/hayes_verify/demo5_labels.py | 222 | fetched-ness per run, not per record | BLOCKER | CR-01 |
| src/hayes_verify/demo5_read_model.py | 175-198 | open pattern used as a catch-all; codes[0] unresolved for AUTHORITY_GAP/NOT_APPLICABLE | WARNING (gap) | WR-02 |
| src/hayes_verify/demo5_read_model.py | 166 | uncoded TypeError on null control_result | WARNING | WR-01 |
| src/hayes_verify/demo5_read_model.py | 284-316 | SEALED-only binding of the fixture manifest | WARNING (gap) | WR-03 |
| src/hayes_verify/demo5_labels.py | 108-114 | no kind, version or id check on the consumption record | WARNING | WR-04 |

There are no TBD, FIXME, XXX, TODO or HACK markers in any phase file.

### Human Verification Required

None that can be tested. The developer must make decisions on the gaps (see below).

### Gaps Summary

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

_Verified: 2026-12-07_
_Verifier: Claude (gsd-verifier)_
