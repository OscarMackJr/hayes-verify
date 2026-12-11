# Phase 83: End Suite & Disposition Closure - Context

**Gathered:** 2026-12-10
**Status:** Ready for planning (round 1; see D83-10)

<domain>
## Phase Boundary

After the last fix, the full governed six-shard suite runs once more. It runs in the background, at a frozen commit,
and is compared node for node with the Phase 79 baseline (CLEND-01). A disposition table then accounts for all 65 rows
of `.planning/research/v7.1/RESEARCH.md` § 3. It also covers the Phase 79 baseline findings and the post-research
items that Phases 81 and 82 routed to "the Phase 83 table". Its check prints `ROWS 65` and `PROBLEMS 0` (CLEND-02).

Phase 83 has three parts, in this order:
1. Dispose of the post-research items at a blocking sitting.
2. Fix whatever the developer declines to accept.
3. Run the end suite, then write and check the table.

Not in this phase:
- The milestone audit, the close rulings, the archive and the tag. These come after Phase 83 is verified (D83-09).
- Any run, fetch, network access, push, merge, dispatch, activation or promotion (CLAUDE.md § Scope; SC 3).
- Any edit to `CLAUDE.md`, `.gitignore`, a cited SUMMARY/VALIDATION/VERIFICATION file, or the Phase 80 check
  `.planning/v7.1-DISPOSITION-CHECK.py.txt` (D83-07).
- New questions about the 65 rows. Their dispositions are R80-01..40 plus the Phase 81/82 FIX commits.
</domain>

<decisions>
## Implementation Decisions

Every answer below is the developer's selection. The orchestrator asked each question through its own
`AskUserQuestion` in the main session on 2026-12-10, and every pick was the Recommended option. These decisions
settle the process only. None of them disposes of any item. Each item is disposed at the D83-01 sitting.

### Post-research items: ruling form

- **D83-01: packet sitting, in the first plan.** This follows Phase 80. Plan 83-01 does three things:
  - It measures each post-research item at HEAD and writes the result into a sitting packet.
  - It writes a read-only sitting check, with a self-test and a rehearsal over an answered form.
  - It commits the packet and the check alone, before any question is asked.

  Then the orchestrator runs a blocking sitting. It asks one question per item, with the options Accept and Fix in
  Phase 83. The sitting is never auto-approved and never answered by agent-authored text. The record is committed
  alone. All of this happens before the freeze.

  The 30 items routed here by ruling:
  - CR81-WR-01..05 and CR81-IN-01..07. Routed at the Phase 82 discussion, "Phase 83 table (Recommended)".
  - CR82-WR-01..05, CR82-IN-01..05, K-1 and K-2. Routed by R82-E2.
  - CR82G-WR-01, routed by R82-E3, and CR82G-IN-01..05, routed by R82-E4.
- **D83-02: the three agent-pick carries are asked in the same sitting.** They are A3, OBS82-V-01 and checker W-1 for
  82-04. Each gets its own question. An agent may recommend acceptance but may not record it (v7.1 Q6/Q8).
- **D83-03: fixes go in a Phase 83 fix plan, before the freeze.** Every declined item becomes a FIX:
  - Each has a named test that is RED first.
  - Each carries the CLGOV-01 governance set in the verify set of any plan that adds a module or a test file.
  - The fix plan comes before the pre-registration and freeze, so the end suite still runs "after the last fix".
  - If nothing is declined, there is no fix plan.

### End suite and red handling

- **D83-04: an unregistered red after the freeze is a STOP, ruled one red at a time.** An unregistered red is any red
  outside the 83 pre-registration that is not a stall under D79-02. For each one, the orchestrator holds a blocking
  checkpoint with the options Accept and Fix.
  - A fix lands with a test that is RED first.
  - Then only the shard or shards holding the touched files re-run, at a new frozen commit. The procedure's
    `--pass-number 2` records them, next to pass 1.
  - Whole-suite re-runs are not used for this.
- **D83-05: the per-shard seconds are recorded, not written back.** The run record keeps the measured seconds.
  `tests/suite_shards.json` changes only when the procedure's Re-sharding rule fires, at 3600 s or more. That keeps
  the frozen commit the last test-tree change of the milestone, unless a D83-04 fix lands after it.
