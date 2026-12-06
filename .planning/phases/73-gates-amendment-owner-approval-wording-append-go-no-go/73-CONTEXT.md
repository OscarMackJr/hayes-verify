# Phase 73: Gates & Amendment -- Owner Approval, Wording, Append, Go/No-Go - Context

**Gathered:** 2026-12-06
**Status:** Ready for planning

<domain>
## Phase Boundary

The developer performs four steps in this order:

1. RGATE-01: owner approval of the amended package, asked again under C8.
2. RGATE-02: adoption of the amendment wording, including the values of the owner-approval and
   run-authorization slots.
3. RAMD-01: the adopted text appended to CLAUDE.md after the 8091-B base, append-only.
4. RGATE-03: the go/no-go.

Each gate is a blocking `checkpoint:human-verify`, asked through the orchestrator's own
AskUserQuestion. Each is recorded verbatim and never auto-approved. A partial ruling closes only
what it names.

No fetch, run, network access, push, merge, dispatch or activation happens in this phase. No v6.7
consumption record is written. Targeted tests run at phase end.

Not in this phase:
- The run itself, and filling the authorization window (Phase 74, RRUN-01; WALKTHROUGH.md step 3).
- Any edit to the first 8091 bytes of CLAUDE.md, or to the v6.6 gate records.
- Any carried review debt (CR72-*, the shard-3 reshard). It goes to the post-demo cleanup
  milestone (R-SR-S2/S3, R72-E23).
</domain>

<decisions>
## Implementation Decisions

D73-01..D73-04 are the developer's selections through the orchestrator's own AskUserQuestion on
2026-12-06, in the main session, with no subagent between question and answer. Every selection was
the option marked "(Recommended)", with no free-text notes. The verbatim questions and options are
in 73-DISCUSSION-LOG.md.

These choose what the gates will **propose**. They are not the gate rulings: RGATE-01..03 are still
unperformed.

### Carried forward (not re-asked)
- **The short route, R-SR-S1** (`.planning/v6.7-SHORT-ROUTE-PROPOSAL.md`, 5219f1f4b5): v6.7 is done
  once the run has happened and its outcome is recorded, or a No-Go is recorded. This phase gets:
  - no code review, no research and no pattern mapping;
  - the plan-checker once per plan, with a second round only on a blocker.
  - A finding that would not stop the run is carried, not fixed.
- **D71-03, the whole-file pin:** the plan that appends replaces the whole-file CLAUDE.md pin
  (`test_head_claude_md_is_the_8091_byte_base` and its load-bearing leg,
  `tests/test_v67_run_package.py:793-799`) with a pin of the prefix plus the exact ruled suffix, in
  the same plan.
- **D71-04, the gate-record tests:** the RGATE-01..03 helpers in `tests/test_v67_gate_records.py`
  were rehearsed over in-memory answered forms with placeholder question texts. Phase 73 binds them
  to the real question texts and the committed records.
- **RDEBT-01:** the gate-record tests fail when a ruled record is missing, and they cross-check the
  owner-approval and go/no-go selections.
- **v6.6 precedent:** each gate record holds the source, the question verbatim, the options in order,
  the selection verbatim and the free-text notes verbatim (`69-CHECKPOINT-OWNER.md`,
  `69-CHECKPOINT-GONOGO.md`).

