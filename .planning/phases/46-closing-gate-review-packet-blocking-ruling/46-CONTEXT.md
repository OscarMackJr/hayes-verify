# Phase 46: Closing Gate -- Review Packet & Blocking Ruling - Context

**Gathered:** 2026-11-01
**Status:** Ready for planning

<domain>
## Phase Boundary

This phase is the v6.0 closing gate (start ruling Q6, SGATE-01, SGATE-02). The developer, not an
agent, reviews the run service as built and decides what comes next. The phase delivers:
- **The review packet.** It is agent-prepared, labelled as such, and holds no ruling. It shows the
  service as built, every measured figure with its source record or command, the forks ruled in each
  phase (40-45), and the debt carried.
- **A blocking `checkpoint:human-verify`.** Its items are asked only through the orchestrator's own
  AskUserQuestion. The developer's verbatim answers go into a record that is committed alone. The
  checkpoint is never auto-approvable, whatever `workflow.auto_advance` says, and it is never satisfied
  by agent-authored text. Until it is performed, the correct record is that it has not been performed.
- **Tests that bind both.**
  - SC1: the packet test fails on a planted ruling and on a planted unmeasured figure.
  - SC2: the gate test fails while the checkpoint is unperformed, and passes only on a verbatim relayed
    developer answer.
  - SC3: the CLAUDE.md and transport-allowlist pins.

**Under CLAUDE.md § Scope (unamended for v6.0, start ruling Q2):**
- no run is prepared or started;
- nothing is appended to CLAUDE.md;
- the transport allowlist is unchanged;
- no answer is recorded as starting a run.

**Not part of this phase:** acting on any answer. A run request, the Scope amendment, DEMO-5 and debt
fixes all belong to a later milestone's opening.

</domain>

<decisions>
## Implementation Decisions

On 2026-11-01 the developer selected D46-01..D46-13 at the orchestrator's own AskUserQuestion in the main
session. Every selection was the option marked "(Recommended)", which was the orchestrator's
recommendation; selecting it is the developer's ruling. No free-text notes were given. The verbatim
questions and options are in `46-DISCUSSION-LOG.md`. The rationale lines below paraphrase the options
and are not the developer's words.

### The gate's decision items
- **D46-01 The core item is a multi-select of next steps.** The options are:
  - "request a new run authorization in a later milestone";
  - "take up the Scope amendment in a later milestone";
  - "open DEMO-5 next";
  - "fix carried debt first";
  - "None now -- close v6.0 only".

  Each selection is recorded verbatim. None of them starts, prepares or appends anything in v6.0.
- **D46-02 A separate acceptance item for the service as built.** The options are:
  - "Accept as built";
  - "Accept with the carried debt stated";
  - "Do not accept", with free text why;
  - "Not ruling now".

  A non-acceptance is recorded and spawns no gap plan in v6.0, as D38-15 did.
- **D46-03 Intent only; no run particulars.** The gate does not collect a target, SHA, owner approval or
  scope. Those belong to the next milestone's opening under CLAUDE.md § Scope. This keeps SGATE-02's
  "no answer starts a run" true by construction.
- **D46-04 The phase closes honestly, with unruled items carried.** As D27-02, D27-03 and D38-15: once the
  gate is reached and every answer is recorded verbatim, Phase 46 and v6.0 may close. An item answered
  "Not ruling now" stays NOT YET RULED and carries forward.

### Carried debt at the gate
- **D46-05 Only unruled fail-open and measurement-caveat items are asked one by one.** The options for each
  item are: let stand, fix in the next milestone, or "Not ruling now".
  - The researcher builds the exact list from the Phase 40-45 records: review files, rulings, threat rows
    marked accept, and VERIFICATION carried-debt sections.
  - Candidates from Phase 45 are CR45-W2 (the package file left beside a FAILED record, T-45-31 and
    T-45-61) and T-45-62 (a non-GET retained response still verifies). Similar unruled items from
    Phases 40-44 are added.
  - All other debt is listed in the packet under one overall "debt as listed" question.
  - A ruling covers only what its question named.
