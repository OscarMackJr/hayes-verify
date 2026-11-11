---
phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling
plan: 25
subsystem: closing-gate
tags: [gap-closure, pass-1-aside, line-neutral-amendment]
requires: [51-24]
provides: [pass-1 records set aside, EMS record skeleton, 51-09/51-10 amended]
affects: [51-09, 51-10, 51-26, 51-28, 51-30]
key-files:
  created:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-SUITE-MISMATCH-PASS-1.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD-PASS-1.md
  modified:
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-09-PLAN.md
    - .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-10-PLAN.md
requirements-completed: []
duration: about 20 min
completed: 2026-11-11
---

# Phase 51 Plan 25: pass-1 records set aside; 51-09 and 51-10 amended line-neutrally

Implements R51-96, R51-98, R51-100, R51-101, R51-102 and R51-103, each cited by its own id. The
parent heading `## R51-99, gap-plan forks ...` in `51-RULINGS-EXECUTE.md` spans R51-99..R51-104;
later text cites R51-100..R51-104 by their own ids, and the rulings file is never rewritten.

**Execution note.** Both tasks were run by the orchestrator, not an executor: Task 1 was a few
byte-exact file operations and Task 2 is orchestrator-owned by the plan.

## Task 1 (R51-96)

- P0 `c9d56ce9f47583d62182efc795b85f8efb5407e0`; porcelain 270 with exactly ` M .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-PACKET.md` and `?? .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-SUITE-MISMATCH.md`.
- Ground truth reproduced before any write: mismatch blob `17bb4e550a7051d1fc9de432ce207d16b3a715e8`, sha256 `0fc5d9a3189b57d1d0b7db8f427bb470ace0159f1c3a24a63dec2c92f55b34d1`; EMS disk sha256 `f0b28623adf104f144097b4d03325f053706d11243c5e614ec8173cddf001c27`, HEAD blob `1c27d8c006b0adc67a394b2289b645848b77990a` (equal at `a01c5f0331`); skeleton `3eec12319b0629a7e683fae4049d321d1154d0ab` at `0bcb3aee08` and `bd406f0e99^`; packet disk blob `1d9484c231a7b481dd80338bf96fee20f0158d33`, HEAD blob `567a51fb3bf39b378d26d555aa4230846e8ad3ed`, sha256 `d46766034996d356b389a78c02a4e676c5d56d15b476eeff15cc08cb851216ae`.
- Backups in the scratchpad (`p51-25-*.bak`); script `p51-25-aside.py`: `os.replace` of the mismatch record to its PASS-1 name; byte copies from `git cat-file blob` through a temp file and replace. No `checkout --`, `restore`, `reset` or `stash`.
- `51-EMS-CHECK.py.txt` (no argument): `RECORD 1 NOT PERFORMED`, `RECORD 2 NOT PERFORMED`, `PROBLEMS 0`.
- Commit `33092e47a8705f587eb9ebd948ab6272954707be`: `A 51-EMS-RECORD-PASS-1.md`, `M 51-EMS-RECORD.md`, `A 51-SUITE-MISMATCH-PASS-1.md`.
- Verify: `('17bb4e550a7051d1fc9de432ce207d16b3a715e8', '1c27d8c006b0adc67a394b2289b645848b77990a', '3eec12319b0629a7e683fae4049d321d1154d0ab', False, None, True)`, exit 0. `git cat-file -e HEAD:.../51-SUITE-MISMATCH.md` exit 128; packet `git diff --quiet HEAD` exit 0, sha256 `d4676603...16ae`; `git diff --quiet P0 HEAD -- tests scripts src schemas` exit 0; porcelain 268.
- Packet and gate run (one background process): `77 passed in 163.45s (0:02:43)`.
- Credential sweep (second background process): `29 passed in 1.79s`.
- The `77 passed` run includes the 51-20..51-22 ruling-block tests. They read only fixed ruling ids and the ID_OUTCOMES claims, so over the new headings R51-93..R51-104 (the range heading `## R51-96..98` and the parent `## R51-99`) they pass trivially: the run shows that no fixed id lost its block, not that the new heading shapes were surveyed. The `## R51-99` parent opens a block for R51-99 spanning R51-100..R51-104; nothing fails on it today.

## Task 2 (R51-98, R51-100, R51-101, R51-102, R51-103)

- Backups: 51-09 sha256 `794605c8ea238f5ee0291c2211de218d1e145e241199c13d9e5cd9ca6560f478`, 51-10 sha256 `0faf2252d684aa690fa3e8f85c8c4f50d20616aa0e5a714618488a1638c0fc77`; script `p51-25-amend.py` (each OLD required exactly once in its line).
- Commit `70c8ed69eba8fb4e99c7b4f94723e7d2567dbc38`; numstat `5 5` (51-09) and `3 3` (51-10).
- `AMEND CHECK [('51-09-PLAN.md', True), ('51-10-PLAN.md', True)]`, exit 0. `grep -c "51-08's SUMMARY\|ledger of 51-08\|51-08-SUMMARY"` on 51-09 prints `0`. Porcelain 268.
- The 51-10 line 226 (T-51-74) amendment is the orchestrator's reading of R51-103, not a separate ruling; the plan-checker judged it within R51-103 in rounds 2 and 3.

