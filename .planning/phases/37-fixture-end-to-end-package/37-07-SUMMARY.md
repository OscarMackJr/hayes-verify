---
phase: 37-fixture-end-to-end-package
plan: 07
subsystem: testing
tags: [demo3, fixture-run, goldens, replay, byte-equality, sc2]
requires: ["37-06"]
provides: ["docs/demo3/FIXTURE_RUN_PACKAGE.json", "docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json", "tests/demo3_fixture_run_driver.py"]
affects: ["37-08", "38"]
key-files:
  created:
    - tests/demo3_fixture_run_driver.py
    - docs/demo3/FIXTURE_RUN_PACKAGE.json
    - docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json
    - tests/test_demo3_fixture_run_goldens.py
    - tests/test_demo3_fixture_run_replay.py
  modified:
    - tests/suite_shards.json
    - .planning/phases/37-fixture-end-to-end-package/37-RED-OBSERVATIONS.md
requirements: [EVAL-04]
completed: 2026-10-09
---

# Phase 37 Plan 07: The two goldens and the byte replay Summary

The package and the test-only artifact are committed under `docs/demo3/` as the entry's own bytes, a
fresh in-process run equals both, and a second run in separate venv-interpreter processes (two hash
seeds, two directories) reproduces both byte for byte. Both golden digests equal the figures the
orchestrator registered before dispatch.

## Commits

- bbeb31a9f6 Task 1: `A docs/demo3/FIXTURE_RUN_PACKAGE.json`, `A docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json`,
  `A tests/demo3_fixture_run_driver.py`, `A tests/test_demo3_fixture_run_goldens.py`,
  `M tests/suite_shards.json` (+1, 0 removed), `M ...37-RED-OBSERVATIONS.md` (+318, 0 removed)
- bdef89b751 Task 2: `A tests/test_demo3_fixture_run_replay.py`, `M tests/suite_shards.json` (+1, 0 removed),
  `M ...37-RED-OBSERVATIONS.md` (+183, 0 removed)

No src file, fixture, schema, count record or pinned file was edited.

## The goldens

| File | Bytes | sha256 | Registered figure |
|---|---|---|---|
| docs/demo3/FIXTURE_RUN_PACKAGE.json | 33734 | 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3 | equal |
| docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json | 29012 | a11b01b23146b8552f6c4d1d34f63cc74b5206e7ed5a8d329bd41cecfff663bf | equal |

The digests were computed from the produced files before `git add` and are the digests the two commands
printed.

The two commands as run (repository root, one at a time, each exit 0):

```
./.venv/Scripts/python.exe -m hayes_verify.fixture_package_launcher --fixture-dir tests/demo3_run_fixtures/clean --out-dir docs/demo3
./.venv/Scripts/python.exe tests/demo3_fixture_run_driver.py --fixture-dir tests/demo3_run_fixtures/clean --out-dir docs/demo3
```

D37-14 re-check (Task 1 step 3): a scratch script read the two committed goldens, applied the 37-04 row
rule and compared with `EXPECTED_COUNTS_POST_CRITERIA.json`: `DIFFERENCES 0`, counts 16/5 and 0/21. The 42
observed rows equal the 37-04 ledger rows line for line and the orchestrator's table (package: 21 of 21
UNSUPPORTED, EVALUATOR_NOT_INVOKED then EMS_NOT_APPLICABLE_RULE_ABSENT, 21 empty citation lists;
artifact: 10 PASS, 6 HUMAN_REVIEW_REQUIRED, 0 FAIL, 5 UNSUPPORTED). That is the script's own comparison,
not a ruling.

## Test runs (each run's own final summary line)

- Goldens file before any disarm: `9 passed in 101.54s (0:01:41)`.
- Task 1 verify run (goldens, layer hygiene, w1 reach, synthetic criteria sweep, shard partition):
  `1 failed, 33 passed in 216.27s (0:03:36)`. The one failure was the shard partition test reporting the
  Task 2 test file, then only a work-in-progress file in the tree, as unassigned. I moved it out to `$SP`
  and re-ran the partition file alone: `11 passed in 0.99s`. After the Task 2 manifest row it read
  `11 passed in 1.27s`.
- Replay file before any disarm: `10 passed in 199.78s (0:03:19)`. The SC2 node
  `test_a_second_process_run_reproduces_the_package_byte_for_byte` is on a `PASSED` line of that `-rA` run,
  quoted in the ledger.
- Pin set (seam isolation, layer confinement, w1 reach, layer hygiene, module surface, demo2 fixture
  sweep, demo1a profile boundaries, shard partition, synthetic criteria sweep, run record sink):
  `173 passed in 147.73s (0:02:27)`.
- `tests/test_lint_line_length_regression.py` after each commit: `8 passed` (8.36s after Task 1, 2.15s
  after Task 2).
- The six existing `tests/test_demo3_fixture_run_*.py` files (corpus, end_to_end, entry, launcher, schemas,
  seal), after both commits: `95 passed in 819.29s (0:13:39)`.
