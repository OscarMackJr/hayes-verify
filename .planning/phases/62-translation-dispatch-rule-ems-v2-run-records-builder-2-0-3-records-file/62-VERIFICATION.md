---
phase: 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
verified: 2026-11-23T00:00:00Z
status: passed
score: 5/5 must-haves verified (ROADMAP SC1-SC5, as amended by D62-01 and D62-03)
overrides_applied: 0
verified_at_head: 5ffe16dfea719e9cac2a154af854d2dda10a94c9
---

# Phase 62: Translation -- Dispatch Rule, ems_v2_run_records Builder & 2.0.3 Records File Verification Report

**Phase Goal (ROADMAP.md:2824-2847):** The v6.4 reader's decisions reach the run service's input in the form the run
service already accepts. `.planning/v6.5-DISPATCH-RULE.md` records the Q2/Q7 seam, and a committed check holds every
v6.5 plan to it. A WREG-01 baseline is measured before the first edit. A new pure module
`src/hayes_verify/ems_v2_run_records.py` turns the decisions for the 21 `APPROVED_CONTROL_IDS` into the closed 8-key
record, citing 1544dc1, the v2 path and blob `e8637ed0aa`. Its output replaces
`docs/run_service/PINNED_APPLICABILITY_RECORDS.json` -- **amended by D62-03 to "staged in 62, installed in 63"**.

**Verified:** 2026-11-23, at HEAD 5ffe16dfea
**Status:** passed
**Re-verification:** No -- initial verification (no earlier 62-VERIFICATION.md)

## Ruled amendments applied (not scored as gaps; each checked as recorded)

| Ruling | Effect | Where recorded (checked) |
| ------ | ------ | ------------------------ |
| D62-01 "EMS_AUTHORITY (Recommended)" | WBLD-01 stamp reads the existing `EMS_AUTHORITY` stamp | 62-CONTEXT.md § Stamp; 62-DISCUSSION-LOG.md § Stamp (verbatim); `.planning/v6.5-DISPATCH-RULE.md:87-115` quotes the block and states the amendment |
| D62-03 "Stage in 62, swap in 63 (Recommended)" | Goal's last sentence, SC3 and WREC-01 read "staged in 62, installed in 63": verify `docs/ems_v2/ems_v2_run_records_2_0_3.json`; `PINNED_APPLICABILITY_RECORDS.json` untouched | Same three places; dispatch rule `:115` names the staged path |
| D62-02 "Rule now; non-APPLICABLE refuses (Recommended)" | SC2 mapping: APPLICABLE -> RESOLVED_APPLICABLE, anything else refuses the whole build | 62-DISCUSSION-LOG.md § Mapping: question, three options and selection verbatim, asked by the orchestrator's own AskUserQuestion, no subagent relayed |
| R62-B1 "Accept as reference (Recommended)" | The three demo0 nodes red at baseline (run C, live EMS clone) stay as reference | 62-02-SUMMARY.md:85-90 (commit 702cd81c61), covers exactly those three nodes |

ROADMAP.md and REQUIREMENTS.md text were deliberately not edited (D62-03 routes the amendments through the dispatch
rule). **WREC-01 must not be ticked after Phase 62**: its "replaces" half is Phase 63 work.

## Goal Achievement

### Observable Truths

