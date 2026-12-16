---
phase: 86
slug: end-suite-disposition-closure
status: approved
nyquist_compliant: true
wave_0_complete: true
created: 2026-12-13
---

# Phase 86 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `86-RESEARCH.md` § Validation Architecture. Round 1 (D86-11) covers plans 86-01..86-06 (the planner split
> CHECK86 and the ENDCHK successor into two plans each); round 2 rows (fix plan, ledger, pre-registration and freeze,
> governed run, table) are added when round 2 is planned.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | each `.py.txt` checker's own `--self-test`; pytest `>=8,<9` only for `tests/test_planning_record_frontmatter.py` in round 1 |
| **Config file** | `pyproject.toml` (it owns `--basetemp=.pytest-temp`; never pass `--basetemp`) |
| **Quick run command** | `./.venv/Scripts/python.exe -B <checker>.py.txt --self-test` |
| **Full suite command** | none in round 1 (v7.2 Q5: the one governed suite is the round-2 end suite) |
| **Estimated runtime** | seconds per checker; frontmatter test about 12.5 s |

---

## Sampling Rate

- **After every task commit:** the touched checker's `--self-test`; `git diff --quiet 7a31b0fd21 HEAD --` over CHECK83 and ENDCHK (both exit 0); the full porcelain count compared with N0.
- **After every plan:** the above plus `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py`, and `ruff check` on the edited files only.
- **Round-1 gate:** every checker's `--self-test` full; both byte-identity commands exit 0; SIT86 over the committed sitting record prints `PROBLEMS 0`.
- **Never in round 1:** the full suite. One pytest process at a time.

---

## Per-Task Verification Map

