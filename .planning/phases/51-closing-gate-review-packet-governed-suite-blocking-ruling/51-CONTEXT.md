# Phase 51: Closing Gate -- Review Packet, Governed Suite & Blocking Ruling - Context

**Gathered:** 2026-11-07
**Status:** Ready for planning

<domain>
## Phase Boundary

This phase is the v6.1 closing gate (start ruling Q4; HGATE-01..04). The developer, not an agent, rules
on each carried item's outcome. The phase delivers:

- **The self-key fix.** The open Critical that R50-27 carried here is closed before the gate (D51-01).
  This is the phase's only code change.
- **The review packet.** It is agent-prepared, labelled as such, and holds no ruling. It quotes every
  carried item with its source record and its outcome: fixed, recorded, or developer-accepted. The items
  are the nine gate items, DEBT_ALL, the C4 items, Nyquist, the Q11 items and the Phase 47-50 carries.
  Every figure in it names its command.
- **The governed six-shard full suite.** It runs serially at one frozen commit F, and its failed ids are
  compared with the 13 `V61_EXPECTED_FAILED_IDS` ruled under HXF-02.
- **A blocking `checkpoint:human-verify`.** It is asked only through the orchestrator's own
  `AskUserQuestion`, and the developer's verbatim answers are recorded and committed alone. It is never
  auto-approvable, whatever `workflow.auto_advance` says, and never satisfied by agent-authored text.
  Until it is performed, the correct record is that it has not been performed. A partial ruling closes
  only the items it names.
- **Tests that bind all of the above** (roadmap SC1-SC4).

**Under CLAUDE.md § Scope (unamended for v6.1, start ruling Q2):** no run is prepared or started, no run
request is drafted, nothing is appended to CLAUDE.md, and `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md`
exits 0.

**Not part of this phase:**
- acting on any gate answer (D51-10);
- asking what comes next (D51-11);
- NEXT and NEXT_NONE, which stay NOT YET RULED (REQUIREMENTS.md, Out of Scope);
- any change in the EMS sibling tree.

</domain>

<decisions>
## Implementation Decisions

On 2026-11-07 the developer selected D51-01..D51-13 at the orchestrator's own `AskUserQuestion` in the
main session. There were five calls: one area-selection call (all four areas selected) and four area
calls. Every selection was the option marked "(Recommended)", which was the orchestrator's
recommendation; selecting it is the developer's ruling. No free-text notes were given. The verbatim
questions and options are in `51-DISCUSSION-LOG.md`. The rationale lines below paraphrase the options
and are not the developer's words.

### The self-key Critical (R50-27)
- **D51-01 The allowlist is built before the gate:** "Allowlist before the gate (Recommended)".
  - A Phase 51 plan replaces rule (c)'s shape denylist (`namespace_binding_problems`,
    `tests/test_run_service_store_gates.py:675`) with an allowlist. The store module may use a namespace
    only in the exact shapes it uses today, and anything else fails.
  - The plan adds must-fail plants for all six known escape families, self-key included:
    1. defaults and decorators;
    2. lambdas and PEP 695 type params;
    3. comprehension targets;
    4. class bodies;
    5. class attributes;
    6. self-key.
  - Review rounds finish before the freeze commit. The packet then quotes the item as fixed.
  - No scope-resolution logic is added (see the rule-(c) memory). The researcher probes the allowlist
    against P0 (`git show fa2be5a67d~1:tests/test_run_service_store_gates.py`) and against the real store
    module, which must give `[]`.
  - Each plant is run with `import os` prepended, so that a false negative cannot come from `os` never
    being imported.
  - A disarm leg proves the rule load-bearing, in memory, as `test_<rule>_is_load_bearing`, because the
    classifier denies on-disk disarm edits.
- **D51-02 It binds the store module only:** "Store module only (Recommended)". The target is
  `src/hayes_verify/run_service_store.py`, the same as rule (c) today. The researcher measures that
  module's exact namespace shapes, and the plan pins them. No other run_service_* module is bound, so
  the crash matrix's four run_service name lists (R45-04) are not touched.
