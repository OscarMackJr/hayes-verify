# Phase 91: Human Journey Checkpoint & End Suite - Context

**Gathered:** 2026-12-18
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 91 closes v8.0 DEMO-6 Review Console. It does two things.

1. **RCEND-01.** The developer walks the full console journey in a real browser and rules on the journey,
   accessibility and usability at a blocking `checkpoint:human-verify`.
2. **RCEND-02.** One governed six-shard suite runs at a frozen commit against the v7.2 end-suite baseline
   (`FINDINGS 0`, FROZEN_R 3186ef00ca), with no unregistered red.

Before the walk, a small fix plan closes the carried Info items that the walk would hit (D91-07). No new console
capability is in scope. The milestone close (`/gsd-audit-milestone`, v8.0 close rulings) is not part of this phase
(D91-14).

</domain>

<decisions>
## Implementation Decisions

Every decision below is a developer selection from this discussion (2026-12-18). Every one was the Recommended
option, apart from the launch follow-up (D91-06): it was asked because the first "Ctrl+C" answer conflicted with the
Phase 74 `!` timeout finding, and the developer then picked its Recommended option.

These binding rulings are not restated as new decisions:
- Q5: fixture-only.
- Q7: one governed suite at the end, with the v7.2 end suite as baseline.
- Q8: unattended, stop at gates.
- OQ-1, OQ-4 and OQ-9.
- D89-09: real-browser use, keyboard flow and contrast are judged only by the developer here.
- CLAUDE.md § Scope.

### Journey packet & launch
- **D91-01: Fresh workspace outside the repository.** For example `C:/temp/v80-p91/workspace`, created fresh for
  the walk.
  - `open_workspace` refuses overlap with the repository, so the workspace must sit outside it.
  - No in-repo leftovers may trip the credential sweep or the whole-repo walkers.
  - The packet names the exact absolute path.
- **D91-02: A numbered journey script with expected results.** One numbered step per action across all eight
  screens: New Review → Target/Classification → Review Plan → Authorization (approve) → Start → Run Status →
  Results → Control Detail → Export (both downloads).
  - Each step says what the developer should see.
  - Each step has a keyboard-only note (Tab order, focus, Enter or Space activation).
  - Each step has a contrast prompt.
- **D91-03: A short refusal set in the walk.** The developer triggers 3-5 cases by hand. Each must show the
  coded-refusal page, never a traceback. Candidates for the planner to pick from (it names the final set):
  - a bad target shape;
  - Start without an approval;
  - an approver containing a control character;
  - a malformed run id or control id in the URL;
  - a foreign Host header.

  Cases a browser cannot easily send (for example a foreign Host) may be swapped for a URL-reachable case.
- **D91-04: The developer's usual browser.** One browser. The ruling records its name and version.
- **D91-05: A socketless rehearsal of the script.** A packet-check script drives every scripted step, the refusal
  cases included, through the handler in process (no socket, because the netblock blocks `bind`). It asserts each
  step's expected status and heading or landmark text.
  - It is committed with the packet, before the walk, so the packet cannot describe pages that do not exist.
  - It follows the "rehearse gate tests over a ruled record" lesson from Ph 39.
  - It runs with `./.venv/Scripts/python.exe`.
- **D91-06: The developer launches the console in their own PowerShell window, not through `!`.**
  - A foreground `!` command times out in this session (Phase 74 finding) and would kill the console mid-walk.
  - The packet gives the command to paste:
    `.venv\Scripts\python.exe -m hayes_verify.demo6_console_server --workspace <absolute path>`, with `--port`
    optional.
  - The developer stops it with Ctrl+C (the "console stopped" path).
  - No agent starts, holds or stops the console process.

### Checkpoint shape (RCEND-01)
- **D91-07: Three questions.** The orchestrator asks three questions, each through its own `AskUserQuestion`:
  - **Journey:** all eight screens work end to end, and the refusal set shows coded pages;
  - **Accessibility:** keyboard flow, focus visibility and contrast;
  - **Usability.**

  The checkpoint is never auto-approved and never answered by agent-authored text. The agent may recommend; it may
  not rule. A partial ruling closes only what it names.
- **D91-08: Each question offers Pass, Fail-fix and Accept-with-note.**
  - Pass closes that question.
  - Fail-fix opens a gap plan; the failed question is re-asked after the fix.
  - Accept-with-note records a known issue as disclosed debt, in the developer's own words.
- **D91-09: Re-walk only the failed part.** After a Fail-fix gap plan, only the failed question(s) are re-walked and
  re-asked. Earlier Passes stand.
- **D91-10: The record is verbatim.** The checkpoint record holds:
  - the developer's selected option and any free text, verbatim;
  - the browser name and version;
  - the commit sha walked.

  The agent writes no ruling field. It is committed alone.

