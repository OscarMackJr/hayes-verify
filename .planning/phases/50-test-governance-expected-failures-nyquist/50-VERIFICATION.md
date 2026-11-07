---
phase: 50-test-governance-expected-failures-nyquist
round: 2
verified: 2026-11-07T15:36:52Z
head_at_verification: a69ba3b0d9
status: human_needed
score: 4/5 roadmap success criteria verified (SC2 not fully closed, as ruled under R50-27)
overrides_applied: 0
re_verification:
  previous_report: 4c70a78cd6
  previous_status: gaps_found
  previous_score: 3/5 (SC2 failed, SC5 uncertain)
  gaps_closed:
    - "CR50R2-C1 and CR50R2-C2: rule (c) reverted to P0 under R50-25 (C15 9fb0866630); every round-1, round-2, comprehension and class-body plant is caught again, reproduced in memory by the verifier"
    - "SC5 ordering: settled by R50-21; 50-SC5-RECONFIRM-CHECK.py.txt, committed at 1466cf8160 after the last code commit 9fb0866630, prints MAPPED 86 / PROBLEMS 0 and SELF-TEST 9/9"
    - "R50-13 Phase 49 leg: appended to 49-REVIEW-DISPOSITION.md at a3c24ba30a under R50-22, zero removed lines"
    - "CR50R2-W1: now ruled carried to Phase 51 under R50-20 (still not caught; ruled, not fixed)"
  gaps_remaining: []
  regressions: []
gaps: []
deferred:
  - truth: "SC2 / HTST-04: the remaining DEBT_ALL test-governance items are each fixed with a named test or recorded"
    addressed_in: "Phase 51 (packet carry by ruling; not a promised fix)"
    evidence: >-
      R50-27, selected option (verbatim): "Execute 50-15 now; carry this to 51 (Recommended)". The option text
      carries the self-key escape "to the Phase 51 packet as an open Critical that predates Phase 50, together
      with the structural finding and a proposal to replace the denylist with an allowlist", and states
      "HTST-04 is recorded as not fully closed." Phase 51 SC1 quotes every carried item with its outcome; it
      does not promise a fix.
human_verification:
  - test: "Decide what HTST-04's REQUIREMENTS.md state is at Phase 50 close"
    expected: "The developer says whether HTST-04 stays unticked (or partial) while R50-27-SELF-KEY is open, or is ticked with the carry noted"
    why_human: "R50-27 records HTST-04 as 'not fully closed' but its question did not name the requirement tick or the phase close; a ruling covers only what its question named. The verifier does not round it up"
  - test: "Decide whether 50-15 threat rows T-50-114, T-50-115 and T-50-122 meet CLAUDE.md's 'named enforcing check' rule"
    expected: "The developer accepts session-scratchpad scripts ($SP/p50-15-p0-region.py, p50-15-asserts.py, p50-15-append.py S34) as the named command, or asks for the in-tree equivalent"
    why_human: "Those scripts are runnable only in this session's scratchpad, not from the tree. The verifier re-ran p0-region and asserts (both green), but whether an uncommitted script is a check 'a reader can run' is a governance judgement"
---

# Phase 50: Test Governance, Expected Failures & Nyquist -- Verification Report (round 2)

**Phase goal:** The test-governance debt is closed or ruled (crash-matrix T-44-118/119/120 with IN41-05,
the remaining DEBT_ALL test-governance items, the estimate-row suffix). Each of the 13
`EXPECTED_FAILED_IDS` is diagnosed before any fix, then fixed or kept by ruling, with `../ems` unchanged.
Then each v6.0 VALIDATION.md is brought to Nyquist compliance, or its gaps are recorded as ruled residuals.

**Verified:** 2026-11-07T15:36:52Z at HEAD `a69ba3b0d9`, porcelain 268
**Status:** human_needed
**Re-verification:** Yes. Round 1 was `4c70a78cd6` (gaps_found 3/5). Since then R50-19..R50-27 were ruled
and gap plan 50-15 ran.