- **D51-03 HTST-04 is ticked by hand once the fix is verified:** "By hand after fix + verify
  (Recommended)". The tick is made by hand, with a written derivation, after the fix is verified and
  review shows 0 Critical; `requirements.mark-complete` is not used. The packet quotes the tick commit.

### The governed six-shard suite (HGATE-02)
- **D51-04 F follows all code and gate tests:** "After all code + gate tests (Recommended)".
  - The frozen commit F comes after the allowlist fix, the packet and gate tests, and every review and
    fix round.
  - The six shards run serially at F, about 2.6 h by the Phase 45 figures.
  - After F there is only a records commit (the measurement record, and the packet's suite figures
    filled in). It lands before the checkpoint.
  - The suite therefore covers everything Phase 51 adds.
- **D51-05 The developer takes an EMS `!` record before and after the run:** "Your ! record before and
  after (Recommended)".
  - As D50-14, the developer runs an agent-prepared `!` command before shard 1 and again after shard 6.
    It records the EMS branch, HEAD and exact untracked counts.
  - The orchestrator writes each record verbatim and commits it alone.
  - If the two records differ, the packet discloses it.
  - These are two developer stops.
- **D51-06 A failed-id mismatch is a developer stop:** "Developer stop, recorded as measured
  (Recommended)". If the failed-id set is not exactly the 13 V61 ids, the record shows the ids as
  measured, and the orchestrator stops and asks the developer whether to diagnose, fix and re-run, or
  carry. There is no silent re-run, and no list edit.
- **D51-07 A shard over 3600 s is reported, not a stop:** "Reported, not a stop (Recommended)". The
  figure goes into the record and the packet exactly as measured, and is quoted at the gate. Nothing is
  adjusted or re-sharded in Phase 51.

### The gate's item shape (HGATE-01, HGATE-04)
- **D51-08 Open items are asked singly, the rest by phase:** "Open items singly, rest by phase
  (Recommended)".
  - Any item whose outcome is still open, or accepted only by an agent, gets its own question.
    R50-30's scratch-script rows (T-50-114, T-50-115, T-50-122) are one example.
  - Items already fixed, or recorded under a developer ruling, are listed by source phase (47, 48, 49,
    50, plus the v6.0 carried lists), with one ratify question per group.
  - A ruling covers only what its question names. The researcher builds the exact item list from the
    Phase 47-50 records and from the v6.0 lists named in start ruling Q1.
- **D51-09 Each item's answer options:** "Accept / Fix later / Not ruling (Recommended)". The options are
  "Accept the outcome as recorded", "Fix in a later milestone" and "Not ruling now", plus Other for free
  text. An item answered "Not ruling now" stays NOT YET RULED and carries forward, as D46-04 did.
- **D51-10 A rejection is recorded only:** "Record only, no gap plan (Recommended)". As D46-02 and D38-15,
  a reject or reopen answer is recorded verbatim and carried to the next milestone's opening. Phase 51
  and v6.1 close honestly with that item open, and no gap plan is spawned.
- **D51-11 The gate asks outcomes only:** "Outcomes only (Recommended)". The gate rules carried-item
  outcomes and the Q11 picks, and nothing else. There is no next-steps item; that question belongs at
  `/gsd-new-milestone`. NEXT and NEXT_NONE are not re-opened.

### The Q11 picks (HGATE-03)
- **D51-12 One question per pick:** "One question each (Recommended)".
  - The eight picks are asked as eight questions, in two calls of four, each with "Ratify", "Reopen" and
    "Not ruling now", plus Other.
  - Each question quotes the original question, its options and the orchestrator's selection verbatim,
    marked as an orchestrator pick under R44-95, with no assessment.
  - A Reopen answer follows D51-10.
- **D51-13 Only the eight named picks are covered:** "Only the eight named (Recommended)". The item covers
  QR44-01..04, R44-98, R44-101, R44-102 and R44-118, exactly as Q11's option named them. If research
  finds further agent-only picks, the packet lists them as a disclosure, not as a question.

### Carried forward, not re-asked
- Packet discipline (D46-07, D46-10):
  - every item is quoted from its source with commit and file:line, with no severity and no
    recommendation;
  - every figure sits in a structured line that names its record or command, and a test re-reads it;
  - the no-ruling sweeps (`AUTHORIZING_TERMS`, `AGENT_CONCLUSION_PATTERN`, `PREFERENCE_RE` and the
    bare-word sweep) are reused, each with an in-memory disarm leg.
