# Phase 64 -- Planning Rulings

**Recorded:** 2026-11-24, during `/gsd-plan-phase 64`, after the phase researcher returned (64-RESEARCH.md) and
before the planner was spawned.

**How asked.** Four questions in one `AskUserQuestion` call. The orchestrator asked all of them itself in the main
session. No subagent relayed any of them. The option marked "(Recommended)" was the orchestrator's recommendation, and
selecting it is the developer's ruling. R64-01..04 were asked because 64-RESEARCH.md § "Five findings that need a
developer question before planning closes" found that they decide what the per-file WOUT-01 rulings can offer. They
are not WOUT-01 per-file rulings; those are still asked at the phase's blocking checkpoint.

**Earlier in the same run (not rulings on the phase's substance).** At the start of `/gsd-plan-phase 64` the developer
chose "Research first (Recommended)" and, for delegation, "Ask at each choice (Recommended)". No delegation is standing
for this run.

**Pre-check by the orchestrator before asking.** The R63-02 list was re-extracted by the 63-04-PLAN.md § extraction
rule: 98 lines, 10586 bytes, sha256 `69647bf179bd5967c5565e4bd1384379ec8dfd47ee2244f2be4d202700eefdf4`, 13 files
(command 3, crash_matrix 53, duplicate 1, entry 7, entry_sources 4, ledger 1, replay 3, resume 7, retained_entry 2,
retained_gaps 5, retained_gaps_two 1, retained_recovery 3, retained_seal 8). `PACKAGE_GOLDEN_PATH` at
`tests/test_run_service_entry.py:56` names `docs/demo3/FIXTURE_RUN_PACKAGE.json`; the D10.content / D10.commit legs
are present in `63-DISPATCH-CHECK.py.txt`.

**Relation to earlier records.** R64-04 narrows R63-03's "any other change to that file is a stop" for the constant
lines of `tests/test_run_service_command.py` only, and only under a WOUT-01 Accept for that file. Nothing else in
Q0-Q13, D62-01..05, D63-01..05, R62-01..03, R63-01..04 or D64-01..14 changes.

---

## R64-01 -- Where the run-service package golden lives

**Question as asked (verbatim):** "R64-01: The run service's package golden is docs/demo3/FIXTURE_RUN_PACKAGE.json, which is also the DEMO-3 golden. Its producer is byte-pinned and resolves v1, and test_demo3_debt_pins / test_demo3_run_request pin it. Overwriting it would turn DEMO-3 tests red for good. Where should the 2.0.3 run-service package golden live?"

**Options offered, in order:**

- `New ems_v2 golden (Recommended)` -- "Add docs/ems_v2/ems_v2_run_service_package_golden.json (an admitted new path) and offer, at the WOUT-01 checkpoint, a one-line re-point of PACKAGE_GOLDEN_PATH (test_run_service_entry.py:56). The DEMO-3 golden stays byte-unchanged. The re-point is ruled with the entry module's file."
- `Overwrite DEMO-3 golden` -- "Offer the overwrite of docs/demo3/FIXTURE_RUN_PACKAGE.json at the checkpoint, and carry the resulting DEMO-3 reds (debt pin, run-request digest, fresh-run reproduction)."
- `Keep old golden` -- "Do not change the package golden. Its dependent reds (entry, replay, the 7 resume nodes, retained_gaps) stay carried, along with the terminal golden it is coupled to."

**Option selected (verbatim):** "New ems_v2 golden (Recommended)"

## R64-02 -- The six STOP nodes and the one green-to-red node

**Question as asked (verbatim):** "R64-02: Even with every constant updated, 6 carried nodes still need test-logic changes, which D64-01 makes a STOP: the entry clean-run test (:577-580), the 4 entry_sources masked-source params, and the replay detail_changed plant. Also, accepting the golden turns one green test red: test_verify_over_unbound_applicability_records_still_seals_failed (R48-01), which only passes now because the v1 golden never matched. How should the plans handle these 7?"

**Options offered, in order:**

- `Ask per node at checkpoint (Recommended)` -- "Each of the 7 gets its own question at the checkpoint, with the measured outcome: Rewrite (a separate test-logic ruling, with the rewrite shown in the packet), Keep red (carried and named), or Stop. No logic is changed before that ruling."
- `Keep all 7 red, carried` -- "No test-logic changes in Phase 64. The 7 are carried red, named in the record and in the milestone audit."
- `Rewrite all 7 now` -- "Plan the logic rewrites as ruled work now. The rewrites are still shown in the packet before any bytes are written."

**Option selected (verbatim):** "Ask per node at checkpoint (Recommended)"

## R64-03 -- The two closed-packet nodes (R63-04 node, P1)

**Question as asked (verbatim):** "R64-03: The R63-04 node and P1 (tests/test_v62_closing_packet.py) compare the closed packet 55-REVIEW-PACKET.md (run_service_entry.py@25030a9006) with a render from HEAD (@970ce0fdc8). There is no constant to change, so 'Accept' would mean editing the closed packet (forbidden by D64-10) or changing the renderer's logic. Which options should their checkpoint question offer?"

**Options offered, in order:**

- `Keep old / Stop only (Recommended)` -- "The packet shows the before/after. The question offers only Keep old (carried red, named) or Stop. Accept is not offered, because neither route to it is permitted."
- `Also offer a logic fix` -- "Also offer a renderer/test change, e.g. pinning the render to the packet's commit. It is shown in the packet and ruled as a test-logic change."

**Option selected (verbatim):** "Keep old / Stop only (Recommended)"

## R64-04 -- `tests/test_run_service_command.py` and the R63-03 exception

**Question as asked (verbatim):** "R64-04: The R63-03 exception says any other change to tests/test_run_service_command.py is a stop, and 63-DISPATCH-CHECK leg D10 enforces that (content: only the one R63-03 line; commit: only the records-install commit). Its 3 carried nodes need 5 constant sites changed. If a WOUT-01 ruling accepts that file, does the ruling supersede R63-03's stop for those constant lines only, with D10 revised to cite it?"

**Options offered, in order:**

- `Yes, constants only (Recommended)` -- "A WOUT-01 Accept on test_run_service_command.py admits exactly its constant lines and one apply commit. The Phase 64 dispatch check revises D10 to admit them, citing the ruling. Any other change to the file is still a stop."
- `No, R63-03 stands` -- "The file stays as it is. Its 3 nodes are carried red, and its question offers only Keep old or Stop."

**Option selected (verbatim):** "Yes, constants only (Recommended)"

---

## Not asked -- agent pick (marked)

**R64-05 -- regeneration script location. AGENT PICK, not a developer ruling.** 64-CONTEXT.md "Claude's Discretion"
leaves the script's location to the planner when a path admitted by the v6.5 new-path rule fits. One does:
`tests/test_ems_v2_<name>.py` (admitted by `NEW_GLOBS`, `63-DISPATCH-CHECK.py.txt:123-128`). It holds the generator
functions, the D64-03 determinism tests and a `main()` that writes only the paths named on its command line. It needs
one R62-01-form shard-3 row in `tests/suite_shards.json`, and that row goes through the D64-09 ruling like any other
shard change. A `src/hayes_verify/ems_v2_*.py` location was rejected because it moves the demo1a module-scope figures
and crash-matrix sweeps (64-RESEARCH.md § R64-05). If the planner finds the admitted path does not fit, it goes to the
developer.

---

## R64-06 -- Reading of a 'Rewrite' selection under R64-02

**Asked:** 2026-11-24, during `/gsd-plan-phase 64`, after the planner returned and while the plan-checker ran, in a separate `AskUserQuestion` call by the orchestrator in the main session. No subagent relayed it. It settles a reading the planner flagged, not a new decision on substance.

**Question as asked (verbatim):** "R64-02 follow-up. You ruled that each of the 7 logic nodes gets its own question at the checkpoint: Rewrite / Keep red / Stop. The planner has read your later 'Rewrite' answer for a node as the separate test-logic ruling (D64-01) for exactly the rewrite shown in that node's packet section, with the rewrite's diff sha256 quoted in the option. Is a 'Rewrite' selection enough on its own, or should a separate confirmation question follow it?"

**Options offered, in order:**

- `Rewrite selection suffices (Recommended)` -- "Selecting Rewrite, with the diff sha256 quoted in the option, is the test-logic ruling for exactly that diff. Any later change to the rewrite is a new question."
- `Separate confirmation` -- "After 'Rewrite' is selected, a second question shows the full rewrite and asks Apply / Keep red / Stop before any bytes are written."

**Option selected (verbatim):** "Rewrite selection suffices (Recommended)"

---

## R64-07 -- Question form for D64-14 per-test full-run rulings

**Asked:** 2026-11-24, during `/gsd-plan-phase 64`, after plan-checker iteration 2 flagged the form as a planner reading of locked D64-14 (warning W-D). Asked by the orchestrator in the main session in its own `AskUserQuestion` call; no subagent relayed it.

**Question as asked (verbatim):** "D64-14 (full-run outcome changes) says 'one question per file listing its unaccounted nodes, a ruling per test'. AskUserQuestion allows at most 4 options per question. The plan asks a 1-node file as single-select (Accept the new outcome / Carry red, named / Stop). A file with 2 or more nodes becomes a multi-select with an Accept/Carry pair per node, at most 2 nodes per question. A file with more than 2 nodes is split into 'part i of m' questions, with the split stated. A ruling is recorded only where exactly one option of a node's pair is selected; anything else is asked again, and Stop goes through Other. Is this form acceptable?"

**Options offered, in order:**

- `Accept the pair form (Recommended)` -- "Use the form as planned, including the 'part i of m' split for files with more than 2 unaccounted nodes. Each split question names its file and part."
- `One single-select per node` -- "Ask each unaccounted node as its own single-select question (Accept / Carry red / Stop), grouped by file in batches of up to 4. Departs from 'one question per file' but avoids multi-select."
- `One per file, then per node` -- "First one question per file (Accept all its nodes / Carry all red / Rule each node / Stop). Only if 'Rule each node' is chosen, ask each of that file's nodes as a single-select."

**Option selected (verbatim):** "Accept the pair form (Recommended)"