- **D46-06 Ruled items are cited, not re-asked.** For example, R45-07 (CR45R3-W1 carried) and R45-08 (the
  SHARD-05 dirty-tree disclosure accepted). The packet quotes each such ruling with its commit. The
  developer may reopen one only with free text on the overall debt question. (The orchestrator
  reconciled the overlap between D46-05 and D46-06 this way, and the developer accepted it with
  "Next area".)
- **D46-07 Debt is quoted from its source, with no assessment.** As D38-16: each item is quoted from its
  source record (review file, ruling or threat row) with its commit and file:line. The agent adds no
  severity judgement and no recommendation.

### CLAUDE.md swap versus SC3
- **D46-08 SC3 is checked over committed trees.** The check is `git diff --quiet ba327723bc HEAD --
  CLAUDE.md`, where `ba327723bc` is the v6.0 opening commit that recorded start rulings Q1-Q8.
  - The developer's prepared swap is applied in the working tree but uncommitted, and the packet discloses
    it. It removes the "Never re-open a genuinely-performed checkpoint" entry, taking the file from 9477
    to 8091 bytes and its sha256 from `615e609a…` to `0555b210…`. The matching `CLAUDE_PREFIX_*` re-pin in
    `tests/demo3_run_request_draft.py` is also uncommitted.
  - The developer commits the swap themselves after the v6.0 gate, at the next milestone's opening.
  - No agent edits, stages, commits or reverts CLAUDE.md or that re-pin in this phase.
- **D46-09 The packet quotes the committed copy.** CLAUDE.md is quoted from `git show HEAD:CLAUDE.md`. The
  packet notes that the swap touches only the removed entry, not § Scope or the threat-model rule.

### Packet shape and run mode
- **D46-10 Every figure cites a record.**
  - Each number in the packet sits in a structured line that names its source: a record file plus commit,
    or a command.
  - The SC1 test re-reads each source and fails on any number it cannot trace, or on one that differs.
  - The no-ruling check reuses the existing sweeps (`AUTHORIZING_TERMS`, `AGENT_CONCLUSION_PATTERN`,
    `PREFERENCE_RE` and the bare-word sweep).
  - Each part of the test has a planted-violation leg that is disarmed and restored in memory.
- **D46-11 The packet shows the service as built.** It covers:
  - the `-m` command and its 8 flags;
  - the request, manifest and terminal schemas;
  - the lifecycle states;
  - the refusal, terminal and finding codes, with their counts;
  - the retained-replay path;
  - for each success criterion of Phases 41-45, the test names that prove it.

  All of it is quoted or derived by code.
- **D46-12 The phase runs unattended up to the gate** (as D38-17, carried from D34-21, D36-17 and D37-17).
  - It stops only at:
    - the blocking checkpoint itself;
    - any forced change to an existing assertion;
    - any edit to a pinned or certified file;
    - any Critical review finding, which is gap-closed before close.
  - Before asking the developer anything, the gate tests are rehearsed over in-memory answered records:
    all accept, all decline, partial, and an Other with free text.
  - Code review and fix rounds finish before the gate's freeze commit.
- **D46-13 No new full suite; Phase 45's SHARD-05 record stands.**
  - Phase 46 adds only packet and gate files and their tests, verified by targeted runs. Every run-service
    file and every `tests/test_demo0_*.py` stays in the phase gate.
  - The packet cites `.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json` at `34b8330f96` and states that
    the gate files postdate it.

### Claude's Discretion
- File names and layout of the packet, the checkpoint record and the gate tests. Follow the Phase 38
  precedent (`38-REVIEW-PACKET.md`, `38-CHECKPOINT-RUN-REQUEST-GATE.md`, `tests/demo3_run_request_gate.py`,
  `tests/demo3_run_request_packet.py`) unless research finds a reason not to.
- The exact wording of each question and option. It must pass the phase's own sweeps before it is pinned
  (gate-plan trap 1).
