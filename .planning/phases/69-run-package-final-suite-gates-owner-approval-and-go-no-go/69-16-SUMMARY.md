---
phase: 69-run-package-final-suite-gates-owner-approval-and-go-no-go
plan: 16
subsystem: fetch output / final-suite preconditions
tags: [gap-closure, seam, fetch, rename-retry, R69-14, R69-15, R69-16]
requires: [69-15]
provides: [PermissionError-only bounded retry on the fetch output rename, Phase 69 seam naming src/hayes_verify/riskmvp_fetch.py, shard-6 collected 3485 / unsharded 9535]
affects: [69-11 re-dispatch]
key-files:
  created: []
  modified:
    - .planning/v6.6-DISPATCH-RULE.md
    - tests/test_v66_gate_records.py
    - tests/test_riskmvp_fetch.py
    - tests/suite_shards.json
    - src/hayes_verify/riskmvp_fetch.py
completed: 2026-12-04
---

# Phase 69 Plan 16: fetch output rename retry gap closure Summary

The final `set.partial -> set` rename in `fetch_retained_set` is now retried on `PermissionError` only. It makes 8
attempts with waits 0.05, 0.1, 0.2, 0.4, 0.8, 1.0, 1.0 s (R69-15 (4)). After the eighth attempt it refuses
`FETCH_OUTPUT_REFUSED` with detail `rename`, as before. Any other OSError is not retried, and the `finally` cleanup is
unchanged. One new node proves this: it was red by AssertionError against the HEAD source and is green after the fix.
The Phase 69 seam names the file in the R69-11 form (R69-15 (1)), with the amendment sentence the developer adopted as
R69-16 (1). The gate constant is split over two physical lines (R69-16 (2)). The shard manifest records 3485 / 9535
(R69-15 (2)).

Agent text rules nothing in this record. Each agent pick is labelled "Agent pick (not a ruling)".

## Fixed values

- P0 = `dfa8c9f310c532a2a9a57a08f8d0cd2007057e61`
- PLANS_COMMIT = `31ebd7586039d989c4fc22150be1a9bc2d353d2d`
- PLAN_BASE = `0a8452c633d161ce4a6de341a94fcf1ef69187d0`. This is the 69-16 PLAN commit. The PLAN's sha256 is
  `ab04b796436c9468450eea2fd34f93096d90a7f986869c47d5e09d4210673666`, equal to its committed blob.
- C69-X = `8f1422634498d1d61519e68d56e8240271612ca4`; C69-K = `a132b9e4a697dd3f486d2f5f168e50bfef25c2da` (both unchanged)
- Rulings carried: R69-14 `1742f53d60e3292d7be3e283c73255933359cfd8`, R69-15 `43d621c0928815d376abf6cb279fc7b7cc6dfea7`,
  R69-16 `240415566a7c093f50aa21d6355ae74c2ce662aa`.

Start facts. The plan's § Fixed values were written at HEAD `43d621c092`. The orchestrator stated the start delta
before dispatch, and I verified it: exactly two commits had landed since then, R69-16 `240415566a` (touching only
`69-EXECUTE-RULINGS.md`) and the PLAN commit `0a8452c633` (adding only `69-16-PLAN.md`). So
`git diff --name-only b54ffa9d66 HEAD` printed those two paths. Every other fixed value matched exactly:
- every ancestry count was 1 (PLANS_COMMIT, C69-X, C69-K, C69-SG, C69-P, R69-14, R69-15, R69-16, b54ffa9d66);
- the commit-window count was 0;
- `git log --format=%H a132b9e4a6..HEAD -- . ':!.planning'` printed C69-P then C69-SG;
- all five file sha256 values and sizes matched, with 0 CR in each, as did CHECK66 `ebeaef91...7a70`, 69-WREG-EXPECTED
  `e0f0de5b...7df7` and CLASS69 `8417c01e...2c8a`;
- `src/hayes_verify/riskmvp_fetch.py` is absent from V66BASE, line 744 was `temp.rename(out)`, shards line 4 was 9534
  and line 352 was 3484, and the rule's path count was 2;
