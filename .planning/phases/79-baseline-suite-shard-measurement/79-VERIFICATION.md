---
phase: 79-baseline-suite-shard-measurement
verified: 2026-12-09T21:10:00Z
status: passed
score: 4/4 roadmap success criteria verified (CLBASE-01, CLBASE-02 satisfied)
overrides_applied: 0
warnings:
  - id: V79-W1
    summary: "CHECK79 --check-record and --classify no longer run clean at HEAD: C79-M (56115cdeb7) changed tests/suite_shards.json, which 79-PREREG.json pins by sha256 (724a88ce...). Re-run at HEAD: --check-record PROBLEMS 1, --classify FINDINGS 5 (the extra line is P79.pin). Nothing in the phase discloses this."
  - id: V79-W2
    summary: "SUITE-MEASURE-PHASE-79.json lists the 4 unruled findings under known_failed_ids and names neither R79-03 nor the findings. Its tool-written statements (baseline RS3, demo0_pass) are boilerplate and do not describe this run. The disclosure is only in 79-RULINGS.md and 79-03-SUMMARY.md."
---

# Phase 79: Baseline Suite & Shard Measurement Verification Report

**Phase Goal:** Before any v7.1 source or test edit, the governed six-shard suite runs once at a frozen commit. The
orchestrator runs it in the background, and the expected reds are pre-registered in a committed record before the
first shard starts. The per-shard seconds are measured, and `SUITE-SHARD-PROCEDURE.md` § Re-sharding rule applies if
any shard reaches 3600 s (Q5; R72-E23).
**Verified:** 2026-12-09
**Status:** passed (two non-blocking warnings)
**Re-verification:** No. This is the initial verification.

Method: I recomputed every figure from the scratch evidence in `C:/temp/v71-p79/` and from git. I did not take
figures from the SUMMARY files. I re-ran CHECK79 (`--check-record`, `--self-test`, `--freeze`, `--classify`) and the
79-03 helper checks (`79-03-seconds.py`, `79-03-onlyfigures.py`, `79-03-subset.py`); all of them only read. I also ran
one targeted file, `tests/test_suite_shard_partition.py`, in the background with `-p tests.aa4_suite_netblock` after
`ps -W` printed 0. My scratch outputs are `C:/temp/v71-p79/79-verify-independent.py`, `79-vfy-*.txt`.

## Goal Achievement

### Observable Truths (ROADMAP § Phase 79 success criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | SC1: `git diff --quiet 45ea4b20c0 <frozen> -- src tests scripts` exits 0. The pre-registration is an ancestor of the frozen commit. It lists R66-C01..C12, the two DEMO0-TIMEOUT ids as `subprocess.TimeoutExpired` only, and the 72-10 CLASS findings carried forward. | VERIFIED | `DIFF=0` for FROZEN1 4d73c2a404. `git rev-list 4d73c2a404 \| grep -cx 4d73c2a404` prints 1 (C79-P is the frozen commit itself). Its name-status is exactly two `A` lines, PREREG.json and CHECK79. 79-PREREG.json covers all 12 R66 ids: the 10 REBASELINED ones are in `expected_red`, and C07/C08 are in `expected_pass`, which matches `.planning/v6.6-RULED-REDS.json` (`disposition FIXED`, `expected_outcome PASSED`). The 2 DEMO0 ids are in `expected_red_timeout_only` with `signature subprocess.TimeoutExpired`. The 72-10 CLASS findings, the three GONE nodes in 72-COMPARE.md:168-170, are in `expected_absent`, their rename targets are in `expected_pass`, and the RERUN node is under `watch`. Re-run: `--freeze` printed `FREEZE_OK`, BLOB_EQUAL True. |
| 2 | SC2: the committed node record and CLASS output list every red as pre-registered or as a named baseline finding. Each finding is held for Phase 80. No commit lands while a shard runs. | VERIFIED | Independent parse of the six counted outputs: 9997 result lines, 9997 unique nodes, 15 FAILED, 1 SKIPPED, 0 ERROR/XFAIL/XPASS. The junit cross-check gives 9997 cases, 15 failures and 1 skip. Classification: 11 PRE (R66-C01..06, C09..12, R71-E1), 4 FINDING, 1 KNOWN_SKIP, `UNCLASSIFIED 0`. The 4 FINDING lines in 79-BASELINE-FINDINGS.md § Baseline findings for the Phase 80 sitting equal CHECK79's. 79-WREG-BASELINE.txt matches the outputs line for line; the only difference is the skip-reason suffix. Re-running `--classify` reproduces 79-03-class-pass-1.txt (sha256 d7a92a58...) apart from one line (see V79-W1). No commit falls in PASSSTART 1796835226 .. LASTEND 1796845664, on any ref (`git log --all` and the reflog). The first commit after the run is 0f3c05ca69 at 1796845839. |
| 3 | SC3: the three store legs of `tests/test_demo5_real_render.py` show PASSED, not skipped (OA-D7810). | VERIFIED | `grep -c` of the three exact `PASSED tests/test_demo5_real_render.py::...` lines in 79-WREG-BASELINE.txt prints 3, and shard-1.txt is the same. They are not in the SKIPPED set; the only skip is the known_skip `test_demo1a_run_entrypoint` node. |
| 4 | SC4: `tests/suite_shards.json` carries the measured seconds. `test_suite_shard_partition.py` (`ceiling_problems == []`) and `test_suite_shard_six_measurement.py` pass. The D40-14 stop applies only after a re-run. | VERIFIED | Re-run `79-03-seconds.py` gives `SECONDS_MATCH 6`. The manifest seconds 545.67 / 1037.48 / 3584.91 / 1472.22 / 923.44 / 2663.63 equal the six summary lines, and `unsharded_collected` is 9997. Re-run `79-03-onlyfigures.py` against FROZEN1's manifest (`FL_EQUAL`) gives `ONLY_FIGURES`. `git diff --name-only 4d73c2a404 HEAD -- src tests scripts` lists only `tests/suite_shards.json`, and SCRIPTS_EXIT=0. My run of `tests/test_suite_shard_partition.py`: `EXIT=0`, `11 passed`; it includes `test_every_measured_shard_is_under_the_sixty_minute_ceiling`, the shape test and the partition test. In the 79-03 verify set, `test_suite_shard_six_measurement.py` and partition: 29 PASSED, 0 FAILED. The largest shard is 3584.91 s, under 3600, so the Re-sharding rule did not fire and D40-14 does not apply. |

