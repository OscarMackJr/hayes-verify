# 53-SHARD3-MEASURE -- shard-3 re-measured after the D53-04 timeout raise

Written by the orchestrator from the run's own output. It rules on nothing. **The result differs from the
pre-registration; per plan 53-07 Task 1 the phase stops for the developer before Task 2. Nothing was re-run.**

- Date: 2026-11-17 (launched 15:08 local, background, in session)
- This repository's HEAD at launch: `7a5671a9762e39bd5f16395594d2b882432dd00b` (PLAN_BASE; porcelain 268 = N0)
- File list: `tests/suite_shards.json` shards[2], 49 paths; sha256 of the one-liner's saved output
  (`53-07-files.txt`): `bf17e8e97d6eb78973dcb3e11d4a01ce7ac6a37ce5fbbc6e27fb085e840e588d`
- Command exactly as run (`<FILES>` = the 49 paths of that list):

```
./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml="$SCRATCH/53-shard-3.xml" -p tests.aa4_suite_netblock <FILES> > "$SCRATCH/53-shard-3.txt" 2>&1
```

- pytest exit code: 1

Final line, exactly as printed:

```
5 failed, 1187 passed in 2601.51s (0:43:21)
```

FAILED lines, exactly as printed:

```
FAILED tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist
FAILED tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
FAILED tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
FAILED tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
FAILED tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
```

- Output file sha256 (`53-shard-3.txt`): `c5a070b4ca616ed2435124918bdd9ad76fe1fc0c9878ed93bd8867b965d59633`
- The run ended normally (not killed); the mutation-harness kill rule does not apply.

## The extra failure, as printed

