# Phase 86: End Suite & Disposition Closure - Context

**Gathered:** 2026-12-13
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 86 is the last phase of v7.2. It delivers, in order:

- **A CHECK83 successor (CDEND-01).** It is built RED first, before the freeze. It fixes CR83-CR-03/04, WR-01/03/04
  and IN-05, and adds the pass-2 (Part R) registration form. CHECK83 stays byte-identical to 7a31b0fd21.
- **The governed six-shard end suite (CDEND-02, Q5).** It runs once at a frozen commit, in the background, run by the
  orchestrator, with the 11 v7.1 reds pre-registered with their reasons. The Re-sharding rule is expected to fire on
  shard-3 (manifest 3584.91 s; v7.1 pass 1 3897.89 s) and to force a pass 2. The successor prints `FINDINGS 0` over
  the committed node record.
- **An ENDCHK successor and the v7.2 disposition table (CDEND-03).** `.planning/v7.2-DISPOSITION.md` holds 62 rows
  (32 start items + 18 CDFIX-04 + 12 R85-C1), each FIXED with its test or check, or ACCEPTED with its ruling. The check
  prints `ROWS 62` and `PROBLEMS 0`. ENDCHK stays byte-identical to 7a31b0fd21.

Not in this phase: editing CHECK83, ENDCHK or any v7.1 record (REQUIREMENTS Out of Scope); any run, fetch, push,
merge, dispatch, activation or promotion (CLAUDE.md § Scope; the run here is the local test suite only).

</domain>

<decisions>
## Implementation Decisions

Every answer below is the developer's selection. The orchestrator asked each question through its own
`AskUserQuestion` in the main session on 2026-12-13, and every pick was the Recommended option. These decisions settle
the process only. None of them disposes of any item. The 12 R85-C1 items are disposed at the D86-01 sitting.

### The 12 R85-C1 rows

- **D86-01: a blocking packet sitting, before the freeze (the D83-01 pattern).** The 12 items are CR85-IN-03..08
  (85-REVIEW.md) and CR85G-IN-01..06 (85-REVIEW-GAPS.md).
  - The first plan measures each item at HEAD into a sitting packet.
  - It writes a read-only sitting check, with a self-test and a rehearsal over an answered form.
  - It commits the packet and the check alone, before any question is asked.
  - The orchestrator then asks one question per item, with the options Accept and Fix in Phase 86. The sitting is
    never auto-approved and never answered by agent-authored text. The agent may recommend; it may not rule.
  - The record is committed alone.
- **D86-02: declined items are fixed in a fix plan, before the freeze (the D83-03 pattern).** Each fix has a named test
  that is RED first, by AssertionError. Fixes are additive, and an assertion removal or merge is a STOP. The CLGOV-01
  and D5GOV-01 governance sets go in the verify set of any plan that adds a module or a test file. If nothing is
  declined, there is no fix plan.
- **D86-03: the two verifier open items are notes, not rows. ROWS stays 62.**
  - The CR84G2-WR-03 row cites its committed plant (85-08 RED f4e1b050c0, fix d07c465c69) and discloses that the
    mutant-kill evidence is the scratch `C:/temp/v72-p85/85-08-mutant.py` only.
  - The `tests/suite_estimates.json` precheck row still reads 26 passed; the file now holds 36. If pass 2's re-shard
    runs, the procedure's estimates cut removes every timed file's entry, this one included. If no re-shard runs, the
    stale row is disclosed in the run record. Either way, the end suite does not depend on it.

### Reds after the freeze

- **D86-04: carry D83-04.** An unregistered red is any red outside the pre-registration that is not a D79-02 stall.
  Each one is a STOP. The orchestrator holds one blocking Accept / Fix question per red, never auto-approved.
  - A Fix lands with a RED-first test, after the run and before the table.
  - An Accept is recorded as an accepted-by-ruling note in the run record. It is not a new table row unless the
    developer rules so.
- **D86-05: one pass 2 serves both purposes.** When pass 1 puts a shard at 3600 s or more:
  1. rule the pass-1 reds first, and land any fixes;
  2. then commit the pass-2 freeze: the re-shard manifest, the weights record, the cut estimates file, and the pass-2
     pre-registration in the successor's pass-2 form;
  3. pass 2 runs all six shards once.

  A shard still at 3600 s or more after pass 2 is a STOP (D40-14).
- **D86-06: with no pass 2, only the touched shards re-run.** If no shard reaches 3600 s but a red needed a fix, only
  the shards holding the touched files re-run, at a new frozen commit, recorded with `--pass-number 2` next to pass 1.
  The whole suite is not re-run.
- **D86-07: the latest pass per node decides PASSED (D83-08).** For each FIXED row's named test, the latest pass that
  ran the node decides. If pass 2 re-ran all six shards, pass 2 alone decides. The successor checker reads both records
  and states which pass it used for each node.

### Table shape