**Score:** 4/4

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `79-PREREG.json` | pre-registration, `record_kind V71_P79_PREREGISTRATION` | VERIFIED | sha256 43fb8e3a... equals the 79-01 value. Unchanged since FROZEN1 (FROZEN_BLOBS_EXIT=0). |
| `79-PREREG-CHECK.py.txt` | CHECK79: self-test, check-record, classify, freeze | VERIFIED | sha256 4094a874... Self-test re-run gives `SELF-TEST 26/26`. CLASS72 pin `834ba514...` is present (count 1). |
| `79-RUN-RECORD.md` | run record | VERIFIED | Every listed sha256 (6 txt, 6 xml, collect-whole, collect-check, union-check) recomputes equal. |
| `79-WREG-BASELINE.txt` | node record, 6 `# command:` blocks | VERIFIED | 6 `# command:` lines. 9997 node lines equal the outputs. |
| `79-BASELINE-FINDINGS.md` | every red's class, Phase 80 findings, 72 comparison, seconds vs 72-10, keep-awake restated | VERIFIED | The sections are present at :34, :62, :85, :396 and :412. |
| `.planning/suite-runtime/SUITE-MEASURE-PHASE-79.json` | measure-record record | VERIFIED (see V79-W2) | `run_commit` is FROZEN1, pass 1. Shard seconds and collected counts equal the outputs. `known_failed_ids` equals the 15-id R79-03 json. |
| `tests/suite_shards.json` | measured seconds | VERIFIED | `"measured": true`. Only figures changed. |
| `79-RULINGS.md` | R79-03 | VERIFIED | Byte-equal to `$SP/79-RULINGS.md` (`cmp`). Committed b68c8bad61 at 1796846855, after LASTEND. |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| CHECK79 | 72-WREG-CLASSIFY.py.txt | runpy, sha256 pin | WIRED | The pin string is present, and the self-test `pin: CLASS72` case passes. |
| PREREG expected_red | v6.6-RULED-REDS.json | `--check-record` | WIRED at FROZEN1 | `$SP/79-01-check-record.txt` reads `PROBLEMS 0`. At HEAD it prints `PROBLEMS 1`, only the suite_shards.json pin (V79-W1). |
| RUN-RECORD | pass-1 outputs | sha256 | WIRED | All recomputed equal. |
| FINDINGS FINDING lines | CHECK79 classify | set equality | WIRED | The 4 equal the 4 in the re-run, excluding the pin line. |
| measure-record bound call | `$SP/79-03-failed-pass-1.json` | V62 rebound in `main.__globals__` | WIRED | `79-03-bound.py` rebinds only `V62_EXPECTED_FAILED_IDS`, in memory, for one call. `BOUND_INPUTS_SAME 6`, exit 0. |
| suite_shards.json seconds | six summary lines | `79-03-seconds.py` | WIRED | `SECONDS_MATCH 6`, re-run by the verifier. |

### Data-Flow Trace (Level 4)