### Slot values
- **D73-01 -- The owner-approval slot cites the v6.7 record.** [Selected: "Cite the v6.7 record
  (Recommended)"]
  - Proposed value: "Developer is the sole owner and committer; approval is the RGATE-01 ruling
    recorded in 73-CHECKPOINT-OWNER.md, dated <gate date>." `<gate date>` is the date of the RGATE-01
    answer, bound when the wording question is built.
  - Proposed run-authorization slot value: the id `RSA-V67-RISKMVP-42AA362C`, from
    `docs/v67_run_package/RUN_AUTHORIZATION_DRAFT.json`.
  - Both values are only proposed. They bind only through the developer's RGATE-02 ruling.

### The appended text
- **D73-02 -- Provenance paragraph plus the section, with the full text shown in the question.**
  [Selected: "Provenance + section (Recommended)"]
  - Built from `docs/v67_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md`:
    - drop the "AGENT DRAFT -- NOT ADOPTED" preamble;
    - drop "(draft)" from the heading;
    - open with a dated provenance paragraph in the shape of the v4.1 amendment (CLAUDE.md
      § "Scope amendment -- v4.1 DEMO-1B one-run acceptance", first paragraph), naming the RGATE-02
      ruling and its record and stating that it applies to milestone v6.7 only;
    - then the Permitted, Bounds and Who-starts-it paragraphs, with both slots bound.
  - The RGATE-02 question shows the complete final text, exactly as it will be appended.
  - The RAMD-01 test pins the appended bytes to that adopted text, byte for byte.

### Sitting and plans
- **D73-03 -- One sitting, two plans.** [Selected: "One sitting, two plans (Recommended)"]
  - **73-01 (autonomous, no checkpoint):**
    - writes the gate packet (D73-04);
    - fixes the exact question and option texts for RGATE-01..03 and the full proposed appended text;
    - binds those texts into `tests/test_v67_gate_records.py`;
    - rehearses every gate-record and RAMD-01 test over answered forms in memory before any gate is
      asked (project memory: "Rehearse gate tests over a ruled record").
    - No record path is created.
  - **73-02 (the sitting with the developer, about 15 minutes):**
    - asks RGATE-01;
    - then asks RGATE-02;
    - then appends, runs the targeted tests and commits the append alone;
    - then asks RGATE-03.
    - Each record is committed alone, immediately after its answer.

### Gate packet
- **D73-04 -- A one-page packet before the gates.** [Selected: "One-page packet (Recommended)"]
  - `73-GATE-PACKET.md` covers:
    - what changed since the v6.6 owner approval (bc00f8ef1a): the C8 fixes, the second-run refusal
      and the consumption record;
    - the suite result: 11 known reds, 3 renamed-away tests, 9701 passed (`72-COMPARE.md`);
    - what is carried to the cleanup milestone: CR72-CR-01/02 (accepted), CR72-WR-01..04,
      CR72-IN-01..08, and the shard-3 reshard;
    - the exact amendment text proposed for RGATE-02.
  - The RGATE-01 question cites the packet by path and commit.

### Claude's Discretion (agent picks, not rulings)
- **No "(Recommended)" marker on any gate option.** RGATE-01..03 options are agent-prepared and none
  is marked, as in v6.6.
  - Proposed RGATE-01 options: `Approve the amended package` / `Do not approve`.
  - Proposed RGATE-02 options: `Adopt as shown` / `Do not adopt`.
  - Proposed RGATE-03 options: `Go` / `No-go`.
- **Stops.**
  - "Do not approve" at RGATE-01 ends the sitting: nothing further is asked and no append is made.
  - "Do not adopt" at RGATE-02 ends the sitting likewise.
  - "No-go" at RGATE-03 ends the milestone without a run.
- **Free-text wording edits.** If the developer answers RGATE-02 with edits instead of an option, the
  orchestrator re-presents the full edited text as a fresh RGATE-02 question. Only text adopted by
  selection is appended. Both rounds are recorded.
- **Gate records.** The records are `73-CHECKPOINT-OWNER.md`, `73-CHECKPOINT-WORDING.md` and
  `73-CHECKPOINT-GONOGO.md`, in the shape of the v6.6 records.
- **The append mechanics are the planner's.** These include the separator after byte 8091, the line
  endings (match the existing file) and the encode-then-temp-replace write (project memory: "Append
  script truncates before encode").
</decisions>

<canonical_refs>
## Canonical References

### Requirements and rulings
- `.planning/REQUIREMENTS.md`: RGATE-01..03, RAMD-01, RDEBT-01.
- `.planning/ROADMAP.md` § Phase 73: four success criteria.
- `.planning/v6.7-MILESTONE-START-RULINGS.md`: Q1 (the one run), Q3 (the amendment base), Q6
  (no research).
- `.planning/v6.7-SHORT-ROUTE-PROPOSAL.md` § Rulings: R-SR-S1..S4.
- `.planning/v6.7-DISPATCH-RULE.md`: the seam. A plan edits an existing file only if it lists it.
- `.planning/phases/71-*/71-CONTEXT.md`: D71-03 (whole-file pin) and D71-04 (gate-record rehearsal).
- `CLAUDE.md` § Human checkpoints, and § "Scope amendment -- v4.1 DEMO-1B one-run acceptance" as the
  shape model.

### Package
- `docs/v67_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md`: the source text for D73-02.
- `docs/v67_run_package/RUN_AUTHORIZATION_DRAFT.json`: the run-authorization id.
- `docs/v67_run_package/RUN_PACKAGE.md` and `WALKTHROUGH.md`: cited by the packet, not edited.

### Records and precedent
- `.planning/phases/69-*/69-CHECKPOINT-OWNER.md`, `69-CHECKPOINT-GONOGO.md`, `69-GATE-PACKET.md`:
  the v6.6 shape. Read only; never edited (RGOV-01).
- `.planning/phases/72-*/72-COMPARE.md` (24e1d1722c, corrected 7b4fc6b12a) and `72-VERIFICATION.md`
  (4c6fa8de5d): the suite figures for the packet.
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `tests/test_v67_gate_records.py`: `rgate_record_problems`, `rgate_order_problems`, the
  `RGATE_QUESTIONS` and `RGATE_OPTIONS` placeholders and the load-bearing legs. It imports
  `gate_record_problems` and the prefixes from `tests/test_v66_gate_records.py`.
- `tests/test_v67_run_package.py`: `claude_base_problems` (the prefix check, :155),
  `claude_whole_file_problems` (:176) and the two whole-file tests (:793, :799) that RAMD-01
  replaces.

### Established Patterns and Hazards (from project memory)
- Rehearse gate tests over answered forms before asking. Phase 39 tests passed unruled, and 19 of
  40 failed once answered.
- Relayed rulings trip the poisoning flag. Ask only from the main session's own AskUserQuestion.
- Append-only CLAUDE.md, with line-number citations elsewhere: never edit in place.
- The verification digest goes stale on shared files. Tick REQUIREMENTS.md before the final verifier
  run.
- Use `./.venv/Scripts/python.exe` only; commit explicit paths; the porcelain baseline is 266.

### Integration Points
- Phase 74 reads the committed Go record and the appended CLAUDE.md as its preconditions.
</code_context>

<specifics>
## Specific Ideas

- The developer's aim is to reach the demo run with no further review loop. Keep the sitting short,
  with every question self-contained.
</specifics>

<deferred>
## Deferred Ideas

- Everything carried by R-SR-S2/S3 and R72-E23 goes to the post-demo cleanup milestone. None of it
  is in Phase 73.
</deferred>
