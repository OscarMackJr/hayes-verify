# Phase 92: Address Tech Debt: v8.0 Carried Findings - Context

**Gathered:** 2026-12-19
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 92 disposes of every item the v8.0 milestone audit raised (AUD80-1..6, `.planning/v8.0-MILESTONE-AUDIT.md`,
audited at `e87971f05b`). Each item is fixed with a named test, accepted by a recorded developer ruling, or noted
for the v8.0 close. It must happen before the v8.0 close. There are no requirement ids, and REQUIREMENTS.md does not
change.

No new console capability is in scope. The v8.0 milestone close (close rulings, archive, tag) is not part of this
phase: AUD80-4 and AUD80-5 are only noted there (D92-11).

</domain>

<decisions>
## Implementation Decisions

Every decision below is a developer selection from this discussion (2026-12-19), and every one was the Recommended
option. The verbatim questions and options are in `92-DISCUSSION-LOG.md`.

These binding rulings are not restated as new decisions:
- v8.0 start rulings: Q5 fixture-only, Q7 suite, Q8 unattended, stop at gates.
- R86-STOP-01, the review stopping rule.
- D86-06, touched-shard re-runs.
- CLAUDE.md § Scope, Environment invariants and Threat models.

### Code fixes
- **D92-01: CR91-WR-01, refuse Cs.**
  - Add the surrogate category `Cs` to `_REFUSED_CATEGORIES` in `src/hayes_verify/demo6_console_records.py:250`.
    Both `approver_problem` and `approval_problem` then refuse a lone surrogate.
  - A named test plants an `approval.json` holding a lone surrogate. It asserts a coded refusal and no crash of the
    Authorization page, and it must be seen RED before the fix.
  - Co and Cn are not added; that option was declined.
  - The approval schema docstring and the D88-10/D91-11 comments must still describe the check truly.
- **D92-02: AUD80-2, update the crash-matrix pin deliberately.**
  - Name the `demo6_console.py -> run_service_entry` reach (88-02, 8a233fc8b7) in `TRACKED_SRC_ENTRY_REACH`
    (`tests/test_run_service_crash_matrix.py:8866`), in the tuple shape the test compares.
  - `test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals` must then pass, and it must still fail if
    any other module reaches the entry. Prove that with an in-memory load-bearing check, not an on-disk disarm.
  - The R91-E03 accept is then superseded for this node.
- **D92-03: AUD80-3, one code-review round.**
  - One gsd-code-review over the 91-08 `post_origin_allowed` diff (15f80457d7, `demo6_console_server.py`) together
    with every Phase 92 src and test change.
  - A Critical gets a gap plan. Warnings and Info are disclosed and carried under R86-STOP-01, with no further
    review round.
- **D92-04: CR91-WR-02, add the missing test.**
  - A named test asserts that `_held_result_path` does not show a held result for another run id.
  - If the test exposes a bug, the fix goes in the same plan.

### Remaining review findings (AUD80-1)
- **D92-05: The 18 CHECK91 findings are accepted, because the checker is spent.**
  - The findings: CR91C-WR-01..03 and CR91C-IN-01..05 (`91-REVIEW-CHECK91.md`), and CR91R-WR-01/02 and
    CR91R-IN-01..05 (`91-REVIEW-CHECK91-R2.md`).
  - CHECK91 classified its one run, and nothing reruns it. A future end-suite checker starts from a successor, not
    from CHECK91.
  - No CHECK91 byte is edited.
- **D92-06: The 15 console Info items are triaged, most are fixed, and the rest are ruled.**
  - The items: CR91-IN-01..05, CR90-IN-01..04/07, CR90G2-IN-02, CR89-IN-05/06/11 and CR89G-IN-04.
  - Research proposes FIX or ACCEPT for each, with a reason.
  - Each FIX item is fixed with a named test, or a named inspection command for comment-only and dead-code items.
  - The proposed ACCEPTs go to the developer in **one blocking sitting**, one question per item, asked by the
    orchestrator's own AskUserQuestion. An agent proposes and never records an accept. A partial ruling closes only
    the items it names.
  - CR89-IN-06 (Ctrl-C kills the run thread, exit 0) is the largest; research must size it.
- **D92-07: G2I-03 stays accepted.** The disposition table cites D89-02. There is no new ruling and no code.

### Older carries and record notes
- **D92-08: R7-IN-01..06 and the 43 section-E ids are accepted and closed.**
  - They have been carried twice (v7.2 C5, v8.0 start Q4). They are recorded as accepted residuals, so no carry
    chain continues.
  - No file they cite is edited.
- **D92-09: The RCKEY-02 Carried list is pinned by a test, not fixed.**
  - The list: 9 rows, which are the 8 uncoded read-model KeyError sites from Phase 87 RESEARCH § 3 plus the D87-06
    wrong-typed values.
  - A named test lists the known rows. It fails if a row is fixed (so the list must then be updated deliberately) or
    if a new uncoded site appears.
  - `demo5_read_model.py` is not changed for this item.
- **D92-10: Proof of disposition is a table plus a command check.**
  - One disposition table maps every AUD80 id and every finding id named in AUD80-1 to its fix (commit and named
    test) or its ruling (D92-nn here, a sitting record id, or D89-02).
  - A named command derives the id list from the audit frontmatter, compares it with the table rows, and must report
    nothing missing and nothing extra.
  - There is no new self-tested checker script.
- **D92-11: AUD80-4 and AUD80-5 are noted at the v8.0 close and nothing is edited.**
  - What is noted: Usability R91-W05 on a partial walk, CHECK91 changed after FROZEN1 (R91-E04), the Phase 88 agent
    picks (subst and `\\127.0.0.1` / `\\?\UNC` untested, T-88-78 and T-88-99), and the `requirements-contributed`
    metadata.
  - Each is listed in the v8.0 close rulings as noted and disclosed, following the v7.2 C8 pattern. No record or
    SUMMARY is edited or backfilled.
  - Phase 92 only lists them in its disposition table with destination "v8.0 close note".

