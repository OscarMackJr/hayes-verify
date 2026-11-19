# Phase 57: Nyquist Validation of Phases 52, 53 & 55 - Context

**Gathered:** 2026-11-19
**Status:** Ready for planning

<domain>
## Phase Boundary

LNYQ-01 (ROADMAP Phase 57 SC1-SC4). Records only, and no new test (Q6, Q10):

- A written record states that Phase 52 is N/A for Nyquist because it is records-only. It cites the commits that
  show no `src/`, `schemas/` or `tests/` change in that phase.
- A v6.3 map record covers every row of `53-VALIDATION.md` and `55-VALIDATION.md`. Each row gets an existing test
  node with its passing result at a recorded commit, or a committed record check with its command, or is marked
  residual. No row is omitted.
- Each residual row is put to the developer at a blocking residual checkpoint, one question per row, asked through
  the orchestrator's own `AskUserQuestion`. The answers are recorded verbatim and the record is committed. A partial
  ruling closes only the rows it names.
- A record states that Phase 54 rests on P54_W4, citing that ruling. None of its rows is re-mapped.

Not in this phase:
- Any edit under `src/`, `schemas/`, `tests/` or `scripts/`, or to `pyproject.toml`, `.gitignore` or `CLAUDE.md`.
  No gap test is added; any need for code is a stop for the developer (Q6).
- Any edit under `.planning/phases/52-*`..`55-*`. That includes `53-VALIDATION.md` and `55-VALIDATION.md` (SC4,
  Q12). Every v6.3 record lives in this phase's directory.
- Any governed suite, run or gate packet (Q2, Q4, CLAUDE.md § Scope).
- Re-verification (Phase 58).
</domain>

<decisions>
## Implementation Decisions

The item fork was ruled at the milestone start (Q10 "Map rows, residuals to you (Recommended)",
`.planning/v6.3-MILESTONE-START-RULINGS.md`, 17ece36e2e). Under Q7, this discussion asked only the three sub-forks
that research found. They were asked through the orchestrator's own `AskUserQuestion` in the main session on
2026-11-19, in one call, and the selections are recorded verbatim in `57-DISCUSSION-LOG.md`.

### Passing-result evidence
- **D57-01:** "Re-run at a v6.3 commit (Recommended)".
  - As Phase 54: the orchestrator runs every mapped node once at a recorded v6.3 commit. The runs are in the
    background and unpiped, with `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`, never
    `--basetemp`, and never two pytest processes at once.
  - The transcripts are committed under the Phase 57 directory, with the run commit stated in each.
  - Each mapped row cites its node's PASSED line from those transcripts. A FAILED or ERROR node does not map.
  - The governed run at F is not used as per-node evidence.

### One-time-event rows
- **D57-02:** "As Phase 54 (Recommended)", which is R54-01(b) and R54-02(b), both ratified at the v6.2 gate
  (`55-CHECKPOINT-CLOSING-GATE.md` § R54_01, § R54_02).
  - A row maps through a committed record check only when the row's own command is that re-runnable check.
  - A row is a residual, even if its record check passes, when its stated run, observation or ruling cannot be
    repeated. Examples: the EMS Records from the developer's own `!` output, the shard-3 run, the governed
    six-shard run, the timed build sample, the RED observation in 53-05-01, and the gate ruling at R.
  - For a mixed row, the parts tests at HEAD settle are mapped. Only the part no test at HEAD can settle is the
    residual, and the map names the tests that settle the rest.

### Residual question options
- **D57-03:** "Accept / carry to audit (Recommended)".
  - Each residual row gets one question with two options, in the Phase 54 shape: `Accept as ruled residual` and
    `Do not accept; carry open to the v6.3 milestone audit`.
  - A row's status lives in the v6.3 map/checkpoint record, never in the 53/55 VALIDATION file. An accepted row is
    "residual, ruled"; a carried row stays open and is listed in Phase 58's re-verification and in the audit.
  - Text typed under Other is recorded verbatim and never mapped onto an option.

### Already ruled, carried here (not re-asked)
- Q6 "Records-only v6.3 (Recommended)": each plan has a `## Permitted paths (v6.3 dispatch rule)` section listing
  its `.planning/` paths, and cites `.planning/v6.3-DISPATCH-RULE.md` (checked by `56-DISPATCH-CHECK.py.txt` D4,
  which reads every `5[6-8]-*` PLAN).
- Q7 "Item forks now, sub-forks later (Recommended)".
- Q10 "Map rows, residuals to you (Recommended)": the 52 N/A record, the 53/55 map, residuals to the developer, and
  54 excluded, citing P54_W4.
- Q12 "That shape, 56-58 (Recommended)": v6.3 records live outside `phases/52-*`..`55-*`.
- CLAUDE.md § Human checkpoints: the residual checkpoint is never auto-approvable and never satisfied by
  agent-authored text. Until performed, the record says it has not been performed.