Not applicable. There is no rendering artifact. Figures were traced from the output files to the manifest and the
record instead; see SC4.

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Frozen tree has no src/tests/scripts change from base | `git diff --quiet 45ea4b20c0 4d73c2a404 -- src tests scripts` | exit 0 | PASS |
| Freeze proof | CHECK79 `--freeze 4d73c2a404...` | `FREEZE_OK` | PASS |
| Self-test | CHECK79 `--self-test` | `SELF-TEST 26/26` | PASS |
| Classification reproduces | CHECK79 `--classify ... --compare72 72-WREG-FINAL.txt` | same 4 findings and COUNTS; one extra P79.pin line | PASS (V79-W1) |
| Seconds bound to outputs | `79-03-seconds.py` | `SECONDS_MATCH 6` | PASS |
| Only figures changed | `79-03-onlyfigures.py 79-03-manifest-FL.json` | `ONLY_FIGURES` | PASS |
| Verify set kept the baseline | `79-03-subset.py` | `SUBSET_SAME 986` | PASS |
| Ceiling, shape and partition over the measured manifest | pytest `tests/test_suite_shard_partition.py` (background, netblock) | `EXIT=0`, 11 passed | PASS |
| No commit during the pass | `git log --all` / reflog vs PASSSTART..LASTEND | 0 commits | PASS |
| No TimeoutExpired, no KP events | grep over the six outputs; `pass-1/kp-*.txt` | 0 each; `read ok events 0` x6 | PASS |
| Keep-awake | `79-keepawake.log`; `grep -c powercfg` | 210 lines (1 x 2147483648, 209 x 2147483651); powercfg 0; script sha256 7428e356... | PASS |
| Command log | `79-commands.txt` | 14 lines: 7 collect, 6 shards, 1 verify set. 14 carry the netblock, 0 carry basetemp, 0 lack the venv interpreter. | PASS |

### Probe Execution

Not applicable. No `scripts/*/tests/probe-*.sh` is declared by the phase.

### Threat-model audit (every `mitigate` row, all three plans)

The threat_model was taken from the last block of each plan. There are 38 rows; T-79-SC is `accept`, so 37 are
`mitigate`. For each one I checked that the named check exists and that its output shows it was run:

- **79-01, T-79-01..10.** Covered by `79-01-freeze.txt` (FREEZE_OK, ANC 1, two A lines), `79-01-check-record.txt`
  (PROBLEMS 0), `79-01-selftest.txt` (26/26, including the timeout_not_timeout, interpreter, pin and rulings cases),
  `79-01-start.txt` (RULINGS_SHA256_FILLED, RULINGS_TRACKED), `79-01-precheck.txt` (STORE_OK, BASEDIFF_EXIT=0),
  `79-01-keysweep.txt` (EXIT=0, 1 passed) with `79-01-unreadable.txt` (UNREADABLE_SAME), and the rehearsal (FINDINGS 3,
  INFO CHANGES 0, as pre-registered). All are present, and their values are as the mitigations state.
- **79-02, T-79-11..26.** I found no persisted PRECHECK_OK log per launch. The evidence is structural instead:
  `79-prelaunch.sh` appends a shard command to `79-commands.txt` only after `grep -qx PRECHECK_OK`, and all 6 shard
  lines are present. The rest is present: NOCOMMIT pass-1 0, `.exit` files, STORELEG 3, netblock 14/14, basetemp 0,
  venv interpreter on every line, powercfg 0, and union-check UNION_OTHER 0.
  - T-79-21 (Part A) did not apply, because there was no reshard.
  - T-79-17 and T-79-25 were not triggered. Task 2 is recorded as "not triggered; not performed".
- **79-03, T-79-27..38.** Present: FINDINGS_EQUAL, FROZEN_BLOBS_EXIT=0 (re-run), store-leg count 3, NEGATIVE_CONTROL 4/4
  with BOUND_INPUTS_SAME 6, SECONDS_MATCH 6 and ONLY_FIGURES (re-run), SCRIPTS_EXIT=0 (re-run), CEILING [] with the
  partition test passing (re-run), SUBSET_SAME 986 (re-run), COMMITS_AT_OR_BEFORE_LASTEND 0 (recomputed), and on the
  last command line netblock 1 and basetemp 0.
  - T-79-30's gate, FAILED_SET_MATCHED, did not pass. It printed `FAILED_SET_UNMATCHED 4`, which was the STOP. The
    write went ahead only under the developer ruling R79-03, which is recorded. The script was not edited, and its
    unmatched output is kept as evidence.

**Result:** no `mitigate` row lacks a named, existing and executed check.

### Checkpoints and rulings