### Verification
- **D92-12: Re-run only the touched shards, per D86-06.**
  - After the fixes, re-run only the governed shards whose files changed, at a frozen commit.
  - Classify against the FROZEN1 641da05b57 classification (FINDINGS 0, RULED 3).
  - The crash-matrix node must now pass. The demo0 reason-change and EMS-push reds (R91-E01/E02) stay RULED if
    their shards are touched.
  - No full six-shard suite.
  - Background launch, keep-awake and a 600 s silence budget follow the Phase 91 precedent.

### Ruling record
- **D92-13: The accepts in D92-05 and D92-08 are developer selections from this discussion.**
  - The planner writes one Phase 92 ruling record that quotes them verbatim from `92-DISCUSSION-LOG.md`, committed
    alone.
  - The D92-06 sitting gets its own record, also committed alone.

### Claude's Discretion
- Plan split and wave order. Suggested: (1) D92-01/02/04/09 code and tests; (2) D92-06 triage, then the ruling
  sitting, then the FIX plan; (3) D92-03 review; (4) D92-12 touched shards; (5) D92-10 table, then verify and close
  by hand.
- The exact shape of the RCKEY-02 pin test and the disposition-table command.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Scope source
- `.planning/v8.0-MILESTONE-AUDIT.md`: AUD80-1..6 in `needs_developer_ruling`, which is the authoritative id list.
- `.planning/ROADMAP.md` § Phase 92: the goal and the "fixed with a named test, carried, or accepted" bar.
- `.planning/v8.0-MILESTONE-START-RULINGS.md`: Q4 carries, Q5 fixture-only, Q7 suite, Q8 pace.
- `.planning/v7.2-CLOSE-RULINGS.md` § C5 (R7-IN and section-E carry) and § C8 (the "note, no backfill" pattern).

### Findings
- `.planning/phases/91-human-journey-checkpoint-end-suite/91-REVIEW.md`: CR91-WR-01/02, CR91-IN-01..05.
- `.planning/phases/91-human-journey-checkpoint-end-suite/91-REVIEW-CHECK91.md`: CR91C-*.
- `.planning/phases/91-human-journey-checkpoint-end-suite/91-REVIEW-CHECK91-R2.md`: CR91R-*.
- `.planning/phases/90-inspection-screens/90-REVIEW.md` and `90-REVIEW-GAPS2.md`: CR90-IN-01..04/07, CR90G2-IN-02.
- `.planning/phases/89-server-preparation-screens/89-REVIEW.md` and `89-REVIEW-GAPS.md`: CR89-IN-05/06/11,
  CR89G-IN-04.
- `.planning/phases/91-human-journey-checkpoint-end-suite/91-RUN-RULINGS.md`: R91-E01..E04.
- `.planning/phases/91-human-journey-checkpoint-end-suite/91-RUN-RECORD.md` and `91-CLASS-END.txt`: the FROZEN1
  classification baseline.
- `.planning/phases/87-*/` RESEARCH § 3 and VERIFICATION: the RCKEY-02 Carried list (9 rows) and D87-06.
- `.planning/phases/88-*/88-VERIFICATION.md`: G2I-03, D89-02, and the agent picks (T-88-78, T-88-99).

### Precedent
- `.planning/phases/86-end-suite-disposition-closure/86-CONTEXT.md`: D86-06 touched-shard re-run and R86-STOP-01.
- `.planning/phases/91-human-journey-checkpoint-end-suite/91-CONTEXT.md`: suite mechanics, keep-awake, and the
  `!` launch ban.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `_REFUSED_CATEGORIES` / `_has_control_or_format` (`demo6_console_records.py:250-255`): one set drives both
  approver checks, so D92-01 is a one-line change plus the tests.
- The planted-approval tests from CR90-IN-05 / D91-11 are the model for the surrogate test.
- `TRACKED_SRC_ENTRY_REACH` (`tests/test_run_service_crash_matrix.py:8866`, assertion at :8960): its message names
  the intended fix.
- The `test_<rule>_is_load_bearing` in-memory pattern: on-disk disarm legs are denied by the classifier.

### Established Patterns
- Use `./.venv/Scripts/python.exe` only. Lint only the edited files, and run the line-length regression gate.
- The suite pins module names: the crash matrix pins `run_service_*` lists, and output_regen byte-pins candidate
  test files. Check both before editing any pinned test file.
- Tracking (ROADMAP, STATE, REQUIREMENTS) is written by hand. The guard hook denies gsd-sdk state/roadmap/phase
  calls.
- The porcelain baseline is 266. Compare the full count after each plan.

### Integration Points
- `demo6_console_records.py` (approval checks), `demo6_console_server.py` (the 91-08 Origin change),
  `tests/test_run_service_crash_matrix.py`, the demo6 console test files, and a new or extended read-model test for
  the RCKEY-02 pin.

</code_context>

<specifics>
## Specific Ideas

- The surrogate test must reach the Authorization page through the planted record path, because a typed name
  cannot carry a surrogate.
- The crash-pin update supersedes the R91-E03 accept for that node. State this in the disposition table.

</specifics>

<deferred>
## Deferred Ideas

- The v8.0 milestone close itself (close rulings including the AUD80-4/5 notes, archive, tag) comes after Phase 92.
- Any successor end-suite checker for the next milestone (D92-05) is not built here.

</deferred>

---

*Phase: 92-address-tech-debt-v8-0-carried-findings*
*Context gathered: 2026-12-19*
