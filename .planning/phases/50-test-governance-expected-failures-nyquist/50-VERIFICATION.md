---
phase: 50-test-governance-expected-failures-nyquist
verified: 2026-11-07T03:09:11Z
head_at_verification: 50e3c6f400
status: gaps_found
score: 3/5 roadmap success criteria verified (1 failed, 1 uncertain)
overrides_applied: 0
gaps:
  - truth: "SC2 / HTST-04: the remaining DEBT_ALL test-governance items are each fixed with a named test or recorded (R5-IN42-02, fixed under R50-03 and gap-closed for CR50-C1 under R50-14)"
    status: failed
    reason: >-
      The R50-03 scope resolution added to rule (c) of the record-mutation gate in 50-05 still fails
      open at HEAD for shapes the P0 rule caught. 50-REVIEW-R2.md (committed at 50e3c6f400, after the
      phase's last SUMMARY) raises CR50R2-C1 (a lambda inside a default or decorator resolves into the
      decorated function) and CR50R2-C2 (a PEP 695 type-parameter bound is judged inside the function).
      The verifier reproduced both in memory at HEAD: rule (c) returns [] for each plant armed, and
      with NAMESPACE_SCOPE_RESOLUTION_ARMED cleared (the P0 any-scope rule) each plant gives two or
      three problems. So R50-14's ruled gap closure of the CR50-C1 class is incomplete, and Phase 50's
      own change left a governance gate weaker than P0. No developer ruling on CR50R2-C1/C2 exists
      (50-RULINGS-EXECUTE.md ends at R50-18). The standing ruling is that a Critical is gap-closed
      before a phase closes.
    artifacts:
      - path: "tests/test_run_service_store_gates.py"
        issue: "_evaluated_resolving_scope climbs by _binding_scope (AST parent), not by evaluation scope (50-REVIEW-R2.md :60, :766-781); _evaluation_scope and _enclosing_parts omit type_params (:740-757, :668-679)"
      - path: "tests/test_run_service_store_gates.py"
        issue: "NAMESPACE_CR50_C1_PLANTS holds no nested-lambda or type-parameter plant, so both CR50-C1 tests stay green over the hole"
    missing:
      - "A developer ruling on CR50R2-C1 and CR50R2-C2 (fix in Phase 50, revert rule (c) to P0, or carry with an explicit accept row)"
      - "If fixed: the outward walk climbs by evaluation scope; type_params handled; the lambda-in-default, lambda-in-decorator and type-parameter plants added as must-fail cases; the changed file re-measured as the developer rules"
human_verification:
  - test: "Rule on SC5 / HNYQ-01 ordering: the Nyquist edits (396772f08e, 057744a2b8) predate the 50-13/50-14 code commits (949ade9e77 .. 10a6bd4ad3)"
    expected: "The developer accepts the 50-11/50-12 Nyquist record as standing (no test def was removed or renamed after BASELINE_COMMIT 8b91da1819; the changed files re-ran 1039 passed under R50-16), or orders the map re-derived after the last code commit"
    why_human: "SC5 and HNYQ-01 say the VALIDATION files are written after the last code commit of phases 48-50. No ruling (R50-14..18 included) names this ordering, and a ruling covers only what its question named"
  - test: "Decide CR50R2-W1: getattr(sys, \"breakpointhook\")(), sys.__breakpointhook__() and getattr(sys, \"__breakpointhook__\")() are neither caught nor accepted"
    expected: "A fix with must-fail cases, or an explicit accept row citing a ruling; R50-18 names only the two from-imports and variable-held names"
    why_human: "Scope of the T-44-119 acceptance is a developer ruling, not an agent reading"
  - test: "Decide whether R50-13's 'carried into Phase 49's record of debt' leg is met"
    expected: "Either an entry in a Phase 49 debt record is made by the orchestrator, or the developer accepts the STATE.md/50-EXTRA-RUN-RECORD.md disclosure as the carry"
    why_human: "50-EXTRA-RUN-RECORD.md:58-60 leaves that entry to the orchestrator; no Phase 49 file names the defect"
---

# Phase 50: Test Governance, Expected Failures & Nyquist -- Verification Report

**Phase goal:** The test-governance debt is closed or ruled (crash-matrix T-44-118/119/120 with IN41-05,
the remaining DEBT_ALL test-governance items, the estimate-row suffix); each of the 13
`EXPECTED_FAILED_IDS` diagnosed before any fix, then fixed or kept by ruling with `../ems` unchanged;
then each v6.0 VALIDATION.md brought to Nyquist compliance or its gaps recorded as ruled residuals.

