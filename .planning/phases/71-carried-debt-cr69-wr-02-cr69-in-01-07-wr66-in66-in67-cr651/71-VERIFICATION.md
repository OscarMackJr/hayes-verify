---
phase: 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
verified: 2026-12-04T19:10:00Z
status: passed
score: 5/5 must-haves verified
overrides_applied: 0
deferred:
  - truth: "SC4 (full-suite half): no existing test changes outcome against the v6.6 final suite unless a Phase 71 plan names it"
    addressed_in: "Phase 72"
    evidence: "Phase 72 SC4: 'A written record compares the run with the v6.6 final suite; every outcome change is named by a v6.7 plan or ruled per test by the developer, verbatim.' Start ruling Q4 puts the full suite in Phase 72 only."
---

# Phase 71: Carried Debt -- Verification Report

**Phase Goal:** The debt carried into v6.7 by Q2 is fixed on fixtures. The gate-record tests stop passing vacuously
(CR69-WR-02, plus the v6.7 RGATE-01..03 records); CR69-IN-01..07 and the 28 older items are each fixed with one named
test or edit per item; and by D71-01 the CR70-WR-01..04 / CR70-IN-01..07 debt is fixed too, WR-01 as a run-service
overlap refusal (D71-02) and WR-03 as a whole-file CLAUDE.md pin held until Phase 73 (D71-03).
**Verified:** 2026-12-04, at HEAD 4affd6fcbd, porcelain 266 before and after every check
**Status:** passed (one warning and one deferred item, below)
**Re-verification:** No. This is the first verification.

## Goal Achievement

### Observable Truths (ROADMAP SC1..SC5)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | The v6.6 gate-record tests fail when a record is absent (shown in memory) or when the selections disagree. The v6.7 tests behave the same way and are rehearsed over answered forms in memory (RDEBT-01). | VERIFIED | `tests/test_v66_gate_records.py`: `test_the_owner_approval_record_is_present_and_verbatim` / `..._go_no_go_...` assert `text is not None`. Before Phase 71 these were the `_absent_or_verbatim` names, renamed by 71-04 as the plan names. `test_a_missing_gate_record_is_reported` patches `_present` to `None` in memory, requires an AssertionError, then restores and passes. `gate_order_problems` O3 now fails closed: every selection except the exact `No-go` counts as a Go (CR71-WR-02). Its leg `test_the_go_needs_the_approving_owner_selection_is_load_bearing` disarms to `_order_without_o3` under `pytest.raises` and covers the free-text Go. The real records (Approve / Go) give `[]`. `test_v66_gate_records_equal_ruling_commit_blobs` byte-pins both records to bc00f8ef1a and 24dbfe1c27. `tests/test_v67_gate_records.py` contains `test_every_rgate_answered_form_is_well_formed` and `test_each_rgate_refusal_case_is_reported[*]`. `test_rgate_presence_is_load_bearing` disarms P0 in memory, and `test_each_rgate_rule_is_load_bearing[*]` disarms V1, A1-A3 and R1-R6, with free-text Go plants for R1-R3. No v6.7 record path appears on disk. RED evidence: `71-11-red2.txt` reads `7 failed, 51 passed` before the WR-02 fix. |
| 2 | A per-item table maps CR69-IN-01..07 to a named test or edit, and each named test exists (RDEBT-02). | VERIFIED | `71-DEBT-DISPOSITION.md` has rows CR69-IN-01..07. IN-02 is closed by R71-10, and IN-03/04/07 split v67 fix from v66 won't-fix under R71-06/07/08. I re-ran the 71-09 disposition script at HEAD: every named `def test_...` resolves (the one problem it reports is the WR66-09 call-graph check, see the warning below). |
| 3 | All 28 RDEBT-03 items map to a named test or edit, or to a verbatim per-item ruling, and no ruled item was fixed before its ruling. | VERIFIED | The table has all 28 rows: WR66-01..11, IN66-01..03, IN67-01..05, CR651-W1/W2/I1..I3, CR651R2-W2/I1/I2 and CR651R3-I1. The carry/close rows are WR66-08 (R71-02), IN66-02/03 (R71-03/04), IN67-04 (R71-14) and CR651R2-W2 (R71-13). Their Plan cell is `none`. The plan-time rulings d88470754b and 72338b27a2 are both ancestors of the plan commit c416443f0d (`git rev-list c416443f0d` count 2). The first fix commit, 56c5ded5ee, comes after the plan commit. |
| 4 | No existing test changes outcome unless a plan names it. Targeted tests run at phase end. No network access. | VERIFIED (targeted half); full-suite half DEFERRED to Phase 72 | The renames are plan-named: two in 71-04 and one in 71-06 (CR651-I3). R71-E1 rules the v62 packet node an expected swap red, caused by e1d67fed21 and not by Phase 71. I re-ran the targeted gate at HEAD under `-p tests.aa4_suite_netblock`. Gate selections 1, 2, 4 and 6 plus the purity file gave `369 passed in 74.49s`. Selection 7 (run_service command/entry/crash matrix) gave `762 passed in 284.14s`. The full-suite comparison is Phase 72 SC4 by design (start ruling Q4). |
| 5 | CR70-WR-01..04 and CR70-IN-01..07 map to a test, edit or ruling. A named test shows the overlap refusal with an in-memory leg. A named test fails when HEAD:CLAUDE.md is not 8091 B with sha256 0555b210... (RDEBT-04). | VERIFIED | All 11 rows are present. `src/hayes_verify/run_service_entry.py` `main` routes `globals()["_store_retained_overlap"]` to `SVC_STORE_RETAINED_OVERLAP` (exit 35) before any read. `test_run_service_refuses_overlapping_store_and_retained_set` drives `main` with 5 overlapping spellings (exact, parent, child, trailing dot, trailing space), each asserting the reason code. It also covers one disjoint control, asserting `SVC_ARGUMENTS_REFUSED`, so the code distinguishes the two outcomes, and checks that no file is written. `test_overlap_refusal_is_load_bearing` disarms the clause to `False` under `pytest.raises`. My own probe (`71-ver-overlap.py`) returned True for `\\?\C:`, `\\.\C:`, `//?/`, `\\.\UNC`, `\\?\unc`, `..`, case and trailing dot/space spellings, and False for `C:\s\ab` and a different share. `claude_whole_file_problems` takes the two literals 8091 and `0555b210...`. Its leg plants +1 byte and a flipped byte 8090 and disarms to `[]`. `git show HEAD:CLAUDE.md` measures 8091 B with sha256 `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`. |