*Round-1 rows, filled by the planner (`PH` = the phase directory; `$SP` = `C:/temp/v72-p86`; W0 = created by the task itself). Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 86-01-T1 | 86-01 | 1 | CDEND-03 | T-86-01..13 | 13 entries re-measured at HEAD; anchors pre-registered | scratch probe | `cat $SP/86-01-start.txt` (ANCHOR P86-01..13, N0, hashes) | W0 | ✅ green (scratch `86-01-start.txt`; first dispatch STOPped, plan amended 8e340fca6e; 86-01-SUMMARY.md) |
| 86-01-T2 | 86-01 | 1 | CDEND-03 | T-86-01..13 | SIT86 refuses malformed packet/record forms; RED first | self-test | `./.venv/Scripts/python.exe -B PH/86-SITTING-CHECK.py.txt --self-test` (SELF-TEST n/n) and `--rehearse` | W0 | ✅ green (C86-K 00eb90f32d; 86-01-SUMMARY.md) |
| 86-01-T3 | 86-01 | 1 | CDEND-03 | T-86-01..13 | packet committed alone (C86-K) before any question | check + pytest | SIT86 `--check-packet PH/86-SITTING-PACKET.md`; `pytest -q -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py` | W0 | ✅ green (C86-K 00eb90f32d, re-cut 53d05ba9d8 after 86-REVIEW-SIT.md; SUMMARY 0237552006) |
| 86-02-T1 | 86-02 | 2 | CDEND-03 | T-86-14..23 | pre-sitting: packet clean at C86-K, payloads built by code | check | SIT86 `--check-packet` at C86-K; payload count `13` | yes after 86-01 | ✅ green (at C86-K 53d05ba9d8; 86-02-SUMMARY.md) |
| 86-02-T2 | 86-02 | 2 | CDEND-03 | T-86-14..23 | every answer the developer's own AskUserQuestion selection; never auto-approved | manual (blocking checkpoint) | see Manual-Only Verifications | n/a | ✅ performed by the developer (86-SITTING-RULINGS.md, C86-S 25d5251c83) |
| 86-02-T3 | 86-02 | 2 | CDEND-03 | T-86-14..23 | record committed alone (C86-S); judged over committed bytes | check + pytest | SIT86 `--check-record PH/86-SITTING-RULINGS.md --packet PH/86-SITTING-PACKET.md --rev <C86S>` (UNRULED 0, PROBLEMS 0); `--tally` | yes after 86-01 | ✅ green (C86-S 25d5251c83, UNRULED 0, PROBLEMS 0; SUMMARY 960eafd356) |
| 86-03-T1 | 86-03 | 3 | CDEND-01 | T-86-24..38 | part-1 plants pass the 7a31b0fd21 CHECK83 | RED harness | `./.venv/Scripts/python.exe -B $SP/86-03-red.py` (RED-SIDE 10/10, HARNESS NOT-GREEN) | W0 | ✅ green (RED harness; 86-03-SUMMARY.md) |
| 86-03-T2 | 86-03 | 3 | CDEND-01 | T-86-24..38 | CR83-CR-03, WR-01, WR-03, IN-05 fixed; synthetic self-test, zero git calls | self-test + harness | CHECK86 `--self-test`; `$SP/86-03-red.py` (HARNESS GREEN, SELFTEST GIT_CALLS 0) | W0 | ✅ green (C86-P1 f8f946b872; 86-03-SUMMARY.md) |
| 86-03-T3 | 86-03 | 3 | CDEND-01 | T-86-24..38 | re-proved at C86-P1; no key material | check + pytest | CHECK86 `--self-test`; `test_no_real_credential_or_key_material_in_the_repository`; frontmatter pytest | yes after T2 | ✅ green (C86-P1 f8f946b872; SUMMARY 5d43529dae) |
| 86-04-T1 | 86-04 | 4 | CDEND-01 | T-86-39..55 | CR83-CR-04, WR-04 plants pass the 7a31b0fd21 CHECK83 | RED harness | `$SP/86-04-red.py` (RED-SIDE 8/8, HARNESS NOT-GREEN) | W0 | ✅ green (RED harness; 86-04-SUMMARY.md) |
| 86-04-T2 | 86-04 | 4 | CDEND-01 | T-86-39..55 | rerun/effective fixes, record at add commit, ledger, pass-2 form | self-test + harness | CHECK86 `--self-test`; `$SP/86-04-red.py` and `$SP/86-03-red.py` (HARNESS GREEN) | W0 | ✅ green (C86-P2 5efaa0aeae; 86-04-SUMMARY.md) |
| 86-04-T3 | 86-04 | 4 | CDEND-01 | T-86-39..55 | fails closed with no record; no key material | check + pytest | CHECK86 `--check-record PH/86-PREREG.json` (exit 2, REFUSED); key sweep; frontmatter pytest | yes after T2 | ✅ green (C86-P2 5efaa0aeae; SUMMARY 4f04c5f841) |
| 86-05-T1 | 86-05 | 5 | CDEND-03 | T-86-56..70 | placement from committed C86-S; id literals equal sources; five findings pass old ENDCHK | RED harness | SIT86 `--tally --rev <C86S>`; `$SP/86-05-ids.py` (IDS A 32 B 18 C 12 EXTRA_BASE 6); `$SP/86-05-red.py` (RED-SIDE 8/8) | W0 | ✅ green (86-05-SUMMARY.md; RED shown by in-memory revert after the rules were written, Deviation 2) |
| 86-05-T2 | 86-05 | 5 | CDEND-03 | T-86-56..70 | frozen ids per section; CR83-IN-04, CR83G-WR-01..03, CR83G-IN-01 fixed | self-test + harness | `./.venv/Scripts/python.exe -B .planning/v7.2-END-DISPOSITION-CHECK.py.txt --self-test` and `--rehearse`; `$SP/86-05-red.py` (HARNESS GREEN) | W0 | ✅ green (C86-E1 dddb2572cc; 86-05-SUMMARY.md) |
| 86-05-T3 | 86-05 | 5 | CDEND-03 | T-86-56..70 | re-proved at C86-E1; ENDCHK over v7.1 table unchanged | check + pytest | END72 `--self-test`; ENDCHK `--check .planning/v7.1-DISPOSITION.md` (ROWS 65, EXTRA 37, PROBLEMS 0); key sweep; frontmatter pytest | yes after T2 | ✅ green (C86-E1 dddb2572cc; SUMMARY b65f91a1b7) |
| 86-06-T1 | 86-06 | 6 | CDEND-03 | T-86-71..83 | D86-07 plants pass the 7a31b0fd21 ENDCHK | RED harness | `$SP/86-06-red.py` (RED-SIDE 3/3, HARNESS NOT-GREEN) | W0 | ✅ green (RED harness; 86-06-SUMMARY.md) |
| 86-06-T2 | 86-06 | 6 | CDEND-03 | T-86-71..83 | latest pass per node stated; CHECK evidence form fails closed | self-test + harness | END72 `--self-test`; `$SP/86-06-red.py` and `$SP/86-05-red.py` (HARNESS GREEN); `PROBE OK` | W0 | ✅ green (C86-E2 70c09f5510; 86-06-SUMMARY.md) |
| 86-06-T3 | 86-06 | 6 | CDEND-03 | T-86-71..83 | round-1 gate: three new checkers full; CHECK83/ENDCHK byte-identical | check + pytest | END72, CHECK86, SIT86 `--self-test`; SIT86 `--check-record --rev <C86S>`; `git diff --quiet 7a31b0fd21 HEAD -- <CHECK83> <ENDCHK>`; key sweep; frontmatter pytest | yes after T2 | ✅ green (C86-E2 70c09f5510; SUMMARY 918be3ba55) |