The verifier is an agent and rules on nothing. It ran no pytest; run evidence comes from the committed
node lists. Python was invoked only as `./.venv/Scripts/python.exe`. Scratch files are only
`$SP/v2-*`, where `$SP` is
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\e629c1a8-5374-4189-8641-3b762d71e575\scratchpad`.
A round-3 code review of 50-15 is running in parallel and is out of scope here (see Caveat).

**Why human_needed and not gaps_found.** SC2 is not met in full, and this report says so. But the developer has
already ruled on the shortfall: R50-27 says carry, not fix in Phase 50. A `gaps:` entry would ask for a gap plan
that the ruling declined. So the shortfall is listed as `deferred`, with the verbatim ruling. The remaining open
question (the HTST-04 tick and the phase close) goes to the developer.

## Goal Achievement

### Observable truths (ROADMAP success criteria)

| # | Success criterion | Status | Evidence |
|---|---|---|---|
| 1 | Non-3.12 interpreter fails the label-set check by name (T-44-118); introspection class widened with named tests or acceptance recorded (T-44-119) | VERIFIED | Unchanged since round 1 (`git diff --stat 4c70a78cd6 HEAD` touches no crash_matrix line). Round-1 evidence stands: `_expected_enumeration_labels` raises by name off (win32, 3.12), `test_the_enumeration_label_set_fails_closed_off_win32_3_12`, the three disarm-leg tests, and the T-50-20 accept quoting D50-06. Round-1's open item CR50R2-W1 is now ruled under R50-20 ("Carry W1, I1, I2 to Phase 51 (Recommended)"). Re-run in memory: `getattr(sys,'breakpointhook')()`, `sys.__breakpointhook__()` and `getattr(sys,'__breakpointhook__')()` each give `[]`, and `sys.breakpointhook()` gives one site (`$SP/v2-probe2-out.txt`). The finding is ruled and carried, not fixed. |
| 2 | CRLF-only change detected unless allowlisted (T-44-120) with the IN41-05 HEAD leg; porcelain unchanged; DEBT_ALL items each fixed with a named test or recorded; UR44-07 rows name a check or `accept` | **NOT FULLY CLOSED, as ruled (R50-27)** | CRLF, HEAD leg, porcelain and UR44-07: as in round 1, with no change since (pins.py untouched; porcelain 268; `50-RECORD-CHECK` PROBLEMS 0, SELF-TEST 6/6). The round-1 blocker, CR50R2-C1/C2 (the R5-IN42-02 fix failing open), is closed by the R50-25 revert: rule (c) is P0's again (verifier `P0-EQUAL` True for `_binding_scope`, `_bindings_of` and `_bound_names` against `fa2be5a67d~1`; `_evaluation_scope`, `_evaluated_resolving_scope`, `_enclosing_parts` and `NAMESPACE_SCOPE_RESOLUTION_ARMED` are absent), and the verifier's 19 independently written plants are all caught (below). R5-IN42-02 is now *recorded*: its false positive is accepted debt under R50-25 ("Revert rule (c) to P0 (Recommended)"). `47-DEBT-ALL-CHECK` prints ENTRIES 67/67, IDS 107/107, PROBLEMS 0. **However**, R50-27's selected option (verbatim, "Execute 50-15 now; carry this to 51 (Recommended)") carries the self-key escape open and states "HTST-04 is recorded as not fully closed". The verifier reproduced it: rule (c) gives `[]` and the whole record-mutation gate gives `[]` for `globals()['namespace'].get('o'+'s')` and `namespace['namespace'].get('o'+'s')`, and rule (c) also gives `[]` for the `vars()[...]` and `locals()[...]` forms. Reported exactly as ruled. |
| 3 | No `(h:mm:ss)` suffix in `tests/suite_estimates.json`; through the shard procedure; partition test passes | VERIFIED | `grep -cE` count is 0. `tests/suite_estimates.json` and `tests/suite_shards.json` are unchanged since round 1 (`git diff --quiet 4c70a78cd6 HEAD`, exit 0). Round-1 evidence (`2c479d6588`, `test_no_estimate_summary_line_carries_a_clock_suffix`, partition 11 PASSED) is carried from round 1. |
| 4 | Diagnosis of all 13 committed before any fix; each fixed or kept by ruling; list changes only as ruled; `../ems` HEAD and status equal | VERIFIED | Re-run unpiped: `50-XF-CHECK` PROBLEMS 0 / 10/10; `50-XF-KEPT-CHECK` 0 / 4/4; `50-CHECKPOINT-XF-CHECK` 0 / 9/9; `50-GATE-CHECK` 0 / 10/10; `50-EMS-CHECK` RECORDS EQUAL, 0 / 5/5. `scripts` and `src` are unchanged since round 1 (diff exit 0), so `V61_EXPECTED_FAILED_IDS` stands. The verifier did not touch `../ems` (guard-denied; the check reads the committed records). |
| 5 | 40..46-VALIDATION.md each compliant, or each gap a developer-ruled residual citing the ruling, written after the last code commit of phases 48-50; any added test in `tests/suite_shards.json` | VERIFIED (by R50-21 and its check) | R50-21, selected option (verbatim): "Record-only re-confirmation (Recommended)". `50-SC5-RECONFIRM-CHECK.py.txt` (committed at `1466cf8160`, after the last code commit `9fb0866630`) prints `MAPPED 86`, `ROWS ON CHANGED FILES 15`, `ROWS ON RERUN FILES 38`, `PROBLEMS 0`, EXIT=0; `--self-test` prints `SELF-TEST 9/9`. `50-NYQUIST-CHECK` 0 / 11/11 and `50-CHECKPOINT-NYQ-CHECK` 0 / 10/10. All seven VALIDATION files and the shard manifest are byte-unchanged since round 1. No test file was added (50-15 edits only store_gates). |

**Score:** 4/5 verified. SC2 is not fully closed, as ruled under R50-27, and is deferred to the Phase 51 packet.

### Escape plants re-run in memory (`$SP/v2-probe.py`, output `$SP/v2-probe-out.txt`, `-I`, EXIT=0)

These plants were written by the verifier from the review text. They are not copied from the test tables.

| Family | Plants | rule (c) at HEAD | whole gate on `_CLEAN_STORE` + plant |
|---|---|---|---|
| Round-1 CR50-C1 (default, lambda default, decorator, `global`, `nonlocal`) | 5 | each non-empty (2-3 problems) | non-empty |
| Round-2 CR50R2-C1 (lambda in default, lambda in decorator, kw-only lambda, param+lambda, lambda-in-lambda) | 5 | each non-empty | non-empty |
| Round-2 CR50R2-C2 (PEP 695 bound) | 1 | 3 problems | non-empty |
| R50-23 comprehension (W7a, W7b) | 2 | 3 problems each | non-empty |
| R50-25 class-body scope (class shadow, class `for`) | 2 | 2 problems each | non-empty |
| R50-26 class attribute (folded, `self.`, `AnnAssign`, in function) | 4 | `namespace bound in a class body` (AnnAssign also falls through) | non-empty |

The probe printed `PLANTS 19/19 caught`. Other probe results:
- `STORE []`: `record_mutation_problems(STORE_MODULE)` returns `[]`.
- `TABLES 21+5 mismatches 0`: each committed `NAMESPACE_SCOPE_ESCAPE_PLANTS` / `NAMESPACE_CLASS_BODY_PLANTS` row gives exactly its expected list.
- Disarm legs, done in memory: with `NAMESPACE_BINDING_RULE_ARMED=False`, no plant is caught by rule (c). With `NAMESPACE_CLASS_BODY_RULE_ARMED=False`, three class-attribute plants escape. The AnnAssign plant is still caught by P0's fall-through, which is consistent with orchestrator reading 4.
- `exec` with `import os`: 18 of 19 plants run. `r1_decorator` raises TypeError, as 50-15 recorded.

The executor's own side-effect-free scripts were also re-run: `p50-15-p0-region.py` prints
`P0-REGION OK (D1 D2 D3)`, `p50-15-asserts.py` prints `ASSERTS OK 65 4 7 2 2`, and `p50-15-runtime.py`
prints `RUNTIME 26/26`. `p50-15-red.py` and `p50-15-kept.py` were not re-run, because they write
non-`v2-` temp directories.

### Required artifacts (new or changed since round 1)

| Artifact | Status | Details |
|---|---|---|
| `tests/test_run_service_store_gates.py` rule (c) | VERIFIED | P0 plus R5-IN42-03 (`NAMESPACE_REPORT_ONCE_ARMED`) plus R50-26 `_bound_in_class_body` (`:656-672`, `:695-696`); two new tests `:2321`, `:2334`; two kept names rewritten `:2261`, `:2279` |
| `50-15-RERUN-NODES.txt` | VERIFIED | 188 lines, all `PASSED`, 0 other |
| `50-SC5-RECONFIRM-CHECK.py.txt` | VERIFIED | loads `50-NYQUIST-CHECK` by runpy; p6 pins re-run lists to file bytes (self-test s6) |
| `49-REVIEW-DISPOSITION.md` append | VERIFIED | `## Phase 50 addition (R50-13, R50-22)`, row `R50-13-P49`; `git diff -U0 a3c24ba30a~1 a3c24ba30a` shows 0 removed lines |
| All round-1 artifacts | carried from round 1 | the files are unchanged since `4c70a78cd6` except those listed above |