**Score:** 5/5 truths verified. SC4's full-suite half is deferred to Phase 72, not failed.

### Deferred Items

| # | Item | Addressed In | Evidence |
|---|------|-------------|----------|
| 1 | SC4 full-suite outcome comparison vs the v6.6 final suite | Phase 72 | Phase 72 SC4 (comparison with every outcome change named or ruled); RREG-01 |

### Required Artifacts

| Artifact | Status | Details |
|----------|--------|---------|
| `src/hayes_verify/run_service_entry.py` (`path_key`, `paths_overlap`, `_store_retained_overlap`, `SVC_STORE_RETAINED_OVERLAP`) | VERIFIED | Substantive and wired into `main`. The CR71-WR-01 `\\.\UNC` branch is present. |
| `tests/test_v66_gate_records.py` | VERIFIED | Presence, missing-record leg, blob pin, O3 leg, mutation legs. |
| `tests/test_v67_gate_records.py` | VERIFIED | Rule table P0/V1/A1-A3/R1-R6, each disarmed in memory. |
| `tests/test_v67_run_package.py` | VERIFIED | Overlap refusal and its leg, Win32 table (22 rows), whole-file CLAUDE.md pin and its leg, pre-swap parent. |
| `tests/test_riskmvp_fetch.py`, `src/hayes_verify/riskmvp_fetch.py` | VERIFIED | Covers CR69-IN-01, CR70-WR-04, CR70-IN-01 and CR70-IN-07 (in the 369-pass run). |
| `tests/test_v66_ruled_reds.py`, `tests/test_v67_repin.py`, `tests/test_run_service_entry_gates.py`, `tests/test_run_service_applicability_pin.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_ems_v2_output_regen.py`, `tests/test_v61_closing_packet.py`, `schemas/run_service_{request,manifest}.schema.json`, `docs/v67_run_package/{RUN_PACKAGE,WALKTHROUGH}.md` | VERIFIED | Changed files of the phase (`git diff --name-only c416443f0d HEAD`). No frozen v66 package file, CLAUDE.md or .gitignore is among them. |
| `71-DEBT-DISPOSITION.md` | VERIFIED (with warning) | 47 rows, 47 ids. The recorded check is no longer reproducible at HEAD on one row (see the warning). |

### Key Link Verification

| From | To | Via | Status |
|------|----|-----|--------|
| `run_service_entry.main` | `_store_retained_overlap` → `paths_overlap` → `path_key` | `globals()` lookup before the request read | WIRED: the disarm leg goes red, which proves the clause is on the path |
| `tests/test_v67_run_package.py` | `CLAUDE.md` at HEAD | `packet46.blob_at(REPO_ROOT, "HEAD", "CLAUDE.md")` | WIRED |
| `tests/test_v67_gate_records.py` | v6.6 helpers | imports `gate_record_problems`, `_labels`, prefixes from `test_v66_gate_records` | WIRED |
| WR66-09 `_routing_population` | `_tracked_module_names` | default parameter value | WIRED by inspection (a default argument, not a call; see the warning) |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Overlap normaliser spellings | `./.venv/Scripts/python.exe -B <scratch>/71-ver-overlap.py` | 15 overlap cases True; `C:\s\ab`, `\\.\C:\t` and `\\host\share2` False | PASS |
| HEAD CLAUDE.md base | `git show HEAD:CLAUDE.md \| wc -c; \| sha256sum` | `8091`, `0555b210...3d7ee2` | PASS |
| Gate selections 1, 2, 4, 6 + purity | pytest (13 files) `-p tests.aa4_suite_netblock` → `71-ver-sel1246.txt` | `369 passed in 74.49s` | PASS |
| Gate selection 7 | pytest run_service command/entry/crash matrix → `71-ver-sel7.txt` | `762 passed in 284.14s` | PASS |
| Disposition check at HEAD | `71-09-disposition.py <scratch>` | `ROWS 47`, `PROBLEMS 1` (WR66-09 call-graph) | WARNING |

