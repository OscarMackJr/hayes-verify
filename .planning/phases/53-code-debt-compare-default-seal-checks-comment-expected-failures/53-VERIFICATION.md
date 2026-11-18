---
phase: 53-code-debt-compare-default-seal-checks-comment-expected-failures
verified: 2026-11-17T21:45:00Z
status: human_needed
score: "5/5 success criteria supported by evidence; 3/5 (SC1, SC2, SC5) hold by their own terms; SC3 and SC4 each hold except one clause settled by a developer ruling (SC3 'that one comment line' widened by R53-03 'Fix it too, line-neutral (Recommended)'; SC4 'recorded equal' NOT met, settled by 'Disclose and continue')"
overrides_applied: 0
human_verification:
  - test: "SC4 EMS bracket -- acknowledge at the Phase 55 gate that the records differ"
    expected: "The developer's ruling 'Disclose and continue' (53-EMS-RECORD.md, committed alone at 37d86385cf) stands; Record 1 c04763d97e6356fc0143b713e70e3ca680044115 and Record 2 7ffec8e19e53750a42970051d2459ac3c1a61438 are NOT equal (branch and 118 count are equal); the difference is carried to Phase 55. No agent may treat SC4's equality clause as met."
    why_human: "SC4's 'recorded equal before and after' was not met by equality; it is settled only by a developer ruling, which an agent may not supply or extend."
  - test: "Shard-3 run 3 (the run 53-08 uses) is not bracketed by any EMS record"
    expected: "The developer confirms whether the absence of an EMS record after run 3 is acceptable under 'Disclose and continue' and the run-2 ruling ('Stop; rule a 3rd run (Recommended)', whose option text named 'EMS HEAD stays still' as a start condition). 53-XF-RECORD.md discloses it: 'Shard-3 run 3 was taken after Record 2; no EMS record brackets it.' The only precondition on record is the developer's message 'go   no helper'."
    why_human: "The 'Disclose and continue' question named the Record 1 / Record 2 difference only; runs 2 and 3 happened after Record 2. A ruling covers only what its question named, so whether it also covers the unbracketed run 3 is the developer's call, not the verifier's."
---

# Phase 53: Code Debt -- Compare Default, Seal Checks, Comment & Expected Failures -- Verification Report

**Phase Goal:** The carried code warnings are fixed as ruled and the 13 expected failing ids are settled (WR1/Q9, WR2/Q10, WR4/Q12, Q19; sub-forks D53-01..06, R53-01..08).
**Verified:** 2026-11-17
**Status:** human_needed
**Re-verification:** No -- initial verification (no prior 53-VERIFICATION.md)
**Range:** P0 `0b2b9d636da6d9a042c8c7daef7568b1caf4c7dd` .. HEAD `91a02ba0011faeef9f1f1e00936485bc374e63d9` (23 commits)

## Goal Achievement