*Gap-plan rows (86-07..86-15), added at close, one row per plan; each plan's own tasks and RED/GREEN counts are in its SUMMARY. 86-16 was stopped before any file existed (R86-STOP-01, R86-R6-V02).*

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 86-07 (plan) | 86-07 | 7 | CDEND-03 | 86-07-PLAN.md `<threat_model>` (9 ids) | 86-REVIEW.md CR-01, WR-04 (R86-V01..V04): END72 all-six pass 2 alone decides; watched inputs | self-test, RED first | END72 `--self-test` 78 → RED 81/88 → 87/87 | yes | ✅ green (C86-G1 642e2730a6; SUMMARY 458ac2fe2c) |
| 86-08 (plan) | 86-08 | 8 | CDEND-01 | 86-08-PLAN.md `<threat_model>` (8 ids) | 86-REVIEW.md WR-01..03: CHECK86 run-ruling headings, repeated ruling id, rename-safe pass-2 paths | self-test, RED first | CHECK86 `--self-test` 83 → 83/91 → 91/91 | yes | ✅ green (C86-G2 2b8e5a696d; SUMMARY 01759eb226; disarm D5 survived, routed at R2) |
| 86-09 (plan) | 86-09 | 9 | CDEND-01 | 86-09-PLAN.md `<threat_model>` (11 ids) | 86-REVIEW.md CR-02: CHECK86 --check-record re-derives every exemption list at the add commit | self-test, RED first | CHECK86 `--self-test` 91 → 92/107 → 107/107 | yes | ✅ green (C86-G3 080bc2f136; SUMMARY fe44fa37a1; R86-G02 limits disclosed) |
| 86-10 (plan) | 86-10 | 10 | CDEND-03 | 86-10-PLAN.md `<threat_model>` (11 ids) | 86-REVIEW-R2.md R2-CR-01, R2-WR-01, R2-WR-02: END72 highest all-six pass floors the decision | self-test, RED first | END72 `--self-test` 87 → 90/98 → 98/98 | yes | ✅ green (C86-G4 265f541c7c; SUMMARY 0e7803a9bb) |
| 86-11 (plan) | 86-11 | 11 | CDEND-01 | 86-11-PLAN.md `<threat_model>` (12 ids) | 86-REVIEW-R2.md R2-CR-02, R2-IN-02: CHECK86 expected_red scopes bound; shared pass-2 path helper | self-test, RED first | CHECK86 `--self-test` 107 → 108/115 → 115/115 | yes | ✅ green (C86-G5 d6c068d5be; SUMMARY 9268192c5a) |
| 86-12 (plan) | 86-12 | 12 | CDEND-01 | 86-12-PLAN.md `<threat_model>` (10 ids) | 86-REVIEW-R2.md R2-WR-03 (R86-R2-G01): --classify --baseline bound to the v7.1 end-suite record | self-test, RED first | CHECK86 `--self-test` 115 → 115/120 → 120/120 | yes | ✅ green (C86-G6 c40b3a2800; SUMMARY adf7931412) |
| 86-13 (plan) | 86-13 | 13 | CDEND-01, CDEND-03 | 86-13-PLAN.md `<threat_model>` (15 ids) | 86-REVIEW-R3.md R3-WR-01, R3-WR-02, R3-IN-04: pins for the 83 baseline blob, END72 live seams, derivation sources | self-test, RED first | END72 `--self-test` 98 → 106/106; CHECK86 120 → 120/131 → 131/131 | yes | ✅ green (C86-G7 eccdda2f96, C86-G8 90d595909f; SUMMARY e54cfe23b4) |
| 86-14 (plan) | 86-14 | 1 | CDEND-01 | 86-14-PLAN.md `<threat_model>` (16 ids) | 86-REVIEW-R4.md R4-WR-01, R4-WR-02, R4-IN-01/02: default-path pin cases; freeze pass 2 and --classify refuse off-pin | self-test, RED first | CHECK86 `--self-test` 131 → RED 134/141 → 141/141 | yes | ✅ green (C86-G9 018d384901; SUMMARY 02fa54e4cc) |
| 86-15 (plan) | 86-15 | 1 | CDEND-01 | 86-15-PLAN.md `<threat_model>` (21 ids) | 86-REVIEW-R5.md R5-WR-01, R5-WR-02, R5-IN-01: pins judged at FROZEN_R and the add commit; default table pinned | self-test, RED first | CHECK86 `--self-test` 141 → RED 149/151 → 151/151; 32 disarm legs KILLED | yes | ✅ green (C86-G10 599d5b5880; SUMMARY bbb346972e; R6-WR-01/IN-01 carried by R86-R6-V02) |

