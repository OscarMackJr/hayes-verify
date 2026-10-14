---
phase: 40-six-shard-governed-suite
reviewed: 2026-10-14T00:00:00Z
depth: deep
diff_base: c9efeddc2761a241fb669a3c3b95a364d1ff3bcb
head: 7389eed56f
files_reviewed: 10
files_reviewed_list:
  - scripts/suite_shard_tools.py
  - tests/test_suite_shard_six_tools.py
  - tests/suite_estimates.json
  - tests/suite_shards.json
  - tests/test_suite_shard_partition.py
  - tests/test_demo3_debt_pins.py
  - tests/test_demo3_debt_suite_measurement.py
  - .planning/suite-runtime/SUITE-SHARD-PROCEDURE.md
  - .planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md
  - .planning/phases/40-six-shard-governed-suite/40-ASSIGNMENT-WEIGHTS.json
findings:
  critical: 1
  warning: 6
  info: 10
  total: 17
status: issues_found
---

# Phase 40: Code Review Report, round 4 (plans 40-04, 40-05, 40-06)

**Reviewed:** 2026-10-14
**Depth:** deep (cross-file: tool, its tests, the procedure, plans 40-07 and 40-08)
**Files Reviewed:** 10
**Status:** issues_found
**Finding prefix:** `CR40R4-` (this file is new; 40-REVIEW.md, -R2 and -R3 are not touched)

## Summary

Scope was the diff `c9efeddc27..7389eed56f` over the ten files listed. The plans, SUMMARYs,
checkpoint record, D3 wording ruling and pre-registration were read as context only. The
developer's recorded rulings were taken as written; nothing here re-rules them.

What holds. I ran the new nodes over the real Phase 39 close-run outputs, using a whole-tree id
set built from the union of the run ids. `parse_run_output`, `union_problems` and `measure-record`
all read the real `-rA` format, including CRLF and the `(1:39:19)` suffix. The failed set equals
the eleven `EXPECTED_FAILED_IDS`. The record was written, with `CEILING shard-1 shard-2 shard-3`,
and the manifest was withheld. The committed `40-ASSIGNMENT-WEIGHTS.json` reproduces the committed
six-shard manifest through `assign`. Loads are `2862.69` and five times `2698.95`, which match the
`LOAD` lines in the pre-registration. The weights file is canonical with no CR byte. A shard at
exactly 3600.0 s is held at the ceiling, and a mutant that changes `>=` to `>` is killed.

What does not hold:

- **The D40-14 second pass cannot run as planned.** If a shard reaches 3600 s, plan 40-07's
  estimates rewrite turns a committed six-tools test red. Fixing it would mean changing an
  assertion, which is a stop for the developer. The fix has to land before the 40-07 frozen
  commit (CR40R4-01).
- **The procedure's re-sharding command is refused by the tool** (CR40R4-02).
- **The procedure contradicts plans 40-07 and 40-08, and the commit history,** on when the record
  is written and what is committed with the manifest (CR40R4-03, CR40R4-04).
- **A run in which every non-failing test is skipped passes** `union-check` with `PROBLEMS 0` and
  gets a `measured: true` manifest (CR40R4-05).
- **Several refusals have no test.** An in-memory mutation probe found 14 of 25 single-line
  mutants surviving all seven union and command tests (a 15th, M05, is equivalent). One survivor makes threat T-40-28's named
  mitigation vacuous (CR40R4-06).

## Probes run (all outside the repository)

Every probe lives under `C:/temp/standars/hayes-verify-run40-outputs/review-r4/` and runs with
`./.venv/Scripts/python.exe`. No pytest process was started. No repository file other than this
report was written.

