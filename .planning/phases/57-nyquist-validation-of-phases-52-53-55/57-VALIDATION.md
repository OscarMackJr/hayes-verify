---
phase: 57
slug: nyquist-validation-of-phases-52-53-55
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-11-19
---

# Phase 57 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Source: `57-RESEARCH.md` § Validation Architecture. Records-only phase (Q6): no test is added; every check below
> is an existing test or a committed `.py.txt` record check created inside this phase's directory.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 on CPython 3.12.10 (`./.venv/Scripts/python.exe`), plugin `tests.aa4_suite_netblock`; record checks are committed `.py.txt` scripts |
| **Config file** | `pyproject.toml` (never edited; owns basetemp) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file or node>` (orchestrator only; background if over a minute; never piped, never `--basetemp`, never two pytest processes at once) |
| **Full suite command** | none in this phase (the governed suite is excluded by Q2/Q4). Phase-level run: the committed node groups G1-G7, serial, background |
| **Estimated runtime** | ~2400-3300 seconds (G1-G7; G7 alone measured 1244.12 s) |

---

## Sampling Rate

- **After every task commit:** that plan's record check (`--self-test`, then default mode); `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts pyproject.toml .gitignore CLAUDE.md` exits 0; `git diff --name-only | wc -l` prints 9; `git status --porcelain` count equals the pre-task count plus only files under the 57 directory.
- **After every plan wave:** `./.venv/Scripts/python.exe .planning/phases/56-records-dispatch-rule-55-summaries-roadmap-lines-full-sha/56-DISPATCH-CHECK.py.txt` prints `PROBLEMS 0`; every 57 check committed so far prints `PROBLEMS 0`.
- **Before verification:** all 57 checks `PROBLEMS 0`; every node group transcript has zero FAILED/ERROR lines for mapped nodes; SC2 and SC4 diffs exit 0; credential sweep and carry test passed.
- **Max feedback latency:** 60 seconds for record checks; node groups run in the background.

---

## Per-Task Verification Map

Requirement-level map (task ids are bound by the plans; the planner fills the task column).

| Req / SC | Behavior | Test Type | Automated Command | File Exists | Status |
|----------|----------|-----------|-------------------|-------------|--------|
| LNYQ-01 / SC1 | Phase 52 N/A record cites its 12 commits and the empty code diff | record check + git | `57-NA-CHECK.py.txt` -> `PROBLEMS 0`, `--self-test` -> `SELF-TEST n/n`; `git diff --quiet bffd09d275119bfbad71eee4a700ba918f02a707 994578fbfe -- src schemas tests` exits 0 | ❌ W0 (57-01) | ⬜ pending |
| LNYQ-01 / SC4 | Phase 54 rests on P54_W4 (`55-CHECKPOINT-CLOSING-GATE.md:289-303`), no 54 row re-mapped; no edit under phases 52-54 | record check + git | `57-NA-CHECK.py.txt`; `git diff --quiet d37e54d481 HEAD -- .planning/phases/52-* .planning/phases/53-* .planning/phases/54-*` exits 0 | ❌ W0 (57-01) | ⬜ pending |
| LNYQ-01 / SC2 | map covers all 37 rows (14 + 19 task, 1 + 3 manual-only), none omitted; each mapped node PASSED at a recorded commit | record check | `57-NYQUIST-CHECK.py.txt --base <B> --end <EV>` -> `ROWS 37` ... `PROBLEMS 0`; `--self-test` | ❌ W0 (57-02, 57-04) | ⬜ pending |
| LNYQ-01 / SC2 | no code changed | git | `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts pyproject.toml .gitignore CLAUDE.md` exits 0 | ✅ | ⬜ pending |
| LNYQ-01 / D57-01 | every mapped node passes at the v6.3 run commit | existing tests | node groups G1-G7, transcripts committed (57-03) | ❌ W0 (57-03) | ⬜ pending |
| LNYQ-01 / SC3 | record equals the packet's questions, answers verbatim, partial closes only named rows, typed answer stops | record check | `57-CHECKPOINT-NYQ-CHECK.py.txt` -> `PROBLEMS 0`; `--self-test`; `--rehearse` | ❌ W0 (57-05) | ⬜ pending |
| Dispatch | every 57 plan carries the permitted-paths section and cites the v6.3 dispatch rule | record check | `56-DISPATCH-CHECK.py.txt` -> `PROBLEMS 0` | ✅ | ⬜ pending |
| Hygiene | no key-like text in new planning files | existing test | `tests/test_aa4_suite_credential_sweep.py` (final node group, after the 57 files are committed) | ✅ | ⬜ pending |
| Hygiene | v6.2 carry scan unmoved | existing test | `tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet`; `carried_at("HEAD")` reads 27 | ✅ | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] `57-NA-CHECK.py.txt` (57-01)
- [ ] `57-NYQUIST-CHECK.py.txt` (57-02)
- [ ] node list and run transcripts (57-03), `57-NYQUIST-MAP.md` (57-04)
- [ ] `57-CHECKPOINT-NYQ-CHECK.py.txt` and packet (57-05)
- Framework install: none.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Residual-row rulings | LNYQ-01 / SC3 | CLAUDE.md § Human checkpoints: only the developer can rule; never auto-approvable, never agent-authored | blocking `checkpoint:human-verify` (57-06, `autonomous: false`); the orchestrator's own `AskUserQuestion`, one question per residual row, answers recorded verbatim; until performed the record says NOT PERFORMED |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60s for record checks
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
