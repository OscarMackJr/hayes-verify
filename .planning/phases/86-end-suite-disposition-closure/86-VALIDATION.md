---
phase: 86
slug: end-suite-disposition-closure
status: draft
nyquist_compliant: false
wave_0_complete: false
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
| 86-01-T1 | 86-01 | 1 | CDEND-03 | T-86-01..13 | 13 entries re-measured at HEAD; anchors pre-registered | scratch probe | `cat $SP/86-01-start.txt` (ANCHOR P86-01..13, N0, hashes) | W0 | ⬜ pending |
| 86-01-T2 | 86-01 | 1 | CDEND-03 | T-86-01..13 | SIT86 refuses malformed packet/record forms; RED first | self-test | `./.venv/Scripts/python.exe -B PH/86-SITTING-CHECK.py.txt --self-test` (SELF-TEST n/n) and `--rehearse` | W0 | ⬜ pending |
| 86-01-T3 | 86-01 | 1 | CDEND-03 | T-86-01..13 | packet committed alone (C86-K) before any question | check + pytest | SIT86 `--check-packet PH/86-SITTING-PACKET.md`; `pytest -q -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py` | W0 | ⬜ pending |
| 86-02-T1 | 86-02 | 2 | CDEND-03 | T-86-14..23 | pre-sitting: packet clean at C86-K, payloads built by code | check | SIT86 `--check-packet` at C86-K; payload count `13` | yes after 86-01 | ⬜ pending |
| 86-02-T2 | 86-02 | 2 | CDEND-03 | T-86-14..23 | every answer the developer's own AskUserQuestion selection; never auto-approved | manual (blocking checkpoint) | see Manual-Only Verifications | n/a | ⬜ pending |
| 86-02-T3 | 86-02 | 2 | CDEND-03 | T-86-14..23 | record committed alone (C86-S); judged over committed bytes | check + pytest | SIT86 `--check-record PH/86-SITTING-RULINGS.md --packet PH/86-SITTING-PACKET.md --rev <C86S>` (UNRULED 0, PROBLEMS 0); `--tally` | yes after 86-01 | ⬜ pending |
| 86-03-T1 | 86-03 | 3 | CDEND-01 | T-86-24..38 | part-1 plants pass the 7a31b0fd21 CHECK83 | RED harness | `./.venv/Scripts/python.exe -B $SP/86-03-red.py` (RED-SIDE 10/10, HARNESS NOT-GREEN) | W0 | ⬜ pending |
| 86-03-T2 | 86-03 | 3 | CDEND-01 | T-86-24..38 | CR83-CR-03, WR-01, WR-03, IN-05 fixed; synthetic self-test, zero git calls | self-test + harness | CHECK86 `--self-test`; `$SP/86-03-red.py` (HARNESS GREEN, SELFTEST GIT_CALLS 0) | W0 | ⬜ pending |
| 86-03-T3 | 86-03 | 3 | CDEND-01 | T-86-24..38 | re-proved at C86-P1; no key material | check + pytest | CHECK86 `--self-test`; `test_no_real_credential_or_key_material_in_the_repository`; frontmatter pytest | yes after T2 | ⬜ pending |
| 86-04-T1 | 86-04 | 4 | CDEND-01 | T-86-39..55 | CR83-CR-04, WR-04 plants pass the 7a31b0fd21 CHECK83 | RED harness | `$SP/86-04-red.py` (RED-SIDE 8/8, HARNESS NOT-GREEN) | W0 | ⬜ pending |
| 86-04-T2 | 86-04 | 4 | CDEND-01 | T-86-39..55 | rerun/effective fixes, record at add commit, ledger, pass-2 form | self-test + harness | CHECK86 `--self-test`; `$SP/86-04-red.py` and `$SP/86-03-red.py` (HARNESS GREEN) | W0 | ⬜ pending |
| 86-04-T3 | 86-04 | 4 | CDEND-01 | T-86-39..55 | fails closed with no record; no key material | check + pytest | CHECK86 `--check-record PH/86-PREREG.json` (exit 2, REFUSED); key sweep; frontmatter pytest | yes after T2 | ⬜ pending |
| 86-05-T1 | 86-05 | 5 | CDEND-03 | T-86-56..70 | placement from committed C86-S; id literals equal sources; five findings pass old ENDCHK | RED harness | SIT86 `--tally --rev <C86S>`; `$SP/86-05-ids.py` (IDS A 32 B 18 C 12 EXTRA_BASE 6); `$SP/86-05-red.py` (RED-SIDE 8/8) | W0 | ⬜ pending |
| 86-05-T2 | 86-05 | 5 | CDEND-03 | T-86-56..70 | frozen ids per section; CR83-IN-04, CR83G-WR-01..03, CR83G-IN-01 fixed | self-test + harness | `./.venv/Scripts/python.exe -B .planning/v7.2-END-DISPOSITION-CHECK.py.txt --self-test` and `--rehearse`; `$SP/86-05-red.py` (HARNESS GREEN) | W0 | ⬜ pending |
| 86-05-T3 | 86-05 | 5 | CDEND-03 | T-86-56..70 | re-proved at C86-E1; ENDCHK over v7.1 table unchanged | check + pytest | END72 `--self-test`; ENDCHK `--check .planning/v7.1-DISPOSITION.md` (ROWS 65, EXTRA 37, PROBLEMS 0); key sweep; frontmatter pytest | yes after T2 | ⬜ pending |
| 86-06-T1 | 86-06 | 6 | CDEND-03 | T-86-71..83 | D86-07 plants pass the 7a31b0fd21 ENDCHK | RED harness | `$SP/86-06-red.py` (RED-SIDE 3/3, HARNESS NOT-GREEN) | W0 | ⬜ pending |
| 86-06-T2 | 86-06 | 6 | CDEND-03 | T-86-71..83 | latest pass per node stated; CHECK evidence form fails closed | self-test + harness | END72 `--self-test`; `$SP/86-06-red.py` and `$SP/86-05-red.py` (HARNESS GREEN); `PROBE OK` | W0 | ⬜ pending |
| 86-06-T3 | 86-06 | 6 | CDEND-03 | T-86-71..83 | round-1 gate: three new checkers full; CHECK83/ENDCHK byte-identical | check + pytest | END72, CHECK86, SIT86 `--self-test`; SIT86 `--check-record --rev <C86S>`; `git diff --quiet 7a31b0fd21 HEAD -- <CHECK83> <ENDCHK>`; key sweep; frontmatter pytest | yes after T2 | ⬜ pending |

---

## Wave 0 Requirements

- [ ] `86-SITTING-CHECK.py.txt` and `86-SITTING-PACKET.md` (86-01)
- [ ] `86-PREREG-CHECK.py.txt` and its scratch RED harnesses `$SP/86-03-red.py`, `$SP/86-04-red.py` (86-03, 86-04)
- [ ] `.planning/v7.2-END-DISPOSITION-CHECK.py.txt` and its scratch RED harnesses `$SP/86-05-red.py`, `$SP/86-06-red.py` (86-05, 86-06)

No framework install.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Every sitting answer is the developer's own selection | CDEND-03 (D86-01) | No machine check can prove who answered | Blocking `checkpoint:human-verify`: the orchestrator asks each question through `AskUserQuestion` in the main session; never auto-approved, never agent-authored |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s per task
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
