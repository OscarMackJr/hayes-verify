# Phase 91 run-time rulings

The orchestrator asked these questions on 2026-12-18 in the main session, through its own AskUserQuestion call
(multiSelect false, one red per question), after pass 1 at FROZEN1 641da05b57f6fc36da60c5c73034fabc717e0fa2 ended and
CHECK91 `--classify` printed `FINDINGS 3` ($SR/91-06-class-1.txt). No subagent asked, relayed or answered them. Each
question and its option labels and descriptions are copied verbatim as asked, and each selection is copied verbatim as
the tool returned it. A ruling closes only the red it names.

## R91-E01 -- D86-04 pass-1 red

**Node:** tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected

**Question as asked:** R91-E01 (D86-04 pass-1 red, finding 1 of 3). FINDING line: "tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected R66-C02 FAILED, reason changed: class 'AssertionError' sha256 41f4c64b0db4 vs registered 'AssertionError' d301f692e2fa [P91.reason_changed]". In the v7.2 baseline 86-WREG-END.txt this node is FAILED, and it is registered red R66-C02. In v7.2 the stale provenance fields were ['ems_commit', ..., 'IES_MODIFIED'] (3 more items); now they are ['ems_commit', ..., 'PUSHES'] (4 more items). This is the known DEMO-0 class: provenance reads the live EMS HEAD, which moved again with the 2026-12-16 push. How do you rule this red? (I lean towards Accept: same test, same assertion, same cause; only the count of stale fields changed. A fix would mean re-pinning DEMO-0 provenance, which is outside v8.0.)

**Options offered, in order:**
- "Accept" -- "The red stands; it is recorded as accepted by ruling in the run record and the classification is re-run with the committed rulings."
- "Fix" -- "A gap plan fixes it with a RED-first test; with no pass 2 only the shards holding the touched files re-run at a new frozen commit (D86-06, D91-15); before a pass 2 the fix lands before the pass-2 freeze (D86-05). If the fix changes a src/hayes_verify/demo6_console*.py file, the changed part is re-walked by you before the re-run (D91-09, D91-16)."

**Selection (verbatim):** "Accept"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R91-E02 -- D86-04 pass-1 red

**Node:** tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value

**Question as asked:** R91-E02 (D86-04 pass-1 red, finding 2 of 3). FINDING line: "tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value R66-C03 FAILED, reason changed: class 'AssertionError' sha256 41f4c64b0db4 vs registered 'AssertionError' d301f692e2fa [P91.reason_changed]". In the v7.2 baseline 86-WREG-END.txt this node is FAILED, and it is registered red R66-C03. Same cause as R91-E01: `_provenance_mismatches(_committed_summary())` now returns 4 stale fields, ending 'PUSHES', against 3 in v7.2, because DEMO-0 provenance reads the live EMS HEAD. How do you rule this red? (I lean towards Accept, for the same reasons as R91-E01.)

**Options offered, in order:**
- "Accept" -- "The red stands; it is recorded as accepted by ruling in the run record and the classification is re-run with the committed rulings."
- "Fix" -- "A gap plan fixes it with a RED-first test; with no pass 2 only the shards holding the touched files re-run at a new frozen commit (D86-06, D91-15); before a pass 2 the fix lands before the pass-2 freeze (D86-05). If the fix changes a src/hayes_verify/demo6_console*.py file, the changed part is re-walked by you before the re-run (D91-09, D91-16)."

**Selection (verbatim):** "Accept"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R91-E03 -- D86-04 pass-1 red

**Node:** tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals

**Question as asked:** R91-E03 (D86-04 pass-1 red, finding 3 of 3). FINDING line: "tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals FAILED, red in no list [P91.red_unregistered]". In the v7.2 baseline 86-WREG-END.txt this node is PASSED. Failure: "AssertionError: ('update TRACKED_SRC_ENTRY_REACH deliberately', [('hayes_verify/demo6_console.py', '<module>', 'import', 'from hayes_verify import run_service_entry as entry')])". The pin TRACKED_SRC_ENTRY_REACH (tests/test_run_service_crash_matrix.py:8866) is the empty tuple. The import came in with 88-02 (8a233fc8b7, 2026-12-16, console workspace), so this is a real regression since v7.2 that no v8.0 verify set ran. How do you rule this red? (I lean towards Fix. If the import is intended by the 88-02 design, the smallest fix is a test-only gap plan that adds that one entry to TRACKED_SRC_ENTRY_REACH deliberately; no console src changes, so no re-walk, and only shard 4 re-runs. If you'd rather drop the import from the console instead, choose Fix and say so in the notes; that path changes console src and needs a re-walk.)

**Options offered, in order:**
- "Accept" -- "The red stands; it is recorded as accepted by ruling in the run record and the classification is re-run with the committed rulings."
- "Fix" -- "A gap plan fixes it with a RED-first test; with no pass 2 only the shards holding the touched files re-run at a new frozen commit (D86-06, D91-15); before a pass 2 the fix lands before the pass-2 freeze (D86-05). If the fix changes a src/hayes_verify/demo6_console*.py file, the changed part is re-walked by you before the re-run (D91-09, D91-16)."

**Selection (verbatim):** "Accept"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