- **Carried from Phase 79, not re-asked:**
  - D79-01: the keep-awake loop. It is process-scoped, and the run record discloses it.
  - D79-02: on any shard at 3600 s or more, or any timeout red, read Kernel-Power 506/507 first. A stall is a STOP and
    the developer rules on it.
  - D79-03: confirm that `C:/temp/v67-run/store` and `C:/temp/v70-render/` exist before the freeze. A skip or a fail on
    any store leg of `tests/test_demo5_real_render.py` is a STOP.
  - D79-04 pattern: the pre-registration record is committed alone, and that commit is the frozen commit. The
    orchestrator runs the shards in the background, one at a time. No executor runs them, and no commit lands while a
    shard runs.

### Disposition table and check

- **D83-06: one file with two sections.** `.planning/v7.1-DISPOSITION.md` has two sections:
  - § A holds exactly the 65 RESEARCH § 3 ids.
  - § B holds the baseline findings R66-C07, R66-C08, RSG-STAGE-TWO and RSG-GATE, plus every D83-01/D83-02 item.

  The check prints `ROWS 65`, `EXTRA <n>` and `PROBLEMS 0`. The § B id set must equal the list frozen in the 83-01
  sitting packet.
- **D83-07: a new check file. The Phase 80 check stays byte-identical.** The new check is
  `.planning/v7.1-END-DISPOSITION-CHECK.py.txt`, with its own `--self-test` and answered-form rehearsal. Run it as
  `./.venv/Scripts/python.exe -B`. It is a `.py.txt` file under the lint-gate rule.
- **D83-08: a FIXED row needs a PASSED test in the end suite.** Beyond CLEND-02's four conditions, the check reads the
  committed end-suite node record, and each FIXED row's named test must show PASSED there. The same record proves
  CLEND-01's rule that every CLD5/CLDRV/CLRS test passed, which closes CLDRV-02 and CLRS-03. So the table is written
  after the suite.

### Close and planning order

- **D83-09: the milestone closes after Phase 83 is verified, in v7.0's order.** Phase 83's plans end with the table
  and its check. Then:
  1. `/gsd-audit-milestone`;
  2. close rulings, asked of the developer;
  3. close by hand: archive, MILESTONES entry, and local tag `v7.1`, with no push.
- **D83-10: planning runs in two rounds.**
  - Round 1 plans 83-01 (the packet and its check) and 83-02 (the orchestrator-only sitting).
  - Once the sitting record is committed, round 2 plans the rest. That is any fix plan, the pre-registration and
    freeze, the orchestrator's background suite run, and the classify-and-table plan.
  - Fix tasks are written against real rulings, never in advance.

### Claude's Discretion
- File names under `.planning/phases/83-end-suite-disposition-closure/`, and the form of the packet and the
  pre-registration. Both must be machine-checkable.
- Whether the 79 classifier (`79-PREREG-CHECK.py.txt --classify`) is reused as it is, or copied into an 83 check.
- The agent's recommendation on each sitting question. It is a recommendation only.
- The expected-PASS list in the 83 pre-registration. It takes the R66-C07/C08 and RSG nodes, and every test named in
  CLD5, CLDRV and CLRS, extracted mechanically from REQUIREMENTS.md.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Binding rulings and requirements
- `.planning/v7.1-MILESTONE-START-RULINGS.md`: Q5 (the suite runs once at the end), Q6 (the done rule, with accept by
  ruling only) and Q8 (unattended; stop at gates).
- `.planning/REQUIREMENTS.md`: CLEND-01 and CLEND-02, plus CLD5, CLDRV and CLRS for the named tests.
- `.planning/ROADMAP.md` § Phase 83: success criteria 1-3.
- `.planning/phases/80-disposition-sitting-record-only-retirement/80-SITTING-RULINGS.md`: R80-01..40, the verbatim
  selections for the § A ACCEPTED rows.
- `.planning/phases/82-driver-run-service-test-hardening/82-EXECUTION-RULINGS.md`: R82-E2, R82-E3 and R82-E4, plus
  the unruled W-1 carry.
- `.planning/phases/82-driver-run-service-test-hardening/82-DISCUSSION-LOG.md`: CR81-WR-01..05 routed to this table.
- CLAUDE.md: interpreter binding (T-1-28), the protected worktree (T-1-11), human checkpoints, and § Scope.