*Round-2 rows (86-17..86-21, D86-11), added at close, one row per plan. The governed suite ran once, in 86-19; its evidence is 86-RUN-RECORD.md and 86-WREG-END.txt.*

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 86-17 (plan) | 86-17 | 1 | CDEND-02, CDEND-03 | 86-17-PLAN.md `<threat_model>` (10 ids) | FIXED-evidence ledger for the round-2 pre-registration (D83-08) | record check | ledger check `$SP/86-17-write.py --check-only` (ENTRIES 94, IDS 41, LEDGER_PROBLEMS 0) | yes | ✅ green (C86-L 3075ca1a0a; SUMMARY e01eab1921) |
| 86-18 (plan) | 86-18 | 2 | CDEND-02, CDEND-01 | 86-18-PLAN.md `<threat_model>` (9 ids) | pre-registration committed alone as FROZEN1; whole count 10117 by R86-P2-12 | record check | CHECK86 `--check-record PH/86-PREREG.json` (PROBLEMS 0) | yes | ✅ green (FROZEN1 732965c3af; SUMMARY 68e4f8c289, frontmatter 6d753738ad (R86-P2-13)) |
| 86-19 (plan) | 86-19 | 3 | CDEND-02, CDEND-01 | 86-19-PLAN.md `<threat_model>` (12 ids) | governed six-shard run, pass 1 and D86-05 pass 2; run-time rulings asked by the orchestrator (blocking) | record check | CHECK86 `--check-record PH/86-PREREG-PASS2.json` (PROBLEMS 0); A1 confirmation (all EXIT=0) | yes | ✅ green (FROZEN_R 3186ef00ca, rulings 04049dba76, C86-M 1f9bb9e0db, run record and SUMMARY f6c656701a; correction appended 8305a08877 (R86-R7-V02)) |
| 86-20 (plan) | 86-20 | 4 | CDEND-02, CDEND-01 | 86-20-PLAN.md `<threat_model>` (8 ids) | end-suite node record and classification | record check | CHECK86 `--classify ... --run-rulings PH/86-RUN-RULINGS.md` (FINDINGS 0, byte-equal to 86-CLASS-END.txt) | yes | ✅ green (C86-R 2d751be9e0; SUMMARY dbeca1ed4a) |
| 86-21 (plan) | 86-21 | 5 | CDEND-03, CDEND-02 | 86-21-PLAN.md `<threat_model>` (10 ids) | v7.2 disposition table, 62 rows + EXTRA 6, uncounted § E (R86-P2-01) | record check | END72 `--check .planning/v7.2-DISPOSITION.md` (ROWS 62, EXTRA 6, PROBLEMS 0); scratch § E check `$SP/86-21-echeck-r7.py` (ECHECK_OK) | yes | ✅ green (C86-T 7ba5036991; SUMMARY 5d3db7ac3f; § E cells and correction 8305a08877 (R86-R7-V01/V02)) |

*Status: green = run and passing at the commit named; the evidence is in the named SUMMARY and in 86-VERIFICATION.md (passed 4/4, cce8dc9eb7).*

---

## Wave 0 Requirements

- [x] `86-SITTING-CHECK.py.txt` and `86-SITTING-PACKET.md` (86-01, C86-K 00eb90f32d; re-cut 53d05ba9d8)
- [x] `86-PREREG-CHECK.py.txt` and its scratch RED harnesses `$SP/86-03-red.py`, `$SP/86-04-red.py` (86-03 f8f946b872, 86-04 5efaa0aeae)
- [x] `.planning/v7.2-END-DISPOSITION-CHECK.py.txt` and its scratch RED harnesses `$SP/86-05-red.py`, `$SP/86-06-red.py` (86-05 dddb2572cc, 86-06 70c09f5510)

No framework install.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Every sitting answer is the developer's own selection | CDEND-03 (D86-01) | No machine check can prove who answered | Blocking `checkpoint:human-verify`: the orchestrator asks each question through `AskUserQuestion` in the main session; never auto-approved, never agent-authored |
| Every run-time ruling during the governed run is the developer's own selection | CDEND-02 (D86-04) | No machine check can prove who answered | Performed: R86-E01..E03 asked through the orchestrator's own `AskUserQuestion`, recorded verbatim in 86-RUN-RULINGS.md (04049dba76) |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60s per task
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** validation contract complete (Phase 86 close, orchestrator, 2026-12-16); this is not a developer ruling. The governed suite command is the one-time round-2 run of 86-19, not a per-task command.