### Key link verification

| From | To | Via | Status |
|---|---|---|---|
| `record_mutation_problems` | `namespace_binding_problems` | `problems.extend(...)` at `:943` | WIRED (gate non-empty on every plant) |
| rule (c) | `_bound_in_class_body` | `NAMESPACE_CLASS_BODY_RULE_ARMED` | WIRED (disarm makes three plants escape) |
| `50-SC5-RECONFIRM-CHECK` | `50-15-RERUN-NODES.txt` / `50-14-RERUN-NODES.txt` | `RERUNS` commit pins | WIRED |
| Round-1 links (label set, CRLF allowlist, V61 constant, VALIDATION cites) | -- | -- | carried from round 1, files unchanged |

### Behavioral spot-checks and probe execution (unpiped, output in `$SP/v2-checks.txt`)

Every refusal claim below rests on the named self-test cases, not on value probes.

| Check | Record mode | `--self-test`, refusal cases | Status |
|---|---|---|---|
| `50-XF-CHECK` | PROBLEMS 0 | 10/10: r2-r6 fail; m1 quote missing R50-05, m2 section incomplete, m3 phrase missing, m4 cluster sizes | PASS |
| `50-XF-KEPT-CHECK` | PROBLEMS 0 | 4/4: k1 index, k2 not byte-equal, k3 wrong section, k4 row count 12 | PASS |
| `50-CHECKPOINT-XF-CHECK` | PROBLEMS 0 | 9/9: label not offered, R50-06 missing, status over partial, question altered, typed Other with R50-06 | PASS |
| `50-EMS-CHECK` | RECORDS EQUAL, PROBLEMS 0 | 5/5: e2 HEAD, e3 count 119, e4 no record 2, e5 trailing space | PASS |
| `50-EXTRA-RUN-CHECK` | PROBLEMS 0 | 11/11: r2-r5, r7-r9, m1, m2 fail as expected | PASS |
| `50-GATE-CHECK` | PROBLEMS 0 | 10/10: g1-g8, m1-m2 | PASS |
| `50-RECORD-CHECK` | PROBLEMS 0 | 6/6: m1 D50-08 quote, m2 no file:line, m3 re-point, m4 accept missing T-44-134, m5 heading, m6 rename T-45-51 | PASS |
| `50-NYQUIST-CHECK` | PROBLEMS 0 | 11/11: n1-n11 | PASS (evaluates at BASELINE_COMMIT `8b91da1819`; the R50-21 check covers the after-baseline leg) |
| `50-CHECKPOINT-NYQ-CHECK` | PROBLEMS 0 | 10/10: a1 second line changed, a2 free text, a3 wrong nn, a4 compliant form with gaps, unoffered label, gap removed, status over partial | PASS |
| `50-SC5-RECONFIRM-CHECK` | MAPPED 86, CHANGED 15, RERUN 38, PROBLEMS 0 | 9/9: s1 85 rows, s2 unresolved file, s3 references differ, s4 no def, s5 changed in no re-run list, s6 other bytes, s7/s9 not PASSED, s8 UNKNOWN line | PASS |
| `47-DEBT-ALL-CHECK` | ENTRIES 67/67, IDS 107/107, PROBLEMS 0 (Owner 50: 36) | 5/5: m1 id missing, m2 id extra, m3 T-43-13 owner, m4 heading, m5 D47-06 | PASS |
| `$SP/v2-probe.py` | 19/19 plants caught; STORE `[]`; tables 0 mismatches | disarm legs as above | PASS |
| `$SP/v2-probe2.py` | self-key: whole gate `[]` (2 forms); W1: 3 spellings `[]` | -- | reproduces the ruled carries R50-27 and R50-20 |

