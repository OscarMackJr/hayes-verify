---
phase: 84
slug: records-recurrence-check-disposition-sitting
status: approved
nyquist_compliant: true
wave_0_complete: true
created: 2026-12-12
---

# Phase 84 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> D84-02 (R-VAL): this file is set to a non-draft `status`, `nyquist_compliant: true` and
> `wave_0_complete: true` by plan 84-04, **before** any 84-VERIFICATION.md is committed as `status: passed`.
> Phase 84 is a record-only phase; R-VAL covers it with no exemption, and the map below names both `.py.txt`
> checks and the recurrence test.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 (venv) + standard-library `.py.txt` checks run as `./.venv/Scripts/python.exe -B` |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (frozen; `--basetemp` never overridden) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py` |
| **Full suite command** | not run in Phase 84 (v7.2 Q5: one end suite, Phase 86) |
| **Estimated runtime** | ~12 seconds (quick, `10 passed in 12.47s` at 84-01); per-plan verify sets a few minutes |

---

## Sampling Rate

- **After every commit that adds or changes a SUMMARY, VALIDATION, VERIFICATION or REVIEW** (D84-14): the quick
  command is run after the commit (the test reads HEAD).
- **Per plan:** the plan's own verify set (84-01: shard/estimates/manifest tests, the D5GOV-01 four, both whole-tree
  sweeps, the line-length gate; 84-02 and 84-04: both `.py.txt` checks; 84-03: the sitting check over the record).
- **Phase gate:** the recurrence test, both `.py.txt` checks (`--self-test` and `--check-record`), the v7.1 frozen-file
  diff command and the sitting-record `cmp`, all green before verification.
- **Max feedback latency:** 120 seconds

---

## Per-Task Verification Map

PH = `.planning/phases/84-records-recurrence-check-disposition-sitting`; DEBT72 =
`.planning/v7.2-RECORD-DEBT-CHECK.py.txt`; SIT84 = `PH/84-SITTING-CHECK.py.txt`; PACKET = `PH/84-SITTING-PACKET.md`.
Each command is as actually run; each result is the one recorded in that plan's SUMMARY or in this plan's scratch.

| Plan | Req ID | Behavior | Test Type | Automated Command (as run) | Result | File Exists | Status |
|------|--------|----------|-----------|----------------------------|--------|-------------|--------|
| 84-01, 84-05, 84-06 | CDREC-01 | R-SUM / R-VAL / R-INST at HEAD, floor literal 84, load-bearing legs | unit (git-reading) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_planning_record_frontmatter.py` | `10 passed in 12.47s` (84-01); re-run after every record commit of 84-01..84-04; 84-05: 10 passed, the CR-02..05 plants RED at BASE then green (68f4c80464); 84-06: 10 passed, the inst-midnight-utc-in-offset plant RED at BASE then green (fa70ee54e4), the floor count read from frontmatter by coarse_verification (5024138c03) | yes | green |
| 84-01 | CDREC-01 | file assigned to shard-1; estimates entry valid | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_partition.py` plus the six-tools tests (84-01 Task 2 set) | `56 passed in 21.94s` | yes | green |
| 84-01 | CDREC-01 | the test file's add commit precedes the add commit of every `84-*-SUMMARY.md` | record | `T=$(git log --diff-filter=A --format=%H -- tests/test_planning_record_frontmatter.py)`; for each `PH/84-0*-SUMMARY.md` its add commit `A`: `git rev-list $A \| grep -cx $T` | `1` for 84-01 (`7baab62ea6`), 84-02 (`57e8cbd529`), 84-03 (`702e7882fd`); T = `a9caac1cb3`, distinct | yes | green |
| 84-02, 84-04 | CDREC-02 | debt figures equal the record; states from R84-01..R84-04 only; `PROBLEMS 0` | record check | `./.venv/Scripts/python.exe -B .planning/v7.2-RECORD-DEBT-CHECK.py.txt --check-record .planning/v7.2-RECORD-DEBT-RULINGS.md --sitting PH/84-SITTING-RULINGS.md` (84-02: `--check-draft`) | at C84-D2 `1d6ed5a44f`: exit 0, `RETIRED 4 OPEN 0`, `ITEMS 4`, `PROBLEMS 0`; `--measure` FIGURE lines equal the 24 pre-registered | yes | green |
| 84-02, 84-04, 84-05 | CDREC-02 | DEBT72 negative controls and answered-form rehearsal | self-test | `./.venv/Scripts/python.exe -B .planning/v7.2-RECORD-DEBT-CHECK.py.txt --self-test` | at 84-05 (the DEBT72 fix commit 55082d8268): exit 0, SELF-TEST 24/24; from 1d6ed5a44f until 84-05 it read the working-tree record as its draft and printed SELF-TEST 9/23, exit 1 (CR-01, 84-REVIEW.md); the 84-04 run predates 1d6ed5a44f | yes | green |
| 84-01..84-04 | CDREC-02 | no v7.1 SUMMARY/VALIDATION/VERIFICATION/REVIEW file or frozen checker edited | command | the V71 command (84-01-PLAN § Fixed values): `git diff --quiet 7a31b0fd21 HEAD -- <38-file pathspec>`; `git ls-files -- <pathspec> \| wc -l`; `git diff --quiet 7a31b0fd21 HEAD -- <five frozen checkers>` | `V71_DIFF=0`, `38`, `FROZEN_DIFF=0` | yes | green |
| 84-02, 84-03, 84-04 | CDDISP-01 | every row ruled verbatim with relay; `UNRULED 0`, `PROBLEMS 0` | record check | `./.venv/Scripts/python.exe -B PH/84-SITTING-CHECK.py.txt --check-record PH/84-SITTING-RULINGS.md --packet PH/84-SITTING-PACKET.md` | exit 0, `ACCEPT 16`, `DECLINE 0`, `SECTIONS 16`, `UNRULED 0`, `PROBLEMS 0` | yes | green |
| 84-02, 84-04, 84-05 | CDDISP-01 | SIT84 negative controls and answered-form rehearsal | self-test | `./.venv/Scripts/python.exe -B PH/84-SITTING-CHECK.py.txt --self-test` | exit 0, SELF-TEST 39/39 (84-05, the SIT84 fix commit 517b88a519; 33/33 before the CR-06/CR-07 legs) | yes | green |
| 84-03, 84-04 | CDDISP-02 | each Decline names Phase 85/86 and its fix (routing leg) | record check | `./.venv/Scripts/python.exe -B PH/84-SITTING-CHECK.py.txt --routes PH/84-SITTING-RULINGS.md --packet PH/84-SITTING-PACKET.md`, cross-checked by an independent last-section count of `Decline` selections | exit 0, `ROUTES 0`; `INDEPENDENT_ROUTES 0`; REQUIREMENTS `routed by R84-` count 0, ROADMAP routed-line count 0 | yes | green |
| 84-04 | CDDISP-02 | tracking files edited byte-safely; nothing ticked | command | venv Python byte counts on `.planning/ROADMAP.md` / `.planning/REQUIREMENTS.md`; `grep -c '\- \[x\] \*\*CD' .planning/REQUIREMENTS.md` | `RM bareLF 0 bareCR 2`, `RQ CR 0`; ticked `0` | yes | green |

*Status: green = run and passing at the commit named.*

---

## Wave 0 Requirements

- [x] `tests/test_planning_record_frontmatter.py` — CDREC-01 (84-01, `a9caac1cb3`)
- [x] `tests/suite_shards.json` / `tests/suite_estimates.json` entries (84-01, `30a6c959fa`)
- [x] `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` — CDREC-02 (84-02, `a80ff30636`)
- [x] `84-SITTING-CHECK.py.txt` — CDDISP-01/02 (84-02, `4494856c24`)

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The developer's ruling on each of the 16 sitting rows | CDDISP-01 | A ruling is a human judgement; no test can settle it, and it is never agent-authored or auto-approved | Held: the 84-03 sitting was held by the orchestrator in the main session through its own `AskUserQuestion` (four calls of four questions), recorded verbatim and committed alone at C84-S `93e438c85c`; SIT84 `--check-record` judges the committed record |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 120s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** validation contract complete (84-04); this is not a developer ruling