### The eight amended lines

**51-09-PLAN.md line 51**

Old:

```
- The ledger of 51-08 holds `**Pre-registered collected at F:** <count>` and `**Registered run
```

New:

```
- The ledger of 51-30 holds `**Re-registered collected at the new F:** <count>` and `**Re-registered run
```

**51-09-PLAN.md line 65**

Old:

```
@.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-08-SUMMARY.md
```

New:

```
@.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-30-SUMMARY.md
```

**51-09-PLAN.md line 86**

Old:

```
    holds no dangling junction; S7 holds; `git log -1 --format=%s` names 51-08's SUMMARY commit.
```

New:

```
    holds no dangling junction; S7 holds; `git log -1 --format=%s` names 51-30's SUMMARY commit.
```

**51-09-PLAN.md line 186**

Old:

```
    - Either path: `git rev-parse HEAD` equals F; `git diff --quiet F -- scripts tests; echo EXIT=$?` prints `EXIT=0`.
```

New:

```
    - Either path: `git rev-parse HEAD` equals F; `git diff --quiet F HEAD -- scripts tests; echo EXIT=$?` prints `EXIT=0`; `git status --porcelain | wc -l` prints N0 on the equal path and N0+1 on the mismatch path, the one extra entry being exactly `?? .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-SUITE-MISMATCH.md`.
```

**51-09-PLAN.md line 224**

Old:

```
| T-51-66 | Tampering | silent re-run or list edit on a mismatch (D51-06) | mitigate | Task 3 acceptance: `git diff --quiet F -- scripts tests; echo EXIT=$?` prints `EXIT=0`; `tests/test_suite_shard_six_tools.py::test_the_v61_expected_ids_are_the_thirteen_kept_in_order` stays in the measured suite |
```

New:

```
| T-51-66 | Tampering | silent re-run or list edit on a mismatch (D51-06) | mitigate | Task 3 acceptance: `git diff --quiet F HEAD -- scripts tests; echo EXIT=$?` prints `EXIT=0`; `tests/test_suite_shard_six_tools.py::test_the_v61_expected_ids_are_the_thirteen_kept_in_order` stays in the measured suite |
```

**51-10-PLAN.md line 125**

Old:

```
    `test_review_packet_is_the_renderers_output`; a failure is a stop shown to the developer, never
```

New:

```
    `test_review_packet_is_the_renderers_output` (R51-103: on the mismatch path only, the one failure `test_the_committed_packet_passes_every_sweep` reading `blocks: quote SUITE-MISMATCH: git cat-file exited 128` is allowed, and only if the newest `**51-28 G2 clears after commit:**` line in `$PH/51-RED-OBSERVATIONS.md` reads `yes`); any other failure is a stop shown to the developer, never
```

**51-10-PLAN.md line 137**

Old:

```
    - Before the commit, the packet run's passed set includes `test_the_suite_figures_equal_the_measurement_record`, `test_review_packet_is_the_renderers_output` and `test_the_ems_section_quotes_the_committed_check_verdict`: `grep -c '^def test_the_suite_figures_equal_the_measurement_record\|^def test_review_packet_is_the_renderers_output\|^def test_the_ems_section_quotes_the_committed_check_verdict' tests/test_v61_closing_packet.py` prints `3`, and the run reads 0 failed.
```

New:

```
    - Before the commit, the packet run's passed set includes `test_the_suite_figures_equal_the_measurement_record`, `test_review_packet_is_the_renderers_output` and `test_the_ems_section_quotes_the_committed_check_verdict`: `grep -c '^def test_the_suite_figures_equal_the_measurement_record\|^def test_review_packet_is_the_renderers_output\|^def test_the_ems_section_quotes_the_committed_check_verdict' tests/test_v61_closing_packet.py` prints `3`, and the run reads 0 failed, or on the mismatch path exactly the one R51-103 sweep failure when the newest `**51-28 G2 clears after commit:**` line in `$PH/51-RED-OBSERVATIONS.md` reads `yes`; the post-commit verify still reads `6 passed`.
```

**51-10-PLAN.md line 226**

Old:

```
| T-51-74 | Repudiation | packet suite figures differing from the record | mitigate | Task 2 runs `tests/test_v61_closing_packet.py` to 0 failed before the commit, and Task 2's verify runs node ids `tests/test_v61_closing_packet.py::test_the_suite_figures_equal_the_measurement_record` and `tests/test_v61_closing_packet.py::test_the_suite_figure_judge_is_load_bearing` after it (`6 passed`) |
```

New:

```
| T-51-74 | Repudiation | packet suite figures differing from the record | mitigate | Task 2 runs `tests/test_v61_closing_packet.py` to 0 failed before the commit (R51-103: on the mismatch path at most the one sweep failure, and only with the 51-28 G2 line), and Task 2's verify runs node ids `tests/test_v61_closing_packet.py::test_the_suite_figures_equal_the_measurement_record` and `tests/test_v61_closing_packet.py::test_the_suite_figure_judge_is_load_bearing` after it (`6 passed`) |
```

## Deviations

- Task 1 was run by the orchestrator instead of an executor (see the execution note). No other deviation.

## Next

51-26 (FIG short blob ids, R51-94, R51-99).