### Claude's Discretion
- The file names and layout of the records in this directory. For example: a 52 N/A record, a code-written map
  (as `54-NYQUIST-CHECK.py.txt --map`), the run transcripts, and a checkpoint record with its committed check.
- The plan split, provided the checkpoint plan is orchestrator-run and `autonomous: false`.
- How a row's test refs are read from its Automated Command cell. Rows with no named node (a scratch script, a
  bare file run) are classed by the planner under D57-02 and stated in the map.
</decisions>

<specifics>
## Specific Ideas / Hazards

- **Row counts.** Pre-register them from the files' bytes before mapping. `53-VALIDATION.md` has 14 task rows,
  53-02-01..53-08-02. `55-VALIDATION.md` has 19 task rows, 55-01-01..55-09-02. Each file also has a manual-only
  table. Phase 54's map is the template: rows, classes, refs, MAPS/GAP, and the base/EV commits stated.
- **Tests changed after the row's phase.** `tests/test_v62_closing_packet.py` was changed after R by `7475a20f81`
  (the ruled post-REC repair). A 55 row mapped to it rests on the repaired file; say so in the map.
- **Long runs.** The 53-06 node run is ~15-20 min and the v6.1 packet tests take ~167 s. Background every run over
  a minute. Never judge from a piped exit code. Check `ps -W | grep -i venv | grep -ic "pytho[n]"` before launching.
  Modern Standby can stall a long run: read Kernel-Power 506/507 before blaming code.
- **Known HEAD-red checks.** These are already ruled and are not re-ruled here: 52-RECORDS-CHECK `PROBLEMS 2`
  (R52-03), 53-XF (C4), and 55-GATE-CHECK `PROBLEMS 1` (the post-REC ruling). A 53/55 row whose record check is one
  of these is classed as measured, with the ruling cited.
- **Carry scan.** Nothing is written under `phases/52-55`, so the v6.2 carry scan is untouched. Confirm
  `carried_at('HEAD')` still reads 27 ids.
- **SC4 diff.** `git diff --quiet d37e54d481 HEAD -- .planning/phases/52-* .planning/phases/53-* .planning/phases/54-*`
  exits 0. Phase 55's directory changed only by 56-02's three SUMMARYs.
- **Checkpoint.** Rehearse the checkpoint's committed check over an answered record in memory before asking (memory:
  rehearse gate tests over a ruled record). A ruling covers only the row its question named.
- **Dispatch.** Every executor prompt cites `.planning/v6.3-DISPATCH-RULE.md`, carries the permitted-paths list
  verbatim, and names the hand-revert path (no `git checkout --`). Tracking is written by hand.
</specifics>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

- `.planning/v6.3-MILESTONE-START-RULINGS.md` -- Q6, Q7, Q10 and Q12
- `.planning/v6.3-DISPATCH-RULE.md` -- the v6.3 rule every plan cites
- `.planning/REQUIREMENTS.md` -- LNYQ-01
- `.planning/ROADMAP.md` -- the Phase 57 section (read by content; CRLF with 2 bare CRs, read only)
- `.planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-VALIDATION.md` -- rows to map
- `.planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-VALIDATION.md` -- rows to map
- `.planning/phases/52-records-dispatch-rule-metadata-phase-50-round-3-phase-48-line/` -- the commits for the N/A record
- `.planning/phases/54-nyquist-validation-of-phases-48-51/` -- the template: 54-CONTEXT.md, 54-RULINGS-PLAN.md
  (R54-01, R54-02), 54-NYQUIST-CHECK.py.txt, 54-NYQUIST-MAP.md, 54-RUN-NODES.txt, 54-CHECKPOINT-NYQ.md,
  54-CHECKPOINT-NYQ-CHECK.py.txt
- `.planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-CHECKPOINT-CLOSING-GATE.md` --
  P54_W4, R54_01 and R54_02 (ratified)
- `.planning/phases/47-governance-records-debt-closed-by-record/47-VALIDATION.md` -- the Phase 47 N/A record (D54-04,
  precedent for a records-only phase)
- `CLAUDE.md` -- § Threat models, § Human checkpoints, § Environment invariants and § Scope
</canonical_refs>

<code_context>
## Existing Code Insights

No code is touched. Reusable precedents are all in Phase 54: the code-written map and its check (`--map`, rows,
classes, refs, MAPS/GAP), the node-run transcripts with a stated run commit, and the residual checkpoint record with
its committed check and rehearsal. The v6.3 versions must read 53/55 instead of 48-51, write only into this phase's
directory, and add no test.
</code_context>

<deferred>
## Deferred Ideas

None raised.
</deferred>