I did not re-run selection 3 (`test_ems_v2_output_regen.py`) or selection 5 (`test_v61_closing_packet.py`). 71-11 re-ran
regen after its last code change (`52 passed`, `71-11-regen.txt`). Neither file nor any of its inputs changed after the
71-09 run of selection 5.

### Probe Execution

The phase declares no probes. Not applicable.

### Requirements Coverage

| Requirement | Source Plan | Status | Evidence |
|-------------|-------------|--------|----------|
| RDEBT-01 | 71-04, 71-09, 71-11 | SATISFIED | SC1 |
| RDEBT-02 | 71-02, 71-03, 71-04, 71-08, 71-09 | SATISFIED | SC2 |
| RDEBT-03 | 71-01, 71-05..71-10 | SATISFIED | SC3 |
| RDEBT-04 | 71-01, 71-02, 71-03, 71-06, 71-09, 71-11 | SATISFIED | SC5 |

Check of the tick derivation (4affd6fcbd):
- "47/47 at 4af94092d8" holds at that commit (`71-09-disposition.txt`). The negative control (`PROBLEMS 4`) shows the
  script can fail.
- "Phase-end gate green after 71-10" holds (`71-10-g6.txt` 62 passed). 71-11 then changed src and tests again. My
  HEAD re-run of selections 1, 2, 4, 6 and 7 is green, so the claim also holds at HEAD.
- "Review fail-opens closed by 71-11" holds: WR-01 was reproduced fixed, and the WR-02 code and legs were read.
- No orphaned requirement maps to Phase 71.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| (scratch) `71-09-disposition.py` vs `tests/test_demo1a_profile_boundaries.py` | — | The recorded check went red after 71-10. Its WR66-09 "reaches `_tracked_module_names`" check walks calls only. 71-10 (R71-E3) moved the call into a default parameter of `_routing_population`. | WARNING | The fix itself holds. `_routing_population` defaults `tracked_names` to `_tracked_module_names`, and `test_the_routing_population_ignores_an_untracked_module` exercises it. The § Verification record in 71-DEBT-DISPOSITION.md is accurate for 4af94092d8 but not reproducible at HEAD, and 71-10 did not re-run it. |

No TBD/FIXME/XXX markers were found in the phase's src changes.

### Code-review findings (71-REVIEW.md, bddc774519)

R71-E4 disposed of the findings. 71-11 fixed CR71-WR-01, WR-02 and WR-06, and I verified those fixes above.
CR71-WR-03/04/05/07 and IN-01..08 are carried to Phase 72 by that ruling. None of them defeats an SC:
- WR-03/04 (reader self-check misses computed or aliased imports) weakens WR66-11's self-check. That item's SC
  wording is a named test or edit, and both of its tests exist.
- WR-05 (the routing sweep is blind to an uncommitted module) is the intended consequence of WR66-09's tracked
  population.
- WR-07 (a chain row's ruling is not bound to its commit) is a residual of CR651-W1. The ancestry and heading checks
  exist.

### Disclosed deviations judged

- **71-11 porcelain 269 at its first commit.** The Task 1 commit 3fd5c668af touched only `run_service_entry.py` and
  `test_v67_run_package.py`. Its 28-reader run had uncommitted Task 2/3 test edits on disk. Both edited files were
  re-run in their committed forms (gate files 48/10 passed, applicability pin 50 passed). My HEAD re-runs cover every
  file involved and are green. Porcelain is 266 now. No evidence depends on the early state.
- **R71-E1.** The red node `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`
  is an expected swap red by developer ruling. It is not a Phase 71 gap, and I did not run it.
- **R71-E2 / R71-E3.** These are the corrected 71-08 anchors and the 71-10 gap plan, each recorded verbatim with its
  question. The 71-10 sweep node is green in my selection 6 run.

### Human Verification Required

None.

### Gaps Summary

None blocking. One warning: the 47-row disposition check recorded by 71-09 now reports `PROBLEMS 1` at HEAD (WR66-09).
71-10's refactor turned the call to `_tracked_module_names` into a default parameter, which the script's call-graph
walk cannot follow. The underlying fix holds. A later phase that re-asserts the disposition record should either
update the script to follow default parameter values or note this. One deferred item: SC4's full-suite comparison
belongs to Phase 72 SC4.

---

_Verified: 2026-12-04_
_Verifier: Claude (gsd-verifier)_
