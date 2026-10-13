# Re-sharding -- developer rulings and hand-off (2026-10-13)

## What this record is

After milestone v5.0 was closed (`addbed30a0`, local tag `v5.0`), the developer instructed, in the
main session: "Do the Re-sharding: every shard measured over 60 minutes." The orchestrator did
not start the work. It stated why a three-shard rebalance cannot meet the threshold and put three
decisions to the developer through its own `AskUserQuestion` in the main session, as three
questions in one call, `multiSelect` false; no subagent sat between any question and its answer.
An option marked "(Recommended)" was the orchestrator's recommendation, presented as such; a
selection of it is the developer's ruling, not the agent's.

This file records the instruction and the three answers verbatim, and hands the work to a new
milestone. It is committed alone. Nothing has been changed in the suite, the manifest, the shard
tool or any test.

**Relation to GATE-02.** At GATE-02 the developer selected "Let stand" for CARRIED_RESHARD
(`38-CHECKPOINT-RUN-REQUEST-GATE.md` at R `d667f67bda`). That record is not edited, re-opened or
re-ruled. The instruction of 2026-10-13 is a later instruction that the re-sharding now be done;
it applies going forward.

---

## RS1 -- The instruction (in-session)

**Instruction (verbatim):** "Do the Re-sharding: every shard measured over 60 minutes."

## RS2 -- Shard count

**Question as asked:** How many shards should the suite be split into? The close run measured 16,300 s in total; each shard also ran 7 to 13 minutes slower than at the previous close with no cause measured.

**Options offered, in order:**

- `Six shards (Recommended)` -- "About 45 minutes each on the measured total, leaving roughly 15 minutes of headroom under the 60-minute threshold for the drift already seen."
- `Five shards` -- "About 54 minutes each. Under the threshold on paper, but the measured drift between the last two closes was larger than the 6 minutes of headroom."
- `Eight shards` -- "About 34 minutes each. Most headroom and the longest life before re-sharding is due again; more serial launches per full run."

**Option selected (verbatim):** "Six shards (Recommended)"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-13; not relayed through any subagent.

## RS3 -- Timing source

**Question as asked:** Where should the per-file timings for the new assignment come from?

**Options offered, in order:**

- `Close-run timings (Recommended)` -- "Use the three junit files from the Phase 39 close run at d0667e2278. No new baseline run. The 300 or so tests added after that commit get no measured time and are placed by estimate; the new shards are then measured for real."
- `New unsharded baseline` -- "Follow the written procedure: one unsharded run first. At about 4.5 hours it exceeds the 2-hour in-session limit, so you run that command in your own terminal and give me the output path."

**Option selected (verbatim):** "Close-run timings (Recommended)"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-13; not relayed through any subagent.

## RS4 -- Vehicle

**Question as asked:** v5.0 is closed and no milestone is open. How should the re-sharding work be carried?

**Options offered, in order:**

- `New milestone, fresh session (Recommended)` -- "I stop here after writing a short hand-off note. You run /gsd-new-milestone in a fresh session; the re-sharding becomes its first phase with a plan, threat model, review and a recorded ruling that supersedes CARRIED_RESHARD going forward."
- `Quick task now` -- "Run it in this session as a GSD quick task: one plan, executed now. This session is at about two-thirds of its context and the measurement run alone is about 4.5 hours, so it may not finish here."
- `Hand-off note only` -- "Write the hand-off note with the facts and the two choices above, and decide the vehicle later."

**Option selected (verbatim):** "New milestone, fresh session (Recommended)"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-13; not relayed through any subagent.

---

## Hand-off: facts for the phase that does this (orchestrator's, measured unless marked)

**Why three shards cannot work.** The Phase 39 close run at
`d0667e2278268d5721d66490372c3da5a63e0a42` measured 5959.28 s, 5070.82 s and 5269.63 s: 16299.73 s
in total, 5433 s per shard on average. No reassignment across three shards brings one under
3600 s. Six shards average about 2717 s.

**Timing files (ruling RS3).** The close run's outputs were copied out of the session scratchpad
to a folder outside the repository: `C:\temp\standars\hayes-verify-run39-close-outputs\`. It holds
`shard-1.txt`, `shard-2.txt`, `shard-3.txt` (sha256 `2e6fa8f3...57dab1`, `8f0ca260...297dc00`,
`22bd40b5...438ed1`, the values pinned in `.planning/suite-runtime/SUITE-MEASURE-PHASE-39.json`),
the three junit files `shard-1.xml`, `shard-2.xml`, `shard-3.xml`, `collect-check.txt` and
`run-commit.txt`. They are never copied into the repository. `scripts/suite_shard_tools.py assign`
takes one `--junit` file, so the three must be merged or the tool taught to read several.

**Tests the close run did not time.** At `d0667e2278` the tree collected 7141 tests. Added
afterwards and so absent from the junit files: `tests/test_demo3_debt_suite_measurement.py`, the
round-5 fix tests in `tests/test_demo3_debt_checkpoint.py` and the measurement file, and the four
gap-fill tests of `973b1f04a6`. Gate timings for the nine `tests/test_demo3_debt_*.py` files are
in `39-VALIDATION.md` (about 236 s together).

**What changing the shard count forces.** Each of these is a change to an existing file or
assertion, which in this project is the developer's to rule on; RS2 rules the count, and the plan
should name each edit so the plan-checker and review can see it:

- `tests/test_suite_shard_partition.py`: `SHARD_NAMES` is exactly three names (lines 34, 98-99,
  323), `CEILING_SECONDS = 3600` is judged on the manifest's recorded seconds (lines 30, 149-150),
  and a planted case builds three shards (line 411).
- `scripts/suite_shard_tools.py`: the `assign` and `collect-check` commands, and the printed
  per-shard lines.
- The manifest `tests/suite_shards.json`: six `shards` entries, new recorded
  `collected` and `seconds`, and a new `unsharded_collected` if one is measured.
- `tests/test_demo3_debt_pins.py::test_the_manifest_recorded_figures_equal_the_base_blob` pins the
  manifest's recorded figures to the blob at `87b5711700` (D39-12). New figures fail it by design.
  It must be superseded by a stated decision, not edited quietly.
- `tests/test_demo3_debt_suite_measurement.py` judges the Phase 39 record, which names exactly
  `shard-1`, `shard-2`, `shard-3` and compares its `files` with the manifest blob at the run
  commit. That record is history and should keep passing unchanged; check that it reads the
  manifest at `RUN_COMMIT` and not the working tree before touching anything.
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` and
  `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md` describe three shards and an unsharded
  baseline; RS3 departs from the baseline step and the procedure should say so.
- Rows TD33-01, TD33-02 and TD33-03 of `39-DISPOSITION.md` describe the Phase 33 figures and the
  deferred re-sharding. Those rows are pinned by test and bound to R39; they are superseded in a
  new record, not rewritten.

**After the change, measure for real.** Six serial shards at one frozen commit, each under the
2-hour in-session limit, compared by failed id with the eleven known ids; a new measurement
record beside `SUITE-MEASURE-PHASE-39.json` rather than an edit to it.

**Known hazards from the v5.0 close** (see the project memory notes): Git Bash can crash at
start-up on a background launch (exit 5, `add_item`) so that nothing runs; confirm the output file
and a live process after every launch. Every shard ran 7 to 13 minutes slower than at the Phase 38
close with no cause measured; the cause is still unmeasured.

**Scope.** Fixture-only, as CLAUDE.md § Scope requires: no run against a target, no network, no
credential, no push.

**Next step.** `/gsd-new-milestone` in a fresh session, with this file as input. No milestone is
opened by this record.