### Requirements coverage

| Requirement | Status | Evidence |
|---|---|---|
| HTST-01 | SATISFIED | SC1; `test_the_enumeration_label_set_fails_closed_off_win32_3_12`, D50-05 (carried from round 1, file unchanged) |
| HTST-02 | SATISFIED | widened with the three load-bearing tests; T-50-20 accept quoting D50-06; R50-18 residue and CR50R2-W1 carried by ruling (R50-20) |
| HTST-03 | SATISFIED | `test_the_crlf_allowlist_is_load_bearing`, `test_the_head_blob_allowlist_is_load_bearing`, `test_every_pinned_file_has_its_opening_blob_at_head`, the allowlist pin; porcelain 268 |
| HTST-04 | **NOT FULLY CLOSED, as ruled (R50-27)** | 36 Owner-50 items map; R5-IN42-02 recorded as accepted debt (R50-25); round-1/2 fail-opens closed by the P0 revert and 26 must-fail plants. R50-27: "HTST-04 is recorded as not fully closed", with the self-key escape carried open to Phase 51 |
| HTST-05 | SATISFIED | SC3 |
| HXF-01 | SATISFIED | `3f3fccc7d0` committed alone; `50-XF-CHECK` 0 / 10/10 |
| HXF-02 | SATISFIED | 13 kept by verbatim ruling; `50-XF-KEPT-CHECK`, `50-GATE-CHECK`, `50-EMS-CHECK` green |
| HNYQ-01 | SATISFIED | 2 compliant, 5 with 33 ruled residuals (`50-CHECKPOINT-NYQ.md`); ordering settled by R50-21, whose check prints PROBLEMS 0 |