### Observable Truths (ROADMAP Phase 53 SC1-SC5)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | `compare` defaults `expected_failed` to `V61_EXPECTED_FAILED_IDS`; the D40-07 test still exists and passes, changed only as Q9 names; the removed-tests check passes | VERIFIED | `scripts/suite_shard_tools.py:244` `def compare(baseline_text, shard_texts, expected_failed=V61_EXPECTED_FAILED_IDS)` (was `KNOWN_FAILED_IDS` at P0). Constant moved from :270 to :58; the diff's removed block (:270-:328 at P0) and added block (:58-:116) are line-identical (pure move). `tests/test_suite_shard_partition.py` is byte-unchanged P0..HEAD (`git diff --quiet` exit 0), so `test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id` (:419) is unchanged; it passed in my run. The removed-tests check lives in `tests/test_suite_shard_completeness.py::test_the_opening_commit_is_in_history_and_holds_the_watched_trees` (:722-:734 is inside it); passed. New `test_the_compare_default_is_the_v61_expected_ids` (R53-02) asserts identity (`is`); passed. |
| 2 | Both seal checks remain in `src/`; two named in-memory tests each disarm one and show the other still refuses; no helper lifted unless ruled; crash-matrix lists pass | VERIFIED | `git diff --name-only P0 HEAD -- src schemas` is empty. `TERMINAL_PACKAGE_CONTENT_MISMATCH` still at `src/hayes_verify/run_service_terminal.py:213,:228,:640` (via `_package_content_ok` :591, looked up through `globals()`); digest clause `record.get("package_sha256") == chain.sha256_hex(package)` still in `_sealed_consistent` (`run_service_entry.py:1014-1034`). Tests `test_the_entry_digest_check_refuses_alone_with_the_content_check_disarmed` and `test_the_content_check_refuses_alone_with_the_entry_digest_check_disarmed` (170c28c333) each have 4 legs: armed refuses (exit 33), one disarmed still refuses, both disarmed seals (exit 0, proving no third check), restored refuses. Both passed in my run. D53-06 "Tests only first" -- no helper lifted; `tests/test_run_service_crash_matrix.py` passed (see spot-checks). |
| 3 | `tests/v61_closing_packet.py` no longer says "HTST-04 and HGATE-* are open", line count unchanged, diff vs P0 is that one comment line and nothing else | VERIFIED with a ruled widening | `grep -c "HTST-04 and HGATE-\* are open"` = 0; line count 2309 at P0 and HEAD; `git diff --numstat` = `2 2`. The diff is TWO comment lines (:690 and :725), not one. The second line (:725, "HTST-04 is open") was added by the developer's ruling R53-03, selected verbatim "Fix it too, line-neutral (Recommended)" (53-RULINGS-PLAN.md, asked before planning by the orchestrator's own AskUserQuestion). Both changed lines are `#` comments; no code or assertion changed. SC3's "that one comment line and nothing else" is therefore not met by its literal terms; the extra line is a developer-ruled scope widening, not an agent choice. `tests/v61_closing_gate.py` byte-unchanged. |
| 4 | A written record names each of the 13 ids with cause or re-ruling under the ruled sub-fork; the resulting set is the developer's verbatim ruling; `../ems` HEAD and status recorded equal before and after | PARTIAL -- equality clause NOT met; settled by developer ruling | `53-XF-RECORD.md` has 13 rows, each with node id, diagnosis line in 50-XF-DIAGNOSIS.md, D53-0N ruling and verbatim option, disposition and evidence; `53-XF-CHECK.py.txt` X1 `rows=13`, X2/X3 rulings and causes checked, X4 `v62=9`, `PROBLEMS 0` (my run). Resulting set = the nine; developer's verbatim ruling R53-08 "Confirm the nine"; equals `V62_EXPECTED_FAILED_IDS` (`suite_shard_tools.py:118`), pinned by `test_the_v62_expected_ids_are_the_nine_ruled_under_d53` (passed). **EMS: Record 1 `c04763d97e6356fc0143b713e70e3ca680044115` and Record 2 `7ffec8e19e53750a42970051d2459ac3c1a61438` are NOT equal** (branch `feature/ems-aa3-archive-applicability-authority` and count `118` equal). SC4's "recorded equal" was not met. The developer ruled "Disclose and continue" (37d86385cf, committed alone, +16/-0, question/options/selection verbatim, provenance stated). This is a developer-settled difference, not a pass by equality. Additionally, Record 2 was taken after shard-3 run 1 (repo HEAD 6e471cd1a6); runs 2 and 3 came later and no EMS record brackets run 3 (disclosed in 53-XF-RECORD.md section EMS bracket). |
| 5 | Every edited path is on its plan's permitted list; any added test is listed in `tests/suite_shards.json`; the shard partition test passes | VERIFIED | Code commits vs `## Permitted paths (v6.2 dispatch rule)`: 87aa78539b, 649f62ac0c -> `scripts/suite_shard_tools.py`, `tests/test_suite_shard_six_tools.py` (53-02 list); 170c28c333 -> `tests/test_run_service_resume.py` (53-03); a25cadc197 -> `tests/v61_closing_packet.py` (53-04); 2b8eca1f0d -> `tests/test_governance_coverage_phase_fourteen_checkpoint.py` (53-05, the :1589 one-line edit is named by the plan); 7a5671a976 -> `tests/test_demo0_terminal_determinism.py` line 33 + `53-TIMEOUT-MEASURE.md` (53-06). Records-only commits touch only their plan's named `.planning` files. All 5 added tests sit in files already listed in `tests/suite_shards.json` (shard-2, shard-4, shard-6); manifest unchanged (XF-CHECK X8, X9 `added=5`). `tests/test_suite_shard_partition.py`: 11 passed. |