- the porcelain count was 268 and origin/main was `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.

Every EXACT extract matched its pre-registered sha256:

| Extract | Size | sha256 |
|---|---|---|
| 69-16-gate-before | 192 B | `9ed7e1570e2b01d16dae29b647b1fa41916f9fbc6bbb2580c95aa2b66caf7531` |
| 69-16-gate-after | 20 B | `e278370f04441d371e0774aed41a0195b75cd5def4edda720894a295a1c104ad` |
| 69-16-rule-amendment | 997 B, no `<` | `6def5e7d409f7abb9634ffe1d05b25fe31a56663ea2b202673862c44e19a120f` |
| 69-16-src-helper | 1031 B | `179c48f2665855df12268d6fb1d92ea9683899e8368a10e4c556424a77597f9e` |
| 69-16-test-append | 3461 B | `89c74f60aa0506552d0eac8df97988ec2eba8424dff02302926a6b8e4469635d` |
| 69-16-apply.py | 7132 B, `../ems` count 0 | `d714705134b2c2a7774584837d8a6f71970b25bd417ff62deedbcd0f8be893af` |

The five before-bytes files (`$SCRATCH/69-16-{rule,gate,test,shards,src}.before.bytes`) were taken from
`git show "$PLAN_BASE":<path>`, and each was `cmp`-equal to the tree. No restore was ever needed.

## Commits

| Id | Hash | Name-status | Subject |
|---|---|---|---|
| C69-SA2 | `5b9692d1de73948586648da199a9577bce339638` | `M .planning/v6.6-DISPATCH-RULE.md` | docs(69-16): Phase 69 seam names src/hayes_verify/riskmvp_fetch.py in place, with amendment (R69-14, R69-15) |
| C69-SG2 | `70500b321cdc52f0a31c7864b403f051224fc500` | `M tests/test_v66_gate_records.py` | test(69-16): the Phase 69 seam constant names src/hayes_verify/riskmvp_fetch.py (R69-15) |
| C69-FT | `fc14832f24a66b5ede0ff680cce2774db52f6d40` | `M tests/suite_shards.json`, `M tests/test_riskmvp_fetch.py` | test(69-16): the fetch output rename retries only a PermissionError within the ruled waits (RED; R69-14, R69-15) |
| C69-FS | `eed37552e7efc156473e6b365fa11675fb51c8f7` | `M src/hayes_verify/riskmvp_fetch.py` | feat(69-16): retry the fetch output rename on PermissionError only, within the ruled waits (R69-14, R69-15) |
| SUMMARY | this commit | `A $PH69/69-16-SUMMARY.md` | docs(69-16): summary |

Numstats: C69-FT `2	2	tests/suite_shards.json` and `70	0	tests/test_riskmvp_fetch.py`; C69-FS
`26	1	src/hayes_verify/riskmvp_fetch.py`. All match the pre-registered figures.

## Before and after bytes

| File | Before | After |
|---|---|---|
| `.planning/v6.6-DISPATCH-RULE.md` | 22528 B `214063f54bc1108f30fdb5d0177e69bb7b6eba0a74f3f4c1d912642aa18bf01b` | 23563 B `bd8e88ece5bcae746e3b3000c7c1476553856718182492360289554a957ec3ac` |
| `tests/test_v66_gate_records.py` | 16289 B `1b0073ecf4f7c2eeddd987871ddf3e7816b0648165dbe321fbee5982ba241f21` | 16333 B `d99adb88023f6f8c42ce358e8ae26c4480c1fe647bd23dd28d59eb2a4ec33c0b` |
| `tests/test_riskmvp_fetch.py` | 71222 B `3ad1bed5dbe198b55135de4ac166d8ef9d7832302bab3b1e8b9c70670503d92e` | 74685 B `0a85f4064909ea050e56190e14fa7b8a16148a849af5b66215d0a78957d07dc2` |
| `tests/suite_shards.json` | 16477 B `ac290829c086b78440376821b8c288c772d5297f34efa3631abb4cedb6b691ed` | 16477 B `61b335e8ea79ffd8ccb05a3638297ecdb2b2a407dbc5246384b6f0045077c7dc` |
| `src/hayes_verify/riskmvp_fetch.py` | 33146 B `a6daf9fa0b6eb69a29957f4913fa5c174d9a94e7aeca37b31f7048402f76ca1c` | 34204 B `3fb00b51c5bb72f2ffdd302132b7f156c5eee78919abe697da4c30cb1ce26e86` |

Rule checks after the edit:
- the 11308-byte prefix sha256 is `5bfa5c8556c4637c5cf3a7562d317caa005df2553910939b4d08e0eb326b4be8` (unchanged);
- the CR count is 0;
- `` `src/hayes_verify/riskmvp_fetch.py` `` occurs 4 times.

CHECK66's sha256 is unchanged, `ebeaef91ab2b7c34083b246a68475ede5b6535c7fe0bc8c6eb86b08635b67a70`.

Apply outputs, each exactly as pre-registered:
- rule: `APPLIED .planning/v6.6-DISPATCH-RULE.md 23563 bd8e88ece5bcae746e3b3000c7c1476553856718182492360289554a957ec3ac` / `APPLY_OK`
- gate: `APPLIED tests/test_v66_gate_records.py 16333 d99adb88023f6f8c42ce358e8ae26c4480c1fe647bd23dd28d59eb2a4ec33c0b` / `APPLY_OK`
- test: `APPLIED tests/test_riskmvp_fetch.py 74685 0a85f4064909ea050e56190e14fa7b8a16148a849af5b66215d0a78957d07dc2`, `APPLIED tests/suite_shards.json 16477 61b335e8ea79ffd8ccb05a3638297ecdb2b2a407dbc5246384b6f0045077c7dc` / `APPLY_OK`
- src: `APPLIED src/hayes_verify/riskmvp_fetch.py 34204 3fb00b51c5bb72f2ffdd302132b7f156c5eee78919abe697da4c30cb1ce26e86` / `APPLY_OK`

## CHECK66

Before C69-SA2, the non-PLAN lines were `cmp`-equal to EXACT `69-16-gate-before`. The default run exited 1 with empty
stderr:

```text
PROBLEM D.new .planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-16-PLAN.md new src/hayes_verify/riskmvp_fetch.py is not in the Phase 69 seam
PLANS 57
PROBLEMS 1
```

After C69-SA2, they were `cmp`-equal to `69-16-gate-after`. The run exited 0 with empty stderr, and the same lines
printed again at the Task 1 verify, after C69-SG2:

```text
PLANS 57
PROBLEMS 0
```

The self-test printed `SELF-TEST 58/58`. Its stdout after the edit was `cmp`-equal to its stdout before. The raw sha256
is `57b1cd3fb1c304c6c7193f6c7a5b20ed40961596a0e080f46cb7e00120392fc0`; with CR stripped it is
`7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091`.

## Gate-records red and green

Both runs used `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock -rfE tests/test_v66_gate_records.py`, in the background.

- **Red, before Task 1's writes:** `1 failed, 5 passed in 0.19s`, `PYTEST_EXIT=1`.
  - The only FAILED line is `tests/test_v66_gate_records.py::test_the_phase_69_surface_is_inside_the_ruled_seam`.
  - It is an `AssertionError: ('69-16-PLAN.md', 'src/hayes_verify/riskmvp_fetch.py')` (count 1).
- **Green, after C69-SA2 and the gate apply:** `6 passed in 0.13s`, `PYTEST_EXIT=0`.
- **Lint after the gate edit:** ruff `All checks passed!`, then `tests/test_lint_line_length_regression.py` gave
  `8 passed in 2.93s`, `PYTEST_EXIT=0`. The two new physical lines are 71 and 41 columns.

## New node: collect-only, RED, GREEN

- **Collect-only** (read-only, background, after the test apply, over the after manifest): shard 6 (99 files)
  `3485 tests collected in 10.20s`; all six shards (307 files) `9535 tests collected in 23.98s`. Both `PYTEST_EXIT=0`.
- **RED node** (new test, HEAD source, nothing disarmed on disk):
  `tests/test_riskmvp_fetch.py::test_the_output_rename_retries_only_a_permission_error_within_the_ruled_waits` gave
  `1 failed in 0.66s`, `PYTEST_EXIT=1`.
  - The failure is `tests\test_riskmvp_fetch.py:1785: AssertionError` (count 1).
  - It carries `E         At index 0 diff: 3 != 0` (count 1), at the `transient` leg.
  - The output has 0 lines matching `ImportError|AttributeError|NameError|ERROR collecting`.
- **RED module:** `1 failed, 37 passed in 3.56s`, `PYTEST_EXIT=1`. The one FAILED line is the new node, and the
  output has 0 import, attribute, name or collection errors.
- **Lint after the test edit:** ruff `All checks passed!`; the line-length gate gave `8 passed in 2.85s`, `PYTEST_EXIT=0`.
- **Lint after the source edit:** ruff `All checks passed!`; the line-length gate gave `8 passed in 3.08s`, `PYTEST_EXIT=0`.
- **GREEN node:** `1 passed in 0.62s`, `PYTEST_EXIT=0`.
- **GREEN module:** `38 passed in 3.12s`, `PYTEST_EXIT=0`, with 0 FAILED lines.

## Related gates (after C69-FS)

`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock -rfE tests/test_riskmvp_fetch.py
tests/test_v66_run_package.py tests/test_v66_gate_records.py tests/test_demo1a_profile_boundaries.py
tests/test_demo0_component_discovery.py tests/test_demo1a_demo0_byte_unchanged.py tests/test_suite_shard_partition.py
tests/test_demo3_debt_pins.py tests/test_demo3_debt_suite_measurement.py tests/test_lint_line_length_regression.py
tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob`, run in the background:
`227 passed in 72.00s (0:01:12)`, `PYTEST_EXIT=0`, with 0 FAILED or ERROR lines. This is the predicted figure. The
output's `RED ...` lines are the stdout of the existing in-memory `*_is_load_bearing` disarm legs, not failures.

## Step-7 and step-8 facts (R69-15 (3), no edit)

- CLASS69 `--self-test` ends `SELF-TEST 31/31` (`$SCRATCH/69-16-class-selftest.txt`).
- `69-WREG-EXPECTED.txt` is still `e0f0de5b923eeb27be4cb78cf700520860638b572332fea8ddf1ffa994de7df7`, and CLASS69 is
  still `8417c01ef98f800f651c06cd48bdb7c52e33fcb84f570025c3b9825a24ca2c8a`.
- `git diff --quiet "$PLAN_BASE" HEAD` over every 69-WOUT and 69-WREG file and `69-PREREG.md` (7 paths) exits 0, so
  `RECORDS_SAME` printed.
- `git diff --name-only a132b9e4a6 HEAD -- . ':!.planning'` prints `src/hayes_verify/riskmvp_fetch.py`,
  `tests/suite_shards.json`, `tests/test_riskmvp_fetch.py`, `tests/test_v66_gate_records.py`.
- `git log --format=%H a132b9e4a6..HEAD -- . ':!.planning'` prints exactly five hashes:
  ```text
  eed37552e7efc156473e6b365fa11675fb51c8f7
  fc14832f24a66b5ede0ff680cce2774db52f6d40
  70500b321cdc52f0a31c7864b403f051224fc500
  fe4b2e2abe970285769f019ecee300a05cc38a22
  bb7c59943a876ec7964bf35c4e4610a734545734
  ```
- `P0_PINS_SAME`, `PORC_SAME` (268 lines), `REFS_SAME` (origin/main `ee9aa255...`) and `SCRIPTS_SAME` all printed.
  The working-tree diff over src, tests, schemas and docs names only `tests/demo3_run_request_draft.py`. The
  commit-window foreign count is 0.

## For 69-11 (carried by the orchestrator into the 69-11 re-dispatch prompt; 69-11-PLAN.md is not edited)

- FROZEN = `git rev-parse HEAD` at 69-11 Task 1 start. It must be this 69-16 SUMMARY commit, or a later commit whose
  subject starts `docs(69): ruling`. R69-14 superseded the FROZEN b54ffa9d66. This SUMMARY's own commit hash is
  left for the orchestrator to read.
- C69-X `8f1422634498d1d61519e68d56e8240271612ca4` and C69-K `a132b9e4a697dd3f486d2f5f168e50bfef25c2da` are unchanged
  (69-WREG-EXPECTED.txt `e0f0de5b...7df7`, CLASS69 `8417c01e...2c8a`).
- Admission (R69-11 (3), R69-15 (3)). The only source or test commits between C69-K and FROZEN are C69-SG
  `bb7c59943a876ec7964bf35c4e4610a734545734`, C69-P `fe4b2e2abe970285769f019ecee300a05cc38a22`, and the three 69-16
  commits C69-SG2 `70500b321cdc52f0a31c7864b403f051224fc500`, C69-FT `fc14832f24a66b5ede0ff680cce2774db52f6d40` and
  C69-FS `eed37552e7efc156473e6b365fa11675fb51c8f7`:
  - `git diff --name-only a132b9e4a6 "$FROZEN" -- . ':!.planning'` prints exactly these four paths, in this order:
    `src/hayes_verify/riskmvp_fetch.py`, `tests/suite_shards.json`, `tests/test_riskmvp_fetch.py`,
    `tests/test_v66_gate_records.py`.
  - `git log --format=%H a132b9e4a6.."$FROZEN" -- . ':!.planning'` lists exactly five hashes, newest first: C69-FS
    `eed37552e7efc156473e6b365fa11675fb51c8f7`, C69-FT `fc14832f24a66b5ede0ff680cce2774db52f6d40`, C69-SG2
    `70500b321cdc52f0a31c7864b403f051224fc500`, C69-P `fe4b2e2abe970285769f019ecee300a05cc38a22`, C69-SG
    `bb7c59943a876ec7964bf35c4e4610a734545734`. Any other hash is a STOP.
- The b54ffa9d66 outputs are kept, renamed `.f3`, and not counted (R69-15 (3)). Agent pick (not a ruling), following
  the `.f2` precedent of the 8343ac1ec9 attempt: in the 69-11 SCRATCH, the 56 files `69-11-shard-<n>.{txt,exit,err,
  start,end,xml}`, `69-11-kp-<n>.txt`, `69-11-precheck-<n>.txt` and `69-11-porc-pre-<n>.txt` (n = 1..6),
  `69-11-frozen.txt` and `69-11-run-log.txt` are renamed by inserting `.f3` before the last extension (for example
  `69-11-shard-6.f3.txt`). The plan recorded that no `.f3` file existed there when it was written; 69-16 did not touch
  any 69-11 file. `69-11-suite_shards.json.before.bytes` is renamed `69-11-suite_shards.json.f3.before.bytes` and
  re-taken from FROZEN, whose `tests/suite_shards.json` is
  `61b335e8ea79ffd8ccb05a3638297ecdb2b2a407dbc5246384b6f0045077c7dc` until 69-11 Task 3's shard-6 `seconds` edit.
- Classify with `--collected 57,1534,1656,1498,1305,3485` (R69-15 (2)). The C69-X `# COLLECTED` line stays 3484 and is
  not used for shard 6. Expected: last line `FINDINGS 1` (R69-07 only, `R6907_OK`), and the new node on exactly one
  line `CLASS NO_BASELINE_PASS
  tests/test_riskmvp_fetch.py::test_the_output_rename_retries_only_a_permission_error_within_the_ruled_waits PASSED`,
  with `NO_BASELINE_PASS=1` in `COUNTS`. Any other no-baseline line, or the new node red, is a STOP.
