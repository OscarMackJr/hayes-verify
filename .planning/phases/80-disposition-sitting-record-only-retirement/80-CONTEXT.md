# Phase 80: Disposition Sitting & Record-Only Retirement - Context

**Gathered:** 2026-12-09
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 80 delivers three things:

- **The debt record.** One record retires the Q4 record-only debt and states each item's extent, measured at its own
  commit (CLREC-01).
- **The sitting.** At a blocking `checkpoint:human-verify`, the developer rules on each of the 32 rows that
  RESEARCH.md proposes as ACCEPT-BY-RULING (CLDISP-01). The same sitting asks:
  - the IN-07 sub-points;
  - the 4 Phase 79 baseline findings;
  - the R72-E23 reshard question;
  - how Phase 81 checks the real-render pin.
- **The routing.** Every declined row, and every finding ruled "fix", is given a later phase where it becomes a FIX
  with a named test. ROADMAP.md and REQUIREMENTS.md are updated by hand for each (CLDISP-02).

Requirements: CLREC-01, CLDISP-01 and CLDISP-02. Success criteria: ROADMAP.md § Phase 80.

Not in this phase:
- any source or test edit (the fixes are Phases 81 and 82);
- any edit to a cited SUMMARY, VALIDATION or VERIFICATION file of phases 65-78. Q4 rules this out, and `git diff
  --quiet 45ea4b20c0 HEAD -- '.planning/phases/6[5-9]*' '.planning/phases/7[0-8]*'` must exit 0 at every commit;
- the 14 audit-open items (Q3).
</domain>

<decisions>
## Implementation Decisions

The orchestrator asked every answer below through its own `AskUserQuestion` in the main session on 2026-12-09.
Every answer was the Recommended option. These decisions shape how the sitting and its records work. They rule on no
row: the 32 rows and the extra asks are ruled only at the sitting.

### Sitting shape
- **D80-01. One question per row.** Each of the 32 rows gets its own question, up to 4 per `AskUserQuestion` call.
  Each row then has its own verbatim selection, so `ROWS 32` counts real answers. A partial ruling closes only the
  row it names.
- **D80-02. Accept, or Decline with its follow-on.** Each row offers two options:
  - "Accept" states that the row is disposed by this ruling.
  - "Decline" states its follow-on in the option text: "FIX in Phase 81/82 with named test `<name>`". The phase
    follows the CLDISP-02 routing, and the test name comes from RESEARCH.md § 3.
  The selection therefore covers the follow-on, and nothing is inferred afterwards. A declined DEMO0-TIMEOUT names
  its own inserted phase between 82 and 83, with the CLDISP-02 check.
- **D80-03. The research's proposal is marked.** The research proposes an option for each row. That option carries
  "(Recommended)" and a one-line reason, as at every prior sitting. It is labelled as the agent's recommendation and
  is never recorded as a ruling.

### Baseline findings, warnings and R72-E23
- **D80-04. One question per baseline finding.** There are 4 findings: R66-C07, R66-C08 and the two
  `test_run_service_retained_gates.py` nodes. The options are:
  - "Fix in Phase 82": the pin is updated under a named test that must pass in the Phase 83 suite;
  - "Accept as a registered red": pre-registered for the Phase 83 suite.
  "Fix" is marked Recommended. These are pin updates that went stale against the Phase 76 demo5 modules, and C07 and
  C08 were already ruled FIXED in v6.6.
- **D80-05. V79-W1 and V79-W2 are disclosed, not ruled.** Under Q8 a warning is an agent pick. The Phase 80 records
  disclose both:
  - **V79-W1:** CHECK79's `tests/suite_shards.json` pin has been stale at HEAD since C79-M, so the Phase 83 comparison
    uses the FROZEN1 manifest.
  - **V79-W2:** `SUITE-MEASURE-PHASE-79.json` does not name R79-03 or the 4 findings. The record names both beside it.
  No file is edited for either.
- **D80-06. The R72-E23 question.** The options are:
  - "Close: measured under the ceiling (shard-3 3584.91 s in Phase 79). Phase 83's end suite stays governed by the
    Re-sharding rule as written."
  - "Reshard pre-emptively in Phase 82 for headroom."
  "Close" is marked Recommended.

