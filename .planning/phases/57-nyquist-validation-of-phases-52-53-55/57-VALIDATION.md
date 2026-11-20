---
phase: 57
slug: nyquist-validation-of-phases-52-53-55
status: validated
nyquist_compliant: true
wave_0_complete: true
created: 2026-11-19
validated: 2026-11-19
---

# Phase 57 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `57-RESEARCH.md` § Validation Architecture. Records-only phase (Q6): no test is added; every check below
> is an existing test or a committed `.py.txt` record check created inside this phase's directory.
> Updated at validate-phase per R57E-01 (`57-RULINGS-EXECUTE.md`): the SC3 gate is `--require-performed`
> (`57-SC3-GATE-RECORD.md`); statuses are from `57-VERIFICATION.md` (passed 4/4, 8a4444da39).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 on CPython 3.12.10 (`./.venv/Scripts/python.exe`), plugin `tests.aa4_suite_netblock`; record checks are committed `.py.txt` scripts |
| **Config file** | `pyproject.toml` (never edited; owns basetemp) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file or node>` (orchestrator only; background if over a minute; never piped, never a basetemp option, never two pytest processes at once) |
| **Full suite command** | none in this phase (the governed suite is excluded by Q2/Q4). Phase-level run: the committed node runs of 57-03 (main 1397 passed, long 2 passed) |
| **Estimated runtime** | ~1450 seconds (main 759.55 s, long 683.93 s, as measured) |

---

## Sampling Rate

- **After every task commit:** that plan's record check (`--self-test`, then default mode); `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts pyproject.toml .gitignore CLAUDE.md` exits 0; `git diff --name-only | wc -l` prints 9; `git status --porcelain` count equals the pre-task count plus only files under the 57 directory.
- **After every plan wave:** `./.venv/Scripts/python.exe .planning/phases/56-records-dispatch-rule-55-summaries-roadmap-lines-full-sha/56-DISPATCH-CHECK.py.txt` prints `PROBLEMS 0`; every 57 check committed so far prints `PROBLEMS 0`.
- **Before verification:** all 57 checks `PROBLEMS 0`; the SC3 gate `--require-performed` prints `STATUS PERFORMED` and `PROBLEMS 0`; every node transcript has zero FAILED/ERROR lines for mapped nodes; SC2 and SC4 diffs exit 0; credential sweep and carry test passed.
- **Max feedback latency:** 60 seconds for record checks except the NYQUIST default (about 104 s); node runs in the background.

---

## Per-Task Verification Map

Requirement-level map; statuses as verified in `57-VERIFICATION.md` at 8a4444da39.

| Req / SC | Behavior | Test Type | Automated Command | File Exists | Status |
|----------|----------|-----------|-------------------|-------------|--------|
| LNYQ-01 / SC1 | Phase 52 N/A record cites its 12 commits and the empty code diff | record check + git | `57-NA-CHECK.py.txt --end HEAD` -> `PROBLEMS 0`, `--self-test` -> `SELF-TEST 14/14`; `git diff --quiet bffd09d275119bfbad71eee4a700ba918f02a707 994578fbfe -- src schemas tests` exits 0 | ✅ (57-01) | ✅ green |
| LNYQ-01 / SC4 | Phase 54 rests on P54_W4 (`55-CHECKPOINT-CLOSING-GATE.md:289-303`), no 54 row re-mapped; no edit under phases 52-54 | record check + git | `57-NA-CHECK.py.txt`; `git diff --quiet d37e54d481 HEAD -- .planning/phases/52-* .planning/phases/53-* .planning/phases/54-*` exits 0 | ✅ (57-01) | ✅ green |
| LNYQ-01 / SC2 | map covers all 37 rows (14 + 19 task, 1 + 3 manual-only), none omitted; each mapped node PASSED at a recorded commit | record check | `57-NYQUIST-CHECK.py.txt --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD` -> `ROWS 37 MAPPED 17 MEASURED 4 MIXED 3 RESIDUAL 13 GAPS 16`, `PROBLEMS 0`; `--self-test` -> `SELF-TEST 30/30` | ✅ (57-02, 57-04, 57-07, 57-09) | ✅ green |
| LNYQ-01 / SC2 | no code changed | git | `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts pyproject.toml .gitignore CLAUDE.md` exits 0 | ✅ | ✅ green |
| LNYQ-01 / D57-01 | every mapped node passes at the v6.3 run commit | existing tests | 57-03 runs at 21e17e4bf2: `1397 passed`, `2 passed`, ten record legs as pre-registered (EV 462e94c2b4) | ✅ (57-03) | ✅ green |
| LNYQ-01 / SC3 | record equals the packet's questions, answers verbatim, partial closes only named rows, typed answer stops; the checkpoint was performed | record check | `57-CHECKPOINT-NYQ-CHECK.py.txt --require-performed --base d37e54d4812bfa9b8b2bbd226bd65af0c672c2ae --end HEAD` -> `STATUS PERFORMED`, `PROBLEMS 0` (the SC3 gate, `57-SC3-GATE-RECORD.md`); `--self-test` -> `SELF-TEST 20/20`; `--rehearse` -> `REHEARSE 5/5` | ✅ (57-05, 57-08, 57-09, 57-10) | ✅ green |
| Dispatch | every 57 plan carries the permitted-paths section and cites the v6.3 dispatch rule | record check | `56-DISPATCH-CHECK.py.txt` -> `PLANS 14`, `PROBLEMS 0` | ✅ | ✅ green |
| Hygiene | no key-like text in new planning files | existing test | `tests/test_aa4_suite_credential_sweep.py` (with the carry test: `30 passed` at verification) | ✅ | ✅ green |
| Hygiene | v6.2 carry scan unmoved | existing test | `tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet`; `carried_at("HEAD")` reads 27 | ✅ | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] `57-NA-CHECK.py.txt` (57-01; hardened 57-08)
- [x] `57-NYQUIST-CHECK.py.txt` (57-02; hardened 57-07, 57-09)
- [x] node runs and transcripts (57-03), `57-NYQUIST-MAP.md` (57-04)
- [x] `57-CHECKPOINT-NYQ-CHECK.py.txt` and packet (57-05; hardened 57-08, 57-09, 57-10)
- Framework install: none.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Residual-row rulings | LNYQ-01 / SC3 | CLAUDE.md § Human checkpoints: only the developer can rule; never auto-approvable, never agent-authored | Performed 2026-11-19: four calls of the orchestrator's own AskUserQuestion, 16 of 16 `Accept as ruled residual`, recorded verbatim in `57-CHECKPOINT-NYQ.md` (8bcdc1a6bc) |

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency within the stated bounds (record checks; NYQUIST default about 104 s)
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** validated 2026-11-19 (orchestrator, from `57-VERIFICATION.md` passed 4/4; the SC3 gate per R57E-01)

> Correction (2026-11-19, orchestrator): the `--base` arguments in the SC2/SC3 rows were first written as the short sha `d37e54d481`; 57-NYQUIST-CHECK embeds the base string in the rendered map, so the short form prints `PROBLEM M2` / `PROBLEMS 1`. They now read the full sha, as every run actually used (found by the Phase 58 research).
