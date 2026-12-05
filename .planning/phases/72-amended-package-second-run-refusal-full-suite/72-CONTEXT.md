# Phase 72: Amended Package, Second-Run Refusal & Full Suite - Context

**Gathered:** 2026-12-04
**Status:** Ready for planning

<domain>
## Phase Boundary

The phase does three things, all on fixtures and with no network access, fetch or run:
1. **RPKG-01.** It adds the amended request and `RSA-` authorization drafts to `docs/v67_run_package/`. It also
   brings `RUN_PACKAGE.md`, `WALKTHROUGH.md` and `CLAUDE_MD_AMENDMENT_DRAFT.md` up to date. Nothing in the package
   is applied, and no owner-approval, authorization or window slot is filled by an agent.
2. **RREC-01.** It adds a check that refuses any fetch or run start once a v6.7 consumption record exists. The
   record is written when the first run starts, whatever its outcome. A named test shows each refusal and the
   write, and an in-memory load-bearing leg shows each refusal clause matters.
3. **RREG-01.** Last, with every v6.7 code change and the package amendment in place, the full governed six-shard
   suite runs once. A written record compares it with the v6.6 final suite.

The carried CR71 debt (R71-E4) is also handled here, before the suite (D72-08..D72-10).

Not in this phase:
- Any gate: owner approval, wording adoption and go/no-go are Phase 73.
- The CLAUDE.md append. CLAUDE.md is in no Phase 72 seam (R70-02), and its first 8091 bytes and the D71-03
  whole-file pin stay as they are.
- `docs/v66_run_package/**` and `tests/test_v66_run_package.py`, which stay byte-unchanged (D70-02). The same
  goes for the five R70-03 frozen-by-record modules.
- Writing the real v6.7 consumption record. Only the developer's run in Phase 74 writes it, and no test does.

</domain>

<decisions>
## Implementation Decisions

D72-01..D72-12 are the developer's selections, made on 2026-12-04 through the orchestrator's own
AskUserQuestion in the main session, with no subagent between question and answer. Every selection was the
option marked "(Recommended)", and no free-text notes were given. The verbatim questions and options are in
72-DISCUSSION-LOG.md. Items marked "agent pick (not a ruling)" are the orchestrator's own.

### Carried forward (not re-asked)
- **Package location: D70-02.** RPKG-01's "new directory or in-place" question is already ruled: a new
  `docs/v67_run_package/` (70-CONTEXT.md, D70-02, selected "New docs/v67_run_package/ (Recommended)"). SC1's
  "recorded as a ruling" cites D70-02. Phase 72 adds the two JSON drafts to that directory.
- **The seam.** Phase 72's seam is appended to `.planning/v6.7-DISPATCH-RULE.md` by ruling before the first plan
  (R70-01), asked at plan time after research, as in Phase 71. Until then, no existing file outside `.planning/`
  is in Phase 72's seam.
- **The `!` commands, directory rules and amendment base** are Phase 70's (D70-05, D70-06, R70-02), with the
  overlap refusal from D71-02 and CR71-WR-01.

### The v6.7 consumption record (RREC-01)
- **D72-01 -- A fixed repository path.** [Selected: "Repo path (Recommended)"]
  - The record is a fixed file in the repository, e.g. `.planning/v6.7-RISKMVP-CONSUMPTION.json`. It is
    published once and never overwritten, as v4.1 did (D31-01).
  - The fetch and the run service both check it, so a fresh store root cannot bypass it.
  - The run service's per-authorization store-root ledger (D44-04) stays as it is.
- **D72-02 -- Written at the run service's consumption point.** [Selected: "Run service consumption point
  (Recommended)"]
  - The run service writes the record where it already consumes (D44-02): after its input checks pass, and before
    it reads target material.
  - A start refused for a mistyped path or a bad request consumes nothing and can be corrected.
  - From that point on the run is consumed, whatever its outcome. That is RREC-01's "first run start".
- **D72-03 -- The fetch may be repeated until the run starts.** [Selected: "Until the run starts (Recommended)"]
  - The fetch only reads the target, and the run binds the retained set's digest itself.
  - The fetch is refused once the run's consumption record exists.
  - "Once each" (start ruling Q1) stays a walkthrough instruction for the fetch, and the walkthrough says so.