### Item sources for the D83-01/D83-02 sitting
- `.planning/phases/81-demo5-contract-hardening/81-REVIEW.md`: CR81-WR-01..05 and CR81-IN-01..07.
- `.planning/phases/82-driver-run-service-test-hardening/82-REVIEW.md`: CR82-WR-01..05 and CR82-IN-01..05.
- `.planning/phases/82-driver-run-service-test-hardening/82-REVIEW-GAPS.md`: CR82G-WR-01 and CR82G-IN-01..05.
- `.planning/phases/82-driver-run-service-test-hardening/82-02-SUMMARY.md` and `82-EXECUTION-RULINGS.md` R82-E2: K-1
  and K-2.
- `.planning/phases/82-driver-run-service-test-hardening/82-RESEARCH.md` (assumption A3): uncaught
  build_inputs/listing failures.
- `.planning/phases/82-driver-run-service-test-hardening/82-VERIFICATION.md`: OBS82-V-01 and the checker W-1 carry.

### Suite and table precedent
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`: preconditions, the shards, the union check, the record, the
  Re-sharding rule and `--pass-number 2`.
- `.planning/phases/79-baseline-suite-shard-measurement/79-CONTEXT.md` (D79-01..04), `79-PREREG.json`,
  `79-PREREG-CHECK.py.txt`, `79-RUN-RECORD.md` and `79-BASELINE-FINDINGS.md`: the baseline this suite is compared
  against.
- `.planning/phases/80-disposition-sitting-record-only-retirement/80-0[1-3]-PLAN.md` and
  `.planning/v7.1-DISPOSITION-CHECK.py.txt`: the precedent for the packet, the check and the sitting. That check is
  read-only reference and is never edited.
- `.planning/research/v7.1/RESEARCH.md` § 3: the 65 ids. Agent-written; the ids are binding through CLEND-02.
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `scripts/suite_shard_tools.py`: `measure-record`. Under D83-05, use it without `--write-manifest` unless the
  re-shard rule fires.
- `79-PREREG-CHECK.py.txt --classify --compare72`: a classifier over the counted shard outputs. It needs an equivalent
  comparison against the 79 pass-1 node set.
- `.planning/v7.1-DISPOSITION-CHECK.py.txt`: the parsers for the packet and sitting record, `git_resolves`, and the
  answered-form builder. Copy patterns from it, never edit it.

### Facts measured at discussion time
- The 79 baseline, pass 1, gave `FINDINGS 4` over 9997 nodes. Its reds were R66-C01..12 (with C07/C08 as findings),
  the two RSG nodes, and R71-E1.
- The R80 rulings were: R66-C07, R66-C08, RSG-STAGE-TWO and RSG-GATE "Fix in Phase 82" (R80-33..36), and
  DEMO0-TIMEOUT "Accept" (R80-13). So at the end, the expected reds are R66-C01..06, R66-C09..12 and R71-E1, and the
  four fixed nodes must pass.
- Phase 82's heavy runs showed only the R71-E1 red. The porcelain baseline was 266 at the Phase 82 close.

### Integration Points
- Memory traps that apply:
  - concurrent pytest runs, and the guard denies them;
  - no in-repo `--basetemp`;
  - a piped exit code is the pipe's, not pytest's;
  - the executor watchdog kills a long foreground run;
  - Modern Standby stalls;
  - the context-monitor hook rewrites STATE.md;
  - `gsd-sdk query` tracking is denied by guard.py, so tracking is written by hand.
- A fix to demo5 src can break the real-render sha pin `6f4cffb1…`. Any fix plan that touches demo5 runs that pin
  test in its last verify set, following the R80-40 precedent.
</code_context>

<specifics>
## Specific Ideas

- The § B id list is frozen in the 83-01 packet before the sitting, so the table check can't be tuned to the answers.
- CR82G-WR-01 is a reproduced fail-open: a root spelled `\\?\` or `\\localhost\C$` bypasses the driver's overlap check.
  The packet gives it at least the evidence the orchestrator's own reproduction gave.
</specifics>

<deferred>
## Deferred Ideas

- The milestone audit, the close rulings and the close by hand (D83-09) come after Phase 83 is verified.
</deferred>

---

*Phase: 83-end-suite-disposition-closure*
*Context gathered: 2026-12-10*