**Verified:** 2026-11-07T03:09:11Z at HEAD `50e3c6f400`
**Status:** gaps_found
**Re-verification:** No (initial verification; no prior 50-VERIFICATION.md)

Written by the verifier (an agent). It rules on nothing. No pytest was run by the verifier; run
evidence is read from the committed node lists. Python only as `./.venv/Scripts/python.exe`.

## Goal Achievement

### Observable truths (ROADMAP success criteria)

| # | Success criterion | Status | Evidence |
|---|---|---|---|
| 1 | Non-3.12 interpreter fails the label-set check by name (T-44-118); introspection class widened with named tests or acceptance recorded (T-44-119) | VERIFIED (with warning) | `_expected_enumeration_labels` raises a named `AssertionError` for any pair but (win32, 3.12) (`tests/test_run_service_crash_matrix.py:8498-8504`); the label-set test calls it with `sys.platform, sys.version_info[:2]` (`:8513`), and no skip is left. `test_the_enumeration_label_set_fails_closed_off_win32_3_12` (`:8523`) presents (3,13), (3,14) and linux. Widened rules are tested by `test_the_widened_frame_rules_are_load_bearing` (`:9244`), `test_the_debugger_variant_spellings_are_sites` (`:9284`) and `test_the_debugger_variant_rules_are_load_bearing` (`:9290`), each a disarm-and-restore leg. The QR44-04 residual is accepted as T-50-20 with D50-06 quoted verbatim (`50-GOVERNANCE-RECORD.md:70-75`). All PASSED in `50-09-RUN-NODES.txt` or `50-14-RERUN-NODES.txt`. Warning: CR50R2-W1 (below). |
| 2 | CRLF-only change in a temp copy detected unless allowlisted (T-44-120) with the IN41-05 HEAD leg; porcelain unchanged; DEBT_ALL items each fixed with a named test or recorded; UR44-07 rows name a check or `accept` | **FAILED** | CRLF part VERIFIED: `test_the_crlf_allowlist_is_load_bearing` (`tests/test_run_service_pins.py:202`) and `test_the_head_blob_allowlist_is_load_bearing` (`tests/test_run_service_crash_matrix.py:8800`) plant CRLF in `tmp_path`. The HEAD leg is `test_every_pinned_file_has_its_opening_blob_at_head` (`pins.py:259`), using `reader.walk_blobs` with no `subprocess`. The allowlist is pinned by value and length (`:249`, CR50-W2). Porcelain read 268 now and 268 at every plan's N0. UR44-07: five rows `accept` and two re-pointed to tests that exist (`50-GOVERNANCE-RECORD.md:40-48`; `50-RECORD-CHECK` PROBLEMS 0, self-test 6/6). The 36 Owner-50 rows of `47-DEBT-DISPOSITION.md` each map once in `50-GOVERNANCE-RECORD.md` § HTST-04 id map, with the 36th being the 13 ids (HXF). **But R5-IN42-02's fix fails open (CR50R2-C1/C2, reproduced):** see Gaps. |
| 3 | No `(h:mm:ss)` suffix in `tests/suite_estimates.json`; through the shard procedure; partition test passes | VERIFIED | `grep -cE "\([0-9]+:[0-9]{2}:[0-9]{2}\)"` gives 0. `2c479d6588` touches only that file (4+/4-). The `tests/suite_shards.json` diff from phase start is empty (exit 0). `test_no_estimate_summary_line_carries_a_clock_suffix` (`tests/test_suite_shard_six_tools.py:355`) includes a planted positive control. The partition file shows 11 PASSED in the gate and the rerun. |
| 4 | Written diagnosis of all 13 committed before any fix plan; each fixed or kept by ruling; list changes only as ruled; `../ems` HEAD and status equal before and after | VERIFIED | `50-XF-DIAGNOSIS.md` is committed alone at `3f3fccc7d0` (1 file) and names the cause of #1-#13. `50-XF-CHECK` gives PROBLEMS 0 and self-test 10/10. `50-CHECKPOINT-XF.md` is PERFORMED: five clusters ruled "Keep" verbatim, rendered from the orchestrator's AskUserQuestion. `50-CHECKPOINT-XF-CHECK` gives PROBLEMS 0 and 9/9; `50-XF-KEPT-CHECK` gives PROBLEMS 0 and 4/4. `EXPECTED_FAILED_IDS` and `KNOWN_FAILED_IDS` are byte-unchanged; the only removed lines in `scripts/suite_shard_tools.py` are the ruled default and re-check switches to `V61_EXPECTED_FAILED_IDS` (`:270`). `50-GATE-CHECK` loads the tool via runpy and confirms V61 equals the 13: PROBLEMS 0, 10/10. `50-EMS-CHECK` prints RECORDS EQUAL (953901077f..., branch, 118 in both) and passes 5/5. Both records are developer `!` output. |
| 5 | 40..46-VALIDATION.md each `nyquist_compliant: true` + `wave_0_complete: true`, or each gap a developer-ruled residual citing the ruling, **written after the last code commit of phases 48-50**; any added test is in `tests/suite_shards.json` | UNCERTAIN | Content holds: 41 and 42 read true/true. Each of 40, 43, 44, 45 and 46 has its last line citing `50-CHECKPOINT-NYQ.md (NYQ nn): Accept as ruled residuals`. The record is PERFORMED, with 10+2+7+4+10 = 33 gaps accepted verbatim. `50-NYQUIST-CHECK` gives PROBLEMS 0 and 11/11; `50-CHECKPOINT-NYQ-CHECK` gives PROBLEMS 0 and 10/10. No new test file was added, every touched test file is in the manifest, and the manifest is unchanged. **Ordering not met as worded:** the VALIDATION edits `396772f08e` and `057744a2b8` (2026-11-06 19:23 -0500) precede the code commits `949ade9e77`, `29317a1491`, `3ee98944ca` and `10a6bd4ad3` (to 21:48). `50-NYQUIST-CHECK` evaluates at BASELINE_COMMIT `8b91da1819`, not HEAD. Mitigating evidence: after the baseline, the diff only adds defs (none removed or renamed), and all 18 changed or adjacent files re-ran 1039 passed. Unruled, so it goes to the developer. |