- **D72-04 -- Every start is also refused after the v6.7 close.** [Selected: "Yes, refuse after close
  (Recommended)"]
  - The fetch and the run service refuse when the v6.7 milestone audit file exists, at `.planning/` or archived
    under `.planning/milestones/`. This is the D31-02 pattern: no clock is involved.
- Agent pick (not a ruling): the exact record path, its fields and the refusal reason codes are the planner's,
  following `demo1b_run.py`. That means an exclusive publish (`mkstemp` + fsync + `os.link`), a refusal whether
  the record is committed or not, and the close markers checked first.
- Agent pick (not a ruling): the real record is protected like v4.1's. No test may write it, and a sweep in the
  manner of `test_no_test_writes_the_real_consumption_record` covers the v6.7 path. Plans adding in-memory legs
  must run that sweep (see the Phase 71 lesson below).

### The package drafts (RPKG-01)
- **D72-05 -- A new authorization id, `RSA-V67-RISKMVP-42AA362C`.** [Selected: "New RSA-V67-RISKMVP-42AA362C
  (Recommended)"]
  - Nothing can read the v6.6 approval (`bc00f8ef1a`) as covering this package, and the run service's ledger for
    each id starts empty.
  - The request's `run_authorization_id` matches the new id. Phase 73's owner approval (RGATE-01) approves it.
- **D72-06 -- Copy the v6.6 values and prove each one.** [Selected: "Copy v6.6, prove each (Recommended)"]
  - The other request values are copied from `docs/v66_run_package/RUN_REQUEST_DRAFT.json`: the commit, the 21
    control ids, the EMS authority pin, the profile digest and the target.
  - A committed test proves each one still matches the code at HEAD:
    - the profile digest is recomputed;
    - the EMS pin equals the run service's pin;
    - there are 21 controls.

    The same test validates both drafts against their schemas.
  - A value that no longer matches is a STOP for the developer, never a silent update.
- **D72-07 -- The amendment draft, RUN_PACKAGE.md and the walkthrough describe the consumption record.**
  [Selected: "Yes, all three (Recommended)"]
  - The amendment draft says the authorization is consumed by the first run start, whatever its outcome, and
    expires at the v6.7 close, as the v4.1 amendment did.
  - `RUN_PACKAGE.md` and `WALKTHROUGH.md` name:
    - the record path, and when the record is written;
    - both refusals (record exists, close marker exists);
    - that the fetch may be repeated until the run starts (D72-03);
    - that the record is committed in Phase 74.
  - Every owner-approval, authorization and window slot stays unfilled.
- Agent pick (not a ruling): the file names follow v6.6: `docs/v67_run_package/RUN_REQUEST_DRAFT.json` and
  `RUN_AUTHORIZATION_DRAFT.json`. The checks extend `tests/test_v67_run_package.py`. The "added in Phase 72"
  sentence in `RUN_PACKAGE.md` § Files is updated.

### CR71 carried debt (R71-E4)
- **D72-08 -- The warnings are fixed; the Info items are asked one at a time.** [Selected: "Fix warnings, ask
  Info per item (Recommended)"]
  - CR71-WR-03, WR-04, WR-05 and WR-07 are fixed in Phase 72, each with a named test and a load-bearing leg.
  - CR71-IN-01..05, IN-07 and IN-08 are put to the developer one at a time at plan time, after research, as fix /
    carry / close (the D71-06..08 pattern).
  - A fix that would leave the seam or change a byte-pinned file is also asked. WR-07 is in
    `tests/test_ems_v2_output_regen.py`.
- **D72-09 -- CR71-IN-06: the overlap refusal moves into a shared guard.** [Selected: "Move into a shared guard
  (Recommended)"]
  - `run()` and `replay()` refuse overlapping roots too, with a test for each entry, not only `main()`.
  - `RUN_PACKAGE.md`'s "the run service itself refuses" then stays true for every entry.
- **D72-10 -- Every fix goes in before the suite**, so the suite covers it. This follows from RREG-01 ("after RFIX
  and RDEBT") and D72-11; it is not a separate question.

### Suite run and comparison (RREG-01)
- **D72-11 -- Review, then fixes, then the suite.** [Selected: "Review, fixes, then suite (Recommended)"]
  - Phase 72's code and package plans run first.
  - Then comes the code review of those changes, with any gap fixes.
  - The suite plan is last, so it runs after every v6.7 code change, review fixes included (SC3). The comparison
    record is the phase's last artifact.
- **D72-12 -- An unnamed outcome change is ruled per test; only the touched shards re-run.** [Selected: "Rule
  each; re-run touched shards (Recommended)"]
  - Each outcome change no v6.7 plan names is a STOP, put to the developer one test at a time: accept it as a
    ruled red, or fix it.
  - A fix lands in a gap plan. Only the shards holding the changed files' tests re-run, and the comparison record
    cites both runs.
  - A full re-run happens only if the developer rules one.
- Carried precedent (not re-asked):
  - The baseline is the v6.6 final suite: 69-11, `69-COMPARE.md`, FROZEN `f82ae03ab0`, 10 failed, 9524 passed,
    1 skipped.
  - The ground truth (the expected set) is pre-registered and committed before shard 1.
  - The shards run in the background, one pytest at a time, with Kernel-Power reads.
  - The comparison names:
    - R71-E1 (the v62 packet node, expected red);
    - the three renames from 71-04 and 71-06;
    - the 8 D70-01 re-pinned tests, which must be green;
    - every new Phase 70-72 node.

### Claude's Discretion
- The record's exact path name, fields and reason codes, and where the shared check lives (D72-01..04).
- How the two-entry overlap guard is factored (D72-09).
- The plan split and wave order, within D72-11's order.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Requirements and rulings
- `.planning/REQUIREMENTS.md` § RPKG-01, RREC-01, RREG-01: the requirement text.
- `.planning/ROADMAP.md` § Phase 72: the goal and success criteria SC1-SC4.
- `.planning/v6.7-MILESTONE-START-RULINGS.md`: Q1 (the one run, fetch + run service once each) and Q4 (the suite
  once before the gates).
- `.planning/v6.7-DISPATCH-RULE.md`: the seam rules, the never-edited set and the stop sentence. Phase 72's seam is
  appended there by ruling (R70-01). Check with `.planning/v6.7-DISPATCH-CHECK.py.txt`.
- `.planning/phases/70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba/70-CONTEXT.md`: D70-02 (the
  package directory), D70-05/06 (the directories and comparison).
- `.planning/phases/71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651/71-CONTEXT.md`: D71-02, D71-03,
  D71-06..08.
- `.planning/phases/71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651/71-RULINGS-EXECUTE.md`: R71-E1
  (the expected red) and R71-E4 (the CR71 carry).
- `.planning/phases/71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651/71-REVIEW.md`: CR71-WR-03/04/05/07
  and CR71-IN-01..08, the carried items.

### Package
- `docs/v67_run_package/RUN_PACKAGE.md`, `WALKTHROUGH.md`, `CLAUDE_MD_AMENDMENT_DRAFT.md`: amended here.
- `docs/v66_run_package/RUN_REQUEST_DRAFT.json`, `RUN_AUTHORIZATION_DRAFT.json`: the source values (D72-06).
  Read-only.
- `tests/test_v67_run_package.py`: the package test that is extended.
- `schemas/run_service_request.schema.json`, `schemas/run_service_authorization.schema.json`: the schemas both
  drafts must validate against (SC1).

### Consumption pattern (v4.1)
- `src/hayes_verify/demo1b_run.py`: `CONSUMPTION_RECORD_PATH`, `V41_CLOSE_MARKER_PATH`,
  `V41_ARCHIVED_CLOSE_MARKER_PATH`, `require_authorization_unconsumed`, `write_consumption_record` (the D31-01/D31-02
  pattern). Read-only.
- `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`: the sweep pattern. Its
  rule (l) refuses `sys.modules`, `globals`, `importlib` and similar in any test file naming `demo1b_run`.

### Suite baseline
- `.planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-COMPARE.md`: the v6.6 final
  suite and its comparison method.
- `.planning/v6.6-RULED-REDS.json`: the v6.6 ruled reds.
- `tests/suite_shards.json`: the shard rows. At Phase 71's end: shard-3 1663, shard-5 1310, shard-6 3610,
  unsharded 9672.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `demo1b_run.write_consumption_record` / `require_authorization_unconsumed`: the exclusive-publish and refusal
  idiom to mirror (D72-01, D72-04). Importing `demo1b_run` into a test file brings it under the sweep's rule (l).
- `run_service_entry.py:1666` `store.publish_consumption(...)`: the existing consumption point (D44-02) where D72-02
  writes the repo record.
- `run_service_entry.py:209` `SVC_STORE_RETAINED_OVERLAP`, checked only in `main()` (:2132-2158); `run()` is at
  :1806 and `replay()` at :1957 (D72-09).
- `riskmvp_fetch.py`: the fetch. Its refusal path (`_output_problem`, D70-04) is where the D72-03/04 refusal joins.

### Established Patterns
- Load-bearing legs are in-memory (`test_<rule>_is_load_bearing`); the classifier denies on-disk disarm legs.
- Gate and package tests read committed blobs, never the working tree.
- Any new `run_service_*` module turns the crash matrix's four name lists red. Keep new code out of a new
  `run_service_*` module name, or name it in a plan.
- New test files and new tests change `tests/suite_shards.json`; record the counts once, before the suite plan.

### Integration Points
- The run service and the fetch each gain the record and close-marker refusals. Each is a separate entry, so each
  gets its own named test.
- `docs/v67_run_package/` gains two JSON files, which `tests/test_v67_run_package.py` validates.

</code_context>

<specifics>
## Specific Ideas

- Phase 71 lesson: 71-07 bound `sys.modules` in a file the consumption sweep covers, and only the phase-end gate
  saw it (R71-E3). Every Phase 72 plan that adds an in-memory leg runs the consumption sweep too. That applies
  above all to a plan touching consumption code.
- The suite's comparison must name R71-E1 by node id, or it reads as an unnamed red.

</specifics>

<deferred>
## Deferred Ideas

None. The discussion stayed within the phase.

</deferred>

---

*Phase: 72-amended-package-second-run-refusal-full-suite*
*Context gathered: 2026-12-04*