- Judge: the 66-04 judge with exactly the 71 options of `69-11-options.txt`, unchanged. No judge option is added: the
  planner measured `REAL_OK` with the new node PASSED under the existing `--new-file tests/test_riskmvp_fetch.py`.
- Every shard, shard 3 included, has the ordinary single D64-13 re-run in this new run (KP and timeout triggers only;
  R69-15 (3)). Standby stays disabled; no agent changes power settings (R69-08). R69-07 stands. Per R69-13, a red of
  `tests/test_riskmvp_fetch.py::test_no_exit_path_prints_or_writes_the_token` is a STOP; so is a red of
  `test_the_fetch_output_seals_offline_through_the_run_service` or of the new node.
- Task 3's shard-6 `seconds` edit is measured from the new counted shard-6 run, over the 69-16 after bytes of
  `tests/suite_shards.json`.

## Agent picks (not rulings), carried from the plan

- Agent pick (not a ruling): the test's name and its five legs (`clean`, `transient`, `permanent`, `other`, `mixed`).
- Agent pick (not a ruling): the helper name `_rename_into_place`, the constant name `RENAME_RETRY_WAITS_SECONDS` and
  the `_sleep` seam.
- Agent pick (not a ruling): the commit grouping (C69-SA2, C69-SG2, C69-FT, C69-FS, SUMMARY).
- Agent pick (not a ruling): no blocking per-file checkpoint.
- Agent pick (not a ruling): the `.f3` rename scheme in § For 69-11.
- The developer ruled the gate-constant two-line split and the amendment's supersession sentence as R69-16 (1) and (2).
  They are not agent picks.