**Score:** 3/5 verified, 1 failed (SC2), 1 uncertain (SC5).

### Code changed after the D50-15 gate

The gate ran at `8c40e32f1b` and read `13 failed, 1970 passed in 3572.43s`. `50-09-RUN-NODES.txt` has 1970
PASSED and 13 FAILED, exactly the 13. After it, 50-13 and 50-14 changed five files
(`git diff --stat 8c40e32f1b HEAD -- tests scripts src`: `scripts/suite_shard_tools.py`,
`tests/test_run_service_crash_matrix.py`, `tests/test_run_service_pins.py`,
`tests/test_run_service_store_gates.py` and `tests/test_suite_shard_six_tools.py`). Under R50-16
("Carry info; rerun changed files (Recommended)") those changes were re-measured **only** by the
18-file re-run: `50-14-RERUN-NODES.txt` has 1039 PASSED and 0 FAILED, and covers all four changed test files plus the
tool's readers. The full D50-15 gate does not cover the new code. That is left to Phase 51's governed
suite. This is reported as is and not counted as a failure.

### Required artifacts

| Artifact | Status | Details |
|---|---|---|
| `50-XF-DIAGNOSIS.md` | VERIFIED | 13 entries with cause and measurement; committed alone |
| `50-CHECKPOINT-XF.md` | VERIFIED | PERFORMED, verbatim selections, developer ruling via orchestrator AskUserQuestion |
| `50-XF-KEPT-RECORD.md` | VERIFIED | 13 rows: diagnosis line, ruling line, constant line |
| `scripts/suite_shard_tools.py` `V61_EXPECTED_FAILED_IDS` | VERIFIED, WIRED | defaults of `union_problems` (`:457`), record `known_failed_ids` (`:595`), prior-record re-check (`:894-896`, CR50-W1) |
| `50-EMS-RECORD.md` | VERIFIED | two developer `!` records, byte-equal |
| `50-EXTRA-RUN-RECORD.md` / `50-08-RUN-NODES.txt` | VERIFIED | 1460 PASSED, 2 FAILED (the two R50-13 nodes); check PROBLEMS 0, 11/11 |
| `50-GATE-RECORD.md` / `50-09-RUN-NODES.txt` | VERIFIED | 13 failed, 1970 passed |
| `50-GOVERNANCE-RECORD.md` | VERIFIED as a record | id map, UR44-07 addendum, accept rows; but see Gaps for R5-IN42-02's substance |
| `50-NYQUIST-MAP.md` / `50-CHECKPOINT-NYQ.md` | VERIFIED (content) | 86 of 119 rows mapped, 33 gaps ruled; ordering UNCERTAIN |
| `50-14-RERUN-NODES.txt` | VERIFIED | 1039 PASSED across 18 files |
| `tests/test_run_service_store_gates.py` rule (c) | **HOLLOW (fail-open)** | CR50R2-C1/C2 reproduced |