`test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` (#10) did not time out. It failed at
`tests\test_demo0_terminal_determinism.py:147` with an `AssertionError`: `strip_volatile_fields(summary_a) ==
strip_volatile_fields(summary_b)` was false. pytest's truncated diff names the differing item
`reconciliation_evidence` and shows `{'ems_commit': 'fcd9f7e6a33fe2e4...` in its hidden-lines region. Call durations as
printed: `673.21s call` (#10) and `292.00s call` (#11, `test_a_non_volatile_or_sibling_difference_between_builds_is_detected`,
PASSED). No interpretation is recorded here.

## Pre-registration (quoted from 53-07-PLAN.md) and comparison

> Pre-registered now: final line `4 failed, 1188 passed in <S>s (<h:mm:ss>)`; FAILED ids exactly
> `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`,
> `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`,
> `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim`,
> `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record`; S < 3600

Comparison: **differs:** 5 failed / 1187 passed instead of 4 / 1188; the extra FAILED id is #10
(`test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`). The four pre-registered ids all
failed as expected. Seconds 2601.51 < 3600 ceiling. The verify one-liner prints `MATCH False UNDER_CEILING False`; its
`UNDER_CEILING` is False only because it is conditional on `MATCH`.

For comparison: ceiling 3600 s; Phase 51 measured `6 failed, 1186 passed in 1358.29s (0:22:38)`.

## Developer ruling on the shard-3 result

Question as asked: "Shard-3 after the 53-06 timeout raise printed '5 failed, 1187 passed in 2601.51s' against the expected '4 failed, 1188 passed'. The extra failure is #10 (test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist): it did not time out, it failed its builds-equal assertion at :147, and pytest's diff shows 'ems_commit' among the differing values. #11 passed. Recorded at 6e471cd1a6. What should happen with this result?"

Options offered:

- "Re-run shard-3 once" -- "Accept 6e471cd1a6 as recorded, then run shard-3 a second time while EMS HEAD is not moving and record that run beside the first; 53-08 uses the second run's result."
- "Accept as measured" -- "Keep the 5-failure result as Phase 53's measurement; #10 stays in the expected-failure set with this record as its diagnosis, and 53-08's check is adjusted to expect the five."
- "Carry to Phase 55" -- "Leave the result as recorded, disclose #10 as unresolved debt at the Phase 55 gate, and continue with 53-08 as planned (its X6 check will report the mismatch)."
- "Stop Phase 53" -- "Nothing further runs in Phase 53 until you rule again."

**Option selected (verbatim):** "Re-run shard-3 once"

Free-text notes: none.

Provenance: asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-17 (the same call as the EMS-difference ruling in 53-EMS-RECORD.md); answered by the developer in that session. The run above stays as recorded; the second run is recorded below it.

## Developer ruling on run 2 (standby)

Question as asked: "Shard-3 run 2 (your 'Re-run shard-3 once', started 15:56 at 1281e57c58) is still running at 432/1192 tests after 3.5 h. The Kernel-Power log shows standby 15:59-16:01, 16:07-16:23, 16:27-16:29, 16:33-16:49 (while #10 and #11 ran -- both failed), then 16:54-19:29. The log also shows a 30 s standby at 15:51:06-15:51:36, inside run 1's window. What should happen?"

Options offered:

- "Stop; rule a 3rd run (Recommended)" -- "Stop run 2 now and record it as invalidated by standby, partial, with the log lines; disclose the 30 s standby beside run 1. Then one more shard-3 run, started only when you say the machine stays awake ~45 min and EMS HEAD stays still; 53-08 uses that run."
- "Stop; carry to Phase 55" -- "Stop and record run 2 as invalidated; keep run 1 (5 failed) as Phase 53's measurement with the standby disclosed; #10 goes to the Phase 55 gate as unresolved, 53-08 proceeds and its X6 check reports the mismatch."
- "Let run 2 finish" -- "Keep it running (roughly 30-90 more minutes awake) and record its result as measured, with the standby log beside it."
- "Stop Phase 53" -- "Stop run 2, record it as invalidated, and run nothing further in Phase 53 until you rule again."

The "(Recommended)" mark is the orchestrator's; the selection is the developer's.

**Option selected (verbatim):** "Stop; rule a 3rd run (Recommended)"

Free-text notes: none.

Provenance: asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-17 at about 19:35, after the developer returned from a pause; answered by the developer in that session.

## Run 2 -- INVALIDATED (standby during the run; stopped by the orchestrator under the ruling above)

Written by the orchestrator from the run's own output and the Windows System log. It rules on nothing.

- Launched 2026-11-17 15:56:34 local, background, at this repository's HEAD `1281e57c58c57542da8bc7f4b00f8090f21217ab`;
  same command and same 49-file list as run 1 (the re-read list compared byte-equal to `53-07-files.txt` before launch).
- Kernel-Power events in the System log from 15:50 (506 = entered standby, 507 = left standby), as listed:

```
11/17/2026 3:51:06 PM 506
11/17/2026 3:51:36 PM 507
11/17/2026 3:59:55 PM 506
11/17/2026 4:01:25 PM 507
11/17/2026 4:07:15 PM 506
11/17/2026 4:23:43 PM 507
11/17/2026 4:27:47 PM 506
11/17/2026 4:29:43 PM 507
11/17/2026 4:33:09 PM 506
11/17/2026 4:49:25 PM 507
11/17/2026 4:54:22 PM 506
11/17/2026 4:54:23 PM 507
11/17/2026 4:54:23 PM 506
11/17/2026 5:33:20 PM 507
11/17/2026 5:33:20 PM 506
11/17/2026 7:29:43 PM 507
11/17/2026 7:29:43 PM 506
11/17/2026 7:29:47 PM 507
11/17/2026 7:29:47 PM 506
11/17/2026 7:29:52 PM 507
11/17/2026 7:30:34 PM 506
11/17/2026 7:30:59 PM 507
```

- Progress before the stop: at 19:33:21 the output file held 432 progress characters (of 1192). The orchestrator
  stopped the background task at about 19:37 (TaskStop on the wrapper). The output file was last written at 19:37:28.
- After the stop, pytest printed a final line anyway. It is recorded here as printed, and it is **not a result**: the
  roughly 760 tests after the stop point ran in about four minutes, and the first `E` lines after it read
  `hayes_verify.demo1a_git_reader.GitReadError: rev-parse --verify HEAD^{commit} failed`. Final line, exactly as printed:

```
121 failed, 1059 passed, 12 errors in 13253.45s (3:40:53)
```

- Output file sha256 (`53-shard-3-run2.txt`): `cac6c71341599e2754014453aeea277fe0d7dc2bed3650508638ae4ba5c7f3db`
- After the stop: `git rev-parse --verify 'HEAD^{commit}'` printed `154bbb3fb782a4a28ad1e7a2181c04148ae100c7`; no
  `.git/*.lock`; the `-uall` porcelain and the `git diff` sha256 compared equal (`cmp` exit 0) to the snapshots taken
  at launch; porcelain 268. The test running at the stop point was in `tests/test_demo0_terminal_refusals.py`, not the
  mutation harness.

## Run 1 standby disclosure

The 15:51:06-15:51:36 standby above (30 s) falls inside run 1's window (launched about 15:08, final line
`... in 2601.51s`, so ending about 15:51:50). It is disclosed here beside run 1's result. Run 1's record above is not
edited.