| # | Truth (ROADMAP SC) | Status | Evidence |
| - | ------------------ | ------ | -------- |
| 1 | SC1 (WGOV-01): the dispatch rule states the seam; a committed check asserts every v6.5 plan has a permitted-paths section whose existing paths lie in the seam; the WREG-01 baseline is committed before the first source edit | VERIFIED | `.planning/v6.5-DISPATCH-RULE.md` exists ("applies to milestone v6.5 only", :7). Verifier ran `62-DISPATCH-CHECK.py.txt --end HEAD`: `PLANS 8`, `PROBLEMS 0`, exit 0 (all 8 plans incl. gap plans 62-06..08 checked). `--self-test`: `COVERAGE OK sub-rules=69 mutated=68 unreachable=1`, `SELF-TEST 89/89`, exit 0. Commit order from `git log --reverse f46c390cc9..HEAD`: baseline 22583c655c (62-WREG-BASELINE-RUN.txt) precedes the first non-.planning edit adcb1c1c74 (feat 62-03); the check's D8 order rule enforces this and passes. |
| 2 | SC2: mapping and stamp given by the developer at a blocking checkpoint, verbatim, not agent-chosen; a test asserts no non-APPLICABLE decision yields RESOLVED_APPLICABLE | VERIFIED | Rulings D62-01/D62-02 verbatim in 62-DISCUSSION-LOG.md (see table above). Enforcing tests PASSED: `tests/test_ems_v2_run_records.py::test_a_non_applicable_decision_never_yields_resolved_applicable`, `::test_the_non_applicable_refusal_is_load_bearing`, `::test_every_record_is_resolved_applicable`, `::test_every_record_is_stamped_and_cites_the_2_0_3_authority`. Code: `ems_v2_run_records.py` `_non_applicable_problems` refuses any `result != "APPLICABLE"`; `translate` raises before building any record. Verifier probe (fail-closed): results `NOT_APPLICABLE`, `APPLICABILITY_UNRESOLVED`, `applicable`, `""`, `UNKNOWN` all refused naming the control; a duplicated decision whose twin is NOT_APPLICABLE refused ("more than one decision"); with `_non_applicable_problems` disarmed in memory the builder emits RESOLVED_APPLICABLE for NOT_APPLICABLE and the enforcing test goes RED (`Failed`), GREEN again after restore. |
| 3 | SC3 (amended by D62-03): a test re-derives the staged file byte-for-byte from the vendored copy and the classification record; 21 records, ids == `APPROVED_CONTROL_IDS`, uniformly stamped, each citing 1544dc1 / v2 path / e8637ed0aa | VERIFIED | `sha256sum docs/ems_v2/ems_v2_run_records_2_0_3.json` = `f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6` (matches). File tracked, committed once (adcb1c1c74), unchanged since, clean in the worktree. PASSED: `::test_the_staged_records_equal_a_fresh_derivation` (fresh `build_records_bytes(load_inputs(REPO_ROOT), APPROVED_CONTROL_IDS) == staged`; `load_inputs` reads the vendored authority, sidecar, Phase 60 classification record and schema), `::test_the_staged_digest_check_is_load_bearing`, `::test_the_records_cover_exactly_the_approved_controls` (len 21, order == `APPROVED_CONTROL_IDS`), `::test_every_record_is_stamped_and_cites_the_2_0_3_authority`, `::test_the_citation_check_is_load_bearing`, `::test_gate_one_accepts_every_record` (byte-pinned Gate 1 predicates), `::test_the_serialiser_equals_the_run_service_form`. Verifier probe: TEST_ONLY_SEAM stamp on one record caught by `_citation_problems`; deleting one record turns the ids test RED. Installation over `PINNED_APPLICABILITY_RECORDS.json` is Phase 63 by ruling: `git diff --quiet f46c390cc9 HEAD -- docs/run_service/PINNED_APPLICABILITY_RECORDS.json ...` exit 0. |
| 4 | SC4: builder is pure bytes-in -- no git, subprocess or environment access -- proven by an import and name check with a load-bearing leg | VERIFIED | PASSED in `tests/test_ems_v2_run_records_purity.py`: `test_the_builder_import_closure_is_allowlisted` + `test_the_builder_import_allowlist_is_load_bearing`; `test_the_builder_names_no_environment_process_or_network_access` + `test_the_builder_environment_name_check_is_load_bearing`; `test_the_builder_passes_the_crash_matrix_sweeps` + `test_the_builder_sweeps_see_a_planted_violator`; `test_the_builder_stays_within_its_scope_allowlist` + `test_the_scope_allowlist_is_load_bearing` + 5x `test_each_round2_plant_is_refused[...]`; `test_no_other_src_module_names_the_builder` + `test_the_builder_name_walk_is_load_bearing`. Code read: imports are `json`, `collections.abc`, `pathlib`, `typing` and the reader only; only `write_staged` touches the filesystem (temp + `Path.replace`). Verifier probe (planted, outside the repo): `import subprocess`, `import os`, `import hayes_verify.run_service_chain`, `__import__('subprocess')` each reported by `builder_allowlist_problems`; `environ` in writer, `Path.os.environ`, `'getenv'` string, `check_output` attribute each reported by `environment_reach` and/or `_scope_problems`; a `.git/HEAD` read in `translate` reported by `_scope_problems`; ENV_NAMES and FIRST_PARTY_ALLOWED disarm/restore legs flip as required. Probe result `PROBE 26/26`. |
| 5 | SC5 / WREG-01 (measured here; verified in Phase 64): `git diff --quiet` over the 45 byte-pinned files, demo1a/demo1b, approved profile, `.gitignore`; any outcome change put to the developer | VERIFIED | Verifier ran `git diff --quiet f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c HEAD -- <WREG_PINNED per 62-01 § Common>` exit 0, and worktree form exit 0; `git ls-files` over the seven globs/paths = 45. D62-03 untouched set (`PINNED_APPLICABILITY_RECORDS.json`, `run_service_entry.py`, `run_service_request.py`, `tests/test_run_service_applicability_pin.py`, `ems_v2_decision_reader.py`) diff-quiet committed and worktree. Whole non-.planning diff since base is exactly: A staged JSON, A builder, A two test files, M `tests/suite_shards.json` (two sorted row inserts, R62-01), M one assertion line in `tests/test_ems_v2_decision_reader_purity.py` (R62-02 exact-list widening). 62-WREG-RESULT.md: `CHANGES 0`, run N 22 passed; 62-WREG-RULINGS.md: no outcome change; the 3 baseline reds unchanged under R62-B1. |

