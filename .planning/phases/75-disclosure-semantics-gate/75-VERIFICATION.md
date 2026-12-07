---
phase: 75-disclosure-semantics-gate
verified: 2026-12-06T00:00:00Z
status: passed
score: 3/3 must-haves verified
overrides_applied: 0
---

# Phase 75: Disclosure + Semantics Gate Verification Report

**Phase Goal:** The v6.7 synthetic-evidence finding is disclosed in an appended, dated record. A semantics table that maps every outcome, condition-code, terminal-state and reason-code value to one report category, or to "no category" with a reason, is drafted and then ruled by the developer at a blocking `checkpoint:human-verify` before any renderer code exists (Q7, Q8).
**Verified:** 2026-12-06
**Status:** passed
**Re-verification:** No. This is the first verification; no earlier 75-VERIFICATION.md existed.

PHASE_BASE `caa2fcbca3ee4121fc37dd71d64883ec4f6c659f`. Phase commits b86df7507a through 61a0a4fec4 (12 commits).

## Goal Achievement

### Observable Truths

| # | Truth (roadmap SC) | Status | Evidence |
|---|--------------------|--------|----------|
| 1 | The disclosure record lists the evidence origin of each of the 21 v6.7 controls. A named test re-derives the synthetic-fixture list from the committed `tests/demo3_run_fixtures/clean/manifest.json`. `git diff --quiet` holds on 74-OUTCOME.md, the WALKTHROUGH and the other v6.7 records (D5DIS-01). | VERIFIED | `75-DISCLOSURE-v67-evidence-origin.md` is dated 2026-12-06 and has 21 control rows: synthetic fixture 14, target-fetched 2 (033, 042), mixed 1 (039), supplied placeholder 4 (030, 052, 062, 075). It also carries the fixture-not-RiskMVP statement and the Q11 count correction. `test_the_committed_fixture_derives_the_pre_registered_split` reads `manifest.json`, `WORKFLOW_SLOTS` and `CONTROL_SLOTS` and pins the 14-ID list. `test_the_disclosure_record_matches_the_committed_fixture` checks the derivation against the record. `test_the_v67_records_are_byte_unchanged` runs `git diff --quiet` from the v6.7 close commit a52080b2b5 to HEAD, and from HEAD to the tree, over phases 70-74.1, `docs/v67_run_package` (which holds the WALKTHROUGH), the v6.7 rulings, roadmap and requirements files, and the consumption record. All of them passed. My own `git diff --quiet a52080b2b5 HEAD -- docs/v67_run_package <74 dir> <74.1 dir> .planning/v6.7-CLOSE-RULINGS.md .planning/v6.7-RISKMVP-CONSUMPTION.json` and `git diff --quiet caa2fcbca3 HEAD -- .planning/phases/74* .planning/phases/74.1*` both exited 0. `test_the_disclosure_test_reads_only_in_repo_inputs` passed. |
| 2 | The draft table covers every value in the research vocabulary inventory, including the schema-legal values that are never emitted. Each value maps to exactly one category or to "no category" with a reason (D5SEM-01). | VERIFIED | `75-DRAFT-semantics-table.json` (draft_version 1, status "AGENT DRAFT -- NOT A RULING") has 68 rows and 8 excluded vocabularies. Emission counts: emitted 51, absent_value 6, schema_only 5 (R008-R010 AUTHORITY_GAP, R011 NOT_APPLICABLE, R064 TEST_ONLY_SEAM), derived_label 4, open_pattern 2. Every one of the 36 "no category" rows has a non-empty `reason` (independent script). `test_every_vocabulary_value_has_exactly_one_draft_row`, `test_no_draft_row_names_a_value_absent_from_the_code`, `test_every_self_named_evaluator_constant_is_vocabulary_or_excluded`, `test_the_vocabulary_has_the_pre_registered_sizes`, `test_the_markdown_rendering_equals_the_json` and the load-bearing legs all passed. The JSON and MD are byte-identical at 697db71670 and HEAD. |
| 3 | The developer's ruling on the table is recorded verbatim, with the question, the options and the relay path. It is not agent-authored or auto-approved, and a partial ruling closes only what it names. No renderer code is committed in the phase (D5SEM-02). | VERIFIED | `75-CHECKPOINT-SEMANTICS-S1.md` was committed alone at 2e09c94b37 (1 file, 193 insertions) and has not changed since. Its Source paragraph says the questions were asked by the orchestrator's own AskUserQuestion in the main session, that no subagent sat between question and answer, and that none of the options was marked Recommended. It has 11 sections (C1-C9, BULK, EXCL), and each one carries the verbatim question, the options in order, the selection, notes, answer type, status and rows covered. All 11 were adopted as option answers with no notes. "Clusters not asked: None", "Unruled after this sitting: none". In my own process, `record_problems` over the HEAD blob returned `[]` under all 12 rules (H1 D1 Q1 O1 S1 T1 U1 R1 V1 N1 M1 G1). `sitting_problems` returned `[]`. `ruled_rows` ruled 68 of 68 and left nothing unruled, X01-X08 included. Partial-ruling coverage is enforced by `ruled_rows`, which counts a row as ruled only if it is identical to the row shown at an adopted section's draft commit. `test_a_ruling_covers_only_the_rows_it_was_shown` and `test_the_closure_check_is_load_bearing` passed. 75-04 Task 1 is `type="checkpoint:human-verify" gate="blocking"`. `git diff --quiet caa2fcbca3 HEAD -- src schemas docs .gitignore pyproject.toml` exited 0. `src/hayes_verify/demo5_*` is absent from both the working tree and `git ls-files`. |