| Probe | What it does | Result |
|-------|--------------|--------|
| `probe_real39.py` | union-check and measure-record over the three real Phase 39 close-run outputs | `union problems []`, `failed==expected True`, `RECORD pass 1 collected 7141`, `CEILING shard-1 shard-2 shard-3`, rc 1, manifest not written |
| `probe_pass2_estimates.py` | (a) the procedure's re-sharding `assign` with the committed estimates; (b) the 40-07 step-2 estimates rewrite and then `assign`; (c) the committed six-tools estimates test over the rewritten file | (a) `REFUSED estimate for a timed file: tests/test_demo3_debt_suite_measurement.py`, rc 1; (b) `entries after rewrite []`, rc 0; (c) `FAILED KeyError: 'tests/test_demo3_debt_suite_measurement.py'` |
| `probe_failopen.py` | P1 mass skip; P2 a duplicated collect-only line; P3 a forged prior record plus pass 3; P4 a run order that was not registered | P1 `PROBLEMS 0`, `MANIFEST measured`, seconds `[1.0]*6`; P2 union-check `whole 312 ... PROBLEMS 0`, measure-record `REFUSED shard counts sum to 311, collect-only to 312`; P3 rc 0, record passes `[1, 2, 3]`, pass-1 `failed_ids ['anything']`, `run_commit 'not a commit'`, `measured_on 2026-99-99`; P4 rc 0 |
| `mutants.py` | 25 single-line mutants of the tool, applied in memory, run against the six plan 40-04 command tests and `test_union_check_reports_overlap_gap_failed_set_and_error_id` | killed: M01, M02, M04, M06, M11, M12, M13, M15, M23, M25. Survived: M03, M07, M08, M09, M10, M14, M16, M17, M18, M19, M20, M21, M22, M24. M05 survived but is equivalent, because the CEILING return comes before the manifest write |

## Critical Issues

### CR40R4-01: The six-tools estimates test pins the live entries, so the ruled D40-14 second pass cannot reach its F2 commit

**Severity:** Critical
**File:** `tests/test_suite_shard_six_tools.py:180` and `:183` (also `.planning/phases/40-six-shard-governed-suite/40-07-PLAN.md`, Task 2 steps (2) and (6))

**Issue.** `test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line` reads
the committed `tests/suite_estimates.json` and asserts two things about its live entries:

```python
assert loaded[MEASURE_FILE] == 43.26
entry = next(e for e in base["entries"] if e["path"] == MEASURE_FILE)
```

Plan 40-07's second pass, which D40-14 rules and D4 `"Every case"` confirms, does the following
in order:

- **Step (2)** rewrites the estimates file "so that it keeps only entries for files with no
  testcase in the six new junit files". `tests/test_demo3_debt_suite_measurement.py` is in a
  shard, so it will have testcases and its entry is removed. In fact all four entries are removed.
- **Step (6)** then requires the six-tools file to read 0 failed before commit F2.

**Failure scenario, reproduced.** `probe_pass2_estimates.py` gives every manifest file one
testcase and applies step (2), which leaves `entries after rewrite []`. It then runs the committed
test with `ESTIMATES_PATH` pointed at the rewritten file. The test fails with
`KeyError: 'tests/test_demo3_debt_suite_measurement.py'`.

The pass then stops:

- Step (6) cannot read 0 failed, so F2 is never committed.
- Repairing the test means changing an assertion. Template rule 14 makes that a stop for the
  developer.
- The tree is frozen from the pass-1 launch onward, so no fix can land between the passes either.

This route is not remote. The pre-registration predicts shard-1 at about 2881 s. Plan 40-07
records that every shard got 7 to 13 minutes slower between closes, cause unmeasured, which
leaves only about 12 minutes of margin.

**Fix (before the 40-07 frozen commit).** The file is new in Phase 40 (it is absent at
`409ceff8a2`), so it is not on the signed list. Make the plants independent of the live entries,
and keep a property of the real file that still holds after the step-2 rewrite:

```python
loaded = load(real, known)
assert all(type(v) is float and math.isfinite(v) and v > 0 for v in loaded.values())
entry = {"path": MEASURE_FILE, "seconds": 43.26, "summary_line": "42 passed in 43.26s"}
base = dict(json.loads(real), entries=[entry])
```

Drop line 180. Then re-run `probe_pass2_estimates.py` step (c) and expect it to pass.

## Warnings

### CR40R4-02: The procedure's re-sharding route runs an `assign` that the tool refuses

**Severity:** Warning
**File:** `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:53-67`, `:170-174`, `:71-73`

**Issue.** § Re-sharding rule says to re-assign "from the new six-shard timings (§ Assignment with
the six junit files of that measurement)". § Assignment passes
`--estimates tests/suite_estimates.json` unchanged. `weigh` refuses any estimate for a timed file
(`scripts/suite_shard_tools.py:368-369`). In a six-shard run every estimated file is timed: the
four current entries, and every late file D40-12 adds. Nowhere does the procedure say the
estimates file must first be cut down to untimed files. Only plan 40-07, step (2), says so.