- The full `tests/test_demo0_*.py` pass was not started (orchestrator's).

## RED / GREEN, by node id (all verbatim in 37-RED-OBSERVATIONS.md)

Every RED is a failing run of one node id (or a stated set) made without touching a golden: a golden
constant pointed at an altered copy under `$SP/plants/`, a fixture directory changed in the new test
file, or a named predicate disarmed on disk in a new file, restored by bytes with sha256 compared.

| Check | Node id | Failing run observed |
|---|---|---|
| fresh run equals committed golden, package and artifact | `test_committed_goldens_equal_a_fresh_run` | yes (A), both documents' problems in one failing run |
| golden comparison load-bearing | `test_the_golden_comparison_is_load_bearing` | yes (B, `golden_problems` returns `[]`) |
| each document valid under its own schema, not the other's | `test_the_goldens_validate_under_their_own_schema_and_fail_the_other` | yes (C) |
| LF only, one trailing newline | `test_the_goldens_are_lf_only_and_end_with_one_newline` | yes (D) |
| 21 empty citation lists | `test_the_21_citation_lists_are_empty_under_real_authority` | yes (E; see below) |
| each recomputed binding | `test_every_binding_digest_is_recomputed_from_the_committed_files` | yes, eight separate plants (F1 to F8) |
| results and references only | `test_the_package_holds_results_and_references_only` | yes, key plant and content plant (G1, G2) |
| one fixture, differing authority | `test_the_package_and_the_artifact_share_one_fixture_and_differ_in_authority` | yes (H1, H2) |
| driver supplies only seam records, command texts | `test_the_driver_supplies_only_seam_records_and_lives_under_tests` | yes (I1 record stamp, I2 command text) |
| package replay, artifact replay, equal to goldens, hash seeds | the four replay nodes | yes (R1, second child reads the mismatch fixture) |
| evidence tree unchanged, venv interpreter, stdout digest | the three nodes | yes (R2); source-package half separately (R3) |
| planted-difference report, load-bearing comparison | the two nodes | yes (R4, `replay_problems` returns `[]`) |
| no volatile allowlist | `test_no_volatile_allowlist_is_used` | yes, name half (R5) and signature half (R6) |

Case E: the first try read a stale compiled copy of the previous case's edit (same source size and
modification second) and passed; the runner was changed to give each edit a distinct modification time and
E was re-run and failed for its own reason. Both outputs are in the ledger account.

The 4-way `PASSED` evidence: the replay file's own GREEN run lists all ten nodes PASSED.

## Deviations from Plan

**1. [Rule 1 - plan assertion cannot hold] Child stdout is CRLF-terminated.**
- Found during: Task 2, first run of the replay file (`1 failed, 9 passed in 194.30s`).
- Issue: the behavior block says each child's stdout "contains no `\r`". The launcher and the driver write
  their line with `sys.stdout.write`, and Windows text-mode stdout turns the final LF into CRLF. The files
  the children write are LF only (the byte replay passed); only the terminator on stdout has the `\r`.
- Fix: no src edit (this plan names no src file). In the new test file only, `stdout_problems` allows the one
  carriage return of a final CRLF and reports any other (planted controls: a stray `\r\r\n` and an inner
  `\r`). Making stdout carriage-return free needs `sys.stdout.buffer.write` in
  `src/hayes_verify/fixture_package_launcher.py`; that is the orchestrator's or developer's to rule on, and
  I did not make it. The failing run is quoted in the ledger.
- Files: tests/test_demo3_fixture_run_replay.py. Commit: bdef89b751.

**2. [Rule 3 - ordering] Shard partition test saw the Task 2 file early.** The Task 2 test file was written
while Task 1 was in verification; the partition test reported it unassigned. It was moved to `$SP`, then
restored from a byte-equal copy for Task 2 with its manifest row. No repository state was affected.

## Auth gates

None. No credential, network connection or GitHub access was used; `hayes_verify.demo1b_run` was not invoked.
The package command reads the local EMS git objects at the confirmed pin through the certified resolver,
as 37-06 recorded; the sibling EMS checkout was never named in a Bash command.

## Known Stubs

None.

## Disclosed limitation

The byte goldens assume a checkout that does not convert line endings, and `.gitattributes` is pinned
(37-RESEARCH.md § Open Questions item 5, not put to the developer). This working tree has
`core.autocrlf=false`; `test_the_goldens_are_lf_only_and_end_with_one_newline` would fail loudly on a
converting checkout rather than pass silently (T-37-69, accept). The four replay children cost about
200 seconds in the background, which adds to shard-1 time; re-sharding stays the developer's decision
(T-37-70, accept).

## Threat Flags

None beyond the plan's register. T-37-58 to T-37-68 are enforced by the tests named in the plan, each with
an observed failing run (table above). T-37-67 is also held by the P5 readings below. T-37-69 and T-37-70
are accepted dispositions.

## State at return

HEAD bdef89b75170fbfc8642e53ad063d73357f5ac8d; porcelain 266 after each commit and 267 with this
SUMMARY; `EVIDENCE_UNCHANGED 28 a87635ac...78ba`; E0 = 1; G0 = 3; no interpreter running;
`git diff --quiet` over the pinned set, `docs/demo3` (tracked files) and `src` exits 0; the four frozen
artifacts read their registered digests (clean manifest 37ef4b68..., mismatch manifest e57ba703...,
package schema 6e3d57ce..., artifact schema fcb175a1...). `$SP` =
`C:/Users/OMack/AppData/Local/Temp/hayes-verify-37-07`. STATE.md, ROADMAP.md and REQUIREMENTS.md were not
touched. No forbidden or denied command was attempted. The RED runner was a scratch script in `$SP` that
started the test process itself, so the interpreter count read 2 (runner plus child) during those runs.

## Self-Check: PASSED

- `tests/demo3_fixture_run_driver.py`, `tests/test_demo3_fixture_run_goldens.py`,
  `tests/test_demo3_fixture_run_replay.py`, `docs/demo3/FIXTURE_RUN_PACKAGE.json` and
  `docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json` FOUND
- commits bbeb31a9f6 and bdef89b751 FOUND in `git log`
- both ledger commits show 0 removed lines in `git diff --numstat` (318 and 183 added)