**Score:** 3/3 truths verified

### Required Artifacts

| Artifact | Status | Details |
|----------|--------|---------|
| `.planning/phases/75-disclosure-semantics-gate/75-DISCLOSURE-v67-evidence-origin.md` | VERIFIED | Dated, has 21 rows, and is checked by the disclosure test |
| `tests/test_demo5_disclosure_record.py` | VERIFIED | 503 lines, 7 tests; derives the origins from in-repo inputs and has load-bearing legs |
| `.planning/phases/75-disclosure-semantics-gate/75-DRAFT-semantics-table.json` / `.md` | VERIFIED | 68 rows and 8 exclusions; byte-stable since 697db71670 |
| `tests/test_demo5_semantics_draft.py` | VERIFIED | 716 lines, 10 tests |
| `tests/test_demo5_semantics_checkpoint.py` | VERIFIED | 1594 lines; question texts, recorder, 12 record rules, sitting and closure checks |
| `.planning/phases/75-disclosure-semantics-gate/75-CHECKPOINT-SEMANTICS-S1.md` | VERIFIED | Committed alone at 2e09c94b37; `record_problems` returns `[]` |
| `tests/suite_shards.json`, `tests/suite_estimates.json` | VERIFIED | Assign the 3 new test files plus `test_v67_outcome_record.py` (R75-01a); the shard partition tests passed |

### Key Link Verification

| From | To | Via | Status |
|------|----|-----|--------|
| disclosure test | `tests/demo3_run_fixtures/clean/manifest.json`, `run_service_retained.WORKFLOW_SLOTS`, `demo3_control_collectors.CONTROL_SLOTS` | `derive_origins` | WIRED |
| disclosure test | v6.7 records | `git diff --quiet a52080b2b5 HEAD` and `git diff --quiet HEAD` | WIRED |
| sitting record | draft at 697db71670 and questions at c5e672e9bb | sha256 and commit lines, checked by rules D1/Q1/O1 through `git_draft_at`/`questions_at` | WIRED |
| `COMMITTED_SITTINGS` | `75-CHECKPOINT-SEMANTICS-S1.md` (HEAD blob) | `packet46.blob_at` | WIRED |

### Behavioral Spot-Checks and Test Run