- **Checkpoints.**
  - 79-02 Task 2 (`checkpoint:human-verify`, blocking) is the only checkpoint task in the three plans. It is recorded
    as "not triggered; not performed" in 79-RUN-RECORD.md and 79-02-SUMMARY.md, and its triggers indeed did not fire:
    max 3584.91 s, TimeoutExpired 0, KP events 0, store legs 3 PASSED.
  - 79-01 and 79-03 have no checkpoint task.
- **Planning rulings.** R79-01, R79-01a and R79-02 are recorded with the question, the options and the verbatim
  selection.
- **R79-03 scope.** The ruling's question named only the manifest-write route. The effect recorded is:
  - the in-memory rebind of `V62_EXPECTED_FAILED_IDS` to pass 1's full 15-id failed set, for the measure-record call.

  The code matches that effect:
  - `79-03-failed-r7903.py` reads the 15 from the counted outputs.
  - It still refuses ERROR > 0 and unknown skips.
  - `79-03-bound.py` rebinds only V62, only in memory.
  - Nothing under `scripts/` changed.

  No disposition of the 4 findings was recorded anywhere: FINDINGS.md, RULINGS.md and both SUMMARYs say they stay open.
  The binding stays inside the scope of the question.
- **R79-03 authenticity.** It is recorded as asked by the orchestrator's own AskUserQuestion in the main session. The
  repository cannot prove that; the orchestrator's own transcript is the evidence.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|-------------|-------------|--------|----------|
| CLBASE-01 | 79-01, 79-02, 79-03 | Baseline at a frozen commit before any v7.1 src/test edit, run in the background by the orchestrator, reds pre-registered, no commit mid-shard, store legs PASSED | SATISFIED | SC1-SC3. Every enforcement bullet in REQUIREMENTS.md:53-59 was re-checked. |
| CLBASE-02 | 79-02, 79-03 | Per-shard seconds recorded as measured; Re-sharding rule if ≥3600 s; manifest carries the measured seconds; partition, ceiling and six-measurement tests | SATISFIED | SC4. The reshard did not fire (max 3584.91). Shard-1 is measured at 545.67 s with 303 collected (GI-07(a)). The R72-E23 "measurement alone" question is deferred to the Phase 80 sitting by design (79-CONTEXT § deferred). |

No orphaned requirement: REQUIREMENTS.md maps only CLBASE-01 and CLBASE-02 to Phase 79, and both are claimed. The
REQUIREMENTS.md and ROADMAP.md checkboxes are still unticked. That is for the orchestrator; I did not touch them.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| all phase-79 files and `tests/suite_shards.json`, `SUITE-MEASURE-PHASE-79.json` | - | TBD/FIXME/XXX | none found | - |
| `79-PREREG.json` `sources` pin on `tests/suite_shards.json` | - | a pin invalidated by the phase's own later commit C79-M | WARNING (V79-W1) | CHECK79 can no longer reproduce its committed output at HEAD without an extra P79.pin finding. A Phase 83 reuse must check out FROZEN1's manifest or account for the pin. |
| `SUITE-MEASURE-PHASE-79.json` | `known_failed_ids`, `statements` | tool-written text that does not describe this run | WARNING (V79-W2) | A later reader could take `known_failed_ids` as an accepted-red list. The record itself carries no R79-03 marker. |

### Informational (not gaps)

- The 4 baseline findings (R66-C07, R66-C08, and the two `test_run_service_retained_gates` nodes) are listed in
  79-BASELINE-FINDINGS.md § Baseline findings for the Phase 80 sitting. They are open and unruled, by design.
- `tests/test_suite_shard_six_measurement.py` judges the Phase 40 record, not Phase 79's figures. SC4 only requires
  that it pass, which it does. Only the partition file's ceiling test reads the live manifest.
- 79-RUN-RECORD.md and 79-02-SUMMARY.md say "no 79-RULINGS.md". That was true when 79-02 closed; R79-03 created the
  file later in 79-03, and the opening of 79-RULINGS.md explains this.
- Shard-3 has 15.09 s of headroom below 3600 s.
- The run used the real working tree, which holds untracked Wave 2D files under `src/` and `tests/` (disclosed in
  79-RUN-RECORD.md). The frozen-commit diff gate covers tracked content only, as the SC defines it.

### Human Verification Required

None.

### Gaps Summary

No blocking gap. All four roadmap success criteria and both requirements hold on recomputed evidence.

There are two warnings, and both concern what the committed records say after the run, not the baseline itself:

- **V79-W1.** CHECK79's source pin on `tests/suite_shards.json` was invalidated by C79-M, and nothing discloses it.
- **V79-W2.** The measure-record JSON names the 4 unruled findings under `known_failed_ids` and does not say why.

Each can be closed by a one-line disclosure in a later record. The likely home for both is Phase 80, since it already
takes the 4 findings, or the Phase 83 comparison plan.

---

_Verified: 2026-12-09_
_Verifier: Claude (gsd-verifier)_