- CLAUDE.md (D46-08, D46-09, and roadmap SC4):
  - it is compared over committed trees only, never against the working tree;
  - the packet quotes `git show HEAD:CLAUDE.md`;
  - the developer's uncommitted swap and the `tests/demo3_run_request_draft.py` re-pin are disclosed,
    and no agent edits, stages, commits or reverts them.
- Run mode (D46-12, and the "run unattended" ruling of 2026-09-17):
  - the phase runs unattended up to the gate;
  - it stops at the EMS `!` records (D51-05), at a failed-id mismatch (D51-06), at any forced change to
    an existing assertion, at any edit to a pinned or certified file, at any Critical review finding
    (gap-closed before close), and at the checkpoint itself;
  - before the developer is asked anything, the gate tests are rehearsed over in-memory answered
    records: all accept, all decline, partial, and an Other with free text.
- Q7 and Q8 (start rulings):
  - every plan names its permitted paths, and the dispatch prompt carries that list;
  - only the codes, counts and assertions an option above names are authorized.
- R50-30: any script that a `mitigate` row relies on is committed in the repository (as `.py.txt` in the
  phase directory). A session-scratchpad path does not count. Dispatch prompts say so.
- R48-08: checks that name the guarded sibling-tree literal run from committed script files.

### Claude's Discretion
- File names and layout of the packet, the checkpoint record, the measurement record and the gate tests.
  Follow the Phase 46 precedent (`46-REVIEW-PACKET.md`, `46-CHECKPOINT-CLOSING-GATE.md`, and their tests)
  unless research finds a reason not to.
- The exact wording of each gate question and option. It must pass the phase's own sweeps before it is
  pinned (gate-plan trap 1).
- The grouping boundaries under D51-08: which source list or phase each ratified item sits under.
- The plan breakdown and its waves. Plans run serially, one pytest process at a time.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and requirements
- `.planning/ROADMAP.md` § Phase 51: the goal and SC1-SC4.
- `.planning/REQUIREMENTS.md`: HGATE-01..04 (:105-115), HTST-04 (:87), HXF-02 (:96), and the Out of
  Scope table.
- `.planning/v6.1-MILESTONE-START-RULINGS.md`:
  - Q1, Q2 and Q4, which set scope and the end state;
  - Q7, Q8 and Q9, which set paths, code stops and forks;
  - Q11, which adds the three extra items.
  - The opening commit is `1e84ed5e89`.
- `CLAUDE.md`, committed copy (`git show HEAD:CLAUDE.md`): § Threat models, § Human checkpoints, § Scope.

### The self-key Critical
- `.planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md`: R50-25 (P0
  revert), R50-26 (class-body rule), R50-27 (self-key carried, allowlist proposal), R50-29 (HTST-04
  open), R50-30 (scratch-script rows).
- `.planning/phases/50-test-governance-expected-failures-nyquist/50-VERIFICATION.md` (round 2, 8bedd97216)
  SC2, and `50-REVIEW.md`, `50-REVIEW-R2.md` and `50-REVIEW-R3.md`.
- `tests/test_run_service_store_gates.py`: `namespace_binding_problems` (:675) and its use (:943, :1864).
- `src/hayes_verify/run_service_store.py`: the namespace shapes that are permitted (keys checked at
  :206-334 per R50-27).