## Run 3 -- the run plan 53-08 uses (under the run-2 ruling)

Written by the orchestrator from the run's own output and the Windows System log. It rules on nothing.

- Precondition named by the ruling: the developer's own message in the main session, 2026-11-17, verbatim: "go   no helper"
  (no keep-awake helper was used).
- Launched 2026-11-17 20:34:20 local, ended 21:07:45, background, at this repository's HEAD
  `05aa5a4e81e18b20632206280b3155125105947f`; same command as run 1 with `53-shard-3-run3.txt` / `53-shard-3-run3.xml`
  as the output names; the 49-file list compared byte-equal to `53-07-files.txt` before launch.
- pytest exit code: 1
- Kernel-Power 506/507 events in the System log from 20:30: none (count 0).

Final line, exactly as printed:

```
4 failed, 1188 passed in 2000.29s (0:33:20)
```

FAILED lines, exactly as printed:

```
FAILED tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
FAILED tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
FAILED tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
FAILED tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
```

- Output file sha256 (`53-shard-3-run3.txt`): `4e1cd48368ef3eff84f3b9f3640251aa9ea23fc87f3d6899afdbbc9a58737ab5`
- Call durations as printed: `560.42s call` (#10, PASSED) and `273.85s call` (#11, PASSED).
- After the run: no venv Python process; the `-uall` porcelain and `git diff` sha256 compared equal (`cmp` exit 0)
  to the launch snapshots; porcelain 268.

Comparison with the pre-registration quoted above: **matches** -- 4 failed, 1188 passed; FAILED ids exactly the four
pre-registered; 2000.29 s < 3600 s ceiling. The verify one-liner prints `MATCH True UNDER_CEILING True`.

## Numbering correction (orchestrator error, disclosed)

Everywhere above, including the question text quoted verbatim in the developer-ruling sections, the orchestrator
labelled `test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` as "#10" and
`test_a_non_volatile_or_sibling_difference_between_builds_is_detected` as "#11". In `V61_EXPECTED_FAILED_IDS` order
(and `50-XF-DIAGNOSIS.md` `### #10` / `### #11`) it is the other way round: #10 is
`test_a_non_volatile_or_sibling_difference_between_builds_is_detected` and #11 is
`test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`. The full test names quoted above are
correct and identify each test unambiguously; only the numbers attached to them are swapped. So run 1's extra failure
is #11 in V61 order, and in run 3 #11 took `560.42s call` and #10 `273.85s call`. The ruling sections are not edited:
they record the questions exactly as asked. Found by the plan 53-08 executor and confirmed by the orchestrator by
executing the committed tool text.