No orphaned requirement: REQUIREMENTS.md maps exactly these eight ids to Phase 50.

### Anti-patterns

| File | Pattern | Severity |
|---|---|---|
| Lines added since round 1 in `tests/` and the SC5 check | no TBD/FIXME/XXX/TODO/HACK, skip, skipif, xfail (grep exit 1) | none |
| `tests/test_run_service_store_gates.py` rule (c) | denylist; self-key escape (R50-27) | ruled carry, open Critical predating Phase 50 |
| `tests/test_run_service_crash_matrix.py:9170-9173` | `matched` omits `BREAKPOINT_HOOK_NAME`; `__breakpointhook__` uncaught (CR50R2-W1) | ruled carry (R50-20) |
| `50-15-PLAN.md` threat rows T-50-114, T-50-115, T-50-122 | mitigation names only session-scratchpad scripts (T-50-114 also names in-tree leg L2) | WARNING (human item 2) |

Threat audit of `50-15-PLAN.md`, using the last `<threat_model>` block. It has 17 rows: 13 `mitigate`
and 4 `accept` (T-50-117, -123, -125 and -SC). The accept rows each cite a verbatim ruling. The
mitigate rows name tests or commands. Three of them rely on uncommitted `$SP` scripts, as noted above.
The round-1 audit (123 rows, 14 plans, 4 heuristic hits each resolved) is carried from round 1.

## Disclosures and debt (none of these is closed by this report)

### Carried from round 1

- **The 13 kept expected failures**, kept by developer ruling (`50-CHECKPOINT-XF.md:26, :42, :58, :74, :90`):
  DEMO-1A certification #1-3, reflog #4-7, fence-mask #8-9, S13 timeouts #10-11 (333.37 s against a 180 s
  bound), and provenance #12-13. They are the only FAILED nodes in the gate. Carried from round 1.
- **R50-13, a Phase 49 defect.** `094eed0d83` (49-05) broke two nodes of
  `tests/test_demo1b_consumption_record.py`, fixed by `eeb2c5a295`. It is disclosed in
  `50-EXTRA-RUN-RECORD.md:51-60`. The round-1 warning, that no Phase 49 file carried it, is now closed by the
  R50-22 append (`a3c24ba30a`), which the verifier re-checked.
- **33 Nyquist gaps accepted as ruled residuals:** 40: 10, 43: 2, 44: 7, 45: 4, 46: 10. Files 43, 45 and 46
  keep `nyquist_compliant: true` beside their gaps, with `wave_0_complete: false`. In 45 and 46 the sign-off
  box is unticked. Carried from round 1; the files are unchanged since then.
- **40-VALIDATION.md is unchanged by the map**, apart from its Approval line (`:110`). Carried from round 1.
- **Carried to the Phase 51 gate (R50-16, R50-17, R50-18):** CR50-I1..I5; CRLF allowlist stale-entry
  detection; `from sys import breakpointhook`; `from builtins import breakpoint`; debugger names held in
  variables (`50-14-SUMMARY.md:240-252`). Carried from round 1.
- **50-13's agent reading** (`50-13-SUMMARY.md:231-235`): keyword defaults and annotations moved to the
  enclosing scope. Carried from round 1. The code it described was removed by the R50-25 revert (the verifier
  found `_evaluation_scope` etc. absent), so it no longer describes HEAD.
- **T-50-98 accept** (store side under `global`/`nonlocal` fails closed as "bound more than once"). Carried from
  round 1.