### Carried Info items
- **D91-11: Fix the walk-visible and behaviour items before the packet.** One fix plan, with a RED-first test for
  each item (RED by `AssertionError`, not `ImportError`). The plan covers:
  - walk-visible:
    - CR90-IN-06: the ledger run line shows a bare code with no explanation;
    - CR90-IN-09: after a Start redirect, nothing links back to the held start result;
    - CR90G-IN-01: the Run Status refusal of a non-fixture run links to itself;
    - CR90G-IN-02: the 409 page for a refused approver on an approved review has no way back;
  - behaviour:
    - CR90-IN-05: a planted approval with Cc/Cf characters is still accepted by the start;
    - CR90G2-IN-01: `render_export` treats a `CONSOLE_OK` `report_code` as a refusal;
    - CR90G-IN-03: the 422 path discards a just-read approval.

  Rules for the fix plan:
  - Fixes are additive. Removing or merging an assertion is a STOP.
  - A new top in the adapter's closure is a STOP (R89-P1).
  - A new src module bumps the module-count pin (OQ-9).
  - A new test file goes in `tests/suite_shards.json`.

  The following are carried to the v8.0 close and disclosed in the phase record, not fixed: CR90-IN-01, IN-02,
  IN-03, IN-04 and IN-07, and CR90G2-IN-02.
- **D91-12: The end suite is the shard-6 re-measure** (CR89-IN-13 / CR90-IN-08). Pass 1 records shard 6's real
  seconds, which closes the item. If any shard reaches 3600 s or more, D86-05's pass-2 re-shard applies. There is no
  separate pre-freeze measure.
- **D91-13: The fix plan gets one code-review round.** gsd-code-review covers the fix plan's files.
  - A Critical gap-closes automatically, under the standing rule.
  - Warnings and Info carry to the close, disclosed.
  - At most one re-review (the R90-C4 stopping rule).
- **Not touched:** CR89-IN-05, IN-06 and IN-11, and CR89G-IN-04. They stay for the v8.0 milestone-close rulings, as
  already ruled.

### Order & suite gating (RCEND-02)
- **D91-14: Order.**
  1. Fix plan (D91-11) and review (D91-13).
  2. Packet and rehearsal (D91-02/05), committed alone.
  3. The developer's walk and the three-question sitting (D91-07).
  4. Any Fail-fix gap plans, then a re-walk of the failed part.
  5. Freeze and pre-registration, committed alone, before the suite (roadmap SC 2).
  6. The suite, run in the background by the orchestrator once `scripts/suite_precheck.py <frozen sha> <N0>` prints
     `PRECHECK_OK`.
  7. Classification.
  8. gsd-verifier, then the by-hand Phase 91 close.

  **Stop** before `/gsd-audit-milestone` and the v8.0 close rulings. Ask before closing the milestone (D86-13 and
  v6.7 precedent).
- **D91-15: A late fix uses D86-06.** If a code fix lands after the freeze (for example a red found during the
  suite), only the shards that hold touched files re-run. They run at a new frozen commit, recorded with
  `--pass-number 2` beside pass 1. The latest pass per node decides PASSED (D86-07). The whole suite is not re-run.
  The D86 mechanics carry over unchanged:
  - D86-04: each unregistered red is a STOP with a blocking Accept or Fix question;
  - D86-05: a pass 2 when a shard reaches 3600 s or more;
  - D86-12: the run starts on `PRECHECK_OK`, with no extra go/no-go;
  - D79-02: a stall is a STOP;
  - D79-03: a store-leg skip or fail is a STOP;
  - D40-14: a shard still at 3600 s or more after pass 2 is a STOP.
- **D91-16: "Same code" is an empty console src diff.** The run record cites the walked sha and the frozen sha, and
  `git diff --quiet <walked>..<frozen> -- src/hayes_verify/demo6_console*.py` must exit 0. Records and tests may
  differ between the two commits.
  - If a post-walk fix changes a console src file, the changed part must be re-walked (D91-09) before the freeze.
  - This test was worded with the `demo6_console*.py` glob as ruled. Widening it to all of `src/` is not ruled. If
    the planner thinks it is needed, it asks.

### Claude's Discretion
- The workspace path within `C:/temp/`, and the final refusal set within D91-03's candidates.
- The rehearsal script's name and location. It must be committed, and under `scripts/` or as a `.py.txt` record,
  never a `.planning/*.py` file (lint-gate lesson).
- The pre-registration and classification record names, following the Phase 86 forms (`91-PREREG.json`,
  `91-RUN-RECORD.md` and so on).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and scope
- `CLAUDE.md`: § Scope (the v4.1 and v6.7 amendments are spent), § Environment invariants (T-1-28, T-1-11), the
  threat-model rule and § Human checkpoints.
