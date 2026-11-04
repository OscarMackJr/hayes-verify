---
phase: 40-six-shard-governed-suite
plan: 08
subsystem: suite-runtime measurement
tags: [six-shard, measurement-record, D40-02, D40-06, D40-12, D40-13, D40-15, SHARD-03, SHARD-04]
requires: ["40-07 (fifth attempt, plan 40-09)", "40-09", "40-CHECKPOINT-SHARD-EDITS.md at R40 c9efeddc27"]
provides: [SUITE-MEASURE-PHASE-40.json, measured six-shard manifest, the record's judging test, the bound completeness test, 40-SHARD-SUPERSESSION.md]
affects: [Phase 45 SHARD-05 (next measurement; the two late files are in no measured run)]
key-files:
  created:
    - .planning/suite-runtime/SUITE-MEASURE-PHASE-40.json
    - tests/test_suite_shard_six_measurement.py
    - tests/test_suite_shard_completeness_bound.py
    - .planning/phases/40-six-shard-governed-suite/40-SHARD-SUPERSESSION.md
  modified:
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "D1 read as \"B1 pinned closing commit\": the bound file was created with BOUND e052f4612da31429ddc450df85b452c68bf3c294 (Task 2's commit)"
  - "D5 read as \"Next lightest\": not reached; L (shard-6) had room for both late files"
  - "G5 read as \"Approve\" and S1 in approved_items: 40-SHARD-SUPERSESSION.md written and committed alone"
metrics:
  completed: 2026-10-17
  tasks: 3
requirements-completed: [SHARD-01, SHARD-02, SHARD-03, SHARD-04]
---

# Phase 40 Plan 08: Six-shard measurement record, measured manifest and closing records Summary

`measure-record` wrote `.planning/suite-runtime/SUITE-MEASURE-PHASE-40.json` and set the manifest
to `measured: true`. It used the output files of the fifth pass 1, frozen at
`0ea7d9c5b20864fd8ddee73b753c400d2562c287`. The record shows six shards, each under 3600 s, with a
collect-only reference of 7227 and the thirteen expected failed ids. A new late test with an
in-memory plant per limb judges the record. A second late test pins D40-06 completeness at
BOUND, under D1 B1. A supersession record (S1, G5) supersedes TD33-01 to TD33-03 and the
CARRIED_RESHARD answer, but only going forward. The executor wrote this SUMMARY by hand, used no
`state.*`, `roadmap.*` or `requirements.*` helper, and did not touch STATE.md or ROADMAP.md.

## Inputs

- `$OUT` `C:/temp/standars/hayes-verify-run40-outputs`; the measured pass is `$OUT/pass-1` (one
  pass, no pass 2). `run-commit.txt` reads `0ea7d9c5b20864fd8ddee73b753c400d2562c287`, which
  agrees with the dispatch prompt. The manifest blob at F is byte-equal to the manifest at the
  starting HEAD (`git diff --quiet F HEAD -- tests/suite_shards.json ...` exit 0).
- Measured-on `2026-10-17`. Run order `shard-6,shard-3,shard-1,shard-5,shard-2,shard-4`.
- Route of 40-07 confirmed from `40-07-SUMMARY.md` § "The fifth attempt (plan 40-09)": "All six
  under 3600 s, one pass (exit 3); no second pass."
- N0 = 266 (start). After every commit the porcelain count is 266.

## Gate

The executor ran the gate command four times (before Task 1, in Task 1's verify, before and after
Task 2's row, and before Task 3's row). Every run printed this line and exited 0:

```
MISSING [] ['B1 pinned closing commit', 'Next lightest']
```

Branches taken, by the quoted labels: D1 "B1 pinned closing commit" (bound file created); D5
"Next lightest" (not reached: L had room both times); G5 "Approve" with `S1` in `approved_items`
(supersession record written).

## Task 1 -- record and measured manifest (commit f632eedfac)

- The command was `scripts/suite_shard_tools.py measure-record`. Its manifest was the
  `$SP/manifest-pass-1.json` file, taken from `git show F:tests/suite_shards.json`. It was given
  `collect-whole.txt` and the six `shard-<n>.txt` files in shard order. Its output:
  `RECORD pass 1 collected 7227` / `MANIFEST measured`, exit 0. No `REFUSED` or `CEILING`.
- Verify row: `(True, [], [], [], True, 13, [], 0, True)`, exit 0.
- Partition + six-tools run: `36 passed in 21.49s`.
- Only the figures moved (file lists equal to the parent): `True`.
  `git diff --quiet HEAD -- .planning/suite-runtime/SUITE-MEASURE-PHASE-39.json` -> `EXIT=0`.
- Recorded figures (from the record): shard-1 46 / 2992.53 s, shard-2 1493 / 3296.49 s, shard-3
  1151 / 3074.73 s, shard-4 1497 / 3586.83 s, shard-5 1305 / 3241.42 s, shard-6 1735 / 2923.06 s;
  `unsharded_collected` 7227, from collect-only (sha256
  `67ffcf4260013d57ad1a54bf05e634054dacd3a7c868f2fd95da88499cff2d2b`).

## Task 2 -- the judging test (commit e052f4612d)

`tests/test_suite_shard_six_measurement.py` holds 8 tests: `grep -c "^def test_"` gives 8. The
file has no `subprocess`, no `with ... as monkeypatch:`, and the `snapshot` AST name check prints
`[]`. It takes its expected ids from the tool's `EXPECTED_FAILED_IDS` and asserts there are 13.
The two DEMO-0 provenance ids are named in it literally. It keeps the eleven of `_known_ids()`
apart from those two. `RUN_COMMITS = ("0ea7d9c5b20864fd8ddee73b753c400d2562c287",)`. It reads
blobs through `rb.blob_bytes_at` and `reader.walk_blobs`. No test or field compares the
manifest's figures with the record (D40-02).

Planted controls, in memory, each firing its own predicate with its own message (the real record
gives `[]` for each check first):

| Form | Message hit |
|------|-------------|
| shard_at_the_ceiling | `measured pass: shard-4 seconds 3600.0 is not under 3600` |
| zero_seconds | `pass 1: shard-3 seconds 0 is not positive` |
| missing_shard | `pass 1: 5 shards, not 6` |
| seventh_shard | `pass 1: 7 shards, not 6` |
| seconds_differ_from_the_line | `pass 1: shard-1 seconds 2999.0 differs from its summary line (2992.53)` |
| dropped_failed_id | `pass 1: expected failed id absent: tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected` |
| extra_failed_id | `pass 1: failed id outside the expected ids: tests/test_zz.py::test_unknown` |
| collect_only_source | `pass 1: collect_only.source is 'shard-sum', not 'collect-only'` |
| unsharded_collected_moved | `unsharded_collected 7228 is not the measured pass's collect-only count 7227` |
| run_commit_is_head | `pass 1: .planning/suite-runtime/SUITE-MEASURE-PHASE-40.json exists in the tree at <HEAD>` |
| dropped_key | `record keys differ: ['measured_pass']` |

Placement (D40-12), computed on the committed measured manifest before the row was added:

- L = `shard-6` (lowest recorded seconds, 2923.06).
- Room (recorded `collected` minus `ast_floor`): shard-1 38, shard-2 748, shard-3 400, shard-4
  601, shard-5 499, shard-6 838.
- need = 8. L had room; D5 not reached. Chosen: shard-6.
- Estimate (single-file run of the final file, sha256
  `f9b4ca936829bdd0d82e3a4f25b7f66f9fccdb512ae4058e4d3af7b865c86686`, equal to the committed file):
  `18 passed in 18.95s`.

Summary lines:

- First trial run (`-rA`): `18 passed in 20.11s`.
- Pre-commit run of the verify set: `1 failed, 117 passed in 113.15s (0:01:53)`. The one failure
  was `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned`
  reporting `untracked manifest file gained: tests/test_suite_shard_six_measurement.py`. That is
  the new file before its commit, and the commit cleared it. This run was extra to the plan; it
  is recorded here and was not used as the gate.
- After the commit, the quick run (partition, pins, Phase 39 measurement, six-tools, signed-list,
  completeness, this file), a superset of the verify pytest half: `127 passed in 112.10s (0:01:52)`.
- Sweeps of 40-01 Task 2 (b): `12 passed in 96.45s (0:01:36)`.
- Manifest figures unchanged from the parent: `True`; the only added file is the test.

## Task 3 -- bound file, supersession record, closing gates

Bound file (D1 "B1 pinned closing commit"), commit 5a8f9a18dd:
`tests/test_suite_shard_completeness_bound.py` holds one test,
`test_every_touched_pre_existing_file_and_node_is_on_the_signed_list`, with
`BOUND = "e052f4612da31429ddc450df85b452c68bf3c294"` (Task 2's commit). The test asserts four
things:

- BOUND is 40-hex and an ancestor of HEAD.
- `completeness_problems(*tree_facts(OPENING_COMMIT, BOUND), ITEMS, approved_items(...)) == []`.
- Dropping each approved file item (E1-E7a, E9, E10), one at a time in memory, makes the result
  non-empty.
- Dropping the pair M1+M3 gives `["manifest content changed without an approved manifest item"]`.

Its docstring states the developer's label, and states that edits after BOUND are not seen.
`tests/test_suite_shard_completeness.py` still holds 4 tests.

- Placement: L = shard-6. Rooms: shard-1 38, shard-2 748, shard-3 400, shard-4 601, shard-5 499,
  shard-6 830. need = 1. L had room; D5 not reached. Chosen: shard-6.
- Estimate (sha256 `b10df92d509ee912626cb5b8cea0991a152d25ccc2f52b877a354645c0d9252a`, equal to
  the committed file): `1 passed in 9.64s`.

Supersession record (S1 approved, G5 "Approve"), commit ef7b3ba7d7, committed alone:
`.planning/phases/40-six-shard-governed-suite/40-SHARD-SUPERSESSION.md`.

- A script built it from the source bytes. Every quoted line is copied whole from its source.
- R40 was read from `git log -1 --format=%H -- <checkpoint record>`:
  `c9efeddc2761a241fb669a3c3b95a364d1ff3bcb`.
- Supersession assertion, printed line:
  `6 c9efeddc2761a241fb669a3c3b95a364d1ff3bcb (True, True, [], [], [], [], 0, True, True, True)`,
  exit 0.

Closing gates:

- Quick run, Task 3 verify set plus the bound file: `168 passed in 163.73s (0:02:43)`.
- Sweeps plus the pyproject pin: `13 passed in 24.23s`.
- `git diff --quiet 409ceff8a2 HEAD --` on the Phase 39 record, 39-DISPOSITION.md, the GATE-02
  record, `pyproject.toml` and `.gitignore`: `EXIT=0`. Paths changed under
  `.planning/phases/3[3-8]-*`: `0`.
- `git diff --quiet HEAD --` on the checkpoint record: `EXIT=0`. Baseline:
  `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` -> `EXIT=0`. Conftest
  check prints `0`. Porcelain 266.

## Commits

| Commit | Files |
|--------|-------|
| f632eedfac5d0088ff3828670947c3343ce5b308 | A .planning/suite-runtime/SUITE-MEASURE-PHASE-40.json; M tests/suite_shards.json |
| e052f4612da31429ddc450df85b452c68bf3c294 | M tests/suite_estimates.json; M tests/suite_shards.json; A tests/test_suite_shard_six_measurement.py |
| 5a8f9a18dd889fbcbe2a9b4a99f2c598f7323144 | M tests/suite_estimates.json; M tests/suite_shards.json; A tests/test_suite_shard_completeness_bound.py |
| ef7b3ba7d7e9b224fecbf4c345383872749e8e8a | A .planning/phases/40-six-shard-governed-suite/40-SHARD-SUPERSESSION.md |

This SUMMARY is committed last, by explicit path.

## Stated limits (from the plan)

- No test ties the manifest's recorded figures to this record (D40-02, D40-15).
- The late files of this plan are in no measured shard run. They run only in this plan's gates.
  The next measurement is SHARD-05 in Phase 45.
- The three files that gained tests after the Phase 39 close were weighed at their junit time.
  The record names them as under-counted (D40-11).
- Task 1's check that `unsharded_collected` equals the record's collect-only count was a one-shot
  verify command, run once. It is not a test.
- Under B1, edits after BOUND are not seen by the bound test.
- Supersession residual (T-40-69): the assertion checks the quotations, the markers and the two
  lines about the ruling. It does not check the going-forward sentences, or the RS1 to RS4 and
  CARRIED_RESHARD labels named in plain sentences.

## Deviations from Plan

1. [Rule 1, own file] The first lint pass of the judging test reported four ruff findings
   (SIM114, ISC004, two FURB192). They were fixed by hand; ruff was not run with `--fix`. Two plant
   forms were adjusted before the first run. The ceiling plant also sets the record's own list
   to `["shard-4"]`, so the measured-pass limb fires rather than stopping early. The
   seconds-differ plant now uses a fixed value, which avoids a float-repr message.
2. [Rule 1, own file] The first version of the bound test dropped every approved item touching a
   touched file. That included M1 to M4. M1 and M3 each sign the manifest's content change, so
   dropping one alone reports nothing. The control now drops file items one at a time and the
   M1+M3 pair together. The executor found this from the comparator output at BOUND
   (`$SP/boundcheck.txt`), before any test run of the file.
3. The supersession generator's first output had a quoted RESHARD-RULINGS line
   (`**Relation to GATE-02.** ...`). That line is whole in its source, but on its own it stops in
   the middle of a sentence. It was removed and the file regenerated before the commit, leaving 6
   quoted lines. The assertion exited 0 both times.
4. The pre-commit run in Task 2 is extra to the plan; its result is given above.
5. The plan's `-c` commands were run by a scratch extractor that reads the plan's bytes. They were
   not retyped.

No stop was reached. Nothing needed an edit to an existing file beyond the M3/M4 manifest and
estimates edits.

## TDD note

Both late files judge records that already existed when the tests were written, so there was no
RED run against missing code. The RED observations are the in-memory planted controls listed
above. Each one is a named predicate failing for its own reason, and none was produced by an
ImportError or a file disarmed on disk.

## Self-Check: PASSED

- All four created files exist; all four commits are in `git log`.
- Porcelain count equals N0 (266) after every commit.