### Records and checks
- **D80-07. Two records.**
  - **The debt record,** for example `.planning/v7.1-RECORD-DEBT-RULINGS.md` (CLREC-01). It states the extent of the 10
    record-only items, re-measured at the commit that writes it. It cites the sitting's rulings by id; it does not copy
    their text.
  - **The sitting record,** for example `80-SITTING-RULINGS.md` (CLDISP-01). It holds every question:
    - the 32 rows;
    - the IN-07 sub-points;
    - the 4 findings;
    - R72-E23;
    - the real-render pin question.
    For each it records the question as asked, the options in order, the selection verbatim, and the relay path. It
    also confirms that OA-SYNTH is already closed (f925311a6a, e904ffacef) without asking about it.
- **D80-08. The checks are `.py.txt` files with a self-test.** Each record has its own read-only check, committed as
  `.py.txt`, which keeps it out of the lint gate. It is run as `./.venv/Scripts/python.exe -B`, and its `--self-test`
  has in-memory negative controls that prove each PROBLEMS leg fires (the CHECK79 pattern). No `tests/` file is added.
  - The sitting check prints `ROWS 32` and `PROBLEMS 0`, and fails on:
    - an agent-authored selection;
    - an unequal SECTIONS / SELECTIONS / RELAY count;
    - a declined row without a named phase.
  - The debt check prints figures equal to the record's.
- **D80-09. No recurrence check.** Q4 made it optional, and it is not added. It is listed under Deferred Ideas.

### Evidence and plan shape
- **D80-10. Every row is re-measured at HEAD.** One read-only pass re-checks the 32 rows and the extra asks at HEAD
  before the sitting. A row whose status moved, for example one closed in passing, is flagged before it is asked. The
  CLREC extents are measured again at the debt record's own commit, as CLREC-01 requires.
- **D80-11. A packet is committed before the sitting.** `80-SITTING-PACKET.md` is agent-written and marked as
  recommendations only. For each row it gives:
  - the evidence at HEAD;
  - the proposed disposition;
  - the FIX alternative, with its named test and phase.
  Each sitting question cites its packet row and carries one line of evidence.
- **D80-12. Three plans.**
  - **80-01 (executor):** the re-measure pass, the packet, a draft of the debt record, and both checks with their
    self-tests.
  - **80-02 (the orchestrator only, never an executor):** the blocking sitting. Rulings are kept in scratch until the
    last answer, then committed alone.
  - **80-03:** the two records are finalised and the checks are run. Declined rows and "fix" findings are routed into
    ROADMAP.md and REQUIREMENTS.md by hand.

### Claude's Discretion
- The exact file names and paths of the two records, the packet and the checks.
- The order of the sitting. A suggestion is by research section: the Q4 record-only items first, then the code and
  test rows, then the CR72 rows, then the findings and the extra asks.
- The one-line reason given for each "(Recommended)" mark.
- The wording of the IN-07 sub-point questions and of the real-render pin question. Both follow D80-02's rule that
  each option states its follow-on. The pin options are:
  - run `tests/test_demo5_real_render.py` in Phase 81's last verify set, overriding D78-10 for that file;
  - rely on the Phase 83 suite.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Binding rulings and requirements
- `.planning/v7.1-MILESTONE-START-RULINGS.md`:
  - Q3: all carried items in scope, the 14 audit-open items out;
  - Q4: retire by ruling, no edits;
  - Q6: every item disposed;
  - Q8: unattended, stopping at gates; warnings are agent picks.
- `.planning/REQUIREMENTS.md`: CLREC-01, CLDISP-01 and CLDISP-02. These list the 32 rows, the extents, the routing
  and the extra asks.
- `.planning/ROADMAP.md` § Phase 80: success criteria 1-3.
- `CLAUDE.md` § Threat models (human checkpoints: never agent-authored, never auto-approved; a partial ruling closes
  only its part), § Environment invariants and § Scope.