**Failure scenario, reproduced.** Following the procedure literally for the second pass, or for
SHARD-05 in Phase 45, gives this result from `probe_pass2_estimates.py` (a):
`REFUSED estimate for a timed file: tests/test_demo3_debt_suite_measurement.py`, rc 1.

**Fix.** Add one sentence and one command to § Assignment. Before assigning from a new
measurement, entries for files that have a testcase in its junit files are removed, by code.
Point to the 40-07 step (2) rule. This is a G4-ruled document, so the edit needs a ruling.

### CR40R4-03: The procedure's record step, run on a pass at the ceiling, conflicts with the freeze or with the planned binding test

**Severity:** Warning
**File:** `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:150-166`, `:170-174`; `scripts/suite_shard_tools.py:712-716`

**Issue.** § Record runs `measure-record` "after the union check", with
`--write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-40.json`, "in the commit after the
frozen one". At the ceiling, the tool writes that record into the repository and exits 1. Then
§ Re-sharding runs a re-assignment and a re-run at a new frozen commit.

**Failure scenario.** Either outcome is a defect:

- **If the pass-1 record is left uncommitted,** every pass-2 pre-flight prints N0+1, and the
  procedure's own precondition (line 25-26) fails.
- **If it is committed,** the pass-2 frozen tree contains the record. Plan 40-08's planned
  `test_the_record_names_the_measured_commits_and_is_absent_from_them` then fails for pass 2.

Plans 40-07 and 40-08 avoid this only because 40-08 runs both `measure-record` calls after 40-07
has finished. The procedure, which is the standing document, does not say so.

**Fix.** State in § Record that `measure-record` runs once, after the last pass, for every pass in
order (`--pass-number 1`, then `2 --prior-record`). State that nothing is written into the
repository between passes.

### CR40R4-04: Procedure prose states commit facts the record contradicts

**Severity:** Warning
**File:** `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:18-19`, `:57`, `:66-67`

**Issue.** The procedure says the following:

- "The manifest is committed alone, in its own commit."
- The weights go to `$SP/weights.json`.
- Files under `$SP` "are never committed or copied into the repository".

The record contradicts all three:

- **Commit `c4480549e7` (M1)** holds five paths: the manifest,
  `40-ASSIGNMENT-WEIGHTS.json` and three test files.
- **Plan 40-05** wrote `--weights-out` to the committed
  `.planning/phases/40-six-shard-governed-suite/40-ASSIGNMENT-WEIGHTS.json`.
- **Plan 40-07's F2** commits four paths together.
- **Plan 40-08's planned test**
  `test_the_measured_manifest_is_the_assignment_of_the_committed_weights` needs a committed
  weights record. A later phase that follows the procedure would never write one.

**Fix.** Make the fenced `--weights-out` target the committed per-phase weights record. Replace
"committed alone" with the actual commit composition: manifest, weights record, and the
estimates file when it changes.

### CR40R4-05: A run in which every non-failing test skips passes `union-check` and gets a `measured: true` manifest

**Severity:** Warning (a fix changes the ruled D40-13 conditions and needs a developer ruling)
**File:** `scripts/suite_shard_tools.py:378-402`, `:623-720`

**Issue.** `union_problems` checks four things: the id union, no overlap, the failed set, and no
error ids. Neither it nor `measure-record` bounds the skipped set or the skipped count. With no
unsharded baseline (RS3), nothing compares skips with any reference. Plan 40-07's per-shard total
check counts skipped tests as collected, so it does not catch this either.

**Failure scenario, reproduced.** P1 in `probe_failopen.py` builds six runs. Every id in them is
`SKIPPED` except the eleven expected failures, and each runs in `1.00s`. The results:
`union-check` prints `PROBLEMS 0` with rc 0, and `measure-record` writes `MANIFEST measured` with
seconds `[1.0, 1.0, 1.0, 1.0, 1.0, 1.0]`. The 60-minute ceiling is then judged on figures from
tests that did not run.

The suite does contain skips that depend on the environment:

- `tests/test_demo3_field_measurement.py:94` (sealed package absent)
- `tests/test_aa4_git_object_provider.py:297` and `:343`
- `tests/test_demo1a_target_allowlist_pins.py:208`

The Phase 39 close had exactly one skipped id:
`tests/test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`.

**Fix (for the developer to rule on).** Either:

- add a fifth `union_problems` condition: the skipped set equals a pinned set taken from
  `SUITE-MEASURE-PHASE-39.json`; or