**Score:** 5/5 SCs supported by evidence. 3/5 hold by their own terms (SC1, SC2, SC5). SC3 holds except its "one comment line" clause, widened by developer ruling R53-03. SC4 holds except its "recorded equal" clause, which was NOT met and is settled by the developer's "Disclose and continue".

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `scripts/suite_shard_tools.py` | compare default V61; `V62_EXPECTED_FAILED_IDS` one name (R53-05) | VERIFIED | :58 V61 (moved, content identical), :118 `V62 = V61[:7] + V61[11:]`, :244 default; no `V62_FIXED_IDS` |
| `tests/test_suite_shard_six_tools.py` | two new tests | VERIFIED | both defined, both pass |
| `tests/test_run_service_resume.py` | two WR2 tests | VERIFIED | both defined, both pass; digest-clause copy derived from src text via AST, asserts the clause occurs exactly once |
| `tests/v61_closing_packet.py` | comment rewrite, line-neutral | VERIFIED | 2 comment lines (R53-03), 2309 lines |
| `tests/test_governance_coverage_phase_fourteen_checkpoint.py` | exact pin + in-memory RED/GREEN | VERIFIED | `_FENCED_EXAMPLE_HEADINGS` (2 entries), :1589 `assert offenders == list(_FENCED_EXAMPLE_HEADINGS)`, 4 RED variants; `14-14-SUMMARY.md` byte-unchanged |
| `tests/test_demo0_terminal_determinism.py` | :33 timeout set to measured T | VERIFIED | `_SUMMARY_BUILD_TIMEOUT = 780`; S = 517.50, 1.5 x S = 776.25, ceil to 780 (53-TIMEOUT-MEASURE.md) |
| `53-EMS-RECORD.md` | Record 1, Record 2, ruling | VERIFIED (contents show inequality) | both records verbatim; ruling verbatim with provenance |
| `53-SHARD3-MEASURE.md` | shard-3 re-measure | VERIFIED | runs 1-3, two verbatim developer rulings, standby log, numbering-error disclosure |
| `53-XF-RECORD.md`, `53-XF-CHECK.py.txt` | 13-id record + check | VERIFIED | PROBLEMS 0, SELF-TEST 7/7 (my runs) |
| `53-TIMEOUT-MEASURE.md`, `53-BUILD-TIMING.py.txt` | timed build | VERIFIED | `BUILD seconds=517.50 rc=0`, `TIMEOUT 780`, node run `2 passed in 1244.12s` |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| `compare` | `V61_EXPECTED_FAILED_IDS` | default argument | WIRED | identity asserted by the new test |
| `V62_EXPECTED_FAILED_IDS` | `union_problems` / `measure-record` / `union-check` | (not wired, by ruling) | NOT WIRED -- RULED | R53-01 "Wire it in Phase 55 (Recommended)"; hazard sites :459, :597, :702, :787/:789, :896 recorded in 53-XF-RECORD.md; the absent-four leg of `test_the_v62_expected_ids_are_the_nine_ruled_under_d53` proves the consequence. Not a Phase 53 gap. |
| WR2 tests | `entry._sealed_consistent`, `terminal._package_content_ok` | monkeypatch on `globals()`-looked-up names | WIRED | both src call sites use `globals()[...]` lookup, so the disarm reaches the live path; leg (3) sealing proves it |
| 53-08 record | shard-3 run 3 | X6 | WIRED | X6 reads run 3; run-3 output file sha256 `4e1cd483...` recomputed equal to the record; final line, FAILED ids and call durations match |