- **Code changed after the D50-15 gate.** The gate ran at `8c40e32f1b` (13 failed, 1970 passed). 50-13 and 50-14
  changed five files after it, re-measured by the 18-file re-run (1039 PASSED, R50-16). Carried from round 1.
  **Added in round 2:** 50-15 changed `tests/test_run_service_store_gates.py` again, and that change was
  re-measured only by `50-15-RERUN-NODES.txt` (188 PASSED across store_gates, its 3 importers and 3 walkers).
  The full gate does not cover it; that is left to Phase 51's governed suite.

### New in round 2

- **R50-25 false positive (accepted debt).** Under P0, `NAMESPACE_IN_ANOTHER_SCOPE` gives
  `['attribute of a namespace: get']` and `NAMESPACE_SHADOWED_BY_A_PARAMETER` gives
  `['namespace name bound more than once: namespace', 'attribute of a namespace: get']`. The verifier
  reproduced both. Both fail closed. Accepted under R50-25 ("Revert rule (c) to P0 (Recommended)") as
  R50-25-R5-IN42-02.
- **R50-27 SELF-KEY: open Critical, predates Phase 50.** It reads a namespace back out of itself by key
  (`globals()["namespace"]`, `locals()[...]`, `vars()[...]`, `namespace["namespace"]`). Reproduced above; the
  whole gate gives `[]`. **Structural finding** (R50-27): rule (c) is a denylist of shapes, and five rounds found
  five escape families. R50-27 proposes an allowlist limited to the store module's present namespace uses, for
  the developer to scope in Phase 51. HTST-04 is recorded as not fully closed.
- **CR50R2-W1** (Warning). The string-argument set omits `breakpointhook`, and `__breakpointhook__` is caught by
  neither rule. Reproduced. Carried under R50-20.
- **CR50R2-I1** (Info). A misleading "bound more than once" message in a `global` scope under R50-14. Carried
  under R50-20 as a record only: `_evaluated_bindings_of` no longer exists (grep count 0), so it does not apply
  to HEAD.
- **CR50R2-I2** (Info). Three of the four W2 pin assertions follow from the first (`tests/test_run_service_pins.py:253-256`,
  present as described). Carried under R50-20.
- **The four 50-15 orchestrator readings (not rulings)** (`50-15-SUMMARY.md` § Orchestrator readings):
  1. R5-IN42-03 is kept under `NAMESPACE_REPORT_ONCE_ARMED`.
  2. The two R50-03 test names are kept, with bodies rewritten to P0, because the Nyquist evidence selects them.
  3. S30 is replaced by the § Q8 ledger, enforced by `ASSERTS OK 65 4 7 2 2`, which the verifier re-ran.
  4. The R50-26 narrowing: `_bound_in_class_body` fires only on `Assign` / `AnnAssign` / `AugAssign` /
     `NamedExpr` values, and other shapes fall through to P0. The verifier's AnnAssign disarm result is
     consistent with this.
- **The 49 append's agent reading** (`50-15-SUMMARY.md` § Deviations 2). The old bytes of
  `49-REVIEW-DISPOSITION.md` already held the real run-directory name, in CR49-W3. So the S34 fragment
  assertion was applied to the appended bytes only, not the whole file. This is an agent reading, not a ruling.
  It also bears on the human item about T-50-122.
- **Plan-check notes carried as moot** (`50-15-SUMMARY.md` § Notes): round-2 plan-check I1 and I2.

### Caveat

The round-3 code review of 50-15 is running in parallel. If it leads to any further code commit:
- `50-SC5-RECONFIRM-CHECK` p6 (self-test s6) will fail, because it pins the re-run lists to file bytes;
- the 188-node re-run would need re-taking;
- this report's SC5 and SC2 evidence would then be stale.

## Gaps summary

No actionable gap remains for a Phase 50 gap plan. The round-1 blocker, CR50R2-C1/C2, is closed: rule (c)
is P0 again under R50-25, and the verifier re-ran every round-1, round-2, comprehension and class-body
shape in memory, all caught, with the store module still giving `[]`. SC5 is settled by R50-21, and its
committed check prints PROBLEMS 0. SC2/HTST-04 is **not fully closed**, as R50-27 records: the self-key
escape stays open and is carried to the Phase 51 packet, together with the denylist structural finding.
Two items go to the developer: HTST-04's requirement state at close, and whether three 50-15 threat rows
that cite session-only scripts satisfy CLAUDE.md.

---

_Verified: 2026-11-07T15:36:52Z_
_Verifier: Claude (gsd-verifier), round 2_