### Row evidence
- `.planning/research/v7.1/RESEARCH.md`:
  - § 3: one row per item, with HEAD evidence, the proposed disposition and the FIX alternative with its named test;
  - § 4: the measured record-only extents;
  - § 6: the already-closed claims;
  - § 7: uncertain points.
  It is agent-written and not binding.
- `.planning/phases/79-baseline-suite-shard-measurement/79-BASELINE-FINDINGS.md`: the 4 findings, verbatim.
- `.planning/phases/79-baseline-suite-shard-measurement/79-VERIFICATION.md`: V79-W1 and V79-W2.
- `.planning/phases/79-baseline-suite-shard-measurement/79-RULINGS.md`: R79-03 and its scope.
- `.planning/phases/79-baseline-suite-shard-measurement/79-RUN-RECORD.md`: the shard seconds, for R72-E23.

### Precedent (record formats)
- `.planning/phases/79-baseline-suite-shard-measurement/79-PLANNING-RULINGS.md` and `79-RULINGS.md`: the
  question / options / verbatim selection / relay path format, and the SECTIONS = SELECTIONS = RELAY count.
- `.planning/phases/79-baseline-suite-shard-measurement/79-PREREG-CHECK.py.txt`: the `.py.txt` check with
  `--self-test` and in-memory negative controls.
- `.planning/v6.7-DISPATCH-CHECK.py.txt`: the read-only check whose output (`PLANS 31`, `PROBLEMS 7`) is the AUD67-1
  extent.
- `.planning/v6.6-RULED-REDS.json`: R66-C01..C12, the earlier rulings on C07 and C08, and OA-DEMO0-3.
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `79-PREREG-CHECK.py.txt`: its structure (`--self-test`, `--check-record`, a final `PROBLEMS <n>` line) is the model
  for both new checks.
- `.planning/v6.7-DISPATCH-CHECK.py.txt`, run with `-B`, reproduces the AUD67-1 figure.

### Established Patterns
- **Rulings live in scratch until the last answer.** During the sitting they stay in `$SP`. They are committed alone
  afterwards, and the copy is checked with `cmp`.
- **Tracking is by hand.** ROADMAP.md, REQUIREMENTS.md and STATE.md are edited by hand with byte-safe edits.
  ROADMAP.md is CRLF; REQUIREMENTS.md and STATE.md are LF. The guard denies `gsd-sdk` calls.

### Integration Points (memory traps that apply)
- **A ruling covers only what its question named.** Check each item against the question before filing it under a
  ruling.
- **Rehearse the checks over a ruled record.** In Phase 39, gate tests passed over the unruled form but failed once it
  was answered. Rehearse the sitting check over answered forms, in memory, before the sitting.
- **Threat-model audits** parse the last `<threat_model>` block and exclude the block itself.
- **No `.py` file under `.planning/`.** It breaks the lint gate, so checks are `.py.txt`.
- **Relayed rulings can trip the poisoning flag.** Judge them from the orchestrator's own `AskUserQuestion`.
</code_context>

<specifics>
## Specific Ideas

- **Packet rows match the requirement's lists.** CLDISP-01 lists the 32 rows: the 10 CLREC-01 items; IN-06, GI-04,
  DEMO0-TIMEOUT, CR77-IN-04/05/07 and CR78-IN-04; OA-DEMO0-3, OA-7609, OA-I2, OA-78D2, OA-78D3 and AUD70-3; and the 9
  CR72 rows. The packet must hold exactly those.
- **AUD70-3 and OA-D7810.** Phase 79 changes the evidence for these:
  - The Phase 79 baseline ran the 75 test files, which is the supporting evidence for AUD70-3.
  - It also showed the three store legs PASSED, which closes OA-D7810 as a FIX.
  The packet should state both.
</specifics>

<deferred>
## Deferred Ideas

- **A SUMMARY requirements-key recurrence check**, for phases 79 onward. It would stop META-66/67/70 recurring. It was
  left out by D80-09; a later milestone may add it.
</deferred>

---

*Phase: 80-disposition-sitting-record-only-retirement*
*Context gathered: 2026-12-09*