### Data-Flow Trace (Level 4)

Not applicable (no rendering artifacts; test and tooling code).

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| XF check at HEAD | `./.venv/Scripts/python.exe .planning/phases/53-.../53-XF-CHECK.py.txt --base 0b2b9d63... --end HEAD` | exit 0; X1 rows=13 .. X12; `X7 EMS differ, ruled: "Disclose and continue"`; `DRIFT 134`; `PROBLEMS 0` | PASS |
| XF check self-test | same with `--self-test` | m1..m7 caught; `SELF-TEST 7/7`, exit 0 (note: `--self-test` alone without `--base/--end` prints usage and exit 2) | PASS |
| Phase 53 targeted tests | `./.venv/Scripts/python.exe -m pytest -q` on the 2 six_tools tests, 2 resume WR2 tests, 2 fourteen-checkpoint tests (#8 and its pin test), #9 mutation harness, the completeness removed-tests test, and `tests/test_suite_shard_partition.py` | `19 passed in 25.33s`, exit 0 | PASS |
| Crash-matrix lists | `./.venv/Scripts/python.exe -m pytest -q tests/test_run_service_crash_matrix.py` | `696 passed in 278.19s (0:04:38)`, exit 0 | PASS |
| v6.1 packet + line-length gate | `./.venv/Scripts/python.exe -m pytest -q tests/test_v61_closing_packet.py tests/test_lint_line_length_regression.py` | `49 passed in 274.75s (0:04:34)` (both files together), exit 0 | PASS |
| Lint of edited files | `./.venv/Scripts/python.exe -m ruff check` on the 6 edited code files (no `--fix`) | `All checks passed!` | PASS |
| #10/#11 under the new timeout | not run (20+ minutes; forbidden by the dispatch) | evidence from records only: 53-TIMEOUT-MEASURE `2 passed in 1244.12s`; run-3 output file re-hashed equal, both PASSED | SKIP (record evidence verified) |

### Probe Execution

The phase's probe is `53-XF-CHECK.py.txt` (declared by 53-08). Run by me, not taken from SUMMARY: `PROBLEMS 0` and `SELF-TEST 7/7` (above). No `scripts/*/tests/probe-*.sh` applies.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|------------|-------------|--------|----------|
| KWR-01 | 53-02 | compare defaults to V61; D40-07 test kept | SATISFIED | SC1 evidence |
| KWR-02 | 53-03 | both seal checks kept, two in-memory tests, src sub-fork | SATISFIED | SC2 evidence; D53-06 "Tests only first", no src change |
| KWR-04 | 53-04 | :690 comment rewritten in place, line count unchanged, no code/assertion change | SATISFIED | 2309 lines; comment-only; :725 also by R53-03 |
| KXF-01 | 53-01, 53-02, 53-05..08 | each of 13 diagnosed or re-ruled; set ruled by developer | SATISFIED (with SC4 EMS clause developer-settled) | 53-XF-RECORD.md, R53-08 "Confirm the nine" |

No orphaned requirement: REQUIREMENTS.md maps exactly KWR-01, KWR-02, KWR-04, KXF-01 to Phase 53, and all four were ticked in the tracking commit 91a02ba001 with derivations that match the commits above.

### Threat-model audit (CLAUDE.md rule)

Scripted every-row audit of the last `<threat_model>` block in each of the 8 PLANs: 72 `T-53-*` rows; every disposition is `mitigate` or `accept`; every `test_*` name in a mitigation cell resolves to an existing test function or test module. 0 real problems (the script's 8 raw flags were all module names that exist: `test_lint_line_length_regression`, `test_demo3_debt_suite_measurement`, `test_demo1b_consumption_record`, `test_v61_closing_packet`, `test_governance_gate_mutation_kills`).

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| (phase diff) | -- | TBD / FIXME / XXX / TODO added | none found | -- |
| `tests/test_governance_coverage_phase_fourteen_checkpoint.py` | ~1743-1747 | two consecutive comment headers for the same block (`# D53-03 (53-CONTEXT.md): ...` then `# D53-03 "Fix the mask test ..."`) | Info | cosmetic |
| `tests/test_demo0_terminal_determinism.py` | 33 | timeout headroom: run 3 `560.42s call` for the two-build test against T = 780 (72%); 53-06's own sample (517.50 s) was 55% slower than Phase 50's 333.37 s | Warning (not a gap) | a slower machine state in Phase 55's governed suite could time #11 out again |
| `53-VALIDATION.md` | 4-6 | frontmatter reads `status: draft`, `nyquist_compliant: true`, `wave_0_complete: false` (the kind of contradiction Phase 54 SC3 targets for phases 48-51) | Info | outside Phase 53 SCs; may be worth noting for Phase 54 or 55 |
| `tests/suite_shards.json` | shard-3 `collected` | manifest records 1151 for shard-3; run 3 collected 1192 (4 + 1188). Phase 53 added no test to shard-3 files, so the drift predates the phase | Info | per-shard counts are rewritten only by Phase 55's `measure-record --write-manifest` (53-XF-RECORD section Collected counts) |

### Disclosures checked (orchestrator errors and deviations)

- Three shard-3 runs, each step by a verbatim developer ruling in 53-SHARD3-MEASURE.md: "Re-run shard-3 once" (1281e57c58, +17/-0, alone) and "Stop; rule a 3rd run (Recommended)" (154bbb3fb7, +19/-0, alone), each with question, options, selection and provenance. Run 2 recorded as invalidated with the Kernel-Power log; run 1's 30 s standby disclosed. 53-08 uses run 3: XF-CHECK X6 reads `4 failed, 1188 passed in 2000.29s (0:33:20)`, and the run-3 output file in the session scratchpad re-hashes to the recorded `4e1cd48368ef...ab5`.
- Hand-completed hash: 4c88c05d41 replaces Record 2's repository HEAD `6e471cd1a64aa2d0...` (not a real object) with `6e471cd1a6a242109df493851b6d10c685bc0de9` (resolves to a commit). Every full hash cited in the EMS and shard-3 records resolves (`git cat-file -t` = commit).
- Swapped #10/#11 labels: disclosed additively at 0db7ee4b37 (+13/-0); ruling sections left as asked. 53-XF-RECORD.md uses V61 order correctly (row 11 = `two_seeded`, "run 1 failed it").
- 53-XF-RECORD.md corrects the plan's draft sentence that the nine were "not put to the developer as a separate list" (R53-08 "Confirm the nine").
- Evidence limits stated in the record and confirmed: #2, #3, #7, #12, #13 (shards 2, 5, 6) and #8/#9 (shard-4) were not re-run in any governed shard in Phase 53; #8 and #9 passed in my targeted run.

### Human Verification Required

1. **SC4 EMS bracket.** The records are not equal (Record 1 `c04763d97e...`, Record 2 `7ffec8e19e...`). The developer ruled "Disclose and continue"; this verification records a developer-settled difference, not equality. Carry to the Phase 55 gate.
2. **Run 3 is not bracketed by an EMS record.** Record 2 precedes runs 2 and 3. The "Disclose and continue" question named only the Record 1 / Record 2 difference. Whether that ruling, or the run-2 ruling with the developer's "go   no helper", also covers the unbracketed run 3 is for the developer to decide.

### Gaps Summary

No blocking gap. All four requirements have code or record evidence I reproduced: no src/ or schemas/ change, all new tests pass, XF-CHECK PROBLEMS 0 / SELF-TEST 7/7, permitted paths respected, threat rows clean. The status is `human_needed`, not `passed`, because two SC clauses are settled by developer rulings rather than met by their own terms. SC4's EMS equality was not met and stands only on "Disclose and continue". SC3's single-line diff became two comment lines under R53-03. One further disclosure needs the developer's decision: no EMS record brackets run 3.

---

_Verified: 2026-11-17_
_Verifier: Claude (gsd-verifier)_