### Key link verification

| From | To | Via | Status |
|---|---|---|---|
| label-set test | `_expected_enumeration_labels` | `sys.platform, sys.version_info[:2]` | WIRED |
| `pin_problems` / `_head_blob_drift` | `CRLF_WORKING_TREE_ALLOWLIST` | CR-strip only for allowlisted LF-blob paths | WIRED |
| union-check / measure-record | `V61_EXPECTED_FAILED_IDS` | default args and prior-record re-check | WIRED |
| VALIDATION last lines | `50-CHECKPOINT-NYQ.md` | `**Approval:**` cite per file | WIRED |
| rule (c) `_evaluated_resolving_scope` | Python evaluation scope | outward walk | **PARTIAL**: it climbs by AST parent (CR50R2-C1) and omits type_params (CR50R2-C2) |

### Behavioral spot-checks and probe execution (each unpiped, output to `v50-checks.txt`)

| Check | Record mode | `--self-test` | Status |
|---|---|---|---|
| `50-XF-CHECK.py.txt` | PROBLEMS 0, exit 0 | SELF-TEST 10/10 (r2-r6, m1-m4 fire) | PASS |
| `50-XF-KEPT-CHECK.py.txt` | PROBLEMS 0 | 4/4 (k1-k4 matched) | PASS |
| `50-CHECKPOINT-XF-CHECK.py.txt` | PROBLEMS 0 | 9/9 (unoffered label, missing R50-06, status over partial, altered question, typed Other: all fire) | PASS |
| `50-EMS-CHECK.py.txt` | RECORDS EQUAL, PROBLEMS 0 | 5/5 (e2 HEAD, e3 count, e4 missing, e5 trailing space: all fire) | PASS |
| `50-EXTRA-RUN-CHECK.py.txt` | PROBLEMS 0 | 11/11 | PASS |
| `50-GATE-CHECK.py.txt` | PROBLEMS 0 | 10/10 (g1-g8, m1-m2) | PASS |
| `50-RECORD-CHECK.py.txt` | PROBLEMS 0 | 6/6 (m1-m6 matched) | PASS |
| `50-NYQUIST-CHECK.py.txt` | PROBLEMS 0 | 11/11 | PASS (evaluates at `8b91da1819`, not HEAD) |
| `50-CHECKPOINT-NYQ-CHECK.py.txt` | PROBLEMS 0 | 10/10 (a1-a4, unoffered label, gap removed, status over partial: all fire) | PASS |
| `47-DEBT-ALL-CHECK.py.txt` | ENTRIES 67/67, IDS 107/107, PROBLEMS 0 | 5/5 | PASS |
| Verifier probe `v50-r2-probe.py` (in memory, `-I`) | rule (c) at HEAD: 4 plants give `[]`; P0 (`NAMESPACE_SCOPE_RESOLUTION_ARMED=False`) gives 2-3 problems each; 5 committed CR50-C1 plants still give their lists | -- | **FAIL** (CR50R2-C1/C2 reproduced) |
| Verifier probe `v50-r2-frame-probe.py` | `getattr(sys,"breakpointhook")()`, `"breakpoint"+"hook"`, `sys.__breakpointhook__()` give `[]` | -- | WARNING (CR50R2-W1 reproduced) |
| Threat-register audit `v50-threat-audit.py` (last `<threat_model>` block, 123 rows, 14 plans) | 4 heuristic hits, each on inspection naming a command or test (T-50-08, -33, -85, -93) | -- | PASS |

Refusal-path claims rest on the self-test cases named above, not on value probes.

### Requirements coverage

| Requirement | Status | Evidence |
|---|---|---|
| HTST-01 | SATISFIED | SC1: `test_the_enumeration_label_set_fails_closed_off_win32_3_12`, D50-05 |
| HTST-02 | SATISFIED (warning) | Widened with the three load-bearing tests; T-50-20 accept quoting D50-06; R50-18 residue carried. CR50R2-W1 spellings are neither caught nor accepted |
| HTST-03 | SATISFIED | the two CRLF load-bearing tests, the HEAD-leg test, the allowlist pin; porcelain 268 |
| HTST-04 | **BLOCKED** | 35 of the 36 items are fixed or recorded by name. R5-IN42-02's fix leaves rule (c) fail-open relative to P0 (CR50R2-C1/C2), and the CR50-C1 gap closure ruled by R50-14 is incomplete |
| HTST-05 | SATISFIED | SC3 |
| HXF-01 | SATISFIED | `3f3fccc7d0`; XF-CHECK |
| HXF-02 | SATISFIED | all 13 kept by verbatim ruling; V61 equals the 13; EMS records equal |
| HNYQ-01 | NEEDS HUMAN | content complete (2 compliant, 5 with 33 ruled residuals); the "after phases 48-50 landed" ordering was overtaken by 50-13/50-14 and is unruled |