- **D86-08: one file, sections by origin.** `.planning/v7.2-DISPOSITION.md` has:
  - § A: the 32 start items (RESEARCH § 3-5; Q3). The 15 accepted among them cite R84-01..15 of the Phase 84 sitting
    record. Its 16th Accept, R84-16 CHECK83-PIN, was an extra ask (D84-09) and is not one of the 32.
  - § B: the 18 CDFIX-04 findings (D85-03), each FIXED with its 85-0N plant and fixing commit;
  - § C: the 12 R85-C1 items, each FIXED or ACCEPTED per the D86-01 sitting;
  - § D, counted as EXTRA, not ROWS: see D86-10.

  The check prints `ROWS 62`, `EXTRA 6` and `PROBLEMS 0`, and checks each section's id set separately.
- **D86-09: the expected ids are frozen in the ENDCHK successor.** The 62 ids, and the 6 EXTRA ids, are written
  literally into the successor checker with their sources cited, when it is built RED first. It does not read
  REQUIREMENTS.md at check time (trap 6, CHECK83's stale pin). Its self-test plants a missing, an extra and a
  duplicate id, alongside the CR83-IN-04, CR83G-WR-01..03 and CR83G-IN-01 plants CDEND-03 names.
- **D86-10: § D EXTRA lists the six R85-E3 fixes.** CR85-WR-01..04 and CR85-IN-01/02 are FIXED, each with its fixing
  commit (28dfcb427b, d5b0f19ab4, b6746c6115) and named test. Each named test must be PASSED in the end suite (D86-07).
  - **Not ruled:** where R84-16 CHECK83-PIN (accepted, outside the 32) appears in the table. It could be listed in
    § D, which would make the line `EXTRA 7`, or it could be left out. The developer's EXTRA selection named only the
    six R85-E3 findings. Put the question to the developer as an extra ask at the D86-01 sitting, before the ENDCHK
    successor freezes its id set.

### Plan rounds, run start and close

- **D86-11: two planning rounds, checkers first.**
  - Round 1 plans four things, none of which depends on the rulings: the sitting packet and check; the
    orchestrator-only sitting; the CHECK83 successor (RED first, with the pass-2 form); and the ENDCHK successor (RED
    first, with the frozen 62 + 6 ids).
  - Round 2 is planned after the sitting record is committed. It covers the fix plan (only if anything is declined),
    the pre-registration and freeze, the orchestrator's background run, and the classify-and-table plan.
  - Fix tasks are written against real rulings, never in advance.
- **D86-12: unattended from the freeze to the gates (Q8).** The run starts at the freeze commit once
  `scripts/suite_precheck.py <frozen sha> <N0>` prints `PRECHECK_OK`. There is no extra go/no-go checkpoint. It stops
  only at blocking gates:
  - the D86-01 sitting;
  - an unregistered red (D86-04);
  - a stall (D79-02);
  - a store-leg skip or fail (D79-03);
  - a shard still at 3600 s or more after pass 2 (D40-14).
- **D86-13: the milestone closes after Phase 86 is verified, in D83-09's order.**
  1. `/gsd-audit-milestone`;
  2. close rulings, asked of the developer;
  3. close by hand: archive, MILESTONES entry, local tag `v7.2`, with no push.

  No SDK `phase.complete` or milestone verbs.

### Carried, not re-asked

- **Q5:** one governed suite, at the end only. The v7.1 end suite (aa49d2aa72, 11 pre-registered reds) is the
  baseline. There is no pre-emptive re-shard (research trap 5).
- **D79-01:** the keep-awake loop. It is process-scoped, and the run record discloses it.
- **D79-02:** on any shard at 3600 s or more, or any timeout red, read Kernel-Power 506/507 first. A stall is a STOP.
- **D79-03:** confirm that `C:/temp/v67-run/store` and `C:/temp/v70-render/` exist before the freeze. A skip or a fail
  on any store leg of `tests/test_demo5_real_render.py` is a STOP.
- **D79-04:** the pre-registration record is committed alone, and that commit is the frozen commit. The orchestrator
  runs the shards in the background, one at a time. No executor runs them, and no commit lands while a shard runs.
- **D83-05:** the per-shard seconds are recorded, and `tests/suite_shards.json` is written only by the Re-sharding
  rule. Under Q5 and research § 5 the procedure's `measure-record` (`--pass-number 2 --prior-record ...`) then writes the
  manifest as measured from pass 2, and nothing is reverted.
- **D83-08:** a FIXED row needs a PASSED test in the end suite, so the table is written after the suite.
- **R85-C1:** ROWS 62.

### Claude's Discretion

- File names under `.planning/phases/86-end-suite-disposition-closure/`. The research proposes
  `86-PREREG-CHECK.py.txt` and `.planning/v7.2-END-DISPOSITION-CHECK.py.txt` (the `.py.txt` lint-gate rule, trap 9).
- The form of the packet, the pre-registration and the run record. Each must be machine-checkable.
- The agent's recommendation on each sitting question. It is a recommendation only.
- Whether the 79/83 classifier logic is reused in the CHECK83 successor or rewritten there.
- The expected-PASS list in the pre-registration. It is extracted mechanically: every FIXED row's named test, plus
  the three real-render store legs.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and scope
- `CLAUDE.md`: § Scope, § Environment invariants (interpreter binding T-1-28, protected worktree T-1-11), and the
  threat-model rule.
- `.planning/v7.2-MILESTONE-START-RULINGS.md`: Q3, Q5 (one end suite), Q6 (every item disposed) and Q8 (unattended,
  stop at gates).
- `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-RULINGS.md`: the 15 ACCEPT rulings
  (§ A rows).
- `.planning/phases/85-suite-precheck-code-fixes/85-EXECUTION-RULINGS.md`: R85-E3 and R85-C1 (ROWS 62, the 12 rows).
- `.planning/REQUIREMENTS.md`: CDEND-01..03, the done rule and Out of Scope.
- `.planning/ROADMAP.md`: § Phase 86.

### Items and their evidence
- `.planning/research/v7.2/RESEARCH.md`: § 2 traps, § 3-5 the 32 items, § 4.1 the successor proposal, § 5
  SHARD3-CEILING, and § 8.
- `.planning/phases/85-suite-precheck-code-fixes/85-REVIEW.md`: CR85-IN-03..08.
- `.planning/phases/85-suite-precheck-code-fixes/85-REVIEW-GAPS.md`: CR85G-IN-01..06.
- `.planning/phases/85-suite-precheck-code-fixes/85-VERIFICATION.md`: the open items (D86-03).
- `.planning/phases/85-suite-precheck-code-fixes/85-0[1-9]-SUMMARY.md` and `85-10-SUMMARY.md`: the § B and § D
  fixing commits and plants.

### Predecessors (read only, never edited)
- `.planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt`: CHECK83.
- `.planning/v7.1-END-DISPOSITION-CHECK.py.txt`: ENDCHK.
- `.planning/v7.1-DISPOSITION.md`: the v7.1 table form, ROWS 65 / EXTRA 37.
- `.planning/phases/83-end-suite-disposition-closure/83-CONTEXT.md`: D83-01..10.
- `.planning/phases/83-end-suite-disposition-closure/83-RUN-RECORD.md`: the v7.1 run, including pass 2.
- `.planning/phases/83-end-suite-disposition-closure/83-SITTING-CHECK.py.txt` and `83-SITTING-PACKET.md`: the
  sitting pattern.
- `.planning/v6.6-RULED-REDS.json`: R66-C01..06 and C09..12.

### Suite procedure and tools
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`: assign, `measure-record` and the estimates cut (:61-94), and
  the Re-sharding rule (:244-256).
- `scripts/suite_shard_tools.py`, `scripts/suite_precheck.py` and `scripts/suite_dangling_walk.py`.
- `tests/suite_shards.json` (shard-1 377, unsharded 10072) and `tests/suite_estimates.json`.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- **CHECK83** (`83-PREREG-CHECK.py.txt`): the classifier, the node-record parse and `--check-record`. It is copied
  into the successor and changed there; CHECK83 itself is never edited.
- **ENDCHK** (`v7.1-END-DISPOSITION-CHECK.py.txt`): the table parse, the `closed_evidence` clauses and the node-record
  PASSED lookup. Its successor fixes CR83-IN-04 and CR83G-WR-01..03/IN-01.
- **`83-SITTING-CHECK.py.txt` and `84-SITTING-CHECK.py.txt`:** the sitting-check and rehearsal shape for D86-01.
- **`scripts/suite_precheck.py`:** the launch gate. It now honours git return codes (85-09).

### Established Patterns
- Checkers live as `.py.txt` files, run as `./.venv/Scripts/python.exe -B <file>`, each with `--self-test` and one
  named plant per finding.
- `tests/test_planning_record_frontmatter.py` (floor 84) judges this phase's SUMMARY, VALIDATION and VERIFICATION
  files at HEAD.
  - Use `requirements-completed` / `requirements-contributed`. No frontmatter line may contain `partial` or
    `not complete` (R85-E1).
  - VALIDATION must be compliant before the close.
  - `verified:` must not be later than its commit.
- Long runs go in the background, with output to files, never a piped exit code. Before each run, the process check
  `ps -W | grep -i venv | grep -ic "pytho[n]"` must print 0. Never `--basetemp`.

### Integration Points
- The pre-registration commit is the frozen commit (D79-04). The precheck takes that sha and N0 = the porcelain count
  (266 in Phase 85).
- `tests/test_suite_shard_partition.py`: `test_every_measured_shard_is_under_the_sixty_minute_ceiling` judges the
  written manifest.

</code_context>

<specifics>
## Specific Ideas

- The 62 + 6 ids are frozen literally in the ENDCHK successor (D86-09). Sources:
  - the 32 ids: RESEARCH § 3-5;
  - the 18: REQUIREMENTS CDFIX-04 (84-REVIEW.md WR-01..07 and IN-01..05, CR84G-IN-01, CR84G2-WR-01..03,
    CR84G2-IN-01..02);
  - the 12: R85-C1;
  - the 6 EXTRA: R85-E3.
- Budget about 9-10 h of governed runtime, with Modern Standby risk as before.

</specifics>

<deferred>
## Deferred Ideas

None. The discussion stayed within the phase scope.

</deferred>

---

*Phase: 86-end-suite-disposition-closure*
*Context gathered: 2026-12-13*