- as a no-code stop in 40-07, compare the union of `SKIPPED` ids with that one Phase 39 id before
  the route command, and treat any difference as a stop for the developer.

Until a fix is ruled, record this as a stated limit of D40-13.

### CR40R4-06: The test cited by T-40-28 does not distinguish the threat; the shard-sum refusal and the collected formula have no test

**Severity:** Warning
**File:** `tests/test_suite_shard_six_tools.py:486-516`, `:542-587`; `scripts/suite_shard_tools.py:666`, `:676-678`, `:450`

**Issue.** T-40-28 in 40-04-PLAN names
`test_the_measure_record_command_builds_a_canonical_record_from_the_outputs` as the mitigation
for "`unsharded_collected` filled from the shard sum". In that test's plant the collect-only
count equals the shard sum (17 and 17), so the test cannot tell the two apart. The probe
confirmed four survivors:

- **M19** (`unsharded_collected = sum(collected)`) survives.
- **M03** (the `total != len(whole)` refusal removed) survives. The procedure (line 159-160) and
  plan 40-04 both state this refusal, and nothing tests it.
- **M18** (skipped dropped from `collected`) survives, because no plant has a skipped id.
- **M24** (skipped ids dropped from the partition) survives, for the same reason.

The project rule in CLAUDE.md says a named test must actually enforce its mitigation. This one
does not.

**Fix.** Add two plants to the measure-record tests:

1. **A duplicated id line** in `collect-whole.txt`, which is reachable as shown by P2. Assert
   `REFUSED shard counts sum to 17, collect-only to 18`, with nothing written. This kills M03.
   Assert the record's `unsharded_collected` against the collect-only text's own line count
   rather than a constant equal to the sum.
2. **One skipped id** in a non-failing shard. Assert that shard's `collected` includes it. This
   kills M18 and M24.

Correct T-40-28's cell to name the new assertion.

### CR40R4-07: `measure-record` input checks are weak and have no tests: a forged prior record, a third pass, an impossible date and an unregistered order are all accepted

**Severity:** Warning
**File:** `scripts/suite_shard_tools.py:635-643`, `:691-698`, `:466-471`

**Issue.** Each of these checks is either weak or untested, or both:

- **Run commit.** It is checked by form only, so 40 zeros are accepted.
- **Date.** `measured_on` uses `\d{4}-\d\d-\d\d`, so `2026-99-99` is accepted.
- **Run order.** Any permutation is accepted. The record still writes a hard-coded statement that
  the order was "registered before the runs" (`:487`).
- **Prior record.** Only `record_kind` is checked. A prior run's `failed_ids`, `collect_only`,
  `run_commit` and `seconds` are copied in without validation. Pass numbers are not capped, so a
  third pass is accepted, although D40-14 allows at most two.

Mutants M07, M08, M09, M10, M16 and M17 all survive.

**Failure scenario, reproduced.** P3 in `probe_failopen.py` produced a record with passes
`[1, 2, 3]`. Pass 1 holds `failed_ids ['anything']` and `run_commit 'not a commit'`, the
`measured_on` is `2026-99-99`, and the command printed `MANIFEST measured` with rc 0.

Plan 40-08's planned record test would catch the third pass and the failed ids. It would not catch
the date, the order, or a well-formed commit that was never measured.

**Fix.** Make these changes:

- Parse the date with `datetime.date.fromisoformat`.
- Refuse `--pass-number` above 2.
- Re-validate each prior run with the same shape checks: 64-hex sha values, `failed_ids` equal to
  the sorted eleven, `collected_total` equal to `collect_only.collected`, and the seconds equal to
  each summary line's figure.
- Add one in-process plant per refusal.

## Info

### CR40R4-08: `union-check` prints the list length of the reference, duplicates included

**Severity:** Info
**File:** `scripts/suite_shard_tools.py:586-587`, `:618`

**Issue.** P2 printed `whole 312 ... PROBLEMS 0` for 311 distinct ids, while `measure-record`
refused the same input. Plan 40-07 records the whole count in `notes.txt`.

**Fix.** Refuse duplicate lines in the reference, or print `len(set(whole))` next to the list
length.

### CR40R4-09: `union-check` does not tie the runs to the manifest

**Severity:** Info
**File:** `scripts/suite_shard_tools.py:601-620`