- The plan breakdown and its waves. Plans run serially, one pytest process at a time.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and requirements
- `.planning/ROADMAP.md` § Phase 46: the goal and the three success criteria.
- `.planning/REQUIREMENTS.md`: SGATE-01 and SGATE-02 (about :128-136).
- `.planning/v6.0-MILESTONE-START-RULINGS.md`: Q2 (fixture-only, no append), Q6 (end at a blocking gate)
  and the "Scope as read by the orchestrator" paragraph (:140-147). The opening commit is `ba327723bc`.
- `CLAUDE.md` (the committed copy, `git show HEAD:CLAUDE.md`): § Threat models, § Human checkpoints and
  § Scope.

### Precedent gate (Phase 38, GATE-02)
- `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-CONTEXT.md`: D38-13..D38-17.
- `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-REVIEW-PACKET.md` and
  `38-CHECKPOINT-RUN-REQUEST-GATE.md`: the packet and record shapes.
- `tests/demo3_run_request_gate.py` and `tests/demo3_run_request_packet.py`: the gate and packet helpers
  and their sweeps.

### What the packet must cite
- Every `.planning/phases/4[0-5]-*/` CONTEXT, VERIFICATION, REVIEW*, RULINGS* and SECURITY file. These
  hold the forks ruled and the debt carried.
- `.planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-PLAN.md` and
  `45-RULINGS-EXECUTE.md`: R45-01..R45-08, plus the orchestrator record after re-review 2.
- `.planning/suite-runtime/SUITE-MEASURE-PHASE-45.json` and `SUITE-MEASURE-PHASE-40.json`: the measured
  shard figures.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `AUTHORIZING_TERMS`, `AGENT_CONCLUSION_PATTERN` and `PREFERENCE_RE`, and the gate and packet helpers in
  `tests/demo3_run_request_gate.py`, `tests/demo3_run_request_packet.py`, `tests/demo3_criteria_gate.py`
  and `tests/demo3_design_gate.py`: the no-ruling sweeps that SC1 reuses.
- The transport sha256 pin `test_the_transport_is_byte_unchanged`
  (`tests/test_run_service_retained_gates.py`) and `TRANSPORT_SHA256` (`tests/test_demo3_run_request_endpoints.py`):
  the SC3 allowlist pin.

### Established Patterns
- Gate-plan traps (memory, Phases 38 and 39):
  - pinned gate text can trip the phase's own sweeps;
  - a verify step that compares disk against HEAD fails between writing the answers and the record
    commit, so order it: write the answers, then commit the record, then verify;
  - answered forms must be validated in memory before the developer is asked;
  - review and fix rounds finish before the freeze commit;
  - gate tests are rehearsed over in-memory answered records.
- Relayed checkpoint rulings trip the poisoning heuristic. Adjudicate from the orchestrator's own
  AskUserQuestion result, and never discard the ruling.

### Integration Points
- The checkpoint record is committed alone.
- Tracking (ROADMAP, STATE, REQUIREMENTS) is written by hand, with no `state.*` or `roadmap.*` helper.

</code_context>

<specifics>
## Specific Ideas

- The packet's debt section separates ruled items, which are cited (R45-07, R45-08 and any earlier ruled
  dispositions), from unruled fail-open items, which are asked one by one, and from the rest, which is
  listed under one overall question.
- The packet discloses three things. Each is quoted from its record, not assessed:
  - The working-tree CLAUDE.md swap and its re-pin (D46-08).
  - That the Phase 45 corpus is the Phase 30 synthetic one (R45-03).
  - The dirty-tree condition of the SHARD-05 run (R45-08).

</specifics>

<deferred>
## Deferred Ideas

- Committing the developer's CLAUDE.md swap and the `tests/demo3_run_request_draft.py` re-pin. This is the
  developer's act, at the next milestone's opening (D46-08).
- Acting on any gate answer: a run authorization request, the Scope amendment, DEMO-5, or debt fixes.
  Each belongs to a later milestone.

</deferred>

---

*Phase: 46-closing-gate-review-packet-blocking-ruling*
*Context gathered: 2026-11-01*
