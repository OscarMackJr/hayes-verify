---
phase: 32-demo-1-acceptance-certification
plan: 01
subsystem: testing
tags: [replay, demo1b, leak-scope, skip-site, byte-identity, governance]

requires:
  - phase: 30
    provides: run_live_assessment composition and the retained-response replay provider
  - phase: 31
    provides: the sealed DEMO-1B package (not read by this plan) and the demo1b test-surface pins
provides:
  - tests/demo1b_sealed_package.py: sealed-path constants, absence predicate, pinned skip reason, digest helpers, skip_site_problems, leak_scope_problems (L1-L3)
  - tests/test_demo1b_live_package_replay.py: replay_run_directory driver and 12 always-on tests over a synthetic run
  - 32-RED-OBSERVATIONS.md: append-only ledger of every RED and GREEN observation
affects: [32-02, 32-03, 32-05]

tech-stack:
  added: []
  patterns:
    - "Replay under injected clock (two readings) and injected HEAD, each shown load-bearing and named in the report"
    - "Structural leak-scope check (AST) with planted controls instead of trust in prose"
    - "One sanctioned skip form, machine-checked; present-but-wrong fails"

key-files:
  created:
    - tests/demo1b_sealed_package.py
    - tests/test_demo1b_live_package_replay.py
    - .planning/phases/32-demo-1-acceptance-certification/32-RED-OBSERVATIONS.md
  modified:
    - tests/test_demo1b_phase30_governance.py

key-decisions:
  - "L2a ignores an assignment alias of the sealed name so L2b owns it alone; this keeps the two rules disjoint so L2b's disarm is observable"
  - "The tampered-body test carries an exit-code-only control (an identical report with replay_exit_code 14) because a tampered body is refused by other fields too, which would hide a disarm of the exit-code conjunct"
  - "The planted-leg for RED (i) changes the trailing newline of a copy of RESP-0001.json: the package is unchanged, so only a retained-file comparison can see it"

patterns-established:
  - "RED by disarming one named check, restore, compare sha256 (scratch harness kept outside the repository)"

requirements-completed: []  # ACCEPT-01's mechanism is built here; the named test over the real package is 32-02's

duration: ~3h (dominated by the 56-minute DEMO-0 sampling run)
completed: 2026-10-02
---

# Phase 32 Plan 01: Offline replay driver and hygiene pins Summary

**An offline replay driver that reproduces a synthetic run's package and every retained RESP json and body byte for byte under an injected two-reading clock and injected HEAD, plus the skip-site and leak-scope checks that keep a skip from reading as a pass and retained content out of any printout.**

## Baseline

N0 (`git status --porcelain | wc -l`) at start: **265** (required 265). After every commit: 265, `evidence` untracked count 0, protected-path diff `EXIT=0`.

## Tasks and commits

| Task | Commit | Files |
| ---- | ------ | ----- |
| 1. Sealed-package helper and hygiene pins | `5e748c7c00` | `tests/demo1b_sealed_package.py`, `tests/test_demo1b_live_package_replay.py`, `tests/test_demo1b_phase30_governance.py`, ledger |
| 2. Replay driver and identity proof | `62cd6806f6` | `tests/test_demo1b_live_package_replay.py`, `tests/test_demo1b_phase30_governance.py`, ledger |
| 3. Refusals, hygiene, leak-scope self-check | `f598ae25e0` | `tests/test_demo1b_live_package_replay.py`, ledger |

Governance dict: 18 entries became 20; each edit was additive (7, then 3 added lines, 0 removed). No `src/` file edited.

## Pytest summary lines (verbatim)

- Task 1 RED/GREEN: each RED `1 failed` (see ledger); replay file `4 passed in 0.10s`; verify run `46 passed in 25.12s`.
- Task 2: first GREEN `8 passed in 55.60s`; verify run `50 passed in 79.58s (0:01:19)`.
- Task 3: first GREEN `12 passed in 70.46s (0:01:10)`; final `12 passed in 69.41s (0:01:09)`; P32-S1 `42 passed in 24.59s`.
- P32-S2 (1): `92 passed in 56.20s` (profile boundaries, run-record sink, credential sweep, DEMO-1A certification).
- P32-S2 (2): `1119 passed in 3382.25s (0:56:22)` (all `tests/test_demo0_*.py`).

## RED evidence

Twelve per-check REDs (4 per task), each a failing assertion of the named test (none an import, collection or missing-file error), each followed by a restore whose sha256 equals the pre-mutation backup. All entries are in `32-RED-OBSERVATIONS.md`.

## Deviations from Plan

### Auto-fixed Issues

None to code under Rules 1-3. Items worth the reader's attention:

**1. [Plan interpretation] Exit-code-only control in `test_a_tampered_retained_body_fails_the_replay`**
- **Found during:** Task 2 RED (iv) design.
- **Issue:** the plan's RED (iv) disarms `identity_holds`' exit-code conjunct and expects the tamper test to fail. A tampered body also changes the package and the retained set, so every other conjunct already refuses identity and the disarm would be invisible.
- **Fix:** the test additionally asserts that an otherwise identical report with only `replay_exit_code` changed to 14 is refused. RED (iv) then fails for its own reason.
- **Commit:** `62cd6806f6`.

**2. [Plan interpretation] A trailing-byte planted leg in the byte-for-byte test**
- RED (i) says "plant one changed byte in a copy of a synthetic `.json`". The test therefore carries that leg (trailing newline replaced by a space, valid JSON, package unchanged) and asserts exactly `RESP-0001` is reported unequal.

**3. [Process] First P32-S2(2) attempt stopped by the background time limit**
- My own 50-minute limit stopped the DEMO-0 run at about 90 percent with no summary line. It was rerun from the start with a longer limit; the recorded line is the rerun's.

**4. [Process] One forbidden-command attempt, blocked before it ran**
- I issued a bare `python3` call (a stray heredoc probe) once. The guard hook denied it; nothing executed. No `git clean`, `reset`, `stash`, `checkout --` or `restore` was attempted. No `ruff check --fix` or repo-wide ruff was run.

**5. [Environment] RED (ii) of Task 3 left one OS-temp directory by design**
- The mutation holds the temporary directory open; the one resulting `demo1b-replay-*` directory in OS temp was removed by hand afterwards. Final `ls "$TEMP" | grep -c "demo1b-replay-"` is 0.

## Auth gates

None.

## Known Stubs

None.

## Notes for later plans

- RED (iii) of Task 2 mutates the clock that also builds the synthetic source run, so its failing assertion is the `start != finish` guard, not the injected-clock comparison; the test still fails for the disarmed clock.
- `replay_run_directory` reports a missing replayed package as pointer `/package`, which `report_content_problems` rejects by design (a failing report is not digest-only valid).
- L1, L2a and L2c have planted controls only, no disarm RED (T-32-07 states this).

## Threat Flags

None. No new network endpoint, auth path, file access outside the replay's own OS temp directory, or schema at a trust boundary. The driver and helper reach no network-capable module (pinned by `test_demo1b_network_capable_imports_are_confined`, green).

## Final state

`git status --porcelain | wc -l` after the summary commit: 265. `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md` untouched.

## Self-Check: PASSED

Files present: `tests/demo1b_sealed_package.py`, `tests/test_demo1b_live_package_replay.py`, `.planning/phases/32-demo-1-acceptance-certification/32-RED-OBSERVATIONS.md`. Commits `5e748c7c00`, `62cd6806f6`, `f598ae25e0` present in the log.