| Check | Result | Status |
|-------|--------|--------|
| `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_disclosure_record.py tests/test_demo5_semantics_draft.py tests/test_demo5_semantics_checkpoint.py tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_v67_consumption_record.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py` (one background process) | exit file `0`; "154 passed in 87.06s" | PASS |
| `record_problems` / `sitting_problems` / `ruled_rows` over the HEAD blob, run in my own process (the venv interpreter resolves `hayes_verify` to this repo's `src`) | `[]` / `[]` / 68 ruled, 0 unruled | PASS |
| `git diff --quiet caa2fcbca3 HEAD -- src schemas docs .gitignore pyproject.toml` | exit 0 | PASS |
| `src/hayes_verify/demo5_*` on disk or tracked | none, 0 | PASS |

Per R75-01b, I did not run `tests/test_v67_outcome_record.py`, and I read nothing under the local v6.7 store.

### Threat-model audit (CLAUDE.md rule)

I scripted a check of every row in the last `<threat_model>` block of all four plans: 40 rows, every one with disposition `mitigate`. Every `test_*` function a row names is defined under `tests/`. The remaining unmatched names are test module names (`test_demo5_*`, `test_v67_consumption_record`, `test_demo1b_consumption_record`, `test_suite_shard_partition`), and each of those files exists. The rows that name no test (T-75-14, T-75-29, T-1-11, T-1-28) name a command with its assertion: a `git diff --quiet` frozen check, `ls | grep -c "^demo5_"` printing 0, or the `interp_exit=0` verify on `hayes_verify.__file__`. I re-ran the T-75-14/T-75-29 command myself (exit 0, count 0). All the named test modules ran in the passing run above.

One disclosure. T-75-31's Mitigation Plan names `tests/test_v67_outcome_record.py` in Run B. Under the developer's ruling R75-01b ("Drop it from verify sets"), recorded verbatim in the committed 75-01-SUMMARY.md, that file was left out of every Phase 75 verify run. The rest of T-75-31's mitigation ran and passed: the two consumption-record sweeps and `test_the_v67_records_are_byte_unchanged`. 75-01-SUMMARY.md deviation 2 also discloses a single hash-only read of the local v6.7 store, made before the ruling.

### Requirements Coverage

| Requirement | Source Plan | Status | Evidence |
|-------------|-------------|--------|----------|
| D5DIS-01 | 75-01 (`requirements: [D5DIS-01]`) | SATISFIED | Truth 1 |
| D5SEM-01 | 75-02 (`requirements: [D5SEM-01]`) | SATISFIED | Truth 2. The draft is labelled as an agent draft, not a ruling. |
| D5SEM-02 | 75-03, 75-04 (`requirements: [D5SEM-02]`) | SATISFIED | Truth 3 |

REQUIREMENTS.md maps exactly these three IDs to Phase 75, so none is orphaned. The only change 61a0a4fec4 made to REQUIREMENTS.md was ticking these three boxes and setting their three traceability rows to Complete. D5SEM-03 stays unticked.

### Anti-Patterns Found

None. The `PLACEHOLDER` hits in `tests/test_demo5_disclosure_record.py` are the domain label "supplied placeholder", not debt markers. The phase files contain no TBD, FIXME or XXX.

### Human Verification Required

None added by this verification. The phase's own human gate is the developer's semantics sitting, and its record is committed. Note on its limits: the Source paragraph attests that the orchestrator asked the questions through its own AskUserQuestion. That attestation can be checked against the record's rules, as done above, but this verifier cannot replay it from the session itself.

### Gaps Summary

None. The disclosure record, the draft table with its completeness test, and the developer's sitting-1 ruling all exist, are byte-stable and are enforced by passing named tests. The ruling covers all 68 rows and 8 exclusions, nothing remains unruled, and no renderer, `src`, schema or docs change was committed in the phase.

---

_Verified: 2026-12-06_
_Verifier: Claude (gsd-verifier)_