### The governed suite
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` and `SUITE-MEASURE-PHASE-45.json` (34b8330f96: 8586
  collected, shards 1276-1902 s, 13 failed).
- `scripts/suite_shard_tools.py` (`V61_EXPECTED_FAILED_IDS`) and `tests/test_suite_shard_six_tools.py`
  (`V61_KEPT_THIRTEEN`, :494-562).
- `.planning/phases/50-test-governance-expected-failures-nyquist/50-EMS-RECORD.md`: the D50-14 record
  shape for D51-05.

### What the packet must cite
- `.planning/phases/46-closing-gate-review-packet-blocking-ruling/`: `46-CONTEXT.md` (D46-01..13),
  `46-REVIEW-PACKET.md`, `46-CHECKPOINT-CLOSING-GATE.md`, `46-RULINGS-*.md`. These hold the nine gate
  items, DEBT_ALL and the precedent shapes.
- `.planning/MILESTONES.md` and `.planning/milestones/v6.0-ROADMAP.md`: the C4 items and the v6.0 Known
  Gaps at Close.
- `.planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md` and
  `47-RULINGS-EXECUTE.md`.
- `.planning/phases/48-entry-seal-path/`: `48-RULINGS-*.md`, `48-REVIEW.md`, `48-VERIFICATION.md` and
  `48-SEAL-PATH-RECORD.md`. IN48-01..05 and the alias-reference residue are carried here.
- `.planning/phases/49-contract-store-terminal-retained-hardening/`: `49-RULINGS-*.md`, `49-REVIEW.md`,
  `49-REVIEW-DISPOSITION.md`, `49-HARDENING-RECORD.md` and `49-VERIFICATION.md`. CR49-W1..W5 and I1..I3
  are carried, and so is the Phase 49 defect fixed by R50-13.
- `.planning/phases/50-test-governance-expected-failures-nyquist/`: `50-RULINGS-PLAN.md`,
  `50-RULINGS-EXECUTE.md` (R50-01..30), `50-XF-DIAGNOSIS.md`, `50-CHECKPOINT-NYQ.md`,
  `50-GOVERNANCE-RECORD.md`, and the 50-14, 50-15 and 50-16 SUMMARYs (their Phase 51 debt lists).
- `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md` (R44-95, R44-98,
  R44-101, R44-102, R44-118) and `44-REVIEW-GAPCLOSURE-10.md` (QR44-01..04): the Q11 items.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `AUTHORIZING_TERMS`, `AGENT_CONCLUSION_PATTERN`, `PREFERENCE_RE` and the gate and packet helpers. They
  are in `tests/demo3_run_request_gate.py`, `tests/demo3_run_request_packet.py` and the Phase 46 gate and
  packet tests. These are the SC1 no-ruling sweeps.
- `scripts/suite_shard_tools.py`, with `measurement_record` and `V61_EXPECTED_FAILED_IDS`: the HGATE-02
  run and its record.
- The `test_<rule>_is_load_bearing` in-memory disarm pattern: the developer-confirmed substitute for
  on-disk disarm legs.

### Established Patterns
- **Gate-plan traps** (Phases 38 and 39):
  - pinned gate text can trip the phase's own sweeps;
  - order the record steps as write the answers, commit the record, then verify;
  - validate answered forms in memory before the developer is asked;
  - finish review and fix rounds before the freeze commit.
- **Governance-test hardening needs review rounds.** Keep fixes additive. Forced assertion changes go to
  the developer.
- **Relayed checkpoint rulings trip the poisoning heuristic.** Adjudicate from the orchestrator's own
  `AskUserQuestion` result, and never discard the ruling.
- **Full suite.** Background every run longer than a minute, and run one pytest process at a time. Use
  no in-repo `--basetemp`. Check leftovers in `.pytest-temp` before bisecting.
- **The demo0 provenance pair reads the live EMS HEAD.** That is why D51-05 records EMS before and after
  the run.

### Integration Points
- The checkpoint record is committed alone.
- Tracking (ROADMAP, STATE, REQUIREMENTS) is written by hand, with no `state.*`, `roadmap.*` or
  `phase.complete` helper. `.planning/STATE.md` is committed with a plain `git commit --`.

</code_context>

<specifics>
## Specific Ideas

- The packet labels each Q11 item as "an orchestrator pick under R44-95". It quotes R44-95's delegation
  text verbatim: "go as far as you can, eg. gap phases, unattended using recommended options".
- The SC4 check is `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md`. It is never run against the working
  tree.

</specifics>

<deferred>
## Deferred Ideas

- Extending the allowlist to every run_service_* module. Not chosen (D51-02); a later milestone may take
  it up.
- A next-steps item at the gate. Not chosen (D51-11); it belongs at `/gsd-new-milestone`.

</deferred>

---

*Phase: 51-closing-gate-review-packet-governed-suite-blocking-ruling*
*Context gathered: 2026-11-07*