**Score:** 5/5 truths verified

### Coverage after the WREG-01 phase-end run (stated explicitly)

The 62-05 phase-end comparison (a286042bd9, runs A/B/C/N, `CHANGES 0`) predates the gap plans. After it:

- **62-07** changed the builder itself (a459dfb9cc: `write_staged` now writes a `.tmp` sibling and `Path.replace`s it)
  and both new test files (a459dfb9cc, 62e3cdd89e).
- **62-08** changed `tests/test_ems_v2_run_records_purity.py` only (a7148bd5d6).
- **62-06** changed only `62-DISPATCH-CHECK.py.txt` (1d8d508c3e).

These changes are covered by: the POST_BUILDER runs in 62-07-SUMMARY.md (P1 `545 passed`, P2 `11 passed`, NEW_RED 0
vs the 3373-node baseline) and 62-08-SUMMARY.md (P1 `545 passed`, P2 `11 passed`, NEW_RED 0); and this verifier's own
run of the three ems_v2 files at HEAD: `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock
tests/test_ems_v2_run_records.py tests/test_ems_v2_run_records_purity.py tests/test_ems_v2_decision_reader_purity.py`
-> `49 passed`, PYTEST_EXIT=0. Runs A and C were not repeated after 62-07; the builder is named by no other `src`
module (`test_no_other_src_module_names_the_builder` PASSED) and the staged bytes did not change, so only tests that
import the builder or walk the tree could move, and POST_BUILDER includes the tree walkers (demo0 discovery, crash
matrix tracked/swept src). The full suite runs once in Phase 64 (Q12).

### Required Artifacts

| Artifact | Expected | Status | Details |
| -------- | -------- | ------ | ------- |
| `.planning/v6.5-DISPATCH-RULE.md` | seam, R62-01..03, D62-01/D62-03 amendments | VERIFIED | Checked by D1 of the dispatch check (PROBLEMS 0) |
| `62-DISPATCH-CHECK.py.txt` | D1-D9 with `--end`, `--self-test` | VERIFIED | Run by verifier: PROBLEMS 0; SELF-TEST 89/89 |
| `62-WREG-BASELINE-RUN.txt` | baseline before first source edit | VERIFIED | Committed 22583c655c, before adcb1c1c74 |
| `src/hayes_verify/ems_v2_run_records.py` | pure builder, 198 lines | VERIFIED | Substantive; consumed by its tests; deliberately wired into no src module until Phase 63 (D62-03, gate test enforces) |
| `docs/ems_v2/ems_v2_run_records_2_0_3.json` | staged 2.0.3 records | VERIFIED | sha256 f1570977...7ccc6, 21 records |
| `tests/test_ems_v2_run_records.py` | SC2/SC3 tests | VERIFIED | 18 passed |
| `tests/test_ems_v2_run_records_purity.py` | SC4 tests | VERIFIED | 19 passed |
| `tests/suite_shards.json` | two rows, R62-01 | VERIFIED | `git diff` shows only two sorted inserted lines |

### Key Link Verification