## Deviations from plan

- **Start delta, stated by the orchestrator before dispatch.** HEAD at start was `0a8452c633`, not the plan's
  `43d621c092`. The two commits between them are both inside the commit window and both `.planning`-only. I verified
  every other fixed value exactly, as listed under § Fixed values.
- **Variable guard on background commands.** Agent disclosure: several background pytest commands and their wait
  loops set only `SCRATCH`, with a `test -n "$SCRATCH"` guard, not all four 69 § Common variables. Every check and
  verify one-liner set all four. The pytest commands do not use P0, PLANS_COMMIT or PH69, so no output was affected.
- **CLASS69 self-test timing.** CLASS69 `--self-test`, which is not pytest, ran while the related-gates pytest was
  running in the background. Only one pytest process ran at a time.

Otherwise the plan ran as written. Nothing changed outside the permitted paths, and no 69-WOUT, 69-WREG or 69-PREREG
file changed. Nothing touched STATE.md, ROADMAP.md, REQUIREMENTS.md, 69-11-PLAN.md or the 69-11 SCRATCH. No shard was
run, no `hayes_verify.riskmvp_fetch` command was run, and no git undo verb was used.

## Known Stubs

None.

## Self-Check: PASSED

- Files: the rule, the gate test, the fetch test, the shard manifest and the source are present at the after digests
  above.
- Commits: C69-SA2, C69-SG2, C69-FT and C69-FS are all ancestors of HEAD.