**Issue.** Two inputs pass that should not:

- one unsharded run of the whole tree;
- two shard outputs whose file lists were swapped.

Both print `PROBLEMS 0`. The swap is caught later, by `measure-record`'s outside-files check and
by plan 40-07's per-shard count stop.

**Fix.** Add optional `--manifest` to `union-check` and reuse the outside-files check. As a
minimum, state the limit in procedure § Union check.

### CR40R4-10: Nothing pins or compares a shard's `output_sha256`

**Severity:** Info
**File:** `scripts/suite_shard_tools.py:672`

**Issue.** Mutant M14, which sets the field to a constant, survives. Neither 40-08's planned
record test nor anything else compares the field with the `SHA256 shard-<n>.txt` lines in
40-07's `notes.txt`.

**Fix.** Assert `sha256(file bytes)` in the command test. Optionally add a 40-08 limb that
compares the field with the SUMMARY's quoted lines.

### CR40R4-11: `CEILING` and `REFUSED` share exit 1

**Severity:** Info
**File:** `scripts/suite_shard_tools.py:709-716`

**Issue.** In 40-08's two-pass flow, pass 1 is expected to end `CEILING` with exit 1, which is the
same code as a refusal. Only the printed text tells them apart.

**Fix.** Give `CEILING` its own exit code, for example 2.

### CR40R4-12: The record holds one `measured_on`

**Severity:** Info
**File:** `scripts/suite_shard_tools.py:499`

**Issue.** In a two-pass record, pass 1's date is overwritten by pass 2's. The passes take about
9 to 10 hours, so they can fall on different days.

**Fix.** Add `measured_on` to each run object.

### CR40R4-13: The record writes Phase-40 constants and statements that the tool cannot check

**Severity:** Info
**File:** `scripts/suite_shard_tools.py:478-508`, `:624-629`

**Issue.** These values are hard-coded:

- `phase` `"40"`;
- the three under-counted files;
- the `demo0_pass` and `run_order` statements;
- the `manifest` statement that "nothing compares the two". Plan 40-08 Task 1 does run a one-shot
  comparison, which the plan discloses.

The procedure presents `measure-record` as the standing record command. A Phase 45 run would
write `phase "40"` and the Phase 40 statements. Mutants M20 and M21 survive.

**Fix.** Pass the phase, the under-counted files and the statements as arguments, or name the
command Phase-40-specific in the procedure.

### CR40R4-14: `--weights-out` without `--estimates` can write a table that does not reproduce the assignment

**Severity:** Info
**File:** `scripts/suite_shard_tools.py:544-551`

**Issue.** Without `--estimates`, the table holds `round(seconds, 3)` but `assign` uses the raw
seconds, so near-ties can order differently. The procedure always passes `--estimates`.

**Fix.** Assign from the table's weights whenever `--weights-out` is given.

### CR40R4-15: `collect-check` prints `PROBLEMS 0` on empty inputs

**Severity:** Info
**File:** `scripts/suite_shard_tools.py:222-236`, `:590-598`; procedure `:99-100`

**Issue.** If the whole tree and every shard collected nothing, for example after a crash, the
check passes. The procedure says `PROBLEMS 0` means "their union equals the whole tree". The code
is unchanged (E7), and plan 40-07's verify guards with `w and`. A reader of the procedure alone
has no such guard.

**Fix.** Add "and the whole count is not zero" to the procedure's expected result. The guard
could also go into the code under a later ruling.

### CR40R4-16: The template rule 4 exception has no end date

**Severity:** Info
**File:** `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md:25-26`

**Issue.** "except an edit the signed record of Phase 40 names" is the ruled D3 wording. It is
correct as recorded and is not re-ruled here. It is a standing rule, though, and after Phase 40
closes it still points at M1 to M4, which name `tests/suite_shards.json`.

**Fix.** At phase close, ask the developer whether the exception should lapse. Make no edit
without a ruling.

### CR40R4-17: The procedure's re-sharding rule omits the signed-edit precondition

**Severity:** Info
**File:** `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:170-179`

**Issue.** The D4 question states that "in every case the pass also needs item M2 approved". The
procedure presents the re-assignment as automatic. For later phases, the manifest re-assignment
is an edit to a pinned file that needs signing.

**Fix.** Add "and the re-assignment is a signed manifest edit for the phase" to § Re-sharding
rule.

---

_Reviewed: 2026-10-14_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