No orphaned requirement: REQUIREMENTS.md maps exactly these eight ids to Phase 50.

### Anti-patterns

| File | Pattern | Severity |
|---|---|---|
| `tests/test_run_service_store_gates.py` rule (c) | fail-open relative to P0 (CR50R2-C1, C2) | BLOCKER |
| `tests/test_run_service_crash_matrix.py:9170-9173, :9203` | string-argument set omits `breakpointhook`; `__breakpointhook__` uncaught (CR50R2-W1); blanket "any other spelling stays open" text | WARNING |
| Added lines in tests/scripts/src | no TBD/FIXME/XXX/TODO/HACK; no new skip/skipif | none |

## Carried disclosures (none of these is closed by this report)

- **The 13 kept expected failures**, all kept by developer ruling (`50-CHECKPOINT-XF.md:26, :42, :58, :74, :90`):
  - DEMO-1A certification #1-3;
  - reflog #4-7;
  - fence-mask #8-9;
  - S13 timeouts #10-11, where the timed build took 333.37 s against the 180 s bound;
  - provenance #12-13.

  They are the only FAILED nodes in the gate.
- **R50-13, a Phase 49 defect.** `tests/test_run_service_retained_gaps.py:240`, added by `094eed0d83` (49-05), fails two
  nodes of `tests/test_demo1b_consumption_record.py`. Phase 49 closed verified without running that sweep. The fix
  is `eeb2c5a295`, a one-line fourth home. It is disclosed in `50-EXTRA-RUN-RECORD.md:51-60`. The ruling text also says
  "carried into Phase 49's record of debt", and no Phase 49 file carries it. That entry was left to the orchestrator (WARNING).
- **33 Nyquist gaps accepted as ruled residuals:** 40: 10 stale-green; 43: 2; 44: 7 unresolved `-k`; 45: 4;
  46: 10 unresolved. 43, 45 and 46 keep a pre-existing `nyquist_compliant: true` beside their gaps and
  `wave_0_complete: false`, as the developer was shown. In 45 and 46 the sign-off box for that flag is
  still unticked.
- **40-VALIDATION.md is unchanged by the map.** Only its Approval line (`:110`) changed, by 50-12 under "Rewrite the
  Approval line".
- **Carried to the Phase 51 gate (R50-16, R50-17, R50-18):**
  - CR50-I1, I2, I3, I4 and I5;
  - the four R50-17/R50-18 items:
    - CRLF allowlist stale-entry detection;
    - `from sys import breakpointhook`;
    - `from builtins import breakpoint`;
    - debugger names held in variables.

  They are listed in `50-14-SUMMARY.md:240-252`.
- **50-13's agent reading, not a ruling** (`50-13-SUMMARY.md:231-235`). Keyword defaults and argument and return
  annotations were also moved to the enclosing scope, wider than R50-14's wording. No committed must-fail case
  covers a keyword default or an annotation. The store side under `global`/`nonlocal` fails closed as
  "bound more than once" (T-50-98 accept). CR50R2-I1 notes that the message misleads.
- **New since the last SUMMARY:** `50-REVIEW-R2.md` (`50e3c6f400`): CR50R2-C1, C2 (Critical), W1, I1 and I2. All are
  unruled.

## Gaps summary

One root cause blocks the phase. R50-03's scope resolution for rule (c) of the record-mutation gate,
added by 50-05 for R5-IN42-02, made the gate weaker than P0. CR50-C1 was gap-closed only for the
starting scope (50-13). The outward walk still follows AST parents, and type-parameter bounds are not
treated as evaluated outside the function. The verifier reproduced both shapes in memory at HEAD:
each returns `[]`, where P0 reports 2-3 problems. Closing them needs a developer ruling: fix, revert to P0, or an explicit accept row.
After that, the changed file should be re-measured as ruled.

SC5's ordering and CR50R2-W1 need a developer decision but are not blockers by themselves.

---

_Verified: 2026-11-07T03:09:11Z_
_Verifier: Claude (gsd-verifier)_