| From | To | Via | Status |
| ---- | -- | --- | ------ |
| builder | reader | `read_decisions`, `parse_inputs`, `load_inputs` import | WIRED |
| builder | byte-pinned Gate 1 | `test_gate_one_accepts_every_record` calls the evaluator predicates on every staged record | WIRED |
| staged file | run-service byte form | `canonical_bytes == chain.record_bytes == request.canonical_text` | WIRED |
| staged file | `PINNED_APPLICABILITY_RECORDS.json` | Phase 63 install (D62-03) | NOT WIRED BY RULING (deferred to Phase 63) |

### Data-Flow Trace (Level 4)

| Artifact | Data | Source | Real data | Status |
| -------- | ---- | ------ | --------- | ------ |
| staged JSON | 21 records | reader over vendored 2.0.3 copy + Phase 60 record, re-derived in test | yes (18 ALWAYS / 3 RULE_PUBLISHED; copied fields match control entries) | FLOWING |

### Behavioral Spot-Checks / Probes

| Behavior | Command | Result | Status |
| -------- | ------- | ------ | ------ |
| Dispatch check | `62-DISPATCH-CHECK.py.txt --end HEAD` | PLANS 8, PROBLEMS 0, exit 0 | PASS |
| Dispatch self-test | `--self-test` | SELF-TEST 89/89, exit 0 | PASS |
| Three ems_v2 test files | pytest (above) | 49 passed, exit 0 | PASS |
| In-memory refusal/purity probes | `probe_p62.py` (scratchpad, outside repo) | PROBE 26/26, exit 0 | PASS |
| Staged digest | `sha256sum` | f1570977...7ccc6 | PASS |
| Worktree unchanged by verification | `git status --porcelain \| wc -l` | 268 (= N0) | PASS |

### Requirements Coverage

| Requirement | Description | Status | Evidence |
| ----------- | ----------- | ------ | -------- |
| WGOV-01 | dispatch rule + committed check + baseline first | SATISFIED | SC1 |
| WBLD-01 (amended D62-01) | pure builder, 21 controls, 8-key record, EMS_AUTHORITY stamp, 2.0.3 citation | SATISFIED | SC2, SC3, SC4 |
| WREC-01 (amended D62-03) | staged in 62 (satisfied), installed in 63 (not yet) | PARTIAL BY RULING -- do not tick after 62 | SC3; install deferred to Phase 63 |
| WREG-01 | measured in 62 (CHANGES 0), verified in Phase 64 | MEASURED | SC5 |

### Anti-Patterns Found

None blocking. No TBD/FIXME/XXX/TODO/HACK in the three phase source/test files.

### Disclosed, not gaps (each ruled by the developer)

- Carried review debt (62-REVIEW-RULINGS.md "Carried debt", for Phase 63): CR62-IN-01..07 (R62E-01), CR62R2-IN-01..04
  (R62E-02), CR62R3-WR-01..03 and CR62R3-IN-01 (R62E-03, "Carry R3, verify now (Recommended)"). CR62R3-WR-01 (match
  class patterns) is real in the sense the verifier's probe shows: a `case Path(home=h)` plant is flagged only through
  unrelated names (`x`, `h`), not by `home`. The real builder contains none of these constructs.
- CR62R2-IN-02: a write that fails partway leaves `docs/ems_v2/ems_v2_run_records_2_0_3.json.tmp` behind (also stated
  in 62-07-SUMMARY.md). The staged file itself stays intact (`test_an_interrupted_write_keeps_an_existing_staged_file`).
- The 3 demo0 nodes red at baseline (run C, live EMS clone) are reference under R62-B1, unchanged at phase end.
- The dispatch self-test reports `unreachable=1` of 69 sub-rules, with `COVERAGE OK`. The check treats this as by
  design, not as a failure.

### Human Verification Required

None. The SC2 human checkpoint was performed by the developer and recorded verbatim (D62-01/D62-02). No visual or
external-service behaviour is in scope.

### Gaps Summary

No gaps. All five success criteria, as amended by the ruled D62-01 and D62-03, hold in the code and records at
5ffe16dfea. The Phase 63 install over `PINNED_APPLICABILITY_RECORDS.json` and the WREG-01 final verification (Phase 64)
are scheduled work, not Phase 62 gaps.

---

_Verified: 2026-11-23_
_Verifier: Claude (gsd-verifier)_