- `.planning/v8.0-MILESTONE-START-RULINGS.md`: Q3, Q5, Q7 and Q8.
- `.planning/v8.0-RESEARCH-RULINGS.md`: OQ-1, OQ-4 and OQ-9.
- `.planning/REQUIREMENTS.md`: RCEND-01, RCEND-02, the done rule and Out of Scope.
- `.planning/ROADMAP.md`: § Phase 91 (SC 1-2) and the Phase 89 and 90 close notes (the carried items).
- `.planning/phases/89-server-preparation-screens/89-CONTEXT.md`: D89-09 (what the walk judges), D89-07/08 (headers,
  coded-refusal page).
- `.planning/phases/90-inspection-screens/90-CONTEXT.md`: D90-01..13 (routes, export, label).
- `.planning/phases/90-inspection-screens/90-CHECKPOINT-CLOSE-RULINGS.md`: R90-C1..C6 (C3 accepted CR90G-WR-02; C4
  stopping rule; C5 Info carried).

### Carried items
- `.planning/phases/90-inspection-screens/90-REVIEW.md`: CR90-IN-01..09.
- `.planning/phases/90-inspection-screens/90-REVIEW-GAPS.md`: CR90G-IN-01..03 (and CR90G-WR-02, accepted).
- `.planning/phases/90-inspection-screens/90-REVIEW-GAPS2.md`: CR90G2-IN-01/02.

### End-suite procedure and precedent (v7.2, Phase 86)
- `.planning/phases/86-end-suite-disposition-closure/86-CONTEXT.md`: D86-04..07, D86-12 and D86-13.
- `.planning/phases/86-end-suite-disposition-closure/86-RUN-RECORD.md`: the baseline run, FROZEN_R
  3186ef00ca5850b5860209b93cc062669b599447, and the record form.
- `.planning/phases/86-end-suite-disposition-closure/86-PREREG.json`, `86-PREREG-PASS2.json`,
  `86-PREREG-CHECK.py.txt` and `86-CLASS-END.txt`: the pre-registration and classification forms.
- `.planning/v7.2-DISPOSITION.md` and `.planning/v7.2-CLOSE-RULINGS.md`: the baseline's dispositions.
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`: assign, measure-record, the estimates cut and the re-sharding
  rule.
- `scripts/suite_precheck.py` (`usage: suite_precheck.py <frozen sha> <N0>`), `scripts/suite_shard_tools.py` and
  `scripts/suite_dangling_walk.py`.
- `tests/suite_shards.json` (shard-6 1974, unsharded 10378 at the Phase 90 close) and `tests/suite_estimates.json`.

### Console under test
- `src/hayes_verify/demo6_console_server.py`: `ROUTES` (:904), `main` (:933) and `USAGE` (:112).
- `src/hayes_verify/demo6_console.py`, `demo6_console_records.py`, `demo6_console_views.py` and
  `demo6_console_pages.py`.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- The socketless handler tests from Phases 89-90 already drive `ConsoleHandler` in process. The D91-05 rehearsal
  should reuse their request-building helpers rather than build a new harness.
- `make_handler(state)` / `ConsoleState(workspace, token)` bind one launch. `launch_line(port, token)` prints the
  URL the developer opens.
- `open_workspace` builds the store, the sandbox (byte copies of six files plus `.git`) and the reviews directory.
  It refuses overlap with the repository.

### Established Patterns
- Checkpoint sittings: a packet and check are committed alone. The orchestrator asks the questions. The record holds
  verbatim rulings and is committed alone (D83-01 / D86-01 pattern).
- End suite: pre-registration and freeze committed alone, `PRECHECK_OK`, a background six-shard run, then
  classification against the baseline; reds become blocking Accept or Fix questions.
- Closing by hand: a byte-level script for ROADMAP, which has mixed line endings (memory: Edit normalizes LF lines;
  roadmap.update-plan-progress corrupts endings).

### Integration Points
- The fix plan touches `demo6_console_server.py`, `demo6_console_views.py` and `demo6_console_pages.py`, and their
  tests. The every-route security-header test and the RCBND-01 closure pins must stay green.
- New test files go in `tests/suite_shards.json`. Bump the module-count pin in
  `tests/test_demo1a_profile_boundaries.py` only if a src module is added (none expected).

</code_context>

<specifics>
## Specific Ideas

- The packet should state up front that the fixture corpus is evaluated whatever target is typed (the D89-10
  notice), so the developer isn't surprised by Results.
- Record the walked commit's sha in the packet header and in the ruling record, so D91-16 can be checked
  mechanically.

</specifics>

<deferred>
## Deferred Ideas

None. The discussion stayed within the phase scope. The carried items are routed as follows:
- to the v8.0 close: CR90-IN-01..04 and CR90-IN-07, CR90G2-IN-02, CR89-IN-05/06/11 and CR89G-IN-04;
- accepted under R90-C3: CR90G-WR-02.

</deferred>

---

*Phase: 91-human-journey-checkpoint-end-suite*
*Context gathered: 2026-12-18*
